"""Build the frozen dataset: dev cases, 30 validated base groups, and the held-out selection.

Selection rule for held-out (recorded before any model query): within each family, sort the
validated pool groups by sha256(group_id) and take the first two. Diagnostic subset: the first
held-out group of each family under the same order.
"""

from __future__ import annotations

import io
import json
import platform
import time
from collections import Counter, defaultdict
from pathlib import Path

import PIL
from PIL import Image, features

from .factory import WORKED_CASES_V1, build_case, build_worked, case_summary
from .paths import DATA
from .render import contact_sheet
from .schema import FAMILIES, FAMILY_LABELS, sha256_bytes, sha256_json
from .versions import VERSIONS

DEV_SEEDS = {"intermediary": 101, "single_path": 102, "two_path_total": 103}
POOL_SEED_START = {"intermediary": 10_000, "single_path": 20_000, "two_path_total": 30_000}
POOL_PER_FAMILY = 10
HELDOUT_PER_FAMILY = 2


def environment() -> dict:
    import numpy

    return {"python": platform.python_version(), "platform": platform.platform(), "machine": platform.machine(),
            "pillow": PIL.__version__, "numpy": numpy.__version__, "freetype": features.version("freetype2"),
            "zlib": features.version("zlib"), "fonts": {"chart": "IBM Plex Sans SemiBold/Regular 3.005 (OFL)"}}


_written: dict = {}


def _write_case(root: Path, case, partition: str) -> dict:
    for var in case.variants.values():
        prev = _written.get(var.key.item_id)
        if prev is not None and prev != case.case_id:
            raise RuntimeError(f"item id collision {var.key.item_id}: {prev} vs {case.case_id}")
        _written[var.key.item_id] = case.case_id
    rec = case_summary(case)
    rec["partition"] = partition
    for v, var in case.variants.items():
        var.key.partition = partition
        rec["variants"][v]["key"]["partition"] = partition
        (root / "images").mkdir(parents=True, exist_ok=True)
        (root / "images" / f"{var.key.item_id}.png").write_bytes(var.png)
        (root / "prims").mkdir(exist_ok=True)
        (root / "prims" / f"{var.key.item_id}.json").write_text(json.dumps(var.prims, indent=1))
    if case.labels_only_png:
        (root / "images" / f"labels-{_safe(case.case_id)}.png").write_bytes(case.labels_only_png)
    return rec


def _safe(s):
    return s.replace(":", "-")


def build_dataset(out: Path | None = None) -> dict:
    out = Path(out or DATA / "dataset")
    from .paths import EVIDENCE

    if out.exists() and (out / "manifest.json").exists() and (EVIDENCE / "bundles").exists() and \
            any((EVIDENCE / "bundles").iterdir()) and out == DATA / "dataset":
        raise RuntimeError("the dataset is frozen: evaluation bundles reference it. Build into another "
                           "directory (--out) or bump the benchmark version.")
    if out.exists():
        import shutil

        shutil.rmtree(out)  # the dataset is fully regenerated from seeds; never mixed with stale files
    out.mkdir(parents=True, exist_ok=True)
    _written.clear()
    t0 = time.time()
    records, seen_hashes = [], {}
    rejection_counter = Counter()
    attempts_total = 0
    # dev partition: worked examples + one dev pair per family
    for cid in WORKED_CASES_V1:  # later worked examples are app-only, so the frozen manifest stays reproducible
        c = build_worked(cid)
        records.append(_write_case(out, c, "dev"))
        for v in c.variants.values():
            seen_hashes[v.scene.semantic_hash()] = cid
    for fam, seed in DEV_SEEDS.items():
        c = build_case(fam, seed, partition="dev")
        records.append(_write_case(out, c, "dev"))
        for v in c.variants.values():
            seen_hashes[v.scene.semantic_hash()] = c.case_id
    # pool: 10 validated base groups per family, de-duplicated semantically against everything earlier
    pool = defaultdict(list)
    seeds_tried = Counter()
    dup_skips = []
    for fam in FAMILIES:
        seed = POOL_SEED_START[fam]
        while len(pool[fam]) < POOL_PER_FAMILY:
            seeds_tried[fam] += 1
            c = build_case(fam, seed, partition="pool")
            attempts_total += c.attempts_used
            for r in c.rejections:
                rejection_counter[f"{r['stage']}:{r['reason']}"] += 1
            hs = [v.scene.semantic_hash() for v in c.variants.values()]
            if any(h in seen_hashes for h in hs):
                dup_skips.append({"case": c.case_id, "duplicate_of": [seen_hashes.get(h) for h in hs]})
            else:
                for h in hs:
                    seen_hashes[h] = c.case_id
                pool[fam].append(c)
            seed += 1
    heldout, diagnostic = [], []
    for fam in FAMILIES:
        ordered = sorted(pool[fam], key=lambda c: sha256_json(c.variants["base"].scene.group_id))
        for k, c in enumerate(ordered):
            part = "heldout" if k < HELDOUT_PER_FAMILY else "offline"
            rec = _write_case(out, c, part)
            rec["selection_rank"] = k
            if part == "heldout":
                heldout.append(c.case_id)
                if k == 0:
                    diagnostic.append(c.case_id)
                    rec["diagnostic"] = True
            records.append(rec)
    # coverage: topology signatures and templates by partition
    topo = defaultdict(set)
    tmpl = defaultdict(Counter)
    for r in records:
        b = r["variants"]["base"]["key"]
        topo[(r["partition"], r["family"])].add(b["topology_signature"])
        tmpl[r["partition"]][r["template"]] += 1
    held_templates = set(tmpl["heldout"])
    shared_templates = sorted(held_templates & (set(tmpl["offline"]) | set(tmpl["dev"])))
    manifest = {
        "manifest_version": "1",
        "versions": VERSIONS,
        "environment": environment(),
        "built_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "build_seconds": round(time.time() - t0, 1),
        "selection_rule": "per family: sort validated pool by sha256(group_id); first 2 -> heldout; "
                          "first heldout per family -> diagnostic subset",
        "counts": {
            "dev_cases": sum(1 for r in records if r["partition"] == "dev"),
            "pool_base_groups": {f: len(pool[f]) for f in FAMILIES},
            "heldout_groups": len(heldout),
            "offline_groups": sum(1 for r in records if r["partition"] == "offline"),
            "seeds_tried": dict(seeds_tried),
            "semantic_attempts_total": attempts_total,
            "duplicate_skips": len(dup_skips),
        },
        "rejections_by_reason": dict(rejection_counter.most_common()),
        "duplicate_skips": dup_skips,
        "heldout_case_ids": heldout,
        "diagnostic_case_ids": diagnostic,
        "topology_signatures": {f"{p}/{f}": len(s) for (p, f), s in sorted(topo.items())},
        "templates_by_partition": {p: dict(c) for p, c in tmpl.items()},
        "templates_shared_heldout_and_other": shared_templates,
        "cases": records,
    }
    manifest["manifest_hash"] = sha256_json({k: v for k, v in manifest.items()
                                             if k not in ("built_at_utc", "build_seconds", "environment")})
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1))
    _sheets(out, records)
    return manifest


def _sheets(out: Path, records):
    """Contact sheets at 0.5x and at the 768 px width small vision models typically resize to."""
    by_fam = defaultdict(list)
    for r in records:
        if r["partition"] in ("dev", "heldout"):
            by_fam[r["family"]].append(r)
    sheets = out / "contact_sheets"
    sheets.mkdir(exist_ok=True)
    for fam, recs in by_fam.items():
        items = []
        for r in recs[:4]:
            for v in ("base", "rewire", "redraw"):
                if v in r["variants"]:
                    k = r["variants"][v]["key"]
                    im = Image.open(out / "images" / f"{k['item_id']}.png")
                    items.append((im, f"{r['case_id']} [{r['partition']}] {v} ({r['variants'][v]['transform']})\n"
                                      f"answer {k['answer_display']}"))
        contact_sheet(items, cols=3, scale=0.5).save(sheets / f"{fam}_half.png")
        contact_sheet(items[:3], cols=3, scale=768 / 1200).save(sheets / f"{fam}_768px.png")


def load_manifest(path: Path | None = None) -> dict:
    return json.loads(Path(path or DATA / "dataset" / "manifest.json").read_text())


def family_label(f):
    return FAMILY_LABELS[f]


__all__ = ["build_dataset", "load_manifest", "sha256_bytes", "io"]

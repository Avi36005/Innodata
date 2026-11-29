"""Data-quality audit: measured difficulty per level, coverage and balance (no model involved).

    python -m ownership_factory.quality  ->  evidence/data_quality.json and evidence/DATA_QUALITY.md

Scene-level statistics come from every scale case; drawing statistics (crossings, route bends,
label density) come from the frozen datasets, whose primitive records are stored.
"""

from __future__ import annotations

import json
import statistics as st
from collections import Counter, defaultdict

from .layout import seg_intersection
from .paths import DATA, EVIDENCE

SCALE = {"0": "scale-v1", "1": "scale-v2-L1", "2": "scale-v2-L2"}


def _q(xs):
    xs = sorted(xs)
    if not xs:
        return None
    return {"n": len(xs), "mean": round(st.mean(xs), 2), "median": xs[len(xs) // 2], "p90": xs[int(len(xs) * 0.9) - 1],
            "max": xs[-1]}


def scene_stats(level: str) -> dict | None:
    p = DATA / "scale" / SCALE[level] / "cases.jsonl"
    if not p.exists():
        return None
    nodes, edges, hops, fam, traps, answers, outdeg_s = [], [], [], Counter(), Counter(), defaultdict(list), []
    for line in p.open():
        r = json.loads(line)
        b = r["variants"]["base"]
        sc, k = b["scene"], b["key"]
        nodes.append(len(sc["entities"]))
        edges.append(len(sc["edges"]))
        hops += [len(pth) - 1 for pth in k["paths"]]
        fam[r["family"]] += 1
        traps.update(r.get("traps", []))
        if k["answer_kind"] == "percent":
            answers[r["family"]].append(float(k["answer_display"].rstrip("%")))
        outdeg_s.append(sum(1 for e in sc["edges"] if e[0] == k["source_id"]))
    n = sum(fam.values())
    return {"cases": n, "by_family": dict(fam), "entities": _q(nodes), "arrows": _q(edges), "hops_per_path": dict(Counter(hops)),
            "source_out_degree": _q(outdeg_s),
            "trap_share": {t: round(c / n, 3) for t, c in traps.most_common()},
            "answer_percent": {f: _q(v) for f, v in answers.items()}}


def _crossings(prims) -> int:
    segs = []
    for i, e in enumerate(prims["edges"]):
        if "segments" in e:
            segs += [(i, a, b) for a, b in e["segments"]]
        else:
            segs.append((i, e["tail"], e["tip"]))
    n = 0
    for x in range(len(segs)):
        for y in range(x + 1, len(segs)):
            i, a, b = segs[x]
            j, c, d = segs[y]
            if i == j:
                continue
            p = seg_intersection(a, b, c, d)
            if p is None:
                continue
            # ignore touching at a shared endpoint (box ports)
            if any(abs(p[0] - q[0]) < 1 and abs(p[1] - q[1]) < 1 for q in (a, b, c, d)):
                continue
            n += 1
    return n


def drawing_stats(ds: str) -> dict:
    m = json.loads((DATA / ds / "manifest.json").read_text())
    by = defaultdict(lambda: {"crossings": [], "bends": [], "labels": []})
    for c in m["cases"]:
        lvl = str(c.get("level", 0))
        for v in c["variants"].values():
            pr = json.loads((DATA / ds / "prims" / f"{v['key']['item_id']}.json").read_text())
            by[lvl]["crossings"].append(_crossings(pr))
            by[lvl]["bends"].append(sum(max(0, len(e.get("points", [1, 2])) - 2) for e in pr["edges"]))
            by[lvl]["labels"].append(len(pr["edges"]))
    return {lvl: {k: _q(v) for k, v in d.items()} for lvl, d in by.items()}


def audit() -> dict:
    out = {"scene": {lvl: scene_stats(lvl) for lvl in SCALE}, "drawing": {}}
    for ds in ("dataset", "dataset-v2"):
        if (DATA / ds / "manifest.json").exists():
            out["drawing"].update(drawing_stats(ds))
    for lvl, name in SCALE.items():
        sp = DATA / "scale" / name / "summary.json"
        if sp.exists():
            s = json.loads(sp.read_text())
            out.setdefault("scale_summary", {})[lvl] = {k: s.get(k) for k in (
                "cases_ok", "cases_failed", "model_facing_images", "pixel_readback_passed", "rejections_by_stage",
                "distinct_topology_signatures", "unexpected_duplicate_scenes", "collisions_with_frozen_dataset",
                "wall_seconds")}
    (EVIDENCE / "data_quality.json").write_text(json.dumps(out, indent=1))
    (EVIDENCE / "DATA_QUALITY.md").write_text(markdown(out))
    return out


def markdown(o: dict) -> str:
    L = ["# Data quality audit (recomputed by `python -m ownership_factory.quality`)", "",
         "Measured from the generated data itself; no model is involved.", "",
         "| Measure | Level 0 · clean | Level 1 · dense | Level 2 · scanned page |", "|---|---|---|---|"]

    def cell(lvl, f):
        try:
            return f(lvl)
        except (KeyError, TypeError):
            return "pending"
    sc, dr, ss = o["scene"], o["drawing"], o.get("scale_summary", {})
    rows = [
        ("Verified images at scale", lambda l: f"{ss[l]['model_facing_images']:,} (all pixel-verified)"),
        ("Cases (failed seeds)", lambda l: f"{ss[l]['cases_ok']:,} ({ss[l]['cases_failed']})"),
        ("Distinct structures (topology signatures)", lambda l: f"{sum(ss[l]['distinct_topology_signatures'].values()):,}"),
        ("Entities per chart (mean / max)", lambda l: f"{sc[l]['entities']['mean']} / {sc[l]['entities']['max']}"),
        ("Arrows per chart (mean / max)", lambda l: f"{sc[l]['arrows']['mean']} / {sc[l]['arrows']['max']}"),
        ("Steps per answer path", lambda l: ", ".join(f"{k}: {v}" for k, v in sorted(sc[l]['hops_per_path'].items()))),
        ("Line crossings per chart (mean / max)", lambda l: f"{dr[l]['crossings']['mean']} / {dr[l]['crossings']['max']}"),
        ("Route bends per chart (mean)", lambda l: f"{dr[l]['bends']['mean']}"),
        ("Charts with a reverse-reading trap", lambda l: f"{100 * sc[l]['trap_share'].get('reverse_trap', 0):.0f}%"),
        ("Charts with upstream owners of the source", lambda l: f"{100 * sc[l]['trap_share'].get('upstream', 0):.0f}%"),
        ("Pixel-readback rejections during generation", lambda l: f"{ss[l]['rejections_by_stage'].get('pixel_readback', 0)}"),
        ("Duplicate scenes / overlap with frozen sets", lambda l: f"{ss[l]['unexpected_duplicate_scenes']} / {ss[l]['collisions_with_frozen_dataset']}"),
    ]
    for name, f in rows:
        L.append(f"| {name} | " + " | ".join(cell(l, f) for l in ("0", "1", "2")) + " |")
    L += ["", "Drawing statistics (crossings, bends) are measured on the frozen datasets, whose drawn geometry is "
          "stored; scene statistics are measured on every scale case.", ""]
    return "\n".join(L)


if __name__ == "__main__":
    audit()
    print((EVIDENCE / "DATA_QUALITY.md").read_text())

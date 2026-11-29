"""Frozen benchmark-v2 dataset (levels 1 and 2), same rules as v1.

Per level and family: 6 validated pool groups from a dedicated seed range. Held-out = first 2 by
sha256(group_id); diagnostic subset = first held-out group per family (redraw + edge-list text
controls). Everything is regenerated from seeds; the build refuses to overwrite a dataset that an
evaluation bundle already references.
"""

from __future__ import annotations

import json
import shutil
import time
from pathlib import Path

from .dataset import environment
from .factory import case_summary
from .factory2 import build_case2
from .paths import DATA, EVIDENCE
from .schema import FAMILIES, sha256_json
from .versions import VERSIONS_V2

POOL_SEED_START2 = {1: 5_000_000, 2: 6_000_000, 3: 8_000_000}  # 3: photographed pages (dataset-v5)
FAMILY_OFFSET = {"intermediary": 0, "single_path": 100_000, "two_path_total": 200_000}
POOL_PER_FAMILY2 = 6
HELDOUT_PER_FAMILY2 = 2


def build_dataset2(out: Path | None = None, levels=(1, 2)) -> dict:
    out = Path(out or DATA / "dataset-v2")
    if (out / "manifest.json").exists() and any(
            json.loads((b / "private" / "mapping.json").read_text()).get("manifest_hash") ==
            json.loads((out / "manifest.json").read_text())["manifest_hash"]
            for b in (EVIDENCE / "bundles").glob("*") if (b / "private" / "mapping.json").exists()):
        raise RuntimeError("dataset-v2 is frozen: a bundle references it")
    if out.exists():
        shutil.rmtree(out)
    (out / "images").mkdir(parents=True)
    (out / "prims").mkdir()
    t0 = time.time()
    records, held, diag, rejections = [], [], [], {}
    for lvl in levels:
        for fam in FAMILIES:
            pool = []
            seed = POOL_SEED_START2[lvl] + FAMILY_OFFSET[fam]
            while len(pool) < POOL_PER_FAMILY2:
                try:
                    c = build_case2(fam, seed, lvl, partition="pool")
                    pool.append(c)
                    for r in c.rejections:
                        k = f"L{lvl}:{r['stage']}:{r['reason']}"
                        rejections[k] = rejections.get(k, 0) + 1
                except RuntimeError:
                    rejections[f"L{lvl}:seed_exhausted"] = rejections.get(f"L{lvl}:seed_exhausted", 0) + 1
                seed += 1
            ordered = sorted(pool, key=lambda c: sha256_json(c.variants["base"].scene.group_id))
            for k, c in enumerate(ordered):
                part = "heldout" if k < HELDOUT_PER_FAMILY2 else "offline"
                rec = case_summary(c)
                rec.update(partition=part, level=lvl, traps=c.traps, selection_rank=k,
                           scan={v: getattr(x, "scan", None) for v, x in c.variants.items()})
                for v, var in c.variants.items():
                    var.key.partition = part
                    rec["variants"][v]["key"]["partition"] = part
                    (out / "images" / f"{var.key.item_id}.png").write_bytes(var.png)
                    (out / "prims" / f"{var.key.item_id}.json").write_text(json.dumps(var.prims))
                if part == "heldout":
                    held.append(c.case_id)
                    if k == 0:
                        diag.append(c.case_id)
                        rec["diagnostic"] = True
                records.append(rec)
    versions = dict(VERSIONS_V2)
    if 3 in levels:
        from .render2 import PHOTO_VERSION
        versions["photo"] = PHOTO_VERSION
    m = {"manifest_version": "1", "versions": versions, "environment": environment(),
         "built_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "build_seconds": round(time.time() - t0, 1),
         "selection_rule": "per level and family: sort validated pool by sha256(group_id); first 2 -> heldout; first "
                           "heldout -> diagnostic (redraw + edge-list text)",
         "controls": ["redraw_image", "edge_list_text"], "heldout_case_ids": held, "diagnostic_case_ids": diag,
         "rejections_by_reason": rejections, "cases": records}
    m["manifest_hash"] = sha256_json({k: v for k, v in m.items() if k not in ("built_at_utc", "build_seconds",
                                                                              "environment")})
    (out / "manifest.json").write_text(json.dumps(m, indent=1))
    return m


if __name__ == "__main__":
    mm = build_dataset2()
    print(json.dumps({k: mm[k] for k in ("heldout_case_ids", "diagnostic_case_ids", "rejections_by_reason",
                                         "manifest_hash", "build_seconds")}, indent=1))

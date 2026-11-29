"""Frozen compliance-pack dataset (benchmark v3: threshold screening, largest owner, no-path probe).

Same rules as v1/v2: per family, 6 validated pool groups from a dedicated seed range; held-out =
first 2 by sha256(group_id); diagnostic = first held-out group (redraw + edge-list text controls).
Prompt 2.0 (answer may be Yes/No; empty path list when there is no ownership path).
"""

from __future__ import annotations

import json
import shutil
import time
from pathlib import Path

from .dataset import environment
from .factory import case_summary
from .factory3 import build_case3
from .generator3 import GENERATOR3_VERSION, PACK_FAMILIES
from .paths import DATA, EVIDENCE
from .schema import sha256_json
from .versions import PARSER_VERSION, RENDERER2_VERSION, SCHEMA_VERSION

SEED0 = {"threshold_screen": 7_000_000, "largest_owner": 7_100_000, "no_path": 7_200_000}
POOL = 6
HELD = 2
VERSIONS_V3 = {"benchmark": "ps2-ownership-pack-3.0", "schema": SCHEMA_VERSION, "generator": GENERATOR3_VERSION,
               "renderer": RENDERER2_VERSION, "prompt": "2.0", "parser": PARSER_VERSION}


def build_dataset3(out: Path | None = None) -> dict:
    out = Path(out or DATA / "dataset-v3")
    if (out / "manifest.json").exists():
        h = json.loads((out / "manifest.json").read_text())["manifest_hash"]
        for b in (EVIDENCE / "bundles").glob("*/private/mapping.json"):
            if json.loads(b.read_text()).get("manifest_hash") == h:
                raise RuntimeError("dataset-v3 is frozen: a bundle references it")
        shutil.rmtree(out)
    (out / "images").mkdir(parents=True)
    (out / "prims").mkdir()
    t0 = time.time()
    recs, held, diag, rej = [], [], [], {}
    for fam in PACK_FAMILIES:
        pool, seed = [], SEED0[fam]
        while len(pool) < POOL:
            try:
                c = build_case3(fam, seed, partition="pool")
                pool.append(c)
                for r in c.rejections:
                    k = f"{fam}:{r['stage']}:{r['reason']}"
                    rej[k] = rej.get(k, 0) + 1
            except RuntimeError:
                rej[f"{fam}:seed_exhausted"] = rej.get(f"{fam}:seed_exhausted", 0) + 1
            seed += 1
        for k, c in enumerate(sorted(pool, key=lambda c: sha256_json(c.variants["base"].scene.group_id))):
            part = "heldout" if k < HELD else "offline"
            rec = case_summary(c)
            rec.update(partition=part, level=2, pack=True, traps=c.traps, selection_rank=k,
                       query=c.query, scan={v: getattr(x, "scan", None) for v, x in c.variants.items()})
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
            recs.append(rec)
    m = {"manifest_version": "1", "versions": VERSIONS_V3, "prompt_version": "2.0", "environment": environment(),
         "built_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "build_seconds": round(time.time() - t0, 1),
         "selection_rule": "per family: sort validated pool by sha256(group_id); first 2 -> heldout; first heldout -> "
                           "diagnostic (redraw + edge-list text)",
         "controls": ["redraw_image", "edge_list_text"], "heldout_case_ids": held, "diagnostic_case_ids": diag,
         "rejections_by_reason": rej, "cases": recs}
    m["manifest_hash"] = sha256_json({k: v for k, v in m.items() if k not in ("built_at_utc", "build_seconds",
                                                                              "environment")})
    (out / "manifest.json").write_text(json.dumps(m, indent=1))
    return m


if __name__ == "__main__":
    mm = build_dataset3()
    print(json.dumps({k: mm[k] for k in ("heldout_case_ids", "diagnostic_case_ids", "rejections_by_reason",
                                         "manifest_hash", "build_seconds")}, indent=1))

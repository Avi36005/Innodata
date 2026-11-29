"""Frozen hidden-stake dataset (abstention probe, prompt 2.1).

Per case: base (answerable), hidden_on (a stain hides a stake on the chain -> "Cannot determine"),
hidden_off (a stain hides a stake elsewhere -> same answer as base). Validated pool of 12 cases from a dedicated
seed range; held-out = the first 6 by sha256(group_id) -> 18 images per model. Same freeze rule as v1-v3.
"""

from __future__ import annotations

import json
import shutil
import time
from pathlib import Path

from .dataset import environment
from .factory import case_summary
from .factory4 import FAMILY4, VARIANTS4, build_case4
from .paths import DATA, EVIDENCE
from .render2 import SMUDGE_VERSION
from .schema import sha256_json
from .versions import GENERATOR2_VERSION, PARSER_VERSION, RENDERER2_VERSION, SCHEMA_VERSION

SEED0 = 9_100_000
POOL = 12
HELD = 6
VERSIONS_V4 = {"benchmark": "ps2-ownership-hidden-4.0", "schema": SCHEMA_VERSION, "generator": GENERATOR2_VERSION,
               "renderer": RENDERER2_VERSION, "smudge": SMUDGE_VERSION, "prompt": "2.1", "parser": PARSER_VERSION}


def build_dataset4(out: Path | None = None) -> dict:
    out = Path(out or DATA / "dataset-v4")
    if (out / "manifest.json").exists():
        h = json.loads((out / "manifest.json").read_text())["manifest_hash"]
        for b in (EVIDENCE / "bundles").glob("*/private/mapping.json"):
            if json.loads(b.read_text()).get("manifest_hash") == h:
                raise RuntimeError("dataset-v4 is frozen: a bundle references it")
        shutil.rmtree(out)
    (out / "images").mkdir(parents=True)
    (out / "prims").mkdir()
    t0 = time.time()
    pool, seed, rej = [], SEED0, {}
    while len(pool) < POOL:
        try:
            c = build_case4(seed, partition="pool")
            pool.append(c)
            for r in c.rejections:
                k = f"{r['stage']}:{r['reason']}"
                rej[k] = rej.get(k, 0) + 1
        except RuntimeError:
            rej["seed_exhausted"] = rej.get("seed_exhausted", 0) + 1
        seed += 1
    recs, held = [], []
    for k, c in enumerate(sorted(pool, key=lambda c: sha256_json(c.variants["base"].scene.group_id))):
        part = "heldout" if k < HELD else "offline"
        rec = case_summary(c)
        rec.update(partition=part, level=2, traps=c.traps, selection_rank=k,
                   scan={v: x.scan for v, x in c.variants.items()},
                   smudge={v: x.smudge for v, x in c.variants.items()},
                   hidden_edge={v: x.hidden_edge for v, x in c.variants.items()})
        for v, var in c.variants.items():
            var.key.partition = part
            rec["variants"][v]["key"]["partition"] = part
            (out / "images" / f"{var.key.item_id}.png").write_bytes(var.png)
            (out / "prims" / f"{var.key.item_id}.json").write_text(json.dumps(var.prims))
        if part == "heldout":
            held.append(c.case_id)
        recs.append(rec)
    m = {"manifest_version": "1", "versions": VERSIONS_V4, "prompt_version": "2.1", "family": FAMILY4,
         "variants": list(VARIANTS4), "environment": environment(),
         "built_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "build_seconds": round(time.time() - t0, 1),
         "selection_rule": "sort validated pool by sha256(group_id); first 6 -> heldout (base, hidden_on, hidden_off)",
         "controls": [], "heldout_case_ids": held, "diagnostic_case_ids": [], "rejections_by_reason": rej,
         "cases": recs}
    m["manifest_hash"] = sha256_json({k: v for k, v in m.items() if k not in ("built_at_utc", "build_seconds",
                                                                              "environment")})
    (out / "manifest.json").write_text(json.dumps(m, indent=1))
    return m


def plan_items4(manifest: dict) -> list:
    cases = {c["case_id"]: c for c in manifest["cases"]}
    items = []
    for cid in manifest["heldout_case_ids"]:
        for v in VARIANTS4:
            kd = cases[cid]["variants"][v]["key"]
            items.append({"condition": "full_image", "case_id": cid, "variant": v, "item_id": kd["item_id"],
                          "family": FAMILY4, "keys": [kd["item_id"]], "level": 2})
    return items


if __name__ == "__main__":
    mm = build_dataset4()
    print(json.dumps({k: mm[k] for k in ("heldout_case_ids", "rejections_by_reason", "manifest_hash",
                                         "build_seconds")}, indent=1))

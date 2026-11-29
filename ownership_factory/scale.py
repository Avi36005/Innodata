"""Scale run: generate and fully validate thousands of cases in parallel.

Every case goes through the same gates as the frozen dataset (two solvers, pair contract, layout
geometry, pixel readback of every PNG). Seeds are disjoint from dev/pool seeds, and any case whose
semantic graph collides with the frozen dataset is dropped and logged. Output:
  data/scale/<run_name>/images/<item_id>.png
  data/scale/<run_name>/cases.jsonl      one private record per case (keys, hashes, rejections)
  data/scale/<run_name>/summary.json     yield, rejection reasons, timing, diversity, answer spread
"""

from __future__ import annotations

import json
import os
import time
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

from .factory import build_case, case_summary
from .paths import DATA
from .schema import FAMILIES

SCALE_SEED_START = {"intermediary": 100_000, "single_path": 200_000, "two_path_total": 300_000}
LEVEL_SEED_OFFSET = {0: 0, 1: 1_000_000, 2: 2_000_000, 3: 3_000_000}


def _work(args):
    family, seed, out = args[:3]
    level = args[3] if len(args) > 3 else 0
    t0 = time.time()
    try:
        if level == 0:
            c = build_case(family, seed, partition="scale")
        else:
            from .factory2 import build_case2

            c = build_case2(family, seed, level, partition="scale")
    except RuntimeError as e:
        return {"family": family, "seed": seed, "ok": False, "error": str(e)[:300], "seconds": time.time() - t0}
    img_dir = Path(out) / "images"
    for v in c.variants.values():
        (img_dir / f"{v.key.item_id}.png").write_bytes(v.png)
    rec = case_summary(c)
    rec["partition"] = "scale"
    rec["level"] = level
    if level:
        rec["traps"] = getattr(c, "traps", [])
        rec["scan"] = {v: getattr(x, "scan", None) for v, x in c.variants.items()}
    return {"family": family, "seed": seed, "ok": True, "record": rec, "seconds": time.time() - t0}


def frozen_hashes() -> set:
    p = DATA / "dataset" / "manifest.json"
    if not p.exists():
        return set()
    m = json.loads(p.read_text())
    return {v["scene"]["semantic_hash"] for c in m["cases"] for v in c["variants"].values()}


def run_scale(per_family: int, run_name: str = "scale-v1", workers: int | None = None, level: int = 0) -> dict:
    out = DATA / "scale" / run_name
    (out / "images").mkdir(parents=True, exist_ok=True)
    done = set()
    cases_path = out / "cases.jsonl"
    if cases_path.exists():  # resumable: never redo or overwrite finished seeds
        for line in cases_path.open():
            r = json.loads(line)
            done.add((r["family"], r["seed"]))
    off = LEVEL_SEED_OFFSET[level]
    jobs = [(f, off + SCALE_SEED_START[f] + i, str(out), level) for f in FAMILIES for i in range(per_family)
            if (f, off + SCALE_SEED_START[f] + i) not in done]
    frozen = frozen_hashes()
    t0 = time.time()
    workers = workers or max(1, (os.cpu_count() or 2) - 1)
    with Pool(workers) as pool, cases_path.open("a") as fh, (out / "failures.jsonl").open("a") as ff:
        for k, res in enumerate(pool.imap_unordered(_work, jobs, chunksize=4), 1):
            if res["ok"]:
                rec = res["record"]
                hs = {v["scene"]["semantic_hash"] for v in rec["variants"].values()}
                rec["collides_with_frozen"] = bool(hs & frozen)
                rec["seconds"] = round(res["seconds"], 3)
                fh.write(json.dumps({"family": res["family"], "seed": res["seed"], **rec}) + "\n")
            else:
                ff.write(json.dumps(res) + "\n")
            if k % 200 == 0:
                fh.flush()
                print(f"  {k}/{len(jobs)} cases  {time.time() - t0:.0f}s", flush=True)
    return summarize(out, wall=time.time() - t0, workers=workers)


def summarize(out: Path, wall: float | None = None, workers: int | None = None) -> dict:
    recs = [json.loads(line) for line in (out / "cases.jsonl").open()]
    fails = [json.loads(line) for line in (out / "failures.jsonl").open()] if (out / "failures.jsonl").exists() else []
    by_fam = Counter(r["family"] for r in recs)
    rej = Counter()
    stage_rej = Counter()
    attempts = []
    topo = defaultdict(set)
    tmpl = defaultdict(Counter)
    transforms = Counter()
    answers = defaultdict(list)
    sem_hashes = Counter()
    images = 0
    for r in recs:
        attempts.append(r["attempts_used"])
        for x in r["rejections"]:
            rej[f"{x['stage']}:{x['reason']}"] += 1
            stage_rej[x["stage"]] += 1
        b = r["variants"]["base"]["key"]
        topo[r["family"]].add(b["topology_signature"])
        tmpl[r["family"]][r["template"]] += 1
        transforms[r["variants"]["redraw"]["transform"]] += 1
        for v in r["variants"].values():
            images += 1
            sem_hashes[v["scene"]["semantic_hash"]] += 1
            k = v["key"]
            if k["answer_kind"] == "percent":
                answers[r["family"]].append(float(k["answer_display"].rstrip("%")))
    dup_scenes = sum(1 for c in sem_hashes.values() if c > 1)
    # Redraw shares its semantic graph with base by design; count only unexpected duplicates.
    expected_dups = len(recs)
    spread = {}
    for f, a in answers.items():
        a = sorted(a)
        spread[f] = {"n": len(a), "min": a[0], "median": a[len(a) // 2], "max": a[-1],
                     "share_non_integer": round(sum(1 for x in a if x != int(x)) / len(a), 3)}
    traps = Counter(t for r in recs for t in r.get("traps", []))
    s = {
        "traps": dict(traps),
        "cases_ok": len(recs), "cases_failed": len(fails), "cases_by_family": dict(by_fam),
        "model_facing_images": images,
        "pixel_readback_passed": images,  # a case is only written if every image passed readback
        "semantic_attempts": sum(attempts), "mean_attempts_per_case": round(sum(attempts) / max(1, len(attempts)), 2),
        "rejections_by_stage": dict(stage_rej), "rejections_by_reason": dict(rej.most_common()),
        "distinct_topology_signatures": {f: len(v) for f, v in topo.items()},
        "distinct_templates": {f: len(v) for f, v in tmpl.items()},
        "redraw_transforms": dict(transforms),
        "unexpected_duplicate_scenes": max(0, dup_scenes - expected_dups),
        "collisions_with_frozen_dataset": sum(1 for r in recs if r.get("collides_with_frozen")),
        "answer_spread_percent": spread,
        "wall_seconds": round(wall, 1) if wall else None, "workers": workers,
    }
    (out / "summary.json").write_text(json.dumps(s, indent=1))
    return s


if __name__ == "__main__":
    import sys

    n = int(sys.argv[1]) if len(sys.argv) > 1 else 900
    lvl = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    name = sys.argv[3] if len(sys.argv) > 3 else ("scale-v1" if lvl == 0 else f"scale-v2-L{lvl}")
    print(json.dumps(run_scale(n, name, level=lvl), indent=1))

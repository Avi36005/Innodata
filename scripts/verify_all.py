"""Offline check of every recorded reply behind the published results. Read-only; never calls a model.

For each held-out run in evidence/report/summary.json it:
  1. re-hashes the raw reply log and compares it with the SHA-256 the report recorded,
  2. checks the log's append-only seals (no line was edited after sealing),
  3. re-hashes every image the model was sent and compares it with the frozen bundle's hash,
  4. re-grades every returned reply with the same scorer and compares the result with evidence/report/items.json.

Usage: .venv/bin/python scripts/verify_all.py        (a few seconds; exit code 0 only if everything matches)
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ownership_factory.guardrails import verify_seals  # noqa: E402
from ownership_factory.paths import EVIDENCE  # noqa: E402
from ownership_factory.runs import _keys_and_names  # noqa: E402
from ownership_factory.schema import sha256_bytes  # noqa: E402
from ownership_factory.scorer import grade  # noqa: E402

HIDDEN = ("gemini-3.5-flash",)  # incomplete run, never shown (same list as web/server.py)


def main() -> int:
    summary = json.loads((EVIDENCE / "report" / "summary.json").read_text())
    items = json.loads((EVIDENCE / "report" / "items.json").read_text())
    reported = {(i["run_id"], i["blind_id"]): i for i in items}
    keys, names = _keys_and_names()
    c: Counter = Counter()
    problems: list[str] = []
    image_ok: dict[str, bool] = {}

    for run_id in sorted(summary["heldout_runs"]):
        if any(h in run_id for h in HIDDEN):
            continue
        rdir = EVIDENCE / "runs" / run_id
        led = rdir / "attempts.jsonl"
        data = led.read_bytes()
        rec = summary.get("proof", {}).get(f"runs/{run_id}", {})
        c["runs"] += 1
        if rec.get("attempts_sha256") != sha256_bytes(data):
            problems.append(f"{run_id}: reply log hash differs from the report")
        seal_probs = verify_seals(led)
        if seal_probs:
            problems.append(f"{run_id}: seals: {'; '.join(seal_probs)[:200]}")
        meta = json.loads((rdir / "run.json").read_text())
        bdir = EVIDENCE / "bundles" / meta["bundle_id"]
        mapping = {i["blind_id"]: i for i in json.loads((bdir / "private" / "mapping.json").read_text())["items"]}
        for line in data.splitlines():
            a = json.loads(line)
            if a.get("status") != "returned":
                continue
            item = mapping.get(a["blind_id"])
            if item is None:
                problems.append(f"{run_id}/{a['blind_id']}: not in the frozen bundle")
                continue
            c["replies"] += 1
            if item.get("input_type") == "image":
                stem = item["stem"]
                if (meta["bundle_id"], stem) not in image_ok:
                    png = (bdir / "operator" / "items" / f"{stem}.png").read_bytes()
                    image_ok[(meta["bundle_id"], stem)] = sha256_bytes(png) == item["image_hash"]
                c["image checks"] += 1
                if not image_ok[(meta["bundle_id"], stem)]:
                    problems.append(f"{run_id}/{a['blind_id']}: image differs from the frozen hash")
            if item["condition"] == "labels_only_image" or item["keys"][0] not in keys:
                c["no answer key (diagnostic)"] += 1
                continue
            g = grade(keys[item["keys"][0]], a["raw_reply"], names[item["keys"][0]])
            r = reported.get((run_id, a["blind_id"]))
            if r is None:
                c["re-graded, not in the shown table"] += 1
                continue
            same = (g.value_ok, g.evidence_ok, g.joint_ok) == (r["value_ok"], r["evidence_ok"], r["joint_ok"])
            c["re-graded, same score" if same else "RE-GRADED, DIFFERENT"] += 1
            if not same:
                problems.append(f"{run_id}/{a['blind_id']}: re-grade differs from the report")

    print(f"runs {c['runs']} · replies {c['replies']} · unique images {len(image_ok)} · "
          + " · ".join(f"{k} {v}" for k, v in c.items() if k not in ("runs", "replies")))
    if problems:
        print(f"FAILED: {len(problems)} problem(s)")
        for p in problems[:30]:
            print("  -", p)
        return 1
    print("ALL MATCH: every reply log is sealed and unchanged, every image is the frozen one, every score re-grades the same.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

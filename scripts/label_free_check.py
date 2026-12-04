"""Label-free check: find wrong answers without looking at any answer key.

Every held-out case comes in three versions: the original chart, the same chart with one arrow moved (its answer is
different by construction), and a fresh drawing of the original (its answer is the same by construction). A model
that changes its answer when only the drawing changed, or keeps its answer when an arrow moved, has provably got at
least one of the three wrong, and we know that without reading the key. This script measures, over every model shown
in the report, how many cases with a wrong answer that rule catches and how many fully-right cases it flags by mistake.

Reads evidence/report/items.json and summary.json (written by `ofactory report`); writes evidence/report/label_free.json.
Usage: .venv/bin/python scripts/label_free_check.py
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "evidence" / "report"
HIDDEN = ("gemini-3.5-flash",)  # incomplete run, never shown (same list as web/server.py)


def wilson(k: int, n: int, z: float = 1.96) -> dict:
    if n == 0:
        return {"k": 0, "n": 0, "rate": None, "low": None, "high": None}
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return {"k": k, "n": n, "rate": round(p, 4), "low": round(c - h, 4), "high": round(c + h, 4)}


def norm(answer):
    if answer is None:
        return None
    a = str(answer).strip().replace(" ", "").rstrip("%")
    try:
        return round(float(a), 2)
    except ValueError:
        return a.lower()


def flagged(base, rewire, redraw) -> bool:
    """True when the three answers cannot all be right: no key needed."""
    b, r, d = norm(base), norm(rewire), norm(redraw)
    return None in (b, r, d) or b != d or b == r


def compute(summary: dict, items: list) -> dict:
    models = sorted(m for m, v in summary.get("headline_pairs", {}).items()
                    if v.get("pairs_completed") == v.get("scheduled_pairs") and not any(h in m for h in HIDDEN))
    keep = set(models)
    cases: dict = defaultdict(dict)
    for i in items:
        if i["model_label"] in keep and i["run_id"].startswith("kb") and i["condition"] in ("full_image", "redraw_image"):
            cases[(i["run_id"], i["case_id"])][i["variant"]] = i
    triples = [v for v in cases.values() if {"base", "rewire", "redraw"} <= set(v)]
    pairs = [v for v in cases.values() if {"base", "rewire"} <= set(v)]

    wrong = [v for v in triples if not all(v[k]["value_ok"] for k in ("base", "rewire", "redraw"))]
    right = [v for v in triples if all(v[k]["value_ok"] for k in ("base", "rewire", "redraw"))]
    ans = lambda v, k: v[k]["parsed_answer"]  # noqa: E731
    caught = sum(flagged(ans(v, "base"), ans(v, "rewire"), ans(v, "redraw")) for v in wrong)
    false_alarms = sum(flagged(ans(v, "base"), ans(v, "rewire"), ans(v, "redraw")) for v in right)

    answered = [v for v in triples if ans(v, "base") is not None and ans(v, "redraw") is not None]
    kept = sum(norm(ans(v, "base")) == norm(ans(v, "redraw")) for v in answered)
    both = [v for v in pairs if ans(v, "base") is not None and ans(v, "rewire") is not None]
    moved = sum(norm(ans(v, "base")) != norm(ans(v, "rewire")) for v in both)

    per_model = {}
    for m in models:
        mw = [v for v in wrong if v["base"]["model_label"] == m]
        per_model[m] = {"cases": sum(v["base"]["model_label"] == m for v in triples), "cases_with_a_wrong_answer": len(mw),
                        "caught_without_key": sum(flagged(ans(v, "base"), ans(v, "rewire"), ans(v, "redraw")) for v in mw)}
    return {
        "what": "Wrong answers found without any answer key: a redraw must keep the answer, a moved arrow must change it.",
        "models": len(models),
        "report_generated_utc": summary.get("generated_utc"),
        "cases_with_all_three_versions": len(triples),
        "caught_without_key": wilson(caught, len(wrong)),
        "false_alarms_on_fully_right_cases": {"k": false_alarms, "n": len(right)},
        "redraw_kept_the_same_answer": wilson(kept, len(answered)),
        "answer_moved_with_the_arrow": wilson(moved, len(both)),
        "intervals": "Wilson 95%",
        "per_model": per_model,
        "recompute_command": ".venv/bin/python scripts/label_free_check.py",
    }


def main() -> None:
    summary = json.loads((REPORT / "summary.json").read_text())
    items = json.loads((REPORT / "items.json").read_text())
    out = compute(summary, items)
    (REPORT / "label_free.json").write_text(json.dumps(out, indent=1) + "\n")
    c, f = out["caught_without_key"], out["false_alarms_on_fully_right_cases"]
    print(f"{out['models']} models · caught without a key: {c['k']}/{c['n']} ({100 * c['rate']:.1f}%, "
          f"95% CI {100 * c['low']:.1f}–{100 * c['high']:.1f}%) · false alarms {f['k']}/{f['n']}")


if __name__ == "__main__":
    main()

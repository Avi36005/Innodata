"""Statistics over the large local scale runs (evidence/scale_runs/*), recomputed from scores.jsonl.

For every run: per-case pair results (original + one-arrow change), redraw stability, answer sensitivity,
accuracy by difficulty factor (hops, entities, arrows, traps, family) with Wilson 95% intervals, a case-level
bootstrap interval for the headline, and an exact McNemar test (original right vs changed right, paired).

    python -m ownership_factory.scale_analysis
writes evidence/scale_analysis/{summary.json, SCALE_ANALYSIS.md, breaking_point.svg}.
"""

from __future__ import annotations

import json
import math
import random
from collections import defaultdict

from .paths import DATA, EVIDENCE

OUT = EVIDENCE / "scale_analysis"


def wilson(k: int, n: int, z: float = 1.96):
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return {"k": k, "n": n, "pct": round(100 * p, 1), "lo": round(100 * max(0, c - h), 1), "hi": round(100 * min(1, c + h), 1)}


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value for discordant counts b, c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return round(min(1.0, 2 * p), 6)


def bootstrap(values: list, reps: int = 5000, seed: int = 0):
    if not values:
        return None
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(values[rng.randrange(n)] for _ in range(n)) / n for _ in range(reps))
    return {"lo": round(100 * means[int(0.025 * reps)], 1), "hi": round(100 * means[int(0.975 * reps) - 1], 1)}


def _case_meta(scale_run: str) -> dict:
    meta = {}
    for line in (DATA / "scale" / scale_run / "cases.jsonl").open():
        r = json.loads(line)
        b = r["variants"]["base"]
        hops = max(len(c["path"]) - 1 for c in b["key"]["contributions"]) if b["key"].get("contributions") else None
        meta[r["case_id"]] = {"family": r["family"], "level": r.get("level", 0), "hops": hops,
                              "entities": len(b["scene"]["entities"]), "arrows": len(b["scene"]["edges"]),
                              "traps": len(r.get("traps") or []), "template": r.get("template")}
    return meta


def _bucket(v, edges):
    for lo, hi, name in edges:
        if v is not None and lo <= v <= hi:
            return name
    return "other"


def analyse_run(run_id: str) -> dict | None:
    d = EVIDENCE / "scale_runs" / run_id
    sp = d / "scores.jsonl"
    if not sp.exists():
        return None
    ident = json.loads((d / "run.json").read_text())
    meta = _case_meta(ident["scale_run"])
    cases = defaultdict(dict)
    for line in sp.open():
        x = json.loads(line)
        cases[x["case_id"]][x["variant"]] = x
    pairs = {c: v for c, v in cases.items() if "base" in v and "rewire" in v}
    both = [1 if v["base"]["joint_ok"] and v["rewire"]["joint_ok"] else 0 for v in pairs.values()]
    b_only = sum(1 for v in pairs.values() if v["base"]["joint_ok"] and not v["rewire"]["joint_ok"])
    r_only = sum(1 for v in pairs.values() if v["rewire"]["joint_ok"] and not v["base"]["joint_ok"])
    moved = [v for v in pairs.values() if v["base"]["parse_status"] == "ok" and v["rewire"]["parse_status"] == "ok"]
    sens = sum(1 for v in moved if v["base"].get("normalized_answer") != v["rewire"].get("normalized_answer"))
    red = [v for v in cases.values() if "base" in v and "redraw" in v
           and v["base"]["parse_status"] == "ok" and v["redraw"]["parse_status"] == "ok"]
    stable = sum(1 for v in red if v["base"].get("normalized_answer") == v["redraw"].get("normalized_answer"))
    items = [x for v in cases.values() for k, x in v.items() if k in ("base", "rewire")]
    factors = {
        "family": lambda m: m["family"],
        "hops (longest reference path)": lambda m: str(m["hops"]),
        "companies on chart": lambda m: _bucket(m["entities"], [(0, 6, "4-6"), (7, 9, "7-9"), (10, 12, "10-12"), (13, 99, "13+")]),
        "arrows on chart": lambda m: _bucket(m["arrows"], [(0, 7, "≤7"), (8, 11, "8-11"), (12, 15, "12-15"), (16, 99, "16+")]),
        "traps": lambda m: str(min(m["traps"], 3)) + ("+" if m["traps"] >= 3 else ""),
    }
    by = {}
    for fname, fn in factors.items():
        acc = defaultdict(lambda: [0, 0, 0, 0])  # joint k, n, pair k, pair n
        for x in items:
            m = meta.get(x["case_id"])
            if m:
                a = acc[fn(m)]
                a[0] += bool(x["joint_ok"])
                a[1] += 1
        for c, v in pairs.items():
            m = meta.get(c)
            if m:
                a = acc[fn(m)]
                a[2] += bool(v["base"]["joint_ok"] and v["rewire"]["joint_ok"])
                a[3] += 1
        by[fname] = {k: {"item_joint": wilson(a[0], a[1]), "pair_both": wilson(a[2], a[3])} for k, a in sorted(acc.items())}
    fails = defaultdict(int)
    for x in items:
        if not x["joint_ok"]:
            fails[x.get("failure_category") or x["parse_status"]] += 1
    import re

    fmt = [x for x in items if x.get("value_detail") == "missing_percent_sign"]
    fmt_right = 0
    for x in fmt:  # would a lenient grader have accepted the number? (e.g. 0.135 or 13.5 for 13.50%)
        try:
            v = float(re.sub(r"[^0-9.]", "", str(x["parsed_answer"])))
            ref = float(str(x["reference_answer"]).rstrip("%"))
            fmt_right += abs(v - ref) <= 0.01 or abs(100 * v - ref) <= 0.01
        except ValueError:
            pass
    name_items = [x for x in items if x["family"] == "intermediary"]
    strict_check = {"missing_percent_sign": len(fmt), "of_which_numerically_right": fmt_right,
                    "name_question_answered_with_a_number": wilson(
                        sum(1 for x in name_items if x.get("value_detail") == "number_for_name_question"), len(name_items))}
    return {
        "strict_format_check": strict_check,
        "run_id": run_id, "model_label": ident["model_label"], "model_version": ident.get("model_version"),
        "scale_run": ident["scale_run"], "settings": ident["settings"], "cases_scored": len(cases),
        "pairs": len(pairs),
        "headline_pairs_both_right": {**(wilson(sum(both), len(both)) or {}), "bootstrap95": bootstrap(both)},
        "original_right_changed_wrong": b_only, "changed_right_original_wrong": r_only,
        "mcnemar_p": mcnemar_exact(b_only, r_only),
        "answer_moved_with_arrow": wilson(sens, len(moved)),
        "redraw_kept_answer": wilson(stable, len(red)),
        "item_joint": wilson(sum(bool(x["joint_ok"]) for x in items), len(items)),
        "item_answer": wilson(sum(bool(x["value_ok"]) for x in items), len(items)),
        "item_path": wilson(sum(bool(x["evidence_ok"]) for x in items), len(items)),
        "by_factor": by, "failure_categories": dict(sorted(fails.items(), key=lambda t: -t[1])),
    }


def _fmt(w):
    return "—" if not w else f"{w['pct']}% ({w['k']}/{w['n']}; {w['lo']}–{w['hi']})"


def figure(summary: dict) -> str:
    """Item answer-and-path accuracy by hop count, one line per run (Wilson intervals as bars)."""
    runs = [r for r in summary["runs"].values() if r]
    hops = sorted({int(h) for r in runs for h in r["by_factor"]["hops (longest reference path)"] if h.isdigit()})
    if not hops:
        return ""
    W, H, L, B, T = 640, 360, 60, 50, 30
    x = lambda i: L + (W - L - 30) * (i / max(1, len(hops) - 1))
    y = lambda p: T + (H - T - B) * (1 - p / 100)
    cols = ["#1f4e79", "#c0504d", "#4f8f3a", "#8064a2", "#d08a2a"]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<text x="{L}" y="18" font-size="13" font-weight="600">Answer and path both right, by hops in the ownership chain</text>']
    for p in (0, 25, 50, 75, 100):
        s.append(f'<line x1="{L}" x2="{W - 30}" y1="{y(p)}" y2="{y(p)}" stroke="#ddd"/><text x="{L - 8}" y="{y(p) + 4}" text-anchor="end">{p}%</text>')
    for i, h in enumerate(hops):
        s.append(f'<text x="{x(i)}" y="{H - B + 18}" text-anchor="middle">{h}</text>')
    s.append(f'<text x="{(W + L) / 2}" y="{H - 12}" text-anchor="middle">hops (arrows on the longest correct path)</text>')
    for j, r in enumerate(runs):
        c = cols[j % len(cols)]
        pts = []
        for i, h in enumerate(hops):
            w = r["by_factor"]["hops (longest reference path)"].get(str(h), {}).get("item_joint")
            if w and w["n"] >= 10:
                pts.append((x(i), y(w["pct"])))
                s.append(f'<line x1="{x(i)}" x2="{x(i)}" y1="{y(w["lo"])}" y2="{y(w["hi"])}" stroke="{c}" stroke-opacity=".5"/>')
        if pts:
            s.append(f'<polyline fill="none" stroke="{c}" stroke-width="2" points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}"/>')
            s.append(f'<text x="{W - 32}" y="{T + 14 + 16 * j}" text-anchor="end" fill="{c}">{r["model_label"]} · {r["scale_run"]}</text>')
    s.append("</svg>")
    return "\n".join(s)


def build() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    runs = {}
    base = EVIDENCE / "scale_runs"
    for d in sorted(base.iterdir()) if base.exists() else []:
        if (d / "run.json").exists() and json.loads((d / "run.json").read_text()).get("budget_retry_of"):
            continue  # budget retries are reported only in the report's budget check, never as their own run
        r = analyse_run(d.name)
        if r:
            runs[d.name] = r
    summary = {"recompute_command": "python -m ownership_factory.scale_analysis", "runs": runs}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    (OUT / "breaking_point.svg").write_text(figure(summary))
    L = ["# Scale analysis (recomputed from scores.jsonl)", "",
         "Percentages are `k/n` with Wilson 95% intervals. A *pair* is an original chart and its one-arrow change; "
         "it counts only if the answer AND the path are right on both. The bootstrap interval resamples cases. "
         "McNemar compares, within the same pairs, how often only the original or only the changed chart was right.", ""]
    for rid, r in runs.items():
        hp = r["headline_pairs_both_right"]
        L += [f"## {r['model_label']} · `{r['scale_run']}` · run `{rid}`", "",
              f"- **Pairs right on both images: {_fmt(hp)}**; bootstrap 95% {hp.get('bootstrap95')}",
              f"- Items: answer {_fmt(r['item_answer'])}; path {_fmt(r['item_path'])}; both {_fmt(r['item_joint'])}",
              f"- Answer moved when the arrow moved: {_fmt(r['answer_moved_with_arrow'])}",
              f"- Redraw kept the same answer: {_fmt(r['redraw_kept_answer'])}",
              f"- Only original right: {r['original_right_changed_wrong']} · only changed right: "
              f"{r['changed_right_original_wrong']} · exact McNemar p = {r['mcnemar_p']}",
              f"- Failure categories: {r['failure_categories']}",
              f"- Strict-format check: {r['strict_format_check']['missing_percent_sign']} answers lacked a % sign, of which "
              f"{r['strict_format_check']['of_which_numerically_right']} were numerically right (the cost of strict format). "
              f"Name questions answered with a number instead of a company: "
              f"{_fmt(r['strict_format_check']['name_question_answered_with_a_number'])}", ""]
        for fname, rows in r["by_factor"].items():
            L += [f"**By {fname}**", "", "| Bucket | Items: answer and path right | Pairs right on both |", "|---|---|---|"]
            L += [f"| {k} | {_fmt(v['item_joint'])} | {_fmt(v['pair_both'])} |" for k, v in rows.items()]
            L.append("")
    (OUT / "SCALE_ANALYSIS.md").write_text("\n".join(L))
    return {rid: {"pairs": r["pairs"], "both": r["headline_pairs_both_right"].get("pct")} for rid, r in runs.items()}


if __name__ == "__main__":
    print(build())

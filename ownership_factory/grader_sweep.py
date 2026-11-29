"""Grader stress test: generated correct replies must pass; generated faulty replies must be caught.

For every task key (frozen datasets v1–v3 and every scale set) we build the correct reply from the key and then
apply named operators. Equivalence operators must still be graded correct (no false negatives on harmless
format changes the contract allows). Fault operators must be graded wrong on the field they damage (no false
positives). Any surprise is listed with the exact reply so it can be inspected.

    python -m ownership_factory.grader_sweep [--max-per-set N]
writes evidence/grader_sweep/{summary.json, GRADER_SWEEP.md, surprises.jsonl}.
"""

from __future__ import annotations

import argparse
import json
import random
import time
from collections import Counter, defaultdict
from fractions import Fraction

from .paths import DATA, EVIDENCE
from .schema import TaskKey, round_half_up
from .scorer import grade
from .versions import PARSER_VERSION

OUT = EVIDENCE / "grader_sweep"


def _keys():
    """Yield (source, key_dict, names) for every variant key we have."""
    from .dataset import load_manifest

    for ds in ("dataset", "dataset-v2", "dataset-v3"):
        p = DATA / ds / "manifest.json"
        if not p.exists():
            continue
        for c in load_manifest(p)["cases"]:
            for v in c["variants"].values():
                if "key" in v and "scene" in v:
                    yield ds, v["key"], sorted(v["scene"]["entities"].values())
    base = DATA / "scale"
    for d in sorted(base.iterdir()) if base.exists() else []:
        cp = d / "cases.jsonl"
        if not cp.exists():
            continue
        for line in cp.open():
            r = json.loads(line)
            for v in r["variants"].values():
                yield f"scale/{d.name}", v["key"], sorted(v["scene"]["entities"].values())


def _reply(answer, paths, fence=False, indent=None, order=("answer", "paths")):
    obj = {k: (answer if k == "answer" else paths) for k in order}
    s = json.dumps(obj, indent=indent, ensure_ascii=False)
    return f"```json\n{s}\n```" if fence else s


def _pct(fr: Fraction) -> str:
    return f"{round_half_up(fr, 2)}%"


def cases_for(k: dict, names: list, rng: random.Random):
    """Return list of (operator, kind, raw_reply, expect) with expect = (value_ok, evidence_ok) or 'parse_fail'."""
    ans, paths = k["answer_display"], [list(p) for p in k["paths"]]
    kind = k["answer_kind"]
    out = []
    E = lambda op, raw: out.append((op, "equivalence", raw, (True, True)))
    F = lambda op, raw, exp: out.append((op, "fault", raw, exp))
    E("exact", _reply(ans, paths))
    E("fenced_json", _reply(ans, paths, fence=True))
    E("pretty_printed_reordered", _reply(ans, paths, indent=2, order=("paths", "answer")))
    if kind == "name":
        E("uppercase_name", _reply(ans.upper(), paths))
    if kind == "yesno":
        E("lowercase_yes_no", _reply(ans.lower(), paths))
    if kind == "percent":
        if ans.endswith("0%") and "." in ans:
            E("dropped_trailing_zero", _reply(ans[:-2] + "%", paths))
        E("space_before_percent", _reply(ans[:-1] + " %", paths))
    if len(paths) >= 2:
        E("paths_reordered", _reply(ans, list(reversed(paths))))
    others = [n for n in names if n.casefold() != ans.casefold()]
    # value faults
    if kind == "percent":
        gold = Fraction(*map(int, k["answer_exact"].split("/")))
        F("value_plus_0.01", _reply(_pct(gold + Fraction(1, 100)), paths), (False, True))
        if gold != 0:
            F("fraction_not_percent", _reply(str(round(float(gold) / 100, 4)), paths), (False, True))
            F("value_times_10", _reply(_pct(gold * 10), paths), (False, True))
        contribs = [Fraction(*map(int, c["exact"].split("/"))) for c in k.get("contributions") or []]
        if len(contribs) >= 2:
            early = sum(Fraction(str(round_half_up(c, 2))) for c in contribs)
            if round_half_up(early, 2) != round_half_up(gold, 2):
                F("rounded_each_path_early", _reply(_pct(early), paths), (False, True))
            F("only_first_path_value", _reply(_pct(contribs[0]), paths), (False, True))
            F("max_instead_of_sum", _reply(_pct(max(contribs)), paths), (False, True)) \
                if round_half_up(max(contribs), 2) != round_half_up(gold, 2) else None
    elif kind == "name":
        if others:
            F("wrong_company", _reply(rng.choice(others), paths), (False, True))
        F("number_for_name", _reply("12.50%", paths), (False, True))
    elif kind == "yesno":
        F("flipped_decision", _reply("No" if ans == "Yes" else "Yes", paths), (False, True))
        F("percent_for_yes_no", _reply(_pct(Fraction(*map(int, k["answer_exact"].split("/")))), paths), (False, True))
    # path faults
    if not paths:  # no-path item: any invented path must be caught
        src, tgt = k["source_name"], k["target_name"]
        F("invented_direct_path", _reply(ans, [[src, tgt]]), (True, False))
        if others:
            mid = rng.choice([n for n in others if n not in (src, tgt)] or others)
            F("invented_two_hop_path", _reply(ans, [[src, mid, tgt]]), (True, False))
    else:
        p0 = paths[0]
        F("reversed_path", _reply(ans, [list(reversed(p0))] + paths[1:]), (True, False))
        F("no_paths", _reply(ans, []), (True, False))
        F("duplicated_path", _reply(ans, paths + [p0]), (True, False))
        if len(p0) > 2:
            F("dropped_intermediate", _reply(ans, [[p0[0], p0[-1]]] + paths[1:]), (True, False))
            subs = [n for n in names if n not in p0]
            if subs:
                q = list(p0)
                q[rng.randrange(1, len(q) - 1)] = rng.choice(subs)
                if tuple(q) not in {tuple(p) for p in paths}:
                    F("substituted_intermediate", _reply(ans, [q] + paths[1:]), (True, False))
        if len(paths) >= 2:
            F("missing_second_path", _reply(ans, paths[:1]), (True, False))
        extra_mid = [n for n in names if n not in (p0[0], p0[-1])]
        if extra_mid:
            ex = [p0[0], rng.choice(extra_mid), p0[-1]]
            if tuple(ex) not in {tuple(p) for p in paths}:
                F("extra_invented_path", _reply(ans, paths + [ex]), (True, False))
        F("unknown_company_in_path", _reply(ans, [[p0[0], "Zzyzx Phantom Holdings", p0[-1]]]), (True, False))
    # contract faults: strict parser must refuse
    good = _reply(ans, paths)
    F("prose_before_json", "Here is my answer: " + good, "parse_fail")
    F("two_json_objects", good + "\n" + good, "parse_fail")
    F("truncated_json", good[: max(1, len(good) // 2)], "parse_fail")
    F("duplicate_answer_field", good[:-1] + f', "answer": {json.dumps(ans)}}}', "parse_fail")
    F("missing_paths_field", json.dumps({"answer": ans}), "parse_fail")
    F("empty_reply", "", "parse_fail")
    return out


def run(max_per_set: int | None = None, seed: int = 0) -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    t0 = time.time()
    per_op = defaultdict(Counter)
    per_src = Counter()
    surprises = []
    seen = Counter()
    n_keys = 0
    for src, kd, names in _keys():
        if max_per_set is not None and seen[src] >= max_per_set:
            continue
        seen[src] += 1
        n_keys += 1
        key = TaskKey.from_dict(kd)
        for op, kind, raw, exp in cases_for(kd, names, rng):
            g = grade(key, raw, names)
            if exp == "parse_fail":
                ok = g.parse_status != "ok" and not g.joint_ok
            else:
                ok = (bool(g.value_ok), bool(g.evidence_ok)) == exp
            per_op[(kind, op)]["passed" if ok else "surprise"] += 1
            per_src[src] += 1
            if not ok and len(surprises) < 500:
                surprises.append({"source": src, "item_id": kd["item_id"], "family": kd["family"], "operator": op,
                                  "expected": exp, "got": {"parse": g.parse_status, "value_ok": g.value_ok,
                                                           "evidence_ok": g.evidence_ok, "value_detail": g.value_detail,
                                                           "evidence_detail": g.evidence_detail}, "reply": raw[:400]})
    total = sum(sum(c.values()) for c in per_op.values())
    bad = sum(c["surprise"] for c in per_op.values())
    summary = {"parser_version": PARSER_VERSION, "keys": n_keys, "checks": total, "surprises": bad,
               "faults_checked": sum(sum(c.values()) for (k, _), c in per_op.items() if k == "fault"),
               "equivalences_checked": sum(sum(c.values()) for (k, _), c in per_op.items() if k == "equivalence"),
               "by_operator": {f"{k}:{op}": dict(c) for (k, op), c in sorted(per_op.items())},
               "checks_by_source": dict(per_src), "seconds": round(time.time() - t0, 1),
               "recompute_command": "python -m ownership_factory.grader_sweep"}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1))
    with (OUT / "surprises.jsonl").open("w") as f:
        for s in surprises:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    L = ["# Grader stress test", "",
         f"Parser {PARSER_VERSION}. **{total:,} generated replies** over **{n_keys:,} task keys** "
         f"({summary['faults_checked']:,} faulty, {summary['equivalences_checked']:,} harmless rewrites). "
         f"**Surprises: {bad}.**", "",
         "A *fault* must be graded wrong on the field it damages (or refused by the strict parser). An *equivalence* "
         "(fenced JSON, key order, case, trailing zero, path order) must still be graded right.", "",
         "| Kind | Operator | Passed | Surprises |", "|---|---|---|---|"]
    L += [f"| {k} | {op} | {c['passed']:,} | {c['surprise']} |" for (k, op), c in sorted(per_op.items())]
    L += ["", "Sources: " + ", ".join(f"{s} {n:,}" for s, n in per_src.items()),
          "", "Every surprise (if any) is in `surprises.jsonl` with the exact reply."]
    (OUT / "GRADER_SWEEP.md").write_text("\n".join(L))
    return {k: summary[k] for k in ("keys", "checks", "surprises", "seconds")}


def self_check(per_set: int = 40) -> dict:
    """Prove the sweep has teeth: plant broken graders and require the sweep to flag each one."""
    from . import scorer

    real_paths, real_value = scorer.grade_paths, scorer.grade_value

    def paths_ignore_direction(key, paths, names):
        ok, d = real_paths(key, [p if tuple(reversed(p)) not in {tuple(q) for q in key.paths} else list(reversed(p))
                                 for p in paths], names)
        return ok, d

    def paths_subset_ok(key, paths, names):
        ok, d = real_paths(key, paths, names)
        return (ok or d == "missing_path"), d

    def paths_endpoints_only(key, paths, names):
        gold_ends = {(p[0].casefold(), p[-1].casefold()) for p in key.paths}
        if not key.paths:
            return real_paths(key, paths, names)
        return bool(paths) and all((p[0].casefold(), p[-1].casefold()) in gold_ends for p in paths), "planted"

    def value_tolerance_0_05(key, answer, names):
        ok, d = real_value(key, answer, names)
        if not ok and key.answer_kind == "percent" and answer.strip().endswith("%"):
            try:
                gold = Fraction(*map(int, key.answer_exact.split("/")))
                return abs(float(answer.strip().rstrip("% ")) - float(gold)) <= 0.05, "planted"
            except ValueError:
                pass
        return ok, d

    def value_accepts_fraction(key, answer, names):
        ok, d = real_value(key, answer, names)
        if d == "missing_percent_sign":
            return True, "planted"
        return ok, d

    planted = {"ignores_arrow_direction": ("grade_paths", paths_ignore_direction),
               "accepts_missing_path": ("grade_paths", paths_subset_ok),
               "checks_only_path_endpoints": ("grade_paths", paths_endpoints_only),
               "value_tolerance_0.05pp": ("grade_value", value_tolerance_0_05),
               "accepts_fraction_without_percent": ("grade_value", value_accepts_fraction)}
    res = {}
    for name, (attr, fn) in planted.items():
        setattr(scorer, attr, fn)
        try:
            r = run(per_set, seed=1)
        finally:
            scorer.grade_paths, scorer.grade_value = real_paths, real_value
        res[name] = {"surprises": r["surprises"], "caught": r["surprises"] > 0}
    clean = run(per_set, seed=1)
    res["real_grader"] = {"surprises": clean["surprises"], "caught": None}
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-per-set", type=int)
    a = ap.parse_args()
    sc = self_check()
    print("self-check (planted broken graders):", sc)
    out = run(a.max_per_set)
    s = json.loads((OUT / "summary.json").read_text())
    s["self_check_planted_bugs"] = sc
    (OUT / "summary.json").write_text(json.dumps(s, indent=1))
    md = (OUT / "GRADER_SWEEP.md").read_text()
    md += "\n\n## Self-check: does the sweep catch a broken grader?\n\n| Planted bug | Surprises flagged | Caught |\n|---|---|---|\n"
    md += "\n".join(f"| {k} | {v['surprises']} | {'—' if v['caught'] is None else ('yes' if v['caught'] else '**NO**')} |"
                    for k, v in sc.items())
    (OUT / "GRADER_SWEEP.md").write_text(md + "\n")
    print(out)

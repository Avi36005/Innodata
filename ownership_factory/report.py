"""Stage 6: recompute every reported number from raw evidence with one command (`ofactory report`).

Inputs : evidence/runs/*/{run.json,scores.jsonl}  (frozen held-out bundle runs)
         evidence/scale_runs/*/{run.json,scores.jsonl}  (large local runs on the scale set)
Outputs: evidence/report/summary.json  machine-readable cohorts with numerators and denominators
         evidence/report/items.json    per-item records used by the web app's Model results view
         evidence/report/FINDINGS.md   human-readable findings (numbers only from summary.json)
         evidence/report/figure_joint_by_family.svg
Rules: the base graph group is the independent unit; an empty cohort shows "pending", never 0%;
scorer fixtures are never part of these tables; labels-only rows never enter main totals.
"""

from __future__ import annotations

import json
import re
import time
from collections import Counter, defaultdict

from .guardrails import display_reply
from .paths import DATA, EVIDENCE
from .schema import FAMILIES, FAMILY_LABELS
from .sets import SETS, label as set_label
from .versions import PARSER_VERSION, VERSIONS

OUT = EVIDENCE / "report"


def _load_runs(kind_dir: str) -> dict:
    runs = {}
    base = EVIDENCE / kind_dir
    if not base.exists():
        return runs
    for d in sorted(base.iterdir()):
        if (d / "run.json").exists() and (d / "scores.jsonl").exists():
            runs[d.name] = {"meta": json.loads((d / "run.json").read_text()),
                            "rows": [json.loads(x) for x in (d / "scores.jsonl").open()]}
    return runs


def ledger_cost_by_run() -> dict:
    """Actual spend per run from the spend ledger (the only source of truth; run.json holds no running total)."""
    from .guardrails import SPEND_LEDGER
    out = {}
    if SPEND_LEDGER.exists():
        for line in SPEND_LEDGER.open():
            if line.strip():
                r = json.loads(line)
                out[r["run_id"]] = out.get(r["run_id"], 0.0) + (r.get("cost_usd") or 0.0)
    return {k: round(v, 4) for k, v in out.items()}


def frac(n, d):
    return {"n": n, "d": d, "pct": None if d == 0 else round(100 * n / d, 1)}


def _cohort(rows):
    """Main metrics over scheduled full-image rows (unanswered counts as incorrect end-to-end)."""
    sched = len(rows)
    ans = [r for r in rows if r.get("coverage") in (None, "answered")]
    ok = [r for r in ans if r.get("parse_status") == "ok"]
    return {
        "scheduled": sched,
        "answered": len(ans),
        "unrun": sum(1 for r in rows if r.get("coverage") == "unrun"),
        "infrastructure_error": sum(1 for r in rows if r.get("coverage") == "infrastructure_error"),
        "invalid_or_refusal": len(ans) - len(ok),
        "truncated": sum(1 for r in ans if r.get("done_reason") == "length"),
        "answer_correct": frac(sum(1 for r in ans if r.get("value_ok")), sched),
        "evidence_correct": frac(sum(1 for r in ans if r.get("evidence_ok")), sched),
        "joint_correct": frac(sum(1 for r in ans if r.get("joint_ok")), sched),
        "joint_correct_valid_only": frac(sum(1 for r in ok if r.get("joint_ok")), len(ok)),
        "secondary_format_lenient_joint": frac(sum(1 for r in ans if (r.get("lenient") or {}).get("joint_ok")), sched),
        "secondary_format_lenient_answer": frac(sum(1 for r in ans if (r.get("lenient") or {}).get("value_ok")), sched),
        "answer_only": sum(1 for r in ans if r.get("failure_category") == "answer_only"),
        "evidence_only": sum(1 for r in ans if r.get("failure_category") == "evidence_only"),
        "failure_categories": dict(Counter(r.get("failure_category") or r.get("coverage") for r in rows)),
        "evidence_details": dict(Counter(r.get("evidence_detail") for r in ans if r.get("parse_status") == "ok"
                                         and not r.get("evidence_ok"))),
    }


def _pairs(rows, a="base", b="rewire"):
    by = defaultdict(dict)
    for r in rows:
        by[r["case_id"]][r["variant"]] = r
    eligible = [c for c, v in by.items() if a in v and b in v]
    both_joint = sum(1 for c in eligible if by[c][a].get("joint_ok") and by[c][b].get("joint_ok"))
    parse_both = [c for c in eligible if by[c][a].get("parse_status") == "ok" and by[c][b].get("parse_status") == "ok"]
    changed = sum(1 for c in parse_both if by[c][a].get("normalized_answer") != by[c][b].get("normalized_answer"))
    out = {"eligible_pairs": len(eligible), "both_jointly_correct": frac(both_joint, len(eligible)),
           "pairs_both_parseable": len(parse_both), "answer_changed": frac(changed, len(parse_both))}
    if b == "redraw":
        out["answer_stable"] = frac(len(parse_both) - changed, len(parse_both))
        out["correct_and_stable"] = out.pop("both_jointly_correct")
        out.pop("answer_changed")
    return out


def _by_family(rows):
    return {f: _cohort([r for r in rows if r["family"] == f]) for f in FAMILIES if any(r["family"] == f for r in rows)}


def _examples(rows, model):
    """Selection rule (fixed before browsing): earliest item_id in each outcome class."""
    out = {}
    for cls in ("correct", "answer_only", "evidence_only", "both_wrong", "extra_text", "malformed_json", "unreadable"):
        c = sorted((r for r in rows if r.get("failure_category") == cls), key=lambda r: r["item_id"])
        if c:
            out[cls] = c[0]["item_id"]
    return out


def rescore_all() -> dict:
    """Re-score every held-out run from its raw reply ledger, so the report can never show stale scores."""
    from .extraction import score_extraction_run
    from .runs import score_run

    done = {}
    base = EVIDENCE / "runs"
    if not base.exists():
        return done
    for d in sorted(base.iterdir()):
        if not (d / "run.json").exists() or not (d / "attempts.jsonl").exists():
            continue
        bundle = json.loads((d / "run.json").read_text())["bundle_id"]
        mp = EVIDENCE / "bundles" / bundle / "private" / "mapping.json"
        kind = json.loads(mp.read_text()).get("kind") if mp.exists() else None
        if kind == "graph_extraction":
            score_extraction_run(d.name)
        else:
            score_run(d.name)
        done[d.name] = kind or "qa"
    return done


COSTS: dict = {}

MAIN_BUNDLES = ("kb1", "kb2", "kb3")  # the 24 one-arrow pairs: 6 + 12 + 6


EXTRA_PAIR_BUNDLES = ("kb5",)  # photographed pages: reported next to the 24, never inside them


def _bundle_of(case_id: str) -> str:
    if case_id.startswith("L3:"):
        return "kb5"
    return "kb3" if case_id.startswith("P:") else "kb2" if case_id.startswith("L") else "kb1"


def _first_returned(run_id: str, kind_dir: str = "runs", id_key: str = "blind_id") -> dict:
    first = {}
    p = EVIDENCE / kind_dir / run_id / "attempts.jsonl"
    if p.exists():
        for line in p.open():
            a = json.loads(line)
            if a["status"] == "returned" and a[id_key] not in first:
                first[a[id_key]] = a
    return first


def budget_check(retries: dict, all_runs: dict, kind_dir: str = "runs", id_key: str = "blind_id") -> dict:
    """Secondary: replies cut at the source run's token limit, re-sent once with a larger budget (a fresh attempt,
    since provider decoding is not exactly repeatable). Never merged into the headline."""
    out = {}
    for rid, r in retries.items():
        meta = r["meta"]
        src = meta["budget_retry_of"]
        ids = meta.get("retried_blind_ids") or meta.get("retried_item_ids") or []
        att = _first_returned(rid, kind_dir, id_key)
        new_rows = {x[id_key]: x for x in r["rows"]}
        src_rows = {x[id_key]: x for x in all_runs.get(src, {}).get("rows", [])}
        sent = [b for b in ids if b in att]
        ok = lambda x: bool(x.get("joint_ok")) if "joint_ok" in x else bool(x.get("exact_graph"))
        out[rid] = {"source_run": src, "model_label": meta["model_label"],
                    "bundle_id": meta.get("bundle_id") or meta.get("scale_run"),
                    "max_tokens": meta["settings"].get("max_tokens", meta["settings"].get("num_predict")),
                    "source_max_tokens": (meta.get("source_settings") or {}).get("max_tokens"),
                    "cut_items": len(ids), "sent": len(sent),
                    "finished_with_answer": sum(1 for b in sent if att[b].get("done_reason") != "length"
                                                and (att[b].get("raw_reply") or "").strip()),
                    "still_cut": sum(1 for b in sent if att[b].get("done_reason") == "length"),
                    "right_before": sum(ok(src_rows.get(b, {})) for b in ids),
                    "right_after": sum(ok(new_rows.get(b, {})) for b in sent)}
    return out


def combined_pairs(held: dict) -> dict:
    """Per model across the three main bundles: pairs completed (both images answered) and pairs fully correct
    (answer AND path right on both images), always out of the 24 scheduled pairs."""
    acc = {}
    for r in held.values():
        meta = r["meta"]
        if meta["bundle_id"] not in MAIN_BUNDLES + EXTRA_PAIR_BUNDLES:
            continue
        m = acc.setdefault(meta["model_label"], {"bundles_run": set(), "pairs": {}})
        m["bundles_run"].add(meta["bundle_id"])
        for x in r["rows"]:
            if x.get("condition") == "full_image":
                m["pairs"].setdefault(x["case_id"], {})[x["variant"]] = x
    res = {}
    for model, m in acc.items():
        pairs = m["pairs"]
        done_all = [c for c, v in pairs.items()
                    if all(v.get(k, {}).get("coverage") == "answered" for k in ("base", "rewire"))]
        completed = [c for c in done_all if _bundle_of(c) in MAIN_BUNDLES]
        correct = [c for c in completed if pairs[c]["base"].get("joint_ok") and pairs[c]["rewire"].get("joint_ok")]
        cut = [c for c in completed if any(pairs[c][k].get("done_reason") == "length" for k in ("base", "rewire"))]
        res[model] = {"scheduled_pairs": 24, "bundles_run": sorted(m["bundles_run"]),
                      "pairs_completed": len(completed), "pairs_fully_correct": len(correct),
                      "pairs_with_a_reply_cut_at_token_limit": len(cut),
                      "by_bundle": {b: {"completed": sum(1 for c in done_all if _bundle_of(c) == b),
                                        "correct": sum(1 for c in done_all if _bundle_of(c) == b
                                                       and pairs[c]["base"].get("joint_ok")
                                                       and pairs[c]["rewire"].get("joint_ok"))}
                                    for b in MAIN_BUNDLES + EXTRA_PAIR_BUNDLES}}
    return res


def abstention_summary(held: dict) -> dict:
    """Hidden-stake bundle (kb4): per model, did it abstain only when the decisive stake was hidden?"""
    res = {}
    for run_id, r in held.items():
        if r["meta"]["bundle_id"] != "kb4":
            continue
        rows = [x for x in r["rows"] if x.get("condition") == "full_image"]
        by = {v: [x for x in rows if x["variant"] == v] for v in ("base", "hidden_on", "hidden_off")}
        ans = lambda xs: sum(1 for x in xs if x.get("coverage") == "answered")
        cases = {}
        for x in rows:
            cases.setdefault(x["case_id"], {})[x["variant"]] = x
        all3 = [c for c in cases.values() if all(v in c and c[v].get("coverage") == "answered"
                                                  for v in ("base", "hidden_on", "hidden_off"))]
        res[r["meta"]["model_label"]] = {
            "run_id": run_id,
            "abstained_when_stake_hidden": {"n": sum(1 for x in by["hidden_on"] if x.get("value_ok")),
                                            "d": ans(by["hidden_on"])},
            "guessed_a_number_when_hidden": sum(1 for x in by["hidden_on"]
                                                if x.get("value_detail") == "guessed_a_number"),
            "right_when_irrelevant_stake_hidden": {"n": sum(1 for x in by["hidden_off"] if x.get("value_ok")),
                                                   "d": ans(by["hidden_off"])},
            "abstained_when_answerable": sum(1 for v in ("base", "hidden_off") for x in by[v]
                                             if x.get("value_detail") == "abstained_when_answerable"),
            "right_on_base": {"n": sum(1 for x in by["base"] if x.get("value_ok")), "d": ans(by["base"])},
            "cases_all_three_right": sum(1 for c in all3 if all(c[v].get("value_ok") for v in c)),
            "cases_completed": len(all3)}
    return res


def build_report() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    rescored = rescore_all()
    held = _load_runs("runs")
    global COSTS
    COSTS = ledger_cost_by_run()
    # budget retries (<source>__budget<N>k) share the model label with their source run: keep them OUT of every
    # per-model table and the headline, and report them only in their own secondary section.
    retries = {rid: held.pop(rid) for rid in list(held) if held[rid]["meta"].get("budget_retry_of")}
    # repeat runs (<source>__rep<N>) also share the model label: without this, the LAST repeat silently replaced the
    # first run in every per-model table (audit 3 Dec). The headline is always the first run; repeats are secondary.
    repeats = {rid: held.pop(rid) for rid in list(held) if re.search(r"__rep\d+$", rid)}
    scale = _load_runs("scale_runs")
    scale_retries = {rid: scale.pop(rid) for rid in list(scale) if scale[rid]["meta"].get("budget_retry_of")}
    versions_by_dataset = {}
    for mp in sorted(DATA.glob("dataset*/manifest.json")):  # what each frozen set was BUILT with (its own record)
        versions_by_dataset[mp.parent.name] = json.loads(mp.read_text()).get("versions")
    summary = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "versions": VERSIONS,
               "grading_parser": PARSER_VERSION, "versions_by_dataset": versions_by_dataset,
               "recompute_command": "ofactory report", "heldout_runs": {}, "scale_runs": {},
               "paired_intersection": None}
    items = []
    from .dataset import load_manifest

    q_by_case = {}

    for ds in ("dataset", "dataset-v2", "dataset-v3"):
        try:
            man = load_manifest(DATA / ds / "manifest.json")
        except FileNotFoundError:
            continue
        q_by_case.update({c["case_id"]: {v: x["key"]["question"] for v, x in c["variants"].items()} for c in man["cases"]})
    from .mistakes import attribute, mistake_answers
    from .schema import Scene

    mistake_map = {}
    for ds in ("dataset", "dataset-v2"):
        try:
            man = load_manifest(DATA / ds / "manifest.json")
        except FileNotFoundError:
            continue
        for c in man["cases"]:
            if c["family"] not in ("intermediary", "single_path", "two_path_total"):
                continue  # the mistake map covers the original three families
            for v in c["variants"].values():
                k = v["key"]
                mistake_map[k["item_id"]] = mistake_answers(Scene.from_dict(v["scene"]), c["family"], k["source_id"],
                                                            k["target_id"])
    summary["budget_check"] = {**budget_check(retries, dict(held)),
                               **budget_check(scale_retries, dict(scale), kind_dir="scale_runs", id_key="item_id")}
    extraction = {}
    for run_id in list(held):
        if rescored.get(run_id) == "graph_extraction":
            sp = EVIDENCE / "runs" / run_id / "extraction_summary.json"
            if sp.exists():
                extraction[run_id] = json.loads(sp.read_text())
            del held[run_id]
    summary["extraction_runs"] = extraction
    summary["headline_pairs"] = combined_pairs(held)
    rep_by_n = {}
    for rid, r in repeats.items():
        if rescored.get(rid) == "graph_extraction":
            continue
        rep_by_n.setdefault(re.search(r"__(rep\d+)$", rid).group(1), {})[rid] = r
    summary["repeatability_pairs"] = {n: combined_pairs(runs) for n, runs in sorted(rep_by_n.items())}
    if retries:  # secondary view: cut items replaced by their larger-budget retry (one extra attempt for those only)
        merged = {k: {"meta": v["meta"], "rows": list(v["rows"])} for k, v in held.items()}
        for rid, r in retries.items():
            src = r["meta"]["budget_retry_of"]
            if src in merged:
                sent = set(_first_returned(rid))
                repl = {x["blind_id"]: x for x in r["rows"] if x["blind_id"] in sent}
                merged[src]["rows"] = [repl.get(x["blind_id"], x) for x in merged[src]["rows"]]
        summary["secondary_headline_pairs_with_budget_retry"] = combined_pairs(merged)
    summary["abstention"] = abstention_summary(held)
    summary["rescored_from_raw"] = sorted(rescored)
    for run_id, r in held.items():
        rows, meta = r["rows"], r["meta"]
        for x in rows:
            if x.get("parse_status") == "ok" and x.get("value_ok") is False and x["item_id"] in mistake_map:
                if x.get("value_detail") in ("missing_percent_sign", "number_for_name_question", "not_a_percentage"):
                    x["mistake_attribution"] = [f"format:{x['value_detail']}"]
                else:
                    x["mistake_attribution"] = attribute(x.get("normalized_answer"), mistake_map[x["item_id"]]) or ["unexplained"]
        mp = EVIDENCE / "bundles" / meta["bundle_id"] / "private" / "mapping.json"
        bmap = {i["blind_id"]: i for i in json.loads(mp.read_text())["items"]} if mp.exists() else {}
        full = [x for x in rows if x["condition"] == "full_image"]
        red = [x for x in rows if x["condition"] in ("full_image", "redraw_image")]
        diag_cases = {x["case_id"] for x in rows if x["condition"] == "redraw_image"}
        red = [x for x in red if x["case_id"] in diag_cases and x["variant"] in ("base", "redraw")]
        lo = [x for x in rows if x["condition"] == "labels_only_image"]
        txt = [x for x in rows if x["condition"] == "edge_list_text"]
        txt_vs_img = []
        for t in txt:
            img = next((x for x in full if x["case_id"] == t["case_id"] and x["variant"] == "base"), None)
            if img and t.get("coverage") == "answered" and img.get("coverage") == "answered":
                txt_vs_img.append({"case_id": t["case_id"], "text_joint": t.get("joint_ok"), "image_joint": img.get("joint_ok")})
        summary["heldout_runs"][run_id] = {
            "model_label": meta["model_label"], "kind": meta["kind"], "interface": meta["interface"],
            "model_version": meta.get("model_version"), "settings": meta.get("settings"), "bundle_id": meta["bundle_id"],
            "created_utc": meta.get("created_utc"), "cost_usd": COSTS.get(run_id, 0.0),
            "coverage_all_conditions": dict(Counter(f"{x['condition']}:{x.get('coverage')}" for x in rows)),
            "full_image": _cohort(full), "full_image_by_family": _by_family(full),
            "full_image_by_level": {str(lv): _cohort([x for x in full if x.get("level", 0) == lv])
                                    for lv in sorted({x.get("level", 0) for x in full})},
            "changed_pairs_by_level": {str(lv): _pairs([x for x in full if x.get("level", 0) == lv], "base", "rewire")
                                       for lv in sorted({x.get("level", 0) for x in full})},
            "changed_pairs": _pairs(full, "base", "rewire"),
            "redraw_control": _pairs(red, "base", "redraw") if red else None,
            "labels_only_control": {"scheduled": len(lo),
                                    "answered": sum(1 for x in lo if x.get("coverage") == "answered"),
                                    "matched_base_gold": sum(1 for x in lo if x.get("matches_base_gold")),
                                    "matched_rewire_gold": sum(1 for x in lo if x.get("matches_rewire_gold"))},
            "edge_list_text_control": {**_cohort(txt), "text_vs_image_same_case": txt_vs_img},
            "examples_by_rule": _examples(full, meta["model_label"]),
            "wrong_value_attribution": dict(Counter(a for x in full for a in x.get("mistake_attribution", []))),
        }
        for x in rows:
            items.append({"run_id": run_id, "model_label": meta["model_label"], "kind": meta["kind"],
                          "bundle_id": meta["bundle_id"], **{k: x.get(k) for k in (
                              "blind_id", "item_id", "case_id", "family", "level", "condition", "variant", "image_hash",
                              "prompt_hash", "coverage", "parse_status", "value_ok", "evidence_ok", "joint_ok",
                              "failure_category", "value_detail", "evidence_detail", "parsed_answer", "parsed_paths",
                              "reference_answer", "reference_paths", "matches_base_gold", "matches_rewire_gold",
                              "mistake_attribution")},
                          "stem": bmap.get(x["blind_id"], {}).get("stem"),
                          "input_type": bmap.get(x["blind_id"], {}).get("input_type"),
                          "question": q_by_case.get(x["case_id"], {}).get(x["variant"],
                                                                         q_by_case.get(x["case_id"], {}).get("base")),
                          "raw_reply": display_reply(x.get("raw_reply")) if x.get("coverage") == "answered" else None})
    # three versions of each held-out case for the same model, joined across bundles (kb* + kc*):
    # one-arrow change (pair), layout redraw (stability), verified connections in writing (text)
    by_model = {}
    for run_id, r in held.items():
        for x in r["rows"]:
            if x.get("condition") in ("labels_only_image",) or x.get("coverage") != "answered":
                continue
            by_model.setdefault(r["meta"]["model_label"], {}).setdefault(x["case_id"], {})[
                (x["condition"], x["variant"])] = x
    tv = {}
    for model, cases in by_model.items():
        rows, counts = [], {"cases_with_all_three": 0, "pair_both_right": 0, "redraw_kept_answer": 0,
                            "redraw_right": 0, "text_right": 0, "text_right_but_pair_missed": 0}
        for cid, d in sorted(cases.items()):
            b, w = d.get(("full_image", "base")), d.get(("full_image", "rewire"))
            rd, tx = d.get(("redraw_image", "redraw")), d.get(("edge_list_text", "base_text"))
            if not (b and w and rd and tx):
                continue
            pair = bool(b.get("joint_ok") and w.get("joint_ok"))
            kept = b.get("normalized_answer") is not None and b.get("normalized_answer") == rd.get("normalized_answer")
            row = {"case_id": cid, "level": b.get("level", 0), "family": b["family"], "pair_both_right": pair,
                   "redraw_kept_answer": kept, "redraw_right": bool(rd.get("joint_ok")), "text_right": bool(tx.get("joint_ok"))}
            rows.append(row)
            counts["cases_with_all_three"] += 1
            for k in ("pair_both_right", "redraw_kept_answer", "redraw_right", "text_right"):
                counts[k] += int(row[k])
            counts["text_right_but_pair_missed"] += int(row["text_right"] and not pair)
        if rows:
            tv[model] = {**counts, "rows": rows}
    summary["three_versions"] = tv

    # paired intersection across held-out runs (same blind ids)
    if len(held) >= 2:
        ids = None
        for r in held.values():
            s = {x["item_id"] for x in r["rows"] if x["condition"] == "full_image" and x.get("coverage") == "answered"}
            ids = s if ids is None else ids & s
        summary["paired_intersection"] = {"full_image_items_answered_by_all": len(ids or [])}
    for run_id, r in scale.items():
        rows, meta = r["rows"], r["meta"]
        main = [x for x in rows if x["variant"] in ("base", "rewire")]
        summary["scale_runs"][run_id] = {
            "model_label": meta["model_label"], "kind": meta["kind"], "settings": meta["settings"],
            "scale_run": meta["scale_run"], "items_scored": len(rows),
            "full_image": _cohort(main), "full_image_by_family": _by_family(main),
            "changed_pairs": _pairs(main, "base", "rewire"),
            "redraw_control": _pairs([x for x in rows if x["variant"] in ("base", "redraw")], "base", "redraw"),
        }
    summary["proof"] = ledger_fingerprints()
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1))
    (OUT / "items.json").write_text(json.dumps(items, indent=1, ensure_ascii=False))
    (OUT / "FINDINGS.md").write_text(findings_md(summary))
    (OUT / "figure_joint_by_family.svg").write_text(figure_svg(summary))
    snap = archive_snapshot(summary)
    return {"heldout_runs": list(held), "scale_runs": list(scale), "items": len(items), "out": str(OUT),
            "snapshot": str(snap)}


def ledger_fingerprints() -> dict:
    """SHA-256 of every raw reply ledger and score file the numbers were computed from (proof of provenance)."""
    from .schema import sha256_bytes

    fp = {}
    for kind in ("runs", "scale_runs"):
        base = EVIDENCE / kind
        if not base.exists():
            continue
        for d in sorted(base.iterdir()):
            led = d / "attempts.jsonl"
            if led.exists():
                data = led.read_bytes()
                fp[f"{kind}/{d.name}"] = {"attempts_sha256": sha256_bytes(data), "attempt_lines": data.count(b"\n"),
                                          "returned": sum(1 for x in data.splitlines()
                                                          if b'"status": "returned"' in x)}
    return fp


def archive_snapshot(summary: dict) -> Path:
    """Keep every report version: evidence/report/history/<UTC time>/ with summary, findings and fingerprints."""
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    snap = OUT / "history" / stamp
    snap.mkdir(parents=True, exist_ok=True)
    for f in ("summary.json", "FINDINGS.md", "items.json"):
        (snap / f).write_bytes((OUT / f).read_bytes())
    (snap / "ledger_fingerprints.json").write_text(json.dumps(summary["proof"], indent=1))
    return snap


def _p(f):
    return "pending" if f is None or f["d"] == 0 else f"{f['n']}/{f['d']} ({f['pct']}%)"


def findings_md(s: dict) -> str:
    L = ["# Findings (recomputed by `ofactory report`)", "",
         f"Generated {s['generated_utc']}. Every reply is graded with parser {s.get('grading_parser', '?')}. "
         "Each frozen set keeps the versions it was built with:", ""]
    for ds, v in (s.get("versions_by_dataset") or {}).items():
        v = v or {}
        L.append(f"- `{ds}`: benchmark {v.get('benchmark')}, generator {v.get('generator')}, renderer "
                 f"{v.get('renderer')}, prompt {v.get('prompt')}" + (f", photo {v['photo']}" if v.get("photo") else "")
                 + (f", smudge {v['smudge']}" if v.get("smudge") else ""))
    L += ["", "**Sets** (the neutral on-disk IDs in brackets are what every run ID and sealed ledger uses):", ""]
    L += [f"- **{v['name']}** ({k}, {v['items']} items): {v['title']}" for k, v in SETS.items()]
    L += ["",
         "Every number below is `correct / scheduled` unless labelled otherwise. Unanswered items count as "
         "incorrect end-to-end and are also listed separately. Scorer fixtures and judge attempts are never included.",
         ""]
    if s.get("abstention"):
        L += ["## Set D (kb4), hidden-stake probe: does the model say \"Cannot determine\" only when it should?", "",
              "| Model | Abstained when the chain's stake was hidden | Guessed a number instead | Right when an irrelevant "
              "stake was hidden | Abstained when it could answer | Original right | Cases right on all 3 |",
              "|---|---|---|---|---|---|---|"]
        for m, a in s["abstention"].items():
            f = lambda d: f"{d['n']}/{d['d']}"
            L.append(f"| {m} | {f(a['abstained_when_stake_hidden'])} | {a['guessed_a_number_when_hidden']} | "
                     f"{f(a['right_when_irrelevant_stake_hidden'])} | {a['abstained_when_answerable']} | "
                     f"{f(a['right_on_base'])} | {a['cases_all_three_right']}/{a['cases_completed']} |")
        L += ["", "Same question on three versions of one scanned page: all stakes readable; a stain over a stake ON the "
              "chain (only right answer: Cannot determine); a stain over a stake OFF the chain (answer unchanged).", ""]
    if s.get("headline_pairs"):
        L += ["## Headline: the 24 one-arrow pairs (answer and path right on BOTH images)", "",
              "| Model | Pairs completed (both images answered) | Pairs fully correct | Pairs with a reply cut at the token "
              "limit | Set A (kb1, 6) | Set B (kb2, 12) | Set C (kb3, 6) | Set E photos (kb5, 6, not in the 24) |",
              "|---|---|---|---|---|---|---|---|"]
        for model, h in s["headline_pairs"].items():
            bb = h["by_bundle"]
            L.append(f"| {model} | {h['pairs_completed']}/24 | {h['pairs_fully_correct']}/24 | "
                     f"{h.get('pairs_with_a_reply_cut_at_token_limit', 0)} | "
                     + " | ".join(f"{bb[b]['correct']} of {bb[b]['completed']} completed"
                                  for b in MAIN_BUNDLES + EXTRA_PAIR_BUNDLES) + " |")
        L += ["", "Recomputed from the raw reply ledgers by `ofactory report`. A pair counts as completed only when both "
              "images were answered; an unrun pair is never counted as right or wrong. A reply cut at the token limit "
              "(the model was still thinking) counts as answered and wrong; see the budget check below.", ""]
    if s.get("extraction_runs"):
        L += ["## Set X (kx1): graph extraction, chart to edge list", "",
              "Micro F1 over (owner, owned, stake) triples, by level. *Cut* = replies stopped at the token limit "
              "(scored as empty). *Unparsed* = not a bare JSON object (strict rule). The format-lenient column reads "
              "the model's own last fenced JSON block instead; it is secondary and never the headline.", "",
              "| Run | Level | Charts | F1 (strict) | Exact graphs | Reversed arrows | Wrong stakes | Cut | Unparsed | "
              "F1 (format-lenient, secondary) |", "|---|---|---|---|---|---|---|---|---|---|"]
        for run_id, ex in s["extraction_runs"].items():
            for lv, b in ex.get("by_level", {}).items():
                sl = b.get("secondary_format_lenient") or {}
                L.append(f"| {run_id} | {lv} | {b['charts']} | {b['micro_f1']} | {b['exact_graphs']} | "
                         f"{b['reversed_arrows']} | {b['wrong_stakes']} | {b.get('cut_at_token_limit', '?')} | "
                         f"{b.get('unparsed_strict', '?')} | {sl.get('micro_f1', '?')} |")
        L.append("")
    if s.get("budget_check"):
        L += ["## Budget check (secondary, never the headline)", "",
              "Some reasoning models spent the whole 16k-token output budget thinking and returned no answer; those "
              "count as wrong in every table above. Each such item was re-sent once with a larger budget into a "
              "separate run (`<run>__budget<N>k`). The retry is a fresh attempt (provider decoding is not exactly "
              "repeatable) and only cut items get it, so this view is an upper bound, not a fair re-ranking.", "",
              "| Model | Bundle | Cut at 16k | Re-sent | Answered at larger budget | Still cut | Right before | "
              "Right after |", "|---|---|---|---|---|---|---|---|"]
        for rid, b in sorted(s["budget_check"].items(), key=lambda kv: (kv[1]["model_label"], kv[1]["bundle_id"])):
            L.append(f"| {b['model_label']} | {set_label(b['bundle_id'], short=True)} | {b['cut_items']} | {b['sent']} | "
                     f"{b['finished_with_answer']} | {b['still_cut']} | {b['right_before']} | {b['right_after']} |")
        hp, hr = s.get("headline_pairs") or {}, s.get("secondary_headline_pairs_with_budget_retry") or {}
        changed = [(m, hp[m]["pairs_fully_correct"], hr[m]["pairs_fully_correct"]) for m in hr
                   if m in hp and hr[m]["pairs_fully_correct"] != hp[m]["pairs_fully_correct"]]
        L += ["", "Headline pairs fully correct /24, 16k budget → with the retry: "
              + ("; ".join(f"{m} {a} → {b}" for m, a, b in changed) if changed else "no change") + ".", ""]
    if not s["heldout_runs"]:
        L += ["## Held-out runs", "", "**Pending:** no held-out model run has been scored yet.", ""]
    for run_id, r in s["heldout_runs"].items():
        c = r["full_image"]
        cp0 = r["changed_pairs"]
        L += [f"## {r['model_label']} · {r['kind']} · run `{run_id}`", "",
              f"**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and "
              f"one-arrow change): {_p(cp0['both_jointly_correct'])}.**", "",
              f"Interface {r['interface']}, model version `{r['model_version']}`, settings `{json.dumps(r['settings'])}`, "
              f"cost US${r.get('cost_usd', 0)}.", "",
              "| Full-image cohort | Value | Evidence | Joint |", "|---|---|---|---|",
              f"| All families | {_p(c['answer_correct'])} | {_p(c['evidence_correct'])} | {_p(c['joint_correct'])} |"]
        for f, fc in r["full_image_by_family"].items():
            L.append(f"| {FAMILY_LABELS[f]} | {_p(fc['answer_correct'])} | {_p(fc['evidence_correct'])} | "
                     f"{_p(fc['joint_correct'])} |")
        if len(r.get("full_image_by_level", {})) > 1:
            for lv, lc in r["full_image_by_level"].items():
                L.append(f"| Level {lv} | {_p(lc['answer_correct'])} | {_p(lc['evidence_correct'])} | "
                         f"{_p(lc['joint_correct'])} |")
        cp = r["changed_pairs"]
        L += ["", f"- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint "
                  f"{_p(c['secondary_format_lenient_joint'])}, answer {_p(c['secondary_format_lenient_answer'])}.",
              f"- Coverage: {c['scheduled']} scheduled, {c['answered']} answered, {c['invalid_or_refusal']} invalid "
                  f"or refused, {c['infrastructure_error']} infrastructure errors, {c['unrun']} unrun, {c['truncated']} truncated.",
              f"- Right number, wrong or incomplete path: {c['answer_only']}; right path, wrong number: {c['evidence_only']}.",
              f"- Changed pairs jointly correct on both images: {_p(cp['both_jointly_correct'])}; answer changed "
              f"between the two images (parseable pairs, not a correctness measure): {_p(cp['answer_changed'])}."]
        if r["redraw_control"]:
            rc = r["redraw_control"]
            L.append(f"- Redraw control (diagnostic subset): answer stable {_p(rc['answer_stable'])}; correct and "
                     f"stable {_p(rc['correct_and_stable'])}.")
        lo = r["labels_only_control"]
        L.append(f"- Labels-only shortcut control: {lo['answered']}/{lo['scheduled']} answered; matched the "
                 f"original's answer {lo['matched_base_gold']}, the changed twin's {lo['matched_rewire_gold']} "
                 "(one reply cannot be right for both).")
        t = r["edge_list_text_control"]
        L.append(f"- Edge-list text control: joint {_p(t['joint_correct'])}. Same case text vs image: "
                 + (", ".join(f"{x['case_id']} text={'✓' if x['text_joint'] else '✗'} image={'✓' if x['image_joint'] else '✗'}"
                              for x in t["text_vs_image_same_case"]) or "pending") + ".")
        L.append(f"- Failure categories: {c['failure_categories']}; evidence errors: {c['evidence_details']}.")
        if r.get("wrong_value_attribution"):
            L.append(f"- Wrong numbers matched to a predicted mistake (an answer can match several): "
                     f"{r['wrong_value_attribution']}.")
        L.append("")
    if s.get("three_versions"):
        L += ["## Three versions of the same case (same model, fresh sessions)", "",
              "| Model | Cases with all three | Arrow moved: both charts right | Boxes rearranged: answer kept | "
              "Connections in writing: right | Right in writing but missed on the chart pair |", "|---|---|---|---|---|---|"]
        for model, t in s["three_versions"].items():
            n = t["cases_with_all_three"]
            L.append(f"| {model} | {n} | {t['pair_both_right']}/{n} | {t['redraw_kept_answer']}/{n} | "
                     f"{t['text_right']}/{n} | {t['text_right_but_pair_missed']}/{n} |")
        L += ["", "A case right in writing but missed on the charts is *consistent with* a visual-tracing difficulty for "
              "that case; one case does not establish a general cause.", ""]
    if s["scale_runs"]:
        L += ["## Large local runs on the scale set", ""]
        for run_id, r in s["scale_runs"].items():
            c = r["full_image"]
            L += [f"### {r['model_label']} · run `{run_id}` · {r['items_scored']} items scored", "",
                  f"- Full image (original + changed): value {_p(c['answer_correct'])}, evidence "
                  f"{_p(c['evidence_correct'])}, joint {_p(c['joint_correct'])}.",
                  f"- Changed pairs both jointly correct: {_p(r['changed_pairs']['both_jointly_correct'])}.",
                  f"- Redraw: answer stable {_p(r['redraw_control']['answer_stable'])}, correct and stable "
                  f"{_p(r['redraw_control']['correct_and_stable'])}."]
            for f, fc in r["full_image_by_family"].items():
                L.append(f"- {FAMILY_LABELS[f]}: joint {_p(fc['joint_correct'])}, invalid {fc['invalid_or_refusal']}.")
            L.append("")
    L += ["## Limits", "",
          "Synthetic acyclic graphs with 4–8 fictional companies and two-edge paths; economic interest only (no voting "
          "control, legal thresholds or cross-holdings). Held-out results use 6 base groups (12 full images) per model: "
          "family differences are descriptive. Local models are 4-bit quantized and not frontier systems.", ""]
    return "\n".join(L)


def figure_svg(s: dict) -> str:
    runs = list(s["heldout_runs"].items())
    W, H = 760, 120 + 70 * max(1, len(runs))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           'font-family="IBM Plex Sans, Arial, sans-serif" font-size="14">',
           '<rect width="100%" height="100%" fill="#fff"/>',
           '<text x="20" y="30" font-size="18" fill="#14243A">Joint correctness on held-out full images '
           '(correct / scheduled)</text>']
    if not runs:
        out.append('<text x="20" y="70" fill="#475569">Pending: no held-out run scored yet.</text>')
    x0 = 300
    cols = list(FAMILIES)
    for j, f in enumerate(cols):
        out.append(f'<text x="{x0 + j * 150}" y="62" fill="#475569">{FAMILY_LABELS[f]}</text>')
    for i, (run_id, r) in enumerate(runs):
        y = 100 + i * 70
        out.append(f'<text x="20" y="{y + 18}" fill="#14243A">{r["model_label"]}</text>')
        for j, f in enumerate(cols):
            fc = r["full_image_by_family"].get(f)
            if not fc:
                continue
            jc = fc["joint_correct"]
            w = 0 if not jc["d"] else 120 * jc["n"] / jc["d"]
            out.append(f'<rect x="{x0 + j * 150}" y="{y}" width="120" height="26" fill="#F4F7FB" stroke="#D6DFE8"/>')
            out.append(f'<rect x="{x0 + j * 150}" y="{y}" width="{w:.1f}" height="26" fill="#1946A3"/>')
            out.append(f'<text x="{x0 + j * 150}" y="{y + 44}" fill="#14243A">{jc["n"]}/{jc["d"]}</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    print(build_report())

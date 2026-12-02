"""Graph extraction (document-to-data): read the whole ownership chart into a structured edge list.

This is the KYC / beneficial-ownership data-entry task: given the chart image, list every arrow as
[owner, owned entity, percentage]. It reuses the frozen held-out images with its own instruction
(EXTRACT_PROMPT_VERSION) and its own score:
  precision / recall / F1 over (owner, owned, stake) triples,
  plus separate counts of reversed arrows (right pair, wrong direction) and wrong stakes (right
  direction, wrong percentage), and an exact-graph flag (every arrow right, nothing extra).
Names use the same declared normalisation as the main scorer (parser 1.2 aliases).

    python -m ownership_factory.extraction export --bundle-id kx1
    python -m ownership_factory.extraction score --run-id <run>
"""

from __future__ import annotations

import argparse
import io
import json
import random
import re
import time
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path

from PIL import Image

from .paths import DATA, EVIDENCE
from .render import encode_png, pixel_hash, png_chunks
from .schema import format_stake, round_half_up, sha256_bytes, sha256_json
from .scorer import FENCE_RE, PERCENT_RE, THOUGHT_RE, _alias_map, _no_dups, _norm, _resolve

EXTRACT_PROMPT_VERSION = "1.0"
EXTRACT_PROMPT = (
    "Read the attached diagram. An arrow points from the owner to the company it owns. Each edge label gives that "
    "owner's direct percentage in the company at the arrowhead. List every ownership arrow shown in the diagram.\n"
    'Return one JSON object with one field, "edges": a list in which each item is a list of three strings: the owner '
    'name, the owned company name, and the percentage including its % sign, for example ["A", "B", "25%"]. Include '
    'every arrow exactly once and nothing else. If the diagram cannot be read, return {"edges": "unreadable"}.'
)
DATASETS = ("dataset", "dataset-v2", "dataset-v3")


def _pct_value(s: str):
    m = PERCENT_RE.match(s.strip())
    if not m:
        return None
    try:
        return round_half_up(Fraction(Decimal(m.group(1))), 2)
    except InvalidOperation:
        return None


def parse_extraction(raw):
    if raw is None or not str(raw).strip():
        return "empty", None
    text = str(raw).strip()
    t = THOUGHT_RE.match(text)  # parser 1.4: same leading-reasoning-block rule as scorer.parse_reply
    if t:
        text = text[t.end():].strip()
        if not text:
            return "empty", None
    m = FENCE_RE.match(text)
    if m:
        text = m.group(1).strip()
    try:
        obj = json.loads(text, object_pairs_hook=_no_dups)
    except Exception:
        return "malformed_json", None
    if not isinstance(obj, dict) or "edges" not in obj:
        return "missing_field", None
    if obj["edges"] == "unreadable":
        return "unreadable", None
    e = obj["edges"]
    if not isinstance(e, list) or not all(isinstance(x, list) and len(x) == 3 and all(isinstance(y, str) for y in x)
                                          for x in e):
        return "bad_field_type", None
    return "ok", e


_FENCED_ANY = re.compile(r"```(?:json|JSON)?[ \t]*\n?(.*?)\n?[ \t]*```", re.S)


def lenient_text(raw):
    """Secondary, clearly-labelled diagnostic (never the headline): when a reply is not a bare JSON object (e.g. one
    sentence and then a fenced JSON block), return the model's OWN LAST fenced block that has an "edges" field.
    Same rule as scorer.lenient_grade: it never picks edges out of prose."""
    text = str(raw or "")
    for block in reversed(_FENCED_ANY.findall(text)):
        try:
            obj = json.loads(block.strip())
        except Exception:
            continue
        if isinstance(obj, dict) and "edges" in obj:
            return block.strip()
    return None


def grade_extraction(gold_edges: list, raw, names: list, lenient: bool = False) -> dict:
    """gold_edges: [(owner_name, owned_name, bp)]. lenient=True: the secondary format-lenient view."""
    if lenient and parse_extraction(raw)[0] not in ("ok", "empty", "unreadable"):
        alt = lenient_text(raw)
        if alt is not None:
            raw = alt
    status, sub = parse_extraction(raw)
    gold = {(_norm(o), _norm(w)): round_half_up(Fraction(bp, 100), 2) for o, w, bp in gold_edges}
    out = {"parse_status": status, "gold_edges": len(gold)}
    if status != "ok":
        return {**out, "tp": 0, "fp": 0, "fn": len(gold), "precision": 0.0, "recall": 0.0, "f1": 0.0,
                "exact_graph": False, "reversed": 0, "wrong_stake": 0, "unknown_names": 0, "duplicates": 0}
    amap = _alias_map(names)
    seen, tp, fp, rev, wrong, unknown, dup = set(), 0, 0, 0, 0, 0, 0
    for o, w, p in sub:
        a, b = _resolve(o, amap), _resolve(w, amap)
        v = _pct_value(p)
        if a is None or b is None:
            unknown += 1
            fp += 1
            continue
        if (a, b) in seen:
            dup += 1
            fp += 1
            continue
        seen.add((a, b))
        if (a, b) in gold and v is not None and v == gold[(a, b)]:
            tp += 1
        else:
            fp += 1
            if (a, b) in gold:
                wrong += 1
            elif (b, a) in gold:
                rev += 1
    fn = len(gold) - tp
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / len(gold) if gold else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return {**out, "tp": tp, "fp": fp, "fn": fn, "precision": round(prec, 4), "recall": round(rec, 4),
            "f1": round(f1, 4), "exact_graph": fp == 0 and fn == 0, "reversed": rev, "wrong_stake": wrong,
            "unknown_names": unknown, "duplicates": dup}


def plan(heldout_only: bool = True) -> list:
    items = []
    for ds in DATASETS:
        mp = DATA / ds / "manifest.json"
        if not mp.exists():
            continue
        m = json.loads(mp.read_text())
        for c in m["cases"]:
            if heldout_only and c["partition"] != "heldout":
                continue
            for v in ("base", "rewire"):
                k = c["variants"][v]["key"]
                items.append({"dataset": ds, "case_id": c["case_id"], "variant": v, "item_id": k["item_id"] + "-x",
                              "source_item_id": k["item_id"], "level": c.get("level", 0), "family": c["family"]})
    return items


def export(bundle_id: str) -> Path:
    root = EVIDENCE / "bundles" / bundle_id
    if root.exists():
        raise FileExistsError(root)
    op, priv = root / "operator", root / "private"
    (op / "items").mkdir(parents=True)
    priv.mkdir()
    rng = random.Random(f"extract|{bundle_id}")
    its = plan()
    rng.shuffle(its)
    used, mapping = set(), []
    for n, it in enumerate(its, 1):
        while True:
            bid = f"q-{rng.getrandbits(24):06x}"
            if bid not in used:
                used.add(bid)
                break
        stem = f"{n:02d}_{bid}"
        png = encode_png(Image.open(DATA / it["dataset"] / "images" / f"{it['source_item_id']}.png"))
        (op / "items" / f"{stem}.png").write_bytes(png)
        (op / "items" / f"{stem}.prompt.txt").write_text(EXTRACT_PROMPT)
        it.update(number=n, blind_id=bid, stem=stem, input_type="image", condition="graph_extraction",
                  image_hash=sha256_bytes(png), pixel_hash=pixel_hash(Image.open(io.BytesIO(png))),
                  prompt_hash=sha256_json(EXTRACT_PROMPT), keys=[it["source_item_id"]])
        mapping.append(it)
    (op / "README_OPERATOR.md").write_text(f"# Blind extraction bundle {bundle_id}\n\nFor each numbered item: fresh chat, "
                                           "attach the PNG, paste the prompt file exactly, save the complete reply in "
                                           "responses/<SLOT>/NN_q-xxxxxx.reply.txt. No follow-ups.\n")
    for slot in ("MODEL_A", "MODEL_B"):
        d = op / "responses" / slot
        d.mkdir(parents=True)
        for it in mapping:
            (d / f"{it['stem']}.reply.txt").write_text("")
    meta = {"bundle_id": bundle_id, "kind": "graph_extraction", "prompt_version": EXTRACT_PROMPT_VERSION,
            "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "n_items": len(mapping), "items": mapping}
    (priv / "mapping.json").write_text(json.dumps(meta, indent=1))
    probs = audit(root)
    (priv / "leakage_check.json").write_text(json.dumps({"problems": probs}, indent=1))
    if probs:
        raise RuntimeError(probs[:5])
    return root


def audit(root: Path) -> list:
    """The extraction prompt is identical for every item and contains no names or numbers."""
    meta = json.loads((root / "private" / "mapping.json").read_text())
    probs = []
    for it in meta["items"]:
        t = (root / "operator" / "items" / f"{it['stem']}.prompt.txt").read_text()
        if t != EXTRACT_PROMPT:
            probs.append(f"{it['stem']}: prompt differs")
        data = (root / "operator" / "items" / f"{it['stem']}.png").read_bytes()
        if not set(png_chunks(data)) <= {"IHDR", "IDAT", "IEND"}:
            probs.append(f"{it['stem']}: png metadata")
        if sha256_bytes(data) != it["image_hash"]:
            probs.append(f"{it['stem']}: png changed")
    return probs


def _gold(dataset: str, source_item_id: str):
    m = json.loads((DATA / dataset / "manifest.json").read_text())
    for c in m["cases"]:
        for v in c["variants"].values():
            if v["key"]["item_id"] == source_item_id:
                ents = v["scene"]["entities"]
                return [(ents[o], ents[w], bp) for o, w, bp in v["scene"]["edges"]], sorted(ents.values())
    raise KeyError(source_item_id)


def score_extraction_run(run_id: str) -> dict:
    from .runs import load_attempts, run_dir

    meta_run = json.loads((run_dir(run_id) / "run.json").read_text())
    meta = json.loads((EVIDENCE / "bundles" / meta_run["bundle_id"] / "private" / "mapping.json").read_text())
    first = {}
    for a in load_attempts(run_id):
        if a["status"] == "returned" and a["blind_id"] not in first:
            first[a["blind_id"]] = a
    rows = []
    for it in meta["items"]:
        a = first.get(it["blind_id"])
        base = {k: it[k] for k in ("blind_id", "item_id", "case_id", "variant", "level", "family", "dataset")}
        if a is None:
            rows.append({**base, "coverage": "unrun"})
            continue
        gold, names = _gold(it["dataset"], it["source_item_id"])
        g = grade_extraction(gold, a["raw_reply"], names)
        lg = grade_extraction(gold, a["raw_reply"], names, lenient=True)
        rows.append({**base, "coverage": "answered", "done_reason": a.get("done_reason"), **g,
                     "lenient": {k: lg[k] for k in ("parse_status", "tp", "fp", "fn", "exact_graph")}})
    with (run_dir(run_id) / "scores.jsonl").open("w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    ans = [r for r in rows if r["coverage"] == "answered"]
    by_level = {}
    for lv in sorted({r["level"] for r in rows}):
        rr = [r for r in ans if r["level"] == lv]
        tp, fp, fn = sum(r["tp"] for r in rr), sum(r["fp"] for r in rr), sum(r["fn"] for r in rr)
        p = tp / (tp + fp) if tp + fp else 0
        rc = tp / (tp + fn) if tp + fn else 0
        by_level[str(lv)] = {"charts": len([r for r in rows if r["level"] == lv]), "answered": len(rr),
                             "micro_precision": round(p, 3), "micro_recall": round(rc, 3),
                             "micro_f1": round(2 * p * rc / (p + rc), 3) if p + rc else 0.0,
                             "exact_graphs": sum(r["exact_graph"] for r in rr),
                             "reversed_arrows": sum(r["reversed"] for r in rr),
                             "wrong_stakes": sum(r["wrong_stake"] for r in rr),
                             "cut_at_token_limit": sum(1 for r in rr if r.get("done_reason") == "length"),
                             "unparsed_strict": sum(1 for r in rr if r["parse_status"] not in ("ok", "empty", "unreadable"))}
        ltp = sum(r["lenient"]["tp"] for r in rr)
        lfp = sum(r["lenient"]["fp"] for r in rr)
        lfn = sum(r["lenient"]["fn"] for r in rr)
        lp = ltp / (ltp + lfp) if ltp + lfp else 0
        lr = ltp / (ltp + lfn) if ltp + lfn else 0
        by_level[str(lv)]["secondary_format_lenient"] = {
            "micro_f1": round(2 * lp * lr / (lp + lr), 3) if lp + lr else 0.0,
            "exact_graphs": sum(r["lenient"]["exact_graph"] for r in rr)}
    summary = {"run_id": run_id, "model_label": meta_run["model_label"], "items": len(rows), "by_level": by_level}
    (run_dir(run_id) / "extraction_summary.json").write_text(json.dumps(summary, indent=1))
    return summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["export", "score"])
    ap.add_argument("--bundle-id")
    ap.add_argument("--run-id")
    a = ap.parse_args()
    if a.cmd == "export":
        print(export(a.bundle_id))
    else:
        print(json.dumps(score_extraction_run(a.run_id), indent=1))

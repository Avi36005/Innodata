"""Training-data export from verified cases: SFT traces, DPO pairs with named hard negatives, RLVR records.

Held-out items are NEVER exported (evaluation data must not leak into training). Every record points to
an image that passed the pixel readback, and its reference comes from the two-solver proof.

    python -m ownership_factory.training_export --source scale-v2-L1 --limit 500 --out data/training/L1
Outputs: sft.jsonl, dpo.jsonl, rlvr.jsonl, card.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .mistakes import mistake_answers
from .paths import DATA
from .prompt import image_prompt
from .schema import Scene

MAIN_FAMILIES = ("intermediary", "single_path", "two_path_total")


def _exact(frac_str: str) -> str:
    """Exact value of a fraction string as a terminating decimal (stakes are basis points, so it terminates)."""
    from decimal import Decimal, getcontext

    getcontext().prec = 40
    n, d = map(int, frac_str.split("/"))
    return format((Decimal(n) / Decimal(d)).normalize(), "f")


def trace(key: dict, scene: Scene) -> str:
    """A verified reasoning trace built from the proof (no model involved). Intermediate values are exact;
    rounding happens once, at the end, exactly as the task instructs."""
    stakes = {(scene.name(e.owner), scene.name(e.owned)): e.bp for e in scene.edges}
    lines = []
    for i, c in enumerate(key["contributions"], 1):
        steps = [f"{a} owns {stakes[(a, b)] / 100:g}% of {b}" for a, b in zip(c["path"], c["path"][1:])]
        lines.append(f"Path {i}: " + "; ".join(steps) + f". Product = {_exact(c['exact'])}%.")
    if key["family"] == "intermediary":
        lines.append(f"The only company between them is {key['answer_display']}.")
    else:
        total = _exact(key["answer_exact"])
        if len(key["contributions"]) > 1:
            lines.append("Total = " + " + ".join(_exact(c["exact"]) + "%" for c in key["contributions"]) + f" = {total}%.")
        lines.append(f"Rounded once to two decimals: {key['answer_display']}.")
    return "\n".join(lines)


def _answer_json(answer, paths):
    return json.dumps({"answer": answer, "paths": paths})


def _records(source: str):
    if source.startswith("scale"):
        root = DATA / "scale" / source
        for line in (root / "cases.jsonl").open():
            yield json.loads(line), root / "images"
    else:
        root = DATA / source
        for c in json.loads((root / "manifest.json").read_text())["cases"]:
            if c["partition"] in ("heldout",):
                continue  # never export held-out evaluation items
            yield c, root / "images"


def export(source: str, out: Path, limit: int | None = None) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    n = {"sft": 0, "dpo": 0, "rlvr": 0}
    with (out / "sft.jsonl").open("w") as sft, (out / "dpo.jsonl").open("w") as dpo, \
            (out / "rlvr.jsonl").open("w") as rl:
        per_family: dict = {}
        for c, imgdir in _records(source):
            if c.get("partition") == "heldout" or c["family"] not in MAIN_FAMILIES:
                continue
            if limit and per_family.get(c["family"], 0) >= limit:  # limit applies per family (balanced)
                continue
            per_family[c["family"]] = per_family.get(c["family"], 0) + 1
            for v, x in c["variants"].items():
                key, scene = x["key"], Scene.from_dict(x["scene"])
                img = str((imgdir / f"{key['item_id']}.png").relative_to(DATA.parent))
                prompt = image_prompt(key["question"])
                good = _answer_json(key["answer_display"], key["paths"])
                sft.write(json.dumps({"image": img, "prompt": prompt, "reasoning": trace(key, scene),
                                      "response": good, "item_id": key["item_id"], "family": c["family"],
                                      "level": c.get("level", 0), "variant": v}) + "\n")
                n["sft"] += 1
                wrong = mistake_answers(scene, c["family"], key["source_id"], key["target_id"])
                for name, ans in sorted(wrong.items())[:3]:
                    dpo.write(json.dumps({"image": img, "prompt": prompt, "chosen": good,
                                          "rejected": _answer_json(ans, key["paths"]), "rejected_error": name,
                                          "item_id": key["item_id"]}) + "\n")
                    n["dpo"] += 1
                rl.write(json.dumps({"image": img, "prompt": prompt, "reference": {
                    k: key[k] for k in ("answer_kind", "answer_display", "answer_exact", "paths")},
                    "names": sorted(scene.entities.values()), "verifier": "ownership_factory.scorer.grade",
                    "reward": "1.0 if joint_ok else 0.5 if value_ok or evidence_ok else 0.0",
                    "item_id": key["item_id"]}) + "\n")
                n["rlvr"] += 1
    card = {"source": source, "counts": n, "heldout_excluded": True,
            "note": "Every image passed the pixel readback; references come from the two-solver proof. DPO "
                    "negatives are deterministic predicted mistakes (named), not model outputs."}
    (out / "card.json").write_text(json.dumps(card, indent=1))
    return card


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default="scale-v2-L1")
    ap.add_argument("--limit", type=int, help="cases per family")
    ap.add_argument("--out")
    a = ap.parse_args()
    print(export(a.source, Path(a.out or DATA / "training" / a.source), a.limit))

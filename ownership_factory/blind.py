"""Blind evaluation bundles: export, leakage check, operator instructions.

Layout of a bundle (evidence/bundles/<bundle_id>/):
  operator/                      <- the ONLY folder an operator or a model ever sees
    README_OPERATOR.md
    INDEX.csv                    number, input file(s), input type -- no answers, no conditions
    items/NN_q-xxxxxx.png        freshly encoded PNG, no metadata
    items/NN_q-xxxxxx.prompt.txt exact text to paste
    responses/<SLOT>/NN_q-xxxxxx.reply.txt   empty slots the operator fills
  private/                       <- never shared: mapping to item ids, conditions, hashes
    mapping.json
"""

from __future__ import annotations

import csv
import io
import json
import random
import re
import time
from pathlib import Path

from PIL import Image

from .dataset import load_manifest
from .paths import DATA, EVIDENCE
from .prompt import image_prompt, image_prompt_v, text_prompt, text_prompt_v
from .render import encode_png, pixel_hash, png_chunks
from .schema import Scene, sha256_bytes, sha256_json

CONDITIONS = ("full_image", "redraw_image", "labels_only_image", "edge_list_text")
NAME_RE = re.compile(r"^\d{2}_q-[0-9a-f]{6}\.(png|prompt\.txt)$")
FORBIDDEN_WORDS = ("rewire", "redraw", "labels-only", "labels_only", "heldout", "held-out", "diagnostic", "gold",
                   "answer_display", "item_id", "case_id", "group_id", "worked")

OPERATOR_README = """# Blind evaluation bundle {bundle_id}

You are collecting model replies. You do not need to write code.

There are {n_image} image requests and {n_text} text-only requests for each model slot.

For each numbered item, in order:

1. Start a **fresh chat** (new conversation, no memory/project files, no custom instructions; turn off
   unrelated tools such as web search if the interface allows, and note their state).
2. For an image item: attach `items/NN_q-xxxxxx.png`, then paste the whole text of
   `items/NN_q-xxxxxx.prompt.txt` exactly. For a text-only item: paste the `.prompt.txt` only.
3. Send once. Do not add hints, do not say whether it was right, do not ask follow-up questions,
   and do not regenerate to get a better answer.
4. Copy the **complete** reply unchanged into `responses/<SLOT>/NN_q-xxxxxx.reply.txt`.
   If the model returned nothing, write `<<EMPTY>>`. If the interface failed before any reply, write
   `<<INTERFACE_ERROR>> short description`.
5. Fill in `responses/<SLOT>/RUN_INFO.txt`: the model label exactly as the interface shows it, the
   interface (e.g. chatgpt.com web), the date and time you started and finished, and any settings
   you could see (e.g. a "thinking" toggle).

If you are interrupted, simply continue with the next empty reply file later; filled files are kept.
When done, return the `responses/` folder. Import and scoring are one command:

    ofactory import-replies --bundle {bundle_id} --slot <SLOT> --model-label "<label>" --interface "<interface>"
"""


def _rng(bundle_id: str):
    return random.Random(f"bundle|{bundle_id}")


def plan_items(manifest: dict) -> list:
    """Frozen evaluation plan: 12 full images + diagnostic controls (redraw, labels-only, edge list)."""
    cases = {c["case_id"]: c for c in manifest["cases"]}
    items = []
    for cid in manifest["heldout_case_ids"]:
        c = cases[cid]
        for v in ("base", "rewire"):
            k = c["variants"][v]["key"]
            items.append({"condition": "full_image", "case_id": cid, "variant": v, "item_id": k["item_id"],
                          "family": c["family"], "keys": [k["item_id"]], "level": c.get("level", 0)})
    controls = manifest.get("controls", ["redraw_image", "labels_only_image", "edge_list_text"])
    for cid in manifest["diagnostic_case_ids"]:
        c = cases[cid]
        kb = c["variants"]["base"]["key"]
        kd = c["variants"]["redraw"]["key"]
        kr = c["variants"]["rewire"]["key"]
        items.append({"condition": "redraw_image", "case_id": cid, "variant": "redraw", "item_id": kd["item_id"],
                      "family": c["family"], "keys": [kd["item_id"]], "level": c.get("level", 0)})
        if "labels_only_image" in controls:
            items.append({"condition": "labels_only_image", "case_id": cid, "variant": "labels_only",
                          "item_id": f"{kb['item_id']}-labels", "family": c["family"],
                          "keys": [kb["item_id"], kr["item_id"]], "level": c.get("level", 0)})
        items.append({"condition": "edge_list_text", "case_id": cid, "variant": "base_text",
                      "item_id": f"{kb['item_id']}-text", "family": c["family"], "keys": [kb["item_id"]],
                      "level": c.get("level", 0)})
    return items


def plan_completion(manifest: dict) -> list:
    """Controls completion: redraw + edge-list text for every held-out group NOT already in the diagnostic
    subset, so that every held-out case is seen as (one-arrow change, layout redraw, written connections)."""
    cases = {c["case_id"]: c for c in manifest["cases"]}
    diag = set(manifest["diagnostic_case_ids"])
    items = []
    for cid in manifest["heldout_case_ids"]:
        if cid in diag:
            continue
        c = cases[cid]
        kb, kd = c["variants"]["base"]["key"], c["variants"]["redraw"]["key"]
        items.append({"condition": "redraw_image", "case_id": cid, "variant": "redraw", "item_id": kd["item_id"],
                      "family": c["family"], "keys": [kd["item_id"]], "level": c.get("level", 0)})
        items.append({"condition": "edge_list_text", "case_id": cid, "variant": "base_text",
                      "item_id": f"{kb['item_id']}-text", "family": c["family"], "keys": [kb["item_id"]],
                      "level": c.get("level", 0)})
    return items


def export_bundle(bundle_id: str, slots=("MODEL_A", "MODEL_B"), dataset_dir: Path | None = None,
                  out_root: Path | None = None, items: list | None = None) -> Path:
    dataset_dir = Path(dataset_dir or DATA / "dataset")
    manifest = load_manifest(dataset_dir / "manifest.json")
    cases = {c["case_id"]: c for c in manifest["cases"]}
    root = Path(out_root or EVIDENCE / "bundles") / bundle_id
    if root.exists():
        raise FileExistsError(f"{root} exists; bundles are immutable once exported")
    op, priv = root / "operator", root / "private"
    (op / "items").mkdir(parents=True)
    priv.mkdir(parents=True)
    plan = items if items is not None else plan_items(manifest)
    pv = manifest.get("prompt_version", "1.0")
    rng = _rng(bundle_id)
    order = list(range(len(plan)))
    rng.shuffle(order)
    used = set()
    mapping = []
    for n, idx in enumerate(order, start=1):
        it = dict(plan[idx])
        while True:
            bid = f"q-{rng.getrandbits(24):06x}"
            if bid not in used:
                used.add(bid)
                break
        stem = f"{n:02d}_{bid}"
        c = cases[it["case_id"]]
        base_key = c["variants"]["base"]["key"]
        if it["condition"] in ("full_image", "redraw_image"):
            key = c["variants"][it["variant"]]["key"]
            src = Image.open(dataset_dir / "images" / f"{key['item_id']}.png")
            png = encode_png(src)
            prompt = image_prompt_v(key["question"], pv)
            expected_image_hash = key["image_hash"]
        elif it["condition"] == "labels_only_image":
            src = Image.open(dataset_dir / "images" / f"labels-{it['case_id'].replace(':', '-')}.png")
            png = encode_png(src)
            prompt = image_prompt_v(base_key["question"], pv)
            expected_image_hash = c.get("labels_only_hash")
        else:
            scene = Scene.from_dict(c["variants"]["base"]["scene"])
            png = None
            prompt = text_prompt_v(base_key["question"], scene, pv)
            expected_image_hash = None
        if png is not None:
            (op / "items" / f"{stem}.png").write_bytes(png)
        (op / "items" / f"{stem}.prompt.txt").write_text(prompt)
        it.update(number=n, blind_id=bid, stem=stem, input_type="image" if png else "text",
                  image_hash=sha256_bytes(png) if png else None,
                  pixel_hash=pixel_hash(Image.open(io.BytesIO(png))) if png else None,
                  expected_image_hash=expected_image_hash, prompt_hash=sha256_json(prompt))
        mapping.append(it)
    with open(op / "INDEX.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["number", "image_file", "prompt_file", "input_type", "reply_file"])
        for it in mapping:
            w.writerow([it["number"], f"items/{it['stem']}.png" if it["input_type"] == "image" else "",
                        f"items/{it['stem']}.prompt.txt", it["input_type"], f"{it['stem']}.reply.txt"])
    for slot in slots:
        d = op / "responses" / slot
        d.mkdir(parents=True)
        for it in mapping:
            (d / f"{it['stem']}.reply.txt").write_text("")
        (d / "RUN_INFO.txt").write_text("model_label:\ninterface:\nstarted_at:\nfinished_at:\nvisible_settings:\n"
                                        "tools_or_memory_state:\nnotes:\n")
    n_img = sum(1 for it in mapping if it["input_type"] == "image")
    (op / "README_OPERATOR.md").write_text(OPERATOR_README.format(bundle_id=bundle_id, n_image=n_img,
                                                                  n_text=len(mapping) - n_img))
    meta = {"bundle_id": bundle_id, "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "manifest_hash": manifest["manifest_hash"], "versions": manifest["versions"],
            "n_items": len(mapping), "slots": list(slots), "items": mapping}
    (priv / "mapping.json").write_text(json.dumps(meta, indent=1))
    problems = check_bundle(root, dataset_dir)
    (priv / "leakage_check.json").write_text(json.dumps({"problems": problems, "checked_utc": meta["created_utc"]},
                                                        indent=1))
    if problems:
        raise RuntimeError(f"bundle failed leakage check: {problems[:5]}")
    return root


def _dataset_for(meta: dict) -> Path:
    """The frozen dataset a bundle was exported from: matched on manifest_hash, else on its case ids (4 Dec fix:
    check-bundle used to assume data/dataset and crashed on bundles built from datasets v2-v5)."""
    dirs = sorted(d for d in DATA.glob("dataset*") if (d / "manifest.json").exists())
    want = {it["case_id"] for it in meta["items"]}
    for d in dirs:
        m = load_manifest(d / "manifest.json")
        if meta.get("manifest_hash") and m.get("manifest_hash") == meta["manifest_hash"]:
            return d
    for d in dirs:
        if want <= {c["case_id"] for c in load_manifest(d / "manifest.json")["cases"]}:
            return d
    return DATA / "dataset"


def check_bundle(root: Path, dataset_dir: Path | None = None) -> list:
    """Leakage and integrity audit of the operator folder. Returns a list of problems."""
    root = Path(root)
    op = root / "operator"
    meta = json.loads((root / "private" / "mapping.json").read_text())
    dataset_dir = Path(dataset_dir or _dataset_for(meta))
    manifest = load_manifest(dataset_dir / "manifest.json")
    cases = {c["case_id"]: c for c in manifest["cases"]}
    pv = manifest.get("prompt_version", "1.0")
    problems = []
    forbidden = set(FORBIDDEN_WORDS)
    for c in manifest["cases"]:
        forbidden.add(c["case_id"])
        for v in c["variants"].values():
            k = v["key"]
            forbidden.update({k["item_id"], k["group_id"]})
            if k["answer_kind"] == "percent" and k["answer_display"] != "0.00%":
                forbidden.add(k["answer_display"])
                for cc in k["contributions"]:
                    forbidden.add(cc["display"])
            for p in k["paths"]:
                forbidden.add(json.dumps(p))
                forbidden.add(json.dumps(p, separators=(",", ":")))
                forbidden.add(" → ".join(p))
                forbidden.add(" -> ".join(p))
    allowed_top = {"README_OPERATOR.md", "INDEX.csv", "items", "responses"}
    for p in op.iterdir():
        if p.name not in allowed_top:
            problems.append(f"unexpected file in operator/: {p.name}")
    for p in (op / "items").iterdir():
        if not NAME_RE.match(p.name):
            problems.append(f"bad item filename {p.name}")
    by_stem = {it["stem"]: it for it in meta["items"]}
    for it in meta["items"]:
        pfile = op / "items" / f"{it['stem']}.prompt.txt"
        if not pfile.exists() or (it["input_type"] == "image" and not (op / "items" / f"{it['stem']}.png").exists()):
            problems.append(f"{it['stem']}: item file missing or renamed")
            continue
        prompt = pfile.read_text()
        if sha256_json(prompt) != it["prompt_hash"]:
            problems.append(f"{it['stem']}: prompt changed after export")
        c = cases[it["case_id"]]
        base_q = c["variants"]["base"]["key"]["question"]
        q = c["variants"][it["variant"]]["key"]["question"] if it["variant"] in c["variants"] else base_q
        if it["condition"] == "edge_list_text":
            exp = text_prompt_v(base_q, Scene.from_dict(c["variants"]["base"]["scene"]), pv)
        else:
            exp = image_prompt_v(q, pv)
        if prompt != exp:
            problems.append(f"{it['stem']}: prompt differs from frozen template")
        if it["input_type"] == "image":
            data = (op / "items" / f"{it['stem']}.png").read_bytes()
            chunks = set(png_chunks(data))
            if not chunks <= {"IHDR", "IDAT", "IEND"}:
                problems.append(f"{it['stem']}.png has metadata chunks {sorted(chunks)}")
            if sha256_bytes(data) != it["image_hash"]:
                problems.append(f"{it['stem']}.png bytes changed after export")
            if it["condition"] != "labels_only_image":
                if pixel_hash(Image.open(io.BytesIO(data))) != c["variants"][it["variant"]]["pixel_hash"]:
                    problems.append(f"{it['stem']}.png pixels differ from the frozen dataset image")
            for s in forbidden:
                if s.encode() in data:
                    problems.append(f"{it['stem']}.png contains forbidden bytes {s!r}")
    texts = [op / "README_OPERATOR.md", op / "INDEX.csv"] + sorted((op / "items").glob("*.txt"))
    for t in texts:
        body = t.read_text()
        low = body.lower()
        for s in forbidden:
            if s.lower() in low:
                problems.append(f"{t.name} contains forbidden text {s!r}")
    for slot_dir in (op / "responses").iterdir() if (op / "responses").exists() else []:
        for f in slot_dir.iterdir():
            if f.name == "RUN_INFO.txt":
                continue
            stem = f.name.replace(".reply.txt", "")
            if stem not in by_stem:
                problems.append(f"unexpected response file {slot_dir.name}/{f.name}")
    return sorted(set(problems))


__all__ = ["export_bundle", "check_bundle", "plan_items", "CONDITIONS"]

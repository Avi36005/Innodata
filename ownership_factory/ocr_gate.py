"""Independent OCR gate (PaddleOCR PP-OCR, an engine that is not one of the evaluated models).

For every model-facing image, each printed company name and each stake label must be read back by
OCR at its own location on the chart:
  * names: an OCR line whose centre lies inside the entity box must match the name (similarity >= 0.8
    after case/space normalisation); level-2 jurisdiction lines are checked the same way;
  * stake labels: an OCR line whose centre lies inside the label plate (inflated by a small margin for
    the scanned-page rotation) must match the percentage exactly after normalisation ("62.5%");
  * any other OCR text outside the header/legend bands is reported as unexpected text.
The gate runs PaddleOCR in its own environment (`.venv-ocr`) through scripts/ocr_worker.py.

    python -m ownership_factory.ocr_gate dataset      # all frozen level-0 images
    python -m ownership_factory.ocr_gate dataset-v2   # all frozen level-1/2 images
    python -m ownership_factory.ocr_gate scale-v2-L1 --sample 150
"""

from __future__ import annotations

import argparse
import difflib
import os
import json
import random
import re
import subprocess
import time
from pathlib import Path

from .paths import DATA, EVIDENCE, ROOT

OCR_PY = ROOT / ".venv-ocr" / "bin" / "python"
WORKER = ROOT / "scripts" / "ocr_worker.py"
NAME_SIM = 0.80


class OCRWorker:
    def __init__(self):
        if not OCR_PY.exists():
            raise RuntimeError("PaddleOCR environment missing: create .venv-ocr (see README)")
        self.p = subprocess.Popen([str(OCR_PY), str(WORKER)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, bufsize=1)
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("OCR worker exited during start-up")
            if line.strip().startswith("{") and json.loads(line).get("ready"):
                break

    def read(self, path: Path) -> dict:
        self.p.stdin.write(str(path) + "\n")
        self.p.stdin.flush()
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("OCR worker died")
            if line.strip().startswith("{"):
                return json.loads(line)

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=30)
        except Exception:
            self.p.kill()


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().casefold()


def _pct(s: str) -> str:
    # a connector touching a label can be read as a leading dash or bar ("-20%"): strip line marks at the edges
    t = re.sub(r"\s+", "", s).replace(",", ".").casefold()
    return re.sub(r"^[-–—|_.:;]+|[-–—|_:;]+$", "", t)


def _is_drawing_noise(text: str, score: float) -> bool:
    """OCR reads of line crossings and arrowheads: symbol-only, or a single character without a % sign
    (e.g. 'X' at a crossing, 'Y'/'V' at an arrowhead). Real chart text is always longer."""
    t = text.strip()
    if not re.search(r"[A-Za-z0-9]", t) or score < 0.5:
        return True
    core = re.sub(r"[^A-Za-z0-9%]", "", t)
    return len(core) <= 1 and "%" not in t


def _centre(b):
    return (b[0] + b[2]) / 2, (b[1] + b[3]) / 2


def _inside(pt, r, pad=0):
    return r[0] - pad <= pt[0] <= r[2] + pad and r[1] - pad <= pt[1] <= r[3] + pad


def _to_page(items: list, photo: dict) -> list:
    """Level 3: OCR ran on the raw photo. Map each OCR box back to page coordinates with the KNOWN capture geometry
    (photo -> page perspective), so positions can be compared with the drawn primitives."""
    from .render2 import _persp_coeffs

    W, H = photo["page"]
    a, b, c, d, e, f, g, h = _persp_coeffs(photo["quad"], [(0, 0), (W, 0), (W, H), (0, H)])
    out = []
    for it in items:
        x0, y0, x1, y1 = it["box"]
        pts = []
        for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
            w = g * x + h * y + 1
            pts.append(((a * x + b * y + c) / w, (d * x + e * y + f) / w))
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        out.append(dict(it, box=[min(xs), min(ys), max(xs), max(ys)]))
    return out


def check(ocr: dict, prims: dict, scanned: bool = False, photo: dict | None = None, hidden: dict | None = None) -> dict:
    """Compare OCR output with the drawn primitives. Returns {"problems": [...], "read": n, "expected": n}.
    photo: level-3 capture params (OCR boxes are mapped back to the page). hidden: a stained stake that must NOT be
    read (hidden-stake probe); it is excluded from the expected labels and reported if OCR recovers it."""
    pad = 16 if photo else 12 if scanned else 4
    items = _to_page(ocr.get("items", []), photo) if photo else ocr.get("items", [])
    used = set()
    problems, expected = [], 0
    for bx in prims["boxes"].values():
        rect = (bx["x"], bx["y"], bx["x"] + bx["w"], bx["y"] + bx["h"])
        inside = [i for i, it in enumerate(items) if _inside(_centre(it["box"]), rect, pad)]
        texts = [(i, items[i]["text"]) for i in inside]
        want = [bx["name"]]
        jur = (prims.get("jurisdiction") or {}).get(bx["id"])
        if jur:
            want.append(f"({jur})")
        for w in want:
            expected += 1
            best = max(texts, key=lambda t: difflib.SequenceMatcher(None, _norm(t[1]), _norm(w)).ratio(), default=None)
            sim = difflib.SequenceMatcher(None, _norm(best[1]), _norm(w)).ratio() if best else 0.0
            if best is None or sim < NAME_SIM:
                problems.append(f"name_not_read:{w!r} got {best[1] if best else None!r} ({sim:.2f})")
            else:
                used.add(best[0])
    # OCR may merge neighbouring labels into one line ("50% 11%"): split into words, each with its
    # proportional share of the line box, and match labels word by word at their own location.
    words = []
    for i, it in enumerate(items):
        txt = it["text"]
        x0, y0, x1, y1 = it["box"]
        n = max(1, len(txt))
        for m in re.finditer(r"\S+", txt):
            a, b = m.start() / n, m.end() / n
            words.append((i, m.group(0), (x0 + a * (x1 - x0), y0, x0 + b * (x1 - x0), y1)))
    words_used = set()
    hidden_read = False
    for e in prims["edges"]:
        if not e.get("plate"):
            continue
        if hidden and e["owner_name"] == hidden["owner"] and e["owned_name"] == hidden["owned"]:
            cands = [k for k, w in enumerate(words) if _inside(_centre(w[2]), e["plate"], pad + 6)]
            if any(_pct(words[k][1]) == _pct(e["label"]) for k in cands):
                hidden_read = True
                problems.append(f"hidden_label_read:{e['label']} at {e['owner_name']}->{e['owned_name']}")
            words_used.update(cands)  # whatever OCR makes of the stain is not 'unexpected text'
            continue
        expected += 1
        r = e["plate"]
        cands = [k for k, w in enumerate(words) if _inside(_centre(w[2]), r, pad + 6)]
        hit = [k for k in cands if _pct(words[k][1]) == _pct(e["label"])]
        if not hit:
            got = [words[k][1] for k in cands]
            problems.append(f"label_not_read:{e['label']} at {e['owner_name']}->{e['owned_name']} got {got}")
        else:
            words_used.add(hit[0])
    for k in words_used:
        used.add(("w", k))
    H = prims["canvas"][1]
    top_band = 112 if prims.get("level", 0) >= 2 else 0
    line_used = {i for i in used if isinstance(i, int)} | {words[k][0] for k in words_used}
    for i, it in enumerate(items):
        if i in line_used:
            # a merged line is fine only if every word in it was matched
            ws = [k for k, w in enumerate(words) if w[0] == i and not _is_drawing_noise(w[1], 1.0)]
            if any(isinstance(x, int) and x == i for x in used) or all(k in words_used for k in ws):
                continue  # every real word on the line was matched (a stray '-' from a touching line is noise)
        if _is_drawing_noise(it["text"], it.get("score", 1)):
            continue  # line crossings / arrowheads read as 'X', '+', '|', '' : drawing noise, not text
        cy = _centre(it["box"])[1]
        if cy < top_band or cy > H - 90:  # page header / legend lines
            continue
        problems.append(f"unexpected_text:{it['text']!r} at {[round(v) for v in it['box']]}")
    out = {"problems": problems, "expected": expected,
           "matched": sum(1 for x in used if isinstance(x, int)) + len([k for k in words_used if not hidden
                                                                         or not _hidden_word(k, words, prims, hidden, pad)])}
    if hidden:
        out["hidden_label_read"] = hidden_read
    return out


def _hidden_word(k, words, prims, hidden, pad):
    for e in prims["edges"]:
        if e.get("plate") and e["owner_name"] == hidden["owner"] and e["owned_name"] == hidden["owned"]:
            return _inside(_centre(words[k][2]), e["plate"], pad + 6)
    return False


def _items_for(ds: str, sample: int | None, seed: str):
    if ds.startswith("scale"):
        root = DATA / "scale" / ds
        recs = [json.loads(x) for x in (root / "cases.jsonl").open()]
        random.Random(seed).shuffle(recs)
        recs = recs[: (sample or len(recs))]
        for r in recs:
            for v, x in r["variants"].items():
                yield (r["case_id"], v, root / "images" / f"{x['key']['item_id']}.png", None, r.get("level", 0),
                       (r.get("scan") or {}).get(v), None)
    else:
        root = DATA / ds
        m = json.loads((root / "manifest.json").read_text())
        for c in m["cases"]:
            for v, x in c["variants"].items():
                iid = x["key"]["item_id"]
                yield (c["case_id"], v, root / "images" / f"{iid}.png", root / "prims" / f"{iid}.json", c.get("level", 0),
                       (c.get("scan") or {}).get(v), (c.get("hidden_edge") or {}).get(v))


def run_gate(ds: str, sample: int | None = None) -> dict:
    """Gate a frozen dataset (uses stored primitives) or a sample of a scale set (re-derives primitives)."""
    from .factory import build_case
    from .factory2 import build_case2

    w = OCRWorker()
    rows, t0 = [], time.time()
    (EVIDENCE / "ocr_gate").mkdir(parents=True, exist_ok=True)
    raw_log = (EVIDENCE / "ocr_gate" / f"{ds}_raw_ocr.jsonl").open("w")
    try:
        cache = {}
        for case_id, v, img, prims_path, level, scan, hidden in _items_for(ds, sample, f"ocr|{ds}"):
            if prims_path is not None:
                prims = json.loads(prims_path.read_text())
            else:  # scale sets store images only; rebuild the case deterministically to get its geometry
                if case_id not in cache:
                    parts = case_id.split(":")
                    cache = {case_id: (build_case(parts[0], int(parts[1])) if level == 0 else
                                       build_case2(parts[1], int(parts[2]), level))}
                prims = cache[case_id].variants[v].prims
            res = w.read(img)
            if isinstance(res.get("path"), str):  # never store an absolute (personal) path in evidence
                res["path"] = os.path.relpath(res["path"], ROOT)
            raw_log.write(json.dumps({"case_id": case_id, "variant": v, "image": img.name, **res}) + "\n")
            if "error" in res:
                rows.append({"case_id": case_id, "variant": v, "level": level, "error": res["error"]})
                continue
            photo = scan if isinstance(scan, dict) and "quad" in scan else None
            chk = check(res, prims, scanned=(level >= 2), photo=photo, hidden=hidden)
            rows.append({"case_id": case_id, "variant": v, "level": level, "image": img.name,
                         "seconds": res["seconds"], **chk})
    finally:
        w.close()
        raw_log.close()
    bad = [r for r in rows if r.get("problems") or r.get("error")]
    summary = {"dataset": ds, "engine": "PaddleOCR 3.3.2 (PP-OCR, PaddlePaddle 3.2.1)", "images": len(rows),
               "passed": len(rows) - len(bad), "failed": len(bad),
               "tokens_expected": sum(r.get("expected", 0) for r in rows),
               "tokens_matched": sum(r.get("matched", 0) for r in rows),
               "mean_seconds_per_image": round(sum(r.get("seconds", 0) for r in rows) / max(1, len(rows)), 2),
               "wall_seconds": round(time.time() - t0, 1),
               "failures": bad[:200]}
    out = EVIDENCE / "ocr_gate"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{ds}{'_sample' + str(sample) if sample else ''}.json").write_text(json.dumps(summary, indent=1))
    return summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset")
    ap.add_argument("--sample", type=int)
    a = ap.parse_args()
    s = run_gate(a.dataset, a.sample)
    print(json.dumps({k: v for k, v in s.items() if k != "failures"}, indent=1))
    for f in s["failures"][:15]:
        print(f["case_id"], f["variant"], (f.get("problems") or [f.get("error")])[:3])


def rescore_cached(ds: str) -> dict:
    """Re-apply the gate rules to cached raw OCR output (no OCR run needed)."""
    raw = EVIDENCE / "ocr_gate" / f"{ds}_raw_ocr.jsonl"
    m = json.loads((DATA / ds / "manifest.json").read_text())
    level = {c["case_id"]: c.get("level", 0) for c in m["cases"]}
    rows = []
    for line in raw.open():
        r = json.loads(line)
        iid = r["image"].removesuffix(".png")
        prims = json.loads((DATA / ds / "prims" / f"{iid}.json").read_text())
        chk = check(r, prims, scanned=level.get(r["case_id"], 0) >= 2)
        rows.append({"case_id": r["case_id"], "variant": r["variant"], "level": level.get(r["case_id"], 0), **chk})
    bad = [x for x in rows if x["problems"]]
    out = {"dataset": ds, "source": "cached raw OCR (PaddleOCR PP-OCRv5 mobile)", "images": len(rows),
           "passed": len(rows) - len(bad), "failed": len(bad), "tokens_expected": sum(x["expected"] for x in rows),
           "tokens_matched": sum(x["matched"] for x in rows), "failures": bad}
    (EVIDENCE / "ocr_gate" / f"{ds}.json").write_text(json.dumps(out, indent=1))
    return out

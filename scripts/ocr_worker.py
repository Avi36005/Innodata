"""PaddleOCR worker (runs in .venv-ocr). Reads image paths on stdin, writes one JSON line per image.

Output per image: {"path", "seconds", "items": [{"text", "score", "box": [x0, y0, x1, y1]}]}
PaddleOCR is never one of the evaluated models; it only checks that printed text is machine-readable.
"""

import json
import os
import sys
import time

os.environ.setdefault("DISABLE_MODEL_SOURCE_CHECK", "True")

from paddleocr import PaddleOCR  # noqa: E402

MODEL_DET = os.environ.get("OCR_DET", "PP-OCRv5_mobile_det")
MODEL_REC = os.environ.get("OCR_REC", "en_PP-OCRv5_mobile_rec")
ocr = PaddleOCR(use_doc_orientation_classify=False, use_doc_unwarping=False, use_textline_orientation=False,
                text_detection_model_name=MODEL_DET, text_recognition_model_name=MODEL_REC)
print(json.dumps({"ready": True, "det": MODEL_DET, "rec": MODEL_REC}), flush=True)
for line in sys.stdin:
    path = line.strip()
    if not path:
        continue
    t0 = time.time()
    try:
        r = ocr.predict(path)[0]
        items = []
        for text, score, poly in zip(r["rec_texts"], r["rec_scores"], r["rec_polys"]):
            xs = [float(p[0]) for p in poly]
            ys = [float(p[1]) for p in poly]
            items.append({"text": text, "score": round(float(score), 4),
                          "box": [min(xs), min(ys), max(xs), max(ys)]})
        out = {"path": path, "seconds": round(time.time() - t0, 2), "items": items}
    except Exception as e:  # report, never crash the gate
        out = {"path": path, "error": str(e)[:300]}
    print(json.dumps(out), flush=True)

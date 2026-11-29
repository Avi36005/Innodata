"""Independent OCR gate (PaddleOCR): clean charts pass, planted text faults are caught.

Skipped automatically when the separate PaddleOCR environment (.venv-ocr) is not installed.
"""

import copy
import json

import pytest

from ownership_factory.ocr_gate import OCR_PY, OCRWorker, check
from ownership_factory.paths import DATA

pytestmark = pytest.mark.skipif(not OCR_PY.exists(), reason="PaddleOCR environment (.venv-ocr) not installed")


@pytest.fixture(scope="module")
def worker():
    w = OCRWorker()
    yield w
    w.close()


def _render_to(tmp_path, prims, name):
    from ownership_factory.render import encode_png, render

    p = tmp_path / name
    p.write_bytes(encode_png(render(prims)))
    return p


@pytest.fixture(scope="module")
def worked_b():
    item = "it-7ba0aa766fae"  # worked example B, original
    return json.loads((DATA / "dataset" / "prims" / f"{item}.json").read_text()), DATA / "dataset" / "images" / f"{item}.png"


def test_clean_chart_passes(worker, worked_b):
    prims, png = worked_b
    r = check(worker.read(png.resolve()), prims)
    assert r["problems"] == [] and r["matched"] == r["expected"]


def test_missing_label_caught(worker, worked_b, tmp_path):
    prims, _ = worked_b
    bad = copy.deepcopy(prims)
    bad["edges"][0]["hide_label"] = True
    r = check(worker.read(_render_to(tmp_path, bad, "nolabel.png")), prims)
    assert any(p.startswith("label_not_read") for p in r["problems"]), r


def test_wrong_name_caught(worker, worked_b, tmp_path):
    prims, _ = worked_b
    bad = copy.deepcopy(prims)
    k = sorted(bad["boxes"])[0]
    bad["boxes"][k]["name"] = "Zzyxq"
    r = check(worker.read(_render_to(tmp_path, bad, "badname.png")), prims)
    assert any(p.startswith("name_not_read") for p in r["problems"]), r


def test_swapped_labels_caught(worker, worked_b, tmp_path):
    prims, _ = worked_b
    bad = copy.deepcopy(prims)
    bad["edges"][0]["label"], bad["edges"][1]["label"] = bad["edges"][1]["label"], bad["edges"][0]["label"]
    r = check(worker.read(_render_to(tmp_path, bad, "swapped.png")), prims)
    assert any(p.startswith("label_not_read") for p in r["problems"]), r

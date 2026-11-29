"""OCR gate matching rules (no OCR engine needed)."""

from ownership_factory.ocr_gate import _is_drawing_noise, _pct, check


def test_noise_rules():
    for t in ("X", "Y", "+", "|", "", "2", "A"):
        assert _is_drawing_noise(t, 1.0), t
    for t in ("Nova", "4%", "62.5%", "Kelp Finance BV", "(UAE)"):
        assert not _is_drawing_noise(t, 1.0), t


def test_label_edge_marks_stripped():
    assert _pct("-20%") == "20%" and _pct("- 17.5%") == "17.5%" and _pct("62,5 %") == "62.5%"


def test_check_flags_real_stray_text():
    prims = {"canvas": [400, 300], "boxes": {"a": {"id": "a", "name": "Nova", "x": 10, "y": 10, "w": 100, "h": 40}},
             "edges": []}
    ocr = {"items": [{"text": "Nova", "score": 0.99, "box": [30, 20, 80, 40]},
                     {"text": "Secret 30%", "score": 0.98, "box": [200, 150, 300, 170]},
                     {"text": "X", "score": 0.9, "box": [150, 100, 160, 110]}]}
    r = check(ocr, prims)
    assert r["matched"] == 1 and len(r["problems"]) == 1 and "Secret" in r["problems"][0]

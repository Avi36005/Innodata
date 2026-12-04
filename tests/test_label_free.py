"""The label-free rule only flags triples that cannot all be right."""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("lf", Path(__file__).resolve().parents[1] / "scripts" / "label_free_check.py")
lf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lf)


def test_all_right_is_never_flagged():
    assert not lf.flagged("18.00%", "6.00%", "18%")


def test_redraw_changed_answer_is_flagged():
    assert lf.flagged("18.00%", "6.00%", "20.00%")


def test_ignoring_the_moved_arrow_is_flagged():
    assert lf.flagged("18.00%", "18.00%", "18.00%")


def test_missing_answer_is_flagged():
    assert lf.flagged(None, "6.00%", "18.00%")


def test_compute_counts(tmp_path):
    def it(v, a, ok, cond="full_image"):
        return {"model_label": "m", "run_id": "kb1__m", "case_id": "c1", "condition": cond, "variant": v,
                "parsed_answer": a, "value_ok": ok}
    items = [it("base", "18%", True), it("rewire", "18%", False), it("redraw", "18%", True, "redraw_image")]
    out = lf.compute({"headline_pairs": {"m": {"pairs_completed": 1, "scheduled_pairs": 1}}}, items)
    assert out["caught_without_key"]["k"] == 1 and out["false_alarms_on_fully_right_cases"]["k"] == 0

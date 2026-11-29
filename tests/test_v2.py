"""Benchmark v2 (levels 1-2): contract, determinism and trapped faults for the orthogonal readback."""

import copy
import io

import pytest
from PIL import Image, ImageDraw

from ownership_factory.factory2 import build_case2
from ownership_factory.layout_ortho import HEAD_HALF, HEAD_LEN, _segments
from ownership_factory.render2 import render_ortho
from ownership_factory.visual_qa2 import check_rendered2


@pytest.fixture(scope="module")
def case_l1():
    return build_case2("two_path_total", 8, 1)


def test_contract(case_l1):
    c = case_l1
    b, r, d = c.variants["base"], c.variants["rewire"], c.variants["redraw"]
    assert b.key.question == r.key.question == d.key.question
    assert b.key.answer_display != r.key.answer_display
    assert b.key.answer_display == d.key.answer_display
    assert b.prims["boxes"] == r.prims["boxes"]
    # every route except the moved one is identical
    key = lambda e: (e["owner"], e["owned"])  # noqa: E731
    be = {key(e): e["points"] for e in b.prims["edges"]}
    re = {key(e): e["points"] for e in r.prims["edges"]}
    diff = [k for k in set(be) | set(re) if be.get(k) != re.get(k)]
    assert len(diff) == 2  # the old route disappears, the new one appears
    assert all(not v.qa_problems for v in c.variants.values())


def test_deterministic(case_l1):
    again = build_case2("two_path_total", 8, 1)
    assert [v.image_hash for v in again.variants.values()] == [v.image_hash for v in case_l1.variants.values()]


def _edge(prims, i):
    return prims["edges"][i]


def test_trap_wrong_box(case_l1):
    v = case_l1.variants["base"]
    bad = copy.deepcopy(v.prims)
    e = bad["edges"][0]
    other = next(b for k, b in bad["boxes"].items() if k not in (e["owner"], e["owned"]) and b["y"] > bad["boxes"][e["owner"]]["y"])
    x = other["x"] + other["w"] // 2
    oy = bad["boxes"][e["owner"]]["y"] + bad["boxes"][e["owner"]]["h"]
    lane = e["lane_y"]
    e["points"] = [(e["out_x"], oy), (e["out_x"], lane), (x, lane), (x, other["y"])]
    e["segments"] = _segments(e["points"][:-1] + [(x, other["y"] - HEAD_LEN)])
    e["head"] = [(x, other["y"]), (x - HEAD_HALF, other["y"] - HEAD_LEN), (x + HEAD_HALF, other["y"] - HEAD_LEN)]
    e["hide_label"] = True
    probs = check_rendered2(render_ortho(bad), bad, v.scene)
    assert any("missing_or_wrong" in p or "unexpected" in p or "untraceable" in p for p in probs), probs


def test_trap_label_removed(case_l1):
    v = case_l1.variants["base"]
    bad = copy.deepcopy(v.prims)
    bad["edges"][1]["hide_label"] = True
    probs = check_rendered2(render_ortho(bad), bad, v.scene)
    assert probs, probs


def test_trap_swapped_labels(case_l1):
    v = case_l1.variants["base"]
    bad = copy.deepcopy(v.prims)
    bad["edges"][0]["label"], bad["edges"][1]["label"] = bad["edges"][1]["label"], bad["edges"][0]["label"]
    probs = check_rendered2(render_ortho(bad), bad, v.scene)
    assert any(p.startswith("missing_or_wrong") for p in probs), probs


def test_trap_head_removed(case_l1):
    v = case_l1.variants["base"]
    bad = copy.deepcopy(v.prims)
    bad["edges"][2]["reverse_head"] = True  # arrowhead not drawn
    probs = check_rendered2(render_ortho(bad), bad, v.scene)
    assert probs, probs


def test_trap_stray_line(case_l1):
    v = case_l1.variants["base"]
    img = Image.open(io.BytesIO(v.png)).convert("RGB")
    d = ImageDraw.Draw(img)
    W, H = img.size
    d.line((W - 140, 300, W - 140, 420), fill=(31, 42, 58), width=3)
    probs = check_rendered2(img, v.prims, v.scene)
    assert any(p.startswith("unexplained_ink") for p in probs), probs


def test_level2_scan_is_checked():
    c = build_case2("single_path", 8, 2)
    for v in c.variants.values():
        assert v.scan is not None and abs(v.scan["angle_deg"]) <= 0.7
        assert not v.qa_problems


def _longest_vertical(prims):
    best = None
    for e in prims["edges"]:
        for a, b in e["segments"]:
            if a[0] == b[0] and (best is None or abs(b[1] - a[1]) > best[2]):
                best = (e, (a, b), abs(b[1] - a[1]))
    return best


def test_trap_route_through_box(case_l1):
    """A line drawn across another entity's box must be rejected by geometry AND by the pixel readback."""
    from ownership_factory.layout_ortho import ortho_problems

    v = case_l1.variants["base"]
    bad = copy.deepcopy(v.prims)
    e, (a, b), length = _longest_vertical(bad)
    assert length > 120
    other = next(k for k in bad["boxes"] if k not in (e["owner"], e["owned"]))
    bx = bad["boxes"][other]
    bx["x"] = a[0] - bx["w"] // 2
    bx["y"] = (a[1] + b[1]) // 2 - bx["h"] // 2
    assert any(p.startswith("route_crosses_box") for p in ortho_problems(bad))
    probs = check_rendered2(render_ortho(bad), bad, v.scene)
    assert any(p.startswith("route_through_box") for p in probs), probs


def test_trap_slanted_route(case_l1):
    from ownership_factory.layout_ortho import ortho_problems

    bad = copy.deepcopy(case_l1.variants["base"].prims)
    e = bad["edges"][0]
    (a, b) = e["segments"][-1]
    e["segments"][-1] = (a, (b[0] + 2, b[1]))
    assert any(p.startswith("non_orthogonal_segment") for p in ortho_problems(bad))

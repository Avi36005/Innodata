"""Stage 3 gates: pixel readback passes clean charts and traps deliberately broken ones."""

import copy
import io
import math

import pytest
from PIL import Image, ImageDraw

from ownership_factory.factory import build_case, build_worked
from ownership_factory.layout import HEAD_HALF, HEAD_LEN, Box, connector
from ownership_factory.render import encode_png, pixel_hash, png_chunks, render
from ownership_factory.visual_qa import check_rendered


@pytest.fixture(scope="module")
def worked_a():
    return build_worked("worked-A")


def _reroute(prims, idx, new_owned_id):
    """Redraw edge `idx` so its arrowhead lands on a different box (scene left unchanged)."""
    p = copy.deepcopy(prims)
    e = p["edges"][idx]
    a = Box(**p["boxes"][e["owner"]])
    b = Box(**p["boxes"][new_owned_id])
    tail, tip = connector(a, b)
    L = math.hypot(tip[0] - tail[0], tip[1] - tail[1])
    ux, uy = (tip[0] - tail[0]) / L, (tip[1] - tail[1]) / L
    base = (tip[0] - ux * HEAD_LEN, tip[1] - uy * HEAD_LEN)
    e.update(tail=tail, tip=tip, line_end=base,
             head=[tip, (base[0] - uy * HEAD_HALF, base[1] + ux * HEAD_HALF),
                   (base[0] + uy * HEAD_HALF, base[1] - ux * HEAD_HALF)])
    cx, cy = round((tail[0] + tip[0]) / 2), round((tail[1] + tip[1]) / 2)
    w, h = e["plate"][2] - e["plate"][0], e["plate"][3] - e["plate"][1]
    e["plate"] = (cx - w // 2, cy - h // 2, cx + w - w // 2, cy + h - h // 2)
    e["label_center"] = (cx, cy)
    return p


def test_clean_variants_pass(worked_a):
    for v in worked_a.variants.values():
        img = Image.open(io.BytesIO(v.png))
        assert check_rendered(img, v.prims, v.scene) == []


def test_trap_arrow_attached_to_wrong_box(worked_a):
    v = worked_a.variants["base"]
    idx = next(i for i, e in enumerate(v.prims["edges"]) if e["owner_name"] == "Elm" and e["owned_name"] == "Target")
    bad = _reroute(v.prims, idx, "cove")  # the 30% arrow now visibly points at Cove
    probs = check_rendered(render(bad), bad, v.scene)
    assert any("Elm->Target" in p for p in probs), probs


def test_trap_label_removed(worked_a):
    v = worked_a.variants["base"]
    bad = copy.deepcopy(v.prims)
    bad["edges"][0]["hide_label"] = True
    probs = check_rendered(render(bad), bad, v.scene)
    assert any(p.startswith("label_unreadable") or p.startswith("missing_or_wrong") for p in probs), probs


def test_trap_reversed_arrowhead(worked_a):
    v = worked_a.variants["base"]
    bad = copy.deepcopy(v.prims)
    e = bad["edges"][1]
    e["tail"], e["tip"] = e["tip"], e["tail"]
    L = math.hypot(e["tip"][0] - e["tail"][0], e["tip"][1] - e["tail"][1])
    ux, uy = (e["tip"][0] - e["tail"][0]) / L, (e["tip"][1] - e["tail"][1]) / L
    base = (e["tip"][0] - ux * HEAD_LEN, e["tip"][1] - uy * HEAD_LEN)
    e["line_end"] = base
    e["head"] = [e["tip"], (base[0] - uy * HEAD_HALF, base[1] + ux * HEAD_HALF),
                 (base[0] + uy * HEAD_HALF, base[1] - ux * HEAD_HALF)]
    probs = check_rendered(render(bad), bad, v.scene)
    assert any(p.startswith("reversed_arrow") for p in probs), probs


def test_trap_swapped_labels(worked_a):
    v = worked_a.variants["base"]
    bad = copy.deepcopy(v.prims)
    bad["edges"][0]["label"], bad["edges"][1]["label"] = bad["edges"][1]["label"], bad["edges"][0]["label"]
    probs = check_rendered(render(bad), bad, v.scene)
    assert any(p.startswith("missing_or_wrong") for p in probs), probs


def test_trap_stray_arrow(worked_a):
    v = worked_a.variants["base"]
    img = Image.open(io.BytesIO(v.png)).convert("RGB")
    d = ImageDraw.Draw(img)
    d.line((560, 700, 760, 640), fill=(20, 36, 58), width=3)  # an extra connector to nowhere
    probs = check_rendered(img, v.prims, v.scene)
    assert any(p.startswith("unexplained_ink") for p in probs), probs


def test_png_has_no_metadata_and_is_deterministic(worked_a):
    v = worked_a.variants["base"]
    assert png_chunks(v.png) == ["IHDR", "IDAT", "IEND"] or set(png_chunks(v.png)) <= {"IHDR", "IDAT", "IEND"}
    again = build_worked("worked-A").variants["base"]
    assert again.png == v.png
    assert pixel_hash(Image.open(io.BytesIO(again.png))) == pixel_hash(Image.open(io.BytesIO(v.png)))
    assert encode_png(Image.open(io.BytesIO(v.png))) == v.png


@pytest.mark.parametrize("family", ["intermediary", "single_path", "two_path_total"])
def test_generated_case_contract(family):
    c = build_case(family, 424242)
    b, r, d = c.variants["base"], c.variants["rewire"], c.variants["redraw"]
    assert b.key.question == r.key.question == d.key.question
    assert b.key.answer_display != r.key.answer_display
    assert b.key.answer_display == d.key.answer_display
    assert len({b.image_hash, r.image_hash, d.image_hash}) == 3
    assert b.prims["boxes"] == r.prims["boxes"]  # node positions fixed for the ownership change
    assert sorted(e["label"] for e in b.prims["edges"]) == sorted(e["label"] for e in r.prims["edges"])
    assert all(not v.qa_problems for v in c.variants.values())
    again = build_case(family, 424242)
    assert [v.image_hash for v in again.variants.values()] == [v.image_hash for v in c.variants.values()]

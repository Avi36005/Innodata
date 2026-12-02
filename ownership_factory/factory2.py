"""Benchmark v2 cases: levels 1 (dense) and 2 (document + scan). Same Case interface as v1.

Gates for every case: both solvers agree (qualify2), pair contract (one moved arrow, same tokens,
different answer and proof), orthogonal layout checks, pixel readback of every clean render, and for
level 2 a second pixel readback of the scanned page after undoing only its known rotation.
The rewire reuses every route except the moved arrow: its final drop, arrowhead and label stay in
place (same owned entity) and only the owner-side route is redrawn from the new owner.
"""

from __future__ import annotations

import copy
import math
import random

from .factory import Case, Variant, item_id_for
from .generator2 import generate2, build_task_key2
from .layout_ortho import HEAD_LEN, _segments, build_ortho, ortho_problems
from .render import encode_png, pixel_hash
from .render2 import header_for, photo_effect, photo_effect2, render_ortho, scan_effect, unphoto, unscan
from .schema import Scene, sha256_bytes
from .visual_qa2 import check_rendered2

from .versions import BENCHMARK2_VERSION as BENCHMARK2  # noqa: E402


def _rewire_prims(base_prims, rew_scene, moved, rng):
    """Copy base geometry; reroute only the moved arrow from its new owner."""
    p = copy.deepcopy(base_prims)
    lo = p["layer_of"]
    new_owner, child = moved["to_owner"], moved["owned"]
    if lo[new_owner] >= lo[child]:
        return None, ["rewire_would_point_upward"]
    old = next(e for e in p["edges"] if e["owner"] == moved["from_owner"] and e["owned"] == child)
    p["edges"].remove(old)
    nb = p["boxes"][new_owner]
    used = sorted(e["out_x"] for e in p["edges"] if e["owner"] == new_owner)
    ix = old["in_x"]
    lane = p["spare_lane"][str(lo[child])]
    cands = list(range(nb["x"] + 12, nb["x"] + nb["w"] - 11, 4))
    cands.sort(key=lambda x: abs(x - (nb["x"] + nb["w"] / 2)) + rng.random())
    last = []
    for ox in cands:
        if any(abs(ox - u) < 18 for u in used):
            continue
        if abs(ox - ix) < 24 and abs(ox - ix) >= 3:
            continue
        top_y = nb["y"] + nb["h"]
        if abs(ox - ix) < 3:
            ox = ix  # exactly vertical: never a slanted "almost straight" line (renderer 2.2)
        pts = [(ox, top_y), (ix, old["points"][-1][1])] if ox == ix else \
            [(ox, top_y), (ox, lane), (ix, lane), (ix, old["points"][-1][1])]
        ne = dict(old)
        ne.update(owner=new_owner, owner_name=rew_scene.name(new_owner), points=pts, lane_y=lane, out_x=ox,
                  segments=_segments(pts[:-1] + [(ix, pts[-1][1] - HEAD_LEN)]))
        # the label plate must still sit below the new lane on the final drop
        if ne["plate"] and ne["plate"][1] <= lane + 3:
            continue
        p["edges"].append(ne)
        probs = ortho_problems(p)
        if not probs:
            p["meta"] = dict(p["meta"], transform="rewire")
            return p, []
        last = probs[:3]
        p["edges"].remove(ne)
    return None, ["rewire_route"] + last


def _moved_enough(b1, b2):
    return sum(1 for k in b1 if math.hypot(b1[k]["x"] - b2[k]["x"], b1[k]["y"] - b2[k]["y"]) >= 40) >= 3


def _variant2(scene, prims, family, s, t, partition, variant, level, seed, header, transform, photo="1.0"):
    clean = render_ortho(prims, header)
    probs = check_rendered2(clean, prims, scene)
    img, scan = clean, None
    if level == 3 and not probs:  # level 3: the level-2 page photographed with a phone
        fx = photo_effect2 if photo == "2.0" else photo_effect  # frozen sets use photo 1.0; Explore uses 2.0
        img, scan = fx(clean, f"{scene.group_id}|{variant}")
        probs = [f"photo:{x}" for x in check_rendered2(unphoto(img, scan), prims, scene, label_tol=0.12)]
    elif level >= 2 and not probs:
        img, scan = scan_effect(clean, f"{scene.group_id}|{variant}")
        probs = [f"scan:{x}" for x in check_rendered2(unscan(img, scan), prims, scene, label_tol=0.10)]
    png = encode_png(img)
    key = build_task_key2(scene, family, s, t, item_id_for(scene.group_id, variant, family), partition, variant)
    key.image_hash = sha256_bytes(png)
    key.pixel_hash = pixel_hash(img)
    v = Variant(variant, scene, prims, png, key, transform, probs)
    v.scan = scan
    return v


def build_case2(family: str, seed: int, level: int, partition: str = "explore", max_attempts: int = 90,
                photo: str = "1.0") -> Case:
    rejections, attempts = [], 0
    cl = min(level, 2)  # content level: level 3 reuses level-2 content (legal names, jurisdictions, dense routing)
    for g in generate2(family, seed, cl, max_attempts=max_attempts):
        rejections += g.rejections
        attempts = g.attempt + 1
        rng = random.Random(f"{BENCHMARK2}|layout|L{level}|{family}|{seed}|{g.attempt}")
        base_prims, lg = build_ortho(g.base, cl, rng, g.jurisdiction)
        if base_prims is None:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": "no_valid_layout"})
            continue
        base_prims["meta"]["transform"] = "base"
        rew_prims, rp = _rewire_prims(base_prims, g.rewire, g.moved_edge, rng)
        if rew_prims is None:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": rp[0]})
            continue
        red_scene = Scene(dict(g.base.entities), list(g.base.edges), seed=seed, group_id=g.group_id, variant="redraw",
                          template=g.template)
        red_prims = None
        for _ in range(6):
            cand, _lg = build_ortho(red_scene, cl, rng, g.jurisdiction, tries=20)
            if cand is not None and _moved_enough(base_prims["boxes"], cand["boxes"]):
                red_prims = cand
                break
        if red_prims is None:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": "no_valid_redraw"})
            continue
        red_prims["meta"]["transform"] = "relayout"
        header = header_for(g.base, g.source, seed) if level >= 2 else None
        vs = {
            "base": _variant2(g.base, base_prims, family, g.source, g.target, partition, "base", level, seed, header, "base", photo),
            "rewire": _variant2(g.rewire, rew_prims, family, g.source, g.target, partition, "rewire", level, seed, header,
                                "rewire", photo),
            "redraw": _variant2(red_scene, red_prims, family, g.source, g.target, partition, "redraw", level, seed, header,
                                "relayout", photo),
        }
        bad = {k: v.qa_problems for k, v in vs.items() if v.qa_problems}
        if bad:
            rejections.append({"attempt": g.attempt, "stage": "pixel_readback", "reason": "readback_mismatch",
                               "detail": {k: v[:3] for k, v in bad.items()}})
            continue
        if vs["base"].key.answer_display != vs["redraw"].key.answer_display:
            rejections.append({"attempt": g.attempt, "stage": "pair", "reason": "redraw_changed_answer"})
            continue
        moved = dict(g.moved_edge)
        moved.update(from_owner_name=g.base.name(moved["from_owner"]), to_owner_name=g.base.name(moved["to_owner"]),
                     owned_name=g.base.name(moved["owned"]))
        c = Case(case_id=f"L{level}:{family}:{seed}", family=family, seed=seed, worked=False, variants=vs,
                 moved_edge=moved, labels_only_png=None, labels_only_prims=None, rejections=rejections,
                 attempts_used=attempts, template=g.template)
        c.level = level
        c.traps = g.traps
        return c
    raise RuntimeError(f"no valid L{level} case for {family}:{seed}; {len(rejections)} rejections")

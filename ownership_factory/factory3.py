"""Compliance-pack cases: drawn as level-2 group-structure pages (scan effect), with every v2 check.

Same gates as factory2: both solvers (in generator3), one-arrow pair with a flipped decision,
orthogonal layout checks, pixel readback of each clean render, and a second readback of the
scanned page. The rewire keeps every other route pixel-identical.
"""

from __future__ import annotations

import random

from .factory import Case, Variant, item_id_for
from .factory2 import _moved_enough, _rewire_prims
from .generator3 import build_key3, generate3
from .layout_ortho import build_ortho
from .render import encode_png, pixel_hash
from .render2 import render_ortho, scan_effect, unscan
from .schema import Scene, sha256_bytes
from .visual_qa2 import check_rendered2

PACK_LEVEL = 2


def _header(scene, q, seed):
    rng = random.Random(f"hdr3|{seed}")
    t = q["target"]
    month = rng.choice(["31 March 2026", "30 June 2026", "30 September 2026"])
    return {"title": f"{scene.name(t).split(' ')[0]} — shareholding and group structure as at {month}",
            "subtitle": "Illustrative synthetic chart for KYC and beneficial-ownership review testing. Not to scale."}


def _variant3(scene, prims, family, q, partition, variant, header, transform):
    clean = render_ortho(prims, header)
    probs = check_rendered2(clean, prims, scene)
    img, scan = clean, None
    if not probs:
        img, scan = scan_effect(clean, f"{scene.group_id}|{variant}")
        probs = [f"scan:{x}" for x in check_rendered2(unscan(img, scan), prims, scene, label_tol=0.10)]
    png = encode_png(img)
    key = build_key3(scene, family, q, item_id_for(scene.group_id, variant, family), partition, variant)
    key.image_hash = sha256_bytes(png)
    key.pixel_hash = pixel_hash(img)
    v = Variant(variant, scene, prims, png, key, transform, probs)
    v.scan = scan
    return v


def build_case3(family: str, seed: int, partition: str = "explore", max_attempts: int = 60) -> Case:
    rejections, attempts = [], 0
    for g in generate3(family, seed, max_attempts=max_attempts):
        rejections += g.rejections
        attempts = g.attempt + 1
        rng = random.Random(f"pack|layout|{family}|{seed}|{g.attempt}")
        base_prims, _ = build_ortho(g.base, PACK_LEVEL, rng, g.jurisdiction)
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
            cand, _lg = build_ortho(red_scene, PACK_LEVEL, rng, g.jurisdiction, tries=20)
            if cand is not None and _moved_enough(base_prims["boxes"], cand["boxes"]):
                red_prims = cand
                break
        if red_prims is None:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": "no_valid_redraw"})
            continue
        red_prims["meta"]["transform"] = "relayout"
        hdr = _header(g.base, g.query, seed)
        vs = {"base": _variant3(g.base, base_prims, family, g.query, partition, "base", hdr, "base"),
              "rewire": _variant3(g.rewire, rew_prims, family, g.query, partition, "rewire", hdr, "rewire"),
              "redraw": _variant3(red_scene, red_prims, family, g.query, partition, "redraw", hdr, "relayout")}
        bad = {k: v.qa_problems[:3] for k, v in vs.items() if v.qa_problems}
        if bad:
            rejections.append({"attempt": g.attempt, "stage": "pixel_readback", "reason": "readback_mismatch",
                               "detail": bad})
            continue
        if vs["base"].key.answer_display != vs["redraw"].key.answer_display or \
                vs["base"].key.answer_display == vs["rewire"].key.answer_display:
            rejections.append({"attempt": g.attempt, "stage": "pair", "reason": "pair_contract"})
            continue
        m = dict(g.moved_edge)
        m.update(from_owner_name=g.base.name(m["from_owner"]), to_owner_name=g.base.name(m["to_owner"]),
                 owned_name=g.base.name(m["owned"]))
        c = Case(case_id=f"P:{family}:{seed}", family=family, seed=seed, worked=False, variants=vs, moved_edge=m,
                 labels_only_png=None, labels_only_prims=None, rejections=rejections, attempts_used=attempts,
                 template=g.template)
        c.level = PACK_LEVEL
        c.pack = True
        c.traps = g.traps
        c.query = g.query
        return c
    raise RuntimeError(f"no valid compliance case for {family}:{seed}; {len(rejections)} rejections")

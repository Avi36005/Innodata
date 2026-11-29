"""Hidden-stake cases (abstention probe): may the model say "Cannot determine"?

One scanned level-2 group-structure page, three versions with the SAME question (a single ownership chain):
  base        every stake is readable                          -> the exact percentage
  hidden_on   a stain hides one stake ON the chain             -> "Cannot determine" (and the visible path)
  hidden_off  a stain hides one stake OFF the chain            -> the same percentage as base
A model that always abstains fails hidden_off; a model that always guesses fails hidden_on.

Gates: both solvers (generator2), orthogonal layout checks, pixel readback of the clean base page, and for every
stained page a readback of the scanned image that must recover every other edge exactly and must NOT recover the
hidden label (it has to read as unreadable). Nothing is repaired by hand; a failing slot or seed is rejected.
"""

from __future__ import annotations

import random

from .factory import Case, Variant, item_id_for
from .generator2 import build_task_key2, generate2
from .layout_ortho import build_ortho
from .render import encode_png, pixel_hash
from .render2 import header_for, hide_label, render_ortho, scan_effect, unscan
from .schema import sha256_bytes, sha256_json
from .visual_qa2 import check_rendered2

FAMILY4 = "hidden_stake"
LEVEL4 = 2
ABSTAIN = "Cannot determine"
VARIANTS4 = ("base", "hidden_on", "hidden_off")


def _edge_tag(ed):
    return f"{ed['owner_name']}->{ed['owned_name']}"


def _scan_and_check(img, prims, scene, group_id, variant, hidden_tag=None):
    scanned, scan = scan_effect(img, f"{group_id}|{variant}")
    probs = check_rendered2(unscan(scanned, scan), prims, scene, label_tol=0.10)
    if hidden_tag is None:
        return scanned, scan, probs
    # the hidden label must be unreadable, and nothing else may be wrong
    hidden_ok = any(p.startswith("label_unreadable:") and hidden_tag in p for p in probs)
    others = [p for p in probs if hidden_tag not in p]
    bad = others + ([] if hidden_ok else [f"hidden_label_still_readable:{hidden_tag}"])
    return scanned, scan, bad


def _key(scene, s, t, item_id, partition, variant):
    k = build_task_key2(scene, "single_path", s, t, item_id, partition, variant)
    k.family = FAMILY4
    if variant == "hidden_on":
        k.answer_kind = "abstain"
        k.answer_display = ABSTAIN
        k.answer_exact = ABSTAIN
    k.question_hash = sha256_json(k.question)
    return k


def build_case4(seed: int, partition: str = "explore", max_attempts: int = 60) -> Case:
    rejections, attempts = [], 0
    for g in generate2("single_path", seed, LEVEL4, max_attempts=max_attempts):
        rejections += g.rejections
        attempts = g.attempt + 1
        rng = random.Random(f"hidden|layout|{seed}|{g.attempt}")
        prims, _ = build_ortho(g.base, LEVEL4, rng, g.jurisdiction)
        if prims is None:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": "no_valid_layout"})
            continue
        prims["meta"]["transform"] = "base"
        header = header_for(g.base, g.source, seed)
        clean = render_ortho(prims, header)
        if check_rendered2(clean, prims, g.base):
            rejections.append({"attempt": g.attempt, "stage": "pixel_readback", "reason": "clean_readback"})
            continue
        base_key = build_task_key2(g.base, "single_path", g.source, g.target, "tmp", partition, "base")
        chain = {(a, b) for p in base_key.paths for a, b in zip(p, p[1:])}
        on = [e for e in prims["edges"] if (e["owner_name"], e["owned_name"]) in chain]
        off = [e for e in prims["edges"] if (e["owner_name"], e["owned_name"]) not in chain]
        if not on or not off:
            rejections.append({"attempt": g.attempt, "stage": "hidden", "reason": "no_on_or_off_edge"})
            continue
        gid = g.base.group_id
        b_img, b_scan, b_probs = _scan_and_check(clean, prims, g.base, gid, "base")
        if b_probs:
            rejections.append({"attempt": g.attempt, "stage": "pixel_readback", "reason": "base_scan",
                               "detail": b_probs[:3]})
            continue
        picked = {}
        for variant, pool in (("hidden_on", on), ("hidden_off", off)):
            for ed in rng.sample(pool, len(pool)):
                stained, sp = hide_label(clean, ed["plate"], f"{gid}|{variant}")
                img, scan, probs = _scan_and_check(stained, prims, g.base, gid, variant, _edge_tag(ed))
                if not probs:
                    picked[variant] = (img, scan, sp, ed)
                    break
                rejections.append({"attempt": g.attempt, "stage": "hidden_readback", "reason": variant,
                                   "detail": probs[:2]})
            if variant not in picked:
                break
        if len(picked) < 2:
            continue
        vs = {}
        for variant, (img, scan, smudge, ed) in [("base", (b_img, b_scan, None, None))] + list(picked.items()):
            png = encode_png(img)
            key = _key(g.base, g.source, g.target, item_id_for(gid, variant, FAMILY4), partition, variant)
            key.image_hash = sha256_bytes(png)
            key.pixel_hash = pixel_hash(img)
            v = Variant(variant, g.base, prims, png, key, variant, [])
            v.scan = scan
            v.smudge = smudge
            v.hidden_edge = None if ed is None else {"owner": ed["owner_name"], "owned": ed["owned_name"],
                                                     "label": ed["label"]}
            vs[variant] = v
        if vs["base"].key.answer_display != vs["hidden_off"].key.answer_display:
            rejections.append({"attempt": g.attempt, "stage": "pair", "reason": "off_path_changed_answer"})
            continue
        c = Case(case_id=f"H:{FAMILY4}:{seed}", family=FAMILY4, seed=seed, worked=False, variants=vs,
                 moved_edge={}, labels_only_png=None, labels_only_prims=None, rejections=rejections,
                 attempts_used=attempts, template=g.template)
        c.level = LEVEL4
        c.traps = g.traps
        return c
    raise RuntimeError(f"no valid hidden-stake case for seed {seed}; {len(rejections)} rejections")

"""Assemble a validated case: base, answer-changing rewire, layout redraw and controls.

A case passes only if: both semantic solvers agree on every member, the pair contract holds,
every layout passes geometric checks, and the pixel readback of every PNG reproduces the scene.
Rejections are logged with the attempt number and reason; nothing is hand-repaired.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

from . import examples as ex
from .generator import FAMILY_SHORT, MAX_ATTEMPTS, generate_semantic
from .layout import Box, build_primitives, make_layout
from .prompt import image_prompt, text_prompt
from .render import encode_png, labels_only_prims, pixel_hash, render
from .schema import FAMILIES, Scene, format_stake, sha256_bytes, sha256_json
from .tasks import build_task_key
from .versions import BENCHMARK_VERSION, GENERATOR_VERSION, RENDERER_VERSION
from .visual_qa import check_rendered

REDRAW_TRANSFORMS = ("mirror", "transpose", "reorder")


@dataclass
class Variant:
    variant: str
    scene: Scene
    prims: dict
    png: bytes
    key: object  # TaskKey
    transform: str = ""
    qa_problems: list = field(default_factory=list)

    @property
    def image_hash(self):
        return sha256_bytes(self.png)


@dataclass
class Case:
    case_id: str
    family: str
    seed: int | None
    worked: bool
    variants: dict  # variant -> Variant
    moved_edge: dict | None
    labels_only_png: bytes | None
    labels_only_prims: dict | None
    rejections: list
    attempts_used: int
    template: str | None

    def public_variant(self, v: str) -> dict:
        """What the judge sees before reveal: no answer, no proof."""
        var = self.variants[v]
        edges = [{"owner": e["owner_name"], "owned": e["owned_name"], "label": e["label"]} for e in var.prims["edges"]]
        return {
            "variant": v,
            "question": var.key.question,
            "image_hash": var.image_hash,
            "canvas": var.prims["canvas"],
            "boxes": var.prims["boxes"],
            "edges_text": sorted(edges, key=lambda d: (d["owner"], d["owned"])),
            "transform": var.transform if v == "redraw" else "",
            "names": sorted(var.scene.entities.values()),
        }

    def proof(self, v: str) -> dict:
        var = self.variants[v]
        k = var.key
        seg = {}
        for e in var.prims["edges"]:
            pts = e.get("points") or [e["tail"], e["line_end"]]
            seg[(e["owner_name"], e["owned_name"])] = {"tail": e.get("tail", pts[0]), "tip": e["tip"],
                                                       "head": e["head"], "line_end": e["line_end"],
                                                       "points": pts[:-1] + [e["line_end"]], "label": e["label"],
                                                       "plate": e["plate"]}
        contribs = []
        for c in k.contributions:
            steps = []
            for a, b in zip(c["path"], c["path"][1:]):
                steps.append({"owner": a, "owned": b, "label": seg[(a, b)]["label"], "geom": seg[(a, b)]})
            contribs.append({**c, "steps": steps})
        return {"variant": v, "family": k.family, "answer_kind": k.answer_kind, "answer": k.answer_display,
                "answer_exact": k.answer_exact, "paths": k.paths, "contributions": contribs,
                "item_id": k.item_id, "scene_hash": k.scene_hash}


def item_id_for(group_id: str, variant: str, family: str) -> str:
    return "it-" + sha256_json([BENCHMARK_VERSION, group_id, variant, family])[:12]


def _render_checked(scene: Scene, prims: dict):
    img = render(prims)
    problems = check_rendered(img, prims, scene)
    return img, problems


def _boxes_from(prims):
    return {k: Box(**v) for k, v in prims["boxes"].items()}


def _moved_enough(b1: dict, b2: dict, min_boxes=2, min_px=40) -> bool:
    moved = sum(1 for k in b1 if math.hypot(b1[k]["x"] - b2[k]["x"], b1[k]["y"] - b2[k]["y"]) >= min_px)
    return moved >= min_boxes


def _redraw(scene: Scene, base_prims: dict, rng: random.Random, source: str, forced: str | None = None):
    order = list(REDRAW_TRANSFORMS)
    rng.shuffle(order)
    if forced:
        order = [forced]
    log = []
    for tr in order:
        if tr == "mirror":
            boxes = _boxes_from(base_prims)
            W = base_prims["canvas"][0]
            for b in boxes.values():
                b.x = W - b.x - b.w
            prims, problems = build_primitives(scene, boxes, {"orientation": "mirror"})
        elif tr == "transpose":
            boxes, prims, lg = make_layout(scene, rng, "TB", source)
            problems = ["no_valid_TB_layout"] if boxes is None else []
        else:  # reorder: same orientation, different placement
            prims, problems = None, ["no_reordered_layout"]
            for _ in range(12):
                boxes, cand, lg = make_layout(scene, rng, "LR", source)
                if boxes is not None and _moved_enough(base_prims["boxes"], cand["boxes"]):
                    prims, problems = cand, []
                    break
        if problems:
            log.append({"transform": tr, "problems": problems[:5]})
            continue
        if not _moved_enough(base_prims["boxes"], prims["boxes"]):
            log.append({"transform": tr, "problems": ["positions_unchanged"]})
            continue
        prims["meta"]["transform"] = tr
        return tr, prims, log
    return None, None, log


def _variant(scene, prims, family, source, target, partition, variant, transform=""):
    img, problems = _render_checked(scene, prims)
    png = encode_png(img)
    if family in ("threshold_screen", "largest_owner", "no_path"):  # compliance-pack question on a worked chart
        from .generator3 import build_key3

        key = build_key3(scene, family, {"source": source, "target": target},
                         item_id_for(scene.group_id, variant, family), partition, variant)
    else:
        key = build_task_key(scene, family, source, target, item_id=item_id_for(scene.group_id, variant, family),
                             partition=partition, variant=variant)
    key.image_hash = sha256_bytes(png)
    key.pixel_hash = pixel_hash(img)
    return Variant(variant, scene, prims, png, key, transform, problems)


def build_case(family: str, seed: int, partition: str = "explore", max_attempts: int = MAX_ATTEMPTS) -> Case:
    if family not in FAMILIES:
        raise ValueError(f"unknown family {family}")
    rejections = []
    attempts = 0
    for g in generate_semantic(family, seed, max_attempts=max_attempts):
        rejections += g.rejections
        attempts = g.attempt + 1
        rng = random.Random(f"{GENERATOR_VERSION}|{RENDERER_VERSION}|layout|{family}|{seed}|{g.attempt}")
        boxes, base_prims, lg = make_layout(g.base, rng, "LR", g.source)
        if boxes is None:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": "no_valid_layout",
                               "detail": _summ(lg)})
            continue
        base_prims["meta"]["transform"] = "base"
        rew_prims, rp = build_primitives(g.rewire, _boxes_from(base_prims), {"orientation": "LR", "transform": "rewire"})
        if rp:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": "rewire_layout", "detail": rp[:3]})
            continue
        redraw_scene = Scene(dict(g.base.entities), list(g.base.edges), seed=seed, group_id=g.group_id,
                             variant="redraw", template=g.template)
        tr, red_prims, rl = _redraw(redraw_scene, base_prims, rng, g.source)
        if tr is None:
            rejections.append({"attempt": g.attempt, "stage": "layout", "reason": "no_valid_redraw", "detail": rl})
            continue
        vs = {
            "base": _variant(g.base, base_prims, family, g.source, g.target, partition, "base", "base"),
            "rewire": _variant(g.rewire, rew_prims, family, g.source, g.target, partition, "rewire", "rewire"),
            "redraw": _variant(redraw_scene, red_prims, family, g.source, g.target, partition, "redraw", tr),
        }
        bad = {k: v.qa_problems for k, v in vs.items() if v.qa_problems}
        if bad:
            rejections.append({"attempt": g.attempt, "stage": "pixel_readback", "reason": "readback_mismatch",
                               "detail": bad})
            continue
        if len({v.image_hash for v in vs.values()}) != 3:
            rejections.append({"attempt": g.attempt, "stage": "pair", "reason": "identical_pixels"})
            continue
        if vs["base"].key.answer_display != vs["redraw"].key.answer_display or \
                sorted(map(tuple, vs["base"].key.paths)) != sorted(map(tuple, vs["redraw"].key.paths)):
            rejections.append({"attempt": g.attempt, "stage": "pair", "reason": "redraw_changed_answer"})
            continue
        lo = labels_only_prims(g.base, random.Random(f"labels|{g.group_id}"))
        lo_png = encode_png(render(lo))
        moved = dict(g.moved_edge)
        moved.update(from_owner_name=g.base.name(moved["from_owner"]), to_owner_name=g.base.name(moved["to_owner"]),
                     owned_name=g.base.name(moved["owned"]))
        return Case(case_id=f"{family}:{seed}", family=family, seed=seed, worked=False, variants=vs,
                    moved_edge=moved, labels_only_png=lo_png, labels_only_prims=lo, rejections=rejections,
                    attempts_used=attempts, template=g.template)
    raise RuntimeError(f"no valid case for {family}:{seed} within {max_attempts} attempts; {len(rejections)} rejections")


def _summ(log):
    from collections import Counter

    c = Counter(p.split(":")[0] for problems in log for p in problems)
    return dict(c.most_common(4))


# ---------------------------------------------------------------------------
# Worked examples (development partition; excluded from held-out)
# ---------------------------------------------------------------------------

WORKED_CASES = {
    "worked-A": {"title": "Worked example A · one arrow changes the answer", "family": "single_path"},
    "worked-A-name": {"title": "Worked example A · name the intermediary", "family": "intermediary"},
    "worked-B": {"title": "Worked example B · two paths must be added", "family": "two_path_total"},
    "worked-C": {"title": "Worked example C · a redraw must preserve the answer", "family": "two_path_total"},
    "worked-A-threshold": {"title": "Worked example A · at a 10% example rule, one arrow flips Yes to No",
                           "family": "threshold_screen"},
}
WORKED_CASES_V1 = ("worked-A", "worked-A-name", "worked-B", "worked-C")  # frozen level-0 dataset uses these only


# A and A-name show the same chart; B and C use their own layouts.
WORKED_LAYOUT_KEY = {"worked-A": "worked-A", "worked-A-name": "worked-A", "worked-A-threshold": "worked-A",
                     "worked-B": "worked-B", "worked-C": "worked-C"}


def build_worked(case_id: str) -> Case:
    spec = WORKED_CASES[case_id]
    family = spec["family"]
    S, T = "nova", "target"
    rejections = []
    if case_id in ("worked-A", "worked-A-name", "worked-A-threshold"):
        base, rew = ex.example_a(), ex.example_a_rewire()
        moved = {"bp": 3000, "label": "30%", "from_owner": "elm", "to_owner": "kite", "owned": "target",
                 "from_owner_name": "Elm", "to_owner_name": "Kite", "owned_name": "Target"}
    elif case_id == "worked-B":
        base, rew = ex.example_b_with_lark(), ex.example_b_rewire()
        moved = {"bp": 3000, "label": "30%", "from_owner": "elm", "to_owner": "lark", "owned": "target",
                 "from_owner_name": "Elm", "to_owner_name": "Lark", "owned_name": "Target"}
    else:
        base, rew, moved = ex.example_b(), None, None
    # every worked case gets its own group id so item ids (and image files) never collide
    base.group_id = case_id
    if rew is not None:
        rew.group_id = case_id
    for k in range(60):
        rng = random.Random(f"worked|{WORKED_LAYOUT_KEY[case_id]}|{k}")
        boxes, base_prims, _ = make_layout(base, rng, "LR", S)
        if boxes is None:
            continue
        base_prims["meta"]["transform"] = "base"
        if rew is not None:
            rew_prims, rp = build_primitives(rew, _boxes_from(base_prims), {"orientation": "LR", "transform": "rewire"})
            if rp:
                continue
        if case_id == "worked-C":
            # Example C: swap the physical positions of Elm and Kite; everything else stays.
            bx = _boxes_from(base_prims)
            e, kt = bx["elm"], bx["kite"]
            e.x, e.y, kt.x, kt.y = kt.x, kt.y, e.x, e.y
            red_prims, rp = build_primitives(base, bx, {"orientation": "LR"})
            tr = "swap_elm_kite"
            if rp:
                continue
        else:
            tr, red_prims, _ = _redraw(base, base_prims, rng, S)
            if tr is None:
                continue
        red_prims["meta"]["transform"] = tr
        red_scene = Scene(dict(base.entities), list(base.edges), group_id=base.group_id, variant="redraw",
                          template="worked")
        vs = {"base": _variant(base, base_prims, family, S, T, "dev", "base", "base"),
              "redraw": _variant(red_scene, red_prims, family, S, T, "dev", "redraw", tr)}
        if rew is not None:
            vs["rewire"] = _variant(rew, rew_prims, family, S, T, "dev", "rewire", "rewire")
        if any(v.qa_problems for v in vs.values()):
            rejections.append({"attempt": k, "stage": "pixel_readback",
                               "detail": {kk: v.qa_problems for kk, v in vs.items()}})
            continue
        lo = labels_only_prims(base, random.Random(f"labels|{case_id}"))
        return Case(case_id=case_id, family=family, seed=None, worked=True, variants=vs, moved_edge=moved,
                    labels_only_png=encode_png(render(lo)), labels_only_prims=lo, rejections=rejections,
                    attempts_used=k + 1, template="worked")
    raise RuntimeError(f"could not lay out {case_id}")


def case_summary(case: Case) -> dict:
    """Private record of a case (used by manifests and the validation log)."""
    out = {"case_id": case.case_id, "family": case.family, "seed": case.seed, "worked": case.worked,
           "template": case.template, "attempts_used": case.attempts_used, "rejections": case.rejections,
           "moved_edge": case.moved_edge, "variants": {}}
    for v, var in case.variants.items():
        out["variants"][v] = {"scene": var.scene.to_dict(), "key": var.key.to_dict(), "transform": var.transform,
                              "image_hash": var.image_hash, "pixel_hash": var.key.pixel_hash}
    if case.labels_only_png:
        out["labels_only_hash"] = sha256_bytes(case.labels_only_png)
    return out


def control_texts(case: Case) -> dict:
    out = {}
    for v, var in case.variants.items():
        out[v] = {"image_prompt": image_prompt(var.key.question), "text_prompt": text_prompt(var.key.question, var.scene)}
    return out


__all__ = ["build_case", "build_worked", "Case", "case_summary", "WORKED_CASES", "FAMILY_SHORT", "format_stake"]

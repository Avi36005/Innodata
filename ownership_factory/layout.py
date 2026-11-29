"""Deterministic layered layout, label placement and geometric legibility checks.

The layout produces the renderer-facing primitive record (boxes, connector segments, arrowheads,
label plates). Every coordinate is in output pixels of the model-facing PNG (1x).
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from PIL import ImageFont

from .paths import FONT_LABEL, FONT_LEGEND
from .schema import Scene, format_stake

CANVAS_W, CANVAS_H = 1200, 800
MARGIN = 36
LEGEND_H = 56  # reserved strip at the bottom for the legend
BOX_H = 58
BOX_MIN_W = 150
NAME_PX = 24
LABEL_PX = 22
LEGEND_PX = 19
HEAD_LEN = 18
HEAD_HALF = 9
LINE_W = 3
PLATE_PAD_X, PLATE_PAD_Y = 8, 5
LABEL_T_CANDIDATES = (0.5, 0.42, 0.58, 0.35, 0.65, 0.3, 0.7)

_font_cache: dict = {}


def font(path: str, px: int) -> ImageFont.FreeTypeFont:
    key = (path, px)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, px)
    return _font_cache[key]


def text_size(text: str, path: str, px: int):
    l, t, r, b = font(path, px).getbbox(text, anchor="mm")
    return r - l, b - t


@dataclass
class Box:
    id: str
    name: str
    x: int
    y: int
    w: int
    h: int

    @property
    def cx(self):
        return self.x + self.w / 2

    @property
    def cy(self):
        return self.y + self.h / 2

    def rect(self, pad=0):
        return (self.x - pad, self.y - pad, self.x + self.w + pad, self.y + self.h + pad)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "x": self.x, "y": self.y, "w": self.w, "h": self.h}


# ---------------------------------------------------------------------------
# geometry helpers
# ---------------------------------------------------------------------------

def border_point(box: Box, toward_x: float, toward_y: float):
    """Point where the ray from the box centre toward (x, y) leaves the rectangle."""
    dx, dy = toward_x - box.cx, toward_y - box.cy
    if dx == 0 and dy == 0:
        return box.cx, box.cy
    sx = (box.w / 2) / abs(dx) if dx else math.inf
    sy = (box.h / 2) / abs(dy) if dy else math.inf
    s = min(sx, sy)
    return box.cx + dx * s, box.cy + dy * s


def connector(a: Box, b: Box):
    """Drawing convention: straight centre-to-centre line clipped at both box borders."""
    tail = border_point(a, b.cx, b.cy)
    tip = border_point(b, a.cx, a.cy)
    return tail, tip


def seg_intersect_rect(p, q, rect) -> bool:
    x0, y0, x1, y1 = rect
    # Liang-Barsky clipping
    dx, dy = q[0] - p[0], q[1] - p[1]
    t0, t1 = 0.0, 1.0
    for pk, qk in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if pk == 0:
            if qk < 0:
                return False
        else:
            r = qk / pk
            if pk < 0:
                t0 = max(t0, r)
            else:
                t1 = min(t1, r)
            if t0 > t1:
                return False
    return True


def seg_intersection(p1, p2, p3, p4):
    d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
    if abs(d) < 1e-9:
        return None
    ua = ((p4[0] - p3[0]) * (p1[1] - p3[1]) - (p4[1] - p3[1]) * (p1[0] - p3[0])) / d
    ub = ((p2[0] - p1[0]) * (p1[1] - p3[1]) - (p2[1] - p1[1]) * (p1[0] - p3[0])) / d
    if 0 <= ua <= 1 and 0 <= ub <= 1:
        return (p1[0] + ua * (p2[0] - p1[0]), p1[1] + ua * (p2[1] - p1[1]))
    return None


def point_seg_dist(pt, a, b):
    ax, ay = a
    bx, by = b
    px, py = pt
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0 if L2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L2))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def seg_seg_dist(a, b, c, d):
    if seg_intersection(a, b, c, d):
        return 0.0
    return min(point_seg_dist(a, c, d), point_seg_dist(b, c, d), point_seg_dist(c, a, b), point_seg_dist(d, a, b))


def rect_seg_dist(rect, a, b):
    x0, y0, x1, y1 = rect
    if seg_intersect_rect(a, b, rect):
        return 0.0
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    sides = list(zip(corners, corners[1:] + corners[:1]))
    return min(seg_seg_dist(a, b, s, e) for s, e in sides)


def rects_overlap(r1, r2) -> bool:
    return not (r1[2] <= r2[0] or r2[2] <= r1[0] or r1[3] <= r2[1] or r2[3] <= r1[1])


def angle_between(v1, v2):
    a = math.atan2(v1[1], v1[0]) - math.atan2(v2[1], v2[0])
    a = abs((a + math.pi) % (2 * math.pi) - math.pi)
    return math.degrees(a)


# ---------------------------------------------------------------------------
# layout
# ---------------------------------------------------------------------------

def layers_of(scene: Scene, source: str | None = None) -> dict:
    ids = sorted(scene.entities)
    preds = {i: [] for i in ids}
    succ = {i: [] for i in ids}
    for e in scene.edges:
        preds[e.owned].append(e.owner)
        succ[e.owner].append(e.owned)
    depth: dict = {}

    def d(i):
        if i not in depth:
            depth[i] = 0 if not preds[i] else 1 + max(d(p) for p in preds[i])
        return depth[i]

    for i in ids:
        d(i)
    # pull other sources (outside owners) next to what they own, keeping the queried owner at layer 0
    for i in ids:
        if not preds[i] and i != source and succ[i]:
            depth[i] = max(0, min(depth[s] for s in succ[i]) - 1)
    return depth


def box_width(scene: Scene) -> int:
    from .paths import FONT_NAME

    w = max(text_size(n, FONT_NAME, NAME_PX)[0] for n in scene.entities.values())
    return max(BOX_MIN_W, int(math.ceil(w)) + 44)


def place(scene: Scene, rng: random.Random, orientation: str = "LR", source: str | None = None,
          order_seed_override=None) -> dict:
    """Return {id: Box}. orientation in {"LR", "RL", "TB"}."""
    depth = layers_of(scene, source)
    nlayers = max(depth.values()) + 1
    by_layer = {k: sorted(i for i in depth if depth[i] == k) for k in range(nlayers)}
    for k in by_layer:
        rng.shuffle(by_layer[k])
    bw = box_width(scene)
    area_x0, area_y0 = MARGIN, MARGIN
    area_x1, area_y1 = CANVAS_W - MARGIN, CANVAS_H - MARGIN - LEGEND_H
    boxes = {}
    if orientation in ("LR", "RL"):
        span = area_x1 - area_x0 - bw
        for k, members in by_layer.items():
            colx = area_x0 + (span * k / max(1, nlayers - 1) if nlayers > 1 else span / 2)
            n = len(members)
            slot = (area_y1 - area_y0) / n
            for j, i in enumerate(members):
                jx = rng.randint(-26, 26) if 0 < k < nlayers - 1 else rng.randint(-10, 10)
                jy = rng.randint(-int(slot * 0.18), int(slot * 0.18)) if n > 1 else rng.randint(-60, 60)
                x = colx + jx
                y = area_y0 + slot * (j + 0.5) - BOX_H / 2 + jy
                if orientation == "RL":
                    x = CANVAS_W - x - bw
                boxes[i] = Box(i, scene.name(i), int(round(x)), int(round(y)), bw, BOX_H)
    elif orientation == "TB":
        span = area_y1 - area_y0 - BOX_H
        for k, members in by_layer.items():
            rowy = area_y0 + span * k / max(1, nlayers - 1)
            n = len(members)
            slot = (area_x1 - area_x0) / n
            for j, i in enumerate(members):
                jx = rng.randint(-int(slot * 0.12), int(slot * 0.12)) if n > 1 else rng.randint(-120, 120)
                jy = rng.randint(-14, 14)
                x = area_x0 + slot * (j + 0.5) - bw / 2 + jx
                boxes[i] = Box(i, scene.name(i), int(round(x)), int(round(rowy + jy)), bw, BOX_H)
    else:
        raise ValueError(orientation)
    # clamp into the drawing area
    for b in boxes.values():
        b.x = int(min(max(b.x, area_x0), area_x1 - b.w))
        b.y = int(min(max(b.y, area_y0), area_y1 - b.h))
    return boxes


def build_primitives(scene: Scene, boxes: dict, meta: dict | None = None):
    """Compute connector geometry and label plates. Returns (primitives, problems)."""
    from .paths import FONT_LABEL as FL

    problems = []
    edges = []
    for e in scene.edges:
        a, b = boxes[e.owner], boxes[e.owned]
        tail, tip = connector(a, b)
        L = math.hypot(tip[0] - tail[0], tip[1] - tail[1])
        ux, uy = ((tip[0] - tail[0]) / L, (tip[1] - tail[1]) / L) if L else (0, 0)
        base = (tip[0] - ux * HEAD_LEN, tip[1] - uy * HEAD_LEN)
        head = [tip, (base[0] - uy * HEAD_HALF, base[1] + ux * HEAD_HALF),
                (base[0] + uy * HEAD_HALF, base[1] - ux * HEAD_HALF)]
        edges.append({"owner": e.owner, "owned": e.owned, "owner_name": scene.name(e.owner),
                      "owned_name": scene.name(e.owned), "bp": e.bp, "label": format_stake(e.bp),
                      "tail": tail, "tip": tip, "line_end": base, "head": head, "length": L, "u": (ux, uy)})
    # labels
    placed = []
    for ed in edges:
        tw, th = text_size(ed["label"], FL, LABEL_PX)
        pw, ph = tw + 2 * PLATE_PAD_X, th + 2 * PLATE_PAD_Y
        ok = False
        for t in LABEL_T_CANDIDATES:
            cx = round(ed["tail"][0] + (ed["tip"][0] - ed["tail"][0]) * t)
            cy = round(ed["tail"][1] + (ed["tip"][1] - ed["tail"][1]) * t)
            rect = (cx - math.ceil(pw / 2), cy - math.ceil(ph / 2), cx + math.ceil(pw / 2), cy + math.ceil(ph / 2))
            if _plate_ok(rect, ed, edges, boxes, placed):
                ed["plate"], ed["label_center"], ed["label_t"] = rect, (cx, cy), t
                placed.append(rect)
                ok = True
                break
        if not ok:
            problems.append(f"no_label_position:{ed['owner_name']}->{ed['owned_name']}")
            ed["plate"], ed["label_center"], ed["label_t"] = None, None, None
    prims = {"canvas": [CANVAS_W, CANVAS_H], "boxes": {k: v.to_dict() for k, v in sorted(boxes.items())},
             "edges": edges, "legend": legend_spec(), "meta": meta or {}}
    problems += geometry_problems(prims)
    return prims, problems


def _plate_ok(rect, ed, edges, boxes, placed) -> bool:
    x0, y0, x1, y1 = rect
    if x0 < 4 or y0 < 4 or x1 > CANVAS_W - 4 or y1 > CANVAS_H - LEGEND_H - 4:
        return False
    for b in boxes.values():
        if rects_overlap(rect, b.rect(8)):
            return False
    for r in placed:
        if rects_overlap(rect, (r[0] - 16, r[1] - 16, r[2] + 16, r[3] + 16)):
            return False
    for other in edges:
        if other is ed:
            continue
        if rect_seg_dist(rect, other["tail"], other["tip"]) < 16:
            return False
    for other in edges:  # keep every arrowhead (including its own) clear of the plate
        cx = min(max(other["tip"][0], x0), x1)
        cy = min(max(other["tip"][1], y0), y1)
        if math.hypot(other["tip"][0] - cx, other["tip"][1] - cy) < 28:
            return False
    return True


def legend_spec():
    return {"text": "Arrow points from owner to company owned · label = owner's direct stake",
            "x": MARGIN, "y": CANVAS_H - MARGIN // 2 - LEGEND_H // 2, "px": LEGEND_PX,
            "rect": (0, CANVAS_H - LEGEND_H - 8, CANVAS_W, CANVAS_H)}


def geometry_problems(prims) -> list:
    """Checks the drawn primitives (not the graph) for legibility hazards."""
    out = []
    boxes = {k: Box(**v) for k, v in prims["boxes"].items()}
    edges = prims["edges"]
    W, H = prims["canvas"]
    bl = list(boxes.values())
    for b in bl:
        if b.x < 8 or b.y < 8 or b.x + b.w > W - 8 or b.y + b.h > H - LEGEND_H - 8:
            out.append(f"box_out_of_bounds:{b.name}")
    for i in range(len(bl)):
        for j in range(i + 1, len(bl)):
            if rects_overlap(bl[i].rect(12), bl[j].rect(12)):
                out.append(f"boxes_too_close:{bl[i].name}/{bl[j].name}")
    for ed in edges:
        if ed["length"] < 130:
            out.append(f"connector_too_short:{ed['owner_name']}->{ed['owned_name']}")
        for b in bl:
            if b.id in (ed["owner"], ed["owned"]):
                continue
            if seg_intersect_rect(ed["tail"], ed["tip"], b.rect(14)):
                out.append(f"connector_crosses_box:{ed['owner_name']}->{ed['owned_name']} via {b.name}")
    for i in range(len(edges)):
        for j in range(i + 1, len(edges)):
            e1, e2 = edges[i], edges[j]
            shared = {e1["owner"], e1["owned"]} & {e2["owner"], e2["owned"]}
            v1 = (e1["tip"][0] - e1["tail"][0], e1["tip"][1] - e1["tail"][1])
            v2 = (e2["tip"][0] - e2["tail"][0], e2["tip"][1] - e2["tail"][1])
            name = f"{e1['owner_name']}->{e1['owned_name']} & {e2['owner_name']}->{e2['owned_name']}"
            if shared:
                # endpoints on the same box must be clearly separate
                for p, q in ((e1["tip"], e2["tip"]), (e1["tail"], e2["tail"]), (e1["tip"], e2["tail"]),
                             (e1["tail"], e2["tip"])):
                    if math.hypot(p[0] - q[0], p[1] - q[1]) < 26 and _same_box(p, q, boxes):
                        out.append(f"endpoints_too_close:{name}")
                ang = angle_between(v1, v2)
                if ang < 14 or ang > 166:
                    out.append(f"connectors_nearly_parallel:{name}")
            else:
                x = seg_intersection(e1["tail"], e1["tip"], e2["tail"], e2["tip"])
                if x:
                    ang = angle_between(v1, v2)
                    if min(ang, 180 - ang) < 25:
                        out.append(f"shallow_crossing:{name}")
                    for e in (e1, e2):
                        if math.hypot(x[0] - e["tip"][0], x[1] - e["tip"][1]) < 45:
                            out.append(f"crossing_near_arrowhead:{name}")
                    for e in edges:
                        if e.get("plate") and _pt_in_rect(x, _inflate(e["plate"], 18)):
                            out.append(f"crossing_under_label:{name}")
                elif seg_seg_dist(e1["tail"], e1["tip"], e2["tail"], e2["tip"]) < 16:
                    out.append(f"connectors_too_close:{name}")
    return sorted(set(out))


def _inflate(r, p):
    return (r[0] - p, r[1] - p, r[2] + p, r[3] + p)


def _pt_in_rect(p, r):
    return r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]


def _same_box(p, q, boxes):
    for b in boxes.values():
        r = b.rect(1)
        if _pt_in_rect(p, r) and _pt_in_rect(q, r):
            return True
    return False


def make_layout(scene: Scene, rng: random.Random, orientation: str, source: str | None, tries: int = 30):
    """Try seeded placements until one passes geometric checks. Returns (boxes, prims, problems_log)."""
    log = []
    for k in range(tries):
        boxes = place(scene, rng, orientation, source)
        prims, problems = build_primitives(scene, boxes, {"orientation": orientation, "layout_try": k})
        if not problems:
            return boxes, prims, log
        log.append(problems)
    return None, None, log


def layout_with_boxes(scene: Scene, boxes: dict, meta: dict):
    """Reuse fixed positions (for an ownership rewire). Returns (prims, problems)."""
    fixed = {k: Box(**{**v.to_dict()}) for k, v in boxes.items()}
    return build_primitives(scene, fixed, meta)


__all__ = ["CANVAS_W", "CANVAS_H", "make_layout", "layout_with_boxes", "build_primitives", "place", "Box",
           "FONT_LABEL", "FONT_LEGEND"]

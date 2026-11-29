"""Orthogonal group-structure layout (benchmark v2).

Top-to-bottom layers (owners above what they own). Every arrow has its own route:
owner bottom port -> down -> its own horizontal lane -> down into the owned entity's top port, with
the arrowhead at the top border. Lanes are unique within a channel, so two arrows never share a
line segment; they may only cross at right angles. The stake label sits on the final vertical drop,
in one of two label rows just above the owned entity. All coordinates are integers.
"""

from __future__ import annotations

import math
import random

from .layout import Box, font, rects_overlap, seg_intersect_rect, text_size
from .paths import FONT_LABEL, FONT_LEGEND, FONT_NAME
from .schema import Scene, format_stake

HEAD_LEN, HEAD_HALF = 16, 8
LANE_GAP = 12
LABEL_PX = 20
NAME_PX = 20
JUR_PX = 14
PLATE_PAD_X, PLATE_PAD_Y = 6, 4
ROW_H = 32  # label row pitch
STYLE = {
    1: {"canvas": (1600, 1100), "top": 36, "bottom": 64, "box_h": 52, "two_line": False},
    2: {"canvas": (1600, 1280), "top": 120, "bottom": 80, "box_h": 62, "two_line": True},
}


def _layers(scene: Scene) -> dict:
    ids = sorted(scene.entities)
    preds = {i: [] for i in ids}
    succ = {i: [] for i in ids}
    for e in scene.edges:
        preds[e.owned].append(e.owner)
        succ[e.owner].append(e.owned)
    depth = {}

    def d(i):
        if i not in depth:
            depth[i] = 0 if not preds[i] else 1 + max(d(p) for p in preds[i])
        return depth[i]

    for i in ids:
        d(i)
    for i in ids:  # pull roots next to what they own
        if not preds[i] and succ[i]:
            depth[i] = max(0, min(depth[s] for s in succ[i]) - 1)
    return depth


def _order(scene, depth, rng):
    nl = max(depth.values()) + 1
    layers = [sorted(i for i in depth if depth[i] == k) for k in range(nl)]
    for L in layers:
        rng.shuffle(L)
    preds = {i: [e.owner for e in scene.edges if e.owned == i] for i in scene.entities}
    # two barycenter sweeps for fewer crossings, then a seeded perturbation for variety
    for _ in range(2):
        for k in range(1, nl):
            pos = {n: j for L in layers[:k] for j, n in enumerate(L)}
            layers[k].sort(key=lambda n: (sum(pos.get(p, 0) for p in preds[n]) / max(1, len(preds[n]))) + rng.random() * 0.9)
    return layers


def box_size(scene: Scene, level: int, jur: dict, indeg: dict) -> dict:
    st = STYLE[level]
    out = {}
    for i, n in scene.entities.items():
        w = text_size(n, FONT_NAME, NAME_PX if not st["two_line"] else NAME_PX - 2)[0]
        if st["two_line"]:
            w = max(w, text_size(f"({jur.get(i, '')})", FONT_LEGEND, JUR_PX)[0])
        w = max(int(math.ceil(w)) + (24 if st["two_line"] else 36), 120, 78 * indeg.get(i, 0) + 24)
        out[i] = (w + (w % 2), st["box_h"])
    return out


def build_ortho(scene: Scene, level: int, rng: random.Random, jur: dict | None = None, tries: int = 40):
    """Returns (prims, log). prims is None if no valid layout was found."""
    jur = jur or {}
    st = STYLE[level]
    W, H = st["canvas"]
    depth = _layers(scene)
    indeg = {i: sum(1 for e in scene.edges if e.owned == i) for i in scene.entities}
    outdeg = {i: sum(1 for e in scene.edges if e.owner == i) for i in scene.entities}
    sizes = box_size(scene, level, jur, indeg)
    log = []
    for t in range(tries):
        layers = _order(scene, depth, rng)
        prims, probs = _try_layout(scene, level, layers, sizes, indeg, outdeg, rng, jur)
        if prims is not None and not probs:
            prims["meta"]["layout_try"] = t
            return prims, log
        log.append(probs[:4])
    return None, log


def _try_layout(scene, level, layers, sizes, indeg, outdeg, rng, jur):
    st = STYLE[level]
    W, H = st["canvas"]
    bh = st["box_h"]
    nl = len(layers)
    layer_of = {n: k for k, L in enumerate(layers) for n in L}
    # edges entering each layer -> lane count per channel
    entering = {k: [e for e in scene.edges if layer_of[e.owned] == k] for k in range(nl)}
    # one spare lane per channel is reserved so the ownership rewire can reuse every other route unchanged
    rows = {k: 2 if any(sum(1 for e in entering[k] if e.owned == n) > 1 for n in layers[k]) else 1 for k in range(nl)}
    chan_h = {k: 16 + LANE_GAP * (len(entering[k]) + 1) + rows[k] * ROW_H + HEAD_LEN + 8 for k in range(1, nl)}
    total_h = nl * bh + sum(chan_h.values())
    avail = H - st["top"] - st["bottom"]
    if total_h > avail:
        return None, [f"too_tall:{total_h}>{avail}"]
    extra = (avail - total_h) // max(1, nl)
    y = st["top"] + extra // 2
    ytop = {}
    for k in range(nl):
        if k:
            y += chan_h[k] + extra
        ytop[k] = y
        y += bh
    boxes = {}
    for k, L in enumerate(layers):
        widths = [sizes[n][0] for n in L]
        free = W - 80 - sum(widths)
        if free < 30 * (len(L) + 1):
            return None, ["too_wide"]
        gap = free / (len(L) + 1)
        x = 40 + gap
        for n, w in zip(L, widths):
            jx = rng.randint(-int(gap * 0.25), int(gap * 0.25))
            bx = int(round(x + jx))
            bx = max(40, min(W - 40 - w, bx))
            boxes[n] = Box(n, scene.name(n), bx, ytop[k], w, bh)
            x += w + gap
    # resolve accidental overlaps in a layer
    for L in layers:
        for a, b in zip(L, L[1:]):
            if boxes[b].x < boxes[a].x + boxes[a].w + 24:
                return None, ["boxes_overlap"]
    # ports
    out_ports, in_ports = {}, {}
    for n in scene.entities:
        b = boxes[n]
        outs = sorted([e for e in scene.edges if e.owner == n], key=lambda e: boxes[e.owned].x)
        for j, e in enumerate(outs):
            out_ports[(e.owner, e.owned)] = b.x + int(round(b.w * (j + 1) / (len(outs) + 1)))
        ins = sorted([e for e in scene.edges if e.owned == n], key=lambda e: boxes[e.owner].x)
        for j, e in enumerate(ins):
            in_ports[(e.owner, e.owned)] = b.x + int(round(b.w * (j + 1) / (len(ins) + 1)))
    # lanes
    edges = []
    spare = {}
    def route(e, lane_y):
        ox, ix = out_ports[(e.owner, e.owned)], in_ports[(e.owner, e.owned)]
        ob, cb = boxes[e.owner], boxes[e.owned]
        if 0 < abs(ox - ix) < 24 and ob.x + 8 <= ix <= ob.x + ob.w - 8:
            ox = ix  # near-aligned ports: one straight drop instead of an invisible jog
        if abs(ox - ix) < 3:
            pts = [(ox, ob.y + ob.h), (ox, cb.y)]
        else:
            pts = [(ox, ob.y + ob.h), (ox, lane_y), (ix, lane_y), (ix, cb.y)]
        return {"owner": e.owner, "owned": e.owned, "owner_name": scene.name(e.owner),
                "owned_name": scene.name(e.owned), "bp": e.bp, "label": format_stake(e.bp),
                "points": pts, "lane_y": lane_y, "in_x": ix, "out_x": ox,
                "segments": _segments(pts[:-1] + [(ix, cb.y - HEAD_LEN)])}

    def sib_cross(cands, placed):
        n = 0
        allr = placed + cands
        for i in range(len(cands)):
            for o in allr:
                if o is cands[i]:
                    continue
                if (cands[i]["owner"] == o["owner"] or cands[i]["owned"] == o["owned"]) and _routes_cross(cands[i], o):
                    n += 1
        return n

    for k in range(1, nl):
        ent = list(entering[k])
        lane0 = ytop[k] - chan_h[k] + 16
        spare[k] = lane0 + len(ent) * LANE_GAP
        best, best_n = None, None
        for _ in range(60):  # search lane orders: no two routes from one owner (or into one entity) may cross
            rng.shuffle(ent)
            cands = [route(e, lane0 + j * LANE_GAP) for j, e in enumerate(ent)]
            n = sib_cross(cands, edges)
            if best_n is None or n < best_n:
                best, best_n = cands, n
            if n == 0:
                break
        edges.extend(best)
    for ed in edges:
        x, yb = ed["points"][-1]
        ed["tip"] = (x, yb)
        ed["head"] = [(x, yb), (x - HEAD_HALF, yb - HEAD_LEN), (x + HEAD_HALF, yb - HEAD_LEN)]
        ed["line_end"] = (x, yb - HEAD_LEN)
        ed["segments"] = _segments(ed["points"][:-1] + [ed["line_end"]])
    # labels: on the final drop, row 0 (nearest the box) or row 1
    plates = []
    for ed in sorted(edges, key=lambda e: e["in_x"]):
        x, yb = ed["tip"]
        tw, th = text_size(ed["label"], FONT_LABEL, LABEL_PX)
        pw, ph = int(tw) + 2 * PLATE_PAD_X, int(th) + 2 * PLATE_PAD_Y
        placed = False
        for row in ([0] if rows[layer_of[ed["owned"]]] == 1 else rng.sample([0, 1], 2)):
            cy = yb - HEAD_LEN - 8 - ph // 2 - row * ROW_H
            if cy - ph // 2 <= ed["lane_y"] + 4 and len(ed["points"]) == 4:
                continue
            rect = (x - pw // 2 - 1, cy - ph // 2, x + pw - pw // 2 + 1, cy + ph - ph // 2)
            if any(rects_overlap(rect, (p[0] - 6, p[1] - 6, p[2] + 6, p[3] + 6)) for p in plates):
                continue
            if any(_rect_hits_segments(rect, o["segments"], 5) for o in edges if o is not ed):
                continue
            ed["plate"], ed["label_center"] = rect, (x, cy)
            plates.append(rect)
            placed = True
            break
        if not placed:
            return None, [f"no_label_slot:{ed['owner_name']}->{ed['owned_name']}"]
    prims = {"canvas": [W, H], "level": level, "boxes": {k: v.to_dict() for k, v in sorted(boxes.items())},
             "jurisdiction": {k: jur.get(k, "") for k in sorted(boxes)} if st["two_line"] else {},
             "edges": edges, "meta": {"orientation": "TB-ortho"}, "spare_lane": {str(k): v for k, v in spare.items()},
             "layer_of": layer_of}
    return prims, ortho_problems(prims)


def _routes_cross(e1, e2) -> bool:
    for (a, b) in e1["segments"]:
        for (c, d) in e2["segments"]:
            if (a[0] == b[0]) != (c[0] == d[0]):  # one vertical, one horizontal
                v, h = ((a, b), (c, d)) if a[0] == b[0] else ((c, d), (a, b))
                x, y = v[0][0], h[0][1]
                if min(h[0][0], h[1][0]) < x < max(h[0][0], h[1][0]) and min(v[0][1], v[1][1]) < y < max(v[0][1], v[1][1]):
                    return True
    return False


def _segments(pts):
    return [(pts[i], pts[i + 1]) for i in range(len(pts) - 1) if pts[i] != pts[i + 1]]


def _rect_hits_segments(rect, segs, pad):
    x0, y0, x1, y1 = rect[0] - pad, rect[1] - pad, rect[2] + pad, rect[3] + pad
    for (ax, ay), (bx, by) in segs:
        if ax == bx:
            if x0 <= ax <= x1 and min(ay, by) <= y1 and max(ay, by) >= y0:
                return True
        else:
            if y0 <= ay <= y1 and min(ax, bx) <= x1 and max(ax, bx) >= x0:
                return True
    return False


def ortho_problems(prims) -> list:
    out = []
    boxes = {k: Box(**v) for k, v in prims["boxes"].items()}
    W, H = prims["canvas"]
    edges = prims["edges"]
    for ed in edges:
        for (a, b) in ed["segments"]:
            if a[0] != b[0] and a[1] != b[1]:
                out.append(f"non_orthogonal_segment:{ed['owner_name']}->{ed['owned_name']}")
            for n, bx in boxes.items():
                if n in (ed["owner"], ed["owned"]):
                    continue
                if seg_intersect_rect(a, b, bx.rect(6)):  # exact test for any segment direction
                    out.append(f"route_crosses_box:{ed['owner_name']}->{ed['owned_name']} via {bx.name}")
        # own boxes: only the first/last segment may touch them
        mids = ed["segments"][1:-1] if len(ed["segments"]) > 2 else []
        for seg in mids:
            for n in (ed["owner"], ed["owned"]):
                if _rect_hits_segments(boxes[n].rect(4), [seg], 0):
                    out.append(f"route_wraps_own_box:{ed['owner_name']}->{ed['owned_name']}")
    # parallel overlaps and corner clearance
    for i in range(len(edges)):
        for j in range(i + 1, len(edges)):
            e1, e2 = edges[i], edges[j]
            for (a, b) in e1["segments"]:
                for (c, d) in e2["segments"]:
                    if a[0] == b[0] and c[0] == d[0]:  # both vertical
                        if abs(a[0] - c[0]) < 12 and min(max(a[1], b[1]), max(c[1], d[1])) > max(min(a[1], b[1]), min(c[1], d[1])):
                            out.append(f"vertical_overlap:{e1['owner_name']}->{e1['owned_name']}|{e2['owner_name']}->{e2['owned_name']}")
                    elif a[1] == b[1] and c[1] == d[1]:  # both horizontal
                        if abs(a[1] - c[1]) < 10 and min(max(a[0], b[0]), max(c[0], d[0])) > max(min(a[0], b[0]), min(c[0], d[0])):
                            out.append(f"horizontal_overlap:{e1['owner_name']}->{e1['owned_name']}|{e2['owner_name']}->{e2['owned_name']}")
            if (e1["owner"] == e2["owner"] or e1["owned"] == e2["owned"]) and _routes_cross(e1, e2):
                out.append(f"sibling_routes_cross:{e1['owner_name']}->{e1['owned_name']}|{e2['owner_name']}->{e2['owned_name']}")
            for p in e1["points"][1:-1]:
                if _rect_hits_segments((p[0], p[1], p[0], p[1]), e2["segments"], 9):
                    out.append(f"corner_touches_route:{e1['owner_name']}->{e1['owned_name']}")
            for p in e2["points"][1:-1]:
                if _rect_hits_segments((p[0], p[1], p[0], p[1]), e1["segments"], 9):
                    out.append(f"corner_touches_route:{e2['owner_name']}->{e2['owned_name']}")
    for ed in edges:
        if len(ed["points"]) == 4 and abs(ed["points"][1][0] - ed["points"][2][0]) < 24:
            out.append(f"tiny_jog:{ed['owner_name']}->{ed['owned_name']}")
    for ed in edges:
        if ed.get("plate"):
            for n, bx in boxes.items():
                if rects_overlap(ed["plate"], bx.rect(3)):
                    out.append(f"label_on_box:{ed['label']}")
    names = list(boxes.values())
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if rects_overlap(names[i].rect(10), names[j].rect(10)):
                out.append(f"boxes_too_close:{names[i].name}/{names[j].name}")
    for b in names:
        if b.x < 10 or b.x + b.w > W - 10 or b.y < 10 or b.y + b.h > H - 10:
            out.append(f"box_out_of_bounds:{b.name}")
    return sorted(set(out))


__all__ = ["build_ortho", "ortho_problems", "STYLE", "HEAD_LEN", "HEAD_HALF", "LABEL_PX", "NAME_PX", "JUR_PX", "font"]

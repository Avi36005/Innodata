"""Pixel readback: recover (owner, owned, stake label) triples from the final PNG.

Inputs are only what a viewer can see: the PNG pixels, the rectangles of the visible boxes, and
the visible vocabulary (company names and stake tokens). The checker never reads the scene's edge
list; it tests every pair of boxes for an inked connector, decides arrow direction from the
arrowhead's ink profile, reads the label by template matching along the connector, and then
compares the recovered triples with the scene. It also verifies each box's printed name and flags
unexplained ink.

What it cannot catch (documented in docs/VISUAL_QA.md): a human misreading a legible glyph,
semantic confusion that is geometrically clean (e.g. a crossing a person follows the wrong way),
damage introduced after export (provider resizing/compression), or curved connectors (not used).
"""

from __future__ import annotations

import math

import numpy as np
from PIL import Image

from .layout import LABEL_PX, LEGEND_H, NAME_PX, Box, connector, point_seg_dist, text_size
from .paths import FONT_LABEL

DARK = 0.55  # luminance threshold (0 = black, 1 = white)
_template_cache: dict = {}


def _lum(img: Image.Image) -> np.ndarray:
    return np.asarray(img.convert("L"), dtype=np.float32) / 255.0


def _dilated_dark(lum: np.ndarray) -> np.ndarray:
    d = lum < DARK
    p = np.pad(d, 1)
    out = np.zeros_like(d)
    for dy in (0, 1, 2):
        for dx in (0, 1, 2):
            out |= p[dy:dy + d.shape[0], dx:dx + d.shape[1]]
    return out


def _label_template(token: str):
    """Rendered text-only patch, centred on an integer pixel, as luminance. Returns (patch, hx, hy)."""
    if token in _template_cache:
        return _template_cache[token]
    from .render import render

    tw, th = text_size(token, FONT_LABEL, LABEL_PX)
    hx, hy = int(math.ceil(tw / 2)) + 3, int(math.ceil(th / 2)) + 3
    m = 8
    W, H = 2 * (hx + m) + 1, 2 * (hy + m) + 1
    prims = {"canvas": [W, H], "boxes": {}, "edges": [], "free_labels": [{"label": token, "center": (hx + m, hy + m)}]}
    lum = _lum(render(prims))
    patch = lum[m:m + 2 * hy + 1, m:m + 2 * hx + 1]
    _template_cache[token] = (patch, hx, hy)
    return _template_cache[token]


def _name_score(lum: np.ndarray, box: Box, name: str) -> float:
    from .render import render

    m = 10
    prims = {"canvas": [box.w + 2 * m, box.h + 2 * m],
             "boxes": {"b": {"id": "b", "name": name, "x": m, "y": m, "w": box.w, "h": box.h}}, "edges": []}
    t = _lum(render(prims))[m + 6:m + box.h - 6, m + 6:m + box.w - 6]
    crop = lum[box.y + 6:box.y + box.h - 6, box.x + 6:box.x + box.w - 6]
    if crop.shape != t.shape:
        return 1.0
    return float(np.mean(np.abs(crop - t)))


def _sample_line(mask: np.ndarray, p, q, step=1.0, trim=3.0):
    L = math.hypot(q[0] - p[0], q[1] - p[1])
    if L < 2 * trim + 2:
        return np.zeros(0, dtype=bool), L
    n = int((L - 2 * trim) / step)
    ts = (trim + np.arange(n) * step) / L
    xs = np.clip(np.round(p[0] + (q[0] - p[0]) * ts).astype(int), 0, mask.shape[1] - 1)
    ys = np.clip(np.round(p[1] + (q[1] - p[1]) * ts).astype(int), 0, mask.shape[0] - 1)
    return mask[ys, xs], L


def _longest_false_run(a: np.ndarray) -> int:
    best = cur = 0
    for v in a:
        cur = 0 if v else cur + 1
        best = max(best, cur)
    return best


def _head_profile(dark: np.ndarray, end, other, rects=()) -> float:
    """Fraction of off-axis samples that are inked within 4..15 px of `end` (arrowhead => high).

    Samples falling on a box (inflated by 3 px) are ignored so a box border is not mistaken for a head.
    """
    L = math.hypot(other[0] - end[0], other[1] - end[1])
    ux, uy = (other[0] - end[0]) / L, (other[1] - end[1]) / L
    px, py = -uy, ux
    hits = tot = 0
    for s in range(4, 16):
        for off in (-6, -5, -4, 4, 5, 6):
            x = int(round(end[0] + ux * s + px * off))
            y = int(round(end[1] + uy * s + py * off))
            if any(r[0] <= x <= r[2] and r[1] <= y <= r[3] for r in rects):
                continue
            if 0 <= y < dark.shape[0] and 0 <= x < dark.shape[1]:
                tot += 1
                hits += bool(dark[y, x])
    return hits / tot if tot else 0.0


def _read_label(lum: np.ndarray, tail, tip, tokens):
    """Search integer centres along the connector for the best-matching stake token."""
    L = math.hypot(tip[0] - tail[0], tip[1] - tail[1])
    pts = []
    seen = set()
    for k in range(int(L * 0.1), int(L * 0.9)):
        t = k / L
        c = (int(round(tail[0] + (tip[0] - tail[0]) * t)), int(round(tail[1] + (tip[1] - tail[1]) * t)))
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                cc = (c[0] + dx, c[1] + dy)
                if cc not in seen:
                    seen.add(cc)
                    pts.append(cc)
    pts = np.array(pts)
    best = (9.0, None, None)
    H, W = lum.shape
    for tok in tokens:
        patch, hx, hy = _template_cache.get(tok) or _label_template(tok)
        ok = (pts[:, 0] - hx >= 0) & (pts[:, 0] + hx < W) & (pts[:, 1] - hy >= 0) & (pts[:, 1] + hy < H)
        P = pts[ok]
        if len(P) == 0:
            continue
        oy = np.arange(-hy, hy + 1)
        ox = np.arange(-hx, hx + 1)
        crops = lum[P[:, 1][:, None, None] + oy[None, :, None], P[:, 0][:, None, None] + ox[None, None, :]]
        diff = np.abs(crops - patch[None]).mean(axis=(1, 2))
        i = int(np.argmin(diff))
        if diff[i] < best[0]:
            best = (float(diff[i]), tok, (int(P[i, 0]), int(P[i, 1])))
    return best


def readback(img: Image.Image, boxes: dict, tokens: list) -> dict:
    """Recover visible relationships. `boxes` = {id: box-dict}; `tokens` = visible stake labels."""
    lum = _lum(img)
    dark = _dilated_dark(lum)
    raw_dark = lum < DARK
    bx = {k: Box(**v) for k, v in boxes.items()}
    names = [b.name for b in bx.values()]
    issues = []
    # 1. names inside boxes
    for b in bx.values():
        scores = {n: _name_score(lum, b, n) for n in names}
        best = min(scores, key=scores.get)
        if best != b.name or scores[b.name] > 0.03:
            issues.append(f"box_name_unreadable:{b.name}")
    # 2. connectors between every pair of boxes
    max_plate = max(math.hypot(*text_size(t, FONT_LABEL, LABEL_PX)) for t in tokens) + 30 if tokens else 0
    found = []
    ids = sorted(bx)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            A, B = bx[ids[i]], bx[ids[j]]
            pa, pb = connector(A, B)
            samples, L = _sample_line(dark, pa, pb)
            if len(samples) == 0:
                continue
            cov = samples.mean()
            if cov < 0.6 or _longest_false_run(samples) > max_plate:
                continue
            rects = [b.rect(3) for b in bx.values()]
            ha, hb = _head_profile(raw_dark, pa, pb, rects), _head_profile(raw_dark, pb, pa, rects)
            if hb >= 0.3 and ha <= 0.15:
                owner, owned, tail, tip = A, B, pa, pb
            elif ha >= 0.3 and hb <= 0.15:
                owner, owned, tail, tip = B, A, pb, pa
            else:
                issues.append(f"arrow_direction_unclear:{A.name}-{B.name}(ha={ha:.2f},hb={hb:.2f})")
                continue
            score, tok, center = _read_label(lum, tail, tip, tokens)
            if tok is None or score > 0.045:
                issues.append(f"label_unreadable:{owner.name}->{owned.name}(score={score:.3f})")
                tok = None
            found.append({"owner": owner.name, "owned": owned.name, "label": tok, "label_center": center,
                          "tail": tail, "tip": tip, "label_score": round(score, 4)})
    # 3. label association: no other connector passes close to a found label
    for f in found:
        if not f["label_center"]:
            continue
        for g in found:
            if g is f:
                continue
            if point_seg_dist(f["label_center"], g["tail"], g["tip"]) < 22:
                issues.append(f"label_ambiguous:{f['label']} near {g['owner']}->{g['owned']}")
    # 4. unexplained ink
    H, W = lum.shape
    expected = np.zeros_like(raw_dark)
    for b in bx.values():
        expected[max(0, b.y - 3):b.y + b.h + 3, max(0, b.x - 3):b.x + b.w + 3] = True
    expected[H - LEGEND_H - 8:, :] = True
    yy, xx = np.mgrid[0:H, 0:W]
    for f in found:
        (x0, y0), (x1, y1) = f["tail"], f["tip"]
        dx, dy = x1 - x0, y1 - y0
        L2 = dx * dx + dy * dy
        t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / L2, 0, 1)
        d2 = (xx - (x0 + t * dx)) ** 2 + (yy - (y0 + t * dy)) ** 2
        expected |= d2 <= 12 ** 2
        if f["label_center"]:
            cx, cy = f["label_center"]
            expected[max(0, cy - 20):cy + 21, max(0, cx - 50):cx + 51] = True
    stray = int((raw_dark & ~expected).sum())
    if stray > 25:
        issues.append(f"unexplained_ink:{stray}px")
    return {"edges": found, "issues": issues, "stray_dark_px": stray}


def compare_with_scene(rb: dict, scene) -> list:
    """Problems where the recovered triples differ from the scene. Empty list = pass."""
    want = {(scene.name(e.owner), scene.name(e.owned), _fmt(e.bp)) for e in scene.edges}
    got = {(f["owner"], f["owned"], f["label"]) for f in rb["edges"]}
    probs = list(rb["issues"])
    for m in sorted(want - got):
        rev = (m[1], m[0], m[2])
        if rev in got:
            probs.append(f"reversed_arrow:{m[0]}->{m[1]}")
        else:
            probs.append(f"missing_or_wrong:{m[0]}->{m[1]} {m[2]}")
    for x in sorted(got - want):
        if (x[1], x[0], x[2]) not in want:
            probs.append(f"unexpected:{x[0]}->{x[1]} {x[2]}")
    return probs


def _fmt(bp):
    from .schema import format_stake

    return format_stake(bp)


def check_rendered(img: Image.Image, prims: dict, scene) -> list:
    rb = readback(img, prims["boxes"], scene.stake_tokens())
    return compare_with_scene(rb, scene)


__all__ = ["readback", "compare_with_scene", "check_rendered", "NAME_PX"]

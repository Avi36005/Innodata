"""Pixel readback for orthogonal (v2) charts.

Inputs are only what a viewer can see: the PNG, the visible box rectangles and the visible stake
tokens. For every box the checker finds downward arrowheads on its top border, traces each line
upward from pixels alone (continuing straight through right-angle crossings, turning where the
vertical ink ends and a horizontal line starts, skipping the label plate gap), and stops when it
reaches the bottom border of another box: that box is the owner. The stake label is read by
template matching inside the plate gap on the final drop. The recovered (owner, owned, label)
triples must equal the scene's edges. A head pointing the wrong way, a route that ends nowhere,
a missing/extra arrow, a wrong label and unexplained ink are all reported.
"""

from __future__ import annotations

import math

import numpy as np
from PIL import Image

from .layout import Box, text_size
from .layout_ortho import HEAD_LEN, LABEL_PX
from .paths import FONT_LABEL

DARK = 0.55


def _lum(img):
    return np.asarray(img.convert("L"), dtype=np.float32) / 255.0


_tcache: dict = {}


def _template(tok):
    if tok in _tcache:
        return _tcache[tok]
    from .render2 import render_ortho

    tw, th = text_size(tok, FONT_LABEL, LABEL_PX)
    hx, hy = int(math.ceil(tw / 2)) + 3, int(math.ceil(th / 2)) + 3
    m = 8
    W, H = 2 * (hx + m) + 1, 2 * (hy + m) + 1
    prims = {"canvas": [W, H + 200], "level": 1, "boxes": {}, "edges": [{"segments": [], "points": [(0, 0), (0, 0)],
             "head": [(0, 0), (0, 0), (0, 0)], "reverse_head": True, "plate": (0, 0, 0, 0), "label": tok,
             "label_center": (hx + m, hy + m)}]}
    lum = _lum(render_ortho(prims))
    patch = lum[m:m + 2 * hy + 1, m:m + 2 * hx + 1]
    _tcache[tok] = (patch, hx, hy)
    return _tcache[tok]


class Tracer:
    def __init__(self, lum, boxes):
        self.lum = lum
        self.dark = lum < DARK
        self.H, self.W = lum.shape
        self.boxes = boxes

    def d(self, x, y):
        if 0 <= x < self.W and 0 <= y < self.H:
            return bool(self.dark[y, x - 1:x + 2].any())
        return False

    def dh(self, x, y):
        if 0 <= x < self.W and 0 <= y < self.H:
            return bool(self.dark[y - 1:y + 2, x].any())
        return False

    def box_bottom_at(self, x, y):
        for b in self.boxes.values():
            if b.x - 1 <= x <= b.x + b.w + 1 and abs(y - (b.y + b.h)) <= 2:
                return b
        return None

    def heads_on(self, b):
        """Downward arrowheads touching the top border of box b: x centres."""
        y_near, y_base = b.y - 4, b.y - HEAD_LEN + 3
        row = self.dark[y_near, b.x + 2:b.x + b.w - 1]
        out = []
        x = 0
        while x < len(row):
            if row[x]:
                s = x
                while x < len(row) and row[x]:
                    x += 1
                c = b.x + 2 + (s + x - 1) // 2
                w_near = x - s
                base = self.dark[y_base, max(0, c - 14):c + 15]
                w_base = int(base.sum())
                if w_near >= 4 and w_base >= w_near + 4:
                    out.append(c)
            x += 1
        return out

    def _clean(self, x, y):
        return self.d(x, y) and not self.dark[y, max(0, x - 7):x - 3].any() and not self.dark[y, x + 4:x + 8].any()

    def _is_line_above(self, x, y):
        """True if a clean 3-px vertical runs up from (x, y) for >= 18 px, or until a turn/box."""
        n = 0
        yy = y
        while yy > 0 and self.d(x, yy):
            if self.box_bottom_at(x, yy - 1):
                return n >= 2
            if not self._clean(x, yy):
                # a crossing horizontal or a turn: accept if a long horizontal line is here
                if all(self.dh(x - k, yy) for k in range(3, 10)) or all(self.dh(x + k, yy) for k in range(3, 10)):
                    return n >= 2
                return False
            n += 1
            if n >= 18:
                return True
            yy -= 1
        # ink ended: a turn sits exactly here?
        return n >= 2 and (all(self.dh(x - k, yy + 1) for k in range(3, 10)) or all(self.dh(x + k, yy + 1) for k in range(3, 10)))

    def inside_box(self, x, y):
        for b in self.boxes.values():
            if b.x + 4 < x < b.x + b.w - 4 and b.y + 4 < y < b.y + b.h - 4:
                return b
        return None

    def trace_up(self, x, y, max_gap=48):
        """Follow the line from (x, y) upward to an owner box. Returns (owner Box | None, path, gaps).
        Sets self.through_box if the traced line passes through the interior of any box."""
        self.through_box = None
        path = [(x, y)]
        gaps = []
        direction = "up"
        steps = 0
        while steps < 6000:
            steps += 1
            if direction == "up":
                ib = self.inside_box(x, y)
                if ib is not None and self.through_box is None:
                    self.through_box = ib
                if self.box_bottom_at(x, y - 1) and not self.d(x, y - 4):
                    return self.box_bottom_at(x, y - 1), path + [(x, y - 1)], gaps
                if self.d(x, y - 1):
                    y -= 1
                    continue
                # vertical ink ends: a turn (horizontal line) or a label plate gap
                left = all(self.dh(x - k, y) for k in range(3, 10))
                right = all(self.dh(x + k, y) for k in range(3, 10))
                if left and right:
                    return None, path, gaps  # ambiguous junction
                if left or right:
                    path.append((x, y))
                    direction = "left" if left else "right"
                    continue
                # gap (label plate): the line must resume as a clean isolated vertical, not a glyph stroke
                for g in range(2, max_gap + 30):
                    if self.d(x, y - g) and self._is_line_above(x, y - g):
                        gaps.append((x, y - g, y))
                        y -= g
                        break
                else:
                    return None, path, gaps
            else:
                dx = -1 if direction == "left" else 1
                if self.dh(x + dx, y):
                    x += dx
                    continue
                path.append((x, y))
                if self.d(x, y - 3) and not self.d(x, y + 4):
                    direction = "up"
                    y -= 1
                    continue
                return None, path, gaps
        return None, path, gaps


def _read_label(lum, x, y_top, y_bot, tokens):
    best = (9.0, None, None)
    H, W = lum.shape
    ys = np.arange(max(0, y_top - 4), min(H, y_bot + 5))
    for tok in tokens:
        patch, hx, hy = _template(tok)
        P = np.array([(xx, yy) for yy in ys for xx in (x - 1, x, x + 1)
                      if hx <= xx < W - hx and hy <= yy < H - hy])
        if len(P) == 0:
            continue
        oy, ox = np.arange(-hy, hy + 1), np.arange(-hx, hx + 1)
        crops = lum[P[:, 1][:, None, None] + oy[None, :, None], P[:, 0][:, None, None] + ox[None, None, :]]
        diff = np.abs(crops - patch[None]).mean(axis=(1, 2))
        i = int(np.argmin(diff))
        if diff[i] < best[0]:
            best = (float(diff[i]), tok, (int(P[i, 0]), int(P[i, 1])))
    return best


def readback_ortho(img: Image.Image, boxes: dict, tokens: list, label_tol: float = 0.045) -> dict:
    lum = _lum(img)
    bx = {k: Box(**v) for k, v in boxes.items()}
    tr = Tracer(lum, bx)
    found, issues = [], []
    for b in bx.values():
        for hx in tr.heads_on(b):
            owner, path, gaps = tr.trace_up(hx, b.y - HEAD_LEN - 3)
            if owner is None:
                issues.append(f"route_untraceable:into {b.name} at x={hx}")
                continue
            if owner.id == b.id:
                issues.append(f"route_loops:{b.name}")
                continue
            if tr.through_box is not None and tr.through_box.id not in (owner.id, b.id):
                issues.append(f"route_through_box:{owner.name}->{b.name} via {tr.through_box.name}")
            # label: inside the first gap on the final drop (between the turn and the head)
            label, score = None, 9.0
            first_turn_y = next((p[1] for p in path[1:] if p[0] == hx), path[-1][1])
            cand = [g for g in gaps if g[0] == hx and g[1] >= first_turn_y - 2]
            if cand:
                g = cand[0]
                score, label, _ = _read_label(lum, hx, g[1], g[2], tokens)
            if label is None or score > label_tol:
                issues.append(f"label_unreadable:{owner.name}->{b.name}(score={score:.3f})")
                label = None
            found.append({"owner": owner.name, "owned": b.name, "label": label, "path": path, "score": round(score, 4)})
    # reversed heads: a head on a box BOTTOM pointing up would be missed above; detect upward heads explicitly
    for b in bx.values():
        y = b.y + b.h + 4
        row = tr.dark[y, b.x + 2:b.x + b.w - 1] if y < tr.H else np.array([])
        y2 = b.y + b.h + HEAD_LEN - 3
        if y2 < tr.H:
            for i in np.flatnonzero(row):
                c = b.x + 2 + int(i)
                if int(tr.dark[y2, max(0, c - 14):c + 15].sum()) >= 10 and int(row[max(0, i - 6):i + 7].sum()) <= 8:
                    issues.append(f"upward_arrowhead_under:{b.name}")
                    break
    # unexplained ink: dark pixels away from boxes, traced routes, labels and the page text bands
    H, W = lum.shape
    expected = np.zeros_like(tr.dark)
    for b in bx.values():
        expected[max(0, b.y - 3):b.y + b.h + 4, max(0, b.x - 3):b.x + b.w + 4] = True
    for f in found:
        pts = f["path"]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            xa, xb = sorted((x0, x1))
            ya, yb = sorted((y0, y1))
            expected[max(0, ya - 6):yb + 7, max(0, xa - 6):xb + 7] = True
        x, y = pts[0]
        expected[max(0, y - 4):y + HEAD_LEN + 8, max(0, x - 12):x + 13] = True
        expected[max(0, pts[0][1] - 90):pts[0][1] + 4, max(0, x - 46):x + 47] = True  # label plate zone
    expected[:110, :] = True  # page header band (level 2)
    expected[H - 90:, :] = True  # legend band
    stray = int((tr.dark & ~expected).sum())
    if stray > 40:
        issues.append(f"unexplained_ink:{stray}px")
    return {"edges": found, "issues": issues, "stray_dark_px": stray}


def compare2(rb, scene) -> list:
    from .schema import format_stake

    want = {(scene.name(e.owner), scene.name(e.owned), format_stake(e.bp)) for e in scene.edges}
    got = [(f["owner"], f["owned"], f["label"]) for f in rb["edges"]]
    probs = list(rb["issues"])
    if len(got) != len(set(got)):
        probs.append("duplicate_recovered_edge")
    got = set(got)
    for m in sorted(want - got):
        probs.append(f"missing_or_wrong:{m[0]}->{m[1]} {m[2]}")
    for x in sorted(got - want):
        probs.append(f"unexpected:{x[0]}->{x[1]} {x[2]}")
    return probs


def check_rendered2(img, prims, scene, label_tol=0.045) -> list:
    return compare2(readback_ortho(img, prims["boxes"], scene.stake_tokens(), label_tol), scene)

"""Deterministic raster renderer (Pillow + FreeType, bundled IBM Plex Sans).

Draws at 2x and downsamples with LANCZOS for anti-aliasing. The same primitive record drives
the PNG, the judge overlay in the web app and the pixel readback check.
"""

from __future__ import annotations

import copy
import io
import random

from PIL import Image, ImageDraw

from .layout import (BOX_H, CANVAS_H, CANVAS_W, LABEL_PX, LEGEND_H, LEGEND_PX, LINE_W, MARGIN, NAME_PX, Box,
                     box_width, font, text_size)
from .paths import FONT_LABEL, FONT_LEGEND, FONT_NAME
from .schema import Scene, sha256_bytes

SS = 2  # supersampling factor
INK = (20, 36, 58)  # #14243A
LINE = (31, 42, 58)
BOX_STROKE = (20, 36, 58)
LEGEND_INK = (71, 85, 105)  # #475569
WHITE = (255, 255, 255)
BOX_FILL = (255, 255, 255)


def _s(v):
    return v * SS


def draw_text_center(draw: ImageDraw.ImageDraw, cx: float, cy: float, text: str, path: str, px: int, fill=INK):
    draw.text((_s(cx), _s(cy)), text, font=font(path, px * SS), fill=fill, anchor="mm")


def render(prims: dict) -> Image.Image:
    W, H = prims["canvas"]
    img = Image.new("RGB", (W * SS, H * SS), WHITE)
    d = ImageDraw.Draw(img)
    for b in prims["boxes"].values():
        x, y, w, h = b["x"], b["y"], b["w"], b["h"]
        d.rounded_rectangle((_s(x), _s(y), _s(x + w), _s(y + h)), radius=_s(8), fill=BOX_FILL, outline=BOX_STROKE,
                            width=_s(2))
        draw_text_center(d, x + w / 2, y + h / 2, b["name"], FONT_NAME, NAME_PX)
    for e in prims["edges"]:
        d.line((_s(e["tail"][0]), _s(e["tail"][1]), _s(e["line_end"][0]), _s(e["line_end"][1])), fill=LINE,
               width=_s(LINE_W))
        d.polygon([(_s(px), _s(py)) for px, py in e["head"]], fill=LINE)
    for e in prims["edges"]:
        if e.get("plate") is None or e.get("hide_label"):
            continue
        x0, y0, x1, y1 = e["plate"]
        d.rectangle((_s(x0), _s(y0), _s(x1), _s(y1)), fill=WHITE)
        cx, cy = e["label_center"]
        draw_text_center(d, cx, cy, e["label"], FONT_LABEL, LABEL_PX)
    for plate in prims.get("free_labels", []):  # labels-only control
        cx, cy = plate["center"]
        draw_text_center(d, cx, cy, plate["label"], FONT_LABEL, LABEL_PX)
    lg = prims.get("legend")
    if lg:
        d.text((_s(lg["x"]), _s(lg["y"])), lg["text"], font=font(FONT_LEGEND, LEGEND_PX * SS), fill=LEGEND_INK,
               anchor="lm")
    return img.resize((W, H), Image.LANCZOS)


def encode_png(img: Image.Image) -> bytes:
    """Fresh PNG encoding with no ancillary metadata chunks (no tEXt/iTXt/zTXt/eXIf/pHYs)."""
    clean = Image.frombytes(img.mode, img.size, img.tobytes())
    buf = io.BytesIO()
    clean.save(buf, format="PNG", optimize=False, compress_level=9)
    return buf.getvalue()


def pixel_hash(img: Image.Image) -> str:
    return sha256_bytes(img.mode.encode() + repr(img.size).encode() + img.tobytes())


def png_chunks(data: bytes) -> list:
    import struct

    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    out, i = [], 8
    while i < len(data):
        (n,) = struct.unpack(">I", data[i:i + 4])
        out.append(data[i + 4:i + 8].decode("ascii"))
        i += 12 + n
    return out


def labels_only_prims(scene: Scene, rng: random.Random) -> dict:
    """Shortcut-diagnostic control: same names and stake tokens, no connectors, shuffled neutral grid."""
    ids = sorted(scene.entities)
    rng.shuffle(ids)
    bw = box_width(scene)
    cols = 4
    boxes = {}
    gap_x = (CANVAS_W - 2 * MARGIN - cols * bw) / (cols - 1)
    for k, i in enumerate(ids):
        r, c = divmod(k, cols)
        boxes[i] = Box(i, scene.name(i), int(MARGIN + c * (bw + gap_x)), int(MARGIN + 30 + r * (BOX_H + 70)), bw,
                       BOX_H).to_dict()
    tokens = scene.stake_tokens()
    rng.shuffle(tokens)
    free = []
    y = CANVAS_H - LEGEND_H - 150
    per_row = 5
    for k, t in enumerate(tokens):
        r, c = divmod(k, per_row)
        cx = MARGIN + 80 + c * ((CANVAS_W - 2 * MARGIN - 160) / (per_row - 1))
        free.append({"label": t, "center": (round(cx), round(y + r * 60))})
    from .layout import legend_spec

    return {"canvas": [CANVAS_W, CANVAS_H], "boxes": boxes, "edges": [], "free_labels": free,
            "legend": legend_spec(), "meta": {"condition": "labels_only"}}


def contact_sheet(items: list, cols: int = 3, scale: float = 0.5, caption_px: int = 18) -> Image.Image:
    """items: [(PIL.Image, caption)]. Thumbnails at `scale` with captions."""
    thumbs = [(im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS), cap) for im, cap in items]
    tw = max(t.width for t, _ in thumbs)
    th = max(t.height for t, _ in thumbs)
    cap_h = caption_px * 3
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + 24) + 24, rows * (th + cap_h + 24) + 24), WHITE)
    d = ImageDraw.Draw(sheet)
    f = font(FONT_LEGEND, caption_px)
    for k, (t, cap) in enumerate(thumbs):
        r, c = divmod(k, cols)
        x, y = 24 + c * (tw + 24), 24 + r * (th + cap_h + 24)
        d.multiline_text((x, y), cap, font=f, fill=INK, spacing=4)
        sheet.paste(t, (x, y + cap_h))
        d.rectangle((x - 1, y + cap_h - 1, x + t.width, y + cap_h + t.height), outline=(214, 223, 232))
    return sheet


def mutate_prims(prims: dict) -> dict:
    return copy.deepcopy(prims)


__all__ = ["render", "encode_png", "pixel_hash", "png_chunks", "labels_only_prims", "contact_sheet", "text_size",
           "LABEL_PX"]

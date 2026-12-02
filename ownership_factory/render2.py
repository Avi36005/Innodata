"""Renderer v2: orthogonal group-structure charts (L1 clean, L2 document page + scan effect)."""

from __future__ import annotations

import io
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from .layout import font
from .layout_ortho import JUR_PX, LABEL_PX, NAME_PX, STYLE
from .paths import FONT_LABEL, FONT_LEGEND, FONT_NAME

SS = 2
INK = (20, 36, 58)
LINE = (31, 42, 58)
GREY = (71, 85, 105)
WHITE = (255, 255, 255)
RENDERER2_VERSION = "2.2"  # 2.2: exact-vertical rewired routes


def _s(v):
    return int(round(v * SS))


def _text(d, cx, cy, s, path, px, fill=INK, anchor="mm"):
    d.text((_s(cx), _s(cy)), s, font=font(path, px * SS), fill=fill, anchor=anchor)


def render_ortho(prims: dict, header: dict | None = None) -> Image.Image:
    W, H = prims["canvas"]
    level = prims.get("level", 1)
    st = STYLE[level]
    img = Image.new("RGB", (W * SS, H * SS), WHITE)
    d = ImageDraw.Draw(img)
    if level >= 2 and header:
        _text(d, 48, 52, header["title"], FONT_NAME, 26, INK, "lm")
        _text(d, 48, 86, header["subtitle"], FONT_LEGEND, 17, GREY, "lm")
        d.line((_s(48), _s(104), _s(W - 48), _s(104)), fill=(214, 223, 232), width=_s(1))
    for b in prims["boxes"].values():
        x, y, w, h = b["x"], b["y"], b["w"], b["h"]
        d.rectangle((_s(x), _s(y), _s(x + w), _s(y + h)), fill=WHITE, outline=INK, width=_s(2))
        if st["two_line"]:
            _text(d, x + w / 2, y + h / 2 - 11, b["name"], FONT_NAME, NAME_PX - 2)
            j = prims.get("jurisdiction", {}).get(b["id"], "")
            if j:
                _text(d, x + w / 2, y + h / 2 + 14, f"({j})", FONT_LEGEND, JUR_PX, GREY)
        else:
            _text(d, x + w / 2, y + h / 2, b["name"], FONT_NAME, NAME_PX)
    for e in prims["edges"]:
        for (a, b) in e["segments"]:
            d.line((_s(a[0]), _s(a[1]), _s(b[0]), _s(b[1])), fill=LINE, width=_s(3))
        # square joins at corners
        for p in e["points"][1:-1]:
            d.rectangle((_s(p[0] - 1.5), _s(p[1] - 1.5), _s(p[0] + 1.5), _s(p[1] + 1.5)), fill=LINE)
        if not e.get("reverse_head"):
            d.polygon([(_s(x), _s(y)) for x, y in e["head"]], fill=LINE)
    for e in prims["edges"]:
        if e.get("plate") is None or e.get("hide_label"):
            continue
        x0, y0, x1, y1 = e["plate"]
        d.rectangle((_s(x0), _s(y0), _s(x1), _s(y1)), fill=WHITE)
        cx, cy = e["label_center"]
        _text(d, cx, cy, e["label"], FONT_LABEL, LABEL_PX)
    legend = ("Arrows point from the owner to the entity it owns. Each percentage is that owner's direct interest. "
              "All entities are fictional.")
    _text(d, 48, H - st["bottom"] / 2, legend, FONT_LEGEND, 17, GREY, "lm")
    return img.resize((W, H), Image.LANCZOS)


def scan_effect(img: Image.Image, seed: str) -> tuple:
    """Deterministic print-and-scan look. Returns (image, params). Pixels only; no metadata."""
    rng = random.Random(f"scan|{seed}")
    p = {"angle_deg": round(rng.uniform(-0.7, 0.7), 3), "blur": round(rng.uniform(0.5, 0.8), 2),
         "noise_sigma": round(rng.uniform(3.0, 6.0), 2), "jpeg_q": rng.randint(68, 80),
         "paper": [rng.randint(244, 250), rng.randint(241, 247), rng.randint(232, 240)]}
    W, H = img.size
    a = np.asarray(img, dtype=np.float32) / 255.0
    paper = np.array(p["paper"], dtype=np.float32) / 255.0
    a = a * paper  # tint the white paper; ink stays dark
    out = Image.fromarray((a * 255).clip(0, 255).astype(np.uint8))
    out = out.rotate(p["angle_deg"], resample=Image.BICUBIC, expand=False, fillcolor=tuple(p["paper"]))
    out = out.filter(ImageFilter.GaussianBlur(p["blur"]))
    nrng = np.random.default_rng(int.from_bytes(f"noise|{seed}".encode()[:8].ljust(8, b"0"), "big"))
    arr = np.asarray(out, dtype=np.float32) + nrng.normal(0, p["noise_sigma"], (H, W, 1))
    out = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    buf = io.BytesIO()
    out.save(buf, format="JPEG", quality=p["jpeg_q"], subsampling=2)
    out = Image.open(io.BytesIO(buf.getvalue())).convert("RGB")
    return out, p


def unscan(img: Image.Image, params: dict) -> Image.Image:
    """Undo only the known geometric transform (rotation) so the pixel readback can re-check the scan."""
    return img.rotate(-params["angle_deg"], resample=Image.BICUBIC, expand=False, fillcolor=tuple(params["paper"]))


def header_for(scene, source, seed) -> dict:
    rng = random.Random(f"hdr|{seed}")
    group = scene.name(source).split(" ")[0]
    month = rng.choice(["31 March 2026", "30 June 2026", "30 September 2026", "31 December 2025"])
    return {"title": f"{group} group — simplified ownership structure as at {month}",
            "subtitle": "Illustrative synthetic chart prepared for document-review testing. Not to scale."}


PHOTO_VERSION = "1.0"  # level 3: phone photo of the level-2 page


def _persp_coeffs(out_pts, in_pts):
    """Coefficients for PIL PERSPECTIVE: maps each output point to the matching input point."""
    A, b = [], []
    for (x, y), (u, v) in zip(out_pts, in_pts):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(A, dtype=np.float64), np.array(b, dtype=np.float64)).tolist()


def _light_field(p, Wc, Hc):
    yy, xx = np.mgrid[0:Hc, 0:Wc].astype(np.float32)
    ux, uy = math.cos(p["grad_dir"]), math.sin(p["grad_dir"])
    g = (xx * ux + yy * uy)
    g = (g - g.min()) / max(1e-6, g.max() - g.min())
    r = np.hypot((xx - Wc / 2) / (Wc / 2), (yy - Hc / 2) / (Hc / 2)) / math.sqrt(2)
    L = 1.0 - p["grad"] * g - p["vignette"] * r ** 2
    if p["shadow"] > 0:
        sx, sy = math.cos(p["shadow_dir"]), math.sin(p["shadow_dir"])
        dist = (xx - Wc * p["shadow_at"][0]) * sx + (yy - Hc * p["shadow_at"][1]) * sy
        L = L - p["shadow"] / (1.0 + np.exp(-dist / p["shadow_soft"]))
    return L.clip(0.45, 1.0)


def photo_effect(img: Image.Image, seed: str) -> tuple:
    """Deterministic phone-photo capture of a document page: tilted page on a desk, uneven light, optional soft
    shadow, colour cast, defocus, sensor noise and JPEG. Returns (image, params). Pixels only; no metadata."""
    rng = random.Random(f"photo|{PHOTO_VERSION}|{seed}")
    W, H = img.size
    Wc, Hc = int(W * 1.12), int(H * 1.12)
    mx, my = (Wc - W) / 2, (Hc - H) / 2
    ang = math.radians(rng.uniform(-2.5, 2.5))
    cx, cy = Wc / 2, Hc / 2
    quad = []
    for (x, y) in ((mx, my), (mx + W, my), (mx + W, my + H), (mx, my + H)):
        x += rng.uniform(-0.03, 0.03) * W
        y += rng.uniform(-0.03, 0.03) * H
        dx, dy = x - cx, y - cy
        quad.append((round(cx + dx * math.cos(ang) - dy * math.sin(ang), 2),
                     round(cy + dx * math.sin(ang) + dy * math.cos(ang), 2)))
    p = {"version": PHOTO_VERSION, "page": [W, H], "canvas": [Wc, Hc], "quad": quad,
         "desk": rng.choice([[150, 116, 82], [118, 122, 128], [92, 70, 52], [176, 170, 160]]),
         "grad": round(rng.uniform(0.08, 0.20), 3), "grad_dir": round(rng.uniform(0, 2 * math.pi), 3),
         "vignette": round(rng.uniform(0.04, 0.12), 3),
         "shadow": round(rng.uniform(0.08, 0.18), 3) if rng.random() < 0.5 else 0.0,
         "shadow_dir": round(rng.uniform(0, 2 * math.pi), 3),
         "shadow_at": [round(rng.uniform(0.2, 0.8), 3), round(rng.uniform(0.2, 0.8), 3)],
         "shadow_soft": round(rng.uniform(25, 60), 1),
         "cast": [round(rng.uniform(0.96, 1.03), 3), 1.0, round(rng.uniform(0.92, 1.0), 3)],
         "blur": round(rng.uniform(0.6, 1.0), 2), "noise_sigma": round(rng.uniform(2.5, 5.0), 2),
         "jpeg_q": rng.randint(62, 78)}
    corners = [(0, 0), (W, 0), (W, H), (0, H)]
    page = img.convert("RGB").transform((Wc, Hc), Image.PERSPECTIVE, _persp_coeffs(quad, corners), Image.BICUBIC)
    mask = Image.new("L", (W, H), 255).transform((Wc, Hc), Image.PERSPECTIVE, _persp_coeffs(quad, corners),
                                                 Image.BILINEAR)
    nrng = np.random.default_rng(int.from_bytes(f"desk|{seed}".encode()[:8].ljust(8, b"0"), "big"))
    tex = nrng.normal(0, 1, (Hc // 16 + 1, Wc // 16 + 1)).astype(np.float32)
    tex = np.asarray(Image.fromarray(tex, mode="F").resize((Wc, Hc), Image.BICUBIC))[..., None]
    desk = (np.array(p["desk"], dtype=np.float32)[None, None, :] * (1 + 0.06 * tex)).clip(0, 255)
    m = np.asarray(mask, dtype=np.float32)[..., None] / 255.0
    a = np.asarray(page, dtype=np.float32) * m + desk * (1 - m)
    a = a * _light_field(p, Wc, Hc)[..., None] * np.array(p["cast"], dtype=np.float32)[None, None, :]
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(p["blur"]))
    arr = np.asarray(out, dtype=np.float32) + nrng.normal(0, p["noise_sigma"], (Hc, Wc, 1))
    out = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    buf = io.BytesIO()
    out.save(buf, format="JPEG", quality=p["jpeg_q"], subsampling=2)
    return Image.open(io.BytesIO(buf.getvalue())).convert("RGB"), p


PHOTO2_VERSION = "2.0"  # level 3 in Explore from 2 Dec 2026; frozen sets keep photo 1.0


def _seed64(s: str) -> int:
    import hashlib
    return int.from_bytes(hashlib.sha256(s.encode()).digest()[:8], "big")


def _smooth_noise(rng, shape, cell_y, cell_x):
    """Value noise: a coarse random grid upsampled bicubically to `shape` (cell sizes in pixels)."""
    H, W = shape
    g = rng.normal(0, 1, (max(2, H // cell_y + 2), max(2, W // cell_x + 2))).astype(np.float32)
    return np.asarray(Image.fromarray(g, mode="F").resize((W, H), Image.BICUBIC))


def _desk2(p, rng, Wc, Hc):
    """A believable desk surface: wood grain with plank seams, or a laminate / matte desk."""
    base = np.array(p["desk_rgb"], dtype=np.float32)
    yy = np.mgrid[0:Hc, 0:Wc][0].astype(np.float32)
    if p["desk"] == "wood":
        warp = _smooth_noise(rng, (Hc, Wc), 90, 260)
        rings = 0.5 + 0.5 * np.sin(2 * math.pi * yy / p["grain_period"] + 5.0 * warp)
        streak = _smooth_noise(rng, (Hc, Wc), 2, 120)  # fine fibres stretched along the grain
        fine = rng.normal(0, 1, (Hc, Wc)).astype(np.float32)
        shade = 1 + 0.13 * (rings - 0.5) + 0.045 * streak + 0.012 * fine
        plank_h = p["plank_h"]
        off = (yy + p["plank_off"]) % plank_h
        seam = np.where(off < 2.2, 0.72, 1.0)
        tone = _smooth_noise(rng, (Hc, Wc), Hc, 400) * 0.04  # plank-to-plank tone drift
        desk = base[None, None, :] * (shade * seam * (1 + tone))[..., None]
    else:  # laminate / matte desk: flat colour, faint speckle, broad tone drift
        speck = rng.normal(0, 1, (Hc, Wc)).astype(np.float32)
        drift = _smooth_noise(rng, (Hc, Wc), 220, 220)
        desk = base[None, None, :] * (1 + 0.010 * speck + 0.025 * drift)[..., None]
    return desk.clip(0, 255)


def _light2(p, Wc, Hc):
    """Multiplicative light L (room light falloff, lens vignette, optional soft phone/hand shadow) and additive
    glare G (a soft reflection of a ceiling light), both in canvas pixels."""
    yy, xx = np.mgrid[0:Hc, 0:Wc].astype(np.float32)
    ux, uy = math.cos(p["grad_dir"]), math.sin(p["grad_dir"])
    g = xx * ux + yy * uy
    g = (g - g.min()) / max(1e-6, g.max() - g.min())
    r = np.hypot((xx - Wc / 2) / (Wc / 2), (yy - Hc / 2) / (Hc / 2)) / math.sqrt(2)
    L = 1.0 - p["grad"] * g - p["vignette"] * r ** 2.2
    if p["shadow"] > 0:
        sx, sy = math.cos(p["shadow_dir"]), math.sin(p["shadow_dir"])
        dist = (xx - Wc * p["shadow_at"][0]) * sx + (yy - Hc * p["shadow_at"][1]) * sy
        L = L - p["shadow"] / (1.0 + np.exp(-dist / p["shadow_soft"]))
    gx, gy = p["glare_at"]
    G = p["glare"] * np.exp(-(((xx - gx * Wc) / (p["glare_r"][0] * Wc)) ** 2 + ((yy - gy * Hc) / (p["glare_r"][1] * Hc)) ** 2))
    return L.clip(0.5, 1.0).astype(np.float32), G.astype(np.float32)


def photo_effect2(img: Image.Image, seed: str) -> tuple:
    """Photo 2.0: a phone photo of the printed page lying on a desk. Camera held above and in front of the page
    (keystone: the far edge is narrower), page rotated and off-centre, a soft contact shadow under the paper,
    paper fibre, warm room light with falloff, lens vignette, an optional soft phone shadow, a ceiling-light
    glare, slight defocus, phone sharpening halo, luminance and chroma noise, JPEG.
    Geometry is a pure perspective transform of the page (stored as `quad`), so the overlay and the pixel
    readback stay exact. Returns (image, params). Pixels only; no metadata."""
    rng = random.Random(f"photo|{PHOTO2_VERSION}|{seed}")
    nrng = np.random.default_rng(_seed64(f"photo2|{seed}"))
    W, H = img.size
    Wc, Hc = int(W * 1.18), int(H * 1.20)
    # page placement: off-centre, keystone (far edge narrower), rotation, small corner jitter
    sc = rng.uniform(0.86, 0.92)
    pw, ph = W * sc, H * sc
    cx = Wc / 2 + rng.uniform(-0.035, 0.035) * Wc
    cy = Hc / 2 + rng.uniform(-0.03, 0.04) * Hc
    k_top = rng.uniform(0.025, 0.06)  # top edge pulled in (camera tilted towards the far edge)
    k_bot = rng.uniform(-0.005, 0.012)
    v_sq = rng.uniform(0.02, 0.05)  # far half foreshortened
    ang = math.radians(rng.choice([-1, 1]) * rng.uniform(1.2, 4.5))
    raw = [(-pw / 2 + k_top * pw, -ph / 2 + v_sq * ph), (pw / 2 - k_top * pw, -ph / 2 + v_sq * ph),
           (pw / 2 + k_bot * pw, ph / 2), (-pw / 2 - k_bot * pw, ph / 2)]
    quad = []
    for (x, y) in raw:
        x += rng.uniform(-0.008, 0.008) * pw
        y += rng.uniform(-0.008, 0.008) * ph
        quad.append((round(cx + x * math.cos(ang) - y * math.sin(ang), 2),
                     round(cy + x * math.sin(ang) + y * math.cos(ang), 2)))
    desk_kind, desk_rgb = rng.choice([("wood", [176, 134, 92]), ("wood", [196, 160, 118]), ("wood", [122, 86, 60]),
                                      ("wood", [150, 112, 80]), ("laminate", [214, 212, 206]),
                                      ("laminate", [168, 172, 176]), ("laminate", [64, 66, 70])])
    warm = rng.uniform(0.0, 1.0)
    p = {"version": PHOTO2_VERSION, "page": [W, H], "canvas": [Wc, Hc], "quad": quad,
         "desk": desk_kind, "desk_rgb": desk_rgb,
         "grain_period": round(rng.uniform(9, 22), 2), "plank_h": round(rng.uniform(170, 320), 1),
         "plank_off": round(rng.uniform(0, 300), 1),
         "grad": round(rng.uniform(0.06, 0.16), 3), "grad_dir": round(rng.uniform(0, 2 * math.pi), 3),
         "vignette": round(rng.uniform(0.10, 0.20), 3),
         "shadow": round(rng.uniform(0.07, 0.14), 3) if rng.random() < 0.4 else 0.0,
         "shadow_dir": round(rng.uniform(0, 2 * math.pi), 3),
         "shadow_at": [round(rng.uniform(0.15, 0.85), 3), round(rng.uniform(0.15, 0.85), 3)],
         "shadow_soft": round(rng.uniform(40, 90), 1),
         "glare": round(rng.uniform(0.05, 0.12), 3) if rng.random() < 0.7 else 0.0,
         "glare_at": [round(rng.uniform(0.25, 0.75), 3), round(rng.uniform(0.2, 0.6), 3)],
         "glare_r": [round(rng.uniform(0.10, 0.20), 3), round(rng.uniform(0.07, 0.14), 3)],
         "cast": [round(1.0 + 0.025 * warm, 3), 1.0, round(1.0 - 0.055 * warm, 3)],
         "drop": [round(rng.uniform(-6, 6), 1), round(rng.uniform(6, 14), 1)], "drop_blur": round(rng.uniform(10, 18), 1),
         "drop_k": round(rng.uniform(0.28, 0.42), 3),
         "blur": round(rng.uniform(0.45, 0.8), 2), "sharpen": rng.randint(35, 60),
         "noise_sigma": round(rng.uniform(1.8, 3.2), 2), "chroma_sigma": round(rng.uniform(0.8, 1.6), 2),
         "jpeg_q": rng.randint(72, 86)}
    corners = [(0, 0), (W, 0), (W, H), (0, H)]
    co = _persp_coeffs(quad, corners)
    paper = np.asarray(img.convert("RGB"), dtype=np.float32)
    fibre = 1 + 0.012 * nrng.normal(0, 1, (H, W)).astype(np.float32) + 0.010 * _smooth_noise(nrng, (H, W), 6, 30)
    paper = Image.fromarray((paper * fibre[..., None]).clip(0, 255).astype(np.uint8))
    page = np.asarray(paper.transform((Wc, Hc), Image.PERSPECTIVE, co, Image.BICUBIC), dtype=np.float32)
    mask_img = Image.new("L", (W, H), 255).transform((Wc, Hc), Image.PERSPECTIVE, co, Image.BILINEAR)
    m = np.asarray(mask_img, dtype=np.float32)[..., None] / 255.0
    # shadow the paper casts on the desk: a soft offset drop shadow plus a tight contact shadow at the edge
    dx, dy = p["drop"]
    drop = mask_img.transform(mask_img.size, Image.AFFINE, (1, 0, -dx, 0, 1, -dy)).filter(ImageFilter.GaussianBlur(p["drop_blur"]))
    contact = mask_img.filter(ImageFilter.GaussianBlur(2.5))
    sh = 1 - p["drop_k"] * np.asarray(drop, dtype=np.float32) / 255.0 - 0.18 * np.asarray(contact, dtype=np.float32) / 255.0
    desk = _desk2(p, nrng, Wc, Hc) * sh.clip(0.4, 1.0)[..., None]
    a = page * m + desk * (1 - m)
    L, G = _light2(p, Wc, Hc)
    cast = np.array(p["cast"], dtype=np.float32)[None, None, :]
    a = (a * L[..., None] + 255.0 * G[..., None]) * cast
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(p["blur"]))
    out = out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=p["sharpen"], threshold=3))
    arr = np.asarray(out, dtype=np.float32)
    arr = arr + nrng.normal(0, p["noise_sigma"], (Hc, Wc, 1)) + nrng.normal(0, p["chroma_sigma"], (Hc, Wc, 3))
    out = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    buf = io.BytesIO()
    out.save(buf, format="JPEG", quality=p["jpeg_q"], subsampling=2)
    return Image.open(io.BytesIO(buf.getvalue())).convert("RGB"), p


def _unphoto2(img: Image.Image, p: dict) -> Image.Image:
    W, H = p["page"]
    Wc, Hc = p["canvas"]
    co = _persp_coeffs([(0, 0), (W, 0), (W, H), (0, H)], p["quad"])
    rect = np.asarray(img.transform((W, H), Image.PERSPECTIVE, co, Image.BICUBIC), dtype=np.float32)
    L, G = _light2(p, Wc, Hc)
    Lp = np.asarray(Image.fromarray(L, mode="F").transform((W, H), Image.PERSPECTIVE, co, Image.BILINEAR))[..., None]
    Gp = np.asarray(Image.fromarray(G, mode="F").transform((W, H), Image.PERSPECTIVE, co, Image.BILINEAR))[..., None]
    rect = (rect / np.array(p["cast"], dtype=np.float32)[None, None, :] - 255.0 * Gp) / Lp.clip(0.5, 1.0)
    # the outermost pixels of the paper mix with the desk and its shadow when resampled; that strip is blank page
    # margin by construction (all content sits >= 20 px inside), so it is reset to paper white, nothing else is
    e = 4
    rect[:e], rect[-e:], rect[:, :e], rect[:, -e:] = 255, 255, 255, 255
    return Image.fromarray(rect.clip(0, 255).astype(np.uint8))


def unphoto(img: Image.Image, p: dict) -> Image.Image:
    """Undo only the KNOWN capture transform (page geometry, light field, colour cast) so the pixel readback can
    re-check the photographed page. Blur, noise and JPEG loss are not undone: the content must survive them."""
    if p.get("version") == PHOTO2_VERSION:
        return _unphoto2(img, p)
    W, H = p["page"]
    Wc, Hc = p["canvas"]
    corners = [(0, 0), (W, 0), (W, H), (0, H)]
    co = _persp_coeffs(corners, p["quad"])
    rect = np.asarray(img.transform((W, H), Image.PERSPECTIVE, co, Image.BICUBIC), dtype=np.float32)
    light = Image.fromarray(_light_field(p, Wc, Hc), mode="F").transform((W, H), Image.PERSPECTIVE, co, Image.BILINEAR)
    L = np.asarray(light, dtype=np.float32)[..., None].clip(0.45, 1.0)
    rect = rect / L / np.array(p["cast"], dtype=np.float32)[None, None, :]
    return Image.fromarray(rect.clip(0, 255).astype(np.uint8))


SMUDGE_VERSION = "1.0"
SMUDGE_FILL = (198, 185, 163)  # luminance ~0.73: hides the digits but stays lighter than ink (tracer threshold 0.55)
SMUDGE_RIM = (182, 167, 145)


def hide_label(img: Image.Image, plate: tuple, seed: str) -> tuple:
    """Cover one stake label with an opaque stain (a spilled-drink mark) so the number cannot be read.
    The stain is lighter than ink, so it never creates or breaks a line. Returns (image, params)."""
    rng = random.Random(f"smudge|{SMUDGE_VERSION}|{seed}")
    x0, y0, x1, y1 = plate
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    hw, hh = (x1 - x0) / 2 + 3, (y1 - y0) / 2 + 2
    blobs = [(cx, cy, hw, hh)]
    for _ in range(rng.randint(4, 7)):
        bx, by = cx + rng.uniform(-0.6, 0.6) * hw, cy + rng.uniform(-0.4, 0.4) * hh
        blobs.append((bx, by, rng.uniform(0.35, 0.7) * hw, rng.uniform(0.6, 1.1) * hh))
    out = img.convert("RGB").copy()
    d = ImageDraw.Draw(out)
    for (bx, by, rx, ry) in blobs:  # rim first (slightly larger), then fill
        d.ellipse((bx - rx - 1.5, by - ry - 1.5, bx + rx + 1.5, by + ry + 1.5), fill=SMUDGE_RIM)
    for (bx, by, rx, ry) in blobs:
        d.ellipse((bx - rx, by - ry, bx + rx, by + ry), fill=SMUDGE_FILL)
    p = {"version": SMUDGE_VERSION, "plate": list(plate),
         "blobs": [[round(v, 1) for v in b] for b in blobs]}
    return out, p


__all__ = ["render_ortho", "scan_effect", "unscan", "photo_effect", "photo_effect2", "unphoto", "hide_label", "header_for", "math"]

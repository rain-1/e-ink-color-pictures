"""Shared helpers for 2026-12-09 (Needham day).

Draw at 1x, no anti-aliasing, in RGB using palette colours and *mixes* of two palette
colours; finish() then turns every mixed pixel into an 8x8-Bayer screen of the two
palette colours it lies between. Output is pure six-colour, so render with --dither none.
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 400, 600
K = (0, 0, 0); WH = (255, 255, 255); R = (0xE0, 0x1B, 0x24)
Y = (0xF5, 0xD4, 0x00); B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)
PAL = np.array([K, WH, R, Y, B, G], dtype=np.float32)

def mix(a, b, t):
    """t=0 -> a, t=1 -> b"""
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))

FONTS = {
    "cjk": "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",
    "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "serifb": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "serifi": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}
_fc = {}
def font(size, kind="cjk"):
    k = (size, kind)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONTS[kind], size)
    return _fc[k]

def canvas(bg=WH):
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    return img, d

def vgrad(img, box, stops):
    """vertical gradient; stops = [(frac, colour), ...] ascending"""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img)
    for y in range(y0, y1):
        f = (y - y0) / max(1, y1 - y0 - 1)
        for (fa, ca), (fb, cb) in zip(stops, stops[1:]):
            if fa <= f <= fb:
                d.line([(x0, y), (x1 - 1, y)], fill=mix(ca, cb, (f - fa) / max(1e-9, fb - fa)))
                break

def bez(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return out

def glyph_mask(ch, size, angle=0, kind="cjk"):
    """1-bit-ish mask of a glyph, rotated by angle (deg, ccw), supersampled then thresholded."""
    s = 4
    f = font(size * s, kind)
    box = size * s * 2
    m = Image.new("L", (box, box), 0)
    ImageDraw.Draw(m).text((box // 2, box // 2), ch, font=f, fill=255, anchor="mm")
    if angle:
        m = m.rotate(angle, resample=Image.BICUBIC)
    m = m.resize((box // s, box // s), Image.LANCZOS)
    return m.point(lambda v: 255 if v > 110 else 0)

def put_glyph(img, ch, cx, cy, size, colour, angle=0, kind="cjk"):
    m = glyph_mask(ch, size, angle, kind)
    img.paste(colour, (int(round(cx - m.width / 2)), int(round(cy - m.height / 2))), m)

def vtext(img, s, x, y, size, colour, gap=1, kind="cjk"):
    """vertical text, top at y, centred on x"""
    for i, ch in enumerate(s):
        put_glyph(img, ch, x, y + size // 2 + i * (size + gap), size, colour, kind=kind)

def seal(img, x, y, size=11, text="李約瑟"):
    """The day's motif: Needham's Chinese name as a red chop. (x,y) = top-left."""
    d = ImageDraw.Draw(img)
    w = size + 6; h = len(text) * (size + 1) + 5
    d.rectangle([x, y, x + w, y + h], fill=R)
    d.rectangle([x + 1, y + 1, x + w - 1, y + h - 1], outline=WH)
    vtext(img, text, x + w // 2 + 1, y + 3, size, WH, gap=1)

def tracked(d, xy, s, f, fill, track=2, anchor="m"):
    """letter-spaced latin text; anchor m = centred on xy[0]"""
    ws = [d.textlength(c, font=f) for c in s]
    total = sum(ws) + track * (len(s) - 1)
    x = xy[0] - total / 2 if anchor == "m" else xy[0]
    for c, w in zip(s, ws):
        d.text((round(x), xy[1]), c, font=f, fill=fill)
        x += w + track

_B8 = None
def _bayer(n):
    if n == 1: return np.array([[0]])
    b = _bayer(n // 2)
    return np.block([[4*b, 4*b+2], [4*b+3, 4*b+1]])

def dither(img):
    a = np.asarray(img.convert("RGB"), dtype=np.float32)
    h, w, _ = a.shape
    px = a.reshape(-1, 3)
    thr = (np.tile(_bayer(8), (h // 8 + 1, w // 8 + 1))[:h, :w].reshape(-1) + 0.5) / 64
    best = np.full(len(px), 1e18, dtype=np.float32)
    out = np.zeros(len(px), dtype=np.int64)
    for i in range(6):
        for j in range(i + 1, 6):
            ci, cj = PAL[i], PAL[j]; dv = cj - ci; L = (dv * dv).sum()
            t = np.clip(((px - ci) @ dv) / L, 0, 1)
            err = ((px - (ci + t[:, None] * dv)) ** 2).sum(1) + 0.02 * L * t * (1 - t)
            pick = np.where(t > thr, j, i)
            m = err < best
            best[m] = err[m]; out[m] = pick[m]
    return Image.fromarray(PAL[out].reshape(h, w, 3).astype(np.uint8), "RGB")

def finish(img):
    out = dither(img)
    out.save(os.environ.get("OUT_RAW", "out_raw.png"))

# Shared drawing kit for 2026-11-30. Everything is drawn straight onto a 400x600 canvas of
# palette *indices* — no anti-aliasing, no quantiser. Tone and "extra" colours come from
# 8x8 Bayer mixes of two inks (mix), line screens (hatch) and drawn marks.
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 400, 600
K, WH, R, Y, B, G = range(6)
RGB = np.array([(0, 0, 0), (255, 255, 255), (0xE0, 0x1B, 0x24), (0xF5, 0xD4, 0x00),
                (0x12, 0x3D, 0xB0), (0x1E, 0x9B, 0x3C)], np.uint8)
YY, XX = np.mgrid[0:H, 0:W]
_b = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26],
               [12, 44, 4, 36, 14, 46, 6, 38], [60, 28, 52, 20, 62, 30, 54, 22],
               [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25],
               [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]]) / 64.0 + 1 / 128
BAY = np.tile(_b, (H // 8 + 1, W // 8 + 1))[:H, :W]

def full(p):
    return p if isinstance(p, np.ndarray) else np.full((H, W), p, np.uint8)
def mix(a, b, t):
    """Bayer blend: fraction t (scalar or HxW array) of b over a."""
    return np.where(BAY < t, full(b), full(a)).astype(np.uint8)
def hatch(fg, bg, period=4, dx=1, dy=1, width=1, phase=0):
    return np.where((XX * dx + YY * dy + phase) % period < width, full(fg), full(bg)).astype(np.uint8)
def ramp(y0, y1, v0=0.0, v1=1.0, axis=None):
    a = YY if axis is None else axis
    return v0 + (v1 - v0) * np.clip((a - y0) / float(y1 - y0), 0, 1)
_fonts = {}
def font(name, size):
    paths = {"serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
             "serif-i": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
             "serif-b": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
             "dj": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
             "dj-b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"}
    k = (name, size)
    if k not in _fonts: _fonts[k] = ImageFont.truetype(paths[name], size)
    return _fonts[k]

class Canvas:
    def __init__(s, bg=WH):
        s.a = full(bg).copy()
    def mask(s, fn):
        im = Image.new("1", (W, H), 0); fn(ImageDraw.Draw(im)); return np.array(im, bool)
    def put(s, m, p):
        if isinstance(p, np.ndarray): s.a[m] = p[m]
        else: s.a[m] = p
    def poly(s, pts, p, outline=None):
        pts = [(float(x), float(y)) for x, y in pts]
        if p is not None: s.put(s.mask(lambda d: d.polygon(pts, fill=1)), p)
        if outline is not None: s.line(pts + [pts[0]], outline)
    def rect(s, x0, y0, x1, y1, p, outline=None):
        s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], p, outline)
    def ell(s, x0, y0, x1, y1, p, outline=None):
        if p is not None: s.put(s.mask(lambda d: d.ellipse((x0, y0, x1, y1), fill=1)), p)
        if outline is not None: s.put(s.mask(lambda d: d.ellipse((x0, y0, x1, y1), outline=1)), outline)
    def circ(s, cx, cy, r, p, outline=None):
        s.ell(cx - r, cy - r, cx + r, cy + r, p, outline)
    def line(s, pts, p, w=1):
        pts = [(float(x), float(y)) for x, y in pts]
        s.put(s.mask(lambda d: d.line(pts, fill=1, width=w)), p)
    def arc(s, box, a0, a1, p, w=1):
        s.put(s.mask(lambda d: d.arc(box, a0, a1, fill=1, width=w)), p)
    def chord(s, box, a0, a1, p):
        s.put(s.mask(lambda d: d.chord(box, a0, a1, fill=1)), p)
    def pie(s, box, a0, a1, p):
        s.put(s.mask(lambda d: d.pieslice(box, a0, a1, fill=1)), p)
    def text(s, xy, t, p, f, anchor="la", spacing=0):
        if spacing:
            # letter-spaced: lay out glyph by glyph, then honour the horizontal anchor
            ws = [f.getlength(ch) + spacing for ch in t]; tot = sum(ws) - spacing
            x = xy[0] - {"l": 0, "m": tot / 2, "r": tot}[anchor[0]]
            for ch, w in zip(t, ws):
                s.text((x, xy[1]), ch, p, f, "l" + anchor[1]); x += w
            return
        s.put(s.mask(lambda d: d.text(xy, t, fill=1, font=f, anchor=anchor)), p)
    def save(s):
        Image.fromarray(RGB[s.a]).save(os.environ.get("OUT_RAW", "out.png"))

def figure(c, x, y, h, p=K, arm=0):
    """Tiny standing statue/figure, feet at (x, y), height h."""
    c.circ(x, y - h + h * 0.13, max(1, h * 0.13), p)
    c.poly([(x - h * .17, y - h * .72), (x + h * .17, y - h * .72), (x + h * .2, y), (x - h * .2, y)], p)
    if arm: c.line([(x, y - h * .65), (x + arm * h * .35, y - h * .85)], p)

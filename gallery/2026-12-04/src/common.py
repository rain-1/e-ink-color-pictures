"""Shared helpers for the 2026-12-04 generators (Rilke day).

Everything is composed at the panel's native 400x600 in pure palette colours, so
render.py can be run with --dither none. Vector art is drawn on a 3x RGBA layer and
reduced with a hard alpha threshold (crisp edges, no speckle); tone is made with a
Bayer screen between two palette colours inside the generator.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, S = 400, 600, 3
K = (0, 0, 0); Wh = (255, 255, 255); R = (0xE0, 0x1B, 0x24)
Y = (0xF5, 0xD4, 0x00); B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)
PAL = np.array([K, Wh, R, Y, B, G], dtype=np.float32)

_b2 = np.array([[0, 2], [3, 1]])
def _bayer(n):
    m = _b2
    while m.shape[0] < n:
        m = np.block([[4 * m, 4 * m + 2], [4 * m + 3, 4 * m + 1]])
    return (m + 0.5) / m.size
BAYER = np.tile(_bayer(8), (H // 8 + 1, W // 8 + 1))[:H, :W]

def nearest(a):
    a = np.asarray(a, dtype=np.float32)
    d = ((a[..., None, :] - PAL) ** 2).sum(-1)
    return PAL[d.argmin(-1)].astype(np.uint8)

def ramp(t, stops, thr=None):
    """t: HxW float. stops: [(pos, colour), ...] ascending. Bayer-screened ramp."""
    thr = BAYER if thr is None else thr
    out = np.zeros(t.shape + (3,), np.uint8)
    out[:] = stops[0][1]
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        f = (t - p0) / (p1 - p0)
        seg = (t >= p0)
        out[seg & (f <= thr)] = c0
        out[seg & (f > thr)] = c1
    out[t >= stops[-1][0]] = stops[-1][1]
    return out

def layer():
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def flatten(base, lay):
    """Composite a 3x RGBA layer onto a 400x600 palette array: per-pixel majority
    vote over each 3x3 block, so edges stay hard and no in-between colours appear."""
    a = np.asarray(lay)
    op = a[..., 3] >= 128
    d = ((a[..., None, :3].astype(np.float32) - PAL) ** 2).sum(-1).argmin(-1)
    counts = np.stack([((d == i) & op).reshape(H, S, W, S).sum((1, 3)) for i in range(6)], -1)
    cover = op.reshape(H, S, W, S).sum((1, 3))
    m = cover * 2 > S * S
    base = base.copy()
    base[m] = PAL[counts.argmax(-1)].astype(np.uint8)[m]
    return base

def P(*pts):
    """scale points (final px) to layer px"""
    return [(x * S, y * S) for x, y in pts]

def font(name, size):
    paths = {
        "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "serif-i": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
        "serif-b": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    }
    return ImageFont.truetype(paths[name], size)

def text_native(arr, xy, s, f, fill, anchor="la"):
    """1-bit text straight onto the native-res array (no antialias)."""
    im = Image.new("1", (W, H), 0)
    d = ImageDraw.Draw(im); d.fontmode = "1"
    d.text(xy, s, font=f, fill=1, anchor=anchor)
    arr[np.asarray(im)] = fill
    return arr

def save(arr):
    Image.fromarray(arr.astype(np.uint8), "RGB").save(os.environ.get("OUT_RAW", "out.png"))

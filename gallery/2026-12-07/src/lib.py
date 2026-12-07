# Shared helpers for 2026-12-07 (Bernini day): palette, supersampled canvas, fonts, noise, the bee.
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

K, W, R, Y, B, G = (0, 0, 0), (255, 255, 255), (0xE0, 0x1B, 0x24), (0xF5, 0xD4, 0x00), (0x12, 0x3D, 0xB0), (0x1E, 0x9B, 0x3C)
S = 3                      # supersample factor: draw in 400x600 units, rasterise at 1200x1800
WW, HH = 400, 600
FD = "/usr/share/fonts/truetype/"
def font(size, kind="serif"):
    f = {"serif": "liberation/LiberationSerif-Regular.ttf", "bold": "liberation/LiberationSerif-Bold.ttf",
         "italic": "liberation/LiberationSerif-Italic.ttf"}[kind]
    return ImageFont.truetype(FD + f, int(size * S))

class Canvas:
    """ImageDraw wrapper that takes coordinates in 400x600 units."""
    def __init__(self, bg=W):
        self.im = Image.new("RGB", (WW * S, HH * S), bg); self.d = ImageDraw.Draw(self.im)
    def _p(self, pts): return [(x * S, y * S) for x, y in pts]
    def poly(self, pts, fill=None, outline=None, w=1): 
        self.d.polygon(self._p(pts), fill=fill)
        if outline: self.line(list(pts) + [pts[0]], outline, w)
    def line(self, pts, fill=K, w=1): self.d.line(self._p(pts), fill=fill, width=max(1, round(w * S)), joint="curve")
    def circle(self, x, y, r, fill=None, outline=None, w=1):
        self.ellipse(x, y, r, r, fill, outline, w)
    def ellipse(self, x, y, a, b, fill=None, outline=None, w=1):
        self.d.ellipse([(x - a) * S, (y - b) * S, (x + a) * S, (y + b) * S], fill=fill, outline=outline, width=max(1, round(w * S)))
    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=1):
        self.d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=outline, width=max(1, round(w * S)))
    def text(self, x, y, s, size=12, fill=K, kind="serif", anchor="mm", spacing=0):
        f = font(size, kind)
        if spacing:
            widths = [self.d.textlength(ch, font=f) + spacing * S for ch in s]; tot = sum(widths) - spacing * S
            cx = x * S - tot / 2
            for ch, wd in zip(s, widths):
                self.d.text((cx, y * S), ch, font=f, fill=fill, anchor="lm"); cx += wd
        else:
            self.d.text((x * S, y * S), s, font=f, fill=fill, anchor=anchor)
    def save(self, vote=True):
        """vote=True: snap to palette at 3x, then downsample by weighted majority (ink beats paper),
        so hairlines stay pure colour instead of turning into grey->green mush."""
        out = os.environ.get("OUT_RAW", "out_raw.png")
        if not vote: self.im.save(out); return
        save_vote(np.asarray(self.im), out)

def rot(pts, ang, cx, cy):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]

def ell(a, b, n=24, ox=0, oy=0):
    return [(ox + a * math.cos(2 * math.pi * i / n), oy + b * math.sin(2 * math.pi * i / n)) for i in range(n)]

def bee(c, cx, cy, s, ang=0.0, body=Y, stripe=K, wing=W, line=K):
    """A Barberini bee seen from above, head towards -y before rotation; s = body length in units."""
    P = lambda pts: rot(pts, ang, cx, cy)
    lw = max(0.35, s / 28)
    for sx in (-1, 1):   # wings: fore and hind
        fw = [(sx * (0.08 + 0.55 * t) * s + 0, (-0.12 - 0.30 * math.sin(math.pi * t) * 0.9 + 0.38 * t) * s) for t in [i / 10 for i in range(11)]]
        fw += [(sx * (0.08 + 0.55 * t) * s, (-0.02 + 0.52 * t - 0.10 * math.sin(math.pi * t)) * s) for t in [i / 10 for i in range(10, -1, -1)]]
        c.poly(P(fw), fill=wing, outline=line, w=lw)
        for t in (0.35, 0.6):
            c.line(P([(sx * 0.10 * s, -0.06 * s), (sx * (0.1 + 0.5 * t) * s, (0.1 + 0.3 * t) * s)]), line, lw * 0.7)
        for k, yy in enumerate((-0.30, -0.18, -0.06)):   # legs
            c.line(P([(sx * 0.08 * s, yy * s), (sx * 0.24 * s, (yy - 0.07 + 0.1 * k) * s), (sx * 0.30 * s, (yy + 0.02 + 0.1 * k) * s)]), line, lw)
        c.line(P([(sx * 0.04 * s, -0.46 * s), (sx * 0.12 * s, -0.58 * s), (sx * 0.20 * s, -0.60 * s)]), line, lw)  # antennae
    c.poly(P(ell(0.17 * s, 0.30 * s, 28, 0, 0.18 * s)), fill=body, outline=line, w=lw)      # abdomen
    for yy in (0.08, 0.20, 0.32):
        hw = 0.17 * s * math.sqrt(max(0, 1 - ((yy - 0.18) / 0.30) ** 2))
        c.poly(P([(-hw, yy * s - 0.025 * s), (hw, yy * s - 0.025 * s), (hw, yy * s + 0.03 * s), (-hw, yy * s + 0.03 * s)]), fill=stripe)
    c.poly(P(ell(0.14 * s, 0.14 * s, 20, 0, -0.20 * s)), fill=body, outline=line, w=lw)     # thorax
    c.poly(P(ell(0.10 * s, 0.09 * s, 16, 0, -0.40 * s)), fill=stripe)                       # head

def vnoise(shape, cell, rng, octaves=4, gain=0.5):
    """Smooth value noise in [0,1] via bicubic upsampling of random grids."""
    h, w = shape; out = np.zeros(shape, np.float32); amp = 1; tot = 0
    for o in range(octaves):
        cs = max(2, cell / 2 ** o)
        g = rng.random((int(h / cs) + 3, int(w / cs) + 3)).astype(np.float32)
        im = Image.fromarray(g).resize((int(g.shape[1] * cs), int(g.shape[0] * cs)), Image.BICUBIC)
        out += amp * np.asarray(im)[:h, :w]; tot += amp; amp *= gain
    return out / tot

def blur(a, r):
    from PIL import ImageFilter
    lo, hi = float(a.min()), float(a.max()); sc = (hi - lo) or 1.0     # PIL can't blur float images: go via 16 levels of 8-bit
    b = Image.fromarray(((a - lo) / sc * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))
    return np.asarray(b).astype(np.float32) / 255 * sc + lo

PALV = np.array([K, W, R, Y, B, G], np.float32)
def save_vote(a, out, weights=(1.7, 0.7, 1.0, 0.85, 1.2, 1.0)):
    h, w, _ = a.shape
    idx = ((a.reshape(-1, 1, 3).astype(np.float32) - PALV[None]) ** 2).sum(-1).argmin(1).reshape(h, w)
    blocks = idx.reshape(h // S, S, w // S, S).transpose(0, 2, 1, 3).reshape(h // S, w // S, S * S)
    score = np.stack([(blocks == i).sum(-1) * weights[i] for i in range(6)], -1)
    Image.fromarray(PALV[score.argmax(-1)].astype(np.uint8)).save(out)

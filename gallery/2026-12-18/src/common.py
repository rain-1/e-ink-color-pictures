"""Shared helpers for 2026-12-09. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = 3
W, H = 400 * S, 600 * S
K = (0, 0, 0); WH = (255, 255, 255); R = (0xE0, 0x1B, 0x24)
Y = (0xF5, 0xD4, 0x00); B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)

def mix(a, b, t):
    return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3))

def vgrad(stops):
    """stops: [(y in 0..1, colour)] -> full-canvas vertical gradient image."""
    ys = np.linspace(0, 1, H)
    out = np.zeros((H, 3), dtype=np.float32)
    for c in range(3):
        out[:, c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])
    return Image.fromarray(np.repeat(out[:, None, :], W, 1).astype(np.uint8), "RGB")

class C:
    def __init__(s, bg):
        s.im = bg if isinstance(bg, Image.Image) else Image.new("RGB", (W, H), bg)
        s.d = ImageDraw.Draw(s.im)
    def line(s, pts, col, w=1.0):
        s.d.line([(x * S, y * S) for x, y in pts], fill=col, width=max(1, round(w * S)), joint="curve")
    def poly(s, pts, col, outline=None, ow=0.5):
        p = [(x * S, y * S) for x, y in pts]
        s.d.polygon(p, fill=col)
        if outline: s.d.line(p + [p[0]], fill=outline, width=max(1, round(ow * S)))
    def circ(s, x, y, r, col, outline=None, ow=0.5):
        s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=col,
                    outline=outline, width=max(1, round(ow * S)) if outline else 0)
    def ell(s, x, y, rx, ry, ang, col, outline=None, ow=0.5, n=28):
        ca, sa = math.cos(ang), math.sin(ang)
        pts = []
        for i in range(n):
            t = 2 * math.pi * i / n
            px, py = rx * math.cos(t), ry * math.sin(t)
            pts.append((x + px * ca - py * sa, y + px * sa + py * ca))
        s.poly(pts, col, outline, ow)
    def taper(s, pts, w0, w1, col):
        """tapered stroke along pts"""
        n = len(pts)
        for i in range(n - 1):
            w = w0 + (w1 - w0) * i / max(1, n - 2)
            s.line([pts[i], pts[i + 1]], col, w)
            s.circ(pts[i + 1][0], pts[i + 1][1], w / 2, col)
    def text(s, x, y, t, size, col, font="DejaVuSerif.ttf", anchor="mm", spacing=0):
        f = ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{font}", int(size * S))
        if spacing:
            widths = [s.d.textlength(ch, font=f) + spacing * S for ch in t]
            x0 = x * S - sum(widths) / 2
            for ch, wd in zip(t, widths):
                s.d.text((x0, y * S), ch, font=f, fill=col, anchor="lm"); x0 += wd
        else:
            s.d.text((x * S, y * S), t, font=f, fill=col, anchor=anchor)
    def snail(s, x, y, size, shell, body, line, flip=1, lw=0.9):
        """the day's motif: a small snail - a line that went for a walk and curled up"""
        f = flip
        s.poly([(x - f * size * 1.2, y), (x + f * size * 1.5, y), (x + f * size * 1.75, y - size * 0.75),
                (x + f * size * 1.35, y - size * 0.55), (x + f * size * 0.9, y - size * 0.3), (x - f * size * 0.9, y - size * 0.3)], body, line, lw * 0.7)
        for dx in (1.5, 1.85):
            s.line([(x + f * size * 1.6, y - size * 0.7), (x + f * size * dx, y - size * 1.3)], line, lw * 0.7)
            s.circ(x + f * size * dx, y - size * 1.3, lw * 0.8, line)
        s.circ(x, y - size * 0.75, size * 0.82, shell, line, lw)
        pts = []
        for i in range(60):
            t = i / 59; a = t * 4.6 * math.pi; r = size * 0.7 * (1 - t)
            pts.append((x + f * r * math.cos(a), y - size * 0.75 + r * math.sin(a)))
        s.line(pts, line, lw)
    def wrect(s, x0, y0, x1, y1, col, outline=None, ow=0.5, j=0.8, seed=0):
        """hand-wobbled rectangle"""
        rr = random.Random(int(x0 * 7 + y0 * 131 + seed))
        q = lambda x, y: (x + rr.uniform(-j, j), y + rr.uniform(-j, j))
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        s.poly([q(x0, y0), q(mx, y0), q(x1, y0), q(x1, my), q(x1, y1), q(mx, y1), q(x0, y1), q(x0, my)], col, outline, ow)
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

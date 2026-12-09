"""Shared helpers for 2026-12-31. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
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
    def hourglass(s, x, y, h, frame, glass, sand, ang=0.0):
        """the day's motif: a small hourglass, nearly run out"""
        ca, sa = math.cos(ang), math.sin(ang); w = h * 0.3
        def P(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
        s.poly([P(-w, -h / 2), P(w, -h / 2), P(w * 0.12, 0), P(w, h / 2), P(-w, h / 2), P(-w * 0.12, 0)], glass, frame, max(0.5, h * 0.03))
        s.poly([P(-w * 0.35, -h * 0.14), P(w * 0.35, -h * 0.14), P(0, 0)], sand)
        s.poly([P(-w * 0.85, h * 0.43), P(w * 0.85, h * 0.43), P(w * 0.45, h * 0.22), P(0, h * 0.12), P(-w * 0.45, h * 0.22)], sand)
        s.line([P(0, 0), P(0, h * 0.2)], sand, max(0.4, h * 0.02))
        for v in (-h / 2, h / 2): s.line([P(-w * 1.25, v), P(w * 1.25, v)], frame, max(1.0, h * 0.09))
        for u in (-w * 1.1, w * 1.1): s.line([P(u, -h / 2), P(u, h / 2)], frame, max(0.5, h * 0.035))
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))


def polar(cx, cy, r, a): return (cx + r * math.cos(a), cy + r * math.sin(a))
def ring_seg(cx, cy, r0, r1, a0, a1, n=8):
    return [polar(cx, cy, r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [polar(cx, cy, r0, a1 - (a1 - a0) * i / n) for i in range(n + 1)]

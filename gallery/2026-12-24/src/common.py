"""Shared helpers for 2026-12-24. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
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

def lerp(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
def bez(p0, p1, p2, n=16):
    return [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]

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
    def rect(s, x0, y0, x1, y1, col, outline=None, ow=0.5):
        s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, outline, ow)
    def star(s, x, y, r, col, outline=None, ow=0.4, n=8, inner=0.45, rot=0.0, folds=None):
        """n-point star; with folds=colour it becomes the day-24 motif, a folded paper star"""
        pts = []
        for i in range(2 * n):
            a = rot - math.pi / 2 + math.pi * i / n
            rr = r if i % 2 == 0 else r * inner
            pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
        s.poly(pts, col, outline, ow)
        if folds:
            for i in range(0, 2 * n, 2):
                s.poly([(x, y), pts[i], pts[i + 1]], folds)
                s.line([(x, y), pts[i]], outline or folds, ow)
            if outline: s.line(pts + [pts[0]], outline, ow)
    def robin(s, x, y, sz, flip=1, line=K):
        """the day-25 motif: a small robin, x,y = feet, sz = body length"""
        BRN = mix(mix(R, Y, 0.4), K, 0.55); OR = mix(R, Y, 0.3)
        P = lambda u, v: (x + flip * u * sz, y - v * sz)
        s.line([P(-0.05, 0.2), P(-0.08, 0)], line, max(0.5, sz * 0.04)); s.line([P(0.08, 0.2), P(0.1, 0)], line, max(0.5, sz * 0.04))
        s.poly([P(-0.3, 0.45), P(-0.75, 0.3), P(-0.7, 0.42), P(-0.3, 0.62)], BRN, line, 0.4)          # tail
        s.ell(*P(0, 0.48), sz * 0.4, sz * 0.33, -0.25 * flip, BRN, line, 0.5)                       # body
        s.ell(*P(0.08, 0.36), sz * 0.27, sz * 0.2, -0.2 * flip, WH)                                # belly
        s.ell(*P(0.2, 0.58), sz * 0.22, sz * 0.2, 0, OR)                                           # breast
        s.circ(*P(0.26, 0.8), sz * 0.2, BRN, line, 0.5)                                            # head
        s.ell(*P(0.32, 0.74), sz * 0.13, sz * 0.12, 0, OR)
        s.poly([P(-0.28, 0.6), P(0.06, 0.62), P(-0.1, 0.4), P(-0.5, 0.4)], mix(BRN, K, 0.35), line, 0.35)  # wing
        s.poly([P(0.43, 0.84), P(0.62, 0.78), P(0.43, 0.75)], K)                                    # beak
        s.circ(*P(0.3, 0.85), max(0.6, sz * 0.045), K); s.circ(*P(0.31, 0.86), max(0.25, sz * 0.015), WH)
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

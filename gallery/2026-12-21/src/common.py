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
    def pappus(s, x, y, size, line, seed, ang=0.0, n=26):
        """the day's motif: one drifting seed with its parachute"""
        ca, sa = math.cos(ang), math.sin(ang)
        def rot(dx, dy): return (x + dx * ca - dy * sa, y + dx * sa + dy * ca)
        top = rot(0, -size * 0.9)
        s.line([rot(0, 0), top], line, max(0.45, size * 0.035))
        for i in range(n):
            a = -math.pi * (0.04 + 0.92 * i / (n - 1))
            L = size * (0.55 + 0.08 * math.sin(i * 2.4))
            ex, ey = L * math.cos(a), -size * 0.9 + L * math.sin(a) * 0.75
            mx, my = ex * 0.5, -size * 0.9 + (ey + size * 0.9) * 0.35
            s.line([top, rot(mx, my), rot(ex, ey)], line, 0.4)
            s.circ(*rot(ex, ey), 0.55, line)
        s.ell(*rot(0, size * 0.16), size * 0.07, size * 0.2, ang, seed)
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

# ---- additions for 2026-12-20
def smooth(pts, n=8):
    """Catmull-Rom through pts"""
    if len(pts) < 3: return list(pts)
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    out.append(tuple(pts[-1]))
    return out

def blob(x, y, rx, ry, rnd, wob=0.15, n=36, ang=0.0):
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    ca, sa = math.cos(ang), math.sin(ang)
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + wob * (math.sin(2 * t + ph[0]) * 0.5 + math.sin(3 * t + ph[1]) * 0.3 + math.sin(5 * t + ph[2]) * 0.2)
        px, py = rx * k * math.cos(t), ry * k * math.sin(t)
        out.append((x + px * ca - py * sa, y + px * sa + py * ca))
    return out

def vole(c, x, y, sc=1.0, d=1, fur=None, line=K, curled=False):
    """the day's motif: one small vole. d=+1 faces right."""
    fur = fur or mix(mix(R, Y, 0.5), K, 0.45)
    P = lambda u, v: (x + d * u * sc, y + v * sc)
    if curled:
        c.circ(x, y, 6.5 * sc, fur, line, 0.5)
        c.line(smooth([P(-5, 3), P(-2, 6.4), P(3, 5.5), P(5.5, 2)]), mix(R, WH, 0.55), 0.8 * sc)
        c.circ(*P(2.5, -1), 2.0 * sc, mix(fur, WH, 0.25), line, 0.4)
        c.line([P(0, 1.5), P(2.4, 2.2)], line, 0.5)
        return
    c.line(smooth([P(-8, 1), P(-12, 2.5), P(-15, 0.5)]), mix(R, WH, 0.5), 0.9 * sc)
    c.ell(*P(0, 0), 8.5 * sc, 5.2 * sc, 0, fur, line, 0.5)
    c.ell(*P(6.5, -0.5), 4.6 * sc, 3.8 * sc, 0, fur, line, 0.5)
    c.circ(*P(4.6, -3.8), 1.9 * sc, mix(R, WH, 0.5), line, 0.4)
    c.circ(*P(8, -1.2), 0.9 * sc, K); c.circ(*P(10.8, 0.4), 0.8 * sc, mix(R, WH, 0.3))
    for u in (-4, 3): c.line([P(u, 4.5), P(u + 1.5, 6)], line, 0.7 * sc)
    for v in (-1, 1): c.line([P(10.5, 0.5), P(14, 0.5 + v * 1.6)], line, 0.3)

# ---- addition for 2026-12-21
def lantern(c, x, y, s=1.0, glow=None, frame=K):
    """the day's motif: one small storm lantern, lit. (x, y) is the middle of the glass."""
    if glow: c.circ(x, y, 9 * s, glow)
    c.line([(x - 3 * s, y - 5.5 * s), (x - 3.4 * s, y - 9 * s), (x, y - 11 * s), (x + 3.4 * s, y - 9 * s), (x + 3 * s, y - 5.5 * s)], frame, max(0.5, 0.6 * s))
    c.poly([(x - 3.6 * s, y - 4 * s), (x + 3.6 * s, y - 4 * s), (x + 3.6 * s, y + 4 * s), (x - 3.6 * s, y + 4 * s)], Y, frame, max(0.5, 0.7 * s))
    c.poly([(x - 4.4 * s, y - 4 * s), (x - 2 * s, y - 6.6 * s), (x + 2 * s, y - 6.6 * s), (x + 4.4 * s, y - 4 * s)], frame)
    c.poly([(x - 4.4 * s, y + 4 * s), (x + 4.4 * s, y + 4 * s), (x + 3.4 * s, y + 5.8 * s), (x - 3.4 * s, y + 5.8 * s)], frame)
    c.ell(x, y + 0.4 * s, 1.3 * s, 2.5 * s, 0, WH); c.line([(x, y - 4 * s), (x, y + 4 * s)], frame, 0.35)

def person(c, x, y, h, coat=K, hat=None, skin=K, arm=0.0, scarf=None, line=None):
    """small standing figure, feet at (x, y), height h. arm: -1 left raised .. +1 right raised"""
    w = h * 0.2
    for sx in (-1, 1): c.line([(x + sx * w * 0.45, y - h * 0.42), (x + sx * w * 0.55, y)], K, max(0.9, h * 0.075))
    c.poly([(x - w * 0.75, y - h * 0.8), (x + w * 0.75, y - h * 0.8), (x + w * 1.05, y - h * 0.3), (x - w * 1.05, y - h * 0.3)], coat, line, 0.5)
    for sx in (-1, 1):
        up = arm * sx > 0
        c.line([(x + sx * w * 0.75, y - h * 0.76), (x + sx * w * 1.5, y - h * (0.98 if up else 0.5))], coat, max(0.9, h * 0.07))
    c.circ(x, y - h * 0.9, h * 0.1, skin, line, 0.4)
    if hat: c.poly([(x - h * 0.11, y - h * 0.94), (x, y - h * 1.1), (x + h * 0.11, y - h * 0.94)], hat)
    if scarf: c.line([(x - w * 0.6, y - h * 0.8), (x + w * 0.6, y - h * 0.8)], scarf, max(0.9, h * 0.06))

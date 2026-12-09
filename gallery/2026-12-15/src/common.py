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

def balloon(c, x, y, r, col=R, string=K, hi=WH, sway=1.0):
    """the day's motif: one red balloon that got away"""
    pts = [(x + sway * r * 0.35 * math.sin(t * 5), y + r * 1.15 + r * 3.2 * t) for t in [i / 14 for i in range(15)]]
    c.line(pts, string, max(0.5, r * 0.06))
    c.poly([(x - r * 0.18, y + r * 1.28), (x, y + r * 1.0), (x + r * 0.18, y + r * 1.28)], col)
    c.ell(x, y, r * 0.86, r * 1.08, 0, col, string, 0.5)
    c.ell(x - r * 0.32, y - r * 0.42, r * 0.18, r * 0.3, 0.5, hi)
C.balloon = balloon

def truss(c, A, Bp, col, w=0.6, cw=None, x=True, post=True):
    """lattice between two polylines of equal length: chords, posts, crossed diagonals"""
    c.line(A, col, cw or w * 1.6); c.line(Bp, col, cw or w * 1.6)
    for i in range(len(A)):
        if post: c.line([A[i], Bp[i]], col, w)
        if x and i + 1 < len(A):
            c.line([A[i], Bp[i + 1]], col, w); c.line([Bp[i], A[i + 1]], col, w)
C.truss = truss

_TZ = [0, 20, 40, 57, 80, 100, 115, 135, 160, 200, 240, 276]
_TW = [62.5, 50, 39.5, 33, 26.5, 22, 19.5, 15.5, 12, 8.5, 6.3, 5]
def tw(z): return float(np.interp(z, _TZ, _TW))                       # outer half-width of a 300 m lattice tower
def tl(z): return float(np.interp(z, [0, 57, 115, 135], [26, 15, 10.5, 15.5]))   # width of one leg
def ti(z): return max(0.0, tw(z) - tl(z))                               # inner edge of a leg

def tower(c, cx, by, k, col, w=0.6, node=None, deck=None):
    """elevation of the tower: cx = axis, by = ground line, k = units per metre"""
    P = lambda x, z: (cx + x * k, by - z * k)
    deck = deck or col
    zs = [0.0]
    while zs[-1] < 133: zs.append(min(135.0, zs[-1] + max(5.0, tl(zs[-1]) * 0.62)))
    for s in (-1, 1):
        c.truss([P(s * tw(z), z) for z in zs], [P(s * ti(z), z) for z in zs], col, w)
        mid = [P(s * (tw(z) + ti(z)) / 2, z) for z in zs if z < 118]; c.line(mid, col, w * 0.7)
    zu = [135.0]
    while zu[-1] < 274: zu.append(min(276.0, zu[-1] + max(4.0, tw(zu[-1]) * 1.15)))
    c.truss([P(-tw(z), z) for z in zu], [P(tw(z), z) for z in zu], col, w); c.line([P(0, 118), P(0, 276)], col, w * 0.7)
    az = lambda t: 10 + 43 * math.sqrt(max(0.0, 1 - t * t))
    for off in (0, 4.5):                                               # the arch under the first platform
        arc = [P(t * (ti(az(t)) + off * abs(t)), az(t) - off * (1 - abs(t))) for t in [i / 24 - 1 for i in range(49)]]
        c.line(arc, col, w * 1.3)
    for t in [i / 12 - 1 for i in range(25)]:
        z = az(t); c.line([P(t * ti(z), z), P(t * (ti(z) + 4.5 * abs(t)), z - 4.5 * (1 - abs(t)))], col, w * 0.7)
    for z0, z1, ov in ((57, 63, 5), (115, 120, 3.5), (276, 283, 3.5)):  # platforms
        c.poly([P(-tw(z0) - ov, z0), P(tw(z0) + ov, z0), P(tw(z0) + ov, z1), P(-tw(z0) - ov, z1)], deck)
        n = int((tw(z0) + ov) * 2 / 3)
        for i in range(n + 1):
            x = -tw(z0) - ov + (tw(z0) + ov) * 2 * i / n; c.line([P(x, z1), P(x, z1 + 2.2)], col, w * 0.6)
        c.line([P(-tw(z0) - ov, z1 + 2.2), P(tw(z0) + ov, z1 + 2.2)], col, w * 0.7)
    c.truss([P(-4.5, 283), P(-3.2, 292), P(-2, 297)], [P(4.5, 283), P(3.2, 292), P(2, 297)], col, w)     # campanile
    c.poly([P(-2.6, 297)] + [P(2.6 * math.cos(a), 297 + 3.4 * math.sin(a)) for a in [math.pi - i * math.pi / 8 for i in range(9)]], deck)
    c.line([P(0, 300), P(0, 312)], col, w)
    if node:
        for s in (-1, 1):
            for z in zs: c.circ(*P(s * tw(z), z), w * 0.9, node)
        for z in zu: c.circ(*P(-tw(z), z), w * 0.8, node); c.circ(*P(tw(z), z), w * 0.8, node)
C.tower = tower

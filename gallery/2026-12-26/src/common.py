"""Shared helpers for 2026-12-26. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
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
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))


BRN = mix(mix(R, Y, 0.45), K, 0.55); BUFF = mix(mix(Y, R, 0.3), WH, 0.55); ORG = mix(Y, R, 0.45)
GREY = mix(K, WH, 0.55); ICE = mix(B, WH, 0.6); DKB = mix(B, K, 0.55); DKG = mix(G, K, 0.5); OLV = mix(G, Y, 0.45)

def bird(c, x, y, sc=1.0, ang=0.0, flip=1, back=BRN, belly=WH, breast=None, head=None, cap=None, cheek=None,
         mask=None, bib=None, brow=None, wing=None, bar=None, wedge=None, tail=None, tl=11, tup=0.0, tailtip=None,
         vent=None, beak=K, bk=4.0, bkw=2.4, crest=0, legs=K, legl=6, hd=(8.5, -6.5), hr=5.0, plump=1.0,
         extras=None, ol=K, eye=K):
    """A perching bird in side view. Local frame: u towards the bill, v down; body is 20 long."""
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + flip * (u * ca - v * sa) * sc, y + (u * sa + v * ca) * sc)
    cb, sb = math.cos(-0.3), math.sin(-0.3)
    def Pb(u, v): return P(u * cb - v * sb, u * sb + v * cb)
    def E(f, u, v, rx, ry, col, outline=None, n=26, a0=0.0, a1=2 * math.pi):
        c.poly([f(u + rx * math.cos(a0 + (a1 - a0) * i / n), v + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], col, outline, 0.55)
    lw = max(0.6, 0.45 * sc)
    def leg(u):
        if not legs: return
        c.line([P(u, 5), P(u + 0.8, 6 + legl)], legs, lw)
        c.line([P(u - 2.2, 6.6 + legl), P(u + 0.8, 6 + legl), P(u + 3.6, 6.7 + legl)], legs, lw)
    leg(2.0)
    # tail
    tc = tail or mix(back, K, 0.35)
    bx, by = -8.0, 0.8; dx, dy = -math.cos(tup), -math.sin(tup); nx, ny = -dy, dx
    T = lambda t, w: (bx + dx * tl * t + nx * w, by + dy * tl * t + ny * w)
    c.poly([P(*T(-0.2, -2.0)), P(*T(1, -2.6)), P(*T(0.93, 0)), P(*T(1, 2.6)), P(*T(-0.2, 2.0))], tc, ol, 0.55)
    if tailtip: c.poly([P(*T(0.78, -2.4)), P(*T(1, -2.6)), P(*T(0.93, 0)), P(*T(1, 2.6)), P(*T(0.78, 2.4))], tailtip, ol, 0.4)
    c.line([P(*T(0, 0)), P(*T(0.9, 0))], mix(tc, K, 0.5), 0.4)
    if vent: E(Pb, -6.5, 3.2, 3.2, 2.2, vent)
    # body
    E(Pb, 0, 0, 10, 7 * plump, back, ol)
    E(Pb, 0.6, 2.1 * plump, 8.6, 4.5 * plump, belly)
    if breast: E(Pb, 4.6, 0.9, 4.9, 5.0 * plump, breast)
    leg(-1.5)
    # head
    hx, hy = hd
    E(P, hx, hy, hr, hr, head or back)
    if breast: E(P, hx + 1.6, hy + 1.9, hr * 0.66, hr * 0.6, breast)
    if cap: E(P, hx, hy - 0.6, hr, hr * 0.88, cap, a0=math.pi * 0.98, a1=math.pi * 2.02)
    if cheek: E(P, hx + 0.6, hy + 1.5, hr * 0.72, hr * 0.5, cheek)
    if crest: c.poly([P(hx + 1, hy - hr * 0.9), P(hx - hr - crest, hy - hr - crest * 0.35), P(hx - hr * 0.95, hy - 1.5)], head or back, ol, 0.55)
    if bib: E(P, hx + 3.0, hy + 3.5, 2.0, 1.7, bib)
    c.line([P(hx + hr * math.cos(a), hy + hr * math.sin(a)) for a in [i * math.pi / 14 for i in range(29)]], ol, 0.55)
    if crest: E(P, hx - 1.5, hy - 2.6, 3.2, 2.2, head or back)
    if mask: c.poly([P(hx + hr - 0.3, hy - 0.9), P(hx + 1.5, hy - 2.2), P(hx - hr * 0.85, hy - 2.9), P(hx - hr * 0.6, hy - 0.9), P(hx + 1.5, hy + 0.4), P(hx + hr - 0.3, hy + 0.6)], mask)
    if brow: c.line([P(hx + 3.8, hy - 2.0), P(hx + 1, hy - 2.9), P(hx - 3.6, hy - 2.4)], brow, max(0.7, 0.8 * sc))
    c.poly([P(hx + hr - 0.6, hy - bkw / 2), P(hx + hr + bk, hy + 0.5), P(hx + hr - 0.6, hy + bkw / 2 + 0.3)], beak, ol, 0.45)
    ex, ey = P(hx + 1.9, hy - 0.9)
    if eye:
        c.circ(ex, ey, 1.05 * sc, eye)
        c.circ(ex - 0.3 * sc, ey - 0.35 * sc, 0.38 * sc, WH)
    # wing
    wc = wing or mix(back, K, 0.3)
    c.poly([Pb(*p) for p in ((5, -3.2), (1, -5.3), (-4, -4.7), (-9, -2), (-13.5, 1.8), (-7, 2.7), (-1, 3.4), (3.5, 1.8))], wc, ol, 0.55)
    if wedge: c.poly([Pb(-4.5, -1.2), Pb(-9, -1.6), Pb(-13.2, 1.7), Pb(-7, 2.4)], wedge)
    fl = mix(wc, K, 0.55) if sum(wc) > 150 else mix(wc, WH, 0.45)
    for a, b in (((2.5, -1.6), (-12.6, 1.5)), ((1.5, 0.6), (-9.5, 2.1)), ((-3, -2.6), (-11, 0.6))): c.line([Pb(*a), Pb(*b)], fl, 0.4)
    if bar: c.line([Pb(-0.5, -4.7), Pb(-1.8, -1), Pb(-1.6, 3.0)], bar, max(0.9, 1.1 * sc))
    if extras: extras(P, Pb, E)
    return P

def perch(c, px, py, sc=1.0, legl=6, **kw):
    """bird standing with its feet at (px, py)"""
    return bird(c, px, py - (6.6 + legl) * sc, sc, legl=legl, **kw)

def wren(c, px, py, sc=1.2, flip=1):
    """the day's motif: the wren, tail cocked"""
    def ex(P, Pb, E):
        for u in (-7, -4.5, -2, 0.5): c.line([Pb(u, -3.2), Pb(u - 1.2, 1.8)], K, 0.45)
        for t in (0.35, 0.6, 0.85): c.line([P(-8 - 9.5 * t * 0.32 - 2, 0.8 - 9.5 * t * 0.95 - 0.5), P(-8 - 9.5 * t * 0.32 + 2, 0.8 - 9.5 * t * 0.95 + 0.6)], K, 0.4)
    return perch(c, px, py, sc, flip=flip, back=BRN, belly=BUFF, brow=mix(BUFF, WH, 0.5), tl=9.5, tup=1.25, bk=4.5, bkw=1.6,
                 legl=4, plump=1.05, wing=mix(BRN, R, 0.15), beak=mix(BRN, K, 0.5), legs=mix(BRN, R, 0.3), extras=ex)

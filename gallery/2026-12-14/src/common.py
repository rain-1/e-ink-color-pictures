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

def flag(c, x, y, h, col=R, pole=K, d=1, wave=0.0):
    """the day's motif: a small marker pennant on a bamboo pole"""
    c.line([(x, y), (x + wave * h * 0.1, y - h)], pole, max(0.8, h * 0.035))
    tx, ty = x + wave * h * 0.1, y - h
    L = h * 0.42
    pts = [(tx, ty), (tx + d * L * 0.5, ty + L * 0.06), (tx + d * L, ty - L * 0.02), (tx + d * L * 0.72, ty + L * 0.2),
           (tx + d * L, ty + L * 0.42), (tx + d * L * 0.5, ty + L * 0.36), (tx, ty + L * 0.4)]
    c.poly(pts, col, pole, 0.4)
C.flag = flag

def dog(c, x, y, sc, d=-1, ph=0.0, col=K, line=K, shadow=None, lying=False):
    P = lambda u, v: (x + d * u * sc, y + v * sc)
    if shadow: c.ell(x + 7 * sc, y + 1.5 * sc, 13 * sc, 2.2 * sc, 0.12, shadow)
    if lying:
        c.ell(*P(0, -4), 9 * sc, 4.6 * sc, 0, col, line, 0.5)
        c.circ(*P(7, -4), 3.4 * sc, col, line, 0.5)
        c.poly([P(5, -7), P(6, -10.5), P(8, -7)], col, line, 0.4)
        c.line([P(-8, -3), P(-3, 0), P(4, -1)], line, 1.2 * sc)
        return
    for u0, s in ((6, 1), (5, -1), (-6, -1), (-7, 1)):
        a = 0.55 * math.sin(ph + (0 if s > 0 else math.pi) + (0 if u0 > 0 else 1.2))
        c.line([P(u0, -8), P(u0 + 3.5 * math.sin(a) - 1, -4), P(u0 + 8 * math.sin(a), 0)], line if col != WH else line, 1.7 * sc)
    c.taper([P(-8, -10), P(-11, -13), P(-11.5, -16.5), P(-9, -18), P(-7, -16)], 2.6 * sc, 1.6 * sc, line)
    c.taper([P(-8, -10), P(-11, -13), P(-11.5, -16.5), P(-9, -18)], 1.5 * sc, 0.8 * sc, col)
    c.ell(*P(0, -9.5), 9.5 * sc, 4.3 * sc, 0, col, line, 0.5)
    c.poly([P(6, -12.5), P(11, -17), P(13, -11), P(8, -7)], col, line, 0.5)
    c.circ(*P(12, -15), 3.5 * sc, col, line, 0.5)
    c.poly([P(13, -16.5), P(18, -14.2), P(13.5, -12.6)], col, line, 0.4)
    c.poly([P(10, -17.5), P(10.6, -21.5), P(12.6, -18)], col, line, 0.4)
    c.poly([P(12.2, -18), P(13.6, -21.5), P(14.6, -17)], col, line, 0.4)
    c.circ(*P(17.6, -14.2), 0.7 * sc, K)
    c.line([P(5.5, -13.4), P(4.5, -5.6)], R, 1.2 * sc)
C.dog = dog

def man(c, x, y, sc, d=-1, pole=True, shadow=None, coat=(102, 12, 16)):
    P = lambda u, v: (x + d * u * sc, y + v * sc)
    if shadow: c.ell(x + 10 * sc, y + 2 * sc, 16 * sc, 2 * sc, 0.12, shadow)
    c.line([P(-17, 0), P(17, 0), P(20, -1.6)], K, 1.1 * sc)
    c.line([P(-3, -15), P(-5, 0)], K, 3.4 * sc); c.line([P(-1, -15), P(5, -7), P(4, 0)], K, 3.4 * sc)
    c.poly([P(-5, -31), P(3, -32), P(4.5, -14), P(-5.5, -13)], coat, K, 0.5)
    c.line([P(-5, -20), P(4.5, -21)], R, 1.2 * sc)
    c.circ(*P(0, -35.5), 4.6 * sc, K); c.circ(*P(1.4, -35), 2.5 * sc, mix(R, Y, 0.6))
    c.line([P(1, -28), P(8, -21), P(12, -22)], K, 2.4 * sc)
    if pole: c.line([P(12, -30), P(13, 0)], K, 1.0 * sc)
C.man = man

def sledge(c, x, y, sc, d=-1, shadow=None):
    P = lambda u, v: (x + d * u * sc, y + v * sc)
    BR = mix(R, K, 0.55); BUFF = mix(Y, WH, 0.55); OR = mix(Y, R, 0.4)
    if shadow: c.poly([P(-48, 1), P(40, 1), P(60, 8), P(-30, 8)], shadow)
    c.line([P(-46, 0), P(38, 0), P(44, -2), P(47, -6)], K, 1.8 * sc)
    for u in (-40, -20, 0, 20, 36): c.line([P(u, 0), P(u, -7)], K, 1.2 * sc)
    c.line([P(-44, -7), P(40, -7), P(47, -6)], BR, 1.6 * sc)
    for i, u in enumerate(range(-40, 30, 14)):
        hh = 13 if i % 3 else 17
        c.poly([P(u, -7.5), P(u + 13, -7.5), P(u + 13, -7.5 - hh), P(u, -7.5 - hh)], [BUFF, OR, WH, BUFF, G, OR][i % 6], K, 0.5)
        c.line([P(u, -7.5 - hh * 0.5), P(u + 13, -7.5 - hh * 0.5)], BR, 0.5)
    c.line([P(-44, -7), P(-20, -26), P(4, -7), P(26, -22), P(40, -7)], K, 0.5)
    c.line([P(-46, 0), P(-52, -22)], K, 1.3 * sc)
C.sledge = sledge

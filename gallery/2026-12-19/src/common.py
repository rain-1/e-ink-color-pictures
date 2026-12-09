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
    def robin(s, x, y, size, line=K, flip=1):
        """the day's motif: a robin, feet at (x, y)"""
        f = flip; z = size; brown = mix(mix(R, Y, 0.4), K, 0.55)
        for dx in (-0.12, 0.12): s.line([(x + dx * z, y), (x + dx * z, y - z * 0.3)], line, max(0.5, z * 0.05))
        s.poly([(x - f * z * 0.25, y - z * 0.5), (x - f * z * 0.85, y - z * 0.42), (x - f * z * 0.8, y - z * 0.28), (x - f * z * 0.2, y - z * 0.3)], brown, line, 0.4)
        s.ell(x, y - z * 0.55, z * 0.42, z * 0.36, -0.3 * f, brown, line, 0.5)
        s.ell(x + f * z * 0.12, y - z * 0.5, z * 0.3, z * 0.27, 0, WH)
        s.ell(x + f * z * 0.16, y - z * 0.62, z * 0.27, z * 0.24, 0, R)
        s.circ(x + f * z * 0.22, y - z * 0.9, z * 0.25, brown, line, 0.5)
        s.ell(x + f * z * 0.3, y - z * 0.8, z * 0.16, z * 0.14, 0, R)
        s.circ(x + f * z * 0.28, y - z * 0.95, max(0.5, z * 0.055), K)
        s.poly([(x + f * z * 0.44, y - z * 0.95), (x + f * z * 0.68, y - z * 0.88), (x + f * z * 0.44, y - z * 0.83)], K)
    def fog(s, col, y0, y1, a0, a1):
        """blend toward col: nothing above y0, a0 at y0 rising to a1 at y1 and below (400x600 units)"""
        ys = np.arange(H) / S
        a = np.where(ys < y0, 0.0, np.interp(ys, [y0, y1], [a0, a1]))[:, None, None]
        arr = np.asarray(s.im).astype(np.float32)
        arr = arr * (1 - a) + np.array(col, dtype=np.float32) * a
        s.im = Image.fromarray(arr.astype(np.uint8), "RGB"); s.d = ImageDraw.Draw(s.im)
    def rect(s, x0, y0, x1, y1, col, outline=None, ow=0.5):
        s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, outline, ow)
    def person(s, x, y, h, kind, coat, line, flip=1, acc=None):
        """side-on Victorian figure standing at (x, y), h tall. kind: man / woman / child"""
        f = flip; acc = acc or R
        if kind == "woman":
            s.poly([(x - h * 0.26, y), (x - h * 0.1, y - h * 0.52), (x + h * 0.1, y - h * 0.52), (x + h * 0.26, y)], coat, line, 0.5)
            s.poly([(x - h * 0.17, y - h * 0.45), (x - h * 0.1, y - h * 0.76), (x + h * 0.1, y - h * 0.76), (x + h * 0.17, y - h * 0.45)], acc, line, 0.5)
            s.circ(x, y - h * 0.86, h * 0.09, mix(R, WH, 0.6), line, 0.4)
            s.poly([(x - f * h * 0.12, y - h * 0.8), (x - f * h * 0.1, y - h * 0.98), (x + f * h * 0.08, y - h * 0.99), (x + f * h * 0.15, y - h * 0.9), (x + f * h * 0.02, y - h * 0.86)], coat, line, 0.4)
        else:
            k = 0.78 if kind == "child" else 1.0
            for dx in (-0.07, 0.07): s.line([(x + dx * h, y), (x + dx * h * 0.7, y - h * 0.4)], line, h * 0.07 + 0.6); s.line([(x + dx * h, y), (x + dx * h * 0.7, y - h * 0.4)], K, h * 0.07)
            s.poly([(x - h * 0.17, y - h * 0.3), (x - h * 0.13, y - h * 0.78), (x + h * 0.13, y - h * 0.78), (x + h * 0.17, y - h * 0.3)], coat, line, 0.5)
            s.circ(x, y - h * 0.87, h * 0.085, mix(R, WH, 0.6), line, 0.4)
            s.line([(x - h * 0.12, y - h * 0.78), (x + h * 0.12, y - h * 0.78)], acc, h * 0.06)
            s.line([(x - f * h * 0.08, y - h * 0.78), (x - f * h * 0.2, y - h * 0.58)], acc, h * 0.05)
            if kind == "man":
                s.rect(x - h * 0.08, y - h * 1.12, x + h * 0.08, y - h * 0.93, K, line, 0.4); s.line([(x - h * 0.14, y - h * 0.93), (x + h * 0.14, y - h * 0.93)], line, 0.8)
            else:
                s.poly([(x - h * 0.1, y - h * 0.92), (x, y - h * 1.02), (x + h * 0.1, y - h * 0.92), (x + f * h * 0.17, y - h * 0.91)], coat, line, 0.4)
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

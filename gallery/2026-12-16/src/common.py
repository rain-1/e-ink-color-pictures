"""Shared helpers (after 2026-12-09). Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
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
    def rect(s, x0, y0, x1, y1, col, outline=None, ow=0.5):
        s.d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=col, outline=outline,
                      width=max(1, round(ow * S)) if outline else 0)
    def arc(s, x, y, r, a0, a1, col, w=0.6, n=40, ry=None):
        ry = r if ry is None else ry
        s.line([(x + r * math.cos(a0 + (a1 - a0) * i / n), y + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], col, w)
    def glow(s, x, y, r, col, a=1.0, ry=None):
        """soft blend toward col with gaussian falloff (radius r in units)"""
        ry = r if ry is None else ry
        x0, y0 = max(0, int((x - 2.2 * r) * S)), max(0, int((y - 2.2 * ry) * S))
        x1, y1 = min(W, int((x + 2.2 * r) * S)), min(H, int((y + 2.2 * ry) * S))
        if x1 <= x0 or y1 <= y0: return
        arr = np.asarray(s.im.crop((x0, y0, x1, y1))).astype(np.float32)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        t = a * np.exp(-(((xx - x * S) / (r * S)) ** 2 + ((yy - y * S) / (ry * S)) ** 2) * 1.6)[..., None]
        arr = arr * (1 - t) + np.array(col, dtype=np.float32) * t
        s.im.paste(Image.fromarray(arr.astype(np.uint8), "RGB"), (x0, y0))
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

def bez(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out

def rot(x, y, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    return lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)

def quaver(c, x, y, h, col, ang=0.0):
    """the day's motif: one quaver. (x, y) is the notehead centre, h the stem height."""
    P = rot(x, y, ang)
    c.ell(x, y, h * 0.2, h * 0.135, ang - 0.4, col)
    sx = h * 0.17
    c.line([P(sx, 0), P(sx, -h)], col, max(0.8, h * 0.07))
    f = [P(sx, -h), P(sx + h * 0.1, -h * 0.7), P(sx + h * 0.42, -h * 0.62), P(sx + h * 0.3, -h * 0.3)]
    c.taper(bez(*f, n=12), h * 0.16, h * 0.04, col)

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
    def rect(s, x0, y0, x1, y1, col, outline=None, ow=0.5):
        s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, outline, ow)
    def apoly(s, pts, col, a):
        """translucent polygon"""
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in pts], fill=int(a * 255))
        s.im.paste(Image.new("RGB", (W, H), col), (0, 0), m)
    def glow(s, x, y, r, col, k=1.0):
        """additive soft light"""
        x0, y0, x1, y1 = [int(v * S) for v in (max(0, x - r), max(0, y - r), min(400, x + r), min(600, y + r))]
        if x1 <= x0 or y1 <= y0: return
        a = np.asarray(s.im.crop((x0, y0, x1, y1))).astype(np.float32)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        f = np.clip(1 - np.hypot(xx - x * S, yy - y * S) / (r * S), 0, 1) ** 2 * k
        a = a + (np.array(col, np.float32) - a) * f[..., None]
        s.im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), (x0, y0))
    def moth(s, x, y, size, ang=0.0, wing=WH, body=K, spot=None):
        """the day's motif: one small moth, wings spread"""
        ca, sa = math.cos(ang), math.sin(ang)
        def P(u, v): return (x + (u * ca - v * sa) * size, y + (u * sa + v * ca) * size)
        for sg in (-1, 1):
            s.poly([P(0, -.25), P(sg * .55, -.95), P(sg * 1.05, -.75), P(sg * .95, -.1), P(sg * .3, .1)], wing, body, 0.4)
            s.poly([P(0, 0), P(sg * .75, .05), P(sg * .7, .6), P(sg * .25, .7)], wing, body, 0.4)
            s.line([P(sg * .08, -.45), P(sg * .35, -1.05)], body, 0.4)
            if spot: s.circ(*P(sg * .68, -.5), size * .13, spot)
        s.ell(*P(0, 0.05), size * .13, size * .55, ang, body)
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

def smooth(pts, n=8):
    """Catmull-Rom through pts"""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
    out.append(tuple(pts[-1]))
    return out

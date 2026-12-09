"""Shared helpers for 2026-12-30. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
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
    def spiral(s, x, y, r, col, core=None, ang=0.0, q=0.6, pa=0.0):
        """the day's motif: one small two-armed pinwheel"""
        ca, sa = math.cos(pa), math.sin(pa)
        for arm in (0, math.pi):
            pts = []
            for i in range(26):
                t = i / 25; th = ang + arm + t * 4.4; rr = r * (0.12 + 0.88 * t)
                u, v = rr * math.cos(th), rr * math.sin(th) * q
                pts.append((x + u * ca - v * sa, y + u * sa + v * ca))
            s.taper(pts, max(0.9, r * 0.16), 0.45, col)
        s.ell(x, y, r * 0.2, r * 0.2 * max(q, 0.7), pa, core or col)
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))


def galpts(kind, n, rnd):
    """Star positions of one galaxy in unit-disc coordinates -> [(u, v, tag)], tag in core/disc/arm/knot."""
    out = []
    if kind[0] == "E":
        for _ in range(n):
            r = abs(rnd.gauss(0, 0.3)) ** 1.25; a = rnd.uniform(0, 6.2832)
            out.append((r * math.cos(a), r * math.sin(a), "core" if r < 0.2 else "disc"))
        return out
    if kind == "Irr":
        cl = [(rnd.uniform(-.6, .6), rnd.uniform(-.4, .4), rnd.uniform(.08, .28)) for _ in range(9)]
        for _ in range(n):
            x, y, sg = rnd.choice(cl)
            out.append((rnd.gauss(x, sg), rnd.gauss(y, sg), rnd.choice(["arm", "arm", "disc", "knot"])))
        return out
    bar = kind.startswith("SB"); sub = kind[-1]
    bulge = {"0": 0.55, "a": 0.42, "b": 0.27, "c": 0.13}[sub]
    pitch = {"0": 0, "a": 0.13, "b": 0.24, "c": 0.33}[sub]
    scat = {"0": 0, "a": 0.035, "b": 0.055, "c": 0.085}[sub]
    r0 = 0.36 if bar else 0.1 + bulge * 0.25
    for _ in range(n):
        p = rnd.random()
        if p < bulge:
            r = abs(rnd.gauss(0, 0.11 + bulge * 0.12)); a = rnd.uniform(0, 6.2832)
            out.append((r * math.cos(a), r * math.sin(a) * 0.85, "core"))
        elif bar and p < bulge + 0.2:
            out.append((rnd.uniform(-r0, r0), rnd.gauss(0, 0.045), "core"))
        elif sub == "0" or p > 0.86:
            r = min(1.05, rnd.expovariate(3.2)); a = rnd.uniform(0, 6.2832)
            out.append((r * math.cos(a), r * math.sin(a), "disc"))
        else:
            thmax = math.log(1.0 / r0) / pitch
            th = thmax * rnd.random() ** 0.8; r = r0 * math.exp(pitch * th)
            a = th + rnd.choice([0, math.pi]) + rnd.gauss(0, scat / max(r, 0.2))
            r += rnd.gauss(0, scat)
            out.append((r * math.cos(a), r * math.sin(a), "knot" if rnd.random() < 0.05 + 0.05 * (sub == "c") else "arm"))
    return out

def proj(cx, cy, R, q, pa):
    ca, sa = math.cos(pa), math.sin(pa)
    return lambda u, v: (cx + R * (u * ca - v * q * sa), cy + R * (u * sa + v * q * ca))

"""Shared helpers for 2026-12-27. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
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
GREY = mix(K, WH, 0.55); ICE = mix(B, WH, 0.6); DKB = mix(B, K, 0.55); DKG = mix(G, K, 0.5); DIM = mix(B, K, 0.4)
SAN = "DejaVuSans.ttf"; SER = "DejaVuSerif.ttf"; SERB = "DejaVuSerif-Bold.ttf"

def crystal(c, x, y, r, seed, col=WH, col2=None, fill=None, rot=None, dx=0, dy=0):
    """A six-cornered snow crystal, different for every seed: one arm is invented, then mirrored and turned six times."""
    g = random.Random(seed); col2 = col2 or col
    rot = g.uniform(0, 1.05) if rot is None else rot
    kind = g.choice(["dendrite", "dendrite", "plate", "broad", "fern"]) if r > 13 else "simple"
    hc = {"dendrite": g.uniform(0.08, 0.2), "plate": g.uniform(0.35, 0.6), "broad": g.uniform(0.15, 0.3), "fern": 0.07, "simple": 0.12}[kind]
    w = max(0.75, r * g.uniform(0.035, 0.06))
    nb = {"dendrite": g.randint(3, 5), "plate": g.randint(1, 3), "broad": g.randint(2, 3), "fern": g.randint(7, 10), "simple": 2}[kind]
    env = g.choice([lambda t: 1 - t, lambda t: math.sin(math.pi * t) + 0.15, lambda t: 0.4 + 0.6 * t, lambda t: 1 - abs(2 * t - 1) * 0.7])
    brs = []
    for i in range(nb):
        t = hc + (0.96 - hc) * (i + 1) / (nb + 1) + (g.uniform(-0.03, 0.03) if kind != "fern" else 0)
        L = g.uniform(0.3, 0.5) * env((i + 1) / (nb + 1)) * (1 - hc) * (0.6 if kind == "fern" else 1)
        brs.append((t, max(0.05, L), g.random() < 0.5 and kind != "fern" and r > 24, g.random() < 0.35))
    tip = g.choice(["point", "fork", "hex", "hex"]) if kind != "fern" else "point"
    ridges = g.randint(1, 3)
    def P(k, u, v, m=1):
        a = rot + k * math.pi / 3; ca, sa = math.cos(a), math.sin(a)
        return (x + dx + (u * ca - m * v * sa) * r, y + dy + (u * sa + m * v * ca) * r)
    def hexg(k, u, rad, f, o, ow=0.5):
        cx, cy = P(k, u, 0)
        c.poly([(cx + rad * r * math.cos(rot + i * math.pi / 3), cy + rad * r * math.sin(rot + i * math.pi / 3)) for i in range(6)], f, o, ow)
    if kind in ("plate", "broad"):
        hexg(0, 0, hc, fill, col, w)
        for q in range(1, ridges + 1): hexg(0, 0, hc * q / (ridges + 1), None, col2, 0.5)
    for k in range(6):
        if kind == "broad":
            c.poly([P(k, hc * 0.8, 0), P(k, 0.6, 0.085), P(k, 0.93, 0), P(k, 0.6, -0.085)], fill, col, max(0.6, w * 0.6))
        c.line([P(k, 0, 0), P(k, 0.97, 0)], col, w)
        if kind == "plate": c.line([P(k, 0, 0), P(k + 0.5, hc * 0.87, 0)], col2, 0.5)
        for t, L, sub, knob in brs:
            for m in (1, -1):
                e = (t + L * 0.5, L * 0.866)
                c.line([P(k, t, 0), P(k, e[0], e[1], m)], col, max(0.6, w * 0.8))
                if sub:
                    mid = (t + L * 0.25, L * 0.433)
                    c.line([P(k, mid[0], mid[1], m), P(k, mid[0] + L * 0.4, mid[1], m)], col2, max(0.5, w * 0.6))
                    c.line([P(k, mid[0], mid[1], m), P(k, mid[0] - L * 0.2, mid[1] + L * 0.35, m)], col2, max(0.5, w * 0.6))
                if knob and r > 18: c.circ(*P(k, e[0], e[1], m), max(0.8, w * 0.9), col)
        if tip == "hex" and r > 16: hexg(k, 0.93, 0.075, fill, col, max(0.6, w * 0.7))
        elif tip == "fork":
            for m in (1, -1): c.line([P(k, 0.86, 0), P(k, 1.0, 0.08, m)], col, max(0.6, w * 0.8))
    if kind not in ("plate", "broad"): hexg(0, 0, hc, fill, col, max(0.6, w * 0.8))
    c.circ(x + dx, y + dy, max(0.8, w * 0.9), col)

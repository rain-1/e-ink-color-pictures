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

def dart(c, x, y, size, ang=0.0, col=WH, under=None, edge=K):
    """the day's motif: one folded paper dart, nose toward +x before rotation."""
    P = rot(x, y, ang)
    c.poly([P(size, 0), P(-size * 0.55, size * 0.34), P(-size * 0.3, 0)], under or mix(col, K, 0.35), edge, 0.5)
    c.poly([P(size, 0), P(-size * 0.7, -size * 0.36), P(-size * 0.3, 0)], col, edge, 0.5)
    c.line([P(size, 0), P(-size * 0.3, 0)], edge, 0.5)

def flyer():
    """A 1903-pattern canard biplane in metres: x span, y aft, z up. Returns (surfaces, lines, props, balls)."""
    surfs, lines = [], []
    for z in (0.0, 1.88):
        w = [(-6.15, -1, z), (6.15, -1, z), (6.15, 0.55, z), (5.85, 1.0, z), (-5.85, 1.0, z), (-6.15, 0.55, z)]
        surfs.append(("wing", w, [((x, -1, z), (x, 1, z)) for x in np.arange(-5.74, 5.75, 0.41)]))
    for z in (0.35, 1.15):
        e = [(-1.85, -3.5, z), (-1.5, -3.9, z), (1.5, -3.9, z), (1.85, -3.5, z), (1.5, -3.1, z), (-1.5, -3.1, z)]
        surfs.append(("elev", e, [((x, -3.9, z), (x, -3.1, z)) for x in (-1.2, -0.6, 0, 0.6, 1.2)]))
    for x in (-0.25, 0.25):
        r = [(x, 2.3, 0.1), (x, 2.9, 0.1), (x, 2.9, 1.9), (x, 2.3, 1.9)]
        surfs.append(("rudder", r, [((x, 2.3, z), (x, 2.9, z)) for z in (0.55, 1.0, 1.45)]))
    surfs.append(("pilot", [(-0.78, -1.0, 0.14), (-0.3, -1.0, 0.14), (-0.3, 0.75, 0.14), (-0.78, 0.75, 0.14)], []))
    surfs.append(("engine", [(0.3, -0.4, 0.42), (0.8, -0.4, 0.42), (0.8, 0.45, 0.42), (0.3, 0.45, 0.42)], []))
    surfs.append(("engine", [(0.3, -0.4, 0.0), (0.8, -0.4, 0.0), (0.8, -0.4, 0.42), (0.3, -0.4, 0.42)], []))
    surfs.append(("engine", [(0.3, -0.4, 0.0), (0.3, 0.45, 0.0), (0.3, 0.45, 0.42), (0.3, -0.4, 0.42)], []))
    xs = [-6 + 1.5 * k for k in range(9)]
    for y in (-0.85, 0.45):
        for k, x in enumerate(xs):
            lines.append(((x, y, 0), (x, y, 1.88), "strut"))
            if k < 8 and k not in (3, 4):
                lines.append(((x, y, 0), (xs[k + 1], y, 1.88), "wire")); lines.append(((x, y, 1.88), (xs[k + 1], y, 0), "wire"))
    for x in (-0.75, 0.75):
        lines += [((x, 1.0, -0.3), (x, -2.7, -0.3), "skid"), ((x, -2.7, -0.3), (x, -3.5, 0.35), "skid"), ((x, -3.5, 0.35), (x, -3.5, 1.15), "strut"),
                  ((x, -1, 1.88), (x, -3.5, 1.15), "boom"), ((x, -0.85, 0), (x, -0.85, -0.3), "strut"), ((x, 0.45, 0), (x, 0.45, -0.3), "strut"),
                  ((x, -2.2, -0.3), (x, -1, 1.88), "wire")]
    for x in (-0.25, 0.25):
        lines += [((x, 1, 1.88), (x, 2.3, 1.9), "boom"), ((x, 1, 0), (x, 2.3, 0.1), "boom")]
    props = []
    for x in (-1.45, 1.45):
        props.append(((x, 1.3, 0.95), 1.28))
        lines += [((x, 0.45, 0), (x, 1.3, 0.95), "boom"), ((x, 0.45, 1.88), (x, 1.3, 0.95), "boom"), ((0.55, 0.3, 0.3), (x, 1.25, 0.95), "wire")]
    lines.append(((0.95, -0.85, 0), (0.95, -0.85, 1.5), "tank"))
    return surfs, lines, props, [((-0.54, -1.18, 0.24), 0.15)]

def draw_flyer(c, T, sc, fills, edge, lw, rib, prop_cols, spin=0.6):
    """T maps (x, y, z) -> (sx, sy, depth); painter's order, far first."""
    surfs, lines, props, balls = flyer()
    W_ = {"strut": 1.0, "wire": 0.42, "skid": 1.2, "boom": 0.75, "tank": 2.0}
    items = []
    for kind, pts, ribs in surfs:
        P = [T(p) for p in pts]; items.append((sum(p[2] for p in P) / len(P) + (0.02 if kind != "wing" else 0), "s", kind, P, ribs))
    for p, q, kind in lines:
        a, b = T(p), T(q); items.append(((a[2] + b[2]) / 2, "l", kind, (a, b), None))
    for ctr, r in props:
        items.append((T(ctr)[2], "p", None, (ctr, r), None))
    for ctr, r in balls:
        items.append((T(ctr)[2] - 0.05, "b", None, (ctr, r), None))
    for d, typ, kind, data, ribs in sorted(items, key=lambda it: -it[0]):
        if typ == "s":
            c.poly([(p[0], p[1]) for p in data], fills[kind], edge, lw)
            for p, q in ribs:
                a, b = T(p), T(q); c.line([a[:2], b[:2]], rib, max(0.35, lw * 0.6))
        elif typ == "l":
            c.line([data[0][:2], data[1][:2]], edge, max(0.4, W_[kind] * lw * 1.5))
        elif typ == "p":
            (x, y, z), r = data
            ring = [T((x + r * math.cos(a), y, z + r * math.sin(a)))[:2] for a in [i * math.pi / 18 for i in range(37)]]
            c.line(ring, prop_cols[0], max(0.4, lw * 0.7))
            for a in (spin, spin + 0.5, spin + math.pi, spin + math.pi + 0.5):
                c.line([T((x, y, z))[:2], T((x + r * math.cos(a), y, z + r * math.sin(a)))[:2]], prop_cols[1], lw * 2.2)
            c.circ(*T((x, y, z))[:2], lw * 2, edge)
        else:
            c.circ(*T(data[0])[:2], data[1] * sc, fills["pilot"], edge, lw)

def view(yaw, pitch, sc, ox, oy):
    cy, sy_, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    def T(p):
        x, y, z = p
        x1, y1 = x * cy - y * sy_, x * sy_ + y * cy
        return (ox + sc * x1, oy - sc * (z * cp + y1 * sp), y1 * cp - z * sp)
    return T

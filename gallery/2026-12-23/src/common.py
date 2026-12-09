"""Shared helpers for 2026-12-23. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = 3
W, H = 400 * S, 600 * S
K = (0, 0, 0); WH = (255, 255, 255); R = (0xE0, 0x1B, 0x24)
Y = (0xF5, 0xD4, 0x00); B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)

HAND = "/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf"
def _font(font, size):
    return ImageFont.truetype(font if font.startswith("/") else f"/usr/share/fonts/truetype/dejavu/{font}", int(size * S))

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
        f = _font(font, size)
        if spacing:
            widths = [s.d.textlength(ch, font=f) + spacing * S for ch in t]
            x0 = x * S - sum(widths) / 2
            for ch, wd in zip(t, widths):
                s.d.text((x0, y * S), ch, font=f, fill=col, anchor="lm"); x0 += wd
        else:
            s.d.text((x * S, y * S), t, font=f, fill=col, anchor=anchor)
    def rtext(s, x, y, t, size, col, ang=0.0, font=HAND, anchor="lm"):
        """text rotated by ang degrees (counter-clockwise) about its anchor point"""
        f = _font(font, size)
        L = int(s.d.textlength(t, font=f)) + 8 * S; Hh = int(size * S * 2.2)
        lay = Image.new("L", (2 * L, 2 * Hh), 0)
        ImageDraw.Draw(lay).text((L, Hh), t, font=f, fill=255, anchor=anchor)
        lay = lay.rotate(ang, resample=Image.BICUBIC, center=(L, Hh))
        s.im.paste(Image.new("RGB", lay.size, col), (int(x * S - L), int(y * S - Hh)), lay)
    def tlen(s, t, size, font=HAND):
        return s.d.textlength(t, font=_font(font, size)) / S
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

def bez(p0, p1, p2, p3, n=16):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append(tuple(u**3 * p0[k] + 3 * u * u * t * p1[k] + 3 * u * t * t * p2[k] + t**3 * p3[k] for k in (0, 1)))
    return out

# ---- the Moon, shared by all five: (lon E, lat N, angular radius) in degrees
MARIA = [(-16, 33, 20), (18, 27, 11.5), (31, 8, 13), (40, 1, 7), (59, 17, 8), (51, -6, 10), (53, -16, 6), (35, -15, 6.5),
         (-17, -21, 11), (-39, -24, 7), (-23, -10, 7), (-31, 7, 8), (-57, 20, 17), (-50, 2, 13), (-56, -10, 8), (-64, 35, 8),
         (-45, 38, 7), (4, 13, 4.5), (1, 2, 3), (-32, 45, 5), (-40, 57, 5), (-28, 58, 5), (-16, 58, 5), (-4, 57, 5), (8, 56, 5),
         (20, 55, 5), (32, 54, 5), (20, 38, 4), (87, -2, 5), (86, 13, 4), (81, 57, 4), (-68, -5, 3.5), (-9, 51.6, 2)]
CRATERS = [(-11, -43, 1.6, "Tycho"), (-20, 10, 1.7, "Copernicus"), (-38, 8, 0.9, "Kepler"), (-47, 24, 0.9, "Aristarchus"),
           (-14, -58, 3.6, "Clavius"), (-2, -9, 2.5, "Ptolemaeus"), (-3, -13.5, 1.9, ""), (-2, -18, 1.6, ""), (61, -9, 2.2, "Langrenus"),
           (60, -25, 2.8, "Petavius"), (26, -11, 1.7, "Theophilus"), (24, -13.5, 1.5, ""), (24, -18, 1.6, ""), (30, 32, 1.6, "Posidonius"),
           (-4, 30, 1.4, "Archimedes"), (-11, 14, 1.0, ""), (47, 16, 0.6, "Proclus"), (17, 50, 1.5, "Aristoteles"), (16, 44, 1.1, ""),
           (-40, -17, 1.8, "Gassendi"), (-55, -44, 3.4, "Schickard"), (-6, -50, 2.7, ""), (-22, -50, 2.4, ""), (-22, -21, 1.0, ""),
           (44, 47, 1.4, "Atlas"), (39, 47, 1.1, ""), (57, 54, 2.0, ""), (56, 28, 2.0, ""), (5, -5, 2.4, ""), (4, -11, 2.0, ""),
           (1, -33, 2.2, ""), (6, -41, 2.0, ""), (14, -42, 1.9, ""), (32, -30, 1.4, ""), (33, -21, 2.0, ""), (41, -45, 3.0, "Janssen"),
           (-40, -52, 1.6, ""), (-69, -67, 4.5, ""), (-63, 64, 2.1, "Pythagoras"), (-42, 62, 2.5, ""), (1, 34, 0.9, ""), (5, 40, 0.9, ""),
           (9, 14.5, 0.6, ""), (16, 16, 0.5, ""), (24, 15, 0.7, ""), (54, -32.5, 1.2, ""), (60, -36, 2.0, ""), (-65, -25, 1.2, ""), (-9, 51.6, 1.7, "Plato")]
RAYS = [(-11, -43, 60, 17), (-20, 10, 16, 13), (-38, 8, 11, 11), (-47, 24, 8, 9), (47, 16, 8, 7), (61, -9, 9, 8), (54, -32.5, 12, 7), (-65, -25, 9, 7)]

def moon_xy(lon, lat, cx, cy, Rm, rot=0.0):
    lo, la = math.radians(lon), math.radians(lat)
    x, y = math.cos(la) * math.sin(lo), -math.sin(la)
    return cx + Rm * (x * math.cos(rot) - y * math.sin(rot)), cy + Rm * (x * math.sin(rot) + y * math.cos(rot))

def moon_circle(lon, lat, rad, cx, cy, Rm, rot=0.0, n=40, wob=0.0, seed=0):
    """outline of a small circle on the sphere, orthographically projected (clipped at the limb)"""
    lo, la, rr = math.radians(lon), math.radians(lat), math.radians(rad)
    cv = np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])
    e1 = np.cross(cv, [0, 1, 0.01]); e1 /= np.linalg.norm(e1); e2 = np.cross(cv, e1)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r2 = rr * (1 + wob * (math.sin(3 * t + seed) * 0.6 + math.sin(7 * t + seed * 2.3) * 0.4 + math.sin(13 * t + seed * 5) * 0.25))
        p = cv * math.cos(r2) + (e1 * math.cos(t) + e2 * math.sin(t)) * math.sin(r2)
        if p[2] < 0: p = p * [1, 1, 0]; p /= max(1e-6, np.linalg.norm(p))
        x, y = p[0], -p[1]
        pts.append((cx + Rm * (x * math.cos(rot) - y * math.sin(rot)), cy + Rm * (x * math.sin(rot) + y * math.cos(rot))))
    return pts

def moon(c, cx, cy, Rm, base, mare, crater=None, ray=None, rot=0.0, rim=None, detail=1.0):
    c.circ(cx, cy, Rm, base, rim, 0.6)
    for i, (lo, la, rd) in enumerate(MARIA):
        c.poly(moon_circle(lo, la, rd, cx, cy, Rm * 0.995, rot, wob=0.16, seed=i * 1.7), mare)
    if ray:
        for (lo, la, L, n) in RAYS:
            x0, y0 = moon_xy(lo, la, cx, cy, Rm, rot)
            for k in range(n):
                a = 2 * math.pi * k / n + lo; LL = math.radians(L) * Rm * (0.45 + 0.55 * abs(math.sin(k * 2.7 + la)))
                x1, y1 = x0 + LL * math.cos(a), y0 + LL * math.sin(a)
                if (x1 - cx) ** 2 + (y1 - cy) ** 2 < (Rm * 0.97) ** 2: c.line([(x0, y0), (x1, y1)], ray, max(0.4, Rm / 260))
    if crater:
        for (lo, la, rd, _) in CRATERS:
            if rd * Rm / 57.3 * detail < 0.9: continue
            pts = moon_circle(lo, la, rd, cx, cy, Rm, rot, n=18)
            c.poly(pts, base if (lo, la) != (-9, 51.6) else mare, crater, max(0.4, Rm / 300))
            x, y = moon_xy(lo, la, cx, cy, Rm, rot)
            if rd * Rm / 57.3 > 2.2: c.circ(x, y, 0.6, crater)

def hare(c, x, y, s, col, line=None, flip=1, eye=None):
    """the day's motif: a sitting hare, ears up. (x, y) = ground under the haunch; s = body height"""
    f = flip; P = lambda u, v: (x + f * u * s, y - v * s)
    c.ell(*P(0.0, 0.3), 0.42 * s, 0.31 * s, 0, col, line, 0.5)                    # haunch
    c.ell(*P(0.22, 0.5), 0.26 * s, 0.42 * s, f * 0.35, col, line, 0.5)            # chest, upright
    c.poly([P(0.25, 0.0), P(0.5, 0.0), P(0.42, 0.45), P(0.28, 0.5)], col)          # forelegs
    c.poly([P(-0.3, 0.0), P(0.2, 0.0), P(0.14, 0.1), P(-0.3, 0.12)], col)          # hind foot
    c.circ(*P(-0.42, 0.14), 0.09 * s, col)                                         # scut
    c.ell(*P(0.4, 0.92), 0.2 * s, 0.15 * s, -f * 0.3, col, line, 0.5)              # head
    for (du, tilt) in ((0.27, -0.2), (0.36, 0.05)):
        c.ell(*P(du - 0.22 * math.sin(-tilt) , 1.3), 0.065 * s, 0.33 * s, f * (tilt - 0.12), col, line, 0.5)
    if eye: c.circ(*P(0.44, 0.95), max(0.5, 0.035 * s), eye)

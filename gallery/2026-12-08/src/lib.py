"""Shared helpers for 2026-12-08. Draw at 3x in RGB; render.py --dither mix turns
two-ink blends into clean screen tints."""
import math, os, random
from PIL import Image, ImageDraw
S = 3
W, H = 400 * S, 600 * S
K = (0, 0, 0); Wh = (255, 255, 255); R = (0xE0, 0x1B, 0x24); Y = (0xF5, 0xD4, 0x00)
B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)

def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

ORANGE = mix(R, Y, .5); PINK = mix(R, Wh, .5); SKY = mix(B, Wh, .5); PALE = mix(B, Wh, .8)
DKG = mix(G, K, .5); DKR = mix(R, K, .5); DKB = mix(B, K, .5); LIME = mix(G, Y, .5)
CREAM = mix(Y, Wh, .7); GREY = mix(K, Wh, .5); LGREY = mix(K, Wh, .8); OCHRE = mix(Y, K, .35)
MINT = mix(G, Wh, .5)

def canvas(bg):
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im)

def s(v):
    return v * S

def P(pts):
    return [(x * S, y * S) for x, y in pts]

def bez(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return out

def rot(pts, a, c=(0, 0)):
    ca, sa = math.cos(a), math.sin(a)
    return [(c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca) for x, y in pts]

def poly(d, pts, fill=None, outline=None, w=1.0):
    q = P(pts)
    if fill is not None:
        d.polygon(q, fill=fill)
    if outline is not None:
        d.line(q + [q[0]], fill=outline, width=max(1, round(w * S)), joint="curve")

def line(d, pts, fill, w=1.0):
    d.line(P(pts), fill=fill, width=max(1, round(w * S)), joint="curve")

def circ(d, x, y, r, fill=None, outline=None, w=1.0):
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill, outline=outline,
              width=max(1, round(w * S)) if outline else 0)

def rect(d, x0, y0, x1, y1, fill=None, outline=None, w=1.0):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=outline,
                width=max(1, round(w * S)) if outline else 0)

def save(im):
    im.save(os.environ.get("OUT_RAW", "out_raw.png"))

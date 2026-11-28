"""Close-up: the star chart in the study. The Moth circles the one still star."""
import math, sys, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from glyphs import glyph, STARS, NAMES

rng = np.random.default_rng(88)
a = Art(CREAM, crisp=True)
CX, CY, RR = 400, 300, 268

# aged paper
n = fbm(5, 60 * S, 4, W * S, H * S); n2 = fbm(6, 8 * S, 2, W * S, H * S)
pap = np.zeros((H * S, W * S, 3), np.float32)
t = np.clip((n - .35) * 1.6 + (n2 - .5) * .3, 0, 1)[..., None]
pap[:] = np.array(mix(WH, Y, .04), np.float32) * (1 - t) + np.array(mix(WH, Y, .24), np.float32) * t
a.col = Image.fromarray(pap.astype(np.uint8)); c = a.c = ImageDraw.Draw(a.col)
# foxing
for i in range(60):
    x, y = rng.uniform(0, W), rng.uniform(0, H)
    disc(c, x, y, rng.uniform(1, 3.5), mix(Y, K, .3))
# sheet edge, double rule
c.rectangle([8 * S, 8 * S, (W - 8) * S, (H - 8) * S], outline=K, width=int(2 * S))
c.rectangle([14 * S, 14 * S, (W - 14) * S, (H - 14) * S], outline=K, width=int(.8 * S))

# the sky disc
disc(c, CX, CY, RR + 16, WH, K, 1.6)
for i in range(96):                                   # hour ticks round the rim
    th = i * 2 * math.pi / 96
    r0 = RR + (3 if i % 4 else 1); r1 = RR + (9 if i % 4 else 14)
    line(c, [(CX + r0 * math.cos(th), CY + r0 * math.sin(th)), (CX + r1 * math.cos(th), CY + r1 * math.sin(th))], K, 1.3 if i % 4 == 0 else .8)
sky = Image.new("RGB", (W * S, H * S)); m = Image.new("L", (W * S, H * S), 0)
yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32)
dd = np.hypot(xx / S - CX, yy / S - CY)
tt = np.clip(dd / RR + (n - .5) * .5, 0, 1)[..., None]
arr = np.array(mix(B, K, .28), np.float32) * (1 - tt) + np.array(mix(B, K, .72), np.float32) * tt
arr = np.clip(arr, 1, 254)
base = np.asarray(a.col, np.float32).copy()
msk = dd < RR
base[msk] = arr[msk]
a.col = Image.fromarray(base.astype(np.uint8)); c = a.c = ImageDraw.Draw(a.col)
disc(c, CX, CY, RR, None, K, 1.6)
# milky way: a band of fine stars
for i in range(900):
    u = rng.uniform(-1, 1); v = rng.normal(0, .09)
    x = CX + RR * (u * .86 - v * .5); y = CY + RR * (u * .5 + v * .86 + .1 * math.sin(u * 3))
    if math.hypot(x - CX, y - CY) < RR - 4:
        xi, yi = int(x), int(y)
        c.rectangle([xi * S, yi * S, xi * S + S - 1, yi * S + S - 1], fill=mix(B, WH, .55) if rng.random() < .6 else WH)
# declination rings + hour lines
for r in (62, 128, 198):
    pts = [(CX + r * math.cos(k * math.pi / 60), CY + r * math.sin(k * math.pi / 60)) for k in range(121)]
    for k in range(0, 120, 2):
        line(c, pts[k:k + 2], mix(B, WH, .5), .8)
for i in range(12):
    th = i * math.pi / 6
    for r in range(70, RR - 4, 9):
        line(c, [(CX + r * math.cos(th), CY + r * math.sin(th)), (CX + (r + 4) * math.cos(th), CY + (r + 4) * math.sin(th))], mix(B, WH, .5), .8)
# field stars
for i in range(420):
    th = rng.uniform(0, 2 * math.pi); r = RR * math.sqrt(rng.uniform(0, 1)) - 5
    x, y = int(CX + r * math.cos(th)), int(CY + r * math.sin(th))
    if r < 8: continue
    col = WH if rng.random() < .8 else Y
    c.rectangle([x * S, y * S, x * S + S - 1, y * S + S - 1], fill=col)
    if rng.random() < .08:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c.rectangle([(x + dx) * S, (y + dy) * S, (x + dx) * S + S - 1, (y + dy) * S + S - 1], fill=col)

def star(x, y, r, col=WH):
    pts = [(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 4), y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 4)) for k in range(8)]
    poly(c, pts, col)

def figure(name, x, y, h, rot=0):
    ca, sa = math.cos(rot), math.sin(rot)
    T = lambda u, v: (x + (u * ca - v * sa) * h, y + (u * sa + v * ca) * h)
    # clear a dark patch so the figure reads
    seen = []
    for p in STARS[name]:
        line(c, [T(*q) for q in p], WH, 1.0)
        seen += p
    for q in set(seen):
        X, Y_ = T(*q); star(X, Y_, 4.2 if (hash(q) % 3) else 5.4, Y if hash(q) % 4 == 0 else WH)

f_name = font(13.5, "Bold"); f_it = font(14, "BoldItalic")
# the Moth, wings spread round the pole
figure("Moth", CX, CY + 4, 50)
pc = [(CX + 21 * math.cos(k * math.pi / 14), CY + 21 * math.sin(k * math.pi / 14)) for k in range(29)]
for k in range(0, 28, 2):
    line(c, pc[k:k + 2], Y, 1.0)
star(CX, CY, 10.5, Y); star(CX, CY, 6, WH)
text(c, (CX, CY - 62), "THE MOTH", f_name, WH)
text(c, (CX, CY + 54), "the one still star", f_it, WH)
line(c, [(CX, CY + 45), (CX, CY + 14)], WH, .8)

# the other seven, round the sky
others = [nm for nm in NAMES if nm != "Moth"]
for k, nm in enumerate(others):
    th = -math.pi / 2 + k * 2 * math.pi / 7 + .22
    r = 166
    x, y = CX + r * math.cos(th), CY + r * math.sin(th)
    figure(nm, x, y, 34, rot=0)
    # glyph medallion + name, set toward the rim side
    gx, gy = CX + 240 * math.cos(th), CY + 240 * math.sin(th)
    disc(c, gx, gy, 19, mix(B, K, .8), WH, .9)
    glyph(c, nm, gx, gy, 27, WH, 1.1)
    text(c, (x, y + (-46 if y > CY else 48)), "THE " + nm.upper(), f_name, WH)

# margins: title, legend, corner ornaments
def corner(x, y, sx, sy):
    for k in range(5):
        th0 = k * math.pi / 8
        p = leaf(x, y, math.atan2(sy * math.sin(th0), sx * math.cos(th0)), 46 - k % 2 * 12, 8, 8)
        poly(c, p, mix(Y, K, .2) if k % 2 else mix(R, K, .2), K, .9)
    disc(c, x, y, 7, Y, K, 1.0)
    star(x, y, 5, K)
for (x, y, sx, sy) in ((26, 26, 1, 1), (W - 26, 26, -1, 1), (26, H - 26, 1, -1), (W - 26, H - 26, -1, -1)):
    corner(x, y, sx, sy)
ft = font(15, "Bold"); fs = font(13, "BoldItalic")
c.rectangle([30 * S, 172 * S, 102 * S, 426 * S], fill=WH, outline=K, width=int(.8 * S))
c.rectangle([700 * S, 278 * S, 772 * S, 382 * S], fill=WH, outline=K, width=int(.8 * S))
for k, s_ in enumerate(("A CHART", "of the", "STARS", "over the", "HOUSE")):
    text(c, (66, 196 + k * 22), s_, ft if k % 2 == 0 else fs, K)
line(c, [(36, 180), (96, 180)], K, 1.2); line(c, [(36, 308), (96, 308)], K, 1.2)
for k, s_ in enumerate(("Seven", "wheel", "about;", "one", "stays.")):
    text(c, (66, 336 + k * 17), s_, fs, K)
# right margin: a small wind-rose and note
rx, ry = 736, 230
disc(c, rx, ry, 30, WH, K, 1.1); disc(c, rx, ry, 23, None, K, .7)
for k in range(8):
    th = k * math.pi / 4; L_ = 27 if k % 2 == 0 else 15
    p = [(rx + L_ * math.cos(th), ry + L_ * math.sin(th)), (rx + 5 * math.cos(th + 1.57), ry + 5 * math.sin(th + 1.57)), (rx - 5 * math.cos(th + 1.57), ry - 5 * math.sin(th + 1.57))]
    poly(c, p, (R if k % 2 == 0 else Y), K, .7)
text(c, (rx, ry - 42), "N", font(13, "Bold"), K)
for k, s_ in enumerate(("Turn the", "lamp to", "its own", "star.")):
    text(c, (rx, 300 + k * 17), s_, fs, K)
line(c, [(706, 286), (766, 286)], K, 1.2); line(c, [(706, 374), (766, 374)], K, 1.2)
a.hot("back", 0, 0, 800, 600)
a.finish("starchart")

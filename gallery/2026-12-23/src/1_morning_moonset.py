"""Morning: the full moon going down in the west over ploughed fields white with frost, the sun coming up behind us."""
import math, random
from common import *
random.seed(23)
ICE = mix(B, WH, 0.6); PALE = mix(B, WH, 0.8); PK = mix(R, WH, 0.6); OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6)
DB = mix(B, K, 0.5); SLATE = mix(B, K, 0.3); DG = mix(G, K, 0.55)
HZ = 286
c = C(vgrad([(0, mix(B, WH, 0.35)), (0.16, ICE), (0.3, mix(PK, WH, 0.1)), (0.4, PK), (0.455, mix(B, PK, 0.35)), (0.477, SLATE), (0.48, WH), (1, WH)]))
# the moon, low and large, flattened a little, sinking into the earth-shadow band
MX, MY, MR = 128, 214, 62
for r, col in ((MR + 9, mix(PK, WH, 0.5)), (MR + 4, mix(Y, WH, 0.6))): c.circ(MX, MY, r, col)
moon(c, MX, MY, MR, WH, mix(mix(B, K, 0.25), WH, 0.35), crater=mix(B, K, 0.2), ray=WH, rot=0.75, rim=mix(B, K, 0.3), detail=1.6)
for i in range(4): c.line([(MX - MR - 20 + i * 9, 262 + i * 4.6), (MX + MR + 40 - i * 13, 262 + i * 4.6)], mix(B, PK, 0.4), 1.4)   # haze bars
# far hills, woods, and the village on the skyline
c.poly([(0, HZ)] + [(x, HZ - 20 - 12 * math.sin(x * 0.011 + 1) - 6 * math.sin(x * 0.037)) for x in range(0, 401, 8)] + [(400, HZ)], SLATE)
for x in range(0, 400, 3):
    h = 9 + 7 * math.sin(x * 0.05) ** 2 + random.uniform(0, 5)
    if 236 < x < 330: continue
    c.line([(x, HZ), (x, HZ - 6 - h)], DB, 2.2); c.circ(x, HZ - 6 - h, 2.2, DB); c.circ(x - 0.8, HZ - 7.5 - h, 1.0, ICE)
def tree(x, y, L, a, w, depth, col, rime):
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    c.line([(x, y), (x2, y2)], col, w)
    if depth == 0:
        c.circ(x2, y2, 0.7, rime); return
    if w < 1.4: c.line([(x - 0.5, y - 0.7), (x2 - 0.5, y2 - 0.7)], rime, 0.4)
    for s in (-1, 1):
        tree(x2, y2, L * random.uniform(0.62, 0.8), a + s * random.uniform(0.25, 0.6), w * 0.68, depth - 1, col, rime)
    if random.random() < 0.4: tree(x2, y2, L * 0.6, a + random.uniform(-.15, .15), w * 0.6, depth - 1, col, rime)
# church and cottages
c.poly([(262, HZ), (262, HZ - 30), (270, HZ - 30), (270, HZ)], DB); c.poly([(261, HZ - 30), (266, HZ - 52), (271, HZ - 30)], DB); c.line([(266, HZ - 52), (266, HZ - 58)], DB, 0.7)
c.poly([(270, HZ), (270, HZ - 14), (300, HZ - 14), (300, HZ)], DB); c.poly([(269, HZ - 14), (274, HZ - 22), (298, HZ - 22), (302, HZ - 14)], WH, DB, 0.5)
for (x, w, h) in ((236, 22, 11), (304, 26, 12), (332, 20, 10)):
    c.poly([(x, HZ), (x, HZ - h), (x + w, HZ - h), (x + w, HZ)], BR, K, 0.4); c.poly([(x - 2, HZ - h), (x + w * 0.3, HZ - h - 8), (x + w * 0.75, HZ - h - 8), (x + w + 2, HZ - h)], WH, DB, 0.5)
    c.poly([(x + w * 0.7, HZ - h - 7), (x + w * 0.7, HZ - h - 14), (x + w * 0.7 + 3, HZ - h - 14), (x + w * 0.7 + 3, HZ - h - 7)], BR)
    c.poly([(x + 4, HZ - 3), (x + 4, HZ - 8), (x + 8, HZ - 8), (x + 8, HZ - 3)], Y)
    sm = [(x + w * 0.7 + 1.5 + 14 * t + 3 * math.sin(t * 7), HZ - h - 14 - 46 * t) for t in [i / 14 for i in range(15)]]
    c.taper(sm, 1.2, 5.5, mix(PK, WH, 0.55))
c.circ(266, HZ - 36, 1.6, Y)
for (x, L) in ((22, 24), (214, 26), (352, 30), (384, 24)): tree(x, HZ + 1, L, -1.57 + random.uniform(-.08, .08), 2.6, 5, DB, WH)
# ---- frosted plough running to a vanishing point; hedges and a lane crossing
VX, VY = 250, HZ - 2
c.poly([(0, HZ), (400, HZ), (400, 600), (0, 600)], WH)
for k in range(-70, 90):                                           # furrows: blue shadow side, pale ridge
    xb = VX + k * 17
    col = B if k % 2 else ICE
    for seg in range(26):
        t0, t1 = (seg / 26) ** 1.8, ((seg + 0.72) / 26) ** 1.8
        y0, y1 = HZ + 4 + (600 - HZ) * t0, HZ + 4 + (600 - HZ) * t1
        x0, x1 = VX + (xb - VX) * (0.03 + t0 * 1.9), VX + (xb - VX) * (0.03 + t1 * 1.9)
        if -20 < x0 < 420: c.line([(x0, y0), (x1, y1)], col, 0.45 + 2.6 * t0)
# clods and frozen stubble between the furrows
for _ in range(1500):
    t = random.random() ** 0.7; y = HZ + 6 + (600 - HZ) * t; x = random.uniform(0, 400); s = 0.4 + 2.2 * t
    if random.random() < 0.5: c.line([(x, y), (x + random.uniform(-1, 1) * s, y - 2.6 * s)], random.choice([OR, BR, BR]), 0.3 + 0.3 * t)
    else: c.ell(x, y, 1.6 * s, 0.7 * s, 0, random.choice([BR, DB, SLATE]))
def hedge(y, h, x0, x1, gap=None):
    for x in range(x0, x1, 3):
        if gap and gap[0] < x < gap[1]: continue
        hh = h * random.uniform(0.7, 1.15)
        c.circ(x, y - hh * 0.5, hh * 0.55, random.choice([DB, DG, K])); c.circ(x - 1, y - hh * 0.95, hh * 0.22, WH)
        if random.random() < 0.25: c.circ(x + 1, y - hh * 0.4, 0.8, R)             # haws
hedge(HZ + 12, 6, 0, 400, (150, 172)); hedge(HZ + 40, 11, 0, 400, (286, 318))
tree(30, HZ + 40, 46, -1.5, 4.5, 6, K, WH); tree(366, HZ + 40, 36, -1.62, 3.6, 6, K, WH)
# rooks leaving the roost
for k in range(17):
    x, y = 150 + k * 14 + random.uniform(-10, 10), 70 + 40 * math.sin(k * 0.4) + random.uniform(-14, 14); w = random.uniform(4, 7.5)
    c.line([(x - w, y - w * 0.45), (x - w * 0.4, y - w * 0.1), (x, y + w * 0.2), (x + w * 0.45, y - w * 0.2), (x + w, y - w * 0.3)], K, 1.3)
# a hare going across the plough, its tracks behind it
for k in range(12):
    t = k / 12; x, y = 60 + 150 * t, 408 - 22 * t
    for dx, dy in ((0, 0), (3, -1.6), (7, 1), (9, -1)): c.ell(x + dx, y + dy, 1.5, 0.8, 0, B)
hx, hy = 232, 382
c.ell(hx, hy - 12, 17, 7.5, -0.12, BR, K, 0.6); c.ell(hx + 18, hy - 20, 7, 5, -0.3, BR, K, 0.6)
for e in (0, 3.5): c.ell(hx + 10 + e, hy - 30 + e * 0.3, 2.4, 11, -0.75, BR, K, 0.5)
c.line([(hx + 10, hy - 9), (hx + 26, hy - 3), (hx + 33, hy - 3)], BR, 2.6); c.line([(hx - 12, hy - 9), (hx - 26, hy - 6), (hx - 34, hy - 1)], BR, 3.0)
c.circ(hx - 17, hy - 14, 3, WH, K, 0.4); c.circ(hx + 20, hy - 21, 1.0, K); c.ell(hx + 4, hy + 2, 22, 2.2, 0, ICE)
# foreground: gate, posts and wire, rimed grasses and teasels
def post(x, y, h, w):
    c.poly([(x - w, y), (x - w, y - h), (x + w, y - h - w), (x + w, y)], BR, K, 0.7); c.line([(x - w * 0.3, y), (x - w * 0.3, y - h)], K, 0.5)
    c.poly([(x - w - 1, y - h), (x + w + 1, y - h - w), (x + w + 1, y - h - w - 4), (x - w - 1, y - h - 4)], WH, DB, 0.5)
for yy in (500, 524, 548): c.line([(0, yy + 6), (196, yy)], K, 0.6)
for x in range(8, 190, 9):
    for yy in (500, 524, 548): c.line([(x, yy + 6 - x * 0.03), (x, yy + 10 - x * 0.03)], ICE, 0.5)
post(40, 600, 118, 6); post(196, 600, 122, 7); post(384, 600, 122, 7)
for yy in (492, 516, 540, 564): c.poly([(203, yy), (377, yy), (377, yy + 7), (203, yy + 7)], BR, K, 0.6); c.line([(203, yy + 0.8), (377, yy + 0.8)], WH, 1.6)
c.line([(203, 564), (377, 492)], BR, 4.5); c.line([(203, 562), (377, 490)], WH, 1.2)
for _ in range(150):
    x = random.uniform(-5, 405); h = random.uniform(18, 70); b = random.uniform(-0.4, 0.4)
    pts = [(x + b * h * t * t, 602 - h * t) for t in [i / 7 for i in range(8)]]
    c.taper(pts, 1.3, 0.4, random.choice([OR, mix(Y, K, 0.35), BR, DB])); c.line([(p[0] - 0.7, p[1]) for p in pts[3:]], WH, 0.4)
    if random.random() < 0.22:
        px, py = pts[-1]; c.ell(px, py, 2.6, 5, b, BR, K, 0.4)
        for j in range(6): c.line([(px, py + 2 - j), (px - 4 + j * 0.3, py - 1 - j)], WH, 0.35); c.line([(px, py + 2 - j), (px + 4 - j * 0.3, py - 1 - j)], WH, 0.35)
c.save()

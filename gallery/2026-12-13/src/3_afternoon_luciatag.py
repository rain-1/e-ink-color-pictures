"""Afternoon: the Lucia train coming through the spruces at three o'clock dusk — crown, candles, star boys, one small lantern."""
import math, random
from common import *
random.seed(1213)
DG = mix(G, K, 0.5); DEEP = mix(G, K, 0.75); LG = mix(G, Y, 0.4); ICE = mix(B, WH, 0.55); PALE = mix(B, WH, 0.8); BR = mix(R, K, 0.6)
OR = mix(Y, R, 0.45); SKIN = mix(R, WH, 0.62); DB = mix(B, K, 0.45); CREAM = mix(Y, WH, 0.6)
c = C(vgrad([(0, mix(Y, WH, 0.3)), (0.1, mix(Y, R, 0.25)), (0.2, mix(R, WH, 0.4)), (0.26, G), (1, G)]))
# ---- far wall of forest against the last light
def firsil(x, yb, h, col, w=0.2):
    n = 7
    for i in range(n):
        t = i / n; yt = yb - h + h * t * 0.9; ww = h * (0.03 + w * t)
        c.poly([(x, yt - h * 0.06), (x + ww, yt + h * 0.2), (x - ww, yt + h * 0.2)], col)
for x in range(-10, 420, 9): firsil(x + random.uniform(-3, 3), 260, random.uniform(150, 250), DEEP, 0.1)
c.rect(0, 200, 400, 480, DEEP)
for x in range(-10, 420, 17): firsil(x + random.uniform(-5, 5), 330, random.uniform(170, 260), DG, 0.13)
c.rect(0, 300, 400, 480, DG)
c.circ(292, 40, 2.0, WH); c.glow(292, 40, 10, WH, 0.6)                                          # first star
# ---- detailed spruces
def bough(x, y, L, side, col, snow):
    top = [(x + side * L * t, y + L * 0.42 * t ** 1.7) for t in [i / 14 for i in range(15)]]
    th = lambda t: L * 0.2 * (1 - t) ** 0.7 + 1.5
    bot = []
    for i in range(14, -1, -1):
        t = i / 14; px, py = top[i]; bot.append((px, py + th(t) * (1.25 if i % 2 else 0.75)))
    c.poly(top + bot, col, K, 0.5)
    for i in range(1, 14):                                                                    # hanging needles
        t = i / 14; px, py = top[i]
        for k in range(3): c.line([(px + side * k * L * 0.02, py + 1), (px + side * (k * L * 0.02 - 1.5), py + th(t) * random.uniform(0.7, 1.3))], DEEP if col != DEEP else DG, 0.45)
    if snow:
        cap = [top[i] for i in range(1, 14)]; under = [(px + side * 1.5, py + th(i / 14) * (0.42 + 0.2 * math.sin(i * 1.9))) for i, (px, py) in list(enumerate(top))[13:0:-1]]
        c.poly([(px, py - 1.4 - L * 0.03 * math.sin(math.pi * (i + 1) / 14)) for i, (px, py) in enumerate(cap)] + under, WH)
        c.line(under, ICE, 0.9)
def spruce(x, yb, h, col=G, snow=True, tiers=13, trunk=True):
    if trunk: c.taper([(x, yb), (x, yb - h * 0.9)], h * 0.035, 1.0, K); c.line([(x - h * 0.008, yb), (x - h * 0.008, yb - h * 0.3)], BR, h * 0.012)
    for i in range(tiers, 0, -1):                                                             # lowest boughs first
        t = i / tiers; y = yb - h + h * 0.86 * t; L = h * (0.05 + 0.25 * t) * random.uniform(0.9, 1.1)
        for side in random.sample((-1, 1), 2): bough(x, y + random.uniform(-3, 3), L, side, col, snow)
    c.poly([(x - 3, yb - h + 8), (x, yb - h - h * 0.05), (x + 3, yb - h + 8)], col, K, 0.5)
    if snow: c.circ(x, yb - h + 4, 2.6, WH)
for x, yb, h in ((70, 404, 250), (168, 396, 210), (250, 410, 290), (330, 400, 230), (12, 398, 200), (392, 408, 260), (120, 412, 180), (210, 402, 160)):
    spruce(x, yb, h, mix(G, K, 0.25), True, 11)
# ---- snow floor, the trodden path, light thrown ahead of the candles
def gy(x): return 470 + 9 * math.sin(x * 0.013 + 1) + 0.02 * x
c.poly([(-5, 610)] + [(x, gy(x) - 52 + 10 * math.sin(x * 0.03)) for x in range(-5, 406, 5)] + [(405, 610)], ICE)
c.poly([(-5, 610)] + [(x, gy(x) - 22 + 5 * math.sin(x * 0.05)) for x in range(-5, 406, 5)] + [(405, 610)], WH)
for _ in range(170):
    x = random.uniform(-10, 400); y = gy(x) - 50 + random.uniform(0, 30); L = random.uniform(10, 40)
    c.line([(x, y), (x + L, y + random.uniform(-2, 2))], random.choice([WH, WH, PALE]), 0.6)
FIG = [(42, 56, "child"), (92, 78, "boy"), (140, 76, "girl"), (188, 80, "boy"), (236, 78, "girl"), (284, 76, "girl"), (334, 88, "lucia")]
for x, h, kind in FIG:
    c.glow(x + h * 0.2, gy(x) - h * (0.62 if kind != "lucia" else 0.95), h * (0.85 if kind != "lucia" else 1.15), Y, 0.62)
    c.ell(x + h * 0.25, gy(x) + 6, h * 0.55, 7, 0, mix(Y, WH, 0.45))
for _ in range(200):
    x = random.uniform(-10, 400); y = gy(x) + random.uniform(-4, 14); c.line([(x, y), (x + random.uniform(4, 12), y + random.uniform(-1, 1))], random.choice([ICE, B, PALE]), 0.5)
spruce(-14, 520, 330, G, True, 12); spruce(440, 540, 380, G, True, 13)                           # the near pair, framing
# ---- two birches; the train passes in front of them
for bx, bw in ((104, 15), (128, 8)):                                                           # birches
    c.rect(bx, -5, bx + bw, 600, WH, K, 0.7)
    for _ in range(int(90 * bw / 15)):
        y = random.uniform(0, 598); x0 = bx + random.uniform(0, bw * 0.6); c.line([(x0, y), (x0 + random.uniform(2, bw * 0.5), y + random.uniform(-0.6, 0.6))], K, random.choice([0.6, 1.0, 1.6]))
    c.line([(bx + bw - 2, 0), (bx + bw - 2, 598)], ICE, 1.2)
    for y0, sg in ((250, 1), (300, -1), (220, -1), (350, 1), (120, 1), (160, -1), (70, 1)):
        pts = [(bx + bw / 2 + sg * 46 * t, y0 - 38 * t + 16 * t * t) for t in [i / 8 for i in range(9)]]; c.taper(pts, 1.6, 0.5, K)
        for p in pts[3::2]: c.line([p, (p[0] + sg * 8, p[1] + 10)], K, 0.45)
# ---- the train
def star(x, y, r, col, a=0.0):
    c.poly([(x + (r if i % 2 == 0 else r * 0.42) * math.sin(a + i * math.pi / 5), y - (r if i % 2 == 0 else r * 0.42) * math.cos(a + i * math.pi / 5)) for i in range(10)], col, K, 0.4)
def flame(x, y, s):
    c.ell(x, y - 2.2 * s, 1.5 * s, 3.2 * s, 0, OR); c.ell(x, y - 1.7 * s, 0.8 * s, 2 * s, 0, Y); c.circ(x, y - 1.2 * s, 0.45 * s, WH)
def figure(x, h, kind, hair):
    y = gy(x) + 3; s = h / 78
    if kind == "child":
        c.poly([(x - 0.2 * h, y), (x - 0.16 * h, y - 0.62 * h), (x + 0.16 * h, y - 0.62 * h), (x + 0.22 * h, y)], DB, K, 0.6)
        c.line([(x - 0.17 * h, y - 0.36 * h), (x + 0.18 * h, y - 0.36 * h)], K, 1.6); c.rect(x - 0.03 * h, y - 0.4 * h, x + 0.03 * h, y - 0.32 * h, Y, K, 0.4)
        c.circ(x + 0.02 * h, y - 0.74 * h, 0.13 * h, SKIN, K, 0.5); c.circ(x + 0.08 * h, y - 0.75 * h, 0.9, K)
        c.poly([(x - 0.14 * h, y - 0.8 * h), (x + 0.16 * h, y - 0.8 * h), (x + 0.04 * h, y - 1.05 * h), (x - 0.2 * h, y - 1.12 * h), (x - 0.3 * h, y - 0.98 * h)], R, K, 0.6); c.circ(x - 0.3 * h, y - 0.97 * h, 2.6, WH, K, 0.4)
        c.rect(x - 0.15 * h, y - 0.83 * h, x + 0.17 * h, y - 0.78 * h, WH, K, 0.4)
        c.taper([(x + 0.1 * h, y - 0.56 * h), (x + 0.3 * h, y - 0.48 * h)], 5, 4, DB); c.circ(x + 0.32 * h, y - 0.47 * h, 2.4, R)                 # mitten
        c.line([(x + 0.32 * h, y - 0.46 * h), (x + 0.32 * h, y - 0.38 * h)], K, 0.6); c.lantern(x + 0.32 * h, y - 0.06 * h, 17, K)
        for dx in (-0.08, 0.1): c.rect(x + dx * h - 3, y - 1, x + dx * h + 4, y + 3, K)
        return
    gown = [(x - 0.12 * h, y - 0.78 * h), (x + 0.12 * h, y - 0.78 * h), (x + 0.17 * h, y - 0.4 * h), (x + 0.26 * h, y), (x - 0.24 * h, y)]
    c.poly(gown, WH, K, 0.7)
    for k in (-0.12, -0.02, 0.08, 0.17): c.line([(x + k * h * 0.5, y - 0.46 * h), (x + k * h, y - 2)], ICE, 0.7)
    c.poly([(x - 0.24 * h, y), (x - 0.12 * h, y - 0.78 * h), (x - 0.06 * h, y - 0.78 * h), (x - 0.14 * h, y)], PALE)                                # shaded back
    c.line([(x - 0.14 * h, y - 0.52 * h), (x + 0.16 * h, y - 0.5 * h)], R, 0.06 * h); c.poly([(x - 0.13 * h, y - 0.5 * h), (x - 0.07 * h, y - 0.5 * h), (x - 0.12 * h, y - 0.14 * h), (x - 0.19 * h, y - 0.16 * h)], R, K, 0.4)   # sash
    hx, hy, hr = x + 0.02 * h, y - 0.87 * h, 0.088 * h
    if hair and kind != "boy": c.poly([(hx - hr * 1.1, hy - hr * 0.6), (hx - hr * 1.9, hy + hr * 2.2), (hx - hr * 1.3, hy + hr * 4.2), (hx - hr * 0.2, hy + hr * 2.6), (hx + hr * 0.1, hy - hr)], hair, K, 0.4)
    c.circ(hx, hy, hr, SKIN, K, 0.5); c.arc(hx, hy, hr, math.pi * 0.75, math.pi * 1.75, hair, hr * 0.7); c.circ(hx + hr * 0.5, hy - hr * 0.05, 0.8, K); c.line([(hx + hr * 0.4, hy + hr * 0.5), (hx + hr * 0.75, hy + hr * 0.45)], R, 0.6)
    hand = (x + 0.2 * h, y - 0.58 * h)
    c.poly([(x + 0.02 * h, y - 0.76 * h), (x + 0.12 * h, y - 0.74 * h), (hand[0] + 2, hand[1] - 4), (hand[0], hand[1] + 6), (x + 0.02 * h, y - 0.56 * h)], WH, K, 0.6); c.circ(hand[0] + 2, hand[1], 0.035 * h, SKIN, K, 0.4)
    if kind == "boy":                                                                                                              # star boy: cone hat, star on a stick
        c.poly([(hx - hr * 1.1, hy - hr * 0.5), (hx + hr * 1.1, hy - hr * 0.5), (hx - hr * 0.1, hy - hr * 4.6)], WH, K, 0.6)
        for k, (dx, dy) in enumerate(((0, -1.2), (-0.3, -2.3), (0.2, -3.2))): star(hx + dx * hr, hy + dy * hr, hr * 0.5, Y)
        c.line([(hand[0] + 2, hand[1] + 8), (hand[0] + 5, hand[1] - 0.44 * h)], K, 1.6); c.line([(hand[0] + 2, hand[1] + 8), (hand[0] + 5, hand[1] - 0.44 * h)], CREAM, 0.8)
        star(hand[0] + 5, hand[1] - 0.47 * h, 0.1 * h, Y, 0.2)
    else:
        c.rect(hand[0] + 0.8, hand[1] - 0.2 * h, hand[0] + 3.6, hand[1], WH, K, 0.4); flame(hand[0] + 2.2, hand[1] - 0.2 * h, s * 1.3)
    if kind == "girl":                                                                                                             # tinsel in the hair
        for i in range(9): a = math.pi * (1.0 + i / 8); c.line([(hx + hr * 1.05 * math.cos(a), hy + hr * 1.05 * math.sin(a) - 1), (hx + hr * 1.5 * math.cos(a + 0.2), hy + hr * 1.5 * math.sin(a + 0.2) - 1)], Y, 0.9)
    if kind == "lucia":                                                                                                            # the crown
        c.rect(hx - hr * 1.15, hy - hr * 1.0, hx + hr * 1.15, hy - hr * 0.45, G, K, 0.5)
        for i in range(6): c.circ(hx - hr + i * hr * 0.4, hy - hr * 0.72, 1.0, R)
        for i in range(5):
            cx = hx - hr * 0.9 + i * hr * 0.45; c.rect(cx - 1.1, hy - hr * 2.5, cx + 1.1, hy - hr * 1.0, WH, K, 0.35); flame(cx, hy - hr * 2.5, s * 1.25)
    c.poly([(x + 0.05 * h, y), (x + 0.16 * h, y), (x + 0.2 * h, y + 3), (x + 0.05 * h, y + 3)], K)                                              # a shoe showing
for (x, h, kind), hair in zip(FIG, (K, BR, Y, K, OR, BR, Y)): figure(x, h, kind, hair)
# ---- foreground: drifts, hare and its tracks, birch, bullfinches, snow in the air
c.poly([(-5, 610)] + [(x, 548 + 12 * math.sin(x * 0.017 + 2) + 6 * math.sin(x * 0.06)) for x in range(-5, 406, 5)] + [(405, 610)], WH)
for _ in range(260):
    x = random.uniform(-10, 400); y = random.uniform(520, 600); L = random.uniform(10, 46)
    c.line([(x + L * t, y + 3 * math.sin(t * 3 + x)) for t in [i / 5 for i in range(6)]], random.choice([ICE, B, PALE]), 0.6)
for i in range(13):                                                                            # hare tracks: two long, two short
    t = i / 12; x, y = 120 + 190 * t, 594 - 40 * t ** 0.8
    for dx, dy, r in ((0, 0, 1.3), (3.4, 1.4, 1.3), (-4, 3, 1.0), (-5.6, 0.4, 1.0)): c.ell(x + dx * (1.6 - 0.6 * t), y + dy, r * (1.6 - 0.6 * t), r * 0.7, 0, B)
hx, hy, q = 318, 556, 1.9
c.ell(hx, hy, 11 * q, 8 * q, -0.2, WH, K, 0.8); c.circ(hx + 9 * q, hy - 8 * q, 5 * q, WH, K, 0.8); c.ell(hx + 8 * q, hy - 18 * q, 2 * q, 7.5 * q, -0.15, WH, K, 0.7); c.ell(hx + 11.5 * q, hy - 17 * q, 2 * q, 7 * q, 0.2, WH, K, 0.7)
c.circ(hx + 11 * q, hy - 9 * q, 1.6, K); c.circ(hx - 10 * q, hy - 1 * q, 3 * q, WH, K, 0.6); c.ell(hx + 3 * q, hy + 6 * q, 6 * q, 2.4 * q, 0, WH, K, 0.6); c.line([(hx + 8 * q, hy - 23 * q), (hx + 8.5 * q, hy - 25.4 * q)], K, 2.2)
c.arc(hx - 2, hy - 2, 9 * q, 2.2, 3.6, ICE, 1.0); c.arc(hx - 1, hy + 2, 12 * q, 0.4, 2.6, B, 0.7, ry=3 * q)
for sx, sy, sh in ((46, 590, 70), (226, 600, 54), (386, 598, 64)): spruce(sx, sy, sh, G, True, 6)           # saplings
for _ in range(90):                                                                            # dead grass through the snow
    x = random.choice([random.gauss(170, 22), random.gauss(270, 16), random.gauss(350, 20), random.gauss(90, 14)]); y = random.uniform(560, 604); h = random.uniform(10, 30); b = random.uniform(-0.6, 0.6)
    pts = [(x + b * h * t * t, y - h * t) for t in [i / 6 for i in range(7)]]; c.taper(pts, 0.9, 0.35, random.choice([OR, BR, mix(Y, K, 0.4), K]))
    if random.random() < 0.3: c.circ(pts[-1][0], pts[-1][1], 1.3, BR)
def finch(x, y, f=1):
    c.ell(x, y, 5.2, 4, 0, R, K, 0.5); c.circ(x + f * 3.6, y - 3.4, 3, K); c.poly([(x - f * 3, y - 2), (x - f * 10, y + 1.5), (x - f * 3, y + 2)], DB, K, 0.4); c.poly([(x + f * 6, y - 3.6), (x + f * 8.4, y - 3), (x + f * 6, y - 2.4)], K)
    c.ell(x - f * 1.5, y - 1.6, 3.6, 2, 0.2 * f, mix(K, B, 0.4)); c.circ(x + f * 4, y - 4, 0.5, WH)
finch(154, 238, 1); finch(84, 262, -1); finch(160, 322, -1)
for _ in range(210):
    x, y = random.uniform(0, 400), random.uniform(0, 600); c.circ(x, y, random.choice([0.5, 0.7, 0.9, 1.2]), WH)
c.save()

"""Night: the Cold Moon high in a ring of ice, a snowfield ruled with the long blue shadows of birches, and a hare listening."""
import math, random
from common import *
random.seed(2326)
ICE = mix(B, WH, 0.55); PALE = mix(B, WH, 0.8); DIM = mix(B, K, 0.4); DEEP = mix(B, K, 0.72); OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6)
HZ = 330
c = C(vgrad([(0, K), (0.4, K), (0.55, mix(B, K, 0.86)), (0.551, mix(B, K, 0.6)), (1, mix(B, K, 0.74))]))
MX, MY, MR = 236, 92, 21
# stars: winter figures near the moon — Orion below left, the Twins beside, Capella, Aldebaran, the Pleiades
for _ in range(420):
    x, y = random.uniform(0, 400), random.uniform(0, HZ - 8)
    if (x - MX) ** 2 + (y - MY) ** 2 < 55 ** 2 and random.random() < 0.8: continue
    c.circ(x, y, random.choice([0.3, 0.4, 0.4, 0.6, 0.85]), random.choice([WH, WH, ICE, B]))
def star(x, y, r, col=WH):
    c.line([(x - r * 3.4, y), (x + r * 3.4, y)], col, 0.4); c.line([(x, y - r * 3.4), (x, y + r * 3.4)], col, 0.4); c.circ(x, y, r + 1.1, DIM); c.circ(x, y, r, col)
ox, oy = 96, 214
for (dx, dy, r, col) in ((-22, -34, 1.8, mix(R, Y, 0.4)), (20, -40, 1.3, WH), (-16, 36, 1.2, WH), (26, 30, 1.9, ICE), (-5, -3, 1.2, WH), (1, 0, 1.2, WH), (7, 3, 1.2, WH), (3, 12, 0.8, mix(R, WH, 0.5)), (4, 17, 0.7, ICE)):
    star(ox + dx, oy + dy, r, col) if r > 1.5 else c.circ(ox + dx, oy + dy, r, col)
star(330, 40, 1.5); star(346, 62, 1.6, mix(Y, WH, 0.4)); star(150, 60, 1.6, mix(Y, R, 0.3)); star(196, 12, 1.9, mix(Y, WH, 0.5)); star(30, 292, 2.2, WH)
for dx, dy in ((0, 0), (3, -2), (-3, 1.5), (1.5, 3), (5, 1.5), (-1.5, -3)): c.circ(112 + dx, 26 + dy, 0.8, ICE)
# the 22-degree halo, with a brighter inner edge, and the moon itself
for k in range(360):
    a = 2 * math.pi * k / 360
    for rr, col, w in ((74, mix(R, K, 0.55), 0.5), (76, ICE, 0.75), (78.5, DIM, 0.6), (81, DEEP, 0.6)):
        if k % (1 if rr == 76 else 2) == 0: c.circ(MX + rr * math.cos(a) + random.uniform(-.5, .5), MY + rr * math.sin(a) + random.uniform(-.5, .5), w, col)
for r, col in ((MR + 12, DEEP), (MR + 7, DIM), (MR + 3, ICE)): c.circ(MX, MY, r, col)
moon(c, MX, MY, MR, WH, mix(ICE, K, 0.12), crater=ICE, ray=None, rot=0.3)
# ---- far side of the field: fir wood, a farm with one window lit
for x in range(-6, 406, 7):
    h = 26 + 16 * math.sin(x * 0.021 + 1) ** 2 + random.uniform(0, 12)
    for k in range(5):
        yy = HZ - h + k * h / 5; ww = 2 + k * 1.7
        c.poly([(x, yy - h / 5), (x - ww, yy + 2), (x + ww, yy + 2)], K, DIM if k < 4 else None, 0.4)
    c.line([(x - 1.5, HZ - h - 2), (x + 1.2, HZ - h + 5)], ICE, 0.6)
fx = 318
c.poly([(fx, HZ + 2), (fx, HZ - 14), (fx + 36, HZ - 14), (fx + 36, HZ + 2)], K, DIM, 0.5); c.poly([(fx - 3, HZ - 14), (fx + 6, HZ - 26), (fx + 30, HZ - 26), (fx + 39, HZ - 14)], PALE, DIM, 0.5)
c.poly([(fx + 8, HZ - 9), (fx + 14, HZ - 9), (fx + 14, HZ - 2), (fx + 8, HZ - 2)], Y); c.line([(fx + 11, HZ - 9), (fx + 11, HZ - 2)], K, 0.4)
c.poly([(fx + 24, HZ - 24), (fx + 24, HZ - 33), (fx + 28, HZ - 33), (fx + 28, HZ - 24)], K, DIM, 0.4)
c.taper([(fx + 26 + 10 * t * t, HZ - 34 - 40 * t) for t in [i / 10 for i in range(11)]], 1.0, 4.5, DEEP)
# ---- snow: moonlit bands following the lie of the land, sastrugi, sparkle
for i in range(150):
    t = (i / 150) ** 1.5; y = HZ + 3 + (600 - HZ) * t
    for _ in range(int(7 - 3 * t)):
        x = random.uniform(-20, 400); L = random.uniform(10, 50) * (0.5 + t)
        c.line([(x + L * s, y + 2.2 * math.sin(s * 3 + i * 0.3) * (0.5 + t)) for s in [k / 5 for k in range(6)]], random.choice([DIM, DIM, B, B, ICE]), 0.5 + 0.9 * t)
for i in range(40):                                                 # the moon's glitter path, straight under it
    t = i / 40; y = HZ + 4 + (600 - HZ) * t ** 1.3; hw = 12 + 46 * t
    for _ in range(5):
        x = MX + random.gauss(0, hw * 0.5); c.line([(x, y), (x + random.uniform(3, 9 + 10 * t), y)], random.choice([WH, PALE, ICE]), 0.6 + 0.8 * t)
for _ in range(240):
    t = random.random(); c.circ(random.uniform(0, 400), HZ + 4 + (600 - HZ) * t, 0.35 + 0.4 * t, WH)
# ---- birches with the moon behind them: each throws a shadow straight toward us, fanning from under the moon
def shadow(x, y, w, L):
    dx = (x - MX) * 0.9; n = 30
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        c.poly([(x + dx * t0 - w * (1 + 2.2 * t0), y + L * t0), (x + dx * t0 + w * (1 + 2.2 * t0), y + L * t0),
                (x + dx * t1 + w * (1 + 2.2 * t1), y + L * t1), (x + dx * t1 - w * (1 + 2.2 * t1), y + L * t1)], K)
def birch(x, y, h, w, lean=0.0):
    shadow(x, y, w * 0.5, (600 - y) * 1.1)
    pts = [(x + lean * t * t * h, y - h * t) for t in [i / 30 for i in range(31)]]
    c.taper(pts, w + 1.4, w * 0.3 + 1.2, K); c.taper(pts, w, w * 0.3, WH)
    c.taper([(p[0] - w * 0.3, p[1]) for p in pts], w * 0.4, 0.3, B)            # the side away from the moon
    for i in range(3, 30, 2):                                                  # bark bands
        px, py = pts[i]; ww = w * (1 - 0.7 * i / 30) * 0.5
        c.line([(px - ww, py), (px + ww * random.uniform(-0.2, 0.8), py + 0.6)], K, 1.0)
    def twig(px, py, L, a, wd, d):
        qx, qy = px + L * math.cos(a), py + L * math.sin(a)
        c.line([(px, py), (qx, qy)], DIM if wd < 0.8 else K, max(0.4, wd))
        if wd >= 0.8: c.line([(px + 0.5, py - 0.4), (qx + 0.5, qy - 0.4)], ICE, 0.35)
        if d:
            for s in (-1, 1): twig(qx, qy, L * random.uniform(0.6, 0.8), a + s * random.uniform(0.2, 0.5) + 0.12, wd * 0.65, d - 1)
    for i in range(11, 30, 3):
        px, py = pts[i]; s = random.choice([-1, 1])
        twig(px, py, h * 0.11 * (1.25 - i / 40), -1.57 + s * random.uniform(0.5, 1.0), w * 0.3 * (1 - i / 40) + 0.5, 4)
birch(60, 372, 300, 8, 0.04); birch(150, 352, 250, 5.5, -0.03); birch(350, 384, 330, 9.5, -0.05); birch(298, 346, 210, 4.6, 0.02); birch(10, 420, 380, 12, 0.02)
# fence line with snow caps running off to the farm, an owl on a post
for i in range(9):
    t = i / 8; x = 386 - 150 * t ** 0.7; y = 560 - (560 - HZ - 6) * t ** 0.55; hh = 46 * (1 - t) ** 1.3 + 4; ww = 3.4 * (1 - t) + 0.6
    c.poly([(x - ww, y), (x - ww, y - hh), (x + ww, y - hh), (x + ww, y)], K, DIM, 0.5); c.ell(x, y - hh - ww * 0.3, ww * 1.5, ww * 0.8, 0, WH)
    c.line([(x + ww, y - hh * 0.75), (x + ww * 0.5, y - hh)], ICE, 0.5)
    if i == 1:
        c.ell(x, y - hh - 15, 7, 11, 0, PALE, K, 0.5); c.circ(x, y - hh - 24, 6.5, WH, K, 0.5)
        for s in (-1, 1): c.circ(x + s * 2.6, y - hh - 24.5, 1.4, K); c.line([(x + s * 6, y - hh - 20), (x + s * 5, y - hh - 7)], DIM, 0.8)
        c.poly([(x - 1, y - hh - 22.5), (x + 1, y - hh - 22.5), (x, y - hh - 20)], OR)
        for k in range(6): c.line([(x - 4 + (k % 3) * 3.6, y - hh - 16 + (k // 3) * 5), (x - 2.6 + (k % 3) * 3.6, y - hh - 14.5 + (k // 3) * 5)], DIM, 0.5)
# ---- the hare, upright in the open, rim-lit; its track coming in from the wood
for k in range(15):
    t = k / 15; x, y = 276 - 80 * t - 40 * math.sin(t * 2.5), HZ + 12 + (492 - HZ - 12) * t; s = 0.5 + 1.2 * t
    for dx, dy in ((0, 0), (2.2, -1.2), (5, 1.4), (6.6, -1.6)): c.ell(x + dx * s, y + dy * s, 1.1 * s, 0.6 * s, 0, K)
hx, hy = 172, 508
dxs = (hx - MX) * 0.9 * 0.5
c.poly([(hx - 22, hy), (hx + 30, hy), (hx + 50 + dxs, hy + 92), (hx - 44 + dxs, hy + 92)], K)
c.ell(hx + 4, hy + 1, 32, 6, 0, K)
hare(c, hx, hy, 62, PALE, K, 1, K)
c.ell(hx - 4, hy - 17, 17, 11, 0.3, ICE); c.ell(hx + 10, hy - 30, 6, 16, 0.3, ICE)                       # shaded flank
c.poly([(hx + 21, hy - 92), (hx + 23, hy - 100), (hx + 25, hy - 92)], K)                                # black ear tips
for dy in (-1.5, 1): c.line([(hx + 37, hy - 54 + dy), (hx + 48, hy - 55 + dy * 2.5)], WH, 0.4)
# winter moths in the moonlight; frozen seed heads in the corner
for (x, y, s, a) in ((100, 318, 2.1, 0.3), (214, 262, 1.6, -0.4), (128, 440, 2.3, -0.2), (268, 452, 1.8, 0.5), (322, 212, 1.5, -0.6)):
    for sg in (-1, 1):
        c.ell(x + sg * 4 * s * math.cos(a), y + sg * 4 * s * math.sin(a) - 2 * s, 5 * s, 3 * s, a + sg * 0.5, PALE, DIM, 0.4)
        c.ell(x + sg * 3 * s * math.cos(a), y + sg * 3 * s * math.sin(a) + 2 * s, 3 * s, 2 * s, a - sg * 0.4, ICE)
    c.ell(x, y, 1.1 * s, 3.8 * s, a, BR, K, 0.3)
    for sg in (-1, 1): c.line([(x + sg * 0.6 * s, y - 3.4 * s), (x + sg * 3 * s, y - 7 * s)], ICE, 0.4); c.circ(x + sg * 5 * s * math.cos(a), y + sg * 5 * s * math.sin(a) - 2 * s, 0.8 * s, BR)
for _ in range(46):
    x = random.uniform(196, 330) if random.random() < 0.7 else random.uniform(60, 140); h = random.uniform(14, 46); b = random.uniform(-0.5, 0.5)
    pts = [(x + b * h * t * t, 602 - h * t) for t in [i / 7 for i in range(8)]]
    c.taper(pts, 0.9, 0.35, random.choice([DIM, ICE, B])); c.circ(pts[-1][0], pts[-1][1], 1.3, random.choice([WH, ICE]))
c.save()

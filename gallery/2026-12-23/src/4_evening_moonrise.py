"""Evening: the supermoon coming up enormous behind a hill town — roofs, chimneys, lit windows, winter branches against the disc."""
import math, random
from common import *
random.seed(1223)
OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); DR = mix(R, K, 0.35); PALE = mix(Y, WH, 0.55); DB = mix(B, K, 0.5); DK = mix(R, K, 0.82)
c = C(vgrad([(0, R), (0.5, R), (0.72, mix(R, OR, 0.6)), (0.84, OR), (1, OR)]))
# thin cloud bars and the first stars
for _ in range(34):
    y = random.uniform(8, 330); x = random.uniform(-40, 400); L = random.uniform(30, 120)
    c.line([(x, y), (x + L, y)], DR, random.uniform(0.6, 1.6))
for _ in range(70): c.circ(random.uniform(0, 400), random.uniform(0, 240), random.choice([0.4, 0.5, 0.8]), random.choice([WH, PALE, Y]))
# the moon: tilted as it rises, orange low down
MX, MY, MR = 222, 292, 158
c.circ(MX, MY, MR + 7, mix(R, OR, 0.55)); c.circ(MX, MY, MR + 3, OR)
moon(c, MX, MY, MR, Y, mix(OR, R, 0.35), crater=mix(OR, R, 0.5), ray=PALE, rot=-0.85)
for (lo, la, rd, _) in CRATERS:                                     # bright crater floors
    if rd > 1.3: c.poly(moon_circle(lo, la, rd * 0.6, MX, MY, MR, -0.85, n=14), PALE)
for i in range(26):                                                 # the lower limb reddened and banded by thick air
    yy = MY + MR - 110 + i * 4.4; hw = math.sqrt(max(0, MR ** 2 - (yy - MY) ** 2))
    if hw > 0: c.line([(MX - hw + 2, yy), (MX + hw - 2, yy)], mix(OR, R, 0.3 + i * 0.02), 0.5 + i * 0.07)
# ---- the town climbing its hill, back rows first
def house(x, y, w, h, roof, wall, win, chim=True, gable=False):
    if gable:
        c.poly([(x, y), (x, y - h), (x + w / 2, y - h - roof), (x + w, y - h), (x + w, y)], wall, K, 0.6)
        c.line([(x - 2, y - h + 1.5), (x + w / 2, y - h - roof - 1.5), (x + w + 2, y - h + 1.5)], DR, 3.0); c.line([(x - 2, y - h + 1.5), (x + w / 2, y - h - roof - 1.5), (x + w + 2, y - h + 1.5)], K, 1.8)
    else:
        c.poly([(x, y), (x, y - h), (x + w, y - h), (x + w, y)], wall, K, 0.6)
        c.poly([(x - 2, y - h), (x + 4, y - h - roof), (x + w - 4, y - h - roof), (x + w + 2, y - h)], K, DR, 0.6)
        for k in range(1, int(roof / 3.5)): c.line([(x + 1, y - h - k * 3.5), (x + w - 1, y - h - k * 3.5)], BR, 0.5)
    if chim:
        cx = x + w * random.choice([0.2, 0.75])
        c.poly([(cx, y - h - roof * 0.6), (cx, y - h - roof - 9), (cx + 6, y - h - roof - 9), (cx + 6, y - h - roof * 0.6)], K)
        for k in (1, 4): c.line([(cx + k, y - h - roof - 9), (cx + k, y - h - roof - 13)], K, 1.4)
        if random.random() < 0.6:
            sm = [(cx + 3 + 26 * t * t + 3 * math.sin(t * 8 + x), y - h - roof - 14 - 44 * t) for t in [i / 12 for i in range(13)]]
            c.taper(sm, 1.2, 6, DR); c.taper([(p[0] - 1, p[1]) for p in sm[:9]], 0.6, 2.2, BR)
    nx = max(1, int(w / 13)); ny = max(1, int(h / 16))
    for i in range(nx):
        for j in range(ny):
            wx = x + (i + 0.5) * w / nx; wy = y - h + (j + 0.5) * h / ny
            r = random.random()
            col = Y if r < win else (WH if r < win + 0.06 else (OR if r < win + 0.14 else None))
            c.poly([(wx - 3, wy - 4.5), (wx + 3, wy - 4.5), (wx + 3, wy + 4.5), (wx - 3, wy + 4.5)], col or DK, K, 0.4)
            if col: c.line([(wx, wy - 4.5), (wx, wy + 4.5)], K, 0.5); c.line([(wx - 3, wy), (wx + 3, wy)], K, 0.5)
            if col and random.random() < 0.15: c.poly([(wx - 1.5, wy + 4.5), (wx + 1.5, wy + 4.5), (wx + 1, wy), (wx - 1, wy)], K)   # someone at the window
def tree(x, y, L, a, w, depth, col):
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    c.line([(x, y), (x2, y2)], col, w)
    if depth == 0: return
    for s in (-1, 1): tree(x2, y2, L * random.uniform(0.62, 0.8), a + s * random.uniform(0.22, 0.55), max(0.45, w * 0.68), depth - 1, col)
    if random.random() < 0.45: tree(x2, y2, L * 0.6, a + random.uniform(-.2, .2), max(0.45, w * 0.6), depth - 1, col)
hill = lambda x: 372 - 62 * math.exp(-((x - 150) / 150) ** 2) + 14 * math.sin(x * 0.02)
c.poly([(0, 600)] + [(x, hill(x) + 6) for x in range(0, 401, 8)] + [(400, 600)], K)
# church on the crest, clock lit
cx0, cy0 = 150, hill(150) + 4
c.poly([(cx0 - 12, cy0), (cx0 - 12, cy0 - 92), (cx0 + 12, cy0 - 92), (cx0 + 12, cy0)], K); c.poly([(cx0 - 14, cy0 - 92), (cx0, cy0 - 150), (cx0 + 14, cy0 - 92)], K)
for s in (-1, 1): c.poly([(cx0 + s * 12, cy0 - 92), (cx0 + s * 12, cy0 - 106), (cx0 + s * 8, cy0 - 92)], K)
c.line([(cx0, cy0 - 150), (cx0, cy0 - 164)], K, 1.2); c.line([(cx0 - 4, cy0 - 158), (cx0 + 4, cy0 - 158)], K, 1.2)
c.circ(cx0, cy0 - 72, 7.5, PALE, K, 0.6); c.line([(cx0, cy0 - 72), (cx0, cy0 - 77.5)], K, 0.8); c.line([(cx0, cy0 - 72), (cx0 - 4, cy0 - 70)], K, 0.8)
for yy in (cy0 - 50, cy0 - 30): c.poly([(cx0 - 3, yy), (cx0 - 3, yy - 9), (cx0, yy - 13), (cx0 + 3, yy - 9), (cx0 + 3, yy)], OR)
c.poly([(cx0 + 12, cy0), (cx0 + 12, cy0 - 40), (cx0 + 70, cy0 - 40), (cx0 + 70, cy0)], K); c.poly([(cx0 + 10, cy0 - 40), (cx0 + 16, cy0 - 62), (cx0 + 66, cy0 - 62), (cx0 + 72, cy0 - 40)], K)
for k in range(4): c.poly([(cx0 + 22 + k * 12, cy0 - 8), (cx0 + 22 + k * 12, cy0 - 26), (cx0 + 25 + k * 12, cy0 - 31), (cx0 + 28 + k * 12, cy0 - 26), (cx0 + 28 + k * 12, cy0 - 8)], [B, Y, R, G][k], DK, 0.5)
tree(254, hill(254) + 4, 34, -1.5, 3.6, 7, K); tree(60, hill(60) + 6, 30, -1.62, 3.2, 7, K); tree(330, hill(330) + 4, 40, -1.45, 4.0, 7, K); tree(386, 380, 30, -1.7, 3, 6, K)
for row, (yb, n, hmin, hmax, win) in enumerate(((416, 10, 26, 40, 0.3), (462, 8, 34, 50, 0.36), (520, 7, 40, 60, 0.42))):
    x = -14 - row * 9
    while x < 400:
        w = random.uniform(30, 52); h = random.uniform(hmin, hmax)
        yy = yb + 10 * math.sin(x * 0.02 + row)
        house(x, yy, w, h, random.uniform(12, 20), random.choice([K, DK, mix(R, K, 0.66), mix(B, K, 0.8)]), win, gable=random.random() < 0.3)
        x += w + random.choice([0, 0, 3])
    c.poly([(0, yb + 12), (400, yb + 12), (400, yb + 30), (0, yb + 30)], K)
# wires with starlings, and a cat on a ridge
for (y0, y1, sag) in ((330, 352, 16), (338, 360, 18)):
    pts = [(x, y0 + (y1 - y0) * x / 400 + sag * math.sin(math.pi * x / 400)) for x in range(0, 401, 10)]; c.line(pts, K, 0.6)
    for p in pts[3:36:1]:
        if random.random() < 0.55: c.ell(p[0], p[1] - 2.6, 1.8, 2.8, 0.2, K); c.circ(p[0] + 0.8, p[1] - 5.6, 1.4, K)
for x in (2, 398): c.line([(x, 600), (x, 318)], K, 3.4); c.line([(x - 10, 328), (x + 10, 328)], K, 2.0)
# ---- the street in front: cobbles, lamps, an inn with its hanging sign, people going home
c.poly([(0, 536), (400, 536), (400, 600), (0, 600)], K)
for r in range(8):
    yy = 548 + r * 7
    for k in range(int(420 / (9 + r * 1.6)) + 2):
        xx = k * (9 + r * 1.6) + (r % 2) * 5 - 6
        c.ell(xx, yy, 3.6 + r * 0.6, 2.2 + r * 0.25, 0, None, DR if (k + r) % 3 else BR, 0.5)
for lx in (88, 310):
    c.line([(lx, 592), (lx, 492)], K, 2.4); c.line([(lx - 1, 592), (lx - 1, 500)], DR, 0.6)
    for r, col in ((15, mix(OR, K, 0.5)), (10, OR), (6, Y)): c.circ(lx, 486, r, col)
    c.poly([(lx - 5, 492), (lx - 6, 480), (lx, 474), (lx + 6, 480), (lx + 5, 492)], None, K, 1.0); c.circ(lx, 485, 2.4, WH)
    c.ell(lx, 590, 34, 7, 0, mix(OR, K, 0.55)); c.ell(lx, 590, 18, 3.6, 0, OR)
sx, sy = 196, 470                                                  # the inn sign: a hare
c.line([(sx - 26, sy - 16), (sx + 24, sy - 16)], K, 2.2); c.line([(sx - 26, sy - 16), (sx - 26, sy + 30)], K, 2.2)
for k in (-14, 14): c.line([(sx + k, sy - 16), (sx + k, sy - 10)], K, 0.9)
c.poly([(sx - 19, sy - 10), (sx + 19, sy - 10), (sx + 19, sy + 34), (sx - 19, sy + 34)], Y, K, 1.2); c.poly([(sx - 16, sy - 7), (sx + 16, sy - 7), (sx + 16, sy + 31), (sx - 16, sy + 31)], None, R, 0.7)
hare(c, sx - 4, sy + 27, 21, K, None, 1, Y)
c.circ(sx + 9, sy - 1, 3.2, WH, K, 0.4)
for (px, col, s) in ((130, R, 1), (142, B, 0.8), (250, WH, 1), (352, G, 1)):
    c.line([(px - 2 * s, 580), (px - 1 * s, 568)], K, 2.0 * s); c.line([(px + 3 * s, 580), (px + 1 * s, 568)], K, 2.0 * s)
    c.poly([(px - 4.5 * s, 570), (px + 4.5 * s, 570), (px + 4 * s, 552), (px - 4 * s, 552)], col, K, 0.5); c.circ(px, 580 - 31 * s if s < 1 else 548, 3.6 * s, OR, K, 0.4)
    c.ell(px + 6, 582, 12 * s, 2, 0, DK)
kx, ky = 286, 418
c.ell(kx, ky - 5, 8, 4.5, 0, K); c.circ(kx + 8, ky - 10, 3.8, K); c.poly([(kx + 5, ky - 12), (kx + 5.5, ky - 17), (kx + 8, ky - 13.5), (kx + 10.5, ky - 17), (kx + 11, ky - 12)], K)
c.line([(kx - 8, ky - 4), (kx - 15, ky - 9), (kx - 13, ky - 17)], K, 1.5); c.circ(kx + 7, ky - 10.5, 0.7, Y); c.circ(kx + 9.8, ky - 10.5, 0.7, Y)
c.save()

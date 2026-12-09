"""Afternoon: the market in the square at the last of the light, an hour before the stalls shut."""
import math, random
from common import *
random.seed(2412)
ICE = mix(B, WH, 0.8); SH = mix(B, WH, 0.5); IND = mix(B, K, 0.62); DBR = mix(R, K, 0.62); BRN = mix(mix(R, Y, 0.45), K, 0.5)
OR = mix(Y, R, 0.45); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.45); BUF = mix(Y, WH, 0.5); FACE = mix(OR, WH, 0.6); WOOD = mix(Y, R, 0.3)
c = C(R)
for k in range(7):                                             # long streaks of cloud in the red
    y0 = 18 + k * 22 + random.uniform(-5, 5)
    for j in range(3): c.line([(x, y0 + j * 3 + 4 * math.sin(x * 0.02 + k)) for x in range(random.randint(-40, 120), random.randint(250, 440), 8)], mix(R, Y, 0.3 + 0.1 * j) if k > 3 else mix(R, K, 0.25), 1.1)
c.circ(332, 196, 30, Y); c.circ(332, 196, 23, mix(Y, WH, 0.4))
# the far side of the square: gabled houses and the town-hall tower
def facade(x, w, top, wall, kind):
    base = 400; n = max(2, int(w / 15)); fl = int((base - top) / 26)
    c.rect(x, top, x + w, base, wall, K, 0.6)
    if kind == 0: gp = [(x, top), (x + w / 2, top - w * 0.62), (x + w, top)]
    elif kind == 1:
        st = 5; gp = [(x, top)]
        for i in range(st): gp += [(x + w / 2 * i / st, top - (i + 1) * w * 0.13), (x + w / 2 * (i + 1) / st, top - (i + 1) * w * 0.13)]
        gp += [(x + w - p[0] + x, p[1]) for p in reversed(gp)]
    else: gp = [(x, top)] + bez((x, top - w * 0.15), (x + w * 0.2, top - w * 0.3), (x + w * 0.3, top - w * 0.5), 6) + [(x + w / 2, top - w * 0.72)] + bez((x + w * 0.7, top - w * 0.5), (x + w * 0.8, top - w * 0.3), (x + w, top - w * 0.15), 6) + [(x + w, top)]
    c.poly(gp, wall, K, 0.6); c.line(gp[1:-1] if kind else gp, WH, 2.2)                # snow on the copings
    c.circ(x + w / 2, top - w * 0.2, 3.2, Y, K, 0.4)
    for j in range(fl):
        for i in range(n):
            wx = x + w * (i + 0.5) / n; wy = top + 6 + j * 26
            lit = random.random() < 0.7
            c.rect(wx - 3.6, wy, wx + 3.6, wy + 13, Y if lit else mix(wall, K, 0.5), K, 0.4)
            c.line([(wx, wy), (wx, wy + 13)], K, 0.4); c.line([(wx - 3.6, wy + 5), (wx + 3.6, wy + 5)], K, 0.4)
            c.line([(wx - 4.8, wy + 13.6), (wx + 4.8, wy + 13.6)], WH, 1.3)
            if lit and random.random() < 0.3: c.star(wx, wy + 8, 3, R, None, n=5)
x = -14
for w, top, wall, kind in ((58, 250, IND, 1), (44, 226, DBR, 0), (50, 262, mix(B, K, 0.3), 2), (0, 0, None, 9), (52, 244, DBR, 1), (46, 268, IND, 0), (56, 236, mix(R, K, 0.4), 2), (50, 256, IND, 1)):
    if kind == 9:                                               # the tower
        c.rect(x, 150, x + 44, 400, mix(R, K, 0.45), K, 0.6); c.poly([(x - 3, 150), (x + 47, 150), (x + 30, 118), (x + 22, 60), (x + 14, 118)], IND, K, 0.6)
        c.poly([(x - 3, 150), (x + 14, 118), (x + 22, 60), (x + 19, 118), (x + 8, 150)], WH)
        c.circ(x + 22, 182, 15, WH, K, 0.8)
        for a in range(12): c.line([(x + 22 + 12 * math.cos(a * .5236), 182 + 12 * math.sin(a * .5236)), (x + 22 + 14 * math.cos(a * .5236), 182 + 14 * math.sin(a * .5236))], K, 0.7)
        c.line([(x + 22, 182), (x + 28, 190)], K, 1.3); c.line([(x + 22, 182), (x + 13, 176)], K, 0.8)       # twenty to four
        for j in range(4): c.poly([(x + 16, 222 + j * 40), (x + 16, 210 + j * 40), (x + 22, 204 + j * 40), (x + 28, 210 + j * 40), (x + 28, 222 + j * 40)], Y, K, 0.4)
        c.line([(x + 22, 60), (x + 22, 46)], K, 0.8); c.poly([(x + 22, 46), (x + 33, 50), (x + 22, 54)], Y, K, 0.4)
        x += 44
    else: facade(x, w, top, wall, kind); x += w
# strings of lights across the square
for x0, y0, x1, y1 in ((0, 250, 200, 132), (400, 240, 200, 132), (0, 330, 200, 150), (400, 322, 200, 150), (153, 160, 0, 200)):
    pts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 30 * math.sin(math.pi * t)) for t in [i / 22 for i in range(23)]]
    c.line(pts, K, 0.5)
    for i, p in enumerate(pts[1:-1]): c.circ(p[0], p[1] + 1.6, 1.7, [Y, WH, Y, G][i % 4], K, 0.3)
# the tree
tx, ty = 200, 452
c.rect(tx - 6, ty - 30, tx + 6, ty, BRN, K, 0.5)
for k in range(11):
    yy = ty - 22 - k * 27; ww = 88 - k * 7.4; hh = 46
    pts = [(tx - ww, yy)] + [(tx - ww + 2 * ww * i / 12, yy + (5 if i % 2 else -3) + 4 * math.sin(i + k)) for i in range(1, 12)] + [(tx + ww, yy), (tx + ww * 0.25, yy - hh), (tx - ww * 0.25, yy - hh)]
    c.poly(pts, DG if k % 2 else G, K, 0.6)
    for i in range(14):                                         # needles
        bx = tx - ww * 0.9 + 1.8 * ww * i / 13
        c.line([(tx + (bx - tx) * 0.3, yy - hh * 0.8), (bx, yy - 2)], K if k % 2 else DG, 0.45)
    c.poly([(tx - ww, yy), (tx - ww * 0.55, yy - hh * 0.42), (tx - ww * 0.25, yy - hh * 0.9), (tx - ww * 0.38, yy - hh * 0.3), (tx - ww * 0.75, yy - 2)], WH)   # snow on the weather side
    for i in range(int(ww / 6)):
        bx = tx - ww * 0.85 + 1.7 * ww * (i + 0.5) / int(ww / 6); by = yy - 3 - 10 * abs(math.sin(i * 1.7 + k))
        c.circ(bx, by, 2.6, [R, Y, WH, R, Y][(i + k) % 5], K, 0.35); c.circ(bx - 0.8, by - 0.8, 0.7, WH)
c.star(tx, ty - 334, 15, Y, K, 0.5, folds=OR)
# snow on the ground, trodden
c.rect(0, 398, 400, 600, WH)
for k in range(60):
    y0 = random.uniform(402, 600); x0 = random.uniform(-20, 380); c.line([(x0 + i * 5, y0 + 2 * math.sin(i + k)) for i in range(random.randint(3, 10))], ICE if k % 3 else SH, 0.7)
def person(x, y, h, coat, hat, child=False):
    c.ell(x + h * 0.12, y, h * 0.2, h * 0.035, 0, SH)
    c.rect(x - h * 0.09, y - h * 0.4, x - h * 0.015, y, K); c.rect(x + h * 0.015, y - h * 0.4, x + h * 0.09, y, K)
    c.poly([(x - h * 0.15, y - h * 0.28), (x + h * 0.15, y - h * 0.28), (x + h * 0.11, y - h * 0.8), (x - h * 0.11, y - h * 0.8)], coat, K, 0.45)
    for s_ in (-1, 1): c.line([(x + s_ * h * 0.12, y - h * 0.76), (x + s_ * h * 0.17, y - h * 0.45)], K, h * 0.06); c.line([(x + s_ * h * 0.12, y - h * 0.76), (x + s_ * h * 0.17, y - h * 0.47)], coat, h * 0.035)
    c.circ(x, y - h * 0.88, h * 0.085, FACE, K, 0.4)
    c.poly([(x - h * 0.095, y - h * 0.9), (x + h * 0.095, y - h * 0.9), (x + h * 0.03, y - h * 1.04), (x - h * 0.06, y - h * 1.0)], hat, K, 0.35); c.circ(x + h * 0.03, y - h * 1.04, h * 0.03, WH, K, 0.3)
    c.line([(x - h * 0.1, y - h * 0.79), (x + h * 0.1, y - h * 0.79)], hat, h * 0.045)
    if child: c.line([(x + h * 0.17, y - h * 0.47), (x + h * 0.3, y - h * 1.5)], K, 0.4); c.ell(x + h * 0.3, y - h * 1.7, h * 0.16, h * 0.2, 0, Y, K, 0.4)
COATS = [B, IND, G, DG, BRN, DBR, K, mix(B, WH, 0.3), OR, mix(G, K, 0.25)]
def stall(x, y, w, h, sign, goods, s=1.0):
    c.rect(x, y - h, x + w, y, mix(BRN, K, 0.3), K, 0.6)                                       # the dark inside
    c.rect(x + 3 * s, y - h * 0.86, x + w - 3 * s, y - h * 0.42, Y)                            # lamplight
    for i in range(int(w / (9 * s))):                                                           # stock on the back shelves
        gx = x + 6 * s + i * 9 * s
        for j in range(2):
            gy = y - h * 0.62 - j * 11 * s
            if goods == 0: c.rect(gx - 2 * s, gy - 7 * s, gx + 2 * s, gy, [R, G, IND, DBR][(i + j) % 4], K, 0.3); c.rect(gx - 1 * s, gy - 9.5 * s, gx + 1 * s, gy - 7 * s, WH, K, 0.3)
            elif goods == 1: c.ell(gx, gy - 3 * s, 4 * s, 3 * s, 0, [OR, BRN, WOOD][(i + j) % 3], K, 0.35); c.line([(gx - 2 * s, gy - 4 * s), (gx + 2 * s, gy - 2.5 * s)], WH, 0.5)
            elif goods == 2: c.star(gx, gy - 4 * s, 4 * s, [R, WH, R, OR][(i + j) % 4], K, 0.3, n=5 + (i % 2) * 3)
            else: c.circ(gx, gy - 3.5 * s, 3.4 * s, [R, G, B, OR, WH][(i * 2 + j) % 5], K, 0.35); c.line([(gx, gy - 7 * s), (gx, gy - 10 * s)], K, 0.35)
        c.line([(x + 3 * s, y - h * 0.62 + 0.5), (x + w - 3 * s, y - h * 0.62 + 0.5)], K, 0.6)
    px = x + w * 0.5; c.circ(px, y - h * 0.5, 5 * s, FACE, K, 0.4); c.poly([(px - 5.5 * s, y - h * 0.53), (px + 5.5 * s, y - h * 0.53), (px, y - h * 0.5 - 11 * s)], G, K, 0.35)   # the stallholder
    c.rect(px - 8 * s, y - h * 0.44, px + 8 * s, y - h * 0.36, DG, K, 0.35)
    c.rect(x - 2 * s, y - h * 0.4, x + w + 2 * s, y, WOOD, K, 0.6)                              # counter front, planked
    for i in range(1, int(w / (7 * s))): c.line([(x + i * 7 * s, y - h * 0.38), (x + i * 7 * s, y)], BRN, 0.6)
    c.rect(x - 4 * s, y - h * 0.42, x + w + 4 * s, y - h * 0.35, WH, K, 0.5)
    for i in range(int(w / (11 * s))):                                                          # things on the counter
        gx = x + 8 * s + i * 11 * s
        if goods == 0: c.poly([(gx - 3 * s, y - h * 0.42), (gx + 3 * s, y - h * 0.42), (gx + 2.2 * s, y - h * 0.42 - 6 * s), (gx - 2.2 * s, y - h * 0.42 - 6 * s)], WH, K, 0.35); c.line([(gx, y - h * 0.42 - 7 * s), (gx + 1.5 * s, y - h * 0.42 - 12 * s)], ICE, 0.8)
        else: c.poly([(gx - 4 * s, y - h * 0.42), (gx + 4 * s, y - h * 0.42), (gx, y - h * 0.42 - 8 * s)], [BUF, OR, WH][i % 3], K, 0.35)
    aw = [(x - 8 * s, y - h * 0.86), (x + w + 8 * s, y - h * 0.86), (x + w + 2 * s, y - h * 1.22), (x - 2 * s, y - h * 1.22)]
    n = int(w / (8 * s)) + 2
    for i in range(n):                                                                          # the striped awning and its scallops
        a0, a1 = lerp(aw[0], aw[1], i / n), lerp(aw[0], aw[1], (i + 1) / n); b0, b1 = lerp(aw[3], aw[2], i / n), lerp(aw[3], aw[2], (i + 1) / n)
        col = R if i % 2 else WH
        c.poly([a0, a1, b1, b0], col); c.poly(bez(a0, ((a0[0] + a1[0]) / 2, a0[1] + 9 * s), a1, 8), col, K, 0.4)
    c.line(aw + [aw[0]], K, 0.6); c.poly([aw[3], aw[2], (aw[2][0] - 2, aw[2][1] - 4 * s), (aw[3][0] + 2, aw[3][1] - 4 * s)], WH, K, 0.4)
    if sign:
        c.rect(x + w * 0.1, y - h * 1.2, x + w * 0.9, y - h * 1.02, BUF, K, 0.5); c.text(x + w * 0.5, y - h * 1.11, sign, 9.5 * s, K, font="DejaVuSans-Bold.ttf")
    for i in range(3): c.line([(x + w * (0.2 + i * 0.3), y - h * 0.86), (x + w * (0.2 + i * 0.3), y - h * 0.78)], K, 0.4); c.star(x + w * (0.2 + i * 0.3), y - h * 0.74, 3.4 * s, Y, K, 0.3, folds=OR)
# back row of stalls, a crowd, front row cropped by the frame
for i, (sx, g) in enumerate(((-18, 1), (58, 3), (262, 0), (338, 2))): stall(sx, 448, 72, 52, None, g, 0.72)
ppl = [(random.uniform(0, 400), random.uniform(456, 500)) for _ in range(34)]
for i, (px, py) in enumerate(sorted(ppl, key=lambda p: p[1])):
    hh = 30 + (py - 450) * 0.34
    person(px, py, hh * (0.62 if i % 6 == 0 else 1), random.choice(COATS), random.choice([R, Y, G, B, WH, R]), child=(i % 6 == 0 and i % 12 == 0))
stall(-30, 604, 150, 104, "MARONI", 1, 1.35); stall(132, 610, 140, 106, "GLÜHWEIN", 0, 1.35); stall(284, 604, 150, 104, "STERNE", 2, 1.35)
for px, py, hh in ((126, 598, 64), (276, 600, 60), (20, 600, 0)):
    if hh: person(px, py, hh, random.choice(COATS), R)
for _ in range(240):                                           # first flakes
    x, y = random.uniform(0, 400), random.uniform(0, 600); c.circ(x, y, random.choice([0.6, 0.8, 1.1]), WH if y < 400 else ICE)
c.save()

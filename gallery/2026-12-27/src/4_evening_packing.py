"""Evening: a still life on close packing — stacked oranges, a split pomegranate, honeycomb, peas, by candlelight."""
import math, random
from common import *
random.seed(74)
c = C(R)
DR = mix(R, K, 0.35); WOOD = mix(BRN, K, 0.25); HON = mix(Y, R, 0.25)
# wallpaper: a hexagonal diaper
for j in range(-1, 34):
    for i in range(-1, 20):
        x, y = i * 24 + (12 if j % 2 else 0), j * 13.86
        c.line([(x + 8 * math.cos(a), y + 8 * math.sin(a)) for a in [math.pi / 6 + k * math.pi / 3 for k in range(7)]], mix(R, K, 0.62), 0.9)
        if (i + j * 2) % 5 == 0: c.circ(x, y, 1.3, ORG)
# window: leaded panes, blue dusk, snow coming down
WX0, WY0, WX1, WY1 = 232, 26, 372, 216
c.poly([(WX0 - 9, WY0 - 9), (WX1 + 9, WY0 - 9), (WX1 + 9, WY1 + 14), (WX0 - 9, WY1 + 14)], WOOD, K, 1.0)
c.poly([(WX0, WY0), (WX1, WY0), (WX1, WY1), (WX0, WY1)], B, K, 0.8)
c.poly([(WX0, WY1), (WX0, WY1 - 30)] + [(WX0 + i * 10, WY1 - 30 - 10 * math.sin(i * 0.5) - (16 if 5 < i < 9 else 0)) for i in range(15)] + [(WX1, WY1)], DKB)
c.poly([(302, WY1 - 34), (302, WY1 - 70), (308, WY1 - 86), (314, WY1 - 70), (314, WY1 - 34)], K); c.circ(308, WY1 - 56, 1.6, Y)
for _ in range(70): c.circ(random.uniform(WX0 + 2, WX1 - 2), random.uniform(WY0 + 2, WY1 - 2), random.choice([0.7, 1, 1.4]), WH)
crystal(c, 268, 92, 15, 41, WH, ICE); crystal(c, 338, 138, 11, 17, WH); crystal(c, 330, 64, 13, 5, Y, Y, mix(Y, R, 0.3))
for k in range(-12, 14):
    for s in (-1, 1):
        x0 = (WX0 + WX1) / 2 + k * 20
        pts = [(x0 + s * (y - WY0) * 0.55, y) for y in (WY0, WY1)]
        # clip to window
        (xa, ya), (xb, yb) = pts
        seg = []
        for t in [i / 40 for i in range(41)]:
            x, y = xa + (xb - xa) * t, ya + (yb - ya) * t
            if WX0 <= x <= WX1: seg.append((x, y))
        if len(seg) > 1: c.line([seg[0], seg[-1]], K, 0.9)
c.line([((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], WOOD, 4); c.line([(WX0, 120), (WX1, 120)], WOOD, 4)
c.poly([(WX0 - 14, WY1 + 6), (WX1 + 14, WY1 + 6), (WX1 + 14, WY1 + 16), (WX0 - 14, WY1 + 16)], mix(WOOD, ORG, 0.3), K, 0.8)
# ---- table
TY = 438
c.poly([(0, TY), (400, TY), (400, 600), (0, 600)], WOOD); c.line([(0, TY), (400, TY)], K, 1.4)
for i in range(-6, 14):
    c.line([(200 + (i * 40 - 200) * 0.82, TY), (200 + (i * 40 - 200) * 1.5, 600)], K, 0.6)
for _ in range(140):
    y = random.uniform(TY + 3, 598); x = random.uniform(0, 400); c.line([(x, y), (x + random.uniform(8, 30), y)], random.choice([K, BRN, mix(BRN, ORG, 0.4)]), 0.5)
# ---- candle in a brass stick, on the left at the back
c.ell(46, 452, 28, 6, 0, K); c.ell(46, 448, 26, 6, 0, HON, K, 0.8); c.ell(46, 446, 14, 3.4, 0, mix(Y, WH, 0.4), K, 0.5)
c.poly([(38, 446), (40, 418), (36, 410), (36, 402), (56, 402), (56, 410), (52, 418), (54, 446)], HON, K, 0.8); c.line([(43, 444), (44, 406)], mix(Y, WH, 0.6), 1.6)
c.poly([(38, 402), (38, 300), (54, 300), (54, 402)], WH, K, 0.8); c.line([(50, 304), (50, 400)], ICE, 2.2)
c.taper([(41, 300), (40, 318), (42, 330)], 3, 1.5, WH); c.line([(46, 300), (46, 292)], K, 1.0)
for r, col in ((58, mix(R, Y, 0.22)), (44, mix(R, Y, 0.45)), (30, mix(Y, R, 0.25)), (19, Y)): c.circ(46, 278, r, col)
for k in range(28):
    a = k * 6.2832 / 28; c.line([(46 + 62 * math.cos(a), 278 + 62 * math.sin(a)), (46 + (72 + 8 * (k % 2)) * math.cos(a), 278 + (72 + 8 * (k % 2)) * math.sin(a))], ORG, 0.8)
c.poly([(46, 256)] + [(46 + 7 * math.sin(t * math.pi) * (1 if s > 0 else -1), 256 + 36 * t) for s in (1, -1) for t in ([i / 10 for i in range(11)] if s > 0 else [i / 10 for i in range(10, -1, -1)])], WH, ORG, 1.0)
c.ell(46, 286, 2.6, 6, 0, B)
# ---- the pyramid of oranges: 16 + 9 + 4 + 1, each resting in the hollow of four
RO = 25; balls = []
for k in range(4):
    for i in range(4 - k):
        for j in range(4 - k):
            X, Yd, Z = (i + k / 2) * 2 * RO, (j + k / 2) * 2 * RO, k * RO * math.sqrt(2)
            balls.append((-Yd, Z, 70 + X + Yd * 0.3, 470 - Z - Yd * 0.27 + 24, (i * 7 + j * 3 + k) % 5))
c.ell(170, 494, 150, 16, 0, K)
def orange(x, y, r, sd):
    c.circ(x, y, r + 0.9, K)
    c.circ(x, y, r, mix(R, K, 0.25)); c.circ(x - r * 0.1, y - r * 0.1, r * 0.9, mix(ORG, R, 0.45)); c.circ(x - r * 0.2, y - r * 0.2, r * 0.74, ORG)
    c.circ(x - r * 0.33, y - r * 0.33, r * 0.45, mix(ORG, Y, 0.5)); c.circ(x - r * 0.42, y - r * 0.42, r * 0.2, Y); c.circ(x - r * 0.46, y - r * 0.46, r * 0.08, WH)
    g = random.Random(sd * 99 + int(x))
    for _ in range(26):
        a, q = g.uniform(0, 6.283), r * 0.88 * math.sqrt(g.random()); c.circ(x + q * math.cos(a), y + q * math.sin(a), 0.5, mix(R, K, 0.2) if q > r * 0.5 else R)
    if sd == 0:
        sx, sy = x + r * 0.3, y - r * 0.45
        for k in range(5): a = k * 1.2566; c.line([(sx, sy), (sx + 3.4 * math.cos(a), sy + 3.4 * math.sin(a))], DKG, 1.0)
        c.circ(sx, sy, 1.3, G)
    elif sd == 3: c.circ(x + r * 0.35, y + r * 0.3, 1.6, mix(R, K, 0.4))
for _, _, x, y, sd in sorted(balls): orange(x, y, RO, sd)
c.poly([(176, 346), (196, 322), (224, 320), (210, 340), (192, 350)], G, K, 0.7); c.line([(178, 346), (220, 323)], DKG, 0.8)   # a leaf on the top one
# six, three and one: limes stacked the other way, as a tetrahedron
lm = []
for k in range(3):
    for i in range(3 - k):
        for j in range(3 - k - i):
            X, Yd, Z = (i + j / 2 + k / 2) * 26, (j * 0.866 + k * 0.289) * 26, k * 26 * 0.816
            lm.append((-Yd, Z, 34 + X + Yd * 0.25, 546 - Z - Yd * 0.4))
c.ell(66, 552, 46, 8, 0, K)
for _, _, x, y in sorted(lm):
    c.circ(x, y, 13.8, K); c.circ(x, y, 13, DKG); c.circ(x - 1.5, y - 1.5, 11, G); c.circ(x - 4, y - 4, 6, mix(G, Y, 0.5)); c.circ(x - 5.5, y - 5.5, 2, mix(Y, WH, 0.5))
# ---- honeycomb in its frame, leaning on the wall
HX, HY, HW, HH = 286, 262, 104, 150
c.poly([(HX - 7, HY - 7), (HX + HW + 7, HY - 7), (HX + HW + 10, HY + HH + 26), (HX - 10, HY + HH + 26)], mix(WOOD, ORG, 0.35), K, 1.0)
c.poly([(HX, HY), (HX + HW, HY), (HX + HW + 2, HY + HH + 18), (HX - 2, HY + HH + 18)], mix(BRN, K, 0.4), K, 0.7)
hr = 7.4
for j in range(15):
    for i in range(9):
        x, y = HX + 8 + i * hr * 1.732 + (hr * 0.866 if j % 2 else 0), HY + 9 + j * hr * 1.5
        if x > HX + HW - 5: continue
        d = math.hypot(x - (HX + 40), y - (HY + 60))
        hexp = [(x + hr * 0.94 * math.cos(a), y + hr * 0.94 * math.sin(a)) for a in [math.pi / 6 + k * math.pi / 3 for k in range(6)]]
        if d < 38 + 9 * math.sin(i * 2 + j): 
            c.poly(hexp, mix(Y, WH, 0.3), HON, 0.9); c.line([(x - 2, y - 1), (x + 2, y + 1)], HON, 0.5)                # capped
        elif (i * 3 + j * 5) % 7 == 0: c.poly(hexp, K, Y, 1.0)                                                         # empty
        else:
            c.poly(hexp, mix(ORG, R, 0.3), Y, 1.0); c.circ(x - 1.6, y - 1.8, 1.3, Y)                                   # brimming
def bee(x, y, ang, sc=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + (u * ca - v * sa) * sc, y + (u * sa + v * ca) * sc)
    for s in (-1, 1): c.ell(*P(-2, s * 6), 7.5 * sc, 3.2 * sc, ang + s * 0.8, WH, K, 0.4)
    c.ell(*P(-5, 0), 7.5 * sc, 5 * sc, ang, Y, K, 0.5)
    for u in (-9, -5.5, -2): c.line([P(u, -4.2), P(u, 4.2)], K, 1.5 * sc)
    c.circ(*P(4, 0), 4.2 * sc, K); c.circ(*P(8.3, 0), 3 * sc, K)
    for s in (-1, 1): c.line([P(10, s * 1.5), P(14, s * 4)], K, 0.5)
bee(330, 300, 0.7, 1.0); bee(308, 386, -2.2, 0.9); bee(214, 250, -0.5, 0.8)
for i in range(7): c.circ(HX + 30 + i * 0.4, HY + HH + 22 + i * 4.2, 2.2 - i * 0.15, HON)                               # a drip
# ---- the pomegranate, split: seeds packed into rhombic faces
def pome(x, y, r, a0):
    c.ell(x + 4, y + r * 0.85, r * 1.1, r * 0.25, 0, K)
    c.circ(x, y, r + 1, K); c.circ(x, y, r, mix(R, K, 0.3)); c.circ(x, y, r - 4.5, mix(BUFF, WH, 0.4), K, 0.5)
    for k in range(5):
        a = a0 + k * 1.2566; c.line([(x, y), (x + (r - 5) * math.cos(a), y + (r - 5) * math.sin(a))], mix(BUFF, WH, 0.4), 4.5)
    s = 5.0
    for j in range(-9, 10):
        for i in range(-9, 10):
            px, py = x + i * s + (s / 2 if j % 2 else 0), y + j * s * 0.866; d = math.hypot(px - x, py - y)
            if d > r - 8 or d < 4: continue
            ang = (math.atan2(py - y, px - x) - a0) % 1.2566
            if min(ang, 1.2566 - ang) * d < 3.2: continue
            c.poly([(px + 2.7 * math.cos(q), py + 2.7 * math.sin(q)) for q in [math.pi / 6 + k * math.pi / 3 for k in range(6)]], R if (i + j) % 3 else mix(R, K, 0.25), K, 0.35)
            c.circ(px - 0.8, py - 0.8, 0.75, WH if (i * j) % 2 == 0 else mix(R, WH, 0.5))
pome(318, 512, 44, 0.3)
c.circ(232, 536, 31, K); c.circ(232, 536, 30, mix(R, K, 0.22)); c.circ(224, 528, 20, R); c.circ(219, 522, 9, mix(R, Y, 0.3)); c.circ(216, 519, 3, WH)
c.poly([(250, 506), (262, 494), (260, 504), (270, 502), (262, 510), (268, 518), (256, 514)], mix(R, K, 0.4), K, 0.7)
for dx, dy in ((0, 0), (11, 5), (-9, 7), (4, 13), (20, 14), (-14, -4)): 
    c.circ(270 + dx, 568 + dy, 3.6, R, K, 0.5); c.circ(269 + dx, 567 + dy, 1, WH)
# ---- peas in the pod, and an open book with the packing drawn out
pod = [(22 + 120 * t, 574 - 16 * math.sin(math.pi * t) + 8 * t) for t in [i / 20 for i in range(21)]]
c.poly(pod + [(p[0], p[1] + 22 * math.sin(math.pi * i / 20) + 2) for i, p in list(enumerate(pod))[::-1]], DKG, K, 0.8)
c.poly(pod + [(p[0], p[1] + 9 * math.sin(math.pi * i / 20) + 1) for i, p in list(enumerate(pod))[::-1]], G, K, 0.5)
for i in range(2, 19, 2):
    px, py = pod[i][0], pod[i][1] + 10 * math.sin(math.pi * i / 20) + 1
    c.circ(px, py, 6.2, mix(G, Y, 0.45), K, 0.6); c.circ(px - 1.8, py - 1.8, 1.6, mix(Y, WH, 0.5))
c.circ(160, 588, 6.2, mix(G, Y, 0.45), K, 0.6); c.circ(158.2, 586.2, 1.6, mix(Y, WH, 0.5))
c.save()

"""Afternoon: a harbour drained by the spring tide — weed-hung quay wall, boats on the mud, the tide gauge reading nearly nothing."""
import math, random
from common import *
random.seed(2026)
OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.5); DB = mix(B, K, 0.5); ICE = mix(B, WH, 0.55)
STONE = mix(mix(Y, K, 0.35), WH, 0.5); GREY = mix(K, WH, 0.55); OLIVE = mix(G, mix(Y, K, 0.4), 0.5); PK = mix(R, WH, 0.5)
QT, WB = 168, 352                                               # quay top, wall base
c = C(vgrad([(0, ICE), (0.2, mix(ICE, WH, 0.7)), (0.28, WH), (1, WH)]))
# winter sky: flat stratus bars, gulls
for i in range(9): c.line([(random.uniform(-40, 200), 14 + i * 9), (random.uniform(220, 440), 14 + i * 9)], WH, 2.2)
# ---- the quay top: a terrace of cottages, a net loft with a hare weathervane, lamp, bollards, pots
x = -6
for i, (w, h, col) in enumerate(((52, 62, WH), (44, 70, PK), (50, 58, Y), (46, 74, ICE), (56, 64, WH), (42, 68, mix(G, WH, 0.5)), (50, 60, PK), (60, 72, WH), (40, 62, Y))):
    c.poly([(x, QT), (x, QT - h), (x + w, QT - h), (x + w, QT)], col, K, 0.7)
    c.poly([(x - 2, QT - h), (x + 5, QT - h - 16), (x + w - 5, QT - h - 16), (x + w + 2, QT - h)], DB if i % 2 else BR, K, 0.7)
    for k in range(4): c.line([(x, QT - h - 4 - k * 4), (x + w, QT - h - 4 - k * 4)], K, 0.3)
    c.poly([(x + w * 0.7, QT - h - 14), (x + w * 0.7, QT - h - 26), (x + w * 0.7 + 7, QT - h - 26), (x + w * 0.7 + 7, QT - h - 14)], BR, K, 0.5)
    for (fx, fy) in ((0.22, 0.72), (0.68, 0.72), (0.68, 0.3)):
        wx, wy = x + w * fx, QT - h * fy
        c.poly([(wx - 5, wy - 7), (wx + 5, wy - 7), (wx + 5, wy + 7), (wx - 5, wy + 7)], DB if (i + int(fx * 9)) % 3 else Y, K, 0.6); c.line([(wx, wy - 7), (wx, wy + 7)], WH, 0.5); c.line([(wx - 5, wy), (wx + 5, wy)], WH, 0.5)
    c.poly([(x + w * 0.14, QT), (x + w * 0.14, QT - 20), (x + w * 0.34, QT - 20), (x + w * 0.34, QT)], [R, B, G, BR][i % 4], K, 0.6)
    x += w
c.poly([(292, QT), (292, QT - 44), (316, QT - 62), (340, QT - 44), (340, QT)], K); c.poly([(295, QT), (295, QT - 43), (316, QT - 58), (337, QT - 43), (337, QT)], BR)
for k in range(8): c.line([(295 + k * 6, QT), (295 + k * 6, QT - 44)], K, 0.5)
c.poly([(308, QT), (308, QT - 24), (324, QT - 24), (324, QT)], K)
c.line([(316, QT - 62), (316, QT - 84)], K, 1.0); c.line([(306, QT - 76), (326, QT - 76)], K, 0.8); hare(c, 316, QT - 84, 15, K, None, 1)
c.line([(60, QT), (60, QT - 96)], K, 1.6); c.line([(60, QT - 96), (72, QT - 100)], K, 1.2); c.poly([(68, QT - 100), (76, QT - 100), (78, QT - 90), (66, QT - 90)], Y, K, 0.5)
c.poly([(0, QT), (400, QT), (400, QT + 9), (0, QT + 9)], STONE, K, 0.7)
for bx in (24, 128, 214, 372): c.poly([(bx - 4, QT), (bx - 5, QT - 9), (bx - 6, QT - 13), (bx + 6, QT - 13), (bx + 5, QT - 9), (bx + 4, QT)], K)
for (px, n) in ((150, 3), (236, 4)):                              # lobster pots
    for k in range(n):
        qx, qy = px + k * 13 - (k // 3) * 32, QT - (k // 3) * 10
        c.poly([(qx, qy), (qx, qy - 6), (qx + 3, qy - 10), (qx + 9, qy - 10), (qx + 12, qy - 6), (qx + 12, qy)], OR, K, 0.5)
        for j in range(1, 4): c.line([(qx + j * 3, qy), (qx + j * 3, qy - 10)], K, 0.35)
for (px, col) in ((100, B), (188, R), (270, Y)):                  # people on the quay
    c.poly([(px - 3, QT), (px + 3, QT), (px + 2.5, QT - 13), (px - 2.5, QT - 13)], col, K, 0.4); c.circ(px, QT - 16, 2.7, PK, K, 0.4)
# ---- the wall: coursed stone above, bladderwrack below the high-water line, barnacle band between
c.poly([(0, QT + 9), (400, QT + 9), (400, WB), (0, WB)], STONE)
HW = 232
row = 0; y = QT + 9
while y < WB:
    h = 13; off = (row % 2) * 17 + random.uniform(-3, 3); xx = -30 + off
    while xx < 400:
        w = random.uniform(26, 44)
        wet = y + h > HW
        col = (random.choice([DG, G, OLIVE, DG]) if y > HW + 20 else random.choice([GREY, WH, GREY, OLIVE])) if wet else random.choice([STONE, STONE, mix(STONE, K, 0.2), mix(STONE, WH, 0.4)])
        c.poly([(xx, y), (xx + w, y), (xx + w, y + h), (xx, y + h)], col, K, 0.5)
        if wet and y <= HW + 20:
            for _ in range(9): c.circ(random.uniform(xx + 2, xx + w - 2), random.uniform(y + 2, y + h - 2), 0.7, WH)
        xx += w
    y += h; row += 1
for x in range(0, 400, 4):                                        # hanging weed
    L = random.uniform(8, 34); y0 = random.uniform(HW + 16, WB - 20)
    c.taper([(x + 2.5 * math.sin(t * 5 + x), y0 + L * t) for t in [i / 6 for i in range(7)]], 1.8, 0.7, random.choice([DG, G, OLIVE, K, LG]))
    if random.random() < 0.3: c.circ(x + 1, y0 + L * 0.7, 1.2, LG, K, 0.3)
c.line([(0, HW), (400, HW)], WH, 0.6)
# tide gauge, ladder, rings and chains, a drain, a painted mark
gx = 252
c.poly([(gx, QT + 14), (gx + 22, QT + 14), (gx + 22, WB), (gx, WB)], WH, K, 0.8)
for k in range(18):
    yy = WB - k * 10
    c.poly([(gx, yy), (gx + 9, yy), (gx + 9, yy - 5), (gx, yy - 5)], R if k % 2 else K)
    if k % 2 == 0 and k: c.text(gx + 16, yy - 1, str(k // 2), 9, K, font="DejaVuSans-Bold.ttf")
c.text(gx + 46, HW - 9, "H.W.S.", 9.5, K, font="DejaVuSans-Bold.ttf"); c.line([(gx + 22, HW), (gx + 70, HW)], R, 1.0)
lx = 112
for s in (0, 16): c.line([(lx + s, QT - 6), (lx + s, WB + 4)], K, 1.8); c.line([(lx + s - 0.8, QT - 6), (lx + s - 0.8, WB)], OR, 0.5)
for yy in range(QT + 6, WB, 11): c.line([(lx, yy), (lx + 16, yy)], K, 1.5)
for rx in (40, 190, 344):
    c.circ(rx, QT + 34, 6, None, K, 1.6); c.circ(rx, QT + 28, 2.2, K)
c.poly([(318, 300), (336, 300), (336, 318), (318, 318)], K); c.line([(327, 318), (325, WB), (322, WB + 14)], ICE, 1.6)
# ---- the harbour floor: wet green mud, a last channel of water, ripple marks, pools
c.poly([(0, WB), (400, WB), (400, 600), (0, 600)], G)
c.poly([(0, WB), (400, WB), (400, WB + 7), (0, WB + 7)], DG)
ch = lambda y: 300 - 150 * ((y - WB) / 250) + 34 * math.sin(y * 0.03)
left = [(ch(y) - 6 - (y - WB) * 0.14, y) for y in range(WB + 14, 601, 6)]; right = [(ch(y) + 8 + (y - WB) * 0.22, y) for y in range(600, WB + 13, -6)]
c.poly(left + right, B); c.line(left, WH, 0.8); c.line(right, DG, 1.2)
for _ in range(120):
    y = random.uniform(WB + 20, 598); x = ch(y) + random.uniform(-4, 4 + (y - WB) * 0.18); c.line([(x, y), (x + random.uniform(4, 12), y)], random.choice([ICE, WH, DB]), 0.7)
for _ in range(330):                                               # ripples in the mud
    y = WB + 10 + 240 * random.random() ** 0.8; x = random.uniform(-10, 400); L = 6 + (y - WB) * 0.09
    if abs(x - ch(y)) < 22 + (y - WB) * 0.2: continue
    c.line([(x + L * t, y + 1.2 * math.sin(t * 6.28)) for t in [i / 5 for i in range(6)]], random.choice([DG, DG, LG, Y]), 0.6 + (y - WB) * 0.003)
for (x, y, rx) in ((60, 420, 26), (130, 566, 40), (360, 470, 20), (36, 520, 16), (330, 580, 34)):
    c.ell(x, y, rx, rx * 0.28, 0, DG); c.ell(x, y, rx - 2, rx * 0.28 - 1.2, 0, ICE); c.line([(x - rx * 0.5, y), (x + rx * 0.3, y)], WH, 0.8)
# ---- boats on the mud
def boat(x, y, L, heel, hull, name, mast=150):
    ca, sa = math.cos(heel), math.sin(heel)
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    c.ell(x + 6, y + 6, L * 0.56, 6, 0, DG)
    c.line([P(-L * 0.1, -L * 0.34), P(-L * 0.1, -mast)], K, 2.4); c.line([P(-L * 0.1 - 1.6, -L * 0.34), P(-L * 0.1 - 1.6, -mast)], WH, 1.0); c.line([P(-L * 0.1 + 1.6, -L * 0.34), P(-L * 0.1 + 1.6, -mast)], OR, 0.8)
    c.line([P(-L * 0.1, -mast * 0.55), P(L * 0.42, -mast * 0.5)], K, 2.0)
    c.poly([P(-L * 0.08, -mast * 0.55 + 2), P(L * 0.4, -mast * 0.5 + 2), P(L * 0.4, -mast * 0.5 + 9), P(-L * 0.08, -mast * 0.55 + 9)], BR, K, 0.5)   # furled sail
    for k in range(6): c.line([P(-L * 0.04 + k * L * 0.075, -mast * 0.55 + 1), P(-L * 0.04 + k * L * 0.075, -mast * 0.54 + 10)], WH, 0.5)
    c.line([P(-L * 0.1, -mast), P(L * 0.5, -L * 0.3)], WH, 0.6); c.line([P(-L * 0.1, -mast), P(-L * 0.5, -L * 0.3)], WH, 0.6)
    c.poly([P(-L * 0.1, -mast + 2), P(-L * 0.1 - 12, -mast + 5), P(-L * 0.1, -mast + 8)], R, K, 0.3)
    hullp = [P(-L * 0.5, -L * 0.3), P(L * 0.52, -L * 0.32), P(L * 0.4, -L * 0.08), P(L * 0.22, 0), P(-L * 0.3, 0), P(-L * 0.46, -L * 0.12)]
    c.poly(hullp, hull, K, 0.9)
    c.poly([P(-L * 0.5, -L * 0.3), P(L * 0.52, -L * 0.32), P(L * 0.49, -L * 0.25), P(-L * 0.49, -L * 0.23)], WH, K, 0.6)
    c.poly([P(L * 0.36, -L * 0.07), P(L * 0.22, 0), P(-L * 0.3, 0), P(-L * 0.42, -L * 0.08)], BR, K, 0.6)                  # antifouling
    for k in range(1, 4): c.line([P(-L * 0.47 + k * 2, -L * 0.3 + k * L * 0.055), P(L * 0.5 - k * 4, -L * 0.32 + k * L * 0.06)], K, 0.4)   # strakes
    c.poly([P(-L * 0.22, -L * 0.3), P(-L * 0.22, -L * 0.46), P(L * 0.1, -L * 0.46), P(L * 0.14, -L * 0.3)], WH, K, 0.7)    # wheelhouse
    for k in range(3): c.poly([P(-L * 0.19 + k * L * 0.1, -L * 0.43), P(-L * 0.12 + k * L * 0.1, -L * 0.43), P(-L * 0.12 + k * L * 0.1, -L * 0.35), P(-L * 0.19 + k * L * 0.1, -L * 0.35)], DB)
    c.rtext(*P(L * 0.2, -L * 0.185), name, 9.5, WH, -math.degrees(heel), font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    c.line([P(-L * 0.36, -L * 0.2), P(-L * 0.4, 4)], BR, 2.4)                                                               # a beaching leg
    for k in range(3): c.circ(*P(-L * 0.4 + k * L * 0.1, -L * 0.17), 3.2, [OR, WH, OR][k], K, 0.5)                        # fenders
    return P
P1 = boat(128, 470, 150, -0.16, B, "COLD MOON", 170)
P2 = boat(330, 400, 92, 0.2, R, "LEVERET", 110)
# moorings: chains from the rings down across the mud, an anchor, a rowing boat
def chain(p, q, sag, col=K):
    pts = [(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + sag * math.sin(math.pi * t) ** 0.8 * (1 - 0.3 * t)) for t in [i / 30 for i in range(31)]]
    for a, b in zip(pts[::2], pts[1::2]): c.line([a, b], WH, 2.2); c.line([a, b], col, 1.3)
    for a in pts[::2]: c.circ(a[0], a[1], 0.9, col)
chain((40, QT + 40), P1(-70, -44), 110); chain((344, QT + 40), P2(46, -29), 40); chain(P1(78, -47), (236, 540), 30, DB)
ax, ay = 240, 546
c.line([(ax, ay - 14), (ax, ay + 8)], K, 1.8); c.line([(ax - 6, ay - 10), (ax + 6, ay - 10)], K, 1.5)
c.line([(ax - 10, ay), (ax - 8, ay + 6), (ax, ay + 9), (ax + 8, ay + 6), (ax + 10, ay)], K, 1.8)
c.poly([(346, 508), (396, 504), (390, 520), (354, 522)], WH, K, 0.8); c.poly([(350, 510), (392, 507), (389, 512), (352, 514)], OR, K, 0.4)
c.line([(366, 508), (368, 521)], K, 0.7); c.line([(380, 507), (380, 520)], K, 0.7); c.line([(356, 500), (384, 512)], BR, 1.6)
# weed heaps, shells, a bait digger with fork and bucket, oystercatchers, a gull, footprints
for (x, y, r) in ((30, 380, 12), (210, 372, 10), (290, 548, 14), (74, 590, 16), (388, 380, 9)):
    for _ in range(int(r * 2.5)):
        a = random.uniform(0, 6.28); d = random.uniform(0, r)
        c.taper([(x + d * math.cos(a) + 3 * math.sin(t * 4 + a) , y + d * math.sin(a) * 0.35 - 5 * t) for t in (0, 0.5, 1)], 1.8, 0.8, random.choice([DG, K, OLIVE, BR]))
for _ in range(60):
    x, y = random.uniform(0, 400), random.uniform(WB + 10, 600)
    if abs(x - ch(y)) > 30 + (y - WB) * 0.2: c.ell(x, y, 1.7, 1.0, random.uniform(0, 3), WH, K, 0.3)
dx, dy = 196, 432
for k in range(10): c.ell(dx - 12 - k * 9, dy + 1 + (k % 2) * 3 + k * 2.2, 2, 1, 0, DG)
c.line([(dx - 3, dy), (dx - 2, dy - 12)], K, 2.4); c.line([(dx + 3, dy), (dx + 2, dy - 12)], K, 2.4)
c.poly([(dx - 4.5, dy - 11), (dx + 4.5, dy - 11), (dx + 7, dy - 25), (dx - 1, dy - 28)], Y, K, 0.5); c.circ(dx + 5, dy - 30.5, 3.4, PK, K, 0.4); c.poly([(dx + 1.5, dy - 32), (dx + 8.5, dy - 32), (dx + 6, dy - 36), (dx + 3, dy - 36)], R, K, 0.3)
c.line([(dx + 5, dy - 23), (dx + 12, dy - 14)], K, 1.5); c.line([(dx + 13, dy - 20), (dx + 11, dy + 1)], BR, 1.2)
for k in (-1.5, 0, 1.5): c.line([(dx + 11 + k, dy + 1), (dx + 11 + k, dy + 6)], K, 0.6)
c.poly([(dx - 16, dy + 1), (dx - 15, dy - 7), (dx - 8, dy - 7), (dx - 9, dy + 1)], R, K, 0.5); c.line([(dx - 15, dy - 7), (dx - 11.5, dy - 11), (dx - 8, dy - 7)], K, 0.5)
def oyc(x, y, f=1):
    c.ell(x, y - 6, 6, 3.6, 0, K); c.ell(x - f, y - 4.5, 4, 1.8, 0, WH); c.circ(x + 5 * f, y - 9, 2.4, K)
    c.line([(x + 7 * f, y - 9), (x + 14 * f, y - 7.5)], R, 1.2); c.line([(x - 1, y - 3), (x - 1, y + 1)], PK, 0.7); c.line([(x + 2, y - 3), (x + 2, y + 1)], PK, 0.7)
oyc(58, 452); oyc(76, 458, -1); oyc(300, 478); oyc(262, 594, -1); oyc(22, 560)
for (x, y, s) in ((300, 60, 9), (340, 40, 6), (150, 30, 7), (30, 70, 6)):
    c.line([(x - s, y - s * 0.3), (x - s * 0.4, y - s * 0.5), (x, y), (x + s * 0.4, y - s * 0.5), (x + s, y - s * 0.3)], K, 1.2); c.circ(x, y, 1.2, K)
c.save()

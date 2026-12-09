"""Night: midnight — fireworks over the river, every window lit, the tower clock's hands together at twelve."""
import math, random
from common import *
rnd = random.Random(0)
OR = mix(Y, R, 0.5); ICE = mix(B, WH, 0.6); PK = mix(R, WH, 0.45); DB = mix(B, K, 0.45); NV = mix(B, K, 0.72); LG = mix(G, WH, 0.4); CRM = mix(Y, WH, 0.5); SMK = mix(B, K, 0.8)
c = C(K)
HZ = 404
# ---- smoke of earlier shells, a few stars
for x, y, r in ((120, 190, 60), (290, 120, 50), (210, 290, 70), (60, 320, 40), (350, 300, 46)):
    for _ in range(14): c.ell(x + rnd.gauss(0, r * 0.5), y + rnd.gauss(0, r * 0.3), rnd.uniform(12, 30), rnd.uniform(6, 13), rnd.uniform(-0.3, 0.3), SMK)
for _ in range(120): c.circ(rnd.uniform(0, 400), rnd.uniform(0, 380), rnd.choice([0.35, 0.45, 0.6]), rnd.choice([WH, ICE, DB]))
# ---- fireworks
refl = []
def trail(x0, x1, y1, col=OR):
    pts = [(x0 + (x1 - x0) * t + 2.5 * math.sin(t * 16), HZ - 30 + (y1 - HZ + 30) * t) for t in [i / 40 for i in range(41)]]
    for i, p in enumerate(pts[6:]):
        if i % 2: c.circ(p[0], p[1], 0.35 + 0.4 * i / 35, col)
def chrys(cx, cy, R, col, tip, n=44, inner=None, droop=0.12):
    refl.append((cx, col, R))
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.05, 0.05); L = R * rnd.uniform(0.82, 1.05)
        for k in range(4, 25):
            t = k / 24; x = cx + L * t * math.cos(a); y = cy + L * t * math.sin(a) + droop * R * t * t
            if k % 2 == 0 or t > 0.7: c.circ(x, y, 0.35 + 0.75 * t, col if t < 0.86 else tip)
        c.circ(cx + L * math.cos(a), cy + L * math.sin(a) + droop * R, 1.5, tip)
    if inner:
        for i in range(n // 2):
            a = 2 * math.pi * i / (n // 2) + 0.07
            for k in range(3, 12): t = k / 11; c.circ(cx + R * 0.42 * t * math.cos(a), cy + R * 0.42 * t * math.sin(a), 0.5 + 0.4 * t, inner)
    c.circ(cx, cy, 2.2, WH)
def willow(cx, cy, R, col=Y, n=30):
    refl.append((cx, col, R))
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.08, 0.08); v = R * rnd.uniform(0.7, 1.0)
        pts = [(cx + v * math.cos(a) * (1 - math.exp(-2.2 * t)), cy + v * math.sin(a) * (1 - math.exp(-2.2 * t)) * 0.8 + R * 0.95 * t * t) for t in [k / 30 for k in range(31)]]
        for k, p in enumerate(pts[3:]):
            c.circ(p[0], p[1], 0.75 - 0.4 * k / 28, col if k < 18 else OR if k < 25 else mix(OR, K, 0.4))
            if k % 5 == 0: c.circ(p[0] + rnd.uniform(-2, 2), p[1] + rnd.uniform(-2, 2), 0.4, WH)
    c.circ(cx, cy, 2, WH)
def ring(cx, cy, R, col, col2, q=0.55, rot=0.4):
    refl.append((cx, col, R))
    ca, sa = math.cos(rot), math.sin(rot)
    for rr, cl, n in ((R, col, 46), (R * 0.6, col2, 30)):
        for i in range(n):
            a = 2 * math.pi * i / n; u, v = rr * math.cos(a), rr * math.sin(a) * q
            x, y = cx + u * ca - v * sa, cy + u * sa + v * ca
            c.circ(x, y, 1.5, cl); c.line([(x, y), (x + (cx - x) * 0.14, y + (cy - y) * 0.14)], cl, 0.5)
            for k in range(4): c.line([polar(x, y, 1.8, k * 1.57 + 0.78), polar(x, y, 3.4, k * 1.57 + 0.78)], WH, 0.35)
def palm(cx, cy, R, col, n=9):
    refl.append((cx, col, R))
    for i in range(n):
        a = 2 * math.pi * i / n + 0.3
        pts = [(cx + R * t * math.cos(a), cy + R * t * math.sin(a) + 0.35 * R * t * t) for t in [k / 14 for k in range(15)]]
        c.taper(pts, 0.6, 2.6, col); c.taper(pts[8:], 0.5, 1.2, WH)
        for _ in range(8): c.circ(pts[-1][0] + rnd.gauss(0, 4), pts[-1][1] + rnd.gauss(3, 4), 0.5, tipc := CRM)
def crackle(cx, cy, R, col, n=70):
    for _ in range(n):
        a, rr = rnd.uniform(0, 6.283), R * math.sqrt(rnd.random()); x, y = cx + rr * math.cos(a), cy + rr * math.sin(a); s = rnd.uniform(1.2, 3)
        for k in range(4): c.line([polar(x, y, -s, k * 0.785), polar(x, y, s, k * 0.785)], col if k % 2 else WH, 0.4)
trail(150, 128, 122); chrys(128, 118, 96, R, Y, 50, WH)
trail(250, 290, 196); chrys(290, 190, 72, G, WH, 40, Y, 0.1)
trail(200, 232, 66); willow(232, 60, 78)
trail(330, 344, 70, ICE); ring(344, 66, 40, ICE, PK)
trail(90, 62, 280, PK); palm(62, 276, 46, OR)
trail(210, 190, 300); chrys(190, 296, 44, B, ICE, 30, WH, 0.08)
crackle(336, 310, 34, Y); crackle(34, 40, 26, WH, 40); trail(300, 316, 336)
ring(40, 180, 22, G, Y, 0.9, 0); refl.append((336, Y, 34))
# ---- the far bank: a skyline of lit windows, a dome, spires, and the clock tower
def block(x, w, h, roof=0):
    top = HZ - h
    c.poly([(x, HZ), (x + w, HZ), (x + w, top), (x, top)], NV)
    if roof == 1: c.poly([(x - 1, top), (x + w / 2, top - w * 0.45), (x + w + 1, top)], NV); c.line([(x - 1, top), (x + w / 2, top - w * 0.45), (x + w + 1, top)], DB, 0.6)
    elif roof == 2:
        for q in range(int(w // 6)): c.poly([(x + q * 6, top), (x + q * 6 + 3, top), (x + q * 6 + 3, top - 4), (x + q * 6, top - 4)], NV)
        c.line([(x, top), (x + w, top)], DB, 0.6)
    else: c.line([(x, top), (x + w, top)], DB, 0.7); c.poly([(x + w * 0.6, top), (x + w * 0.6 + 4, top), (x + w * 0.6 + 4, top - 7), (x + w * 0.6, top - 7)], NV)
    c.line([(x, HZ), (x, top)], DB, 0.5)
    for r in range(int(h // 7)):
        for q in range(int(w // 5)):
            if rnd.random() < 0.6: c.poly([(x + 1.6 + q * 5, top + 3 + r * 7), (x + 4 + q * 5, top + 3 + r * 7), (x + 4 + q * 5, top + 7 + r * 7), (x + 1.6 + q * 5, top + 7 + r * 7)], rnd.choice([Y, Y, Y, OR, WH, CRM]))
x = -6; i = 0
while x < 400:
    w = rnd.choice([18, 22, 26, 32, 38]); h = rnd.choice([34, 44, 52, 62, 74, 88])
    if 96 < x + w / 2 < 140: h = 40
    block(x, w, h, i % 3); x += w + rnd.choice([0, 0, 2]); i += 1
DXc = 304                                                                 # dome
c.poly([(DXc - 26, HZ), (DXc + 26, HZ), (DXc + 26, HZ - 70), (DXc - 26, HZ - 70)], NV); c.poly([(DXc + 24 * math.cos(t), HZ - 70 - 30 * math.sin(t)) for t in [math.pi * k / 20 for k in range(21)]], NV, DB, 0.7)
for k in range(1, 6): c.line([(DXc + 24 * math.cos(math.pi * k / 6) * math.cos(t), HZ - 70 - 30 * math.sin(t)) for t in [math.pi / 2 * j / 8 for j in range(9)]], DB, 0.5)
c.poly([(DXc - 4, HZ - 100), (DXc + 4, HZ - 100), (DXc + 3, HZ - 112), (DXc - 3, HZ - 112)], Y); c.line([(DXc, HZ - 112), (DXc, HZ - 124)], ICE, 0.8)
for q in range(-4, 5): c.poly([(DXc + q * 5.4 - 1.3, HZ - 66), (DXc + q * 5.4 + 1.3, HZ - 66), (DXc + q * 5.4 + 1.3, HZ - 48), (DXc + q * 5.4 - 1.3, HZ - 48)], Y)
TXc = 118                                                                 # clock tower: both hands straight up
c.poly([(TXc - 13, HZ), (TXc + 13, HZ), (TXc + 12, HZ - 118), (TXc - 12, HZ - 118)], NV, DB, 0.7)
c.poly([(TXc - 15, HZ - 118), (TXc - 6, HZ - 140), (TXc, HZ - 176), (TXc + 6, HZ - 140), (TXc + 15, HZ - 118)], NV, DB, 0.7)
c.circ(TXc, HZ - 98, 11.5, Y); c.circ(TXc, HZ - 98, 9.8, WH, K, 0.5)
for k in range(12): c.line([polar(TXc, HZ - 98, 7.6, k * 0.5236), polar(TXc, HZ - 98, 9.3, k * 0.5236)], K, 0.6)
c.line([(TXc, HZ - 98), (TXc, HZ - 106.5)], K, 1.3); c.line([(TXc, HZ - 97), (TXc, HZ - 104)], R, 0.5); c.circ(TXc, HZ - 98, 1.2, K)
for wy in (70, 50, 30): c.poly([(TXc - 3, HZ - wy), (TXc + 3, HZ - wy), (TXc + 3, HZ - wy + 9), (TXc - 3, HZ - wy + 9)], Y if wy != 50 else OR)
for s in (-1, 1): c.line([(TXc + s * 30, HZ - 40), (TXc + s * 2, HZ - 174)], DB, 0.3)
for sx, sh in ((40, 96), (226, 104), (372, 84)):                          # spires
    c.poly([(sx - 6, HZ), (sx + 6, HZ), (sx + 6, HZ - sh * 0.55), (sx, HZ - sh), (sx - 6, HZ - sh * 0.55)], NV, DB, 0.6); c.poly([(sx - 1.5, HZ - sh * 0.45), (sx + 1.5, HZ - sh * 0.45), (sx + 1.5, HZ - sh * 0.3), (sx - 1.5, HZ - sh * 0.3)], Y)
c.poly([(160, HZ - 92), (186, HZ - 92), (186, HZ - 62), (160, HZ - 62)], K, Y, 0.8); c.hourglass(173, HZ - 77, 21, Y, K, R)     # a lit sign on a roof: the hourglass
# ---- the river: every light doubled and broken
c.poly([(0, HZ), (400, HZ), (400, 600), (0, 600)], K)
for x, col, R_ in refl:
    for _ in range(int(R_ * 2.2)):
        y = HZ + 6 + 118 * rnd.random() ** 1.4; w = rnd.uniform(2, 3 + R_ * 0.1) * (1 + (y - HZ) / 60)
        xx = x + rnd.gauss(0, R_ * 0.3 + (y - HZ) * 0.12); c.line([(xx - w, y), (xx + w, y)], col, 0.7)
for _ in range(520):
    x = rnd.uniform(0, 400); y = HZ + 2 + 70 * rnd.random() ** 2; w = rnd.uniform(0.8, 2.4)
    c.line([(x - w, y), (x + w, y)], rnd.choice([Y, OR, Y, CRM, DB, DB]), 0.5)
for k in range(26): y = HZ + 6 + k * 4.6; c.line([(rnd.uniform(-20, 380), y)] * 1 + [(rnd.uniform(20, 420), y)], NV, 0.4)
# bridge: five arches, lamps, a tram crossing
BY_ = HZ + 26
c.poly([(0, BY_ - 9), (400, BY_ - 9), (400, BY_ + 20), (0, BY_ + 20)], DB)
c.line([(0, BY_ - 9), (400, BY_ - 9)], ICE, 0.8)
for k in range(6):
    px = -30 + k * 86
    c.poly([(px + 7, BY_ + 2)] + [(px + 43 - 36 * math.cos(t), BY_ + 2 + 15 * math.sin(t) * 0 + 14 - 14 * math.sin(t)) for t in [math.pi * j / 14 for j in range(15)]] + [(px + 79, BY_ + 2)], DB)
    c.poly([(px + 43 - 36 * math.cos(t), BY_ + 21 - 19 * math.sin(t)) for t in [math.pi * j / 14 for j in range(15)]], K)
    c.line([(px + 43 - 36 * math.cos(t), BY_ + 21 - 19 * math.sin(t)) for t in [math.pi * j / 14 for j in range(15)]], ICE, 0.6)
    for q in (0, 43):
        lx = px + q; c.line([(lx, BY_ - 9), (lx, BY_ - 20)], DB, 0.6); c.circ(lx, BY_ - 21, 2.6, mix(Y, K, 0.5)); c.circ(lx, BY_ - 21, 1.4, WH)
        for j in range(9): c.line([(lx - 1.5 - j * 0.2, BY_ + 26 + j * 5), (lx + 1.5 + j * 0.2, BY_ + 26 + j * 5)], Y, 0.6)
c.poly([(236, BY_ - 9), (282, BY_ - 9), (282, BY_ - 19), (236, BY_ - 19)], R, K, 0.4)
for q in range(7): c.poly([(239 + q * 6, BY_ - 17), (243 + q * 6, BY_ - 17), (243 + q * 6, BY_ - 12), (239 + q * 6, BY_ - 12)], Y)
c.line([(259, BY_ - 19), (262, BY_ - 26), (248, BY_ - 26)], DB, 0.4)
for bx, by, s in ((90, HZ + 84, 1.3), (300, HZ + 98, 1.5), (190, HZ + 66, 0.9)):                      # boats
    c.poly([(bx - 20 * s, by - 4 * s), (bx + 22 * s, by - 4 * s), (bx + 16 * s, by + 2 * s), (bx - 16 * s, by + 2 * s)], WH, ICE, 0.5)
    c.poly([(bx - 10 * s, by - 4 * s), (bx + 8 * s, by - 4 * s), (bx + 6 * s, by - 10 * s), (bx - 8 * s, by - 10 * s)], DB, WH, 0.5)
    for q in range(4): c.circ(bx - 7 * s + q * 4.4 * s, by - 7 * s, 1.1 * s, Y)
    c.line([(bx - 20 * s, by - 4 * s), (bx - 2 * s, by - 22 * s), (bx + 22 * s, by - 4 * s)], DB, 0.4)
    for q in range(9): t = q / 8; c.circ(bx - 20 * s + 42 * s * t, by - 4 * s - 18 * s * (1 - abs(2 * t - 0.86)) * 0.9, 0.8, [R, Y, G, WH][q % 4])
    for j in range(5): c.line([(bx - 8 * s + rnd.uniform(-3, 3), by + 5 + j * 3.4), (bx + 8 * s + rnd.uniform(-3, 3), by + 5 + j * 3.4)], Y, 0.5)
# ---- the near quay: railing, lamps, and everybody looking up
QY = 536
c.poly([(0, QY), (400, QY), (400, 600), (0, 600)], NV)
c.line([(0, QY - 16), (400, QY - 16)], ICE, 0.9); c.line([(0, QY - 8), (400, QY - 8)], DB, 0.6)
for x in range(4, 400, 9): c.line([(x, QY - 16), (x, QY)], DB, 0.6)
for x in (56, 208, 352):
    c.line([(x, QY), (x, QY - 62)], ICE, 1.2); c.circ(x, QY - 66, 9, mix(Y, K, 0.6)); c.circ(x, QY - 66, 5.5, Y); c.circ(x, QY - 66, 3, WH)
    for k in range(12): c.line([polar(x, QY - 66, 10, k * 0.5236), polar(x, QY - 66, 14, k * 0.5236)], Y, 0.4)
def figure(x, y, h, rim, pose):
    body = [(x - h * 0.16, y), (x + h * 0.16, y), (x + h * 0.15, y - h * 0.7), (x - h * 0.15, y - h * 0.7)]
    c.poly(body, K, rim, 0.6); c.circ(x, y - h * 0.83, h * 0.12, K, rim, 0.6)
    if pose == 1:                                                         # arms up
        for s in (-1, 1): c.line([(x + s * h * 0.13, y - h * 0.66), (x + s * h * 0.3, y - h * 1.02)], rim, 1.0)
    elif pose == 2:                                                       # sparkler
        hx, hy = x + h * 0.36, y - h * 0.9; c.line([(x + h * 0.13, y - h * 0.62), (hx, hy)], rim, 1.0); c.line([(hx, hy), (hx + h * 0.08, hy - h * 0.2)], ICE, 0.5)
        sx, sy = hx + h * 0.08, hy - h * 0.2
        for k in range(12): c.line([(sx, sy), polar(sx, sy, rnd.uniform(3, 7.5), k * 0.5236 + rnd.uniform(-.2, .2))], Y if k % 2 else WH, 0.4)
        c.circ(sx, sy, 1.1, WH)
    elif pose == 3:                                                       # child on shoulders
        c.poly([(x - h * 0.1, y - h * 0.92), (x + h * 0.1, y - h * 0.92), (x + h * 0.09, y - h * 1.25), (x - h * 0.09, y - h * 1.25)], K, rim, 0.6); c.circ(x, y - h * 1.33, h * 0.08, K, rim, 0.6)
        c.line([(x + h * 0.08, y - h * 1.2), (x + h * 0.24, y - h * 1.42)], rim, 0.8)
    elif pose == 4:                                                       # balloon
        c.line([(x + h * 0.14, y - h * 0.6), (x + h * 0.3, y - h * 1.35)], ICE, 0.4); c.ell(x + h * 0.3, y - h * 1.48, h * 0.13, h * 0.16, 0, rnd.choice([R, Y, G]), None)
    c.line([(x - h * 0.12, y - h * 0.72), (x + h * 0.12, y - h * 0.72)], rnd.choice([R, Y, G, WH, B]), max(1, h * 0.05))   # scarf
RIMS = [ICE, OR, PK, LG, CRM, ICE, DB, OR]
fig = [(QY - 4 + 70 * (t := rnd.random()) , rnd.uniform(-10, 410), 30 + 34 * t) for _ in range(46)]
for y, x, h in sorted(fig): figure(x, y + 8, h, rnd.choice(RIMS), rnd.choice([0, 0, 1, 1, 2, 3, 4, 0]))
c.save()

"""Afternoon: the table from above at the moment everything has been carried in and nobody has started."""
import math, random
from common import *
random.seed(1225)
ICE = mix(B, WH, 0.82); SH = mix(B, WH, 0.5); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.45); DR = mix(R, K, 0.4); OR = mix(Y, R, 0.45); BUF = mix(Y, WH, 0.5)
BRN = mix(mix(R, Y, 0.45), K, 0.45); DBR = mix(R, K, 0.65); ROAST = mix(OR, K, 0.18); PUR = mix(R, B, 0.5); GOLD = mix(Y, R, 0.2); TIN = mix(B, WH, 0.6); WINE = mix(R, K, 0.3)
c = C(WH)
# damask cloth: a woven lattice of ice-blue diamonds and sprigs, creases where it was folded
for j in range(-1, 32):
    for i in range(-1, 21):
        x, y = i * 20 + (j % 2) * 10, j * 20
        c.poly([(x, y - 9), (x + 8, y), (x, y + 9), (x - 8, y)], None, SH, 0.6)
        if (i + j) % 2: c.circ(x, y, 1.6, SH)
        else: c.star(x, y, 4, None, SH, 0.5, n=4, inner=0.35)
for x in (133, 267): c.line([(x, 0), (x, 600)], SH, 0.5)
for y in (150, 300, 450): c.line([(0, y), (400, y)], SH, 0.5)
def shadow(x, y, r, ry=None): c.ell(x + 2.5, y + 3.5, r, ry or r, 0, SH)
def dish(x, y, r, rim=WH, band=None, inner=WH):
    shadow(x, y, r + 1); c.circ(x, y, r, rim, K, 0.6)
    if band: c.circ(x, y, r - 2, None, band, 1.4)
    c.circ(x, y, r * 0.76, inner, TIN, 0.5)
def scatter(x, y, r, n, fn):
    for k in range(n):
        a = k * 2.4; d = r * math.sqrt((k + 0.5) / n); fn(x + d * math.cos(a), y + d * math.sin(a), k)
def sprout(x, y, k): c.circ(x, y, 4.6, G if k % 2 else LG, DG, 0.5); c.line(bez((x - 3, y + 1), (x, y - 3), (x + 3, y + 1), 5), DG, 0.5); c.circ(x - 1.4, y - 1.6, 1, WH)
def spud(x, y, k): c.ell(x, y, 7, 5.2, k * 1.1, GOLD, BRN, 0.6); c.ell(x - 1.5, y - 1.2, 3, 1.8, k * 1.1, BUF); c.circ(x + 2.5, y + 2, 0.9, BRN)
def carrot(x, y, k): a = k * 0.9; c.line([(x - 8 * math.cos(a), y - 8 * math.sin(a)), (x + 8 * math.cos(a), y + 8 * math.sin(a))], DBR, 4.4); c.line([(x - 8 * math.cos(a), y - 8 * math.sin(a)), (x + 8 * math.cos(a), y + 8 * math.sin(a))], OR, 3.2)
def clem(x, y, k): c.circ(x, y, 8.5, OR, DBR, 0.6); c.circ(x - 2.5, y - 2.5, 2.4, mix(OR, WH, 0.5)); c.star(x + 1, y + 1, 1.8, DG, None, n=5)
def glass(x, y, col):
    shadow(x, y, 9); c.circ(x, y, 9, WH, K, 0.5); c.circ(x, y, 7, col, TIN, 0.5); c.line([(x - 4.5, y - 3), (x - 1.5, y - 5.2)], WH, 1)
def candle(x, y):
    shadow(x, y, 11); c.circ(x, y, 11, GOLD, K, 0.6); c.circ(x, y, 8, Y, BRN, 0.5); c.circ(x, y, 5, R, K, 0.4); c.circ(x, y, 2.6, WH); c.circ(x, y, 1.2, OR)
    for a in range(12): c.line([(x + 13 * math.cos(a * .5236), y + 13 * math.sin(a * .5236)), (x + (17 + 3 * (a % 2)) * math.cos(a * .5236), y + (17 + 3 * (a % 2)) * math.sin(a * .5236))], Y, 0.7)
def sprig(x, y, a, L=26):
    c.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], BRN, 1)
    for k in range(1, 9):
        px, py = x + L * k / 9 * math.cos(a), y + L * k / 9 * math.sin(a)
        for s_ in (-1, 1): c.line([(px, py), (px + 7 * math.cos(a + s_ * 0.9), py + 7 * math.sin(a + s_ * 0.9))], G if k % 2 else DG, 0.9)
# a garland down the spine of the table, with three candles in it
for y in range(-10, 620, 14):
    sprig(200 + 6 * math.sin(y * 0.05), y, 1.57 + 0.9 * math.sin(y * 0.4), 24); sprig(200 + 6 * math.sin(y * 0.05), y, 1.57 - 0.9 * math.sin(y * 0.4) + 3.14, 18)
    if y % 42 == 4: c.circ(200 + 12 * math.sin(y), y, 2.6, R, K, 0.4); c.circ(206 + 12 * math.sin(y), y + 3, 2.6, R, K, 0.4)
# --- the serving dishes, top to bottom
dish(146, 30, 36, WH, B); scatter(146, 30, 22, 13, spud)                                               # roast potatoes
dish(258, 36, 32, WH, G); scatter(258, 36, 20, 16, sprout)                                             # sprouts
candle(202, 78)
# the bird on its platter
shadow(200, 168, 92, 62); c.ell(200, 168, 92, 62, 0, WH, K, 0.7); c.ell(200, 168, 86, 56, 0, None, B, 1.2); c.ell(200, 168, 72, 44, 0, ICE, TIN, 0.5)
for a in range(40): c.line([(200 + 77 * math.cos(a * .157), 168 + 48 * math.sin(a * .157)), (200 + 84 * math.cos(a * .157 + .05), 168 + 54 * math.sin(a * .157 + .05))], B, 0.6)
for a in range(14): sprig(200 + 62 * math.cos(a * .449), 168 + 37 * math.sin(a * .449), a * .449 + 1.2, 12)
for a in (0.5, 2.0, 3.6, 5.3): ox, oy = 200 + 64 * math.cos(a), 168 + 38 * math.sin(a); c.circ(ox, oy, 8, OR, DBR, 0.5); c.circ(ox, oy, 6, BUF); [c.line([(ox, oy), (ox + 6 * math.cos(k * 1.047), oy + 6 * math.sin(k * 1.047))], OR, 0.7) for k in range(6)]
c.ell(200, 166, 50, 34, 0, ROAST, K, 0.8); c.ell(192, 160, 34, 20, 0, mix(ROAST, Y, 0.35)); c.ell(186, 156, 16, 8, 0, mix(GOLD, WH, 0.3))
for s_ in (-1, 1):
    c.ell(232, 166 + s_ * 27, 19, 10, s_ * 0.5, ROAST, K, 0.7); c.ell(229, 164 + s_ * 26, 10, 4.5, s_ * 0.5, mix(ROAST, Y, 0.35)); c.line([(246, 166 + s_ * 35), (258, 166 + s_ * 40)], K, 3.4); c.line([(246, 166 + s_ * 35), (258, 166 + s_ * 40)], WH, 2.2)
    c.ell(170, 166 + s_ * 26, 15, 6, -s_ * 0.4, ROAST, K, 0.6)
for k in range(7): c.line(bez((166 + k * 9, 150), (172 + k * 9, 166), (166 + k * 9, 182), 6), DBR, 0.5)
for _ in range(50): a, r = random.uniform(0, 6.28), random.random() ** .5; c.circ(200 + 46 * r * math.cos(a), 166 + 30 * r * math.sin(a), 0.6, DBR)
T = lambda u, v: (292 + u * 0.5 - v * 0.87, 108 + u * 0.87 + v * 0.5)                                    # carving knife and fork
c.poly([T(0, -3), T(52, -3), T(64, 0), T(52, 3), T(0, 3)], TIN, K, 0.5); c.poly([T(-30, -3.5), T(0, -3.5), T(0, 3.5), T(-30, 3.5)], DBR, K, 0.5); c.line([T(4, -1), T(56, -1)], WH, 0.7)
# second rank
dish(130, 268, 30, WH, R); c.circ(130, 268, 23, PUR)                                                    # red cabbage
for k in range(40): a = k * 2.4; d = 21 * math.sqrt(k / 40); c.line(bez((130 + d * math.cos(a), 268 + d * math.sin(a)), (130 + (d + 4) * math.cos(a + .5), 268 + (d + 4) * math.sin(a + .5)), (130 + d * math.cos(a + .9), 268 + d * math.sin(a + .9)), 4), [R, WH, mix(B, K, 0.3)][k % 3], 0.8)
shadow(268, 272, 38, 24); c.ell(268, 272, 38, 24, 0, WH, K, 0.6); c.ell(268, 272, 31, 18, 0, ICE, TIN, 0.5); scatter(268, 272, 16, 12, carrot)
for _ in range(20): c.circ(random.gauss(268, 12), random.gauss(272, 6), 0.8, G)
shadow(202, 262, 17, 12); c.ell(202, 262, 17, 12, 0, WH, K, 0.6); c.ell(202, 262, 13, 8.5, 0, mix(BRN, K, 0.2)); c.poly([(216, 258), (228, 262), (216, 266)], WH, K, 0.5); c.line(bez((186, 256), (176, 262), (186, 268), 6), K, 1.6)   # gravy
dish(84, 322, 15, WH, None, R); c.circ(84, 322, 9, DR); c.circ(81, 319, 2, mix(R, WH, 0.5))              # cranberry
candle(200, 322)
# third rank: a lattice pie, the cheese, bread
px, py = 262, 392; shadow(px, py, 44); c.circ(px, py, 44, BRN, K, 0.7); c.circ(px, py, 38, DR)
for k in range(-4, 5):
    hw = math.sqrt(max(0, 38 ** 2 - (k * 9) ** 2))
    for (a, b) in (((px + k * 9, py - hw), (px + k * 9, py + hw)), ((px - hw, py + k * 9), (px + hw, py + k * 9))): c.line([a, b], BRN, 6.4); c.line([a, b], GOLD, 5)
for j in range(-4, 5):
    for i in range(-4, 5):
        if (i + j) % 2 and (i * 9) ** 2 + (j * 9) ** 2 < 34 ** 2: c.rect(px + i * 9 - 2.5, py + j * 9 - 4.6, px + i * 9 + 2.5, py + j * 9 + 4.6, GOLD); c.line([(px + i * 9 - 2.5, py + j * 9 - 4.6), (px + i * 9 - 2.5, py + j * 9 + 4.6)], BRN, 0.5); c.line([(px + i * 9 + 2.5, py + j * 9 - 4.6), (px + i * 9 + 2.5, py + j * 9 + 4.6)], BRN, 0.5)
for a in range(36): c.ell(px + 41 * math.cos(a * .1745), py + 41 * math.sin(a * .1745), 3.6, 2.6, a * .1745, GOLD, BRN, 0.4)
bx, by = 134, 398                                                                                        # cheese board
c.poly([(bx - 44, by - 30), (bx + 40, by - 34), (bx + 44, by + 28), (bx - 40, by + 32)], SH); c.poly([(bx - 46, by - 33), (bx + 38, by - 37), (bx + 42, by + 25), (bx - 42, by + 29)], mix(GOLD, BRN, 0.4), K, 0.6)
for k in range(6): c.line([(bx - 40 + k * 3, by - 26 + k * 10), (bx + 36 + k * 1, by - 30 + k * 10)], BRN, 0.45)
c.poly([(bx - 34, by - 24), (bx - 2, by - 14), (bx - 34, by - 2)], Y, BRN, 0.6); [c.circ(bx - 28 + d * 7, by - 15 + (d % 2) * 4, 1.6, GOLD, BRN, 0.3) for d in range(3)]
c.circ(bx + 18, by - 14, 13, WH, TIN, 0.6); c.poly([(bx + 18, by - 14), (bx + 31, by - 16), (bx + 27, by - 4)], mix(GOLD, BRN, 0.4)); c.poly([(bx - 34, by + 6), (bx - 8, by + 4), (bx - 6, by + 20), (bx - 32, by + 22)], BUF, B, 0.8)
for _ in range(14): c.circ(bx - 20 + random.uniform(-11, 11), by + 13 + random.uniform(-6, 6), 1, B)
scatter(bx + 20, by + 12, 11, 14, lambda x, y, k: (c.circ(x, y, 3.6, PUR, K, 0.4), c.circ(x - 1, y - 1, 0.9, WH)))
dish(60, 250, 22, BRN, None, mix(GOLD, BRN, 0.4))                                                        # bread basket: woven
for k in range(-3, 4): c.line([(60 + k * 6, 250 - 20), (60 + k * 6, 250 + 20)], BRN, 0.6); c.line([(40, 250 + k * 6), (80, 250 + k * 6)], BRN, 0.6)
scatter(60, 250, 12, 5, lambda x, y, k: (c.ell(x, y, 8, 6, k, GOLD, BRN, 0.6), c.line([(x - 4, y - 1), (x + 4, y + 1)], BUF, 1)))
candle(198, 452)
# fourth rank: the pudding, mince pies, clementines, custard
qx, qy = 140, 512; dish(qx, qy, 40, WH, R); c.circ(qx, qy, 26, DBR, K, 0.7); c.circ(qx - 4, qy - 4, 18, mix(DBR, BRN, 0.5))
for _ in range(46): a, r = random.uniform(0, 6.28), random.random() ** .5; c.circ(qx + 24 * r * math.cos(a), qy + 24 * r * math.sin(a), 0.9, random.choice([K, OR, R]))
c.poly([(qx + 13 * math.cos(t) * (1 + 0.3 * math.sin(5 * t)), qy + 13 * math.sin(t) * (1 + 0.3 * math.sin(5 * t))) for t in [i * 6.283 / 40 for i in range(40)]], WH, TIN, 0.5)
for a in (0.4, 2.5, 4.6): c.ell(qx + 6 * math.cos(a), qy + 6 * math.sin(a), 7, 3.2, a, G, DG, 0.5)
for d in ((-1.5, -1), (2, 1), (-1, 2.5)): c.circ(qx + d[0], qy + d[1], 2, R, K, 0.3)
dish(262, 500, 38, WH, G)
for a in range(6):
    mx, my = 262 + 21 * math.cos(a * 1.047), 500 + 21 * math.sin(a * 1.047)
    c.circ(mx, my, 9.6, GOLD, BRN, 0.6); c.star(mx, my, 6.5, BUF, BRN, 0.4, n=5, rot=a); 
    for _ in range(8): c.circ(mx + random.uniform(-8, 8), my + random.uniform(-8, 8), 0.5, WH)
c.circ(262, 500, 9.6, GOLD, BRN, 0.6); c.star(262, 500, 6.5, BUF, BRN, 0.4, n=5)
dish(206, 572, 30, B, None, WH); scatter(206, 572, 17, 7, clem)
shadow(88, 574, 15); c.circ(88, 574, 15, WH, K, 0.6); c.circ(88, 574, 11.5, mix(Y, WH, 0.3), GOLD, 0.5); c.line(bez((74, 566), (62, 574), (74, 582), 6), K, 1.6); c.poly([(101, 570), (110, 574), (101, 578)], WH, K, 0.5)
# --- ten places laid: plate, cutlery, glasses, napkin, cracker
CR = [R, G, B, GOLD, R]
for side in (-1, 1):
    for i in range(5):
        x, y = 200 + side * 170, 62 + i * 120
        col = [R, G][(i + (side > 0)) % 2]; dish(x, y, 40, WH, col)
        for a in range(24): c.circ(x + 34.5 * math.cos(a * .2618), y + 34.5 * math.sin(a * .2618), 1.3, col)
        nap = [(x - side * 20, y - 22), (x + side * 22, y), (x - side * 20, y + 22)]                         # napkin folded to a fan, a sprig tucked in
        c.poly(nap, [G, R][(i + (side > 0)) % 2], K, 0.6)
        for k in range(1, 6): c.line([(x + side * 22, y), (x - side * 20, y - 22 + k * 7.3)], K if k % 2 else WH, 0.5)
        c.rect(x - side * 8 - 2.5, y - 9, x - side * 8 + 2.5, y + 9, Y, K, 0.4); sprig(x - side * 16, y + 3, (0 if side > 0 else 3.14) - 0.25, 22); c.circ(x - side * 2, y - 2, 2, R, K, 0.3)
        for d in (-1, 1): fx = x - side * 46; fy = y + d * 0                                                  # fork above, knife and spoon below (diner's left and right)
        fx = x - side * 30
        c.line([(fx - side * 18, y - 50), (fx + side * 12, y - 50)], K, 2.2); c.line([(fx - side * 18, y - 50), (fx + side * 12, y - 50)], TIN, 1.2)
        for d in (-2.4, 0, 2.4): c.line([(fx - side * 18, y - 50 + d), (fx - side * 28, y - 50 + d)], K, 0.8)
        c.poly([(fx + side * 12, y + 48), (fx - side * 6, y + 48), (fx - side * 28, y + 46), (fx - side * 26, y + 51), (fx - side * 6, y + 52), (fx + side * 12, y + 51)], TIN, K, 0.5)
        glass(x - side * 52, y - 34, WINE if i % 2 else mix(Y, WH, 0.4)); glass(x - side * 62, y - 14, ICE)
        nx, ny = x - side * 58, y + 22                                                                   # cracker
        c.poly([(nx - 5, ny - 18), (nx + 5, ny - 18), (nx + 2, ny - 11), (nx + 5, ny - 9), (nx + 5, ny + 9), (nx + 2, ny + 11), (nx + 5, ny + 18), (nx - 5, ny + 18), (nx - 2, ny + 11), (nx - 5, ny + 9), (nx - 5, ny - 9), (nx - 2, ny - 11)], CR[(i + (side > 0)) % 5], K, 0.5)
        c.rect(nx - 5, ny - 3, nx + 5, ny + 3, Y if CR[(i + (side > 0)) % 5] != GOLD else R); c.star(nx, ny, 2.4, WH, None, n=5)
# the small things that fill the gaps
def bowl(x, y, r, rim, inner, fn, n): dish(x, y, r, rim, None, inner); scatter(x, y, r * 0.55, n, fn)
bowl(112, 118, 17, G, WH, lambda x, y, k: c.circ(x, y, 1.9, G if k % 3 else LG, DG, 0.3), 26)                                         # peas
bowl(306, 216, 18, WH, BUF, lambda x, y, k: (c.ell(x, y, 5, 2.6, k, DR, K, 0.4), c.line([(x - 2, y), (x + 2, y)], BUF, 1)), 8)       # pigs in blankets
bowl(318, 452, 17, R, WH, lambda x, y, k: (c.ell(x, y, 3.6, 2.6, k, BRN, K, 0.4)), 14)                                               # nuts
bowl(92, 462, 17, B, WH, lambda x, y, k: c.circ(x, y, 4.4, mix(BRN, G, 0.4), K, 0.4), 6)                                            # stuffing
bowl(318, 566, 16, WH, WH, lambda x, y, k: c.circ(x, y, 0.7, BRN), 14)                                                              # bread sauce and nutmeg
bowl(104, 352, 13, WH, ICE, lambda x, y, k: c.circ(x, y, 2.4, K if k % 2 else G, None), 9)                                           # olives
for bx_, by_, col in ((312, 96, DG), (96, 560, DG), (302, 318, WINE)):                                                               # bottles, seen from the cork
    shadow(bx_, by_, 12); c.circ(bx_, by_, 12, col, K, 0.6); c.circ(bx_, by_, 8, mix(col, K, 0.4)); c.circ(bx_, by_, 4, GOLD, K, 0.4); c.line(bez((bx_ - 8, by_ - 3), (bx_ - 5, by_ - 8), (bx_, by_ - 9), 5), WH, 0.8)
for sx, sy in ((238, 96), (164, 330), (236, 448)):
    for d, col in ((0, WH), (11, K)): c.circ(sx + d, sy, 4.6, col, K, 0.5); [c.circ(sx + d + 2 * math.cos(a * 2.1), sy + 2 * math.sin(a * 2.1), 0.5, K if col == WH else WH) for a in range(3)]
# place cards — and on one of them, somebody has drawn the robin
c.poly([(292, 334), (326, 330), (329, 352), (295, 356)], SH); c.poly([(290, 332), (324, 328), (327, 350), (293, 354)], WH, K, 0.6); c.robin(309, 349, 19)
c.poly([(82, 196), (110, 199), (108, 213), (80, 210)], WH, K, 0.5); c.line([(86, 203), (104, 205)], B, 0.9); c.line([(86, 207), (98, 208)], B, 0.6)
c.save()

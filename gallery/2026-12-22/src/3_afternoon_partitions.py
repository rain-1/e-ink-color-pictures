"""Afternoon: all twenty-two partitions of 8, built as staircases of blocks on a sunlit floor."""
import math, random
from common import *
random.seed(22)
OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); DG = mix(G, K, 0.45); DB = mix(B, K, 0.4); PK = mix(R, WH, 0.45)
ICE = mix(B, WH, 0.5); SH = mix(Y, R, 0.3); FL = mix(Y, WH, 0.25)
COL = {1: R, 2: OR, 3: G, 4: B, 5: PK, 6: DG, 7: DB, 8: BR}             # a block's colour = the size of its part
c = C(Y)
U = 11.0; AX = (U * 0.87, U * 0.5); BX = (-U * 0.87, U * 0.5)
# floor: an isometric tiling ruled in orange
for k in range(-40, 80):
    c.line([(k * 2 * AX[0], 0), (k * 2 * AX[0] + 600 * 1.74, 600)], SH, 0.45)
    c.line([(k * 2 * AX[0], 0), (k * 2 * AX[0] - 600 * 1.74, 600)], SH, 0.45)

def parts(n, m=None):
    m = m or n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for rest in parts(n - k, k): yield [k] + rest

def P(o, i, j, k): return (o[0] + i * AX[0] + j * BX[0], o[1] + i * AX[1] + j * BX[1] - k * U)

def stair(o, lam):
    """columns of height lam[i] marching toward the viewer along the right-hand axis"""
    n = len(lam)
    # shadow thrown to the left
    sh = [P(o, 0, 1, 0)]
    for i, h in enumerate(lam): sh += [P(o, i, 1 + h * 0.55, 0), P(o, i + 1, 1 + h * 0.55, 0)]
    sh += [P(o, n, 1, 0)]
    c.poly(sh, OR)
    for i, h in enumerate(lam):
        col = COL[h]
        for k in range(h):
            c.poly([P(o, i, 1, k), P(o, i + 1, 1, k), P(o, i + 1, 1, k + 1), P(o, i, 1, k + 1)], col, K, 0.55)          # left face
            c.poly([P(o, i + 1, 0, k), P(o, i + 1, 1, k), P(o, i + 1, 1, k + 1), P(o, i + 1, 0, k + 1)], mix(col, K, 0.45), K, 0.55)
            m = P(o, i + 0.5, 1, k + 0.5)                                                # a stud on each block
            c.ell(m[0], m[1], 2.0, 2.3, 0, mix(col, WH, 0.55) if col not in (PK, OR) else WH)
        c.poly([P(o, i, 0, h), P(o, i + 1, 0, h), P(o, i + 1, 1, h), P(o, i, 1, h)], WH, K, 0.55)                          # top
        t = P(o, i + 0.5, 0.5, h); c.ell(t[0], t[1], 2.6, 1.4, 0, FL, K, 0.3)
    return P(o, 0.5, 0.5, lam[0]), P(o, n - 0.5, 0.5, lam[-1])

def flag(p, col):
    c.line([p, (p[0], p[1] - 15)], K, 0.8)
    c.poly([(p[0], p[1] - 15), (p[0] + 10, p[1] - 12), (p[0], p[1] - 8.5)], col, K, 0.4)
def crow(p, s=1):
    x, y = p[0], p[1] - 4
    c.ell(x, y, 5.5, 3.2, -0.25 * s, K); c.circ(x + 5 * s, y - 3, 2.5, K)
    c.poly([(x + 7 * s, y - 4), (x + 11.5 * s, y - 2.6), (x + 7 * s, y - 2)], K); c.poly([(x - 4 * s, y), (x - 11 * s, y + 2.5), (x - 5 * s, y + 2.5)], K)
    c.line([(x, y + 3), (x, y + 5)], K, 0.5); c.circ(x + 5.4 * s, y - 3.4, 0.6, WH)
def person(p, col, s=1):
    x, y = p
    c.line([(x - 1.6, y), (x - 0.6, y - 5)], K, 1.0); c.line([(x + 1.8, y), (x + 0.6, y - 5)], K, 1.0)
    c.poly([(x - 2.6, y - 4.5), (x + 2.6, y - 4.5), (x + 2, y - 11.5), (x - 2, y - 11.5)], col, K, 0.4)
    c.line([(x + 2 * s, y - 10.5), (x + 5.5 * s, y - 13.5)], K, 0.8); c.circ(x, y - 13.8, 2.3, BR, K, 0.3)

allp = list(parts(8))                                     # 22 of them, [8] first … [1]*8 last
lab = lambda lam: "+".join(map(str, lam)) if len(lam) < 7 else ("2+1⁶" if len(lam) == 7 else "1⁸")
slots = []
for r in range(6):
    for q in range(4):
        if r == 5 and q in (1, 2): continue
        slots.append((q, r))
tops = {}
for idx, ((q, r), lam) in enumerate(zip(slots, allp)):
    n = len(lam); h = lam[0]
    cxm, base = 50 + q * 100 + (5 if r % 2 else -5), 103 + r * 92
    o = (cxm - (n * AX[0] + BX[0]) / 2, base - (n + 1) * AX[1])          # centre the footprint in its slot
    tops[idx] = stair(o, lam)
    c.text(cxm, base + 9, lab(lam), 10, K, font="DejaVuSans-Bold.ttf")
# title cartouche in the two free slots of the last row
c.poly([(112, 546), (288, 546), (288, 596), (112, 596)], WH, K, 1.0); c.poly([(116, 550), (284, 550), (284, 592), (116, 592)], None, R, 0.7)
c.text(200, 563, "p(8) = 22", 21, K, font="DejaVuSerif-Bold.ttf")
c.text(200, 582, "22 · XII · 1887", 11, R, font="DejaVuSerif.ttf")
# inhabitants
flag(tops[0][0], R); flag(tops[1][0], B); flag(tops[4][0], G); flag(tops[21][1], R)
crow(tops[2][1]); crow(tops[7][0], -1); crow(tops[13][1]); crow(tops[18][0], -1)
person(tops[3][1], B); person(tops[6][1], R, -1); person(tops[10][0], G); person(tops[14][1], WH, -1); person(tops[16][0], B); person(tops[20][1], R)
person((98, 318), G, -1); person((300, 222), WH); person((204, 410), R, -1); person((104, 135), B)
# a black cab crossing the floor, No. 1729
x, y = 200, 524
c.ell(x + 2, y + 9, 27, 4, 0, OR)
c.poly([(x - 25, y + 8), (x - 25, y - 2), (x - 15, y - 4), (x - 10, y - 14), (x + 12, y - 14), (x + 17, y - 4), (x + 26, y - 2), (x + 26, y + 8)], K)
c.poly([(x - 12, y - 4), (x - 8.5, y - 12), (x - 0.5, y - 12), (x - 0.5, y - 4)], ICE); c.poly([(x + 2, y - 4), (x + 2, y - 12), (x + 10.5, y - 12), (x + 14, y - 4)], ICE)
for wx in (x - 15, x + 16): c.circ(wx, y + 8, 5, K); c.circ(wx, y + 8, 2.4, WH)
c.circ(x + 25, y + 1, 1.6, Y); c.circ(x - 24.5, y + 1, 1.3, R)
c.poly([(x - 14, y - 26), (x + 16, y - 26), (x + 16, y - 15), (x - 14, y - 15)], Y, K, 0.6)
c.text(x + 1, y - 20.5, "1729", 9.5, K, font="DejaVuSans-Bold.ttf")
c.save()

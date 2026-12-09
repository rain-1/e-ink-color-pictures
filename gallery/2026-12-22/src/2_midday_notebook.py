"""Midday: a page of the notebook — magic square of his birthday, the taxi number, radicals, partitions, a series for pi."""
import math, random
from common import *
random.seed(22121887)
INK = mix(B, K, 0.6); RULE = mix(B, WH, 0.62); OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); BUFF = mix(Y, WH, 0.72)
BRASS = mix(Y, R, 0.2); DG = mix(G, K, 0.45)
c = C(WH)
# ruled paper, foxing, cloth spine with stitches
for y in range(28, 600, 19): c.line([(22, y), (400, y)], RULE, 0.45)
c.line([(46, 0), (46, 600)], R, 0.7); c.line([(48.5, 0), (48.5, 600)], R, 0.4)
for _ in range(26):
    x, y, r = random.uniform(30, 400), random.uniform(0, 600), random.uniform(2, 9)
    for k in range(int(r * 5)): c.circ(random.gauss(x, r), random.gauss(y, r), 0.5, BUFF)
c.poly([(0, 0), (20, 0), (20, 600), (0, 600)], G, K, 0.7)
for y in range(0, 600, 5): c.line([(0, y), (20, y + 3)], DG, 0.5)
for y in range(14, 600, 24):
    c.line([(15, y), (27, y + 3)], WH, 1.1); c.circ(27, y + 3, 1.2, K)
def hand(x, y, t, size=12, col=INK, ang=None):
    c.rtext(x, y + random.uniform(-0.6, 0.6), t, size, col, random.uniform(0.5, 2.2) if ang is None else ang)
    return x + c.tlen(t, size)
def root(x0, x1, y, h=13, col=INK):
    """a radical sign whose bar runs from x0 to x1"""
    c.line([(x0 - 8, y + 1), (x0 - 6, y - 1), (x0 - 3.5, y + h * 0.45), (x0, y - h * 0.62), (x1, y - h * 0.62 - (x1 - x0) * 0.02), (x1, y - h * 0.62 + 2.5)], col, 0.9)

# --- 1. the birthday square
hand(56, 17, "22 · XII · 1887", 11, R, 1)
gx, gy, gs = 60, 34, 25
SQ = [[22, 12, 18, 87], [88, 17, 9, 25], [10, 24, 89, 16], [19, 86, 23, 11]]
for i in range(5):
    j = random.uniform(-1, 1)
    c.line([(gx - 2, gy + i * gs + j), (gx + 4 * gs + 2, gy + i * gs - j)], INK, 0.8)
    c.line([(gx + i * gs + j, gy - 2), (gx + i * gs - j, gy + 4 * gs + 2)], INK, 0.8)
for r in range(4):
    for q in range(4):
        c.rtext(gx + q * gs + gs / 2, gy + r * gs + gs / 2, str(SQ[r][q]), 13, R if r == 0 else INK, random.uniform(-2, 3), anchor="mm")
    c.line([(gx + 4 * gs + 4, gy + r * gs + gs / 2), (gx + 4 * gs + 13, gy + r * gs + gs / 2)], INK, 0.6)
for (ax, ay, sx, sy) in ((gx, gy, -1, -1), (gx + 4 * gs, gy, 1, -1), (gx, gy + 4 * gs, -1, 1), (gx + 4 * gs, gy + 4 * gs, 1, 1)):
    c.line([(ax + sx * 2, ay + sy * 2), (ax + sx * 9, ay + sy * 9)], OR, 0.9)
c.line([(gx + 4 * gs + 13, gy + 10), (gx + 4 * gs + 19, gy + 50), (gx + 4 * gs + 13, gy + 90)], INK, 0.7)
hand(gx + 4 * gs + 22, gy + 50, "139", 15)
hand(gx + 4, gy + 4 * gs + 12, "every way = 139", 10.5, R)
# --- 2. the cab number, with its cubes drawn as squares-of-squares
x = hand(226, 40, "1729", 21, INK, 2)
c.line([(224, 52), (250, 50), (286, 53)], R, 1.0); c.line([(226, 55.5), (284, 56)], R, 0.6)
hand(232, 72, "= 1³ + 12³", 14); hand(232, 92, "= 9³ + 10³", 14)
def cube(x, y, n, u, col):
    a = (u * 0.87, u * 0.4); b = (-u * 0.6, u * 0.45)
    P = lambda i, j, k: (x + i * a[0] + j * b[0], y + i * a[1] + j * b[1] - k * u)
    c.poly([P(0, 0, n), P(n, 0, n), P(n, n, n), P(0, n, n)], WH, INK, 0.6)
    c.poly([P(0, n, 0), P(n, n, 0), P(n, n, n), P(0, n, n)], col, INK, 0.6)
    c.poly([P(n, 0, 0), P(n, n, 0), P(n, n, n), P(n, 0, n)], mix(col, K, 0.35), INK, 0.6)
    for i in range(1, n):
        c.line([P(i, 0, n), P(i, n, n), P(i, n, 0)], INK, 0.35); c.line([P(0, i, n), P(n, i, n), P(n, i, 0)], INK, 0.35)
        c.line([P(0, n, i), P(n, n, i), P(n, 0, i)], INK, 0.35)
cube(334, 50, 9, 3.3, Y); cube(366, 104, 10, 3.3, mix(B, WH, 0.45)); c.rtext(328, 92, "+", 13, INK, 0, anchor="mm")
hand(222, 118, "the smallest, two ways", 10.5, R, 2)
# --- 3. the endless radical
y = 176
x = hand(58, y, "3  =", 16)
x += 16; ends = 372
for k, n in enumerate(("1 + 2", "1 + 3", "1 + 4", "1 + 5")):
    root(x, ends - k * 3, y + k * 0.6, 19 - k * 2.6)
    x = hand(x + 2, y + 1, n, 14 - k * 0.6, INK, 0) + 14
root(x, ends - 12, y + 2, 9); hand(x + 3, y + 1, "1 + · · ·", 11, INK, 0)
hand(300, 200, "(ad inf.)", 10, R, 4)
# --- 4. partitions of 5 as dots, and the run of p(n)
y = 226
x = hand(58, y, "p(5) = 7 :", 13)
px = 132
for part in ([5], [4, 1], [3, 2], [3, 1, 1], [2, 2, 1], [2, 1, 1, 1], [1, 1, 1, 1, 1]):
    for r, n in enumerate(part):
        for q in range(n): c.circ(px + q * 6.6 + random.uniform(-.4, .4), y - 12 + r * 6.4, 2.3, [R, B, G, OR, INK][r])
    px += part[0] * 6.6 + 10
pre = "p(n) :  1, 1, 2, 3, 5, 7, 11, 15, "
c.rtext(58, 264, pre + "22, 30, 42, 56, 77, 101 …", 12, INK, 0)
c.circ(58 + c.tlen(pre, 12) + c.tlen("22", 12) / 2, 264, 9.5, None, R, 0.9)                                   # 22 ringed: the day
hand(58, 285, "p(200) = 3972999029388", 12.5); hand(250, 285, "!!", 13, R, 6)
c.line([(58, 294), (120, 295), (238, 293)], INK, 0.5)
# --- 5. a series for 1/pi
y = 326
x = hand(58, y, "1", 13, INK, 0); hand(57, y + 15, "π", 14, INK, 0); c.line([(54, y + 7), (70, y + 6.5)], INK, 0.8)
x = hand(78, y + 7, "=", 14, INK, 0)
root(108, 121, y - 1, 12); hand(98, y - 1, "2", 12, INK, 0); hand(110, y - 1, "2", 12, INK, 0)
c.line([(92, y + 7), (128, y + 6.4)], INK, 0.8); hand(96, y + 16, "9801", 12, INK, 0)
hand(136, y + 8, "Σ", 26, INK, 0); hand(140, y + 27, "k=0", 8.5, INK, 0); hand(142, y - 12, "∞", 11, INK, 0)
hand(164, y - 2, "(4k)! (1103 + 26390k)", 13, INK, 0.6); c.line([(162, y + 7.5), (318, y + 6)], INK, 0.8)
hand(204, y + 17, "(k!)⁴ 396", 13, INK, 0.6); hand(265, y + 11, "4k", 9.5, INK, 0)
# --- 6. a construction: circle, chords, compass arcs; and the divergent sum
cx, cy, r = 122, 440, 62
A = (cx - r, cy); Bp = (cx + r, cy); T = (cx + r * math.cos(-1.05), cy + r * math.sin(-1.05)); M = (cx + r * 0.33, cy)
c.poly([A, T, Bp], mix(Y, WH, 0.35)); c.circ(cx, cy, r, None, INK, 0.9)
c.line([A, Bp], INK, 0.7); c.line([A, T, Bp], INK, 0.7); c.line([T, (T[0], cy)], R, 0.7); c.line([M, (M[0], cy + r * 0.944)], INK, 0.6)
c.line([(cx, cy - r), (cx, cy + r)], RULE, 0.6); c.line([A, (M[0], cy + r * 0.944), Bp], B, 0.6)
for (ox, oy, rr, a0, a1) in ((A[0], A[1], r * 1.5, -0.95, -0.35), (Bp[0], Bp[1], r * 1.05, 3.5, 4.3), (cx, cy, r * 1.22, 0.7, 1.5), (M[0], M[1], r * 0.5, 2.2, 4.0)):
    c.line([(ox + rr * math.cos(a0 + (a1 - a0) * t / 14), oy + rr * math.sin(a0 + (a1 - a0) * t / 14)) for t in range(15)], OR, 0.6)
for k in range(24):                                                  # 24 points round the rim, 2k mod 24 joined
    a0, a1 = 2 * math.pi * k / 24, 2 * math.pi * ((5 * k) % 24) / 24
    c.circ(cx + r * math.cos(a0), cy + r * math.sin(a0), 1.3, INK)
    c.line([(cx + r * math.cos(a0), cy + r * math.sin(a0)), (cx + r * math.cos(a1), cy + r * math.sin(a1))], mix(B, WH, 0.35), 0.4)
for (p, l, dx, dy) in ((A, "A", -9, -7), (Bp, "B", 5, -7), (T, "T", 3, -9), (M, "M", 3, 9), ((cx, cy), "O", -9, 9)):
    c.circ(p[0], p[1], 1.6, R); c.rtext(p[0] + dx, p[1] + dy, l, 11, INK, 0, anchor="mm")
hand(212, 398, "π  ≈", 15, INK, 0); root(262, 318, 400, 22); hand(249, 391, "4", 9, INK, 0)
hand(268, 393, "2143", 12.5, INK, 0); c.line([(266, 400.5), (312, 400)], INK, 0.8); hand(280, 409, "22", 12.5, INK, 0)
hand(214, 432, "= 3·14159265 2…", 12, INK, 1.5)
hand(204, 470, "1 + 2 + 3 + 4 + · · ·", 14, INK, 1.2); hand(250, 494, "=  − 1⁄12", 17, INK, 1.5)
c.line([(246 + 3 * i, 506 + 2 * math.sin(i * 1.3)) for i in range(28)], R, 0.9)
hand(232, 524, "(under my theory)", 10, R, 2)
hand(58, 528, "cf.  1729 = 7 · 13 · 19", 12, INK, 1)
# --- desk life: brass inkwell, dip pen, blots
c.circ(352, 556, 30, K); c.circ(352, 556, 27, BRASS, K, 0.6); c.circ(352, 556, 21, mix(Y, K, 0.4), K, 0.5); c.circ(352, 556, 14, INK, K, 0.6)
c.ell(347, 551, 6, 2.5, -0.6, mix(B, WH, 0.4))
for k in range(16): c.circ(352 + 24 * math.cos(k * 0.3927), 556 + 24 * math.sin(k * 0.3927), 1.3, Y, K, 0.3)
pa = math.radians(-7); ca, sa = math.cos(pa), math.sin(pa)
P = lambda u, v: (52 + u * ca - v * sa, 590 + u * sa + v * ca)
c.poly([P(0, -4.5), P(170, -3.2), P(170, 3.2), P(0, 4.5)], BR, K, 0.7); c.line([P(0, -1.5), P(168, -1)], OR, 0.9)
c.poly([P(170, -3.6), P(186, -3.6), P(186, 3.6), P(170, 3.6)], BRASS, K, 0.6)
c.poly([P(186, -3.2), P(198, -4.4), P(216, 0), P(198, 4.4), P(186, 3.2)], mix(K, WH, 0.55), K, 0.6)
c.line([P(200, 0), P(216, 0)], K, 0.6); c.circ(*P(199, 0), 1.2, K)
for (x, y, r) in ((372, 500, 4.5), (384, 512, 1.8), (364, 488, 1.2), (300, 300, 2.2), (305, 306, 0.9), (88, 592, 3)):
    c.circ(x, y, r, INK)
    for k in range(5): c.circ(x + r * 1.5 * math.cos(k * 1.9), y + r * 1.5 * math.sin(k * 1.9), r * 0.22, INK)
c.save()

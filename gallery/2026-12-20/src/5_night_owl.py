"""Night: a barn owl quartering the snowfield, listening — and, in section below, what it is listening for."""
import math, random
from common import *
rnd = random.Random(2020)
ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.35); DEEP = mix(B, K, 0.7); BUFF = mix(mix(Y, R, 0.3), WH, 0.45); GOLD = mix(Y, R, 0.3)
HZ, CUT = 338, 512
c = C(vgrad([(0, K), (0.42, K), (HZ / 600, mix(B, K, 0.75)), (HZ / 600 + 0.001, mix(B, K, 0.5)), (CUT / 600, mix(B, K, 0.72)), (1, K)]))
# sky: stars, a gibbous moon in haze
for _ in range(520): c.circ(rnd.uniform(0, 400), rnd.uniform(0, HZ - 8), rnd.choice([0.3, 0.4, 0.4, 0.6, 0.9]), rnd.choice([WH, WH, ICE, B, DIM]))
for x, y in ((40, 30), (96, 88), (372, 250), (22, 208), (330, 18), (160, 22), (388, 120)):
    c.line([(x - 4, y), (x + 4, y)], ICE, 0.4); c.line([(x, y - 4), (x, y + 4)], ICE, 0.4); c.circ(x, y, 1.3, WH)
MX, MY = 318, 62
for r, col in ((40, mix(B, K, 0.8)), (33, mix(B, K, 0.6)), (27, DIM)): c.circ(MX, MY, r, col)
c.circ(MX, MY, 21, WH); c.ell(MX - 13, MY - 2, 11, 21.5, 0.12, DIM)
for u, v, r in ((4, -8, 5), (9, 5, 4), (-1, 9, 3), (12, -3, 2.5), (2, 1, 2)): c.circ(MX + u, MY + v, r, ICE)
# far wood, a barn with one lamp burning, fence
far = [(x, HZ - 14 - 7 * abs(math.sin(x * 0.045)) - 5 * abs(math.sin(x * 0.17 + 1))) for x in range(-5, 410, 3)]
c.poly(far + [(405, HZ + 2), (-5, HZ + 2)], K)
for x, y in far[::2]: c.line([(x, y + 2), (x + rnd.uniform(-2, 2), y - rnd.uniform(4, 13))], K, 0.8); c.circ(x, y + 1, 0.5, DIM)
c.poly([(34, HZ), (34, HZ - 22), (56, HZ - 36), (80, HZ - 22), (80, HZ)], K, DIM, 0.6)
c.poly([(31, HZ - 21), (56, HZ - 38), (83, HZ - 21), (80, HZ - 19), (56, HZ - 34), (34, HZ - 19)], ICE)
c.poly([(60, HZ - 16), (68, HZ - 16), (68, HZ - 6), (60, HZ - 6)], Y); c.line([(64, HZ - 16), (64, HZ - 6)], K, 0.6); c.poly([(58, HZ + 1), (70, HZ + 1), (76, HZ + 9), (60, HZ + 9)], mix(Y, B, 0.6))
c.poly([(52, HZ - 31), (56, HZ - 34), (60, HZ - 31), (60, HZ - 26), (52, HZ - 26)], K)                 # owl hole under the gable
# snowfield: wind-rows in perspective, moon glitter, dead stems, the morning's fox line drifting in
for i in range(34):
    t = i / 33; y = HZ + 4 + (CUT - HZ - 6) * t ** 1.7
    pts = [(x, y + (2 + 7 * t) * math.sin(x * (0.05 - 0.03 * t) + i * 1.9)) for x in range(-5, 410, 6)]
    c.line(pts, B if i % 3 else ICE, 0.5 + 0.7 * t)
for _ in range(240):
    x = rnd.gauss(MX - 20, 42); y = rnd.uniform(HZ + 4, CUT - 4); c.line([(x - 2.5, y), (x + 2.5, y)], WH if rnd.random() < 0.5 else ICE, 0.6)
for i in range(46):
    t = i / 45; x = 250 - 190 * t + 26 * math.sin(t * 5); y = HZ + 6 + (CUT - HZ - 12) * t ** 1.5
    c.ell(x + (i % 2) * 2 * (0.4 + t), y, 0.8 + 1.6 * t, 0.5 + 0.9 * t, 0, K); c.ell(x + (i % 2) * 2 * (0.4 + t), y + 0.6 + t, 0.8 + 1.6 * t, 0.4 + 0.5 * t, 0, ICE)
for x0, h in ((24, 60), (44, 82), (366, 74), (384, 48), (350, 40), (10, 36)):
    pts = [(x0 + 5 * math.sin(t * 2 + x0), CUT - 4 - h * t) for t in [i / 8 for i in range(9)]]
    c.taper(pts, 1.6, 0.7, K); c.taper([(x - 0.6, y) for x, y in pts], 0.5, 0.4, ICE)
    for k in range(5): a = -1.57 + (k - 2) * 0.45; ex, ey = pts[-1][0] + 12 * math.cos(a), pts[-1][1] + 12 * math.sin(a); c.line([pts[-1], (ex, ey)], ICE, 0.5); c.circ(ex, ey, 1.6, WH); c.circ(ex, ey + 0.8, 1.3, DIM)
# ---- the owl
OX, OY = 196, 196
def feather(x, y, a, L, w, col, tip, bars=3, edge=DIM):
    ca, sa = math.cos(a), math.sin(a)
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    wd = lambda t: w * math.sin(math.pi * min(1, t * 1.02) ** 0.55) ** 0.7
    edgep = [P(L * t, wd(t)) for t in [i / 14 for i in range(15)]] + [P(L * t, -wd(t)) for t in [i / 14 for i in range(14, -1, -1)]]
    c.poly(edgep, col, edge, 0.5)
    c.poly([P(L * t, wd(t) * 0.9) for t in (0.74, 0.86, 0.97)] + [P(L * t, -wd(t) * 0.9) for t in (0.97, 0.86, 0.74)], tip)
    c.line([P(2, 0), P(L * 0.95, 0)], edge, 0.4)
    for k in range(bars): t = 0.3 + 0.17 * k; c.line([P(L * t, -wd(t) * 0.8), P(L * t + 2, wd(t) * 0.8)], mix(K, WH, 0.45), 0.9)
c.ell(OX + 30, CUT - 46, 78, 9, 0.05, mix(B, K, 0.82))                                                 # its shadow on the snow
for k in range(7): a = 1.57 + (k - 3) * 0.2; feather(OX + 2 + (k - 3) * 2, OY + 26, a, 44, 6.5, WH, BUFF, 2)   # tail
for sg in (-1, 1):
    sh = (OX + sg * 16, OY - 6); wr = (OX + sg * 92, OY - 66); tipp = (OX + sg * 150, OY - 84)
    for k in range(10):                                                                                 # primaries, fanned from the wrist
        t = k / 9; a = (-0.45 + 1.75 * t); ang = math.pi / 2 - sg * (math.pi / 2 - a) if sg > 0 else math.pi - a
        bx, by = wr[0] + (tipp[0] - wr[0]) * (1 - t) * 0.55, wr[1] + (tipp[1] - wr[1]) * (1 - t) * 0.55
        feather(bx, by, ang, 96 - 26 * t, 8.5, WH, BUFF)
    for k in range(13):                                                                                 # secondaries along the arm
        t = k / 12; bx, by = wr[0] + (sh[0] - wr[0]) * t, wr[1] + (sh[1] - wr[1]) * t
        feather(bx, by, math.pi / 2 - sg * (0.22 - 0.32 * t), 70 - 18 * t, 8, WH, BUFF, 2)
    for row, (n, L, col) in enumerate(((16, 30, BUFF), (18, 19, GOLD))):                                # coverts
        for k in range(n):
            t = k / (n - 1); bx = tipp[0] * (1 - t) ** 2 + 2 * wr[0] * t * (1 - t) * 1.0 + sh[0] * t * t; by = tipp[1] * (1 - t) ** 2 + 2 * (wr[1] - 8) * t * (1 - t) + sh[1] * t * t
            feather(bx, by - 2 + row * 1.5, math.pi / 2 - sg * (0.5 - 0.5 * t), L * (0.8 + 0.3 * math.sin(t * 3.1)), 5.5, col, WH if row == 0 else BUFF, 1, mix(R, K, 0.6))
            if row == 1: c.circ(bx, by + 6, 0.9, K); c.circ(bx + 1.2, by + 6.6, 0.6, WH)
    c.line(smooth([sh, (wr[0], wr[1] - 5), tipp], 8), GOLD, 5); c.line(smooth([sh, (wr[0], wr[1] - 7), tipp], 8), mix(R, K, 0.6), 0.6)
for sg in (-1, 1):                                                                                      # legs down, feet open
    lx = OX + sg * 10
    c.taper([(lx, OY + 34), (lx + sg * 3, OY + 58), (lx + sg * 2, OY + 76)], 9, 4, DIM); c.taper([(lx, OY + 34), (lx + sg * 3, OY + 58), (lx + sg * 2, OY + 76)], 7.5, 3, WH)
    for da in (-0.9, -0.3, 0.3, 0.9):
        a = 1.57 + da; fx, fy = lx + sg * 2 + 11 * math.cos(a), OY + 76 + 11 * math.sin(a)
        c.line([(lx + sg * 2, OY + 76), (fx, fy)], Y, 1.8); c.line([(fx, fy), (fx + 2.5 * math.cos(a + 0.9 * sg), fy + 5)], K, 1.3); c.line([(fx - .6, fy), (fx + 2.5 * math.cos(a + 0.9 * sg) - .6, fy + 5)], ICE, 0.4)
c.ell(OX, OY + 12, 25, 36, 0, WH, DIM, 0.7)
for _ in range(60):
    u, v = rnd.uniform(-19, 19), rnd.uniform(-14, 40)
    if (u / 23) ** 2 + ((v - 12) / 34) ** 2 < 1: c.line([(OX + u, OY + v), (OX + u, OY + v + 2.2)], mix(K, WH, 0.3) if rnd.random() < 0.6 else GOLD, 0.8)
HY = OY - 24
c.ell(OX, HY, 30, 27, 0, GOLD, mix(R, K, 0.6), 0.7)
heart = smooth([(OX, HY - 15), (OX + 13, HY - 22), (OX + 25, HY - 10), (OX + 21, HY + 9), (OX, HY + 26), (OX - 21, HY + 9), (OX - 25, HY - 10), (OX - 13, HY - 22), (OX, HY - 15)], 6)
c.poly(heart, WH, mix(R, K, 0.5), 0.9)
for sg in (-1, 1):
    for k in range(9): a = 1.57 + sg * (0.5 + k * 0.26); c.line([(OX + sg * 9, HY - 2), (OX + sg * 9 + 13 * math.cos(a), HY - 2 - 13 * math.sin(a) * -1)], BUFF, 0.5)
    c.ell(OX + sg * 9.5, HY - 2, 5.2, 6.2, sg * 0.3, K); c.circ(OX + sg * 8.2, HY - 4, 1.4, WH)
    c.line([(OX + sg * 3, HY - 12), (OX + sg * 15, HY - 9)], BUFF, 1.2)
c.poly([(OX - 3, HY + 3), (OX, HY - 6), (OX + 3, HY + 3), (OX, HY + 13)], mix(R, WH, 0.6), mix(R, K, 0.5), 0.5)
# ---- the cut through the snow: crust, depth hoar, the runway at ground level, frozen soil
c.poly([(-5, CUT), (405, CUT), (405, 605), (-5, 605)], B)
c.line([(-5, CUT), (405, CUT)], WH, 1.6)
for i in range(7):
    y = CUT + 6 + i * 6.5; c.line([(x, y + 1.5 * math.sin(x * 0.07 + i * 2)) for x in range(-5, 410, 6)], DIM if i % 2 else ICE, 0.5)
for _ in range(260):
    x, y = rnd.uniform(0, 400), rnd.uniform(CUT + 4, 566); a = rnd.uniform(0, 3.14)
    for k in range(3): c.line([(x - 1.8 * math.cos(a + k * 1.05), y - 1.8 * math.sin(a + k * 1.05)), (x + 1.8 * math.cos(a + k * 1.05), y + 1.8 * math.sin(a + k * 1.05))], WH if y > 545 else ICE, 0.35)
GY = 574
c.poly([(x, GY + 3 * math.sin(x * 0.05)) for x in range(-5, 410, 5)] + [(405, 605), (-5, 605)], K)
run = smooth([(-10, 566), (50, 562), (104, 566), (150, 556), (214, 564), (262, 560), (330, 566), (410, 560)], 8)
c.line(run, WH, 18.5); c.line(run, K, 16.5)
for q in smooth([(104, 566), (112, 540), (106, CUT + 2)], 6): c.circ(q[0], q[1], 4.6, K)                # air shaft to the surface
for x in range(0, 400, 5):
    h = rnd.uniform(4, 13); c.line([(x, GY + 2), (x + rnd.uniform(-4, 4), GY + 2 - h)], rnd.choice([GOLD, mix(Y, K, 0.3), G, BUFF]), 0.8)
for _ in range(60): x = rnd.uniform(0, 400); c.poly(blob(x, rnd.uniform(582, 600), rnd.uniform(1.5, 4), rnd.uniform(1, 2.5), rnd, 0.3, 8), rnd.choice([DEEP, mix(R, K, 0.7), DIM]))
VX, VY = 238, 562
for i in range(20): a = rnd.uniform(0, 3.14); c.line([(300 - 9 * math.cos(a), 567 - 5 * math.sin(a)), (300 + 9 * math.cos(a + 1), 567 - 5 * math.sin(a + 1))], rnd.choice([Y, GOLD, BUFF]), 0.7)   # nest
vole(c, VX, VY, 1.25, -1, fur=mix(mix(R, Y, 0.5), K, 0.25), line=K)
vole(c, 304, 564, 0.9, 1, fur=mix(mix(R, Y, 0.5), K, 0.25), curled=True)
for bx in (60, 72, 180): c.circ(bx, 569, 2, R, K, 0.4)                                                  # a few haws carried in
for i in range(1, 7):                                                                                   # the small sounds it makes, going up
    r = 12 + i * 13; c.line([(VX - 8 + r * math.cos(a), VY - 4 + r * math.sin(a)) for a in [-2.2 + k * 0.07 for k in range(19)]], WH if i < 4 else ICE, 0.6)
c.save()

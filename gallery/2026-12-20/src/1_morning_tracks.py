"""Morning: a snowed-in field from above — the night's comings and goings written in tracks."""
import math, random
from common import *
rnd = random.Random(2012)
ICE = mix(B, WH, 0.62); SH = mix(B, WH, 0.42); BRN = mix(mix(R, Y, 0.5), K, 0.6); OR = mix(Y, R, 0.62); DG = mix(G, K, 0.55)
SD = (-0.80, -0.60)                                     # shadows fall up-left: sun low in the south-east
c = C(WH)
def hedge_y(x): return 128 - 0.07 * x + 14 * math.sin(x * 0.013 + 1)
# furrows under the snow: the big field (curving), the top field (other grain)
for i in range(-6, 75):
    pts = [(x, hedge_y(x) + 14 + i * 7.5 + 16 * math.sin(x * 0.011 + i * 0.045) + 0.02 * x * (i - 30) * 0.2) for x in range(-5, 410, 8)]
    c.line(pts, ICE, 1.1)
    c.line([(x - 1.2, y - 1.6) for x, y in pts], mix(B, WH, 0.88), 0.6)
c.poly([(0, 0), (400, 0)] + [(x, hedge_y(x)) for x in range(400, -1, -10)], WH)
for i in range(60):
    x0 = -80 + i * 9
    c.line([(x0 + t * 0.55 + 5 * math.sin(t * 0.03 + i * .1), t) for t in range(0, 150, 6) if t < hedge_y(x0 + t * 0.55) - 4], ICE, 0.9)
# farm track to the gate: two ruts
GX = 236
for off in (-5, 5):
    pts = smooth([(330 + off, -5), (300 + off, 35), (262 + off, 70), (GX + off * 0.8, hedge_y(GX) - 2)])
    c.line(pts, SH, 2.0); c.line(pts, mix(B, K, 0.3), 0.6)
# frozen stream, lower left
st = smooth([(-10, 372), (30, 392), (48, 430), (90, 452), (112, 498), (96, 540), (130, 575), (150, 610)], 10)
c.line(st, mix(B, WH, 0.5), 25); c.line(st, K, 19); c.line(st, B, 17)
c.line([(x - 2.5, y - 2) for x, y in st], mix(B, WH, 0.35), 5)
for i in range(4, len(st) - 3, 5):                      # ice cracks and reed tufts on the banks
    x, y = st[i]; a = rnd.uniform(0, 3.1)
    c.line([(x - 7 * math.cos(a), y - 7 * math.sin(a)), (x + 2 * math.sin(a), y), (x + 7 * math.cos(a), y + 6 * math.sin(a))], WH, 0.5)
for i in range(0, len(st) - 1, 2):
    x, y = st[i]; dx, dy = st[i + 1][0] - x, st[i + 1][1] - y; L = math.hypot(dx, dy) or 1
    for s in (-1, 1):
        bx, by = x - s * dy / L * rnd.uniform(11, 15), y + s * dx / L * rnd.uniform(11, 15)
        for k in range(5):
            a = rnd.uniform(0, 6.28); r = rnd.uniform(2, 5.5)
            c.line([(bx, by), (bx + r * math.cos(a) + SD[0] * 3, by + r * math.sin(a) + SD[1] * 3)], SH, 0.5)
            c.line([(bx, by), (bx + r * math.cos(a), by + r * math.sin(a))], rnd.choice([BRN, K, mix(Y, K, 0.3)]), 0.6)
# bare trees from above, each with its long shadow
def limbs(x, y, r, a, w, depth, col, sx=1.0, sa=0.0, hl=None):
    ex, ey = x + r * math.cos(a), y + r * math.sin(a)
    def T(px, py):
        if sx == 1.0: return (px, py)
        u = (px - OX) * SD[0] + (py - OY) * SD[1]; v = -(px - OX) * SD[1] + (py - OY) * SD[0]
        u *= sx
        return (OX + u * SD[0] - v * SD[1], OY + u * SD[1] + v * SD[0])
    mid = ((x + ex) / 2 + rnd.uniform(-1, 1) * r * 0.08, (y + ey) / 2 + rnd.uniform(-1, 1) * r * 0.08)
    c.line([T(x, y), T(*mid), T(ex, ey)], col, w)
    if hl and w > 0.9: c.line([T(x - 0.3 * w, y - 0.3 * w), T(mid[0] - 0.3 * w, mid[1] - 0.3 * w)], hl, max(0.4, w * 0.3))
    if depth:
        for k in range(rnd.choice([2, 2, 3])):
            limbs(ex, ey, r * rnd.uniform(0.55, 0.75), a + rnd.uniform(-0.75, 0.75), max(0.75, w * 0.62), depth - 1, col, sx, sa, hl)
def tree(x, y, r, seed, n=9):
    global OX, OY
    for shadow in (True, False):
        rnd.seed(seed)
        if shadow:
            OX, OY = x + SD[0] * r * 1.25, y + SD[1] * r * 1.25
            c.line([(x, y), (OX, OY)], SH, r * 0.09)
        for i in range(n):
            a = 2 * math.pi * i / n + rnd.uniform(-0.2, 0.2)
            if shadow: limbs(OX, OY, r * 0.36, a, r * 0.06, 4, SH, sx=1.45)
            else: limbs(x, y, r * 0.36, a, r * 0.1, 5, K, hl=WH)
    c.circ(x, y, r * 0.07, BRN, K, 0.5)
# the hedge: a rope of thorn seen from above, snow lying on its crown, a gap for the gate
for x in range(-6, 408, 3):
    if abs(x - GX) < 11: continue
    y = hedge_y(x)
    c.poly(blob(x + SD[0] * 11, y + SD[1] * 11, 8, 10, rnd, 0.3, 12), SH)
for x in range(-6, 408, 3):
    if abs(x - GX) < 11: continue
    y = hedge_y(x) + rnd.uniform(-2.5, 2.5)
    c.poly(blob(x, y, rnd.uniform(5, 7.5), rnd.uniform(7, 10), rnd, 0.4, 12), rnd.choice([K, K, K, DG]))
    for k in range(3):
        a = rnd.uniform(0, 6.28); c.line([(x, y), (x + 8 * math.cos(a), y + 11 * math.sin(a))], K, 0.6)
    if rnd.random() < 0.75: c.poly(blob(x - 1.5, y - 2 + rnd.uniform(-3, 3), rnd.uniform(1.8, 3.6), rnd.uniform(1.4, 2.8), rnd, 0.4, 10), WH)
    if rnd.random() < 0.3: c.circ(x + rnd.uniform(-4, 4), y + rnd.uniform(-6, 7), 1.2, R)
gy = hedge_y(GX)
for px in (GX - 10, GX + 10): c.line([(px, gy), (px + SD[0] * 12, gy + SD[1] * 12)], SH, 1.5); c.circ(px, gy, 1.8, BRN, K, 0.4)
c.line([(GX - 10, gy), (GX + 6, gy + 9)], K, 1.0); c.line([(GX - 10, gy + 1.5), (GX + 5, gy + 10.5)], WH, 0.5)   # gate ajar
tree(62, hedge_y(62), 46, 5); tree(342, hedge_y(342), 38, 9, 8); tree(292, 352, 62, 3, 10); tree(18, 560, 34, 21, 8)
for tx, ty, tr, sd in ((352, 560, 30, 31), (318, 592, 26, 32), (384, 596, 28, 33), (376, 536, 20, 34)): tree(tx, ty, tr, sd, 7)
# ---- tracks
def prints(path, step, fn):
    d = 0; acc = 0; k = 0
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0)
        while acc < L:
            fn(x0 + (x1 - x0) * acc / L, y0 + (y1 - y0) * acc / L, a, k); k += 1; acc += step
        acc -= L
def foxprint(x, y, a, k):
    s = 0.9 if k % 2 else -0.9
    x, y = x - s * math.sin(a), y + s * math.cos(a)
    c.ell(x + 0.7, y + 0.6, 1.9, 1.3, a, WH); c.ell(x - 0.5, y - 0.4, 1.8, 1.25, a, SH); c.ell(x, y, 1.3, 0.85, a, mix(B, K, 0.35))
def hareprint(x, y, a, k):
    ca, sa = math.cos(a), math.sin(a)
    for u, v, r in ((0, 0, 1.2), (-4.5, 0.6, 1.2), (6, -3.2, 1.9), (6.8, 3.0, 1.9)):
        px, py = x + u * ca - v * sa, y + u * sa + v * ca
        c.ell(px - 0.5, py - 0.4, r * 1.5, r, a, SH); c.ell(px, py, r * 1.1, r * 0.65, a, B)
def birdprint(x, y, a, k):
    a += 0.35 * (1 if k % 2 else -1); s = 1.5 if k % 2 else -1.5
    x, y = x - s * math.sin(a), y + s * math.cos(a)
    for da in (-0.6, 0, 0.6): c.line([(x, y), (x + 3.4 * math.cos(a + da), y + 3.4 * math.sin(a + da))], mix(B, K, 0.3), 0.6)
    c.line([(x, y), (x - 1.8 * math.cos(a), y - 1.8 * math.sin(a))], mix(B, K, 0.3), 0.6)
hare = smooth([(410, 232), (350, 262), (322, 250), (262, 236), (200, 262), (150, 252), (104, 300), (64, 330), (40, 372)], 6)
prints(hare, 21, hareprint)
fox = smooth([(GX - 2, gy + 14), (222, 176), (168, 200), (128, 236), (140, 276), (186, 282), (206, 252), (180, 226),
              (146, 250), (150, 318), (176, 352), (168, 396), (206, 420), (262, 432), (322, 440), (350, 470), (330, 508), (290, 528), (262, 534)], 10)
PX, PY = 176, 352                                        # the pounce: a dive after a vole under the snow
for i in range(22):
    a = 2 * math.pi * i / 22; r = rnd.uniform(9, 15)
    c.line([(PX + 4 * math.cos(a), PY + 4 * math.sin(a)), (PX + r * math.cos(a), PY + r * math.sin(a))], SH, 1.0)
c.poly(blob(PX, PY, 6, 5, rnd, 0.4, 14), SH, B, 0.5); c.poly(blob(PX + 1, PY + 1, 3, 2.5, rnd, 0.3, 10), mix(B, K, 0.4))
prints(fox, 5.6, foxprint)
prints(smooth([(300, 420), (286, 400), (300, 386), (320, 396), (310, 372), (330, 360)], 6), 5, birdprint)
prints(smooth([(40, 250), (70, 262), (60, 286), (86, 300)], 6), 5, birdprint)
# vole run: a collapsed tunnel roof beside the stream, and the vole out in the open
run = smooth([(150, 470), (168, 482), (160, 500), (182, 512), (200, 500)], 8)
c.line(run, SH, 3.2); c.line(run, ICE, 1.4); c.circ(150, 470, 2.6, mix(B, K, 0.5))
c.ell(204 + SD[0] * 5, 499 + SD[1] * 5, 9, 3.5, 0.6, SH); vole(c, 204, 499, 0.8, 1)
# the fox, trotting home
fx, fy, fa = 236, 537, math.atan2(536 - 528, 246 - 290)
ca, sa = math.cos(fa) * 1.7, math.sin(fa) * 1.7
F = lambda u, v, ox=0, oy=0: (fx + u * ca - v * sa + ox, fy + u * sa + v * ca + oy)
tail = [F(-13, 0), F(-22, 3), F(-32, 4), F(-41, 1)]
for ox, oy, shadow in ((SD[0] * 13, SD[1] * 13, True), (0, 0, False)):
    col = lambda cc: SH if shadow else cc
    T = [(x + ox, y + oy) for x, y in tail]
    c.taper(smooth(T, 6), 6, 15, col(K)) if not shadow else None
    c.taper(smooth(T, 6), 4.5 if not shadow else 6, 13.5 if not shadow else 15, col(OR))
    if not shadow: c.circ(*T[-1], 6, WH, K, 0.5)
    for u, v in ((8, 5), (9, -5), (-8, 5.5), (-9, -5)):
        c.line([F(u, v * 0.5, ox, oy), F(u + 3, v * 1.5, ox, oy)], col(K), 3.4)
    c.ell(*F(0, 0, ox, oy), 25, 11, fa, col(OR), None if shadow else K, 0.6)
    c.ell(*F(15, 0, ox, oy), 11, 9.5, fa, col(OR), None if shadow else K, 0.6)
    c.poly([F(18, -4, ox, oy), F(27, 0, ox, oy), F(18, 4, ox, oy)], col(OR), None if shadow else K, 0.5)
    for v in (-1, 1): c.poly([F(12, v * 3, ox, oy), F(15, v * 8.5, ox, oy), F(17.5, v * 3.5, ox, oy)], col(K))
    if not shadow:
        c.circ(*F(27, 0), 1.8, K); c.line([F(-12, 0), F(12, 0)], mix(OR, R, 0.6), 2.2); c.line([F(20, -2.4), F(25.5, 0), F(20, 2.4)], WH, 1.6)
        for v in (-1, 1): c.circ(*F(17.5, v * 2.6), 0.9, K)
# crows crossing, their shadows racing behind them
def crow(x, y, a, s):
    for ox, oy, col in ((SD[0] * 34, SD[1] * 34, SH), (0, 0, K)):
        ca, sa = math.cos(a), math.sin(a)
        P = lambda u, v: (x + ox + (u * ca - v * sa) * s, y + oy + (u * sa + v * ca) * s)
        c.poly([P(9, 0), P(3, 2.5), P(1, 13), P(-3, 16), P(-4, 3), P(-10, 3), P(-13, 0), P(-10, -3), P(-4, -3), P(-3, -16), P(1, -13), P(3, -2.5)], col)
        if col == K:
            c.line([P(9, 0), P(12.5, 0)], mix(Y, K, 0.3), 1.0)
            for v in (-13, -9, 9, 13): c.line([P(-3, v), P(1, v * 0.9)], mix(B, WH, 0.3), 0.4)
crow(118, 196, 0.5, 1.0); crow(86, 172, 0.35, 0.85); crow(250, 470, -2.4, 1.0)
# a drystone wall down the right-hand boundary, snow on the coping
for i in range(118):
    y = 150 + i * 3.9; x = 392 - i * 0.16 + 4 * math.sin(i * 0.08)
    c.poly(blob(x + SD[0] * 6, y + SD[1] * 6, 4, 2.6, rnd, 0.3, 8), SH)
for i in range(118):
    y = 150 + i * 3.9; x = 392 - i * 0.16 + 4 * math.sin(i * 0.08)
    c.poly(blob(x, y, rnd.uniform(2.6, 4), rnd.uniform(1.7, 2.4), rnd, 0.4, 8), K)
    if i % 3: c.poly(blob(x - 1, y - 0.6, 1.8, 1.0, rnd, 0.3, 8), WH)
# sheep round a hay ring in the top field
HX, HY = 150, 52
c.poly(blob(HX, HY, 34, 26, rnd, 0.3, 30), mix(B, WH, 0.8))
for i in range(90):
    a = rnd.uniform(0, 6.28); r = rnd.uniform(8, 30); c.circ(HX + r * math.cos(a), HY + r * 0.8 * math.sin(a), 0.8, SH)
c.circ(HX + SD[0] * 5, HY + SD[1] * 5, 10, SH); c.circ(HX, HY, 9, mix(Y, K, 0.15), K, 0.7); c.circ(HX, HY, 6, Y)
for i in range(14): a = i * 0.45; c.line([(HX, HY), (HX + 9 * math.cos(a), HY + 9 * math.sin(a))], K, 0.4)
for i, a in enumerate((0.2, 1.1, 1.9, 2.8, 3.7, 4.5, 5.4)):
    r = 17 + (i % 2) * 2; x, y = HX + r * math.cos(a), HY + r * math.sin(a)
    c.ell(x + SD[0] * 4, y + SD[1] * 4, 7, 4.5, a, SH)
    c.ell(x, y, 6.5, 4.2, a, mix(Y, WH, 0.72), K, 0.5); c.circ(x - 7.5 * math.cos(a), y - 7.5 * math.sin(a), 2.2, K)
for x, y, a in ((60, 30, 0.4), (230, 22, 2.0), (86, 76, 2.8)):
    c.ell(x + SD[0] * 4, y + SD[1] * 4, 7, 4.5, a, SH); c.ell(x, y, 6.5, 4.2, a, mix(Y, WH, 0.72), K, 0.5); c.circ(x - 7.5 * math.cos(a), y - 7.5 * math.sin(a), 2.2, K)
c.save()

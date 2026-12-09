"""Evening: a garden written like a page - nine ruled terraces, each planted with signs."""
import math, random
from common import *
random.seed(1218)
OR = mix(Y, R, 0.4); AMB = mix(Y, R, 0.18); BUFF = mix(Y, WH, 0.5); DR = mix(R, K, 0.45); BR = mix(R, K, 0.7)
DG = mix(G, K, 0.4); LG = mix(G, Y, 0.5); ICE = mix(B, WH, 0.55); PINK = mix(R, WH, 0.45)
c = C(Y)
# the low sun, already half behind the terraces, with drawn rays
SX, SY = 286, 118
for k in range(48):
    a = 2 * math.pi * k / 48; r1 = 150 if k % 2 else 118
    c.line([(SX + 70 * math.cos(a), SY + 70 * math.sin(a)), (SX + r1 * math.cos(a), SY + r1 * math.sin(a))], OR, 0.8)
for r, col in ((66, R), (52, mix(R, Y, 0.25)), (51, R)): c.circ(SX, SY, r, col)
for r in range(8, 50, 7): c.circ(SX, SY, r, None, OR, 0.6)
# terraces: ruled lines, soil darkening toward the bottom of the page
ys = [70, 128, 186, 246, 308, 372, 438, 508, 580]
def gy(i, x): return ys[i] + 2.2 * math.sin(x * 0.035 + i * 1.7) + 0.9 * math.sin(x * 0.13 + i)
soil = [Y, AMB, Y, AMB, OR, AMB, OR, mix(OR, R, 0.4), R]
for i in range(len(ys)):
    line = [(x, gy(i, x)) for x in range(-4, 408, 4)]
    nxt = [(x, (gy(i + 1, x) if i + 1 < len(ys) else 610) - (62 if i + 1 < len(ys) else 0) * 0.0) for x in range(-4, 408, 4)]
    if i >= 1: c.poly(line + [(404, line[-1][1] + 11), (-4, line[0][1] + 11)], soil[i])
    for x in range(-4, 404, 3):                                     # soil hatching under each rule
        if (x // 3 + i) % 2: c.line([(x, gy(i, x) + 1), (x - 2.5, gy(i, x) + 4 + (x * 7 + i * 3) % 6)], BR if i > 3 else DR, 0.5)
    c.line(line, K, 1.5)
if True:
    c.poly([(x, gy(8, x) + 11) for x in range(-4, 408, 4)] + [(404, 604), (-4, 604)], DR)
    for k in range(90): c.circ(random.uniform(0, 400), random.uniform(594, 600), random.uniform(0.8, 1.8), random.choice([OR, Y, K]))

def S(pts, w=1.5, col=K): c.taper(pts, w, w, col)
def arcp(cx, cy, r, a0, a1, n=14, ry=None): return [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + (ry or r) * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
def sign(kind, x, y, s, f1, f2):
    top = y - s
    if kind == 0:                                                   # sun-flower
        S([(x, y), (x + 1, top + s * 0.3)]); c.circ(x + 1, top + s * 0.22, s * 0.22, f1, K, 1.2); c.circ(x + 1, top + s * 0.22, s * 0.07, K)
        for k in range(8): a = k * math.pi / 4; S([(x + 1 + s * 0.27 * math.cos(a), top + s * 0.22 + s * 0.27 * math.sin(a)), (x + 1 + s * 0.36 * math.cos(a), top + s * 0.22 + s * 0.36 * math.sin(a))], 1.0)
    elif kind == 1:                                                 # crozier
        S([(x, y), (x, top + s * 0.3)] + [(x + s * 0.2 - (s * 0.2 - a * s * 0.016) * math.cos(a), top + s * 0.3 - (s * 0.2 - a * s * 0.016) * math.sin(a)) for a in [k * 0.3 for k in range(36)]])
        c.circ(x + s * 0.2, top + s * 0.3, s * 0.05, f1)
    elif kind == 2:                                                 # fork with fruit
        S([(x, y), (x, y - s * 0.45)]); S([(x - s * 0.25, top + s * 0.12), (x, y - s * 0.45), (x + s * 0.25, top + s * 0.12)]); S([(x, y - s * 0.45), (x, top + s * 0.1)])
        for dx, col in ((-0.25, f1), (0, f2), (0.25, f1)): c.circ(x + dx * s, top + s * 0.08, s * 0.08, col, K, 0.9)
    elif kind == 3:                                                 # arrow
        S([(x, y), (x, top + 2)], 1.8); c.poly([(x - s * 0.17, top + s * 0.25), (x, top - 1), (x + s * 0.17, top + s * 0.25)], f1, K, 1.1)
        for k in (0.2, 0.32): S([(x - s * 0.1, y - s * (k - 0.08)), (x, y - s * k), (x + s * 0.1, y - s * (k - 0.08))], 1.0)
    elif kind == 4:                                                 # fir
        S([(x, y), (x, top)])
        for k in range(5):
            yy = y - s * (0.2 + 0.17 * k); w = s * (0.3 - 0.045 * k)
            c.poly([(x - w, yy), (x, yy - s * 0.2), (x + w, yy)], f1 if k % 2 else f2, K, 1.0)
    elif kind == 5:                                                 # eye
        S([(x, y), (x - 1, top + s * 0.42)]); c.ell(x, top + s * 0.25, s * 0.3, s * 0.17, 0, WH, K, 1.2); c.circ(x, top + s * 0.25, s * 0.11, f1, K, 0.8); c.circ(x, top + s * 0.25, s * 0.04, K)
        for k in range(-2, 3): S([(x + k * s * 0.1, top + s * 0.07 + abs(k) * s * 0.03), (x + k * s * 0.13, top - s * 0.02 + abs(k) * s * 0.04)], 0.8)
    elif kind == 6:                                                 # star
        S([(x, y), (x, top + s * 0.25)])
        for k in range(4): a = k * math.pi / 4 + 0.2; S([(x - s * 0.24 * math.cos(a), top + s * 0.25 - s * 0.24 * math.sin(a)), (x + s * 0.24 * math.cos(a), top + s * 0.25 + s * 0.24 * math.sin(a))], 1.3, f1 if k % 2 else K)
    elif kind == 7:                                                 # crescent
        S([(x, y), (x, top + s * 0.5)]); c.poly(arcp(x, top + s * 0.25, s * 0.25, -0.2, math.pi + 0.2, 16) + arcp(x, top + s * 0.13, s * 0.21, math.pi - 0.1, 0.1, 12), f1, K, 1.1)
    elif kind == 8:                                                 # ladder
        S([(x - s * 0.12, y), (x - s * 0.08, top)]); S([(x + s * 0.12, y), (x + s * 0.08, top)])
        for k in range(1, 7): S([(x - s * 0.11, y - s * k / 7), (x + s * 0.11, y - s * k / 7)], 1.0, K if k % 3 else f1)
    elif kind == 9:                                                 # comb / rake of grass
        S([(x - s * 0.3, y - s * 0.3), (x + s * 0.3, y - s * 0.3)]); S([(x, y), (x, y - s * 0.3)])
        for k in range(-3, 4): S([(x + k * s * 0.1, y - s * 0.3), (x + k * s * 0.1, y - s * (0.75 - 0.07 * abs(k)))], 1.1); c.circ(x + k * s * 0.1, y - s * (0.78 - 0.07 * abs(k)), 1.6, f1)
    elif kind == 10:                                                # heart-leaf
        S([(x, y), (x, top + s * 0.4)])
        for sg, col in ((-1, f1), (1, f2)):
            c.poly([(x, top + s * 0.55)] + arcp(x + sg * s * 0.13, top + s * 0.2, s * 0.14, math.pi if sg > 0 else 0, (2 if sg > 0 else -1) * math.pi, 12) + [(x, top + s * 0.55)], col, K, 1.1)
        for k in (0.3, 0.5): S([(x, y - s * k), (x + s * 0.16, y - s * (k + 0.1))], 1.0); S([(x, y - s * k + 4), (x - s * 0.16, y - s * (k + 0.1) + 4)], 1.0)
    elif kind == 11:                                                # house
        w = s * 0.24; c.poly([(x - w, y), (x - w, y - s * 0.5), (x + w, y - s * 0.5), (x + w, y)], f1, K, 1.3)
        c.poly([(x - w - 2, y - s * 0.5), (x, top), (x + w + 2, y - s * 0.5)], f2, K, 1.3); S([(x - w, y), (x + w, y - s * 0.5)], 0.9); S([(x + w, y), (x - w, y - s * 0.5)], 0.9)
    elif kind == 12:                                                # bird
        S([(x - s * 0.1, y), (x - s * 0.05, y - s * 0.3)], 1.0); S([(x + s * 0.08, y), (x + s * 0.05, y - s * 0.3)], 1.0)
        c.ell(x, y - s * 0.45, s * 0.3, s * 0.19, -0.25, f1, K, 1.2); c.circ(x + s * 0.27, y - s * 0.68, s * 0.12, f2, K, 1.1); c.circ(x + s * 0.29, y - s * 0.7, 1.1, K)
        c.poly([(x + s * 0.37, y - s * 0.72), (x + s * 0.54, y - s * 0.66), (x + s * 0.37, y - s * 0.62)], K)
        for k in range(3): S([(x - s * 0.22, y - s * 0.42), (x - s * 0.5, y - s * (0.3 + 0.1 * k))], 1.0)
    elif kind == 13:                                                # snake-vine
        S([(x + s * 0.14 * math.sin(t * 11), y - s * t) for t in [k / 30 for k in range(31)]], 1.7); c.circ(x + s * 0.14 * math.sin(11), top, s * 0.06, f1, K, 0.9)
        for t in (0.22, 0.5, 0.78): c.ell(x + s * 0.14 * math.sin(t * 11) * 2.1, y - s * t, s * 0.1, s * 0.05, 0.4, f2, K, 0.8)
    elif kind == 14:                                                # pennant
        S([(x, y), (x, top)], 1.6); c.poly([(x, top), (x + s * 0.36, top + s * 0.1), (x, top + s * 0.22)], f1, K, 1.0); c.poly([(x, top + s * 0.3), (x - s * 0.3, top + s * 0.38), (x, top + s * 0.48)], f2, K, 1.0)
    elif kind == 15:                                                # tulip cup
        S([(x, y), (x, top + s * 0.4)]); cup = arcp(x, top + s * 0.18, s * 0.22, 0, math.pi, 14, s * 0.26)
        c.poly(cup + [(x - s * 0.22, top), (x - s * 0.1, top + s * 0.14), (x, top - 2), (x + s * 0.1, top + s * 0.14), (x + s * 0.22, top)], f1, K, 1.2)
        c.ell(x - s * 0.14, y - s * 0.22, s * 0.16, s * 0.06, 0.6, f2, K, 0.9); c.ell(x + s * 0.14, y - s * 0.3, s * 0.16, s * 0.06, -0.6, f2, K, 0.9)
    elif kind == 16:                                                # hourglass
        S([(x, y), (x, y - s * 0.3)]); c.poly([(x - s * 0.2, top), (x + s * 0.2, top), (x - s * 0.2, y - s * 0.3), (x + s * 0.2, y - s * 0.3)], f1, K, 1.3); c.circ(x, top + s * 0.35, 1.5, K)
    else:                                                           # fish out of water
        S([(x, y), (x, y - s * 0.5)]); c.ell(x, top + s * 0.28, s * 0.3, s * 0.15, 0, f1, K, 1.2); c.poly([(x - s * 0.28, top + s * 0.28), (x - s * 0.45, top + s * 0.14), (x - s * 0.45, top + s * 0.42)], f2, K, 1.0)
        c.circ(x + s * 0.17, top + s * 0.25, 1.3, K); S([(x - s * 0.05, top + s * 0.16), (x - s * 0.05, top + s * 0.4)], 0.8); S([(x + s * 0.06, top + s * 0.16), (x + s * 0.06, top + s * 0.4)], 0.8)
FILL = [R, G, B, WH, DG, LG, ICE, PINK, WH, R, G, DR]
kinds = list(range(18)); spot = None
for i, yb in enumerate(ys):
    sc = 40 + i * 2.2; x = random.uniform(8, 20); order = random.sample(kinds, 18)
    k = 0
    while x < 392:
        kind = order[k % 18]; s = sc * random.uniform(0.72, 1.05)
        wd = s * {12: 1.0, 5: 0.75, 9: 0.75, 10: 0.7, 17: 0.85, 0: 0.8}.get(kind, 0.6)
        if i == 6 and spot is None and x > 150: spot = (x + 16, gy(i, x + 16)); x += 36; continue
        if i >= 7:
            f1, f2 = random.choice([WH, Y, G, ICE, LG]), random.choice([WH, Y, B, BUFF])
        else: f1, f2 = random.sample(FILL, 2)
        sign(kind, x + wd / 2, gy(i, x + wd / 2), s, f1, f2); x += wd + random.uniform(1, 5); k += 1
    for _ in range(26):                                             # grass ticks between the signs
        gx = random.uniform(0, 400); S([(gx, gy(i, gx)), (gx + random.uniform(-2, 2), gy(i, gx) - random.uniform(3, 7))], 0.8)
c.snail(spot[0], spot[1] - 0.5, 10, WH, BUFF, K, lw=1.2)
c.save()

"""Night: a barn owl in a bare ash under a waning moon; the wren asleep, the village below."""
import math, random
from common import *
random.seed(526)
DEEP = mix(B, K, 0.72); DIM = mix(B, K, 0.4); GOLD = mix(ORG, WH, 0.3)
c = C(vgrad([(0, K), (0.7, K), (0.86, mix(B, K, 0.8)), (1, mix(B, K, 0.62))]))
for _ in range(520):
    c.circ(random.uniform(0, 400), random.uniform(0, 470), random.choice([0.3, 0.4, 0.4, 0.6, 0.9]), random.choice([WH, WH, ICE, B, DIM]))
for x, y in ((40, 60), (92, 30), (150, 96), (30, 180), (350, 300), (60, 330)):
    c.line([(x - 4, y), (x + 4, y)], ICE, 0.4); c.line([(x, y - 4), (x, y + 4)], ICE, 0.4); c.circ(x, y, 1.3, WH)
# the moon, two days past full: maria, rays, a shaved edge
MX, MY, MR = 286, 122, 74
for r, col in ((MR + 16, mix(B, K, 0.75)), (MR + 8, mix(B, K, 0.5)), (MR + 3, DIM)): c.circ(MX, MY, r, col)
c.circ(MX, MY, MR, WH)
for dx, dy, rx, ry, a in ((-22, -26, 26, 19, 0.3), (10, -34, 17, 13, 0), (30, -12, 15, 19, 0.2), (-34, 6, 16, 24, -0.2), (-10, 14, 13, 9, 0.5),
                          (40, 14, 10, 12, 0), (-28, -48, 12, 7, 0.4), (16, 6, 9, 7, 0)):
    c.ell(MX + dx, MY + dy, rx, ry, a, ICE); c.ell(MX + dx + 2, MY + dy + 2, rx * 0.6, ry * 0.55, a, mix(B, WH, 0.42))
for cx, cy, r in ((-12, 48, 5), (22, 40, 3.5), (48, -34, 3), (-50, -20, 2.5), (4, 58, 2.5), (-38, 36, 3)):
    c.circ(MX + cx, MY + cy, r, WH, ICE, 0.6)
for k in range(12): a = k * 0.52; c.line([(MX - 12 + 6 * math.cos(a), MY + 48 + 6 * math.sin(a)), (MX - 12 + 24 * math.cos(a), MY + 48 + 24 * math.sin(a))], WH, 0.6)
c.poly([(MX + MR * math.cos(a) * (1.0 if math.cos(a) < 0 else 1.06), MY + MR * 1.03 * math.sin(a)) for a in [-1.571 + i * 3.1416 / 20 for i in range(21)]] +
       [(MX + MR * 0.86 * math.cos(a), MY + MR * math.sin(a)) for a in [1.571 - i * 3.1416 / 20 for i in range(21)]], K)   # the waning limb
# ---- snowfield, hedges, church and cottages
c.poly([(0, 600), (0, 520)] + [(x, 516 + 8 * math.sin(x * 0.018) + 3 * math.sin(x * 0.06)) for x in range(0, 401, 6)] + [(400, 600)], mix(B, K, 0.35))
for i in range(14):
    yy = 528 + i * 5.4; c.line([(x, yy + 4 * math.sin(x * 0.03 + i * 0.7)) for x in range((i * 37) % 50, 400, 8)][: 10 + i * 3], B if i % 2 else ICE, 0.6)
for hy, x0, x1 in ((534, 0, 180), (552, 150, 400), (576, 0, 260)):
    for x in range(x0, x1, 3): h = 3 + 3 * abs(math.sin(x * 0.4)); c.line([(x, hy + 3 * math.sin(x * 0.03)), (x + 1, hy - h + 3 * math.sin(x * 0.03))], K, 1.4)
c.poly([(300, 520), (300, 486), (306, 486), (306, 474), (309, 462), (312, 474), (312, 486), (318, 486), (318, 498), (350, 498), (350, 520)], K, DIM, 0.5)
c.poly([(318, 498), (334, 488), (350, 498)], ICE); c.poly([(304, 500), (308, 500), (308, 508), (304, 508)], Y); c.poly([(326, 504), (330, 504), (330, 512), (326, 512)], Y)
for x, w in ((238, 26), (268, 22), (358, 28)):
    c.poly([(x, 522), (x, 508), (x + w, 508), (x + w, 522)], K, DIM, 0.5); c.poly([(x - 2, 508), (x + w / 2, 497), (x + w + 2, 508)], ICE, K, 0.5)
    c.poly([(x + 5, 512), (x + 10, 512), (x + 10, 518), (x + 5, 518)], Y if x != 268 else K)
for i in range(11): c.circ(364 + 2 * math.sin(i) + i * 0.6, 494 - i * 3.4, 1 + i * 0.1, DIM)
for i in range(16):                                                              # a fox's line of prints
    x, y = 30 + i * 13, 592 - i * 2.2 - 8 * math.sin(i * 0.3); c.ell(x, y, 1.6, 1.0, 0, K)
# ---- the ash: limbs lit along their moonward edge, snow in the forks
def limbf(pts, w0, w1):
    c.taper(pts, w0 + 1.2, w1 + 1.0, DIM); c.taper(pts, w0, w1, K)
    if w0 > 2.2:
        c.taper([(p[0] + w0 * 0.3, p[1] - w0 * 0.34) for p in pts], max(0.5, w0 * 0.22), max(0.4, w1 * 0.2), ICE)
        c.taper([(p[0] + w0 * 0.12, p[1] - w0 * 0.42) for p in pts[::2]], max(0.4, w0 * 0.1), 0.35, WH)
def grow(x, y, a, L, w, d):
    n = 9; pts = [(x, y)]; bend = random.uniform(-0.3, 0.3)
    for i in range(n):
        a2 = a + bend * i / n - 0.02 * math.cos(a) * i; x += L / n * math.cos(a2); y += L / n * math.sin(a2); pts.append((x, y))
    limbf(pts, w, w * 0.66)
    if d == 0:
        c.ell(x, y, 1.3, 2.2, a2 + 1.57, K, ICE, 0.4); return                    # black ash bud
    for s in (-1, 1):
        if d < 3 or random.random() < 0.9: grow(x, y, a2 + s * random.uniform(0.25, 0.55), L * random.uniform(0.66, 0.82), w * 0.64, d - 1)
    if d > 2: c.ell(x, y - w * 0.3, w * 0.6, w * 0.3, 0, WH)
trunk = [(52 - 16 * math.sin(t * 2.2), 620 - 330 * t) for t in [i / 20 for i in range(21)]]
limbf(trunk, 34, 22)
for i in range(60):                                                              # bark furrows
    t = random.random(); x, y = 52 - 16 * math.sin(t * 2.2) + random.uniform(-13, 13), 620 - 330 * t
    c.line([(x, y), (x + random.uniform(-2, 2), y - random.uniform(8, 20))], DIM if x < 50 else B, 0.6)
c.ell(46, 420, 8, 12, 0.1, K, DIM, 0.8)                                          # a hole
PER = [(40 + 300 * t, 300 - 30 * t + 22 * math.sin(t * 3.3)) for t in [i / 30 for i in range(31)]]
grow(40, 300, -1.75, 100, 13, 6); grow(34, 330, -2.6, 70, 9, 4); grow(60, 296, -1.05, 96, 11, 6)
for i in (9, 15, 21, 26):
    grow(PER[i][0], PER[i][1], (-1.2 if i % 2 else 1.1) + random.uniform(-0.2, 0.2), 50, 3.6, 3)
grow(PER[-1][0], PER[-1][1], -0.3, 50, 4.5, 4)
limbf(PER, 15, 6)
grow(50, 380, 0.5, 90, 9, 5)
# ---- the owl
OX, OY = 166, 216
def owl():
    P = lambda u, v: (OX + u, OY + v)
    c.poly([P(-12, 86), P(-16, 122), P(-2, 128), P(10, 124), P(12, 86)], GOLD, K, 0.6)               # tail
    for u in (-9, -2, 5): c.line([P(u, 92), P(u - 1, 124)], BRN, 0.6)
    for k in range(4): c.line([P(-14, 98 + k * 7), P(11, 98 + k * 7)], GREY, 0.7)
    body = [P(34 * math.sin(a) * (1 - 0.25 * (a > 1.57 and a < 4.71) * abs(math.cos(a))), 40 - 56 * math.cos(a)) for a in [i * 6.2832 / 40 for i in range(40)]]
    c.poly(body, WH, K, 0.7)
    for _ in range(70):                                                                             # breast flecks
        u, v = random.gauss(0, 12), random.uniform(22, 92)
        if abs(u) < 22: c.poly([P(u, v), P(u - 1.2, v + 2.6), P(u + 1.2, v + 2.6)], BRN if random.random() < 0.7 else K)
    for s in (-1, 1):                                                                               # folded wings
        wing = [P(s * 20, 2), P(s * 36, 22), P(s * 39, 56), P(s * 30, 88), P(s * 14, 112), P(s * 17, 70), P(s * 21, 34)]
        c.poly(wing, GOLD, K, 0.7)
        for r in range(7):
            for q in range(3):
                fx, fy = s * (24 + q * 5 - r * 1.2), 14 + r * 12 + q * 4
                if fy < 100: c.line([P(fx - 4, fy), P(fx, fy + 6), P(fx + 4, fy)], BRN, 0.6); c.circ(*P(fx, fy + 2), 1.0, WH); c.circ(*P(fx, fy + 3.6), 0.7, K)
        for k in range(5): c.line([P(s * (17 + k * 3.4), 72 + k * 2), P(s * (14 + k * 2.6), 108 - k * 6)], GREY, 0.6)
    # head and the heart-shaped disc
    c.ell(*P(0, -10), 34, 30, 0, GOLD, K, 0.7)
    for _ in range(40): c.circ(*P(random.gauss(0, 16), random.uniform(-38, -26)), 0.8, random.choice([K, WH, GREY]))
    heart = [P(27 * math.sin(a) * (1 + 0.06 * math.cos(2 * a)), -8 - 25 * math.cos(a) * (1 if math.cos(a) < 0 else 0.82 - 0.2 * abs(math.sin(a)) + 0.2) + (6 * (1 - abs(math.sin(a))) if math.cos(a) > 0.2 else 0))
             for a in [i * 6.2832 / 60 for i in range(60)]]
    c.poly(heart, WH, BRN, 1.4)
    for s in (-1, 1):
        for k in range(9): a = -0.2 + k * 0.33; c.line([P(s * 10 + s * 5 * math.cos(a), -9 + 5 * math.sin(a)), P(s * 10 + s * 15 * math.cos(a), -9 + 15 * math.sin(a))], ICE, 0.5)
        c.ell(*P(s * 5.5, -4), 3, 8, -s * 0.5, mix(BUFF, WH, 0.3))
        c.circ(*P(s * 10.5, -10), 5.4, K); c.circ(*P(s * 10.5 + 1.6, -11.8), 1.5, WH); c.circ(*P(s * 10.5 - 1.5, -8.4), 0.7, ICE)
    c.poly([P(-2.6, -3), P(0, 9), P(2.6, -3), P(0, -8)], mix(BUFF, R, 0.2), K, 0.5)
    for s in (-1, 1):                                                                               # feathered legs, talons round the limb
        c.ell(*P(s * 9, 95), 7, 10, 0, WH, GREY, 0.6)
        for k in (-1, 0, 1): c.taper([P(s * 9 + k * 4, 102), P(s * 9 + k * 5, 109), P(s * 9 + k * 5.5, 114)], 2.2, 0.8, GREY); c.line([P(s * 9 + k * 5.5, 113), P(s * 9 + k * 5.2, 117)], K, 1.0)
owl()
py_ = [p for p in PER if abs(p[0] - 262) < 6][0]; wren(c, 262, py_[1] - 6, 1.5, -1)
for _ in range(50): c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([0.7, 1.0, 1.3]), WH)
c.save()

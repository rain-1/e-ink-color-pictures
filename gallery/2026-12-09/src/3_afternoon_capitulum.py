"""Afternoon: a composite flower head seen from above — 987 florets on the golden angle."""
import math, random
from common import *
random.seed(34)
BR = mix(R, K, 0.6); OR = mix(Y, R, 0.45); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.5); DB = mix(B, K, 0.45)
c = C(B)
CX, CY, RD = 200, 262, 118
# background: big veined leaves in blue-black, pollen in the air
def leaf(x, y, L, ang, col, vein):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    wd = lambda t: L * 0.36 * math.sin(math.pi * t ** 0.62) * (1 + 0.05 * math.sin(t * 60))
    edge = [P(L * t, wd(t)) for t in [i / 50 for i in range(51)]] + [P(L * t, -wd(t)) for t in [i / 50 for i in range(50, -1, -1)]]
    c.poly(edge, col, K, 0.5)
    c.line([P(0, 0), P(L, 0)], vein, 1.0)
    for i in range(1, 13):
        t = i / 13.5
        for s in (-1, 1):
            c.line([P(L * t, 0), P(L * (t + 0.11), s * wd(t + 0.06) * 0.6), P(L * (t + 0.17), s * wd(t + 0.12) * 0.93)], vein, 0.5)
            c.line([P(L * (t + 0.05), s * wd(t) * 0.3), P(L * (t + 0.03), s * wd(t) * 0.75)], vein, 0.35)
leaf(210, 470, 250, 0.55, DG, LG); leaf(190, 480, 240, 2.5, DG, LG)
leaf(60, 40, 190, -0.3, DB, B); leaf(330, 150, 170, -1.9, DB, B); leaf(20, 330, 150, 2.2, DB, B)
c.taper([(200 + 10 * math.sin(t * 3), 300 + 300 * t) for t in [i / 30 for i in range(31)]], 13, 17, K)
c.taper([(200 + 10 * math.sin(t * 3), 300 + 300 * t) for t in [i / 30 for i in range(31)]], 10.5, 14.5, G)
c.taper([(197 + 10 * math.sin(t * 3), 300 + 300 * t) for t in [i / 30 for i in range(31)]], 3, 4, LG)
for _ in range(500):
    x, y = random.uniform(0, 400), random.uniform(0, 600)
    c.circ(x, y, random.uniform(0.3, 0.8), random.choice([WH, Y, mix(B, WH, 0.4)]))
# bracts, then two rings of ray petals (34 + 34)
for i in range(55):
    a = 2 * math.pi * i / 55 + 0.03
    tip = (CX + 172 * math.cos(a), CY + 172 * math.sin(a))
    c.poly([(CX + 110 * math.cos(a - 0.1), CY + 110 * math.sin(a - 0.1)), tip, (CX + 110 * math.cos(a + 0.1), CY + 110 * math.sin(a + 0.1))], G, K, 0.5)
    c.line([(CX + 112 * math.cos(a), CY + 112 * math.sin(a)), tip], DG, 0.6)
def petal(a, L, wdt, fill, veinc):
    ca, sa = math.cos(a), math.sin(a)
    tw = random.uniform(-0.12, 0.12)
    def P(u, v):
        v += tw * u * u / L
        return (CX + u * ca - v * sa, CY + u * sa + v * ca)
    r0 = RD - 6
    w = lambda t: wdt * math.sin(math.pi * t ** 0.7) ** 0.8
    edge = [P(r0 + L * t, w(t)) for t in [i / 30 for i in range(31)]] + [P(r0 + L * t, -w(t)) for t in [i / 30 for i in range(30, -1, -1)]]
    c.poly(edge, fill, BR, 0.55)
    c.poly([P(r0, 0)] + [P(r0 + L * t, w(t) * 0.8) for t in (0.05, 0.12, 0.2)] + [P(r0 + L * 0.3, 0)] + [P(r0 + L * t, -w(t) * 0.8) for t in (0.2, 0.12, 0.05)], OR)
    for v in (-0.62, -0.3, 0, 0.3, 0.62):
        c.line([P(r0 + L * t, v * w(t)) for t in [0.04 + 0.9 * i / 12 for i in range(13)]], veinc, 0.45)
for ring, (L, wd, fill) in enumerate(((118, 15, mix(Y, R, 0.22)), (104, 14, Y))):
    order = list(range(34)); random.shuffle(order)
    for i in order:
        petal(2 * math.pi * (i + 0.5 * ring) / 34 + random.uniform(-.03, .03), L * random.uniform(0.9, 1.08), wd, fill, OR if ring else BR)
# the disc
c.circ(CX, CY, RD + 2, K)
N = 987
for k in range(N, 0, -1):
    r = RD * math.sqrt(k / N); a = k * 2.399963
    x, y = CX + r * math.cos(a), CY + r * math.sin(a)
    s = 1.55 + 1.75 * r / RD
    def dia(sz, col, outline=None):
        ca, sa = math.cos(a), math.sin(a)
        c.poly([(x + sz * 1.25 * ca, y + sz * 1.25 * sa), (x - sz * sa, y + sz * ca), (x - sz * 1.25 * ca, y - sz * 1.25 * sa), (x + sz * sa, y - sz * ca)], col, outline, 0.3)
    f = r / RD
    if f > 0.86:                                  # ripening seeds: striped
        dia(s, K); c.line([(x - s * math.cos(a), y - s * math.sin(a)), (x + s * math.cos(a), y + s * math.sin(a))], WH, 0.5)
    elif f > 0.6:                                 # open florets: five-point stars with pollen
        dia(s, BR)
        for j in range(5):
            aa = a + j * 1.2566
            c.line([(x, y), (x + s * 0.95 * math.cos(aa), y + s * 0.95 * math.sin(aa))], Y, 0.75)
        c.circ(x, y, s * 0.3, OR)
    elif f > 0.3:                                 # closed buds
        dia(s, BR, K); c.circ(x, y, s * 0.42, OR if k % 3 else Y)
    else:                                         # green heart
        dia(s, DG, K); c.circ(x, y, s * 0.4, LG)
# visitors
def bee(x, y, ang, sc=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + (u * ca - v * sa) * sc, y + (u * sa + v * ca) * sc)
    for s in (-1, 1):
        c.ell(*P(-1, s * 7), 8 * sc, 3.6 * sc, ang + s * 0.9, WH, K, 0.4)
        c.line([P(-1, s * 2), P(-4, s * 12)], mix(B, WH, 0.5), 0.35)
    c.ell(*P(-5, 0), 7.5 * sc, 5.2 * sc, ang, Y, K, 0.5)
    for u in (-9, -5.5, -2):
        c.line([P(u, -4.4), P(u, 4.4)], K, 1.5 * sc)
    c.circ(*P(4, 0), 4.3 * sc, K); c.circ(*P(8.5, 0), 3.1 * sc, K)
    c.circ(*P(4, 0), 2.6 * sc, mix(Y, R, 0.3))
    for s in (-1, 1): c.line([P(10, s * 1.5), P(14, s * 4)], K, 0.4)
bee(246, 226, 2.4, 1.15); bee(118, 96, 0.5, 0.8)
lx, ly = 142, 318                                   # ladybird
c.circ(lx, ly, 6.2, R, K, 0.6); c.circ(lx + 4.6, ly - 3.6, 2.9, K); c.line([(lx - 4, ly + 4.6), (lx + 4, ly - 3.4)], K, 0.6)
for dx, dy in ((-2.5, -1.5), (1.5, 2.6), (-0.5, 2.2), (-3, 2), (1, -2.5)): c.circ(lx + dx, ly + dy, 1.0, K)
c.pappus(338, 520, 26, WH, Y, 0.25)
c.save()

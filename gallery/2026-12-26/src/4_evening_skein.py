"""Evening: skeins of geese coming in to roost over a reedbed, the sun going into the fen."""
import math, random
from common import *
random.seed(426)
PUR = mix(R, B, 0.45); DUSK = mix(PUR, K, 0.35); MUD = mix(BRN, K, 0.55); HZ = 372
c = C(vgrad([(0, PUR), (0.05, R), (0.15, ORG), (0.27, Y), (0.62, Y), (0.63, mix(Y, ORG, 0.6)), (0.8, ORG), (0.92, R), (1, PUR)]))
# cloud bars catching the last light
for _ in range(46):
    y = random.uniform(4, 205); x = random.uniform(-40, 440); L = random.uniform(30, 120) * (1.2 - y / 300)
    col = PUR if y < 40 else (R if y < 100 else random.choice([R, ORG, ORG]))
    c.ell(x, y, L, random.uniform(1.0, 3.2), 0, col)
    if y > 70: c.ell(x + 6, y + 2.2, L * 0.7, 0.9, 0, Y)
# the sun, half in the water
SX = 252
for r, col in ((44, mix(Y, WH, 0.35)), (36, mix(Y, WH, 0.7)), (29, WH)): c.circ(SX, HZ - 4, r, col)
# far shore: pollard willows, a drainage mill, a church, one lit cottage
c.poly([(0, HZ + 1), (0, HZ - 7)] + [(x, HZ - 6 - 3 * math.sin(x * 0.05) - 2 * math.sin(x * 0.17)) for x in range(0, 401, 5)] + [(400, HZ + 1)], MUD)
for x in range(6, 400, 21):
    if abs(x - SX) < 34: continue
    h = 12 + 6 * math.sin(x); c.line([(x, HZ - 4), (x + 1, HZ - 4 - h)], K, 2.2)
    for k in range(11): 
        a = -math.pi * (0.1 + 0.8 * k / 10); c.line([(x + 1, HZ - 4 - h), (x + 1 + 11 * math.cos(a), HZ - 4 - h + 12 * math.sin(a))], K, 0.6)
c.poly([(58, HZ - 4), (63, HZ - 36), (73, HZ - 36), (78, HZ - 4)], K); c.poly([(62, HZ - 36), (68, HZ - 44), (74, HZ - 36)], K)
for k in range(4):
    a = 0.5 + k * math.pi / 2; ex, ey = 68 + 27 * math.cos(a), HZ - 38 + 27 * math.sin(a)
    c.line([(68, HZ - 38), (ex, ey)], K, 1.2)
    c.poly([(68 + 7 * math.cos(a), HZ - 38 + 7 * math.sin(a)), (ex, ey), (ex - 5 * math.sin(a), ey + 5 * math.cos(a)), (68 + 7 * math.cos(a) - 5 * math.sin(a), HZ - 38 + 7 * math.sin(a) + 5 * math.cos(a))], None, K, 0.6)
c.poly([(340, HZ - 4), (340, HZ - 30), (346, HZ - 42), (352, HZ - 30), (352, HZ - 4)], K); c.poly([(352, HZ - 4), (352, HZ - 20), (378, HZ - 20), (378, HZ - 4)], K)
c.poly([(118, HZ - 4), (118, HZ - 14), (128, HZ - 21), (138, HZ - 14), (138, HZ - 4)], K); c.poly([(124, HZ - 12), (128, HZ - 12), (128, HZ - 7), (124, HZ - 7)], Y)
# ---- water: reflections in broken bars, the sun's road
for _ in range(900):
    y = HZ + 2 + 226 * random.random() ** 1.3; f = (y - HZ) / 228; x = random.uniform(-20, 420); L = 4 + 26 * f * random.random()
    col = random.choice([Y, ORG, ORG, R, PUR, DUSK] if f < 0.5 else [ORG, R, PUR, DUSK, DUSK, K])
    c.line([(x, y), (x + L, y)], col, 0.5 + 1.2 * f)
for _ in range(240):
    y = HZ + 2 + 215 * random.random(); f = (y - HZ) / 228; w = 20 + 26 * f
    x = SX + random.gauss(0, w * 0.4); L = 3 + 12 * f
    c.line([(x - L / 2, y), (x + L / 2, y)], random.choice([WH, WH, Y, mix(Y, WH, 0.5)]), 0.7 + 1.4 * f)
# middle reedbed with a channel through it
for _ in range(1500):
    x = random.uniform(-5, 405)
    if 196 < x + (random.random() - 0.5) * 20 < 300: continue
    y = 404 + 16 * random.random() + 8 * math.sin(x * 0.03); h = random.uniform(9, 24)
    c.line([(x, y), (x + random.uniform(-3, 3), y - h)], random.choice([K, K, MUD, BRN]), 0.6)
    if random.random() < 0.3: c.line([(x, y - h), (x + 3, y - h + 2)], ORG, 0.7)
    if random.random() < 0.4: c.line([(x, y + 2), (x + random.uniform(-2, 2), y + 2 + h * 0.6)], K, 0.5)
# heron, a punt
hx, hy = 236, 474
c.line([(hx - 2, hy - 20), (hx - 3, hy + 6)], K, 1.0); c.line([(hx + 4, hy - 20), (hx + 5, hy + 6)], K, 1.0)
c.ell(hx, hy - 27, 15, 8, 0.35, K, K, 0.6); c.poly([(hx - 12, hy - 30), (hx - 24, hy - 14), (hx - 6, hy - 22)], K)
c.taper([(hx + 10, hy - 31), (hx + 17, hy - 38), (hx + 12, hy - 46), (hx + 9, hy - 54), (hx + 13, hy - 60)], 4.5, 2.4, K)
c.taper([(hx + 10, hy - 31), (hx + 17, hy - 38), (hx + 12, hy - 46), (hx + 9, hy - 54), (hx + 13, hy - 60)], 1.2, 0.8, K)
c.ell(hx + 14, hy - 61, 4.5, 3, 0, K, K, 0.5); c.poly([(hx + 17, hy - 63), (hx + 32, hy - 59), (hx + 17, hy - 59.5)], K, K, 0.5)
c.line([(hx + 15, hy - 63), (hx + 4, hy - 66)], K, 1.0); c.circ(hx + 15.5, hy - 61.5, 0.8, K)
for i in range(9): c.line([(hx - 6 + (i % 2) * 5, hy + 8 + i * 3), (hx + 8 - (i % 2) * 4, hy + 8 + i * 3)], K, 0.8)
c.poly([(66, 462), (150, 462), (140, 472), (78, 472)], K); c.line([(70, 462), (146, 462)], ORG, 0.9); c.line([(132, 468), (146, 408)], K, 1.3)
for i in range(7): c.line([(74 + i * 2, 476 + i * 3), (142 - i * 3, 476 + i * 3)], K, 0.8)
# ---- the geese
def goose(x, y, sz, hdg, ph, col=K, detail=False):
    ca, sa = math.cos(hdg), math.sin(hdg); up = -1 if abs(hdg) > 1.57 else 1
    P = lambda u, v: (x + (u * ca - v * up * sa) * sz, y + (u * sa + v * up * ca) * sz)
    h = 0.78 * math.sin(ph)
    for k, (s, dx) in enumerate(((0.7, 0.22), (1, 0))):                       # far wing, near wing
        hh = -h * s - (0.12 if k == 0 else 0)
        c.poly([P(0.24 + dx, 0), P(0.22 + dx, hh * 0.5), P(0.08 + dx, hh * 0.85), P(-0.16 + dx, hh), P(-0.36 + dx, hh * 0.72), P(-0.34 + dx, hh * 0.3), P(-0.28 + dx, 0)],
               mix(col, PUR, 0.35) if k == 0 and detail else col)
    c.poly([P(0.42, -0.02), P(0.3, -0.12), P(0, -0.16), P(-0.36, -0.08), P(-0.56, 0), P(-0.36, 0.1), P(0, 0.17), P(0.3, 0.12)], col)
    c.taper([P(0.36, 0), P(0.6, -0.03), P(0.8, -0.05)], 0.11 * sz, 0.07 * sz, col)
    c.ell(*P(0.84, -0.05), 0.075 * sz, 0.055 * sz, hdg, col); c.poly([P(0.88, -0.09), P(1.0, -0.03), P(0.88, 0)], col)
    if detail:
        c.line([P(-0.4, -0.06), P(-0.42, 0.07)], WH, 0.045 * sz); c.poly([P(0.92, -0.07), P(1.0, -0.03), P(0.92, -0.01)], mix(R, WH, 0.3))
        c.line([P(-0.3, 0.1), P(-0.48, 0.12)], mix(R, WH, 0.3), 0.03 * sz)
        for t in (0.3, 0.5, 0.7, 0.88): c.line([P(0.16 - 0.2 * t, -h * t * 0.95), P(-0.3 - 0.02 * t, -h * t * 0.8)], mix(BRN, WH, 0.4), 0.6)
def skein(lx, ly, hdg, n1, n2, sz, gap, spread, detail=False, shrink=0.0):
    for arm, n in ((1, n1), (-1, n2)):
        for i in range(0 if arm == 1 else 1, n):
            a = hdg + math.pi + arm * spread
            d = gap * i * (1 - shrink * i / 2 / max(n, 1))
            x = lx + d * math.cos(a) + random.uniform(-1, 1) * gap * 0.12; y = ly + d * math.sin(a) * 0.8 + random.uniform(-1, 1) * gap * 0.15
            goose(x, y, sz * (1 - shrink * i / max(n, 1)) * (1 if arm == 1 else 0.93), hdg + random.uniform(-0.05, 0.05), i * 1.1 + arm + lx, MUD if detail else K, detail)
skein(212, 322, math.pi + 0.12, 14, 17, 7, 6.5, 0.38)
skein(352, 246, math.pi + 0.16, 9, 12, 13, 12, 0.42)
skein(60, 204, math.pi + 0.2, 6, 4, 18, 17, 0.5)
skein(120, 62, math.pi + 0.08, 6, 5, 52, 50, 0.5, True, 0.35)
# ---- foreground reeds, backlit
def reed(x0, top, lean, w):
    Ht = 600 - top
    pts = [(x0 + lean * Ht * t * t, 600 - Ht * t) for t in [i / 30 for i in range(31)]]
    c.taper(pts, w, w * 0.4, K); c.taper([(p[0] + w * 0.3, p[1]) for p in pts[:24]], 0.5, 0.35, ORG)
    for i in range(5, 27, 3):                                                  # leaves
        s = 1 if (i // 3 + int(x0)) % 2 else -1; L = random.uniform(34, 62) * (1.1 - i / 60); px, py = pts[i]
        lp = [(px + s * L * t, py - L * 0.75 * t + L * 0.9 * t * t) for t in [k / 10 for k in range(11)]]
        c.taper(lp, w * 0.9, 0.4, K if random.random() < 0.75 else MUD)
    tx, ty = pts[-1]; s = 1 if lean >= 0 else -1; PL = random.uniform(34, 50)
    axis = [(tx + s * PL * 0.55 * t * t, ty - PL * t + PL * 0.35 * t * t) for t in [k / 14 for k in range(15)]]
    for k, (ax, ay) in enumerate(axis[1:]):                                    # the plume
        for j in range(3):
            L = PL * 0.42 * math.sin(math.pi * (k + 1) / 15.5) + 3; a = 0.5 + 0.35 * j + 0.4 * k / 14
            ex, ey = ax + s * L * math.sin(a) * (0.7 + 0.2 * j), ay + L * math.cos(a) * 0.9
            c.line([(ax, ay), ((ax + ex) / 2 + s * 1.5, (ay + ey) / 2 - 1.5), (ex, ey)], [MUD, BRN, K][j], 0.8)
            c.circ(ex, ey, 0.75, ORG if (k + j) % 3 == 0 else MUD)
    c.taper(axis, 1.1, 0.5, K)
    return pts
random.seed(44)
stems = [reed(x, top, lean, w) for x, top, lean, w in sorted([(random.uniform(-10, 410), random.uniform(250, 455), random.uniform(-0.12, 0.12), random.uniform(1.6, 2.8)) for _ in range(30)], key=lambda r: -r[1])
         if not (215 < x < 292 and top < 430)]
wp = stems[len(stems) // 2][16]; wren(c, wp[0] - 2, wp[1] + 6, 1.45, 1)
for _ in range(330):                                                           # the dark sedge at our feet
    x = random.uniform(-10, 410); h = random.uniform(16, 70) * (0.5 if 215 < x < 292 else 1); b = random.uniform(-0.6, 0.6)
    c.taper([(x + b * h * t * t, 600 - h * t) for t in [i / 8 for i in range(9)]], 1.6, 0.4, random.choice([K, K, K, MUD, DUSK]))
c.save()

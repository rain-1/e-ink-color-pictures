"""Night: the mail goes over above the cloud; through a gap, a town, a river, a train, a beacon turning."""
import math, random
from common import *
random.seed(1217)
ICE = mix(B, WH, 0.5); DEEP = mix(B, K, 0.62); DIM = mix(B, K, 0.35); OR = mix(R, Y, 0.5); BR = mix(R, K, 0.6); LIT = mix(Y, WH, 0.3)
c = C(K)
# ---- stars and a half moon
for _ in range(420):
    c.circ(random.uniform(0, 400), random.uniform(0, 240) ** 1.0, random.choice([0.3, 0.4, 0.4, 0.6, 0.9]), random.choice([WH, WH, ICE, B, Y]))
for x, y in ((40, 36), (112, 78), (236, 30), (372, 150), (22, 170), (290, 96)):
    c.line([(x - 4, y), (x + 4, y)], WH, 0.4); c.line([(x, y - 4), (x, y + 4)], WH, 0.4); c.circ(x, y, 1.2, WH)
c.glow(336, 58, 34, B, 0.5); c.circ(336, 58, 19, WH); c.rect(315, 38, 336, 78, K); c.ell(336, 58, 5, 19, 0, K)
c.glow(325, 58, 20, K, 0.9)
for cx, cy, r in ((343, 50, 3), (347, 63, 2.2), (341, 70, 1.6), (350, 56, 1.3)): c.circ(cx, cy, r, ICE)
# ---- the ground, seen through the gap: field pattern, river, roads, a town
GX, GY = 205, 452
def g(u, v): return (GX + u + v * 0.35, GY + v * 0.5)                    # squashed, slightly sheared map
for k in range(-14, 15):                                                 # hedges
    c.line([g(k * 26 + 9 * math.sin(k), -230), g(k * 26 + 14 * math.sin(k * 2.1), 0), g(k * 26 - 8 * math.sin(k), 300)], DEEP, 0.6)
    c.line([g(-330, k * 24 + 6 * math.sin(k * 1.7)), g(0, k * 24), g(330, k * 24 + 10 * math.sin(k))], DEEP, 0.6)
river = [g(-150 + 60 * math.sin(t * 5.2) + 250 * t, -200 + 480 * t) for t in [i / 60 for i in range(61)]]
c.taper(river, 3, 9, DIM); c.taper([(x + 1, y) for x, y in river], 1, 4, B)
for i in range(8, 60, 3): x, y = river[i]; c.line([(x - 2 - i * 0.05, y), (x + 3 + i * 0.05, y)], WH if i % 2 else ICE, 0.7)
def lights(p, q, n, col=Y, r=0.7):
    for i in range(n + 1): t = i / n; c.circ(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, r, col)
ca, sa = math.cos(0.42), math.sin(0.42)
tw = lambda i, j: g((i * ca - j * sa) * 7.5, (i * sa + j * ca) * 7.5)
for i in range(-13, 14):
    for j in range(-13, 14):
        d = math.hypot(i, j)
        if random.random() < math.exp(-(d / 7.5) ** 2) * 0.95:
            x, y = tw(i + random.uniform(-0.2, 0.2), j + random.uniform(-0.2, 0.2))
            c.circ(x, y, random.choice([0.6, 0.8, 1.1]), random.choice([Y, Y, Y, OR, WH, LIT]))
for a, L in ((0, 46), (1, 46), (2, 46), (3, 46), (0.5, 30), (2.5, 34)):  # roads out of town, lamps thinning
    di, dj = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2)
    for k in range(0, L):
        if k < 8 or k % (2 + k // 12) == 0: c.circ(*tw(di * k, dj * k), 0.9 if k < 14 else 0.7, Y if k % 5 else WH)
c.glow(*tw(0, 0), 16, Y, 0.35, ry=9)
for vx, vy, n in ((-120, 70, 16), (118, -96, 12), (150, 120, 14), (-60, -150, 9)):   # villages
    for _ in range(n): c.circ(*g(vx + random.gauss(0, 9), vy + random.gauss(0, 9)), 0.7, random.choice([Y, OR, Y]))
rail = [g(-260 + 520 * t, 96 - 150 * t + 30 * math.sin(t * 4)) for t in [i / 80 for i in range(81)]]
c.line(rail, DIM, 0.6)
for i in range(30, 40): c.rect(rail[i][0] - 1.6, rail[i][1] - 1.1, rail[i][0] + 1.6, rail[i][1] + 1.1, Y if i < 39 else R)   # the night train
hx, hy = rail[29]; c.poly([(hx, hy), (hx - 20, hy + 2), (hx - 19, hy + 8)], LIT); c.circ(hx, hy, 1.4, WH)
for i in range(8): c.circ(rail[40][0] + i * 2.5, rail[40][1] - 3 - i * 1.6, 1 + i * 0.35, DIM)
bx, by = g(96, 60)                                                       # airway beacon
for a in (-0.5, 2.64):
    c.poly([(bx, by), (bx + 70 * math.cos(a - 0.05), by + 32 * math.sin(a - 0.05)), (bx + 70 * math.cos(a + 0.05), by + 32 * math.sin(a + 0.05))], mix(K, WH, 0.45))
c.circ(bx, by, 2.2, WH); c.circ(bx, by + 5, 1.1, R)
# ---- cloud deck: scalloped tops rimmed by the moon, with one hole
def puff(x, y, r, rim=1.0):
    c.circ(x, y, r, K)
    c.arc(x, y, r * 0.96, -2.5, 0.25, ICE if rim > 0.5 else B, max(0.6, r * 0.07), n=14)
    c.arc(x, y, r * 0.96, -1.5, -0.35, WH, max(0.5, r * 0.05), n=8)
    for q, a0, a1 in ((0.72, -2.2, -0.1), (0.48, -1.9, -0.4)): c.arc(x, y, r * q, a0, a1, B if q > 0.5 else DIM, max(0.5, r * 0.04), n=10)
def hole(x, y):
    a = math.atan2(y - GY, x - GX)
    return ((x - GX) / (118 + 16 * math.sin(a * 3))) ** 2 + ((y - GY) / (88 + 12 * math.cos(a * 5 + 1))) ** 2
c.rect(0, 232, 400, 238, K); c.line([(0, 233), (400, 233)], DIM, 0.8)
y = 236.0
while y < 640:
    f = (y - 236) / 364; r = 5 + 40 * f ** 1.15
    x = random.uniform(-r, 0)
    while x < 400 + r:
        yy = y + random.uniform(-r * 0.25, r * 0.25); h = hole(x, yy - r * 0.4)
        if h > 1.0: puff(x, yy, r * random.uniform(0.85, 1.2), 1.0 if h > 1.25 else 0.3)
        x += r * random.uniform(1.0, 1.5)
    y += r * 0.5
# ---- the mail plane
PX, PY, SC = 196, 138, 1.4
P = lambda u, v: (PX + u * SC, PY + v * SC)
c.poly([P(30, 12), P(150, 78), P(132, 96)], mix(K, Y, 0.2))               # landing light feeling for the cloud
for u, v in ((-70, -1), (-76, 3)): c.ell(*P(u, v), 13 * SC, 1.6 * SC, 0, B, ICE, 0.5)        # tailplane
c.poly([P(-58, -5), P(-72, -25), P(-82, -24), P(-80, -1)], ICE, WH, 0.6)
for k, col in enumerate((R, WH, B)): c.poly([P(-74 - k * 2.7, -22 + k * 0.4), P(-71.3 - k * 2.7, -22.4 + k * 0.4), P(-73 - k * 2.3, -2), P(-75.6 - k * 2.3, -2)], col)
fus = [P(60, -5), P(65, 1), P(60, 8), P(22, 11), (P(-40, 6)), P(-80, 1), P(-80, -3), P(-40, -8), P(8, -10), P(50, -9)]
c.poly(fus, ICE, WH, 0.6)
c.poly([P(65, 1), P(60, 8), P(22, 11), P(-40, 6), P(-80, 1), P(-40, 2), P(20, 4)], DIM)        # belly in shadow
for u in range(-66, 20, 9): c.line([P(u, -7.4 + 0.04 * (u + 40) * (u < -40)), P(u, 5)], B, 0.4)
c.rect(*P(36, -9), *P(60, 8), mix(K, WH, 0.35), None)
for u in (40, 45, 50, 55): c.line([P(u, -7), P(u, 6)], K, 0.6); c.line([P(u, 9), P(u - 7, 13)], OR, 1.3); c.line([P(u - 7, 13), P(u - 12, 15)], Y, 0.7)
c.text(*P(-28, -1), "MAIL 17", 9.5, K, font="DejaVuSans-Bold.ttf")
def slab(u0, u1, v, col):
    ts = [i / 12 for i in range(13)]
    c.poly([P(u0 + (u1 - u0) * t, v - 3.4 * math.sin(math.pi * t ** 0.6)) for t in ts] + [P(u0 + (u1 - u0) * t, v + 1.2 * math.sin(math.pi * t ** 0.6)) for t in reversed(ts)], col, K, 0.5)
    c.line([P(u0 + (u1 - u0) * t, v - 3.0 * math.sin(math.pi * t ** 0.6)) for t in ts[1:10]], WH, 0.5)
for u in (14, 38): c.line([P(u, 11), P(u - 3, -30)], ICE, 1.4)            # interplane struts
c.line([P(14, 11), P(35, -30)], ICE, 0.5); c.line([P(38, 11), P(11, -30)], ICE, 0.5)
for u in (18, 30): c.line([P(u, -9), P(u - 1, -30)], ICE, 1.0)
slab(2, 50, 11, Y); slab(-2, 50, -31, Y)
c.circ(*P(48, -31), 1.6, G); c.glow(*P(48, -31), 6, G, 0.6); c.circ(*P(-80, -12), 1.3, WH)       # starboard light, tail light
c.line([P(30, 11), P(34, 27)], ICE, 1.4); c.line([P(44, 9), P(34, 27)], ICE, 1.4)              # undercarriage
c.circ(*P(34, 28), 7.5 * SC, K, ICE, 0.9); c.circ(*P(34, 28), 2.6 * SC, ICE); c.line([P(-74, 2), P(-79, 8)], ICE, 1.0)
c.ell(*P(67, 1), 1.6 * SC, 24 * SC, 0, None, ICE, 0.5); c.line([P(67, -24), P(67, 26)], mix(K, WH, 0.4), 0.8); c.circ(*P(66, 1), 2.6, WH)
# the pilot: helmet, goggles, scarf, a little light from the instruments
c.poly([P(4, -10), P(8, -16), P(10, -10)], WH); c.glow(*P(-2, -10), 6, Y, 0.7)
c.circ(*P(-3, -13), 4.6 * SC * 0.8, BR, K, 0.5); c.circ(*P(-0.5, -13.5), 1.5, WH, K, 0.4)
sc_ = [P(-6, -10)] + [P(-6 - i * 3, -11 - 2.2 * math.sin(i * 0.9) - i * 0.5) for i in range(1, 9)]
c.taper(sc_, 2.6, 0.8, R)
# the day's dart: one letter has made other arrangements
dart(c, 62, 196, 13, 0.25, WH, ICE, K)
for i in range(7): c.circ(52 - i * 6, 192 - i * 2.2 + 0.2 * i * i, 0.5, ICE)
c.save()

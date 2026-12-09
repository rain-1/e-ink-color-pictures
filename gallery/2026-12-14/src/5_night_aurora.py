"""Night: the other half of the polar year — aurora australis over the Barrier edge, emperors on the sea ice."""
import math, random
from common import *
random.seed(1912)
ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.4); DEEP = mix(B, K, 0.7); LG = mix(G, WH, 0.5); DG = mix(G, K, 0.6); OR = mix(Y, R, 0.4)
c = C(K)
# southern sky on a polar projection about the celestial pole: (RA h, Dec, mag)
PX, PY, KS, ROT = 214, 118, 4.7, 2.3
def sky(ra, dec):
    r = (90 + dec) * KS; a = ra * math.pi / 12 + ROT; return (PX + r * math.cos(a), PY + r * math.sin(a))
for _ in range(2600):                                        # the Milky Way runs through the Cross and Carina
    ra = random.uniform(6.5, 17.5); x, y = sky(ra, -61 + random.gauss(0, 4.5) + 4 * math.sin(ra))
    c.circ(x, y, random.choice([0.3, 0.3, 0.45]), random.choice([DIM, DIM, B, ICE]))
for _ in range(520):
    c.circ(random.uniform(0, 400), random.uniform(0, 350), random.choice([0.3, 0.4, 0.4, 0.6, 0.85]), random.choice([WH, WH, ICE, B]))
for (ra, dec, n, sp) in ((5.4, -69.8, 260, 9), (0.88, -72.8, 120, 5.5)):      # the Magellanic Clouds
    x0, y0 = sky(ra, dec)
    for _ in range(n): c.circ(random.gauss(x0, sp), random.gauss(y0, sp * 0.7), 0.4, random.choice([ICE, WH, DIM]))
STARS = [(12.44, -63.1, 0.8), (12.80, -59.7, 1.3), (12.52, -57.1, 1.6), (12.25, -58.7, 2.8), (12.36, -60.4, 3.6), (14.66, -60.8, -0.3), (14.06, -60.4, 0.6),
         (6.40, -52.7, -0.7), (1.63, -57.2, 0.5), (9.22, -69.7, 1.7), (8.38, -59.5, 1.9), (9.28, -59.3, 2.2), (8.16, -47.3, 1.8), (16.81, -69.0, 1.9),
         (20.43, -56.7, 1.9), (22.14, -47.0, 1.7), (0.43, -77.3, 2.8), (3.79, -74.2, 3.2), (12.62, -69.1, 2.7), (15.92, -63.4, 2.9), (10.72, -64.4, 2.8), (17.42, -55.5, 2.8)]
def stars():
    for ra, dec, m in STARS:
        x, y = sky(ra, dec); r = max(0.75, 2.9 - 0.7 * m) * 0.8
        if m < 1.4:
            L = r * 4; c.line([(x - L, y), (x + L, y)], WH, 0.4); c.line([(x, y - L), (x, y + L)], WH, 0.4)
        c.circ(x, y, r, OR if (ra, dec) == (12.52, -57.1) else WH)
stars()
# aurora: three folded curtains of rays, bright hem, red fringe at the top
def curtain(x0, x1, y0, slope, amp, folds, hgt, seed, n=330, gain=1.0):
    rnd = random.Random(seed); ph = [rnd.uniform(0, 6) for _ in range(4)]
    items = []
    for i in range(n):
        t = i / (n - 1); u = 2 * math.pi * folds * t + ph[0]
        x = x0 + (x1 - x0) * t + amp * math.sin(u); y = y0 + slope * t + amp * 0.42 * math.cos(u) + 8 * math.sin(t * 7 + ph[1])
        I = gain * (0.45 + 0.3 * math.sin(t * 23 + ph[2]) + 0.25 * math.sin(t * 61 + ph[3])) * (0.55 + 0.45 * math.sin(math.pi * t) ** 0.5)
        h = hgt * (0.65 + 0.35 * math.sin(t * 13 + ph[1])) * (0.8 + 0.4 * rnd.random())
        items.append((math.cos(u), x, y, max(0.08, I), h))
    for _, x, y, I, h in sorted(items):                      # far folds first
        m = 12
        for j in range(m):
            s0, s1 = j / m, (j + 1) / m
            if s0 < 0.07: col = mix(K, mix(G, WH, 0.55), min(1, I * 1.5))
            elif s0 < 0.6: col = mix(K, G, min(1, I * 1.25 * (1 - s0) ** 0.9))
            else: col = mix(mix(K, G, I * 0.45), mix(R, B, 0.35), 0.5 * I * (s0 - 0.5) * 2 * (1.25 - s0))
            c.line([(x - 6 * s0, y - h * s0), (x - 6 * s1, y - h * s1)], col, 1.0)
curtain(-30, 300, 175, 70, 22, 2.2, 150, 1, gain=0.95)
curtain(60, 440, 215, 78, 30, 2.8, 190, 2, gain=1.25)
curtain(-40, 330, 300, 20, 36, 2.4, 210, 3, gain=1.6)
stars()
# the Barrier: an ice cliff across the picture, lit green from above
HZ = 372
cl_top = lambda x: 322 + 7 * math.sin(x * 0.017 + 1) + 3 * math.sin(x * 0.06) + (9 if 150 < x < 196 else 0) + (5 if x > 330 else 0)
c.poly([(x, cl_top(x)) for x in range(-2, 404, 2)] + [(402, HZ), (-2, HZ)], DEEP)
for x in range(0, 400, 2):
    t = cl_top(x); v = 0.5 + 0.5 * math.sin(x * 0.16) * math.sin(x * 0.043 + 2)
    c.line([(x, t + 1), (x, t + 4 + 22 * v)], mix(DEEP, LG, 0.55 * v + 0.15), 1.4)
    if random.random() < 0.22: c.line([(x, t + 2), (x + random.uniform(-2, 2), HZ)], random.choice([K, DIM, B]), 0.6)
c.line([(x, cl_top(x)) for x in range(-2, 404, 2)], LG, 1.2)
for cx in (58, 236, 352):                                    # sea caves at the waterline
    c.poly([(cx - 10, HZ), (cx - 7, HZ - 13), (cx, HZ - 19), (cx + 8, HZ - 12), (cx + 11, HZ)], K, B, 0.5)
# the sea: black, carrying the aurora back in broken strokes; pancake ice
for _ in range(900):
    y = random.uniform(HZ + 1, 470); x = random.gauss(170, 120); f = (y - HZ) / 100; L = random.uniform(2, 5 + 16 * f)
    c.line([(x, y), (x + L, y)], random.choice([G, G, DG, LG, DIM]), 0.5 + 0.5 * f)
c.line([(0, HZ), (400, HZ)], ICE, 0.7)
for _ in range(95):
    y = random.uniform(HZ + 5, 478); f = (y - HZ) / 106; x = random.uniform(-10, 410); rx = (4 + 13 * f) * random.uniform(0.6, 1.3)
    c.ell(x, y, rx, rx * 0.26, 0, DEEP, ICE, 0.5); c.line([(x - rx * 0.6, y - rx * 0.1), (x + rx * 0.3, y - rx * 0.14)], LG, 0.5)
# fast ice in the foreground with pressure ridges and drifted snow
edge = lambda x: 474 + 8 * math.sin(x * 0.02 + 2) + 4 * math.sin(x * 0.07)
c.poly([(x, edge(x)) for x in range(-2, 404, 3)] + [(402, 602), (-2, 602)], mix(B, K, 0.8))
c.line([(x, edge(x)) for x in range(-2, 404, 3)], LG, 1.3); c.line([(x, edge(x) + 3) for x in range(-2, 404, 3)], B, 0.8)
for _ in range(150):
    y = random.uniform(482, 600); f = (y - 474) / 126; x = random.uniform(-20, 400); L = random.uniform(10, 50) * (0.5 + f)
    c.line([(x + L * i / 6, y - (1 + 3 * f) * math.sin(math.pi * i / 6)) for i in range(7)], random.choice([B, B, DIM, ICE, DG]), 0.5 + 0.5 * f)
for x0, y0, n in ((300, 500, 9), (20, 560, 7)):
    for i in range(n):
        x = x0 + i * 11 + random.uniform(-3, 3); h = random.uniform(7, 17)
        c.poly([(x - 7, y0 + 2), (x - 2, y0 - h), (x + 3, y0 - h * 0.6), (x + 8, y0 + 2)], DEEP, ICE, 0.6); c.line([(x - 2, y0 - h), (x + 1, y0)], LG, 0.5)
# emperors
def penguin(x, y, h, d=1, chick=False, bow=0.0):
    s = h / 60
    P = lambda u, v: (x + d * u * s + bow * d * max(0, -v - 30) * 0.5 * s, y + v * s)
    c.ell(x, y + 1 * s, 12 * s, 2.5 * s, 0, K)
    body = [P(-9, -2), P(-11, -20), P(-9, -40), P(-5, -50), P(-3, -58), P(2, -60), P(6, -56), P(6, -48), P(9, -38), P(10, -20), P(8, -2)]
    c.poly(body, K, ICE, 0.7)
    c.poly([P(-1, -3), P(-3, -20), P(-1, -40), P(2, -47), P(5.5, -45), P(8.5, -36), P(9, -20), P(7.5, -3)], WH)
    c.poly([P(1, -46), P(3, -50), P(6, -49.5), P(7, -44), P(3, -41)], Y); c.line([P(2, -47), P(5, -41)], OR, 1.0 * s)
    c.poly([P(5, -57), P(13, -54.5), P(5.5, -53.5)], K, ICE, 0.4); c.line([P(6.5, -54.6), P(11.5, -54.6)], OR, 0.8 * s)
    c.circ(*P(3, -56.5), 0.9 * s, WH)
    c.poly([P(-9, -42), P(-13, -22), P(-11, -12), P(-8, -24)], K, ICE, 0.5)                # flipper
    c.poly([P(2, -2), P(9, -2), P(11, 1), P(3, 1)], K, ICE, 0.4)
    if chick:
        cx, cy = P(13, 0); cs = s * 0.9
        c.ell(cx, cy - 9 * cs, 6.5 * cs, 9 * cs, 0, mix(K, WH, 0.6), K, 0.5); c.circ(cx + d * 1 * cs, cy - 20 * cs, 4.6 * cs, K)
        c.ell(cx + d * 1.8 * cs, cy - 19.5 * cs, 2.6 * cs, 2.2 * cs, 0, WH); c.circ(cx + d * 2.4 * cs, cy - 20 * cs, 0.7 * cs, K)
        c.poly([(cx + d * 5 * cs, cy - 20.5 * cs), (cx + d * 8.5 * cs, cy - 19.5 * cs), (cx + d * 5 * cs, cy - 18.5 * cs)], K)
for i in range(46):                                           # the distant huddle and its stragglers
    x = random.gauss(118, 46) if i < 36 else random.uniform(230, 390); y = 486 + random.uniform(0, 14) + (0 if i < 36 else 6)
    penguin(x, y, random.uniform(15, 20), random.choice([-1, 1]))
c.flag(252, 512, 46, R, ICE, d=1, wave=0.4)
for x, y, h, d, ch, bow in ((330, 548, 52, -1, False, 0), (296, 556, 58, 1, True, 0.3), (64, 586, 84, 1, True, 0.5), (136, 592, 92, -1, False, 0.15), (214, 578, 70, -1, False, 0), (372, 596, 76, -1, True, 0.4)):
    penguin(x, y, h, d, ch, bow)
c.save()

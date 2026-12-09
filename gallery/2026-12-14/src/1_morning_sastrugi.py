"""Morning: four sledges and their dog teams cross the sastrugi toward the mountains under a low sun."""
import math, random
from common import *
random.seed(1911)
ICE = mix(B, WH, 0.6); SH = mix(B, WH, 0.35); OR = mix(Y, R, 0.4); BR = mix(R, K, 0.55); GR = mix(K, WH, 0.55); BUFF = mix(Y, WH, 0.55)
c = C(vgrad([(0, mix(Y, WH, 0.75)), (0.1, mix(Y, WH, 0.35)), (0.2, Y), (0.42, Y), (0.43, WH), (1, WH)]))
HZ = 248; SX, SY = 86, 196
# sun with halo rings and rays
for i in range(72):
    a = 2 * math.pi * i / 72; L = 150 if i % 2 else 240
    c.line([(SX + 30 * math.cos(a), SY + 30 * math.sin(a)), (SX + L * math.cos(a), SY + L * math.sin(a))], mix(Y, WH, 0.6) if i % 2 else BUFF, 0.7)
for r, col in ((64, mix(Y, WH, 0.5)), (48, mix(Y, WH, 0.75)), (34, WH)): c.circ(SX, SY, r, col)
c.circ(SX, SY, 21, WH, OR, 0.7)
# cirrus streaks
for _ in range(60):
    y = random.uniform(8, 190); x = random.uniform(-40, 400); L = random.uniform(30, 150)
    col = random.choice([WH, WH, OR, mix(Y, R, 0.2)])
    c.line([(x + L * t, y + 3 * math.sin(t * 5 + x) - 10 * t) for t in [i / 12 for i in range(13)]], col, random.choice([0.7, 1.0, 1.6]))
# distant range: three ridges with hatched rock faces and snowfields
def ridge(base, amp, seed, fill, rock, hatch):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6) for _ in range(5)]
    top = lambda x: base - amp * (0.55 + 0.25 * math.sin(x * 0.021 + ph[0]) + 0.14 * math.sin(x * 0.057 + ph[1]) + 0.08 * abs(math.sin(x * 0.13 + ph[2])) + 0.05 * math.sin(x * 0.31 + ph[3]))
    pts = [(x, top(x)) for x in range(-2, 404, 2)]
    c.poly(pts + [(402, HZ + 6), (-2, HZ + 6)], fill)
    for x in range(0, 400, 3):
        t = top(x); slope = top(x + 3) - top(x - 3)
        if slope > 0.4:                                    # faces turned from the sun: rock and shadow
            L = rnd.uniform(0.35, 0.8) * (HZ - t)
            c.line([(x, t + 1), (x + 5, t + L)], rock, 1.1)
            if rnd.random() < 0.6: c.line([(x + 1.5, t + 3), (x + 4, t + L * 0.6)], hatch, 0.6)
        elif slope < -0.5 and rnd.random() < 0.7:
            c.line([(x, t + 1.5), (x - 4, t + rnd.uniform(5, 16))], WH, 0.9)
    c.line(pts, K, 0.6)
ridge(HZ, 78, 3, ICE, B, mix(B, K, 0.4)); ridge(HZ, 50, 8, WH, B, K); ridge(HZ + 2, 26, 5, ICE, mix(B, K, 0.3), K)
c.line([(0, HZ + 1), (400, HZ + 1)], B, 1.0)
# the plateau: wind-carved sastrugi in perspective, all leaning with the wind
def sastruga(x, y, L, hgt):
    ang = -0.10
    P = lambda u, v: (x + u * math.cos(ang) - v * math.sin(ang), y + u * math.sin(ang) + v * math.cos(ang))
    n = 14; lip = [P(L * i / n, -hgt * math.sin(math.pi * (i / n) ** 0.55) * (1 + 0.15 * math.sin(i * 2.1 + x))) for i in range(n + 1)]
    under = [P(L * i / n, hgt * 0.75 * math.sin(math.pi * (i / n) ** 1.6)) for i in range(n, -1, -1)]
    c.poly([P(L * 0.1, hgt * 0.4), P(L * 1.5, hgt * 2.6), P(L * 0.95, hgt * 0.3)], ICE)      # long cast shadow
    c.poly(lip + under, SH)
    c.poly(lip + [P(L * i / n, -hgt * 0.1 + hgt * 0.45 * math.sin(math.pi * (i / n) ** 1.6)) for i in range(n, -1, -1)], WH)
    c.line(lip, B, max(0.5, hgt * 0.09))
    c.line([P(L * i / n, -hgt * 0.5 * math.sin(math.pi * (i / n) ** 0.55)) for i in range(2, n - 2)], BUFF, max(0.5, hgt * 0.12))
    for i in range(3, n, 2):
        u = L * i / n; c.line([P(u, hgt * 0.15), P(u + hgt * 0.5, hgt * 0.7 * math.sin(math.pi * (i / n) ** 1.6))], B, 0.45)
y = HZ + 5
while y < 620:
    f = (y - HZ) / (600 - HZ); L = 14 + 110 * f; hgt = 1.2 + 11 * f
    x = random.uniform(-L, 0)
    while x < 400:
        if random.random() < 0.8: sastruga(x, y + random.uniform(-2, 2) * (1 + 4 * f), L * random.uniform(0.6, 1.2), hgt * random.uniform(0.7, 1.2))
        x += L * random.uniform(0.9, 1.6)
    y += 3.5 + 19 * f
# sun glitter path
for _ in range(500):
    y = random.uniform(HZ + 3, 600); f = (y - HZ) / (600 - HZ)
    x = random.gauss(SX + 40 * f, 12 + 40 * f)
    c.line([(x, y), (x + 2 + 6 * f, y)], random.choice([Y, Y, OR]), 0.6)
# the caravan: trail first, then far-to-near teams
trail = lambda t: (392 - 70 * t - 190 * t ** 2.2, 292 + 40 * t + 190 * t ** 1.8)
for off in (-1, 1):
    c.line([(trail(t)[0], trail(t)[1] + off * (1 + 5 * t)) for t in [i / 60 for i in range(61)]], B, 0.7)
def man(x, y, sc, d=-1, pole=True):
    P = lambda u, v: (x + d * u * sc, y + v * sc)
    c.ell(x + 10 * sc, y + 2 * sc, 16 * sc, 2 * sc, 0.12, SH)
    c.line([P(-17, 0), P(17, 0), P(20, -1.6)], K, 1.1 * sc)                      # skis
    c.line([P(-3, -15), P(-5, 0)], K, 3.4 * sc); c.line([P(-1, -15), P(5, -7), P(4, 0)], K, 3.4 * sc)
    c.poly([P(-5, -31), P(3, -32), P(4.5, -14), P(-5.5, -13)], BR, K, 0.5)        # anorak
    c.line([P(-5, -20), P(4.5, -21)], R, 1.2 * sc)
    c.circ(*P(0, -35.5), 4.6 * sc, K); c.circ(*P(1.4, -35), 2.5 * sc, mix(R, Y, 0.6))
    c.line([P(-4, -37), P(-6, -33), P(-3, -31)], GR, 1.6 * sc)                    # fur hood
    c.line([P(1, -28), P(8, -21), P(12, -22)], K, 2.4 * sc)
    if pole: c.line([P(12, -30), P(13, 0)], BR, 1.0 * sc); c.circ(*P(13, -1.5), 1.6 * sc, None, K, 0.4)
def sledge(x, y, sc, d=-1, pennant=False):
    P = lambda u, v: (x + d * u * sc, y + v * sc)
    c.poly([P(-48, 1), P(40, 1), P(60, 8), P(-30, 8)], SH)
    c.line([P(-46, 0), P(38, 0), P(44, -2), P(47, -6)], K, 1.8 * sc)              # runner
    for u in (-40, -20, 0, 20, 36): c.line([P(u, 0), P(u, -7)], K, 1.2 * sc)
    c.line([P(-44, -7), P(40, -7), P(47, -6)], BR, 1.6 * sc)
    cols = [BUFF, OR, WH, BUFF, GR, OR]
    for i, u in enumerate(range(-40, 30, 14)):                                    # lashed provision cases
        hh = 13 if i % 3 else 17
        c.poly([P(u, -7.5), P(u + 13, -7.5), P(u + 13, -7.5 - hh), P(u, -7.5 - hh)], cols[i % 6], K, 0.5)
        c.line([P(u + 3, -7.5), P(u + 3, -7.5 - hh)], K, 0.4); c.line([P(u + 10, -7.5), P(u + 10, -7.5 - hh)], K, 0.4)
        c.line([P(u, -7.5 - hh * 0.5), P(u + 13, -7.5 - hh * 0.5)], BR, 0.5)
    c.poly([P(-38, -24), P(-12, -28), P(22, -22), P(30, -8), P(-40, -8)][:3] + [P(22, -21), P(-38, -21)], G, K, 0.5)   # sleeping bags on top
    c.line([P(-44, -7), P(-20, -30), P(4, -7), P(26, -24), P(40, -7)], K, 0.5)   # lashings
    c.line([P(-46, 0), P(-52, -22)], K, 1.3 * sc)                                 # handle & sledge-meter wheel
    c.circ(*P(-56, -6), 6 * sc, None, K, 0.7 * sc)
    for i in range(6): a = i * math.pi / 3; c.line([P(-56, -6), P(-56 + 6 * math.cos(a), -6 + 6 * math.sin(a))], K, 0.35)
    c.line([P(-46, -4), P(-56, -6)], K, 0.8 * sc)
    if pennant: c.flag(*P(-30, -24), 26 * sc, R, K, d=1, wave=0.5)
def team(x, y, sc, n=8, pennant=False, seed=0):
    rnd = random.Random(seed)
    hx, hy = x - 47 * sc, y - 6 * sc
    spots = [(x - (72 + 37 * (i // 2) + rnd.uniform(-4, 4) + (9 if i % 2 else 0)) * sc, y + (-9 if i % 2 else 6) * sc + rnd.uniform(-2, 2) * sc) for i in range(n)]
    for dx, dy in sorted(spots, key=lambda p: p[1]):
        if dy < y: c.line([(hx, hy), (dx + 8 * sc, dy - 10 * sc)], K, 0.5)
    sledge(x, y, sc, pennant=pennant)
    man(x + 66 * sc, y + 6 * sc, sc * 1.05)
    for dx, dy in sorted(spots, key=lambda p: p[1]):
        if dy >= y: c.line([(hx, hy), (dx + 8 * sc, dy - 10 * sc)], K, 0.5)
        c.dog(dx, dy, sc * 1.05, -1, rnd.uniform(0, 6), rnd.choice([K, K, GR, BR, WH, mix(K, WH, 0.25)]), K, SH)
team(*trail(0.02), 0.26, 6, seed=4); team(*trail(0.3), 0.42, 8, seed=3); team(*trail(0.58), 0.68, 8, seed=2)
team(312, 508, 1.22, 8, True, seed=1)
# the forerunner on ski, far ahead at the left edge, and a line of marker cairns behind
man(24, 590, 1.7, pole=True)
for i, t in enumerate((0.12, 0.2)):
    x, y = trail(t)[0] + 30, trail(t)[1] - 6
    c.poly([(x - 3, y), (x, y - 7), (x + 3, y)], WH, B, 0.5)
c.save()

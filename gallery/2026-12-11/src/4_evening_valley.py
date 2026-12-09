"""Evening: the valley floor at lamp-lighting time — mown strips, a river, thirty roofs and a church, the peaks still holding the sun."""
import math, random
from common import *
random.seed(411)
OR = mix(Y, R, 0.5); BR = mix(mix(R, Y, 0.4), K, 0.55); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.4); PINK = mix(R, WH, 0.45); NB = mix(B, K, 0.5); BUFF = mix(Y, WH, 0.6)
c = C(vgrad([(0, mix(B, WH, 0.25)), (0.07, mix(PINK, WH, 0.3)), (0.16, Y), (0.25, OR), (1, OR)]))
VX, VY = 205, 176
# far peaks: blue rock, snow, the last light on the west faces
for seed, base, amp, body, lit in ((5, 178, 120, mix(B, WH, 0.25), PINK), (9, 186, 78, B, mix(PINK, B, 0.4))):
    ys = ridge(seed, base, amp, 6, 3)
    c.poly([(x, y) for x, y in enumerate(ys)] + [(400, 260), (0, 260)], body)
    x = 0.0
    while x < 399:
        i = int(x); sl = ys[min(400, i + 2)] - ys[max(0, i - 2)]; L = random.uniform(8, 30)
        if sl < -0.2: c.line([(x, ys[i] + 0.5), (x - L * 0.45, ys[i] + L)], lit if ys[i] > 110 else WH, 0.7)
        else: c.line([(x, ys[i] + 0.5), (x + L * 0.5, ys[i] + L)], mix(B, K, 0.3), 0.55)
        x += random.uniform(0.6, 1.4)
for k in range(7): c.ell(40 + k * 55 + 20 * math.sin(k * 2.1), 26 + 14 * math.sin(k * 1.7), 34, 2.2, -0.05, R if k % 2 else mix(R, K, 0.3))      # lit cloud bars
# valley floor
c.poly([(0, 205), (400, 205), (400, 600), (0, 600)], G)
def firs(n, region, col, hi):
    pts = sorted(((random.uniform(0, 400), random.uniform(180, 600)) for _ in range(n)), key=lambda p: p[1])
    for x, y in pts:
        if not region(x, y): continue
        h = 5 + (y - 170) * 0.085 * random.uniform(0.8, 1.25)
        c.line([(x, y), (x, y - h)], K, 0.7)
        for k in range(5):
            t = k / 5; w = h * 0.3 * (1 - t) + 0.5
            c.poly([(x - w, y - h * t * 0.9), (x, y - h * (t * 0.9 + 0.34)), (x + w, y - h * t * 0.9)], col)
            c.line([(x - w, y - h * t * 0.9), (x - w * 0.2, y - h * (t * 0.9 + 0.26))], (Y if k > 1 else LG) if x > VX else hi, 0.6)
# the fields: strips converging up-valley, each mown or grazed its own way
def P(u, v):                                                    # u: -1..1 across the floor, v: 0 far .. 1 near
    y = 205 + 395 * v ** 1.5; half = 40 + 330 * v ** 1.2
    return (VX + u * half + 14 * math.sin(v * 5), y)
FCOL = [G, LG, G, mix(G, Y, 0.65), mix(G, K, 0.22), G, LG, G]
vs = [0, 0.1, 0.19, 0.29, 0.4, 0.52, 0.66, 0.82, 1.0]
for j in range(len(vs) - 1):
    us = [-1.3] + sorted(random.uniform(-1.2, 1.2) for _ in range(6 + j)) + [1.3]
    for u0, u1 in zip(us, us[1:]):
        if u1 - u0 < 0.08: continue
        col = random.choice(FCOL); v0, v1 = vs[j], vs[j + 1]
        q = [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]
        c.poly(q, col, DG, 0.6)
        kind = random.choice(["along", "across", "dots", "plain"])
        n = int(4 + 22 * (u1 - u0))
        if kind == "along":
            for k in range(1, n): 
                u = u0 + (u1 - u0) * k / n; c.line([P(u, v0), P(u, v1)], DG if col != mix(G, K, 0.22) else LG, 0.5)
        elif kind == "across":
            for k in range(1, 6): 
                v = v0 + (v1 - v0) * k / 6; c.line([P(u0, v), P(u1, v)], DG, 0.5)
        elif kind == "dots":                                    # hay drying on racks
            for k in range(n * 2): 
                x, y = P(random.uniform(u0 + 0.03, u1 - 0.03), random.uniform(v0, v1)); s = 0.6 + 2.2 * v0
                c.poly([(x - s, y), (x, y - s * 1.8), (x + s, y)], Y, BR, 0.4)
# river and road
riv = [P(0.12 * math.sin(v * 9) + 0.25 - 0.5 * v, v) for v in [i / 60 for i in range(61)]]
c.taper(riv, 2.2, 30, K); c.taper(riv, 1.4, 27, B)
for i in range(4, 60, 2): c.line([(riv[i][0] - i * 0.14, riv[i][1]), (riv[i][0] + i * 0.1, riv[i][1] + 1)], WH, 0.6)
road = [P(-0.3 + 0.07 * math.sin(v * 7 + 1) - 0.3 * v, v) for v in [i / 60 for i in range(61)]]
c.taper(road, 1.0, 9, BUFF)
# valley walls: forest below, rock above
def wall(side):
    e = [(VX + side * 30, 196)] + [(VX + side * (30 + 215 * t ** 0.8 + 16 * math.sin(t * 9)), 196 + 300 * t ** 1.3) for t in [i / 20 for i in range(1, 21)]]
    c.poly([(200 + side * 200, 120)] + [(VX + side * 60, 150)] + e + [(200 + side * 200, 520)], DG, K, 0.8)
    return e
eL, eR = wall(-1), wall(1)
def on_wall(x, y):
    for e, side in ((eL, -1), (eR, 1)):
        for (x0, y0), (x1, y1) in zip(e, e[1:]):
            if y0 <= y <= y1:
                xe = x0 + (x1 - x0) * (y - y0) / (y1 - y0 + 1e-6)
                if (x - xe) * side > 2: return True
    return False
firs(2400, on_wall, mix(G, K, 0.62), G)
# the village
def chalet(x, y, s, lit=True, roof=K):
    w, h = 11 * s, 7 * s
    c.poly([(x - w, y), (x + w, y), (x + w, y - h), (x - w, y - h)], BR, K, 0.5)
    c.poly([(x - w, y), (x + w, y), (x + w, y - h * 0.42), (x - w, y - h * 0.42)], WH, K, 0.5)
    c.poly([(x - w * 1.22, y - h * 0.95), (x, y - h * 1.9), (x + w * 1.22, y - h * 0.95)], roof, K, 0.5)
    c.line([(x - w * 1.22, y - h * 0.95), (x, y - h * 1.9)], PINK, 0.7)                  # last light on the west pitch
    c.line([(x - w, y - h * 0.5), (x + w, y - h * 0.5)], K, 0.6 * s + 0.3)             # balcony
    for dx in (-0.6, 0, 0.6):
        on = lit and random.random() < 0.7
        c.poly([(x + dx * w - 1.5 * s, y - h * 0.9), (x + dx * w + 1.5 * s, y - h * 0.9), (x + dx * w + 1.5 * s, y - h * 0.62), (x + dx * w - 1.5 * s, y - h * 0.62)], Y if on else K)
    for dx in (-0.5, 0.5): c.poly([(x + dx * w - 1.4 * s, y - h * 0.33), (x + dx * w + 1.4 * s, y - h * 0.33), (x + dx * w + 1.4 * s, y - h * 0.08), (x + dx * w - 1.4 * s, y - h * 0.08)], Y if lit and random.random() < 0.6 else NB)
    c.poly([(x + w * 0.5, y - h * 1.35), (x + w * 0.72, y - h * 1.35), (x + w * 0.72, y - h * 1.8), (x + w * 0.5, y - h * 1.8)], BR, K, 0.4)
    if random.random() < 0.6:
        for k in range(9): c.circ(x + w * 0.6 + k * 0.9 * s + 1.5 * math.sin(k), y - h * 1.9 - k * 2.6 * s, (0.8 + k * 0.18) * s, WH if k % 2 else mix(B, WH, 0.6))
houses = []
for _ in range(400):
    v = random.uniform(0.2, 0.7); u = random.gauss(-0.1, 0.36)
    x, y = P(u, v)
    if abs(x - riv[int(v * 60)][0]) < 8 + 22 * v or abs(x - road[int(v * 60)][0]) < 4 + 8 * v or on_wall(x, y - 4): continue
    if any(abs(x - hx) < 34 * (0.3 + v) and abs(y - hy) < 20 * (0.3 + v) for hx, hy, _ in houses): continue
    houses.append((x, y, v))
    if len(houses) >= 26: break
chx, chy = P(-0.62, 0.42)
for x, y, v in sorted(houses, key=lambda t: t[1]):
    if abs(x - chx) < 24 and abs(y - chy) < 30: continue
    chalet(x, y, 0.5 + 1.5 * v, True, random.choice([K, K, mix(R, K, 0.45), NB]))
# church: white tower, red spire, a lit clock
s = 1.0
c.poly([(chx - 4, chy), (chx + 26, chy), (chx + 26, chy - 16), (chx - 4, chy - 16)], WH, K, 0.6); c.poly([(chx - 6, chy - 15), (chx + 11, chy - 27), (chx + 28, chy - 15)], mix(R, K, 0.4), K, 0.6)
c.poly([(chx - 14, chy), (chx - 2, chy), (chx - 2, chy - 38), (chx - 14, chy - 38)], WH, K, 0.7)
c.poly([(chx - 16, chy - 37), (chx - 8, chy - 70), (chx, chy - 37)], R, K, 0.6); c.line([(chx - 8, chy - 70), (chx - 8, chy - 77)], K, 0.8); c.line([(chx - 11, chy - 74), (chx - 5, chy - 74)], K, 0.8)
c.circ(chx - 8, chy - 29, 3.6, Y, K, 0.6); c.line([(chx - 8, chy - 29), (chx - 8, chy - 32)], K, 0.5); c.line([(chx - 8, chy - 29), (chx - 6, chy - 28)], K, 0.5)
for dx in (4, 11, 18): c.poly([(chx + dx, chy - 12), (chx + dx + 3, chy - 12), (chx + dx + 3, chy - 4), (chx + dx, chy - 4)], Y, K, 0.4)
# bridge where road and river meet the village, cows going home, fences
bx, by = riv[30]
c.line([road[30], (bx - 24, by), (bx, by - 7), (bx + 24, by), (bx + 60, by + 6)], K, 3.6); c.line([road[30], (bx - 24, by), (bx, by - 7), (bx + 24, by), (bx + 60, by + 6)], BUFF, 2.0)
for k in range(9):
    x, y = road[40 + k]; x += 12 + 3 * math.sin(k)
    c.ell(x, y - 5, 5.5, 3.2, 0, WH if k % 3 else BR, K, 0.5); c.circ(x - 5.5, y - 7, 2.2, K)
    for l in (-3, 3): c.line([(x + l, y - 2.5), (x + l, y + 1)], K, 0.7)
hx_, hy_ = road[39]; c.line([(hx_ + 4, hy_), (hx_ + 4, hy_ - 11)], B, 2.6); c.circ(hx_ + 4, hy_ - 13.5, 2.4, OR, K, 0.4); c.line([(hx_ + 6, hy_ - 9), (hx_ + 10, hy_ - 16)], K, 0.7)   # the herder
for k in range(22):
    x, y = P(-1.0 + 0.012 * k, 0.72 + 0.013 * k)
    c.line([(x, y), (x, y - 9)], BR, 1.2)
    if k: c.line([(px, py - 6), (x, y - 6)], BR, 0.8); c.line([(px, py - 3), (x, y - 3)], BR, 0.8)
    px, py = x, y
# foreground: a near chalet cropped by the frame, flag out for the day
random.seed(5); chalet(338, 610, 5.2, True, K)
flag(c, 338, 542, 58, R, K, -1)
c.save()

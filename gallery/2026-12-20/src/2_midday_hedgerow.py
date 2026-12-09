"""Midday: a hawthorn and dog-rose hedge under a hard blue sky — the winter larder and its customers."""
import math, random
from common import *
rnd = random.Random(77)
BRN = mix(mix(R, Y, 0.45), K, 0.62); DBR = mix(R, K, 0.8); OR = mix(Y, R, 0.55); DG = mix(G, K, 0.5); ICE = mix(B, WH, 0.6)
BUFF = mix(mix(Y, R, 0.3), WH, 0.55); GREY = mix(K, WH, 0.55); PINK = mix(R, WH, 0.35)
c = C(B)
tips = []; forks = []
def branch(x, y, a, L, w, depth):
    """thorn wood: kinked limbs, snow lying on whatever runs flat"""
    pts = [(x, y)]
    n = 4
    for i in range(n):
        a += rnd.uniform(-0.28, 0.28)
        x, y = x + L / n * math.cos(a), y + L / n * math.sin(a); pts.append((x, y))
    c.taper(pts, w + 1.2, w * 0.7 + 1.2, K); c.taper(pts, w, w * 0.7, BRN if w > 2 else DBR)
    if w > 2.5: c.taper([(px - w * 0.22, py - w * 0.22) for px, py in pts], w * 0.3, w * 0.2, mix(BRN, Y, 0.35))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        flat = abs(math.cos(math.atan2(y1 - y0, x1 - x0)))
        if flat > 0.55 and w > 0.9:
            c.line([(x0, y0 - w * 0.5 - 0.6), ((x0 + x1) / 2, (y0 + y1) / 2 - w * 0.5 - 1.6 * flat), (x1, y1 - w * 0.5 - 0.6)], WH, 1.2 + 1.4 * flat)
        if w < 3.2 and rnd.random() < 0.6:                      # thorns
            ta = math.atan2(y1 - y0, x1 - x0) + rnd.choice([-1.4, 1.4])
            c.line([(x1, y1), (x1 + 5 * math.cos(ta), y1 + 5 * math.sin(ta))], K, 0.7)
    if depth == 0 or w < 0.9:
        tips.append((x, y, a)); return
    if w > 3: forks.append((x, y))
    k = 2 if rnd.random() < 0.7 else 3
    for i in range(k):
        branch(x, y, a + rnd.uniform(-0.9, 0.9), L * rnd.uniform(0.62, 0.82), w * rnd.uniform(0.58, 0.72), depth - 1)
# far layer of twigs, flat and dim, then the hedge proper
for i in range(26):
    x = rnd.uniform(-20, 420); pts = [(x, 610)]
    a = -1.57 + rnd.uniform(-0.5, 0.5)
    for k in range(14):
        a += rnd.uniform(-0.3, 0.3); pts.append((pts[-1][0] + 34 * math.cos(a), pts[-1][1] + 34 * math.sin(a)))
    c.taper(pts, 2.4, 0.6, mix(B, K, 0.45))
    for p in pts[3::2]:
        b = rnd.uniform(0, 6.28); c.line([p, (p[0] + 26 * math.cos(b), p[1] + 16 * math.sin(b) - 8)], mix(B, K, 0.45), 0.8)
for x, a, L, w in ((36, -1.3, 150, 15), (150, -1.75, 170, 19), (268, -1.45, 165, 17), (372, -1.85, 150, 14), (212, -1.2, 120, 9), (92, -1.9, 115, 8)):
    branch(x, 560, a, L, w, 6)
# a tiny low sun-dog: cold flecks of ice in the air
for _ in range(120): c.circ(rnd.uniform(0, 400), rnd.uniform(0, 430), rnd.choice([0.35, 0.5, 0.7]), rnd.choice([WH, ICE, ICE]))
# ivy scrambling up the left stem
for i in range(34):
    x, y = 30 + 26 * math.sin(i * 0.5) + i * 1.2, 548 - i * 9; a = rnd.uniform(-0.6, 0.6); r = rnd.uniform(6.5, 9.5)
    P = lambda u, v: (x + (u * math.cos(a) - v * math.sin(a)) * r, y + (u * math.sin(a) + v * math.cos(a)) * r)
    c.poly([P(0, 0.9), P(-0.55, 0.5), P(-1.1, 0.4), P(-0.8, -0.2), P(-0.6, -0.8), P(0, -1.15), P(0.6, -0.8), P(0.8, -0.2), P(1.1, 0.4), P(0.55, 0.5)], DG if i % 3 else G, K, 0.5)
    for u, v in ((0, -1.0), (-0.85, 0.3), (0.85, 0.3), (-0.5, -0.6), (0.5, -0.6)): c.line([P(0, 0.7), P(u, v)], mix(G, Y, 0.6), 0.5)
    if i % 4 == 0: c.poly(blob(x, y - r * 0.6, r * 0.6, r * 0.28, rnd, 0.3, 10), WH)
# haws in bunches at the twig ends, hips on long arching stems
rnd.shuffle(tips)
for x, y, a in tips[:150]:
    n = rnd.randint(3, 7)
    for k in range(n):
        bx, by = x + rnd.uniform(-7, 7), y + rnd.uniform(1, 11)
        c.line([(x, y), (bx, by - 2)], DBR, 0.5)
        c.circ(bx, by, 2.9, R, K, 0.6); c.circ(bx - 0.9, by - 0.9, 0.8, WH); c.circ(bx + 0.5, by + 2.3, 0.6, K)
for x0, y0, sgn in ((120, 560, 1), (300, 560, -1), (200, 570, 1), (20, 420, 1)):
    pts = smooth([(x0, y0), (x0 + sgn * 30, y0 - 170), (x0 + sgn * 90, y0 - 260), (x0 + sgn * 150, y0 - 230)], 10)
    c.taper(pts, 2.6, 1.0, K); c.taper(pts, 1.4, 0.5, mix(G, K, 0.3))
    for i in range(6, len(pts), 3):
        px, py = pts[i]
        c.line([(px, py), (px - sgn * 3.5, py - 1.5), (px - sgn * 3, py + 2)], R, 0.8)                     # prickle
        if i % 6 == 0 and i > 12:
            hx, hy = px + rnd.uniform(-5, 5), py + rnd.uniform(9, 15)
            c.line([(px, py), (hx, hy - 4)], K, 0.6)
            c.ell(hx, hy, 3.3, 5.0, rnd.uniform(-0.3, 0.3), OR, K, 0.6); c.line([(hx - 1.5, hy + 5), (hx, hy + 7.5), (hx + 1.5, hy + 5)], K, 0.6)
            c.line([(hx - 1.2, hy - 2.5), (hx - 1.4, hy + 1)], Y, 0.7)
# last year's nest, full of snow
nx, ny = forks[5] if len(forks) > 5 else (200, 300)
for i in range(110):
    a = rnd.uniform(0, 3.14); r = rnd.uniform(8, 20)
    c.line([(nx - r * math.cos(a) * 1.15, ny + 12 * math.sin(a) + rnd.uniform(-2, 2)), (nx + r * math.cos(a + rnd.uniform(-.5, .5)) * 1.15, ny + 12 * math.sin(a) + rnd.uniform(-2, 2))], rnd.choice([BRN, K, mix(Y, K, 0.3), DBR]), 0.6)
c.poly(blob(nx, ny - 3, 17, 6, rnd, 0.2, 20), WH); c.line([(nx - 12, ny - 1), (nx, ny + 1), (nx + 12, ny - 1)], ICE, 0.7)
# ---- birds
def bird(x, y, s, d, back, breast, cap, wing=None, bill=K, cheek=None, tail=None, tl=13, mask=None, bars=None, up=0.0):
    wing = wing or back; tail = tail or wing; s *= 1.3
    c.ell(x, y + 1.5 * s, 12 * s, 9.6 * s, d * 0.25, B)
    P = lambda u, v: (x + d * u * s, y + v * s)
    c.poly([P(-7, -1), P(-9 - tl, -3 - up * tl), P(-8 - tl, 1.5 - up * tl), P(-6, 4)], tail, K, 0.5)
    for v in (5, 7): c.line([P(1 + v - 6, 8), P(v - 5, 13.5)], K, 0.7); c.line([P(v - 7, 13.5), P(v - 2.5, 13.8)], K, 0.6)
    c.ell(*P(0, 1.5), 10.5 * s, 8.2 * s, d * 0.25, breast, K, 1.0)
    c.poly(smooth([P(8, -5), P(2, -7.5), P(-6, -5), P(-10, 1), P(-4, 0), P(3, -2)], 4), back)
    c.poly(smooth([P(3, -3.5), P(-3, -4.5), P(-11, 2.5), P(-4, 4.5), P(2, 1.5)], 4), wing, K, 0.5)
    if bars:
        for u in (-1.5, -5): c.line([P(u + 2, -3), P(u - 2, 3.2)], bars, 1.2 * s)
    c.circ(*P(8.5, -6), 6.2 * s, cheek or breast, K, 1.0)
    c.poly(smooth([P(3, -8), P(6, -12.2), P(11, -11.8), P(14.2, -8), P(9, -8.6)], 4), cap)
    if mask: c.line([P(4, -6.3), P(14, -6.3)], mask, 1.6 * s)
    c.poly([P(13.8, -7.4), P(19, -5.6), P(13.6, -4.2)], bill, K, 0.4)
    c.circ(*P(10.6, -7), 1.25 * s, K); c.circ(*P(10.9, -7.4), 0.4 * s, WH)
bird(118, 150, 1.5, 1, mix(BRN, Y, 0.3), mix(R, Y, 0.38), mix(BRN, Y, 0.3), wing=BRN, cheek=mix(R, Y, 0.38))            # robin
bird(300, 232, 1.5, -1, GREY, mix(R, Y, 0.12), K, wing=K, bars=WH, cheek=mix(R, Y, 0.12), tail=K, bill=K)             # bullfinch
bird(214, 86, 1.25, 1, mix(G, Y, 0.45), Y, B, wing=B, bars=WH, cheek=WH, mask=K, tl=11)                                   # blue tit
bird(58, 300, 1.3, 1, BUFF, WH, R, wing=K, bars=Y, cheek=WH, tail=K, bill=PINK)                                           # goldfinch
bird(232, 352, 1.9, -1, K, K, K, bill=mix(Y, R, 0.3), tail=K)                                                             # blackbird
c.circ(232 - 10.6 * 2.47, 352 - 7 * 2.47, 3.6, mix(Y, R, 0.3)); c.circ(232 - 10.6 * 2.47, 352 - 7 * 2.47, 2.3, K)
bird(346, 96, 1.15, -1, PINK, WH, WH, wing=K, cheek=WH, mask=K, tail=K, tl=24, bars=WH)                                  # long-tailed tit
bird(346, 416, 1.05, 1, BRN, BUFF, BRN, tl=8, up=0.9, bars=K)                                                             # wren
c.circ(300 - 19 * 1.95 - 3, 232 - 5.6 * 1.95 + 1, 3.2, R, K, 0.6)                                                             # a haw in the bullfinch's bill
# snow bank, grass stems, and the vole stealing a fallen haw
bank = [(x, 548 + 10 * math.sin(x * 0.021 + 1) + 5 * math.sin(x * 0.07)) for x in range(-5, 410, 5)]
c.poly(bank + [(405, 605), (-5, 605)], WH)
c.line(bank, ICE, 1.0)
for i in range(12):
    pts = [(x, y + 9 + i * 4.5 + 3 * math.sin(x * 0.04 + i)) for x, y in bank]
    c.line(pts, ICE if i % 2 else mix(B, WH, 0.8), 0.7)
for _ in range(90):
    x = rnd.uniform(0, 400); h = rnd.uniform(12, 46); b = rnd.uniform(-0.6, 0.6)
    pts = [(x + b * h * t * t, 566 - h * t) for t in [i / 6 for i in range(7)]]
    c.taper(pts, 1.1, 0.4, rnd.choice([mix(Y, K, 0.25), BRN, K, mix(Y, WH, 0.2)]))
    if rnd.random() < 0.3:
        for k in range(5): c.line([pts[-1 - k // 2], (pts[-1][0] + rnd.uniform(-3, 3), pts[-1][1] - rnd.uniform(1, 5))], mix(Y, K, 0.25), 0.5)
for bx, by in ((170, 578), (236, 584), (251, 580), (96, 586)): c.circ(bx + 1, by + 1, 3, ICE); c.circ(bx, by, 2.8, R, K, 0.6); c.circ(bx - 0.9, by - 0.9, 0.7, WH)
c.ell(196, 584, 20, 3, 0, ICE); vole(c, 196, 572, 1.9, -1)
c.save()

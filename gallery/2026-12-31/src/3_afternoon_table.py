"""Afternoon: the table laid for tonight, seen from straight above — six places, a clock for a cake, twelve grapes each."""
import math, random
from common import *
rnd = random.Random(2359)
OR = mix(Y, R, 0.5); DR = mix(R, K, 0.35); ST = mix(B, WH, 0.7); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.5); BR = mix(OR, K, 0.5); CRM = mix(Y, WH, 0.7); PK = mix(R, WH, 0.5); GD = mix(Y, R, 0.2)
c = C(R)
# ---- the cloth: a woven lattice of small darker stars, a white runner with a lace edge down the middle
for i in range(-2, 22):
    for j in range(-2, 32):
        x, y = i * 20 + (j % 2) * 10, j * 20
        c.poly([(x, y - 3), (x + 1, y - 1), (x + 3, y), (x + 1, y + 1), (x, y + 3), (x - 1, y + 1), (x - 3, y), (x - 1, y - 1)], DR)
c.poly([(152, 0), (248, 0), (248, 600), (152, 600)], WH)
for y in range(0, 601, 8):
    for x in (152, 248): c.circ(x, y, 4, WH); c.circ(x, y, 1.3, R)
    c.line([(160, y), (240, y)], CRM, 0.4)
for x in (160, 240): c.line([(x, 0), (x, 600)], PK, 0.6)
# ---- fir garland down the runner, with berries and baubles
spine = [(200 + 16 * math.sin(y * 0.021), y) for y in range(-10, 611, 4)]
c.line(spine, BR, 1.6)
for i, (x, y) in enumerate(spine):
    for s in (-1, 1):
        a = (math.pi / 2 if s > 0 else -math.pi / 2) + rnd.uniform(-0.9, 0.9) + math.pi / 2 * 0
        L = rnd.uniform(14, 26); tw = [(x + L * t * math.cos(a + 1.57 * 0 + (0 if s > 0 else 0)), y + L * t * math.sin(a) * 0.5 + s * 0) for t in (0, 0.5, 1)]
        ex, ey = x + s * L, y + rnd.uniform(-9, 9)
        c.line([(x, y), (ex, ey)], DG, 1.0)
        for k in range(1, 7):
            bx, by = x + (ex - x) * k / 6, y + (ey - y) * k / 6
            for q in (-1, 1): c.line([(bx, by), (bx + s * 3.2, by + q * 4.2)], G if (k + i) % 2 else DG, 0.7)
for _ in range(46):
    x, y = spine[rnd.randrange(len(spine))]; x += rnd.uniform(-22, 22); y += rnd.uniform(-6, 6)
    if rnd.random() < 0.6: c.circ(x, y, 2.6, R, K, 0.5); c.circ(x - 0.8, y - 0.8, 0.8, WH)
    else: c.circ(x, y, 4.2, rnd.choice([Y, B, WH]), K, 0.5); c.circ(x - 1.3, y - 1.3, 1.2, WH); c.circ(x + 2.6, y + 2.6, 1.1, K)
# ---- things on the table
def plate(x, y, r, food):
    c.circ(x + 2.5, y + 3, r, DR); c.circ(x, y, r, WH, K, 0.8); c.circ(x, y, r * 0.93, None, B, 0.7)
    for k in range(28):
        a = k * 2 * math.pi / 28; px, py = polar(x, y, r * 0.82, a)
        c.poly([polar(px, py, 2.6, a), polar(px, py, 1.6, a + 1.57), polar(px, py, 2.6, a + 3.14), polar(px, py, 1.6, a - 1.57)], B if k % 2 else Y, None)
    c.circ(x, y, r * 0.68, None, K, 0.5); c.circ(x, y, r * 0.64, CRM)
    if food == "grapes":                                             # the twelve grapes of midnight
        for k in range(12):
            gx, gy = polar(x, y, r * 0.42 if k < 9 else r * 0.12, k * 0.698 + 0.2); c.circ(gx, gy, 3.8, LG, DG, 0.5); c.circ(gx - 1.2, gy - 1.2, 1.1, WH)
    elif food == "cake":
        c.poly([(x - 12, y + 8), (x + 14, y), (x - 10, y - 12)], WH, K, 0.6); c.poly([(x - 11, y + 4), (x + 8, y), (x - 10, y - 7)], PK); c.line([(x - 11, y - 2), (x + 11, y)], BR, 1.0)
        for _ in range(14): c.circ(x + rnd.uniform(-16, 16), y + rnd.uniform(-16, 16), 0.7, BR)
    elif food == "fish":
        c.ell(x, y, 17, 6.5, 0.5, ST, K, 0.6); c.poly([polar(x, y, 15, 0.5 + 3.14), polar(x, y, 23, 0.9 + 3.14), polar(x, y, 23, 0.1 + 3.14)], ST, K, 0.5)
        c.circ(*polar(x, y, 12, 0.5), 1.1, K); [c.line([polar(x, y, k, 0.5), polar(*polar(x, y, k, 0.5), 5, 2.1)], B, 0.4) for k in (-8, -3, 2, 7)]
        for k in range(3): c.ell(x - 10 + k * 5, y - 12 + k * 2, 4.5, 4.5, 0, Y, OR, 0.6)
    else:
        for _ in range(26): c.circ(x + rnd.gauss(0, 7), y + rnd.gauss(0, 7), 1.9, rnd.choice([G, LG, OR, G]), K, 0.3)
def setting(x, y, sgn, food):
    P = lambda u, v: (x + sgn * u, y + sgn * v)
    c.poly([P(-34, -64), P(20, -64), P(20, -34), P(-34, -34)], G, DG, 0.6); c.line([P(-34, -49), P(20, -49)], DG, 0.6); c.line([P(14, -64), P(14, -34)], LG, 0.8)     # napkin
    def handle(v, L=30): c.poly([P(-32, v - 1.8), P(-32 + L, v - 1.2), P(-32 + L, v + 1.2), P(-32, v + 1.8)], ST, K, 0.5)
    handle(-46); c.poly([P(-2, -49.5), P(4, -50.5), P(4, -41.5), P(-2, -42.5)], ST, K, 0.5)                 # fork
    for q in (-4, -1.4, 1.4, 4): c.line([P(4, -46 + q), P(22, -46 + q)], K, 1.5); c.line([P(4, -46 + q), P(21.5, -46 + q)], ST, 0.8)
    handle(44); c.poly([P(-2, 42.5), P(26, 41.5), P(30, 44.5), P(26, 46.5), P(-2, 46)], WH, K, 0.5)        # knife
    handle(56, 34); c.ell(*P(12, 56), 9, 5, 0, ST, K, 0.5); c.ell(*P(12.5, 55.5), 5.5, 2.8, 0, WH)          # spoon
    plate(x, y, 35, food)
    for (u, v, r, col) in ((48, 34, 10.5, Y), (58, 10, 8, mix(R, K, 0.25))):                                # glasses: fizz and red
        gx, gy = P(u, v); c.circ(gx + 2, gy + 2.5, r, DR); c.circ(gx, gy, r, WH, K, 0.7); c.circ(gx, gy, r - 2.2, col, K, 0.4)
        c.circ(gx, gy, r * 0.42, None, WH, 0.4)
        if col == Y:
            for _ in range(9): a, rr = rnd.uniform(0, 6.28), rnd.uniform(0, r - 4); c.circ(gx + rr * math.cos(a), gy + rr * math.sin(a), 0.8, WH)
        c.line([polar(gx, gy, r - 1.2, 3.6 + k * 0.1) for k in range(8)], WH, 0.9)
    tx, ty = P(-12, -78)                                             # place card
    c.poly([(tx - 13, ty - 6), (tx + 13, ty - 6), (tx + 13, ty + 6), (tx - 13, ty + 6)], WH, K, 0.5); c.line([(tx - 8, ty - 1), (tx + 8, ty - 1)], B, 0.7); c.line([(tx - 5, ty + 2.5), (tx + 6, ty + 2.5)], B, 0.5)
for i, (yy, fl, fr) in enumerate(((104, "grapes", "fish"), (300, "cake", "grapes"), (496, "peas", "cake"))):
    setting(62, yy, 1, fl); setting(338, yy, -1, fr)
# cake stand: a clock at five to midnight, one slice already gone
KX, KY = 200, 300
c.circ(KX + 3, KY + 4, 60, mix(K, WH, 0.3)); c.circ(KX, KY, 60, ST, K, 0.8); c.circ(KX, KY, 54, WH, K, 0.5)
for k in range(40): c.circ(*polar(KX, KY, 57, k * 0.157), 1.1, B)
c.circ(KX, KY, 47, WH, K, 0.9); c.circ(KX, KY, 44, None, PK, 1.4)
for k in range(60):
    a = k * math.pi / 30 - math.pi / 2
    if k % 5 == 0: c.poly([polar(KX, KY, 41, a - 0.035), polar(KX, KY, 41, a + 0.035), polar(KX, KY, 33, a + 0.03), polar(KX, KY, 33, a - 0.03)], K if k % 15 else R)
    else: c.circ(*polar(KX, KY, 40, a), 0.7, B)
for k in range(12): c.circ(*polar(KX, KY, 47, k * math.pi / 6 + 0.26), 3.2, R, K, 0.4); c.circ(*polar(KX, KY, 47, k * math.pi / 6 + 0.26), 1, WH)
c.poly([(KX, KY), polar(KX, KY, 49, 0.62), polar(KX, KY, 49, 1.12)], ST, K, 0.7)                             # missing slice shows the stand
for rr, col in ((46, BR), (30, PK), (16, BR)): c.line([polar(KX, KY, rr, 0.62), polar(KX, KY, rr - 8, 0.62)], col, 2.0)
c.taper([(KX, KY), polar(KX, KY, 24, -math.pi / 2 - 0.02)], 3.2, 1.6, K); c.taper([(KX, KY), polar(KX, KY, 36, -math.pi / 2 - 0.52)], 2.2, 1.0, K); c.circ(KX, KY, 3.2, R, K, 0.5)
# ice bucket with a bottle, platter of cheese and crackers, four candles
BX, BY = 200, 112
c.circ(BX + 3, BY + 4, 36, mix(K, WH, 0.3)); c.circ(BX, BY, 36, ST, K, 0.9); c.circ(BX, BY, 31, mix(B, WH, 0.4), K, 0.5)
for _ in range(34):
    a, rr = rnd.uniform(0, 6.28), 27 * math.sqrt(rnd.random()); c.ell(BX + rr * math.cos(a), BY + rr * math.sin(a), 4.6, 4.6, rnd.uniform(0, 1.5), WH, B, 0.4, 4)
c.poly([(BX - 5, BY + 12), (BX + 9, BY + 4), (BX + 30, BY - 30), (BX + 22, BY - 36), (BX - 2, BY - 6), (BX - 12, BY + 4)], DG, K, 0.7); c.line([(BX + 2, BY + 2), (BX + 22, BY - 28)], G, 2.0)
c.poly([(BX + 20, BY - 22), (BX + 30, BY - 30), (BX + 22, BY - 36), (BX + 13, BY - 27)], GD, K, 0.5); c.circ(BX + 27, BY - 34, 4.2, GD, K, 0.5)
for s in (-1, 1): c.circ(BX + s * 38, BY, 4, None, K, 1.6)
PX, PY = 200, 492
c.ell(PX + 3, PY + 4, 44, 60, 0, mix(K, WH, 0.3)); c.ell(PX, PY, 44, 60, 0, BR, K, 0.9, 48); c.ell(PX, PY, 39, 55, 0, None, mix(BR, K, 0.4), 0.5, 48)
for k in range(9): a = -1.2 + k * 0.3; x, y = PX - 14 + 5 * math.sin(k), PY - 40 + k * 10; c.circ(x, y, 7.5, mix(Y, BR, 0.25), BR, 0.5); [c.circ(x + dx, y + dy, 0.6, BR) for dx, dy in ((-3, -2), (2, -3), (3, 2), (-2, 3), (0, 0))]
c.poly([(PX + 2, PY - 40), (PX + 30, PY - 24), (PX + 8, PY - 8)], Y, K, 0.6); [c.circ(PX + dx, PY + dy, r, GD, OR, 0.4) for dx, dy, r in ((12, -28, 2.5), (20, -23, 1.6), (10, -17, 1.8))]
c.poly([(PX + 6, PY), (PX + 32, PY + 6), (PX + 24, PY + 28), (PX + 4, PY + 20)], WH, K, 0.6); c.poly([(PX + 6, PY), (PX + 32, PY + 6), (PX + 30, PY + 11), (PX + 5, PY + 5)], B)
for k in range(14): gx, gy = PX + 8 + (k % 4) * 6.5 + (k // 4) * 2, PY + 34 + (k // 4) * 6; c.circ(gx, gy, 3.6, mix(R, B, 0.5), K, 0.4); c.circ(gx - 1, gy - 1, 0.9, WH)
for x, y in ((176, 206), (224, 206), (176, 394), (224, 394)):
    for k in range(12): c.line([polar(x, y, 8.5, k * 0.5236), polar(x, y, 15 if k % 2 else 12, k * 0.5236)], Y, 0.9)
    c.circ(x, y, 8, GD, K, 0.7); c.circ(x, y, 5.2, WH, K, 0.4); c.ell(x + 0.8, y - 0.8, 2.6, 1.7, 0.7, Y, OR, 0.6); c.circ(x, y, 0.7, K)
# ---- party gear: hats, crackers, streamers, a watch, the day's hourglass
def hat(x, y, r, a, b):
    c.circ(x + 2, y + 3, r, DR); c.circ(x, y, r, a, K, 0.7)
    for k in range(6): c.poly([(x, y)] + [polar(x, y, r - 0.6, k * 1.047 + t * 0.17 + 0.5 * (1 - 0)) for t in range(4)], b)
    for rr in (r * 0.66, r * 0.33): c.circ(x, y, rr, None, K, 0.4)
    c.circ(x, y, 3.4, WH, K, 0.5); [c.line([(x, y), polar(x, y, 4.6, k * 0.785)], WH, 0.5) for k in range(8)]
hat(116, 200, 17, Y, B); hat(292, 398, 16, G, WH); hat(122, 566, 15, B, Y); hat(300, 26, 14, WH, R)
def cracker(x, y, ang, col, band):
    ca, sa = math.cos(ang), math.sin(ang); P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    c.poly([P(-13, -5), P(13, -5), P(13, 5), P(-13, 5)], col, K, 0.6)
    for s in (-1, 1): c.poly([P(s * 13, -5), P(s * 17, -1.5), P(s * 26, -6.5), P(s * 26, 6.5), P(s * 17, 1.5), P(s * 13, 5)], col, K, 0.6); c.line([P(s * 17, -1.5), P(s * 17, 1.5)], K, 1.0)
    for u in (-8, 0, 8): c.line([P(u, -5), P(u, 5)], band, 1.6)
cracker(110, 398, 0.5, Y, R); cracker(288, 200, -0.4, B, Y); cracker(306, 584, 0.2, WH, G); cracker(98, 14, -0.2, G, Y)
for x0, y0, a0, col in ((20, 170, 0.2, B), (392, 250, 2.8, Y), (0, 420, -0.3, WH), (400, 440, 3.4, G), (130, 0, 1.3, Y), (270, 600, -1.9, B)):
    pts = []; x, y, a = x0, y0, a0
    for i in range(150): a += 0.07 * math.sin(i * 0.19 + x0) + 0.16 * math.sin(i * 0.55); x += 1.9 * math.cos(a); y += 1.9 * math.sin(a); pts.append((x, y))
    c.line([(px + 1, py + 1.5) for px, py in pts], DR, 2.2); c.line(pts, K, 3.0); c.line(pts, col, 2.0)
wx, wy = 296, 302                                                    # somebody's watch, put down open beside the plate
c.line([polar(wx, wy - 14, 3 + i * 0.5, i * 0.5) for i in range(40)] + [(wx + 30, wy - 50)], GD, 1.0); c.circ(wx, wy - 15, 3.5, GD, K, 0.5)
c.circ(wx, wy, 12, GD, K, 0.7); c.circ(wx, wy, 9.5, WH, K, 0.4); [c.line([polar(wx, wy, 7.5, k * 0.5236), polar(wx, wy, 9, k * 0.5236)], K, 0.5) for k in range(12)]
c.line([(wx, wy), (wx - 0.5, wy - 5)], K, 0.9); c.line([(wx, wy), polar(wx, wy, 7.5, -math.pi / 2 - 0.5)], K, 0.6)
c.hourglass(110, 300, 30, BR, WH, Y, 1.35)
for _ in range(330):                                                 # confetti
    x, y = rnd.uniform(0, 400), rnd.uniform(0, 600); col = rnd.choice([Y, WH, B, G, Y, WH, PK])
    if rnd.random() < 0.5: c.circ(x, y, rnd.uniform(1.0, 1.9), col)
    else: c.ell(x, y, 2.4, 1.0, rnd.uniform(0, 3.14), col, None, 0.3, 4)
c.save()

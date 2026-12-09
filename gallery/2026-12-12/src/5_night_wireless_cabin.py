"""Night: mid-ocean, a few years on — every porthole dark but a few, and the wireless cabin lit on the boat deck."""
import math, random
from common import *
random.seed(73)
ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.4); DEEP = mix(B, K, 0.72); BUFF = mix(Y, WH, 0.35); OR = mix(Y, R, 0.5); BR = mix(R, K, 0.6); BRASS = mix(Y, R, 0.2)
c = C(vgrad([(0, K), (0.6, K), (0.9, mix(B, K, 0.8)), (1, K)]))
# ---- stars, and the signal going out from the aerial in rings
for _ in range(520):
    x, y = random.uniform(0, 400), random.uniform(0, 400)
    c.circ(x, y, random.choice([0.3, 0.4, 0.4, 0.6, 0.9]), random.choice([WH, WH, ICE, B]))
for x, y in ((36, 150), (120, 60), (350, 180), (300, 46), (376, 96), (150, 210), (20, 250)):
    c.line([(x - 4, y), (x + 4, y)], WH, 0.4); c.line([(x, y - 4), (x, y + 4)], WH, 0.4); c.circ(x, y, 1.2, WH)
AX, AY = 236, 27
for i, r in enumerate(range(26, 420, 17)):
    a0 = 0.05 + 0.02 * i; col = (ICE, B, B, DIM)[min(3, i // 4)]
    c.dash([(AX + r * math.cos(a), AY + r * math.sin(a) * 0.9) for a in [a0 + (math.pi - 2 * a0) * j / 90 for j in range(91)]], col, 1.1 if i < 6 else 0.8, 5 + i * 0.5, 3.5)
    c.dash([(AX + r * math.cos(a), AY - r * math.sin(a) * 0.9) for a in [0.1 + (math.pi - 0.2) * j / 60 for j in range(61)]], col, 0.8, 5, 4)
# ---- funnel smoke, blown aft across the stars
for i in range(300):
    t = i / 299; x = 286 - 330 * t + random.gauss(0, 5 + 22 * t); y = 104 - 62 * t ** 0.6 + random.gauss(0, 4 + 16 * t)
    c.circ(x, y, 3 + 13 * t * random.uniform(0.5, 1.2), random.choice([K, K, DEEP, DEEP, mix(B, K, 0.55)]))
for i in range(60):
    t = i / 59; x = 284 - 300 * t + random.gauss(0, 14 * t); y = 122 - 50 * t ** 0.6 + 12 * t + random.gauss(0, 6 * t)
    c.arc(x, y, 4 + 9 * t, 0.3, 2.4, DIM, 0.6)
# ---- the funnel
def FP(u, v): return (296 + u - (380 - v) * 0.06, v)                           # raked aft
c.poly([FP(-41, 380), FP(-38, 104), FP(38, 104), FP(41, 380)], ICE)             # rim light
c.poly([FP(-40, 380), FP(-37, 105), FP(37, 105), FP(40, 380)], mix(Y, R, 0.22))
c.poly([FP(8, 380), FP(8, 105), FP(37, 105), FP(40, 380)], mix(OR, K, 0.45)); c.poly([FP(-30, 380), FP(-28, 105), FP(-19, 105), FP(-20, 380)], Y)
c.poly([FP(-38, 168), FP(-37, 105), FP(37, 105), FP(38, 168)], K); c.poly([FP(-28.5, 166), FP(-28, 107), FP(-21, 107), FP(-21, 166)], DEEP)
c.ell(*FP(0, 105), 37, 5, 0, K, ICE, 0.6)
for v in (176, 240, 310): c.line([FP(-39, v), FP(39, v)], K, 1.0); [c.circ(*FP(u, v + 3.5), 0.6, K) for u in range(-36, 38, 6)]
c.line([FP(-46, 380), FP(-45, 150)], K, 3.4); c.line([FP(-46, 380), FP(-45, 150)], BRASS, 1.8); c.poly([FP(-49, 150), FP(-41, 150), FP(-39, 141), FP(-51, 141)], BRASS, K, 0.5)   # whistle pipe
for u, tx in ((-36, 120), (36, 396), (-30, 196)): c.line([FP(u, 176), (tx, 380)], DIM, 0.6)                # funnel stays
# ---- foremast, shrouds, masthead light
MX = 62
c.line([(MX, 384), (MX, 20)], ICE, 4.6); c.line([(MX + 0.6, 384), (MX + 0.6, 20)], K, 3.0); c.line([(MX - 1.3, 384), (MX - 1.3, 24)], BUFF, 1.0)
for sx in (14, 30, 96, 112):
    c.line([(MX, 96), (sx, 384)], ICE, 0.6)
for i in range(22):
    t = (i + 1) / 23; y = 96 + 288 * t
    c.line([(MX + (14 - MX) * t, y), (MX + (30 - MX) * t, y)], ICE, 0.45); c.line([(MX + (96 - MX) * t, y), (MX + (112 - MX) * t, y)], ICE, 0.45)
c.line([(MX - 22, 96), (MX + 22, 96)], ICE, 1.6); c.poly([(MX - 9, 150), (MX + 9, 150), (MX + 7, 166), (MX - 7, 166)], DEEP, ICE, 0.7)      # yard, crow's nest
c.circ(MX, 143, 3.4, K); c.circ(MX, 143, 2.4, mix(R, WH, 0.5))                                                                     # the lookout
c.glow(MX, 74, 22, WH, 0.8); c.circ(MX, 74, 2.6, WH)
# ---- the aerial: twin wires on spreaders, insulators, the lead-in down to the cabin
for dy in (-3.5, 3.5):
    c.line([(MX + 22, 27 + dy), (190, 31 + dy), (420, 21 + dy)], WH, 0.6)
c.line([(MX, 22), (MX + 22, 27)], ICE, 0.6)
for x in (MX + 22, 400): c.line([(x, 20), (x, 34)], BUFF, 1.4)
for x in (MX + 8, MX + 14): c.circ(x, 24.5 + (x - MX) * 0.1, 1.8, WH)
lead = [(206 + 8 * math.sin(t * 3.1), 31 + 266 * t) for t in [i / 30 for i in range(31)]]
c.line(lead, WH, 0.7)
for dy in (-3.5, 3.5): c.line([(196, 31 + dy), (206, 44)], WH, 0.5)
c.sss(318, 26.5, 26, 4.6, K); c.sss(318, 26.5, 26, 3.6, Y)                                                                        # the motif, bright on the wire
for i in (-1, 0, 1): c.glow(318 + i * 26, 26.5, 13, Y, 0.55); c.circ(318 + i * 26, 26.5, 2.6, mix(Y, WH, 0.5))
# ---- boat deck: lifeboats in their davits
def boat(x, y, L):
    for dx in (-L * 0.36, L * 0.36):
        c.line([(x + dx, y + 20), (x + dx, y - 14), (x + dx - 6, y - 22), (x + dx - 12, y - 20)], ICE, 2.0); c.line([(x + dx - 11, y - 20), (x + dx - 11, y - 4)], BUFF, 0.5)
    hull = [(x - L / 2, y - 4)] + [(x - L / 2 + L * t, y - 4 + 13 * math.sin(math.pi * t) ** 0.55) for t in [i / 16 for i in range(1, 16)]] + [(x + L / 2, y - 4)]
    c.poly(hull, WH, K, 0.6); c.poly([(x - L / 2, y - 4), (x - L * 0.1, y - 9), (x + L / 2, y - 4)], BUFF, K, 0.5)
    for k in (0.3, 0.6): c.line([(x - L / 2 + 4, y - 4 + 10 * k), (x + L / 2 - 4, y - 4 + 10 * k)], ICE, 0.5)
    for i in range(7): c.line([(x - L * 0.4 + i * L * 0.13, y - 6.5), (x - L * 0.4 + i * L * 0.13 + 2, y - 4)], K, 0.4)
    c.line([(x - L * 0.3, y + 11), (x - L * 0.3, y + 20)], ICE, 1.6); c.line([(x + L * 0.3, y + 11), (x + L * 0.3, y + 20)], ICE, 1.6)
boat(26, 360, 76); boat(366, 360, 82)
# ---- the wireless cabin
CX0, CX1, CY0, CY1 = 104, 256, 298, 380
c.glow(180, 336, 120, Y, 0.38)
c.poly([(CX0 - 4, CY0), (CX0 + 6, CY0 - 8), (CX1 - 6, CY0 - 8), (CX1 + 4, CY0)], DEEP, ICE, 0.7)                                     # roof
c.rect(CX0, CY0, CX1, CY1, WH, K, 0.7)
for x in range(CX0 + 8, CX1, 8): c.line([(x, CY0 + 1), (x, CY1)], ICE, 0.5)
c.rect(CX0, CY1 - 14, CX1, CY1, ICE); c.line([(CX0, CY1 - 14), (CX1, CY1 - 14)], B, 0.6)
c.rect(204, CY0 - 22, 209, CY0 - 8, WH, K, 0.5); c.ell(206.5, CY0 - 22, 5, 2, 0, WH, K, 0.5)                                         # lead-in insulator
WX0, WX1, WY0, WY1 = 118, 206, 310, 360
c.rect(WX0 - 3, WY0 - 3, WX1 + 3, WY1 + 3, BR, K, 0.7); c.rect(WX0, WY0, WX1, WY1, Y)
c.rect(WX0, WY0, WX1, WY0 + 14, mix(Y, WH, 0.5))
# inside: shelf of jars, switchboard, clock, operator at the key
c.rect(WX0, WY0 + 12, WX0 + 34, WY0 + 14, BR)
for i in range(4): c.rect(WX0 + 3 + i * 8, WY0 + 2, WX0 + 8 + i * 8, WY0 + 12, ICE, K, 0.4); c.circ(WX0 + 5.5 + i * 8, WY0 + 1.5, 1.2, K)
c.rect(WX1 - 26, WY0 + 4, WX1 - 4, WY0 + 26, BR, K, 0.5); c.circ(WX1 - 20, WY0 + 10, 2.2, WH, K, 0.4); c.circ(WX1 - 10, WY0 + 10, 2.2, WH, K, 0.4)
for i in range(4): c.line([(WX1 - 23 + i * 5.5, WY0 + 17), (WX1 - 23 + i * 5.5, WY0 + 23)], BRASS, 1.2)
c.circ(160, WY0 + 9, 5.5, WH, K, 0.6); c.line([(160, WY0 + 9), (160, WY0 + 5.5)], K, 0.6); c.line([(160, WY0 + 9), (162.6, WY0 + 10.5)], K, 0.6)
c.rect(WX0, WY1 - 9, WX1, WY1, BR)                                                                                           # the desk
ox, oy = 148, WY1 - 9
c.poly([(ox - 15, oy), (ox - 13, oy - 15), (ox - 5, oy - 21), (ox + 7, oy - 21), (ox + 14, oy - 14), (ox + 17, oy)], K)                # shoulders
c.circ(ox + 2, oy - 27, 7.4, K); c.circ(ox + 6, oy - 26, 5.6, mix(R, WH, 0.55)); c.poly([(ox - 5, oy - 29), (ox + 2, oy - 35.5), (ox + 9, oy - 31), (ox + 3, oy - 30)], K)
c.arc(ox + 2, oy - 27, 8.6, math.pi * 1.05, math.pi * 1.9, K, 1.6); c.ell(ox + 0.5, oy - 26, 3, 4.2, 0, K); c.circ(ox + 0.5, oy - 26, 1.4, BRASS)     # headphones
c.taper([(ox + 12, oy - 13), (ox + 24, oy - 5), (ox + 33, oy - 3.5)], 4.6, 3, K); c.circ(ox + 34, oy - 3.6, 2, mix(R, WH, 0.55))                       # arm to the key
c.rect(ox + 28, oy - 2, ox + 46, oy, K); c.line([(ox + 30, oy - 3.6), (ox + 44, oy - 2.4)], BRASS, 1.2); c.circ(ox + 30, oy - 4.6, 1.6, K)
c.rect(WX0 + 6, oy - 5, WX0 + 20, oy, WH, K, 0.4)                                                                             # message pad
c.line([(WX0 + 44, WY0), (WX0 + 44, WY1)], BR, 1.6); c.line([(WX0, WY0 + 28), (WX1, WY0 + 28)], BR, 1.0)                              # glazing bars
c.rect(216, 312, 246, 380, BR, K, 0.7); c.rect(220, 317, 242, 340, mix(Y, WH, 0.3), K, 0.5); c.circ(220.5, 350, 1.5, BRASS); c.rect(221, 344, 241, 376, None, K, 0.4)   # door
c.rect(222, 302, 252, 310, K); c.text(180, 303.6, "W I R E L E S S", 7.2, K, "DejaVuSans-Bold.ttf")
c.rect(246, 322, 252, 334, BRASS, K, 0.5); c.glow(249, 328, 9, Y, 0.8)                                                           # deck lamp
# ---- rails, deckhouse below with its windows, promenade
def rail(y, h, x0=0, x1=400, col=WH):
    for k in (0, 0.5, 1): c.line([(x0, y - h * k), (x1, y - h * k)], col, 0.7 if k == 1 else 0.45)
    for x in range(x0 + 4, x1, 12): c.line([(x, y), (x, y - h)], col, 0.6)
rail(380, 16, 0, 100); rail(380, 16, 260, 400)
c.rect(0, 380, 400, 386, WH, K, 0.5)
c.rect(0, 386, 400, 432, ICE)
for x in range(0, 400, 9): c.line([(x, 387), (x, 432)], mix(B, WH, 0.35), 0.45)
random.seed(5)
for i in range(11):
    x = 10 + i * 36; lit = i in (1, 2, 5, 8)
    c.rect(x, 394, x + 20, 420, Y if lit else DEEP, K, 0.7); c.line([(x + 10, 394), (x + 10, 420)], K, 0.6)
    if lit: c.glow(x + 10, 407, 24, Y, 0.4); c.rect(x, 394, x + 20, 420, Y, K, 0.7); c.line([(x + 10, 394), (x + 10, 420)], BR, 0.6); c.rect(x + 1, 412, x + 19, 420, mix(Y, R, 0.3))
c.rect(0, 432, 400, 438, WH, K, 0.5); rail(432, 15, 0, 400, WH)
for x, h in ((300, 26), (312, 24)):                                                                                             # two passengers taking the air
    c.poly([(x - 4.5, 432), (x - 5, 432 - h * 0.62), (x + 5, 432 - h * 0.62), (x + 4.5, 432)], K); c.circ(x, 432 - h * 0.78, 3.4, K); c.rect(x - 4.5, 432 - h * 0.98, x + 4.5, 432 - h * 0.88, K)
c.circ(314.5, 413, 1.1, R)                                                                                                     # a cigar end
# ---- hull: plates, rivets, portholes, boot-topping
c.rect(0, 438, 400, 548, K); c.line([(0, 441), (400, 441)], Y, 1.4)
for y in (458, 480, 502, 524): c.line([(0, y), (400, y)], DEEP, 0.6)
for row, y in enumerate((458, 480, 502, 524)):
    for x in range(-20 + row * 23, 420, 46):
        c.line([(x, y - 22), (x, y)], DEEP, 0.6)
        for k in range(1, 7): c.circ(x + 2.2, y - 22 + k * 3.2, 0.45, DIM)
    for x in range(2, 400, 5): c.circ(x, y - 1.8, 0.4, DIM)
for row, y in enumerate((469, 513)):
    for i in range(17):
        x = 14 + i * 24 + row * 12; lit = random.random() < (0.42 if row == 0 else 0.25)
        if lit: c.glow(x, y, 12, Y, 0.5)
        c.circ(x, y, 4.4, BRASS, K, 0.5); c.circ(x, y, 3.1, Y if lit else DEEP)
        if lit:                                                                                                                 # reflections, broken by the swell
            for k in range(7): yy = 552 + k * 7 + random.uniform(-1.5, 1.5); w = 5.5 - k * 0.55; c.line([(x - w + random.uniform(-3, 3), yy), (x + w + random.uniform(-3, 3), yy)], Y if k < 4 else OR, 1.1)
c.rect(0, 536, 400, 548, R); c.line([(0, 536), (400, 536)], WH, 0.7)
# ---- the sea
c.rect(0, 546, 400, 600, K)
for _ in range(260):
    y = random.uniform(547, 600); x = random.uniform(-10, 410); L = random.uniform(6, 26)
    c.line([(x, y), (x + L * 0.5, y - 1.4), (x + L, y)], random.choice([B, B, DIM, ICE]), random.choice([0.5, 0.8]))
for i in range(70):                                                                                                             # foam along the waterline
    x = random.uniform(0, 400); c.arc(x, 548 + random.uniform(-1, 2.5), random.uniform(2, 6), math.pi, 2 * math.pi, WH, 0.7, ry=random.uniform(1, 2.4), n=8)
for x0 in range(14, 400, 24):
    if random.random() < 0.5:
        for k in range(7): yy = 554 + k * 6.5 + random.uniform(-1.5, 1.5); w = 6 - k * 0.6; c.line([(x0 - w + random.uniform(-3, 3), yy), (x0 + w + random.uniform(-3, 3), yy)], Y if k < 4 else OR, 1.1)
for k in range(12): yy = 553 + k * 4; w = 16 - k * 0.8; c.line([(170 - w + random.uniform(-5, 5), yy), (170 + w + random.uniform(-5, 5), yy)], mix(Y, WH, 0.4), 0.9)   # the cabin's light on the water
c.save()

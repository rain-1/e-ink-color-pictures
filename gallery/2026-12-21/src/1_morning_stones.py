"""Morning: the solstice sun coming up between standing stones, every shadow as long as it will ever be."""
import math, random
from common import *
rnd = random.Random(1221)
ICE = mix(B, WH, 0.6); OR = mix(Y, R, 0.5); DIM = mix(B, K, 0.45); PALE = mix(Y, WH, 0.55); FR = mix(B, WH, 0.82)
HZ = 300; SX, SY = 196, 296
c = C(Y)
# sky: a fan of light, low bars of cloud lit from beneath, far hills
for i in range(48):
    a0 = math.pi + math.pi * i / 48; a1 = a0 + math.pi / 48
    if i % 2: c.poly([(SX, SY), (SX + 700 * math.cos(a0), SY + 700 * math.sin(a0)), (SX + 700 * math.cos(a1), SY + 700 * math.sin(a1))], mix(Y, WH, 0.3))
for r, col in ((92, mix(Y, WH, 0.35)), (70, PALE), (50, mix(Y, WH, 0.8)), (33, WH)): c.circ(SX, SY, r, col)
for i in range(1, 9): c.line([(SX + (95 + i * 34) * math.cos(a), SY + (95 + i * 34) * math.sin(a)) for a in [math.pi + math.pi * k / 60 for k in range(61)]], OR if i % 2 else PALE, 0.6)
for y0, x0, L, col in ((40, 30, 230, R), (64, 190, 260, OR), (92, -30, 200, R), (128, 250, 190, mix(R, B, 0.4)), (164, 20, 150, OR), (204, 280, 150, R), (236, -20, 130, mix(R, B, 0.4)), (20, 280, 160, mix(R, B, 0.4))):
    for k in range(7):
        xx = x0 + k * 9 + rnd.uniform(-8, 8); LL = L * rnd.uniform(0.5, 1); yy = y0 + k * 3.2
        c.poly([(xx, yy), (xx + LL * 0.5, yy - 2.2), (xx + LL, yy), (xx + LL * 0.5, yy + 1.6)], col)
        c.line([(xx + LL * 0.15, yy + 1.4), (xx + LL * 0.85, yy + 1.4)], WH, 0.6)
for k in range(26):                                         # rooks leaving the roost
    x, y = 250 + k * 5.6 + rnd.uniform(-8, 8), 150 - k * 3.4 + rnd.uniform(-14, 14) + 0.05 * k * k; s = rnd.uniform(2.4, 4.6)
    c.line([(x - s, y - s * 0.5), (x, y), (x + s, y - s * 0.6)], K, 1.0)
hill = [(x, HZ - 10 - 9 * math.sin(x * 0.011 + 0.5) - 4 * math.sin(x * 0.04)) for x in range(-5, 410, 5)]
c.poly(hill + [(405, HZ + 4), (-5, HZ + 4)], mix(B, WH, 0.25))
hill2 = [(x, HZ - 2 - 5 * math.sin(x * 0.017 + 2)) for x in range(-5, 410, 5)]
c.poly(hill2 + [(405, HZ + 6), (-5, HZ + 6)], B)
c.circ(SX, SY, 21, WH)
# frosted ground: white, combed with grass rows that open toward us, glitter along the sun's road
c.poly([(-5, HZ + 2), (405, HZ + 2), (405, 605), (-5, 605)], WH)
for i in range(40):
    t = i / 39; y = HZ + 5 + 295 * t ** 1.6
    for x in range(-10, 410, max(3, int(3 + 7 * t))):
        xx = x + rnd.uniform(-2, 2); h = 2 + 12 * t * rnd.uniform(0.5, 1.2); lean = (xx - SX) * 0.012
        c.line([(xx, y), (xx + lean * h, y - h)], rnd.choice([ICE, ICE, B, mix(G, WH, 0.4)]), 0.5 + 0.6 * t)
for i in range(150):
    t = rnd.random(); y = HZ + 6 + 290 * t; x = SX + rnd.gauss(0, 10 + 34 * t); c.line([(x - 3 - 5 * t, y), (x + 3 + 5 * t, y)], Y if i % 3 else OR, 0.8 + t)
# ---- stones: (base x, base y, width, height, seed)
STONES = [(152, 306, 9, 25, 1), (174, 304, 7, 20, 2), (226, 304, 8, 28, 3), (252, 306, 10, 22, 4), (116, 311, 12, 36, 5), (292, 312, 13, 42, 6),
          (72, 322, 18, 54, 7), (336, 324, 18, 50, 8), (34, 350, 30, 112, 9), (374, 356, 32, 100, 10), (204, 378, 46, 22, 13), (112, 428, 40, 24, 14), (286, 420, 34, 30, 15), (168, 512, 44, 20, 16), (262, 540, 30, 34, 17), (-4, 470, 96, 400, 11), (352, 452, 92, 330, 12)]
def outline(x, y, w, h, seed):
    r = random.Random(seed)
    L = [(x - w / 2 * r.uniform(0.85, 1.1), y)] + [(x - w / 2 * r.uniform(0.7, 1.05), y - h * t) for t in (0.25, 0.5, 0.75)] + [(x - w * r.uniform(0.1, 0.4), y - h * r.uniform(0.95, 1.02))]
    Rr = [(x + w * r.uniform(0.05, 0.35), y - h * r.uniform(0.9, 1.0))] + [(x + w / 2 * r.uniform(0.7, 1.05), y - h * t) for t in (0.75, 0.5, 0.25)] + [(x + w / 2 * r.uniform(0.85, 1.1), y)]
    return smooth(L + Rr, 5)
for x, y, w, h, seed in STONES:                              # shadows first, all raking away from the sun
    k = min(5.0, max(0.9, h / 11)) if h < 60 else 2.2
    p0, p1 = (x - w / 2, y), (x + w / 2, y)
    q0 = (p0[0] + (p0[0] - SX) * k, p0[1] + (p0[1] - SY + 6) * k * 2.2); q1 = (p1[0] + (p1[0] - SX) * k, p1[1] + (p1[1] - SY + 6) * k * 2.2)
    c.poly([p0, p1, q1, q0], B)
    for j in range(1, 14): t = j / 14; c.line([(p0[0] + (q0[0] - p0[0]) * t, p0[1] + (q0[1] - p0[1]) * t), (p1[0] + (q1[0] - p1[0]) * t, p1[1] + (q1[1] - p1[1]) * t)], DIM, 0.6)
for x, y, w, h, seed in STONES:
    pts = outline(x, y, w, h, seed); r = random.Random(seed * 7)
    c.poly(pts, K)
    if w > 16:
        for j in range(int(w * h / 60)):                                     # weathered face: bedding, lichen, cup marks
            u = r.uniform(-0.42, 0.42); v = r.uniform(0.04, 0.94); px, py = x + u * w, y - v * h
            if py > 602 or py < -2: continue
            kind = r.random()
            if kind < 0.72: c.line([(px, py), (px + r.uniform(5, 16), py + r.uniform(-1.5, 1.5))], DIM, 0.7)
            elif kind < 0.86: c.poly(blob(px, py, r.uniform(1.5, 4), r.uniform(1, 3), r, 0.4, 9), r.choice([DIM, mix(G, K, 0.6), mix(Y, K, 0.55), B]))
            else: c.circ(px, py, 1.6, DIM, B, 0.4)
        for j in range(3): cx0 = x + r.uniform(-0.3, 0.3) * w; c.line(smooth([(cx0, y - h * r.uniform(0.6, 0.95)), (cx0 + r.uniform(-6, 6), y - h * 0.4), (cx0 + r.uniform(-8, 8), y - h * 0.08)], 5), B, 0.7)
    side = 1 if x < SX else -1                                               # rim of fire on the edge that faces the sun
    edge = [p for p in pts if (p[0] - x) * side > w * 0.22 and p[1] < y - 1]
    if len(edge) > 2: c.line(edge, OR, 1.0 + w * 0.02); c.line([(px - side * 0.8, py) for px, py in edge], Y, 0.6)
    if w > 16 and h > 60: c.poly(blob(x - w * 0.1, y - h + 3, w * 0.28, 2.2, r, 0.3, 10), WH)   # hoar on the top
# people come up to see it; one has left a lantern burning on the altar stone
for px, py, h, coat, hat in ((164, 320, 20, K, None), (240, 322, 22, K, R), (128, 342, 32, K, None), (270, 346, 34, K, B), (286, 348, 21, K, R), (180, 360, 18, K, None), (150, 372, 38, K, R)):
    dx, dy = px - SX, py - SY + 6
    c.poly([(px - h * 0.2, py), (px + h * 0.2, py), (px + dx * 1.6 + h * 0.3, py + dy * 3.4), (px + dx * 1.6 - h * 0.3, py + dy * 3.4)], B)
    person(c, px, py, h, coat, hat, arm=1 if h == 34 else 0); c.line([(px + (1 if px < SX else -1) * h * 0.17, py - h * 0.8), (px + (1 if px < SX else -1) * h * 0.22, py - h * 0.3)], OR, 0.7)
lantern(c, 216, 348, 1.5, glow=PALE)
# near grass over the feet of everything, stiff with rime
for _ in range(210):
    x = rnd.uniform(-10, 410); h = rnd.uniform(14, 52); b = rnd.uniform(-0.5, 0.5) + (x - SX) * 0.002
    pts = [(x + b * h * t * t, 604 - h * t) for t in [i / 7 for i in range(8)]]
    c.taper(pts, 1.3, 0.4, rnd.choice([K, K, DIM, B, mix(G, K, 0.5)]))
    if rnd.random() < 0.5: c.line([pts[-1], pts[-3]], WH, 0.7)
    if rnd.random() < 0.2: c.circ(pts[-1][0], pts[-1][1], 1.4, OR)
c.save()

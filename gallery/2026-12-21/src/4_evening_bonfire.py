"""Evening: the solstice fire on a snowed hilltop — everyone's shadow thrown outward like the spokes of a wheel."""
import math, random
from common import *
rnd = random.Random(2150)
ICE = mix(B, WH, 0.6); OR = mix(Y, R, 0.5); DB = mix(B, K, 0.5); PALE = mix(Y, WH, 0.6); SH = mix(B, WH, 0.35); WARM = mix(OR, WH, 0.6)
HZ = 148; FX, FY = 200, 352
c = C(WH)
# dusk sky in bands, first stars, far hills, the village in the valley with its lamps lit
for i, col in enumerate((mix(B, K, 0.55), mix(B, K, 0.3), B, mix(B, R, 0.35), mix(R, B, 0.3), R, OR, Y)):
    y0 = i * 17.5; c.poly([(x, y0 - 2 + 4 * math.sin(x * 0.018 + i * 1.7)) for x in range(-5, 410, 5)] + [(405, HZ), (-5, HZ)], col)
for _ in range(60): c.circ(rnd.uniform(0, 400), rnd.uniform(0, 62), rnd.choice([0.5, 0.7, 1.0]), WH)
c.line([(330, 20), (338, 20)], WH, 0.5); c.line([(334, 16), (334, 24)], WH, 0.5); c.circ(334, 20, 1.6, WH)
h1 = [(x, HZ - 22 - 12 * math.sin(x * 0.013 + 2) - 5 * math.sin(x * 0.05)) for x in range(-5, 410, 5)]
c.poly(h1 + [(405, HZ + 4), (-5, HZ + 4)], DB)
for x, y in h1[::2]: c.line([(x, y + 1), (x, y - rnd.uniform(3, 8))], DB, 1.2)
h2 = [(x, HZ - 6 - 7 * math.sin(x * 0.02 + 0.5)) for x in range(-5, 410, 5)]
c.poly(h2 + [(405, HZ + 4), (-5, HZ + 4)], K)
for i in range(22):
    x = 20 + i * 17 + rnd.uniform(-5, 5); y = HZ - 4 - 7 * math.sin(x * 0.02 + 0.5) + rnd.uniform(3, 8)
    c.poly([(x - 4, y), (x - 4, y - 4), (x, y - 7.5), (x + 4, y - 4), (x + 4, y)], DB); c.line([(x - 4.5, y - 4), (x, y - 8), (x + 4.5, y - 4)], ICE, 0.7); c.circ(x + 1, y - 2, 0.9, Y)
c.poly([(196, HZ - 2), (196, HZ - 18), (199, HZ - 27), (202, HZ - 18), (202, HZ - 2)], DB, ICE, 0.5)
# the hilltop: snow, warm near the fire, blue toward the edges; trodden rings where people have circled
c.poly([(-5, HZ + 2)] + [(x, HZ + 2 - 5 * math.sin(math.pi * x / 400)) for x in range(0, 401, 10)] + [(405, 605), (-5, 605)], WH)
for r, col in ((150, mix(Y, WH, 0.82)), (104, mix(Y, WH, 0.68)), (64, PALE), (36, mix(Y, WH, 0.3))): c.ell(FX, FY + 4, r, r * 0.46, 0, col)
for i in range(60):
    a = 2 * math.pi * i / 60
    for r0, r1 in ((160, 300), (310, 520)):
        c.line([(FX + r0 * math.cos(a + 0.02), FY + r0 * 0.46 * math.sin(a + 0.02)), (FX + r1 * math.cos(a + 0.02), FY + r1 * 0.46 * math.sin(a + 0.02))], ICE if i % 2 else mix(B, WH, 0.8), 0.6)
for rr in (78, 84, 116):
    for k in range(int(rr * 0.9)):
        a = 2 * math.pi * k / int(rr * 0.9) + rr; x, y = FX + rr * math.cos(a) + rnd.uniform(-2, 2), FY + 4 + rr * 0.46 * math.sin(a) + rnd.uniform(-1, 1)
        c.ell(x, y, 2.2, 1.0, a + 1.57, SH)
# things that cast: (x, y of foot, height, kind, colours)
def shadow(x, y, h, w):
    dx, dy = x - FX, (y - FY) / 0.46; d = math.hypot(dx, dy) or 1; L = min(170, h * d / 34 + h * 0.6)
    ux, uy = dx / d, dy / d * 0.46; nx, ny = -uy, ux
    pts = [(x - nx * w, y - ny * w), (x + nx * w, y + ny * w), (x + ux * L + nx * w * 2.4, y + uy * L + ny * w * 2.4), (x + ux * L - nx * w * 2.4, y + uy * L - ny * w * 2.4)]
    c.poly(pts, B)
    for j in range(2, 12): t = j / 12; c.line([(pts[0][0] + (pts[3][0] - pts[0][0]) * t, pts[0][1] + (pts[3][1] - pts[0][1]) * t), (pts[1][0] + (pts[2][0] - pts[1][0]) * t, pts[1][1] + (pts[2][1] - pts[1][1]) * t)], ICE if t > 0.55 else SH, 0.7)
COATS = [R, K, G, B, mix(R, K, 0.4), mix(G, K, 0.4), K, mix(B, K, 0.4), R, K]
people = []
for i in range(19):
    a = 2 * math.pi * i / 19 + 0.17 + rnd.uniform(-0.07, 0.07); rr = rnd.choice([92, 100, 108, 120])
    people.append((FX + rr * math.cos(a), FY + 4 + rr * 0.46 * math.sin(a), 0, COATS[i % 10]))
for x, y in ((316, 520), (334, 548), (300, 566), (352, 584), (62, 250), (44, 262), (84, 462), (330, 226), (118, 556), (182, 566), (232, 214), (250, 220)): people.append((x, y, 1, COATS[int(x) % 10]))
TREES = [(40, 330, 130), (372, 300, 120), (24, 520, 170), (386, 470, 150), (120, 196, 60), (300, 190, 54)]
for x, y, h in TREES: shadow(x, y, h * 0.8, 4)
POSTS = [(14 + i * 29, 176 + 8 * math.sin(i * 0.5)) for i in range(14)]
for x, y in POSTS: shadow(x, y, 9, 1.0)
shadow(150, 548, 26, 9)
for x, y, kind, coat in people: shadow(x, y, 22 + (y - 200) * 0.07, 3.2 + (y - 200) * 0.008)
def tree(x, y, h):
    lit = 1 if x < FX else -1
    def br(px, py, a, L, w, d):
        ex, ey = px + L * math.cos(a), py + L * math.sin(a)
        c.taper([(px, py), ((px + ex) / 2 + rnd.uniform(-2, 2), (py + ey) / 2), (ex, ey)], w, w * 0.65, K)
        if w > 1.2: c.line([(px + lit * w * 0.35, py), (ex + lit * w * 0.25, ey)], OR, max(0.5, w * 0.22))
        if abs(math.cos(a)) > 0.6 and w > 0.9: c.line([(px, py - w * 0.5 - 0.4), (ex, ey - w * 0.5 - 0.4)], WH, 1.0)
        if d:
            for k in range(rnd.choice([2, 3])): br(ex, ey, a + rnd.uniform(-0.8, 0.8), L * 0.74, max(0.7, w * 0.62), d - 1)
    br(x, y, -1.57 + rnd.uniform(-0.1, 0.1), h * 0.3, h * 0.075, 6)
def draw_person(x, y, kind, coat):
    h = 22 + (y - 200) * 0.07; behind = y < FY
    person(c, x, y, h, coat, hat=rnd.choice([R, Y, None, B, None]), skin=OR if behind else K, arm=rnd.choice([0, 0, 0, 1, -1]), scarf=rnd.choice([Y, R, WH, None]))
    side = -1 if x > FX else 1
    c.line([(x + side * h * 0.16, y - h * 0.8), (x + side * h * 0.22, y - h * 0.3)], Y if coat != Y else OR, max(0.7, h * 0.045))     # firelit edge
    if kind == 1 or rnd.random() < 0.2: lantern(c, x - side * h * 0.34, y - h * 0.42, max(0.75, h / 34), glow=PALE if kind else None)
for item in sorted([(t[1], 't', t) for t in TREES] + [(p[1], 'p', p) for p in people] + [(FY + 6, 'f', None)]):
    if item[1] == 't': tree(*item[2])
    elif item[1] == 'p': draw_person(*item[2])
    else:
        # ---- the fire: a stack of split logs on end, flames in four coats, sparks going up into the dark
        for k in range(11):
            a = math.pi * k / 10; bx, by = FX + 30 * math.cos(a), FY + 8 + 8 * math.sin(a)
            c.line([(bx, by), (FX + 4 * math.cos(a), FY - 52)], K, 5.5); c.line([(bx - 1, by), (FX + 4 * math.cos(a) - 1, FY - 52)], mix(R, K, 0.5), 1.6)
        def flame(cx0, by, w, h, col, ph):
            L = [(cx0 - w * (1 - t) ** 0.7 + w * 0.3 * math.sin(t * 7 + ph) * t, by - h * t) for t in [i / 12 for i in range(13)]]
            Rr = [(cx0 + w * (1 - t) ** 0.7 + w * 0.3 * math.sin(t * 6 + ph + 2) * t, by - h * t) for t in [i / 12 for i in range(12, -1, -1)]]
            c.poly(L + Rr, col)
        for w, h, col in ((30, 118, R), (23, 96, OR), (16, 74, Y), (8, 44, WH)):
            for k, off in enumerate((-10, 9, 0)): flame(FX + off * w / 22, FY + 6, w * (0.62 if off else 1), h * (0.72 if off else 1), col, k * 2.1 + w)
        for k in range(8):
            a = math.pi * k / 7; bx, by = FX + 34 * math.cos(a), FY + 12 + 9 * abs(math.sin(a))
            c.line([(bx, by), (FX + 7 * math.cos(a), FY - 30)], K, 4.5); c.line([(bx + 1, by), (FX + 7 * math.cos(a) + 1, FY - 30)], OR, 1.0)
        for _ in range(26): c.circ(FX + rnd.gauss(0, 20), FY + 12 + rnd.uniform(-3, 5), rnd.uniform(1, 2.4), rnd.choice([R, OR, Y, K]))
for k in range(210):
    t = rnd.random() ** 0.7; x = FX + rnd.gauss(0, 6 + 34 * t) + 26 * t * t; y = FY - 110 - 250 * t
    col = rnd.choice([Y, OR, WH]) if y < HZ else rnd.choice([R, OR, R])
    c.line([(x, y), (x + rnd.uniform(-1.5, 2.5), y - rnd.uniform(1.5, 5) * (1 - t * 0.5))], col, 0.9 if t < 0.6 else 0.6)
for (x, y), (x2, y2) in zip(POSTS, POSTS[1:] + [(420, 180)]):
    c.line([(x, y - 9), (x2, y2 - 9)], K, 0.6); c.line([(x, y - 5), (x2, y2 - 5)], K, 0.6); c.line([(x, y), (x, y - 12)], K, 1.8); c.line([(x - 1.5, y - 12.5), (x + 1.5, y - 12.5)], WH, 1.2)
c.circ(150, 536, 13, WH, K, 1.0); c.circ(150, 515, 9, WH, K, 1.0); c.circ(150, 500, 6.5, WH, K, 1.0)                     # a snowman, lit on one side
c.line([(159, 508), (162, 544)], OR, 1.4); c.poly([(151, 500), (159, 501.5), (151, 503)], OR); c.circ(148, 498, 0.9, K); c.circ(152.5, 498, 0.9, K)
c.poly([(144, 494), (156, 494), (155, 486), (145, 486)], K); c.line([(141, 494), (159, 494)], K, 1.4); c.line([(141, 510), (159, 512)], R, 2.2)
for v in (512, 518, 532, 540): c.circ(150.5, v, 1.0, K)
c.line([(140, 516), (126, 506)], K, 1.0); c.line([(160, 516), (174, 508)], K, 1.0)
# a dog, a sledge with firewood, a drum; footprints up the path the latecomers are taking
dx, dy = 118, 452
c.ell(dx, dy - 8, 11, 5, 0, K); c.circ(dx + 12, dy - 13, 4, K); c.poly([(dx + 13, dy - 17), (dx + 15, dy - 22), (dx + 17, dy - 16)], K); c.line([(dx - 10, dy - 9), (dx - 17, dy - 17)], K, 1.6)
for u in (-7, -3, 5, 9): c.line([(dx + u, dy - 5), (dx + u, dy + 1)], K, 1.4)
c.line([(dx + 15, dy - 12), (dx + 17.5, dy - 11.5)], OR, 1.0)
sx, sy = 262, 478
c.line([(sx - 22, sy), (sx + 20, sy), (sx + 26, sy - 6)], K, 1.6); c.line([(sx - 18, sy - 6), (sx + 18, sy - 6)], R, 2.2)
for u in (-14, 0, 14): c.line([(sx + u, sy), (sx + u, sy - 6)], K, 1.0)
for k in range(7): c.ell(sx - 13 + (k % 4) * 8.5 + (k // 4) * 4, sy - 10 - (k // 4) * 6.5, 4, 3.2, 0, mix(Y, WH, 0.3), K, 0.7)
for i in range(44):
    t = i / 43; x = 378 - 70 * t + 22 * math.sin(t * 6); y = 600 - 96 * t
    c.ell(x + (i % 2) * 5, y, 2.4, 1.2, 0.4, SH)
c.save()

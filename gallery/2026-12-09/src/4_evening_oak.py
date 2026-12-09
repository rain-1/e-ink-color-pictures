"""Evening: a winter oak with every twig, mistletoe, rooks coming in, starlings over the field."""
import math, random
from common import *
random.seed(23)
c = C(vgrad([(0, mix(B, K, 0.45)), (0.2, mix(B, R, 0.35)), (0.42, mix(R, B, 0.12)), (0.6, R), (0.76, mix(R, Y, 0.55)),
             (0.845, Y), (0.87, mix(Y, WH, 0.6)), (1, Y)]))
HZ = 520
PUR = mix(mix(B, R, 0.45), K, 0.35)
# cloud bars with lit undersides
for _ in range(34):
    x, y = random.uniform(-60, 460), random.uniform(60, 480)
    L, t = random.uniform(40, 170) * (0.5 + y / 600), random.uniform(1.2, 5.5)
    c.ell(x, y, L, t, 0, PUR if y < 330 else mix(R, K, 0.35))
    c.ell(x + 5, y + t * 0.75, L * 0.92, t * 0.4, 0, mix(R, Y, 0.35) if y < 330 else Y)
for r, col in ((46, mix(Y, WH, 0.35)), (30, mix(Y, WH, 0.75)), (18, WH)):
    c.circ(92, HZ + 4, r, col)
# evening star and first stars
for _ in range(45):
    c.circ(random.uniform(0, 400), random.uniform(0, 120), random.choice([0.4, 0.6]), WH)
# starlings: a murmuration as a twisting ribbon of ~1100 birds
for i in range(1500):
    t = random.random()
    mx = 326 + 52 * math.sin(t * 5.2 + 0.5) * (0.4 + 0.6 * t)
    my = 285 + 170 * t - 30 * math.sin(t * 9)
    wd = 4 + 26 * math.sin(math.pi * t) ** 1.5 * (0.6 + 0.4 * math.sin(t * 14))
    x, y = random.gauss(mx, wd), random.gauss(my, wd * 0.45)
    s = random.uniform(0.7, 1.6)
    c.line([(x - s, y - s * 0.5), (x, y), (x + s, y - s * 0.6)], K, 0.6)
# land
far = [(x, HZ - 9 - 6 * math.sin(x * 0.017 + 1) - 3 * math.sin(x * 0.05)) for x in range(0, 401, 4)]
c.poly(far + [(400, 600), (0, 600)], mix(R, K, 0.55))
for x, y in far[::1]:
    for _ in range(2):
        rr = random.uniform(1.5, 4.5); c.circ(x + random.uniform(-2, 2), y - rr * 0.5, rr, mix(R, K, 0.55))
ground = [(x, HZ + 8 + 5 * math.sin(x * 0.012 + 2)) for x in range(0, 401, 4)]
c.poly(ground + [(400, 600), (0, 600)], K)
for i in range(-40, 41):                             # plough lines catching the last light
    c.line([(92 + i * 2, HZ + 14), (92 + i * 30, 600)], mix(R, K, 0.25) if abs(i) > 2 else mix(Y, R, 0.4), 0.5)
# cottage, smoke, fence
hx = 318
c.poly([(hx, 528), (hx, 506), (hx + 21, 492), (hx + 42, 506), (hx + 42, 528)], K)
c.poly([(hx - 4, 507), (hx + 21, 489), (hx + 46, 507), (hx + 21, 494)], K)
c.poly([(hx + 30, 500), (hx + 30, 484), (hx + 36, 484), (hx + 36, 504)], K)
for wx, wy in ((hx + 6, 511), (hx + 26, 511)):
    c.poly([(wx, wy), (wx + 9, wy), (wx + 9, wy + 9), (wx, wy + 9)], Y); c.line([(wx + 4.5, wy), (wx + 4.5, wy + 9)], K, 0.6); c.line([(wx, wy + 4.5), (wx + 9, wy + 4.5)], K, 0.6)
sm = [(hx + 33 + 9 * math.sin(t * 5) * t + 26 * t * t, 484 - 95 * t) for t in [i / 40 for i in range(41)]]
for i, p in enumerate(sm):
    c.circ(p[0], p[1], 1.2 + i * 0.14, mix(R, K, 0.5))
for x in range(-6, 400, 17):
    y = HZ + 14 + 5 * math.sin(x * 0.012 + 2)
    c.line([(x, y - 13 + random.uniform(-1, 1)), (x + random.uniform(-1, 1), y + 4)], K, 1.6)
    c.line([(x, y - 9), (x + 17, y - 9 + 5 * (math.sin((x + 17) * 0.012 + 2) - math.sin(x * 0.012 + 2)))], K, 0.6)
    c.line([(x, y - 4), (x + 17, y - 4 + 5 * (math.sin((x + 17) * 0.012 + 2) - math.sin(x * 0.012 + 2)))], K, 0.6)
# the oak
nodes = []
def branch(x, y, ang, L, w, depth):
    if depth == 0 or w < 0.16: return
    segs = max(2, int(L / 5)); pts = [(x, y)]
    a = ang
    for i in range(segs):
        a += random.gauss(0, 0.13) + (0.02 if math.cos(a) > 0 else -0.02) * (10 - depth) * 0.12   # oak elbows, slight droop
        x += math.cos(a) * L / segs; y += math.sin(a) * L / segs
        pts.append((x, y))
    c.taper(pts, w, w * 0.72, K)
    nodes.append((x, y, depth, a))
    kids = 2 + (random.random() < 0.2) + (depth > 8)
    spread = 0.62 + 0.03 * (11 - depth)
    for kx in range(kids):
        off = (kx - (kids - 1) / 2) * spread * 2 / max(1, kids - 1) + random.gauss(0, 0.16)
        na = a + off
        na += (-math.pi / 2 - na) * 0.13                # reach a little for the light
        branch(x, y, na, L * random.uniform(0.66, 0.86), w * (0.66 if kids == 2 else 0.58), depth - 1)
tx, ty = 138, HZ + 14
c.poly([(tx - 26, ty + 6), (tx - 13, ty - 16), (tx - 12.5, ty - 60), (tx + 12.5, ty - 60), (tx + 14, ty - 16), (tx + 30, ty + 6)], K)   # root flare
for i in range(-3, 4): c.taper([(tx + i * 3, ty - 20), (tx + i * 11, ty + 8)], 3, 1, K)
branch(tx, ty - 50, -math.pi / 2 + 0.03, 92, 25, 11)
# mistletoe in the high forks
DG = mix(G, K, 0.45)
random.shuffle(nodes)
balls = [n for n in nodes if n[2] in (5, 6) and n[1] < 300][:7]
for x, y, _, _ in balls:
    rr = random.uniform(9, 14)
    for _ in range(90):
        a, q = random.uniform(0, 6.283), rr * random.random() ** 0.5
        px, py = x + q * math.cos(a), y + q * math.sin(a)
        c.line([(x, y), (px, py)], DG, 0.4)
        c.ell(px, py, 2.0, 0.8, a, random.choice([G, G, DG, mix(G, Y, 0.4)]))
    for _ in range(7):
        a, q = random.uniform(0, 6.283), rr * random.uniform(0.2, 0.8); c.circ(x + q * math.cos(a), y + q * math.sin(a), 0.9, WH)
# rooks: some settled, some arriving
def rook(x, y, s, flying, flip=1):
    if flying:
        f = random.uniform(-0.5, 0.6)
        c.poly([(x - 9 * s, y - (5 + 6 * f) * s), (x - 3 * s, y - 1 * s), (x, y - 1.5 * s), (x + 3 * s, y - 1 * s), (x + 9 * s, y - (5 + 6 * f) * s),
                (x + 4 * s, y + 1.5 * s), (x, y + 2.5 * s), (x - 4 * s, y + 1.5 * s)], K)
        c.poly([(x - 1.2 * s, y), (x + flip * 5 * s, y + 0.4 * s), (x - 1.2 * s, y + 2 * s)], K)
    else:
        c.ell(x, y - 4.2 * s, 2.6 * s, 4.6 * s, 0.25 * flip, K)
        c.circ(x + flip * 1.6 * s, y - 8.6 * s, 2.0 * s, K)
        c.poly([(x + flip * 2.6 * s, y - 9.6 * s), (x + flip * 6.6 * s, y - 8.2 * s), (x + flip * 2.6 * s, y - 7.4 * s)], K)
        c.poly([(x - flip * 1.5 * s, y - 2 * s), (x - flip * 4.5 * s, y + 3.5 * s), (x - flip * 1.5 * s, y + 1.5 * s)], K)
perch = [n for n in nodes if n[2] in (3, 4) and n[1] < 300][:15]
for x, y, _, _ in perch: rook(x, y, random.uniform(0.9, 1.25), False, random.choice([-1, 1]))
for i in range(13):
    rook(250 + i * 11 + random.uniform(-6, 6), 60 + i * 5 + random.uniform(-22, 22), random.uniform(0.65, 1.25), True)
c.pappus(352, 150, 24, WH, K, -0.4)
c.save()

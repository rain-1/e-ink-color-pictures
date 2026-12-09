"""Morning: a Margazhi kolam on the swept threshold, seen from above — looping lines round a diamond of dots."""
import math, random
from common import *
random.seed(1887)
BR = mix(R, K, 0.62); DR = mix(R, K, 0.3); OR = mix(Y, R, 0.45); PK = mix(R, WH, 0.5); DG = mix(G, K, 0.5)
BUFF = mix(Y, WH, 0.6); GREY = mix(K, WH, 0.6); BRASS = mix(Y, R, 0.2)
c = C(R)
# swept earth: faint broom arcs
for i in range(70):
    cx, cy = random.uniform(-60, 460), random.uniform(80, 660); r = random.uniform(60, 150); a0 = random.uniform(3.6, 5.2)
    c.line([(cx + r * math.cos(a0 + t * 0.07), cy + r * math.sin(a0 + t * 0.07)) for t in range(10)], DR, 0.5)

def tile_strands(x, y, d, cross):
    """four quadrant curves round a dot; cross = dict dir->bool (E,S,W,N)"""
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]; out = []
    for q in range(4):
        u, v = dirs[q], dirs[(q + 1) % 4]
        cu, cv = cross[q], cross[(q + 1) % 4]
        dg = (v[0] - u[0], v[1] - u[1])
        p0 = (0.5 * u[0], 0.5 * u[1]) if cu else (0.34 * u[0], 0.34 * u[1])
        t0 = (dg[0] * 0.16, dg[1] * 0.16) if cu else (v[0] * 0.19, v[1] * 0.19)
        p3 = (0.5 * v[0], 0.5 * v[1]) if cv else (0.34 * v[0], 0.34 * v[1])
        t3 = (dg[0] * 0.16, dg[1] * 0.16) if cv else (-u[0] * 0.19, -u[1] * 0.19)
        pts = bez(p0, (p0[0] + t0[0], p0[1] + t0[1]), (p3[0] - t3[0], p3[1] - t3[1]), p3, 10)
        out.append([(x + px * d, y + py * d) for px, py in pts])
    return out

def kolam(cells, d, ox, oy, rule, fills=None, w=2.3, dot=1.7):
    S_ = set(cells); allst = []
    for (i, j) in cells:
        cr = []
        for (di, dj) in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            cr.append((i + di, j + dj) in S_ and rule(i + di / 2, j + dj / 2))
        st = tile_strands(ox + i * d, oy + j * d, d, cr)
        if fills:
            col = fills(i, j)
            if col: c.poly([p for s in st for p in s], col)
        allst += st
    for s in allst: c.line(s, BR, w + 1.6)
    for s in allst: c.line(s, WH, w)
    for (i, j) in cells: c.circ(ox + i * d, oy + j * d, dot, Y, BR, 0.4)

# ---- doorstep at the top: stone sill, teak door, number plate
c.poly([(0, 0), (400, 0), (400, 64), (0, 64)], BUFF, K, 0.8)
for x in range(0, 400, 57): c.line([(x + 20, 34), (x + 20, 64)], K, 0.5)
c.line([(0, 34), (400, 34)], K, 0.6)
for _ in range(120): c.circ(random.uniform(0, 400), random.uniform(34, 64), 0.5, random.choice([GREY, WH]))
c.poly([(70, 0), (330, 0), (330, 34), (70, 34)], BR, K, 0.8)
for x in range(70, 331, 26):
    c.line([(x, 0), (x, 34)], K, 0.7); c.circ(x + 13, 12, 2.6, BRASS, K, 0.4); c.circ(x + 13, 27, 1.5, BRASS)
c.poly([(176, 6), (224, 6), (224, 24), (176, 24)], B, WH, 0.9)
c.text(200, 15, "1729", 12, WH, font="DejaVuSans-Bold.ttf")
# little threshold kolam strip on the sill
kolam([(i, 0) for i in range(-13, 14)], 13, 200, 50, lambda a, b: True, w=1.1, dot=0.8)
# sandals left by the door
for sx, sa in ((352, 0.12), (372, -0.08)):
    c.ell(sx, 88, 7, 17, sa, BR, K, 0.6); c.ell(sx, 90, 5, 13, sa, BUFF)
    c.line([(sx - 5, 84), (sx, 76), (sx + 5, 84)], B, 1.6); c.circ(sx, 76, 1.3, Y)

# ---- the big kolam: diamond of dots, 1-3-5-...-13-...-1
N = 7; D = 23; OX, OY = 200, 340
cells = [(i, j) for i in range(-N, N + 1) for j in range(-N, N + 1) if abs(i) + abs(j) <= N]
def rule(a, b):
    a, b = abs(a), abs(b); s = a + b; m = max(a, b)
    return not (abs(s - 2.5) < 0.1 and min(a, b) > 0.6 or (abs(s - 5.5) < 0.1 and min(a, b) > 1.2) or (m == 4.5 and min(a, b) == 0) or (a == b == 0.5))
def fills(i, j):
    r = abs(i) + abs(j)
    return {0: None, 1: OR, 2: None, 3: DG, 4: None, 5: B, 6: None, 7: BR}.get(r)
kolam(cells, D, OX, OY, rule, fills)
# pumpkin flower on its ball of earth at the centre (the Margazhi custom)
c.circ(OX, OY, 8.5, DG, K, 0.6)
for k in range(5):
    a = 2 * math.pi * k / 5 - 1.57
    c.ell(OX + 9 * math.cos(a), OY + 9 * math.sin(a), 8.5, 5, a, Y, OR, 0.6)
    c.line([(OX, OY), (OX + 15 * math.cos(a), OY + 15 * math.sin(a))], OR, 0.6)
c.circ(OX, OY, 3, OR, BR, 0.5)

# ---- corner lotuses with clay lamps
def lotus(x, y, r, rot=0.0):
    for ring, (n, rr, col) in enumerate(((12, 1.0, PK), (8, 0.68, WH), (6, 0.4, Y))):
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * ring) / n + rot
            px, py = x + r * rr * 0.6 * math.cos(a), y + r * rr * 0.6 * math.sin(a)
            c.ell(px, py, r * rr * 0.42, r * rr * 0.19, a, col, BR, 0.5)
            c.line([(x + r * rr * 0.3 * math.cos(a), y + r * rr * 0.3 * math.sin(a)), (x + r * rr * 0.95 * math.cos(a), y + r * rr * 0.95 * math.sin(a))], BR, 0.4)
    c.circ(x, y, r * 0.2, BR, K, 0.5); c.circ(x, y, r * 0.13, mix(Y, R, 0.25))        # the lamp: clay, oil
    c.poly([(x - 1.6, y - 1), (x, y - 7), (x + 1.6, y - 1)], Y); c.circ(x, y - 1.5, 1.5, WH)
for (x, y, r) in ((52, 190, 40), (348, 196, 36), (50, 492, 38), (350, 488, 40)): lotus(x, y, r, random.uniform(0, 1))
# border braid on three sides
kolam([(0, j) for j in range(0, 37)], 12, 9, 132, lambda a, b: True, w=1.0, dot=0.8)
kolam([(0, j) for j in range(0, 37)], 12, 391, 132, lambda a, b: True, w=1.0, dot=0.8)
kolam([(i, 0) for i in range(-15, 16)], 12, 200, 588, lambda a, b: True, w=1.0, dot=0.8)
kolam([(i, j) for i in range(-3, 4) for j in range(-1, 2) if abs(i) + abs(j) * 2 <= 3], 15, 200, 556, lambda a, b: True, lambda i, j: Y if (i, j) == (0, 0) else None, w=1.3, dot=1.0)
# marigolds dropped about
def marigold(x, y, r):
    for ring, col in ((1.0, OR), (0.7, Y), (0.42, OR)):
        n = int(11 * ring) + 4
        for k in range(n):
            a = 2 * math.pi * k / n + ring * 2
            c.circ(x + r * ring * 0.7 * math.cos(a), y + r * ring * 0.7 * math.sin(a), r * 0.3, col, BR, 0.35)
    c.circ(x, y, r * 0.22, Y)
for (x, y, r) in ((118, 152, 11), (286, 150, 10), (34, 268, 9), (368, 270, 10), (112, 540, 10), (290, 542, 11), (32, 414, 9), (366, 412, 9)): marigold(x, y, r)
# brass bowl of rice flour, and a trail spilt from it
c.circ(306, 100, 17, BRASS, K, 0.7); c.circ(306, 100, 14, mix(Y, K, 0.35)); c.circ(307, 101, 12.5, WH)
for k in range(10): c.circ(306 + 17 * math.cos(k * 0.628), 100 + 17 * math.sin(k * 0.628), 1.2, Y, K, 0.3)
for _ in range(70):
    t = random.random(); c.circ(290 - 40 * t + random.gauss(0, 3), 112 + 26 * t * t + random.gauss(0, 3), random.uniform(0.4, 0.9), WH)
# ants come for the flour (a kolam feeds them)
for k in range(26):
    t = k / 25; x = 22 + 220 * t + 9 * math.sin(t * 9); y = 108 + 16 * math.sin(t * 5) + 18 * t
    a = math.atan2(16 * 5 * math.cos(t * 5) / 25 + 18 / 25, 220 / 25)
    for u, r in ((-2.3, 1.3), (0, 0.9), (2, 1.1)): c.circ(x + u * math.cos(a), y + u * math.sin(a), r, K)
    for s in (-1, 1): c.line([(x - 2 * s * math.sin(a) - 1, y + 2.4 * s), (x + 2 * s * math.sin(a) + 1, y - 2.4 * s)], K, 0.35)
    if k % 4 == 1: c.circ(x + 3.6 * math.cos(a), y + 3.6 * math.sin(a), 1.1, WH)
# a crow, come to see
cx, cy = 82, 96
c.poly([(cx - 30, cy + 10), (cx - 8, cy - 4), (cx - 4, cy + 8), (cx - 26, cy + 18)], K)
c.ell(cx, cy, 15, 8.5, 0.25, K); c.ell(cx - 3, cy + 1, 10, 5, 0.35, mix(B, K, 0.6)); c.circ(cx + 14, cy - 2, 6, K)
c.poly([(cx + 18, cy - 5), (cx + 30, cy - 1), (cx + 18, cy + 1.5)], mix(K, WH, 0.3), K, 0.4)
c.circ(cx + 15.5, cy - 3.5, 1.3, WH); c.circ(cx + 15.8, cy - 3.5, 0.6, K)
for k in range(4): c.line([(cx - 12 + k * 3, cy + 1 + k), (cx - 26 + k * 2, cy + 9 + k * 2)], mix(B, WH, 0.3), 0.4)
c.save()

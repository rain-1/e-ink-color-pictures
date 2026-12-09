"""Afternoon: a chambered cairn in section — the last low sun of the shortest day runs up the passage to the back wall."""
import math, random
from common import *
rnd = random.Random(3200)
ICE = mix(B, WH, 0.55); OR = mix(Y, R, 0.5); DR = mix(R, K, 0.55); GREY = mix(K, WH, 0.62); PALE = mix(Y, WH, 0.5); DB = mix(B, K, 0.5)
F = "DejaVuSans-Bold.ttf"
GL = 392; FL = 384                                           # ground level outside; passage floor
MX = 232                                                     # mound centre
def dome(x): t = (x - MX) / 236; return GL - 268 * max(0, 1 - t * t) ** 0.62
c = C(WH)
# sky: mid-afternoon and already sunset — bars of cloud, the sun on the south-west horizon, geese
for i in range(26):
    y = 8 + i * 15; col = (B, ICE, ICE, PALE, Y, OR, R)[min(6, i // 4)]
    for k in range(5):
        x0 = rnd.uniform(-40, 380); L = rnd.uniform(40, 150); c.poly([(x0, y), (x0 + L / 2, y - 2.5), (x0 + L, y), (x0 + L / 2, y + 2)], col)
c.circ(-2, FL - 26, 44, PALE); c.circ(-2, FL - 26, 33, Y); c.circ(-2, FL - 26, 23, OR)
for k in range(11): x, y = 40 + k * 11, 58 + abs(k - 5) * 7; c.line([(x - 4, y - 2), (x, y), (x + 4, y - 2.5)], K, 1.0)
# ---- the mound: turf, clay cap, layered stone and red earth
XS = list(range(-8, 412, 4))
c.poly([(x, dome(x)) for x in XS] + [(410, GL), (-8, GL)], R, K, 1.0)
for i in range(1, 16):                                        # tip lines of the builders' basket-loads
    k = 1 - i * 0.062
    pts = [(MX + (x - MX) * k, GL - (GL - dome(x)) * k + 3 * math.sin(x * 0.09 + i)) for x in XS]
    if i % 4 == 0:
        for (x, y) in pts[::2]:
            if y < GL - 6: c.poly(blob(x, y, rnd.uniform(3, 5.5), rnd.uniform(2, 3.4), rnd, 0.3, 9), rnd.choice([GREY, WH, ICE]), K, 0.5)
    else: c.line([p for p in pts if p[1] < GL - 3], DR if i % 2 else OR, 0.7 if i % 2 else 0.5)
for _ in range(360):
    x = rnd.uniform(0, 400); y = rnd.uniform(dome(x) + 12, GL - 4)
    if y > dome(x) + 12: c.line([(x, y), (x + rnd.uniform(3, 7), y + rnd.uniform(-1, 1))], rnd.choice([DR, DR, OR, K]), 0.6)
turf = [(x, dome(x)) for x in XS]
c.line(turf, K, 5.5); c.line(turf, G, 4)
for x, y in turf:
    for k in range(3): xx = x + rnd.uniform(-2, 2); c.line([(xx, y - 1), (xx + rnd.uniform(-2, 2), y - rnd.uniform(4, 9))], rnd.choice([G, mix(G, K, 0.4), mix(G, Y, 0.5), WH]), 0.7)
# ground outside and below: frosted turf, the ditch, subsoil and bedrock
c.poly([(-8, GL), (410, GL), (410, 608), (-8, 608)], DR)
for i in range(9):
    y = GL + 12 + i * 9
    c.line([(x, y + 3 * math.sin(x * 0.03 + i)) for x in range(-5, 410, 6)], K if i % 2 else R, 0.6)
c.poly([(-8, GL - 3), (410, GL - 3), (410, GL + 3), (-8, GL + 3)], G, K, 0.6)
for x in range(0, 400, 3): c.line([(x, GL - 2), (x + rnd.uniform(-2, 2), GL - rnd.uniform(4, 9))], rnd.choice([G, WH, mix(G, K, 0.4)]), 0.6)
# ---- the built stonework: passage walls and lintels, the corbelled chamber, a cell beyond
PX0, PX1 = 30, 226; CX0, CX1 = 226, 316; PH = 30             # passage runs x 30..226, chamber 226..316
def slab(pts, col=GREY):
    c.poly(pts, col, K, 0.8)
    (x0, y0), (x1, y1) = pts[0], pts[2]
    for k in range(3): yy = y0 + (y1 - y0) * rnd.uniform(0.15, 0.85); c.line([(min(x0, x1) + 1.5, yy), (max(x0, x1) - 1.5, yy + rnd.uniform(-1, 1))], rnd.choice([WH, DB]), 0.5)
c.poly([(PX0, FL - PH), (CX0, FL - PH), (CX0, FL), (PX0, FL)], K)                                 # the void
x = PX0
while x < PX1:                                                # roof lintels and floor flags along the passage
    w = rnd.uniform(15, 26); w = min(w, PX1 - x)
    slab([(x, FL - PH - rnd.uniform(9, 13)), (x + w, FL - PH - rnd.uniform(9, 13)), (x + w - 1, FL - PH), (x + 1, FL - PH)])
    slab([(x, FL), (x + w, FL), (x + w - 1, FL + rnd.uniform(5, 8)), (x + 1, FL + rnd.uniform(5, 8))], ICE)
    c.line([(x + w, FL - PH + 1), (x + w, FL - 1)], DB, 0.6)                                       # joints of the far wall, dim
    x += w
steps = 13; CT = 196                                          # corbel vault: each course oversails the last
c.poly([(CX0, FL)] + [(CX0 + (i / steps) ** 1.5 * 34, FL - 46 - (FL - 46 - CT) * i / steps) for i in range(steps + 1)] + [(CX1 - (i / steps) ** 1.5 * 34, FL - 46 - (FL - 46 - CT) * i / steps) for i in range(steps, -1, -1)] + [(CX1, FL)], K)
for i in range(steps):
    y0 = FL - 46 - (FL - 46 - CT) * i / steps; y1 = FL - 46 - (FL - 46 - CT) * (i + 1) / steps
    for sg, xe in ((-1, CX0 + (i / steps) ** 1.5 * 34), (1, CX1 - (i / steps) ** 1.5 * 34)):
        L = rnd.uniform(30, 48); slab([(xe, y0), (xe + sg * L, y0 + rnd.uniform(-1, 1)), (xe + sg * L, y1), (xe + sg * ((i + 1) / steps) ** 1.5 * 34 * -1 + (CX0 - xe if sg < 0 else CX1 - xe) * 0 , y1)] if False else
             [(xe - sg * 2, y0), (xe + sg * L, y0), (xe + sg * L, y1), (xe - sg * 2 - sg * 0, y1)])
slab([(CX0 + 22, CT), (CX1 - 22, CT), (CX1 - 16, CT - 12), (CX0 + 16, CT - 12)], WH)                # capstone
for sg, xe in ((-1, CX0), (1, CX1)):                          # tall uprights at the corners
    slab([(xe, FL), (xe + sg * 13, FL), (xe + sg * 12, FL - 48), (xe + sg * 1, FL - 46)], ICE)
slab([(CX0 - 14, FL - PH), (CX0 + 2, FL - PH), (CX0 + 2, FL - PH - 16), (CX0 - 14, FL - PH - 14)], WH)
c.poly([(CX1 + 13, FL - 24), (CX1 + 50, FL - 24), (CX1 + 50, FL), (CX1 + 13, FL)], K); slab([(CX1 + 11, FL - 24), (CX1 + 54, FL - 24), (CX1 + 52, FL - 33), (CX1 + 13, FL - 34)])   # end cell
slab([(CX1 + 50, FL), (CX1 + 60, FL), (CX1 + 59, FL - 26), (CX1 + 50, FL - 24)], ICE)
x = CX0
while x < CX1 + 60: w = rnd.uniform(16, 26); slab([(x, FL), (x + w, FL), (x + w - 1, FL + 7), (x + 1, FL + 7)], ICE); x += w
for bx, by in ((CX1 + 22, FL - 3), (CX1 + 30, FL - 2), (CX1 + 38, FL - 4)): c.ell(bx, by, 4.5, 1.6, rnd.uniform(-.3, .3), WH)   # what was laid there
c.circ(CX1 + 44, FL - 4, 3.6, WH); c.circ(CX1 + 45.4, FL - 4.6, 0.9, K)
for kx in (-2, 14, 384, 398): slab([(kx, GL + 2), (kx + 13, GL + 2), (kx + 11, GL - 15), (kx + 2, GL - 17)], ICE)   # kerb
slab([(PX0 - 8, FL), (PX0 + 3, FL), (PX0 + 2, FL - PH - 10), (PX0 - 7, FL - PH - 6)], WH)             # portal stones
# ---- the beam
c.poly([(PX0 - 30, FL - 30), (PX0, FL - PH + 2), (CX1, FL - 34), (CX1, FL - 6), (PX0, FL - 12), (PX0 - 30, FL - 8)], Y)
c.poly([(PX0 - 30, FL - 24), (CX1, FL - 26), (CX1, FL - 15), (PX0 - 30, FL - 14)], PALE)
c.line([(PX0 - 30, FL - 19), (CX1, FL - 20)], WH, 2.4)
for _ in range(110): t = rnd.random(); c.circ(PX0 + t * (CX1 - PX0), FL - 9 - rnd.uniform(0, 22), 0.6, WH if rnd.random() < 0.5 else OR)   # dust in it
for r in (4, 9, 14): c.line([(CX1 + 6 + r * 0.4 * math.cos(a), FL - 21 + r * math.sin(a)) for a in [k * 0.3 for k in range(22)]], OR, 0.9)     # rings cut in the back slab, lit
c.poly([(CX1, FL - 36), (CX1 + 13, FL - 36), (CX1 + 13, FL - 4), (CX1, FL - 4)], Y, K, 0.8)
for r in (4, 8, 12): c.line([(CX1 + 6.5 + r * 0.42 * math.cos(a), FL - 20 + r * math.sin(a)) for a in [k * 0.3 for k in range(22)]], R, 0.9)
# watchers: two in the chamber keeping out of the light, one coming up the passage, others outside
for px, h, arm in ((CX0 + 18, 26, 0), (CX1 - 30, 30, 1), (CX0 + 34, 17, 0)):
    person(c, px, FL - (0 if h > 20 else 0), h, DB, skin=DB, arm=arm, line=ICE)
    c.line([(px - h * 0.17, FL - h * 0.8), (px - h * 0.24, FL - h * 0.3)], Y, 0.8); c.circ(px - h * 0.05, FL - h * 0.9, h * 0.06, OR)
lantern(c, CX1 - 16, FL - 34, 1.2, glow=DR)
c.line([(CX1 - 16, FL - 47), (CX1 - 20, FL - 52)], ICE, 0.6)
person(c, 120, FL, 20, K, arm=0)
for px, h, coat in ((6, 30, K), (-3, 24, B)): person(c, px + 10, GL - 2, h, coat, hat=R)
c.line([(0, GL + 1), (26, GL + 1)], Y, 1.6)
# on top: a wind-bent thorn, sheep, hoar
tx = 300; ty = dome(tx)
tr = smooth([(tx, ty), (tx + 3, ty - 16), (tx + 12, ty - 28), (tx + 30, ty - 36)], 6); c.taper(tr, 4, 1.2, K)
for q in tr[6::2]:
    for k in range(4): a = rnd.uniform(-0.7, 0.3); c.line([q, (q[0] + 22 * math.cos(a), q[1] + 22 * math.sin(a))], K, 0.7)
for sx in (150, 172, 214):
    sy = dome(sx) - 7; c.ell(sx, sy, 8, 5, 0, WH, K, 0.7); c.circ(sx - 8, sy - 1, 2.8, K)
    for u in (-4, 4): c.line([(sx + u, sy + 4), (sx + u, sy + 8)], K, 1.0)
# ---- plate below: the plan, drawn in white on the dark ground
PY = 508
c.poly([(14, 432), (386, 432), (386, 590), (14, 590)], K, WH, 1.0); c.line([(18, 436), (382, 436), (382, 586), (18, 586), (18, 436)], OR, 0.5)
c.text(26, 448, "PLAN", 11, WH, F, "lm"); c.text(374, 448, "SECTION ABOVE", 9.5, OR, F, "rm")
c.ell(222, PY, 148, 64, 0, DR, WH, 0.8)
for k in range(44): a = 2 * math.pi * k / 44; c.ell(222 + 148 * math.cos(a), PY + 64 * math.sin(a), 4.2, 2.6, a + 1.57, GREY, K, 0.4)
for k in range(1, 5): c.ell(222, PY, 148 * (1 - k * 0.17), 64 * (1 - k * 0.17), 0, DR, R, 0.5)
c.poly([(74, PY - 4), (212, PY - 4), (212, PY + 4), (74, PY + 4)], K, WH, 0.8)
c.poly([(212, PY - 20), (262, PY - 20), (262, PY + 20), (212, PY + 20)], K, WH, 0.8)
for (ax, ay, w, h) in ((262, PY - 7, 24, 14), (228, PY - 38, 18, 18), (228, PY + 20, 18, 18)): c.poly([(ax, ay), (ax + w, ay), (ax + w, ay + h), (ax, ay + h)], K, WH, 0.8)
for x in range(78, 212, 9):
    for sg in (-1, 1): c.poly([(x, PY + sg * 4), (x + 7, PY + sg * 4), (x + 7, PY + sg * 8), (x, PY + sg * 8)], GREY, K, 0.4)
c.poly([(20, PY - 5), (74, PY - 3), (262, PY - 2.5), (286, PY - 2), (286, PY + 2), (262, PY + 2.5), (74, PY + 3), (20, PY + 5)], Y)
c.circ(30, PY, 7, OR, Y, 1.2)
for k in range(8): a = k * math.pi / 4; c.line([(30 + 9 * math.cos(a), PY + 9 * math.sin(a)), (30 + 13 * math.cos(a), PY + 13 * math.sin(a))], Y, 0.9)
c.line([(340, 566), (340, 546)], WH, 0.9); c.poly([(337, 549), (340, 541), (343, 549)], WH); c.text(350, 558, "N", 10, WH, F)   # the passage looks south-west
c.line([(40, 574), (100, 574)], WH, 1.0)
for x in (40, 70, 100): c.line([(x, 571), (x, 577)], WH, 1.0)
c.text(126, 574, "10 m", 9.5, WH, F)
c.save()

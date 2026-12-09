"""Evening: an old wooden wreck going back to the sea, and the octopus who has taken the lease."""
import math, random
from common import *
random.seed(294)
OR = mix(Y, R, 0.5); DR = mix(R, K, 0.45); PINK = mix(R, WH, 0.5); ICE = mix(B, WH, 0.6); DIM = mix(B, K, 0.35)
WOOD = mix(OR, K, 0.62); LWOOD = mix(OR, K, 0.35); TEAL = mix(G, B, 0.5)
c = C(vgrad([(0, B), (0.3, B), (0.62, mix(B, K, .6)), (0.8, K), (1, K)]))
for k in range(9):                                                                     # last light from above
    x0 = 30 + k * 44
    c.poly([(x0, 0), (x0 + 12, 0), (x0 - 50, 260), (x0 - 56, 260)], mix(B, WH, .22))
for _ in range(220): c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([.4, .5, .8]), random.choice([ICE, WH, DIM]))
# seabed
c.poly(smooth([(0, 520), (80, 506), (180, 524), (290, 510), (400, 522)], 6) + [(400, 600), (0, 600)], K)
for k in range(46):
    y = 514 + k * 2; x0 = random.uniform(-20, 380)
    c.line([(x0 + t * 8, y + 2 * math.sin(t * .9 + k)) for t in range(random.randint(4, 12))], DIM if k % 3 else B, 0.6)
# ---- the wreck: mast and yard, then ribs, then what planking is left
def timber(pts, w0, w1, col=WOOD, hi=LWOOD):
    c.taper(pts, w0 + 1.6, w1 + 1.6, K); c.taper(pts, w0, w1, col)
    c.taper([(p[0] - w0 * .22, p[1] - w0 * .12) for p in pts], w0 * .28, w1 * .28, hi)
mast = [(130 - 62 * t - 10 * t * t, 470 - 440 * t) for t in [i / 20 for i in range(21)]]
timber(mast, 11, 6)
timber([(22, 150), (70, 132), (136, 112)], 5, 4)
for k in range(5): c.line([(mast[9][0] - 4, mast[9][1]), (mast[9][0] + 4 + k * 0, mast[9][1])], K, 0.5)
c.poly([(mast[14][0] - 15, mast[14][1] - 4), (mast[14][0] + 13, mast[14][1] - 10), (mast[14][0] + 10, mast[14][1] + 6), (mast[14][0] - 12, mast[14][1] + 10)], WOOD, K, 0.7)   # top
for p0, p1, sag in (((70, 132), (8, 260), 14), ((136, 112), (200, 380), 26), ((64, 40), (300, 372), 40), ((22, 150), (0, 210), 6)):                 # slack rigging, weeded
    pts = [(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t + sag * math.sin(math.pi * t)) for t in [i / 30 for i in range(31)]]
    c.line(pts, ICE, 0.5)
    for p in pts[3:-2:3]: c.taper([(p[0], p[1]), (p[0] + random.uniform(-2, 2), p[1] + random.uniform(5, 16))], 1.2, .4, random.choice([G, TEAL, mix(G, K, .4)]))
for k in range(6):                                                                     # a rag of sail
    c.line(smooth([(30 + k * 8, 148 - k * 3), (28 + k * 8 + 4 * math.sin(k), 176), (34 + k * 7, 196 + 6 * math.sin(k * 2))], 4), ICE if k % 2 else WH, 0.8)
keel = [(-10, 512), (120, 520), (260, 516), (350, 496), (396, 440)]
for i in range(8):                                                                     # far-side ribs
    x = 20 + i * 26; h = 120 + 30 * math.sin(i * .35) - (i > 11) * (i - 11) * 22
    rib = smooth([(x, 514), (x + 10, 514 - h * .5), (x + 2, 514 - h)], 6)
    c.taper(rib, 5.5, 3.5, K); c.taper(rib, 4, 2.2, B)
stem = smooth([(340, 506), (380, 470), (398, 400), (392, 330)], 6)
timber(stem, 12, 7)
plank = smooth([(210, 520), (240, 440), (300, 400), (392, 370)], 6)
c.poly(plank + [(400, 380), (398, 440), (350, 500), (260, 520)], WOOD, K, 0.7)
for k in range(1, 7):
    f = k / 7
    c.line(smooth([(214 + 46 * f, 520 - 6 * f), (244 + 40 * f, 444 + 30 * f), (304 + 30 * f, 404 + 36 * f), (394, 374 + 60 * f)], 5), K, 0.6)
    c.line(smooth([(216 + 46 * f, 519 - 6 * f), (246 + 40 * f, 443 + 30 * f), (306 + 30 * f, 403 + 36 * f), (394, 373 + 60 * f)], 5), LWOOD, 0.4)
for px, py in ((300, 440), (350, 420)):                                                # ports; someone lives in one
    c.circ(px, py, 9, OR, K, 0.7); c.circ(px, py, 6.2, K); [c.circ(px + 7.6 * math.cos(a), py + 7.6 * math.sin(a), .8, K) for a in (0, 1.05, 2.1, 3.14, 4.19, 5.24)]
c.circ(302, 441, 3.4, G, K, 0.4); c.circ(303, 440, 1, WH); c.circ(303.3, 440, .5, K)
timber(keel, 9, 8)
for i in range(9):                                                                     # near ribs, broken off at all heights
    x = 6 + i * 26; h = [150, 96, 176, 120, 60, 150, 100, 130, 60][i]
    rib = smooth([(x, 516), (x - 12, 516 - h * .45), (x - 4, 516 - h * .8), (x + 8, 516 - h)], 6)
    timber(rib, 10, 6.5)
    c.poly([(rib[-1][0] - 3, rib[-1][1]), (rib[-1][0], rib[-1][1] - 6), (rib[-1][0] + 1.5, rib[-1][1] - 1), (rib[-1][0] + 3.5, rib[-1][1] - 4), (rib[-1][0] + 3, rib[-1][1] + 2)], WOOD, K, 0.5)
    for _ in range(8):                                                                 # growth on the timbers
        p = random.choice(rib); kind = random.random()
        if kind < .4: c.circ(p[0] + random.uniform(-3, 3), p[1], random.uniform(1.5, 3), random.choice([Y, PINK, WH, OR]), K, 0.3)
        else: c.taper([p, (p[0] + random.uniform(-5, 5), p[1] - random.uniform(6, 14))], 1.4, .5, random.choice([G, TEAL]))
timber([(-4, 440), (120, 446), (236, 438)], 6, 6)                                      # a stringer still holding
def fan(x, y, a, L, d, col):
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    c.line([(x, y), (x2, y2)], K, 0.5 + d * .45); c.line([(x, y), (x2, y2)], col, 0.3 + d * .3)
    if d:
        for da in (-.38, 0.02, .4): fan(x2, y2, a + da + random.uniform(-.08, .08), L * .72, d - 1, col)
fan(40, 520, -1.5, 30, 4, R); fan(372, 372, -1.9, 22, 3, OR); fan(96, 446, -1.6, 16, 3, PINK)
for ax, ay in ((150, 444), (164, 442), (22, 440), (206, 438)):                           # plumose anemones on the stringer
    c.rect(ax - 2.5, ay - 12, ax + 2.5, ay, WH, K, 0.4)
    for k in range(12): c.line([(ax, ay - 12), (ax + 8 * math.cos(math.pi + k * .285), ay - 12 + 7 * math.sin(math.pi + k * .285))], WH, 0.6)
# anchor, chain, chest
ax, ay = 70, 556
c.line([(ax, ay - 40), (ax + 10, ay + 14)], K, 6); c.line([(ax, ay - 40), (ax + 10, ay + 14)], ICE, 3.4)
arc = [(ax + 10 + 26 * math.cos(a), ay - 8 + 24 * math.sin(a)) for a in [0.1 + i * .1 for i in range(29)]]
c.line(arc, K, 6); c.line(arc, ICE, 3.4)
for p, sg in ((arc[0], 1), (arc[-1], -1)): c.poly([(p[0] - 6, p[1] - 2), (p[0] + 6, p[1] - 2), (p[0] + sg * 2, p[1] - 14)], ICE, K, 0.6)
c.line([(ax - 14, ay - 34), (ax + 13, ay - 40)], K, 5); c.line([(ax - 14, ay - 34), (ax + 13, ay - 40)], ICE, 2.6); c.circ(ax - 1, ay - 44, 4.5, None, ICE, 1.6)
for k in range(16):
    lx, ly = ax - 4 - k * 5.5, ay - 46 + 34 * (1 - math.exp(-k * .25)) + 30 * (k / 15) ** 2
    c.ell(lx, ly, 3.6, 2.2, .6 if k % 2 else -.5, None, ICE, 1.1, 12)
cx, cy = 324, 556
c.poly([(cx - 28, cy - 8), (cx + 28, cy - 8), (cx + 26, cy + 20), (cx - 26, cy + 20)], WOOD, K, 0.7)
c.poly(smooth([(cx - 28, cy - 8), (cx - 22, cy - 40), (cx + 22, cy - 46), (cx + 34, cy - 20)], 5), LWOOD, K, 0.7)
for x in (cx - 16, cx, cx + 16): c.line([(x, cy - 8), (x, cy + 20)], Y, 1.6)
c.rect(cx - 4, cy - 4, cx + 4, cy + 5, Y, K, 0.5)
for k in range(40):
    px, py = cx + random.gauss(0, 13), cy - 9 - abs(random.gauss(0, 4)); c.ell(px, py, 2.6, 1.5, 0, Y, K, 0.35)
for k in range(9): c.ell(cx - 40 + k * 3 + random.uniform(-6, 6), cy + 22 + random.uniform(-3, 5), 2.6, 1.3, 0, Y, K, 0.35)
c.star(238, 566, 13, 0.4, OR, K, WH)
# ---- the octopus
ox, oy = 214, 300
def arm(a, L, bend, curl, w0, order):
    x, y = ox + 20 * math.cos(a), oy + 26 + 14 * math.sin(a); th = a; pts = [(x, y)]; n = 70
    for i in range(n):
        t = i / n
        th += (bend + curl * t ** 3 * 7) / n * 3
        x += L / n * math.cos(th); y += L / n * math.sin(th); pts.append((x, y))
    c.taper(pts, w0 + 2, 2.4, K); c.taper(pts, w0, 1.2, DR)
    nrm = lambda i: (-(pts[min(n, i + 1)][1] - pts[max(0, i - 1)][1]), pts[min(n, i + 1)][0] - pts[max(0, i - 1)][0])
    off = []
    for i, p in enumerate(pts):
        nx, ny = nrm(i); d = math.hypot(nx, ny) or 1; w = w0 * (1 - i / n)
        off.append((p[0] - nx / d * w * .16 * order, p[1] - ny / d * w * .16 * order))
    c.taper(off, w0 * .7, .8, R)
    for i in range(3, n, 2):                                                           # suckers down the pale side
        nx, ny = nrm(i); d = math.hypot(nx, ny) or 1; w = w0 * (1 - i / n) + 1.2
        sx_, sy_ = pts[i][0] + nx / d * w * .36 * order, pts[i][1] + ny / d * w * .36 * order
        c.circ(sx_, sy_, max(.7, w * .17), PINK, K, 0.3)
        if w > 7: c.circ(sx_, sy_, w * .06, DR)
    for i in range(4, n - 10, 3):
        nx, ny = nrm(i); d = math.hypot(nx, ny) or 1; w = w0 * (1 - i / n)
        c.circ(pts[i][0] - nx / d * w * .22 * order + random.uniform(-1, 1), pts[i][1] - ny / d * w * .22 * order, .8, OR)
ARMS = [(-0.5, 170, -0.5, 1.6, 15, 1), (3.5, 170, 0.6, -1.7, 15, -1), (0.1, 190, 0.3, 1.3, 17, 1), (3.0, 180, -0.35, -1.4, 17, -1),
        (0.7, 210, 0.2, -1.5, 19, -1), (2.4, 200, -0.25, 1.6, 19, 1), (1.2, 230, 0.35, 1.2, 21, 1), (1.85, 220, -0.3, -1.3, 21, -1)]
for a_ in ARMS: arm(*a_)
web = smooth([(ox - 44, oy + 6), (ox - 40, oy + 40), (ox - 14, oy + 54), (ox + 16, oy + 54), (ox + 42, oy + 38), (ox + 44, oy + 6)], 5)
c.poly(web, R, K, 0.8)
mant = smooth([(ox - 30, oy + 8), (ox - 56, oy - 40), (ox - 52, oy - 96), (ox - 16, oy - 132), (ox + 30, oy - 124), (ox + 58, oy - 80), (ox + 52, oy - 30), (ox + 30, oy + 8)], 7)
c.poly(mant, DR, K, 0.9)
c.poly([(ox + (p[0] - ox) * .88 - 5, oy - 60 + (p[1] - oy + 60) * .88 - 4) for p in mant], R)
c.poly([(ox + (p[0] - ox) * .42 - 18, oy - 86 + (p[1] - oy + 60) * .36) for p in mant], mix(R, Y, .3))
for _ in range(150):
    a = random.uniform(0, 6.3); r = random.uniform(0, 1) ** .6
    px, py = ox + 2 + 46 * r * math.cos(a), oy - 62 + 62 * r * math.sin(a)
    c.circ(px, py, random.uniform(.8, 2.2), random.choice([OR, OR, PINK, DR, Y]), None)
for k in range(5): c.line(smooth([(ox - 40 + k * 4, oy - 20 - k * 3), (ox - 30 + k * 7, oy - 10 - k * 2), (ox - 14 + k * 9, oy - 6 - k)], 3), DR, 0.6)
for sg in (-1, 1):                                                                     # eyes on their turrets
    ex, ey = ox + sg * 27, oy + 6
    c.circ(ex, ey, 12.5, R, K, 0.8); c.circ(ex, ey, 8.5, Y, K, 0.6); c.rect(ex - 6.5, ey - 1.8, ex + 6.5, ey + 1.8, K); c.circ(ex - 3, ey - 4, 1.4, WH)
    c.line(smooth([(ex - 11, ey - 9), (ex, ey - 14), (ex + 11, ey - 9)], 4), DR, 1.4)
c.ell(ox + 52, oy + 22, 7, 5, .4, DR, K, 0.6); c.ell(ox + 53, oy + 22, 3.6, 2.4, .4, K)   # siphon
# small fry sheltering in the ribs
for k in range(40):
    x, y = 14 + (k * 47) % 190, 456 + (k * 31) % 50
    c.fish(x, y, 11, (0 if k % 5 else math.pi) + .15 * math.sin(k), WH if k % 3 else ICE, ICE, K, 0.2, eye=False)
c.fish(338, 250, 40, math.pi + .15, Y, Y, K, 0.34, stripes=4, scol=K, tail=0.2); c.fish(60, 330, 34, 0.1, ICE, WH, K, 0.3, stripes=0, tail=0.24, belly=WH)
c.fish(356, 150, 24, math.pi - .1, ICE, WH, K, 0.3, tail=0.24); c.fish(310, 120, 20, math.pi - .2, ICE, WH, K, 0.3, tail=0.24)
for bx in (268, 46):
    for k in range(8): c.circ(bx + 5 * math.sin(k * 1.7), 200 - k * 26, 1.3 + (k % 3) * .7, None, WH, 0.5)
c.save()

"""Midday: a rock pool seen from straight above at low water, noon sun netting the sand."""
import math, random
from common import *
random.seed(292)
OR = mix(Y, R, 0.5); DR = mix(R, K, 0.35); ROCK = mix(B, K, 0.62); ROCK2 = mix(B, K, 0.4); OL = mix(Y, G, 0.45); DOL = mix(OL, K, 0.5)
ICE = mix(B, WH, 0.6); PINK = mix(R, WH, 0.5); SAND = mix(Y, R, 0.14); DG = mix(G, K, 0.4); LG = mix(G, Y, 0.45)
c = C(ROCK)
def pool_r(a): return 1 + 0.10 * math.sin(3 * a + 1) + 0.07 * math.sin(5 * a + 2.2) + 0.04 * math.sin(9 * a)
def edge(k=1.0, n=140): return [(200 + 190 * k * pool_r(a) * math.cos(a), 304 + 288 * k * pool_r(a) * math.sin(a)) for a in [2 * math.pi * i / n for i in range(n)]]
def inside(x, y, k=1.0):
    a = math.atan2((y - 304) / 288, (x - 200) / 190); return math.hypot((x - 200) / 190, (y - 304) / 288) < k * pool_r(a)
# rock texture: strata cracks
for k in range(70):
    x, y = random.uniform(-20, 400), random.uniform(0, 600); a = random.uniform(-.5, .1)
    pts = [(x + t * math.cos(a) * 7 + random.uniform(-1, 1), y + t * math.sin(a) * 7 + random.uniform(-1, 1)) for t in range(random.randint(4, 12))]
    c.line(pts, random.choice([K, K, ROCK2, B]), random.choice([.5, .8, 1.2]))
# the pool: wet rim, shallows, sand
c.poly(edge(1.04), K); c.poly(edge(1.0), mix(G, B, .5), K, 0.6); c.poly(edge(0.94), mix(Y, G, .25)); c.poly(edge(0.88), Y)
# caustics: a wobbling net of light
for k in range(13):
    for fam in (0, 1):
        pts = []
        for i in range(81):
            t = i / 80 * 640 - 20
            o = k * 48 - 60 + 15 * math.sin(t * .034 + k * 1.7 + fam) + 8 * math.sin(t * .09 + k)
            p = (o, t) if fam == 0 else (t * .68, o * 1.25 + 9 * math.sin(t * .05 + k * 2))
            pts.append(p if inside(p[0], p[1], .87) else None)
        seg = []
        for p in pts + [None]:
            if p: seg.append(p)
            else:
                if len(seg) > 1: c.line(seg, WH, 1.1)
                seg = []
for _ in range(900):                                                                   # sand grains and shell grit
    x, y = random.uniform(30, 370), random.uniform(40, 570)
    if inside(x, y, .9): c.circ(x, y, random.choice([.4, .5, .7]), random.choice([SAND, OR, WH, DOL]))
for _ in range(30):                                                                    # pebbles with shadows
    x, y = random.uniform(40, 360), random.uniform(60, 550)
    if not inside(x, y, .8): continue
    r = random.uniform(3, 7.5); a = random.uniform(0, 3)
    c.ell(x + 1.5, y + 2, r, r * .7, a, DOL); c.ell(x, y, r, r * .7, a, random.choice([WH, ICE, ROCK2, mix(K, WH, .7), PINK]), K, 0.45)
    c.line([(x - r * .4, y - r * .2), (x + r * .2, y - r * .35)], WH, 0.5)
# rim life: barnacles, limpets, mussels, winkles
def limpet(x, y, r):
    c.ell(x, y, r, r * .85, 0.3, mix(K, WH, .75), K, 0.5)
    for k in range(14): c.line([(x - r * .12, y - r * .1), (x + r * .95 * math.cos(k * .449), y + r * .8 * math.sin(k * .449))], DOL, 0.4)
    c.circ(x - r * .12, y - r * .1, r * .22, WH, K, 0.3)
def mussel(x, y, L, a):
    ca, sa = math.cos(a), math.sin(a)
    pts = [(x + (u * ca - v * sa) * L, y + (u * sa + v * ca) * L) for u, v in ((-.5, 0), (-.2, -.26), (.3, -.3), (.52, -.08), (.45, .2), (0, .22))]
    c.poly(smooth(pts + [pts[0]], 4), K, ICE, 0.5)
    for f in (.35, .6, .82): c.line(smooth([(x + ((-.5 + f * .9) * ca + .2 * f * sa) * L, y + ((-.5 + f * .9) * sa - .2 * f * ca) * L), (x + ((-.3 + f * .8) * ca - .2 * f * sa) * L, y + ((-.3 + f * .8) * sa + .2 * f * ca) * L)], 2), B, 0.6)
n_b = 0
while n_b < 420:
    x, y = random.uniform(0, 400), random.uniform(0, 600)
    if inside(x, y, 1.06): continue
    n_b += 1; q = (math.sin(x * .03) + math.cos(y * .023 + x * .01))
    if q > .7 and random.random() < .8: mussel(x, y, random.uniform(10, 16), random.uniform(0, 6.3))
    elif q < -.5: r = random.uniform(2.2, 4); c.circ(x, y, r, WH, K, 0.5); c.circ(x, y, r * .35, K)                # barnacles
    elif random.random() < .3: limpet(x, y, random.uniform(5, 9))
    elif random.random() < .1: c.circ(x, y, 3, random.choice([Y, OR, DOL]), K, 0.5); c.line([(x - 1.5, y + .5), (x + .5, y - 1.5), (x + 1.6, y)], K, 0.4)   # winkle
# weeds growing in from the rim
def frond(x, y, a, L, col, rib, kind):
    pts = [(x + L * t * math.cos(a + .5 * math.sin(t * 3 + x)), y + L * t * math.sin(a + .5 * math.sin(t * 3 + x))) for t in [i / 12 for i in range(13)]]
    if kind == "wrack":
        c.taper(pts, 5.5, 2.5, K); c.taper(pts, 4.3, 1.6, col); c.line(pts, rib, 0.5)
        for i in range(3, 12, 3):
            for sg in (-1, 1): c.circ(pts[i][0] + sg * 2.6 * math.sin(a), pts[i][1] - sg * 2.6 * math.cos(a), 1.7, OL, K, 0.35)
        if L > 28:
            for da in (-.6, .6): frond(pts[-1][0], pts[-1][1], a + da, L * .55, col, rib, kind)
    else:                                                                              # ruffled lettuce / dulse
        up = [(p[0] - (5 + 3 * math.sin(i * 2.1)) * math.sin(a) * math.sin(math.pi * i / 12) ** .5, p[1] + (5 + 3 * math.sin(i * 2.1)) * math.cos(a) * math.sin(math.pi * i / 12) ** .5) for i, p in enumerate(pts)]
        dn = [(p[0] + (5 + 3 * math.cos(i * 2.7)) * math.sin(a) * math.sin(math.pi * i / 12) ** .5, p[1] - (5 + 3 * math.cos(i * 2.7)) * math.cos(a) * math.sin(math.pi * i / 12) ** .5) for i, p in enumerate(pts)]
        c.poly(up + dn[::-1], col, K, 0.5); c.line(pts[1:-1], rib, 0.5)
for k in range(30):
    a = k * 2 * math.pi / 30 + random.uniform(-.08, .08); r = pool_r(a) * 1.0
    x, y = 200 + 190 * r * math.cos(a), 304 + 288 * r * math.sin(a)
    kind = ("wrack", "lettuce", "dulse")[k % 3]
    for j in range(3):
        frond(x, y, a + math.pi + random.uniform(-.7, .7), random.uniform(42, 74), {"wrack": DOL, "lettuce": G, "dulse": DR}[kind], {"wrack": OL, "lettuce": LG, "dulse": R}[kind], kind)
# anemones
def anemone(x, y, r, col, tip, n=30, shut=False):
    c.circ(x + 2, y + 3, r * 1.25, DOL)
    if shut: c.circ(x, y, r, col, K, 0.6); c.circ(x, y, r * .25, K); [c.line([(x + r * .3 * math.cos(k), y + r * .3 * math.sin(k)), (x + r * .9 * math.cos(k), y + r * .9 * math.sin(k))], DR, 0.4) for k in range(7)]; return
    for ring, (rr, m) in enumerate(((1.75, n), (1.4, n - 6), (1.05, n - 12))):
        for k in range(m):
            a = 2 * math.pi * k / m + ring * .1; bend = .25 * math.sin(k * 1.7 + ring)
            pts = [(x + r * .5 * math.cos(a), y + r * .5 * math.sin(a)), (x + r * rr * .8 * math.cos(a + bend * .5), y + r * rr * .8 * math.sin(a + bend * .5)), (x + r * rr * math.cos(a + bend), y + r * rr * math.sin(a + bend))]
            c.taper(pts, r * .2 + .9, r * .08 + .8, K); c.taper(pts, r * .2, r * .08, col); c.circ(pts[-1][0], pts[-1][1], r * .07 + .3, tip)
    c.circ(x, y, r * .55, col, K, 0.5); c.ell(x, y, r * .22, r * .07, .4, K)
    for k in range(10): c.circ(x + r * .4 * math.cos(k * .628), y + r * .4 * math.sin(k * .628), .6, tip)
anemone(120, 170, 15, R, B, 30); anemone(290, 420, 17, G, mix(R, WH, .4), 34); anemone(256, 130, 11, R, B, 26); anemone(96, 430, 12, mix(R, WH, .35), WH, 28)
anemone(318, 216, 8, DR, K, shut=True); anemone(74, 300, 7, DR, K, shut=True)
# starfish, brittle star, urchin
c.circ(204, 474, 3, DOL); c.star(206, 470, 40, 0.4, OR, K, WH)
c.star(150, 252, 22, 1.1, mix(R, B, .45), K, PINK); c.star(318, 318, 9, 0.2, R, K, WH)
bx, by = 250, 236
for k in range(5):
    a = k * 1.2566 + .3
    arm = smooth([(bx, by), (bx + 14 * math.cos(a), by + 14 * math.sin(a)), (bx + 26 * math.cos(a + .35), by + 26 * math.sin(a + .35)), (bx + 36 * math.cos(a + .1), by + 36 * math.sin(a + .1))], 5)
    c.taper(arm, 2.8, 1.2, K); c.taper(arm, 1.6, .5, ICE)
    for p in arm[::3]: c.line([(p[0] - 1.5, p[1]), (p[0] + 1.5, p[1])], K, 0.35)
c.circ(bx, by, 5.5, ICE, K, 0.6); c.star(bx, by, 4, .3, B, None, B)
# crabs
def crab(x, y, s, ang, col, dark):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    c.ell(x + 2, y + 3, 15 * s, 10 * s, ang, DOL)
    for sg in (-1, 1):
        for j in range(4):
            leg = [P(sg * 10, -2 + j * 3.5), P(sg * (20 + j), -6 + j * 6), P(sg * (25 - j), 2 + j * 8)]
            c.taper(leg, 2.6 * s, 1.4 * s, K); c.taper(leg, 1.5 * s, .6 * s, col)
        arm = [P(sg * 9, -6), P(sg * 17, -14), P(sg * 10, -21)]
        c.taper(arm, 5 * s, 4.4 * s, K); c.taper(arm, 3.6 * s, 3 * s, col)
        c.poly([P(sg * 13, -19), P(sg * 6, -28), P(sg * 4, -22), P(sg * 8, -18)], col, K, 0.5); c.line([P(sg * 9, -21), P(sg * 5, -25)], K, 0.5)
        c.line([P(sg * 3.5, -8), P(sg * 4, -12)], K, 0.8); c.circ(*P(sg * 4, -12.5), 1.1 * s, K)
    shell = smooth([P(-14, -3), P(-10, -9), P(0, -10.5), P(10, -9), P(14, -3), P(10, 6), P(0, 9), P(-10, 6), P(-14, -3)], 5)
    c.poly(shell, col, K, 0.6)
    for u, v in ((-6, -3), (6, -3), (0, 1), (-4, 4), (4, 4), (0, -6)): c.circ(*P(u, v), 1.3 * s, dark)
    c.line(smooth([P(-7, 1), P(0, -2), P(7, 1)], 4), dark, 0.5)
crab(196, 330, 1.5, 0.5, DG, K); crab(110, 520, .9, 2.2, R, DR); crab(330, 120, .8, -1.2, mix(G, K, .2), K)
# hermit, blennies, prawns
hx, hy = 150, 372
c.circ(hx + 2, hy + 3, 10, DOL)
sp = [(hx + (1 + 8 * t) * math.cos(t * 11), hy + (1 + 8 * t) * math.sin(t * 11)) for t in [i / 60 for i in range(61)]]
c.circ(hx, hy, 9.5, mix(Y, WH, .5), K, 0.6); c.line(sp, DR, 1.0)
for a in (-.3, .1, .5): c.taper([(hx + 8, hy + 4), (hx + 15 * math.cos(a) + 6, hy + 15 * math.sin(a) + 6)], 2, 1, R)
for fx, fy, fa in ((236, 300, 2.6), (140, 106, .4), (260, 520, 3.5), (310, 486, 1.0)):
    c.ell(fx + 2, fy + 5, 18, 4.5, fa, DOL)
    c.fish(fx, fy, 42, fa, OL, DG, K, 0.14, stripes=5, scol=K, tail=0.18, eye=False)
    for sg in (-1, 1): c.circ(fx + 15 * math.cos(fa) - sg * 3 * math.sin(fa), fy + 15 * math.sin(fa) + sg * 3 * math.cos(fa), 1.5, WH, K, 0.3)
for k in range(9):
    x, y = (170 + k * 23 + 14 * math.sin(k * 3)) % 240 + 80, 200 + (k * 97) % 300; a = k * 1.9
    if inside(x, y, .8):
        pr = smooth([(x, y), (x + 7 * math.cos(a), y + 7 * math.sin(a)), (x + 12 * math.cos(a + .5), y + 12 * math.sin(a + .5))], 4)
        c.taper(pr, 2.4, 1, DOL); c.taper(pr, 1.4, .5, WH)
        for sg in (-.4, .4): c.line([pr[0], (x - 9 * math.cos(a + sg), y - 9 * math.sin(a + sg))], K, 0.35)
for _ in range(40):                                                                    # sparkle on the skin of the water
    x, y = random.uniform(40, 360), random.uniform(60, 550)
    if inside(x, y, .85): c.line([(x - 2, y), (x + 2, y)], WH, 0.6); c.line([(x, y - 2), (x, y + 2)], WH, 0.6)
c.save()

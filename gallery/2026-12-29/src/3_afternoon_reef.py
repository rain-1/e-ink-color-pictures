"""Afternoon: a reef wall in clear blue water, every tenant at home — a turtle crossing over the top."""
import math, random
from common import *
random.seed(293)
OR = mix(Y, R, 0.5); DB = mix(B, K, 0.5); ICE = mix(B, WH, 0.6); PINK = mix(R, WH, 0.5); PUR = mix(R, B, 0.5); DG = mix(G, K, 0.45)
LG = mix(G, Y, 0.45); CREAM = mix(Y, WH, 0.6); TEAL = mix(G, B, 0.5); DR = mix(R, K, 0.4)
c = C(B)
# sun on the surface, far away
for k in range(26):
    a = math.pi * (0.2 + 0.6 * k / 25)
    c.poly([(300, -30), (300 + 520 * math.cos(a - .012), -30 + 520 * math.sin(a - .012)), (300 + 520 * math.cos(a + .012), -30 + 520 * math.sin(a + .012))], mix(B, WH, .28))
for _ in range(120):
    x, y = random.uniform(0, 400), random.uniform(0, 40) ** 1.0
    c.line([(x, y), (x + random.uniform(6, 22), y)], ICE if y > 14 else WH, 0.7)
# distance: a shark, a far bommie, a ball of fusiliers
sx, sy = 96, 92
c.poly(smooth([(sx - 52, sy + 2), (sx - 20, sy - 7), (sx + 20, sy - 8), (sx + 50, sy), (sx + 20, sy + 7), (sx - 20, sy + 5), (sx - 52, sy + 2)], 6), DB)
c.poly([(sx - 2, sy - 7), (sx - 12, sy - 24), (sx - 18, sy - 6)], DB); c.poly([(sx - 50, sy + 2), (sx - 70, sy - 14), (sx - 60, sy + 2), (sx - 66, sy + 12)], DB)
c.poly([(sx + 8, sy + 5), (sx - 2, sy + 18), (sx - 6, sy + 5)], DB); c.line([(sx + 30, sy - 1), (sx + 30, sy + 4)], B, 0.5); c.line([(sx + 27, sy - 1), (sx + 27, sy + 4)], B, 0.5)
bom = smooth([(-10, 420), (10, 270), (60, 236), (110, 262), (140, 420)], 6); c.poly(bom, K)
for _ in range(900):
    x, y = random.uniform(0, 140), random.uniform(236, 420); c.circ(x, y, random.uniform(.8, 2), B)
c.poly([(0, 0)] + [(-10, 420)] + bom + [(140, 420), (400, 420), (400, 0)], B) if False else None
for k in range(70):
    a = k * 2.4; r = 5 + 3.2 * math.sqrt(k) * 1.6
    c.fish(300 + r * math.cos(a) * 1.5, 150 + r * math.sin(a) * .7, 10, math.pi + .2 * math.sin(k), ICE if k % 4 else Y, Y, DB, 0.2, eye=False)
# ---- the turtle
tx, ty, ta = 176, 214, -0.32
ca, sa = math.cos(ta), math.sin(ta)
T = lambda u, v: (tx + u * ca - v * sa, ty + u * sa + v * ca)
for pts in ([(34, -18), (66, -50), (88, -58), (80, -40), (50, -14)], [(30, 20), (56, 44), (70, 60), (52, 56), (28, 30)], [(-40, -14), (-62, -30), (-70, -22), (-48, -6)], [(-40, 16), (-64, 26), (-66, 36), (-44, 24)]):
    f = smooth([T(*p) for p in pts] + [T(*pts[0])], 5); c.poly(f, DG, K, 0.6)
    for k in range(14): p = f[(k * 3) % len(f)]; q = T(pts[1][0] * .7, pts[1][1] * .7); c.circ((p[0] + q[0]) / 2 + random.uniform(-3, 3), (p[1] + q[1]) / 2 + random.uniform(-3, 3), 1.6, LG)
neck = smooth([T(44, -8), T(62, -9), T(74, -6), T(78, 2), T(72, 9), T(60, 9), T(44, 8)], 5)
c.poly(neck, DG, K, 0.6)
for k in range(9): c.circ(*T(52 + (k % 5) * 5, -4 + (k // 5) * 7), 1.7, LG)
c.circ(*T(70, -3), 2.2, K); c.circ(*T(70.5, -3.5), .7, WH); c.line([T(77, 3), T(71, 5)], K, 0.5)
shell = [T(48 * math.cos(a) * (1 + .06 * math.cos(a)), 33 * math.sin(a)) for a in [2 * math.pi * i / 48 for i in range(48)]]
c.poly(shell, mix(OR, K, .45), K, 0.9)
inner = [T(38 * math.cos(a), 24 * math.sin(a)) for a in [2 * math.pi * i / 48 for i in range(48)]]
c.poly(inner, mix(G, K, .25), K, 0.5)
for k in range(12):                                                                    # marginal scutes
    a = 2 * math.pi * k / 12 + .26; c.line([T(38 * math.cos(a), 24 * math.sin(a)), T(48 * math.cos(a), 33 * math.sin(a))], K, 0.5)
for u in (-22, 0, 22):                                                                 # vertebral and costal scutes
    hexa = [T(u + 11 * math.cos(a), 9 * math.sin(a)) for a in [math.pi / 3 * i for i in range(6)]]
    c.poly(hexa, mix(OR, K, .3), K, 0.5)
    for a in (math.pi / 3, 2 * math.pi / 3, 4 * math.pi / 3, 5 * math.pi / 3): c.line([T(u + 11 * math.cos(a), 9 * math.sin(a)), T(u + 15 * math.cos(a), 22 * math.sin(a))], K, 0.5)
    for r in (.35, .65): c.line([T(u + 11 * r * math.cos(a), 9 * r * math.sin(a)) for a in [math.pi / 3 * i for i in range(7)]], Y, 0.4)
for k in range(30): c.circ(*T(random.uniform(-32, 32), random.choice([-1, 1]) * random.uniform(11, 20)), .8, Y)
c.fish(*T(-10, 46), 26, ta, ICE, DB, K, 0.14, stripes=0, tail=0.2); c.line([T(-18, 46), T(0, 46)], K, 1.2)      # remora
# ---- reef, far to near
def staghorn(x, y, a, L, w, d, col):
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    c.taper([(x, y), (x2, y2)], w + 1.3, w * .7 + 1.3, K); c.taper([(x, y), (x2, y2)], w, w * .7, col)
    if d == 0: c.circ(x2, y2, w * .45, WH); return
    for da in (-.45 + random.uniform(-.15, .15), .4 + random.uniform(-.15, .15)): staghorn(x2, y2, a + da, L * .8, w * .75, d - 1, col)
def fan(x, y, a, L, d, col):
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    c.line([(x, y), (x2, y2)], K, 0.5 + d * .45); c.line([(x, y), (x2, y2)], col, 0.3 + d * .3)
    if d == 0: return
    for da in (-.38, 0.02, .4): fan(x2, y2, a + da + random.uniform(-.08, .08), L * .72, d - 1, col)
def brain(x, y, r, col, groove):
    c.poly([(x + r * math.cos(a), y - r * .8 * math.sin(a)) for a in [math.pi * i / 30 for i in range(31)]], col, K, 0.7)
    for k in range(1, 9):
        rr = r * k / 9
        pts = [(x + rr * math.cos(a) + 2 * math.sin(a * 9 + k), y - rr * .8 * math.sin(a) + 1.6 * math.cos(a * 11 + k * 2)) for a in [math.pi * i / 60 for i in range(2, 59)]]
        c.line(pts, groove, 0.8)
def table(x, y, w, col):
    c.poly([(x - 5, y), (x - 9, y + 40), (x + 9, y + 40), (x + 5, y)], mix(col, K, .4), K, 0.5)
    c.ell(x, y, w, w * .2, -.05, col, K, 0.7)
    for k in range(int(w * 1.6)):
        a = random.uniform(0, 6.3); r = random.uniform(0, .9) ** .5
        px, py = x + w * r * math.cos(a), y + w * .2 * r * math.sin(a)
        c.line([(px, py), (px, py - 3)], K, 1.5); c.line([(px, py), (px, py - 2.6)], WH if k % 3 else col, .8)
def tubes(x, y, n, col, h):
    for k in range(n):
        tx_ = x + (k - n / 2) * 9 + random.uniform(-2, 2); hh = h * random.uniform(.6, 1.1); lean = (k - n / 2) * 1.5
        c.poly([(tx_ - 5, y), (tx_ - 6 + lean, y - hh), (tx_ + 6 + lean, y - hh), (tx_ + 5, y)], col, K, 0.6)
        for j in range(4): c.line([(tx_ - 3 + j * 2, y - 2), (tx_ - 3.6 + j * 2.4 + lean, y - hh + 3)], mix(col, K, .35), 0.4)
        c.ell(tx_ + lean, y - hh, 6, 2.6, 0, K); c.ell(tx_ + lean, y - hh + .4, 4, 1.4, 0, mix(col, K, .6))
base = smooth([(0, 420), (50, 396), (110, 410), (170, 380), (230, 400), (290, 372), (350, 392), (400, 376)], 6)
c.poly(base + [(400, 600), (0, 600)], K)
for _ in range(700):
    x, y = random.uniform(0, 400), random.uniform(380, 600)
    if y < 425 - 40 * math.sin(x * .02) ** 2 and random.random() < .7: continue
    r = random.uniform(1.2, 4); col = random.choice([PUR, B, DR, DG, TEAL, B, R])
    c.circ(x, y, r, col); c.circ(x, y, r * .4, K)
fan(54, 412, -1.5, 46, 4, R); fan(338, 396, -1.65, 50, 4, PUR)
staghorn(120, 420, -1.57, 32, 6.5, 4, CREAM); staghorn(262, 408, -1.5, 30, 6, 4, mix(B, WH, .7)); staghorn(14, 470, -1.4, 26, 5, 3, PINK)
table(190, 384, 56, mix(G, WH, .4)); table(372, 424, 50, PINK)
brain(66, 506, 60, Y, OR); brain(296, 482, 50, LG, G); brain(196, 600, 46, PINK, R); brain(392, 600, 40, OR, DR)
tubes(150, 500, 5, PUR, 66); tubes(366, 530, 4, Y, 70); tubes(226, 468, 4, OR, 48)
fan(16, 580, -1.3, 44, 4, OR); fan(280, 600, -1.6, 40, 4, R)
# anemone with its pair of clownfish
ax, ay = 236, 532
for k in range(70):
    a = math.pi * (1.02 + .96 * ((k * 17) % 70) / 70); L = 22 + 12 * math.sin(k * 2.3)
    pts = smooth([(ax + 18 * math.cos(a), ay), (ax + (18 + L * .6) * math.cos(a) + 3 * math.sin(k), ay + L * .6 * math.sin(a)), (ax + (18 + L) * math.cos(a + .2 * math.sin(k)), ay + L * math.sin(a))], 4)
    c.taper(pts, 3.6, 2.8, K); c.taper(pts, 2.4, 1.8, mix(G, WH, .45) if k % 2 else LG); c.circ(pts[-1][0], pts[-1][1], 1.5, PUR)
for fx, fy, fl, fa in ((228, 500, 26, .15), (254, 518, 18, math.pi - .2)):
    c.fish(fx, fy, fl, fa, OR, OR, K, 0.3, stripes=3, scol=K, tail=0.24); c.fish(fx, fy, fl, fa, None, None, None, 0.3, stripes=3, scol=WH, tail=0, eye=True) if False else None
    for u in (-.2, .05, .27):
        d = .3 * math.sin(math.pi * ((u + .42) / .92) ** .8) ** .8 * .9 * fl; sg = 1 if math.cos(fa) > 0 else -1
        c.line([(fx + sg * u * fl, fy - d), (fx + sg * u * fl, fy + d)], WH, fl * .07)
# giant clam, christmas-tree worms, moray
gx, gy = 316, 566
c.poly(smooth([(gx - 40, gy + 10), (gx - 30, gy - 14), (gx, gy - 20), (gx + 30, gy - 14), (gx + 40, gy + 10), (gx, gy + 22), (gx - 40, gy + 10)], 5), CREAM, K, 0.7)
lip = [(gx - 34 + 68 * t, gy - 2 + 7 * math.sin(t * 19) * math.sin(math.pi * t) ** .5) for t in [i / 60 for i in range(61)]]
c.line(lip, K, 9); c.line(lip, B, 7); c.line(lip, TEAL, 3)
for p in lip[2:-2:3]: c.circ(p[0], p[1] - 2.5, .8, Y)
for wx, wy, col in ((52, 470, R), (64, 464, Y), (88, 474, B), (300, 446, OR), (280, 450, WH), (196, 536, B), (176, 540, Y)):
    for k in range(6): c.line([(wx - (6 - k), wy - k * 2), (wx + (6 - k), wy - k * 2)], K, 1.6); c.line([(wx - (5 - k), wy - k * 2), (wx + (5 - k), wy - k * 2)], col, 0.9)
mx, my = 120, 560
c.ell(mx - 14, my + 6, 16, 11, 0, K)
eel = smooth([(mx - 16, my + 8), (mx - 6, my), (mx + 8, my - 6), (mx + 22, my - 4)], 5)
c.taper(eel, 12, 10, K); c.taper(eel, 10, 8, LG)
for p in eel[::2]: c.circ(p[0] + random.uniform(-3, 3), p[1] + random.uniform(-3, 3), 1.1, DG)
c.circ(mx + 16, my - 7, 1.6, WH, K, 0.4); c.line([(mx + 26, my - 2), (mx + 16, my - 1)], K, 0.9)
c.star(84, 586, 14, 0.5, R, K, WH)
# ---- reef fish, each its own kind
c.fish(60, 330, 46, 0.1, Y, Y, K, 0.42, tail=0.2); c.line([(74, 312), (78, 346)], K, 3.4); c.circ(46, 322, 4, K, WH, 0.6)                    # butterflyfish
c.fish(318, 300, 54, math.pi + .12, B, Y, K, 0.4, tail=0.2)                                                                                 # emperor angel
for k in range(7): c.line([(300 + k * 0, 284 + k * 5), (342, 286 + k * 4.4)], Y, 1.1)
c.fish(140, 318, 40, math.pi - .1, WH, Y, K, 0.5, stripes=2, scol=K, tail=0.16)                                                             # idol, with its streamer
c.line(smooth([(142, 298), (156, 276), (178, 268)], 5), K, 1.5); c.line(smooth([(142, 298), (156, 276), (178, 268)], 5), WH, 0.7); c.rect(121, 314, 127, 320, OR)
c.fish(232, 338, 58, -0.08, TEAL, PINK, K, 0.3, tail=0.22, belly=LG)                                                                        # parrotfish
for k in range(16): c.line(smooth([(214 + (k % 8) * 5, 328 + (k // 8) * 9), (217 + (k % 8) * 5, 332 + (k // 8) * 9), (214 + (k % 8) * 5, 336 + (k // 8) * 9)], 2), PINK, 0.5)
c.poly([(254, 337), (261, 334), (261, 342)], PINK, K, 0.4)
c.fish(370, 356, 34, math.pi, mix(B, WH, .35), Y, K, 0.36, tail=0.2); c.poly([(360, 350), (372, 346), (384, 354), (372, 358)], K)          # tang
c.fish(30, 268, 30, 0.2, R, R, K, 0.3, stripes=0, tail=0.22); [c.line([(20, 262 + j * 4), (40, 264 + j * 4)], WH, 0.6) for j in range(3)]  # squirrelfish
for k in range(26):                                                                                                                       # anthias over the coral heads
    c.fish(20 + (k * 53) % 370, 352 + (k * 29) % 40, 12, (0 if k % 2 else math.pi) + .2 * math.sin(k), OR if k % 3 else PINK, PUR, K, 0.26)
for k in range(8): c.fish(84 + k * 10 + (k % 2) * 4, 330 + (k % 3) * 10 + 60, 12, .1, K, K, K, 0.3, stripes=2, scol=WH)                           # damsels in the staghorn
for bx in (104, 330):
    for k in range(8): c.circ(bx + 5 * math.sin(k * 1.7), 360 - k * 42, 1.3 + (k % 3) * .7, None, WH, 0.5)
c.save()

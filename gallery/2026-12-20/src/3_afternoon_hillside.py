"""Afternoon: a hillside cut open like a schoolroom wall chart — who is asleep, and who is only lying low."""
import math, random
from common import *
rnd = random.Random(412)
BRN = mix(mix(R, Y, 0.45), K, 0.6); TD = mix(R, K, 0.84); OR = mix(Y, R, 0.45); OCH = mix(Y, R, 0.22); ICE = mix(B, WH, 0.62)
GREY = mix(K, WH, 0.6); HAY = mix(Y, WH, 0.35); TOP = mix(mix(R, Y, 0.4), K, 0.72)
def ys(x): return 108 + 0.11 * x + 9 * math.sin(x * 0.021 + 0.6)          # ground surface
def sn(x): return ys(x) - 24 - 5 * math.sin(x * 0.033)                    # snow surface
c = C(Y)
XS = list(range(-5, 411, 5))
# strata: ochre subsoil with drift lines, an orange clay band, bedrock at the bottom
for i in range(46):
    y0 = 150 + i * 9.2
    for x in range(-10, 410, 14):
        xx = x + (i % 3) * 5 + rnd.uniform(-2, 2); yy = y0 + 0.11 * xx + 8 * math.sin(xx * 0.017 + i * 0.05)
        if yy > ys(xx) + 28: c.line([(xx, yy), (xx + rnd.uniform(5, 9), yy + 0.8)], OR if i % 4 else BRN, 0.9)
clay = lambda x: 452 + 0.06 * x + 10 * math.sin(x * 0.014 + 2)
c.poly([(x, clay(x)) for x in XS] + [(x, clay(x) + 34 + 6 * math.sin(x * 0.03)) for x in reversed(XS)], OR)
for x in range(0, 400, 6): c.line([(x, clay(x) + 6 + (x % 18)), (x + 5, clay(x) + 7 + (x % 18))], mix(R, Y, 0.3), 0.8)
rock = lambda x: 512 + 0.05 * x + 7 * math.sin(x * 0.02 + 4)
c.poly([(x, rock(x)) for x in XS] + [(405, 605), (-5, 605)], mix(B, K, 0.6), K, 0.8)
for i in range(5):                                                           # bedding planes and joints
    pts = [(x, rock(x) + 14 + i * 17 + 3 * math.sin(x * 0.05 + i)) for x in XS]; c.line(pts, K, 0.9); c.line([(x, y + 1.3) for x, y in pts], mix(B, WH, 0.25), 0.5)
    for x in range(10 + i * 13, 400, 47): c.line([(x, rock(x) + i * 17), (x + 5, rock(x) + 14 + i * 17)], K, 0.8)
ax, ay = 318, 566                                                            # an ammonite in the limestone
sp = [(ax + (2 + 1.55 * t) * math.cos(t), ay + (2 + 1.55 * t) * math.sin(t)) for t in [i * 0.15 for i in range(96)]]
c.line(sp, WH, 1.4)
for i in range(8, 96, 3):
    t = i * 0.15; c.line([sp[i], (ax + (2 + 1.55 * (t - 6.28)) * math.cos(t), ay + (2 + 1.55 * (t - 6.28)) * math.sin(t)) if t > 6.4 else (ax, ay)], ICE, 0.5)
for _ in range(150):                                                          # stones in the subsoil
    x, y = rnd.uniform(0, 400), rnd.uniform(190, 520)
    if y > ys(x) + 40: c.poly(blob(x, y, rnd.uniform(2, 6.5), rnd.uniform(1.5, 4), rnd, 0.35, 10, rnd.uniform(-.4, .4)), rnd.choice([GREY, WH, mix(B, WH, 0.5)]), K, 0.5)
# topsoil, sky, snow
c.poly([(-5, -5), (405, -5)] + [(x, ys(x)) for x in reversed(XS)], WH)
for i in range(12): c.line([(0, 6 + i * 9), (400, 2 + i * 9)], mix(B, WH, 0.8), 0.6)
far = [(x, 74 + 0.1 * x + 6 * math.sin(x * 0.05) + 3 * math.sin(x * 0.23)) for x in XS]              # far wood
c.poly(far + [(x, ys(x)) for x in reversed(XS)], mix(B, WH, 0.35))
for x in range(0, 400, 7): c.line([(x, far[x // 5][1] + 3), (x + rnd.uniform(-2, 2), far[x // 5][1] - rnd.uniform(5, 15))], mix(B, K, 0.3), 0.7)
c.poly([(x, ys(x)) for x in XS] + [(x, ys(x) + 30 + 5 * math.sin(x * 0.05)) for x in reversed(XS)], TOP)
for _ in range(260):
    x = rnd.uniform(0, 400); y = ys(x) + rnd.uniform(3, 30); c.line([(x, y), (x + rnd.uniform(-3, 3), y + rnd.uniform(1, 4))], rnd.choice([OR, K, Y]), 0.5)
c.poly([(x, sn(x)) for x in XS] + [(x, ys(x)) for x in reversed(XS)], WH)
c.line([(x, sn(x)) for x in XS], B, 0.9)
for i in range(1, 5): c.line([(x, sn(x) + i * (ys(x) - sn(x)) / 5 + math.sin(x * 0.1 + i)) for x in XS], ICE, 0.5)
for _ in range(110): c.circ(rnd.uniform(0, 400), rnd.uniform(0, 110), rnd.choice([0.6, 0.9, 1.2]), rnd.choice([WH, ICE, B]))
# ---- tunnels: dark passage with a lit lower lip
def tunnel(pts, w, n=10):
    p = smooth(pts, n); c.line(p, K, w + 1.6)
    for q in p: c.circ(q[0], q[1], (w + 1.6) / 2, K)
    c.line(p, TD, w)
    for q in p: c.circ(q[0], q[1], w / 2, TD)
    return p
def chamber(x, y, rx, ry, bed=True):
    c.poly(blob(x, y, rx + 1.2, ry + 1.2, rnd, 0.12, 30), K); c.poly(blob(x, y, rx, ry, rnd, 0.1, 30), TD)
    if bed:
        for _ in range(int(rx * 2.2)):
            u = rnd.uniform(-0.85, 0.85); bx = x + u * rx; by = y + ry * (0.9 * math.sqrt(1 - u * u)) - rnd.uniform(0, ry * 0.4)
            a = rnd.uniform(-0.5, 0.5); c.line([(bx - 5 * math.cos(a), by - 5 * math.sin(a)), (bx + 5 * math.cos(a), by + 5 * math.sin(a))], rnd.choice([HAY, Y, OR]), 0.6)
tunnel([(22, ys(22) - 2), (40, 200), (58, 250), (96, 292)], 15); tunnel([(150, 300), (200, 330), (238, 380), (280, 398)], 14)
tunnel([(318, 392), (352, 340), (360, 270), (372, ys(372) - 2)], 14); tunnel([(120, 318), (104, 380), (128, 430)], 12); tunnel([(200, 330), (226, 290), (262, 276)], 10)
chamber(122, 304, 62, 32); chamber(300, 400, 52, 28); chamber(134, 436, 22, 13, False); chamber(272, 272, 18, 11, False)
for _ in range(16): c.circ(134 + rnd.uniform(-14, 14), 443 + rnd.uniform(-3, 4), rnd.uniform(1, 2), BRN)     # latrine pit, kept tidy
for k in range(7): c.ell(262 + k * 3.6, 277 - (k % 2) * 3, 3.4, 1.5, 0.5, mix(R, WH, 0.45), K, 0.3)            # a store of worms
def badger(x, y, s, d):
    P = lambda u, v: (x + d * u * s, y + v * s)
    c.poly(smooth([P(-24, 6), P(-22, -6), P(-8, -12), P(8, -10), P(17, -3), P(19, 6), P(0, 8)], 5), GREY, K, 0.7)
    for i in range(34): u = rnd.uniform(-20, 14); v = rnd.uniform(-8, 5); c.line([P(u, v), P(u - 4, v + 1.5)], rnd.choice([K, WH]), 0.45)
    c.poly([P(-22, 2), P(-29, 5), P(-23, 7)], WH, K, 0.4)
    for u in (-14, 8): c.ell(*P(u, 7), 5 * s, 2.6 * s, 0, K)
    c.poly(smooth([P(12, -6), P(20, -5), P(31, 3), P(30, 6.5), P(16, 7)], 4), WH, K, 0.6)
    c.poly(smooth([P(13, -4), P(21, -2), P(29, 3), P(22, 2.5), P(14, 1)], 4), K)
    c.circ(*P(14, -6.5), 2.4 * s, K); c.circ(*P(14, -6.5), 1.2 * s, WH); c.circ(*P(31, 4.5), 1.6 * s, K); c.line([P(21, 0.4), P(24, 0.9)], WH, 0.6)
badger(100, 312, 1.25, 1); badger(150, 296, 1.05, -1); badger(298, 408, 1.35, -1)
# mole: narrow galleries high in the soil, a hill pushed up under the snow
mp = tunnel([(196, ys(196) + 3), (204, 190), (236, 204), (268, 196), (300, 214), (332, 206)], 6, 8); tunnel([(236, 204), (232, 232), (250, 246)], 6, 8)
c.poly([(182, ys(182)), (196, ys(196) - 11), (210, ys(210))], TOP, K, 0.5)
mx, my = 300, 213
c.ell(mx, my, 9, 4.2, 0.2, K); c.poly([(mx + 7, my - 1), (mx + 15, my + 3), (mx + 7, my + 4)], mix(R, WH, 0.5), K, 0.3)
for v in (-1, 1): c.line([(mx + 4, my + 2), (mx + 9, my + 2 + v * 3.5)], mix(R, WH, 0.5), 1.3)
c.line([(mx - 3, my - 2.5), (mx + 3, my - 3)], ICE, 0.6)
for x in (150, 222, 340, 60): c.line(smooth([(x, ys(x) + 40), (x + 6, ys(x) + 46), (x + 2, ys(x) + 54), (x + 9, ys(x) + 60)]), mix(R, WH, 0.4), 1.3)   # worms
# ---- roots, trees
def root(x, y, a, L, w, depth):
    pts = [(x, y)]
    for i in range(4): a += rnd.uniform(-0.3, 0.3); x += L / 4 * math.cos(a); y += L / 4 * math.sin(a); pts.append((x, y))
    c.taper(pts, w + 1, w * 0.6 + 0.8, K); c.taper(pts, w, w * 0.6, BRN if w > 1.6 else K)
    if depth and w > 0.7:
        for k in range(2): root(x, y, a + rnd.uniform(-0.8, 0.8) * (1 if k else 0.5), L * 0.72, w * 0.62, depth - 1)
def twig(x, y, a, L, w, depth):
    ex, ey = x + L * math.cos(a), y + L * math.sin(a)
    c.taper([(x, y), ((x + ex) / 2 + 2, (y + ey) / 2), (ex, ey)], w, w * 0.65, K)
    if abs(math.cos(a)) > 0.5 and w > 1: c.line([(x, y - w / 2 - 0.5), (ex, ey - w / 2 - 0.5)], WH, 1.2)
    if depth:
        for k in range(rnd.choice([2, 3])): twig(ex, ey, a + rnd.uniform(-0.75, 0.75), L * 0.7, w * 0.62, depth - 1)
OXK = 88
for a in (1.0, 1.5, 2.0, 2.5, 0.55): root(OXK, ys(OXK) + 2, a, 62, 6.5, 4)
c.poly([(OXK - 13, -5), (OXK + 12, -5), (OXK + 14, ys(OXK) - 20), (OXK + 26, ys(OXK) + 4), (OXK - 26, ys(OXK) + 4), (OXK - 15, ys(OXK) - 20)], BRN, K, 0.8)
for i in range(16): u = OXK - 11 + i * 1.5; c.line([(u, 0), (u + rnd.uniform(-2, 2), ys(OXK) - 22), (u * 1.4 - OXK * 0.4, ys(OXK))], K if i % 2 else OR, 0.5)
twig(OXK + 10, 30, -0.35, 40, 5, 4); twig(OXK - 10, 50, 3.6, 36, 4, 3)
for bx in (316, 324, 333): root(bx, ys(bx), 1.3 + (bx - 316) * 0.03, 34, 3, 3); twig(bx, ys(bx) + 2, -1.75 + (bx - 316) * 0.035, 46, 2.6, 4)   # hazel stool
# dormouse: a woven ball at the oak's foot, under the leaf litter
dx, dy = 128, ys(128) - 12
c.circ(dx, dy, 16, HAY, K, 0.7)
for i in range(60):
    a = rnd.uniform(0, 6.28); r = rnd.uniform(8, 15.5)
    c.line([(dx + r * math.cos(a), dy + r * math.sin(a)), (dx + r * math.cos(a + 0.7), dy + r * math.sin(a + 0.7))], rnd.choice([BRN, K, OR, G]), 0.5)
c.circ(dx, dy, 9.4, TD); vole(c, dx, dy, 1.25, 1, fur=mix(Y, R, 0.4), curled=True)
# hedgehog in a heap of leaves at the hazel
hx, hy = 290, ys(290) - 9
for i in range(40): a = rnd.uniform(0, 6.28); c.ell(hx + rnd.uniform(-20, 18), hy + rnd.uniform(-2, 8), 4.5, 2.2, a, rnd.choice([OR, BRN, mix(Y, K, 0.3), R]), K, 0.3)
c.poly(smooth([(hx - 13, hy + 6), (hx - 11, hy - 4), (hx, hy - 9), (hx + 10, hy - 4), (hx + 14, hy + 6)], 5), BRN, K, 0.6)
for i in range(40): u = rnd.uniform(-11, 11); v = rnd.uniform(-7, 4) * (1 - abs(u) / 16); c.line([(hx + u, hy + v), (hx + u * 1.25, hy + v - 3.5)], WH if i % 3 else K, 0.5)
# bulbs waiting in the topsoil, some already through to the snow
for i, x in enumerate(range(146, 262, 13)):
    y = ys(x) + 17 + (i % 3) * 3; h = 20 + (i * 7) % 16
    for k in range(6): c.line([(x, y + 6), (x + (k - 2.5) * 2.2, y + 13 + (k % 2) * 3)], WH, 0.45)
    c.line(smooth([(x, y - 5), (x + 1, y - h * 0.6), (x - 1, y - h)]), G, 1.8); c.line([(x - 1, y - h), (x - 1, y - h + 3)], Y, 1.6)
    c.poly(smooth([(x, y - 7), (x + 4.6, y), (x + 3, y + 6), (x - 3, y + 6), (x - 4.6, y)], 4), WH, K, 0.6); c.line([(x - 2, y - 2), (x - 2.4, y + 3)], OR, 0.7)
# voles: runs along the ground under the snow, a grass nest, one vole out foraging
for x0, x1 in ((214, 284), (336, 372)):
    run = [(x, ys(x) - 5 - 1.5 * math.sin(x * 0.3)) for x in range(x0, x1, 4)]
    c.line(run, B, 9.5); c.line(run, mix(B, WH, 0.78), 8)
vole(c, 246, ys(246) - 6, 0.85, 1); vole(c, 352, ys(352) - 6, 0.8, -1)
for i in range(16): a = rnd.uniform(0, 3.14); c.line([(222 - 6 * math.cos(a), ys(222) - 3 - 4 * math.sin(a)), (222 + 6 * math.cos(a + 1), ys(222) - 3 - 4 * math.sin(a + 1))], rnd.choice([Y, OR, BRN]), 0.6)
# queen bumblebee alone in an old mouse hole
c.poly(blob(52, 330, 9, 6.5, rnd, 0.15, 16), TD, K, 0.6); c.ell(52, 331, 5.2, 3.6, 0, K); c.line([(50, 328), (50, 334.5)], Y, 1.6); c.line([(54.5, 328.5), (54.5, 334)], OR, 1.3); c.ell(51, 327.5, 3.5, 1.4, -0.3, ICE)
# a toad in a hollow, chafer grubs, a knot of worms, a pot somebody buried long ago
c.poly(blob(46, 428, 17, 11, rnd, 0.12, 20), TD, K, 0.7)
c.poly(smooth([(34, 434), (36, 424), (46, 420), (56, 424), (60, 430), (56, 435)], 5), mix(G, K, 0.35), K, 0.6)
for u, v in ((40, 427), (46, 424), (51, 428), (44, 431)): c.circ(u, v, 1.0, Y)
c.circ(56, 426, 1.6, Y); c.circ(56.3, 426, 0.8, K); c.ell(40, 434, 6, 2.2, 0.2, mix(G, K, 0.35), K, 0.4)
for gx, gy, a in ((358, 440, 0.3), (376, 452, 2.2), (364, 468, 4.0), (30, 486, 1.0), (214, 444, 3.0)):
    pts = [(gx + 5 * math.cos(a + t), gy + 5 * math.sin(a + t)) for t in [i * 0.42 for i in range(11)]]
    c.line(pts, K, 5); c.line(pts, WH, 3.6); c.circ(*pts[0], 2.3, OR, K, 0.4)
    for q in pts[2:9:2]: c.line([q, ((q[0] + gx) / 2, (q[1] + gy) / 2)], K, 0.4)
for i in range(5):
    a = i * 1.3; pts = [(206 + 7 * math.cos(a + t) * (1 + 0.2 * math.sin(3 * t)), 494 + 6 * math.sin(a + t)) for t in [k * 0.5 for k in range(11)]]
    c.line(pts, K, 2.6); c.line(pts, mix(R, WH, 0.45), 1.6)
px, py = 372, 372
c.poly(smooth([(px - 6, py - 12), (px - 13, py - 2), (px - 9, py + 11), (px + 9, py + 11), (px + 13, py - 2), (px + 6, py - 12)], 5), mix(R, Y, 0.3), K, 0.7)
c.line([(px - 8, py - 12), (px + 8, py - 12)], K, 2); c.line([(px - 12, py - 1), (px + 12, py - 1)], K, 0.6); c.line([(px - 11, py + 3), (px - 6, py + 6), (px, py + 3), (px + 6, py + 6), (px + 11, py + 3)], K, 0.6)
for u, v in ((-3, -15), (2, -17), (5, -14), (16, 8), (19, 11)): c.circ(px + u, py + v, 2.1, Y, K, 0.5)
# a robin keeps watch
c.ell(150, 16, 7, 5.5, 0.2, BRN, K, 0.5); c.circ(155, 12, 4, OR, K, 0.5); c.poly([(158.5, 11), (162, 12), (158.5, 13.2)], K); c.circ(156, 11, 0.8, K); c.ell(153, 18, 4.5, 3.5, 0, OR); c.line([(143, 17), (136, 21)], BRN, 2)
# labels
def label(x, y, t, tx, ty, col=K, anchor="lm"):
    c.line([(x, y), (tx - (3 if anchor == "lm" else -3), ty)], col, 0.5); c.circ(x, y, 1.2, col)
    c.text(tx, ty, t, 11.5, col, "DejaVuSans-Bold.ttf", anchor)
label(124, 338, "badgers", 150, 362); label(dx + 6, dy - 15, "dormouse", 150, 66); label(mx - 4, my + 6, "mole", 296, 246)
label(60, 336, "queen bee", 8, 372); label(250, ys(250) + 26, "bulbs", 150, 212); label(hx + 4, hy - 9, "hedgehog", 228, 52)
label(354, ys(354) - 10, "vole", 352, 84); label(ax + 18, ay - 8, "ammonite", 312, 536, WH, "rm"); label(144, 440, "latrine", 168, 466)
label(60, 432, "toad", 78, 456); label(360, 470, "grubs", 336, 478, K, "rm")
c.save()

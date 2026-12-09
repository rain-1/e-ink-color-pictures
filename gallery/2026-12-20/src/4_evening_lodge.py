"""Evening: a beaver lodge in section — a dry room above the waterline, the larder anchored under the ice."""
import math, random
from common import *
rnd = random.Random(88)
BRN = mix(mix(R, Y, 0.45), K, 0.6); TD = mix(R, K, 0.84); OR = mix(Y, R, 0.5); ICE = mix(B, WH, 0.6); DG = mix(G, K, 0.55)
LG = mix(G, Y, 0.45); HAY = mix(Y, WH, 0.3); FUR = mix(mix(R, Y, 0.5), K, 0.22)
WL = 150                                                    # the ice sheet
c = C(G)
XS = list(range(-5, 411, 5))
# water: depth bands, shafts of last light under the ice, the muddy bed
for i in range(30):
    y = WL + 14 + i * 13
    c.line([(x, y + 3 * math.sin(x * 0.03 + i * 0.7)) for x in XS], DG if i > 8 else mix(G, K, 0.25), 0.6 + i * 0.07)
for x0 in (236, 262, 300, 352, 380):
    c.poly([(x0, WL + 6), (x0 + 7, WL + 6), (x0 - 50, 520), (x0 - 72, 520)], mix(G, Y, 0.3))
bed = lambda x: 520 + 16 * math.sin(x * 0.012 + 1) + 5 * math.sin(x * 0.06)
c.poly([(x, bed(x)) for x in XS] + [(405, 605), (-5, 605)], TD, K, 0.8)
for i in range(1, 7): c.line([(x, bed(x) + i * 12 + 3 * math.sin(x * 0.05 + i)) for x in XS], BRN, 0.7)
for _ in range(60): x = rnd.uniform(0, 400); c.poly(blob(x, bed(x) + rnd.uniform(4, 70), rnd.uniform(2, 6), rnd.uniform(1.5, 3.5), rnd, 0.3, 9), rnd.choice([BRN, mix(K, WH, 0.5), K]), K, 0.4)
# sky and far bank: bands of sunset, spruce and bare birch, stumps the beavers left
c.poly([(-5, -5), (405, -5), (405, WL), (-5, WL)], Y)
for i, col in enumerate((B, mix(B, R, 0.5), R, mix(R, Y, 0.35), mix(R, Y, 0.65))):
    y0 = i * 15
    c.poly([(-5, -5 if i == 0 else y0 + 5 * math.sin(i))] + [(x, y0 + 15 + 4 * math.sin(x * 0.02 + i * 2)) for x in reversed(XS)] + [(-5, y0)] if False else
           [(x, y0 - 3 + 4 * math.sin(x * 0.02 + i * 2 - 2) if i else -5) for x in XS] + [(x, y0 + 15 + 4 * math.sin(x * 0.02 + i * 2)) for x in reversed(XS)], col)
c.circ(316, 96, 17, mix(R, Y, 0.2)); c.circ(316, 96, 13, R)
for i in range(46):
    x = i * 9 + rnd.uniform(-3, 3); h = rnd.uniform(26, 62); by = WL - 12 + rnd.uniform(-2, 2)
    if i % 3:
        for k in range(8): t = k / 8; c.poly([(x - (1 - t) * h * 0.2 - 1, by - h * t), (x, by - h * t - h * 0.2), (x + (1 - t) * h * 0.2 + 1, by - h * t)], K)
    else:
        c.line([(x, by), (x + 2, by - h)], K, 1.2)
        for k in range(7): yy = by - h * (0.3 + 0.1 * k); c.line([(x + 1, yy), (x + rnd.choice([-1, 1]) * rnd.uniform(5, 11), yy - rnd.uniform(6, 12))], K, 0.6)
c.poly([(x, WL - 13 + 3 * math.sin(x * 0.05)) for x in XS] + [(405, WL), (-5, WL)], WH)
for sx in (232, 262, 352, 384):                              # gnawed stumps: pencil points
    c.poly([(sx - 4, WL - 10), (sx - 3.5, WL - 19), (sx, WL - 26), (sx + 3.5, WL - 19), (sx + 4, WL - 10)], HAY, K, 0.6); c.line([(sx - 3.5, WL - 19), (sx + 3.5, WL - 19)], BRN, 0.6)
c.line([(280, WL - 14), (330, WL - 20)], K, 3.2); c.line([(280, WL - 15), (330, WL - 21)], WH, 1.2)      # a felled trunk
# the ice: white sheet, blue underside, cracks, trapped bubbles
c.poly([(-5, WL - 4), (405, WL - 4), (405, WL + 5), (-5, WL + 5)], WH); c.line([(-5, WL + 5), (405, WL + 5)], B, 1.4); c.line([(-5, WL - 4), (405, WL - 4)], ICE, 0.7)
for x in range(4, 400, 17): c.line([(x, WL - 3), (x + rnd.uniform(-4, 4), WL + 4)], ICE, 0.6)
for _ in range(90): x = rnd.uniform(0, 400); c.circ(x, WL + 7 + abs(rnd.gauss(0, 3)), rnd.uniform(0.6, 1.5), WH)
# ---- the lodge: a mound of mud and sticks, section face in front
LX = 118
def dome(x, k=1.0): t = (x - LX) / (118 * k); return WL + 4 - 118 * k * max(0, 1 - t * t) ** 0.5 * 0.92
def base(x): t = (x - LX) / 132; return WL + 4 + 150 * max(0, 1 - t * t) ** 0.6 if abs(t) < 1 else WL + 4
body = [(x, dome(x)) for x in range(0, 237, 4)] + [(x, base(x)) for x in range(250, -15, -4)]
c.poly(body, BRN, K, 1.0)
inside = lambda x, y: (dome(x) + 3 < y < base(x) - 3) and -14 < x < 250
for _ in range(1500):                                        # sticks, laid every way, mud between
    x, y = rnd.uniform(-10, 250), rnd.uniform(40, 310)
    if not inside(x, y): continue
    a = rnd.gauss(0, 0.5) + (0.5 if x > LX else -0.5) * (y < WL); L = rnd.uniform(6, 17)
    p0, p1 = (x - L * math.cos(a), y - L * math.sin(a)), (x + L * math.cos(a), y + L * math.sin(a))
    w = rnd.uniform(1.4, 3.0)
    c.line([p0, p1], K, w + 0.9); c.line([p0, p1], rnd.choice([HAY, OR, BRN, mix(Y, K, 0.3), mix(K, WH, 0.55), HAY] if y < WL + 6 else [DG, mix(G, K, 0.3), BRN, mix(Y, K, 0.4), LG]), w)
    if w > 2.3: c.circ(*p1, w / 2, HAY, K, 0.3)
snowcap = [(x, dome(x) - 1) for x in range(6, 232, 4)] + [(x, dome(x) + 5 + 4 * math.sin(x * 0.2) * (abs(x - LX) > 20)) for x in range(228, 4, -4)]
c.poly(snowcap, WH); c.line([(x, dome(x) + 6 + 4 * math.sin(x * 0.2)) for x in range(6, 232, 4) if abs(x - LX) > 22], ICE, 0.7)
for i in range(7): c.line(smooth([(LX - 4 + i, dome(LX) + 4), (LX - 8 + i * 3 + 5 * math.sin(i), dome(LX) - 16), (LX + i * 4 - 6, dome(LX) - 34 - i * 2)]), ICE if i % 2 else WH, 0.8)   # warm breath from the vent
# living chamber, above the water; two plunge holes down into the pond
CHY = WL - 22
for col, g in ((K, 1.4), (K, 0)):
    c.poly(smooth([(LX - 58 - g, CHY + 18 + g), (LX - 50 - g, CHY - 14), (LX - 10, CHY - 32 - g), (LX + 40 + g, CHY - 18), (LX + 54 + g, CHY + 18 + g)], 6), col)
    for pts in ([(LX - 40, CHY + 12), (LX - 62, WL + 50), (LX - 78, WL + 104), (LX - 118, WL + 122)], [(LX + 34, CHY + 12), (LX + 50, WL + 56), (LX + 88, WL + 112), (LX + 136, WL + 124)]):
        p = smooth(pts, 8); c.line(p, col, 19 + 2 * g)
        for q in p: c.circ(q[0], q[1], 9.5 + g, col)
c.line([(LX - 2, CHY - 32), (LX - 1, dome(LX) + 6)], TD, 3)                                         # vent
for pts in ([(LX - 62, WL + 50), (LX - 78, WL + 104), (LX - 118, WL + 122)], [(LX + 50, WL + 56), (LX + 88, WL + 112), (LX + 136, WL + 124)]):   # flooded lower runs
    p = smooth([(pts[0][0] + (-6 if pts[0][0] < LX else 6) * 0, WL + 8 + (pts[0][1] - WL - 50))] + pts, 8)
    c.line(p[4:], G, 15)
    for q in p[4:]: c.circ(q[0], q[1], 7.5, G)
c.line([(LX - 66, WL + 6), (LX - 50, WL + 6)], WH, 1.2); c.line([(LX + 40, WL + 6), (LX + 56, WL + 6)], WH, 1.2)
for _ in range(150):                                         # bed of wood shavings
    x = LX + rnd.uniform(-54, 50); y = CHY + 18 - abs(rnd.gauss(0, 3)); a = rnd.uniform(-0.6, 0.6)
    c.line([(x - 4 * math.cos(a), y - 4 * math.sin(a)), (x + 4 * math.cos(a), y + 4 * math.sin(a))], rnd.choice([HAY, Y, WH, OR]), 0.8)
def beaver(x, y, s, d, swim=False):
    P = lambda u, v: (x + d * u * s, y + v * s)
    tail = [P(-17, 2), P(-24, -1), P(-33, 0), P(-37, 3), P(-33, 6), P(-24, 6)] if not swim else [P(-18, 0), P(-26, -3), P(-36, -1), P(-40, 3), P(-35, 5), P(-25, 4)]
    c.poly(smooth(tail + [tail[0]], 4), K, HAY, 0.4)
    for i in range(4): c.line([P(-23 - i * 3.4, -0.5), P(-22 - i * 3.4, 5.5)], mix(K, WH, 0.45), 0.4)
    c.poly(smooth([P(-19, 5), P(-17, -6), P(-4, -11 if not swim else -8), P(9, -8), P(17, -3), P(15, 6), P(0, 8)], 5), FUR, K, 0.8)
    c.poly(smooth([P(10, -8), P(18, -9), P(25, -4), P(26, 1), P(20, 3), P(12, 2)], 4), FUR, K, 0.8)
    for i in range(22): u = rnd.uniform(-15, 12); v = rnd.uniform(-7, 5); c.line([P(u, v), P(u - 3.5, v + 1.2)], rnd.choice([K, OR, HAY]), 0.45)
    c.circ(*P(15, -8.5), 1.7 * s, K); c.circ(*P(20.5, -4.5), 1.1 * s, K); c.circ(*P(20.8, -4.8), 0.35 * s, WH); c.circ(*P(26, -1.5), 1.3 * s, K)
    c.line([P(24.5, 1.6), P(24.5, 3.6)], OR, 1.1 * s)
    for u in ((-8, 8) if not swim else ()): c.ell(*P(u, 7.5), 4 * s, 2 * s, 0, K)
    if swim:
        c.poly([P(-10, 6), P(-19, 13), P(-13, 14), P(-6, 8)], K, HAY, 0.4); c.line([P(8, 5), P(13, 9)], K, 2 * s)
beaver(LX - 20, CHY + 4, 1.12, 1); beaver(LX + 28, CHY + 9, 0.85, -1); beaver(LX + 4, CHY + 13, 0.5, 1)
# the larder: a raft of cut branches frozen in beside the lodge
for i in range(70):
    x, y = rnd.uniform(258, 400), WL + 8 + abs(rnd.gauss(0, 24)); a = rnd.gauss(0.1, 0.45); L = rnd.uniform(14, 34); w = rnd.uniform(1.6, 3.4)
    p0, p1 = (x - L * math.cos(a), y - L * math.sin(a)), (x + L * math.cos(a), y + L * math.sin(a))
    c.line([p0, p1], K, w + 1); c.line([p0, p1], rnd.choice([HAY, LG, OR, mix(Y, K, 0.3), WH]), w); c.circ(*p1, w / 2, HAY, K, 0.3)
    if i % 3 == 0: c.line([((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), (x + rnd.uniform(-9, 9), y + rnd.uniform(6, 14))], K, 0.7)
# a beaver towing a birch branch home, breath-bubbles rising to the ice
bx, by = 292, 318
br = smooth([(bx + 26, by + 2), (bx + 60, by - 12), (bx + 96, by - 8)], 6); c.taper(br, 2.6, 1, K); c.taper(br, 1.6, 0.6, WH)
for q in br[4::3]: c.line([q, (q[0] + 12, q[1] - 12)], K, 0.7); c.line([q, (q[0] + 13, q[1] + 9)], K, 0.7)
beaver(bx, by, 1.25, -1, swim=True)
for i in range(16): c.circ(bx - 36 + 5 * math.sin(i * 1.3) + i * 1.5, by - 10 - i * 9.4, 1 + (i % 3) * 0.7, G, WH, 0.6)
# pond life in its winter torpor: perch, pike, water-lily rhizome, a frog in the mud
def fish(x, y, L, d, body, bars, fin):
    P = lambda u, v: (x + d * u * L, y + v * L)
    c.poly([P(-0.42, 0), P(-0.6, -0.16), P(-0.56, 0), P(-0.6, 0.16)], fin, K, 0.4)
    c.poly(smooth([P(-0.45, 0), P(-0.2, -0.13), P(0.2, -0.14), P(0.5, 0), P(0.2, 0.12), P(-0.2, 0.1), P(-0.45, 0)], 4), body, K, 0.6)
    for u in (-0.2, -0.05, 0.1, 0.24): c.line([P(u, -0.11), P(u - 0.03, 0.05)], bars, 1.0)
    c.poly([P(-0.1, -0.13), P(0.0, -0.23), P(0.16, -0.14)], fin, K, 0.4); c.poly([P(0.0, 0.11), P(0.03, 0.19), P(0.12, 0.11)], fin, K, 0.4)
    c.circ(*P(0.37, -0.03), 0.028 * L, WH); c.circ(*P(0.375, -0.03), 0.014 * L, K)
for x, y, L, d in ((330, 400, 44, -1), (368, 430, 36, -1), (300, 448, 40, 1), (352, 474, 30, -1)): fish(x, y, L, d, mix(Y, G, 0.35), K, R)
fish(128, 462, 104, 1, mix(Y, G, 0.18), DG, mix(Y, R, 0.4))
for x0 in range(8, 400, 22):                                  # dead reed and pondweed
    h = rnd.uniform(30, 90); pts = [(x0 + 7 * math.sin(t * 5 + x0), bed(x0) - h * t) for t in [i / 10 for i in range(11)]]
    c.taper(pts, 2.2, 0.6, K); c.taper(pts, 1.2, 0.4, rnd.choice([LG, mix(Y, K, 0.3), DG]))
rh = smooth([(250, bed(250) + 14), (290, bed(290) + 8), (330, bed(330) + 16), (372, bed(372) + 10)], 8); c.taper(rh, 9, 6, K); c.taper(rh, 7, 4.5, HAY)
for q in rh[3::4]: c.circ(q[0], q[1], 1.2, K); c.line([q, (q[0] + 3, q[1] + 12)], HAY, 0.5)
fx, fy = 64, bed(64) + 22
c.poly(blob(fx, fy, 17, 10, rnd, 0.1, 18), K); c.poly(smooth([(fx - 11, fy + 5), (fx - 9, fy - 3), (fx + 2, fy - 6), (fx + 11, fy - 1), (fx + 9, fy + 5)], 5), G, K, 0.5)
c.circ(fx + 7, fy - 2.5, 1.7, Y); c.circ(fx + 7, fy - 2.5, 0.8, K); c.poly([(fx - 9, fy + 5), (fx - 15, fy + 1), (fx - 7, fy - 1)], G, K, 0.4)
# a drowned alder on the bed, a shoal of minnows holding still in its lee, a diving beetle
tr = smooth([(-10, 500), (60, 452), (130, 418), (196, 400)], 8); c.taper(tr, 13, 5, K); c.taper(tr, 10.5, 3.5, BRN); c.taper([(x - 1, y - 2.5) for x, y in tr], 2.5, 1, HAY)
for q, a in ((tr[10], -1.3), (tr[16], -0.9), (tr[21], -1.5), (tr[14], 0.6)):
    pts = [(q[0] + L * math.cos(a + 0.004 * L), q[1] + L * math.sin(a + 0.004 * L)) for L in range(0, 56, 8)]
    c.taper(pts, 4, 1.2, K); c.taper(pts, 2.4, 0.5, BRN)
    for r in pts[2::2]: c.line([r, (r[0] + 10, r[1] - 9)], K, 0.8)
for i in range(17):
    x, y = 40 + (i * 37) % 150 + rnd.uniform(-5, 5), 340 + (i * 23) % 62
    c.poly([(x - 7, y), (x - 10, y - 2.5), (x - 10, y + 2.5)], WH); c.ell(x, y, 7, 2.1, 0, WH, K, 0.4); c.line([(x - 5, y), (x + 5, y)], B, 0.6); c.circ(x + 4.5, y - 0.4, 0.6, K)
c.ell(216, 300, 5.5, 3.6, 0.4, K, Y, 0.6)
for v in (-1, 1): c.line([(215, 300), (207, 300 + v * 7), (203, 300 + v * 6)], K, 0.8)
# the vole: a bank burrow just above the ice on the far right
c.poly(blob(388, WL - 22, 15, 9, rnd, 0.1, 16), TD, K, 0.6); vole(c, 386, WL - 21, 0.95, -1)
c.save()

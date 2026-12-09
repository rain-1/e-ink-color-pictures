"""Afternoon: the matinee from the back row — a train on the sheet, hats in the beam, red plush everywhere."""
import math, random
from common import *
random.seed(35)
DR = mix(R, K, 0.4); VDR = mix(R, K, 0.7); GOLD = mix(Y, R, 0.2); ICE = mix(B, WH, 0.6)
g = lambda t: K if t < .32 else mix(K, WH, .62 + .38 * (t - .32) / .68)   # greys kept light so they dither clean
c = C(VDR)
# wall panelling behind everything
for x in range(0, 400, 26):
    c.rect(x + 3, 250, x + 23, 345, None, DR, 0.7)
    c.line([(x + 13, 256), (x + 13, 339)], DR, 0.5)
# ---- the screen: a locomotive coming in
SX0, SY0, SX1, SY1 = 64, 82, 336, 258
c.rect(SX0 - 5, SY0 - 5, SX1 + 5, SY1 + 5, K, GOLD, 1.2)
c.rect(SX0, SY0, SX1, SY1, g(.86))
VP = (118, 150)
c.poly([(SX0, 166), (SX1, 150), (SX1, SY1), (SX0, SY1)], g(.6))                          # ground
c.poly([(SX0, 150), VP, (200, SY1), (SX0, SY1)], g(.74))                                  # platform
for k in range(1, 12):                                                                    # platform flags
    f = k / 12
    c.line([(VP[0] + (SX0 - VP[0]) * f * 3, VP[1] + (SY1 - VP[1]) * f * 3 * .1), (VP[0] + (200 - VP[0]) * f ** 2 * 1.2, VP[1] + (SY1 - VP[1]) * f ** 2 * 1.2)], g(.5), 0.4)
for s in (0.0, 1.0):                                                                      # rails
    c.line([VP, (228 + 70 * s, SY1)], g(.15), 1.0)
for k in range(1, 16):
    f = (k / 16) ** 2.2
    y = VP[1] + (SY1 - VP[1]) * f
    c.line([(VP[0] + (214 - VP[0]) * f, y), (VP[0] + (314 - VP[0]) * f, y)], g(.3), 0.5 + 2 * f)
for k in range(6):                                                                        # station canopy
    f = (k / 5) ** 1.6; x = VP[0] - 14 - 70 * f; top = 138 - 46 * f; bot = 152 + 70 * f
    if x > SX0: c.line([(x, top), (x, bot)], g(.2), 0.6 + 1.6 * f)
c.poly([VP, (SX0, 84), (SX0, 100)], g(.35)); c.poly([(VP[0], VP[1] - 12), (150, 82), (SX0, 82), (SX0, 86)], g(.5))
for k in range(9):                                                                        # smoke
    f = k / 8
    c.circ(196 + 60 * f + 6 * math.sin(k * 2), 116 - 26 * f, 9 + 13 * f, g(.97 - .12 * (k % 2)))
for k in range(4, 0, -1):                                                                 # carriages back to the vanishing point
    f = k / 5
    x0 = VP[0] + 62 * (1 - f) ** .8; x1 = x0 + 22 * (1 - f) + 6; top = VP[1] - 6 - 34 * (1 - f); bot = VP[1] + 2 + 26 * (1 - f)
    c.poly([(x0, top), (x1, top - 2), (x1, bot + 3), (x0, bot)], K, WH, 0.4)
    c.rect(x0 + 2, top + 4, x1 - 2, top + 8 + 6 * (1 - f), g(.75))
lx, ly = 222, 178                                                                         # the engine, three-quarter front
c.poly([(180, 128), (lx - 22, 122), (lx - 22, 226), (184, 196)], K, WH, 0.5)          # boiler flank
for k in range(5): c.line([(182 + k * 4, 132 + k * 0), (184 + k * 4, 194 + k * 6)], g(.4), 0.4)
c.rect(lx - 24, 108, lx + 30, 130, g(.12)); c.poly([(lx + 2, 100), (lx - 4, 76), (lx + 22, 76), (lx + 16, 100)], K); c.rect(lx - 7, 72, lx + 25, 79, K)
c.circ(lx + 3, ly - 6, 34, K, WH, 0.6); c.circ(lx + 3, ly - 6, 30, K, g(.8), 0.5); c.circ(lx + 3, ly - 6, 22, K, WH, 0.6)
for k in range(12): c.circ(lx + 3 + 26 * math.cos(k * .5236), ly - 6 + 26 * math.sin(k * .5236), 1.1, g(.7))
c.circ(lx + 3, ly - 6, 4, g(.8)); c.line([(lx + 3, ly - 6), (lx + 14, ly + 6)], g(.8), 1.2)
c.circ(lx + 3, ly - 46, 6, WH, K, 0.8); c.rect(lx - 34, ly + 30, lx + 42, ly + 42, g(.1)); c.rect(lx - 34, ly + 30, lx + 42, ly + 33, R)
for sx in (-24, 30): c.circ(lx + sx, ly + 36, 6.5, g(.45), K, 0.6); c.circ(lx + sx, ly + 36, 3, K)
c.poly([(lx - 30, ly + 42), (lx + 38, ly + 42), (lx + 50, ly + 66), (lx - 36, ly + 62)], K)
for k in range(8): c.line([(lx - 26 + k * 8.5, ly + 43), (lx - 31 + k * 10.5, ly + 63)], g(.55), 0.7)
for (px, sc) in ((84, 1.0), (104, .78), (132, .5), (150, .86), (74, 1.25)):               # people waiting
    by = 176 + 62 * (sc - .5)
    c.poly([(px - 5 * sc, by), (px - 3.4 * sc, by - 24 * sc), (px + 3.4 * sc, by - 24 * sc), (px + 6 * sc, by)], K)
    c.circ(px, by - 28 * sc, 3.4 * sc, K); c.rect(px - 4.6 * sc, by - 32 * sc, px + 4.6 * sc, by - 30.6 * sc, K)
    if sc > .8: c.rect(px - 3 * sc, by - 38 * sc, px + 3 * sc, by - 31 * sc, K)
for _ in range(26): x = random.uniform(SX0, SX1); c.line([(x, SY0), (x, SY1)], g(random.choice([.3, .95])), 0.35)   # scratches
for k in range(4): c.circ(random.uniform(SX0 + 5, SX1 - 5), random.uniform(SY0 + 5, SY1 - 5), random.uniform(.8, 2), K)
# ---- proscenium: valance, curtains, fringe
def curtain(x0, x1, ytop, ybot, flip):
    for i in range(int((x1 - x0) / 1.0)):
        x = x0 + i; u = (i / (x1 - x0)) if not flip else 1 - i / (x1 - x0)
        v = math.sin(u * 19 + 1.2 * math.sin(u * 7))
        col = mix(R, Y, .18) if v > .86 else R if v > .1 else DR if v > -.6 else mix(R, K, .78)
        sag = 16 * u ** 2 + 5 * math.sin(u * 19)
        c.rect(x, ytop, x + 1.05, ybot - sag, col)
        if i % 3 == 0: c.circ(x, ybot - sag + 2, 1.5, GOLD); c.line([(x, ybot - sag + 3), (x, ybot - sag + 8)], GOLD, 0.6)
curtain(0, 62, 40, 452, True); curtain(338, 400, 40, 452, False)
for x0, sg in ((0, 1), (400, -1)):                                                        # tie-backs
    c.poly(smooth([(x0, 250), (x0 + sg * 30, 262), (x0 + sg * 60, 252), (x0 + sg * 60, 258), (x0 + sg * 30, 270), (x0, 258)], 4), GOLD, K, 0.5)
    for k in range(5): c.line([(x0 + sg * (50 + k * 2), 262), (x0 + sg * (48 + k * 3), 288)], GOLD, 0.8)
c.rect(0, 0, 400, 30, DR)
for k in range(5):
    x0 = -20 + k * 88
    for j in range(13, 0, -1):
        f = j / 13
        pts = [(x0 + 88 * t, 26 + 44 * f * math.sin(math.pi * t)) for t in [i / 24 for i in range(25)]]
        c.poly([(x0, 20)] + pts + [(x0 + 88, 20)], [R, DR, mix(R, Y, .15), R, mix(R, K, .75)][j % 5])
    pts = [(x0 + 88 * t, 26 + 44 * math.sin(math.pi * t)) for t in [i / 24 for i in range(25)]]
    for p in pts: c.line([p, (p[0], p[1] + 6)], GOLD, 0.8)
    c.line(pts, GOLD, 1.4)
    c.poly([(x0 - 7, 18), (x0 + 7, 18), (x0 + 4, 52), (x0 - 4, 52)], R, K, 0.5); c.circ(x0, 56, 4, GOLD, K, 0.4)
    for j in range(-2, 3): c.line([(x0 + j * 1.5, 59), (x0 + j * 2.2, 72)], GOLD, 0.7)
c.rect(0, 0, 400, 20, GOLD, K, 0.6)
for x in range(4, 400, 14): c.poly([(x, 10), (x + 5, 4), (x + 10, 10), (x + 5, 16)], R, K, 0.4)
# footlights and the pianist
c.rect(62, 268, 338, 282, K)
for x in range(72, 334, 16): c.poly([(x - 5, 282), (x, 272), (x + 5, 282)], GOLD, K, 0.4)
c.rect(22, 300, 70, 352, K, GOLD, 0.6); c.rect(18, 322, 76, 328, K, GOLD, 0.5)
c.rect(34, 302, 56, 318, WH); [c.line([(36, 305 + j * 3), (54, 305 + j * 3)], K, 0.4) for j in range(4)]
c.glow(46, 306, 34, Y, 0.75); c.circ(62, 296, 3, Y, K, 0.4)
c.poly(smooth([(78, 352), (80, 318), (88, 306), (98, 318), (102, 352)], 5), K); c.circ(89, 300, 6, K); c.circ(93, 294, 4, K)
c.line([(84, 318), (74, 324)], K, 2.5); c.line(smooth([(83, 303), (86, 296), (94, 297)], 4), ICE, 0.6)
# ---- audience, far rows to near
HATS = ["top", "bowler", "boater", "lady", "bun", "cap", "lady", "top", "bare", "plume"]
def person(x, y, s, kind, col):
    rim = mix(ICE, WH, .5)
    c.poly(smooth([(x - 17 * s, y + 30 * s), (x - 15 * s, y + 9 * s), (x - 6 * s, y + 3 * s), (x + 6 * s, y + 3 * s), (x + 15 * s, y + 9 * s), (x + 17 * s, y + 30 * s)], 5), col)
    c.line(smooth([(x - 15 * s, y + 10 * s), (x - 6 * s, y + 3.4 * s), (x + 6 * s, y + 3.4 * s), (x + 15 * s, y + 10 * s)], 5), rim, 0.5 * s + .2)
    c.rect(x - 3 * s, y - 2 * s, x + 3 * s, y + 5 * s, col); c.circ(x, y - 7 * s, 7 * s, col)
    arc = lambda r, a0, a1, yy=-7: [(x + r * s * math.cos(a), y + yy * s + r * s * math.sin(a)) for a in [a0 + (a1 - a0) * i / 10 for i in range(11)]]
    if kind == "top":
        c.rect(x - 6.5 * s, y - 27 * s, x + 6.5 * s, y - 10 * s, K); c.rect(x - 10 * s, y - 12.5 * s, x + 10 * s, y - 10 * s, K)
        c.line([(x - 6.5 * s, y - 27 * s), (x + 6.5 * s, y - 27 * s)], rim, 0.5 * s + .2); c.rect(x - 6.5 * s, y - 15.5 * s, x + 6.5 * s, y - 13 * s, DR)
    elif kind == "bowler":
        c.poly(arc(8, math.pi, 2 * math.pi, -10), K); c.rect(x - 11 * s, y - 11 * s, x + 11 * s, y - 9 * s, K); c.line(arc(8, 3.6, 5.8, -10), rim, 0.5 * s + .2)
    elif kind == "boater":
        c.rect(x - 7 * s, y - 18 * s, x + 7 * s, y - 11 * s, mix(Y, WH, .4), K, 0.4); c.rect(x - 7 * s, y - 14 * s, x + 7 * s, y - 11.6 * s, B)
        c.rect(x - 12 * s, y - 11.6 * s, x + 12 * s, y - 9.6 * s, mix(Y, WH, .4), K, 0.4)
    elif kind in ("lady", "plume"):
        c.ell(x, y - 12 * s, 16 * s, 4.5 * s, -0.12, K); c.ell(x, y - 16 * s, 8 * s, 5 * s, 0, K); c.line(arc(15.5, 3.5, 5.9, -11), rim, 0.5 * s + .2)
        if kind == "plume":
            for j in range(6): c.taper(smooth([(x + 4 * s, y - 17 * s), (x + (8 + j * 2) * s, y - (30 + j) * s), (x + (16 + j * 3) * s, y - (27 - j * 2) * s)], 4), 1.6 * s, .5, [WH, ICE][j % 2])
        else:
            for j in range(5): c.circ(x + (-7 + j * 3.5) * s, y - (17 + 2 * math.sin(j * 2)) * s, 2.3 * s, [R, GOLD, mix(R, WH, .5)][j % 3], K, 0.3)
    elif kind == "bun":
        c.circ(x + 1 * s, y - 15 * s, 4.5 * s, col); c.line(arc(7, 3.6, 5.8), rim, 0.5 * s + .2); c.line([(x + 4 * s, y - 19 * s), (x - 5 * s, y - 13 * s)], GOLD, 0.7)
    elif kind == "cap":
        c.poly(arc(7.6, math.pi, 2 * math.pi, -8.5), mix(G, K, .5)); c.poly([(x - 8 * s, y - 9 * s), (x - 14 * s, y - 7.5 * s), (x - 7 * s, y - 7 * s)], K); c.circ(x, y - 16 * s, 1.2 * s, GOLD)
    else:
        c.line(arc(7, 3.6, 5.8), rim, 0.5 * s + .2)
    for sg in (-1, 1): c.circ(x + sg * 7 * s, y - 6 * s, 1.6 * s, mix(R, WH, .35) if kind != "top" else col)

def row(y, s, n, shift, beam=False):
    w = 400 / (n - 1 + .001)
    for i in range(n):                                                                    # seat backs
        x = shift + i * w
        c.poly(smooth([(x - 16 * s, y + 46 * s), (x - 16 * s, y + 12 * s), (x - 9 * s, y + 6 * s), (x + 9 * s, y + 6 * s), (x + 16 * s, y + 12 * s), (x + 16 * s, y + 46 * s)], 4), R, K, 0.6)
        for j in (-1, 0, 1): c.circ(x + j * 7 * s, y + 15 * s, 0.9 * s, GOLD)
        c.line([(x - 12 * s, y + 20 * s), (x + 12 * s, y + 20 * s)], DR, 0.6)
    for i in range(n):
        x = shift + i * w
        if random.random() < 0.13: continue
        kind = random.choice(HATS); col = random.choice([K, K, mix(B, K, .72), mix(R, K, .82), mix(G, K, .75)])
        person(x + random.uniform(-3, 3), y - 4 * s + random.uniform(-2, 2) * s, s * random.uniform(.92, 1.05), kind, col)
rows = [(352, .55, 12, 4), (384, .72, 10, 22), (424, .92, 8, 6)]
for r_ in rows: row(*r_)
# the beam, from the box at the back, over their heads
PX, PY = 352, 500
for k in range(64):
    u = k / 63
    tx, ty = (SX0 + 6 + (SX1 - SX0 - 12) * (u * 2), SY1 + 4) if u < .5 else (SX1 + 3, SY1 - (SY1 - SY0) * (u - .5) * 2)
    f0 = 0.06 + 0.1 * ((k * 7) % 5) / 5
    c.line([(PX + (tx - PX) * f0, PY + (ty - PY) * f0), (tx, ty)], [WH, mix(R, WH, .6), ICE][k % 3], 0.35 + 0.25 * (k % 4 == 0))
for _ in range(420):
    t = random.random() ** .7; u, v = random.random(), random.random()
    tx, ty = SX0 + (SX1 - SX0) * u, SY1
    x, y = PX + (tx - PX) * t, PY + (ty - PY) * t
    if 262 < y: c.circ(x, y, random.choice([.4, .5, .7, 1.0]), random.choice([WH, WH, ICE, Y]))
c.moth(262, 330, 9, 0.5, WH, K, R)
row(476, 1.25, 6, 30); row(548, 1.7, 5, -12)
# the man with the crank
c.rect(330, 486, 384, 520, K, GOLD, 0.7); c.rect(318, 494, 332, 508, GOLD, K, 0.6); c.circ(318, 501, 5, WH); c.glow(318, 501, 16, WH, 0.9)
c.rect(340, 462, 372, 486, K, GOLD, 0.6); c.line([(384, 502), (396, 492)], GOLD, 1.6); c.circ(396, 491, 2.4, GOLD, K, 0.4)
c.save()

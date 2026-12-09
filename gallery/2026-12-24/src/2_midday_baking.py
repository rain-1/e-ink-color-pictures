"""Midday: the kitchen table from straight above, half-way through the baking."""
import math, random
from common import *
random.seed(1224)
BUF = mix(Y, WH, 0.6); DOUGH = mix(mix(Y, R, 0.4), WH, 0.72); BRN = mix(mix(R, Y, 0.45), K, 0.45); DBR = mix(R, K, 0.6)
OR = mix(Y, R, 0.45); TIN = mix(B, WH, 0.6); STEEL = mix(B, K, 0.4); ICE = mix(B, WH, 0.8); DG = mix(G, K, 0.45); WOOD = mix(Y, R, 0.3)
c = C(Y)
for k in range(6):                                            # table boards and their grain
    x0 = -10 + k * 76
    c.line([(x0, 0), (x0, 600)], DBR, 1.0)
    for j in range(7):
        gx = x0 + 8 + j * 10 + random.uniform(-3, 3)
        c.line([(gx + 3 * math.sin(y * 0.02 + k + j), y) for y in range(0, 601, 12)], WOOD, 0.45)
    for _ in range(2):
        kx, ky = x0 + random.uniform(15, 60), random.uniform(0, 600)
        for r in (2, 4.5, 7): c.ell(kx, ky, r, r * 1.8, 0, None, WOOD, 0.45)
def rot(x, y, a): return lambda u, v: (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a))
def shape(kind, x, y, r, col, outline=K, ice=None, a=0.0):
    """one biscuit / cutter-hole: star, heart, round, tree, moon, man"""
    P = rot(x, y, a)
    if kind == "star": c.star(x, y, r, col, outline, 0.45, n=8 if r > 9 else 5, inner=0.5, rot=a)
    elif kind == "heart":
        pts = [P(r * 0.95 * math.sin(t) ** 3, -r * (0.8 * math.cos(t) - 0.32 * math.cos(2 * t) - 0.12 * math.cos(3 * t) - 0.06 * math.cos(4 * t))) for t in [i * 6.283 / 30 for i in range(30)]]
        c.poly(pts, col, outline, 0.45)
    elif kind == "round":
        c.poly([P((r * 0.85 + r * 0.08 * math.cos(t * 12)) * math.cos(t), (r * 0.85 + r * 0.08 * math.cos(t * 12)) * math.sin(t)) for t in [i * 6.283 / 48 for i in range(48)]], col, outline, 0.45)
    elif kind == "tree":
        c.poly([P(u * r, v * r) for u, v in ((0, -1), (.45, -.4), (.25, -.4), (.7, .15), (.4, .15), (.9, .7), (.15, .7), (.15, 1), (-.15, 1), (-.15, .7), (-.9, .7), (-.4, .15), (-.7, .15), (-.25, -.4), (-.45, -.4))], col, outline, 0.45)
    elif kind == "moon":
        pts = [P(r * math.cos(t), r * math.sin(t)) for t in [0.9 + i * 4.5 / 20 for i in range(21)]] + [P(r * 0.45 + r * 0.8 * math.cos(t), r * 0.8 * math.sin(t)) for t in [3.9 - i * 1.5 / 12 for i in range(13)]]
        c.poly(pts, col, outline, 0.45)
    else:
        c.poly([P(u * r, v * r) for u, v in ((-.2, -.45), (-.9, -.5), (-.9, -.15), (-.3, -.05), (-.3, .3), (-.6, 1), (-.2, 1), (0, .5), (.2, 1), (.6, 1), (.3, .3), (.3, -.05), (.9, -.15), (.9, -.5), (.2, -.45))], col, outline, 0.45)
        c.circ(*P(0, -r * 0.72), r * 0.34, col, outline, 0.45)
    if ice:
        if kind == "man":
            for v in (-.2, .1): c.circ(*P(0, v * r), r * 0.07 + 0.4, ice)
            c.line([P(-.75 * r, -.33 * r), P(-.55 * r, -.3 * r)], ice, 0.8); c.line([P(.75 * r, -.33 * r), P(.55 * r, -.3 * r)], ice, 0.8)
            c.line([P(-.12 * r, -.66 * r), P(0, -.6 * r), P(.12 * r, -.66 * r)], ice, 0.6)
        elif kind == "tree":
            for v in (-.3, .2, .6): c.line([P(-(0.3 + v * .5) * r, v * r), P((0.3 + v * .5) * r, (v - .15) * r)], ice, 0.8)
        elif kind == "star": c.star(x, y, r * 0.45, ice, None, n=8 if r > 9 else 5, inner=0.5, rot=a)
        elif kind == "round": c.circ(x, y, r * 0.5, ice); c.circ(x, y, r * 0.22, R)
        elif kind == "heart": c.line([P(-.45 * r, -.3 * r), P(0, .35 * r), P(.45 * r, -.3 * r)], ice, 0.9)
        else: c.line([P(r * 0.78 * math.cos(t), r * 0.78 * math.sin(t)) for t in [1.3 + i * 3.6 / 12 for i in range(13)]], ice, 0.8)
KINDS = ["star", "heart", "round", "tree", "moon", "man"]
# a red-check tea towel under the tray
T = rot(232, 84, 0.12)
c.poly([T(-150, -110), T(190, -110), T(190, 86), T(-150, 86)], WH, K, 0.5)
for i in range(-14, 19):
    c.poly([T(i * 10, -110), T(i * 10 + 5, -110), T(i * 10 + 5, 86), T(i * 10, 86)], mix(R, WH, 0.5))
for j in range(-11, 9):
    for i in range(-15, 19):
        c.poly([T(i * 10, j * 10), T(i * 10 + 5, j * 10), T(i * 10 + 5, j * 10 + 5), T(i * 10, j * 10 + 5)], R)
    c.poly([T(-150, j * 10), T(190, j * 10), T(190, j * 10 + 5), T(-150, j * 10 + 5)], None, None)
    for i in range(-15, 19): c.poly([T(i * 10 + 5, j * 10), T(i * 10 + 10, j * 10), T(i * 10 + 10, j * 10 + 5), T(i * 10 + 5, j * 10 + 5)], mix(R, WH, 0.5))
# the baking tray, loaded
T = rot(250, 92, -0.06)
c.poly([T(-128, -98), T(128, -98), T(128, 76), T(-128, 76)], K); c.poly([T(-122, -98), T(122, -98), T(122, 70), T(-122, 70)], STEEL, TIN, 0.9)
c.poly([T(-114, -98), T(114, -98), T(114, 62), T(-114, 62)], mix(BUF, WH, 0.4), K, 0.4)         # baking paper
for j in range(4):
    for i in range(6):
        px, py = T(-94 + i * 37.5 + (j % 2) * 4, -70 + j * 40)
        shape(KINDS[(i + j * 2) % 6], px, py, 15, mix(OR, K, 0.12 + 0.2 * ((i * 7 + j) % 3) / 2), DBR, ice=WH if (i + j) % 3 == 0 else None, a=random.uniform(-.3, .3))
# the rolled-out dough, stamped full of holes
dc = (128, 332)
blob = [(dc[0] + (150 + 16 * math.sin(3 * t + 1) + 9 * math.sin(7 * t)) * math.cos(t), dc[1] + (112 + 12 * math.sin(2 * t) + 7 * math.sin(5 * t + 2)) * math.sin(t)) for t in [i * 6.283 / 90 for i in range(90)]]
c.poly([(x + 3, y + 4) for x, y in blob], WOOD); c.poly(blob, DOUGH, DBR, 1.3)
for _ in range(260):
    a, r = random.uniform(0, 6.28), random.uniform(0, 0.93); c.circ(dc[0] + 150 * r * math.cos(a), dc[1] + 110 * r * math.sin(a), 0.5, random.choice([BRN, WH, OR]))
holes = [(i, j) for j in range(5) for i in range(7)]
for i, j in holes:
    px, py = 18 + i * 36 + (j % 2) * 18, 248 + j * 37
    if px < 6 or (px - dc[0]) ** 2 / 130 ** 2 + (py - dc[1]) ** 2 / 92 ** 2 > 1: continue
    k = KINDS[(i * 2 + j * 3) % 6]; a = random.uniform(-.4, .4)
    if (i + j) % 4 == 3: shape(k, px, py, 15, DOUGH, BRN, a=a); shape(k, px, py, 13.5, None, mix(BRN, WH, .3), a=a)      # pressed, not yet lifted
    else: shape(k, px, py, 15, Y, DBR, a=a); c.line([(px - 9, py + 2 * math.sin(px)), (px + 9, py + 2 * math.sin(px))], WOOD, 0.45)
# rolling pin lying across the corner of the dough
T = rot(292, 300, -0.95)
for s_ in (-1, 1): c.poly([T(s_ * 70, -5), T(s_ * 104, -6), T(s_ * 108, 0), T(s_ * 104, 6), T(s_ * 70, 5)], R, K, 0.5); c.line([T(s_ * 76, -2.5), T(s_ * 102, -3)], mix(R, WH, 0.5), 1.2)
c.poly([T(-72, -15), T(72, -15), T(72, 15), T(-72, 15)], BRN, K, 0.6); c.poly([T(-72, -11), T(72, -11), T(72, 2), T(-72, 2)], WOOD); c.poly([T(-70, -8), T(70, -8), T(70, -4), T(-70, -4)], BUF)
for u in range(-60, 70, 14): c.line([T(u, 4 + 3 * math.sin(u)), T(u + 9, 6 + 3 * math.sin(u))], DBR, 0.5)
# cutters: tin outlines, one of them the paper star
for k, (px, py, kind) in enumerate(((330, 392, "heart"), (372, 440, "man"), (300, 448, "moon"))):
    shape(kind, px + 2, py + 3, 20, WOOD, None, a=k); shape(kind, px, py, 20, TIN, K, a=k); shape(kind, px, py, 16.5, Y, K, a=k)
c.star(348, 501, 27, WOOD); c.star(346, 498, 27, TIN, K, 0.5); c.star(346, 498, 22.5, Y, K, 0.5); c.star(318, 548, 13, Y, K, 0.4, folds=OR)
# mixing bowl with batter and a wooden spoon
bx, by = 92, 528
c.circ(bx + 4, by + 5, 74, WOOD); c.circ(bx, by, 74, B, K, 0.7); c.circ(bx, by, 66, WH, K, 0.4); c.circ(bx, by, 62, mix(BRN, OR, 0.5), K, 0.5)
for k in range(1, 9): c.line([(bx + (58 - k * 6.5) * math.cos(t + k * 0.9), by + (58 - k * 6.5) * math.sin(t + k * 0.9)) for t in [i * 0.2 for i in range(22)]], DBR if k % 2 else OR, 1.1)
for a in range(24): c.line([(bx + 67 * math.cos(a * .2618), by + 67 * math.sin(a * .2618)), (bx + 73 * math.cos(a * .2618), by + 73 * math.sin(a * .2618))], WH, 1.4)
T = rot(bx + 34, by - 30, -0.7)
c.poly([T(0, -4), T(110, -3), T(110, 3), T(0, 4)], WOOD, K, 0.5); c.ell(*T(-8, 0), 15, 10, -0.7, WOOD, K, 0.5); c.ell(*T(-8, 0), 9, 5.5, -0.7, mix(BRN, OR, 0.5))
# eggs: three whole in a dish, shells beside it
ex, ey = 262, 556
c.circ(ex, ey, 40, ICE, K, 0.6); c.circ(ex, ey, 33, WH, TIN, 0.6)
for dx, dy, a in ((-13, -9, 0.4), (14, -6, -0.5), (0, 14, 1.3)): c.ell(ex + dx, ey + dy, 15, 11.5, a, BUF, BRN, 0.6); c.ell(ex + dx - 3, ey + dy - 3, 5, 3, a, WH)
for sx, sy, a in ((226, 496, 0.3), (246, 488, 2.2)):
    c.poly([(sx + 10 * math.cos(t + a), sy + 8 * math.sin(t + a)) for t in [i * 0.3 for i in range(11)]] + [(sx + (4 + 3 * (i % 2)) * math.cos(a + 3.1 - i * .5), sy + (4 + 3 * (i % 2)) * math.sin(a + 3.1 - i * .5)) for i in range(6)], WH, BRN, 0.6)
# flour: the bag's corner, a sieve, and everything dusted
c.poly([(0, 150), (70, 138), (84, 214), (0, 232)], WH, K, 0.6); c.poly([(0, 150), (70, 138), (72, 150), (0, 162)], B)
c.text(34, 190, "MEHL", 13, B, font="DejaVuSerif-Bold.ttf"); c.line([(8, 206), (66, 196)], R, 1.6)
for _ in range(900):
    px, py = random.gauss(110, 60), random.gauss(205, 34)
    c.circ(px, py, random.choice([0.4, 0.6, 0.9, 1.4]), WH)
for _ in range(300): c.circ(random.uniform(0, 400), random.uniform(190, 600), random.choice([0.4, 0.6]), WH)
# spices, orange, butter, sprinkles
for k in range(3):
    T = rot(356 + k * 7, 228 + k * 9, 0.5 + k * 0.2); c.poly([T(-22, -3), T(22, -3), T(22, 3), T(-22, 3)], BRN, DBR, 0.5); c.line([T(-22, 0), T(22, 0)], DBR, 0.6)
for px, py in ((322, 214), (386, 276)):                        # star anise
    c.star(px, py, 10, DBR, K, 0.3, n=8, inner=0.35)
    for a in range(8): c.circ(px + 6 * math.cos(a * .785 - 1.571), py + 6 * math.sin(a * .785 - 1.571), 1.1, OR)
ox, oy = 372, 548
c.circ(ox, oy, 30, OR, DBR, 0.7); c.circ(ox, oy, 26, BUF); 
for a in range(10): c.poly([(ox, oy), (ox + 24 * math.cos(a * .628 + .08), oy + 24 * math.sin(a * .628 + .08)), (ox + 24 * math.cos(a * .628 + .55), oy + 24 * math.sin(a * .628 + .55))], OR)
c.circ(ox, oy, 3, BUF)
for px, py in ((20, 420), (382, 340), (300, 520), (196, 462), (30, 250)):
    for _ in range(26): c.circ(random.gauss(px, 9), random.gauss(py, 7), 1.0, random.choice([R, G, B, WH, R]))
for k, col in enumerate((R, DG, K)):                           # raisins, a cherry, cloves
    for _ in range(9): c.ell(random.gauss(210, 12), random.gauss(228, 8), 2.6, 1.8, random.uniform(0, 3), DBR if k else R, K, 0.3)
# someone has been here: paw prints through the flour, and the paw itself coming back for more
for k in range(6):
    px, py = 46 + k * 25, 268 - k * 15 + (k % 2) * 10
    c.ell(px, py, 5, 4.2, 0, Y, DBR, 0.5)
    for d in (-0.9, -0.3, 0.3, 0.9): c.circ(px + 7.5 * math.cos(d - 0.55), py + 7.5 * math.sin(d - 0.55), 1.9, Y, DBR, 0.4)
c.poly([(0, 276), (22, 272), (34, 276), (38, 286), (32, 296), (0, 306)], K)
for d in (0, 1, 2): c.line([(30 + d * 2.5, 277 + d * 6), (36 + d * 1.5, 276 + d * 6.5)], WH, 0.6)
# the recipe card and the butter
T = rot(346, 172, 0.1)
c.poly([T(-48, -30), T(60, -30), T(60, 30), T(-48, 30)], WH, K, 0.5); c.poly([T(-48, -30), T(60, -30), T(60, -16), T(-48, -16)], R)
c.text(*T(4, -23), "ZIMTSTERNE", 10, WH, font="DejaVuSans-Bold.ttf")
for j in range(5): c.line([T(-40, -8 + j * 7.5), T(52 - (j * 17) % 30, -8 + j * 7.5)], B if j < 4 else R, 0.8)
T = rot(358, 334, 0.35)
c.poly([T(-32, -24), T(32, -24), T(32, 24), T(-32, 24)], WH, TIN, 0.6); c.poly([T(-20, -14), T(22, -14), T(22, 14), T(-20, 14)], mix(Y, WH, 0.35), BRN, 0.6)
c.poly([T(6, -14), T(22, -14), T(22, 14), T(6, 14)], BUF, BRN, 0.5); c.poly([T(-30, 4), T(-12, -2), T(-10, 2), T(-30, 8)], STEEL, K, 0.3)
c.save()

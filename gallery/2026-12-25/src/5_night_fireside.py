"""Night: the fire burning down, the house asleep around it, and the snow still falling outside."""
import math, random
from common import *
random.seed(2525)
ICE = mix(B, WH, 0.75); NB = mix(B, K, 0.45); DN = mix(B, K, 0.75); OR = mix(Y, R, 0.45); EMB = mix(R, K, 0.45); DRK = mix(R, K, 0.72); GLO = mix(OR, K, 0.35)
DG = mix(G, K, 0.6); BUF = mix(Y, WH, 0.5); BRN = mix(mix(R, Y, 0.45), K, 0.6)
c = C(K)
FX, FY = 286, 470                                              # the heart of the fire: everything is lit from here
# wallpaper: a faint trellis that only shows where the firelight reaches
for j in range(40):
    for i in range(28):
        x, y = i * 16 + (j % 2) * 8, j * 14; d = math.hypot(x - FX, y - FY + 120)
        if d < 250 and y < 452: c.star(x, y, 3.2, None, DRK if d > 150 else EMB, 0.45, n=4, inner=0.4)
# ---- the window: blue night, falling snow, a far roof with one light, and a visitor on the sill
wx0, wy0, wx1, wy1 = 26, 70, 176, 300
c.rect(wx0, wy0, wx1, wy1, NB)
c.poly([(wx0, 236)] + [(x, 232 - 14 * math.sin((x - wx0) * 0.03) - 5 * math.sin(x * 0.11)) for x in range(wx0, wx1 + 1, 4)] + [(wx1, wy1), (wx0, wy1)], ICE)
c.poly([(wx0, 262)] + [(x, 258 + 8 * math.sin((x - wx0) * 0.04 + 1)) for x in range(wx0, wx1 + 1, 4)] + [(wx1, wy1), (wx0, wy1)], WH)
for hx, hy, hw in ((58, 226, 30), (128, 218, 38)):             # two roofs under snow
    c.rect(hx, hy, hx + hw, hy + 22, DN); c.poly([(hx - 4, hy), (hx + hw / 2, hy - 16), (hx + hw + 4, hy)], WH, DN, 0.5); c.rect(hx + hw * 0.4, hy + 7, hx + hw * 0.4 + 6, hy + 15, Y)
    c.rect(hx + hw * 0.7, hy - 16, hx + hw * 0.7 + 5, hy - 6, DN); 
    for k in range(6): c.circ(hx + hw * 0.7 + 3 + k * 1.5, hy - 20 - k * 5, 1.5 + k * 0.5, mix(B, WH, 0.3))
for tx, ty, th in ((40, 250, 46), (108, 246, 60), (160, 254, 50)):   # firs
    for k in range(5): c.poly([(tx - th * (0.26 - k * 0.04), ty - k * th * 0.17), (tx + th * (0.26 - k * 0.04), ty - k * th * 0.17), (tx, ty - th * 0.3 - k * th * 0.17)], DN); c.line([(tx - th * (0.24 - k * 0.04), ty - k * th * 0.17 - 1), (tx, ty - th * 0.28 - k * th * 0.17)], WH, 1.1)
c.circ(146, 104, 13, WH); c.circ(141, 100, 12, NB)                   # a thin moon
for _ in range(260):
    x, y = random.uniform(wx0, wx1), random.uniform(wy0, wy1); c.circ(x, y, random.choice([0.6, 0.9, 1.3, 1.7]), WH)
for x in (wx0, 101, wx1): c.rect(x - 2.5, wy0, x + 2.5, wy1, DRK, None); c.line([(x + 2.5, wy0), (x + 2.5, wy1)], GLO, 0.8)
for y in (wy0, 146, 222, wy1): c.rect(wx0 - 2, y - 2.5, wx1 + 2, y + 2.5, DRK); c.line([(wx0, y + 2.5), (wx1, y + 2.5)], GLO, 0.6)
for (x0, x1) in ((wx0 + 3, 98), (104, wx1 - 3)):                     # snow heaped in the corners of the panes
    for yb in (143, 219, 297): c.poly([(x0, yb), (x0, yb - 9)] + bez((x0, yb - 9), (x0 + 12, yb - 3), ((x0 + x1) / 2, yb - 2.5), 6) + bez(((x0 + x1) / 2, yb - 2.5), (x1 - 12, yb - 3), (x1, yb - 9), 6) + [(x1, yb)], WH)
c.rect(wx0 - 12, wy1 + 2, wx1 + 12, wy1 + 10, DRK, GLO, 0.6)
c.robin(132, 296, 30, flip=-1, line=K)
for s_, x in ((-1, wx0 - 4), (1, wx1 + 4)):                         # curtains, their folds caught by the fire
    c.poly([(x - s_ * 4, wy0 - 14), (x + s_ * 30, wy0 - 14), (x + s_ * 34, 372), (x - s_ * 2, 372)], DRK)
    for k in range(6):
        fx = x + s_ * (k * 6); c.line([(fx, wy0 - 12), (fx + s_ * 2 * math.sin(k), 200), (fx + s_ * 3, 370)], EMB if k % 2 else R, 0.7 if s_ < 0 else 1.1)
c.rect(wx0 - 44, wy0 - 20, wx1 + 44, wy0 - 13, BRN, GLO, 0.6)
# ---- chimney breast, mantel, fire
c.rect(196, 0, 386, 300, mix(R, K, 0.86)); c.line([(196, 0), (196, 300)], EMB, 0.8)
for j in range(11):                                              # brick surround, brighter toward the opening
    for i in range(9):
        bx, by = 204 + i * 20 + (j % 2) * 10, 322 + j * 17
        if 232 < bx + 9 < 340 and by > 356: continue
        d = math.hypot(bx + 9 - FX, by + 7 - FY); c.rect(bx, by, bx + 18, by + 14, mix(R, K, min(0.85, 0.25 + d / 260)), K, 0.5)
c.rect(190, 300, 394, 320, BRN, K, 0.5); c.rect(184, 292, 400, 302, mix(BRN, OR, 0.3), K, 0.5); c.line([(190, 320), (394, 320)], OR, 1.4)
arch = [(236, 508)] + [(288 + 52 * math.cos(math.pi + t), 404 + 44 * math.sin(math.pi + t)) for t in [i * math.pi / 16 for i in range(17)]] + [(340, 508)]
c.poly(arch, K, OR, 1.2)
for k in range(9): c.line([(244 + k * 11, 372 + abs(k - 4) * 3), (244 + k * 11, 508)], mix(R, K, 0.8), 0.5)       # fire-back
for lx, ly, la, ll in ((262, 496, 0.12, 68), (270, 484, -0.2, 52), (300, 480, 0.3, 44)):                          # logs
    P = lambda u, v: (lx + u * math.cos(la) - v * math.sin(la), ly + u * math.sin(la) + v * math.cos(la))
    c.poly([P(0, -7), P(ll, -7), P(ll, 7), P(0, 7)], DRK, K, 0.5); c.line([P(2, -6), P(ll - 2, -6)], OR, 1.3)
    for u in range(6, int(ll), 9): c.line([P(u, -4), P(u + 4, 5)], R, 0.7); c.circ(*P(u + 2, 6), 1.1, Y)
    c.ell(*P(0, 0), 3.5, 7, la, EMB, OR, 0.6)
def flame(x, y, h, w, col, ph):
    c.poly([(x + w * math.sin(math.pi * t) * (1 - t * 0.5) * s_ + 0.35 * w * math.sin(t * 7 + ph) * t, y - h * t) for s_ in (-1, 1) for t in ([i / 14 for i in range(15)] if s_ < 0 else [i / 14 for i in range(14, -1, -1)])], col)
for k in range(9): flame(252 + k * 9, 492, random.uniform(50, 92), 11, R, k)
for k in range(8): flame(256 + k * 9, 492, random.uniform(36, 66), 8, OR, k * 2)
for k in range(7): flame(260 + k * 9, 492, random.uniform(24, 46), 5.5, Y, k * 3)
for k in range(5): flame(266 + k * 10, 492, random.uniform(10, 22), 3, WH, k)
for _ in range(40): c.circ(random.gauss(288, 22), random.uniform(380, 470), random.choice([0.6, 0.9]), random.choice([Y, OR, R]))
for x in (240, 336): c.rect(x - 2, 462, x + 2, 510, K, GLO, 0.5); c.circ(x, 458, 4.5, K, OR, 0.7)                # fire-dogs
# on and over the mantel
for k, (sx, col) in enumerate(((214, R), (252, G), (318, WH), (356, R))):                                         # four stockings
    c.poly([(sx, 320), (sx + 16, 320), (sx + 16, 352), (sx + 28, 360), (sx + 26, 370), (sx + 6, 370), (sx, 360)], col if col != WH else BUF, K, 0.6)
    c.rect(sx - 2, 318, sx + 18, 328, WH, K, 0.5)
    for v in range(334, 366, 7): c.line([(sx + 1, v), (sx + 15, v)], [WH, Y, R, G][k], 1.2)
    c.poly([(sx + 4, 318), (sx + 8, 310), (sx + 12, 318)], [Y, R, G, B][k], K, 0.4)
pts = [(190 + t * 204, 296 - 4 + 15 * abs(math.sin(t * math.pi * 3))) for t in [i / 60 for i in range(61)]]         # garland in three swags
for i, p in enumerate(pts):
    for a in (-2.2, -0.9, 0.4, 1.7, 2.8): c.line([p, (p[0] + 7 * math.cos(a + i), p[1] + 6 * math.sin(a + i))], G if i % 2 else DG, 0.9)
    if i % 5 == 2: c.circ(p[0], p[1] + 2, 2.2, R, K, 0.3)
for cx_ in (216, 368):                                           # candles
    c.rect(cx_ - 4, 256, cx_ + 4, 292, BUF, K, 0.5); c.rect(cx_ - 8, 288, cx_ + 8, 293, Y, K, 0.4)
    for r, col in ((26, DRK), (19, EMB), (12, GLO)): c.circ(cx_, 244, r, None, col, 0.7)
    c.ell(cx_, 246, 3.4, 8, 0, Y, OR, 0.6); c.ell(cx_, 249, 1.4, 3.6, 0, WH)
c.rect(270, 238, 312, 292, BRN, OR, 0.7); c.poly([(266, 238), (291, 222), (316, 238)], BRN, OR, 0.7); c.circ(291, 258, 14, BUF, K, 0.7)   # the clock: ten to midnight
for a in range(12): c.circ(291 + 11 * math.cos(a * .5236), 258 + 11 * math.sin(a * .5236), 0.7, K)
c.line([(291, 258), (289, 251)], K, 1.3); c.line([(291, 258), (281.5, 252.5)], K, 0.8); c.line([(291, 274), (291, 288)], Y, 1); c.circ(291, 288, 2.5, Y)
c.circ(291, 140, 54, None, DG, 9); c.circ(291, 140, 54, None, G, 3)                                              # a wreath above
for a in range(44):
    aa = a * 0.1428; x, y = 291 + 54 * math.cos(aa), 140 + 54 * math.sin(aa)
    for s_ in (-1, 1): c.line([(x, y), (x + 9 * math.cos(aa + 1.57 + s_ * 0.9), y + 9 * math.sin(aa + 1.57 + s_ * 0.9))], G if a % 2 else mix(G, Y, 0.3), 0.9)
    if a % 4 == 0: c.circ(x, y, 2.6, R, K, 0.3); c.circ(x - 0.8, y - 0.8, 0.7, WH)
c.poly([(291, 190), (274, 180), (276, 204), (291, 196), (306, 204), (308, 180)], R, K, 0.5); c.poly([(285, 198), (278, 226), (290, 218)], R, K, 0.5); c.poly([(297, 198), (304, 226), (292, 218)], R, K, 0.5)
# ---- floor: boards running to the hearth, light fanning out across them; a rug
c.rect(0, 452, 196, 456, BRN); c.line([(0, 452), (196, 452)], GLO, 0.6)
c.rect(196, 510, 400, 522, EMB, OR, 0.6)
for k in range(-18, 30):
    xa = FX + k * 9; xb = FX + k * 34
    for i in range(24):
        t0, t1 = i / 24, (i + 0.7) / 24; y0, y1 = 524 + 76 * t0, 524 + 76 * t1; xm = xa + (xb - xa) * t0; d = math.hypot(xm - FX, (y0 - 500) * 2)
        if xm < -5 or xm > 405: continue
        c.line([(xm, y0), (xa + (xb - xa) * t1, y1)], OR if d < 70 else (EMB if d < 150 else DRK), 0.7)
for k in range(13):
    y = 458 + k * 5.2 + k * k * 0.42; 
    c.line([(0, y), (192, y)], DRK if k % 2 else mix(R, K, 0.85), 0.5)
rug = lambda r: [(150 + 150 * r * math.cos(t), 556 + 34 * r * math.sin(t)) for t in [i * 6.283 / 60 for i in range(60)]]
c.poly(rug(1), EMB, OR, 1); c.poly(rug(0.62), mix(R, K, 0.25)); c.poly(rug(0.86), None, Y, 0.8); c.poly(rug(0.7), None, K, 0.8)
for a in range(40): c.star(150 + 117 * math.cos(a * .157), 556 + 26.5 * math.sin(a * .157), 3, None, Y if math.cos(a * .157) > 0.2 else K, 0.6, n=4, inner=0.4)
for a in range(60): c.line([(150 + 150 * math.cos(a * .1047), 556 + 34 * math.sin(a * .1047)), (150 + 157 * math.cos(a * .1047), 556 + 36.5 * math.sin(a * .1047))], BUF if math.cos(a * .1047) > 0.5 else EMB, 0.6)
# the cat, asleep in the warm, rim-lit
cat = [(196 + 34 * math.cos(t), 546 + 15 * math.sin(t)) for t in [i * 6.283 / 40 for i in range(40)]]
c.poly(cat, K, OR, 0.8); c.line([(196 + 34 * math.cos(t), 546 + 15 * math.sin(t)) for t in [-1.9 + i * 0.1 for i in range(26)]], OR, 1.4)
c.circ(170, 548, 11, K, OR, 0.8); c.line([(170 + 11 * math.cos(t), 548 + 11 * math.sin(t)) for t in [-2.2 + i * 0.15 for i in range(12)]], OR, 1.1)
c.poly([(162, 541), (164, 530), (171, 538)], K, OR, 0.6); c.poly([(172, 538), (179, 531), (180, 542)], K, OR, 0.6)
c.line(bez((228, 552), (222, 566), (176, 562), 10), K, 5); c.line(bez((228, 552), (222, 567), (176, 564), 10), OR, 0.8); c.line([(164, 550), (169, 551)], GLO, 0.6)
# the armchair with its back to us, a blanket, two slippered feet; cocoa on the floor
ax, ay = 62, 560
c.poly([(ax - 52, ay + 40), (ax - 56, ay - 70), (ax - 40, ay - 112), (ax + 22, ay - 116), (ax + 44, ay - 78), (ax + 50, ay + 40)], mix(R, K, 0.8), EMB, 1)
c.line(bez((ax + 22, ay - 116), (ax + 46, ay - 104), (ax + 44, ay - 78), 8) + [(ax + 50, ay + 40)], OR, 1.6)
c.line(bez((ax - 40, ay - 112), (ax - 10, ay - 122), (ax + 22, ay - 116), 8), EMB, 1)
c.poly([(ax + 30, ay - 30), (ax + 74, ay - 36), (ax + 78, ay - 20), (ax + 50, ay + 4)], K); c.line([(ax + 30, ay - 30), (ax + 74, ay - 36), (ax + 78, ay - 20)], OR, 1.4)         # arm
for k in range(5): c.line([(ax - 38 + k * 14, ay - 100), (ax - 40 + k * 15, ay + 30)], K, 0.7); c.circ(ax - 32 + k * 14, ay - 60 + (k % 2) * 24, 1.6, OR)
c.poly([(ax + 46, ay - 14), (ax + 96, ay - 4), (ax + 100, ay + 8), (ax + 50, ay + 6)], DRK, EMB, 0.6)                                                                         # blanketed legs
for k in range(6): c.line([(ax + 50 + k * 8, ay - 12 + k * 1.6), (ax + 52 + k * 8, ay + 6)], R if k % 2 else GLO, 1)
c.ell(ax + 106, ay + 2, 9, 5, 0.2, R, OR, 0.7); c.ell(ax + 104, ay + 12, 9, 5, 0.1, EMB, OR, 0.6)
c.circ(ax + 20, ay - 124, 12, K); c.line([(ax + 20 + 12 * math.cos(t), ay - 124 + 12 * math.sin(t)) for t in [-1.3 + i * 0.15 for i in range(14)]], OR, 1.2)                 # a nodding head
c.rect(262, 562, 276, 578, WH, K, 0.5); c.line(bez((276, 566), (283, 570), (276, 575), 5), WH, 1.2); c.ell(269, 562, 7, 2.2, 0, BRN, K, 0.4)
for k in range(3): c.line(bez((266 + k * 3, 556), (262 + k * 3, 548), (267 + k * 3, 540), 5), GLO, 0.5)
c.save()

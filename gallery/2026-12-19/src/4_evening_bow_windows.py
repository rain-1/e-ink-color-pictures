"""Evening: a shopfront at dusk - two bow windows of small panes, everything in them for sale, noses against the glass."""
import math, random
from common import *
random.seed(19)
IND = mix(B, K, 0.5); DEEP = mix(B, K, 0.75); OR = mix(Y, R, 0.5); ICE = mix(B, WH, 0.6); BROWN = mix(mix(R, Y, 0.4), K, 0.55)
BUFF = mix(Y, WH, 0.5); DG = mix(G, K, 0.45); PINK = mix(R, WH, 0.5); GOLD = mix(Y, R, 0.15); WARM = mix(Y, WH, 0.25); DR = mix(R, K, 0.4)
c = C(vgrad([(0, IND), (0.06, mix(B, R, 0.35)), (0.1, OR), (0.12, B), (1, B)]))
# roofline: parapet, stacks, pots, smoke against the last of the light
for sx, n in ((30, 4), (168, 3), (300, 5)):
    c.rect(sx, 26, sx + n * 9 + 4, 66, DEEP, K, 0.6)
    for k in range(n):
        c.poly([(sx + 3 + k * 9, 26), (sx + 4 + k * 9, 10), (sx + 9 + k * 9, 10), (sx + 10 + k * 9, 26)], K); c.rect(sx + 3 + k * 9, 8, sx + 10 + k * 9, 11, K)
    for k in range(10): c.circ(sx + 10 + k * 5 + 3 * math.sin(k), 4 - k * 1.5, 3 + k * 0.6, mix(B, WH, 0.35))
c.rect(0, 58, 400, 70, DEEP, K, 0.6); c.line([(0, 58), (400, 58)], WH, 1.4)                         # snow on the coping
# upper wall: brick courses in the blue
for k in range(0, 46):
    y = 70 + k * 5.2; c.line([(0, y), (400, y)], IND, 0.5)
    for x in range(-6 + (k % 2) * 7, 400, 14): c.line([(x, y), (x, y + 5.2)], IND, 0.4)
def sash(x, y, w, h, lit, who):
    c.rect(x - 4, y - 4, x + w + 4, y + h + 6, DEEP, K, 0.6)
    c.rect(x, y, x + w, y + h, WARM if lit else K)
    if lit:
        for s in (0, 1):                                              # looped curtains
            x0 = x if s == 0 else x + w; d = 1 if s == 0 else -1
            c.poly([(x0, y), (x0 + d * w * 0.42, y), (x0 + d * w * 0.12, y + h * 0.55), (x0 + d * w * 0.2, y + h), (x0, y + h)], R, DR, 0.5)
            for q in range(1, 4): c.line([(x0 + d * w * 0.1 * q, y), (x0 + d * w * 0.03 * q, y + h * 0.55)], DR, 0.4)
        if who == "tree":
            for q in range(4): c.poly([(x + w / 2 - 4 - q * 2.6, y + h * 0.5 + q * 7), (x + w / 2, y + h * 0.26 + q * 7), (x + w / 2 + 4 + q * 2.6, y + h * 0.5 + q * 7)], DG)
            for q in range(7): c.circ(x + w / 2 + random.uniform(-8, 8), y + h * 0.45 + q * 4, 1.1, random.choice([R, Y, WH]))
            c.circ(x + w / 2, y + h * 0.24, 1.6, Y, K, 0.3)
        else: c.person(x + w * 0.5, y + h + 8, h * 0.62, who, K, K)
    else:
        c.line([(x + 3, y + h - 4), (x + w * 0.4, y + 3)], IND, 0.6); c.line([(x + 9, y + h - 4), (x + w * 0.55, y + 3)], IND, 0.4)
    for q in (1, 2): c.line([(x + w * q / 3, y), (x + w * q / 3, y + h)], DEEP, 1.2)
    for q in (1, 2, 3): c.line([(x, y + h * q / 4), (x + w, y + h * q / 4)], DEEP, 1.2 if q != 2 else 2.6)
    c.rect(x - 7, y + h + 4, x + w + 7, y + h + 9, DEEP, K, 0.5); c.line([(x - 7, y + h + 4), (x + w + 7, y + h + 4)], WH, 1.5)   # snow on the sill
    c.poly([(x - 5, y - 4), (x + w / 2, y - 12), (x + w + 5, y - 4)], DEEP, K, 0.5)
sash(34, 98, 62, 104, True, "woman"); sash(168, 98, 62, 104, False, None); sash(302, 98, 62, 104, True, "tree")
c.robin(190, 207, 14, WH)                                              # on the dark window's sill
# hanging sign with a goose, on an iron bracket
c.line([(250, 236), (292, 236)], K, 1.6); c.line([(250, 252), (270, 236)], K, 1.0)
for q in range(3): c.circ(258 + q * 10, 232, 3, None, K, 0.8)
c.line([(262, 236), (262, 244)], K, 0.8); c.line([(286, 236), (286, 244)], K, 0.8)
c.rect(254, 244, 294, 284, WH, K, 1.0); c.rect(257, 247, 291, 281, None, R, 0.7)
c.ell(272, 268, 10, 6.5, 0, WH, K, 0.8); c.line([(280, 266), (284, 256), (283, 252)], K, 2.6); c.line([(280, 266), (284, 256), (283, 252)], WH, 1.4); c.poly([(283, 251), (289, 252), (283, 254)], OR, K, 0.3)
c.line([(270, 274), (270, 279)], OR, 0.9); c.line([(275, 274), (275, 279)], OR, 0.9)
# fascia and lettering
c.rect(0, 296, 400, 304, DEEP, K, 0.6); c.line([(0, 296), (400, 296)], WH, 1.6)
c.rect(0, 304, 400, 338, K); c.rect(6, 308, 394, 334, None, GOLD, 0.7)
c.text(200, 321, "CRUMB & HOLLY", 19, GOLD, font="DejaVuSerif-Bold.ttf", spacing=2.2)
for x in (20, 380): c.circ(x, 321, 5, None, GOLD, 0.8); c.circ(x, 321, 1.5, GOLD)
c.rect(0, 338, 400, 546, DEEP)
# ---- bow windows
def bow(cx, top, bot, RW, rowfn):
    th = [-1.25 + 2.5 * k / 6 for k in range(7)]; bulge = 9
    X = lambda t: cx + RW * math.sin(t) / math.sin(1.25); Yb = lambda t, y: y + bulge * math.cos(t)
    fine = [-1.25 + 2.5 * k / 40 for k in range(41)]
    c.poly([(X(t), Yb(t, top)) for t in fine] + [(X(t), Yb(t, bot)) for t in fine[::-1]], Y)
    rows = 4; rh = (bot - top) / rows
    for r in range(rows):
        yb = top + (r + 1) * rh
        for k in range(6):
            tm = (th[k] + th[k + 1]) / 2; x0, x1 = X(th[k]) + 1.5, X(th[k + 1]) - 1.5
            rowfn(r, k, x0, x1, Yb(tm, yb) - 1.5, rh)
        c.line([(X(t), Yb(t, yb)) for t in fine], BROWN, 2.6)          # shelf that is also a glazing bar
    for t in th: c.line([(X(t), Yb(t, top)), (X(t), Yb(t, bot))], DEEP, 2.4 if abs(t) > 1.2 else 1.5)
    for y, w in ((top, 4.5), (bot, 5)): c.line([(X(t), Yb(t, y)) for t in fine], DEEP, w)
    c.line([(X(t), Yb(t, top) - 3.5) for t in fine], WH, 1.8)          # snow on the head of the bow
    base = [(X(t) * 1 + (X(t) - cx) * 0.02, Yb(t, bot) + 2) for t in fine]
    c.poly(base + [(cx + RW + 2, 546), (cx - RW - 2, 546)], IND, K, 0.6)
    for k in range(1, 6): c.line([(X(th[k]), Yb(th[k], bot) + 4), (X(th[k]), 544)], DEEP, 0.8)
def toys(r, k, x0, x1, yb, rh):
    m = (x0 + x1) / 2; w = x1 - x0; v = (r * 6 + k) % 8
    if w < 12: v = 7
    if v == 0:                                                         # drum
        c.rect(m - 7, yb - 13, m + 7, yb, R, K, 0.5); c.line([(m - 7, yb - 10), (m + 7, yb - 10)], Y, 1.2); c.line([(m - 7, yb - 3), (m + 7, yb - 3)], Y, 1.2)
        for q in range(-2, 3): c.line([(m + q * 3, yb - 10), (m + q * 3 + 1.5, yb - 3)], WH, 0.5)
    elif v == 1:                                                       # toy soldier
        c.rect(m - 2.5, yb - 14, m + 2.5, yb - 5, R, K, 0.4); c.rect(m - 2.5, yb - 5, m + 2.5, yb, B); c.circ(m, yb - 17, 2.6, PINK, K, 0.3); c.rect(m - 2.6, yb - 25, m + 2.6, yb - 18, K); c.line([(m + 5, yb), (m + 5, yb - 22)], K, 0.7)
    elif v == 2:                                                       # rocking horse
        c.line([(m - 9 + q, yb - 1 - 2.5 * math.cos((q - 9) / 6)) for q in range(19)], R, 1.4); c.ell(m, yb - 11, 6.5, 3.6, 0, WH, K, 0.5)
        c.poly([(m + 4, yb - 13), (m + 8, yb - 21), (m + 12, yb - 18), (m + 8, yb - 12)], WH, K, 0.5); c.line([(m - 4, yb - 8), (m - 6, yb - 2)], K, 1.0); c.line([(m + 4, yb - 8), (m + 6, yb - 2)], K, 1.0); c.line([(m - 6, yb - 12), (m - 10, yb - 6)], K, 1.2)
    elif v == 3:                                                       # jars of sweets
        for q in (-1, 1):
            jx = m + q * 5.5; c.rect(jx - 4, yb - 16, jx + 4, yb, WH, K, 0.4); c.rect(jx - 3, yb - 19, jx + 3, yb - 16, K)
            for _ in range(9): c.circ(jx + random.uniform(-2.6, 2.6), yb - random.uniform(1.5, 13), 1.1, random.choice([R, G, OR, PINK, B]))
    elif v == 4:                                                       # doll
        c.poly([(m - 7, yb), (m - 2.5, yb - 13), (m + 2.5, yb - 13), (m + 7, yb)], random.choice([G, PINK, B]), K, 0.4); c.circ(m, yb - 16.5, 3.2, PINK, K, 0.3); c.line([(m - 3.5, yb - 18.5), (m + 3.5, yb - 18.5)], BROWN, 1.6); c.line([(m - 6, yb - 3), (m + 6, yb - 3)], WH, 0.7)
    elif v == 5:                                                       # ball and spinning top
        c.circ(m - 5, yb - 5.5, 5.5, R, K, 0.4); c.line([(m - 10, yb - 5.5), (m, yb - 5.5)], WH, 1.2); c.poly([(m + 3, yb - 9), (m + 11, yb - 9), (m + 7, yb)], G, K, 0.4); c.line([(m + 7, yb - 9), (m + 7, yb - 14)], K, 0.9)
    elif v == 6:                                                       # ark
        c.poly([(m - 10, yb - 6), (m + 10, yb - 6), (m + 7, yb), (m - 7, yb)], BROWN, K, 0.4); c.rect(m - 6, yb - 13, m + 6, yb - 6, WH, K, 0.4); c.poly([(m - 7.5, yb - 13), (m, yb - 19), (m + 7.5, yb - 13)], R, K, 0.4)
    else:                                                              # sugar canes in a glass
        for q in (-2, 1): c.line([(m + q, yb), (m + q, yb - 16), (m + q + 3, yb - 18)], R, 1.4); c.line([(m + q, yb - 4), (m + q, yb - 8)], WH, 1.4)
def larder(r, k, x0, x1, yb, rh):
    m = (x0 + x1) / 2; w = x1 - x0
    if r == 0:                                                         # geese and hares hung from the rail
        if k % 2 == 0 or w < 12:
            c.line([(m, yb - rh + 6), (m, yb - rh + 12)], K, 0.6); c.ell(m, yb - 16, 4.6, 9.5, 0, WH, K, 0.5); c.line([(m, yb - 6), (m + 1, yb - 1)], WH, 1.6); c.circ(m + 1, yb - 1, 1.3, OR)
        else:
            c.line([(m, yb - rh + 6), (m, yb - rh + 12)], K, 0.6); c.ell(m, yb - 15, 3.6, 10, 0, BROWN, K, 0.5); c.line([(m - 2, yb - 5), (m - 3, yb - 1)], BROWN, 1.1); c.line([(m + 2, yb - 5), (m + 3, yb - 1)], BROWN, 1.1)
        for q in range(-1, 2): c.ell(x0 + w * (q + 1.5) / 3, yb - rh + 8, 2.6, 1.2, 0.5 * q, DG); c.circ(m + q * 2, yb - rh + 9.5, 0.9, R)   # holly along the top
    elif r == 1:                                                       # plum puddings with their sprigs
        n = 2 if w > 15 else 1
        for q in range(n):
            px = m + (q - (n - 1) / 2) * 11; c.circ(px, yb - 6.5, 6, K); c.poly([(px - 5, yb - 9), (px - 2.5, yb - 6), (px, yb - 9), (px + 2.5, yb - 6), (px + 5, yb - 9), (px + 3, yb - 12), (px - 3, yb - 12)], WH)
            c.ell(px - 1.5, yb - 14, 2.4, 1.1, -0.5, G); c.ell(px + 1.5, yb - 14, 2.4, 1.1, 0.5, G); c.circ(px, yb - 13, 1.0, R)
            for d in ((-3, -3), (2.5, -2), (0, -5)): c.circ(px + d[0], yb + d[1] - 1, 0.6, BUFF)
    elif r == 2:                                                       # pyramids of oranges and apples
        col = [OR, R, OR, G, OR, R][k]; n = 4 if w > 15 else 2
        for a in range(n):
            for b in range(n - a): c.circ(m + (b - (n - a - 1) / 2) * 4.4, yb - 2.3 - a * 3.9, 2.2, col, K, 0.3)
    else:                                                              # cheeses, loaves, a ham
        if k % 3 == 0: c.rect(m - 7, yb - 9, m + 7, yb, GOLD, K, 0.5); c.poly([(m, yb - 9), (m + 7, yb - 9), (m + 7, yb - 3)], WH, K, 0.3); c.rect(m - 6, yb - 15, m + 5, yb - 9, R, K, 0.4)
        elif k % 3 == 1: c.ell(m, yb - 6, 8, 5.5, 0, mix(OR, K, 0.2), K, 0.5); [c.line([(m - 4 + q * 4, yb - 9), (m - 2 + q * 4, yb - 4)], BUFF, 0.8) for q in range(3)]
        else: c.ell(m - 1, yb - 7, 6.5, 7, 0.4, PINK, K, 0.5); c.line([(m + 3, yb - 12), (m + 8, yb - 17)], WH, 2.0); c.ell(m - 2, yb - 6, 3, 3.4, 0.4, R)
bow(96, 352, 476, 82, toys); bow(304, 352, 476, 82, larder)
# door between them: fanlight, wreath, light on the step
c.rect(180, 350, 220, 546, K, DEEP, 1.0); c.rect(184, 354, 216, 378, Y, K, 0.6)
for q in range(1, 5): c.line([(200, 378), (200 + 20 * math.cos(math.pi * q / 5), 378 - 22 * math.sin(math.pi * q / 5))], K, 0.7)
c.rect(184, 384, 216, 542, DG, K, 0.7); c.rect(188, 390, 212, 450, WARM, K, 0.6); c.line([(200, 390), (200, 450)], K, 0.8); c.line([(188, 420), (212, 420)], K, 0.8)
c.circ(200, 478, 9, G, K, 0.5); c.circ(200, 478, 5, DG); [c.circ(200 + 7 * math.cos(q), 478 + 7 * math.sin(q), 1.1, R) for q in range(0, 6)]; c.poly([(196, 486), (200, 490), (204, 486), (203, 494), (197, 494)], R)
c.circ(211, 504, 1.8, GOLD, K, 0.4); c.rect(188, 510, 212, 538, mix(G, K, 0.25), K, 0.5)
# pavement: snow, light spilling from the windows, the watchers
c.rect(0, 546, 400, 600, ICE)
for cx in (96, 304, 200): c.poly([(cx - (70 if cx != 200 else 16), 546), (cx + (70 if cx != 200 else 16), 546), (cx + (96 if cx != 200 else 26), 600), (cx - (96 if cx != 200 else 26), 600)], BUFF)
for _ in range(260): x = random.uniform(0, 400); y = random.uniform(548, 600); c.line([(x, y), (x + random.uniform(3, 9), y)], random.choice([WH, WH, B, mix(B, WH, 0.3)]), 0.6)
c.line([(0, 546), (400, 546)], WH, 2.0)
c.person(54, 590, 86, "man", K, K, 1, R); c.person(90, 592, 72, "woman", IND, K, -1, R)
c.person(124, 588, 46, "child", K, K, 1, G); c.person(146, 590, 40, "child", DR, K, -1, Y)
c.person(322, 592, 76, "woman", DG, K, 1, WH); c.person(356, 588, 50, "child", K, K, -1, R)
dx, dy = 250, 590                                                      # a terrier waiting
c.ell(dx, dy - 9, 10, 5, 0, WH, K, 0.6); c.circ(dx + 10, dy - 14, 4.4, WH, K, 0.6); c.poly([(dx + 8, dy - 17), (dx + 9, dy - 22), (dx + 12, dy - 18)], K); c.circ(dx + 14, dy - 13, 0.9, K); c.ell(dx - 3, dy - 10, 4, 3, 0, BROWN)
for q in (-7, -4, 5, 8): c.line([(dx + q, dy - 5), (dx + q, dy)], K, 1.6)
c.line([(dx - 10, dy - 11), (dx - 14, dy - 18)], K, 1.6)
for _ in range(170): c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([0.6, 0.8, 1.1]), WH)     # first flakes
c.save()

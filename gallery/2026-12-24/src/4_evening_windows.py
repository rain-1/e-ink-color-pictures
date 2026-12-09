"""Evening: one side of the street at six o'clock — sixteen lit windows, sixteen ways of waiting."""
import math, random
from common import *
random.seed(18)
ICE = mix(B, WH, 0.8); SH = mix(B, WH, 0.5); DB = mix(B, K, 0.4); IND = mix(B, K, 0.7); BRN = mix(mix(R, Y, 0.45), K, 0.5)
OR = mix(Y, R, 0.45); DG = mix(G, K, 0.45); LAMP = mix(Y, WH, 0.3); PINK = mix(R, WH, 0.5)
c = C(B)
# three houses: brick courses, quoins, a dark strip of sky and the snowed eaves
HX = [(0, 128, B), (128, 272, B), (272, 400, B)]
for j in range(60):
    y = 40 + j * 9.4
    for i in range(24):
        x = i * 17.5 + (j % 2) * 8.7; c.line([(x, y), (x + 12, y)], DB if (i + j) % 3 else SH, 0.5)
for x in (128, 272):
    c.rect(x - 3, 30, x + 3, 600, DB, K, 0.4)
    for j in range(0, 60, 2): c.rect(x - 6, 40 + j * 9.4, x + 6, 40 + j * 9.4 + 7, B, K, 0.4)
c.rect(0, 0, 400, 30, IND)
for _ in range(60): c.circ(random.uniform(0, 400), random.uniform(0, 26), random.choice([0.4, 0.6, 0.9]), WH)
for x0, x1, yy in ((0, 128, 34), (128, 272, 28), (272, 400, 36)):
    c.rect(x0, yy - 4, x1, yy + 8, DB, K, 0.5)
    c.poly([(x0, yy - 4)] + [(x0 + (x1 - x0) * i / 20, yy - 9 - 2.5 * math.sin(i * 1.3 + x0)) for i in range(21)] + [(x1, yy - 4)], WH, K, 0.4)
    for i in range(int((x1 - x0) / 5)): c.poly([(x0 + i * 5 + 1, yy + 8), (x0 + i * 5 + 4, yy + 8), (x0 + i * 5 + 2.5, yy + 10 + random.uniform(2, 11))], WH)
    cx_ = (x0 + x1) / 2 + 20; c.rect(cx_ - 9, yy - 30, cx_ + 9, yy - 8, mix(R, K, 0.4), K, 0.5); c.rect(cx_ - 11, yy - 33, cx_ + 11, yy - 28, WH, K, 0.4)
    for k in range(9): c.circ(cx_ + k * 2.2 + 2 * math.sin(k), yy - 36 - k * 4, 2 + k * 0.7, SH)
def fig(x, y, h, arms=((-.25, .1), (.25, .1)), sit=False, col=K, skirt=False, head=True):
    """small silhouette person; x,y feet (or seat), arms as hand offsets from the shoulder in units of h"""
    hip = y - (0 if sit else h * 0.45); sh = hip - h * 0.36
    if sit: c.line([(x, hip), (x + h * 0.26, hip), (x + h * 0.27, hip + h * 0.4)], col, h * 0.11)
    else: c.line([(x - h * 0.06, hip), (x - h * 0.08, y)], col, h * 0.09); c.line([(x + h * 0.06, hip), (x + h * 0.08, y)], col, h * 0.09)
    c.poly([(x - h * (0.2 if skirt else 0.11), hip + (h * 0.2 if skirt else 0)), (x + h * (0.2 if skirt else 0.11), hip + (h * 0.2 if skirt else 0)), (x + h * 0.12, sh), (x - h * 0.12, sh)], col)
    for s_, (dx, dy) in zip((-1, 1), arms): c.line([(x + s_ * h * 0.1, sh + h * 0.03), (x + (s_ * 0.1 + dx * 0.5) * h + s_ * h * 0.03, sh + dy * h * 0.5 + h * 0.08), (x + (s_ * 0.1 + dx) * h, sh + dy * h)], col, h * 0.07)
    if head: c.circ(x, sh - h * 0.11, h * 0.1, col)
    return (x + (0.1 + arms[1][0]) * h, sh + arms[1][1] * h)
def tree(x, y, h):
    c.rect(x - 1.5, y - h * 0.12, x + 1.5, y, BRN)
    for k in range(5): c.poly([(x - h * (0.3 - k * 0.05), y - h * (0.1 + k * 0.17)), (x + h * (0.3 - k * 0.05), y - h * (0.1 + k * 0.17)), (x, y - h * (0.38 + k * 0.17))], G if k % 2 else DG, K, 0.3)
    for k in range(9): c.circ(x + h * 0.2 * math.sin(k * 2.1), y - h * (0.14 + k * 0.08), 1.5, R if k % 2 else WH, K, 0.25)
def scene(k, x, y, w, h):
    f = y + h; L = lambda u, v: (x + u * w, y + v * h)
    if k == 0:   tree(x + w * 0.62, f, h * 0.86); p = fig(x + w * 0.24, f, h * 0.6, ((-.2, .2), (.3, -.32))); c.star(p[0], p[1] - 3, 4.5, R, K, 0.3, folds=OR)
    elif k == 1:                                                # cat and geranium on the sill
        c.ell(x + w * 0.38, f - 11, 11, 11, 0, K); c.circ(x + w * 0.38, f - 26, 7, K); c.poly([L(.27, 0), (x + w * .28, f - 38), (x + w * .36, f - 31)], K); c.poly([(x + w * .4, f - 31), (x + w * .48, f - 38), (x + w * .49, f - 28)], K)
        c.line(bez((x + w * .5, f - 3), (x + w * .75, f - 2), (x + w * .7, f - 18)), K, 2.5); c.rect(x + w * .72, f - 12, x + w * .9, f, R, K, 0.4)
        for a in range(5): c.line([(x + w * .81, f - 12), (x + w * .81 + 12 * math.cos(-1.57 + (a - 2) * .5), f - 12 + 22 * math.sin(-1.57 + (a - 2) * .5))], DG, 1); c.circ(x + w * .81 + 12 * math.cos(-1.57 + (a - 2) * .5), f - 12 + 22 * math.sin(-1.57 + (a - 2) * .5), 3.2, R)
    elif k == 2:                                                # a child with a telescope pointed at the sky
        fig(x + w * 0.3, f, h * 0.5, ((.1, -.05), (.34, -.2))); c.poly([L(.38, .5), L(.9, .14), L(.93, .2), L(.4, .55)], BRN, K, 0.4)
        c.line([L(.62, .38), L(.55, 1)], K, 1.2); c.line([L(.62, .38), L(.72, 1)], K, 1.2); c.star(*L(.2, .2), 4, WH, K, 0.3, n=5)
    elif k == 3:                                                # upright piano
        c.rect(x + w * 0.5, f - h * 0.55, x + w * 0.92, f, K); c.rect(x + w * 0.4, f - h * 0.34, x + w * 0.55, f - h * 0.29, WH, K, 0.4); c.rect(x + w * 0.56, f - h * 0.5, x + w * 0.86, f - h * 0.36, BRN)
        c.rect(x + w * 0.16, f - h * 0.22, x + w * 0.36, f - h * 0.18, K); c.line([L(.2, .8), L(.2, 1)], K, 1.5); c.line([L(.33, .8), L(.33, 1)], K, 1.5)
        fig(x + w * 0.25, f - h * 0.22, h * 0.56, ((.1, .2), (.26, .22)), sit=True, col=R)
        c.rect(x + w * .6, f - h * .66, x + w * .82, f - h * .55, WH, K, 0.3)
        for i in range(3): c.circ(x + w * (0.3 + i * 0.12), y + h * (0.22 - i * 0.05), 2, K); c.line([(x + w * (0.3 + i * 0.12) + 2, y + h * (0.22 - i * 0.05)), (x + w * (0.3 + i * 0.12) + 2, y + h * (0.1 - i * 0.05))], K, 0.6)
    elif k == 4:                                                # candle arch
        pts = [(x + w * 0.5 + w * 0.4 * math.cos(math.pi * t), f - 6 - h * 0.42 * math.sin(math.pi * t)) for t in [i / 16 for i in range(17)]]
        c.line(pts, BRN, 3); c.rect(x + w * .08, f - 7, x + w * .92, f, BRN, K, 0.4)
        for p in pts[1:-1:2]: c.rect(p[0] - 1.3, p[1] - 10, p[0] + 1.3, p[1], WH, K, 0.3); c.ell(p[0], p[1] - 13.5, 2, 3.4, 0, OR); c.ell(p[0], p[1] - 12.8, 1, 2, 0, WH)
        tree(x + w * 0.5, f - 7, h * 0.3); fig(x + w * .3, f - 7, h * .2, col=K); fig(x + w * .7, f - 7, h * .2, col=K)
    elif k == 5:                                                # laying the table
        c.poly([L(.3, .66), L(.98, .66), L(.98, .86), L(.3, .86)], WH, K, 0.4); c.line([L(.3, .72), L(.98, .72)], R, 1); c.line([L(.4, .86), L(.4, 1)], K, 1.5); c.line([L(.9, .86), L(.9, 1)], K, 1.5)
        p = fig(x + w * .18, f, h * .62, ((.0, .25), (.3, .12)), skirt=True, col=DG); c.ell(p[0] + 4, p[1] - 2, 8, 2.5, 0, WH, K, 0.4); c.ell(p[0] + 4, p[1] - 6, 5.5, 4, 0, BRN, K, 0.3)
        c.line([L(.65, 0), L(.65, .2)], K, 0.6); c.poly([L(.5, .32), L(.8, .32), L(.72, .2), L(.58, .2)], R, K, 0.4)
        for u in (.5, .66, .82): c.rect(x + w * u - 1, f - h * .34 - 9, x + w * u + 1, f - h * .34, WH, K, 0.3); c.ell(x + w * u, f - h * .34 - 12, 1.6, 2.8, 0, OR)
    elif k == 6:                                                # wrapping
        c.rect(x + w * .1, f - h * .3, x + w * .9, f - h * .25, K); c.line([L(.2, .75), L(.2, 1)], K, 1.5); c.line([L(.8, .75), L(.8, 1)], K, 1.5)
        fig(x + w * .5, f, h * .64, ((-.26, .26), (.2, .26)), col=mix(B, K, 0.2))
        for u, col, s_ in ((.24, R, 9), (.72, G, 7), (.86, WH, 5)): c.rect(x + w * u - s_, f - h * .3 - s_ * 1.3, x + w * u + s_, f - h * .3, col, K, 0.4); c.line([(x + w * u, f - h * .3 - s_ * 1.3), (x + w * u, f - h * .3)], Y if col != WH else R, 1.4); c.circ(x + w * u, f - h * .3 - s_ * 1.3 - 1.5, 2.2, Y if col != WH else R, K, 0.3)
        c.line(bez(L(.4, .7), L(.55, .5), L(.7, .72)), R, 0.9)
    elif k == 7:                                                # bunk beds, the top one awake
        for u in (.08, .92): c.line([L(u, .12), L(u, 1)], K, 2.2)
        for v in (.4, .8): c.rect(x + w * .08, y + h * v, x + w * .92, y + h * v + 4, K); c.poly([L(.14, v), L(.86, v)] + bez(L(.86, v - .1), L(.5, v - .16), L(.3, v - .08), 6), R if v < .5 else SH, K, 0.4)
        c.circ(*L(.22, .29), 6, K); c.circ(*L(.2, .28), 1, WH); c.circ(*L(.25, .28), 1, WH); c.ell(*L(.2, .71), 6.5, 5, 0, K)
        for i in range(5): c.line([L(.7, .44 + i * .1), L(.8, .44 + i * .1)], K, 1.1)
        c.line([L(.7, .4), L(.7, 1)], K, 1.1); c.line([L(.8, .4), L(.8, 1)], K, 1.1)
    elif k == 8:                                                # armchair and knitting
        c.poly([L(.2, .5), L(.5, .5), L(.52, .78), L(.72, .78), L(.72, 1), L(.2, 1)], R, K, 0.5); fig(x + w * .44, f - h * .25, h * .56, ((.2, .2), (.26, .16)), sit=True)
        c.line([L(.62, .52), L(.84, .64)], K, 0.6); c.line([L(.62, .6), L(.84, .5)], K, 0.6); c.poly([L(.66, .58), L(.8, .58), L(.8, .86), L(.68, .84)], G, K, 0.3)
        c.circ(*L(.86, .95), 4.5, G, K, 0.4); c.line(bez(L(.8, .86), L(.9, .86), L(.86, .92), 6), G, 0.7); c.line([L(.1, 1), L(.1, .26)], K, 1.2); c.poly([L(0, .26), L(.2, .26), L(.15, .12), L(.05, .12)], OR, K, 0.4)
    elif k == 9:                                                # dancing
        fig(x + w * .36, f, h * .66, ((.1, .3), (.34, -.06)), col=K); fig(x + w * .62, f, h * .62, ((-.34, -.02), (-.1, .3)), skirt=True, col=R)
        c.rect(x + w * .78, f - h * .3, x + w * .98, f, BRN, K, 0.4); c.poly([L(.86, .7), L(.98, .42), L(.8, .36), L(.84, .66)], OR, K, 0.4)
        for i in range(3): c.circ(x + w * (0.14 + i * 0.1), y + h * (0.2 - (i % 2) * 0.07), 1.8, K); c.line([(x + w * (0.14 + i * 0.1) + 1.8, y + h * (0.2 - (i % 2) * 0.07)), (x + w * (0.14 + i * 0.1) + 1.8, y + h * (0.08 - (i % 2) * 0.07))], K, 0.6)
    elif k == 10:                                               # the star lantern
        c.line([L(.5, 0), L(.5, .2)], K, 0.6); c.star(*L(.5, .48), w * 0.36, R, K, 0.5, folds=OR); c.star(*L(.5, .48), w * 0.12, Y, None)
        for u in (.12, .3, .7, .88): c.rect(x + w * u - 1.3, f - 14, x + w * u + 1.3, f, WH, K, 0.3); c.ell(x + w * u, f - 17.5, 1.8, 3.2, 0, OR)
    elif k == 11:                                               # dog at the glass
        c.poly([L(.3, 1), L(.34, .6), L(.5, .52), L(.56, .34), L(.66, .3), L(.82, .4), L(.82, .48), L(.7, .52), L(.72, 1)], K)
        c.poly([L(.56, .34), L(.5, .3), L(.5, .5)], K); c.circ(*L(.68, .38), 1.1, WH); c.line(bez(L(.32, .9), L(.14, .8), L(.16, .6), 8), K, 2.6); c.line([L(.52, .66), L(.7, .66)], R, 1.6)
    elif k == 12:                                               # violin and music stand
        p = fig(x + w * .36, f, h * .66, ((.3, -.02), (.2, .1)), col=DG); c.ell(p[0] - 5, p[1] - 9, 3.5, 7, 0.9, BRN, K, 0.3); c.line([(p[0] - 12, p[1] - 2), (p[0] + 12, p[1] - 18)], K, 0.6)
        c.line([L(.76, .48), L(.76, 1)], K, 1.1); c.poly([L(.62, .3), L(.92, .26), L(.92, .48), L(.62, .52)], WH, K, 0.4)
        for i in range(4): c.line([L(.65, .34 + i * .04), L(.89, .31 + i * .04)], K, 0.35)
        c.line([L(.68, 1), L(.76, .9), L(.84, 1)], K, 1.1)
    elif k == 13:                                               # ladder and garland
        c.line([L(.62, 1), L(.72, .16)], K, 1.4); c.line([L(.92, 1), L(.82, .16)], K, 1.4)
        for i in range(6): c.line([L(.64 + i * .015, .88 - i * .13), L(.9 - i * .015, .88 - i * .13)], K, 1)
        fig(x + w * .76, f - h * .36, h * .5, ((-.4, -.42), (-.1, .2)), col=mix(R, K, 0.2))
        pts = [(x + w * t, y + 6 + 9 * abs(math.sin(t * 9.4))) for t in [i / 30 for i in range(22)]]
        c.line(pts, DG, 2.2)
        for p in pts[::2]: c.circ(p[0], p[1], 1.7, R, K, 0.25)
        c.rect(x + w * .1, f - 12, x + w * .34, f, BRN, K, 0.4); c.line(bez(L(.2, .86), L(.3, .7), L(.44, .9), 6), DG, 1.6)
    elif k == 14:                                               # carrying the youngest up to bed
        fig(x + w * .5, f, h * .7, ((.2, .16), (.1, .2)), col=K); c.ell(x + w * .58, f - h * .5, 8, 4.5, -0.5, PINK, K, 0.4); c.circ(x + w * .49, f - h * .57, 4.2, K)
        c.rect(x, f - h * .55, x + w * .2, f, BRN, K, 0.4); c.circ(x + w * .16, f - h * .28, 1.3, Y); c.line([L(.84, .1), L(.84, .4)], K, 0.6); c.star(*L(.84, .46), 5, WH, K, 0.3, n=5)
    else:                                                       # reading on the stairs with a torch
        for i in range(5): c.rect(x + w * (0.1 + i * 0.18), f - (i + 1) * h * 0.12, x + w, f - i * h * 0.12, BRN if i % 2 else mix(BRN, K, 0.3), K, 0.3)
        p = fig(x + w * .5, f - h * .36, h * .5, ((.16, .16), (.2, .1)), sit=True, col=B); c.poly([(p[0] - 2, p[1] + 2), (p[0] + 9, p[1] - 3), (p[0] + 10, p[1] + 5), (p[0] - 1, p[1] + 8)], WH, K, 0.35)
WX = [14, 110, 216, 314]; WW = 72; WY = [58, 188, 318, 448]; WHt = 96
order = [2, 7, 0, 13, 3, 10, 5, 12, 14, 4, 9, 1, 8, 11, 6, 15]
for j in range(4):
    for i in range(4):
        x, y, k = WX[i], WY[j], order[j * 4 + i]
        c.rect(x - 5, y - 5, x + WW + 5, y + WHt + 3, WH, K, 0.6); c.rect(x, y, x + WW, y + WHt, LAMP if k % 3 else Y, K, 0.5)
        scene(k, x, y, WW, WHt)
        cc = [R, WH, G, PINK][(i + j * 3) % 4]                  # curtains, tied back
        for s_ in (0, 1):
            ex = x + s_ * WW; d = 1 - 2 * s_
            c.poly([(ex, y), (ex + d * 15, y)] + bez((ex + d * 15, y), (ex + d * 13, y + 30), (ex + d * 3, y + 46), 8) + [(ex + d * 7, y + WHt * 0.72), (ex, y + WHt * 0.72)], cc, K, 0.4)
            for u in (4, 8, 12): c.line([(ex + d * u, y + 1), (ex + d * u * 0.5, y + 40)], K if cc == WH else mix(cc, K, 0.4), 0.35)
        c.line([(x + WW / 2, y), (x + WW / 2, y + 10)], K, 0.5); c.line([(x, y + 10), (x + WW, y + 10)], K, 0.8); c.rect(x, y, x + WW, y + WHt, None, K, 0.9)
        c.poly([(x - 9, y + WHt + 3), (x + WW + 9, y + WHt + 3), (x + WW + 9, y + WHt + 8), (x - 9, y + WHt + 8)], SH, K, 0.5)          # sill and its snow
        c.poly([(x - 8, y + WHt + 3)] + [(x - 8 + (WW + 16) * t / 12, y + WHt - 1 - 2 * abs(math.sin(t * 1.9 + i))) for t in range(13)] + [(x + WW + 8, y + WHt + 3)], WH, K, 0.35)
        c.poly([(x - 8, y - 5), (x + WW + 8, y - 5), (x + WW + 5, y - 10), (x - 5, y - 10)], WH, K, 0.4)
# light strung across the street, a lamp, and the last errand of the day
pts = [(t * 4, 166 + 12 * math.sin(t * 4 * 0.0245 + 0.4)) for t in range(101)]
c.line(pts, K, 0.5)
for i, p in enumerate(pts[2::4]): c.circ(p[0], p[1] + 2, 2, [Y, R, WH, G][i % 4], K, 0.3)
c.rect(0, 572, 400, 600, WH); c.line([(0, 572), (400, 572)], K, 0.5)
for k in range(30): c.line([(random.uniform(0, 400), random.uniform(576, 598))] * 2, SH, 1); c.ell(10 + k * 13.5, 588 + 3 * math.sin(k), 2.5, 1, 0, SH)
c.rect(204, 468, 207, 600, K); c.poly([(198, 468), (213, 468), (210, 452), (201, 452)], Y, K, 0.6); c.poly([(196, 452), (215, 452), (205.5, 444)], WH, K, 0.4)
fig(110, 596, 40, ((-.2, .25), (.3, .3)), col=K); c.line([(120, 572), (150, 590)], K, 0.5); c.rect(146, 590, 182, 593, BRN, K, 0.3); c.poly([(150, 590), (186, 578), (190, 590)], DG, K, 0.3)
for _ in range(220): c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([0.6, 0.9, 1.2]), WH)
c.save()

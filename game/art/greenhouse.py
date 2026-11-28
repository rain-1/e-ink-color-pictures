"""greenhouse — four thirsty seedlings on a potting bench. Variant `bloom`."""
import math
import numpy as np
from kit import *

TERRA = mix(R, Y, .24)
WOOD = mix(Y, K, .32)
POTS = (150, 310, 490, 650)          # pot centres; the middle (400) stays clear for the jar
BT, BF, BB = 338, 372, 446           # bench: back edge of top, front edge of top, bottom of apron


def rect(c, x0, y0, x1, y1, fill, outline=K, w=1.0):
    poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, outline, w)


def heart(x, y, ang, s):
    pts = []
    for i in range(24):
        t = i / 24 * 2 * math.pi
        hx = 16 * math.sin(t) ** 3 / 16
        hy = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16
        hx, hy = hx * s, (hy + .3) * s
        pts.append((x + hx * math.cos(ang) - hy * math.sin(ang), y + hx * math.sin(ang) + hy * math.cos(ang)))
    return pts


def pot(c, cx, by, w=44, h=72):
    poly(c, [(cx - w, by - h), (cx + w, by - h), (cx + w * .7, by), (cx - w * .7, by)], TERRA, K, 1.6)
    rect(c, cx - w - 4, by - h - 12, cx + w + 4, by - h + 2, TERRA, K, 1.6)
    ell(c, cx, by - h - 12, w + 4, 6, mix(R, K, .6), K, 1.4)                   # soil
    for k in range(6):                                                         # hatch shading, right side
        x = cx + w * .25 + k * 5
        line(c, [(x, by - h + 8), (x - 5, by - 6)], K, .7)
    line(c, [(cx - w * .6, by - h + 10), (cx - w * .5, by - 14)], WH, 2.0)
    c.arc([(cx - w * .7) * S, (by - 4) * S, (cx + w * .7) * S, (by + 4) * S], 0, 180, fill=K, width=int(1.6 * S))


def cactus(c, cx, y, big, rng):
    def paddle(x, y0, rx, ry, ang, col):
        pts = [(x + rx * math.cos(t) * math.cos(ang) - (ry * math.sin(t) - ry) * math.sin(ang),
                y0 + rx * math.cos(t) * math.sin(ang) + (ry * math.sin(t) - ry) * math.cos(ang)) for t in np.linspace(0, 2 * math.pi, 30)]
        poly(c, pts, col, K, 1.5)
        for i in range(int(rx * ry / 22)):
            t = rng.uniform(0, 2 * math.pi); r = math.sqrt(rng.uniform(0, .8))
            px_, py_ = rx * r * math.cos(t), ry * r * math.sin(t) - ry
            X, Y_ = x + px_ * math.cos(ang) - py_ * math.sin(ang), y0 + px_ * math.sin(ang) + py_ * math.cos(ang)
            for d in (-.8, 0, .8):
                line(c, [(X, Y_), (X + 4 * math.sin(d), Y_ - 4 * math.cos(d))], K, .7)
        for t in np.linspace(.3, 2 * math.pi - .3, int(rx * .9)):              # rim spines
            px_, py_ = rx * math.sin(t), -ry * math.cos(t) - ry
            X, Y_ = x + px_ * math.cos(ang) - py_ * math.sin(ang), y0 + px_ * math.sin(ang) + py_ * math.cos(ang)
            nx, ny = math.sin(t) * math.cos(ang) + math.cos(t) * math.sin(ang), math.sin(t) * math.sin(ang) - math.cos(t) * math.cos(ang)
            line(c, [(X, Y_), (X + 5 * nx, Y_ + 5 * ny)], K, .8)
        return (x + 2 * ry * math.sin(ang), y0 - 2 * ry * math.cos(ang))
    if not big:
        paddle(cx, y + 2, 19, 23, .32, mix(G, WH, .35))                         # small, wrinkled, leaning
        for k in range(3):
            line(c, bez((cx - 6 + k * 5, y - 6), (cx - 2 + k * 5, y - 14), (cx + 2 + k * 5, y - 20), (cx + 6 + k * 5, y - 30), 6), K, .7)
    else:
        top = paddle(cx, y + 2, 30, 40, 0, G)
        l_ = paddle(cx - 22, y - 44, 17, 24, -.75, G)
        r_ = paddle(cx + 22, y - 52, 19, 27, .6, mix(G, Y, .25))
        paddle(cx + 4, y - 74, 14, 19, .12, mix(G, Y, .25))
        for (fx, fy) in ((cx + 5, y - 116), (l_[0] - 2, l_[1] + 2)):           # red flowers
            for j in range(7):
                th = j * 2 * math.pi / 7 - 1.57
                poly(c, leaf(fx, fy, th, 13, 4.5, 5), R, K, .9)
            disc(c, fx, fy, 3.6, Y, K, .8)


def fern(c, cx, y, big, rng):
    def frond(ang_pts, col, wd):
        pts = bez(*ang_pts, 22)
        for i in range(2, len(pts) - 1):
            x, y_ = pts[i]; dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
            th = math.atan2(dy, dx); L_ = wd * math.sin(math.pi * i / len(pts)) ** .7 + 2
            for sg in (1, -1):
                poly(c, leaf(x, y_, th + sg * 1.25, L_, L_ * .28, 4), col, K, .6)
        line(c, pts, K, 1.2)
    if not big:
        for sg, d in ((-1, 34), (1, 30), (-1, 16), (1, 44), (-1, 48)):          # limp fronds over the rim
            frond(((cx, y), (cx + sg * d * .4, y - 26), (cx + sg * d, y - 22), (cx + sg * (d + 10), y + 14 + d * .3)), mix(G, Y, .5), 7)
    else:
        for i in range(13):
            th = -math.pi / 2 + (i - 6) * .23 + rng.uniform(-.05, .05)
            L_ = 128 - abs(i - 6) * 7
            ex, ey = cx + L_ * math.cos(th) * 1.05, y + L_ * math.sin(th)
            frond(((cx, y), (cx + (ex - cx) * .2, y - L_ * .55), (cx + (ex - cx) * .7, ey - 24), (ex + (i - 6) * 4, ey + abs(i - 6) * 7)),
                  (G, mix(G, Y, .3), mix(G, K, .2))[i % 3], 14)
        for i in range(3):                                                     # fiddleheads
            x = cx - 10 + i * 10
            line(c, bez((x, y), (x, y - 20), (x + 6, y - 26), (x + 3, y - 20), 10), K, 1.6)


def thyme(c, cx, y, big, rng):
    n = 30 if big else 7
    for i in range(n):
        th = -math.pi / 2 + rng.uniform(-1.25, 1.25) * (1 if big else .9)
        L_ = rng.uniform(36, 70) if big else rng.uniform(16, 34)
        x0 = cx + rng.uniform(-22, 22)
        droop = 0 if big else 22
        pts = bez((x0, y), (x0 + L_ * .4 * math.cos(th), y + L_ * .5 * math.sin(th)),
                  (x0 + L_ * .8 * math.cos(th), y + L_ * .9 * math.sin(th)), (x0 + L_ * math.cos(th) * 1.1, y + L_ * math.sin(th) + droop), 9)
        line(c, pts, K, .9)
        for j, (px_, py_) in enumerate(pts[1:]):
            if big or j % 2 == 0:
                for sg in (1, -1):
                    ell(c, px_ + sg * 3.2, py_ + (j % 2), 2.7, 2.1, G if big else mix(G, WH, .4), K, .55)
        if big and i % 2 == 0:
            ex, ey = pts[-1]
            for j in range(5):
                disc(c, ex + 2.6 * math.cos(j * 1.26), ey + 2.6 * math.sin(j * 1.26), 1.9, mix(R, WH, .55) if i % 4 else WH, K, .5)
            disc(c, ex, ey, 1.2, R)


def bean(c, cx, y, big, rng):
    top = y - (236 if big else 150)
    line(c, [(cx + 8, y), (cx + 8, top)], K, 3.4); line(c, [(cx + 8, y), (cx + 8, top)], Y, 1.8)
    for k in range(int((y - top) / 24)):
        line(c, [(cx + 6.4, y - 12 - k * 24), (cx + 9.6, y - 12 - k * 24)], K, .7)
    if not big:
        vine = bez((cx - 6, y), (cx - 12, y - 22), (cx + 4, y - 34), (cx + 2, y - 46), 12)
        line(c, vine, K, 1.4)
        for (t, sg, s) in ((4, -1, 13), (8, 1, 12), (12, -1, 10)):               # three hanging heart leaves
            x, y_ = vine[t]
            line(c, [(x, y_), (x + sg * 10, y_ + 6)], K, .9)
            poly(c, heart(x + sg * 12, y_ + 14, sg * .25, s), mix(G, Y, .5), K, 1.0)
            line(c, [(x + sg * 12, y_ + 8), (x + sg * 12, y_ + 20)], K, .6)
    else:
        pts = []
        H_ = y - top - 6
        for i in range(80):
            t = i / 79
            pts.append((cx + 8 + 9 * math.sin(t * 20) * (1 - t * .3), y - t * H_))
        line(c, pts, K, 2.4); line(c, pts, G, 1.2)
        for i in range(17):
            t = (i + .7) / 17.5; sg = 1 if i % 2 else -1
            x, y_ = cx + 8, y - t * H_
            s = 21 - t * 6
            lx, ly = x + sg * (20 + rng.uniform(0, 12)), y_ + rng.uniform(-4, 6)
            line(c, [(x, y_), (lx, ly - s * .5)], K, 1.0)
            poly(c, heart(lx, ly, sg * .35, s), (G, mix(G, Y, .3), G)[i % 3], K, 1.1)
            line(c, [(lx, ly - s * .45), (lx, ly + s * .5)], K, .6)
            line(c, [(lx, ly - s * .1), (lx - sg * s * .4, ly - s * .35)], K, .5); line(c, [(lx, ly - s * .1), (lx + sg * s * .4, ly - s * .35)], K, .5)
        for (t, sg) in ((.3, 1), (.46, -1), (.6, 1), (.74, -1), (.2, -1)):       # pods
            x, y_ = cx + 8 + sg * 10, y - t * H_
            p = bez((x, y_), (x + sg * 8, y_ + 10), (x + sg * 9, y_ + 28), (x + sg * 3, y_ + 40), 10)
            line(c, p, K, 6.4); line(c, p, mix(G, Y, .55), 4.2)
            for j in (3, 5, 7):
                disc(c, p[j][0], p[j][1], 1.1, K)
        for (t, sg) in ((.88, 1), (.52, 1), (.7, -1)):                           # flowers
            x, y_ = cx + 8 + sg * 14, y - t * H_
            disc(c, x - 3, y_, 4, WH, K, .7); disc(c, x + 3, y_, 4, WH, K, .7); disc(c, x, y_ + 2, 2.4, R, K, .6)
        tend = bez((cx + 8, top + 4), (cx + 20, top - 12), (cx + 30, top + 2), (cx + 22, top + 8), 10)
        line(c, tend, K, 1.0)


def draw(variant=None):
    big = variant == "bloom"
    rng = np.random.default_rng(42)
    a = Art(PALE, crisp=True)
    c = a.c

    # ---- the garden beyond the glass, dim and soft (tones only, no outlines)
    for i, col in enumerate((mix(WH, B, .3), mix(WH, B, .2), mix(WH, B, .12), mix(WH, B, .06), PALE)):
        rect(c, 0, i * 44, W, i * 44 + 45, col, None)
    disc(c, 560, 120, 40, mix(WH, Y, .3))
    rect(c, 0, 214, W, 250, mix(WH, K, .16), None)                              # far wall
    rect(c, 0, 250, W, 340, mix(G, WH, .5), None)
    for (x, y, r) in ((90, 190, 44), (130, 170, 36), (60, 220, 30), (700, 200, 50), (742, 170, 34), (660, 226, 30)):
        disc(c, x, y, r, mix(G, WH, .38))
    for x in (286, 330, 374):                                                   # the hives, ghosted
        ell(c, x, 232, 15, 20, mix(Y, WH, .7))
    poly(c, [(380, 250), (420, 250), (470, 340), (330, 340)], PALE)    # path
    for i in range(7):
        ell(c, 60 + i * 110 + (i % 2) * 20, 300 + (i % 3) * 10, 40, 9, mix(G, WH, .3))

    # ---- glazing: roof panes sloping to a ridge, vertical bars, reflections
    for i in range(12):
        x = 30 + i * 70
        line(c, [(x - 20, 330), (x + 22, 150)], WH, 2.4)
        line(c, [(x - 6, 330), (x + 14, 240)], WH, 1.2)
    RY = 96                                                                     # eaves line
    for i in range(0, 13):
        x = i * 66.7
        line(c, [(x, RY), (x, BT)], K, 2.6)                                     # wall bars
        line(c, [(x, RY), (400 + (x - 400) * .62, 0)], K, 2.2)                  # roof bars converge
        line(c, [(x + 2.4, RY), (x + 2.4, BT)], WH, .8)
    line(c, [(0, RY), (W, RY)], K, 4.0); line(c, [(0, RY + 4), (W, RY + 4)], WH, .9)
    line(c, [(0, 214), (W, 214)], K, 1.6)
    for y in (32, 64):
        line(c, [(0, y), (W, y)], K, 1.3)
    line(c, [(0, 0), (W, 0)], K, 6)
    # a roof vent propped open
    poly(c, [(250, 40), (316, 40), (322, 86), (252, 86)], mix(WH, B, .1), K, 1.6)
    line(c, [(318, 86), (336, 70)], K, 1.4)

    # ---- hanging baskets
    for (hx, hy, sd) in ((120, 150, 3), (706, 140, 4)):
        for dx in (-26, 0, 26):
            line(c, [(hx, 0), (hx + dx, hy)], K, .8)
        brng = np.random.default_rng(sd)
        for i in range(12):                                                    # trailing stems
            x0 = hx + brng.uniform(-28, 28); L_ = brng.uniform(30, 78); sw = brng.uniform(-14, 14)
            tr = bez((x0, hy + 8), (x0 + sw, hy + 26), (x0 - sw, hy + L_ * .7), (x0 + sw * .6, hy + L_), 10)
            line(c, tr, FOREST, 1.2)
            for j in range(2, 10, 2):
                poly(c, leaf(tr[j][0], tr[j][1], (j + i) * 1.3, 8, 3.2, 5), G if i % 2 else mix(G, Y, .35), K, .6)
        for i in range(7):
            x, y_ = hx + brng.uniform(-26, 26), hy - brng.uniform(2, 16)
            for j in range(5):
                disc(c, x + 3.4 * math.cos(j * 1.26), y_ + 3.4 * math.sin(j * 1.26), 2.6, (R, mix(R, WH, .5), Y)[i % 3], K, .5)
            disc(c, x, y_, 1.6, WH)
        c.pieslice([(hx - 32) * S, (hy - 22) * S, (hx + 32) * S, (hy + 26) * S], 0, 180, fill=WOOD, outline=K, width=int(1.4 * S))
        for k in range(1, 8):
            line(c, [(hx - 32 + k * 8, hy + 2), (hx - 26 + k * 6.6, hy + 20 - abs(k - 4) * 2.2)], K, .7)
        line(c, [(hx - 32, hy + 2), (hx + 32, hy + 2)], K, 1.6)

    # ---- spider web, top right corner
    wx, wy = 800, 100
    for k in range(7):
        th = math.pi / 2 + k * (math.pi / 2) / 6
        line(c, [(wx, wy), (wx + 92 * math.cos(th), wy + 92 * math.sin(th))], WH, .8)
        line(c, [(wx, wy), (wx + 92 * math.cos(th), wy + 92 * math.sin(th))], K, .4)
    for r in range(16, 92, 13):
        pts = []
        for k in range(7):
            th = math.pi / 2 + k * (math.pi / 2) / 6
            pts.append((wx + r * math.cos(th), wy + r * math.sin(th)))
            if k < 6:
                tm = th + math.pi / 24
                pts.append((wx + r * .9 * math.cos(tm), wy + r * .9 * math.sin(tm)))
        line(c, pts, K, .7)
    disc(c, 762, 138, 2.6, K)
    for k in range(4):
        line(c, [(762, 138), (756 + k * 4, 131 + (k % 2) * 13)], K, .6)

    # ---- door at the right edge
    rect(c, 738, 122, 806, 520, mix(WH, B, .14), K, 2.6)
    rect(c, 746, 130, 806, 330, mix(WH, B, .26), K, 1.2)
    line(c, [(752, 320), (790, 150)], WH, 2.0)
    rect(c, 746, 340, 806, 512, G, K, 1.4)
    rect(c, 754, 350, 806, 502, G, K, .8)
    ell(c, 752, 336, 5, 5, Y, K, 1.1); line(c, [(752, 336), (764, 336)], K, 2.0)
    for y_ in (150, 470):
        rect(c, 738, y_, 746, y_ + 16, K, None)
    a.hot("door_back", 736, 120, W, 524)

    # ---- floor: quarry tiles in perspective
    FY = 452
    rect(c, 0, FY, W, H, mix(R, Y, .18), None)
    vx = 400
    rows = [FY + (H - FY) * (k / 6) ** 1.5 for k in range(7)]
    for r_ in range(6):
        y0, y1 = rows[r_], rows[r_ + 1]
        for k in range(-14, 14):
            if (k + r_) % 2: continue
            def X(i, y): return vx + i * 62 * (.55 + (y - FY) / (H - FY) * 1.0)
            poly(c, [(X(k, y0), y0), (X(k + 1, y0), y0), (X(k + 1, y1), y1), (X(k, y1), y1)], PALE)
    for y in rows:
        line(c, [(0, y), (W, y)], K, .9)
    for k in range(-14, 15):
        line(c, [(vx + k * 62 * .55, FY), (vx + k * 62 * 1.55, H)], K, .9)
    for i in range(70):
        x, y = rng.uniform(0, W), rng.uniform(FY + 4, H)
        disc(c, x, y, rng.uniform(.6, 1.2), K)

    # ---- under the bench: legs, lower shelf, stacked pots, sack, bucket
    rect(c, 30, FY - 22, 730, FY + 2, mix(WH, K, .55), None)                    # shadow band
    for x in (52, 388, 700):
        rect(c, x, BB, x + 16, FY + 34, WOOD, K, 1.4)
        line(c, [(x + 5, BB + 4), (x + 5, FY + 30)], K, .6)
    rect(c, 44, FY - 2, 724, FY + 8, WOOD, K, 1.3)                              # lower shelf
    for (sx, n_) in ((110, 4), (160, 3), (604, 5)):                             # stacks of pots
        for k in range(n_):
            y = FY - 2 - k * 9
            poly(c, [(sx - 20, y - 22), (sx + 20, y - 22), (sx + 14, y), (sx - 14, y)], TERRA, K, 1.1)
            rect(c, sx - 22, y - 26, sx + 22, y - 20, TERRA, K, 1.0)
    poly(c, [(232, FY - 2), (226, FY - 50), (244, FY - 62), (296, FY - 60), (314, FY - 48), (308, FY - 2)], mix(Y, WH, .4), K, 1.4)   # sack
    line(c, [(240, FY - 54), (300, FY - 52)], K, 1.0)
    for k in range(5):
        line(c, [(246 + k * 12, FY - 44), (244 + k * 12, FY - 8)], K, .6)
    poly(c, [(250, FY - 62), (262, FY - 74), (278, FY - 74), (290, FY - 61)], mix(Y, WH, .4), K, 1.2)
    poly(c, [(450, FY - 2), (444, FY - 44), (506, FY - 44), (500, FY - 2)], mix(B, WH, .45), K, 1.4)    # bucket
    ell(c, 475, FY - 44, 31, 6, mix(B, K, .3), K, 1.2)
    c.arc([(446) * S, (FY - 74) * S, (504) * S, (FY - 20) * S], 180, 360, fill=K, width=int(1.2 * S))
    line(c, [(448, FY - 24), (502, FY - 24)], K, .8)

    # ---- tall tools leaning at the left
    line(c, [(22, 560), (40, 150)], K, 5.4); line(c, [(22, 560), (40, 150)], WOOD, 3.0)
    rect(c, 22, 126, 60, 150, mix(WH, K, .4), K, 1.3)
    for k in range(6):
        line(c, [(25 + k * 6.4, 126), (25 + k * 6.4, 106)], K, 1.6)
    line(c, [(70, 566), (58, 240)], K, 5.4); line(c, [(70, 566), (58, 240)], WOOD, 3.0)
    poly(c, [(42, 240), (74, 238), (72, 190), (58, 176), (44, 192)], mix(WH, K, .35), K, 1.4)
    line(c, [(58, 182), (58, 236)], K, .7)

    # ---- the bench
    poly(c, [(40, BT), (724, BT), (742, BF), (22, BF)], mix(Y, WH, .25), K, 1.6)
    for k in range(1, 4):
        y = BT + (BF - BT) * k / 4
        line(c, [(40 - 18 * k / 4, y), (724 + 18 * k / 4, y)], K, .7)
    for i in range(46):
        x = rng.uniform(40, 720); y = rng.uniform(BT + 3, BF - 3)
        line(c, [(x, y), (x + rng.uniform(8, 22), y)], K, .5)
    rect(c, 22, BF, 742, BB, WOOD, K, 1.6)                                      # apron (plain: the pips go here)
    line(c, [(22, BF + 8), (742, BF + 8)], K, .8); line(c, [(22, BB - 8), (742, BB - 8)], K, .8)
    for x in (30, 734):
        disc(c, x, BF + 20, 1.6, K); disc(c, x, BB - 20, 1.6, K)
    a.hot("bench", 22, BT, 742, BB)

    # ---- things on the bench: trowel, seed packets, string, labels, a snail
    tx, ty = 228, 360                                                           # trowel
    poly(c, [(tx - 26, ty - 2), (tx - 6, ty - 8), (tx + 6, ty - 2), (tx - 6, ty + 5)], mix(WH, K, .3), K, 1.2)
    line(c, [(tx + 6, ty - 2), (tx + 18, ty - 3)], K, 2.2)
    poly(c, [(tx + 18, ty - 7), (tx + 44, ty - 6), (tx + 44, ty + 1), (tx + 18, ty + 1)], R, K, 1.2)
    for (px_, py_, col, ang) in ((556, 366, Y, -.18), (580, 366, mix(R, WH, .4), .12)):   # seed packets, propped
        w_, h_ = 26, 36
        q = [(px_ + (dx * math.cos(ang) - dy * math.sin(ang)), py_ + (dx * math.sin(ang) + dy * math.cos(ang))) for dx, dy in ((-w_ / 2, -h_), (w_ / 2, -h_), (w_ / 2, 0), (-w_ / 2, 0))]
        poly(c, q, WH, K, 1.2)
        qi = [(px_ + (dx * math.cos(ang) - dy * math.sin(ang)), py_ + (dx * math.sin(ang) + dy * math.cos(ang))) for dx, dy in ((-w_ / 2 + 3, -h_ + 3), (w_ / 2 - 3, -h_ + 3), (w_ / 2 - 3, -14), (-w_ / 2 + 3, -14))]
        poly(c, qi, col, K, .7)
        cx_, cy_ = px_ + 20 * math.sin(ang), py_ - 23 * math.cos(ang)
        for j in range(5):
            disc(c, cx_ + 3.6 * math.cos(j * 1.26), cy_ + 3.6 * math.sin(j * 1.26), 2.4, WH, K, .5)
        for k in range(2):
            line(c, [(q[3][0] + 5, q[3][1] - 5 - k * 4), (q[2][0] - 5, q[2][1] - 5 - k * 4)], K, .6)
    sx, sy = 400, 320                                                           # ball of string, up on the sill behind
    bx_, by_ = 80, 356
    disc(c, bx_, by_, 13, mix(Y, WH, .35), K, 1.3)
    for k in range(6):
        c.arc([(bx_ - 13) * S, (by_ - 13 + k * 3 - 8) * S, (bx_ + 13) * S, (by_ + 13 + k * 3 - 8) * S], 200, 340, fill=K, width=2)
        c.arc([(bx_ - 13 + k * 3 - 8) * S, (by_ - 13) * S, (bx_ + 13 + k * 3 - 8) * S, (by_ + 13) * S], 290, 70, fill=K, width=2)
    line(c, bez((bx_ + 12, by_ + 4), (bx_ + 26, by_ + 14), (bx_ + 16, by_ + 2), (bx_ + 34, by_ + 8), 10), K, 1.0)
    for (lx, col) in ((208, WH), (384, WH), (420, WH), (584, WH)):               # plant labels stuck in nothing: lying flat
        pass
    sn = (708, 366)                                                             # a small snail, for company
    line(c, bez((sn[0] - 16, sn[1]), (sn[0] - 6, sn[1] - 3), (sn[0] + 6, sn[1] - 3), (sn[0] + 14, sn[1]), 8), K, 4.6)
    line(c, bez((sn[0] - 16, sn[1]), (sn[0] - 6, sn[1] - 3), (sn[0] + 6, sn[1] - 3), (sn[0] + 14, sn[1]), 8), mix(Y, WH, .4), 2.6)
    disc(c, sn[0] + 2, sn[1] - 9, 8.5, mix(R, Y, .6), K, 1.2)
    c.arc([(sn[0] - 3) * S, (sn[1] - 14) * S, (sn[0] + 7) * S, (sn[1] - 4) * S], 0, 300, fill=K, width=2)
    line(c, [(sn[0] - 15, sn[1] - 1), (sn[0] - 19, sn[1] - 9)], K, .9); line(c, [(sn[0] - 13, sn[1] - 2), (sn[0] - 14, sn[1] - 10)], K, .9)

    # ---- the four pots and their plants
    prng = np.random.default_rng(99 if big else 98)
    BY = 366
    for i, (cx, fn) in enumerate(zip(POTS, (cactus, fern, thyme, bean))):
        ell(c, cx, BY + 1, 40, 5, mix(Y, K, .45))                                # shadow on the bench
        if fn in (fern, thyme) and big:
            pot(c, cx, BY); fn(c, cx, BY - 84, big, prng)
        else:
            fn(c, cx, BY - 82, big, prng) if fn is bean else None
            pot(c, cx, BY)
            if fn is not bean:
                fn(c, cx, BY - 84, big, prng)
        a.hot("pot%d" % (i + 1), cx - 58, 130, cx + 58, BY + 4)
        a.point("pip%d" % (i + 1), cx, BF + 37, 0)

    if big:
        # vines spilling along the bench, and the jar of green
        vrng = np.random.default_rng(5)
        for (x0, x1, yv) in ((30, 370, BF + 3), (432, 740, BF + 3)):
            pts = [(x, yv + 3 * math.sin(x / 11)) for x in np.arange(x0, x1, 4)]
            line(c, pts, K, 2.2); line(c, pts, G, 1.1)
            for k in range(2, len(pts) - 1, 4):
                x, y = pts[k]
                sg = 1 if (k // 4) % 2 else -1
                poly(c, leaf(x, y, sg * 1.1 + .4, 13, 5, 6), G if k % 8 else mix(G, Y, .35), K, .8)
            for k in range(6, len(pts) - 1, 17):
                x, y = pts[k]
                for j in range(5):
                    disc(c, x + 3 * math.cos(j * 1.26), y - 6 + 3 * math.sin(j * 1.26), 2.2, (WH, Y, mix(R, WH, .5))[k % 3], K, .5)
        jx, jy = 400, 366
        ell(c, jx, jy + 1, 26, 4.5, mix(Y, K, .45))
        poly(c, [(jx - 20, jy), (jx - 22, jy - 44), (jx - 13, jy - 52), (jx + 13, jy - 52), (jx + 22, jy - 44), (jx + 20, jy)], WH, K, 1.8)
        poly(c, [(jx - 18, jy - 2), (jx - 20, jy - 36), (jx + 20, jy - 36), (jx + 18, jy - 2)], G, None)
        ell(c, jx, jy - 36, 20, 4, mix(G, Y, .3), K, .8)
        rect(c, jx - 14, jy - 60, jx + 14, jy - 52, mix(Y, K, .3), K, 1.4)        # cork
        line(c, [(jx - 13, jy - 30), (jx - 12, jy - 8)], WH, 2.6)
        rect(c, jx - 9, jy - 26, jx + 11, jy - 10, WH, K, .9)                    # label with a leaf
        poly(c, leaf(jx - 5, jy - 14, -.5, 13, 4, 5), G, K, .6)
    a.finish("greenhouse", variant)


draw(None)
draw("bloom")

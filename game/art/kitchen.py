"""kitchen — cottage kitchen with a cold iron range. Variant `fire`."""
import math
import numpy as np
from kit import *

WOOD = mix(Y, K, .32)
DWOOD = mix(R, K, .6)
BRICK = mix(R, WH, .12)
COPPER = mix(R, Y, .3)
FLOOR_Y = 404


def rect(c, x0, y0, x1, y1, fill, outline=K, w=1.0):
    poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, outline, w)


def draw(variant=None):
    fire = variant == "fire"
    rng = np.random.default_rng(12)
    a = Art(PALE, crisp=True)
    c = a.c

    # ---- plaster wall with a dado rail, and flagstone floor
    rect(c, 0, 0, W, FLOOR_Y, mix(WH, Y, .14), None)
    for i in range(160):                                                       # plaster flecks
        x, y = rng.uniform(0, W), rng.uniform(40, FLOOR_Y - 70)
        line(c, [(x, y), (x + rng.uniform(2, 6), y + rng.uniform(-1, 1))], mix(WH, K, .3), .7)
    rect(c, 0, FLOOR_Y - 66, W, FLOOR_Y, mix(G, WH, .45), K, 1.2)               # painted boards below the rail
    for x in range(0, W, 22):
        line(c, [(x, FLOOR_Y - 62), (x, FLOOR_Y)], K, .6)
    rect(c, 0, FLOOR_Y - 72, W, FLOOR_Y - 64, WOOD, K, 1.1)
    rect(c, 0, FLOOR_Y, W, H, mix(WH, K, .2), None)
    vx = 400
    rows = [FLOOR_Y + (H - FLOOR_Y) * (k / 6) ** 1.45 for k in range(7)]
    frng = np.random.default_rng(4)
    for r_ in range(6):
        y0, y1 = rows[r_], rows[r_ + 1]
        k = -9
        while k < 9:
            wd = frng.choice([1, 1, 2])
            def X(i, y): return vx + i * 74 * (.6 + (y - FLOOR_Y) / (H - FLOOR_Y) * .95) + (r_ % 2) * 30
            q = [(X(k, y0), y0), (X(k + wd, y0), y0), (X(k + wd, y1), y1), (X(k, y1), y1)]
            poly(c, q, (mix(WH, K, .2), mix(WH, K, .32), mix(WH, Y, .2), mix(WH, B, .14))[int(frng.integers(4))], K, 1.0)
            k += wd
    for i in range(140):
        x, y = rng.uniform(0, W), rng.uniform(FLOOR_Y + 4, H)
        disc(c, x, y, rng.uniform(.6, 1.2), K)
        if i % 5 == 0:
            line(c, [(x, y), (x + rng.uniform(6, 16), y + rng.uniform(-3, 3))], K, .6)
    if fire:                                                                   # warm glow on the flags
        for (rx, ry, col) in ((190, 46, mix(Y, WH, .5)), (140, 32, mix(R, Y, .75)), (86, 18, mix(R, Y, .55))):
            ell(c, 560, FLOOR_Y + 44, rx, ry, col)
        for r_ in range(1, 4):
            line(c, [(380, rows[r_]), (740, rows[r_])], K, 1.0)
        for k in range(-3, 4):
            line(c, [(560 + k * 60, FLOOR_Y + 2), (560 + k * 92, FLOOR_Y + 90)], K, .9)

    # ---- ceiling beams, a rail of pans and herbs
    rect(c, 0, 0, W, 34, DWOOD, K, 1.6)
    for x in range(0, W, 9):
        line(c, [(x + rng.uniform(-3, 3), 3), (x + rng.uniform(-3, 3) + 14, 31)], K, .5)
    for x in (140, 430, 716):
        rect(c, x, 34, x + 26, 48, DWOOD, K, 1.3)
    line(c, [(150, 62), (436, 62)], K, 2.6)
    for x in (150, 436):
        line(c, [(x, 48), (x, 62)], K, 1.6)
    for i, x in enumerate((176, 212, 250, 292)):                               # herb bundles
        line(c, [(x, 62), (x, 74)], K, 1.0)
        hr = np.random.default_rng(30 + i)
        for k in range(11):
            th = math.pi / 2 + (k - 5) * .11
            L_ = hr.uniform(34, 50)
            ex, ey = x + L_ * math.cos(th), 74 + L_ * math.sin(th)
            line(c, [(x, 74), (ex, ey)], FOREST, 1.0)
            if i % 2 == 0:
                for j in range(3):
                    poly(c, leaf(x + (ex - x) * (.5 + j * .2), 74 + (ey - 74) * (.5 + j * .2), th + (1 if j % 2 else -1), 7, 2.6, 4), G, K, .5)
            else:
                disc(c, ex, ey, 2.4, (mix(B, WH, .35), R)[i // 2 % 2], K, .5)
        rect(c, x - 4, 72, x + 4, 78, Y, K, .8)
    for (x, r, col) in ((336, 20, COPPER), (384, 15, K), (420, 11, COPPER)):   # pans
        line(c, [(x, 62), (x, 62 + 30)], K, 3.0)
        disc(c, x, 62 + 30 + r, r, col, K, 1.4)
        disc(c, x, 62 + 30 + r, r - 4, None, WH if col == K else K, .7)
        c.arc([(x - r + 5) * S, (62 + 35) * S, (x + r - 5) * S, (62 + 25 + 2 * r) * S], 200, 260, fill=WH, width=int(1.2 * S))

    # ---- doorway (left) back to the press room
    rect(c, 22, 96, 128, FLOOR_Y, DWOOD, K, 1.8)
    rect(c, 32, 106, 118, FLOOR_Y, mix(K, B, .25), K, 1.2)
    # a glimpse of the press beyond: screw, platen, bed
    PL = mix(WH, K, .5)
    rect(c, 44, 190, 52, FLOOR_Y - 6, PL, K, .8); rect(c, 98, 190, 106, FLOOR_Y - 6, PL, K, .8)
    rect(c, 40, 180, 110, 192, PL, K, .8)
    rect(c, 70, 192, 80, 250, PL, K, .8)
    for k in range(6):
        line(c, [(70, 198 + k * 9), (80, 202 + k * 9)], K, .7)
    rect(c, 56, 250, 94, 262, PL, K, .8); rect(c, 40, 296, 110, 308, PL, K, .8)
    line(c, [(75, 222), (112, 240)], PL, 2.4); disc(c, 112, 240, 3.4, WH, K, .8)
    rect(c, 54, 268, 96, 296, WH, K, .8)
    for k in range(4):
        line(c, [(60, 274 + k * 5), (90, 274 + k * 5)], K, .6)
    poly(c, [(32, FLOOR_Y), (118, FLOOR_Y), (118, FLOOR_Y - 30), (32, FLOOR_Y - 14)], mix(WH, K, .6), None)
    rect(c, 22, 86, 128, 98, DWOOD, K, 1.4)
    # the door itself, swung open against the wall
    poly(c, [(118, 106), (142, 114), (142, FLOOR_Y + 12), (118, FLOOR_Y)], mix(G, K, .25), K, 1.6)
    for k in range(3):
        line(c, [(124 + k * 6, 110 + k * 2), (124 + k * 6, FLOOR_Y + 3 + k * 3)], K, .6)
    disc(c, 136, 262, 2.6, Y, K, .8)
    a.hot("door_back", 22, 86, 144, FLOOR_Y + 12)

    # ---- shelves with jars
    for sy in (150, 214):
        rect(c, 160, sy, 276, sy + 7, WOOD, K, 1.3)
        poly(c, [(166, sy + 7), (166, sy + 22), (176, sy + 7)], WOOD, K, 1.0)
        poly(c, [(270, sy + 7), (270, sy + 22), (260, sy + 7)], WOOD, K, 1.0)
    jr = np.random.default_rng(8)
    for sy in (150, 214):
        x = 166
        while x < 262:
            w_ = jr.uniform(13, 21); h_ = jr.uniform(22, 44)
            col = (mix(R, WH, .3), Y, mix(G, WH, .3), mix(B, WH, .4), mix(R, Y, .5), WH, mix(Y, K, .3))[int(jr.integers(7))]
            rect(c, x, sy - h_, x + w_, sy, WH, K, 1.1)
            rect(c, x + 1.5, sy - h_ * jr.uniform(.45, .8), x + w_ - 1.5, sy - 1.5, col, None)
            rect(c, x + 1, sy - h_ - 5, x + w_ - 1, sy - h_, (K, WOOD, R)[int(jr.integers(3))], K, .9)
            if w_ > 16:
                rect(c, x + 3, sy - h_ * .42, x + w_ - 3, sy - h_ * .42 + 8, WH, K, .6)
                line(c, [(x + 5, sy - h_ * .42 + 4), (x + w_ - 5, sy - h_ * .42 + 4)], K, .6)
            line(c, [(x + 3, sy - h_ + 4), (x + 3, sy - 6)], WH, 1.2)
            x += w_ + 3
    a.hot("shelves", 156, 100, 280, 240)

    # ---- recipe card pinned under the shelves
    ang = -.07
    def R2(dx, dy, ox=218, oy=296): return (ox + dx * math.cos(ang) - dy * math.sin(ang), oy + dx * math.sin(ang) + dy * math.cos(ang))
    poly(c, [R2(-27, -33), R2(27, -33), R2(27, 33), R2(-27, 33)], WH, K, 1.4)
    line(c, [R2(-20, -20), R2(20, -20)], R, 1.6)
    for k in range(6):
        line(c, [R2(-20, -11 + k * 6.4), R2(20 - (k % 3) * 7, -11 + k * 6.4)], K, .8)
    hp = R2(12, 24)
    ell(c, hp[0], hp[1], 4, 5, R, K, .8); ell(c, hp[0] - 9, hp[1] + 1, 4, 5, R, K, .8)
    pn = R2(0, -29)
    disc(c, pn[0], pn[1], 3.2, R, K, .9)
    a.hot("recipe", 186, 258, 250, 334)

    # ---- window on the sea
    wx0, wy0, wx1, wy1 = 300, 112, 430, 262
    rect(c, wx0, wy0, wx1, wy1, mix(WH, B, .14), None)
    rect(c, wx0, wy0 + 40, wx1, wy0 + 62, PALE, None)
    rect(c, wx0, 198, wx1, wy1, mix(B, WH, .25), None)                          # sea
    for y in range(204, wy1, 7):
        for x in range(wx0 + int(rng.integers(0, 12)), wx1, 24):
            line(c, [(x, y), (x + 10, y)], WH, .9)
    poly(c, [(wx0, 198), (wx0 + 30, 186), (wx0 + 62, 190), (wx0 + 78, 198)], mix(G, WH, .35), K, .9)   # headland
    rect(c, wx0 + 36, 160, wx0 + 44, 188, WH, K, .9); rect(c, wx0 + 36, 170, wx0 + 44, 176, R, None)
    rect(c, wx0 + 35, 153, wx0 + 45, 160, Y, K, .8); poly(c, [(wx0 + 34, 153), (wx0 + 40, 146), (wx0 + 46, 153)], K)
    bx, by = wx0 + 96, 216                                                      # a little boat
    poly(c, [(bx - 12, by), (bx + 12, by), (bx + 8, by + 6), (bx - 8, by + 6)], R, K, .9)
    poly(c, [(bx, by - 1), (bx, by - 22), (bx + 11, by - 3)], WH, K, .9)
    disc(c, wx0 + 98, 144, 13, Y, K, 1.0)                                       # low sun
    for k in range(3):
        ell(c, wx0 + 30 + k * 12, 134 + (k % 2) * 3, 12, 5, WH)
    line(c, [(wx0, 198), (wx1, 198)], K, .8)
    rect(c, wx0, wy0, wx1, wy1, None, K, 3.0)
    line(c, [((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], K, 2.6)
    line(c, [(wx0, 180), (wx1, 180)], K, 2.0)
    rect(c, wx0 - 10, wy1, wx1 + 10, wy1 + 9, WOOD, K, 1.4)                     # sill
    # gingham curtains, tied back
    for sg, x0 in ((1, wx0 - 6), (-1, wx1 + 6)):
        pts = [(x0, wy0 - 6), (x0 + sg * 40, wy0 - 6), (x0 + sg * 34, 170), (x0 + sg * 14, 206), (x0 + sg * 22, wy1 - 4), (x0, wy1 - 4)]
        poly(c, pts, WH, K, 1.3)
        for k in range(1, 7):
            line(c, [(x0 + sg * k * 5.6, wy0 - 4), (x0 + sg * k * (5.6 - k * .55), 204)], R, 2.2)
        for y in range(wy0 + 4, wy1 - 6, 11):
            line(c, [(x0, y), (x0 + sg * (38 - max(0, y - 150) * .42 if y < 206 else 20), y)], R, 2.0)
        poly(c, pts, None, K, 1.3)
        rect(c, x0 + sg * 8, 200, x0 + sg * 24, 208, Y, K, .9)
    line(c, [(wx0 - 14, wy0 - 8), (wx1 + 14, wy0 - 8)], K, 3.0)
    # geranium on the sill
    gx, gy = wx0 + 28, wy1
    poly(c, [(gx - 11, gy - 16), (gx + 11, gy - 16), (gx + 8, gy), (gx - 8, gy)], mix(R, Y, .25), K, 1.1)
    for k in range(7):
        th = -math.pi / 2 + (k - 3) * .4
        disc(c, gx + 18 * math.cos(th), gy - 20 + 16 * math.sin(th), 6, G, K, .8)
    for (dx, dy) in ((-8, -44), (6, -48), (0, -36)):
        for j in range(5):
            disc(c, gx + dx + 3.4 * math.cos(j * 1.26), gy + dy + 3.4 * math.sin(j * 1.26), 2.8, R, K, .5)
    a.hot("window", wx0 - 12, wy0 - 12, wx1 + 12, wy1 + 12)

    # ---- the brick hearth and chimney breast
    hx0, hx1, hy0 = 452, 706, 76
    rect(c, hx0, 34, hx1, FLOOR_Y, BRICK, K, 1.8)
    for r_ in range(int((FLOOR_Y - 34) / 12) + 1):
        y = 34 + r_ * 12
        line(c, [(hx0, y), (hx1, y)], K, .7)
        for x in range(hx0 + (r_ % 2) * 13, hx1, 26):
            line(c, [(x, y), (x, min(FLOOR_Y, y + 12))], K, .7)
    for i in range(46):                                                        # odd darker bricks
        r_ = int(rng.integers(0, 30)); k = int(rng.integers(0, 10))
        x = hx0 + (r_ % 2) * 13 + k * 26; y = 34 + r_ * 12
        if x + 26 <= hx1 and y + 12 <= FLOOR_Y:
            rect(c, x, y, x + 26, y + 12, mix(R, K, .3), K, .7)
    # mantel shelf with clock, candlesticks, jug
    rect(c, hx0 - 12, 120, hx1 + 12, 132, DWOOD, K, 1.6)
    rect(c, hx0 - 4, 132, hx1 + 4, 138, DWOOD, K, 1.0)
    mx = 579
    rect(c, mx - 20, 78, mx + 20, 120, WOOD, K, 1.4); poly(c, [(mx - 24, 78), (mx, 62), (mx + 24, 78)], WOOD, K, 1.4)
    disc(c, mx, 98, 14, WH, K, 1.2)
    for k in range(12):
        th = k * math.pi / 6
        line(c, [(mx + 10.5 * math.cos(th), 98 + 10.5 * math.sin(th)), (mx + 13 * math.cos(th), 98 + 13 * math.sin(th))], K, .7)
    line(c, [(mx, 98), (mx + 6, 91)], K, 1.3); line(c, [(mx, 98), (mx - 8, 102)], K, 1.0)
    for x in (490, 668):                                                       # candlesticks
        rect(c, x - 9, 114, x + 9, 120, Y, K, 1.0); rect(c, x - 3, 96, x + 3, 114, Y, K, 1.0)
        rect(c, x - 2.5, 78, x + 2.5, 96, WH, K, .9); line(c, [(x, 78), (x, 73)], K, .9)
    jx = 630                                                                    # blue-and-white jug
    poly(c, [(jx - 11, 120), (jx - 14, 100), (jx - 8, 88), (jx + 8, 88), (jx + 14, 100), (jx + 11, 120)], WH, K, 1.2)
    line(c, [(jx - 13, 102), (jx + 13, 102)], B, 2.0); line(c, [(jx - 12, 110), (jx + 12, 110)], B, 1.2)
    c.arc([(jx + 8) * S, 92 * S, (jx + 24) * S, 114 * S], 270, 90, fill=K, width=int(1.4 * S))
    for (px_, col) in ((528, mix(B, WH, .3)), (548, R)):                        # two little tins
        rect(c, px_ - 8, 104, px_ + 8, 120, col, K, 1.0); rect(c, px_ - 9, 100, px_ + 9, 105, col, K, .9)
    # the recess
    ax0, ax1, ay0 = 478, 680, 180
    pts = [(ax0, FLOOR_Y), (ax0, ay0 + 26)] + [(ax0 + (ax1 - ax0) * t, ay0 + 26 - 26 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 20)] + [(ax1, ay0 + 26), (ax1, FLOOR_Y)]
    poly(c, pts, mix(K, WH, .12), K, 2.0)
    for t in np.linspace(.03, .97, 13):                                        # arch voussoirs
        x = ax0 + (ax1 - ax0) * t; y = ay0 + 26 - 26 * math.sin(math.pi * t)
        nx, ny = (t - .5) * .9, -1
        line(c, [(x, y), (x + nx * 14, y + ny * 14)], K, .8)

    # ---- the iron range
    sx0, sx1, st = 494, 664, 268
    rect(c, 560, ay0 + 4, 584, st, K, None)                                     # stovepipe
    line(c, [(565, ay0 + 6), (565, st)], WH, .9); rect(c, 556, 224, 588, 232, K, WH, .8)
    rect(c, sx0 - 8, st, sx1 + 8, st + 10, K, None)                             # hob plate
    line(c, [(sx0 - 6, st + 2), (sx1 + 6, st + 2)], WH, .9)
    rect(c, sx0, st + 10, sx1, FLOOR_Y - 8, K, None)
    for x in (sx0 + 6, sx1 - 14):
        rect(c, x, FLOOR_Y - 8, x + 8, FLOOR_Y + 4, K, None)
    rect(c, sx0 + 4, st + 14, sx1 - 4, FLOOR_Y - 12, None, WH, .8)
    # oven door (right) with handle and a cast flower
    rect(c, 588, 292, 654, 376, None, WH, 1.1); rect(c, 594, 298, 648, 370, None, WH, .7)
    line(c, [(600, 310), (642, 310)], WH, 2.6)
    for k in range(8):
        th = k * math.pi / 4
        poly(c, leaf(621, 342, th, 13, 3.6, 5), None, WH, .8)
    disc(c, 621, 342, 3, WH)
    for x in (510, 530, 550, 600, 620, 640):                                    # row of knobs / vents
        disc(c, x, FLOOR_Y - 20, 2.4, WH)
    rect(c, 588, 380, 654, 388, None, WH, .7)
    # firebox (left): opening, grate, door swung open
    fx0, fy0, fx1, fy1 = 506, 296, 574, 372
    rect(c, fx0 - 3, fy0 - 3, fx1 + 3, fy1 + 3, None, WH, 1.0)
    rect(c, fx0, fy0, fx1, fy1, mix(K, WH, .3) if not fire else mix(R, Y, .45), WH, .9)
    if fire:
        fr = np.random.default_rng(77)
        for (lx, ly, ang_) in ((fx0 + 12, fy1 - 9, .1), (fx0 + 34, fy1 - 11, -.14), (fx0 + 26, fy1 - 22, .3)):   # logs
            q = [(lx + dx * math.cos(ang_) - dy * math.sin(ang_), ly + dx * math.sin(ang_) + dy * math.cos(ang_)) for dx, dy in ((-10, -5), (26, -5), (26, 5), (-10, 5))]
            poly(c, q, DWOOD, K, 1.0); disc(c, q[1][0], (q[1][1] + q[2][1]) / 2, 4.6, mix(Y, K, .2), K, .8)
        for i in range(9):                                                     # flames
            x = fx0 + 8 + i * 6.6; hh = fr.uniform(30, 56) * (1 - abs(i - 4) * .09)
            fl = bez((x - 7, fy1 - 8), (x - 9, fy1 - hh * .5), (x + 4, fy1 - hh * .7), (x + fr.uniform(-4, 4), fy1 - hh), 10) + \
                 bez((x, fy1 - hh), (x + 2, fy1 - hh * .6), (x + 10, fy1 - hh * .5), (x + 7, fy1 - 8), 10)
            fl = [(min(fx1 - 1, max(fx0 + 1, px_)), max(fy0 + 1, py_)) for px_, py_ in fl]
            poly(c, fl, R, K, .8)
        for i in range(7):
            x = fx0 + 13 + i * 7; hh = fr.uniform(16, 32)
            poly(c, [(x - 5, fy1 - 8), (x - 3, fy1 - hh * .6), (x, fy1 - hh), (x + 3, fy1 - hh * .5), (x + 5, fy1 - 8)], Y, None)
        for i in range(4):
            x = fx0 + 20 + i * 9
            poly(c, [(x - 3, fy1 - 8), (x, fy1 - 17), (x + 3, fy1 - 8)], WH, None)
        for i in range(10):                                                    # sparks
            disc(c, fr.uniform(fx0 + 4, fx1 - 4), fr.uniform(fy0 + 4, fy0 + 26), 1.0, Y)
    else:
        for i in range(5):                                                     # cold ash and cobweb
            line(c, [(fx0 + 8 + i * 12, fy1 - 14), (fx0 + 12 + i * 12, fy1 - 8)], WH, .7)
        line(c, [(fx0, fy0), (fx0 + 22, fy0 + 18)], WH, .6); line(c, [(fx0, fy0 + 12), (fx0 + 14, fy0)], WH, .6)
        line(c, [(fx0, fy0 + 22), (fx0 + 24, fy0)], WH, .6)
    for k in range(7):                                                          # grate bars
        x = fx0 + 6 + k * 9.4
        line(c, [(x, fy1 - 9), (x, fy1)], K if fire else WH, 1.6)
    line(c, [(fx0, fy1 - 9), (fx1, fy1 - 9)], K if fire else WH, 1.4)
    # the door, hinged left, standing open toward us
    dq = [(fx0 - 3, fy0 - 3), (fx0 - 34, fy0 + 8), (fx0 - 34, fy1 + 16), (fx0 - 3, fy1 + 3)]
    poly(c, dq, K, WH, 1.1)
    poly(c, [(fx0 - 9, fy0 + 6), (fx0 - 28, fy0 + 14), (fx0 - 28, fy1 + 6), (fx0 - 9, fy1 - 3)], None, WH, .7)
    for k in range(4):
        line(c, [(fx0 - 24, fy0 + 30 + k * 9), (fx0 - 13, fy0 + 26 + k * 9)], WH, 1.4)
    disc(c, fx0 - 30, (fy0 + fy1) / 2 + 12, 3, WH)
    if fire:
        poly(c, [(fx0 - 9, fy0 + 6), (fx0 - 28, fy0 + 14), (fx0 - 28, fy0 + 24), (fx0 - 9, fy0 + 16)], mix(R, Y, .5), None)
    # kettle on the hob (right)
    kx, ky = 632, st
    poly(c, [(kx - 20, ky), (kx - 22, ky - 20), (kx - 12, ky - 32), (kx + 12, ky - 32), (kx + 22, ky - 20), (kx + 20, ky)], mix(B, K, .25), K, 1.5)
    line(c, [(kx - 16, ky - 18), (kx - 14, ky - 6)], WH, 1.6)
    c.arc([(kx - 16) * S, (ky - 54) * S, (kx + 16) * S, (ky - 22) * S], 180, 360, fill=K, width=int(2.2 * S))
    poly(c, [(kx + 18, ky - 16), (kx + 36, ky - 30), (kx + 38, ky - 25), (kx + 21, ky - 8)], mix(B, K, .25), K, 1.2)
    disc(c, kx, ky - 34, 3.4, Y, K, .9)
    # the copper pot on the hob (left)
    px_, py_ = 540, st
    poly(c, [(px_ - 34, py_ - 44), (px_ + 34, py_ - 44), (px_ + 30, py_), (px_ - 30, py_)], COPPER, K, 1.7)
    for k in range(5):
        line(c, [(px_ + 10 + k * 5, py_ - 36), (px_ + 8 + k * 5, py_ - 5)], K, .7)
    line(c, [(px_ - 26, py_ - 36), (px_ - 24, py_ - 8)], WH, 2.4)
    line(c, [(px_ - 32, py_ - 30), (px_ + 32, py_ - 30)], K, .8)
    for sg in (-1, 1):
        c.arc([(px_ + sg * 34 - 9) * S, (py_ - 40) * S, (px_ + sg * 34 + 9) * S, (py_ - 22) * S], 270 if sg > 0 else 90, 90 if sg > 0 else 270, fill=K, width=int(2.2 * S))
    ell(c, px_, py_ - 44, 34, 8, mix(R, WH, .25) if fire else mix(K, WH, .25), K, 1.6)
    if fire:
        ell(c, px_, py_ - 43, 28, 5.5, R, None)
        for (bx_, by_) in ((px_ - 12, py_ - 44), (px_ + 6, py_ - 42), (px_ + 17, py_ - 45), (px_ - 2, py_ - 46)):
            disc(c, bx_, by_, 2.6, mix(R, WH, .5), K, .6)
        for i, (sx, amp) in enumerate(((px_ - 14, 9), (px_ + 2, -11), (px_ + 16, 8))):          # steam curls
            pts = [(sx + amp * math.sin(k * .55 + i) * (1 + k * .04), py_ - 54 - k * 5.4) for k in range(17)]
            line(c, pts, K, 4.6); line(c, pts, WH, 3.0)
            cx_, cy_ = pts[-1]
            c.arc([(cx_ - 7) * S, (cy_ - 12) * S, (cx_ + 7) * S, (cy_ + 2) * S], 90, 360, fill=K, width=int(1.1 * S))
        pts = [(kx + 40 + 5 * math.sin(k * .7), ky - 34 - k * 5) for k in range(9)]               # the kettle sings
        line(c, pts, K, 3.6); line(c, pts, WH, 2.0)
    # fire irons and a coal scuttle in the recess
    for (x, top) in ((676, 300), (686, 310)):
        line(c, [(x, top), (x - 2, FLOOR_Y - 2)], K, 2.0); line(c, [(x, top), (x - 2, FLOOR_Y - 2)], WH, .6)
        disc(c, x, top, 3, Y, K, .8)
    a.hot("stove", sx0 - 46, 180, sx1 + 26, FLOOR_Y + 6)

    # ---- dresser with plates (right)
    dx0 = 718
    rect(c, dx0, 96, W + 4, FLOOR_Y + 6, WOOD, K, 1.8)
    rect(c, dx0 - 6, 86, W + 4, 98, WOOD, K, 1.4)
    for sy in (160, 222, 284):
        rect(c, dx0 + 6, sy - 56 if sy > 160 else 104, W + 4, sy, mix(Y, K, .55), None)
        rect(c, dx0, sy, W + 4, sy + 7, WOOD, K, 1.2)
    for sy, n_ in ((160, 2), (222, 2)):
        for k in range(n_):
            x = dx0 + 28 + k * 40
            disc(c, x, sy - 23, 21, WH, K, 1.3); disc(c, x, sy - 23, 15, None, B, 2.0)
            for j in range(8):
                th = j * math.pi / 4
                disc(c, x + 8 * math.cos(th), sy - 23 + 8 * math.sin(th), 1.6, B)
            disc(c, x, sy - 23, 2.4, B)
    for k in range(3):                                                         # cups on hooks
        x = dx0 + 18 + k * 26
        line(c, [(x, 229), (x, 240)], K, 1.0)
        poly(c, [(x - 8, 240), (x + 8, 240), (x + 6, 258), (x - 6, 258)], WH, K, 1.1)
        line(c, [(x - 7, 246), (x + 7, 246)], R if k % 2 else B, 1.6)
        c.arc([(x + 4) * S, 243 * S, (x + 14) * S, 255 * S], 270, 90, fill=K, width=int(1.2 * S))
    rect(c, dx0, 291, W + 4, 300, WOOD, K, 1.4)                                 # worktop
    for (y0, y1) in ((304, 336), (340, FLOOR_Y)):
        rect(c, dx0 + 8, y0, W + 4, y1, WOOD, K, 1.1)
        disc(c, dx0 + 44, (y0 + y1) / 2, 3, K)
    for k in range(18):
        x = dx0 + rng.uniform(4, 80); y = rng.uniform(300, FLOOR_Y)
        line(c, [(x, y), (x, y + rng.uniform(8, 20))], K, .5)

    # ---- broom leaning by the hearth
    line(c, [(440, 180), (424, FLOOR_Y + 16)], K, 4.4); line(c, [(440, 180), (424, FLOOR_Y + 16)], WOOD, 2.4)
    poly(c, [(414, FLOOR_Y + 12), (436, FLOOR_Y + 14), (446, FLOOR_Y + 54), (402, FLOOR_Y + 50)], Y, K, 1.3)
    for k in range(7):
        line(c, [(417 + k * 3, FLOOR_Y + 16), (406 + k * 6, FLOOR_Y + 50)], K, .6)
    line(c, [(413, FLOOR_Y + 20), (437, FLOOR_Y + 22)], R, 2.0)

    # ---- rag rug
    ux, uy = 572, 506
    cols = (R, WH, B, Y, G, WH, R, B, Y)
    for k, col in enumerate(cols):
        f = 1 - k / len(cols)
        ell(c, ux, uy, 150 * f, 44 * f, col, K, .9)
    for k in range(48):
        th = k * 2 * math.pi / 48
        line(c, [(ux + 150 * math.cos(th), uy + 44 * math.sin(th)), (ux + 158 * math.cos(th), uy + 47.5 * math.sin(th))], K, .9)
    for k, col in enumerate(cols[:-1]):
        f = 1 - (k + .5) / len(cols)
        for j in range(int(40 * f) + 6):
            th = j * 2 * math.pi / (int(40 * f) + 6) + k
            x, y = ux + 150 * f * math.cos(th), uy + 44 * f * math.sin(th)
            line(c, [(x - 2, y - 1), (x + 2, y + 1)], K, .6)

    # ---- table (foreground left) with loaf, teapot, cup; a drawer with a knob
    tx0, tx1, ty = 96, 430, 452
    for x in (tx0 + 14, tx1 - 32):                                              # legs
        poly(c, [(x, ty + 60), (x + 20, ty + 60), (x + 16, H + 4), (x + 4, H + 4)], WOOD, K, 1.5)
        line(c, [(x + 7, ty + 64), (x + 8, H)], K, .6)
    poly(c, [(tx0 + 34, ty - 34), (tx1 - 34, ty - 34), (tx1, ty), (tx0, ty)], mix(Y, WH, .3), K, 1.7)       # top
    for k in range(1, 5):
        t = k / 5
        line(c, [(tx0 + 34 - 34 * t, ty - 34 + 34 * t), (tx1 - 34 + 34 * t, ty - 34 + 34 * t)], K, .6)
    rect(c, tx0, ty, tx1, ty + 12, WOOD, K, 1.5)
    rect(c, tx0 + 8, ty + 12, tx1 - 8, ty + 62, WOOD, K, 1.5)                   # apron
    for k in range(22):
        x = rng.uniform(tx0 + 12, tx1 - 30); y = rng.uniform(ty + 16, ty + 58)
        line(c, [(x, y), (x + rng.uniform(8, 20), y)], K, .5)
    dr = (214, ty + 18, 318, ty + 56)
    rect(c, *dr, mix(Y, K, .2), K, 1.6)
    rect(c, dr[0] + 5, dr[1] + 5, dr[2] - 5, dr[3] - 5, None, K, .8)
    disc(c, (dr[0] + dr[2]) / 2, (dr[1] + dr[3]) / 2, 6.5, Y, K, 1.4); disc(c, (dr[0] + dr[2]) / 2 - 2, (dr[1] + dr[3]) / 2 - 2, 1.6, WH)
    a.hot("drawer", dr[0] - 4, dr[1] - 4, dr[2] + 4, dr[3] + 4)
    # checked cloth runner
    cq = [(tx0 + 110, ty - 34), (tx0 + 210, ty - 34), (tx0 + 196, ty), (tx0 + 84, ty)]
    poly(c, cq, WH, K, 1.1)
    for k in range(1, 8):
        t = k / 8
        line(c, [(cq[0][0] + (cq[1][0] - cq[0][0]) * t, cq[0][1]), (cq[3][0] + (cq[2][0] - cq[3][0]) * t, cq[3][1])], B, 1.6)
    for k in range(1, 5):
        t = k / 5
        line(c, [(cq[0][0] + (cq[3][0] - cq[0][0]) * t, cq[0][1] + 34 * t), (cq[1][0] + (cq[2][0] - cq[1][0]) * t, cq[1][1] + 34 * t)], B, 1.6)
    # bread board and loaf
    lx, ly = 162, ty - 14
    ell(c, lx, ly + 4, 50, 12, WOOD, K, 1.3)
    poly(c, [(lx - 36, ly), (lx - 38, ly - 16), (lx - 24, ly - 30), (lx + 18, ly - 30), (lx + 32, ly - 16), (lx + 30, ly)], mix(R, Y, .55), K, 1.5)
    for k in range(4):
        line(c, [(lx - 22 + k * 13, ly - 28), (lx - 14 + k * 13, ly - 12)], K, 1.0)
    ell(c, lx + 30, ly - 9, 7, 12, mix(Y, WH, .5), K, 1.2)                       # the cut face
    poly(c, [(lx + 40, ly + 4), (lx + 72, ly - 2), (lx + 73, ly + 1), (lx + 41, ly + 8)], mix(WH, K, .2), K, .9)   # knife
    rect(c, lx + 30, ly + 4, lx + 42, ly + 9, K, None)
    # teapot
    px_, py_ = 300, ty - 10
    ell(c, px_, py_ - 18, 30, 24, WH, K, 1.7)
    poly(c, [(px_ + 24, py_ - 22), (px_ + 50, py_ - 38), (px_ + 54, py_ - 33), (px_ + 30, py_ - 8)], WH, K, 1.4)
    c.arc([(px_ - 50) * S, (py_ - 34) * S, (px_ - 22) * S, (py_ - 4) * S], 90, 270, fill=K, width=int(2.4 * S))
    ell(c, px_, py_ - 40, 15, 4.5, B, K, 1.1); disc(c, px_, py_ - 46, 4, B, K, 1.0)
    for k in range(7):
        th = k * .9
        disc(c, px_ - 18 + k * 6, py_ - 16 + 5 * math.sin(th), 2.6, B)
    line(c, [(px_ - 28, py_ - 24), (px_ + 28, py_ - 24)], B, 1.2); line(c, [(px_ - 28, py_ - 6), (px_ + 28, py_ - 6)], B, 1.2)
    ell(c, px_, py_ + 5, 20, 4, WH, None); c.arc([(px_ - 20) * S, (py_ + 1) * S, (px_ + 20) * S, (py_ + 9) * S], 0, 180, fill=K, width=int(1.4 * S))
    # cup and saucer
    ux_, uy_ = 372, ty - 6
    ell(c, ux_, uy_, 22, 5.5, WH, K, 1.2)
    poly(c, [(ux_ - 13, uy_ - 20), (ux_ + 13, uy_ - 20), (ux_ + 9, uy_ - 1), (ux_ - 9, uy_ - 1)], WH, K, 1.3)
    ell(c, ux_, uy_ - 20, 13, 3.4, mix(R, Y, .6), K, 1.0)
    line(c, [(ux_ - 12, uy_ - 12), (ux_ + 12, uy_ - 12)], B, 1.6)
    c.arc([(ux_ + 8) * S, (uy_ - 18) * S, (ux_ + 22) * S, (uy_ - 4) * S], 270, 90, fill=K, width=int(1.4 * S))
    a.hot("table", tx0, ty - 70, tx1, ty + 64)

    # a stool tucked by the table
    sx, sy = 60, 520
    ell(c, sx, sy, 34, 9, WOOD, K, 1.5)
    for dx in (-24, 0, 24):
        line(c, [(sx + dx * .8, sy + 6), (sx + dx * 1.2, H + 4)], K, 5.0); line(c, [(sx + dx * .8, sy + 6), (sx + dx * 1.2, H + 4)], WOOD, 2.8)
    a.finish("kitchen", variant)


draw(None)
draw("fire")

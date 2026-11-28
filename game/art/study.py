"""The attic study: telescope, star chart, moon clock, books, desk, and a sleeping cat."""
import math, sys, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

rng = np.random.default_rng(1757)
a = Art(WH, crisp=True)
c = a.c
BRASS, BRASS_D, BRASS_L = mix(Y, K, .2), mix(Y, K, .5), mix(Y, WH, .35)
WOOD, WOOD_D, WOOD_L = mix(R, K, .6), mix(R, K, .82), mix(Y, K, .3)
VX, VY = 400, 180
def far(q, m):
    return (VX + (q[0] - VX) * m, VY + (q[1] - VY) * m)
def R_(x0, y0, x1, y1, fill, ol=K, w=1.0):
    c.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=ol, width=int(w * S) if ol else 0)

# ---------- shell of the room
RIDGE, EL, ER, FL, FR = (400, 30), (110, 210), (690, 210), (110, 400), (690, 400)
# back wall with striped wallpaper
poly(c, [FL, EL, RIDGE, ER, FR], mix(G, WH, .72))
for x in range(114, 690, 12):
    top = 30 + abs(x - 400) * 180 / 290
    line(c, [(x, top + 2), (x, 400)], mix(G, WH, .35) if (x // 12) % 2 else WH, 1.0)
for x in range(120, 690, 24):
    top = 30 + abs(x - 400) * 180 / 290
    for y in range(int(top) + 14, 400, 26):
        disc(c, x, y + (x // 24 % 2) * 13, 1.5, mix(R, WH, .2))
# sloping ceilings, planked
for sgn, E_ in ((-1, EL), (1, ER)):
    edge = 0 if sgn < 0 else W
    poly(c, [RIDGE, E_, far(E_, 2.6), (edge, 0), (400, 0)], mix(Y, WH, .5))
    for k in range(1, 10):
        t = k / 10
        p = (RIDGE[0] + (E_[0] - RIDGE[0]) * t, RIDGE[1] + (E_[1] - RIDGE[1]) * t)
        line(c, [p, far(p, 3)], K, .8)
    for i in range(50):
        t = rng.uniform(0, 1); m = rng.uniform(1.05, 2.2)
        p = (RIDGE[0] + (E_[0] - RIDGE[0]) * t, RIDGE[1] + (E_[1] - RIDGE[1]) * t)
        line(c, [far(p, m), far(p, m + .08)], K, .7)
    # knee wall
    F_ = FL if sgn < 0 else FR
    poly(c, [E_, F_, far(F_, 2.6), far(E_, 2.6)], mix(G, WH, .5))
    for k in range(1, 12):
        m = 1 + k * .12
        line(c, [far(E_, m), far(F_, m)], mix(G, K, .2), .9)
    line(c, [E_, far(E_, 2.6)], K, 1.4); line(c, [F_, far(F_, 2.6)], K, 1.4)
    # rafters
    for m in (1.0, 1.14, 1.32, 1.58, 1.95):
        p0, p1 = far(RIDGE, m), far(E_, m)
        w_ = 7 + (m - 1) * 9
        line(c, [p0, p1], K, w_ + 2); line(c, [p0, p1], WOOD, w_)
        line(c, [(p0[0], p0[1] + w_ * .25), (p1[0], p1[1] + w_ * .25)], WOOD_D, w_ * .3)
line(c, [RIDGE, (400, 0)], K, 12); line(c, [RIDGE, (400, 0)], WOOD_D, 9)
line(c, [FL, EL], K, 1.4); line(c, [FR, ER], K, 1.4)
# floor
poly(c, [FL, FR, far(FR, 2.6), (W, H), (0, H), far(FL, 2.6)], WOOD_L)
for x0 in range(110, 700, 29):
    line(c, [(x0, 400), far((x0, 400), 3.2)], K, 1.0)
for i in range(120):
    x0 = rng.uniform(110, 690); m = rng.uniform(1.02, 1.9)
    line(c, [far((x0, 400), m), far((x0, 400), m + .05)], K if rng.random() < .7 else mix(Y, WH, .3), .7)
R_(110, 392, 690, 402, WOOD_D, K, 1.0)                      # skirting

# ---------- rug
ell(c, 430, 520, 262, 62, K); ell(c, 430, 520, 258, 59, R)
ell(c, 430, 520, 236, 51, None, WH, 1.4); ell(c, 430, 520, 222, 46, mix(R, K, .35), K, .9)
ell(c, 430, 520, 150, 30, mix(B, K, .2), K, .9); ell(c, 430, 520, 136, 25, None, Y, 1.2)
for k in range(40):
    th = k * math.pi / 20
    disc(c, 430 + 186 * math.cos(th), 520 + 38 * math.sin(th), 3.2, Y, K, .6)
    line(c, [(430 + 258 * math.cos(th), 520 + 59 * math.sin(th)), (430 + 270 * math.cos(th), 520 + 63 * math.sin(th))], K, 1.0)

# ---------- the star chart, framed
cx0, cy0, cx1, cy1 = 278, 128, 452, 282
R_(cx0 - 8, cy0 - 8, cx1 + 8, cy1 + 8, WOOD_D, K, 1.4); R_(cx0 - 3, cy0 - 3, cx1 + 3, cy1 + 3, BRASS, K, .8)
R_(cx0, cy0, cx1, cy1, mix(WH, Y, .2), K, .8)
ccx, ccy = (cx0 + cx1) / 2, (cy0 + cy1) / 2
disc(c, ccx, ccy, 70, WH, K, 1.0); disc(c, ccx, ccy, 65, mix(B, K, .45), K, .8)
for r in (22, 44):
    disc(c, ccx, ccy, r, None, mix(B, WH, .4), .7)
for i in range(70):
    th = rng.uniform(0, 6.283); r = 62 * math.sqrt(rng.uniform(0, 1))
    x, y = int(ccx + r * math.cos(th)), int(ccy + r * math.sin(th))
    c.rectangle([x * S, y * S, x * S + S - 1, y * S + S - 1], fill=WH if i % 4 else Y)
for k in range(7):                                         # tiny constellations
    th = k * 2 * math.pi / 7; x, y = ccx + 44 * math.cos(th), ccy + 44 * math.sin(th)
    pts = [(x + rng.uniform(-9, 9), y + rng.uniform(-9, 9)) for _ in range(4)]
    line(c, pts, WH, .8)
    for q in pts: disc(c, q[0], q[1], 1.5, WH)
poly(c, [(ccx, ccy - 6), (ccx + 1.6, ccy - 1.6), (ccx + 6, ccy), (ccx + 1.6, ccy + 1.6), (ccx, ccy + 6), (ccx - 1.6, ccy + 1.6), (ccx - 6, ccy), (ccx - 1.6, ccy - 1.6)], Y)
for (x, y) in ((cx0 + 9, cy0 + 9), (cx1 - 9, cy0 + 9), (cx0 + 9, cy1 - 9), (cx1 - 9, cy1 - 9)):
    disc(c, x, y, 4, R, K, .7)
line(c, [(ccx, cy0 - 8), (ccx, cy0 - 30)], K, .9); disc(c, ccx, cy0 - 31, 2.4, K)
a.hot("chart", cx0 - 10, cy0 - 10, cx1 + 10, cy1 + 10)

# small framed pictures
for (x, y, w_, h_, col) in ((470, 150, 34, 42, mix(B, WH, .5)), (236, 196, 30, 36, mix(Y, WH, .4))):
    R_(x, y, x + w_, y + h_, WOOD, K, 1.0); R_(x + 4, y + 4, x + w_ - 4, y + h_ - 4, col, K, .7)
    poly(c, [(x + 6, y + h_ - 6), (x + w_ / 2, y + 12), (x + w_ - 6, y + h_ - 6)], G, K, .7)
    disc(c, x + w_ - 11, y + 11, 3, WH, K, .6)

# ---------- bookshelves under the chart
bx0, by0, bx1, by1 = 232, 300, 500, 400
R_(bx0 - 5, by0 - 5, bx1 + 5, by1, WOOD_D, K, 1.4)
BOOKC = [R, B, G, mix(R, K, .45), mix(B, K, .45), Y, mix(G, K, .5), WH, mix(R, Y, .5), mix(B, G, .5), mix(R, WH, .4), mix(B, WH, .4)]
for sy0, sy1 in ((by0, by0 + 46), (by0 + 50, by1 - 3)):
    R_(bx0, sy0, bx1, sy1, K, None)
    x = bx0 + 2
    while x < bx1 - 8:
        if rng.random() < .1 and x < bx1 - 40:                 # a flat stack
            for j in range(int(rng.integers(2, 5))):
                R_(x, sy1 - 7 * (j + 1), x + rng.uniform(24, 32), sy1 - 7 * j, BOOKC[int(rng.integers(len(BOOKC)))], K, .7)
            x += 34; continue
        w_ = rng.uniform(5.5, 11); h_ = rng.uniform(28, sy1 - sy0 - 3); col = BOOKC[int(rng.integers(len(BOOKC)))]
        if rng.random() < .08:                                  # a leaning book
            poly(c, [(x, sy1), (x + 9, sy1 - h_), (x + 9 + w_, sy1 - h_ + 2), (x + w_, sy1)], col, K, .7); x += w_ + 10; continue
        R_(x, sy1 - h_, x + w_, sy1, col, K, .7)
        band = WH if col not in (WH, Y) else K
        line(c, [(x + 1, sy1 - h_ + 5), (x + w_ - 1, sy1 - h_ + 5)], band, .8)
        if w_ > 8: line(c, [(x + 1, sy1 - 7), (x + w_ - 1, sy1 - 7)], band, .8)
        x += w_
    R_(bx0 - 5, sy1, bx1 + 5, sy1 + 4, WOOD, K, .9)
R_(bx0 - 8, by0 - 9, bx1 + 8, by0 - 3, WOOD, K, 1.0)
# on top of the shelf: globe, fern, ship in a bottle
gx, gy = 470, by0 - 34
disc(c, gx, gy, 19, mix(B, WH, .35), K, 1.1)
poly(c, [(gx - 12, gy - 6), (gx - 3, gy - 12), (gx + 4, gy - 4), (gx - 2, gy + 6), (gx - 10, gy + 3)], G, K, .7)
poly(c, [(gx + 5, gy + 2), (gx + 13, gy - 2), (gx + 12, gy + 9), (gx + 6, gy + 11)], G, K, .7)
c.arc([(gx - 23) * S, (gy - 23) * S, (gx + 23) * S, (gy + 23) * S], -60, 120, fill=K, width=int(1.4 * S))
line(c, [(gx, gy + 19), (gx, gy + 25)], K, 2); R_(gx - 11, gy + 24, gx + 11, gy + 28, BRASS, K, .8)
fx, fy = 262, by0 - 9
poly(c, [(fx - 10, fy - 16), (fx + 10, fy - 16), (fx + 7, fy), (fx - 7, fy)], mix(R, Y, .4), K, 1.0)
for k in range(9):
    th = -math.pi / 2 + (k - 4) * .33
    tip = (fx + 30 * math.cos(th), fy - 16 + 30 * math.sin(th) + abs(k - 4) * 3)
    line(c, bez((fx, fy - 16), (fx + 10 * math.cos(th), fy - 30), tip, tip, 8), K, 2.6)
    line(c, bez((fx, fy - 16), (fx + 10 * math.cos(th), fy - 30), tip, tip, 8), G, 1.4)
sx_, sy_ = 352, by0 - 20
ell(c, sx_, sy_, 28, 11, WH, K, 1.0); R_(sx_ + 26, sy_ - 4, sx_ + 38, sy_ + 4, WH, K, .9); R_(sx_ + 38, sy_ - 3, sx_ + 42, sy_ + 3, WOOD, K, .7)
poly(c, [(sx_ - 12, sy_ + 3), (sx_ + 10, sy_ + 3), (sx_ + 7, sy_ + 7), (sx_ - 9, sy_ + 7)], WOOD_D, None)
poly(c, [(sx_ - 2, sy_ + 2), (sx_ - 2, sy_ - 8), (sx_ + 7, sy_ + 2)], R)
a.hot("books", bx0 - 8, by0 - 8, bx1 + 8, by1)

# ---------- the moon clock (longcase)
mx0, mx1 = 136, 212; mcx = (mx0 + mx1) / 2
R_(mx0 - 4, 408, mx1 + 4, 432, WOOD_D, K, 1.3)                                  # plinth
R_(mx0, 356, mx1, 410, WOOD, K, 1.3); R_(mx0 + 8, 364, mx1 - 8, 402, None, K, .8)
R_(mx0 + 8, 268, mx1 - 8, 358, WOOD, K, 1.3)                                    # trunk
R_(mx0 + 18, 278, mx1 - 18, 348, mix(Y, WH, .5), K, 1.0)                        # pendulum window
line(c, [(mcx + 5, 280), (mcx + 9, 326)], K, 1.2); disc(c, mcx + 10, 333, 8, BRASS, K, 1.0)
for (wx, wl) in ((mcx - 10, 296), (mcx - 3, 312)):                              # weights
    line(c, [(wx, 279), (wx, wl)], K, .8); R_(wx - 3, wl, wx + 3, wl + 16, BRASS_D, K, .7)
R_(mx0 - 3, 192, mx1 + 3, 270, WOOD_D, K, 1.3)                                  # hood
poly(c, [(mx0 - 7, 192), (mcx, 168), (mx1 + 7, 192)], WOOD, K, 1.3)
disc(c, mcx, 180, 5, BRASS, K, .8)
disc(c, mcx, 231, 33, BRASS, K, 1.2); disc(c, mcx, 231, 28, WH, K, 1.0)
for k in range(8):                                                              # eight little moons
    th = k * math.pi / 4; x, y = mcx + 20.5 * math.sin(th), 231 - 20.5 * math.cos(th)
    disc(c, x, y, 5.2, K)
    if k == 4: disc(c, x, y, 4.2, WH)
    elif k in (1, 2, 3): c.pieslice([(x - 4.2) * S, (y - 4.2) * S, (x + 4.2) * S, (y + 4.2) * S], -90, 90, fill=WH)
    elif k in (5, 6, 7): c.pieslice([(x - 4.2) * S, (y - 4.2) * S, (x + 4.2) * S, (y + 4.2) * S], 90, 270, fill=WH)
line(c, [(mcx, 231), (mcx + 9, 220)], K, 1.6); disc(c, mcx, 231, 3, BRASS_D, K, .7)
for (x, y) in ((mx0 + 3, 198), (mx1 - 3, 198), (mx0 + 3, 264), (mx1 - 3, 264)):
    disc(c, x, y, 2, BRASS, K, .6)
a.hot("moonclock", mx0 - 8, 166, mx1 + 8, 434)

# ---------- dormer window with curtains, and the telescope
wx0, wy0, wx1, wy1 = 508, 196, 640, 350
R_(wx0 - 10, wy0 - 10, wx1 + 10, wy1 + 10, WOOD_D, K, 1.4); R_(wx0 - 4, wy0 - 4, wx1 + 4, wy1 + 4, WH, K, 1.0)
for j in range(wy0, wy1):
    t = (j - wy0) / (wy1 - wy0)
    colr = mix(mix(B, WH, .25), mix(WH, Y, .35), min(1, t * 1.25))
    c.rectangle([wx0 * S, j * S, wx1 * S, (j + 1) * S], fill=colr)
disc(c, wx1 - 30, wy0 + 34, 13, WH, K, .8); disc(c, wx1 - 25, wy0 + 30, 11, mix(B, WH, .3), None)       # pale crescent
for (x, y) in ((wx0 + 20, wy0 + 22), (wx0 + 52, wy0 + 50), (wx0 + 78, wy0 + 16), (wx1 - 14, wy0 + 78), (wx0 + 30, wy0 + 84)):
    poly(c, [(x, y - 4), (x + 1, y - 1), (x + 4, y), (x + 1, y + 1), (x, y + 4), (x - 1, y + 1), (x - 4, y), (x - 1, y - 1)], WH)
pts = [(wx0, wy1 - 22)] + [(wx0 + k * 11, wy1 - 22 - 9 * abs(math.sin(k * .9)) - 4 * math.sin(k * .37)) for k in range(13)] + [(wx1, wy1), (wx0, wy1)]
poly(c, pts, mix(G, K, .4), K, .8)
poly(c, [(wx0 + 70, wy1 - 30), (wx0 + 76, wy1 - 62), (wx0 + 82, wy1 - 30)], WH, K, .8); R_(wx0 + 73, wy1 - 68, wx0 + 79, wy1 - 62, K, None)   # far lighthouse
line(c, [((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], K, 4); line(c, [((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], WH, 2.4)
for y in (wy0 + 52, wy0 + 104):
    line(c, [(wx0, y), (wx1, y)], K, 4); line(c, [(wx0, y), (wx1, y)], WH, 2.4)
R_(wx0 - 16, wy1 + 8, wx1 + 16, wy1 + 16, WH, K, 1.0)                                                   # sill
for sgn, x0 in ((1, wx0 - 14), (-1, wx1 + 14)):                                                         # gingham curtains
    pts = [(x0, wy0 - 14), (x0 + sgn * 34, wy0 - 14), (x0 + sgn * 24, wy0 + 70), (x0 + sgn * 12, wy0 + 96), (x0 + sgn * 22, wy1 + 6), (x0, wy1 + 6)]
    poly(c, pts, mix(R, WH, .55), K, 1.0)
    for k in range(1, 4):
        line(c, [(x0 + sgn * k * 8, wy0 - 12), (x0 + sgn * k * 6, wy1 + 4)], R, 1.2)
    for y in range(wy0, wy1, 16):
        line(c, [(x0 + sgn * 1, y), (x0 + sgn * 24, y + 3)], R, 1.0)
    line(c, [(x0 + sgn * 2, wy0 + 96), (x0 + sgn * 16, wy0 + 96)], Y, 2.4)
line(c, [(wx0 - 24, wy0 - 15), (wx1 + 24, wy0 - 15)], K, 3.4); line(c, [(wx0 - 24, wy0 - 15), (wx1 + 24, wy0 - 15)], BRASS, 1.6)
# telescope on its tripod
hx, hy = 566, 372                                      # pivot head
for (fx_, fy_) in ((522, 462), (612, 462), (570, 446)):
    line(c, [(hx, hy), (fx_, fy_)], K, 4.4); line(c, [(hx, hy), (fx_, fy_)], WOOD, 2.4)
    disc(c, fx_, fy_, 3, BRASS_D, K, .7)
line(c, [(540, 422), (592, 422)], K, 1.4)
ang = math.radians(-52); ca, sa = math.cos(ang), math.sin(ang)
def tube(t0, t1, r0, r1, col):
    p = [(hx + t0 * ca - r0 * sa, hy + t0 * sa + r0 * ca), (hx + t1 * ca - r1 * sa, hy + t1 * sa + r1 * ca),
         (hx + t1 * ca + r1 * sa, hy + t1 * sa - r1 * ca), (hx + t0 * ca + r0 * sa, hy + t0 * sa - r0 * ca)]
    poly(c, p, col, K, 1.2)
tube(-72, -40, 5, 6, BRASS_D); tube(-40, 40, 8, 10, BRASS); tube(40, 120, 11, 13, BRASS); tube(112, 126, 15, 15, BRASS_D)
tube(-80, -72, 7, 7, K); tube(-6, 6, 11, 11, BRASS_D)
line(c, [(hx - 36 * ca + 3 * sa, hy - 36 * sa - 3 * ca), (hx + 108 * ca + 5 * sa, hy + 108 * sa - 5 * ca)], BRASS_L, 1.6)
disc(c, hx, hy, 7, BRASS_D, K, 1.1); disc(c, hx, hy, 2.4, K)
a.hot("telescope", 506, 262, 656, 470)

# ---------- desk, right
dx0, dx1, dy = 618, 800, 452
poly(c, [(dx0 - 14, dy), (dx1, dy - 6), (dx1, dy + 10), (dx0 - 14, dy + 14)], WOOD, K, 1.3)
poly(c, [(dx0 + 14, dy - 22), (dx1, dy - 30), (dx1, dy - 6), (dx0 - 14, dy)], mix(R, K, .5), K, 1.3)      # top surface
R_(dx0, dy + 14, dx0 + 12, H, WOOD_D, K, 1.1)
R_(dx0 + 70, dy + 13, dx1 + 4, H, WOOD, K, 1.2)
for k in range(3):
    R_(dx0 + 78, dy + 22 + k * 44, dx1 - 6, dy + 58 + k * 44, mix(R, K, .5), K, .9); disc(c, dx0 + 124, dy + 40 + k * 44, 3.4, BRASS, K, .7)
# things on the desk
poly(c, [(650, 444), (706, 440), (712, 428), (660, 431)], WH, K, .9)                                    # papers
poly(c, [(646, 448), (700, 445), (706, 433), (656, 436)], WH, K, .9)
for k in range(4):
    line(c, [(662 + k, 439 + k * 2.3), (696 + k, 437 + k * 2.3)], K, .7)
poly(c, [(716, 440), (744, 430), (772, 436), (746, 446)], WH, K, 1.0); line(c, [(744, 430), (746, 446)], K, .9)   # open book
for k in range(3):
    line(c, [(722 + k * 3, 439 - k * 1.5), (740, 434 + k * 2.5)], K, .6); line(c, [(750, 435 + k * 2.5), (766, 437 + k * 1.2)], K, .6)
ix, iy = 688, 424                                                                                        # inkstand + quill
R_(ix - 12, iy - 3, ix + 12, iy + 5, BRASS, K, .9); R_(ix - 6, iy - 12, ix + 6, iy - 3, K, None); R_(ix - 4, iy - 15, ix + 4, iy - 12, BRASS_D, K, .6)
ql = bez((ix + 2, iy - 12), (ix + 10, iy - 40), (ix + 22, iy - 58), (ix + 38, iy - 70), 12)
poly(c, ql + [(x - 7, y + 5) for x, y in ql[::-1][:8]], WH, K, .8); line(c, ql, K, 1.0)
kx, ky = 770, 404                                                                                        # candle
R_(kx - 4, ky - 30, kx + 4, ky, WH, K, .9); ell(c, kx, ky + 2, 12, 4, BRASS, K, .9)
poly(c, bez((kx, ky - 30), (kx - 5, ky - 36), (kx - 2, ky - 42), (kx, ky - 47), 6) + bez((kx, ky - 47), (kx + 2, ky - 42), (kx + 5, ky - 36), (kx, ky - 30), 6), Y, K, .8)
for k in range(8):
    th = k * math.pi / 4
    line(c, [(kx + 9 * math.cos(th), ky - 38 + 11 * math.sin(th)), (kx + 14 * math.cos(th), ky - 38 + 17 * math.sin(th))], Y, 1.0)
a.hot("desk", 606, 356, 800, 600)

# ---------- armchair with cat
ax, ay = 330, 470
poly(c, [(ax - 84, ay + 86), (ax - 78, ay - 20), (ax + 78, ay - 20), (ax + 84, ay + 86)], K)
back = bez((ax - 70, ay + 10), (ax - 84, ay - 110), (ax + 84, ay - 110), (ax + 70, ay + 10), 24)
poly(c, back, mix(R, WH, .35), K, 1.6)
for i in range(5):                                         # buttoned back
    for j in range(3):
        bx_, by_ = ax - 40 + i * 20 + (j % 2) * 10, ay - 62 + j * 20
        if abs(bx_ - ax) < 58:
            disc(c, bx_, by_, 2.2, R, K, .6)
            line(c, [(bx_ - 6, by_ + 8), (bx_, by_ + 2), (bx_ + 6, by_ + 8)], mix(R, K, .2), .8)
for sgn in (-1, 1):                                        # arms
    c.rounded_rectangle([(ax + sgn * 86 - 22) * S, (ay - 28) * S, (ax + sgn * 86 + 22) * S, (ay + 78) * S], radius=16 * S, fill=mix(R, WH, .2), outline=K, width=int(1.5 * S))
    disc(c, ax + sgn * 86, ay - 8, 13, None, K, .8)
    for k in range(4):
        line(c, [(ax + sgn * 86 - 12 + k * 8, ay + 14), (ax + sgn * 86 - 12 + k * 8, ay + 70)], mix(R, K, .2), .8)
c.rounded_rectangle([(ax - 66) * S, (ay + 8) * S, (ax + 66) * S, (ay + 44) * S], radius=12 * S, fill=mix(R, WH, .45), outline=K, width=int(1.4 * S))   # seat cushion
R_(ax - 64, ay + 44, ax + 64, ay + 80, mix(R, WH, .2), K, 1.3)
for k in range(9):
    line(c, [(ax - 60 + k * 15, ay + 80), (ax - 60 + k * 15, ay + 88)], K, 1.0)                                                                        # fringe
for sgn in (-1, 1):
    R_(ax + sgn * 80 - 5, ay + 78, ax + sgn * 80 + 5, ay + 94, WOOD_D, K, .9)
# blue cushion and the cat, curled
ell(c, ax, ay + 8, 56, 15, mix(B, WH, .35), K, 1.2)
for k in range(-4, 5):
    line(c, [(ax + k * 11, ay - 4 + abs(k) * .8), (ax + k * 12, ay + 20 - abs(k) * .8)], B, .8)
ell(c, ax + 4, ay - 8, 40, 19, mix(R, Y, .5), K, 1.5)                                                        # body
for k in range(-3, 4):
    line(c, bez((ax + 4 + k * 10, ay - 26 + abs(k) * 1.6), (ax + 7 + k * 10, ay - 20), (ax + 7 + k * 10, ay - 14), (ax + 3 + k * 10, ay - 8), 6), K, 1.4)   # tabby stripes
tail = bez((ax + 40, ay - 4), (ax + 52, ay + 12), (ax + 10, ay + 16), (ax - 22, ay + 8), 14)
line(c, tail, K, 9); line(c, tail, mix(R, Y, .5), 6.4)
for q in tail[3::3]:
    line(c, [(q[0], q[1] - 3), (q[0] + 1, q[1] + 3)], K, 1.2)
hx_, hy_ = ax - 30, ay - 4                                                                                   # head, tucked
disc(c, hx_, hy_, 13.5, mix(R, Y, .5), K, 1.4)
poly(c, [(hx_ - 12, hy_ - 6), (hx_ - 11, hy_ - 19), (hx_ - 2, hy_ - 12)], mix(R, Y, .5), K, 1.2); poly(c, [(hx_ + 3, hy_ - 12), (hx_ + 11, hy_ - 18), (hx_ + 12, hy_ - 6)], mix(R, Y, .5), K, 1.2)
c.arc([(hx_ - 9) * S, (hy_ - 4) * S, (hx_ - 2) * S, (hy_ + 2) * S], 10, 170, fill=K, width=int(1.1 * S)); c.arc([(hx_ + 2) * S, (hy_ - 4) * S, (hx_ + 9) * S, (hy_ + 2) * S], 10, 170, fill=K, width=int(1.1 * S))
poly(c, [(hx_ - 1.6, hy_ + 3), (hx_ + 1.6, hy_ + 3), (hx_, hy_ + 5.4)], R); disc(c, hx_ - 4, hy_ + 7, 4, WH, None); disc(c, hx_ + 4, hy_ + 7, 4, WH, None)
for sgn in (-1, 1):
    for k in range(2):
        line(c, [(hx_ + sgn * 5, hy_ + 6 + k * 2), (hx_ + sgn * 19, hy_ + 3 + k * 5)], K, .7)
for k, s_ in enumerate(("z", "z", "Z")):
    text(c, (hx_ - 20 - k * 11, hy_ - 30 - k * 15), s_, font(12 + k * 3, "BoldItalic"), K)
a.hot("cat", ax - 62, ay - 44, ax + 62, ay + 26)

# ---------- hanging lamp from the ridge beam
line(c, [(400, 22), (400, 74)], K, 1.2)
poly(c, [(382, 92), (392, 74), (408, 74), (418, 92)], BRASS, K, 1.1); R_(386, 92, 414, 112, mix(Y, WH, .45), K, 1.0)
line(c, [(400, 92), (400, 112)], K, .8); poly(c, [(384, 112), (416, 112), (410, 118), (390, 118)], BRASS_D, K, .9)

# ---------- sea chest and blanket by the left knee wall
tx, ty = 40, 420
R_(tx - 30, ty, tx + 52, ty + 44, WOOD, K, 1.3); poly(c, [(tx - 30, ty), (tx - 22, ty - 14), (tx + 44, ty - 14), (tx + 52, ty)], WOOD_D, K, 1.2)
for x in (tx - 14, tx + 36):
    R_(x - 3, ty - 13, x + 3, ty + 44, BRASS_D, K, .7)
R_(tx + 6, ty + 6, tx + 16, ty + 18, BRASS, K, .8)
poly(c, [(tx - 10, ty - 14), (tx + 30, ty - 16), (tx + 40, ty + 14), (tx + 24, ty + 22), (tx - 4, ty + 4)], mix(B, WH, .3), K, 1.1)
for k in range(5):
    line(c, [(tx - 6 + k * 8, ty - 13), (tx + 6 + k * 8, ty + 14)], B, 1.0)

# ---------- stair hatch, lower left
poly(c, [(0, 600), (0, 508), (176, 508), (204, 600)], K)
for k in range(5):
    y = 520 + k * 17
    poly(c, [(0, y), (172 + k * 5, y), (174 + k * 5, y + 9), (0, y + 9)], mix(Y, K, .5 + k * .09), None)
    line(c, [(0, y), (172 + k * 5, y)], mix(Y, WH, .2), 1.0)
line(c, [(0, 508), (176, 508), (204, 600)], K, 3.4); line(c, [(0, 508), (176, 508), (204, 600)], WOOD_L, 1.4)
for (x, y) in ((10, 508), (94, 508), (176, 508), (203, 594)):
    line(c, [(x, y), (x, y - 58)], K, 5); line(c, [(x, y), (x, y - 58)], WOOD, 2.8); disc(c, x, y - 60, 5, WOOD, K, 1.0)
for yy_ in (452, 480):
    pts = [(0, yy_), (94, yy_), (176, yy_), (203, yy_ + 86)]
    line(c, pts, K, 4.2); line(c, pts, WOOD_L, 2.0)
a.hot("stairs_back", 0, 444, 212, 600)
a.finish("study")

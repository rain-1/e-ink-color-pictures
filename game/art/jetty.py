"""jetty — the arrival view: boat at the jetty, path up the hill to the printing house."""
import math
import numpy as np
from shore_util import *

rng = np.random.default_rng(11)
a = new_art([(0, mix(B, WH, .4)), (110, mix(B, WH, .72)), (170, (250, 250, 250)), (200, (250, 250, 250)), (250, mix(WH, Y, .2))], seed=4)
c = a.c
HOR = 240

# ---- clouds, gulls
cloud(c, 120, 62, 1.25); cloud(c, 520, 44, 1.0); cloud(c, 720, 108, .8, 5); cloud(c, 230, 138, .6, 5)
for (x, y, s) in ((440, 96, 1.1), (470, 76, .8), (612, 130, .9), (86, 150, .9), (58, 128, .6), (700, 60, .7)):
    gull(c, x, y, s)

# ---- far sea
poly(c, [(0, HOR), (W, HOR), (W, 420), (0, 420)], mix(B, WH, .35))
poly(c, [(0, HOR + 26), (W, HOR + 26), (W, 420), (0, 420)], mix(B, WH, .15))
line(c, [(0, HOR), (W, HOR)], K, 1.0)
sea_lines(c, rng, 150, 0, W, HOR + 3, 400, WH)
# a sail far out
poly(c, [(742, HOR - 2), (742, HOR - 22), (756, HOR - 2)], WH, K, .9); line(c, [(734, HOR - 1), (760, HOR - 1)], K, 1.6)

# ---- the island: far headland with the lighthouse, then the big hill
hn = fbm(7, 90, 3, W, 4)[0]
def head_y(x):
    return 214 + 34 * ((x - 660) / 150) ** 2 + 5 * (hn[int(x) % W] - .5) + (60 * max(0, (x - 752) / 40) ** 2)
hd = [(x, head_y(x)) for x in range(470, 800, 3)]
poly(c, hd + [(800, 300), (470, 300)], mix(G, WH, .3))
# headland cliff face on the right
cf = [(718, head_y(718)), (760, head_y(760)), (790, 262), (800, 268), (800, 300), (700, 300)]
poly(c, cf, mix(Y, WH, .55)); line(c, cf[:4], K, 1.1)
for k in range(9):
    x = 722 + k * 8
    line(c, [(x, head_y(min(x, 760)) + 5), (x + 3, 280 + (k % 3) * 4)], K, .9)
line(c, hd, K, 1.2)
for x in range(480, 716, 9):
    tuft(c, x, head_y(x) + 6 + (x * 7) % 14, 4, rng)

# lighthouse on the headland
LX, LB = 668, head_y(668) + 2
tw = [(LX - 11, LB), (LX - 7, LB - 66), (LX + 7, LB - 66), (LX + 11, LB)]
poly(c, tw, WH)
for k in range(5):
    if k % 2 == 0:
        y0, y1 = LB - k * 13.2, LB - (k + 1) * 13.2
        f0, f1 = k / 5, (k + 1) / 5
        poly(c, [(LX - 11 + 4 * f0, y0), (LX + 11 - 4 * f0, y0), (LX + 11 - 4 * f1, y1), (LX - 11 + 4 * f1, y1)], R)
line(c, tw + [tw[0]], K, 1.2)
poly(c, [(LX - 11, LB - 66), (LX + 11, LB - 66), (LX + 11, LB - 70), (LX - 11, LB - 70)], K)
poly(c, [(LX - 6, LB - 70), (LX + 6, LB - 70), (LX + 6, LB - 82), (LX - 6, LB - 82)], Y, K, 1.0)
line(c, [(LX, LB - 70), (LX, LB - 82)], K, .9)
poly(c, [(LX - 8, LB - 82), (LX, LB - 92), (LX + 8, LB - 82)], R, K, 1.0)
line(c, [(LX, LB - 92), (LX, LB - 98)], K, 1.0)
poly(c, [(LX - 2.5, LB), (LX - 2.5, LB - 9), (LX + 2.5, LB - 9), (LX + 2.5, LB)], K)
c.rectangle([(LX - 1.5) * S, (LB - 44) * S, (LX + 1.5) * S, (LB - 39) * S], fill=K)
# keeper's hut
poly(c, [(LX + 14, LB + 1), (LX + 14, LB - 10), (LX + 32, LB - 10), (LX + 32, LB + 1)], WH, K, 1.0)
poly(c, [(LX + 12, LB - 10), (LX + 23, LB - 18), (LX + 34, LB - 10)], R, K, 1.0)
a.hot("lighthouse_far", LX - 26, LB - 100, LX + 40, LB + 6)

# the main hill
hn2 = fbm(9, 120, 3, W, 4)[0]
def hill_y(x):
    return 150 + 150 * (1 - math.exp(-((x - 300) / 215) ** 2)) + 8 * (hn2[int(min(W - 1, max(0, x)))] - .5) + 110 * max(0, (x - 570) / 110) ** 2
hp = [(x, hill_y(x)) for x in range(0, 700, 3)]
poly(c, hp + [(700, 420), (0, 420)], mix(G, Y, .28))
# shadowed east flank and a lower band
poly(c, [(x, hill_y(x)) for x in range(330, 700, 3)] + [(700, 420), (420, 420), (372, 300)], G)
low = [(x, 330 + 22 * math.sin(x / 90) + 10 * (hn[x % W] - .5)) for x in range(0, 644, 4) if 330 + 22 * math.sin(x / 90) + 12 > hill_y(x)]
poly(c, low + [(low[-1][0], 430), (0, 430)], mix(G, K, .22))
line(c, low, K, 1.0)
line(c, hp, K, 1.4)
# field hedges and furrows on the west slope
for (x0, y0, x1, y1) in ((30, 268, 150, 196), (150, 196, 250, 250), (30, 268, 120, 318), (150, 196, 120, 318), (120, 318, 250, 250)):
    line(c, bez((x0, y0), (x0 * .6 + x1 * .4, y0 * .6 + y1 * .4 - 6), (x0 * .3 + x1 * .7, y0 * .3 + y1 * .7 - 6), (x1, y1), 10), K, 1.6)
for k in range(9):
    t = (k + 1) / 10
    line(c, [(30 + 90 * t, 268 + 50 * t), (150 + 100 * t - 30 * t, 196 + 54 * t + 68 * t * 0)], K, .9) if False else None
    line(c, [(36 + 108 * t, 264 - 62 * t), (124 + 116 * t, 314 - 60 * t)], K, .9)
# trees on the hill
for (x, s) in ((70, 9), (96, 7), (214, 8), (468, 9), (492, 7), (520, 10), (560, 8), (426, 7)):
    y = hill_y(x) + (10 if x < 330 else 26) + (x * 3) % 22
    line(c, [(x, y + s), (x, y - s * .6)], K, 1.6)
    disc(c, x, y - s, s + 1.2, K); disc(c, x, y - s, s, FOREST if x > 330 else G)
    for k in range(4):
        disc(c, x + rng.uniform(-s, s) * .5, y - s + rng.uniform(-s, s) * .5, 1.0, K)
for x in range(8, 636, 7):
    yb = hill_y(x) + rng.uniform(8, 110)
    if yb < 325 + 20 * math.sin(x / 90): tuft(c, x, yb, rng.uniform(3, 6), rng, K, 3)

# ---- the printing house on the hilltop
HX, HB = 268, hill_y(300) + 5
wall = [(HX, HB), (HX, HB - 34), (HX + 78, HB - 34), (HX + 78, HB)]
poly(c, wall, WH)
poly(c, [(HX + 52, HB), (HX + 52, HB - 34), (HX + 78, HB - 34), (HX + 78, HB)], mix(WH, K, .22))
line(c, wall + [wall[0]], K, 1.2)
roof = [(HX - 6, HB - 32), (HX + 10, HB - 58), (HX + 70, HB - 58), (HX + 84, HB - 32)]
poly(c, roof, R, K, 1.2)
for k in range(1, 4):
    f = k / 4
    line(c, [(HX - 6 + 16 * f, HB - 32 - 26 * f), (HX + 84 - 14 * f, HB - 32 - 26 * f)], K, .9)
ch = [(HX + 56, HB - 52), (HX + 56, HB - 92), (HX + 67, HB - 92), (HX + 67, HB - 52)]
poly(c, ch, mix(R, WH, .35), K, 1.1); poly(c, [(HX + 54, HB - 92), (HX + 69, HB - 92), (HX + 69, HB - 96), (HX + 54, HB - 96)], K)
for k in range(5):
    line(c, [(HX + 56, HB - 60 - k * 7), (HX + 67, HB - 60 - k * 7)], K, .9)
poly(c, [(HX + 33, HB), (HX + 33, HB - 20), (HX + 44, HB - 20), (HX + 44, HB)], G, K, 1.0)          # door
for wx in (HX + 9, HX + 58):
    poly(c, [(wx, HB - 12), (wx, HB - 25), (wx + 12, HB - 25), (wx + 12, HB - 12)], Y, K, 1.0)
    line(c, [(wx + 6, HB - 25), (wx + 6, HB - 12)], K, .9); line(c, [(wx, HB - 18.5), (wx + 12, HB - 18.5)], K, .9)
# the hanging sign: a little hand-press
line(c, [(HX - 2, HB - 30), (HX - 22, HB - 30)], K, 1.4); line(c, [(HX - 20, HB - 30), (HX - 20, HB - 27)], K, .9); line(c, [(HX - 6, HB - 30), (HX - 6, HB - 27)], K, .9)
poly(c, [(HX - 23, HB - 27), (HX - 3, HB - 27), (HX - 3, HB - 9), (HX - 23, HB - 9)], WH, K, 1.1)
line(c, [(HX - 19, HB - 12), (HX - 19, HB - 23), (HX - 7, HB - 23), (HX - 7, HB - 12)], K, 1.5)
line(c, [(HX - 13, HB - 23), (HX - 13, HB - 16)], K, 1.5); line(c, [(HX - 17, HB - 15), (HX - 9, HB - 15)], K, 1.8)
line(c, [(HX - 20, HB - 11.5), (HX - 6, HB - 11.5)], K, 1.5)
# garden wall + greenhouse glint beside the house
line(c, [(HX + 78, HB - 8), (HX + 124, HB - 2 + 6)], K, 1.2)
poly(c, [(HX + 92, HB + 1), (HX + 92, HB - 12), (HX + 101, HB - 19), (HX + 110, HB - 12), (HX + 110, HB + 3)], mix(B, WH, .7), K, 1.0)
line(c, [(HX + 101, HB - 19), (HX + 101, HB + 2)], K, .9)
a.hot("house_far", HX - 26, HB - 98, HX + 112, HB + 6)

# ---- beach
bn = fbm(13, 70, 3, W, 4)[0]
def beach_top(x): return 392 + 10 * math.sin(x / 120 + 1) + 8 * (bn[int(x) % W] - .5) + max(0, (x - 560)) * .16
def shore(x):     return 446 + 9 * math.sin(x / 70) + 6 * (bn[(int(x) * 3) % W] - .5) + max(0, (x - 520)) * .1 - max(0, 200 - x) * .05
grass = [(x, beach_top(x)) for x in range(0, 804, 4)]
poly(c, [(0, 380)] + [(x, 372 + 6 * math.sin(x / 40)) for x in range(0, 804, 8)] + [(W, 440), (0, 440)], G)
sand = grass + [(x, shore(x)) for x in range(800, -4, -4)]
poly(c, sand, mix(WH, Y, .3))
line(c, grass, K, 1.2)
pebbles(c, rng, 0, 394, W, 452, 520, [WH, mix(WH, K, .3), mix(Y, WH, .5), mix(WH, B, .25), mix(R, WH, .6)], 1.4, 3.4,
        inside=lambda x, y: beach_top(x) + 4 < y < shore(x) - 3)
for x in range(4, W, 6):
    tuft(c, x + rng.uniform(-2, 2), beach_top(x) + 1, rng.uniform(5, 10), rng, K, 4)

# ---- the path: from the jetty head up to the house
P0 = [(400, 404), (380, 372), (452, 350), (438, 318)]
P1 = [(438, 318), (420, 280), (330, 300), (318, 262)]
P2 = [(318, 262), (306, 232), (332, 214), (306, HB + 1)]
cl = bez(*P0, 16) + bez(*P1, 16)[1:] + bez(*P2, 16)[1:]
def pw(i): return 15 - 12.5 * (i / (len(cl) - 1)) ** .7
Lf = [(x - pw(i), y) for i, (x, y) in enumerate(cl)]; Rt = [(x + pw(i), y) for i, (x, y) in enumerate(cl)]
poly(c, Lf + Rt[::-1], mix(WH, Y, .38))
line(c, Lf, K, 1.1); line(c, Rt, K, 1.1)
for i in range(2, len(cl) - 4, 2):
    x, y = cl[i]
    line(c, [(x - pw(i) * .5, y), (x + pw(i) * .3, y + 1)], K, .9)
# fence along the lower path
for i in range(0, 30, 3):
    x, y = Rt[i]; h = 7 + pw(i) * .9
    line(c, [(x + 6, y + 1), (x + 6, y - h)], K, 1.5)
    if i + 3 < 30:
        x2, y2 = Rt[i + 3]; h2 = 7 + pw(i + 3) * .9
        line(c, [(x + 6, y - h * .8), (x2 + 6, y2 - h2 * .8)], K, 1.0); line(c, [(x + 6, y - h * .4), (x2 + 6, y2 - h2 * .4)], K, 1.0)
a.hot("path", 345, 255, 480, 398)

# wildflowers on the lower slope
for i in range(170):
    x = rng.uniform(0, W); y = rng.uniform(338, 392)
    if y > beach_top(x) - 5 or abs(x - 415) < 46 and y > 345: continue
    if rng.random() < .55:
        flower(c, x, y, rng.uniform(1.8, 3.0), [R, Y, WH, Y, WH][int(rng.integers(5))], rng, 6)
    else:
        tuft(c, x, y + 5, rng.uniform(5, 9), rng, K, 3)

# ---- near water
wn = [(x, shore(x)) for x in range(0, 804, 4)]
poly(c, wn + [(W, H), (0, H)], B)
dn = fbm(21, 60, 2, W, H)
for y in range(470, 600, 4):                # darker troughs, drawn as tone bands
    run = []
    for x in range(0, 804, 6):
        yy = y + 4 * math.sin(x / 26 + y / 9)
        if dn[min(H - 1, int(yy)), min(W - 1, x)] > .52: run.append((x, yy))
        else:
            if len(run) > 2: line(c, run, mix(B, K, .35), 2.2)
            run = []
    if len(run) > 2: line(c, run, mix(B, K, .35), 2.2)
# foam along the shore
foam = [(x, shore(x) + 2.5 + 1.5 * math.sin(x / 9)) for x in range(0, 804, 4)]
line(c, foam, WH, 2.6); line(c, wn, K, 1.0)
for k in (9, 17):
    for x0 in range(int(rng.integers(0, 40)), W, 70):
        seg = [(x, shore(x) + k + 2 * math.sin(x / 11 + k)) for x in range(x0, x0 + int(rng.integers(24, 50)), 4)]
        line(c, seg, WH, 1.1)
sea_lines(c, rng, 190, 0, W, 470, 598, WH, wmin=10, wmax=30)
a.hot("sea", 0, 452, 235, 600)

# ---- the jetty, in perspective, running from the viewer to the beach
def jx(y, side):                     # side -1 / +1
    f = (y - 398) / (600 - 398)
    return 400 + side * (34 + 150 * f ** 1.25) - 6 * (1 - f)
ys = [398]
while ys[-1] < 606:
    f = (ys[-1] - 398) / 202
    ys.append(ys[-1] + 6 + 20 * f ** 1.2)
# underside shadow + piles
shadow = [(jx(y, -1) - 2, y + 7 + 12 * (y - 398) / 202) for y in ys] + [(jx(y, 1) + 2, y + 7 + 12 * (y - 398) / 202) for y in ys[::-1]]
poly(c, [p for p in shadow if True], mix(B, K, .6))
WOOD = [mix(Y, WH, .45), mix(Y, K, .16), mix(R, Y, .78), mix(Y, WH, .25), mix(Y, K, .28)]
for i in range(len(ys) - 1):
    y0, y1 = ys[i], ys[i + 1]
    q = [(jx(y0, -1), y0), (jx(y0, 1), y0), (jx(y1, 1), y1), (jx(y1, -1), y1)]
    poly(c, q, WOOD[(i * 3 + i // 2) % len(WOOD)], K, 1.1)
    # grain + nails
    n_g = 2 + i // 2
    for k in range(n_g):
        gx0 = rng.uniform(.05, .7); gl = rng.uniform(.1, .28); gy = y0 + (y1 - y0) * rng.uniform(.25, .8)
        xa = jx(gy, -1) + (jx(gy, 1) - jx(gy, -1)) * gx0; xb = xa + (jx(gy, 1) - jx(gy, -1)) * gl
        line(c, [(xa, gy), (xb, gy + rng.uniform(-.6, .6))], K, .9)
    ym = (y0 + y1) / 2
    if y1 - y0 > 9:
        for sd in (-1, 1):
            disc(c, jx(ym, sd) - sd * (5 + (y0 - 398) * .04), ym, 1.1 + (y0 - 398) * .006, K)
# posts down each side
def post(x, y, h, w_):
    poly(c, [(x - w_, y), (x - w_, y - h), (x + w_, y - h), (x + w_, y)], mix(Y, K, .35))
    poly(c, [(x, y), (x, y - h), (x + w_, y - h), (x + w_, y)], mix(Y, K, .6))
    line(c, [(x - w_, y), (x - w_, y - h), (x + w_, y - h), (x + w_, y), (x - w_, y)], K, 1.3)
    ell(c, x, y - h, w_, w_ * .42, mix(Y, WH, .35), K, 1.2)
    for k in range(3):
        line(c, [(x - w_ * .5 + k * w_ * .45, y - h * .2), (x - w_ * .5 + k * w_ * .45, y - h * .75)], K, .9)
post_at = []
for y in (402, 428, 466, 520, 588):
    f = (y - 398) / 202
    for sd in (-1, 1):
        x = jx(y, sd) + sd * (3 + 5 * f)
        post(x, y + 4 + 10 * f, 16 + 44 * f, 3.4 + 7 * f)
        post_at.append((x, y + 4 + 10 * f - (16 + 44 * f), sd))
# rope swags between the posts on the left
lp = [p for p in post_at if p[2] < 0]
for (x0, y0, _), (x1, y1, _) in zip(lp[:-1], lp[1:]):
    sag = bez((x0, y0 + 6), (x0 * .7 + x1 * .3, y0 + 26 + (y1 - y0) * .5), (x0 * .3 + x1 * .7, y1 + 30), (x1, y1 + 8), 14)
    line(c, sag, K, 3.0); line(c, sag, mix(Y, WH, .35), 1.4)
# a coil of rope and a crab-pot on the planks
for r in (15, 11, 7, 3.5):
    ell(c, 352, 548, r * 1.5, r * .62, mix(Y, WH, .35), K, 1.2)
pot = [(418, 500), (418, 478), (452, 478), (452, 500)]
poly(c, pot, mix(Y, K, .3), K, 1.2); ell(c, 435, 478, 17, 5, mix(Y, WH, .4), K, 1.2)
for k in range(6):
    line(c, [(420 + k * 6, 480), (420 + k * 6, 500)], K, .9)
line(c, [(418, 489), (452, 489)], K, .9)

# ---- the rowing boat, tied on the right
BX, BY = 624, 512
hull_o = bez((BX - 118, BY - 14), (BX - 70, BY - 44), (BX + 70, BY - 40), (BX + 122, BY - 10), 24) + \
         bez((BX + 122, BY - 10), (BX + 78, BY + 46), (BX - 66, BY + 50), (BX - 118, BY - 14), 24)
poly(c, [(x, y + 9) for x, y in hull_o], mix(B, K, .6))                       # water shadow
poly(c, hull_o, R)
side = bez((BX - 118, BY - 14), (BX - 62, BY + 22), (BX + 74, BY + 20), (BX + 122, BY - 10), 24)
inner = bez((BX - 104, BY - 14), (BX - 64, BY - 36), (BX + 66, BY - 33), (BX + 108, BY - 11), 24) + side[::-1][2:-2]
ins = bez((BX - 104, BY - 14), (BX - 64, BY - 36), (BX + 66, BY - 33), (BX + 108, BY - 11), 24) + \
      bez((BX + 108, BY - 11), (BX + 70, BY + 12), (BX - 60, BY + 14), (BX - 104, BY - 14), 24)
poly(c, ins, mix(Y, WH, .4))
# planking lines on the outside
for k in (.33, .66):
    pl = bez((BX - 116 + 10 * k, BY - 12 + 8 * k), (BX - 64, BY + 22 + 26 * k), (BX + 74, BY + 20 + 24 * k), (BX + 120 - 8 * k, BY - 8 + 8 * k), 20)
    line(c, pl, K, 1.0)
poly(c, [(x, y) for x, y in side] + [(x, y + 5) for x, y in side[::-1]], WH)   # gunwale stripe
line(c, [(x, y + 5) for x, y in side], K, 1.0)
# ribs + bottom boards
for k in range(1, 12):
    t = k / 12
    xt = BX - 104 + 212 * t
    yt = BY - 14 - 21 * math.sin(math.pi * t) + 3 * t
    yb = BY - 14 + 26 * math.sin(math.pi * t) * .98 + 3 * t
    line(c, [(xt, yt + 1), (xt + 3, (yt + yb) / 2), (xt, yb - 1)], K, .9)
line(c, [(BX - 84, BY - 12), (BX + 90, BY - 9)], K, .9)
# thwarts (seats)
for xs in (-58, 4, 66):
    t = (xs + 104) / 212
    yt = BY - 14 - 21 * math.sin(math.pi * t) + 3 * t + 3; yb = BY - 14 + 26 * math.sin(math.pi * t) + 3 * t - 3
    poly(c, [(BX + xs - 8, yt), (BX + xs + 8, yt), (BX + xs + 9, yb), (BX + xs - 9, yb)], mix(Y, K, .25), K, 1.1)
line(c, ins + [ins[0]], K, 1.3)
line(c, hull_o + [hull_o[0]], K, 1.6)
# oars laid along the boat
for (x0, y0, x1, y1) in ((BX - 92, BY - 10, BX + 60, BY - 24), (BX - 80, BY + 2, BX + 84, BY - 2)):
    line(c, [(x0, y0), (x1, y1)], K, 3.4); line(c, [(x0, y0), (x1, y1)], mix(Y, WH, .3), 1.8)
    dx, dy = (x1 - x0) / 160, (y1 - y0) / 160
    blade = leaf(x1 - dx * 4, y1 - dy * 4, math.atan2(y1 - y0, x1 - x0), 34, 6, 8)
    poly(c, blade, WH, K, 1.1)
# bundle on the stern seat, lantern on the bow seat
bx, by = BX - 58, BY - 14
poly(c, blob(bx, by - 6, 15, 12, np.random.default_rng(3), 12, .1), mix(B, WH, .55), K, 1.2)
line(c, bez((bx - 12, by - 9), (bx - 4, by - 3), (bx + 6, by - 3), (bx + 13, by - 10), 8), K, .9)
line(c, [(bx - 3, by - 17), (bx - 8, by - 25)], K, 1.4); line(c, [(bx + 2, by - 17), (bx + 8, by - 24)], K, 1.4); disc(c, bx, by - 17, 3, R, K, 1.0)
for k in range(5):
    disc(c, bx - 8 + k * 4.5, by - 2 + (k % 2) * 2, 1.0, WH)
lx, ly = BX + 66, BY - 14
poly(c, [(lx - 7, ly), (lx - 7, ly - 3), (lx + 7, ly - 3), (lx + 7, ly)], K)
poly(c, [(lx - 5.5, ly - 3), (lx - 5.5, ly - 18), (lx + 5.5, ly - 18), (lx + 5.5, ly - 3)], Y, K, 1.2)
line(c, [(lx, ly - 3), (lx, ly - 18)], K, .9)
poly(c, leaf(lx, ly - 5, -math.pi / 2, 9, 2.6, 6), R)
poly(c, [(lx - 7, ly - 18), (lx, ly - 25), (lx + 7, ly - 18)], K)
c.arc([(lx - 6) * S, (ly - 36) * S, (lx + 6) * S, (ly - 22) * S], 180, 360, fill=K, width=int(1.2 * S))
# painter (mooring rope) from the bow to the nearest right-hand post
rp = [p for p in post_at if p[2] > 0][3]
rope = bez((BX - 116, BY - 14), (BX - 150, BY + 8), (rp[0] + 34, rp[1] + 44), (rp[0] + 4, rp[1] + 14), 18)
line(c, rope, K, 3.0); line(c, rope, mix(Y, WH, .35), 1.4)
for k in range(3):
    line(c, [(rp[0] - 12, rp[1] + 11 + k * 3.4), (rp[0] + 12, rp[1] + 11 + k * 3.4)], K, 2.6)
# ripples round the boat
for k in range(7):
    x0 = BX - 120 + k * 36 + rng.uniform(-6, 6)
    line(c, [(x0, BY + 50 + (k % 2) * 6), (x0 + 22, BY + 49 + (k % 2) * 6)], WH, 1.3)
a.hot("boat", BX - 124, BY - 52, BX + 128, BY + 48)

a.finish("jetty")

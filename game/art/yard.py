"""yard — front of the printing house: door with a note, well, woodpile, garden gate."""
import math
from kit import *

rng = np.random.default_rng(7)
a = Art(CREAM, crisp=True); c = a.c
yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32); X, Yv = xx / S, yy / S

# ---- sky ramp: blue high, cream low
n = fbm(1, 150 * S, 3, W * S, H * S)
t = np.clip((Yv + (n - .5) * 60) / 250, 0, 1)[..., None]
sky = np.array(mix(B, WH, .45), np.float32) * (1 - t) + np.array(mix(WH, Y, .3), np.float32) * t
a.col = Image.fromarray(np.clip(sky, 1, 254).astype(np.uint8)); c = a.c = ImageDraw.Draw(a.col)
for (x, y, s) in ((110, 60, 1.2), (330, 40, .8), (640, 80, 1.3), (760, 36, .7)):
    for k in range(6):
        ell(c, x + (k - 2.5) * 17 * s, y + (k % 2) * 5 * s, 20 * s, 8 * s, WH)
    for k in range(3):
        line(c, [(x - 40 * s + k * 10, y + 11 * s + k * 3.4), (x + 36 * s - k * 8, y + 11 * s + k * 3.4)], K, .8)
for (x, y, s) in ((210, 110, 1.), (236, 96, .7), (700, 150, .8)):
    line(c, bez((x - 9 * s, y - 2 * s), (x - 5 * s, y - 7 * s), (x - 2 * s, y - 4 * s), (x, y)), K, 1.3)
    line(c, bez((x, y), (x + 2 * s, y - 5 * s), (x + 6 * s, y - 7 * s), (x + 10 * s, y - 1 * s)), K, 1.3)

# ---- sea strip and far hills
c.rectangle([0, 205 * S, W * S, 250 * S], fill=mix(B, WH, .2))
for y in range(210, 250, 5):
    for x in range(int(rng.integers(0, 30)), W, 46):
        line(c, [(x, y), (x + 20, y)], WH, .8)
line(c, [(0, 205), (W, 205)], K, 1.0)
def hill(y0, amp, seed, col, hatch=None):
    hn = fbm(seed, 160, 3, W, 4)[0]
    ys = [y0 - amp * (hn[x] - .5) * 2 for x in range(W)]
    poly(c, [(x, ys[x]) for x in range(W)] + [(W, H), (0, H)], col)
    line(c, [(x, ys[x]) for x in range(0, W, 2)], K, 1.2)
    return ys
h1 = hill(250, 22, 3, mix(G, WH, .35))
for x in range(6, W, 7):
    line(c, [(x, h1[x] + 4), (x - 3, h1[x] + 10 + (x * 5) % 8)], K, .7)
h2 = hill(292, 10, 5, mix(G, Y, .3))
# trees behind the house
for (x, r) in ((250, 30), (285, 22), (665, 34), (705, 24), (742, 30), (60, 26), (95, 20)):
    y = h2[x] - r * .6
    line(c, [(x, y + r), (x, y + r + 16)], K, 3)
    disc(c, x, y, r, G, K, 1.2)
    for k in range(int(r * 1.2)):
        th = rng.uniform(0, 6.28); rr = rng.uniform(0, r - 4)
        px, py = x + rr * math.cos(th), y + rr * math.sin(th)
        c.arc([(px - 4) * S, (py - 3) * S, (px + 4) * S, (py + 3) * S], 200, 340, fill=K, width=2)
    for k in range(4):
        th = rng.uniform(0, 6.28); rr = rng.uniform(0, r - 6)
        disc(c, x + rr * math.cos(th), y + rr * math.sin(th), 2.4, R, K, .7)

# ---- yard ground and cobbled paths
poly(c, [(0, 330), (W, 330), (W, H), (0, H)], mix(G, Y, .18))
poly(c, [(x, h2[x]) for x in range(W)] + [(W, 340), (0, 340)], mix(G, Y, .3))
path = [(432, 430), (508, 430), (560, 500), (800, 470), (800, 530), (600, 548), (640, 600), (300, 600), (380, 500)]
poly(c, path, mix(WH, Y, .22), K, 1.2)
pm = Image.new("L", (W * S, H * S), 0); poly(ImageDraw.Draw(pm), path, 255); pmn = np.asarray(pm)
for i in range(520):
    x, y = rng.uniform(300, 800), rng.uniform(432, 600)
    if pmn[int(y * S), int(min(W - 1, x) * S)] and pmn[int(min(H - 1, y + 5) * S), int(min(W - 1, x + 7) * S)]:
        s = .6 + (y - 430) / 240
        ell(c, x, y, 5.5 * s, 3.2 * s, WH if i % 3 else mix(WH, K, .2), K, .8)
# grass tufts and flowers
def tuft(x, y, s=1, col=K):
    for k in range(4):
        b = (k - 1.5) * 2.4 * s
        line(c, bez((x, y), (x, y - 5 * s), (x + b * .5, y - 8 * s), (x + b, y - 10 * s), 5), col, .8)
for i in range(420):
    x, y = rng.uniform(0, W), rng.uniform(338, H)
    if not pmn[int(y * S), int(x * S)]:
        tuft(x, y, .5 + (y - 330) / 300, K if i % 3 else FOREST)
def flower(x, y, h, col):
    line(c, bez((x, y), (x + 2, y - h * .4), (x - 2, y - h * .7), (x, y - h), 8), K, 1.2)
    for k in range(6):
        yy_ = y - h + k * h * .1
        ell(c, x + (3.5 if k % 2 else -3.5), yy_, 3.6 - k * .2, 2.8, col, K, .7)
    poly(c, leaf(x, y - h * .25, -2.4, 12, 3.4, 6), G, K, .7); poly(c, leaf(x, y - h * .15, -.7, 12, 3.4, 6), G, K, .7)

# ---- garden wall and gate at the left
poly(c, [(0, 300), (150, 304), (150, 396), (0, 404)], mix(WH, Y, .18), K, 1.4)
for row in range(8):
    y = 306 + row * 12
    for k in range(9):
        x = (k * 20 + (10 if row % 2 else 0)) - 6
        if x < 146:
            c.rounded_rectangle([max(0, x) * S, y * S, min(148, x + 18) * S, (y + 10) * S], radius=6, outline=K, width=2,
                                fill=(WH, mix(WH, K, .18), mix(WH, Y, .3))[int(rng.integers(3))])
poly(c, [(-2, 296), (152, 300), (152, 306), (-2, 302)], mix(WH, K, .3), K, 1.2)
gx0, gx1 = 44, 104
c.pieslice([gx0 * S, 300 * S, gx1 * S, 360 * S], 180, 360, fill=K)
c.rectangle([gx0 * S, 330 * S, gx1 * S, 400 * S], fill=K)
c.pieslice([(gx0 + 4) * S, 305 * S, (gx1 - 4) * S, 357 * S], 180, 360, fill=mix(G, WH, .3))
c.rectangle([(gx0 + 4) * S, 330 * S, (gx1 - 4) * S, 400 * S], fill=mix(G, WH, .3))
for k in range(6):                     # gate bars, standing ajar
    x = gx0 + 8 + k * 8.6
    line(c, [(x, 322 - 10 * math.sin(k / 5 * math.pi)), (x, 398)], K, 2.2)
line(c, [(gx0 + 5, 345), (gx1 - 5, 345)], K, 2.2); line(c, [(gx0 + 5, 385), (gx1 - 5, 385)], K, 2.2)
for i in range(16):                    # climbing rose over the arch
    th = math.pi + i / 15 * math.pi
    x, y = 74 + 40 * math.cos(th), 332 + 40 * math.sin(th)
    poly(c, leaf(x, y, th + 1.2, 11, 3.6, 6), G, K, .7)
    if i % 2 == 0: disc(c, x + 3, y - 4, 4, R, K, .8); disc(c, x + 3, y - 4, 1.2, Y)
a.hot("gate", 30, 290, 118, 404)

# ---- the house
HX0, HX1, WY0, WY1 = 300, 640, 228, 432
poly(c, [(HX0, WY0), (HX1, WY0), (HX1, WY1), (HX0, WY1)], mix(WH, Y, .12), K, 1.6)
for row in range(17):                  # stonework
    y = WY0 + 4 + row * 12
    for k in range(18):
        x = HX0 + 3 + k * 19.5 + (9 if row % 2 else 0)
        if x + 17 < HX1 and rng.random() < .8:
            c.rounded_rectangle([x * S, y * S, (x + 17) * S, (y + 10) * S], radius=6, outline=K, width=2,
                                fill=(WH, WH, mix(WH, K, .15), mix(WH, Y, .3), mix(WH, R, .18))[int(rng.integers(5))])
# thatch roof
roof = [(276, 236), (332, 112), (608, 112), (664, 236)]
poly(c, roof, mix(R, Y, .78), K, 1.8)
for i in range(150):
    t_ = rng.uniform(0, 1); u_ = rng.uniform(0.03, .95)
    xt = 332 + 276 * t_; xb = 276 + 388 * t_
    x0, y0 = xt + (xb - xt) * u_, 112 + 124 * u_
    line(c, [(x0, y0), (x0 + (xb - xt) * .09, y0 + 11)], K, .8)
for u_ in (.33, .66):
    line(c, [(332 - 56 * u_, 112 + 124 * u_), (608 + 56 * u_, 112 + 124 * u_)], K, 1.0)
poly(c, [(326, 104), (614, 104), (620, 116), (320, 116)], mix(Y, K, .35), K, 1.4)       # ridge
for x in range(332, 612, 9):
    line(c, [(x, 104), (x + 4, 116)], K, .8)
# chimney, smokeless
poly(c, [(548, 52), (592, 52), (592, 150), (548, 132)], mix(R, WH, .15), K, 1.6)
for row in range(8):
    y = 58 + row * 10
    line(c, [(548, y), (592, y)], K, .8)
    for k in range(3):
        line(c, [(556 + k * 14 + (7 if row % 2 else 0), y), (556 + k * 14 + (7 if row % 2 else 0), y + 10)], K, .8)
poly(c, [(542, 44), (598, 44), (598, 54), (542, 54)], mix(WH, K, .3), K, 1.4)
# dormer (the study window)
poly(c, [(426, 200), (470, 140), (514, 200)], mix(R, Y, .6), K, 1.6)
poly(c, [(440, 200), (440, 172), (470, 152), (500, 172), (500, 200)], WH, K, 1.4)
c.rectangle([448 * S, 174 * S, 492 * S, 200 * S], fill=mix(B, K, .3), outline=K, width=4)
line(c, [(470, 174), (470, 200)], K, 1.2); line(c, [(448, 187), (492, 187)], K, 1.2)
# windows with shutters and boxes
def window(x0, y0, w_, h_):
    c.rectangle([(x0 - 4) * S, (y0 - 4) * S, (x0 + w_ + 4) * S, (y0 + h_ + 4) * S], fill=WH, outline=K, width=4)
    c.rectangle([x0 * S, y0 * S, (x0 + w_) * S, (y0 + h_) * S], fill=mix(B, K, .35), outline=K, width=4)
    for k in (1, 2):
        line(c, [(x0 + w_ * k / 3, y0), (x0 + w_ * k / 3, y0 + h_)], K, 1.2)
    line(c, [(x0, y0 + h_ / 2), (x0 + w_, y0 + h_ / 2)], K, 1.2)
    poly(c, [(x0 + 6, y0 + h_ - 4), (x0 + 22, y0 + 8), (x0 + 30, y0 + 8), (x0 + 14, y0 + h_ - 4)], mix(B, WH, .5))
    for sx in (x0 - 24, x0 + w_ + 6):
        c.rectangle([sx * S, (y0 - 4) * S, (sx + 18) * S, (y0 + h_ + 4) * S], fill=B, outline=K, width=4)
        for k in range(6):
            line(c, [(sx + 3, y0 + 2 + k * (h_ / 6)), (sx + 15, y0 + 2 + k * (h_ / 6))], K, .8)
    c.rectangle([(x0 - 8) * S, (y0 + h_ + 4) * S, (x0 + w_ + 8) * S, (y0 + h_ + 16) * S], fill=mix(R, K, .4), outline=K, width=4)
    for k in range(7):
        fx = x0 - 2 + k * (w_ + 4) / 6
        poly(c, leaf(fx, y0 + h_ + 5, -1.57 + (k - 3) * .15, 10, 3, 5), G, K, .6)
        disc(c, fx + (k % 2) * 2 - 1, y0 + h_ - 4 - (k % 3) * 2, 3.4, (R, Y, WH)[k % 3], K, .8)
window(336, 300, 60, 62); window(546, 300, 60, 62)
a.hot("window", 310, 290, 420, 384)
# door, step, note
c.pieslice([430 * S, 290 * S, 510 * S, 362 * S], 180, 360, fill=K)
c.rectangle([430 * S, 326 * S, 510 * S, 432 * S], fill=K)
c.pieslice([435 * S, 296 * S, 505 * S, 360 * S], 180, 360, fill=R)
c.rectangle([435 * S, 327 * S, 505 * S, 430 * S], fill=R)
for x in (452, 470, 488):
    line(c, [(x, 300 + abs(x - 470) * .5), (x, 430)], K, 1.0)
for y in (340, 410):
    c.rectangle([436 * S, y * S, 504 * S, (y + 7) * S], fill=K)
disc(c, 494, 384, 3.6, Y, K, 1.0)
poly(c, [(452, 352), (480, 350), (482, 388), (454, 390)], WH, K, 1.2)        # the note
for k in range(5):
    line(c, [(457, 358 + k * 6), (477 - (k == 4) * 8, 357 + k * 6)], K, .8)
disc(c, 467, 353, 2, R, K, .7)
poly(c, [(420, 432), (520, 432), (528, 444), (412, 444)], mix(WH, K, .25), K, 1.4)
a.hot("door", 430, 292, 510, 440); a.hot("note", 450, 348, 484, 392)
# lantern by the door
line(c, [(520, 318), (534, 318)], K, 2); c.rectangle([528 * S, 320 * S, 542 * S, 342 * S], fill=Y, outline=K, width=4)
poly(c, [(525, 320), (535, 311), (545, 320)], K)
# hanging sign: a hand-press
line(c, [(404, 250), (404, 262)], K, 1.2); line(c, [(536, 250), (536, 262)], K, 1.2)
line(c, [(396, 250), (544, 250)], K, 3)
c.rounded_rectangle([396 * S, 260 * S, 544 * S, 290 * S], radius=10, fill=WH, outline=K, width=5)
px = 420
c.rectangle([(px - 10) * S, 266 * S, (px - 7) * S, 286 * S], fill=K); c.rectangle([(px + 7) * S, 266 * S, (px + 10) * S, 286 * S], fill=K)
c.rectangle([(px - 12) * S, 264 * S, (px + 12) * S, 268 * S], fill=K); c.rectangle([(px - 6) * S, 276 * S, (px + 6) * S, 279 * S], fill=K)
line(c, [(px, 268), (px, 276)], K, 2); line(c, [(px, 271), (px + 16, 267)], K, 1.6)
c.rectangle([(px - 13) * S, 283 * S, (px + 13) * S, 287 * S], fill=K)
text(c, (488, 275), "SIX INKS", font(15, "Bold"), K)
a.hot("sign", 392, 246, 548, 292)
# ivy up the corner
for i in range(26):
    y = 430 - i * 7.6; x = 306 + 5 * math.sin(i * .9)
    poly(c, leaf(x, y, -.6 + (i % 2) * 3.6, 12, 4.4, 6), G, K, .7)

# ---- the well
wx, wy = 196, 430
line(c, [(wx - 44, wy - 10), (wx - 44, wy - 96)], K, 5); line(c, [(wx + 44, wy - 10), (wx + 44, wy - 96)], K, 5)
line(c, [(wx - 44, wy - 10), (wx - 44, wy - 96)], mix(Y, K, .5), 2.6); line(c, [(wx + 44, wy - 10), (wx + 44, wy - 96)], mix(Y, K, .5), 2.6)
poly(c, [(wx - 62, wy - 92), (wx, wy - 130), (wx + 62, wy - 92)], mix(R, K, .3), K, 1.6)
for k in range(9):
    line(c, [(wx - 54 + k * 13.5, wy - 93), (wx - 54 + k * 13.5 + (wx - (wx - 54 + k * 13.5)) * .5, wy - 93 - 18 + abs(k - 4) * 4.5)], K, .8)
line(c, [(wx - 44, wy - 70), (wx + 56, wy - 70)], K, 3.4)
line(c, [(wx + 56, wy - 70), (wx + 56, wy - 56), (wx + 66, wy - 56)], K, 2.4)
line(c, [(wx, wy - 70), (wx, wy - 34)], K, 1.2)
poly(c, [(wx - 9, wy - 34), (wx + 9, wy - 34), (wx + 7, wy - 18), (wx - 7, wy - 18)], mix(WH, K, .25), K, 1.2)
c.arc([(wx - 9) * S, (wy - 42) * S, (wx + 9) * S, (wy - 26) * S], 180, 360, fill=K, width=3)
c.rectangle([(wx - 50) * S, (wy - 16) * S, (wx + 50) * S, (wy + 34) * S], fill=mix(WH, K, .12))
ell(c, wx, wy + 34, 50, 13, mix(WH, K, .12), K, 1.4)
c.rectangle([(wx - 49) * S, (wy - 16) * S, (wx + 49) * S, (wy + 32) * S], fill=mix(WH, K, .12))
line(c, [(wx - 50, wy - 16), (wx - 50, wy + 34)], K, 1.4); line(c, [(wx + 50, wy - 16), (wx + 50, wy + 34)], K, 1.4)
for row in range(4):
    for k in range(7):
        x = wx - 48 + k * 14.5 + (7 if row % 2 else 0); y = wy - 6 + row * 11 + 5 * (1 - ((x - wx + 6) / 50) ** 2)
        if x + 12 < wx + 50:
            c.rounded_rectangle([x * S, y * S, (x + 12) * S, (y + 9) * S], radius=6, outline=K, width=2, fill=WH if (k + row) % 3 else mix(WH, K, .25))
ell(c, wx, wy - 16, 50, 13, mix(WH, K, .3), K, 1.4); ell(c, wx, wy - 16, 38, 9, mix(B, K, .5), K, 1.2)
c.arc([(wx - 20) * S, (wy - 20) * S, (wx + 10) * S, (wy - 12) * S], 200, 340, fill=WH, width=2)
a.hot("well", 134, 296, 266, 470)

# ---- woodpile under a lean-to
lx0, lx1, ly = 664, 792, 446
poly(c, [(lx0 - 8, 372), (lx1 + 8, 356), (lx1 + 8, 366), (lx0 - 8, 382)], mix(R, K, .35), K, 1.4)
line(c, [(lx0, 380), (lx0, ly)], K, 4); line(c, [(lx1, 364), (lx1, ly)], K, 4)
for row in range(5):
    for k in range(8 - row % 2):
        x = lx0 + 12 + k * 15.4 + (7.5 if row % 2 else 0); y = ly - 8 - row * 13.4
        if y - 8 > 372 - (x - lx0) * .12:
            disc(c, x, y, 7.4, mix(Y, WH, .5) if (k + row) % 3 else mix(R, Y, .7), K, 1.0)
            disc(c, x, y, 4.2, None, K, .7); disc(c, x, y, 1.4, K)
# axe in a chopping block
ell(c, 646, 470, 20, 7, mix(Y, WH, .5), K, 1.2); c.rectangle([626 * S, 470 * S, 666 * S, 492 * S], fill=mix(Y, K, .4))
line(c, [(626, 470), (626, 492)], K, 1.2); line(c, [(666, 470), (666, 492)], K, 1.2); c.arc([626 * S, 485 * S, 666 * S, 499 * S], 0, 180, fill=K, width=4)
ell(c, 646, 470, 20, 7, mix(Y, WH, .5), K, 1.2); ell(c, 646, 470, 11, 3.6, None, K, .7)
line(c, [(650, 468), (676, 430)], K, 3.2); poly(c, [(640, 462), (654, 456), (658, 470), (646, 474)], mix(WH, K, .3), K, 1.0)
a.hot("woodpile", 620, 352, 800, 500)

# ---- signpost to the light
line(c, [(736, 560), (736, 486)], K, 4.4)
poly(c, [(716, 492), (776, 492), (790, 502), (776, 512), (716, 512)], WH, K, 1.4)
text(c, (748, 502), "LIGHT", font(12, "Bold"), K)
a.hot("path_right", 690, 476, 800, 560); a.hot("path_down", 300, 540, 640, 600)

# ---- hens and foxgloves in the foreground
def hen(x, y, s, col):
    ell(c, x, y, 13 * s, 9 * s, col, K, 1.1)
    poly(c, [(x - 10 * s, y - 4 * s), (x - 22 * s, y - 14 * s), (x - 14 * s, y + 2 * s)], col, K, 1.0)
    disc(c, x + 12 * s, y - 9 * s, 5 * s, col, K, 1.0)
    poly(c, [(x + 16 * s, y - 9 * s), (x + 22 * s, y - 7 * s), (x + 16 * s, y - 6 * s)], Y, K, .7)
    poly(c, [(x + 10 * s, y - 14 * s), (x + 12 * s, y - 18 * s), (x + 14 * s, y - 14 * s)], R, K, .7)
    disc(c, x + 13 * s, y - 10 * s, .9, K)
    line(c, [(x - 2 * s, y + 8 * s), (x - 3 * s, y + 15 * s)], K, 1.0); line(c, [(x + 4 * s, y + 8 * s), (x + 5 * s, y + 15 * s)], K, 1.0)
    c.arc([(x - 8 * s) * S, (y - 5 * s) * S, (x + 6 * s) * S, (y + 5 * s) * S], 20, 170, fill=K, width=2)
hen(110, 500, 1.2, WH); hen(250, 536, 1.4, mix(R, Y, .45)); hen(60, 548, 1.0, WH)
a.hot("hens", 30, 470, 290, 570)
for (x, h_, col) in ((18, 70, R), (40, 96, mix(R, WH, .5)), (64, 60, WH), (150, 76, mix(R, B, .4)), (176, 54, R), (560, 60, Y), (590, 44, WH)):
    flower(x, 596 if x < 300 else 590, h_, col)
a.finish("yard")

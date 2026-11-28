"""garden — walled cottage garden behind the printing house. Variant `nocan`."""
import math
import numpy as np
from kit import *

SOIL = mix(R, K, .62)
STONE = mix(WH, K, .22)


def rect(c, x0, y0, x1, y1, fill, outline=K, w=1.0):
    poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, outline, w)


def draw(variant=None):
    rng = np.random.default_rng(7)
    a = Art(PALE, crisp=True)
    c = a.c

    # ---- sky: afternoon gold, low sun, clouds
    for i, col in enumerate((mix(WH, B, .28), mix(WH, B, .18), mix(WH, B, .08), PALE, PALE, CREAM)):
        rect(c, 0, i * 28, W, i * 28 + 29, col, None)
    sx, sy = 520, 58
    for r, col in ((70, mix(WH, Y, .45)), (50, mix(WH, Y, .7)), (34, Y)):
        disc(c, sx, sy, r, col)
    disc(c, sx, sy, 24, Y, K, 1.2)
    for i in range(24):
        th = i * math.pi / 12
        r1 = 44 if i % 2 else 60
        line(c, [(sx + 29 * math.cos(th), sy + 29 * math.sin(th)), (sx + r1 * math.cos(th), sy + r1 * math.sin(th))], K, .9)
    for (x, y, s) in ((120, 50, 1.2), (330, 34, .9), (700, 90, 1.0)):
        for k in range(6):
            ell(c, x + (k - 2.5) * 16 * s, y + (k % 2) * 5 * s, 17 * s, 8 * s, WH)
        for k in range(3):
            line(c, [(x - 40 * s + k * 10, y + 11 * s + k * 3), (x + 36 * s - k * 8, y + 11 * s + k * 3)], K, .8)
    for (x, y, s) in ((250, 80, 1.0), (275, 68, .8), (410, 96, .7)):       # swallows
        line(c, bez((x - 9 * s, y - 2 * s), (x - 5 * s, y - 7 * s), (x - 2 * s, y - 4 * s), (x, y)), K, 1.3)
        line(c, bez((x, y), (x + 2 * s, y - 5 * s), (x + 6 * s, y - 7 * s), (x + 10 * s, y - 1 * s)), K, 1.3)

    # ---- far: sea, headland, the lighthouse
    rect(c, 0, 150, W, 186, mix(B, WH, .35), None)
    for y in range(154, 186, 5):
        for x in range(int(rng.integers(0, 20)), W, 34):
            line(c, [(x, y), (x + 14, y)], WH, .8)
    hl = [(250, 186), (290, 166), (340, 156), (400, 152), (450, 160), (500, 186)]
    poly(c, hl, mix(G, WH, .45), K, 1.0)
    poly(c, [(374, 154), (377, 118), (387, 118), (390, 154)], WH, K, 1.0)
    rect(c, 376, 128, 388, 136, R, K, .7)
    rect(c, 377, 110, 387, 118, Y, K, .8)
    poly(c, [(375, 110), (382, 102), (389, 110)], K)
    line(c, [(0, 150), (W, 150)], K, .8)

    # ---- garden wall
    rect(c, 0, 182, W, 238, STONE, K, 1.3)
    rect(c, 0, 176, W, 184, mix(WH, K, .4), K, 1.1)
    for r_ in range(5):
        y = 184 + r_ * 11
        line(c, [(0, y), (W, y)], K, .7)
        for x in range(int((r_ % 2) * 14), W, 28):
            line(c, [(x, y), (x, y + 11)], K, .7)
    for i in range(60):                                         # moss and ivy on the wall
        x, y = rng.uniform(0, W), rng.uniform(186, 236)
        disc(c, x, y, rng.uniform(1.5, 3.5), G if i % 3 else FOREST)

    # ---- lawn
    n = fbm(5, 60, 3)
    rect(c, 0, 238, W, H, mix(G, Y, .3), None)
    yy, xx = np.mgrid[0:H * S, 0:W * S]
    img = np.asarray(a.col).copy()
    nb = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W * S, H * S), Image.BICUBIC), np.float32) / 255
    lawn = yy > 238 * S
    for thr, col in ((.42, mix(G, WH, .25)), (.55, mix(G, Y, .12)), (.66, mix(G, K, .12))):
        m = lawn & (nb > thr)
        img[m] = col
    a.col = Image.fromarray(img); c = a.c = ImageDraw.Draw(a.col)
    line(c, [(0, 238), (W, 238)], K, 1.2)
    for i in range(900):
        x = rng.uniform(0, W); y = rng.uniform(244, H); L = 3 + (y - 238) / 60
        line(c, [(x, y), (x + rng.uniform(-1.5, 1.5), y - L)], K if i % 3 == 0 else FOREST, .7)

    # ---- gravel paths: one up the middle, a ring round the sundial
    PATH = mix(WH, Y, .22)
    poly(c, [(378, 238), (422, 238), (500, H), (300, H)], PATH, K, 1.1)
    ell(c, 400, 392, 150, 52, PATH, K, 1.1)
    poly(c, [(382, 250), (418, 250), (492, 590), (308, 590)], PATH)          # hide ring line across the path
    ell(c, 400, 392, 148.5, 50.5, PATH)
    poly(c, [(382, 250), (418, 250), (492, 590), (308, 590)], PATH)
    ell(c, 400, 392, 62, 21, mix(G, Y, .3), K, 1.0)                           # grass island
    for i in range(520):
        t = rng.uniform(0, 1); y = 240 + t * 360
        x = 400 + rng.uniform(-1, 1) * (20 + t * 78)
        if rng.random() < .35:
            th = rng.uniform(0, 2 * math.pi); rr = rng.uniform(.5, 1)
            x, y = 400 + 148 * rr ** .3 * math.cos(th), 392 + 50 * rr ** .3 * math.sin(th)
            if math.hypot((x - 400) / 64, (y - 392) / 23) < 1: continue
        disc(c, x, y, rng.uniform(.6, 1.3), K if i % 2 else mix(WH, K, .45))

    # ---- greenhouse, back left
    gx0, gx1, gb, ge, gp = 46, 276, 268, 158, 92
    gm = (gx0 + gx1) / 2
    GL = mix(WH, B, .2)
    poly(c, [(gx0, gb), (gx0, ge), (gm, gp), (gx1, ge), (gx1, gb)], GL, None)
    for i in range(9):                                                        # plants inside, dim
        x = gx0 + 14 + i * 26
        if 140 < x < 186: continue
        hgt = rng.uniform(34, 70)
        for k in range(5):
            poly(c, leaf(x, gb - 18, -math.pi / 2 + (k - 2) * .35, hgt * (1 - abs(k - 2) * .15), 5, 6), mix(G, WH, .35))
    for i in range(6):                                                        # reflections
        x = gx0 + 10 + i * 40
        line(c, [(x, ge + 60), (x + 26, ge + 8)], WH, 1.6)
    rect(c, gx0, gb - 18, gx1, gb, mix(R, WH, .15), K, 1.1)                   # brick plinth
    for x in range(gx0, gx1, 12):
        line(c, [(x, gb - 18), (x, gb - 9)], K, .7); line(c, [(x + 6, gb - 9), (x + 6, gb)], K, .7)
    line(c, [(gx0, gb - 9), (gx1, gb - 9)], K, .7)
    for x in np.linspace(gx0, gx1, 10):                                       # glazing bars
        yt = ge - (ge - gp) * (1 - abs(x - gm) / (gm - gx0))
        line(c, [(x, gb - 18), (x, yt)], K, 1.0)
    line(c, [(gx0, ge), (gx1, ge)], K, 1.6); line(c, [(gx0, ge + 50), (gx1, ge + 50)], K, .8)
    poly(c, [(gx0, gb), (gx0, ge), (gm, gp), (gx1, ge), (gx1, gb)], None, K, 1.8)
    poly(c, [(gm - 6, gp - 3), (gm, gp - 16), (gm + 6, gp - 3)], K)           # finial
    rect(c, gm - 22, ge + 14, gm + 22, gb, mix(WH, B, .32), K, 1.8)           # door
    line(c, [(gm - 22, ge + 60), (gm + 22, ge + 60)], K, 1.0); line(c, [(gm, ge + 14), (gm, ge + 60)], K, 1.0)
    rect(c, gm - 22, ge + 60, gm + 22, gb, G, K, 1.4)
    rect(c, gm - 16, ge + 66, gm + 16, gb - 6, G, K, .8)
    disc(c, gm + 15, ge + 56, 2.6, Y, K, .8)
    rect(c, gm - 28, gb, gm + 28, gb + 6, STONE, K, 1.0)                      # step
    a.hot("greenhouse", gx0, gp - 16, gx1, gb + 8)

    # ---- apple tree
    tx, tb = 628, 300
    trunk = [(tx - 13, tb), (tx - 8, 250), (tx - 16, 205), (tx - 4, 200), (tx, 228), (tx + 8, 196), (tx + 18, 202), (tx + 9, 250), (tx + 14, tb)]
    poly(c, trunk, mix(R, K, .55), K, 1.4)
    for k in range(7):
        line(c, [(tx - 6 + k * 2.4, tb - 4 - (k % 3) * 9), (tx - 5 + k * 2.4, tb - 34 - (k % 3) * 9)], K, .7)
    blobs = [(tx + rng.uniform(-82, 82), 150 + rng.uniform(-52, 44), rng.uniform(22, 36)) for _ in range(26)]
    blobs = [(x, y, r) for x, y, r in blobs if math.hypot((x - tx) / 92, (y - 150) / 62) < 1.05]
    for x, y, r in blobs:
        disc(c, x, y, r + 1.3, K)
    for i, (x, y, r) in enumerate(blobs):
        disc(c, x, y, r, (G, mix(G, K, .25), mix(G, Y, .3), G)[i % 4])
    for x, y, r in blobs:
        for k in range(4):
            th = rng.uniform(.2, 2.9)
            c.arc([(x - r * .6) * S, (y - r * .6) * S, (x + r * .6) * S, (y + r * .6) * S], math.degrees(th) + 180, math.degrees(th) + 250, fill=K, width=2)
        for k in range(5):
            lx, ly = x + rng.uniform(-r, r) * .7, y + rng.uniform(-r, r) * .7
            poly(c, leaf(lx, ly, rng.uniform(0, 6.3), 9, 3, 5), mix(G, Y, .45), K, .6)
    for i in range(22):                                                       # apples
        x, y = tx + rng.uniform(-78, 78), 150 + rng.uniform(-46, 46)
        if math.hypot((x - tx) / 88, (y - 150) / 56) < 1:
            disc(c, x, y, 5, R, K, .9); line(c, [(x, y - 5), (x + 1.5, y - 8)], K, .8)
            c.rectangle([(x - 2.4) * S, (y - 2.4) * S, (x - 1.2) * S, (y - 1.2) * S], fill=WH)
    for (x, y) in ((596, 304), (652, 310), (668, 300)):                       # windfalls
        disc(c, x, y, 4.5, R, K, .9)
    # basket of apples at the foot
    bx, by = 578, 300
    for k in range(5):
        disc(c, bx - 14 + k * 7, by - 12 - (k % 2) * 3, 4.6, R, K, .8)
    poly(c, [(bx - 20, by - 10), (bx + 20, by - 10), (bx + 15, by + 8), (bx - 15, by + 8)], mix(Y, K, .25), K, 1.1)
    for k in range(4):
        line(c, [(bx - 19 + k * .8, by - 6 + k * 4), (bx + 19 - k * .8, by - 6 + k * 4)], K, .7)
    for k in range(7):
        line(c, [(bx - 15 + k * 5, by - 10), (bx - 12 + k * 4, by + 8)], K, .7)
    a.hot("apple_tree", tx - 96, 86, tx + 70, 318)

    # ---- beehives on a bench
    rect(c, 404, 262, 566, 269, mix(Y, K, .35), K, 1.1)
    for x in (414, 552):
        rect(c, x, 269, x + 7, 292, mix(Y, K, .35), K, 1.0)
    for hx in (436, 486, 536):
        coils = 8
        for k in range(coils):
            t = k / (coils - 1)
            wv = 22 * math.sqrt(1 - (1 - t) ** 2 * .92)
            y = 213 + t * 44
            ell(c, hx, y, wv, 5.4, Y, K, 1.0)
        for k in range(coils):
            t = k / (coils - 1); wv = 22 * math.sqrt(1 - (1 - t) ** 2 * .92); y = 213 + t * 44
            for j in range(int(wv / 3)):
                x = hx - wv + 4 + j * 6.2 + (k % 2) * 3
                if x < hx + wv - 3:
                    line(c, [(x, y - 2.5), (x + 2, y + 2.5)], K, .7)
        disc(c, hx, 208, 3, Y, K, .9)
        c.pieslice([(hx - 6) * S, (251) * S, (hx + 6) * S, (267) * S], 180, 360, fill=K)
    brng = np.random.default_rng(3)
    for i in range(11):                                                       # bees, with dotted trails
        x, y = brng.uniform(410, 590), brng.uniform(190, 262)
        for k in range(1, 5):
            disc(c, x - k * 5, y + math.sin(k + i) * 3 + k * .8, .7, K)
        ell(c, x - 2.6, y - 3, 2.8, 1.8, WH, K, .6); ell(c, x + 1, y - 3.2, 2.8, 1.8, WH, K, .6)
        ell(c, x, y, 4.2, 2.8, Y, K, .8)
        line(c, [(x - 1, y - 2.6), (x - 1, y + 2.6)], K, 1.0); line(c, [(x + 1.6, y - 2.2), (x + 1.6, y + 2.2)], K, 1.0)
    a.hot("hives", 402, 196, 570, 294)

    # ---- vegetable beds (perspective toward the middle of the wall)
    def bed(q, kind):
        poly(c, q, SOIL, None)
        (xa, ya), (xb, yb), (xc, yc), (xd, yd) = q                             # tl, tr, br, bl
        for k in range(26):
            t = rng.uniform(0, 1); s_ = rng.uniform(0, 1)
            x = (xa + (xb - xa) * s_) * (1 - t) + (xd + (xc - xd) * s_) * t; y = ya + (yd - ya) * t
            disc(c, x, y, .9, K)
        rows = 4
        for r_ in range(rows):
            s_ = (r_ + .5) / rows
            top = (xa + (xb - xa) * s_, ya); bot = (xd + (xc - xd) * s_, yd)
            line(c, [top, bot], K, .7)
            npl = max(3, int((yd - ya) / 17))
            for k in range(npl):
                t = (k + .5) / npl
                x, y = top[0] + (bot[0] - top[0]) * t, top[1] + (bot[1] - top[1]) * t
                sc = .55 + (y - 280) / 330
                kd = kind[r_ % len(kind)]
                if kd == "cab":
                    disc(c, x, y - 3 * sc, 9 * sc, G, K, 1.0)
                    for j in range(5):
                        th = j * 1.26 + k
                        c.arc([(x - 6 * sc) * S, (y - 9 * sc) * S, (x + 6 * sc) * S, (y + 3 * sc) * S], math.degrees(th), math.degrees(th) + 100, fill=K, width=2)
                    disc(c, x, y - 3 * sc, 3 * sc, mix(G, Y, .5), K, .7)
                elif kd == "let":
                    for j in range(6):
                        th = j * 1.05
                        disc(c, x + 5 * sc * math.cos(th), y - 3 * sc + 3 * sc * math.sin(th), 4.6 * sc, mix(G, Y, .55), K, .7)
                    disc(c, x, y - 3 * sc, 3.4 * sc, Y, K, .7)
                elif kd == "car":
                    for j in range(5):
                        th = -math.pi / 2 + (j - 2) * .36
                        fr = leaf(x, y, th, 17 * sc, 2.6 * sc, 5)
                        poly(c, fr, G, K, .6)
                    poly(c, [(x - 3 * sc, y), (x + 3 * sc, y), (x, y + 4 * sc)], mix(R, Y, .45), K, .7)
                elif kd == "pum":
                    if k % 2 == 0:
                        ell(c, x, y - 5 * sc, 12 * sc, 9 * sc, mix(R, Y, .5), K, 1.1)
                        for j in (-1, 0, 1):
                            c.arc([(x - 5 * sc + j * 4 * sc) * S, (y - 14 * sc) * S, (x + 5 * sc + j * 4 * sc) * S, (y + 4 * sc) * S], 90 if j < 0 else 270, 270 if j < 0 else 90, fill=K, width=2)
                        line(c, [(x, y - 14 * sc), (x + 2, y - 18 * sc)], K, 1.4)
                    else:
                        poly(c, leaf(x - 8 * sc, y, -.5, 16 * sc, 6 * sc, 7), G, K, .8)
                        line(c, bez((x - 8 * sc, y), (x, y - 8 * sc), (x + 6 * sc, y + 3 * sc), (x + 12 * sc, y - 4 * sc), 8), K, .9)
                elif kd == "bean":
                    if k % 2 == 0:
                        hh = 52 * sc
                        for dx in (-9, 0, 9):
                            line(c, [(x + dx * sc, y), (x, y - hh)], mix(Y, K, .3), 1.3)
                            line(c, [(x + dx * sc, y), (x, y - hh)], K, .5)
                        for j in range(9):
                            tt = (j + 1) / 10
                            lx = x + math.sin(j * 2.2) * 8 * sc * (1 - tt); ly = y - hh * tt
                            poly(c, leaf(lx, ly, j * 1.9, 8 * sc, 3.6 * sc, 5), G, K, .6)
                        disc(c, x + 3 * sc, y - hh * .55, 1.8 * sc, R)
                elif kd == "leek":
                    for j in (-1, 0, 1):
                        line(c, bez((x, y), (x + j * 2 * sc, y - 9 * sc), (x + j * 6 * sc, y - 15 * sc), (x + j * 10 * sc, y - 17 * sc), 6), mix(G, B, .25), 2.0 * sc)
                    line(c, [(x, y), (x, y - 6 * sc)], WH, 2.2 * sc)
        poly(c, q, None, K, 1.6)
        d_ = 6 * (.6 + (yd - 280) / 330)                                       # plank front
        poly(c, [(xd, yd), (xc, yd), (xc, yd + d_), (xd, yd + d_)], mix(Y, K, .35), K, 1.1)

    vp = (400, 150)
    def px(x_at_bottom, y):                                                   # x on a line toward the vanishing point
        t = (y - vp[1]) / (600 - vp[1]); return vp[0] + (x_at_bottom - vp[0]) * t
    bed([(px(40, 290), 290), (px(250, 290), 290), (px(250, 345), 345), (px(40, 345), 345)], ["car", "let"])
    bed([(px(550, 318), 318), (px(730, 318), 318), (px(730, 370), 370), (px(550, 370), 370)], ["leek", "cab"])
    bed([(px(520, 450), 450), (px(700, 450), 450), (px(700, 560), 560), (px(520, 560), 560)], ["cab", "pum", "let", "car"])
    bed([(px(120, 452), 452), (px(280, 452), 452), (px(280, 520), 520), (px(120, 520), 520)], ["bean", "let", "car", "bean"])

    # ---- sundial on its island
    dx, dy = 400, 392
    ell(c, dx, dy + 2, 30, 10, STONE, K, 1.2); ell(c, dx, dy - 3, 24, 8, STONE, K, 1.1)
    poly(c, [(dx - 11, dy - 4), (dx - 8, dy - 58), (dx + 8, dy - 58), (dx + 11, dy - 4)], STONE, K, 1.3)
    for k in range(4):
        line(c, [(dx - 6 + k * 4, dy - 54), (dx - 7 + k * 4.6, dy - 8)], K, .6)
    ell(c, dx, dy - 60, 27, 9, WH, K, 1.4); ell(c, dx, dy - 61, 21, 6.5, Y, K, .8)
    for k in range(12):
        th = k * math.pi / 6
        line(c, [(dx + 16 * math.cos(th), dy - 61 + 5 * math.sin(th)), (dx + 20 * math.cos(th), dy - 61 + 6.2 * math.sin(th))], K, .7)
    poly(c, [(dx - 2, dy - 61), (dx + 14, dy - 61), (dx - 2, dy - 84)], mix(B, WH, .2), K, 1.1)   # gnomon
    poly(c, [(dx - 2, dy - 61), (dx - 22, dy - 57), (dx - 12, dy - 60)], K)                         # its shadow
    for k in range(9):                                                        # daisies round the foot
        th = k * .7
        x, y = dx + 44 * math.cos(th), dy + 2 + 14 * math.sin(th)
        for j in range(6):
            disc(c, x + 2.6 * math.cos(j * 1.05), y + 2.6 * math.sin(j * 1.05), 1.6, WH)
        disc(c, x, y, 1.5, Y, K, .5)
    a.hot("sundial", dx - 34, dy - 90, dx + 34, dy + 14)

    # ---- rose hedge down the right side, heavy with hips
    hrng = np.random.default_rng(11)
    edge = [(720 + 16 * math.sin(y / 23) + 8 * math.sin(y / 9), y) for y in range(196, 604, 4)]
    poly(c, [(W, 190)] + edge + [(W, H)], mix(G, K, .45), None)
    line(c, edge, K, 1.8)
    for i in range(210):
        y = hrng.uniform(200, H); x0 = 720 + 16 * math.sin(y / 23) + 8 * math.sin(y / 9)
        x = hrng.uniform(x0 + 2, W + 6)
        poly(c, leaf(x, y, hrng.uniform(0, 6.3), hrng.uniform(9, 15), hrng.uniform(3.5, 5.5), 6), (G, G, mix(G, Y, .35), mix(G, K, .2))[i % 4], K, .7)
    for i in range(7):                                                        # arching briars
        y = 220 + i * 55
        line(c, bez((W, y), (770, y - 30), (735, y - 12), (712, y + 14), 14), K, 1.3)
    for i in range(64):                                                       # the hips
        y = hrng.uniform(214, H - 8); x0 = 720 + 16 * math.sin(y / 23) + 8 * math.sin(y / 9)
        x = hrng.uniform(x0 - 2, W - 6)
        ell(c, x, y, 4.4, 5.4, R, K, 1.0)
        line(c, [(x - 2, y + 5.4), (x, y + 8), (x + 2, y + 5.4)], K, .9)
        line(c, [(x, y - 5.4), (x + 1.5, y - 10)], K, .8)
        c.rectangle([(x - 2.2) * S, (y - 3) * S, (x - 1) * S, (y - 1.4) * S], fill=WH)
    for i in range(6):                                                        # a few late roses
        y = hrng.uniform(230, H - 30); x = hrng.uniform(738, W - 12)
        for j in range(5):
            disc(c, x + 5 * math.cos(j * 1.26), y + 5 * math.sin(j * 1.26), 4.2, mix(R, WH, .55), K, .7)
        disc(c, x, y, 2.6, Y, K, .6)
    a.hot("hedge", 700, 196, W, H)

    # ---- the gate back to the yard, lower left, in a low wall
    rect(c, 0, 470, 14, 566, STONE, K, 1.3)
    for (x0, x1) in ((6, 30), (128, 152)):
        rect(c, x0, 420, x1, 574, STONE, K, 1.6)
        rect(c, x0 - 3, 412, x1 + 3, 422, mix(WH, K, .4), K, 1.2)
        disc(c, (x0 + x1) / 2, 404, 8, STONE, K, 1.2)
        for k in range(1, 9):
            line(c, [(x0, 420 + k * 17), (x1, 420 + k * 17)], K, .7)
            line(c, [(x0 + 8 + (k % 2) * 8, 420 + k * 17 - 17), (x0 + 8 + (k % 2) * 8, 420 + k * 17)], K, .7)
    WOOD = mix(Y, K, .3)
    for k in range(6):
        x = 34 + k * 15.4
        top = 446 - 10 * math.sin(math.pi * (k + .5) / 6)
        poly(c, [(x, 566), (x, top + 6), (x + 6, top), (x + 12, top + 6), (x + 12, 566)], WOOD, K, 1.1)
        line(c, [(x + 6, top + 12), (x + 6, 560)], K, .5)
    for y in (470, 540):
        rect(c, 30, y, 128, y + 9, WOOD, K, 1.1)
    poly(c, [(32, 540), (40, 540), (126, 479), (118, 479)], WOOD, K, 1.0)
    disc(c, 120, 506, 3.4, K); rect(c, 112, 503, 131, 509, K, None)
    for k in range(14):                                                       # ivy on the right post
        y = 428 + k * 10
        poly(c, leaf(150, y, (k % 2) * 2.4 + .4, 12, 5, 5), G, K, .7)
    a.hot("gate_back", 0, 396, 156, 578)

    # ---- foreground flowers along the bottom edge
    frng = np.random.default_rng(21)
    for i in range(34):
        x = frng.uniform(160, 700); y = frng.uniform(574, 600)
        if 300 < x < 500: continue
        hh = frng.uniform(18, 40)
        line(c, bez((x, 604), (x - 2, y), (x + 3, y - hh * .6), (x + 1, y - hh), 8), FOREST, 1.3)
        poly(c, leaf(x, y, -1.0, 12, 3.5, 5), G, K, .6)
        col = (R, Y, WH, mix(R, WH, .5), mix(B, WH, .3))[i % 5]
        if i % 2:
            poly(c, [(x - 5, y - hh), (x - 5, y - hh - 8), (x - 2, y - hh - 4), (x + 1, y - hh - 9), (x + 4, y - hh - 4), (x + 7, y - hh - 8), (x + 7, y - hh), (x + 1, y - hh + 4)], col, K, .8)
        else:
            for j in range(7):
                disc(c, x + 1 + 4.6 * math.cos(j * .9), y - hh + 4.6 * math.sin(j * .9), 2.6, col, K, .5)
            disc(c, x + 1, y - hh, 2.4, Y if col != Y else R, K, .5)

    # ---- the watering can (drawn last; absent in `nocan`)
    wx, wy = 318, 548
    a.hot("can", wx - 50, wy - 52, wx + 60, wy + 6)
    if variant != "nocan":
        TIN = mix(B, WH, .45)
        ell(c, wx, wy + 2, 30, 6, mix(G, K, .5))                               # shadow
        line(c, [(wx + 20, wy - 14), (wx + 50, wy - 40)], K, 6.4); line(c, [(wx + 20, wy - 14), (wx + 50, wy - 40)], TIN, 4.2)
        poly(c, [(wx + 44, wy - 48), (wx + 58, wy - 36), (wx + 62, wy - 42), (wx + 50, wy - 53)], TIN, K, 1.2)   # rose
        for k in range(3):
            disc(c, wx + 52 + k * 3, wy - 49 + k * 3.4, .8, K)
        c.arc([(wx - 44) * S, (wy - 44) * S, (wx - 8) * S, (wy - 4) * S], 95, 275, fill=K, width=int(3.4 * S))
        c.arc([(wx - 18) * S, (wy - 60) * S, (wx + 22) * S, (wy - 26) * S], 185, 355, fill=K, width=int(2.6 * S))
        poly(c, [(wx - 22, wy), (wx - 24, wy - 40), (wx + 24, wy - 40), (wx + 22, wy)], TIN, K, 1.6)
        ell(c, wx, wy - 40, 24, 5.5, mix(B, K, .3), K, 1.4)
        ell(c, wx, wy, 22, 4.5, TIN, None); c.arc([(wx - 22) * S, (wy - 4.5) * S, (wx + 22) * S, (wy + 4.5) * S], 0, 180, fill=K, width=int(1.6 * S))
        for y in (wy - 28, wy - 12):
            c.arc([(wx - 23.5) * S, (y - 5) * S, (wx + 23.5) * S, (y + 5) * S], 0, 180, fill=K, width=2)
        line(c, [(wx - 15, wy - 34), (wx - 14, wy - 8)], WH, 2.2)
    a.finish("garden", variant)


draw(None)
draw("nocan")

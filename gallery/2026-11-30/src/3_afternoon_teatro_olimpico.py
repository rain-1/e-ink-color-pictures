# Afternoon — "Teatro Olimpico". Yellow in charge; red, white, black, a painted blue sky.
# Palladio's last work (1580): the scaenae frons of the Olympic Theatre in Vicenza, its three
# doorways opening onto Scamozzi's streets of Thebes built in forced perspective, seen over
# the heads of the audience.
import math, random
import numpy as np
from lib import *
random.seed(1580)
c = Canvas()
stucco, ochre, recess = mix(Y, WH, .3), mix(Y, R, .38), mix(R, K, .45)
# ---- painted sky ceiling
c.a[:] = mix(B, WH, ramp(0, 74, .25, .75))
for (cx, cy, r) in [(60, 30, 16), (82, 36, 20), (108, 32, 14), (250, 22, 14), (274, 28, 20), (300, 24, 13), (350, 46, 12), (180, 52, 10), (196, 50, 13)]:
    c.circ(cx, cy, r, WH); c.chord((cx - r, cy - r, cx + r, cy + r), 20, 160, mix(WH, B, .3))
for (x, y) in [(150, 22), (160, 17), (330, 14), (30, 58)]: c.line([(x - 4, y - 2), (x, y), (x + 4, y - 3)], K)
# ---- the wall
c.rect(12, 66, 388, 430, stucco)
def street(x0, x1, ytop, ybase, arch=True, n=7, hs=None):
    """A street in forced perspective seen through an opening x0..x1."""
    cx = (x0 + x1) / 2; hw = (x1 - x0) / 2; vy = ybase - (ybase - ytop) * .30
    m = c.mask(lambda d: (d.rectangle((x0, ytop + (hw if arch else 0), x1, ybase), fill=1), arch and d.ellipse((x0, ytop, x1, ytop + 2 * hw), fill=1)))
    save = c.a.copy()
    c.rect(x0, ytop, x1, ybase, mix(B, WH, ramp(ytop, vy, .35, .95)))                       # open sky
    c.poly([(x0, ybase), (x1, ybase), (cx, vy)], mix(WH, Y, .5))                           # paving
    for k in range(-4, 5): c.line([(cx, vy), (cx + k * hw / 3, ybase)], ochre)
    f = 1.0
    for i in range(n):
        f2 = f * .72
        for s in (-1, 1):
            Hh = (hs or [1.5, 1.15, 1.7, 1.0, 1.35, .9, 1.2])[(i + (s > 0) * 2) % 7] * (vy - ytop) * 1.05
            xa, xb = cx + s * hw * f, cx + s * hw * f2
            ta, tb, ba, bb = vy - Hh * f, vy - Hh * f2, vy + (ybase - vy) * f, vy + (ybase - vy) * f2
            face = [WH, mix(WH, Y, .5), mix(Y, R, .25), mix(WH, R, .25)][(i * 2 + (s > 0)) % 4]
            if s < 0: face = mix(face, B, .22)                                             # shaded side of the street
            c.poly([(xa, ta), (xb, tb), (xb, bb), (xa, ba)], face, outline=K)
            c.poly([(xa, ta), (xb, tb), (xb, tb + 3 * f), (xa, ta + 4 * f)], R if i % 2 else WH, outline=K)   # cornice
            for row in (.25, .55):                                                         # windows, door
                for col in (.3, .7):
                    wx = xa + (xb - xa) * col; wt = (ta + (tb - ta) * col); wb = (ba + (bb - ba) * col)
                    y0 = wt + (wb - wt) * row; hgt = (wb - wt) * .14; ww = abs(xb - xa) * .13
                    if ww >= 1: c.poly([(wx - ww, y0), (wx + ww, y0 + (tb - ta) / abs(xb - xa) * 0), (wx + ww, y0 + hgt), (wx - ww, y0 + hgt)], K)
            wx = xa + (xb - xa) * .5; wb = ba + (bb - ba) * .5; wt = ta + (tb - ta) * .5
            dw = abs(xb - xa) * .16
            if dw >= 1.5:
                c.rect(wx - dw, wb - (wb - wt) * .2, wx + dw, wb, recess); c.chord((wx - dw, wb - (wb - wt) * .27, wx + dw, wb - (wb - wt) * .13), 180, 360, recess)
        f = f2
    c.rect(cx - hw * f, vy - 14 * f * 6, cx + hw * f, vy + 2, WH, outline=K)                # the far gate
    c.poly([(cx - hw * f - 1, vy - 14 * f * 6), (cx, vy - 14 * f * 6 - 4), (cx + hw * f + 1, vy - 14 * f * 6)], R, outline=K)
    c.rect(cx - 1, vy - 4, cx + 1, vy + 2, K)
    c.a[~m] = save[~m]
    return m
def statue(x, y, h, arm=0, p=WH):
    c.circ(x, y - h + h * .12, h * .11, p, outline=K)
    c.poly([(x - h * .16, y - h * .76), (x + h * .16, y - h * .76), (x + h * .2, y), (x - h * .2, y)], p, outline=K)
    c.line([(x, y - h * .7), (x - h * .08, y - 1)], K); c.line([(x + h * .08, y - h * .5), (x + h * .12, y - 1)], ochre)
    if arm: c.line([(x + arm * h * .12, y - h * .7), (x + arm * h * .36, y - h * .92)], K, 2); c.line([(x + arm * h * .12, y - h * .7), (x + arm * h * .36, y - h * .92)], p)
def column(x, y0, y1, w, ped=0):
    """Corinthian column: shaft y0..y1 (y0 top), optional pedestal below."""
    c.rect(x - w / 2, y0 + 8, x + w / 2, y1, WH, outline=K)
    c.rect(x + w / 2 - 2, y0 + 9, x + w / 2 - 1, y1 - 1, ochre); c.line([(x - 1, y0 + 12), (x - 1, y1 - 3)], mix(WH, Y, .6))
    c.poly([(x - w / 2 - 3, y0), (x + w / 2 + 3, y0), (x + w / 2, y0 + 8), (x - w / 2, y0 + 8)], Y, outline=K)   # capital
    c.line([(x - w / 2 - 1, y0 + 4), (x + w / 2 + 1, y0 + 4)], K); c.line([(x, y0 + 1), (x, y0 + 7)], K)
    c.rect(x - w / 2 - 2, y1 - 3, x + w / 2 + 2, y1, WH, outline=K)
    if ped:
        c.rect(x - w / 2 - 3, y1, x + w / 2 + 3, y1 + ped, WH, outline=K)
        c.rect(x - w / 2 - 1, y1 + 4, x + w / 2 + 1, y1 + ped - 4, None, outline=ochre)
        c.rect(x - w / 2 - 5, y1 + ped - 3, x + w / 2 + 5, y1 + ped, WH, outline=K)
def entab(y0, y1, frieze=True):
    c.rect(10, y0, 390, y1, WH, outline=K)
    c.line([(10, y0 + 3), (390, y0 + 3)], K); c.line([(10, y1 - 4), (390, y1 - 4)], K)
    for x in range(13, 388, 4): c.a[int(y0 + 5), x] = K; c.a[int(y0 + 6), x] = K            # dentils
    if frieze:
        for x in range(18, 384, 14):                                                       # festoons
            c.arc((x, y0 + 4, x + 12, y1 - 2), 0, 180, R)
            c.a[int(y0 + 8), x] = K
COLS = [16, 52, 104, 150, 250, 296, 348, 384]
BAYS = [(16, 52), (52, 104), (104, 150), (150, 250), (250, 296), (296, 348), (348, 384)]
# ---- attic: reliefs of the labours of Hercules between standing statues
c.rect(12, 78, 388, 150, mix(Y, WH, .15))
for (a, b) in BAYS:
    if b - a < 60:
        c.rect(a + 9, 92, b - 9, 142, mix(R, Y, .3), outline=K); c.rect(a + 11, 94, b - 11, 140, None, outline=WH)
        m = (a + b) / 2
        figure(c, m - 5, 138, 26, WH, arm=1); figure(c, m + 8, 138, 18, WH, arm=-1); c.line([(m - 12, 138), (m + 14, 138)], K)
        c.line([(m - 1, 121), (m + 8, 112)], WH, 2)
c.rect(159, 88, 241, 144, mix(R, Y, .3), outline=K); c.rect(161, 90, 239, 142, None, outline=WH)
c.ell(172, 98, 228, 136, WH, outline=K); c.ell(177, 102, 223, 132, mix(R, Y, .3), outline=K)   # the Academy's stadium emblem
for i in range(5): figure(c, 184 + i * 8, 124 + (i % 2) * 3, 9, WH, arm=1)
c.line([(180, 127), (220, 127)], K)
c.rect(10, 66, 390, 80, WH, outline=K); c.line([(10, 70), (390, 70)], K)
for x in range(13, 388, 5): c.rect(x, 73, x + 2, 76, K)
for x in COLS: statue(x, 150, 44, arm=random.choice([-1, 1]))
# ---- second order
c.rect(12, 162, 388, 270, stucco)
for (a, b) in BAYS:
    m = (a + b) / 2
    if b - a > 90:                                             # dedication tablet over the great arch
        c.rect(m - 40, 180, m + 40, 232, WH, outline=K); c.rect(m - 37, 183, m + 37, 229, None, outline=R)
        for i, t in enumerate(["VIRTVTI AC", "GENIO", "OLYMPICOR", "MDLXXX"]):
            c.text((m, 190 + i * 10.5), t, K if i < 3 else R, font("serif-b", 9), "mm", spacing=1)
        c.poly([(m - 44, 180), (m, 168), (m + 44, 180)], WH, outline=K)
        for s in (-1, 1): statue(m + s * 28, 258, 22, arm=s)
        c.rect(m - 40, 240, m + 40, 258, None, outline=ochre)
    else:                                                      # aedicule with niche and statue
        w = min(15, (b - a) / 2 - 7)
        c.rect(m - w - 3, 188, m + w + 3, 256, WH, outline=K)
        c.poly([(m - w - 6, 188), (m, 176), (m + w + 6, 188)] if (a // 50) % 2 == 0 else [(m - w - 6, 188), (m - w - 6, 184), (m + w + 6, 184), (m + w + 6, 188)], WH, outline=K)
        c.rect(m - w, 202, m + w, 254, recess); c.chord((m - w, 192, m + w, 212), 180, 360, recess)
        c.arc((m - w, 192, m + w, 212), 180, 360, K); c.line([(m - w, 202), (m - w, 254)], K); c.line([(m + w, 202), (m + w, 254)], K)
        statue(m, 254, 42, arm=1 if m < 200 else -1)
        c.rect(m - w - 5, 256, m + w + 5, 260, WH, outline=K)
for x in COLS: column(x, 162, 262, 7, ped=8)
entab(150, 163)
# ---- first order
c.rect(12, 290, 388, 430, stucco)
for (a, b) in BAYS:
    m = (a + b) / 2
    if b - a > 90:                                             # porta regia
        c.rect(m - 46, 338, m + 46, 430, WH); c.chord((m - 46, 292, m + 46, 384), 180, 360, WH)
        street(m - 40, m + 40, 298, 430)
        c.arc((m - 40, 298, m + 40, 378), 180, 360, K); c.arc((m - 46, 292, m + 46, 384), 180, 360, K)
        for k in range(1, 12):                                # voussoirs
            ang = math.pi + k * math.pi / 12
            c.line([(m + 40 * math.cos(ang), 338 + 40 * math.sin(ang)), (m + 46 * math.cos(ang), 338 + 46 * math.sin(ang))], K)
        c.poly([(m - 4, 290), (m + 4, 290), (m + 3, 300), (m - 3, 300)], Y, outline=K)   # keystone
        for s in (-1, 1):
            c.line([(m + s * 46, 338), (m + s * 46, 430)], K); c.line([(m + s * 40, 338), (m + s * 40, 430)], K)
            c.rect(m + s * 43 - 4, 334, m + s * 43 + 4, 339, WH, outline=K)
            # winged victories in the spandrels
            x = m + s * 36
            c.poly([(x, 298), (x + s * 9, 304), (x + s * 3, 316), (x - s * 4, 308)], WH, outline=K); c.circ(x - s * 3, 297, 2, WH, outline=K)
            c.line([(x - s * 6, 300), (x - s * 14, 294)], K); c.circ(x - s * 15, 293, 2, Y, outline=K)
    elif b - a > 50:                                           # side doors with their own streets
        c.rect(m - 20, 338, m + 20, 430, WH, outline=K)
        street(m - 16, m + 16, 342, 430, arch=False, n=6, hs=[1.25, 1.0, 1.3, .9, 1.1, .8, 1.0])
        c.rect(m - 16, 342, m + 16, 430, None, outline=K)
        c.rect(m - 23, 333, m + 23, 338, WH, outline=K)
        c.rect(m - 18, 298, m + 18, 328, mix(R, Y, .3), outline=K); c.rect(m - 16, 300, m + 16, 326, None, outline=WH)   # relief over the door
        figure(c, m - 7, 325, 20, WH, arm=1); figure(c, m + 6, 325, 16, WH, arm=-1)
    else:                                                      # niche bays
        w = min(13, (b - a) / 2 - 7)
        c.rect(m - w - 3, 316, m + w + 3, 404, WH, outline=K)
        c.poly([(m - w - 6, 316), (m, 304), (m + w + 6, 316)], WH, outline=K)
        c.rect(m - w, 332, m + w, 400, recess); c.chord((m - w, 320, m + w, 344), 180, 360, recess)
        c.arc((m - w, 320, m + w, 344), 180, 360, K); c.line([(m - w, 332), (m - w, 400)], K); c.line([(m + w, 332), (m + w, 400)], K)
        for k in range(-2, 3): c.line([(m, 332), (m + k * w / 2.2, 322 + abs(k) * 3)], Y)   # shell
        statue(m, 400, 52, arm=-1 if m < 200 else 1)
        c.rect(m - w - 5, 404, m + w + 5, 409, WH, outline=K)
        c.rect(m - w, 413, m + w, 427, None, outline=ochre)
for x in COLS: column(x, 290, 402, 9, ped=28)
entab(268, 291)
c.line([(12, 66), (12, 430)], K); c.line([(388, 66), (388, 430)], K)
# ---- stage floor in perspective, proscenium front
floor = mix(Y, R, ramp(430, 500, .5, .3))
c.rect(0, 430, W, 500, floor)
for k in range(-16, 17): c.line([(200 + k * 14, 430), (200 + k * 40, 500)], mix(R, K, .4))
for y in (438, 449, 464, 484): c.line([(0, y), (W, y)], mix(R, K, .4))
c.line([(0, 430), (W, 430)], K)
# long afternoon light through the west door, and three players
c.poly([(60, 432), (96, 432), (250, 500), (150, 500)], mix(Y, WH, .55))
for (x, y, h, col, arm) in [(176, 470, 40, R, 1), (226, 478, 44, WH, -1), (120, 462, 34, B, 1)]:
    c.poly([(x, y), (x + h * 1.1, y + h * .22), (x + h * 1.1, y + h * .3), (x, y + 3)], mix(floor, K, .5))
    c.circ(x, y - h + 5, 5, mix(WH, Y, .4), outline=K)
    c.poly([(x - 6, y - h + 10), (x + 6, y - h + 10), (x + 10, y), (x - 10, y)], col, outline=K)
    c.line([(x + arm * 5, y - h + 14), (x + arm * 16, y - h + 4)], K, 3); c.line([(x + arm * 5, y - h + 14), (x + arm * 15, y - h + 5)], col)
    c.line([(x - 3, y - h + 16), (x - 5, y - 1)], K)
c.rect(0, 500, W, 518, WH, outline=K); c.line([(0, 504), (W, 504)], K); c.line([(0, 514), (W, 514)], K)
for x in range(4, W, 8): c.rect(x, 505, x + 3, 513, ochre, outline=K)
# ---- cavea: the backs of the audience
c.rect(0, 519, W, H, mix(K, R, .3))
for row, (yb, r, n) in enumerate([(538, 7, 17), (560, 9, 13), (587, 12, 10)]):
    for i in range(n):
        x = (i + .5 + (row % 2) * .5) * W / n + random.uniform(-4, 4) - (row % 2) * 14
        y = yb + 10 * ((x - 200) / 200) ** 2 * -1 + random.uniform(-2, 2)
        hat = random.random()
        c.ell(x - r * 1.9, y + r * .6, x + r * 1.9, y + r * 5, K)                 # shoulders
        c.circ(x, y, r, K)
        c.arc((x - r, y - r, x + r, y + r), 200, 340, Y)                          # rim light from the stage
        c.arc((x - r * 1.9, y + r * .6, x + r * 1.9, y + r * 5), 215, 325, mix(K, Y, .6))
        if hat < .22: c.ell(x - r * 1.5, y - r * .9, x + r * 1.5, y - r * .2, R); c.chord((x - r, y - r * 1.5, x + r, y + r * .3), 180, 360, R)
        elif hat < .36: c.chord((x - r, y - r * 1.1, x + r, y + r), 180, 360, WH); c.line([(x - r, y), (x + r, y)], K)
c.save()

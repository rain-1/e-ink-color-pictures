"""Midday: the hand-cranked cinematograph opened like a clock — camera, printer and projector in one walnut box."""
import math, random
from common import *
random.seed(28)
BRASS = mix(Y, R, 0.16); DBR = mix(BRASS, K, 0.45); STEEL = mix(B, WH, 0.5); DST = mix(B, K, 0.4)
WOOD = mix(mix(Y, R, 0.6), K, 0.38); DWOOD = mix(WOOD, K, 0.5); BUFF = WH; FILM = mix(R, K, 0.15)
c = C(WH)
c.rect(5, 5, 395, 595, None, K, 1.2); c.rect(8.5, 8.5, 391.5, 591.5, None, K, 0.5)

def wood(x0, y0, x1, y1, vert=False):
    c.rect(x0, y0, x1, y1, WOOD, K, 0.7)
    n = int(((y1 - y0) if not vert else (x1 - x0)) / 2.2)
    for i in range(1, n):
        o = i * 2.2
        if vert: pts = [(x0 + o + 0.7 * math.sin(t * .13 + i), y0 + t) for t in range(0, int(y1 - y0) + 1, 4)]
        else: pts = [(x0 + t, y0 + o + 0.7 * math.sin(t * .11 + i)) for t in range(0, int(x1 - x0) + 1, 4)]
        c.line(pts, DWOOD, 0.4)

def gear(x, y, r, n, rot=0.0, spokes=5, col=BRASS, bg=BUFF):
    th = min(3.6, r * 0.2); pts = []
    for i in range(n):
        a0 = rot + 2 * math.pi * i / n; da = 2 * math.pi / n
        for f, rr in ((0.02, r - th), (0.18, r), (0.42, r), (0.58, r - th)):
            pts.append((x + rr * math.cos(a0 + f * da), y + rr * math.sin(a0 + f * da)))
    c.poly(pts, col, K, 0.55)
    ri = r - th - max(2.5, r * 0.13)
    if r > 12:
        c.circ(x, y, ri, bg, K, 0.5)
        for i in range(spokes):
            a = rot + 2 * math.pi * i / spokes; w = 0.16 if r > 30 else 0.26
            c.poly([(x + ri * 1.02 * math.cos(a - w * .6), y + ri * 1.02 * math.sin(a - w * .6)), (x + ri * 1.02 * math.cos(a + w * .6), y + ri * 1.02 * math.sin(a + w * .6)),
                    (x + r * .2 * math.cos(a + w * 2.2), y + r * .2 * math.sin(a + w * 2.2)), (x + r * .2 * math.cos(a - w * 2.2), y + r * .2 * math.sin(a - w * 2.2))], col, K, 0.45)
        for k in range(24):                                              # shading hatch on the rim, lower right
            a = 0.2 + k * 0.06
            c.line([(x + (ri + 0.6) * math.cos(a), y + (ri + 0.6) * math.sin(a)), (x + (r - th - .4) * math.cos(a), y + (r - th - .4) * math.sin(a))], DBR, 0.4)
    c.circ(x, y, max(2.6, r * .22), col, K, 0.55); c.circ(x, y, max(1.1, r * .08), DST, K, 0.4)

def label(ch, x, y, tx, ty):
    c.line([(x, y), (tx, ty)], K, 0.45); c.circ(tx, ty, 1.1, K)
    c.circ(x, y, 6.2, WH, K, 0.6); c.text(x, y + 0.3, ch, 9, K, "DejaVuSerif-Bold.ttf")

# light coming in, drawn first
for dy in (-34, -17, 0, 17, 34):
    for k in range(0, 16):
        a, b = (12 + k * 2.6, 270 + dy), (12 + k * 2.6 + 1.5, 270 + dy)
        c.line([a, b], mix(Y, R, .25), 0.8)
    c.line([(52, 270 + dy * .62), (92, 270 - dy * .33)], mix(Y, R, .25), 0.6)
# tripod, far to near
def leg(x0, x1, w):
    c.poly([(x0 - w, 402), (x0 + w, 402), (x1 + w * .7, 600), (x1 - w * .7, 600)], WOOD, K, 0.7)
    for k in range(1, 4): c.line([(x0 - w + k * w / 2, 404), (x1 - w * .7 + k * w * .35, 600)], DWOOD, 0.4)
    for f in (0.45,):
        mx, my = x0 + (x1 - x0) * f, 402 + 198 * f
        c.rect(mx - w - 1.5, my - 5, mx + w + 1.5, my + 5, BRASS, K, 0.5); c.circ(mx, my, 2, DST, K, 0.4)
        c.poly([(mx + w + 1.5, my - 2), (mx + w + 9, my - 5), (mx + w + 9, my + 5), (mx + w + 1.5, my + 2)], BRASS, K, 0.4)
leg(232, 244, 7); leg(205, 148, 6); leg(262, 345, 6)
c.rect(178, 392, 288, 404, BRASS, K, 0.7)
for x in range(184, 288, 9): c.circ(x, 398, 1.2, DST)
# the box: walnut walls with finger joints, buff interior
wood(62, 150, 298, 160); wood(62, 390, 298, 400); wood(62, 160, 72, 390, True); wood(288, 160, 298, 390, True)
c.rect(72, 160, 288, 390, BUFF, K, 0.6)
for (x, y) in ((62, 150), (288, 150), (62, 390), (288, 390)):
    for k in range(0, 10, 4): c.rect(x + k, y, x + k + 2, y + 10, DWOOD)
c.rect(72, 255, 80, 285, BUFF); c.rect(98, 388, 122, 402, BUFF)                # lens port, film slot
# magazine on top with the feed spool
wood(128, 52, 252, 60); wood(128, 60, 136, 150, True); wood(244, 60, 252, 150, True)
c.rect(136, 60, 244, 150, BUFF, K, 0.6)
c.poly([(128, 52), (190, 38), (252, 52)], WOOD, K, 0.7); c.circ(190, 45, 2.2, BRASS, K, 0.4)
sp = [(190 + (9 + 27 * t) * math.cos(t * 44), 106 + (9 + 27 * t) * math.sin(t * 44)) for t in [i / 500 for i in range(501)]]
c.circ(190, 106, 37.5, K); c.line(sp, FILM, 0.9); c.circ(190, 106, 9, BRASS, K, 0.6); c.circ(190, 106, 2.5, DST)
for k in range(3): c.circ(190 + 5.5 * math.cos(k * 2.09), 106 + 5.5 * math.sin(k * 2.09), 1.3, K)
# film path
path = smooth([(154, 112), (140, 150), (118, 176), (100, 190), (93, 210), (92, 270), (93, 335), (100, 356), (110, 372), (110, 400), (118, 430)], 10)
c.line(path, K, 2.6); c.line(path, FILM, 1.4)
for i in range(4, len(path) - 2, 9):
    c.circ(path[i][0], path[i][1], 0.6, WH)
for (x, y) in ((110, 186), (106, 360)): c.circ(x, y, 6, STEEL, K, 0.6); c.circ(x, y, 1.6, K)
# gate, shutter, lens
c.rect(84, 200, 89, 256, K); c.rect(84, 284, 89, 340, K); c.rect(96, 205, 99, 250, DST); c.rect(96, 322, 99, 338, DST)
c.rect(78.5, 222, 80.5, 300, DST, K, 0.4); c.line([(79.5, 300), (79.5, 318), (150, 318)], K, 1.0)                 # shutter blade and its shaft
c.rect(40, 252, 64, 288, BRASS, K, 0.7); c.rect(24, 248, 42, 292, BRASS, K, 0.7); c.rect(60, 246, 66, 294, DBR, K, 0.6)
for x in (28, 32, 36, 46, 52): c.line([(x, 249 if x < 40 else 253), (x, 291 if x < 40 else 287)], DBR, 0.5)
for x, w, h in ((30, 4.5, 18), (50, 3.2, 14)):
    c.ell(x, 270, w, h, 0, mix(B, WH, .7), B, 0.6); c.line([(x - 1, 258), (x - 1.6, 266)], WH, 0.8)
# gear train
c.line([(232, 219), (190, 106)], K, 0.4)
for off in (-1, 1):                                                                # belt up to the spool
    c.line([(232 + off * 10, 219 - off * 3.5), (190 + off * 8.5, 106 - off * 3)], DST, 1.1)
gear(225, 290, 46, 44, 0.03, 6)
gear(232, 219, 25, 24, 0.19, 5)
gear(262, 341, 17, 16, 0.31, 4)
gear(166, 300, 14.5, 14, 0.12, 4)
c.circ(232, 219, 10.5, DST, K, 0.5); c.circ(232, 219, 3, BRASS, K, 0.4)
# triangular cam in its square follower, and the claw
fx, fy = 166, 300
c.rect(fx - 21, fy - 16, fx + 21, fy + 16, None, K, 3.4); c.rect(fx - 21, fy - 16, fx + 21, fy + 16, None, STEEL, 2.0)
cam = [(fx + 6 + 13 * math.cos(a + 2.2), fy + 1 + 13 * math.sin(a + 2.2)) for a in (0, 2.094, 4.189)]
c.poly(smooth(cam + [cam[0]], 6), mix(R, K, .2), K, 0.6); c.circ(fx, fy, 2.6, BRASS, K, 0.5)
c.rect(101, fy - 3, fx - 22, fy + 3, STEEL, K, 0.6)
c.poly([(101, fy - 10), (106, fy - 10), (106, fy + 10), (101, fy + 10)], STEEL, K, 0.6)
for dy in (-8, 8): c.poly([(101, fy + dy - 2), (93, fy + dy), (101, fy + dy + 2)], DST, K, 0.4)
for x in (122, 138): c.rect(x, fy - 6, x + 5, fy + 6, None, K, 0.6)                # slide guides
for k in range(7): c.line([(124 + k * 2, fy + 20), (121 + k * 2, fy + 24)], K, 0.4)
# frame counter and maker's plate
c.circ(196, 364, 15, WH, K, 0.8); c.circ(196, 364, 12.5, None, DBR, 0.5)
for k in range(20):
    a = k * math.pi / 10; r0 = 9.5 if k % 5 else 7.5
    c.line([(196 + r0 * math.cos(a), 364 + r0 * math.sin(a)), (196 + 12 * math.cos(a), 364 + 12 * math.sin(a))], K, 0.5)
c.line([(196, 364), (203, 356)], R, 1.0); c.circ(196, 364, 1.5, K)
c.rect(128, 366, 172, 382, BRASS, K, 0.6); c.text(150, 374.3, "No 28", 9, K, "DejaVuSerif-Bold.ttf")
for x in (131, 169): c.circ(x, 374, 1, K)
for (x, y) in ((77, 165), (283, 165), (77, 385), (283, 385)):
    c.circ(x, y, 2.2, BRASS, K, 0.4); c.line([(x - 1.5, y - 1.5), (x + 1.5, y + 1.5)], K, 0.4)
# crank
c.poly([(221, 284), (229, 284), (338, 340), (334, 348)], STEEL, K, 0.7); c.circ(225, 290, 6, BRASS, K, 0.7); c.circ(225, 290, 2.2, K)
c.poly(smooth([(332, 338), (346, 336), (356, 331), (368, 334), (376, 340), (372, 350), (360, 354), (348, 350), (336, 350), (332, 338)], 5), WOOD, K, 0.7)
for k in range(4): c.line([(340 + k * 8, 338), (341 + k * 8, 349)], DWOOD, 0.5)
arc = [(225 + 62 * math.cos(a), 290 + 62 * math.sin(a)) for a in [-0.5 + i * 0.05 for i in range(15)]]
c.line(arc, R, 0.9); c.poly([arc[-1], (arc[-1][0] + 6, arc[-1][1] - 5), (arc[-1][0] + 7, arc[-1][1] + 3)], R)
# take-up box with loose coils
wood(80, 430, 176, 438); wood(80, 478, 176, 486); wood(80, 438, 87, 478, True); wood(169, 438, 176, 478, True)
c.rect(87, 438, 169, 478, BUFF, K, 0.5); c.line([(110, 400), (112, 420), (118, 440)], FILM, 1.4)
for k in range(6):
    c.ell(104 + k * 10, 459 + (k % 2) * 3, 12, 14 - k, 0.3 * k, None, K, 1.5, 30); c.ell(104 + k * 10, 459 + (k % 2) * 3, 12, 14 - k, 0.3 * k, None, FILM, 0.8, 30)
# a strip of the result down the right edge: one hole per frame, each side
c.rect(338, 30, 386, 318, K)
for k in range(9):
    y0 = 35 + k * 31.5
    c.rect(346, y0, 378, y0 + 25, WH); c.rect(346, y0 + 17, 378, y0 + 25, mix(K, WH, .5))
    c.circ(370, y0 + 9, 3, Y)
    ph = k * 0.7; bx, by = 356 + k * 0.6, y0 + 9 - k * .3
    c.line([(bx - 6, by - 5 * math.sin(ph)), (bx, by), (bx + 6, by - 5 * math.sin(ph))], K, 0.9); c.line([(bx - 3, by + 1), (bx + 4, by - 1)], K, 1.2)
    for x in (342, 382): c.circ(x, y0 + 28.3, 1.7, WH)
# fig. 2: the claw at the perforation
ix, iy, ir = 322, 498, 60
c.line([(96, fy + 8), (ix - ir * .8, iy - ir * .6)], K, 0.4); c.circ(96, fy + 8, 7, None, K, 0.5)
c.circ(ix, iy, ir, BUFF, K, 1.0)
c.rect(ix - 34, iy - 55, ix - 6, iy + 55, K); c.rect(ix - 24, iy - 55, ix - 6, iy + 55, FILM)
for yy in (-34, 30): c.circ(ix - 29, iy + yy, 3.6, BUFF, K, 0.5)
c.line([(ix - 24, iy - 2), (ix - 6, iy - 2)], K, 1.5)
c.poly([(ix + 46, iy + 20), (ix + 2, iy + 22), (ix - 22, iy + 29), (ix - 26, iy + 31), (ix + 2, iy + 36), (ix + 46, iy + 38)], STEEL, K, 0.8)
for k in range(8): c.line([(ix + 6 + k * 5, iy + 36), (ix + 3 + k * 5, iy + 31)], DST, 0.4)
for a0, col_ in ((-1.2, R),):
    ar = [(ix + 22, iy - 28 + t) for t in range(0, 34, 2)]
    c.line(ar, R, 1.0); c.poly([(ix + 18, iy + 4), (ix + 26, iy + 4), (ix + 22, iy + 12)], R)
c.text(ix + 24, iy - 36, "Fig. 2", 9.5, K, "DejaVuSerif-Bold.ttf")
# labels and legend
label("A", 120, 78, 168, 96); label("B", 50, 205, 86, 215); label("C", 136, 344, 160, 312); label("D", 352, 368, 352, 350)
label("E", 34, 310, 36, 290); label("F", 56, 340, 79, 310); label("G", 60, 458, 96, 458); label("H", 274, 190, 248, 204)
c.text(18, 28, "THE CINEMATOGRAPH", 11.5, K, "DejaVuSerif-Bold.ttf", "lm"); c.text(18, 42, "opened — Fig. 1", 9.5, K, "DejaVuSerif.ttf", "lm")
for i, t in enumerate(("A  feed spool", "B  gate", "C  cam & claw", "D  crank, 2 turns/s", "E  lens", "F  shutter", "G  take-up", "H  belt drive")):
    c.text(18, 502 + i * 11.6, t, 9, K, "DejaVuSerif.ttf", "lm")
c.moth(34, 118, 15, -0.5, mix(Y, WH, .45), K, R)
c.line([(34, 140), (30, 150), (36, 160), (32, 172)], K, 0.4)
c.save()

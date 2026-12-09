"""Evening: the Lantern picture palace at opening time — every bulb lit, snow starting, a queue round the kiosk."""
import math, random
from common import *
random.seed(128)
OR = mix(Y, R, 0.4); BRN = mix(OR, K, 0.5); DB = mix(B, K, 0.55); ICE = mix(B, WH, 0.6); CREAM = mix(Y, WH, 0.55); DR = mix(R, K, 0.4)
c = C(vgrad([(0, mix(B, K, .75)), (0.2, B), (1, B)]))
for _ in range(60): c.circ(random.uniform(0, 400), random.uniform(0, 110), random.choice([.4, .6]), WH)
def bulb(x, y, r=1.6, col=WH): c.circ(x, y, r + 1.1, OR); c.circ(x, y, r, col)
# ---- façade: stepped deco front in flat yellow
steps = [(0, 118), (56, 118), (56, 84), (112, 84), (112, 52), (160, 52), (160, 24), (240, 24), (240, 52), (288, 52), (288, 84), (344, 84), (344, 118), (400, 118)]
c.poly(steps + [(400, 600), (0, 600)], Y, K, 0.9)
for (x0, y0), (x1, y1) in zip(steps[::2], steps[1::2]):                                   # coping and snow on every ledge
    c.rect(x0, y0, x1, y0 + 5, OR, K, 0.5)
    c.poly(smooth([(x0 + 1, y0), (x0 + 6, y0 - 3.5), ((x0 + x1) / 2, y0 - 2.6), (x1 - 6, y0 - 3.5), (x1 - 1, y0)], 4), WH, K, 0.4)
for k in range(-17, 18):                                                                  # sunburst behind the sign
    a = -math.pi / 2 + k * 0.088
    c.poly([(200 + 26 * math.cos(a - .012), 262 + 26 * math.sin(a - .012)), (200 + 330 * math.cos(a - .017), 262 + 330 * math.sin(a - .017)), (200 + 330 * math.cos(a + .017), 262 + 330 * math.sin(a + .017))], OR if k % 2 else CREAM)
c.poly([(0, 0), (0, 118)] + steps + [(400, 118), (400, 0)], B)                            # re-cut the skyline
for _ in range(60): c.circ(random.uniform(0, 400), random.uniform(0, 110), random.choice([.4, .6]), WH)
c.line(steps, K, 0.9)
for (x0, y0), (x1, y1) in zip(steps[::2], steps[1::2]):
    c.rect(x0, y0, x1, y0 + 5, OR, K, 0.5)
    c.poly(smooth([(x0 + 1, y0), (x0 + 6, y0 - 3.5), ((x0 + x1) / 2, y0 - 2.6), (x1 - 6, y0 - 3.5), (x1 - 1, y0)], 4), WH, K, 0.4)
for x in (22, 78, 322, 378):                                                              # fluted pilasters
    c.rect(x - 9, 124 if x in (22, 378) else 90, x + 9, 262, CREAM, K, 0.6)
    for j in (-5, 0, 5): c.line([(x + j, 132 if x in (22, 378) else 98), (x + j, 256)], BRN, 0.6)
    c.rect(x - 11, 254, x + 11, 262, OR, K, 0.5)
def window(x, y, w, h, who=None):
    c.rect(x - w / 2 - 2, y - 2, x + w / 2 + 2, y + h + 2, BRN, K, 0.5); c.rect(x - w / 2, y, x + w / 2, y + h, WH)
    c.poly([(x - w / 2, y + h), (x - w / 2, y + h * .35), (x + w / 2, y + h * .6), (x + w / 2, y + h)], CREAM)
    if who == "proj":                                                                     # the projectionist threading up
        c.circ(x - 3, y + h * .42, 3.2, K); c.poly([(x - 8, y + h), (x - 7, y + h * .55), (x + 1, y + h * .55), (x + 3, y + h)], K)
        c.circ(x + 5, y + h * .6, 4, None, K, 1.0); c.line([(x + 5, y + h * .6), (x + 9, y + h)], K, 0.8)
    elif who == "cat":
        c.poly(smooth([(x - 4, y + h), (x - 4, y + h - 8), (x - 2, y + h - 13), (x + 2, y + h - 13), (x + 4, y + h - 8), (x + 4, y + h)], 3), K)
        c.poly([(x - 3, y + h - 12), (x - 3, y + h - 17), (x, y + h - 13), (x + 3, y + h - 17), (x + 3, y + h - 12)], K)
    c.line([(x, y), (x, y + h)], K, 0.7); c.line([(x - w / 2, y + h * .33), (x + w / 2, y + h * .33)], K, 0.6)
    c.rect(x - w / 2 - 4, y + h + 2, x + w / 2 + 4, y + h + 5, WH, K, 0.4)
for i, x in enumerate((50, 106, 138, 262, 294, 350)):
    window(x, 140 if abs(x - 200) > 120 else 110, 18, 44, {1: "proj", 5: "cat"}.get(i))
    window(x, 206, 18, 36)
for x0 in (6, 300):                                                                       # chevron frieze
    for k in range(12): c.poly([(x0 + k * 8, 196), (x0 + k * 8 + 4, 190), (x0 + k * 8 + 8, 196), (x0 + k * 8 + 4, 199)], R, K, 0.3)
# ---- the blade sign
c.rect(168, 2, 232, 250, K); c.rect(172, 6, 228, 246, R)
for i, ch in enumerate("LANTERN"):
    c.text(200, 28 + i * 32.5, ch, 27, K, "DejaVuSans-Bold.ttf"); c.text(199, 27 + i * 32.5, ch, 27, Y, "DejaVuSans-Bold.ttf")
for y in range(8, 248, 8): bulb(170, y, 1.3); bulb(230, y, 1.3)
for x in range(178, 228, 8): bulb(x, 4, 1.3)
c.glow(200, 120, 150, Y, 0.0)
# ---- marquee
c.poly([(30, 262), (370, 262), (388, 276), (388, 334), (12, 334), (12, 276)], K)
c.rect(18, 280, 382, 328, WH, K, 0.6)
for y in (296, 312): c.line([(20, y), (380, y)], mix(K, WH, .6), 0.5)
c.text(200, 288, "TONIGHT · LIVING PICTURES", 10.5, R, "DejaVuSans-Bold.ttf", spacing=0.6)
c.text(200, 304, "THE MOTH & THE MOON", 11.5, K, "DejaVuSans-Bold.ttf", spacing=0.8)
c.text(200, 320.5, "also  A CRANE IN TWELVE FRAMES", 9.5, K, "DejaVuSans-Bold.ttf", spacing=0.3)
for x in range(16, 388, 7): bulb(x, 275, 1.5); bulb(x, 332, 1.5)
for y in range(282, 330, 7): bulb(15, y, 1.5); bulb(385, y, 1.5)
c.poly(smooth([(31, 262), (60, 256), (200, 258), (340, 256), (369, 262)], 4), WH, K, 0.4)   # snow on the canopy
c.poly([(12, 334), (388, 334), (372, 350), (28, 350)], OR, K, 0.6)                         # soffit, bulbs in perspective
for j in range(3):
    for i in range(30): bulb(22 + j * 5 + i * (356 - j * 10) / 29, 337.5 + j * 4.5, 1.1)
# ---- ground floor
c.rect(0, 350, 400, 520, CREAM); c.line([(0, 350), (400, 350)], K, 0.7)
for x in range(0, 400, 10):                                                               # black-and-white tile dado
    for j in range(2): c.rect(x, 500 + j * 10, x + 10, 510 + j * 10, K if (x // 10 + j) % 2 else WH)
c.line([(0, 500), (400, 500)], K, 0.6)
def doors(x0):
    c.rect(x0 - 3, 372, x0 + 63, 500, BRN, K, 0.6)
    for k in range(2):
        dx = x0 + k * 30
        c.rect(dx, 376, dx + 30, 500, R, K, 0.6); c.rect(dx + 4, 382, dx + 26, 452, WH, K, 0.5)
        c.poly([(dx + 4, 452), (dx + 4, 410), (dx + 26, 430), (dx + 26, 452)], Y)
        for j in range(1, 4): c.line([(dx + 4, 382 + j * 17.5), (dx + 26, 382 + j * 17.5)], K, 0.5)
        c.line([(dx + 15, 382), (dx + 15, 452)], K, 0.5); c.rect(dx + 5, 462, dx + 25, 492, DR, K, 0.4)
        c.line([(dx + (25 if k == 0 else 5), 440), (dx + (25 if k == 0 else 5), 470)], Y, 1.6)
    c.poly(smooth([(x0 - 3, 372), (x0 + 30, 358), (x0 + 63, 372)], 6), OR, K, 0.6)
    for k in range(7): c.line([(x0 + 30, 372), (x0 + 30 + 30 * math.cos(math.pi + k * math.pi / 6), 372 + 13 * math.sin(math.pi + k * math.pi / 6))], K, 0.4)
doors(92); doors(248)
def poster(x, kind):
    c.rect(x - 2, 380, x + 50, 462, BRN, K, 0.6)
    for i in range(7): bulb(x + 3 + i * 7, 378, 1.0)
    if kind == 0:                                                                         # The Moth & the Moon
        c.rect(x + 2, 384, x + 46, 458, DB); c.circ(x + 30, 404, 10, WH); c.circ(x + 34, 401, 9, DB)
        for k in range(14): c.circ(x + 4 + (k * 17) % 40, 386 + (k * 29) % 40, .6, WH)
        c.moth(x + 18, 428, 9, -0.4, Y, K, R); c.rect(x + 5, 444, x + 43, 455, WH); c.text(x + 24, 449.7, "MOTH", 9, K, "DejaVuSans-Bold.ttf")
    else:                                                                                 # A Crane in Twelve Frames
        c.rect(x + 2, 384, x + 46, 458, R); c.circ(x + 24, 412, 15, Y)
        for k in range(16): c.line([(x + 24 + 17 * math.cos(k * .3927), 412 + 17 * math.sin(k * .3927)), (x + 24 + 22 * math.cos(k * .3927), 412 + 22 * math.sin(k * .3927))], Y, 0.9)
        c.line([(x + 8, 404), (x + 20, 412), (x + 30, 400)], K, 2.0); c.line([(x + 10, 416), (x + 38, 410)], K, 2.4); c.line([(x + 38, 410), (x + 44, 411)], K, 1.0)
        c.rect(x + 5, 444, x + 43, 455, K); c.text(x + 24, 449.7, "XII", 9, Y, "DejaVuSans-Bold.ttf")
poster(22, 0); poster(330, 1)
# kiosk
c.poly([(172, 500), (172, 386), (184, 372), (216, 372), (228, 386), (228, 500)], R, K, 0.7)
c.poly([(168, 386), (184, 366), (216, 366), (232, 386)], K); c.poly(smooth([(170, 384), (185, 364), (215, 364), (230, 384)], 3), WH, K, 0.4)
c.rect(178, 392, 222, 444, WH, K, 0.6); c.poly([(178, 444), (178, 420), (222, 432), (222, 444)], Y)
c.circ(200, 414, 6.5, K); c.poly(smooth([(188, 444), (190, 428), (200, 422), (210, 428), (212, 444)], 4), K); c.rect(194, 405, 206, 409, R)
c.rect(190, 438, 210, 444, K); c.rect(176, 452, 224, 466, Y, K, 0.5); c.text(200, 459.3, "TICKETS", 9, K, "DejaVuSans-Bold.ttf")
for y in (474, 484, 494): c.line([(176, y), (224, y)], DR, 0.6)
for x in range(176, 228, 8): bulb(x, 389, 1.1)
# ---- pavement, wet, with the lights in it
c.rect(0, 520, 400, 600, K)
for _ in range(520):
    x = random.uniform(0, 400); y = random.uniform(523, 600); f = (y - 520) / 80
    col = random.choice([Y, Y, OR, WH, R]) if 90 < x < 310 or random.random() < .5 else random.choice([Y, B, DB])
    c.line([(x, y), (x + random.uniform(3, 12) * (0.5 + f), y)], col, 0.5 + 0.5 * f)
for k in range(-6, 12): c.line([(200 + (k * 40 - 200) * .55, 520), (200 + (k * 40 - 200) * 1.5, 600)], DB, 0.5)
# ---- the queue
def walker(x, y, h, coat, hat="cap", scarf=R, extra=None, face=1):
    s = h / 70
    c.ell(x, y + 1, 13 * s, 2.6 * s, 0, K)
    for dx in (-4, 4): c.poly([(x + dx * s - 3 * s, y - 24 * s), (x + dx * s + 3 * s, y - 24 * s), (x + dx * s + 3.4 * s, y), (x + dx * s - 3.4 * s, y)], K)
    c.poly(smooth([(x - 12 * s, y - 16 * s), (x - 10 * s, y - 50 * s), (x - 6 * s, y - 57 * s), (x + 6 * s, y - 57 * s), (x + 10 * s, y - 50 * s), (x + 12 * s, y - 16 * s)], 4) , coat, K, 0.6)
    c.line([(x + face * 2 * s, y - 54 * s), (x + face * 2 * s, y - 18 * s)], K, 0.5)
    for j in range(4): c.circ(x + face * 4.5 * s, y - (46 - j * 8) * s, 0.9 * s, Y)
    c.line(smooth([(x - face * 9 * s, y - 48 * s), (x - face * 11 * s, y - 34 * s), (x - face * 7 * s, y - 26 * s)], 3), K, 0.5)
    c.rect(x - 7 * s, y - 59 * s, x + 7 * s, y - 54 * s, scarf, K, 0.4); c.rect(x - face * 7 * s, y - 56 * s, x - face * 3 * s, y - 40 * s, scarf, K, 0.4)
    c.circ(x, y - 64 * s, 6.3 * s, mix(R, WH, .6), K, 0.5); c.circ(x + face * 2.5 * s, y - 65 * s, 0.7 * s, K)
    if hat == "top": c.rect(x - 6 * s, y - 82 * s, x + 6 * s, y - 68 * s, K); c.rect(x - 9 * s, y - 70 * s, x + 9 * s, y - 68 * s, K)
    elif hat == "cloche": c.poly(smooth([(x - 8 * s, y - 66 * s), (x - 6.5 * s, y - 73 * s), (x, y - 76 * s), (x + 6.5 * s, y - 73 * s), (x + 8 * s, y - 66 * s)], 4), scarf, K, 0.5)
    elif hat == "bobble": c.poly(smooth([(x - 7 * s, y - 67 * s), (x - 5 * s, y - 74 * s), (x + 5 * s, y - 74 * s), (x + 7 * s, y - 67 * s)], 4), scarf, K, 0.5); c.circ(x, y - 77 * s, 2.4 * s, WH, K, 0.4)
    else: c.poly(smooth([(x - 7 * s, y - 67 * s), (x - 6 * s, y - 72 * s), (x + 6 * s, y - 72 * s), (x + 7 * s, y - 67 * s)], 4), K); c.rect(x + face * 2 * s, y - 68.5 * s, x + face * 10 * s, y - 67 * s, K)
    if extra == "umb":
        c.line([(x + face * 10 * s, y - 36 * s), (x + face * 12 * s, y - 92 * s)], K, 0.9)
        c.poly(smooth([(x + face * 12 * s - 22 * s, y - 88 * s), (x + face * 12 * s - 14 * s, y - 100 * s), (x + face * 12 * s, y - 104 * s), (x + face * 12 * s + 14 * s, y - 100 * s), (x + face * 12 * s + 22 * s, y - 88 * s)], 4), scarf, K, 0.6)
        for j in (-11, 0, 11): c.line([(x + face * 12 * s + j * s, y - 88 * s), (x + face * 12 * s, y - 104 * s)], K, 0.4)
    if extra == "balloon":
        c.line(smooth([(x - face * 8 * s, y - 28 * s), (x - face * 12 * s, y - 70 * s), (x - face * 6 * s, y - 112 * s)], 4), K, 0.4); c.ell(x - face * 6 * s, y - 126 * s, 10 * s, 13 * s, 0, R, K, 0.5); c.circ(x - face * 9 * s, y - 131 * s, 2 * s, WH)
Q = [(24, 548, 76, K, "top", WH, None, 1), (52, 558, 66, mix(G, K, .35), "cloche", R, "umb", 1), (84, 546, 42, R, "bobble", B, "balloon", 1), (108, 552, 72, mix(B, K, .4), "cap", Y, None, 1),
     (138, 544, 68, DR, "cloche", G, None, 1), (164, 552, 74, K, "top", R, None, 1), (236, 548, 70, mix(B, K, .25), "cloche", WH, None, -1), (262, 556, 44, G, "bobble", R, None, -1),
     (290, 550, 74, mix(OR, K, .55), "cap", B, "umb", -1), (322, 560, 70, K, "cloche", R, None, -1), (352, 552, 40, B, "bobble", Y, "balloon", -1), (380, 562, 76, mix(G, K, .5), "top", WH, None, -1)]
for q in sorted(Q, key=lambda q: q[1]): walker(q[0], q[1] + 16, q[2] * 1.32, *q[3:])
dx, dy = 204, 590                                                                        # a dog who has seen it already
c.poly(smooth([(dx - 12, dy), (dx - 13, dy - 9), (dx - 4, dy - 12), (dx + 8, dy - 11), (dx + 10, dy)], 4), WH, K, 0.6); c.circ(dx + 11, dy - 14, 5, WH, K, 0.6)
c.poly([(dx + 8, dy - 18), (dx + 9, dy - 24), (dx + 13, dy - 18)], K); c.circ(dx + 15, dy - 13, 1.1, K); c.circ(dx - 5, dy - 8, 3, K); c.line(smooth([(dx - 13, dy - 8), (dx - 19, dy - 14), (dx - 17, dy - 19)], 3), K, 1.4)
for _ in range(170):                                                                     # snow
    x, y = random.uniform(0, 400), random.uniform(0, 600)
    c.circ(x, y, random.choice([.7, .9, 1.2]), WH, K if y > 118 and y < 520 else None, 0.3)
c.moth(246, 268, 8, 0.6, WH, K, R)
c.save()

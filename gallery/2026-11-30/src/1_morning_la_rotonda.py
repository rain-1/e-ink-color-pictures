# Morning — "La Rotonda, alba". Full palette.
# Palladio's Villa Almerico Capra on its hill outside Vicenza at sunrise: the cypress avenue,
# vine rows converging on the steps, mist in the valley, the Berici hills behind.
import math, random
import numpy as np
from lib import *
random.seed(1508)
c = Canvas()
# ---- sky: blue -> white -> yellow -> orange, all Bayer-mixed
sky = mix(B, WH, ramp(0, 170) ** 0.8)
sky = np.where(YY >= 150, mix(WH, Y, ramp(150, 240)), sky)
sky = np.where(YY >= 240, mix(Y, R, ramp(240, 345, 0, .62)), sky)
c.a[:] = sky
# last stars up in the blue
for _ in range(26):
    x, y = random.randrange(W), random.randrange(0, 70)
    c.a[y, x] = WH
    if random.random() < .25: c.a[y, x - 1:x + 2] = WH; c.a[y - 1:y + 2, x] = WH
# cloud streaks, lit from below
for (cx, cy, rw, rh, p) in [(90, 118, 120, 5, mix(WH, Y, .5)), (300, 96, 90, 4, WH), (250, 160, 150, 6, mix(Y, R, .45)),
                            (60, 200, 110, 5, mix(R, Y, .35)), (330, 214, 100, 4, mix(R, Y, .5)), (150, 236, 130, 4, mix(R, Y, .3)),
                            (20, 262, 90, 3, R), (360, 268, 80, 3, R), (210, 70, 70, 3, mix(B, WH, .8))]:
    c.ell(cx - rw, cy - rh, cx + rw, cy + rh, p)
    c.ell(cx - rw * .7, cy - rh - 2, cx + rw * .4, cy + rh - 3, p)
    c.line([(cx - rw * .8, cy + rh), (cx + rw * .8, cy + rh)], mix(R, B, .3))
# sun
c.circ(300, 312, 34, mix(Y, WH, .5)); c.circ(300, 312, 27, WH); c.circ(300, 312, 34, None, outline=Y)
# birds
for (x, y, s) in [(70, 150, 5), (84, 143, 4), (98, 152, 4), (115, 139, 3), (126, 147, 3), (232, 190, 3), (243, 185, 3)]:
    c.line([(x - s, y - s * .6), (x, y), (x + s, y - s * .7)], K)
# ---- Berici hills, three ridges
def ridge(base, amp, f, ph, p, extra=None):
    ys = [base + amp * math.sin(x * f + ph) + amp * .4 * math.sin(x * f * 2.7 + ph * 2) for x in range(W + 1)]
    c.poly([(x, ys[x]) for x in range(W + 1)] + [(W, H), (0, H)], p)
    return ys
r1 = ridge(318, 9, .017, 1.0, mix(B, WH, .55))
r2 = ridge(332, 7, .023, 3.2, mix(B, WH, .2))
# a village on the second ridge: campanile and roofs
for (x, w, h) in [(326, 5, 22), (338, 12, 8), (352, 9, 7), (312, 10, 6), (40, 6, 16), (52, 12, 7), (28, 9, 6)]:
    y = r2[x]; c.rect(x, y - h, x + w, y + 2, B)
    if h > 12: c.poly([(x - 1, y - h), (x + w / 2, y - h - 7), (x + w + 1, y - h)], B)
r3 = ridge(346, 5, .031, 0.3, mix(G, B, .5))
for x in range(0, W, 7):   # tree line on the near ridge
    c.circ(x + random.randint(-2, 2), r3[x] - 1, random.choice([3, 4, 5]), mix(G, B, .5))
# ---- the hill
def hill_y(x): return 356 + 0.0015 * max(0, abs(x - 200) - 100) ** 2
grass = mix(mix(G, Y, ramp(356, 470, .55, .1)), K, ramp(430, 600, 0, .45))
c.poly([(x, hill_y(x)) for x in range(W + 1)] + [(W, H), (0, H)], grass)
# valley mist lying against the hill
t = (1 - np.abs(YY - 362) / 16.0) * np.clip((np.abs(XX - 200) - 105) / 60.0, 0, 1) * (.75 + .25 * np.sin(XX * .09 + YY * .5))
c.a[BAY < np.clip(t, 0, .95)] = WH
# avenue
VP = (200, 345)
def edge(y, side): return 200 + side * (15 + (y - 372) * .36)
path = mix(mix(WH, Y, .45), R, ramp(372, 600, .0, .18))
c.poly([(edge(372, -1), 372), (edge(372, 1), 372), (edge(600, 1), 600), (edge(600, -1), 600)], path)
for y in range(378, 600):  # wheel ruts and gravel
    for sx in (-.45, .45):
        if (y // 3) % 3: c.a[y, int(200 + sx * (15 + (y - 372) * .36))] = mix(Y, R, .5)[y, 0] if y % 2 else K
for _ in range(260):
    y = random.randint(380, 599); x = int(200 + random.uniform(-.92, .92) * (15 + (y - 372) * .36))
    c.a[y, x] = random.choice([K, R, WH])
# vine rows converging on the villa
def vines(side):
    for bx in range(0, 620, 30):
        base = (200 + side * (118 + bx), 600)
        t = .05
        while t < 1.0:
            x = VP[0] + (base[0] - VP[0]) * t; y = VP[1] + (base[1] - VP[1]) * t
            if 0 <= x < W and y > hill_y(x) + 5 and abs(x - 200) > 15 + (y - 372) * .36 + 14 + 40 * t:
                r = 1 + 6.5 * t
                c.circ(x, y, r, mix(G, K, .55))
                c.circ(x + side * -r * .1 + r * .3, y - r * .35, r * .55, G)
                if r > 3:
                    c.circ(x + r * .45, y - r * .5, r * .22, Y)
                    c.line([(x, y + r), (x, y + r * 1.7)], K)
                    c.line([(x - r * 2.2, y + r * 1.9), (x - r * .3, y + r * 1.3)], mix(G, K, .7))  # shadow thrown left
            t *= 1.11
vines(-1); vines(1)
# ---- the villa -------------------------------------------------------------
stone, shade, deep = WH, mix(WH, B, .28), mix(B, K, .5)
tile = hatch(K, R, 3, 0, 1)
def window(x, y, w, h, ped=False):
    c.rect(x, y, x + w, y + h, deep); c.rect(x, y, x + w, y + h, None, outline=K)
    c.line([(x + w / 2, y), (x + w / 2, y + h)], K)
    if ped:
        c.poly([(x - 2, y - 2), (x + w / 2, y - 6), (x + w + 2, y - 2)], WH, outline=K)
        c.line([(x - 2, y + h + 1), (x + w + 2, y + h + 1)], K)
# trees on the plateau behind/beside
for (x, y, r) in [(72, 350, 11), (88, 346, 9), (60, 356, 8), (326, 349, 12), (342, 354, 9), (312, 352, 7)]:
    c.circ(x, y, r, mix(G, K, .5)); c.circ(x + 3, y - 3, r * .6, G); c.circ(x + 5, y - 5, r * .25, Y)
for x in (48, 352):  # stone pines
    c.line([(x, 362), (x + 1, 322)], K, 2); c.ell(x - 14, 310, x + 16, 326, mix(G, K, .6)); c.ell(x - 8, 308, x + 14, 319, G)
# side porticoes in profile
for s in (-1, 1):
    X = lambda v: 200 + s * v
    sh = shade if s < 0 else mix(WH, Y, .3)
    c.poly([(X(75), 338), (X(108), 338), (X(138), 357), (X(75), 357)], sh, outline=K)      # stair cheek wall
    for i in range(7):
        c.line([(X(108 + i * 4.3), 338 + i * 2.7), (X(108 + i * 4.3), 357)], K)
    c.rect(X(75), 298, X(106), 338, deep)                                                     # porch void
    c.rect(X(75), 304, X(90), 338, sh, outline=K)                                             # arched side wall
    c.chord((min(X(78), X(87)), 312, max(X(78), X(87)), 326), 180, 360, deep); c.rect(min(X(78), X(87)), 319, max(X(78), X(87)), 338, deep)
    for v in (96, 103):                                                                      # columns
        c.rect(X(v) - 2, 301, X(v) + 2, 338, WH, outline=K)
        c.line([(X(v) - 3, 301), (X(v) + 3, 301)], K); c.line([(X(v) - 3, 337), (X(v) + 3, 337)], K)
    c.rect(X(75), 291, X(108), 298, WH, outline=K)                                            # entablature
    c.poly([(X(75), 278), (X(104), 278), (X(109), 291), (X(75), 291)], tile, outline=K)       # portico roof, side-on
    figure(c, X(107), 278, 9, K); figure(c, X(137), 357, 10, K, arm=s)
    figure(c, X(110), 338, 8, K)
# main block
c.rect(125, 338, 275, 357, mix(WH, Y, .2), outline=K)                       # basement
for x in (133, 147, 247, 261): window(x, 344, 6, 6)
c.rect(125, 280, 275, 338, stone, outline=K)
c.rect(125, 280, 152, 338, shade); c.line([(125, 280), (125, 338)], K)      # shaded west bay
c.line([(125, 338), (275, 338)], K); c.line([(125, 296), (275, 296)], K); c.line([(125, 294), (275, 294)], K)
c.rect(122, 277, 278, 281, WH, outline=K)                                   # cornice
for x in range(124, 277, 4): c.a[282, x] = K                                # dentils
for x in (132, 146, 248, 262):
    window(x, 308, 7, 18, ped=True); window(x + 1, 285, 5, 6)
# roof, drum, dome, lantern
c.poly([(122, 277), (278, 277), (252, 262), (148, 262)], tile, outline=K)
for x in (140, 258): c.rect(x, 254, x + 4, 266, WH, outline=K)              # chimneys
c.rect(163, 254, 237, 263, WH, outline=K)
for x in range(167, 236, 6): c.line([(x, 256), (x, 262)], K)
for i, (hw, y) in enumerate([(37, 254), (33, 250), (28, 246), (22, 243), (15, 240)]):   # stepped saucer dome
    c.rect(200 - hw, y - 4, 200 + hw, y, hatch(K, R, 3, 1, 0) if i % 2 else R, outline=K)
c.chord((186, 228, 214, 250), 180, 360, R); c.arc((186, 228, 214, 250), 180, 360, K)
c.rect(196, 222, 204, 232, WH, outline=K); c.line([(200, 223), (200, 231)], K)
c.poly([(194, 222), (200, 215), (206, 222)], R, outline=K); c.circ(200, 213, 2, Y, outline=K); c.line([(200, 211), (200, 205)], K)
# front portico: void, door, columns, entablature, pediment, statues
c.rect(158, 298, 242, 338, deep)
c.rect(193, 310, 207, 338, K); c.chord((193, 303, 207, 317), 180, 360, K)
c.rect(195, 318, 199, 338, Y); c.rect(201, 318, 205, 338, mix(Y, R, .5))   # lamplight in the door
for x in (170, 226): window(x, 314, 6, 14)
for i in range(6):
    x = 162 + i * 15.2
    c.rect(x - 2.5, 302, x + 2.5, 336, WH, outline=K)
    c.line([(x + 1, 303), (x + 1, 335)], mix(WH, B, .5))
    c.rect(x - 4, 299, x + 4, 302, WH, outline=K); c.rect(x - 4, 336, x + 4, 338, WH, outline=K)   # Ionic cap, base
    c.a[300, int(x - 4)] = K; c.a[300, int(x + 4)] = K
c.rect(156, 291, 244, 299, WH, outline=K); c.line([(156, 295), (244, 295)], K)
c.poly([(153, 291), (200, 271), (247, 291)], WH, outline=K)
c.poly([(162, 289), (200, 274), (238, 289)], mix(WH, Y, .4), outline=K)
c.circ(200, 284, 3, None, outline=K); c.line([(190, 287), (210, 287)], K)                           # stemma
for (x, y, a) in [(200, 271, 0), (155, 291, -1), (245, 291, 1)]: figure(c, x, y, 11, K, arm=a)
# steps, cheek walls, statues
c.poly([(158, 338), (242, 338), (250, 372), (150, 372)], WH)
for i, y in enumerate(range(338, 373, 2)):
    k = (y - 338) / 34
    c.line([(158 - 8 * k, y), (242 + 8 * k, y)], K if i % 2 == 0 else mix(WH, B, .5))
for s in (-1, 1):
    c.poly([(200 + s * 42, 330), (200 + s * 52, 330), (200 + s * 62, 374), (200 + s * 50, 374)], WH if s > 0 else shade, outline=K)
    figure(c, 200 + s * 56, 366, 15, K, arm=-s)
# ---- cypress avenue, near to far, with long shadows to the left
def cypress(x, y, h, w):
    c.poly([(x - w * .2, y), (x - h * .9 - w, y + h * .16), (x - h * .9, y + h * .19), (x + w * .2, y + 3)], mix(None if False else c.a.copy(), K, .5))
    pts = [(x + w / 2 * math.sin(math.pi * (i / 20) ** .55) * (1 if i < 20 else 0), y - h * .08 - h * .92 * i / 20) for i in range(21)]
    pts = [(2 * x - px, py) for px, py in pts][::-1] + pts
    c.poly(pts, mix(K, G, .3))
    lit = [(x + (px - x) * .1 + w * .12, py) for px, py in pts[:21]] + [(px - 1, py) for px, py in pts[21:]]
    c.poly(lit, mix(G, K, .35))
    for i in range(int(h / 5)):                # flecks of first light on the east side
        yy = y - h * .15 - random.random() * h * .7; xx = x + w * .22 + random.uniform(-1, 1) * w * .08
        c.line([(xx, yy), (xx + 1, yy - 2)], Y if i % 3 == 0 else G)
    c.rect(x - max(1, w * .07), y - h * .08, x + max(1, w * .07), y + 2, K)
for y in (384, 396, 412, 434, 466, 512, 578):
    s = (y - 345) / 255.0
    for side in (-1, 1):
        cypress(edge(y, side) + side * (7 + 16 * s), y, 22 + 178 * s, 5 + 30 * s)
# a walker and a dog on the road
c.poly([(214, 548), (150, 562), (152, 566), (218, 552)], mix(path, K, .5))
c.circ(216, 512, 4, K); c.poly([(211, 517), (221, 517), (224, 540), (209, 540)], R, outline=K)
c.rect(212, 540, 215, 550, K); c.rect(218, 540, 221, 550, K); c.line([(223, 522), (229, 549)], K)
c.rect(210, 507, 222, 509, K)
c.poly([(190, 541), (202, 541), (202, 545), (190, 545)], WH, outline=K); c.rect(201, 537, 206, 542, WH, outline=K)
c.line([(191, 545), (191, 550)], K); c.line([(200, 545), (200, 550)], K); c.line([(190, 541), (186, 536)], K)
c.save()

# Evening — "San Giorgio Maggiore, l'ora blu". Blue in charge.
# Palladio's church on its island, seen across the Bacino from the Molo at dusk: the white
# temple-front, the lead dome, the brick campanile, lamps coming on along the quay, all of it
# broken up again in the water. A gondola crosses in front.
import math, random
import numpy as np
from lib import *
random.seed(1566)
c = Canvas()
HZ = 330
# ---- sky
purple = mix(B, R, .5)
sky = mix(K, B, ramp(0, 110, .55, 1))
sky = np.where(YY >= 110, mix(B, purple, ramp(110, 200)), sky)
sky = np.where(YY >= 200, mix(purple, mix(R, Y, .35), ramp(200, 265)), sky)
sky = np.where(YY >= 265, mix(mix(R, Y, .35), Y, ramp(265, 325)), sky)
c.a[:] = sky
for _ in range(60):
    x, y = random.randrange(W), int(random.random() ** 1.6 * 150)
    c.a[y, x] = WH
for (x, y) in [(330, 60), (58, 96)]:                       # Saturn, low in the evening sky, and one other
    c.a[y, x - 2:x + 3] = WH; c.a[y - 2:y + 3, x] = WH; c.a[y, x] = Y
for (cx, cy, rw, rh, p, q) in [(300, 150, 130, 5, purple, R), (80, 182, 120, 6, mix(B, R, .35), R), (250, 214, 160, 5, mix(B, R, .6), mix(R, Y, .5)),
                               (40, 246, 100, 4, mix(R, B, .3), Y), (340, 262, 90, 4, R, Y), (170, 284, 120, 3, mix(R, Y, .3), Y)]:
    c.ell(cx - rw, cy - rh, cx + rw, cy + rh, p); c.ell(cx - rw * .5, cy - rh - 3, cx + rw * .6, cy + rh - 3, p)
    c.line([(cx - rw * .75, cy + rh), (cx + rw * .75, cy + rh)], q); c.line([(cx - rw * .5, cy + rh + 1), (cx + rw * .4, cy + rh + 1)], q)
for (x, y, s) in [(206, 120, 4), (218, 114, 3), (228, 122, 3), (66, 140, 3)]:
    c.line([(x - s, y - s * .6), (x, y), (x + s, y - s * .7)], K)
# ---- the island -------------------------------------------------------------
brick, brick_d, lead = mix(R, K, .2), mix(R, K, .5), mix(B, WH, .45)
pink, shadow = mix(WH, R, .18), mix(WH, B, .35)
def lit_window(x, y, w=3, h=5, on=None):
    on = random.random() < .45 if on is None else on
    c.rect(x, y, x + w, y + h, Y if on else K)
# distant Giudecca / Lido, low on the horizon
c.poly([(0, 322), (40, 318), (120, 321), (400, 320), (400, HZ), (0, HZ)], mix(B, K, .35))
# monastery, west wing (left)
c.rect(18, 286, 96, 326, brick, outline=K)
c.poly([(14, 286), (100, 286), (94, 276), (20, 276)], hatch(K, R, 3, 0, 1), outline=K)
for x in range(24, 92, 9): lit_window(x, 294); lit_window(x, 308)
for x in (32, 70): c.rect(x, 264, x + 4, 277, brick, outline=K); c.poly([(x - 3, 258), (x + 7, 258), (x + 4, 264), (x, 264)], brick, outline=K)   # Venetian chimneys
# monastery, east range (right) and the garden
c.rect(204, 280, 338, 326, pink, outline=K)
c.poly([(200, 280), (342, 280), (334, 268), (208, 268)], hatch(K, R, 3, 0, 1), outline=K)
for x in range(212, 334, 10):
    lit_window(x, 288, 4, 7); lit_window(x, 304, 4, 7); c.line([(x - 1, 300), (x + 6, 300)], mix(R, K, .4))
c.line([(204, 300), (338, 300)], mix(WH, R, .5)); c.rect(262, 310, 274, 326, K); c.chord((262, 304, 274, 316), 180, 360, K)
for x in (226, 300, 322): c.rect(x, 256, x + 4, 269, pink, outline=K); c.poly([(x - 3, 250), (x + 7, 250), (x + 4, 256), (x, 256)], pink, outline=K)
for (x, h, w) in [(348, 54, 9), (360, 66, 10), (373, 48, 9), (386, 60, 10), (397, 40, 8)]:
    pts = [(x + w / 2 * math.sin(math.pi * (i / 12) ** .6), 326 - h * i / 12) for i in range(13)]
    c.poly([(2 * x - px, py) for px, py in pts][::-1] + pts, mix(K, G, .4)); c.line([(x + w * .2, 322), (x + w * .1, 326 - h * .8)], G)
c.rect(340, 312, 400, 326, brick, outline=K)
# campanile
c.rect(238, 190, 258, 326, brick, outline=K)
for x in (243, 248, 253): c.line([(x, 194), (x, 280)], brick_d)
c.rect(252, 191, 257, 325, brick_d)
for y in (210, 236, 262): c.rect(246, y, 249, y + 6, K)
c.rect(235, 166, 261, 190, WH, outline=K)
for x in (239, 246, 253): c.rect(x, 173, x + 4, 188, K); c.chord((x, 170, x + 4, 177), 180, 360, K)
c.line([(235, 170), (261, 170)], K); c.rect(233, 163, 263, 166, WH, outline=K)
c.rect(240, 152, 256, 163, WH, outline=K); c.rect(246, 155, 250, 161, K)
c.poly([(238, 152), (258, 152), (248, 116)], G, outline=K); c.poly([(248, 152), (258, 152), (248, 116)], mix(G, K, .45)); c.line([(238, 152), (248, 116), (258, 152)], K)
c.circ(248, 114, 2, Y, outline=K); figure(c, 248, 112, 9, Y, arm=1); c.line([(244, 106), (241, 101)], Y)   # the angel
# the church: nave and transept roofs, drum, dome
c.rect(96, 262, 204, 326, brick, outline=K)                              # body behind the facade
c.poly([(88, 262), (212, 262), (196, 244), (104, 244)], hatch(K, R, 3, 0, 1), outline=K)
for s in (-1, 1):                                                         # twin bell turrets
    x = 150 + s * 43
    c.rect(x - 4, 214, x + 4, 246, WH, outline=K); c.rect(x - 2, 220, x + 2, 230, K); c.chord((x - 4, 206, x + 4, 222), 180, 360, lead); c.arc((x - 4, 206, x + 4, 222), 180, 360, K)
    c.line([(x, 206), (x, 200)], K)
c.rect(124, 212, 176, 236, WH, outline=K); c.line([(124, 216), (176, 216)], K); c.line([(124, 232), (176, 232)], K)   # drum
for x in range(129, 174, 9): c.rect(x, 219, x + 4, 230, K); c.chord((x, 216, x + 4, 222), 180, 360, K)
c.rect(122, 234, 178, 246, brick, outline=K)
c.chord((122, 160, 178, 264), 180, 360, lead); c.arc((122, 160, 178, 264), 180, 360, K)
c.chord((150, 160, 178, 264), 270, 360, mix(B, K, .35))                   # shaded east side of the dome
for k in (-20, -11, 0, 11, 20): c.arc((150 - abs(k) - 0.1, 160, 150 + abs(k) + 0.1, 264), 180 if k <= 0 else 270, 270 if k < 0 else 360, K) if k else c.line([(150, 160), (150, 212)], K)
c.arc((124, 162, 150, 262), 190, 262, WH)                                 # last light on the lead
c.rect(145, 146, 155, 161, WH, outline=K); c.rect(148, 149, 152, 158, K)
c.chord((144, 138, 156, 152), 180, 360, lead); c.arc((144, 138, 156, 152), 180, 360, K)
c.circ(150, 135, 2, Y, outline=K); c.line([(150, 133), (150, 122)], K); c.line([(147, 126), (153, 126)], K)
# the facade: two interlocked temple fronts in Istrian stone
c.poly([(88, 326), (88, 290), (120, 272), (180, 272), (212, 290), (212, 326)], pink, outline=K)     # low wide front
c.poly([(84, 291), (120, 271), (120, 276), (92, 291)], WH, outline=K); c.poly([(216, 291), (180, 271), (180, 276), (208, 291)], WH, outline=K)
c.rect(86, 290, 214, 295, WH, outline=K)
for s in (-1, 1):
    for v in (60, 46, 32):
        x = 150 + s * v; c.rect(x - 2, 296, x + 2, 322, WH, outline=K)   # small-order pilasters
    x = 150 + s * 46
    c.rect(x - 5, 300, x + 5, 320, shadow, outline=K); c.rect(x - 4, 306, x + 4, 320, WH, outline=K); c.poly([(x - 4, 306), (x, 302), (x + 4, 306)], WH, outline=K)   # tombs of the doges
    figure(c, 150 + s * 64, 290, 11, WH); figure(c, 150 + s * 64, 290, 11, None)
    c.circ(150 + s * 64, 280, 1.5, WH, outline=K)
c.rect(118, 244, 182, 326, WH, outline=K)                                 # tall centre
c.rect(120, 252, 180, 302, pink)
c.rect(116, 244, 184, 252, WH, outline=K); c.line([(116, 248), (184, 248)], K)
c.poly([(113, 244), (150, 222), (187, 244)], WH, outline=K); c.poly([(123, 242), (150, 226), (177, 242)], shadow, outline=K)
c.circ(150, 236, 3, WH, outline=K)
for i, x in enumerate((123, 140, 160, 177)):                              # giant order on high pedestals
    c.rect(x - 3, 256, x + 3, 300, WH, outline=K); c.line([(x + 1, 258), (x + 1, 298)], shadow[0, 0] if False else mix(WH, B, .5))
    c.rect(x - 4, 252, x + 4, 256, Y, outline=K); c.rect(x - 5, 300, x + 5, 322, WH, outline=K); c.rect(x - 3, 304, x + 3, 318, None, outline=shadow)
for x in (131.5, 168.5):                                                  # niches with saints
    c.rect(x - 4, 272, x + 4, 296, mix(B, K, .4), outline=K); c.chord((x - 4, 267, x + 4, 277), 180, 360, mix(B, K, .4)); figure(c, x, 296, 16, WH)
    c.rect(x - 4, 258, x + 4, 264, shadow, outline=K)
c.rect(144, 290, 156, 326, K); c.chord((144, 282, 156, 298), 180, 360, K)   # the door, a lamp inside
c.rect(146, 302, 154, 326, mix(K, Y, .5)); c.rect(149, 306, 151, 326, Y)
c.rect(144, 260, 156, 274, shadow, outline=K); c.line([(146, 264), (154, 264)], K); c.line([(146, 268), (154, 268)], K)   # inscription
for (x, y, a) in [(150, 222, 0), (114, 244, -1), (186, 244, 1)]:
    figure(c, x, y, 13, WH, arm=a); c.circ(x, y - 11, 2, WH, outline=K); c.line([(x - 3, y - 9), (x - 3, y)], K); c.line([(x + 3, y - 9), (x + 3, y)], K)
# quay, steps, the two little lighthouses, lamps, moored boats
c.rect(0, 324, W, HZ, WH); c.line([(0, 324), (W, 324)], K); c.line([(0, HZ), (W, HZ)], K)
for x in range(0, W, 6): c.a[327, x] = K
c.poly([(128, 324), (172, 324), (178, HZ), (122, HZ)], WH, outline=K); c.line([(125, 327), (175, 327)], K)
for x in (22, 372):
    c.rect(x - 4, 292, x + 4, 324, WH, outline=K); c.rect(x - 6, 288, x + 6, 292, WH, outline=K)
    c.rect(x - 3, 280, x + 3, 288, Y, outline=K); c.poly([(x - 4, 280), (x, 274), (x + 4, 280)], G, outline=K)
    for y in (298, 308): c.rect(x - 1, y, x + 1, y + 4, K)
    for k in range(1, 4): c.circ(x, 284, 3 + k * 3, None, outline=mix(c.a.copy(), Y, .5))
for x in range(46, 366, 23):
    if abs(x - 150) > 30: c.line([(x, 324), (x, 313)], K); c.rect(x - 1, 310, x + 1, 313, Y); c.a[309, x] = WH
for (x, m) in [(104, 30), (196, 24), (290, 34), (318, 22)]:
    c.poly([(x - 12, 325), (x + 12, 325), (x + 9, 331), (x - 9, 331)], K); c.line([(x, 325), (x, 325 - m)], K); c.line([(x, 325 - m), (x + 9, 323)], K)
# ---- the water: the scene above, mirrored, compressed, and broken into ripples
up = c.a.copy()
dep = np.clip((YY - HZ) / float(H - HZ), 0, 1)
sy = np.clip((HZ - 1 - (YY - HZ) * .82).astype(int), 0, HZ - 1)
sx = np.clip((XX + np.round(np.sin(YY * 1.1 + XX * .05) * (1 + 5 * dep) + np.sin(YY * .37) * 3 * dep)).astype(int), 0, W - 1)
ref = up[sy, sx]
water = mix(ref, mix(B, K, .25), .30 + .35 * dep)
# ripple bands: every few rows a line of pure blue/black cuts the reflection
band = (np.sin(YY * (2.2 - 1.4 * dep) + np.sin(XX * .045 + YY * .3) * 1.8) > .55 + .25 * (1 - dep))
water = np.where(band, mix(B, K, .45 * dep + .1), water)
c.a[YY >= HZ] = water[YY >= HZ]
for _ in range(520):                                                      # glints
    y = random.randint(HZ + 2, H - 1); x = random.randrange(W - 12); L = random.randint(2, 4 + int(8 * (y - HZ) / 270))
    src = up[max(0, int(HZ - 1 - (y - HZ) * .82)), x]
    if src in (Y, WH, R): c.a[y, x:x + L] = src if random.random() < .8 else WH
for x in (22, 372):                                                       # lighthouse lamps trail across the water
    for y in range(HZ + 2, HZ + 150, 2):
        w = 1 + (y - HZ) // 28; xx = x + int(2 * math.sin(y * .8))
        if random.random() < .8: c.a[y, xx - w:xx + w + 1] = Y
# ---- foreground: bricole and a gondola
def palo(x, y0, w, stripe=True, lean=0):
    for y in range(y0, H):
        xo = int(x + lean * (H - y))
        k = ((y + xo) // 7) % 2 if stripe else 0
        c.a[y, xo:xo + w] = (R if k else WH) if stripe else mix(K, R, .25)[y, xo:xo + w]
        c.a[y, xo] = K; c.a[y, xo + w - 1] = K
    xo = int(x + lean * (H - y0)); c.rect(xo - 1, y0 - 5, xo + w, y0, Y if stripe else K, outline=K)
palo(40, 430, 9, False, .06); palo(54, 410, 10, False, 0); palo(68, 446, 9, False, -.07)
c.rect(40, 500, 86, 506, K); c.rect(42, 520, 84, 524, K)
c.rect(55, 392, 63, 404, Y, outline=K); c.poly([(53, 392), (59, 385), (65, 392)], K); c.line([(59, 404), (59, 410)], K)      # lantern on the bricola
for k in (1, 2): c.circ(59, 398, 6 + 5 * k, None, outline=mix(c.a.copy(), Y, .4))
palo(350, 468, 8, True, 0); palo(376, 440, 9, True, 0)
c.poly([(376, 430), (383, 426), (390, 431), (384, 433)], WH, outline=K); c.line([(390, 430), (394, 431)], Y); c.line([(381, 433), (381, 439)], K)   # gull
GX, GY = 200, 520
hull = [(GX - 112, GY - 22), (GX - 96, GY - 6), (GX - 60, GY + 2), (GX + 50, GY + 3), (GX + 92, GY - 5), (GX + 116, GY - 26),
        (GX + 110, GY - 8), (GX + 86, GY + 8), (GX + 40, GY + 13), (GX - 60, GY + 12), (GX - 100, GY + 4)]
c.poly(hull, K)
c.poly([(GX - 112, GY - 22), (GX - 118, GY - 34), (GX - 110, GY - 36), (GX - 106, GY - 24)], K)     # the ferro
for k in range(5): c.line([(GX - 110, GY - 33 + k * 3), (GX - 104, GY - 33 + k * 3)], WH)
c.line([(GX - 60, GY + 3), (GX + 50, GY + 4)], mix(K, Y, .5)); c.line([(GX - 96, GY - 5), (GX - 60, GY + 3)], mix(K, Y, .5))
c.rect(GX - 30, GY - 10, GX + 8, GY + 2, K); c.rect(GX - 28, GY - 8, GX + 6, GY - 3, R)                # the seat, red cushions
c.circ(GX - 12, GY - 18, 5, K); c.poly([(GX - 20, GY - 13), (GX - 4, GY - 13), (GX - 2, GY), (GX - 22, GY)], K)   # passenger
c.rect(GX - 19, GY - 23, GX - 5, GY - 21, K)
gx = GX + 72                                                                                         # gondolier
c.circ(gx, GY - 56, 5, K); c.rect(gx - 8, GY - 61, gx + 8, GY - 59, K); c.line([(gx - 8, GY - 60), (gx + 8, GY - 60)], R)
c.poly([(gx - 7, GY - 50), (gx + 7, GY - 50), (gx + 5, GY - 26), (gx - 5, GY - 26)], WH, outline=K)
for y in range(GY - 47, GY - 27, 4): c.line([(gx - 6, y), (gx + 6, y)], K)                           # striped shirt
c.poly([(gx - 5, GY - 26), (gx + 5, GY - 26), (gx + 9, GY - 6), (gx + 3, GY - 6), (gx, GY - 20), (gx - 3, GY - 6), (gx - 9, GY - 6)], K)
c.line([(gx - 6, GY - 46), (gx - 18, GY - 34)], K, 3); c.line([(gx + 6, GY - 46), (gx - 8, GY - 30)], K, 3)
c.line([(gx - 40, GY - 62), (gx + 34, GY + 30)], K, 2)                                               # the oar
c.line([(gx + 8, GY - 8), (gx + 8, GY - 20)], K, 2)                                                  # forcola
c.rect(GX - 90, GY - 22, GX - 86, GY - 12, Y, outline=K); c.line([(GX - 88, GY - 12), (GX - 88, GY - 6)], K)   # bow lamp
for k in (1, 2): c.circ(GX - 88, GY - 17, 4 + 4 * k, None, outline=mix(c.a.copy(), Y, .45))
for i in range(7):                                                                                   # wake and shadow
    y = GY + 16 + i * 4; L = 100 - i * 9
    c.line([(GX - L + i * 6, y), (GX + L - 30 + i * 3, y)], hatch(K, B, 6 + i, 1, 0, 4 + i // 2, i * 3))
for (x0, x1, y) in [(GX + 96, GX + 150, GY + 22), (GX + 108, GX + 170, GY + 30), (GX + 96, GX + 132, GY + 38), (GX - 150, GX - 112, GY + 10)]:
    c.line([(x0, y), (x1, y)], WH)
c.save()

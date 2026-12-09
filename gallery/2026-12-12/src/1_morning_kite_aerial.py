"""Morning: Signal Hill, 12 December 1901 — a kite holds the aerial up over a winter headland."""
import math, random
from common import *
random.seed(1901)
ICE = mix(B, WH, 0.6); GREY = mix(K, WH, 0.55); BR = mix(R, K, 0.6); BUFF = mix(Y, WH, 0.5); OL = mix(Y, K, 0.45)
DB = mix(B, K, 0.45); OR = mix(Y, R, 0.45); PALE = mix(B, WH, 0.82)
c = C(WH)
# ---- sky: wind-combed cloud, a low sun with a halo and sun dogs
for bank in range(13):                                         # cloud banks, combed by the wind
    bx, by = random.uniform(-40, 380), 18 + bank * 21 + random.uniform(-6, 6); bw, bh = random.uniform(120, 260), random.uniform(9, 20)
    for i in range(60):
        u = random.uniform(-1, 1); v = random.uniform(-1, 1) ** 3
        if u * u + v * v > 1: continue
        x = bx + u * bw * 0.5; y = by + v * bh; L = random.uniform(20, 70) * (1 - abs(u) * 0.5)
        col = random.choice([B, B, ICE, DB if v > 0.3 else ICE])
        c.line([(x + L * t, y - 4 * t + 2.2 * math.sin(t * 5 + x)) for t in [i / 8 for i in range(9)]], col, 0.55 if col != ICE else 1.1)
SX, SY = 66, 96
c.glow(SX, SY, 70, Y, 0.5)
for r, col, w in ((52, Y, 1.0), (54, mix(R, WH, 0.5), 0.7)): c.arc(SX, SY, r, 0, 2 * math.pi, col, w, n=80)
c.circ(SX, SY, 13, Y); c.circ(SX, SY, 10, mix(Y, WH, 0.6))
for s in (-1, 1): c.glow(SX + s * 53, SY, 9, mix(Y, R, 0.3), 0.9)
# ---- far shore across the Narrows, with its lighthouse; then the sea
HZ = 292
far = [(232, HZ), (262, 281), (300, 272), (338, 262), (372, 266), (400, 258), (400, HZ)]
c.poly(far, ICE, DB, 0.5)
for i in range(26):
    x = 240 + i * 6.2; c.line([(x, HZ - 1), (x + 5, HZ - 5 - 14 * (i / 26))], DB, 0.5)
c.rect(383, 247, 387, 262, WH, K, 0.5); c.poly([(382, 247), (385, 241), (388, 247)], R); c.circ(385, 245, 1.1, Y)
c.rect(-5, HZ, 400, 540, B)
for _ in range(330):                                           # swell, whitecaps
    y = random.uniform(HZ + 2, 510); x = random.uniform(196, 404); f = (y - HZ) / 220
    L = 3 + 15 * f
    c.line([(x, y), (x + L * 0.5, y - 0.8 - 1.5 * f), (x + L, y)], random.choice([WH, ICE, ICE, DB, DB]), 0.5 + 0.7 * f)
for _ in range(26):                                            # pan ice drifting in
    x, y = random.uniform(215, 400), random.uniform(HZ + 14, 500); f = (y - HZ) / 220; w = 4 + 15 * f * random.uniform(0.5, 1.3)
    pts = [(x + w * math.cos(a) * random.uniform(0.7, 1.1), y + w * 0.3 * math.sin(a) * random.uniform(0.7, 1.1)) for a in [i * 0.9 for i in range(7)]]
    c.poly([(px, py + 1.5 + 2 * f) for px, py in pts], DB); c.poly(pts, WH, ICE, 0.4)
def steamer(x, y, s):
    c.poly([(x - 20 * s, y - 4 * s), (x + 22 * s, y - 4 * s), (x + 17 * s, y), (x - 17 * s, y)], K)
    c.rect(x - 8 * s, y - 8 * s, x + 6 * s, y - 4 * s, WH, K, 0.4); c.rect(x - 3 * s, y - 15 * s, x + 1 * s, y - 8 * s, R, K, 0.4)
    c.rect(x - 3 * s, y - 15 * s, x + 1 * s, y - 13 * s, K)
    for mx in (-15, 14): c.line([(x + mx * s, y - 4 * s), (x + mx * s, y - 19 * s)], K, 0.6)
    for i in range(34):
        t = i / 33; c.circ(x - 1 * s + 46 * s * t + random.gauss(0, 1 + 3 * t), y - 17 * s - 9 * s * t ** 0.6 + random.gauss(0, 1 + 2 * t), 1.2 + 2.4 * t, random.choice([K, K, ICE, WH]))
    c.line([(x - 22 * s, y + 1), (x + 20 * s, y + 1)], WH, 0.7)
steamer(322, 317, 0.9)
sx, sy = 252, 302                                              # a banker under sail
c.poly([(sx - 8, sy), (sx + 9, sy), (sx + 6, sy + 3), (sx - 6, sy + 3)], K)
c.poly([(sx - 5, sy - 1), (sx - 5, sy - 15), (sx + 2, sy - 1)], WH, K, 0.4); c.poly([(sx + 3, sy - 1), (sx + 3, sy - 12), (sx + 9, sy - 1)], BUFF, K, 0.4)
# ---- the hill: rock first, then its snow
rock = [(-5, 262), (30, 252), (70, 262), (110, 288), (150, 295), (236, 312), (300, 356), (352, 430), (384, 486), (400, 500), (400, 600), (-5, 600)]
c.poly(rock, K)
for i in range(260):                                           # strata in the cliff
    t = random.random(); x = 205 + 195 * t; y = 312 + 190 * t + random.uniform(-4, 50)
    L = random.uniform(8, 30); c.line([(x, y), (x + L, y + L * 0.38 + random.uniform(-2, 2))], random.choice([WH, BR, BR, ICE, OR, B]), random.choice([0.6, 0.9, 1.3]))
snow = [(-5, 264), (30, 254), (70, 264), (110, 290), (148, 297), (220, 322), (262, 362), (286, 398), (300, 440), (330, 492), (352, 520), (376, 548), (400, 566), (400, 600), (-5, 600)]
c.poly(snow, WH)
for i in range(11):                                            # icicles & snow lips on the rim
    t = i / 10; x, y = 222 + 150 * t, 326 + 212 * t ** 1.1
    c.poly([(x - 3, y), (x + 4, y + 2), (x + 1.5, y + 9 + 5 * (i % 3))], ICE, WH, 0.4)
for _ in range(620):                                           # drift lines, blue in the hollows
    x, y = random.uniform(-10, 380), random.uniform(300, 600)
    if y < 300 + max(0, x - 140) * 1.05 + 12: continue
    L = random.uniform(8, 44); k = random.uniform(0.08, 0.3)
    c.line([(x + L * t, y + L * k * t - 3 * math.sin(math.pi * t)) for t in [i / 6 for i in range(7)]], random.choice([ICE, B, B, mix(B, WH, 0.35)]), random.choice([0.5, 0.5, 0.9]))
# ---- the old hospital on the hill, one room lit
def house(x0, x1, yb, ye, yr):
    c.poly([(x0 - 5, ye), (x0 + 16, yr), (x1 - 16, yr), (x1 + 5, ye)], BR, K, 0.7)
    c.poly([(x0 - 5, ye - 1), (x0 + 15, yr), (x1 - 40, yr), (x1 - 70, ye - 9), (x0 + 30, ye - 5)], WH)        # snow on the roof
    c.rect(x0, ye, x1, yb, BUFF, K, 0.7)
    for y in [ye + 3 + i * 3.4 for i in range(int((yb - ye) / 3.4))]: c.line([(x0 + 1, y), (x1 - 1, y)], mix(BUFF, K, 0.3), 0.4)
    n = 7
    for row, wy in enumerate((ye + 8, ye + 31)):
        for i in range(n):
            wx = x0 + 10 + i * (x1 - x0 - 30) / (n - 1)
            if row == 1 and i == 3:                                # the door
                c.rect(wx - 1, wy - 2, wx + 11, yb, BR, K, 0.5); c.circ(wx + 8, wy + 10, 0.8, Y); continue
            lit = (row == 1 and i >= 5)
            c.rect(wx, wy, wx + 10, wy + 15, Y if lit else DB, K, 0.6)
            c.line([(wx + 5, wy), (wx + 5, wy + 15)], WH if not lit else BR, 0.6); c.line([(wx, wy + 7.5), (wx + 10, wy + 7.5)], WH if not lit else BR, 0.6)
            c.line([(wx - 1, wy + 16), (wx + 11, wy + 16)], WH, 1.2)
    for cx in (x0 + 34, x1 - 40):
        c.rect(cx, yr - 13, cx + 9, yr + 3, R, K, 0.5); c.rect(cx - 1, yr - 15, cx + 10, yr - 12, WH, K, 0.4)
        for i in range(50):
            t = i / 49; c.circ(cx + 5 + 62 * t + random.gauss(0, 1 + 4 * t), yr - 18 - 26 * t ** 0.55 + random.gauss(0, 1 + 3 * t), 1.6 + 4 * t, random.choice([B, ICE, ICE, WH, WH]), B if i % 3 == 0 else None, 0.4)
# Cabot Tower on the knoll, and the signal mast with its flags
c.rect(22, 206, 58, 258, mix(BUFF, K, 0.25), K, 0.7); c.poly([(14, 258), (22, 232), (22, 258)], mix(BUFF, K, 0.4), K, 0.5)
for y in range(210, 258, 6):
    for x in range(22 + (y // 6 % 2) * 5, 58, 10): c.line([(x, y), (x, y + 6)], K, 0.35)
    c.line([(22, y), (58, y)], K, 0.35)
for x in range(22, 58, 8): c.rect(x, 201, x + 4.5, 207, mix(BUFF, K, 0.25), K, 0.5)
c.rect(48, 186, 62, 258, mix(BUFF, K, 0.15), K, 0.7)
for x in (48, 53.5, 59): c.rect(x, 181, x + 3, 187, mix(BUFF, K, 0.15), K, 0.5)
for wx, wy in ((30, 218), (40, 236), (53, 200), (53, 224)): c.rect(wx, wy, wx + 4, wy + 9, K)
c.poly([(18, 262), (40, 255), (66, 262)], WH)
c.line([(92, 290), (92, 196)], K, 1.4); c.line([(76, 222), (108, 214)], K, 1.0)
c.line([(92, 196), (70, 284)], K, 0.4); c.line([(92, 196), (116, 290)], K, 0.4)
for (fx, fy, col, col2) in ((78, 224, R, WH), (78, 238, Y, K), (105, 216, B, WH), (105, 230, R, Y)):
    c.poly([(fx, fy), (fx + 11, fy + 2), (fx + 10, fy + 11), (fx - 1, fy + 9)], col, K, 0.5); c.rect(fx + 3, fy + 3.5, fx + 7, fy + 7.5, col2)
house(22, 196, 392, 334, 306)
c.glow(182, 382, 26, Y, 0.45)
c.poly([(15, 392), (60, 388), (140, 392), (205, 390), (212, 398), (10, 400)], WH)                             # snow banked on the wall
# ---- pole, lead-in, kite and its wire
PX, PT = 226, 292
c.line([(PX, 410), (PX, PT)], K, 2.0); c.line([(PX - 7, PT + 8), (PX + 7, PT + 8)], K, 1.4)
for dx in (-6, 6): c.rect(PX + dx - 1.2, PT + 3, PX + dx + 1.2, PT + 8, WH, K, 0.4)
c.line([(PX, PT + 30), (PX - 14, 410)], K, 0.7); c.line([(PX, PT + 30), (PX + 12, 412)], K, 0.7)
c.line([(PX - 6, PT + 4), (212, 340), (196, 372)], K, 0.7)                                                     # lead-in to the lit room
KX, KY = 316, 74
wire = [(PX + 6 + (KX - PX - 6) * t + 34 * math.sin(math.pi * t) * (1 - t) , PT + 4 + (KY + 34 - PT - 4) * t ** 1.5) for t in [i / 60 for i in range(61)]]
c.line(wire, K, 0.8)
for i in (20, 26, 32):                                                                                          # the motif: three dots coming down the wire
    c.circ(wire[i][0], wire[i][1], 3.0, K); c.circ(wire[i][0], wire[i][1], 2.1, R)
def kite(x, y, r, tilt):
    P = [(x + r * math.cos(tilt + i * math.pi / 3), y + r * 0.92 * math.sin(tilt + i * math.pi / 3)) for i in range(6)]
    for i in range(6):
        c.poly([(x, y), P[i], P[(i + 1) % 6]], (BUFF, WH, mix(Y, R, 0.25))[i % 3], K, 0.6)
        m = ((P[i][0] + P[(i + 1) % 6][0]) / 2, (P[i][1] + P[(i + 1) % 6][1]) / 2)
        for u in (0.35, 0.6, 0.82): c.line([(x + (P[i][0] - x) * u, y + (P[i][1] - y) * u), (x + (P[(i + 1) % 6][0] - x) * u, y + (P[(i + 1) % 6][1] - y) * u)], mix(K, BUFF, 0.5), 0.35)
    for i in range(3): c.line([P[i], P[i + 3]], BR, 1.2)
    c.line([P[i] for i in range(6)] + [P[0]], K, 1.0)
    for i in (1, 2, 4): c.line([P[i], wire[-1]], K, 0.5)                                                         # bridle
    c.circ(x, y, 2, K)
kite(KX, KY, 44, 0.35)
c.taper([(KX - 30, KY + 30), (KX - 46, KY + 50), (KX - 40, KY + 70), (KX - 58, KY + 88), (KX - 52, KY + 104)], 2.2, 0.8, R)             # streamer
# ---- the men on the hill
def man(x, y, h, lean=0.0, arm=None, hat=K, coat=K):
    c.taper([(x - h * 0.09, y), (x - h * 0.05 + lean * h * 0.2, y - h * 0.45)], h * 0.11, h * 0.13, K)
    c.taper([(x + h * 0.12, y), (x + h * 0.05 + lean * h * 0.2, y - h * 0.45)], h * 0.11, h * 0.13, K)
    bx = x + lean * h * 0.3
    c.poly([(bx - h * 0.17, y - h * 0.36), (bx + h * 0.17, y - h * 0.36), (bx + h * 0.14 + lean * h * 0.1, y - h * 0.82), (bx - h * 0.14 + lean * h * 0.1, y - h * 0.82)], coat, K, 0.5)
    hx, hy = bx + lean * h * 0.16, y - h * 0.91
    c.circ(hx, hy, h * 0.085, mix(R, WH, 0.6), K, 0.4); c.ell(hx, hy - h * 0.07, h * 0.11, h * 0.05, 0, hat); c.rect(hx - h * 0.07, hy - h * 0.16, hx + h * 0.07, hy - h * 0.06, hat)
    if arm: c.taper([(bx + lean * h * 0.1, y - h * 0.76), arm], h * 0.09, h * 0.07, coat); c.circ(arm[0], arm[1], h * 0.04, mix(R, WH, 0.6))
    c.line([(bx - h * 0.1, y - h * 0.74), (bx + h * 0.1, y - h * 0.7)], R if coat == K else K, h * 0.05)             # scarf
man(246, 446, 62, -0.25, (241, 392)); man(282, 456, 58, 0.1, (262, 404), coat=BR)
c.line([(PX + 6, PT + 4), (241, 392), (262, 404), (310, 448)], K, 0.6)                                           # the handling line
c.rect(302, 444, 322, 464, BR, K, 0.6); c.circ(312, 454, 7.5, BUFF, K, 0.7); c.circ(312, 454, 4, BR, K, 0.5); c.line([(312, 454), (322, 444)], K, 1.0)     # reel
man(152, 416, 46, 0.0, (160, 376), coat=DB)                                                                     # one at the door, watching
for i in range(26):                                                                                             # footprints
    t = i / 25; x = 70 + 170 * t + 16 * math.sin(t * 7); y = 590 - 170 * t ** 0.8
    c.ell(x + (3 if i % 2 else -3), y, 2.4 - t, 1.2 - 0.4 * t, 0.4, mix(B, WH, 0.3))
# ---- foreground: rocks, dead grass, a fence running down the slope
for x, y, w in ((40, 528, 34), (128, 574, 50), (300, 566, 30), (206, 506, 20), (6, 596, 40), (256, 598, 36), (352, 596, 26)):
    n = 9; top = [(x - w + 2 * w * i / (n - 1), y - w * (0.25 + 0.5 * math.sin(math.pi * i / (n - 1)) ** 0.7) * random.uniform(0.8, 1.15)) for i in range(n)]
    c.poly([(x - w * 1.08, y + 3)] + top + [(x + w * 1.08, y + 3)], K)
    c.poly([top[4]] + top[5:] + [(x + w * 1.05, y + 2), (x + w * 0.2, y + 2)], DB)                               # shadowed face
    for j in range(16):
        u = random.uniform(-0.9, 0.9); c.line([(x + u * w, y), (x + u * w + random.uniform(-4, 4), y - w * random.uniform(0.15, 0.5))], random.choice([WH, ICE, BR, OR]), 0.5)
    c.poly([(px, py - 1) for px, py in top] + [(px, py + w * 0.13 + 2 * math.sin(px)) for px, py in reversed(top)], WH)   # snow cap
    c.line([(x - w * 1.3, y + 4), (x + w * 1.5, y + 5)], B, 0.6)
for _ in range(330):
    x = random.choice([random.gauss(70, 30), random.gauss(190, 40), random.gauss(330, 26)]); y = random.uniform(480, 604)
    if y < 300 + max(0, x - 140) * 1.05 + 40: continue
    h = random.uniform(10, 34); b = random.uniform(-0.6, 0.9)
    c.taper([(x + b * h * t * t, y - h * t) for t in [i / 6 for i in range(7)]], 1.1, 0.4, random.choice([OL, OL, BR, OR, K, K]))
for i in range(7):
    t = i / 6; x, y = 20 + 322 * t, 470 + 84 * t ** 1.4; h = 24 + 16 * t
    c.line([(x, y), (x + 2, y - h)], K, 1.6 + 1.2 * t); c.poly([(x - 1.5, y - h), (x + 5, y - h), (x + 2, y - h - 4)], WH, K, 0.4)
    if i < 6:
        t2 = (i + 1) / 6; x2, y2 = 20 + 322 * t2, 470 + 84 * t2 ** 1.4; h2 = 24 + 16 * t2
        for f in (0.35, 0.8): c.line([(x + 2 * f, y - h * f), ((x + x2) / 2, (y - h * f + y2 - h2 * f) / 2 + 3), (x2 + 2 * f, y2 - h2 * f)], K, 0.5)
def gull(x, y, s, a=0.0):
    c.line([(x - s, y - s * 0.25 + a), (x - s * 0.45, y - s * 0.5), (x, y), (x + s * 0.5, y - s * 0.55), (x + s, y - s * 0.2 - a)], K, max(0.6, s * 0.12))
    if s > 8: c.ell(x, y + 1, s * 0.3, s * 0.13, 0, WH, K, 0.5)
for x, y, s in ((150, 150, 15), (196, 196, 9), (260, 236, 7), (176, 252, 6), (30, 130, 8), (120, 216, 5), (232, 120, 6), (372, 196, 9), (344, 226, 5), (96, 258, 4), (30, 200, 6)):
    gull(x, y, s, random.uniform(-2, 2))
c.save()

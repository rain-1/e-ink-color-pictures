"""Evening: the square under the clock tower at blue hour — windows lit, stalls open, the town beginning to gather."""
import math, random
from common import *
rnd = random.Random(1740)
OR = mix(Y, R, 0.5); IND = mix(B, K, 0.55); DB = mix(B, K, 0.3); ICE = mix(B, WH, 0.6); PALE = mix(B, WH, 0.82); BR = mix(OR, K, 0.55); DR = mix(R, K, 0.4); DG = mix(G, K, 0.55); CRM = mix(Y, WH, 0.55); PK = mix(R, WH, 0.45)
c = C(vgrad([(0, B), (0.42, B), (0.56, mix(B, WH, 0.35)), (0.62, mix(PK, WH, 0.3)), (0.66, CRM), (1, CRM)]))
# ---- sky: first stars, rooks going home
for _ in range(200):
    y = 300 * rnd.random() ** 1.3; c.circ(rnd.uniform(0, 400), y, rnd.choice([0.4, 0.5, 0.7, 0.9]), rnd.choice([WH, WH, CRM]))
for _ in range(26):
    x, y, s = rnd.gauss(300, 46), rnd.gauss(120, 34), rnd.uniform(0.5, 1.0)
    c.line([(x - 5 * s, y - 2 * s), (x - 2 * s, y - 2.6 * s), (x, y), (x + 2 * s, y - 2.6 * s), (x + 5 * s, y - 2 * s)], K, 0.8)
# ---- houses round the square: gables, snow on the roofs, windows by the dozen
def house(x, w, base, h, wall, style, lit=0.62):
    top = base - h
    c.poly([(x, base), (x + w, base), (x + w, top), (x, top)], wall, K, 0.7)
    gh = w * (0.55 if style != 2 else 0.8)
    if style == 0: g = [(x - 2, top), (x + w / 2, top - gh), (x + w + 2, top)]
    elif style == 1: g = [(x - 2, top), (x + w * 0.2, top - gh * 0.45), (x + w * 0.2, top - gh * 0.75), (x + w * 0.4, top - gh * 0.75), (x + w * 0.4, top - gh), (x + w * 0.6, top - gh), (x + w * 0.6, top - gh * 0.75), (x + w * 0.8, top - gh * 0.75), (x + w * 0.8, top - gh * 0.45), (x + w + 2, top)]
    else: g = [(x - 2, top)] + [(x + w / 2 - (w / 2 + 2) * math.cos(t) ** 3 * (1 if math.cos(t) > 0 else -1) * -1 * 0 - (w / 2 + 2) * math.cos(t), top - gh * math.sin(t) ** 0.7) for t in [math.pi * i / 16 for i in range(17)]] + [(x + w + 2, top)]
    c.poly(g, wall, K, 0.7)
    c.line(g[:len(g) // 2 + 1], WH, 2.2); c.line(g, K, 0.5)                              # snow on the weather side
    c.circ(x + w / 2, top - gh * 0.45, 3.2, Y if rnd.random() < 0.6 else IND, K, 0.5)   # attic light
    cols = max(2, int(w // 13)); rows = int(h // 19)
    for r in range(rows):
        for q in range(cols):
            wx = x + (q + 0.5) * w / cols; wy = top + 8 + r * 19
            if r == rows - 1: continue
            on = rnd.random() < lit
            c.poly([(wx - 3.6, wy), (wx + 3.6, wy), (wx + 3.6, wy + 11), (wx - 3.6, wy + 11)], (Y if rnd.random() < 0.8 else OR) if on else IND, K, 0.5)
            c.line([(wx, wy), (wx, wy + 11)], K, 0.4); c.line([(wx - 3.6, wy + 5), (wx + 3.6, wy + 5)], K, 0.4)
            c.line([(wx - 4.6, wy + 11.6), (wx + 4.6, wy + 11.6)], WH, 1.0)             # snowy sill
            if on and rnd.random() < 0.18: c.poly([(wx - 2, wy + 11), (wx - 2, wy + 6), (wx + 0.5, wy + 5), (wx + 0.5, wy + 11)], K)   # someone at the window
    sy = base - 17                                                                         # shop front
    c.poly([(x + 3, base), (x + w - 3, base), (x + w - 3, sy), (x + 3, sy)], Y, K, 0.6)
    for q in range(1, cols): c.line([(x + 3 + q * (w - 6) / cols, sy), (x + 3 + q * (w - 6) / cols, base)], K, 0.5)
    aw = rnd.choice([R, G, WH, B])
    c.poly([(x + 1, sy), (x + w - 1, sy), (x + w + 2, sy + 6), (x - 2, sy + 6)], aw, K, 0.5)
    for q in range(0, int(w), 6): c.poly([(x + 1 + q, sy), (x + 4 + q, sy), (x + 3.5 + q, sy + 6), (x - 0.5 + q, sy + 6)], WH if aw != WH else R)
    c.poly([(x + w * 0.7, top - gh * 0.2), (x + w * 0.7 + 5, top - gh * 0.2), (x + w * 0.7 + 5, top - gh * 0.2 - 12), (x + w * 0.7, top - gh * 0.2 - 12)], BR, K, 0.4)   # chimney
    for k in range(5): c.circ(x + w * 0.7 + 3 + k * 1.6 + 2 * math.sin(k), top - gh * 0.2 - 15 - k * 5, 1.6 + k * 0.6, PALE)
WALLS = [mix(R, WH, 0.25), CRM, mix(OR, WH, 0.3), ICE, mix(G, WH, 0.5), PK, mix(BR, WH, 0.35), WH, mix(Y, WH, 0.2)]
x = -8; i = 0
while x < 400:                                        # the far side of the square
    w = rnd.choice([40, 46, 52, 58]); h = rnd.choice([98, 114, 130, 148])
    if not (168 < x + w / 2 < 232): house(x, w, 430, h, WALLS[i % len(WALLS)], i % 3)
    x += w; i += 1
# ---- the clock tower
TX, TW = 200, 62
c.poly([(TX - TW / 2, 430), (TX + TW / 2, 430), (TX + TW / 2 - 4, 150), (TX - TW / 2 + 4, 150)], WH, K, 0.9)
c.poly([(TX + 8, 430), (TX + TW / 2, 430), (TX + TW / 2 - 4, 150), (TX + 8, 150)], ICE)
for y in range(160, 430, 9):                                                              # stone courses
    wdt = TW / 2 - 4 * (430 - y) / 280; c.line([(TX - wdt, y), (TX + wdt, y)], BR, 0.5)
    for q in range(-3, 4): c.line([(TX + q * 9 + (y // 9 % 2) * 4.5, y), (TX + q * 9 + (y // 9 % 2) * 4.5, y + 9)], BR, 0.35)
for s in (-1, 1): c.poly([(TX + s * (TW / 2 - 4), 150), (TX + s * (TW / 2 + 2), 150), (TX + s * (TW / 2 + 5), 430), (TX + s * TW / 2, 430)], CRM if s < 0 else B, K, 0.5)   # buttresses
c.poly([(TX - 14, 430), (TX + 14, 430), (TX + 14, 398)] + [(TX + 14 * math.cos(t), 398 - 14 * math.sin(t)) for t in [math.pi * i / 12 for i in range(13)]], K)  # archway
c.poly([(TX - 10, 430), (TX + 10, 430), (TX + 10, 400)] + [(TX + 10 * math.cos(t), 400 - 10 * math.sin(t)) for t in [math.pi * i / 12 for i in range(13)]], Y)
for wy in (330, 292):
    for s in (-1, 1): c.poly([(TX + s * 12 - 4, wy + 16), (TX + s * 12 + 4, wy + 16), (TX + s * 12 + 4, wy + 4), (TX + s * 12, wy), (TX + s * 12 - 4, wy + 4)], Y if wy == 330 else IND, K, 0.5)
c.poly([(TX - 37, 152), (TX + 37, 152), (TX + 37, 144), (TX - 37, 144)], WH, K, 0.6)       # cornice with snow
CY_ = 214
c.circ(TX, CY_, 31, K); c.circ(TX, CY_, 29, GD := mix(Y, R, 0.2)); c.circ(TX, CY_, 25.5, WH, K, 0.6)                                  # the dial, lit from behind
for k in range(60):
    a = k * math.pi / 30
    if k % 5 == 0: c.line([polar(TX, CY_, 19.5, a), polar(TX, CY_, 24.5, a)], K, 1.6)
    else: c.circ(*polar(TX, CY_, 23.5, a), 0.5, K)
ah, am = (17 + 40 / 60) / 12 * 2 * math.pi - math.pi / 2, 40 / 60 * 2 * math.pi - math.pi / 2   # twenty to six
c.taper([polar(TX, CY_, -4, ah), polar(TX, CY_, 13, ah)], 3.0, 1.6, K); c.taper([polar(TX, CY_, -5, am), polar(TX, CY_, 21, am)], 2.0, 1.0, K); c.circ(TX, CY_, 2.4, R, K, 0.5)
for k in range(24): c.line([polar(TX, CY_, 33, k * 0.2618), polar(TX, CY_, 37 + 3 * (k % 2), k * 0.2618)], Y, 0.6)
for s in (-1, 1):                                                                         # belfry louvres
    c.poly([(TX + s * 12 - 6, 182), (TX + s * 12 + 6, 182), (TX + s * 12 + 6, 164), (TX + s * 12, 158), (TX + s * 12 - 6, 164)], K)
    for y in range(166, 182, 4): c.line([(TX + s * 12 - 5, y), (TX + s * 12 + 5, y)], BR, 0.7)
spire = [(TX - 33, 144), (TX - 20, 110), (TX - 12, 104), (TX - 6, 56), (TX, 22), (TX + 6, 56), (TX + 12, 104), (TX + 20, 110), (TX + 33, 144)]
c.poly(spire, DB, K, 0.8); c.line(spire[:5], WH, 2.4)
for y in range(62, 144, 7):
    wdt = float(np.interp(y, [22, 56, 104, 110, 144], [0, 6, 12, 20, 33])); c.line([(TX - wdt, y), (TX + wdt, y)], IND, 0.5)
    for q in range(int(-wdt // 5), int(wdt // 5) + 1): c.line([(TX + q * 5, y), (TX + q * 5 + 2.5, y + 7)], IND, 0.4)
c.line([(TX, 22), (TX, 6)], K, 1.0); c.poly([(TX, 6), (TX + 12, 9), (TX + 4, 11), (TX + 10, 15), (TX, 13)], Y, K, 0.4)
c.poly([(TX - 5, 128), (TX + 5, 128), (TX + 5, 118), (TX, 113), (TX - 5, 118)], Y, K, 0.5)
# ---- the square: cobble fans in perspective, snow swept to the edges
c.poly([(0, 430), (400, 430), (400, 600), (0, 600)], PALE)
for k in range(22):
    d = 1 / (0.05 + k * 0.05); y = 430 + 150 / d * 1.16
    if y > 606: break
    stp = 110 / d
    for j in range(-12, 13):
        x = 200 + j * stp + (k % 2) * stp / 2
        c.line([(x + stp / 2 * math.cos(t), y - stp * 0.22 * math.sin(t)) for t in [math.pi * i / 8 for i in range(9)]], ICE, 0.5)
        c.line([(x + stp / 4 * math.cos(t), y - stp * 0.11 * math.sin(t)) for t in [math.pi * i / 6 for i in range(7)]], ICE, 0.4)
c.poly([(TX - 10, 430), (TX + 10, 430), (TX + 30, 470), (TX - 30, 470)], mix(Y, WH, 0.35))       # light from the arch
# ---- bunting, the fir with its lights, two stalls, lamps
for x0, y0, x1, y1 in ((0, 300, 170, 262), (230, 262, 400, 296), (0, 372, 170, 320), (230, 320, 400, 368)):
    pts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 22 * math.sin(math.pi * t)) for t in [i / 40 for i in range(41)]]
    c.line(pts, K, 0.5)
    for i in range(1, 40, 2): px, py = pts[i]; c.poly([(px - 3, py), (px + 3, py), (px, py + 7)], [R, Y, WH, G][i // 2 % 4], K, 0.3)
FX, FB = 92, 508
c.poly([(FX - 4, FB), (FX + 4, FB), (FX + 3, FB - 16), (FX - 3, FB - 16)], BR, K, 0.5)
for i in range(11):
    t = i / 10; y = FB - 124 + 112 * t; w = 5 + 40 * t
    c.poly([(FX, y - 12), (FX + w * 0.5, y + 2), (FX + w, y + 9), (FX + w * 0.4, y + 7), (FX, y + 10), (FX - w * 0.4, y + 7), (FX - w, y + 9), (FX - w * 0.5, y + 2)], DG if i % 2 else G, K, 0.4)
    c.line([(FX - w, y + 9), (FX - w * 0.5, y + 2), (FX, y - 12)], WH, 1.3)
    for q in range(int(2 + i * 0.8)): lx = FX - w * 0.8 + 1.6 * w * (q + 0.5) / (2 + i * 0.8); c.circ(lx, y + 5 + 2 * math.sin(q * 2.0), 1.5, [Y, R, WH, Y][(q + i) % 4], K, 0.3)
for k in range(8): c.line([polar(FX, FB - 138, 3, k * 0.785), polar(FX, FB - 138, 8.5 if k % 2 == 0 else 6, k * 0.785)], Y, 1.1)
c.circ(FX, FB - 138, 3, Y, K, 0.4)
def stall(x, y, w, col):
    for s in (0, 1): c.line([(x + s * w, y), (x + s * w, y - 30)], K, 1.2)
    c.poly([(x - 2, y), (x + w + 2, y), (x + w + 2, y - 11), (x - 2, y - 11)], BR, K, 0.6)
    c.poly([(x + 2, y - 11), (x + w - 2, y - 11), (x + w - 2, y - 24), (x + 2, y - 24)], Y)
    for q in range(int(w // 5)): c.circ(x + 5 + q * 5, y - 13.5, 2, rnd.choice([R, OR, G, WH, R]), K, 0.3)
    c.poly([(x - 6, y - 26), (x + w + 6, y - 26), (x + w, y - 40), (x, y - 40)], col, K, 0.6)
    for q in range(0, int(w + 8), 8): c.poly([(x - 6 + q, y - 26), (x - 2 + q, y - 26), (x + 1 + q * (w / (w + 12)), y - 40), (x - 2 + q * (w / (w + 12)), y - 40)], WH)
    c.line([(x, y - 40), (x + w, y - 40)], WH, 2.0)
    c.circ(x + w / 2, y - 22, 2.2, WH, OR, 0.6)
stall(250, 492, 54, R); stall(320, 520, 62, G)
def lamp(x, y, h):
    c.line([(x, y), (x, y - h)], K, 1.6); c.line([(x - 3, y), (x + 3, y)], K, 2.0)
    for k in range(10): c.line([polar(x, y - h - 5, 6, k * 0.628), polar(x, y - h - 5, 11, k * 0.628)], Y, 0.7)
    c.poly([(x - 4, y - h), (x + 4, y - h), (x + 5.5, y - h - 9), (x - 5.5, y - h - 9)], Y, K, 0.6); c.poly([(x - 6.5, y - h - 9), (x + 6.5, y - h - 9), (x, y - h - 14)], WH, K, 0.5)
lamp(158, 478, 50); lamp(238, 462, 44); lamp(30, 540, 70); lamp(384, 470, 46)
# the watchmaker's sign: the day's hourglass, hung out over the pavement
c.line([(330, 366), (362, 366)], K, 1.4); c.line([(352, 366), (352, 372)], K, 0.7); c.poly([(338, 372), (366, 372), (366, 410), (338, 410)], WH, K, 0.9); c.hourglass(352, 391, 26, K, CRM, R)
# ---- people, far to near
COATS = [R, IND, DG, BR, K, DR, mix(B, K, 0.2), OR, K, IND]
def person(x, y, h, coat):
    c.poly([(x - h * 0.17, y), (x + h * 0.17, y), (x + h * 0.14, y - h * 0.72), (x - h * 0.14, y - h * 0.72)], coat, K, 0.4)
    c.line([(x, y), (x, y - h * 0.3)], K, 0.4)
    c.circ(x, y - h * 0.84, h * 0.12, mix(OR, WH, 0.55), K, 0.4)
    hat = rnd.choice([R, WH, Y, G, K, B]); c.poly([(x - h * 0.14, y - h * 0.88), (x + h * 0.14, y - h * 0.88), (x + h * 0.1, y - h * 1.0), (x - h * 0.1, y - h * 1.0)], hat, K, 0.3)
    if h > 16: c.line([(x - h * 0.13, y - h * 0.7), (x + h * 0.13, y - h * 0.7)], rnd.choice([Y, WH, R, G]), h * 0.07)                # scarf
    if rnd.random() < 0.12 and h > 12: c.line([(x + h * 0.2, y - h * 0.6), (x + h * 0.3, y - h * 1.5)], K, 0.4); c.circ(x + h * 0.3, y - h * 1.6, h * 0.16, rnd.choice([R, Y, G]), K, 0.4)   # balloon
ppl = []
for _ in range(210):
    t = rnd.random() ** 0.8; y = 436 + 180 * t; x = rnd.uniform(-10, 410)
    if abs(x - FX) < 30 and 470 < y < 512: continue
    ppl.append((y, x, 9 + 34 * t))
for y, x, h in sorted(ppl): person(x, y, h * rnd.uniform(0.85, 1.1), rnd.choice(COATS))
for _ in range(170): c.circ(rnd.uniform(0, 400), rnd.uniform(0, 600), rnd.choice([0.7, 0.9, 1.2]), WH)      # a little snow
c.save()

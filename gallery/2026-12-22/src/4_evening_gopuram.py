"""Evening: a temple tower at dusk over its tank — nine storeys of painted figures, parakeets going home."""
import math, random
from common import *
random.seed(1729)
OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); DG = mix(G, K, 0.5); DB = mix(B, K, 0.5); PK = mix(R, WH, 0.5)
ICE = mix(B, WH, 0.5); STONE = mix(Y, WH, 0.45); LIT = mix(OR, WH, 0.45); SHADE = mix(B, R, 0.3); DSH = mix(SHADE, K, 0.35)
c = C(vgrad([(0, B), (0.3, B), (0.5, mix(B, PK, 0.5)), (0.66, mix(OR, PK, 0.4)), (0.76, mix(Y, OR, 0.4)), (1, Y)]))
# first stars and a nearly full moon rising
for _ in range(90):
    y = random.uniform(0, 220); c.circ(random.uniform(0, 400), y, random.choice([0.4, 0.5, 0.8]), WH if y < 160 else ICE)
c.circ(338, 300, 21, mix(Y, WH, 0.6)); c.circ(338, 300, 19, WH)
for (dx, dy, r) in ((-6, -6, 5), (4, -8, 4), (7, 0, 5), (-3, 5, 4), (-9, 1, 3)): c.circ(338 + dx, 300 + dy, r, mix(Y, WH, 0.55))
c.poly([(322, 286), (356, 288), (358, 322), (318, 318)], None)
for k in range(9): c.line([(300 + k * 9, 262 + k * 3 % 7), (320 + k * 9, 262 + k * 3 % 7)], mix(PK, WH, 0.3), 0.8)
# far palms and town roofs along the horizon
def palm(x, base, h, lean, col, fr=34, w=3.0):
    pts = [(x + lean * t * t, base - h * t) for t in [i / 16 for i in range(17)]]
    c.taper(pts, w, w * 0.55, col)
    tx, ty = pts[-1]
    for k in range(13):
        a = -math.pi * (k / 12) + random.uniform(-.12, .12); L = fr * random.uniform(0.8, 1.1)
        rib = [(tx + L * t * math.cos(a), ty + L * t * math.sin(a) * 0.8 + L * 0.55 * t * t) for t in [i / 9 for i in range(10)]]
        c.line(rib, col, 0.9)
        for j, (px, py) in enumerate(rib[1:]):
            d = (fr * 0.24) * (1 - j / 10)
            c.line([(px - d * 0.25, py + d), (px, py), (px + d * 0.25, py + d)], col, 0.5)
    for k in range(4): c.circ(tx - 3 + k * 2, ty + 3 + (k % 2) * 2, 2.1, col)
for x in range(0, 400, 13):
    h = random.uniform(8, 22); c.poly([(x, 452), (x, 452 - h), (x + 6, 452 - h - 5), (x + 13, 452 - h), (x + 13, 452)], DB)
    if random.random() < 0.5: c.poly([(x + 3, 452 - h + 4), (x + 6, 452 - h + 4), (x + 6, 452 - h + 8), (x + 3, 452 - h + 8)], Y)
for (x, h, l) in ((22, 150, 14), (58, 110, -10), (372, 170, -18), (318, 96, 8), (392, 120, 6)): palm(x, 452, h, l, DB, 26, 2.4)

# ---- the gopuram: base storey + nine diminishing tiers + barrel roof
CX = 186; y = 452; w = 104
FIG = [R, Y, G, WH, PK, OR, ICE]
def tier(y, w, h, t):
    top = w * 0.93
    c.poly([(CX - w, y), (CX, y), (CX, y - h), (CX - top, y - h)], LIT, K, 0.6)
    c.poly([(CX, y), (CX + w, y), (CX + top, y - h), (CX, y - h)], SHADE, K, 0.6)
    n = max(3, 11 - t)                                            # niches with painted figures
    for i in range(n):
        f = (i + 0.5) / n * 2 - 1; x = CX + f * w * 0.9; nw = w * 0.9 / n * 0.62; nh = h * 0.62; lit = f < 0
        if i == n // 2 and n % 2:                                 # central opening, a lamp inside
            c.poly([(x - nw * 1.3, y - 1), (x - nw * 1.3, y - nh), (x, y - nh - nw * 1.4), (x + nw * 1.3, y - nh), (x + nw * 1.3, y - 1)], K)
            c.circ(x, y - nh * 0.45, max(1.0, nw * 0.5), Y); c.circ(x, y - nh * 0.45, max(0.5, nw * 0.22), WH); continue
        c.poly([(x - nw, y - 1.5), (x - nw, y - nh), (x, y - nh - nw), (x + nw, y - nh), (x + nw, y - 1.5)], BR if lit else DSH, K, 0.35)
        col = random.choice(FIG)
        if not lit: col = mix(col, B, 0.45)
        c.poly([(x - nw * 0.6, y - 2), (x - nw * 0.45, y - nh * 0.62), (x + nw * 0.45, y - nh * 0.62), (x + nw * 0.6, y - 2)], col)
        c.circ(x, y - nh * 0.78, max(0.9, nw * 0.42), mix(Y, WH, 0.3) if lit else ICE)
        c.line([(x - nw, y - 1.5), (x - nw, y - h * 0.9)], K, 0.4)
    # cornice with a row of little horseshoe dormers, and corner pavilions
    ch = h * 0.2
    c.poly([(CX - top - 4, y - h + ch * 0.2), (CX, y - h + ch * 0.2), (CX, y - h - ch), (CX - top - 2, y - h - ch)], STONE, K, 0.5)
    c.poly([(CX, y - h + ch * 0.2), (CX + top + 4, y - h + ch * 0.2), (CX + top + 2, y - h - ch), (CX, y - h - ch)], DSH, K, 0.5)
    for i in range(n + 2):
        x = CX - top + (i + 0.5) * 2 * top / (n + 2)
        c.circ(x, y - h - ch * 0.35, max(1.0, ch * 0.42), R if x < CX else mix(R, B, 0.5), K, 0.3)
    for s in (-1, 1):
        px = CX + s * (top + 1)
        c.poly([(px - 5, y - h - ch), (px + 5, y - h - ch), (px + 4, y - h - ch - 5), (px, y - h - ch - 10), (px - 4, y - h - ch - 5)], G if s < 0 else DG, K, 0.4)
        c.circ(px, y - h - ch - 10.5, 1.4, Y, K, 0.3)
    return y - h - ch, top
# base storey in granite with the great door
bh = 62
c.poly([(CX - w - 8, y), (CX, y), (CX, y - bh), (CX - w - 4, y - bh)], STONE, K, 0.7); c.poly([(CX, y), (CX + w + 8, y), (CX + w + 4, y - bh), (CX, y - bh)], mix(B, WH, 0.25), K, 0.7)
for i in range(13):
    x = CX - w + i * 2 * w / 12
    c.line([(x, y), (x, y - bh)], K, 0.5); c.poly([(x - 2.5, y - bh), (x + 2.5, y - bh), (x + 4, y - bh + 6), (x - 4, y - bh + 6)], BR if x < CX else DB)
for yy in (y - 14, y - 30, y - 46): c.line([(CX - w - 6, yy), (CX + w + 6, yy)], K, 0.4)
c.poly([(CX - 15, y), (CX - 15, y - 44), (CX + 15, y - 44), (CX + 15, y)], K); c.poly([(CX - 11, y), (CX - 11, y - 40), (CX + 11, y - 40), (CX + 11, y)], BR)
c.poly([(CX - 5, y), (CX - 5, y - 30), (CX + 5, y - 30), (CX + 5, y)], Y); c.poly([(CX - 2, y), (CX - 2, y - 24), (CX + 2, y - 24), (CX + 2, y)], WH)
for k in range(6): c.line([(CX - 15 + k * 6, y - 44), (CX - 12 + k * 6, y - 50), (CX - 9 + k * 6, y - 44)], G, 1.0)    # mango-leaf toran
y -= bh; h = 40
for t in range(9):
    y, w = tier(y, w, h, t); h *= 0.9
# barrel roof with its row of kalasams
c.poly([(CX - w, y), (CX - w - 5, y - 10), (CX - w + 2, y - 24), (CX, y - 28), (CX, y)], OR, K, 0.6)
c.poly([(CX, y), (CX, y - 28), (CX + w - 2, y - 24), (CX + w + 5, y - 10), (CX + w, y)], SHADE, K, 0.6)
for s in (-1, 1):
    c.circ(CX + s * (w + 3), y - 11, 7.5, Y if s < 0 else OR, K, 0.5); c.circ(CX + s * (w + 3), y - 11, 4, R if s < 0 else BR, K, 0.4)
for k in range(8): c.line([(CX - w + 3 + k * (2 * w - 6) / 7, y), (CX - w + 4 + k * (2 * w - 8) / 7, y - 25)], K, 0.4)
for k in range(7):
    x = CX - w + 6 + k * (2 * w - 12) / 6
    c.poly([(x - 2, y - 26), (x + 2, y - 26), (x + 1, y - 31), (x, y - 38), (x - 1, y - 31)], Y, K, 0.4); c.circ(x, y - 31, 2.2, Y, K, 0.35)
# ---- compound wall in red and white stripes, a painted door number, lamps in niches
c.poly([(0, 452), (400, 452), (400, 418), (0, 418)], WH, K, 0.6)
for x in range(0, 400, 14): c.poly([(x, 451), (x + 7, 451), (x + 7, 422), (x, 422)], R)
c.poly([(0, 418), (400, 418), (400, 412), (0, 412)], STONE, K, 0.5)
c.poly([(CX - 19, 452), (CX - 19, 404), (CX + 19, 404), (CX + 19, 452)], K); c.poly([(CX - 13, 452), (CX - 13, 410), (CX + 13, 410), (CX + 13, 452)], BR)
c.poly([(CX - 5, 452), (CX - 5, 418), (CX + 5, 418), (CX + 5, 452)], Y); c.poly([(CX - 2, 452), (CX - 2, 426), (CX + 2, 426), (CX + 2, 452)], WH)
c.poly([(282, 426), (318, 426), (318, 444), (282, 444)], B, WH, 0.8); c.text(300, 435, "1729", 10.5, WH, font="DejaVuSans-Bold.ttf")
for x in (40, 96, 250, 356): c.poly([(x - 4, 444), (x - 4, 432), (x, 428), (x + 4, 432), (x + 4, 444)], K); c.circ(x, 439, 2, Y)
palm(82, 470, 250, 30, K, 46, 4.2); palm(300, 468, 200, -22, K, 40, 3.6)
# ---- ghat steps and the tank, with the tower upside down in it
for i in range(5):
    yy = 452 + i * 7; c.poly([(0, yy), (400, yy), (400, yy + 7), (0, yy + 7)], [STONE, LIT, STONE, mix(STONE, B, 0.3), mix(STONE, B, 0.5)][i], K, 0.4)
    for x in range(-10 + i * 9, 400, 46): c.line([(x, yy), (x, yy + 7)], K, 0.35)
c.poly([(0, 487), (400, 487), (400, 600), (0, 600)], B)
for i in range(46):                                               # reflection: sky gold at the far edge, the tower's long shadow
    yy = 489 + i * 2.45; f = i / 46
    half = 112 * (1 - f * 0.86) + 5 * math.sin(i * 1.7)
    for x0, x1, col in ((0, CX - half, mix(Y, OR, 0.3 + f * 0.3) if f < 0.4 else mix(B, PK, max(0, 1.2 - f * 1.4))), (CX + half, 400, mix(Y, OR, 0.3 + f * 0.3) if f < 0.4 else mix(B, PK, max(0, 1.2 - f * 1.4)))):
        xs = x0
        while xs < x1:
            L = random.uniform(8, 30); c.line([(xs, yy), (min(x1, xs + L), yy)], col, 1.1); xs += L + random.uniform(2, 9 + f * 20)
    for k in range(int(half / 2.4)):
        x = CX + random.uniform(-half, half)
        c.line([(x, yy), (x + random.uniform(3, 9), yy)], random.choice([LIT, SHADE, R, STONE, DB, DB]), 0.9)
    c.line([(CX - 3 + 2 * math.sin(i), yy), (CX + 3 + 2 * math.sin(i), yy)], Y, 1.0)
for (x, y0) in ((338, 0),):                                       # the moon in the water
    for i in range(10): c.line([(x - 12 + i % 3 * 2, 500 + i * 5), (x + 12 - i % 2 * 5, 500 + i * 5)], WH, 1.3)
# people on the steps, floating lamps, lotus pads
for (x, col, s) in ((30, R, 1), (46, Y, 1), (128, G, 0.9), (228, WH, 1), (242, R, 1), (270, OR, 0.9), (350, PK, 1), (366, B, 1)):
    yb = 466 + (x % 3) * 7
    c.poly([(x - 3 * s, yb), (x + 3 * s, yb), (x + 2 * s, yb - 11 * s), (x - 2 * s, yb - 11 * s)], col, K, 0.4); c.circ(x, yb - 13.5 * s, 2.4 * s, BR, K, 0.3)
for _ in range(16):
    x, yy = random.uniform(10, 390), random.uniform(498, 592)
    c.ell(x, yy, 5.5, 2.2, 0, G, K, 0.4); c.line([(x, yy), (x + 5, yy - 1)], DG, 0.5)
    if random.random() < 0.4: c.circ(x + 1, yy - 2, 2, PK, R, 0.4)
for _ in range(11):
    x, yy = random.uniform(20, 380), random.uniform(494, 590)
    c.ell(x, yy, 3.4, 1.4, 0, BR, K, 0.3); c.poly([(x - 1, yy - 1), (x, yy - 5.5), (x + 1, yy - 1)], Y); c.line([(x - 4, yy + 2.5), (x + 4, yy + 2.5)], Y, 0.6)
# parakeets going home across the tower
for k in range(13):
    x = 30 + k * 27 + random.uniform(-8, 8); yy = 150 - 55 * math.sin(k * 0.26) + random.uniform(-10, 10); fl = random.choice([-1, 1])
    c.poly([(x - 9, yy + 1), (x + 4, yy - 1.5), (x + 5, yy + 1.5)], G, K, 0.3)
    c.poly([(x - 1, yy), (x - 5, yy - 8 * fl), (x + 3, yy)], mix(G, Y, 0.4), K, 0.3); c.circ(x + 5.5, yy - 0.5, 2, G, K, 0.3); c.circ(x + 7.5, yy, 0.9, R)
c.save()

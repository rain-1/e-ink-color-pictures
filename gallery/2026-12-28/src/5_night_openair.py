"""Night: a sheet between two poles on the green, the crane flying on it, moths in the beam, the village out late."""
import math, random
from common import *
random.seed(2812)
ICE = mix(B, WH, 0.6); DIM = mix(B, K, 0.4); DEEP = mix(B, K, 0.72); OR = mix(Y, R, 0.4)
c = C(vgrad([(0, K), (0.3, K), (0.5, mix(B, K, .72)), (0.53, K), (1, K)]))
for _ in range(520):
    y = random.uniform(0, 300) ** 1.0
    c.circ(random.uniform(0, 400), y, random.choice([.3, .4, .4, .6, .9]), random.choice([WH, WH, ICE, B, mix(Y, WH, .5)]))
for (x, y) in ((40, 60), (76, 96), (110, 70), (132, 40), (160, 52), (188, 30), (220, 44)):       # a plough overhead
    c.circ(x, y, 1.5, WH); c.line([(x - 4, y), (x + 4, y)], ICE, 0.35); c.line([(x, y - 4), (x, y + 4)], ICE, 0.35)
c.circ(338, 64, 17, mix(Y, WH, .6)); c.circ(346, 59, 15.5, K)
# hills, village, church
hill = [(x, 300 - 22 * math.sin(x * .011 + 1) - 9 * math.sin(x * .037)) for x in range(0, 401, 8)]
c.poly(hill + [(400, 330), (0, 330)], DEEP); c.line(hill, DIM, 0.6)
def house(x, w, h, lit):
    y = 316
    c.rect(x, y - h, x + w, y, K, DIM, 0.6); c.poly([(x - 3, y - h), (x + w / 2, y - h - w * .42), (x + w + 3, y - h)], K, DIM, 0.6)
    c.rect(x + w * .68, y - h - w * .45, x + w * .82, y - h - w * .14, K, DIM, 0.5)
    for k, on in enumerate(lit):
        wx = x + 4 + k * (w - 8) / max(1, len(lit) - 1) - 2 if len(lit) > 1 else x + w / 2 - 2
        c.rect(wx, y - h + 5, wx + 4.5, y - h + 12, Y if on else DEEP, DIM, 0.4)
        if on: c.glow(wx + 2, y - h + 8, 9, Y, 0.5)
for hx, w, h, lit in ((2, 30, 20, (1, 0)), (38, 24, 26, (0, 1, 0)), (312, 28, 22, (0, 1)), (346, 22, 28, (1,)), (372, 30, 18, (0, 0))): house(hx, w, h, lit)
c.rect(70, 262, 84, 316, K, DIM, 0.6); c.poly([(68, 262), (77, 226), (86, 262)], K, DIM, 0.6); c.circ(77, 276, 3.2, mix(Y, WH, .4)); c.line([(77, 226), (77, 218)], DIM, 0.6); c.line([(74, 221), (80, 221)], DIM, 0.6)
# ground: grass catching the screen's light
c.rect(0, 316, 400, 600, K)
for _ in range(2600):
    x, y = random.uniform(0, 400), random.uniform(318, 600)
    d = math.hypot((x - 196) / 1.5, (y - 316) * 1.1); f = max(0, 1 - d / 250)
    if random.random() > f * 1.3 + .04: continue
    h = 2 + (y - 316) * .03
    c.line([(x, y), (x + random.uniform(-1.5, 1.5), y - h)], ICE if random.random() < f * .5 else B if random.random() < .6 else DIM, 0.4 + (y - 316) * .0015)
# the big lime tree, and the lantern string
def branch(x, y, a, L, w, d):
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    c.taper([(x, y), ((x + x2) / 2 + random.uniform(-2, 2), (y + y2) / 2), (x2, y2)], w + 1.0, w * .65 + 0.9, DIM)
    c.taper([(x, y), ((x + x2) / 2, (y + y2) / 2), (x2, y2)], w, w * .65, K)
    if d == 0:
        for _ in range(5): c.ell(x2 + random.uniform(-7, 7), y2 + random.uniform(-7, 7), 3.6, 2, random.uniform(0, 3), K, DIM if random.random() < .6 else B, 0.4, 8)
        return
    for da in (random.uniform(-.75, -.3), random.uniform(.2, .7)) + ((random.uniform(-.15, .15),) if d > 2 else ()):
        branch(x2, y2, a + da, L * random.uniform(.66, .8), w * .62, d - 1)
branch(30, 420, -1.45, 86, 11, 5)
def string(p0, p1, sag, n):
    pts = [(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t + sag * math.sin(math.pi * t)) for t in [i / (n * 3) for i in range(n * 3 + 1)]]
    c.line(pts, DIM, 0.5)
    for i, p in enumerate(pts[1:-1:3]):
        col = [Y, R, WH, G, OR][i % 5]
        c.glow(p[0], p[1] + 3, 8, col, 0.6); c.ell(p[0], p[1] + 3, 1.8, 2.6, 0, col); c.line([(p[0] - 1.5, p[1] + .6), (p[0] + 1.5, p[1] + .6)], DIM, 0.6)
string((34, 250), (92, 150), 22, 6); string((304, 150), (400, 196), 16, 8)
# ---- the sheet
X0, Y0, X1, Y1 = 96, 162, 300, 304
c.glow(198, 236, 190, B, 0.3)
for px in (X0 - 5, X1 + 5):
    c.rect(px - 2, 146, px + 2, 336, K, DIM, 0.6)
    c.line([(px, 150), (px + (22 if px > 200 else -22), 338)], DIM, 0.5)
edge = lambda a, b, bow: [(a[0] + (b[0] - a[0]) * t + bow[0] * math.sin(math.pi * t), a[1] + (b[1] - a[1]) * t + bow[1] * math.sin(math.pi * t)) for t in [i / 16 for i in range(16)]]
sheet = edge((X0, Y0), (X1, Y0), (0, 5)) + edge((X1, Y0), (X1, Y1), (-3, 0)) + edge((X1, Y1), (X0, Y1), (0, -4)) + edge((X0, Y1), (X0, Y0), (3, 0))
c.poly(sheet, WH)
for (cx, cy), px in (((X0, Y0), X0 - 5), ((X0, Y1), X0 - 5), ((X1, Y0), X1 + 5), ((X1, Y1), X1 + 5)): c.line([(cx, cy), (px, cy)], ICE, 0.6)
LG = mix(K, WH, .8)
c.poly([(X0 + 3, 262), (X1 - 3, 262), (X1 - 3, Y1 - 6), (X0 + 3, Y1 - 6)], LG)                      # marsh on the sheet
c.circ(250, 252, 22, LG); c.circ(250, 252, 17, WH, K, 0.5)
for k in range(46):
    rx = X0 + 6 + k * 4.3; h = 8 + (k * 7) % 22
    c.taper([(rx, Y1 - 5), (rx + (k % 3 - 1) * 3, Y1 - 5 - h)], 1.2, 0.4, K)
    if k % 3 == 0: c.ell(rx + (k % 3 - 1) * 3, Y1 - 7 - h, 1.2, 3.6, 0, K)
def crane(cx, cy, sc):                                                                               # the bird from this morning
    P = lambda u, v: (cx + u * sc, cy + v * sc)
    for near in (False, True):
        k = 1 if near else -.8
        lead = [(4, -3), (4 - k * 6, -3 - 17 * k), (-6 - k * 10, -3 - 36 * k if near else 12)]
        trail = [(p[0] + d, p[1] + 3) for p, d in zip(lead, (-20, -19, -6))]
        c.poly([P(*p) for p in lead + trail[::-1]], WH if near else LG, K, 0.6)
        mid = [(a[0] * .5 + b[0] * .5, a[1] * .5 + b[1] * .5) for a, b in zip(lead, trail)]
        c.poly([P(*p) for p in mid + trail[::-1]], K)
        for i in range(6): c.line([P(lead[1][0] + (lead[2][0] - lead[1][0]) * i / 5, lead[1][1] + (lead[2][1] - lead[1][1]) * i / 5), P(mid[1][0] + (mid[2][0] - mid[1][0]) * i / 5, mid[1][1] + (mid[2][1] - mid[1][1]) * i / 5)], K, 0.4)
        if not near:
            c.taper([P(-12, 2), P(-28, 3.5), P(-44, 4)], 1.5 * sc, 0.9, K); c.poly([P(-12, -4), P(-24, -1), P(-22, 3), P(-12, 4)], K)
            c.ell(*P(0, 0), 15 * sc, 6 * sc, -0.07, WH, K, 0.6)
            c.taper([P(11, -2), P(22, -3.5), P(30, -4), P(37, -5.5)], 4.4 * sc, 2.4 * sc, K); c.taper([P(11, -2), P(22, -3.5), P(30, -4)], 3.0 * sc, 1.2 * sc, WH)
            c.circ(*P(37.5, -5.5), 2.7 * sc, WH, K, 0.6); c.poly([P(39.5, -6.6), P(50, -4.6), P(39.5, -4)], K); c.circ(*P(37.5, -7.4), 1.4 * sc, K)
crane(186, 226, 1.55)
for _ in range(16): x = random.uniform(X0 + 4, X1 - 4); c.line([(x, Y0 + 6), (x, Y1 - 6)], random.choice([K, LG]), 0.35)
c.poly(sheet + [sheet[0]], None, ICE, 0.7)
# ---- the beam and what lives in it
LX, LY = 318, 452
for k in range(56):
    u = k / 55
    tx, ty = (X1 - 2, Y0 + (Y1 - Y0) * u * 2) if u < .5 else (X1 - (X1 - X0) * (u - .5) * 2, Y1 + 1)
    f0 = 0.05 + 0.12 * ((k * 7) % 5) / 5
    c.line([(LX + (tx - LX) * f0, LY + (ty - LY) * f0), (tx, ty)], [WH, ICE, ICE, B][k % 4], 0.35 + .2 * (k % 5 == 0))
for _ in range(260):
    t = random.random() ** .6; tx, ty = X0 + (X1 - X0) * random.random(), Y1
    if random.random() < .5: tx, ty = X1, Y0 + (Y1 - Y0) * random.random()
    c.circ(LX + (tx - LX) * t, LY + (ty - LY) * t, random.choice([.4, .5, .8]), random.choice([WH, ICE, Y]))
for (mx, my, ms, ma) in ((300, 420, 5, .4), (284, 396, 6.5, -.7), (262, 384, 4.5, 1.2), (268, 352, 6, .2), (240, 340, 4, -.4), (296, 372, 4.5, 2.0)):
    c.moth(mx, my, ms, ma, WH, DIM)
c.moth(276, 426, 10, -0.35, WH, K, R)
# ---- audience, far to near
def sitter(x, y, s, kind=0, col=K):
    rim = WH if y < 470 else ICE
    body = smooth([(x - 15 * s, y), (x - 13 * s, y - 16 * s), (x - 7 * s, y - 27 * s), (x + 7 * s, y - 27 * s), (x + 13 * s, y - 16 * s), (x + 15 * s, y)], 5)
    c.poly(body, col); c.line(body[6:-6], rim, 0.45 + .2 * s); c.line(body[:7], DIM, 0.5); c.line(body[-7:], DIM, 0.5)
    c.circ(x, y - 33 * s, 6.5 * s, col)
    arc = [(x + 6.5 * s * math.cos(a), y - 33 * s + 6.5 * s * math.sin(a)) for a in [3.4 + i * .26 for i in range(11)]]
    if kind == 1:                                                                                    # flat cap
        c.poly([(x - 7.5 * s, y - 35 * s), (x - 5 * s, y - 41 * s), (x + 6 * s, y - 41 * s), (x + 8 * s, y - 36 * s)], col); c.line([(x - 5 * s, y - 41 * s), (x + 6 * s, y - 41 * s)], rim, 0.6)
    elif kind == 2:                                                                                  # plaits and a ribbon
        c.line(arc, rim, 0.6)
        for sg in (-1, 1): c.taper([(x + sg * 5 * s, y - 31 * s), (x + sg * 8 * s, y - 20 * s)], 2.6 * s, 1.4 * s, col); c.circ(x + sg * 8 * s, y - 19 * s, 1.6 * s, R)
    elif kind == 3:                                                                                  # straw hat
        c.ell(x, y - 37 * s, 13 * s, 3.4 * s, 0, col); c.ell(x, y - 40 * s, 6.5 * s, 4 * s, 0, col)
        c.line([(x + 13 * s * math.cos(a), y - 37 * s + 3.4 * s * math.sin(a)) for a in [3.3 + i * .28 for i in range(11)]], rim, 0.6); c.line([(x - 6 * s, y - 38.5 * s), (x + 6 * s, y - 38.5 * s)], R, 0.9)
    elif kind == 4:                                                                                  # headscarf
        c.poly([(x - 7 * s, y - 36 * s), (x, y - 42 * s), (x + 7 * s, y - 36 * s), (x + 5 * s, y - 24 * s), (x - 5 * s, y - 24 * s)], mix(R, K, .35)); c.line([(x - 7 * s, y - 36 * s), (x, y - 42 * s), (x + 7 * s, y - 36 * s)], rim, 0.6)
    else:
        c.line(arc, rim, 0.6)
ROWS = [(352, .62, 9, 60, 300), (378, .8, 8, 50, 316), (412, 1.0, 7, 36, 300), (452, 1.25, 5, 24, 250)]
for y, s, n, xa, xb in ROWS:
    if y == 412:                                                                                     # a bench under the third row
        c.rect(xa - 14, y - 9, xb + 14, y - 4, K, DIM, 0.5); [c.rect(px, y - 4, px + 3, y + 8, K, DIM, 0.4) for px in (xa - 8, 168, xb + 6)]
    for i in range(n):
        x = xa + (xb - xa) * i / (n - 1) + random.uniform(-5, 5)
        sitter(x, y + random.uniform(-3, 3), s * random.uniform(.8, 1.08), random.choice([0, 0, 1, 2, 3, 4]), random.choice([K, K, DEEP]))
# bicycle and its owner, left; dog; blanket and lantern
bx, by = 52, 470
for wx in (bx - 20, bx + 22):
    c.circ(wx, by, 15, None, DIM, 0.7)
    for k in range(10): c.line([(wx, by), (wx + 15 * math.cos(k * .628), by + 15 * math.sin(k * .628))], DIM, 0.35)
c.line([(bx - 20, by), (bx - 6, by - 22), (bx + 14, by - 22), (bx + 2, by), (bx - 20, by)], ICE, 0.9); c.line([(bx + 2, by), (bx - 6, by - 22), (bx - 8, by - 28)], ICE, 0.9)
c.line([(bx + 22, by), (bx + 13, by - 30), (bx + 7, by - 31)], ICE, 0.9); c.rect(bx - 13, by - 30, bx - 3, by - 28, ICE)
c.poly(smooth([(bx + 28, by + 14), (bx + 27, by - 30), (bx + 31, by - 52), (bx + 43, by - 52), (bx + 47, by - 30), (bx + 46, by + 14)], 4), K, DIM, 0.6); c.circ(bx + 37, by - 60, 7, K, DIM, 0.5)
c.line([(bx + 32, by - 64), (bx + 37, by - 67), (bx + 43, by - 64)], WH, 0.7); c.line([(bx + 43, by - 50), (bx + 47, by - 32)], WH, 0.6)
dx, dy = 286, 520
c.poly(smooth([(dx - 9, dy), (dx - 10, dy - 12), (dx - 3, dy - 22), (dx + 5, dy - 20), (dx + 8, dy)], 4), K, DIM, 0.6); c.circ(dx - 1, dy - 26, 5.5, K, DIM, 0.5)
c.poly([(dx - 5, dy - 29), (dx - 4, dy - 36), (dx, dy - 31)], K, ICE, 0.5); c.poly([(dx + 1, dy - 31), (dx + 4, dy - 36), (dx + 4, dy - 28)], K, ICE, 0.5); c.line(smooth([(dx + 8, dy - 2), (dx + 16, dy - 4), (dx + 18, dy - 12)], 3), DIM, 1.4)
quilt = [(96, 548), (236, 540), (262, 592), (84, 600)]
c.poly(quilt, DEEP, DIM, 0.6)
for i in range(1, 8):
    f = i / 8
    c.line([(96 + 140 * f, 548 - 8 * f), (84 + 178 * f, 600 - 8 * f)], R if i % 2 else DIM, 0.7)
for j in range(1, 4): c.line([(96 - 3 * j, 548 + 13 * j), (236 + 6.5 * j, 540 + 13 * j)], R if j % 2 else DIM, 0.6)
sitter(138, 566, 1.5, 4); sitter(180, 562, 1.45, 1); sitter(214, 572, .95, 2)
c.rect(240, 556, 250, 572, K, OR, 0.6); c.rect(242, 559, 248, 569, Y); c.glow(245, 564, 26, OR, 0.7); c.line(smooth([(240, 556), (245, 548), (250, 556)], 3), OR, 0.6)
# ---- the cinematograph and the man turning it
c.line([(346, 486), (326, 600)], DIM, 2.4); c.line([(350, 486), (352, 600)], DIM, 2.4); c.line([(354, 486), (384, 600)], DIM, 2.4)
c.rect(326, 438, 372, 486, K, ICE, 0.8); c.rect(336, 408, 364, 438, K, ICE, 0.8); c.rect(316, 448, 327, 462, K, ICE, 0.7); c.circ(318, 455, 3.4, WH); c.glow(318, 455, 14, WH, 0.9)
c.circ(350, 423, 9, None, DIM, 0.6); c.circ(350, 423, 3, DIM); c.line([(372, 462), (384, 470)], ICE, 1.2); c.circ(385, 471, 2, Y)
c.poly(smooth([(372, 600), (374, 500), (380, 478), (394, 472), (400, 476), (400, 600)], 4), K, DIM, 0.6); c.circ(390, 462, 8, K, DIM, 0.5)
c.poly([(381, 460), (384, 452), (397, 452), (400, 459)], K); c.line([(384, 452), (397, 452)], WH, 0.7); c.line([(376, 458), (383, 461)], K, 2); c.line([(376, 457), (383, 460)], ICE, 0.5)
c.taper([(380, 492), (384, 478), (385, 471)], 3.5, 2.5, K); c.line([(379, 490), (383, 478)], ICE, 0.5)
c.save()

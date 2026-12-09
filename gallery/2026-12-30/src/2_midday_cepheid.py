"""Midday: the ornamental chart of one variable star — its breathing, its light curve, and the law that turns a period into a distance."""
import math, random
from common import *
rnd = random.Random(31415)
OR = mix(Y, R, 0.5); BR = mix(R, K, 0.6); INK = mix(B, K, 0.5); PALE = mix(Y, WH, 0.6); BUFF = mix(Y, WH, 0.35); DY = mix(Y, K, 0.25)
c = C(Y)
# ---- border: a rope of alternating stars and beads, corner rosettes
def star(x, y, r, col, n=8, inner=0.42, rot=0.0, outline=None):
    pts = []
    for i in range(2 * n):
        a = rot + math.pi * i / n; rr = r if i % 2 == 0 else r * inner
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    c.poly(pts, col, outline, 0.45)
c.poly([(6, 6), (394, 6), (394, 594), (6, 594)], K); c.poly([(9, 9), (391, 9), (391, 591), (9, 591)], Y)
c.poly([(20, 20), (380, 20), (380, 580), (20, 580)], None, K, 0.8)
def rope(x0, y0, x1, y1, n):
    for i in range(n + 1):
        t = i / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if i % 2: star(x, y, 4.2, R if i % 4 == 1 else B, 4, 0.38, math.pi / 4, K)
        else: c.circ(x, y, 2.2, WH, K, 0.5)
rope(28, 14.5, 372, 14.5, 42); rope(28, 585.5, 372, 585.5, 42); rope(14.5, 28, 14.5, 572, 68); rope(385.5, 28, 385.5, 572, 68)
for x, y in ((14.5, 14.5), (385.5, 14.5), (14.5, 585.5), (385.5, 585.5)): star(x, y, 7, WH, 8, 0.45, 0, K); c.circ(x, y, 2, R)
# ---- the sun-face of the plate: a great rayed disc behind everything, in paler yellow
for i in range(72):
    a = 2 * math.pi * i / 72; L = 232 if i % 2 else 205
    c.poly([(200 + 96 * math.cos(a - 0.03), 196 + 96 * math.sin(a - 0.03)), (200 + L * math.cos(a), 196 + L * math.sin(a)),
            (200 + 96 * math.cos(a + 0.03), 196 + 96 * math.sin(a + 0.03))], BUFF if i % 2 else PALE)
c.poly([(20, 300), (380, 300), (380, 580), (20, 580)], Y)
c.poly([(0, 0), (20, 0), (20, 600), (0, 600)], None)
# re-ink frame over ray tips
c.poly([(20, 20), (380, 20), (380, 580), (20, 580)], None, K, 0.8)
c.text(200, 36, "A VARIABLE IN ANDROMEDA", 11, K, font="DejaVuSerif-Bold.ttf", spacing=2.2)
# ---- light curve function: fast rise, slow fall (phase 0 = maximum)
def lum(ph):
    ph %= 1.0
    return (0.5 - 0.5 * math.cos(math.pi * (ph - 0.82) / 0.18)) if ph > 0.82 else (1 - ph / 0.82) ** 1.25 * 0.92 + 0.08 * (1 - ph / 0.82)
# ---- the breathing star: nine phases round a dial
CX, CY = 200, 172
c.circ(CX, CY, 99, K); c.circ(CX, CY, 97, WH); c.circ(CX, CY, 91, INK)
for i in range(120):
    a = 2 * math.pi * i / 120; L = 5 if i % 10 else 9
    c.line([(CX + 97 * math.cos(a), CY + 97 * math.sin(a)), (CX + (97 - L) * math.cos(a), CY + (97 - L) * math.sin(a))], K, 0.6)
for _ in range(240):
    a, r = rnd.uniform(0, 6.283), 90 * math.sqrt(rnd.random())
    c.circ(CX + r * math.cos(a), CY + r * math.sin(a), rnd.choice([0.35, 0.5, 0.7]), rnd.choice([WH, WH, Y, mix(B, WH, 0.5)]))
for i in range(9):
    ph = i / 9; a = -math.pi / 2 + 2 * math.pi * ph
    x, y = CX + 62 * math.cos(a), CY + 62 * math.sin(a); L = lum(ph)
    rad = 8.5 + 5.5 * (1 - L) ** 0.8                      # swollen and cool when faint, small and hot when bright
    for j in range(16):
        aa = 2 * math.pi * j / 16; rl = rad + 3 + 9 * L * (1 if j % 2 == 0 else 0.55)
        c.line([(x + (rad + 1) * math.cos(aa), y + (rad + 1) * math.sin(aa)), (x + rl * math.cos(aa), y + rl * math.sin(aa))], mix(OR, WH, L), 0.7)
    c.circ(x, y, rad + 0.8, K); c.circ(x, y, rad, mix(R, Y, 0.25 + 0.75 * L))
    c.circ(x - rad * 0.2, y - rad * 0.2, rad * 0.62, mix(OR, WH, 0.15 + 0.8 * L)); c.circ(x - rad * 0.3, y - rad * 0.3, rad * 0.28, mix(Y, WH, 0.4 + 0.6 * L))
    for _ in range(int(rad * 2)):                         # granulation
        ga, gr = rnd.uniform(0, 6.283), rad * 0.85 * math.sqrt(rnd.random())
        c.circ(x + gr * math.cos(ga), y + gr * math.sin(ga), 0.5, BR)
    c.poly([(CX + 30 * math.cos(a + 0.33), CY + 30 * math.sin(a + 0.33)), (CX + 34 * math.cos(a + 0.2), CY + 34 * math.sin(a + 0.2)), (CX + 26 * math.cos(a + 0.2), CY + 26 * math.sin(a + 0.2))], WH)
c.circ(CX, CY, 30, None, WH, 0.6)
c.spiral(CX, CY, 20, WH, Y, 0.3, 0.62, -0.5)             # the day's pinwheel: the nebula it lives in
# ---- light curve, three cycles, with observed points and error bars
X0, X1, Y0, Y1 = 52, 368, 388, 296
c.poly([(X0 - 8, Y1 - 12), (X1 + 6, Y1 - 12), (X1 + 6, Y0 + 8), (X0 - 8, Y0 + 8)], WH, K, 0.9)
for i in range(1, 6): c.line([(X0 - 8, Y0 + 8 - i * 18.7), (X1 + 6, Y0 + 8 - i * 18.7)], PALE, 0.5)
for i in range(0, 95, 5):
    x = X0 + (X1 - X0) * i / 94; c.line([(x, Y0 + 8), (x, Y0 + (2 if i % 10 else -1))], K, 0.6)
    if i % 30 == 0: c.text(x, Y0 + 16, str(i), 9, K, font="DejaVuSans-Bold.ttf")
P = 31.4
def cv(d): return (X0 + (X1 - X0) * d / 94, Y0 - (Y0 - Y1) * (0.06 + 0.88 * lum((d - 6) / P)))
area = [cv(d / 4) for d in range(0, 377)]
c.poly(area + [(X1, Y0 + 7), (X0, Y0 + 7)], mix(Y, WH, 0.25))
for d in range(0, 94, 2): c.line([cv(d), (cv(d)[0], Y0 + 7)], OR, 0.45)
c.line(area, K, 1.6)
for _ in range(64):
    d = rnd.uniform(1, 93); x, y = cv(d); y += rnd.gauss(0, 4); e = rnd.uniform(3, 7)
    c.line([(x, y - e), (x, y + e)], INK, 0.5); c.line([(x - 1.5, y - e), (x + 1.5, y - e)], INK, 0.5); c.line([(x - 1.5, y + e), (x + 1.5, y + e)], INK, 0.5)
    c.circ(x, y, 1.9, R if rnd.random() < 0.7 else B, K, 0.4)
for k in range(3):                                        # period brackets
    xa, xb = cv(6 + k * P)[0], cv(6 + (k + 1) * P)[0]
    if xb > X1: break
    c.line([(xa, Y1 - 5), (xa, Y1 - 9), (xb, Y1 - 9), (xb, Y1 - 5)], R, 0.8)
    c.text((xa + xb) / 2, Y1 - 3, "31.4 d", 9, R, font="DejaVuSans-Bold.ttf")
c.text(32, (Y0 + Y1) / 2 - 12, "L", 11, K, font="DejaVuSerif-Bold.ttf"); c.text(32, (Y0 + Y1) / 2 + 2, "I", 11, K, font="DejaVuSerif-Bold.ttf")
c.text(32, (Y0 + Y1) / 2 + 16, "G", 11, K, font="DejaVuSerif-Bold.ttf"); c.text(32, (Y0 + Y1) / 2 + 30, "H", 11, K, font="DejaVuSerif-Bold.ttf"); c.text(32, (Y0 + Y1) / 2 + 44, "T", 11, K, font="DejaVuSerif-Bold.ttf")
c.text(210, Y0 + 28, "DAYS", 9.5, K, font="DejaVuSerif-Bold.ttf", spacing=3)
# ---- period–luminosity: the longer the beat, the brighter the star
A0, A1, B0, B1 = 60, 250, 558, 446
c.poly([(A0 - 10, B1 - 10), (A1 + 10, B1 - 10), (A1 + 10, B0 + 8), (A0 - 10, B0 + 8)], WH, K, 0.9)
for i in range(11): c.line([(A0 - 10 + i * 21, B0 + 8), (A0 - 10 + i * 21, B0 + 3)], K, 0.6); c.line([(A0 - 10, B0 + 8 - i * 13), (A0 - 5, B0 + 8 - i * 13)], K, 0.6)
c.poly([(A0, B0 - 22), (A1, B1 - 4), (A1, B1 + 26), (A0, B0 + 4)], mix(Y, WH, 0.45))
c.line([(A0, B0 - 9), (A1, B1 + 11)], K, 1.3)
for _ in range(95):
    t = rnd.random(); x = A0 + (A1 - A0) * t; y = B0 - 9 + (B1 + 20 - B0) * t + rnd.gauss(0, 7)
    c.circ(x, y, 1.6 + 1.6 * t, mix(R, Y, 0.2 + 0.7 * t), K, 0.4)
vx, vy = A0 + 0.74 * (A1 - A0), B0 - 9 + 0.74 * (B1 + 20 - B0)
star(vx, vy, 9, R, 8, 0.4, 0, K); c.circ(vx, vy, 2.4, WH)
c.line([(vx, vy + 9), (vx, B0 + 8)], R, 0.7); c.line([(vx - 9, vy), (A0 - 10, vy)], R, 0.7)
c.text(155, B0 + 17, "PERIOD", 9, K, font="DejaVuSerif-Bold.ttf", spacing=2)
# ---- beside it: candles down a corridor — same candle, dimmer with distance
c.poly([(270, 436), (372, 436), (372, 566), (270, 566)], INK, K, 0.9)
for i in range(7): c.line([(270, 566 - i * 3.2 * (7 - i * 0.45)), (372, 566 - i * 3.2 * (7 - i * 0.45))], B, 0.5)
for i, (x, y, s) in enumerate(((352, 548, 1.0), (324, 524, 0.72), (303, 506, 0.5), (290, 494, 0.34), (282, 486, 0.22))):
    for j in range(12):
        a = 2 * math.pi * j / 12; c.line([(x, y - 15 * s), (x + 13 * s * math.cos(a), y - 15 * s + 13 * s * math.sin(a))], Y, max(0.4, 0.8 * s))
    c.poly([(x - 2.6 * s, y), (x + 2.6 * s, y), (x + 2.6 * s, y - 10 * s), (x - 2.6 * s, y - 10 * s)], WH)
    c.ell(x, y - 15 * s, 2.4 * s, 4.6 * s, 0, mix(Y, WH, 0.5)); c.circ(x, y - 14 * s, 1.2 * s, OR)
for _ in range(60): c.circ(rnd.uniform(273, 369), rnd.uniform(439, 480), rnd.choice([0.35, 0.5]), rnd.choice([WH, Y]))
c.text(321, 448, "HOW FAR?", 9, WH, font="DejaVuSerif-Bold.ttf", spacing=1.2)
c.save()

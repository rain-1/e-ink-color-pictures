"""Morning: nine ridgelines at first light — the far summits already lit, the valleys still full of mist."""
import math, random
from common import *
random.seed(1211)
ICE = mix(B, WH, 0.62); PINK = mix(R, WH, 0.55); OR = mix(Y, R, 0.5); NB = mix(B, K, 0.5)
c = C(vgrad([(0, B), (0.1, B), (0.2, mix(B, WH, 0.6)), (0.28, mix(PINK, WH, 0.35)), (0.36, mix(Y, WH, 0.3)), (0.46, Y), (1, Y)]))
for _ in range(90):                                              # last stars
    y = random.uniform(0, 80); c.circ(random.uniform(0, 400), y, random.choice([0.4, 0.5, 0.8]) * (1 - y / 150), WH)
c.circ(70, 58, 13, WH); c.circ(64.5, 55, 12, B)                  # old moon
SUNX, SUNY = 322, 246
for k in range(48):                                              # rays from where the sun will clear the ridge
    a = -math.pi * (k + 0.5) / 48
    c.line([(SUNX + 30 * math.cos(a), SUNY + 30 * math.sin(a)), (SUNX + (70 + 28 * (k % 3)) * math.cos(a), SUNY + (70 + 28 * (k % 3)) * math.sin(a))], Y, 0.7)
c.circ(SUNX, SUNY, 24, mix(Y, WH, 0.5)); c.circ(SUNX, SUNY, 17, WH)
def layer(seed, base, amp, body, lit, shade, knots=4, hl=40, snow=None, step=1.2):
    ys = ridge(seed, base, amp, 6, knots)
    c.poly([(x, y) for x, y in enumerate(ys)] + [(400, 600), (0, 600)], body)
    x = 0.0
    while x < 399:                                               # every face is hatched down its fall line
        i = int(x); sl = ys[min(400, i + 2)] - ys[max(0, i - 2)]
        sunny = sl > 0.3                                         # falling to the right = facing the sun
        L = hl * random.uniform(0.35, 1.0) * (1.2 if abs(sl) > 1.5 else 0.8)
        dx = (0.55 if sunny else -0.45) * L
        col = lit if sunny else shade
        if snow and ys[i] < snow: col = WH if sunny else ICE
        c.line([(x, ys[i] + 0.5), (x + dx * 0.5, ys[i] + L * 0.55), (x + dx, ys[i] + L)], col, 0.7 if sunny else 0.55)
        x += step * random.uniform(0.6, 1.4)
    c.line([(x, y) for x, y in enumerate(ys)], shade, 0.6)
    return ys
def mist(y0, n, col=WH):
    for _ in range(n):
        x = random.uniform(-40, 440); y = y0 + random.gauss(0, 5); w = random.uniform(30, 110)
        c.ell(x, y, w, random.uniform(1.0, 3.2), 0, col)
far = layer(3, 268, 170, ICE, PINK, mix(B, WH, 0.3), 3, 64, snow=600, step=0.8)
mist(276, 30)
layer(8, 306, 100, mix(B, WH, 0.42), mix(PINK, Y, 0.35), mix(B, WH, 0.15), 5, 34, snow=238)
mist(318, 36)
layer(14, 342, 80, mix(B, WH, 0.22), mix(PINK, B, 0.25), B, 6, 26)
mist(352, 40)
layer(21, 380, 76, B, mix(B, WH, 0.4), mix(B, K, 0.3), 5, 24)
mist(392, 40)
layer(29, 420, 70, mix(B, K, 0.2), mix(B, WH, 0.25), mix(B, K, 0.5), 6, 22)
mist(432, 36, ICE)
ys6 = layer(35, 458, 62, mix(B, K, 0.38), B, mix(B, K, 0.62), 5, 20)
def fir(x, y, h, col, hi=None):
    c.line([(x, y), (x, y - h)], col, 0.8)
    for k in range(6):
        t = k / 6; w = h * 0.3 * (1 - t) + 0.6
        c.poly([(x - w, y - h * t * 0.9), (x, y - h * (t * 0.9 + 0.32)), (x + w, y - h * t * 0.9)], col)
        if hi: c.line([(x + w * 0.2, y - h * (t * 0.9 + 0.22)), (x + w, y - h * t * 0.9)], hi, 0.5)
for _ in range(120):                                             # forest edge on the sixth ridge
    x = random.uniform(0, 400); fir(x, ys6[int(x)] + random.uniform(2, 20), random.uniform(7, 13), mix(B, K, 0.75))
mist(478, 30, ICE)
ys7 = layer(44, 512, 60, mix(B, K, 0.58), mix(B, K, 0.25), K, 4, 22)
for _ in range(150):
    x = random.uniform(0, 400); fir(x, ys7[int(x)] + random.uniform(3, 44), random.uniform(11, 22), mix(B, K, 0.85), B)
# hut on the seventh ridge, lamp lit, smoke going straight up in the still air
hx = 262; hy = ys7[hx] + 5
c.poly([(hx - 15, hy), (hx + 15, hy), (hx + 15, hy - 13), (hx - 15, hy - 13)], K); c.poly([(hx - 19, hy - 12), (hx, hy - 26), (hx + 19, hy - 12)], K)
c.line([(hx - 19, hy - 12), (hx, hy - 26)], ICE, 1.0); c.line([(hx, hy - 26), (hx + 19, hy - 12)], PINK, 1.2)
for dx in (-8, 4): c.poly([(hx + dx, hy - 9), (hx + dx + 5, hy - 9), (hx + dx + 5, hy - 3), (hx + dx, hy - 3)], Y)
c.poly([(hx + 8, hy - 20), (hx + 12, hy - 20), (hx + 12, hy - 28), (hx + 8, hy - 28)], K)
for k in range(16): c.circ(hx + 10 + 3 * math.sin(k * 0.7) + k * 0.5, hy - 31 - k * 6, 1.6 + k * 0.28, ICE if k % 2 else WH)
# nearest ground: a black shoulder with an ibex, a cairn and the day's flag
mist(536, 150); mist(552, 120); mist(520, 40, ICE)             # the cloud sea in the near valley
ys8 = ridge(57, 0, 26, 5, 5)
ys8 = [y + 506 + 0.0009 * x * x + 0.09 * x for x, y in enumerate(ys8)]
c.poly([(x, y) for x, y in enumerate(ys8)] + [(400, 600), (0, 600)], K)
c.line([(x, y) for x, y in enumerate(ys8)][:330], PINK, 0.9)
for _ in range(240):                                             # frosted grass and rock ribs
    x = random.uniform(0, 399); y = ys8[int(x)] + random.uniform(2, 70)
    if y < 600: c.line([(x, y), (x + random.uniform(-3, 3), y - random.uniform(3, 8))], random.choice([NB, B, NB, ICE]), 0.6)
ix = 150; iy = ys8[ix] + 1                                           # ibex, head up, looking east
c.poly([(ix - 17, iy - 16), (ix + 10, iy - 17), (ix + 16, iy - 27), (ix + 22, iy - 30), (ix + 26, iy - 25), (ix + 20, iy - 22), (ix + 15, iy - 9), (ix + 12, iy - 8), (ix - 14, iy - 7), (ix - 19, iy - 11)], K)
for dx, lean in ((-15, -2), (-10, 1), (9, -1), (13, 2)): c.line([(ix + dx, iy - 9), (ix + dx + lean, iy + 2)], K, 2.0)
for r_ in (15, 12):
    c.line([(ix + 19 + r_ * math.cos(a) - r_ * 0.2, iy - 30 - r_ * 0.75 + r_ * math.sin(a)) for a in [0.9 + 2.5 * t for t in [i / 12 for i in range(13)]]], K, 1.6)
c.line([(ix - 17, iy - 16), (ix + 10, iy - 17), (ix + 16, iy - 27), (ix + 22, iy - 30)], PINK, 0.8)
cx_ = 40; cy_ = ys8[cx_]
for (dx, dy, r_) in ((-7, -2, 5), (0, -3, 6), (7, -2, 5), (-3, -10, 4.5), (4, -10, 4.5), (0, -16, 3.8)): c.ell(cx_ + dx, cy_ + dy, r_, r_ * 0.75, 0.2 * dx, NB, ICE, 0.6)
flag(c, cx_ + 1, cy_ - 18, 30, R, K)
for bx, by, s_ in ((210, 150, 6), (228, 142, 5), (196, 164, 4.5), (250, 158, 4), (150, 210, 3.5), (166, 204, 3)):   # choughs
    c.line([(bx - s_, by - s_ * 0.5), (bx - s_ * 0.4, by - s_ * 0.6), (bx, by), (bx + s_ * 0.4, by - s_ * 0.7), (bx + s_, by - s_ * 0.4)], K, 1.2)
c.save()

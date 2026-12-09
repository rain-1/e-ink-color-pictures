"""Night: an alpine start — the sky turning round the pole, lit tents on the snow, two rope teams already on the ridge."""
import math, random
from common import *
random.seed(511)
ICE = mix(B, WH, 0.6); DIM = mix(B, K, 0.4); DEEP = mix(B, K, 0.78); OR = mix(Y, R, 0.5); BR = mix(mix(R, Y, 0.4), K, 0.5)
c = C(K)
# star trails: forty minutes of rotation about the pole
PX, PY = 262, 118
for _ in range(520):
    r = random.uniform(6, 470) ** 1.0; a0 = random.uniform(0, 6.283); arc = 0.20
    col = random.choice([WH, WH, ICE, ICE, DIM, B, mix(Y, WH, 0.5), mix(R, WH, 0.6)]); w = random.choice([0.45, 0.45, 0.6, 0.9])
    pts = [(PX + r * math.cos(a0 + arc * t), PY + r * math.sin(a0 + arc * t)) for t in [i / 10 for i in range(11)]]
    c.line(pts, col, w); c.circ(pts[-1][0], pts[-1][1], w * 0.9, WH if col != DIM else ICE)
c.circ(PX + 1.5, PY, 1.3, WH)
# the mountain: moonlight from the left on every west face
ys = ridge(23, 400, 330, 6, 2)
c.poly([(x, y) for x, y in enumerate(ys)] + [(400, 600), (0, 600)], DEEP)
x = 0.0
while x < 399:
    i = int(x); sl = ys[min(400, i + 2)] - ys[max(0, i - 2)]
    if sl < -0.25:
        L = random.uniform(20, 95); c.line([(x, ys[i] + 0.6), (x - L * 0.22, ys[i] + L * 0.5), (x - L * 0.5, ys[i] + L)], random.choice([ICE, ICE, WH, B]), 0.6)
    else:
        L = random.uniform(8, 40); c.line([(x, ys[i] + 0.6), (x + L * 0.5, ys[i] + L)], random.choice([DIM, B, DEEP]), 0.5)
    x += random.uniform(0.5, 1.2)
c.line([(x, y) for x, y in enumerate(ys)], ICE, 0.7)
for _ in range(240):                                             # rock bands lower on the face
    x = random.uniform(0, 400); y = ys[int(x)] + random.uniform(60, 220)
    if y < 430: c.line([(x, y), (x + random.uniform(5, 16), y + random.uniform(-2, 3))], K, random.uniform(1, 2.4))
# the nearer ridge the route follows
r2 = ridge(31, 0, 34, 5, 4); r2 = [y + 466 - 0.36 * x + 0.0003 * (x - 200) ** 2 for x, y in enumerate(r2)]
c.poly([(x, y) for x, y in enumerate(r2)] + [(400, 600), (0, 600)], K)
c.line([(x, y) for x, y in enumerate(r2)], DIM, 0.8)
for _ in range(500):
    x = random.uniform(0, 399); y = r2[int(x)] + random.uniform(3, 60); L = random.uniform(4, 14)
    c.line([(x, y), (x - L * 0.5, y + L)], random.choice([DEEP, DEEP, DIM]), 0.6)
teams = [224, 236, 249, 300, 311, 321, 333]
for a_, b_ in ((224, 249), (300, 333)): c.line([(x, r2[x] - 3) for x in range(a_, b_ + 1)], DIM, 0.5)   # the ropes
for x in teams:
    y = r2[x]
    c.line([(x, y), (x, y - 6)], K, 1.8); c.circ(x, y - 7.5, 1.5, K)
    c.poly([(x + 1, y - 7.5), (x + 15, y - 12), (x + 15, y - 1)], DIM)                      # the beam on the snow ahead
    c.circ(x + 1.2, y - 7.5, 2.6, OR); c.circ(x + 1.2, y - 7.5, 1.7, Y); c.circ(x + 1.2, y - 7.5, 0.8, WH)
# snowfield of the camp
gy = lambda x: 470 + 12 * math.sin(x * 0.012 + 1) + 5 * math.sin(x * 0.05)
c.poly([(x, gy(x)) for x in range(0, 401, 4)] + [(400, 600), (0, 600)], DEEP)
TENTS = [(92, 542, 1.8, Y), (238, 574, 2.0, R), (176, 494, 1.15, G), (40, 486, 0.95, OR)]
a = np.asarray(c.im, np.float32); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / S
gl = np.zeros_like(a)
for tx, ty, s, col in TENTS + [(318, 500, 1.2, Y)]:
    d2 = ((xx - tx) / (62 * s)) ** 2 + ((yy - ty - 4) / (20 * s)) ** 2
    gl += np.exp(-d2)[..., None] * np.array(mix(col, WH, 0.2), np.float32) * 0.42
gl *= (yy > np.interp(xx, np.arange(0, 401, 4), [gy(x) for x in range(0, 401, 4)]))[..., None]
c.im = Image.fromarray(np.clip(a + gl, 0, 255).astype(np.uint8)); c.d = ImageDraw.Draw(c.im)
for k in range(70):                                              # wind-carved snow
    x, y = random.uniform(-20, 400), random.uniform(476, 600); L = random.uniform(14, 50)
    c.line([(x, y), (x + L * 0.5, y - 1.5), (x + L, y + 0.5)], random.choice([DIM, B, ICE]), 0.5)
# hut: stone, snow on the roof, every window lit
hx, hy = 318, 496
c.poly([(hx - 44, hy), (hx + 44, hy), (hx + 44, hy - 34), (hx - 44, hy - 34)], DEEP, K, 0.8)
for j in range(6):
    for i in range(12):
        x0 = hx - 44 + i * 7.6 + (3.8 if j % 2 else 0); c.line([(x0, hy - j * 5.6), (x0, hy - j * 5.6 - 5.6)], DIM, 0.5)
    c.line([(hx - 44, hy - j * 5.6), (hx + 44, hy - j * 5.6)], DIM, 0.5)
c.poly([(hx - 50, hy - 32), (hx - 30, hy - 58), (hx + 30, hy - 58), (hx + 50, hy - 32)], K, ICE, 0.7)
c.poly([(hx - 48, hy - 35), (hx - 30, hy - 58), (hx + 30, hy - 58), (hx + 48, hy - 35), (hx + 40, hy - 38), (hx + 26, hy - 52), (hx - 26, hy - 52), (hx - 40, hy - 38)], ICE)
for dx in (-34, -18, 16, 32):
    c.poly([(hx + dx - 5, hy - 26), (hx + dx + 5, hy - 26), (hx + dx + 5, hy - 12), (hx + dx - 5, hy - 12)], Y, K, 0.7)
    c.line([(hx + dx, hy - 26), (hx + dx, hy - 12)], K, 0.7); c.line([(hx + dx - 5, hy - 19), (hx + dx + 5, hy - 19)], K, 0.7)
c.poly([(hx - 6, hy), (hx + 6, hy), (hx + 6, hy - 22), (hx - 6, hy - 22)], OR, K, 0.7); c.poly([(hx - 6, hy), (hx + 6, hy), (hx + 16, hy + 16), (hx - 14, hy + 16)], mix(Y, K, 0.35))
c.line([(hx, hy - 2), (hx, hy - 13)], K, 2.4); c.circ(hx, hy - 16, 2.6, K)                 # the warden in the doorway
c.poly([(hx + 20, hy - 58), (hx + 26, hy - 58), (hx + 26, hy - 68), (hx + 20, hy - 68)], K, DIM, 0.5)
for k in range(12): c.circ(hx + 23 + 4 * math.sin(k * 0.6) + k * 1.2, hy - 72 - k * 6, 1.8 + k * 0.3, DIM)
flag(c, hx - 52, hy + 2, 50, R, ICE)
# tents, far to near
def tent(x, y, s, col):
    T = [i / 24 for i in range(25)]
    dome = [(x - 30 * s * math.cos(math.pi * t), y - 24 * s * math.sin(math.pi * t) ** 0.85) for t in T]
    for sgn in (-1, 1): c.line([(x + sgn * 22 * s, y - 14 * s), (x + sgn * 44 * s, y + 3 * s)], ICE, 0.5)          # guy lines
    c.poly(dome, col, K, 0.8)
    c.ell(x, y - 7 * s, 14 * s, 7 * s, 0, mix(col, WH, 0.55))                                                      # the lamp inside
    for u in (-0.55, 0, 0.55):                                                                                      # pole sleeves
        c.line([(x + u * 30 * s * math.cos(math.pi * t) / 0.99, y - 24 * s * math.sin(math.pi * t) ** 0.85) for t in T[:13]] if False else
               [(x + u * 30 * s * (1 - (tt) ** 2), y - 24 * s * tt) for tt in [i / 10 for i in range(11)]][::-1], mix(col, K, 0.45), 0.8)
    c.poly([(x - 7 * s, y), (x, y - 15 * s), (x + 7 * s, y)], mix(col, K, 0.35), K, 0.5); c.line([(x, y - 15 * s), (x, y)], K, 0.7)
    c.poly([(x - 31 * s, y), (x + 31 * s, y), (x + 33 * s, y + 3 * s), (x - 33 * s, y + 3 * s)], ICE)               # snow banked on the valance
for t in sorted(TENTS, key=lambda t: t[1]): tent(*t)
tx, ty, s, _ = TENTS[0]                                           # someone sitting up inside the yellow tent
c.circ(tx + 14 * s, ty - 11 * s, 3.4 * s, K); c.poly([(tx + 8 * s, ty), (tx + 10 * s, ty - 8 * s), (tx + 18 * s, ty - 8 * s), (tx + 21 * s, ty)], K)
# kit stuck in the snow, tracks between tents and hut, one climber looking up at the lights
for x, y in ((158, 556), (164, 555), (308, 584), (14, 552)):
    c.line([(x, y), (x + 2, y - 30)], ICE, 1.3); c.line([(x + 2, y - 30), (x + 3.5, y - 33)], ICE, 1.3)
for x, y in ((318, 588), (228, 502)):
    c.line([(x, y), (x, y - 17)], ICE, 1.0); c.line([(x - 5, y - 17), (x + 4, y - 17), (x + 5, y - 15)], WH, 1.2)
for k in range(46):
    t = k / 45; x = 150 + 160 * t; y = 532 - 30 * t + 7 * math.sin(t * 9)
    c.ell(x, y + (2 if k % 2 else -2), 1.9, 1.0, 0.2, K)
px, py = 262, 518
c.line([(px - 2.5, py), (px - 1, py - 11)], K, 2.2); c.line([(px + 2.5, py), (px + 1, py - 11)], K, 2.2); c.poly([(px - 5, py - 10), (px + 5, py - 10), (px + 4, py - 25), (px - 4, py - 25)], R, K, 0.6)
c.circ(px, py - 29, 3.6, OR, K, 0.5); c.poly([(px - 4, py - 30), (px + 4, py - 30), (px + 3, py - 34), (px - 3, py - 34)], B)
c.poly([(px - 2, py - 31), (px - 26, py - 62), (px - 12, py - 66)], DIM); c.circ(px - 2, py - 31, 1.5, Y)
c.save()

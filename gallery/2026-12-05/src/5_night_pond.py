"""Night — the pond after dark, 5 December. Black water engraved with rings of blue,
lilies closed for the night, stars lying on the surface, and one lit window of the house
reflected as a wavering column of gold."""
import math, random
import numpy as np
from PIL import ImageFont
from common import *

rnd = random.Random(51226); rng = np.random.default_rng(51226)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
out = np.zeros((H, W, 3), np.uint8)

# the water plane in perspective: horizon above the frame
HY = -170.0
z = 770.0 / (yy - HY)                 # 1 at the bottom edge, ~4.5 at the top
u = (xx - 200) * z; v = z * 420

def to_screen(uu, vv):
    zz = vv / 420; return 200 + uu / zz, 770.0 / zz + HY

# rings: each a small disturbance, drawn as contour lines
drops = [(-70, 520, 9.5, 92), (125, 730, 11, 115), (-190, 960, 12, 120), (95, 1260, 14, 150), (-40, 1680, 17, 170)]
ink = np.zeros((H, W), np.float32); core = np.zeros((H, W), bool)
grain = smooth_noise(rng, H, W, 22, 4)
for du, dv, lam, rmax in drops:
    r = np.hypot(u - du, v - dv)
    ph = np.abs(((r / lam) % 1) - .5) * lam / z           # distance to a crest, in screen px
    fade = np.clip(1 - r / rmax, 0, 1)
    line = (ph < .42 + .55 * fade) & (r < rmax) & (grain < .12 + 1.0 * fade)
    ink[line] = 1; core |= line & (r < lam * 2.2)
out[ink > 0] = B; out[core] = WH
# long slow swell lines far out
sw = (np.abs(((v + 14 * np.sin(u / 90)) / 46) % 1 - .5) * 46 / z < .55) & (smooth_noise(rng, H, W, 30, 2) > .62) & (yy < 330)
out[sw & (ink == 0)] = B

# stars lying on the water
for _ in range(190):
    x = rnd.randrange(4, W - 4); y = int(rnd.uniform(0, 1) ** 1.5 * 560) + 6
    ln = rnd.choice([1, 2, 2, 3, 4, 6]); col = Y if rnd.random() < .12 else WH
    for k in range(ln):
        xo = x + (1 if (k // 2) % 2 and ln > 3 else 0)
        out[min(y + k * 2, H - 1), xo] = col
        if ln >= 4 and k < 2: out[y + k * 2, xo + 1] = col
# Orion, low in the east at ten on a December night, mirrored
ori = [(0, 0, 3), (34, 6, 2), (10, 38, 2), (17, 41, 2), (24, 44, 2), (-6, 84, 2), (36, 78, 3)]
for dx, dy, sz in ori:
    X, Yp = 232 + dx, 388 - int(dy * .8)
    out[Yp - sz:Yp + sz + 1, X - sz // 2:X + sz // 2 + 1] = WH; out[Yp, X - sz:X + sz + 1] = WH
out[388 - int(84 * .8) - 3:388 - int(84 * .8) + 4, 226 - 1:226 + 2] = B; out[388 - 3:388 + 4, 232 - 1:232 + 2] = R; out[388, 229:236] = R

# the lit window
for cxw, wd in ((304, 9), (327, 9)):
    y = 4
    while y < 300:
        t = y / 300
        w = wd * (1 + 1.3 * t) * rnd.uniform(.55, 1.1); off = 5 * math.sin(y / 11.0 + cxw) * (0.3 + t) + rnd.uniform(-2, 2) * t * 2
        h = rnd.choice([1, 2, 2, 3])
        if rnd.random() > .25 + .55 * t ** 1.5:
            out[y:y + h, int(cxw + off - w):int(cxw + off + w)] = Y
        y += h + rnd.choice([1, 2, 2, 3]) + int(4 * t)
out[4:300, 315:317][(out[4:300, 315:317] == np.array(Y)).all(-1)] = K   # glazing bar

# lily pads, closed buds, willow
Lr = Layer(3)
pads = []
def drift(cu, cv, n, spread, R0):
    for _ in range(n):
        pads.append((cu + rnd.gauss(0, spread), cv + rnd.gauss(0, spread * .5), R0 * rnd.uniform(.65, 1.15)))
drift(-250, 470, 9, 60, 30); drift(210, 560, 8, 55, 28); drift(-120, 760, 10, 70, 30); drift(280, 880, 9, 80, 30)
drift(-330, 1080, 9, 90, 32); drift(120, 1420, 10, 110, 34); drift(-200, 1750, 10, 140, 34); drift(360, 1700, 8, 120, 34)
drift(40, 430, 4, 40, 26)
pads.sort(key=lambda p: -p[1])
buds = []
for pu, pv, pr in pads:
    zz = pv / 420; x, y = to_screen(pu, pv); rx = 1.4 * pr / zz; ry = rx * .34
    if not (-20 < x < 420 and 0 < y < 548): continue
    Lr.ell(x, y, rx, ry, G)
    t = rnd.uniform(0, 2 * math.pi)
    Lr.poly([(x, y), (x + rx * 1.15 * math.cos(t - .2), y + ry * 1.15 * math.sin(t - .2)), (x + rx * 1.15 * math.cos(t + .2), y + ry * 1.15 * math.sin(t + .2))], K)
    if rx > 9:
        for k in range(9):
            a = t + .5 + k * (2 * math.pi - 1.0) / 8
            Lr.line([(x + rx * .15 * math.cos(a), y + ry * .15 * math.sin(a)), (x + rx * .88 * math.cos(a), y + ry * .88 * math.sin(a))], K, .8)
        Lr.d.arc([(x - rx) * 3, (y - ry) * 3, (x + rx) * 3, (y + ry) * 3], 185, 300, fill=Y + (255,), width=3)
    if rx > 11 and rnd.random() < .42: buds.append((x + rnd.uniform(-rx * .3, rx * .3), y - ry * .2, rx))
red_i = min(range(len(buds)), key=lambda i: abs(buds[i][0] - 150) + abs(buds[i][1] - 500))
for i, (x, y, rx) in enumerate(buds):
    f = 5 + rx * .32; col = R if i == red_i else WH
    Lr.line([(x, y), (x, y - f * .5)], G, 1.4)
    Lr.leaf(x, y - f * .3, f * 1.5, f * .62, -math.pi / 2, col)
    Lr.leaf(x - f * .16, y - f * .3, f * 1.05, f * .34, -math.pi / 2 - .16, G); Lr.leaf(x + f * .16, y - f * .3, f * 1.05, f * .34, -math.pi / 2 + .16, G)
    for k in range(3): Lr.rect(x - f * .3 + k, y + 3 + k * 3, x + f * .3 - k, y + 4 + k * 3, col)
for _ in range(26):                                           # willow, hanging in from the left
    x0 = rnd.uniform(-10, 150); ln = rnd.uniform(90, 250) * (1 - x0 / 260); sw_ = rnd.uniform(.2, .9); ph = rnd.uniform(0, 6)
    pts = [(x0 + sw_ * math.sin(t * 2.2 + ph) * t * 14 + t * 10, t * ln) for t in [i / 26 for i in range(27)]]
    Lr.line(pts, G, 1.1)
    for i in range(2, 27):
        x, y = pts[i]; sd = 1 if i % 2 else -1
        Lr.leaf(x, y, rnd.uniform(5, 8), 1.9, math.pi / 2 + sd * rnd.uniform(.3, .7), G)
f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Regular.otf", 39)
txt = "GIVERNY   5 · XII · 1926 — 2026"; x = 64 * 3
for ch in txt:
    Lr.d.text((x, 578 * 3), ch, font=f, fill=WH + (255,)); x += Lr.d.textlength(ch, font=f) + 5
out = Lr.onto(out)
save(out)

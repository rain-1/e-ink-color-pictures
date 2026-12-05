"""Evening — La Gare Saint-Lazare. The iron-and-glass shed in one-point perspective,
drawn like a railway poster; steam modelled as a lit volume and screened in gold and blue."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from common import *

rnd = random.Random(1877); rng = np.random.default_rng(1877)
VP = (200.0, 338.0)
def P(x, y, s): return (VP[0] + (x - VP[0]) * s, VP[1] + (y - VP[1]) * s)
A, EL, ER = (200, 26), (-34, 206), (434, 206); GYN = 650
SK = [1 / (1 + k * .3) for k in range(8)]; SF = SK[-1]
def roof(side, u, s):
    E = EL if side < 0 else ER
    return P(A[0] + (E[0] - A[0]) * u, A[1] + (E[1] - A[1]) * u, s)

L = Layer(3, bg=K)
# what the far gable opens onto
fa, fl, fr = P(*A, SF), P(*EL, SF), P(*ER, SF); gy = P(0, GYN, SF)[1]
L.poly([fl, fa, fr, (fr[0], gy), (fl[0], gy)], Y)
skym = Image.new("L", (W, H), 0); ImageDraw.Draw(skym).polygon([fl, fa, fr, (fr[0], 384), (fl[0], 384)], fill=255)
x = fl[0] - 4
while x < fr[0]:
    w = rnd.uniform(13, 25); top = rnd.uniform(322, 348)
    L.rect(x, top, x + w, 384, B); L.poly([(x - 1, top), (x + 2, top - 6), (x + w - 2, top - 6), (x + w + 1, top)], K)
    for cx in (x + 3, x + w - 5): L.rect(cx, top - 12, cx + 2, top - 6, K)
    for wy in np.arange(top + 4, 380, 7):
        for wx in np.arange(x + 2.5, x + w - 3, 5):
            if rnd.random() < .7: L.rect(wx, wy, wx + 1.8, wy + 3.2, Y)
    x += w + rnd.choice([0, 0, 3])
L.rect(fl[0], 384, fr[0], gy, WH)
L.poly([P(EL[0], GYN, SF), P(ER[0], GYN, SF), P(ER[0], GYN, 1), P(EL[0], GYN, 1)], WH)
L.rect(fl[0], 372, fr[0], 374, K); L.rect(fl[0], 385, fr[0], 387.5, K)       # Pont de l'Europe
for x in np.arange(fl[0], fr[0], 9):
    L.line([(x, 374), (x + 9, 385)], K, .9); L.line([(x + 9, 374), (x, 385)], K, .9)
for x in (150, 205, 255): L.rect(x, 387, x + 7, 408, B); L.rect(x, 387, x + 2, 408, WH)

# roof bays
NU = 12
for k in range(7):
    s0, s1 = SK[k], SK[k + 1]
    for side in (-1, 1):
        for j in range(NU):
            u0, u1 = j / NU, (j + 1) / NU
            q = [roof(side, u0, s0), roof(side, u1, s0), roof(side, u1, s1), roof(side, u0, s1)]
            glazed = 2 <= j < 8
            if glazed:
                p = rnd.random(); L.poly(q, WH if p < .16 else (B if p < .25 else Y))
                for m in (1, 2, 3):
                    f = m / 4; a = roof(side, u0 + (u1 - u0) * f, s0); b = roof(side, u0 + (u1 - u0) * f, s1)
                    L.line([a, b], K, .5 + .5 * s0)
            else:
                L.poly(q, K)
                if j % 2 == 0: L.line([q[0], q[3]], B, .6 + .8 * s0)
            L.line([q[1], q[2]], K if glazed else B, .7 + 1.1 * s0)
        L.line([roof(side, 2 / NU, s0), roof(side, 8 / NU, s0)], K, 1 + 2 * s0)
# walls and columns
for side, wallc in ((-1, B), (1, B)):
    E = EL if side < 0 else ER
    for k in range(7):
        s0, s1 = SK[k], SK[k + 1]
        t0, t1 = P(*E, s0), P(*E, s1); b0, b1 = P(E[0], GYN, s0), P(E[0], GYN, s1)
        L.poly([t0, t1, b1, b0], wallc)
        def wp(fx, fy): 
            ta = (t0[0] + (t1[0] - t0[0]) * fx, t0[1] + (t1[1] - t0[1]) * fx); ba = (b0[0] + (b1[0] - b0[0]) * fx, b0[1] + (b1[1] - b0[1]) * fx)
            return (ta[0] + (ba[0] - ta[0]) * fy, ta[1] + (ba[1] - ta[1]) * fy)
        L.poly([wp(.14, .10), wp(.86, .10), wp(.86, .46), wp(.14, .46)], Y if side < 0 else WH)
        for fx in (.32, .5, .68): L.line([wp(fx, .10), wp(fx, .46)], K, .5 + s0)
        for fy in (.22, .34): L.line([wp(.14, fy), wp(.86, fy)], K, .5 + s0)
        L.poly([wp(.14, .52), wp(.86, .52), wp(.86, .58), wp(.14, .58)], K)
# trusses
for k in range(8):
    s = SK[k]; a = P(*A, s); l = P(*EL, s); r = P(*ER, s); w = .6 + 3.2 * s
    tie_y = l[1] - 6 * s; c = (a[0], tie_y)
    L.line([l, a, r], K, w); L.line([(l[0], tie_y), (r[0], tie_y)], K, .5 + 1.2 * s); L.line([a, c], K, .5 + 1.2 * s)
    for side in (-1, 1):
        for u in (.33, .66):
            m = roof(side, u, s); L.line([m, (a[0] + side * 60 * s * (u > .5), tie_y)], K, .4 + 1.0 * s)
        e = l if side < 0 else r
        L.line([e, P((EL if side < 0 else ER)[0], GYN, s)], K, 1 + 4.5 * s)
# ground, rails, sleepers
for xc in (20, 150, 262, 392):
    ss = [1 / (1 + i * .055) for i in range(40)]
    for s in ss:
        if s < SF * .98: break
        a = P(xc - 22, GYN, s); b = P(xc + 22, GYN, s); L.line([a, b], B, .4 + 3.0 * s)
    for dx in (-15, 15):
        a = P(xc + dx - 2, GYN, 1); b = P(xc + dx + 2, GYN, 1); c = P(xc + dx, GYN, SF * .9)
        L.poly([a, b, c], K)
# far train at right
fx, fy = 246, 428
L.rect(fx - 9, fy - 30, fx + 9, fy, K); L.ell(fx, fy - 15, 8, 8, K); L.ring(fx, fy - 15, 7, 7, B, .8)
L.rect(fx - 2.5, fy - 42, fx + 2.5, fy - 28, K); L.ell(fx - 6, fy - 4, 1.8, 1.8, Y); L.ell(fx + 6, fy - 4, 1.8, 1.8, Y)
L.rect(214, 392, 216, 432, K); L.ell(215, 391, 3.2, 3.2, R)                    # signal
base, _ = L.arr()

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); bay = bayer()
isY = (base == np.array(Y)).all(-1); isW = (base == np.array(WH)).all(-1)
sm = np.asarray(skym) > 128
out = base.copy()
out[sm & isY & (np.clip((yy - 262) / 95, 0, 1) ** 1.3 * .95 > bay)] = R         # sunset low in the opening
out[sm & isY & (np.clip((262 - yy) / 60, 0, .45) > bay)] = WH
grd = (yy > gy - 46) & isW & ~sm
dens = np.clip(.12 + .55 * np.abs(xx - 200) / 200 + .25 * (yy - 430) / 170, 0, .92)
out[grd & (dens > bay)] = B
LX, LY = 338, 318                                                               # lamp halo
dl = np.hypot(xx - LX, yy - LY); notglass = ~(isY | isW)
out[notglass & (np.clip(1 - dl / 46, 0, 1) ** 1.6 > bay) & (yy < 420)] = Y
pool = ((xx - LX) / 70) ** 2 + ((yy - 566) / 20) ** 2
out[(np.clip(1 - pool, 0, 1) * .8 > bay) & (yy > 500)] = Y

# steam
blobs = []
for i in range(46):
    t = i / 45
    blobs.append((170 + 150 * t ** 1.5 + rnd.gauss(0, 7 + 16 * t), 322 - 235 * t ** .8 + rnd.gauss(0, 6 + 8 * t), 9 + 32 * t))
for i in range(11): blobs.append((rnd.uniform(150, 380), rnd.uniform(60, 130), rnd.uniform(20, 36)))
for i in range(12):
    t = i / 11; blobs.append((246 - 26 * t + rnd.gauss(0, 3), 386 - 92 * t + rnd.gauss(0, 3), 4 + 15 * t))
for i in range(14): blobs.append((rnd.uniform(118, 232), rnd.uniform(452, 486), rnd.uniform(7, 15)))
Fd = np.zeros((H, W), np.float32)
for bx, by, br in blobs: Fd += np.exp(-((xx - bx) ** 2 + (yy - by) ** 2) / (br * br * .55))
Fd += (smooth_noise(rng, H, W, 14, 14) - .5) * .5
alpha = np.clip((Fd - .42) / .5, 0, 1)
gyy, gxx = np.gradient(np.minimum(Fd, 2.2))
lit = np.clip(.60 + 9.0 * (gyy * .85 - gxx * .35), 0, 1)                        # light falls through the glass above
puff = smooth_noise(rng, H, W, 9, 9)
lit = np.clip(lit + (puff - .5) * .35, 0, 1)
st = np.zeros_like(out); st[:] = WH
st[(lit < .56) & (np.clip((.56 - lit) / .3, 0, 1) * .7 > bay)] = Y
st[(lit < .40) & (np.clip((.40 - lit) / .34, 0, 1) > np.roll(bay, 3, 1))] = B
m = alpha > bay
out[m] = st[m]

# foreground
Fg = Layer(3)
# carriages on the left track
def car(s0, s1):
    xs = 44
    t0, t1 = P(xs, 356, s0), P(xs, 356, s1); b0, b1 = P(xs, 598, s0), P(xs, 598, s1)
    def cp(fx, fy):
        ta = (t0[0] + (t1[0] - t0[0]) * fx, t0[1] + (t1[1] - t0[1]) * fx); ba = (b0[0] + (b1[0] - b0[0]) * fx, b0[1] + (b1[1] - b0[1]) * fx)
        return (ta[0] + (ba[0] - ta[0]) * fy, ta[1] + (ba[1] - ta[1]) * fy)
    Fg.poly([cp(0, 0), cp(1, 0), cp(1, .86), cp(0, .86)], B)
    Fg.poly([cp(0, -.06), cp(1, -.06), cp(1, .05), cp(0, .05)], K)
    Fg.poly([cp(0, .78), cp(1, .78), cp(1, 1), cp(0, 1)], K)
    for i in range(4):
        f0 = .08 + i * .23; Fg.poly([cp(f0, .16), cp(f0 + .15, .16), cp(f0 + .15, .42), cp(f0, .42)], Y)
        Fg.line([cp(f0 + .19, .08), cp(f0 + .19, .78)], K, .6 + s0)
    Fg.line([cp(0, .5), cp(1, .5)], WH, .5 + .8 * s0)
    if s0 >= 1: Fg.poly([(-5, t0[1] - 17), t0, b0, (-5, b0[1] + 14)], K)
car(1.0, .68); car(.66, .50); car(.49, .40)
# locomotive, head-on
cx, by = 176, 488
Fg.rect(cx - 37, by - 112, cx + 37, by - 28, K); Fg.rect(cx - 41, by - 117, cx + 41, by - 110, K)
for sg in (-1, 1): Fg.ell(cx + sg * 20, by - 96, 7, 7, Y); Fg.ring(cx + sg * 20, by - 96, 7, 7, B, 1.2)
Fg.ell(cx, by - 58, 32, 32, K); Fg.ring(cx, by - 58, 32, 32, B, 2); Fg.ring(cx, by - 58, 23, 23, B, 1.3)
for dy in (-9, 9): Fg.line([(cx - 21, by - 58 + dy), (cx + 8, by - 58 + dy)], B, 1.5)
Fg.ell(cx + 4, by - 58, 3.2, 3.2, WH); Fg.line([(cx + 4, by - 58), (cx + 15, by - 49)], WH, 1.6)
Fg.d.arc([(cx - 28) * 3, (by - 86) * 3, (cx + 28) * 3, (by - 30) * 3], 200, 262, fill=WH + (255,), width=5)
Fg.poly([(cx - 10, by - 88), (cx - 13, by - 146), (cx + 13, by - 146), (cx + 10, by - 88)], K)
Fg.rect(cx - 17, by - 152, cx + 17, by - 145, K); Fg.line([(cx - 8.5, by - 92), (cx - 11, by - 144)], B, 1.5)
Fg.rect(cx - 5, by - 99, cx + 5, by - 88, K); Fg.ell(cx, by - 94, 4, 4, Y)
Fg.rect(cx - 48, by - 30, cx + 48, by - 17, R); Fg.rect(cx - 48, by - 17, cx + 48, by - 14.5, K); Fg.rect(cx - 48, by - 32, cx + 48, by - 30, K)
for sg in (-1, 1):
    Fg.ell(cx + sg * 35, by - 23.5, 8, 8, K); Fg.ring(cx + sg * 35, by - 23.5, 5, 5, WH, 1.2)
    Fg.rect(cx + sg * 35 - 5.5, by - 47, cx + sg * 35 + 5.5, by - 34, K); Fg.ell(cx + sg * 35, by - 40.5, 4, 4, Y)
    Fg.rect(cx + sg * 30 - 7, by - 15, cx + sg * 30 + 7, by + 6, K); Fg.line([(cx + sg * 30 - 7, by + 6), (cx + sg * 30 + 7, by + 6)], WH, 1)
Fg.rect(cx - 3, by - 24, cx + 3, by - 8, K)
# lamp post
Fg.poly([(LX - 5, 572), (LX - 2, 548), (LX - 1.6, 334), (LX + 1.6, 334), (LX + 2, 548), (LX + 5, 572)], K)
Fg.line([(LX - 9, 344), (LX + 9, 344)], K, 2)
Fg.poly([(LX - 5, 331), (LX - 8, 311), (LX + 8, 311), (LX + 5, 331)], Y); Fg.poly([(LX - 10, 311), (LX, 301), (LX + 10, 311)], K)
Fg.line([(LX - 5, 331), (LX - 8, 311)], K, 1.2); Fg.line([(LX + 5, 331), (LX + 8, 311)], K, 1.2); Fg.rect(LX - 6, 331, LX + 6, 334, K)
# people
def gent(x, by, h, hat=True):
    u = h / 70
    Fg.blade([(x - 4 * u, by - 30 * u), (x - 5 * u, by)], 9 * u, K); Fg.blade([(x + 4 * u, by - 30 * u), (x + 6 * u, by)], 9 * u, K)
    Fg.rect(x - 7 * u, by - 3 * u, x - 1 * u, by, K); Fg.rect(x + 3 * u, by - 3 * u, x + 10 * u, by, K)
    Fg.poly([(x - 9 * u, by - 26 * u), (x - 8 * u, by - 56 * u), (x + 8 * u, by - 56 * u), (x + 10 * u, by - 26 * u)], K)
    Fg.ell(x, by - 62 * u, 5 * u, 5.5 * u, K)
    if hat: Fg.rect(x - 5 * u, by - 78 * u, x + 5 * u, by - 65 * u, K); Fg.rect(x - 8 * u, by - 67 * u, x + 8 * u, by - 65 * u, K)
    else: Fg.rect(x - 6 * u, by - 68 * u, x + 8 * u, by - 65 * u, K)
    Fg.line([(x + 8 * u, by - 52 * u), (x + 14 * u, by - 30 * u)], K, 3 * u + .5)
    Fg.line([(x + 6.6 * u, by - 54 * u), (x + 8.6 * u, by - 28 * u)], WH, .9)
def lady(x, by, h, par=R):
    u = h / 64
    Fg.poly([(x - 4 * u, by - 40 * u), (x + 5 * u, by - 40 * u), (x + 17 * u, by - 14 * u), (x + 15 * u, by), (x - 12 * u, by)], K)
    Fg.poly([(x - 6 * u, by - 38 * u), (x - 5 * u, by - 54 * u), (x + 5 * u, by - 54 * u), (x + 5 * u, by - 38 * u)], K)
    Fg.ell(x, by - 59 * u, 4.6 * u, 5 * u, K); Fg.poly([(x - 7 * u, by - 61 * u), (x + 2 * u, by - 68 * u), (x + 7 * u, by - 62 * u)], K)
    Fg.line([(x - 5 * u, by - 50 * u), (x - 13 * u, by - 30 * u)], K, 2.6 * u + .5)
    Fg.blade([(x - 13 * u, by - 34 * u), (x - 15 * u, by - 4 * u)], 4.5 * u, par)
    Fg.line([(x + 5.4 * u, by - 38 * u), (x + 16 * u, by - 14 * u)], WH, .9)
gent(292, 566, 74); lady(266, 571, 64)
gent(96, 560, 62, hat=False); Fg.rect(105, 528, 111, 537, Y); Fg.ring(108, 532.5, 4.5, 5.5, K, 1.2)
gent(232, 478, 30); lady(243, 479, 27, par=K); gent(300, 470, 26, hat=False); gent(309, 471, 27); gent(124, 474, 26); lady(114, 475, 24, par=K)
out = Fg.onto(out)
save(out)

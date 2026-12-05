"""Midday — Rouen, full sun. The west front as a carved relief: a depth map built from
pointed arches, lit from upper left with real cast shadows, then engraved in line screens
(gold for sun, blue for shadow)."""
import math, random
import numpy as np
from PIL import Image, ImageFilter
from common import *

S = 2
yy, xx = (np.mgrid[0:H * S, 0:W * S].astype(np.float32) + .5) / S
rnd = random.Random(1894)

def rect(x0, x1, y0, y1): return (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
def circ(cx, cy, r): return (xx - cx) ** 2 + (yy - cy) ** 2 < r * r
def parch(cx, ys, hw, c=None):
    c = hw * .55 if c is None else c; r = hw + c
    return ((xx - cx - c) ** 2 + (yy - ys) ** 2 < r * r) & ((xx - cx + c) ** 2 + (yy - ys) ** 2 < r * r) & (yy <= ys)
def arch(cx, ys, hw, yb, c=None): return parch(cx, ys, hw, c) | ((np.abs(xx - cx) < hw) & (yy > ys) & (yy < yb))
def tri(cx, ya, yb, hw): return (yy >= ya) & (yy < yb) & (np.abs(xx - cx) <= hw * (yy - ya) / (yb - ya))

GY = 562
F = rect(18, 125, 0, GY) | rect(275, 382, 0, GY) | rect(125, 275, 150, GY)
D = np.zeros_like(xx)
door = np.zeros_like(F)

def tower(x0, lancets, hw):
    D[rect(x0, x0 + 12, 0, GY)] = 1.0; D[rect(x0 + 95, x0 + 107, 0, GY)] = 1.0
    for ya, yb in ((-40, 118), (118, 240)):
        for cx in lancets:
            D[arch(x0 + cx, ya + 34, hw + 3, yb - 12)] = .35
            a = arch(x0 + cx, ya + 34, hw, yb - 15); D[a] = -1.3
            D[a & ((yy % 7) < 3.2)] = -.7; D[a & (np.abs(xx - x0 - cx) < 1.1)] = -.3
        D[rect(x0, x0 + 107, yb - 5, yb)] = .7
        for cx in np.arange(x0 + 17, x0 + 93, 9.5): D[arch(cx, yb - 15, 3.2, yb - 6)] = -.5
    # big traceried window, tier 240..352
    cx = x0 + 53.5
    D[arch(cx, 286, 30, 344)] = .4; a = arch(cx, 286, 26, 341); D[a] = -1.3
    for m in (-13, 0, 13): D[a & (np.abs(xx - cx - m) < 1.3)] = -.4
    for m in (-19.5, -6.5, 6.5, 19.5): D[parch(cx + m, 300, 6.5) & ~parch(cx + m, 300, 5) & a] = -.4
    rr = np.hypot(xx - cx, yy - 272); D[a & (rr > 9) & (rr < 11.5)] = -.4
    for k in range(6):
        t = k * math.pi / 3; D[a & circ(cx + 5 * math.cos(t), 272 + 5 * math.sin(t), 2.6)] = -.6
    D[rect(x0, x0 + 107, 347, 352)] = .7
    # side portal with gable
    D[tri(cx, 366, 470, 40)] = .6; D[tri(cx, 382, 467, 31)] = .15
    D[circ(cx, 438, 12)] = -.8
    for k in range(4):
        t = k * math.pi / 2 + math.pi / 4; D[circ(cx + 5.5 * math.cos(t), 438 + 5.5 * math.sin(t), 4)] = -1.3
    for k in range(9):
        f = k / 8
        for sg in (-1, 1): D[circ(cx + sg * 40 * f, 366 + 104 * f - 2, 3)] = 1.2
    for k in range(5):
        a = arch(cx, 484, 33 - 5 * k, GY); D[a] = -.35 - .45 * k
    ang = np.arctan2(yy - 484, xx - cx)
    zone = arch(cx, 484, 33, GY) & ~arch(cx, 484, 13, GY) & (yy < 484)
    D[zone] += .14 * np.sin(34 * ang[zone])
    d = arch(cx, 484, 13, GY); D[d] = -2.6; D[d & (yy < 496)] = -2.1
    return d & (yy >= 496)

door |= tower(18, (36, 71), 12)
door |= tower(275, (28, 53.5, 79), 8)

# centre bay
D[rect(141, 259, 150, 156) | rect(141, 259, 197, 202)] = .7
for cx in np.arange(148.5, 259, 13):
    D[arch(cx, 170, 5, 195)] = -1.0
    D[((xx - cx) / 2.6) ** 2 + ((yy - 184) / 9) ** 2 < 1] = -.3
    D[circ(cx, 173, 2.2)] = -.3
D[arch(200, 262, 58, 455, 36)] = -.6
rr = np.hypot(xx - 200, yy - 262); an = np.arctan2(yy - 262, xx - 200)
D[rr < 50] = -.1; rose = rr < 44; D[rose] = -1.7
seg = 2 * math.pi / 16
sp = rr * np.abs(((an / seg + .5) % 1) - .5) * seg
D[rose & (sp < 1.0) & (rr > 11)] = -.9
D[rose & (((rr > 11) & (rr < 13.2)) | ((rr > 27) & (rr < 29))) | (rr < 4.5)] = -.9
for k in range(16):
    t = (k + .5) * seg
    for rad, r0 in ((36.5, 5.6), (20, 3.4)):
        c = np.hypot(xx - 200 - rad * math.cos(t), yy - 262 - rad * math.sin(t))
        D[rose & (c > r0 - 1.1) & (c < r0)] = -.9
for sg in (-1, 1):                                          # blind lancets beside the rose and gable
    for cx in (200 + sg * 51, 200 + sg * 40):
        for ys, yb in ((330, 372), (388, 440)): D[arch(cx, ys, 3.6, yb)] = -1.1
# the openwork gable that rises across the rose
g = tri(200, 286, 462, 66); D[g] = .9; D[tri(200, 304, 458, 56)] = .45
D[circ(200, 408, 22)] = -.2
for k in range(6):
    t = k * math.pi / 3 + math.pi / 6; D[circ(200 + 12 * math.cos(t), 408 + 12 * math.sin(t), 6.2)] = -1.2
D[circ(200, 408, 4)] = -1.2
D[circ(200, 350, 9)] = -.2
for k in range(3):
    t = k * 2 * math.pi / 3 - math.pi / 2; D[circ(200 + 4.2 * math.cos(t), 350 + 4.2 * math.sin(t), 3.6)] = -1.2
for k in range(12):
    f = k / 11
    for sg in (-1, 1): D[circ(200 + sg * 66 * f, 286 + 176 * f - 2, 3.3)] = 1.5
D[rect(198.2, 201.8, 268, 290) | rect(193, 207, 274, 277.5)] = 1.5
# the great portal cuts up into the gable
for k in range(7):
    D[arch(200, 462, 56 - 5.5 * k, GY)] = -.5 * (k + 1) - .1
ang = np.arctan2(yy - 462, xx - 200)
zone = arch(200, 462, 56, GY) & ~arch(200, 462, 20, GY)
D[zone & (yy < 462)] += .16 * np.sin(46 * ang[zone & (yy < 462)])
D[zone & (yy >= 462) & (yy < 548)] += .16 * np.sin((yy[zone & (yy >= 462) & (yy < 548)] - 462) * .42)
d = arch(200, 462, 20, GY); D[d] = -3.7
tymp = d & (yy < 478); D[tymp] = -3.1; D[tymp & ((yy % 6) < 2)] = -2.8
D[d & (np.abs(xx - 200) < 1.6) & (yy >= 478)] = -2.9
door |= d & (yy >= 478) & (np.abs(xx - 200) >= 1.6)
# pinnacled buttresses
for cx in (133, 267):
    b = rect(cx - 8, cx + 8, 95, GY) | tri(cx, 34, 95, 8); F |= b; D[b] = 1.25
    for ya in range(112, 520, 52): D[arch(cx, ya + 10, 3.6, ya + 40)] = .6
    for k in range(6): 
        for sg in (-1, 1): D[circ(cx + sg * 8 * k / 6, 34 + 61 * k / 6, 2.2)] = 1.6
    D[rect(cx - 10, cx + 10, 93, 98)] = 1.6; F |= rect(cx - 10, cx + 10, 93, 98)
# top gable against the sky, pierced
g = tri(200, 44, 150, 59); F |= g; D[g] = .4; D[tri(200, 62, 147, 48)] = 0.0
hole = circ(200, 116, 13) & ~(np.abs(np.hypot(xx - 200, yy - 116) - 7) < 1.2)
hole &= ~((np.abs(xx - 200) < 1) | (np.abs(yy - 116) < 1))
for cx, ya in ((176, 128), (224, 128), (164, 136), (236, 136)): hole |= arch(cx, ya, 3, 146)
hole |= arch(200, 78, 3.5, 96)
F &= ~hole
fin = rect(198.5, 201.5, 22, 46) | rect(194, 206, 29, 32); F |= fin; D[fin] = .6
for k in range(9):
    f = k / 8
    for sg in (-1, 1):
        c = circ(200 + sg * 59 * f, 44 + 106 * f - 2, 3); F |= c; D[c] = 1.0
D[~F] = -3.0

# light
def blur(a, r):
    n = int(r * 3) + 1; k = np.exp(-(np.arange(-n, n + 1) / r) ** 2 / 2); k /= k.sum()
    a = np.apply_along_axis(lambda v: np.convolve(np.pad(v, n, mode="edge"), k, "valid"), 0, a)
    return np.apply_along_axis(lambda v: np.convolve(np.pad(v, n, mode="edge"), k, "valid"), 1, a).astype(np.float32)
Ds = blur(D, 1.1)
gy, gx = np.gradient(Ds)
A = 5.0; nx, ny, nz = -gx * A, -gy * A, np.ones_like(gx)
nl = np.sqrt(nx * nx + ny * ny + nz * nz)
L = np.array([-.58, -.52, .63]); L /= np.linalg.norm(L)
lam = np.clip((nx * L[0] + ny * L[1] + nz * L[2]) / nl, 0, 1) / L[2] * .74
sh = np.zeros_like(D)
for k in range(1, 46):
    dx, dy = int(round(k * .78)), int(round(k * .62))
    src = np.full_like(D, -9); src[dy:, dx:] = D[:D.shape[0] - dy, :D.shape[1] - dx]
    sh = np.maximum(sh, (src - D > k * .062).astype(np.float32))
sh = blur(sh, .7)
tone = lam * (1 - .72 * sh) * np.clip(1 + .07 * D, .62, 1.12)
tone = box(tone, S); Fm = box(F.astype(np.float32), S) > .5; shm = box(sh, S); doorm = box(door.astype(np.float32), S) > .5

y1, x1 = np.mgrid[0:H, 0:W]
thy = (((x1 + y1) % 4) + .5) / 4; thb = (((x1 - y1) % 4) + .5) / 4
out = np.zeros((H, W, 3), np.uint8); out[:] = WH
lit = tone >= .5
dy_ = np.clip((.97 - tone) / .47, 0, 1) * .95
out[lit & (dy_ > thy)] = Y
db = np.clip((.56 - tone) / .40, .38, 1.0)
out[~lit & (db > thb)] = B
out[(tone < .2) & Fm] = K
out[doorm] = R; out[doorm & (thb < .3)] = K; out[doorm & (tone < .1)] = K

# sky: deep blue, a few wind-drawn clouds, pigeons
rng = np.random.default_rng(12)
skyc = np.zeros((H, W, 3), np.uint8); skyc[:] = B
cl = smooth_noise(rng, H, W, 60, 14)
skyc[(cl > .58) & ((y1 % 3) == 0)] = WH; skyc[cl > .74] = WH
for bx, by in ((176, 70), (229, 58), (240, 92), (158, 108), (62, 8), (215, 20)):
    for k in range(4): skyc[by - k // 2, bx - k] = WH; skyc[by - k // 2, bx + k] = WH
sm = ~Fm & (y1 < GY); out[sm] = skyc[sm]

# the parvis: steps, long shadows, a few people for scale
pl = y1 >= GY
out[pl] = WH; out[pl & (((x1 + 2 * y1) % 6) == 0)] = Y
out[(y1 == GY) | (y1 == GY + 4)] = K
ly = Layer()
for px, hgt, col in ((52, 15, K), (60, 14, K), (118, 16, K), (176, 15, R), (184, 17, K), (246, 14, K), (301, 16, K), (309, 12, K), (352, 15, K)):
    by = 578 + rnd.randint(-3, 12)
    ly.poly([(px, by), (px + hgt * 1.5, by + hgt * .55), (px + hgt * 1.5 + 3, by + hgt * .55 - 2), (px + 3, by - 1)], B)
    ly.poly([(px - 2.5, by), (px - 1.5, by - hgt * .75), (px + 2.5, by - hgt * .75), (px + 3.5, by)], col)
    ly.ell(px + .5, by - hgt * .86, 2.3, 2.3, K)
out = ly.onto(out)
save(out)

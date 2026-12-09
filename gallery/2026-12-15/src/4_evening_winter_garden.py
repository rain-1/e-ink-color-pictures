"""Evening: inside a glass-and-iron winter garden, the low sun coming through every pane, palms to the roof."""
import math, random
from common import *
random.seed(1851)
DG = mix(G, K, 0.55); MG = mix(G, K, 0.25); LG = mix(G, Y, 0.5); OL = mix(G, Y, 0.3); OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); BUFF = mix(Y, WH, 0.55); IRON = mix(G, K, 0.82)
VX, VY = 200, 338
c = C(vgrad([(0, Y), (0.42, Y), (0.56, mix(Y, R, 0.25)), (0.66, OR), (1, OR)]))
# sky seen through the glass: sun on the axis, evening clouds
for r, col in ((64, mix(Y, WH, 0.35)), (48, mix(Y, WH, 0.65)), (30, WH)): c.circ(VX, VY - 44, r, col)
for _ in range(46):
    y = random.uniform(10, 420); x = random.uniform(-40, 400); L = random.uniform(40, 150)
    c.line([(x + L * t, y + 2 * math.sin(t * 8 + x)) for t in [i / 10 for i in range(11)]], random.choice([OR, OR, mix(R, Y, 0.3), WH]), random.choice([1.0, 1.8, 2.6]))
# geometry of the nave: section at scale s — floor, springing, semicircular vault
HWd, SPRg, FLR = 196, 62, 252
def sec(s, th):             # point on the vault / wall at angle th (0 = right springing, pi = left)
    return (VX + HWd * s * math.cos(th), VY - SPRg * s - HWd * s * math.sin(th))
SS = [1.62 * 0.74 ** i for i in range(8)]                    # main ribs, near to far
SE = SS[-1]
# glazing bars: purlins to the vanishing point, intermediate hoops, wall mullions
for k in range(1, 24):
    th = math.pi * k / 24; c.line([sec(SS[0], th), sec(SE, th)], IRON, 0.5 if k % 3 else 0.9)
for i in range(len(SS) - 1):
    for f in (0.33, 0.66):
        s = SS[i] * (SS[i + 1] / SS[i]) ** f
        c.line([sec(s, math.pi * k / 40) for k in range(41)], IRON, max(0.4, 0.5 * s))
        for sd in (-1, 1): c.line([(VX + sd * HWd * s, VY - SPRg * s), (VX + sd * HWd * s, VY + FLR * s)], IRON, max(0.4, 0.5 * s))
for sd in (-1, 1):
    for hgt in (-SPRg, -20, 30, 90, 150):
        c.line([(VX + sd * HWd * SS[0], VY + hgt * SS[0]), (VX + sd * HWd * SE, VY + hgt * SE)], IRON, 0.9 if hgt in (-SPRg, 30) else 0.5)
# end wall: a fan-light of radiating bars over a doorway
ex, ey, er = VX, VY - SPRg * SE, HWd * SE
for k in range(13): c.line([(ex, ey), (ex + er * math.cos(math.pi * k / 12), ey - er * math.sin(math.pi * k / 12))], IRON, 0.7)
for rr in (0.3, 0.62, 1.0): c.line([(ex + er * rr * math.cos(math.pi * k / 30), ey - er * rr * math.sin(math.pi * k / 30)) for k in range(31)], IRON, 0.9 if rr < 1 else 1.6)
for k in range(12):
    a = math.pi * (k + 0.5) / 12; c.circ(ex + er * 0.8 * math.cos(a), ey - er * 0.8 * math.sin(a), er * 0.085, None, IRON, 0.6)
for u in range(-4, 5): c.line([(ex + u * er / 4, ey), (ex + u * er / 4, VY + FLR * SE)], IRON, 0.7 if u % 2 else 1.2)
c.line([(ex - er, ey), (ex + er, ey)], IRON, 1.6); c.line([(ex - er, ey + 30 * SE * 3), (ex + er, ey + 30 * SE * 3)], IRON, 0.7)
# main ribs, far to near: twin hoops laced with rings, columns with scrolled brackets
def scroll(x, y, r, sd, col, w):
    c.line([(x + sd * r * (1 - t) * math.cos(t * 9), y - r * (1 - t) * math.sin(t * 9)) for t in [i / 40 for i in range(38)]], col, w)
for s in SS[::-1]:
    w = max(0.7, 2.6 * s)
    for rr in (1.0, 0.93):
        c.line([(VX + HWd * s * rr * math.cos(math.pi * k / 60), VY - SPRg * s - HWd * s * rr * math.sin(math.pi * k / 60)) for k in range(61)], IRON, w if rr == 1 else w * 0.6)
    n = 36
    for k in range(n):
        a = math.pi * (k + 0.5) / n; c.circ(VX + HWd * s * 0.965 * math.cos(a), VY - SPRg * s - HWd * s * 0.965 * math.sin(a), HWd * s * 0.03, None, IRON, max(0.4, 0.55 * s))
    for sd in (-1, 1):
        x = VX + sd * HWd * s
        c.line([(x, VY - SPRg * s), (x, VY + FLR * s)], IRON, w * 1.5); c.line([(x - sd * w * 0.4, VY - SPRg * s), (x - sd * w * 0.4, VY + FLR * s)], LG, max(0.4, w * 0.25))
        c.poly([(x - w * 1.6, VY - SPRg * s), (x + w * 1.6, VY - SPRg * s), (x + w, VY - SPRg * s + 5 * s), (x - w, VY - SPRg * s + 5 * s)], IRON)
        scroll(x - sd * 15 * s, VY - SPRg * s - 4 * s, 13 * s, -sd, IRON, max(0.5, 0.9 * s)); scroll(x - sd * 14 * s, VY - SPRg * s + 22 * s, 10 * s, -sd, IRON, max(0.5, 0.8 * s))
    lx, ly = VX, VY - SPRg * s - HWd * s                         # a lamp hanging from each crown
    c.line([(lx, ly), (lx, ly + 34 * s)], IRON, max(0.4, 0.6 * s)); c.circ(lx, ly + 40 * s, 6.5 * s, WH, IRON, max(0.5, 0.8 * s)); c.poly([(lx - 5 * s, ly + 35 * s), (lx + 5 * s, ly + 35 * s), (lx, ly + 30 * s)], IRON)
# floor: tiles to the vanishing point, a round pool with a jet
c.poly([(VX - HWd * SE, VY + FLR * SE), (VX + HWd * SE, VY + FLR * SE), (402, 602), (-2, 602)], BUFF)
for u in range(-12, 13): c.line([(VX + u * 16 * SE, VY + FLR * SE), (VX + u * 16 * 2.2, VY + FLR * 2.2)], BR, 0.6)
s = SE
while s < 1.3:
    c.line([(VX - HWd * s, VY + FLR * s), (VX + HWd * s, VY + FLR * s)], BR, max(0.4, 0.6 * s)); s *= 1.13
py = VY + FLR * 0.55
c.ell(VX, py, 48, 11, 0, WH, K, 0.9); c.ell(VX, py - 1, 41, 8, 0, B, K, 0.5)
for k in range(5): c.line([(VX - 30 + k * 5, py - 3 + k * 1.6), (VX + 28 - k * 6, py - 3 + k * 1.6)], WH, 0.5)
for dxj in (-9, -4, 0, 4, 9): c.line([(VX + dxj * t, py - 2 - 58 * t + 58 * t * t * (1 if dxj else 0.2)) for t in [i / 14 for i in range(15)]], WH, 0.9)
c.poly([(VX - 4, py), (VX - 2, py - 14), (VX + 2, py - 14), (VX + 4, py)], IRON)
# planting, far to near on both sides
def palm(x, y, h, n=11, lean=0.0, col=MG):
    top = (x + lean * h, y - h)
    pts = [(x + lean * h * t * t, y - h * t) for t in [i / 14 for i in range(15)]]
    c.taper(pts, h * 0.07, h * 0.04, K); c.taper(pts, h * 0.05, h * 0.025, BR)
    for p in pts[1::2]: c.line([(p[0] - h * 0.02, p[1]), (p[0] + h * 0.02, p[1] - 1)], K, 0.5)
    for i in range(n):
        a = math.pi * (0.03 + 0.94 * i / (n - 1)); L = h * 0.5 * random.uniform(0.8, 1.1)
        rib = [(top[0] + L * t * math.cos(a), top[1] - L * t * math.sin(a) * 0.75 + L * 0.55 * t * t) for t in [j / 12 for j in range(13)]]
        for j in range(1, 13):                                   # leaflets
            (x0, y0), (x1, y1) = rib[j - 1], rib[j]; nx, ny = -(y1 - y0), x1 - x0; nn = math.hypot(nx, ny) or 1; ll = L * 0.2 * math.sin(math.pi * j / 13) + 2
            for sg in (-1, 1): c.line([(x1, y1), (x1 + sg * nx / nn * ll + (x1 - x0) * 0.8, y1 + sg * ny / nn * ll + abs(ll) * 0.5)], col if (i + j) % 3 else DG, max(0.6, h * 0.008))
        c.line(rib, K, max(0.5, h * 0.006))
    c.circ(top[0], top[1], h * 0.035, OR, K, 0.5)
def banana(x, y, h, n=6):
    for i in range(n):
        a = -0.9 + 1.8 * i / (n - 1) + random.uniform(-.1, .1); L = h * random.uniform(0.7, 1.0)
        rib = [(x + L * t * math.sin(a) * (1 + 0.5 * t), y - L * t * math.cos(a) + L * 0.25 * t * t * abs(math.sin(a))) for t in [j / 16 for j in range(17)]]
        wd = lambda t: L * 0.14 * math.sin(math.pi * t ** 0.7)
        e1 = [(px + wd(j / 16), py + wd(j / 16) * 0.3) for j, (px, py) in enumerate(rib)]; e2 = [(px - wd(j / 16), py - wd(j / 16) * 0.3) for j, (px, py) in enumerate(rib)]
        c.poly(e1 + e2[::-1], G if i % 2 else MG, K, 0.5)
        for j in range(2, 16): c.line([e1[j], rib[j - 1], e2[j]], LG if i % 2 else G, 0.45)
        c.line(rib, LG, 0.9)
def fern(x, y, h, n=9):
    for i in range(n):
        a = -1.2 + 2.4 * i / (n - 1); L = h * random.uniform(0.7, 1.0)
        rib = [(x + L * t * math.sin(a), y - L * t * math.cos(a) + L * 0.5 * t * t) for t in [j / 10 for j in range(11)]]
        for j in range(1, 11):
            ll = L * 0.16 * (1 - j / 11); px, py = rib[j]
            c.line([(px - ll, py - ll * 0.3), (px, py), (px + ll, py - ll * 0.3)], OL if j % 2 else G, 1.0)
        c.line(rib, DG, 0.7)
def tub(x, y, w):
    c.poly([(x - w, y - w * 0.9), (x + w, y - w * 0.9), (x + w * 0.8, y), (x - w * 0.8, y)], WH, K, 0.6)
    for u in (-0.5, 0, 0.5): c.line([(x + u * w * 1.8, y - w * 0.9), (x + u * w * 1.6, y)], B, 0.6)
for i, s in enumerate(SS[::-1][1:]):
    for sd in (-1, 1):
        x = VX + sd * HWd * s * 0.74; y = VY + FLR * s * 0.97
        kind = (i + (sd > 0)) % 3
        if kind == 0: tub(x, y, 9 * s); palm(x, y - 8 * s, 215 * s, lean=-sd * 0.1)
        elif kind == 1: banana(x, y, 150 * s)
        else: tub(x, y, 8 * s); palm(x, y - 7 * s, 150 * s, 9, sd * 0.08, G); fern(x - sd * 30 * s, y, 60 * s)
        fern(x + sd * 26 * s, y + 4 * s, 55 * s)
        for _ in range(int(5 * s) + 2):                           # camellias
            fx, fy = x + random.uniform(-34, 34) * s, y - random.uniform(4, 50) * s
            c.circ(fx, fy, max(1.2, 3 * s), R, K, 0.4); c.circ(fx, fy, max(0.5, 1.0 * s), Y)
# a gardener with a can by the pool, a lady on a bench, a parrot; the balloon up under the glass
gx, gy = 258, 500
c.line([(gx - 3, gy), (gx - 2, gy - 18)], K, 3.4); c.line([(gx + 3, gy), (gx + 2, gy - 18)], K, 3.4)
c.poly([(gx - 6, gy - 17), (gx + 6, gy - 17), (gx + 5, gy - 38), (gx - 5, gy - 38)], B, K, 0.6); c.circ(gx, gy - 43, 4.6, BUFF, K, 0.6); c.ell(gx, gy - 47, 8, 2.4, 0, Y, K, 0.5)
c.line([(gx - 5, gy - 34), (gx - 15, gy - 26)], K, 2.4); c.poly([(gx - 24, gy - 28), (gx - 14, gy - 28), (gx - 15, gy - 18), (gx - 23, gy - 18)], G, K, 0.6); c.line([(gx - 24, gy - 25), (gx - 33, gy - 30)], K, 1.2)
for k in range(5): c.line([(gx - 33, gy - 30), (gx - 40 - k * 2, gy - 18 + k)], WH, 0.5)
bx, by = 118, 512
c.line([(bx - 22, by - 12), (bx + 22, by - 12)], IRON, 2.4); c.line([(bx - 22, by - 30), (bx + 22, by - 30)], IRON, 1.6)
for u in (-22, -11, 0, 11, 22): c.line([(bx + u, by - 30), (bx + u, by)], IRON, 1.2)
c.poly([(bx - 9, by), (bx - 6, by - 26), (bx + 6, by - 26), (bx + 11, by)], R, K, 0.6); c.poly([(bx - 6, by - 26), (bx + 6, by - 26), (bx + 5, by - 42), (bx - 5, by - 42)], WH, K, 0.6)
c.circ(bx, by - 47, 4.6, BUFF, K, 0.6); c.ell(bx, by - 51, 9, 3, 0, K); c.poly([(bx + 5, by - 36), (bx + 16, by - 33), (bx + 16, by - 26), (bx + 6, by - 29)], WH, K, 0.5)
qx, qy = 318, 232
c.ell(qx, qy, 4.5, 8, 0.3, R, K, 0.5); c.circ(qx + 2, qy - 8, 3.6, R, K, 0.5); c.poly([(qx + 4.5, qy - 9), (qx + 8, qy - 7), (qx + 4.5, qy - 5.5)], Y, K, 0.4); c.line([(qx - 3, qy + 6), (qx - 7, qy + 20)], B, 2.0); c.circ(qx + 2.6, qy - 8.6, 0.7, K)
c.balloon(152, 74, 10, R, K, WH)
# near foliage cropping the frame
banana(-4, 612, 140, 5); fern(60, 604, 90, 9); fern(392, 600, 150, 11); banana(404, 470, 120, 4)
c.save()

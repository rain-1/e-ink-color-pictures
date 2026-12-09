"""Night: a street in one-point perspective under snow - lit windows, a row of gas lamps, the lamplighter on his ladder."""
import math, random
from common import *
random.seed(2412)
DIM = mix(B, K, 0.4); DEEP = mix(B, K, 0.78); ICE = mix(B, WH, 0.6); OR = mix(Y, R, 0.45); WARM = mix(Y, WH, 0.2)
WALLS = [mix(B, K, 0.84), mix(R, K, 0.84), mix(B, K, 0.76), mix(mix(R, Y, 0.4), K, 0.86), K]
c = C(K)
VX, VY, W0, G0 = 196, 338, 150, 226                                    # vanishing point; half-width and eye height at z = 1
def P(side, z, h, off=0.0): return (VX + side * (W0 + off) / z, VY + (G0 - h) / z)
for _ in range(90): c.circ(random.uniform(0, 400), random.uniform(0, 250), random.choice([0.3, 0.4, 0.55]), random.choice([WH, ICE, DIM]))
# the church at the end of the street
c.rect(VX - 13, VY - 96, VX + 13, VY + 30, DEEP, DIM, 0.6); c.poly([(VX - 14, VY - 96), (VX, VY - 150), (VX + 14, VY - 96)], DEEP, DIM, 0.6)
c.line([(VX - 14, VY - 96), (VX, VY - 150), (VX + 14, VY - 96)], WH, 0.7); c.line([(VX, VY - 150), (VX, VY - 160)], ICE, 0.6); c.line([(VX - 3, VY - 156), (VX + 3, VY - 156)], ICE, 0.6)
c.circ(VX, VY - 74, 8.5, mix(Y, K, 0.5)); c.circ(VX, VY - 74, 6.5, WARM); c.line([(VX, VY - 74), (VX, VY - 79)], K, 0.7); c.line([(VX, VY - 74), (VX - 3.5, VY - 72)], K, 0.7)
for dx in (-7, 3): c.rect(VX + dx, VY - 52, VX + dx + 4, VY - 38, Y)
c.rect(VX - 40, VY - 30, VX + 40, VY + 30, DEEP, DIM, 0.5)
for dx in range(-34, 36, 12): c.poly([(VX + dx, VY + 4), (VX + dx, VY - 12), (VX + dx + 3, VY - 17), (VX + dx + 6, VY - 12), (VX + dx + 6, VY + 4)], [Y, OR, R, Y, B, OR][(dx + 34) // 12])
# ---- houses down both sides, far to near
zs = [0.62]
while zs[-1] < 7: zs.append(zs[-1] * random.uniform(1.2, 1.36))
def quad(side, z0, z1, h0, h1, col, outline=None, ow=0.5): c.poly([P(side, z0, h0), P(side, z0, h1), P(side, z1, h1), P(side, z1, h0)], col, outline, ow)
smoke = []
for side in (-1, 1):
    random.seed(7 + side)
    for i in range(len(zs) - 2, -1, -1):
        z0, z1 = zs[i], zs[i + 1]; Hh = random.uniform(300, 470); wall = random.choice(WALLS)
        quad(side, z0, z1, 0, Hh, wall, DIM, 0.5)
        for h in range(20, int(Hh), 26): c.line([P(side, z0, h), P(side, z1, h)], DEEP, 0.45)          # brick courses, in perspective
        nfl = int((Hh - 100) / 95); ncol = random.choice([2, 3])
        for f in range(nfl):
            h0 = 122 + f * 95
            for k in range(ncol):
                za = z0 + (z1 - z0) * (k + 0.28) / ncol; zb = z0 + (z1 - z0) * (k + 0.72) / ncol
                lit = random.random() < 0.52; col = random.choice([Y, Y, WARM, OR, Y, mix(Y, R, 0.25)])
                if lit:
                    quad(side, za - 0.012 * z0, zb + 0.012 * z0, h0 - 5, h0 + 61, mix(col, K, 0.6)); quad(side, za, zb, h0, h0 + 56, col)
                    zm = (za + zb) / 2; c.line([P(side, zm, h0), P(side, zm, h0 + 56)], K, 0.5); c.line([P(side, za, h0 + 28), P(side, zb, h0 + 28)], K, 0.5)
                    if random.random() < 0.3: quad(side, za, za + (zb - za) * 0.3, h0, h0 + 56, R); quad(side, zb - (zb - za) * 0.3, zb, h0, h0 + 56, R)
                else: quad(side, za, zb, h0, h0 + 56, K, DIM, 0.4)
                c.line([P(side, za - 0.01, h0 - 2), P(side, zb + 0.01, h0 - 2)], WH, max(0.5, 1.6 / z0))  # snow on the sill
        # ground floor: a door with a fanlight, or a shop window
        za = z0 + (z1 - z0) * 0.2; zb = z0 + (z1 - z0) * 0.8
        if random.random() < 0.45:
            quad(side, za, zb, 22, 92, Y, DIM, 0.5)
            for k in range(1, 4): zk = za + (zb - za) * k / 4; c.line([P(side, zk, 22), P(side, zk, 92)], K, 0.5)
            c.line([P(side, za, 58), P(side, zb, 58)], K, 0.5); quad(side, za, zb, 94, 106, R)
        else:
            zc = z0 + (z1 - z0) * 0.42; zd = z0 + (z1 - z0) * 0.6
            quad(side, zc, zd, 0, 84, DEEP, DIM, 0.5); quad(side, zc, zd, 86, 100, OR)
        c.line([P(side, z0, Hh), P(side, z1, Hh)], WH, max(0.6, 2.2 / z0))                             # snow on the parapet
        # stack and pots on the party wall
        zc = z0 + (z1 - z0) * 0.08; zd = z0 + (z1 - z0) * 0.3; sh = random.uniform(40, 62)
        quad(side, zc, zd, Hh, Hh + sh, wall, DIM, 0.5); c.line([P(side, zc, Hh + sh), P(side, zd, Hh + sh)], WH, max(0.5, 1.6 / z0))
        for k in range(3):
            zp = zc + (zd - zc) * (k + 0.5) / 3; a = P(side, zp, Hh + sh); b = P(side, zp, Hh + sh + 22)
            c.line([a, b], mix(OR, K, 0.45), max(0.7, 5 / z0))
        if random.random() < 0.6 and z0 > 0.8: smoke.append((P(side, (zc + zd) / 2, Hh + sh + 24), 1 / z0))
for (sx, sy), s in smoke:
    for k in range(12): c.circ(sx + s * (k * 5 + 4 * math.sin(k * 0.9)), sy - s * k * 7, s * (2.5 + k * 0.9), DIM if k % 2 else DEEP)
random.seed(99)
# ---- the street: snow, ruts, kerbs, pools of lamplight
c.poly([P(-1, 0.6, 0), P(-1, 9, 0), P(1, 9, 0), P(1, 0.6, 0)], mix(B, K, 0.62))
for z in [0.62 * 1.09 ** k for k in range(30)]:
    c.line([P(-1, z, 0), P(1, z, 0)], DEEP, max(0.4, 1.3 / z))
for off, col, w in ((-112, ICE, 1.6), (-38, DIM, 1.0), (-32, K, 1.4), (-14, DIM, 1.0), (-8, K, 1.4), (-112 + 224, ICE, 1.6)):
    c.line([(VX + off / z + (W0 - W0) / z, VY + G0 / z) for z in [0.6 + k * 0.2 for k in range(42)]], col, w)
for _ in range(700):                                                    # drifted snow catching what light there is
    z = random.uniform(0.62, 6) ; x = random.uniform(-1, 1) * W0
    px, py = VX + x / z, VY + G0 / z
    c.line([(px, py), (px + random.uniform(3, 12) / z, py)], random.choice([ICE, WH, B, DIM, DIM]), max(0.4, 0.9 / z))
LAMPS = [(1, 0.92), (-1, 1.35), (1, 1.95), (-1, 2.8), (1, 4.0), (-1, 5.6)]
def lamp(side, z, lit=True):
    s = 1 / z; bx, by = VX + side * 118 / z, VY + G0 / z; ty = by - 285 * s
    if lit:
        for rx, col in ((52, mix(Y, K, 0.78)), (36, mix(Y, K, 0.6)), (20, mix(Y, K, 0.35))): c.ell(bx, by + 2 * s, rx * s, rx * 0.3 * s, 0, col)
        for r, col in ((30, mix(Y, K, 0.8)), (20, mix(Y, K, 0.62)), (12, mix(Y, K, 0.4))): c.circ(bx, ty - 9 * s, r * s, col)
    c.line([(bx, by), (bx, ty)], K, 4.4 * s + 0.6); c.line([(bx, by), (bx, ty)], DIM, 2.6 * s + 0.3); c.line([(bx - 0.6 * s, by), (bx - 0.6 * s, ty)], ICE, 0.5 * s + 0.2)
    c.rect(bx - 3.5 * s, by - 16 * s, bx + 3.5 * s, by, DIM, K, 0.4); c.line([(bx - 11 * s, ty + 12 * s), (bx + 11 * s, ty + 12 * s)], ICE, 1.6 * s + 0.3)      # ladder bar
    c.poly([(bx - 5 * s, ty), (bx - 8 * s, ty - 18 * s), (bx + 8 * s, ty - 18 * s), (bx + 5 * s, ty)], WARM if lit else K, ICE, 0.5 + 0.4 * s)
    if lit: c.poly([(bx, ty - 14 * s), (bx + 2.4 * s, ty - 6 * s), (bx, ty - 3 * s), (bx - 2.4 * s, ty - 6 * s)], WH)
    c.poly([(bx - 10 * s, ty - 18 * s), (bx, ty - 27 * s), (bx + 10 * s, ty - 18 * s)], K, ICE, 0.5 + 0.3 * s); c.line([(bx - 9 * s, ty - 19 * s), (bx, ty - 27.5 * s), (bx + 9 * s, ty - 19 * s)], WH, 1.0 * s + 0.3)
    return bx, by, ty, s
for side, z in LAMPS[::-1][:-1]: lamp(side, z)
# distant walkers with a lantern, then the lamplighter at the nearest lamp, which is not lit yet
c.person(VX - 22, VY + G0 / 3.2, 172 / 3.2, "man", DEEP, ICE, 1, R); c.person(VX - 8, VY + G0 / 3.2, 160 / 3.2, "woman", DEEP, ICE, -1, mix(R, K, 0.3)); c.circ(VX - 31, VY + G0 / 3.2 - 22, 2.2, Y)
c.person(VX + 46, VY + G0 / 1.9, 120 / 1.9, "child", DEEP, ICE, -1, G)
for k in range(14): c.ell(VX + 60 + k * 9, VY + G0 / 1.9 + 2 + k * 4.2, 2.6, 1.2, 0.4, K)                # the child's footprints
bx, by, ty, s = lamp(1, 0.92, lit=False)
lx0, lx1 = bx - 62, bx - 6                                              # ladder leaning on the bar
for dx in (0, 13): c.line([(lx0 + dx, by + 6), (lx1 + dx * 0.9, ty + 10)], K, 3.4); c.line([(lx0 + dx, by + 6), (lx1 + dx * 0.9, ty + 10)], mix(OR, K, 0.3), 1.9)
for k in range(1, 19):
    t = k / 19; x = lx0 + (lx1 - lx0) * t; y = by + 6 + (ty + 10 - by - 6) * t
    c.line([(x, y), (x + 13 - t * 1.3, y)], mix(OR, K, 0.3), 1.5)
fx, fy = lx0 + (lx1 - lx0) * 0.42 + 6, by + 6 + (ty + 10 - by - 6) * 0.42   # his feet, part-way up
RIM = ICE; m = 1.55
T = lambda dx, dy: (fx + dx * m, fy + dy * m)
for col, w in ((RIM, 8.4), (K, 6.6)): c.line([T(-3, 6), T(-7, -22)], col, w * m); c.line([T(5, -6), T(-2, -26)], col, w * m)
c.poly([T(-6, 6), T(4, 6), T(4, 10), T(-6, 10)], K, RIM, 0.8); c.poly([T(2, -6), T(11, -6), T(11, -2), T(2, -2)], K, RIM, 0.8)                  # boots on the rungs
c.poly([T(-15, -18), T(-12, -60), T(8, -62), T(9, -20), T(2, -12)], DEEP, RIM, 1.0)                                                             # greatcoat
for k in range(4): c.circ(*T(-1, -54 + k * 9), 1.3, Y)
c.poly([T(-15, -18), T(-24, -6), T(-12, -28)], DEEP, RIM, 0.9)                                                                                    # tails in the wind
hand = (bx - 14, ty + 30)
c.line([T(4, -54), T(16, -70), hand], RIM, 6.4 * m); c.line([T(4, -54), T(16, -70), hand], DEEP, 4.8 * m)                                        # arm up
c.line([hand, (bx - 2, ty - 5)], K, 2.6); c.line([hand, (bx - 2, ty - 5)], mix(OR, WH, 0.2), 1.4)                                                # the lighting pole
for r, col in ((9, mix(Y, K, 0.6)), (5.5, mix(Y, K, 0.3)), (3.2, Y), (1.5, WH)): c.circ(bx - 2, ty - 6, r, col)                                  # its flame, just touching
c.circ(*T(-1, -69), 7.2 * m, mix(R, WH, 0.55), K, 0.8); c.circ(*T(3, -70), 1.0, K)
c.poly([T(-9, -72), T(10, -73), T(6, -80), T(-6, -80)], DEEP, RIM, 0.9); c.line([T(4, -72.5), T(14, -71)], RIM, 2.2)                             # cap
c.line([T(-9, -61), T(8, -62)], R, 4.4 * m); c.line([T(-8, -60), T(-19, -50), T(-27, -54)], R, 3.4 * m)                                          # comforter
for k in range(5): c.line([T(-23 - k * 1.2, -52 - k * 0.6), T(-24 - k * 1.2, -46)], WH, 0.7)
c.robin(bx + 9, ty + 12, 13, WH, -1)                                    # on the ladder bar, watching
# falling snow, bigger near the eye
for _ in range(620):
    x, y = random.uniform(0, 400), random.uniform(0, 600); r = random.choice([0.45, 0.45, 0.6, 0.6, 0.8, 1.1, 1.5])
    c.circ(x, y, r, WH if r > 0.5 else ICE)
c.save()

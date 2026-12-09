"""Evening: a plate — how three dots get round the curve of the Earth, skipping between sea and ionosphere."""
import math, random
from common import *
random.seed(160)
OR = mix(Y, R, 0.5); DR = mix(R, K, 0.45); BR = mix(R, K, 0.65); ICE = mix(B, WH, 0.55); DB = mix(B, K, 0.5); BUFF = mix(Y, WH, 0.5); PINK = mix(R, WH, 0.45)
c = C(R)
EX, EY, RE = 200, 830, 400
def pol(r, deg): a = math.radians(deg); return (EX + r * math.sin(a), EY - r * math.cos(a))
def ring(r, d0=-40, d1=40, n=120): return [pol(r, d0 + (d1 - d0) * i / n) for i in range(n + 1)]
RD, RL, RF = RE + 66, RE + 124, RE + 236                                       # D, E and F layers (heights not to scale)
# ---- night coming on from the east: hatching thickens toward the upper right
for i in range(150):
    t = i / 149; x0 = 420 - 330 * t ** 1.5
    if random.random() < 0.25 + 0.75 * t: continue
    c.line([(x0 + random.uniform(-4, 4), -5), (x0 + 250, 250 - 0 * t)], K, 0.9 + 1.6 * (1 - t))
for i in range(60):
    t = i / 59; y0 = 250 * t ** 1.3
    if random.random() < 0.2 + 0.8 * t: continue
    c.line([(405, y0), (405 - 260 * (1 - t), y0 - 150 * (1 - t))], K, 0.8 + 1.4 * (1 - t))
for _ in range(170):                                              # first stars
    x, y = random.uniform(150, 400), random.uniform(0, 190)
    if (x - 150) / 250 + (190 - y) / 190 < random.uniform(0.6, 1.3): continue
    r = random.choice([0.5, 0.6, 0.8, 1.1]); c.circ(x, y, r, random.choice([WH, WH, Y]))
    if r > 1: c.line([(x - 4, y), (x + 4, y)], WH, 0.4); c.line([(x, y - 4), (x, y + 4)], WH, 0.4)
# ---- the setting sun in the west, its rays driving into the upper air
SX, SY = 14, 60
for i in range(46):
    a = -0.45 + 1.75 * i / 45; L = random.uniform(230, 470) * (1 - 0.35 * abs(i - 20) / 26)
    c.line([(SX + 50 * math.cos(a), SY + 50 * math.sin(a)), (SX + L * math.cos(a), SY + L * math.sin(a))], Y if i % 2 else OR, 1.1 if i % 2 else 0.7)
for r, col in ((58, OR), (50, Y), (40, mix(Y, WH, 0.5))): c.circ(SX, SY, r, col)
c.arc(SX, SY, 58, 0, 2 * math.pi, K, 0.7, n=80)
for r in (46, 33, 20): c.arc(SX, SY, r, -0.4, 1.9, OR, 0.6)
# ---- the layers
for r0, r1, n, col, szs, fade in ((RF - 20, RF + 22, 3000, Y, (0.7, 0.9, 1.3), 0.45), (RL - 9, RL + 9, 1300, WH, (0.6, 0.8, 1.0), 0.35), (RD - 6, RD + 6, 700, OR, (0.7, 0.9), 1.0)):
    for _ in range(n):
        d = random.uniform(-32, 32); t = (d + 32) / 64                         # 0 = sunlit west, 1 = dusk east
        if random.random() < fade * t ** 1.2: continue
        rr = random.triangular(r0, r1); x, y = pol(rr, d); s = random.choice(szs)
        c.circ(x, y, s, col)
        if s > 1.1: c.circ(x, y, s + 0.9, None, K, 0.35); c.line([(x - 0.8, y), (x + 0.8, y)], K, 0.4)
    c.dash(ring(r0 - 2), col, 0.6, 5, 4); c.dash(ring(r1 + 2), col, 0.6, 5, 4)
def arctext(r, d0, t, size, col, step, font="DejaVuSans-Bold.ttf"):
    for i, ch in enumerate(t):
        d = d0 + i * step; x, y = pol(r, d); c.rtext(x, y, ch, size, col, -d, font)
arctext(RF + 36, -7.2, "F  LAYER", 13, WH, 1.8); arctext(RL + 20, -15.5, "E  LAYER", 12, WH, 1.9); arctext(RD + 15, 3.5, "D LAYER  thins at dusk", 9.5, WH, 0.92, "DejaVuSans.ttf")
# ---- lower air: a pale band, clouds, the Earth
c.line(ring(RE + 9, -40, 40), PINK, 20)
for d, s in ((-17, 1.0), (-9, 1.3), (-2, 0.8), (6, 1.2), (13, 0.9), (20, 1.1), (-23, 0.8)):
    x, y = pol(RE + 14 + 6 * math.sin(d), d)
    for dx, dy, r in ((-7, 1, 3.4), (-2, -1.6, 4.6), (4, -0.6, 4), (9, 1.4, 2.8)): c.circ(x + dx * s, y + dy * s, r * s + 0.6, DR)
    for dx, dy, r in ((-7, 1, 3.4), (-2, -1.6, 4.6), (4, -0.6, 4), (9, 1.4, 2.8)): c.circ(x + dx * s, y + dy * s, r * s, WH)
c.circ(EX, EY, RE, B, K, 0.8)
for d in [i * 0.8 - 32 for i in range(81)]:                                    # swell on the surface
    x, y = pol(RE - 2.2, d); c.arc(x, y, 2.4, math.pi, 2 * math.pi, WH, 0.5, n=6)
c.circ(EX, EY, RE - 19, K)
bed = [pol(RE - 19 + 5 * math.sin(d * 0.55) + 3 * math.sin(d * 1.7 + 1) + (9 if abs(d) < 3 else 0) * math.cos(d * 0.52), d) for d in [i * 0.5 - 40 for i in range(161)]]
c.poly(bed + [pol(RE - 30, 40), pol(RE - 30, -40)], K)
c.dash([(x, y - 1.2) for x, y in bed[22:139]], Y, 1.0, 2.6, 2.2)                # the telegraph cable on the sea bed
for k in range(1, 9):                                                         # strata down into the Earth
    rr = RE - 24 - k * 11; col = (BR, OR, DR, R, BR, OR, DR, BR)[k - 1]
    c.line([pol(rr + 3 * math.sin(d * 0.6 + k), d) for d in [i * 0.5 - 40 for i in range(161)]], col, 0.7 + 0.25 * (k % 3))
    for d in [i * 1.1 - 34 + k * 0.4 for i in range(62)]:
        x, y = pol(rr + 3 * math.sin(d * 0.6 + k) - 4, d); c.line([(x, y), (x + 1.5, y + 3.5)], col, 0.45)
for d, fl in ((-14, 1), (-6, -1), (3, 1), (11, -1), (17, 1)):                    # fish
    x, y = pol(RE - 9 - 2 * fl, d); c.ell(x, y, 4, 1.6, math.radians(d), WH); c.poly([(x - fl * 3.6, y), (x - fl * 7, y - 2.4), (x - fl * 7, y + 2.4)], WH)
# ---- land at either end, and the stations
def frame(d, r=RE):
    ox, oy = pol(r, d); a = math.radians(d); ca, sa = math.cos(a), math.sin(a)
    return lambda u, v: (ox + u * ca + v * sa, oy + u * sa - v * ca)              # u along the ground eastward, v up
def landmass(d0, d1, hgt, col, seed):
    random.seed(seed); pts = [pol(RE - 22, d0)]
    n = 30
    for i in range(n + 1):
        t = i / n; d = d0 + (d1 - d0) * t
        pts.append(pol(RE + hgt * math.sin(math.pi * min(1, t * 1.25 if d0 > 0 else (1 - t) * 1.25) * 0.5) ** 0.6 * (0.8 + 0.25 * math.sin(t * 17)), d))
    pts.append(pol(RE - 22, d1)); c.poly(pts, col, K, 0.8)
    for i in range(2, n, 1):
        x, y = pts[i + 1]; c.line([(x, y + 1.5), (x + random.uniform(-2, 2), y + random.uniform(6, 15))], K, 0.5)
landmass(17.5, 40, 9, G, 3); landmass(-40, -18.5, 12, WH, 4)
P1 = frame(22); P0 = frame(-22)
# Poldhu: a ring of masts carrying an inverted cone of wires, power house, lit window
for u in (-20, -12, 12, 20):
    c.line([P1(u, 8), P1(u, 62)], K, 1.5 if abs(u) > 15 else 1.1)
    for v in range(14, 62, 8): c.line([P1(u - 2.2, v), P1(u + 2.2, v + 4)], K, 0.4)
    c.line([P1(u, 62), P1(u + (9 if u > 0 else -9), 8)], K, 0.4)
c.line([P1(-20, 60), P1(20, 60)], K, 0.8)
for i in range(15): c.line([P1(-19 + i * 2.7, 60), P1(0, 13)], WH if i % 2 else K, 0.5)
c.poly([P1(-9, 7), P1(-9, 17), P1(0, 23), P1(9, 17), P1(9, 7)], BUFF, K, 0.7); c.poly([P1(-11, 16), P1(0, 24), P1(11, 16)], DR, K, 0.6); c.poly([P1(-4, 9), P1(-4, 14), P1(1, 14), P1(1, 9)], Y, K, 0.4)
# Signal Hill: the house, the pole, the kite far up on its wire
c.poly([P0(-12, 10), P0(-12, 19), P0(4, 19), P0(4, 10)], BUFF, K, 0.7); c.poly([P0(-14, 19), P0(-9, 25), P0(1, 25), P0(6, 19)], DR, K, 0.6); c.poly([P0(-2, 11), P0(-2, 16), P0(2, 16), P0(2, 11)], Y, K, 0.4)
c.line([P0(9, 10), P0(9, 26)], K, 1.2)
kw = [P0(9 + 34 * t + 9 * math.sin(math.pi * t), 26 + 62 * t ** 1.4) for t in [i / 20 for i in range(21)]]
c.line(kw, K, 0.7); kx, ky = kw[-1]
hexp = [(kx + 9 * math.cos(i * math.pi / 3 + 0.5), ky - 6 + 9 * math.sin(i * math.pi / 3 + 0.5)) for i in range(6)]
c.poly(hexp, WH, K, 0.7)
for i in range(3): c.line([hexp[i], hexp[i + 3]], K, 0.5)
# ---- ships
for d, s in ((-12, 1.0), (3.5, 1.25), (12, 0.9)):
    F = frame(d)
    c.poly([F(-9 * s, 3.4 * s), F(10 * s, 3.4 * s), F(8 * s, 0), F(-8 * s, 0)], K, WH, 0.4); c.poly([F(-4 * s, 3.4 * s), F(-4 * s, 5.6 * s), F(4 * s, 5.6 * s), F(4 * s, 3.4 * s)], WH)
    for fu in (-2, 1.4): c.poly([F(fu * s, 5.6 * s), F(fu * s, 9.6 * s), F((fu + 1.6) * s, 9.6 * s), F((fu + 1.6) * s, 5.6 * s)], Y, K, 0.35)
    for mu in (-7, 7): c.line([F(mu * s, 3.4 * s), F(mu * s, 11 * s)], K, 0.5)
    for i in range(12): t = i / 11; c.circ(*F(-1 * s + 16 * s * t, 11 * s + 3 * s * t ** 0.5 + random.uniform(-0.6, 0.6)), 0.9 + 1.5 * t, K if i % 2 else DR)
# ---- the rays
def wave(p, q, col, w=1.2, amp=3.2, lam=11.0, case=K):
    L = math.hypot(q[0] - p[0], q[1] - p[1]); n = int(L / 1.2); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
    pts = [(p[0] + ux * L * i / n - uy * amp * math.sin(2 * math.pi * L * i / n / lam), p[1] + uy * L * i / n + ux * amp * math.sin(2 * math.pi * L * i / n / lam)) for i in range(n + 1)]
    if case: c.line(pts, case, w + 1.3)
    c.line(pts, col, w)
    a = math.atan2(uy, ux); c.poly([(q[0] + 2 * ux, q[1] + 2 * uy), (q[0] + 7 * math.cos(a + 2.6), q[1] + 7 * math.sin(a + 2.6)), (q[0] + 7 * math.cos(a - 2.6), q[1] + 7 * math.sin(a - 2.6))], col, case, 0.5)
src = P1(0, 60)
for d, L in ((50, 330), (36, 370), (22, 400)):                                  # steep rays go straight through, lost to space
    a = math.radians(-90 - d + 22); q = (src[0] + L * math.cos(a), src[1] + L * math.sin(a)); c.dash([src, q], WH, 0.8, 4, 3)
    c.poly([q, (q[0] - 6 * math.cos(a + 0.4), q[1] - 6 * math.sin(a + 0.4)), (q[0] - 6 * math.cos(a - 0.4), q[1] - 6 * math.sin(a - 0.4))], WH)
hopsF = [src, pol(RF - 14, 11), pol(RE + 1, 0), pol(RF - 14, -11), P0(9, 26)]   # two long hops off the F layer
for p, q in zip(hopsF, hopsF[1:]): wave(p, q, Y, 1.1, 2.6, 13.0)
hopsE = [src, pol(RL - 4, 14.7), pol(RE + 1, 7.3), pol(RL - 4, 0), pol(RE + 1, -7.3), pol(RL - 4, -14.4), kw[-3]]   # three short hops off the E layer
for p, q in zip(hopsE, hopsE[1:]): wave(p, q, WH, 1.4)
for p in hopsE[1:-1] + hopsF[1:-1]: c.circ(p[0], p[1], 3.6, None, K, 0.8); c.circ(p[0], p[1], 2.4, R, WH, 0.8)
gw = [pol(RE + 5 + 1.6 * math.sin(d * 3.2), d) for d in [20 - i * 0.25 for i in range(110)]]   # ground wave hugging the sea, dying out
for i in range(0, 106, 3):
    t = i / 106; c.line(gw[i:i + 3], K, 1.6 * (1 - t) + 0.3) if random.random() > t * 0.9 else None
p, q = hopsE[-2], hopsE[-1]                                                     # the motif: three dots on the last leg down
for t in (0.36, 0.5, 0.64):
    x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t; c.circ(x, y, 5.2, K); c.circ(x, y, 3.8, WH)
# ---- scale of degrees on the Earth, labels, title
c.text(326, 500, "POLDHU", 10, WH, "DejaVuSans-Bold.ttf"); c.text(72, 500, "SIGNAL HILL", 10, WH, "DejaVuSans-Bold.ttf")
c.text(200, 262, "sky wave", 10, WH, "DejaVuSerif.ttf"); c.text(250, 404, "ground wave", 9.5, K, "DejaVuSerif.ttf")
c.text(200, 548, "ROUND  THE  CURVE", 15, WH, "DejaVuSerif-Bold.ttf")
c.text(200, 568, "three dots, Cornwall to Newfoundland", 10, Y, "DejaVuSerif.ttf")
c.text(200, 585, "heights and curvature not to scale", 9, PINK, "DejaVuSans.ttf")
c.save()

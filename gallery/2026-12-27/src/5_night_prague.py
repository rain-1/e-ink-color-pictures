"""Night: an observer on a tower over snowed roofs; Mars, Jupiter and Saturn strung along the ecliptic, ellipses in mind."""
import math, random
from common import *
random.seed(1571)
DEEP = mix(B, K, 0.72)
c = C(vgrad([(0, K), (0.36, K), (0.6, mix(B, K, 0.62)), (0.76, mix(B, K, 0.22)), (1, B)]))
for _ in range(2600):                                                     # the Milky Way, slantwise
    t = random.random(); x, y = 40 + 380 * t + random.gauss(0, 26), 20 + 300 * t * t + random.gauss(0, 24)
    c.circ(x, y, random.choice([0.3, 0.3, 0.4, 0.55]), random.choice([DIM, DIM, B, ICE]))
for _ in range(520): c.circ(random.uniform(0, 400), random.uniform(0, 420), random.choice([0.3, 0.4, 0.4, 0.6, 0.9]), random.choice([WH, WH, ICE, B]))
# what he sees with the mind's eye: ellipses round a common focus, the radius sweeping
FX, FY = 286, 104
for a, e, w, col in ((34, 0.2, 1.1, 0), (62, 0.3, -0.5, 1), (100, 0.25, 0.4, 0), (150, 0.33, -0.2, 1)):
    b = a * math.sqrt(1 - e * e); pts = []
    for i in range(121):
        Ea = i * 6.2832 / 120; u, v = a * (math.cos(Ea) - e), b * math.sin(Ea)
        pts.append((FX + u * math.cos(w) - v * math.sin(w), FY + (u * math.sin(w) + v * math.cos(w)) * 0.8))
    c.line(pts, B if col else ICE, 0.7 if col else 0.5)
    c.circ(*pts[int(a) % 120], 2.2, WH if col else ICE)
for k in range(7):
    Ea = 2.2 + k * 0.16; a, e, w = 100, 0.25, 0.4; b = a * math.sqrt(1 - e * e); u, v = a * (math.cos(Ea) - e), b * math.sin(Ea)
    c.line([(FX, FY), (FX + u * math.cos(w) - v * math.sin(w), FY + (u * math.sin(w) + v * math.cos(w)) * 0.8)], B, 0.6)
for k in range(12): a = k * math.pi / 6; c.line([(FX + 4 * math.cos(a), FY + 4 * math.sin(a)), (FX + 8 * math.cos(a), FY + 8 * math.sin(a))], Y, 0.6)
c.circ(FX, FY, 4, Y)
# the planets on the ecliptic (an invented evening): thin moon, Saturn, Jupiter and his four, Mars
ecl = lambda t: (130 + 250 * t, 296 - 130 * t + 62 * t * t)
for i in range(60):
    x, y = ecl(i / 59 * 1.06 - 0.03); c.circ(x, y, 0.5, DIM)
mx, my = ecl(0.92); c.circ(mx, my, 20, WH); c.circ(mx - 8, my - 4, 19, K); c.circ(mx - 2, my - 1, 19, None, B, 0.5)
sx, sy = ecl(0.68); c.ell(sx, sy, 11, 3.2, -0.4, None, Y, 1.0); c.circ(sx, sy, 4.2, Y)
jx, jy = ecl(0.42); c.circ(jx, jy, 8, B); c.circ(jx, jy, 5, WH)
for d in (-19, -12, 11, 16): c.circ(jx + d, jy - d * 0.42, 1.0, WH)
for L, a in ((15, 0), (15, 1.571)): c.line([(jx - L * math.cos(a), jy - L * math.sin(a)), (jx + L * math.cos(a), jy + L * math.sin(a))], ICE, 0.4)
ax, ay = ecl(0.16); c.circ(ax, ay, 7, mix(R, K, 0.5)); c.circ(ax, ay, 4.2, R); c.circ(ax - 1, ay - 1, 1.2, mix(R, Y, 0.5))
for lab, (x, y) in (("♂", (ax + 12, ay - 8)), ("♃", (jx + 14, jy + 11)), ("♄", (sx + 15, sy + 9))): c.text(x + 3, y, lab, 11.5, WH, SAN)
# ---- far skyline: spires against the last blue
sky = [(0, 600), (0, 452)]
x = 0
while x < 400:
    w = random.uniform(10, 26); h = random.uniform(0, 22); sky += [(x, 452 - h), (x + w * 0.5, 452 - h - random.choice([4, 8, 8, 30, 46]) * (1 if w < 16 else 0.3)), (x + w, 452 - h)]; x += w
c.poly(sky + [(400, 600)], K)
for tx in (218, 244):                                                     # twin-spired church
    c.poly([(tx - 7, 470), (tx - 7, 414), (tx, 372), (tx + 7, 414), (tx + 7, 470)], K, DIM, 0.6)
    for s in (-1, 1): c.poly([(tx + s * 7, 416), (tx + s * 5, 400), (tx + s * 9, 416)], K, DIM, 0.4)
    c.line([(tx, 372), (tx, 362)], ICE, 0.6); c.circ(tx, 366, 1.2, Y); c.poly([(tx - 2, 428), (tx + 2, 428), (tx + 2, 438), (tx - 2, 438)], Y)
c.poly([(325, 470), (325, 424), (339, 396), (353, 424), (353, 470)], K, DIM, 0.6); c.ell(339, 398, 9, 11, 0, K, DIM, 0.6); c.line([(339, 388), (339, 374)], ICE, 0.7)
# ---- roofs, row on row, snow on every slope
def house(x, base, w, h, rh, lit):
    c.poly([(x, base), (x, base - h), (x + w, base - h), (x + w, base)], K if base < 600 else DEEP, B, 0.6)
    c.poly([(x - 3, base - h), (x + w * 0.5, base - h - rh), (x + w + 3, base - h)], mix(B, WH, 0.35), K, 0.6)
    c.poly([(x - 3, base - h), (x + w * 0.5, base - h - rh), (x + w * 0.5, base - h)], WH)
    for r in range(1, int(rh // 5)):
        yy = base - h - rh + r * 5; hw = (w * 0.5 + 3) * r * 5 / rh
        c.line([(x + w * 0.5 - hw + 1, yy), (x + w * 0.5 + hw - 1, yy)], B, 0.45)
    cx = x + w * random.choice([0.22, 0.75])
    c.poly([(cx - 2.5, base - h - rh * 0.35), (cx - 2.5, base - h - rh - 2), (cx + 2.5, base - h - rh - 2), (cx + 2.5, base - h - rh * 0.35)], K, DIM, 0.5); c.line([(cx - 3.4, base - h - rh - 2.6), (cx + 3.4, base - h - rh - 2.6)], WH, 1.3)
    if lit:
        for i in range(9): c.circ(cx + 2.4 * math.sin(i * 0.8) + i * 0.7, base - h - rh - 6 - i * 3.3, 1.1 + i * 0.12, DIM if i % 2 else B)
    for i in range(int((w - 6) // 11)):
        for j in range(int(h // 15)):
            wx, wy = x + 5 + i * 11, base - h + 5 + j * 15
            on = random.random() < (0.45 if lit else 0.12)
            c.poly([(wx, wy), (wx + 5.5, wy), (wx + 5.5, wy + 8), (wx, wy + 8)], Y if on else DEEP, K, 0.4); c.line([(wx + 2.75, wy), (wx + 2.75, wy + 8)], K, 0.4)
for base, hs in ((500, (30, 46)), (546, (36, 54)), (604, (44, 64))):
    x = random.uniform(-30, -5)
    while x < 400:
        w = random.uniform(34, 58)
        if not (base < 590 and 40 < x + w / 2 < 124): house(x, base, w, random.uniform(*hs), random.uniform(18, 30), random.random() < 0.6)
        x += w + random.uniform(-2, 6)
# ---- the tower and the observer
TX = 82
c.poly([(TX - 26, 600), (TX - 24, 318), (TX + 24, 318), (TX + 26, 600)], DEEP, ICE, 0.8)
c.poly([(TX - 26, 600), (TX - 24, 318), (TX - 6, 318), (TX - 7, 600)], K)
for j in range(24):
    yy = 326 + j * 12; c.line([(TX - 24, yy), (TX + 24, yy)], B, 0.5)
    for i in range(5): c.line([(TX - 24 + i * 12 + (6 if j % 2 else 0), yy), (TX - 24 + i * 12 + (6 if j % 2 else 0), yy + 12)], B, 0.5)
c.line([(TX + 23, 320), (TX + 25, 600)], ICE, 0.7)
for wy, on in ((350, 1), (398, 0), (446, 1), (496, 1)):
    c.poly([(TX - 5, wy + 18), (TX - 5, wy + 5), (TX, wy), (TX + 5, wy + 5), (TX + 5, wy + 18)], Y if on else DEEP, DIM, 0.6); c.line([(TX, wy + 2), (TX, wy + 18)], K, 0.5); c.line([(TX - 5, wy + 10), (TX + 5, wy + 10)], K, 0.5)
c.poly([(TX - 34, 318), (TX + 34, 318), (TX + 30, 310), (TX - 30, 310)], K, ICE, 0.7); c.line([(TX - 33, 309), (TX + 33, 309)], WH, 1.6)    # gallery
for i in range(12): c.line([(TX - 33 + i * 6, 309), (TX - 33 + i * 6, 296)], ICE, 0.6)
c.line([(TX - 34, 296), (TX + 34, 296)], ICE, 1.0)
c.poly([(TX - 15, 310), (TX - 15, 262), (TX + 15, 262), (TX + 15, 310)], DEEP, ICE, 0.7); c.poly([(TX - 4, 310), (TX - 4, 290), (TX, 285), (TX + 4, 290), (TX + 4, 310)], Y, K, 0.5)
c.poly([(TX - 19, 262), (TX - 12, 238), (TX - 5, 228), (TX, 196), (TX + 5, 228), (TX + 12, 238), (TX + 19, 262)], DEEP, ICE, 0.7)
c.poly([(TX - 19, 262), (TX - 12, 238), (TX - 5, 228), (TX, 196), (TX - 1, 228), (TX - 5, 240), (TX - 8, 262)], WH); c.line([(TX, 196), (TX, 180)], ICE, 0.8); c.circ(TX, 184, 2, Y)
# the man, the quadrant, and a lantern
px, py = TX + 22, 296
c.poly([(px - 5, py + 13), (px - 4, py - 6), (px + 4, py - 6), (px + 6, py + 13)], mix(R, K, 0.45), ICE, 0.5); c.circ(px, py - 10, 3.4, BUFF, K, 0.5)
c.poly([(px - 4.5, py - 11), (px, py - 17), (px + 4.5, py - 11)], K, ICE, 0.5)
c.line([(px + 3, py - 3), (px + 11, py - 9)], BUFF, 1.4)
qa = math.atan2(ecl(0.16)[1] - (py - 9), ecl(0.16)[0] - (px + 11))
qx, qy = px + 11, py - 9
c.line([(qx, qy), (qx + 22 * math.cos(qa), qy + 22 * math.sin(qa))], Y, 1.3); c.line([(qx, qy), (qx + 22 * math.cos(qa + 1.2), qy + 22 * math.sin(qa + 1.2))], Y, 1.0)
c.line([(qx + 22 * math.cos(qa + t), qy + 22 * math.sin(qa + t)) for t in [i * 0.1 for i in range(13)]], Y, 1.0)
c.line([(qx, qy), (qx, qy + 16)], ICE, 0.4); c.circ(qx, qy + 16, 1.1, ICE)
for i in range(1, 4): c.circ(qx + (22 + i * 9) * math.cos(qa), qy + (22 + i * 9) * math.sin(qa), 0.45, Y)                  # line of sight to Mars
c.circ(TX - 22, 290, 6, mix(Y, R, 0.3)); c.circ(TX - 22, 290, 3.4, Y, K, 0.5); c.line([(TX - 22, 296), (TX - 22, 284)], K, 0.5)
# snow in the air, one gold crystal among it
for _ in range(120): c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([0.7, 1.0, 1.3]), WH)
crystal(c, 150, 236, 15, 9, Y, mix(Y, WH, 0.5), None); crystal(c, 196, 372, 8, 2, ICE); crystal(c, 30, 150, 9, 6, ICE); crystal(c, 372, 330, 10, 14, WH)
c.save()

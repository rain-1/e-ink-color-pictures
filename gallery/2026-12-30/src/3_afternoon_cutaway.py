"""Afternoon: the great reflector in section — dome, yoke, truss, mirror, the path of the light, and the people who keep it."""
import math, random
from common import *
rnd = random.Random(100)
ST = mix(B, WH, 0.5); STD = mix(B, K, 0.45); ICE = mix(B, WH, 0.75); CON = mix(K, WH, 0.62); DG = mix(G, K, 0.5); LG = mix(G, WH, 0.55)
BR = mix(mix(Y, R, 0.5), K, 0.45); BUFF = mix(Y, WH, 0.55); OR = mix(Y, R, 0.5)
c = C(G)
CX, CY, RO, RI, FL = 200, 250, 172, 163, 470
def arc(r, a0, a1, n=60): return [(CX + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), CY - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
# ---- sky in the corners: afternoon sun, drawn clouds, swifts
for i in range(40):
    a = math.pi * i / 39 * 0.5; L = 78 if i % 2 else 60
    c.line([(0 + 30 * math.cos(a), 0 + 30 * math.sin(a)), (L * math.cos(a), L * math.sin(a))], Y, 1.2)
c.circ(0, 0, 26, Y, K, 0.6)
def cloud(x, y, s):
    bl = [(0, 0, 13), (14, -6, 15), (30, -2, 12), (42, 3, 9), (-13, 4, 9), (18, 5, 12)]
    for dx, dy, r in bl: c.circ(x + dx * s, y + dy * s, r * s + 0.8, K)
    for dx, dy, r in bl: c.circ(x + dx * s, y + dy * s, r * s, WH)
    for i in range(7): c.line([(x - 16 * s + i * 8 * s, y + 9 * s), (x - 10 * s + i * 8 * s, y + 5 * s)], LG, 0.5)
cloud(92, 38, 0.9); cloud(312, 26, 0.75); cloud(18, 150, 0.6); cloud(372, 196, 0.6)
for x, y, s in ((150, 22, 1), (168, 34, 0.8), (352, 84, 1), (40, 96, 0.9), (366, 120, 0.7)):
    c.line([(x - 6 * s, y - 2 * s), (x - 2 * s, y - 3 * s), (x, y), (x + 2 * s, y - 3 * s), (x + 6 * s, y - 2 * s)], K, 0.8)
# ---- pines outside the walls, and the ground
def pine(x, base, h):
    c.line([(x, base), (x, base - h)], BR, 1.6)
    for i in range(int(h / 4)):
        y = base - h + i * 4 + 3; w = 2 + i * 1.25
        c.poly([(x - w, y + 3), (x, y - 4), (x + w, y + 3)], DG if i % 2 else mix(G, K, 0.3), K, 0.35)
for x, h in ((6, 120), (22, 80), (394, 130), (380, 86), (12, 50), (388, 46)): pine(x, FL, h)
c.poly([(0, FL), (400, FL), (400, 600), (0, 600)], DG)
for _ in range(160):
    x = rnd.choice([rnd.uniform(0, 48), rnd.uniform(350, 400)]); y = rnd.uniform(FL + 4, 600)
    c.ell(x, y, rnd.uniform(2, 6), rnd.uniform(1, 3), rnd.uniform(-0.3, 0.3), rnd.choice([K, G, BR]))
# ---- interior: far wall of dome and drum, white, ribbed in green
c.poly(arc(RI, 0, 180) + [(CX - RI, 600), (CX + RI, 600)], WH)
for lon in range(-80, 81, 10):
    s = math.sin(math.radians(lon))
    c.line([(CX + RI * s * math.cos(math.radians(e)), CY - RI * math.sin(math.radians(e))) for e in range(0, 91, 5)], G, 0.7)
    c.line([(CX + RI * s, CY), (CX + RI * s, FL)], LG, 0.5)
for e in range(10, 90, 10):
    y = CY - RI * math.sin(math.radians(e)); w = RI * math.cos(math.radians(e)); c.line([(CX - w, y), (CX + w, y)], G, 0.6)
for wx in (118, 160, 240, 282):                                   # windows in the drum
    c.poly([(wx - 9, 392), (wx + 9, 392), (wx + 9, 356), (wx - 9, 356)], G, K, 0.7); c.line([(wx, 356), (wx, 392)], K, 0.5); c.line([(wx - 9, 374), (wx + 9, 374)], K, 0.5)
c.line([(37, 306), (363, 306)], K, 1.0); c.line([(37, 296), (363, 296)], K, 0.6)    # gallery rail
for x in range(40, 364, 8): c.line([(x, 296), (x, 306)], K, 0.4)
c.poly([(304, 366), (334, 366), (334, 324), (304, 324)], WH, K, 0.8); c.spiral(319, 345, 11, B, R, 0.5, 0.7, 0.4)   # wall chart: the pinwheel
# ---- basement: store, clock drive, darkroom
c.poly([(37, FL), (363, FL), (363, 600), (37, 600)], BUFF)
for y in range(FL + 16, 600, 12):
    c.line([(37, y), (363, y)], WH, 0.5)
    for x in range(40 + (y // 12 % 2) * 12, 363, 24): c.line([(x, y), (x, y - 12)], WH, 0.5)
for sx in (100, 132):                                              # shelves of plate boxes
    for sy in (500, 522, 544, 566):
        c.line([(sx, sy), (sx + 28, sy)], K, 0.8)
        for i in range(6): c.poly([(sx + 2 + i * 4.3, sy), (sx + 5.4 + i * 4.3, sy), (sx + 5.4 + i * 4.3, sy - 15), (sx + 2 + i * 4.3, sy - 15)], rnd.choice([R, B, BR, G, K, Y]), K, 0.3)
gx, gy = 208, 548                                                  # clock drive: worm wheel, pinion, falling weight
for i in range(48):
    a = 2 * math.pi * i / 48; c.line([(gx + 30 * math.cos(a), gy + 30 * math.sin(a)), (gx + 35 * math.cos(a), gy + 35 * math.sin(a))], K, 1.5)
c.circ(gx, gy, 31, OR, K, 0.8); c.circ(gx, gy, 23, BUFF, K, 0.6)
for i in range(6): a = math.pi * i / 3; c.line([(gx, gy), (gx + 24 * math.cos(a), gy + 24 * math.sin(a))], OR, 3.5); c.line([(gx, gy), (gx + 24 * math.cos(a), gy + 24 * math.sin(a))], K, 0.4)
c.circ(gx, gy, 6, K); c.circ(gx + 43, gy - 14, 10, Y, K, 0.8); c.circ(gx + 43, gy - 14, 3, K)
c.line([(gx + 43, gy - 24), (gx + 43, FL)], K, 2.2); c.line([(176, FL), (176, 520)], K, 0.6); c.poly([(170, 520), (182, 520), (182, 546), (170, 546)], K); c.poly([(172, 523), (175, 523), (175, 543), (172, 543)], CON)
c.poly([(268, 498), (312, 498), (312, 600), (268, 600)], K)        # darkroom, red-lit
c.circ(290, 510, 5, R); [c.line([(290, 510), (290 + 16 * math.cos(a), 510 + 16 * math.sin(a))], R, 0.5) for a in (0.4, 0.9, 1.57, 2.2, 2.7)]
c.line([(270, 534), (310, 534)], WH, 0.5); [c.poly([(274 + i * 9, 535), (281 + i * 9, 535), (281 + i * 9, 545), (274 + i * 9, 545)], mix(R, K, 0.3), WH, 0.4) for i in range(4)]
c.poly([(272, 578), (308, 578), (308, 572), (272, 572)], mix(R, WH, 0.3))
# ---- concrete: piers, floor slab, drum walls, dome shell in section
def conc(pts):
    c.poly(pts, WH, K, 0.9)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    for k in range(int(-(y1 - y0)), int(x1 - x0), 4):                 # 45-degree section hatching, clipped to the box
        a = max(0, -k); b = min(y1 - y0, x1 - x0 - k)
        if b > a: c.line([(x0 + k + a, y0 + a), (x0 + k + b, y0 + b)], K, 0.4)
    for _ in range(int((x1 - x0) * (y1 - y0) / 160)):
        x, y = rnd.uniform(x0 + 3, x1 - 3), rnd.uniform(y0 + 3, y1 - 3); c.poly([(x, y), (x + 3, y - 1.5), (x + 1, y + 2.5)], WH, K, 0.4)
conc([(48, 280), (100, 280), (100, 600), (48, 600)]); conc([(302, 442), (350, 442), (350, 600), (302, 600)])
conc([(28, FL), (372, FL), (372, FL + 9), (28, FL + 9)])
conc([(28, CY), (37, CY), (37, 600), (28, 600)]); conc([(363, CY), (372, CY), (372, 600), (363, 600)])
for a0, a1 in ((0, 24), (90, 180)):
    c.poly(arc(RO, a0, a1) + arc(RI, a1, a0), WH, K, 0.9)
    for a in range(a0, a1, 3): c.line([arc(RI, a, a, 1)[0], arc(RO, a + 2, a + 2, 1)[0]], K, 0.5)
c.poly(arc(RO + 7, 92, 150) + arc(RO + 2, 150, 92), ICE, K, 0.8)   # the shutter, rolled back
c.line([(CX, CY - RO), (CX, CY - RO - 16)], K, 1.0); c.poly([(CX, CY - RO - 16), (CX + 14, CY - RO - 12), (CX, CY - RO - 8)], R, K, 0.4)
# ---- telescope. T(u, v): u along the tube axis toward the sky, v across
AX = math.radians(62); ax, ay = math.cos(AX), -math.sin(AX); TX, TY = 200, 345
def T(u, v): return (TX + u * ax - v * ay, TY + u * ay + v * ax)
YA = math.radians(33); yx, yy = math.cos(YA), math.sin(YA)
def Yk(u, v): return (TX + u * yx - v * yy, TY + u * yy + v * yx)
def beam(u0, u1, col, hw=10):
    c.poly([Yk(u0, -hw), Yk(u1, -hw), Yk(u1, hw), Yk(u0, hw)], col, K, 0.9)
    c.line([Yk(u0, -hw + 3), Yk(u1, -hw + 3)], K, 0.4); c.line([Yk(u0, hw - 3), Yk(u1, hw - 3)], K, 0.4)
    n = int(abs(u1 - u0) / 9)
    for i in range(1, n): u = u0 + (u1 - u0) * i / n; c.circ(*Yk(u, -hw + 1.5), 0.6, K); c.circ(*Yk(u, hw - 1.5), 0.6, K); (i % 2) and c.circ(*Yk(u, 0), 3.2, WH, K, 0.4)
beam(-150, 150, STD)                                               # far yoke arm
for v in (-24, -12, 12, 24):                                       # light: in from the sky, back up to the diagonal, out to the eye
    c.line([T(262, v), T(-57 + v * v * 0.004, v)], R, 0.8); c.line([T(-57 + v * v * 0.004, v), T(112, v * 0.1)], OR, 0.7)
c.poly([T(-88, -33), T(-66, -33), T(-66, 33), T(-88, 33)], STD, K, 0.9)                  # mirror cell
for v in range(-27, 30, 9): c.circ(*T(-77, v), 1.6, ICE, K, 0.3)
surf = [T(-59 + 0.007 * v * v, v) for v in range(-28, 29, 2)]
c.poly([T(-67, -28)] + surf + [T(-67, 28)], ICE, K, 0.7); c.line(surf, B, 1.4)                # the concave disc
for v in (-30, 30): c.poly([T(-66, v - 2), T(22, v - 2), T(22, v + 2), T(-66, v + 2)], ST, K, 0.6)   # lower tube, cut open
for u in (-44, -22): c.line([T(u, -28), T(u, -22)], K, 0.8); c.line([T(u, 28), T(u, 22)], K, 0.8)
c.poly([T(-12, -34), T(14, -34), T(14, 34), T(-12, 34)], ST, K, 0.9); c.circ(*T(1, 0), 11, STD, K, 0.8); c.circ(*T(1, 0), 4, Y, K, 0.5)
for i in range(4):                                                 # open truss
    u0, u1 = 14 + i * 28, 42 + i * 28
    for a, b in (((u0, -30), (u1, 30)), ((u0, 30), (u1, -30))): c.line([T(*a), T(*b)], K, 2.0); c.line([T(*a), T(*b)], ST, 1.0)
    c.poly([T(u1 - 2, -32), T(u1 + 2, -32), T(u1 + 2, 32), T(u1 - 2, 32)], ST, K, 0.6)
for v in (-30, 30): c.line([T(14, v), T(128, v)], K, 2.4); c.line([T(14, v), T(128, v)], ST, 1.2)
c.line([T(112, -30), T(112, 30)], K, 0.6); c.poly([T(106, -5), T(118, 5), T(119, 3.5), T(107, -6.5)], K); c.line([T(106.5, -4), T(117.5, 5)], ICE, 1.0)
c.line([T(112, 0), T(112, 40)], OR, 0.7); c.poly([T(109, 30), T(115, 30), T(115, 42), T(109, 42)], K)
beam(-150, -112, ST); beam(112, 150, ST)                           # near arm, broken away
for u, s in ((-112, 1), (112, -1)): c.line([Yk(u, -10), Yk(u + 3 * s, -4), Yk(u - 2 * s, 2), Yk(u + 3 * s, 10)], R, 0.9)
for u in (-150, 150): c.circ(*Yk(u, 0), 14, ST, K, 0.9); c.circ(*Yk(u, 0), 8, STD, K, 0.6); c.circ(*Yk(u, 0), 2.5, Y)
# ---- platform, ladders, people
def person(x, y, h, coat, hat=None, arm=None):
    c.line([(x - h * 0.08, y), (x - h * 0.05, y - h * 0.45)], K, h * 0.1); c.line([(x + h * 0.1, y), (x + h * 0.05, y - h * 0.45)], K, h * 0.1)
    c.poly([(x - h * 0.15, y - h * 0.42), (x + h * 0.15, y - h * 0.42), (x + h * 0.13, y - h * 0.8), (x - h * 0.13, y - h * 0.8)], coat, K, 0.4)
    if arm: c.line([(x + arm[0] * h * 0.1, y - h * 0.75), (x + arm[0] * h * 0.38, y - h * arm[1])], K, h * 0.11); c.line([(x + arm[0] * h * 0.1, y - h * 0.75), (x + arm[0] * h * 0.38, y - h * arm[1])], coat, h * 0.06)
    c.circ(x, y - h * 0.9, h * 0.1, mix(OR, WH, 0.55), K, 0.4)
    if hat: c.poly([(x - h * 0.14, y - h * 0.94), (x + h * 0.14, y - h * 0.94), (x + h * 0.08, y - h * 1.05), (x - h * 0.08, y - h * 1.05)], hat)
c.poly([(292, 285), (363, 285), (363, 289), (292, 289)], BR, K, 0.6); c.line([(300, 289), (363, 322)], K, 1.2); c.line([(330, 289), (363, 306)], K, 0.8)
c.line([(292, 285), (292, 268)], K, 0.8); c.line([(292, 268), (363, 268)], K, 0.6)
for lx, y0, y1 in ((354, 289, FL), (60, 280, 232)):
    c.line([(lx - 4, y0), (lx - 4, y1)], K, 0.8); c.line([(lx + 4, y0), (lx + 4, y1)], K, 0.8)
    for y in range(int(min(y0, y1)) + 4, int(max(y0, y1)), 6): c.line([(lx - 4, y), (lx + 4, y)], K, 0.6)
person(302, 285, 26, B, K, (-1, 0.82)); person(354, 400, 24, R, None, (-1, 1.0))
person(128, FL, 27, WH, Y, (1, 0.6)); person(252, FL, 26, B, Y, (-1, 0.95)); person(236, 598, 26, BR, None, (-1, 0.7))
c.poly([(138, FL), (168, FL), (168, 452), (138, 452)], R, K, 0.6); c.circ(144, FL - 2, 3, K); c.circ(162, FL - 2, 3, K); c.poly([(142, 452), (164, 452), (160, 444), (146, 444)], ICE, K, 0.4)
c.poly([(70, 232), (98, 232), (98, 236), (70, 236)], BR, K, 0.5); person(84, 232, 22, G, Y, (1, 0.5))
# ---- labels
def label(x, y, t, tx, ty, anchor="lm"):
    c.line([(x, y), (tx, ty)], K, 0.6); c.circ(x, y, 1.6, K)
    f_w = len(t) * 6.3 + 6; x0 = tx if anchor == "lm" else tx - f_w
    c.poly([(x0, ty - 7), (x0 + f_w, ty - 7), (x0 + f_w, ty + 7), (x0, ty + 7)], WH, K, 0.5)
    c.text(x0 + f_w / 2, ty, t, 9, K, font="DejaVuSans-Bold.ttf")
label(*T(-62, 0), "MIRROR", 60, 452); label(*T(84, -30), "TRUSS", 118, 208); label(*Yk(-70, 0), "YOKE", 64, 330)
label(*T(112, 0), "FLAT", 262, 178, "rm"); label(248, 150, "SLIT", 300, 100); label(gx, gy - 31, "CLOCK", 226, 496)
c.save()

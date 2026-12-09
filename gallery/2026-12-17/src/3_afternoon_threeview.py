"""Afternoon: the machine laid out as a draughtsman would have it — front, plan and side, on blueprint."""
import math, random
from common import *
random.seed(605)
ICE = mix(B, WH, 0.55); FAB = mix(B, WH, 0.22); GRID = mix(B, WH, 0.16); DEEP = mix(B, K, 0.35)
SANS = "DejaVuSans-Bold.ttf"; MONO = "DejaVuSansMono-Bold.ttf"
c = C(B)
for i in range(0, 401, 11):
    c.line([(i, 0), (i, 600)], GRID if i % 55 else ICE, 0.4 if i % 55 else 0.35)
for j in range(0, 601, 11):
    c.line([(0, j), (400, j)], GRID if j % 55 else ICE, 0.4 if j % 55 else 0.35)
c.rect(6, 6, 394, 594, None, WH, 1.4); c.rect(10, 10, 390, 590, None, WH, 0.5)
SC = 27.5
fills = {"wing": FAB, "elev": FAB, "rudder": FAB, "pilot": WH, "engine": ICE}
def dim(p, q, txt, tx=None, ty=None, off=0):
    c.line([p, q], Y, 0.6)
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    for e, sg in ((p, 1), (q, -1)):
        c.poly([e, (e[0] + sg * 6 * math.cos(a) - 1.8 * math.sin(a), e[1] + sg * 6 * math.sin(a) + 1.8 * math.cos(a)),
                (e[0] + sg * 6 * math.cos(a) + 1.8 * math.sin(a), e[1] + sg * 6 * math.sin(a) - 1.8 * math.cos(a))], Y)
        c.line([(e[0] - 4 * math.sin(a), e[1] + 4 * math.cos(a)), (e[0] + 4 * math.sin(a), e[1] - 4 * math.cos(a))], Y, 0.5)
    mx, my = (tx, ty) if tx else ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 7 + off)
    w = len(txt) * 3.1 + 3
    c.rect(mx - w, my - 5.5, mx + w, my + 5.5, B); c.text(mx, my, txt, 9.5, Y, font=MONO)
def tag(n, x, y, tx, ty):
    c.line([(x, y), (tx, ty)], WH, 0.5); c.circ(x, y, 1.3, WH); c.circ(tx, ty, 6.5, B, WH, 0.8); c.text(tx, ty, str(n), 9, WH, font=SANS)
def cline(p, q):
    L = math.hypot(q[0] - p[0], q[1] - p[1]); t = 0
    while t < L:
        f0, f1 = t / L, min(1, (t + 9) / L)
        c.line([(p[0] + (q[0] - p[0]) * f0, p[1] + (q[1] - p[1]) * f0), (p[0] + (q[0] - p[0]) * f1, p[1] + (q[1] - p[1]) * f1)], R, 0.7)
        f2 = min(1, (t + 12) / L); c.circ(p[0] + (q[0] - p[0]) * f2, p[1] + (q[1] - p[1]) * f2, 0.6, R); t += 15

# ---- front elevation
FY = 100
Tf = lambda p: (200 + SC * p[0], FY - SC * (p[2] - 0.9), p[1])
c.line([(22, FY + SC * 1.2 + 1.5), (378, FY + SC * 1.2 + 1.5)], ICE, 0.7)
for x in range(24, 378, 6): c.line([(x, FY + SC * 1.2 + 1.5), (x - 4, FY + SC * 1.2 + 6)], ICE, 0.4)
draw_flyer(c, Tf, SC, fills, WH, 0.8, ICE, (ICE, WH), spin=0.5)
for z in (0.0, 1.88):                                                    # give the wings their thickness
    y = FY - SC * (z - 0.9); c.rect(200 - SC * 6.15, y - 1.4, 200 + SC * 6.15, y + 0.6, WH)
cline((200, 46), (200, 142))
dim((200 - SC * 6.15, 54), (200 + SC * 6.15, 54), "40 ft 4 in", 120, 54)
dim((384, FY - SC * 0.98), (384, FY + SC * 0.9), "6'2\"", 366, 62)
c.text(40, 146, "FRONT", 9.5, WH, font=SANS)
tag(4, 200 + SC * 1.45 + 26, FY - 18, 268, 146); tag(3, 200 + SC * 0.55, FY + SC * 0.7, 222, 146)

# ---- plan
PY = 268
Tp = lambda p: (200 + SC * p[0], PY + SC * p[1], -p[2])
draw_flyer(c, Tp, SC, {**fills, 'wing': mix(B, WH, 0.1), 'elev': mix(B, WH, 0.1)}, WH, 0.9, WH, (ICE, WH))
cline((200, 152), (200, 356))
for sd in (-1, 1):                                                       # wing-warping: the trailing corners twist
    x0 = 200 + sd * SC * 6.15
    c.arc(x0, PY + SC * 0.9, 13, 0.3 if sd > 0 else 2.0, 1.15 if sd > 0 else 2.85, Y, 0.9, n=10)
    c.poly([(x0 + sd * 12.4, PY + SC * 0.9 + 3.5), (x0 + sd * 9, PY + SC * 0.9 + 9), (x0 + sd * 15, PY + SC * 0.9 + 9.5)], Y)
c.text(200 + SC * 4.3, PY + SC * 1.0 + 13, "WARP", 9, Y, font=MONO)
dim((22, PY - SC * 3.9), (22, PY + SC * 2.9), "21 ft 1 in", 62, PY + SC * 2.9 + 4)
dim((200 - SC * 4.4, PY - SC), (200 - SC * 4.4, PY + SC), "6'6\"", 200 - SC * 4.4 - 22, PY - SC - 12)
c.text(346, 166, "PLAN", 9.5, WH, font=SANS)
tag(1, 200 + SC * 1.2, PY - SC * 3.5, 290, 172); tag(5, 200 + SC * 0.25, PY + SC * 2.7, 262, 352)
tag(2, 200 - SC * 0.54, PY - SC * 0.2, 128, 346)
c.poly([(200 - SC * 0.78, PY - SC * 1.0), (200 - SC * 0.3, PY - SC * 1.0), (200 - SC * 0.3, PY + SC * 0.75), (200 - SC * 0.78, PY + SC * 0.75)], None, WH, 0.5)
c.circ(200 - SC * 0.54, PY - SC * 1.18, 4, None, WH, 0.6)
for yy in range(-9, 8, 3): c.line([(200 - SC * 0.78, PY + SC * yy / 10), (200 - SC * 0.3, PY + SC * (yy + 2) / 10)], WH, 0.35)
c.rect(200 + SC * 0.3, PY - SC * 0.4, 200 + SC * 0.8, PY + SC * 0.45, None, WH, 0.6)
for k in range(4): c.circ(200 + SC * 0.55, PY - SC * 0.28 + k * SC * 0.2, 1.9, None, WH, 0.5)
# ---- side elevation
SX, SY = 30, 440
Ts = lambda p: (SX + SC * (p[1] + 3.9), SY - SC * (p[2] - 0.9), p[0])
gy = SY + SC * 1.2 + 1.5
c.line([(16, gy), (232, gy)], ICE, 0.7)
for x in range(18, 232, 6): c.line([(x, gy), (x - 4, gy + 4.5)], ICE, 0.4)
draw_flyer(c, Ts, SC, fills, WH, 0.8, ICE, (ICE, WH))
for z in (0.0, 1.88):                                                    # cambered wing sections
    y0 = SY - SC * (z - 0.9); xs = [SX + SC * 2.9 + SC * 2 * t for t in [i / 16 for i in range(17)]]
    c.poly([(x, y0 - 3.6 * math.sin(math.pi * ((x - xs[0]) / (SC * 2)) ** 0.75)) for x in xs] + [(x, y0 - 1.9 * math.sin(math.pi * ((x - xs[0]) / (SC * 2)) ** 0.75)) for x in reversed(xs)], WH)
for z in (0.35, 1.15):
    y0 = SY - SC * (z - 0.9); c.poly([(SX, y0), (SX + SC * 0.4, y0 - 2), (SX + SC * 0.8, y0), (SX + SC * 0.4, y0 + 0.8)], WH)
c.text(40, 392, "SIDE", 9.5, WH, font=SANS)
tag(6, SX + SC * 2.0, SY + SC * 1.2, 112, 492)
c.line([(60, 404), (118, 404)], Y, 0.8); c.poly([(52, 404), (62, 400.5), (62, 407.5)], Y); c.text(144, 404, "FLIGHT", 9, Y, font=MONO)
# ---- details: a rib and a propeller
rx, ry = 250, 400
xs = [rx + 128 * i / 40 for i in range(41)]
top = [(x, ry - 9 * math.sin(math.pi * ((x - rx) / 128) ** 0.7)) for x in xs]; bot = [(x, ry + 3 - 6.5 * math.sin(math.pi * ((x - rx) / 128) ** 0.7)) for x in xs]
c.poly(top + bot[::-1], FAB, WH, 0.9)
for i in range(4, 40, 4): c.line([top[i], bot[i]], WH, 0.5)
for i in (3, 26): c.rect(top[i][0] - 2, top[i][1] + 0.5, top[i][0] + 3.5, bot[i][1] - 0.5, WH)
c.line([(rx, ry + 3), (rx + 128, ry + 3)], R, 0.6); c.text(rx + 64, ry + 15, "RIB · ASH & SPRUCE", 9, WH, font=MONO)
hx, hy = 314, 458
for sd in (-1, 1):
    blade = bez((hx, hy - 3), (hx + sd * 20, hy - 12), (hx + sd * 50, hy - 11), (hx + sd * 62, hy - 2), 16) + bez((hx + sd * 62, hy - 2), (hx + sd * 56, hy + 5), (hx + sd * 22, hy + 6), (hx, hy + 3), 16)
    c.poly(blade, FAB, WH, 0.9)
    c.line(bez((hx, hy), (hx + sd * 22, hy - 5), (hx + sd * 44, hy - 4), (hx + sd * 60, hy - 1), 12), ICE, 0.6)
    for t in (22, 40): c.line([(hx + sd * t, hy - 11), (hx + sd * t, hy + 7)], ICE, 0.4)
c.circ(hx, hy, 5, B, WH, 0.9); c.circ(hx, hy, 1.6, WH)
dim((hx - 62, hy + 16), (hx + 62, hy + 16), "8 ft 6 in", hx, hy + 16)
c.text(hx, hy + 30, "PROPELLER · 2 OFF", 9, WH, font=MONO)
# ---- title block
c.rect(16, 506, 384, 584, B, WH, 1.2); c.line([(206, 506), (206, 584)], WH, 0.6); c.line([(16, 534), (206, 534)], WH, 0.6)
c.text(111, 520, "FLYER · 1903", 15, WH, font=SANS)
c.text(24, 546, "SPAN  40 ft 4 in", 9, WH, font=MONO, anchor="lm"); c.text(24, 559, "LENGTH 21 ft 1 in", 9, WH, font=MONO, anchor="lm")
c.text(24, 572, "ENGINE 12 hp, 4 cyl", 9, WH, font=MONO, anchor="lm")
for k, t in enumerate(("1 ELEVATOR", "2 PILOT, PRONE", "3 ENGINE", "4 PROPELLERS", "5 RUDDER", "6 SKIDS")):
    c.text(214 + (k // 3) * 92, 518 + (k % 3) * 12, t, 9, WH, font=MONO, anchor="lm")
c.line([(214, 566), (214 + SC * 3.048, 566)], WH, 1.2)
for k in range(11):
    x = 214 + SC * 0.3048 * k; c.line([(x, 566), (x, 561 if k % 5 else 558)], WH, 0.7)
c.text(214, 576, "0", 9, WH, font=MONO); c.text(214 + SC * 3.048, 576, "10 ft", 9, WH, font=MONO)
c.circ(354, 562, 18, WH, R, 1.6); c.circ(354, 562, 14, None, R, 0.6)
c.text(354, 557, "17·XII", 9, R, font=SANS); c.text(354, 568, "1903", 9, R, font=SANS)
dart(c, 176, 574, 11, -0.35, WH, ICE, B)                                # the draughtsman's own aeroplane
c.save()

"""Evening: the summit at dusk — the dome turns and opens its slit while the city lights come on in the valley below."""
import math, random
from common import *
rnd = random.Random(60)
OR = mix(Y, R, 0.5); PU = mix(R, B, 0.5); DPU = mix(PU, K, 0.5); IND = mix(B, K, 0.6); DG = mix(G, K, 0.6); DR = mix(R, K, 0.4); ICE = mix(B, WH, 0.6)
c = C(vgrad([(0, mix(B, K, 0.7)), (0.1, DPU), (0.2, DR), (0.27, R), (0.5, R), (0.57, OR), (0.635, Y), (0.67, mix(Y, WH, 0.6)), (1, WH)]))
HZ = 400
# ---- sky: stars above, long cloud bars, the just-set sun
for _ in range(260):
    y = 130 * rnd.random() ** 1.7; c.circ(rnd.uniform(0, 400), y, rnd.choice([0.35, 0.45, 0.6, 0.85]), rnd.choice([WH, WH, ICE, Y]))
for x, y in ((62, 58), (318, 34), (214, 92)):
    c.line([(x - 5, y), (x + 5, y)], WH, 0.4); c.line([(x, y - 5), (x, y + 5)], WH, 0.4); c.circ(x, y, 1.3, WH)
c.spiral(150, 44, 14, WH, Y, 0.2, 0.5, -0.5)                      # the pinwheel, faint, where Andromeda would hang
def bar(x, y, L, h, col):
    pts = [(x - L / 2 + L * i / 40, y - h * math.sin(math.pi * i / 40) ** 0.6 * (0.7 + 0.3 * math.sin(i * 1.3))) for i in range(41)]
    c.poly(pts + [(x + L / 2, y + h * 0.25), (x - L / 2, y + h * 0.25)], col)
for _ in range(34):
    y = rnd.uniform(110, 392); t = (y - 110) / 282
    col = mix(DPU, DR, rnd.random()) if t < 0.35 else rnd.choice([DR, mix(R, K, 0.2), OR]) if t < 0.72 else rnd.choice([OR, R, Y, mix(Y, WH, 0.5)])
    bar(rnd.uniform(-20, 420), y, rnd.uniform(50, 190), rnd.uniform(1.5, 5.5) * (1.3 - t), col)
for i in range(60):
    a = math.pi + math.pi * i / 59; L = 56 if i % 2 else 40
    c.line([(84 + 21 * math.cos(a), HZ + 21 * math.sin(a)), (84 + L * math.cos(a), HZ + L * math.sin(a))], Y if i % 2 else mix(Y, WH, 0.5), 0.7)
c.circ(84, HZ, 19, WH, Y, 1.2)
for x, y, s in ((150, 250, 1), (163, 243, 0.9), (176, 252, 0.8), (139, 262, 0.8), (190, 240, 0.7), (128, 244, 0.7), (201, 254, 0.6)):   # homing birds
    c.line([(x - 5 * s, y - 1.5 * s), (x - 2 * s, y - 2.5 * s), (x, y), (x + 2 * s, y - 2.5 * s), (x + 5 * s, y - 1.5 * s)], K, 0.8)
# ---- far ranges and the valley of lights
def ridge(y0, amp, col, seed, x0=0, x1=400):
    r = random.Random(seed); ph = [r.uniform(0, 6.28) for _ in range(4)]
    pts = [(x, y0 - amp * (0.5 * math.sin(x * 0.013 + ph[0]) + 0.3 * math.sin(x * 0.031 + ph[1]) + 0.14 * math.sin(x * 0.08 + ph[2]) + 0.06 * math.sin(x * 0.21 + ph[3]))) for x in range(x0, x1 + 1, 2)]
    c.poly(pts + [(x1, 600), (x0, 600)], col); return pts
ridge(HZ + 2, 9, PU, 1); ridge(HZ + 12, 7, DPU, 2)
c.poly([(0, HZ + 16), (400, HZ + 16), (400, 600), (0, 600)], IND)
VX, VY = 150, HZ + 6                                                 # vanishing point of the street grid
for k in range(26):
    d = 1.0 / (0.06 + k * 0.045); y = VY + 9 + 180 / d * 0.62
    if y > 600: break
    for j in range(-40, 41):
        x = VX + j * 60 / d * 1.0 + (y - VY) * 0.5
        if 0 <= x <= 400 and rnd.random() < 0.82:
            c.circ(x, y, min(1.4, 0.35 + 2.2 / d), rnd.choice([Y, Y, WH, OR, Y, ICE]))
        if 0 <= x <= 400 and rnd.random() < 0.3: c.circ(x + rnd.uniform(2, 9), y + rnd.uniform(1, 4), 0.4, rnd.choice([Y, R, WH]))
for j in (-9, -3, 4, 11):                                            # boulevards, strung with lamps
    for i in range(90):
        t = i / 89; y = VY + 10 + 150 * t * t; x = VX + j * 14 * (0.2 + 4 * t * t) + (y - VY) * 0.5
        if 0 <= x <= 400: c.circ(x, y, 0.4 + 0.8 * t, WH if i % 3 else R)
# ---- the mountain: shoulder rising to the summit plateau on the right
sil = [(0, 566), (30, 552), (58, 534), (84, 526), (108, 500), (130, 490), (150, 464), (172, 452), (190, 424), (206, 410), (330, 410), (348, 418), (372, 424), (400, 440)]
c.poly(sil + [(400, 600), (0, 600)], K)
for (xa, ya), (xb, yb) in zip(sil, sil[1:]):                         # last light along the western edges
    if yb < ya: c.line([(xa, ya), (xb, yb)], OR, 1.1)
for _ in range(70):                                                  # rock facets
    x = rnd.uniform(0, 400); yt = np.interp(x, [p[0] for p in sil], [p[1] for p in sil]); y = rnd.uniform(yt + 6, 600)
    s = rnd.uniform(3, 9); c.poly([(x, y), (x + s, y - s * 0.7), (x + s * 1.6, y + s * 0.3), (x + s * 0.5, y + s * 0.6)], IND, None)
    c.line([(x, y), (x + s, y - s * 0.7)], PU, 0.6)
# ---- solar tower: a lattice against the brightest sky
tx, tb, tt = 128, 494, 300
for s in (-1, 1): c.line([(tx + s * 11, tb), (tx + s * 4, tt)], K, 1.3)
n = 14
for i in range(n):
    y0, y1 = tb + (tt - tb) * i / n, tb + (tt - tb) * (i + 1) / n; w0, w1 = 11 - 7 * i / n, 11 - 7 * (i + 1) / n
    c.line([(tx - w0, y0), (tx + w1, y1)], K, 0.6); c.line([(tx + w0, y0), (tx - w1, y1)], K, 0.6); c.line([(tx - w1, y1), (tx + w1, y1)], K, 0.6)
c.poly([(tx - 7, tt), (tx + 7, tt), (tx + 7, tt - 7), (tx - 7, tt - 7)], K); c.poly([(tx - 5, tt - 7), (tx + 5, tt - 7), (tx, tt - 14)], WH, K, 0.5)
c.line([(tx + 7, tt - 3), (tx + 60, 412)], K, 0.35)
# ---- the great dome
DX, DY, DR_, DRUM = 268, 356, 76, 54
def gore(l0, l1, e0, e1, col, outline=None):
    f = lambda lon, e: (DX + DR_ * math.sin(math.radians(lon)) * math.cos(math.radians(e)), DY - DR_ * math.sin(math.radians(e)))
    pts = [f(l0, e) for e in range(e0, e1 + 1, 3)] + [f(l1, e) for e in range(e1, e0 - 1, -3)]
    c.poly(pts, col, outline, 0.4)
c.poly([(DX - DR_, DY), (DX + DR_, DY), (DX + DR_, DY + DRUM), (DX - DR_, DY + DRUM)], K)
for i in range(18):                                                  # drum panels, lit from the west
    l0, l1 = -90 + i * 10, -80 + i * 10; t = i / 17
    x0, x1 = DX + DR_ * math.sin(math.radians(l0)), DX + DR_ * math.sin(math.radians(l1))
    col = mix(mix(Y, WH, 0.55), OR, min(1, t * 2.2)) if t < 0.45 else mix(OR, PU, min(1, (t - 0.45) * 3)) if t < 0.78 else mix(PU, IND, (t - 0.78) * 4)
    c.poly([(x0, DY), (x1, DY), (x1, DY + DRUM), (x0, DY + DRUM)], col, K, 0.4)
    gore(l0, l1, 0, 90, mix(col, WH, 0.35 * (1 - t)), K)
for e in (18, 36, 54, 72):
    w = DR_ * math.cos(math.radians(e)); y = DY - DR_ * math.sin(math.radians(e))
    c.line([(DX - w + w * 2 * i / 30, y + 1.2 * math.sin(math.pi * i / 30)) for i in range(31)], K, 0.4)
gore(-34, -12, 8, 90, K)                                             # the slit, opening
gore(-12, 6, 8, 90, mix(Y, WH, 0.4), K)                              # shutter leaf sliding east
f = lambda lon, e: (DX + DR_ * math.sin(math.radians(lon)) * math.cos(math.radians(e)), DY - DR_ * math.sin(math.radians(e)))
for e in range(20, 80, 9):                                           # truss of the telescope glimpsed inside
    a, b = f(-31, e), f(-15, e + 9); a2, b2 = f(-15, e), f(-31, e + 9)
    c.line([a, b], ICE, 0.6); c.line([a2, b2], ICE, 0.6); c.line([a, a2], B, 0.5)
c.circ(*f(-23, 14), 1.5, R)
c.poly([(DX - DR_ - 4, DY - 2), (DX + DR_ + 4, DY - 2), (DX + DR_ + 4, DY + 3), (DX - DR_ - 4, DY + 3)], K)       # catwalk and rail
c.line([(DX - DR_ - 4, DY - 9), (DX + DR_ + 4, DY - 9)], K, 0.6)
for x in range(int(DX - DR_ - 4), int(DX + DR_ + 5), 6): c.line([(x, DY - 9), (x, DY - 2)], K, 0.5)
for wx in (-58, -34, 30, 56):                                        # lit windows, door, steps
    c.poly([(DX + wx - 4, DY + 14), (DX + wx + 4, DY + 14), (DX + wx + 4, DY + 30), (DX + wx - 4, DY + 30)], Y, K, 0.6); c.line([(DX + wx, DY + 14), (DX + wx, DY + 30)], K, 0.4)
c.poly([(DX - 8, DY + DRUM), (DX + 6, DY + DRUM), (DX + 6, DY + 28), (DX - 8, DY + 28)], WH, K, 0.7); c.poly([(DX - 12, DY + DRUM), (DX + 10, DY + DRUM), (DX + 22, DY + DRUM + 26), (DX - 30, DY + DRUM + 26)], mix(Y, K, 0.35))
c.poly([(DX - 4, DY + DRUM), (DX + 1, DY + DRUM), (DX + 1, DY + 39), (DX - 4, DY + 39)], K); c.circ(DX - 1.5, DY + 37, 2.2, K)   # the night assistant in the doorway
# ---- outbuildings, lamps, a path with a walker and a car
def hut(x, y, w, h):
    c.poly([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], DPU, K, 0.6); c.poly([(x - 3, y - h), (x + w + 3, y - h), (x + w / 2, y - h - w * 0.35)], DR, K, 0.6)
    for i in range(int(w // 11)): c.poly([(x + 4 + i * 11, y - h * 0.7), (x + 10 + i * 11, y - h * 0.7), (x + 10 + i * 11, y - h * 0.3), (x + 4 + i * 11, y - h * 0.3)], Y)
hut(352, 424, 36, 18); hut(60, 534, 26, 14)
c.circ(374, 398, 12, K); c.poly([(362, 398), (386, 398), (386, 408), (362, 408)], K); c.circ(374, 398, 10.5, mix(OR, WH, 0.3)); c.poly([(370, 388), (374, 387), (374, 398), (370, 398)], K)   # a second, small dome
path = [(214 + 150 * t - 330 * t * t + 40 * math.sin(t * 7), 438 + 162 * t) for t in [i / 60 for i in range(61)]]
c.taper(path, 2.5, 13, DPU); c.taper([(x - 1, y) for x, y in path], 0.5, 2.5, OR)
for i in (8, 20, 33, 47):
    x, y = path[i]; s = 0.6 + i / 40
    c.line([(x + 9 * s, y), (x + 9 * s, y - 16 * s)], K, 0.9); c.circ(x + 9 * s, y - 17 * s, 3.4 * s, mix(Y, K, 0.4)); c.circ(x + 9 * s, y - 17 * s, 1.8 * s, WH)
wx, wy = path[27]; c.line([(wx - 2, wy), (wx, wy - 9)], WH, 1.1); c.line([(wx + 3, wy), (wx, wy - 9)], WH, 1.1); c.line([(wx, wy - 9), (wx, wy - 19)], WH, 2.4); c.circ(wx, wy - 22, 2.4, WH)
c.circ(wx + 6, wy - 9, 3.6, mix(Y, K, 0.4)); c.circ(wx + 6, wy - 9, 1.8, Y)                                            # lantern
cx_, cy_ = 300, 444                                                   # an open tourer parked by the dome
c.poly([(cx_ - 15, cy_), (cx_ + 15, cy_), (cx_ + 15, cy_ - 6), (cx_ + 6, cy_ - 7), (cx_ + 3, cy_ - 13), (cx_ - 9, cy_ - 13), (cx_ - 11, cy_ - 6), (cx_ - 15, cy_ - 5)], R, WH, 0.5)
c.circ(cx_ - 9, cy_, 3.6, K, WH, 0.6); c.circ(cx_ + 9, cy_, 3.6, K, WH, 0.6); c.circ(cx_ + 15, cy_ - 4, 1.3, Y)
# ---- pines, near and nearer
def pine(x, base, h, rim=OR):
    c.line([(x, base), (x, base - h)], K, max(1.2, h * 0.03))
    n = int(h / 5)
    for i in range(n):
        t = i / n; y = base - h + h * 0.94 * t + 3; w = h * (0.03 + 0.2 * t) * rnd.uniform(0.8, 1.15)
        for s in (-1, 1):
            pts = [(x, y - 3), (x + s * w * 0.5, y + 1), (x + s * w, y + 4 + w * 0.12), (x + s * w * 0.55, y + 4), (x, y + 2)]
            c.poly(pts, K if (i % 3 or h < 60) else DG)
            if s < 0 and i % 2 == 0 and w > 4: c.line([(x - w * 0.45, y + 1), (x - w, y + 4 + w * 0.12)], rim, 0.8)
for x in range(4, 200, 13): yt = float(np.interp(x, [p[0] for p in sil], [p[1] for p in sil])); pine(x + rnd.uniform(-3, 3), yt + 5, rnd.uniform(16, 30))
for x, b, h in ((182, 470, 58), (356, 470, 62), (20, 640, 120), (64, 640, 90), (384, 610, 250), (330, 615, 130), (106, 612, 70), (158, 612, 84)): pine(x, b, h)
c.save()

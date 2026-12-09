"""Night: from the back of the gallery — a dark hall, eight hundred heads, one lit stage, one piano."""
import math, random
from common import *
random.seed(109)
ICE = mix(B, WH, 0.5); DEEP = mix(B, K, 0.6); DIM = mix(B, K, 0.35); LIT = mix(Y, WH, 0.35)
OR = mix(R, Y, 0.5); BR = mix(R, K, 0.6); GOLD = mix(Y, R, 0.25); VEL = mix(R, K, 0.45)
VX, VY, HW = 200, 190, 95
CEIL, STAGE, FLOOR = -62, 78, 90
def pt(u, h, s): return (VX + u * s, VY + h * s)
c = C(K)
c.glow(200, 200, 105, mix(Y, R, 0.2), 0.42, ry=80)                       # the stage's spill into the room
# ceiling coffers and wall bays, drawn in blue line
SS = [1.0 * 1.17 ** k for k in range(11)]
for u in range(-95, 96, 19): c.line([pt(u, CEIL, 1), pt(u, CEIL, 6)], DEEP, 0.7)
for s in SS: c.line([pt(-HW, CEIL, s), pt(HW, CEIL, s)], DEEP, 0.7)
for k, s in enumerate(SS[1:6:2]):                                       # three dimmed chandeliers
    x, y = pt(0, CEIL + 9, s * 1.08); c.line([pt(0, CEIL, s * 1.08), (x, y)], DIM, 0.6)
    for j in range(14):
        a = j * 0.449; c.circ(x + 9 * s * math.cos(a), y + 2.6 * s * math.sin(a), 0.5 + 0.22 * s, OR if j % 2 else GOLD)
for sd in (-1, 1):
    c.line([pt(sd * HW, CEIL, 1), pt(sd * HW, CEIL, 3)], DIM, 1.0)
    for s in SS:
        c.line([pt(sd * HW, CEIL, s), pt(sd * HW, FLOOR, s)], DEEP, 0.8)
    for h0, h1 in ((-16, -8), (30, 38)):                                # two tiers of side balconies
        c.poly([pt(sd * (HW - 5), h0, 1), pt(sd * (HW - 5), h0, 2.4), pt(sd * (HW - 5), h1, 2.4), pt(sd * (HW - 5), h1, 1)], VEL)
        c.line([pt(sd * (HW - 5), h0, 1), pt(sd * (HW - 5), h0, 2.4)], GOLD, 1.0)
        c.line([pt(sd * (HW - 5), h1, 1), pt(sd * (HW - 5), h1, 2.4)], K, 1.2)
        s = 1.03
        while s < 2.4:
            x, y = pt(sd * (HW - 5), (h0 + h1) / 2, s); c.circ(x, y, 0.55 * s + 0.2, Y)
            for j in range(3):                                          # listeners leaning on the rail
                hx, hy = pt(sd * (HW - 4), h0 - 3.2, s * (1 + 0.022 * j))
                c.circ(hx, hy, 1.25 * s, DIM); c.arc(hx, hy, 1.25 * s, 3.3 if sd < 0 else 4.3, 5.1 if sd < 0 else 6.1, LIT, 0.5, n=5)
            s *= 1.075
    ex, ey = pt(sd * HW, 62, 1.5); c.glow(ex, ey, 9, G, 0.6); c.rect(ex - 5, ey - 3, ex + 5, ey + 3, G); c.rect(ex - 2, ey - 1.5, ex + 1, ey + 2, WH)
# ---- the stage: an organ wall, a lit floor
SB = 0.72
x0, yt = pt(-HW, CEIL, SB); x1, yb = pt(HW, STAGE, SB)
c.rect(x0, yt, x1, yb, mix(GOLD, BR, 0.5))
c.poly([pt(-HW, CEIL, 1), pt(-HW, CEIL, SB), pt(-HW, STAGE, SB), pt(-HW, STAGE, 1)], mix(GOLD, BR, 0.35))
c.poly([pt(HW, CEIL, 1), pt(HW, CEIL, SB), pt(HW, STAGE, SB), pt(HW, STAGE, 1)], mix(GOLD, BR, 0.35))
c.poly([pt(-HW, CEIL, 1), pt(-HW, CEIL, SB), pt(HW, CEIL, SB), pt(HW, CEIL, 1)], BR)
for k in range(7): c.circ(*pt(-72 + k * 24, CEIL + 2, 0.86), 2.2, WH)       # the rig
c.poly([pt(-HW, STAGE, 1), pt(-HW, STAGE, SB), pt(HW, STAGE, SB), pt(HW, STAGE, 1)], Y)
for u in range(-90, 91, 12): c.line([pt(u, STAGE, SB), pt(u, STAGE, 1)], GOLD, 0.5)
c.glow(200, 258, 40, WH, 0.8, ry=9)
n = 31
for i in range(n):                                                       # organ pipes in three towers
    x = x0 + 8 + i * (x1 - x0 - 16) / n; f = i / (n - 1)
    top = yt + 12 + 26 * abs(math.sin(f * math.pi * 3)) ** 0.8 - (10 if 0.33 < f < 0.67 else 0)
    c.rect(x, top, x + 3.1, yb - 26, WH if i % 2 else LIT, BR, 0.4); c.poly([(x, top), (x + 1.55, top - 4), (x + 3.1, top)], WH)
    c.line([(x + 0.6, yb - 34), (x + 2.5, yb - 34)], K, 0.9)
c.rect(x0 + 4, yb - 26, x1 - 4, yb, BR, K, 0.5)
for i in range(9): c.rect(x0 + 8 + i * 14.4, yb - 22, x0 + 19 + i * 14.4, yb - 4, mix(GOLD, BR, 0.4), K, 0.4)
c.rect(pt(-HW, 0, 1)[0] - 3, pt(0, CEIL, 1)[1] - 3, pt(HW, 0, 1)[0] + 3, pt(0, STAGE, 1)[1], None, GOLD, 2.2)   # gilt frame
c.poly([pt(-HW, STAGE, 1), pt(HW, STAGE, 1), pt(HW, FLOOR, 1), pt(-HW, FLOOR, 1)], BR, K, 0.5)
# the piano and the pianist
px, py = 204, 250
c.ell(px + 2, py + 12, 34, 3, 0, GOLD)                                   # shadow on the boards
c.poly([(px - 16, py - 3), (px + 32, py - 3), (px + 37, py - 26), (px - 4, py - 22)], K)          # raised lid
c.line([(px + 20, py - 3), (px + 26, py - 22)], K, 0.9)
c.poly([(px - 27, py - 3), (px + 30, py - 3), (px + 34, py), (px + 30, py + 3.5), (px - 27, py + 3.5)], K)
c.line([(px - 27, py - 0.5), (px - 17, py - 0.5)], WH, 1.3)
for lx in (px - 24, px + 4, px + 29): c.line([(lx, py + 3), (lx, py + 12)], K, 1.8)
c.line([(px - 12, py + 3), (px - 12, py + 11)], K, 0.8)
c.rect(px - 42, py + 2, px - 31, py + 4, K); c.line([(px - 40, py + 4), (px - 40, py + 12)], K, 1.1); c.line([(px - 33, py + 4), (px - 33, py + 12)], K, 1.1)
c.poly([(px - 40, py + 2), (px - 39, py - 11), (px - 33, py - 12), (px - 32, py + 2)], K); c.circ(px - 35, py - 15.5, 3.3, K)
c.line([(px - 35, py - 9), (px - 26, py - 3)], K, 2); c.line([(px - 34, py + 2), (px - 27, py + 9)], K, 2)
c.circ(px - 35.5, py - 15.5, 1.6, LIT)
# ---- stalls: rows of heads, each catching a rim of stage light
D1 = 30.0
rows = [D1 / (D1 - 1.3 - 0.95 * k) for k in range(25)]
for s in rows:
    if VY + 79 * s > 512: break
    c.line([pt(-HW, FLOOR - 9, s), pt(HW, FLOOR - 9, s)], DEEP, 0.5 + 0.2 * s)
    nper = int(HW / 5.6)
    for i in range(-nper, nper + 1):
        if i == 0 or abs(i) == 9: continue                              # aisles
        x, y = pt(i * 5.6 + random.uniform(-0.5, 0.5), 79 + random.uniform(-0.5, 0.5), s)
        if x < -8 or x > 408: continue
        r = 1.45 * s; bright = max(0.15, 1.25 - 0.3 * s)
        c.ell(x, y + r * 1.9, r * 1.7, r * 1.1, 0, DEEP)
        c.circ(x, y, r, K if random.random() < 0.6 else DEEP)
        c.arc(x, y, r, 3.5, 5.9, random.choice([Y, Y, WH, B]) if random.random() < bright else random.choice([B, B, ICE]), max(0.5, 0.42 * s), n=6)
        if random.random() < 0.05: c.circ(x + r * 0.5, y + r * 1.6, r * 0.6, ICE)        # a lit programme, a phone not quite put away
# ---- our own balcony: rail, velvet, the row in front
c.rect(0, 512, 400, 600, K)
c.line([(0, 512), (400, 512)], VEL, 6); c.line([(0, 508.5), (400, 508.5)], R, 1.2)
c.line([(0, 496), (400, 496)], GOLD, 1.8); c.line([(0, 494.6), (400, 494.6)], LIT, 0.5)
for x in range(18, 400, 52): c.line([(x, 496), (x, 509)], GOLD, 1.4); c.circ(x, 495.5, 2.2, GOLD)
def head(x, y, r, kind):
    c.ell(x, y + r * 2.3, r * 2.5, r * 1.5, 0, DEEP, K, 0.8); c.arc(x, y + r * 2.3, r * 2.5, 3.5, 5.9, B, 1.2, n=14, ry=r * 1.5)
    c.circ(x, y, r + 1.2, K); c.circ(x, y, r, DEEP)
    if kind == "bun": c.circ(x + 2, y - r * 1.05, r * 0.5, DEEP, K, 0.6); c.arc(x + 2, y - r * 1.05, r * 0.5, 3.4, 6.0, Y, 1.1, n=8)
    if kind == "ears":
        for sd in (-1, 1): c.ell(x + sd * r, y + 2, r * 0.18, r * 0.3, 0, DEEP, Y, 0.6)
    c.arc(x, y, r, 3.55, 5.87, Y, 1.5 if kind != "bald" else 2.4, n=16)
    if kind == "bald": c.arc(x, y, r * 0.8, 4.2, 5.2, WH, 1.0, n=8)
    if kind == "curls":
        for j in range(11): c.arc(x + r * math.cos(3.4 + j * 0.26), y + r * math.sin(3.4 + j * 0.26), r * 0.22, 3.2, 6.2, Y, 0.9, n=5)
for x, y, r, kind in ((34, 566, 21, "bald"), (116, 572, 19, "bun"), (198, 568, 20, "ears"), (284, 574, 18, "curls"), (366, 566, 21, "plain")):
    head(x, y, r, kind)
# a programme held up to the stage light, with the day's quaver on it
P = rot(241, 562, -0.22)
c.poly([P(-13, -19), P(13, -19), P(13, 19), P(-13, 19)], mix(WH, B, 0.25), K, 0.6)
for v in (4, 8, 12, 15): c.line([P(-9, v), P(9 if v < 15 else 2, v)], DEEP, 0.7)
quaver(c, *P(-3, -4), 13, R, -0.22)
c.save()

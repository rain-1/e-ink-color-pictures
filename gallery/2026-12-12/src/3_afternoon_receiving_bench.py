"""Afternoon: the receiving bench — cells, jars, tuning coil, coherer and a telephone earpiece on green baize."""
import math, random
from common import *
random.seed(1230)
DG = mix(G, K, 0.55); LG = mix(G, Y, 0.45); BR = mix(R, K, 0.6); MAH = mix(R, K, 0.42); BRASS = mix(Y, R, 0.18); OR = mix(Y, R, 0.5)
ICE = mix(B, WH, 0.6); GLASS = mix(B, WH, 0.8); BUFF = mix(Y, WH, 0.55); DB = mix(B, K, 0.45); WALL = mix(G, K, 0.72)
c = C(WALL)
# ---- wall: tongue-and-groove boards, dado rail
for x in range(0, 400, 16):
    c.line([(x, 0), (x, 338)], K, 1.1); c.line([(x + 1.6, 0), (x + 1.6, 338)], DG, 0.7)
    for _ in range(5):
        y = random.uniform(0, 320); c.line([(x + random.uniform(4, 13), y), (x + random.uniform(4, 13), y + random.uniform(8, 40))], DG, 0.4)
# ---- window: the hill, the sea, the kite and its wire coming in
c.rect(18, 22, 138, 196, MAH, K, 1.0); c.rect(26, 30, 130, 188, WH)
c.rect(26, 120, 130, 188, B)
for _ in range(60): x, y = random.uniform(26, 126), random.uniform(123, 186); c.line([(x, y), (x + 5, y)], random.choice([WH, ICE]), 0.6)
c.poly([(26, 188), (26, 150), (52, 138), (80, 146), (100, 168), (112, 188)], WH, K, 0.6)
for _ in range(40): x, y = random.uniform(26, 126), random.uniform(34, 116); c.line([(x, y), (x + random.uniform(8, 22), y - 1)], random.choice([ICE, B]), 0.5)
kx, ky = 104, 52
c.poly([(kx + 11 * math.cos(i * math.pi / 3 + 0.3), ky + 10 * math.sin(i * math.pi / 3 + 0.3)) for i in range(6)], BUFF, K, 0.6)
for i in range(3): c.line([(kx + 11 * math.cos(i * math.pi / 3 + 0.3), ky + 10 * math.sin(i * math.pi / 3 + 0.3)), (kx - 11 * math.cos(i * math.pi / 3 + 0.3), ky - 10 * math.sin(i * math.pi / 3 + 0.3))], R, 0.6)
wire_in = [(kx - 4 + (38 - kx + 4) * t, ky + 10 + (176 - ky - 10) * t ** 1.7) for t in [i / 20 for i in range(21)]]
c.line(wire_in, K, 0.6)
c.line([(78, 30), (78, 188)], MAH, 3); c.line([(26, 108), (130, 108)], MAH, 3); c.line([(78, 30), (78, 188)], K, 0.4)
c.rect(12, 194, 144, 202, MAH, K, 0.8); c.line([(14, 196), (142, 196)], OR, 0.6)
for i in range(9): c.line([(27 + i * 1.2, 34 + i * 16), (27 + i * 1.2 + 6, 34 + i * 16 + 5)], ICE, 0.5)          # frost in the corner
# ---- wall clock at half past twelve, and the calendar
cx, cy = 204, 74
c.circ(cx, cy, 39, MAH, K, 1.0); c.circ(cx, cy, 33, BRASS, K, 0.6); c.circ(cx, cy, 30, WH, K, 0.6)
for i in range(60):
    a = i * math.pi / 30; r0 = 24.5 if i % 5 == 0 else 27.5
    c.line([(cx + r0 * math.sin(a), cy - r0 * math.cos(a)), (cx + 29 * math.sin(a), cy - 29 * math.cos(a))], K, 1.1 if i % 5 == 0 else 0.4)
for i, nm in ((0, "XII"), (3, "III"), (6, "VI"), (9, "IX")): c.text(cx + 18.5 * math.sin(i * math.pi / 6), cy - 18.5 * math.cos(i * math.pi / 6), nm, 8.5, K, "DejaVuSerif-Bold.ttf")
c.taper([(cx, cy), (cx, cy + 25)], 2.0, 0.8, K); ah = math.radians(15); c.taper([(cx, cy), (cx + 15 * math.sin(ah), cy - 15 * math.cos(ah))], 2.8, 1.4, K)
c.circ(cx, cy, 2.4, R, K, 0.5)
c.rect(254, 34, 312, 116, WH, K, 0.8); c.rect(254, 34, 312, 52, R, K, 0.8); c.text(283, 43, "DECEMBER", 8.5, WH, "DejaVuSans-Bold.ttf")
c.text(283, 82, "12", 40, K, "DejaVuSerif-Bold.ttf"); c.text(283, 108, "THURSDAY", 8, K, "DejaVuSans.ttf"); c.circ(283, 31, 2, BRASS, K, 0.4)
# ---- shelf of Leyden jars
def cyl(x, yb, w, h, body, dark, light, ry=None, top=None):
    ry = w * 0.16 if ry is None else ry
    c.ell(x, yb, w / 2 + 0.7, ry + 0.7, 0, K); c.rect(x - w / 2 - 0.7, yb - h, x + w / 2 + 0.7, yb, K)
    c.ell(x, yb, w / 2, ry, 0, dark); c.rect(x - w / 2, yb - h, x + w / 2, yb, body)
    c.rect(x + w * 0.2, yb - h, x + w / 2, yb, dark); c.rect(x - w * 0.34, yb - h, x - w * 0.2, yb, light)
    c.ell(x, yb + 0.2, w * 0.3, ry * 0.5, 0, dark)
    c.ell(x, yb - h, w / 2 + 0.7, ry + 0.7, 0, K); c.ell(x, yb - h, w / 2, ry, 0, top or light)
c.rect(150, 232, 400, 240, MAH, K, 0.8); c.line([(150, 234), (400, 234)], OR, 0.6)
for bx in (168, 372): c.poly([(bx - 4, 240), (bx + 4, 240), (bx + 4, 262), (bx - 4, 250)], BR, K, 0.6)
for i in range(6):
    x = 176 + i * 40; yb = 229
    cyl(x, yb, 30, 78, GLASS, ICE, WH, top=WH)
    c.rect(x - 15, yb - 50, x + 15, yb, mix(DB, WH, 0.72)); c.rect(x + 6, yb - 50, x + 15, yb, mix(DB, WH, 0.4)); c.rect(x - 10, yb - 50, x - 6, yb, WH)      # tinfoil coat
    c.ell(x, yb - 50, 15, 4.5, 0, mix(DB, WH, 0.72), K, 0.4); c.ell(x, yb, 15, 4.8, 0, mix(DB, WH, 0.4))
    for j in range(6): c.line([(x - 14 + j * 5.5, yb - 46), (x - 12 + j * 5.5, yb - 4)], K, 0.3)
    c.ell(x, yb - 78, 11, 3.2, 0, BR, K, 0.5); c.line([(x, yb - 78), (x, yb - 96)], BRASS, 2.2); c.line([(x - 1.2, yb - 78), (x - 1.2, yb - 96)], K, 0.4)
    c.circ(x, yb - 100, 5.2, BRASS, K, 0.6); c.circ(x - 1.6, yb - 101.6, 1.5, WH)
c.line([(176 + i * 40, 131 - 3 * math.sin(math.pi * (i % 1))) for i in [j / 4 for j in range(21)]], BRASS, 1.2)                       # bus wire ball to ball
# hung on the wall: a hank of wire, pliers, a card of signals
for r in (17, 14.5, 12, 9.5): c.arc(180, 292, r, 0, 2 * math.pi, OR if r % 5 else BRASS, 1.5, ry=r * 1.12); c.arc(180, 292, r + 0.9, 0, 2 * math.pi, K, 0.4, ry=r * 1.12 + 0.9)
c.circ(180, 272, 2, K)
c.rect(326, 256, 388, 322, BUFF, K, 0.7)
for j, (ltr, code) in enumerate((("S", "..."), ("O", "---"), ("V", "...-"), ("E", "."))):
    yy = 268 + j * 14; c.text(337, yy, ltr, 10, K, "DejaVuSerif-Bold.ttf"); xx = 350
    for ch in code:
        if ch == ".": c.circ(xx + 2, yy, 2.1, R if ltr == "S" else K); xx += 8
        else: c.rect(xx, yy - 1.8, xx + 9, yy + 1.8, K); xx += 13
c.circ(357, 259, 1.6, BRASS, K, 0.4)
# ---- the bench: green baize, brass-nailed edge
c.poly([(0, 338), (400, 338), (400, 600), (0, 600)], G)
c.rect(0, 332, 400, 340, MAH, K, 0.7)
for x in range(6, 400, 13): c.circ(x, 336, 1.3, BRASS)
for _ in range(1500):
    y = random.uniform(342, 600); x = random.uniform(0, 400); L = 2 + 4 * (y - 338) / 262
    c.line([(x, y), (x + L, y + random.uniform(-.4, .4))], random.choice([DG, DG, LG]), 0.45)
def shadow(x, y, rx, ry): c.ell(x + rx * 0.12, y + ry * 0.2, rx, ry, 0, DG)
# battery of four cells in a tray
shadow(86, 420, 86, 12)
c.poly([(8, 396), (166, 396), (172, 422), (2, 422)], MAH, K, 0.8); c.rect(2, 422, 172, 430, BR, K, 0.7)
for i in range(4):
    x = 30 + i * 38; yb = 408
    cyl(x, yb, 31, 62, GLASS, ICE, WH, top=GLASS)
    c.rect(x - 15.5, yb - 36, x + 15.5, yb, mix(B, WH, 0.45)); c.rect(x + 6, yb - 36, x + 15.5, yb, mix(B, WH, 0.2)); c.ell(x, yb - 36, 15.5, 4.2, 0, mix(B, WH, 0.3), B, 0.4)     # the acid
    c.ell(x, yb, 15.5, 4.8, 0, mix(B, WH, 0.2))
    c.rect(x - 9, yb - 74, x - 4, yb - 4, K); c.rect(x + 3, yb - 72, x + 8, yb - 6, mix(DB, WH, 0.6), K, 0.4)                    # carbon and zinc
    c.rect(x - 10.5, yb - 80, x - 2.5, yb - 74, BRASS, K, 0.4); c.rect(x + 1.5, yb - 78, x + 9.5, yb - 72, BRASS, K, 0.4)
    c.line([(x - 12, yb - 58), (x - 12, yb - 8)], WH, 0.8)
    if i < 3: c.line([(x + 5.5, yb - 78), (x + 18, yb - 92), (x + 31.5, yb - 80)], K, 1.8); c.line([(x + 5.5, yb - 78), (x + 18, yb - 92), (x + 31.5, yb - 80)], R, 1.0)
# paraffin lamp, lit against the dull afternoon
lx, ly = 204, 398
c.glow(lx, ly - 86, 74, Y, 0.55)
shadow(lx, ly, 24, 5); c.ell(lx, ly, 21, 5, 0, BRASS, K, 0.6); c.poly([(lx - 21, ly), (lx - 5, ly - 16), (lx + 5, ly - 16), (lx + 21, ly)], BRASS, K, 0.6)
c.ell(lx, ly - 36, 19, 17, 0, BRASS, K, 0.7); c.ell(lx - 6, ly - 40, 4, 8, 0.3, WH); c.ell(lx + 8, ly - 34, 7, 12, 0, OR)
c.rect(lx - 8, ly - 60, lx + 8, ly - 52, BR, K, 0.5); c.line([(lx + 8, ly - 56), (lx + 15, ly - 56)], K, 1.2); c.circ(lx + 16, ly - 56, 2.2, BRASS, K, 0.4)
chim = [(lx - 8, ly - 60), (lx - 14, ly - 80), (lx - 12, ly - 96), (lx - 6, ly - 112), (lx - 6, ly - 140), (lx + 6, ly - 140), (lx + 6, ly - 112), (lx + 12, ly - 96), (lx + 14, ly - 80), (lx + 8, ly - 60)]
c.poly(chim, mix(Y, WH, 0.6), K, 0.7); c.ell(lx, ly - 76, 3.4, 10, 0, Y); c.ell(lx, ly - 73, 1.8, 6, 0, WH); c.line([(lx - 9, ly - 66), (lx - 11.5, ly - 84), (lx - 9, ly - 98)], WH, 1.0)
# tuning coil (the jigger) on its cradle
tx0, tx1, ty = 246, 384, 396
shadow(315, 424, 78, 10)
c.poly([(tx0 - 8, 414), (tx1 + 8, 414), (tx1 + 12, 428), (tx0 - 12, 428)], MAH, K, 0.8)
c.rect(tx0, ty - 26, tx1, ty + 26, K); c.rect(tx0, ty - 25, tx1, ty + 25, OR)
c.rect(tx0, ty + 9, tx1, ty + 25, mix(R, K, 0.35)); c.rect(tx0, ty - 19, tx1, ty - 13, Y)
for i in range(70): x = tx0 + 1 + i * (tx1 - tx0 - 2) / 69; c.line([(x, ty - 25), (x, ty + 25)], K, 0.45)                           # the windings
for x in (tx0, tx1): c.ell(x, ty, 9, 32, 0, MAH, K, 0.8); c.ell(x, ty, 5.5, 23, 0, BR); c.circ(x, ty, 2.2, BRASS, K, 0.4)
c.line([(tx0 - 2, ty - 37), (tx1 + 2, ty - 37)], K, 3.0); c.line([(tx0 - 2, ty - 37.5), (tx1 + 2, ty - 37.5)], BRASS, 1.6)        # slider bar
for x in (tx0 - 2, tx1 + 2): c.line([(x, ty - 37), (x, ty - 28)], K, 2.4)
c.rect(300, ty - 43, 312, ty - 26, K); c.rect(301, ty - 42, 311, ty - 30, BRASS); c.circ(306, ty - 47, 5, K); c.circ(304.6, ty - 48.4, 1.4, WH)
for i in range(0, 11): c.line([(tx0 + 8 + i * 12, ty + 30), (tx0 + 8 + i * 12, ty + (36 if i % 5 == 0 else 33))], WH, 0.6)
# ---- coherer and tapper on a mahogany board
shadow(206, 498, 96, 14)
c.poly([(118, 462), (292, 462), (304, 494), (106, 494)], MAH, K, 0.8); c.rect(106, 494, 304, 503, BR, K, 0.7)
for i in range(7): c.line([(124 + i * 26, 465), (114 + i * 29, 492)], BR, 0.5)
for px in (150, 262):                                                # brass pillars
    c.rect(px - 3.6, 428, px + 3.6, 476, K); c.rect(px - 2.8, 428, px + 2.8, 476, BRASS); c.line([(px - 1.2, 430), (px - 1.2, 474)], WH, 0.7)
    c.ell(px, 477, 8, 3, 0, BRASS, K, 0.5); c.circ(px, 426, 4.6, BRASS, K, 0.6); c.circ(px - 1.2, 424.6, 1.2, WH)
c.rect(150, 436, 262, 448, K); c.rect(151, 437, 261, 447, GLASS); c.line([(152, 439), (260, 439)], WH, 1.2); c.line([(152, 446), (260, 446)], ICE, 0.9)    # glass tube
c.rect(156, 438, 198, 446, mix(DB, WH, 0.65), K, 0.4); c.rect(214, 438, 256, 446, mix(DB, WH, 0.65), K, 0.4)                            # silver plugs
for _ in range(60): c.circ(random.uniform(199, 213), random.uniform(441, 446), 0.6, K)                                             # the filings
for bx in (190, 222):                                                # tapper: two bobbins and a hammer
    c.rect(bx - 9, 462, bx + 9, 486, K); c.rect(bx - 8, 464, bx + 8, 484, R)
    for j in range(7): c.line([(bx - 8, 466 + j * 2.8), (bx + 8, 466 + j * 2.8)], BR, 0.5)
    c.rect(bx - 10, 460, bx + 10, 464, BUFF, K, 0.4); c.rect(bx - 10, 484, bx + 10, 488, BUFF, K, 0.4)
c.line([(176, 458), (236, 456)], K, 2.4); c.line([(176, 457.6), (236, 455.6)], mix(DB, WH, 0.7), 1.0); c.line([(206, 457), (206, 451)], K, 1.6); c.circ(206, 450.4, 2.6, BRASS, K, 0.5)
for tx in (128, 282):
    c.circ(tx, 484, 4.5, BRASS, K, 0.6); c.circ(tx, 484, 1.6, K)
# ---- wires: aerial from the window, battery to board, board to coil
def wire(pts, col, w=1.1):
    sm = []
    for i in range(len(pts) - 1):
        for t in [j / 8 for j in range(8)]:
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
            sm.append(tuple(0.5 * (2 * p1[k] + (p2[k] - p0[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
    sm.append(pts[-1]); c.line(sm, K, w + 1.0); c.line(sm, col, w)
wire([(38, 176), (44, 250), (120, 318), (226, 330), (246, 358)], BRASS)
wire([(150, 328), (132, 380), (160, 440), (150, 426)], R); wire([(262, 426), (300, 420), (306, 372)], R)
wire([(128, 484), (96, 470), (60, 452), (25.5, 446), (21, 332)], G if False else DB); wire([(384, 396), (396, 440), (360, 490), (282, 484)], DB)
# ---- telephone earpiece and its cord
wire([(282, 484), (300, 520), (262, 548), (300, 572), (322, 548)], mix(G, K, 0.3), 1.8)
ex, ey, ea = 342, 540, -0.5
ca, sa = math.cos(ea), math.sin(ea)
def E(u, v): return (ex + u * ca - v * sa, ey + u * sa + v * ca)
shadow(346, 556, 50, 10)
c.poly([E(-34, -8), E(24, -11), E(24, 11), E(-34, 8)], K); c.poly([E(-32, -5), E(22, -8), E(22, -3), E(-32, -1)], mix(DB, WH, 0.45))
c.ell(*E(30, 0), 9, 25, ea, K); c.ell(*E(34, 0), 8, 24, ea, mix(DB, WH, 0.3), K, 0.6); c.ell(*E(35, 0), 5, 16, ea, K); c.ell(*E(35.5, 0), 2, 6, ea, mix(DB, WH, 0.5))
c.ell(*E(-35, 0), 4, 8.5, ea, BRASS, K, 0.5)
# ---- Morse key
shadow(70, 560, 62, 12)
c.poly([(18, 534), (124, 534), (134, 562), (8, 562)], MAH, K, 0.8); c.rect(8, 562, 134, 570, BR, K, 0.7)
for px in (60, 82): c.rect(px - 3, 518, px + 3, 544, BRASS, K, 0.5)
c.poly([(22, 520), (118, 526), (118, 531), (22, 527)], K); c.poly([(24, 521), (116, 527), (116, 528.6), (24, 523)], BRASS)
c.ell(26, 513, 13, 4.2, 0, K); c.rect(22, 514, 30, 522, K); c.ell(26, 511.6, 9, 2.4, 0, mix(DB, WH, 0.45))
c.rect(108, 530, 116, 546, BRASS, K, 0.5); c.circ(71, 522, 2.4, BRASS, K, 0.4); c.circ(30, 550, 3.2, BRASS, K, 0.5); c.circ(112, 552, 3.2, BRASS, K, 0.5)
# ---- the notebook: what was heard
def N(u, v): return (150 + u * 0.98 - v * 0.2, 540 + u * 0.16 + v * 0.86)
c.poly([N(3, 5), N(135, 5), N(135, 77), N(3, 77)], DG)
c.poly([N(0, 0), N(132, 0), N(132, 72), N(0, 72)], WH, K, 0.7); c.line([N(66, 0), N(66, 72)], K, 0.6)
for j in range(1, 8):
    c.line([N(5, j * 9), N(62, j * 9)], ICE, 0.45); c.line([N(70, j * 9), N(128, j * 9)], ICE, 0.45)
for j in range(1, 4): c.line([N(8 + random.uniform(0, 4), j * 9 - 2)] + [N(8 + k * 5, j * 9 - 2 + random.uniform(-1.6, 1.6)) for k in range(1, int(random.uniform(7, 11)))], DB, 0.6)
c.rtext(*N(88, 12), "12.30", 12, DB, -9, "DejaVuSerif.ttf")
for row, n in ((30, 3), (46, 3), (62, 2)):
    for k in range(n):
        for d in range(3): c.circ(*N(76 + k * 19 + d * 4.6, row), 1.7, K if (row, k) != (30, 0) else R)
p0, p1 = N(20, 62), N(70, 44)
c.line([p0, p1], K, 3.6); c.line([p0, p1], Y, 2.4); c.line([p1, (p1[0] + 5, p1[1] - 2)], BUFF, 2.4); c.circ(p1[0] + 6.5, p1[1] - 2.6, 0.9, K); c.line([p0, (p0[0] - 3, p0[1] + 1)], R, 2.6)
c.save()

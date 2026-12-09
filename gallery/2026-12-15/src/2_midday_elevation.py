"""Midday: the engineer's sheet — elevation of a 300-metre iron tower, with details, dimensions and a title block."""
import math, random
from common import *
random.seed(1832)
ICE = mix(B, WH, 0.72); WASH = mix(B, WH, 0.45); BR = mix(R, K, 0.5); BUFF = mix(Y, WH, 0.6); GR = mix(K, WH, 0.5)
c = C(WH)
SER = "DejaVuSerif.ttf"; BOLD = "DejaVuSerif-Bold.ttf"; IT = "DejaVuSansMono-Oblique.ttf"
# squared paper and the sheet border
for i in range(0, 400, 8): c.line([(i, 0), (i, 600)], ICE, 0.7 if i % 40 == 0 else 0.35)
for j in range(0, 600, 8): c.line([(0, j), (400, j)], ICE, 0.7 if j % 40 == 0 else 0.35)
c.line([(7, 7), (393, 7), (393, 593), (7, 593), (7, 7)], K, 1.6); c.line([(11, 11), (389, 11), (389, 589), (11, 589), (11, 11)], K, 0.5)
CXT, BY, KM = 128, 508, 1.42
P = lambda x, z: (CXT + x * KM, BY - z * KM)
# ground, masonry feet in section, the river bank; a six-storey house, trees and people for scale
c.line([(12, BY), (262, BY)], K, 1.3)
for x in range(14, 262, 5): c.line([(x, BY + 1), (x - 5, BY + 7)], K, 0.45)
for s in (-1, 1):
    for xx in (tw(0), ti(0)):
        x0 = CXT + s * xx * KM
        c.poly([(x0 - 7, BY + 1), (x0 + 7, BY + 1), (x0 + 10, BY + 15), (x0 - 10, BY + 15)], WASH, K, 0.7)
        for j in range(3): c.line([(x0 - 8 - j * 0.6, BY + 4 + j * 4), (x0 + 8 + j * 0.6, BY + 4 + j * 4)], K, 0.4)
hx = 226
c.poly([(hx, BY), (hx + 24, BY), (hx + 24, BY - 26), (hx + 21, BY - 32), (hx + 3, BY - 32), (hx, BY - 26)], BUFF, K, 0.7)
for r in range(5):
    for q in range(4): c.poly([(hx + 3 + q * 5.2, BY - 4 - r * 5), (hx + 6 + q * 5.2, BY - 4 - r * 5), (hx + 6 + q * 5.2, BY - 7.5 - r * 5), (hx + 3 + q * 5.2, BY - 7.5 - r * 5)], K)
for tx, th in ((16, 16), (24, 21), (34, 17), (206, 19), (216, 15)):
    c.line([(tx, BY), (tx, BY - th * 0.5)], K, 0.9); c.circ(tx, BY - th * 0.68, th * 0.36, G, K, 0.5)
for px in (60, 70, 96, 128, 133, 160, 188, 196): c.line([(px, BY), (px, BY - 2.6)], K, 1.0); c.circ(px, BY - 3.5, 0.9, K)
# the tower: blue wash behind the ironwork, then the lattice in ink
zs = [i * 3 for i in range(46)]
for s in (-1, 1): c.poly([P(s * tw(z), z) for z in zs] + [P(s * ti(z), z) for z in zs[::-1]], ICE)
c.poly([P(-tw(z), z) for z in range(135, 277, 3)] + [P(tw(z), z) for z in range(276, 134, -3)], ICE)
c.tower(CXT, BY, KM, K, 0.55, deck=BR)
c.line([P(0, -6), P(0, 318)], R, 0.5)                                     # centre line, chain-dotted
for z in range(-6, 318, 9): c.circ(*P(0, z + 6), 0.7, R)
x0, y0 = P(0, 312); c.poly([(x0, y0), (x0 + 11, y0 + 2.5), (x0, y0 + 5)], R, K, 0.4)
c.balloon(196, 150, 7.5)
# dimensions in red: levels on the left, widths below
def arrow(x, y, dx, dy):
    n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
    c.poly([(x, y), (x - dx * 5 - dy * 1.6, y - dy * 5 + dx * 1.6), (x - dx * 5 + dy * 1.6, y - dy * 5 - dx * 1.6)], R)
DX = 26
for z, lab in ((57, "57"), (115, "115"), (276, "276"), (300, "300 m")):
    y = BY - z * KM
    c.line([(DX - 6, y), (CXT - tw(min(z, 276)) * KM - 8, y)], R, 0.45)
    c.text(DX + 4, y - 6.5, lab, 9, R, BOLD, anchor="lm")
c.line([(DX, BY), (DX, BY - 300 * KM)], R, 0.6); arrow(DX, BY, 0, 1); arrow(DX, BY - 300 * KM, 0, -1)
for z in (57, 115, 276): c.line([(DX - 3, BY - z * KM + 3), (DX + 3, BY - z * KM - 3)], R, 0.8)
yb = BY + 26
c.line([P(-62.5, 0)[0:1] + (yb,), P(62.5, 0)[0:1] + (yb,)], R, 0.6); arrow(P(-62.5, 0)[0], yb, -1, 0); arrow(P(62.5, 0)[0], yb, 1, 0)
for s in (-1, 1): c.line([(P(s * 62.5, 0)[0], BY + 16), (P(s * 62.5, 0)[0], yb + 4)], R, 0.45)
c.text(CXT, yb + 9, "125 m", 9, R, BOLD)
# ---- details down the right-hand side, each keyed to the elevation by a letter
def ring(x, y, r, letter, fromxy):
    c.line([fromxy, (x - r * 0.8, y + (fromxy[1] - y) * 0.2)], GR, 0.5); c.circ(fromxy[0], fromxy[1], 5, None, R, 0.7)
    c.circ(x, y, r, WH, K, 1.2); c.circ(x, y, r + 2.5, None, K, 0.4)
    c.circ(x + r * 0.78, y - r * 0.78, 7.5, WH, K, 0.8); c.text(x + r * 0.78, y - r * 0.78, letter, 9.5, K, BOLD)
def clipped(x, y, r, draw):
    lay = C(WH); draw(lay)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    c.im.paste(lay.im, (0, 0), m)
AX, AY, AR = 322, 86, 56                                                  # A: a riveted node with its gusset plate
ring(AX, AY, AR, "A", P(tw(200), 200))
def node(l):
    for ang, wd in ((0.5, 15), (2.3, 11), (-1.57, 17), (1.57, 17), (3.9, 11), (-0.6, 13)):
        ca, sa = math.cos(ang), math.sin(ang)
        q = [(AX + 80 * ca - wd / 2 * sa, AY + 80 * sa + wd / 2 * ca), (AX + 80 * ca + wd / 2 * sa, AY + 80 * sa - wd / 2 * ca), (AX + wd / 2 * sa, AY - wd / 2 * ca), (AX - wd / 2 * sa, AY + wd / 2 * ca)]
        l.poly(q, ICE if abs(ca) > 0.1 else WASH, K, 0.8)
        for d in range(10, 80, 7):
            for o in (-0.3, 0.3): l.circ(AX + d * ca - o * wd * sa, AY + d * sa + o * wd * ca, 1.25, WH, K, 0.5)
    l.poly([(AX - 22, AY - 30), (AX + 24, AY - 30), (AX + 30, AY + 6), (AX + 14, AY + 30), (AX - 18, AY + 30), (AX - 28, AY + 2)], BUFF, K, 1.0)
    for i in range(-3, 4):
        for j in range(-4, 5):
            if abs(i) + abs(j) < 6: l.circ(AX + i * 6.4, AY + j * 6.4, 1.7, K if (i + j) % 2 else R)
clipped(AX, AY, AR, node); c.circ(AX, AY, AR, None, K, 1.2)
BX, BYc, BRr = 328, 232, 50                                               # B: one panel of the lattice, with a painter on it
ring(BX, BYc, BRr, "B", P(tw(80) - 6, 80))
def panel(l):
    A = [(BX - 34 + i * 2.5, BYc + 60 - i * 30) for i in range(5)]; Bq = [(BX + 20 + i * 4, BYc + 60 - i * 30) for i in range(5)]
    l.truss(A, Bq, K, 2.2, 4.5); l.truss(A, Bq, WASH, 0.7, 2.0)
    for i in range(5):
        for t in (0, 1): l.circ(A[i][0] * (1 - t) + Bq[i][0] * t, A[i][1], 3.2, BUFF, K, 0.6)
    mx, my = BX - 4, BYc + 0                                              # the painter
    l.line([(mx - 14, my + 14), (mx + 14, my + 14)], BR, 2.0); l.line([(mx - 12, my + 14), (mx - 16, my - 40)], K, 0.5); l.line([(mx + 12, my + 14), (mx + 18, my - 40)], K, 0.5)
    l.line([(mx - 3, my + 14), (mx - 2, my + 2)], K, 3); l.line([(mx + 3, my + 14), (mx + 2, my + 2)], K, 3)
    l.poly([(mx - 5, my + 3), (mx + 5, my + 3), (mx + 4, my - 10), (mx - 4, my - 10)], B, K, 0.5); l.circ(mx, my - 14, 3.6, BUFF, K, 0.6); l.poly([(mx - 4.5, my - 15.5), (mx + 4.5, my - 15.5), (mx + 2, my - 19), (mx - 2, my - 19)], K)
    l.line([(mx + 4, my - 8), (mx + 12, my - 14), (mx + 15, my - 20)], K, 2.0); l.line([(mx + 15, my - 20), (mx + 16, my - 26)], BR, 1.6)
    l.poly([(mx + 8, my + 13), (mx + 14, my + 13), (mx + 13.4, my + 6), (mx + 8.6, my + 6)], R, K, 0.5)
clipped(BX, BYc, BRr, panel); c.circ(BX, BYc, BRr, None, K, 1.2)
EX, EY, ER = 330, 372, 48                                                 # C: the shoe of a leg on its masonry, with anchor bolts
ring(EX, EY, ER, "C", P(tw(0) - 13, 3))
def shoe(l):
    for j in range(6):
        for i in range(-4, 5):
            x = EX + i * 22 + (11 if j % 2 else 0); y = EY + 4 + j * 11
            l.poly([(x - 11, y), (x + 11, y), (x + 11, y + 11), (x - 11, y + 11)], BUFF if (i + j) % 3 else WH, K, 0.6)
    l.poly([(EX - 30, EY + 4), (EX + 12, EY + 4), (EX + 4, EY - 8), (EX - 20, EY - 8)], K)
    l.poly([(EX - 22, EY - 8), (EX + 4, EY - 8), (EX + 40, EY - 70), (EX + 18, EY - 70)], ICE, K, 1.0)
    for d in range(0, 64, 9):
        t = d / 62; l.line([(EX - 22 + 40 * t, EY - 8 - 62 * t), (EX + 4 + 36 * t + 5, EY - 8 - 62 * t - 8)], K, 0.7); l.circ(EX - 18 + 40 * t, EY - 11 - 62 * t, 1.3, R)
    for bx in (-24, 6): l.line([(EX + bx, EY - 12), (EX + bx + 5, EY + 60)], R, 1.6); l.poly([(EX + bx - 3, EY - 14), (EX + bx + 3, EY - 14), (EX + bx + 3, EY - 9), (EX + bx - 3, EY - 9)], K)
clipped(EX, EY, ER, shoe); c.circ(EX, EY, ER, None, K, 1.2)
c.text(AX, AY + AR + 11, "noeud riveté", 9, K, IT); c.text(BX, BYc + BRr + 11, "treillis, 1 panneau", 9, K, IT); c.text(EX, EY + ER + 11, "sabot et ancrage", 9, K, IT)
# scale bar and title block
sx, sy = 270, 458
for i in range(5): c.poly([(sx + i * 20, sy), (sx + i * 20 + 20, sy), (sx + i * 20 + 20, sy + 4), (sx + i * 20, sy + 4)], K if i % 2 == 0 else WH, K, 0.5)
c.text(sx, sy + 11, "0", 8.5, K); c.text(sx + 100, sy + 11, "70 m", 8.5, K)
c.poly([(196, 548), (389, 548), (389, 589), (196, 589)], WH, K, 1.2); c.line([(196, 572), (389, 572)], K, 0.6); c.line([(318, 572), (318, 589)], K, 0.6)
c.text(292, 560, "TOUR DE 300 MÈTRES", 11.5, K, BOLD); c.text(257, 581, "Élévation · détails A, B, C", 8.5, K); c.text(353, 581, "Pl. XV", 9, R, BOLD)
# the draughtsman's things left on the sheet: dividers and a pencil
c.line([(26, 582), (136, 562)], K, 4.2); c.line([(26, 582), (136, 562)], Y, 3.0); c.poly([(136, 559.8), (148, 560), (136.6, 564.2)], BUFF, K, 0.5); c.poly([(144, 560), (148, 560), (145, 561.6)], K)
c.line([(22, 581.6), (28, 582.6)], R, 4.0)
c.line([(166, 546), (152, 584)], GR, 2.2); c.line([(166, 546), (184, 582)], GR, 2.2); c.circ(166, 546, 4, K); c.circ(166, 546, 1.6, Y)
c.save()

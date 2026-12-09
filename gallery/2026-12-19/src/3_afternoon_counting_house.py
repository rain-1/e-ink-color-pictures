"""Afternoon: the counting-house at three o'clock - a wall of ledgers, a high desk, fog at the window, one candle."""
import math, random
from common import *
random.seed(43)
DG = mix(G, K, 0.5); DDG = mix(G, K, 0.72); OR = mix(Y, R, 0.5); BROWN = mix(mix(R, Y, 0.4), K, 0.55); DBR = mix(mix(R, Y, 0.3), K, 0.75)
BUFF = mix(Y, WH, 0.5); CREAM = mix(Y, WH, 0.8); DR = mix(R, K, 0.4); IND = mix(B, K, 0.5); FOG = mix(Y, WH, 0.55); TAN = mix(mix(Y, R, 0.35), WH, 0.25)
c = C(G)
# wallpaper: a small diaper pattern, so the green stays calm but is not empty
for i in range(-1, 28):
    for j in range(0, 34):
        x, y = i * 15 + (j % 2) * 7.5, j * 13
        c.line([(x, y - 3.5), (x + 3, y), (x, y + 3.5), (x - 3, y), (x, y - 3.5)], DG, 0.5); c.circ(x, y, 0.7, mix(G, Y, 0.5))
# wainscot and floor
c.rect(0, 440, 400, 520, DG, K, 0.8)
for x in range(-10, 400, 44):
    c.rect(x + 4, 450, x + 40, 512, DDG, K, 0.5); c.line([(x + 6, 452), (x + 38, 452)], G, 0.5); c.line([(x + 6, 452), (x + 6, 510)], G, 0.5)
c.line([(0, 440), (400, 440)], K, 1.5); c.rect(0, 436, 400, 441, DDG, K, 0.5)
c.rect(0, 520, 400, 600, BROWN)
for k in range(-12, 13):                                             # boards running to a vanishing point behind the desk
    c.line([(200 + k * 20, 520), (200 + k * 62, 600)], DBR, 0.9)
for k in range(40): x = random.uniform(0, 400); y = random.uniform(524, 598); c.line([(x, y), (x + random.uniform(6, 18), y)], DBR, 0.4)
# ---- the bookcase: seven shelves of ledgers
X0, X1, Y0, Y1 = 14, 232, 22, 438
c.rect(X0 - 5, Y0 - 8, X1 + 5, Y1, DBR, K, 0.8); c.rect(X0 - 9, Y0 - 14, X1 + 9, Y0 - 7, BROWN, K, 0.7)
c.rect(X0, Y0, X1, Y1 - 4, K)
SPINE = [DR, R, BROWN, mix(B, K, 0.25), DG, TAN, TAN, DR, BROWN, R, B, mix(OR, K, 0.25), mix(Y, K, 0.3), CREAM]
def ledger(x, yb, w, h, col, lean=0.0):
    P = lambda u, v: (x + u + lean * v, yb - v)
    c.poly([P(0, 0), P(w, 0), P(w, h), P(0, h)], col, K if col != K else BROWN, 0.5)
    gold = Y if col not in (TAN, CREAM) else R
    for f in (0.12, 0.18, 0.82, 0.88): c.line([P(0.6, h * f), P(w - 0.6, h * f)], gold, 0.5)
    if w > 6:                                                       # paper label with a scrawl
        c.poly([P(1, h * 0.46), P(w - 1, h * 0.46), P(w - 1, h * 0.7), P(1, h * 0.7)], CREAM, K, 0.3)
        for f in (0.52, 0.58, 0.64): c.line([P(2, h * f), P(w - 2 - (f * 50 % 2), h * f)], K, 0.35)
    else: c.circ(*P(w / 2, h * 0.58), 0.8, gold)
    c.line([P(0.7, 1), P(0.7, h - 1)], mix(col, WH, 0.35), 0.4)
shelves = [Y0 + 58 * (k + 1) for k in range(7)]
for si, yb in enumerate(shelves):
    c.rect(X0, yb, X1, yb + 4, BROWN, K, 0.5)
    x = X0 + 1.5
    while x < X1 - 5:
        r = random.random()
        if r < 0.1 and x < X1 - 34:                                 # a pile laid flat
            n = random.randint(3, 6)
            for k in range(n):
                hh = random.uniform(5, 8); ww = random.uniform(24, 30); col = random.choice(SPINE)
                c.rect(x + random.uniform(0, 2), yb - (k + 1) * 7, x + ww, yb - k * 7, col, K if col != K else BROWN, 0.4); c.line([(x + 4, yb - k * 7 - 3.5), (x + 9, yb - k * 7 - 3.5)], Y, 0.6)
                c.rect(x + ww - 1.5, yb - (k + 1) * 7 + 1, x + ww, yb - k * 7 - 1, CREAM)
            x += 32
        elif r < 0.18 and x < X1 - 30:                              # deed box with a number
            c.rect(x, yb - 26, x + 27, yb, K, TAN, 0.6); c.rect(x + 3, yb - 22, x + 24, yb - 12, CREAM, K, 0.3)
            c.text(x + 13.5, yb - 17.2, str(random.randint(11, 98)), 8, K, font="DejaVuSerif-Bold.ttf"); c.circ(x + 13.5, yb - 6, 1.6, Y); x += 29.5
        elif r < 0.24 and x < X1 - 22:                              # pigeon-hole of rolled papers tied in red tape
            for a in range(3):
                for b in range(4 - a):
                    cx, cy = x + 4 + b * 6.2 + a * 3.1, yb - 3.6 - a * 5.6; c.circ(cx, cy, 3.1, CREAM, K, 0.4); c.circ(cx, cy, 1.1, None, K, 0.3); c.line([(cx - 3, cy), (cx - 1.2, cy)], R, 0.8)
            x += 27
        else:
            w = random.choice([4, 5, 6, 7, 8, 9, 11]); h = random.uniform(34, 51); lean = 0.0
            if random.random() < 0.07 and x + w + 12 < X1: lean = 0.22
            if x + w > X1 - 1: break
            ledger(x, yb, w, h, random.choice(SPINE), lean); x += w + (h * lean if lean else 0) + random.choice([0, 0, 0.5])
    for k in range(5): xx = random.uniform(X0 + 5, X1 - 5); c.line([(xx, yb + 4), (xx + random.uniform(-2, 2), yb + 4 + random.uniform(3, 7))], mix(K, WH, 0.5), 0.3)   # cobweb threads
# ---- the window: small panes, fog, the chimneys opposite
WX0, WX1, WY0, WY1 = 262, 384, 40, 282
c.rect(WX0 - 8, WY0 - 8, WX1 + 8, WY1 + 12, DBR, K, 0.8); c.rect(WX0, WY0, WX1, WY1, FOG)
c.circ(350, 96, 15, mix(OR, WH, 0.35)); c.circ(350, 96, 11, OR)                                  # the sun, a dull red coin already going down
far = mix(mix(B, K, 0.5), FOG, 0.55); near = mix(B, K, 0.6)
for bx, bw, bh, col in ((262, 40, 70, far), (300, 34, 92, far), (336, 48, 62, far), (262, 52, 40, near), (318, 66, 52, near)):
    top = WY1 - bh - (60 if col == far else 0)
    c.rect(bx, top, min(bx + bw, WX1), WY1, col)
    for k in range(3):
        px = bx + 6 + k * 7
        if px < WX1 - 4: c.rect(px, top - 9, px + 4, top, col); c.rect(px + 0.5, top - 13, px + 3.5, top - 9, OR if col == near else far)
    if col == near:
        for wx in range(int(bx) + 6, int(min(bx + bw, WX1)) - 6, 12): c.rect(wx, top + 10, wx + 6, top + 20, Y if (wx // 3) % 2 else K, K, 0.3)
for sx, sy in ((270, 172), (332, 164), (306, 122)):
    for k in range(9): c.circ(sx + k * 2.6 + 2 * math.sin(k), sy - k * 5, 2 + k * 0.7, mix(FOG, WH, 0.6))
for k in range(1, 4): c.line([(WX0 + k * (WX1 - WX0) / 4, WY0), (WX0 + k * (WX1 - WX0) / 4, WY1)], DBR, 2.2)
for k in range(1, 6): c.line([(WX0, WY0 + k * (WY1 - WY0) / 6), (WX1, WY0 + k * (WY1 - WY0) / 6)], DBR, 2.2 if k != 3 else 4.5)
for a in range(4):                                                   # frost creeping from the corners of the panes
    for b in range(6):
        px, py = WX0 + a * 30.5, WY0 + (b + 1) * 40.3
        for k in range(5): c.line([(px + 2, py - 2), (px + 2 + (9 - k * 1.6) * math.cos(-k * 0.38), py - 2 + (9 - k * 1.6) * math.sin(-k * 0.38))], WH, 0.5)
c.rect(WX0 - 12, WY1 + 4, WX1 + 12, WY1 + 12, BROWN, K, 0.7)
c.robin(288, WY1 - 2.5, 15, K)                                       # outside on the sill, looking in
# clock, hat and comforter on their pegs
c.circ(248, 318, 15, DBR, K, 0.8); c.circ(248, 318, 12, CREAM, K, 0.5)
for k in range(12): c.line([(248 + 9.5 * math.sin(k * 0.5236), 318 - 9.5 * math.cos(k * 0.5236)), (248 + 11.5 * math.sin(k * 0.5236), 318 - 11.5 * math.cos(k * 0.5236))], K, 0.6)
c.line([(248, 318), (255.5, 318)], K, 1.2); c.line([(248, 318), (248, 308)], K, 0.8); c.circ(248, 318, 1.1, K)
c.rect(245, 333, 251, 372, DBR, K, 0.5); c.circ(248, 368, 3.6, Y, K, 0.5)
c.rect(300, 312, 392, 317, DBR, K, 0.5)
for px in (316, 346, 376): c.line([(px, 315), (px, 322)], K, 1.6)
c.rect(308, 300, 324, 322, K, mix(K, WH, 0.5), 0.5); c.line([(303, 322), (329, 322)], K, 2.2); c.line([(309, 318), (323, 318)], mix(K, WH, 0.5), 0.6)
sc = [(346 + 2.5 * math.sin(t * 9), 322 + 96 * t) for t in [k / 24 for k in range(25)]]
c.taper(sc, 8.5, 7.5, K); c.taper(sc, 7, 6, WH)
for k in range(1, 24, 2): c.line([(sc[k][0] - 3.4, sc[k][1]), (sc[k][0] + 3.4, sc[k][1])], R, 2.0)
for k in range(-3, 4): c.line([(sc[-1][0] + k, sc[-1][1]), (sc[-1][0] + k * 1.3, sc[-1][1] + 6)], R, 0.5)
c.poly([(368, 322), (388, 322), (394, 420), (384, 428), (364, 420)], IND, K, 0.6); c.line([(378, 324), (379, 424)], K, 0.6); [c.circ(381, 345 + k * 16, 1.1, Y) for k in range(4)]
# ---- the high desk, the open ledger, the stool, and the one candle
c.poly([(250, 470), (392, 470), (396, 600), (246, 600)], DBR, K, 0.9)
for x in (262, 310, 358): c.rect(x, 482, x + 30, 600, BROWN, K, 0.5); c.circ(x + 15, 500, 1.8, Y, K, 0.4)
c.poly([(240, 470), (400, 470), (400, 440), (252, 418)], BROWN, K, 0.9)                           # sloping top
c.poly([(270, 462), (330, 462), (334, 430), (276, 424)], CREAM, K, 0.6); c.poly([(330, 462), (388, 462), (390, 440), (334, 430)], CREAM, K, 0.6)
for k in range(1, 8):
    c.line([(273 + k * 0.6, 462 - k * 4.4), (329 + k * 0.5, 462 - k * 4.0)], B if k != 4 else R, 0.35); c.line([(333 + k * 0.4, 462 - k * 3.7), (387 + k * 0.3, 462 - k * 2.9)], B, 0.35)
    for q in range(5): c.line([(280 + q * 9 + k, 460 - k * 4.3), (285 + q * 9 + k, 460 - k * 4.3)], K, 0.6)
c.line([(318, 462), (321, 428)], R, 0.5); c.line([(376, 462), (378, 438)], R, 0.5)
c.line([(352, 446), (392, 398)], K, 0.8); c.poly([(366, 430), (392, 398), (396, 404), (384, 420)], WH, K, 0.4)   # the quill
c.rect(250, 404, 264, 420, K, mix(K, WH, 0.5), 0.5); c.rect(253, 400, 261, 405, IND, K, 0.4)                   # inkwell
CX, CY = 222, 500                                                    # candle on a three-legged table of its own
for r, col in ((46, mix(G, Y, 0.3)), (34, mix(G, Y, 0.55)), (22, mix(Y, WH, 0.2))): c.circ(CX, CY - 46, r, col)
for k in range(24):
    a = k * math.pi / 12; c.line([(CX + 24 * math.cos(a), CY - 46 + 24 * math.sin(a)), (CX + (50 if k % 2 else 60) * math.cos(a), CY - 46 + (50 if k % 2 else 60) * math.sin(a))], Y, 0.7)
c.rect(CX - 3.5, CY - 34, CX + 3.5, CY, CREAM, K, 0.6); c.line([(CX - 2, CY - 30), (CX - 2.4, CY - 20)], WH, 1.2); c.ell(CX + 3.6, CY - 26, 1.3, 4, 0, CREAM, K, 0.3)
c.line([(CX, CY - 34), (CX, CY - 38)], K, 0.7)
c.poly([(CX, CY - 58), (CX + 4.4, CY - 44), (CX, CY - 37), (CX - 4.4, CY - 44)], WH, OR, 1.2); c.poly([(CX, CY - 50), (CX + 2, CY - 43), (CX, CY - 39), (CX - 2, CY - 43)], Y)
c.poly([(CX - 12, CY), (CX + 12, CY), (CX + 8, CY + 6), (CX - 8, CY + 6)], Y, K, 0.6); c.circ(CX + 14, CY + 2, 3.5, None, K, 0.9)
c.rect(CX - 30, CY + 6, CX + 30, CY + 11, BROWN, K, 0.7)
for dx in (-24, 0, 24): c.line([(CX + dx * 0.6, CY + 11), (CX + dx, 600)], K, 3.2); c.line([(CX + dx * 0.6, CY + 11), (CX + dx, 600)], BROWN, 1.8)
for k in range(4): c.ell(CX - 20 + k * 1.2, CY + 4 - k * 2.6, 5, 1.4, 0, Y, K, 0.4)             # a short stack of sovereigns
# coal scuttle with a single coal's worth of fire, and a mouse
c.poly([(52, 600), (44, 548), (104, 540), (98, 600)], K, mix(K, WH, 0.55), 0.8); c.line([(44, 548), (74, 520), (104, 540)], mix(K, WH, 0.55), 1.2)
for k in range(7): c.circ(52 + k * 7.5, 546 - (k % 2) * 3, 4.2, K, mix(K, WH, 0.45), 0.5)
c.circ(82, 543, 3.4, R); c.circ(82, 543, 1.6, Y)
mx, my = 150, 590
c.ell(mx, my - 4, 8, 4.4, 0, mix(K, WH, 0.55), K, 0.5); c.circ(mx + 7, my - 6.5, 2.6, mix(R, WH, 0.6), K, 0.4); c.circ(mx + 9.5, my - 3.6, 0.7, K)
c.line([(mx - 8, my - 3), (mx - 16, my - 1), (mx - 22, my - 5)], mix(R, WH, 0.5), 0.8)
c.save()

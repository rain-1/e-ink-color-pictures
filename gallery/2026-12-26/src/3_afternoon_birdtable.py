"""Afternoon: the bird table against the holly hedge — everyone comes in before the light goes."""
import math, random
from common import *
random.seed(326)
c = C(G)
WOOD = mix(ORG, BRN, 0.45); WOODD = mix(BRN, K, 0.3); SLATE = mix(B, WH, 0.45)
# ---- the hedge: holly, leaf by leaf, with its berries
def holly(x, y, a, L, fill, vein):
    ca, sa = math.cos(a), math.sin(a)
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    seq = [i / 16 for i in range(17)]; pts = []
    for s in (1, -1):
        for t in (seq if s == 1 else seq[::-1]):
            pts.append(P(L * t, s * L * 0.3 * math.sin(math.pi * t) * (0.5 + 0.5 * abs(math.cos(t * math.pi * 4)))))
    c.poly(pts, fill, K, 0.5); c.line([P(0, 0), P(L, 0)], vein, 0.7)
    for i in range(1, 5):
        for s in (-1, 1): c.line([P(L * i / 5 - 2, 0), P(L * i / 5 + 2.5, s * L * 0.2)], vein, 0.4)
for layer, (n, fill, vein) in enumerate(((150, mix(G, K, 0.72), DKG), (170, DKG, G), (70, mix(G, K, 0.25), OLV))):
    for _ in range(n):
        x, y = random.uniform(-20, 420), random.uniform(-20, 520)
        if layer == 2 and 80 < x < 320 and 140 < y < 340: continue
        holly(x, y, random.uniform(0, 6.283), random.uniform(26, 40), fill, vein)
    if layer == 1:
        for _ in range(26):
            x, y = random.uniform(0, 400), random.uniform(0, 500)
            for i in range(random.randint(3, 6)):
                bx, by = x + random.gauss(0, 4), y + random.gauss(0, 4)
                c.circ(bx, by, 3.0, R, K, 0.5); c.circ(bx - 0.9, by - 0.9, 0.7, WH)
# ---- snow on the ground, tracks, spilt seed
c.poly([(0, 600), (0, 508)] + [(x, 505 + 7 * math.sin(x * 0.025) + 3 * math.sin(x * 0.09)) for x in range(0, 401, 6)] + [(400, 600)], WH, K, 0.5)
for i in range(9):
    yy = 520 + i * 9; c.line([(x, yy + 3 * math.sin(x * 0.04 + i)) for x in range(i * 17 % 60, 400, 9)][: 12 + i * 3], ICE, 0.7)
for i in range(11):
    x, y = 250 + i * 13, 592 - i * 5 - (i % 2) * 5
    for a in (-0.5, 0, 0.5): c.line([(x, y), (x + 5 * math.sin(a + 1.0), y - 5 * math.cos(a + 1.0))], SLATE, 0.8)
for _ in range(140):
    x, y = random.gauss(200, 70), random.uniform(520, 596)
    c.ell(x, y, 1.5, 0.8, random.uniform(0, 3), random.choice([K, K, BRN, Y, ORG]))
# ---- the table: post, platform, shingled roof with snow
c.poly([(189, 600), (190, 322), (212, 322), (213, 600)], WOOD, K, 0.8)
for i in range(5): c.line([(192 + i * 4.4, 330), (192 + i * 4.4 + math.sin(i * 2) * 1.5, 598)], WOODD, 0.5)
c.ell(201, 450, 4, 6, 0, WOODD, K, 0.5); c.ell(201, 450, 1.6, 2.8, 0, K)
for s in (-1, 1): c.poly([(201 + s * 11, 372), (201 + s * 62, 328), (201 + s * 74, 328), (201 + s * 11, 386)], WOODD, K, 0.6)
for x in (112, 290): c.poly([(x - 4, 316), (x - 4, 214), (x + 4, 214), (x + 4, 316)], WOOD, K, 0.6)
c.poly([(84, 312), (316, 312), (316, 328), (84, 328)], WOOD, K, 0.8); c.line([(86, 318), (314, 318)], WOODD, 0.6)
c.poly([(80, 304), (320, 304), (320, 313), (80, 313)], WOODD, K, 0.7)
for i in range(1, 12): c.line([(80 + i * 20, 305), (80 + i * 20, 312)], K, 0.4)
c.poly([(66, 226), (200, 146), (334, 226), (334, 236), (200, 158), (66, 236)], WOODD, K, 0.8)
c.poly([(74, 228), (200, 154), (326, 228)], mix(G, K, 0.8))
c.poly([(100, 226), (200, 168), (300, 226)], WOOD, K, 0.6)
for r in range(1, 6):
    yy = 168 + r * 10.5; hw = (yy - 168) / 58 * 100
    c.line([(200 - hw, yy), (200 + hw, yy)], K, 0.5)
    for k in range(int(hw * 2 / 12) + 1): c.line([(200 - hw + 6 * (r % 2) + k * 12, yy), (200 - hw + 6 * (r % 2) + k * 12, yy + 10.5)], WOODD, 0.5)
c.circ(200, 196, 9, K); c.circ(200, 196, 7, mix(G, K, 0.85)); c.line([(200, 205), (200, 214)], WOODD, 2)     # nest-box hole, a peg
snow = [(62, 226)] + [(62 + 138 * t, 224 - 80 * t - 7 * math.sin(math.pi * t) - 2 * math.sin(t * 19)) for t in [i / 20 for i in range(21)]] + \
       [(200 + 138 * t, 144 + 80 * t - 7 * math.sin(math.pi * (1 - t)) - 2 * math.sin(t * 23)) for t in [i / 20 for i in range(21)]] + [(338, 226), (200, 146)]
c.poly(snow, WH, K, 0.6)
for i in range(9): c.line([(84 + i * 12, 212 - i * 7.0), (92 + i * 12, 210 - i * 7.2)], ICE, 0.7); c.line([(222 + i * 12, 158 + i * 7.0), (230 + i * 12, 164 + i * 7.2)], ICE, 0.7)
for x, L in ((72, 12), (84, 7), (318, 14), (328, 8), (306, 6)): c.poly([(x - 1.6, 232), (x + 1.6, 232), (x, 232 + L)], WH, SLATE, 0.4)   # icicles
# seed on the table, a water dish, half an apple
for _ in range(90): c.ell(random.gauss(200, 38), random.uniform(306, 311), 1.6, 0.9, random.uniform(0, 3), random.choice([K, Y, BRN, ORG, WH]))
c.ell(200, 303, 17, 4.5, 0, ICE, K, 0.6); c.ell(200, 302.5, 13, 2.8, 0, WH)
# peanut feeder on the left arm, coconut on the right
c.line([(84, 318), (56, 318), (56, 346)], K, 1.4); c.line([(316, 318), (350, 318), (350, 372)], K, 1.2)
c.poly([(46, 346), (66, 346), (68, 352), (44, 352)], R, K, 0.6)
c.poly([(45, 352), (67, 352), (67, 430), (45, 430)], mix(ORG, WH, 0.35), K, 0.6)
for _ in range(60): c.ell(random.uniform(47, 65), random.uniform(354, 428), 2.6, 1.7, random.uniform(0, 3), random.choice([ORG, BUFF, mix(ORG, BRN, 0.4)]), BRN, 0.3)
for i in range(-8, 12):
    c.line([(45, 352 + i * 8), (67, 352 + i * 8 + 22)], K, 0.4); c.line([(67, 352 + i * 8), (45, 352 + i * 8 + 22)], K, 0.4)
c.poly([(43, 430), (69, 430), (66, 438), (46, 438)], R, K, 0.6); c.line([(34, 436), (78, 436)], K, 1.4)
c.poly([(332, 372)] + [(350 + 19 * math.cos(a), 374 + 20 * math.sin(a)) for a in [i * math.pi / 14 for i in range(15)]] + [(368, 372)], BRN, K, 0.7)
c.ell(350, 373, 18.5, 4.5, 0, WH, K, 0.6); c.ell(350, 373.5, 13, 2.6, 0, BUFF)
for i in range(12): c.line([(336 + i * 2.6, 380 + (i % 3) * 2), (335 + i * 2.6, 388 + (i % 4) * 2)], K, 0.4)
# ---- the visitors
def great_tit(px, py, sc, flip=1):
    def ex(P, Pb, E): c.poly([P(9.5, -2.5), P(12, -2.5), P(4, 7.4), P(0, 8)], K)       # the black tie
    perch(c, px, py, sc, flip=flip, back=OLV, belly=Y, head=K, cheek=None, wing=SLATE, bar=WH, tail=mix(SLATE, K, 0.4), tl=10, bk=3, bkw=2.2,
          legl=5, legs=DKB, extras=lambda P, Pb, E: (ex(P, Pb, E), E(P, 9.2, -5.2, 3.3, 2.5, WH)), eye=None)
def blue_tit(x, y, sc, ang, flip):
    def ex(P, Pb, E): c.line([P(13, -7.4), P(4, -7.6)], K, 1.5); c.line([P(4.5, -3.2), P(10, -2.6)], K, 2.0)
    bird(c, x, y, sc, ang=ang, flip=flip, back=OLV, belly=Y, cap=B, head=WH, wing=B, bar=WH, tail=B, tl=9, bk=2.6, bkw=2.2, bib=K, legs=None, extras=ex)
def chaffinch(px, py, sc, flip=1):
    perch(c, px, py, sc, flip=flip, back=mix(BRN, R, 0.25), belly=mix(ORG, WH, 0.45), breast=mix(mix(R, Y, 0.3), WH, 0.3), cap=SLATE, wing=K, bar=WH,
          tail=K, tl=11, bk=3.2, bkw=2.8, beak=SLATE, legl=5.5, legs=K,
          extras=lambda P, Pb, E: (c.line([Pb(-4.5, -3.6), Pb(-6.5, 1.5)], Y, 1.6), c.line([Pb(3, -4.6), Pb(0.5, -3.2)], WH, 2.2)))
def goldfinch(px, py, sc, flip=1):
    def ex(P, Pb, E):
        E(P, 11.2, -6.2, 2.7, 3.4, R); c.line([P(8.2, -11), P(7.6, -2.2)], WH, 2.4); c.line([Pb(1, -1.2), Pb(-11, 1.2)], Y, 2.6)
        for u in (-9, -11, -12.6): c.circ(*Pb(u, 0.2 + (u + 9) * -0.35), 0.8, WH)
        c.circ(*P(10.4, -7.4), 1.05 * sc * 0.42, K)
    perch(c, px, py, sc, flip=flip, back=mix(BRN, ORG, 0.35), belly=WH, head=K, wing=K, tail=K, tailtip=WH, tl=10, bk=4.2, bkw=2.6, beak=mix(R, WH, 0.6),
          legl=5, legs=K, extras=ex, eye=None)
def sparrow(px, py, sc, flip=1):
    def ex(P, Pb, E):
        for u in (2, -1, -4, -7): c.line([Pb(u, -4.4), Pb(u - 2.5, 0.5)], K, 1.0)
    perch(c, px, py, sc, flip=flip, back=mix(BRN, ORG, 0.3), belly=mix(GREY, WH, 0.6), cap=GREY, cheek=WH, bib=K, mask=mix(BRN, R, 0.3), wing=mix(BRN, ORG, 0.3),
          bar=WH, tl=9, bk=3.2, bkw=3, legl=4.5, legs=BRN, plump=1.1, extras=ex)
great_tit(196, 150, 2.5, -1)
perch(c, 146, 304, 2.6, back=mix(BRN, OLV, 0.35), belly=WH, breast=mix(ORG, R, 0.35), wing=BRN, tl=10, tup=0.15, bk=4, bkw=2, legl=6.5, legs=K, plump=1.1)   # robin
chaffinch(252, 304, 2.5, -1)
blue_tit(88, 388, 2.4, -1.15, -1)
goldfinch(352, 370, 2.3, -1)
def nut_ex(P, Pb, E): c.line([P(13.5, -7.3), P(2, -8.2), P(-2, -6)], K, 1.6)
bird(c, 228, 452, 2.5, ang=1.85, flip=1, back=SLATE, belly=mix(ORG, WH, 0.5), vent=mix(R, K, 0.35), wing=mix(SLATE, K, 0.3), tl=6, bk=5.5, bkw=2, legs=None,
     hd=(10, -4.2), extras=nut_ex)                                                        # nuthatch, head down
# blackbird and his apple
c.ell(86, 566, 15, 11, 0, mix(G, Y, 0.6), K, 0.6); c.ell(86, 562, 13, 7, 0, WH, K, 0.5); c.circ(84, 562, 1, BRN); c.circ(89, 563, 1, BRN)
perch(c, 138, 572, 3.3, flip=-1, back=K, belly=mix(K, WH, 0.12), wing=mix(K, B, 0.25), tail=K, tl=13, tup=0.2, beak=ORG, bk=5, bkw=2.4, legl=6, legs=BRN,
      ol=K, eye=None, extras=lambda P, Pb, E: (c.circ(*P(10.4, -7.4), 1.9 * 1.3, Y), c.circ(*P(10.4, -7.4), 1.15 * 1.3, K), c.line([Pb(4, -4.2), Pb(-4, -4.9), Pb(-10, -1)], SLATE, 0.5)))
sparrow(298, 560, 2.3, 1); sparrow(352, 548, 2.1, -1)
wren(c, 30, 508, 1.5, 1)
for _ in range(45): c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([1.0, 1.3, 1.8]), WH)
c.save()

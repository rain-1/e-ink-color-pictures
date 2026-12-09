"""Midday: a naturalist's plate — five small birds of the winter garden, each on its own sprig."""
import math, random
from common import *
random.seed(1226)
c = C(WH)
INK = mix(K, B, 0.25); PINK = mix(R, WH, 0.25); SEP = mix(BRN, WH, 0.35)
SER = "DejaVuSerif.ttf"; SERB = "DejaVuSerif-Bold.ttf"; SAN = "DejaVuSans.ttf"
# frame: double rule, corner feathers, tick scale
for m, w in ((7, 1.6), (11, 0.6)): c.line([(m, m), (400 - m, m), (400 - m, 600 - m), (m, 600 - m), (m, m)], INK, w)
for i in range(0, 37): c.line([(20 + i * 10, 11), (20 + i * 10, 14 if i % 5 else 17)], INK, 0.5)
for i in range(0, 57): c.line([(11, 20 + i * 10), (14 if i % 5 else 17, 20 + i * 10)], INK, 0.5)
c.text(200, 30, "WINTER BIRDS", 15, INK, SERB, spacing=3.2)
c.text(200, 47, "of the garden  ·  drawn on St Stephen's Day", 9.5, R, SER)
c.line([(60, 57), (340, 57)], INK, 0.6); c.circ(200, 57, 2.2, R, INK, 0.5)
# ---- sprigs
def stem(pts, w, col=BRN):
    c.taper(pts, w + 1, w * 0.5 + 0.9, K); c.taper(pts, w, w * 0.5, col)
def holly(x, y, a, L=26):
    ca, sa = math.cos(a), math.sin(a)
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    pts = []
    for s in (1, -1):
        seq = [i / 16 for i in range(17)]
        for t in (seq if s == 1 else seq[::-1]):
            wv = L * 0.3 * math.sin(math.pi * t) * (0.55 + 0.45 * abs(math.cos(t * math.pi * 4)))
            pts.append(P(L * t, s * wv))
    c.poly(pts, DKG, K, 0.5); c.line([P(0, 0), P(L, 0)], OLV, 0.7)
    for i in range(1, 5):
        for s in (-1, 1): c.line([P(L * i / 5 - 2, 0), P(L * i / 5 + 2, s * L * 0.2)], OLV, 0.4)
def berries(x, y, n=4, col=R):
    for i in range(n):
        bx, by = x + 3.6 * math.cos(i * 2.2), y + 3.6 * math.sin(i * 2.2)
        c.circ(bx, by, 2.9, col, K, 0.5); c.circ(bx - 0.8, by - 0.9, 0.7, WH)
def ivy(x, y, a, sz=11):
    ca, sa = math.cos(a), math.sin(a)
    P = lambda u, v: (x + (u * ca - v * sa) * sz, y + (u * sa + v * ca) * sz)
    sh = [(0, 0), (0.25, 0.75), (0.1, 0.5), (0.75, 0.75), (0.85, 0.35), (1.6, 0), (0.85, -0.35), (0.75, -0.75), (0.1, -0.5), (0.25, -0.75)]
    c.poly([P(*p) for p in sh], G, K, 0.5)
    for p in ((1.5, 0), (0.7, 0.65), (0.7, -0.65), (0.25, 0.65), (0.25, -0.65)): c.line([P(0.05, 0), P(*p)], Y, 0.45)
def needles(pts, L=9, col=DKG):
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]; a = math.atan2(y1 - y0, x1 - x0)
        for k in range(3):
            px, py = x0 + (x1 - x0) * k / 3, y0 + (y1 - y0) * k / 3
            for s in (-1, 1):
                aa = a + s * 1.05
                c.line([(px, py), (px + L * math.cos(aa), py + L * math.sin(aa))], col if (i + k) % 3 else G, 1.0)
def catkin(x, y, L):
    c.line([(x, y), (x, y + 4)], BRN, 0.6)
    for i in range(int(L / 2.6)):
        c.ell(x + 1.2 * math.sin(i * 0.5), y + 4 + i * 2.6, 2.6, 1.6, 0.3 if i % 2 else -0.3, Y if i % 2 else OLV, BRN, 0.35)
def label(x, y, n, name, latin, anchor="mm"):
    c.text(x, y, f"Fig. {n}.  " + name, 10.5, INK, SERB, anchor=anchor)
    c.text(x, y + 13, latin, 9.2, R, SER, anchor=anchor)
def note(x0, y0, x1, y1, t, anchor="lm"):
    c.line([(x0, y0), (x1, y1)], INK, 0.5); c.circ(x0, y0, 1.1, INK)
    c.text(x1 + (3 if anchor == "lm" else -3), y1, t, 9, INK, SER, anchor=anchor)
# ---- 1 robin, on holly
sp = [(18 + 140 * t, 180 - 16 * t + 6 * math.sin(t * 4)) for t in [i / 20 for i in range(21)]]
holly(48, 180, 2.5, 20); holly(70, 176, -2.2, 22); holly(124, 168, 0.9, 24); holly(146, 164, -0.5, 24); holly(30, 182, 0.8, 20)
stem(sp, 3.6); berries(120, 174, 4); berries(56, 184, 3)
def robin_ex(P, Pb, E):
    for i in range(4): c.line([Pb(-2 - i * 2.2, 3.6 - 0.2 * i), Pb(-3 - i * 2.2, 5.2 - 0.4 * i)], SEP, 0.4)
    c.line([P(5.5, -10.2), P(2.5, -6), P(1, -1), P(2.5, 3.5)], ICE, 2.0)                # grey border to the red
perch(c, 90, 172, 3.3, back=mix(BRN, OLV, 0.35), belly=WH, breast=mix(ORG, R, 0.35), head=mix(BRN, OLV, 0.35), wing=BRN,
      tl=10, tup=0.1, bk=4, bkw=2, legl=6.5, legs=BRN, plump=1.08, extras=robin_ex)
note(126, 104, 152, 88, "dark, full eye"); note(124, 132, 154, 150, "breast orange-red")
label(90, 197, 1, "ROBIN", "Erithacus rubecula")
# ---- 2 blue tit, on hazel catkins
hz = [(400 - 150 * t, 128 + 34 * t + 8 * math.sin(t * 5)) for t in [i / 20 for i in range(21)]]
stem(hz, 3, mix(BRN, R, 0.2))
for i in (2, 5, 15, 18, 20): catkin(hz[i][0], hz[i][1], 22 + (i % 3) * 6); catkin(hz[i][0] + 6, hz[i][1] + 1, 16 + (i % 2) * 8)
def bt_ex(P, Pb, E):
    c.line([P(13, -7.4), P(4, -7.6)], K, 1.6)                                           # eye stripe
    c.line([P(4.5, -3.2), P(10, -2.6)], K, 2.2); c.line([Pb(5, 1), Pb(1, 6)], DKB, 1.2)
perch(c, 322, 150, 3.0, flip=-1, back=OLV, belly=Y, cap=B, head=WH, wing=B, bar=WH, tail=B, tl=9, bk=2.6, bkw=2.2, bib=K,
      legl=5, legs=DKB, plump=1.05, extras=bt_ex)
note(296, 82, 262, 70, "cobalt cap", "rm"); note(304, 126, 262, 118, "sulphur belly", "rm")
label(318, 197, 2, "BLUE TIT", "Cyanistes caeruleus")
# ---- 3 bullfinch, on a budded cherry twig
ch = [(12 + 160 * t, 326 + 8 * t - 8 * math.sin(t * 3)) for t in [i / 20 for i in range(21)]]
stem(ch, 3.4, mix(R, K, 0.55))
for i in range(2, 21, 3):
    s = 1 if i % 2 else -1
    c.line([ch[i], (ch[i][0] + 5, ch[i][1] - s * 8)], mix(R, K, 0.55), 1.3)
    c.ell(ch[i][0] + 6, ch[i][1] - s * 10, 2.1, 3.4, 0.3 * s, mix(R, K, 0.3), K, 0.4)
def bf_ex(P, Pb, E):
    c.poly([P(13.2, -8), P(16.6, -5.6), P(13.2, -4.2)], K)                              # stubby bill
    E(Pb, -7.5, -3.6, 3, 2.2, WH, K)                                                    # white rump
perch(c, 88, 323, 3.3, back=mix(K, WH, 0.52), belly=PINK, breast=mix(R, WH, 0.12), head=mix(R, WH, 0.12), cap=K, wing=K, bar=WH, tail=K,
      tl=10, bk=0.5, bkw=3.4, legl=5.5, legs=mix(BRN, K, 0.5), plump=1.15, extras=bf_ex)
note(60, 268, 34, 240, "white rump"); note(140, 256, 160, 244, "bill for buds"); note(122, 290, 158, 300, "rose-red")
label(90, 346, 3, "BULLFINCH", "Pyrrhula pyrrhula")
# ---- 4 goldcrest, in spruce
spn = [(400 - 150 * t, 300 + 22 * t + 6 * math.sin(t * 4)) for t in [i / 16 for i in range(17)]]
needles(spn, 9); stem(spn, 2.4)
for i in (4, 9, 14):
    sub = [(spn[i][0] - 26 * t, spn[i][1] + (26 if i % 2 else -24) * t) for t in [k / 6 for k in range(7)]]
    needles(sub, 7); stem(sub, 1.5)
def gc_ex(P, Pb, E):
    c.poly([P(12, -10.8), P(8, -12.4), P(4.5, -11), P(5.5, -9.4), P(11, -9.1)], K)
    c.poly([P(11.2, -10.8), P(8, -11.8), P(5.4, -10.8), P(6, -9.9), P(10.6, -9.7)], Y)
    c.line([Pb(-3.5, -4), Pb(-4.5, 2.6)], K, 2.0)
perch(c, 326, 318, 2.9, flip=-1, back=OLV, belly=mix(BUFF, WH, 0.6), head=mix(OLV, WH, 0.25), wing=mix(DKG, K, 0.3), bar=WH, tl=7.5, bk=3.2, bkw=1.3,
      legl=4.5, legs=BRN, plump=1.15, hr=5.3, extras=gc_ex)
note(300, 254, 268, 268, "a gold flame", "rm")
label(318, 346, 4, "GOLDCREST", "Regulus regulus")
c.line([(30, 368), (370, 368)], INK, 0.5); c.circ(200, 368, 2, R, INK, 0.5)
# ---- 5 the wren, on an ivied stump — the bird of the day, drawn largest
c.poly([(136, 530), (142, 478), (160, 468), (236, 468), (254, 478), (262, 530)], BRN, K, 0.8)
for i in range(11):
    x = 146 + i * 10.5; c.line([(x, 478 + 3 * math.sin(i)), (x - 3 + 6 * math.sin(i * 2), 528)], K, 0.5)
c.ell(198, 472, 57, 8, 0, mix(BUFF, WH, 0.2), K, 0.7)
for r in (8, 18, 29, 42): c.ell(196, 472, r, r * 0.14, 0, mix(BUFF, WH, 0.2), BRN, 0.4)
vine = [(140 + 116 * t + 10 * math.sin(t * 9), 530 - 44 * t ** 0.7) for t in [i / 20 for i in range(21)]]
c.taper(vine, 1.6, 0.8, DKG)
for i in range(1, 21, 2): ivy(vine[i][0], vine[i][1], (i * 1.9) % 6.28, 8 + (i % 3) * 2)
for i in range(26): c.line([(118 + i * 6.4, 531), (118 + i * 6.4 + random.uniform(-4, 4), 531 - random.uniform(4, 11))], G if i % 2 else DKG, 0.9)
wren(c, 200, 471, 4.2, 1)
note(160, 392, 128, 384, "tail cocked", "rm"); note(232, 388, 286, 384, "pale brow"); note(176, 424, 128, 436, "barred wing", "rm")
note(262, 404, 288, 420, "a song too loud"); c.text(291, 431, "for its size", 9, INK, SER, anchor="lm")
label(200, 546, 5, "WREN", "Troglodytes troglodytes")
# ---- details along the foot: feathers, a track, an egg
def feather(x, y, L, a, col, tipc=None):
    ca, sa = math.cos(a), math.sin(a)
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    w = lambda t: L * 0.17 * math.sin(math.pi * min(1, t * 1.05) ** 0.6)
    ts = [0.18 + 0.82 * i / 20 for i in range(21)]
    c.poly([P(L * t, w(t)) for t in ts] + [P(L * t, -w(t) * 0.6) for t in ts[::-1]], col, K, 0.45)
    if tipc: c.poly([P(L * t, w(t)) for t in ts[15:]] + [P(L * t, -w(t) * 0.6) for t in ts[:14:-1]], tipc, K, 0.4)
    c.line([P(0, 0), P(L, 0)], K, 0.6)
    for t in ts[1:-1:2]: c.line([P(L * t, 0), P(L * t + 3, w(t) * 0.9)], K, 0.35)
feather(28, 528, 60, -1.15, B, WH); feather(56, 530, 50, -0.95, BRN); feather(84, 530, 38, -0.75, mix(ORG, R, 0.35))
c.text(26, 538, "a.", 9, INK, SER); c.text(56, 540, "b.", 9, INK, SER); c.text(84, 540, "c.", 9, INK, SER)
c.text(66, 553, "a. blue tit, wing", 9, INK, SER); c.text(66, 565, "b. wren   c. robin", 9, INK, SER)
for i in range(5):
    x, y = 296 + i * 19, 482 - (i % 2) * 12
    for a in (-0.5, 0, 0.5): c.line([(x, y), (x + 8 * math.sin(a + 0.4), y - 8 * math.cos(a + 0.4))], INK, 0.9)
    c.line([(x, y), (x - 2, y + 4.5)], INK, 0.9)
c.text(336, 497, "d. track in snow", 9, INK, SER)
c.ell(336, 530, 11, 8.2, 0.2, WH, INK, 0.7)
for i in range(30): c.circ(336 + random.gauss(4, 3), 530 + random.gauss(0, 3.5), 0.5, mix(R, K, 0.3))
c.text(336, 553, "e. wren's egg", 9, INK, SER)
c.text(200, 582, "TAB. XXVI  ·  life size is smaller than you think", 9, INK, SER)
c.save()

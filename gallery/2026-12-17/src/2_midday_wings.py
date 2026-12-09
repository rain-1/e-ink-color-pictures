"""Midday: a comparative plate — five wings, five different answers to the same air."""
import math, random
from common import *
random.seed(17)
ICE = mix(B, WH, 0.5); DKB = mix(B, K, 0.55); OR = mix(R, Y, 0.5); BR = mix(R, K, 0.6); GREY = mix(K, WH, 0.55)
PINK = mix(mix(R, Y, 0.35), WH, 0.5); MEM = mix(R, K, 0.3); CREAM = mix(WH, Y, 0.35); LG = mix(G, WH, 0.8)
BOLD = "DejaVuSerif-Bold.ttf"
c = C(WH)
c.rect(6, 6, 394, 594, None, K, 1.3); c.rect(10, 10, 390, 590, None, K, 0.5)
c.text(200, 26, "FIVE WINGS", 14, K, font=BOLD, spacing=6); c.text(366, 26, "XVII", 9.5, K, font=BOLD)
c.line([(60, 38), (340, 38)], K, 0.6)
def label(x, y, t, bar, unit):
    c.text(x, y, t, 9.5, K, font=BOLD, anchor="lm")
    w = c.d.textlength(t, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + BOLD, int(9.5 * S))) / S
    bx = x + w + 10
    c.line([(bx, y), (bx + bar, y)], K, 1.0)
    for e in (bx, bx + bar): c.line([(e, y - 2.5), (e, y + 2.5)], K, 0.8)
    c.text(bx + bar + 4, y, unit, 9, K, anchor="lm")

# ---- 1. bird: a jay's wing, feather by feather
def feather(x, y, L, ang, w, col, lead=None, bars=None, tip=None):
    P = rot(x, y, ang)
    f = lambda t: min(1, t * 7) * (1 - t ** 5) ** 0.5
    ts = [i / 24 for i in range(25)]
    c.poly([P(L * t, w * f(t)) for t in ts] + [P(L * t, -w * 0.42 * f(t)) for t in reversed(ts)], col, K, 0.45)
    if lead: c.poly([P(L * t, 0) for t in ts] + [P(L * t, -w * 0.42 * f(t)) for t in reversed(ts)], lead, K, 0.4)
    if tip: c.poly([P(L * t, w * f(t)) for t in ts[19:]] + [P(L * t, -w * 0.42 * f(t)) for t in reversed(ts[19:])], tip, K, 0.4)
    if bars:
        for i in range(2, int(L / 4.2)):
            t = i * 4.2 / L
            if t < 0.9: c.line([P(L * t, 0), P(L * t + 1, -w * 0.4 * f(t))], bars, 1.5)
    for i in range(1, int(L / 3)):
        t = i * 3 / L; c.line([P(L * t, 0), P(L * t + 3.5, w * 0.9 * f(min(1, t + 3.5 / L)))], K, 0.3)
    c.line([P(0, 0), P(L * 0.98, 0)], WH if col != WH else K, 0.6)
Sh, El, Wr, Hd = (36, 132), (96, 100), (164, 74), (222, 88)
lerp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
for i in range(10):                                                     # primaries
    t = i / 9; x, y = lerp(Hd, Wr, t)
    feather(x, y, 152 - 44 * t, 0.24 + 1.0 * t, 9.5, DKB, lead=ICE if i > 2 else None)
for i in range(11):                                                     # secondaries
    t = i / 10; x, y = lerp(Wr, El, t)
    feather(x, y, 104 - 16 * t, 1.3 + 0.42 * t, 10, mix(B, K, 0.35), lead=WH if i < 6 else ICE, tip=K)
for i in range(4):
    t = i / 3; x, y = lerp(El, Sh, 0.1 + 0.8 * t); feather(x, y, 80 - 14 * t, 1.78 + 0.35 * t, 10, BR if i else K)
for i in range(13):                                                     # greater coverts: the barred blue patch
    t = i / 12; x, y = lerp(Hd, Wr, t * 1.0) if i < 5 else lerp(Wr, El, (i - 5) / 8)
    feather(x - 1, y - 1, 46 - 8 * (i > 4), 0.3 + 0.1 * i if i < 5 else 1.22 + 0.06 * (i - 5), 6.5, B, lead=ICE, bars=K)
for row, (L, col) in enumerate(((30, PINK), (22, PINK), (15, mix(PINK, BR, 0.3)))):
    for i in range(16 - row * 2):
        t = i / (15 - row * 2); x, y = lerp(Wr, Sh, t)
        feather(x + 2, y - 2 - row * 2, L, 1.15 + 0.65 * t, 5.5, col)
for i in range(3): feather(Wr[0] + 2, Wr[1] - 2, 44 - i * 8, 0.3 + i * 0.12, 5, K, lead=GREY)       # alula
lead_edge = [Sh, (64, 108), El, (130, 80), Wr, (194, 76), Hd]
c.line(lead_edge, K, 5); c.line([(x, y - 1) for x, y in lead_edge], BR, 2)
label(232, 196, "1. Bird", 66, "5 cm")

# ---- 2. bat: skin stretched over a hand
S0, E0, W0 = (30, 268), (92, 240), (170, 224)
D2 = [W0, (264, 229)]; D3 = [W0, (252, 236), (322, 254), (372, 276)]; D4 = [W0, (238, 266), (286, 302), (304, 326)]
D5 = [W0, (198, 276), (210, 326)]; FOOT = (72, 328)
def scallop(a, b, pull, n=14):
    mx, my = (a[0] + b[0]) / 2 + (W0[0] - (a[0] + b[0]) / 2) * pull, (a[1] + b[1]) / 2 + (W0[1] - (a[1] + b[1]) / 2) * pull
    return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * mx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * my + t * t * b[1]) for t in [i / n for i in range(n + 1)]]
mem = [S0, (104, 224), W0, D2[-1]] + scallop(D2[-1], D3[-1], 0.1) + scallop(D3[-1], D4[-1], 0.3) + scallop(D4[-1], D5[-1], 0.32) + scallop(D5[-1], FOOT, 0.42) + [(30, 300)]
c.poly(mem, MEM, K, 0.8)
for a, bb in ((D3, D4), (D4, D5), (D5, [W0, E0, FOOT])):                # elastic fibres across each panel
    for i in range(1, 22):
        t = i / 22
        def along(d, t):
            n = len(d) - 1; k = min(n - 1, int(t * n)); return lerp(d[k], d[k + 1], t * n - k)
        p, q = along(a, t), along(bb, t); c.line([p, q], K if i % 3 else OR, 0.4)
for d in (D4, D5, D3):
    for i in range(1, 9): p = lerp(d[1], d[-1], i / 9); c.line([p, (p[0] - 8, p[1] + 9)], OR, 0.35)
def bone(pts, w):
    c.line(pts, K, w + 1.2); c.line(pts, WH, w * 0.45)
    for p in pts: c.circ(p[0], p[1], w * 0.8, WH, K, 0.5)
bone([S0, E0, W0], 3.2); bone(D2, 1.4); bone(D3, 1.7); bone(D4, 1.6); bone(D5, 1.6)
bone([W0, (178, 211)], 1.5); c.line([(178, 211), (183, 206), (186, 209)], K, 1.2)     # thumb and claw
c.line([FOOT, (66, 338)], K, 1.4)
for dx in (-3, 0, 3): c.line([(66, 338), (66 + dx, 343)], K, 0.7)
label(232, 340, "2. Bat", 66, "2 cm")

# ---- 3. dragonfly: a film held flat by a net of veins
def netwing(bx, by, L, up, dn, ang, bulge):
    P = rot(bx, by, ang)
    top = lambda t: -up * (min(1, t * 9) ** 0.5) * (1 - 0.25 * t) * (1 - max(0, (t - 0.9) / 0.1) ** 2) ** 0.5
    bot = lambda t: dn * math.sin(math.pi * min(1, t ** bulge)) ** 0.6 * (0.55 + 0.45 * math.sin(math.pi * t ** bulge)) + 1.5 * (1 - t)
    ts = [i / 60 for i in range(61)]
    c.poly([P(L * t, top(t)) for t in ts] + [P(L * t, bot(t)) for t in reversed(ts)], LG, K, 0.9)
    fr = [0, 0.16, 0.3, 0.46, 0.64, 0.82, 1]
    edge = lambda f, t: top(t) + (bot(t) - top(t)) * f
    for k in range(6):
        t = 0.02 + random.uniform(0, 0.01); step = (3.2 + k * 0.9) / L
        while t < 0.985:
            tt = min(0.995, t + random.uniform(-0.2, 0.2) * step)
            c.line([P(L * t, edge(fr[k], t)), P(L * tt, edge(fr[k + 1], tt))], K, 0.4); t += step * random.uniform(0.8, 1.2)
        if k: c.line([P(L * t, edge(fr[k], t)) for t in ts[1:]], K, 0.7)
    c.line([P(L * t, top(t)) for t in ts], K, 1.6)
    c.poly([P(L * 0.84, top(0.84)), P(L * 0.9, top(0.9)), P(L * 0.9, edge(0.16, 0.9)), P(L * 0.84, edge(0.16, 0.84))], R, K, 0.5)   # pterostigma
    c.line([P(L * 0.45, top(0.45)), P(L * 0.45, edge(0.3, 0.45))], K, 1.4)                                                     # nodus
netwing(60, 372, 306, 7, 13, -0.05, 1.0); netwing(60, 394, 296, 6, 26, 0.045, 0.62)
c.ell(46, 384, 15, 19, 0, G, K, 0.8); c.ell(46, 384, 6, 14, 0, mix(G, K, 0.5)); c.line([(40, 372), (52, 396)], Y, 1.2)
label(196, 440, "3. Dragonfly", 66, "1 cm")

# ---- 4. maple key: one blade, and how it falls
def key(x, y, L, ang, flip=1):
    P = lambda u, v: rot(x, y, ang)(u, v * flip)
    ts = [i / 20 for i in range(21)]
    w = lambda t: L * 0.3 * math.sin(math.pi * min(1, (t * 0.95 + 0.05)) ** 1.6) ** 0.7
    c.poly([P(L * 0.2 + L * 0.8 * t, 0) for t in ts] + [P(L * 0.2 + L * 0.8 * t, w(t)) for t in reversed(ts)], mix(OR, WH, 0.3), K, 0.5)
    for i in range(1, 15):
        t = i / 15
        c.line([P(L * 0.2 + L * 0.8 * t, 0), P(L * 0.2 + L * 0.8 * min(1, t + 0.1), w(min(1, t + 0.1)) * 0.6), P(L * 0.2 + L * 0.8 * min(1, t + 0.14), w(min(1, t + 0.14)))], BR, max(0.35, L * 0.007))
    c.line([P(0, 0), P(L, 0)], BR, max(1.0, L * 0.045))
    c.ell(*P(L * 0.12, L * 0.07), L * 0.16, L * 0.11, ang, mix(G, Y, 0.35), K, 0.5); c.arc(*P(L * 0.12, L * 0.07), L * 0.1, ang + 3.5, ang + 5.2, K, 0.5, n=6)
key(96, 462, 78, 0.42); key(96, 462, 78, math.pi - 0.42, -1); c.line([(96, 462), (96, 446)], BR, 1.6)
c.line([(250, 456), (250, 512)], K, 0.5)
for i in range(90):
    t = i / 89; x = 250 + 52 * math.sin(t * 9.4) * (0.5 + 0.5 * t); y = 458 + 50 * t
    if i % 2: c.circ(x, y, 0.7, K)
for t, a in ((0.08, 0.5), (0.42, 2.6), (0.75, -0.3), (0.98, 3.3)):
    x = 250 + 52 * math.sin(t * 9.4) * (0.5 + 0.5 * t); y = 458 + 50 * t; key(x, y, 24, a)
c.poly([(250, 518), (246, 510), (254, 510)], K)
label(24, 520, "4. Maple key", 18, "1 cm")

# ---- 5. glider: willow ribs and waxed cotton, seen from above
gx, gy = 200, 542
for sd in (-1, 1):
    ends = [(gx + sd * (12 + (150 - 12 * i) * math.cos(-0.12 + i * 0.185)), gy - 6 + (150 - 12 * i) * math.sin(-0.12 + i * 0.185) * 0.62) for i in range(8)]
    out = [(gx + sd * 10, gy - 12)] + [ends[0]]
    for a, b2 in zip(ends, ends[1:]):
        mx, my = (a[0] + b2[0]) / 2 + (gx - (a[0] + b2[0]) / 2) * 0.08, (a[1] + b2[1]) / 2 - 3.5
        out += [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * mx + t * t * b2[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * my + t * t * b2[1]) for t in (0.25, 0.5, 0.75, 1)]
    c.poly(out + [(gx + sd * 10, gy + 6)], CREAM, K, 0.8)
    for e in ends: c.line([(gx + sd * 10, gy - 4), e], R, 1.1)
    for q in (0.35, 0.68): c.line([lerp((gx + sd * 10, gy - 4), e, q) for e in ends], BR, 0.5)
c.poly([(gx - 3, gy + 6), (gx + 3, gy + 6), (gx + 16, gy + 30), (gx, gy + 26), (gx - 16, gy + 30)], CREAM, K, 0.7)
for dx in (-10, 0, 10): c.line([(gx, gy + 6), (gx + dx, gy + 28)], R, 0.9)
c.rect(gx - 10, gy - 12, gx + 10, gy + 6, WH, K, 0.7)
c.ell(gx, gy - 2, 8.5, 4, 0, K); c.circ(gx, gy - 4, 3.6, BR, K, 0.5); c.line([(gx - 8, gy - 2), (gx - 10, gy - 9)], K, 1.8); c.line([(gx + 8, gy - 2), (gx + 10, gy - 9)], K, 1.8)
label(24, 582, "5. Glider", 43, "1 m")
dart(c, 356, 576, 22, -0.3, WH, GREY, K); c.text(318, 582, "6.", 9.5, K, font=BOLD)
c.save()

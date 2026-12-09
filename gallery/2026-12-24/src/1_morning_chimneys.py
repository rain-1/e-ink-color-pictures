"""Morning: the village from above on the 24th — every stove lit, every chimney going."""
import math, random
from common import *
random.seed(24)
ICE = mix(B, WH, 0.8); SH = mix(B, WH, 0.5); BRK = mix(R, K, 0.3); BRN = mix(mix(R, Y, 0.4), K, 0.55)
BUF = mix(Y, WH, 0.45); DG = mix(G, K, 0.5); OR = mix(Y, R, 0.45); SLATE = mix(B, K, 0.45); PINK = mix(R, WH, 0.6)
c = C(WH)
# dawn sky, far hills, hedged fields
for i in range(70):
    c.line([(0, i), (400, i)], mix(mix(Y, WH, 0.35), PINK, min(1, i / 55)), 1.3)
c.circ(92, 50, 17, mix(Y, R, 0.25))
hill = lambda x, a, b, ph: a + b * math.sin(x * 0.013 + ph) + 4 * math.sin(x * 0.05 + ph * 3)
c.poly([(x, hill(x, 52, 10, 1)) for x in range(0, 401, 4)] + [(400, 130), (0, 130)], SH)
for x in range(0, 400, 3):                                   # hanging woods on the far hill
    y0 = hill(x, 52, 10, 1)
    if math.sin(x * 0.045) > -0.2: c.line([(x, y0 + 1), (x + random.uniform(-1, 1), y0 - random.uniform(2, 6))], SLATE, 0.6)
c.poly([(x, hill(x, 78, 9, 3.5)) for x in range(0, 401, 4)] + [(400, 150), (0, 150)], ICE)
c.poly([(x, hill(x, 100, 7, 5.2)) for x in range(0, 401, 4)] + [(400, 160), (0, 160)], WH)
for k in range(9):                                           # hedges and plough lines
    x0 = -30 + k * 55; pts = [(x0 + 60 * t + 12 * math.sin(k + t * 3), hill(x0, 78, 9, 3.5) + 2 + 50 * t) for t in [i / 10 for i in range(11)]]
    c.line(pts, SLATE, 0.8)
    for p in pts[::2]: c.circ(p[0], p[1], 1.4, DG)
    for j in range(1, 5): c.line([(p[0] + j * 9, p[1] + 1) for p in pts[1:8]], SH, 0.35)

SQ = (208, 372, 62, 30); POND = (84, 492, 62, 24)
ins = lambda x, y, e, k=1.0: ((x - e[0]) / (e[2] * k)) ** 2 + ((y - e[1]) / (e[3] * k)) ** 2 < 1
items = []                                                   # (sort y, fn) drawn far to near
def smoke(x, y, s):
    L = random.uniform(34, 52) * s; ph = random.uniform(0, 6)
    if ins(x + 8, y - 30 * s, SQ, 1.25) or ins(x + 8, y - 26 * s, POND, 1.2): L *= 0.4
    n = int(L / (1.6 * s))
    P = [(x + 0.42 * L * (i / n) ** 1.4 + 2.2 * s * math.sin(i * 0.55 + ph), y - L * i / n, (0.8 + 2.9 * (i / n)) * s) for i in range(n + 1)]
    for px, py, r in P: c.circ(px, py, r + 0.5, SLATE)
    for px, py, r in P: c.circ(px, py, r, mix(B, WH, 0.68))
    for px, py, r in P[2::2]: c.circ(px - r * 0.3, py - r * 0.3, r * 0.5, WH)
def house(x, y, s, wall, lit):
    w, d, h = random.uniform(27, 42) * s, random.uniform(20, 28) * s, random.uniform(12, 17) * s
    ox, oy, rh = d * 0.5, -d * 0.38, d * 0.44
    c.poly([(x - 2, y), (x + w, y), (x + w + ox, y + oy), (x + w + ox + 9 * s, y + oy + 4 * s), (x + w + 6 * s, y + 4 * s), (x, y + 3 * s)], ICE)   # cast shadow
    rr = (x + w + ox / 2, y + oy / 2 - h - rh); rl = (x + ox / 2 - 1.5, y + oy / 2 - h - rh)
    c.poly([(x + w, y), (x + w + ox, y + oy), (x + w + ox, y + oy - h), rr, (x + w, y - h)], mix(wall, K, 0.35), K, 0.5)
    c.rect(x + w + ox * 0.36, y + oy * 0.5 - h * 0.85, x + w + ox * 0.64, y + oy * 0.5 - h * 0.4, Y if lit else SLATE, K, 0.35)
    c.circ(x + w + ox / 2, y + oy / 2 - h - rh * 0.45, 1.3 * s, K)
    c.poly([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], wall, K, 0.5)
    n = max(3, int(w / (8 * s))); dn = random.randrange(n)
    for i in range(n):
        wx = x + w * (i + 0.5) / n
        if i == dn:
            c.rect(wx - 1.9 * s, y - h * 0.62, wx + 1.9 * s, y, random.choice([G, R, B, BRN]), K, 0.35); c.circ(wx, y - h * 0.42, 1.1 * s, R if random.random() < .5 else DG)
            c.poly([(wx - 3 * s, y), (wx + 3 * s, y), (wx + 5 * s, y + 6 * s), (wx - 1 * s, y + 6 * s)], ICE)          # swept path
        else:
            c.rect(wx - 2 * s, y - h * 0.78, wx + 2 * s, y - h * 0.32, Y if (lit or random.random() < 0.5) else SLATE, K, 0.35)
            c.line([(wx, y - h * 0.78), (wx, y - h * 0.32)], K, 0.3); c.line([(wx - 2.6 * s, y - h * 0.3), (wx + 2.6 * s, y - h * 0.3)], WH, 0.7)
    roof = [(x - 1.5, y - h + 1.5), (x + w + 1, y - h + 1.5), rr, rl]
    c.poly(roof, WH, K, 0.55)
    for t in (0.22, 0.44, 0.7):                                # the snow's own contours
        c.line([lerp(lerp(roof[0], roof[3], t), lerp(roof[1], roof[2], t), u) for u in (0.04, 0.96)], ICE if t > .3 else SH, 0.5)
    for _ in range(3):                                         # tiles showing where it has slipped
        u, t = random.uniform(.1, .9), random.uniform(0, .12)
        p = lerp(lerp(roof[0], roof[3], t), lerp(roof[1], roof[2], t), u); c.rect(p[0] - 2 * s, p[1] - 1.2 * s, p[0] + 2 * s, p[1], BRK)
    for u in [i / 12 for i in range(13)]:                      # icicles
        p = lerp(roof[0], roof[1], u); c.line([p, (p[0], p[1] + random.uniform(1, 3.4) * s)], SH, 0.45)
    for u in ((random.uniform(.15, .4), random.uniform(.6, .85)) if w > 34 * s else (random.uniform(.25, .75),)):
        cx_, cy_ = lerp(rl, rr, u); cy_ += 1.2 * s
        c.rect(cx_ - 2 * s, cy_ - 6 * s, cx_ + 2 * s, cy_ + 1.5 * s, BRK, K, 0.4); c.rect(cx_ + 0.6 * s, cy_ - 6 * s, cx_ + 2 * s, cy_ + 1.5 * s, mix(BRK, K, 0.4))
        c.rect(cx_ - 2.6 * s, cy_ - 7.2 * s, cx_ + 2.6 * s, cy_ - 5.6 * s, WH, K, 0.35)
        smoke(cx_, cy_ - 8 * s, s)
def fir(x, y, s, star=False):
    c.ell(x + 5 * s, y + 1, 8 * s, 2.2 * s, 0, ICE)
    c.rect(x - 0.9 * s, y - 3 * s, x + 0.9 * s, y, BRN)
    for k in range(4):
        yy = y - 2.5 * s - k * 4.6 * s; ww = (7.5 - k * 1.6) * s
        c.poly([(x - ww, yy), (x + ww, yy), (x, yy - 8 * s)], DG if k % 2 else mix(G, K, 0.3), K, 0.35)
        c.poly([(x - ww, yy), (x - ww * 0.2, yy - 1.2 * s), (x, yy - 8 * s)], WH)
    if star: c.star(x, y - 26 * s, 5.5 * s, Y, K, 0.35, folds=OR)
def person(x, y, s, col, sledge=False):
    c.line([(x - 1 * s, y), (x, y - 3 * s), (x + 1 * s, y)], K, 0.6 * s)
    c.poly([(x - 1.7 * s, y - 2.5 * s), (x + 1.7 * s, y - 2.5 * s), (x + 1.1 * s, y - 7 * s), (x - 1.1 * s, y - 7 * s)], col, K, 0.3)
    c.circ(x, y - 8.3 * s, 1.5 * s, K); c.line([(x - 1.5 * s, y - 9.3 * s), (x + 1.5 * s, y - 9.3 * s)], random.choice([R, Y, B]), 0.9 * s)
    if sledge:
        c.line([(x + 2 * s, y - 5 * s), (x + 8 * s, y - 1 * s)], K, 0.35); c.rect(x + 8 * s, y - 2 * s, x + 15 * s, y - 0.6 * s, BRN, K, 0.3)
        c.poly([(x + 10 * s, y - 2 * s), (x + 12 * s, y - 9 * s), (x + 14 * s, y - 2 * s)], DG)
WALLS = [BUF, BUF, R, BRK, mix(Y, R, 0.2), ICE, mix(B, WH, 0.35), mix(G, WH, 0.4), PINK, Y, WH]
y = 166; row = 0; lanes = []
while y < 640:
    s = 0.62 + 0.68 * (y - 150) / 450; x = -30 - (row % 2) * 24 * s + random.uniform(-8, 8)
    lanes.append((y + 9 * s, s))
    while x < 410:
        gap = random.uniform(54, 66) * s
        if not ins(x + 20 * s, y - 6 * s, SQ, 1.25) and not ins(x + 20 * s, y - 4 * s, POND, 1.3):
            if random.random() < 0.9:
                items.append((y, lambda x=x, y=y, s=s: house(x, y, s, random.choice(WALLS), random.random() < 0.6)))
            else:
                for k in range(3): items.append((y - k, lambda x=x, y=y, s=s, k=k: fir(x + 8 * s + k * 11 * s, y - (k % 2) * 5 * s, s * 1.1)))
            if random.random() < 0.6: items.append((y + 1, lambda x=x, y=y, s=s: fir(x + 50 * s, y - 2 * s, s * random.uniform(.7, 1))))
        x += gap
    y += 47 * s; row += 1
for ly, s in lanes:                                           # trodden lanes with footprints and walkers
    pts = [(x, ly + 2.5 * s * math.sin(x * 0.03 + ly)) for x in range(-5, 410, 6)]
    c.line(pts, ICE, 6 * s)
    for i, p in enumerate(pts[::1]): c.circ(p[0], p[1] + (1.2 if i % 2 else -1.2) * s, 0.5 * s + 0.2, SH)
    for _ in range(int(3 + 2 * s)):
        px = random.uniform(5, 395)
        if not ins(px, ly, POND, 1.1): items.append((ly + 2, lambda px=px, ly=ly, s=s: person(px, ly + 2 * s, s, random.choice([R, B, G, BRN, Y, SLATE]), random.random() < 0.3)))
def square():
    x0, y0 = SQ[0], SQ[1]
    c.ell(x0, y0, SQ[2], SQ[3], 0, ICE)
    for k in range(1, 5): c.ell(x0, y0, SQ[2] * k / 4.6, SQ[3] * k / 4.6, 0, None, SH, 0.35)
    for a in range(12): c.line([(x0 + 14 * math.cos(a * .5236), y0 + 7 * math.sin(a * .5236)), (x0 + 60 * math.cos(a * .5236), y0 + 29 * math.sin(a * .5236))], SH, 0.35)
    # church at the back of the square
    cx_, cy_ = x0 - 44, y0 - 12
    c.poly([(cx_ + 16, cy_), (cx_ + 56, cy_), (cx_ + 66, cy_ - 8), (cx_ + 66, cy_ - 30), (cx_ + 56, cy_ - 22), (cx_ + 16, cy_ - 22)], BUF, K, 0.5)
    c.poly([(cx_ + 14, cy_ - 21), (cx_ + 57, cy_ - 21), (cx_ + 62, cy_ - 40), (cx_ + 22, cy_ - 40)], WH, K, 0.55)
    for i in range(4): c.poly([(cx_ + 21 + i * 9, cy_ - 4), (cx_ + 21 + i * 9, cy_ - 14), (cx_ + 23 + i * 9, cy_ - 17), (cx_ + 25 + i * 9, cy_ - 14), (cx_ + 25 + i * 9, cy_ - 4)], Y, K, 0.35)
    c.rect(cx_, cy_ - 46, cx_ + 16, cy_, BUF, K, 0.5); c.rect(cx_ + 11, cy_ - 46, cx_ + 16, cy_, mix(BUF, K, 0.3))
    c.poly([(cx_ - 2, cy_ - 45), (cx_ + 18, cy_ - 45), (cx_ + 8, cy_ - 84)], WH, K, 0.55); c.poly([(cx_ + 9, cy_ - 45), (cx_ + 18, cy_ - 45), (cx_ + 8, cy_ - 84)], SH)
    c.circ(cx_ + 6, cy_ - 34, 3.6, WH, K, 0.5); c.line([(cx_ + 6, cy_ - 34), (cx_ + 6, cy_ - 36.8)], K, 0.4); c.line([(cx_ + 6, cy_ - 34), (cx_ + 8, cy_ - 33)], K, 0.4)
    c.poly([(cx_ + 3, cy_), (cx_ + 3, cy_ - 9), (cx_ + 6, cy_ - 13), (cx_ + 9, cy_ - 9), (cx_ + 9, cy_)], BRN, K, 0.35)
    c.line([(cx_ + 8, cy_ - 84), (cx_ + 8, cy_ - 91)], K, 0.6); c.line([(cx_ + 5.5, cy_ - 88.5), (cx_ + 10.5, cy_ - 88.5)], K, 0.6)
    fir(x0 + 6, y0 + 10, 2.5, star=True)                       # the village tree and its star
    for k in range(9): c.circ(x0 + 6 + random.uniform(-12, 12), y0 - 2 - k * 4, 1.1, random.choice([R, Y, Y]))
    for a in range(10):
        aa = a * 0.63 + 0.3; person(x0 + 6 + 34 * math.cos(aa), y0 + 10 + 13 * math.sin(aa), 1.0, random.choice([R, B, G, BRN, SLATE]))
    for k in range(3):                                         # three stalls
        sx = x0 + 28 + k * 11; sy = y0 - 10 + k * 7
        c.rect(sx, sy - 7, sx + 12, sy, BRN, K, 0.3)
        for j in range(6): c.rect(sx - 1 + j * 2.4, sy - 11, sx + 1.4 + j * 2.4, sy - 6.5, R if j % 2 else WH)
        c.rect(sx - 1, sy - 11, sx + 13.4, sy - 6.5, None, K, 0.3)
items.append((SQ[1] + 12, square))
def pond():
    x0, y0 = POND[0], POND[1]
    c.ell(x0, y0 + 1.5, POND[2] + 2, POND[3] + 2, 0, WH, SLATE, 0.6); c.ell(x0, y0, POND[2], POND[3], 0, SH, K, 0.4)
    for _ in range(26):
        a = random.uniform(0, 6.28); r = random.uniform(0.1, 0.8); px, py = x0 + POND[2] * r * math.cos(a), y0 + POND[3] * r * math.sin(a)
        c.line([(px + 9 * math.cos(t) * 1.0, py + 3.5 * math.sin(t)) for t in [a + i * 0.25 for i in range(8)]], WH, 0.45)
    for k in range(7):
        a = k * 0.9 + 0.4; person(x0 + POND[2] * 0.6 * math.cos(a), y0 + POND[3] * 0.6 * math.sin(a) + 3, 1.15, [R, Y, G, BRN, R, B, K][k])
    for k in range(14):                                        # reeds, a bench, a snowman
        a = 2.6 + k * 0.09; px, py = x0 + (POND[2] + 3) * math.cos(a), y0 + (POND[3] + 2) * math.sin(a)
        c.line([(px, py), (px + random.uniform(-2, 2), py - random.uniform(5, 10))], BRN, 0.5)
    sx, sy = x0 + 52, y0 + 22
    c.ell(sx + 4, sy, 7, 2, 0, ICE); c.circ(sx, sy - 4, 4.6, WH, K, 0.5); c.circ(sx, sy - 10.5, 3.2, WH, K, 0.5); c.rect(sx - 2.2, sy - 16.5, sx + 2.2, sy - 13.2, K)
    c.line([(sx - 3.5, sy - 13.2), (sx + 3.5, sy - 13.2)], K, 0.8); c.poly([(sx, sy - 10.5), (sx + 4.5, sy - 9.8), (sx, sy - 9.4)], OR); c.line([(sx - 3, sy - 8), (sx + 3, sy - 7.6)], R, 1.1)
items.append((POND[1] + 26, pond))
for _, f in sorted(items, key=lambda t: t[0]): f()
for k in range(11):                                           # rooks going out to the fields
    x, y = 250 + k * 12 + random.uniform(-4, 4), 34 + 9 * math.sin(k * 0.8) + random.uniform(-3, 3)
    c.line([(x - 3.5, y - 1.6), (x, y), (x + 3.5, y - 2)], K, 0.8)
c.save()

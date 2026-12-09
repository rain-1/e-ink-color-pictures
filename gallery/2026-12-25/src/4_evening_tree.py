"""Evening: close up to the tree with the lamps off — every branch carrying something somebody kept."""
import math, random
from common import *
random.seed(125)
ICE = mix(B, WH, 0.8); DG = mix(G, K, 0.55); MG = mix(G, K, 0.3); LG = mix(G, Y, 0.45); DR = mix(R, K, 0.4); OR = mix(Y, R, 0.45); BUF = mix(Y, WH, 0.5)
BRN = mix(mix(R, Y, 0.45), K, 0.45); DBR = mix(R, K, 0.65); GOLD = mix(Y, R, 0.18); GING = mix(OR, K, 0.2); PINK = mix(R, WH, 0.5); STRAW = mix(Y, WH, 0.35)
c = C(G)
for _ in range(45):                                            # the dark between the boughs
    x, y = random.uniform(0, 400), random.uniform(0, 600); c.ell(x, y, random.uniform(20, 46), random.uniform(10, 22), random.uniform(-.4, .4), DG if random.random() < 0.6 else mix(G, K, 0.8))
def bough(x0, y0, x1, y1, w, far=False):
    ctrl = ((x0 + x1) / 2 + (x1 - x0) * 0.1, min(y0, y1) - 14)
    pts = bez((x0, y0), ctrl, (x1, y1), 22)
    for i in range(1, len(pts)):                               # needles, both sides, raked toward the tip
        (xa, ya), (xb, yb) = pts[i - 1], pts[i]; a = math.atan2(yb - ya, xb - xa); L = w * (0.55 + 0.6 * math.sin(math.pi * min(1, i / 20 + 0.12)))
        for rep in range(2):
            px, py = xa + (xb - xa) * rep / 2, ya + (yb - ya) * rep / 2
            for s_ in (-1, 1):
                col = [G, LG, MG, K, LG][(i + rep + (s_ > 0)) % 5] if s_ < 0 else [MG, K, DG, G][(i + rep) % 4]
                if far: col = [DG, K, MG, K][(i + rep + (s_ > 0)) % 4]
                c.line([(px, py), (px + L * math.cos(a + s_ * 0.75), py + L * math.sin(a + s_ * 0.75))], col, 0.9)
    c.taper(pts, 2.6, 0.8, K); c.taper(pts, 1.6, 0.5, DBR if far else BRN)
    if far: return pts[-1]
    for i in (8, 14):                                          # side shoots
        (xa, ya) = pts[i]; a = math.atan2(pts[i + 1][1] - ya, pts[i + 1][0] - xa)
        for s_ in (-1, 1):
            ex, ey = xa + w * 1.5 * math.cos(a + s_ * 0.6), ya + w * 1.5 * math.sin(a + s_ * 0.6)
            for k in range(7):
                px, py = lerp((xa, ya), (ex, ey), k / 7)
                for s2 in (-1, 1): c.line([(px, py), (px + w * 0.55 * math.cos(a + s_ * 0.6 + s2 * 0.8), py + w * 0.55 * math.sin(a + s_ * 0.6 + s2 * 0.8))], [LG, G, MG][k % 3] if s2 < 0 else [K, MG][k % 2], 0.8)
            c.line([(xa, ya), (ex, ey)], BRN, 0.9)
    return pts[-1]
tips = []
for _ in range(150):                                           # the inner boughs, in shadow
    x, y = random.uniform(-20, 420), random.uniform(-20, 620); s_ = random.choice([-1, 1])
    bough(x - s_ * random.uniform(40, 80), y - random.uniform(0, 20), x, y + 30, random.uniform(14, 20), far=True)
for row in range(11):
    y = -20 + row * 62
    for k in range(7):
        s_ = 1 if (k + row) % 2 else -1; xr = 26 + k * 58 + (row % 2) * 29 + random.uniform(-8, 8)
        tips.append(bough(xr - s_ * random.uniform(40, 70), y + random.uniform(-10, 4), xr, y + 34 + random.uniform(-6, 6), random.uniform(15, 20)))
# ---- garlands: beads in catenaries, a paper chain, tinsel
for g_ in range(5):
    y0 = 50 + g_ * 125
    pts = [(x, y0 + 26 * math.sin(x * 0.0314 + g_ * 1.3) + 14 * math.sin(x * 0.011 + g_)) for x in range(-6, 410, 5)]
    if g_ % 2 == 0:
        c.line(pts, K, 0.5)
        for i, p in enumerate(pts): c.circ(p[0], p[1], 2.5 if i % 4 else 3.6, [R, R, WH, R][i % 4] if g_ != 2 else [Y, WH, Y, GOLD][i % 4], K, 0.35); c.circ(p[0] - 0.8, p[1] - 0.8, 0.7, WH)
    else:
        for i in range(0, len(pts) - 2, 2):                    # paper chain: alternating flat and edge-on links
            (xa, ya), (xb, yb) = pts[i], pts[i + 2]; a = math.atan2(yb - ya, xb - xa); col = [R, Y, B, WH, PINK][(i // 2) % 5]
            if (i // 2) % 2: c.ell((xa + xb) / 2, (ya + yb) / 2, 7, 4.2, a, col, K, 0.5); c.ell((xa + xb) / 2, (ya + yb) / 2, 4, 1.8, a, DG, K, 0.35)
            else: c.ell((xa + xb) / 2, (ya + yb) / 2, 7, 1.8, a, col, K, 0.5)
# ---- ornaments
def hang(x, y, L=9): c.line([(x, y - L), (x, y)], Y, 0.6); c.rect(x - 2.2, y - 1, x + 2.2, y + 2.6, GOLD, K, 0.35)
def bauble(x, y, r, col, kind):
    hang(x, y - r); c.circ(x, y, r, col, K, 0.6)
    lite = WH if col != WH else R; alt = Y if col not in (Y, GOLD) else R
    if kind == 0:
        for v in (-0.45, 0, 0.45): hw = r * math.sqrt(1 - v * v) * 0.97; c.line(bez((x - hw, y + v * r), (x, y + v * r + r * 0.28), (x + hw, y + v * r), 8), lite if v else alt, 1.5 if v == 0 else 0.9)
    elif kind == 1:
        for k in range(9): a = k * 2.4; d = r * 0.72 * math.sqrt((k + .5) / 9); c.circ(x + d * math.cos(a), y + d * math.sin(a), r * 0.13, lite if k % 2 else alt)
    elif kind == 2: c.star(x, y, r * 0.62, alt, K, 0.3, n=6, inner=0.45); c.circ(x, y, r * 0.16, lite)
    elif kind == 3:
        c.line([(x - r * 0.95, y), (x - r * 0.5, y - r * 0.3), (x, y + r * 0.3), (x + r * 0.5, y - r * 0.3), (x + r * 0.95, y)], lite, 1.2); c.line([(x - r * 0.8, y + r * 0.45), (x + r * 0.8, y + r * 0.45)], alt, 0.8); c.line([(x - r * 0.8, y - r * 0.5), (x + r * 0.8, y - r * 0.5)], alt, 0.8)
    else:
        for a in range(6): c.line([(x - r * 0.6 * math.cos(a * .524), y - r * 0.6 * math.sin(a * .524)), (x + r * 0.6 * math.cos(a * .524), y + r * 0.6 * math.sin(a * .524))], lite, 0.7)
    c.ell(x - r * 0.42, y - r * 0.45, r * 0.2, r * 0.12, -0.7, WH)
def drop(x, y, r, col):
    hang(x, y - r); c.poly([(x + r * 0.62 * math.sin(t) * (1 if t < 3.14 else 1), y + r * 0.4 - r * 1.3 * math.cos(t) * (1.0 if abs(math.cos(t)) < 0 else 1) * (0.85 if math.cos(t) > 0 else 1.2)) for t in [i * 6.283 / 30 for i in range(30)]], col, K, 0.6)
    for v in (-0.3, 0.3, 0.8): c.line([(x - r * 0.5, y + v * r), (x + r * 0.5, y + v * r)], Y if col != Y else R, 0.9)
    c.poly([(x - 2, y + r * 1.9), (x + 2, y + r * 1.9), (x, y + r * 2.5)], Y, K, 0.3)
def bell(x, y, r):
    hang(x, y - r); c.poly([(x - r * 0.35, y - r)] + bez((x - r * 0.5, y), (x - r * 0.6, y + r * 0.5), (x - r, y + r * 0.8), 6) + [(x + r, y + r * 0.8)] + bez((x + r * 0.6, y + r * 0.5), (x + r * 0.5, y), (x + r * 0.35, y - r), 6), Y, K, 0.6)
    c.line([(x - r * 0.9, y + r * 0.6), (x + r * 0.9, y + r * 0.6)], OR, 1.1); c.circ(x, y + r * 1.0, r * 0.22, R, K, 0.4); c.line([(x - r * 0.25, y - r * 0.6), (x - r * 0.4, y + r * 0.3)], WH, 0.8)
    c.poly([(x, y - r), (x - r * 0.7, y - r * 1.4), (x - r * 0.5, y - r * 0.8)], R, K, 0.4); c.poly([(x, y - r), (x + r * 0.7, y - r * 1.4), (x + r * 0.5, y - r * 0.8)], R, K, 0.4)
def cane(x, y, r):
    pts = [(x - r * 0.1, y + r * 1.5), (x - r * 0.1, y - r * 0.4)] + [(x + r * 0.4 + r * 0.5 * math.cos(math.pi + t), y - r * 0.4 + r * 0.55 * math.sin(math.pi + t)) for t in [i * 3.14 / 8 for i in range(9)]] + [(x + r * 0.9, y)]
    c.line(pts, K, 4.6); c.line(pts, WH, 3.4)
    for i in range(0, 40):
        t = i / 40 * (len(pts) - 1); k = int(t); p = lerp(pts[k], pts[min(k + 1, len(pts) - 1)], t - k)
        if i % 3 == 0: c.circ(p[0], p[1], 1.7, R)
def man(x, y, r):
    hang(x, y - r * 1.1, 6)
    c.poly([(x + u * r, y + v * r) for u, v in ((-.25, -.5), (-.95, -.6), (-.95, -.2), (-.35, -.05), (-.35, .35), (-.65, 1.1), (-.2, 1.1), (0, .55), (.2, 1.1), (.65, 1.1), (.35, .35), (.35, -.05), (.95, -.2), (.95, -.6), (.25, -.5))], GING, K, 0.6)
    c.circ(x, y - r * 0.82, r * 0.4, GING, K, 0.6); c.circ(x - r * 0.14, y - r * 0.88, 0.8, K); c.circ(x + r * 0.14, y - r * 0.88, 0.8, K); c.line([(x - r * .15, y - r * .7), (x, y - r * .64), (x + r * .15, y - r * .7)], WH, 0.6)
    for v in (-.25, .1): c.circ(x, y + v * r, 1.2, WH)
    c.line([(x - r * .8, y - r * .38), (x - r * .55, y - r * .34)], WH, 0.8); c.line([(x + r * .8, y - r * .38), (x + r * .55, y - r * .34)], WH, 0.8)
def straw(x, y, r):
    for a in range(8): c.line([(x - r * math.cos(a * .3927), y - r * math.sin(a * .3927)), (x + r * math.cos(a * .3927), y + r * math.sin(a * .3927))], K, 1.7); 
    for a in range(8): c.line([(x - r * math.cos(a * .3927), y - r * math.sin(a * .3927)), (x + r * math.cos(a * .3927), y + r * math.sin(a * .3927))], STRAW, 1.0)
    c.circ(x, y, r * 0.45, None, R, 0.8); c.circ(x, y, 1.6, R)
def cone(x, y, r):
    hang(x, y - r * 1.1, 6)
    for j in range(6, -1, -1):
        w_ = r * (0.35 + 0.65 * math.sin(math.pi * (j + 1) / 8.5)); n = 2 + (j % 2) + (1 if 1 < j < 5 else 0)
        for i in range(n): c.ell(x + (i - (n - 1) / 2) * w_ * 1.5 / n, y - r + j * r * 0.34, w_ * 0.9 / n + 1.4, r * 0.26, 0, BRN if (i + j) % 2 else GING, K, 0.4); c.line([(x + (i - (n - 1) / 2) * w_ * 1.5 / n - 1.5, y - r + j * r * 0.34 + r * 0.16), (x + (i - (n - 1) / 2) * w_ * 1.5 / n + 1.5, y - r + j * r * 0.34 + r * 0.16)], WH, 0.6)
def candle(x, y, r):
    c.rect(x - r * 0.6, y + r * 0.9, x + r * 0.6, y + r * 1.15, GOLD, K, 0.4); c.poly([(x - r * 0.45, y + r * 1.15), (x + r * 0.45, y + r * 1.15), (x, y + r * 1.6)], GOLD, K, 0.4)
    c.rect(x - r * 0.24, y - r * 0.7, x + r * 0.24, y + r * 0.9, WH, K, 0.5); c.line([(x + r * 0.08, y - r * 0.6), (x + r * 0.08, y + r * 0.8)], ICE, 0.8)
    for k in range(10): c.line([(x + r * 0.5 * math.cos(k * .628), y - r * 1.2 + r * 0.6 * math.sin(k * .628)), (x + r * 1.0 * math.cos(k * .628), y - r * 1.2 + r * 1.05 * math.sin(k * .628))], Y, 0.6)
    c.ell(x, y - r * 1.2, r * 0.3, r * 0.56, 0, Y, OR, 0.6); c.ell(x, y - r * 1.08, r * 0.13, r * 0.28, 0, WH); c.line([(x, y - r * 0.7), (x, y - r * 0.82)], K, 0.5)
def heart(x, y, r):
    hang(x, y - r * 0.7, 7); pts = [(x + r * math.sin(t) ** 3, y - r * (0.8 * math.cos(t) - 0.32 * math.cos(2 * t) - 0.12 * math.cos(3 * t) - 0.06 * math.cos(4 * t))) for t in [i * 6.283 / 30 for i in range(30)]]
    c.poly(pts, R, K, 0.6)
    for k in range(-2, 3):
        c.line([(x + k * r * 0.3 - r * 0.2, y - r * 0.5), (x + k * r * 0.3 + r * 0.2, y + r * 0.5)], WH, 0.6) if abs(k) < 2 else None
    c.line([(x - r * 0.6, y - r * 0.15), (x + r * 0.6, y - r * 0.15)], WH, 0.6); c.line([(x - r * 0.4, y + r * 0.25), (x + r * 0.4, y + r * 0.25)], WH, 0.6)
def house(x, y, r):
    hang(x, y - r * 1.25, 6); c.rect(x - r * 0.7, y - r * 0.2, x + r * 0.7, y + r * 0.9, BUF, K, 0.5); c.poly([(x - r * 0.95, y - r * 0.2), (x, y - r * 1.2), (x + r * 0.95, y - r * 0.2)], R, K, 0.5)
    c.poly([(x - r * 0.95, y - r * 0.2), (x - r * 0.5, y - r * 0.68), (x, y - r * 0.9), (x + r * 0.5, y - r * 0.68), (x + r * 0.95, y - r * 0.2), (x + r * 0.6, y - r * 0.4), (x, y - r * 0.55), (x - r * 0.6, y - r * 0.4)], WH)
    c.rect(x - r * 0.15, y + r * 0.3, x + r * 0.15, y + r * 0.9, DBR); c.rect(x - r * 0.55, y + r * 0.1, x - r * 0.28, y + r * 0.45, Y, K, 0.3); c.rect(x + r * 0.28, y + r * 0.1, x + r * 0.55, y + r * 0.45, Y, K, 0.3)
def drum(x, y, r):
    hang(x, y - r * 0.9, 6); c.rect(x - r * 0.8, y - r * 0.6, x + r * 0.8, y + r * 0.6, B, K, 0.5)
    for k in range(5): c.line([(x - r * 0.8 + k * r * 0.4, y - r * 0.6 if k % 2 == 0 else y + r * 0.6), (x - r * 0.8 + (k + 1) * r * 0.4, y + r * 0.6 if k % 2 == 0 else y - r * 0.6)][:2] if k < 4 else [(x, y), (x, y)], WH, 0.7)
    c.ell(x, y - r * 0.6, r * 0.8, r * 0.24, 0, WH, K, 0.5); c.rect(x - r * 0.8, y + r * 0.45, x + r * 0.8, y + r * 0.68, Y, K, 0.4); c.rect(x - r * 0.8, y - r * 0.5, x + r * 0.8, y - r * 0.36, Y)
def moon(x, y, r):
    hang(x, y - r, 6)
    c.poly([(x + r * math.cos(t), y + r * math.sin(t)) for t in [0.9 + i * 4.5 / 20 for i in range(21)]] + [(x + r * 0.45 + r * 0.8 * math.cos(t), y + r * 0.8 * math.sin(t)) for t in [3.9 - i * 1.5 / 12 for i in range(13)]], Y, K, 0.6)
    c.circ(x - r * 0.45, y - r * 0.2, 0.9, K); c.line(bez((x - r * 0.5, y + r * 0.3), (x - r * 0.3, y + r * 0.5), (x - r * 0.05, y + r * 0.45), 5), K, 0.5); c.star(x + r * 0.5, y - r * 0.1, r * 0.3, WH, K, 0.3, n=5)
def icicle(x, y, r):
    for k in range(8): c.ell(x, y - r + k * r * 0.36, r * (0.3 - k * 0.03), r * 0.2, 0, WH if k % 2 else ICE, K, 0.35)
def robin_clip(x, y, r): c.robin(x, y, r * 2.3, flip=random.choice([-1, 1])); c.rect(x - r * 0.4, y - 1, x + r * 0.4, y + 2.4, GOLD, K, 0.35)
COLS = [R, Y, B, WH, GOLD, R, PINK, DR, R, B]
KINDS = [lambda x, y, r, k: bauble(x, y, r * 1.1, COLS[k % 10], k % 5)] * 5 + [lambda x, y, r, k: drop(x, y - 4, r * 0.8, COLS[(k * 3) % 10]), lambda x, y, r, k: bell(x, y, r * 0.9), lambda x, y, r, k: cane(x, y - 4, r * 0.9),
         lambda x, y, r, k: man(x, y, r), lambda x, y, r, k: straw(x, y, r * 1.2), lambda x, y, r, k: cone(x, y, r), lambda x, y, r, k: candle(x, y - 8, r), lambda x, y, r, k: heart(x, y, r),
         lambda x, y, r, k: house(x, y, r), lambda x, y, r, k: drum(x, y, r * 0.9), lambda x, y, r, k: moon(x, y, r), lambda x, y, r, k: icicle(x, y, r * 1.1), lambda x, y, r, k: candle(x, y - 8, r)]
seq = []
for k, (tx, ty) in enumerate(tips):
    if not seq: seq = list(range(len(KINDS))); random.shuffle(seq)
    r = random.uniform(11, 14.5)
    if k in (23, 52): robin_clip(tx, ty - 2, 11); continue
    KINDS[seq.pop()](tx, ty + r + 9 if True else ty, r, k)
for _ in range(110):                                           # tinsel glints and small lights
    x, y = random.uniform(0, 400), random.uniform(0, 600); c.star(x, y, random.uniform(1.6, 3.2), random.choice([Y, WH, Y]), None, n=4, inner=0.25)
c.save()

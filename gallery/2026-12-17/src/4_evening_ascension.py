"""Evening: everything lighter than air, and a few things on strings, going up over the town at sunset."""
import math, random
from common import *
random.seed(1783)
ICE = mix(B, WH, 0.5); DEEP = mix(B, K, 0.6); IND = mix(B, K, 0.3); OR = mix(R, Y, 0.5); BR = mix(R, K, 0.6)
DR = mix(R, K, 0.28); LIT = mix(Y, WH, 0.3); DG = mix(G, K, 0.4)
c = C(vgrad([(0, R), (0.5, R), (0.66, mix(R, Y, 0.45)), (0.76, Y), (0.82, LIT), (1, LIT)]))
for _ in range(150):                                                     # cloud streaks
    y = random.uniform(0, 470); x = random.uniform(-60, 400); L = random.uniform(30, 140)
    col = DR if y < 300 else random.choice([R, OR, Y] if y < 420 else [OR, WH, R])
    c.line([(x, y), (x + L * 0.5, y + random.uniform(-1.5, 1.5)), (x + L, y)], col, random.choice([0.8, 1.2, 2.0]))
c.glow(286, 468, 60, WH, 0.7, ry=30); c.circ(286, 468, 20, WH)

def balloon(x, y, r, pat, cols, n=10, people=2):
    """envelope centred (x, y), radius r; gores x bands painted cell by cell"""
    Ht = 2.25 * r; bands = 12
    def wd(t): return r * math.sqrt(max(0, 1 - ((0.44 - t) / 0.44) ** 2)) if t < 0.44 else r * (1 - 0.8 * ((t - 0.44) / 0.56) ** 1.7)
    def pt(i, t): return (x + wd(t) * math.sin(-math.pi / 2 + math.pi * i / n), y - r + Ht * t)
    for i in range(n):
        for j in range(bands):
            ts = [(j + q / 3) / bands for q in range(4)]
            col = cols[pat(i, j) % len(cols)]
            if i >= n * 0.7: col = mix(col, K, 0.3)
            if i == 2 and j < 6: col = mix(col, WH, 0.35)
            c.poly([pt(i, t) for t in ts] + [pt(i + 1, t) for t in reversed(ts)], col)
    lw = max(0.4, r * 0.018)
    for i in range(n + 1): c.line([pt(i, t / 24) for t in range(25)], K, lw if 0 < i < n else lw * 1.8)
    my = y - r + Ht; mw = wd(1.0)
    c.ell(x, my, mw, mw * 0.3, 0, K)
    by = my + r * 0.62; bw = r * 0.24
    for sd in (-1, -0.33, 0.33, 1): c.line([(x + sd * mw, my), (x + sd * bw, by)], K, max(0.4, lw * 0.8))
    if r > 16: c.poly([(x - 1.5, my + r * 0.2), (x, my - r * 0.08), (x + 1.5, my + r * 0.2)], Y); c.circ(x, my + r * 0.2, max(1, r * 0.045), WH)
    c.rect(x - bw, by, x + bw, by + r * 0.3, BR, K, lw)
    if r > 30:
        for k in range(1, 6): c.line([(x - bw + 2 * bw * k / 6, by), (x - bw + 2 * bw * k / 6, by + r * 0.3)], K, 0.4)
        c.line([(x - bw, by + r * 0.15), (x + bw, by + r * 0.15)], OR, 0.6)
        for sd in (-1, 1): c.ell(x + sd * bw * 1.15, by + r * 0.2, r * 0.05, r * 0.08, 0, WH, K, 0.4)      # sandbags
    for k in range(people):
        if r > 12: px = x - bw * 0.5 + k * bw; c.circ(px, by - r * 0.07, max(1.1, r * 0.055), K); c.line([(px, by - r * 0.03), (px, by + 1)], K, max(1.2, r * 0.07))
    if r > 30: c.line([(x + bw * 0.5, by - r * 0.04), (x + bw * 1.5, by - r * 0.2)], K, 1.4)            # somebody waves

gores = lambda i, j: i; hoops = lambda i, j: j // 2; check = lambda i, j: i + j // 2
zig = lambda i, j: (j + abs((i % 4) - 2)) // 2; swirl = lambda i, j: (i + j) // 2; crown = lambda i, j: 0 if j in (4, 5) else (1 if j < 4 else 2 + i % 2)
far = [(250, 60, 9, gores, (WH, B)), (322, 40, 7, hoops, (Y, K)), (150, 250, 10, check, (WH, K)), (368, 200, 8, gores, (Y, G)), (196, 150, 12, hoops, (B, WH, Y)),
       (118, 330, 9, gores, (K, Y)), (300, 330, 11, swirl, (WH, B)), (30, 300, 8, hoops, (Y, B)), (230, 392, 7, gores, (WH, K)), (378, 372, 9, check, (B, Y)),
       (176, 30, 6, gores, (WH, G)), (60, 396, 6, hoops, (K, WH)), (344, 108, 6, gores, (K, Y)), (140, 414, 5, gores, (B, WH))]
for b in far: balloon(*b, n=6, people=0)
balloon(252, 262, 27, zig, (Y, K, WH)); balloon(52, 300 - 62, 0.1, gores, (K,), n=2, people=0)
balloon(346, 262, 21, crown, (B, WH, Y, G)); balloon(184, 330, 19, swirl, (G, WH, K)); balloon(96, 372 - 30, 16, hoops, (WH, B, K))
balloon(296, 138, 40, check, (B, WH, Y), n=12); balloon(92, 108, 86, zig, (Y, B, WH, K), n=16)
# birds going to roost
for k in range(26):
    x, y = 150 + k * 9 + random.uniform(-6, 6), 420 + 14 * math.sin(k * 0.5) + random.uniform(-5, 5); s = random.uniform(2.2, 3.6)
    c.line([(x - s, y - s * 0.5), (x, y), (x + s, y - s * 0.6)], K, 0.8)

# ---- the town, far to near
def house(x, base, w, h, wall, roofc, gable, lit=0.5, snow=True, tiles=None):
    top = base - h; rh = w * (0.55 if gable else 0.42)
    c.rect(x, top, x + w, 600, wall)
    if gable: roof = [(x - 2, top), (x + w / 2, top - rh), (x + w + 2, top)]
    else: roof = [(x - 2, top), (x + w * 0.12, top - rh), (x + w * 0.88, top - rh), (x + w + 2, top)]
    c.poly(roof, roofc, K, 0.5)
    if tiles and not gable:
        for yy in range(int(top - rh) + 4, int(top), 4): c.line([(x + 3, yy), (x + w - 3, yy)], tiles, 0.5)
    if snow:
        c.line(roof[:2] if gable else roof[:3], WH, 1.6); c.line(roof[1:] if gable else roof[2:], mix(WH, R, 0.35), 1.2)
    if random.random() < 0.7:
        cx = x + w * random.uniform(0.2, 0.8); c.rect(cx, top - rh - 5, cx + w * 0.12 + 2, top - rh * 0.4, wall, K, 0.4); c.line([(cx - 1, top - rh - 5), (cx + w * 0.12 + 3, top - rh - 5)], WH, 1.2)
    ww = max(3.2, w * 0.13); nx = max(2, int(w / (ww * 2.2)))
    for r_ in range(int((600 - top) / (ww * 2.6)) + 1):
        for k in range(nx):
            wx = x + (k + 0.5) * w / nx - ww / 2; wy = top + 5 + r_ * ww * 2.6
            on = random.random() < lit
            c.rect(wx, wy, wx + ww, wy + ww * 1.5, Y if on else K, None)
            if ww > 5: c.line([(wx + ww / 2, wy), (wx + ww / 2, wy + ww * 1.5)], wall, 0.7); c.line([(wx, wy + ww * 0.6), (wx + ww, wy + ww * 0.6)], wall, 0.7)
    if gable: c.circ(x + w / 2, top - rh * 0.4, max(1.2, w * 0.06), Y if random.random() < 0.6 else K)
    return top, rh
x = -6
while x < 400:                                                           # skyline
    w = random.uniform(14, 26); house(x, 500, w, random.uniform(18, 44), K, K, random.random() < 0.6, lit=0.25, snow=False); x += w
c.rect(196, 404, 212, 500, K); c.poly([(194, 404), (204, 352), (214, 404)], K); c.line([(204, 352), (204, 342)], K, 0.9); c.line([(201, 346), (207, 346)], K, 0.9)
c.circ(204, 420, 4.4, LIT, None); c.line([(204, 420), (204, 417)], K, 0.7); c.line([(204, 420), (206.4, 421)], K, 0.7)
for cx, cy in ((48, 470), (332, 462), (126, 476)):                       # smoke, lit pink from below
    for i in range(20): t = i / 19; c.circ(cx + 26 * t + 5 * math.sin(t * 8), cy - 46 * t, 1.5 + 4.5 * t, mix(WH, R, 0.3) if i % 2 else OR)
x = -10
while x < 400:
    w = random.uniform(24, 40); house(x, 540, w, random.uniform(24, 52), DEEP, random.choice([K, IND, BR]), random.random() < 0.5, lit=0.4, tiles=DEEP); x += w - 1
x = -14; fronts = []
for w, h, wall, roofc, gb in ((78, 38, IND, BR, False), (64, 62, DEEP, K, True), (88, 30, BR, IND, False), (70, 56, IND, K, True), (96, 40, DEEP, BR, False), (60, 50, IND, K, True)):
    top, rh = house(x, 600, w, h, wall, roofc, gb, lit=0.55, tiles=K); fronts.append((x, top, rh, w, gb)); x += w - 2
# kites, flown from the roofs
def kite(x, y, s, ang, cols, anchor):
    P = rot(x, y, ang)
    c.line([P(0, s * 1.2), anchor], K, 0.5)
    tail = [P(0, s * 1.2)]
    for i in range(1, 9): tail.append((tail[-1][0] + 5 * math.sin(i * 1.3 + x), tail[-1][1] + s * 0.42))
    c.line(tail, K, 0.5)
    for i, p in enumerate(tail[1:]): c.poly([(p[0] - 3, p[1] - 1.6), (p[0] + 3, p[1] + 1.6), (p[0] + 3, p[1] - 1.6), (p[0] - 3, p[1] + 1.6)], cols[i % 2], K, 0.3)
    c.poly([P(0, -s), P(s * 0.7, -s * 0.2), P(0, 0)], cols[0], K, 0.6); c.poly([P(0, -s), P(-s * 0.7, -s * 0.2), P(0, 0)], cols[1], K, 0.6)
    c.poly([P(0, 0), P(s * 0.7, -s * 0.2), P(0, s * 1.2)], cols[1], K, 0.6); c.poly([P(0, 0), P(-s * 0.7, -s * 0.2), P(0, s * 1.2)], cols[0], K, 0.6)
def flyer_on_roof(x, y, h=15):
    c.line([(x - 2, y), (x, y - h * 0.5), (x + 2, y)], K, 2.2); c.line([(x, y - h * 0.5), (x, y - h * 0.85)], K, 3.2); c.circ(x, y - h, h * 0.14, K)
    c.line([(x, y - h * 0.8), (x + 5, y - h * 1.15)], K, 1.5); return (x + 5, y - h * 1.15)
spots = [(fronts[0][0] + 40, fronts[0][1] - fronts[0][2]), (fronts[2][0] + 46, fronts[2][1] - fronts[2][2]), (fronts[4][0] + 50, fronts[4][1] - fronts[4][2])]
for (sx, sy), (kx, ky, ks, ka, cols) in zip(spots, ((66, 446, 13, 0.35, (WH, B)), (150, 462, 11, -0.3, (Y, G)), (356, 430, 14, 0.4, (B, WH)))):
    hand = flyer_on_roof(sx, sy); kite(kx, ky, ks, ka, cols, hand)
flyer_on_roof(spots[2][0] + 12, spots[2][1], 10)
# a lit attic, a child, and the day's paper dart on its way
gx, gtop, grh, gw, _ = fronts[3]
ax, ay = gx + gw / 2, gtop - grh * 0.42
c.rect(ax - 8, ay - 9, ax + 8, ay + 9, Y, WH, 1.0); c.circ(ax - 1, ay + 1, 3.6, K); c.poly([(ax - 6, ay + 9), (ax - 4, ay + 4), (ax + 3, ay + 4), (ax + 5, ay + 9)], K)
c.line([(ax + 2, ay + 5), (ax + 11, ay - 2)], K, 1.6)
for i in range(9): c.circ(ax + 14 + i * 5, ay - 6 - 5.4 * i + 0.1 * i * i, 0.8, WH)
dart(c, ax + 70, ay - 52, 17, -0.6, WH, ICE)
c.save()

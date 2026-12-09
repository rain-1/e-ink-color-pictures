"""Midday: a patchwork of some 600 hand-wobbled cells, scored like music - warm chords, a few cold notes."""
import math, random
from common import *
random.seed(18)
DR = mix(R, K, 0.4); OR = mix(Y, R, 0.5); PINK = mix(R, WH, 0.5); BUFF = mix(Y, WH, 0.5); AMB = mix(Y, R, 0.25)
BR = mix(R, K, 0.65); ICE = mix(B, WH, 0.55); IND = mix(B, K, 0.45); OL = mix(G, Y, 0.5); PLUM = mix(R, B, 0.4)
WARM = [BR, DR, R, R, mix(R, OR, 0.5), OR, AMB, Y, BUFF]           # dark -> light scale
COLD = [B, G, ICE, IND, OL, PLUM, K, WH]
c = C(R)
# row boundaries: wobbly lines shared by neighbouring rows so the cloth has no holes
ys = [-4]
while ys[-1] < 604: ys.append(ys[-1] + random.choice([15, 18, 18, 22, 22, 26, 31]))
ph = [(random.uniform(0, 6), random.uniform(0.02, 0.05), random.uniform(1.0, 2.6)) for _ in ys]
def by(i, x): return ys[i] + ph[i][2] * math.sin(x * ph[i][1] + ph[i][0]) + 0.8 * math.sin(x * 0.21 + i)
FX, FY = 250, 215                                                  # the bright place the cloth is tuned around
def sign(kind, cx, cy, w, h, ink, pale):
    m = min(w, h) * 0.5 - 2.5
    if m < 3: return
    if kind == 0: c.wrect(cx - m * 0.6, cy - m * 0.6, cx + m * 0.6, cy + m * 0.6, pale, seed=3)
    elif kind == 1: c.circ(cx, cy, m * 0.7, pale); c.circ(cx, cy, m * 0.28, ink)
    elif kind == 2: c.poly([(cx - m, cy + m * 0.8), (cx, cy - m * 0.8), (cx + m, cy + m * 0.8)], pale)
    elif kind == 3:
        for k in range(-2, 3): c.line([(cx - w * 0.36, cy + k * h * 0.17), (cx + w * 0.36, cy + k * h * 0.17 + 1)], ink, 0.8)
    elif kind == 4:
        c.line([(cx - m, cy), (cx + m, cy)], ink, 1.1); c.line([(cx, cy - m), (cx, cy + m)], ink, 1.1)
    elif kind == 5:                                                 # half-moon
        c.poly([(cx + m * math.cos(a), cy + m * 0.5 - m * math.sin(a)) for a in [math.pi * i / 14 for i in range(15)]], pale)
    elif kind == 6:                                                 # steps
        for k in range(4): c.wrect(cx - m + k * m * 0.5, cy + m - (k + 1) * m * 0.5, cx - m + (k + 1) * m * 0.5, cy + m, pale, j=0.3)
    elif kind == 7:                                                 # eye
        c.ell(cx, cy, m, m * 0.5, 0, WH, ink, 0.6); c.circ(cx, cy, m * 0.36, ink)
    elif kind == 8:                                                 # chequer
        q = m * 0.5
        for a in range(-2, 2):
            for b in range(-2, 2):
                if (a + b) % 2 == 0: c.poly([(cx + a * q, cy + b * q), (cx + a * q + q, cy + b * q), (cx + a * q + q, cy + b * q + q), (cx + a * q, cy + b * q + q)], ink)
    elif kind == 9:                                                 # arrow
        c.line([(cx - m, cy), (cx + m, cy)], ink, 1.2); c.poly([(cx + m, cy), (cx + m * 0.3, cy - m * 0.55), (cx + m * 0.3, cy + m * 0.55)], ink)
    elif kind == 10:                                                # dots like stitched notes
        for k in range(-1, 2): c.circ(cx + k * w * 0.26, cy + (k % 2) * 2 - 1, 1.3, ink)
    else:                                                           # nested squares
        for k, col in enumerate((ink, pale, ink)): c.wrect(cx - m * (0.9 - k * 0.3), cy - m * (0.9 - k * 0.3), cx + m * (0.9 - k * 0.3), cy + m * (0.9 - k * 0.3), col, j=0.3)
ncell = 0; snail_at = None
for i in range(len(ys) - 1):
    h = ys[i + 1] - ys[i]
    beat = random.choice([[1, 1, 2], [2, 1, 1, 3], [1, 2], [3, 1, 2, 1], [1, 1, 1, 2, 2], [2, 3]])   # the row's rhythm
    unit = random.uniform(9, 13); x = -random.uniform(2, 10); k = 0; sl = random.uniform(-2.5, 2.5)
    while x < 402:
        w = unit * beat[k % len(beat)] + random.uniform(-1.5, 1.5); x1 = x + w
        xs = [x + (x1 - x) * q / 5 for q in range(6)]
        top = [(xx + sl * 0.5, by(i, xx)) for xx in xs]; bot = [(xx - sl * 0.5, by(i + 1, xx)) for xx in xs]
        cx, cy = (x + x1) / 2, (ys[i] + ys[i + 1]) / 2
        # tuning: light near the focus, dark at the edges, rippled by two slow waves
        d = math.hypot((cx - FX) / 330, (cy - FY) / 430)
        t = 1 - d + 0.2 * math.sin(cx * 0.031 + i * 0.9) + 0.14 * math.cos(cy * 0.045 - cx * 0.012) + random.uniform(-0.13, 0.13)
        idx = max(0, min(len(WARM) - 1, int(t * len(WARM) * 0.98)))
        col = WARM[idx]
        cold = (k + 2 * i) % 7 == 3 or random.random() < 0.05       # the counter-melody on a diagonal
        if cold: col = COLD[(i + k // 2) % len(COLD)] if random.random() < 0.8 else random.choice(COLD)
        c.poly(top + bot[::-1], col)
        c.line(top + bot[::-1] + [top[0]], BR if col != BR else K, 0.7)
        lum = sum(col) / 3
        ink = K if lum > 120 else random.choice([Y, WH, BUFF, OR])
        pale = random.choice([WH, BUFF, Y, ICE] if lum < 150 else [R, DR, B, G, K, PLUM])
        if w > 15 and h > 15 and random.random() < 0.62:
            sign(random.randrange(12), cx, cy, w, h, ink, pale)
        elif random.random() < 0.45:                                # weave: a few threads across the plain cells
            n = int(h / 3.5); tc = mix(col, K, 0.28) if lum > 60 else mix(col, WH, 0.3)
            for q in range(1, n): c.line([(x + 2, by(i, cx) + q * h / n), (x1 - 2, by(i, cx) + q * h / n + random.uniform(-.6, .6))], tc, 0.5)
        if snail_at is None and i > len(ys) * 0.72 and w > 30 and h > 24 and 90 < cx < 330 and col in (Y, BUFF, AMB): snail_at = (cx, cy, h)
        x = x1; k += 1; ncell += 1
if snail_at is None: snail_at = (200, 500, 26)
sx, sy, sh = snail_at
c.wrect(sx - 17, sy - sh / 2 + 2, sx + 17, sy + sh / 2 - 2, WH, K, 0.7)
c.snail(sx - 2, sy + 7, 7.5, R, BUFF, K)
c.save()

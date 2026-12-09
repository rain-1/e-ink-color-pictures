"""Morning: waxwings stripping a rowan of its last berries over a snowed-in village."""
import math, random
from common import *
random.seed(26)
WAX = mix(mix(Y, R, 0.42), WH, 0.38); WAXD = mix(WAX, K, 0.28); CHEST = mix(R, K, 0.35); BARK = mix(BRN, K, 0.35)
c = C(B)
# falling snow, far
for _ in range(420):
    c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([0.35, 0.45, 0.6, 0.9]), random.choice([WH, ICE, ICE, mix(B, WH, 0.3)]))
# the village under the tree: snow roofs, lit windows, smoke
c.poly([(0, 600), (0, 548)] + [(x, 545 + 6 * math.sin(x * 0.02) + 3 * math.sin(x * 0.07)) for x in range(0, 401, 8)] + [(400, 600)], WH)
random.seed(5)
x = -12
while x < 400:
    w = random.uniform(30, 52); h = random.uniform(20, 34); base = 566 + random.uniform(-6, 10); rh = random.uniform(16, 26)
    c.poly([(x, base), (x, base - h), (x + w, base - h), (x + w, base)], random.choice([DKB, mix(R, K, 0.45), mix(BRN, K, 0.2)]), K, 0.5)
    c.poly([(x - 3, base - h), (x + w / 2, base - h - rh), (x + w + 3, base - h)], WH, K, 0.6)
    c.line([(x + w * 0.25, base - h - rh * 0.5 + 3), (x + w * 0.4, base - h - rh * 0.8 + 3)], ICE, 0.6)
    cx = x + w * random.choice([0.25, 0.72])
    c.poly([(cx - 2.5, base - h - rh * 0.4), (cx - 2.5, base - h - rh - 3), (cx + 2.5, base - h - rh - 3), (cx + 2.5, base - h - rh * 0.4)], mix(R, K, 0.5), K, 0.5)
    c.line([(cx - 3.5, base - h - rh - 3.5), (cx + 3.5, base - h - rh - 3.5)], WH, 1.4)
    for i in range(14):
        c.circ(cx + 3 * math.sin(i * 0.7) + i * 0.8, base - h - rh - 7 - i * 3.2, 1.2 + i * 0.12, ICE if i % 2 else WH)
    for i in range(int(w // 13)):
        wx = x + 6 + i * 12
        c.poly([(wx, base - h + 6), (wx + 6, base - h + 6), (wx + 6, base - h + 14), (wx, base - h + 14)], Y if random.random() < 0.7 else K, K, 0.5)
        c.line([(wx + 3, base - h + 6), (wx + 3, base - h + 14)], K, 0.4)
    x += w + random.uniform(-4, 8)
c.poly([(0, 600), (0, 578)] + [(x, 580 + 5 * math.sin(x * 0.03 + 1)) for x in range(0, 401, 8)] + [(400, 600)], WH)
for i in range(60): c.line([(random.uniform(0, 400), 590 + random.uniform(-6, 8))] * 2, ICE, 1)
random.seed(26)
# ---- the rowan
tips = []
def twig(x, y, a, L, w, d):
    n = 8; pts = [(x, y)]; bend = random.uniform(-0.35, 0.35)
    for i in range(n):
        a2 = a + bend * (i / n); x += L / n * math.cos(a2); y += L / n * math.sin(a2); pts.append((x, y))
    c.taper(pts, w + 1.0, w * 0.62 + 0.9, K); c.taper(pts, w, w * 0.62, BARK)
    if w > 1.6: c.taper([(p[0], p[1] - w * 0.42) for p in pts], w * 0.42, w * 0.25, WH)       # snow on top
    if d == 0: tips.append((x, y, a2)); return
    for s in random.sample([-1, 1], 2)[: 2 if random.random() < 0.85 else 1]:
        twig(x, y, a2 + s * random.uniform(0.3, 0.6) + 0.1 * math.sin(a2), L * random.uniform(0.62, 0.8), w * 0.62, d - 1)
def limb(f, w0, w1, n=44):
    pts = [f(i / n) for i in range(n + 1)]
    for i in range(6, n - 2, 5):
        dx, dy = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]; a = math.atan2(dy, dx)
        s = -1 if (i // 5) % 2 else 1; w = (w0 + (w1 - w0) * i / n)
        twig(pts[i][0], pts[i][1], a + s * random.uniform(0.6, 1.0), random.uniform(34, 58), w * 0.42, 2)
    c.taper(pts, w0 + 1.6, w1 + 1.4, K); c.taper(pts, w0, w1, BARK)
    c.taper([(p[0] + 0.5, p[1] + w0 * 0.16) for p in pts], w0 * 0.35, w1 * 0.3, mix(R, Y, 0.4))
    for i in range(0, n, 3):                                                        # lenticels
        w = w0 + (w1 - w0) * i / n; c.line([(pts[i][0] - 1, pts[i][1] + w * 0.1), (pts[i][0] + 2.5, pts[i][1] + w * 0.12)], K, 0.5)
    c.taper([(p[0], p[1] - w0 * 0.36 + 0.02 * i) for i, p in enumerate(pts)], w0 * 0.5, w1 * 0.4, WH)
    return pts
LA = limb(lambda t: (-12 + 430 * t, 150 + 62 * t + 14 * math.sin(t * 5)), 12, 5)
LB = limb(lambda t: (415 - 440 * t, 318 + 46 * t - 16 * math.sin(t * 4.2)), 15, 6)
LC = limb(lambda t: (-12 + 300 * t, 505 - 62 * t + 10 * math.sin(t * 6)), 10, 3.5)
def leaf(x, y, a, L):
    c.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], BRN, 0.6)
    for i in range(1, 7):
        px, py = x + L * i / 6.3 * math.cos(a), y + L * i / 6.3 * math.sin(a)
        for s in (-1, 1) if i < 6 else (0,):
            aa = a + s * 1.0; col = random.choice([Y, ORG, mix(ORG, R, 0.5), OLV])
            c.ell(px + 4.2 * math.cos(aa), py + 4.2 * math.sin(aa), 4.6, 1.7, aa, col, BRN, 0.4)
def cluster(x, y, n):
    bs = []
    for i in range(n):
        r = 9.5 * math.sqrt(random.random()); t = random.uniform(0, 6.283)
        bs.append((y + 11 + r * math.sin(t) * 0.8, x + r * math.cos(t) * 1.15))
    for by, bx in sorted(bs):
        c.line([(x, y), ((x + bx) / 2 + 1, (y + by) / 2 - 2), (bx, by - 2)], mix(R, K, 0.55), 0.5)
    for by, bx in sorted(bs):
        col = random.choice([R, R, mix(R, Y, 0.22), mix(R, K, 0.18)])
        c.circ(bx, by, 3.1, col, K, 0.5); c.circ(bx + 0.9, by + 1.2, 0.65, K); c.circ(bx - 1.0, by - 1.1, 0.8, WH)
for x, y, a in tips:
    r = random.random()
    if r < 0.2: leaf(x, y, a + random.uniform(-0.4, 0.4), random.uniform(20, 28))
    if r > 0.12 and 20 < y < 520: cluster(x, y, random.randint(8, 16))
    else: c.circ(x, y, 1.4, mix(R, K, 0.5))                                           # winter bud
# ---- the birds
def waxwing(px, py, sc, flip=1, ang=0.0, berry=False, hd=(8.5, -6.5)):
    def ex(P, Pb, E):
        c.poly([Pb(-5, -1.0), Pb(-9.5, -1.4), Pb(-13.2, 1.7), Pb(-7, 2.5)], K)
        c.line([Pb(-3.2, -3.9), Pb(-4.6, -1.5)], WH, max(0.9, 0.9 * sc))             # white bar
        c.line([Pb(-6.5, 1.6), Pb(-12.6, 1.5)], Y, max(0.9, 0.75 * sc))               # yellow primary edges
        for u in (-5.2, -6.6, -8.0): c.line([Pb(u, -1.2), Pb(u - 1.6, -0.5)], R, max(0.9, 0.8 * sc))   # the wax
        for u in (-9, -10.5, -12): c.line([Pb(u, 0.3), Pb(u - 0.8, 0.9)], WH, 0.6)
        for i in range(5): c.line([Pb(6 - i * 2.2, 3.0 + 0.5 * i), Pb(5 - i * 2.2, 4.6 + 0.4 * i)], WAXD, 0.4)   # flank feathers
        hx, hy = hd
        c.line([P(hx + 1.5, hy + 1.2), P(hx + 4.2, hy + 1.0)], WH, 0.6)
        if berry:
            bx, by = P(hx + 9.6, hy + 0.6); c.circ(bx, by, 3.0, R, K, 0.5); c.circ(bx - 0.9, by - 1, 0.8, WH)
    perch(c, px, py, sc, flip=flip, ang=ang, back=WAX, belly=mix(WAX, WH, 0.45), head=mix(WAX, R, 0.12), crest=6.5, mask=K, bib=K,
          cheek=mix(ORG, WH, 0.2), tail=mix(K, WH, 0.3), tailtip=Y, vent=CHEST, wing=mix(K, WH, 0.42), tl=9, tup=-0.15,
          bk=3.6, bkw=2.6, legl=4.5, hd=hd, extras=ex)
def on(L, i): return L[i][0], L[i][1] - (12 if L is LA else 15 if L is LB else 10) * (1 - i / 60) * 0.5 + 2.5
waxwing(*on(LA, 9), 3.1, 1, berry=True)
waxwing(*on(LA, 20), 2.7, -1)
waxwing(*on(LA, 33), 2.9, 1, ang=0.25, hd=(9.5, -4.5))
waxwing(*on(LB, 8), 3.5, -1, berry=True)
waxwing(*on(LB, 21), 3.2, 1, ang=0.3, hd=(9.5, -4.0))
waxwing(*on(LB, 33), 2.8, -1)
waxwing(*on(LC, 12), 3.0, 1)
wren(c, *on(LC, 30), 1.5, -1)
# berries dropped, snow close to
for _ in range(7): 
    x, y = random.uniform(20, 380), random.uniform(60, 540); c.circ(x, y, 2.2, R, K, 0.4); c.line([(x, y - 9), (x, y - 4)], mix(R, WH, 0.4), 0.5)
for _ in range(110):
    c.circ(random.uniform(0, 400), random.uniform(0, 600), random.choice([1.1, 1.4, 1.8, 2.3]), WH)
c.save()

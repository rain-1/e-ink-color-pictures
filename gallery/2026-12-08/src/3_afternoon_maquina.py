"""Afternoon — Máquina. A wall of meshing gears, belts and pipes; three workers on the catwalk."""
import math, random
from lib import *
rnd = random.Random(1932)
im, d = canvas(Y)

# riveted plate ground
for gy in range(0, 600, 75):
    for gx in range(0, 400, 100):
        rect(d, gx, gy, gx + 100, gy + 75, outline=OCHRE, w=1)
        for px, py in [(6, 6), (94, 6), (6, 69), (94, 69), (50, 6), (50, 69)]:
            circ(d, gx + px, gy + py, 1.6, fill=OCHRE)

MOD = 5.2  # tooth pitch module: radius = MOD * teeth / (2*pi) ... keeps every pair meshing
def gear_pts(cx, cy, n, ph):
    r = MOD * n / (2 * math.pi); a = MOD * .42
    pts = []
    for i in range(n):
        t0 = ph + i * 2 * math.pi / n; st = 2 * math.pi / n
        for f, rr in [(0, r - a), (.14, r - a), (.3, r + a), (.52, r + a), (.68, r - a)]:
            pts.append((cx + rr * math.cos(t0 + f * st), cy + rr * math.sin(t0 + f * st)))
    return pts, r

gears = []  # (cx, cy, n, phase, colour)
def ok(cx, cy, r, parent):
    if not (10 < cx < 390 and 40 < cy < 470 and cy + r < 500): return False
    for g in gears:
        if g is parent: continue
        gr = MOD * g[2] / (2 * math.pi)
        if math.hypot(cx - g[0], cy - g[1]) < r + gr + MOD * 1.3: return False
    return True

GC = [R, B, Wh, G, K, DKR, ORANGE, SKY]
gears.append((140, 200, 84, 0.0, R))
gears.append((292, 372, 64, 0.3, B))
gears.append((300, 120, 44, 0.1, Wh))
gears.append((80, 410, 40, 0.2, G))
tries = 0
SIZES = [56, 44, 36, 30, 24, 24, 20, 20, 16, 16, 14, 12, 12, 10, 10, 9, 8]
while len(gears) < 90 and tries < 30000:
    tries += 1
    p = rnd.choice(gears)
    n = SIZES[min(len(SIZES) - 1, tries // 500 + rnd.randrange(3))]
    pr = MOD * p[2] / (2 * math.pi); r = MOD * n / (2 * math.pi)
    th = rnd.uniform(0, 2 * math.pi)
    cx, cy = p[0] + (pr + r) * math.cos(th), p[1] + (pr + r) * math.sin(th)
    if not ok(cx, cy, r, p): continue
    # phase so that a tooth of the child meets a gap of the parent along the contact line
    tp = (th - p[3]) * p[2] / (2 * math.pi)              # parent tooth index at contact (fractional)
    ph = th + math.pi - (0.5 - (tp % 1) + .41 - .41) * 2 * math.pi / n - (.41 * 2 * math.pi / n) * 0 
    ph = th + math.pi + ((tp % 1) - .5 - .41 * 2 + .41) * 2 * math.pi / n
    col = rnd.choice([c for c in GC if c != p[4]])
    gears.append((cx, cy, n, ph, col))

def draw_gear(g):
    cx, cy, n, ph, col = g
    pts, r = gear_pts(cx, cy, n, ph)
    ink = Wh if col == K else K
    poly(d, pts, fill=col, outline=K, w=1.1)
    hub = max(3.2, r * .22)
    if r > 22:
        rim = r - MOD * 1.5
        circ(d, cx, cy, rim, outline=ink, w=1)
        ns = 5 if r < 40 else 6
        inner = hub + 3
        # cut-out windows between spokes show the plate behind
        for i in range(ns):
            a0 = ph + i * 2 * math.pi / ns + .22; a1 = ph + (i + 1) * 2 * math.pi / ns - .22
            win = [(cx + (rim - 4) * math.cos(a0 + (a1 - a0) * t / 10), cy + (rim - 4) * math.sin(a0 + (a1 - a0) * t / 10)) for t in range(11)]
            win += [(cx + (inner + 3) * math.cos(a1 - (a1 - a0) * t / 6), cy + (inner + 3) * math.sin(a1 - (a1 - a0) * t / 6)) for t in range(7)]
            poly(d, win, fill=OCHRE, outline=K, w=1)
        if r > 44:
            for i in range(ns * 2):
                a = ph + i * math.pi / ns
                circ(d, cx + (rim - 2) * math.cos(a), cy + (rim - 2) * math.sin(a), 1.3, fill=ink)
    elif r > 11:
        for i in range(4):
            a = ph + i * math.pi / 2 + .4
            circ(d, cx + r * .52 * math.cos(a), cy + r * .52 * math.sin(a), r * .17, fill=OCHRE, outline=K, w=.8)
    circ(d, cx, cy, hub, fill=Wh if col != Wh else Y, outline=K, w=1.1)
    circ(d, cx, cy, hub * .42, fill=K)
    if hub > 6:
        for i in range(6):
            a = ph + i * math.pi / 3
            circ(d, cx + hub * .72 * math.cos(a), cy + hub * .72 * math.sin(a), .9, fill=K)

# belts between a few far-apart small gears (drawn under the gears)
small = [g for g in gears if g[2] <= 20]
done = 0
for i, a in enumerate(small):
    for b in small[i + 1:]:
        dist = math.hypot(a[0] - b[0], a[1] - b[1])
        if 90 < dist < 190 and done < 3:
            ra = MOD * a[2] / (2 * math.pi) * .6; rb = MOD * b[2] / (2 * math.pi) * .6
            ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang)
            belt = [(a[0] + nx * ra, a[1] + ny * ra), (b[0] + nx * rb, b[1] + ny * rb), (b[0] - nx * rb, b[1] - ny * rb), (a[0] - nx * ra, a[1] - ny * ra)]
            poly(d, belt, fill=None, outline=K, w=3.2); poly(d, belt, fill=None, outline=GREY, w=1.4)
            done += 1
for g in sorted(gears, key=lambda g: -g[2]):
    draw_gear(g)

# pipes: a manifold down the right edge and across the top
def pipe(pts, col, wd):
    line(d, pts, K, wd + 2.4); line(d, pts, col, wd)
    line(d, [(x - wd * .22, y - wd * .22) for x, y in pts], Wh, 1)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); k = int(L // 46)
        for j in range(1, k + 1):
            t = j / (k + 1); x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            if abs(x1 - x0) > abs(y1 - y0): rect(d, x - 2.5, y - wd * .5 - 3, x + 2.5, y + wd * .5 + 3, fill=col, outline=K, w=1)
            else: rect(d, x - wd * .5 - 3, y - 2.5, x + wd * .5 + 3, y + 2.5, fill=col, outline=K, w=1)
pipe([(-5, 14), (372, 14), (372, 505)], G, 9)
pipe([(-5, 32), (30, 32), (30, 505)], B, 7)
pipe([(120, -5), (120, 44), (388, 44), (388, 505)], R, 6)
# gauges
for gx, gy, val in [(372, 120, .3), (30, 300, .7), (388, 330, .55)]:
    circ(d, gx, gy, 13, fill=Wh, outline=K, w=1.6)
    for i in range(11):
        a = math.pi * .8 + i * math.pi * 1.4 / 10
        line(d, [(gx + 9 * math.cos(a), gy + 9 * math.sin(a)), (gx + 11.5 * math.cos(a), gy + 11.5 * math.sin(a))], R if i > 7 else K, .9)
    a = math.pi * .8 + val * math.pi * 1.4
    line(d, [(gx, gy), (gx + 9 * math.cos(a), gy + 9 * math.sin(a))], R, 1.4); circ(d, gx, gy, 1.8, fill=K)

# --- catwalk and floor ---------------------------------------------------------------
rect(d, 0, 505, 400, 600, fill=K)
rect(d, 0, 505, 400, 513, fill=GREY, outline=K, w=1)
for x in range(0, 400, 10):
    line(d, [(x, 513), (x + 10, 526)], GREY, 1); line(d, [(x + 10, 513), (x, 526)], GREY, 1)
rect(d, 0, 526, 400, 529, fill=GREY)
for x in range(-20, 400, 28):  # hazard stripe along the bottom
    poly(d, [(x, 600), (x + 14, 584), (x + 28, 584), (x + 14, 600)], fill=Y)
line(d, [(0, 584), (400, 584)], Y, 1.2)
# conveyor of hot ingots under the walkway
line(d, [(0, 566), (400, 566)], GREY, 2)
for x in range(6, 400, 16):
    circ(d, x, 574, 5.5, fill=GREY, outline=K, w=1); circ(d, x, 574, 1.6, fill=K)
for i, x in enumerate(range(-10, 400, 58)):
    poly(d, [(x + 4, 565), (x + 40, 565), (x + 35, 540), (x + 9, 540)], fill=R if i % 2 else ORANGE, outline=K, w=1)
    poly(d, [(x + 11, 543), (x + 33, 543), (x + 34, 548), (x + 10, 548)], fill=Y)
    for k in range(3):
        line(d, [(x + 14 + k * 8, 536), (x + 12 + k * 8, 530)], ORANGE, 1)
# handrail
for x in range(14, 400, 62):
    line(d, [(x, 505), (x, 462)], K, 2.4)
line(d, [(0, 462), (400, 462)], K, 2.6); line(d, [(0, 484), (400, 484)], K, 1.6)

def worker(x, shirt, pose):
    y = 505
    line(d, [(x - 5, y), (x - 4, y - 26)], K, 7.5); line(d, [(x + 6, y), (x + 4, y - 26)], K, 7.5)       # legs outline
    line(d, [(x - 5, y - 1), (x - 4, y - 26)], B, 5.5); line(d, [(x + 6, y - 1), (x + 4, y - 26)], B, 5.5)
    rect(d, x - 9, y - 4, x - 1, y, fill=K); rect(d, x + 2, y - 4, x + 10, y, fill=K)
    poly(d, [(x - 9, y - 26), (x + 9, y - 26), (x + 10, y - 52), (x - 10, y - 52)], fill=shirt, outline=K, w=1.2)
    poly(d, [(x - 6, y - 26), (x + 6, y - 26), (x + 5, y - 44), (x - 5, y - 44)], fill=B, outline=K, w=.8)  # bib
    line(d, [(x - 5, y - 44), (x - 7, y - 52)], B, 1.6); line(d, [(x + 5, y - 44), (x + 7, y - 52)], B, 1.6)
    hx, hy = pose
    for sx, (ex, ey) in ((-1, (x - 15, y - 36)), (1, (x + hx, y - 52 - hy))):
        arm = [(x + sx * 9, y - 49), ((x + sx * 9 + ex) / 2 + sx * 3, (y - 49 + ey) / 2 + 4), (ex, ey)]
        line(d, arm, K, 6.4); line(d, arm, shirt, 4.4); circ(d, ex, ey, 3.2, fill=ORANGE, outline=K, w=.9)
    circ(d, x, y - 60, 7.5, fill=ORANGE, outline=K, w=1.2)
    poly(d, [(x - 9, y - 61), (x - 7, y - 70), (x + 7, y - 70), (x + 9, y - 61), (x + 13, y - 60), (x - 9, y - 60)], fill=Y if shirt != Y else R, outline=K, w=1)
    return x + hx, y - 52 - hy

hx, hy = worker(92, R, (16, 24))
line(d, [(hx - 2, hy + 3), (hx + 12, hy - 20)], K, 3.4); circ(d, hx + 13, hy - 22, 4.5, outline=K, w=2.4)   # spanner
hx, hy = worker(214, Wh, (15, 2))
rect(d, hx - 2, hy - 12, hx + 12, hy + 6, fill=Wh, outline=K, w=1.1)                                         # clipboard
for j in range(4): line(d, [(hx + 1, hy - 8 + j * 4), (hx + 9, hy - 8 + j * 4)], K, .7)
hx, hy = worker(316, G, (15, 12))
# oil can
poly(d, [(hx - 3, hy - 2), (hx + 7, hy - 2), (hx + 5, hy - 12), (hx - 1, hy - 12)], fill=R, outline=K, w=1); line(d, [(hx + 4, hy - 11), (hx + 16, hy - 20)], K, 1.4)
# lunch pail and a bottle with one calla lily, left on the walkway
rect(d, 150, 491, 168, 505, fill=GREY, outline=K, w=1.1); d.arc([152 * S, 483 * S, 166 * S, 497 * S], 180, 360, fill=K, width=S)
rect(d, 262, 489, 269, 505, fill=SKY, outline=K, w=1); rect(d, 264, 484, 267, 489, fill=SKY, outline=K, w=.8)
line(d, [(265.5, 486), (266, 470), (270, 458)], G, 1.6)
poly(d, [(264, 458), (267, 444), (277, 438), (279, 452), (273, 460)], fill=Wh, outline=K, w=1); line(d, [(270, 456), (274, 446)], Y, 1.8)
save(im)

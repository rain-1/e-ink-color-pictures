"""Afternoon — a Song trading junk, seen split-level: above the water, battened sails
and a stern-post rudder; below it, the hull cut open to show the watertight bulkheads
(one compartment is holed and flooded; the ship does not care)."""
import math, random
from common import *
random.seed(1209)
img, d = canvas(WH)
HOR, WL = 206, 388           # horizon, waterline of the section

# ------------------------------------------------------------ sky
vgrad(img, (0, 0, W, HOR), [(0, mix(B, WH, 0.45)), (0.55, mix(B, WH, 0.85)), (1, WH)])
d.ellipse([318, 28, 362, 72], fill=Y, outline=R)
for i in range(24):
    a = i * math.tau / 24
    r0, r1 = 26, 32 + 5 * (i % 2)
    d.line([(340 + r0 * math.cos(a), 50 + r0 * math.sin(a)), (340 + r1 * math.cos(a), 50 + r1 * math.sin(a))], fill=R)
def cloud(cx, cy, s=1.0):
    lobes = [(-22, 0, 10), (-8, -6, 13), (8, -3, 11), (22, 1, 8), (34, 3, 5)]
    for dx, dy, r in lobes:
        r *= s
        d.ellipse([cx + dx * s - r, cy + dy * s - r, cx + dx * s + r, cy + dy * s + r], fill=WH, outline=B)
    d.rectangle([cx - 30 * s, cy + 1, cx + 36 * s, cy + 9 * s], fill=WH)
    d.line([(cx - 34 * s, cy + 9 * s), (cx + 52 * s, cy + 9 * s)], fill=B)
    d.line([(cx - 20 * s, cy + 12 * s), (cx + 64 * s, cy + 12 * s)], fill=B)
    for dx, dy, r in lobes[:3]:                       # scroll curl inside each lobe
        r *= s * 0.5
        d.arc([cx + dx * s - r, cy + dy * s - r, cx + dx * s + r, cy + dy * s + r], 90, 400, fill=B)
cloud(60, 60, 1.2); cloud(300, 120, 0.9); cloud(20, 150, 0.7); cloud(250, 30, 0.6)
for gx, gy in [(150, 40), (163, 34), (178, 44), (40, 105), (54, 100)]:        # gulls
    d.line([(gx - 5, gy - 1), (gx - 2, gy - 3), (gx, gy), (gx + 2, gy - 3), (gx + 5, gy - 1)], fill=K)

# ------------------------------------------------------------ far coast: layered hills, a pagoda, a second sail
def hills(base, amp, col, seed, step=1):
    random.seed(seed)
    ph = [random.random() * 6 for _ in range(4)]
    pts = [(0, base)]
    for x in range(0, W + 1, 2):
        y = base - amp * (0.5 + 0.3 * math.sin(x / 47 + ph[0]) + 0.2 * math.sin(x / 19 + ph[1]) + 0.12 * math.sin(x / 7 + ph[2]))
        pts.append((x, y))
    pts.append((W, base))
    d.polygon(pts, fill=col)
    return pts
hills(HOR, 56, mix(B, WH, 0.5), 3)
p2 = hills(HOR, 34, mix(B, WH, 0.12), 8)
for x, y in p2[1:-1:6]:                                # tree ticks on the nearer ridge
    d.line([(x, y), (x, y - 3)], fill=K)
for k in range(5):
    w = 6 - k
    d.rectangle([338 - w + 1, 176 - k * 6 - 4, 338 + w - 1, 176 - k * 6], fill=WH, outline=B)
    d.line([(338 - w - 2, 176 - k * 6 - 4), (338 + w + 2, 176 - k * 6 - 4)], fill=B)
d.line([(338, 148), (338, 140)], fill=B)
# far junk
d.polygon([(22, 196), (26, 201), (48, 201), (52, 194)], fill=K)
d.polygon([(30, 194), (30, 174), (40, 172), (42, 194)], fill=R, outline=K)
d.polygon([(44, 194), (44, 180), (50, 179), (51, 194)], fill=R, outline=K)

# ------------------------------------------------------------ sea surface: rows of scale-waves, growing toward us
vgrad(img, (0, HOR, W, WL + 12), [(0, mix(B, WH, 0.7)), (1, mix(B, WH, 0.25))])
y = HOR + 3; row = 0
while y < WL + 14:
    r = 4 + (y - HOR) * 0.062
    off = (row % 2) * r
    x = -off
    while x < W + r:
        d.pieslice([x - r, y - r, x + r, y + r], 180, 360, fill=WH if (row + int(x / (2 * r))) % 5 else mix(B, WH, 0.8), outline=B)
        for k in (0.62, 0.3):
            if r * k > 2:
                d.arc([x - r * k, y - r * k, x + r * k, y + r * k], 180, 360, fill=B)
        x += 2 * r
    y += max(3, r * 0.72); row += 1

# ------------------------------------------------------------ under water
vgrad(img, (0, WL, W, H), [(0, mix(B, WH, 0.30)), (0.25, B), (0.8, mix(B, K, 0.55)), (1, mix(B, K, 0.75))])
# light shafts
for sx in (40, 120, 235, 330):
    for k in range(0, 150, 3):
        d.line([(sx + k * 0.35, WL + 6 + k), (sx + 16 + k * 0.5, WL + 6 + k)], fill=mix(B, WH, max(0, 0.42 - k / 330)))
# waterline: a foamy, lapping edge
pts = [(x, WL + 2.5 * math.sin(x / 9.0) + 1.5 * math.sin(x / 3.7)) for x in range(0, W + 1, 2)]
d.line(pts, fill=WH, width=3)
d.line([(x, y + 3) for x, y in pts], fill=B)

# seabed
random.seed(77)
bed = [(0, H)] + [(x, 566 - 9 * math.sin(x / 53.0) - 5 * math.sin(x / 17.0 + 1)) for x in range(0, W + 1, 4)] + [(W, H)]
d.polygon(bed, fill=mix(Y, K, 0.35))
for _ in range(260):
    x = random.randrange(W); yb = 566 - 9 * math.sin(x / 53.0) - 5 * math.sin(x / 17.0 + 1)
    yy = random.uniform(yb + 2, H)
    d.point((x, yy), fill=random.choice([Y, K, Y, WH]))
d.line(bed[1:-1], fill=Y)
def coral(x, y, a, L, depth, col):
    if depth == 0 or L < 2: return
    x2, y2 = x + L * math.cos(a), y - L * math.sin(a)
    d.line([(x, y), (x2, y2)], fill=col, width=2 if depth > 2 else 1)
    coral(x2, y2, a + random.uniform(0.3, 0.7), L * 0.72, depth - 1, col)
    coral(x2, y2, a - random.uniform(0.3, 0.7), L * 0.72, depth - 1, col)
for cx, col in [(36, R), (58, WH), (352, R), (378, Y), (150, R)]:
    coral(cx, 572, math.pi / 2 + random.uniform(-.2, .2), random.uniform(10, 15), 5, col)
for kx in [84, 92, 100, 300, 308, 318, 205, 212]:                                     # kelp
    hgt = random.randint(34, 70); ph = random.random() * 6
    pts = [(kx + 5 * math.sin(t / 7.0 + ph), 574 - t) for t in range(0, hgt, 2)]
    d.line(pts, fill=G, width=2)
    for i in range(3, len(pts), 4):
        px, py = pts[i]; s = 1 if i % 8 < 4 else -1
        d.polygon([(px, py), (px + s * 6, py - 3), (px + s * 2, py + 2)], fill=G)
for rx, ry, rw in [(120, 578, 16), (262, 584, 22), (20, 590, 14)]:                    # rocks
    d.pieslice([rx - rw, ry - rw * 0.7, rx + rw, ry + rw * 0.7], 180, 360, fill=K)
    d.arc([rx - rw + 3, ry - rw * 0.7 + 2, rx + rw - 6, ry + rw * 0.7], 200, 300, fill=B)
# a lost jar from some earlier ship, half-buried
d.ellipse([228, 560, 250, 584], fill=WH, outline=K); d.rectangle([234, 554, 244, 562], fill=WH, outline=K)
d.arc([231, 564, 247, 580], 20, 200, fill=B); d.line([(230, 572), (248, 572)], fill=B); d.line([(236, 557), (242, 557)], fill=B)
d.polygon([(224, 584), (254, 584), (258, 590), (222, 590)], fill=mix(Y, K, 0.35))

def fish(x, y, s, col, dirn=1, stripe=None):
    d.ellipse([x - 5 * s, y - 2 * s, x + 5 * s, y + 2 * s], fill=col, outline=K)
    d.polygon([(x - dirn * 5 * s, y), (x - dirn * 9 * s, y - 3 * s), (x - dirn * 9 * s, y + 3 * s)], fill=col, outline=K)
    d.point((x + dirn * 3 * s, y - 0.5 * s), fill=K)
    if stripe:
        d.line([(x, y - 2 * s + 1), (x, y + 2 * s - 1)], fill=stripe)
        d.line([(x - dirn * 2 * s, y - 2 * s + 1), (x - dirn * 2 * s, y + 2 * s - 1)], fill=stripe)
for i in range(14):                                    # a school turning under the hull
    a = i * 0.42
    fish(70 + i * 9 + 6 * math.sin(a * 2), 500 + 18 * math.sin(a) + (i % 3) * 5, 1, [Y, WH, Y][i % 3], 1)
fish(330, 470, 2, R, -1, stripe=WH); fish(350, 496, 1.4, R, -1, stripe=WH); fish(300, 520, 1.4, Y, -1, stripe=K)
fish(40, 452, 1.6, WH, 1, stripe=B)
# a turtle rowing past
tx_, ty_ = 262, 482
d.polygon([(tx_ - 16, ty_ + 2), (tx_ - 26, ty_ + 10), (tx_ - 12, ty_ + 6)], fill=G, outline=K)
d.polygon([(tx_ + 8, ty_ + 4), (tx_ + 16, ty_ + 14), (tx_ + 2, ty_ + 6)], fill=G, outline=K)
d.ellipse([tx_ - 14, ty_ - 8, tx_ + 14, ty_ + 7], fill=G, outline=K)
for (hx, hy) in [(-6, -2), (2, -3), (9, 0), (-2, 3), (6, 4), (-9, 3)]:
    d.rectangle([tx_ + hx - 2, ty_ + hy - 2, tx_ + hx + 2, ty_ + hy + 1], outline=Y)
d.ellipse([tx_ - 23, ty_ - 6, tx_ - 13, ty_ + 1], fill=G, outline=K); d.point((tx_ - 20, ty_ - 3), fill=K)
# jellyfish
for jx, jy in [(366, 430), (18, 520)]:
    d.pieslice([jx - 8, jy - 8, jx + 8, jy + 8], 180, 360, fill=WH, outline=K)
    for k in range(-6, 7, 3):
        d.line([(jx + k, jy), (jx + k + 2 * math.sin(k), jy + 7), (jx + k - 1, jy + 14)], fill=WH)

# ------------------------------------------------------------ the junk
WOOD = mix(Y, R, 0.3); WOODD = mix(R, K, 0.5); SAIL = mix(R, Y, 0.22)
# masts first (behind sails)
def mast(x, top, foot):
    d.polygon([(x - 3, foot), (x - 1.5, top), (x + 1.5, top), (x + 3, foot)], fill=WOODD, outline=K)
masts = [(118, 168, 352), (196, 58, 360), (274, 150, 338)]
for m in masts: mast(*m)

def sail(mx, top, bot, wl, wr, nb, lean=0.0):
    """battened lug sail: luff a little forward of the mast, leech scalloped between battens"""
    hs = (bot - top) / nb
    rows = []
    for i in range(nb + 1):
        t = i / nb
        y = top + i * hs
        bulge = math.sin(t * math.pi) * 9
        xl = mx - wl * (0.72 + 0.28 * math.sin(t * math.pi * 0.9 + 0.25)) + lean * (1 - t) * 20
        xr = mx + wr * (0.55 + 0.45 * math.sin(t * math.pi * 0.8 + 0.5)) + bulge + lean * (1 - t) * 30
        rows.append((xl, y - (1 - t) * 10 * (1 if lean else 0.6), xr, y + t * 4 - (1 - t) * 26))
    for i in range(nb):
        xl0, yl0, xr0, yr0 = rows[i]; xl1, yl1, xr1, yr1 = rows[i + 1]
        col = SAIL if (i * 7 + int(mx)) % 5 else mix(R, Y, 0.45)                   # an odd patched panel
        mxr, myr = (xr0 + xr1) / 2 - 3, (yr0 + yr1) / 2                            # scallop
        d.polygon([(xl0, yl0), (xr0, yr0), (mxr, myr), (xr1, yr1), (xl1, yl1)], fill=col, outline=K)
        # cloth seams
        for k in range(1, 6):
            xa = xl0 + (xr0 - xl0) * k / 6; ya = yl0 + (yr0 - yl0) * k / 6
            xb = xl1 + (xr1 - xl1) * k / 6; yb = yl1 + (yr1 - yl1) * k / 6
            d.line([(xa, ya + 2), (xb, yb - 1)], fill=mix(R, K, 0.3))
    for (xl, yl, xr, yr) in rows:                                                   # battens
        d.line([(xl, yl), (xr, yr)], fill=K, width=2)
        d.line([(xl, yl - 1), (xr, yr - 1)], fill=Y)
    return rows
rows_f = sail(118, 186, 330, 26, 46, 9, lean=0.3)
rows_m = sail(196, 84, 336, 34, 66, 14, lean=0.3)
rows_z = sail(274, 166, 318, 20, 38, 8, lean=0.3)
# sheets: one line from every batten end to a common block (the multiple sheet — very Chinese)
for rows, blk in [(rows_f, (176, 352)), (rows_m, (292, 330)), (rows_z, (338, 308))]:
    for (xl, yl, xr, yr) in rows[1:]:
        d.line([(xr, yr), ((xr + blk[0]) / 2 + 10, (yr + blk[1]) / 2 + 6), blk], fill=K)
    d.ellipse([blk[0] - 2, blk[1] - 2, blk[0] + 2, blk[1] + 2], fill=Y, outline=K)
# pennants and a lookout
for (x, top, foot), L, col in zip(masts, (30, 46, 26), (Y, R, G)):
    pts = [(x - k, top + 3 + 3 * math.sin(k / 5.0)) for k in range(0, L, 2)]
    d.line(pts, fill=K, width=5); d.line(pts, fill=col, width=3)
    d.ellipse([x - 2, top - 3, x + 2, top + 1], fill=Y, outline=K)
d.rectangle([190, 70, 202, 78], fill=WOOD, outline=K)
d.ellipse([194, 62, 198, 66], fill=WH, outline=K); d.rectangle([194, 66, 198, 71], fill=B)
d.line([(198, 67), (204, 64)], fill=K)

# hull outline
deck = bez((62, 350), (120, 372), (240, 372), (318, 316), 40)
bottom = bez((318, 316), (330, 380), (300, 428), (262, 430), 14) + [(110, 430)] + bez((110, 430), (88, 428), (70, 392), (62, 350), 14)
hull = deck + bottom
d.polygon(hull, fill=K)
def deck_y(x):
    for (xa, ya), (xb, yb) in zip(deck, deck[1:]):
        if xa <= x <= xb:
            return ya + (yb - ya) * (x - xa) / max(1e-6, xb - xa)
    return 360
def hull_bot(x):
    if x < 110: 
        t = (110 - x) / 48.0
        return 430 - 80 * t ** 2.2
    if x > 262:
        t = (x - 262) / 62.0
        return 430 - 112 * t ** 2.4
    return 430
# section interior
inner = [(x, deck_y(x) + 4) for x in range(70, 312, 2)] + [(x, hull_bot(x) - 4) for x in range(311, 69, -2)]
d.polygon(inner, fill=mix(Y, WH, 0.72))
# thick planked skin drawn as hatch between inner and outer line
for x in range(64, 320, 5):
    yb = hull_bot(x)
    d.line([(x, yb - 4), (x + 2, yb)], fill=WOOD)
# bulkheads -> compartments
bulk = [92, 118, 144, 170, 196, 222, 248, 274, 298]
for bxk in bulk:
    d.rectangle([bxk - 1, deck_y(bxk) + 4, bxk + 1, hull_bot(bxk) - 4], fill=WOODD)
    for yy in range(int(deck_y(bxk)) + 8, int(hull_bot(bxk)) - 4, 6):
        d.point((bxk, yy), fill=Y)                                                    # the nails Marco Polo admired
# 'tween deck
for a, b in zip([70] + bulk, bulk + [312]):
    pass
def comp(i):
    x0 = ([72] + bulk)[i] + 3; x1 = (bulk + [310])[i] - 3
    return x0, x1, max(deck_y(x0), deck_y(x1)) + 6, min(hull_bot(x0), hull_bot(x1)) - 5
def jar(x, yb, s=1.0, col=WH, band=B):
    d.ellipse([x - 5 * s, yb - 12 * s, x + 5 * s, yb], fill=col, outline=K)
    d.rectangle([x - 2 * s, yb - 15 * s, x + 2 * s, yb - 11 * s], fill=col, outline=K)
    d.line([(x - 4 * s, yb - 6 * s), (x + 4 * s, yb - 6 * s)], fill=band)
    d.point((x, yb - 9 * s), fill=band); d.point((x - 2, yb - 3 * s), fill=band); d.point((x + 2, yb - 3 * s), fill=band)
# 0 bow locker: anchor cable coiled
x0, x1, y0, y1 = comp(0)
for r in (7, 5, 3):
    d.ellipse([84 - r, 392 - r * 0.6, 84 + r, 392 + r * 0.6], outline=K)
# 1 porcelain, packed in straw
x0, x1, y0, y1 = comp(1)
for r_, yy in enumerate(range(int(y1), int(y0) + 16, -15)):
    for xx in range(x0 + 5, x1 - 3, 10):
        jar(xx + (r_ % 2) * 2, yy, 0.9)
# 2 silk bales
x0, x1, y0, y1 = comp(2)
for r_, yy in enumerate(range(int(y1), int(y0) + 8, -9)):
    d.rectangle([x0 + (r_ % 2), yy - 8, x1 - (r_ % 2), yy], fill=[R, Y, G, R, WH, R, B][r_ % 7], outline=K)
    d.line([(x0 + 6, yy - 8), (x0 + 6, yy)], fill=K); d.line([(x1 - 6, yy - 8), (x1 - 6, yy)], fill=K)
# 3 FLOODED — a sprung plank; the water stays in its own box
x0, x1, y0, y1 = comp(3)
d.rectangle([x0 - 1, 392, x1 + 1, y1 + 1], fill=B)
d.line([(x0 - 1, 392), (x1 + 1, 392)], fill=WH)
d.rectangle([x0 + 3, 384, x0 + 13, 394], fill=WOOD, outline=K)             # a chest bobbing
for k in range(5):                                                         # bubbles from the hole, outside
    d.ellipse([180 + k * 2 - 1, 434 + k * 6, 180 + k * 2 + 2 + k % 2, 437 + k * 6 + k % 2], outline=WH)
d.rectangle([176, 427, 186, 431], fill=B)                                  # the hole in the bottom
# sailor on the deck above, with a bucket, unbothered
# 4 tea chests (main mast step passes through)
x0, x1, y0, y1 = comp(4)
d.rectangle([193, y0 - 2, 199, y1 + 1], fill=WOODD, outline=K)
for r_, yy in enumerate(range(int(y1), int(y0) + 10, -11)):
    for xx in (x0, x1 - 9):
        d.rectangle([xx - 1, yy - 10, xx + 8, yy], fill=Y, outline=K)
        d.line([(xx + 1, yy - 7), (xx + 6, yy - 7)], fill=R); d.line([(xx + 3.5, yy - 9), (xx + 3.5, yy - 2)], fill=R)
# 5 strings of cash (bronze coins) and iron pans
x0, x1, y0, y1 = comp(5)
for yy in range(int(y1) - 2, int(y0) + 22, -6):
    for xx in range(x0 + 2, x1 - 1, 5):
        d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=Y, outline=K)
for k in range(4):
    d.arc([x0 + 1, int(y0) + 4 + k * 4, x1 - 1, int(y0) + 16 + k * 4], 0, 180, fill=K)
# 6 rice in sacks, and the ship's cat on top
x0, x1, y0, y1 = comp(6)
for r_, yy in enumerate(range(int(y1), int(y0) + 22, -8)):
    for xx in range(x0 + (r_ % 2) * 4 - 2, x1 - 6, 10):
        d.ellipse([max(x0 - 1, xx), yy - 8, min(x1 + 1, xx + 11), yy], fill=WH, outline=K)
cy_ = int(y1) - 8 * len(range(int(y1), int(y0) + 22, -8)) + 1
d.ellipse([x0 + 4, cy_ - 7, x0 + 15, cy_], fill=K); d.polygon([(x0 + 13, cy_ - 6), (x0 + 13, cy_ - 11), (x0 + 16, cy_ - 8), (x0 + 19, cy_ - 11), (x0 + 19, cy_ - 4)], fill=K)
d.point((x0 + 15, cy_ - 6), fill=Y); d.point((x0 + 18, cy_ - 6), fill=Y)
d.line([(x0 + 4, cy_ - 3), (x0, cy_ - 8)], fill=K)
# 7 fresh water in big jars
x0, x1, y0, y1 = comp(7)
for xx in (x0 + 6, x1 - 6):
    jar(xx, y1, 1.25, col=mix(R, K, 0.4), band=Y)
jar((x0 + x1) / 2, y1 - 18, 1.1, col=mix(R, K, 0.4), band=Y)
# 8 stern: crew bunks and a lamp
x0, x1, y0, y1 = comp(8)
for yy in (int(y0) + 16, int(y0) + 30):
    d.line([(x0, yy), (x1 - 1, yy)], fill=K); d.ellipse([x0 + 1, yy - 5, x0 + 6, yy - 1], fill=WH, outline=K); d.rectangle([x0 + 6, yy - 4, x1 - 2, yy - 1], fill=B)
# outer hull outline again, wales, and the oculus
d.line(deck, fill=K, width=2)
wale = [(x, y + 7) for x, y in deck[1:-2]]
d.line(deck + [(318, 316)], fill=K, width=3)
d.line([(x, y + 1) for x, y in deck], fill=R, width=2)
d.ellipse([70, 360, 82, 372], fill=WH, outline=K); d.ellipse([74, 364, 80, 370], fill=K)
# deck furniture: bow platform, hatch, stern castle with windows and rail
d.polygon([(54, 346), (62, 350), (86, 357), (84, 349), (58, 339)], fill=WOOD, outline=K)
castle = [(250, deck_y(250)), (250, 330), (300, 312), (326, 300), (326, 316), (318, 318)]
d.polygon(castle, fill=WOOD, outline=K)
d.polygon([(244, 330), (300, 308), (332, 294), (334, 299), (300, 314), (246, 336)], fill=G, outline=K)       # cabin roof
for wx in (258, 272, 286):
    wy = 340 - (wx - 250) * 0.36
    d.rectangle([wx, wy, wx + 8, wy + 9], fill=Y, outline=K); d.line([(wx + 4, wy), (wx + 4, wy + 9)], fill=K)
for xx in range(300, 334, 5):                                                                                  # taffrail
    yy = 308 - (xx - 300) * 0.42
    d.line([(xx, yy), (xx, yy - 10)], fill=K)
d.line([(300, 298), (334, 284)], fill=R, width=2)
d.polygon([(334, 284), (338, 262), (340, 262), (338, 286)], fill=K)                                            # ensign staff
d.polygon([(339, 263), (362, 268), (352, 273), (360, 280), (339, 278)], fill=Y, outline=K)
d.ellipse([345, 268, 351, 274], fill=R)
# the stern-post rudder: hung in a well, fenestrated, raised and lowered by tackle
d.polygon([(310, 372), (322, 366), (332, 446), (306, 452)], fill=WOOD, outline=K)
for k in range(5):
    for j in range(2):
        cxk, cyk = 313 + j * 9 + k * 0.6, 386 + k * 13
        d.polygon([(cxk, cyk - 3), (cxk + 3, cyk), (cxk, cyk + 3), (cxk - 3, cyk)], fill=B, outline=K)
d.line([(320, 366), (322, 300)], fill=K, width=3)                                                               # rudder post up to the tiller
d.line([(322, 300), (296, 302)], fill=K, width=2)
def person(x, y, robe, h=14, hat=True):
    d.polygon([(x - 3, y), (x - 2, y - h + 5), (x + 2, y - h + 5), (x + 3, y)], fill=robe, outline=K)
    d.ellipse([x - 2, y - h + 1, x + 2, y - h + 5], fill=WH, outline=K)
    if hat:
        d.polygon([(x - 4, y - h + 1), (x, y - h - 2), (x + 4, y - h + 1)], fill=Y, outline=K)
person(298, 314, B)                                         # helmsman
person(184, int(deck_y(184)), R); d.rectangle([188, int(deck_y(184)) - 6, 192, int(deck_y(184)) - 2], fill=WOOD, outline=K)   # bailer
person(232, int(deck_y(232)) , G)
# the pilot, mid-deck, with the compass bowl (a needle floating on water)
px_ = 150; py_ = int(deck_y(150))
person(px_, py_, K)
d.pieslice([px_ + 5, py_ - 11, px_ + 15, py_ - 1], 0, 180, fill=WH, outline=K); d.line([(px_ + 6, py_ - 6), (px_ + 14, py_ - 6)], fill=R)
# bow: a man fishing, and the anchor cable down to the seabed
person(72, 347, B)
d.line([(74, 337), (46, 322)], fill=K); d.line([(46, 322), (44, 440)], fill=K)
fish(44, 444, 1.2, Y, 1)
cab = bez((60, 352), (52, 420), (130, 520), (168, 566), 30)
for i in range(0, len(cab) - 1):
    if i % 2 == 0: d.line([cab[i], cab[i + 1]], fill=Y, width=2)
    else: d.line([cab[i], cab[i + 1]], fill=K, width=2)
d.line([(168, 556), (168, 578)], fill=K, width=3)
d.arc([156, 562, 180, 584], 10, 170, fill=K, width=3)
d.line([(160, 558), (176, 558)], fill=K, width=2)

# water lapping over the section edge of the hull
pts = [(x, WL + 2.5 * math.sin(x / 9.0) + 1.5 * math.sin(x / 3.7)) for x in range(0, 64, 2)]
d.line(pts, fill=WH, width=3)
pts = [(x, WL + 2.5 * math.sin(x / 9.0) + 1.5 * math.sin(x / 3.7)) for x in range(334, W + 1, 2)]
d.line(pts, fill=WH, width=3)

# ------------------------------------------------------------ slip, caption, seal
d.rectangle([12, 222, 36, 328], fill=WH, outline=K); d.rectangle([14, 224, 34, 326], outline=R)
vtext(img, "水密隔艙", 24, 229, 20, K, gap=4)
seal(img, 372, 222, size=11)
d.rectangle([232, 566, 392, 592], fill=K)
tracked(d, (312, 568), "WATERTIGHT", font(11, "serifb"), Y, track=3)
d.text((312, 580), "one hold floods; eight do not", font=font(10, "serifi"), fill=WH, anchor="ma")
finish(img)

# Night — "Ponte Sant'Angelo". The bridge of angels under a moonless sky (new moon on the 9th):
# five arches and their reflections, ten winged statues on the parapet, Hadrian's drum behind,
# lamps and their long yellow tracks in the Tiber, and a sky stippled with about 900 stars.
import math, random
from lib import *
random.seed(1669)
c = Canvas(K)
WL = 392           # waterline
# --- stars -------------------------------------------------------------------------------------
for _ in range(900):
    x, y = random.uniform(0, 400), random.uniform(0, 330) ** 1.0
    m = random.random()
    if m < 0.80: c.circle(x, y, 0.42, fill=W if random.random() < 0.8 else B)
    elif m < 0.96: c.circle(x, y, 0.75, fill=W)
    else:
        col = random.choice([W, W, Y]); r = random.uniform(1.1, 1.8); c.circle(x, y, r, fill=col)
        c.line([(x - r * 2.6, y), (x + r * 2.6, y)], col, 0.4); c.line([(x, y - r * 2.6), (x, y + r * 2.6)], col, 0.4)
# a band of Milky Way: denser blue dust on a diagonal
for _ in range(2600):
    t = random.uniform(-0.1, 1.1); off = random.gauss(0, 26)
    x, y = 30 + 380 * t + off * 0.6, 290 - 300 * t + off
    if y < 318: c.circle(x, y, 0.4, fill=B if random.random() < 0.7 else W)
# Orion rising over the castle (December), drawn as an engraver would: stars joined by hairlines
ori = [(84, 96), (120, 84), (97, 128), (104, 131), (111, 134), (88, 170), (126, 160)]
for i, j in [(0, 2), (1, 4), (2, 3), (3, 4), (2, 5), (4, 6), (0, 1), (5, 6)]: c.line([ori[i], ori[j]], B, 0.5)
for k, (x, y) in enumerate(ori): c.circle(x, y, 2.0 if k in (0, 6) else 1.4, fill=R if k == 0 else W)

# --- Castel Sant'Angelo ---------------------------------------------------------------------------
def brick(x0, y0, x1, y1, course=5, col=K, w=0.5):
    k = 0; y = y0
    while y < y1:
        c.line([(x0, y), (x1, y)], col, w)
        x = x0 + (course if k % 2 else course * 2)
        while x < x1: c.line([(x, y), (x, min(y1, y + course))], col, w); x += course * 2
        y += course; k += 1
c.rect(232, 300, 400, WL, fill=B); brick(232, 300, 400, WL, 6)
c.rect(226, 292, 400, 300, fill=B, outline=K, w=0.6)
for i in range(15): c.rect(228 + i * 12, 286, 235 + i * 12, 292, fill=B)                    # merlons
c.rect(262, 214, 400, 292, fill=B); brick(262, 214, 400, 292, 5)
for i in range(30): c.line([(262 + i * 5, 208), (262 + i * 5, 214)], B, 2.2)                # machicolation
c.rect(258, 202, 400, 209, fill=B, outline=K, w=0.5)
c.rect(310, 160, 372, 202, fill=B); brick(310, 160, 372, 202, 4); c.rect(306, 154, 376, 160, fill=B, outline=K, w=0.5)
c.rect(330, 132, 356, 154, fill=B, outline=K, w=0.5)
# the bronze archangel on top
c.line([(343, 132), (343, 112)], B, 2.6); c.circle(343, 109, 2.6, fill=B)
c.poly([(343, 128), (330, 110), (334, 124), (328, 122), (340, 132)], fill=B); c.poly([(343, 128), (356, 110), (352, 124), (358, 122), (346, 132)], fill=B)
c.line([(346, 118), (354, 104)], B, 1.0)
for (x, y) in [(280, 240), (300, 262), (352, 236), (382, 252), (322, 180), (360, 176), (250, 330), (296, 340), (370, 326), (343, 143)]:
    c.rect(x - 1.8, y - 3, x + 1.8, y + 3, fill=Y); c.line([(x, y - 3), (x, y + 3)], K, 0.4)

# --- the bridge -----------------------------------------------------------------------------------
DECK = 340
c.rect(0, DECK, 400, WL, fill=B)
brick(0, DECK, 400, WL, 5)
arches = [(-14, 30), (62, 46), (160, 50), (258, 46), (350, 30)]          # (centre x, radius)
for ax, ar in arches:
    top = WL - ar * 0.98
    pts = [(ax + ar * math.cos(math.pi * t / 30), WL - ar * 0.98 * math.sin(math.pi * t / 30)) for t in range(31)]
    c.poly(pts, fill=K)
    for t in range(0, 31, 2):                                              # voussoirs
        a = math.pi * t / 30
        c.line([(ax + ar * math.cos(a), WL - ar * .98 * math.sin(a)), (ax + (ar + 7) * math.cos(a), WL - (ar + 7) * .98 * math.sin(a))], W if t == 15 else K, 0.7)
    c.line([(ax + (ar + 7) * math.cos(math.pi * t / 30), WL - (ar + 7) * .98 * math.sin(math.pi * t / 30)) for t in range(31)], K, 0.7)
    c.line(pts, W, 0.6)
piers = [20, 111, 209, 304, 382]
for px in piers:
    c.poly([(px - 7, WL), (px - 7, DECK + 14), (px, DECK + 8), (px + 7, DECK + 14), (px + 7, WL)], fill=B, outline=K, w=0.7)
    c.line([(px, DECK + 8), (px, WL)], W, 0.5)
# cornice + balustrade
c.rect(0, DECK - 3, 400, DECK + 2, fill=W); c.line([(0, DECK + 2), (400, DECK + 2)], K, 0.6)
c.rect(0, DECK - 14, 400, DECK - 12, fill=W)
for i in range(134): c.line([(i * 3, DECK - 12), (i * 3, DECK - 3)], W, 0.9)

def angel(x, base, s=1.0, flip=1, col=W):
    """A parapet angel: plinth, robe, head, two raised wings, and an instrument of the Passion."""
    c.rect(x - 5 * s, base - 14 * s, x + 5 * s, base, fill=col); c.rect(x - 6.5 * s, base - 16 * s, x + 6.5 * s, base - 14 * s, fill=col)
    b = base - 16 * s
    robe = [(x - 5 * s, b), (x - 3.5 * s, b - 14 * s), (x - 4 * s, b - 24 * s), (x, b - 27 * s), (x + 4 * s, b - 24 * s), (x + 4.5 * s, b - 12 * s), (x + 7 * s * flip, b - 3 * s), (x + 5 * s, b)]
    c.poly(robe, fill=col); c.circle(x + 0.8 * s * flip, b - 30.5 * s, 3.0 * s, fill=col)
    for sx in (-1, 1):
        wing = [(x + sx * 2 * s, b - 24 * s), (x + sx * 8 * s, b - 36 * s), (x + sx * 13 * s, b - 40 * s), (x + sx * 12.5 * s, b - 28 * s), (x + sx * 9.5 * s, b - 17 * s), (x + sx * 4 * s, b - 14 * s)]
        c.poly(wing, fill=col)
        for k in range(3): c.line([(x + sx * (5 + k * 2.4) * s, b - (20 + k * 2) * s), (x + sx * (9 + k * 1.6) * s, b - (33 + k * 2) * s)], K, 0.35)
    c.line([(x - 2 * s, b - 4 * s), (x + 3 * s * flip, b - 20 * s)], K, 0.4); c.line([(x + 1 * s, b - 2 * s), (x + 2 * s, b - 15 * s)], K, 0.35)
    c.line([(x - 6 * s * flip, b - 10 * s), (x - 7 * s * flip, b - 44 * s)], col, 0.9)        # the lance / cross / reed
    if flip > 0: c.line([(x - 10 * s, b - 38 * s), (x - 4 * s, b - 38 * s)], col, 0.9)
for i, px in enumerate([20, 65, 111, 160, 209, 256, 304, 343, 382]):
    angel(px, DECK - 14, 0.95, 1 if i % 2 else -1)
# lamps between the angels
lamps = [42, 88, 135, 184, 232, 280, 324, 363]
for lx in lamps:
    c.line([(lx, DECK - 14), (lx, DECK - 34)], W, 0.8); c.circle(lx, DECK - 37, 5.5, fill=K); 
    for k in range(8):
        a = math.pi * k / 4; c.line([(lx + 4.5 * math.cos(a), DECK - 37 + 4.5 * math.sin(a)), (lx + 7.5 * math.cos(a), DECK - 37 + 7.5 * math.sin(a))], Y, 0.6)
    c.circle(lx, DECK - 37, 3.0, fill=Y)
# a bee asleep on the middle pier
bee(c, 209, WL - 16, 15, 0, body=Y, stripe=K, wing=W, line=K)

# --- the Tiber --------------------------------------------------------------------------------------
c.rect(0, WL, 400, 600, fill=K)
for y in range(WL + 1, 600):
    dpt = (y - WL) / (600 - WL); n = int(26 * (1 - dpt * 0.55))
    for _ in range(n):                                                    # blue ripple dashes; gaps = arch reflections
        x = random.uniform(-10, 400); L = random.uniform(3, 9 + 22 * dpt)
        dark = any(abs(x + L / 2 - ax) < ar * 0.92 * math.sqrt(max(0, 1 - ((y - WL) / (ar * 1.5)) ** 2)) for ax, ar in arches if (y - WL) < ar * 1.5)
        if dark and random.random() < 0.9: continue
        c.line([(x, y), (x + L, y)], B, 0.55 + 0.5 * dpt)
    for lx in lamps:                                                      # lamp tracks
        if random.random() < 0.80 - 0.45 * dpt:
            wob = 2.5 + 9 * dpt; x = lx + random.gauss(0, wob * 0.5); L = random.uniform(1.5, 3 + 7 * dpt)
            c.line([(x - L / 2, y), (x + L / 2, y)], Y, 0.6 + 0.5 * dpt)
    for wx in (280, 300, 352, 382, 250, 296, 370):                       # castle windows, fainter
        if random.random() < 0.10: c.line([(wx - 2, y), (wx + 2, y)], Y, 0.5)
    for px in piers:                                                      # pale pier reflections
        if dpt < 0.5 and random.random() < 0.5 - dpt: c.line([(px - random.uniform(1, 5), y), (px + random.uniform(1, 5), y)], W, 0.5)
# a moored boat with a lantern
c.poly([(52, 512), (118, 512), (108, 522), (60, 522)], fill=B, outline=W, w=0.6); c.line([(84, 512), (84, 486)], W, 0.7)
c.circle(84, 484, 2.2, fill=R)
for k in range(14): c.line([(84 - random.uniform(1, 4 + k * .5), 524 + k * 2.6), (84 + random.uniform(1, 4 + k * .5), 524 + k * 2.6)], R, 0.7)
c.save()

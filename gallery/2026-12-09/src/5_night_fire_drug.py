"""Night — huo yao, the fire-drug. New moon, so the sky is properly black, and a Song city
lets off fireworks over its river: chrysanthemum, willow, ring, palm; fire-arrows off the
wall; a pagoda hung with lanterns; a crowd on an open-spandrel bridge (Li Chun's design,
AD 605); every burst repeated, broken, in the water."""
import math, random
from common import *
random.seed(1044)
img, d = canvas(K)
WATER = 500
sparks = []          # (x, y, colour) — kept so the river can mirror them

def dot(x, y, col, big=False):
    if not (0 <= x < W and 0 <= y < H): return
    if big:
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=col); d.point((x, y), fill=WH)
    else:
        d.point((x, y), fill=col)
    sparks.append((x, y, col))

# ------------------------------------------------------------ stars (no moon tonight)
for _ in range(110):
    x, y = random.randrange(W), random.randrange(0, 380)
    d.point((x, y), fill=WH if random.random() < 0.7 else mix(B, WH, 0.5))
for (x, y) in [(22, 30), (376, 200), (188, 18), (352, 36), (30, 232)]:
    d.line([(x - 2, y), (x + 2, y)], fill=WH); d.line([(x, y - 2), (x, y + 2)], fill=WH)

# ------------------------------------------------------------ smoke from earlier shells, drifting east
for (cx, cy, rx, ry, t) in [(170, 170, 80, 26, 0.07), (250, 200, 70, 20, 0.05), (90, 250, 60, 16, 0.04), (320, 150, 60, 18, 0.04)]:
    for k in range(3):
        d.ellipse([cx - rx + k * 18, cy - ry + k * 5, cx + rx - k * 22, cy + ry - k * 5], fill=mix(K, WH, t + k * 0.03))

# ------------------------------------------------------------ bursts
def ray(cx, cy, a, r0, r1, cols, droop=0.0, gap0=2.0, gapk=1.06, big_tip=True, wob=0.0):
    r = r0; gap = gap0; i = 0
    n_est = 1
    while r < r1:
        t = (r - r0) / (r1 - r0)
        x = cx + r * math.cos(a) + wob * math.sin(r / 5.0)
        y = cy + r * math.sin(a) + droop * (t ** 2) * (r1 - r0)
        col = cols[min(len(cols) - 1, int(t * len(cols)))]
        if t < 0.55:
            d.point((x, y), fill=col); d.point((x + 1, y), fill=col)
            sparks.append((x, y, col))
        else:
            dot(x, y, col)
        r += gap; gap *= gapk
    x = cx + r1 * math.cos(a); y = cy + r1 * math.sin(a) + droop * (r1 - r0)
    if big_tip:
        dot(x, y, cols[-1], big=True)

# 1. great chrysanthemum: red heart, yellow tips, a white pistil
C1 = (128, 132)
for i in range(60):
    a = i * math.tau / 60 + random.uniform(-0.02, 0.02)
    ray(*C1, a, 10, 96 + random.uniform(-8, 8), [WH, Y, R, R, R, Y], droop=0.05, gap0=1.6)
for i in range(30):
    a = i * math.tau / 30 + 0.1
    ray(*C1, a, 4, 42, [WH, WH, Y], droop=0.02, gap0=1.5, big_tip=False)
for i in range(20):                                     # crackle beyond the tips
    a = random.random() * math.tau; r = random.uniform(100, 118)
    x, y = C1[0] + r * math.cos(a), C1[1] + r * math.sin(a) + 6
    d.line([(x - 1, y), (x + 1, y)], fill=WH); d.line([(x, y - 1), (x, y + 1)], fill=WH)
# 2. willow: green and white, falling a long way
C2 = (298, 84)
for i in range(34):
    a = -math.pi + i * math.pi / 33 * 1.0 + random.uniform(-0.03, 0.03)
    L = 56 + random.uniform(-6, 10)
    ray(*C2, a, 6, L, [WH, G, G, G, WH], droop=1.25 + 0.5 * abs(math.cos(a)), gap0=1.5, gapk=1.035, big_tip=False)
for i in range(18):
    a = i * math.tau / 18
    ray(*C2, a, 3, 20, [WH, Y], gap0=1.5, big_tip=False)
# 3. ring shell: blue-white, with a saturn core
C3 = (286, 262)
for i in range(40):
    a = i * math.tau / 40
    for r, col in ((40, B), (43, WH), (46, B)):
        dot(C3[0] + r * math.cos(a), C3[1] + r * math.sin(a) * 0.9, col, big=(r == 43 and i % 2 == 0))
for i in range(16):
    a = i * math.tau / 16
    ray(*C3, a, 3, 20, [WH, R, R], gap0=1.6, big_tip=True)
# 4. palm: thick gold fronds
C4 = (64, 300)
for i in range(9):
    a = -math.pi / 2 + (i - 4) * 0.42
    for off in (-1, 0, 1):
        ray(C4[0] + off, C4[1], a, 4, 46, [WH, Y, Y, Y, R], droop=0.35, gap0=1.2, gapk=1.02, big_tip=(off == 0))
# 5. a small red peony far off
C5 = (214, 52)
for i in range(22):
    ray(*C5, i * math.tau / 22, 3, 24, [Y, R, R], gap0=1.6, big_tip=True)
# rockets on the way up: wavering gold tails
def rocket(x0, y0, x1, y1, col=Y):
    n = int(math.hypot(x1 - x0, y1 - y0) / 2)
    for i in range(n):
        t = i / n
        x = x0 + (x1 - x0) * t + 2.5 * math.sin(t * 16) * (1 - t)
        y = y0 + (y1 - y0) * t
        if random.random() < 0.35 + 0.65 * t:
            dot(x, y, col if t > 0.3 else R)
        if random.random() < 0.15:
            dot(x + random.uniform(-4, 4), y + random.uniform(0, 8), R)
    d.rectangle([x1 - 1, y1 - 2, x1 + 1, y1 + 1], fill=WH)
rocket(196, 430, 186, 300); rocket(118, 440, 100, 360, col=WH); rocket(246, 438, 252, 336)
# fire-arrows from the wall, right: an arrow with a powder tube lashed to it (Needham's first rockets)
for (x0, y0, L, a) in [(388, 392, 70, -2.35), (372, 398, 96, -2.5), (396, 372, 52, -2.2)]:
    x1, y1 = x0 + L * math.cos(a), y0 + L * math.sin(a)
    for i in range(int(L * 0.75)):
        t = i / (L * 0.75)
        x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t + 10 * (1 - t) ** 2
        if random.random() < 0.3 + 0.7 * t:
            dot(x + random.uniform(-1, 1) * (1 - t) * 3, y, R if t < 0.6 else Y)
    ax, ay = x1 + 14 * math.cos(a), y1 + 14 * math.sin(a)
    d.line([(x1, y1), (ax, ay)], fill=WH)
    d.line([(ax, ay), (ax - 4 * math.cos(a - 0.5), ay - 4 * math.sin(a - 0.5))], fill=WH); d.line([(ax, ay), (ax - 4 * math.cos(a + 0.5), ay - 4 * math.sin(a + 0.5))], fill=WH)
    d.line([(x1, y1), (x1 + 6 * math.cos(a), y1 + 6 * math.sin(a))], fill=Y, width=2)

# ------------------------------------------------------------ the city
NB = mix(B, K, 0.55); NB2 = mix(B, K, 0.3)
def roof(cx, y, w, h, col, tip=4, line=B):
    pts = [(cx - w - tip, y - 2), (cx - w, y), (cx + w, y), (cx + w + tip, y - 2), (cx + w * 0.4, y - h), (cx - w * 0.4, y - h)]
    d.polygon(pts, fill=col)
    d.line([(cx - w - tip, y - 2), (cx - w * 0.4, y - h), (cx + w * 0.4, y - h), (cx + w + tip, y - 2)], fill=line)
    d.line([(cx - w - tip, y - 2), (cx - w - tip - 2, y - 5)], fill=line); d.line([(cx + w + tip, y - 2), (cx + w + tip + 2, y - 5)], fill=line)
def lantern(x, y, s=1):
    d.line([(x, y - 3 * s), (x, y)], fill=Y)
    d.ellipse([x - 2 * s, y, x + 2 * s, y + 4 * s], fill=R)
    d.point((x, y + 2 * s), fill=Y)
    sparks.append((x, y + 2, R))
# far hills, barely there
pts = [(0, 430)] + [(x, 412 - 14 * math.sin(x / 61.0 + 1) - 6 * math.sin(x / 23.0)) for x in range(0, W + 1, 4)] + [(W, 430)]
d.polygon(pts, fill=mix(B, K, 0.8))
# back row of houses
random.seed(7)
x = -6
while x < W:
    w = random.randint(12, 22); h = random.randint(14, 30); y = 446 - h
    d.rectangle([x, y, x + w * 2, 452], fill=NB)
    roof(x + w, y, w, random.randint(6, 9), K, line=NB2)
    for wx in range(x + 4, x + w * 2 - 4, 7):
        if random.random() < 0.6:
            d.rectangle([wx, y + 5, wx + 3, y + 10], fill=Y); sparks.append((wx + 1, y + 7, Y))
    if random.random() < 0.7:
        lantern(x + 2, y + 2)
    x += w * 2 + random.randint(-2, 4)
# gate tower, left
d.rectangle([8, 398, 86, 452], fill=NB)
for yy in range(404, 452, 6):
    for xx in range(8 + (yy // 6 % 2) * 5, 86, 10):
        d.line([(xx, yy), (xx + 6, yy)], fill=NB2)
for xx in range(8, 86, 8):
    d.rectangle([xx, 393, xx + 4, 398], fill=NB)
d.pieslice([34, 424, 60, 470], 180, 360, fill=K); d.arc([34, 424, 60, 470], 180, 360, fill=Y)
d.rectangle([20, 370, 74, 393], fill=NB); roof(47, 371, 32, 11, K, line=R)
d.rectangle([28, 350, 66, 362], fill=NB); roof(47, 351, 23, 11, K, line=R)
for xx in range(24, 72, 9):
    d.rectangle([xx, 377, xx + 5, 388], fill=Y)
for xx in (15, 31, 47, 63, 79):
    lantern(xx, 373)
for xx in (24, 47, 70):
    lantern(xx, 353)
# pagoda, right of centre: nine roofs, a lantern on every corner
PX = 344
for k in range(9):
    w = 25 - k * 2.2
    y = 444 - k * 21
    d.rectangle([PX - w + 3, y - 15, PX + w - 3, y], fill=NB)
    d.line([(PX - w + 3, y - 15), (PX - w + 3, y)], fill=NB2); d.line([(PX + w - 3, y - 15), (PX + w - 3, y)], fill=NB2)
    roof(PX, y - 14, w + 2, 6, K, tip=4, line=B if k % 2 else R)
    d.rectangle([PX - 2, y - 10, PX + 2, y - 3], fill=Y)
    if w > 14:
        d.rectangle([PX - w + 7, y - 9, PX - w + 9, y - 4], fill=Y); d.rectangle([PX + w - 9, y - 9, PX + w - 7, y - 4], fill=Y)
    lantern(PX - w - 7, y - 16); lantern(PX + w + 7, y - 16)
top = 444 - 8 * 21 - 20
d.line([(PX, top), (PX, top - 26)], fill=Y, width=2)
for k in range(5):
    d.line([(PX - 4 + k * 0.6, top - 4 - k * 4), (PX + 4 - k * 0.6, top - 4 - k * 4)], fill=Y)
d.ellipse([PX - 2, top - 30, PX + 2, top - 26], fill=R)
# strings of lanterns from the pagoda to the gate
for (xa, ya, xb, yb, sag) in [(PX - 22, 300, 86, 396, 40), (PX + 18, 320, 400, 380, 18)]:
    for i in range(0, 25):
        t = i / 24
        x = xa + (xb - xa) * t; y = ya + (yb - ya) * t + sag * math.sin(math.pi * t)
        d.point((x, y), fill=mix(K, WH, 0.5))
        if i % 2 == 0 and 0 < i < 24:
            lantern(x, y + 1)

# embankment
d.rectangle([0, 452, W, WATER], fill=K)
d.line([(0, 452), (W, 452)], fill=NB2)
for xx in range(0, W, 9):
    d.line([(xx, 456), (xx + 5, 456)], fill=NB); d.line([(xx + 4, 462), (xx + 9, 462)], fill=NB)
# willows on the bank
for wx in (108, 262, 290):
    d.line([(wx, 470), (wx - 1, 440)], fill=NB2, width=2)
    for k in range(-6, 7):
        pts = [(wx + k * 1.5 * (i / 3.0), 438 + i * 2.2 - abs(k) * 0.0 + (abs(k) * i * 0.25)) for i in range(0, 12)]
        d.line(pts, fill=G if k % 2 else mix(G, K, 0.5))

# ------------------------------------------------------------ the bridge: one flat segmental arch, open spandrels
BX0, BX1, BY = 60, 350, 486
def deck(x):
    t = (x - BX0) / (BX1 - BX0)
    return BY - 22 * math.sin(math.pi * t) - 4
bridge = [(x, deck(x)) for x in range(BX0 - 30, BX1 + 31, 4)]
d.polygon([(BX0 - 30, WATER + 2)] + [(x, (deck(x) if BX0 <= x <= BX1 else BY - 4)) for x, _ in bridge] + [(BX1 + 30, WATER + 2)], fill=NB)
# main arch opening
arch = [(BX0 + 26 + i * (BX1 - BX0 - 52) / 40.0, WATER + 2 - 30 * math.sin(math.pi * i / 40.0)) for i in range(41)]
d.polygon(arch, fill=K)
d.line(arch, fill=WH)
d.line([(x, y - 3) for x, y in arch], fill=B)
for i in range(1, 40, 2):                                   # voussoirs
    x, y = arch[i]
    d.line([(x, y - 1), (x + (x - 205) * 0.02, y - 4)], fill=WH)
# open spandrels: two small arches at each end (they let floods through, and save stone)
for cx, r in [(BX0 + 16, 9), (BX0 + 40, 6), (BX1 - 16, 9), (BX1 - 40, 6)]:
    yb = WATER - 6 - (0 if r == 9 else 12)
    d.pieslice([cx - r, yb - r, cx + r, yb + r], 180, 360, fill=K); d.arc([cx - r, yb - r, cx + r, yb + r], 180, 360, fill=WH)
    d.rectangle([cx - r, yb, cx + r, yb + (6 if r == 9 else 4)], fill=K)
# balustrade and the crowd
dk = [(x, (deck(x) if BX0 <= x <= BX1 else BY - 4)) for x in range(BX0 - 30, BX1 + 31, 2)]
d.line(dk, fill=WH)
d.line([(x, y - 7) for x, y in dk], fill=B)
for x, y in dk[::5]:
    d.line([(x, y), (x, y - 8)], fill=B); d.point((x, y - 9), fill=WH)
random.seed(605)
for x, y in dk[3:-3:3]:
    if random.random() < 0.8:
        hgt = random.choice([9, 10, 11, 7])
        col = random.choice([WH, mix(B, WH, 0.5), WH, R, G, Y])
        xx = x + random.randint(-1, 1)
        d.line([(xx, y - 3), (xx, y - hgt)], fill=col, width=2)
        d.point((xx, y - hgt - 1), fill=WH); d.point((xx + 1, y - hgt - 1), fill=WH)
        r_ = random.random()
        if r_ < 0.25:                                        # arm up, pointing
            d.line([(xx, y - hgt + 2), (xx + random.choice([-3, 3]), y - hgt - 3)], fill=col)
        elif r_ < 0.45:                                      # carrying a lantern on a stick
            d.line([(xx + 1, y - hgt + 3), (xx + 4, y - hgt - 2)], fill=Y); lantern(xx + 4, y - hgt - 2)
        elif r_ < 0.52:                                      # child on shoulders
            d.point((xx, y - hgt - 3), fill=WH); d.point((xx, y - hgt - 2), fill=R)

# ------------------------------------------------------------ the river
for (x, y, col) in sparks:
    if random.random() < 0.42:
        ry = WATER + 4 + (WATER - y) * 0.2 + random.uniform(-1.5, 1.5)
        if ry < H - 18:
            L = random.choice([1, 2, 2, 3, 4])
            xx = x + random.uniform(-3, 3)
            d.line([(xx - L, ry), (xx + L, ry)], fill=col)
# bridge arch reflection: broken white strokes
for i in range(2, 39):
    x, y = arch[i]
    ry = WATER + 2 + (WATER + 2 - y) * 0.6
    if i % 2:
        d.line([(x - 3, ry), (x + 3, ry)], fill=mix(K, WH, 0.5))
for yy in range(WATER + 6, H - 14, 7):                      # slow ripples
    for xx in range(random.randint(0, 20), W, random.randint(26, 44)):
        d.line([(xx, yy), (xx + random.randint(6, 16), yy)], fill=NB2)
d.line([(0, WATER + 2), (BX0 - 30, WATER + 2)], fill=NB2); d.line([(BX1 + 30, WATER + 2), (W, WATER + 2)], fill=NB2)
# a sampan with a lamp, drifting under the arch; the boatman has stopped poling to look up
sx, sy = 196, 540
d.polygon([(sx - 30, sy), (sx - 22, sy + 7), (sx + 22, sy + 7), (sx + 32, sy - 2)], fill=NB, outline=WH)
d.arc([sx - 14, sy - 12, sx + 10, sy + 10], 180, 360, fill=WH); d.arc([sx - 14, sy - 11, sx + 10, sy + 11], 180, 360, fill=Y)
d.line([(sx + 20, sy), (sx + 20, sy - 11)], fill=WH, width=2); d.point((sx + 20, sy - 12), fill=WH); d.point((sx + 21, sy - 12), fill=WH)
d.line([(sx + 20, sy - 8), (sx + 23, sy - 14)], fill=WH)
d.line([(sx + 26, sy - 20), (sx + 30, sy + 14)], fill=mix(K, WH, 0.5))
lantern(sx - 24, sy - 8)
for k in range(1, 6):
    d.line([(sx - 26 - k, sy + 8 + k * 4), (sx - 22 + k, sy + 8 + k * 4)], fill=R if k % 2 else Y)
    d.line([(sx - 8 - k * 2, sy + 9 + k * 3), (sx + 12 + k * 2, sy + 9 + k * 3)], fill=NB2)
# and a second boat, far left, launching floating lamps
d.polygon([(18, 566), (24, 571), (52, 571), (58, 565)], fill=NB, outline=B)
d.line([(38, 565), (38, 556)], fill=WH, width=2)
for (lx, ly) in [(70, 572), (86, 566), (104, 575), (126, 570), (150, 578)]:
    d.rectangle([lx - 2, ly - 2, lx + 2, ly], fill=Y); d.point((lx, ly - 3), fill=R)
    d.line([(lx - 3, ly + 2), (lx + 3, ly + 2)], fill=R)

# ------------------------------------------------------------ slip, seal, caption
d.rectangle([364, 16, 390, 76], fill=K, outline=R)
vtext(img, "火藥", 377, 21, 22, Y, gap=6)
seal(img, 366, 82, size=11)
d.line([(0, H - 15), (W, H - 15)], fill=R)
d.text((200, H - 13), "the fire-drug  ·  formula first printed 1044  ·  new moon", font=font(11, "serifi"), fill=Y, anchor="ma")
finish(img)

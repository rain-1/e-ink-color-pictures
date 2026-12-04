"""Morning — 'Ich lebe mein Leben in wachsenden Ringen' (Rilke, Book of Hours).
Pre-dawn Prague: the bridge tower, widening rings, a falcon, and today's real sky —
waning crescent Moon with Venus and Spica in the south-east."""
import math, random
import numpy as np
from common import *

random.seed(1875)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# ---- sky: black -> blue -> pale -> yellow -> orange at the horizon
HZ = 352
t = yy / HZ + 0.10 * np.exp(-((xx - 290) / 170) ** 2) * (yy / HZ) ** 2
sky = ramp(t, [(0.0, K), (0.10, K), (0.40, B), (0.74, Wh), (0.90, Y), (1.22, R)])
img = sky.copy()

# stars (fade out toward the light)
for _ in range(240):
    x, y = random.randrange(W), int(random.random() ** 1.6 * 230)
    img[y, x] = Wh
    if random.random() < 0.12:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= x + dx < W and 0 <= y + dy < H: img[y + dy, x + dx] = Wh

L, d = layer()
def poly(pts, fill, outline=None, w=1):
    d.polygon(P(*pts), fill=fill)
    if outline: d.line(P(*pts, pts[0]), fill=outline, width=int(w * S), joint="curve")
def rect(x0, y0, x1, y1, fill): d.rectangle([x0 * S, y0 * S, x1 * S - 1, y1 * S - 1], fill=fill)
def circ(cx, cy, r, fill): d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill)
def line(pts, fill, w=1): d.line(P(*pts), fill=fill, width=max(1, int(w * S)), joint="curve")

# ---- Moon (waning crescent, lit from lower-left), Venus, Spica
mx, my, mr = 312, 72, 21
for y in range(my - mr, my + mr + 1):          # earthshine: faint screened disc
    for x in range(mx - mr, mx + mr + 1):
        if (x - mx) ** 2 + (y - my) ** 2 <= mr * mr and (x + y) % 2 == 0 and (x - y) % 4 == 0:
            img[y, x] = Wh
circ(mx, my, mr, None)
m = Image.new("L", (W * S, H * S), 0); md = ImageDraw.Draw(m)
md.ellipse([(mx - mr) * S, (my - mr) * S, (mx + mr) * S, (my + mr) * S], fill=255)
md.ellipse([(mx - mr + 7) * S, (my - mr - 6) * S, (mx + mr + 9) * S, (my + mr - 4) * S], fill=0)
L.paste(Image.new("RGBA", L.size, Wh + (255,)), (0, 0), m)
def spark(cx, cy, r, c=Wh):
    poly([(cx - r, cy), (cx - 1, cy - 1), (cx, cy - r), (cx + 1, cy - 1), (cx + r, cy), (cx + 1, cy + 1), (cx, cy + r), (cx - 1, cy + 1)], c)
    circ(cx, cy, max(1.2, r * 0.3), c)
spark(354, 124, 9); circ(354, 124, 3, Wh)     # Venus at greatest brilliancy
spark(276, 112, 4)                                # Spica

# ---- far bank: Hradcany and the cathedral, blue against the glow
hill = [(0, HZ + 6)]
for x in range(0, W + 1, 8):
    hill.append((x, HZ - 16 - 13 * math.exp(-((x - 250) / 120) ** 2) + 2.5 * math.sin(x / 17)))
hill.append((W, HZ + 6))
poly(hill, B)
rect(172, 318, 338, 334, B)                       # the long palace
for x in range(176, 336, 5): rect(x, 322, x + 2, 325, Y if random.random() < 0.3 else K)
for x in range(176, 336, 5): rect(x, 328, x + 2, 331, Y if random.random() < 0.2 else K)
def spire(cx, base, w, h, c=B):
    poly([(cx - w / 2, base), (cx - w / 2, base - h * 0.45), (cx, base - h), (cx + w / 2, base - h * 0.45), (cx + w / 2, base)], c)
rect(228, 296, 268, 320, B)                       # St Vitus nave
for x in range(230, 268, 4): poly([(x, 296), (x + 1.5, 289), (x + 3, 296)], B)
spire(236, 300, 9, 52); spire(250, 300, 9, 52); spire(274, 318, 12, 74)
rect(271, 262, 277, 266, Y)
for cx in (150, 196, 300, 330, 362): spire(cx, HZ - 18, 6, 22 + random.randrange(12))

# ---- house rows on the far bank
def window(x, y, w, h, wall):
    lit = random.random() < 0.34
    c = Y if lit else (B if wall == K else K)
    rect(x, y, x + w, y + h, c)
    if lit and h >= 5: rect(x, y + h // 2, x + w, y + h // 2 + 1, wall)
def smoke(x, y):
    ph = random.random() * 6
    for i in range(0, 46, 3):
        r = 0.8 + i * 0.05
        circ(x + 5 * math.sin(i / 7 + ph) + i * 0.35, y - i, r, Wh)
def house(x, base, w, h, rh, wall, roof):
    rect(x, base - h, x + w, base, wall)
    kind = random.choice("ggh")
    top = base - h
    if kind == "g":
        pts = [(x - 2, top), (x + w / 2, top - rh), (x + w + 2, top)]
    else:
        pts = [(x - 2, top), (x + 5, top - rh), (x + w - 5, top - rh), (x + w + 2, top)]
    poly(pts, roof, K, 0.7)
    if roof == R:                                  # snow lying on a tile roof
        if kind == "g": poly([(x + w / 2 - w * 0.22, top - rh * 0.56), (x + w / 2, top - rh), (x + w / 2 + w * 0.22, top - rh * 0.56)], Wh)
        else: rect(x + 5, top - rh, x + w - 5, top - rh + 3, Wh)
        rect(x - 2, top - 2, x + w + 2, top, Wh)
    else:
        for i in range(1, 4):                      # tile courses showing through
            yy_ = top - rh * i / 4
            if kind == "h": line([(x + 2 + i, yy_), (x + w - 2 - i, yy_)], K, 0.34)
    if random.random() < 0.6:                      # dormer
        dx = x + w * random.uniform(0.3, 0.6)
        poly([(dx, top - 2), (dx, top - 8), (dx + 3, top - 11), (dx + 6, top - 8), (dx + 6, top - 2)], wall)
        rect(dx + 1.5, top - 7, dx + 4.5, top - 3, Y if random.random() < 0.4 else B)
    cx = x + w * random.uniform(0.15, 0.85)        # chimney
    rect(cx, top - rh - 3, cx + 4, top - rh * 0.4, K); rect(cx - 1, top - rh - 5, cx + 5, top - rh - 3, Wh)
    if random.random() < 0.45: smoke(cx + 2, top - rh - 8)
    ww = 4 if w > 26 else 3
    n = max(2, int(w // (ww + 4)))
    gap = (w - n * ww) / (n + 1)
    fy = top + 5
    while fy + 8 < base - 2:
        for i in range(n): window(x + gap + i * (ww + gap), fy, ww, 6, wall)
        fy += 11
    line([(x, base - h), (x, base)], Wh if wall == B else B, 0.34)

def dome(cx, base, r):                             # copper-green baroque dome
    rect(cx - r, base - r * 0.9, cx + r, base, K)
    for i in range(3): window(cx - r + 3 + i * (2 * r - 8) / 2, base - r * 0.7, 3, 7, K)
    d.pieslice([(cx - r) * S, (base - r * 2.1) * S, (cx + r) * S, (base + r * 0.3 - r) * S], 180, 360, fill=G, outline=K)
    for k in (-0.55, 0, 0.55): line([(cx + k * r, base - r * 0.9), (cx + k * r * 0.2, base - r * 2.05)], K, 0.34)
    rect(cx - 2.5, base - r * 2.1 - 9, cx + 2.5, base - r * 2.1, G)
    poly([(cx - 4, base - r * 2.1 - 9), (cx, base - r * 2.1 - 18), (cx + 4, base - r * 2.1 - 9)], G, K, 0.34)
    line([(cx, base - r * 2.1 - 18), (cx, base - r * 2.1 - 25)], Y, 0.5); circ(cx, base - r * 2.1 - 21, 1.3, Y)
    d.arc([(cx - r) * S, (base - r * 2.1) * S, (cx + r) * S, (base - r * 0.6) * S], 200, 250, fill=Wh, width=S * 2)

for base, hmin, hmax in ((392, 26, 40), (424, 30, 50), (462, 36, 62)):
    x = -random.randrange(12)
    row = []
    while x < W:
        w = random.randrange(22, 44)
        row.append((x, w)); x += w + random.choice((0, 0, 1))
    if base == 392: dome(214, base - 20, 17)
    if base == 424: dome(332, base - 26, 14)
    for x, w in row:
        wall = random.choice((K, K, K, B))
        roof = random.choice((Wh, Wh, Wh, R))
        house(x, base, w, random.randrange(hmin, hmax), random.randrange(12, 22), wall, roof)

# ---- river
img_river_top = 462

# ---- the bridge tower (Old Town Bridge Tower) at the bridge's left end
tx0, tx1, tb, tt = 62, 122, 500, 250
rect(tx0, tt, tx1, tb, K)
for y in range(tt + 6, tb - 40, 5):                # stone courses, lit edge
    line([(tx0 + 2, y), (tx0 + 14 + 5 * math.sin(y), y)], B, 0.34)
    if y % 10 == 0: line([(tx1 - 12, y), (tx1 - 3, y)], B, 0.34)
# gothic blind arcade + windows
for row_y in (270, 330):
    for i in range(5):
        ax = tx0 + 6 + i * 10.2
        poly([(ax, row_y + 22), (ax, row_y + 8), (ax + 3.5, row_y), (ax + 7, row_y + 8), (ax + 7, row_y + 22)], B)
        rect(ax + 2, row_y + 9, ax + 5, row_y + 20, Y if (i + row_y) % 3 == 0 else K)
rect(tx0 - 3, 300, tx1 + 3, 304, Wh); rect(tx0 - 3, 362, tx1 + 3, 366, Wh)   # snowy cornices
circ(92, 390, 13, Y); circ(92, 390, 11, B); circ(92, 390, 2, Y)              # clock
for k in range(12):
    a = k * math.pi / 6
    line([(92 + 8.5 * math.cos(a), 390 + 8.5 * math.sin(a)), (92 + 10.5 * math.cos(a), 390 + 10.5 * math.sin(a))], Y, 0.5)
line([(92, 390), (92, 381)], Y, 0.6); line([(92, 390), (86, 393)], Y, 0.6)   # six o'clock-ish... nearly
# archway
poly([(76, tb), (76, 440), (92, 418), (108, 440), (108, tb)], B)
poly([(80, tb), (80, 442), (92, 426), (104, 442), (104, tb)], Y)
rect(80, 470, 104, tb, K)
# battlement gallery + wedge roof with corner turrets
rect(tx0 - 4, tt - 6, tx1 + 4, tt, K)
for x in range(tx0 - 4, tx1 + 4, 6): rect(x, tt - 11, x + 3, tt - 6, K)
rect(tx0 - 4, tt - 1, tx1 + 4, tt + 1, Wh)
poly([(tx0 + 2, tt - 6), (tx0 + 16, tt - 74), (tx1 - 16, tt - 74), (tx1 - 2, tt - 6)], B, K, 0.7)
for i in range(1, 9):
    y = tt - 6 - i * 7.5; k = i * 7.5 / 68 * 14
    line([(tx0 + 2 + k, y), (tx1 - 2 - k, y)], K, 0.34)
poly([(tx0 + 16, tt - 74), (tx0 + 22, tt - 60), (tx0 + 6, tt - 22), (tx0 + 2, tt - 6)], Wh)   # snow on the windward slope
rect(tx0 + 16, tt - 76, tx1 - 16, tt - 73, Wh)
for cx in (tx0 + 16, tx1 - 16):
    line([(cx, tt - 74), (cx, tt - 92)], Y, 0.6); circ(cx, tt - 86, 1.8, Y)
for cx in (tx0 - 1, tx1 + 1):                       # corner turrets
    rect(cx - 4, tt - 22, cx + 4, tt - 4, K)
    poly([(cx - 5, tt - 22), (cx, tt - 46), (cx + 5, tt - 22)], B, K, 0.5)
    poly([(cx - 5, tt - 22), (cx, tt - 46), (cx - 1, tt - 24)], Wh)
    line([(cx, tt - 46), (cx, tt - 54)], Y, 0.5); circ(cx, tt - 51, 1.3, Y)
    rect(cx - 1, tt - 17, cx + 1, tt - 11, Y)

img = flatten(img, L)

# ---- river (native res): blue, with the dawn lying on it in dashes
river = slice(462, 572)
ry = yy[river]; rx = xx[river]
glow = np.exp(-((rx - 300) / 100) ** 2) * (1 - (ry - 462) / 170)
ph = np.sin(ry * 1.57 + np.sin(rx / 23) * 2.0)
dash = np.sin(rx / (2.5 + (ry - 462) / 12) + ry * 2.3)
wav = (ph > 0.6) & (dash > 0.1)
rv = np.zeros(ry.shape + (3,), np.uint8); rv[:] = B
rv[wav & (glow > 0.55)] = Y
rv[wav & (glow > 0.33) & (glow <= 0.55)] = R
rv[wav & (glow <= 0.33) & (dash > 0.75)] = Wh
rv[(ph < -0.75) & (dash < -0.3)] = K
img[river] = rv

L, d = layer()
# ---- the bridge: arches, snow, lamps, statues
by = 478
rect(100, by, W, by + 40, K)
for i, ax in enumerate(range(150, W + 60, 84)):
    d.pieslice([(ax - 30) * S, (by + 4) * S, (ax + 30) * S, (by + 74) * S], 180, 360, fill=(0, 0, 0, 0))
    d.arc([(ax - 31) * S, (by + 3) * S, (ax + 31) * S, (by + 75) * S], 180, 360, fill=B, width=S)
    px = ax + 42                                    # pier with cutwater
    poly([(px - 12, by + 16), (px + 12, by + 16), (px + 14, by + 60), (px - 14, by + 60)], K)
    poly([(px - 12, by + 30), (px, by + 22), (px + 12, by + 30), (px + 12, by + 33), (px, by + 25), (px - 12, by + 33)], Wh)
    for y in range(by + 36, by + 60, 5): line([(px - 10, y), (px + 10, y)], B, 0.34)
    # statue on the parapet above each pier
    sx = px
    rect(sx - 4, by - 9, sx + 4, by, K)
    poly([(sx - 3, by - 9), (sx - 4, by - 22), (sx - 1, by - 30), (sx + 2, by - 30), (sx + 4, by - 21), (sx + 3, by - 9)], K)
    circ(sx + 0.5, by - 33, 3, K)
    line([(sx + 3, by - 24), (sx + 9, by - 36)], K, 0.6)       # a staff or a cross
    if i % 2 == 0: line([(sx + 6, by - 33), (sx + 11, by - 31)], K, 0.6)
    d.arc([(sx - 6) * S, (by - 39) * S, (sx + 7) * S, (by - 27) * S], 200, 340, fill=Wh, width=S)   # snow on the shoulders
    # lamp
    lx = ax
    line([(lx, by), (lx, by - 20)], K, 0.7); rect(lx - 3, by - 28, lx + 3, by - 20, Y); rect(lx - 4, by - 30, lx + 4, by - 28, K)
    poly([(lx - 3, by - 30), (lx, by - 34), (lx + 3, by - 30)], K)
rect(100, by - 3, W, by, Wh)                         # snow on the parapet
for x in range(104, W, 7): rect(x, by + 3, x + 4, by + 5, B)
for x in range(101, W, 9): rect(x, by + 9, x + 6, by + 10, B)
# two early walkers on the bridge
for px_, c in ((236, R), (248, K)):
    poly([(px_ - 3, by - 3), (px_ - 4, by - 15), (px_ + 4, by - 15), (px_ + 3, by - 3)], c); circ(px_, by - 18, 2.6, K)
    rect(px_ - 3, by - 21.5, px_ + 3, by - 19.5, K)

# ---- near bank: snow, reeds, a bare tree, a moored boat
bank = [(0, H), (0, 560)]
for x in range(0, W + 1, 10): bank.append((x, 562 + 6 * math.sin(x / 47) + 3 * math.sin(x / 13)))
bank += [(W, H)]
poly(bank, Wh)
poly([(150, 556), (158, 566), (214, 566), (224, 554), (212, 558), (160, 558)], K)   # boat
line([(160, 558), (212, 558)], R, 1); line([(187, 558), (187, 530)], K, 0.6)
poly([(150, 554), (224, 552), (212, 557), (160, 557)], Wh)
def branch(x, y, a, ln, w, depth):
    x2, y2 = x + ln * math.cos(a), y - ln * math.sin(a)
    line([(x, y), (x2, y2)], K, w)
    if depth > 3 and w > 0.9:                         # snow on the upper side of thick limbs
        line([(x - 0.3, y - w / 2 - 0.3), (x2 - 0.3, y2 - w / 2 - 0.3)], Wh, 0.5)
    if depth == 0: return
    for k in range(random.choice((2, 2, 3))):
        branch(x2, y2, a + random.uniform(-0.75, 0.75), ln * random.uniform(0.62, 0.8), max(0.34, w * 0.62), depth - 1)
random.seed(26)
branch(372, 600, math.pi / 2 + 0.08, 62, 7, 7)
for x in range(4, 130, 3):                            # reeds
    h_ = random.randrange(8, 30); k = random.uniform(-4, 4)
    line([(x, 584), (x + k, 584 - h_)], K, 0.4)
    if random.random() < 0.3: d.ellipse([(x + k - 1) * S, (584 - h_ - 5) * S, (x + k + 1) * S, (584 - h_ + 1) * S], fill=K)
img = flatten(img, L)

# ---- the widening rings (dotted, native res) and the falcon
cx, cy = 92, 176
def ring(rx, ry, front, step):
    n = int(2 * math.pi * rx / step)
    for i in range(n):
        a = 2 * math.pi * i / n
        if (math.sin(a) > 0) != front: continue
        x, y = int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a)))
        if 0 <= x < W and 0 <= y < H:
            img[y, x] = Wh
            if rx > 100 and x + 1 < W: img[y, x + 1] = Wh
for rx in (22, 40, 62, 88, 118, 152, 190, 232):
    ring(rx, rx * 0.30, False, 3 if rx < 100 else 4)
    ring(rx, rx * 0.30, True, 3 if rx < 100 else 4)
L, d = layer()
fx, fy = cx + 152 * math.cos(-0.62), cy + 152 * 0.30 * math.sin(-0.62) - 1
poly([(fx - 30, fy - 9), (fx - 16, fy - 7), (fx - 5, fy - 1), (fx, fy - 4), (fx + 6, fy - 2), (fx + 18, fy - 10), (fx + 33, fy - 15),
      (fx + 24, fy - 6), (fx + 27, fy - 4), (fx + 16, fy), (fx + 8, fy + 4), (fx + 2, fy + 12), (fx - 2, fy + 5), (fx - 12, fy + 1), (fx - 24, fy - 3), (fx - 21, fy - 6)], K)
poly([(fx - 4, fy), (fx, fy - 3), (fx + 5, fy - 1), (fx + 1, fy + 8)], Wh)
for k in range(4): line([(fx - 1 + k * 0.3, fy + 1 + k * 1.6), (fx + 3 - k * 0.4, fy + 1 + k * 1.6)], K, 0.34)
poly([(fx - 1, fy - 4), (fx + 2, fy - 8), (fx + 5, fy - 5)], K); line([(fx + 2, fy - 8), (fx + 4, fy - 9.5)], Y, 0.6)
img = flatten(img, L)

text_native(img, (16, 590), "Ich lebe mein Leben in wachsenden Ringen", font("serif-i", 14), K, "ls")
save(img)

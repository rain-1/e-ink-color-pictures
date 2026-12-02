"""Night — Crayon Conté, vingt-deux heures. Before the dots, Seurat drew: black conté
dragged over rough Michallet paper so the tooth of the sheet did the halftone, forms made
of light rather than line. A quay in December under gas lamps, Orion coming up over the
bridge. The grain here is a simulated laid paper; the drawing is albedo × lamplight."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from seurat import *

S = 2
w, h = W * S, H * S
rng = np.random.default_rng(22)
A = Image.new('L', (w, h), 0); a = ImageDraw.Draw(A)       # albedo: how much lamplight a thing returns
E = Image.new('L', (w, h), 0); e = ImageDraw.Draw(E)       # emitted light
ST = Image.new('L', (w, h), 0); st = ImageDraw.Draw(ST)    # stars: emitted, but no halo
s = lambda *v: [x * S for x in v]
g = lambda v: int(v * 255)

HOR, DECK, WATER, QUAY = 338, 352, 398, 512
LX, LY = 130, 262                                          # the near lamp

# ---- far bank: roofs, chimneys, a few lit windows --------------------------------
x = 0
while x < W:
    ww = rng.uniform(14, 34); hh = rng.uniform(10, 30)
    a.rectangle(s(x, HOR - hh, x + ww, DECK + 6), fill=g(0.10))
    if rng.random() < 0.5:
        a.rectangle(s(x + 3, HOR - hh - 6, x + 7, HOR - hh), fill=g(0.10))
    for k in range(int(ww // 7)):
        if rng.random() < 0.3:
            wy = HOR - hh + 5 + int(rng.integers(0, 3)) * 6
            e.rectangle(s(x + 3 + k * 7, wy, x + 5.5 + k * 7, wy + 3.5), fill=230)
    x += ww
# a church tower with a clock
a.rectangle(s(292, HOR - 62, 308, DECK), fill=g(0.12)); a.polygon(s(290, HOR - 62, 300, HOR - 92, 310, HOR - 62), fill=g(0.12))
e.ellipse(s(296, HOR - 56, 304, HOR - 48), fill=235)

# ---- bridge -------------------------------------------------------------------------
a.rectangle(s(0, DECK, W, WATER + 4), fill=g(0.5))
a.rectangle(s(0, DECK - 5, W, DECK), fill=g(0.75))          # parapet, catching light
for k in range(100):
    a.line(s(k * 4, DECK - 5, k * 4, DECK), fill=g(0.3), width=1)
for i in range(4):
    px = 28 + i * 118
    a.chord(s(px + 10, DECK + 12, px + 108, WATER + 58), 180, 360, fill=0)
    for q in range(9):                                      # voussoirs
        an = math.pi + (q + 0.5) * math.pi / 9
        cx, cy, rx, ry = px + 59, (DECK + 12 + WATER + 58) / 2, 49, (WATER + 58 - DECK - 12) / 2
        a.line(s(cx + rx * math.cos(an), cy + ry * math.sin(an), cx + (rx + 6) * math.cos(an), cy + (ry + 6) * math.sin(an)), fill=g(0.2), width=2)
    a.polygon(s(px - 9, DECK + 4, px + 9, DECK + 4, px + 12, WATER + 6, px - 12, WATER + 6), fill=g(0.62))
    a.polygon(s(px - 12, WATER - 6, px + 12, WATER - 6, px, WATER + 14), fill=g(0.5))
blamps = [28 + i * 59 for i in range(7)]
for bx in blamps:
    a.line(s(bx, DECK - 5, bx, DECK - 24), fill=g(0.5), width=3)
    e.ellipse(s(bx - 3, DECK - 31, bx + 3, DECK - 24), fill=255)
    for q in range(16):                                     # reflections, broken by the current
        yy0 = WATER + 10 + q * 6.2 + rng.uniform(-1, 1)
        ln = (7 - q * 0.3) * rng.uniform(0.5, 1.2)
        e.line(s(bx - ln / 2 + rng.uniform(-2, 2), yy0, bx + ln / 2 + rng.uniform(-2, 2), yy0), fill=int(235 - q * 9), width=3)
# figures and a cab crossing
for fx in (88, 96, 214, 330):
    a.ellipse(s(fx - 2.5, DECK - 21, fx + 2.5, DECK - 16), fill=g(0.02)); a.polygon(s(fx - 3, DECK - 16, fx + 3, DECK - 16, fx + 4, DECK - 5, fx - 4, DECK - 5), fill=g(0.02))

# ---- river: faint ripples ------------------------------------------------------------
for k in range(90):
    rx, ry = rng.uniform(0, W), rng.uniform(WATER + 6, QUAY - 8)
    e.line(s(rx, ry, rx + rng.uniform(8, 26), ry), fill=int(rng.uniform(25, 60)), width=2)
# a moored barge, dark, with one lantern
a.polygon(s(232, 470, 392, 462, 386, 484, 240, 490), fill=g(0.3))
a.rectangle(s(300, 448, 350, 466), fill=g(0.4)); e.rectangle(s(310, 453, 318, 460), fill=240)
a.line(s(262, 470, 262, 432), fill=g(0.5), width=3); e.ellipse(s(259, 426, 265, 433), fill=255)
a.line(s(232, 470, 200, 514), fill=g(0.5), width=2)

# ---- quay: cobbles, balustrade --------------------------------------------------------
a.rectangle(s(0, QUAY, W, H), fill=g(0.8))
for r in range(16):                                          # fan-laid setts
    y0 = QUAY + 4 + r * r * 0.38 + r * 1.5
    step = 9 + r * 1.6
    for c in range(int(W / step) + 3):
        cx = c * step - (r % 2) * step / 2
        a.arc(s(cx - step / 2, y0 - step * 0.28, cx + step / 2, y0 + step * 0.28), 180, 360, fill=g(0.5), width=1)
a.rectangle(s(0, QUAY - 20, W, QUAY - 15), fill=g(0.85))     # rail
a.rectangle(s(0, QUAY - 3, W, QUAY + 2), fill=g(0.6))
for k in range(34):
    bx = 4 + k * 12
    a.ellipse(s(bx - 2.6, QUAY - 15, bx + 2.6, QUAY - 3), fill=g(0.7))
for bx in (60, 204, 348):
    a.rectangle(s(bx - 6, QUAY - 26, bx + 6, QUAY + 2), fill=g(0.8)); a.rectangle(s(bx - 8, QUAY - 29, bx + 8, QUAY - 25), fill=g(0.9))

# ---- bare tree, left: light on the lamp side of every limb -----------------------------
def limb(x, y, ang, ln, wd, depth=0):
    x2, y2 = x + math.cos(ang) * ln, y - math.sin(ang) * ln
    a.line(s(x + 1.2, y, x2 + 1.2, y2), fill=g(0.16), width=max(1, int(wd * S)))
    a.line(s(x - wd * 0.22, y, x2 - wd * 0.22, y2), fill=g(0.95), width=max(2, int(wd * S * 0.7)))
    if ln > 7:
        n = 2 if depth > 0 else 3
        for k in range(n):
            limb(x2, y2, ang + rng.uniform(0.2, 0.75) * (1 if k % 2 else -1) + rng.normal(0, 0.1), ln * rng.uniform(0.66, 0.8), wd * 0.68, depth + 1)
a.polygon(s(22, H, 58, H, 50, 300, 38, 300), fill=g(0.16))
a.polygon(s(40, H, 58, H, 50, 300, 46, 300), fill=g(0.9))
for k in range(26):                                          # bark
    by = 310 + k * 11
    a.line(s(41 + (k % 3) * 4, by, 43 + (k % 3) * 4, by + 9), fill=g(0.3), width=2)
limb(44, 305, math.pi / 2 + 0.1, 62, 9)
limb(46, 420, 0.9, 50, 5, 1)
limb(40, 380, 2.3, 34, 4, 1)

# ---- the lamp ---------------------------------------------------------------------------
a.line(s(LX, 566, LX, LY + 14), fill=g(0.45), width=7)
a.polygon(s(LX - 9, 566, LX + 9, 566, LX + 5, 540, LX - 5, 540), fill=g(0.45))
a.ellipse(s(LX - 6, 470, LX + 6, 478), fill=g(0.5)); a.ellipse(s(LX - 6, 330, LX + 6, 338), fill=g(0.5))
a.line(s(LX - 22, LY + 34, LX + 22, LY + 34), fill=g(0.45), width=5)
e.polygon(s(LX - 9, LY + 14, LX + 9, LY + 14, LX + 13, LY - 12, LX - 13, LY - 12), fill=255)
a.polygon(s(LX - 15, LY - 12, LX + 15, LY - 12, LX, LY - 26), fill=g(0.02))
a.line(s(LX, LY - 26, LX, LY - 34), fill=g(0.3), width=4)

# ---- the walker, hat and umbrella, and the shadow thrown away from the lamp ---------------
FX, FY = 196, 568
a.polygon(s(FX - 4, FY + 2, FX + 10, FY - 3, FX + 190, FY + 22, FX + 190, FY + 44), fill=g(0.10))   # shadow
a.polygon(s(LX + 8, 568, LX + 12, 562, 400, 590, 400, 598), fill=g(0.3))                             # post shadow
fig = [(FX - 9, FY), (FX - 12, FY - 48), (FX - 10, FY - 74), (FX - 5, FY - 80), (FX + 6, FY - 80), (FX + 11, FY - 72), (FX + 13, FY - 40), (FX + 10, FY)]
a.polygon(s(*[c for p in fig for c in p]), fill=g(0.03))
a.ellipse(s(FX - 6, FY - 93, FX + 6, FY - 80), fill=g(0.03))
a.rectangle(s(FX - 7, FY - 110, FX + 7, FY - 92), fill=g(0.03)); a.ellipse(s(FX - 11, FY - 95, FX + 11, FY - 90), fill=g(0.03))
a.line(s(FX + 11, FY - 62, FX + 20, FY - 40, FX + 22, FY), fill=g(0.03), width=4)                    # furled umbrella as a cane
a.line(s(FX - 12, FY - 48, FX - 10.5, FY - 74, FX - 6, FY - 80), fill=g(1.0), width=3)               # rim light, lamp side
a.line(s(FX - 7.5, FY - 110, FX - 7.5, FY - 94), fill=g(1.0), width=3); a.line(s(FX - 9.5, FY, FX - 12, FY - 46), fill=g(0.85), width=2)
# a dog on a lead, because he would have one
DXg = FX - 34
a.ellipse(s(DXg - 12, FY - 16, DXg + 10, FY - 6), fill=g(0.03)); a.ellipse(s(DXg - 19, FY - 22, DXg - 9, FY - 13), fill=g(0.03))
for lx in (-9, -5, 5, 8):
    a.line(s(DXg + lx, FY - 8, DXg + lx, FY + 1), fill=g(0.03), width=3)
a.line(s(DXg + 9, FY - 14, DXg + 15, FY - 22), fill=g(0.03), width=3)
a.line(s(DXg - 12, FY - 19, FX - 10, FY - 50), fill=g(0.5), width=1)
a.line(s(DXg - 19, FY - 20, DXg - 10, FY - 22), fill=g(0.9), width=2)

# ---- stars: Orion rising over the bridge, Aldebaran and the Pleiades above, Sirius low ------
def star(x, y, mag):
    r = {0: 2.6, 1: 2.0, 2: 1.5, 3: 1.0}[mag]
    st.ellipse(s(x - r, y - r, x + r, y + r), fill=255)
OC, OS, OR = (262, 178), 1.55, math.radians(-28)
ORI = [(-28, -45, 0), (24, -48, 1), (-11, -3, 1), (0, 0, 1), (11, 3, 1), (-22, 48, 1), (30, 44, 0), (2, 16, 3), (3, 22, 2), (4, 28, 3), (-3, -62, 2)]
orion = []
for (ox, oy, m) in ORI:
    px = OC[0] + (ox * math.cos(OR) - oy * math.sin(OR)) * OS; py = OC[1] + (ox * math.sin(OR) + oy * math.cos(OR)) * OS
    orion.append((px, py)); star(px, py, m)
star(318, 86, 0)                                              # Aldebaran
for (ox, oy) in [(0, 0), (6, -3), (11, 2), (4, 6), (-5, 5), (9, -8), (15, -4)]:
    star(352 + ox * 0.9, 40 + oy * 0.9, 2)
star(196, 318, 0)                                             # Sirius, just up
for k in range(120):
    x_, y_ = rng.uniform(16, W - 16), rng.uniform(16, HOR - 30)
    star(x_, y_, 3 if rng.random() < 0.85 else 2)

# ---- light ---------------------------------------------------------------------------------
Aa = np.asarray(A.filter(ImageFilter.GaussianBlur(0.8)).resize((W, H), Image.LANCZOS), float) / 255
Ea = np.asarray(E.resize((W, H), Image.LANCZOS), float) / 255
Sa = np.asarray(ST.resize((W, H), Image.LANCZOS), float) / 255
halo = np.asarray(E.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.LANCZOS), float) / 255
yy, xx = np.mgrid[0:H, 0:W].astype(float)
dl = np.hypot(xx - LX, yy - LY)
near = 1.0 * np.exp(-(dl / 70) ** 2) + 0.45 * np.exp(-(dl / 190) ** 2)
pool = 1.1 * np.exp(-((xx - LX - 10) / 150) ** 2 - ((yy - 566) / 46) ** 2)
light = 0.07 + np.where(yy >= QUAY, pool + near * 0.25, near)
for bx in blamps:
    light += 0.9 * np.exp(-(np.hypot(xx - bx, yy - (DECK - 27)) / 22) ** 2)
skyglow = np.where(yy < HOR, 0.035 + 0.13 * np.exp(-((HOR - yy) / 80)), 0)
air = 0.55 * np.exp(-(dl / 34) ** 2)                          # the lamp lights the air round itself
light = np.where((xx < 125) & (yy < QUAY), light * 1.9, light)   # the tree stands close to the lamp
tone = Aa * light + Ea + halo * 1.6 + skyglow * (Aa < 0.02) + air
tone = np.clip((tone - 0.05) / 0.6, 0, 1)
tone = np.maximum(tone, np.clip(Sa * 3, 0, 1))
# first snow of December, visible only where the lamp finds it
snow = (rng.random((H, W)) < 0.03 * np.exp(-(dl / 120) ** 2))
tone = np.where(snow & (dl > 16), 1.0, tone)

# ---- the paper: laid lines and tooth -----------------------------------------------------------
nz = Image.fromarray((rng.random((H, W)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
nz = np.asarray(nz, float)
nz += 9 * np.sin(yy * 2 * math.pi / 3.2) + 5 * np.sin(xx * 2 * math.pi / 37)
rank = nz.ravel().argsort().argsort().reshape(H, W) / (H * W)   # tooth as a uniform threshold field
white = tone ** 0.85 > rank * 0.97 + 0.015

out = np.zeros((H, W), int)
out[white] = IDX['w']
# colour is only where the light has one: gas is yellow, the sky's own glow is blue
gas = np.clip(halo * 5 + near * 0.9 * (yy < QUAY) + np.where(yy >= QUAY, pool * 0.55, 0), 0, 1)
gas_core = Ea > 0.7
r2 = rng.random((H, W))
out[white & (r2 < gas * 0.8) & ~gas_core] = IDX['y']
out[white & (yy < HOR) & (Aa < 0.02) & (Ea < 0.3) & (gas < 0.25)] = IDX['b']
out[white & (yy > WATER) & (yy < QUAY - 22) & (Ea < 0.3) & (gas < 0.2)] = IDX['b']
white |= Sa > 0.3
out[Sa > 0.3] = IDX['w']
for (px, py), c in [(orion[0], 'r'), ((318, 86), 'y')]:        # Betelgeuse, Aldebaran
    m = (np.hypot(xx - px, yy - py) < 3.2) & white
    out[m] = IDX[c]
# the day's dotted border, here as a string of lamps round the sheet
out[(xx < 12) | (xx >= W - 12) | (yy < 12) | (yy >= H - 12)] = IDX['k']
im = idx_to_rgb(out); dr = ImageDraw.Draw(im)
k = 0
def bead(x, y):
    global k
    c = P['y'] if k % 3 else P['b']
    dr.rectangle([x - 1, y - 1, x + 1, y + 1], fill=c); k += 1
for x in range(9, W - 6, 7): bead(x, 6); bead(x, H - 7)
for y in range(13, H - 10, 7): bead(6, y); bead(W - 7, y)
save(im)

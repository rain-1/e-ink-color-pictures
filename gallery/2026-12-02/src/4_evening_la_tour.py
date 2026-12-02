"""Evening — La Tour, dix-huit heures. Seurat painted the Eiffel Tower in 1889 before it
was finished, in dots, because iron lattice against sky is already half air. Here the
sky is long divisionist strokes wheeling round a sinking sun; the tower is drawn rivet
by rivet and its top still holds the daylight the city has lost. Red in charge."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from seurat import *

S = 2
w, h = W * S, H * S
rng = np.random.default_rng(1889)
yy, xx = np.mgrid[0:h, 0:w].astype(float)
HOR = 470 * S
SX, SY = 78 * S, 458 * S

def grad(t, stops):
    out = np.zeros(t.shape + (3,))
    for (t0, c0), (t1, c1) in zip(stops[:-1], stops[1:]):
        m = (t >= t0) & (t <= t1)
        f = ((t - t0) / (t1 - t0))[m][:, None]
        out[m] = np.array(c0) * (1 - f) + np.array(c1) * f
    return out

SKYSTOPS = [(0, (14, 40, 150)), (0.28, (40, 50, 170)), (0.46, (140, 45, 150)), (0.66, (228, 35, 45)),
            (0.82, (245, 130, 25)), (1.0, (252, 220, 60))]
t = np.clip(yy / HOR, 0, 1)
# the sun bends the bands of colour towards itself
rs = np.hypot(xx - SX, yy - SY)
t2 = np.clip(t + 0.13 * np.exp(-(rs / 380) ** 2) - 0.02, 0, 1)
sky = grad(t2, SKYSTOPS)
img = Image.fromarray(sky.astype(np.uint8)); d = ImageDraw.Draw(img)

# clouds: violet bars, burning underneath
cl = Image.new('RGBA', (w, h), (0, 0, 0, 0)); cd = ImageDraw.Draw(cl)
for (cx, cy, cw, ch) in [(600, 560, 300, 20), (240, 470, 280, 18), (640, 380, 260, 20), (150, 300, 240, 16),
                         (560, 230, 220, 14), (330, 690, 320, 16), (700, 730, 200, 12), (120, 640, 150, 12)]:
    for k in range(10):
        ox = rng.normal(0, cw / 3.2); rw = cw * rng.uniform(0.2, 0.45); rh = ch * rng.uniform(0.5, 1.0)
        cd.ellipse([cx + ox - rw, cy - rh - 6, cx + ox + rw, cy + rh - 6], fill=(45, 35, 130, 240))
    for k in range(10):
        ox = rng.normal(0, cw / 3.2); rw = cw * rng.uniform(0.2, 0.45); rh = ch * rng.uniform(0.3, 0.6)
        cd.ellipse([cx + ox - rw, cy - rh + 8, cx + ox + rw, cy + rh + 8], fill=(255, 205, 50, 245))
clb = cl.filter(ImageFilter.GaussianBlur(4)); img.paste(clb, (0, 0), clb); d = ImageDraw.Draw(img)
d.ellipse([SX - 50, SY - 50, SX + 50, SY + 50], fill=(255, 255, 235))
d.ellipse([SX - 64, SY - 64, SX + 64, SY + 64], outline=(235, 60, 30), width=10)
# first stars
for (sx_, sy_) in [(120, 70), (640, 110), (310, 150), (700, 250), (520, 60), (60, 200), (230, 60)]:
    d.ellipse([sx_ - 4, sy_ - 4, sx_ + 4, sy_ + 4], fill=(255, 255, 255))

# ---- river (reflecting the sky upside down) ---------------------------------
BANK = 516 * S
a = np.asarray(img, float).copy()
tr = np.clip((yy - BANK) / (h - BANK), 0, 1)
riv = grad(np.clip(1.0 - tr * 0.62, 0, 1), SKYSTOPS)
rip = 0.5 + 0.5 * np.sin(yy * 0.9 + 2.0 * np.sin(xx * 0.02 + yy * 0.05))
riv = riv * (0.72 + 0.28 * rip[..., None])
sunpath = np.exp(-((xx - SX) / np.maximum(50 + (yy - BANK) * 0.5, 20)) ** 2) * (0.4 + 0.6 * rip)
riv = riv * (1 - sunpath[..., None]) + np.array([255, 240, 120]) * sunpath[..., None]
m = yy >= BANK
a[m] = riv[m]
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)

DARK, MID, ZINC, LIT = (12, 16, 60), (30, 35, 110), (60, 60, 150), (255, 215, 60)

# ---- far skyline --------------------------------------------------------------
pts = [(0, BANK)]
x = 0
while x < w:
    hh = rng.uniform(14, 40); ww = rng.uniform(22, 60)
    pts += [(x, HOR - hh), (x + ww, HOR - hh)]; x += ww
pts += [(w, BANK)]
d.polygon(pts, fill=(80, 45, 140))
# the dome of the Invalides, gilded
DX, q = 430, 0.62
d.rectangle([DX - 46 * q, HOR - 52 * q, DX + 46 * q, HOR + 10], fill=(45, 35, 120))
d.rectangle([DX - 30 * q, HOR - 78 * q, DX + 30 * q, HOR - 52 * q], fill=(45, 35, 120))
d.pieslice([DX - 30 * q, HOR - 124 * q, DX + 30 * q, HOR - 34 * q], 180, 360, fill=(35, 60, 170))
for k in (-18, -6, 6, 18):
    d.line([DX + k * q, HOR - 78 * q, DX + k * 0.2 * q, HOR - 122 * q], fill=(255, 215, 60), width=3)
d.rectangle([DX - 5, HOR - 142 * q, DX + 5, HOR - 122 * q], fill=(35, 60, 170)); d.line([DX, HOR - 142 * q, DX, HOR - 168 * q], fill=(35, 60, 170), width=4)

# ---- Haussmann blocks, left and right ------------------------------------------
def block(x0, x1, top, floors=5, base=BANK):
    d.rectangle([x0, top, x1, base], fill=DARK)
    # mansard
    d.polygon([(x0, top), (x0 + 10, top - 40), (x1 - 10, top - 40), (x1, top)], fill=MID)
    d.line([x0 + 10, top - 40, x1 - 10, top - 40], fill=(245, 130, 40), width=4)
    d.line([x0, top, x1, top], fill=ZINC, width=4)
    n = max(2, int((x1 - x0) / 34))
    for i in range(n):
        cx = x0 + (i + 0.5) * (x1 - x0) / n
        lit = rng.random() < 0.45
        d.rectangle([cx - 8, top - 30, cx + 8, top - 6], fill=LIT if lit else DARK)      # dormer
        d.polygon([(cx - 11, top - 30), (cx, top - 39), (cx + 11, top - 30)], fill=ZINC)
        for f in range(floors):
            wy = top + 14 + f * 34
            if wy + 22 > base: break
            lit = rng.random() < 0.38
            d.rectangle([cx - 7, wy, cx + 7, wy + 22], fill=LIT if lit else ZINC)
            d.line([cx, wy, cx, wy + 22], fill=DARK, width=2)
            d.line([cx - 11, wy + 24, cx + 11, wy + 24], fill=(90, 80, 170), width=3)   # balcony
    # chimney stacks with pots
    for i in range(max(1, n // 2)):
        cx = x0 + 24 + i * (x1 - x0 - 40) / max(1, n // 2)
        d.rectangle([cx, top - 70, cx + 34, top - 40], fill=DARK)
        for p in range(4):
            d.rectangle([cx + 2 + p * 8, top - 84, cx + 7 + p * 8, top - 70], fill=(215, 70, 40))
        # a thread of smoke
        for q in range(8):
            d.ellipse([cx + 10 + q * 7, top - 96 - q * 11, cx + 22 + q * 8, top - 86 - q * 11], fill=(95, 70, 160))

block(-10, 150, 880, 4); block(120, 232, 930, 3)
block(640, 820, 800, 6); block(560, 668, 900, 4)

# bare December trees along the quay
def twig(x, y, ang, ln, wd):
    x2, y2 = x + math.cos(ang) * ln, y - math.sin(ang) * ln
    d.line([x, y, x2, y2], fill=DARK, width=max(2, int(wd)))
    if ln > 9:
        twig(x2, y2, ang + rng.uniform(0.25, 0.6), ln * 0.72, wd * 0.7)
        twig(x2, y2, ang - rng.uniform(0.25, 0.6), ln * 0.72, wd * 0.7)
for tx in list(range(250, 330, 36)) + list(range(480, 570, 36)):
    twig(tx, BANK + 4, math.pi / 2 + rng.normal(0, 0.08), 26, 5)
d.rectangle([0, BANK - 4, w, BANK + 8], fill=DARK)

# ---- the tower's reflection, broken by the current -------------------------------
TCX = 215 * S
for k in range(40):
    y0 = BANK + 12 + k * 4.2
    wob = math.sin(k * 0.8) * 9
    ww = 86 * math.exp(-k * 0.055) + 6
    if k % 3 != 2:
        d.line([TCX + wob - ww, y0, TCX + wob - ww * 0.35, y0], fill=DARK, width=3)
        d.line([TCX + wob + ww * 0.35, y0, TCX + wob + ww, y0], fill=DARK, width=3)

# ---- bridge with lamps ------------------------------------------------------------
BY = 548 * S
d.rectangle([0, BY - 12, w, BY + 6], fill=DARK)
d.line([0, BY - 12, w, BY - 12], fill=(245, 130, 40), width=3)
for i in range(6):
    px = -40 + i * 176
    d.rectangle([px - 12, BY, px + 12, BY + 60], fill=DARK)
    d.polygon([(px - 20, BY + 60), (px + 20, BY + 60), (px, BY + 78)], fill=DARK)
    d.chord([px + 12, BY - 34, px + 164, BY + 86], 180, 360, fill=None, outline=DARK, width=8)
    # spandrel fill
    d.polygon([(px + 12, BY), (px + 12, BY + 26), (px + 40, BY + 2)], fill=DARK); d.polygon([(px + 164, BY), (px + 164, BY + 26), (px + 136, BY + 2)], fill=DARK)
for i in range(11):
    lx = 30 + i * 76
    d.line([lx, BY - 12, lx, BY - 40], fill=DARK, width=4)
    d.ellipse([lx - 9, BY - 56, lx + 9, BY - 38], fill=(255, 245, 150))
    d.ellipse([lx - 14, BY - 61, lx + 14, BY - 33], outline=(255, 215, 60), width=3)
    for q in range(9):                                                                 # reflections
        d.line([lx - 5 + (q % 2) * 3, BY + 70 + q * 9, lx + 6 - (q % 2) * 3, BY + 70 + q * 9], fill=(255, 235, 110), width=3)
# figures crossing the bridge, a carriage
for fx in (130, 148, 420, 590, 604, 690):
    d.ellipse([fx - 4, BY - 36, fx + 4, BY - 28], fill=DARK); d.polygon([(fx - 5, BY - 28), (fx + 5, BY - 28), (fx + 6, BY - 12), (fx - 6, BY - 12)], fill=DARK)
d.rectangle([250, BY - 36, 290, BY - 18], fill=DARK); d.ellipse([252, BY - 24, 268, BY - 8], outline=DARK, width=4); d.ellipse([274, BY - 24, 290, BY - 8], outline=DARK, width=4)
d.polygon([(292, BY - 30), (326, BY - 34), (330, BY - 14), (320, BY - 14), (316, BY - 24), (296, BY - 22)], fill=DARK)

# a barge, near, with a lantern
d.polygon([(420, 1150), (780, 1138), (760, 1172), (440, 1176)], fill=DARK)
d.rectangle([600, 1110, 700, 1142], fill=MID); d.rectangle([615, 1118, 635, 1134], fill=LIT); d.rectangle([660, 1118, 680, 1134], fill=LIT)
d.line([480, 1150, 480, 1090], fill=DARK, width=4); d.ellipse([472, 1078, 488, 1094], fill=(255, 245, 150))
d.rectangle([704, 1090, 714, 1112], fill=DARK)

# ---- strokes -----------------------------------------------------------------------
T = to_target(img, blur=0.9)
mean = T.mean(-1, keepdims=True)
T = np.clip(mean + (T - mean) * 1.3, 0, 255)
T, band = complement_border(T, width=13, darken=0.9)
sx1, sy1, bank1 = SX / S, SY / S, BANK / S

def flow(x, y):
    if x < 13 or x > W - 13:
        return math.pi / 2
    if y < bank1 - 40:
        dx, dy = x - sx1, y - sy1
        return math.atan2(dy, dx) + math.pi / 2          # wheel round the sun
    return 0.0

# long strokes for the sky; short dabs where there is drawing to keep
dark = Image.fromarray(((T.sum(-1) < 300) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))
yy1 = np.mgrid[0:H, 0:W][0]
fine = ((np.asarray(dark) > 0) & (yy1 > 380)) | (yy1 >= bank1 - 6) | band
out = stipple(T, spacing=2.0, length=4.2, width=2, flow=flow, seed=4, fleck=0.02, jitter=0.35, mask=~fine, ground='r')
out = stipple(T, spacing=1.7, length=2.2, width=2, flow=flow, seed=5, fleck=0.01, jitter=0.25, mask=fine, img=out, damp=0.8)

# ---- the tower: drawn in iron, coloured dot by dot -------------------------------------
M = 3
mk = Image.new('L', (W * M, H * M), 0); md = ImageDraw.Draw(mk)
CXT, BASE, TOP = 215, 520, 44
hw = lambda t: 100 * math.exp(-3.3 * t)
ty = lambda t: BASE - (BASE - TOP) * t
def gap(t):
    if t <= 0.19: return 0.58
    if t <= 0.38: return 0.58 - (t - 0.19) / 0.19 * 0.14
    return max(0.0, 0.44 * (1 - (t - 0.38) / 0.17))
def ln(x0, y0, x1, y1, wd=1.5): md.line([x0 * M, y0 * M, x1 * M, y1 * M], fill=255, width=int(round(wd * M)))
ts = np.linspace(0, 1, 160)
for sgn in (-1, 1):
    for t0, t1 in zip(ts[:-1], ts[1:]):
        ln(CXT + sgn * hw(t0), ty(t0), CXT + sgn * hw(t1), ty(t1), 2.2)
        if t1 <= 0.55:
            ln(CXT + sgn * hw(t0) * gap(t0), ty(t0), CXT + sgn * hw(t1) * gap(t1), ty(t1), 2.0)
    t0 = 0.0
    while t0 < 0.55:                                     # lattice in each leg
        lw = hw(t0) * (1 - gap(t0))
        t1 = min(0.55, t0 + max(0.014, lw * 0.9 / (BASE - TOP)))
        xo0, xi0 = CXT + sgn * hw(t0), CXT + sgn * hw(t0) * gap(t0)
        xo1, xi1 = CXT + sgn * hw(t1), CXT + sgn * hw(t1) * gap(t1)
        ln(xo0, ty(t0), xi1, ty(t1), 1.3); ln(xi0, ty(t0), xo1, ty(t1), 1.3); ln(xo1, ty(t1), xi1, ty(t1), 1.5)
        t0 = t1
t0 = 0.55
while t0 < 0.9:                                          # the single shaft
    t1 = min(0.9, t0 + max(0.02, 2 * hw(t0) * 0.9 / (BASE - TOP)))
    ln(CXT - hw(t0), ty(t0), CXT + hw(t1), ty(t1), 1.3); ln(CXT + hw(t0), ty(t0), CXT - hw(t1), ty(t1), 1.3)
    ln(CXT - hw(t1), ty(t1), CXT + hw(t1), ty(t1), 1.4)
    t0 = t1
# platforms with balustrades and little arcades
def platform(t, th, extra, comb=True):
    y0 = ty(t); x0, x1 = CXT - hw(t) - extra, CXT + hw(t) + extra
    md.rectangle([x0 * M, (y0 - th / 2) * M, x1 * M, (y0 + th / 2) * M], fill=255)
    if comb:
        x = x0
        while x <= x1:
            ln(x, y0 - th / 2 - 4, x, y0 - th / 2, 1.0); x += 3
        ln(x0, y0 - th / 2 - 4.5, x1, y0 - th / 2 - 4.5, 1.2)
        x = x0 + 3
        while x <= x1 - 3:                               # arcade under the deck
            md.arc([(x - 3) * M, (y0 + th / 2 - 1) * M, (x + 3) * M, (y0 + th / 2 + 7) * M], 0, 180, fill=255, width=M)
            x += 6
platform(0.19, 9, 5); platform(0.38, 7, 4); platform(0.9, 5, 5, comb=False)
# the great arch between the legs
ax0 = hw(0.0) * gap(0.0)
for k, wd in ((0, 2.0), (7, 1.4)):
    md.arc([(CXT - ax0 + k) * M, (ty(0.165) + k) * M, (CXT + ax0 - k) * M, (2 * BASE - ty(0.165) - k) * M], 180, 360, fill=255, width=int(wd * M))
for k in range(1, 24):
    a = math.pi + k * math.pi / 24
    rx0, ry0 = ax0, BASE - ty(0.165)
    ln(CXT + rx0 * math.cos(a), BASE + ry0 * math.sin(a), CXT + (rx0 - 7) * math.cos(a), BASE + (ry0 - 7) * math.sin(a), 1.0)
# feet
for sgn in (-1, 1):
    xo, xi = CXT + sgn * hw(0), CXT + sgn * hw(0) * gap(0)
    md.rectangle([min(xo, xi) * M - 6, (BASE - 2) * M, max(xo, xi) * M + 6, (BASE + 5) * M], fill=255)
# summit: cabin, cupola, lantern, flag
md.rectangle([(CXT - 8) * M, (ty(0.9) - 12) * M, (CXT + 8) * M, ty(0.9) * M], fill=255)
md.polygon([((CXT - 6) * M, (ty(0.9) - 12) * M), ((CXT + 6) * M, (ty(0.9) - 12) * M), ((CXT + 2.5) * M, (TOP - 4) * M), ((CXT - 2.5) * M, (TOP - 4) * M)], fill=255)
md.ellipse([(CXT - 4) * M, (TOP - 10) * M, (CXT + 4) * M, (TOP - 2) * M], fill=255)
ln(CXT, TOP - 10, CXT, 19, 1.3)
md.polygon([(CXT * M, 19 * M), ((CXT + 13) * M, 22 * M), (CXT * M, 26 * M)], fill=255)
mask = np.asarray(mk.resize((W, H), Image.BOX), float) / 255 > 0.36

yyT, xxT = np.mgrid[0:H, 0:W].astype(float)
tt = np.clip((BASE - yyT) / (BASE - TOP), 0, 1.05)
noise = rng.random((H, W))
o = np.asarray(out).copy()
# below: iron in shadow (black, a third blue). Above ~0.55: the last sun (yellow, flecked red and white)
lit = np.clip((tt - 0.5) / 0.2, 0, 1)
dark_col = np.where(noise[..., None] < 0.3, np.array(P['b']), np.array(P['k']))
mid_col = np.where(noise[..., None] < 0.55, np.array(P['r']), np.array(P['k']))
top_col = np.where(noise[..., None] < 0.16, np.array(P['r']), np.where(noise[..., None] > 0.86, np.array(P['w']), np.array(P['y'])))
n2 = rng.random((H, W))
col = np.where((n2 < lit)[..., None], top_col, np.where((n2 < lit * 2.2)[..., None], mid_col, dark_col))
# sunward (left) edges of the dark iron catch a red-gold rim
left_edge = mask & ~np.roll(mask, 1, axis=1) & (tt < 0.55)
col[left_edge] = np.where(noise[left_edge][:, None] < 0.5, np.array(P['y']), np.array(P['r']))
# the tricolour
flag = mask & (yyT < 27) & (xxT > CXT + 1)
col[flag] = np.where((xxT[flag] < CXT + 5)[:, None], np.array(P['b']), np.where((xxT[flag] < CXT + 9)[:, None], np.array(P['w']), np.array(P['r'])))
mask &= ~band
o[mask] = col[mask]
save(Image.fromarray(o.astype(np.uint8)))

"""Afternoon — 'Der Panther' (Rilke, Jardin des Plantes, 1902). The jungle is the image
that goes in through the pupil; the bars are what the eye actually has.
Vector art is drawn as fill-ids on a 3x index layer, majority-reduced, then each id is
mapped to a flat colour or a two-colour checker/Bayer screen at native resolution."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from common import *

random.seed(1902)
# fill ids
_K, _W, _R, _Y, _B, _G, DKG, LIME, DEEP, SHEEN, ORNG, TEAL, PALE, NAVY = range(1, 15)
FILL = {_K: (K, K, 0), _W: (Wh, Wh, 0), _R: (R, R, 0), _Y: (Y, Y, 0), _B: (B, B, 0), _G: (G, G, 0),
        DKG: (G, K, .5), LIME: (G, Y, .5), DEEP: (G, K, .75), SHEEN: (K, B, .5), ORNG: (Y, R, .5),
        TEAL: (G, B, .5), PALE: (Y, Wh, .5), NAVY: (K, B, .25)}
NID = 15

I = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(I)
def poly(pts, fill, outline=None, w=1):
    if fill is not None: d.polygon(P(*pts), fill=fill)
    if outline: d.line(P(*pts, pts[0]), fill=outline, width=max(1, int(round(w * S))), joint="curve")
def rect(x0, y0, x1, y1, fill): d.rectangle([x0 * S, y0 * S, x1 * S - 1, y1 * S - 1], fill=fill)
def circ(cx, cy, r, fill): d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill)
def line(pts, fill, w=1):
    d.line(P(*pts), fill=fill, width=max(1, int(round(w * S))), joint="curve")
    if w >= 2:
        for x, y in (pts[0], pts[-1]): circ(x, y, w / 2, fill)
def ell(cx, cy, rx, ry, rot=0, n=40):
    c, s = math.cos(rot), math.sin(rot)
    return [(cx + rx * math.cos(a) * c - ry * math.sin(a) * s, cy + rx * math.cos(a) * s + ry * math.sin(a) * c)
            for a in (2 * math.pi * i / n for i in range(n))]
def curve(x, y, a, ln, bend, n=14):
    """points along a bending stem; returns [(x,y,angle)]"""
    out = []
    for i in range(n + 1):
        out.append((x, y, a)); x += ln / n * math.cos(a); y += ln / n * math.sin(a); a += bend / n
    return out

# ---- sky and sun
rect(0, 0, W, H, _Y)
for i in range(12):                                    # heat haze banding down to the treeline
    rect(0, 150 + i * 14, W, 150 + i * 14 + 2 + i, PALE)
circ(286, 92, 41, _K); circ(286, 92, 40, _R); circ(286, 92, 31, ORNG); circ(286, 92, 21, _W)
for k in range(24):
    a = k * math.pi / 12
    line([(286 + 46 * math.cos(a), 92 + 46 * math.sin(a)), (286 + (54 + 6 * (k % 2)) * math.cos(a), 92 + (54 + 6 * (k % 2)) * math.sin(a))], _R, 1)

# ---- plants
def blade(spine, width, fill, rib=None, edge=_K, veins=0, vein=None, ew=0.6):
    n = len(spine) - 1
    left, right = [], []
    for i, (x, y, a) in enumerate(spine):
        u = i / n; w_ = width * math.sin(math.pi * min(1, u * 0.92 + 0.08)) ** 0.7
        left.append((x + w_ * math.cos(a - math.pi / 2), y + w_ * math.sin(a - math.pi / 2)))
        right.append((x + w_ * math.cos(a + math.pi / 2), y + w_ * math.sin(a + math.pi / 2)))
    poly(left + right[::-1], fill, edge, ew)
    if veins:
        for i in range(1, n, max(1, n // veins)):
            x, y, a = spine[i]
            for pt in (left[i], right[i]):
                line([(x, y), ((pt[0] * 0.92 + x * 0.08) + 3 * math.cos(a), (pt[1] * 0.92 + y * 0.08) + 3 * math.sin(a))], vein or edge, 0.34)
    if rib: line([(x, y) for x, y, _ in spine], rib, 0.8)

def banana(x, y, a, ln, fill, vein=_K, rib=_Y):
    sp = curve(x, y, a, ln, random.uniform(-0.9, 0.9), 16)
    blade(sp, ln * 0.2, fill, rib, _K, 12, vein)
def fan(x, y, a, r, fill, n=11, spread=2.4):
    for k in range(n):
        aa = a + (k - (n - 1) / 2) * spread / n
        sp = curve(x, y, aa, r * (1 - 0.25 * abs(k - (n - 1) / 2) / n * 2), random.uniform(-0.2, 0.2), 8)
        blade(sp, r * 0.07, fill, None, _K, 0, ew=0.5)
    circ(x, y, 2.5, _K)
def frond(x, y, a, ln, fill, bend):
    sp = curve(x, y, a, ln, bend, 22)
    for i in range(2, 22):
        px, py, pa = sp[i]; u = i / 22
        l2 = ln * 0.3 * math.sin(math.pi * (u * 0.8 + 0.15))
        for sg in (-1, 1):
            s2 = curve(px, py, pa + sg * 1.05, l2, sg * 0.5, 5)
            blade(s2, 2.3, fill, None, _K, 0, ew=0.34)
    line([(x_, y_) for x_, y_, _ in sp], _K, 0.9)
def spike(x, y, a, ln, fill, stripe):
    sp = curve(x, y, a, ln, random.uniform(-0.35, 0.35), 10)
    blade(sp, ln * 0.065 + 3, fill, stripe, _K, 0)
def flower(x, y, r, petal, heart, n=6):
    rot = random.random()
    for k in range(n):
        a = rot + 2 * math.pi * k / n
        poly(ell(x + r * 0.55 * math.cos(a), y + r * 0.55 * math.sin(a), r * 0.55, r * 0.3, a), petal, _K, 0.5)
    circ(x, y, r * 0.3, _K); circ(x, y, r * 0.3 - 0.8, heart)
    for k in range(5): circ(x + r * 0.14 * math.cos(k * 1.26), y + r * 0.14 * math.sin(k * 1.26), 0.5, _K)
def trumpet(x, y, a, ln, c):                           # hanging bell flower
    sp = curve(x, y, a, ln, 0.3, 6); ex, ey, ea = sp[-1]
    line([(px, py) for px, py, _ in sp], _K, 0.6)
    poly([(ex, ey), (ex + 9 * math.cos(ea - 0.5), ey + 9 * math.sin(ea - 0.5)), (ex + 13 * math.cos(ea - 0.25), ey + 13 * math.sin(ea - 0.25)),
          (ex + 10 * math.cos(ea), ey + 10 * math.sin(ea)), (ex + 13 * math.cos(ea + 0.25), ey + 13 * math.sin(ea + 0.25)), (ex + 9 * math.cos(ea + 0.5), ey + 9 * math.sin(ea + 0.5))], c, _K, 0.5)

UP = -math.pi / 2
# far trees: dark crowns against the sky
for tx in (30, 96, 172, 236, 330, 386):
    h = random.uniform(250, 330)
    line([(tx, 520), (tx + random.uniform(-10, 10), 520 - h)], _K, random.uniform(4, 7))
    top = 520 - h
    for _ in range(26):
        a = random.uniform(0, 2 * math.pi); r = random.uniform(0, 44)
        cx, cy = tx + r * math.cos(a) * 1.15, top + r * math.sin(a) * 0.8
        poly(ell(cx, cy, random.uniform(10, 17), random.uniform(5, 8), random.uniform(-0.6, 0.6), 16), random.choice((DKG, DKG, _G, DEEP)), _K, 0.5)
# orange tree: fruit in a dark crown
for _ in range(11):
    circ(150 + random.uniform(-48, 60), 196 + random.uniform(-26, 30), 5.2, _K)
random.seed(8)
for _ in range(11):
    x, y = 150 + random.uniform(-48, 60), 196 + random.uniform(-26, 30)
    circ(x, y, 5.6, _K); circ(x, y, 4.6, ORNG); circ(x - 1.5, y - 1.5, 1.4, _Y)
# middle storey: palms, bananas, fronds
for x, a in ((-6, -1.0), (60, -1.9), (130, -1.3), (250, -1.75), (318, -1.2), (392, -2.1)):
    for k in range(5):
        frond(x, 430, a + (k - 2) * 0.42 + random.uniform(-0.1, 0.1), random.uniform(120, 190), random.choice((DKG, _G, _G)), random.choice((-1, 1)) * random.uniform(0.3, 0.9))
for x, y, a, ln, f in ((40, 420, -1.25, 170, _G), (20, 430, -1.8, 150, LIME), (350, 420, -1.9, 180, _G), (376, 430, -1.35, 150, LIME),
                       (200, 400, -1.45, 160, _G), (176, 404, -1.9, 140, _G), (286, 410, -1.1, 130, LIME), (108, 410, -2.2, 120, _G)):
    banana(x, y, a, ln, f)
fan(86, 318, UP + 0.2, 62, LIME); fan(306, 300, UP - 0.25, 66, _G); fan(214, 268, UP, 44, DKG, 9)
for x, y in ((52, 250), (338, 236), (250, 330), (128, 300)): flower(x, y, 15, _R, _Y)
for x, y in ((186, 318), (372, 318), (20, 318)): flower(x, y, 11, _W, _Y, 7)
for x, y, a in ((300, 196, 1.2), (318, 204, 1.6), (70, 196, 1.9)): trumpet(x, y, a, 26, PALE)

# ---- the panther
OX, OY = 190, 398
def T(p): return (OX + p[0], OY + p[1])
def pl(pts, w, c=_K): line([T(p) for p in pts], c, w)
def pe(cx, cy, rx, ry, c=_K, rot=0): poly(ell(OX + cx, OY + cy, rx, ry, rot), c)
poly(ell(OX + 6, OY + 4, 150, 62), LIME)
for k in range(40):
    a = 2 * math.pi * k / 40
    banana(OX + 6 + 120 * math.cos(a), OY + 4 + 44 * math.sin(a), a + random.uniform(-0.3, 0.3), random.uniform(40, 70), random.choice((LIME, _G, _Y)))
# far-side legs and tail first, in the blue-black screen so they sit back
pl([(70, 12), (90, 42), (97, 76)], 13, NAVY); pe(104, 84, 11, 5.5, NAVY)
pl([(-74, 8), (-92, 40), (-103, 58), (-106, 80)], 13, NAVY); pe(-99, 86, 11, 5.5, NAVY)
pl([(-88, -10), (-116, 2), (-136, 34), (-132, 62), (-116, 72), (-104, 66)], 8)
poly([T(p) for p in ((-70, -27), (-20, -24), (50, -27), (72, -10), (62, 26), (0, 19), (-40, 16), (-70, 24))], _K)
pe(-60, 0, 34, 27); pe(50, 1, 34, 28)
pl([(66, -10), (104, -3)], 30)                          # neck, lowered
pe(116, 3, 20, 16); pe(132, 9, 11, 8.5)
pe(104, -13, 6.5, 7, _K, 0.3); pe(119, -14, 6.5, 7, _K, -0.2); pe(104, -12, 3, 4, SHEEN); pe(119, -13, 3, 4, SHEEN)
pl([(58, 14), (64, 50), (60, 80)], 15); pe(66, 88, 12, 5.5)
pl([(-62, 10), (-46, 42), (-66, 62), (-62, 82)], 15); pe(-55, 90, 12, 5.5)
# sheen along the back and over the muscles
pl([(-84, -18), (-50, -26), (0, -23), (48, -26), (72, -16)], 3, SHEEN)
pl([(-70, -8), (-44, 4), (-40, 26)], 2.2, SHEEN); pl([(34, -12), (50, 8), (52, 28)], 2.2, SHEEN)
pl([(60, 30), (65, 54), (62, 74)], 2, SHEEN); pl([(-56, 28), (-44, 44), (-62, 62)], 2, SHEEN)
pl([(96, -12), (112, -8)], 2, SHEEN)
for k in (-6, 0, 6):                                    # claws
    for px, py in ((66, 91), (-55, 93)): line([T((px + k, py - 2)), T((px + k + 1, py + 2))], _W, 0.5)
# face
eye = [T(p) for p in ((115, -1), (121, -5), (128, -2), (122, 1))]
poly(eye, _Y, _K, 0.34); line([T((121.5, -4.5)), T((121.5, 0.5))], _K, 0.8)
poly([T(p) for p in ((138, 3), (143, 5), (139, 8))], _R)
for k, (dx, dy) in enumerate(((16, -5), (18, 1), (15, 7))): line([T((134, 9 + k)), T((134 + dx, 9 + k + dy))], _W, 0.34)
line([T((128, 14)), T((139, 13))], SHEEN, 0.6)

# ---- foreground: spikes, grasses, flowers over his feet
random.seed(11)
for x in range(-10, W + 20, 13):
    for k in range(3):
        spike(x + random.uniform(-6, 6), 528, UP + random.uniform(-0.55, 0.55), random.uniform(38, 92),
              random.choice((_G, LIME, DKG, _G)), random.choice((_Y, _W, None)))
for x, y in ((36, 470), (158, 486), (268, 478), (366, 468)): flower(x, y, 13, _R, _Y)
for x, y in ((98, 492), (222, 498), (318, 494)): flower(x, y, 9, _Y, _R, 8)
for x, y in ((14, 500), (190, 506), (388, 500)): flower(x, y, 8, _W, ORNG, 5)

# ---- the bars
rect(0, 520, W, 534, _K); rect(0, 522, W, 524, _W)
for x in range(14, W, 38):
    rect(x, 0, x + 6, 522, _K); rect(x + 1.34, 0, x + 2.34, 520, _W)
    rect(x - 2, 516, x + 8, 522, _K)
rect(0, 0, W, 10, _K); rect(0, 7, W, 8, _W)
# ---- wall and enamel plaque
rect(0, 534, W, H, _R)
for j, y in enumerate(range(534, H, 11)):
    rect(0, y, W, y + 1, _K)
    for x in range(-20 + (j % 2) * 16, W, 32): rect(x, y, x + 1, y + 11, _K)
rect(22, 544, 378, 594, _K); rect(24, 546, 376, 592, _W); rect(27, 549, 373, 589, _K); rect(28, 550, 372, 588, _W)
for x, y in ((33, 555), (367, 555), (33, 583), (367, 583)): circ(x, y, 1.8, _K)

# ---- reduce ids by majority vote, then paint fills
a = np.asarray(I)
cnt = np.stack([(a == i).reshape(H, S, W, S).sum((1, 3)) for i in range(NID)], -1)
ids = cnt.argmax(-1)
img = np.zeros((H, W, 3), np.uint8)
for i, (c0, c1, tone) in FILL.items():
    m = ids == i
    pat = BAYER < tone
    img[m & ~pat] = c0; img[m & pat] = c1

text_native(img, (200, 566), "Sein Blick ist vom Vorübergehn der Stäbe", font("serif-i", 14), K, "ms")
text_native(img, (200, 582), "so müd geworden, dass er nichts mehr hält.", font("serif-i", 14), K, "ms")
save(img)

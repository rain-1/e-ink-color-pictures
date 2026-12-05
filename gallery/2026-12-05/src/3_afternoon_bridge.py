"""Afternoon — the Japanese footbridge, as the kind of woodblock print Monet collected.
Thousands of cut leaves, willow fronds, drifts of lily pads; a red cartouche reading 睡蓮."""
import math, random
from PIL import ImageFont
from common import *

rnd = random.Random(1899)
L = Layer(3, bg=G)

# --- canopy -------------------------------------------------------------
for _ in range(70):
    L.ell(rnd.uniform(-20, 420), rnd.uniform(-20, 285), rnd.uniform(18, 48), rnd.uniform(14, 40), K)
for _ in range(46):
    L.ell(rnd.uniform(-20, 420), rnd.uniform(-10, 280), rnd.uniform(10, 28), rnd.uniform(8, 22), G)
clumps = [(rnd.uniform(0, 400), rnd.uniform(0, 270), rnd.uniform(22, 48)) for _ in range(26)]
for _ in range(4200):
    x, y = rnd.uniform(-5, 405), rnd.uniform(-5, 292)
    lit = any((x - cx) ** 2 + (y - cy) ** 2 < r * r and (x - cx) + (y - cy) < r * .2 for cx, cy, r in clumps)
    p = rnd.random()
    if lit: col = Y if p < .55 else (WH if p < .68 else G)
    else:   col = G if p < .50 else (K if p < .90 else Y)
    L.leaf(x, y, rnd.uniform(6, 12), rnd.uniform(2.6, 4.8), rnd.uniform(0, 2 * math.pi), col)

# far bank
pts = [(-5, 305)] + [(x, 286 + 6 * math.sin(x / 23.0) + rnd.uniform(-2, 2)) for x in range(-5, 411, 8)] + [(405, 305)]
L.poly(pts, K)
for _ in range(260):
    x = rnd.uniform(0, 400); h = rnd.uniform(10, 34); lean = rnd.uniform(-7, 7)
    L.blade([(x, 302), (x + lean * .4, 302 - h * .6), (x + lean, 302 - h)], rnd.uniform(2, 3.5), rnd.choice([K, G, G, Y]))

# --- willow -------------------------------------------------------------
def frond(x0, ln, sway, ph, col):
    pts = [(x0 + sway * math.sin(t * 2.4 + ph) * t * 16 + t * sway * 9, t * ln) for t in [i / 30 for i in range(31)]]
    L.line([(x + 2, y + 1) for x, y in pts], K, 1.6)
    L.line(pts, col, 1.2)
    for i in range(2, 31):
        x, y = pts[i]; sd = 1 if i % 2 else -1
        L.leaf(x, y, rnd.uniform(5, 8), 2.0, math.pi / 2 + sd * rnd.uniform(.35, .8), col if rnd.random() < .8 else WH)
for _ in range(30): frond(rnd.uniform(-10, 170), rnd.uniform(130, 285), rnd.uniform(.3, 1.1), rnd.uniform(0, 6), Y)
for _ in range(12): frond(rnd.uniform(290, 410), rnd.uniform(90, 200), rnd.uniform(-1.0, -.2), rnd.uniform(0, 6), Y)

# --- pond ---------------------------------------------------------------
for _ in range(1500):
    x = rnd.uniform(0, 400); y = rnd.uniform(303, 600); ln = rnd.uniform(5, 26)
    c = abs(x - 205) < 70 + 30 * math.sin(y / 40)
    p = rnd.random()
    col = (WH if p < .5 else (Y if p < .8 else B)) if c else (K if p < .58 else (B if p < .80 else Y))
    L.line([(x, y), (x + rnd.uniform(-1, 1), y + ln)], col, rnd.uniform(1.1, 2.0))

def yb(x): return 300 - 84 * (1 - ((x - 200) / 218) ** 2)
x = 4                                                        # bridge reflection, broken
while x < 396:
    w = rnd.uniform(7, 15); yr = 308 + (300 - yb(x)) * .5 + rnd.uniform(-1.5, 1.5)
    L.rect(x, yr, x + w, yr + 3.2, B); L.rect(x + 1, yr + 3.2, x + w - 1, yr + 4.6, K)
    x += w + rnd.uniform(3, 8)

def flower(x, y, f, kind):
    a, b, c = {"w": (WH, WH, R), "r": (R, R, Y), "y": (Y, WH, R)}[kind]
    for ang, col, ln in ((-155, a, .8), (-25, a, .8), (-125, b, 1.0), (-55, b, 1.0), (-90, c, 1.1)):
        L.leaf(x, y, f * ln, f * .46, math.radians(ang), col)
    L.line([(x - f * .5, y + 1), (x + f * .5, y + 1)], K, 1.0)

rows = [(320, 3), (334, 3), (352, 3), (374, 3), (400, 3), (430, 2), (464, 3), (502, 2), (544, 2), (588, 2)]
for y0, nd in rows:
    s = (y0 - 296) / 300
    for _ in range(nd):
        cx = rnd.uniform(10, 390); rx0 = 5 + 25 * s
        for _ in range(rnd.randint(4, 9)):
            x = cx + rnd.gauss(0, rx0 * 2.4); y = y0 + rnd.gauss(0, 3 + 7 * s)
            rx = rx0 * rnd.uniform(.7, 1.15); ry = rx * .33
            alt = rnd.random() < .22
            L.ell(x + .6, y + 1.4 + 2.2 * s, rx, ry, K)
            L.ell(x, y, rx, ry, Y if alt else WH)
            L.ell(x, y + .9 + 1.3 * s, rx, ry, G if alt else B)
            t = rnd.uniform(0, 2 * math.pi)
            L.poly([(x, y + .9), (x + rx * 1.1 * math.cos(t - .22), y + ry * 1.1 * math.sin(t - .22) + .9),
                    (x + rx * 1.1 * math.cos(t + .22), y + ry * 1.1 * math.sin(t + .22) + .9)], K if alt else G)
            if s > .12 and rnd.random() < .34:
                flower(x + rnd.uniform(-2, 2), y - ry * .1, 5 + 11 * s, rnd.choice("wwwrry"))

# --- the bridge ---------------------------------------------------------
xs = [x for x in range(-12, 416, 4)]
def band(off, th, col): L.poly([(x, yb(x) + off) for x in xs] + [(x, yb(x) + off + th) for x in reversed(xs)], col)
band(8, 4, K); band(0, 8.5, B); band(-1.5, 2.2, WH)
for x in range(8, 400, 32):
    y0 = yb(x)
    L.rect(x - 2.6, y0 - 45, x + 3.4, y0 + 1, K); L.rect(x - 2.6, y0 - 45, x + 2.2, y0 + 1, B); L.rect(x - 2.6, y0 - 45, x - 1.2, y0 + 1, WH)
    L.rect(x - 4, y0 - 48, x + 4.4, y0 - 44.5, K)
band(-41, 5.2, K); band(-42, 4.6, B); band(-43.2, 1.8, WH)
band(-21.5, 3.4, K); band(-22.2, 2.8, B); band(-22.8, 1.0, WH)

# --- foreground irises ---------------------------------------------------
def clump(x0, x1, n, hmax, lean):
    for _ in range(n):
        x = rnd.uniform(x0, x1); h = rnd.uniform(.45, 1) * hmax; l = lean * rnd.uniform(.2, 1.4) + rnd.uniform(-18, 18)
        pts = [(x + l * t * t, 606 - h * t) for t in [i / 12 for i in range(13)]]
        col = rnd.choice([K, K, K, G, Y])
        L.blade(pts, rnd.uniform(5, 9), col)
        if col == K and rnd.random() < .3:
            tx, ty = pts[-1]
            for ang in (-150, -90, -30): L.leaf(tx, ty + 2, 11, 6, math.radians(ang), Y)
            L.leaf(tx, ty + 2, 8, 4.5, math.radians(90), Y); L.ell(tx, ty + 1, 1.8, 1.8, R)
clump(-12, 95, 34, 215, 40); clump(322, 412, 24, 150, -34)

# --- cartouche + print border -------------------------------------------
L.rect(350, 22, 381, 104, K); L.rect(349, 21, 380, 103, R); L.d.rectangle([351 * 3, 23 * 3, 378 * 3 + 2, 101 * 3 + 2], outline=WH + (255,), width=3)
f = ImageFont.truetype("/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf", 66)
L.d.text((364.5 * 3, 44 * 3), "睡", font=f, fill=WH + (255,), anchor="mm")
L.d.text((364.5 * 3, 80 * 3), "蓮", font=f, fill=WH + (255,), anchor="mm")
L.rect(354, 110, 376, 132, WH); L.d.rectangle([354 * 3, 110 * 3, 376 * 3, 132 * 3], outline=R + (255,), width=5)
f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 48)
L.d.text((365 * 3, 121 * 3), "M", font=f2, fill=R + (255,), anchor="mm")
for x0, y0, x1, y1 in ((0, 0, 400, 7), (0, 593, 400, 600), (0, 0, 7, 600), (393, 0, 400, 600)): L.rect(x0, y0, x1, y1, WH)
L.d.rectangle([7 * 3, 7 * 3, 393 * 3 - 1, 593 * 3 - 1], outline=K + (255,), width=5)

rgb, _ = L.arr()
save(rgb)

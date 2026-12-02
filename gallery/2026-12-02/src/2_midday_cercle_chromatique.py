"""Midday — Cercle chromatique pour six pigments. A scientific plate after Chevreul and
Rood, the books Seurat read: every hue the panel can make, shown as what it really is —
two inks in dots, more or less paper, more or less black."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from seurat import *

S = 3
im, d = new_p(S, 'w')
K, Wh, R, Y, B, G = (IDX[c] for c in 'kwrybg')
rng = np.random.default_rng(2)
f = lambda size, face=SERIF: ImageFont.truetype(face, size * S)
s = lambda *v: [x * S for x in v]

# frame: double rule, with a chain of pigment dots between (the day's border)
d.rectangle(s(5, 5, 394, 594), outline=K, width=S)
d.rectangle(s(17, 17, 382, 582), outline=K, width=S)
cyc = [Y, G, B, R]
def chain(x0, y0, x1, y1, n, k0=0):
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1); y = y0 + (y1 - y0) * i / (n - 1)
        d.ellipse(s(x - 2.4, y - 2.4, x + 2.4, y + 2.4), fill=cyc[(i + k0) % 4])
chain(11.5, 11.5, 388.5, 11.5, 48); chain(11.5, 588.5, 388.5, 588.5, 48, 2)
chain(11.5, 19.5, 11.5, 580.5, 71, 1); chain(388.5, 19.5, 388.5, 580.5, 71, 3)

# title
d.text((200 * S, 35 * S), 'CERCLE CHROMATIQUE', font=f(19, SERIF_B), fill=K, anchor='mm')
d.text((200 * S, 55 * S), 'pour six pigments — mélange optique', font=f(12, SERIF), fill=K, anchor='mm')
d.line(s(120, 67, 280, 67), fill=K, width=S)
d.text((30 * S, 35 * S), 'Pl.', font=f(12, SERIF), fill=K, anchor='lm')
d.text((370 * S, 35 * S), 'II', font=f(12, SERIF), fill=K, anchor='rm')

CX, CY = 200, 262
stations = [Y, G, B, R]            # every 90 degrees, clockwise from the top

def hue(theta, n):
    q = (theta % 360) / 90
    i = int(q) % 4; fr = q - int(q)
    return stations[(i + 1) % 4] if ((n * 0.61803398875) % 1.0) < fr else stations[i]

# shades zone: a black annulus first
R_IN, R_T, R_S, R_OUT = 24, 72, 112, 150
d.ellipse(s(CX - R_OUT - 1, CY - R_OUT - 1, CX + R_OUT + 1, CY + R_OUT + 1), fill=K)
d.ellipse(s(CX - R_S - 2.2, CY - R_S - 2.2, CX + R_S + 2.2, CY + R_S + 2.2), fill=Wh)

n = 0
r = R_IN + 4
ring = 0
while r < R_OUT - 1:
    cnt = int(2 * math.pi * r / 4.6)
    if r < R_T:
        dr = 0.75 + 1.45 * (r - R_IN) / (R_T - R_IN)          # tints: dots grow out of the paper
    elif r < R_S:
        dr = 2.2                                              # pure tones
    else:
        dr = 2.05 - 1.25 * (r - R_S) / (R_OUT - R_S)          # shades: dots sink into black
    off = (ring % 2) * 0.5
    for i in range(cnt):
        th = 360 * (i + off) / cnt
        a = math.radians(th)
        x = CX + r * math.sin(a); y = CY - r * math.cos(a)
        d.ellipse(s(x - dr, y - dr, x + dr, y + dr), fill=hue(th, n))
        n += 1
    r += 4.3; ring += 1

# white spokes divide the circle into 12 hues; fine black separations between zones
for k in range(12):
    a = math.radians(k * 30 + 15)
    d.line(s(CX + (R_IN + 2) * math.sin(a), CY - (R_IN + 2) * math.cos(a),
             CX + (R_S + 1) * math.sin(a), CY - (R_S + 1) * math.cos(a)), fill=Wh, width=4)
for rr in (R_T, ):
    d.ellipse(s(CX - rr, CY - rr, CX + rr, CY + rr), outline=Wh, width=4)

# centre: all four inks at once — the optical grey
d.ellipse(s(CX - R_IN, CY - R_IN, CX + R_IN, CY + R_IN), fill=Wh, outline=K, width=S)
for j in range(-6, 7):
    for i in range(-6, 7):
        x = CX + i * 3.4 + (j % 2) * 1.7; y = CY + j * 3.0
        if math.hypot(x - CX, y - CY) < R_IN - 3:
            d.ellipse(s(x - 1.35, y - 1.35, x + 1.35, y + 1.35), fill=[R, Y, B, G, K][int(rng.integers(0, 5))])

# degree scale
d.ellipse(s(CX - 153, CY - 153, CX + 153, CY + 153), outline=K, width=S)
d.ellipse(s(CX - 162, CY - 162, CX + 162, CY + 162), outline=K, width=S)
for k in range(72):
    a = math.radians(k * 5)
    r0 = 153; r1 = 162 if k % 6 == 0 else (159 if k % 3 == 0 else 157)
    d.line(s(CX + r0 * math.sin(a), CY - r0 * math.cos(a), CX + r1 * math.sin(a), CY - r1 * math.cos(a)), fill=K, width=S if k % 6 else 2 * S)
# small pointers at the four pure pigments
for k, c in enumerate(stations):
    a = math.radians(k * 90)
    px, py = CX + 162 * math.sin(a), CY - 162 * math.cos(a)
    ux, uy = math.sin(a), -math.cos(a); vx, vy = -uy, ux
    d.polygon(s(px, py, px + 7 * ux + 4 * vx, py + 7 * uy + 4 * vy, px + 7 * ux - 4 * vx, py + 7 * uy - 4 * vy), fill=K)

# names of the hues, set round the circle
fl = f(13, SERIF_B); fs = f(11, SERIF)
arc_text(im, 'JAUNE', CX * S, CY * S, 172 * S, 0, fl, K, 1.25)
arc_text(im, 'VERT', CX * S, CY * S, 172 * S, 90, fl, K, 1.25)
arc_text(im, 'BLEU', CX * S, CY * S, 182 * S, 180, fl, K, 1.25, bottom=True)
arc_text(im, 'ROUGE', CX * S, CY * S, 172 * S, 270, fl, K, 1.25)
arc_text(im, 'jaune-vert', CX * S, CY * S, 171 * S, 45, fs, K, 1.1)
arc_text(im, 'bleu-vert', CX * S, CY * S, 180 * S, 135, fs, K, 1.1, bottom=True)
arc_text(im, 'violet', CX * S, CY * S, 180 * S, 225, fs, K, 1.1, bottom=True)
arc_text(im, 'orangé', CX * S, CY * S, 171 * S, 315, fs, K, 1.1)

# key to the three zones, lower left of the wheel
def key(x, y, label, dr, ground):
    if ground == K:
        d.rectangle(s(x - 7, y - 7, x + 19, y + 7), fill=K)
    for i in range(3):
        d.ellipse(s(x + i * 6 - dr, y - dr, x + i * 6 + dr, y + dr), fill=[R, Y, R][i])
    d.text(((x + 25) * S, y * S), label, font=f(12, SERIF), fill=K, anchor='lm')

# ---------------- lower register: three figures -----------------------------
d.line(s(30, 462, 370, 462), fill=K, width=S)
d.line(s(30, 465, 370, 465), fill=K, width=1)
fy = 478
# Fig. 1 — simultaneous contrast: the same olive, on red and on blue
def dotted(x0, y0, x1, y1, c1, c2, p=3.0, rad=1.25, ground=None):
    if ground is not None:
        d.rectangle(s(x0, y0, x1, y1), fill=ground)
    j = 0; y = y0 + p / 2
    while y < y1:
        i = 0; x = x0 + p / 2 + (j % 2) * p / 2
        while x < x1 - 0.5:
            d.ellipse(s(x - rad, y - rad, x + rad, y + rad), fill=c1 if (i + j) % 2 else c2)
            x += p; i += 1
        y += p * 0.866; j += 1
x1 = 34
d.rectangle(s(x1, fy, x1 + 50, fy + 62), fill=R)
d.rectangle(s(x1 + 52, fy, x1 + 102, fy + 62), fill=B)
dotted(x1 + 14, fy + 20, x1 + 36, fy + 42, Y, G, ground=Wh)
dotted(x1 + 66, fy + 20, x1 + 88, fy + 42, Y, G, ground=Wh)
d.rectangle(s(x1, fy, x1 + 102, fy + 62), outline=K, width=S)
# Fig. 2 — optical mixture: red and yellow, coarse to fine, becoming orange
x2 = 152
for k, cell in enumerate([12, 6, 3, 1.5]):
    yy0 = fy + k * 15.5
    nx = int(96 / cell)
    for jrow in range(int(15 / cell) if cell <= 15 else 1):
        for i in range(nx):
            c = R if (i + jrow) % 2 == 0 else Y
            d.rectangle([int((x2 + i * cell) * S), int((yy0 + jrow * cell) * S),
                         int((x2 + (i + 1) * cell) * S) - 1, int(min(yy0 + (jrow + 1) * cell, yy0 + 15) * S) - 1], fill=c)
d.rectangle(s(x2, fy, x2 + 96, fy + 62), outline=K, width=S)
for k in range(1, 4):
    d.line(s(x2, fy + k * 15.5, x2 + 96, fy + k * 15.5), fill=K, width=S)
# Fig. 3 — the touch, under the glass
lx, ly, lr = 318, fy + 30, 30
d.line(s(lx + 20, ly + 22, lx + 44, ly + 44), fill=K, width=5 * S)
d.ellipse(s(lx - lr - 3, ly - lr - 3, lx + lr + 3, ly + lr + 3), fill=K)
d.ellipse(s(lx - lr, ly - lr, lx + lr, ly + lr), fill=Wh)
for k in range(150):
    a = rng.uniform(0, 2 * math.pi); rr = lr * math.sqrt(rng.uniform(0, 0.86))
    x = lx + rr * math.cos(a); y = ly + rr * math.sin(a)
    # a little sphere, lit from the upper left: yellow light, blue shadow, red where they meet
    shade = (x - lx + y - ly) / (2 * lr) + rng.normal(0, 0.18)
    c = Y if shade < -0.12 else (R if shade < 0.1 else (B if shade < 0.42 else K))
    if rng.random() < 0.12: c = G
    ang = a + math.pi / 2
    dx, dy = 3.4 * math.cos(ang), 3.4 * math.sin(ang)
    d.line(s(x - dx, y - dy, x + dx, y + dy), fill=c, width=int(3.2 * S))
# captions
fc = f(10, SERIF)
for x, n_, cap in [(85, 'Fig. 1', 'contraste simultané'), (200, 'Fig. 2', 'mélange optique'), (322, 'Fig. 3', 'la touche')]:
    d.text((x * S, (fy + 73) * S), n_ + ' — ' + cap if False else cap, font=fc, fill=K, anchor='mm')
d.text((34 * S, (fy - 8) * S), '1', font=f(11, SERIF_B), fill=K, anchor='lm')
d.text((152 * S, (fy - 8) * S), '2', font=f(11, SERIF_B), fill=K, anchor='lm')
d.text((284 * S, (fy - 8) * S), '3', font=f(11, SERIF_B), fill=K, anchor='lm')
d.text((200 * S, 571 * S), 'G. SEURAT · NÉ À PARIS LE 2 DÉCEMBRE 1859', font=f(11, SERIF), fill=K, anchor='mm')

idx = down_mode(np.asarray(im), S)
save(idx_to_rgb(idx))

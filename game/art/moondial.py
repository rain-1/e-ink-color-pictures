"""Close-up: the face of the moon clock. Eight phases round a brass ring; the engine draws the hand."""
import math, sys, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

rng = np.random.default_rng(29)
a = Art(CREAM, crisp=True)
CX, CY, RM, MR = 400, 300, 208, 36
BRASS, BRASS_D, WOOD, WOOD_D = mix(Y, K, .18), mix(Y, K, .42), mix(R, K, .55), mix(R, K, .78)

# ---- wooden case: grain everywhere, then the face plate
n = fbm(3, 40 * S, 3, W * S, H * S)
yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32)
g = (np.sin(xx / S * .9 + n * 26 + np.sin(yy / S / 40) * 3) * .5 + .5)[..., None]
wood = np.array(WOOD, np.float32) * (1 - g * .45) + np.array(WOOD_D, np.float32) * g * .45
a.col = Image.fromarray(np.clip(wood, 1, 254).astype(np.uint8)); c = a.c = ImageDraw.Draw(a.col)
for i in range(70):                                    # grain lines
    x = rng.uniform(0, W); y0 = rng.uniform(-50, H); L_ = rng.uniform(60, 240); wob = rng.uniform(2, 6)
    line(c, [(x + wob * math.sin((y0 + t) / 37), y0 + t) for t in np.linspace(0, L_, 16)], K, .8)
for x in (104, 696):                                   # case mouldings
    c.rectangle([(x - 7) * S, 0, (x + 7) * S, H * S], fill=WOOD_D, outline=K, width=int(1.2 * S))
    line(c, [(x - 2, 0), (x - 2, H)], mix(R, Y, .4), 1.0)
# face plate (square with arched feel), cream
c.rounded_rectangle([122 * S, 18 * S, 678 * S, 582 * S], radius=26 * S, fill=K)
c.rounded_rectangle([126 * S, 22 * S, 674 * S, 578 * S], radius=23 * S, fill=BRASS)
c.rounded_rectangle([136 * S, 32 * S, 664 * S, 568 * S], radius=16 * S, fill=None, outline=K, width=int(1 * S))
# spandrels: engraved stars and scrolls in the four corners
def star(x, y, r, col, n=8):
    pts = [(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / (n / 2)), y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / (n / 2))) for k in range(n)]
    poly(c, pts, col, K, .8)
for (x, y, sx, sy) in ((170, 66, 1, 1), (630, 66, -1, 1), (170, 534, 1, -1), (630, 534, -1, -1)):
    star(x, y, 17, WH)
    for k in range(3):
        p = bez((x + sx * 20, y + sy * (2 + k * 9)), (x + sx * 46, y + sy * (0 + k * 10)), (x + sx * 50, y + sy * (28 + k * 6)), (x + sx * 30, y + sy * (30 + k * 7)), 12)
        line(c, p, K, 1.0)
    for k in range(4):
        star(x + sx * (8 + k * 13) * (1 if k % 2 else .2), y + sy * (40 + k * 11), 4, WH, 8)
# the dial
disc(c, CX, CY, 262, K); disc(c, CX, CY, 258, BRASS_D); disc(c, CX, CY, 251, K)
disc(c, CX, CY, 249, mix(WH, Y, .3)); disc(c, CX, CY, RM - MR - 9, WH)
for i in range(120):                                   # minute track
    th = i * math.pi / 60
    r0 = 240 if i % 5 else 234
    line(c, [(CX + r0 * math.sin(th), CY - r0 * math.cos(th)), (CX + 248 * math.sin(th), CY - 248 * math.cos(th))], K, .8 if i % 5 else 1.4)
disc(c, CX, CY, RM + MR + 9, None, K, 1.0)
disc(c, CX, CY, RM - MR - 9, None, K, 1.4)
disc(c, CX, CY, RM - MR - 13, None, K, .7)
# tide-wave engraving between medallions
for k in range(8):
    th = (k + .5) * math.pi / 4
    x, y = CX + RM * math.sin(th), CY - RM * math.cos(th)
    star(x, y, 8, Y)
    for dr in (-22, 22):
        disc(c, CX + (RM + dr) * math.sin(th), CY - (RM + dr) * math.cos(th), 2, K)

# medallions: 0 new .. 7 waning crescent, clockwise from the top
def moon(x, y, r, k):
    disc(c, x, y, r + 6, BRASS_D, K, 1.2)
    disc(c, x, y, r + 1.5, K)
    cph = [None, -.55, 0, .55, None, .55, 0, -.55][k]
    if k == 4:
        disc(c, x, y, r, WH)
    elif k != 0:
        sgn = 1 if k < 4 else -1                       # waxing lit on the right
        pts = [(x + sgn * r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 30)]
        pts += [(x - sgn * cph * r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(math.pi / 2, -math.pi / 2, 30)]
        poly(c, pts, WH)
    # craters / maria on the lit part, earthshine ring on the dark
    for (dx, dy, cr) in ((-.3, -.35, .2), (.3, -.1, .14), (-.05, .4, .17), (.42, .42, .1), (-.5, .15, .1), (.1, -.6, .09)):
        px, py = x + dx * r, y + dy * r
        if a.col.getpixel((int(px * S), int(py * S))) == WH:
            disc(c, px, py, cr * r, mix(WH, B, .3), None)
            c.arc([(px - cr * r) * S, (py - cr * r) * S, (px + cr * r) * S, (py + cr * r) * S], 200, 20, fill=K, width=2)
    disc(c, x, y, r - 2.5, None, None)
    if k == 0:
        disc(c, x, y, r - 4, None, mix(B, WH, .2), .8)
        for i in range(5):
            xi, yi = int(x + rng.uniform(-.5, .5) * r), int(y + rng.uniform(-.5, .5) * r)
            c.rectangle([xi * S, yi * S, xi * S + S - 1, yi * S + S - 1], fill=WH)
for k in range(8):
    th = k * math.pi / 4
    x, y = CX + RM * math.sin(th), CY - RM * math.cos(th)
    moon(x, y, MR, k)
    a.hot("m%d" % k, x - MR - 7, y - MR - 7, x + MR + 7, y + MR + 7)

# centre boss with engraved waves
disc(c, CX, CY, 50, K); disc(c, CX, CY, 47, BRASS); disc(c, CX, CY, 40, mix(B, WH, .35), K, 1.0)
for j in range(5):
    y = CY - 22 + j * 11
    hw = math.sqrt(max(0, 38 ** 2 - (y - CY) ** 2)) - 3
    pts = [(CX - hw + t, y + 3 * math.sin(t / 5.5 + j)) for t in np.linspace(0, 2 * hw, 30)]
    line(c, pts, K if j % 2 else WH, 1.0)
disc(c, CX, CY, 7, BRASS_D, K, 1.0)
# faint guide ring where the hand sweeps
pts = [(CX + 110 * math.cos(k * math.pi / 90), CY + 110 * math.sin(k * math.pi / 90)) for k in range(181)]
for k in range(0, 180, 3):
    line(c, pts[k:k + 2], mix(Y, K, .3), .8)
# lettering on the face
f = font(13, "BoldItalic")
text(c, (CX, CY - 112), "as the moon, so the tide", f, K)
text(c, (CX, CY + 112), "the sea keeps time", f, K)
# back tab
c.rounded_rectangle([14 * S, 532 * S, 92 * S, 586 * S], radius=10 * S, fill=WH, outline=K, width=int(1.4 * S))
poly(c, [(28, 559), (48, 544), (48, 553), (78, 553), (78, 565), (48, 565), (48, 574)], K)
a.hot("back", 10, 528, 96, 590)
a.point("centre", CX, CY, RM - MR - 20)
a.finish("moondial")

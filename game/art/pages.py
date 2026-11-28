"""almanac1, almanac2 — the printer's almanac, two spreads.  broadside — the page you print."""
import math
from kit import *

def wrap(d, x, y, s, f, width, lh, fill=K):
    for para in s.split("\n"):
        words = para.split(); cur = ""
        for w_ in words:
            if f.getlength((cur + " " + w_).strip()) / S > width and cur:
                text(d, (x, y), cur, f, fill, "ls"); y += lh; cur = w_
            else:
                cur = (cur + " " + w_).strip()
        text(d, (x, y), cur, f, fill, "ls"); y += lh
    return y

def moon(c, x, y, r, idx):
    disc(c, x, y, r, K, K, 1.2)
    if idx == 0:
        disc(c, x, y, r - 2.2, None, mix(WH, K, .5), .7); return
    if idx == 4:
        disc(c, x, y, r - 1.2, WH); return
    s = 1 if idx < 4 else -1
    k = {1: .55, 2: 0, 3: -.55, 5: -.55, 6: 0, 7: .55}[idx]
    rr = r - 1.2
    pts = [(x + s * rr * math.cos(t), y + rr * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 24)]
    pts += [(x + s * k * rr * math.cos(t), y + rr * math.sin(t)) for t in np.linspace(math.pi / 2, -math.pi / 2, 24)]
    poly(c, pts, WH)

def book(title_l, title_r):
    rng = np.random.default_rng(5)
    a = Art(mix(R, Y, .45), crisp=True); c = a.c
    for i in range(60):                                   # desk grain
        y = rng.uniform(0, H); x = rng.uniform(-50, W)
        line(c, [(x, y), (x + rng.uniform(60, 200), y + rng.uniform(-2, 2))], mix(R, K, .5), .8)
    poly(c, [(28, 26), (772, 26), (784, 580), (16, 580)], mix(R, K, .35), K, 2)       # cover
    for k in range(4):                                    # page edges
        poly(c, [(44 - k * 2, 36 + k * 2), (400, 44 + k * 2), (400, 566 + k * 2), (40 - k * 2, 560 + k * 2)], WH, K, .9)
        poly(c, [(756 + k * 2, 36 + k * 2), (400, 44 + k * 2), (400, 566 + k * 2), (760 + k * 2, 560 + k * 2)], WH, K, .9)
    poly(c, [(48, 34), (400, 42), (400, 562), (44, 556)], WH, K, 1.2)
    poly(c, [(752, 34), (400, 42), (400, 562), (756, 556)], WH, K, 1.2)
    for k in range(7):                                    # gutter shade
        line(c, [(400 - 3 - k * 3, 46), (400 - 3 - k * 3, 558)], mix(WH, K, .35 - k * .04), .8)
        line(c, [(400 + 3 + k * 3, 46), (400 + 3 + k * 3, 558)], mix(WH, K, .35 - k * .04), .8)
    line(c, [(404, 300), (410, 590)], R, 3)               # ribbon
    for (x0, t_) in ((70, title_l), (430, title_r)):
        text(c, (x0 + 148, 78), t_, font(21, "Bold"), K)
        line(c, [(x0, 96), (x0 + 296, 96)], K, 1.2); line(c, [(x0, 99.5), (x0 + 296, 99.5)], K, .7)
        poly(c, leaf(x0 + 148, 98, 0, 16, 4, 6), K); poly(c, leaf(x0 + 148, 98, math.pi, 16, 4, 6), K)
    return a, c

# ---------------- spread 1: plants / tide
a, c = book("Of Thirsty Things", "Of the Tide")
f = font(14.5, "Regular"); fi = font(14.5, "Italic"); fb = font(15, "Bold")
wrap(c, 70, 124, "Four seedlings wait in the glass house. Each wants its own measure from the can, no more, no less:", fi, 296, 18)
def cactus(x, y):
    ell(c, x, y - 20, 13, 19, G, K, 1.2); ell(c, x + 14, y - 34, 7, 10, G, K, 1.1)
    for k in range(9):
        th = k * .7; px, py = x + 8 * math.cos(th), y - 20 + 13 * math.sin(th)
        line(c, [(px - 2, py - 2), (px + 2, py + 2)], K, .8); line(c, [(px - 2, py + 2), (px + 2, py - 2)], K, .8)
def fern(x, y):
    for ang in (-2.1, -1.57, -1.0):
        ex, ey = x + 36 * math.cos(ang), y + 36 * math.sin(ang)
        line(c, [(x, y), (ex, ey)], K, 1.2)
        for k in range(1, 8):
            t = k / 8; bx, by = x + (ex - x) * t, y + (ey - y) * t
            for sg in (1, -1):
                poly(c, leaf(bx, by, ang + sg * 1.1, 9 * (1 - t * .6), 2.2, 4), G, K, .6)
def thyme(x, y):
    for ang in (-2.0, -1.6, -1.2, -.9):
        ex, ey = x + 32 * math.cos(ang), y + 32 * math.sin(ang)
        line(c, [(x, y), (ex, ey)], K, 1.0)
        for k in range(1, 7):
            t = k / 6.5; bx, by = x + (ex - x) * t, y + (ey - y) * t
            disc(c, bx + 2.6 * math.sin(ang), by - 2.6 * math.cos(ang), 2.2, G, K, .6); disc(c, bx - 2.6 * math.sin(ang), by + 2.6 * math.cos(ang), 2.2, G, K, .6)
def bean(x, y):
    line(c, [(x, y), (x, y - 44)], mix(Y, K, .4), 2.2); line(c, [(x - 1.6, y), (x - 1.6, y - 44)], K, .7)
    pts = [(x + 5 * math.sin(k * .9), y - k * 4) for k in range(11)]; line(c, pts, K, 1.1)
    for k, sg in ((3, 1), (6, -1), (9, 1)):
        hx, hy = x + sg * 10, y - k * 4 - 2
        poly(c, [(hx, hy + 7), (hx - 7, hy - 1), (hx - 4, hy - 6), (hx, hy - 3), (hx + 4, hy - 6), (hx + 7, hy - 1)], G, K, .8)
rows = [(cactus, "The Cactus", "drinks nothing at all."), (fern, "The Fern", "drinks thrice."), (thyme, "The Thyme", "drinks but once."), (bean, "The Bean", "drinks twice.")]
order = [1, 2, 3, 0]                     # listed in a different order from the bench
for k, i in enumerate(order):
    fn, nm, tx = rows[i]; y = 236 + k * 78
    poly(c, [(86, y), (122, y), (117, y + 20), (91, y + 20)], mix(R, Y, .4), K, 1.2)
    c.rectangle([83 * S, (y - 5) * S, 125 * S, y * S], fill=mix(R, Y, .4), outline=K, width=3)
    fn(104, y - 5)
    text(c, (150, y - 10), nm, fb, K, "ls"); text(c, (150, y + 10), tx, fi, K, "ls")
wrap(c, 70, 522, "Tip a pot out and it forgets. Start again; they forgive.", fi, 300, 18)

wrap(c, 430, 124, "The moon clock upstairs is not for telling. It is for asking. Set its hand to a moon and the sea obliges. Feet of water over the grotto sill:", fi, 296, 18)
hts = [5, 7, 9, 6, 4, 0, 6, 8]
base = 400
line(c, [(436, base), (724, base)], K, 1.4)
for k in range(8):
    x = 454 + k * 36
    h_ = hts[k] * 14
    if h_:
        c.rectangle([(x - 11) * S, (base - h_) * S, (x + 11) * S, base * S], fill=mix(B, WH, .25), outline=K, width=3)
        for j in range(int(h_ / 9)):
            line(c, [(x - 7, base - 5 - j * 9), (x - 2, base - 7 - j * 9), (x + 3, base - 5 - j * 9), (x + 7, base - 7 - j * 9)], WH, .8)
    else:
        line(c, [(x - 11, base - 2), (x + 11, base - 2)], K, 1.0)
    moon(c, x, base + 24, 12, k)
    text(c, (x, base + 52), str(hts[k]), fb, K)
for j in range(0, 10, 3):
    line(c, [(432, base - j * 14), (438, base - j * 14)], K, 1.0)
wrap(c, 430, 486, "The grotto keeps something the colour of deep water. It will not be hurried, only asked at the right moon.", fi, 296, 18)
text(c, (720, 546), "turn  →", fb, K, "rs")
a.hot("next", 640, 520, 760, 566); a.hot("back", 0, 0, 800, 600)
a.finish("almanac1")

# ---------------- spread 2: lamp / press
a, c = book("Of the Lamp", "Of the Press")
y = wrap(c, 70, 124, "The great lamp will only wake when its ring points at the stars that circle the one still star — the only ones that never set.", fi, 296, 18)
y = wrap(c, 70, y + 10, "I can never remember which they are. The chart in the study knows.", fi, 296, 18)
y = wrap(c, 70, y + 10, "Then a match. Matches live in the kitchen table drawer, where the cat cannot get at them.", fi, 296, 18)
# little lamp vignette
lx, ly = 218, 440
for k in range(9):
    th = math.pi + k * math.pi / 8
    line(c, [(lx + 34 * math.cos(th), ly - 40 + 34 * math.sin(th)), (lx + (70 if k % 2 == 0 else 52) * math.cos(th), ly - 40 + (70 if k % 2 == 0 else 52) * math.sin(th))], K, 1.0)
poly(c, [(lx - 20, ly), (lx + 20, ly), (lx + 14, ly - 16), (lx - 14, ly - 16)], Y, K, 1.3)
poly(c, [(lx - 14, ly - 16), (lx + 14, ly - 16), (lx + 20, ly - 42), (lx + 8, ly - 68), (lx - 8, ly - 68), (lx - 20, ly - 42)], WH, K, 1.3)
poly(c, leaf(lx, ly - 20, -1.57, 30, 7, 8), Y, K, .9)
wrap(c, 70, 500, "Red is easier: hips from the hedge, a fire, and patience. The recipe is pinned up by the range.", fi, 296, 18)

y = wrap(c, 430, 124, "When the four jars are full again, ink the press as the day is inked:", fi, 296, 18)
verse = ["Dawn is yellow on the sill,", "noon is green upon the hill,", "dusk is red behind the light,", "and blue, the last, belongs to night."]
for k, v in enumerate(verse):
    text(c, (578, y + 26 + k * 24), v, font(16, "BoldItalic"), K)
y2 = y + 26 + 4 * 24 + 6
for k, col in enumerate((Y, G, R, B)):                    # four small suns/discs as a reminder of order
    x = 500 + k * 52
    disc(c, x, y2 + 14, 13, col, K, 1.3)
    if k < 3: line(c, [(x + 18, y2 + 14), (x + 34, y2 + 14)], K, 1.2)
y = wrap(c, 430, y2 + 58, "Touch each jar in that order, then pull the bar. If you muddle it, wipe the slab and begin again; nobody is counting.", fi, 296, 18)
y = wrap(c, 430, y + 14, "I have gone to look for the colours out in the world. If you are reading this, perhaps you will find them first. They were never very far away.", fi, 296, 18)
text(c, (724, y + 8), "— M.", fb, K, "rs")
text(c, (80, 546), "←  turn back", fb, K, "ls")
a.hot("prev", 44, 520, 190, 566); a.hot("back", 0, 0, 800, 600)
a.finish("almanac2")

# ---------------- the broadside
rng = np.random.default_rng(9)
a = Art(mix(R, Y, .45), crisp=True); c = a.c
for i in range(70):
    y = rng.uniform(0, H); x = rng.uniform(-50, W)
    line(c, [(x, y), (x + rng.uniform(60, 200), y + rng.uniform(-2, 2))], mix(R, K, .5), .8)
for k, col in enumerate((Y, G, R, B)):                   # the four jars, two each side
    x = 60 if k < 2 else 740; y = 180 + (k % 2) * 220
    ell(c, x, y + 44, 36, 9, mix(R, K, .55))
    c.rounded_rectangle([(x - 30) * S, (y - 44) * S, (x + 30) * S, (y + 44) * S], radius=30, fill=col, outline=K, width=6)
    c.rectangle([(x - 22) * S, (y - 62) * S, (x + 22) * S, (y - 42) * S], fill=mix(WH, K, .3), outline=K, width=5)
    line(c, [(x - 20, y - 30), (x - 20, y + 10)], WH, 2.4)
SX0, SX1, SY0, SY1 = 150, 650, 12, 588
poly(c, [(SX0 + 8, SY0 + 8), (SX1 + 8, SY0 + 8), (SX1 + 8, SY1 + 6), (SX0 + 8, SY1 + 6)], mix(R, K, .6))
poly(c, [(SX0, SY0), (SX1, SY0), (SX1, SY1), (SX0, SY1)], WH, K, 1.6)
c.rectangle([(SX0 + 12) * S, (SY0 + 12) * S, (SX1 - 12) * S, (SY1 - 12) * S], outline=K, width=4)
c.rectangle([(SX0 + 16) * S, (SY0 + 16) * S, (SX1 - 16) * S, (SY1 - 16) * S], outline=K, width=2)
# the picture: the island, finished
PX0, PX1, PY0, PY1 = SX0 + 30, SX1 - 30, 44, 300
c.rectangle([PX0 * S, PY0 * S, PX1 * S, PY1 * S], fill=mix(B, WH, .5), outline=K, width=4)
c.rectangle([PX0 * S, 120 * S, PX1 * S, 190 * S], fill=mix(WH, Y, .35)); c.rectangle([PX0 * S, 86 * S, PX1 * S, 120 * S], fill=mix(B, WH, .78))
sx, sy = 262, 190
for k in range(24):
    th = math.pi + k * math.pi / 23
    L_ = 150 if k % 2 == 0 else 60
    if math.cos(th) < -1e-6: L_ = min(L_, (sx - PX0 - 3) / -math.cos(th))
    L_ = min(L_, (sy - PY0 - 3) / max(1e-6, -math.sin(th)))
    line(c, [(sx + 30 * math.cos(th), sy + 30 * math.sin(th)), (sx + L_ * math.cos(th), sy + L_ * math.sin(th))], R, .9)
disc(c, sx, sy, 26, Y, K, 1.3)
c.rectangle([PX0 * S, 190 * S, PX1 * S, PY1 * S], fill=B)
for y in range(198, 300, 9):
    for x in range(PX0 + int(rng.integers(0, 20)), PX1 - 20, 44):
        line(c, [(x, y), (x + 8, y - 2), (x + 16, y)], WH, .9)
isl = [(x, 236 - 62 * math.exp(-((x - 420) / 95) ** 2) - 16 * math.exp(-((x - 540) / 40) ** 2)) for x in range(250, 601, 4)]
poly(c, isl + [(600, 250), (250, 250)], G, K, 1.4)
poly(c, [(250, 244), (600, 244), (590, 254), (262, 254)], mix(WH, Y, .4), K, 1.0)
for i in range(40):
    x = rng.uniform(280, 580); y0 = 236 - 62 * math.exp(-((x - 420) / 95) ** 2) - 16 * math.exp(-((x - 540) / 40) ** 2)
    y = rng.uniform(y0 + 6, 240)
    line(c, [(x, y), (x + 1.5, y - 5)], K, .8)
hx, hy = 400, 177                                          # the house
poly(c, [(hx, hy), (hx + 44, hy), (hx + 44, hy - 24), (hx, hy - 24)], WH, K, 1.2)
poly(c, [(hx - 6, hy - 22), (hx + 8, hy - 44), (hx + 36, hy - 44), (hx + 50, hy - 22)], mix(R, Y, .7), K, 1.2)
c.rectangle([(hx + 30) * S, (hy - 56) * S, (hx + 38) * S, (hy - 40) * S], fill=R, outline=K, width=3)
pts = [(hx + 34 + 5 * math.sin(k * .6), hy - 58 - k * 4) for k in range(10)]; line(c, pts, WH, 2.4); line(c, pts, K, .7)
c.rectangle([(hx + 18) * S, (hy - 15) * S, (hx + 27) * S, hy * S], fill=R, outline=K, width=3)
c.rectangle([(hx + 5) * S, (hy - 16) * S, (hx + 13) * S, (hy - 8) * S], fill=Y, outline=K, width=3)
c.rectangle([(hx + 32) * S, (hy - 16) * S, (hx + 40) * S, (hy - 8) * S], fill=Y, outline=K, width=3)
lx, ly = 540, 216                                          # the lighthouse, lit
poly(c, [(lx - 8, ly), (lx + 8, ly), (lx + 5, ly - 54), (lx - 5, ly - 54)], WH, K, 1.2)
for k in range(3):
    yb = ly - 6 - k * 18
    poly(c, [(lx - 7.6 + k * .9, yb), (lx + 7.6 - k * .9, yb), (lx + 7 - k * .9, yb - 9), (lx - 7 + k * .9, yb - 9)], R)
poly(c, [(lx - 5, ly - 54), (lx - 190, ly - 86), (lx - 190, ly - 50)], Y); poly(c, [(lx + 5, ly - 54), (lx + 76, ly - 78), (lx + 76, ly - 56)], Y)
c.rectangle([(lx - 6) * S, (ly - 66) * S, (lx + 6) * S, (ly - 54) * S], fill=Y, outline=K, width=3)
poly(c, [(lx - 8, ly - 66), (lx, ly - 76), (lx + 8, ly - 66)], K)
for (x, r_) in ((330, 9), (348, 7), (476, 8), (300, 6)):   # trees and garden
    y0 = 236 - 62 * math.exp(-((x - 420) / 95) ** 2) - 16 * math.exp(-((x - 540) / 40) ** 2)
    line(c, [(x, y0 + 2), (x, y0 - r_)], K, 1.4); disc(c, x, y0 - r_ - 3, r_, mix(G, K, .35), K, 1.0); disc(c, x - 2, y0 - r_ - 5, 1.6, R)
bx, by = 290, 262                                          # the boat
poly(c, [(bx - 16, by), (bx + 16, by), (bx + 10, by + 8), (bx - 10, by + 8)], R, K, 1.1)
line(c, [(bx, by), (bx, by - 26)], K, 1.2); poly(c, [(bx + 1, by - 26), (bx + 1, by - 4), (bx + 15, by - 4)], WH, K, 1.0)
for (x, y, s) in ((480, 80, 1.), (506, 66, .7), (330, 70, .8)):
    line(c, bez((x - 9 * s, y - 2 * s), (x - 5 * s, y - 7 * s), (x - 2 * s, y - 4 * s), (x, y)), K, 1.2)
    line(c, bez((x, y), (x + 2 * s, y - 5 * s), (x + 6 * s, y - 7 * s), (x + 10 * s, y - 1 * s)), K, 1.2)
c.rectangle([PX0 * S, PY0 * S, PX1 * S, PY1 * S], outline=K, width=4)
# words
text(c, (400, 334), "THE WORLD IS NOT RUINED,", font(23, "Bold"), K)
text(c, (400, 362), "ONLY UNFINISHED.", font(23, "Bold"), R)
for k, col in enumerate((Y, G, R, B)):
    disc(c, 364 + k * 24, 386, 6.5, col, K, 1.1)
msg = ("I went looking for the colours out in the world. You found them where they always were: "
       "in a lamp lit, a seedling watered, a kettle warmed, a tide waited for.\n"
       "Small tendings. That is all the colour there has ever been, and there is no end of it.\n"
       "The press is yours now. Keep printing.")
y = wrap(c, SX0 + 44, 420, msg, font(15.5, "Italic"), SX1 - SX0 - 88, 20)
text(c, (SX1 - 46, y + 6), "— M.", font(17, "BoldItalic"), K, "rs")
text(c, (400, SY1 - 30), "Printed at the House of Six Inks", font(12, "Regular"), K)
a.hot("back", 0, 0, 800, 600)
a.finish("broadside")

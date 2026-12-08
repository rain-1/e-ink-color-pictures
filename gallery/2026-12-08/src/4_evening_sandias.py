"""Evening — Sandías. Watermelons on a dark table under a talavera wall; last window light."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
rnd = random.Random(1957)
im, d = canvas(Wh)

# --- talavera tiles: draw a quarter, rotate four ways ---------------------------------
T = 50 * S
def tile(kind):
    t = Image.new("RGB", (T, T), Wh)
    for q in range(4):
        layer = Image.new("RGBA", (T, T), (0, 0, 0, 0)); L = ImageDraw.Draw(layer)
        c = T / 2; u = T / 100
        def pt(r, a): return (c + r * u * math.cos(a), c + r * u * math.sin(a))
        if kind == 0:
            # corner quarter-rosette
            L.pieslice([-34 * u, -34 * u, 34 * u, 34 * u], 0, 90, fill=B)
            L.pieslice([-24 * u, -24 * u, 24 * u, 24 * u], 0, 90, fill=Wh)
            L.pieslice([-15 * u, -15 * u, 15 * u, 15 * u], 0, 90, fill=Y)
            for a in (15, 45, 75):
                x, y = 29 * u * math.cos(math.radians(a)), 29 * u * math.sin(math.radians(a))
                L.ellipse([x - 2.4 * u, y - 2.4 * u, x + 2.4 * u, y + 2.4 * u], fill=Wh)
            # petal toward the centre, with leaf pair
            for a0, col, r0, r1, wd in [(math.pi * 1.25, B, 10, 44, 9), (math.pi * 1.25, Wh, 18, 36, 3.5), (math.pi * 1.0, G, 16, 40, 5), (math.pi * 1.5, G, 16, 40, 5)]:
                pts = []
                for i in range(21):
                    tt = i / 20; rr = r0 + (r1 - r0) * tt; w = wd * math.sin(tt * math.pi) ** .7
                    pts.append((c + rr * u * math.cos(a0) - w * u * math.sin(a0), c + rr * u * math.sin(a0) + w * u * math.cos(a0)))
                for i in range(20, -1, -1):
                    tt = i / 20; rr = r0 + (r1 - r0) * tt; w = -wd * math.sin(tt * math.pi) ** .7
                    pts.append((c + rr * u * math.cos(a0) - w * u * math.sin(a0), c + rr * u * math.sin(a0) + w * u * math.cos(a0)))
                L.polygon(pts, fill=col)
            L.ellipse([c - 9 * u, c - 9 * u, c + 9 * u, c + 9 * u], fill=Y, outline=B, width=int(2.4 * u))
        else:
            # blue cross-band lattice, yellow star, scrolls
            L.polygon([(0, 0), (16 * u, 0), (c, c - 16 * u), (c, c), (c - 16 * u, c), (0, 16 * u)], fill=B)
            L.polygon([(5 * u, 5 * u), (12 * u, 5 * u), (c - 6 * u, c - 13 * u), (c - 6 * u, c - 6 * u), (c - 13 * u, c - 6 * u), (5 * u, 12 * u)], fill=Wh)
            L.polygon([(9 * u, 9 * u), (c - 10 * u, c - 16 * u), (c - 10 * u, c - 10 * u), (c - 16 * u, c - 10 * u)], fill=Y)
            L.arc([c - 34 * u, -14 * u, c - 6 * u, 14 * u], 0, 180, fill=G, width=int(3 * u))
            L.arc([-14 * u, c - 34 * u, 14 * u, c - 6 * u], 270, 90, fill=G, width=int(3 * u))
            L.ellipse([c - 23 * u, 9 * u, c - 17 * u, 15 * u], fill=B); L.ellipse([9 * u, c - 23 * u, 15 * u, c - 17 * u], fill=B)
            L.polygon([pt(20 if i % 2 == 0 else 9, math.pi + i * math.pi / 8 + math.pi / 4 - math.pi / 2 * 0) for i in range(16)][0:1] + [(c, c)], fill=Y)
        layer = layer.rotate(90 * q)
        t.paste(layer, (0, 0), layer)
    L = ImageDraw.Draw(t); c = T / 2; u = T / 100
    if kind == 1:
        L.polygon([(c + (17 if i % 2 == 0 else 8) * u * math.cos(i * math.pi / 8), c + (17 if i % 2 == 0 else 8) * u * math.sin(i * math.pi / 8)) for i in range(16)], fill=Y, outline=B)
        L.ellipse([c - 4 * u, c - 4 * u, c + 4 * u, c + 4 * u], fill=B)
    L.rectangle([0, 0, T - 1, T - 1], outline=PALE, width=S)
    return t
tiles = [tile(0), tile(1)]
WALL = 350
for j in range(7):
    for i in range(8):
        im.paste(tiles[(i + j) % 2], (i * T, j * T))
# border course
rect(d, 0, WALL - 22, 400, WALL, fill=B)
for x in range(0, 400, 20):
    poly(d, [(x, WALL - 11), (x + 10, WALL - 19), (x + 20, WALL - 11), (x + 10, WALL - 3)], fill=Y, outline=Wh, w=1)
    circ(d, x + 10, WALL - 11, 2.5, fill=R)
    circ(d, x, WALL - 11, 1.8, fill=Wh)

# evening: wall falls into blue shade except a slanted patch of window light
a = np.asarray(im).copy()
mask = Image.new("L", im.size, 0); md = ImageDraw.Draw(mask)
md.polygon(P([(120, 0), (318, 0), (236, WALL), (38, WALL)]), fill=255)
md.line(P([(219, 0), (137, WALL)]), fill=0, width=7 * S)                 # mullion
md.line(P([(84, 140), (286, 140)]), fill=0, width=7 * S)                 # transom
lit = np.asarray(mask) > 0
white = (a == 255).all(-1); wall = np.zeros(a.shape[:2], bool); wall[:WALL * S] = True
a[white & wall & ~lit] = PALE
a[white & wall & lit] = CREAM
im = Image.fromarray(a); d = ImageDraw.Draw(im)

# --- table ---------------------------------------------------------------------------
rect(d, 0, WALL, 400, 600, fill=K)
for i in range(46):
    y = WALL + 6 + i * 5.4 + rnd.uniform(-1.5, 1.5); x0 = rnd.uniform(-40, 300); L = rnd.uniform(60, 240)
    line(d, [(x0 + t * L / 6, y + 1.5 * math.sin(t + i)) for t in range(7)], DKR, .9)
line(d, [(0, WALL), (400, WALL)], K, 2)

# --- jug of calla lilies, back right ----------------------------------------------------
def mini_calla(cx, cy, r, ang):
    def Tm(pts): return rot([(cx + x * r, cy + y * r) for x, y in pts], ang, (cx, cy))
    poly(d, Tm(bez((-.8, 0), (-.6, .9), (-.2, 1.3), (0, 1.7), 10) + bez((0, 1.7), (.2, 1.3), (.6, .9), (.8, 0), 10)), fill=PALE, outline=K, w=1.1)
    rim = []
    for i in range(60):
        th = i / 60 * 2 * math.pi; dl = (th - 1.5 * math.pi + .25 + math.pi) % (2 * math.pi) - math.pi
        rr = (.86 + .12 * math.cos(dl)) * (1 + .62 * math.exp(-(dl / .26) ** 2)); rim.append((rr * math.cos(th), rr * math.sin(th) * .92 - .1))
    poly(d, Tm(rim), fill=Wh, outline=K, w=1.2)
    poly(d, Tm(bez((-.35, -.1), (-.4, .6), (0, .95), (.05, .95), 10) + bez((.05, .95), (.3, .7), (.5, .2), (.3, -.25), 10)), fill=PALE)
    line(d, Tm(bez((-.84, .1), (-.5, .75), (.15, 1.05), (.6, .3), 14)), K, 1)
    sp = Tm([(-.02, .6), (.1, -.36)]); line(d, sp, K, r * .26); line(d, sp, Y, r * .16)
jx, jy = 322, WALL + 14
for hx, hy, r, an in [(262, 150, 24, -.5), (318, 92, 27, 0), (372, 160, 23, .55), (300, 200, 20, -.2), (350, 232, 19, .3)]:
    c = bez((jx, jy - 96), (jx, jy - 150), (hx + 1.6 * r * math.sin(-an), hy + 1.6 * r * math.cos(an) + 40), (hx + 1.6 * r * math.sin(-an), hy + 1.6 * r * math.cos(an)))
    line(d, c, K, 5.6); line(d, c, G, 3.6)
for tipx, tipy, wd in [(246, 262, 20), (396, 250, 18)]:
    lf = bez((jx, jy - 96), (jx + (tipx - jx) * .1 - 22, jy - 150), ((jx + tipx) / 2, tipy - 30), (tipx, tipy)) + bez((tipx, tipy), ((jx + tipx) / 2 + 10, tipy + 34), (jx + 14, jy - 120), (jx, jy - 96))
    poly(d, lf, fill=G, outline=K, w=1.1); line(d, [(jx, jy - 98), (tipx, tipy)], LIME, 1.2)
for hx, hy, r, an in [(262, 150, 24, -.5), (318, 92, 27, 0), (372, 160, 23, .55), (300, 200, 20, -.2), (350, 232, 19, .3)]:
    mini_calla(hx, hy, r, an)
jug = bez((jx - 16, jy - 100), (jx - 20, jy - 80), (jx - 48, jy - 60), (jx - 40, jy - 22), 14) + bez((jx - 40, jy - 22), (jx - 34, jy), (jx + 34, jy), (jx + 40, jy - 22), 10) + bez((jx + 40, jy - 22), (jx + 48, jy - 60), (jx + 20, jy - 80), (jx + 16, jy - 100), 14)
poly(d, jug, fill=Wh, outline=K, w=1.6)
for yy, hw in [(jy - 88, 17), (jy - 12, 37)]:
    line(d, [(jx - hw, yy), (jx + hw, yy)], B, 3)
for i in range(7):
    x = jx - 33 + i * 11
    poly(d, [(x, jy - 44), (x + 5.5, jy - 60), (x + 11, jy - 44), (x + 5.5, jy - 28)], fill=B if i % 2 == 0 else Y, outline=B, w=1)
    circ(d, x + 5.5, jy - 44, 2, fill=Wh)
for i in range(9):
    circ(d, jx - 28 + i * 7, jy - 72 + 2 * math.cos(i), 2, fill=B)
d.arc([(jx + 30) * S, (jy - 84) * S, (jx + 62) * S, (jy - 36) * S], 250, 100, fill=K, width=5 * S)
d.arc([(jx + 31) * S, (jy - 83) * S, (jx + 61) * S, (jy - 37) * S], 250, 100, fill=B, width=3 * S)

# --- whole melon, back left --------------------------------------------------------------
mx, my, mrx, mry = 108, 372, 104, 72
def ell(cx, cy, rx, ry, n=90, a0=0, a1=2 * math.pi):
    return [(cx + rx * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
poly(d, ell(mx, my, mrx, mry), fill=G, outline=K, w=1.8)
for k in range(-4, 5):   # jagged dark stripes along meridians
    f = k / 4.6
    left, right = [], []
    for i in range(41):
        t = -1 + i / 20; yy = my + mry * .985 * t; half = math.sqrt(max(0, 1 - t * t))
        xc = mx + mrx * f * half; wd = (7 - abs(k) * .8) * half + 0.3
        jag = 3.2 * ((i % 2) * 2 - 1) * half
        left.append((xc - wd + jag, yy)); right.append((xc + wd - jag * .7, yy))
    poly(d, left + right[::-1], fill=DKG)
    line(d, [((l[0] + r[0]) / 2, l[1]) for l, r in zip(left, right)][3:-3], K, .8)
poly(d, ell(mx - 30, my - 34, 26, 9), fill=LIME)
poly(d, ell(mx, my, mrx, mry), outline=K, w=1.8)
line(d, [(mx + 2, my - mry), (mx + 6, my - mry - 9), (mx + 14, my - mry - 12)], K, 4); line(d, [(mx + 2, my - mry), (mx + 6, my - mry - 9), (mx + 14, my - mry - 12)], G, 2)

def seed(x, y, a, sz):
    pts = [(x + sz * (1.0 * math.cos(t) * (1 - .35 * math.cos(t))) , y + sz * .5 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]]
    poly(d, rot(pts, a, (x, y)), fill=K)
    circ(d, x - .2 * sz * math.cos(a), y - .2 * sz * math.sin(a) - .5, sz * .16, fill=Wh)

# --- the cut half, facing us ------------------------------------------------------------------
hx, hy = 236, 450
for rx, ry, col in [(118, 100, G), (111, 93, LIME), (107, 89, Wh), (97, 79, PINK), (93, 75, R)]:
    poly(d, ell(hx, hy, rx, ry), fill=col, outline=K if col == G else None, w=1.8)
for i in range(30):   # rind stripes seen edge-on
    a = i * 2 * math.pi / 30
    line(d, [(hx + 112 * math.cos(a), hy + 94 * math.sin(a)), (hx + 118 * math.cos(a + .05), hy + 100 * math.sin(a + .05))], DKG, 2.2)
for i in range(150):  # flesh grain
    a = rnd.uniform(0, 2 * math.pi); q = rnd.uniform(.12, .95)
    line(d, [(hx + 90 * q * math.cos(a), hy + 72 * q * math.sin(a)), (hx + 90 * (q + .05) * math.cos(a), hy + 72 * (q + .05) * math.sin(a))], PINK if rnd.random() < .7 else DKR, .9)
for i in range(3):    # the three seedless lobes
    a = -math.pi / 2 + i * 2 * math.pi / 3
    line(d, bez((hx, hy), (hx + 30 * math.cos(a + .5), hy + 24 * math.sin(a + .5)), (hx + 50 * math.cos(a - .3), hy + 40 * math.sin(a - .3)), (hx + 66 * math.cos(a), hy + 54 * math.sin(a))), PINK, 1.6)
for ring, n, off in [(.42, 9, 0), (.58, 15, .2), (.74, 21, .1)]:
    for i in range(n):
        a = off + i * 2 * math.pi / n + rnd.uniform(-.06, .06)
        if abs(((a + math.pi / 2) % (2 * math.pi / 3)) - 0) < .12: continue
        seed(hx + 93 * ring * math.cos(a), hy + 75 * ring * math.sin(a), math.atan2(75 * math.sin(a), 93 * math.cos(a)), 5.2)
poly(d, ell(hx, hy, 118, 100), outline=K, w=1.8)

# --- wedges, front left --------------------------------------------------------------------------
def wedge(cx, cy, r, tilt):
    a0, a1 = math.radians(28), math.radians(152)
    def arc(rr): return [(cx + rr * math.cos(a0 + (a1 - a0) * i / 30), cy - r * .62 + rr * math.sin(a0 + (a1 - a0) * i / 30) * .9) for i in range(31)]
    tip = (cx, cy - r * .78)
    for rr, col in [(r, G), (r * .93, Wh), (r * .84, R)]:
        poly(d, rot([tip] + arc(rr), tilt, (cx, cy)), fill=col)
    poly(d, rot(arc(r) + arc(r * .93)[::-1], tilt, (cx, cy)), fill=G)
    for i in range(0, 31, 3):
        p0, p1 = arc(r * .945)[i], arc(r * .995)[i]
        line(d, rot([p0, p1], tilt, (cx, cy)), DKG, 1.6)
    poly(d, rot([tip] + arc(r), tilt, (cx, cy)), outline=K, w=1.6)
    for u, v in [(-.28, .38), (0, .3), (.28, .38), (-.14, .58), (.14, .58), (0, .05), (-.42, .62), (.42, .62)]:
        sx, sy = rot([(cx + u * r, cy - r * .62 + v * r)], tilt, (cx, cy))[0]
        seed(sx, sy, math.pi / 2 + tilt + u, 4.2)
wedge(70, 540, 78, -.16)
wedge(150, 566, 70, .22)
# knife
poly(d, [(250, 574), (356, 560), (372, 566), (252, 582)], fill=Wh, outline=K, w=1.3)
line(d, [(262, 577), (350, 565)], PALE, 1)
poly(d, [(372, 566), (398, 560), (400, 572), (374, 574)], fill=Y, outline=K, w=1.3)
circ(d, 380, 568, 1.3, fill=K); circ(d, 391, 566, 1.3, fill=K)
# stray seeds on the table
for x, y, an in [(204, 580, .3), (228, 568, 1.2), (30, 590, 2.0), (322, 590, .8), (300, 546, 2.6)]:
    poly(d, rot([(x + 4.4 * math.cos(t), y + 2.4 * math.sin(t)) for t in [i * math.pi / 6 for i in range(12)]], an, (x, y)), fill=OCHRE, outline=Wh, w=.7)
save(im)

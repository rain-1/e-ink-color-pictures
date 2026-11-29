"""Evening — 'Take the "A" Train' for Billy Strayhorn (b. 29 Nov 1915): Harlem at dusk, cut open to show the express."""
import math, random
from ink import *
import ink as _ink
_ink.LINE_WEIGHT.update({"K": 1.3, "Y": 1.5, "W": 1.4})
random.seed(1915)
K, Wh, Rd, Yl, Bl, Gr = (ink(c) for c in "KWRYBG")
navy = ink("B", "K", .55); maroon = ink("R", "K", .45); dark = ink("R", "K", .7); ochre = ink("Y", "K", .35)
brick = ink("R", "Y", .22); orange = ink("R", "Y", .5); cream = ink("W", "Y", .4); skin = ink("W", "R", .2)
grey = ink("W", "K", .4); lgrey = ink("W", "K", .15, "hl"); steel = ink("W", "B", .2, "hl"); purple = ink("B", "R", .45)
earth = ink("K", "R", .28, "diag"); earth2 = ink("K", "R", .45, "gaid"); rock = ink("K", "W", .3, "dot"); glow = ink("Y", "W", .5)
dgreen = ink("G", "K", .45); tile = ink("W", "B", .1)
o = []
ST = 330                                                  # street level
# --- dusk sky
bands = ramp("K", "B", 9, .45, 1.0) + ramp("B", "R", 9, .08, .6) + ramp("R", "Y", 9, .15, .95)
bh = 262 / len(bands)
for i, c in enumerate(bands):
    o.append(rect(0, i * bh - .5, W, bh + 1, c))
for i in range(46):
    x, y = random.random() * W, random.random() * 95
    o.append(circ(x, y, random.choice((.7, .7, 1, 1.4)), Wh))
for cx, cy, w in ((90, 150, 120), (300, 128, 150), (200, 186, 170), (40, 205, 90), (350, 214, 110)):   # cloud bars
    o.append(ell(cx, cy, w / 2, 3.2, purple)); o.append(ell(cx + 8, cy + 3.5, w / 2.6, 1.8, Rd))
# sax rings (static player: evenly spaced), drawn behind the roofs
SXX, SXY = 262, 150
for i in range(1, 9):
    o.append(circ(SXX, SXY, i * 13, None, Yl, 1.2))
# --- far skyline
x = 0
while x < W:
    w = random.choice((10, 14, 18, 24)); h = random.choice((30, 44, 58, 70, 90))
    top = 262 - h
    o.append(rect(x, top, w, h + 80, navy))
    if h > 60 and w > 12:
        o.append(rect(x + w * .3, top - 10, w * .4, 10, navy)); o.append(line(x + w / 2, top - 10, x + w / 2, top - 24, navy, 1.4))
    for wy in range(int(top) + 4, 262, 6):
        for wx in range(int(x) + 2, int(x + w) - 2, 4):
            if random.random() < .3:
                o.append(rect(wx, wy, 1.6, 2.4, Yl))
    x += w + random.choice((0, 0, 2))
# --- brownstones
def building(x0, w, top, col, floors, per, trim=Wh, escape=False, tower=False):
    g = rect(x0, top, w, ST - top, col, K, 1)
    for yy in range(int(top) + 3, ST, 4):                           # brick courses
        g += line(x0 + 1, yy, x0 + w - 1, yy, K, .35)
    g += rect(x0 - 2, top - 5, w + 4, 6, K)                          # cornice
    for dx in range(int(x0), int(x0 + w), 5):
        g += rect(dx + 1, top + 1, 2.5, 3, K)
    g += rect(x0 - 2, top - 7, w + 4, 2, trim)
    fh = (ST - top - 34) / floors
    ww = min(13, (w - 10) / per - 5); wh = fh * .62
    gap = (w - per * ww) / (per + 1)
    for f in range(floors):
        wy = top + 9 + f * fh
        for p in range(per):
            wx = x0 + gap + p * (ww + gap)
            lit = random.random() < .58
            g += rect(wx - 1.5, wy - 3, ww + 3, 2.5, trim, K, .4)                       # lintel
            g += rect(wx, wy, ww, wh, (Yl if random.random() < .75 else cream) if lit else navy, K, .9)
            g += rect(wx - 1.5, wy + wh, ww + 3, 2, trim, K, .4)                       # sill
            g += line(wx, wy + wh * .5, wx + ww, wy + wh * .5, K, .7)
            if lit:
                r = random.random()
                if r < .3:                                                              # someone at the window
                    g += circ(wx + ww * .5, wy + wh * .72, ww * .2, K) + rect(wx + ww * .2, wy + wh * .86, ww * .6, wh * .14, K)
                elif r < .5:
                    g += poly([(wx, wy), (wx + ww * .45, wy), (wx, wy + wh)], Rd) + poly([(wx + ww, wy), (wx + ww * .55, wy), (wx + ww, wy + wh)], Rd)
                elif r < .62:
                    g += rect(wx + ww * .3, wy + wh * .8, ww * .4, wh * .2, maroon) + circ(wx + ww * .5, wy + wh * .7, ww * .22, Gr)
            elif random.random() < .25:
                g += line(wx + 1, wy + wh * .3, wx + ww - 1, wy + wh * .3, Wh, .6)
        if escape:
            py = wy + wh + 3
            g += rect(x0 + gap - 4, py, w - 2 * gap + 8, 1.6, K)
            g += rect(x0 + gap - 4, py - 8, w - 2 * gap + 8, 1, K)
            for rx_ in range(int(x0 + gap - 4), int(x0 + w - gap + 5), 4):
                g += line(rx_, py - 8, rx_, py, K, .5)
            if f < floors - 1:
                a, b = (x0 + gap + 2, x0 + w - gap - 2) if f % 2 else (x0 + w - gap - 2, x0 + gap + 2)
                g += line(a, py, b, py + fh, K, 1.1) + line(a, py - 3, b, py + fh - 3, K, .6)
    if tower:                                                          # rooftop water tank
        tx = x0 + w * .68
        g += poly([(tx - 9, top - 30), (tx + 9, top - 30), (tx + 10, top - 12), (tx - 10, top - 12)], ochre, K, 1)
        g += poly([(tx - 11, top - 30), (tx, top - 40), (tx + 11, top - 30)], K)
        for q in (-6, -2, 2, 6):
            g += line(tx + q, top - 30, tx + q * 1.1, top - 12, K, .5)
        g += line(tx - 10, top - 20, tx + 10, top - 20, K, .9)
        for q in (-8, 8):
            g += line(tx + q, top - 12, tx + q, top - 5, K, 1.3)
        g += line(tx - 8, top - 12, tx + 8, top - 5, K, .7) + line(tx + 8, top - 12, tx - 8, top - 5, K, .7)
    for cxm in (x0 + 8, x0 + w - 14):                                  # chimneys
        if random.random() < .6:
            g += rect(cxm, top - 17, 6, 12, maroon, K, .8) + rect(cxm - 1, top - 19, 8, 2.5, K)
    return g
o.append(building(215, 86, 176, dark, 6, 4, cream, escape=True, tower=True))
o.append(building(0, 72, 222, maroon, 4, 3, Wh))
o.append(building(72, 80, 200, Rd, 5, 4, Wh, tower=True))
o.append(building(152, 64, 236, ochre, 3, 3, Wh, escape=True))
o.append(building(300, 100, 224, brick, 4, 5, Wh))
# the saxophonist on the tall roof
px, py = 248, 171
o.append(rect(px - 3.4, py - 19, 6.8, 12, Wh, K, .6)); o.append(rect(px - 3, py - 8, 2.6, 8, Wh, K, .4)); o.append(rect(px + .6, py - 8, 2.6, 8, Wh, K, .4))
o.append(circ(px, py - 22, 2.8, maroon, K, .5)); o.append(rect(px - 3.6, py - 26, 7.2, 1.4, K)); o.append(rect(px - 2.4, py - 29, 4.8, 3.4, K))
o.append(path(f"M{px+2},{py-19} l7,9 q2,4 5,0 l1,-4", None, Yl, 2)); o.append(circ(px + 14.5, py - 15, 2.4, Yl, K, .5))
# --- ground floors: doors, stoops, the club
def stoop(dx, col=maroon):
    g = rect(dx - 7, ST - 30, 14, 24, K) + rect(dx - 5, ST - 28, 10, 22, col) + rect(dx - 5, ST - 28, 10, 6, Yl, K, .5) + circ(dx + 3, ST - 14, .9, Yl)
    for s in range(3):
        g += rect(dx - 9 - s * 2, ST - 6 + s * 2, 18 + s * 4, 2, lgrey, K, .4)
    g += line(dx - 10, ST - 16, dx - 14, ST, K, 1) + line(dx + 10, ST - 16, dx + 14, ST, K, 1)
    return g
o.append(stoop(36, Gr)); o.append(stoop(184, Bl)); o.append(stoop(258, Rd))
for bx in (8, 56):
    o.append(rect(bx, ST - 26, 12, 14, Yl, K, .9)); o.append(line(bx + 6, ST - 26, bx + 6, ST - 12, K, .6))
# club in the red building
o.append(rect(76, ST - 34, 72, 34, K)); o.append(rect(80, ST - 22, 28, 18, Yl, K, .8)); o.append(rect(118, ST - 26, 14, 26, maroon, K, .8))
o.append(rect(118, ST - 26, 14, 8, Yl, K, .5))
for q in range(3):                                                     # band seen through the window
    o.append(circ(86 + q * 8, ST - 13, 2, K)); o.append(rect(84 + q * 8, ST - 11, 4, 7, K))
o.append(line(100, ST - 16, 106, ST - 8, K, 1)); o.append(ell(104, ST - 8, 3, 4, K))
o.append(poly([(74, ST - 34), (150, ST - 34), (154, ST - 26), (70, ST - 26)], Rd, K, .8))
for q in range(74, 152, 8):
    o.append(poly([(q, ST - 34), (q + 4, ST - 34), (q + 4.3, ST - 26), (q - .3, ST - 26)], Wh))
o.append(rect(134, ST - 98, 16, 60, K, Yl, 1.2))
for i, ch in enumerate("JAZZ"):
    o.append(text(142, ST - 84 + i * 13.8, ch, 12.5, Rd if i % 2 == 0 else Yl, "DejaVu Sans", weight="bold"))
# shop + subway kiosk in the last building
o.append(rect(304, ST - 30, 40, 30, K)); o.append(rect(307, ST - 24, 34, 18, cream, K, .6)); o.append(rect(304, ST - 34, 40, 5, Gr, K, .6))
for q in range(5):
    o.append(circ(311 + q * 6.5, ST - 10, 2.2, (Rd, Yl, Gr, orange, Rd)[q], K, .3))
o.append(rect(310, ST - 21, 28, 5, Wh, K, .4))
KX = 356
o.append(rect(KX, ST - 24, 40, 3, Gr, K, .6)); o.append(rect(KX, ST - 21, 2.5, 21, Gr, K, .5)); o.append(rect(KX + 37.5, ST - 21, 2.5, 21, Gr, K, .5))
for q in range(KX + 6, KX + 37, 5):
    o.append(line(q, ST - 14, q, ST, Gr, 1.2))
o.append(line(KX, ST - 14, KX + 40, ST - 14, Gr, 1.4))
for gx in (KX + 1, KX + 39):
    o.append(line(gx, ST - 24, gx, ST - 34, Gr, 1.6)); o.append(circ(gx, ST - 38, 4.4, Gr, K, .6)); o.append(circ(gx, ST - 38, 2.2, Wh))
o.append(rect(KX - 2, ST - 50, 44, 13, K, Wh, .9)); o.append(text(KX + 20, ST - 40, "SUBWAY", 9, Wh, "DejaVu Sans", weight="bold"))
# street lamps
for lx in (60, 205, 290):
    o.append(circ(lx, ST - 62, 11, glow)); o.append(circ(lx, ST - 62, 5, Yl, K, .6)); o.append(circ(lx, ST - 62, 2.2, Wh))
    o.append(rect(lx - 1.2, ST - 57, 2.4, 57, K)); o.append(rect(lx - 3, ST - 4, 6, 4, K)); o.append(rect(lx - 4, ST - 58, 8, 1.6, K))
# people
def person(x, s, coat, hat=None, flip=1, skirt=False):
    g = ""
    if skirt:
        g += poly([(x - 4 * s, ST - 5 * s), (x - 2.5 * s, ST - 19 * s), (x + 2.5 * s, ST - 19 * s), (x + 4 * s, ST - 5 * s)], coat, K, .5)
        g += rect(x - 2 * s, ST - 5 * s, 1.4 * s, 5 * s, K) + rect(x + .6 * s, ST - 5 * s, 1.4 * s, 5 * s, K)
    else:
        g += rect(x - 2.8 * s, ST - 20 * s, 5.6 * s, 12 * s, coat, K, .5)
        g += line(x - 1.4 * s, ST - 8 * s, x - 2.6 * s * flip, ST, K, 2 * s) + line(x + 1.4 * s, ST - 8 * s, x + 2.6 * s * flip, ST, K, 2 * s)
    g += circ(x, ST - 22.6 * s, 2.6 * s, maroon if random.random() < .7 else skin, K, .4)
    if hat == "fedora":
        g += rect(x - 4 * s, ST - 25.4 * s, 8 * s, 1.3 * s, K) + rect(x - 2.5 * s, ST - 28 * s, 5 * s, 3 * s, K)
    if hat == "cloche":
        g += path(f"M{x-3*s},{ST-23*s} a3,3.2 0 0 1 {6*s},0 Z", coat if coat != K else Rd, K, .4)
    return g
for x, s, c, h, f, sk in ((16, 1.05, Bl, "fedora", 1, False), (24, 1.0, Rd, "cloche", 1, True), (108, 1.05, Yl, "cloche", -1, True),
                          (116, 1.1, K, "fedora", 1, False), (168, 1.0, Wh, "fedora", -1, False), (236, 1.05, Gr, "cloche", 1, True),
                          (276, 1.1, navy, "fedora", 1, False), (350, .95, Rd, None, -1, True)):
    o.append(person(x, s, c, h, f, sk))
o.append(path(f"M128,{ST-5} h9 l2,-3 h3 v3 h-2 v5 h-1.5 v-4 h-8 v4 h-1.5 Z", Wh, K, .5))      # a small dog
# taxi
tx = 206
o.append(path(f"M{tx},{ST-5} v-7 h8 l6,-8 h20 l7,8 h9 v7 Z", Yl, K, 1)); o.append(poly([(tx + 15, ST - 18), (tx + 23, ST - 18), (tx + 23, ST - 12), (tx + 10.5, ST - 12)], navy)); o.append(poly([(tx + 25, ST - 18), (tx + 33, ST - 18), (tx + 38, ST - 12), (tx + 25, ST - 12)], navy))
for q in range(tx + 4, tx + 48, 4):
    o.append(rect(q, ST - 10, 2, 2, K if (q // 4) % 2 else Yl))
o.append(circ(tx + 11, ST - 4, 4.4, K)); o.append(circ(tx + 11, ST - 4, 1.6, Wh)); o.append(circ(tx + 39, ST - 4, 4.4, K)); o.append(circ(tx + 39, ST - 4, 1.6, Wh))
o.append(rect(tx + 20, ST - 23, 8, 3, Wh, K, .4)); o.append(circ(tx + 1, ST - 9, 1.5, Wh))
o.append(path(f"M300,{ST} v-8 h-2 v-3 h2 v-2 h4 v2 h2 v3 h-2 v8 Z", Rd, K, .5))                  # hydrant
# --- pavement and the cut ground
o.append(rect(0, ST, W, 5, grey)); o.append(line(0, ST, W, ST, K, 1)); o.append(rect(0, ST + 5, W, 6, K))
for q in range(0, W, 22):
    o.append(line(q, ST, q, ST + 5, K, .6))
TC, TF = 412, 520                                                     # tunnel ceiling / platform bottom
o.append(rect(0, ST + 11, W, TC - ST - 11, earth))
o.append(path(f"M0,{ST+40} q60,-12 120,2 t140,-4 t140,6 V{TC} H0 Z", earth2))
for i in range(70):
    x, y = random.random() * W, ST + 14 + random.random() * (TC - ST - 20)
    o.append(ell(x, y, 1.5 + random.random() * 3, 1 + random.random() * 1.6, random.choice((rock, rock, K, maroon)), rot=random.random() * 60))
# the rumble: rings from the nose of the train, squeezed ahead of it
NX, NY = 112, 468
rum = "".join(circ(NX + i * 7, NY, 30 + i * 13, None, Wh, 1.1, 'stroke-dasharray="2.5 3.5"') for i in range(1, 22))
o.append(clip("soil", rect(0, ST + 12, W, TC - ST - 13)))
o.append(group(rum, extra='clip-path="url(#soil)"'))
# pipes
o.append(rect(0, ST + 20, W, 5, Gr, K, .7)); o.append(rect(0, ST + 36, 250, 7, Bl, K, .7)); o.append(rect(250, ST + 36, 7, 30, Bl, K, .7)); o.append(rect(250, ST + 60, 150, 7, Bl, K, .7))
o.append(line(0, ST + 54, 240, ST + 54, Yl, 2)); o.append(line(240, ST + 54, 240, ST + 14, Yl, 2))
for q in range(18, W, 46):
    o.append(rect(q, ST + 19, 3, 7, K)); 
for q in (60, 150, 320):
    o.append(rect(q, ST + 35 + (24 if q > 250 else 0), 4, 9, K))
o.append(circ(196, ST + 39.5, 6, Rd, K, .8)); o.append(line(190, ST + 39.5, 202, ST + 39.5, K, 1)); o.append(line(196, ST + 33.5, 196, ST + 45.5, K, 1))
o.append(path(f"M40,{ST+70} q6,-6 12,0 q-6,5 -12,0 M52,{ST+70} l5,-3 v6 Z", Wh, K, .5))          # a fossil fish, why not
# stairwell from the kiosk down to the mezzanine
stairs = [(KX + 6, ST + 5), (KX + 36, ST + 5), (KX + 36, ST + 30), (316, TC), (286, TC), (KX + 6, ST + 30)]
o.append(poly(stairs, tile, K, 1))
for i in range(11):
    t = i / 11
    sx_ = KX + 30 - t * 62; sy_ = ST + 16 + t * 66
    o.append(path(f"M{sx_},{sy_} h-5.6 v6", None, K, 1))
o.append(line(KX + 34, ST + 8, 300, TC - 12, Gr, 1.4))
o.append(group(person(330, .9, Rd, "cloche", -1, True), f"translate(0,{58})"))
# --- the station and the tunnel
o.append(rect(0, TC, W, TF - TC, tile)); o.append(rect(0, TC - 6, W, 8, K))
for q in range(6, W, 16):
    o.append(circ(q, TC - 2, 1.1, grey))
for yy in range(TC + 8, TF - 18, 7):
    o.append(line(0, yy, 130, yy, lgrey, .6))
for xx in range(0, 130, 9):
    o.append(line(xx, TC + 2, xx, TF - 18, lgrey, .6))
o.append(rect(0, TC + 20, 130, 5, Bl)); o.append(rect(0, TC + 27, 130, 1.6, Yl))
o.append(rect(0, TC + 2, 10, TF - TC - 20, K))                           # tunnel mouth, where it came from... and goes
o.append(poly([(NX, NY - 14), (10, NY - 40), (10, NY + 30), (NX, NY + 2)], glow))      # headlight beam
for i in range(1, 7):                                                   # squeezed wavefronts ahead of the nose
    o.append(path(f"M{NX-6-i*6},{NY-22-i*2} q{-7-i},{22+i*2} 0,{44+i*4}", None, Bl, 1.3))
o.append(rect(28, TC + 30, 66, 24, Bl, K, 1)); o.append(rect(31, TC + 33, 60, 18, Wh, K, .5)); o.append(text(61, TC + 47, "125 ST", 13, K, "DejaVu Sans", weight="bold"))
# train
def car(x0, front=False):
    L = 150
    g = path(f"M{x0},{TF-14} v-58 q0,-8 8,-8 h{L-16} q8,0 8,8 v58 Z", steel, K, 1.3)
    g += path(f"M{x0+2},{TF-72} q0,-7 7,-7 h{L-18} q7,0 7,7 Z", navy, K, .8)
    g += rect(x0, TF - 38, L, 7, Bl, K, .6) + line(x0, TF - 27, x0 + L, TF - 27, K, .6)
    for q in range(x0 + 4, x0 + L - 2, 6):
        g += circ(q, TF - 23, .7, K)
    doors = (x0 + 34, x0 + 100)
    for d in doors:
        g += rect(d, TF - 68, 20, 54, steel, K, 1) + line(d + 10, TF - 68, d + 10, TF - 14, K, .8)
        g += rect(d + 2, TF - 64, 6.5, 16, Yl, K, .6) + rect(d + 11.5, TF - 64, 6.5, 16, Yl, K, .6)
    wins = [x0 + 12, x0 + 58, x0 + 78, x0 + 124]
    for wx in wins:
        g += rect(wx, TF - 64, 18, 18, Yl, K, .9) + line(wx + 9, TF - 64, wx + 9, TF - 46, K, .5)
        for hx in (wx + 4.5, wx + 13.5):
            if random.random() < .75:
                g += circ(hx, TF - 53, 2.6, random.choice((K, maroon, navy))) + rect(hx - 3, TF - 50.5, 6, 4.5, random.choice((K, Rd, Bl)))
                if random.random() < .35:
                    g += rect(hx - 3.6, TF - 56.2, 7.2, 1.2, K)
    if front:
        g += rect(x0 + 3, TF - 64, 7, 16, Wh, K, .7) + circ(x0 + 6.5, TF - 55, 2.2, K)      # motorman
        g += circ(x0 + 2, NY, 4, Wh, K, .9) + circ(x0 + 2, NY + 22, 2.4, Rd, K, .6)
        g += circ(x0 + 68, TF - 28.5, 0, K)
    g += circ(x0 + 69, TF - 34.5, 9.5, Bl, Wh, 1.6) + text(x0 + 69, TF - 30, "A", 13, Wh, "DejaVu Sans", weight="bold")
    return g
o.append(car(NX, True)); o.append(rect(NX + 150, TF - 60, 5, 44, K)); o.append(car(NX + 155))
# platform in front, with people waiting
o.append(rect(0, TF - 16, W, 16, lgrey, K, 1)); o.append(rect(0, TF - 16, W, 3, Yl)); o.append(line(0, TF - 13, W, TF - 13, K, .6))
for q in range(0, W, 28):
    o.append(line(q, TF - 13, q - 8, TF, K, .5))
wait = "".join(person(x, s, c, h, f, sk) for x, s, c, h, f, sk in ((22, 1.25, Rd, "cloche", 1, True), (40, 1.3, K, "fedora", 1, False),
                                                                    (66, 1.2, Yl, None, -1, True), (88, 1.3, Bl, "fedora", -1, False)))
o.append(group(wait, f"translate(0,{TF-8-ST})"))
o.append(rect(96, TF - 22, 8, 14, maroon, K, .6)); o.append(path(f"M98,{TF-22} q2,-5 4,0", None, K, .9))        # a trumpet case, waiting too
# columns
for cx in (6, 136, 262, 388):
    o.append(rect(cx - 2.5, TC + 2, 5, TF - TC - 2, K)); o.append(rect(cx - 5, TC + 2, 10, 4, K)); o.append(rect(cx - 5, TF - 5, 10, 5, K))
    for q in range(TC + 12, TF - 6, 12):
        o.append(circ(cx, q, .8, grey))
# --- bedrock
o.append(rect(0, TF, W, 80, K))
for i, (yy, c) in enumerate(((TF + 4, rock), (TF + 20, earth2), (TF + 34, rock))):
    o.append(path(f"M0,{yy} q50,{8 - i*5} 100,2 t100,{4 - i*3} t100,-3 t100,4 v10 q-50,6 -100,0 t-100,3 t-100,-4 t-100,2 Z", c))
for i in range(40):
    x, y = random.random() * W, TF + 6 + random.random() * 42
    o.append(line(x, y, x + 8 + random.random() * 14, y + random.random() * 6 - 3, K, 1))
o.append(text(200, 584, "TAKE THE “A” TRAIN", 14, Yl, "DejaVu Sans", sp=3, weight="bold"))
o.append(text(200, 596, "Billy Strayhorn · born 29 November 1915", 9.5, Wh, "DejaVu Serif", extra='font-style="italic"'))
finish("".join(o), bg=K)

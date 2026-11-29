"""Night — 'On the coloured light of the double stars' (1842), over Salzburg, where Doppler was born 29 Nov 1803."""
import math, random
from ink import *
import ink as _ink
_ink.LINE_WEIGHT.clear(); _ink.LINE_WEIGHT.update({"W": 1.9, "Y": 1.7, "R": 1.5, "B": 1.5, "G": 1.3})
random.seed(1803)
K, Wh, Rd, Yl, Bl, Gr = (ink(c) for c in "KWRYBG")
navy = ink("K", "B", .45); deep = ink("K", "B", .22); haze = ink("K", "W", .1); rglow = ink("K", "R", .45); bglow = ink("K", "B", .7)
orange = ink("R", "Y", .5); cream = ink("W", "Y", .3); stone = ink("W", "Y", .3, "hl"); shadow = ink("Y", "K", .55, "diag")
roof = ink("K", "R", .4, "diag"); copper = ink("G", "K", .35); grey = ink("K", "W", .35); snow = Wh; sky = ink("B", "W", .4)
o = []
# --- Milky Way: a soft band, then many stars
for i in range(60):
    t = i / 59
    cx, cy = -30 + 470 * t, 330 - 300 * t + 26 * math.sin(t * 7)
    o.append(ell(cx, cy, 34 + 18 * math.sin(t * 5) ** 2, 18 + 9 * math.cos(t * 9) ** 2, haze if i % 3 else deep, rot=-33))
for i in range(520):
    if random.random() < .55:
        t = random.random(); d = random.gauss(0, 20)
        x, y = -30 + 470 * t + d * .55, 330 - 300 * t + 26 * math.sin(t * 7) + d * .83
    else:
        x, y = random.random() * W, random.random() * 400
    r = random.choice((.55, .55, .55, .8, .8, 1.1, 1.5))
    o.append(circ(x, y, r, random.choice((Wh, Wh, Wh, Wh, Yl, sky, Rd if r > .9 else Wh))))
def spark(x, y, r, c):
    return (path(f"M{x-r*3},{y} L{x},{y-r*.5} L{x+r*3},{y} L{x},{y+r*.5} Z M{x},{y-r*3} L{x+r*.5},{y} L{x},{y+r*3} L{x-r*.5},{y} Z", c) + circ(x, y, r, c))
for x, y, r, c in ((38, 118, 2.2, Wh), (352, 96, 2, Yl), (88, 300, 1.8, Wh), (376, 250, 2.2, sky), (30, 220, 1.6, Rd), (306, 304, 1.7, Wh), (120, 86, 1.6, sky)):
    o.append(spark(x, y, r, c))
# --- three spectra: the same dark lines, pushed toward blue, at rest, pulled toward red
spec = ramp("B", "G", 9) + ramp("G", "Y", 9)[1:] + ramp("Y", "R", 9)[1:] + ramp("R", "K", 6, 0, .6)[1:]
lines_at = (.10, .19, .37, .46, .66, .70, .88)
SX, SW = 96, 286
for j, (shift, lab, lc) in enumerate(((-.045, "approaching", sky), (0, "at rest", Wh), (.045, "receding", Rd))):
    y0 = 18 + j * 19
    cw = SW / len(spec)
    for i, c in enumerate(spec):
        o.append(rect(SX + i * cw - .3, y0, cw + .6, 13, c))
    for f in lines_at:
        o.append(rect(SX + (f + shift) * SW - 1, y0, 2.2 if f in (.37, .66) else 1.4, 13, K))
    o.append(rect(SX, y0, SW, 13, None, Wh, .8))
    o.append(text(SX - 6, y0 + 10.5, lab, 10.5, lc, "DejaVu Sans", anchor="end", weight="bold"))
for f in (.37, .66):                                                      # guide ticks at the rest position
    o.append(line(SX + f * SW, 14, SX + f * SW, 76, Wh, .7, 'stroke-dasharray="1.5 2.5"'))
# --- the double star
B = (146, 196); Rr = (268, 160); bary = (216, 176)
rings = ""
for i in range(1, 10):
    rings += circ(B[0], B[1] - i * 6.2, i * 14, None, Bl, 1.3)            # moving toward us (down the page): squeezed below
    rings += circ(Rr[0], Rr[1] + i * 6.2, i * 14, None, Rd, 1.3)          # moving away: stretched below
o.append(clip("skyc", rect(0, 82, W, 300)))
o.append(group(rings, extra='clip-path="url(#skyc)"'))
ang = math.degrees(math.atan2(Rr[1] - B[1], Rr[0] - B[0]))
o.append(ell((B[0] + bary[0]) / 2 - 2, (B[1] + bary[1]) / 2 + 1, 46, 21, None, Wh, 1, rot=ang, extra='stroke-dasharray="3 3"'))
o.append(ell((Rr[0] + bary[0]) / 2 + 1, (Rr[1] + bary[1]) / 2, 34, 15, None, Wh, 1, rot=ang, extra='stroke-dasharray="3 3"'))
o.append(line(bary[0] - 5, bary[1], bary[0] + 5, bary[1], Yl, 1.2)); o.append(line(bary[0], bary[1] - 5, bary[0], bary[1] + 5, Yl, 1.2))
for (x, y), r, g1, g2, core in ((B, 15, bglow, Bl, Wh), (Rr, 21, rglow, Rd, Yl)):
    o.append(circ(x, y, r * 1.9, g1)); o.append(circ(x, y, r * 1.35, g2))
    for q in range(16):
        a = 2 * math.pi * q / 16; r1 = r * (2.5 if q % 4 == 0 else 1.75 if q % 2 == 0 else 1.5)
        o.append(line(x + r * math.cos(a), y + r * math.sin(a), x + r1 * math.cos(a), y + r1 * math.sin(a), g2, 1.2))
    o.append(circ(x, y, r, core if core == Wh else orange)); o.append(circ(x, y, r * .62, core))
    if core == Yl:
        for q in range(7):                                                # a few starspots / granules
            a = q * 2.4; o.append(circ(x + r * .55 * math.cos(a), y + r * .55 * math.sin(a), 1.6, orange))
o.append(path(f"M{B[0]-30},{B[1]-6} v26 m-4,-6 l4,7 l4,-7", None, sky, 1.5))    # velocity arrows
o.append(path(f"M{Rr[0]+38},{Rr[1]+10} v-26 m-4,6 l4,-7 l4,7", None, Rd, 1.5))
# --- waning gibbous moon, rising late
mx, my, mr = 344, 338, 17
o.append(circ(mx, my, mr + 5, deep)); o.append(circ(mx, my, mr, Wh))
o.append(path(f"M{mx},{my-mr} A{mr},{mr} 0 0 1 {mx},{my+mr} A{mr*.55},{mr} 0 0 0 {mx},{my-mr} Z", grey))
for dx, dy, r in ((-6, -5, 3.4), (-9, 4, 2.6), (-2, 6, 3), (-3, -11, 1.8), (2, -2, 1.6)):
    o.append(circ(mx + dx, my + dy, r, ink("W", "K", .3)))
# --- Alps behind, with November snow
def ridge(y0, amp, col, seed, snowline=None):
    rnd = random.Random(seed); pts = []; x = -10
    while x < W + 20:
        pts.append((x, y0 - amp * rnd.random())); x += rnd.choice((14, 20, 28))
    g = poly([(-10, 600)] + pts + [(W + 20, 600)], col)
    if snowline:
        for i in range(1, len(pts) - 1):
            px, py = pts[i]
            if py < pts[i - 1][1] and py < pts[i + 1][1]:
                g += poly([(px, py), (px - 9, py + 11), (px - 4, py + 8), (px - 1, py + 14), (px + 3, py + 8), (px + 8, py + 12)], snow)
    return g
o.append(ridge(410, 50, deep, 7, True)); o.append(ridge(436, 26, navy, 11))
# --- Festungsberg and the fortress, floodlit
hill = [(70, 520), (110, 470), (150, 440), (190, 420), (230, 408), (300, 404), (350, 410), (400, 426), (400, 520)]
o.append(poly(hill, K)); 
for i in range(140):
    x = 80 + random.random() * 320; y = 420 + random.random() * 90
    if y > 520 - (x - 70) * 2.4 or x > 150:
        o.append(path(f"M{x},{y} l-3,6 h6 Z", ink("K", "G", .35) if i % 3 else K))
def block(x, y, w, h, rf=None, rh=8, win=1):
    g = rect(x, y, w, h, stone) + rect(x + w * .72, y, w * .28, h, shadow) + rect(x, y, w, h, None, K, .6)
    if rf == "hip":
        g += poly([(x - 2, y), (x + 5, y - rh), (x + w - 5, y - rh), (x + w + 2, y)], roof, K, .6) + line(x + 5, y - rh, x + w - 5, y - rh, snow, 1.6)
    if rf == "cone":
        g += poly([(x - 2, y), (x + w / 2, y - rh), (x + w + 2, y)], roof, K, .6) + line(x + w / 2 - 2.5, y - rh + 4, x + w / 2, y - rh, snow, 1.6)
    if rf == "crenel":
        for q in range(int(x), int(x + w), 5):
            g += rect(q, y - 3, 3, 3, stone, K, .4)
    for r in range(win):
        for q in range(int(x + 4), int(x + w - 4), 7):
            g += rect(q, y + 5 + r * 9, 2, 3.4, K if random.random() < .7 else Yl)
    return g
o.append(block(150, 424, 60, 16, "crenel", win=0)); o.append(block(120, 446, 44, 14, "crenel", win=0))
o.append(block(188, 388, 170, 26, "crenel", win=2))
o.append(block(236, 352, 62, 38, "hip", 12, win=3)); o.append(block(298, 366, 34, 24, "hip", 9, win=2))
o.append(block(196, 364, 18, 40, "cone", 16, win=3)); o.append(block(338, 370, 20, 40, "cone", 16, win=3))
o.append(block(220, 374, 16, 18, "hip", 6, win=1)); o.append(block(264, 336, 10, 18, "cone", 12, win=1))
o.append(block(356, 398, 34, 20, "hip", 7, win=1))
o.append(line(269, 324, 269, 312, Wh, 1)); o.append(poly([(269, 312), (279, 315), (269, 318)], Rd))
# --- the old town
BK = 528                                                                  # river bank
def house(x, w, h, col, rf=True):
    g = rect(x, BK - h, w, h, col, K, .6)
    if rf:
        g += poly([(x - 1, BK - h), (x + w * .5, BK - h - w * .45), (x + w + 1, BK - h)], roof, K, .6)
        g += line(x + w * .2, BK - h - w * .27 + 1, x + w * .5, BK - h - w * .45, snow, 1.5)
    for wy in range(int(BK - h + 4), BK - 5, 8):
        for wx in range(int(x + 3), int(x + w - 3), 6):
            g += rect(wx, wy, 2.6, 4, Yl if random.random() < .42 else K)
    return g
def tower(x, w, h, cap=copper, spire=False):
    g = rect(x, BK - h, w, h, ink("W", "K", .3, "vl"), K, .7)
    g += rect(x - 1.5, BK - h, w + 3, 2.5, Wh)
    g += rect(x + w * .3, BK - h + 8, w * .4, 9, K) + circ(x + w / 2, BK - h + 28, w * .28, Yl, K, .6)
    if spire:
        g += poly([(x - 1, BK - h), (x + w / 2, BK - h - w * 3.2), (x + w + 1, BK - h)], cap, K, .6)
    else:
        g += path(f"M{x-1},{BK-h} q{-w*.15},{-w*.7} {w*.5+1},{-w*1.0} q{w*.65},{w*.3} {w*.5+1},{w*1.0} Z", cap, K, .6)
        g += rect(x + w * .36, BK - h - w * 1.45, w * .28, w * .5, cap, K, .5) + circ(x + w / 2, BK - h - w * 1.6, w * .22, cap, K, .5)
    g += line(x + w / 2, BK - h - w * (3.2 if spire else 1.8), x + w / 2, BK - h - w * (3.2 if spire else 1.8) - 7, Yl, 1.1)
    return g
x = 0
cols = (navy, deep, grey, navy, ink("K", "R", .3), navy, deep, ink("K", "Y", .25))
back = ""
while x < W:
    w = random.choice((16, 20, 24, 28)); back += house(x, w, random.choice((34, 40, 46, 52)), random.choice(cols)); x += w
o.append(back)
# cathedral: dome between twin towers
o.append(rect(128, BK - 50, 70, 50, ink("W", "K", .35, "vl"), K, .7))
o.append(path(f"M146,{BK-58} a17,19 0 0 1 34,0 Z", copper, K, .7)); o.append(rect(144, BK - 60, 38, 10, ink("W", "K", .3, "vl"), K, .6))
o.append(rect(159, BK - 86, 8, 9, copper, K, .5)); o.append(circ(163, BK - 88, 3, copper, K, .5)); o.append(line(163, BK - 91, 163, BK - 98, Yl, 1.1))
for q in range(148, 180, 6):
    o.append(rect(q, BK - 58, 2.4, 6, K))
o.append(tower(126, 15, 66)); o.append(tower(186, 15, 66))
o.append(poly([(141, BK - 40), (163.5, BK - 52), (186, BK - 40)], Wh, K, .6)); o.append(rect(158, BK - 20, 11, 20, K)); o.append(rect(160, BK - 18, 7, 18, Yl))
for q in (146, 176):
    o.append(rect(q, BK - 34, 5, 9, Yl, K, .5))
o.append(tower(52, 11, 74, roof, spire=True)); o.append(tower(318, 13, 60)); o.append(tower(84, 12, 52, roof))
front = ""; x = -6
while x < W:
    w = random.choice((18, 22, 26)); front += house(x, w, random.choice((16, 20, 24, 28)), random.choice(cols)); x += w + random.choice((0, 0, 3))
o.append(front)
# --- the Salzach, a footbridge, and a man with a telescope
o.append(rect(0, BK, W, 600 - BK, K)); o.append(rect(0, BK, W, 3, grey))
for i in range(150):
    x, y = random.random() * W, BK + 6 + random.random() * 38
    ln = 4 + random.random() * 14
    o.append(line(x, y, x + ln, y, random.choice((Yl, Yl, Bl, Bl, Wh, navy, navy, Rd)), 1.2))
for q in range(6):                                                        # the two stars, found again in the water
    o.append(line(140 - 6 + q, BK + 10 + q * 5, 152 + 6 - q, BK + 10 + q * 5, sky, 1.5)); o.append(line(262 - 8 + q, BK + 8 + q * 5, 276 + 8 - q, BK + 8 + q * 5, Rd, 1.5))
o.append(path(f"M40,{BK+2} Q200,{BK-26} 360,{BK+2}", None, Wh, 2.2)); o.append(path(f"M40,{BK-6} Q200,{BK-34} 360,{BK-6}", None, Wh, 1))
for q in range(17):
    t = q / 16; bx = 40 + 320 * t; by = BK + 2 - 28 * 4 * t * (1 - t) * .5 * 2 * .5 * 2
    by = (1 - t) ** 2 * (BK + 2) + 2 * t * (1 - t) * (BK - 26) + t * t * (BK + 2)
    o.append(line(bx, by, bx, by - 8, Wh, .9))
    if q % 4 == 2:
        o.append(line(bx, by - 8, bx, by - 17, Wh, 1)); o.append(circ(bx, by - 19, 2.4, Yl))
for px in (110, 290):
    o.append(rect(px - 3, BK - 8, 6, 26, grey, K, .5))
tx, ty = 206, BK - 15                                                     # Herr Doppler
o.append(rect(tx - 3, ty - 17, 6, 11, Wh)); o.append(rect(tx - 2.6, ty - 6, 2.2, 6.5, Wh)); o.append(rect(tx + .4, ty - 6, 2.2, 6.5, Wh))
o.append(circ(tx, ty - 20, 2.6, Wh)); o.append(rect(tx - 2.6, ty - 27, 5.2, 5, Wh)); o.append(rect(tx - 4, ty - 22.6, 8, 1.3, Wh))
o.append(line(tx - 13, ty - 12, tx - 4, ty - 25, Yl, 2.4)); o.append(line(tx - 9, ty - 17, tx - 12, ty, Yl, 1)); o.append(line(tx - 9, ty - 17, tx - 6, ty, Yl, 1))
# --- caption
o.append(rect(0, 572, W, 28, K)); o.append(line(20, 573, 380, 573, Yl, .9))
o.append(text(200, 585, "ÜBER DAS FARBIGE LICHT DER DOPPELSTERNE", 10.5, Yl, "DejaVu Serif", sp=1, weight="bold"))
o.append(text(200, 596.5, "Christian Doppler · born in Salzburg, 29 November 1803", 9.5, Wh, "DejaVu Serif", extra='font-style="italic"'))
finish("".join(o), bg=K)

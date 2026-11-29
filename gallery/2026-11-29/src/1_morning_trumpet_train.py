"""Morning — Buys Ballot's trumpet train, Utrecht–Maarssen 1845: the first test of Doppler's idea."""
import math, random
from ink import *
random.seed(1845)
K, Wh, Rd, Yl, Bl, Gr = (ink(c) for c in "KWRYBG")
orange = ink("Y", "R", .5); pink = ink("W", "R", .3); maroon = ink("R", "K", .5)
dgreen = ink("G", "K", .5); lime = ink("G", "Y", .5); lgreen = ink("G", "W", .35)
grey = ink("W", "K", .35, "diag"); lgrey = ink("W", "K", .15); navy = ink("B", "K", .5)
water = ink("B", "W", .3, "hl"); face = ink("W", "R", .2); ochre = ink("Y", "K", .3)
o = []
HZ = 330
# --- sky: blue -> white -> yellow -> orange at the horizon
bands = ramp("B", "W", 14, .12, 1.0) + ramp("W", "Y", 14, .05, .85) + ramp("Y", "R", 6, .1, .45)
bh = HZ / len(bands)
for i, c in enumerate(bands):
    o.append(rect(0, i * bh - .5, W, bh + 1, c))
# sun, half risen
sx, sy = 296, HZ - 4
for r, c in ((58, ink("Y", "W", .4)), (46, Yl), (36, orange)):
    o.append(circ(sx, sy, r, c))
o.append(circ(sx, sy, 27, Rd)); o.append(circ(sx, sy, 27, None, Wh, 1.5))
for k in range(28):                                  # rays
    a = math.pi + math.pi * (k + .5) / 28
    r0, r1 = 62, 62 + (22 if k % 2 else 12)
    o.append(line(sx + r0 * math.cos(a), sy + r0 * math.sin(a), sx + r1 * math.cos(a), sy + r1 * math.sin(a), orange, 1.4))
# clouds: long strati with lit undersides
def cloud(cx, cy, w, h, top, under):
    s = ell(cx, cy + h * .25, w * .5, h * .45, under)
    for k in range(7):
        t = k / 6
        s += ell(cx - w * .42 + w * .84 * t, cy - h * .15 * math.sin(math.pi * t), w * .16, h * (.35 + .25 * math.sin(math.pi * t)), top)
    return s
for cx, cy, w, h, tp, un in ((80, 70, 150, 26, Wh, pink), (310, 40, 130, 20, Wh, lgrey), (210, 128, 190, 24, pink, orange),
                             (60, 190, 120, 18, Wh, pink), (350, 175, 110, 16, pink, orange), (150, 246, 150, 14, orange, Rd),
                             (30, 270, 90, 10, pink, orange), (385, 262, 80, 10, Wh, orange)):
    o.append(cloud(cx, cy, w, h, tp, un))
# geese
for k in range(-5, 6):
    gx, gy = 120 + k * 11, 100 + abs(k) * 7
    o.append(path(f"M{gx-5},{gy+2} Q{gx-2},{gy-3} {gx},{gy} Q{gx+2},{gy-3} {gx+5},{gy+2}", None, K, 1.4))
# --- Doppler rings from the trumpet wagon (heading left): squeezed ahead, stretched behind
TX, TY = 214, 372
ring = []
for i in range(1, 15):
    cx, r = TX + i * 13, i * 27
    ring.append(path(f"M{cx-r:.1f},{TY} A{r},{r} 0 0 1 {cx:.1f},{TY-r:.1f}", None, Bl, 1.5))
    ring.append(path(f"M{cx:.1f},{TY-r:.1f} A{r},{r} 0 0 1 {cx+r:.1f},{TY}", None, Rd, 1.5))
o.append(clip("sky", rect(0, 0, W, HZ - 6)))
o.append(group("".join(ring), extra='clip-path="url(#sky)"'))
# --- distant land
pts = [(0, HZ + 6)]
x = 0
while x < W:
    pts.append((x, HZ - 3 - random.random() * 6)); x += random.choice((3, 4, 6, 9))
pts.append((W, HZ + 6))
o.append(poly(pts, dgreen))
for px in range(318, 400, 9):                        # poplars
    hh = 26 + random.random() * 10
    o.append(ell(px, HZ - hh / 2, 3.2, hh / 2, dgreen)); o.append(line(px, HZ, px, HZ - hh * .5, K, .8))
# church
o.append(rect(236, HZ - 20, 22, 20, navy)); o.append(poly([(240, HZ - 20), (245, HZ - 52), (250, HZ - 20)], navy))
o.append(rect(238, HZ - 30, 14, 12, navy)); o.append(line(245, HZ - 52, 245, HZ - 58, K, 1))
# farm
o.append(rect(150, HZ - 12, 30, 12, Wh)); o.append(poly([(146, HZ - 12), (158, HZ - 26), (176, HZ - 26), (184, HZ - 12)], Rd))
o.append(rect(160, HZ - 8, 4, 8, K)); o.append(rect(170, HZ - 9, 4, 4, K)); o.append(rect(176, HZ - 32, 3, 8, maroon))
o.append(poly([(186, HZ), (190, HZ - 14), (204, HZ - 14), (208, HZ)], ochre))   # haystack
# windmills
def mill(cx, base, s, ang):
    g = poly([(cx - 9 * s, base), (cx - 5 * s, base - 34 * s), (cx + 5 * s, base - 34 * s), (cx + 9 * s, base)], maroon, K, .8)
    g += poly([(cx - 11 * s, base - 12 * s), (cx + 11 * s, base - 12 * s), (cx + 10 * s, base - 14 * s), (cx - 10 * s, base - 14 * s)], Wh, K, .6)
    g += path(f"M{cx-6*s},{base-34*s} Q{cx},{base-46*s} {cx+6*s},{base-34*s} Z", Wh, K, .8)
    g += rect(cx - 2 * s, base - 8 * s, 4 * s, 8 * s, K); g += rect(cx - 1.5 * s, base - 26 * s, 3 * s, 4 * s, K)
    hx, hy = cx, base - 38 * s
    for q in range(4):
        a = ang + q * math.pi / 2
        ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux
        L = 34 * s
        g += line(hx, hy, hx + ux * L, hy + uy * L, K, 1.3)
        for d in (5 * s,):
            g += line(hx + ux * 8 * s + vx * d, hy + uy * 8 * s + vy * d, hx + ux * L + vx * d, hy + uy * L + vy * d, K, .8)
        n = 7
        for j in range(n + 1):
            t = 8 * s + (L - 8 * s) * j / n
            g += line(hx + ux * t, hy + uy * t, hx + ux * t + vx * 5 * s, hy + uy * t + vy * 5 * s, K, .7)
    g += circ(hx, hy, 1.8 * s, Rd, K, .6)
    return g
o.append(mill(74, HZ + 4, 1.5, .5)); o.append(mill(24, HZ - 1, .6, 1.0)); o.append(mill(130, HZ - 2, .5, .2))
# --- fields in perspective
o.append(rect(0, HZ, W, 50, Gr))
strips = [lime, Gr, lgreen, dgreen, Gr, lime, lgreen, Gr, dgreen, lime, Gr, lgreen, lime, Gr]
vx0 = 200
for i, c in enumerate(strips):
    x0 = -500 + i * 100; x1 = x0 + 100
    o.append(poly([(vx0 + (x0 - vx0) * .12, HZ + 1), (vx0 + (x1 - vx0) * .12, HZ + 1), (x1, HZ + 50), (x0, HZ + 50)], c))
    o.append(line(vx0 + (x0 - vx0) * .12, HZ + 1, x0, HZ + 50, Bl, 1.1))
for i in range(60):
    fx, fy = random.random() * W, HZ + 6 + random.random() * 34
    o.append(line(fx, fy, fx + 5, fy, dgreen, .9))
# --- embankment and rails
RY = 396
o.append(poly([(0, RY - 14), (W, RY - 14), (W, RY + 14), (0, RY + 14)], dgreen))
o.append(rect(0, RY - 3, W, 9, grey)); o.append(line(0, RY, W, RY, K, 1.6))
for x in range(2, W, 7):
    o.append(rect(x, RY + 1, 3.5, 3, maroon))
# little brick culvert
o.append(path(f"M330,{RY+14} v-9 a12,12 0 0 1 24,0 v9 Z", maroon, K, .8)); o.append(path(f"M335,{RY+14} v-8 a7,7 0 0 1 14,0 v8 Z", K))
# --- train
def wheel(cx, r, col=Rd, spokes=8):
    g = circ(cx, RY - r, r, col, K, 1.1) + circ(cx, RY - r, r - 2.2, Wh if r > 7 else col, K, .5)
    for q in range(spokes):
        a = q * 2 * math.pi / spokes + .3
        g += line(cx, RY - r, cx + (r - 2) * math.cos(a), RY - r + (r - 2) * math.sin(a), col if r > 7 else K, 1.1 if r > 7 else .5)
    return g + circ(cx, RY - r, 1.8, K)
t = []
# steam, drawn first (behind train), trailing right
puffs = []
px, py, pr = 38, RY - 62, 5
for i in range(26):
    puffs.append((px, py, pr))
    px += pr * .9 + 2; py -= max(2.2, 9 - i * .45) + math.sin(i * .9) * 2.2; pr = min(19, pr * 1.08 + .5)
for (px, py, pr) in puffs:
    t.append(circ(px + 1.5, py + pr * .28, pr, lgrey))
for (px, py, pr) in puffs:
    t.append(circ(px, py, pr * .92, Wh))
for (px, py, pr) in puffs[::2]:
    t.append(path(f"M{px-pr*.5:.1f},{py+pr*.3:.1f} a{pr*.5:.1f},{pr*.5:.1f} 0 0 0 {pr*.8:.1f},{pr*.2:.1f}", None, grey, 1))
# locomotive (x 26..112)
t.append(rect(30, RY - 13, 82, 4, K))                                  # frame
t.append(rect(40, RY - 34, 54, 20, Gr, K, 1.1, rx=4))                  # boiler
for bx in (52, 66, 80):
    t.append(rect(bx, RY - 34, 2.4, 20, Yl, K, .4))
t.append(rect(32, RY - 36, 10, 23, K))                                 # smokebox
t.append(poly([(34, RY - 36), (35.5, RY - 58), (33, RY - 63), (43, RY - 63), (40.5, RY - 58), (42, RY - 36)], K))
t.append(rect(33, RY - 65, 10, 2.5, Yl, K, .5))
t.append(path(f"M58,{RY-34} v-6 a6,6 0 0 1 12,0 v6 Z", Yl, K, .9))      # dome
t.append(rect(76, RY - 41, 4, 7, Yl, K, .6)); t.append(rect(74.5, RY - 43, 7, 2, K))
t.append(rect(94, RY - 40, 14, 27, Gr, K, 1.1)); t.append(rect(97, RY - 37, 8, 8, Wh, K, .7))  # firebox
t.append(line(108, RY - 42, 108, RY - 24, K, 1.2)); t.append(line(100, RY - 42, 112, RY - 42, K, 1.2))
t.append(poly([(28, RY - 12), (20, RY - 2), (30, RY - 2), (34, RY - 12)], Rd, K, .8))          # buffer beam
t.append(wheel(44, 7)); t.append(wheel(70, 14, Rd, 12)); t.append(wheel(100, 7))
t.append(line(70, RY - 20, 44, RY - 9, K, 1.6)); t.append(rect(36, RY - 12, 12, 5, Yl, K, .6))
# driver
t.append(rect(101, RY - 52, 5, 12, navy)); t.append(circ(103.5, RY - 55, 2.6, face, K, .5)); t.append(rect(100.5, RY - 59, 6, 2.2, K))
# tender
t.append(rect(118, RY - 30, 34, 18, Gr, K, 1.1)); t.append(rect(118, RY - 30, 34, 3, Yl, K, .4))
t.append(path(f"M120,{RY-30} q8,-9 16,-3 q8,-7 14,3 Z", K)); t.append(rect(121, RY - 22, 28, 6, lime, K, .5))
t.append(wheel(126, 6)); t.append(wheel(144, 6)); t.append(line(112, RY - 11, 118, RY - 11, K, 1.5))
# open wagon with six trumpeters
wx = 160
t.append(rect(wx, RY - 14, 70, 4, K)); t.append(wheel(wx + 12, 6)); t.append(wheel(wx + 58, 6))
t.append(line(152, RY - 11, wx, RY - 11, K, 1.5))
coats = [Bl, Rd, navy, Bl, maroon, navy]
for i in range(6):
    mx = wx + 8 + i * 11
    by = RY - 14
    t.append(rect(mx - 2.6, by - 20, 5.2, 13, coats[i], K, .5))                 # coat
    t.append(rect(mx - 2.2, by - 8, 1.9, 8, K)); t.append(rect(mx + .3, by - 8, 1.9, 8, K))
    t.append(circ(mx, by - 23, 2.6, face, K, .5))
    t.append(rect(mx - 2.4, by - 31, 4.8, 5.5, K)); t.append(rect(mx - 3.8, by - 26.3, 7.6, 1.3, K))  # top hat
    t.append(line(mx - 2, by - 22.5, mx - 11, by - 26, Yl, 1.6))                 # trumpet
    t.append(poly([(mx - 10.5, by - 27.6), (mx - 14, by - 29.6), (mx - 13, by - 24)], Yl, K, .4))
    t.append(line(mx + 1, by - 17, mx - 3, by - 21.5, coats[i], 1.6))
t.append(rect(wx, RY - 22, 70, 8, ochre, K, 1)); 
for x in range(wx + 7, wx + 70, 7):
    t.append(line(x, RY - 22, x, RY - 14, K, .6))
# carriages (stage-coach bodies)
for cx0 in (236, 312, 388):
    t.append(line(cx0 - 6, RY - 11, cx0, RY - 11, K, 1.5))
    t.append(rect(cx0, RY - 14, 70, 4, K)); t.append(wheel(cx0 + 13, 7)); t.append(wheel(cx0 + 57, 7))
    t.append(path(f"M{cx0+1},{RY-14} v-22 q0,-4 4,-4 h60 q4,0 4,4 v22 Z", Yl, K, 1.1))
    t.append(rect(cx0 - 1, RY - 43, 72, 4, K, rx=2))
    t.append(path(f"M{cx0+1},{RY-24} h68 v10 h-68 Z", Rd, K, .8))
    for q in range(3):
        qx = cx0 + 5 + q * 22.5
        t.append(rect(qx, RY - 37, 6, 9, navy, K, .6)); t.append(rect(qx + 8, RY - 37, 6, 22, Yl, K, .6))
        t.append(rect(qx + 9.2, RY - 36, 3.6, 8, Wh, K, .5)); t.append(rect(qx + 16, RY - 37, 5, 9, navy, K, .6))
        t.append(circ(qx + 3, RY - 32, 1.6, face))
    t.append(rect(cx0 + 20, RY - 48, 30, 5, maroon, K, .5))                      # luggage
o.append("".join(t))
# --- meadow
MY = RY + 14
o.append(rect(0, MY, W, 70, Gr))
for i in range(9):
    yy = MY + 4 + i * 7.5
    o.append(path(f"M0,{yy} " + " ".join(f"q{12+random.random()*10:.0f},{random.choice((-2,2))} {30+random.random()*20:.0f},0" for _ in range(14)), None, lime if i % 2 else dgreen, 1.2))
for i in range(160):
    gx, gy = random.random() * W, MY + 3 + random.random() * 64
    c = random.choice((dgreen, lime, lime, Yl, Wh))
    if c in (Yl, Wh):
        o.append(circ(gx, gy, 1.1, c))
    else:
        o.append(path(f"M{gx},{gy} l-1.5,-5 M{gx},{gy} l1.5,-4.5 M{gx},{gy} l0,-6", None, c, .9))
# fence
for x in range(0, W, 26):
    o.append(rect(x + 4, MY + 2, 2.6, 13, maroon, K, .4))
o.append(line(0, MY + 5, W, MY + 5, K, .9)); o.append(line(0, MY + 10, W, MY + 10, K, .9))
# cows
def cow(cx, cy, s=1, flip=1):
    g = ell(cx, cy, 15 * s, 7.5 * s, Wh, K, 1)
    g += ell(cx - 5 * s * flip, cy - 2 * s, 5 * s, 4 * s, K) + ell(cx + 7 * s * flip, cy + 1 * s, 4 * s, 3.4 * s, K)
    for lx in (-11, -7, 8, 12):
        g += rect(cx + lx * s * flip - 1.2 * s, cy + 5 * s, 2.4 * s, 9 * s, Wh, K, .6)
    hx = cx + 17 * s * flip
    g += path(f"M{cx+12*s*flip},{cy-4*s} L{hx},{cy+2*s} l{3*s*flip},{7*s} l{-6*s*flip},{1*s} Z", K)
    g += ell(hx + 1 * s * flip, cy + 9 * s, 2.6 * s, 1.8 * s, pink, K, .4)
    g += path(f"M{cx-15*s*flip},{cy-3*s} q{-5*s*flip},{4*s} {-3*s*flip},{12*s}", None, K, 1)
    g += ell(cx - 2 * s * flip, cy + 7.5 * s, 3 * s, 1.8 * s, pink)
    return g
o.append(cow(64, MY + 34, 1.15, 1)); o.append(cow(128, MY + 50, .95, -1)); o.append(cow(30, MY + 56, .8, 1))
# the listeners: three men with perfect pitch, noting what they hear
def man(mx, by, s, coat, hat=True, arm=None):
    g = rect(mx - 3.2 * s, by - 24 * s, 6.4 * s, 15 * s, coat, K, .6)
    g += rect(mx - 3 * s, by - 10 * s, 2.5 * s, 10 * s, K) + rect(mx + .5 * s, by - 10 * s, 2.5 * s, 10 * s, K)
    g += circ(mx, by - 27.5 * s, 3.1 * s, face, K, .6)
    if hat:
        g += rect(mx - 2.9 * s, by - 37 * s, 5.8 * s, 6.5 * s, K) + rect(mx - 4.6 * s, by - 31.3 * s, 9.2 * s, 1.5 * s, K)
    if arm == "book":
        g += rect(mx - 8 * s, by - 20 * s, 5 * s, 4 * s, Wh, K, .5) + line(mx - 2 * s, by - 21 * s, mx - 6 * s, by - 17 * s, coat, 1.8 * s)
    if arm == "ear":
        g += line(mx - 2 * s, by - 21 * s, mx - 4.5 * s, by - 27 * s, coat, 1.8 * s)
    if arm == "watch":
        g += line(mx + 2 * s, by - 21 * s, mx + 7 * s, by - 18 * s, coat, 1.8 * s) + circ(mx + 8 * s, by - 17.5 * s, 1.6 * s, Yl, K, .4)
    return g
o.append(ell(292, MY + 42, 36, 4, dgreen))
o.append(man(272, MY + 42, 1.25, navy, arm="ear")); o.append(man(292, MY + 44, 1.3, maroon, arm="book")); o.append(man(312, MY + 42, 1.2, K, arm="watch"))
o.append(rect(326, MY + 22, 2, 22, K)); o.append(poly([(328, MY + 22), (344, MY + 26), (328, MY + 30)], Rd, K, .5))  # flagman's flag
# --- canal
CY = MY + 70
o.append(rect(0, CY, W, 92, Bl))
for i, c in enumerate(ramp("B", "W", 8, .55, .1)):
    o.append(rect(0, CY + i * 6, W, 6.5, c))
o.append(rect(0, CY - 2, W, 4, dgreen))
for i in range(120):                                   # ripples & reflected dawn
    rx_, ry_ = random.random() * W, CY + 6 + random.random() * 82
    ln = 6 + random.random() * 22
    o.append(line(rx_, ry_, rx_ + ln, ry_, random.choice((Wh, Wh, Yl, orange, navy, navy)), 1.2))
for i in range(22):                                    # sun glitter path
    yy = CY + 4 + i * 3.6
    wv = 6 + i * 1.5 + random.random() * 6
    o.append(line(296 - wv, yy, 296 + wv, yy, Yl if i % 3 else orange, 1.6))
def duck(dx, dy, s=1, flip=1):
    g = ""
    for q in range(1, 5):                              # its own small Doppler wake
        g += ell(dx - flip * q * 5 * s, dy + 2 * s, q * 7 * s, q * 2.3 * s, None, Wh, 1)
    g += ell(dx, dy, 7 * s, 3.6 * s, maroon, K, .6) + circ(dx + 6 * s * flip, dy - 4 * s, 2.8 * s, Gr, K, .5)
    g += poly([(dx + 8.5 * s * flip, dy - 4.5 * s), (dx + 12.5 * s * flip, dy - 3.5 * s), (dx + 8.5 * s * flip, dy - 2.8 * s)], Yl, K, .3)
    g += line(dx - 2 * s, dy - .5 * s, dx + 3 * s, dy - .5 * s, Wh, 1)
    return g
o.append(duck(110, CY + 34, 1.2, 1)); o.append(duck(210, CY + 62, 1.0, 1)); o.append(duck(60, CY + 70, .8, 1))
# rowing boat
o.append(path(f"M330,{CY+40} q22,12 50,0 l-4,7 q-21,6 -42,0 Z", maroon, K, 1)); o.append(line(340, CY + 30, 372, CY + 52, K, 1.2))
o.append(rect(352, CY + 28, 5, 12, Wh, K, .5)); o.append(circ(354.5, CY + 25, 2.8, face, K, .5)); o.append(ell(354.5, CY + 22.5, 5, 1.5, ochre, K, .4))
# --- near bank with reeds and caption
NB = CY + 92
o.append(path(f"M0,{NB+4} q60,-12 130,-4 t140,-2 t130,0 V600 H0 Z", K))
for i in range(150):
    rx_ = random.random() * W; hgt = 18 + random.random() * 46; lean = (random.random() - .5) * 16
    c = random.choice((dgreen, dgreen, Gr, K, lime))
    o.append(path(f"M{rx_:.1f},{NB+10} q{lean*.3:.1f},{-hgt*.6:.1f} {lean:.1f},{-hgt:.1f}", None, c, 1.5))
    if random.random() < .18:
        o.append(ell(rx_ + lean, NB + 10 - hgt, 1.8, 6, maroon, rot=lean * 1.2))
o.append(rect(0, 572, W, 28, K))
o.append(text(200, 584, "UTRECHT – MAARSSEN · 1845", 12, Yl, "DejaVu Serif", sp=2.2, weight="bold"))
o.append(text(200, 596, "six trumpeters, one G, and a passing train", 9.5, Wh, "DejaVu Serif", extra='font-style="italic"'))
finish("".join(o))

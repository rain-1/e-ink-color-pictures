"""Afternoon — Edison's tin-foil phonograph (shown this day, 1877). Its first words: 'Mary had a little lamb'."""
import math, random
from ink import *
random.seed(1877)
K, Wh, Rd, Yl, Bl, Gr = (ink(c) for c in "KWRYBG")
amber = ink("Y", "R", .28); orange = ink("Y", "R", .5); wood = ink("R", "K", .45, "hl"); maroon = ink("R", "K", .5)
shade = ink("Y", "K", .3, "diag"); foil = ink("W", "K", .25, "vl"); foil2 = ink("W", "K", .5, "vl")
dgreen = ink("G", "K", .45); lime = ink("G", "Y", .45); skin = ink("W", "R", .2); pink = ink("W", "R", .4)
iron = ink("K", "W", .2, "gaid"); sky = ink("W", "B", .4); cream = ink("W", "Y", .35)
o = []
MX, MY = 200, 428                                   # the mouthpiece
# --- sound rings drifting up and to the right
for i in range(1, 40):
    r = i * 15
    o.append(circ(MX + i * 2.2, MY - i * 5.5, r, None, amber if i % 2 else Wh, 1.6 if i % 2 else 1.0))
# --- hill, schoolhouse, Mary
o.append(path("M0,178 Q70,120 160,150 T400,118 V205 Q300,170 200,196 T0,214 Z", Gr))
o.append(path("M0,178 Q70,120 160,150 T400,118", None, K, 1.3))
o.append(path("M0,214 Q100,222 200,196 T400,205 V118", None, None))
for i in range(90):
    gx = random.random() * W; gy = 150 + random.random() * 48
    if 135 + (gx - 160) ** 2 / 2200 < gy:
        c = random.choice((dgreen, dgreen, lime, Wh, Yl))
        o.append(path(f"M{gx:.1f},{gy:.1f} l-1.5,-5 m1.5,5 l1.5,-5", None, c, 1) if c in (dgreen, lime) else circ(gx, gy, 1.3, c, K, .3))
# sun and clouds
o.append(circ(64, 62, 22, Wh, K, 1.2))
for q in range(20):
    a = 2 * math.pi * q / 20
    o.append(line(64 + 27 * math.cos(a), 62 + 27 * math.sin(a), 64 + (36 if q % 2 else 31) * math.cos(a), 62 + (36 if q % 2 else 31) * math.sin(a), K, 1.2))
def cloud(cx, cy, s):
    g = ""
    for dx, dy, r in ((-16, 2, 9), (-5, -5, 12), (9, -2, 10), (19, 3, 7)):
        g += circ(cx + dx * s, cy + dy * s, r * s + 1.1, K)
    for dx, dy, r in ((-16, 2, 9), (-5, -5, 12), (9, -2, 10), (19, 3, 7)):
        g += circ(cx + dx * s, cy + dy * s, r * s, Wh)
    return g + rect(cx - 22 * s, cy + 5 * s, 44 * s, 5 * s, Wh) + line(cx - 24 * s, cy + 10.5 * s, cx + 24 * s, cy + 10.5 * s, K, 1.1)
o.append(cloud(160, 84, .9)); o.append(cloud(250, 52, .7))
# schoolhouse
sx, sy = 318, 136
o.append(rect(sx - 34, sy - 34, 68, 40, Rd, K, 1.2))
for yy in range(int(sy - 30), int(sy + 6), 5):
    o.append(line(sx - 34, yy, sx + 34, yy, maroon, .7))
o.append(poly([(sx - 40, sy - 34), (sx, sy - 62), (sx + 40, sy - 34)], K))
o.append(poly([(sx - 30, sy - 36), (sx, sy - 57), (sx + 30, sy - 36)], maroon))
o.append(rect(sx - 7, sy - 78, 14, 18, Wh, K, 1)); o.append(poly([(sx - 10, sy - 78), (sx, sy - 90), (sx + 10, sy - 78)], K))
o.append(circ(sx, sy - 69, 3.6, Yl, K, .8)); o.append(line(sx, sy - 90, sx, sy - 97, K, 1)); o.append(poly([(sx, sy - 97), (sx + 9, sy - 94.5), (sx, sy - 92)], Bl))
o.append(rect(sx - 8, sy - 20, 16, 26, K)); o.append(rect(sx - 6, sy - 18, 12, 24, Yl)); o.append(circ(sx + 3, sy - 6, 1.2, K))
for wx in (-26, 16):
    o.append(rect(sx + wx, sy - 26, 11, 14, Wh, K, 1)); o.append(line(sx + wx + 5.5, sy - 26, sx + wx + 5.5, sy - 12, K, .7)); o.append(line(sx + wx, sy - 19, sx + wx + 11, sy - 19, K, .7))
# Mary
mx, my = 212, 168
o.append(poly([(mx - 9, my + 4), (mx - 4, my - 14), (mx + 4, my - 14), (mx + 9, my + 4)], Bl, K, .9))
o.append(poly([(mx - 5, my + 2), (mx - 2.5, my - 10), (mx + 2.5, my - 10), (mx + 5, my + 2)], Wh, K, .5))
o.append(rect(mx - 4, my + 4, 2.6, 8, K)); o.append(rect(mx + 1.4, my + 4, 2.6, 8, K))
o.append(line(mx - 4, my - 12, mx - 12, my - 6, skin, 2.2)); o.append(line(mx + 4, my - 12, mx + 11, my - 18, skin, 2.2))
o.append(circ(mx, my - 19, 5, skin, K, .8)); o.append(path(f"M{mx-5.4},{my-19} a5.4,5.4 0 0 1 10.8,0 q-5,-3 -10.8,0 Z", maroon, K, .5))
o.append(ell(mx, my - 24.5, 9, 2.4, cream, K, .7)); o.append(path(f"M{mx-4.5},{my-24.5} q4.5,-8 9,0 Z", cream, K, .7)); o.append(line(mx - 4.5, my - 24.5, mx + 4.5, my - 24.5, Rd, 1.4))
# --- the stave: a road of sound from the mouthpiece to the school door
def cen(t):
    return (MX + 118 * math.sin(2 * math.pi * 1.25 * t) * t ** .8 - 28 * t ** 3, MY - 14 - 262 * t)
def frame(t):
    x0, y0 = cen(max(0, t - .002)); x1, y1 = cen(min(1, t + .002))
    d = math.hypot(x1 - x0, y1 - y0); tx, ty = (x1 - x0) / d, (y1 - y0) / d
    return cen(t), (tx, ty), (-ty, tx)             # centre, tangent, normal (to the right of travel... up-left)
def sp(t): return 2.0 + 6.6 * t
N = 160
edge = [[], []]
for k in range(N + 1):
    t = k / N; (x, y), _, (nx, ny) = frame(t)
    for j, sgn in enumerate((-1, 1)):
        edge[j].append((x + sgn * nx * sp(t) * 3.1, y + sgn * ny * sp(t) * 3.1))
o.append(poly(edge[0] + edge[1][::-1], sky, K, 1.4))
for off in (-2, -1, 0, 1, 2):
    pts = []
    for k in range(N + 1):
        t = k / N; (x, y), _, (nx, ny) = frame(t)
        pts.append((x + nx * off * sp(t), y + ny * off * sp(t)))
    o.append(poly(pts, None, Bl, 1.2, close=False))
for t in (.2, .37, .52, .66, .79, .9):             # bar lines
    (x, y), _, (nx, ny) = frame(t); s = sp(t) * 2
    o.append(line(x - nx * s, y - ny * s, x + nx * s, y + ny * s, Bl, 1.4))
# notes: E D C D | E E E | D D D | E G G    (staff offsets from the middle line, in line-spacings)
pitch = {"C": -3, "D": -2.5, "E": -2, "G": -1}
tune = "EDCDEEEDDDEGG"
tn = [.13 + .8 * i / (len(tune) - 1) for i in range(len(tune))]
for t, p in zip(tn, tune):
    (x, y), (tx, ty), (nx, ny) = frame(t); s = sp(t)
    up = -1 if nx * 0 + ny * 1 > 0 else 1          # make "higher pitch" point roughly up the page
    nx, ny = nx * up, ny * up
    px, py = x + nx * pitch[p] * -s * -1, y + ny * pitch[p] * -s * -1
    px, py = x - nx * (-pitch[p]) * s, y - ny * (-pitch[p]) * s
    ang = math.degrees(math.atan2(ty, tx))
    o.append(ell(px, py, s * .72, s * .5, K, rot=ang - 20))
    o.append(line(px + tx * s * .6 * 0 + nx * 0 + s * .62, py, px + s * .62, py - s * 3.1, K, max(1.1, s * .2)))
    if p == "C":
        o.append(line(px - tx * s, py - ty * s, px + tx * s, py + ty * s, Bl, 1.2))
# lambs trotting up the stave, growing as the sound spreads
def lamb(cx, cy, s, flip=1, hop=0):
    g = ""
    legs = ((-8, 0), (-4, 1.5), (5, 0), (9, 1.5))
    for i, (lx, lo) in enumerate(legs):
        sw = (hop * (3 if i % 2 else -3))
        g += line(cx + lx * s * flip, cy + 5 * s, cx + (lx + sw) * s * flip, cy + (15 + lo) * s, K, 2.4 * s)
    blobs = [(-9, 0, 6), (-4, -5, 7), (3, -6, 7.5), (9, -3, 6.5), (10, 3, 6), (4, 6, 7), (-3, 6, 7), (-9, 5, 5.5), (0, 0, 9)]
    for bx, by, br in blobs:
        g += circ(cx + bx * s * flip, cy + by * s, br * s + 1.2, K)
    for bx, by, br in blobs:
        g += circ(cx + bx * s * flip, cy + by * s, br * s, Wh)
    for bx, by in ((-5, 0), (2, -3), (6, 3), (-1, 5), (-9, 3)):
        g += path(f"M{cx+(bx-2)*s*flip:.1f},{cy+by*s:.1f} q{2*s*flip:.1f},{-2.5*s:.1f} {4*s*flip:.1f},0", None, K, .8)
    g += circ(cx - 15 * s * flip, cy - 1 * s, 3 * s, Wh, K, .9)                                         # tail
    hx, hy = cx + 17 * s * flip, cy - 7 * s
    g += ell(hx - 4 * s * flip, hy - 3.5 * s, 4 * s, 2 * s, K, rot=-25 * flip) 
    g += ell(hx + 1 * s * flip, hy + 1 * s, 5.6 * s, 7.4 * s, K, rot=-28 * flip)
    g += ell(hx + 5 * s * flip, hy - 5 * s, 4.2 * s, 1.9 * s, K, rot=25 * flip)
    g += circ(hx - 1 * s * flip, hy - 5.5 * s, 3.4 * s, Wh, K, .8)                                      # woolly topknot
    g += circ(hx + 1.6 * s * flip, hy - .5 * s, 1.5 * s, Wh) + circ(hx + 1.9 * s * flip, hy - .4 * s, .7 * s, K)
    g += path(f"M{cx+10*s*flip:.1f},{cy-6*s:.1f} q{4*s*flip:.1f},{6*s:.1f} {9*s*flip:.1f},{4*s:.1f}", None, Rd, 1.8 * s)   # ribbon
    g += circ(cx + 16 * s * flip, cy + 1 * s, 1.9 * s, Yl, K, .6)                                      # bell
    return g
for i, t in enumerate((.26, .47, .68, .885)):
    (x, y), (tx, ty), _ = frame(t)
    s = .75 + .95 * t
    o.append(lamb(x, y - 6 * s, s, 1 if tx >= 0 else -1, hop=i % 2))
# --- the phonograph
BY = 520
o.append(ell(200, BY + 34, 170, 10, shade))
o.append(rect(48, BY, 304, 26, wood, K, 1.4)); o.append(rect(40, BY + 26, 320, 8, maroon, K, 1.2))
o.append(line(48, BY + 4, 352, BY + 4, K, .7))
for x in (64, 336):
    o.append(circ(x, BY + 14, 3, Yl, K, .8)); o.append(line(x - 2, BY + 14, x + 2, BY + 14, K, .8))
AX = 462                                              # axle height
for px in (104, 296):                                 # bearing posts
    o.append(poly([(px - 14, BY), (px - 7, AX - 8), (px + 7, AX - 8), (px + 14, BY)], iron, K, 1.3))
    o.append(circ(px, AX, 9, K)); o.append(circ(px, AX, 4.5, Yl, K, .6)); o.append(rect(px - 16, BY - 5, 32, 5, K))
o.append(rect(28, AX - 3, 330, 6, Wh, K, 1))          # threaded shaft
for x in range(30, 357, 3):
    o.append(line(x, AX - 3, x + 1.5, AX + 3, K, .6))
# flywheel (edge-on) at left
o.append(rect(34, AX - 38, 16, 76, K, rx=3)); o.append(rect(37, AX - 34, 3, 68, iron)); o.append(rect(44, AX - 34, 2, 68, Wh))
# cylinder wrapped in tin foil
o.append(rect(128, AX - 32, 144, 64, foil, K, 1.5, rx=3))
o.append(rect(128, AX - 32, 144, 10, Wh)); o.append(rect(128, AX + 14, 144, 18, foil2)); o.append(rect(128, AX - 32, 144, 64, None, K, 1.5, rx=3))
o.append(rect(122, AX - 34, 8, 68, Yl, K, 1.1, rx=2)); o.append(rect(270, AX - 34, 8, 68, Yl, K, 1.1, rx=2))
pts = [(132 + i * .7, AX - 6 + 2.4 * math.sin(i * .9) * (1 + .8 * math.sin(i * .13))) for i in range(98)]
o.append(poly(pts, None, Rd, 1.1, close=False))       # the indented trace of a voice
# crank with a hand on it
cr = []
cr.append(line(372, AX, 372, AX + 30, K, 4)); cr.append(rect(368, AX + 28, 22, 7, maroon, K, 1, rx=3)); cr.append(circ(372, AX, 4, Yl, K, .8))
cr.append(poly([(400, AX + 14), (392, AX + 20), (392, AX + 44), (400, AX + 50)], Wh, K, 1))
cr.append(path(f"M392,{AX+24} q-12,-3 -16,4 q-2,8 6,11 q8,2 10,-3 Z", skin, K, 1))
for q in range(3):
    cr.append(line(378 + q * 3.5, AX + 28, 379 + q * 3.5, AX + 36, K, .6))
o.append(group(''.join(cr), 'translate(-16,0)'))
# mouthpiece on its arm
o.append(path(f"M{MX-4},{BY} L{MX-4},{AX+40} L{MX-10},{MY+12} h20 L{MX+4},{AX+40} L{MX+4},{BY} Z", iron, K, 1.2))
o.append(poly([(MX - 26, MY - 16), (MX + 26, MY - 16), (MX + 11, MY + 12), (MX - 11, MY + 12)], K))
o.append(poly([(MX - 21, MY - 13), (MX + 21, MY - 13), (MX + 8, MY + 9), (MX - 8, MY + 9)], Yl))
o.append(ell(MX, MY - 16, 26, 6, K)); o.append(ell(MX, MY - 16, 21, 4, Wh, K, .6)); o.append(ell(MX, MY - 16, 9, 1.8, K))
for q in (-12, -4, 4, 12):
    o.append(line(MX + q, MY - 10, MX + q * .45, MY + 8, orange, 1))
# --- frame & lettering
o.append(rect(5, 5, W - 10, H - 10, None, K, 2.5)); o.append(rect(10, 10, W - 20, H - 20, None, K, .9))
for (cx, cy) in ((10, 10), (W - 10, 10), (10, H - 10), (W - 10, H - 10)):
    o.append(circ(cx, cy, 9, Yl, K, 1.2)); o.append(circ(cx, cy, 4.5, Rd, K, .8))
    for q in range(8):
        a = math.pi * q / 4
        o.append(line(cx + 5.5 * math.cos(a), cy + 5.5 * math.sin(a), cx + 8.5 * math.cos(a), cy + 8.5 * math.sin(a), K, .8))
o.append(path("M110,22 h180 l-8,11 l8,11 h-180 l8,-11 Z", Rd, K, 1.3))
o.append(text(200, 38, "MARY HAD A LITTLE LAMB", 12.5, Wh, "DejaVu Serif", sp=1.2, weight="bold"))
o.append(text(200, 579, "EDISON’S TALKING TIN-FOIL · 1877", 12, K, "DejaVu Serif", sp=1.8, weight="bold"))
finish("".join(o), bg=Yl)

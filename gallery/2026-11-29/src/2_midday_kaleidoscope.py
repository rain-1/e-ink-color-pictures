"""Midday — a Busby Berkeley overhead shot (b. 29 Nov 1895), the rings drifting like a moving source."""
import math, random
from ink import *
random.seed(1895)
K, Wh, Rd, Yl, Bl, Gr = (ink(c) for c in "KWRYBG")
maroon = ink("R", "K", .35); dark = ink("R", "K", .6); orange = ink("R", "Y", .45); pink = ink("W", "R", .25)
skin = ink("W", "R", .18); sky = ink("B", "W", .45); navy = ink("B", "K", .45); cream = ink("W", "Y", .3)
CX = 200
def cy(r): return 250 + .23 * r          # ring centres drift down as rings grow: squeezed above, stretched below
o = []
# (radius, count, kind)
rings = [(36, 8, "lie"), (72, 16, "fan"), (114, 24, "swim"), (160, 32, "hoop"), (208, 40, "violin"),
         (256, 48, "lie2"), (305, 0, "keys"), (352, 64, "fan"), (398, 72, "hoop")]
bounds = [0, 18, 54, 92, 136, 184, 232, 284, 326, 376, 430]
floor = [Bl, Rd, maroon, Rd, dark, Rd, maroon, Wh, Rd, maroon]
for i in range(len(floor) - 1, -1, -1):
    R = bounds[i + 1]
    o.append(circ(CX, cy(R), R, floor[i]))
    o.append(circ(CX, cy(R), R, None, Yl, 1.6))
    if R > 20:
        o.append(circ(CX, cy(R - 3.5), R - 3.5, None, K, .8))
# polished-floor rays on the plain red bands
for i, R0 in enumerate(bounds[:-1]):
    R1 = bounds[i + 1]
    if floor[i] in (Rd,) and R0 > 0:
        n = int(R0 * .9)
        for q in range(n):
            a = 2 * math.pi * (q + .5) / n
            r0, r1 = R0 + 3, R0 + 3 + (R1 - R0) * .18
            o.append(line(CX + r0 * math.sin(a), cy(r0) - r0 * math.cos(a), CX + r1 * math.sin(a), cy(r1) - r1 * math.cos(a), orange, 1))
# centre: fountain pool
c0 = cy(0)
for r, c in ((17, Bl), (13, sky), (9, Wh), (5, sky)):
    o.append(circ(CX, c0 + .23 * r, r, c))
star = []
for q in range(32):
    a = math.pi * q / 16; r = 15 if q % 2 == 0 else 6
    star.append((CX + r * math.sin(a), c0 - r * math.cos(a)))
o.append(poly(star, Yl, K, .8)); o.append(circ(CX, c0, 3.2, Wh, K, .8))

def lie(col, hair, s=1.0):
    g = ell(1.5, 2, 6 * s, 12 * s, dark)                                   # shadow
    g += line(-3 * s, -8 * s, -6 * s, -22 * s, Wh, 3 * s) + line(3 * s, -8 * s, 6 * s, -22 * s, Wh, 3 * s)       # legs out
    g += circ(-6.2 * s, -23 * s, 1.8 * s, K) + circ(6.2 * s, -23 * s, 1.8 * s, K)
    g += line(-4 * s, 5 * s, -15 * s, 1 * s, skin, 2.4 * s) + line(4 * s, 5 * s, 15 * s, 1 * s, skin, 2.4 * s)   # arms to neighbours
    g += ell(0, 0, 5 * s, 9 * s, col, K, .7)
    g += line(-3.5 * s, -2 * s, 3.5 * s, -2 * s, K, .6)
    g += circ(0, 10.5 * s, 4.1 * s, skin, K, .7) + path(f"M{-4.1*s},{10.5*s} a{4.1*s},{4.1*s} 0 0 0 {8.2*s},0 Z", hair)
    return g
def fan(col, hair, s=1.0):
    R = 15 * s
    g = path(f"M{-R},0 A{R},{R} 0 0 1 {R},0 Z", Wh, K, .8)
    for q in range(1, 9):
        a = math.pi * q / 9
        g += line(0, 0, -R * math.cos(a), -R * math.sin(a), pink if q % 2 else Rd, 1)
    g += path(f"M{-R*.55},0 A{R*.55},{R*.55} 0 0 1 {R*.55},0", None, col, 1.6)
    for q in range(9):
        a = math.pi * (q + .5) / 9
        g += circ(-R * math.cos(a), -R * math.sin(a), 2.2 * s, Wh, K, .5)
    g += ell(0, 2 * s, 7 * s, 3.6 * s, col, K, .7) + circ(0, 2 * s, 3.6 * s, hair, K, .5) + circ(0, .8 * s, 1.2 * s, Rd)
    return g
def swim(col, hair, s=1.0):
    g = ""
    for q in (1, 2):                                                         # ripple rings round each swimmer
        g += ell(0, 0, (9 + 4 * q) * s, (13 + 4 * q) * s, None, sky if q == 1 else Wh, .9)
    g += line(-3 * s, -8 * s, -4 * s, -21 * s, skin, 2.6 * s) + line(3 * s, -8 * s, 4 * s, -21 * s, skin, 2.6 * s)
    g += line(-4 * s, 5 * s, -14.5 * s, 7 * s, skin, 2.4 * s) + line(4 * s, 5 * s, 14.5 * s, 7 * s, skin, 2.4 * s)
    g += ell(0, 0, 4.6 * s, 9 * s, col, K, .7) + line(-4 * s, 1 * s, 4 * s, 1 * s, Wh, 1.2)
    g += circ(0, 10.5 * s, 4.2 * s, hair, K, .7) + circ(0, 10.5 * s, 1.5 * s, Wh)
    return g
def hoop(col, hair, s=1.0):
    R = 12.5 * s
    g = circ(1.5, 2, R, dark) + circ(0, 0, R, col, K, .8)
    for q in range(12):
        a = 2 * math.pi * q / 12
        g += line(4 * s * math.cos(a), 4 * s * math.sin(a), R * math.cos(a), R * math.sin(a), orange if col == Yl else pink, 1)
    g += circ(0, 0, R * .72, None, Wh, 1)
    g += line(-3 * s, 0, -15 * s, 2 * s, skin, 2.2 * s) + line(3 * s, 0, 15 * s, 2 * s, skin, 2.2 * s)
    g += ell(0, 0, 6 * s, 3.4 * s, Rd if col == Yl else Bl, K, .6) + circ(0, 0, 3.5 * s, hair, K, .5) + circ(1.2 * s, -1.2 * s, 1 * s, Wh)
    return g
def violin(s=1.0):
    g = ell(1.5, 1.5, 7 * s, 14 * s, dark)
    g += path(f"M0,{12*s} C{9*s},{12*s} {8*s},{2*s} {4.5*s},{0} C{7*s},{-3*s} {6*s},{-10*s} 0,{-10*s} C{-6*s},{-10*s} {-7*s},{-3*s} {-4.5*s},0 C{-8*s},{2*s} {-9*s},{12*s} 0,{12*s} Z", Wh, Bl, 1.5)
    g += rect(-1.1 * s, -24 * s, 2.2 * s, 26 * s, K) + circ(0, -25 * s, 2 * s, Yl, K, .5)
    g += path(f"M{-3.5*s},{2*s} q{-1.5*s},{3*s} 0,{6*s} M{3.5*s},{2*s} q{1.5*s},{3*s} 0,{6*s}", None, Bl, .9)
    g += line(-2.5 * s, 7 * s, 2.5 * s, 7 * s, K, 1) + line(-7 * s, 10 * s, 9 * s, -18 * s, Yl, 1.1)
    return g
for (r, n, kind) in rings:
    yc = cy(r)
    if kind == "keys":
        r0, r1 = bounds[7] + 4, bounds[8] - 4
        nk = 156
        for q in range(nk):
            a = 2 * math.pi * q / nk
            o.append(line(CX + r0 * math.sin(a), cy(r0) - r0 * math.cos(a), CX + r1 * math.sin(a), cy(r1) - r1 * math.cos(a), K, .9))
            if q % 7 in (0, 1, 3, 4, 5):
                a2 = a + math.pi / nk; rm = r0 + (r1 - r0) * .6
                da = 2 * math.pi / nk * .3
                pts = [(CX + rr * math.sin(aa), cy(rr) - rr * math.cos(aa)) for rr, aa in ((r0, a2 - da), (rm, a2 - da), (rm, a2 + da), (r0, a2 + da))]
                # shift so black keys sit between whites
                pts = [(x + (r0 * (math.sin(a + 2*math.pi/nk/2) - math.sin(a2)) ), y) for x, y in pts]
                o.append(poly(pts, K))
        continue
    for q in range(n):
        ang = 360 * (q + (.5 if kind in ("fan", "hoop") else 0)) / n
        alt = q % 2
        if kind == "lie":
            b = lie(Wh, K if alt else Yl, .92)
        elif kind == "lie2":
            b = lie(Bl if alt else Wh, Yl if alt else K, 1.05)
        elif kind == "fan":
            b = fan(Bl if alt else Yl, K, 1.0 if r < 200 else 1.08)
        elif kind == "swim":
            b = swim(Wh if alt else Yl, Bl if alt else Wh, 1.0)
        elif kind == "hoop":
            b = hoop(Yl if alt else Wh, K, 1.0 if r < 200 else 1.1)
        else:
            b = violin(.95)
        o.append(group(b, f"translate({CX},{yc:.2f}) rotate({ang:.2f}) translate(0,{-r})"))
# film-strip edges
for x in (0, W - 15):
    o.append(rect(x, 0, 15, H, K))
    for y in range(6, H, 20):
        o.append(rect(x + 4, y, 7, 10, Wh, rx=2))
finish("".join(o), bg=Rd)

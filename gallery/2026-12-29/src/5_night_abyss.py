"""Night: a thousand metres down, where everything carries its own lamp and the snow never stops."""
import math, random
from common import *
random.seed(295)
ICE = mix(B, WH, 0.6); DIM = mix(B, K, 0.4); DEEP = mix(B, K, 0.7); OR = mix(Y, R, 0.5); PINK = mix(R, WH, 0.5); TEAL = mix(G, B, 0.5); PUR = mix(R, B, 0.5)
c = C(K)
# marine snow, drifting down and a little sideways
for _ in range(900):
    x, y = random.uniform(0, 400), random.uniform(0, 600); r = random.choice([.3, .3, .4, .5, .8])
    col = random.choice([WH, ICE, ICE, DIM, DIM, B])
    if r > .6: c.line([(x, y), (x - 1.5, y - 5)], DIM, 0.35)
    c.circ(x, y, r, col)
# a siphonophore, a long chain of lamps crossing the dark
sip = smooth([(-10, 120), (60, 150), (120, 110), (190, 140), (250, 96), (330, 130), (410, 84)], 14)
c.line(sip, DIM, 0.6)
for i, p in enumerate(sip[::2]):
    c.circ(p[0], p[1], 1.7, [ICE, WH, TEAL][i % 3])
    if i % 2 == 0: c.line(smooth([p, (p[0] + 3 * math.sin(i), p[1] + 14), (p[0] - 2 * math.cos(i), p[1] + 26 + 6 * math.sin(i * 1.3))], 3), B, 0.4); c.circ(p[0] - 2 * math.cos(i), p[1] + 26 + 6 * math.sin(i * 1.3), .7, R)
# far squid, only its outline and its lights
qx, qy, qa = 306, 250, -2.2
Q = lambda u, v: (qx + u * math.cos(qa) - v * math.sin(qa), qy + u * math.sin(qa) + v * math.cos(qa))
sq = smooth([Q(0, -9), Q(40, -11), Q(70, -5), Q(86, 0), Q(70, 5), Q(40, 11), Q(0, 9)], 5)
c.poly(sq, K, DIM, 0.7); c.poly([Q(58, -6), Q(74, -22), Q(88, 0), Q(74, 22), Q(58, 6)], K, DIM, 0.7); c.poly(sq, K)
c.line(sq, DIM, 0.7)
for k in range(8):
    v = -7 + k * 2
    arm = smooth([Q(0, v), Q(-26, v * 1.8 + 3 * math.sin(k)), Q(-52 - (k in (2, 5)) * 50, v * 2.6 + 6 * math.sin(k * 2))], 5)
    c.line(arm, DIM, 0.8)
    for p in arm[::3]: c.circ(p[0], p[1], .6, B)
c.circ(*Q(6, -6), 3.6, WH, DIM, 0.5); c.circ(*Q(6, -6), 1.8, K)
for k in range(9): c.circ(*Q(14 + k * 7, 6 - (k % 2) * 3), 1, mix(B, WH, .8))
# ---- jellyfish
def jelly(x, y, r, col, rim, tent, n=18, lean=0.0):
    c.glow(x, y, r * 2.4, col, 0.32)
    dome = [(x + r * math.cos(a), y - r * 0.92 * math.sin(a) ** .8) for a in [math.pi * i / 40 for i in range(41)]]
    skirt = [(x + r - 2 * r * t, y + r * .13 * math.sin(t * math.pi * n) + r * .1) for t in [i / 80 for i in range(81)]]
    for k in range(n):                                                                 # trailing tentacles first
        t = (k + .5) / n; x0 = x + r - 2 * r * t; L = r * (2.6 + 1.6 * math.sin(k * 2.7) ** 2)
        pts = [(x0 + lean * L * s * s + r * .14 * math.sin(s * 7 + k) * (.3 + s), y + r * .1 + L * s) for s in [j / 24 for j in range(25)]]
        c.line(pts, tent if k % 2 else DIM, 0.5 if k % 2 else 0.4)
        if k % 3 == 0:
            for p in pts[4::4]: c.circ(p[0], p[1], .8, rim)
    for k in range(4):                                                                 # frilled oral arms
        x0 = x + (k - 1.5) * r * .22; L = r * 1.9
        pts = [(x0 + lean * L * s * s + r * .12 * math.sin(s * 9 + k * 2), y + L * s) for s in [j / 30 for j in range(31)]]
        c.taper(pts, r * .2, r * .05, col)
        for j, p in enumerate(pts[::2]): c.circ(p[0] + r * .09 * math.sin(j * 1.9), p[1], r * .06 + .3, WH if j % 2 else rim)
    c.poly(dome + skirt, DEEP)
    c.poly([(x + (p[0] - x) * .8, y - r * .06 + (p[1] - y) * .8) for p in dome], DIM)
    for k in range(1, n):                                                              # radial canals
        a = math.pi * k / n
        c.line([(x + r * .16 * math.cos(a), y - r * .8), (x + r * .7 * math.cos(a), y - r * .62 * math.sin(a) ** .8), (x + r * .97 * math.cos(a), y - r * .1 * math.sin(a))], col, 0.5)
    c.line(dome, rim, 1.1); c.line(skirt, rim, 0.9)
    for p in skirt[::5]: c.circ(p[0], p[1], 1.0 + r * .012, WH)
    for k in range(4): c.ell(x + (k - 1.5) * r * .3, y - r * .38, r * .11, r * .16, 0, None, PINK if col != PINK else WH, 0.7, 14)   # gonad rings
    c.line([(x - r * .55, y - r * .62), (x - r * .25, y - r * .86)], WH, 1.0)
jelly(118, 250, 62, B, ICE, ICE, 20, 0.12)
jelly(300, 420, 36, PUR, PINK, PINK, 14, -0.15)
jelly(52, 64, 22, TEAL, mix(G, WH, .5), TEAL, 12, 0.2)
jelly(356, 60, 15, B, ICE, B, 10, -0.1)
# comb jelly with its running rainbow
bx, by = 226, 196
c.glow(bx, by, 34, B, 0.3); c.ell(bx, by, 14, 22, 0.3, DEEP, ICE, 0.7)
for k in range(5):
    u = (k - 2) / 2.3
    for j in range(15):
        t = j / 14; px = bx + (14 * u * math.sin(math.pi * (t * .9 + .05))) * math.cos(.3) - (-20 + 40 * t) * math.sin(.3); py = by + (14 * u * math.sin(math.pi * (t * .9 + .05))) * math.sin(.3) + (-20 + 40 * t) * math.cos(.3)
        c.line([(px - 1.3, py), (px + 1.3, py)], [R, OR, Y, G, TEAL, B, PUR][(j + k) % 7], 0.9)
# lanternfish, a loose shoal, each with its row of photophores
for k in range(13):
    x, y = 160 + (k * 61) % 220, 300 + (k * 37) % 70 + 20 * math.sin(k); L = 26 + (k % 3) * 5
    c.fish(x, y, L, math.pi + .1 * math.sin(k), K, DEEP, DIM, 0.22, eye=False, tail=0.22)
    for j in range(7): c.circ(x + L * (.3 - j * .1), y + L * .13, .9, ICE if j % 2 else WH)
    c.circ(x - L * .33, y - L * .05, L * .07, mix(Y, WH, .5), DIM, 0.4); c.circ(x - L * .33, y - L * .05, L * .03, K)
# ---- the angler
ax, ay = 110, 468
body = smooth([(ax + 74, ay - 20), (ax + 40, ay - 46), (ax - 10, ay - 50), (ax - 60, ay - 22), (ax - 84, ay + 4), (ax - 60, ay + 30), (ax - 10, ay + 48), (ax + 40, ay + 40), (ax + 70, ay + 24), (ax + 40, ay + 2), (ax + 74, ay - 20)], 6)
c.poly([(ax - 78, ay + 4), (ax - 112, ay - 24), (ax - 104, ay + 4), (ax - 114, ay + 30)], DEEP, DIM, 0.7)
for k in range(6): c.line([(ax - 82, ay + 4), (ax - 110, ay - 20 + k * 9.5)], DIM, 0.4)
c.poly([(ax - 30, ay - 44), (ax - 50, ay - 66), (ax - 62, ay - 26)], DEEP, DIM, 0.6); c.poly([(ax - 24, ay + 44), (ax - 46, ay + 62), (ax - 58, ay + 28)], DEEP, DIM, 0.6)
c.poly(body, K, ICE, 0.8)
for _ in range(110):
    px, py = ax + random.uniform(-70, 40), ay + random.uniform(-40, 40)
    if math.hypot((px - ax + 10) / 70, (py - ay) / 44) < .9 and not (px > ax + 30 and abs(py - ay) < 22): c.circ(px, py, random.choice([.6, .8, 1.1]), random.choice([DIM, B, DEEP]))
c.poly([(ax + 72, ay - 19), (ax + 40, ay + 2), (ax + 68, ay + 23), (ax + 52, ay + 14), (ax + 26, ay + 2), (ax + 54, ay - 12)], mix(R, K, .5), ICE, 0.5)     # the mouth
for k in range(9):                                                                     # needle teeth
    f = k / 8
    ux, uy = ax + 72 - 30 * f, ay - 19 + 20 * f; lx, ly = ax + 68 - 26 * f, ay + 23 - 20 * f
    c.poly([(ux - 2, uy - 1), (ux + 2, uy + 1.5), (ux + 3 - 4 * f, uy + 13 - 4 * f)], WH); c.poly([(lx - 2, ly + 1), (lx + 2, ly - 1.5), (lx + 3 - 4 * f, ly - 14 + 5 * f)], WH)
c.circ(ax + 30, ay - 26, 6.5, ICE, WH, 0.6); c.circ(ax + 31, ay - 26, 3.4, K); c.circ(ax + 29, ay - 28, 1, WH)
c.poly(smooth([(ax - 6, ay + 8), (ax - 34, ay + 20), (ax - 40, ay + 6), (ax - 10, ay - 2)], 4), DEEP, DIM, 0.6)
rod = smooth([(ax + 34, ay - 46), (ax + 50, ay - 84), (ax + 84, ay - 96), (ax + 106, ay - 76), (ax + 108, ay - 58)], 8)
c.line(rod, ICE, 1.0)
LX, LY = ax + 108, ay - 52
c.glow(LX, LY, 54, Y, 0.55); c.glow(LX, LY, 20, WH, 0.8)
for k in range(12): c.line([(LX + 9 * math.cos(k * .5236), LY + 9 * math.sin(k * .5236)), (LX + (15 + 4 * (k % 2)) * math.cos(k * .5236), LY + (15 + 4 * (k % 2)) * math.sin(k * .5236))], Y, 0.6)
c.circ(LX, LY, 6, Y, WH, 0.8); c.circ(LX - 1.5, LY - 1.5, 2, WH)
for k in range(3): c.line(smooth([(LX, LY + 5), (LX + (k - 1) * 5, LY + 14), (LX + (k - 1) * 8, LY + 22)], 3), Y, 0.5)
for k in range(5): c.fish(LX + 26 + (k * 13) % 30, LY - 16 + k * 9, 9, math.pi + .2 * (k - 2), WH, ICE, None, 0.24, eye=False)      # the moths of this place
# ---- the floor: ooze, tube worms round a vent, a sea pen, one small star
floor = smooth([(0, 566), (70, 558), (150, 572), (240, 560), (320, 572), (400, 560)], 6)
c.poly(floor + [(400, 600), (0, 600)], DEEP); c.line(floor, DIM, 0.8)
for _ in range(160): c.circ(random.uniform(0, 400), random.uniform(566, 600), random.choice([.5, .8, 1.2]), random.choice([DIM, B, K]))
for k in range(11):
    x = 318 + k * 7 + random.uniform(-2, 2); h = random.uniform(22, 54); ln = random.uniform(-.15, .15)
    c.line([(x, 572), (x + h * ln, 572 - h)], K, 4.6); c.line([(x, 572), (x + h * ln, 572 - h)], WH, 2.8); c.line([(x + .9, 572), (x + h * ln + .9, 572 - h)], ICE, 0.8)
    c.ell(x + h * ln, 572 - h - 4, 2.6, 5.5, ln, R, K, 0.4)
c.glow(352, 540, 40, R, 0.25)
px, py = 250, 566
c.line(smooth([(px, py), (px + 2, py - 30), (px - 2, py - 62)], 5), ICE, 1.0)
for k in range(12):
    f = k / 11; yy = py - 14 - 48 * f; L = 14 * math.sin(math.pi * (f * .8 + .15))
    for sg in (-1, 1): c.line(smooth([(px, yy), (px + sg * L * .6, yy - 5), (px + sg * L, yy - 3)], 3), OR, 0.8); c.circ(px + sg * L, yy - 3, .8, Y)
c.glow(196, 578, 22, OR, 0.45); c.star(196, 578, 11, 0.5, OR, K, Y)
c.save()

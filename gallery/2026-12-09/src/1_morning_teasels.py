"""Morning: frosted teasels at first light, a goldfinch, Venus still up."""
import math, random
from common import *
random.seed(9)
BR = mix(R, K, 0.62); OR = mix(Y, R, 0.42); HAZE = mix(B, WH, 0.45)
c = C(vgrad([(0, mix(B, K, 0.25)), (0.22, B), (0.42, mix(B, WH, 0.6)), (0.53, mix(WH, Y, 0.45)),
             (0.60, mix(Y, R, 0.3)), (0.635, mix(Y, R, 0.5)), (1, WH)]))
HZ = 380
# last stars + Venus (a morning planet this month)
for _ in range(70):
    x, y = random.uniform(0, 400), random.uniform(0, 170)
    c.circ(x, y, random.choice([0.4, 0.5, 0.8]) * (1 - y / 260), WH)
vx, vy = 318, 96
for L, w in ((9, 0.5), (5, 0.9)):
    c.line([(vx - L, vy), (vx + L, vy)], WH, w); c.line([(vx, vy - L), (vx, vy + L)], WH, w)
c.circ(vx, vy, 2.2, WH)
# cloud streaks, lit from beneath
for _ in range(26):
    x, y = random.uniform(-40, 440), random.uniform(215, 350)
    L, t = random.uniform(40, 150), random.uniform(1.5, 5)
    c.ell(x, y, L, t, random.uniform(-0.03, 0.03), mix(B, R, 0.45) if y < 290 else mix(R, WH, 0.35))
    c.ell(x + 6, y + t * 0.7, L * 0.9, t * 0.45, 0, mix(Y, WH, 0.3) if y > 280 else mix(R, WH, 0.55))
# sun
sx = 128
for r, col in ((62, mix(Y, R, 0.3)), (48, mix(Y, R, 0.12)), (36, Y), (27, mix(Y, WH, 0.7)), (20, WH)):
    c.circ(sx, HZ - 10, r, col)
# far hills, tree line, spire
def ridge(base, amp, f, ph):
    return [(x, base + amp * math.sin(x * f + ph) + amp * 0.4 * math.sin(x * f * 2.7 + ph * 2)) for x in range(0, 401, 4)]
c.poly(ridge(366, 9, 0.013, 1) + [(400, 600), (0, 600)], HAZE)
r2 = ridge(378, 6, 0.02, 3)
c.poly(r2 + [(400, 600), (0, 600)], mix(B, K, 0.3))
for x, y in r2:
    for _ in range(3):
        xx = x + random.uniform(-2, 2); rr = random.uniform(2, 5.5)
        c.circ(xx, y - rr * 0.6, rr, mix(B, K, 0.3))
c.poly([(262, 372), (265, 352), (268, 372)], mix(B, K, 0.3)); c.poly([(258, 380), (258, 370), (276, 370), (276, 380)], mix(B, K, 0.3))
# frosted field: furrows running to the sun
c.poly([(0, 384), (400, 384), (400, 600), (0, 600)], WH)
field = vgrad([(0, WH), (0.64, mix(WH, Y, 0.25)), (0.75, WH), (1, mix(B, WH, 0.72))])
c.im.paste(field.crop((0, 386 * S, W, H)), (0, 386 * S)); 
for i in range(-60, 61):
    xb = sx + i * 26
    col = mix(Y, R, 0.35) if abs(i) < 3 else mix(B, WH, 0.25 + 0.3 * random.random())
    c.line([(sx + i * 0.6, 386), (xb, 600)], col, 0.5 if abs(i) > 2 else 0.9)
    for k in range(40):                                 # clods and frost along each furrow
        t = random.random() ** 0.6
        x, y = sx + i * 0.6 + (xb - sx - i * 0.6) * t + random.uniform(-3, 3) * t, 386 + 214 * t
        c.line([(x, y), (x + random.uniform(2, 7) * t, y)], random.choice([mix(B, K, 0.2), HAZE, WH, B]), 0.4 + 0.6 * t)
# hedge
for x in range(0, 400, 3):
    h = 7 + 5 * math.sin(x * 0.05) + random.uniform(0, 5)
    c.poly([(x - 3, 396), (x, 396 - h), (x + 4, 396)], K)
    for _ in range(3):
        a = random.uniform(-2.2, -0.9)
        c.line([(x, 396 - h * 0.7), (x + 9 * math.cos(a), 396 - h * 0.7 + 9 * math.sin(a))], K, 0.4)
c.poly([(0, 395), (400, 395), (400, 399), (0, 399)], K)

def head(cx, by, hh, hw, lean=0.0):
    """teasel head: phyllotactic lattice of spines on an egg."""
    prof = lambda z: math.sin(math.pi * min(1, z) ** 0.75) ** 0.8
    # long involucral bracts sweeping up past the head
    for i in range(8):
        a = -math.pi / 2 + (i - 3.5) * 0.36 + random.uniform(-.08, .08)
        L = hh * random.uniform(0.75, 1.25)
        pts = []
        for k in range(13):
            t = k / 12
            bend = (i - 3.5) * 0.11 * (1 - t) * 3
            pts.append((cx + math.cos(a) * hw * 1.5 * math.sin(t * 2.0) * abs(i - 3.5) / 2.6 + lean * L * t,
                        by - L * t * (0.9 - 0.02 * abs(i - 3.5)) + 3))
        c.taper(pts, 2.0, 0.3, K)
        c.taper([(p[0] - 0.5, p[1]) for p in pts[4:]], 0.5, 0.2, OR if i < 4 else BR)
        for p in pts[2::2]:
            c.line([p, (p[0] + random.uniform(-2.5, 2.5), p[1] - 2)], K, 0.35)
    body = [(cx + lean * hh * z + s * hw * prof(z), by - hh * z) for s, zs in ((1, range(0, 41)), (-1, range(40, -1, -1))) for z in [zz / 40 for zz in zs]]
    c.poly(body, K)
    n = int(hh * hw / 5.5)
    for k in range(n):
        th = k * 2.39996; z = (k + 0.5) / n
        d = math.cos(th)
        if d < -0.25: continue
        s = math.sin(th); r = prof(z) * hw
        x, y = cx + lean * hh * z + r * s, by - hh * z
        ex, ey = x + s * (3.2 + 1.5 * (1 - d)), y - 2.6 - 1.2 * d
        lit = s < -0.15
        c.line([(x, y), (ex, ey)], (OR if lit else BR) if d > 0.1 else K, 0.75)
        c.circ(x, y + 0.8, 0.8, mix(Y, R, 0.2) if lit and d > 0.3 else mix(BR, K, 0.3))
        if random.random() < (0.55 if lit else 0.3): c.circ(ex, ey, 0.55, WH)   # frost on the tips

def teasel(x0, top, scale, sway, branches=2):
    pts = [(x0 + sway * math.sin(t * 1.6) * (600 - top) * 0.1 * t, 600 - (600 - top) * t) for t in [i / 30 for i in range(31)]]
    c.taper(pts, 3.4 * scale, 1.6 * scale, K)
    c.taper([(p[0] - 0.8 * scale, p[1]) for p in pts], 0.6, 0.4, OR)
    for p in pts:                                   # prickles
        for sgn in (-1, 1):
            if random.random() < 0.8:
                c.line([p, (p[0] + sgn * 3.2 * scale, p[1] - 1.5)], K, 0.4)
    for bi in range(branches):
        node = pts[int(len(pts) * (0.42 + 0.2 * bi))]
        for sgn in (-1, 1):
            # withered paired leaves
            lf = [(node[0] + sgn * 30 * scale * t, node[1] - 14 * scale * math.sin(t * 2.6) + 18 * scale * t * t) for t in [i / 14 for i in range(15)]]
            c.taper(lf, 4.5 * scale, 0.4, K)
            c.taper([(p[0], p[1] - 1) for p in lf[2:]], 0.5, 0.3, WH if sgn < 0 else HAZE)
            # side stems with small heads
            L = (95 - 25 * bi) * scale * random.uniform(0.8, 1.1)
            st = [(node[0] + sgn * L * 0.42 * math.sin(t * 1.5), node[1] - L * t) for t in [i / 14 for i in range(15)]]
            c.taper(st, 2.0 * scale, 1.1 * scale, K)
            for p in st[1:]:
                c.line([p, (p[0] + sgn * 2.4, p[1] - 1.2)], K, 0.35)
            head(st[-1][0], st[-1][1], 44 * scale * random.uniform(0.8, 1.1), 14 * scale, 0.1 * sgn)
    hx, hy = pts[-1]
    head(hx, hy, 80 * scale, 25 * scale, sway * 0.12)
    return hx, hy

teasel(352, 250, 0.72, -0.5, 1)
teasel(40, 300, 0.66, 0.6, 1)
teasel(300, 330, 0.55, 0.4, 1)
hx, hy = teasel(196, 205, 1.12, 0.35, 2)
teasel(104, 150, 0.9, -0.4, 2)

# goldfinch on the tall head
BUFF = mix(mix(Y, R, 0.45), WH, 0.55)
bx, by_ = hx + 8, hy - 108
c.poly([(bx + 12, by_ + 4), (bx + 36, by_ + 17), (bx + 33, by_ + 21), (bx + 27, by_ + 17), (bx + 30, by_ + 24), (bx + 10, by_ + 11)], K)  # tail
c.ell(bx, by_, 17, 11.5, 0.32, BUFF, K, 0.5)
c.ell(bx - 2, by_ + 5, 10, 6, 0.3, WH)
c.poly([(bx - 6, by_ - 7), (bx + 6, by_ - 8), (bx + 27, by_ + 12), (bx + 8, by_ + 8), (bx - 3, by_ + 2)], K)          # wing
c.poly([(bx + 1, by_ - 2), (bx + 20, by_ + 9), (bx + 17, by_ + 11), (bx + 1, by_ + 2)], Y)                         # yellow bar
for i in range(4): c.circ(bx + 14 + i * 3.4, by_ + 7.5 + i * 2.0, 0.9, WH)
c.circ(bx - 15, by_ - 9, 8.4, WH, K, 0.5)
c.poly([(bx - 20, by_ - 16), (bx - 12, by_ - 18.5), (bx - 6, by_ - 13), (bx - 7, by_ - 4), (bx - 11, by_ - 9), (bx - 14, by_ - 16)], K)  # crown & collar
c.ell(bx - 20.5, by_ - 9, 4.6, 5.6, 0, R)
c.poly([(bx - 23.5, by_ - 11), (bx - 32, by_ - 7.5), (bx - 23.5, by_ - 5.5)], mix(WH, Y, 0.3), K, 0.4)
c.circ(bx - 17.5, by_ - 10.5, 1.3, K); c.circ(bx - 17.9, by_ - 10.9, 0.4, WH)
for dx in (-3, 3):
    c.line([(bx + dx, by_ + 10), (bx + dx - 2, by_ + 19)], K, 0.7)
    for t in (-2.5, 0, 2.5): c.line([(bx + dx - 2, by_ + 19), (bx + dx - 2 + t, by_ + 22)], K, 0.5)
# the seed
c.pappus(300, 205, 27, WH, BR, 0.35)
for _ in range(240):                               # hoar-frost glitter low in the frame
    x, y = random.uniform(0, 400), random.uniform(430, 600)
    c.circ(x, y, random.uniform(0.3, 0.9), random.choice([WH, WH, HAZE]))
c.save()

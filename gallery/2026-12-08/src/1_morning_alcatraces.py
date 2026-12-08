"""Morning — Alcatraces. A basket of calla lilies against the dawn, Venus still up."""
import math, random
from lib import *
rnd = random.Random(8)
im, d = canvas(B)

# --- dawn sky in printed bands -------------------------------------------------
bands = [B, mix(B, SKY, .5), SKY, mix(SKY, PINK, .5), PINK, mix(PINK, ORANGE, .5), ORANGE, mix(ORANGE, Y, .6), Y]
y0 = 60
for i, c in enumerate(bands):
    y1 = 60 + (i + 1) * 46
    pts = [(0, y0)] + [(x, y0 + 5 * math.sin(x / 37 + i * 1.7) + 3 * math.sin(x / 11 + i)) for x in range(0, 401, 8)] + [(400, 600), (0, 600)]
    poly(d, pts, fill=c)
    y0 = y1
# Venus, and Spica below it
vx, vy = 52, 44
for a in range(8):
    L = 15 if a % 2 == 0 else 7
    line(d, [(vx, vy), (vx + L * math.cos(a * math.pi / 4), vy + L * math.sin(a * math.pi / 4))], Wh, 1.2)
circ(d, vx, vy, 4, fill=Wh)
circ(d, 84, 92, 1.6, fill=Wh)
for _ in range(26):
    circ(d, rnd.uniform(0, 400), rnd.uniform(0, 120), rnd.choice([.6, .8, 1.1]), fill=Wh)
# volcano on the horizon
vol = [(0, 470), (40, 452), (95, 420), (150, 372), (176, 352), (190, 350), (204, 354), (232, 378), (290, 424), (350, 452), (400, 462), (400, 600), (0, 600)]
poly(d, vol, fill=DKB)
poly(d, [(150, 372), (176, 352), (190, 350), (204, 354), (232, 378), (215, 372), (204, 384), (192, 370), (180, 386), (168, 372)], fill=Wh)
for i in range(40):  # ridges
    x = rnd.uniform(20, 380); y = rnd.uniform(400, 470)
    line(d, [(x, y), (x + rnd.uniform(-14, 14), y + rnd.uniform(14, 34))], B, .8)

# --- flower geometry ----------------------------------------------------------------
def leaf(base, tip, wid, fill, vein):
    bx, by = base; tx, ty = tip
    L = math.hypot(tx - bx, ty - by); a = math.atan2(ty - by, tx - bx)
    def tr(u, v):
        return (bx + u * L * math.cos(a) - v * wid * math.sin(a), by + u * L * math.sin(a) + v * wid * math.cos(a))
    left = bez(tr(.1, 0), tr(-.08, 1.25), tr(.55, 1.0), tr(1, 0))
    right = bez(tr(1, 0), tr(.55, -1.0), tr(-.08, -1.25), tr(.1, 0))
    poly(d, left + right, fill=fill, outline=K, w=1.1)
    line(d, [tr(.1, 0), tr(1, 0)], vein, 1.6)
    for i in range(1, 9):
        u = .12 + i * .09
        for sg in (1, -1):
            line(d, bez(tr(u, 0), tr(u + .05, sg * .3), tr(u + .12, sg * .55), tr(u + .22, sg * .78 * (1 - u * .75)), 8), vein, .8)

def stem(p0, p1, bend):
    mx = (p0[0] + p1[0]) / 2 + bend
    c = bez(p0, (p0[0], p0[1] - 80), (mx, p1[1] + 90), p1)
    line(d, c, K, 6.4); line(d, c, G, 4.4)
    line(d, [(x - 1.2, y) for x, y in c], LIME, 1.0)

def calla(cx, cy, r, ang):
    def T(pts):
        return rot([(cx + x * r, cy + y * r) for x, y in pts], ang, (cx, cy))
    # funnel behind
    fun = bez((-.86, -.05), (-.7, .9), (-.2, 1.35), (0, 1.75), 12) + bez((0, 1.75), (.2, 1.35), (.7, .9), (.86, -.05), 12)
    poly(d, T(fun), fill=PALE, outline=K, w=1.1)
    for i in range(-3, 4):
        line(d, T(bez((i * .2, .25), (i * .16, .8), (i * .07, 1.3), (0, 1.7), 8)), SKY, .7)
    # flaring rim with pointed tip
    rim = []
    for i in range(72):
        th = i / 72 * 2 * math.pi
        dl = (th - 1.5 * math.pi + .25 + math.pi) % (2 * math.pi) - math.pi
        rr = (.86 + .12 * math.cos(dl)) * (1 + .62 * math.exp(-(dl / .26) ** 2))
        rim.append((rr * math.cos(th), rr * math.sin(th) * .92 - .1))
    poly(d, T(rim), fill=Wh, outline=K, w=1.2)
    # shadowed throat and the overlapping fold
    thr = bez((-.42, -.2), (-.5, .5), (-.1, .92), (.05, .95), 12) + bez((.05, .95), (.3, .8), (.55, .3), (.38, -.3), 12) + bez((.38, -.3), (.1, -.5), (-.25, -.45), (-.42, -.2), 10)
    poly(d, T(thr), fill=PALE)
    poly(d, T(bez((-.2, .1), (-.25, .55), (-.05, .85), (.05, .93), 10) + bez((.05, .93), (.2, .75), (.3, .4), (.22, .05), 10)), fill=SKY)
    line(d, T(bez((-.84, .1), (-.5, .75), (.15, 1.05), (.6, .3), 16)), K, 1.0)
    for i in range(7):  # veins running to the lip
        a = -2.7 + i * .42
        line(d, T(bez((.25 * math.cos(a), .25 * math.sin(a) - .1), (.5 * math.cos(a + .1), .5 * math.sin(a + .1) - .1), (.7 * math.cos(a + .12), .7 * math.sin(a + .12) - .1), (.82 * math.cos(a + .1), .8 * math.sin(a + .1) - .12), 6)), SKY, .7)
    # spadix
    sp = T([(-.02, .62), (.1, -.38)])
    line(d, sp, K, max(2.6, r * .24)); line(d, sp, Y, max(1.6, r * .16))
    for i in range(5):
        t = .15 + i * .18
        circ(d, sp[0][0] + (sp[1][0] - sp[0][0]) * t, sp[0][1] + (sp[1][1] - sp[0][1]) * t, max(.6, r * .03), fill=ORANGE)

# --- the bundle ----------------------------------------------------------------------
heads = []
for i in range(60):
    for _ in range(40):
        a = rnd.uniform(0, 2 * math.pi); q = math.sqrt(rnd.uniform(0, 1))
        x = 200 + 172 * q * math.cos(a); y = 228 + 196 * q * math.sin(a)
        r = rnd.uniform(24, 38) * (0.8 + 0.35 * (y / 420))
        if all(math.hypot(x - hx, y - hy) > (r + hr) * .92 for hx, hy, hr, _ in heads) and y < 410:
            heads.append((x, y, r, rnd.uniform(-.5, .5) + (x - 200) / 260)); break
heads.sort(key=lambda h: h[1])
# back leaves
for i in range(9):
    bx = 120 + i * 20; tipx = -30 + i * 58 + rnd.uniform(-15, 15)
    leaf((bx, 470), (tipx, rnd.uniform(40, 200) if i % 2 else rnd.uniform(150, 300)), rnd.uniform(34, 48), DKG if i % 2 else G, G if i % 2 else LIME)
for x, y, r, a in heads:
    stem((200 + (x - 200) * .32, 478), (x + 1.6 * r * math.sin(-a), y + 1.6 * r * math.cos(a)), (x - 200) * .25)
for x, y, r, a in heads:
    calla(x, y, r, a)
# front leaves spilling over the rim
for bx, tx, ty, wd, f, v in [(150, 18, 430, 34, G, LIME), (250, 386, 420, 36, G, LIME), (176, 90, 520, 26, DKG, G), (226, 322, 512, 28, DKG, G)]:
    leaf((bx, 480), (tx, ty), wd, f, v)

# --- basket --------------------------------------------------------------------------
top, bot = 470, 600
def bx(y, side):  # basket edge
    t = (y - top) / (bot - top)
    return 200 + side * (128 - 34 * t + 10 * math.sin(t * math.pi))
poly(d, [(bx(y, -1), y) for y in range(top, bot + 1, 4)] + [(bx(y, 1), y) for y in range(bot, top - 1, -4)], fill=OCHRE, outline=K, w=1.5)
rows = 13; rh = (bot - top) / rows
for j in range(rows):
    ya, yb = top + j * rh, top + (j + 1) * rh
    n = 17
    for i in range(n):
        if (i + j) % 2: continue
        f0, f1 = i / n, (i + 1) / n
        xa0 = bx(ya, -1) + (bx(ya, 1) - bx(ya, -1)) * f0; xa1 = bx(ya, -1) + (bx(ya, 1) - bx(ya, -1)) * f1
        xb0 = bx(yb, -1) + (bx(yb, 1) - bx(yb, -1)) * f0; xb1 = bx(yb, -1) + (bx(yb, 1) - bx(yb, -1)) * f1
        col = Y if j not in (4, 5, 9) else (R if j != 9 else G)
        poly(d, [(xa0, ya), (xa1, ya), (xb1, yb), (xb0, yb)], fill=col, outline=K, w=.8)
        line(d, [((xa0 + xa1) / 2, ya + 1.5), ((xb0 + xb1) / 2, yb - 1.5)], CREAM if col == Y else K, .7)
# braided rim
for i in range(27):
    x = 70 + i * 10
    poly(d, [(x, 462), (x + 12, 466), (x + 8, 480), (x - 4, 476)], fill=Y if i % 2 else ORANGE, outline=K, w=.9)
save(im)

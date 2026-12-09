"""Afternoon: a geologist's cutaway — an anticline, a syncline and a thrust, each bed with its own drawn pattern."""
import math, random
from common import *
random.seed(311)
OR = mix(Y, R, 0.5); BUFF = mix(Y, WH, 0.55); BR = mix(mix(R, Y, 0.4), K, 0.5); ICE = mix(B, WH, 0.6); GREY = mix(B, K, 0.5); PINK = mix(R, WH, 0.5)
c = C(vgrad([(0, B), (0.12, mix(B, WH, 0.55)), (0.24, WH), (1, WH)]))
F = "DejaVuSans-Bold.ttf"
XS = [i * 2 for i in range(201)]
FX = lambda y: 292 - (y - 100) * 0.42                           # the thrust plane, dipping left
def fold(x, y0):
    """height of a bedding surface whose undisturbed level is y0"""
    return y0 - 92 * math.exp(-((x - 128) / 74) ** 2) + 58 * math.exp(-((x - 268) / 60) ** 2) - 0.07 * (x - 200) + 7 * math.sin(x * 0.045 + y0 * 0.01)
def bed_y(x, y0):
    return fold(x, y0)
def surf(x): return 150 - 62 * math.exp(-((x - 118) / 60) ** 2) - 30 * math.exp(-((x - 330) / 46) ** 2) + 20 * math.exp(-((x - 236) / 40) ** 2) + 5 * math.sin(x * 0.11)
# beds from the top down: (level of the bed's top, fill, pattern, line colour)
BEDS = [(40, Y, "dots", BR), (96, WH, "brick", GREY), (150, R, "dash", K), (196, BUFF, "dots", OR), (250, G, "wave", K),
        (296, Y, "brick", BR), (352, PINK, "dash", R), (398, WH, "dots", B), (452, OR, "wave", BR), (506, GREY, "cross", WH), (700, K, None, K)]
def bedpoly(k):
    top = [(x, bed_y(x, BEDS[k][0])) for x in XS]; bot = [(x, bed_y(x, BEDS[k + 1][0])) for x in XS]
    return top, bot
for k in range(len(BEDS) - 1):
    top, bot = bedpoly(k); _, fill, pat, lc = BEDS[k]
    c.poly(top + bot[::-1], fill)
    y0a, y0b = BEDS[k][0], BEDS[k + 1][0]
    n = max(2, int((y0b - y0a) / 9))
    for j in range(n):                                          # the pattern follows the bedding
        yl = y0a + (y0b - y0a) * (j + 0.5) / n
        for x in range(0, 400, 1):
            y = bed_y(x, yl); y2 = bed_y(x + 1, yl)
            if abs(y2 - y) > 12: continue
            if pat == "brick":
                if x % 2 == 0: c.line([(x, y), (x + 2, bed_y(x + 2, yl))], lc, 0.55)
                if (x + (7 if j % 2 else 0)) % 14 == 0: c.line([(x, y), (x + 0.6, y + (y0b - y0a) / n)], lc, 0.55)
            elif pat == "dots":
                if (x * 7 + j * 3) % 5 == 0: c.circ(x, y + ((x * 13) % 7) - 3, 0.7, lc)
            elif pat == "dash":
                if (x + j * 4) % 9 < 5: c.line([(x, y), (x + 1, y2)], lc, 0.7)
            elif pat == "wave":
                c.line([(x, y + 1.8 * math.sin(x * 0.9)), (x + 1, y2 + 1.8 * math.sin((x + 1) * 0.9))], lc, 0.6)
            elif pat == "cross":
                if (x + j * 5) % 10 == 0:
                    c.line([(x - 2, y - 2), (x + 2, y + 2)], lc, 0.6); c.line([(x - 2, y + 2), (x + 2, y - 2)], lc, 0.6)
for k in range(len(BEDS) - 1):                                  # bedding planes
    top, _ = bedpoly(k)
    seg = [top[0]]
    for p, q in zip(top, top[1:]):
        if abs(q[1] - p[1]) > 12: c.line(seg, K, 1.2); seg = [q]
        else: seg.append(q)
    c.line(seg, K, 1.2)
# fossils in the limestone beds
def ammonite(x, y, r, col, line):
    c.circ(x, y, r, col, line, 0.6)
    pts = [(x + r * (1 - t) * math.cos(t * 11), y + r * (1 - t) * math.sin(t * 11)) for t in [i / 50 for i in range(48)]]
    c.line(pts, line, 0.7)
    for i in range(0, 30, 2): c.line([pts[i], (x + (r * (1 - i / 50) - r * 0.22) * math.cos(i / 50 * 11), y + (r * (1 - i / 50) - r * 0.22) * math.sin(i / 50 * 11))], line, 0.4)
for x, y0, r in ((38, 118, 6.5), (196, 122, 5.5), (338, 316, 7), (150, 322, 6), (238, 330, 5), (26, 316, 5)):
    ammonite(x, bed_y(x, y0), r, WH if y0 < 200 else BUFF, K)
for x, y0 in ((90, 420), (210, 426), (330, 424), (280, 418)):                 # shells in the sandstone
    y = bed_y(x, y0)
    for k in range(5): c.line([(x, y + 4), (x - 6 + k * 3, y - 3)], B, 0.6)
    c.line([(x - 6, y - 3), (x, y - 5), (x + 6, y - 3), (x, y + 4), (x - 6, y - 3)], B, 0.7)
# the thrust: everything right of the plane is carried up and over, 50 m of throw
moved = c.im.transform((W, H), Image.AFFINE, (1, 0, -21 * S, 0, 1, 50 * S), fillcolor=GREY)
md = ImageDraw.Draw(moved)
for i in range(40):
    for j in range(6):
        x, y = (i * 10 + j * 5) * S, (556 + j * 9) * S
        md.line([(x - 6, y - 6), (x + 6, y + 6)], fill=WH, width=2); md.line([(x - 6, y + 6), (x + 6, y - 6)], fill=WH, width=2)
fm = Image.new("L", (W, H), 0); ImageDraw.Draw(fm).polygon([(FX(0) * S, 0), (W, 0), (W, H), (FX(600) * S, H)], fill=255)
c.im.paste(moved, mask=fm); c.d = ImageDraw.Draw(c.im)
c.line([(FX(y), y) for y in range(60, 601, 6)], R, 2.2)
for y in (250, 430):
    x = FX(y)
    c.line([(x + 9, y + 14), (x + 17, y - 6), (x + 12, y - 3)], K, 1.1); c.line([(x - 9, y - 14), (x - 17, y + 6), (x - 12, y + 3)], K, 1.1)
# an intrusion: a dyke of dark rock cutting up through the beds, with a baked margin
dyke = [(40 + 16 * math.sin(t * 3.2) + 16 * t, 600 - 330 * t) for t in [i / 30 for i in range(31)]]
c.taper(dyke, 15, 4, R); c.taper(dyke, 10.5, 2, K)
for p in dyke[::2]: c.circ(p[0] + random.uniform(-2, 2), p[1], 0.8, WH)
# erase everything above the land surface, then draw the world on top
sky = Image.new("RGB", (W, H)); sky.paste(vgrad([(0, B), (0.1, mix(B, WH, 0.5)), (0.25, WH), (1, WH)]))
mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon([(0, 0), (W, 0)] + [(x * S, surf(x) * S) for x in XS[::-1]], fill=255)
c.im.paste(sky, mask=mask); c.d = ImageDraw.Draw(c.im)
for cx_, cy_, n in ((300, 28, 9), (84, 44, 6)):                               # fair-weather cumulus
    for k in range(n): c.circ(cx_ + (k - n / 2) * 9, cy_ - 5 * math.sin(k * 1.3) ** 2, 8 + 3 * math.sin(k * 2.1), WH)
    c.line([(cx_ - n * 5, cy_ + 7), (cx_ + n * 4.5, cy_ + 7)], ICE, 1.0)
top = [(x, surf(x)) for x in XS]
c.poly(top + [(x, surf(x) + 5 + 2 * math.sin(x * 0.3)) for x in XS[::-1]], G)                 # turf
c.line(top, K, 1.0)
for x in range(0, 400, 2):                                                     # grass, and scree where the limestone crops out
    y = surf(x); c.line([(x, y), (x + random.uniform(-1, 1), y - random.uniform(2, 4.5))], mix(G, K, 0.3), 0.6)
for _ in range(46):
    x = random.uniform(150, 290); y = surf(x)
    h_ = random.uniform(9, 17); c.line([(x, y), (x, y - h_)], BR, 0.9)
    for k in range(5): c.poly([(x - (h_ * 0.3) * (1 - k / 5) - 0.6, y - h_ * k / 5 * 0.9 - 2), (x, y - h_ * (k / 5 * 0.9 + 0.36) - 2), (x + (h_ * 0.3) * (1 - k / 5) + 0.6, y - h_ * k / 5 * 0.9 - 2)], mix(G, K, 0.45))
sx = 118; sy = surf(sx)                                                        # summit: cairn and the day's flag
for dx, dy, r in ((-4, -2, 3.5), (3, -2, 3.5), (0, -7, 3)): c.ell(sx + dx, sy + dy, r, r * 0.8, 0, WH, K, 0.6)
flag(c, sx, sy - 9, 22, R, K)
hx = 226; hy = surf(hx) + 1                                                    # a farm in the syncline's hollow
c.poly([(hx - 11, hy), (hx + 11, hy), (hx + 11, hy - 9), (hx - 11, hy - 9)], WH, K, 0.6); c.poly([(hx - 14, hy - 8), (hx, hy - 18), (hx + 14, hy - 8)], R, K, 0.6)
c.poly([(hx - 2, hy), (hx + 2, hy), (hx + 2, hy - 6), (hx - 2, hy - 6)], K); c.poly([(hx + 5, hy - 6), (hx + 8, hy - 6), (hx + 8, hy - 3), (hx + 5, hy - 3)], B)
for dx in (-52, -44, 36, 60, 70):                                               # cows
    x = hx + dx; y = surf(x)
    c.ell(x, y - 4.5, 4.5, 2.6, 0, WH, K, 0.5); c.circ(x + 4.5, y - 6, 1.7, K); c.circ(x - 1, y - 5, 1.2, K)
    for l in (-3, 3): c.line([(x + l, y - 2.5), (x + l, y)], K, 0.6)
gx_ = 332; gy_ = surf(gx_)                                                      # the geologist, hammer raised
c.line([(gx_, gy_), (gx_ - 2, gy_ - 8), (gx_ + 2, gy_ - 8), (gx_ + 3, gy_)], K, 1.2); c.line([(gx_, gy_ - 8), (gx_, gy_ - 17)], R, 3.0)
c.circ(gx_, gy_ - 20, 2.6, OR, K, 0.5); c.line([(gx_, gy_ - 15), (gx_ + 7, gy_ - 20), (gx_ + 9, gy_ - 26)], K, 1.0); c.line([(gx_ + 6, gy_ - 26), (gx_ + 12, gy_ - 26)], K, 1.6)
# labels on white tabs
def tab(x, y, t, size=9.5):
    wd = len(t) * size * 0.34 + 4
    c.poly([(x - wd, y - 7.5), (x + wd, y - 7.5), (x + wd, y + 7.5), (x - wd, y + 7.5)], WH, K, 0.7); c.text(x, y, t, size, K, F)
tab(128, 268, "ANTICLINE"); tab(262, 392, "SYNCLINE"); tab(346, 232, "THRUST"); tab(84, 560, "DYKE"); tab(310, 578, "BASEMENT")
c.save()

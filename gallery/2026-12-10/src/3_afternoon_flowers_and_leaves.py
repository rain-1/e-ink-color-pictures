"""Afternoon: a Jacquard silk, drawn thread by thread — 200 x 300 crossings, every one a hole or no hole in a card."""
import math, random
from common import *
random.seed(10)
GW, GH = 200, 300
# classes: 0 ground, 1 white, 2 yellow, 3 green, 4 black, 5 blue, 6 dark ground
half = Image.new("L", (GW // 2, GH), 0); d = ImageDraw.Draw(half)
def E(x, y, rx, ry, v): d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=v)
def leaf(x, y, L, ang, v=3, vein=2):
    ca, sa = math.cos(ang), math.sin(ang); wd = lambda t: L * 0.3 * math.sin(math.pi * t ** 0.7)
    P = lambda u, w: (x + u * ca - w * sa, y + u * sa + w * ca)
    T = [i / 12 for i in range(13)]
    d.polygon([P(L * t, wd(t)) for t in T] + [P(L * t, -wd(t)) for t in reversed(T)], fill=v, outline=4)
    d.line([P(0, 0), P(L * 0.92, 0)], fill=vein)
    for t in (0.25, 0.45, 0.65):
        for s in (-1, 1): d.line([P(L * t, 0), P(L * (t + 0.14), s * wd(t + 0.1) * 0.75)], fill=vein)
def stem(pts, v=3, w=2):
    d.line(pts, fill=4, width=w + 2); d.line(pts, fill=v, width=w)
def curve(p0, p1, p2, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]
def rose(x, y, r):
    for ring, (k, rr, v) in enumerate(((9, 1.0, 1), (7, 0.72, 2), (5, 0.46, 1), (3, 0.22, 2))):
        for i in range(k):
            a = 2 * math.pi * i / k + ring * 0.5
            px, py = x + r * rr * 0.72 * math.cos(a), y + r * rr * 0.72 * math.sin(a)
            E(px, py, r * 0.36 * (1.1 - ring * 0.12) + 1, r * 0.36 * (1.1 - ring * 0.12) + 1, 4)
            E(px, py, r * 0.36 * (1.1 - ring * 0.12), r * 0.36 * (1.1 - ring * 0.12), v)
            d.line([(x + r * rr * 0.4 * math.cos(a), y + r * rr * 0.4 * math.sin(a)), (px, py)], fill=2 if v == 1 else 0)
    E(x, y, r * 0.13, r * 0.13, 4); d.point((x, y), fill=2)
def daisy(x, y, r, v=5, n=8):
    for i in range(n):
        a = 2 * math.pi * i / n
        E(x + r * 0.62 * math.cos(a), y + r * 0.62 * math.sin(a), r * 0.36, r * 0.36, v)
    E(x, y, r * 0.3, r * 0.3, 2)
def bud(x, y, ang, L=10):
    ca, sa = math.cos(ang), math.sin(ang)
    d.polygon([(x - 3 * sa, y + 3 * ca), (x + L * ca, y + L * sa), (x + 3 * sa, y - 3 * ca)], fill=1, outline=4)
    d.polygon([(x - 3 * sa, y + 3 * ca), (x + L * 0.5 * ca, y + L * 0.5 * sa), (x + 3 * sa, y - 3 * ca)], fill=3)
# field: a serpentine main stem (on the mirror axis at x=100 of the full cloth) with side sprays
for yy0 in (-20, 130):
    main = curve((100, yy0 + 150), (58, yy0 + 110), (96, yy0 + 62)) + curve((96, yy0 + 62), (120, yy0 + 30), (100, yy0))
    stem(main, 3, 3)
    for (bx, by, cx, cy, ex, ey, what) in ((80, yy0 + 118, 40, yy0 + 120, 26, yy0 + 92, "rose"), (84, yy0 + 84, 50, yy0 + 60, 22, yy0 + 44, "daisy"),
                                           (78, yy0 + 100, 60, yy0 + 140, 30, yy0 + 142, "bud"), (92, yy0 + 66, 70, yy0 + 30, 52, yy0 + 14, "bud"),
                                           (88, yy0 + 130, 70, yy0 + 150, 56, yy0 + 168, "daisy")):
        br = curve((bx, by), (cx, cy), (ex, ey), 16); stem(br, 3, 1)
        for i in (4, 8, 12):
            a = math.atan2(br[i + 1][1] - br[i][1], br[i + 1][0] - br[i][0])
            leaf(br[i][0], br[i][1], 15, a + 1.0); leaf(br[i][0], br[i][1], 13, a - 1.1)
        a = math.atan2(ey - cy, ex - cx)
        if what == "rose": rose(ex, ey, 21)
        elif what == "daisy": daisy(ex, ey, 9)
        else: bud(ex, ey, a)
    for i in (6, 14, 30, 40):
        a = math.atan2(main[i + 1][1] - main[i][1], main[i + 1][0] - main[i][0]); leaf(main[i][0], main[i][1], 20, a - 0.9)
    rose(100, yy0 + 62, 24)                                  # the big bloom sits on the axis and is mirrored whole
    daisy(100, yy0 + 2, 10, 1, 10)
for (x, y) in ((8, 20), (40, 176), (12, 164), (70, 8), (60, 262), (6, 240), (34, 290), (76, 196), (10, 110), (62, 76)):   # sprigged ground
    daisy(x, y, 4.5, 5 if (x + y) % 3 else 1, 6)
full = np.concatenate([np.array(half), np.array(half)[:, ::-1]], axis=1)
# borders top and bottom: a running leaf scroll between gold bars, with the woven initials and the motif card
bd = Image.fromarray(full); d = ImageDraw.Draw(bd)
for y0 in (0, GH - 26):
    d.rectangle([0, y0, GW, y0 + 25], fill=5)
    for yb in (y0 + 1, y0 + 23): d.rectangle([0, yb, GW, yb + 1], fill=2)
    for x in range(0, GW + 20, 20):
        d.arc([x - 10, y0 + 5, x + 10, y0 + 25], 180, 360, fill=1); d.arc([x, y0 + 0, x + 20, y0 + 20], 0, 180, fill=1)
        d.ellipse([x - 3, y0 + 9, x + 3, y0 + 15], fill=2, outline=4)
        d.polygon([(x + 10, y0 + 8), (x + 15, y0 + 12), (x + 10, y0 + 17), (x + 6, y0 + 12)], fill=3, outline=1)
full = np.array(bd)
d.fontmode = "1"                                               # her initials, woven into the lower border
d.rectangle([8, GH - 22, 62, GH - 5], fill=5)
d.text((35, GH - 13), "A.A.L.", fill=1, anchor="mm", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13))
full = np.array(bd)
cx0, cy0 = 150, GH - 20                                    # and the motif card, in threads
full[cy0:cy0 + 13, cx0:cx0 + 28] = 4; full[cy0 + 1:cy0 + 12, cx0 + 1:cx0 + 27] = 1
for r, row in enumerate(HOLES):
    for k, ch in enumerate(row):
        if ch == "1": full[cy0 + 3 + r * 3:cy0 + 5 + r * 3, cx0 + 3 + k * 3:cx0 + 5 + k * 3] = 4
PALC = {0: R, 1: WH, 2: Y, 3: G, 4: K, 5: B}
c = C(R)
jj, ii = np.mgrid[0:GH, 0:GW]
out = np.zeros((GH, GW, 3), np.uint8)
for v, col in PALC.items(): out[full == v] = col
satin = ((ii * 2 + jj) % 5 == 0)
out[(full == 0) & satin] = K                                # 5-end satin binding points in the ground
out[(full == 0) & ((ii * 2 + jj) % 5 == 2) & ((ii + jj * 3) % 4 == 0)] = mix(R, Y, 0.5)
tie = ((ii + jj * 3) % 8 == 0)
for v, tcol in ((1, R), (2, R), (3, K), (5, K)): out[(full == v) & tie] = tcol   # the weft floats are tied down in twill
big = np.repeat(np.repeat(out, 6, 0), 6, 1)
c.im.paste(Image.fromarray(big, "RGB")); c.d = ImageDraw.Draw(c.im)
c.save()

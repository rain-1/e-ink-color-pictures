"""Morning: a whole town drawn by one unbroken line that starts in the sun and ends in a snail."""
import math, random
from common import *
random.seed(1879)
BUFF = mix(Y, WH, 0.55); PINK = mix(R, WH, 0.6); ICE = mix(B, WH, 0.62); MINT = mix(G, WH, 0.6)
OR = mix(Y, R, 0.4); SKY = mix(B, WH, 0.82); LILAC = mix(mix(B, R, 0.4), WH, 0.6)
WALLS = [BUFF, PINK, ICE, MINT, WH, WH, LILAC, mix(OR, WH, 0.5), Y]
ROOFS = [R, R, B, OR, G, mix(R, K, 0.3), Y]
c = C(WH)
fills = []          # (poly, colour) painted first, a little off-register, like a wash under a drawing
path = []           # the one line

def wob(p):         # the hand: a smooth tremor that depends only on place, so retraced strokes agree
    x, y = p
    return (x + 0.7 * math.sin(y * 0.19 + x * 0.07) + 0.4 * math.sin(y * 0.53), y + 0.7 * math.sin(x * 0.17 - y * 0.05) + 0.4 * math.sin(x * 0.47))
def arc(cx, cy, r, a0, a1, n=14, ry=None):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + (ry or r) * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]

def building(x, yb, w, h, sc):
    """one stroke: base with door -> right wall -> roof -> left wall -> floors with window-bumps -> out at base right"""
    p = []; top = yb - h; wall = random.choice(WALLS)
    fills.append(([(x, yb), (x + w, yb), (x + w, top), (x, top)], wall))
    dw = min(6.5 * sc, w * 0.3); dh = dw * 1.7; dx = x + random.uniform(0.12, 0.6) * (w - dw)
    fills.append(([(dx, yb), (dx, yb - dh)] + arc(dx + dw / 2, yb - dh, dw / 2, math.pi, 2 * math.pi, 8) + [(dx + dw, yb)], random.choice([R, B, G, K])))
    p += [(x, yb), (dx, yb), (dx, yb - dh)] + arc(dx + dw / 2, yb - dh, dw / 2, math.pi, 2 * math.pi, 8) + [(dx + dw, yb), (x + w, yb), (x + w, top)]
    kind = random.choice(["gable", "gable", "dome", "battle", "steps", "spire", "saw", "chimney"])
    if w < 16 * sc and kind in ("battle", "saw", "steps"): kind = "spire"
    if kind == "gable":
        rh = w * random.uniform(0.35, 0.7); roof = [(x + w + 2, top), (x + w / 2, top - rh), (x - 2, top)]
    elif kind == "spire":
        rh = w * random.uniform(1.0, 1.7); roof = [(x + w + 1, top), (x + w / 2, top - rh), (x + w / 2, top - rh - 7 * sc), (x + w / 2 + 5 * sc, top - rh - 5 * sc), (x + w / 2, top - rh - 3 * sc), (x + w / 2, top - rh), (x - 1, top)]
    elif kind == "dome":
        a = arc(x + w / 2, top, w / 2, 0, -math.pi / 2, 9); b = arc(x + w / 2, top, w / 2, -math.pi / 2, -math.pi, 9)
        cx, ty = x + w / 2, top - w / 2
        roof = a + [(cx, ty - 6 * sc)] + arc(cx, ty - 8 * sc, 2 * sc, math.pi / 2, math.pi * 2.5, 10) + [(cx, ty)] + b
    elif kind == "battle":
        n = max(3, int(w / (5 * sc))) | 1; s = w / n; roof = []
        for i in range(n):
            xx = x + w - i * s; yy = top - (4 * sc if i % 2 == 0 else 0)
            roof += [(xx, yy), (xx - s, yy)]
    elif kind == "steps":
        n = 4; roof = []
        for i in range(n): roof += [(x + w - i * w / (2 * n), top - i * 5 * sc), (x + w - (i + 1) * w / (2 * n), top - i * 5 * sc)]
        roof += [(x + w / 2, top - n * 5 * sc)]
        for i in range(n - 1, -1, -1): roof += [(x + (i + 1) * w / (2 * n), top - i * 5 * sc), (x + i * w / (2 * n), top - i * 5 * sc)]
    elif kind == "saw":
        n = max(2, int(w / (9 * sc))); s = w / n; roof = []
        for i in range(n): roof += [(x + w - i * s, top), (x + w - i * s, top - 8 * sc), (x + w - (i + 1) * s, top)]
    else:
        cw = 5 * sc; cx = x + w * 0.3
        roof = [(x + w + 2, top), (x + w * 0.62, top - w * 0.4), (cx + cw, top - w * 0.4), (cx + cw, top - w * 0.4 - 9 * sc), (cx, top - w * 0.4 - 9 * sc), (cx, top - w * 0.4), (x + w * 0.2, top - w * 0.4), (x - 2, top)]
    fills.append((roof + [(x, top), (x + w, top)], random.choice(ROOFS)))
    p += roof + [(x, top)]
    fh = 15 * sc; n = max(1, int(h / fh)); side = 0                    # floors, top down, boustrophedon inside the house
    for k in range(n - 1, 0, -1):
        y = yb - k * fh; nw = max(1, int(w / (9 * sc))); s = w / nw; ww = s * 0.48; wh = fh * 0.5
        seg = [(x, y)]
        for i in range(nw):
            wx = x + i * s + (s - ww) / 2
            seg += [(wx, y), (wx, y - wh), (wx + ww, y - wh), (wx + ww, y)]
            fills.append(([(wx, y), (wx, y - wh), (wx + ww, y - wh), (wx + ww, y)], random.choice([Y, Y, B, WH, K, OR])))
        seg.append((x + w, y))
        p += seg if side == 0 else seg[::-1]; side ^= 1
    p += [(x + w * side, yb)] + ([] if side else [(x + w, yb)])
    return p

def tree(x, yb, sc):
    h = random.uniform(14, 26) * sc; r = random.uniform(5, 9) * sc
    if random.random() < 0.5:
        fills.append((arc(x, yb - h - r, r, 0, 2 * math.pi, 20), random.choice([G, G, MINT, OR])))
        return [(x, yb), (x, yb - h)] + arc(x, yb - h - r, r, math.pi / 2, math.pi * 2.5, 20) + [(x, yb)]
    tri = [(x, yb - h * 0.4), (x - r, yb - h * 0.4), (x, yb - h * 1.9), (x + r, yb - h * 0.4), (x, yb - h * 0.4)]
    fills.append((tri, G)); return [(x, yb)] + tri + [(x, yb)]

def row(yb, sc, maxh):
    p = [(6, yb)]; x = 10 + random.uniform(0, 6)
    while x < 380:
        if random.random() < 0.3:
            p += tree(x + 4 * sc, yb, sc); x += 11 * sc
        w = random.uniform(13, 34) * sc; w = min(w, 394 - x)
        if w < 9 * sc: break
        p += building(x, yb, w, random.uniform(0.55, 1.0) * maxh, sc); x += w + random.choice([0, 0, 2, 5]) * sc
    return p + [(394, yb)]

# the sun: the line begins at its centre and unwinds
SX, SY = 306, 50
fills.append((arc(SX, SY, 31, 0, 2 * math.pi, 40), Y))
path += [(SX + 2.05 * a * math.cos(a), SY + 2.05 * a * math.sin(a)) for a in [i * 0.12 for i in range(1, 132)]]
ex, ey = path[-1]
# ... wanders west as a range of hills with two birds in it
hill = []
for i in range(1, 80):
    t = i / 79; x = ex - (ex - 6) * t
    y = ey + 30 * t + 15 * math.sin(t * 13) * (0.4 + t) - (12 * abs(math.sin(t * 40)) if 0.3 < t < 0.47 else 0)
    hill.append((x, y))
path += hill
fills.append(([(6, 118)] + hill[::-1] + [(ex, 118)], SKY))
bases = [118, 190, 268, 352, 444, 548]; scs = [0.62, 0.74, 0.86, 1.0, 1.15, 1.3]
for i, (yb, sc) in enumerate(zip(bases, scs)):
    prev = bases[i - 1] if i else 62
    fills.append(([(0, yb), (400, yb), (400, yb + 5 * sc), (0, yb + 5 * sc)], [MINT, BUFF, ICE, PINK, BUFF, MINT][i]))
    r = row(yb, sc, (yb - prev) * 0.8)
    if i % 2: r = r[::-1]
    path += r
    if i < 5:                                                           # stairs down to the next street
        xx = 394 if i % 2 == 0 else 6; n = 7; dy = (bases[i + 1] - yb) / n
        for k in range(n): path += [(xx + (2.5 if k % 2 == 0 else -2.5), yb + (k + 0.5) * dy), (xx, yb + (k + 1) * dy)]
# ... and the line walks out along the bottom and curls up into the snail's shell
end = [(6, 548), (6, 580)] + [(6 + 300 * t, 580 + 5 * math.sin(t * 30)) for t in [i / 60 for i in range(61)]]
SNX, SNY = 338, 571
end += [(SNX + (15.5 - 0.105 * i) * math.cos(2.2 - i * 0.14), SNY + (15.5 - 0.105 * i) * math.sin(2.2 - i * 0.14)) for i in range(140)]
path += end
fills.append((arc(SNX, SNY, 15.5, 0, 2 * math.pi, 30), OR))
fills.append(([(SNX - 22, 589), (SNX + 30, 589), (SNX + 36, 572), (SNX + 27, 577), (SNX + 16, 582), (SNX - 18, 582)], BUFF))

for poly, col in fills:
    c.poly([wob((x + 1.6, y + 1.1)) for x, y in poly], col)
# subdivide so the tremor shows on long strokes
fine = []
for a, b in zip(path, path[1:]):
    n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 4))
    fine += [wob((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n)) for k in range(n)]
fine.append(wob(path[-1]))
c.line(fine, K, 1.25)
c.circ(*wob(path[0]), 2.2, R)                                           # where it starts
for dx in (30, 35):                                                     # the snail's horns: the only strokes off the line
    c.line([(SNX + 31, 575), (SNX + dx + 2, 565)], K, 0.9); c.circ(SNX + dx + 2, 565, 1.2, K)
c.save()

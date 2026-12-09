"""Morning: a northern town in the blue hour of Lucia morning — a light in every window, the bakery already open."""
import math, random
from common import *
random.seed(1313)
ICE = mix(B, WH, 0.5); PALE = mix(B, WH, 0.78); DB = mix(B, K, 0.5); DEEP = mix(B, K, 0.75); BR = mix(R, K, 0.6); FALU = mix(R, K, 0.22)
OR = mix(Y, R, 0.45); OCH = mix(Y, R, 0.12); DG = mix(G, K, 0.55); SNOW = mix(B, WH, 0.6)
c = C(vgrad([(0, mix(B, K, 0.35)), (0.12, B), (0.27, B), (0.36, mix(B, WH, 0.45)), (0.40, mix(R, WH, 0.6)), (0.43, mix(Y, WH, 0.4)), (1, WH)]))
# ---- last stars, the morning star, a forested ridge
for _ in range(120):
    x, y = random.uniform(0, 400), random.uniform(0, 170); c.circ(x, y, random.choice([0.4, 0.5, 0.7]), WH if y < 120 else ICE)
vx, vy = 318, 64
c.glow(vx, vy, 16, WH, 0.7); c.circ(vx, vy, 2.2, WH)
for a in range(4): c.line([(vx, vy), (vx + 9 * math.cos(a * math.pi / 2), vy + 9 * math.sin(a * math.pi / 2))], WH, 0.5)
def ridge(x): return 238 - 46 * math.exp(-((x - 150) / 150) ** 2) - 22 * math.exp(-((x - 380) / 80) ** 2) + 5 * math.sin(x * 0.05)
c.poly([(-5, 300)] + [(x, ridge(x)) for x in range(-5, 406, 5)] + [(405, 300)], DEEP)
def spruce(x, yb, h, col, snow=None, tiers=6):
    c.line([(x, yb), (x, yb - h)], col, max(0.6, h * 0.03))
    for i in range(tiers):
        t = i / tiers; yt = yb - h + h * t * 0.92; w = h * (0.06 + 0.3 * t); hh = h * 0.26
        pts = [(x, yt - hh * 0.3), (x + w, yt + hh), (x + w * 0.5, yt + hh * 0.8), (x, yt + hh * 1.05), (x - w * 0.5, yt + hh * 0.8), (x - w, yt + hh)]
        c.poly(pts, col)
        if snow: c.poly([(x, yt - hh * 0.3), (x + w * 0.85, yt + hh * 0.86), (x + w * 0.3, yt + hh * 0.5), (x, yt + hh * 0.2), (x - w * 0.4, yt + hh * 0.55), (x - w * 0.8, yt + hh * 0.84)], snow)
for x in range(-4, 410, 7):
    spruce(x + random.uniform(-2, 2), ridge(x) + 6, random.uniform(16, 30), random.choice([DEEP, K, DB]), None, 4)
# ---- snow slopes the town stands on
for yb, col in ((262, ICE), (330, SNOW), (410, ICE), (500, SNOW)):
    c.poly([(-5, 610)] + [(x, yb + 6 * math.sin(x * 0.021 + yb) - 14 * math.exp(-((x - 190) / 170) ** 2)) for x in range(-5, 406, 5)] + [(405, 610)], col)
# ---- houses
def window(x, y, w, h, kind, s):
    c.glow(x + w / 2, y + h * 0.6, w * 1.9, Y, 0.55)
    c.rect(x - 1.1 * s, y - 1.1 * s, x + w + 1.1 * s, y + h + 1.1 * s, WH, K, 0.4)
    if kind == "full":
        c.rect(x, y, x + w, y + h, Y); c.rect(x, y + h * 0.62, x + w, y + h, OR)
    else:
        c.rect(x, y, x + w, y + h, DEEP); c.poly([(x + 0.5, y + h), (x + w / 2, y + h * 0.3), (x + w - 0.5, y + h)], Y)      # the candle arch
        c.poly([(x + w * 0.25, y + h), (x + w / 2, y + h * 0.58), (x + w * 0.75, y + h)], mix(Y, WH, 0.6))
    if kind == "star":
        cx, cy, r = x + w / 2, y + h * 0.4, w * 0.36
        c.poly([(cx + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5), cy - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)], R)
    c.line([(x + w / 2, y), (x + w / 2, y + h)], WH, 0.5 * s + 0.2); c.line([(x, y + h * 0.4), (x + w, y + h * 0.4)], WH, 0.5 * s + 0.2)
def smoke(x, y, s):
    for i in range(30):
        t = i / 29; c.circ(x + 7 * s * math.sin(t * 5 + x) * t + 10 * s * t, y - 46 * s * t, (1.3 + 3.6 * t) * s, random.choice([PALE, ICE, WH]))
def house(x, yb, w, h, wall, s, gable):
    rh = w * (0.42 if gable else 0.3); ov = 3 * s; dark = mix(wall, K, 0.35)
    c.rect(x, yb - h, x + w, yb, wall, K, 0.6)
    if gable: c.poly([(x, yb - h), (x + w / 2, yb - h - rh), (x + w, yb - h)], wall, K, 0.6)
    step = 2.6 * s
    if wall in (FALU, BR, DG):                                                  # board and batten
        for i in range(1, int(w / step)): c.line([(x + i * step, yb - h - (rh * (1 - abs(2 * i * step / w - 1)) if gable else 0)), (x + i * step, yb)], dark, 0.4)
    else:                                                                       # clapboard
        for i in range(1, int(h / step)): c.line([(x, yb - i * step), (x + w, yb - i * step)], dark, 0.4)
    for xx in (x + 1 * s, x + w - 1 * s): c.line([(xx, yb - h), (xx, yb)], WH, 1.3 * s)
    cx = x + w * random.choice([0.25, 0.7])
    c.rect(cx, yb - h - rh - 5 * s, cx + 6 * s, yb - h - rh * 0.3, BR, K, 0.4); c.rect(cx - 1, yb - h - rh - 7 * s, cx + 6 * s + 1, yb - h - rh - 4 * s, WH)
    smoke(cx + 3 * s, yb - h - rh - 8 * s, s)
    if gable:
        for sg in (-1, 1):
            c.line([(x + w / 2, yb - h - rh), (x + w / 2 + sg * (w / 2 + ov), yb - h + ov * 0.8)], K, 2.4 * s)
            c.line([(x + w / 2, yb - h - rh - 2.2 * s), (x + w / 2 + sg * (w / 2 + ov), yb - h + ov * 0.8 - 2.2 * s)], WH, 3.4 * s)
        c.circ(x + w / 2, yb - h - rh - 2.2 * s, 2.2 * s, WH)
        window(x + w / 2 - 3.5 * s, yb - h - rh * 0.52, 7 * s, 9 * s, random.choice(["arch", "star"]), s)
    else:
        roof = [(x - ov, yb - h), (x + 4 * s, yb - h - rh), (x + w - 4 * s, yb - h - rh), (x + w + ov, yb - h)]
        c.poly(roof, K); c.poly([(x - ov + 2 * s, yb - h - 2.4 * s), (x + 4 * s, yb - h - rh - 1.5 * s), (x + w - 4 * s, yb - h - rh - 1.5 * s), (x + w + ov - 2 * s, yb - h - 2.4 * s)], WH)
        for i in range(int(w / (5 * s))): xi = x + i * 5 * s; c.poly([(xi, yb - h - 2.4 * s), (xi + 2.4 * s, yb - h - 2.4 * s), (xi + 1.2 * s, yb - h + random.uniform(0, 3.5) * s)], WH)     # icicles
    n = max(2, int(w / (15 * s))); rows = max(1, int(h / (21 * s))); ww, wh = 8 * s, 11 * s; door = random.randrange(n) if rows else -1
    for r in range(rows):
        for i in range(n):
            wx = x + (i + 0.5) * w / n - ww / 2; wy = yb - h + 5 * s + r * (h - 4 * s) / rows
            if r == rows - 1 and i == door:
                c.rect(wx - 0.5 * s, wy - 1 * s, wx + ww + 0.5 * s, yb, mix(G, K, 0.4) if wall != DG else BR, WH, 0.5 * s + 0.3); c.circ(wx + ww * 0.8, yb - (yb - wy) * 0.45, 0.6 * s, Y)
                c.rect(wx - 2 * s, yb - 1.4 * s, wx + ww + 2 * s, yb + 1 * s, WH)
            else: window(wx, wy, ww, wh, random.choices(["arch", "full", "star"], [6, 3, 1])[0], s)
    c.poly([(x - 4 * s, yb + 2 * s), (x + w * 0.3, yb - 2.4 * s), (x + w * 0.7, yb - 1.6 * s), (x + w + 4 * s, yb + 2 * s)], WH)        # drift against the wall
WALLS = [FALU, FALU, FALU, OCH, WH, BR, DG, OCH, FALU, ICE]
# the church on the hill
cx0, cyb = 150, 222
c.rect(cx0 - 8, cyb - 60, cx0 + 8, cyb, WH, K, 0.6); c.poly([(cx0 - 10, cyb - 60), (cx0, cyb - 116), (cx0 + 10, cyb - 60)], K); c.poly([(cx0 - 9, cyb - 61), (cx0, cyb - 114), (cx0 - 2, cyb - 61)], WH)
c.line([(cx0, cyb - 116), (cx0, cyb - 126)], K, 0.8); c.line([(cx0 - 3, cyb - 122), (cx0 + 3, cyb - 122)], K, 0.8)
c.rect(cx0 + 8, cyb - 30, cx0 + 62, cyb, WH, K, 0.6); c.poly([(cx0 + 8, cyb - 30), (cx0 + 8, cyb - 46), (cx0 + 60, cyb - 46), (cx0 + 66, cyb - 30)], K); c.poly([(cx0 + 9, cyb - 33), (cx0 + 9, cyb - 47), (cx0 + 58, cyb - 47), (cx0 + 62, cyb - 33)], WH)
c.circ(cx0, cyb - 46, 4, Y, K, 0.5); c.line([(cx0, cyb - 46), (cx0, cyb - 49)], K, 0.5); c.line([(cx0, cyb - 46), (cx0 + 2, cyb - 45)], K, 0.5)
for i in range(5):
    x = cx0 + 15 + i * 9.5; c.glow(x + 2, cyb - 14, 9, Y, 0.6); c.rect(x, cyb - 22, x + 4.5, cyb - 8, Y, K, 0.4); c.circ(x + 2.25, cyb - 22, 2.25, Y, K, 0.4)
c.rect(cx0 - 3, cyb - 12, cx0 + 3, cyb, BR, K, 0.4); c.rect(cx0 - 2, cyb - 34, cx0 + 2, cyb - 26, Y, K, 0.4)
for yb, s, n, hh in ((258, 0.62, 11, (22, 34)), (326, 0.85, 8, (30, 46)), (404, 1.12, 6, (38, 62))):
    xs = -14 + random.uniform(-8, 4)
    for i in range(n + 2):
        w = random.uniform(30, 52) * s; h = random.uniform(*hh)
        if yb == 258 and 126 < xs + w / 2 < 226: xs += w * 0.9; continue          # leave the church its place
        y = yb + 6 * math.sin(xs * 0.021 + yb) - 14 * math.exp(-((xs - 190) / 170) ** 2)
        house(xs, y, w, h, random.choice(WALLS), s, random.random() < 0.45)
        if random.random() < 0.6: spruce(xs + w + 5 * s, y + 2, random.uniform(26, 44) * s, DG, WH, 5)
        xs += w + random.uniform(4, 15) * s
        if xs > 410: break
# ---- nearest row: the bakery in the middle
random.seed(6)
house(-22, 500, 86, 84, FALU, 1.5, True)
house(318, 504, 110, 74, OCH, 1.5, False)
bx, by, bw, bh = 96, 502, 196, 96
c.rect(bx, by - bh, bx + bw, by, WH, K, 0.7)
for i in range(1, 24): c.line([(bx, by - i * 4), (bx + bw, by - i * 4)], ICE, 0.4)
c.poly([(bx - 6, by - bh), (bx + 10, by - bh - 44), (bx + bw - 10, by - bh - 44), (bx + bw + 6, by - bh)], K); c.poly([(bx - 2, by - bh - 4), (bx + 11, by - bh - 46), (bx + bw - 11, by - bh - 46), (bx + bw + 2, by - bh - 4)], WH)
for i in range(38): xi = bx - 4 + i * 5.3; c.poly([(xi, by - bh - 4), (xi + 3, by - bh - 4), (xi + 1.5, by - bh + random.uniform(1, 7))], WH)
for dx in (56, 132):                                                            # dormers
    c.rect(bx + dx - 12, by - bh - 36, bx + dx + 12, by - bh - 8, WH, K, 0.6); c.poly([(bx + dx - 15, by - bh - 36), (bx + dx, by - bh - 50), (bx + dx + 15, by - bh - 36)], K); c.poly([(bx + dx - 13, by - bh - 39), (bx + dx, by - bh - 52), (bx + dx + 13, by - bh - 39)], WH)
    window(bx + dx - 7, by - bh - 31, 14, 19, "star", 1.5)
c.rect(bx + 150, by - bh - 62, bx + 164, by - bh - 30, BR, K, 0.5); c.rect(bx + 148, by - bh - 66, bx + 166, by - bh - 61, WH); smoke(bx + 157, by - bh - 68, 2.0)
for i in range(5): window(bx + 13 + i * 37, by - bh + 9, 14, 20, ["arch", "full", "arch", "star", "arch"][i], 1.5)
c.rect(bx + 26, by - 50, bx + 170, by - 39, FALU, K, 0.6); c.text(bx + 98, by - 44.5, "B A G E R I", 9.5, WH, "DejaVuSerif-Bold.ttf")
c.glow(bx + 62, by - 12, 70, Y, 0.6)
c.rect(bx + 12, by - 36, bx + 112, by - 6, Y, K, 0.8)                             # the shop window: shelves of saffron buns
for r in range(2):
    c.line([(bx + 12, by - 22 + r * 14), (bx + 112, by - 22 + r * 14)], BR, 1.2)
    for i in range(9):
        x = bx + 19 + i * 10.6; y = by - 26 + r * 14
        c.arc(x - 1.6, y, 2.2, 0.5, 5.2, BR, 1.5); c.arc(x + 1.6, y + 1.6, 2.2, 3.6, 8.3, BR, 1.5)
for x in (bx + 45, bx + 78): c.line([(x, by - 36), (x, by - 6)], WH, 1.6)
c.rect(bx + 126, by - 38, bx + 152, by, Y, K, 0.8); c.rect(bx + 126, by - 38, bx + 139, by, mix(G, K, 0.4), WH, 0.7); c.rect(bx + 128.5, by - 34, bx + 136.5, by - 18, Y, K, 0.4)     # door ajar
c.poly([(bx + 139, by), (bx + 152, by), (bx + 186, by + 50), (bx + 128, by + 50)], mix(Y, WH, 0.45)); c.poly([(bx + 12, by + 2), (bx + 112, by + 2), (bx + 126, by + 22), (bx - 8, by + 22)], mix(Y, WH, 0.55))
c.lantern(bx + 160, by - 30, 15, K); c.line([(bx + 160, by - 45), (bx + 160, by - 50), (bx + 154, by - 50)], K, 0.8)                  # the day's lantern, by the door
# ---- street: tracks, lamp, people
for _ in range(240):
    x, y = random.uniform(0, 400), random.uniform(512, 600); L = random.uniform(8, 30)
    c.line([(x, y), (x + L, y + random.uniform(-1.5, 1.5))], random.choice([B, B, WH, WH, ICE]), 0.5)
for sgn in (-1, 1): c.line([(-5, 566 + sgn * 5 + 10), (120, 560 + sgn * 5), (260, 566 + sgn * 5), (405, 556 + sgn * 5)], B, 0.9)        # sledge tracks
def person(x, y, h, coat, hat, lean=0.0):
    c.taper([(x - h * 0.08, y), (x - h * 0.04 + lean * h * 0.2, y - h * 0.42)], h * 0.1, h * 0.12, K); c.taper([(x + h * 0.1, y), (x + h * 0.04 + lean * h * 0.2, y - h * 0.42)], h * 0.1, h * 0.12, K)
    bx_ = x + lean * h * 0.25
    c.poly([(bx_ - h * 0.2, y - h * 0.3), (bx_ + h * 0.2, y - h * 0.3), (bx_ + h * 0.14, y - h * 0.8), (bx_ - h * 0.14, y - h * 0.8)], coat, K, 0.5)
    c.circ(bx_ + lean * h * 0.1, y - h * 0.88, h * 0.09, mix(R, WH, 0.6), K, 0.4); c.poly([(bx_ - h * 0.1 + lean * h * 0.1, y - h * 0.92), (bx_ + lean * h * 0.1, y - h * 1.08), (bx_ + h * 0.1 + lean * h * 0.1, y - h * 0.92)], hat, K, 0.4)
    c.circ(bx_ + lean * h * 0.1, y - h * 1.08, h * 0.035, WH)
    return bx_
p = person(250, 556, 50, DB, R, 0.1); c.taper([(p + 4, 556 - 36), (p + 20, 556 - 24)], 4, 3, DB); c.rect(p + 14, 556 - 26, p + 40, 556 - 22, BR, K, 0.4)     # the baker's girl with a tray
for i in range(4): c.circ(p + 19 + i * 6, 556 - 28, 2.4, OR, BR, 0.5)
p = person(76, 578, 40, R, WH, 0.2); c.line([(p - 4, 578 - 24), (30, 580)], K, 0.6)                                                    # a child towing a sledge
c.poly([(8, 574), (36, 574), (38, 578), (6, 578)], BR, K, 0.5); c.line([(4, 583), (40, 583), (44, 579)], K, 1.0)
for xx in (12, 32): c.line([(xx, 578), (xx, 583)], K, 0.8)
c.poly([(10, 574), (14, 560), (30, 560), (34, 574)], G, K, 0.5); c.line([(12, 566), (32, 566)], R, 1.2)
lx = 354; c.line([(lx, 600), (lx, 492)], K, 2.2); c.glow(lx, 484, 38, Y, 0.7); c.poly([(lx - 5, 492), (lx - 7, 478), (lx + 7, 478), (lx + 5, 492)], Y, K, 0.7); c.poly([(lx - 9, 478), (lx, 470), (lx + 9, 478)], K); c.poly([(lx - 8, 477), (lx, 469), (lx + 3, 474)], WH)
c.save()

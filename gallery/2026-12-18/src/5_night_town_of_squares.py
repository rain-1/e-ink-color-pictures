"""Night: a hill town with no moon over it - the only light is its own windows, square by square."""
import math, random
from common import *
random.seed(54)
DIM = mix(B, K, 0.45); DEEP = mix(B, K, 0.8); ICE = mix(B, WH, 0.55); OR = mix(Y, R, 0.45); PINK = mix(R, WH, 0.4)
WALL = [mix(B, K, 0.82), mix(B, K, 0.72), mix(R, K, 0.82), mix(G, K, 0.84), mix(mix(R, B, 0.5), K, 0.8), K, K]
LIGHT = [Y, Y, Y, OR, OR, R, ICE, WH, G, mix(Y, WH, 0.5), PINK]
c = C(K)
# stars as small signs: dots, crosses, asterisks, squares
for _ in range(520):
    x, y = random.uniform(0, 400), random.uniform(0, 330) ** 1.0
    k = random.random(); col = random.choice([WH, WH, ICE, DIM, DIM, Y])
    if k < 0.74: c.circ(x, y, random.choice([0.35, 0.45, 0.6]), col)
    elif k < 0.86: c.line([(x - 2, y), (x + 2, y)], col, 0.45); c.line([(x, y - 2), (x, y + 2)], col, 0.45)
    elif k < 0.94:
        for a in (0, 1.05, 2.1): c.line([(x - 2.4 * math.cos(a), y - 2.4 * math.sin(a)), (x + 2.4 * math.cos(a), y + 2.4 * math.sin(a))], col, 0.45)
    else: c.poly([(x - 1.1, y - 1.1), (x + 1.1, y - 1.1), (x + 1.1, y + 1.1), (x - 1.1, y + 1.1)], col)
refl = []                                                           # lit windows, remembered for the water
WATER = 522
def window(x, y, w, h, col):
    c.poly([(x - 1.3, y - 1.3), (x + w + 1.3, y - 1.3), (x + w + 1.3, y + h + 1.3), (x - 1.3, y + h + 1.3)], mix(col, K, 0.62))
    c.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col)
    if w > 4.5: c.line([(x + w / 2, y), (x + w / 2, y + h)], K, 0.5); c.line([(x, y + h / 2), (x + w, y + h / 2)], K, 0.5)
    refl.append((x + w / 2, y, col))
def house(x, yb, w, h, sc):
    wall = random.choice(WALL); edge = random.choice([DIM, DIM, B, mix(R, K, 0.4)])
    top = yb - h
    kind = random.choice(["flat", "gable", "gable", "dome", "tower", "step", "flat"])
    c.poly([(x, yb), (x, top), (x + w, top), (x + w, yb)], wall, edge, 0.7)
    rc = random.choice([mix(R, K, 0.6), mix(B, K, 0.55), mix(R, K, 0.72), mix(G, K, 0.7)])
    if kind == "gable":
        c.poly([(x - 1.5, top), (x + w / 2, top - w * 0.45), (x + w + 1.5, top)], rc, edge, 0.7)
        for k in range(1, 5): c.line([(x + w * k / 10, top - w * 0.09 * k + 1), (x + w - w * k / 10, top - w * 0.09 * k + 1)], edge, 0.4)
    elif kind == "dome":
        c.poly([(x + w / 2 + w / 2 * math.cos(a), top - w / 2 * math.sin(a)) for a in [math.pi * k / 16 for k in range(17)]], rc, edge, 0.7)
        c.line([(x + w / 2, top - w / 2), (x + w / 2, top - w / 2 - 6 * sc)], ICE, 0.6); c.circ(x + w / 2, top - w / 2 - 6 * sc, 1.2, Y)
    elif kind == "tower":
        tw = w * 0.42; tx = x + random.choice([0, w - tw]); th = h * random.uniform(0.5, 0.9)
        c.poly([(tx, top), (tx, top - th), (tx + tw, top - th), (tx + tw, top)], wall, edge, 0.7)
        c.poly([(tx - 1.5, top - th), (tx + tw / 2, top - th - tw * 1.2), (tx + tw + 1.5, top - th)], rc, edge, 0.7)
        window(tx + tw * 0.3, top - th + 4 * sc, tw * 0.4, tw * 0.55, random.choice(LIGHT))
    elif kind == "step":
        for k in range(3): c.poly([(x + k * w / 7, top - k * 4 * sc), (x + k * w / 7, top - (k + 1) * 4 * sc), (x + w - k * w / 7, top - (k + 1) * 4 * sc), (x + w - k * w / 7, top - k * 4 * sc)], wall, edge, 0.6)
    else:
        for k in range(int(w / 5)): c.line([(x + 2 + k * 5, top), (x + 2 + k * 5, top - 2.5)], edge, 1.2)
    # the glowing squares
    ws = random.choice([4.2, 5, 6]) * sc; gap = ws * random.uniform(0.55, 0.9)
    nx = max(1, int((w - gap) / (ws + gap))); ny = max(1, int((h - gap) / (ws + gap)))
    ox = x + (w - nx * (ws + gap) + gap) / 2; p = random.choice([0.25, 0.45, 0.6, 0.8]); fam = random.sample(LIGHT, 3)
    for a in range(nx):
        for b in range(ny):
            wx, wy = ox + a * (ws + gap), top + gap + b * (ws + gap)
            if random.random() < p: window(wx, wy, ws, ws, random.choice(fam))
            else: c.poly([(wx, wy), (wx + ws, wy), (wx + ws, wy + ws), (wx, wy + ws)], K, edge, 0.4)
    if random.random() < 0.4:                                       # arched door spilling light
        dx = x + w * random.uniform(0.2, 0.7); dw = 4.5 * sc
        c.poly([(dx, yb), (dx, yb - dw * 1.3)] + [(dx + dw / 2 - dw / 2 * math.cos(a), yb - dw * 1.3 - dw / 2 * math.sin(a)) for a in [math.pi * k / 8 for k in range(9)]] + [(dx + dw, yb)], OR)
        refl.append((dx + dw / 2, yb - 6, OR))
def lamp(x, y, sc):
    c.line([(x, y), (x, y - 9 * sc)], DIM, 0.7)
    for a in range(8): c.line([(x, y - 10 * sc), (x + 5.5 * sc * math.cos(a * 0.785), y - 10 * sc + 5.5 * sc * math.sin(a * 0.785))], mix(Y, K, 0.45), 0.4)
    c.circ(x, y - 10 * sc, 1.5 * sc, Y); refl.append((x, y - 10 * sc, Y))
# the hill, terrace by terrace, far to near
rows = [(168, 0.6), (200, 0.68), (236, 0.76), (276, 0.86), (320, 0.96), (368, 1.08), (420, 1.2), (474, 1.34), (WATER, 1.5)]
PX = 214
# the tower on the summit, with the snail for a weathervane
c.poly([(PX - 9, 150), (PX - 7, 84), (PX + 7, 84), (PX + 9, 150)], DEEP, DIM, 0.7)
c.poly([(PX - 10, 84), (PX, 58), (PX + 10, 84)], mix(R, K, 0.6), DIM, 0.7)
c.circ(PX, 100, 5, Y); c.line([(PX, 100), (PX, 96.5)], K, 0.6); c.line([(PX, 100), (PX + 2.5, 101)], K, 0.6)
window(PX - 2.5, 116, 5, 7, OR); window(PX - 2.5, 132, 5, 7, Y)
c.line([(PX, 58), (PX, 46)], ICE, 0.7); c.snail(PX - 1, 46, 6.5, Y, ICE, K, lw=0.8)
for i, (yb, sc) in enumerate(rows):
    hw = 34 + (yb - 150) ** 1.12 * 0.62; x = PX - hw + random.uniform(-6, 6)
    while x < min(PX + hw, 404):
        w = random.uniform(15, 36) * sc; h = random.uniform(24, 50) * sc
        house(x, yb, w, h, sc)
        if random.random() < 0.3: lamp(x + w + 2 * sc, yb, sc); x += 4 * sc
        x += w + random.choice([-2, 0, 0, 1]) * sc
    # the terrace wall and a flight of steps up to the row behind
    c.line([(PX - hw - 6, yb), (PX + hw + 6, yb)], DIM, 1.0)
    if i:
        sx = PX + random.uniform(-0.7, 0.7) * hw
        for k in range(10): c.line([(sx + k * 1.6 * sc, yb - k * 1.5 * sc), (sx + 8 * sc + k * 1.6 * sc, yb - k * 1.5 * sc)], ICE if k % 2 else DIM, 0.5)
# the harbour: every lit square answered by a broken stroke
c.poly([(0, WATER), (400, WATER), (400, 600), (0, 600)], K)
c.line([(0, WATER), (400, WATER)], ICE, 1.0)
for x, y, col in refl:
    d = WATER - y
    if d > 190 or random.random() < 0.25: continue
    y0 = WATER + 3 + d * 0.38
    for k in range(3):
        yy = y0 + k * random.uniform(2.5, 4.5) + random.uniform(-1, 1); L = random.uniform(2, 6) * (1 + (yy - WATER) / 60)
        if yy < 598: c.line([(x - L + random.uniform(-2, 2), yy), (x + L, yy)], col if k == 0 else mix(col, K, 0.4), 0.7)
for i in range(22):
    y = WATER + 4 + i * 3.6; ph = random.uniform(0, 6)
    for x0 in range(-10, 400, 46):
        xa = x0 + (i * 17) % 46; c.line([(xa, y), (xa + random.uniform(8, 22), y)], DEEP if i % 3 else DIM, 0.5)
for bx, by, s in ((70, 556, 1.0), (300, 574, 1.25), (182, 590, 0.9)):   # boats with a lantern each
    c.poly([(bx - 16 * s, by), (bx + 16 * s, by), (bx + 11 * s, by + 5 * s), (bx - 12 * s, by + 5 * s)], B, ICE, 0.9)
    c.line([(bx, by), (bx, by - 20 * s)], ICE, 0.6); c.poly([(bx + 1, by - 19 * s), (bx + 11 * s, by - 3 * s), (bx + 1, by - 3 * s)], R, K, 0.5)
    c.circ(bx - 8 * s, by - 3 * s, 1.6 * s, Y)
    for k in range(4): c.line([(bx - 8 * s - 3 + k, by + 7 * s + k * 3), (bx - 8 * s + 4 - k, by + 7 * s + k * 3)], Y if k < 2 else OR, 0.6)
c.save()

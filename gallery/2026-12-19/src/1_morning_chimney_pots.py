"""Morning: a foggy dawn over the roofs - eight ranks of slates, stacks and several hundred chimney pots."""
import math, random
from common import *
random.seed(1843)
FOG = mix(Y, WH, 0.62); OR = mix(Y, R, 0.5); SLATE = mix(B, K, 0.55); SL2 = mix(B, K, 0.35); BRICK = mix(R, K, 0.4)
DBR = mix(R, K, 0.65); BUFF = mix(Y, WH, 0.4); ICE = mix(B, WH, 0.6); TERRA = mix(mix(Y, R, 0.6), K, 0.12)
c = C(vgrad([(0, Y), (0.16, Y), (0.3, FOG), (1, FOG)]))
# the sun, a pale coin in the murk, and rooks
for r, col in ((46, mix(Y, WH, 0.35)), (38, mix(Y, WH, 0.6)), (30, WH)): c.circ(118, 104, r, col)
for _ in range(14):
    x, y, s = random.uniform(150, 390), random.uniform(20, 120), random.uniform(3, 6)
    c.line([(x - s, y - s * 0.5), (x - s * 0.4, y - s * 0.1), (x, y + s * 0.3), (x + s * 0.4, y - s * 0.2), (x + s, y - s * 0.3)], K, 0.9)
# far skyline: a dome, spires and a comb of distant stacks
far = mix(SLATE, FOG, 0.72)
sk = [(-5, 200)]
x = -5
while x < 405:
    w = random.uniform(8, 22); h = random.uniform(6, 22); sk += [(x, 178 - h), (x + w, 178 - h)]
    if random.random() < 0.6: c.rect(x + w * 0.3, 178 - h - 5, x + w * 0.3 + 2.2, 178 - h, far)
    x += w
c.poly(sk + [(405, 200)], far)
c.poly([(250 + 22 * math.cos(a), 158 - 26 * math.sin(a)) for a in [math.pi * k / 20 for k in range(21)]], far); c.rect(226, 156, 274, 180, far)
c.rect(248.5, 118, 251.5, 134, far); c.circ(250, 117, 2.2, far)
for sx, sh in ((60, 52), (330, 40), (372, 30), (160, 34)): c.poly([(sx - 4, 180), (sx - 4, 180 - sh * 0.5), (sx, 180 - sh), (sx + 4, 180 - sh * 0.5), (sx + 4, 180)], far)
npots = 0; ridges = []; pots = []
def smoke(x, y, sc, col):
    pts = [(x + sc * (2.5 * math.sin(t * 5 + x) + 16 * t * t), y - sc * 34 * t) for t in [k / 16 for k in range(17)]]
    for k, (px, py) in enumerate(pts): c.circ(px, py, sc * (0.9 + 0.33 * k), col)
def pot(x, y, sc, kind):
    """one chimney pot standing on (x, y)"""
    global npots; npots += 1
    h = sc * (5.5 + 1.5 * (kind % 3)); w = sc * 1.5; col = [TERRA, OR, BUFF, TERRA, DBR][kind % 5]
    c.poly([(x - w, y), (x - w * 0.72, y - h), (x + w * 0.72, y - h), (x + w, y)], col, K, 0.25 * sc)
    c.rect(x - w * 0.95, y - h - sc * 0.9, x + w * 0.95, y - h, col, K, 0.25 * sc)
    if sc > 0.8:
        c.line([(x - w * 0.35, y - 1), (x - w * 0.3, y - h)], mix(col, WH, 0.5), 0.3 * sc); c.line([(x - w, y - h * 0.3), (x + w, y - h * 0.3)], K, 0.2 * sc)
        if kind % 4 == 1: c.poly([(x - w * 1.2, y - h - sc * 0.9), (x, y - h - sc * 3.4), (x + w * 1.2, y - h - sc * 0.9)], SLATE, K, 0.25 * sc)   # cowl
    c.line([(x - w * 0.9, y - h - sc * 0.9), (x + w * 0.9, y - h - sc * 0.9)], WH, 0.35 * sc); pots.append((x, y - h - sc * (3.4 if (sc > 0.8 and kind % 4 == 1) else 0.9)))                                                      # frost on the rim
def stack(x, y, sc, n):
    w = sc * (n * 3.6 + 2); h = sc * random.uniform(9, 15)
    c.rect(x, y - h, x + w, y + 2 * sc, BRICK, K, 0.3 * sc)
    for k in range(1, int(h / (1.6 * sc)) + 1):
        yy = y - h + k * 1.6 * sc; c.line([(x, yy), (x + w, yy)], DBR, 0.25 * sc)
        if sc > 0.9:
            for q in range(int(w / (3.2 * sc)) + 1): c.line([(x + q * 3.2 * sc + (k % 2) * 1.6 * sc, yy - 1.6 * sc), (x + q * 3.2 * sc + (k % 2) * 1.6 * sc, yy)], DBR, 0.2 * sc)
    c.rect(x - sc, y - h - 1.6 * sc, x + w + sc, y - h, mix(BRICK, WH, 0.25), K, 0.3 * sc)
    c.line([(x - sc, y - h - 1.6 * sc), (x + w + sc, y - h - 1.6 * sc)], WH, 0.4 * sc)
    for k in range(n): pot(x + sc * (2.8 + k * 3.6), y - h - 1.6 * sc, sc, random.randrange(20))
    return (x + sc * (2.8 + random.randrange(n) * 3.6), y - h - 9 * sc)
def rank(yb, sc, last=False):
    """one terrace of roofs seen from across the street"""
    x = -random.uniform(5, 40) * sc; smokes = []
    while x < 404:
        w = random.uniform(30, 52) * sc; rh = random.uniform(23, 31) * sc; top = yb - rh
        c.rect(x, yb, x + w, yb + 90 * sc, BRICK)                                   # wall below the eaves
        for k in range(1, 30): c.line([(x, yb + k * 2.4 * sc), (x + w, yb + k * 2.4 * sc)], DBR, 0.25 * sc)
        for q in range(int(w / (11 * sc))):                                         # top-floor windows under the eaves
            wx = x + (q + 0.5) * w / int(w / (11 * sc)) - 2.5 * sc
            c.rect(wx, yb + 3 * sc, wx + 5 * sc, yb + 11 * sc, Y if random.random() < 0.4 else K, WH, 0.3 * sc); c.line([(wx, yb + 7 * sc), (wx + 5 * sc, yb + 7 * sc)], WH if sc > 0.9 else K, 0.25 * sc)
        if random.random() < 0.22:                                                  # a gable end turned to us
            c.poly([(x, yb), (x + w / 2, top - 6 * sc), (x + w, yb)], BRICK, K, 0.3 * sc)
            c.line([(x, yb), (x + w / 2, top - 6 * sc), (x + w, yb)], WH, 0.6 * sc)
            c.rect(x + w * 0.42, yb - rh * 0.6, x + w * 0.58, yb - rh * 0.2, Y if random.random() < 0.5 else K, K, 0.3 * sc)
        else:
            sl = SLATE if random.random() < 0.7 else SL2
            c.poly([(x, yb), (x + 1.5 * sc, top), (x + w - 1.5 * sc, top), (x + w, yb)], sl, K, 0.3 * sc)
            nr = max(3, int(rh / (2.6 * sc)))
            for k in range(1, nr):                                                  # courses of slates
                yy = top + k * rh / nr; c.line([(x + 1, yy), (x + w - 1, yy)], K, 0.25 * sc)
                for q in range(int(w / (2.8 * sc))):
                    if (q + k) % 2 == 0 and sc > 0.6: c.line([(x + q * 2.8 * sc + 2, yy - rh / nr), (x + q * 2.8 * sc + 2, yy)], mix(sl, WH, 0.35), 0.2 * sc)
            c.line([(x + 1.5 * sc, top), (x + w - 1.5 * sc, top)], WH, 0.7 * sc)   # frost along the ridge
            ridges.append((x, x + w, top))
            if random.random() < 0.4 and sc > 0.5:                                  # dormer, sometimes lit
                dx = x + w * random.uniform(0.3, 0.6); dw = 7 * sc
                c.rect(dx, yb - rh * 0.62, dx + dw, yb - rh * 0.12, BRICK, K, 0.3 * sc); c.poly([(dx - sc, yb - rh * 0.62), (dx + dw / 2, yb - rh * 0.95), (dx + dw + sc, yb - rh * 0.62)], sl, K, 0.3 * sc)
                c.rect(dx + sc, yb - rh * 0.55, dx + dw - sc, yb - rh * 0.18, Y if random.random() < 0.55 else K); c.line([(dx + dw / 2, yb - rh * 0.55), (dx + dw / 2, yb - rh * 0.18)], K, 0.25 * sc)
        c.line([(x, yb), (x + w, yb)], K, 0.5 * sc)                                 # gutter
        sx, sy = stack(x + w - random.uniform(4, 9) * sc, top + 3 * sc, sc, random.choice([2, 3, 3, 4, 5, 6]))
        if random.random() < 0.55: smokes.append((sx, sy))
        x += w
    return smokes
ranks = [(206, 0.36), (232, 0.46), (262, 0.58), (300, 0.74), (346, 0.94), (404, 1.2), (472, 1.5), (566, 2.0)]
for i, (yb, sc) in enumerate(ranks):
    sm = rank(yb, sc)
    for sx, sy in sm: smoke(sx, sy, sc, WH if i > 4 else FOG)
    if i == 6:                                                                     # sweep's brush out of one pot, cat on a ridge
        bx, by = 96, 388
        c.line([(bx, by + 14), (bx, by - 8)], K, 1.0)
        for a in range(12): c.line([(bx, by - 8), (bx + 7 * math.cos(a * 0.524), by - 8 + 7 * math.sin(a * 0.524))], K, 0.6)
    if i < 7: c.fog(FOG, yb - 40 * sc, yb + 30 * sc, 0.0, [0.74, 0.66, 0.58, 0.5, 0.42, 0.33, 0.24][i])
# a robin on one of the nearest pots, and the cat on the ridge that has seen it
near = [p for p in pots[-40:] if 40 < p[0] < 170 and p[1] > 440]
rx, ry = max(near, key=lambda p: p[1]) if near else (90, 500)
c.robin(rx, ry, 14, K)
rd = [r for r in ridges[-12:] if r[2] > 480 and r[0] < 300 < r[1] - 30] or [(260, 340, 520)]
cx, cy = max(rd[0][0] + 30, 250), rd[0][2]
c.ell(cx, cy - 7, 12, 7, 0, K); c.circ(cx - 12, cy - 14, 5.5, K); c.poly([(cx - 17, cy - 17), (cx - 16, cy - 24), (cx - 12, cy - 19)], K); c.poly([(cx - 11, cy - 19), (cx - 8, cy - 24), (cx - 7, cy - 17)], K)
c.line([(cx + 11, cy - 5), (cx + 20, cy - 2), (cx + 25, cy - 9)], K, 2.0); c.circ(cx - 14, cy - 14.5, 0.9, Y); c.circ(cx - 10, cy - 14.5, 0.9, Y)
print("pots:", npots)
c.save()

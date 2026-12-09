"""Midday: the Christmas market seen straight down from the chimney pots - awnings, hats, geese and long noon shadows."""
import math, random
from common import *
random.seed(1219)
OR = mix(Y, R, 0.5); ICE = mix(B, WH, 0.72); SH = mix(B, WH, 0.45); SLATE = mix(B, K, 0.5); BRICK = mix(R, K, 0.4); BROWN = mix(mix(R, Y, 0.4), K, 0.55)
BUFF = mix(Y, WH, 0.5); DG = mix(G, K, 0.4); PINK = mix(R, WH, 0.5); GREY = mix(K, WH, 0.6); DR = mix(R, K, 0.35)
c = C(WH)
SDX, SDY = 0.55, -0.85                                              # winter noon: every shadow falls up and to the right
# trodden snow: setts showing through where the crowd has walked, two cart ruts, footprints
for _ in range(5200):
    x, y = random.uniform(40, 360), random.uniform(0, 600)
    d = abs(x - 200 - 30 * math.sin(y * 0.012))
    if random.random() < 1.0 - d / 170:
        c.ell(x, y, 2.6, 1.7, 0, random.choice([GREY, GREY, ICE, SH, BUFF]), None)
for off in (-9, 9):
    c.line([(200 + off + 30 * math.sin(y * 0.012), y) for y in range(-5, 606, 6)], SH, 1.6)
    c.line([(201.5 + off + 30 * math.sin(y * 0.012), y) for y in range(-5, 606, 6)], GREY, 0.6)
def prints(x, y, ang, n):
    for k in range(n):
        s = 1 if k % 2 else -1
        px = x + k * 4.5 * math.cos(ang) - s * 1.6 * math.sin(ang); py = y + k * 4.5 * math.sin(ang) + s * 1.6 * math.cos(ang)
        c.ell(px, py, 1.5, 0.8, ang, SH)
for _ in range(46): prints(random.uniform(50, 350), random.uniform(0, 600), random.uniform(0, 6.3), random.randint(5, 14))
# roofs down both edges: slates, ridge, stacks with round pots, smoke
def roofs(x0, x1, ridge):
    y = -10
    while y < 610:
        h = random.uniform(44, 70)
        c.rect(x0, y, x1, y + h, SLATE, K, 0.6)
        for k in range(1, int(abs(x1 - x0) / 3.2)): c.line([(min(x0, x1) + k * 3.2, y), (min(x0, x1) + k * 3.2, y + h)], K if k % 2 else mix(B, K, 0.3), 0.35)
        c.line([(ridge, y), (ridge, y + h)], WH, 1.3)
        gx = x1; c.line([(gx, y), (gx, y + h)], WH, 2.2)                                           # snow lying in the gutter
        sx = ridge - 4; c.rect(sx + 6 * SDX, y + h - 16 + 6 * SDY, sx + 9 + 6 * SDX, y + h - 2 + 6 * SDY, K)
        c.rect(sx, y + h - 16, sx + 9, y + h - 2, BRICK, K, 0.5)
        for k in range(3):
            c.circ(sx + 4.5, y + h - 13.5 + k * 4.5, 2.0, OR, K, 0.4); c.circ(sx + 4.5, y + h - 13.5 + k * 4.5, 0.9, K)
        for k in range(7): c.circ(sx + 6 + k * 3.2 * SDX * 2, y + h - 12 + k * 3.2 * SDY, 1.6 + k * 0.5, WH if k % 2 else ICE)
        y += h
roofs(0, 36, 14); roofs(400, 364, 386)
def shadow(x, y, r, L=1.0): c.ell(x + SDX * r * 1.5 * L, y + SDY * r * 1.5 * L, r * 0.95, r * 1.9 * L, math.atan2(SDY, SDX) + math.pi / 2, SH)
# ---- stalls
def goods(x, y, w, h, kind):
    c.rect(x, y, x + w, y + h, BROWN, K, 0.5)
    if kind == "apples":
        for a in range(int(w / 4.6)):
            for b in range(int(h / 4.6)): c.circ(x + 2.8 + a * 4.6, y + 2.8 + b * 4.6, 1.9, [R, R, G, Y, OR][(a * 3 + b * 5 + a // 4) % 5], K, 0.3)
    elif kind == "geese":
        for a in range(int(w / 11)):
            gx = x + 6 + a * 11
            for gy in (y + h * 0.3, y + h * 0.72): c.ell(gx, gy, 4.2, 2.4, 1.2, WH, K, 0.4); c.line([(gx - 1, gy + 2), (gx - 3, gy + 5)], WH, 1.0); c.circ(gx - 3.2, gy + 5.4, 0.9, OR)
    elif kind == "fish":
        for a in range(int(w / 6)):
            fx = x + 3.5 + a * 6; c.ell(fx, y + h / 2, 1.9, h * 0.38, 0, ICE if a % 2 else SH, K, 0.3); c.poly([(fx, y + h * 0.84), (fx - 2, y + h - 1), (fx + 2, y + h - 1)], K)
    elif kind == "cabbages":
        for a in range(int(w / 8)):
            for b in range(int(h / 8)):
                cx, cy = x + 4.4 + a * 8, y + 4.4 + b * 8
                c.circ(cx, cy, 3.6, G if (a + b) % 3 else mix(R, B, 0.4), K, 0.3); c.circ(cx, cy, 2.0, mix(G, Y, 0.5)); c.circ(cx, cy, 0.7, WH)
    elif kind == "wreaths":
        for a in range(int(w / 11)):
            cx = x + 6 + a * 11
            for cy in (y + h * 0.3, y + h * 0.74): c.circ(cx, cy, 4.2, DG, K, 0.3); c.circ(cx, cy, 2.0, BROWN); [c.circ(cx + 3.1 * math.cos(q * 1.57), cy + 3.1 * math.sin(q * 1.57), 0.8, R) for q in range(4)]
    elif kind == "loaves":
        for a in range(int(w / 7.5)):
            for b in range(int(h / 6)): c.ell(x + 4 + a * 7.5, y + 3.3 + b * 6, 3.1, 2.1, 0.2, mix(OR, K, 0.15), K, 0.3); c.line([(x + 2.8 + a * 7.5, y + 3.3 + b * 6), (x + 5.2 + a * 7.5, y + 3.3 + b * 6)], BUFF, 0.5)
    else:                                                            # puddings, each with its sprig
        for a in range(int(w / 9)):
            for b in range(int(h / 9)):
                cx, cy = x + 5 + a * 9, y + 5 + b * 9
                c.circ(cx, cy, 3.6, K); c.circ(cx - 0.5, cy - 0.5, 2.0, WH); c.circ(cx, cy, 0.9, R); c.line([(cx, cy), (cx + 2, cy - 2)], G, 0.8)
def stall(x, y, w, h, ang, col, kind):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    c.poly([(px + 11 * SDX, py + 11 * SDY) for px, py in (P(0, 0), P(w, 0), P(w, h), P(0, h))], SH)
    goods(x - 2, y + h - 3, w + 4, 22, kind)                                                      # the board, half under the awning
    n = int(w / 6.5)
    for k in range(n):
        u0, u1 = w * k / n, w * (k + 1) / n
        c.poly([P(u0, 0), P(u1, 0), P(u1, h), P(u0, h)], col if k % 2 == 0 else WH)
    c.poly([P(0, 0), P(w, 0), P(w, h), P(0, h)], None, K, 0.7)
    c.line([P(0, h * 0.42), P(w, h * 0.42)], K, 0.5)                                              # ridge pole
    for k in range(n): c.poly([P(w * k / n, h), P(w * (k + 0.5) / n, h + 2.6), P(w * (k + 1) / n, h)], col if k % 2 == 0 else WH, K, 0.3)
    for u, v in ((0, 0), (w, 0), (0, h), (w, h)): c.circ(*P(u, v), 1.2, K)
    for k in range(n): c.line([P(w * (k + 0.5) / n, 2), P(w * (k + 0.5) / n, h * 0.4)], K, 0.3)
KINDS = ["apples", "geese", "fish", "cabbages", "wreaths", "loaves", "puddings"]
AWN = [R, R, G, R, B, R, Y, R, G, R]
stalls = []
for i, yy in enumerate(range(22, 590, 96)):
    for sgn in (0, 1):
        w = random.uniform(84, 98); h = random.uniform(36, 42)
        x = (46 + random.uniform(0, 8)) if sgn == 0 else (354 - w - random.uniform(0, 8)); y = yy + sgn * 44 - 14 + random.uniform(-4, 4)
        stall(x, y, w, h, random.uniform(-0.05, 0.05), AWN[(i * 2 + sgn) % 10], KINDS[(i * 2 + sgn * 3) % 7]); stalls.append((x, y, w, h))
# fir trees for sale, a chestnut brazier, a horse and cart coming up the ruts
for k in range(5):
    tx, ty = 150 + k * 13 + (k % 2) * 4, 300 + (k % 2) * 12; shadow(tx, ty, 5)
    for q in range(3):
        r = 7.5 - q * 2.2
        c.poly([(tx + (r if j % 2 == 0 else r * 0.5) * math.cos(j * math.pi / 7 + q), ty + (r if j % 2 == 0 else r * 0.5) * math.sin(j * math.pi / 7 + q)) for j in range(14)], [DG, G, mix(G, Y, 0.4)][q], K if q == 0 else None, 0.3)
bx, by = 236, 196; shadow(bx, by, 6); c.circ(bx, by, 6.5, K); c.circ(bx, by, 4.6, R); c.circ(bx, by, 2.8, OR); c.circ(bx, by, 1.2, Y)
for k in range(8): c.circ(bx + 9 * math.cos(k * 0.785), by + 9 * math.sin(k * 0.785), 1.2, BROWN, K, 0.3)
hx, hy = 222, 498
c.poly([(hx - 14 + 14 * SDX, hy + 14 + 14 * SDY), (hx + 14 + 14 * SDX, hy + 14 + 14 * SDY), (hx + 14 + 14 * SDX, hy + 60 + 14 * SDY), (hx - 14 + 14 * SDX, hy + 60 + 14 * SDY)], SH)
c.ell(hx + 8 * SDX, hy - 14 + 8 * SDY, 6.5, 17, 0, SH)
c.line([(hx - 7, hy), (hx - 9, hy + 16)], K, 0.9); c.line([(hx + 7, hy), (hx + 9, hy + 16)], K, 0.9)
c.ell(hx, hy - 14, 6.2, 16, 0, BROWN, K, 0.6); c.ell(hx, hy - 34, 3.2, 7.5, 0, BROWN, K, 0.5); c.line([(hx, hy - 28), (hx, hy - 6)], K, 1.4); c.poly([(hx - 2, hy - 40), (hx, hy - 43), (hx + 2, hy - 40)], WH)
c.rect(hx - 13, hy + 16, hx + 13, hy + 60, mix(OR, K, 0.2), K, 0.7)
for k in range(1, 6): c.line([(hx - 13, hy + 16 + k * 7.3), (hx + 13, hy + 16 + k * 7.3)], K, 0.4)
for dx, dy in ((-6, 28), (6, 28), (-6, 41), (6, 41), (0, 53)): c.circ(hx + dx, hy + dy, 5.2, BROWN, K, 0.5); c.circ(hx + dx, hy + dy, 3.2, None, K, 0.4); c.circ(hx + dx, hy + dy, 0.8, K)
for s in (-1, 1): c.rect(hx + s * 14.5 - 1.5, hy + 22, hx + s * 14.5 + 1.5, hy + 40, K)
# ---- the crowd, from above: shadow, shoulders, hat
def figure(x, y, kind):
    ang = random.uniform(0, 6.3); coat = random.choice([K, K, BROWN, SLATE, DG, DR, mix(R, B, 0.5), B]); F = 1.7
    ca, sa = math.cos(ang), math.sin(ang)
    shadow(x, y, 3.4 * F, 1.0)
    if kind == "woman":
        c.circ(x, y, 5.6 * F, coat, K, 0.5)                                                       # wide skirt
        for k in range(10): c.line([(x, y), (x + 5.4 * F * math.cos(k * 0.628 + ang), y + 5.4 * F * math.sin(k * 0.628 + ang))], K if coat != K else GREY, 0.35)
        c.ell(x, y, 4.4 * F, 2.6 * F, ang, random.choice([R, PINK, BUFF, WH, G]), K, 0.4)         # shawl
        c.circ(x, y, 2.5 * F, random.choice([BUFF, WH, Y, PINK]), K, 0.5); c.line([(x, y), (x - 4 * F * sa, y + 4 * F * ca)], R, 1.1)
        if random.random() < 0.6:
            bxx, byy = x + 7 * F * ca, y + 7 * F * sa; c.circ(bxx, byy, 2.6 * F, BUFF, K, 0.5)
            for q in (-1, 0, 1): c.line([(bxx - 3.5, byy + q * 2.2), (bxx + 3.5, byy + q * 2.2)], BROWN, 0.5)
            c.circ(bxx - 1, byy - 1, 1.3, R); c.circ(bxx + 1.5, byy + 1, 1.3, G)
    elif kind == "man":
        c.ell(x, y, 5.2 * F, 2.9 * F, ang, coat, K if coat != K else GREY, 0.5)
        c.circ(x, y, 3.4 * F, K, GREY, 0.4); c.circ(x, y, 2.1 * F, None, GREY, 0.6); c.circ(x - 0.8, y - 0.8, 0.8, WH)   # brim and crown of a top hat
        if random.random() < 0.4: c.line([(x + 5 * F * ca, y + 5 * F * sa), (x + 5 * F * ca - 6 * F * sa, y + 5 * F * sa + 6 * F * ca)], R, 1.6)
    else:
        c.ell(x, y, 3.3 * F, 2.1 * F, ang, coat, K, 0.4); c.circ(x, y, 2.1 * F, random.choice([R, G, BROWN, B]), K, 0.4); c.line([(x, y), (x + 5 * F * math.cos(ang + 2), y + 5 * F * math.sin(ang + 2))], random.choice([R, Y, WH]), 1.2)
n = 0
while n < 80:
    x, y = random.uniform(50, 350), random.uniform(6, 594)
    if any(sx - 10 < x < sx + sw + 10 and sy - 9 < y < sy + sh + 28 for sx, sy, sw, sh in stalls): continue
    if abs(x - hx) < 24 and hy - 50 < y < hy + 70: continue
    figure(x, y, random.choice(["woman", "man", "man", "child", "woman"])); n += 1
# a dog, and the robin on the snow with its own small trail
c.ell(130, 250, 5, 2.4, 0.5, BROWN, K, 0.4); c.circ(134.5, 252.5, 2, BROWN, K, 0.4); c.line([(126, 248), (122, 245)], BROWN, 1.0)
for k in range(9): c.line([(262 + k * 3.6, 322 - k * 2 - 1), (262 + k * 3.6 + 1.3, 322 - k * 2 + 0.5)], K, 0.45)
c.ell(298, 300, 4.6, 3.2, -0.5, BROWN, K, 0.4); c.poly([(294, 302), (288, 306), (290, 302)], BROWN, K, 0.3); c.circ(301, 298.4, 2.3, R); c.poly([(303, 297), (306, 295.4), (303.5, 295.6)], K); c.circ(301.5, 297, 0.5, K)
c.save()

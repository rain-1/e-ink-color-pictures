"""Night: every whole number to 9000 wound on one spiral, the primes lit — over a Kumbakonam street and a boy with a slate."""
import math, random
from common import *
random.seed(139)
OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.45); DEEP = mix(B, K, 0.75)
c = C(vgrad([(0, K), (0.38, K), (0.62, mix(B, K, 0.78)), (0.79, mix(B, K, 0.5)), (1, mix(B, K, 0.5))]))
N = 6400; SC = 4.5; CX, CY = 214, 214
sieve = bytearray([1]) * (N + 3); sieve[0] = sieve[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
def pos(n):
    r = SC * math.sqrt(n); a = 2 * math.pi * math.sqrt(n)
    return CX + r * math.cos(a), CY - r * math.sin(a)
# the thread itself, faint, for the first few turns
c.line([pos(n / 8) for n in range(8, 8 * 400)], DEEP, 0.7)
for n in range(1, N + 1):
    x, y = pos(n)
    if not (-3 < x < 403 and -3 < y < 470): continue
    if sieve[n]:
        twin = sieve[n - 2] or sieve[n + 2]
        col = (WH if n % 4 == 1 else Y) if twin else (ICE if n % 4 == 1 else mix(Y, OR, 0.5))
        r = 1.9 if twin else 1.4
        if n < 60: r = 2.3
        c.circ(x, y, r, col)
        if twin and n % 7 == 3: c.line([(x - 4.6, y), (x + 4.6, y)], col, 0.5); c.line([(x, y - 4.6), (x, y + 4.6)], col, 0.5)
    else:
        sq = int(round(n ** 0.5)) ** 2 == n
        if sq: c.circ(x, y, 1.1, R)                              # perfect squares fall on one ray
        else: c.circ(x, y, 0.55 if n % 2 else 0.4, B if n % 2 else DIM)
# label a few, in the manner of a star atlas
def tag(n, t, dx, dy, col=ICE):
    x, y = pos(n); c.line([(x + dx * 0.25, y + dy * 0.25), (x + dx * 0.8, y + dy * 0.8)], col, 0.4)
    c.text(x + dx, y + dy, t, 9.5, col, font="DejaVuSans.ttf", anchor="lm" if dx > 0 else "rm")
x0, y0 = pos(1); c.circ(x0, y0, 2.4, WH)
tag(41, "41", 13, -9); tag(163, "163", -14, -8); tag(2, "2", 10, 9)
x7, y7 = pos(1729)
c.circ(x7, y7, 5.5, None, R, 0.9); c.circ(x7, y7, 1.5, R); c.line([(x7 + 5, y7 - 3), (x7 + 15, y7 - 10)], R, 0.6)
c.text(x7 + 17, y7 - 12, "1729", 10.5, R, font="DejaVuSans-Bold.ttf", anchor="lm")

# ---- the street below
HZ = 470
for i in range(12): c.line([(0, HZ - 10 + i * 2), (400, HZ - 10 + i * 2)], mix(B, K, 0.5 - i * 0.025), 2.2)     # low glow of the town
# far: the temple tower and palms against the glow
tx = 318
for t in range(8):
    w = 30 - t * 2.9; yb = HZ - t * 12
    c.poly([(tx - w, yb), (tx + w, yb), (tx + w - 2.4, yb - 12), (tx - w + 2.4, yb - 12)], K, DIM, 0.5)
    for k in range(int(w / 3.2)): c.circ(tx - w + 4 + k * 6.4, yb - 5, 0.55, OR if (k + t) % 3 == 0 else DIM)
c.poly([(tx - 9, HZ - 96), (tx - 11, HZ - 102), (tx, HZ - 108), (tx + 11, HZ - 102), (tx + 9, HZ - 96)], K, DIM, 0.5); c.circ(tx, HZ - 110, 1.3, Y)
def palm(x, base, h, lean, fr):
    pts = [(x + lean * t * t, base - h * t) for t in [i / 14 for i in range(15)]]
    c.taper(pts, 3.2, 1.6, K); c.line([(p[0] - 1.2, p[1]) for p in pts], DIM, 0.4)
    px, py = pts[-1]
    for k in range(11):
        a = -math.pi * k / 10 + random.uniform(-.1, .1)
        rib = [(px + fr * t * math.cos(a), py + fr * t * math.sin(a) * 0.8 + fr * 0.55 * t * t) for t in [i / 8 for i in range(9)]]
        c.line(rib, K, 1.5); c.line(rib, DIM, 0.45)
        for (qx, qy) in rib[2:]: c.line([(qx - 1.5, qy + 5), (qx, qy), (qx + 1.5, qy + 5)], DIM, 0.35)
palm(30, HZ + 20, 150, 22, 40); palm(388, HZ + 30, 120, -16, 34); palm(232, HZ + 10, 84, 8, 26)
# the row of houses: tiled roofs in dim blue line, one lit pial
def house(x0, x1, eave, ridge, lit=False):
    c.poly([(x0 - 6, eave), (x0 + 10, ridge), (x1 - 10, ridge), (x1 + 6, eave)], DEEP, ICE, 0.6)
    rows = int((eave - ridge) / 4)
    for r in range(rows):
        yy = ridge + (r + 0.5) * (eave - ridge) / rows; f = (yy - ridge) / (eave - ridge)
        xa, xb = x0 + 10 - 16 * f, x1 - 10 + 16 * f; n = int((xb - xa) / 5)
        for k in range(n):
            xx = xa + k * (xb - xa) / n
            c.line([(xx, yy + 1.5), (xx + 1.2, yy - 1), (xx + 3.6, yy - 1), (xx + 4.8, yy + 1.5)], ICE if (k + r) % 2 else B, 0.55)
    c.poly([(x0, eave), (x1, eave), (x1, 600), (x0, 600)], K, B, 0.6)
    for xx in range(int(x0) + 8, int(x1) - 4, 22):                # verandah posts
        c.line([(xx, eave), (xx, eave + 60)], DIM, 1.2); c.line([(xx - 3, eave + 3), (xx + 3, eave + 3)], DIM, 0.8)
house(-20, 120, 520, 486); house(270, 420, 530, 494)
house(104, 286, 508, 468, True)
# the pial: a raised porch, an oil lamp in the wall niche, the boy with his slate, his mother's kolam on the step
px, py = 196, 560
c.poly([(112, 508), (280, 508), (280, 572), (112, 572)], mix(OR, K, 0.5))
for r, col in ((50, mix(OR, K, 0.25)), (36, OR), (22, mix(Y, OR, 0.4)), (11, Y)): c.ell(px, py - 30, r * 1.3, r * 0.75, 0, col)
c.poly([(112, 572), (280, 572), (280, 600), (112, 600)], mix(OR, K, 0.55), K, 0.6); c.line([(112, 584), (280, 584)], K, 0.6)
for xx in (126, 148, 262): c.line([(xx, 508), (xx, 572)], K, 2.4); c.line([(xx - 1, 508), (xx - 1, 572)], OR, 0.5)
c.poly([(222, 518), (252, 518), (252, 572), (222, 572)], K, OR, 0.6); c.line([(237, 518), (237, 572)], OR, 0.4)       # door
c.poly([(186, 520), (206, 520), (206, 540), (196, 532), (186, 540)], K); c.poly([(189, 523), (203, 523), (203, 538), (189, 538)], mix(OR, K, 0.3))
c.poly([(192, 538), (200, 538), (198, 534), (194, 534)], BR); c.poly([(194.5, 534), (196, 526), (197.5, 534)], Y); c.circ(196, 533, 1.6, WH)
# boy, cross-legged, bent over the slate
bx, by = 160, 572
c.poly([(bx - 15, by), (bx + 17, by), (bx + 12, by - 7), (bx - 10, by - 8)], WH, K, 0.5)                 # veshti, folded legs
c.poly([(bx - 8, by - 7), (bx + 5, by - 7), (bx + 8, by - 24), (bx - 3, by - 27)], BR, K, 0.5)           # back
c.circ(bx + 7, by - 30, 5.6, BR, K, 0.5); c.poly([(bx + 1.5, by - 32), (bx + 7, by - 37), (bx + 12, by - 34), (bx + 6, by - 33)], K)
c.circ(bx - 0.5, by - 33.5, 2.2, K)                                                                       # kudumi
c.poly([(bx + 10, by - 16), (bx + 30, by - 20), (bx + 32, by - 4), (bx + 12, by)], K, WH, 0.7)            # slate
for k, t in enumerate(("1³+12³", "9³+10³")): c.rtext(bx + 13, by - 13 + k * 6.5, t, 5.4, WH, 10, font="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
c.line([(bx + 6, by - 20), (bx + 14, by - 12), (bx + 20, by - 11)], BR, 2.0)                               # arm
# kolam on the street before the step
for i in range(-3, 4):
    for j in range(-1, 2):
        if abs(i) + abs(j) > 3: continue
        x, y = 196 + i * 11, 592 + j * 4.5
        c.poly([(x - 5.5, y), (x, y - 2.2), (x + 5.5, y), (x, y + 2.2)], None, WH, 0.5); c.circ(x, y, 0.6, Y)
# other windows, a cat on a ridge, washing line
for (x, y) in ((40, 540), (64, 540), (330, 548), (372, 548)): c.poly([(x, y), (x + 9, y), (x + 9, y + 12), (x, y + 12)], mix(OR, K, 0.35), K, 0.5); c.line([(x + 4.5, y), (x + 4.5, y + 12)], K, 0.5)
kx, ky = 70, 486
c.ell(kx, ky - 5, 8, 4.5, 0, K, ICE, 0.5); c.circ(kx + 8, ky - 10, 3.6, K, ICE, 0.5); c.poly([(kx + 5.5, ky - 12), (kx + 6, ky - 16), (kx + 8, ky - 13), (kx + 10, ky - 16), (kx + 10.5, ky - 12)], K, ICE, 0.4)
c.line([(kx - 8, ky - 4), (kx - 14, ky - 8), (kx - 13, ky - 14)], ICE, 0.9); c.circ(kx + 7, ky - 10.5, 0.6, Y); c.circ(kx + 9.6, ky - 10.5, 0.6, Y)
c.save()

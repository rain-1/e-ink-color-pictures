"""Night: the tower lit over a city of windows — river, bridge, mansards, one attic still at work."""
import math, random
from common import *
random.seed(1889)
ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.45); DEEP = mix(B, K, 0.75); OR = mix(Y, R, 0.45); GOLD = mix(Y, R, 0.18); BR = mix(R, K, 0.6)
c = C(vgrad([(0, K), (0.3, K), (0.6, mix(B, K, 0.7)), (0.72, mix(B, K, 0.42)), (0.73, K), (1, K)]))
# stars, a thin moon
for _ in range(480):
    c.circ(random.uniform(0, 400), random.uniform(0, 400), random.choice([0.3, 0.4, 0.4, 0.6, 0.9]), random.choice([WH, WH, ICE, B, DIM]))
c.circ(64, 74, 19, WH); c.circ(72, 69, 17.5, K)
for i in range(7): c.circ(64 + 30 * math.cos(2.2 + i * 0.5), 74 + 30 * math.sin(2.2 + i * 0.5), 0.5, DIM)
# two beams from the lantern
TX, TBY, TK = 236, 452, 1.34
top = (TX, TBY - 290 * TK)
for ang, L, wd in ((-2.98, 300, 0.11), (-0.3, 240, 0.1)):
    for i in range(46):
        a = ang + wd * (i / 45 - 0.5) * 2
        for j in range(0, int(L), 5):
            if random.random() < 0.8 * (1 - j / L): c.circ(top[0] + j * math.cos(a), top[1] + j * math.sin(a), 0.5, WH if j < L * 0.25 else (ICE if j < L * 0.6 else B))
# the tower: a dull ember pass, then gold lattice with white rivets of light
c.tower(TX, TBY, TK, mix(R, K, 0.3), 2.2, deck=mix(R, K, 0.3))
c.tower(TX, TBY, TK, GOLD, 0.8, node=WH, deck=OR)
for z0 in (57, 115, 276):                                  # lamps along each gallery
    n = int(tw(z0) * 0.8) + 3
    for i in range(n + 1): c.circ(TX + (-tw(z0) - 4 + (tw(z0) + 4) * 2 * i / n) * TK, TBY - (z0 + 6.5) * TK, 0.9, WH)
c.circ(top[0], top[1] - 6, 3.2, WH); c.circ(top[0], top[1] - 6, 1.6, Y)
for a in range(12): c.line([(top[0] + 5 * math.cos(a * 0.5236), top[1] - 6 + 5 * math.sin(a * 0.5236)), (top[0] + 9 * math.cos(a * 0.5236), top[1] - 6 + 9 * math.sin(a * 0.5236))], Y, 0.5)
c.balloon(132, 236, 8, R, ICE, WH)
# far skyline with domes and spires
def win(x, y, w, h, p=0.4, cols=(Y, Y, OR, GOLD, WH)):
    if random.random() < p: c.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], random.choice(cols))
    else: c.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], DEEP if random.random() < 0.6 else K, None)
x = -6
while x < 400:
    w = random.uniform(14, 34); h = random.uniform(20, 46); y0 = 432
    c.poly([(x, y0), (x, y0 - h), (x + w * 0.12, y0 - h - 5), (x + w * 0.88, y0 - h - 5), (x + w, y0 - h), (x + w, y0)], DEEP, DIM, 0.5)
    for r in range(int(h / 5.5)):
        for q in range(int((w - 3) / 4)): win(x + 2.2 + q * 4, y0 - h + 2 + r * 5.5, 1.7, 2.8, 0.3)
    for q in range(int(w / 9)): c.poly([(x + 3 + q * 9, y0 - h - 5), (x + 3 + q * 9, y0 - h - 10), (x + 6 + q * 9, y0 - h - 10), (x + 6 + q * 9, y0 - h - 5)], DEEP, DIM, 0.4)
    x += w + random.choice([0, 0, 1.5])
for dx, r in ((62, 17), (346, 13)):
    c.poly([(dx - r, 400)] + [(dx + r * math.cos(a), 400 - r * 1.25 * math.sin(a)) for a in [math.pi - i * math.pi / 16 for i in range(17)]], DEEP, ICE, 0.6)
    for u in (-0.6, -0.2, 0.2, 0.6): c.line([(dx + r * u, 400), (dx + r * u * 0.3, 400 - r * 1.2)], DIM, 0.5)
    c.line([(dx, 400 - r * 1.25), (dx, 400 - r * 1.25 - 12)], ICE, 0.9); c.circ(dx, 400 - r * 1.25 - 3, 2, Y)
    c.poly([(dx - r - 3, 400), (dx + r + 3, 400), (dx + r + 3, 432), (dx - r - 3, 432)], DEEP, DIM, 0.5)
    for q in range(-2, 3): win(dx + q * r * 0.42 - 1.2, 406, 2.4, 6, 0.6)
# the river and a bridge of five arches, every lamp doubled in the water
RY0, RY1 = 432, 482
c.poly([(0, RY0), (400, RY0), (400, RY1), (0, RY1)], K); c.line([(0, RY0), (400, RY0)], DIM, 0.8)
BRY = 448
c.poly([(0, BRY - 7), (400, BRY - 7), (400, BRY + 8), (0, BRY + 8)], DEEP)
for i in range(6):
    x0 = -30 + i * 80
    c.poly([(x0 + 8 + 64 * j / 20, BRY + 8 - 12 * math.sin(math.pi * j / 20)) for j in range(21)], K, DIM, 0.5)
    c.poly([(x0 - 2, BRY - 9), (x0 + 10, BRY - 9), (x0 + 12, BRY + 12), (x0 - 4, BRY + 12)], DEEP, ICE, 0.5)
    for lx in (x0 + 4, x0 + 30, x0 + 56):
        c.line([(lx, BRY - 7), (lx, BRY - 15)], ICE, 0.6); c.circ(lx, BRY - 16.5, 1.7, Y); c.circ(lx, BRY - 16.5, 0.8, WH)
        for j in range(9): c.line([(lx - 2.2 + random.uniform(-1.5, 1.5), BRY + 12 + j * 2.6), (lx + 2.2 + random.uniform(-1.5, 1.5), BRY + 12 + j * 2.6)], Y if j % 3 else OR, 0.7)
c.line([(0, BRY - 7), (400, BRY - 7)], ICE, 0.7)
for _ in range(160):
    y = random.uniform(RY0 + 2, RY1); x = random.uniform(0, 400); c.line([(x, y), (x + random.uniform(3, 12), y)], random.choice([DIM, B, DIM, GOLD]), 0.5)
bx, by = 300, 472                                           # a barge with a lantern
c.poly([(bx - 26, by), (bx + 24, by), (bx + 19, by + 5), (bx - 22, by + 5)], DEEP, ICE, 0.5); c.poly([(bx - 6, by), (bx - 6, by - 6), (bx + 8, by - 6), (bx + 8, by)], DEEP, ICE, 0.5); c.circ(bx + 1, by - 3, 1.6, Y); c.circ(bx - 24, by - 3, 1.2, R)
# the near quarter: mansard blocks, window by window
def block(x, y0, w, h, ww=4.2, wh=6.4):
    c.poly([(x, 602), (x, y0), (x + w, y0), (x + w, 602)], K, DIM, 0.6)
    mh = 15
    c.poly([(x - 1, y0), (x + 3, y0 - mh), (x + w - 3, y0 - mh), (x + w + 1, y0)], DEEP, ICE, 0.6)           # mansard
    for u in range(int(x), int(x + w), 3): c.line([(u, y0 - 1), (u + 0.8, y0 - mh + 1)], DIM, 0.4)
    n = max(2, int(w / 11))
    for q in range(n):
        wx = x + (q + 0.5) * w / n
        c.poly([(wx - 3.4, y0 - 2), (wx - 3.4, y0 - 10), (wx, y0 - 13), (wx + 3.4, y0 - 10), (wx + 3.4, y0 - 2)], K, ICE, 0.5); win(wx - 2, y0 - 9.5, 4, 6.5, 0.45)
    for q in range(random.randint(1, 3)):                    # chimney stacks and pots
        cx = x + random.uniform(4, w - 12)
        c.poly([(cx, y0 - mh), (cx, y0 - mh - 11), (cx + 9, y0 - mh - 11), (cx + 9, y0 - mh)], DEEP, ICE, 0.5)
        for pz in (1.2, 4, 6.8): c.poly([(cx + pz, y0 - mh - 11), (cx + pz + 0.3, y0 - mh - 16), (cx + pz + 1.7, y0 - mh - 16), (cx + pz + 2, y0 - mh - 11)], BR, K, 0.3)
    r = 0; yy = y0 + 5
    while yy < 600:
        for q in range(n):
            wx = x + (q + 0.5) * w / n
            win(wx - ww / 2, yy, ww, wh, 0.48); c.line([(wx, yy), (wx, yy + wh)], K, 0.4)
            if r % 3 == 1: c.line([(wx - ww / 2 - 1.5, yy + wh + 1.4), (wx + ww / 2 + 1.5, yy + wh + 1.4)], DIM, 0.7)   # balcony rail
        c.line([(x, yy + wh + 3.4), (x + w, yy + wh + 3.4)], DEEP, 0.5)
        yy += wh + 6; r += 1
for row, (y0, dy, wmin, wmax, ww, wh) in enumerate(((498, 12, 30, 52, 3.6, 5.6), (530, 16, 40, 70, 4.8, 7.4))):
    x = -random.uniform(5, 25)
    while x < 400:
        w = random.uniform(wmin, wmax); block(x, y0 + random.uniform(-dy, dy), w, 0, ww, wh); x += w + 1
# foreground: one roof ridge with a lit studio window, a draughtsman at his board, a cat on the chimney
c.poly([(-2, 602), (-2, 562), (150, 540), (176, 602)], DEEP, ICE, 0.8)
for u in range(0, 170, 5): c.line([(u, 562 - u * 0.147 + 1), (u + 9, 602)], DIM, 0.5)
c.poly([(34, 602), (34, 562), (64, 552), (96, 562), (96, 602)], K, ICE, 0.9); c.poly([(40, 602), (40, 566), (90, 566), (90, 602)], Y)
c.line([(65, 566), (65, 602)], K, 1.0); c.line([(40, 584), (90, 584)], K, 1.0)
c.poly([(44, 602), (48, 588), (62, 586), (64, 602)], K); c.circ(54, 581, 5, K); c.line([(60, 592), (74, 594)], K, 2.4); c.poly([(66, 602), (72, 590), (88, 594), (86, 602)], WH, K, 0.5)
c.tower(79, 601.5, 0.03 * 1.2, K, 0.4)
c.poly([(118, 546), (118, 512), (142, 512), (142, 542)], DEEP, ICE, 0.7)
for pz in (120, 127, 134): c.poly([(pz, 512), (pz + 0.6, 503), (pz + 5, 503), (pz + 5.6, 512)], BR, K, 0.4)
kx, ky = 131, 503                                             # the cat
c.ell(kx, ky - 5, 6, 5, 0, K, ICE, 0.5); c.circ(kx + 5, ky - 11, 3.6, K, ICE, 0.5); c.poly([(kx + 2.4, ky - 13), (kx + 3, ky - 17), (kx + 5, ky - 14)], K); c.poly([(kx + 5.6, ky - 14), (kx + 7.6, ky - 17), (kx + 8, ky - 13)], K)
c.line([(kx - 5, ky - 3), (kx - 10, ky - 6), (kx - 11, ky - 12)], K, 1.6); c.circ(kx + 4, ky - 11.4, 0.6, Y); c.circ(kx + 6.6, ky - 11.4, 0.6, Y)
for i in range(14):                                           # chimney smoke
    c.circ(124 + 6 * math.sin(i * 0.7) + i * 1.5, 500 - i * 7, 1.5 + i * 0.35, DIM if i % 2 else DEEP)
c.save()

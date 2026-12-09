"""Morning: a red iron viaduct on one great arch, the first train crossing above the mist in a wooded gorge."""
import math, random
from common import *
random.seed(1884)
ICE = mix(B, WH, 0.6); PALE = mix(B, WH, 0.82); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.5); OL = mix(G, Y, 0.3); DR = mix(R, K, 0.45); OR = mix(Y, R, 0.45); BUFF = mix(Y, WH, 0.55); GR = mix(K, WH, 0.55)
c = C(vgrad([(0, WH), (0.2, mix(Y, WH, 0.7)), (0.42, mix(Y, WH, 0.4)), (0.6, WH), (1, WH)]))
DECK = 188
# sun, far hills in layers, mist between them
c.circ(300, 150, 30, mix(Y, WH, 0.3)); c.circ(300, 150, 21, WH, Y, 0.8)
for i, (base, amp, col, ln) in enumerate(((270, 34, PALE, ICE), (300, 40, ICE, B), (336, 44, mix(B, WH, 0.35), B), (392, 46, mix(mix(B, G, 0.6), WH, 0.25), DG), (452, 40, mix(G, K, 0.25), K))):
    f = lambda x: base - amp * (0.5 + 0.3 * math.sin(x * 0.018 + i * 2) + 0.2 * math.sin(x * 0.05 + i))
    c.poly([(x, f(x)) for x in range(-2, 404, 3)] + [(402, 530), (-2, 530)], col); c.line([(x, f(x)) for x in range(-2, 404, 3)], ln, 0.6)
    for x in range(0, 400, 4):
        if random.random() < 0.7: c.line([(x, f(x) + 3), (x + 2, f(x) + random.uniform(6, 18))], ln, 0.45)
    for k in range(5): c.line([(0, base + 14 + k * 2.4), (400, base + 14 + k * 2.4)], WH, 1.0)
# the gorge sides
left = lambda y: 150 - 150 * ((520 - y) / 300) ** 0.8 if y < 520 else 150 + (y - 520) * 0.4
right = lambda y: 256 + 150 * ((520 - y) / 300) ** 0.85 if y < 520 else 256 - (y - 520) * 0.3
sl = lambda x: 220 + 300 * (max(0, x) / 150) ** 1.25            # left slope surface y at x
sr = lambda x: 220 + 300 * (max(0, 400 - x) / 144) ** 1.18
c.poly([(-2, 214)] + [(x, sl(x)) for x in range(0, 152, 3)] + [(190, 602), (-2, 602)], DG)
c.poly([(402, 214)] + [(x, sr(x)) for x in range(400, 254, -3)] + [(230, 602), (402, 602)], DG)
# river: green water, pale mist at its head, ripples
c.poly([(188, 452), (204, 452), (222, 480), (256, 520), (300, 602), (110, 602), (150, 520), (184, 480)], G)
for k in range(9): c.line([(150, 470 + k * 5), (256, 470 + k * 5)], WH, 0.9 if k % 2 else 1.6)
for _ in range(120):
    y = random.uniform(500, 600); x = random.uniform(150 - (y - 520) * 0.5, 256 + (y - 520) * 0.55); L = random.uniform(5, 22)
    c.line([(x, y), (x + L, y)], random.choice([WH, LG, DG, B, ICE]), 0.6)
# the ironwork — far-side members dark, near-side red
XL, XR, SPR = 84, 316, 404                                      # arch springings
def arch_o(x): t = (x - 200) / 116; return DECK + 10 + (SPR - DECK - 10) * t * t
def arch_i(x): t = (x - 200) / 116; return DECK + 34 + (SPR - DECK - 34) * abs(t) ** 2.25
xs = [XL + (XR - XL) * i / 26 for i in range(27)]
def pier(x, top, bot, wt=5, wb=11):
    n = max(3, int((bot - top) / 13)); ys = [top + (bot - top) * i / n for i in range(n + 1)]
    A = [(x - wt - (wb - wt) * (y - top) / max(1, bot - top), y) for y in ys]; Bq = [(x + wt + (wb - wt) * (y - top) / max(1, bot - top), y) for y in ys]
    c.truss(A, Bq, DR, 1.3, 2.4); c.truss(A, Bq, R, 0.6, 1.2)
    c.poly([(x - wb - 5, bot), (x + wb + 5, bot), (x + wb + 8, bot + 12), (x - wb - 8, bot + 12)], BUFF, K, 0.6)       # masonry footing
    for j in (4, 8): c.line([(x - wb - 6, bot + j), (x + wb + 6, bot + j)], GR, 0.5)
for px in (22, 60): pier(px, DECK + 10, sl(px) - 2)
for px in (342, 380): pier(px, DECK + 10, sr(px) - 2)
for px in (126, 274): pier(px, DECK + 10, arch_o(px), 4, 6)       # spandrel columns standing on the arch
for px in (160, 240): pier(px, DECK + 10, arch_o(px), 3.5, 4.5)
A = [(x, arch_o(x)) for x in xs]; Bq = [(x, arch_i(x)) for x in xs]
c.truss(A, Bq, DR, 1.5, 3.0); c.truss(A, Bq, R, 0.7, 1.6)
c.line([(x - 1, y - 1) for x, y in A], OR, 0.5)
for x0 in (XL, XR):
    c.poly([(x0 - 16, SPR - 4), (x0 + 16, SPR - 4), (x0 + 20, SPR + 22), (x0 - 20, SPR + 22)], BUFF, K, 0.7)
    for j in (4, 10, 16): c.line([(x0 - 17, SPR + j), (x0 + 17, SPR + j)], GR, 0.5)
dx = [i * 400 / 44 for i in range(45)]
c.truss([(x, DECK) for x in dx], [(x, DECK + 10) for x in dx], DR, 1.1, 2.2); c.truss([(x, DECK) for x in dx], [(x, DECK + 10) for x in dx], R, 0.5, 1.2)
for x in range(0, 400, 5): c.line([(x, DECK - 1), (x, DECK - 4)], K, 0.4)
c.line([(0, DECK - 4), (400, DECK - 4)], K, 0.5)
# the train: engine, tender, four coaches, and its steam laid back along the deck
tx = 268
for i in range(4):
    x0 = tx - 52 - i * 40
    c.poly([(x0, DECK - 5), (x0 + 37, DECK - 5), (x0 + 37, DECK - 18), (x0 + 35, DECK - 20), (x0 + 2, DECK - 20), (x0, DECK - 18)], [G, BR, G, B][i] if (BR := mix(R, K, 0.6)) else G, K, 0.6)
    for q in range(6): c.poly([(x0 + 3.5 + q * 5.4, DECK - 16), (x0 + 7 + q * 5.4, DECK - 16), (x0 + 7 + q * 5.4, DECK - 11), (x0 + 3.5 + q * 5.4, DECK - 11)], Y if (q + i) % 3 else WH)
    for wx in (7, 30): c.circ(x0 + wx, DECK - 4, 2.4, K)
c.poly([(tx - 12, DECK - 5), (tx + 2, DECK - 5), (tx + 2, DECK - 16), (tx - 12, DECK - 16)], K)                       # tender
c.poly([(tx + 4, DECK - 5), (tx + 44, DECK - 5), (tx + 50, DECK - 3), (tx + 44, DECK - 8), (tx + 44, DECK - 16), (tx + 16, DECK - 16), (tx + 16, DECK - 22), (tx + 4, DECK - 22)], K)
c.poly([(tx + 36, DECK - 16), (tx + 35, DECK - 26), (tx + 41, DECK - 26), (tx + 40, DECK - 16)], K); c.circ(tx + 26, DECK - 18, 2.6, Y, K, 0.5)
c.poly([(tx + 7, DECK - 19), (tx + 13, DECK - 19), (tx + 13, DECK - 14), (tx + 7, DECK - 14)], OR)
for wx, r in ((12, 4.2), (24, 4.2), (36, 3), (43, 3)): c.circ(tx + wx, DECK - 4.5, r, K, R, 0.6)
c.line([(tx + 12, DECK - 4.5), (tx + 24, DECK - 4.5)], R, 1.0)
for i in range(42):
    t = i / 41; x = tx + 38 - 250 * t; y = DECK - 32 - 34 * t ** 0.6 + 6 * math.sin(t * 11)
    c.circ(x, y, 3 + 15 * t ** 0.7, WH, ICE if i % 3 == 0 else None, 0.5)
for i in range(0, 42, 3):
    t = i / 41; x = tx + 38 - 250 * t; y = DECK - 32 - 34 * t ** 0.6 + 6 * math.sin(t * 11); r = 3 + 15 * t ** 0.7
    c.line([(x + r * math.cos(a), y + r * math.sin(a)) for a in [0.6 + j * 0.25 for j in range(8)]], ICE, 0.6)
# woods: hundreds of trees climbing both banks, far to near
def tree(x, y, s, kind):
    if kind == 0:                                               # fir
        c.line([(x, y), (x, y - s * 0.3)], K, max(0.6, s * 0.06))
        for j in range(4):
            yy = y - s * (0.2 + 0.2 * j); wd = s * (0.3 - 0.06 * j)
            c.poly([(x - wd, yy), (x, yy - s * 0.34), (x + wd, yy)], DG if j % 2 else mix(G, K, 0.3), K, 0.4); c.line([(x + wd * 0.3, yy - s * 0.05), (x + wd * 0.8, yy - 0.5)], LG, 0.5)
    else:                                                       # broadleaf, lit from the sun side
        c.line([(x, y), (x, y - s * 0.4)], K, max(0.7, s * 0.08))
        col = [G, OL, G, LG][kind % 4]
        for (ox, oy, r) in ((0, -0.62, 0.3), (-0.2, -0.48, 0.22), (0.2, -0.5, 0.23), (0.02, -0.8, 0.2)):
            c.circ(x + ox * s, y + oy * s, r * s, col, K, 0.45)
        for j in range(5): c.circ(x + s * (0.1 + 0.05 * j), y - s * (0.8 - 0.07 * j), s * 0.05, Y if kind % 2 else LG)
spots = []
for _ in range(520):
    side = random.random() < 0.5; x = random.uniform(0, 160) if side else random.uniform(244, 400)
    top = sl(x) if side else sr(x); y = random.uniform(top + 2, 606)
    if side and x > left(y) - 4: continue
    if not side and x < right(y) + 4: continue
    spots.append((y, x))
for y, x in sorted(spots):
    s = 9 + 30 * ((y - 215) / 385) ** 1.2
    if any(abs(x - px) < 14 and abs(y - (sl(px) if px < 200 else sr(px)) - 6) < 12 for px in (22, 60, 342, 380)): continue
    tree(x, y, s * random.uniform(0.8, 1.2), random.choice([0, 0, 1, 2, 3, 4]))
# life: a mill with a wheel and a red roof on the right bank, an angler in a punt, herons, the balloon
mx, my = 262, 500
c.poly([(mx, my), (mx + 34, my), (mx + 34, my - 22), (mx, my - 22)], BUFF, K, 0.7); c.poly([(mx - 3, my - 22), (mx + 17, my - 38), (mx + 37, my - 22)], R, K, 0.7)
for q in range(3): c.poly([(mx + 5 + q * 10, my - 16), (mx + 10 + q * 10, my - 16), (mx + 10 + q * 10, my - 9), (mx + 5 + q * 10, my - 9)], K if q != 1 else Y)
c.circ(mx - 4, my - 6, 9, None, K, 0.9)
for a in range(8): c.line([(mx - 4, my - 6), (mx - 4 + 9 * math.cos(a * 0.785), my - 6 + 9 * math.sin(a * 0.785))], K, 0.6)
c.poly([(mx + 24, my - 30), (mx + 24, my - 42), (mx + 29, my - 42), (mx + 29, my - 27)], BUFF, K, 0.5)
bx, by = 196, 566
c.poly([(bx - 26, by), (bx + 26, by), (bx + 20, by + 6), (bx - 20, by + 6)], mix(R, K, 0.6), K, 0.6); c.line([(bx - 30, by + 8), (bx + 30, by + 8)], WH, 0.7)
c.poly([(bx - 6, by), (bx - 5, by - 13), (bx + 3, by - 13), (bx + 4, by)], B, K, 0.5); c.circ(bx - 1, by - 17, 3.6, BUFF, K, 0.5); c.poly([(bx - 6, by - 19), (bx + 5, by - 19), (bx + 1, by - 23), (bx - 3, by - 23)], Y, K, 0.4)
c.line([(bx + 2, by - 10), (bx + 44, by - 34)], K, 0.6); c.line([(bx + 44, by - 34), (bx + 46, by + 12)], K, 0.35); c.circ(bx + 46, by + 12, 1.3, R)
for hx, hy in ((150, 150), (170, 140), (128, 160)): c.line([(hx - 6, hy - 2), (hx, hy), (hx + 6, hy - 3)], K, 0.9)
c.balloon(60, 96, 9, R, K, WH)
c.save()

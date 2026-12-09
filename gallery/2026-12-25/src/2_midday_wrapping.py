"""Midday: the heap under the tree from straight above — fourteen parcels, fourteen papers, no two ribbons alike."""
import math, random
from common import *
random.seed(2512)
ICE = mix(B, WH, 0.8); SH = mix(B, WH, 0.5); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.45); DR = mix(R, K, 0.4); OR = mix(Y, R, 0.45)
BUF = mix(Y, WH, 0.5); KRAFT = mix(mix(Y, R, 0.35), WH, 0.35); BRN = mix(mix(R, Y, 0.4), K, 0.55); PINK = mix(R, WH, 0.55); IND = mix(B, K, 0.55)
def grid(w, h, dx, dy):
    for j in range(int(h / dy) + 2):
        for i in range(int(w / dx) + 2): yield i, j, (i + 0.5 * (j % 2)) * dx - dx * 0.25, j * dy
def p_candy(c, w, h):
    for k in range(-int(h / 12) - 2, int(w / 12) + 2):
        c.poly([(k * 24, 0), (k * 24 + 12, 0), (k * 24 + 12 + h, h), (k * 24 + h, h)], WH)
        c.line([(k * 24 + 17, 0), (k * 24 + 17 + h, h)], G, 1.4)
def p_dots(c, w, h):
    for i, j, x, y in grid(w, h, 16, 14): c.circ(x, y, 4.2 if (i + j) % 3 else 2.4, WH); c.circ(x, y, 1.2, R) if (i + j) % 3 == 0 else None
def p_stars(c, w, h):
    for i, j, x, y in grid(w, h, 24, 20): c.star(x, y, 7 if (i + j) % 2 else 4, Y if (i + j) % 2 else WH, None, n=5, rot=i * 0.4 + j)
    for i, j, x, y in grid(w, h, 24, 20): c.circ(x + 12, y + 2, 0.9, WH)
def p_holly(c, w, h):
    for i, j, x, y in grid(w, h, 30, 26):
        for a in (-0.6 + i, 0.9 + i, 2.6 + i):
            c.poly([(x + 13 * math.cos(a) * t + 4.5 * math.sin(math.pi * t) * (1 + 0.5 * abs(math.sin(t * 9.4))) * s_ * -math.sin(a), y + 13 * math.sin(a) * t + 4.5 * math.sin(math.pi * t) * (1 + 0.5 * abs(math.sin(t * 9.4))) * s_ * math.cos(a)) for s_ in (1, -1) for t in ([k / 9 for k in range(10)] if s_ > 0 else [k / 9 for k in range(9, -1, -1)])], G, DG, 0.4)
        for d in ((0, 0), (3, -2), (-1, -3.5)): c.circ(x + d[0], y + d[1], 2.1, R, K, 0.3)
def p_zigzag(c, w, h):
    for j in range(int(h / 9) + 2):
        pts = [(i * 9, j * 9 + (5 if i % 2 else -1)) for i in range(int(w / 9) + 2)]
        c.line(pts, [G, WH, G, Y][j % 4], 3 if j % 2 == 0 else 1.2)
def p_tartan(c, w, h):
    for x in range(0, int(w) + 30, 30): c.rect(x, 0, x + 12, h, DR); c.line([(x + 21, 0), (x + 21, h)], Y, 1); c.line([(x + 6, 0), (x + 6, h)], WH, 0.6)
    for y in range(0, int(h) + 30, 30):
        for x in range(0, int(w) + 4, 4): c.rect(x, y, x + 2, y + 12, G)
        c.line([(0, y + 21), (w, y + 21)], Y, 1); c.line([(0, y + 6), (w, y + 6)], WH, 0.6)
        for x in range(0, int(w) + 30, 30): c.rect(x, y, x + 12, y + 12, DG)
def p_trees(c, w, h):
    for i, j, x, y in grid(w, h, 22, 26):
        for k in range(3): c.poly([(x - 7 + k * 1.5, y + 6 - k * 6), (x + 7 - k * 1.5, y + 6 - k * 6), (x, y - 3 - k * 6)], G if (i + j) % 2 else DG)
        c.rect(x - 1, y + 6, x + 1, y + 10, BRN); c.circ(x, y - 16, 1.6, R if (i + j) % 2 else Y)
def p_flakes(c, w, h):
    for i, j, x, y in grid(w, h, 30, 26):
        r = 9 if (i + j) % 2 else 5
        for a in range(6):
            ca, sa = math.cos(a * 1.047 + 0.3), math.sin(a * 1.047 + 0.3); c.line([(x, y), (x + r * ca, y + r * sa)], WH, 0.9)
            for t in (0.5, 0.78): c.line([(x + r * t * ca - 2.4 * sa, y + r * t * sa + 2.4 * ca), (x + r * (t - 0.18) * ca, y + r * (t - 0.18) * sa), (x + r * t * ca + 2.4 * sa, y + r * t * sa - 2.4 * ca)], WH, 0.6)
        c.circ(x + 15, y + 13, 1.2, ICE)
def p_robins(c, w, h):
    for i, j, x, y in grid(w, h, 40, 34):
        c.line([(x - 14, y + 1), (x + 14, y + 1)], BRN, 1.2); c.robin(x, y, 22, flip=1 if (i + j) % 2 else -1)
        for d in (-12, 12): c.poly([(x + d, y + 1), (x + d + 4, y - 4), (x + d + 7, y + 2)], G, DG, 0.3)
        c.circ(x + 20, y + 16, 1.8, R); c.circ(x + 23, y + 18, 1.8, R)
def p_harlequin(c, w, h):
    for i, j, x, y in grid(w, h, 22, 15):
        c.poly([(x, y - 15), (x + 11, y), (x, y + 15), (x - 11, y)], [Y, WH, OR][(i + j * 2) % 3], DR, 0.4); c.circ(x, y, 1.6, R)
def p_scales(c, w, h):
    for j in range(int(h / 9) + 3, -1, -1):
        for i in range(int(w / 16) + 2):
            x, y = i * 16 + (j % 2) * 8, j * 9
            c.circ(x, y - 8, 9, [G, LG, DG][(i + j) % 3], K, 0.4); c.line([(x, y - 6), (x, y - 1)], Y, 0.6)
def p_hearts(c, w, h):
    for i, j, x, y in grid(w, h, 20, 18):
        r = 5.5; col = R if (i + j) % 2 else WH
        c.poly([(x + r * math.sin(t) ** 3, y - r * (0.8 * math.cos(t) - 0.32 * math.cos(2 * t) - 0.12 * math.cos(3 * t))) for t in [k * 6.283 / 20 for k in range(20)]], col)
def p_kraft(c, w, h):
    for y in range(0, int(h), 3): c.line([(0, y), (w, y)], mix(KRAFT, BRN, 0.3), 0.35)
    for i, j, x, y in grid(w, h, 34, 30): c.star(x, y, 8, None, R if (i + j) % 2 else DG, 0.9, n=8, inner=0.4); c.circ(x, y, 1.5, R if (i + j) % 2 else DG)
def p_baubles(c, w, h):
    for i, j, x, y in grid(w, h, 28, 26):
        col = [R, Y, G, B, WH][(i * 2 + j) % 5]
        c.line([(x, y - 14), (x, y - 8)], WH, 0.5); c.rect(x - 2, y - 9.5, x + 2, y - 7, Y); c.circ(x, y, 8, col)
        c.line([(x - 7, y - 1), (x + 7, y - 1)], WH if col != WH else R, 1.2); c.line([(x - 6, y + 3), (x + 6, y + 3)], K, 0.5); c.circ(x - 3, y - 4, 1.5, WH)
PAPERS = [(R, p_candy, G, Y), (R, p_dots, WH, G), (B, p_stars, Y, R), (WH, p_holly, R, G), (R, p_zigzag, Y, WH), (R, p_tartan, Y, K), (BUF, p_trees, R, G),
          (B, p_flakes, WH, R), (WH, p_robins, R, G), (R, p_harlequin, G, WH), (DG, p_scales, R, Y), (PINK, p_hearts, G, WH), (KRAFT, p_kraft, R, G), (K, p_baubles, R, Y)]
cells = [(0, 0, 400, 600)]
while len(cells) < 14:                                         # split the largest cell until there are fourteen
    cells.sort(key=lambda r: -(r[2] - r[0]) * (r[3] - r[1])); x0, y0, x1, y1 = cells.pop(0); t = random.uniform(0.4, 0.6)
    if (x1 - x0) * 1.15 > (y1 - y0): cells += [(x0, y0, x0 + (x1 - x0) * t, y1), (x0 + (x1 - x0) * t, y0, x1, y1)]
    else: cells += [(x0, y0, x1, y0 + (y1 - y0) * t), (x0, y0 + (y1 - y0) * t, x1, y1)]
random.shuffle(cells)
c = C(mix(R, K, 0.75))
def bow(q, x, y, r, col, dark):
    for a in (2.6, 0.55, 3.5, -0.3):                              # tails then loops
        pass
    for s_ in (-1, 1):
        q.poly([(x, y), (x + s_ * r * 0.5, y + r * 1.25), (x + s_ * r * 0.75, y + r * 0.95), (x + s_ * r * 0.95, y + r * 1.2), (x + s_ * r * 0.35, y - r * 0.05)], col, K, 0.5)
        lp = [(x, y)] + bez((x + s_ * r * 0.5, y - r * 0.75), (x + s_ * r * 1.5, y - r * 0.8), (x + s_ * r * 1.3, y), 8) + bez((x + s_ * r * 1.3, y), (x + s_ * r * 1.3, y + r * 0.6), (x, y), 8)
        q.poly(lp, col, K, 0.6); q.poly([(x + s_ * r * 0.3, y - r * 0.08)] + bez((x + s_ * r * 0.6, y - r * 0.4), (x + s_ * r * 1.05, y - r * 0.4), (x + s_ * r * 1.0, y + r * 0.05), 6), dark)
        q.line(bez((x + s_ * r * 0.2, y - r * 0.3), (x + s_ * r * 0.8, y - r * 0.62), (x + s_ * r * 1.15, y - r * 0.2), 6), WH, 0.6)
    q.rect(x - r * 0.24, y - r * 0.26, x + r * 0.24, y + r * 0.26, col, K, 0.6); q.line([(x - r * 0.1, y - r * 0.2), (x - r * 0.1, y + r * 0.2)], dark, 0.6)
for n, (x0, y0, x1, y1) in enumerate(cells):
    w, h = x1 - x0 + 26, y1 - y0 + 26
    bg, pat, rib, rib2 = PAPERS[n]
    q = C(Image.new("RGB", (int(w * S), int(h * S)), bg)); pat(q, w, h)
    rx, ry = w * random.choice([0.3, 0.5, 0.68]), h * random.choice([0.32, 0.5, 0.66]); rw = random.choice([7, 9, 12]); dark = mix(rib, K, 0.35)
    style = n % 3
    if style < 2:
        q.rect(rx - rw / 2, 0, rx + rw / 2, h, rib, K, 0.5); q.rect(0, ry - rw / 2, w, ry + rw / 2, rib, K, 0.5); q.rect(rx - rw / 2 + 0.4, ry - rw / 2 + 0.4, rx + rw / 2 - 0.4, ry + rw / 2 - 0.4, rib)
        for d in (-1, 1): q.line([(rx + d * rw * 0.28, 0), (rx + d * rw * 0.28, h)], rib2 if style else dark, 0.7); q.line([(0, ry + d * rw * 0.28), (w, ry + d * rw * 0.28)], rib2 if style else dark, 0.7)
        bow(q, rx, ry, 16 + rw, rib, dark)
    else:                                                         # baker's twine and a luggage tag
        for d in (0, 3): q.line([(rx + d, 0), (rx + d, h)], rib, 1.1); q.line([(0, ry + d), (w, ry + d)], rib, 1.1)
        for k in range(0, int(max(w, h)), 5): q.line([(rx - 1, k), (rx + 4, k + 2)], WH, 0.6); q.line([(k, ry - 1), (k + 2, ry + 4)], WH, 0.6)
        T = lambda u, v, a=0.5: (rx + 16 + u * math.cos(a) - v * math.sin(a), ry + 14 + u * math.sin(a) + v * math.cos(a))
        q.line([(rx + 1.5, ry + 1.5), T(-4, 0)], rib, 0.9); q.poly([T(-6, -5), T(0, -11), T(40, -11), T(40, 11), T(0, 11), T(-6, 5)], BUF, K, 0.6); q.circ(*T(1, 0), 2.2, bg, K, 0.5)
        for v in (-4, 2, 7): q.line([T(8, v), T(34 - (v + 4) * 1.2, v)], B if v < 6 else R, 0.9)
        q.star(*T(32, -5), 4, R, None, n=5)
    q.rect(0.5, 0.5, w - 0.5, h - 0.5, None, K, 1.2)
    for k in range(3): q.line([(k * 2.2, h - 14 + k), (14 - k, h - k * 2.2)], K, 0.4)        # a folded corner
    ang = random.uniform(-7, 7); im = q.im.rotate(ang, expand=True, resample=Image.BICUBIC)
    mask = Image.new("L", q.im.size, 255).rotate(ang, expand=True)
    cx_, cy_ = (x0 + x1) / 2 * S, (y0 + y1) / 2 * S
    sh = Image.new("RGB", im.size, K)
    c.im.paste(sh, (int(cx_ - im.size[0] / 2 + 5 * S), int(cy_ - im.size[1] / 2 + 6 * S)), mask)
    c.im.paste(im, (int(cx_ - im.size[0] / 2), int(cy_ - im.size[1] / 2)), mask)
c.d = ImageDraw.Draw(c.im)
for _ in range(60):                                            # needles dropped from the tree above
    x, y, a = random.uniform(0, 400), random.uniform(0, 600), random.uniform(0, 3.14)
    c.line([(x, y), (x + 7 * math.cos(a), y + 7 * math.sin(a))], K, 1.1); c.line([(x, y), (x + 7 * math.cos(a), y + 7 * math.sin(a))], G, 0.6)
c.save()

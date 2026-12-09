"""Midday: sheet 1211 of a survey that does not exist — an invented massif, contoured every 50 m from a computed surface."""
import math, random
from common import *
random.seed(11); rng = np.random.default_rng(11)
BRN = mix(mix(R, Y, 0.35), K, 0.35); ICE = mix(B, WH, 0.72); FOR = mix(G, WH, 0.62); F = "DejaVuSans-Bold.ttf"; FI = "DejaVuSerif-Bold.ttf"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / S
def fbm(octs, base, ridged=False):
    out = np.zeros((H, W), np.float32)
    for o in range(octs):
        k = base * 2 ** o
        im = Image.fromarray(rng.random((int(k * 1.5) + 2, k + 2)).astype(np.float32)).resize((W, H), Image.BICUBIC)
        a = np.asarray(im); out += (1 - np.abs(2 * a - 1) if ridged else a) * 0.55 ** o
    return out
PEAKS = [(250, 170, 1350, 78, "PIZ ORMA"), (118, 98, 820, 60, "Corn Alv"), (338, 338, 1000, 64, "Piz Sgrischus"), (58, 470, 760, 58, "Il Chapütsch"), (356, 528, 820, 66, "Munt Müsella")]
h = 1300 + 380 * (1 - yy / 600) + 300 * fbm(4, 2, True) + 120 * fbm(3, 2)
for px, py, A, s, _ in PEAKS: h += A * np.exp(-(((xx - px) ** 2 + (yy - py) ** 2) / (2 * s * s)) ** 0.8)
h += 420 * np.exp(-((xx - 190) ** 2 + (yy - 255) ** 2) / (2 * 42 ** 2))                 # a shoulder joining the tops
vx = 70 + 0.42 * np.clip(yy - 260, 0, 999)                                              # the main valley, draining south
h -= 560 * np.exp(-((xx - vx) / 62) ** 2) * np.clip((yy - 200) / 200, 0, 1)
LKX, LKY = 182, 352
h -= 230 * np.exp(-((xx - LKX) ** 2 + (yy - LKY) ** 2) / (2 * 20 ** 2))
h = np.asarray(Image.fromarray(h.astype(np.float32)).resize((W // 4, H // 4), Image.BILINEAR).resize((W, H), Image.BICUBIC))   # soften
hs = np.asarray(Image.fromarray(h).resize((W // 24, H // 24), Image.BILINEAR).resize((W, H), Image.BICUBIC))      # water follows the broad shape
fy, fx = np.gradient(hs)
gy, gx = np.gradient(h); slope = np.hypot(gx, gy) * S                                   # metres per unit
lake = (h < h[LKY * S, LKX * S] + 38) & (np.hypot(xx - LKX, yy - LKY) < 34)
glac = (((xx - 292) / 62) ** 2 + ((yy - 118) / 52) ** 2 + 0.5 * fbm(3, 4) < 1.25) | (((xx - 150) / 44) ** 2 + ((yy - 52) / 40) ** 2 + 0.5 * fbm(3, 4) < 1.2)
glac &= (h > np.percentile(h, 62))
STEEP = float(np.percentile(slope, 72))
forest = (h < np.percentile(h, 34) + 90 * fbm(2, 9) - 45) & ~lake
shade = np.clip((gx + gy) * S / (STEEP * 0.9), -1, 1)                                               # light from the north-west
img = np.full((H, W, 3), 255, np.float32)
img[forest] = FOR; img[glac] = ICE
sh = (0.42 * np.clip(shade, 0, 1))[..., None]
img = img * (1 - sh) + np.array(mix(B, K, 0.55), np.float32) * sh
img[(shade < -0.45) & ~forest & ~glac] = mix(Y, WH, 0.72)                                # sunlit faces: a wash of yellow
img[lake] = B
def contour(step, wd):
    q = np.floor(h / step); m = np.zeros((H, W), bool)
    m[:-wd, :] |= q[:-wd, :] != q[wd:, :]; m[:, :-wd] |= q[:, :-wd] != q[:, wd:]
    return m
c50, c250 = contour(100, 3), contour(500, 5)
img[c50 & ~lake & ~glac] = R; img[c50 & glac] = B
img[c250 & ~lake & ~glac] = mix(R, K, 0.6); img[c250 & glac] = mix(B, K, 0.3)
c = C(Image.fromarray(img.astype(np.uint8)))
H_ = lambda x, y: float(h[int(min(599.6, max(0, y)) * S), int(min(399.6, max(0, x)) * S)])
G_ = lambda x, y: (float(gx[int(min(599.6, max(0, y)) * S), int(min(399.6, max(0, x)) * S)]), float(gy[int(min(599.6, max(0, y)) * S), int(min(399.6, max(0, x)) * S)]))
TL = float(np.percentile(h, 45))
# rock: fall-line hachures where it is steep and high; scree dots below them
for _ in range(9000):
    x, y = random.uniform(0, 400), random.uniform(0, 600); g = G_(x, y); sl = math.hypot(*g) * S
    if sl > STEEP and H_(x, y) > TL and not glac[int(y * S), int(x * S)]:
        L = 2.4 + 2.5 * sl / STEEP; c.line([(x, y), (x - g[0] / (sl / S) * L, y - g[1] / (sl / S) * L)], K, 0.5)
    elif STEEP * 0.7 < sl <= STEEP and H_(x, y) > TL and random.random() < 0.5 and not glac[int(y * S), int(x * S)]: c.circ(x, y, 0.45, K)
# forest symbols
for _ in range(1500):
    x, y = random.uniform(0, 400), random.uniform(0, 600)
    if forest[int(y * S), int(x * S)]:
        if random.random() < 0.7: c.circ(x, y, 1.3, G, K, 0.3)
        else: c.poly([(x - 1.6, y + 1.6), (x, y - 2.4), (x + 1.6, y + 1.6)], mix(G, K, 0.4))
# crevasses on the ice
for _ in range(260):
    x, y = random.uniform(0, 400), random.uniform(0, 250)
    if glac[int(y * S), int(x * S)]:
        g = G_(x, y); n = math.hypot(*g) + 1e-6; L = random.uniform(2, 5)
        c.line([(x - g[1] / n * L, y + g[0] / n * L), (x + g[1] / n * L, y - g[0] / n * L)], B, 0.6)
# streams: steepest descent from the ice and the cirques
def stream(x, y, w0=0.8):
    pts = [(x, y)]
    for i in range(900):
        g = (float(fx[int(y * S), int(x * S)]), float(fy[int(y * S), int(x * S)])); n = math.hypot(*g)
        if n < 1e-5 or not (1 < x < 399 and 1 < y < 599): break
        x -= g[0] / n * 0.9; y -= g[1] / n * 0.9; pts.append((x, y))
    c.taper(pts[::3], w0, w0 + len(pts) * 0.004, B)
for sx, sy in ((300, 196), (205, 140), (150, 110), (212, 300), (292, 270), (130, 232), (300, 420), (95, 380), (182, 378), (110, 520), (300, 560), (40, 250), (340, 60)): stream(sx, sy)
c.im.paste(Image.new('RGB', (W, H), B), mask=Image.fromarray((lake * 255).astype(np.uint8))); c.d = ImageDraw.Draw(c.im)
# kilometre grid and frame
for k in range(1, 4): c.line([(k * 100, 0), (k * 100, 600)], K, 0.4); c.text(k * 100 + 2, 7, str(782 + k), 8.5, K, F, "lm")
for k in range(1, 6): c.line([(0, k * 100), (400, k * 100)], K, 0.4); c.text(3, k * 100 - 6, str(160 - k), 8.5, K, F, "lm")
# path from the valley to the hut, the lake and the pass: red dashes
PATH = [(250, 600), (236, 560), (214, 520), (190, 482), (168, 452), (150, 420), (158, 392), (150, 372), (168, 330), (184, 300), (170, 272), (150, 250), (128, 226), (98, 212), (70, 196), (40, 176), (0, 168)]
def dashes(pts, col, w, on=4.0, off=2.6):
    acc, draw = 0.0, True
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); t = 0.0
        while t < L:
            seg = min((on if draw else off) - acc, L - t)
            if draw: c.line([(x0 + (x1 - x0) * t / L, y0 + (y1 - y0) * t / L), (x0 + (x1 - x0) * (t + seg) / L, y0 + (y1 - y0) * (t + seg) / L)], col, w)
            t += seg; acc += seg
            if acc >= (on if draw else off) - 1e-6: acc, draw = 0.0, not draw
smooth = [(PATH[i][0] * (1 - t) + PATH[i + 1][0] * t + 2.5 * math.sin((i + t) * 5), PATH[i][1] * (1 - t) + PATH[i + 1][1] * t + 2.5 * math.cos((i + t) * 4)) for i in range(len(PATH) - 1) for t in (0, 0.25, 0.5, 0.75)]
dashes(smooth, R, 1.5)
dashes([(184, 300), (204, 262), (226, 226), (240, 196), (246, 176)], R, 1.1, 1.4, 2.2)          # the climbers' line to the top
def label(x, y, t, size, col, font=F, anchor="mm"):
    for dx, dy in [(1.5 * math.cos(k * 0.5236), 1.5 * math.sin(k * 0.5236)) for k in range(12)]: c.text(x + dx, y + dy, t, size, WH, font, anchor)
    c.text(x, y, t, size, col, font, anchor)
for px, py, A, s, name in PEAKS:                               # find each true top near its seed and mark it
    best = max(((H_(px + dx, py + dy), px + dx, py + dy) for dx in range(-24, 25, 2) for dy in range(-24, 25, 2)), key=lambda t: t[0])
    z, tx, ty = best
    c.poly([(tx - 4.5, ty + 3.5), (tx, ty - 5), (tx + 4.5, ty + 3.5)], WH, K, 1.0); c.circ(tx, ty + 0.5, 0.9, K)
    lx = min(max(tx, 52), 348)
    if A > 1300: TOP = (tx, ty)
    label(lx, ty - 14, name, 10.5 if A > 1400 else 9.5, K, FI); label(lx, ty + 12, f"{int(round(z))}", 9.5, K, F)
flag(c, TOP[0] + 9, TOP[1] + 4, 14, R, K)                     # the day's flag beside the highest top
hx, hy = 150, 420                                              # the hut
c.poly([(hx - 5, hy - 4), (hx + 5, hy - 4), (hx + 5, hy + 4), (hx - 5, hy + 4)], K); c.poly([(hx - 3, hy - 2), (hx + 3, hy - 2), (hx + 3, hy + 2), (hx - 3, hy + 2)], R)
label(hx - 9, hy + 1, "Chamanna", 9, K, F, "rm")
label(LKX + 44, LKY + 2, "Lai Tschen", 9.5, B, FI, "lm"); label(302, 96, "Vadret d'Orma", 9.5, B, FI)
label(32, 160, "Fuorcla", 9, K, F); label(228, 486, "VAL  SERENA", 10, mix(G, K, 0.5), FI)
# margin furniture: scale bar and north arrow in a white box
c.poly([(262, 566), (396, 566), (396, 596), (262, 596)], WH, K, 0.8)
for k in range(4): c.poly([(270 + k * 25, 584), (295 + k * 25, 584), (295 + k * 25, 588), (270 + k * 25, 588)], K if k % 2 == 0 else WH, K, 0.5)
c.text(270, 576, "0", 8.5, K, F); c.text(370, 576, "1 km", 8.5, K, F); c.text(322, 576, "1:25 000", 8.5, K, F)
c.poly([(386, 570), (390, 592), (386, 588), (382, 592)], K)
c.line([(0.5, 0.5), (399.5, 0.5), (399.5, 599.5), (0.5, 599.5), (0.5, 0.5)], K, 1.6)
c.save()

"""Night — Rilke's epitaph: 'Rose, oh reiner Widerspruch, Lust, / Niemandes Schlaf zu
sein unter soviel / Lidern.' A parametric 3-D rose (after Paul Nylander's surface),
point-splatted through a z-buffer in numpy, lit, and screened black -> red -> white."""
import math, random
import numpy as np
from common import *

random.seed(1926)
# ---------- the surface
n_x, n_t = 500, 5200
x1 = np.linspace(0, 1, n_x)[:, None]
th = np.linspace(-2 * np.pi, 15 * np.pi, n_t)[None, :]
def surf(x1, th):
    phi = (np.pi / 2) * np.exp(-th / (8 * np.pi))
    X = 1 - 0.5 * ((5 / 4) * (1 - np.mod(3.6 * th, 2 * np.pi) / np.pi) ** 2 - 0.25) ** 2
    y = 1.95653 * x1 ** 2 * (1.27689 * x1 - 1) ** 2 * np.sin(phi)
    r = X * (x1 * np.sin(phi) + y * np.cos(phi))
    return np.stack([r * np.sin(th), r * np.cos(th), X * (x1 * np.cos(phi) - y * np.sin(phi))], -1)
Pt = surf(x1, th)
e = 1e-3
N = np.cross(surf(x1 + e, th) - Pt, surf(x1, th + e) - Pt)
N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-12

el = math.radians(52)
cam = np.array([0, -math.cos(el), math.sin(el)]); up = np.array([0, math.sin(el), math.cos(el)])
flip = (N @ cam) < 0
N[flip] *= -1
lit = np.array([-0.55, -0.35, 0.76]); lit /= np.linalg.norm(lit)
diff = np.clip(N @ lit, 0, 1)
facing = np.clip(N @ cam, 0, 1)
x1b = np.broadcast_to(x1, diff.shape)
depth_in = np.clip(np.hypot(Pt[..., 0], Pt[..., 1]) / 0.9, 0, 1)          # darker toward the heart
tone = (0.10 + 0.90 * diff) * (0.30 + 0.70 * x1b ** 0.7) * (0.55 + 0.45 * depth_in)
tone += 0.07 * (1 - facing) ** 3                                           # a little rim light
SS = 2; SC = 142 * SS
sx = (W * SS / 2 + Pt[..., 0] * SC).ravel()
sy = (188 * SS - (Pt @ up) * SC + 0.25 * SC).ravel()
dz = (Pt @ cam).ravel()
order = np.argsort(dz)
ix = np.clip(sx[order].astype(np.int32), 0, W * SS - 2); iy = np.clip(sy[order].astype(np.int32), 0, H * SS - 2)
tbuf = np.full((H * SS, W * SS), -1.0, np.float32); rim = np.zeros((H * SS, W * SS), np.float32)
tv = tone.ravel()[order].astype(np.float32); rv = (x1b.ravel()[order] > 0.988).astype(np.float32)
for ox in (0, 1):
    for oy in (0, 1):
        tbuf[iy + oy, ix + ox] = tv; rim[iy + oy, ix + ox] = rv
cover = (tbuf >= 0).reshape(H, SS, W, SS).mean((1, 3)) > 0.5
t = np.clip(tbuf, 0, 1).reshape(H, SS, W, SS).mean((1, 3))
rimm = rim.reshape(H, SS, W, SS).mean((1, 3)) > 0.45

img = np.zeros((H, W, 3), np.uint8)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# ---------- stars: sparse, and a faint blue drift of them behind the flower
rs = np.random.RandomState(29)
for _ in range(170):
    x, y = rs.randint(W), rs.randint(H - 150)
    img[y, x] = Wh if rs.rand() < 0.6 else B
    if rs.rand() < 0.07:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= x + dx < W and 0 <= y + dy < H: img[y + dy, x + dx] = Wh

# ---------- stem and leaves (drawn first, the bloom sits on top)
L, d = layer()
def poly(pts, fill, outline=None, w=1):
    if fill is not None: d.polygon(P(*pts), fill=fill)
    if outline: d.line(P(*pts, pts[0]), fill=outline, width=max(1, int(round(w * S))), joint="curve")
def line(pts, fill, w=1): d.line(P(*pts), fill=fill, width=max(1, int(round(w * S))), joint="curve")
stem = [(200 + 16 * math.sin((y - 330) / 62), y) for y in range(330, 524, 6)]
line(stem, G, 5)
line([(x - 1.6, y) for x, y in stem], Y, 0.7)
for i in (8, 14, 19, 25, 29):                                                  # thorns
    x, y = stem[i]; sg = 1 if i % 2 else -1
    poly([(x + sg * 2, y - 4), (x + sg * 10, y - 7), (x + sg * 2, y + 3)], G)
leafmask = Image.new("L", (W * S, H * S), 0); ld = ImageDraw.Draw(leafmask)
def leaf(x, y, a, ln, wd):
    ca, sa = math.cos(a), math.sin(a)
    up_, dn = [], []
    for i in range(25):
        u = i / 24; v = wd * math.sin(math.pi * u) ** 0.75 * (1 + 0.10 * (i % 2))   # serration
        up_.append((x + u * ln * ca - v * sa, y + u * ln * sa + v * ca)); dn.append((x + u * ln * ca + v * sa, y + u * ln * sa - v * ca))
    pts = up_ + dn[::-1]
    poly(pts, G); ld.polygon(P(*pts), fill=255)
    line([(x, y), (x + ln * ca, y + ln * sa)], Y, 0.7)
    for u in (0.2, 0.35, 0.5, 0.65, 0.8):
        bx, by = x + u * ln * ca, y + u * ln * sa; l2 = wd * 0.9 * math.sin(math.pi * u) ** 0.75
        for sg in (-1, 1):
            line([(bx, by), (bx + l2 * math.cos(a + sg * 0.95), by + l2 * math.sin(a + sg * 0.95))], Y, 0.34)
def spray(x, y, a):
    ex, ey = x + 34 * math.cos(a), y + 34 * math.sin(a)
    line([(x, y), (ex, ey)], G, 1.6)
    leaf(ex, ey, a, 66, 20)
    for sg in (-1, 1): leaf(x + 20 * math.cos(a), y + 20 * math.sin(a), a + sg * 0.95, 50, 15)
spray(stem[12][0], stem[12][1], math.radians(-14)); spray(stem[21][0], stem[21][1], math.radians(193))
for sg in (-1, 1):                                                        # sepals curling under the bloom
    poly([(200 + sg * 3, 348), (200 + sg * 30, 352), (200 + sg * 44, 372), (200 + sg * 22, 362), (200 + sg * 5, 360)], G)
img = flatten(img, L)
lm = np.asarray(leafmask.resize((W, H), Image.BOX)) > 127                   # shade the leaves: screen toward black, lit from the left
shade = np.clip(0.05 + 0.5 * (xx - 90) / 250 + 0.2 * np.sin(yy / 9 + xx / 14), 0, 0.6)
isg = (img == np.array(G, np.uint8)).all(-1) & lm
img[isg & (BAYER < shade)] = K

# ---------- the bloom
bloom = ramp(t, [(0.0, K), (0.03, K), (0.58, R), (0.66, R), (1.3, Wh)])
img[cover] = bloom[cover]
img[cover & rimm & (t > 0.16)] = Wh                                          # the lids' edges

# ---------- three fallen petals, a dew of stars low down
L, d = layer()
for x, y, a, s_ in ((78, 500, 0.5, 1.0), (318, 484, -0.4, 0.8), (286, 520, 0.2, 0.6)):
    pts = []
    for i in range(30):
        u = 2 * math.pi * i / 30; px, py = 13 * s_ * math.cos(u), 7 * s_ * math.sin(u) * (1 + 0.3 * math.cos(u))
        pts.append((x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)))
    poly(pts, R); line([pts[8], pts[22]], K, 0.4); line(pts[0:9], Wh, 0.5)
img = flatten(img, L)

f = font("serif-i", 16)
for i, s_ in enumerate(("Rose, oh reiner Widerspruch, Lust,", "Niemandes Schlaf zu sein unter soviel", "Lidern.")):
    text_native(img, (200, 546 + i * 18), s_, f, Wh, "ms")
save(img)

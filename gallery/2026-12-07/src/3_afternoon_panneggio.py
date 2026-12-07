# Afternoon — "Panneggio". The Cornaro chapel reduced to its two materials: gilded rays
# falling from a hidden window, and marble cloth. The drapery is a height-field of warped,
# ridged folds lit from upper left and dithered white/blue/black; the rays and the angel's
# dart are drawn gold on top.
import math, random
from lib import *
random.seed(1652); rng = np.random.default_rng(1652)
Hh, Wd = HH * S, WW * S
yy, xx = np.mgrid[0:Hh, 0:Wd].astype(np.float32) / S

# --- niche: blue deepening to black, with faint coffer lines -----------------------------------
g = np.clip(1.15 - yy / 330, 0, 1) ** 1.3
glow = np.exp(-(((xx - 200) / 150) ** 2 + ((yy + 30) / 210) ** 2))
bg = np.zeros((Hh, Wd, 3), np.float32)
bg[...] = np.array(B, np.float32) * (0.25 + 0.75 * g)[..., None]
bg += glow[..., None] * np.array([150, 150, 60], np.float32)
c = Canvas(K); c.im = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)); c.d = ImageDraw.Draw(c.im)

# --- rays: bundles of gilded rods ----------------------------------------------------------------
SX, SY = 200, -70
rods = []
a = -0.66
while a < 0.66:
    n = random.choice([1, 2, 3, 3, 4, 5]); base = random.uniform(300, 470) * (1 - 0.25 * abs(a))
    for k in range(n):
        L = base - abs(k - (n - 1) / 2) * random.uniform(14, 30) + random.uniform(-10, 10)
        rods.append((a, L, random.uniform(0.006, 0.011)))
        a += random.uniform(0.012, 0.018)
    a += random.uniform(0.012, 0.03)
for a, L, wd in rods:
    d0 = (math.sin(a), math.cos(a)); dl = (math.sin(a - wd), math.cos(a - wd)); dr = (math.sin(a + wd), math.cos(a + wd))
    p0 = (SX + d0[0] * 60, SY + d0[1] * 60)
    tipl = (SX + dl[0] * L, SY + dl[1] * L); tipr = (SX + dr[0] * L, SY + dr[1] * L); tip = (SX + d0[0] * (L + 5), SY + d0[1] * (L + 5))
    c.poly([p0, tipl, tip, tipr], fill=Y)
    c.line([p0, tipr], K, 0.7); c.line([p0, (SX + d0[0] * L, SY + d0[1] * L)], W, 0.45) if wd > 0.0085 else None
    c.poly([(tipr[0] + 1.4, tipr[1]), (tip[0] + 1.4, tip[1] + 1), tip, tipr], fill=K)
base_img = np.asarray(c.im).astype(np.float32)

# --- marble drapery -----------------------------------------------------------------------------
w1 = vnoise((Hh, Wd), 150 * S, rng, 3) - 0.5; w2 = vnoise((Hh, Wd), 150 * S, rng, 3) - 0.5
w3 = vnoise((Hh, Wd), 45 * S, rng, 2) - 0.5
X = xx + 190 * w1 + 10 * w3; Yw = yy + 190 * w2 - 8 * w3
h = np.zeros_like(xx)
fam = [(0.016, 0.034, 0.3, 13.0, 1.25), (-0.036, 0.024, 1.9, 9.0, 1.4), (0.052, 0.012, 4.0, 5.0, 1.7),
       (0.012, 0.075, 2.2, 3.0, 1.8)]
for fx, fy, ph, amp, pw in fam:
    s = np.sin(fx * X + fy * Yw + ph + 2.5 * w1)
    h += amp * (1 - np.abs(s)) ** pw
h += 14 * vnoise((Hh, Wd), 110 * S, rng, 2)
# the cloth's upper edge: a billowing outline; cloth thins to nothing there
xs = np.arange(Wd) / S
edge = 318 - 58 * np.exp(-((xs - 120) / 70) ** 2) - 34 * np.exp(-((xs - 300) / 55) ** 2) - 16 * np.abs(np.sin(xs * 0.043 + 0.4)) ** 0.7
depth = (yy - edge[None, :])
mask = depth > 0
h += 16 * np.clip(depth / 26, 0, 1) ** 0.5
gy, gx = np.gradient(h, 1.0 / S)
n = np.stack([-gx, -gy, np.full_like(h, 1.6)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
L = np.array([-0.45, -0.62, 0.64]); L /= np.linalg.norm(L)
diff = np.clip((n * L).sum(-1), 0, 1)
ao = np.clip((h - blur(h, 10 * S)) / 6.0, -1, 1)                 # valleys darker, crests lighter
tone = np.clip(0.10 + 0.86 * diff + 0.30 * ao, 0, 1) ** 0.9
tone = np.clip(tone * (0.72 + 0.28 * np.clip(1.25 - (yy - 300) / 400, 0, 1)), 0, 1)   # falls into shade lower down
rx = [0, 0.20, 0.50, 0.78, 1.0]
rc = np.array([[0, 0, 0], [10, 30, 110], [70, 105, 205], [215, 222, 240], [255, 255, 255]], np.float32)
marble = np.stack([np.interp(tone, rx, rc[:, k]) for k in range(3)], -1)
out = np.where(mask[..., None], marble, base_img)
c.im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)); c.d = ImageDraw.Draw(c.im)

# --- the dart, and one bee that has come in with the light ----------------------------------------
p0, p1 = (300, 236), (226, 352)
c.line([p0, p1], K, 3.2); c.line([p0, p1], Y, 1.8)
dx, dy = p1[0] - p0[0], p1[1] - p0[1]; ln = math.hypot(dx, dy); dx, dy = dx / ln, dy / ln
c.poly([(p1[0] + dx * 9, p1[1] + dy * 9), (p1[0] - dy * 5 - dx * 5, p1[1] + dx * 5 - dy * 5), (p1[0] + dy * 5 - dx * 5, p1[1] - dx * 5 - dy * 5)], fill=Y, outline=K, w=0.8)
for k in range(4):
    q = (p0[0] + dx * k * 5, p0[1] + dy * k * 5)
    c.line([(q[0] - dy * 6 - dx * 5, q[1] + dx * 6 - dy * 5), q, (q[0] + dy * 6 - dx * 5, q[1] - dx * 6 - dy * 5)], Y, 1.2)
bee(c, 118, 300, 30, 0.5, body=Y, stripe=K, wing=W, line=K)
c.save(vote=False)

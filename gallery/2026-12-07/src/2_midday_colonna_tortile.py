# Midday — "Colonna Tortile". One of the four twisted bronze columns of the Baldacchino
# (1624-33), shaded per pixel as a helical solid: spiral flutes below, laurel above, then
# dithered in black/red/yellow/white. Behind it a red damask of Barberini bees and suns;
# above, the canopy's lambrequins; below, the marble plinth with the three-bee shield.
import math, random
from lib import *
random.seed(1633); rng = np.random.default_rng(1633)
c = Canvas(R)

# --- damask ground ---------------------------------------------------------------------------
def ogee(cx, cy, w, h):
    pts = []
    for i in range(41):
        t = i / 40; y = cy - h + 2 * h * t; x = w * math.sin(math.pi * t) ** 1.0 * (0.55 + 0.45 * math.sin(math.pi * t))
        pts.append((cx + x, y))
    return pts
CW, CH = 66, 84
for row in range(-1, 15):
    for col in range(-1, 8):
        cx = col * CW + (CW / 2 if row % 2 else 0); cy = row * CH / 2 + 30
        r_ = ogee(cx, cy, CW / 2 - 2, CH / 2 - 2); l_ = [(2 * cx - x, y) for x, y in r_]
        c.line(r_, K, 0.9); c.line(l_, K, 0.9)
        c.line([(cx + (x - cx) * 0.86, cy + (y - cy) * 0.86) for x, y in r_], K, 0.4); c.line([(cx + (x - cx) * 0.86, cy + (y - cy) * 0.86) for x, y in l_], K, 0.4)
        if (row + col) % 2 == 0:
            bee(c, cx, cy + 1, 26, 0, body=R, stripe=K, wing=R, line=K)
        else:
            c.circle(cx, cy, 6.5, outline=K, w=0.9); c.circle(cx, cy, 2.2, fill=K)
            for i in range(16):
                a = math.pi * i / 8; L = 15 if i % 2 == 0 else 11
                p = [(cx + (8 + (L - 8) * t) * math.cos(a + (0.18 * math.sin(t * 6.3) if i % 2 else 0)), cy + (8 + (L - 8) * t) * math.sin(a + (0.18 * math.sin(t * 6.3) if i % 2 else 0))) for t in [k / 6 for k in range(7)]]
                c.line(p, K, 0.8)
        for sy in (-1, 1): c.circle(cx, cy + sy * (CH / 2 - 2), 2.2, fill=K)

# --- the column, per pixel -------------------------------------------------------------------
Hh, Wd = HH * S, WW * S
yy, xx = np.mgrid[0:Hh, 0:Wd].astype(np.float32) / S
Y0, Y1, CXc, R0, AMP, TURNS = 96.0, 492.0, 200.0, 47.0, 17.0, 4.0
t = np.clip((yy - Y0) / (Y1 - Y0), 0, 1); tt = 1 - t                       # tt: 0 at base, 1 at top
phi = 2 * math.pi * TURNS * tt + 0.6
rad = R0 * (1 - 0.16 * tt)
xc = CXc + AMP * np.sin(phi); zc = AMP * np.cos(phi)
u = (xx - xc) / rad; inside = (np.abs(u) < 1) & (yy >= Y0) & (yy <= Y1)
u = np.clip(u, -0.9999, 0.9999); th = np.arcsin(u)
z = zc + rad * np.cos(th)
# ornament: flutes on the lower third, laurel with berries above, three ring bands
ang = th + phi                                                             # angle fixed to the twisting surface
fl = 1.9 * np.cos(11 * ang + 5.0 * tt * 2 * math.pi) 
arc = (th + 0.22 * phi) * rad; v = (Y1 - yy)
def leaves(arc, v, sx=21.0, sy=30.0):
    row = np.floor(v / sy); a2 = arc + (row % 2) * sx / 2 + v * 0.35
    lx = (a2 / sx - np.floor(a2 / sx) - 0.5) * sx; ly = (v / sy - row - 0.5) * sy
    sgn = np.where(np.floor(a2 / sx) % 2 == 0, 1.0, -1.0)
    lxr = lx * 0.85 + sgn * ly * 0.30; lyr = ly - sgn * lx * 0.30
    d = (lxr / 8.0) ** 2 + (lyr / 16.0) ** 2
    leaf = np.clip(1 - d, 0, 1) ** 0.6 * 4.2 - np.exp(-(lxr / 1.1) ** 2) * (d < 1) * 2.0
    berry = np.clip(1 - ((lx - sx / 2 * 0.9 * sgn) ** 2 + (ly + 9) ** 2) / 7.0, 0, 1) ** 0.5 * 2.6
    return np.maximum(leaf, berry)
lf = leaves(arc, v)
bump = np.where(tt < 0.33, fl, lf)
for tb in (0.0, 0.33, 0.665, 1.0):                                          # astragals
    bump = np.where(np.abs(tt - tb) < 0.012, 4.0 * np.sqrt(np.clip(1 - ((tt - tb) / 0.012) ** 2, 0, 1)) + 1.5, bump)
z = z + bump * np.cos(th) ** 0.5
gy, gx = np.gradient(z, 1.0 / S)
n = np.stack([-gx, -gy, np.ones_like(z)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
L = np.array([-0.55, -0.50, 0.67]); L /= np.linalg.norm(L)
diff = np.clip((n * L).sum(-1), 0, 1)
hv = L + np.array([0, 0, 1.0]); hv /= np.linalg.norm(hv)
spec = np.clip((n * hv).sum(-1), 0, 1) ** 22
rim = np.clip((n * np.array([0.8, 0.1, 0.3])).sum(-1), 0, 1) ** 3 * 0.25  # warm bounce from the right
tone = np.clip(0.06 + 0.78 * diff + 0.75 * spec + rim, 0, 1)
ramp_x = [0, 0.22, 0.48, 0.80, 1.0]
ramp = np.array([[0, 0, 0], [70, 12, 8], [200, 80, 10], [245, 212, 0], [255, 255, 230]], np.float32)
col = np.stack([np.interp(tone, ramp_x, ramp[:, k]) for k in range(3)], -1)
a = np.asarray(c.im).astype(np.float32).copy()
sh = blur(inside.astype(np.float32), 5 * S); sh = np.roll(np.roll(sh, 9 * S, 1), 5 * S, 0)   # cast shadow on the cloth
a = a * (1 - 0.75 * np.clip(sh * 1.3, 0, 1))[..., None]
a[inside] = col[inside]
edge = inside & ~(np.roll(inside, S, 1) & np.roll(inside, -S, 1)); a[edge] = 0
c.im = Image.fromarray(a.astype(np.uint8)); c.d = ImageDraw.Draw(c.im)

# bees walking the laurel
for (bx, by, ba) in [(212, 180, 0.7), (186, 300, -2.2), (216, 262, 2.6)]:
    bee(c, bx, by, 25, ba, body=K, stripe=Y, wing=W, line=K)

# --- capital and canopy ---------------------------------------------------------------------
def scroll(cx, cy, r, sx):
    pts = [(cx + sx * (r * (1 - k / 60)) * math.cos(k / 60 * 3.2 * math.pi + 1.2), cy + (r * (1 - k / 60)) * math.sin(k / 60 * 3.2 * math.pi + 1.2)) for k in range(58)]
    c.circle(cx, cy, r + 1.5, fill=Y, outline=K, w=1.0); c.line(pts, K, 1.1); c.circle(cx, cy, 1.6, fill=K)
c.rect(152, 82, 248, 97, fill=Y, outline=K, w=1.0)
for i in range(7):                                    # acanthus row
    lx = 158 + i * 14; pts = [(lx - 7, 97), (lx - 7.5, 86), (lx - 3, 82.5), (lx, 85), (lx + 3, 82.5), (lx + 7.5, 86), (lx + 7, 97)]
    c.poly(pts, fill=Y, outline=K, w=0.8); c.line([(lx, 85.5), (lx, 97)], K, 0.6); c.line([(lx - 4, 88), (lx - 2, 96)], K, 0.4); c.line([(lx + 4, 88), (lx + 2, 96)], K, 0.4)
c.rect(146, 68, 254, 82, fill=Y, outline=K, w=1.0)
for i in range(18): 
    c.ellipse(152 + i * 5.7, 75, 2.0, 4.2, fill=W, outline=K, w=0.5)           # egg and dart
scroll(150, 74, 11, -1); scroll(250, 74, 11, 1)
c.poly([(134, 68), (266, 68), (272, 58), (128, 58)], fill=Y, outline=K, w=1.0)
c.rect(120, 40, 280, 58, fill=K); c.rect(120, 40, 280, 43, fill=Y); c.rect(120, 54, 280, 58, fill=Y, outline=K, w=0.6)
for i in range(13): c.rect(124 + i * 12.2, 46, 130 + i * 12.2, 52, fill=Y)                 # dentils
c.rect(0, 0, 400, 14, fill=K); c.rect(0, 12, 400, 16, fill=Y, outline=K, w=0.6)
for i in range(7):                                    # lambrequins with tassels, a bee on each
    x0 = -14 + i * 62; 
    if 110 < x0 + 28 < 290: continue
    flap = [(x0, 16), (x0 + 56, 16), (x0 + 56, 44), (x0 + 28, 62), (x0, 44)]
    c.poly(flap, fill=Y, outline=K, w=1.2); c.line([(x0 + 4, 19), (x0 + 52, 19), (x0 + 52, 42), (x0 + 28, 56.5), (x0 + 4, 42), (x0 + 4, 19)], R, 1.2)
    bee(c, x0 + 28, 35, 22, 0, body=K, stripe=Y, wing=W, line=K)
    c.circle(x0 + 28, 65, 3, fill=Y, outline=K, w=0.7)
    c.poly([(x0 + 25, 68), (x0 + 31, 68), (x0 + 34, 86), (x0 + 22, 86)], fill=Y, outline=K, w=0.7)
    for k in range(5): c.line([(x0 + 26 + k * 1.1, 70), (x0 + 23.5 + k * 2.3, 85)], K, 0.4)

# --- base and plinth ------------------------------------------------------------------------
for (y, hw, hgt) in [(492, 53, 7), (499, 49, 4), (503, 57, 8)]:
    c.d.rounded_rectangle([(200 - hw) * S, y * S, (200 + hw) * S, (y + hgt) * S], radius=hgt * S / 2, fill=Y, outline=K, width=S)
    c.line([(200 - hw + 5, y + 2), (200 + hw - 12, y + 2)], W, 0.9)
c.rect(132, 511, 268, 600, fill=W, outline=K, w=1.2)
c.rect(126, 511, 274, 520, fill=W, outline=K, w=1.0); c.line([(126, 516), (274, 516)], K, 0.5)
veins = vnoise((Hh, Wd), 60 * S, rng, 4)
av = np.asarray(c.im).copy(); m = (np.abs(veins - 0.5) < 0.012) & (yy > 521) & (xx > 133) & (xx < 267); av[m] = (0, 0, 0)
m2 = (np.abs(vnoise((Hh, Wd), 35 * S, rng, 3) - 0.5) < 0.008) & (yy > 521) & (xx > 133) & (xx < 267); av[m2] = B
c.im = Image.fromarray(av); c.d = ImageDraw.Draw(c.im)
c.rect(144, 528, 256, 600, outline=K, w=0.7)
sh_ = [(172, 534), (228, 534), (232, 562), (222, 584), (200, 596), (178, 584), (168, 562)]
c.poly([(x + 2.5, y + 2.5) for x, y in sh_], fill=K); c.poly(sh_, fill=B, outline=K, w=1.3)
c.line([(175, 537.5), (225, 537.5), (228.5, 562), (220, 582), (200, 592.5), (180, 582), (171.5, 562), (175, 537.5)], Y, 0.8)
bee(c, 187, 553, 20, 0); bee(c, 213, 553, 20, 0); bee(c, 200, 576, 20, 0)
for sx in (-1, 1):                                     # the crossed keys behind the shield
    c.line([(200 + sx * 40, 590), (200 + sx * 30, 566)], K, 3.4); c.line([(200 + sx * 40, 590), (200 + sx * 30, 566)], Y, 1.8)
    c.circle(200 + sx * 43, 594, 5, outline=K, w=3); c.circle(200 + sx * 43, 594, 5, outline=Y, w=1.4)
    c.rect(200 + sx * 30 - 5, 540, 200 + sx * 30 + 5, 549, fill=Y, outline=K, w=0.8)
c.save(vote=False)

"""Morning — Impression, 5 December. A harbour sunrise built from ~20,000 brush dabs,
each a pure panel colour (optical mixing). Today's real sky: thin waning crescent + Venus."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from common import *

rng = np.random.default_rng(5121926); rnd = random.Random(1926)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
HZ = 318

def ramp(y, stops):
    ys = [s[0] for s in stops]
    return np.stack([np.interp(y, ys, [s[1][c] for s in stops]) for c in range(3)], -1)

sky = ramp(yy, [(0, (.05, .14, .50)), (120, (.22, .36, .72)), (215, (.66, .62, .76)),
                (275, (.95, .72, .58)), (318, (1.0, .80, .42))])
n = smooth_noise(rng, H, W, 80, 10)[..., None]
warm = np.clip((yy - 90) / 200, 0, 1)[..., None]
sky = sky + (n - .5) * warm * np.array([.45, .10, -.35]) + (n - .5) * (1 - warm) * .18
SX, SY = 262, 262
d = np.hypot(xx - SX, yy - SY)
glow = np.exp(-(d / 55) ** 2)[..., None]
sky = sky * (1 - .55 * glow) + np.array([1.0, .62, .15]) * .55 * glow

# harbour silhouettes, two depths
far = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(far)
x = 0
while x < W:
    w = rnd.randint(10, 34); h = rnd.randint(6, 22)
    fd.rectangle([x, HZ - h, x + w, HZ], fill=255)
    if rnd.random() < .35: fd.polygon([(x, HZ - h), (x + w / 2, HZ - h - 8), (x + w, HZ - h)], fill=255)
    x += w
for cx in (28, 96, 150, 205, 318, 371):
    ht = rnd.randint(48, 78)
    fd.rectangle([cx, HZ - ht, cx + 2, HZ], fill=255)
    for i in range(14):                                   # chimney smoke drifting right
        fd.ellipse([cx + i * 5 - 3, HZ - ht - 6 - i * 2.2 - 4, cx + i * 5 + 6 + i, HZ - ht - i * 2.2 + 2], fill=120)
near = Image.new("L", (W, H), 0); nd = ImageDraw.Draw(near)
for cx, ht in ((38, 96), (62, 120), (84, 88), (118, 70)):   # tall ships at left
    nd.line([(cx, HZ), (cx, HZ - ht)], fill=255, width=2)
    for f in (.35, .6, .82):
        yw = 16 * (1 - f) + 5
        nd.line([(cx - yw, HZ - ht * f), (cx + yw, HZ - ht * f)], fill=255, width=1)
        nd.line([(cx - yw, HZ - ht * f), (cx, HZ - ht)], fill=200, width=1)
        nd.line([(cx + yw, HZ - ht * f), (cx, HZ - ht)], fill=200, width=1)
    nd.polygon([(cx - 22, HZ - 7), (cx + 24, HZ - 7), (cx + 18, HZ + 1), (cx - 18, HZ + 1)], fill=255)
for cx in (306, 338, 366):                                  # cranes at right
    ht = rnd.randint(60, 84)
    nd.line([(cx - 9, HZ), (cx, HZ - ht), (cx + 9, HZ)], fill=255, width=2)
    nd.line([(cx, HZ - ht), (cx - 30, HZ - ht + 16)], fill=255, width=2)
    nd.line([(cx - 30, HZ - ht + 16), (cx - 30, HZ - ht + 40)], fill=255, width=1)
    for k in range(1, 6): nd.line([(cx - 9 + k * 1.5, HZ - k * ht / 6), (cx + 9 - k * 1.5, HZ - (k + .5) * ht / 6)], fill=255, width=1)
nd.rectangle([286, HZ - 9, W, HZ], fill=255)
fa = np.asarray(far.filter(ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255 * .42
na = np.asarray(near.filter(ImageFilter.GaussianBlur(.6)), np.float32)[..., None] / 255 * .78
hcol = np.array([.20, .30, .62]); ncol = np.array([.10, .18, .50])
air = sky.copy()
sky = sky * (1 - fa) + hcol * fa
sky = sky * (1 - na) + ncol * na

# water: a darker, bluer mirror, broken by streaks
img = sky.copy()
ym = np.clip(HZ - (np.arange(H) - HZ) * .8, 0, HZ - 1).astype(int)
mirror = sky[ym]
depth = np.clip((yy - HZ) / (H - HZ), 0, 1)[..., None]
water = mirror * (1 - (.35 + .35 * depth)) + np.array([.14, .30, .66]) * (.35 + .35 * depth)
st = smooth_noise(rng, H, W, 36, 3)[..., None]
water = water + (st - .5) * np.array([.30, .30, .45])
st2 = smooth_noise(rng, H, W, 12, 2)
cx = SX + 5 * np.sin(yy / 8.0)
refl = (np.abs(xx - cx) < 4 + (yy - HZ) * .05) & (st2 > .5) & (yy > HZ + 4) & (yy < 560)
water[refl] = np.array([.96, .30, .08])
side = (np.abs(xx - cx) < 16 + (yy - HZ) * .16) & (st2 > .62) & (yy > HZ + 4) & ~refl
water[side] = np.array([1.0, .78, .25])
img[HZ:] = water[HZ:]
img = np.clip(img, 0, 1)

# coarse error diffusion: one cell = one dab
CW, CH = 4, 3
lo = box(img, 1) if False else img.reshape(H // CH, CH, W // CW, CW, 3).mean(axis=(1, 3))
pal = np.array([K, WH, R, Y, B], np.float32) / 255
gh, gw = lo.shape[:2]; idx = np.zeros((gh, gw), int); buf = lo.astype(np.float32).copy()
for y in range(gh):
    rng_x = range(gw) if y % 2 == 0 else range(gw - 1, -1, -1); sgn = 1 if y % 2 == 0 else -1
    for x in rng_x:
        old = buf[y, x]; w = np.array([2, 4, 3]) / 9.0
        i = int((((pal - old) ** 2) * w).sum(1).argmin()); idx[y, x] = i
        e = old - pal[i]
        if 0 <= x + sgn < gw: buf[y, x + sgn] += e * 7 / 16
        if y + 1 < gh:
            buf[y + 1, x] += e * 5 / 16
            if 0 <= x - sgn < gw: buf[y + 1, x - sgn] += e * 3 / 16
            if 0 <= x + sgn < gw: buf[y + 1, x + sgn] += e * 1 / 16
cols = [K, WH, R, Y, B]
can = Image.fromarray(snap(np.repeat(np.repeat(pal[idx] * 255, CH, 0), CW, 1)), "RGB")
dr = ImageDraw.Draw(can)
cells = [(x, y) for y in range(gh) for x in range(gw)]; rnd.shuffle(cells)
for x, y in cells:
    px = x * CW + CW / 2 + rnd.uniform(-1.5, 1.5); py = y * CH + CH / 2 + rnd.uniform(-1, 1)
    if py > HZ:
        ln = rnd.uniform(5, 10 + 6 * (py - HZ) / (H - HZ)); a = rnd.gauss(0, .05); wd = 2 if py < HZ + 60 else 3
    else:
        ln = rnd.uniform(4, 9); a = rnd.gauss(-.18, .28); wd = 3
    dx, dy = math.cos(a) * ln / 2, math.sin(a) * ln / 2
    dr.line([(px - dx, py - dy), (px + dx, py + dy)], fill=cols[idx[y, x]], width=wd)

# the definite marks, laid on top like the last strokes of a session
dr.ellipse([SX - 13, SY - 13, SX + 13, SY + 13], fill=R)
for a in (-2.4, -1.2, .3): dr.line([(SX + 15 * math.cos(a), SY + 15 * math.sin(a)), (SX + 20 * math.cos(a), SY + 20 * math.sin(a) + 1)], fill=Y, width=2)

def boat(cx, cy, s, col):
    dr.polygon([(cx - 24 * s, cy), (cx + 26 * s, cy - 1 * s), (cx + 18 * s, cy + 6 * s), (cx - 17 * s, cy + 6 * s)], fill=col)
    dr.rectangle([cx - 9 * s, cy - 17 * s, cx - 5 * s, cy], fill=col); dr.ellipse([cx - 10 * s, cy - 23 * s, cx - 4 * s, cy - 17 * s], fill=col)
    dr.polygon([(cx + 5 * s, cy), (cx + 6 * s, cy - 10 * s), (cx + 12 * s, cy - 10 * s), (cx + 13 * s, cy)], fill=col)
    dr.ellipse([cx + 6 * s, cy - 15 * s, cx + 11 * s, cy - 10 * s], fill=col)
    dr.line([(cx - 7 * s, cy - 10 * s), (cx - 30 * s, cy + 9 * s)], fill=col, width=max(1, int(2 * s)))
    for k in range(7):
        w = (22 - k * 2.6) * s; yy_ = cy + (9 + k * 4.2) * s; off = rnd.uniform(-4, 4) * s
        dr.line([(cx - w + off, yy_), (cx + w + off, yy_)], fill=col if k % 3 else B, width=max(1, int(2.5 * s)))
boat(256, 352, .42, B); boat(205, 392, .7, K); boat(132, 462, 1.15, K)

out = np.asarray(can).copy()
fm = np.asarray(far) > 200; nm = np.asarray(near) > 150
out[fm & ((yy.astype(int) % 3) != 0)] = B                   # far quay: broken blue
out[nm] = K                                                 # masts and cranes: drawn, not dabbed
rm = nm[::-1][H - 2 * HZ:][:H - HZ]                          # their reflection, in dashes
rr = np.zeros((H, W), bool); rr[HZ:HZ + rm.shape[0]] = rm
out[rr & ((yy.astype(int) % 4) < 2) & (yy < HZ + 70)] = B
MX, MY, MR = 86, 84, 19                                     # waning crescent, lit limb toward the sun
dm = np.hypot(xx - MX, yy - MY); dm2 = np.hypot(xx - (MX - 6.5), yy - (MY - 6.5))
out[(dm < MR) & (dm2 >= MR)] = WH
for a in np.arange(0, 2 * math.pi, .33):                    # earthshine, dotted
    px, py = int(MX + MR * math.cos(a)), int(MY + MR * math.sin(a))
    if math.hypot(px - (MX - 6.5), py - (MY - 6.5)) < MR: out[py, px] = WH
VX, VY = 150, 132
out[VY - 9:VY + 10, VX - 9:VX + 10][np.hypot(*np.mgrid[-9:10, -9:10]) < 9] = B
for k in range(-8, 9):
    out[VY, VX + k] = WH; out[VY + k, VX] = WH
out[VY - 2:VY + 3, VX - 2:VX + 3] = WH; out[VY - 1:VY + 2, VX - 1:VX + 2] = Y
save(out)

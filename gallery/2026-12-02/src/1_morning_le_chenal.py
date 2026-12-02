"""Morning — Le Chenal, six heures. A harbour mouth at sunrise, painted the way Seurat
painted his Channel ports: ~45,000 dabs of the six pure pigments, mixing in the eye."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from seurat import *

S = 2
w, h = W * S, H * S
rng = np.random.default_rng(1859)
HOR = 660
SX, SY = 250, 575          # the sun

yy, xx = np.mgrid[0:h, 0:w].astype(float)

def lerp(a, b, t):
    return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t[..., None]

# --- sky -------------------------------------------------------------------
t = np.clip(yy / HOR, 0, 1)
sky = lerp((120, 160, 235), (255, 248, 225), np.clip(t * 1.6, 0, 1))
sky = np.where((t > 0.62)[..., None], lerp((255, 248, 225), (255, 214, 90), np.clip((t - 0.62) / 0.38, 0, 1)), sky)
r_sun = np.hypot(xx - SX, (yy - SY) * 1.25)
glow = np.exp(-(r_sun / 190) ** 2)
sky = sky * (1 - glow[..., None] * 0.75) + np.array([255, 236, 150]) * glow[..., None] * 0.75
# rose light on the far side of the sky
rose = np.exp(-((xx - 700) / 260) ** 2 - ((yy - 470) / 120) ** 2)
sky = sky * (1 - rose[..., None] * 0.45) + np.array([250, 170, 160]) * rose[..., None] * 0.45
img = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8))

# clouds: long bars, lit yellow-white below (sun is under them), violet above
cl = Image.new('RGBA', (w, h), (0, 0, 0, 0)); cd = ImageDraw.Draw(cl)
for (cx, cy, cw, ch) in [(560, 150, 330, 30), (180, 250, 260, 24), (640, 330, 300, 26), (90, 90, 200, 22),
                         (420, 430, 360, 22), (700, 500, 220, 16), (120, 470, 200, 14), (330, 60, 180, 18)]:
    for k in range(9):
        ox = rng.normal(0, cw / 3.2); oy = rng.normal(0, ch / 4)
        rw = cw * rng.uniform(0.25, 0.5); rh = ch * rng.uniform(0.5, 1.0)
        cd.ellipse([cx + ox - rw, cy + oy - rh - 5, cx + ox + rw, cy + oy + rh - 5], fill=(150, 130, 215, 235))
    for k in range(9):
        ox = rng.normal(0, cw / 3.2); oy = rng.normal(0, ch / 4)
        rw = cw * rng.uniform(0.25, 0.5); rh = ch * rng.uniform(0.35, 0.7)
        cd.ellipse([cx + ox - rw, cy + oy - rh + 9, cx + ox + rw, cy + oy + rh + 9], fill=(255, 190, 120, 240))
img.paste(cl.filter(ImageFilter.GaussianBlur(5)), (0, 0), cl.filter(ImageFilter.GaussianBlur(5)))
d = ImageDraw.Draw(img)
d.ellipse([SX - 36, SY - 36, SX + 36, SY + 36], fill=(255, 255, 250))
d.ellipse([SX - 50, SY - 50, SX + 50, SY + 50], outline=(255, 225, 60), width=7)

# --- sea -------------------------------------------------------------------
a = np.asarray(img, float).copy()
ts = np.clip((yy - HOR) / (h - HOR), 0, 1)
sea = lerp((150, 185, 235), (25, 70, 185), np.clip(ts * 1.25, 0, 1) ** 0.8)
path = np.exp(-((xx - SX) / (34 + 0.55 * (yy - HOR))) ** 2)
ripple = 0.5 + 0.5 * np.sin(yy * 0.55 + 2.2 * np.sin(xx * 0.021 + yy * 0.013) + 1.5 * np.sin(xx * 0.05))
gl = path * (0.35 + 0.65 * ripple) * (1 - ts * 0.55)
sea = sea * (1 - gl[..., None]) + np.array([255, 232, 110]) * gl[..., None]
# long swell bands
swell = 0.5 + 0.5 * np.sin(yy * 0.085 + np.sin(xx * 0.008) * 2.0)
sea = sea * (1 - 0.16 * swell[..., None] * ts[..., None]) + np.array([40, 150, 110]) * 0.16 * swell[..., None] * ts[..., None]
m = yy >= HOR
a[m] = sea[m]
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)

# distant headland with a village and a church
d.polygon([(0, HOR), (0, 612), (60, 596), (130, 604), (190, 622), (250, 640), (330, 652), (400, HOR)], fill=(105, 110, 200))
d.polygon([(0, HOR), (0, 632), (80, 628), (170, 642), (260, 654), (330, HOR)], fill=(70, 120, 150))
for hx in range(40, 230, 26):
    hy = 628 + (hx - 40) * 0.11
    d.rectangle([hx, hy - 12, hx + 14, hy], fill=(255, 245, 225)); d.polygon([(hx - 2, hy - 12), (hx + 7, hy - 21), (hx + 16, hy - 12)], fill=(225, 80, 50))
d.rectangle([118, 588, 128, 628], fill=(255, 245, 225)); d.polygon([(116, 588), (123, 566), (130, 588)], fill=(90, 80, 170))

# far steamer on the horizon, with its smoke
d.polygon([(520, 654), (600, 654), (592, 664), (526, 664)], fill=(40, 40, 95))
d.rectangle([548, 638, 556, 654], fill=(215, 60, 45))
sm = Image.new('RGBA', (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sm)
for k in range(14):
    sd.ellipse([552 + k * 17 - 10 - k, 628 - k * 5 - 8 - k, 552 + k * 17 + 12 + k, 628 - k * 5 + 8 + k], fill=(120, 110, 190, 200 - k * 11))
smb = sm.filter(ImageFilter.GaussianBlur(4)); img.paste(smb, (0, 0), smb); d = ImageDraw.Draw(img)

def boat(x, y, s, sail, jib, hull, flag=None):
    # reflection first
    for k in range(int(26 * s)):
        yy0 = y + 8 * s + k * 5
        wob = math.sin(k * 0.9) * 7 * s
        ww = (30 - k * 0.8) * s
        if ww > 2:
            d.line([x + wob - ww, yy0, x + wob + ww * 0.6, yy0], fill=tuple(int(c * 0.8) for c in sail) if k % 3 else hull, width=3)
    d.polygon([(x - 48 * s, y - 6 * s), (x + 52 * s, y - 8 * s), (x + 38 * s, y + 9 * s), (x - 36 * s, y + 9 * s)], fill=hull)
    d.line([x - 46 * s, y - 5 * s, x + 50 * s, y - 7 * s], fill=(250, 240, 210), width=max(3, int(3 * s)))
    d.line([x, y - 6 * s, x + 3 * s, y - 150 * s], fill=(50, 40, 60), width=max(4, int(4 * s)))
    d.polygon([(x + 7 * s, y - 142 * s), (x + 7 * s, y - 16 * s), (x + 70 * s, y - 20 * s), (x + 50 * s, y - 108 * s)], fill=sail)
    d.polygon([(x + 7 * s, y - 142 * s), (x + 7 * s, y - 16 * s), (x + 26 * s, y - 17 * s), (x + 22 * s, y - 128 * s)],
              fill=tuple(min(255, int(c * 1.18 + 20)) for c in sail))
    d.polygon([(x - 4 * s, y - 136 * s), (x - 4 * s, y - 16 * s), (x - 56 * s, y - 14 * s)], fill=jib)
    if flag:
        d.polygon([(x + 3 * s, y - 150 * s), (x + 28 * s, y - 144 * s), (x + 3 * s, y - 136 * s)], fill=flag)
    # helmsman
    d.ellipse([x + 26 * s, y - 24 * s, x + 36 * s, y - 14 * s], fill=(30, 30, 80)); d.rectangle([x + 25 * s, y - 15 * s, x + 37 * s, y - 5 * s], fill=(30, 60, 150))

boat(118, 700, 0.42, (250, 245, 230), (255, 225, 150), (40, 45, 110))
boat(372, 742, 0.72, (235, 120, 50), (250, 190, 80), (35, 40, 105), flag=(220, 40, 40))

# breakwater and lighthouse
d.polygon([(800, 742), (478, 694), (470, 706), (800, 838)], fill=(245, 215, 150))
d.polygon([(800, 790), (470, 702), (470, 710), (800, 842)], fill=(105, 95, 175))
for k in range(12):                                    # masonry joints
    x0 = 500 + k * 26; y0 = 698 + (x0 - 478) * 0.149
    d.line([x0, y0, x0 - 4, y0 + (x0 - 470) * 0.14 + 6], fill=(190, 120, 90), width=3)
for k in range(9):                                     # railing posts
    x0 = 540 + k * 30; y0 = 700 + (x0 - 478) * 0.149
    d.line([x0, y0, x0, y0 - 14 - k], fill=(60, 50, 110), width=3)
d.line([540, 692, 800, 728], fill=(60, 50, 110), width=3)
LX = 500
for k in range(34):                                    # lighthouse reflection
    yy0 = 712 + k * 5; wob = math.sin(k * 0.7) * 6
    d.line([LX + wob - 12, yy0, LX + wob + 12, yy0], fill=(255, 250, 235) if k % 4 else (215, 60, 50), width=3)
d.polygon([(LX - 20, 700), (LX + 20, 700), (LX + 13, 540), (LX - 13, 540)], fill=(255, 250, 235))
d.polygon([(LX + 2, 700), (LX + 20, 700), (LX + 13, 540), (LX + 2, 540)], fill=(150, 150, 225))
for by in (590, 650):                                  # red bands
    wd = 13 + (by - 540) * 7 / 160
    d.polygon([(LX - wd, by), (LX + wd, by), (LX + wd + 1, by + 22), (LX - wd - 1, by + 22)], fill=(220, 50, 45))
d.rectangle([LX - 19, 532, LX + 19, 541], fill=(40, 40, 95))
d.rectangle([LX - 11, 508, LX + 11, 532], fill=(255, 220, 60))
d.line([LX, 508, LX, 532], fill=(40, 40, 95), width=3)
d.polygon([(LX - 15, 508), (LX + 15, 508), (LX, 486)], fill=(215, 45, 45))
d.line([LX, 486, LX, 470], fill=(40, 40, 95), width=3)
d.rectangle([LX - 4, 668, LX + 4, 700], fill=(40, 40, 95))

# gulls
for (gx, gy, gs) in [(600, 420, 1.0), (650, 392, 0.8), (560, 372, 0.7), (150, 380, 0.9), (690, 600, 0.9)]:
    d.line([gx - 16 * gs, gy - 5 * gs, gx - 6 * gs, gy - 9 * gs, gx, gy, gx + 6 * gs, gy - 9 * gs, gx + 16 * gs, gy - 5 * gs], fill=(60, 55, 120), width=4)

# big fishing boat, near
boat(610, 965, 1.25, (215, 55, 45), (240, 150, 60), (25, 30, 85), flag=(40, 60, 170))
d.line([610 - 60, 965 - 4, 610 + 64, 965 - 7], fill=(40, 150, 80), width=7)

# --- quay foreground --------------------------------------------------------
QY = lambda x: 1052 + x * 0.085
d.polygon([(0, QY(0)), (800, QY(800)), (800, 1200), (0, 1200)], fill=(245, 205, 130))
d.polygon([(0, QY(0)), (800, QY(800)), (800, QY(800) + 14), (0, QY(0) + 14)], fill=(255, 240, 200))
for k in range(1, 5):                                  # courses of stone
    d.line([0, QY(0) + 14 + k * 30, 800, QY(800) + 14 + k * 27], fill=(200, 130, 100), width=3)
    for q in range(12):
        x0 = (q * 71 + k * 37) % 800
        y0 = QY(x0) + 14 + (k - 1) * 29
        d.line([x0, y0, x0 - 3, y0 + 29], fill=(200, 130, 100), width=3)
# long morning shadows across the quay, thrown away from the sun
def shadow(x, y, lx, wd):
    d.polygon([(x - wd, y), (x + wd, y), (x + lx + wd * 2, y + 110), (x + lx - wd, y + 110)], fill=(110, 105, 190))
for bx in (90, 470, 730):
    shadow(bx, QY(bx) + 26, (bx - SX) * 0.5, 13)
    d.rounded_rectangle([bx - 13, QY(bx) - 14, bx + 13, QY(bx) + 28], 6, fill=(35, 35, 90))
    d.ellipse([bx - 18, QY(bx) - 24, bx + 18, QY(bx) - 4], fill=(35, 35, 90))
    d.ellipse([bx - 14, QY(bx) - 22, bx - 2, QY(bx) - 12], fill=(250, 200, 90))
# mooring rope from bollard to boat
pts = [(470 + k * 9, QY(470) - 6 - 64 * (k / 12) + 26 * math.sin(k / 12 * math.pi)) for k in range(13)]
d.line(pts, fill=(60, 45, 80), width=4)
# coiled rope and a lobster pot
for r in (26, 19, 12, 5):
    d.ellipse([300 - r * 1.6, 1128 - r * 0.6, 300 + r * 1.6, 1128 + r * 0.6], outline=(170, 90, 50), width=4)
d.rounded_rectangle([350, 1092, 420, 1140], 16, fill=(215, 150, 70))
for k in range(6):
    d.line([356 + k * 12, 1094, 356 + k * 12, 1138], fill=(120, 60, 50), width=3)
d.line([352, 1116, 418, 1116], fill=(120, 60, 50), width=3)
# the angler, sitting on the quay edge, feet over the water
ax, ay = 205, QY(205) + 2
shadow(ax + 4, ay + 16, -30, 16)
d.polygon([(ax - 18, ay + 8), (ax + 18, ay + 8), (ax + 14, ay - 46), (ax - 12, ay - 46)], fill=(30, 60, 160))
d.ellipse([ax - 11, ay - 68, ax + 11, ay - 46], fill=(240, 180, 140))
d.ellipse([ax - 20, ay - 74, ax + 20, ay - 62], fill=(250, 215, 90)); d.ellipse([ax - 10, ay - 82, ax + 10, ay - 64], fill=(250, 215, 90))
d.polygon([(ax - 16, ay + 4), (ax + 16, ay + 4), (ax + 20, ay + 22), (ax - 20, ay + 22)], fill=(40, 40, 95))
d.line([ax + 10, ay - 30, ax + 110, ay - 150], fill=(60, 45, 80), width=4)
d.line([ax + 110, ay - 150, ax + 118, ay - 96 + 40], fill=(60, 45, 80), width=2)

# --- to dabs ----------------------------------------------------------------
T = to_target(img, blur=1.0)
# a little chroma push: the six pigments are loud, the scene should be too
mean = T.mean(-1, keepdims=True)
T = np.clip(mean + (T - mean) * 1.35, 0, 255)
T, band = complement_border(T, width=13)
hor1, sx1, sy1 = HOR / S, SX / S, SY / S

def flow(x, y):
    if x < 13 or x > W - 13:
        return math.pi / 2
    if y < hor1:
        dx, dy = x - sx1, y - sy1
        r = math.hypot(dx, dy)
        ring = math.atan2(dy, dx) + math.pi / 2
        k = math.exp(-r / 150)
        return ring * k + 0.12 * math.sin(x * 0.03 + y * 0.02) * (1 - k)
    if y > QY(x * S) / S:
        return 0.09
    return 0.0

out = stipple(T, spacing=2.0, length=2.8, width=2, flow=flow, seed=2, fleck=0.02, jitter=0.35)
save(out)

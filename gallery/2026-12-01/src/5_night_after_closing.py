# Night (22:00) — "Ten o'clock, after closing". Black in charge; blue moonlight, one yellow torch.
# The nave with the lights off. The gilded clock glows at ten in the great lunette, stars behind
# the glazing bars; statues wait in the dark; a night guard's torch finds the white bear
# (a nod to Pompon's, which lives here). One green SORTIE sign, as there always is.
import math, random
import numpy as np
from PIL import Image
from common import *
random.seed(2200); rng = np.random.default_rng(2200)
X, Yg = grid()
c = C(K)
LX, LY, LR = 200, 262, 186                    # lunette centre (on its sill) and radius

# ---- vault, barely seen: coffers as blue line, a rosette dot in each ------------------------------------------
for ring in range(1, 5):
    r0 = LR + 8 + (ring - 1)*34 + (ring - 1)**2*5; r1 = LR + 8 + ring*34 + ring**2*5
    n = 14
    for k in range(n + 1):
        c.line([pol(LX, LY, r0, -90 + 180*k/n), pol(LX, LY, r1, -90 + 180*k/n)], B, w=1)
    c.arc(LX, LY, r1, 180, 360, B, w=1)
    for k in range(n):
        a = -90 + 180*(k + 0.5)/n; rm = (r0 + r1)/2
        px, py = pol(LX, LY, rm, a)
        if 0 < px < 400 and 0 < py < LY:
            s = 2.2 + ring*1.2
            c.circ(px, py, s, outline=B, w=1); c.circ(px, py, 1, fill=B)
            if (k + ring) % 5 == 0: c.circ(px, py, 1.2, fill=Y)        # a little gilt catching the light

# ---- the lunette: night sky behind glazing bars ---------------------------------------------------------------
dist = np.hypot(X - LX, Yg - LY)
lun = (dist < LR) & (Yg < LY)
m = c.mask(); m.im.paste(Image.fromarray((lun*255).astype(np.uint8)))
tone = 0.20 + 0.34*np.clip((Yg - 80)/(LY - 80), 0, 1)**1.4 + 0.05*np.sin(X/37 + Yg/19)
c.tone(m, tone, [K, B, B])
for i in range(150):
    a = random.uniform(-90, 90); r = LR*math.sqrt(random.random())
    px, py = pol(LX, LY, r, a); mag = random.random()
    if mag > 0.93: c.line([(px - 2.5, py), (px + 2.5, py)], Wh, w=1); c.line([(px, py - 2.5), (px, py + 2.5)], Wh, w=1)
    elif mag > 0.6: c.rect(px, py, px + 1.4, py + 1.4, fill=Wh)
    else: c.rect(px, py, px + 1, py + 1, fill=Wh if mag > 0.25 else Y)
# Orion, rising — it is December
ori = [(-38, -84), (-8, -92), (-26, -62), (-21, -59), (-16, -56), (-34, -30), (-2, -36)]
ox, oy = 296, 252
for i, (dx, dy) in enumerate(ori):
    c.circ(ox + dx, oy + dy, 1.9 if i in (0, 6) else 1.3, fill=R if i == 0 else Wh)
# bars
for k in range(1, 16):
    c.line([(LX, LY), pol(LX, LY, LR, -90 + 180*k/16)], K, w=2 if k % 4 == 0 else 1.2)
for r in (62, 104, 146): c.arc(LX, LY, r, 180, 360, K, w=1.6)
c.arc(LX, LY, LR, 180, 360, B, w=2); c.arc(LX, LY, LR + 4, 180, 360, B, w=1)

# ---- the clock, lit from within: ten o'clock --------------------------------------------------------------------
kx, ky, kr = 200, 158, 40
halo = np.exp(-((np.hypot(X - kx, Yg - ky) - kr)/26.0).clip(0, None))
mh = (np.hypot(X - kx, Yg - ky) < kr + 46) & lun
hal = ramp(np.clip(halo*0.5, 0, 1), [K, Y]); arr = c.arr().copy()
sel = mh & (hal == np.array(Y, np.uint8)).all(-1); arr[sel] = Y; c = C(arr)
for dx, dy, r in ((0, -kr - 9, 13), (-kr - 6, 16, 12), (kr + 6, 16, 12), (0, kr + 8, 11)):   # gilded cartouche lobes
    c.circ(kx + dx, ky + dy, r + 1.5, fill=K); c.circ(kx + dx, ky + dy, r, outline=Y, w=1.5); c.circ(kx + dx, ky + dy, r*0.45, fill=Y)
c.circ(kx, ky, kr + 7, fill=K); c.circ(kx, ky, kr + 5, outline=Y, w=2.4); c.circ(kx, ky, kr, fill=Y)
c.circ(kx, ky, kr - 3, outline=K, w=1); c.circ(kx, ky, kr - 13, outline=K, w=1)
ROM = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
f = font("cal", 8.5)
for n, s in enumerate(ROM):
    g = Image.new("L", (int(f.getlength(s)) + 8, 12*S), 0); gd = ImageDraw.Draw(g); gd.fontmode = "1"
    gd.text((g.width/2, g.height/2), s, font=f, fill=255, anchor="mm")
    g = g.rotate(-n*30, expand=True, resample=Image.NEAREST); px, py = pol(kx, ky, kr - 8, n*30)
    c.im.paste(K, (int(px*S - g.width/2), int(py*S - g.height/2)), g)
for i in range(60): c.line([pol(kx, ky, kr - 13, i*6), pol(kx, ky, kr - (16.5 if i % 5 == 0 else 14.5), i*6)], K, w=1)
hand(c, kx, ky, 0, kr - 6, 2.0, K, 0.22); hand(c, kx, ky, 300, kr - 17, 3.0, K, 0.25); c.circ(kx, ky, 3, fill=K); c.circ(kx, ky, 1.2, fill=R)

# ---- end wall and arcades, in moon-blue line -----------------------------------------------------------------
for y, w in ((LY + 1, 2), (LY + 9, 1), (LY + 26, 1), (LY + 30, 1.6)):
    c.line([(0, y), (400, y)], B, w=w)
for x in range(4, 400, 8): c.rect(x, LY + 11, x + 4, LY + 16, fill=B)                    # dentils
for x in range(20, 400, 40): c.circ(x, LY + 21, 2.2, outline=B, w=1)
FL = 452                                       # where wall meets floor
for cx_, hw in ((200, 46), (70, 30), (330, 30)):
    top = LY + 78 if hw > 40 else LY + 98
    pts = [(cx_ - hw, FL)] + [(cx_ - hw*math.cos(t), top - hw*math.sin(t)) for t in np.linspace(0, math.pi, 25)] + [(cx_ + hw, FL)]
    c.line(pts, B, w=1.4)
    c.line([(cx_ - hw - 5, FL)] + [(cx_ - (hw + 5)*math.cos(t), top - (hw + 5)*math.sin(t)) for t in np.linspace(0, math.pi, 25)] + [(cx_ + hw + 5, FL)], B, w=1)
    c.poly([(cx_ - 4, top - hw - 9), (cx_ + 4, top - hw - 9), (cx_ + 3, top - hw + 2), (cx_ - 3, top - hw + 2)], fill=B)
for row in range(8):                           # stone courses, very faint
    y = LY + 40 + row*20
    for x in range(-10 + (row % 2)*20, 400, 40):
        if not any(abs(x - cx_) < hw + 8 and y > LY + 60 for cx_, hw in ((200, 46), (70, 30), (330, 30))):
            c.line([(x, y), (x + 9, y)], B, w=1); c.line([(x, y), (x, y + 5)], B, w=1)
# SORTIE
c.rect(182, LY + 40, 218, LY + 52, fill=G); c.text(200, LY + 46, "SORTIE", font("sansb", 7.4), Wh)
gl = (np.hypot((X - 200)/34.0, (Yg - LY - 46)/16.0) < 1) & ~((np.abs(X - 200) < 18) & (np.abs(Yg - LY - 46) < 6))
c.tone(gl, 0.16, [K, G])
# framed pictures in the side arches, sleeping
for cx_ in (70, 330):
    c.rect(cx_ - 15, LY + 118, cx_ + 15, LY + 158, outline=Y, w=1.4)
    mm = c.mask(); mm.rect(cx_ - 12, LY + 121, cx_ + 12, LY + 155, fill=255); c.tone(mm, 0.3, [K, R] if cx_ < 200 else [K, G])

# ---- floor: moonlight through the lunette, thrown as a fan ---------------------------------------------------
fx, fy = 200, FL + 6
fd = np.hypot((X - fx)/215.0, (Yg - fy)/150.0)
fan = (Yg > FL) & (fd < 1)
ftone = np.clip(0.62 - 0.45*fd, 0, 1)
fa = np.degrees(np.arctan2(Yg - fy, X - fx))
bars = (np.abs(((fa/11.25) % 1) - 0.5) > 0.44) | (np.abs(((fd/0.26) % 1) - 0.5) > 0.46)
c.tone(fan & ~bars, ftone, [K, B, Wh])
c.line([(0, FL), (400, FL)], B, w=1.4)
for i in range(-9, 10):                        # floor joints
    c.line([(200 + i*26, FL), (200 + i*70, 600)], K, w=1)

# ---- statues waiting in the dark -----------------------------------------------------------------------------
def statue(x, y, h, pose, tone_):
    mm = c.mask(); person(mm, x, y - h*0.22, h, 255, pose); mm.rect(x - h*0.2, y - h*0.22, x + h*0.2, y, fill=255)
    c.tone(mm, tone_, [K, B]); c.line([(x - h*0.2, y - h*0.22), (x + h*0.2, y - h*0.22)], B, w=1)
    c.line([(x - h*0.2, y - h*0.22), (x - h*0.2, y)], B, w=1); c.line([(x + h*0.2, y - h*0.22), (x + h*0.2, y)], B, w=1)
    c.line([(x - h*0.085, y - h*1.2), (x - h*0.075, y - h*0.9)], B, w=1)       # one moonlit edge
statue(22, 470, 74, 0, 0.5); statue(122, 462, 58, 1, 0.42); statue(376, 474, 78, 1, 0.5); statue(282, 462, 56, 0, 0.42)

# ---- the guard's torch, and the bear --------------------------------------------------------------------------
gx, gy, gh = 352, 588, 132
hx, hy = gx - 26, gy - gh*0.50                  # torch in hand
tx, ty, tr = 150, 498, 62                        # where the beam lands
ax = np.arctan2(ty - hy, tx - hx); d = np.hypot(X - hx, Yg - hy); aa = np.arctan2(Yg - hy, X - hx)
da = np.abs(np.angle(np.exp(1j*(aa - ax))))
L = math.hypot(tx - hx, ty - hy); spread = math.atan2(tr, L)
beam = (da < spread) & (d < L + 30) & (d > 6)
c.tone(beam, np.clip(0.6*np.clip(1 - da/spread, 0, 1)**0.6*(0.45 + 0.55*d/L), 0, 1), [K, Y])
BEAR = [(0, 52), (6, 45), (20, 39), (30, 33), (34, 28), (39, 33), (60, 29), (95, 17), (135, 13), (175, 19), (198, 36),
        (205, 58), (202, 82), (207, 102), (205, 113), (188, 115), (181, 112), (179, 92), (171, 77), (160, 82), (158, 113),
        (140, 114), (139, 96), (135, 79), (110, 79), (92, 77), (90, 97), (92, 113), (74, 115), (70, 110), (70, 92), (66, 77),
        (56, 85), (48, 111), (30, 113), (27, 107), (38, 96), (42, 74), (40, 64), (30, 61), (14, 61), (4, 59)]
bs, bx0, by0 = 1.16, 34, 420
bear = chaikin([(bx0 + x*bs, by0 + y*bs) for x, y in BEAR], 3)
base_y = by0 + 115*bs
# plinth
c.rect(bx0 - 14, base_y - 1, bx0 + 205*bs + 22, base_y + 20, fill=K)
mm = c.mask(); mm.rect(bx0 - 14, base_y - 1, bx0 + 205*bs + 22, base_y + 20, fill=255)
c.tone(mm, np.clip(0.75 - np.hypot(X - tx, Yg - ty)/150.0, 0.12, 1), [B, Y, Wh])
c.rect(bx0 - 14, base_y - 1, bx0 + 205*bs + 22, base_y + 20, outline=K, w=1)
c.rect(bx0 + 96, base_y + 5, bx0 + 150, base_y + 15, fill=K); c.text(bx0 + 123, base_y + 10, "OURS BLANC", font("sansb", 5.6), Y)
mb = c.mask(); mb.poly(bear, fill=255)
spot = np.clip(1.15 - np.hypot(X - tx, Yg - ty)/(tr*1.25), 0, 1)
form = np.clip((Yg - by0 - 10)/(110*bs), 0, 1)                 # darker toward the belly and legs
btone = np.clip(0.30 + 0.75*spot - 0.30*form**2, 0.08, 1)
c.tone(mb, btone, [B, Wh, Wh])
# drawn form: far legs in shade, eye, nose, ear, the line of the shoulder
far = c.mask()
far.poly(chaikin([(bx0 + x*bs, by0 + y*bs) for x, y in [(171, 77), (160, 82), (158, 113), (140, 114), (139, 96), (135, 79)]], 2), fill=255)
far.poly(chaikin([(bx0 + x*bs, by0 + y*bs) for x, y in [(66, 77), (56, 85), (48, 111), (30, 113), (27, 107), (38, 96), (42, 74)]], 2), fill=255)
c.tone(far, 0.45, [B, K])
c.circ(bx0 + 17*bs, by0 + 47*bs, 1.6, fill=K); c.ell(bx0 + 2.5*bs, by0 + 54*bs, 2.6, 2.2, fill=K)
c.line([(bx0 + 5*bs, by0 + 59*bs), (bx0 + 16*bs, by0 + 58*bs)], K, w=1)
c.line(chaikin([(bx0 + 62*bs, by0 + 34*bs), (bx0 + 72*bs, by0 + 50*bs), (bx0 + 70*bs, by0 + 74*bs)], 2, closed=False), B, w=1)
c.line(chaikin([(bx0 + 150*bs, by0 + 30*bs), (bx0 + 168*bs, by0 + 48*bs), (bx0 + 172*bs, by0 + 76*bs)], 2, closed=False), B, w=1)
c.line(bear + [bear[0]], K, w=1)
# the guard: cap, coat, keys; rim-lit by his own torch
for dx in (-1.4, 0):
    person(c, gx + dx, gy, gh, Y if dx else K, 0)
person(c, gx + 1.2, gy, gh, B, 0); person(c, gx + 2.6, gy, gh, K, 0)
c.rect(gx - 9, gy - gh - 2, gx + 14, gy - gh + 5, fill=K); c.line([(gx - 14, gy - gh + 5), (gx + 12, gy - gh + 5)], Y, w=1.4)   # cap
c.line([(gx - 12, gy - gh*0.76), (hx + 4, hy + 2)], K, w=7); c.line([(gx - 14, gy - gh*0.77), (hx + 3, hy)], Y, w=1.2)        # arm
c.poly([(hx + 8, hy - 3), (hx - 6, hy - 6), (hx - 8, hy + 3), (hx + 7, hy + 4)], fill=Wh); c.circ(hx - 7, hy - 1.5, 4.5, fill=Y)  # torch
c.circ(gx + 16, gy - gh*0.42, 3, outline=Y, w=1); c.line([(gx + 16, gy - gh*0.40), (gx + 15, gy - gh*0.33)], Y, w=1); c.line([(gx + 17, gy - gh*0.40), (gx + 19, gy - gh*0.34)], Y, w=1)
finish(c)

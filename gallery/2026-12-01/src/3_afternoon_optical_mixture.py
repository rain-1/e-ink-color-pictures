# Afternoon (14:00) — "Two o'clock, optical mixture". Full palette, green and blue in charge.
# What the old station now holds: a divisionist river picture, painted the way Seurat said to —
# small dabs of pure colour that mix in the eye — which is also exactly how this panel works.
# A smooth target scene (river, poplars, a train on a viaduct, a white village clock at two)
# is error-diffused on a coarse grid, and every cell becomes one oriented brush dab.
# Not a copy of any painting. Thin gilded frame around it.
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from common import *
random.seed(1886); rng = np.random.default_rng(1886)
fK, fW, fR, fY, fB, fG = [np.array(v, float) for v in (K, Wh, R, Y, B, G)]
def mix(**kw):
    tot = sum(kw.values()); base = dict(k=fK, w=fW, r=fR, y=fY, b=fB, g=fG)
    return tuple(int(v) for v in sum(base[k]*a for k, a in kw.items())/tot)

# ---- target scene, drawn smooth at 2x --------------------------------------------------------------------
TS = 2; TW, TH = 352*TS, 552*TS
T = Image.new("RGB", (TW, TH), mix(w=7, b=3)); d = ImageDraw.Draw(T)
def sc(pts): return [(x*TS, y*TS) for x, y in pts]
HZ = 250
# sky: paler toward the horizon, warm low down
for y in range(0, HZ):
    t = y/HZ
    d.rectangle([0, y*TS, TW, y*TS+TS], fill=mix(w=4 + 4*t, b=6 - 3.4*t, y=0.1 + 1.6*t*t))
# cumulus
def cloud(cx, cy, s):
    for k in range(9):
        ox = (k - 4)*s*0.42 + random.uniform(-3, 3); r = s*(0.55 + 0.5*math.sin(k*1.3 + 1)**2)
        d.ellipse(sc([(cx+ox-r, cy-r*0.8), (cx+ox+r, cy+r*0.55)]), fill=mix(w=9, y=1))
    d.ellipse(sc([(cx - s*2.2, cy), (cx + s*2.2, cy + s*0.6)]), fill=mix(w=5, b=3, r=1))
cloud(110, 60, 26); cloud(236, 30, 16)
# far hills and the village with its clock tower
d.polygon(sc([(0, HZ)] + [(x, HZ - 22 - 16*math.sin(x/70 + 1) - 8*math.sin(x/23)) for x in range(0, 353, 4)] + [(352, HZ)]), fill=mix(b=5, w=4, g=2))
d.polygon(sc([(0, HZ)] + [(x, HZ - 8 - 9*math.sin(x/45 + 4)) for x in range(0, 353, 4)] + [(352, HZ)]), fill=mix(g=5, b=2, y=3, w=1))
TX, TY = 176, HZ - 132         # the village clock tower, behind the viaduct
d.rectangle(sc([(TX-10, TY), (TX+10, HZ-6)]), fill=mix(w=9, y=1))
d.rectangle(sc([(TX+4, TY), (TX+10, HZ-6)]), fill=mix(w=4, b=5, r=1))
d.polygon(sc([(TX-12, TY), (TX, TY-34), (TX+12, TY)]), fill=mix(b=5, k=4, r=1))
for hx, hw, hh in ((196, 22, 18), (224, 18, 12)):
    d.rectangle(sc([(hx, HZ-84-hh), (hx+hw, HZ-60)]), fill=mix(w=8, y=2))
    d.polygon(sc([(hx-2, HZ-84-hh), (hx+hw/2, HZ-96-hh), (hx+hw+2, HZ-84-hh)]), fill=mix(r=8, y=2))
# viaduct across the river with a train
VYT = HZ - 64
d.rectangle(sc([(128, VYT), (352, HZ+4)]), fill=mix(w=7, y=3))
d.rectangle(sc([(128, VYT+10), (352, VYT+13)]), fill=mix(b=5, k=3, w=2))
for ax in range(128, 352, 44):
    x0, x1 = ax+12, ax+44
    d.rectangle(sc([(x0, VYT+34), (x1, HZ+4)]), fill=mix(g=4, b=3, y=2, w=2)); d.pieslice(sc([(x0, VYT+18), (x1, VYT+50)]), 180, 360, fill=mix(w=5, b=3, g=2))
    d.rectangle(sc([(x0, VYT+34), (x1, HZ-22)]), fill=mix(w=5, b=3, g=2))
    d.arc(sc([(x0, VYT+18), (x1, VYT+50)]), 180, 300, fill=mix(b=5, k=4, w=1), width=5*TS)
    d.rectangle(sc([(x0, VYT+34), (x0+5, HZ+4)]), fill=mix(b=5, k=4, w=1))
for k, cx in enumerate(range(134, 290, 38)):          # carriages
    d.rectangle(sc([(cx, VYT-17), (cx+34, VYT-1)]), fill=mix(r=10)); d.rectangle(sc([(cx+3, VYT-14), (cx+31, VYT-8)]), fill=mix(y=7, w=3))
    d.rectangle(sc([(cx, VYT-19), (cx+34, VYT-17)]), fill=mix(k=9, b=1))
lx = 290
d.rectangle(sc([(lx, VYT-15), (lx+46, VYT-1)]), fill=mix(k=10)); d.rectangle(sc([(lx, VYT-23), (lx+15, VYT-1)]), fill=mix(k=10))
d.rectangle(sc([(lx+35, VYT-27), (lx+41, VYT-14)]), fill=mix(k=10)); d.ellipse(sc([(lx+22, VYT-20), (lx+30, VYT-13)]), fill=mix(y=8, r=2))
for k in range(1, 8):                                   # steam, trailing back
    r = 6 + k*1.6; d.ellipse(sc([(lx+38 - k*17 - r, VYT-34 - k*9.5 - r*0.75), (lx+38 - k*17 + r, VYT-34 - k*9.5 + r*0.75)]), fill=mix(w=10))
# river
for y in range(HZ, 470):
    t = (y - HZ)/220
    d.rectangle([0, y*TS, TW, y*TS+TS], fill=mix(w=4.5 - 2.5*t, b=4.5 + 4*t, g=0.8 + 0.8*t, y=0.8*(1-t)))
# reflections: tower, piers, far bank

for ax in range(128, 352, 44): d.rectangle(sc([(ax, HZ+4), (ax+12, HZ+46)]), fill=mix(w=7, y=3))
d.rectangle(sc([(0, HZ), (352, HZ+5)]), fill=mix(g=5, b=4, k=1))
# sun-glitter path
for k in range(90):
    y = HZ + 8 + k*2.3; w = 3 + k*0.26; x = 236 + 26*math.sin(k*0.9) + random.uniform(-8, 8)
    d.rectangle(sc([(x - w, y), (x + w, y + 1.4)]), fill=mix(w=8, y=4))
# a sailing boat and a rowing boat
bx, by = 150, 352
d.polygon(sc([(bx-22, by), (bx+24, by), (bx+17, by+8), (bx-16, by+8)]), fill=mix(k=7, r=3))
d.polygon(sc([(bx-2, by-2), (bx-2, by-58), (bx+25, by-4)]), fill=mix(w=10)); d.polygon(sc([(bx-5, by-2), (bx-5, by-46), (bx-22, by-4)]), fill=mix(w=7, y=3))
d.polygon(sc([(bx-2, by+10), (bx-2, by+50), (bx+20, by+12)]), fill=mix(w=8, b=2))
d.polygon(sc([(250, 318), (282, 318), (277, 323), (255, 323)]), fill=mix(r=8, k=2)); d.ellipse(sc([(262, 308), (268, 318)]), fill=mix(k=8, b=2))
# poplars on the left bank, with reflections
def poplar(x, base, h, w, dark=False):
    body = mix(g=6, y=2.5, k=1.5) if not dark else mix(g=5, b=3, k=3)
    d.ellipse(sc([(x-w, base-h), (x+w, base+4)]), fill=body)
    d.ellipse(sc([(x-w, base-h), (x+w*0.1, base+4)]), fill=mix(g=4, b=3, k=3))
    d.ellipse(sc([(x+w*0.25, base-h*0.9), (x+w*0.85, base-h*0.15)]), fill=mix(y=6, g=4))
    d.ellipse(sc([(x-w, base), (x+w, base+h*0.7)]), fill=mix(g=4, b=4, k=2))        # reflection
    d.rectangle(sc([(x-1.5, base-8), (x+1.5, base+2)]), fill=mix(k=8, r=2))
for i, (x, h, w) in enumerate(((24, 210, 15), (56, 232, 17), (90, 196, 14), (118, 170, 12), (142, 148, 10))):
    poplar(x, 276 - i*4, h, w)
d.polygon(sc([(0, 262), (165, 252), (150, 262), (60, 286), (0, 292)]), fill=mix(g=6, y=3, k=1))
# near meadow with poppies, a path, a woman with a red parasol and a child
d.polygon(sc([(0, 470), (60, 452), (150, 446), (250, 456), (352, 440), (352, 552), (0, 552)]), fill=mix(g=6, y=4))
d.polygon(sc([(0, 500), (120, 478), (352, 500), (352, 552), (0, 552)]), fill=mix(g=7, y=2, k=1))
d.polygon(sc([(210, 552), (250, 470), (262, 458), (270, 470), (300, 552)]), fill=mix(y=6, w=4))
d.polygon(sc([(250, 470), (262, 458), (270, 470), (290, 552), (270, 552)]), fill=mix(y=5, w=3, r=2))
for k in range(150):
    x = random.uniform(0, 352); y = random.uniform(462, 550)
    if 205 < x < 305: continue
    r = 1.6 + (y - 460)/40
    d.ellipse(sc([(x-r, y-r*0.8), (x+r, y+r*0.8)]), fill=mix(r=10) if k % 4 else mix(w=9, y=1))
fx, fy = 86, 512
d.polygon(sc([(fx-5, fy-44), (fx+5, fy-44), (fx+17, fy), (fx-15, fy)]), fill=mix(w=9, b=1))
d.polygon(sc([(fx+2, fy-44), (fx+5, fy-44), (fx+17, fy), (fx+7, fy)]), fill=mix(w=5, b=5))
d.ellipse(sc([(fx-5, fy-56), (fx+5, fy-45)]), fill=mix(y=5, r=3, w=2)); d.ellipse(sc([(fx-9, fy-58), (fx+9, fy-52)]), fill=mix(y=8, w=2))
d.line(sc([(fx+4, fy-38), (fx+16, fy-62)]), fill=mix(k=9, r=1), width=2*TS)
d.pieslice(sc([(fx-10, fy-92), (fx+42, fy-52)]), 180, 360, fill=mix(r=9, y=1)); d.pieslice(sc([(fx+14, fy-92), (fx+42, fy-52)]), 180, 360, fill=mix(r=7, k=3))
cx_, cy_ = 122, 520
d.polygon(sc([(cx_-4, cy_-22), (cx_+4, cy_-22), (cx_+9, cy_), (cx_-9, cy_)]), fill=mix(b=8, w=2)); d.ellipse(sc([(cx_-4, cy_-31), (cx_+4, cy_-22)]), fill=mix(y=5, r=3, w=2))
d.ellipse(sc([(cx_-7, cy_-33), (cx_+7, cy_-29)]), fill=mix(w=9, y=1))
# long 2 pm shadows of trees across the meadow, and a foreground tree trunk at right
d.polygon(sc([(326, 552), (338, 60), (348, 60), (352, 552)]), fill=mix(k=6, b=2, r=2))
d.polygon(sc([(326, 150), (352, 110), (352, 122), (330, 164)]), fill=mix(k=6, b=2, r=2))
for k in range(30):
    x = random.uniform(262, 352); y = random.uniform(0, 118) + (x-262)*0.25; r = random.uniform(10, 22)
    d.ellipse(sc([(x-r, y-r*0.7), (x+r, y+r*0.7)]), fill=random.choice([mix(g=7, k=2, b=1), mix(g=6, y=4), mix(g=5, b=3, k=2), mix(g=6, y=3, k=1)]))
d.polygon(sc([(352, 552), (290, 540), (250, 552)]), fill=mix(g=5, b=3, k=2))
T = T.filter(ImageFilter.GaussianBlur(1.6)).resize((352, 552), Image.LANCZOS)
tgt = np.asarray(T).astype(np.float32)

# ---- error-diffuse on a coarse grid; one dab per cell -------------------------------------------------------
CELL = 2.75
gw, gh = int(352/CELL), int(552/CELL)
small = np.asarray(T.resize((gw, gh), Image.BOX)).astype(np.float32)
small += rng.normal(0, 6, small.shape)                 # a little painterly disagreement
palf = PAL.astype(np.float32); choice = np.zeros((gh, gw), int)
buf = small.copy()
for y in range(gh):
    rngx = range(gw) if y % 2 == 0 else range(gw-1, -1, -1); sgn = 1 if y % 2 == 0 else -1
    for x in rngx:
        old = np.clip(buf[y, x], -60, 315); i = int(((palf - old)**2).sum(1).argmin()); choice[y, x] = i
        err = (old - palf[i])*0.92
        if 0 <= x+sgn < gw: buf[y, x+sgn] += err*7/16
        if y+1 < gh:
            if 0 <= x-sgn < gw: buf[y+1, x-sgn] += err*3/16
            buf[y+1, x] += err*5/16
            if 0 <= x+sgn < gw: buf[y+1, x+sgn] += err*1/16
c = C(Wh)
OX, OY = 24, 24
cells = [(x, y) for y in range(gh) for x in range(gw)]; random.shuffle(cells)
for gx, gy in cells:
    px = OX + (gx + 0.5)*CELL + random.uniform(-0.7, 0.7); py = OY + (gy + 0.5)*CELL + random.uniform(-0.7, 0.7)
    yy = py - OY; xx = px - OX
    if yy < HZ - 30: ang = 0.5*math.sin(xx/40 + yy/55) + 0.25*math.sin(yy/13)             # sky swirls
    elif yy < HZ: ang = 0.2*math.sin(xx/9)
    elif yy < 455 and not (xx < 165 and yy < 290): ang = 0.06*math.sin(xx/7 + yy)         # water: level strokes
    else: ang = 1.15 + 0.5*math.sin(xx/17 + yy/9)                                           # grass: upward flicks
    if xx < 150 and 40 < yy < 280 and choice[gy, gx] in (5, 0, 3): ang = 1.45 + 0.2*math.sin(yy/8)   # poplars: vertical
    L, Wd = random.uniform(2.5, 3.3), random.uniform(1.5, 1.9)
    ca, sa = math.cos(ang), math.sin(ang)
    pts = [(px + ca*L*math.cos(t) - sa*Wd*math.sin(t), py - sa*L*math.cos(t) - ca*Wd*math.sin(t)) for t in (0, 1.05, 2.1, 3.14, 4.2, 5.25)]
    c.poly(pts, fill=tuple(int(v) for v in PAL[choice[gy, gx]]))
# crisp finishing touches a painter would add last: the village clock at two, rigging, parasol stick
kx, ky = OX + TX, OY + TY + 16
c.circ(kx, ky, 9, fill=K); c.circ(kx, ky, 7.5, fill=Wh)
c.line([(kx, ky), pol(kx, ky, 6.5, 0)], K, w=1); c.line([(kx, ky), pol(kx, ky, 4.6, 60)], K, w=1.6)
c.line([(OX+bx-2, OY+by), (OX+bx-2, OY+by-60)], K, w=1)

# ---- gilded frame --------------------------------------------------------------------------------------------
m = c.mask(); m.rect(0, 0, 400, 600, fill=255); m.rect(OX, OY, 400-OX, 600-OY, fill=0)
fr_ = C(Y)
fr_.rect(0, 0, 400, 600, outline=K, w=3); fr_.rect(5, 5, 395, 595, outline=K, w=1)
fr_.rect(OX-4, OY-4, 400-OX+4, 600-OY+4, outline=K, w=1); fr_.rect(OX-1.5, OY-1.5, 400-OX+1.5, 600-OY+1.5, fill=None, outline=K, w=1.5)
def bead(x, y, horiz, k):
    fr_.circ(x, y, 3.6, fill=K); fr_.circ(x, y, 2.6, fill=R if k % 4 == 0 else Wh)
    dx, dy = (6, 0) if horiz else (0, 6)
    fr_.ell(x+dx, y+dy, 2.2 if horiz else 1.2, 1.2 if horiz else 2.2, fill=K)
for k in range(32): bead(14 + k*12, 12.5, True, k); bead(14 + k*12, 587.5, True, k)
for k in range(1, 48): bead(12.5, 14 + k*12, False, k); bead(387.5, 14 + k*12, False, k)
for cx_, cy_ in ((12.5, 12.5), (387.5, 12.5), (12.5, 587.5), (387.5, 587.5)):
    fr_.rect(cx_-10, cy_-10, cx_+10, cy_+10, fill=K); fr_.rect(cx_-8, cy_-8, cx_+8, cy_+8, fill=Y)
    for a in range(0, 360, 45): fr_.line([(cx_, cy_), pol(cx_, cy_, 7, a)], K, w=1)
    fr_.circ(cx_, cy_, 3, fill=R)
c.paste(fr_, m)
finish(c)

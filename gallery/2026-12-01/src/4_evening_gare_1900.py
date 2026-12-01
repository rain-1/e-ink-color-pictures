# Evening (18:00) — "Six o'clock, quai d'Orsay". Full palette, red in charge.
# A Belle Époque railway poster for the building as it opened in 1900: the long façade as a
# black mass against a rayed red dusk, seven lit arches, the two pavilion clocks at six,
# statues and flags on the cornice, carriages on the quay, and the whole thing mirrored and
# broken up in the Seine (the reflection is computed from the picture above it).
import math, random
import numpy as np
from PIL import Image
from common import *
random.seed(1900); rng = np.random.default_rng(1900)
X, Yg = grid()
SKY0, QUAY, WATER, FOOT = 74, 392, 426, 548

# ---- sky: rays from behind the building ------------------------------------------------------------------
ang = np.arctan2(QUAY - 40 - Yg, X - 200)
rays = np.sign(np.sin(ang*26))
t = np.clip((Yg - SKY0)/(330 - SKY0), 0, 1)
tone = np.clip(0.10 + 0.86*t**1.5 + 0.07*rays*(0.3 + t), 0, 1)
c = C(ramp(tone, [K, R, R, R, Y, Y]))
for i in range(11):                                   # cloud bars
    y = random.uniform(150, 262); x = random.uniform(20, 380); L = random.uniform(28, 80); th = random.uniform(2, 4.5)
    c.poly(chaikin([(x-L, y), (x-L*0.2, y-th), (x+L*0.6, y-th*0.6), (x+L, y+0.5), (x+L*0.1, y+th*0.7)], 2), fill=R if y > 205 else K)
for i in range(46):                                   # first stars
    x, y = random.uniform(8, 392), random.uniform(SKY0+4, 170)
    if random.random() < 0.25: c.line([(x-2, y), (x+2, y)], Y, w=1); c.line([(x, y-2), (x, y+2)], Y, w=1)
    else: c.rect(x, y, x+1, y+1, fill=Y)
# a balloon, because it is 1900
bx, by = 318, 138
c.ell(bx, by, 15, 18, fill=K)
for k in (-9, -3, 3, 9): c.line([(bx + k, by - 16 + abs(k)*0.5), (bx + k*0.55, by + 17)], Y, w=1)
c.line([(bx-9, by+14), (bx-3, by+27)], K, w=1); c.line([(bx+9, by+14), (bx+3, by+27)], K, w=1); c.rect(bx-4, by+27, bx+4, by+33, fill=K)

# ---- the station ----------------------------------------------------------------------------------------------
L0, L1 = 14, 386; PW = 62                               # façade extent, pavilion width
A0, A1 = L0 + PW, L1 - PW; AW = (A1 - A0)/7.0
CORN, PCORN = 302, 286
# great vault roof behind the main range
roof = [(A0 - 6, CORN)] + [(A0 - 6 + (A1 - A0 + 12)*k/40, CORN - 44*math.sin(math.pi*k/40)**0.6) for k in range(41)] + [(A1 + 6, CORN)]
c.poly(roof, fill=K)
for k in range(1, 28):                                  # glazing ribs on the roof
    x = A0 + (A1 - A0)*k/28
    c.line([(x, CORN - 2), (x, CORN - 44*math.sin(math.pi*(x - A0 + 6)/(A1 - A0 + 12))**0.6 + 2)], B, w=1)
for yy in (CORN - 14, CORN - 27): c.line([(A0 + 8, yy), (A1 - 8, yy)], B, w=1)
c.rect(L0, CORN, L1, QUAY, fill=K)
# pavilions with mansard domes
for px0 in (L0, L1 - PW):
    c.rect(px0, PCORN, px0 + PW, QUAY, fill=K)
    dome = [(px0 - 2, PCORN), (px0 + 4, PCORN - 26), (px0 + 14, PCORN - 44), (px0 + PW/2, PCORN - 52), (px0 + PW - 14, PCORN - 44), (px0 + PW - 4, PCORN - 26), (px0 + PW + 2, PCORN)]
    c.poly(chaikin(dome, 2), fill=K)
    c.rect(px0 + PW/2 - 9, PCORN - 60, px0 + PW/2 + 9, PCORN - 50, fill=K)                    # lantern
    c.line([(px0 + PW/2, PCORN - 60), (px0 + PW/2, PCORN - 86)], K, w=1.4)                    # flagpole
    fl = [(px0 + PW/2, PCORN - 86), (px0 + PW/2 + 9, PCORN - 84), (px0 + PW/2 + 18, PCORN - 87), (px0 + PW/2 + 18, PCORN - 76), (px0 + PW/2 + 9, PCORN - 73), (px0 + PW/2, PCORN - 75)]
    c.poly(fl, fill=B); c.poly([fl[1], fl[2], fl[3], fl[4]], fill=Wh); c.poly([(fl[2][0]-5, fl[2][1]+1), fl[2], fl[3], (fl[3][0]-5, fl[3][1]+1)], fill=R)
    for k in range(1, 9):                               # dome ribs
        x = px0 + PW*k/9; c.line([(x, PCORN - 3), (px0 + PW/2 + (x - px0 - PW/2)*0.45, PCORN - 46)], R, w=1)
    c.ell(px0 + PW/2, PCORN - 22, 7, 9, fill=Y); c.ell(px0 + PW/2, PCORN - 22, 7, 9, outline=R, w=1)   # oeil-de-boeuf
    # the clock
    kx, ky, kr = px0 + PW/2, PCORN + 34, 21
    c.circ(kx, ky, kr + 5, fill=Y); c.circ(kx, ky, kr + 3, fill=K); c.circ(kx, ky, kr, fill=Wh)
    for i in range(60):
        c.line([pol(kx, ky, kr - (5 if i % 5 == 0 else 2.2), i*6), pol(kx, ky, kr - 0.6, i*6)], K, w=1.6 if i % 5 == 0 else 0.7)
    hand(c, kx, ky, 0, kr - 4, 1.6, K, 0.2); hand(c, kx, ky, 180, kr - 9, 2.3, K, 0.2); c.circ(kx, ky, 2.2, fill=R)
    for sx_ in (-1, 1):                                 # scrolls beside the dial
        c.arc(kx + sx_*(kr + 6), ky + 12, 6, 0, 360, R, w=1); c.line([(kx + sx_*(kr + 12), ky - 20), (kx + sx_*(kr + 12), ky + 26)], R, w=1)
    # pavilion door arch, lit
    c.rect(kx - 13, QUAY - 46, kx + 13, QUAY, fill=Y); c.ell(kx, QUAY - 46, 13, 13, fill=Y)
    for k in (-6.5, 0, 6.5): c.line([(kx + k, QUAY - 58), (kx + k, QUAY)], K, w=1)
    c.line([(kx - 13, QUAY - 46), (kx + 13, QUAY - 46)], K, w=1.4); c.line([(kx - 13, QUAY - 24), (kx + 13, QUAY - 24)], K, w=1)
    c.line([(px0, PCORN + 4), (px0 + PW, PCORN + 4)], R, w=1); c.line([(px0, PCORN + 62), (px0 + PW, PCORN + 62)], R, w=1)
    for xq in (px0 + 3, px0 + PW - 3): c.line([(xq, PCORN + 6), (xq, QUAY)], R, w=1)
# seven great arches, glazed and lit
f8 = font("sansb", 6.2)
DEST = ["ORLÉANS", "TOURS", "POITIERS", "BORDEAUX", "LIMOGES", "TOULOUSE", "NANTES"]
for i in range(7):
    x0 = A0 + i*AW; cx = x0 + AW/2; r = AW/2 - 5
    top = CORN + 20 + r
    c.rect(cx - r, top, cx + r, QUAY - 2, fill=Y); c.ell(cx, top, r, r, fill=Y)
    for k in range(1, 6): c.line([(cx, top), pol(cx, top, r, -90 + k*30)], K, w=1)
    c.arc(cx, top, r*0.5, 180, 360, K, w=1)
    for k in (-2, -1, 0, 1, 2): c.line([(cx + k*r/2.5, top), (cx + k*r/2.5, QUAY)], K, w=1)
    for yy in (top, top + 16, top + 32): c.line([(cx - r, yy), (cx + r, yy)], K, w=1.3 if yy == top else 1)
    c.rect(cx - r, QUAY - 20, cx + r, QUAY - 18, fill=K)
    c.arc(cx, top, r + 2.5, 180, 360, R, w=1)
    c.poly([(cx - 2.5, top - r - 6), (cx + 2.5, top - r - 6), (cx + 1.5, top - r + 1), (cx - 1.5, top - r + 1)], fill=R)
    c.text(cx, CORN + 9, DEST[i], f8, Y)
    # pier between arches, with a lamp bracket
    if i: c.line([(x0, CORN + 16), (x0, QUAY)], R, w=1); c.circ(x0, QUAY - 34, 2.2, fill=Wh); c.circ(x0, QUAY - 34, 3.6, outline=Y, w=1)
c.line([(A0, CORN + 3), (A1, CORN + 3)], R, w=1); c.line([(A0, CORN + 15), (A1, CORN + 15)], R, w=1)
# balustrade and three statues on the cornice
for x in np.arange(A0 + 2, A1, 4): c.line([(x, CORN - 7), (x, CORN)], K, w=1.4)
c.line([(A0, CORN - 7), (A1, CORN - 7)], K, w=1.6)
for i in (1, 3.5, 6):
    sx_ = A0 + i*AW; c.rect(sx_ - 5, CORN - 14, sx_ + 5, CORN, fill=K)
    person(c, sx_, CORN - 14, 30, K, pose=1 if i == 3.5 else 0); c.poly([(sx_ - 6, CORN - 14), (sx_ + 6, CORN - 14), (sx_ + 3, CORN - 30), (sx_ - 3, CORN - 30)], fill=K)
# chimneys and smoke of the hotel end
for chx in (A0 + 20, A1 - 30): c.rect(chx, CORN - 52, chx + 7, CORN - 30, fill=K)

# ---- the quay ----------------------------------------------------------------------------------------------------
m = c.mask(); m.rect(0, QUAY, 400, WATER, fill=255); c.tone(m, 0.32, [K, B])
c.rect(0, QUAY - 3, 400, QUAY + 2, fill=Y); c.rect(0, QUAY + 2, 400, QUAY + 4, fill=K)
for row in range(3):
    y = QUAY + 8 + row*8; c.line([(0, y), (400, y)], K, w=1)
    for x in range(-10 + (row % 2)*12, 400, 24): c.line([(x, y), (x, y + 8)], K, w=1)
for x in (58, 200, 342):                                # mooring rings & steps
    c.circ(x, QUAY + 16, 3, outline=Y, w=1)
c.poly([(250, WATER), (262, QUAY + 4), (290, QUAY + 4), (290, WATER)], fill=K)
for k in range(5): c.line([(252 + k*2.6, WATER - k*4.4), (290, WATER - k*4.4)], B, w=1)
# lamp posts, people, a fiacre and an omnibus on the quay — silhouettes against the lit arches
for x in range(26, 400, 50):
    c.line([(x, QUAY - 3), (x, QUAY - 40)], K, w=1.6); c.rect(x - 3.5, QUAY - 47, x + 3.5, QUAY - 39, fill=Wh, outline=K, w=1); c.poly([(x - 4.5, QUAY - 47), (x, QUAY - 52), (x + 4.5, QUAY - 47)], fill=K)
def carriage(x, big=False):
    w, h = (34, 20) if big else (20, 13)
    c.rect(x, QUAY - 8 - h, x + w, QUAY - 8, fill=K)
    for k in range(int(w//7)): c.rect(x + 2 + k*7, QUAY - 5 - h, x + 6.5 + k*7, QUAY - 12 - (h - 13), fill=Y) if big else None
    for wx in (x + 5, x + w - 5): c.circ(wx, QUAY - 7, 5, fill=K); c.circ(wx, QUAY - 7, 3.4, outline=Y, w=0.7)
    hx = x + w + 4                                        # horse
    c.ell(hx + 8, QUAY - 16, 9, 4.5, fill=K); c.poly([(hx + 14, QUAY - 18), (hx + 20, QUAY - 28), (hx + 24, QUAY - 25), (hx + 18, QUAY - 14)], fill=K)
    for lx in (hx + 2, hx + 5, hx + 12, hx + 15): c.line([(lx, QUAY - 14), (lx + random.uniform(-2, 2), QUAY - 3)], K, w=1.3)
    c.line([(x + w, QUAY - 14), (hx + 2, QUAY - 16)], K, w=1)
    person(c, x + w - 3, QUAY - 8 - h, 12, K)
carriage(96, big=True); carriage(214); carriage(300)
for i in range(22):
    x = random.uniform(8, 392); h = random.uniform(17, 21)
    person(c, x, QUAY - 3, h, K, pose=i % 5 == 0)
    if i % 3 == 0: c.poly([(x - h*0.2, QUAY - 3), (x + h*0.2, QUAY - 3), (x + h*0.1, QUAY - 3 - h*0.5), (x - h*0.1, QUAY - 3 - h*0.5)], fill=K)   # long skirt
    if i % 4 == 1: c.rect(x - h*0.11, QUAY - 3 - h*1.12, x + h*0.11, QUAY - 3 - h*0.95, fill=K)                                                 # top hat

# ---- the Seine: mirror what is above, then break it up ----------------------------------------------------------
a = c.arr().copy()
rows = np.arange(WATER*S, FOOT*S)
src = (WATER*S - 1 - ((rows - WATER*S)/0.62)).astype(int)
depth = (rows - WATER*S)/float((FOOT - WATER)*S)
for r_, s_, dp in zip(rows, src, depth):
    y1 = r_//S
    shift = int(round((2 + 9*dp)*math.sin(y1*1.9 + 3*math.sin(y1*0.37))*S/2))*1
    line = np.roll(a[max(s_, 0)], shift, axis=0)
    a[r_] = line
water = np.zeros((H*S, W*S), bool); water[WATER*S:FOOT*S] = True
rp = (np.sin(Yg*2.1 + 2.5*np.sin(X/23.0 + Yg/5.0) + X/61.0) > 0.55 - 0.9*np.clip((Yg - WATER)/(FOOT - WATER), 0, 1)**0.8)
a[water & rp] = B
blk = water & (a == 0).all(-1)
a[blk] = ramp(0.45, [B, K])[blk]
c = C(a)
# a steam launch and a barge, with wakes
def launch(x, y, s=1.0):
    c.poly([(x - 36*s, y - 5*s), (x + 40*s, y - 5*s), (x + 30*s, y + 4*s), (x - 30*s, y + 4*s)], fill=K)
    c.rect(x - 18*s, y - 13*s, x + 14*s, y - 5*s, fill=K)
    for k in range(5): c.rect(x - 15*s + k*6*s, y - 11*s, x - 12*s + k*6*s, y - 7.5*s, fill=Y)
    c.rect(x + 2*s, y - 25*s, x + 7*s, y - 13*s, fill=R); c.rect(x + 2*s, y - 25*s, x + 7*s, y - 22*s, fill=K)
    for k in range(7):
        r = (3 + k*1.5)*s; c.circ(x + 4*s - k*10*s, y - 30*s - k*3.2*s + 2*math.sin(k), r, fill=Wh if k % 2 == 0 else Y)
    c.line([(x - 36*s, y + 5*s), (x - 80*s, y + 8*s)], Wh, w=1); c.line([(x - 30*s, y + 7*s), (x - 66*s, y + 12*s)], Wh, w=1)
    c.line([(x + 40*s, y - 5*s), (x + 47*s, y - 12*s)], K, w=1); c.circ(x + 36*s, y - 8*s, 1.5*s, fill=Y)
launch(150, 492, 1.0)
c.poly([(268, 456), (352, 456), (346, 463), (272, 463)], fill=K); c.rect(322, 449, 340, 456, fill=K); c.rect(326, 451, 331, 454, fill=Y)
c.line([(268, 464), (352, 464)], R, w=1); c.line([(280, 456), (280, 440)], K, w=1); c.circ(280, 439, 1.6, fill=Y)
c.line([(0, WATER), (400, WATER)], K, w=1.4)

# ---- poster lettering -------------------------------------------------------------------------------------------
c.rect(0, 0, 400, SKY0, fill=K); c.rect(0, FOOT, 400, 600, fill=K)
c.rect(6, 6, 394, SKY0 - 6, outline=Y, w=1); c.rect(6, FOOT + 6, 394, 594, outline=Y, w=1)
c.text(200, 31, "GARE D'ORSAY", font("cal", 35), Y, spacing=2.4)
c.text(200, 57, "PARIS  ·  RIVE GAUCHE  ·  LIGNE D'ORLÉANS", font("sansb", 8.4), Wh, spacing=1.2)
c.text(200, 566, "1900 · 1986 · 2026", font("cal", 19), R, spacing=2.2)
c.text(200, 584, "LA GARE DEVENUE MUSÉE — QUARANTE ANS", font("sansb", 7.6), Wh, spacing=1.1)
for x in (22, 378):
    for y in (22, 52): c.poly([(x, y - 5), (x + 4, y), (x, y + 5), (x - 4, y)], fill=R)
finish(c)

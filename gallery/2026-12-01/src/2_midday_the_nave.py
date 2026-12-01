# Midday (10:00) — "Ten o'clock, the nave". Full palette; white stone and green coffers in charge.
# Victor Laloux's barrel vault in one-point perspective, ray-cast per pixel in numpy: every
# coffer carries its rosette, the skylight runs down the crown, arcades hold small framed
# paintings, and the gilded clock on the end wall reads ten. Statues on plinths, visitors below.
import math, random
import numpy as np
from common import *
random.seed(40); 
F, VX, VY, E = 220.0, 200.0, 372.0, 3.0          # focal length, vanishing point, eye height (m)
HW, SP, RV = 16.0, 14.0, 16.0                     # half-width, spring height, vault radius
Z0, BAY, ZE = 6.0, 3.5, 6.0 + 3.5*13              # first rib, bay length, end wall
X, Yg = grid()
u = (X - VX)/F; v = (VY - Yg)/F
with np.errstate(divide="ignore", invalid="ignore"):
    a = u*u + v*v; b = 2*v*(E-SP); cc = (E-SP)**2 - RV*RV
    zv = (-b + np.sqrt(b*b - 4*a*cc))/(2*a); yv = E + v*zv
    zw = HW/np.abs(u); yw = E + v*zw
    zf = np.where(v < 0, -E/v, 1e9); xf = u*zf
is_v = yv >= SP
is_w = (~is_v) & (yw >= 0) & (yw < SP)
is_f = ~(is_v | is_w)
z = np.where(is_v, zv, np.where(is_w, zw, zf))
is_e = z > ZE
is_v &= ~is_e; is_w &= ~is_e; is_f &= ~is_e
out = np.zeros((H*S, W*S, 3), np.uint8); out[:] = Wh
def put(mask, col): out[mask] = col
def putt(mask, tone, cols): out[mask] = ramp(tone, cols)[mask]
fr = lambda t: t - np.floor(t)

# ---- vault: coffers and rosettes ---------------------------------------------------------------
th = np.arctan2(yv - SP, u*zv)                     # 0..pi
NT = 15
ct = th/np.pi*NT; ci = np.floor(ct).astype(int); la = fr(ct)*2 - 1
cz = (zv - Z0)/BAY; lb = fr(cz)*2 - 1; bi = np.floor(cz).astype(int)
m = np.maximum(np.abs(la), np.abs(lb)); rr = np.hypot(la, lb); ph = np.arctan2(lb, la)
sky = (ci >= 6) & (ci <= 8)
cof = is_v & ~sky
put(cof, Wh)
putt(cof & (m < 0.84) & ((la < -0.0) & (np.abs(la) > np.abs(lb)) | (lb > 0) & (np.abs(lb) >= np.abs(la))), 0.55, [Wh, K])
put(cof & (m < 0.66), G)
putt(cof & (m < 0.66) & (la + lb > 0.55), 0.45, [G, K])
pet = 0.47*(0.62 + 0.38*np.cos(8*ph))
put(cof & (rr < pet + 0.07), K); put(cof & (rr < pet), Y)
put(cof & (rr < 0.17), K); put(cof & (rr < 0.10), Wh)
put(cof & (np.abs(m - 0.84) < 0.035), K); put(cof & (np.abs(m - 0.66) < 0.025), K)
put(cof & (m > 0.965), K)
# studs on the ribs between coffers
put(cof & (m > 0.86) & (np.hypot(fr(ct*1 + 0.5) - 0.5, (fr(cz*4) - 0.5)*0.25*BAY/1.0) < 0.05), Y)
# skylight down the crown
sk = is_v & sky
putt(sk, 0.16 + 0.10*np.sin(zv*0.9), [Wh, B])
put(sk & ((np.abs(fr(ct*2) - 0.5) > 0.47) | (np.abs(fr(cz*4) - 0.5) > 0.46)), K)
put(sk & ((np.abs(ct - 6) < 0.07) | (np.abs(ct - 9) < 0.07) | (np.abs(lb) > 0.9)), K)
put(sk & (np.abs(lb) > 0.93) , Wh); put(sk & (np.abs(np.abs(lb) - 0.92) < 0.02), K)

# ---- side walls: arcades with paintings ------------------------------------------------------------
side = np.sign(u)
wz = (zw - Z0)/(2*BAY); p = fr(wz)*2 - 1; ai = np.floor(wz).astype(int)   # p in -1..1 across a 7 m arcade bay
px = p*BAY                                                                   # metres from arch centre
stone = is_w
putt(stone, np.where(side > 0, 0.22, 0.0), [Wh, Y])
jr = fr(yw/0.9); row = np.floor(yw/0.9).astype(int)
put(stone & (jr < 0.07), K)
put(stone & (np.abs(fr((zw + (row % 2)*0.9)/1.8) - 0.5) > 0.48), K)
AR, AT = 2.5, 6.6
inarch = ((np.abs(px) < AR) & (yw < AT)) | (np.hypot(px, yw - AT) < AR)
ring = (np.hypot(px, yw - AT) < AR + 0.55) & (yw >= AT) | ((np.abs(px) < AR + 0.55) & (yw < AT))
put(stone & ring, Wh)
put(stone & ring & ~inarch & (np.abs(np.hypot(px, np.maximum(yw - AT, 0)) - (AR + 0.55)) < 0.06), K)
vous = np.arctan2(yw - AT, px)
put(stone & ring & ~inarch & (yw >= AT) & (np.abs(fr(vous/np.pi*9) - 0.5) > 0.46), K)
room = stone & inarch
putt(room, 0.30 + 0.25*(yw/9.0), [K, B])
put(stone & inarch & (np.abs(np.hypot(px, np.maximum(yw - AT, 0)) - AR) < 0.07), K)
# a painting in each room, each different
for k in range(0, 8):
    sel = room & (ai == k)
    for sd, cols in ((-1, [R, Y, B]), (1, [G, R, Y])):
        s2 = sel & (side == sd)
        fw, fh, fy = 1.5 + 0.3*((k + (sd > 0)) % 2), 1.3 + 0.35*((k*3 + (sd > 0)) % 3), 3.4
        frame = (np.abs(px) < fw) & (np.abs(yw - fy) < fh)
        inner = (np.abs(px) < fw - 0.28) & (np.abs(yw - fy) < fh - 0.28)
        put(s2 & frame, Y); put(s2 & inner, cols[k % 3])
        put(s2 & inner & (yw - fy < -0.1 + 0.4*np.sin(px*3 + k)), cols[(k + 1) % 3])
        put(s2 & inner & (np.hypot(px - 0.4, yw - fy - 0.5) < 0.3), Wh)
        put(s2 & (np.abs(px) < 0.9) & (yw < 1.0) & (yw > 0.5), R)             # bench
# keystone, entablature, frieze with dentils, cornice
put(stone & (np.abs(px) < 0.35) & (yw > AT + AR - 0.1) & (yw < AT + AR + 0.9), Y)
put(stone & (yw > 10.3) & (yw < 10.55), K)
fz = stone & (yw > 10.55) & (yw < 12.6)
put(fz, Y); put(fz & (np.abs(fr(zw/1.75) - 0.5) < 0.12) & (yw > 10.9) & (yw < 12.25), K)
put(fz & (np.hypot((fr(zw/1.75 + 0.5) - 0.5)*1.75, yw - 11.57) < 0.42), R)
put(fz & (np.hypot((fr(zw/1.75 + 0.5) - 0.5)*1.75, yw - 11.57) < 0.2), Wh)
put(stone & (yw > 12.6) & (yw < 12.85), K)
put(stone & (yw > 12.85) & (fr(zw/0.5) < 0.5) & (yw < 13.35), K)
put(stone & (yw > 13.35) & (yw < 13.5), K); put(stone & (yw > 13.85), K)
put(stone & (yw < 0.55), K)
# pilaster on each pier
pil = stone & (np.abs(np.abs(p) - 1) < 0.10)
put(pil & (yw < 10.3) & (yw > 0.55), Wh)
put(pil & (yw < 10.3) & (np.abs(np.abs(np.abs(p) - 1) - 0.10) < 0.012), K)
put(pil & (yw < 10.3) & (yw > 1.2) & (np.abs(fr((np.abs(np.abs(p) - 1))/0.04) - 0.5) < 0.12), K)
put(pil & (yw > 9.5) & (yw < 10.3), Y); put(pil & (np.abs(yw - 9.5) < 0.07), K)

# ---- floor ---------------------------------------------------------------------------------------------
fl = is_f
tx = np.floor(xf/1.5).astype(int); tz = np.floor(zf/1.5).astype(int)
putt(fl, np.where((tx + tz) % 2 == 0, 0.0, 0.34), [Wh, K])
put(fl & ((fr(xf/1.5) < 0.035) | (fr(zf/1.5) < 0.035)), K)
aisle = fl & (np.abs(xf) < 4.5)
put(aisle, Wh)
put(aisle & ((fr(xf/0.75 + 0.5) < 0.04) | (fr(zf/1.5) < 0.03)), K)
sun = aisle & (np.abs(xf) < 2.6) & (np.abs(fr((zf - Z0)/BAY) - 0.5) < 0.36)   # light from the crown
put(sun, Y); putt(sun & (np.abs(xf) > 2.1), 0.5, [Y, Wh])
put(sun & ((fr(xf/0.65 + 0.5) < 0.16) | (fr(zf/0.62) < 0.16)), Wh)   # glazing bars, projected
put(fl & (np.abs(np.abs(xf) - 4.5) < 0.14), K)
put(fl & (np.abs(np.abs(xf) - 4.9) < 0.05), K)
put(fl & (np.abs(xf) > 15.2), K)

# ---- end wall ----------------------------------------------------------------------------------------------
ex = u*ZE; ey = E + v*ZE
ew = is_e
put(ew, Wh)
er = np.hypot(ex, ey - SP); ea = np.arctan2(ey - SP, ex)
lun = ew & (ey >= SP) & (er < RV)
putt(lun, 0.42 - 0.3*np.exp(-er/9.0), [Wh, B])
put(lun & ((np.abs(fr(ea/np.pi*14) - 0.5) > 0.455) | (np.abs(fr(er/3.2) - 0.5) > 0.45)), K)
put(ew & (ey >= SP) & (er >= RV - 0.5), K)
put(ew & (ey < SP) & (ey > 12.9), K); put(ew & (ey < 12.9) & (ey > 11.6), Y)
put(ew & (ey < 11.6) & (ey > 11.3), K)
put(ew & (ey < 11.3) & ((fr(ey/0.9) < 0.1) | (np.abs(fr((ex + (np.floor(ey/0.9) % 2)*0.9)/1.8) - 0.5) > 0.46)), K)
door = ew & (((np.abs(ex) < 4.2) & (ey < 6.0)) | (np.hypot(ex, ey - 6.0) < 4.2))
putt(door, 0.35, [K, B]); put(ew & ~door & (np.hypot(ex, np.maximum(ey - 6.0, 0)) < 4.8) & (ey > 0), Y)
for sx in (-10.5, 10.5):
    put(ew & (np.abs(ex - sx) < 1.5) & (ey < 4.6), K)
    put(ew & (np.abs(ex - sx) < 1.4) & (ey > 5.4) & (ey < 10.8), R)             # banners
    put(ew & (np.abs(ex - sx) < 0.9) & (np.abs(ey - 8.6) < 0.9), Y)
    put(ew & (np.abs(ex - sx) < 0.8) & (np.abs(ey - 6.6) < 0.15), Wh)
put(ew & (ey < 0.02), K)
put(np.abs(z - ZE) < 0.0, K)

c = C(out)
P = lambda x, y, zz: (VX + F*x/zz, VY - F*(y - E)/zz)
# outline where surfaces meet the end wall
c.line([P(-HW, 0, ZE), P(HW, 0, ZE)], K, w=1.4)
c.line([P(-HW, 0, ZE), P(-HW, SP, ZE)], K, w=1.4); c.line([P(HW, 0, ZE), P(HW, SP, ZE)], K, w=1.4)
# ---- the gilded clock: ten o'clock ------------------------------------------------------------------------
kx, ky = P(0, 19.6, ZE); kr = 3.4*F/ZE
for dx, dy, r in ((0, -kr*1.25, kr*0.55), (-kr*1.2, kr*0.5, kr*0.55), (kr*1.2, kr*0.5, kr*0.55), (0, kr*1.2, kr*0.5)):
    c.circ(kx+dx, ky+dy, r+1.2, fill=K); c.circ(kx+dx, ky+dy, r, fill=Y)
c.circ(kx, ky, kr+4.2, fill=K); c.circ(kx, ky, kr+3, fill=Y); c.circ(kx, ky, kr, fill=K); c.circ(kx, ky, kr-1.2, fill=Wh)
for i in range(12):
    c.line([pol(kx, ky, kr-3.6, i*30), pol(kx, ky, kr-1.4, i*30)], K, w=1)
c.line([(kx, ky), pol(kx, ky, kr-3.2, 0)], K, w=1.3); c.line([(kx, ky), pol(kx, ky, kr-6.5, 300)], K, w=2)
c.circ(kx, ky, 1.5, fill=R)

# ---- statues on plinths, and the visitors -------------------------------------------------------------------
items = []
for k in range(6):
    for sd in (-1, 1):
        items.append((9.5 + 7*k + (1.5 if sd > 0 else 0), "statue", sd*6.6, (k*2 + (sd > 0)) % 4))
cols = [R, B, K, G, R, K, B, Y]
for i in range(34):
    zz = random.uniform(5.2, 46)**1.0; xx = random.uniform(-13.5, 13.5)
    if abs(abs(xx) - 6.6) < 1.3: xx += 2.2
    items.append((zz, "person", xx, i))
items += [(5.0, "person", -3.4, 1), (5.3, "person", -2.5, 4), (6.4, "person", 3.1, 0), (4.6, "person", 9.0, 2)]
def outlined(x, y, h, fill, pose):
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        person(c, x+dx*max(1, h*0.02), y+dy*max(1, h*0.02), h, K, pose)
    person(c, x, y, h, fill, pose)
for zz, kind, xx, n in sorted(items, reverse=True):
    sc = F/zz
    if kind == "statue":
        w2 = 0.8; ph_ = 1.5
        x0, y0 = P(xx - w2, 0, zz); x1, y1 = P(xx + w2, ph_, zz)
        inner = xx - w2 if xx > 0 else xx + w2
        qa = P(inner, 0, zz); qb = P(inner, 0, zz + 1.6); qc = P(inner, ph_, zz + 1.6); qd = P(inner, ph_, zz)
        mm = c.mask(); mm.poly([qa, qb, qc, qd], fill=255); c.tone(mm, 0.45, [Wh, K]); c.poly([qa, qb, qc, qd], outline=K, w=1)
        tb = [P(xx - w2, ph_, zz), P(xx + w2, ph_, zz), P(xx + w2, ph_, zz + 1.6), P(xx - w2, ph_, zz + 1.6)]
        c.poly(tb, fill=Wh, outline=K, w=1)
        c.rect(x0, y1, x1, y0, fill=Wh, outline=K, w=1)
        c.rect(x0 + sc*0.25, y1 + sc*0.45, x1 - sc*0.25, y1 + sc*0.75, fill=Y)
        fx_, fy_ = P(xx, ph_, zz + 0.8)
        if n == 3:      # a reclining figure
            c.ell(fx_, fy_ - sc*0.42, sc*0.95, sc*0.36, fill=K); c.ell(fx_, fy_ - sc*0.42, sc*0.95 - 1, sc*0.36 - 1, fill=Wh)
            c.circ(fx_ + sc*0.75, fy_ - sc*0.95, sc*0.27, fill=K); c.circ(fx_ + sc*0.75, fy_ - sc*0.95, sc*0.27 - 1, fill=Wh)
        else:
            outlined(fx_, fy_, sc*2.5, Wh, 1 if n == 1 else 0)
        # shadow on the floor
        sa = P(xx - w2, 0, zz); sb = P(xx + w2, 0, zz)
        c.line([(sa[0], sa[1] + 1), (sb[0], sb[1] + 1)], K, w=max(1, sc*0.1))
    else:
        x_, y_ = P(xx, 0, zz); h = sc*random.uniform(1.55, 1.85)
        if n % 9 == 5: h *= 0.6
        c.ell(x_ + h*0.12, y_, h*0.2, max(1, h*0.035), fill=K)
        coat = cols[n % len(cols)]
        if h > 14: person(c, x_ - max(1, h*0.02), y_, h, K, 0); person(c, x_ + max(1, h*0.02), y_, h, K, 0)
        person(c, x_, y_, h, K, n % 3 == 1, coat=coat)
        if n % 4 == 0 and h > 10: c.rect(x_ - h*0.2, y_ - h*0.5, x_ - h*0.1, y_ - h*0.36, fill=Wh, outline=K)   # a guidebook / bag
finish(c)

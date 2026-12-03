# Evening — "The Nellie". The opening of Heart of Darkness: the cruising yawl at anchor in
# the Thames, the turn of the tide, and the sun that "from glowing white changed to a dull
# red without rays and without heat". Sprit-sail barges, the Chapman light, London's gloom.
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
rng = np.random.default_rng(1902)
c = Canvas(R)
HOR = 330; SX, SY, SR = 262, 258, 44

# ---------- sky ----------
r = np.hypot(XX-SX, (YY-SY)*1.5)
t = 0.92*(YY/HOR)**1.1 + 0.22*np.exp(-r/120) + 0.10*(fbm(140, 22, 3, 3)-0.5)
c.put(ramp(t, [K, B, R, R, R, Y, Y]), YY < HOR)
# long cloud bars
cl = fbm(170, 13, 4, 21) + 0.07*np.sin(YY/17.0)
under = np.roll(cl, -4, axis=0) - cl
cm = (cl > 0.57) & (YY > 18) & (YY < HOR-30)
ct = np.clip(0.30 - under*10 + 0.45*np.exp(-r/150), 0, 1)
c.put(ramp(ct, [K, K, B, R, Y]), cm)
# the sun, crossed by two bars of cloud
sun = (np.hypot(XX-SX, YY-SY) < SR)
c.put(R, sun)
a = c.arr(); ring = (np.abs(np.hypot(XX-SX, YY-SY)-SR-2) < 1.2); a[ring & (YY < HOR)] = Y
bars = sun & (((YY > SY-12+3*np.sin(XX/9.0)) & (YY < SY-6+2*np.sin(XX/7.0))) | ((YY > SY+16+2*np.sin(XX/11.0)) & (YY < SY+20+2*np.sin(XX/6.0))))
a[bars] = K; c.set(a)
# the gloom over the city: smoke rising from the west
gl = (fbm(60, 30, 4, 8) > 0.42 + 0.004*(XX) + 0.006*np.abs(YY-250)) & (YY < HOR) & (YY > 170)
c.put(ramp(0.3+0.5*fbm(20, 10, 3, 5), [K, K, B, R]), gl)
# gulls
for gx, gy, s in [(60,120,7),(90,104,5),(330,150,7),(350,128,5),(180,60,6),(30,220,5),(380,230,5)]:
    c.d.line(curve((gx-s,gy),(gx-s*0.5,gy-s*0.7),(gx,gy),5), fill=K); c.d.line(curve((gx,gy),(gx+s*0.5,gy-s*0.7),(gx+s,gy),5), fill=K)

# ---------- the far shore ----------
# London, to the left: "the monstrous town ... a brooding gloom in sunshine"
sky_line = [(0, HOR)]
x = 0
while x < 236:
    w = int(rng.integers(5, 16)); h = int(rng.integers(6, 26)*(1-x/330))
    sky_line += [(x, HOR-h), (x+w, HOR-h)]
    if rng.random() < .3: sky_line += [(x+w, HOR-h-rng.integers(8, 20)), (x+w+2, HOR-h-rng.integers(8, 20)), (x+w+2, HOR-h)]
    x += w+int(rng.integers(0, 3))
sky_line += [(240, HOR-3), (400, HOR-2), (400, HOR)]
c.d.polygon(sky_line, fill=K)
# the dome and spires
c.d.pieslice((58, HOR-50, 86, HOR-22), 180, 360, fill=K); c.d.rectangle((60, HOR-36, 84, HOR), fill=K); c.d.rectangle((70, HOR-58, 74, HOR-48), fill=K); c.d.line((72, HOR-58, 72, HOR-66), fill=K)
for sx in (24, 118, 150, 188): c.d.polygon([(sx-3, HOR-20), (sx, HOR-44-rng.integers(0, 10)), (sx+3, HOR-20)], fill=K); c.d.rectangle((sx-3, HOR-22, sx+3, HOR), fill=K)
for sx in (100, 134, 170, 206):                         # chimneys, smoking
    c.d.rectangle((sx, HOR-40, sx+3, HOR), fill=K)
    for k in range(12): c.d.ellipse((sx-2-k*3-rng.integers(0, 3), HOR-46-k*4, sx+4-k*3+k, HOR-40-k*4+k*0.6), fill=K)
for k in range(110):                                    # lamps coming on
    x = rng.integers(0, 232); c.d.point((x, HOR-rng.integers(2, 14)), fill=Y)
for mx in range(140, 236, 7):                           # the Pool: a thicket of masts
    h = rng.integers(14, 30); c.d.line((mx, HOR, mx, HOR-h), fill=K); c.d.line((mx-3, HOR-h+5, mx+3, HOR-h+5), fill=K)
# Essex marshes, right, and the Chapman lighthouse on its iron legs
for x in range(244, 400, 3): c.d.line((x, HOR-2, x, HOR-3-rng.integers(0, 3)), fill=K)
CX, CY = 352, HOR+4
for k in range(9):
    an = math.radians(-20 + k*5)
c.d.polygon([(CX-90, CY-52), (CX-2, CY-46), (CX-2, CY-42), (CX-90, CY-30)], fill=None)
bm = poly_mask([(CX, CY-44), (CX-46, CY-54), (CX-46, CY-34)]) | poly_mask([(CX, CY-44), (CX+60, CY-56), (CX+60, CY-36)])
a = c.arr(); a[bm & (BAY < 0.5)] = WH; c.set(a)
for dx in (-11, -4, 4, 11): c.d.line((CX+dx*0.6, CY-24, CX+dx, CY+6), fill=K, width=2)
c.d.line((CX-9, CY-8, CX+9, CY-14), fill=K); c.d.line((CX-9, CY-14, CX+9, CY-8), fill=K); c.d.line((CX-10, CY-2, CX+10, CY-2), fill=K)
c.d.polygon([(CX-11, CY-24), (CX+11, CY-24), (CX+9, CY-38), (CX-9, CY-38)], fill=R, outline=K)
c.d.rectangle((CX-13, CY-26, CX+13, CY-24), fill=K); c.d.point((CX-4, CY-31), fill=Y); c.d.point((CX+4, CY-31), fill=Y)
c.d.rectangle((CX-5, CY-48, CX+5, CY-38), fill=Y, outline=K); c.d.polygon([(CX-7, CY-48), (CX, CY-56), (CX+7, CY-48)], fill=K); c.d.line((CX, CY-56, CX, CY-62), fill=K)

# ---------- the river ----------
riv = YY >= HOR
d = np.clip((YY-HOR)/(H-HOR), 0, 1)
col = np.exp(-((XX-SX)/(26+60*d))**2)
rt = 0.78 - 0.80*d**0.8 + 0.30*col*(1-d*0.6) + 0.10*np.sin(YY*1.1+7*fbm(80, 5, 2, 9)) + 0.12*(fbm(100, 8, 3, 4)-0.5)
c.put(ramp(rt, [K, K, B, R, R, Y, Y]), riv)
for _ in range(1700):
    y = int(HOR+2+(H-HOR-3)*rng.random()**0.9); x = int(rng.integers(-12, W)); dd = (y-HOR)/(H-HOR)
    L = int(3+dd*30*rng.random()+dd*3); g = math.exp(-((x-SX)/(26+60*dd))**2)
    rr = rng.random()
    cc = (Y if rr < .5 else R) if rng.random() < g else (R if rr < .40 else (K if rr < .8 else (B if dd > .3 else Y)))
    c.d.line((x, y, x+L, y), fill=cc)
    if dd > .5 and rr < .25: c.d.arc((x, y-2, x+L, y+3), 190, 350, fill=cc)

def reflect(x0, x1, y0, depth, cols, dens=.8):
    for y in range(y0, y0+depth):
        dd = (y-y0)/depth
        for x in range(x0, x1, 3):
            if rng.random() > dd and rng.random() < dens:
                sh = int(3*math.sin(y*.8+x*.06)); c.d.line((x+sh, y, x+sh+2, y), fill=cols[rng.integers(0, len(cols))])

# ---------- a sprit-sail barge, standing down on the ebb ----------
def barge(bx, wl, s=1.0, sail=(K, R)):
    L = 118*s
    hullp = [(bx-L/2, wl-9*s), (bx+L/2+6*s, wl-10*s), (bx+L/2-2*s, wl), (bx-L/2+5*s, wl)]
    mx = bx+10*s; top = wl-150*s
    # mainsail with its sprit
    ms = [(mx-2, wl-22*s), (mx-2, top+40*s), (mx-66*s, top+6*s), (mx-58*s, wl-18*s)]
    tp = [(mx-2, top+38*s), (mx-2, top-8*s), (mx-52*s, top+12*s)]
    fs = [(mx+3, top+30*s), (mx+3, wl-14*s), (mx+54*s, wl-12*s)]
    mz = [(bx-L/2+8*s, wl-64*s), (bx-L/2+8*s, wl-16*s), (bx-L/2-16*s, wl-20*s), (bx-L/2-12*s, wl-52*s)]
    for pts, ang in ((ms, 80), (tp, 70), (fs, 110), (mz, 80)):
        m = poly_mask(pts); a = c.arr()
        u = np.clip((XX-(mx-66*s))/(120*s), 0, 1)
        a[m] = sail[1]; a[m & ((0.30+0.35*u) > hatch(ang, 5.0))] = sail[0]; c.set(a)
        c.d.line(pts+[pts[0]], fill=K)
    c.d.line((mx, wl-10*s, mx, top-18*s), fill=K, width=max(1, int(3*s)))
    c.d.line((mx, wl-22*s, mx-68*s, top+4*s), fill=K, width=max(1, int(2*s)))        # the sprit
    c.d.line((mx, top-18*s, bx+L/2+4*s, wl-12*s), fill=K); c.d.line((mx, top-18*s, mx-68*s, top+4*s), fill=K)
    c.d.line((bx-L/2+8*s, wl-10*s, bx-L/2+8*s, wl-68*s), fill=K, width=max(1, int(2*s)))
    c.d.polygon([(mx, top-18*s), (mx-12*s, top-15*s), (mx, top-11*s)], fill=Y, outline=K)   # bob
    c.d.polygon(hullp, fill=K); c.d.line((bx-L/2+2, wl-7*s, bx+L/2+3*s, wl-8*s), fill=Y)
    c.d.polygon([(bx-10*s, wl-8*s), (bx+4*s, wl-8*s), (bx+2*s, wl+5*s), (bx-8*s, wl+5*s)], fill=K, outline=R)   # leeboard
    c.d.rectangle((bx-L/2+14*s, wl-15*s, bx-L/2+30*s, wl-9*s), fill=K, outline=Y)
    c.d.line((bx-L/2+20*s, wl-15*s, bx-L/2+20*s, wl-23*s), fill=K, width=2); c.d.point((bx-L/2+20*s, wl-25*s), fill=K)   # skipper at the wheel
    c.d.line((bx-L/2-4*s, wl-4*s, bx-L/2-30*s, wl-1), fill=K)
    c.d.polygon([(bx-L/2-44*s, wl-4*s), (bx-L/2-28*s, wl-4*s), (bx-L/2-31*s, wl), (bx-L/2-42*s, wl)], fill=K)       # boat in tow
barge(104, 404, 1.0)
reflect(40, 172, 405, 70, (K, K, K, R), .85)
barge(318, 352, 0.36); reflect(296, 342, 353, 16, (K,), .9)
barge(226, 344, 0.22)
# a steamer far off, trailing smoke
c.d.polygon([(22, 352), (58, 352), (55, 356), (25, 356)], fill=K); c.d.rectangle((34, 346, 46, 352), fill=K); c.d.line((40, 346, 40, 338), fill=K, width=2)
for k in range(16): c.d.ellipse((40+k*4, 334-k*1.4-k*k*0.05, 46+k*5, 338-k*1.4), fill=K)
c.d.point((30, 350), fill=Y); c.d.point((50, 350), fill=Y)

# ---------- the Nellie ----------
nx, wl = 232, 506
hull = [(nx-92, wl-13)]+curve((nx-92, wl-13), (nx-10, wl-6), (nx+86, wl-17), 16)+curve((nx+86, wl-17), (nx+66, wl-2), (nx+40, wl), 6)+[(nx-70, wl)]+curve((nx-70, wl), (nx-92, wl-2), (nx-104, wl-15), 6)
c.d.polygon(hull, fill=WH, outline=K)
hm = poly_mask(hull); a = c.arr(); a[hm & (YY >= wl-3)] = B; a[hm & (YY == wl-4)] = K
a[hm & (XX < nx-60) & (BAY < .35) & (YY < wl-4)] = B; c.set(a)
c.d.line(curve((nx-92, wl-15), (nx-10, wl-8), (nx+86, wl-19), 16), fill=K, width=2)
c.d.line(curve((nx-90, wl-10), (nx-10, wl-3), (nx+80, wl-13), 16), fill=Y)
c.d.line((nx+86, wl-18, nx+130, wl-24), fill=K, width=2)                                   # bowsprit
c.d.line((nx+84, wl-12, nx+152, wl+32), fill=K)                                           # anchor cable, taut on the ebb
c.d.rectangle((nx-22, wl-22, nx+26, wl-12), fill=WH, outline=K)                           # coach roof
for x in (nx-14, nx-2, nx+10): c.d.ellipse((x, wl-20, x+5, wl-15), fill=Y, outline=K)
MM, MT = nx+34, wl-176
c.d.line((MM, wl-12, MM, MT), fill=K, width=3); c.d.line((MM, MT, MM, MT-22), fill=K)
c.d.line((MM-8, MT+34, MM+8, MT+34), fill=K, width=2)
c.d.polygon([(MM, MT-22), (MM-14, MT-18), (MM, MT-14)], fill=R, outline=K)                 # burgee
# boom with the mainsail stowed along it, gaff lowered on top
c.d.line((MM, wl-38, nx-62, wl-34), fill=K, width=2)
for k in range(13):
    x = MM-6-k*7.2; c.d.ellipse((x-5, wl-45+k*0.3, x+4, wl-36+k*0.3), fill=WH, outline=K)
c.d.line((MM-2, wl-46, nx-56, wl-41), fill=K, width=2)
c.d.line((nx-60, wl-34, MM, MT+34), fill=K)                                               # topping lift
c.d.line((MM, MT, nx+128, wl-24), fill=K); c.d.line((MM, MT+34, nx+86, wl-18), fill=K)   # stays
for off in (-10, -6, 7, 11): c.d.line((MM+off, wl-14, MM, MT+34), fill=K)
for yy in range(wl-22, MT+70, -8):
    f = (wl-14-yy)/(wl-14-MT-34); c.d.line((MM-10*(1-f), yy, MM+11*(1-f), yy), fill=K)
# furled jib on the bowsprit
for k in range(6): c.d.ellipse((nx+90+k*6, wl-26-k*0.8, nx+97+k*6, wl-20-k*0.8), fill=WH, outline=K)
# mizzen
ZX = nx-78
c.d.line((ZX, wl-12, ZX, wl-96), fill=K, width=2); c.d.line((ZX, wl-30, ZX-36, wl-27), fill=K, width=2)
for k in range(6): c.d.ellipse((ZX-8-k*5, wl-35, ZX-2-k*5, wl-29), fill=WH, outline=K)
c.d.line((ZX, wl-96, ZX-36, wl-27), fill=K); c.d.line((ZX, wl-96, nx-40, wl-14), fill=K)
# riding light on the forestay
lx, ly = MM+30, MT+92
c.d.line((lx, ly-6, lx, ly), fill=K); c.d.rectangle((lx-3, ly, lx+3, ly+7), fill=Y, outline=K)
for an in range(0, 360, 45): c.d.line((lx+7*math.cos(math.radians(an)), ly+3+7*math.sin(math.radians(an)), lx+11*math.cos(math.radians(an)), ly+3+11*math.sin(math.radians(an))), fill=Y)
# the five of them
def man(x, y, pose="stand"):
    if pose == "stand":
        c.d.line((x, y, x, y-13), fill=K, width=4); c.d.ellipse((x-3, y-20, x+3, y-14), fill=K); c.d.line((x-3, y-21, x+4, y-21), fill=K)
    elif pose == "sit":
        c.d.polygon([(x-4, y), (x+5, y), (x+3, y-10), (x-3, y-10)], fill=K); c.d.ellipse((x-3, y-16, x+3, y-10), fill=K); c.d.line((x+3, y-1, x+9, y-1), fill=K, width=2)
    elif pose == "lie":
        c.d.line((x-10, y-2, x+8, y-2), fill=K, width=4); c.d.ellipse((x+8, y-7, x+14, y-1), fill=K)
    elif pose == "buddha":
        c.d.polygon([(x-7, y), (x+7, y), (x+3, y-12), (x-3, y-12)], fill=K); c.d.ellipse((x-3, y-18, x+3, y-12), fill=K)
        c.d.line((x-3, y-8, x-7, y-3), fill=WH); c.d.line((x+3, y-8, x+7, y-3), fill=WH)
_before = c.arr()
man(nx+70, wl-18, "stand")        # the Director of Companies, in the bows looking to seaward
man(nx-8, wl-23, "lie")           # the Lawyer on the only rug
man(nx-40, wl-14, "sit"); c.d.rectangle((nx-32, wl-17, nx-25, wl-15), fill=WH, outline=K)    # the Accountant and his dominoes
man(nx-56, wl-14, "sit")          # the one who tells it
man(ZX+8, wl-15, "buddha")        # Marlow, cross-legged right aft, against the mizzen-mast
from scipy import ndimage as ndi
_after = c.arr(); _m = (_after != _before).any(-1); _rim = ndi.binary_dilation(_m) & ~_m & (YY < wl-12)
_after[_rim] = Y; c.set(_after)
reflect(nx-100, nx+90, wl+1, 44, (WH, WH, K, Y), .8)
for y in range(wl+2, wl+70, 3): c.d.line((MM-1+int(2*math.sin(y*.5)), y, MM+1+int(2*math.sin(y*.5)), y), fill=K)
# dinghy astern
c.d.line((nx-104, wl-10, nx-132, wl-2), fill=K)
c.d.polygon([(nx-160, wl-5), (nx-130, wl-5), (nx-135, wl+1), (nx-156, wl+1)], fill=WH, outline=K); c.d.line((nx-152, wl-3, nx-138, wl-3), fill=K)

# buoy, rowing boat
c.d.polygon([(44, 474), (58, 474), (55, 454), (47, 454)], fill=K, outline=Y); c.d.line((51, 454, 51, 444), fill=K, width=2); c.d.line((38, 475, 64, 475), fill=Y)
c.d.polygon([(330, 446), (366, 446), (360, 452), (336, 452)], fill=K); c.d.line((348, 446, 348, 438), fill=K, width=2); c.d.point((348, 436), fill=K)
c.d.line((344, 444, 328, 454), fill=K); c.d.line((352, 444, 370, 455), fill=K)
# ---------- foreground: mud, stakes and reeds at low water ----------
mud = YY > 572 + 8*np.sin(XX/43.0) + 5*fbm(30, 400, 2, 3)[0][None, :]
c.put(K, mud)
for x in range(0, W, 5):
    y0 = 574+8*math.sin(x/43.0); h = rng.integers(14, 46); lean = rng.normal(0, 5)
    c.d.line((x, y0+4, x+lean, y0-h), fill=K)
    if rng.random() < .4: c.d.ellipse((x+lean-1, y0-h-6, x+lean+1, y0-h+2), fill=K)
for px in (16, 30, 46, 356, 372, 386):
    h = rng.integers(40, 70); c.d.rectangle((px, 590-h, px+5, 600), fill=K); c.d.line((px+1, 590-h+3, px+1, 598), fill=R)
c.d.line((16, 552, 51, 548), fill=K, width=2)
for k in range(30): c.d.line((rng.integers(60, 340), rng.integers(584, 598), rng.integers(60, 340)+8, rng.integers(584, 598)), fill=R if k % 2 else B)
c.save()

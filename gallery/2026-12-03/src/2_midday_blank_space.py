# Midday — "The Blank Space". An invented chart of Marlow's river: "an immense snake
# uncoiled, with its head in the sea, its body at rest curving afar over a vast country,
# and its tail lost in the depths of the land." Hand-drawn chart manner, water-lined shores.
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from scipy import ndimage as ndi
rng = np.random.default_rng(1890)
c = Canvas(WH)

# ---------- geometry: the river ----------
def path(p0, p1, n, amps, seed):
    s = np.linspace(0, 1, n); r = np.random.default_rng(seed)
    d = np.array(p1, float)-np.array(p0, float); L = np.hypot(*d); u = d/L; nrm = np.array([-u[1], u[0]])
    off = np.zeros(n)
    for amp, freq in amps: off += amp*np.sin(s*2*math.pi*freq + r.uniform(0, 6.28))
    off *= np.sin(np.clip(s*1.15, 0, 1)*math.pi)**0.6 * 0.9 + 0.1
    return np.array(p0)[None, :] + s[:, None]*d[None, :] + off[:, None]*nrm[None, :], s
main, ms = path((38, 522), (352, 78), 500, [(62, 2.6), (20, 6.1), (7, 13.0)], 4)
mw = 3.0 + 10.5*(1-ms)**0.9 + 4*np.exp(-((ms-0.47)/0.05)**2) + 9*np.exp(-(ms/0.07)**2)
tribs = []
for s0, ang, ln, sd in [(0.22, 70, 120, 1), (0.36, -80, 110, 2), (0.50, 85, 130, 3), (0.63, -70, 100, 5), (0.78, 80, 80, 6), (0.86, -95, 70, 7), (0.97, 20, 40, 8)]:
    i = int(s0*499); p = main[i]; tdir = main[min(i+5, 499)]-main[max(i-5, 0)]
    a = math.atan2(tdir[1], tdir[0]) + math.radians(ang)
    q = (p[0]+ln*math.cos(a), p[1]+ln*math.sin(a))
    tp, ts = path(tuple(p), q, 160, [(9, 2.3), (4, 5.7)], sd)
    tribs.append((tp, (mw[i]*0.45)*(1-ts)**0.8 + 0.6))
P = np.vstack([main]+[t[0] for t in tribs]); Wd = np.concatenate([mw]+[t[1] for t in tribs])
field = np.full((H, W), 1e9, np.float32); dmain = np.full((H, W), 1e9, np.float32)
for y0 in range(0, H, 60):
    yy = YY[y0:y0+60].reshape(-1, 1); xx = XX[y0:y0+60].reshape(-1, 1)
    dd = np.hypot(xx-P[None, :, 0], yy-P[None, :, 1])
    field[y0:y0+60] = (dd-Wd[None, :]).min(1).reshape(-1, W)
coastn = fbm(40, 40, 4, 9)
sea = (XX*0.80 + (H-YY)*0.56 + 46*(coastn-0.5)) < 96
water = sea | (field < 0)
# islands in the wide lower reaches and at the mid-river pool
isl = np.zeros((H, W), bool)
for s0, l, w in [(0.10, 16, 4), (0.17, 12, 3.5), (0.27, 10, 3), (0.45, 13, 3.2), (0.49, 9, 2.6), (0.035, 9, 4)]:
    i = int(s0*499); p = main[i]; tdir = main[i+4]-main[i-4] if i > 4 else main[i+8]-main[i]
    a = math.atan2(tdir[1], tdir[0]); ca, sa = math.cos(a), math.sin(a)
    u = (XX-p[0])*ca + (YY-p[1])*sa; v = -(XX-p[0])*sa + (YY-p[1])*ca
    isl |= (u/l)**2 + (v/w)**2 < 1
water &= ~isl
land = ~water
dw = ndi.distance_transform_edt(water)       # inside water: distance to shore
dl = ndi.distance_transform_edt(land)        # inside land: distance to water

a = c.arr()
# ---------- water ----------
a[water & (BAY < 0.10)] = B
for lo in (2, 5, 9, 14, 20):
    a[water & (dw >= lo) & (dw < lo+1)] = B
a[sea & water & (dw > 22) & ((YY % 6) == 0) & (((XX + (YY//6)*7) % 19) < 9)] = B
# ---------- land tint: forest thick on the banks, thinning to nothing ----------
dens = np.clip(1.25 - dl/70.0, 0, 1) * (0.55+0.9*fbm(50, 50, 3, 21))
blank = np.exp(-(((XX-112)/100)**2 + ((YY-180)/100)**2))            # the white patch
dens *= np.clip(1.25-1.6*blank, 0, 1)
a[land & (BAY < 0.34*np.clip(dens, 0, 1))] = G
a[land & (dl < 2.2)] = Y                                              # sandy margin
c.set(a)
# rhumb lines from the rose, dotted
RX, RY = 104, 150
for k in range(16):
    an = k*math.pi/8
    for rr in range(58, 700, 3):
        x, y = int(RX+rr*math.cos(an)), int(RY+rr*math.sin(an))
        if 18 < x < W-18 and 18 < y < H-18 and (rr % (6 if k % 2 else 3) == 1):
            c.d.point((x, y), fill=K)
# equator
EQ = 262
for x in range(20, W-18, 9): c.d.line((x, EQ, x+4, EQ), fill=R)
# shoreline
a = c.arr(); edge = water & ndi.binary_dilation(land); a[edge] = K; c.set(a)
# trees
for gy in range(22, H-20, 6):
    for gx in range(22, W-20, 6):
        x = gx+rng.integers(-2, 3); y = gy+rng.integers(-2, 3)
        if not land[y, x] or dl[y, x] < 3: continue
        if rng.random() < dens[y, x]*0.95:
            if rng.random() < 0.18:                               # palm
                c.d.line((x, y+3, x, y-2), fill=K)
                for dx, dy in ((-3,-2),(3,-2),(-2,-4),(2,-4)): c.d.line((x, y-2, x+dx, y+dy), fill=G)
            else:
                c.d.ellipse((x-2, y-3, x+2, y+1), fill=G); c.d.point((x-1, y-2), fill=Y)
                c.d.line((x, y+1, x, y+3), fill=K); c.d.point((x+2, y+1), fill=K)
# hills (hachured ranges)
def ridge(pts, h=7):
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        n = int(math.hypot(x1-x0, y1-y0)/2.2)
        for i in range(n):
            t = i/n; x = x0+(x1-x0)*t; y = y0+(y1-y0)*t
            L = h*(0.6+0.4*math.sin(i*0.9))
            c.d.line((x-1, y+1, x-1-L*0.5, y+1+L), fill=K)
            if i % 2 == 0: c.d.line((x+1, y-1, x+1+L*0.4, y-1-L*0.6), fill=K)
ridge(curve((300, 300), (350, 330), (372, 400), 9)); ridge(curve((262, 352), (300, 372), (322, 425), 7), 6)
ridge(curve((40, 318), (70, 340), (64, 392), 6), 6); ridge(curve((205, 44), (250, 34), (296, 46), 6), 5)
# swamps
for sx, sy in [(196, 432), (176, 452), (214, 452), (150, 300), (134, 316)]:
    for k in range(5):
        x = sx+rng.integers(-12, 12); y = sy+rng.integers(-7, 7)
        if land[y, x]:
            c.d.line((x-4, y, x+4, y), fill=B); c.d.line((x, y, x, y-3), fill=K); c.d.line((x-2, y, x-3, y-2), fill=K); c.d.line((x+2, y, x+3, y-2), fill=K)
# sandbanks
for s0, side in [(0.13, 1), (0.21, -1), (0.31, 1), (0.40, -1), (0.56, 1)]:
    i = int(s0*499); p = main[i]; tdir = main[i+4]-main[i-4]; nn = np.array([-tdir[1], tdir[0]]); nn = nn/np.hypot(*nn)
    q = p + side*nn*mw[i]*0.45
    for k in range(26):
        x = int(q[0]+rng.normal(0, 3.2)); y = int(q[1]+rng.normal(0, 2.2))
        if water[y, x]: c.d.point((x, y), fill=K if k % 3 else Y)
# soundings
f5 = font(7, "sans")
for k in range(150):
    x = int(rng.integers(22, W-24)); y = int(rng.integers(22, H-26))
    if water[y, x] and dw[y, x] > 4.5 and (sea[y, x] or rng.random() < .9):
        if (YY[y, x] > 430 and x < 140) and rng.random() < .45: continue
        c.d.rectangle((x-1, y, x+7, y+7), fill=WH)
        c.d.text((x, y), str(int(min(40, 2+dw[y, x]*rng.uniform(.8, 1.9)))), font=f5, fill=K)
# the route, in red
upto = int(0.925*499)
for i in range(6, upto, 7):
    c.d.line((main[i][0], main[i][1], main[i+3][0], main[i+3][1]), fill=R, width=2)
# stations & villages
fi = font(11, "serif-italic"); fs = font(9, "serif-italic")
def station(s0, name, dx, dy, big=True):
    i = int(s0*499); p = main[i]; tdir = main[min(i+4, 499)]-main[i-4]; nn = np.array([-tdir[1], tdir[0]]); nn = nn/np.hypot(*nn)
    q = p + nn*(mw[i]+4)*(1 if dx >= 0 else -1)
    if not land[int(q[1]), int(q[0])]: q = p - nn*(mw[i]+4)*(1 if dx >= 0 else -1)
    x, y = q
    c.d.ellipse((x-4, y-4, x+4, y+4), fill=WH, outline=R, width=2); c.d.point((x, y), fill=K)
    c.d.line((x, y-4, x, y-11), fill=K); c.d.polygon([(x, y-11), (x+6, y-9), (x, y-7)], fill=R)
    tw = c.d.textlength(name, font=fi)
    tx, ty = x+dx-(tw if dx < 0 else 0), y+dy
    c.d.rectangle((tx-2, ty+1, tx+tw+1, ty+12), fill=WH); c.d.text((tx, ty), name, font=fi, fill=K)
station(0.075, "Company's Stn", 8, -18); station(0.47, "Central Station", 8, 2); station(0.925, "Inner Station", -8, -16)
for s0, sd in [(0.16, 1), (0.26, -1), (0.33, 1), (0.58, -1), (0.66, 1), (0.74, -1), (0.83, 1)]:
    i = int(s0*499); p = main[i]; tdir = main[i+4]-main[i-4]; nn = np.array([-tdir[1], tdir[0]]); nn = nn/np.hypot(*nn)
    x, y = p + sd*nn*(mw[i]+6)
    for dx in (-4, 1, 6): c.d.polygon([(x+dx-2, y+2), (x+dx, y-2), (x+dx+2, y+2)], fill=Y, outline=K)
# the steamboat, two-thirds of the way up
i = int(0.685*499); x, y = main[i]
c.d.ellipse((x-9, y-9, x+9, y+9), fill=WH, outline=K)
c.d.polygon([(x-6, y+1), (x+6, y+1), (x+4, y+4), (x-5, y+4)], fill=K); c.d.rectangle((x-4, y-2, x+2, y+1), fill=R)
c.d.line((x, y-2, x, y-6), fill=K, width=2); c.d.point((x+2, y-7), fill=K); c.d.point((x+4, y-8), fill=K)

# ---------- compass rose, in the blank ----------
c.d.ellipse((RX-56, RY-56, RX+56, RY+56), outline=K); c.d.ellipse((RX-52, RY-52, RX+52, RY+52), outline=K)
for k in range(72):
    an = k*math.pi/36; r0 = 52 if k % 2 else 47
    c.d.line((RX+r0*math.cos(an), RY+r0*math.sin(an), RX+56*math.cos(an), RY+56*math.sin(an)), fill=K)
c.d.ellipse((RX-40, RY-40, RX+40, RY+40), outline=Y, width=3)
def point(an, L, wd, c1, c2):
    tip = (RX+L*math.sin(an), RY-L*math.cos(an))
    l = (RX+wd*math.sin(an-math.pi/2), RY-wd*math.cos(an-math.pi/2)); r = (RX+wd*math.sin(an+math.pi/2), RY-wd*math.cos(an+math.pi/2))
    c.d.polygon([(RX, RY), l, tip], fill=c1, outline=K); c.d.polygon([(RX, RY), r, tip], fill=c2, outline=K)
for k in range(16):
    if k % 2: point(k*math.pi/8, 30, 4, G, WH)
for k in range(8):
    if k % 2: point(k*math.pi/4, 40, 6, B, WH)
for k in range(4): point(k*math.pi/2, 50, 8, K, WH if k else R)
c.d.ellipse((RX-4, RY-4, RX+4, RY+4), fill=Y, outline=K)
c.d.polygon([(RX, RY-70), (RX-5, RY-58), (RX, RY-61), (RX+5, RY-58)], fill=R, outline=K)        # north mark
c.d.text((RX-4, RY-84), "N", font=font(12, "serif-bold"), fill=K)
# the blank space, lettered
fb = font(11, "serif")
for i, ch in enumerate("UNEXPLORED"):
    x = 30 + i*13.5; y = 212 + 4*math.sin(i/9*math.pi)
    c.d.rectangle((x-2, y, x+10, y+12), fill=WH); c.d.text((x, y), ch, font=fb, fill=K)
c.d.rectangle((318, EQ-5, 372, EQ+5), fill=WH); c.d.text((321, EQ-6), "EQUATOR", font=font(10, "serif"), fill=R)
for i, ch in enumerate("THE SEA"): c.d.text((26+i*9, 566-i*1.5), ch, font=font(10, "serif-italic"), fill=B)
# a ship and a spout out at sea
c.d.polygon([(30, 470), (46, 470), (43, 474), (32, 474)], fill=K); c.d.line((37, 470, 37, 458), fill=K); c.d.polygon([(38, 459), (38, 468), (45, 468)], fill=WH, outline=K); c.d.polygon([(36, 460), (36, 468), (30, 468)], fill=WH, outline=K)
c.d.arc((60, 548, 76, 560), 180, 360, fill=K, width=2); c.d.line((68, 548, 66, 542), fill=B); c.d.line((68, 548, 71, 542), fill=B)

# ---------- cartouche ----------
x0, y0, x1, y1 = 222, 462, 380, 578
c.d.rectangle((x0, y0, x1, y1), fill=WH, outline=K, width=2); c.d.rectangle((x0+4, y0+4, x1-4, y1-4), outline=R)
for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)): c.d.ellipse((cx-5, cy-5, cx+5, cy+5), fill=Y, outline=K); c.d.ellipse((cx-2, cy-2, cx+2, cy+2), fill=K)
def ctext(y, s, f, col=K):
    tw = c.d.textlength(s, font=f); c.d.text(((x0+x1)/2-tw/2, y), s, font=f, fill=col)
ctext(y0+9, "A CHART", font(17, "serif-bold")); ctext(y0+29, "of the", font(11, "serif-italic"))
ctext(y0+41, "GREAT RIVER", font(15, "serif-bold"), R)
c.d.line((x0+30, y0+61, x1-30, y0+61), fill=K); c.d.polygon([((x0+x1)/2-3, y0+61), ((x0+x1)/2, y0+58), ((x0+x1)/2+3, y0+61), ((x0+x1)/2, y0+64)], fill=K)
ctext(y0+66, "“resembling an immense", font(10, "serif-italic")); ctext(y0+77, "snake uncoiled”", font(10, "serif-italic"))
# scale bar
bx = x0+24
for k in range(5): c.d.rectangle((bx+k*22, y0+95, bx+k*22+22, y0+99), fill=K if k % 2 == 0 else WH, outline=K)
for k, lab in enumerate(("0", "", "100", "", "200", "")): c.d.text((bx+k*22-3, y0+101), lab, font=f5, fill=K)
c.d.text((x1-34, y0+101), "miles", font=font(8, "serif-italic"), fill=K)

# ---------- neatline with graduations ----------
c.d.rectangle((0, 0, W-1, H-1), outline=WH, width=7)
c.d.rectangle((7, 7, W-8, H-8), outline=K, width=2); c.d.rectangle((16, 16, W-17, H-17), outline=K)
for x in range(9, W-9, 12):
    if (x//12) % 2 == 0: c.d.rectangle((x, 10, min(x+11, W-10), 14), fill=K); c.d.rectangle((x, H-15, min(x+11, W-10), H-11), fill=K)
    else: c.d.rectangle((x, 10, min(x+11, W-10), 14), fill=WH); c.d.rectangle((x, H-15, min(x+11, W-10), H-11), fill=WH)
for y in range(9, H-9, 12):
    col = K if (y//12) % 2 == 0 else WH
    c.d.rectangle((10, y, 14, min(y+11, H-10)), fill=col); c.d.rectangle((W-15, y, W-11, min(y+11, H-10)), fill=col)
for cx, cy in ((7, 7), (W-17, 7), (7, H-17), (W-17, H-17)): c.d.rectangle((cx, cy, cx+9, cy+9), fill=R, outline=K)
c.save()

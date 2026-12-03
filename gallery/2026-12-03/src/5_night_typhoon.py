# Night — "Typhoon". The steamer Nan-Shan under Captain MacWhirr, who "had sailed over the
# surface of the oceans as some men go skimming over the years of existence", meeting the
# thing itself. Engraved seas: every wave is contour-hatched along its own crest. Mostly black.
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from scipy import ndimage as ndi
rng = np.random.default_rng(1902)
c = Canvas(K)
LX0 = 286                                            # where the lightning comes down

# ---------- sky: cloud bellies lit from inside ----------
cl = fbm(90, 40, 5, 4)
lit = np.exp(-(np.abs(XX-LX0-0.15*(260-YY))/130)**1.5)
t = np.clip((cl-0.42)*2.2, 0, 1)*(0.25+0.95*lit) + 0.10*lit
c.put(ramp(t, [K, K, B, B, WH], hatch(25, 4.0)*0.6+BAY*0.4))
# lightning
def bolt(x, y, ang, L, wdt, depth=0):
    pts = [(x, y)]
    while L > 0 and y < 330:
        seg = rng.uniform(8, 22); ang += rng.normal(0, 0.45); ang = max(min(ang, 2.4), 0.7)
        x += seg*math.cos(ang); y += seg*math.sin(ang); pts.append((x, y)); L -= seg
        if depth < 2 and rng.random() < 0.30: bolt(x, y, ang+rng.choice([-0.8, 0.8]), L*0.45, max(1, wdt-1), depth+1)
    if wdt > 1: c.d.line(pts, fill=Y, width=wdt+2)
    c.d.line(pts, fill=WH, width=wdt)
bolt(LX0+34, -4, 1.75, 300, 3)

# ---------- seas ----------
def peak(x, lam, ph, sharp=2.4): return (0.5+0.5*np.cos((x-ph)*2*math.pi/lam))**sharp
xs = np.arange(W, dtype=np.float32)
def wave(crest, period, bright=1.0, seed=0, foam=1.0, spray=True):
    cr = crest[None, :]
    m = YY >= cr
    dep = (YY-cr)
    slope = np.gradient(crest)[None, :]
    tone = np.clip(dep/130.0, 0, 1)**0.55
    tone = tone*1.05 + 0.20 - 0.30*bright*np.exp(-np.abs(XX-LX0)/170) + 0.12*(fbm(30, 12, 3, seed)-0.5)
    f = (dep + 6*fbm(40, 20, 2, seed+3))/period; thr = np.abs((f-np.floor(f))-0.5)*2
    c.put(ramp(tone, [WH, B, B, K, K], thr*0.8+BAY*0.2), m)
    # foam along the crest, thicker where the crest is high and steep
    hi = (crest.max()-crest)/(np.ptp(crest)+1e-6)
    fw = foam*(2+13*hi[None, :]**1.5)*(0.35+1.3*fbm(9, 9, 3, seed+7))
    fm = m & (dep < fw)
    c.put(WH, fm)
    a = c.arr(); a[m & (dep >= fw) & (dep < fw+2.5) & (BAY < .6)] = B
    # foam veins streaming down the back of the wave
    veins = m & (dep < 60*hi[None, :]+8) & (np.sin((XX+dep*1.6)*0.45+5*fbm(20, 20, 2, seed+9)) > 0.93-0.25*hi[None, :]) & (BAY < .85)
    a[veins] = WH; c.set(a)
    if spray:
        for x in range(0, W, 2):
            if hi[x] > 0.55:
                for k in range(int(9*hi[x]*foam)):
                    dx = -abs(rng.normal(0, 16)); dy = -abs(rng.normal(0, 11))*hi[x]
                    c.d.point((x+dx, crest[x]+dy), fill=WH if rng.random() < .8 else B)

# far ridges
wave(292 - 34*peak(xs, 250, 60) - 14*peak(xs, 97, 20) - 6*np.sin(xs/13.0), 3.2, 1.0, 1, 0.7)
# the wall on the left, about to come aboard
wall = 392 - 262*np.clip((205-xs)/205, 0, 1)**1.35 - 16*peak(xs, 120, 330) + 5*np.sin(xs/9.0)
wave(wall, 4.2, 1.2, 2, 1.5)
# its curling lip
lip = [(0, 118)]+curve((0, 118), (80, 96), (150, 150), 14)+curve((150, 150), (176, 176), (168, 206), 8)+curve((168, 206), (140, 170), (96, 160), 8)+curve((96, 160), (40, 150), (0, 170), 8)
lm = poly_mask(lip); a = c.arr(); a[lm] = WH
a[lm & (np.sin(XX*0.5+YY*0.35+4*fbm(12, 12, 2, 5)) > 0.55) & (YY > 128+0.2*XX)] = B; c.set(a)
for k in range(11):                                   # claws of foam
    x0 = 60+k*10; y0 = 150+ (k*5.5 if k < 9 else 50+(k-9)*6)
    tip = (x0+16+rng.integers(0, 8), y0+22+rng.integers(0, 14))
    c.d.polygon([(x0-5, y0-4), (x0+7, y0-2), tip], fill=WH)
    c.d.ellipse((tip[0]-2, tip[1]-2, tip[0]+2, tip[1]+2), fill=WH)
for k in range(260):
    x = rng.uniform(40, 215); y = 130+0.5*x+abs(rng.normal(0, 34)); c.d.point((x, y), fill=WH)
    if k % 9 == 0: c.d.ellipse((x-1, y-1, x+1, y+1), fill=WH)

# ---------- the Nan-Shan, climbing ----------
SWd, SHt = 230, 150
sh = Image.new("RGBA", (SWd, SHt), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
wl = 124; x0, x1 = 16, 214
hullp = [(x0, wl-22), (x0+6, wl-24), (x1-22, wl-26), (x1, wl-34), (x1-10, wl+8), (x1-26, wl+14), (x0+16, wl+14), (x0+4, wl)]
sd.polygon(hullp, fill=K+(255,))
sd.polygon([(x0+5, wl+2), (x1-9, wl+2), (x1-11, wl+8), (x1-26, wl+14), (x0+16, wl+14), (x0+8, wl+6)], fill=R+(255,))
sd.line((x0+5, wl+1, x1-8, wl+1), fill=WH+(255,))
sd.line((x0+2, wl-21, x1-22, wl-25), fill=WH+(255,)); sd.line((x1-22, wl-25, x1, wl-33), fill=WH+(255,))
for x in range(x0+14, x1-24, 9): sd.point((x, wl-12), fill=Y+(255,))                       # portholes
for x in range(x0+10, x1-30, 4): sd.line((x, wl-25, x, wl-29), fill=WH+(255,))            # rails
sd.line((x0+8, wl-29, x1-30, wl-31), fill=WH+(255,))
# midship house, bridge, funnel
sd.rectangle((86, wl-44, 148, wl-27), fill=WH+(255,), outline=K+(255,))
for x in range(91, 146, 8): sd.rectangle((x, wl-39, x+3, wl-34), fill=Y+(255,), outline=K+(255,))
sd.rectangle((122, wl-58, 150, wl-44), fill=WH+(255,), outline=K+(255,)); sd.rectangle((126, wl-55, 146, wl-50), fill=Y+(255,), outline=K+(255,))
sd.line((118, wl-58, 154, wl-58), fill=K+(255,), width=2); sd.line((118, wl-60, 154, wl-60), fill=WH+(255,))
sd.rectangle((98, wl-84, 112, wl-44), fill=Y+(255,), outline=K+(255,)); sd.rectangle((98, wl-84, 112, wl-74), fill=K+(255,)); sd.line((98, wl-73, 112, wl-73), fill=R+(255,), width=2)
sd.line((97, wl-84, 113, wl-84), fill=WH+(255,))
for bx in (84, 152):                                                                       # boats in davits
    sd.polygon([(bx-10, wl-48), (bx+10, wl-48), (bx+7, wl-44), (bx-7, wl-44)], fill=WH+(255,), outline=K+(255,))
# poop and forecastle houses, masts and derricks, lights
sd.rectangle((24, wl-34, 50, wl-24), fill=WH+(255,), outline=K+(255,)); sd.rectangle((176, wl-38, 196, wl-28), fill=WH+(255,), outline=K+(255,))
for mx, mh in ((64, 92), (168, 98)):
    sd.line((mx, wl-26, mx, wl-mh), fill=WH+(255,), width=2); sd.line((mx-1, wl-26, mx-1, wl-mh), fill=K+(255,))
    sd.line((mx, wl-34, mx-24, wl-62), fill=WH+(255,)); sd.line((mx, wl-34, mx+24, wl-62), fill=WH+(255,))
    sd.line((mx, wl-mh, mx-26, wl-27), fill=WH+(255,)); sd.line((mx, wl-mh, mx+26, wl-27), fill=WH+(255,))
    sd.ellipse((mx-2, wl-mh-4, mx+2, wl-mh), fill=Y+(255,))
sd.ellipse((150, wl-64, 154, wl-60), fill=R+(255,)); sd.ellipse((x1-6, wl-38, x1-2, wl-34), fill=Y+(255,))
sd.line((18, wl-24, 18, wl-44), fill=WH+(255,)); sd.polygon([(18, wl-44), (6, wl-42), (10, wl-39), (4, wl-36), (18, wl-36)], fill=R+(255,))
# two figures on the bridge wing, holding on
for fx in (134, 142): sd.line((fx, wl-60, fx, wl-66), fill=K+(255,), width=2); sd.point((fx, wl-68), fill=K+(255,))
sh = sh.rotate(15, resample=Image.NEAREST, expand=True)
al = np.asarray(sh)[:, :, 3] > 0
# lightning rim on the weather side of everything dark
shp = np.asarray(sh).copy()
dark = al & (shp[:, :, :3].sum(-1) == 0)
rim = dark & ~np.roll(al, 1, axis=0)
shp[rim] = WH+(255,)
sh = Image.fromarray(shp)
PX, PY = 150, 236
# smoke, torn flat to leeward, drawn behind
fx, fy = 266, 312
for k in range(70):
    t_ = k/69; x = fx - 190*t_ + rng.normal(0, 3); y = fy - 20*t_**0.5 + 18*t_*t_ + rng.normal(0, 2+6*t_)
    rr = 3+9*t_
    c.d.ellipse((x-rr*1.6, y-rr*.6, x+rr*1.6, y+rr*.6), fill=K)
    c.d.arc((x-rr*1.6, y-rr*.6, x+rr*1.6, y+rr*.6), 180, 330, fill=WH if (t_ < .35 and k % 2) else B)
c.im.paste(sh, (PX, PY), sh); c.set(c.arr())
# green water coming over the bow, white at the stem
for k in range(160):
    x = PX+190+rng.normal(0, 16); y = PY+70+rng.normal(0, 16)
    c.d.point((x, y), fill=WH)
    if k % 5 == 0: c.d.ellipse((x-2, y-1, x+1, y+2), fill=WH)

# ---------- nearer seas, over the ship's foot ----------
wave(428 - 54*peak(xs, 330, 250, 2.0) - 22*peak(xs, 140, 20) + 6*np.sin(xs/11.0) + 0.06*(xs-200), 4.6, 0.9, 11, 1.2)
wave(520 - 50*peak(xs, 280, 90, 2.2) - 18*peak(xs, 110, 300) + 5*np.sin(xs/8.0), 5.6, 0.6, 12, 1.4)

# ---------- rain, driven ----------
a = c.arr()
for k in range(1500):
    x = rng.integers(0, W+120); y = rng.integers(-20, H); L = rng.integers(6, 20)
    col = WH if rng.random() < .22 else B
    for i in range(L):
        xx_, yy_ = x-int(i*0.62), y+i
        if 0 <= xx_ < W and 0 <= yy_ < H and (a[yy_, xx_] == 0).all(): a[yy_, xx_] = col
c.set(a)
c.save()

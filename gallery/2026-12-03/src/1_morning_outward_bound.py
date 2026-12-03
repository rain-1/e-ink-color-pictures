# Morning — "Outward Bound". A barque (Conrad's Otago, his only command) slipping out of
# harbour at dawn. Chromolithograph manner: screened sky, drawn rigging, full six inks.
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
rng = np.random.default_rng(1857)
c = Canvas()
HOR = 352; SX, SY = 34, HOR+2

# ---------- sky ----------
r = np.hypot(XX-SX, (YY-SY)*1.25)
t = 0.80*(YY/HOR)**1.25 + 0.34*np.exp(-r/150) + 0.05*(fbm(160,30,3,3)-0.5)
sky = ramp(t, [B, B, WH, WH, Y, Y, R])
c.put(sky)
# cloud bars: dark tops, burning undersides
cl = fbm(150, 16, 4, 11) + 0.10*np.sin(YY/23.0)
under = np.roll(cl, -5, axis=0) - cl
cm = (cl > 0.565) & (YY > 40) & (YY < HOR-14)
ct = np.clip(0.42 - under*9 + 0.5*np.exp(-r/170) - 0.25*(1-YY/HOR), 0, 1)
c.put(ramp(ct, [B, B, R, Y, WH]), cm)
# last stars
for _ in range(26):
    x, y = rng.integers(0, W), rng.integers(4, 90)
    c.d.point((x, y), fill=WH)
    if rng.random() < .3: c.d.line((x-1, y, x+1, y), fill=WH); c.d.line((x, y-1, x, y+1), fill=WH)
# sun
c.d.ellipse((SX-30, SY-30, SX+30, SY+30), fill=Y)
c.d.ellipse((SX-24, SY-24, SX+24, SY+24), fill=WH)
for k in range(28):
    a = math.pi + k*math.pi/27
    if k % 2: c.d.line((SX+36*math.cos(a), SY+36*math.sin(a), SX+(50+8*(k%4))*math.cos(a), SY+(50+8*(k%4))*math.sin(a)), fill=Y)

# ---------- far shore + headland with lighthouse (right) ----------
far = [(0, HOR)]
for x in range(0, W+1, 4): far.append((x, HOR-5-4*math.sin(x/37.0)-3*math.sin(x/11.0)))
far.append((W, HOR)); c.d.polygon(far, fill=B)
hl = [(250, HOR+2)]
for x in range(250, W+1, 2):
    u = (x-250)/150
    hl.append((x, HOR - 78*u**0.7 - 6*math.sin(x/9.0)*u - 4*math.sin(x/3.7)*u))
hl.append((W, HOR+2))
hm = poly_mask(hl)
ht = 0.25 + 0.5*fbm(14, 9, 3, 5) + 0.25*(1-(XX-250)/150)
c.put(ramp(ht, [K, K, G, G, Y]), hm)
# tree tufts on the headland
for _ in range(170):
    x = rng.integers(262, W); y = rng.integers(HOR-80, HOR)
    if hm[y, x]:
        rr = rng.integers(2, 5)
        c.d.pieslice((x-rr, y-rr, x+rr, y+rr), 180, 360, fill=K)
        c.d.arc((x-rr, y-rr, x+rr, y+rr), 200, 300, fill=G)
# houses
for hx, hy, hw in [(300,HOR-22,12),(316,HOR-30,10),(332,HOR-26,14),(352,HOR-40,11),(368,HOR-36,13),(286,HOR-12,10),(384,HOR-52,10),(340,HOR-10,16)]:
    c.d.rectangle((hx, hy, hx+hw, hy+8), fill=WH, outline=K)
    c.d.polygon([(hx-1, hy), (hx+hw/2, hy-6), (hx+hw+1, hy)], fill=R, outline=K)
    c.d.point((hx+3, hy+4), fill=Y); c.d.point((hx+hw-3, hy+4), fill=K)
    c.d.line((hx+hw-3, hy-5, hx+hw-3, hy-8), fill=K)
# lighthouse on the point
LX, LY = 374, HOR-106
beam = poly_mask([(LX, LY-34), (LX-150, LY-62), (LX-150, LY-28)])
a = c.arr(); bm = beam & (BAY < 0.30); a[bm] = Y; c.set(a)
c.d.polygon([(LX-7, LY+34), (LX+7, LY+34), (LX+4, LY-28), (LX-4, LY-28)], fill=WH, outline=K)
for yy in (LY-18, LY-2, LY+14):
    c.d.polygon([(LX-5-(yy-LY+28)*0.05, yy), (LX+5+(yy-LY+28)*0.05, yy), (LX+5+(yy-LY+34)*0.05, yy+7), (LX-5-(yy-LY+34)*0.05, yy+7)], fill=R)
c.d.rectangle((LX-6, LY-30, LX+6, LY-28), fill=K)
c.d.rectangle((LX-4, LY-38, LX+4, LY-30), fill=Y, outline=K)
c.d.polygon([(LX-6, LY-38), (LX, LY-46), (LX+6, LY-38)], fill=K); c.d.line((LX, LY-46, LX, LY-52), fill=K)
c.d.rectangle((LX+7, LY+24, LX+22, LY+34), fill=WH, outline=K); c.d.polygon([(LX+6, LY+24), (LX+14, LY+18), (LX+23, LY+24)], fill=R, outline=K)

# ---------- sea ----------
seam = YY >= HOR
d = (YY-HOR)/(H-HOR)
gl = np.exp(-((XX-SX)/(16+90*d))**2)
st = 0.30 + 0.45*d + 0.10*np.sin(YY*0.9 + 3*fbm(60,6,2,8)*6) - 0.55*gl*(1-0.5*d)
sea = ramp(st, [WH, Y, B, B, K])
c.put(sea, seam)
# wavelets: light dashes and dark troughs, growing toward the viewer
for _ in range(1500):
    y = int(HOR + 2 + (H-HOR-4)*rng.random()**1.1); x = int(rng.integers(-10, W))
    dd = (y-HOR)/(H-HOR); L = int(3+dd*22*rng.random()+dd*4)
    g = math.exp(-((x-SX)/(16+90*dd))**2)
    col = Y if rng.random() < g*1.1 else (WH if rng.random() < 0.55 else K)
    c.d.line((x, y, x+L, y), fill=col)
    if dd > .45 and col != K: c.d.arc((x, y-2, x+L, y+3), 190, 350, fill=col)

# ---------- the barque (bow to the left, toward the sun) ----------
WL = 408                                  # waterline
def hull():
    top = [(92,372)]+curve((92,372),(190,386),(300,370),20)+[(306,368)]
    stern = [(306,368),(303,384),(292,WL)]
    keel = [(292,WL),(118,WL)]
    bow = curve((118,WL),(100,398),(84,370),8)
    return top+stern+keel+bow
hp = hull(); c.d.polygon(hp, fill=K)
hmk = poly_mask(hp)
a = c.arr()
band = hmk & (YY >= 381) & (YY <= 386) & (XX > 104) & (XX < 298)
a[band] = WH
ports = band & (((XX-108) % 14) < 6) & (YY >= 382) & (YY <= 385); a[ports] = K
a[hmk & (YY >= WL-4)] = R
a[hmk & (YY == WL-5)] = WH
c.set(a)
c.d.line(curve((92,372),(190,386),(300,370),20)+[(306,368)], fill=Y)       # gilt sheer line
c.d.line((84,370,40,352), fill=K, width=2); c.d.line((84,372,60,366), fill=K)  # bowsprit + dolphin striker
c.d.line((66,360,68,374), fill=K)
# reflection
for y in range(WL+1, WL+46):
    dd = (y-WL)/46
    for x0 in range(110, 300, 3):
        if rng.random() > dd*0.9 and (y % 2 == 0 or rng.random() < .5):
            sh = int(3*math.sin(y*0.7+x0*0.05))
            c.d.line((x0+sh, y, x0+sh+2, y), fill=K if rng.random() > 0.12 else R)
# deck furniture
c.d.rectangle((150,366,176,376), fill=WH, outline=K); c.d.rectangle((215,368,236,378), fill=WH, outline=K)
c.d.rectangle((262,362,290,372), fill=WH, outline=K)
for x in (155,163,171,220,229,268,276,284): c.d.point((x, 371-(x>260)*4), fill=K)
c.d.polygon([(196,372),(212,372),(209,377),(199,377)], fill=WH, outline=K)       # boat on skids
c.d.line((282,362,282,350), fill=K); c.d.ellipse((279,353,285,359), outline=K)          # wheel
for x in (125,144,182,205,244,255,296):                                               # crew
    c.d.line((x, 370-(x>260)*6, x, 376-(x>260)*6), fill=K, width=2); c.d.point((x, 368-(x>260)*6), fill=R if x in (144,244) else K)

masts = [  # x, deck y, yard levels (royal yard .. course yard), foot, truck
    (136, 372, [146,168,196,228,266], 318, 128),
    (192, 376, [126,150,180,214,256], 314, 106),
]
MZ = (248, 372, 148)
def sail(x, yt, yb, wt, wb, belly=7, lean=-5):
    top = [(x-wt, yt+1), (x+wt, yt+1)]
    right = curve((x+wt, yt+1), (x+wb+lean*0.2, (yt+yb)/2), (x+wb, yb), 8)
    bot = curve((x+wb, yb), (x+lean, yb-belly), (x-wb, yb), 12)
    left = curve((x-wb, yb), (x-wb+lean*1.6, (yt+yb)/2), (x-wt, yt+1), 8)
    pts = top+right+bot+left
    m = poly_mask(pts)
    u = np.clip((XX-(x-wb))/(2*wb), 0, 1); v = np.clip((YY-yt)/(yb-yt), 0, 1)
    tone = 0.02 + 0.50*u**2.2 + 0.06*v
    a = c.arr()
    seams = hatch(0, 7.0)
    a[m] = WH
    a[m & (tone > seams*1.25)] = B
    a[m & (u < 0.16) & (BAY < 0.75)] = Y                  # sun-struck luff
    c.set(a)
    c.d.line(pts+[pts[0]], fill=K)
    for k in range(-3, 4):                                 # reef points
        rx = x+k*wb/3.6; c.d.line((rx, yt+(yb-yt)*0.3, rx, yt+(yb-yt)*0.3+3), fill=K)
for (x, dk, yards, foot, truck) in masts:
    c.d.line((x, dk, x, truck), fill=K, width=3); c.d.line((x, truck, x, truck-14), fill=K)
    ws = [15, 21, 28, 34, 40, 43]
    lv = yards+[foot]
    for i in range(5):
        if i == 4 and x == 192:      # main course clewed up in bunts, harbour style
            yt = lv[i]
            for k in range(8):
                cx = x-36+k*10.3
                c.d.pieslice((cx-6, yt-3, cx+6, yt+13), 0, 180, fill=WH, outline=K)
            continue
        sail(x, lv[i], lv[i+1]-5, ws[i], ws[i+1])
    for i, yv in enumerate(yards):
        c.d.line((x-ws[i]-3, yv, x+ws[i]+3, yv), fill=K, width=2)
        c.d.line((x-ws[i]-3, yv, x+24, yv+ (30 if i < 4 else 40)), fill=K)            # braces aft
    # shrouds + ratlines
    for sgn in (-1, 1):
        for off in (9, 13, 17):
            c.d.line((x+sgn*off, dk, x+sgn*2, yards[3]+2), fill=K)
    for yy in range(yards[4]+52 if False else dk-6, yards[3]+24, -6):
        f = (dk-yy)/(dk-yards[3]); wv = 17*(1-f)+2*f
        c.d.line((x-wv, yy, x+wv, yy), fill=K)
# mizzen: spanker + gaff topsail
mx, mdk, mtr = MZ
c.d.line((mx, mdk-6, mx, mtr), fill=K, width=3); c.d.line((mx, mtr, mx, mtr-12), fill=K)
sp = [(mx+2, 262), (mx+48, 236), (mx+58, 350), (mx+2, 352)]
gt = [(mx+2, 166), (mx+2, 256), (mx+46, 231)]
for pts in (sp, gt):
    m = poly_mask(pts); a = c.arr(); a[m] = WH
    u = np.clip((XX-mx)/58, 0, 1); a[m & ((0.03+0.45*u**2) > hatch(0, 7.0)*1.25)] = B; c.set(a)
    c.d.line(pts+[pts[0]], fill=K)
c.d.line((mx, 262, mx+50, 235), fill=K, width=2); c.d.line((mx, 353, mx+60, 351), fill=K, width=2)
for off in (8, 12): 
    c.d.line((mx-off, mdk-4, mx-1, 236), fill=K); c.d.line((mx+off, mdk-8, mx+1, 236), fill=K)
# jibs
tips = [(42,353),(54,357),(68,362)]
heads = [(134,150),(134,178),(134,206)]
for (tx, ty), (hx, hy) in zip(tips, heads):
    clew = (hx-14, hy+ (318-hy)*0.86)
    pts = [(tx, ty)]+curve((tx,ty),((tx+hx)/2-5,(ty+hy)/2+4),(hx-3,hy),8)+curve((hx-3,hy),(hx-4,(hy+clew[1])/2),clew,6)+curve(clew,((clew[0]+tx)/2,(clew[1]+ty)/2-6),(tx,ty),8)
    m = poly_mask(pts); a = c.arr(); a[m] = WH
    a[m & ((0.05+0.4*np.clip((XX-tx)/90,0,1)**2) > hatch(62, 6.0)*1.2)] = B
    a[m & (np.abs((YY-ty)-(XX-tx)*(hy-ty)/(hx-3-tx)) < 3) & (BAY < .7)] = Y
    c.set(a); c.d.line(pts+[pts[0]], fill=K)
# stays
c.d.line((136,128,40,352), fill=K); c.d.line((192,106,136,150), fill=K); c.d.line((192,150,136,228), fill=K)
c.d.line((248,148,192,150), fill=K); c.d.line((248,190,192,256), fill=K); c.d.line((192,106,300,368), fill=K)
c.d.line((248,148,306,366), fill=K)
# flags: house flag at the main, red ensign at the gaff
c.d.polygon([(192,92),(176,96),(192,100)], fill=R); c.d.line((192,106,192,90), fill=K)
c.d.polygon([(298,238),(312,241),(311,250),(297,247)], fill=R, outline=K); c.d.rectangle((298,239,303,243), fill=B)
c.d.line((mx+48,236,298,238), fill=K)
# bow wave + wake
for k in range(40):
    x = 96+rng.integers(-12, 30); y = WL+rng.integers(-3, 4)
    c.d.line((x, y, x+rng.integers(2, 7), y), fill=WH)
for k in range(60):
    x = 292+rng.integers(0, 100); y = WL+rng.integers(-2, 2+ (x-292)//9)
    c.d.line((x, y, x+rng.integers(2, 8), y), fill=WH)

# pilot cutter + rowing boat + buoy
def small_boat(x, y, s=1.0):
    c.d.polygon([(x-14*s,y),(x+16*s,y),(x+11*s,y+5*s),(x-11*s,y+5*s)], fill=K)
    c.d.line((x, y, x, y-34*s), fill=K)
    c.d.polygon([(x+2,y-32*s),(x+2,y-3),(x+18*s,y-3)], fill=R, outline=K)
    c.d.polygon([(x-2,y-30*s),(x-2,y-3),(x-13*s,y-3)], fill=WH, outline=K)
small_boat(346, 438, 1.0)
for y in range(444, 462, 2): c.d.line((336+rng.integers(-3,3), y, 356+rng.integers(-3,3), y), fill=K if y % 4 else R)
c.d.polygon([(40,470),(74,470),(68,477),(46,477)], fill=K); c.d.line((40,470,74,470), fill=WH)
for x in (50, 58, 65): c.d.line((x,470,x,463), fill=K, width=2); c.d.point((x,461), fill=K)
c.d.line((52,468,36,480), fill=K); c.d.line((60,468,82,481), fill=K)
c.d.polygon([(224,470),(236,470),(233,452),(227,452)], fill=R, outline=K); c.d.line((230,452,230,444), fill=K); c.d.ellipse((227,440,233,446), fill=Y, outline=K)
c.d.line((218,471,242,471), fill=WH)
# gulls
for gx, gy, s in [(60,250,7),(82,236,5),(214,70,6),(330,150,8),(350,170,5),(20,300,5),(300,300,6),(108,90,4),(372,226,6)]:
    for col, o in ((K,1),(WH,0)):
        c.d.line(curve((gx-s,gy-s*0.2+o),(gx-s*0.5,gy-s*0.8+o),(gx,gy+o),5), fill=col)
        c.d.line(curve((gx,gy+o),(gx+s*0.5,gy-s*0.8+o),(gx+s,gy-s*0.1+o),5), fill=col)

# ---------- the quay in the foreground ----------
QY = 536
c.d.rectangle((0, QY, W, H), fill=K)
c.d.line((0, QY, W, QY), fill=WH); c.d.line((0, QY+3, W, QY+3), fill=Y)
for row, y in enumerate(range(QY+12, H, 13)):
    c.d.line((0, y, W, y), fill=B)
    for x in range((row % 2)*16-6, W, 32): c.d.line((x, y-13, x, y), fill=B)
for x in range(8, W, 9):                              # cobble highlights
    c.d.point((x+rng.integers(-2,3), QY+6+rng.integers(0,3)), fill=WH)
def bollard(x):
    c.d.rectangle((x-5, QY-14, x+5, QY), fill=K); c.d.ellipse((x-8, QY-19, x+8, QY-11), fill=K)
    c.d.arc((x-8, QY-19, x+8, QY-11), 180, 330, fill=Y)
bollard(52); bollard(338)
for k in range(5): c.d.ellipse((60+k, QY-6-k, 92-k, QY+2-k*0.2), outline=Y if k % 2 == 0 else K)   # coiled hawser
c.d.line(curve((52,QY-12),(120,QY-2),(210,474),20), fill=K)
# crates, barrel, sea-chest
c.d.rectangle((258,QY-26,288,QY), fill=K, outline=Y); c.d.line((258,QY-26,288,QY), fill=Y); c.d.line((288,QY-26,258,QY), fill=Y)
c.d.rectangle((282,QY-42,304,QY-26), fill=K, outline=WH); c.d.line((282,QY-34,304,QY-34), fill=WH)
c.d.ellipse((306,QY-24,326,QY+1), fill=K, outline=R)
for yy in (QY-18, QY-11, QY-5): c.d.line((307,yy,325,yy), fill=R)
# lamp post
c.d.line((372, QY, 372, QY-92), fill=K, width=3); c.d.polygon([(365,QY-92),(379,QY-92),(376,QY-108),(368,QY-108)], fill=Y, outline=K)
c.d.polygon([(364,QY-108),(372,QY-116),(380,QY-108)], fill=K); c.d.line((366,QY-70,378,QY-70), fill=K)
# the one who is leaving: a figure with a sea-bag, watching
fx = 176
c.d.polygon([(fx-7,QY),(fx-9,QY-34),(fx-5,QY-46),(fx+5,QY-46),(fx+9,QY-34),(fx+7,QY)], fill=K)
c.d.ellipse((fx-5,QY-57,fx+5,QY-46), fill=K); c.d.rectangle((fx-6,QY-58,fx+7,QY-55), fill=K)
c.d.line((fx-9,QY-34,fx-13,QY-18), fill=K, width=3)
c.d.line((fx-5,QY-46,fx-7,QY-2), fill=WH); c.d.point((fx+2,QY-52), fill=WH)
c.d.ellipse((fx+12,QY-20,fx+30,QY+1), fill=K, outline=WH); c.d.line((fx+21,QY-20,fx+19,QY-26), fill=WH)
c.save()

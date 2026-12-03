# Afternoon — "Up the River". "Going up that river was like travelling back to the earliest
# beginnings of the world, when vegetation rioted on the earth and the big trees were kings."
# A Rousseau jungle built leaf by leaf; the tin-pot steamboat is small in the middle of it.
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
rng = np.random.default_rng(1899)
c = Canvas(WH)

# ---------- hazy sky ----------
c.put(ramp(0.15+0.5*(YY/200)+0.25*(fbm(120, 20, 3, 2)-0.5), [WH, WH, Y, Y]))
# ---------- far forest wall ----------
top = 118 + 26*fbm(26, 400, 3, 7)[0] + 10*np.sin(np.arange(W)/5.0)*fbm(9, 400, 2, 4)[0]
far = (YY > top[None, :]) & (YY < 240)
ft = 0.25 + 0.55*(YY-110)/130 + 0.35*(fbm(10, 8, 3, 12)-0.5)
c.put(ramp(ft, [G, G, B, K]), far)
second = (YY > (top+30+16*fbm(17, 400, 3, 9)[0])[None, :]) & (YY < 240)
c.put(ramp(0.15+0.55*(YY-150)/90+0.6*(fbm(8, 6, 3, 13)-0.5), [G, G, K, K]), second)
for x in range(6, W, 23):                              # emergent trunks, pale against the wall
    h = rng.integers(30, 70); xx = x+rng.integers(-6, 6)
    c.d.line((xx, 238, xx+rng.integers(-3, 4), 238-h), fill=WH if rng.random() < .5 else Y)
# ---------- the river ----------
RT, RB = 238, 470
riv = (YY >= RT) & (YY < RB)
d = (YY-RT)/(RB-RT)
rt = 0.5 - 0.45*np.exp(-d*9) + 0.18*np.sin(YY*1.3+6*fbm(70, 5, 2, 5)) + 0.25*(fbm(90, 10, 3, 6)-0.5)
c.put(ramp(rt, [K, G, Y, Y, WH]), riv)
for _ in range(700):
    y = int(RT+3+(RB-RT-4)*rng.random()); x = int(rng.integers(-8, W)); dd = (y-RT)/(RB-RT)
    L = int(3+dd*26*rng.random())
    c.d.line((x, y, x+L, y), fill=(WH, R, G, WH, K)[rng.integers(0, 5)] if dd > .12 else G)
# sandbank with two crocodiles... and a snag
c.d.polygon([(250, 420), (300, 410), (360, 414), (400, 422), (400, 432), (270, 430)], fill=WH)
for k in range(60): c.d.point((rng.integers(256, 400), rng.integers(413, 430)), fill=Y)
for cx, cy in ((300, 417), (346, 421)):
    c.d.polygon([(cx-18, cy), (cx-6, cy-3), (cx+10, cy-3), (cx+22, cy+1), (cx+10, cy+2), (cx-8, cy+2)], fill=K)
    for k in range(-4, 9, 3): c.d.point((cx+k, cy-4), fill=K)
    c.d.point((cx-12, cy-2), fill=Y)
c.d.line((120, 446, 150, 428), fill=K, width=2); c.d.line((138, 436, 146, 424), fill=K); c.d.line((128, 441, 122, 432), fill=K)

# ---------- the steamboat ----------
bx, by = 212, 318
# smoke first
for k in range(46):
    t = k/45; x = bx+10 - 150*t**1.25 + rng.normal(0, 2+7*t); y = by-64 - 120*t**0.6 + rng.normal(0, 2+5*t)
    rr = 3+15*t*rng.uniform(.6, 1.2)
    c.d.ellipse((x-rr, y-rr*.8, x+rr, y+rr*.8), fill=WH if (k % 3) else K, outline=K)
for k in range(30):
    t = k/29; x = bx+10 - 150*t**1.25 + rng.normal(0, 6*t); y = by-64 - 120*t**0.6 + rng.normal(0, 4*t); rr = 2+9*t
    c.d.arc((x-rr, y-rr, x+rr, y+rr), 200, 340, fill=K)
hullp = [(bx-52, by), (bx+50, by), (bx+60, by-7), (bx-50, by-7)]
c.d.polygon(hullp, fill=K); c.d.line((bx-50, by-6, bx+58, by-6), fill=R)
c.d.rectangle((bx-44, by-9, bx+44, by-7), fill=WH)
for x in range(bx-44, bx+45, 11): c.d.line((x, by-9, x, by-24), fill=K)                 # stanchions
c.d.rectangle((bx-46, by-27, bx+46, by-24), fill=WH, outline=K)                        # upper deck
c.d.rectangle((bx-20, by-22, bx+12, by-10), fill=R, outline=K)                         # boiler / cabin
for x in (bx-14, bx-5, bx+4): c.d.rectangle((x, by-19, x+4, by-14), fill=Y, outline=K)
for x in range(bx-44, bx+45, 8): c.d.line((x, by-27, x, by-40), fill=K)
c.d.polygon([(bx-50, by-40), (bx+50, by-40), (bx+46, by-44), (bx-46, by-44)], fill=WH, outline=K)   # awning
c.d.rectangle((bx+20, by-56, bx+40, by-44), fill=WH, outline=K); c.d.rectangle((bx+24, by-53, bx+36, by-48), fill=B)   # pilot house
c.d.polygon([(bx+18, by-56), (bx+42, by-56), (bx+38, by-60), (bx+22, by-60)], fill=K)
c.d.rectangle((bx+4, by-74, bx+11, by-44), fill=K); c.d.rectangle((bx+4, by-70, bx+11, by-66), fill=R)       # funnel
c.d.line((bx-4, by-44, bx-4, by-62), fill=K); c.d.line((bx-38, by-44, bx-38, by-70), fill=K)
c.d.polygon([(bx-38, by-70), (bx-26, by-67), (bx-38, by-63)], fill=R)
# stern wheel
wx, wy = bx-60, by-10
c.d.ellipse((wx-13, wy-13, wx+13, wy+13), outline=R, width=2)
for k in range(8):
    an = k*math.pi/4+.3; c.d.line((wx, wy, wx+13*math.cos(an), wy+13*math.sin(an)), fill=R)
    c.d.line((wx+13*math.cos(an)-2, wy+13*math.sin(an), wx+13*math.cos(an)+2, wy+13*math.sin(an)), fill=K, width=2)
c.d.line((wx, wy, bx-46, by-10), fill=K, width=2)
# crew: pilgrims on the upper deck, the helmsman, a man sounding at the bow
for x, col in ((bx-30, WH), (bx-22, K), (bx-10, WH), (bx+15, K)):
    c.d.line((x, by-28, x, by-35), fill=col if col == K else K, width=2); c.d.point((x, by-37), fill=K)
    if col == WH: c.d.line((x, by-33, x, by-29), fill=WH)
c.d.line((bx+52, by-8, bx+52, by-16), fill=K, width=2); c.d.point((bx+52, by-18), fill=K); c.d.line((bx+53, by-14, bx+66, by+4), fill=K)
# reflection and wake
for y in range(by+1, by+34):
    dd = (y-by)/34
    for x in range(bx-54, bx+60, 3):
        if rng.random() > dd and rng.random() < .8:
            sh = int(2*math.sin(y*.9+x*.07)); c.d.line((x+sh, y, x+sh+2, y), fill=(K, K, R, WH)[rng.integers(0, 4)])
for k in range(90):
    t = rng.random(); x = wx-10-150*t; y = by-2+rng.normal(0, 2+10*t)
    c.d.line((x, y, x+rng.integers(3, 10), y), fill=WH)
    if k % 4 == 0: c.d.arc((x, y-3, x+12, y+4), 180, 360, fill=WH)

# ---------- leaf machinery ----------
TONES = {"deep": [K, K, G], "dark": [K, G, G], "mid": [K, G, G, Y], "lime": [G, G, Y, Y], "pale": [G, Y, WH]}
def blade(cx, cy, ang, L, Wd, tone="mid", vein=K, rib=Y, nveins=9, taper=0.8, notch=0, droop=0.0, outline=K):
    """a leaf growing from (cx,cy) in direction ang (deg, 0=right, 90=down)."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    def P(u, v):
        bend = droop*L*u*u
        return (cx+u*L*ca-(v+bend)*sa, cy+u*L*sa+(v+bend)*ca)
    N = 26; left = []; right = []
    for i in range(N+1):
        u = i/N; hw = Wd*math.sin(math.pi*u**taper)**0.85
        if notch and 2 < i < N-2 and i % notch == 0: hw *= 0.55
        left.append(P(u, -hw)); right.append(P(u, hw))
    pts = left+right[::-1]
    m = poly_mask(pts)
    if not m.any(): return
    U = ((XX-cx)*ca+(YY-cy)*sa)/L; V = (-(XX-cx)*sa+(YY-cy)*ca - droop*L*U*U)/max(Wd, 1)
    t = 0.50 + 0.36*V + 0.10*np.sin(U*nveins*math.pi*1.0) - 0.18*U
    c.put(ramp(t, TONES[tone]), m)
    if outline: c.d.line(pts+[pts[0]], fill=outline)
    for i in range(1, nveins):
        u = i/nveins; hw = Wd*math.sin(math.pi*u**taper)**0.85*0.9
        c.d.line([P(u, 0), P(min(u+0.10, 1), -hw)], fill=vein); c.d.line([P(u, 0), P(min(u+0.10, 1), hw)], fill=vein)
    c.d.line([P(i/12, 0) for i in range(13)], fill=rib, width=2 if Wd > 14 else 1)
def frond(cx, cy, ang, L, lw, tone="mid", n=18, droop=0.35, rib=K):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    pts = []
    for i in range(n+1):
        u = i/n; bend = droop*L*u*u; pts.append((cx+u*L*ca-bend*sa*(1 if ca >= 0 else -1), cy+u*L*sa+abs(bend*ca)))
    for i in range(1, n+1):
        u = i/n; x, y = pts[i]; ll = lw*math.sin(math.pi*min(u*0.9+0.1, 1))**0.6
        ta = math.degrees(math.atan2(pts[i][1]-pts[i-1][1], pts[i][0]-pts[i-1][0]))
        for sgn in (-1, 1):
            blade(x, y, ta+sgn*62+12*u*sgn, ll, max(ll*0.11, 1.6), tone, vein=K, rib=K if tone in ("lime", "pale") else G, nveins=1, outline=None)
    c.d.line(pts, fill=rib, width=2)

# ---------- the big tree on the left, its bough across the top ----------
tr = [(0, 600), (0, 0), (38, 0), (44, 120), (50, 300), (58, 430), (84, 520), (120, 600)]
c.d.polygon(tr, fill=K)
tm = poly_mask(tr); a = c.arr()
bark = (np.sin(XX*0.55+3*np.sin(YY/37.0)+fbm(8, 60, 2, 3)*9) > 0.55) & tm
a[bark] = G; a[tm & (np.sin(XX*0.55+3*np.sin(YY/37.0)+fbm(8, 60, 2, 3)*9) > 0.93)] = Y; c.set(a)
bough = [(30, 40)]+curve((30, 40), (200, 16), (400, 58), 20)+curve((400, 80), (210, 44), (40, 78), 20)
c.d.polygon(bough, fill=K)
for k in range(40):
    x = rng.integers(50, 395); t = (x-30)/370; y = 40*(1-t)**2+2*t*(1-t)*16+58*t*t + rng.integers(4, 14)
    c.d.line((x, y, x+rng.integers(5, 14), y+rng.integers(-1, 2)), fill=G)
# canopy leaves hanging from the bough
for k in range(95):
    x = rng.integers(40, 410); y = rng.integers(-6, 70) + (x/400)*30
    blade(x, y, rng.uniform(55, 125), rng.uniform(22, 44), rng.uniform(6, 11), ("deep", "dark", "dark", "mid", "lime")[rng.integers(0, 5)], nveins=5, rib=K)
# lianas
for x0, x1, sag in ((70, 190, 170), (150, 330, 120), (250, 392, 150), (96, 130, 250)):
    pts = curve((x0, 50), ((x0+x1)/2, 50+sag*2), (x1, 62), 30)
    c.d.line(pts, fill=K, width=2)
    for i in range(3, 29, 3):
        blade(pts[i][0], pts[i][1], rng.uniform(40, 140), 12, 3.5, "mid", nveins=1, rib=K, outline=K)
c.d.line(curve((300, 60), (296, 150), (306, 232), 12), fill=K); c.d.line(curve((340, 66), (346, 130), (338, 200), 12), fill=K)
# two palms leaning in from the right
for bx0, tx, ty in ((392, 330, 150), (372, 372, 110)):
    pts = curve((bx0, 480), (bx0+10, 300), (tx, ty), 24)
    c.d.line(pts, fill=K, width=7); 
    for i in range(1, 24): 
        if i % 1 == 0: c.d.line((pts[i][0]-3, pts[i][1], pts[i][0]+3, pts[i][1]-1), fill=Y if i % 2 else G)
    for an in (200, 235, 270, 305, 340, 165, 15):
        frond(tx, ty, an, rng.uniform(62, 84), 20, ("dark", "mid", "lime")[rng.integers(0, 3)], n=15, droop=0.5)
    for k in range(4): c.d.ellipse((tx-6+k*4, ty+2+(k % 2)*4, tx+k*4, ty+9+(k % 2)*4), fill=Y, outline=K)

# parrot on a liana
px, py = 196, 150
c.d.polygon([(px-4, py+6), (px+5, py+6), (px+2, py+34), (px-2, py+34)], fill=B, outline=K)          # tail
c.d.ellipse((px-9, py-16, px+9, py+10), fill=R, outline=K); c.d.ellipse((px-7, py-28, px+7, py-13), fill=R, outline=K)
c.d.polygon([(px+1, py-10), (px+9, py-4), (px+6, py+10), (px, py+8)], fill=B, outline=K); c.d.line((px+2, py-2, px+7, py+2), fill=Y)
c.d.polygon([(px-7, py-23), (px-13, py-19), (px-7, py-16)], fill=Y, outline=K); c.d.ellipse((px-4, py-24, px, py-20), fill=WH, outline=K); c.d.point((px-2, py-22), fill=K)
c.d.line((px-4, py+10, px-4, py+13), fill=K); c.d.line((px+3, py+10, px+3, py+13), fill=K)

# ---------- foreground: the riot ----------
c.d.rectangle((0, 462, W, H), fill=K)
a = c.arr(); shore = (YY > 448+10*np.sin(XX/21.0)+8*fbm(14, 400, 2, 31)[0][None, :]) ; a[shore] = K; c.set(a)
# back row: dark fronds and reeds against the bright water
for x in range(-10, W+20, 13):
    blade(x+rng.integers(-5, 5), 480, rng.uniform(250, 290), rng.uniform(36, 70), 4, "dark", nveins=1, rib=K, outline=None, droop=rng.uniform(-.2, .2))
for x in (90, 170, 240, 320):
    for an in (215, 245, 270, 295, 325): frond(x, 500, an, rng.uniform(60, 90), 17, "dark", n=14, droop=0.3, rib=G)
# heliconia / red flowers on stalks
def flower(x, y, h):
    c.d.line(curve((x, y), (x+6, y-h/2), (x, y-h), 10), fill=G, width=2)
    for k in range(5):
        yy = y-h+k*8; sg = 1 if k % 2 else -1
        c.d.polygon([(x, yy), (x+sg*15, yy-7), (x+sg*4, yy+6)], fill=R, outline=K); c.d.line((x+sg*3, yy+1, x+sg*12, yy-5), fill=Y)
# middle rows: broad leaves
spec = []
for k in range(70):
    x = rng.integers(-20, W+20); y = rng.integers(500, 620)
    spec.append((y+rng.integers(-10, 10), x, y))
spec.sort()
for j, (_, x, y) in enumerate(spec):
    kind = rng.random(); an = rng.uniform(205, 335)
    tone = ("dark", "mid", "mid", "lime", "pale", "deep")[rng.integers(0, 6)] if j > 20 else ("deep", "dark", "dark", "mid")[rng.integers(0, 4)]
    vein = K if tone in ("mid", "lime", "pale") else G
    if kind < 0.56:      # banana leaf
        blade(x, y, an, rng.uniform(80, 150), rng.uniform(16, 28), tone, vein=vein, rib=Y if tone != "pale" else K, nveins=16, taper=0.75, notch=rng.choice([0, 0, 5]), droop=rng.uniform(-.25, .25))
    elif kind < 0.86:     # split-leaf: broad, notched
        blade(x, y, an, rng.uniform(55, 95), rng.uniform(24, 36), tone, vein=vein, rib=K, nveins=7, taper=0.55, notch=3)
    elif kind < 0.95:
        frond(x, y, an, rng.uniform(70, 120), 22, tone, n=16, droop=rng.uniform(.2, .5), rib=K if tone != "deep" else G)
    else:
        for da in (-40, -20, 0, 20, 40): blade(x, y, an+da, rng.uniform(40, 60), 5, "lime", nveins=1, rib=K, outline=K)
for fx_, fy_, fh in ((118, 560, 86), (150, 590, 70), (232, 548, 78), (60, 520, 52), (352, 600, 60)): flower(fx_, fy_, fh)
# a snake on a low branch, right
br = curve((400, 492), (330, 470), (262, 500), 20); c.d.line(br, fill=K, width=6); c.d.line([(x, y-2) for x, y in br], fill=G)
sn = []
for i in range(60):
    t = i/59; x = 384-104*t; y = 482+ (1-2*t)**2*(-10) + 12 + 9*math.sin(t*math.pi*5) - 14
    sn.append((x, y))
c.d.line(sn, fill=K, width=8); c.d.line(sn, fill=Y, width=5)
for i in range(2, 58, 4): c.d.line((sn[i][0]-1, sn[i][1]-3, sn[i][0]+1, sn[i][1]+3), fill=G, width=2)
hx, hy = sn[-1]; c.d.ellipse((hx-9, hy-5, hx+3, hy+4), fill=Y, outline=K); c.d.point((hx-5, hy-1), fill=K); c.d.line((hx-9, hy, hx-15, hy+2), fill=R)
# eyes in the dark, butterflies
for ex, ey in ((70, 556), (318, 574)):
    if True:
        c.d.ellipse((ex-9, ey-5, ex+11, ey+5), fill=K)
        c.d.ellipse((ex-6, ey-2, ex-1, ey+2), fill=Y); c.d.ellipse((ex+3, ey-2, ex+8, ey+2), fill=Y); c.d.point((ex-4, ey), fill=K); c.d.point((ex+5, ey), fill=K)
for bx_, by_, col in ((120, 400, B), (286, 372, WH), (150, 250, Y), (236, 462, B)):
    c.d.polygon([(bx_, by_), (bx_-7, by_-6), (bx_-6, by_+3)], fill=col, outline=K); c.d.polygon([(bx_, by_), (bx_+7, by_-6), (bx_+6, by_+3)], fill=col, outline=K)
c.save()

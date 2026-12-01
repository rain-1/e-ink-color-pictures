# Morning (06:00) — "Six o'clock, behind the glass". Full palette, red/yellow dawn in charge.
# The great glazed clock of the Gare d'Orsay seen from inside: numerals read mirrored, the hands
# stand at six, and Paris wakes behind the ironwork — Montmartre and its white basilica on the
# skyline. The clock throws its own shadow across the floor; three early visitors, rim-lit.
import math, random
import numpy as np
from PIL import Image
from common import *
random.seed(1986); rng = np.random.default_rng(1986)
CX, CY, RG = 200, 236, 180          # clock centre, glass radius
X, Yg = grid()

# ---- sky ---------------------------------------------------------------------------------
HZ = 338
t = np.clip((Yg - 50) / (HZ - 50), 0, 1.3)
wave = (0.05*np.sin(Yg/7 + 2.2*np.sin(X/61)) + 0.035*np.sin(Yg/3.1 + X/23 + 1.7*np.sin(X/37))
        + 0.03*np.sin(Yg/11 - X/90))
sx, sy = 262, HZ - 16
glow = np.exp(-(((X-sx)/150)**2 + ((Yg-sy)/85)**2))
tone = np.clip(t**1.25 * 0.74 + wave*(0.4+t) + 0.30*glow, 0, 1)
sky = ramp(tone, [B, B, R, R, Y, Y, Wh])
c = C(sky)
# cloud bars: long lens shapes, lit from below
for i in range(16):
    y = random.uniform(95, 318); x = random.uniform(40, 360); L = random.uniform(30, 95); th = random.uniform(1.5, 4.5)
    pts = [(x - L, y), (x - L*0.3, y - th), (x + L*0.5, y - th*0.7), (x + L, y + 0.5), (x + L*0.2, y + th*0.6), (x - L*0.5, y + th*0.4)]
    col = B if y < 150 else (R if y < 262 else Y)
    c.poly(chaikin(pts, 2), fill=col)
    if y > 150: c.line([(x - L*0.6, y + th*0.5), (x + L*0.7, y + th*0.7)], Y if col == R else Wh, w=1)
# sun
c.circ(sx, sy, 27, fill=Wh); c.circ(sx, sy, 31, outline=Y, w=1.4)
# a skein of birds
for i in range(9):
    bx = 108 + i*9 + random.uniform(-2, 2); by = 196 - abs(i-4)*5 + random.uniform(-2, 2)
    c.line([(bx-3, by-1.5), (bx, by), (bx+3, by-1.8)], K, w=1)

# ---- the city ------------------------------------------------------------------------------
# Montmartre: far hill, screened blue, with the basilica in white
hill = [(0, HZ+6)] + [(x, HZ + 2 - 34*math.exp(-((x-128)/62)**2) - 5*math.exp(-((x-250)/40)**2)) for x in range(0, 401, 4)] + [(400, HZ+6), (400, 440), (0, 440)]
m = c.mask(); m.poly(hill, fill=255); c.tone(m, 0.72, [R, B])
bx, by = 128, HZ - 31
c.rect(bx-13, by-9, bx+13, by+2, fill=Wh)                       # nave
c.ell(bx, by-12, 5.5, 10, fill=Wh); c.line([(bx, by-22), (bx, by-27)], Wh, w=1)   # great dome
for dx in (-10, 10): c.ell(bx+dx, by-9, 3, 5, fill=Wh)
c.rect(bx+15, by-22, bx+20, by+2, fill=Wh); c.poly([(bx+15, by-22), (bx+17.5, by-30), (bx+20, by-22)], fill=Wh)  # campanile
for dx in (-8, 0, 8): c.rect(bx+dx-1, by-4, bx+dx+1, by+2, fill=B)
# far roofs, screened
x = 0
while x < 400:
    w = random.uniform(7, 20); h = random.uniform(4, 16) + 10*math.exp(-((x-128)/70)**2)
    m = c.mask(); m.rect(x, HZ-h, x+w, 440, fill=255)
    if random.random() < 0.4: m.poly([(x, HZ-h), (x+w/2, HZ-h-random.uniform(3, 7)), (x+w, HZ-h)], fill=255)
    c.tone(m, random.choice([0.15, 0.3, 0.45]), [B, K])
    if random.random() < 0.5: c.rect(x+w*0.3, HZ-h-4, x+w*0.3+2, HZ-h, fill=B)
    x += w
# middle roofs: solid blue mansards, black chimneys, a few lit windows
x = -6
while x < 400:
    w = random.uniform(22, 44); top = HZ + random.uniform(12, 30)
    c.poly([(x, 440), (x+3, top+9), (x+7, top), (x+w-7, top), (x+w-3, top+9), (x+w, 440)], fill=B)
    c.line([(x+3, top+9), (x+w-3, top+9)], K, w=1)
    for k in range(int(w//9)):
        wx = x + 8 + k*9
        c.poly([(wx, top+16), (wx+2.5, top+11), (wx+5, top+16), (wx+5, top+22), (wx, top+22)], fill=K)
        if random.random() < 0.45: c.rect(wx+1, top+16, wx+4, top+21, fill=Y)
    for k in range(random.randint(1, 3)):
        chx = x + random.uniform(6, w-10); chh = random.uniform(6, 12)
        c.rect(chx, top-chh, chx+6, top+1, fill=K)
        for p in range(3): c.rect(chx+0.3+p*2, top-chh-3, chx+1.5+p*2, top-chh, fill=R)
    x += w - 2
# near roofs: black zinc with ribs, pots, skylights, an aerial or two
x = -10
while x < 400:
    w = random.uniform(40, 70); top = HZ + random.uniform(46, 62)
    c.poly([(x, 440), (x+5, top+12), (x+12, top), (x+w-12, top), (x+w-5, top+12), (x+w, 440)], fill=K)
    for k in range(int(w//6)):
        c.line([(x+12+k*6, top+2), (x+10+k*6, 440)], B, w=1)
    chx = x + random.uniform(10, w-24); chh = random.uniform(10, 18)
    c.rect(chx, top-chh, chx+13, top+1, fill=K)
    for p in range(5): c.rect(chx+0.5+p*2.5, top-chh-5, chx+2+p*2.5, top-chh, fill=R)
    if random.random() < 0.6:
        ax = x + random.uniform(14, w-14); c.line([(ax, top), (ax, top-20)], K, w=1); c.line([(ax-5, top-17), (ax+5, top-17)], K, w=1); c.line([(ax-3, top-13), (ax+3, top-13)], K, w=1)
    wx = x + random.uniform(14, w-26); c.rect(wx, top+16, wx+9, top+26, fill=Y); c.line([(wx+4.5, top+16), (wx+4.5, top+26)], K, w=1)
    x += w - 3
# chimney smoke
for sx0 in (88, 301):
    pts = [(sx0 + 5*math.sin(k/2.2) + k*0.9, 392 - k*5) for k in range(11)]
    c.line(pts, Wh, w=1.4)

# ---- ironwork -------------------------------------------------------------------------------
for r, w in ((RG-1, 4), (132, 2.4), (122, 1.6), (60, 2.4), (54, 1), (22, 2)):
    c.circ(CX, CY, r, outline=K, w=w)
for i in range(60):                                  # minute track
    a = i*6
    c.line([pol(CX, CY, 122, a), pol(CX, CY, 132, a)], K, w=2.2 if i % 5 == 0 else 1)
for i in range(12):                                  # main spokes and their little circles
    a = i*30
    c.line([pol(CX, CY, 60, a), pol(CX, CY, 122, a)], K, w=2)
    px, py = pol(CX, CY, 92, a + 15); c.circ(px, py, 11, outline=K, w=1.4); c.circ(px, py, 3, fill=K)
    c.line([pol(CX, CY, 60, a+15), pol(CX, CY, 81, a+15)], K, w=1); c.line([pol(CX, CY, 103, a+15), pol(CX, CY, 122, a+15)], K, w=1)
for i in range(6):
    c.line([pol(CX, CY, 22, i*60+30), pol(CX, CY, 60, i*60+30)], K, w=1.6)
    px, py = pol(CX, CY, 41, i*60); c.circ(px, py, 7, outline=K, w=1.2)
# numerals, mirrored as they are from inside: I sits to the LEFT of XII
ROM = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
f = font("cal", 31)
for n, s in enumerate(ROM):
    tw = int(f.getlength(s)) + 12; th = 40*S
    g = Image.new("L", (tw, th), 0); gd = ImageDraw.Draw(g); gd.fontmode = "1"
    gd.text((tw/2, th/2), s, font=f, fill=255, anchor="mm")
    g = g.transpose(Image.FLIP_LEFT_RIGHT)
    ang = -n*30                                       # clock angle seen from inside
    g = g.rotate(-ang, expand=True, resample=Image.NEAREST)
    px, py = pol(CX, CY, 154, ang)
    c.im.paste(K, (int(px*S - g.width/2), int(py*S - g.height/2)), g)
# hands at six o'clock
def fancy(deg, L, wd):
    hand(c, CX, CY, deg, L, wd, K, tail=0.16)
    px, py = pol(CX, CY, L*0.72, deg); c.circ(px, py, wd*1.5, fill=K)
    hx, hy = pol(CX, CY, L*0.72, deg); m2 = c.mask(); m2.circ(hx, hy, wd*0.7, fill=255); c.paste(Image.fromarray(sky), m2)
fancy(0, 150, 6); fancy(180, 100, 8)
c.circ(CX, CY, 10, fill=K); c.circ(CX, CY, 4, fill=Y)

# ---- wall --------------------------------------------------------------------------------------
wall = C(ramp(0.10 + 0.34*np.exp(-((np.hypot(X-CX, Yg-CY)-RG)/34.0)), [K, B]))
for row in range(0, 31):                              # stone courses
    y = row*16; wall.line([(0, y), (400, y)], K, w=1.4)
    for x in range(-20 + (row % 2)*20, 400, 40): wall.line([(x, y), (x, y+16)], K, w=1.4)
wall.circ(CX, CY, RG+13, outline=K, w=13)             # iron frame ring
for i in range(72):
    px, py = pol(CX, CY, RG+7, i*5); wall.circ(px, py, 1.3, fill=B)
for gx in (4, 378):                                   # riveted lattice stanchions
    wall.rect(gx, 0, gx+18, 472, fill=K)
    for y in range(0, 470, 18):
        wall.line([(gx+2, y), (gx+16, y+18)], B, w=1); wall.line([(gx+16, y), (gx+2, y+18)], B, w=1)
        wall.circ(gx+2.5, y+1, 1, fill=Y); wall.circ(gx+15.5, y+1, 1, fill=Y)
mw = wall.mask(); mw.rect(0, 0, 400, 600, fill=255); mw.circ(CX, CY, RG, fill=0)
c.paste(wall, mw)

# ---- floor: the clock's shadow, thrown long --------------------------------------------------
FY = 472; fx, fy, frx, fry = 200, 566, 232, 86
d = np.hypot((X-fx)/frx, (Yg-fy)/fry)
flo = C(ramp(np.clip(1.25 - d, 0, 1)**0.8, [K, K, R, Y, Y, Y]))
for i in range(-14, 15):                              # floorboards run to the window
    flo.line([(200 + i*9, FY), (200 + i*40, 600)], K, w=1)
for r, w in ((0.985, 5), (0.73, 2.4), (0.68, 1.5), (0.33, 2.4), (0.12, 2)):
    flo.d.ellipse([(fx-frx*r)*S, (fy-fry*r)*S, (fx+frx*r)*S, (fy+fry*r)*S], outline=K, width=int(w*S))
for i in range(12):
    a = math.radians(i*30)
    flo.line([(fx + frx*0.33*math.sin(a), fy - fry*0.33*math.cos(a)), (fx + frx*0.68*math.sin(a), fy - fry*0.68*math.cos(a))], K, w=2.2)
    a2 = a + math.radians(15); px, py = fx + frx*0.51*math.sin(a2), fy - fry*0.51*math.cos(a2)
    flo.ell(px, py, 14, 5.2, outline=K, w=1.4)
    flo.line([(fx + frx*0.76*math.sin(a), fy - fry*0.76*math.cos(a)), (fx + frx*0.93*math.sin(a), fy - fry*0.93*math.cos(a))], K, w=5)
flo.poly([(fx-4, fy), (fx, fy - fry*0.83), (fx+4, fy)], fill=K); flo.poly([(fx-5, fy), (fx, fy + fry*0.56), (fx+5, fy)], fill=K)
mf = c.mask(); mf.rect(0, FY, 400, 600, fill=255); c.paste(flo, mf)
c.rect(0, FY-5, 400, FY, fill=K); c.line([(0, FY-5), (400, FY-5)], B, w=1); c.line([(0, FY), (400, FY)], Y, w=1)
# guard rail in front of the glass
c.line([(60, 448), (340, 448)], K, w=2.4)
for x in range(64, 340, 12): c.line([(x, 448), (x, FY)], K, w=1)

# ---- three early visitors, rim-lit --------------------------------------------------------------
def rim(x, y, h, pose=0, hat=False):
    for dx, dy in ((-1.3, 0), (1.3, 0), (0, -1.3)):
        person(c, x+dx, y+dy, h, Y, pose)
    person(c, x, y, h, K, pose)
    if hat: c.ell(x, y-h+h*0.03, h*0.13, h*0.03, fill=K); c.rect(x-h*0.07, y-h-h*0.03, x+h*0.07, y-h+h*0.04, fill=K)
    c.poly([(x-h*0.12, y), (x+h*0.12, y), (x+h*0.12+(x-200)*0.5, y+h*0.75), (x-h*0.12+(x-200)*0.5, y+h*0.75)], fill=K)  # shadow
rim(132, 520, 116, hat=True); rim(160, 524, 106); rim(187, 526, 62, pose=1)
rim(276, 522, 112, pose=1)
finish(c)

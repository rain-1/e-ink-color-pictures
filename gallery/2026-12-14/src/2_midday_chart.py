"""Midday: a drawn chart of Antarctica with the two routes to the Pole and a profile of the climb."""
import math, random
from common import *
random.seed(90)
PAPER = mix(WH, B, 0.1); ICE = mix(B, WH, 0.62); SEA = mix(B, WH, 0.25); BR = mix(R, K, 0.55); OR = mix(Y, R, 0.45); GR = mix(K, WH, 0.5)
c = C(PAPER)
CX, CY, KD = 186, 236, 9.2
def P(lon, lat, d=0.0):
    r = (90 + lat) * KD + d; a = math.radians(lon)
    return (CX + r * math.sin(a), CY - r * math.cos(a))
# coast, clockwise from the Greenwich meridian (lon E, lat) — drawn from memory of the atlas, not surveyed
COAST = [(0, -70), (8, -70.2), (15, -69.8), (25, -70.3), (33, -69), (40, -68.6), (46, -67.3), (52, -66), (57, -66.8), (62, -67.6),
         (68, -68), (70, -69.5), (72, -70.3), (75, -69.3), (78, -68), (82, -66.9), (88, -66.6), (95, -66), (100, -65.8), (105, -66.4),
         (110, -66), (116, -66.8), (122, -66.6), (128, -66.9), (134, -66.2), (140, -66.8), (146, -67.6), (152, -68.6), (158, -69.5),
         (163, -70.5), (167, -71), (170.5, -71.4), (170, -72.8), (166, -74.5), (163.5, -76), (164, -77.6), (167, -77.7), (172, -77.6),
         (180, -78.1), (-170, -78.4), (-164, -78.6), (-158, -77.8), (-153, -77.2), (-147, -76.2), (-140, -75), (-132, -74.4),
         (-125, -73.8), (-118, -74.2), (-110, -74.6), (-104, -75), (-100, -73), (-96, -72.4), (-90, -73), (-84, -73.6), (-78, -73.2),
         (-74, -71.6), (-70, -69.4), (-67.5, -67.6), (-65, -66), (-62.5, -64.6), (-59.5, -63.6), (-57, -63.3), (-57.5, -64.4),
         (-60.5, -65.4), (-62, -67), (-63, -68.6), (-61.5, -70.4), (-61, -72.5), (-60.5, -74.6), (-62, -75.6), (-56, -76.4),
         (-50, -77.4), (-44, -77.9), (-38, -78.1), (-34, -77.4), (-29, -76.2), (-25, -74.6), (-20, -73.2), (-14, -72), (-8, -70.8)]
def dense(pts, per=6, jit=0.22):
    out = []
    for i, (a, b) in enumerate(zip(pts, pts[1:] + pts[:1])):
        dl = ((b[0] - a[0] + 180) % 360) - 180
        for j in range(per):
            t = j / per; w = jit * (1 if j else 0)
            out.append((a[0] + dl * t + random.uniform(-w, w) * 2, a[1] + (b[1] - a[1]) * t + random.uniform(-w, w)))
    return out
coast = dense(COAST)
# graticule under everything
for lat in (-60, -65, -70, -75, -80, -85):
    c.circ(CX, CY, (90 + lat) * KD, None, SEA, 0.45)
for lon in range(0, 360, 15):
    c.line([P(lon, -89 if lon % 90 == 0 else -85), P(lon, -52)], SEA, 0.5 if lon % 45 else 0.8)
# water-lining: the engraver's ripples off the coast, then pack ice
for d, w in ((22, 0.4), (17, 0.45), (12.5, 0.55), (8.5, 0.7), (5, 0.85), (2.2, 1.0)):
    pts = [P(lo, la, d) for lo, la in coast]; c.line(pts + [pts[0]], B, w)
for _ in range(420):
    lo, la = random.choice(coast); d = random.uniform(4, 42)
    x, y = P(lo + random.uniform(-3, 3), la, d); r = random.uniform(1.0, 3.2)
    a0 = random.uniform(0, 6)
    c.poly([(x + r * random.uniform(0.6, 1.1) * math.cos(a0 + i * 1.257), y + r * random.uniform(0.6, 1.1) * math.sin(a0 + i * 1.257)) for i in range(5)], WH, B, 0.4)
c.poly([P(lo, la) for lo, la in coast], WH)
# form lines of the ice sheet, swelling toward the eastern dome
DX, DY = P(72, -81.5)
for s in (0.86, 0.72, 0.58, 0.45, 0.33, 0.22, 0.12):
    pts = [(DX + (x - DX) * s, DY + (y - DY) * s) for x, y in [P(lo, la) for lo, la in coast] if (x - DX) * 0.94 + (y - DY) * 0.1 > -150 * s - 20]
    c.line(pts, ICE, 0.7)
WXY = P(-112, -80)
for s in (0.5, 0.32, 0.16):
    c.line([(WXY[0] + 60 * s * math.cos(a) * 1.5, WXY[1] + 60 * s * math.sin(a)) for a in [i * 0.2 for i in range(33)]], ICE, 0.7)
# ice shelves: ruled with fine blue lines
def shelf(pts, step=2.4):
    poly = [P(*p) for p in pts]
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in poly], fill=255)
    lay = Image.new("RGB", (W, H), WH); dl = ImageDraw.Draw(lay)
    for i in range(int(700 / step)):
        dl.line([(0, i * step * S), (W, i * step * S - W * 0.35)], fill=ICE, width=2)
    c.im.paste(lay, (0, 0), m); c.line(poly + [poly[0]], B, 0.6)
shelf([(164, -77.6), (172, -77.6), (180, -78.1), (-170, -78.4), (-164, -78.6), (-158, -77.8), (-152, -79.5), (-150, -82), (-152, -84.6), (-170, -85.2), (175, -84.4), (166, -82.5), (160, -80)])
shelf([(-62, -75.6), (-56, -76.4), (-50, -77.4), (-44, -77.9), (-38, -78.1), (-34, -77.4), (-36, -80), (-44, -81.5), (-56, -82.6), (-66, -82), (-74, -80), (-70, -77.5)])
shelf([(68, -68), (70, -69.5), (72, -70.3), (75, -69.3), (72, -72.5), (68, -72.4)])
c.line([P(lo, la) for lo, la in coast] + [P(*coast[0])], K, 1.1)
# mountains as hachured caterpillars
def chain(pts, size=5.5, n=None):
    pp = [P(*p) for p in pts]
    for (x0, y0), (x1, y1) in zip(pp, pp[1:]):
        m = n or max(2, int(math.hypot(x1 - x0, y1 - y0) / (size * 0.85)))
        for i in range(m):
            t = (i + random.random() * 0.5) / m; x, y = x0 + (x1 - x0) * t + random.uniform(-2, 2), y0 + (y1 - y0) * t + random.uniform(-2, 2)
            h = size * random.uniform(0.7, 1.25)
            c.poly([(x - h * 0.75, y + h * 0.45), (x, y - h * 0.6), (x + h * 0.75, y + h * 0.45)], WH, K, 0.55)
            c.poly([(x, y - h * 0.6), (x + h * 0.75, y + h * 0.45), (x + h * 0.15, y + h * 0.45)], K)
            for j in range(3): c.line([(x - h * 0.2 - j * 1.1, y - h * 0.1 + j), (x - h * 0.55 - j * 0.9, y + h * 0.75 + j * 0.3)], BR, 0.4)
chain([(169, -71.8), (164, -74), (161, -77), (160, -79.5), (163, -82), (172, -84), (-172, -85.4), (-155, -86), (-135, -85.8), (-110, -85.2), (-85, -84.5), (-62, -83.5), (-45, -82.5)])
chain([(-64, -65), (-65, -68), (-65, -71), (-66, -74)], 4.5); chain([(-86, -77.5), (-85, -79.8)], 6); chain([(5, -72), (25, -72), (45, -70.5), (64, -71.5)], 4.2)
# routes
AM = [(-163.6, -78.6), (-163.5, -80), (-163.6, -81), (-163.8, -82), (-164, -83), (-164.5, -84), (-165.5, -85), (-168, -85.6), (-169, -86.3), (-170, -88), (0, -90)]
SC = [(166.5, -77.6), (168.5, -78.6), (169.5, -79.5), (170, -81), (170.5, -82.5), (171, -83.5), (168, -84.4), (163, -85.1), (160, -86.5), (160, -88.5), (0, -90)]
sc = [P(*p) for p in SC]
for (x0, y0), (x1, y1) in zip(sc, sc[1:]):
    n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 4.2))
    for i in range(n): c.line([(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n), (x0 + (x1 - x0) * (i + 0.55) / n, y0 + (y1 - y0) * (i + 0.55) / n)], K, 1.2)
am = [P(*p) for p in AM]
c.line(am, WH, 3.6); c.line(am, R, 1.9)
for lo, la in AM[1:7]: c.circ(*P(lo, la), 2.1, Y, K, 0.6)                       # depots, one to a degree
c.circ(*am[0], 3.2, R, K, 0.7); c.circ(*sc[0], 2.8, K, WH, 0.6)
c.circ(CX, CY, 6.5, None, K, 0.7); c.circ(CX, CY, 3.2, R, K, 0.6)
c.flag(CX, CY, 24, R, K, d=1)
# the ship's track into the Bay of Whales, and the ship
tr = [P(-128 - 34 * t, -60 - 18.4 * t ** 0.8) for t in [i / 30 for i in range(31)]]
for i in range(0, 30, 2): c.line([tr[i], tr[i + 1]], R, 0.9)
def ship(x, y, s):
    c.poly([(x - 11 * s, y), (x + 12 * s, y), (x + 9 * s, y + 4.5 * s), (x - 8 * s, y + 4.5 * s)], K)
    c.line([(x + 12 * s, y), (x + 17 * s, y - 2 * s)], K, 0.6)
    for mx, mh in ((-6, 15), (0, 18), (6, 15)):
        c.line([(x + mx * s, y), (x + mx * s, y - mh * s)], K, 0.6)
        for j in (0.3, 0.62): c.poly([(x + (mx - 3.4) * s, y - mh * s * j), (x + (mx + 3.4) * s, y - mh * s * j), (x + (mx + 3) * s, y - mh * s * (j + 0.27)), (x + (mx - 3) * s, y - mh * s * (j + 0.27))], WH, K, 0.4)
    for i in range(3): c.line([(x - 15 * s + i * 4, y + 6.5 * s + i * 1.6), (x + 14 * s - i * 3, y + 6.5 * s + i * 1.6)], B, 0.5)
ship(tr[-1][0] * 0 + 64, 452, 1.25)
def whale(x, y, s, d=1):
    c.poly([(x - 9 * s * d, y), (x - 4 * s * d, y - 3.4 * s), (x + 5 * s * d, y - 3 * s), (x + 10 * s * d, y)], K)
    c.line([(x - 3 * s * d, y - 3.5 * s), (x - 4 * s * d, y - 9 * s), (x - 6.5 * s * d, y - 11 * s)], B, 0.6); c.line([(x - 4 * s * d, y - 9 * s), (x - 1.5 * s * d, y - 11 * s)], B, 0.6)
    c.line([(x - 13 * s, y + 1.2), (x + 13 * s, y + 1.2)], B, 0.6)
whale(170, 478, 1.3); whale(204, 490, 1.0, -1); whale(36, 40, 1.1); whale(250, 30, 1.0, -1)
# compass rose
RX, RY = 352, 52
for i in range(16):
    a = i * math.pi / 8; L = 27 if i % 4 == 0 else (17 if i % 2 == 0 else 10)
    tip = (RX + L * math.sin(a), RY - L * math.cos(a))
    for s, col in ((-1, K), (1, WH)):
        c.poly([(RX, RY), (RX + 4.2 * math.sin(a + s * 0.9), RY - 4.2 * math.cos(a + s * 0.9)), tip], R if (i == 0 and s < 0) else col, K, 0.4)
c.circ(RX, RY, 30, None, K, 0.5); c.circ(RX, RY, 2, Y, K, 0.5)
# lettering
SER = "DejaVuSerif.ttf"; BOLD = "DejaVuSerif-Bold.ttf"
_t = c.text
def halo(x, y, t, size, col, font=SER, anchor="mm", spacing=0):
    for dx in (-1.2, 0, 1.2):
        for dy in (-1.2, 0, 1.2): _t(x + dx, y + dy, t, size, WH, font, anchor, spacing)
    _t(x, y, t, size, col, font, anchor, spacing)
c.text = halo
c.poly([(236, 440), (392, 440), (392, 492), (236, 492)], WH, K, 0.8); c.line([(239, 443), (389, 443), (389, 489), (239, 489), (239, 443)], K, 0.4)
c.text(314, 454, "ANTARCTICA", 13.5, K, BOLD, spacing=2.5)
c.line([(250, 470), (272, 470)], R, 1.9); c.text(277, 470, "Amundsen", 9, K, anchor="lm")
for i in range(4): c.line([(250 + i * 6, 481), (253.5 + i * 6, 481)], K, 1.2)
c.text(277, 481, "Scott", 9, K, anchor="lm"); c.circ(340, 481, 2.1, Y, K, 0.6); c.text(346, 481, "depot", 9, K, anchor="lm")
for t, lo, la, sz, col in (("ROSS SEA", -168, -74.6, 10, B), ("WEDDELL", -44, -72.3, 10, B), ("SEA", -44, -74, 10, B),
                           ):
    c.text(*P(lo, la), t, sz, col, BOLD if t.isupper() else SER)
c.text(296, 268, "Polar Plateau", 10, K); c.text(60, 402, "Pacific Ocean", 10, B)
fx, fy = am[0]; c.text(fx - 6, fy + 4, "Framheim", 9.5, R, BOLD, anchor="rm")
c.text(CX + 9, CY - 26, "SOUTH POLE", 9.5, R, BOLD, anchor="lm"); c.text(CX + 34, CY - 13, "14 Dec 1911", 9, R, anchor="lm")
x, y = P(180, -67.6); c.text(x, y, "180°", 9, K)
# ---- profile of the climb, Framheim to the Pole
T0, B0 = 506, 589
c.poly([(0, T0 - 12), (400, T0 - 12), (400, 600), (0, 600)], WH); c.line([(0, T0 - 12), (400, T0 - 12)], K, 1.4); c.line([(0, T0 - 9.5), (400, T0 - 9.5)], K, 0.5)
def elev(la):          # metres above sea, roughly
    s = -la
    if s < 84.9: return 60 + 12 * math.sin(s * 5)
    if s < 85.9: return 60 + 3140 * ((s - 84.9) / 1.0) ** 0.8
    if s < 87.7: return 3200 - 180 * math.sin((s - 85.9) / 1.8 * math.pi * 0.5) + 60 * math.sin(s * 9)
    return 3020 - 185 * (s - 87.7) / 2.3
px = lambda la: 26 + (-la - 78.6) / 11.4 * 352
py = lambda m: B0 - m / 3400 * 62
prof = [(px(-(78.6 + 11.4 * i / 200)), py(elev(-(78.6 + 11.4 * i / 200)))) for i in range(201)]
c.poly(prof + [(378, B0), (26, B0)], WH, None)
for i in range(0, 200, 2): c.line([prof[i], (prof[i][0] - 4, min(B0, prof[i][1] + 12))], B, 0.45)
c.line(prof, K, 1.2); c.line([(10, B0), (392, B0)], K, 0.8)
for m in (1000, 2000, 3000):
    c.line([(22, py(m)), (378, py(m))], SEA, 0.4)
for la in range(79, 91):
    x = px(-la); c.line([(x, B0), (x, B0 + 3)], K, 0.6)
    if la in (80, 82, 84, 86, 88, 90): c.text(x, B0 + 6.5, f"{la}°", 7.5, K)
    if 80 <= la <= 85: c.flag(x, py(elev(-la)), 11, K, K)
c.flag(px(-90), py(elev(-90)), 17, R, K, d=-1)
c.text(92, py(0) - 24, "the Barrier", 9, B); c.text(310, py(3200) + 26, "the Plateau", 9, B)
c.text(222, py(2300), "Axel Heiberg Glacier", 8.5, K, anchor="rm")
c.text(6, py(3000), "3000 m", 7.5, K, anchor="lm")
for x0 in (60, 150, 268):                                   # sledge parties on the profile
    i = int((x0 - 26) / 352 * 200); x, y = prof[i]
    c.line([(x - 6, y - 1), (x + 3, y - 1)], K, 1.0); c.poly([(x - 5, y - 1.5), (x + 1, y - 1.5), (x + 1, y - 4.5), (x - 5, y - 4.5)], OR, K, 0.4)
    for j in range(3): c.dog(x + 8 + j * 5, y, 0.22, 1, j * 2.0, K, K)
c.save()

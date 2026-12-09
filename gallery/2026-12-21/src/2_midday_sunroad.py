"""Midday: a blueprint of the sun's road through the year at 52 N — today's is the lowest arc on the sheet."""
import math, random
from common import *
rnd = random.Random(52)
ICE = mix(B, WH, 0.55); DB = mix(B, K, 0.45); OR = mix(Y, R, 0.5); PALE = mix(B, WH, 0.3)
LAT = math.radians(52.0); HZ = 446; F = "DejaVuSans-Bold.ttf"
c = C(B)
def altaz(dec, H):                                           # dec, hour angle in radians -> alt, az from south (west +), degrees
    alt = math.asin(math.sin(LAT) * math.sin(dec) + math.cos(LAT) * math.cos(dec) * math.cos(H))
    az = math.atan2(math.sin(H), math.cos(H) * math.sin(LAT) - math.tan(dec) * math.cos(LAT))
    return math.degrees(alt), math.degrees(az)
def XY(alt, az): return (200 + az * 1.5, HZ - alt * 5.35)
# drafting grid
for az in range(-130, 131, 10):
    x = 200 + az * 1.5; c.line([(x, HZ), (x, 96)], PALE if az % 30 else ICE, 0.4 if az % 30 else 0.6)
for alt in range(0, 66, 5):
    y = HZ - alt * 5.35; c.line([(5, y), (395, y)], PALE if alt % 10 else ICE, 0.4 if alt % 10 else 0.6)
    if alt % 10 == 0 and alt: c.text(8, y - 6, f"{alt}°", 9.5, WH, F, "lm")
# the seven arcs: 21st of each month, paired
ARCS = [(23.44, "JUNE"), (20.1, "MAY · JULY"), (11.7, "APR · AUG"), (0.0, "MAR · SEPT"), (-11.7, "FEB · OCT"), (-20.1, "JAN · NOV"), (-23.44, "DECEMBER")]
for dec_d, name in ARCS:
    dec = math.radians(dec_d); pts = []
    for k in range(-720, 721, 4):
        alt, az = altaz(dec, math.radians(k / 4)); 
        if alt >= 0: pts.append(XY(alt, az))
    today = dec_d < -23
    if today: c.line(pts, K, 5); c.line(pts, Y, 3.2)
    else: c.line(pts, WH, 1.5 if abs(dec_d) > 23 or dec_d == 0 else 0.8)
    for hr in range(-8, 9):                                  # the sun at each hour of local solar time
        alt, az = altaz(dec, math.radians(hr * 15))
        if alt < 0.5: continue
        x, y = XY(alt, az)
        if today:
            for j in range(12): a = j * math.pi / 6; c.line([(x + 6 * math.cos(a), y + 6 * math.sin(a)), (x + 10 * math.cos(a), y + 10 * math.sin(a))], Y, 0.9)
            c.circ(x, y, 5.6, Y, K, 0.8); c.text(x, y + 19, str(12 + hr), 10, Y, F)
        else: c.circ(x, y, 2.5 if abs(dec_d) > 23 or dec_d == 0 else 1.9, WH, B, 0.5)
    x, y = XY(*altaz(dec, math.radians(9.5 if dec_d > 15 else 8)))
    if not today: c.poly([(x - 4, y - 16), (x + 62, y - 16), (x + 62, y - 5), (x - 4, y - 5)], B); c.text(x, y - 10, name, 9.5, WH, F, "lm")
# hour lines joining the same hour across the year
for hr in range(-7, 8):
    pts = []
    for d in range(-2344, 2345, 100):
        alt, az = altaz(math.radians(d / 100), math.radians(hr * 15))
        if alt > 0: pts.append(XY(alt, az))
    for i in range(0, len(pts) - 1, 2): c.line([pts[i], pts[i + 1]], ICE, 0.6)
    if pts and hr != 0: c.text(pts[-1][0] + (9 if hr > 0 else -9), pts[-1][1] - 9, str(12 + hr), 9.5, WH, F)
# the analemma: where the sun stands at clock noon through the year (equation of time)
an = []
for N in range(0, 366, 3):
    Bq = 2 * math.pi * (N - 81) / 364; eot = 9.87 * math.sin(2 * Bq) - 7.53 * math.cos(Bq) - 1.5 * math.sin(Bq)
    dec = math.radians(23.44) * math.sin(2 * math.pi * (N - 80) / 365.0)
    alt, az = altaz(dec, math.radians(-eot / 4)); an.append(XY(alt, az * 3.0))            # width drawn x3 so the figure can be seen
c.line(an + [an[0]], K, 3.0); c.line(an + [an[0]], R, 1.8)
for N in (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334): c.circ(*an[N // 3], 2.2, WH, R, 0.6)
# shortest and longest day, set out as spans along the horizon
for dec_d, y, col, t in ((-23.44, HZ + 13, Y, ""), (23.44, HZ + 27, WH, "")):
    H0 = math.acos(-math.tan(LAT) * math.tan(math.radians(dec_d))); a0 = altaz(math.radians(dec_d), H0)[1]
    hh = 2 * math.degrees(H0) / 15; t = f"{int(hh)} h {int(round((hh - int(hh)) * 60)):02d} m"
    c.line([(200 - a0 * 1.5, y), (200 + a0 * 1.5, y)], col, 1.4)
    for sg in (-1, 1): c.line([(200 + sg * a0 * 1.5, y - 4), (200 + sg * a0 * 1.5, y + 4)], col, 1.4); c.line([(200 + sg * a0 * 1.5, y - 4), (200 + sg * a0 * 1.5, HZ)], col, 0.5)
    c.poly([(172, y - 5), (228, y - 5), (228, y + 5), (172, y + 5)], B); c.text(200, y, t, 9.5, col, F)
c.line([(0, HZ), (400, HZ)], WH, 2.0)
for az, t in ((-90, "E"), (-45, "SE"), (0, "S"), (45, "SW"), (90, "W")):
    x = 200 + az * 1.5; c.line([(x, HZ - 5), (x, HZ + 5)], WH, 1.4)
# title block and the tilted Earth
c.text(200, 22, "THE SUN'S ROAD", 17, WH, F, spacing=2.5); c.text(200, 44, "LATITUDE 52° N  ·  THE 21st OF EACH MONTH", 10.5, WH, F)
c.line([(20, 58), (380, 58)], WH, 0.8); c.line([(20, 61), (380, 61)], WH, 0.4)
ex, ey, er = 352, 104, 21
for j in range(7): yy = ey - 18 + j * 6; c.line([(ex - 62, yy), (ex - er * math.sqrt(max(0, 1 - ((yy - ey) / er) ** 2)) - 3, yy)], Y, 0.7); c.line([(ex - 34, yy - 2), (ex - 30, yy), (ex - 34, yy + 2)], Y, 0.7)
c.circ(ex, ey, er, K, WH, 0.8); c.poly([(ex + er * math.cos(a), ey + er * math.sin(a)) for a in [math.pi / 2 + k * math.pi / 20 for k in range(21)]], ICE)
ta = math.radians(23.44)
c.line([(ex - 29 * math.sin(ta), ey - 29 * math.cos(ta)), (ex + 29 * math.sin(ta), ey + 29 * math.cos(ta))], WH, 0.9)
for lat_d, col in ((0, WH), (52, Y), (66.56, ICE)):
    la = math.radians(lat_d); cx0, cy0 = ex + er * math.sin(la) * math.sin(ta), ey - er * math.sin(la) * math.cos(ta); hw = er * math.cos(la)
    c.line([(cx0 - hw * math.cos(ta), cy0 + hw * math.sin(ta)), (cx0 + hw * math.cos(ta), cy0 - hw * math.sin(ta))], col, 0.8)
c.text(ex, ey + 33, "TILT 23.4°", 9.5, WH, F)
c.circ(22, 78, 5, Y, K, 0.8); c.text(34, 78, "TODAY, 21 DECEMBER", 9.5, Y, F, "lm")
c.line([(14, 94), (30, 94)], R, 2); c.text(34, 94, "SUN AT CLOCK NOON (WIDTH ×3)", 9.5, WH, F, "lm")
# ---- below the horizon line: the same country in white line, and the year's daylight as a ribbon
g1 = [(x, 520 - 16 * math.sin(x * 0.012 + 1) - 5 * math.sin(x * 0.05)) for x in range(-5, 410, 5)]
c.poly(g1 + [(405, 572), (-5, 572)], DB); c.line(g1, WH, 1.0)
for i in range(1, 6): c.line([(x, y + i * 8 + 2 * math.sin(x * 0.06 + i)) for x, y in g1], PALE, 0.5)
def house(x, y, w, h):
    c.poly([(x, y), (x, y - h), (x + w / 2, y - h - w * 0.45), (x + w, y - h), (x + w, y)], B, WH, 0.8); c.poly([(x + w * 0.35, y - h * 0.3), (x + w * 0.65, y - h * 0.3), (x + w * 0.65, y - h * 0.75), (x + w * 0.35, y - h * 0.75)], Y)
gy = lambda x: g1[int((x + 5) / 5)][1]
for x, w, h in ((230, 16, 11), (250, 20, 14), (276, 15, 10), (212, 13, 9), (322, 17, 11)): house(x, gy(x + w / 2) + 2, w, h)
tx = 296; ty = gy(tx)
c.poly([(tx, ty + 2), (tx, ty - 30), (tx + 6, ty - 46), (tx + 12, ty - 30), (tx + 12, ty + 2)], B, WH, 0.8); c.line([(tx + 6, ty - 46), (tx + 6, ty - 53)], WH, 0.8); c.line([(tx + 3.5, ty - 50), (tx + 8.5, ty - 50)], WH, 0.8)
for x in (20, 44, 70, 150, 174, 360, 384):
    y = gy(x); c.line([(x, y), (x, y - 16)], WH, 1.0)
    for k in range(9): a = -1.57 + (k - 4) * 0.33; c.line([(x, y - 12 - (k % 3) * 2), (x + 13 * math.cos(a), y - 16 + 13 * math.sin(a))], WH, 0.5)
for x, h in ((100, 24), (112, 17), (124, 21)): c.poly(smooth([(x - 3, gy(x) + 1), (x - 3.4, gy(x) - h * 0.6), (x - 1, gy(x) - h), (x + 3, gy(x) - h * 0.7), (x + 3.4, gy(x) + 1)], 4), B, WH, 0.8)   # three old stones
lantern(c, 138, gy(138) - 7, 1.2, frame=WH)
for az, t in ((-90, "E"), (-45, "SE"), (0, "S"), (45, "SW"), (90, "W")):
    x = 200 + az * 1.5; c.poly([(x - 10, HZ + 36), (x + 10, HZ + 36), (x + 10, HZ + 49), (x - 10, HZ + 49)], B); c.text(x, HZ + 42.5, t, 11, WH, F)
rb = 562                                                      # daylight ribbon: one column per month
c.text(200, rb - 1, "HOURS OF DAYLIGHT, JANUARY TO DECEMBER", 9.5, WH, F)
for m in range(12):
    N = 15 + m * 30.4; dec = math.radians(23.44) * math.sin(2 * math.pi * (N - 80) / 365.0)
    hrs = 2 * math.degrees(math.acos(-math.tan(LAT) * math.tan(dec))) / 15; x0 = 14 + m * 31.2
    c.poly([(x0, rb + 7), (x0 + 28, rb + 7), (x0 + 28, rb + 36), (x0, rb + 36)], K, WH, 0.6)
    c.poly([(x0 + 1, rb + 35.5 - 28 * hrs / 24), (x0 + 27, rb + 35.5 - 28 * hrs / 24), (x0 + 27, rb + 35.5), (x0 + 1, rb + 35.5)], Y if m != 11 else OR)
c.save()

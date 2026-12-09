"""Midday: a chart of the North Atlantic, turned so the great circle from Poldhu to Signal Hill runs corner to corner."""
import math, random
from common import *
random.seed(12)
ICE = mix(B, WH, 0.5); DB = mix(B, K, 0.4); BUFF = mix(Y, WH, 0.62); BR = mix(R, K, 0.55); OR = mix(Y, R, 0.5); LB = mix(B, WH, 0.28)
c = C(B)
rad = math.radians
LAT0, LON0 = 50.5, -29.5
def ortho(lat, lon):
    la, lo, l0 = rad(lat), rad(lon - LON0), rad(LAT0)
    return complex(math.cos(la) * math.sin(lo), -(math.cos(l0) * math.sin(la) - math.sin(l0) * math.cos(la) * math.cos(lo)))
POLDHU, SIGNAL = (50.03, -5.26), (47.57, -52.68)
A = (complex(316, 112) - complex(84, 488)) / (ortho(*POLDHU) - ortho(*SIGNAL)); B0 = complex(84, 488) - A * ortho(*SIGNAL)
def P(lat, lon):
    z = A * ortho(lat, lon) + B0; return (z.real, z.imag)
def east_deg(lat, lon):                                        # screen angle of a parallel here, for labels
    (x0, y0), (x1, y1) = P(lat, lon - 0.5), P(lat, lon + 0.5); return -math.degrees(math.atan2(y1 - y0, x1 - x0))
def vec(lat, lon): return (math.cos(rad(lat)) * math.cos(rad(lon)), math.cos(rad(lat)) * math.sin(rad(lon)), math.sin(rad(lat)))
def gc(p, q, n=80):                                            # great circle by slerp
    a, b = vec(*p), vec(*q); om = math.acos(sum(i * j for i, j in zip(a, b))); out = []
    for i in range(n + 1):
        t = i / n; k0, k1 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
        v = [k0 * a[j] + k1 * b[j] for j in range(3)]; out.append((math.degrees(math.asin(v[2])), math.degrees(math.atan2(v[1], v[0]))))
    return out, om
def dest(p, brg, d):                                           # point at angular distance d (rad) on bearing brg
    la, lo = rad(p[0]), rad(p[1]); la2 = math.asin(math.sin(la) * math.cos(d) + math.cos(la) * math.sin(d) * math.cos(brg))
    lo2 = lo + math.atan2(math.sin(brg) * math.sin(d) * math.cos(la), math.cos(d) - math.sin(la) * math.sin(la2))
    return (math.degrees(la2), math.degrees(lo2))
# ---- sea furniture: portolan rhumbs from the rose, graticule, range rings from Poldhu
ROSE = (40.5, -27.5); rx, ry = P(*ROSE); north = math.radians(90 + east_deg(*ROSE))        # screen direction of north (ccw from +x)
for i in range(32):
    a = -north + i * math.pi / 16
    c.line([(rx, ry), (rx + 900 * math.cos(a), ry + 900 * math.sin(a))], DB, 0.45 if i % 2 else 0.7)
for lat in range(30, 80, 5):
    c.line([P(lat, lon) for lon in range(-80, 12, 2)], LB, 0.5)
for lon in range(-80, 15, 5):
    c.line([P(lat, lon) for lat in range(28, 80, 2)], LB, 0.5)
for km in range(500, 4500, 500):
    ring = [P(*dest(POLDHU, rad(b), km / 6371.0)) for b in range(0, 361, 3)]
    c.line(ring, Y, 1.3 if km % 1000 == 0 else 0.6)
# Gulf Stream and its drift: streamlines with arrowheads
for k in range(7):
    pts = []
    for i in range(60):
        t = i / 59; lat = 36.5 + k * 0.9 + 15 * t ** 1.5 + 1.2 * math.sin(t * 9 + k); lon = -72 + 58 * t + k * 0.8
        pts.append(P(lat, lon))
    c.dash(pts, ICE, 0.8, 9, 4)
    for i in (20, 38, 55):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]; a = math.atan2(y1 - y0, x1 - x0)
        c.poly([(x1 + 5 * math.cos(a), y1 + 5 * math.sin(a)), (x1 + 3 * math.cos(a + 2.4), y1 + 3 * math.sin(a + 2.4)), (x1 + 3 * math.cos(a - 2.4), y1 + 3 * math.sin(a - 2.4))], ICE)
# ---- land
NFLD = [(46.65, -53.07), (46.83, -54.18), (47.75, -53.95), (47.4, -54.9), (46.87, -55.8), (47.5, -55.9), (47.6, -57.5), (47.62, -59.3), (48.45, -58.5), (48.5, -59.25), (49.1, -58.4), (50.2, -57.6), (51.0, -56.9), (51.63, -55.45), (50.8, -56.1), (49.95, -56.75), (50.15, -55.75), (49.55, -55.9), (49.3, -55.0), (49.7, -54.3), (49.25, -53.5), (48.7, -53.8), (48.7, -53.08), (47.8, -53.75), (48.2, -52.85), (47.5, -53.1), (47.8, -52.8), (47.57, -52.68), (47.0, -52.9)]
MAIN = [(60.4, -64.4), (58.0, -62.5), (56.5, -61.3), (55.3, -59.8), (54.2, -57.4), (53.7, -57.0), (53.5, -55.9), (52.2, -55.7), (51.45, -57.1), (50.2, -60.0), (50.2, -63.5), (50.2, -66.4), (49.3, -68.0), (48.3, -69.5), (48.9, -67.3), (49.25, -65.0), (48.8, -64.2), (48.0, -64.6), (47.9, -65.8), (47.0, -64.9), (46.2, -64.3), (45.9, -63.5), (45.9, -62.0), (46.3, -61.3), (47.03, -60.6), (45.9, -59.97), (45.3, -61.0), (44.65, -63.6), (43.45, -65.6), (43.8, -66.15), (44.6, -65.8), (45.3, -64.4), (45.7, -64.7), (45.2, -66.1), (44.8, -67.0), (44.4, -68.2), (43.9, -69.6), (43.1, -70.7), (42.6, -70.6), (42.3, -71.0), (41.9, -70.5), (42.05, -70.2), (41.67, -69.95), (41.5, -71.0), (41.2, -72.5), (40.6, -74.0), (39, -74.5), (37, -76), (35.2, -75.5), (33, -79), (33, -88), (62, -88)]
GREEN = [(59.8, -43.9), (60.4, -45.5), (61.0, -48.3), (62.0, -49.7), (64.2, -51.8), (66.9, -53.7), (69.2, -51.0), (72, -55), (76, -40), (70.1, -22.3), (68.4, -27.5), (68.1, -31.5), (66.3, -35.6), (65.6, -37.7), (65.0, -40.2), (63.0, -41.6), (61.3, -42.6)]
ICEL = [(63.4, -19.0), (63.8, -22.7), (64.3, -22.0), (64.75, -23.9), (65.1, -22.3), (65.5, -24.5), (66.45, -22.5), (65.5, -21.2), (66.1, -20.4), (65.7, -18.1), (66.5, -16.2), (66.38, -14.53), (65.3, -13.6), (64.25, -15.2), (63.8, -16.8)]
EIRE = [(51.45, -9.8), (52.1, -10.45), (52.6, -9.6), (53.1, -9.2), (53.5, -10.15), (54.3, -10.0), (54.3, -8.6), (54.65, -8.8), (55.2, -8.2), (55.38, -7.37), (55.2, -6.1), (54.65, -5.55), (54.0, -6.3), (53.35, -6.1), (52.17, -6.36), (52.1, -7.6), (51.8, -8.3)]
GB = [(50.07, -5.71), (50.55, -5.0), (51.0, -4.55), (51.2, -3.1), (51.55, -2.7), (51.4, -3.3), (51.6, -4.3), (51.68, -5.1), (51.9, -5.3), (52.1, -4.7), (52.4, -4.1), (52.8, -4.75), (53.3, -4.6), (53.3, -3.1), (53.9, -3.0), (54.1, -3.2), (54.5, -3.6), (54.95, -3.2), (54.63, -4.86), (55.0, -5.1), (55.5, -4.7), (55.9, -4.9), (55.3, -5.8), (56.0, -5.6), (56.7, -6.2), (57.6, -5.8), (58.63, -5.0), (58.65, -3.0), (57.5, -4.2), (57.7, -2.0), (57.15, -2.05), (56.3, -2.6), (56.0, -3.3), (55.95, -2.4), (55.0, -1.4), (54.1, -0.1), (53.6, 0.1), (52.8, 0.3), (52.95, 1.3), (52.6, 1.75), (51.8, 1.2), (51.4, 0.6), (51.38, 1.45), (51.1, 1.35), (50.9, 0.97), (50.73, 0.25), (50.75, -1.1), (50.6, -2.0), (50.55, -2.45), (50.7, -3.0), (50.2, -3.65), (50.35, -4.15), (49.96, -5.2)]
EUR = [(50.95, 1.85), (50.2, 1.5), (49.5, 0.1), (49.3, -0.3), (49.7, -1.26), (49.72, -1.94), (48.65, -1.5), (48.65, -2.0), (48.85, -3.0), (48.7, -3.95), (48.33, -4.77), (48.04, -4.74), (47.8, -4.35), (47.3, -2.5), (47.2, -2.15), (46.15, -1.2), (45.6, -1.1), (44.65, -1.25), (43.4, -1.8), (43.4, -3.8), (43.6, -5.8), (43.79, -7.69), (43.3, -8.5), (42.9, -9.27), (42.1, -8.9), (41.15, -8.65), (39.36, -9.4), (38.7, -9.45), (37.0, -8.95), (37.1, -7.4), (36.5, -6.3), (36.0, -5.6), (36, 8), (54, 12), (53.5, 6), (51.3, 3.3)]
AFR = [(35.8, -5.9), (34.0, -6.85), (33.0, -8.6), (31.5, -9.8), (30.4, -9.7), (28, -12.9), (24, -15.5), (24, 0), (35.5, 0)]
LANDS = [NFLD, MAIN, GREEN, ICEL, EIRE, GB, EUR, AFR]
ISLES = [(37.8, -25.5, 3), (38.7, -27.2, 2.3), (38.5, -28.4, 2.6), (39.45, -31.2, 1.8), (36.97, -25.1, 1.4), (62.0, -7.0, 3), (60.3, -1.3, 3), (59.0, -3.0, 2.5), (57.8, -7.0, 3.5), (57.3, -6.2, 3), (43.93, -60.0, 2.2), (46.85, -56.3, 2), (54.2, -4.5, 2.4), (49.9, -6.3, 1.6), (32.75, -17.0, 2.6), (46.45, -63.2, 4.5), (49.5, -63.0, 4.5), (47.4, -61.8, 1.8), (49.2, -2.1, 1.8), (53.3, -4.4, 2.6), (56.4, -6.0, 2.6), (58.2, -6.6, 3.2)]
for width, col in ((13, LB), (8.5, ICE), (4.5, WH)):                                       # shoal water round every coast
    for L in LANDS: pts = [P(*q) for q in L]; c.line(pts + [pts[0]], col, width)
    for la, lo, r in ISLES: c.circ(*P(la, lo), r + width / 2, col)
mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
for L in LANDS: md.polygon([(x * S, y * S) for x, y in [P(*q) for q in L]], fill=255)
for la, lo, r in ISLES:
    x, y = P(la, lo); md.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
land = C(BUFF)
for i in range(-200, 400):                                                                   # fields: fine green ruling
    if i % 2 == 0: land.line([(i * 3, 0), (i * 3 + 300, 600)], mix(G, WH, 0.25), 0.5)
icemask = Image.new("L", (W, H), 0); idr = ImageDraw.Draw(icemask)                            # ice cap and highlands
gp = [P(*q) for q in GREEN]; idr.polygon([(x * S, y * S) for x, y in gp], fill=255)
land.im.paste(WH, (0, 0), icemask)
for _ in range(900):
    x, y = random.uniform(0, 400), random.uniform(0, 600); land.line([(x, y), (x + 5, y + 1.5)], B, 0.5)
for la, lo, n, sp in ((57.0, -4.8, 14, 0.8), (64.8, -18.5, 14, 0.8), (54.5, -3.1, 3, 0.2), (52.7, -3.8, 5, 0.4), (49.3, -57.6, 9, 0.7), (55, -63, 40, 3.5), (47.5, -70, 30, 3.0), (43, -5, 20, 2.5), (52, -9.7, 3, 0.2), (54.9, -8.1, 3, 0.2), (45, 2, 20, 3), (48.2, -54.6, 5, 0.5), (45.5, -62.5, 8, 1.0)):
    for _ in range(n):                                                                       # hills as little carets
        x, y = P(la + random.gauss(0, sp), lo + random.gauss(0, sp * 1.5)); h = random.uniform(2.5, 4.5)
        land.poly([(x - h, y + h * 0.7), (x, y - h * 0.7), (x + h, y + h * 0.7)], mix(BR, BUFF, 0.25)); land.line([(x - h, y + h * 0.7), (x, y - h * 0.7), (x + h, y + h * 0.7)], K, 0.45)
        land.poly([(x, y - h * 0.7), (x + h, y + h * 0.7), (x + h * 0.2, y + h * 0.7)], BR)
c.im.paste(land.im, (0, 0), mask)
for L in LANDS: pts = [P(*q) for q in L]; c.line(pts + [pts[0]], K, 0.9)
for la, lo, r in ISLES: x, y = P(la, lo); c.circ(x, y, r, None, K, 0.8)
# ---- Grand Banks, ice, ships, whales
for _ in range(700):
    la, lo = 45.2 + random.gauss(0, 1.3), -50.5 + random.gauss(0, 2.3)
    if (la - 45.2) ** 2 / 6.5 + (lo + 50.5) ** 2 / 20 < 1: c.circ(*P(la, lo), 0.55, random.choice([WH, ICE, Y]))
def berg(x, y, s):
    c.poly([(x - s, y), (x - s * 0.5, y - s * 1.1), (x - s * 0.1, y - s * 0.6), (x + s * 0.3, y - s * 1.5), (x + s, y)], WH, K, 0.5)
    c.poly([(x + s * 0.3, y - s * 1.5), (x + s, y), (x + s * 0.35, y)], ICE); c.line([(x - s * 1.3, y + 1), (x + s * 1.3, y + 1)], WH, 0.6)
for la, lo, s in ((49.5, -49.5, 6), (48.2, -47.5, 4.5), (51.5, -51, 5), (47.0, -46.5, 3.5), (53.5, -52.5, 6.5), (58, -50, 7), (56, -55, 5), (61, -40.5, 6), (64.5, -33, 5)): berg(*P(la, lo), s)
def ship(x, y, s, smoke=True, flip=1):
    c.poly([(x - 9 * s, y - 2.6 * s), (x + 10 * s * flip / abs(flip), y - 2.6 * s), (x + 7.5 * s, y), (x - 7.5 * s, y)], K, WH, 0.4)
    c.rect(x - 4 * s, y - 4.6 * s, x + 4 * s, y - 2.6 * s, WH);
    for fx in (-2, 1.2): c.rect(x + fx * s, y - 8 * s, x + (fx + 1.3) * s, y - 4.6 * s, R, K, 0.35)
    for mx in (-7, 7): c.line([(x + mx * s, y - 2.6 * s), (x + mx * s, y - 9 * s)], K, 0.5)
    if smoke:
        for i in range(16): t = i / 15; c.circ(x - 1 * s - 16 * s * t, y - 9 * s - 3 * s * t + random.gauss(0, 0.8), 0.8 + 1.6 * t, K if i % 2 else WH)
def dory(x, y, s):
    c.poly([(x - 5 * s, y - 1.5 * s), (x + 5 * s, y - 1.5 * s), (x + 3.5 * s, y), (x - 3.5 * s, y)], K, WH, 0.4)
    c.poly([(x - 3 * s, y - 2 * s), (x - 3 * s, y - 9 * s), (x + 1 * s, y - 2 * s)], WH, K, 0.4); c.poly([(x + 1.6 * s, y - 2 * s), (x + 1.6 * s, y - 7.5 * s), (x + 5 * s, y - 2 * s)], BUFF, K, 0.4)
def whale(x, y, s):
    c.poly([(x - 8 * s, y), (x - 5 * s, y - 3.2 * s), (x + 2 * s, y - 3.6 * s), (x + 7 * s, y - 1 * s), (x + 9 * s, y)], K)
    c.poly([(x + 9 * s, y - 1), (x + 12 * s, y - 4 * s), (x + 11.5 * s, y - 1 * s), (x + 13 * s, y + 0.5 * s)], K)
    for a in (-0.5, -0.15, 0.2, 0.55): c.line([(x - 4 * s, y - 3.4 * s), (x - 4 * s + 6 * s * math.sin(a), y - 3.4 * s - 6 * s * math.cos(a))], WH, 0.6)
    c.line([(x - 10 * s, y + 1), (x + 12 * s, y + 1)], WH, 0.7)
for la, lo, s in ((48.9, -36.5, 1.5), (50.4, -19.5, 1.3), (45.2, -43.0, 1.2), (53.0, -29, 1.1), (41.5, -55, 1.3), (49.2, -12.5, 1.0), (44.5, -22, 1.2)): ship(*P(la, lo), s)
for la, lo in ((45.6, -51.5), (44.4, -49.6), (46.2, -49.0), (44.9, -52.6)): dory(*P(la, lo), 1.1)
for la, lo, s in ((56.5, -38, 1.3), (42.0, -37, 1.5), (59.5, -27, 1.1), (37.5, -45, 1.4)): whale(*P(la, lo), s)
# ---- the two lines: the 1866 cable on the sea bed, and the signal overhead
cable, _ = gc((51.9, -10.35), (47.87, -53.37), 120)
cp = [P(la + 2.6 * math.sin(math.pi * i / 120) + 0.25 * math.sin(i * 0.8), lo) for i, (la, lo) in enumerate(cable)]
c.line(cp, K, 2.2); c.dash(cp, Y, 1.0, 2.5, 2.5)
rh = [P(POLDHU[0] + (SIGNAL[0] - POLDHU[0]) * t, POLDHU[1] + (SIGNAL[1] - POLDHU[1]) * t) for t in [i / 60 for i in range(61)]]
c.dash(rh, WH, 0.8, 3, 4)
path, om = gc(POLDHU, SIGNAL, 120); pp = [P(*q) for q in path]
c.line(pp, WH, 4.2); c.line(pp, R, 2.4)
for i in range(8, 116, 12):                                                                  # ... ... ... all the way over
    for j in (-2, 0, 2):
        x, y = pp[i + j]; c.circ(x, y, 2.5, K); c.circ(x, y, 1.7, Y)
for (la, lo), nm, dx, dy in ((POLDHU, "POLDHU", 20, 26), (SIGNAL, "SIGNAL HILL", 46, 22)):
    x, y = P(la, lo)
    for r in (9, 13, 17): c.arc(x, y, r, 0, 2 * math.pi, R, 0.8)
    c.circ(x, y, 5.5, WH, K, 0.9); c.circ(x, y, 2.6, R)
    c.rect(x + dx - len(nm) * 3.6 - 3, y + dy - 7, x + dx + len(nm) * 3.6 + 3, y + dy + 7, WH, K, 0.7)
    c.text(x + dx, y + dy, nm, 9.5, K, "DejaVuSans-Bold.ttf")
# ---- lettering
def label(la, lo, t, size, col, font="DejaVuSerif-Bold.ttf", perp=False):
    x, y = P(la, lo); c.rtext(x, y, t, size, col, east_deg(la, lo) - (90 if perp else 0), font)
for i, ch in enumerate("ATLANTIC"): label(*gc((56.2, -40), (55.6, -14), 7)[0][i], ch, 19, WH)
for i, ch in enumerate("OCEAN"): label(*gc((45.2, -38), (45.5, -22), 4)[0][i], ch, 19, WH)
label(46.0, -58.2, "NEWFOUNDLAND", 9.5, WH, perp=True); label(55.6, -11.8, "IRELAND", 9.5, WH, perp=True); label(48.3, -8.3, "CORNWALL", 9.5, WH); label(54.5, -62.5, "LABRADOR", 10, K, perp=True)
label(43.2, -50.5, "GRAND BANKS", 9.5, WH); label(40.0, -60, "Gulf Stream", 11, WH, "DejaVuSerif.ttf")
label(55.9, -31, "the cable of 1866", 9.5, Y, "DejaVuSerif.ttf"); label(63.0, -19, "ICELAND", 9.5, WH)
km = om * 6371
label(50.3, -31, "great circle  %d km" % (round(km / 10) * 10), 10, WH, "DejaVuSans-Bold.ttf")
label(47.6, -19.5, "rhumb line", 9, WH, "DejaVuSerif.ttf")
for lat in range(40, 70, 5): label(lat + 0.7, -43.2, "%d°" % lat, 9, ICE, "DejaVuSans.ttf")
for lon in range(-50, -10, 10): label(42.0, lon + 1.1, "%d°" % -lon, 9, ICE, "DejaVuSans.ttf", perp=True)
# ---- compass rose
c.circ(rx, ry, 37, B, WH, 0.8); c.circ(rx, ry, 31, None, WH, 0.5)
for i in range(64): a = -north + i * math.pi / 32; c.line([(rx + 31 * math.cos(a), ry + 31 * math.sin(a)), (rx + (37 if i % 4 else 34) * math.cos(a), ry + (37 if i % 4 else 34) * math.sin(a))], WH, 0.5)
for rr, step, w, cols in ((20, 8, 0.12, (ICE, DB)), (29, 4, 0.2, (Y, OR)), (44, 2, 0.26, (WH, K))):
    for i in range(1 if rr != 44 else 0, 16, 2 if rr != 44 else 4):
        if rr == 29 and i % 4 != 2: continue
        if rr == 20 and i % 2 != 1: continue
        a = -north + i * math.pi / 8; tip = (rx + rr * math.cos(a), ry + rr * math.sin(a))
        for sgn, col in ((-1, cols[0]), (1, cols[1])):
            c.poly([(rx, ry), tip, (rx + 8 * math.cos(a + sgn * w * 3), ry + 8 * math.sin(a + sgn * w * 3))], col, K, 0.4)
nx, ny = rx + 52 * math.cos(-north), ry + 52 * math.sin(-north)
c.poly([(nx + 7 * math.cos(-north), ny + 7 * math.sin(-north)), (nx + 5 * math.cos(-north + 2.3), ny + 5 * math.sin(-north + 2.3)), (nx + 5 * math.cos(-north - 2.3), ny + 5 * math.sin(-north - 2.3))], R, K, 0.5)
c.circ(rx, ry, 3, Y, K, 0.6)
c.rtext(rx + 64 * math.cos(-north), ry + 64 * math.sin(-north), 'N', 12, WH, math.degrees(north) - 90, 'DejaVuSerif-Bold.ttf')
# ---- neat line with a ticked border, and the title
c.rect(0, 0, 400, 600, None, K, 7); c.rect(3.2, 3.2, 396.8, 596.8, None, WH, 2.2)
for i in range(0, 60):
    if i % 2 == 0:
        c.rect(i * 10, 3.2, i * 10 + 10, 5.4, K); c.rect(i * 10, 594.6, i * 10 + 10, 596.8, K); c.rect(3.2, i * 10, 5.4, i * 10 + 10, K); c.rect(394.6, i * 10, 396.8, i * 10 + 10, K)
c.rect(16, 16, 196, 62, WH, K, 1.0); c.rect(19, 19, 193, 59, None, R, 0.6)
c.text(106, 31, "NORTH ATLANTIC", 12.5, K, "DejaVuSerif-Bold.ttf"); c.text(106, 47, "12 December 1901", 10.5, R, "DejaVuSerif.ttf")
c.save()

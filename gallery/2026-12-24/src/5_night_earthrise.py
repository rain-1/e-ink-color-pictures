"""Night: the Earth coming up over the Moon's edge, as three men first saw it on 24 December 1968."""
import math, random
import numpy as np
from common import *
random.seed(1968)
ICE = mix(B, WH, 0.7); DIM = mix(B, K, 0.45); BUF = mix(Y, WH, 0.4); OR = mix(Y, R, 0.45)
g = lambda t: WH if t < 0.3 else mix(B, WH, 0.78) if t < 0.5 else mix(B, WH, 0.55) if t < 0.7 else mix(B, K, 0.55)   # moon greys as blue-white steps: neutral grey dithers to confetti
c = C(K)
# stars: a dusty band, a scatter, and one that is not quite a star
for _ in range(1700):
    t = random.random(); x, y = random.gauss(40 + 330 * t, 26), random.gauss(60 + 300 * t * t, 22) - 40 * t
    c.circ(x, y, random.choice([0.3, 0.3, 0.45, 0.6]), random.choice([B, B, B, ICE, WH]))
for _ in range(420): c.circ(random.uniform(0, 400), random.uniform(0, 440), random.choice([0.35, 0.5, 0.5, 0.8, 1.1]), random.choice([WH, WH, ICE, B]))
for x, y in ((38, 210), (352, 52), (318, 348), (150, 44), (22, 380)):
    c.line([(x - 6, y), (x + 6, y)], ICE, 0.4); c.line([(x, y - 6), (x, y + 6)], ICE, 0.4); c.circ(x, y, 1.5, WH)
c.star(64, 96, 8, Y, None, folds=OR); c.line([(64, 82), (64, 110)], Y, 0.4); c.line([(50, 96), (78, 96)], Y, 0.4)
# ---- the Earth: an orthographic globe rendered per pixel, coasts from rough lat/lon outlines
LAND = [
 [(37,10),(33,22),(31,32),(22,37),(12,43),(11,51),(2,45),(-10,40),(-17,38),(-25,35),(-34,26),(-34,19),(-22,14),(-12,13),(-5,11),(4,9),(5,-4),(4,-8),(8,-13),(15,-17),(21,-17),(28,-12),(33,-8),(36,-5)],
 [(36,-9),(43,-9),(48,-4),(51,2),(54,8),(57,8),(58,6),(62,5),(70,20),(70,60),(55,60),(45,50),(41,40),(36,36),(37,28),(36,22),(38,16),(44,9),(43,4),(37,-2)],
 [(30,35),(32,47),(25,56),(17,55),(13,44),(22,38)], [(50,-5),(58,-6),(58,-2),(53,1),(51,1)], [(64,-22),(66,-15),(64,-14),(63,-20)],
 [(12,-72),(10,-62),(5,-52),(0,-50),(-5,-35),(-13,-38),(-23,-42),(-34,-54),(-41,-63),(-52,-69),(-54,-72),(-45,-75),(-30,-72),(-18,-70),(-5,-81),(1,-79),(8,-77)],
 [(60,-44),(66,-36),(72,-22),(81,-20),(83,-40),(78,-68),(70,-54)],
 [(10,-84),(18,-88),(21,-87),(18,-95),(25,-97),(30,-90),(25,-81),(31,-81),(35,-76),(41,-70),(45,-66),(47,-53),(52,-56),(60,-64),(62,-78),(55,-82),(58,-94),(68,-100),(70,-125),(60,-140),(48,-125),(34,-120),(23,-110),(16,-96)]]
EX, EY, ER = 236 * S, 196 * S, 84 * S
yy, xx = np.mgrid[EY - ER:EY + ER + 1, EX - ER:EX + ER + 1].astype(np.float32)
px, py = (xx - EX) / ER, -(yy - EY) / ER
rr = px * px + py * py; inside = rr < 1; pz = np.sqrt(np.clip(1 - rr, 0, 1))
tl = math.radians(-14); qx, qy = px * math.cos(tl) - py * math.sin(tl), px * math.sin(tl) + py * math.cos(tl)       # the globe lies over on its side
la0, lo0 = math.radians(6), math.radians(2)
Y3 = qy * math.cos(la0) + pz * math.sin(la0); Z3 = -qy * math.sin(la0) + pz * math.cos(la0)
lat = np.degrees(np.arcsin(np.clip(Y3, -1, 1))); lon = np.degrees(np.arctan2(qx, Z3) + lo0)
lon = (lon + 180) % 360 - 180
land = np.zeros(lat.shape, bool)
for poly in LAND:
    hit = np.zeros(lat.shape, bool)
    for (a1, o1), (a2, o2) in zip(poly, poly[1:] + poly[:1]):
        if a1 == a2: continue
        cond = ((a1 > lat) != (a2 > lat)) & (lon < (o2 - o1) * (lat - a1) / (a2 - a1) + o1)
        hit ^= cond
    land |= hit
rl, ro = np.radians(lat), np.radians(lon)
img = np.zeros(lat.shape + (3,), np.float32); img[:] = B
sea2 = np.sin(ro * 9 + 3 * np.sin(rl * 7)) * np.cos(rl * 11) > 0.55; img[sea2] = mix(B, K, 0.3)
img[land] = G
desert = land & (((lat > 14) & (lat < 33) & (lon > -20) & (lon < 60)) | ((lat < -17) & (lat > -30) & (lon > 10) & (lon < 26)))
img[desert] = mix(OR, WH, 0.3); img[land & (np.sin(ro * 23) * np.sin(rl * 29) > 0.5)] = mix(G, Y, 0.4)
img[land & (lat > 60)] = WH; img[(lat < -66 + 3 * np.sin(ro * 3)) | (lat > 80)] = WH
cloud = (np.sin(ro * 4 + 2.5 * np.sin(rl * 5)) * np.cos(rl * 6 + 1.5 * np.sin(ro * 3)) + 0.5 * np.sin(ro * 13 + rl * 9) * np.sin(rl * 17 - ro * 5)) > 0.9
cloud |= (np.abs(lat - 5 - 4 * np.sin(ro * 5)) < 2.2) & (np.sin(ro * 16) > 0.2)                                     # the doldrum belt
for cla, clo, sgn in ((-48, -12, 1), (50, -32, -1), (-44, 52, 1)):                         # cyclones
    dla, dlo = rl - math.radians(cla), (ro - math.radians(clo)) * np.cos(rl)
    d = np.sqrt(dla * dla + dlo * dlo); th = np.arctan2(dla, dlo)
    cloud |= (np.sin(2 * th + sgn * 7 * np.log(d + 0.03)) > 0.25) & (d < 0.26) & (d > 0.02)
img[cloud] = WH
coast = land ^ np.roll(land, 2, 0) | land ^ np.roll(land, 2, 1); img[coast & ~cloud] = mix(G, K, 0.6)
Lx, Ly, Lz = -0.50, 0.78, 0.38                                   # sunlight from the upper left; the night side falls toward the Moon
lam = np.clip((px * Lx + py * Ly + pz * Lz) * 2.6 + 0.12, 0, 1)
img *= lam[..., None]
rim = (rr > 0.955) & inside & (lam > 0.3); img[rim] = img[rim] * 0.4 + np.array(ICE, np.float32) * 0.6
base = np.asarray(c.im, np.float32)[EY - ER:EY + ER + 1, EX - ER:EX + ER + 1]
c.im.paste(Image.fromarray(np.where(inside[..., None], img, base).astype(np.uint8)), (EX - ER, EY - ER)); c.d = ImageDraw.Draw(c.im)
# ---- the ship: small, tin-coloured, one lit window
T = lambda u, v: (84 + u * 0.83 - v * 0.56, 316 + u * 0.56 + v * 0.83)
c.poly([T(-30, -4), T(-22, -9), T(-22, 9), T(-30, 4)], g(0.6), WH, 0.4); c.poly([T(-22, -7), T(6, -7), T(6, 7), T(-22, 7)], g(0.25), WH, 0.4)
c.poly([T(6, -7.5), T(20, -1.5), T(20, 1.5), T(6, 7.5)], WH, g(0.5), 0.4); c.poly([T(-22, 0), T(6, 0), T(6, 7), T(-22, 7)], g(0.55))
for u in (-15, -8, -1): c.line([T(u, -7), T(u, 7)], K, 0.4)
c.circ(*T(11, -1.5), 1.5, Y); c.line([T(-10, -7), T(-14, -16)], WH, 0.4); c.circ(*T(-14, -16), 2.2, None, WH, 0.4)
for i in range(46): c.circ(40 + i * 8.2, 372 - 96 * math.sin(i / 45 * 2.2) + i * 0.3, 0.45, DIM) if not (4 < i < 8) else None
# ---- the Moon: a near horizon, lit low from the left, cratered all the way to the frame
hz = lambda x: 436 + 0.0007 * (x - 150) ** 2 - 5 * math.exp(-((x - 300) / 28) ** 2) - 3 * math.exp(-((x - 70) / 18) ** 2) + 1.2 * math.sin(x * 0.21)
c.poly([(x, hz(x)) for x in range(0, 401, 2)] + [(400, 600), (0, 600)], g(0.42))
c.line([(x, hz(x) + 0.6) for x in range(0, 401, 2)], WH, 1.3)
for i in range(74):                                              # the ground darkens toward us in bands
    d = i / 74; y0 = 436 + 166 * d ** 1.5
    c.line([(x, y0 + 0.0007 * (x - 150) ** 2 * (1 - d) + 12 + 2 * math.sin(x * 0.05 + i)) for x in range(0, 401, 8)], g(0.42 + 0.3 * d) if i % 2 else g(0.3 + 0.2 * d), 0.5 + 1.2 * d)
def crater(x, d, size):
    y = hz(x) + 6 + 160 * d ** 1.45; rx = size * (0.35 + 0.9 * d); ry = rx * (0.16 + 0.42 * d)
    c.ell(x + rx * 0.1, y + ry * 0.2, rx * 1.3, ry * 1.35, 0, g(0.6))                    # ejecta shadow to the right
    c.ell(x, y, rx * 1.12, ry * 1.14, 0, g(0.12), K if rx > 4 else None, 0.4)           # the lit rim
    c.ell(x - rx * 0.05, y - ry * 0.02, rx * 0.92, ry * 0.9, 0, K)                       # shadow thrown by the near wall
    c.ell(x + rx * 0.2, y + ry * 0.06, rx * 0.7, ry * 0.76, 0, g(0.45))                  # the sunlit floor and far wall
    c.ell(x + rx * 0.36, y + ry * 0.08, rx * 0.46, ry * 0.6, 0, g(0.2))
    if rx > 14:
        c.ell(x + rx * 0.1, y, rx * 0.12, ry * 0.3, 0, WH); c.ell(x + rx * 0.16, y + ry * 0.05, rx * 0.1, ry * 0.2, 0, K)   # central peak
        for a in range(18):                                                               # rays
            aa = a * 0.349 + 0.1; c.line([(x + rx * 1.2 * math.cos(aa), y + ry * 1.2 * math.sin(aa)), (x + rx * random.uniform(1.5, 2.1) * math.cos(aa), y + ry * random.uniform(1.5, 2.1) * math.sin(aa))], g(0.15), 0.5)
cr = [(random.uniform(-10, 410), random.random() ** 0.8, random.choice([1.5, 2, 2, 3, 3, 4, 6])) for _ in range(330)]
cr += [(64, 0.3, 30), (300, 0.2, 26), (190, 0.5, 38), (350, 0.62, 32), (40, 0.8, 34), (270, 0.93, 44), (130, 0.1, 20), (236, 0.05, 16), (120, 0.97, 30), (360, 0.04, 14), (20, 0.08, 16)]
for x, d, sz in sorted(cr, key=lambda t: t[1]): crater(x, d, sz)
for _ in range(900):                                             # boulders and their long shadows
    x, d = random.uniform(0, 400), random.random(); y = hz(x) + 5 + 161 * d ** 1.45; r = 0.4 + 1.1 * d * random.random()
    c.line([(x, y), (x + 3 + 6 * d, y + 0.3)], K, r); c.circ(x, y - r * 0.3, r, WH)
c.save()

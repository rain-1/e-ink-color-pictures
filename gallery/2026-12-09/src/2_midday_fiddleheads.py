"""Midday: five fern croziers stood up like Blossfeldt's — an Urformen plate in colour."""
import math, random
from common import *
random.seed(1932)
DG = mix(G, K, 0.5); LG = mix(G, Y, 0.55); BR = mix(R, K, 0.55); OR = mix(Y, R, 0.5)
c = C(WH)
# midday disc and ruled plate
c.circ(200, 250, 172, Y)
for r in range(178, 260, 7):
    for i in range(int(r * 1.1)):
        a = 2 * math.pi * i / int(r * 1.1) + r
        c.circ(200 + r * math.cos(a), 250 + r * math.sin(a), 0.75 * (1 - (r - 178) / 95), Y)

def tube(pts, rs, hairs=0.0, dark=DG, mid=G, hi=LG):
    for (x, y), r in zip(pts, rs): c.circ(x, y, r + 0.7, K)
    for (x, y), r in zip(pts, rs): c.circ(x, y, r, dark)
    for (x, y), r in zip(pts, rs): c.circ(x - r * 0.22, y - r * 0.18, r * 0.66, mid)
    for (x, y), r in zip(pts, rs): c.circ(x - r * 0.42, y - r * 0.36, r * 0.26, hi)
    if hairs:
        for i in range(1, len(pts) - 1):
            (x, y), r = pts[i], rs[i]
            nx, ny = pts[i + 1][1] - pts[i - 1][1], -(pts[i + 1][0] - pts[i - 1][0])
            L = math.hypot(nx, ny) or 1; nx, ny = nx / L, ny / L
            for sgn in (-1, 1):
                if random.random() < hairs:
                    hl = r * random.uniform(0.5, 1.3) + 1.2
                    jx, jy = random.uniform(-.5, .5), random.uniform(0.1, .9)
                    c.line([(x + sgn * nx * r * 0.8, y + sgn * ny * r * 0.8),
                            (x + sgn * nx * (r + hl) + jx * hl, y + sgn * ny * (r + hl) + jy * hl)],
                           random.choice([BR, BR, OR, K]), 0.45)

def crozier(x0, y0, height, lean, r0, turns, R0, hand=1, depth=2, unfurl=0.0):
    """stem rising from (x0,y0), ending in a log-spiral coil; pinnae are smaller croziers."""
    pts, rs = [], []
    n = max(12, int(height / 0.8))
    for i in range(n):
        t = i / (n - 1)
        pts.append((x0 + lean * height * t * t + hand * 3 * math.sin(t * 5) * r0 / 6, y0 - height * t))
        rs.append(r0 * (1 - 0.38 * t))
    # spiral: tangent continuous with the stem's top (heading up)
    cx, cy = pts[-1][0] + hand * R0, pts[-1][1]
    k = 0.105
    m = int(turns * 150)
    sp, sr = [], []
    for i in range(1, m):
        ph = turns * 2 * math.pi * i / m
        rad = R0 * math.exp(-k * ph)
        a = math.pi + ph if hand > 0 else -ph
        sp.append((cx + rad * math.cos(a) , cy - rad * math.sin(a) if hand > 0 else cy + rad * math.sin(a)))
        sr.append(max(0.5, rs[-1] * math.exp(-0.085 * ph)))
    if depth > 0:
        # coiled pinnae inside the spiral
        for i in range(12, len(sp) - 20, max(9, int(150 / (R0 * 0.32)))):
            (x, y), r = sp[i], sr[i]
            dx, dy = cx - x, cy - y; d = math.hypot(dx, dy) or 1
            if d < 7: continue
            px, py = x + dx / d * (r + d * 0.16), y + dy / d * (r + d * 0.16)
            rr = min(d * 0.17, 5.5)
            c.circ(px, py, rr + 0.6, K); c.circ(px, py, rr, G)
            for j in range(10):                      # tiny whorl
                a = j * 0.9 + i; q = rr * (1 - j / 10)
                c.circ(px + q * 0.5 * math.cos(a), py + q * 0.5 * math.sin(a), max(0.4, q * 0.36), LG if j % 2 else DG)
        # unfurled pinnae lower on the stem: little croziers on stalks, alternating
        cnt = int(unfurl * 9)
        for j in range(cnt):
            t = 0.28 + 0.62 * j / max(1, cnt)
            idx = int(t * (n - 1)); (x, y) = pts[idx]
            sgn = 1 if j % 2 else -1
            L = height * 0.2 * (1.15 - t) + 8
            a = -math.pi / 2 + sgn * (1.15 - 0.5 * t)
            arm, ar = [], []
            ax, ay, hd = x, y, a + sgn * 0.75
            for q in range(int(L * 1.15)):
                u = q / (L * 1.15)
                hd -= sgn * 1.5 / (L * 1.15)             # arc outward, then lift
                ax += math.cos(hd); ay += math.sin(hd)
                arm.append((ax, ay)); ar.append(rs[idx] * 0.42 * (1 - 0.4 * u))
            tube(arm, ar, 0.25)
            ex, ey = arm[-1]
            # a small coil at the tip, with a comb of leaflets
            sub, sbr = [], []
            RR = L * 0.2 + 2
            for q in range(1, 90):
                ph = 1.6 * 2 * math.pi * q / 90; rad = RR * math.exp(-0.13 * ph)
                aa = (math.pi + ph) if sgn > 0 else -ph
                ccx = ex + sgn * RR
                sub.append((ccx + rad * math.cos(aa), ey - 7 * 0 - (rad * math.sin(aa) if sgn > 0 else -rad * math.sin(aa)))); sbr.append(max(0.5, ar[-1] * (1 - q / 110)))
            for q in range(2, len(arm) - 1, 3):
                for s2 in (-1, 1):
                    lx, ly = arm[q]
                    c.ell(lx + s2 * 2.2 * math.sin(a), ly - s2 * 2.2 * math.cos(a) , 3.3, 1.3, a + s2 * 1.0, G, K, 0.35)
            tube(sub, sbr)
    tube(pts, rs, 0.75)
    # papery scales thick at the base
    for _ in range(int(height * 0.5)):
        t = random.random() ** 2.2; idx = int(t * (n - 1)); (x, y) = pts[idx]; r = rs[idx]
        sx = x + random.uniform(-r, r)
        c.poly([(sx - 1.3, y), (sx + random.uniform(-2, 2), y - random.uniform(4, 9)), (sx + 1.3, y)], random.choice([BR, OR, BR]), K, 0.3)
    tube(sp, sr, 0.5)
    return cx, cy

# back row, then front
crozier(52, 640, 250, 0.02, 6.5, 2.3, 24, -1, unfurl=0.9)
crozier(350, 640, 290, -0.02, 7, 2.4, 27, 1, unfurl=0.8)
crozier(126, 640, 370, -0.04, 9, 2.7, 38, -1, unfurl=0.45)
crozier(286, 640, 330, 0.05, 8.5, 2.6, 34, 1, unfurl=0.6)
crozier(190, 640, 470, 0.0, 12.5, 3.0, 54, 1, unfurl=0.0)
# spores / drifting seed, caption
c.pappus(332, 92, 24, K, BR, -0.3)
c.poly([(0, 562), (400, 562), (400, 600), (0, 600)], WH)
c.line([(14, 562), (386, 562)], K, 0.8); c.line([(14, 565), (386, 565)], K, 0.35)
c.text(200, 577, "URFORMEN  DER  KUNST", 9.5, K, "DejaVuSerif-Bold.ttf", spacing=1.6)
c.text(200, 590, "Farnwedel  ·  9. XII. 1932 – 2026", 7.5, K, "DejaVuSerif.ttf")
c.save()

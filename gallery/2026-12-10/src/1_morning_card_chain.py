"""Morning: the laced chain of punched cards hanging in a Jacquard loom; the holes spell the flower in the cloth."""
import math, random
from common import *
random.seed(1815)
BUFF = mix(mix(Y, R, 0.2), WH, 0.62); SH = mix(BUFF, K, 0.3); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.45)
WOOD = mix(mix(R, Y, 0.45), K, 0.45); LEAD = mix(B, K, 0.6); ICE = mix(B, WH, 0.6)
# --- the design: a sprig, 24 wide x 51 rows (one card = three rows)
PW, PH = 24, 51
pim = Image.new("L", (PW, PH), 0); pd = ImageDraw.Draw(pim)
pd.line([(12, 50), (12, 30), (11, 20)], fill=4, width=1)
for (x0, y0, x1, y1) in ((12, 44, 3, 36), (12, 38, 21, 29), (12, 33, 5, 27)):
    pd.polygon([(x0, y0), ((x0 + x1) // 2 + 1, y1 - 1), (x1, y1), ((x0 + x1) // 2 - 1, y0 + 1)], fill=3)
for k in range(6):
    a = k * math.pi / 3 + 0.3
    pd.ellipse([11.5 + 6 * math.cos(a) - 3.4, 11 + 6 * math.sin(a) - 3.4, 11.5 + 6 * math.cos(a) + 3.4, 11 + 6 * math.sin(a) + 3.4], fill=1 if k % 2 else 2)
pd.ellipse([9, 8.5, 14, 13.5], fill=5)
for x, y in ((2, 2), (21, 3), (1, 22), (22, 20), (3, 48), (20, 46), (22, 38)): pd.point((x, y), fill=5)
PAT = np.array(pim)

c = C(G)
# --- harness cords, eyelets and lead weights behind
for i in range(100):
    x = 2 + i * 4
    c.line([(x, 0), (x, 505)], DG, 1.0)
    ye = 250 + (i * 3 % 8) * 9
    c.ell(x, ye, 1.1, 2.6, 0, Y, K, 0.3)
    yw = 430 + (i * 5 % 8) * 7
    c.line([(x, yw), (x, yw + 26)], K, 2.4); c.line([(x - 0.5, yw + 1), (x - 0.5, yw + 24)], LEAD, 1.0)
    c.line([(x - 0.7, yw + 2), (x - 0.7, yw + 9)], ICE, 0.5)
for y in (120, 126):                                       # comber board
    c.line([(0, y), (400, y)], K, 3.2); c.line([(0, y - 0.6), (400, y - 0.6)], WOOD, 1.8)
for i in range(100): c.circ(2 + i * 4, 123, 0.8, Y)

def chain(n, x0, y0, sc, amp, ph, fill, shade, holec, cord, numbers):
    cards = []
    for i in range(n):
        u = i * 0.33 + ph
        cards.append((x0 + amp * math.sin(u), y0 + 36 * sc * i, 0.075 * math.cos(u) * (amp / 28) + (0.012 if i % 2 else -0.012)))
    def P(i, u, v):
        x, y, a = cards[i]; ca, sa = math.cos(a), math.sin(a)
        return (x + (u * ca - v * sa) * sc, y + (u * sa + v * ca) * sc)
    for i in range(n):
        c.poly([P(i, -112, -17), P(i, 112, -17), P(i, 112, 17), P(i, -112, 17)], fill, K, 0.6)
        c.poly([P(i, -111, 12), P(i, 111, 12), P(i, 111, 16.4), P(i, -111, 16.4)], shade)
        for r in range(3):
            row = PAT[(i * 3 + r) % PH]
            for k in range(24):
                u = (k - 11.5) * 7.6 + (4 if k >= 12 else -4)
                if row[k]: c.circ(*P(i, u, (r - 1) * 9.5 - 1), 2.5 * sc, holec)
                elif sc > 0.8: c.circ(*P(i, u, (r - 1) * 9.5 - 1), 0.5, mix(WH, K, 0.4))       # unpunched guide marks
        for u in (-104, 0, 104):
            for v in (-9, 8): c.circ(*P(i, u, v), 1.7 * sc, K)
        if numbers: c.text(*P(i, -104, -0.5), str(i + 1), 6.5, K, font="DejaVuSans-Bold.ttf")
    for i in range(n - 1):                                 # lacing: crossed cords between neighbours
        for u in (-104, 0, 104):
            a, b = P(i, u - 2.5, 8), P(i + 1, u + 2.5, -9); a2, b2 = P(i, u + 2.5, 8), P(i + 1, u - 2.5, -9)
            c.line([a, b], cord, 1.1 * sc + 0.3); c.line([a2, b2], cord, 1.1 * sc + 0.3)
    return P
chain(32, 50, -6, 0.44, 7, 2.0, Y, mix(Y, R, 0.4), K, K, False)
P = chain(15, 226, 6, 1.0, 28, 0.5, WH, BUFF, K, R, True)
# a bobbin of red lacing thread and its needle hang from the main chain
bx, by = P(14, 104, 17)
c.line([(bx, by), (bx + 6, by + 22), (bx + 2, by + 40)], R, 0.9)
# a moth resting on card 6
mx, my = P(5, 60, -2)
M = 1.7
for s in (-1, 1):
    c.poly([(mx, my - 2 * M), (mx + s * 13 * M, my - 9 * M), (mx + s * 15 * M, my + 3 * M), (mx + s * 4 * M, my + 6 * M)], Y, K, 0.6)
    c.poly([(mx, my + 3 * M), (mx + s * 9 * M, my + 5 * M), (mx + s * 8 * M, my + 12 * M), (mx + s * 2 * M, my + 9 * M)], mix(Y, R, 0.5), K, 0.5)
    c.circ(mx + s * 9 * M, my - 2 * M, 3.2, K); c.circ(mx + s * 9 * M, my - 2 * M, 1.5, WH)
    c.line([(mx + s * 3 * M, my), (mx + s * 13 * M, my - 6 * M)], K, 0.4)
    c.line([(mx, my - 5 * M), (mx + s * 5 * M, my - 12 * M)], K, 0.5)
c.ell(mx, my + 1, 3, 11, 0, mix(R, K, 0.5), K, 0.4)
# --- breast beam and the cloth the cards are weaving
CL = 524
c.poly([(0, 504), (400, 504), (400, CL), (0, CL)], WOOD, K, 0.8)
for i in range(60): c.line([(random.uniform(0, 400), 506 + random.uniform(0, 16))] * 1 + [(random.uniform(0, 400), 506 + random.uniform(0, 16))], mix(WOOD, K, 0.4), 0.4)
for x in range(0, 400, 3): c.line([(x, 507 + 5 * math.sin(x * 0.05)), (x + 14, 510 + 5 * math.sin(x * 0.05 + 1))], mix(WOOD, Y, 0.3), 0.4)
COL = {0: R, 1: WH, 2: Y, 3: G, 4: K, 5: Y}
for j in range(38):
    for i in range(200):
        v = PAT[(j + 6) % PH][(i + 12 * ((j + 6) // PH)) % PW]
        col = COL[int(v)]
        if v == 0 and (i + 2 * j) % 5 == 0: col = mix(R, K, 0.45)
        if v and (2 * i + j) % 9 == 0: col = R
        c.d.rectangle([i * 6, (CL + j * 2) * 3, i * 6 + 5, (CL + j * 2) * 3 + 5], fill=col)
c.line([(0, CL), (400, CL)], K, 1.0)
card(c, 46, 468, 44, -0.35, WH, K, K, R)                   # the motif card, tucked among the weights
c.line([(27, 475), (20, 490), (24, 503)], R, 0.8)
c.save()

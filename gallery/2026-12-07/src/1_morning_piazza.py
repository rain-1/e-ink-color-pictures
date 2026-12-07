# Morning — "Pianta della Piazza". An engraved plan of St Peter's Square in the manner of
# Nolli: basilica poché in red, the oval floor in yellow, 352 columns as dots each casting a
# short blue morning shadow, the obelisk a gnomon, Borgo blocks hatched, gardens stippled green.
import math, random
from lib import *
random.seed(1598)
c = Canvas(W)
CX, CY, A, Bb = 200, 392, 150, 112          # the oval
SH = (0.42, -0.90)                            # shadow direction (sun low in the south-east; west is up)

def in_oval(x, y, pad=0): return ((x - CX) / (A + pad)) ** 2 + ((y - CY) / (Bb + pad)) ** 2 < 1
def in_trap(x, y, pad=0):
    if not (212 - pad < y < 300): return False
    t = (y - 212) / 88; hw = 96 - 34 * t + pad
    return abs(x - CX) < hw
def in_bas(x, y, pad=0):
    return (abs(x - CX) < 62 + pad and 150 - pad < y < 214 + pad) or (abs(x - CX) < 104 + pad and 40 - pad < y < 152 + pad)
def free(x, y, pad=10): return not (in_oval(x, y, pad + 22) or in_trap(x, y, pad + 8) or in_bas(x, y, pad))

# --- city blocks: hatched islands ---------------------------------------------------------
def hatch_poly(pts, step=2.2, ang=0.8, col=K, w=0.45):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    m = Image.new("L", c.im.size, 0); ImageDraw.Draw(m).polygon(c._p(pts), fill=255)
    lay = Image.new("RGB", c.im.size, W); ld = ImageDraw.Draw(lay)
    r = max(max(xs) - min(xs), max(ys) - min(ys)) * 1.5; mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    k = -r
    while k < r:
        p0 = (mx + k * math.cos(ang + 1.57) - r * math.cos(ang), my + k * math.sin(ang + 1.57) - r * math.sin(ang))
        p1 = (mx + k * math.cos(ang + 1.57) + r * math.cos(ang), my + k * math.sin(ang + 1.57) + r * math.sin(ang))
        ld.line(c._p([p0, p1]), fill=col, width=max(1, round(w * S))); k += step
    c.im.paste(lay, (0, 0), m); c.line(list(pts) + [pts[0]], K, 0.9)

def blocks(x0, y0, x1, y1, depth=0):
    w, h = x1 - x0, y1 - y0
    corners_free = all(free(x, y) for x, y in [(x0, y0), (x1, y0), (x1, y1), (x0, y1), ((x0 + x1) / 2, (y0 + y1) / 2), ((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), (x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)])
    if depth < 9 and (w > 40 or h > 40 or (not corners_free and max(w, h) > 12) or (depth < 4 and random.random() < 0.7)):
        if w > h: m = x0 + w * random.uniform(0.35, 0.65); blocks(x0, y0, m, y1, depth + 1); blocks(m, y0, x1, y1, depth + 1)
        else: m = y0 + h * random.uniform(0.35, 0.65); blocks(x0, y0, x1, m, depth + 1); blocks(x0, m, x1, y1, depth + 1)
        return
    g = random.uniform(1.6, 3.2); j = lambda: random.uniform(-1.5, 1.5)
    pts = [(x0 + g + j(), y0 + g + j()), (x1 - g + j(), y0 + g + j()), (x1 - g + j(), y1 - g + j()), (x0 + g + j(), y1 - g + j())]
    if not corners_free: return
    if w < 7 or h < 7: return
    kind = random.random()
    if y0 < 150 and x1 < 110:   # Vatican gardens, upper left: parterres and trees
        c.poly(pts, outline=K, w=0.6)
        for _ in range(int(w * h / 14)):
            x, y = random.uniform(x0 + g + 2, x1 - g - 2), random.uniform(y0 + g + 2, y1 - g - 2)
            c.circle(x, y, random.uniform(1.0, 2.2), fill=G); c.circle(x + 0.5, y - 0.5, 0.5, fill=K)
        return
    hatch_poly(pts, step=random.choice([1.8, 2.2, 2.6]), ang=random.choice([0.7, 0.9, -0.7]))
    if kind < 0.55 and w > 16 and h > 16:   # courtyard
        cx0, cy0, cx1, cy1 = x0 + w * .3, y0 + h * .3, x1 - w * .3, y1 - h * .3
        c.rect(cx0, cy0, cx1, cy1, fill=W, outline=K, w=0.6)
        if kind < 0.2: c.circle((cx0 + cx1) / 2, (cy0 + cy1) / 2, min(cx1 - cx0, cy1 - cy0) * .22, fill=G if kind < .1 else B)
    elif kind > 0.9:                         # a church: red poché
        c.poly(pts, fill=R, outline=K, w=0.8); c.rect(x0 + w * .3, y0 + h * .22, x1 - w * .3, y1 - h * .22, fill=W)
blocks(8, 8, 392, 592)

# --- Tiber-side street dots (trees along the Borgo) and the passetto wall -------------------
c.line([(392, 262), (330, 268), (290, 300)], K, 2.2)
for i in range(40): c.line([(392 - i * 2.6, 262 + i * 0.25 - 2), (392 - i * 2.6, 262 + i * 0.25 + 2)], K, 0.5) if i < 24 else None

# --- basilica -------------------------------------------------------------------------------
def basilica():
    outer = [(138, 214), (138, 152), (96, 152)]
    outer += [(96 - 14 * math.sin(math.pi * t / 8), 96 + 56 * math.cos(math.pi * t / 8)) for t in range(1, 8)]   # south apse
    outer += [(96, 40 + 0), (140, 40)]
    outer += [(200 - 60 * math.cos(math.pi * t / 10), 40 - 22 * math.sin(math.pi * t / 10)) for t in range(0, 11)]  # west apse
    outer += [(304, 40)]
    outer += [(304 + 14 * math.sin(math.pi * t / 8), 96 - 56 * math.cos(math.pi * t / 8)) for t in range(1, 8)]
    outer += [(304, 152), (262, 152), (262, 214)]
    c.poly(outer, fill=R, outline=K, w=1.2)
    # interior void: nave, crossing, transepts
    c.rect(180, 120, 220, 206, fill=W); c.rect(150, 158, 250, 200, fill=W)
    c.rect(112, 76, 288, 116, fill=W); c.rect(180, 30, 220, 150, fill=W)
    c.ellipse(200, 34, 34, 12, fill=W); c.ellipse(108, 96, 9, 26, fill=W); c.ellipse(292, 96, 9, 26, fill=W)
    c.circle(200, 96, 34, fill=W)
    for sx in (-1, 1):
        for sy in (-1, 1):   # great piers, chamfered
            px, py = 200 + sx * 27, 96 + sy * 27
            c.poly([(px - 9, py - 4 * sy * sx), (px - 4, py - 9), (px + 9, py - 4), (px + 9, py + 4), (px + 4, py + 9), (px - 9, py + 4)], fill=R, outline=K, w=0.7)
        for y in range(132, 204, 14):   # nave piers and aisle chapels
            c.rect(200 + sx * 20 - 3.5, y, 200 + sx * 20 + 3.5, y + 8, fill=R, outline=K, w=0.5)
            c.circle(200 + sx * 36, y + 4, 5.5, outline=K, w=0.5)
        c.circle(200 + sx * 44, 52, 11, fill=W, outline=K, w=0.6); c.circle(200 + sx * 44, 140, 11, fill=W, outline=K, w=0.6)
    c.circle(200, 96, 30, outline=K, w=1.0); c.circle(200, 96, 26, outline=K, w=0.4)
    for i in range(16):
        a = math.pi * i / 8; c.line([(200 + 8 * math.cos(a), 96 + 8 * math.sin(a)), (200 + 26 * math.cos(a), 96 + 26 * math.sin(a))], K, 0.4)
    c.rect(194, 90, 206, 102, fill=Y, outline=K, w=0.8)                                  # the baldacchino
    for dx in (-6, 6):
        for dy in (-6, 6): c.circle(200 + dx, 96 + dy, 1.8, fill=K)
    for i in range(9): c.line([(200 - 14 + i * 3.5, 120), (200 - 14 + i * 3.5, 206)], K, 0.25) if i in (0, 8) else None
    # portico and steps
    c.rect(138, 200, 262, 204, fill=W, outline=K, w=0.5)
    for i in range(9): c.circle(146 + i * 13.5, 208, 1.7, fill=K)
    for k in range(5): c.line([(142 - k * 1.5, 216 + k * 2.4), (258 + k * 1.5, 216 + k * 2.4)], K, 0.45)
basilica()

# --- piazza floor ----------------------------------------------------------------------------
trap = [(CX - 96, 214), (CX + 96, 214), (CX + 62, 302), (CX - 62, 302)]
c.poly(trap, fill=Y); c.ellipse(CX, CY, A, Bb, fill=Y)
for k in range(1, 15):   # paving rings
    f = k / 15; c.ellipse(CX, CY, A * f, Bb * f, outline=W, w=0.5 if k % 5 else 1.2)
for i in range(8):       # the eight spokes
    a = math.pi * i / 4 + math.pi / 8 * 0
    c.line([(CX + 10 * math.cos(a), CY + 10 * math.sin(a)), (CX + (A - 26) * math.cos(a), CY + (Bb - 26) * math.sin(a))], W, 2.0)
for i in range(16):      # wind-rose stones
    a = math.pi * i / 8 + math.pi / 16; x, y = CX + 46 * math.cos(a), CY + 34 * math.sin(a)
    c.ellipse(x, y, 2.6, 1.9, fill=W, outline=K, w=0.4)
for k in range(1, 9):    # trapezoid paving
    y = 226 + k * 8.5; t = (y - 214) / 88; hw = 96 - 34 * t
    c.line([(CX - hw + 9, y), (CX + hw - 9, y)], W, 0.5)
for i in range(-3, 4): c.line([(CX + i * 22, 226), (CX + i * 15, 300)], W, 0.8)
# cobble stipple
for _ in range(800):
    x, y = random.uniform(40, 360), random.uniform(214, 510)
    if in_oval(x, y, -3) or in_trap(x, y, -3): c.circle(x, y, 0.45, fill=K)

# --- corridors flanking the trapezoid --------------------------------------------------------
for sx in (-1, 1):
    p = [(CX + sx * 96, 214), (CX + sx * 108, 214), (CX + sx * 76, 306), (CX + sx * 63, 302)]
    c.poly(p, fill=R, outline=K, w=1.0)
    for k in range(12):
        t = (k + 0.5) / 12; x = CX + sx * (99 - 34.5 * t); y = 216 + 87 * t
        c.rect(x - 1.6, y - 2.2, x + 1.6, y + 2.2, fill=W, outline=K, w=0.3)

# --- colonnades: four rows, 44 radial files a side ---------------------------------------------
cols = []
for sx in (-1, 1):
    for i in range(44):
        th = math.radians(-66 + 132 * i / 43); 
        if abs(i - 21.5) < 1.2: continue                     # the side passages
        for row in range(4):
            a, b = A + 3 + row * 6.2, Bb + 3 + row * 6.2
            cols.append((CX + sx * a * math.cos(th), CY + b * math.sin(th)))
    for row in (-0.6, 3.6):                                   # stylobate lines
        a, b = A + 3 + row * 6.2, Bb + 3 + row * 6.2
        c.line([(CX + sx * a * math.cos(math.radians(t)), CY + b * math.sin(math.radians(t))) for t in range(-68, 69, 2)], K, 0.6)
for x, y in cols: c.line([(x, y), (x + SH[0] * 5.5, y + SH[1] * 5.5)], B, 1.3)
for x, y in cols: c.circle(x, y, 1.75, fill=K)

# --- fountains, obelisk, people ---------------------------------------------------------------
for sx in (-1, 1):
    fx = CX + sx * 80
    c.circle(fx, CY, 11, fill=W, outline=K, w=0.9); c.circle(fx, CY, 8.6, fill=B); c.circle(fx, CY, 5.2, outline=W, w=0.6)
    c.circle(fx, CY, 2.6, fill=W, outline=K, w=0.5)
    for i in range(8): 
        a = math.pi * i / 4; c.line([(fx + 11 * math.cos(a), CY + 11 * math.sin(a)), (fx + 13.5 * math.cos(a), CY + 13.5 * math.sin(a))], K, 0.6)
c.poly([(CX, CY), (CX + SH[0] * 74 - 2, CY + SH[1] * 74), (CX + SH[0] * 76 + 2, CY + SH[1] * 76)], fill=B)   # gnomon shadow
c.circle(CX, CY, 9, fill=W, outline=K, w=0.8)
for i in range(16):
    a = math.pi * i / 8; c.circle(CX + 9 * math.cos(a), CY + 9 * math.sin(a), 0.9, fill=K)
c.rect(CX - 4, CY - 4, CX + 4, CY + 4, fill=R, outline=K, w=0.8); c.line([(CX - 4, CY - 4), (CX + 4, CY + 4)], K, 0.5); c.line([(CX - 4, CY + 4), (CX + 4, CY - 4)], K, 0.5)
for _ in range(130):
    x, y = random.uniform(50, 350), random.uniform(220, 500)
    if not (in_oval(x, y, -8) or in_trap(x, y, -8)): continue
    if abs(x - CX) < 12 and abs(y - CY) < 12: continue
    c.line([(x, y), (x + SH[0] * 4.5, y + SH[1] * 4.5)], B, 0.8); c.circle(x, y, 1.0, fill=K if random.random() < .8 else R)
# a carriage crossing
c.rect(232, 452, 240, 457, fill=K); c.rect(241, 453, 247, 456, fill=R); c.line([(232, 454), (247 + 6, 454 - 12)], B, 0.8)

# --- cartouche, scale, compass, frame -----------------------------------------------------------
c.rect(74, 528, 326, 584, fill=W, outline=K, w=1.4); c.rect(77.5, 531.5, 322.5, 580.5, outline=K, w=0.5)
c.text(200, 544, "PIAZZA DI S. PIETRO", 15.5, K, "bold", spacing=1.6)
c.text(200, 560, "architettura del Cav. Gio. Lorenzo Bernini  ·  nato il 7 dicembre 1598", 7.6, K, "italic")
for i in range(10): c.rect(140 + i * 12, 569, 152 + i * 12, 572.5, fill=K if i % 2 == 0 else W, outline=K, w=0.4)
c.text(200, 576.6, "PALMI ROMANI  500", 4.6, K, "serif", spacing=0.8)
bee(c, 92, 556, 17, 0); bee(c, 308, 556, 17, 0)
# compass: tramontana (north) lies to the right
qx, qy, qr = 352, 500, 22
c.circle(qx, qy, qr, fill=W, outline=K, w=1.0); c.circle(qx, qy, qr - 3, outline=K, w=0.4)
for i in range(16):
    a = math.pi * i / 8; L = (qr - 4) if i % 4 == 0 else (qr - 9 if i % 2 == 0 else qr - 13)
    tip = (qx + L * math.cos(a), qy + L * math.sin(a)); l = (qx + 3.2 * math.cos(a + 1.57), qy + 3.2 * math.sin(a + 1.57)); r_ = (qx + 3.2 * math.cos(a - 1.57), qy + 3.2 * math.sin(a - 1.57))
    c.poly([tip, l, (qx, qy)], fill=K if i else R); c.poly([tip, r_, (qx, qy)], fill=W, outline=K, w=0.35)
c.text(qx + qr + 0, qy - qr + 1, "T", 8, K, "bold")
c.rect(4, 4, 396, 596, outline=K, w=2.2); c.rect(7.5, 7.5, 392.5, 592.5, outline=K, w=0.5)
c.save()

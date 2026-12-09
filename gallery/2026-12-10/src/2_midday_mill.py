"""Midday: a plate of the Mill — twelve brass wheels in true mesh, four of them figure wheels carrying 0-9."""
import math, random
from common import *
random.seed(1843)
OR = mix(Y, R, 0.42); BR = mix(mix(R, Y, 0.4), K, 0.5); LY = mix(Y, WH, 0.55); ICE = mix(B, WH, 0.7); SHD = mix(B, WH, 0.55)
c = C(WH)
M = 2.6                                                    # module: pitch radius = M*N/2
# (parent, direction from parent, teeth, kind)
TRAIN = [(None, 0, 80, "great"), (0, -1.1, 30, "fig"), (1, -0.5, 40, "fig"), (0, 0.6, 36, "spoke"), (3, 1.3, 50, "fig"),
         (0, 2.2, 44, "holes"), (5, 1.2, 40, "fig"), (0, -2.4, 30, "spoke"), (7, -1.5, 48, "fig"), (2, 1.4, 20, "pinion"),
         (6, 0.2, 24, "pinion"), (8, 0.0, 20, "pinion"), (4, -0.55, 16, "pinion"), (5, 2.9, 18, "pinion"),
         (6, 2.5, 22, "pinion"), (4, 1.95, 20, "pinion"), (3, -0.9, 22, "spoke"), (0, 3.05, 16, "pinion"), (2, -1.9, 18, "pinion")]
G = []
for par, ang, N, kind in TRAIN:
    if par is None: G.append((175, 270, N, 0.02, kind)); continue
    px, py, Np, rp, _ = G[par]; d = M * (N + Np) / 2
    pc, pp = 2 * math.pi / N, 2 * math.pi / Np
    G.append((px + d * math.cos(ang), py + d * math.sin(ang), N, ang + math.pi - pc * (0.5 - (ang - rp) / pp), kind))
def ring(x, y, r, a0, a1, col, w, n=40):
    c.line([(x + r * math.cos(a0 + (a1 - a0) * i / n), y + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], col, w)
def outline(x, y, N, rot, dx=0, dy=0):
    r = M * N / 2; ro, rr = r + M * 0.95, r - M * 1.15; p = 2 * math.pi / N; pts = []
    for k in range(N):
        a = rot + k * p
        for rad, off in ((rr, -0.27), (ro, -0.13), (ro, 0.13), (rr, 0.27)):
            pts.append((x + dx + rad * math.cos(a + off * p), y + dy + rad * math.sin(a + off * p)))
    return pts
# paper: a faint engraver's ruling, then cast shadows
for y in range(0, 600, 4): c.line([(0, y), (400, y)], ICE, 0.35)
for x, y, N, rot, kind in G: c.poly(outline(x, y, N, rot, 3, 4.5), B)
def sector(x, y, r0, r1, a0, a1, col, n=14):
    pts = [(x + r1 * math.cos(a0 + (a1 - a0) * i / n), y + r1 * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    pts += [(x + r0 * math.cos(a1 - (a1 - a0) * i / n), y + r0 * math.sin(a1 - (a1 - a0) * i / n)) for i in range(n + 1)]
    c.poly(pts, col, K, 0.6)
    c.line(pts[:n + 1], BR, 1.6)                           # depth of the casting on the lit side
def hub(x, y, r):
    c.circ(x, y, r, OR, K, 0.7); c.circ(x - r * 0.08, y - r * 0.08, r * 0.78, Y); ring(x, y, r * 0.78, 2.6, 4.6, LY, 1.0)
    h = r * 0.34
    c.poly([(x + h * math.cos(k * math.pi / 3), y + h * math.sin(k * math.pi / 3)) for k in range(6)], K)
    c.circ(x, y, h * 0.45, SHD)
for x, y, N, rot, kind in sorted(G, key=lambda g: -g[2]):
    r = M * N / 2; rr = r - M * 1.15
    c.poly(outline(x, y, N, rot), Y, K, 0.7)
    c.circ(x, y, rr - 0.8, Y, BR, 0.6)
    ring(x, y, rr - 2.4, 2.5, 4.9, LY, 1.3); ring(x, y, rr - 2.4, -0.6, 1.7, OR, 1.3)
    for k in range(N):                                     # a scribed line on each tooth
        a = rot + k * 2 * math.pi / N
        c.line([(x + (rr + 0.6) * math.cos(a), y + (rr + 0.6) * math.sin(a)), (x + (r + M * 0.6) * math.cos(a), y + (r + M * 0.6) * math.sin(a))], BR, 0.4)
    if kind == "great":
        for k in range(8): sector(x, y, r * 0.36, r * 0.74, rot + k * math.pi / 4 + 0.1, rot + (k + 1) * math.pi / 4 - 0.1, WH)
        for k in range(100):
            a = k * 2 * math.pi / 100; L = 5 if k % 10 == 0 else 2.6
            c.line([(x + (r * 0.92 - L) * math.cos(a), y + (r * 0.92 - L) * math.sin(a)), (x + r * 0.92 * math.cos(a), y + r * 0.92 * math.sin(a))], K, 0.7 if k % 10 == 0 else 0.4)
        ring(x, y, r * 0.92, 0, 2 * math.pi, K, 0.5, 90); ring(x, y, r * 0.78, 0, 2 * math.pi, BR, 0.6, 90)
        hub(x, y, r * 0.3)
        for k in range(8): c.circ(x + r * 0.22 * math.cos(k * math.pi / 4 + 0.4), y + r * 0.22 * math.sin(k * math.pi / 4 + 0.4), 1.6, K)
    elif kind == "fig":                                     # enamel band with the ten figures
        c.circ(x, y, r * 0.84, WH, K, 0.7); c.circ(x, y, r * 0.5, Y, K, 0.7)
        for k in range(10):
            a = rot + k * math.pi / 5
            c.text(x + r * 0.67 * math.cos(a), y + r * 0.67 * math.sin(a), str(k), max(9.5, r * 0.2), K, font="DejaVuSerif-Bold.ttf")
            c.line([(x + r * 0.5 * math.cos(a + math.pi / 10), y + r * 0.5 * math.sin(a + math.pi / 10)), (x + r * 0.84 * math.cos(a + math.pi / 10), y + r * 0.84 * math.sin(a + math.pi / 10))], K, 0.45)
        for k in range(5): c.circ(x + r * 0.36 * math.cos(rot + k * 1.2566), y + r * 0.36 * math.sin(rot + k * 1.2566), r * 0.075, WH, K, 0.6)
        hub(x, y, r * 0.2)
    elif kind == "spoke":
        for k in range(5): sector(x, y, r * 0.34, r * 0.76, rot + k * 1.2566 + 0.16, rot + (k + 1) * 1.2566 - 0.16, WH)
        hub(x, y, r * 0.27)
    elif kind == "holes":
        for k in range(9):
            a = rot + k * 2 * math.pi / 9
            c.circ(x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a), r * 0.15, WH, K, 0.6); ring(x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a), r * 0.13, 2.6, 5.0, BR, 1.2, 12)
        ring(x, y, r * 0.84, 0, 2 * math.pi, BR, 0.6, 60); hub(x, y, r * 0.3)
    else:
        ring(x, y, r * 0.62, 0, 2 * math.pi, BR, 0.6, 30); hub(x, y, r * 0.42)
# red index pointers at the figure wheels, reading the top figure
for x, y, N, rot, kind in G:
    if kind == "fig":
        r = M * N / 2
        c.poly([(x, y - r * 0.86), (x - 4, y - r - 9), (x + 4, y - r - 9)], R, K, 0.5)
# the draughtsman's blue: centre lines, pitch circles, tooth counts
for i, (x, y, N, rot, kind) in enumerate(G):
    r = M * N / 2
    for k in range(60):
        if k % 2 == 0: ring(x, y, r, k * math.pi / 30, (k + 1) * math.pi / 30, B, 0.45, 3)
    for a in (0, math.pi / 2):
        for t in range(-10, 10, 2):
            c.line([(x + (r + 14) * t / 10 * math.cos(a), y + (r + 14) * t / 10 * math.sin(a)), (x + (r + 14) * (t + 1.3) / 10 * math.cos(a), y + (r + 14) * (t + 1.3) / 10 * math.sin(a))], B, 0.45)
for (i, dx, dy) in ((0, 96, 96), (3, 58, 2), (5, -52, -66), (9, 34, 30), (10, 4, 42), (7, -40, -44), (11, 0, -37), (12, 30, 4)):
    x, y, N = G[i][0], G[i][1], G[i][2]
    if 12 < x + dx < 388: c.text(x + dx, y + dy, f"{N} T", 10, B, font="DejaVuSerif-Bold.ttf")
c.text(200, 590, "PLAN  OF  THE  MILL", 10.5, B, font="DejaVuSerif-Bold.ttf", spacing=1.5)
card(c, 262, 248, 46, 0.5, WH, K, K, R)                    # the motif card, slipped between two wheels
c.save()

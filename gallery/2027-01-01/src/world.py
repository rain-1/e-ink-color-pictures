"""Geography, light and the draw queue of the cyclorama. Everything is periodic in x (period 2000)."""
import math, random
import numpy as np
from kit import *

TAU = 2 * math.pi
def pd(x, c):
    d = (x - c) % PW
    return min(d, PW - d)
def ry(x): return 345 + 38 * math.sin(TAU * 2 * x / PW + 1.0) + 14 * math.sin(TAU * 5 * x / PW + 2.0)
def rw(x): return 17 + 5 * math.sin(TAU * 3 * x / PW) + 95 * math.exp(-(pd(x, 40) / 150) ** 2) + 30 * math.exp(-(pd(x, 1000) / 70) ** 2)
def seab(x): return 100 + 175 * math.exp(-(pd(x, 30) / 170) ** 2)
def water(x, y, m=0):
    return abs(y - ry(x)) < rw(x) + m or (100 - m < y < seab(x) + m and seab(x) > 112)
def p1(x): return 242 + 8 * math.sin(TAU * 3 * x / PW)
def p2(x): return 468 + 10 * math.sin(TAU * 4 * x / PW + 1)
def p3(x): return 556 + 6 * math.sin(TAU * 2 * x / PW + 2)
def rail(x): return 196 + 5 * math.sin(TAU * 2 * x / PW)
def sc(y): return 0.42 + (y - 100) / 500 * 0.95
LANES = [330, 660, 870, 1180, 1420, 1740]

def _interp(x, stops):
    x = x % PW
    for (x0, v0), (x1, v1) in zip(stops, stops[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0)
            return v0 + (v1 - v0) * t if not isinstance(v0, tuple) else mix(v0, v1, t)
    return stops[-1][1]
NF = [(0, 0.75), (90, 0.25), (170, 0.0), (1380, 0.0), (1560, 0.5), (1650, 1.0), (1940, 1.0), (2000, 0.75)]
def nf(x): return _interp(x, NF)
def night(x): return nf(x) > 0.5
def dusk(x): return max(0.0, min(1.0, (x % PW - 1200) / 300)) if x % PW < 1600 else 0.0
SKY_TOP = [(0, mix(B, K, 0.6)), (140, B), (420, B), (800, mix(B, WH, 0.12)), (1150, B), (1330, mix(B, R, 0.45)), (1470, mix(R, B, 0.25)), (1600, mix(B, K, 0.55)), (1700, K), (1930, K), (2000, mix(B, K, 0.6))]
SKY_HOR = [(0, mix(R, B, 0.45)), (110, mix(Y, R, 0.5)), (230, mix(Y, WH, 0.4)), (420, mix(B, WH, 0.75)), (800, mix(B, WH, 0.8)), (1100, mix(WH, Y, 0.45)), (1300, Y), (1440, mix(Y, R, 0.55)), (1560, mix(R, K, 0.25)), (1680, mix(B, K, 0.6)), (1930, mix(B, K, 0.7)), (2000, mix(R, B, 0.45))]
GROUND = [(0, mix(B, K, 0.55)), (60, mix(WH, B, 0.35)), (170, WH), (360, WH), (470, Y), (770, Y), (880, G), (1210, G), (1330, mix(Y, R, 0.42)), (1500, mix(R, K, 0.3)), (1620, mix(B, K, 0.78)), (1960, mix(B, K, 0.8)), (2000, mix(B, K, 0.55))]
PATH = [(0, NAVY), (120, BUFF), (360, BUFF), (470, WH), (770, WH), (880, BUFF), (1210, BUFF), (1330, mix(Y, WH, 0.3)), (1500, mix(Y, R, 0.3)), (1620, mix(B, K, 0.5)), (2000, NAVY)]
WATER = [(0, mix(B, K, 0.45)), (120, B), (1380, B), (1520, mix(B, R, 0.2)), (1640, mix(B, K, 0.62)), (2000, mix(B, K, 0.45))]

def base_image():
    a = np.zeros((PH, PW, 3), dtype=np.float32)
    ys = np.arange(PH)
    for x in range(PW):
        top, hor = np.array(_interp(x, SKY_TOP), np.float32), np.array(_interp(x, SKY_HOR), np.float32)
        t = np.clip(ys[:100] / 100.0, 0, 1)[:, None] ** 1.5
        a[:100, x] = top * (1 - t) + hor * t
        col = np.tile(np.array(_interp(x, GROUND), np.float32), (PH - 100, 1))
        yy = ys[100:]
        pc = np.array(_interp(x, PATH), np.float32)
        for p, hw in ((p1(x), 6), (p2(x), 8), (p3(x), 9)):
            col[np.abs(yy - p) < hw * sc(p)] = pc
        for lx in LANES:
            if pd(x, lx) < 5: col[(yy > p1(x)) & (yy < p2(x))] = pc
        wc = np.array(_interp(x, WATER), np.float32)
        m = (np.abs(yy - ry(x)) < rw(x)) | ((yy < seab(x)) & (seab(x) > 112))
        col[m] = wc
        a[100:, x] = col
    im = Image.fromarray(a.astype(np.uint8), "RGB").resize((PW * S, PH * S), Image.BICUBIC)
    return im

# ------------------------------------------------------------------ queue with wrap-around
items, resv = [], []
def add(y, fn, x, *a, **k): items.append((y, len(items), fn, x % PW, a, k))
def reserve(x0, x1, y0, y1): resv.append((x0, x1, y0, y1))
def free(x, y, m=4):
    if water(x, y, m): return False
    x = x % PW
    return not any(x0 <= x <= x1 and y0 <= y <= y1 for x0, x1, y0, y1 in resv)
def flush(cv):
    for y, i, fn, x, a, k in sorted(items, key=lambda t: (t[0], t[1])):
        for off in (0, -PW, PW):
            if -300 < x + off < PW + 300:
                fn(cv, x + off, y, random.Random(i * 7919 + 13), *a, **k)
def wrap(fn, cv, x, *a, **k):
    for off in (0, -PW, PW):
        if -300 < x + off < PW + 300: fn(cv, x + off, *a, **k)

"""Helpers shared by the shore scenes (jetty, cliff, cove)."""
import math
import numpy as np
from PIL import Image, ImageDraw
from kit import *


def new_art(stops, seed=1, wob=26):
    """Art with a vertical sky ramp through `stops` [(y, rgb), ...], gently wobbled."""
    a = Art(WH, crisp=True)
    yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32)
    X, Yv = xx / S, yy / S
    n = fbm(seed, 140 * S, 3, W * S, H * S)
    yw = Yv + (n - .5) * wob
    sky = np.zeros((H * S, W * S, 3), np.float32)
    sky[:] = np.array(stops[-1][1], np.float32)
    for (y0, c0), (y1, c1) in zip(stops[:-1], stops[1:]):
        m = (yw < y1) if y0 <= 0 else ((yw >= y0) & (yw < y1))
        t = np.clip((yw - y0) / (y1 - y0), 0, 1)[..., None]
        sky[m] = (np.array(c0, np.float32) * (1 - t) + np.array(c1, np.float32) * t)[m]
    a.col = Image.fromarray(np.clip(sky, 1, 254).astype(np.uint8))
    a.c = ImageDraw.Draw(a.col)
    return a


def blob(cx, cy, rx, ry, rng, n=16, j=.16):
    pts = []
    for i in range(n):
        th = i * 2 * math.pi / n
        k = 1 + rng.uniform(-j, j)
        pts.append((cx + rx * k * math.cos(th), cy + ry * k * math.sin(th)))
    return pts


def gull(c, x, y, s=1.0, col=K):
    line(c, bez((x - 10 * s, y - 1 * s), (x - 6 * s, y - 7 * s), (x - 2 * s, y - 5 * s), (x, y), 8), col, 1.4)
    line(c, bez((x, y), (x + 2 * s, y - 6 * s), (x + 7 * s, y - 7 * s), (x + 11 * s, y - 1 * s), 8), col, 1.4)


def cloud(c, x, y, s=1.0, n=6):
    for k in range(n):
        ell(c, x + (k - n / 2) * 17 * s, y - (3 if k % 2 else 0) * s - 5 * s * math.sin(math.pi * k / (n - 1)), 17 * s, 8 * s, WH)
    c.rectangle([(x - n * 9 * s) * S, y * S, (x + (n / 2 - .6) * 17 * s) * S, (y + 7 * s) * S], fill=WH)
    for k in range(3):
        line(c, [(x - n * 8.5 * s + k * 12 * s, y + 9 * s + k * 3.5), (x + n * 7.5 * s - k * 16 * s, y + 9 * s + k * 3.5)], K, .9)


def tuft(c, x, y, h, rng, col=K, n=4):
    for k in range(n):
        dx = rng.uniform(-h * .6, h * .6)
        line(c, bez((x + (k - n / 2) * 1.6, y), (x + (k - n / 2) * 1.6, y - h * .5), (x + dx * .6, y - h * .8), (x + dx, y - h * rng.uniform(.7, 1.1)), 5), col, .9)


def flower(c, x, y, r, col, rng, stem=8):
    line(c, [(x, y), (x + rng.uniform(-2, 2), y + stem)], K, .9)
    disc(c, x, y, r + .9, K)
    disc(c, x, y, r, col)
    if r > 2.2:
        disc(c, x, y, r * .35, K if col != K else WH)


def pebbles(c, rng, x0, y0, x1, y1, n, cols, rmin=2.0, rmax=5.5, inside=None):
    for i in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if inside is not None and not inside(x, y):
            continue
        r = rng.uniform(rmin, rmax) * (.6 + .6 * (y - y0) / max(1, y1 - y0))
        ell(c, x, y, r * 1.3, r * .8, cols[int(rng.integers(len(cols)))], K, .9)


def boulder(c, cx, cy, rx, ry, rng, col, shade, weed=None):
    pts = blob(cx, cy, rx, ry, rng, 14, .14)
    pts = [(x, min(y, cy + ry * .55)) for x, y in pts]
    poly(c, pts, col)
    sh = [(x, y) for x, y in pts if x > cx - rx * .1]
    sh = [(cx - rx * .1, cy - ry * .2)] + sh + [(cx - rx * .2, cy + ry * .55)]
    poly(c, sh, shade)
    poly(c, pts, None, K, 1.3) if False else line(c, pts + [pts[0]], K, 1.3)
    for k in range(int(rx / 6)):
        x = cx + rng.uniform(-rx * .7, rx * .7); y = cy + rng.uniform(-ry * .5, ry * .35)
        line(c, [(x, y), (x + rng.uniform(4, 10), y + rng.uniform(-2, 3))], K, .9)
    if weed is not None:
        for k in range(int(rx / 5)):
            x = cx + rng.uniform(-rx * .8, rx * .8); y0 = cy + rng.uniform(-ry * .7, -ry * .1)
            pp = [(x + 2.5 * math.sin(t * 1.3 + k), y0 + t * 3.2) for t in range(int(rng.uniform(4, 9)))]
            line(c, pp, K, 3.0); line(c, pp, weed, 1.6)


def strata(c, rng, x0, x1, y0, y1, seed, step=14, col=K, mask=None):
    """Wavy rock-layer lines; mask(x,y)->bool keeps them on the cliff."""
    n = fbm(seed, 60, 3, W, H)
    y = y0
    while y < y1:
        run = []
        for x in range(int(x0), int(x1), 4):
            yy = y + 14 * (n[int(min(H - 1, max(0, y))), min(W - 1, max(0, x))] - .5) + 3 * math.sin(x / 23 + y)
            ok = (mask is None or mask(x, yy)) and rng.random() > .06
            if ok:
                run.append((x, yy))
            else:
                if len(run) > 2: line(c, run, col, .9)
                run = []
        if len(run) > 2: line(c, run, col, .9)
        y += step * rng.uniform(.7, 1.4)


def sea_lines(c, rng, n, x0, x1, y0, y1, col=WH, inside=None, wmin=6, wmax=26):
    for i in range(n):
        y = y0 + (y1 - y0) * rng.random() ** 1.3
        f = (y - y0) / max(1, (y1 - y0))
        x = rng.uniform(x0, x1); L_ = rng.uniform(wmin, wmax) * (.4 + f)
        if inside is not None and not (inside(x, y) and inside(x + L_, y)):
            continue
        line(c, [(x, y), (x + L_ * .5, y - 1.2 * (0.3 + f)), (x + L_, y)], col, .9 + .5 * f)

"""Shared helpers for 2026-12-06.

The idea: draw freely in SVG with *any* colour (gradients welcome), then let
`mixdither` turn every pixel into the best two-ink mix of the six panel colours,
screened with an 8x8 Bayer matrix. Pure palette colours stay perfectly flat; an
orange becomes a yellow/red weave, a navy a blue/black weave. Six inks, many tones.
Use with `render.py ... --dither none`.
"""
import io, os, itertools
import numpy as np
from PIL import Image
import cairosvg

W, H = 400, 600
K, WH, R, Y, B, G = "#000000", "#ffffff", "#e01b24", "#f5d400", "#123db0", "#1e9b3c"
PAL = np.array([(0, 0, 0), (255, 255, 255), (0xE0, 0x1B, 0x24), (0xF5, 0xD4, 0),
                (0x12, 0x3D, 0xB0), (0x1E, 0x9B, 0x3C)], dtype=np.float32)


def mix(a, b, t):
    """Hex colour t of the way from a to b — dithers to exactly those two inks."""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(pa, pb))


def bayer(n):
    m = np.array([[0]])
    while m.shape[0] < n:
        m = np.block([[4 * m, 4 * m + 2], [4 * m + 3, 4 * m + 1]])
    return (m + 0.5) / (n * n)


def mixdither(img, snap=0.07):
    a = np.asarray(img.convert("RGB"), dtype=np.float32)
    h, w, _ = a.shape
    px = a.reshape(-1, 3)
    best = np.full(len(px), 1e12, dtype=np.float32)
    bi = np.zeros(len(px), int); bj = np.zeros(len(px), int); bt = np.zeros(len(px), np.float32)
    for i, j in itertools.combinations(range(6), 2):
        d = PAL[j] - PAL[i]
        t = np.clip(((px - PAL[i]) @ d) / (d @ d), 0, 1)
        e = ((px - (PAL[i] + t[:, None] * d)) ** 2).sum(1)
        m = e < best - 1e-3
        best[m] = e[m]; bi[m] = i; bj[m] = j; bt[m] = t[m]
    bt[bt < snap] = 0; bt[bt > 1 - snap] = 1
    th = np.tile(bayer(8), (h // 8 + 1, w // 8 + 1))[:h, :w].reshape(-1)
    idx = np.where(bt > th, bj, bi)
    return Image.fromarray(PAL[idx].reshape(h, w, 3).astype(np.uint8))


def rasterize(svg_body, defs="", scale=2):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>{svg_body}</svg>')
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=W * scale, output_height=H * scale)
    return Image.open(io.BytesIO(png)).convert("RGB").resize((W, H), Image.BOX)


def finish(svg_body, defs=""):
    out = mixdither(rasterize(svg_body, defs))
    out.save(os.environ.get("OUT_RAW", "out_raw.png"))
    return out


def pts(p):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)

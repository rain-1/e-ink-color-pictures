"""ink.py — a tiny print shop for the six-colour panel.

Draw an SVG with "inks". An ink is either a pure panel colour or a screened mix of
two of them (orange = red+yellow, navy = blue+black, pink = white+red ...).  finish()
rasterises the SVG at 3x, snaps every pixel to its nearest ink, votes each 3x3 block
down to one ink, then lays each mixed ink down as a screen (Bayer, lines, dots) of its
two pure colours.  Output is palette-clean: render with `--dither none`.
"""
import io, math, os, random
import numpy as np
import cairosvg
from PIL import Image

W, H = 400, 600
PAL = dict(K=(0, 0, 0), W=(255, 255, 255), R=(0xE0, 0x1B, 0x24),
           Y=(0xF5, 0xD4, 0x00), B=(0x12, 0x3D, 0xB0), G=(0x1E, 0x9B, 0x3C))
_keys, _lookup, _used = [], {}, set()
LINE_WEIGHT = {"K": 1.8}          # pure inks that should win the 3x3 vote (thin lines)


def ink(a, b=None, t=0.0, screen="bayer"):
    """Return an SVG colour string for a pure ink ('K') or a mix ('R','Y',0.5)."""
    if b is None or t <= 0:
        b, t = a, 0.0
    if t >= 1:
        a, t = b, 0.0
    k = (a, b, round(t, 3), screen if t else "")
    if k in _lookup:
        return _lookup[k]
    ca, cb = np.array(PAL[a], float), np.array(PAL[b], float)
    rgb = [int(v) for v in np.round(ca * (1 - t) + cb * t)]
    while tuple(rgb) in _used:
        rgb[1] = rgb[1] + 1 if rgb[1] < 255 else rgb[1] - 1
    _used.add(tuple(rgb))
    s = "#%02x%02x%02x" % tuple(rgb)
    _keys.append((rgb, a, b, t, screen))
    _lookup[k] = s
    return s


def ramp(a, b, n, t0=0.0, t1=1.0, screen="bayer"):
    return [ink(a, b, t0 + (t1 - t0) * i / max(1, n - 1), screen) for i in range(n)]


# ---- svg helpers -----------------------------------------------------------
def _st(f=None, s=None, w=1.0, extra=""):
    o = f' fill="{f or "none"}"'
    if s:
        o += f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
    return o + (" " + extra if extra else "")

def rect(x, y, w, h, f=None, s=None, sw=1.0, rx=0, extra=""):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}"{_st(f, s, sw, extra)}/>'

def circ(cx, cy, r, f=None, s=None, sw=1.0, extra=""):
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"{_st(f, s, sw, extra)}/>'

def ell(cx, cy, rx, ry, f=None, s=None, sw=1.0, rot=0, extra=""):
    tr = f'transform="rotate({rot:.1f} {cx:.2f} {cy:.2f})"' if rot else ""
    return f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}"{_st(f, s, sw, extra)} {tr}/>'

def line(x1, y1, x2, y2, s, w=1.0, extra=""):
    return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}"{_st(None, s, w, extra)}/>'

def poly(pts, f=None, s=None, sw=1.0, close=True, extra=""):
    p = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return f'<{"polygon" if close else "polyline"} points="{p}"{_st(f, s, sw, extra)}/>'

def path(d, f=None, s=None, sw=1.0, extra=""):
    return f'<path d="{d}"{_st(f, s, sw, extra)}/>'

def text(x, y, txt, size=12, f="#000", font="DejaVu Serif", anchor="middle", sp=0, weight="normal", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{f}" '
            f'text-anchor="{anchor}" letter-spacing="{sp}" font-weight="{weight}" {extra}>{txt}</text>')

def group(body, tr="", extra=""):
    return f'<g transform="{tr}" {extra}>{body}</g>'

def clip(cid, shape):
    return f'<clipPath id="{cid}">{shape}</clipPath>'


# ---- screens ---------------------------------------------------------------
def _bayer(n):
    m = np.array([[0]])
    while m.shape[0] < n:
        m = np.block([[4 * m, 4 * m + 2], [4 * m + 3, 4 * m + 1]])
    return (m + 0.5) / m.size

def _thresholds():
    yy, xx = np.mgrid[0:H, 0:W]
    b8 = _bayer(8)
    dot = np.array([[13, 9, 5, 12], [6, 1, 0, 8], [10, 2, 3, 4], [14, 7, 11, 15]])
    dot = np.block([[dot, 15 - dot], [15 - dot, dot]])
    return {
        "bayer": b8[yy % 8, xx % 8],
        "diag": ((xx + yy) % 4 + 0.5) / 4,
        "gaid": ((xx - yy) % 4 + 0.5) / 4,
        "hl": (yy % 4 + 0.5) / 4,
        "hl3": (yy % 3 + 0.5) / 3,
        "vl": (xx % 4 + 0.5) / 4,
        "dot": (dot[yy % 8, xx % 8] + 0.5) / 16,
    }


def finish(body, defs="", out=None, bg=None):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>'
           f'{rect(0, 0, W, H, bg or ink("W"))}{body}</svg>')
    S = 3
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=W * S, output_height=H * S)
    a = np.asarray(Image.open(io.BytesIO(png)).convert("RGB"), dtype=np.int32)
    keys = np.array([k[0] for k in _keys], dtype=np.int32)
    idx = np.zeros(a.shape[:2], dtype=np.int16)
    for y0 in range(0, a.shape[0], 60):
        blk = a[y0:y0 + 60]
        d = ((blk[:, :, None, :] - keys[None, None]) ** 2).sum(-1)
        idx[y0:y0 + 60] = d.argmin(-1)
    best = np.full((H, W), -1.0); win = np.zeros((H, W), dtype=np.int16)
    for i, (_, ka, kb, kt, _s) in enumerate(_keys):
        cnt = (idx == i).reshape(H, S, W, S).sum((1, 3)).astype(float)
        if kt == 0:
            cnt *= LINE_WEIGHT.get(ka, 1.0)
        m = cnt > best
        best[m] = cnt[m]; win[m] = i
    thr = _thresholds()
    outimg = np.zeros((H, W, 3), dtype=np.uint8)
    for i, (_, ka, kb, kt, sc) in enumerate(_keys):
        m = win == i
        if not m.any():
            continue
        useb = (kt > thr[sc]) if kt else np.zeros((H, W), bool)
        outimg[m & ~useb] = PAL[ka]
        outimg[m & useb] = PAL[kb]
    out = out or os.environ.get("OUT_RAW", "out.png")
    Image.fromarray(outimg).save(out)
    if os.environ.get("KEEP_SVG"):
        open(os.environ["KEEP_SVG"], "w").write(svg)
    return out

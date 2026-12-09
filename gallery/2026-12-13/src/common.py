"""Shared helpers. Work in 400x600 units; draw at 3x; render.py downsamples + dithers."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S = 3
W, H = 400 * S, 600 * S
K = (0, 0, 0); WH = (255, 255, 255); R = (0xE0, 0x1B, 0x24)
Y = (0xF5, 0xD4, 0x00); B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)

def mix(a, b, t):
    return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3))

def vgrad(stops):
    """stops: [(y in 0..1, colour)] -> full-canvas vertical gradient image."""
    ys = np.linspace(0, 1, H)
    out = np.zeros((H, 3), dtype=np.float32)
    for c in range(3):
        out[:, c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])
    return Image.fromarray(np.repeat(out[:, None, :], W, 1).astype(np.uint8), "RGB")

class C:
    def __init__(s, bg):
        s.im = bg if isinstance(bg, Image.Image) else Image.new("RGB", (W, H), bg)
        s.d = ImageDraw.Draw(s.im)
    def line(s, pts, col, w=1.0):
        s.d.line([(x * S, y * S) for x, y in pts], fill=col, width=max(1, round(w * S)), joint="curve")
    def poly(s, pts, col, outline=None, ow=0.5):
        p = [(x * S, y * S) for x, y in pts]
        s.d.polygon(p, fill=col)
        if outline: s.d.line(p + [p[0]], fill=outline, width=max(1, round(ow * S)))
    def circ(s, x, y, r, col, outline=None, ow=0.5):
        s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=col,
                    outline=outline, width=max(1, round(ow * S)) if outline else 0)
    def ell(s, x, y, rx, ry, ang, col, outline=None, ow=0.5, n=28):
        ca, sa = math.cos(ang), math.sin(ang)
        pts = []
        for i in range(n):
            t = 2 * math.pi * i / n
            px, py = rx * math.cos(t), ry * math.sin(t)
            pts.append((x + px * ca - py * sa, y + px * sa + py * ca))
        s.poly(pts, col, outline, ow)
    def taper(s, pts, w0, w1, col):
        """tapered stroke along pts"""
        n = len(pts)
        for i in range(n - 1):
            w = w0 + (w1 - w0) * i / max(1, n - 2)
            s.line([pts[i], pts[i + 1]], col, w)
            s.circ(pts[i + 1][0], pts[i + 1][1], w / 2, col)
    def text(s, x, y, t, size, col, font="DejaVuSerif.ttf", anchor="mm", spacing=0):
        f = ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{font}", int(size * S))
        if spacing:
            widths = [s.d.textlength(ch, font=f) + spacing * S for ch in t]
            x0 = x * S - sum(widths) / 2
            for ch, wd in zip(t, widths):
                s.d.text((x0, y * S), ch, font=f, fill=col, anchor="lm"); x0 += wd
        else:
            s.d.text((x * S, y * S), t, font=f, fill=col, anchor=anchor)
    def rect(s, x0, y0, x1, y1, col, outline=None, ow=0.5):
        x0, x1 = min(x0, x1), max(x0, x1); y0, y1 = min(y0, y1), max(y0, y1)
        s.d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=col, outline=outline,
                      width=max(1, round(ow * S)) if outline else 0)
    def arc(s, x, y, r, a0, a1, col, w=1.0, ry=None, n=40):
        ry = r if ry is None else ry
        s.line([(x + r * math.cos(a0 + (a1 - a0) * i / n), y + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], col, w)
    def dash(s, pts, col, w=1.0, on=4.0, off=3.0):
        """dashed polyline"""
        acc = 0.0; draw = True
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0); p = 0.0
            while p < L:
                step = min((on if draw else off) - acc, L - p)
                if draw:
                    s.line([(x0 + (x1 - x0) * p / L, y0 + (y1 - y0) * p / L), (x0 + (x1 - x0) * (p + step) / L, y0 + (y1 - y0) * (p + step) / L)], col, w)
                p += step; acc += step
                if acc >= (on if draw else off) - 1e-6: acc = 0.0; draw = not draw
    def glow(s, x, y, r, col, k=1.0, p=2.0):
        """soft radial light pasted over what is there"""
        n = int(2 * r * S); yy, xx = np.mgrid[0:n, 0:n]
        d = np.hypot(xx - n / 2, yy - n / 2) / (n / 2)
        m = (np.clip(1 - d, 0, 1) ** p * 255 * k).clip(0, 255).astype(np.uint8)
        s.im.paste(Image.new("RGB", (n, n), col), (int((x - r) * S), int((y - r) * S)), Image.fromarray(m, "L"))
    def rtext(s, x, y, t, size, col, deg, font="DejaVuSerif.ttf"):
        """text rotated by deg (counter-clockwise), centred on x, y"""
        f = ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{font}", int(size * S))
        wd = int(s.d.textlength(t, font=f)) + 8; ht = int(size * S * 1.6)
        m = Image.new("L", (wd, ht), 0); ImageDraw.Draw(m).text((wd / 2, ht / 2), t, font=f, fill=255, anchor="mm")
        m = m.rotate(deg, expand=True, resample=Image.BICUBIC)
        s.im.paste(Image.new("RGB", m.size, col), (int(x * S - m.size[0] / 2), int(y * S - m.size[1] / 2)), m)
    def lantern(s, x, y, h, frame=K, k=1.0):
        """the day's motif: a small hand lantern with one candle in it"""
        w = h * 0.5
        s.glow(x, y - h * 0.45, h * 2.2, Y, 0.55 * k)
        s.rect(x - w / 2, y - h * 0.78, x + w / 2, y, mix(Y, WH, 0.35), frame, max(0.6, h * 0.06))
        s.line([(x, y - h * 0.78), (x, y)], frame, max(0.5, h * 0.04))
        s.poly([(x - w * 0.62, y - h * 0.78), (x, y - h * 1.0), (x + w * 0.62, y - h * 0.78)], frame)
        s.rect(x - w * 0.62, y, x + w * 0.62, y + h * 0.07, frame)
        s.arc(x, y - h * 1.0, w * 0.34, math.pi, 2 * math.pi, frame, max(0.5, h * 0.04))
        s.rect(x - h * 0.05, y - h * 0.3, x + h * 0.05, y - h * 0.04, WH)
        s.ell(x, y - h * 0.44, h * 0.07, h * 0.15, 0, mix(Y, R, 0.45))
    def save(s):
        s.im.save(os.environ.get("OUT_RAW", "out.png"))

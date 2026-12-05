"""Shared helpers for the 2026-12-05 pieces (Monet centenary)."""
import math, os
import numpy as np
from PIL import Image, ImageDraw

W, H = 400, 600
K = (0, 0, 0); WH = (255, 255, 255); R = (224, 27, 36)
Y = (245, 212, 0); B = (18, 61, 176); G = (30, 155, 60)
PAL = np.array([K, WH, R, Y, B, G], dtype=np.float32)

_B2 = np.array([[0, 2], [3, 1]])
_B4 = np.block([[4 * _B2, 4 * _B2 + 2], [4 * _B2 + 3, 4 * _B2 + 1]])
_B8 = np.block([[4 * _B4, 4 * _B4 + 2], [4 * _B4 + 3, 4 * _B4 + 1]])


def bayer(h=H, w=W):
    return (np.tile(_B8, (h // 8 + 1, w // 8 + 1))[:h, :w] + 0.5) / 64.0


def snap(a, pal=PAL):
    a = np.asarray(a, dtype=np.float32)
    d = ((a[:, :, None, :] - pal[None, None, :, :]) ** 2).sum(-1)
    return pal[d.argmin(-1)].astype(np.uint8)


def box(a, s):
    h, w = a.shape[0] // s, a.shape[1] // s
    return a.reshape(h, s, w, s, *a.shape[2:]).mean(axis=(1, 3))


def smooth_noise(rng, h, w, sx, sy):
    small = rng.random((h // sy + 3, w // sx + 3)).astype(np.float32)
    im = Image.fromarray(small, "F").resize((w + 2 * sx, h + 2 * sy), Image.BICUBIC)
    return np.clip(np.asarray(im)[sy:sy + h, sx:sx + w], 0, 1)


class Layer:
    """Draw at 3x in 1x coordinates; composite onto a palette array with hard edges."""
    def __init__(self, s=3, bg=None):
        self.s = s
        self.im = Image.new("RGBA", (W * s, H * s), (bg + (255,)) if bg else (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def _p(self, pts):
        return [(x * self.s, y * self.s) for x, y in pts]

    def line(self, pts, fill, w=1.0):
        self.d.line(self._p(pts), fill=fill + (255,), width=max(1, round(w * self.s)), joint="curve")

    def poly(self, pts, fill):
        self.d.polygon(self._p(pts), fill=fill + (255,))

    def ell(self, cx, cy, rx, ry, fill):
        s = self.s
        self.d.ellipse([(cx - rx) * s, (cy - ry) * s, (cx + rx) * s, (cy + ry) * s], fill=fill + (255,))

    def ring(self, cx, cy, rx, ry, fill, w=1.0):
        s = self.s
        self.d.ellipse([(cx - rx) * s, (cy - ry) * s, (cx + rx) * s, (cy + ry) * s],
                       outline=fill + (255,), width=max(1, round(w * s)))

    def rect(self, x0, y0, x1, y1, fill):
        s = self.s
        self.d.rectangle([x0 * s, y0 * s, x1 * s, y1 * s], fill=fill + (255,))

    def leaf(self, cx, cy, ln, wd, ang, fill):
        pts = []
        for i in range(9):
            t = i / 8
            pts.append((t * ln, math.sin(t * math.pi) * wd / 2))
        for i in range(8, -1, -1):
            t = i / 8
            pts.append((t * ln, -math.sin(t * math.pi) * wd / 2))
        c, sn = math.cos(ang), math.sin(ang)
        self.poly([(cx + x * c - y * sn, cy + x * sn + y * c) for x, y in pts], fill)

    def blade(self, pts, w0, fill):
        """Tapered ribbon along a polyline: width w0 at the start, 0 at the tip."""
        n = len(pts); left = []; right = []
        for i, (x, y) in enumerate(pts):
            x2, y2 = pts[min(i + 1, n - 1)]; x1, y1 = pts[max(i - 1, 0)]
            dx, dy = x2 - x1, y2 - y1; l = math.hypot(dx, dy) or 1
            w = w0 * (1 - i / (n - 1)) / 2
            left.append((x - dy / l * w, y + dx / l * w)); right.append((x + dy / l * w, y - dx / l * w))
        self.poly(left + right[::-1], fill)

    def arr(self):
        a = np.asarray(self.im, dtype=np.float32)
        al = a[:, :, 3:4] / 255.0
        rgb = box(a[:, :, :3] * al, self.s); al = box(al, self.s)
        rgb = rgb / np.maximum(al, 1e-6)
        return snap(rgb), al[:, :, 0] > 0.5

    def onto(self, base):
        rgb, m = self.arr()
        out = base.copy(); out[m] = rgb[m]
        return out


def save(a):
    Image.fromarray(np.asarray(a, dtype=np.uint8), "RGB").save(os.environ.get("OUT_RAW", "out.png"))

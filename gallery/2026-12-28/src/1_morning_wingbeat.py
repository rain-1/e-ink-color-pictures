"""Morning: one wingbeat of a crane in twelve frames, on three strips of film, while the sun comes up."""
import math, random
from common import *
random.seed(1895)
ICE = mix(B, WH, 0.55); DB = mix(B, K, 0.55); PINK = mix(R, WH, 0.55); OR = mix(Y, R, 0.4)
c = C(K)
CW, RH, TOP = 400 / 3, 117, 4
FW, FH = 112, 106

def crane(cx, cy, ph, sc=1.0, skel=False, col=WH):
    """side-on crane flying right; ph = phase of the beat"""
    P = lambda u, v: (cx + u * sc, cy + v * sc)
    t1 = 0.95 * math.sin(ph); t2 = t1 + 0.75 * math.sin(ph - 1.1)       # inner wing, lagging outer wing
    def wing(near):
        k = 1 if near else -1
        sx, sy = 4, -3
        ex, ey = sx - k * 7 * math.cos(t1), sy - 19 * math.sin(t1) + k * 8 * math.cos(t1)
        tx, ty = ex - k * 9 * math.cos(t2) - 4, ey - 23 * math.sin(t2) + k * 9 * math.cos(t2)
        return (sx, sy), (ex, ey), (tx, ty)
    if skel:
        for near in (False, True):
            s_, e_, t_ = wing(near)
            c.line([P(*s_), P(*e_), P(*t_)], col if near else ICE, 0.7)
            c.circ(*P(*e_), 0.9, col)
        c.line([P(-36, 3), P(-12, 1), P(12, -1), P(36, -5), P(46, -4)], col, 0.8)
        c.circ(*P(36, -5), 1.3, R)
        return P(*wing(True)[2])
    def draw_wing(near):
        s_, e_, t_ = wing(near)
        fill = WH if near else mix(K, WH, .72)
        ch = [(-20, 3), (-19, 3), (-6, 2)]
        lead = [s_, e_, t_]; trail = [(p[0] + d[0], p[1] + d[1]) for p, d in zip(lead, ch)]
        c.poly([P(*p) for p in lead + trail[::-1]], fill, K, 0.5)
        mid = [((a[0] * .55 + b[0] * .45), (a[1] * .55 + b[1] * .45)) for a, b in zip(lead, trail)]
        c.poly([P(*p) for p in mid + trail[::-1]], K if near else DB)                 # black flight feathers
        for i in range(9):                                                              # feather lines
            f = i / 8
            a = (e_[0] + (t_[0] - e_[0]) * f, e_[1] + (t_[1] - e_[1]) * f)
            c.line([P(*a), P(a[0] - 17 + 11 * f, a[1] + 3)], ICE if near else B, 0.4)
            a = (s_[0] + (e_[0] - s_[0]) * f, s_[1] + (e_[1] - s_[1]) * f)
            c.line([P(*a), P(a[0] - 10, a[1] + 1.5)], ICE if near else B, 0.4)
        for i in range(5):                                                              # fingers at the tip
            c.taper([P(*t_), P(t_[0] - 3 - i * 2.4, t_[1] + 1 - (3 - i) * 1.6 * (1 if math.sin(ph) > 0 else -1) * .5)], 1.2, 0.5, K)
    draw_wing(False)
    c.taper([P(-12, 2), P(-28, 3.5), P(-43, 4)], 1.3, 0.8, K)                         # trailing legs
    c.line([P(-43, 4), P(-48, 6)], K, 0.7)
    c.poly([P(-12, -4), P(-24, -1), P(-22, 3), P(-12, 4)], K)                           # bustle
    c.ell(*P(0, 0), 15 * sc, 6 * sc, -0.07, WH, K, 0.5)
    c.taper([P(11, -2), P(22, -3.5), P(30, -4), P(37, -5.5)], 4.2, 2.2, K)
    c.taper([P(11, -2), P(22, -3.5), P(30, -4)], 3.0, 1.2, WH)
    c.circ(*P(37.5, -5.5), 2.6 * sc, WH, K, 0.5); c.circ(*P(37.5, -7.2), 1.5 * sc, R)
    c.poly([P(39.5, -6.6), P(49, -4.6), P(39.5, -4)], Y, K, 0.4); c.circ(*P(38.5, -5.6), 0.5, K)
    draw_wing(True)

def frame(i):
    col, row = i % 3, i // 3
    x0 = col * CW + (CW - FW) / 2; y0 = TOP + row * RH + (RH - FH) / 2
    t = i / 11
    top = mix(DB, B, min(1, t * 1.6)) if t < .62 else mix(B, ICE, (t - .62) / .38)
    bot = mix(mix(B, R, .35), PINK, min(1, t * 2)) if t < .5 else mix(PINK, mix(Y, WH, .45), (t - .5) * 2)
    hz = y0 + FH - 22
    for k in range(60):
        f = k / 59
        c.rect(x0, y0 + (hz - y0) * f, x0 + FW, y0 + (hz - y0) * (f + 1 / 59) + .3, mix(top, bot, f ** 1.6))
    sy = hz + 12 - 38 * t                                                              # the sun climbs frame by frame
    for r, cc in ((13, mix(bot, Y, .5)), (9, Y), (6.5, mix(Y, WH, .5))): c.circ(x0 + 84, sy, r, cc)
    for k in range(40):                                                                # stars go out
        if random.random() > t * 2.2: c.circ(x0 + random.uniform(3, FW - 3), y0 + random.uniform(3, 50), 0.5, WH)
    c.rect(x0, hz, x0 + FW, y0 + FH, DB)                                               # marsh
    for k in range(7):
        yy = hz + 2 + k * 3
        c.line([(x0 + (k * 13 + j * 23 - i * 9) % FW, yy) for j in (0, .5)], mix(bot, WH, .3), 0.6)
    c.rect(x0 + 80, hz, x0 + 88, hz + max(0, 14 - 5 * t) , mix(Y, WH, .3)) if sy < hz + 9 else None
    for k in range(34):                                                                # reeds scroll past
        rx = x0 + ((k * 37 + 17 * (k % 5)) * 1.0 - i * 19) % FW; h = 7 + (k * 7) % 15
        c.taper([(rx, y0 + FH), (rx + (k % 3 - 1) * 2, y0 + FH - h)], 1.0, 0.4, K)
        if k % 3 == 0: c.ell(rx + (k % 3 - 1) * 2, y0 + FH - h - 2, 1.0, 3.2, 0, mix(Y, K, .55))
    for gx in range(1, 4):                                                             # réseau crosses
        for gy in range(1, 3):
            px, py = x0 + gx * FW / 4, y0 + gy * (hz - y0) / 3
            c.line([(px - 2, py), (px + 2, py)], WH, 0.45); c.line([(px, py - 2), (px, py + 2)], WH, 0.45)
    ph = 2 * math.pi * i / 12
    crane(x0 + 57, y0 + 50 - 3.5 * math.cos(ph), ph, 0.95)
    c.rect(x0, y0, x0 + FW, y0 + FH, None, WH, 0.6)
    c.text(x0 + 4, y0 + 8, f"{i + 1:02d}", 9, WH, "DejaVuSans-Bold.ttf", "lm")
    for sx in (col * CW + 5.2, (col + 1) * CW - 5.2):                                    # one round hole a frame, each side
        c.circ(sx, y0 + FH / 2, 2.7, WH); c.circ(sx, y0 + FH / 2, 1.5, mix(B, WH, .7))
for cx in (CW, 2 * CW): c.line([(cx, 0), (cx, 472)], DB, 1.0)
for i in range(12): frame(i)

# Marey's trick: the whole beat laid on one plate
c.rect(0, 474, 400, 600, K); c.line([(0, 474), (400, 474)], WH, 0.8)
for x in range(8, 400, 8):
    c.line([(x, 592), (x, 588 if x % 40 else 582)], ICE, 0.5)
for y in range(492, 580, 22):
    for x in range(10, 400, 6): c.circ(x, y, 0.35, B)
tips = []
for k in range(13):
    ph = 2 * math.pi * k / 12
    tips.append(crane(30 + k * 28.5, 542 - 3 * math.cos(ph), ph, 0.8, True))
c.line(smooth(tips, 6), Y, 0.7)
for p in tips: c.circ(p[0], p[1], 1.4, Y)
c.text(10, 485, "ONE WINGBEAT", 9.5, WH, "DejaVuSans-Bold.ttf", "lm")
c.text(390, 485, "12 FRAMES · 1 SECOND", 9.5, ICE, "DejaVuSans-Bold.ttf", "rm")
c.circ(374, 566, 12, K, WH, 0.7)                                                       # chronometer dial
for k in range(12): c.line([(374 + 9.5 * math.cos(k * .5236), 566 + 9.5 * math.sin(k * .5236)), (374 + 11.5 * math.cos(k * .5236), 566 + 11.5 * math.sin(k * .5236))], WH, 0.5)
c.line([(374, 566), (380, 558)], R, 0.9); c.circ(374, 566, 1.2, WH)
c.moth(133, 474, 10, 0.4, mix(Y, WH, .5), K, R)
c.save()

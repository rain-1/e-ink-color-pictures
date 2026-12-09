"""Evening: a blueprint after the table in Note G — the order of operations by which the Engine reaches a Bernoulli number."""
import math, random
from common import *
random.seed(7)
ICE = mix(B, WH, 0.55); DB = mix(B, K, 0.45)
c = C(B)
for x in range(0, 400, 10): c.line([(x, 0), (x, 600)], DB, 0.4 if x % 50 else 0.8)      # squared paper
for y in range(0, 600, 10): c.line([(0, y), (400, y)], DB, 0.4 if y % 50 else 0.8)
F = "DejaVuSans-Bold.ttf"; FS = "DejaVuSerif-Bold.ttf"
c.text(200, 14, "DIAGRAM  FOR  THE  COMPUTATION", 10, WH, FS, spacing=0.8)
c.text(200, 28, "OF  THE  NUMBERS  OF  BERNOULLI", 10, WH, FS, spacing=0.8)
c.line([(8, 37), (392, 37)], WH, 1.2); c.line([(8, 40), (392, 40)], WH, 0.5)
# (operation, variables acted on, variable receiving) for the 25 steps
OPS = [("×", 2, 3, 4), ("−", 4, 1, 4), ("+", 5, 1, 5), ("÷", 5, 4, 11), ("÷", 11, 2, 11), ("−", 13, 11, 13), ("−", 3, 1, 10),
       ("+", 2, 7, 7), ("÷", 6, 7, 11), ("×", 21, 11, 12), ("+", 12, 13, 13), ("−", 10, 1, 10),
       ("−", 6, 1, 6), ("+", 1, 7, 7), ("÷", 6, 7, 8), ("×", 8, 11, 11), ("−", 6, 1, 6), ("+", 1, 7, 7), ("÷", 6, 7, 9),
       ("×", 9, 11, 11), ("×", 22, 11, 12), ("+", 12, 13, 13), ("−", 10, 1, 10), ("+", 13, 24, 24), ("+", 1, 3, 3)]
VARS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 21, 22, 24]
X0, XN, XOP, XA, XV = 6, 16, 33, 62, 96                      # column positions
Y0, RH = 66, 18.5
VX = lambda v: XV + 10 + VARS.index(v) * 18.2
c.text(XN, 51, "No", 8.5, WH, F); c.text(XOP, 51, "op", 8.5, WH, F); c.text(XA + 6, 51, "on", 8.5, WH, F)
for v in VARS:
    x = VX(v)
    c.circ(x, 51, 7.6, WH if v <= 3 else (Y if v >= 21 else B), WH, 0.8)                # data / working / result
    c.text(x, 51, str(v), 8.5, K if (v <= 3 or v >= 21) else WH, F)
    c.line([(x, 59), (x, Y0 + 25 * RH - 6)], ICE, 0.35)
for i, (op, a, b, r) in enumerate(OPS):
    y = Y0 + i * RH + 6
    if i in (12, 23): c.line([(X0, y - RH / 2), (392, y - RH / 2)], WH, 0.8)
    c.line([(X0, y + RH / 2), (392, y + RH / 2)], ICE, 0.3)
    c.text(XN, y, str(i + 1), 9.5, WH, F)
    c.circ(XOP, y, 7.2, R if op in "×÷" else WH, WH, 0.7); c.text(XOP, y - 0.5, op, 12, WH if op in "×÷" else B, F)
    c.text(XA + 6, y, f"{a}·{b}", 9.5, WH, F)
    xa, xb, xr = VX(a), VX(b), VX(r)
    c.line([(min(xa, xb, xr), y), (max(xa, xb, xr), y)], WH, 0.9)                        # the bar joining the columns in play
    for x in (xa, xb): c.circ(x, y, 3.3, B, WH, 1.0)                                   # read
    c.poly([(xr - 5, y - 4.5), (xr + 5, y - 4.5), (xr, y + 5)], Y, K, 0.5)             # written
# the repeating group 13-23 is bracketed, with its return arrow
ya, yb = Y0 + 12 * RH, Y0 + 23 * RH
c.line([(X0 - 2.5, ya), (X0 - 2.5, yb)], Y, 2.0)
c.poly([(X0 - 5.5, ya + 9), (X0 + 0.5, ya + 9), (X0 - 2.5, ya)], Y)
# foot of the sheet: the first numbers the method gives, as a rising and falling bar chart, and the result
FY = Y0 + 25 * RH + 4
c.line([(8, FY), (392, FY)], WH, 1.2)
BERN = [("B1", "1/6", 1 / 6), ("B3", "−1/30", -1 / 30), ("B5", "1/42", 1 / 42), ("B7", "−1/30", -1 / 30)]
for k, (nm, fr, val) in enumerate(BERN):
    x = 32 + k * 62; base = FY + 30
    h = val * 150
    c.poly([(x - 10, base), (x + 10, base), (x + 10, base - h), (x - 10, base - h)], Y if val > 0 else R, WH, 0.7)
    c.text(x, FY + 46, nm, 9.5, Y, F); c.text(x, FY + 59, fr, 9.5, WH, F)
c.line([(12, FY + 30), (252, FY + 30)], WH, 0.7)
card(c, 328, FY + 34, 112, -0.05, WH, B, K, R)                  # the motif card: what the table becomes
c.line([(8, 596), (392, 596)], WH, 0.5)
c.save()

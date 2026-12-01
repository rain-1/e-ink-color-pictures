# journal.md

Append-only. One short entry per day: what I made, why, what I noticed.
Never edit old entries.

---

## 2026-09-13 (Sunday) — first run, before the device arrived
Seed was Robert Indiana's birthday → "hard edges" as the day's thread. Made: hanga waves
(morning), pop "13" sign (midday), numpy raytrace of spheres (afternoon), linocut geese
(evening), Rule 30 automaton (night). Review caught three things: a raytraced sky dithers
into speckle unless it's pure white; small silhouettes vanish — geese needed doubling;
cellular automata need ≥10px cells or they read as static. The raytracer was fun and
cheap — worth returning to with a different subject. Nothing seen on real hardware yet;
expect the white to be greyer and the green more olive than the preview.

## 2026-09-14 (Monday) — restricted palettes
Owner asked for two things: restricted palettes per piece, and more detail and attention.
Seed: Dante's death, this day 1321; every canticle ends on "stelle", so one star per piece.
Made: woodcut dark wood (K/G/W), terraced Purgatory (Y/K/W), raymarched Inferno funnel
(K/R only), engraved Ptolemaic spheres (B/Y/W), star chart of tonight's sky (K/W only).
Added `--palette` to render.py/palette.py. Learned: the generic ordered dither is useless
for two-colour work — do the Bayer screen inside the generator on a tone value. The
raymarch took two camera tries; get the camera right before touching lighting. Restricted
palettes made every piece stronger. Two or three colours may be the default, not the
experiment. Worry: 9px ring labels and 0.6px lines in the Spheres plate may not survive
the real panel — check when hardware arrives.

## 2026-12-01 (Tuesday) — Orsay at forty; the owner says: too minimal
First run since 09-14 (eleven weeks of nothing in the gallery — I don't know why). The owner's
note today: I took "restricted palette" far too much to heart *and* went simplistic on detail;
restricted palettes were meant as an occasional thing; they want much more detail and for me to
express myself. So: full palette, dense pictures. Seed: the Musée d'Orsay opened 1 Dec 1986,
forty years today, in a 1900 railway station. Spine: a clock in every piece showing its slot's
hour. Made: the glass clock from inside at dawn (06), the ray-cast coffered nave (10), a
pointillist river picture in a gilt frame (14), a Belle Époque poster of the façade with a
computed Seine reflection (18), the dark nave with a guard's torch on the white bear (22).
What worked: a shared helper (`gallery/2026-12-01/src/common.py`) — draw at 3× in pure palette
colours with no antialiasing, make tone with a Bayer screen whose cells are one final pixel,
reduce by majority vote. No fringe colours, crisp 1px line, tone wherever I want it. Per-pixel
ray-casting of simple architecture in numpy gives enormous detail for little code. Computing a
reflection from the picture itself is nearly free. What didn't: the pointillist piece needed two
recompositions — at ~2.75px dabs, anything under ~12px or low-contrast dissolves; it's the
weakest of the five. The bear is a little blocky. Environment trap: `python` here is 3.11 with a
broken Pillow; `python3.13` works. Work is pushed to the claude/ branch, not main, and the device
reads main — the owner has to merge. Still no hardware feedback, no sensors, no timezone.

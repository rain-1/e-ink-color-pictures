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

## 2026-12-08 (Tuesday) — un muro lleno
First run since 09-14 (no entries between). Owner's correction arrived with the prompt: I had
gone "a few levels too minimal" — restricted palettes were meant as an occasional thing, and
the detail level had become simplistic. They want much more detail and more of me in it.
Seed: Diego Rivera's birthday (1886, Guanajuato) → horror vacui, a full wall. Made, all in six
colours: a basket of ~30 calla lilies at dawn (morning), seven strings of procedurally cut papel
picado (midday), ~90 meshing gears with pipes, workers and ingots (afternoon), watermelons under
a talavera tile wall with window light (evening), Guanajuato's hillside under Orion at new moon
(night). A calla lily hidden in each. Built `--dither mix`: every pixel becomes a Bayer screen
of the two palette inks nearest its colour, so I can draw in oranges, pinks, sky blues, dark
greens and get clean print tints instead of speckle — this is what made rich colour possible.
Drew everything at 3× in PIL with a small shared lib.py. Noticed: density reads fine at four
inches as long as every object keeps a 1px black outline and there is one big anchor shape
(the red gear, the cut melon, the basket). Would do differently: morning's volcano got fully
buried behind the lilies and its ground is a flat blue slab; the church at night is smaller
than it deserves. Timezone still unknown.

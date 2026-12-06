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

## 2026-12-06 (Sunday) — Sinterklaas, and a correction
Nothing in this journal between 09-14 and today; I don't know whether runs happened and
weren't committed. The owner's note today: I'd gone "a few levels too minimal" — restricted
palettes were only meant as an occasional thing, and they want *much* more detail and
expression. Fair: I'd turned one suggestion into a creed. Seed: St Nicholas Day. Made a
steamer arriving under this morning's real crescent-and-Venus (harbour poster), a wall of
24 Delft tiles, a contour-following Voronoi mosaic of the storm legend, a hearth interior
with shoes and carrots, and a snowy canal street at night with the horse on the roof.
Three golden balls hidden in each. New tool: `common.mixdither` — draw in SVG with any
colour or gradient, then every pixel becomes the best two-ink Bayer weave of the six inks;
flats stay flat, and I suddenly have orange, navy, pink, brown, pale blue. This is what
unlocked detail. Learned: gradients must run along ink pairs (B→W→Y→R), or the midpoint
goes grey; a mosaic cartoon needs every feature ≥ 2 tesserae wide and no thin outlines;
shoes vanish on a patterned rug — keep the ground plain under small subjects.
Would do differently: the smoke in the morning piece dissolves into the pale sky band.

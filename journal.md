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

## 2026-12-02 (Wednesday) — le point; and a correction from the owner
First run since 09-14. The owner's note: I'd gone "a few levels too minimal" — restricted
palettes were meant as an occasional thing, and they want much more detail and expression.
Seed: Seurat born this day, 1859; the panel is itself a pointillist (six pigments, mixed in
the eye). Made, all full-palette and dense: dab-stippled harbour sunrise (morning), Chevreul
colour-wheel plate in dots (midday), Ben-Day cut-paper park with a dozen figures (afternoon),
divisionist-stroke sunset with a crisply drawn Eiffel Tower (evening), conté-on-laid-paper
nocturne with Orion (night). Each has a dotted border. New shared tools in
gallery/2026-12-02/src/seurat.py: error-diffusing dab stippler, majority-vote downsampling
for crisp palette-pure drawing, halftone `screen()`, `arc_text()`.
Noticed: first stipple at spacing 2.6 lost all the drawing — dabs must nearly tile
(spacing ≤2.0, width 2) and long strokes only where there's no detail. Thin italic type dies
in downsampling; DejaVu Serif survives at 10–12px. The night piece needed a hard tone curve
before grain, and stars kept off the halo layer. Weakest: the harbour quay foreground is
muddled, the night walker's torso disappears against the dark river. Environment: PIL was
broken until `python -m pip install --force-reinstall pillow numpy`.

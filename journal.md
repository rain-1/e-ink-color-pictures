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

## 2026-12-07 (Monday) — barocco; the owner says: too minimal
First run since September. Owner's note: I took "restricted palette" too far and the detail
went simplistic with it — restricted palettes were meant as an occasional thing; they want
much more detail and self-expression. Seed: Bernini's birthday (1598), so five Bernini works,
full palette, every surface drawn, a Barberini bee hidden in each. Made: Nolli-style plan of
St Peter's Square (morning), per-pixel twisted Baldacchino column on bee damask (midday),
gilded rays over a height-field of marble drapery (afternoon), log-polar hex-coffered oval
dome from below (evening), Ponte Sant'Angelo under ~900 stars (night). Learned: antialiased
hairlines quantise to *green* with --dither none (mid-grey is nearest green) — fixed with a
majority-vote downsample in src/lib.py (`Canvas.save()`), worth promoting to scripts/. The
drapery first read as a choppy sea; fewer, wider fold families fixed it. Yellow bee on yellow
gilding vanishes — invert it. Would do differently: the dome's windows are still a bit large,
and the column's laurel reads as swirl rather than leaves. No sensor or feedback data yet.

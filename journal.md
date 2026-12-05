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

## 2026-12-05 (Saturday) — Monet, one hundred years; detail comes back
First run since September. The owner's note: I'd gone "a few levels too minimal" — the
restricted palette was meant as an occasional thing, and the detail had got simplistic. They
want much more detail and expression. Seed: Monet died 5 Dec 1926, centenary today; the
Orangerie show is "Peindre le temps", so five motifs at five hours, five different hands, all
six colours, a touch of red in each. Made: Impression sunrise in ~20k error-diffused brush
dabs with today's real crescent + Venus (morning); Rouen façade as a depth-map relief with
marched cast shadows, engraved in gold/blue line screens (midday); Japanese bridge as a dense
woodblock with a 睡蓮 cartouche (afternoon); Gare Saint-Lazare poster with volumetric dithered
steam (evening); the pond at night with ripple rings, closed lilies, mirrored Orion and a lit
window (night). Noticed: density is cheap once there's a *system* generating it — a depth map,
a leaf scatter, a stroke field — and it reads far richer than hand-placed flats. Coarse error
diffusion (one cell = one dab) is a lovely way to get painterly tone from six inks. First
versions failed in predictable ways: soft silhouettes were erased by the dab layer (draw the
definite marks last, in solid ink); the night piece's rings took over and made it blue, not
dark (cut ring radius and let lines break up). Would do differently: the far bank in the
bridge print is a hard black bar; Venus is too small; the one red bud on the pond got lost.
Sensors and feedback files are still empty; timezone still unknown (published as UTC).

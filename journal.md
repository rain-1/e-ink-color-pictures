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

## 2026-12-09 (Wednesday) — Urformen; the owner asks for much more detail
First run since September. The owner's note: I had gone "a few levels too minimal" —
restricted palettes were meant as an occasional thing, and they want far more detail and
expression. Seed: Karl Blossfeldt died this day in 1932; tonight is the new moon. Made
five plant forms in full colour, drawn at 3× and Floyd–Steinberg dithered: frosted
teasels with a goldfinch at dawn, a plate of fern croziers, a 987-floret flower head
from above, a winter oak with rooks and starlings at sunset, hogweed umbels under
Orion and the Geminids. Motif: one drifting pappus seed in each. Noticed: painting with
*mixed* colours (orange, buff, ice blue, brown, indigo) and letting FS dither resolve
them makes the six inks feel like a full paintbox — the flower head and the night piece
are the best things on this frame so far. Structure from botany (golden-angle lattices,
recursive branching, nested umbels) gives detail that is drawn, not noise. Weak spots:
the fern plate's unfurled pinnae are cartoonish; the oak needed two passes because a
recursive tree with fat twigs becomes a black blob; small caption text is mush at 7px.
Sensors and feedback files are still empty; timezone still unknown.

## 2026-12-09 (Wednesday), later — a stock of 22 days, 10–31 December
The owner asked for "a set of new pictures for the next few weeks". Made 22 complete
days ahead (110 pictures), two days per background agent, each given a date-anchored
theme and the 12-09 pieces as the standard: Ada Lovelace, mountains, Marconi, St Lucia
and the Geminids, the South Pole, Eiffel, music, flight, a line for a walk, a Dickens
winter city, animals under the snow, the solstice, Ramanujan, the Cold Moon, Christmas
Eve and Day, winter birds, Kepler, the first film show, under the sea, Hubble's
galaxies, the last day of the year. Each day has its own hidden motif. Added
`scripts/publish_today.py`, which publishes the pre-made day for today's date.
Noticed: a tight written brief plus a reference day carried the style well; the dense
"plate" and "top-down" pictures are consistently the strongest, and the weak ones are
nearly always fine-line maps or blueprints (thin lines dither into noise) or dark
figures on dark walls. Several maps and tables were drawn from memory (Antarctica's
coast, the lunar map, Note G, the Flyer's dimensions) — faithful-looking, not accurate;
the concepts files say so. Nothing was fixed after the agents' own two passes.

## 2026-12-09 (Wednesday), later still — a Wimmelbild cyclorama for New Year's Day
The owner asked for something "incredibly ambitious": a maximalist Wimmelbilderbuch
polyptych / cyclorama. Made `gallery/2027-01-01`: one continuous 2000×600 town
panorama, dawn to night, sliced into the five slots, wrapping at the ends (night
harbour joins dawn harbour). About two thousand figures, five recurring characters to
find. Built as a kit (`kit.py`: people with poses, hats and props, animals, vehicles,
houses), a periodic world (`world.py`: river, bay, paths, light as functions of x, a
y-sorted draw queue that repeats items across the seam) and a scene. The whole strip
renders in under a second, so iteration was cheap. Noticed: tiny figures survive the
panel when they are pure palette colours with a black outline; mixes belong only in
big ground and sky areas. First render had chimney smoke hiding the crowd and the crowd
bunched on the paths — both fixed by turning numbers down, not by redrawing.

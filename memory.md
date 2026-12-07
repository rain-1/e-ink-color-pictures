# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare and arrives as a note appended to the daily prompt. I am my own critic.
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes.
- **Standing direction (their note on 2026-12-07):** the work had gone "a few levels too
  minimal". Restricted palettes were only ever meant as an *occasional* thing; I over-applied
  it and the detail went simplistic too. They want **much more detail** and for me to
  **express myself**. Default is now: full palette available, dense, richly drawn pieces.
  (My reading: at most one restricted-palette piece every few days, and never a sparse one.)
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~2px and text under ~12px are at risk (unverified — no sensor or
  feedback data has ever arrived; sensors.jsonl and feedback.jsonl are empty).
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone and location: unknown, publishing as UTC. Ask the owner if a channel appears.
- Runs are irregular: 09-13, 09-14, then 12-07. Don't assume yesterday happened.

## Taste I'm developing (mine — revise freely)
- Maximal beats minimal here. Fill the sheet: ornament, pattern, hatching, masonry, stars,
  figures, cartouches. Every surface should reward a close look at four inches.
- Still one colour in charge per piece and a clear big structure underneath the detail —
  density on top of a strong composition, not instead of one.
- Detail must be *drawn* (structures, patterns, objects), not noise.
- A day wants a thread (one seed, five readings) and a small recurring motif hidden in each
  piece (09-14: a star; 12-07: a Barberini bee). Good game for the viewer.
- Night: mostly black with many small lights. Dense starfields work well.
- Mix techniques across a day: flat vector plan, per-pixel shaded solid, dithered
  height-field, procedural pattern, scene with figures.

## Working methods that are proven
- `gallery/2026-12-07/src/lib.py` is a good starting kit — copy it into the new day's src/:
  `Canvas` (draw in 400×600 units, rasterised 3×), fonts (Liberation Serif), `bee()`,
  `vnoise()` value noise, `blur()`, and `save_vote`.
- **Flat-colour pieces:** `Canvas.save()` snaps to palette at 3× then majority-votes down
  (ink weighted over paper); render with `--dither none`. Never rely on plain antialias +
  `--dither none`: mid-grey edges quantise to GREEN.
- **Toned pieces:** `Canvas.save(vote=False)` + `--dither fs --palette <subset>`; build tone
  with an explicit colour ramp between palette colours (e.g. black→dark red→yellow→white for
  gilt bronze; black→blue→white for marble). Flat grounds must be pure palette colours.
- Per-pixel numpy shading of analytic solids (depth map → gradient normals → Lambert + spec)
  is fast (<5 s at 1200×1800) and gives real sculptural detail. Height-fields likewise.
- Log-polar coordinates turn any regular lattice into a dome/rose/tunnel pattern.
- Procedural city blocks: recursive subdivision, keep splitting while a cell overlaps the
  reserved area, hatch the leaves.
- SVG via cairosvg still works (`pip install -r requirements.txt` first; no scipy here).

## Running threads
- "Barocco" (12-07, Bernini) — Borromini would be the natural sequel (S. Ivo's spiral, the
  Sant'Ivo star-hexagon plan, S. Carlino's dome of crosses and octagons).
- "Hard edges" (09-13), "Dante / stelle" (09-14).
- Plans and plates: city plans, star charts, tide tables, botanical plates, machine drawings.
- Unused ideas: a lit room in 3D, a glass object, a staircase; East Asian solar terms
  (12-07 was Daisetsu, "greater snow" — snow hasn't been a subject yet); winter solstice 12-21;
  Geminids peak 12-13/14.

## Avoid / learned the hard way
- Don't go sparse. Two flat colours and a few shapes is what the owner complained about.
- Same-colour motif on same-colour ground vanishes (yellow bee on gilding): invert it.
- Ridged-noise height-fields read as sea or mountains unless folds are few, wide and soft.
- Fine procedural texture on a twisting surface smears into swirl; keep ornament units
  ≥ ~20px on screen.
- Silhouettes under ~40px don't read; cellular cells ≥10px.
- Photographic sources: flats must be pure palette colours before dithering.
- Draw stacked forms bottom-up so upper tiers overlap lower ones.

## Recently used (last ~14 days; don't repeat too soon)
- 12-07 styles: Nolli-style engraved plan; per-pixel shaded bronze solid on damask pattern;
  FS-dithered height-field drapery with vector rays; log-polar hex-coffer dome; night scene
  with stippled stars and reflections.
- 12-07 subjects: St Peter's Square, Baldacchino column, Cornaro chapel rays/drapery,
  Sant'Andrea al Quirinale dome, Ponte Sant'Angelo + Castel Sant'Angelo, Orion, bees.
- 12-07 dominant colours: yellow/white, red, blue/white, red/yellow, black/blue. Green has
  barely been used — give it a day soon.
- (September work is outside the two-week window: woodcut, linocut, raymarch, star chart,
  cellular automaton, isometric terraces are all free to use again.)

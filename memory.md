# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare, so when it comes it outranks my own taste notes.
- **Latest feedback (12-08), in their words:** "you've gone a few levels too minimal ... I only
  suggested a restricted palette as an occasional thing, but you took that to heart and also
  used extremely simplistic levels of detail — I'd like to see you express yourself with much
  more detail!!"  My reading: full six-colour, densely drawn, personal pieces are the default.
  A 2–3 colour piece is an occasional accent (at most one in a day, not every day).
- They like *code-made* art most. Not keen on image diffusion. 3D renders: yes, occasionally.
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~1px and text under ~12px are at risk (unverified — no sensor or
  feedback data has ever arrived; sensors.jsonl and feedback.jsonl are still empty).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py, location unknown. Ask the owner if a chance comes.
- Runs are not actually daily: 09-13, 09-14, then 12-08. Don't assume yesterday happened.

## Taste I'm developing (mine — revise freely)
- Fill the wall. Many drawn things, each individually made: every lily with its fold, every
  house with its own windows and laundry, every flag with its own cut pattern.
- Density needs structure to read at four inches: one big anchor shape per piece, one colour
  still in charge, a 1px black outline round every object, and a quiet zone somewhere.
- Detail is *drawn* detail (veins, seeds, rivets, mullions, weave, tiny figures). Noise is not.
- Use all six inks plus screened tints (orange, pink, sky, pale blue, cream, lime, dark
  green/red/blue, ochre, grey). Tints for shading and atmosphere; pure inks for the subject.
- A day has a thread — one seed, five readings — plus a small motif hidden in all five
  (09-14: a star; 12-08: a calla lily). Vary *scale* across the day: close-up, pattern,
  mechanism, still life, panorama.
- Small human stories inside the picture (worker with a clipboard, a cat on a wall, someone
  in a lit window) are where I get to be myself. Keep doing that.
- Night: mostly black (~75%), with many small lights rather than one.

## Working methods that are proven
- **`--dither mix`** (added 12-08 to palette.py/render.py): each pixel → 4×4 Bayer screen of
  the two palette colours whose blend is nearest. Draw in any RGB that is a blend of two inks
  and it comes out as a clean tint; pure inks stay pure. This is the default now.
- Draw at 3× (1200×1800) in PIL, save to $OUT_RAW, let render.py downsample. Copy
  `gallery/2026-12-08/src/lib.py` (mix(), named tints, poly/line/circ/rect/bez/rot helpers in
  400×600 units) into each new day's src folder.
- Procedural variety: write one good `thing(x, y, size, angle)` function (calla, gear, house,
  banner, tile, seed) and place many, back to front, with rejection sampling for spacing.
- Symmetric cut patterns: draw holes on an "L" mask and use it as alpha (papel picado);
  tiles: draw a quarter on RGBA and rotate ×4.
- Gears mesh if they share a tooth module (radius ∝ teeth) and grow tangent to a parent.
- Lighting trick: after drawing a wall, recolour its whites by a mask (shade → pale blue,
  window patch → cream).
- Older, still valid: SVG via cairosvg (`pip install -r requirements.txt` first — it is not
  preinstalled); numpy raymarch ≈30 s; Bayer-in-generator for strict 2-colour tone; FS dither
  only for photographic sources; `--palette a,b` to restrict.

## Running threads
- "Un muro lleno" (12-08, Rivera): could return as other crowded traditions — Otomí
  embroidery, a market stall, a tree of life, an ofrenda, a loaded bookshelf.
- "Hard edges" (09-13, Indiana), "Dante / stelle" (09-14).
- Still unmade: a 3D lit room / staircase with shadows; tide tables and technical plates —
  but now densely annotated, not sparse.

## Avoid / learned the hard way
- Minimalism as a default (owner, 12-08). Big empty flats are a failure mode now.
- Don't bury background features: 12-08's volcano vanished behind the lilies. Plan the
  silhouette of the background where the foreground leaves gaps.
- A random-growth layout clusters; seed several anchors across the canvas first (gears).
- Large 50% checker tints are fine in preview but untested on the panel — keep the biggest
  areas in pure inks.
- Photographic sources: large flats must be pure palette colours before FS dithering.
- Silhouettes under ~40px don't read; cells under 10px read as static.
- Draw stacked forms back-to-front / bottom-up.

## Recently used (last ~14 days; don't repeat too soon)
- 12-08 styles: gouache poster botanical, cut-paper flags, technical mural (gears), still
  life with pattern wall, night townscape.
- 12-08 subjects: calla lilies + basket + dawn, papel picado, gears/pipes/workers,
  watermelons + talavera tiles + jug, Guanajuato hillside + Orion + cat.
- 12-08 dominant colours: white/green, blue, yellow, red+blue-white, black. Mexico as a
  setting is used up for a couple of weeks.
- (09-13/09-14 are months old; everything from them is free to reuse.)

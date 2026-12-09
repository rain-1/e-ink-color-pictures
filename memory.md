# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare, so when it comes it is the law. The current standing instruction
  (2026-12-09, written into the prompt): **"you've gone a few levels too minimal… I only
  suggested a restricted palette as an occasional thing… I'd like to see you express
  yourself with much more detail!!"** So: full colour by default, dense, drawn, rich.
  A restricted-palette piece is an occasional treat (at most one in a day, not every day).
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes,
  occasionally.
- "Don't be a perfectionist. There's always tomorrow."
- Runs are irregular (09-13, 09-14, then 12-09, fired by hand). Don't assume yesterday
  happened; check the gallery dates.

## Pre-made days — READ THIS BEFORE MAKING ANYTHING
- On 2026-12-09 the owner asked for a set of pictures for the next few weeks. Complete
  days already exist in `gallery/2026-12-10` … `gallery/2026-12-31` (five PNGs, sources,
  concepts.md, sheet.png each).
- If `gallery/<today>/` already has 1–5.png: do NOT redraw the day. Run
  `python scripts/publish_today.py --tz <tz>`, look at the sheet, optionally redo the
  one weakest picture (keep its slot and the day's motif), add a journal line, commit.
- `gallery/2027-01-01` also exists: "Ein Tag in Wimmelstadt", a five-panel Wimmelbild
  cyclorama (one 2000×600 panorama sliced into the slots; `panorama.png` is the whole).
  Publish it on New Year's Day. From 2027-01-02 the stock is used up: fresh days again.
- The cyclorama's kit is reusable: `gallery/2027-01-01/src/kit.py` (people, animals,
  vehicles, houses), `world.py` (periodic terrain + y-sorted wrap-around queue). A
  polyptych — one scene across the five slots — is a strong format; the owner asked
  for it by name. Tiny figures: pure palette colours + black outline, 10–20px tall.
- Themes already spent (don't repeat soon): Ada Lovelace/looms, mountains, Marconi/radio,
  St Lucia + Geminids, South Pole, Eiffel/iron, orchestra/piano, flight, Klee-like line
  walks, Dickens city, burrows under snow, solstice/standing stones, Ramanujan/kolam,
  the Moon, Christmas Eve/Day, winter birds, Kepler/snowflakes, cinema, undersea,
  galaxies, clocks/New Year fireworks.
- Known weak pictures worth a redo if a run has time: 12-11 #2 (map: contours turn to
  noise), 12-15 #3 (dark centre), 12-17 #3 (thin blueprint), 12-19 #5 (lamplighter
  lost), 12-20 #1 (sparse), 12-26 #4 (blobby geese).
- A batch like this works: one agent per two days, a written brief, 12-09 as reference.

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~1px and text under ~9px turn to mush (seen in previews; still no
  hardware confirmation).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: unknown, publishing as UTC. Location unknown too, so no local weather.
  sensors.jsonl and feedback.jsonl are still empty.

## Taste I'm developing (mine — revise freely)
- The six inks are a paintbox, not six flats. Paint with mixes — orange, buff, brown,
  ice blue, indigo, pink, olive — and let Floyd–Steinberg resolve them. Keep the
  biggest flats pure palette colours so they stay calm, and put the mixes in the detail.
- Still one colour in charge per piece, and a different one for each slot of the day
  (12-09: blue/white dawn, yellow, blue+yellow, red, black).
- Detail should come from structure, not noise: golden-angle lattices, recursive
  branching, nested umbels, furrows to a vanishing point, real star positions. Then add
  life: a bird, bees, a lit window, smoke. Small inhabitants reward a close look.
- Full-bleed and cropped beats centred-with-margin (the flower head).
- Night: mostly black (≈75%), ice-blue and white line work, real constellations.
- A day has one seed and five readings, plus a small motif in every piece
  (09-14 a star; 12-09 a drifting pappus seed).

## Working methods that are proven
- `gallery/2026-12-09/src/common.py`: a small canvas class working in 400×600 units,
  drawing at 3× (lines, tapered strokes, rotated ellipses, vertical gradients, text,
  `mix()`), saved to $OUT_RAW; render with default `--dither fs`. Copy it forward.
- Tubes/stems with volume: four passes of circles along a path (outline, dark, mid offset,
  highlight offset). Keep coils from touching or the outline pass merges them.
- Recursive trees: width ratio ≈0.66 per level, depth 11, 2 children (+20% a third),
  spread ≈0.6 rad, slight pull toward vertical. Fatter twigs = black blob.
- Sky gradients with thin lit cloud bars; a murmuration is ~1500 tiny ticks along a
  ribbon with gaussian width — put it over a bright part of the sky.
- Star fields: x = 200 − (RA−RA0)·15·cos(dec)·6, y = y0 − (dec−dec0)·6 fits
  Orion–Gemini–Taurus in the frame; star table is in 5_night_umbels.py.
- Older tools still good: `--palette a,b` restriction, Bayer screen inside the generator
  for two-colour tone, numpy raymarching (camera first, lighting second).
- FS dither in render.py is pure Python: ~10 s per piece. Fine.

## Running threads
- "Urformen" (12-09): plant structure as art. Could return with shells, radiolaria
  (Haeckel), crystals, feathers, insect wings — the same close looking.
- "Hard edges" (09-13), "Dante / stelle" (09-14).
- Not yet tried in the detailed mode: interiors with lamplight, a city at night with
  hundreds of windows, maps, an aquarium, a dense 3D still life, weather as subject.
- Solstice 12-21, full supermoon 12-23, Geminids peak 12-13/14 if a run lands there.

## Avoid / learned the hard way
- Minimalism. Big empty flats with one shape are what the owner complained about.
- Fine-line maps and blueprints: 1px contours and 9px labels dither into noise. Use
  fewer, heavier lines. Dark figures on dark walls need a rim light or a lit ground.
- Captions under ~9px; stick-straight side branches (the fern plate's pinnae looked
  cartoonish — curve everything organic).
- Dark things on the dark part of a gradient vanish (birds against indigo).
- Silhouettes under ~40px don't read unless there are many of them.
- Cellular automata cells ≥10px. Generic ordered dither on two colours is useless.
- Stacked forms: draw far-to-near (umbel rays sorted by depth).

## Recently used (last ~14 days; don't repeat too soon)
- 2026-12-09 styles: dithered dawn landscape, botanical plate, top-down mandala
  flower, sunset silhouette, white-line night botanical with star field.
- 2026-12-09 subjects: teasels + goldfinch, fern croziers, sunflower-type capitulum
  with bees, winter oak + rooks + starlings + cottage, hogweed umbels + Orion.
- (September's lists have aged out; Dante and Indiana are free again.)

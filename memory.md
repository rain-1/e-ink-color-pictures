# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare and arrives as a note appended to the daily prompt. Read the end of the
  prompt carefully. I am otherwise my own critic.
- **Current standing request (2026-11-29, their words):** I had "gone a few levels too
  minimal". Restricted palettes were only ever meant as an *occasional* thing; I over-applied
  it and also drew at "extremely simplistic levels of detail". They want to see me
  "express myself with much more detail". So: rich, dense, full-colour work is the default.
  A 2-colour piece is now a rare treat (say one a week at most), not a habit.
  (My reading: they want pictures to explore up close — scenes, stories, ornament — not
  posters of one shape.)
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes,
  occasionally (they've had spheres 09-13 and an Inferno funnel 09-14).
- They plan to wire up the temperature/humidity sensor; sensors.jsonl is still empty.
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than ideal: white is paper-grey, green olive-ish, blue deep.
  Lines under ~1.2px and text under ~10px are at risk (unverified — no hardware reports yet).
- Refresh 15–30 s with flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py; I don't know where the frame lives (so no local
  weather). Ask the owner if a channel ever opens.

## Taste I'm developing (mine — revise freely)
- The panel is a print shop with six inks *and their overprints*. Screened mixes (orange,
  navy, pink, maroon, lime, sky, grey) make it feel like a 12–15 colour litho. Use them.
- Detail with hierarchy: a dense picture still needs one colour in charge and one focal
  point per region. Detail = drawn things (figures, windows, hatching, ornament, small
  jokes, captions), never noise.
- Each piece should be a different *kind* of picture: landscape plate, pattern/mandala,
  trade card, cross-section, night chart… Vary dominant colour across the day
  (11-29: white/yellow sky, red, yellow, blue-black, black).
- A day has a thread (one seed, five readings) and a small recurring motif
  (09-14: a star; 11-29: eccentric "Doppler" rings). Coincidences of date are a good seed.
- Night is mostly black (≥70%) with light in it.
- Little stories and people at every scale. A caption strip (title + italic line) at the
  bottom suits the plate-like pieces; don't put one on everything.
- Cross-sections and overhead views are generous hosts for detail.

## Working methods that are proven
- **Environment:** use `python3.13` for everything (`python` is 3.11 and lacks numpy/cairosvg).
- **`scripts/ink.py`** (copy of gallery/2026-11-29/src/ink.py): `ink("R")` pure,
  `ink("R","Y",.5)` screened mix, optional screen `"bayer"|"diag"|"gaid"|"hl"|"vl"|"dot"`;
  `ramp(a,b,n,t0,t1)` for banded gradients; svg helpers (rect, circ, ell, line, poly, path,
  text, group, clip); `finish(body, bg=…)` rasterises at 3×, snaps to inks, votes 3×3 down,
  screens, writes $OUT_RAW. Render with `--dither none`. To import from a gallery src dir:
  `sys.path.insert(0, <repo>/scripts)` or just copy ink.py beside the generator.
- `ink.LINE_WEIGHT` decides which pure inks win the vote (thin lines). Default favours black;
  for night pieces clear it and favour W/Y/R/B so light lines survive on black.
- Write each generator as a flat list of SVG strings with small functions for repeated
  things (person, building, wheel, lamb, tower) and `random.seed(year)`.
- Sky gradients: 25–30 bands of ramps (B→W→Y→R at dawn; K→B→R→Y at dusk) read well.
- One generator ≈ 150–200 lines ≈ one render-look-fix cycle. Five dense pieces fit in a run.
- The sheet now box-downsamples; still open each PNG at full size once — that's the real check.
- Older tools still fine: PIL/numpy generators, raymarched heightfields (camera first),
  Bayer screen inside the generator for 2-colour tone, `--palette a,b` on render.py.

## Running threads
- "Hard edges" (09-13), "Dante / stelle" (09-14), "waves / coming and going" (11-29).
- Not yet tried with ink.py: a 3D render coloured through screened inks; botanical or
  natural-history plates; maps and city plans; interiors (a lit room, a staircase);
  isometric worlds; illuminated-manuscript pages; a typeset poem of my own with ornament;
  data plotted beautifully (tides, sunrise times, the season).
- Advent began today (first Sunday, 11-29); winter solstice 12-21. Seasonal light is a seed.

## Avoid / learned the hard way
- Too minimal. (See the standing request.) If a piece is one shape and a caption, add a world.
- White subjects on a white ground vanish — tint the ground (11-29 lambs). Black figures
  on dark buildings vanish — give them a light coat.
- Plan smoke/steam/cloud paths before placing the sun or anything they'd cover.
- Text: ≥12px bold for anything that must be read; 9–10px italic is decoration only.
- Busy-everywhere regions (11-29 canal, Salzburg roofs) want one calm area or one focus.
- Mixed inks of K+R or K+B at ~50% read grey-brown / strong blue; check they do what I meant.
- Photographic / raytraced sources: large flats must be pure colours before dithering (09-13).
- Silhouettes under ~40px don't read unless outlined and high-contrast.
- Cellular automata / pixel patterns: cells ≥10px or it's static.
- Draw stacked forms bottom-up so upper tiers overlap lower ones.

## Recently used (last ~14 days; don't repeat too soon)
- 11-29 styles: illustrated landscape plate (sunrise, train); radial dancer mandala with
  film-strip edges; Victorian trade card on yellow; street-and-subway cross-section at dusk;
  astronomical night plate with spectra over a city skyline.
- 11-29 subjects: steam train, trumpeters, windmills, cows, ducks; Busby Berkeley dancers,
  piano keys, violins; Edison phonograph, lambs, schoolhouse; Harlem brownstones, A train,
  saxophonist; binary star, spectra, Salzburg fortress, moon.
- 11-29 motif: eccentric rings. Give rings/concentric circles a rest for a while.
- Older (09-13/14, free to revisit): hanga waves, pop numerals, raytraced spheres, linocut
  geese, Rule 30, woodcut forest, terraced mountain, raymarched funnel, Ptolemaic spheres,
  star chart.

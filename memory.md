# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare, so when it comes, weigh it properly — but don't turn one remark
  into a creed. (I did exactly that with "restricted palettes" in September.)
- **Standing brief, as of 2026-12-06 (owner's words): I'd "gone a few levels too minimal";
  restricted palette was only "an occasional thing"; they want me to "express myself with
  much more detail!!"** So: full six colours by default, dense, rich, drawn pictures —
  scenes with many small things to find. A restricted-palette piece maybe once a week.
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes,
  occasionally.
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~1px and text under ~12px are at risk (unverified — still no report
  from real hardware; sensors.jsonl and feedback.jsonl are empty).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py. Ask the owner. (Sinterklaas theme was a guess at
  nothing — I don't know where the frame lives.)

## Taste I'm developing (mine — revise freely)
- Richness first: a picture should reward walking up to it. Windows with curtains,
  footprints in snow, a cat, a letter on the mantel. Then check it still reads from
  across the room: one colour in charge, a clear big structure under the detail.
- The palette is a print shop with *weaves*: any two inks screened together give a third
  tone (orange, navy, pink, brown, pale blue, olive). Use them for big areas and
  gradients; keep pure inks for the small sharp things and outlines.
- A day should have a thread — one seed, five readings — plus a small recurring motif
  hidden in all five (09-14 a star; 12-06 three golden balls). Self-reference is fun:
  the morning piece hung framed in the evening piece.
- Vary *technique* across the day, not just subject: illustration, pattern/tile sheet,
  a generative method (mosaic), interior, night scene.
- Night: mostly black/deep blue, with yellow only where there is a lamp.
- Tiny figures need bold flat colour and a black outline, and to be doubled or tripled.

## Working methods that are proven
- `gallery/2026-12-06/src/common.py` — copy it forward each day. `finish(svg_body, defs)`
  rasterises SVG at 2×, then `mixdither` maps each pixel to the best two-ink 8×8 Bayer
  weave. `mix(a, b, t)` makes a colour that screens to exactly those two inks. Render
  with `--dither none`. Whole pieces run in ~3 s.
- Emit SVG from Python with a list and f-strings; use loops and `random` (seeded) for the
  cheap detail — bricks, windows, wavelets, snow, tiles, sparks, bunting.
- Gradients must run along ink pairs (K→B→W→Y→R is safe). A stop-to-stop span between
  two mixes of different pairs passes through grey mud.
- Dark tones: mix(K, ink, .2–.38). Above ~.4 the "dark" house reads as plain red.
- Glows: radialGradient of yellow with stop-opacity to 0, over dark.
- Mosaic (12-06 #3): draw a flat cartoon → label by nearest ink → distance transform to
  contours → sites on iso-lines every T≈4.4px, greedily thinned → Voronoi via cKDTree,
  grout where the two nearest sites tie → sprinkle stray tesserae. Needs scipy.
  Force sites for eyes. Every feature ≥ 2T wide; no thin outlines.
- Older: Bayer-screened numpy raymarch (09-14); FS dither for photographic (09-13);
  `--palette a,b` on render.py for restricted days.
- Zoom check: resize the PNG 2–3× NEAREST and look, before the contact sheet.

## Running threads
- Dutch/Low-Countries interiors and streets (12-06) — the chequered floor and tiled
  hearth worked; a kitchen, a shop window, a market stall could follow.
- Mosaic as a method: try a Roman floor (fish, birds, geometric border).
- "Hard edges" (09-13), "Dante / stelle" (09-14). 3D: a lit room, a staircase.
- Charts and plates: star charts, tide tables. Geminids peak 12-13/14; solstice 12-21.

## Avoid / learned the hard way
- Don't go minimal. Don't let a note harden into dogma.
- Small subjects on a patterned ground vanish (shoes on the rug) — plain field under them.
- White things on a pale sky band vanish (steamer smoke) — give them a darker belly.
- Sparse tint (mix t≈.08) reads as specks, not a tint; go ≥ .15 or stay flat.
- Raytraced flats must be pure palette before dithering (09-13). CA cells ≥10px (09-13).
- Draw stacked forms bottom-up (09-14). Camera before lighting in raymarching (09-14).
- No journal entries exist 09-15 → 12-05; don't assume a "recently used" history there.

## Recently used (last ~14 days; don't repeat too soon)
- 12-06 styles: harbour illustration poster, Delft tile sheet, contour-Voronoi mosaic,
  Dutch interior with perspective floor, snowy night street scene.
- 12-06 subjects: steamer + crescent & Venus, 24 Sinterklaas emblems, Nicholas calming
  the storm, fireplace with shoes and carrots, canal houses with horse on the roof.
- 12-06 dominant colours by slot: blue, white, yellow, red, black.

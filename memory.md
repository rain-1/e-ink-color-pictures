# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare, so when it comes it is the law until revised.
- **Latest feedback (2026-12-03), overrides the September note:** I went "a few levels too
  minimal". Restricted palettes were only meant as an *occasional* thing; I over-applied
  it and also drew too simply. They want **much more detail** and for me to *express
  myself*. So: default is full six colours, dense, drawn, generous pictures. A two- or
  three-ink piece is a rare treat (at most one in a day, not every day), and even then
  it must be richly detailed.
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes,
  occasionally.
- They'll wire the temperature/humidity sensor up so I can feel the room (nothing yet).
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~2px and text under ~12px are at risk (unverified — no hardware yet).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py. Ask the owner if they ever write.
- Runs are not actually daily: 09-13, 09-14, then 12-03. Don't assume yesterday happened.

## Taste I'm developing (mine — revise freely)
- Illustration, not logo. A piece should reward a second look from six inches: a main
  subject that reads from across the room, then rigging, windows, figures, birds, labels.
- Think print shop with all the inks out: chromolithograph, travel poster, illustrated
  chart, Rousseau jungle, ukiyo-e, engraved plate with colour.
- One colour still leads each piece (it's what makes the day's sheet read as five
  different moods: 12-03 was blue/yellow, white/green, green, red, black).
- Tone comes from screens between two inks (Bayer, or line-hatch for an engraved feel);
  detail is drawn on top in pure ink. Mixed tones widen the palette enormously:
  K+G deep green, G+Y lime, B+R dusk violet, R+Y orange, B+W pale water.
- Night should be mostly black with light in it — but still full of drawing.
- A day has a thread (one seed, five readings) and a recurring motif (12-03: a vessel
  in every piece; 09-14: a star in each).
- Small human figures and animals give scale and story; quotes from the source make
  good concept notes.

## Working methods that are proven
- `gallery/2026-12-03/src/kit.py` — copy it forward. `ramp(t, [stops], thr)` screens a
  0–1 tone array through palette stops; `hatch(angle, period)` gives a line-screen
  threshold; `fbm`/`vnoise`; `Canvas.put(array_or_colour, mask)`; `poly_mask`; `curve`;
  `font()`. Work at 400×600 in pure palette colours and render with `--dither none`.
- Skies: tone = height + glow around the sun + a little fbm, through 5–7 stops; cloud
  bars = stretched fbm thresholded, underside found by `roll(cl,-4)-cl`.
- Water: ramp + ~1500 horizontal dashes whose length grows toward the viewer, coloured
  by a gaussian glitter column under the sun; broken-dash reflections under hulls.
- Waves: threshold on depth-below-crest so hatching follows the crest (12-03 Typhoon).
- Maps: polyline distance field for rivers, `scipy.ndimage.distance_transform_edt` for
  water-lining and for vegetation density falling off from the banks.
- Leaves: polygon mask, tone ramp across the blade, then outline + midrib + veins.
- Rotated objects (a pitching ship): draw on an RGBA layer, rotate NEAREST, paste.
- Rim-light dark things on dark grounds: dilate the mask, colour the ring.
- Env: `python -m pip install numpy cairosvg scipy` and `--ignore-installed pillow`
  (system PIL is broken for python3.11). Text: `draw.fontmode = "1"` or AA goes green.
- Raymarched heightfields in numpy are cheap (09-14). FS dither only for photographic.

## Running threads
- Writers' days work well (Dante 09-14, Conrad 12-03): a book gives five scenes for free.
- Still want: a lit interior with shadows (3D), a tide table / almanac page, a winter
  piece that actually uses the season, a city at night with hundreds of windows.
- Unused Conrad: The Secret Agent's Soho shop, Lord Jim's Patna, Nostromo's silver.

## Avoid / learned the hard way
- Too minimal (owner, 12-03). Flat posters with three shapes are out.
- Block out positions before detailing: things placed behind the subject vanish.
- Piles of leaves/fronds turn to mush without outlines; fewer and larger in front.
- Photographic sources: large flats must be pure palette colours before dithering.
- Silhouettes under ~40px don't read alone; give them a rim or a bright ground.
- Cellular automata / pixel patterns: cells ≥10px or it's static.
- Draw stacked forms back-to-front / bottom-up.
- Detail is drawn detail — hatching, rigging, veins, windows. Noise is not detail.

## Recently used (last ~14 days; don't repeat too soon)
- 12-03 styles: chromolitho harbour scene, illustrated nautical chart, Rousseau jungle,
  sunset river panorama with silhouettes, contour-hatched storm sea.
- 12-03 subjects: barque at dawn, river map + compass rose, jungle + steamboat + parrot,
  Thames barges + red sun, steamer in typhoon + lightning. (Lots of ships and water —
  go inland / indoors / up into the sky next.)
- Older (Sept, free to reuse): hanga waves, pop numeral, raytraced spheres, linocut
  geese, Rule 30, woodcut forest, isometric terraces, raymarched funnel, cosmological
  plate, star chart.

"use strict";
// ---------------------------------------------------------------- state
const KEY = "six-inks-v1";
const fresh = () => ({ scene: "jetty", inks: { y: false, g: false, r: false, b: false },
  can: 0, wood: 0, matches: false, hips: 0, stove: 0, dial: 0, lamp: false, moon: 2,
  pots: [0, 0, 0, 0], bloom: false, seq: [], printed: false, seen: {}, note: false });
let S = fresh();
const load = () => { try { const j = JSON.parse(localStorage.getItem(KEY)); if (j && j.scene) { S = Object.assign(fresh(), j); return true; } } catch (e) {} return false; };
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const allInks = () => S.inks.y && S.inks.g && S.inks.r && S.inks.b;
const INK = { y: "yellow", g: "green", r: "red", b: "blue" };
const GLYPHS = ["Kettle", "Cat", "Key", "Boat", "Moth", "Pear", "Bell", "Hand"];
const MOONS = ["new moon", "waxing crescent", "first quarter", "waxing gibbous", "full moon", "waning gibbous", "last quarter", "waning crescent"];
const PLANTS = ["cactus", "fern", "thyme", "bean"], WANT = [0, 3, 1, 2];

// ---------------------------------------------------------------- the world
function unlock(k, text) { S.inks[k] = true; inkAnim[k] = performance.now(); chime(); return text; }
const go = (scene, say) => ({ go: scene, say });

const SCENES = {
  jetty: { name: "The Jetty", layers: () => ["jetty"],
    enter: s => s.seen.jetty ? "The jetty. Your boat nods at its rope." :
      "You tie up at a jetty the colour of newsprint. The whole island looks drawn but not yet coloured in, as if someone put down the pen and went to find something.",
    hots: [
      ["path", "Walk up the path", () => go("yard")],
      ["boat", "Your boat", s => allInks() ? "Your boat. You are in no hurry to untie it." : "Your boat. It will wait as long as you like."],
      ["lighthouse_far", "The lighthouse", s => s.lamp ? "The lamp is turning. Anyone out there tonight will find their way." : "A lighthouse on the headland. Its lamp is dark."],
      ["house_far", "The house on the hill", "A house with a tall chimney and a sign you can't read from here."],
      ["sea", "The sea", s => s.inks.b ? "Blue, all the way out to the edge of the page." : "Water, patiently hatched in grey. It looks like it's waiting to be something."],
    ] },
  yard: { name: "The Yard", layers: () => ["yard"],
    enter: s => s.seen.yard ? "The yard. Hens, a well, a red door that is never locked." :
      "A printing house, by the sign. There's a note pinned to the door, a well, a woodpile, a gate into a garden, and a path marked LIGHT.",
    hots: [
      ["note", "Read the note", s => { s.note = true; return "“Gone to look for the colours. The door is never locked. If you find them before I do, the press is yours. — M.”"; }],
      ["door", "Go inside", () => go("pressroom")],
      ["sign", "The sign", "SIX INKS. Black and white are still here. That leaves four unaccounted for."],
      ["well", "The well", s => {
        if (s.can === 1) { s.can = 2; blip(330, .25); return "You lower the can and bring it up brimming. The well gives it up gladly."; }
        if (s.can === 2) return "The can is full. The well looks pleased with itself.";
        return "Cold, clear water a long way down. You have nothing to carry it in."; }],
      ["woodpile", "The woodpile", s => {
        if (s.stove >= 1) return "Plenty left for winter.";
        if (s.wood) return "You already have an armful.";
        s.wood = 1; return "You take an armful of dry logs. They smell of last summer."; }],
      ["gate", "Through the garden gate", () => go("garden")],
      ["path_right", "The path to the light", () => go("cliff")],
      ["path_down", "Down to the jetty", () => go("jetty")],
      ["window", "The window", "Through the glass: a great wooden press, and sheets hung up to dry with nothing on them."],
      ["hens", "The hens", s => s.inks.r ? "One of the hens turns out to be a handsome russet. She seems to have known all along." : "The hens regard you without colour or opinion."],
    ] },
  pressroom: { name: "The Press Room",
    layers: s => ["pressroom", s.inks.r && "pressroom__jar_r", s.inks.b && "pressroom__jar_b", s.inks.y && "pressroom__jar_y", s.inks.g && "pressroom__jar_g", s.printed && "pressroom__printed"],
    enter: s => s.seen.pressroom ? (allInks() && !s.printed ? "Four full jars on the shelf. The press is waiting." : "The press room.") :
      "A hand press stands in the middle of the room like a patient animal. Four empty jars on a shelf. An open book on the desk. Stairs up, a doorway through to a kitchen.",
    draw: (ctx, s) => { if (!s.printed) s.seq.forEach((k, i) => drop(ctx, 374 + i * 24, 333, 7, COL[k])); },
    hots: [
      ...["r", "b", "y", "g"].map(k => ["jar_" + k, "A jar", s => {
        const mark = { r: "a little flame", b: "a wave", y: "a small sun", g: "a leaf" }[k];
        if (!s.inks[k]) return "An empty jar. The label shows " + mark + ".";
        if (s.printed) return "The " + INK[k] + " jar, full, and likely to stay that way.";
        if (!allInks()) return "The " + INK[k] + " jar is full again. " + (4 - Object.values(s.inks).filter(Boolean).length) + " still empty.";
        if (s.seq.includes(k)) return "There's already " + INK[k] + " on the slab.";
        s.seq.push(k); blip(440 + s.seq.length * 60, .12);
        return "You ink the slab with " + INK[k] + "." + (s.seq.length === 4 ? " All four are on. The bar is waiting." : ""); }]),
      ["bed", "The bed of the press", s => s.printed ? go("broadside") : pull(s)],
      ["lever", "Pull the bar", s => pull(s)],
      ["almanac", "Read the almanac", () => go("almanac1")],
      ["proverb", "A framed line", "“Dawn, noon, dusk and night.” Somebody thought that worth framing."],
      ["typecase", "The type cabinet", "Thousands of small metal letters, sorted and waiting. Every word that could ever be said is in there somewhere, in pieces."],
      ["stairs", "Up the stairs", () => go("study")],
      ["kitchen", "Through to the kitchen", () => go("kitchen")],
      ["window", "The window", "A hill, a strip of sea. A pot of herbs on the sill that somebody has kept alive."],
      ["press", "The press", s => s.printed ? go("broadside") : pull(s)],
      ["out", "Back outside", () => go("yard")],
    ] },
  almanac1: { name: "The Almanac", layers: () => ["almanac1"], enter: () => "M.'s almanac, in a careful hand.",
    hots: [["next", "Turn the page", () => { rustle(); return go("almanac2"); }], ["back", "Close the book", () => go("pressroom")]] },
  almanac2: { name: "The Almanac", layers: () => ["almanac2"], enter: () => "",
    hots: [["prev", "Turn back", () => { rustle(); return go("almanac1"); }], ["back", "Close the book", () => go("pressroom")]] },
  broadside: { name: "Fresh From the Press", layers: () => ["broadside"],
    enter: () => "The sheet is still damp. You read it twice.",
    hots: [["back", "Put it down", () => go("pressroom", "You hang the sheet on the line with the others. The island is yours to wander for as long as you like.")]] },
  kitchen: { name: "The Kitchen", layers: s => [s.stove >= 2 ? "kitchen__fire" : "kitchen"],
    enter: s => s.stove >= 2 ? "The kitchen is warm now. It makes the whole house feel lived in." :
      (s.seen.kitchen ? "The kitchen. The range is cold." : "A kitchen that has been waiting politely for someone to come back. Cold range, a pot, a table with a drawer, something pinned to the wall."),
    hots: [
      ["drawer", "The table drawer", s => { if (s.matches) return "String, a corkscrew, a button. You have the matches already."; s.matches = true; blip(520, .1); return "A box of matches, exactly where the almanac said. Out of reach of the cat."; }],
      ["recipe", "The pinned card", "“RED. A hatful of hips from the hedge. A fire (logs by the yard wall). Simmer until the kitchen smells of autumn.”"],
      ["stove", "The range", s => {
        if (s.inks.r) return "The pot murmurs to itself. The fire will keep.";
        if (s.stove === 0) {
          if (!s.wood) return "The range is cold and the firebox is empty. Nothing to burn.";
          s.wood = 0; s.stove = 1;
          if (!s.matches) return "You stack the logs in the firebox. Now it only wants a flame.";
        }
        if (s.stove === 1) {
          if (!s.matches) return "Logs laid, nothing to light them with.";
          s.stove = 2; redraw(true); blip(220, .4);
          if (!s.hips) return "A match, a breath, and the fire takes. The pot begins to tick. It is only water, though; the card on the wall wants something from the hedge.";
        }
        if (!s.hips) return "The fire is going and the water is hot. It needs something from the hedge.";
        s.hips = 0;
        return unlock("r", "You tip the rosehips into the pot. The water blushes, then deepens, and the whole kitchen goes the colour of the inside of your eyelids on a bright day. You fill the jar. RED is back."); }],
      ["door_back", "Back to the press room", () => go("pressroom")],
      ["window", "The window", "The sea, framed. Somebody put the sink here on purpose."],
      ["table", "The table", "Half a loaf, a teapot. The teapot is still faintly warm, which is not possible, and yet."],
      ["shelves", "The shelves", "Jars of things that were summer once: plums, beans, something labelled only “don't”."],
    ] },
  study: { name: "The Study", layers: () => ["study"],
    enter: s => s.seen.study ? "The study under the roof. The cat has not moved." : "A study under the roof: a telescope at the window, a star chart on the wall, a tall clock with moons on its face, and a cat who was here first.",
    hots: [
      ["chart", "Look at the star chart", () => go("starchart")],
      ["moonclock", "Look at the moon clock", () => go("moondial")],
      ["telescope", "Look through the telescope", "It is early, but one star is already out. It does not move at all. A small flutter of others goes slowly round it."],
      ["cat", "The cat", s => allInks() ? "The cat, it turns out, is ginger. It accepts your surprise as its due." : "The cat opens one eye, decides you are acceptable, and closes it."],
      ["desk", "The desk", "An unfinished letter: “…and so I am going to look for them. I have a feeling I am looking in the wrong direction, but one has to start somewhere.”"],
      ["books", "The bookshelves", "Tide tables, herbals, a history of lamps. A thin volume called “On Being Patient With Glue”."],
      ["stairs_back", "Down the stairs", () => go("pressroom")],
    ] },
  starchart: { name: "The Star Chart", layers: () => ["starchart"], enter: () => "Eight constellations, none of which you learned at school.",
    hots: [["back", "Step back", () => go("study")]] },
  moondial: { name: "The Moon Clock", layers: () => ["moondial"],
    enter: s => "The hand points to the " + MOONS[s.moon] + ". It moves easily, as if it likes being asked.",
    draw: (ctx, s) => hand(ctx, "moondial", "m" + s.moon),
    hots: [
      ...MOONS.map((m, i) => ["m" + i, "Set the hand: " + m, s => { s.moon = i; blip(300 + i * 30, .15);
        return "You set the hand to the " + m + ". " + (i === 5 ? "Far below the house, the sea draws a long breath out." : "Somewhere below, the sea shifts its weight."); }]),
      ["back", "Step back", () => go("study")],
    ] },
  garden: { name: "The Garden", layers: s => ["garden", s.can > 0 && "garden__nocan"],
    enter: s => s.seen.garden ? "The garden. Bees, beds, the hedge." : "A walled garden someone has loved for years. A rose hedge heavy with hips, straw hives, a sundial, a glass house at the back.",
    hots: [
      ["can", "The watering can", s => { if (s.can) return "A damp ring on the path where the can stood."; s.can = 1; redraw(true); return "You pick up the watering can. It is empty, and lighter than it looks."; }],
      ["greenhouse", "Into the glass house", () => go("greenhouse")],
      ["hedge", "The rose hedge", s => { if (s.inks.r) return "The hedge has hips to spare. The birds will have the rest."; if (s.hips) return "Your hat is already full."; s.hips = 1; return "You pick a hatful of rosehips. The hedge does not seem to miss them."; }],
      ["sundial", "The sundial", "Its shadow says late afternoon. Around the rim: “I count only the bright hours.”"],
      ["hives", "The hives", s => s.inks.y ? "The bees are busy with yellow. They always were; you just couldn't see it." : "Three straw hives, humming. The bees are busy with something you can't quite see yet."],
      ["apple_tree", "The apple tree", s => s.inks.r && s.inks.g ? "Red apples in green leaves. It looks like the first idea anyone ever had." : "An apple tree, heavy and patient."],
      ["gate_back", "Back to the yard", () => go("yard")],
    ] },
  greenhouse: { name: "The Glass House", layers: s => [s.bloom ? "greenhouse__bloom" : "greenhouse"],
    enter: s => s.bloom ? "The glass house is loud with leaves." : (s.seen.greenhouse ? "Four thirsty seedlings on the bench." : "Warm, still air. Four seedlings in a row on the bench, each drooping in its own way. The soil is dry as paper."),
    draw: (ctx, s) => { if (!s.bloom) s.pots.forEach((n, i) => { const p = GEO.greenhouse.points["pip" + (i + 1)]; if (p) for (let j = 0; j < n; j++) drop(ctx, p[0] + (j - (n - 1) / 2) * 14, p[1], 5, COL.b); }); },
    hots: [
      ...[0, 1, 2, 3].map(i => ["pot" + (i + 1), "The " + PLANTS[i], s => {
        if (s.bloom) return "The " + PLANTS[i] + " is thriving. It did all the work; you only listened to what it wanted.";
        if (s.can === 0) return "The " + PLANTS[i] + ". Its soil is dry, and you have no water with you.";
        if (s.can === 1) return "The can is empty. There is a well in the yard.";
        s.pots[i] = (s.pots[i] + 1) % 4; blip(500 + s.pots[i] * 70, .1);
        if (s.pots.every((n, j) => n === WANT[j])) { s.bloom = true; redraw(true);
          return unlock("g", "For a moment nothing. Then every pot lets go at once: fronds unroll, the bean climbs its cane hand over hand, the cactus opens one astonished flower. Sap beads on the bench and you catch it in the jar. GREEN is back."); }
        return s.pots[i] === 0 ? "You tip the " + PLANTS[i] + "'s pot out to dry. It forgets, and waits." : "You give the " + PLANTS[i] + " a drink. That makes " + ["none", "one", "two", "three"][s.pots[i]] + "."; }]),
      ["bench", "The bench", "Seed packets, twine, a trowel worn to the shape of one particular hand."],
      ["door_back", "Back to the garden", () => go("garden")],
    ] },
  cliff: { name: "The Cliff", layers: () => ["cliff"],
    enter: s => s.seen.cliff ? "The cliff top, the lighthouse, steps going down." : "The lighthouse stands at the end of the path with its door ajar. Stone steps go down the cliff to a cove.",
    hots: [
      ["door", "Climb the lighthouse", () => go("lamproom", "One hundred and four steps. You counted.")],
      ["steps_down", "Down to the cove", () => go("cove")],
      ["signpost", "The signpost", "One arm says PRESS and points back to the house. The other says COVE and points at the edge of the cliff, cheerfully."],
      ["bench", "The bench", "A keeper's bench, worn smooth. A good place to watch weather arrive."],
      ["lighthouse", "The tower", s => s.lamp ? "Lit. It makes the whole evening feel looked after." : "A tall tower with a dark lamp at the top."],
      ["back", "Back to the house", () => go("yard")],
    ] },
  lamproom: { name: "The Lamp Room", layers: s => [s.lamp ? "lamproom__lit" : "lamproom"],
    enter: s => s.lamp ? "The lamp turns, slow and sure." : (s.seen.lamproom ? "The lamp room. The ring points to the " + GLYPHS[s.dial] + "." : "A great glass lamp, cold. On its pedestal is a brass ring with eight small pictures and a pointer that turns."),
    draw: (ctx, s) => hand(ctx, "lamproom", "g" + s.dial),
    hots: [
      ...GLYPHS.map((g, i) => ["g" + i, "Turn the ring", s => { if (s.lamp) return "The ring is warm now. Best left alone."; s.dial = i; blip(360 + i * 25, .12); return "You turn the pointer to the " + g + "."; }]),
      ["lamp", "The lamp", s => {
        if (s.lamp) return "Too bright to look at for long. You look anyway.";
        if (!s.matches) return "The wick is trimmed and ready. It wants a flame, and you haven't one.";
        if (s.dial !== 4) return "You strike a match. The wick catches, gutters and goes out. The lamp seems to want pointing at something first.";
        s.lamp = true; redraw(true);
        return unlock("y", "You strike a match. The wick takes it like a held breath let go, and the lens gathers the little flame into something enormous. Light pours out over the water. YELLOW is back."); }],
      ["stairs_back", "Back down", () => go("cliff")],
    ] },
  cove: { name: "The Cove", layers: s => [s.moon === 5 ? "cove__low" : "cove"],
    enter: s => s.moon === 5 ? (s.inks.b ? "The tide is far out. The grotto stands open." : "The sea has gone a long way out, as asked. Where there was water there is a dark doorway in the rock.") :
      "A small cove, full to the brim. Only the tip of a stone arch shows above the water at the far side.",
    hots: [
      ["grotto", "The grotto", s => {
        if (s.moon !== 5) return "Only the top of an arch shows. Whatever is in there is under a good deal of sea, and the sea is in no hurry.";
        if (s.inks.b) return "Shells and glass floats, glowing quietly. You took only what the jar would hold.";
        return unlock("b", "Inside, the rock is hung with mussel shells and old glass floats, and every one of them is full of the colour of deep water. You hold the jar under a slow drip and wait. It takes as long as it takes. BLUE is back."); }],
      ["crab", "A crab", "The crab raises one claw. It may be a greeting. You return it."],
      ["rockpool", "A rock pool", "A whole small sea, with its own weather."],
      ["water", "The water", s => s.moon === 5 ? "Wet sand, ribbed like the roof of a mouth, and the sea a long way off." : "High water. It slaps the rocks in an unhurried way."],
      ["back", "Back up the steps", () => go("cliff")],
    ] },
};
function pull(s) {
  if (s.printed) return go("broadside");
  if (!allInks()) return "The press is ready. The ink is not. " + (Object.values(s.inks).some(Boolean) ? "Some of the jars on the shelf are still empty." : "Four jars stand empty on the shelf.");
  if (s.seq.length < 4) return "The slab wants all four inks first, laid on in the order of the day. Touch the jars on the shelf.";
  if (s.seq.join("") !== "ygrb") { s.seq = []; return "You pull the bar. The colours muddy together into something like dishwater. You wipe the slab clean; there's no harm done. (The almanac has a verse about the order.)"; }
  s.printed = true; chime();
  return go("broadside", "You pull the bar. The press groans, bites, and lets go. You peel the sheet from the type.");
}
function hintFor(s) {
  if (s.printed) return "There's nothing left to solve. Wander. Look at things again now they have their colours.";
  if (!s.seen.pressroom) return "The door of the house is never locked.";
  if (allInks()) return "The almanac's second spread has a verse about the order of the day. Jars first, then the bar.";
  if (!s.seen.almanac1) return "There is an open book on the desk in the press room. It knows most things.";
  const todo = [];
  if (!s.inks.r) todo.push(!s.matches ? "The almanac says where the matches live." : s.stove < 1 && !s.wood ? "A range wants logs. There's a woodpile in the yard." : s.stove < 2 ? "Logs and matches belong together, in the kitchen." : "The kitchen card asks for something from the garden hedge.");
  if (!s.inks.g) todo.push(s.can === 0 ? "There is a watering can in the garden." : s.can === 1 ? "An empty can and a well are a short walk apart." : "The almanac lists what each seedling drinks. The pots on the bench are not in the same order as the list.");
  if (!s.inks.y) todo.push(!s.seen.starchart ? "The chart in the study shows which stars circle the one still star." : !s.matches ? "The lamp will want a match." : "Point the lamp's ring at the picture of those circling stars, then try the lamp.");
  if (!s.inks.b) todo.push(s.moon !== 5 ? "The almanac has a table of tides, moon by moon. The clock in the study can be set." : "The tide is out. The cove is below the lighthouse.");
  return todo[Math.floor(Math.random() * todo.length)];
}

// ---------------------------------------------------------------- drawing
const cv = document.getElementById("cv"), vis = cv.getContext("2d");
const off = document.createElement("canvas"); off.width = 800; off.height = 600;
const ctx = off.getContext("2d", { willReadFrequently: true });
const COL = { k: "#000000", w: "#ffffff", r: "#e01b24", y: "#f5d400", b: "#123db0", g: "#1e9b3c" };
const u32 = (r, g, b) => (255 << 24 | b << 16 | g << 8 | r) >>> 0;
const V = { r: u32(224, 27, 36), y: u32(245, 212, 0), b: u32(18, 61, 176), g: u32(30, 155, 60) }, BLACK = u32(0, 0, 0), WHITE = u32(255, 255, 255);
const DENS = { y: 0, g: .25, r: .5, b: .75 };          // how dark a missing ink prints
const B8 = (() => { let m = [[0, 2], [3, 1]]; for (let n = 0; n < 2; n++) { const s = m.length, o = [];
  for (let y = 0; y < s * 2; y++) { o.push([]); for (let x = 0; x < s * 2; x++) o[y].push(4 * m[y % s][x % s] + [[0, 2], [3, 1]][y / s | 0][x / s | 0]); } m = o; }
  return Float32Array.from(m.flat().map(v => (v + .5) / 64)); })();
const pics = {}; let inkAnim = {}, trans = null, prev = null, spots = false, raf = 0, started = false;
function loadAll() { const all = Object.entries(IMAGES).concat(Object.entries(PATCHES).map(([k, v]) => [k, v.src]));
  return Promise.all(all.map(([k, src]) => new Promise(res => { const im = new Image(); im.onload = () => { pics[k] = im; res(); }; im.onerror = res; im.src = src; }))); }
function drop(c, x, y, r, col) { c.fillStyle = "#000"; c.beginPath(); c.arc(x, y, r + 1.5, 0, 7); c.fill(); c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
function hand(c, scene, target) {
  const g = GEO[scene]; if (!g || !g.points.centre || !g.hot[target]) return;
  const [cx, cy, r] = g.points.centre, h = g.hot[target], tx = (h[0] + h[2]) / 2, ty = (h[1] + h[3]) / 2;
  const a = Math.atan2(ty - cy, tx - cx), L = r || Math.hypot(tx - cx, ty - cy) * .7, px = Math.cos(a + Math.PI / 2), py = Math.sin(a + Math.PI / 2);
  const tri = w => { c.beginPath(); c.moveTo(cx + px * w, cy + py * w); c.lineTo(cx + Math.cos(a) * L, cy + Math.sin(a) * L); c.lineTo(cx - px * w, cy - py * w); c.lineTo(cx - Math.cos(a) * 12, cy - Math.sin(a) * 12); c.closePath(); };
  c.lineJoin = "round"; c.strokeStyle = "#fff"; c.lineWidth = 5; tri(7); c.stroke(); c.fillStyle = "#000"; tri(7); c.fill();
  c.fillStyle = "#fff"; c.beginPath(); c.arc(cx, cy, 4, 0, 7); c.fill(); c.fillStyle = "#000"; c.beginPath(); c.arc(cx, cy, 2, 0, 7); c.fill();
}
function compose() {
  const sc = SCENES[S.scene];
  ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, 800, 600);
  for (const n of sc.layers(S)) { if (!n || !pics[n]) continue; const p = PATCHES[n]; ctx.drawImage(pics[n], p ? p.x : 0, p ? p.y : 0); }
  if (sc.draw) sc.draw(ctx, S);
  const id = ctx.getImageData(0, 0, 800, 600), d = new Uint32Array(id.data.buffer), now = performance.now();
  const prog = {}; let busy = false;
  for (const k of "ygrb") { if (!S.inks[k]) prog[k] = 0; else if (inkAnim[k]) { const p = (now - inkAnim[k]) / 2600; if (p >= 1) { delete inkAnim[k]; prog[k] = 2; } else { prog[k] = p; busy = true; } } else prog[k] = 2; }
  const need = "ygrb".split("").some(k => prog[k] < 2);
  if (need) for (let y = 0, i = 0; y < 600; y++) { const sweep = y / 600 * .6; for (let x = 0; x < 800; x++, i++) { const v = d[i]; if (v === BLACK || v === WHITE) continue;
    const k = v === V.y ? "y" : v === V.g ? "g" : v === V.r ? "r" : v === V.b ? "b" : null; if (!k) continue; const p = prog[k]; if (p >= 2) continue;
    const t = B8[(y & 7) << 3 | (x & 7)]; if (p > 0 && t * .4 + sweep < p) continue;
    d[i] = B8[((y + 3) & 7) << 3 | ((x + 5) & 7)] < DENS[k] ? BLACK : WHITE; } }
  return { id, d, busy };
}
function render() {
  raf = 0; const { id, d, busy } = compose(); let more = busy;
  if (trans && prev) { const t = (performance.now() - trans) / 420; if (t >= 1) { trans = null; } else { more = true; for (let y = 0, i = 0; y < 600; y++) for (let x = 0; x < 800; x++, i++) if (B8[(y & 7) << 3 | (x & 7)] >= t) d[i] = prev[i]; } }
  vis.putImageData(id, 0, 0);
  if (spots && started) { const g = GEO[S.scene]; vis.save(); vis.setLineDash([5, 4]); vis.lineWidth = 2;
    for (const [n] of SCENES[S.scene].hots) { const h = g && g.hot[n]; if (!h || (h[2] - h[0]) * (h[3] - h[1]) > 400000) continue; vis.strokeStyle = "#fff"; vis.strokeRect(h[0] + .5, h[1] + .5, h[2] - h[0], h[3] - h[1]); vis.lineDashOffset = 5; vis.strokeStyle = "#000"; vis.strokeRect(h[0] + .5, h[1] + .5, h[2] - h[0], h[3] - h[1]); vis.lineDashOffset = 0; } vis.restore(); }
  if (more) raf = requestAnimationFrame(render);
}
function redraw(fade) { if (fade) { prev = new Uint32Array(vis.getImageData(0, 0, 800, 600).data.buffer.slice(0)); trans = performance.now(); } if (!raf) raf = requestAnimationFrame(render); }

// ---------------------------------------------------------------- sound
let ac = null, sound = true;
function tone(f, t0, dur, vol = .06, type = "sine") { if (!sound) return; try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); const o = ac.createOscillator(), g = ac.createGain();
  o.type = type; o.frequency.value = f; g.gain.setValueAtTime(0, ac.currentTime + t0); g.gain.linearRampToValueAtTime(vol, ac.currentTime + t0 + .015); g.gain.exponentialRampToValueAtTime(.0005, ac.currentTime + t0 + dur);
  o.connect(g).connect(ac.destination); o.start(ac.currentTime + t0); o.stop(ac.currentTime + t0 + dur + .05); } catch (e) {} }
const blip = (f, d) => tone(f, 0, d || .1, .05, "triangle");
const chime = () => [523, 659, 784, 1047, 1319].forEach((f, i) => tone(f, i * .16, 1.4, .06));
const rustle = () => { tone(180, 0, .08, .03, "sawtooth"); tone(240, .05, .08, .02, "sawtooth"); };
const step = () => { tone(196, 0, .09, .04, "triangle"); tone(247, .09, .12, .04, "triangle"); };

// ---------------------------------------------------------------- interface
const $ = id => document.getElementById(id);
function say(t) { if (t != null) $("say").textContent = t; }
function hud() {
  $("where").textContent = SCENES[S.scene].name;
  $("inks").innerHTML = ""; for (const k of "ygrb") { const i = document.createElement("i"); if (S.inks[k]) { i.className = "on"; i.style.setProperty("--c", COL[k]); } i.title = INK[k] + (S.inks[k] ? " (found)" : " (missing)"); $("inks").append(i); }
  const items = []; if (S.can === 1) items.push("watering can, empty"); if (S.can === 2) items.push("watering can, full"); if (S.wood) items.push("an armful of logs"); if (S.matches) items.push("matches"); if (S.hips) items.push("a hatful of rosehips");
  $("pocket").innerHTML = '<span class="l">Carrying</span>'; if (!items.length) items.push("nothing yet");
  for (const t of items) { const c = document.createElement("span"); c.className = "chip"; c.textContent = t; $("pocket").append(c); }
}
function enter(scene, text) { const sc = SCENES[scene]; S.scene = scene; const e = typeof sc.enter === "function" ? sc.enter(S) : sc.enter; S.seen[scene] = true; say(text ? text + (e ? " " + e : "") : e); hud(); redraw(true); save(); }
function hit(ev) { const r = cv.getBoundingClientRect(), x = (ev.clientX - r.left) * 800 / r.width, y = (ev.clientY - r.top) * 600 / r.height, g = GEO[S.scene];
  for (const h of SCENES[S.scene].hots) { const b = g && g.hot[h[0]]; if (b && x >= b[0] && x <= b[2] && y >= b[1] && y <= b[3]) return h; } return null; }
function act(h) { if (!h) { say("Nothing in particular there."); return; }
  const a = h[2], r = typeof a === "function" ? a(S) : a;
  if (r && r.go) { step(); enter(r.go, r.say); } else { say(r); hud(); redraw(false); save(); } }
cv.addEventListener("click", ev => { if (started) act(hit(ev)); });
cv.addEventListener("mousemove", ev => { if (!started) return; const h = hit(ev); cv.style.cursor = h ? "pointer" : "default"; $("hover").textContent = h ? h[1] : ""; });
cv.addEventListener("mouseleave", () => { $("hover").textContent = ""; });
let kb = -1;                                             // keyboard: Tab-less cycling with arrow keys, Enter to act
cv.addEventListener("keydown", ev => { if (!started) return; const hs = SCENES[S.scene].hots.filter(h => GEO[S.scene] && GEO[S.scene].hot[h[0]]);
  if (ev.key === "ArrowRight" || ev.key === "ArrowDown") { kb = (kb + 1) % hs.length; $("hover").textContent = hs[kb][1]; ev.preventDefault(); }
  else if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") { kb = (kb - 1 + hs.length) % hs.length; $("hover").textContent = hs[kb][1]; ev.preventDefault(); }
  else if ((ev.key === "Enter" || ev.key === " ") && kb >= 0 && hs[kb]) { act(hs[kb]); kb = -1; ev.preventDefault(); } });
$("hint").onclick = () => say(hintFor(S));
$("spots").onclick = e => { spots = !spots; e.target.setAttribute("aria-pressed", spots); e.target.textContent = spots ? "Hide places" : "Show places"; redraw(false); };
$("snd").onclick = e => { sound = !sound; e.target.setAttribute("aria-pressed", sound); e.target.textContent = sound ? "Sound on" : "Sound off"; };
$("restart").onclick = () => { $("confirm").hidden = false; };
$("no").onclick = () => { $("confirm").hidden = true; };
$("yes").onclick = () => { $("confirm").hidden = true; S = fresh(); inkAnim = {}; save(); begin(); };
function begin() { started = true; $("title").hidden = true; enter(S.scene); cv.focus({ preventScroll: true }); }
$("begin").onclick = () => { S = fresh(); inkAnim = {}; begin(); };
$("cont").onclick = () => begin();
function start() { const had = load(); loadAll().then(() => { if (had && (S.seen.yard || S.scene !== "jetty")) $("cont").hidden = false; hud(); say(""); const keep = S.scene; if (!started) { const s2 = S; S = Object.assign(fresh(), { inks: s2.inks }); render(); S = s2; S.scene = keep; } }); }
window.claude && window.claude.hot && window.claude.hot.ready ? window.claude.hot.ready(start) : start();

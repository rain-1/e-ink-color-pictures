# Kickoff prompt for the GBA game

Paste this as the first message of a Claude Code session started in a new, empty folder
on the Linux computer.

---

I want you to design and build a complete, original Game Boy Advance game, and lead the
whole thing yourself.

Background: in an earlier session you made me an e-paper art series and then a
HyperCard-style exploration game called "The House of Six Inks", and I loved both. If
the repo `rain-1/e-ink-color-pictures` (branch `claude/dreamy-einstein-l03398`) is
available, read its `memory.md` and `game/README.md` first for context and for the taste
notes. This new game is a completely new thing: not Six Inks, not a retelling, and not
limited to six colours. Use the GBA's full colour.

What I care about: beautiful, detailed art in your own style; a world to explore and get
lost in; a story that unfolds through play; things that have to be learned and
understood; cozy and hopeful rather than grim. I grew up on HyperCard and Myst-style
games.

How to work:
- You are the lead. Coherence matters more to me than speed, so do as much as you like
  yourself; use subagents only where a tight brief makes that safe.
- Start by proposing two or three directions for the game and let me pick. Then write a
  design document before building anything large.
- First technical step: install a toolchain and prove that a ROM builds and runs in
  mGBA. Look at the screen yourself (screenshots from the emulator) rather than assuming.
- I will play in an emulator first, but later on real hardware: a flash cart, or a
  cartridge PCB I fabricate. So build it hardware-correct from the start: valid header
  and checksum, a real save type chosen early, a ROM size budget, nothing that only
  works in emulators.
- Work in stages and show me something playable at each one.

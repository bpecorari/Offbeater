# To do

## Ideas
- **Open decisions (Dec 23)**, talked through but not built:
  - **The name** of the app.
  - **Fill energy from the Energy slider?** (low energy -> soft fills); fills are independent of the cards today.
  - **Tension rule exception** for the Phrygian cadence 2nd -> Leading tone -> root (blocked today).
  - **Gravity card** barely changes the root share (85% -> 88%) since it measures leaps: redefine it (range?) or merge it.
  - **Vary the double hits vs the phrase echo**: the rule changes an echoed double hit, so echoes repeat a bit less.
  - Bigger ideas from the review: root change per phrase (the bass following chords), a rolling KBBB rhythm mode, a pre-drop cut, per-16th velocity.
- **Smarter chaos** (partly done: chaos in Simple mode, one dice with an Energy slider). Still open:
  - draw from "recipes" (root strong with one detail, octave jump on beat 3, double hit at the end) instead of loose chips;
  - keep the root on top in at least 3 of the 4 beats in full chaos too;
  - a budget of 1-2 effects per line in full chaos;
  - ~~a chaos amount slider~~ (done: the Energy slider next to the single dice).
- **Arrangement export**: intro with body only, bass entry, break and return, instead of one loop.
- **Line link**: the whole setup in the URL, so whoever opens it hears the same line.
- **A/B** between the current and the previous line; solo/mute per layer.
- **Learn from 👍/👎**: nudge the weights towards what the user likes.
- **Subgenre profiles** (Full on, Night, Progressive, Tribal).
- **Short fill** (one beat: roll or stutter on beat 4, kick on beat 3 kept).

## Done
- Velocity / accents (Off, Groove, Strong), in the MIDI and in the preview.
- Drag Line / Dive / Body out as MIDI (Chrome and Edge).
- Gravity by leap (the octave counts as the same note); the same note at most twice in a row; notes-on-top limit follows Gravity.
- Fill types in both modes; F menu on fill bars; the musical rules in one group.
- The motif is retired: phrase echo (first half drawn, second half echoes it, TUNE.echoChange); Motif variation removed.
- Simple dives drawn bar by bar (more at phrase starts, never two bars in a row); fixed positions stay for Advanced.
- Fills every 2/4/8/16 bars or end of loop, with a fill Energy (soft/mixed/strong); Phrase back in Settings.
- Density card (Simple): rests on beats 2-4 for air; Energy goes the other way (Calm leaves more gaps).
- The 3rd is an Advanced-only chip (Simple Color and the dice never use it); Color is the 7th and the Leading tone.

## Refactoring
Done (Dec 2026): one output chain for live and offline audio (`buildOut`, `withContext`); the 3rd and 7th follow the scale through getters (no more `applyScale()` mutation); a `TUNE` table for the by-ear numbers; ESLint and Prettier (`npm run lint`, `npm run format`); dead code removed.

Still open:
- A pure generator `generate(config, seed)` that does not read the global state (today it reads `st` in the rules and draw functions).
- **Approved (Dec 23):** one beat format, e.g. `{type, interval, articulation}`, instead of numbers, strings and objects. Decision: no backward compatibility needed — old saved lines and seeds may change or be dropped.
- TypeScript and CI.

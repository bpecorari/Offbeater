# To do

## Ideas
- **Open decisions (Dec 23)**, talked through but not built:
  - **The name** of the app.
  - **Fill energy from the Energy slider?** (low energy -> soft fills); fills are independent of the cards today.
  - **Tension rule exception** for the Phrygian cadence 2nd -> Leading tone -> root (blocked today).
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
- Fills every 2/4/8/16 bars or end of loop, with a fill Strength (soft/mixed/strong); Phrase back in Settings.
- Density card (Simple): rests on beats 2-4 for air; Energy goes the other way (Calm leaves more gaps).
- Gravity card removed from Simple (fixed at medium there); Riff setting (Free/Loose/Tight/Locked, in Settings) for the phrase echo and riff; Vary the double hits only looks 2 beats back.
- The 3rd is an Advanced-only chip (Simple Color and the dice never use it); Color is the 7th and the Leading tone.
- Simple Movement (Dec 24): beat 1 never gets the 2nd (root, octave or a dive with the kick); levels 2-3 lean on the octave more than the 2nd. Wild: root share 71% -> 74%, runs of 3+ beats away in 39% -> 25% of lines, movement unchanged. A hard "max 2 beats away" rule was considered and left out (too blocking).
- UI review (Dec 24): short status line with the full text in its tooltip; open/closed phrase lock; Undo/Redo dim when empty; Energy arrow keys apply once; No fill in the F menu; saved lines with delete, no duplicates, 24 max; phones: sticky bar in two rows, press and hold for tooltips; piano roll is one tab stop (arrows move inside, focus survives redraws, popover and fill menu return focus); Body is a switch; h1 and main landmarks.

- Mood replaces Lead scale (Dec 24): Morning (whole-step 2nd), Psy (half-step 2nd, default), Dark (Psy + tritone as passing note and dive start). Research (≈50 sources): a psy bass is a root pedal with neighbours, the scale only picks the 2nd; Phrygian dominant / harmonic minor added nothing useful in the bass. Dives → Glides, Bends → Slides. Colour notes rebalanced (Wild: 2nd ~38%, 5th ~30%, b7 ~26%, LT ~7% of the colour notes; double hits favour the octave flick); a 2nd rarely follows a 2nd; glides lean to phrase starts (same amount). "Gap on beat 4" fill renamed "cut on beat 4" (it is the pre-drop cut).

## Refactoring
Done (Dec 2026): one output chain for live and offline audio (`buildOut`, `withContext`); the 3rd and 7th follow the scale through getters (no more `applyScale()` mutation); a `TUNE` table for the by-ear numbers; ESLint and Prettier (`npm run lint`, `npm run format`); dead code removed.

Done (Dec 24): golden test (60 fixed lines, MIDI events hashed; `tools/golden.py` rewrites it) and a CLI runner (`tools/test.py`); checks independent of their order; old-save migration and the variation layer removed (chips are `{k, w}`); bare `'dive'`/`'fill'` beats and long dive/rise fills removed; `slideOf`/`ivOf` beat helpers; unused and repeated CSS cleaned (screenshots pixel-identical).

Still open:
- A pure generator `generate(config, seed)` that does not read the global state (today it reads `st` in the rules and draw functions).
- **Approved (Dec 23):** one beat format, e.g. `{type, interval, articulation}`, instead of numbers, strings and objects. Decision: no backward compatibility needed — old saved lines and seeds may change or be dropped.
- TypeScript and CI.

# To do

## Ideas
- **Smarter chaos** (partly done: the Mild chaos button and chaos in Simple mode). Still open:
  - draw from "recipes" (root strong with one detail, octave jump on beat 3, double hit at the end) instead of loose chips;
  - keep the root on top in at least 3 of the 4 beats in full chaos too;
  - a budget of 1-2 effects per line in full chaos;
  - ~~a chaos amount slider~~ (done: the Energy slider next to the single dice).
- **Arrangement export**: intro with body only, bass entry, break and return, instead of one loop.
- **Line link**: the whole setup in the URL, so whoever opens it hears the same line.
- **A/B** between the current and the previous line; solo/mute per layer.
- **Learn from 👍/👎**: nudge the weights towards what the user likes.
- **Subgenre profiles** (Full on, Night, Progressive, Tribal).
- **Short fill for the small ending** (one beat: roll or stutter on beat 4, kick on beat 3 kept).
- **Hear an ending** (▶ on the ending chips, like the beat chips).

## Done
- Velocity / accents (Off, Groove, Strong), in the MIDI and in the preview.
- Drag Line / Dive / Body out as MIDI (Chrome and Edge).

## Refactoring
Done (Dec 2026): one output chain for live and offline audio (`buildOut`, `withContext`); the 3rd and 7th follow the scale through getters (no more `applyScale()` mutation); a `TUNE` table for the by-ear numbers; ESLint and Prettier (`npm run lint`, `npm run format`); dead code removed.

Still open:
- A pure generator `generate(config, seed)` that does not read the global state (today it reads `st` in the rules and draw functions).
- **Approved (Dec 23):** one beat format, e.g. `{type, interval, articulation}`, instead of numbers, strings and objects. Decision: no backward compatibility needed — old saved lines and seeds may change or be dropped.
- TypeScript and CI.

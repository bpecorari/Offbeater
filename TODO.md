# To do

## Ideas waiting for a decision
- **Velocity / accents** (MIDI is always velocity 100 today). Options: keep fixed; optional accents (second note of the Double hit, start of phrase); velocity per chip.

## Refactoring (plan to be approved before starting)
- Split the code into theory, generator, audio, midi, storage and ui, still building a single `index.html`.
- Make the generator pure: `generate(config, seed)` without reading the global state.
- One beat format, e.g. `{type, interval, articulation}`, instead of numbers, strings and objects.
- Stop `applyScale()` from mutating `NOTES`, `CHIPS` and `DH_SECOND`.
- Pass the audio context as a parameter instead of swapping the global `ctx` in `renderLayer()`.
- Remove dead code after confirming it is unused (`.knob` CSS, the `only` parameter of `midiFile`, `const p` in `generate`).
- Clearer names, shorter lines.
- Evaluate TypeScript, ESLint, Prettier and CI.

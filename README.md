# OBW Lead Lab

The Lead and Acid generators that lived in Offbeat Beginner's Workbench (Offbeater) in December 2026, kept here
after they were taken out of the bass tool.

- `docs/APRENDIZADOS.md` — what works, what does not, the numbers, and how the Acid "Follow the bass" works
  (Portuguese).
- `docs/HISTORY.md` — the 11 rounds as they were logged in the Workbench TODO.
- `docs/research/` — the research report "Geradores de melodia para leads" and its notes.
- `app/index.html` — the whole Workbench at the last commit that had the synths (open it in a browser; Lead
  type, Lead scale, Follow the bass / Free in the Synths panel).
- `engine/` — the extracted code: `synth-events.js` (scales, lead types, scoring, acid) and `synth-audio.js`
  (voices, throw and ping-pong echoes, scheduling). Reference only: it depends on the Workbench (seeded random,
  the bass events, the audio context).
- `samples/` — rendered examples (16 bars at 145 BPM): `tipos/` the last Call & Response and Microphrases
  examples with their scores (`partituras.txt`), `round7/` the round-7 samples, and score dumps of 30 seeds.
- `tools/` — the Playwright scripts that rendered the samples and the metric scripts (they expect the app served
  locally; paths inside point at the old working folders).

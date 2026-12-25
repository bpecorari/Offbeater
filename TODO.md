# To do

## For the user
- Delete the public branch `lead-lab` on GitHub (github.com/bpecorari/Offbeater/branches); the Lead and Acid work is in OBW-Lead-Lab.zip, to move into a private repo OBW-Lead-Lab when it exists.

## Ideas
- **Open decisions**, talked through but not built:
  - **Turnaround strength from the Energy slider?** (low energy -> soft turnarounds); turnarounds are independent of the controls today.
  - **Tension rule exception** for the Phrygian cadence 2nd -> Leading tone -> root (blocked today; it would come up about once in 4000 beats).
  - **Octave twice in a row**: today "Stay close to the root" counts octave-octave as the same note on top twice and "Don't repeat a note" blocks three; full on uses octave runs. A musical change, to try by ear.
- **Teaching mode** (later): build a bassline step by step with the user (root pulse, then movement, colour, slides, glides, turnaround), explaining each step, instead of only generating it whole.
- **From the Dec 24 review (improvements, to choose):**
  - loop the selected bar or phrase;
  - mute/solo per layer; A/B with the previous line;
  - share link (the whole line in the URL, about 1.4 KB);
  - legato and "All" drag, unique file names for edited lines;
  - note length (tight / normal / long).
  - (the user passed on these for now, Dec 24.)
- **Root change per phrase (AABC / ABAB)**: investigated, not now. Easy way: notes are stored relative to the root and glides stay inside the bar, so a per-bar shift added in events() / reese / labels / playsLower would do it (all A = today, seeds kept).
- **Smarter chaos** (partly done: the Energy slider and the face). Still open:
  - draw from "recipes" (root strong with one detail, octave jump on beat 3, double hit at the end) instead of loose chips;
  - keep the root on top in at least 3 of the 4 beats in full chaos too;
  - a budget of 1-2 effects per line in full chaos.
- **Arrangement export**: intro with the reese only, bass entry, break and return, instead of one loop.
- **Learn from 👍/👎**: nudge the weights towards what the user likes.
- **Subgenre profiles** (Full on, Night, Progressive, Tribal).
- A rolling KBBB rhythm mode (not the user's style; only if asked).

## Done
- Velocity / accents (Off, Groove, Strong), in the MIDI and in the preview.
- Drag Line / Glide / Reese out as MIDI (Chrome and Edge).
- Gravity by leap (the octave counts as the same note); the same note at most twice in a row; notes-on-top limit follows Gravity.
- Turnaround types in both modes; T menu on turnaround bars (with No turnaround).
- The motif is retired: phrase echo (first half drawn, second half echoes it, TUNE.echoChange); Motif variation removed.
- Simple glides drawn bar by bar (more at phrase starts, never two bars in a row, nor across the loop seam); fixed positions stay for Advanced.
- Turnarounds every 2/4/8/16 bars or end of loop, with a Strength (soft/mixed/strong); Phrase in Settings.
- Density (Simple): rests on beats 2-4 for air; Energy goes the other way (Calm leaves more gaps).
- Gravity card removed from Simple (fixed at medium there); Riff (Free/Loose/Tight/Locked, in Settings) for the phrase echo and riff; Vary the double hits only looks 2 beats back.
- The 3rd is an Advanced-only chip, always an octave up; the "No low 3rd after the root" rule is gone.
- Simple Movement (Dec 24): beat 1 never gets the 2nd; levels 2-3 lean on the octave more than the 2nd. A hard "max 2 beats away" rule was left out (too blocking).
- UI review (Dec 24): short status line; open/closed phrase lock; Undo/Redo dim when empty; Energy arrow keys apply once; saved lines with delete, no duplicates, 24 max; piano roll is one tab stop; Reese is a switch; h1 and main landmarks; note names over the notes; legend under the grid; chevron accordions with a lighter open band; Rules accordion.
- Mood replaces Lead scale (Dec 24): Morning (whole-step 2nd), Psy (half-step 2nd, default), Dark (Psy + tritone as passing note and glide start; the tritone is Dark's alone). Research (≈50 sources): a psy bass is a root pedal with neighbours, the scale only picks the 2nd. Colour notes rebalanced (Wild: 2nd ~40%, 5th ~29%, b7 ~25%, LT ~6% of the colour notes; double hits favour the octave flick); a 2nd rarely follows a 2nd; glides lean to phrase starts.
- Slides and ups land on the root or the 5th; whole-step scoops start on Mood notes; the octave drop falls to the 5th.
- One random stream per bar and stage: turning turnarounds off (or any change in one bar) leaves the other bars as they were.
- Bars: 8 or 16 (32 removed).
- Lead and Acid (Dec 24-25, 11 rounds): the experimental synths were taken out on Dec 25 so the tool stays about the bass. Everything (code, the last full app, what worked and what did not, the research report, samples, metric scripts, how the Acid "Follow the bass" works) is in OBW-Lead-Lab.zip, sent to the user on Dec 25 (docs/APRENDIZADOS.md inside); to move into a private repo OBW-Lead-Lab when the user creates it.
- Name (Dec 24): Offbeat Beginner's Workbench; exported files start with OBW_ (the repo stays bpecorari/Offbeater; internal names, saved lines and window.offbeater unchanged).
- Minor 7th (Dec 24): Simple's Color leans the 7th to beat 4 (into the next kick), less on beat 3; new rule "Reach the 7th from above" (a preference: the 7th more often after the octave, less as a leap up from the root; nothing in high keys, where it plays below the root). Totals about the same (Color 1 145 -> 146, Color 2 393 -> 413, Color 3 732 -> 645); oct > b7 > root is now the most common path.
- Turnarounds in the offbeat language (Dec 24): 16th roll, gallop and 32nd stutter removed; 8ths, octave stairs, walk and call and answer redone in 8th notes; new: descent (8ve, b7, 5th, 2nd into the kick), offbeat doubles, on the beat, long note. 12 types, none with a run of 16ths (checked by a test).
- Riff (Dec 24): a mirrored glide comes back exactly (same depth, shape, rise) in Tight and Locked; in Free and Loose it is redrawn only as often as an echo changes. Identical pairs: Tight 10% -> 100%, Locked 9% -> 100%, Loose 18% -> 86%, Free 15% -> 74%; number of glides unchanged.
- Tests (Dec 24): 76 checks (88 on Dec 25); new ones for locks, redo/history cap, sanitize ranges, MIDI octave/bend resets/no empty Glide, no WAV/Turnover leftovers, and playback (tools/test.py: next-bar change, BPM change). Mutation run: 13 of 13 planted bugs caught.
- MIDI for Ableton (Dec 24): no empty Glide track, no bend-range CCs (±12 is set on the synth), bend points only where the value changes (40% fewer; Dec 25: no repeated 0 after a bend, no bend at all in tracks that never bend) with flat runs kept and a 0 one tick before a note that starts bent, file names with the MIDI octave, README without empty glide lines.
- WAV export removed: the zip has only the MIDI (Dec 24).
- Phone layout removed: desktop browser only (Dec 24).
- Preview: a change is heard from the next bar (the bars scheduled ahead are taken back and scheduled again; was 1-2.5 s late).
- Names (Dec 24): Dives -> Glides, Bends -> Slides, Body -> Reese, export layers Line / Glide / Reese, Fills -> Turnaround (was Endings, then Turnover, for a moment), "Rises at the end" -> "Up at the end".
- Review fixes (Dec 24): locked bars no longer copy their glides into the echo; Mood keeps preset/edited chips; sanitize rejects built-in names; turnaround menu safe on undo; slid Leading tones follow the resolve rule; undo keeps the Backing; shortcuts after a slider; saved song root must match the key.
- Review after the synths left (Dec 25, 5 agents: leftovers, audio, state, MIDI/docs, UI): a tempo change no longer regenerates the line (it threw away re-rolled and edited bars); a key change still regenerates in the new key (transposing was tried and reverted: in keys from A# up the engine picks its register per key, so 23 of 80 transposed lines differed from the engine's own line; locks keep bars across a key change); locks go into the history; the bar already scheduled follows keepLow / mode / rules / seed changes; stop lets go of the whole output chain; the playhead stays when the bar count shrinks; README.txt legato and glide wording fixed, scoops line only when present; the preview box is now Drums; Glide/Reese drag chips dim when empty; texts (Reese, Turnaround, 'any melody'). Kept on purpose: switching Simple/Advanced does not regenerate (it would throw away re-rolls and edits too), isTurnBar stays in the API.
- Review round 3 (Dec 25, 5 agents: UI, code, engine, preview vs MIDI, tests by mutation): preview, MIDI and piano roll match note by note (380 lines); MIDI bend holds a bent ending to the note-off and resets after it (Ableton slid back up to 8.4 semitones in the last ticks); dragged parts named _bend; turnaround Strength works (contrast is a weight, Soft 33% -> 66% soft, Strong 46% -> 57% strong, only turnaround bars change); the loop's last turnaround differs from its first; a slid 2nd counts as a 2nd for 'two tensions'; Generate with every bar locked does nothing; Play twice while starting stops; a refused save says so; drag chips off use .dis (not the dashed .off); rises-only info line; texts (Riff tip with Loose, Simple popover, Energy aria-valuetext, BPM limit message, first-visit hint). 88 checks; mutation: the new checks catch H3/H4 (undo), H7 (re-roll phrase), S6 (validSong key). Not changed on purpose: a glide on bar 1 after a locked bar-16 glide (only when bar 16 is locked: never in a plain Generate, 0 of 1600), Advanced Leading tone before a silence turnaround, three redundant guards (kept as guards). Not covered yet: preview scheduling checks without audio, dive shape check, Lock all / Copy / presets.
- Final audit (Dec 25, 9 agents: security, engine vs texts, MIDI/zip with outside tools, UI/accessibility, audio/performance, and four on code quality: dead code and repo, clarity, a newcomer making real changes, JavaScript traps). Solid: 0 rule breaks in 2,400 Simple lines, 2,000 MIDI files and 40 zips valid, no timing drift, no leaks, no dead code. Fixed: saved data can no longer inject HTML (popover escaped, logs checked, whole-number beats, own-key dive shapes, saved lines capped); Undo during a keyboard Energy change; Stop fades and the audio thread rests; Play stops cleanly on an error; late ticks play; generate(null) and locked phrase starts; rules judge the notes heard (double hits) and keep low covers turnarounds; clap tail; Presets removed (Saved lines only); texts that overstated (Riff Locked, Accents, Energy, rises, fixed positions, Gravity); zip README in ASCII, dated entries, Reese without 'bend'; keyboard (focus kept, Esc, Tab out of the popover, sticky bar), the Turnaround switch out of the summary, Simple sliders one Undo step; one table for turnarounds and ⚙ choices, EVENT_KEYS, an explicit turnaround-note flag, the bend reset from the next note, TUNE holds the by-ear numbers, section headers, glossary, README how-tos, golden --diff, npm test, lockfile; 95 checks, each new one fails when its fix is reverted. Left: velocities of locked bars follow the seed (notes stay), requeued bars leave their old oscillators to stop on their own, a double hit's step can touch the low 3rd (said in the README).

## Refactoring
Done: one output chain (`buildOut`); a `TUNE` table for the by-ear numbers; ESLint and Prettier (`npm run lint`, `npm run format`); old-save migration and the variation layer removed (chips are `{k, w}`); `slideOf`/`ivOf` beat helpers; one `LAYERS` table for the export parts; unused and repeated CSS cleaned.

Tests: golden of 60 lines + 8 MIDI files hashing only what is heard (`tools/golden.py` rewrites it); CLI runner `tools/test.py` (free port); checks independent of their order; the run always restores the user's saved data.

Still open (from the Dec 24 code review):
- Defaults read only from `DEF` (`END_DEF` and `fillLast` copy `DEF.end`). Done Dec 25: `FILL_TYPES` (turnarounds) and `CC_OPTIONS` (⚙ choices) are single tables, checked by tests.
- A `kindOf(x)` dispatcher, then the articulation folded into the beat (today `bar[4]`), then one beat format (approved: no backward compatibility needed).
- Small helpers: `place()`, `dhAlternatives()`, `redrawBeat()`, `newSeed()`, named RNG stages; a `commit()` for UI actions (push history, change, redraw, save, say).
- An explicit `fromMacros` flag instead of comparing the chips with the controls (`macrosMatch()`).
- A pure generator `generate(config, seed)` (cheapest route: an `engine(st)` closure); file reordered by layer first.
- TypeScript (or `// @ts-check` with a JSDoc type for `st`, to catch a stale key) and CI (it could just run `npm test`). Lint and format do not cover `tests/test.html` yet.
- Split the longest functions (`draw`, `fixAll`, `generate`, `events`, `mildChaos`, `buildMacros`, `midiFile`, `sanitize`): the audit of Dec 25 has a suggested split for each.

# To do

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
  - note length (tight / normal / long), turnaround strength from Energy.
  - (the user passed on these for now, Dec 24.)
- **Root change per phrase (AABC / ABAB)**: investigated, not now. Easy way: notes are stored relative to the root and glides stay inside the bar, so a per-bar shift added in events() / synths / reese / labels / playsLower would do it (all A = today, seeds kept).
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
- UI review (Dec 24): short status line; open/closed phrase lock; Undo/Redo dim when empty; Energy arrow keys apply once; saved lines with delete, no duplicates, 24 max; phones: sticky bar in two rows, press and hold for tooltips; piano roll is one tab stop; Reese is a switch; h1 and main landmarks; note names over the notes; legend under the grid; chevron accordions with a lighter open band; Rules accordion.
- Mood replaces Lead scale (Dec 24): Morning (whole-step 2nd), Psy (half-step 2nd, default), Dark (Psy + tritone as passing note and glide start; the tritone is Dark's alone). Research (≈50 sources): a psy bass is a root pedal with neighbours, the scale only picks the 2nd. Colour notes rebalanced (Wild: 2nd ~40%, 5th ~29%, b7 ~25%, LT ~6% of the colour notes; double hits favour the octave flick); a 2nd rarely follows a 2nd; glides lean to phrase starts.
- Slides and ups land on the root or the 5th; whole-step scoops start on Mood notes; the octave drop falls to the 5th.
- One random stream per bar and stage: turning turnarounds off (or any change in one bar) leaves the other bars as they were.
- Bars: 8 or 16 (32 removed).
- Synths (Dec 24): the Pluck became a half-time Lead in the offbeat / progressive way (2-5 longer notes a bar, 2-bar call and answer, two octaves above the root, inside one octave, always on the root); Follow the bass is for the Acid only; the Acid stays inside one octave (12% of its notes went a third octave up).
- Lead melody (Dec 24): built like a catchy melody (research: Jakubowski et al. 2016 on earworms; songwriting guides): one rhythm (3-4 notes, one long) and one 3-4 note motif with a single leap from the seed; 4-bar phrase state / repeat (ends open) / vary (same rhythm, higher or lower) / resolve (long root); the turnarounds change only the varied bar.
- Lead scale (Dec 24): the Lead and the Acid have their own scale (Minor pentatonic by default, Natural minor, Dorian, Phrygian, Phrygian dominant) on the root of the key; the bass keeps the Mood. The motif is built by function (anchor root/5th, the scale neighbour, a leap inside the octave); the Acid snaps into that scale.
- Lead life, phase 1 (Dec 24, from a panel of 4 music agents): the first phrase is the hook as it is; later phrases may put the scale's colour note on a long note; bars 9-16 answer with one surprise per phrase (anticipation, higher peak, dropped note, delayed resolution) and rare ornaments (passing note, grace); pickups into the next phrase; the repeat bar always ends open and the cadence lands by step; dynamics per role (repeat softer, variation stronger, ghosts); the accent opens the filter; the kick ducks the lead less. 16-bar loop: 9.6 different bars (was 4.3), 6.3 rhythms (was 1.9). Phase 2 done (glide, breathing, delay throws).
- Lead space and chromatic approach (Dec 24): Lead space Sparse / Medium (default) / Busy: bars 2 and 3 of each phrase may play only their first note or nothing (hook and cadence always play); sounding time 44% / 53% / 71% (was 71%). About one chromatic approach per 8 bars from the second phrase on: a 16th half a step below (sometimes above) a scale note, outside the scale, resolving at once.
- Lead round 3 (Dec 24, second music panel): phrase forms per 16 bars (F full / H hook bar only / O silent, phrase 1 never silent, the last phrase always closes) with a delay throw (its own longer echo, about 1.5 bars) on the last note before silence and a lone pickup to come back; 16th vocabulary (pluck rhythms in ~40% of seeds, the hook's 'da-dum' signature, echo-feeding turns in the 'head' bars, a run filling the leap in bar 15, 3-note pickup runs); a real melody (root/5th/octave-only motifs get the colour note); smooth leaps (no jump over an octave inside a figure, a 5th at most after an octave); cadence kinds (full closes the 16 bars, half before a silence, anticipated, turn, deceptive). Sounding Sparse 33% / Medium 49% / Busy 62%; 16th pairs 8% -> 22-27%; lead on a bass onset 36% -> 29%; jumps over an octave 46 -> 13 (Busy, 150 seeds).
- Lead round 4 (Dec 24, third panel: public-domain melodies, famous trance hooks described by public sources, implied harmony): implied progression per phrase over the root pedal (i, X, Y, cadence; A A B A over 16 bars) with strong notes on chord tones; melodic sequences; Harmonic minor lead scale (now the default, V before the cadence); stepwise motif shapes and leap recovery (steps 52% -> 62%, leaps 32% -> 21%, Natural minor); the B phrase (bars 9-12) climbs 1-2 scale steps and always plays; cadence plan open / closed / deceptive / closed; strong-beat tension resolving a step down; a glide into a held note reached by a step up (about 1.2 per 16 bars); the lead filter opens over 16 bars.
- Lead round 5 (Dec 24): odd cells (about a third of the seeds: a cell of 5 or 7 16ths runs across the bar lines through bars 1-3, the motif goes there and back through it, the cadence puts the one back); chromatic approaches moved to the 16th before a strong beat (beats 2-4 or the next bar's one), always onto a chord note of the implied harmony, never in bar 5 (the hook comes back clean); bar-line leaps closed (inside the phrase above a 3rd, between phrases above a 5th): leaps 22% -> 20%, leaps across the bar line about -50%, leaps over an octave about -70%.
- Lead round 6 (Dec 24): scales cut to the psytrance ones (Phrygian dominant, now the default; Phrygian; Harmonic minor); tension and resolution over the root drone (root, 3rd and 5th rest, every other note resolves by step within two notes; phrases, held notes and throws end on a rest, a held tension note becomes an appoggiatura); chromatic approaches only from half a step below, into a rest, in the cadence bar that closes 8 bars, never the other 3rd. Phrygian dominant: phrase ends on tension 57% -> 2%, unresolved tension 69% -> 2%, throws on tension 27/93 -> 0.
- Lead round 7 (Dec 25, three analysts on 30 patterns): no silent phrases (Sparse may leave bars 2-3 of one phrase to the echo: at most 2 empty bars in 16); 'head' bars play a 3-note turn and never cut an odd cell; a climax in bar 10 or 11, a minor 3rd or more above bars 1-8 (up to the 3rd of the next octave), left by steps down; inner cadences land on different steps (6, 8, 10); the last bar approaches the root from the flat 2nd, 7th, 3rd, 5th or (Phrygian dominant) the step and a half; only the root and the 5th hold or end a line (the 3rd is colour); no more than two equal notes in a row, no x-y-x-y beyond three notes, no tritone / 7th / over-octave leap, the octave only from the root; bar 13 and a repeat equal to its hook bar vary their last note. Measured on 30 patterns: empty bars 1.6 -> 0.2, answer bars under 3 notes 42 -> 3, climax 8/30 -> 20/30, tritones and major 7ths 1.5 -> 0.7.
- Open from round 7: steps fell (46% -> 40%) and leaps rose (24% -> 26%); 10 of 30 still miss the climax (bars 1-8 already reach A#3); root share 32%.
- Lead round 8 (Dec 25, after the research report "Geradores de melodia para leads"): the lead engine rewritten around lead types (Lead space removed; the tool stays about the bass, so one Lead control only). Shared base: the drone is the harmony (no implied chords), rest notes root/5th/3rd, holds on root/5th, a 3+3+2 accent layer apart from the notes, slips (one note changes) in repeats, 8 candidates per seed scored on resolution, steps, ugly intervals, range, climax and the final root. Call & Response: the call is written once (idea + sequence, travelling to an apex), the response in the other register, A (open) A' (closed) B (call higher, climax) A'' (last approach to the root). Microphrases: 1-bar arpeggio on a ladder of rest notes with an octave accent, an air bar with an optional pickup, a 3/16 ping-pong echo on every note. Measured on 30 seeds, Call & Response vs round 7: steps 40% -> 46%, leaps 26% -> 9%, directed runs 3.9 -> 5.6, root + 5th 57% -> 41%.
- Lead round 9 (Dec 25): Call & Response bars are joined from two half-bar cells (12 cells, 44 different call rhythms in 100 seeds instead of 8; the response keeps the first half and changes the second); an accent pattern per seed (not always 3+3+2); a hook event per motif (octave leap, flat-2nd grind, step and a half C-A, held peak, a note struck again, a drop) that comes back with the call; Microphrases vary the octave accent, mirror the arpeggio and change rhythm in bars 9-16.
- Later: more lead types (Goa Riff with the odd cells, Pedal Riff); a lead-only tool.
- Name (Dec 24): Offbeat Beginner's Workbench; exported files start with OBW_ (the repo stays bpecorari/Offbeater; internal names, saved lines and window.offbeater unchanged).
- Minor 7th (Dec 24): Simple's Color leans the 7th to beat 4 (into the next kick), less on beat 3; new rule "Reach the 7th from above" (a preference: the 7th more often after the octave, less as a leap up from the root; nothing in high keys, where it plays below the root). Totals about the same (Color 1 145 -> 146, Color 2 393 -> 413, Color 3 732 -> 645); oct > b7 > root is now the most common path.
- Turnarounds in the offbeat language (Dec 24): 16th roll, gallop and 32nd stutter removed; 8ths, octave stairs, walk and call and answer redone in 8th notes; new: descent (8ve, b7, 5th, 2nd into the kick), offbeat doubles, on the beat, long note. 12 types, none with a run of 16ths (checked by a test).
- Riff (Dec 24): a mirrored glide comes back exactly (same depth, shape, rise) in Tight and Locked; in Free and Loose it is redrawn only as often as an echo changes. Identical pairs: Tight 10% -> 100%, Locked 9% -> 100%, Loose 18% -> 86%, Free 15% -> 74%; number of glides unchanged.
- Tests (Dec 24): 76 checks; new ones for locks, redo/history cap, sanitize ranges, MIDI octave/bend resets/no empty Glide, no WAV/Turnover leftovers, and playback (tools/test.py: next-bar change, BPM change). Mutation run: 13 of 13 planted bugs caught.
- MIDI for Ableton (Dec 24): no empty Glide track, no bend-range CCs (±12 is set on the synth), bend points only where the value changes (40% fewer) with flat runs kept and a 0 one tick before a note that starts bent, file names with the MIDI octave, README without empty glide lines.
- WAV export removed: the zip has only the MIDI (Dec 24).
- Phone layout removed: desktop browser only (Dec 24).
- Preview: a change is heard from the next bar (the bars scheduled ahead are taken back and scheduled again; was 1-2.5 s late).
- Names (Dec 24): Dives -> Glides, Bends -> Slides, Body -> Reese, export layers Line / Glide / Reese, Fills -> Turnaround (was Endings, then Turnover, for a moment), "Rises at the end" -> "Up at the end".
- Review fixes (Dec 24): locked bars no longer copy their glides into the echo; Mood keeps preset/edited chips; sanitize rejects built-in names; turnaround menu safe on undo; slid Leading tones follow the resolve rule; undo keeps the Backing; shortcuts after a slider; saved song root must match the key.

## Refactoring
Done: one output chain for live and offline audio (`buildOut`, `withContext`); a `TUNE` table for the by-ear numbers; ESLint and Prettier (`npm run lint`, `npm run format`); old-save migration and the variation layer removed (chips are `{k, w}`); `slideOf`/`ivOf` beat helpers; one `LAYERS` table for the export parts; unused and repeated CSS cleaned.

Tests: golden of 60 lines + 8 MIDI files hashing only what is heard (`tools/golden.py` rewrites it); CLI runner `tools/test.py` (free port); checks independent of their order; the run always restores the user's saved data.

Still open (from the Dec 24 code review):
- One table per option list (dive depth, shapes, rise options... written in 3-4 places) and defaults read only from `DEF`.
- A `kindOf(x)` dispatcher, then the articulation folded into the beat (today `bar[4]`), then one beat format (approved: no backward compatibility needed).
- Small helpers: `place()`, `dhAlternatives()`, `redrawBeat()`, `newSeed()`, named RNG stages; a `commit()` for UI actions (push history, change, redraw, save, say).
- An explicit `fromMacros` flag instead of comparing the chips with the controls (`macrosMatch()`).
- A pure generator `generate(config, seed)` (cheapest route: an `engine(st)` closure); file reordered by layer first.
- TypeScript and CI (CI could just run `tools/test.py`).

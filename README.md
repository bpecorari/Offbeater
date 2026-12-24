# Offbeat Beginner's Workbench

A small browser tool for learning how full on psytrance offbeat basslines are built.

You choose what can happen on each beat (root, octave jumps, glides, slides, double hits…) and how often. The Workbench draws each phrase, echoes its first half in the second half, and closes phrases with turnarounds, and explains why each note is there and which options were left out because they usually don't sound good.

**Try it:** open `index.html` in any browser, or use the GitHub Pages link of this repo.

## What it does

- **Settings**: Key (roots from D0 to D#1, Ableton names), Mood, BPM, Bars (8 or 16), Phrase (2, 4 or 8 bars), Riff and Accents
- **Mood** (Morning, Psy, Dark): a psy bass is a root pedal with a few neighbours, so the Mood only picks the note next to the root: a whole-step 2nd (Morning), the half-step 2nd (Psy, the default), or the half step plus the tritone as a passing note and a glide start (Dark; the tritone is Dark's alone). The 3rd always plays an octave up, the 7th is minor
- **Phrases and Riff**: each phrase echoes its first half in its second half, and later phrases can come back to the first phrase's riff; Riff (Free, Loose, Tight, Locked) sets how much
- **Beats** in two modes:
  - Simple: six controls build the line: Movement, Density (rests for air, never on beat 1), Double hits, Color, Slides (short slides into a note and small flicks up at its end, orange) and Glides (dives and rises, teal: drawn bar by bar, more at phrase starts, never two bars in a row, the loop seam included)
  - Advanced: one box of weighted chips per beat (weights in words), and the Rules in their own accordion. Simple's glides and gaps stay in Advanced until you edit a chip
- **Energy** (Calm to Wild) and the face button: in Simple, letting go of the slider rolls the six controls around that energy, and the face rolls them again; in Advanced the slider sets how hard the face shakes your chips (Calm and Low change 1-2 beats, Mid and up shuffle chips and settings). Generate gives a new line with the same controls
- **Turnaround** closes the phrases (an on/off switch in the title): every 2, 4, 8 or 16 bars or at the end of the loop, a Strength (soft, mixed, strong: dots show each type's strength) and which of the 12 types (all in the offbeat language: 8th notes, offbeat doubles, triplets, holds and silences, no 16th runs); they contrast with the bar they close and never repeat twice in a row. The T▾ on a turnaround bar picks that bar's turnaround (or No turnaround). Turning turnarounds on or off leaves the other bars as they were
- **Reese**: a third bass layer (one soft root note per beat, detuned saws ducked by the kick), with its switch and volume in the Beats bar; it is part of the export
- **Accents** (Off / Groove / Strong): velocity per note in the MIDI and the preview
- **Rules** (all on in Simple; in Advanced a closed accordion, one card per rule): Melody (resolve the Leading tone, no two tensions in a row, vary the double hits, don't repeat a note, reach the 7th from above: a preference, not a ban), Range (keep the line low in high keys; stay close to the root: big leaps drawn less, the octave counts as the same note, fewer notes on top in a row; light, medium or strong in Advanced, medium in Simple) and Slides (slides start on Mood notes)
- **Piano roll**: note names over every note (not in Compact); an ⓘ on every bar explains it beat by beat (hover to peek, click to edit); re-roll and lock per bar and per phrase; Copy, Paste, Lock all; one keyboard tab stop with arrow keys inside
- **Undo and Redo** (the Backing and the MIDI octave stay as they are); saved lines in Presets and saved lines (delete with ×, the same line is never saved twice, the 24 newest are kept); the seed lives there too
- **Backing** (preview only): drums (kick, hat, clap, shaker) and two experimental synths on the key's root, in their own Lead scale (Phrygian dominant by default, Phrygian, Harmonic minor; the bass keeps the Mood): a lead melody (one rhythm and one short motif, a 4-bar phrase that walks an implied chord progression over the root with sequences, A A B A over 16 bars with the climax in B; tension against the root drone always resolves by step, and every phrase ends on a rest (root, 3rd or 5th); in about a third of the seeds the phrase runs on odd cells of 5 or 7 16ths that cross the bar line; 16th pluck figures; Lead space sets how much it breathes, up to whole silent phrases where a delay throw rings on; a rare chromatic approach note leads into a scale note) and an acid that either follows the bass or plays its own patterns
- **Desktop only**: made for a computer browser (no phone layout); the page never gets narrower than 900 px.
- **Export**: a .zip with MIDI (pitch bend: set the synth's range to ±12; or legato), or drag one part (Line, Glide, Reese) straight into Ableton as a MIDI file with one part (Chrome and Edge)
- Starts in Simple mode; Beats, Turnaround, Backing and Presets are accordions (closed ones show a one-line summary, and the app remembers which are open)

## Honest note

This was built with a lot of help from AI by someone who is new to psytrance production. It's not a commercial project. Ideas, corrections and pull requests are very welcome, especially from producers who know these rules better than I do.

## Code

Everything lives in a single file, `index.html` (no build step, no dependencies besides Google Fonts). Rough map of the script:

- **Chips and presets**: `NOTES`, `CHIPS`, `PRESETS`, default state `DEF`, the Mood (`SCALES`, `scaleOf()`)
- **Engine**: `generate()` draws the first half of each phrase and echoes it in the second half, then adds glides (`addDives()`), turnarounds (`endKind()`), the rules (`fixAll()`) and rests (`addSpace()`); `drawOne()` / `drawBar4()` do the weighted draw per beat. Each bar and stage has its own random stream (`rngAt()`), so a change in one bar does not reshuffle the others
- **Experimental synths**: `synthEvents()` builds the lead and acid parts (2-bar cells, phrases twice the bass phrase) from the seed; `scheduleSynths()` plays them with the bass (preview only)
- **Sound**: `events()` turns bars into notes (`pl` line, `dv` glides, `cp` reese); `voice()` / `reeseVoice()` and the drum functions are the preview synth (preview only: the export is MIDI)
- **Export**: `LAYERS` (names of the three parts), `midiFile()` and a tiny `zip()` writer
- **UI**: the beats grid (`renderRows()`), the bar panel (`renderWhy()`), state validation (`sanitize()`, `validSong()`)

`window.offbeater` exposes a small API (state, generate, MIDI…) used by the tests and handy in the browser console.

## Development

The app needs no build. For checks while editing: `npm install`, then `npm run lint` (ESLint on the script inside `index.html`) and `npm run format` (Prettier on the script and the CSS; the HTML markup is left as it is).

## Tests

`tests/test.html` checks the engine and the app: musical rules (each with its off switch), the Mood, glides and slides landing on sensible notes, turnarounds, phrases and Riff, accents, keyboard, locks, undo/redo, saved lines, MIDI export (bend and legato, drag parts, octave, bend resets) and saved-data validation. Open it on GitHub Pages (`/tests/test.html`) or serve the repo folder (`python3 -m http.server`, then `http://localhost:8000/tests/test.html`). Please run it before opening a pull request. From a terminal: `python3 tools/test.py` (needs Playwright); it also runs the playback checks, which need real audio: a change while playing is heard from the next bar, with nothing doubled or left over, also for a BPM change.

A golden check compares 60 fixed lines (3 Moods × 4 setups × 5 seeds, with phrase, Riff, bars, key, turnarounds, accents and Gravity rotated) and 8 MIDI files with `tests/golden.json`. It hashes only what is heard, so renames and refactors must keep it; after an intended musical change, rewrite it with `python3 tools/golden.py`.

## License

MIT

# Offbeater

A small browser tool for learning how full on psytrance offbeat basslines are built.

You choose what can happen on each beat (root, octave jumps, dives, slides, double hits…) and how often. Offbeater draws each phrase, echoes its first half in the second half, and closes phrases with fills, and explains why each note is there and which options were left out because they usually don't sound good.

**Try it:** open `index.html` in any browser, or use the GitHub Pages link of this repo.

## What it does

- Per-beat options with weights; each phrase (2, 4 or 8 bars, in Settings) echoes its first half in its second half, and later phrases can come back to the first phrase's riff: Riff (Free, Loose, Tight, Locked, in Settings) sets how much
- Mood (Morning, Psy, Dark): a psy bass is a root pedal with a few neighbours, so the Mood only picks the note next to the root: a whole-step 2nd (Morning), the half-step 2nd (Psy, the default), or the half step plus the tritone as a passing note and a dive start (Dark). Roots from D0 to D#1 (Ableton names)
- Preview drums (kick, hat, clap, shaker) in the Backing section, and a Reset button in the play bar; the Body layer (an on/off switch and its volume) (part of the bass, also exported) sits in the Beats bar
- Experimental synths in the preview only (pluck and acid), in the collapsed Backing section (with the preview drums; preview only): they follow the key and the Mood, sit above the bass, and either follow the bass note of each beat or play their own patterns; each has its own re-roll
- Beats in two modes: Simple (six controls: Movement, Density (rests for air, never on beat 1), Double hits, Color, Slides (short slides into a note and small bends, orange), Glides (dives and rises, teal: drawn bar by bar, more at phrase starts, never two bars in a row) build the line; the dice moves them around the chosen energy) and Advanced (one box per beat with the motif; weights in words)
- Fills have their own section with an on/off switch in its title (visible when closed): every 2, 4, 8 or 16 bars or the end of the loop, an Energy (soft, mixed, strong: dots show each type's strength) and which of the 11 types; fills contrast with the bar they close, never repeat twice in a row, and the F of a fill bar picks that bar's fill
- Accents (Off / Groove / Strong): velocity per note in the MIDI and the preview
- Drag a part (Line, Dive, Body) straight into Ableton as a 1-track MIDI (Chrome and Edge)
- Generate (a new line with the same controls) and the Energy slider (Calm to Wild): in Simple, letting go of it rolls the Beats controls around that energy, and the face (happier as the energy goes up) rolls them again at the same energy; in Advanced the slider only sets how hard the face shakes your chips (Calm and Low change 1-2 beats, Mid and up shuffle chips and settings). Undo and Redo; the seed lives in Presets
- Starts in Simple mode; Beats, Fills, Backing and Presets are accordions (closed ones show a one-line summary, and the app remembers which are open)
- Rules (all on in Simple; in Advanced one card per rule, each with its own switch): Melody (resolve the Leading tone, no two tensions in a row, no low 3rd after the root, vary the double hits, don't repeat a note), Range (keep the line low in high keys; stay close to the root: big leaps drawn less, the octave counts as the same note, fewer notes on top in a row; light, medium or strong in Advanced; Simple uses medium) and Slides (slides start in the scale)
- An ⓘ on every bar explains it beat by beat (hover to peek, click to edit); re-roll and lock icons per bar and per phrase, all usable from the keyboard
- Browser preview (bass, dive layer and a soft "body" layer)
- Export: MIDI (pitch bend or legato) and WAV stems in a .zip

## Honest note

This was built with a lot of help from AI by someone who is new to psytrance production. It's not a commercial project. Ideas, corrections and pull requests are very welcome, especially from producers who know these rules better than I do.

## Code

Everything lives in a single file, `index.html` (no build step, no dependencies besides Google Fonts). Rough map of the script:

- **Chips and presets**: `NOTES`, `CHIPS`, `PRESETS`, default state `DEF`
- **Engine**: `generate()` draws the first half of each phrase and echoes it in the second half, then adds dives (Simple), fills (`endKind()`), the rules (`fixAll()`) and rests (Density); `drawOne()` / `drawBar4()` do the weighted draw per beat.
- **Experimental synths**: `synthEvents()` builds the pluck and acid parts (2-bar cells, phrases twice the bass phrase) from the seed; `scheduleSynths()` plays them with the bass (preview only)
- **Sound**: `events()` turns bars into notes; `voice()` / `bodyVoice()` and the drum functions are the preview synth; `renderLayer()` renders the WAV stems
- **Export**: `midiFile()` and a tiny `zip()` writer
- **UI**: the beats grid (`renderRows()`), the bar panel (`renderWhy()`), state validation (`sanitize()`, `legacy()` for old saves)

`window.offbeater` exposes a small API (state, generate, MIDI…) used by the tests and handy in the browser console.

## Development

The app needs no build. For checks while editing: `npm install`, then `npm run lint` (ESLint on the script inside `index.html`) and `npm run format` (Prettier on the script and the CSS; the HTML markup is left as it is).

## Tests

`tests/test.html` checks the engine: musical rules, fixed positions, endings and fills, the Mood, accents, keyboard access, MIDI export, determinism and migration of old saves. Open it on GitHub Pages (`/tests/test.html`) or serve the repo folder (`python3 -m http.server`, then `http://localhost:8000/tests/test.html`). Please run it before opening a pull request. From a terminal: `python3 tools/test.py` (needs Playwright). A golden check compares 60 fixed lines (seeds × modes × Riff levels) with `tests/golden.json`; after an intended musical change, rewrite it with `python3 tools/golden.py`.

## License

MIT

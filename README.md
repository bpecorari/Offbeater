# Offbeat Beginner's Workbench

A small browser tool for learning how full on psytrance offbeat basslines are built.

You choose what can happen on each beat (root, octave jumps, glides, slides, double hits…) and how often. The Workbench draws each phrase, echoes its first half in the second half, and closes phrases with turnarounds, and explains why each note is there and which options were left out because they usually don't sound good.

**Try it:** open `index.html` in any browser, or use the GitHub Pages link of this repo.

## What it does

- **Settings**: Key (roots from D0 to D#1, Ableton names), Mood, BPM, Bars (8 or 16), Phrase (2, 4 or 8 bars), Riff and Accents
- **Mood** (Morning, Psy, Dark): a psy bass is a root pedal with a few neighbours, so the Mood only picks the note next to the root: a whole-step 2nd (Morning), the half-step 2nd (Psy, the default), or the half step plus the tritone as a passing note and a glide start (Dark; in Simple the tritone is Dark's alone, in Advanced the Tritone chip can be added in any Mood). The 3rd chip plays an octave up (a double hit's step from the 2nd can touch the low 3rd), the 7th is minor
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
- **Undo and Redo** (the drums and the MIDI octave stay as they are); saved lines in the Saved lines box (delete with ×, the same line is never saved twice, the 24 newest are kept); the seed lives there too
- **Drums** (preview only): kick, hat, clap and shaker to hear the bass in context
- **Desktop only**: made for a computer browser (no phone layout); the page never gets narrower than 900 px.
- **Export**: a .zip with MIDI (pitch bend: set the synth's range to ±12; or legato), or drag one part (Line, Glide, Reese) straight into Ableton as a MIDI file with one part (Chrome and Edge)
- Starts in Simple mode; Beats, Turnaround, Drums and Saved lines are accordions (closed ones show a one-line summary, and the app remembers which are open)

## Honest note

This was built with a lot of help from AI by someone who is new to psytrance production. It's not a commercial project. Ideas, corrections and pull requests are very welcome, especially from producers who know these rules better than I do.

## Code

Everything lives in a single file, `index.html` (no build step, no dependencies besides Google Fonts). The script starts with a short glossary; the sections are marked `// ---------- name ----------`.

### Map of index.html

| Lines (about) | What |
|---|---|
| 1–1500 | CSS (base and components, then a layout pass of overrides) |
| 1500–1950 | the page: top bar, Settings, Beats, Turnaround, piano roll, Drums, Saved lines |
| 1950–2240 | data: `NOTES` / `CHIPS`, `DEF` (default state), dive shapes, `FILL_TYPES` (turnarounds) |
| 2240–2310 | **`TUNE`: the numbers worth adjusting by ear** (chances, weights, velocities) |
| 2310–3000 | generator: random streams (`rngAt`), `RULES`, Mood (`SCALES`), rises and double hits, the weighted draw (`drawOne`, `drawBar4`), gaps (`addSpace`), glides (`addDives`), rules (`fixAll`) |
| 3000–3170 | turnarounds (`endKind`, `pickFill`) and `generate()`: the whole line |
| 3170–3360 | `events()`: song → notes (`pl` line, `dv` glides, `cp` reese), accents, `bendAt` |
| 3360–3790 | bar editor options, piano roll (`draw`) |
| 3790–4225 | preview sound (voices, drums, output chain, scheduler) |
| 4225–4570 | MIDI (`midiFile`), zip, download and drag |
| 4570–5890 | UI: tooltips, beats grid, rule cards, Simple controls, Turnaround panel, chips, bar popover, ⚙ settings (`CC_OPTIONS`), history |
| 5890–6900 | saved lines, status line, the face (shake / roll), bar select / copy / paste / re-roll, turnaround menu, keyboard |
| 6900–7100 | saved data (`sanitize`, `validSong`), `start()` and the `window.offbeater` API |

### Glossary (code → page)

- `fill` = Turnaround (`FILL_TYPES`, `st.end.fill` = how often, `st.pool` = the types that are on, `st.fillEnergy` = Strength); `'skip'` = a turnaround's beat 4
- `dive` / `rise` = Glides; `pl` / `dv` / `cp` = the Line / Glide / Reese layers (also the MIDI tracks and drag parts)
- `cc` = a chip's ⚙ settings (not MIDI CC); `art` = a note's slide settings; `fav` = a saved line
- `chaos` / `mildChaos` / `simpleChaos` = the face; `macro` = the Simple controls (`mv` Movement, `dn` Density, `dh` Double hits, `col` Color, `sl` Slides, `dv` Glides)
- `gravity` = Stay close to the root; `keepLow` = Keep the line low; `rr` = rule switches (`lead` = resolve the Leading tone)
- beat values: a number (interval above the root), `{s, n}` slid from above (`s` = 1 or 2 semitones), `{d, sh}` dive, `{rise}`, `{drop: 1}`, `{dh: {a, b}}` double hit, `{fill}`, `'rest'`
- events: `s` / `e` start and end in 16ths, `p` MIDI pitch, `v` velocity, `fill: 1` a turnaround note

### How to change things

State keys (`st`), beat values and the `window.offbeater` API are saved in browsers and used by the tests: renaming one needs a migration in `sanitize()`.

- **A number by ear** (a chance, a weight, a velocity): change it in `TUNE`, run the tests, then `python3 tools/golden.py --diff` to see what changed musically and `python3 tools/golden.py` to accept it. Statistical checks print their limit when they fail.
- **A new turnaround type**: one entry in `FILL_TYPES` (name, strength, group, notes). It joins the default pool, so most golden lines change. A test fails if a field is missing. Users with a saved setup keep their own pool (the new type is off for them until they tick it).
- **A new rule with a switch**: a row in `RULES`, a key in `DEF.rr`, the check in `fixAll()` behind `RULE('key')`, and a test that turning it off lets the case through (then add the key to `OFF_TESTED` in `tests/test.html`; a test fails until you do). Simple always has every rule on, so a new rule changes Simple lines too. Saved setups get it switched on.
- **A new ⚙ choice**: one entry in `CC_OPTIONS`; the panel, the saved-data check and the face read it.
- **A setting the preview must follow while playing**: add its key to `EVENT_KEYS` if `events()`, the accents or the voices read it.
- **A label on the page**: safe (tests use ids and `data-` attributes); update this README if it names it.

## Development

The app needs no build. Node 18.18 or newer for the checks: `npm install`, then `npm run lint` (ESLint on the script inside `index.html`) and `npm run format` (Prettier on the script and the CSS; the HTML markup is left as it is).

## Tests

`tests/test.html` checks the engine and the app: musical rules (each with its off switch), the Mood, glides and slides landing on sensible notes, turnarounds, phrases and Riff, accents, keyboard, locks, undo/redo, saved lines, MIDI export (bend and legato, drag parts, octave, bend resets), saved-data validation and that the option tables agree with each other. Open it on GitHub Pages (`/tests/test.html`) or serve the repo folder (`python3 -m http.server`, then `http://localhost:8000/tests/test.html`).

From a terminal: `pip install playwright && playwright install chromium` once, then `npm test` (or `python3 tools/test.py`). It also runs two playback checks that need real audio (a change while playing is heard from the next bar, with nothing doubled or left over, also for a BPM change), so the terminal count is 2 more than the page's. Please run it before opening a pull request.

A golden check compares 60 fixed lines (3 Moods × 4 setups × 5 seeds, with phrase, Riff, bars, key, turnarounds, accents and Gravity rotated) and 8 MIDI files with `tests/golden.json`. It hashes only what is heard, so renames and refactors must keep it. After an intended musical change: `npm run golden:diff` (what changed, note by note, against the last commit; `python3 tools/golden.py --diff REV` for another revision), then `npm run golden` to rewrite it.

## License

MIT

# Offbeater

A small browser tool for learning how full on psytrance offbeat basslines are built.

You choose what can happen on each beat (root, octave jumps, dives, slides, double hits…) and how often. Offbeater builds a repeating motif with turnarounds at the end of each phrase, and explains why each note is there and which options were left out because they usually don't sound good.

**Try it:** open `index.html` in any browser, or use the GitHub Pages link of this repo.

## What it does

- Per-beat options with weights, plus turnaround options that only play at the end of a phrase
- Lead scale (Phrygian, Phrygian dominant, Harmonic minor, Natural minor): the bass adapts its 3rd, 7th and slides to your melody; roots from D0 to D#1 (Ableton names)
- Surprise button: shuffles chips and settings to discover new ideas
- Starts empty (a plain root line); presets are in the Presets tab
- Optional "musical rules" that filter out combinations that usually sound off
- A panel that explains every bar, beat by beat
- Browser preview (bass, dive layer and a soft "body" layer)
- Export: MIDI (pitch bend or legato) and WAV stems in a .zip

## Honest note

This was built with a lot of help from AI by someone who is new to psytrance production. It's not a commercial project. Ideas, corrections and pull requests are very welcome, especially from producers who know these rules better than I do.

## Code

Everything lives in a single file, `index.html` (no build step, no dependencies besides Google Fonts).

## License

MIT

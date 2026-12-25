# Melody generators: tools, how they generate pitch and rhythm, and lessons for a psytrance lead generator

(Researched 2026-12-25, with about 25 searches and fetches. Fetched sources are cited. Several sources are reviews of older versions; their dates are noted where relevant.)

## Q1. Commercial and plugin tools: how they generate melody and what controls they expose

### Takeaway
Commercial melody tools fall into three families:
1. **Weighted randomness constrained to a scale or chord**, with exposed knobs for step vs leap, density, rests and scale-degree weights (Captain Melody, Riffer, Ableton Seed).
2. **Curated, human-written pattern libraries that adapt to chords** (Scaler Motions, TranceEngine arps and phrases, Captain rhythm presets).
3. **Machine-learning infill trained on real songs** (Hooktheory Aria).

Reviewers repeatedly say the output is a *starting point needing editing* and warn of "samey" or random results. The tools that are better received tie notes to chords, separate pitch from rhythm, and let the user lock one dimension while rerolling another.

### Cited Findings
- **Captain Melody (Mixed In Key).** The IDEA generator exposes four groups of controls:
  - SHAPE: a *Step* knob for stepwise motion, a *Leap* knob for how often notes jump a 3rd or more, and octave.
  - RHYTHM: *Density* (total note count), *Triplets*, *Length* (note duration) and *Rests*.
  - FIRST NOTE: which chord tone starts the melody over each chord.
  - LANES: percentage weights for each scale degree 1–7.

  Each tab can be regenerated on its own, and a dice button regenerates all of them. — [Mixed In Key how-to guide](https://mixedinkey.com/captain-plugins/how-to-guide/captain-melody)
- **Captain Melody and chords.** When Captain Chords is linked, the melody follows its progression per song section (Verse, Pre-Chorus, Chorus, Drop). Notes are colour-coded by tension: chord tones in blue, 2nd/7th in yellow, 4th/6th in green. — [Mixed In Key how-to guide](https://mixedinkey.com/captain-plugins/how-to-guide/captain-melody)
- **Earlier Captain version, as reviewed by Sound On Sound.**
  - Melody offered *Tension*, which controls note selection, and *Pattern*, which gives presets for up/down motion. These interact to give "interesting ideas."
  - The main worry was results sounding "samey." Experienced users treat the output as a starting point for manual editing.
  - Captain Deep (bass) was "fairly static, sticking to a single note for each chord."

  — [Sound On Sound review](https://www.soundonsound.com/reviews/mixed-key-captain-plug-ins)
- **Audiomodern Riffer.**
  - The dice creates a new monophonic riff, with pitch, duration and velocity randomised.
  - Range is 1–10 octaves and length is 2–64 steps. Pitch can be confined to 54 scales.
  - Pitch, duration or velocity can be *locked* so the next roll leaves them alone. The reviewer says this lets you keep a melody while finding new rhythms.
  - Other features: forward, backward and ping-pong playback; Shuffle; Shift (nudging notes off the grid); and an "infinity" mode that regenerates every loop.
  - The reviewer is enthusiastic ("instant musical happiness") but does not analyse its musical limits.

  — [Sound On Sound review](https://www.soundonsound.com/reviews/audiomodern-riffer)
- **Ableton Live 12 generators.** Rhythm, Seed, Shape, Stacks and Euclidean are "pseudo-random generators: no AI here."
  - *Seed*: random notes in the current scale, with Voices and pitch range.
    - The reviewer found that limiting range to about a 4th or 5th with Voices=1 gave "convincing riffs."
  - *Shape*: monophonic notes that follow a contour. There are 9 presets (up, down, arc down, bounce up, etc.) or a drawn curve.
  - *Stacks*: chords, not random.
  - *Euclidean*: the reviewer's "least successful" tool.

  — [Sound On Sound: Live 12 MIDI generators](https://www.soundonsound.com/techniques/ableton-live-12-midi-generators)
- **Live 12 parameter details.**
  - Seed: pitch range, two Duration sliders (equal values make every note the same length), Velocity range, Voices and Density.
  - Shape: curve, Rate, Tie, Density and Jitter (adds variation to the shape).
  - Euclidean: Steps, Density, Division and per-voice rotation dice.
  - Grey notes are fixed and coloured notes are generator-controlled, so it supports partial regeneration.

  — [Attack Magazine](https://www.attackmagazine.com/technique/tutorials/getting-started-with-ableton-lives-generative-midi-tools/)
- **Scaler 3.**
  - Its "Motions" are short performance phrases or styles that *adapt to the selected chord or sequence*. The library covers rhythmic chords, arpeggios, ostinatos and expressive melodic or bass styles.
  - Controls: Octave, Inversion, Transpose, Density and Voicing. *Voice Grouping* controls how smoothly notes move between chords.
  - Manual edits break the link to the chords, and a Re-attach button restores it.

  — [Sound On Sound Scaler 3 review](https://www.soundonsound.com/reviews/scaler-music-scaler-3)
- **Hooktheory Aria (Hookpad).**
  - Built on the Anticipatory Music Transformer (Donahue, CMU). Fine-tuned on the TheoryTab database of over 50,000 analyses of popular songs.
  - Works by *infilling* a selected region (for example 4 bars) to fit the surrounding song. It can write melody over chords, chords under melody, or both.
  - It can repeat a progression with melodic variation in a second section.
  - The user requests several suggestions and picks one. The blog's own demo was the author's pick of several outputs.

  — [Hooktheory blog](https://www.hooktheory.com/blog/generative-ai-songwriting/); paper: [arXiv 2502.08122](https://arxiv.org/abs/2502.08122)
- **FeelYourSound TranceEngine.** This is the only trance/psytrance-specific generator found.
  - It uses "genre-optimized" algorithms with built-in music theory and six chord-progression generators.
  - Arpeggios come from "professionally created" patterns.
  - Lead generators mention "call and response support, focus notes, and micro phrases," and some phrases are "generatively modified."
  - There are 541 presets, with psytrance subgenres (Progressive, Full On, Tribal, Forest, Hi-Tech).
  - The algorithm type (rule-based or ML) is not disclosed.

  — [FeelYourSound TranceEngine page](https://feelyoursound.com/tranceengine/); [KVR news on v1.2 psytrance presets](https://www.kvraudio.com/news/feelyoursound-updates-tranceengine-to-v1-2-0-adds-new-psytrance-presets-59581)
- **Melody Sauce (Evabeat), KVR user reviews (2020, v1–v3).**
  - Workflow: pick a genre and style, click a pad, get melody, chords and bass.
  - One user: best as a lead or riff generator, not for full compositions, and the MIDI is meant to be edited.
  - Another user wished "the algorithm were tweaked more."

  — [KVR reviews](https://www.kvraudio.com/product/melody-sauce-2-by-evabeat/reviews/6308)
- **Sampleson Predictor (2025).**
  - Plays a new note or triad in the key for each input. It learns from shipped or user MIDI progressions.
  - Its own team admits "Some [melodies] will work, some won't." The reviewer calls the output random but "semi-cohesive," because it stays in key and on the chord progression.

  — [Magnetic Mag review](https://magneticmag.com/2025/06/sampleson-predictor-review-this-random-melody-generator-is-endless-fun-but-is-it-useful/)

### Inferences
- The controls the market converged on — step vs leap ratio, scale-degree weights, first note = chord tone, density, rests, triplets, contour preset, range, and locking pitch vs rhythm — are a good checklist for exposing parameters in our generator.
- Captain Melody's tension colouring (chord tone / 2-7 / 4-6) is effectively a three-tier consonance hierarchy. It maps directly to a rule like "strong beats → tier 1; weak beats may use tiers 2–3; tension notes must resolve."
- Narrow range improves riffs (the Seed tip). Combined with Riffer's separation of pitch and rhythm locks, this supports generating rhythm and contour separately and keeping the range tight (about a 5th to an octave) for the core motif.
- Tools built on human-written phrase libraries (Scaler, TranceEngine arps) reduce "wrong-sounding" notes but risk sounding generic. Pure in-scale randomness (Predictor, Seed, Riffer) gives novelty but "some work, some won't." A hybrid is implied: curated motif cells, then rule-based variation.
- The best-received ML tool (Aria) works by infill with surrounding context and offers several candidates for a human to pick. Generating N candidates and ranking or filtering them is a pragmatic pattern.

### Gaps
- Not researched in depth for lack of time: Orb Producer Suite, WaveDNA Liquid Music, Rapid Compose, Kirnu Cthulhu, and Max for Live melody devices. Orb's algorithm is undocumented in the sources found.
- No reliable Reddit or Gearspace user sentiment was gathered (search returned SEO listicles only).
- Melody Sauce 2's internal algorithm is undisclosed. TranceEngine's lead algorithm details ("focus notes," "micro phrases") are not explained publicly.

## Q2. Generative and modular approaches: controlled repetition with variation

### Takeaway
The canonical hardware answer is a **looping buffer of random values plus a probability of mutation per pass**: the Turing Machine's shift-register "slip," and Marbles' Déjà Vu with a Length setting. Pitch randomness is shaped separately by quantizing to a scale with weighted or removable degrees, and rhythm by maximally even (Euclidean) distributions.

### Cited Findings
- **Music Thing Turing Machine Mk2.**
  - A shift register of random bits loops at a selectable length: 2, 3, 4, 5, 6, 8, 12 or 16 steps.
  - The big knob sets mutation probability:
    - at 12 o'clock: fully random;
    - between about 1 and 4 o'clock: "slip" zone, where notes are replaced one at a time, faster toward 12;
    - at 5 o'clock: locked loop;
    - fully anticlockwise: locked with *double length*, so a 5-step loop becomes 10.
  - The reviewer calls the slip zone the "real magic."
  - Expanders give polyrhythmic derived patterns. For example, a fixed 5-step Volts cycle runs against the main loop.

  — [Sound On Sound review](https://www.soundonsound.com/reviews/music-thing-modular-turing-machine-mkii)
- **Mutable Instruments Marbles.**
  - *Déjà Vu*: at the midpoint the loop repeats unchanged. Turning it away from the midpoint mixes old values with fresh random data or rearranges existing values.
  - *Length*: the loop is 1–16 steps.
  - *Steps*: morphs from slewed, to sample-and-hold, to quantised to a scale, then progressively *removes notes from the scale* until only the root remains.
  - Six scale presets, plus custom scales.
  - *Spread* and *Bias* shape the probability distribution.
  - Reviewer: "apparently simple yet effective."

  — [Sound On Sound review](https://www.soundonsound.com/reviews/mutable-instruments-marbles)
- **Euclidean rhythms (Toussaint, 2004/2005).** k onsets are distributed as evenly as possible over n steps, minimising clumping, with Euclid's GCD algorithm or Bresenham's line algorithm.
  - Examples: tresillo (3 in 8) `x..x..x.` and cinquillo (5 in 8) `x.xx.xx.`.
  - Many traditional rhythms are rotations of these.

  — [Wikipedia: Euclidean rhythm](https://en.wikipedia.org/wiki/Euclidean_rhythm); original paper [Toussaint, Bridges 2005](https://archive.bridgesmathart.org/2005/bridges2005-47.html)

### Inferences
- The Turing Machine model translates directly into a lead generator: store a motif as a loop, and on each repetition replace each note with probability p (small, say 5–20%). This gives "repetitive but evolving," which matches what the user asks for (leads repeat but notes "travel").
- Loop length matters. Odd lengths (3, 5, 6, 12) against a 16-step bar create phase or cross-rhythm interest, which the Turing Machine supports explicitly. This corroborates the "odd-length cells" idea already under consideration.
- Marbles' "remove scale notes progressively" is a useful variation axis. Restrict the pitch set (root and fifth only) in sparse sections, and widen it (add b2, b6, 4) as intensity grows.
- Euclidean patterns at 16ths, such as E(3,8), E(5,16) and E(7,16), plus rotations, are a sound source of non-robotic yet even rhythmic skeletons. Reviewers found the Live 12 Euclidean tool unexciting on its own, so it should be a skeleton generator rather than the whole rhythm.

### Gaps
- Not fetched: Orca, TidalCycles idioms (`every`, `degrade`, `sometimesBy`), Sonic Pi `ring` and `tick`, the Krell patch, and probability sequencers (Elektron trig conditions). These are known conceptually but not cited here.
- The exact maths of Marbles' Spread and Bias was not documented in the source fetched.

## Q3. ML projects: weaknesses and fixes

### Takeaway
ML melody models historically **forget context and wander**. LSTMs compress history into a fixed state, and flat decoders ignore the latent code over long sequences. The documented fixes are hierarchy (a per-bar "conductor"), relative attention (which captures repeated motifs at relative distances), and conditioning or infill with surrounding context.

### Cited Findings
- **MusicVAE.**
  - Flat RNN decoders suffer "posterior collapse": they ignore the latent code, and single-vector compression fails as length grows.
  - A hierarchical "conductor" LSTM emits one embedding per bar, and a bar-level decoder fills each bar without carrying state across bars.
  - 16-bar melody sampled accuracy: flat 0.620 vs hierarchical 0.812.
  - Hierarchical latent interpolations stay coherent across the whole range.

  — [Roberts et al. 2018, arXiv 1803.05428](https://ar5iv.arxiv.org/html/1803.05428)
- **Music Transformer.**
  - An LSTM "compresses earlier events into a fixed-size hidden state," and Performance RNN "seems to 'forget' about the primer almost immediately."
  - Relative attention lets the model focus on "relational features," skipping less relevant sections between repeated motifs.
  - Its continuations keep a consistent style, "creating multiple phrases out of the motif," whereas a vanilla Transformer's second half "completely deteriorates."

  — [Magenta blog](https://magenta.tensorflow.org/music-transformer); [arXiv 1809.04281](https://arxiv.org/abs/1809.04281)
- **Hooktheory Aria** (Anticipatory Music Transformer, infill-based) is an example of a current commercial ML tool that conditions on surrounding chords and melody and returns several candidates. — [Hooktheory blog](https://www.hooktheory.com/blog/generative-ai-songwriting/)

### Inferences
- For a rule-based system, the ML lessons translate as follows:
  - Plan structure top-down: phrase plan, then bar-level content, mirroring MusicVAE's conductor.
  - Represent repetition *relationally*: "bar 3 = bar 1 transposed or varied" instead of generating each bar independently, mirroring relative attention.
  - Condition every note decision on the chord or bass root.
- The "wandering / no direction" failure is structural, not note-level. Note-level rules alone (scale, leaps) will not fix it without a phrase plan: motif, repetition, variation, cadence on a stable tone.

### Gaps
- Not fetched: MelodyRNN's specific "lookback/attention" configurations, Magenta Studio (the Ableton device: Generate, Continue, Interpolate, Groove, Drumify), Melody Mixer, OpenAI MuseNet and AIVA. No first-hand user critiques of them were gathered.

## Q4. Recurring complaints and praise: what makes better tools "musical"

### Takeaway
Across reviews, complaints are **"samey"** (preset- and library-driven tools), **"random / some work, some don't"** (in-scale randomisers), **static bass or melody per chord**, and the universal **"a starting point, needs editing."** Praise goes to chord-following, separate control of pitch and rhythm, locking and partial regeneration, a narrow range, and gradual mutation of a loop.

### Cited Findings
- "Samey" risk; output treated as a starting point; static one-note-per-chord bass. — [Sound On Sound, Captain Plugins](https://www.soundonsound.com/reviews/mixed-key-captain-plug-ins)
- Random but in key and on chords, so "semi-cohesive"; "some will work, some won't." — [Magnetic Mag, Predictor](https://magneticmag.com/2025/06/sampleson-predictor-review-this-random-melody-generator-is-endless-fun-but-is-it-useful/)
- Generator output is meant to be edited; good for leads and riffs rather than full compositions. — [KVR Melody Sauce reviews](https://www.kvraudio.com/product/melody-sauce-2-by-evabeat/reviews/6308)
- Narrow range (about a 4th–5th), monophonic → "convincing riffs"; Shape regeneration overlays "make a mess." — [Sound On Sound, Live 12](https://www.soundonsound.com/techniques/ableton-live-12-midi-generators)
- Locking pitch while rerolling rhythm (or vice versa) is praised as the key workflow. — [Sound On Sound, Riffer](https://www.soundonsound.com/reviews/audiomodern-riffer)
- The "slip" (gradual mutation of a locked loop) is the "real magic," though the reviewer was "never completely certain" of control. — [Sound On Sound, Turing Machine](https://www.soundonsound.com/reviews/music-thing-modular-turing-machine-mkii)
- A trance-specific tool advertises call-and-response, "focus notes" and "micro phrases" for leads, which signals that phrase-level structure is the selling point in this genre. — [TranceEngine](https://feelyoursound.com/tranceengine/)

### Inferences: implementable principles for the psytrance lead generator
1. **Phrase plan first.** Build a 4- or 8-bar form such as A A' A B or call/response, then fill bars. Repetition should be relational (copy, transpose, or mutate p% of notes) rather than independent regeneration.
2. **Generate rhythm and pitch separately.** Use rhythm skeletons from Euclidean or odd-length cells, then assign pitch by contour. Both should be lockable and rerollable independently.
3. **Use a consonance tiering per beat.**
   - Strong 16th positions: root, 5th or chord tone (Captain's "first note = chord tone").
   - Weak positions may use b2, 4, b6 and b7 as passing or neighbour tones, which must resolve by step.
   - End the phrase on root or 5th.
4. **Apply scale-degree weights.** Lanes-style weights, Phrygian-dominant-specific: favour 1, b2, 3 and 5, and use b6 and b7 as colour. Let "scale thinning" (as in Marbles) control intensity.
5. **Control step vs leap and range.** Keep the core motif narrow (about a 5th) and allow occasional octave leaps for "travel," as with Captain's Step and Leap knobs.
6. **Make loops evolve.** Mutate each repetition with a low probability (Turing slip), and use double-length or odd-length loops for phase interest.
7. **Generate N candidates and filter or score them.** Score on resolution, repetition ratio and range, mimicking Aria's "pick from several" and countering "some work, some don't."

### Gaps
- No quantitative user studies comparing these tools were found.
- Reddit and Gearspace first-hand complaints ("noodly," "no direction") were not retrieved with citable sources. The SEO listicles returned are not reliable.

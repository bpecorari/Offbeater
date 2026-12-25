# Cognition of memorable melodies, hooks/earworms, and motif-development theory (for a psytrance lead generator)

Note on method: about 20 tool calls. Primary or near-primary sources were read for Jakubowski et al. (earworms), Van Balen/Burgoyne et al. (Hooked!), the I-R model (Schellenberg 1997 via Wikipedia), Open Music Theory (sentence), Margulis (Aeon), and NIOS (raga terms). Fetches of arXiv 2408.12635 (a cross-cultural melodic-interval corpus) hit rate limits twice and were not read. I found no freely readable source giving Huron's exact corpus percentages. Items marked **[unverified, from background knowledge]** have no source in this session, and the report-writer should treat them as hypotheses.

## 1. Earworm and hook studies: which features make melodies memorable?

### Takeaway
Memorable melodies combine a **conventional, common global contour** (arch: rise then fall) and **typical/expected overall sound** with **a few locally unusual interval events** (an unexpected leap, or more repeated notes than usual). **Melodic repetitiveness** is the strongest symbolic predictor of fast hook recognition. Content features explain only a modest part of the variance (about 6–10%).

### Cited Findings
- Jakubowski, Finkel, Stewart & Müllensiefen, "Dissecting an Earworm" (*Psychology of Aesthetics, Creativity and the Arts*, online 3 Nov 2016). About 3,000 people named their most frequent earworms, collected 2010–2013. Earworm tunes were compared with non-earworm UK-chart songs matched on popularity and how recently they charted. — [APA press release](https://www.apa.org/news/press/releases/2016/11/earworms); [Goldsmiths repository](https://research.gold.ac.uk/19405)
- Earworms are usually **faster** in tempo than the average pop song. — [APA](https://www.apa.org/news/press/releases/2016/11/earworms)
- Earworms tend to have **common global melodic contours**, the rise-and-fall shapes found in Western pop. Examples: the first phrase of "Twinkle Twinkle" rises and the second falls; the opening riff of "Moves Like Jagger" rises then falls. — [APA](https://www.apa.org/news/press/releases/2016/11/earworms)
- Earworms also have **unusual interval structures**, such as unexpected leaps or more repeated notes than typical pop. Cited examples include the "My Sharona" interlude, "In the Mood", "Smoke on the Water" and the "Bad Romance" chorus. — [APA](https://www.apa.org/news/press/releases/2016/11/earworms)
- Hooked! (Van Balen, Burgoyne, Bountouridis, Müllensiefen & Veltkamp, ISMIR 2015): 1,715 segments from 321 songs, 973 participants. The outcome measured how quickly a segment was recognized. — [ISMIR 2015 paper](https://archives.ismir.net/ismir2015/paper/000148.pdf)
- In the audio model, **vocal prominence** was the strongest predictor (β≈0.14). Most other significant predictors were "conventionality" features: timbral ≈0.09, melodic ≈0.06, melodic/harmonic-entropy ≈0.06, harmonic ≈0.05. More recognizable sections have "a more typical, expected sound." — [ISMIR 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf)
- In the symbolic model, **melodic repetitivity** was the top predictor (β≈0.12, CI [0.06, 0.19]), followed by melodic/bass conventionality (β≈0.07). — [ISMIR 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf)
- Variance explained by content features alone (marginal R²): audio 0.06, symbolic 0.07, combined 0.10. Conditional R² with song effects is about 0.47, so most variance is between songs. — [ISMIR 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf)
- Earlier Hooked! work: Burgoyne et al., ISMIR 2013. — [ISMIR 2013](https://archives.ismir.net/ismir2013/paper/000101.pdf)

### Inferences
- Implementation recipe: a **conventional macro-shape** (arch contour; mostly in-scale steps) plus **one "signature" unusual event per motif**, such as a single wide leap or a burst of repeated notes. The "robotic"/"random" complaint may come from having either no signature event (bland) or many of them (random).
- "Vocal prominence" maps to a lead that sits clearly in the foreground (register and timbre). This is a sound-design issue, not a note-choice issue.
- Repetitivity is the strongest symbolic predictor, so the motif itself must recur recognisably. Variation should be added *around* a stable core rather than by regenerating notes.

### Gaps
- I did not obtain the earworm paper's exact feature statistics (the FANTASTIC-toolbox features and their effect sizes, pitch-range values). The press release gives directions only.
- No study found specifically on instrumental EDM or psytrance leads.

## 2. Statistical regularities of melody: Huron, Narmour, von Hippel

### Takeaway
Expectation models agree on a small set of rules: **small intervals dominate**; **after a large leap, reverse direction and fill with smaller intervals**; **after small intervals, continue in the same direction**; and a phrase-level **arch / regression toward the centre of the range**. Von Hippel & Huron (2000) argue that post-skip reversal is largely a by-product of **regression to the mean** (tessitura), which matters for implementation.

### Cited Findings
- Narmour's I-R model as simplified by Schellenberg (1997) has five principles. **Registral direction:** small intervals imply continuation in the same direction; large intervals imply a change of direction. **Intervallic difference:** small intervals imply a similar-sized next interval; large intervals imply a smaller one. **Registral return:** aba or aba′ shapes, with the return within 2 semitones of the original pitch. **Proximity:** small intervals are more strongly implied. **Closure:** occurs when direction changes, or when a large interval is followed by a smaller one. "Similar size" thresholds: ±2 semitones with a direction change, ±3 without. — [Wikipedia: Implication-Realization](https://en.wikipedia.org/wiki/Implication-Realization)
- Von Hippel & Huron (2000), "Why do skips precede reversals? The effect of tessitura on melodic structure," *Music Perception* 18(1):59–85. The analysis covers more than 3,000 leaps. Follow-up work supports **regression to the mean** over post-skip reversal: leaps that move *away from* or *across* the median tend to reverse, while leaps that move *toward* the median tend to continue. — [Shanahan course page summarizing the work](https://shanahdt.github.io/mus-345-445/emp_methods_workshop/regression_in_music.html); [Scilit record](https://scilit.com/publications/d61da2e28fb69e0f7a57e22fd7fd1969)
- Illustrative folksong: 11 of 13 leaps (≈85%) were followed by a change of direction. — [Shanahan page](https://shanahdt.github.io/mus-345-445/emp_methods_workshop/regression_in_music.html)
- Huron's ITPRA model (*Sweet Anticipation*, 2006): Imagination, Tension, Prediction, Reaction, Appraisal. Huron notes that the dominant occurs more often than the tonic, yet the tonic is enjoyed more because its predictability is rewarded. He also identifies a leap followed by an opposite-direction step as a predictable schema. For composers he recommends **dynamic expectations through repeated themes and motives**. — [Aversa, review in *Music Theory Online* 15.3 (2009)](https://mtosmt.org/issues/mto.09.15.3/mto.09.15.3.aversa.php)
- Huron, "The melodic arch in Western folksongs" (*Computing in Musicology* 10, 1996), is the source of the arch-contour finding. — [BibBase record](https://bibbase.org/network/publication/huron-themelodicarchinwesternfolksongs-1996)

### Inferences (directly implementable)
- **Interval selection should depend on the previous interval and on position relative to the motif's centre pitch.** After a leap (more than about 4–5 semitones) away from the centre, pick a reversing step (1–2 scale steps) with high probability, around 0.8, consistent with the 85% example. After a leap *toward* the centre, continuing is fine. After steps, continuation is more likely than reversal.
- **Closure/cadence:** end a phrase with a direction change and/or an interval smaller than the one before, landing on a stable tone (root or fifth). This is the formal version of the user's request to "always end on a good note."
- **Registral return (aba′)** is a cheap, idiomatic way to make a cell sound intentional: e.g. root → b2 → root, or 5 → b6 → 5 over a phrygian-dominant drone.
- The tonic gets more pleasure than the more frequent dominant, so the **final** note matters most and should be the root. Intermediate phrase endings can land on 5 or b2 as "open" endings, like a half cadence.

### Gaps
- Huron's corpus percentages (for example, the share of intervals ≤2 semitones, "step declination" where descending steps outnumber ascending steps, "late-phrase declination", and the share of arch-shaped phrases in the Essen corpus) could not be verified in this session. **[Unverified, from background knowledge]:** in Western folk and pop corpora, intervals of 0–2 semitones make up the large majority of melodic motion, roughly two-thirds to three-quarters; descending steps outnumber ascending steps; phrases end lower than they start. The figures need checking against *Sweet Anticipation*, chapter 5.
- The cross-cultural interval-distribution paper ([arXiv 2408.12635](https://arxiv.org/html/2408.12635v4)) was rate-limited and not read. It would give cross-cultural step/leap proportions.

## 3. Melody-writing pedagogy: motif development, sentence vs period, climax

### Takeaway
The classical **sentence** structure fits loop-based leads well. Each unit is **basic idea (2) + repetition (2) + continuation (4)**. The continuation uses **fragmentation, liquidation, sequence, and acceleration of melodic rhythm**, then ends with a cadence. This gives a principled way to add "travel" to a repetitive lead without randomness.

### Cited Findings
- The sentence is prototypically eight measures. The **presentation phrase** (mm. 1–4) is a 2-bar basic idea plus its repetition, which may be inexact; the idea is defined by rhythm and contour. The **continuation phrase** (mm. 5–8) shows one or more of: fragmentation, liquidation, sequential repetition, accelerated melodic rhythm, accelerated harmonic rhythm. It always contains both continuation and cadential functions. Phrases are expanded more often than compressed. — [Open Music Theory: The sentence](https://hybrid-pedagogy.github.io/openmusictheory/sentence.html)
- **Fragmentation:** cutting the basic idea into smaller units. For example, a 2-bar unit becomes 1-bar fragments, which shortens the grouping and increases momentum. — [Open Music Theory](https://hybrid-pedagogy.github.io/openmusictheory/sentence.html)
- Further scholarly treatments of sentence variants: [Bailey Shea, *Integral* 16/17](https://theory.esm.rochester.edu/integral/wp-content/uploads/2019/06/INTEGRAL_16_17_baileyshea.pdf); ["A taxonomy of sentence structures", *College Music Symposium* 54](https://symposium.music.org/volume-54/articles-1752877057/a-taxonomy-of-sentence-structures)

### Inferences
- Mapping onto a psytrance lead, with 1 "measure" ≈ 1 bar or ½ bar depending on the cell:
  - Bars 1–2: motif A, the core cell carrying the signature event.
  - Bars 3–4: A′, the same rhythm and contour transposed or with an altered last note. Sequence by a scale step, e.g. up a 3rd, is idiomatic.
  - Bars 5–6: fragmentation. Repeat the motif's head (first ½–1 beat) 2–3 times, moving stepwise (sequence) and increasing density.
  - Bars 7–8: liquidation into a cadence. Strip away the motif's characteristic intervals, move stepwise to a stable tone (root, or the 5th as an "open" ending), and optionally leave a rest or tail for the delay.
- This gives **novelty in the second half and identity in the first**, which directly answers "the notes need to travel more but stay repetitive."
- **Climax placement [unverified, from background knowledge]:** common pedagogy, such as Ligon and the Schoenberg/Caplin tradition, recommends a single highest note per phrase, often in the later part of the phrase (around 2/3 to 3/4 through), followed by descent to the cadence. This fits Huron's arch finding. A generator could place the phrase's highest pitch at the end of bars 5–6 and allow it only once.
- **Structural vs ornamental tones [general theory, unverified here]:** put long or strong-beat notes on stable tones (root, 5th, characteristic tones such as b2 and the major 3rd in phrygian dominant). Put passing and neighbour tones on weak 16ths and approach and leave them by step. This is likely the fix for "notes that sound like they shouldn't be there": unstable tones on strong or long positions, or approached and left by leap.

### Gaps
- I did not read Schoenberg's *Fundamentals* directly. Its list of variation techniques (transposition, inversion, augmentation/diminution, sequence, fragmentation, changing intervals while keeping rhythm) is standard, but it was not source-verified in this session.
- Hooktheory scale-degree and interval statistics were not obtained; the blog index page had no data. Hooktheory's metrics pages ([about](https://hooktheory.com/song-metrics/about)) may have them.

## 4. Repetition vs novelty: how much?

### Takeaway
Repetition strongly raises liking and perceived musicality, even for random or atonal material. Recognition is driven by repetitiveness. A precise "optimal ratio" is not established in the sources read.

### Cited Findings
- Huron estimates that **over 90%** of music-listening time is spent on passages heard before. — [Margulis, Aeon](https://aeon.co/essays/why-repetition-can-turn-almost-anything-into-music)
- When repetition was spliced into Berio and Carter excerpts, untrained listeners rated the altered versions **more enjoyable, more interesting, and more likely human-composed** (Margulis lab, presented at SMT 2011). — [Aeon](https://aeon.co/essays/why-repetition-can-turn-almost-anything-into-music)
- **Random note sequences** heard six times in a row were later rated more musical than the same sequences heard once. — [Aeon](https://aeon.co/essays/why-repetition-can-turn-almost-anything-into-music)
- Speech-to-song illusion (Deutsch): looping a spoken phrase makes it sound sung. — [Aeon](https://aeon.co/essays/why-repetition-can-turn-almost-anything-into-music); see also Margulis, *On Repeat* (OUP, 2014): [OUP chapter](https://academic.oup.com/book/9924/chapter/157250514)
- Melodic repetitivity is the top symbolic predictor of hook recognisability (β≈0.12). — [ISMIR 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf)

### Inferences
- Repetition makes even weak material feel intentional. That is consistent with the user's experience that some patterns work and others are "péssimos" (awful), since pattern quality varies more than the amount of repetition.
- A working target for a 4–8 bar lead: about 50–75% of bars are exact or near-exact restatements of the core motif, and the rest are developmental (sequence, fragmentation, cadence variant). This is an inference from the sentence form (presentation ≈ 50% repetition) and the repetition findings, not a measured optimum.
- Variation should keep rhythm and contour (the motif's identity, per Open Music Theory) and change pitch level or ending.

### Gaps
- Berlyne's inverted-U (arousal potential vs hedonic value) was not source-verified this session. No quantitative "optimal novelty %" for popular or electronic music was found.

## 5. Melody over a drone/static harmony: modal practice (raga, maqam, phrygian dominant)

### Takeaway
Drone-based traditions organise melody by **pitch hierarchy and characteristic phrases**, not chord changes. These include a most-emphasised note (vadi) and its partner a 4th/5th away (samvadi), a recognisable catch-phrase (pakad), separate ascending and descending note paths (aroha/avaroha), and sparing use of "foreign" notes. This is the right model for a psytrance lead over a static bass and root.

### Cited Findings
- **Vadi:** the most prominent svara, which gives the raga its character and is used most often in phrases. **Samvadi:** the second most important note, a **4th or 5th** away from the vadi. — [NIOS Hindustani Music text, ch. 2](https://www.nios.ac.in/media/documents/Hindustani_Music_242/hindustanimusictheorybook1/HMB1Ch2.pdf)
- **Pakad:** a raga-specific "catch phrase" note sequence by which listeners instantly recognise the raga. Yaman's pakad is given as Ni Re Ga Re Sa, Pa Ma Ga Re Sa. — [NIOS](https://www.nios.ac.in/media/documents/Hindustani_Music_242/hindustanimusictheorybook1/HMB1Ch2.pdf)
- **Aroha/avaroha:** the prescribed ascending and descending note sequences to follow when singing a raga. They can differ, as with ragas that skip notes in one direction. — [NIOS](https://www.nios.ac.in/media/documents/Hindustani_Music_242/hindustanimusictheorybook1/HMB1Ch2.pdf)
- **Vivadi** (dissonant/foreign) notes are used sparingly, because frequent use changes the raga's character. Sa must not be omitted. — [NIOS](https://www.nios.ac.in/media/documents/Hindustani_Music_242/hindustanimusictheorybook1/HMB1Ch2.pdf)
- Analyses of structural levels in South Indian music (a Schenker-like hierarchy of structural vs ornamental tones in raga melody). — [Schachter, *MTO* 21.4](https://mtosmt.org/issues/mto.15.21.4/mto.15.21.4.schachter.html)

### Inferences (for phrygian dominant over a root drone)
- Define a **pitch hierarchy** for each scale. For phrygian dominant on E (E F G# A B C D):
  - Tonic E: the final and home note.
  - "Vadi"-like emphasis on G# (the major 3rd) or B (5th); samvadi B or E.
  - Characteristic tension tones: F (b2, which resolves down to E) and C (b6, which resolves down to B).
  - D (b7) as a passing tone.
- Weight strong beats and long notes toward the top of this hierarchy.
- **Tendency resolutions:** b2→1, b6→5, and 7→1 if a leading tone is used. G#→A is less typical; G# usually acts as a colour tone that falls back to F→E (the "Andalusian/hijaz" gesture). This is background-knowledge theory, unverified in this session.
- **Pakad = signature motif:** have each lead pick one short characteristic phrase that contains the scale's colour interval (the augmented 2nd F–G#, or b2–1) and recurs. This yields identity plus scale "flavour."
- **Directional paths:** allow different note-choice rules ascending vs descending. For example, ascend through 1–3–4–5 with more leaps and descend stepwise through b6–5–4–3–b2–1, which gives the cadential "falling to the root" gesture. This is a principled route to the "registral journey" the user asked for (notes that "travel").
- **Limit foreign or chromatic tones:** used only as short passing or neighbour tones on weak positions, resolving by semitone. This matches the user's note that the chromatic rule may not be applied in the right places.

### Gaps
- No source was read on maqam Hijaz practice or flamenco phrygian-dominant melodic conventions (e.g. "seyir", the typical melodic path of maqam). These would be the closest analogue to psytrance phrygian-dominant leads.
- No source on nyas (resting notes) was obtained. The NIOS text did not define it.

# Academic & theoretical work on algorithmic melody composition (for a rule-based psytrance lead generator)

Scope note: 16 tool calls. Primary sources were fetched for WuYun (2023), Yin-Yang (2025), Dai et al. "What is missing in deep music generation" (2022), Roy & Pachet Markov constraints/meter (2013), Brown/Towsey/Wright/Diederich feature statistics (2001), Eigenfeldt generative electronica (c. 2012), a jazz-GA fitness paper (CMU archive), and Graves et al. 2014 (expectation ratings). Claims about Cope/EMI, Ebcioglu CHORAL, GTTM, GenJam, Continuator, Strasheela come from background knowledge only — NOT verified this session — and are kept in Inferences/Gaps.

## 1. Rule-based / knowledge-based and hierarchical (skeleton → elaboration) approaches

### Takeaway
The best-documented modern evidence supports a Schenker/GTTM-style two-stage design: first generate a sparse "skeleton" of structurally important notes (metrically/agogically accented, low tonal tension), then infill decorative notes. The skeleton density matters: ~1/3 of notes worked best; ~14% (too sparse) or ~63% (too dense) worked worse.

### Cited Findings
- WuYun (2023) generates "structurally important notes to form a melodic skeleton" first, then infills "dynamically decorative notes"; outperforms SOTA by 0.51 on average on subjective metrics — [arXiv 2301.04488](https://arxiv.org/abs/2301.04488)
- Rhythmic skeleton = metrical accents (notes on strong beats) + agogic accents (notes longer than neighbors) on strong beats + agogic accents on syncopations; when skeleton notes are contiguous, keep only the strongest accent — [WuYun PDF](https://arxiv.org/pdf/2301.04488v2)
- Tonal skeleton: melody segmented at rhythmic-skeleton positions into 2–3-note "rhythmic cells"; tension of each note computed with the spiral-array model relative to the key; lowest-tension note of each cell = tonal skeleton note — [WuYun PDF](https://arxiv.org/pdf/2301.04488v2)
- Skeleton proportions of all melody notes: downbeat-only 32.8%, long-note-only 27.4%, rhythm skeleton 33.8%, tonic 43.2%, intersection 14.2%, union 62.8% — [WuYun PDF](https://arxiv.org/pdf/2301.04488v2)
- Rhythmic-skeleton setting scored best (Overall 2.93/5); too sparse (14.2%) or too dense (62.8%) hurt results — [WuYun PDF](https://arxiv.org/pdf/2301.04488v2)
- Overall ratings (5-pt): WuYun 3.00–3.02, Melons 2.71, Compound Word Transformer 2.65, Pop Music Transformer 2.39, Music Transformer 2.25, Human 3.57 (p<0.01 vs end-to-end models) — [WuYun PDF](https://arxiv.org/pdf/2301.04488v2)
- Authors' diagnosis: note-by-note generation "treats every note equally"; without explicit structure models produce "excessive repetition or boring sounds" — [WuYun PDF](https://arxiv.org/pdf/2301.04488v2)
- Other hierarchical work found but not fetched: ProGress (2025) "structured music generation via graph diffusion and hierarchical music analysis" (Schenkerian-inspired) — [arXiv 2510.10249](https://arxiv.org/html/2510.10249v1)

### Inferences
- For the psytrance lead generator: pick skeleton notes first on strong 16th positions (beat 1, beat 3, plus a few syncopated long notes) ≈ 1 skeleton note per 3 notes; skeleton pitches should be low-tension (root, 5th, b3/3 of the scale/chord — in Phrygian dominant: 1, 5, 3, b2→1 as resolution). Then fill with passing/neighbor/chromatic notes. This directly addresses the user's complaint of "notes that sound like they shouldn't be there" and "always end on a good note": the end-of-phrase skeleton note is constrained to tonic/5th.
- Chromatic notes (user's "chromatic scale rule") belong in the elaboration layer (passing/neighbor between skeleton tones, on weak 16ths), never on skeleton positions.
- Background knowledge (unverified this session): GTTM (Lerdahl & Jackendoff 1983) gives grouping, metrical, time-span reduction and prolongational reduction — the same "important vs ornamental note" hierarchy; Ebcioglu's CHORAL (1980s) used ~350 rules in a backtracking expert system for Bach chorales; Cope's EMI recombines analysed fragments and uses SPEAC (Statement, Preparation, Extension, Antecedent, Consequent) labels to control tension/resolution order. SPEAC maps naturally onto the user's "preparação/resolução" request.

### Gaps
- Could not fetch primary Cope (SPEAC), Ebcioglu (CHORAL), Anders (Strasheela/Cluster Engine) or GTTM sources in budget; specific numbers for those not verified.
- WuYun was evaluated on pop/Chinese melodies, not EDM; skeleton % for 16th-note trance leads unknown.

## 2. Statistical/probabilistic (Markov, Markov constraints, IDyOM)

### Takeaway
Plain Markov chains cannot enforce global properties (meter, bar-aligned length, cadence, note counts) because these are long-range; Markov *constraints* (Pachet/Roy) fix this by filtering the chain with constraints, generating backtrack-free sequences that respect meter. IDyOM-style information content is useful as a measure: repetitive music has low information content, and IC peaks/valleys align with structural boundaries.

### Cited Findings
- Markov models "do not offer natural handles" to enforce domain properties, which create long-range correlations — [Roy & Pachet 2013, "Enforcing Meter in Finite-Length Markov Sequences" (AAAI)](https://csl.sony.fr/wp-content/uploads/2013/06/roy-13a.pdf)
- A plain Markov melody trained on a corpus produced total durations not a whole number of bars and notes straddling barlines — [Roy & Pachet 2013](https://csl.sony.fr/wp-content/uploads/2013/06/roy-13a.pdf)
- Richer viewpoints like (pitch, metric position) make the model sparse (few alternatives per state) — [Roy & Pachet 2013](https://csl.sony.fr/wp-content/uploads/2013/06/roy-13a.pdf)
- Meter constraint: every transition must have nonzero corpus probability plus a running predicate on partial duration sums; arc-consistent filtering → backtrack-free generation. Example: 3-bar melodies with meter had 4,467 solutions; adding "exactly two F#3" left 35 — [Roy & Pachet 2013](https://csl.sony.fr/wp-content/uploads/2013/06/roy-13a.pdf)
- Sampler prefers order-2 transitions and falls back to order 1 when none exist (variable-order without losing solutions) — [Roy & Pachet 2013](https://csl.sony.fr/wp-content/uploads/2013/06/roy-13a.pdf)
- Related primary paper: Pachet & Roy "Finite-Length Markov Processes with Constraints" (IJCAI 2011) — [IJCAI](https://ijcai.org/proceedings/2011/113)
- IDyOM-style model (Potter, Wiggins, Pearce 2007) analysing Glass: short-term model mean IC 1.56 bits/event (Gradus) vs long-term 3.34; very repetitive "Two Pages" 0.36 bits/event with 5 distinct pitches and 10 intervals vs 11 pitches/32 intervals in Gradus; IC peaks/valleys coincide with analyst-identified boundaries — [Musicae Scientiae 2007](https://eprints-gro.gold.ac.uk/998/1/MusciaScientiae2007.pdf)

### Inferences
- The generator's hard rules (bar length, end on tonic, N new notes) are exactly the kind of global constraints Markov chains miss; keep them as constraints/filters, and use any probabilistic note choice only *inside* them (generate-and-filter, or constrained sampling).
- "Engessado"/"robótico" ≈ too-low information content (tiny pitch/interval vocabulary, like the 5-pitch/10-interval Glass example). A target is to keep an IC profile low at phrase start/ends (repetition, resolution) and raise it in the middle (new notes, leaps) — "less surprise at the ends of sections" (see §4).
- Background (unverified): Pachet's Continuator (2003) uses variable-order Markov (prefix trees); known pitfall of high-order Markov = plagiarism of corpus, low-order = aimless wandering.

### Gaps
- Did not fetch Pearce & Wiggins melody-generation-evaluation papers (e.g. 2007 sampling chorale melodies); their numerical findings unverified.
- No psytrance corpus statistics found for Markov training.

## 3. Evolutionary approaches and fitness features

### Takeaway
GA fitness functions for melody converge on the same feature families: pitch variety/range, tonal centredness/non-scale notes, contour (direction stability, stepwise motion, leap compensation, climax position/strength), rhythmic density/variety/syncopation, and repetition patterns. Corpus work shows these are norms that flag bad melodies but can't separate good from average.

### Cited Findings
- Brown, Towsey, Wright & Diederich (2001) feature list (from ~300 repertoire melodies): Pitch Variety, Pitch Range, Key Centeredness, Tonal Deviation (non-scale), Dissonance, Climax Tonality (highest note tonic/dominant), Overall Pitch Direction, Melodic Direction Stability, Movement by Tonal Step, Leap Compensation, Climax Position, Climax Strength, Note Density, Rest Density, Rhythmic Variety, Rhythmic Range, Syncopation, Repeated Pitch Density, Repeated Rhythmic Value Density, Repeated Pitch/Rhythm Patterns of 3/4 — [core.ac.uk PDF](https://core.ac.uk/download/10878073.pdf)
- Benchmarks: Key Centeredness mean 0.31 (mode 0.25); Climax Position mean 0.53 (mode 0.75, i.e. climax ~3/4 through) — [core.ac.uk PDF](https://core.ac.uk/download/10878073.pdf)
- Conclusions: rules are heuristics/norms not requirements; features separate coherent from incoherent but not "good" from "average"; statistics can be brittle (duration-weighted climax position) — [core.ac.uk PDF](https://core.ac.uk/download/10878073.pdf)
- Original Towsey et al. "Towards melodic extension using genetic algorithms" (2001, Educational Technology & Society) — [Univ. Melbourne record](https://findanexpert.unimelb.edu.au/scholarlywork/333447-towards-melodic-extension-using-genetic-algorithms)
- Jazz-melody GA fitness (CMU archive): penalise intervals above a max (default ~major sixth); reward repeated interval patterns ≥5 notes; downbeat: chord tone +10, rest +10, non-chord scale tone −10, non-scale −20; half-bar same categories with smaller weights; long notes (≥ quarter) should be chord tones; contour matched bar-by-bar to a user target; note density per 2 bars matched to slow/medium/fast; rest probability at init 12.5% — [CMU PDF](https://www.cs.cmu.edu/~music/cmp/archives/files/Genetic%20Algorithm%20for%20Generation%20of%20Jazz%20Melodies.pdf)
- Eigenfeldt's EDM system used a GA (25 individuals, <15 generations, ~10 fitness functions with penalties such as empty phrases) because plain probabilistic generation gave illogical results (e.g. phrases where nothing played) — [eContact! 14.4](https://electroacoustique.ca/en/econtact/14_4/eigenfeldt_generativeelectronica/)

### Inferences
- Directly portable scoring for a "generate N candidates, keep best" loop: (a) downbeat/strong-16th note must be chord/skeleton tone (+), non-scale on strong position (−−); (b) long notes must be stable tones; (c) max interval cap with leap compensation; (d) reward repeated interval patterns (motif identity) but cap them; (e) climax ~3/4 through the phrase, climax pitch = tonic or 5th; (f) pitch-variety lower bound to fight "poucas notas novas".
- Generate-and-score (Eigenfeldt's 100 candidates / Yin-Yang best-of-5) is a cheap way to cut "péssimos" patterns from the output without new hard rules.
- Background (unverified): Biles' GenJam (1994) used human-in-the-loop fitness ("fitness bottleneck") and measure/phrase two-level populations.

### Gaps
- Towsey et al.'s full 21-feature numerical means/SDs not retrieved (paper behind redirect).
- Papadopoulos & Wiggins fitness details not retrieved.

## 4. Hierarchical/structure-aware ML: why flat models lack structure

### Takeaway
Flat models either repeat too much or drift; human melodies combine strong immediate repetition (>50% of phrases repeat immediately) with a controlled 15–35% of new material, tonic at phrase ends, and limited per-song vocabulary. Motif-development systems that explicitly transform a motif (fragmentation, augmentation, inversion, etc.) score best on coherence.

### Cited Findings
- Sequential models: "cannot find any salient repetition comparable to repeated phrases"; VAEs/GANs limited to ~2–8 bars — [Dai et al. 2022, arXiv 2209.00182](https://ar5iv.labs.arxiv.org/html/2209.00182)
- POP909: >50% of phrases repeat immediately; for 79% of songs, 15–35% of duration is new material — [Dai et al. 2022](https://ar5iv.labs.arxiv.org/html/2209.00182)
- Tonic at phrase end 35% vs ~20% elsewhere in real songs; VAE output flat 20–21% at all positions — [Dai et al. 2022](https://ar5iv.labs.arxiv.org/html/2209.00182)
- Real songs reuse a limited set of motives; Music Transformer has larger rhythm vocabulary than real songs; real songs introduce novelty late; "less surprise at the ends of sections" suggested as resolution — [Dai et al. 2022](https://ar5iv.labs.arxiv.org/html/2209.00182)
- Yin-Yang (2025): motif → phrases pattern [M, G, G, R, G]; variation ops: high-similarity (fragmentation, permute durations, augmentation, diminution, reduction, masking) and low-similarity (permute pitch, real/tonal inversion, retrograde); repetitions an octave up/down or same; best of 5 candidates per phrase — [arXiv 2501.17759](https://arxiv.org/pdf/2501.17759)
- Balance result: Compound Word Transformer too varied (Vendi 2.02, structure-derivation 0.48), Music Transformer too repetitive (Vendi 1.54, 0.67), Yin-Yang in between (1.79, 0.63) with coherence 3.52 vs 2.74/2.73 — [arXiv 2501.17759](https://arxiv.org/pdf/2501.17759)
- Music Transformer itself (relative attention) motivated by long-term structure — [arXiv 1809.04281](https://arxiv.org/html/1809.04281)

### Inferences
- Concrete for the lead: 1-bar or 2-bar motif → phrase form like A A' A B (or Yin-Yang M G G R) where A' uses a high-similarity transform (fragment, change last 2–4 notes, transpose skeleton by scale step) and B a low-similarity one (tonal inversion, new skeleton). Target ~15–35% new material per 8–16 bar loop — this quantifies the user's "leads repetitivos mas as notas viajam mais".
- Raise tonic/stable-tone probability at phrase end (~35% tonic vs ~20% elsewhere is the human benchmark; for psytrance, likely higher).

### Gaps
- StructureNet, MelodyGLM, Pop Music Transformer bar tokens not fetched.

## 5. EDM/trance-specific generation work

### Takeaway
Little academic work generates EDM *leads*; Eigenfeldt & Pasquier's GESMI/Generative Electronica project covered beats, bass, form (8-bar phrases), not melodies. Its key lessons: corpus tracks use only 1–6 unique patterns; 8-bar phrase blocks; pure probability gives incoherence; 60–70% stylistic accuracy is easy, >80% "exponentially difficult".

### Cited Findings
- Corpus: 100 tracks, Breaks, Drum & Bass, Dubstep, House (1994–2010); almost all tracks use only 1–6 unique beat patterns; almost all use 8-bar phrases; sections: fade-in, intro, verse, breakdown, outro; form chosen by generating 100 random candidates scored against a first-order Markov phrase-transition table — [eContact! 14.4](https://electroacoustique.ca/en/econtact/14_4/eigenfeldt_generativeelectronica/)
- Bass lines generated from an onset-position × pitch-class probability matrix — [eContact!](https://electroacoustique.ca/en/econtact/14_4/eigenfeldt_generativeelectronica/)
- Melody/lead/pad generation listed as unfinished — [eContact!](https://electroacoustique.ca/en/econtact/14_4/eigenfeldt_generativeelectronica/)
- Stylistic accuracy 60–70% easy; beyond 80% "exponentially difficult" — [eContact!](https://electroacoustique.ca/en/econtact/14_4/eigenfeldt_generativeelectronica/)
- Project pages: [Metacreation – Generative Electronica Research Project](https://metacreation.net/generative-electronica-research-project/); GESMI paper "Generating Electronic Dance Music without Mirrors" (ISEA) — [ISEA archive](https://isea-archives.siggraph.org/?p=47713)

### Inferences
- An onset-position × pitch-class probability matrix (per 16th step) is a simple, corpus-free way to encode "which scale degrees on which 16ths" for psytrance leads (e.g. tonic high on step 1, b2/5 on off-16ths).

### Gaps
- No academic paper found on psytrance/trance lead generation specifically.

## 6. Quantitative regularities generators target

### Takeaway
Verified numbers this session are limited: listeners prefer small intervals (proximity), with consonant leaps (5th, octave) rated relatively well and m2/tritone/M7 leaps dispreferred; post-skip reversal and inertia effects are real but weak/inconsistent; climax ~53–75% through the phrase; tonic emphasized at phrase ends.

### Cited Findings
- Small intervals rated higher; ratings peaked at 7 and 12 semitones and dipped at 1, 6, 11 (as leap sizes in 3-tone contexts); inertia significant in Exp 1 (η²=.27) not Exp 2; post-skip reversal significant in Exp 2 (η²=.24) not Exp 1 — [Graves, Micheyl & Oxenham 2014 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4605576)
- Climax position mean 0.53, mode 0.75; key centeredness mean 0.31 — [Brown et al. 2001](https://core.ac.uk/download/10878073.pdf)
- Tonic at phrase end 35% vs ~20% mid-phrase (pop) — [Dai et al. 2022](https://ar5iv.labs.arxiv.org/html/2209.00182)

### Inferences
- Leap rule for the generator: allow 5ths/octaves as "jumps" (they read as consonant), avoid tritone/M7 leaps, follow a leap with stepwise motion in the opposite direction more often than not (soft, not absolute).
- Background (unverified this session): Huron's *Sweet Anticipation* (2006) reports most melodic intervals are steps (commonly cited ~70%+ of intervals ≤2 semitones in Western folk), step declination (descending steps more common), arch contour in phrases, and "regression to the mean" explaining post-skip reversal.

### Gaps
- Huron/von Hippel numerical step-vs-leap proportions not verified with a primary source this session.

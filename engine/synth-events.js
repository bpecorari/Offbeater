// Extracted from Offbeat Beginner's Workbench at e045b99. Constants, helpers and synthEvents (lead + acid).
  // Lead: two kinds, both over the root drone (the root is home, the 5th a pillar, the 3rd a colour, the rest tension
  // that resolves by step). Call & Response: 2 bars of call and 2 of response in another register, A A' B A'' over 16
  // bars with the climax in B. Microphrases: a 1-bar arpeggio phrase and a bar of air for a 3/16 ping-pong echo.
  // Each seed tries 8 candidates and keeps the one that scores best (resolution, steps, range, climax, ending).
  // Acid: Follow the bass builds each beat on the scale degree of the bass note on that beat; Free stays on the root.
  const SYN_KEYS = ['lead', 'acid'];
  const LEAD_TYPES = { call: 'Call & Response', micro: 'Microphrases' };
  // the melody's own scale (Lead and Acid), on the root of the main key; the bass keeps the Mood's scale
  const LEAD_SCALES = {
    phrygian: [0, 1, 3, 5, 7, 8, 10],
    phrydom: [0, 1, 4, 5, 7, 8, 10],
    harm: [0, 2, 3, 5, 7, 8, 11]
  };
  const LEAD_SCALE_NAMES = {
    phrydom: 'Phrygian dominant',
    phrygian: 'Phrygian',
    harm: 'Harmonic minor'
  };
  const leadScale = () => LEAD_SCALES[st.leadScale] || LEAD_SCALES.phrydom;
  // the nearest note of the melody's scale (the lower one on a tie), in any octave
  const snapLS = iv => {
    const o = Math.floor(iv / 12) * 12,
      pc = iv - o,
      c = [...leadScale(), 12].reduce((a, x) => (Math.abs(x - pc) < Math.abs(a - pc) ? x : a));
    return o + c;
  };
  // steps along the melody's scale: index <-> interval (any octave)
  const lsIndex = iv => {
    const sc = leadScale(),
      o = Math.floor(iv / 12);
    return o * sc.length + sc.indexOf(iv - o * 12);
  };
  const lsIv = k => {
    const sc = leadScale(),
      o = Math.floor(k / sc.length);
    return o * 12 + sc[k - o * sc.length];
  };
  // acid steps by function, snapped into the melody's scale: root, the note above the root, the 3rd, the 5th, the octave
  const ACID_IV = { 0: 0, 1: 2, 2: 3, 4: 7, 7: 12 };
  const ACID_RH = ['xxxxxxxxxxxxxxxx', 'xx.xxx.xxx.xxx.x', 'x.xxx.xxx.xxx.xx', 'xxx.xxx.xx.xxx.x'];
  // acid steps in scale degrees: 0 root, 1 the 2nd, 2 the 3rd, 4 the 5th, 7 the octave
  const ACID_MEL = [
    [0, 0, 4, 0, 0, 7, 0, 1],
    [0, 7, 0, 0, 4, 0, 1, 0],
    [0, 0, 1, 0, 0, 4, 0, 7],
    [0, 2, 0, 4, 0, 0, 7, 1]
  ];
  let synCache = { key: '', ev: null };
  // synth phrases are twice the bass phrase: patterns span 2 bars and change on the fills (or every other phrase)
  function synTurn(b, N) {
    if (endKind(b, N)) return true;
    if (endOf().fill !== '0') return false;
    return (b + 1) % (2 * phraseLen()) === 0;
  }
  function synthEvents(sg) {
    const key = JSON.stringify([
      sg.bars,
      sg.root,
      st.seed,
      st.leadScale,
      st.leadType,
      st.synMode,
      st.synSeed,
      st.end,
      st.phrase
    ]);
    if (synCache.key === key) return synCache.ev;
    const R = sg.root,
      N = sg.bars.length,
      { pl } = events(sg),
      follow = st.synMode !== 'free';
    // what the bass does: the interval of its first note on each beat (the acid follows it)
    const anchor = [];
    for (let b = 0; b < N; b++) {
      for (let j = 0; j < 4; j++) {
        const n = pl.find(x => x.s >= b * 16 + j * 4 && x.s < b * 16 + j * 4 + 4);
        anchor[b * 4 + j] = n ? (((n.p - R) % 12) + 12) % 12 : 0;
      }
    }
    const deg = (b, j) => (follow ? anchor[b * 4 + j] : 0);
    const ev = { lead: [], acid: [] },
      roll = k => rngOf(st.seed * 31 + (st.synSeed || DEF.synSeed)[k] * 7919 + SYN_KEYS.indexOf(k) * 104729),
      pick = (r, a) => a[Math.floor(r() * a.length)];
    {
      // lead: two kinds (LEAD_TYPES), one shared base. Notes are intervals above the lead base (R + 24).
      // The drone is the harmony: the root is home, the 5th a pillar, the 3rd a colour; the other notes are tension
      // that moves by step to the nearest rest note. Each seed tries 8 candidates and plays the one that scores best.
      const sc = leadScale(),
        type = LEAD_TYPES[st.leadType] ? st.leadType : 'call',
        pc = d => ((d % 12) + 12) % 12,
        third = sc.includes(4) ? 4 : 3,
        isStable = d => [0, 7].includes(pc(d)),
        isRest = d => [0, 7, third].includes(pc(d)),
        step = (d, k) => lsIv(lsIndex(snapLS(d)) + k),
        LO = -2,
        HI = 14,
        TOP = 16,
        inR = d => d >= LO && d <= HI,
        // the nearest rest note one step away (the flat 2nd falls to the root, the 7th rises to it, the flat 6th falls
        // to the 5th, the 4th to the 3rd)
        resOf = d => [d - 1, d + 1, d - 2, d + 2].find(x => isRest(x) && sc.includes(pc(x))) ?? snapLS(d),
        // a held note (a quarter or longer) or the one of the bar rests: a tension there moves one step to its rest note
        settle = (d, st0, len) => ((len >= 4 || (st0 === 0 && len >= 2)) && !isRest(d) ? resOf(d) : d),
        // one note of a repeat changes (the slip of a looping sequencer): a step to a neighbour, never the first note
        slip = (A, rr) => {
          if (A.length < 3) return A;
          const k = 1 + Math.floor(rr() * (A.length - 1)),
            [s0, l, d] = A[k],
            x = settle(step(d, rr() < 0.5 ? 1 : -1), s0, l);
          return A.map((n, i) => (i === k && inR(x) ? [s0, l, x] : n));
        },
        // the accent layer, apart from the notes: one pattern per seed (3+3+2, offbeats, 4+4, 3+3+3+3+4...)
        ACC = pick(rngOf(st.seed * 31 + 4243), [
          [0, 3, 6, 8, 11, 14],
          [2, 6, 10, 14],
          [0, 4, 8, 12],
          [0, 3, 6, 9, 12],
          [0, 6, 8, 14]
        ]),
        accAt = s0 => (ACC.includes(s0 % 16) ? 1.1 : 0.86);
      // ---------- Call & Response ----------
      // the Microphrases way with a sung answer: in each 2 bars a short call (4-5 notes on the 8th grid, picked on the
      // rest notes, done by step 10) and, after a breath, a shorter answer (2-3 notes, a longer last note). In 4 bars:
      // call, open answer, the call again with a new ending, closed answer. A and A' (bars 1-8) the same idea, B (9-12)
      // the call one rest note higher (the climax), A'' (13-16) back home with the last approach by step.
      // calls: half of them start on the one, half as a pickup or with an odd 16th (off the kick and bass grid)
      const CALL_RH = [
        [
          [0, 2],
          [2, 2],
          [4, 2],
          [6, 2],
          [8, 2]
        ],
        [
          [0, 3],
          [3, 3],
          [6, 2],
          [8, 2]
        ],
        [
          [0, 2],
          [4, 2],
          [6, 2],
          [8, 2],
          [10, 2]
        ],
        [
          [0, 3],
          [3, 3],
          [6, 2],
          [8, 2],
          [10, 2]
        ],
        [
          [0, 2],
          [3, 2],
          [5, 1],
          [6, 2],
          [8, 2]
        ],
        [
          [3, 1],
          [4, 2],
          [6, 2],
          [8, 2],
          [10, 2]
        ],
        [
          [2, 1],
          [3, 2],
          [6, 2],
          [8, 2],
          [11, 1]
        ],
        [
          [2, 2],
          [4, 1],
          [6, 2],
          [9, 2]
        ],
        [
          [0, 3],
          [3, 3],
          [6, 2],
          [9, 2],
          [11, 1]
        ],
        [
          [3, 2],
          [6, 2],
          [8, 1],
          [9, 2],
          [11, 1]
        ]
      ];
      // answers: [start, length, hold]; short, the echo carries their end. The last one of 16 bars is held long
      const ANS_RH = [
        [
          [2, 2],
          [6, 3, 1]
        ],
        [
          [2, 2],
          [4, 2],
          [8, 3, 1]
        ],
        [
          [6, 2],
          [8, 3, 1]
        ],
        [
          [3, 2],
          [6, 2],
          [8, 3, 1]
        ],
        [
          [5, 1],
          [6, 2],
          [10, 3, 1]
        ],
        [
          [2, 1],
          [3, 2],
          [7, 3, 1]
        ]
      ];
      const ANS_FINAL = [
        [
          [2, 2],
          [6, 2],
          [8, 7, 1]
        ],
        [
          [3, 2],
          [6, 2],
          [8, 7, 1]
        ],
        [
          [5, 1],
          [6, 2],
          [8, 7, 1]
        ]
      ];
      const genCall = rr => {
        const ladder = [0, third, 7, 12, 12 + third],
          rh = pick(rr, CALL_RH),
          i0 = pick(rr, [0, 1, 1]),
          shape = pick(rr, [
            [0, 1, 2, 1, 0],
            [0, 2, 1, 2, 0],
            [1, 0, 1, 2, 1],
            [2, 1, 0, 1, 2],
            [0, 1, 0, 2, 1],
            [1, 2, 1, 0, 1]
          ]),
          // the striking thing of this call, on a weak 8th (not 0 or 8), the same every time it comes back
          hookK = pick(
            rr,
            ['octave', 'grind', 'again', 'drop'].concat(sc.includes(1) && sc.includes(4) ? ['aug2'] : [])
          ),
          weak = rh.map(([s0], k) => k).filter(k => k > 0 && ![0, 8].includes(rh[k][0])),
          hk = weak.length ? pick(rr, weak) : -1,
          // a second note that changes in A' (bar 7), never the hook
          vk = 1 + Math.floor(rr() * (rh.length - 1)),
          aRh = [0, 1, 2, 3, 4, 5, 6].map(() => pick(rr, ANS_RH)),
          // where the answers land (8 per 16 bars): the 5th at most 3 times, the root closes bars 8 and 16, the 3rd and
          // the octave colour the others
          goals = [
            7,
            pick(rr, [third, 12, 7]),
            pick(rr, [third, 7]),
            0,
            pick(rr, [12, 7]),
            pick(rr, [12 + third, 12]),
            pick(rr, [third, 7]),
            0
          ];
        // the call on the ladder; shift moves it up the ladder (B); endAlt gives it a new ending, vary changes one more note
        const call = (shift, endAlt, vary) => {
          const top = shift ? TOP : 12,
            d = rh.map(
              (_, k) => ladder[Math.max(0, Math.min(ladder.length - 1, i0 + shift + shape[k % shape.length]))]
            );
          if (hk > 0) {
            const p = d[hk - 1];
            if (hookK === 'octave' && isStable(p) && p + 12 <= top) d[hk] = p + 12;
            else if (hookK === 'grind' && hk + 1 < d.length) {
              // the neighbour of a home note (the flat 2nd above the root, the 6th above the 5th; the leading tone below)
              const base = isStable(d[hk + 1]) ? d[hk + 1] : isStable(p) ? p : 7;
              d[hk] = step(base, sc.includes(1) ? 1 : -1);
              d[hk + 1] = base;
            } else if (hookK === 'aug2' && hk + 1 < d.length) {
              const h = d[hk + 1] >= 6 ? 12 : 0;
              d[hk] = h + 1;
              d[hk + 1] = h;
              if (hk > 1) d[hk - 1] = h + 4;
            } else if (hookK === 'again' && hk + 1 < d.length) {
              d[hk] = p;
              const up = [p + 7, p + 5].find(x => isRest(x) && x <= top);
              if (up !== undefined) d[hk + 1] = up;
            } else if (hookK === 'drop') {
              const dn = [p - 7, p - 5].find(x => isRest(x) && x >= 0);
              if (dn !== undefined) d[hk] = dn;
            }
          }
          const other = (x, up) => {
            const j = ladder.indexOf(x);
            return j < 0 ? x : (ladder[up ? j + 1 : j - 1] ?? ladder[up ? j - 1 : j + 1]);
          };
          if (endAlt) d[d.length - 1] = other(d[d.length - 1], false);
          if (vary && vk !== hk && vk < d.length - 1) {
            const x = other(d[vk], true);
            if (x <= top) d[vk] = x;
          }
          // the last note of the call goes into the echo
          return rh.map(([s0, l], k) => [s0, l, d[k], 0, 0, 0, k === d.length - 1 ? 1 : 0]);
        };
        // the answer moves its own way: by step into its goal, through a colour note (the 6th into the 5th, the flat 2nd
        // or the leading tone into the root, the 4th into the 3rd); its first note is a rest note near the call's end.
        // Its held last note goes into the echo
        const answer = (from, goal, arh) => {
          const n = arh.length,
            g = goal,
            c0 = step(g, sc.includes(1) || !isStable(g) || pc(g) === 7 ? 1 : -1),
            col = c0 <= TOP ? c0 : step(g, -1),
            out = [];
          for (let k = 0; k < n - 1; k++) {
            const pv = k ? out[k - 1][2] : from;
            let x;
            if (k === n - 2) x = col;
            else if (k === n - 3) {
              const st2 = step(col, col > g ? 1 : -1),
                near = ladder.filter(v => v !== col && v !== pv && Math.abs(v - col) <= 5);
              x = rr() < 0.5 && st2 >= LO && st2 <= TOP ? st2 : near.length ? pick(rr, near) : st2;
            } else
              x =
                pick(
                  rr,
                  ladder.filter(v => Math.abs(v - pv) <= 7 && v !== pv)
                ) ?? g;
            out.push([arh[k][0], arh[k][1], x]);
          }
          out.push([arh[n - 1][0], arh[n - 1][1], g, 0, 0, 1, 1]);
          return out;
        };
        const unit = (shift, gi, last, vary) => {
          const c1 = call(shift),
            a1 = answer(c1[c1.length - 1][2], goals[gi], aRh[gi % 7]),
            c2 = call(shift, true, vary),
            a2 = answer(c2[c2.length - 1][2], goals[gi + 1], last ? pick(rr, ANS_FINAL) : aRh[(gi + 1) % 7]);
          return [c1, a1, c2, a2];
        };
        const A = unit(0, 0),
          A2 = unit(0, 2, false, true),
          bars = [];
        // B: the whole call climbs until its top note is at least a minor 3rd above everything in A and A'
        const aPeak = Math.max(...[...A, ...A2].flat().map(n => n[2])),
          bSh = [1, 2, 3].find(k => Math.max(...call(k).map(n => n[2])) >= aPeak + 3) ?? 2;
        if (N >= 16) bars.push(...A, ...A2, ...unit(bSh, 4), ...unit(0, 6, true));
        else bars.push(...A, A2[0], A2[1], A2[2], unit(0, 6, true)[3]);
        while (bars.length < N) bars.push(...bars.slice(0, Math.min(16, N - bars.length)).map(b => b.map(n => [...n])));
        // the last bar: its last three notes stay within a 4th, the root reached by a step
        const lb = bars[N - 1],
          n = lb.length;
        if (n >= 3) {
          const c = lb[n - 1][2],
            ap = lb[n - 2][2],
            pre = lb[n - 3][2];
          if (Math.abs(ap - c) > 2) lb[n - 2] = [lb[n - 2][0], lb[n - 2][1], step(c, sc.includes(1) ? 1 : -1)];
          const a2 = lb[n - 2][2];
          if (Math.abs(pre - a2) > 5) lb[n - 3] = [lb[n - 3][0], lb[n - 3][1], step(a2, a2 > c ? 1 : -1)];
        }
        return bars;
      };
      // ---------- Microphrases ----------
      // a 1-bar phrase (an 8th-note arpeggio with 16th gaps, octave accents on top), then a bar of air that the
      // rhythmic echo (3/16, ping-pong) fills. Over 16 bars: the phrase, its answer, the phrase, a closing; then the
      // same higher, with the climax in bar 11, and the last closing on the root
      const RH_MICRO = [
        [
          [0, 2],
          [2, 2],
          [4, 2],
          [6, 1],
          [8, 2],
          [10, 2],
          [12, 2]
        ],
        [
          [0, 2],
          [2, 1],
          [4, 2],
          [6, 2],
          [8, 2],
          [11, 2],
          [14, 2]
        ],
        [
          [0, 1],
          [2, 2],
          [4, 2],
          [6, 2],
          [9, 2],
          [12, 3]
        ],
        [
          [0, 2],
          [3, 2],
          [6, 2],
          [8, 2],
          [10, 2],
          [12, 2]
        ],
        [
          [0, 2],
          [2, 2],
          [5, 2],
          [8, 2],
          [10, 2],
          [13, 3]
        ],
        [
          [0, 2],
          [2, 2],
          [4, 1],
          [6, 2],
          [8, 1],
          [10, 2],
          [12, 4]
        ]
      ];
      const genMicro = rr => {
        const rhA = pick(rr, RH_MICRO),
          rh2 = pick(
            rr,
            RH_MICRO.filter(x => x !== rhA && x.length >= 5)
          ),
          // the arpeggio walks a ladder of rest notes; a scale note between them now and then
          ladder = [0, third, 7, 12, 12 + third],
          i0 = pick(rr, [1, 1, 2, 3]),
          shape = pick(rr, [
            [0, 1, 2, 3, 2, 1, 2, 0],
            [0, 1, 2, 1, 3, 2, 1, 0],
            [0, 2, 1, 3, 2, 4, 3, 1],
            [2, 1, 0, 1, 2, 3, 2, 1],
            [0, 1, 0, 2, 1, 3, 2, 0]
          ]),
          passK = 1 + Math.floor(rr() * (rhA.length - 2)),
          _pickup = rr() < 0.4;
        // the answer keeps the first half of the phrase and turns its second half around
        const tail = pick(rr, [
          [3, 2, 1, 0, 1, 0, 1, 0],
          [1, 2, 3, 2, 1, 2, 1, 0],
          [2, 3, 2, 1, 0, 1, 2, 1]
        ]);
        // a phrase: its rhythm, a shift on the ladder, an end note, the answer's turned second half, a mirrored
        // arpeggio, and where its octave accent sits (it moves from phrase to phrase)
        const phr = (shift, end, turn, o = {}) => {
          const rh = o.rh || rhA,
            octK = rh.findIndex(([s0]) => s0 === (o.oct ?? 6));
          const d = rh.map(([s0, l], k) => {
            const sh0 = turn && s0 >= 8 ? tail : shape,
              sh = o.mirror ? sh0.map(x => 3 - x) : sh0,
              j = Math.max(0, Math.min(ladder.length - 1, i0 + shift + sh[k % sh.length] - 1));
            let x = ladder[j];
            if (k === passK) x = step(x, rr() < 0.5 ? 1 : -1);
            return x;
          });
          const ugly = (x, y) => [6, 10, 11].includes(Math.abs(x - y)) || Math.abs(x - y) > 12;
          // the octave accent: one note jumps up an octave (under the top, never into an ugly leap)
          if (
            octK > 0 &&
            d[octK] + 12 <= TOP &&
            !ugly(d[octK - 1], d[octK] + 12) &&
            !(d[octK + 1] !== undefined && ugly(d[octK] + 12, d[octK + 1]))
          )
            d[octK] += 12;
          // the echo repeats the last note into the air: it rests on the root or the 5th
          const l = d[d.length - 1];
          d[d.length - 1] =
            end !== undefined
              ? end
              : isStable(l)
                ? l
                : [l - 1, l + 1, l - 2, l + 2, l - 3, l + 3, l - 4, l + 4].find(x => isStable(x) && x >= 0 && x <= TOP);
          for (let k = 1; k < d.length; k++)
            if (ugly(d[k - 1], d[k]) && k !== octK) {
              const c = ladder
                .concat(ladder.map(x => x - 12))
                .filter(
                  x =>
                    x >= 0 &&
                    !ugly(d[k - 1], x) &&
                    (k === d.length - 1 ? (end !== undefined ? pc(x) === pc(end) : isStable(x)) : true)
                );
              if (c.length) d[k] = c.reduce((a, b) => (Math.abs(b - d[k]) < Math.abs(a - d[k]) ? b : a));
            }
          return rh.map(([s0, l], k) => [s0, l, d[k], 0, k === octK ? 1 : 0]);
        };
        const P = phr(0, undefined, false, { oct: 6 }),
          ans = phr(0, 7, true, { oct: 10 }),
          close = phr(0, 0, true, { oct: 4 }),
          up = phr(1, undefined, false, {
            rh: rh2,
            oct: 8,
            mirror: true
          }),
          peak = phr(2, undefined, false, { rh: rh2, oct: 6 }),
          up2 = phr(1, 7, true, { rh: rh2, oct: 10, mirror: true }),
          last = phr(0, 0, false, { oct: 8 }),
          // a pickup in the air bar: a step into the next phrase, from the side nearer the last note (none if far)
          air = (from, to) => {
            const c = [step(to, -1), step(to, 1)]
              .filter(x => x >= 0 && x <= TOP)
              .sort((x, y) => Math.abs(x - from) - Math.abs(y - from))[0];
            return rr() < 0.65 && c !== undefined && Math.abs(c - from) <= 7 && ![6].includes(Math.abs(c - from))
              ? [[14, 2, c]]
              : [];
          };
        const seq = N >= 16 ? [P, ans, slip(P, rr), close, up, peak, up2, last] : [P, ans, slip(P, rr), last];
        const bars = [];
        seq.forEach((X, i) => {
          bars.push(X);
          const nx = seq[i + 1];
          bars.push(nx ? air(X[X.length - 1][2], nx[0][2]) : []);
        });
        while (bars.length < N) bars.push(...bars.slice(0, Math.min(16, N - bars.length)).map(b => b.map(n => [...n])));
        return bars.slice(0, N);
      };
      // ---------- the score: what the research and our listening found ----------
      const score = bars => {
        const flat = bars.flatMap((X, b) =>
          X.map(n => ({
            t: b * 16 + n[0],
            l: n[1],
            d: n[2],
            ch: n[3]
          }))
        );
        let s = 0,
          steps = 0,
          leaps = 0,
          iv = 0,
          run = 1,
          runs = 0;
        flat.forEach((n, i) => {
          const a = flat[i + 1];
          if (!a || a.t - (n.t + n.l) >= 4) {
            if (!isStable(n.d) && !n.ch) s -= 4; // a line stops on tension
            return;
          }
          const j = Math.abs(a.d - n.d);
          iv++;
          if (j <= 2) steps++;
          if (j >= 8) leaps++;
          if ([6, 10, 11].includes(j) || j > 12) s -= 3;
          run = j === 0 ? run + 1 : 1;
          if (run > 3) s -= 2;
          if (!isRest(n.d) && !n.ch) {
            const b = flat[i + 2],
              ok = j <= 2 && (isRest(a.d) || (b && Math.abs(b.d - a.d) <= 2 && isRest(b.d)));
            if (!ok) s -= 1;
          }
          if (n.l >= 4 && !isRest(n.d)) s -= 2;
          const c = flat[i + 2],
            e = flat[i + 3];
          if (
            c &&
            e &&
            Math.sign(a.d - n.d) === Math.sign(c.d - a.d) &&
            Math.sign(c.d - a.d) === Math.sign(e.d - c.d) &&
            a.d !== n.d
          )
            runs++;
        });
        if (iv) {
          // a lead moves mostly by 3rds, 4ths and 5ths over the drone (steps about a quarter), few leaps of a 6th or more
          s -= Math.abs(steps / iv - 0.25) * 8;
          s -= Math.max(0, leaps / iv - 0.12) * 20;
        }
        s += Math.min(runs, 12) * 0.4;
        for (let p = 0; p + 4 <= bars.length; p += 4) {
          const ds = bars
            .slice(p, p + 4)
            .flat()
            .map(n => n[2]);
          const k = new Set(ds).size;
          if (ds.length) s -= Math.max(0, 5 - k) * 1.5 + Math.max(0, k - 9);
        }
        // no note over 35% of all notes (a line stuck on one pitch)
        const cnt = {};
        flat.forEach(n => (cnt[pc(n.d)] = (cnt[pc(n.d)] || 0) + 1));
        s -= Math.max(0, Math.max(...Object.values(cnt)) / Math.max(1, flat.length) - 0.35) * 30;
        const lastN = flat[flat.length - 1];
        if (!lastN || pc(lastN.d) !== 0) s -= 6;
        if (bars.length >= 16) {
          const pk = Math.max(...flat.map(n => n.d)),
            at = flat.filter(n => n.d === pk);
          if (at.every(n => n.t >= 128 && n.t < 192)) s += 3;
          else s -= 3;
          if (at.length > 2) s -= 1;
        }
        return s;
      };
      let best = null,
        bestS = -1e9;
      for (let c = 0; c < 8; c++) {
        const rr = rngOf(st.seed * 31 + (st.synSeed || DEF.synSeed).lead * 7919 + 1013 * (c + 1)),
          bars = (type === 'micro' ? genMicro : genCall)(rr),
          s = score(bars);
        if (s > bestS) {
          bestS = s;
          best = bars;
        }
      }
      const bars = best,
        life = rngOf(st.seed * 31 + (st.synSeed || DEF.synSeed).lead * 7919 + 99991),
        gate = type === 'micro' ? 0.6 + 0.15 * life() : 0.62 + 0.12 * life();
      ev.leadType = type;
      for (let b = 0; b < N; b++) {
        const notes = (bars[b] || []).filter(n => n[2] >= LO && n[2] <= TOP).sort((x, y) => x[0] - y[0]);
        const nx = bars[b + 1],
          silentNext = type === 'call' && b + 1 < N && (!nx || !nx.length),
          q = b % 4,
          role = [0.92, 0.85, 1, 0.9][q],
          c16 = b % 16,
          cut = c16 <= 12 ? c16 / 12 : (16 - c16) / 4,
          // one glide per bar at most (6 bars in 10, Call & Response): a step up into a held note bends up
          gk =
            type === 'call' && life() < 0.25
              ? notes.findIndex(
                  (n, k) =>
                    k &&
                    !notes[k - 1][3] &&
                    n[1] >= 3 &&
                    n[0] - notes[k - 1][0] <= 4 &&
                    n[2] - notes[k - 1][2] >= 1 &&
                    n[2] - notes[k - 1][2] <= 3
                )
              : -1;
        notes.forEach(([s0, len, d, chroma, oct, hold, tip], k) => {
          const e = k + 1 < notes.length ? notes[k + 1][0] : 16,
            acc =
              role *
              (type === 'call' && c16 >= 8 && c16 < 12 ? 1.18 : 1) *
              accAt(s0) *
              (oct ? 1.15 : 1) *
              (s0 % 2 && len < 3 ? 0.78 : 1) *
              (0.94 + 0.12 * life());
          ev.lead.push({
            s: b * 16 + s0,
            e: b * 16 + Math.min(s0 + (hold ? len : Math.max(1, len * gate)), e),
            p: R + 24 + d,
            acc: Math.max(0.4, Math.min(1.15, acc)),
            ...(chroma ? { chroma: 1 } : {}),
            ...(type === 'micro' ? { ech: 1 } : tip ? { ech: 2 } : {}),
            ...(silentNext && k === notes.length - 1 ? { thr: 1 } : {}),
            ...(k === gk ? { gl: R + 24 + notes[k - 1][2] } : {}),
            cut
          });
        });
      }
    }
    {
      // acid: 16ths with accents and slides; the filter opens and closes over 8 bars
      // 2-bar cells (two rhythms, the melody runs on, own accents and slides per bar); the filter cycle is 16 bars
      const r = roll('acid'),
        rh = [pick(r, ACID_RH), pick(r, ACID_RH)],
        mel = pick(r, ACID_MEL),
        melB = pick(
          r,
          ACID_MEL.filter(x => x !== mel)
        ),
        acc = [0, 1].map(() => [...Array(16)].map((_, i) => i % 4 === 2 || r() < 0.2)),
        sl = [0, 1].map(() => [...Array(16)].map(() => r() < 0.18));
      let m = 0;
      for (let b = 0; b < N; b++) {
        const h = b % 2,
          M = synTurn(b - h + 1, N) ? melB : mel,
          cut = 0.5 - 0.5 * Math.cos((2 * Math.PI * (b % 16)) / 16);
        if (!h) m = 0;
        for (let i = 0; i < 16; i++)
          if (rh[h][i] === 'x') {
            // kept inside one octave above its base (two octaves over the root): higher notes fold down an octave
            const iv = snapLS(deg(b, i >> 2) + ACID_IV[M[m++ % M.length]]);
            ev.acid.push({
              s: b * 16 + i,
              e: b * 16 + i + 0.6,
              p: R + 24 + (iv > 12 ? iv - 12 : iv),
              acc: acc[h][i] ? 1 : 0,
              slide: sl[h][i],
              cut
            });
          }
      }
      ev.acid.forEach((n, i) => {
        const nx = ev.acid[i + 1];
        if (n.slide && nx && nx.s === n.s + 1) {
          n.to = nx.p;
          n.e = n.s + 1.02;
        } else n.slide = false;
      });
    }
    synCache = { key, ev };
    return ev;
  }

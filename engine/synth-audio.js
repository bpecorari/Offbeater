// Extracted audio: throw and rhythmic echoes, the lead and acid voices, scheduling.
  let synBus = null,
    synDelay = null;
  const synGain = () => {
    const v = st.synLvl ?? DEF.synLvl;
    return v * v;
  };
  // lead: saw + slightly detuned square, a soft filter pluck that stays open a little, longer notes than a pluck
  // the echo of a throw: dotted 8th, darker and longer than the normal one; built per bar so a requeue removes it
  function throwOf(sx, to) {
    const inp = ctx.createGain(),
      dly = ctx.createDelay(1),
      lp = ctx.createBiquadFilter(),
      fb = ctx.createGain(),
      wet = ctx.createGain();
    dly.delayTime.value = 3 * sx;
    lp.type = 'lowpass';
    lp.frequency.value = 2200;
    fb.gain.value = 0.62;
    wet.gain.value = 0.42;
    inp.connect(dly);
    dly.connect(lp);
    lp.connect(fb);
    fb.connect(dly);
    lp.connect(wet);
    wet.connect(to); // through the lead's bus: the synth volume applies
    return inp;
  }
  // the rhythmic echo: 3/16 ping-pong (left, then right), filtered, a few repeats; built per bar. Microphrases send
  // every note; Call & Response send the ends of its calls and answers into a softer one
  function echoOf(sx, to, soft) {
    const inp = ctx.createGain(),
      dL = ctx.createDelay(1),
      dR = ctx.createDelay(1),
      lp = ctx.createBiquadFilter(),
      fb = ctx.createGain(),
      pL = ctx.createStereoPanner(),
      pR = ctx.createStereoPanner(),
      wet = ctx.createGain();
    dL.delayTime.value = dR.delayTime.value = 3 * sx;
    lp.type = 'lowpass';
    lp.frequency.value = 3200;
    fb.gain.value = soft ? 0.35 : 0.5;
    pL.pan.value = -0.7;
    pR.pan.value = 0.7;
    wet.gain.value = soft ? 0.3 : 0.55;
    inp.connect(lp);
    lp.connect(dL);
    dL.connect(pL);
    dL.connect(dR);
    dR.connect(pR);
    dR.connect(fb);
    fb.connect(dL);
    pL.connect(wet);
    pR.connect(wet);
    wet.connect(to);
    return inp;
  }
  // n: the lead note (p pitch, acc accent, thr throw, ech rhythmic echo, gl glide from this pitch, cut filter 0-1)
  function leadSyn(t, dur, n, out) {
    const { p, acc, thr, gl } = n,
      cut = n.cut ?? 0.5;
    const o = ctx.createOscillator(),
      o2 = ctx.createOscillator(),
      f = ctx.createBiquadFilter(),
      hp = ctx.createBiquadFilter(),
      g = ctx.createGain(),
      lv = 0.2 * acc,
      end = t + Math.max(0.12, dur);
    o.type = 'sawtooth';
    o2.type = 'square';
    o2.detune.value = 7;
    if (gl) {
      // the glide: the note starts on the pitch before it and bends up (about 60 ms)
      for (const x of [o, o2]) {
        x.frequency.setValueAtTime(hz(gl), t);
        x.frequency.exponentialRampToValueAtTime(hz(p), t + 0.06);
      }
    } else o.frequency.value = o2.frequency.value = hz(p);
    f.type = 'lowpass';
    f.Q.value = 2;
    // the accent opens the filter too, so dynamics change the tone and not only the level
    f.frequency.setValueAtTime((1600 + 2600 * acc) * (0.7 + 0.6 * cut), t);
    f.frequency.exponentialRampToValueAtTime((700 + 300 * acc) * (0.8 + 0.4 * cut), t + 0.25);
    hp.type = 'highpass';
    hp.frequency.value = 160;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(lv, t + 0.005);
    g.gain.exponentialRampToValueAtTime(lv * 0.45, end - 0.04);
    g.gain.linearRampToValueAtTime(0.0001, end + 0.06);
    o.connect(f);
    o2.connect(f);
    f.connect(hp);
    hp.connect(g);
    g.connect(out.l);
    g.connect(out.d);
    if (thr && out.t) g.connect(out.t);
    if (n.ech === 1 && out.e) g.connect(out.e);
    if (n.ech === 2 && out.e2) g.connect(out.e2);
    o.start(t);
    o2.start(t);
    o.stop(end + 0.08);
    o2.stop(end + 0.08);
  }
  function acidSyn(t, dur, n, sx, out) {
    const o = ctx.createOscillator(),
      f = ctx.createBiquadFilter(),
      hp = ctx.createBiquadFilter(),
      g = ctx.createGain();
    o.type = 'sawtooth';
    o.frequency.setValueAtTime(hz(n.p), t);
    if (n.to) {
      o.frequency.setValueAtTime(hz(n.p), t + 0.7 * sx);
      o.frequency.exponentialRampToValueAtTime(hz(n.to), t + dur);
    }
    const c = 300 + 2400 * n.cut,
      top = c * (n.acc ? 2.4 : 1.4);
    f.type = 'lowpass';
    f.Q.value = 14;
    f.frequency.setValueAtTime(top, t);
    f.frequency.exponentialRampToValueAtTime(Math.max(150, c * 0.35), t + 0.13);
    hp.type = 'highpass';
    hp.frequency.value = 140;
    const lv = n.acc ? 0.22 : 0.15;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(lv, t + 0.003);
    g.gain.setValueAtTime(lv, t + dur - 0.01);
    g.gain.linearRampToValueAtTime(0.0001, t + dur);
    o.connect(f);
    f.connect(hp);
    hp.connect(g);
    g.connect(out.s);
    o.start(t);
    o.stop(t + dur + 0.02);
  }
  function scheduleSynths(b, T, sx, kickOn, out) {
    const S = st.syn || {};
    if (!SYN_KEYS.some(k => S[k])) return;
    const ev = synthEvents(song),
      inBar = n => n.s >= b * 16 && n.s < b * 16 + 16,
      O = T - b * 16 * sx,
      lv = synGain();
    // sidechain breath with the kick, like the reese layer: on the dry sound and on what goes into the echo
    // the lead (out.l) breathes less, so its notes on the kick keep their attack
    [out.s, out.d, out.l].forEach(g => {
      const depth = g === out.l ? 0.6 : 0.25;
      for (let j = 0; j < 4; j++) {
        const t0 = T + j * 4 * sx;
        if (kickOn) {
          g.gain.setValueAtTime(lv * depth, t0);
          g.gain.linearRampToValueAtTime(lv, t0 + Math.min(0.16, 3 * sx));
        } else g.gain.setValueAtTime(lv, t0);
      }
    });
    if (S.lead) {
      const L = ev.lead.filter(inBar);
      // a throw: the last note before silence also goes into its own longer echo (about a bar and a half)
      if (L.some(n => n.thr)) out.t = throwOf(sx, out.l);
      if (L.some(n => n.ech === 1)) out.e = echoOf(sx, out.l);
      // Call & Response: a softer echo on the ends of its call and answer
      if (L.some(n => n.ech === 2)) out.e2 = echoOf(sx, out.l, true);
      L.forEach(n => leadSyn(O + n.s * sx, (n.e - n.s) * sx, n, out));
    }
    if (S.acid) ev.acid.filter(inBar).forEach(n => acidSyn(O + n.s * sx, (n.e - n.s) * sx, n, sx, out));
  }

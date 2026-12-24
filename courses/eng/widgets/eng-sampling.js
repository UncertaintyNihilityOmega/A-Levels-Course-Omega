// eng-sampling: sampling, quantisation and aliasing. data-f (Hz) data-fs (Hz) data-bits (1-8) data-wave="sine|square|speech"
(function () {
  'use strict';
  const RANGE = { f: [1, 20], fs: [2, 100], bits: [1, 8] };
  // parts of each signal as [multiple of f, amplitude in volts]; the input range of the converter is -1 to +1 V
  const WAVES = {
    sine: [[1, 0.9]],
    square: [1, 3, 5, 7].map((k) => [k, 0.75 * 4 / (Math.PI * k)]),
    speech: [[1, 0.5], [2, 0.3], [3, 0.2]]
  };
  const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
  const tidy = (x) => Math.round(x * 1000) / 1000;

  // the frequency between -fs/2 and fs/2 that gives the same samples as a sine at f
  function folded(f, fs) { return tidy(f - fs * Math.round(f / fs)); }
  function aliasOf(f, fs) { return Math.abs(folded(f, fs)); }

  function quantise(x, bits) {
    const levels = Math.pow(2, bits), step = 2 / levels;
    const code = clamp(Math.floor((x + 1) / step + 1e-9), 0, levels - 1);
    return { code, value: -1 + (code + 0.5) * step, step };
  }

  function model(f, fs, bits, wave) {
    const parts = (WAVES[wave] || WAVES.sine).map(([k, a]) => ({ f: tidy(k * f), a }));
    const fold = parts.map((p) => {
      const signed = folded(p.f, fs), fa = Math.abs(signed);
      const lost = Math.abs(fa - fs / 2) < 1e-6;
      return { f: p.f, a: p.a, signed, fa, lost, aliased: p.f > fs / 2 + 1e-9 };
    });
    const sum = new Map();
    fold.forEach((p) => { if (!p.lost && p.fa > 1e-9) sum.set(p.fa, (sum.get(p.fa) || 0) + p.a * Math.sign(p.signed)); });
    const out = Array.from(sum, ([fa, a]) => ({ f: fa, a })).filter((p) => Math.abs(p.a) > 1e-9).sort((x, y) => x.f - y.f);
    const x = (t) => parts.reduce((v, p) => v + p.a * Math.sin(2 * Math.PI * p.f * t), 0);
    const y = (t) => out.reduce((v, p) => v + p.a * Math.sin(2 * Math.PI * p.f * t), 0);
    const bad = fold.filter((p) => p.aliased || p.lost);
    let words;
    if (!bad.length) words = parts.length === 1 ? parts[0].f + ' Hz is kept: it is below the Nyquist limit.' : 'All parts are kept: they are below the Nyquist limit.';
    else words = bad.map((p) => p.lost ? p.f + ' Hz is at the Nyquist limit and this sine is lost'
      : p.fa < 1e-9 ? p.f + ' Hz aliased to 0 Hz (a constant)' : p.f + ' Hz aliased to ' + p.fa + ' Hz').join('; ') + '.';
    return { f, fs, bits, wave, parts, fold, out, x, y, step: 2 / Math.pow(2, bits), rate: tidy(fs * bits), nyq: fs / 2, top: parts[parts.length - 1].f, aliased: fold.some((p) => p.aliased), words };
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { model, aliasOf, folded, quantise, RANGE, WAVES }; return; }

  W.register('eng-sampling', function (el, opts) {
    const { body } = W.frame(el, 'Sampling and aliasing', 'Samples, steps and what comes back');
    const bad = [];
    const num = (raw, def, key, name) => {
      if (raw === undefined) return def;
      const x = Number(raw), [lo, hi] = RANGE[key];
      if (String(raw).trim() === '' || !isFinite(x)) { bad.push(name + ' is not a number'); return def; }
      if (x < lo || x > hi) bad.push(name + ' is limited to ' + lo + ' to ' + hi);
      return clamp(key === 'bits' ? Math.round(x) : x, lo, hi);
    };
    let wave = opts.wave === undefined ? 'sine' : String(opts.wave).trim().toLowerCase();
    if (!Object.prototype.hasOwnProperty.call(WAVES, wave)) { bad.push('data-wave must be sine, square or speech'); wave = 'sine'; }
    const s = { f: num(opts.f, 7, 'f', 'data-f'), fs: num(opts.fs, 10, 'fs', 'data-fs'), bits: num(opts.bits, 3, 'bits', 'data-bits'), wave };
    const now = () => model(s.f, s.fs, s.bits, s.wave);
    let m = now();

    const names = [['sine', 'Sine'], ['square', 'Square'], ['speech', 'Speech-like']];
    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Signal' });
    const btns = names.map(([k, text]) => W.h('button', { class: 'w-tab', type: 'button', text, 'aria-pressed': String(s.wave === k), onclick: () => { s.wave = k; btns.forEach((b, i) => b.setAttribute('aria-pressed', String(names[i][0] === k))); update(); } }));
    tabs.append(...btns);
    const slider = (label, key, step) => W.sliderNum({ label, min: RANGE[key][0], max: RANGE[key][1], step, value: s[key], oninput: (v) => { const x = Number(v); if (isFinite(x)) { s[key] = clamp(key === 'bits' ? Math.round(x) : x, RANGE[key][0], RANGE[key][1]); update(); } } });
    body.append(
      W.h('div', { class: 'w-row' }, tabs),
      W.h('div', { class: 'w-row' }, slider('Signal frequency f / Hz', 'f', 0.5).el, slider('Sampling frequency / Hz', 'fs', 0.5).el),
      W.h('div', { class: 'w-row' }, slider('Number of bits', 'bits', 1).el)
    );
    if (bad.length) body.append(W.h('p', { class: 'w-err', text: 'Adjusted: ' + bad.join('; ') + '.' }));

    const windowOf = () => clamp(6 / s.f, 0.3, 1);
    // axes with every label outside the plotting area, so no label sits on a curve
    function frameAxes(ctx, w, h, col, view, xlabel, ylabel, yticks) {
      const L = 36, R = 10, T = 20, B = 34;
      const X = (x) => L + (x - view.x0) / (view.x1 - view.x0) * (w - L - R);
      const Y = (y) => h - B - (y - view.y0) / (view.y1 - view.y0) * (h - T - B);
      ctx.font = '12px ' + col.font; ctx.lineWidth = 1; ctx.strokeStyle = col.rule; ctx.fillStyle = col.ink2;
      ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
      yticks.forEach((v) => { ctx.beginPath(); ctx.moveTo(L, Y(v)); ctx.lineTo(w - R, Y(v)); ctx.stroke(); ctx.fillText(String(v), L - 5, Y(v)); });
      ctx.textAlign = 'center'; ctx.textBaseline = 'top';
      W.ticks(view.x0, view.x1, w < 420 ? 4 : 8).forEach((v) => {
        if (v < view.x0 - 1e-9 || v > view.x1 + 1e-9) return;
        ctx.beginPath(); ctx.moveTo(X(v), h - B); ctx.lineTo(X(v), h - B + 4); ctx.stroke();
        ctx.fillText(String(tidy(v)), Math.min(X(v), w - 12), h - B + 5);
      });
      ctx.strokeStyle = col.ink2; ctx.beginPath(); ctx.moveTo(L, T); ctx.lineTo(L, h - B); ctx.lineTo(w - R, h - B); ctx.stroke();
      ctx.textAlign = 'right'; ctx.textBaseline = 'bottom'; ctx.fillText(xlabel, w - R, h - 2);
      ctx.textAlign = 'left'; ctx.textBaseline = 'top'; ctx.fillText(ylabel, 4, 2);
      return { X, Y };
    }
    const time = W.canvas(body, {
      height: 230, label: 'Signal, samples and the wave through the samples',
      describe: () => 'Over ' + W.fmt(windowOf(), 2) + ' seconds: the signal, ' + s.fs + ' samples a second rounded to ' + Math.pow(2, s.bits) + ' levels, and the smooth wave through the samples. ' + m.words,
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 140 || h < 100) return;
        const T = windowOf();
        const a = frameAxes(ctx, w, h, col, { x0: 0, x1: T, y0: -1.25, y1: 1.25 }, 'time / s', 'volts', [-1, -0.5, 0, 0.5, 1]);
        const line = (fn, colour, width, dash) => {
          ctx.strokeStyle = colour; ctx.lineWidth = width; ctx.setLineDash(dash || []);
          ctx.beginPath();
          const n = Math.max(2, Math.round(w * 1.5));
          for (let i = 0; i <= n; i++) { const t = T * i / n; if (i) ctx.lineTo(a.X(t), a.Y(fn(t))); else ctx.moveTo(a.X(t), a.Y(fn(t))); }
          ctx.stroke(); ctx.setLineDash([]);
        };
        line(m.x, col.sc, 2);
        const count = Math.floor(T * s.fs + 1e-9), dt = 1 / s.fs;
        ctx.strokeStyle = col.ink2; ctx.lineWidth = 1.4; ctx.beginPath();
        for (let i = 0; i <= count; i++) {
          const v = quantise(m.x(i * dt), s.bits).value, t0 = i * dt, t1 = Math.min(T, (i + 1) * dt);
          if (t0 > T + 1e-9) break;
          if (i) ctx.lineTo(a.X(t0), a.Y(v)); else ctx.moveTo(a.X(t0), a.Y(v));
          ctx.lineTo(a.X(t1), a.Y(v));
        }
        ctx.stroke();
        line(m.y, col.red, 1.8, [7, 4]);
        ctx.fillStyle = col.ink;
        for (let i = 0; i <= count; i++) { const t = i * dt; ctx.beginPath(); ctx.arc(a.X(t), a.Y(m.x(t)), 3, 0, 2 * Math.PI); ctx.fill(); }
      }
    });
    body.append(W.h('p', { class: 'w-note', text: 'Solid curve: the signal. Dots: the samples. Steps: the samples rounded to the nearest level. Dashed curve: the smooth wave through the unrounded samples, which is what an ideal converter gives back.' }));

    const spec = W.canvas(body, {
      height: 170, label: 'Spectrum of the signal and of what comes back',
      describe: () => 'Signal frequencies: ' + m.parts.map((p) => p.f + ' Hz').join(', ') + '. Frequencies that come back: ' + (m.out.length ? m.out.map((p) => p.f + ' Hz').join(', ') : 'none') + '. Nyquist limit ' + m.nyq + ' Hz.',
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 140 || h < 90) return;
        const xmax = Math.max(m.top, s.fs) * 1.12;
        const a = frameAxes(ctx, w, h, col, { x0: 0, x1: xmax, y0: 0, y1: 1.45 }, 'frequency / Hz', 'amplitude / V', [0, 0.5, 1]);
        ctx.setLineDash([3, 3]); ctx.strokeStyle = col.ink2; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(a.X(m.nyq), a.Y(0)); ctx.lineTo(a.X(m.nyq), a.Y(1.25)); ctx.stroke(); ctx.setLineDash([]);
        ctx.font = '12px ' + col.font; ctx.textBaseline = 'top'; ctx.textAlign = 'left';
        ctx.fillStyle = col.ink2; ctx.fillText('fs/2', a.X(m.nyq) + 4, a.Y(1.27));
        const used = [{ x: a.X(m.nyq) + 16, y: a.Y(1.27) + 13, half: 12 }]; // the fs/2 label, then the rings
        const ring = (p) => ({ x: a.X(p.f) + 3, y: a.Y(Math.min(1.2, Math.abs(p.a))) });
        m.out.forEach((p) => { const q = ring(p); used.push({ x: q.x, y: q.y + 7, half: 5 }); });
        const top = a.Y(1.2) - 2;
        const label = (x, y, text, colour) => {
          let yy = y - 7;
          const half = ctx.measureText(text).width / 2;
          x = Math.min(w - half - 2, Math.max(a.X(0) + half + 2, x));
          const clash = (v) => used.some((u) => Math.abs(u.x - x) < u.half + half + 3 && Math.abs(u.y - v) < 13);
          while (clash(yy) && yy > top) yy -= 13;
          if (clash(yy) || yy < top) return; // no room: the frequency is in the table below
          used.push({ x, y: yy, half });
          ctx.fillStyle = colour; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom'; ctx.fillText(text, x, yy);
        };
        m.parts.forEach((p) => {
          const x = a.X(p.f), y = a.Y(Math.abs(p.a));
          ctx.strokeStyle = col.sc; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, a.Y(0)); ctx.lineTo(x, y); ctx.stroke();
          label(x, y, String(p.f), col.ink);
        });
        m.out.forEach((p) => {
          const { x, y } = ring(p);
          ctx.strokeStyle = col.red; ctx.lineWidth = 2; ctx.setLineDash([5, 3]); ctx.beginPath(); ctx.moveTo(x, a.Y(0)); ctx.lineTo(x, y); ctx.stroke(); ctx.setLineDash([]);
          ctx.beginPath(); ctx.arc(x, y, 4, 0, 2 * Math.PI); ctx.stroke();
          if (!m.parts.some((q) => Math.abs(q.f - p.f) < 1e-6)) label(x, y, 'alias ' + p.f, col.ink);
        });
      }
    });
    body.append(W.h('p', { class: 'w-note', text: 'Solid lines: frequencies in the signal. Dashed lines with rings: frequencies that come back from the samples. An ideal converter with no anti-aliasing filter is assumed; the square wave stops at its seventh harmonic.' }));

    const out = W.readout([['nyq', 'Nyquist limit (highest frequency kept)'], ['top', 'Highest frequency in the signal'], ['al', 'What happens'], ['res', 'Resolution (range 2 V)'], ['rate', 'Data rate']]);
    body.append(out.el);
    function update() {
      m = now();
      out.set('nyq', tidy(m.nyq) + ' Hz');
      out.set('top', m.top + ' Hz');
      out.set('al', m.words);
      out.set('res', W.fmt(m.step * 1000, 3) + ' mV (' + Math.pow(2, s.bits) + ' levels)');
      out.set('rate', tidy(m.rate) + ' bit/s');
      time.redraw(); spec.redraw();
    }
    update();
  });
})();

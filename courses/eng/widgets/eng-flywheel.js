/* eng-flywheel: speed ripple of a shaft with a flywheel. Owner: package P5, chapter eng.rotation.
   data-i (kg m2, 0.2-10, default 2), data-speed (mean rev/min, 200-3000, default 600), data-load="constant|press",
   data-torque (mean torque T0 in N m, 10-300, default 100).
   Model: I dw/dt = T_drive(theta) - T_load(theta), T_drive = T0 (1 + 1.5 sin 2theta). The load has the same mean T0:
   steady, or a press stroke of 6 T0 from 180 to 240 degrees. Energy is integrated over theta, so no time drift.
   Mean speed = (w_max + w_min) / 2, which makes dE = I w_mean^2 Cs exact. */
(function () {
  'use strict';
  const STEPS = 720, TAU = 2 * Math.PI;
  const drive = (T0, th) => T0 * (1 + 1.5 * Math.sin(2 * th));
  const loadAt = (T0, th, press) => {
    if (!press) return T0;
    const t = ((th % TAU) + TAU) % TAU;
    return t >= Math.PI && t < 4 * Math.PI / 3 ? 6 * T0 : 0;
  };
  // I kg m2, N mean rev/min, T0 N m. Returns { dE, wMean, wMin, wMax, Cs, stall, w: speed (rad/s) at STEPS + 1 angles }
  const model = (I, N, T0, press) => {
    const h = TAU / STEPS, e = [0];
    for (let k = 0; k < STEPS; k++) { const th = (k + 0.5) * h; e.push(e[k] + (drive(T0, th) - loadAt(T0, th, press)) * h); }
    const drift = e[STEPS];
    for (let k = 0; k <= STEPS; k++) e[k] -= drift * k / STEPS;
    let lo = 0, hi = 0;
    e.forEach((v) => { if (v < lo) lo = v; if (v > hi) hi = v; });
    const dE = hi - lo, wMean = TAU * N / 60, half = dE / (2 * I * wMean), wMin = wMean - half, wMax = wMean + half;
    const stall = !(wMin > 0);
    const w = stall ? [] : e.map((v) => Math.sqrt(wMin * wMin + 2 * (v - lo) / I));
    return { dE, wMean, wMin, wMax, Cs: (wMax - wMin) / wMean, stall, w };
  };
  if (typeof module !== 'undefined' && module.exports) { module.exports = { model, drive, loadAt, STEPS }; return; }

  W.register('eng-flywheel', function (el, opts) {
    const { body } = W.frame(el, 'Flywheel and speed ripple', 'An uneven torque, a flywheel and the speed that results');
    const bad = [];
    const num = (key, def, lo, hi) => {
      const raw = opts[key];
      if (raw === undefined || raw === '') return def;
      const v = Number(raw);
      if (!isFinite(v) || v < lo || v > hi) { bad.push('data-' + key + ' must be a number from ' + lo + ' to ' + hi); return isFinite(v) ? Math.min(hi, Math.max(lo, v)) : def; }
      return v;
    };
    const s = { I: num('i', 2, 0.2, 10), N: num('speed', 600, 200, 3000), T0: num('torque', 100, 10, 300), press: opts.load === 'press', th: 0 };
    if (opts.load !== undefined && opts.load !== 'press' && opts.load !== 'constant') bad.push('data-load must be constant or press');
    if (bad.length) body.append(W.h('p', { class: 'w-err', text: bad.join('. ') + '.' }));

    let m = model(s.I, s.N, s.T0, s.press), playing = false, anim = null;
    const rpm = (w) => w * 60 / TAU;

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Type of load' });
    const tabBtn = [['Steady load', false], ['Press stroke', true]].map(([text, press]) => {
      const b = W.h('button', { class: 'w-tab', type: 'button', text, 'aria-pressed': String(s.press === press), onclick: () => {
        s.press = press; tabBtn.forEach((x) => x.b.setAttribute('aria-pressed', String(x.press === press))); update();
      } });
      tabs.append(b); return { b, press };
    });
    body.append(tabs);
    const row = W.h('div', { class: 'w-row' });
    const iCtl = W.slider({ label: 'Inertia Iₘ', min: 0.2, max: 10, step: 0.2, value: s.I, fmt: (v) => W.fix(+v, 1) + ' kg m²', oninput: (v) => { s.I = +v; update(); } });
    const nCtl = W.slider({ label: 'Mean speed', min: 200, max: 3000, step: 50, value: s.N, fmt: (v) => v + ' rev/min', oninput: (v) => { s.N = +v; update(); } });
    const tCtl = W.slider({ label: 'Mean torque T₀', min: 10, max: 300, step: 10, value: s.T0, fmt: (v) => v + ' N m', oninput: (v) => { s.T0 = +v; update(); } });
    row.append(iCtl.el, nCtl.el, tCtl.el); body.append(row);

    // decorative wheel with a Play button
    const NS = 'http://www.w3.org/2000/svg';
    const node = (tag, attrs) => { const n = document.createElementNS(NS, tag); Object.keys(attrs).forEach((k) => n.setAttribute(k, attrs[k])); return n; };
    const svg = node('svg', { viewBox: '0 0 80 80', width: '80', height: '80', 'aria-hidden': 'true' });
    const wheel = node('g', {});
    const rim = node('circle', { cx: 40, cy: 40, r: 32, fill: 'none', style: 'stroke: var(--sc); stroke-width: 6' });
    wheel.append(rim);
    const spokes = [0, 1, 2].map((k) => { const l = node('line', { x1: 40, y1: 40, x2: 40, y2: 8, style: 'stroke: var(--ink-2); stroke-width: 2', transform: 'rotate(' + (120 * k) + ' 40 40)' }); wheel.append(l); return l; });
    const dot = node('circle', { cx: 40, cy: 8, r: 5, style: 'fill: var(--red)' });
    wheel.append(dot, node('circle', { cx: 40, cy: 40, r: 5, style: 'fill: var(--ink)' }));
    svg.append(wheel);
    const still = W.reducedMotion();
    const play = W.h('button', { class: 'btn btn-sm', type: 'button', text: still ? 'Turn 30°' : 'Play', onclick: () => {
      if (still) { s.th = (s.th + Math.PI / 6) % TAU; frame(); return; }
      playing = !playing; play.textContent = playing ? 'Pause' : 'Play';
      if (playing) anim.start(); else anim.stop();
    } });
    const wheelRow = W.h('div', { class: 'w-row', style: { alignItems: 'center' } });
    wheelRow.append(svg, play, W.h('span', { class: 'w-note', text: 'The wheel and the markers on the graphs move in slow motion.' }));
    body.append(wheelRow);

    const col = (c, key, alpha, fn, ctx) => { ctx.save(); ctx.globalAlpha = alpha; ctx.fillStyle = c[key]; fn(); ctx.fill(); ctx.restore(); };
    const top = W.canvas(body, { height: 230, label: 'Torque against shaft angle', describe: () => '', draw: (ctx, w, h, c) => {
      if (w <= 0 || h <= 0) return;
      const T0 = s.T0, yLo = -0.8 * T0, yHi = (s.press ? 7.2 : 3.2) * T0;
      const ax = W.axes(ctx, w, h, { x0: 0, x1: 360, y0: yLo, y1: yHi }, c, { ylabel: 'torque / N m', fx: () => '', ny: 4 });
      degrees(ctx, ax, yLo, c);
      const D = (d) => drive(T0, d * Math.PI / 180), L = (d) => loadAt(T0, d * Math.PI / 180, s.press);
      // shade each 1 degree slice by the sign of drive - load, and collect the runs for labels
      const runs = [];
      for (let d = 0; d < 360; d++) {
        const mid = d + 0.5, up = D(mid) > L(mid);
        col(c, up ? 'ok' : 'red', 0.22, () => {
          ctx.beginPath(); ctx.moveTo(ax.X(d), ax.Y(D(d))); ctx.lineTo(ax.X(d + 1) + 0.3, ax.Y(D(d + 1)));
          ctx.lineTo(ax.X(d + 1) + 0.3, ax.Y(L(mid))); ctx.lineTo(ax.X(d), ax.Y(L(mid))); ctx.closePath();
        }, ctx);
        const last = runs[runs.length - 1];
        if (last && last.up === up) last.b = d + 1; else runs.push({ up, a: d, b: d + 1 });
      }
      ctx.lineWidth = 2; ctx.strokeStyle = c.sc2; ctx.setLineDash([6, 4]); ctx.beginPath();
      for (let d = 0; d <= 360; d++) { const y = ax.Y(L(d === 360 ? 359.99 : d)); if (d) ctx.lineTo(ax.X(d), y); else ctx.moveTo(ax.X(d), y); }
      ctx.stroke(); ctx.setLineDash([]);
      ctx.lineWidth = 2.5; ctx.strokeStyle = c.sc; ctx.beginPath();
      for (let d = 0; d <= 360; d += 2) { const y = ax.Y(D(d)); if (d) ctx.lineTo(ax.X(d), y); else ctx.moveTo(ax.X(d), y); }
      ctx.stroke();
      ctx.fillStyle = c.ink; ctx.font = '12px ' + c.font; ctx.textAlign = 'center';
      const done = {};
      runs.forEach((r) => {
        const word = r.up ? 'speeds up' : 'slows down';
        if (ax.X(r.b) - ax.X(r.a) < 36 || (done[word] && w < 520)) return;
        const d = (r.a + r.b) / 2;
        // above the load line for a gain, below the curves for a loss, so the words never sit on a line
        let text = word;
        // the curve slopes, so look at its highest (or lowest) point over the whole width of the word
        const half = (ctx.measureText(word).width / 2 + 3) * 360 / (ax.X(360) - ax.X(0));
        let y = r.up ? Infinity : -Infinity;
        for (let u = Math.max(r.a + 0.5, d - half); u <= Math.min(r.b - 0.5, d + half); u += 1) {
          y = r.up ? Math.min(y, ax.Y(Math.max(D(u), L(u))) - 7) : Math.max(y, ax.Y(Math.min(D(u), L(u))) + 15);
        }
        if (!r.up && L(d) - D(d) > 2 * T0) { // the press stroke: a tall area, so the words go inside it
          y = ax.Y((D(d) + L(d)) / 2);
          if (ctx.measureText(word).width > ax.X(r.b) - ax.X(r.a) - 6) text = 'slows';
        }
        ctx.fillText(text, Math.min(Math.max(ax.X(d), 44), w - 34), Math.max(14, y)); done[word] = true;
      });
      cursor(ctx, ax, yLo, yHi, D(s.th * 180 / Math.PI), c);
    } });
    const low = W.canvas(body, { height: 190, label: 'Speed against shaft angle', describe: () => '', draw: (ctx, w, h, c) => {
      if (w <= 0 || h <= 0) return;
      if (m.stall) {
        ctx.fillStyle = c.ink; ctx.font = '13px ' + c.font; ctx.textAlign = 'center';
        ctx.fillText('The shaft stalls: no steady speed curve.', w / 2, h / 2); return;
      }
      const R = Math.max(0.02 * s.N, 0.75 * (rpm(m.wMax) - rpm(m.wMin)));
      const ax = W.axes(ctx, w, h, { x0: 0, x1: 360, y0: s.N - R, y1: s.N + R }, c, { ylabel: 'speed / rev/min', fx: () => '', ny: 4 });
      degrees(ctx, ax, s.N - R, c);
      ctx.lineWidth = 1.5; ctx.strokeStyle = c.ink3; ctx.setLineDash([5, 4]); ctx.beginPath();
      ctx.moveTo(ax.X(0), ax.Y(s.N)); ctx.lineTo(ax.X(360), ax.Y(s.N)); ctx.stroke(); ctx.setLineDash([]);
      ctx.lineWidth = 2.5; ctx.strokeStyle = c.sc; ctx.beginPath();
      m.w.forEach((v, k) => { const x = ax.X(360 * k / STEPS), y = ax.Y(rpm(v)); if (k) ctx.lineTo(x, y); else ctx.moveTo(x, y); });
      ctx.stroke();
      cursor(ctx, ax, s.N - R, s.N + R, rpm(speedAt(s.th)), c);
    } });
    // angle marks under the plot (the x-axis of the torque graph is not at its bottom)
    function degrees(ctx, ax, y0, c) {
      ctx.fillStyle = c.ink3; ctx.font = '11px ' + c.font;
      for (let d = 0; d <= 360; d += 90) { ctx.textAlign = d === 360 ? 'right' : 'center'; ctx.fillText(d + '°', ax.X(d), ax.Y(y0) + 13); }
    }
    function cursor(ctx, ax, y0, y1, value, c) {
      if (!playing && s.th === 0) return;
      const x = ax.X(s.th * 180 / Math.PI);
      ctx.lineWidth = 1; ctx.strokeStyle = c.ink2; ctx.beginPath(); ctx.moveTo(x, ax.Y(y0)); ctx.lineTo(x, ax.Y(y1)); ctx.stroke();
      ctx.fillStyle = c.red; ctx.beginPath(); ctx.arc(x, ax.Y(value), 4, 0, TAU); ctx.fill();
    }
    const speedAt = (th) => (m.stall ? m.wMean : m.w[Math.round(th / TAU * STEPS)]);

    const out = W.readout([['dE', 'Energy fluctuation ΔE'], ['rip', 'Speed ripple (highest − lowest)'], ['cs', 'Coefficient of speed fluctuation Cₛ'], ['range', 'Speed range']]);
    body.append(out.el);
    const warn = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    body.append(warn);
    body.append(W.h('p', { class: 'w-note', text: 'Solid line: engine torque T₀(1 + 1.5 sin 2θ). Dashed line: load torque, with the same average. Try doubling Iₘ, then the mean speed, then the press stroke. Simplified model: no friction; mean speed is halfway between highest and lowest.' }));

    function frame() {
      wheel.setAttribute('transform', 'rotate(' + (s.th * 180 / Math.PI) + ' 40 40)');
      top.redraw(); low.redraw();
    }
    function update() {
      m = model(s.I, s.N, s.T0, s.press);
      const r = 22 + 3.4 * Math.sqrt(s.I);
      rim.setAttribute('r', r); dot.setAttribute('cy', 40 - r); spokes.forEach((l) => l.setAttribute('y2', 40 - r));
      out.set('dE', W.fmt(m.dE, 3) + ' J');
      out.set('rip', m.stall ? 'the shaft stalls' : W.fmt(rpm(m.wMax - m.wMin), 3) + ' rev/min');
      out.set('cs', m.stall ? 'no value' : W.fmt(100 * m.Cs, 3) + ' %');
      out.set('range', m.stall ? 'no value' : W.fix(rpm(m.wMin), 1) + ' to ' + W.fix(rpm(m.wMax), 1) + ' rev/min');
      warn.textContent = m.stall ? 'The flywheel cannot store enough energy at this speed, so the shaft would stop. Raise Iₘ or the speed.'
        : m.Cs > 0.2 ? 'This ripple is far too large for a real machine. Raise Iₘ or the speed.' : '';
      top.describe = () => 'Engine torque rises and falls twice each revolution about a mean of ' + s.T0 + ' newton metres, against ' + (s.press ? 'a press load acting from 180 to 240 degrees' : 'a steady load') + '. The energy fluctuation is ' + W.fmt(m.dE, 3) + ' joules.';
      low.describe = () => (m.stall ? 'The shaft stalls.' : 'Speed varies from ' + W.fix(rpm(m.wMin), 1) + ' to ' + W.fix(rpm(m.wMax), 1) + ' revolutions per minute about a mean of ' + s.N + '.');
      frame();
    }
    anim = W.animate((dt) => {
      const sec = Math.min(dt > 1 ? dt / 1000 : dt, 0.05);
      // a quarter of a revolution per second at mean speed, faster or slower in proportion to the real speed
      s.th = (s.th + TAU * 0.25 * (speedAt(s.th) / m.wMean) * sec) % TAU;
      frame();
    }, { still: frame });
    update();
  });
})();

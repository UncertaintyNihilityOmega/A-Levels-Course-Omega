/* eng-spc: control chart for sample means beside the distribution of single parts, for eng.quality. Owner: P15.
   data-mean data-sigma data-lsl data-usl data-n (design mean, standard deviation of single parts, specification
   limits, sample size). The control limits come from the design values: mean ± 3 sigma / sqrt(n).
   The machine can creep (tool wear: +0.1 sigma a sample) or jump (+1.5 sigma); "Adjust" re-centres it.
   Signals: a point outside a limit, 7 in a row on one side, 7 in a row rising or falling. */
(function () {
  'use strict';
  const WEAR = 0.1, JUMP = 1.5, SHOW = 30, MAX = 500;

  function erfc(x) {                                   // Chebyshev fit, relative error below 1.2e-7
    const z = Math.abs(x), t = 1 / (1 + 0.5 * z);
    const r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 +
      t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
    return x >= 0 ? r : 2 - r;
  }
  const Phi = (z) => 0.5 * erfc(-z / Math.SQRT2);
  const outside = (mu, sigma, lsl, usl) => ({ below: Phi((lsl - mu) / sigma), above: Phi((mu - usl) / sigma) });
  const cp = (sigma, lsl, usl) => (usl - lsl) / (6 * sigma);
  const cpk = (mu, sigma, lsl, usl) => Math.min(usl - mu, mu - lsl) / (3 * sigma);
  const limits = (mean, sigma, n) => { const h = 3 * sigma / Math.sqrt(n); return { lcl: mean - h, cl: mean, ucl: mean + h, h }; };

  // signals in a list of sample means: for each point the reasons it completes
  // (fresh: indices of the first sample after an adjustment, where runs and trends start again)
  function signals(xs, lim, fresh) {
    let side = 0, run = 0, dir = 0, trend = 1;
    return xs.map((x, i) => {
      const restart = !!fresh && fresh.includes(i);
      if (restart) { side = 0; run = 0; dir = 0; trend = 1; }
      const s = x > lim.cl ? 1 : x < lim.cl ? -1 : 0;
      run = s !== 0 && s === side ? run + 1 : s !== 0 ? 1 : 0; side = s;
      if (i > 0 && !restart) {
        const d = x > xs[i - 1] ? 1 : x < xs[i - 1] ? -1 : 0;
        trend = d !== 0 && d === dir ? trend + 1 : d !== 0 ? 2 : 1; dir = d;
      }
      const out = x > lim.ucl ? 'above' : x < lim.lcl ? 'below' : '';
      return { out, run: run >= 7 ? (s > 0 ? 'above' : 'below') : '', trend: trend >= 7 ? (dir > 0 ? 'rising' : 'falling') : '' };
    });
  }

  // check the data attributes; bad values fall back to the chapter's example and are reported
  function settings(o) {
    const bad = [], get = (key, d, ok) => {
      if (o[key] === undefined || o[key] === '') return d;
      const v = Number(o[key]);
      if (Number.isFinite(v) && (!ok || ok(v))) return v;
      bad.push('data-' + key); return d;
    };
    const s = { mean: get('mean', 25, (v) => Math.abs(v) < 1e6), sigma: get('sigma', 0.007, (v) => v > 1e-9 && v < 1e5),
      n: get('n', 4, (v) => v >= 1 && v <= 25 && Number.isInteger(v)) };
    s.lsl = get('lsl', s.mean - 0.02 / 0.007 * s.sigma, (v) => Math.abs(v) < 1e7);
    s.usl = get('usl', s.mean + 0.02 / 0.007 * s.sigma, (v) => Math.abs(v) < 1e7);
    if (!(s.usl - s.lsl > 0.5 * s.sigma && s.usl - s.lsl < 100 * s.sigma && s.mean > s.lsl && s.mean < s.usl)) {
      bad.push('data-lsl and data-usl'); s.lsl = s.mean - 3 * s.sigma; s.usl = s.mean + 3 * s.sigma;
    }
    s.bad = bad;
    return s;
  }

  // the simulated machine: mu is its true mean, which only the simulation knows
  function machine(s, rng) {
    const m = { mu: s.mean, wear: false, xs: [], first: 1, fresh: [] };
    m.sample = () => {
      if (m.wear) m.mu = Math.min(m.mu + WEAR * s.sigma, s.mean + 6 * s.sigma);
      let sum = 0;
      for (let i = 0; i < s.n; i++) sum += rng.normal(m.mu, s.sigma);
      m.xs.push(sum / s.n);
      if (m.xs.length > MAX) { m.xs.shift(); m.first++; m.fresh = m.fresh.map((k) => k - 1).filter((k) => k >= 0); }
      return m.xs[m.xs.length - 1];
    };
    m.jump = () => { m.mu = Math.min(m.mu + JUMP * s.sigma, s.mean + 6 * s.sigma); };
    m.adjust = () => { m.mu = s.mean; m.wear = false; if (!m.fresh.includes(m.xs.length)) m.fresh.push(m.xs.length); };
    m.clear = () => { m.xs = []; m.first = 1; m.fresh = []; };
    return m;
  }

  const api = { erfc, Phi, outside, cp, cpk, limits, signals, settings, machine, WEAR, JUMP };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }

  W.register('eng-spc', function (el, opts) {
    const s = settings(opts || {});
    const { body } = W.frame(el, 'Control chart', 'Run a machine and watch its sample means');
    const lim = limits(s.mean, s.sigma, s.n);
    const m = machine(s, W.rng(31));
    for (let i = 0; i < 6; i++) m.sample();
    const dp = Math.max(0, Math.min(8, Math.ceil(-Math.log10(s.sigma)) + 1));
    const f = (v) => v.toFixed(dp);
    const pct = (p) => (p < 0.00005 ? 'under 0.01%' : (100 * p).toFixed(p < 0.01 ? 2 : 1) + '%');

    if (s.bad.length) body.append(W.h('p', { class: 'w-err', text: 'Could not use ' + s.bad.join(', ') + '; showing example values.' }));
    body.append(W.h('p', { class: 'w-note', text: 'Each point is the mean of ' + s.n + ' parts. Turn on tool wear, keep sampling, and see which warns first: the chart or the rejects.' }));

    const btn = (text, fn, cls) => W.h('button', { type: 'button', class: cls || 'btn btn-sec btn-sm', text, onclick: fn });
    const wearBox = W.h('input', { type: 'checkbox', onchange: (e) => { m.wear = e.target.checked; W.say(el, m.wear ? 'Tool wear on: the mean creeps up with each sample.' : 'Tool wear off.'); } });
    body.append(W.h('div', { class: 'w-row' },
      btn('Make a sample', () => { m.sample(); update(true); }, 'btn btn-sm'),
      btn('Make 5 samples', () => { for (let i = 0; i < 5; i++) m.sample(); update(true); }),
      btn('Jump the machine', () => { m.jump(); update(false); W.say(el, 'The machine has been knocked: its mean has jumped. Make samples to see it.'); }),
      btn('Adjust the machine', () => { m.adjust(); wearBox.checked = false; update(false); W.say(el, 'Machine re-centred and tool replaced.'); }),
      btn('Clear chart', () => { m.clear(); update(false); W.say(el, 'Chart cleared.'); })));
    body.append(W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, wearBox, W.h('span', { class: 'w-lab', text: 'Tool wear (mean creeps up)' })));

    const status = W.h('p', { style: { margin: '8px 0', fontWeight: '600' } });
    body.append(status);

    const view = () => {
      const from = Math.max(0, m.xs.length - SHOW);
      return { from, xs: m.xs.slice(from), sig: signals(m.xs, lim, m.fresh).slice(from) };
    };

    const chart = W.canvas(body, { height: 230, label: 'Control chart of sample means', describe: () => describeChart(), draw: drawChart });
    body.append(W.h('p', { class: 'w-note', text: 'On the chart: a cross marks a point outside a limit, a square marks a run or trend of 7, a dot is in control.' }));
    const dist = W.canvas(body, { height: 190, label: 'Distribution of single parts against the specification limits', describe: () => describeDist(), draw: drawDist });
    const out = W.h('div', { class: 'w-out' });
    const stCp = W.stat('Cp'), stCpk = W.stat('Cpk (true mean)', true), stOut = W.stat('Parts out of tolerance'), stMu = W.stat('True mean now');
    out.append(stCp.el, stCpk.el, stMu.el, stOut.el);
    body.append(out);
    body.append(W.h('p', { class: 'w-note', text: 'A model: single parts are normal with a fixed σ = ' + W.fmt(s.sigma, 3) + '. A real operator sees only the chart, not the true mean.' }));

    function message() {
      const v = view(), n = v.xs.length;
      if (!n) return 'No samples yet.';
      const g = v.sig[n - 1], x = v.xs[n - 1], words = [];
      if (g.out) words.push('outside the ' + (g.out === 'above' ? 'upper' : 'lower') + ' control limit');
      if (g.run) words.push('7 or more in a row ' + g.run + ' the centre line');
      if (g.trend) words.push('7 or more in a row ' + g.trend);
      const head = 'Sample ' + (m.first + m.xs.length - 1) + ': mean ' + f(x) + '. ';
      return head + (words.length ? 'Signal: ' + words.join('; ') + '. Look for a special cause.' : 'No signal.');
    }
    function describeChart() {
      return 'Centre line ' + f(lim.cl) + ', limits ' + f(lim.lcl) + ' and ' + f(lim.ucl) + '. ' + m.xs.length + ' samples. ' + message();
    }
    function describeDist() {
      const o = outside(m.mu, s.sigma, s.lsl, s.usl);
      return 'Specification limits ' + f(s.lsl) + ' and ' + f(s.usl) + '. True mean ' + f(m.mu) + '. ' + pct(o.below + o.above) + ' of parts outside.';
    }

    function drawChart(ctx, w, h, c) {
      if (!(w > 80 && h > 60)) return;
      const v = view(), pad = { l: 58, r: 40, t: 12, b: 34 };
      let half = 1.6 * lim.h;
      v.xs.forEach((x) => { half = Math.max(half, 1.15 * Math.abs(x - lim.cl)); });
      const N = SHOW, X = (i) => pad.l + (w - pad.l - pad.r) * i / (N - 1), Y = (x) => pad.t + (h - pad.t - pad.b) * (1 - (x - (lim.cl - half)) / (2 * half));
      ctx.font = '12px ' + c.font; ctx.textBaseline = 'middle';
      [['UCL', lim.ucl, [6, 4]], ['CL', lim.cl, []], ['LCL', lim.lcl, [6, 4]]].forEach(([name, val, dash]) => {
        ctx.strokeStyle = c.ink3; ctx.lineWidth = 1; ctx.setLineDash(dash);
        ctx.beginPath(); ctx.moveTo(pad.l, Y(val)); ctx.lineTo(w - pad.r, Y(val)); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = c.ink2; ctx.textAlign = 'left'; ctx.fillText(name, w - pad.r + 8, Y(val));
        ctx.textAlign = 'right'; ctx.fillText(f(val), pad.l - 6, Y(val));
      });
      ctx.strokeStyle = c.sc; ctx.lineWidth = 1.5; ctx.beginPath();
      v.xs.forEach((x, i) => { if (i) ctx.lineTo(X(i), Y(x)); else ctx.moveTo(X(i), Y(x)); });
      ctx.stroke();
      v.xs.forEach((x, i) => {
        const g = v.sig[i], px = X(i), py = Y(x);
        if (g.out) {
          ctx.strokeStyle = c.red; ctx.lineWidth = 2.5; ctx.beginPath();
          ctx.moveTo(px - 5, py - 5); ctx.lineTo(px + 5, py + 5); ctx.moveTo(px + 5, py - 5); ctx.lineTo(px - 5, py + 5); ctx.stroke();
        } else if (g.run || g.trend) {
          ctx.fillStyle = c.sc2; ctx.fillRect(px - 4, py - 4, 8, 8);
        } else {
          ctx.fillStyle = c.ink; ctx.beginPath(); ctx.arc(px, py, 3, 0, 2 * Math.PI); ctx.fill();
        }
      });
      ctx.fillStyle = c.ink2; ctx.textAlign = 'center';
      const every = w < 420 ? 10 : 5;
      for (let i = 0; i < N; i++) {
        const num = m.first + v.from + i;
        if (num === 1 || num % every === 0) ctx.fillText(String(num), X(i), h - pad.b + 12);
      }
      ctx.fillText('sample number', (pad.l + w - pad.r) / 2, h - 8);
    }

    function drawDist(ctx, w, h, c) {
      if (!(w > 80 && h > 60)) return;
      const pad = { l: 10, r: 10, t: 36, b: 34 };
      const lo = Math.min(s.lsl - s.sigma, m.mu - 3.5 * s.sigma), hi = Math.max(s.usl + s.sigma, m.mu + 3.5 * s.sigma);
      const X = (x) => pad.l + (w - pad.l - pad.r) * (x - lo) / (hi - lo), base = h - pad.b;
      const Y = (x) => base - (base - pad.t) * Math.exp(-0.5 * ((x - m.mu) / s.sigma) ** 2);
      const curve = (a, b) => {
        ctx.beginPath();
        for (let k = 0; k <= 120; k++) { const x = a + (b - a) * k / 120; if (k) ctx.lineTo(X(x), Y(x)); else ctx.moveTo(X(x), Y(x)); }
      };
      [[lo, s.lsl], [s.usl, hi]].forEach(([a, b]) => {
        curve(a, b); ctx.lineTo(X(b), base); ctx.lineTo(X(a), base); ctx.closePath();
        ctx.globalAlpha = 0.45; ctx.fillStyle = c.red; ctx.fill(); ctx.globalAlpha = 1;
      });
      curve(lo, hi); ctx.strokeStyle = c.sc; ctx.lineWidth = 2; ctx.stroke();
      ctx.strokeStyle = c.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(pad.l, base); ctx.lineTo(w - pad.r, base); ctx.stroke();
      ctx.font = '12px ' + c.font; ctx.textBaseline = 'middle';
      [['LSL', s.lsl], ['USL', s.usl]].forEach(([name, val]) => {
        ctx.strokeStyle = c.ink2; ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.moveTo(X(val), 24); ctx.lineTo(X(val), base); ctx.stroke(); ctx.setLineDash([]);
        ctx.textAlign = 'center'; ctx.fillStyle = c.ink2; ctx.fillText(name, X(val), 14);
        ctx.fillText(f(val), X(val), base + 12);
      });
      ctx.textAlign = 'center'; ctx.fillStyle = c.ink2; ctx.fillText('size of a single part', w / 2, h - 8);
    }

    function update(speak) {
      const o = outside(m.mu, s.sigma, s.lsl, s.usl);
      stCp.set(cp(s.sigma, s.lsl, s.usl).toFixed(2));
      stCpk.set(cpk(m.mu, s.sigma, s.lsl, s.usl).toFixed(2));
      stMu.set(f(m.mu));
      stOut.set(pct(o.below + o.above));
      status.textContent = message();
      chart.redraw(); dist.redraw();
      if (speak) W.say(el, message());
    }
    update(false);
  });
})();

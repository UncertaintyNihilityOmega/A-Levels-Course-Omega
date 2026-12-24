/* eng-pid: PID loop simulator for eng.control. Owner: P13.
   data-plant="oven|motor|mass" data-kp data-ki data-kd data-delay (s) data-dist="1" data-limit="1"
   Unit step in the setpoint. Plants (K = 1 for oven and motor):
     oven  60 y' + y = u            motor  two lags 0.5 s and 0.05 s        mass  y'' + 0.5 y' + y = u
   u is held over each fixed step and the plant advanced by RK4; the delay is a buffer of past u.
   Derivative acts on the measurement, through a light filter of time constant Kd/(100 max(Kp,1)). */
(function () {
  'use strict';
  const PLANTS = {
    oven: { name: 'Oven: first order, τ = 60 s', T: 300, dt: 0.05, long: 8, lim: [0, 2], n: 1,
      f: (x, u) => [(u - x[0]) / 60],
      r: { kp: [0, 20, 0.01], ki: [0, 0.5, 0.001], kd: [0, 60, 0.1], delay: [0, 30, 1] },
      pre: { P: [4, 0, 0], PI: [4, 0.05, 0], PID: [4, 0.05, 20] } },
    motor: { name: 'Motor speed: two lags, 0.5 s and 0.05 s', T: 4, dt: 0.00025, long: 6, lim: [-3, 3], n: 2,
      f: (x, u) => [(x[1] - x[0]) / 0.5, (u - x[1]) / 0.05],
      r: { kp: [0, 30, 0.1], ki: [0, 60, 0.5], kd: [0, 2, 0.01], delay: [0, 0.2, 0.005] },
      pre: { P: [5, 0, 0], PI: [5, 10, 0], PID: [8, 15, 0.2] } },
    mass: { name: 'Slider: 1 kg on a spring, lightly damped', T: 20, dt: 0.001, long: 6, lim: [-3, 3], n: 2,
      f: (x, u) => [x[1], u - 0.5 * x[1] - x[0]],
      r: { kp: [0, 30, 0.1], ki: [0, 10, 0.1], kd: [0, 10, 0.1], delay: [0, 1, 0.02] },
      pre: { P: [8, 0, 0], PI: [8, 2, 0], PID: [8, 4, 3.7] } }
  };
  const DIST = -0.3;

  // simulate: s = {plant, kp, ki, kd, delay, limit, windup, dist}; T = run length in s
  function simulate(s, T, dist) {
    const p = PLANTS[s.plant], dt = p.dt, N = Math.round(T / dt), nd = Math.round(s.delay / dt);
    const keep = Math.max(1, Math.floor(N / 1600));
    const buf = new Float64Array(N + 1), t = [], y = [], u = [];
    let x = new Array(p.n).fill(0), I = 0, prev = 0, D = 0;
    const Tf = s.kd > 0 ? s.kd / Math.max(s.kp, 1) / 100 : 0;
    const add = (a, b, h) => a.map((v, i) => v + h * b[i]);
    for (let k = 0; k <= N; k++) {
      const out = x[0], e = 1 - out;
      D += (-(out - prev) / dt - D) * dt / (Tf + dt); prev = out;
      let v = s.kp * e + s.ki * (I + e * dt) + s.kd * D, sat = false;
      if (s.limit) {
        if (v > p.lim[1]) { v = p.lim[1]; sat = true; }
        if (v < p.lim[0]) { v = p.lim[0]; sat = true; }
      }
      if (!(sat && s.windup)) I += e * dt;
      buf[k] = v;
      if (k % keep === 0 || k === N) { t.push(k * dt); y.push(out); u.push(v); }
      const ud = (k >= nd ? buf[k - nd] : 0) + (dist && k * dt >= T / 2 ? DIST : 0);
      const a = p.f(x, ud), b = p.f(add(x, a, dt / 2), ud), c = p.f(add(x, b, dt / 2), ud), d = p.f(add(x, c, dt), ud);
      x = x.map((q, i) => q + dt / 6 * (a[i] + 2 * b[i] + 2 * c[i] + d[i]));
      if (!(Math.abs(x[0]) < 1e3)) { t.push((k + 1) * dt); y.push(x[0] > 0 ? 1e3 : -1e3); u.push(v); return { t, y, u, blown: true }; }
    }
    return { t, y, u, blown: false };
  }

  // measures from a long run with no disturbance
  function measure(s) {
    const p = PLANTS[s.plant], T = p.T * p.long, r = simulate(s, T, false);
    const swing = (a, b) => {
      let lo = Infinity, hi = -Infinity;
      for (let i = 0; i < r.t.length; i++) if (r.t[i] >= a && r.t[i] <= b) { lo = Math.min(lo, r.y[i]); hi = Math.max(hi, r.y[i]); }
      return hi - lo;
    };
    if (r.blown) return { state: 'unstable' };
    const a1 = swing(T / 2, 3 * T / 4), a2 = swing(3 * T / 4, T);
    let peak = -Infinity; for (const v of r.y) peak = Math.max(peak, v);
    if (a2 > 0.02 && a2 > 1.01 * a1) return { state: 'unstable' };
    if (a2 > 0.04 && a2 > 0.9 * a1) return { state: 'oscillating' };
    const final = r.y[r.y.length - 1], base = Math.abs(final) > 0.05 ? final : 1;
    let settle = 0;
    for (let i = 0; i < r.t.length; i++) if (Math.abs(r.y[i] - final) > 0.02 * Math.abs(base)) settle = r.t[i];
    return { state: 'stable', final, error: 1 - final, overshoot: Math.max(0, (peak - final) / base * 100),
      settle: settle > 0.9 * T ? null : settle };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { PLANTS, simulate, measure }; return; }

  W.register('eng-pid', function (el, opts) {
    const { body } = W.frame(el, 'PID control loop', 'Set the gains and watch the response to a step');
    const plant0 = PLANTS[opts.plant] ? opts.plant : 'oven';
    const num = (v, d, r) => { const x = parseFloat(v); return isFinite(x) ? Math.min(r[1], Math.max(r[0], x)) : d; };
    const s = { plant: plant0, limit: opts.limit === '1', windup: true, dist: opts.dist === '1' };
    const init = () => {
      const p = PLANTS[s.plant], d = p.pre.PID;
      s.kp = num(opts.kp, d[0], p.r.kp); s.ki = num(opts.ki, d[1], p.r.ki); s.kd = num(opts.kd, d[2], p.r.kd); s.delay = num(opts.delay, 0, p.r.delay);
    };
    init();

    const sel = W.h('select', { id: W.uid('pid'), onchange: (e) => {
      s.plant = e.target.value; const d = PLANTS[s.plant].pre.PID; s.kp = d[0]; s.ki = d[1]; s.kd = d[2]; s.delay = 0; build(); update(); } });
    Object.keys(PLANTS).forEach((k) => sel.append(W.h('option', { value: k, text: PLANTS[k].name })));
    sel.value = s.plant;
    body.append(W.h('div', { class: 'w-row' }, W.h('div', { class: 'w-ctl' }, W.h('label', { for: sel.id, text: 'Plant' }), sel)));

    const pre = W.h('div', { class: 'w-row', role: 'group', 'aria-label': 'Preset gains' });
    ['P', 'PI', 'PID'].forEach((k) => pre.append(W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: k + ' preset', onclick: () => {
      const g = PLANTS[s.plant].pre[k]; s.kp = g[0]; s.ki = g[1]; s.kd = g[2]; build(); update();
      W.say(el, k + ' preset: Kp ' + g[0] + ', Ki ' + g[1] + ', Kd ' + g[2]); } })));
    body.append(pre);

    const sliders = W.h('div', { class: 'w-row' }); body.append(sliders);
    function build() {
      const p = PLANTS[s.plant];
      sliders.textContent = '';
      [['kp', 'Kp (proportional)'], ['ki', 'Ki (integral, per s)'], ['kd', 'Kd (derivative, s)'], ['delay', 'Delay L (s)']].forEach(([key, label]) => {
        const r = p.r[key];
        const one = W.sliderNum({ label, min: r[0], max: r[1], step: r[2], value: s[key], oninput: (v) => {
          const x = parseFloat(v); if (isFinite(x)) { s[key] = Math.min(r[1], Math.max(r[0], x)); update(); } } }).el;
        one.style.flex = '1 1 220px'; sliders.append(one);   // two in a row, so the sliders stay long enough to use
      });
    }

    const check = (label, on, fn) => {
      const box = W.h('input', { type: 'checkbox', onchange: (e) => { fn(e.target.checked); update(); } });
      box.checked = on;
      const lab = W.h('span', { class: 'w-lab', text: label });
      return { box, lab, el: W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px', flex: '0 0 auto' } }, box, lab) };
    };
    const lim = check('Limit the output u', s.limit, (v) => { s.limit = v; });
    const wind = check('Anti-windup', s.windup, (v) => { s.windup = v; });
    const distBtn = W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': String(s.dist), onclick: () => {
      s.dist = !s.dist; update(); } });
    body.append(W.h('div', { class: 'w-row' }, distBtn, lim.el, wind.el));

    const out = W.readout([['ov', 'Overshoot'], ['ts', 'Settling time (2%)'], ['err', 'Steady-state error'], ['state', 'Loop']]);
    body.append(out.el);

    let run = null;
    const panel = (which, height, label) => W.canvas(body, { height, label, describe: () => describe(which), draw: (ctx, w, h, col) => {
      if (!run || w <= 0 || h <= 0) return;
      const p = PLANTS[s.plant], data = which === 'y' ? run.y : run.u;
      let lo = 0, hi = which === 'y' ? 1.2 : 1;
      for (const v of data) { lo = Math.min(lo, v); hi = Math.max(hi, v); }
      const cap = which === 'y' ? [-1.5, 3] : [-10, 20];
      lo = Math.max(cap[0], lo); hi = Math.min(cap[1], hi);
      hi += 0.3 * (hi - lo);   // room for the axis label above the curve
      const ax = W.axes(ctx, w, h, { x0: 0, x1: p.T, y0: lo, y1: hi }, col, { xlabel: which === 'y' ? 't / s' : '', ylabel: which === 'y' ? 'output y' : 'control u', nx: 4, ny: 4 });
      ctx.save();
      ctx.beginPath(); ctx.rect(ax.X(0), ax.Y(hi), ax.X(p.T) - ax.X(0), ax.Y(lo) - ax.Y(hi)); ctx.clip();
      const dashed = (x1, y1, x2, y2, c) => { ctx.strokeStyle = c; ctx.lineWidth = 1.5; ctx.setLineDash([6, 4]); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); ctx.setLineDash([]); };
      if (which === 'y') dashed(ax.X(0), ax.Y(1), ax.X(p.T), ax.Y(1), col.ink2);
      if (s.dist) dashed(ax.X(p.T / 2), ax.Y(lo), ax.X(p.T / 2), ax.Y(hi), col.rule2);
      ctx.strokeStyle = which === 'y' ? col.sc : col.sc2; ctx.lineWidth = 2.2; ctx.beginPath();
      for (let i = 0; i < run.t.length; i++) { const X = ax.X(run.t[i]), Y = ax.Y(Math.max(-1e3, Math.min(1e3, data[i]))); i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); }
      ctx.stroke(); ctx.restore();
    } });
    let m = null;
    function describe(which) {
      if (!run || !m) return '';
      const sum = m.state === 'stable' ? 'settles at ' + m.final.toFixed(2) + ', overshoot ' + m.overshoot.toFixed(0) + ' percent' : m.state === 'unstable' ? 'grows without settling' : 'keeps oscillating';
      let lo = Infinity, hi = -Infinity; for (const v of (which === 'y' ? run.y : run.u)) { lo = Math.min(lo, v); hi = Math.max(hi, v); }
      return which === 'y' ? 'Output against time after a step of the setpoint to 1. The output ' + sum + '.' + (s.dist ? ' A disturbance arrives at half time.' : '')
        : 'Control signal against time, between ' + lo.toFixed(2) + ' and ' + hi.toFixed(2) + '.';
    }
    const cy = panel('y', 240, 'Output of the loop'), cu = panel('u', 150, 'Control signal');
    body.append(W.h('div', { class: 'w-note', text: 'Top: the output (solid) and the setpoint 1 (dashed). Bottom: the control signal, on the same time axis. The measures come from a longer run without the disturbance. Try the P preset, then raise Kp with a delay until the loop will not settle.' }));
    const limNote = W.h('div', { class: 'w-note' }); body.append(limNote);

    function update() {
      const p = PLANTS[s.plant];
      run = simulate(s, p.T, s.dist); m = measure(s);
      distBtn.textContent = s.dist ? 'Disturbance at half time: on' : 'Disturbance at half time: off';
      distBtn.setAttribute('aria-pressed', String(s.dist));
      wind.box.disabled = !s.limit;
      limNote.textContent = s.limit ? 'The output is held between ' + p.lim[0] + ' and ' + p.lim[1] + (s.windup ? ', and the integral stops while it is at a limit.' : ', and the integral keeps growing at the limit.') : 'The output has no limit.';
      const sec = (v) => (v < 10 ? v.toFixed(2) : v.toFixed(0)) + ' s';
      if (m.state === 'stable') {
        out.set('ov', m.overshoot.toFixed(1) + '%');
        out.set('ts', m.settle === null ? 'not settled in this run' : sec(m.settle));
        out.set('err', (Math.abs(m.error) * 100 < 0.05 ? '0.0' : (m.error * 100).toFixed(1)) + '% of the step');
        out.set('state', 'stable');
      } else {
        out.set('ov', '–'); out.set('ts', 'never settles'); out.set('err', '–');
        out.set('state', m.state === 'unstable' ? 'unstable: the swings grow' : 'keeps oscillating');
      }
      cy.redraw(); cu.redraw();
    }
    build(); update();
  });
})();

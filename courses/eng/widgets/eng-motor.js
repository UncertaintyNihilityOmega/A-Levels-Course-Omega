/* eng-motor: a brushed d.c. motor's torque-speed line, a load, and the operating point. Owner: package P10 (eng.motors).
   data-v (V), data-r (ohm), data-k (N m/A), data-tf (friction torque, N m), data-load="constant|fan",
   data-tl (load torque, N m), data-n (gear ratio), data-imax (continuous current rating, A).
   Model: V = K w + I R, torque at the shaft = K I - Tf. Ideal gearbox. Node test: data/eng-motor.test.js. */
(function () {
  'use strict';
  const RANGE = { v: [1, 24], r: [0.2, 20], k: [0.005, 0.5], tf: [0, 0.1], tl: [0, 1], n: [1, 20], imax: [0.1, 20] };
  const J = 2.5e-4, WREF = 200; // rotor inertia (kg m^2); the fan slider gives its torque at this load-shaft speed (rad/s)

  const motorTorque = (p, w) => p.k * (p.v - p.k * w) / p.r - p.tf;
  // load torque as the motor feels it at motor speed w
  const loadTorque = (p, w) => (p.load === 'fan' ? p.tl * Math.pow(w / p.n / WREF, 2) : p.tl) / p.n;
  const noLoad = (p) => Math.max(0, (p.v - p.tf * p.r / p.k) / p.k);

  function operate(p) {
    const stalled = motorTorque(p, 0) <= loadTorque(p, 0) + 1e-9;
    let w = 0;
    if (!stalled) {
      let lo = 0, hi = noLoad(p);
      for (let i = 0; i < 80; i++) { const mid = (lo + hi) / 2; if (motorTorque(p, mid) > loadTorque(p, mid)) lo = mid; else hi = mid; }
      w = (lo + hi) / 2;
    }
    const i = (p.v - p.k * w) / p.r, pin = p.v * i, pout = loadTorque(p, w) * w;
    return { w, i, stalled, pin, pout, eta: pin > 0 ? pout / pin : 0, out: w / p.n, over: i > p.imax + 1e-9 };
  }
  // one time step of the run-up from rest (rotor inertia only)
  const step = (p, w, dt) => Math.max(0, w + dt * (motorTorque(p, w) - loadTorque(p, w)) / J);
  const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
  if (typeof module !== 'undefined' && module.exports) { module.exports = { operate, step, motorTorque, loadTorque, noLoad, RANGE, J }; return; }

  W.register('eng-motor', function (el, opts) {
    const { body } = W.frame(el, 'Motor and load', 'Find the operating point');
    const bad = [];
    const num = (raw, def, key, name) => {
      if (raw === undefined) return def;
      const x = Number(raw), [lo, hi] = RANGE[key];
      if (String(raw).trim() === '' || !isFinite(x)) { bad.push(name + ' is not a number'); return def; }
      if (x < lo || x > hi) bad.push(name + ' is limited to ' + lo + ' to ' + hi);
      return clamp(x, lo, hi);
    };
    let load = String(opts.load || 'constant').toLowerCase();
    if (load !== 'constant' && load !== 'fan') { bad.push('unknown load type'); load = 'constant'; }
    const p = {
      v: num(opts.v, 12, 'v', 'data-v'), r: num(opts.r, 2, 'r', 'data-r'), k: num(opts.k, 0.05, 'k', 'data-k'), tf: num(opts.tf, 0.01, 'tf', 'data-tf'),
      tl: num(opts.tl, 0.06, 'tl', 'data-tl'), n: num(opts.n, 1, 'n', 'data-n'), imax: num(opts.imax, 2, 'imax', 'data-imax'), load
    };
    let op = operate(p), sim = null; // sim = {w, t} during the run-up
    const rpm = (w) => w * 60 / (2 * Math.PI);
    const sig = (x) => (Math.abs(x) < 1e-9 ? '0' : W.fmt(x, 3));

    const slider = (label, key, min, max, st) => W.sliderNum({ label, min, max, step: st, value: p[key], oninput: (v) => { const x = Number(v); if (isFinite(x)) { p[key] = clamp(x, RANGE[key][0], RANGE[key][1]); change(); } } });
    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Load type' });
    const items = [['constant', 'Constant torque'], ['fan', 'Fan']];
    const btns = items.map(([key, text]) => W.h('button', { class: 'w-tab', type: 'button', text, 'aria-pressed': String(p.load === key), onclick: () => { p.load = key; btns.forEach((b, i) => b.setAttribute('aria-pressed', String(items[i][0] === key))); change(); } }));
    tabs.append(...btns);
    body.append(W.h('div', { class: 'w-row' }, tabs),
      W.h('div', { class: 'w-row' }, slider('Supply voltage / V', 'v', 1, 24, 0.5).el, slider('Load torque / N m', 'tl', 0, 1, 0.01).el, slider('Gear ratio n : 1', 'n', 1, 20, 1).el));
    if (bad.length) body.append(W.h('p', { class: 'w-err', text: 'Adjusted: ' + bad.join('; ') + '.' }));
    const loadNote = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    body.append(loadNote);

    const marker = () => (sim ? sim.w : op.w);
    function chart(ctx, w, h, col, isCurrent) {
      ctx.clearRect(0, 0, w, h);
      if (w < 120 || h < 100) return;
      const wmax = Math.max(noLoad(p), 1) * 1.08;
      const stallT = Math.max(motorTorque(p, 0), 0), stallI = p.v / p.r;
      const top = isCurrent ? Math.max(stallI, p.imax) * 1.2 : Math.max(stallT, loadTorque(p, op.w), 0.01) * 1.25;
      const ax = W.axes(ctx, w, h, { x0: 0, x1: rpm(wmax), y0: 0, y1: top }, col, { ylabel: isCurrent ? 'current / A vs rev/min' : 'torque / N m vs rev/min', nx: w < 420 ? 4 : 6, ny: 4 });
      ctx.save(); ctx.beginPath(); ctx.rect(ax.X(0), 0, w - ax.X(0), ax.Y(0)); ctx.clip();
      const line = (f, color, dash) => {
        ctx.strokeStyle = color; ctx.lineWidth = 2.2; ctx.setLineDash(dash); ctx.beginPath();
        for (let k = 0; k <= 100; k++) { const s = wmax * k / 100, x = ax.X(rpm(s)), y = ax.Y(f(s)); if (k) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
        ctx.stroke(); ctx.setLineDash([]);
      };
      if (isCurrent) { line((s) => (p.v - p.k * s) / p.r, col.sc, []); line(() => p.imax, col.red, [6, 4]); }
      else { line((s) => motorTorque(p, s), col.sc, []); line((s) => loadTorque(p, s), col.sc2, [6, 4]); }
      const s = marker(), y = isCurrent ? (p.v - p.k * s) / p.r : (sim ? motorTorque(p, s) : loadTorque(p, s));
      ctx.fillStyle = col.ink; ctx.beginPath(); ctx.arc(ax.X(rpm(s)), Math.min(ax.Y(Math.max(y, 0)), ax.Y(0) - 3), 5.5, 0, 7); ctx.fill();
      ctx.restore();
      ctx.font = '12px ' + col.font; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
      ctx.fillStyle = col.sc; ctx.fillText(isCurrent ? 'motor current' : 'motor (solid)', w - 8, 38);
      ctx.fillStyle = isCurrent ? col.red : col.sc2; ctx.fillText(isCurrent ? 'rating (dashed)' : 'load (dashed)', w - 8, 54);
    }
    const torque = W.canvas(body, { height: 250, label: 'Torque against speed', describe: () => 'Motor torque line and load curve against speed. ' + summary(), draw: (ctx, w, h, col) => chart(ctx, w, h, col, false) });
    const current = W.canvas(body, { height: 190, label: 'Current against speed', describe: () => 'Motor current falls in a straight line from ' + sig(p.v / p.r) + ' amps at rest as speed rises. Rating ' + sig(p.imax) + ' amps.', draw: (ctx, w, h, col) => chart(ctx, w, h, col, true) });

    function summary() {
      return op.stalled ? 'The motor is stalled, taking ' + sig(op.i) + ' amps.' : 'Operating point ' + sig(rpm(op.w)) + ' revolutions per minute, ' + sig(op.i) + ' amps.';
    }
    const start = W.h('button', { class: 'btn btn-sm', type: 'button', text: 'Start from rest', onclick: () => {
      sim = { w: 0, t: 0 }; anim.start();
      if (W.reducedMotion()) anim.stop();
    } });
    const runText = W.h('p', { class: 'w-note' });
    body.append(W.h('div', { class: 'w-row' }, start), runText);

    // time to reach 90% of the final speed, by stepping the equation of motion
    function riseTime() {
      let w = 0, t = 0;
      while (w < 0.9 * op.w && t < 20) { w = step(p, w, 2e-4); t += 2e-4; }
      return t;
    }
    const anim = W.animate((dt) => {
      if (!sim) return false;
      let left = dt * 0.25; // quarter speed
      while (left > 0) { const d = Math.min(left, 2e-3); sim.w = step(p, sim.w, d); sim.t += d; left -= d; }
      const done = op.stalled || sim.w >= 0.995 * op.w;
      runText.textContent = done ? 'Run-up finished: 90% of final speed after ' + sig(riseTime()) + ' s.' : 'Run-up at quarter speed: ' + sig(rpm(sim.w)) + ' rev/min after ' + W.fix(sim.t, 2) + ' s.';
      if (done) { sim = null; redraw(); W.say(el, runText.textContent); return false; }
      redraw();
    }, { still: () => { sim = null; runText.textContent = op.stalled ? 'The motor does not start: it is stalled.' : 'The speed rises to 90% of its final value in ' + sig(riseTime()) + ' s.'; redraw(); } });

    const out = W.readout([['w', 'Motor speed'], ['wo', 'Output shaft speed'], ['i', 'Current'], ['pin', 'Electrical power in'], ['pout', 'Mechanical power out'], ['eta', 'Efficiency']]);
    const warn = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    body.append(out.el, warn, W.h('p', { class: 'w-note', text: 'Motor: R = ' + sig(p.r) + ' Ω, K = ' + sig(p.k) + ' N m/A, friction ' + sig(p.tf) + ' N m, rating ' + sig(p.imax) + ' A. The gearbox is ideal (no losses). Try: raise the load until the warning appears, then raise the gear ratio.' }));

    function redraw() { torque.redraw(); current.redraw(); }
    function change() { if (sim) { anim.stop(); sim = null; } runText.textContent = ''; update(); }
    function update() {
      op = operate(p);
      loadNote.textContent = p.load === 'fan' ? 'Fan load: the slider gives its torque at ' + WREF + ' rad/s of the output shaft; the torque grows as speed squared.' : 'Constant load: the same torque at every speed, on the output shaft.';
      out.set('w', sig(rpm(op.w)) + ' rev/min');
      out.set('wo', sig(rpm(op.out)) + ' rev/min');
      out.set('i', sig(op.i) + ' A');
      out.set('pin', sig(op.pin) + ' W');
      out.set('pout', sig(op.pout) + ' W');
      out.set('eta', W.fix(op.eta * 100, 1) + '%');
      warn.textContent = (op.stalled ? 'Stalled: the load is more than the motor can turn. ' : '') + (op.over ? 'Warning: overheats. The current of ' + sig(op.i) + ' A is over the ' + sig(p.imax) + ' A rating.' : 'Current is within the ' + sig(p.imax) + ' A rating.');
      warn.style.color = op.over ? 'var(--red)' : '';
      redraw();
    }
    update();
  });
})();

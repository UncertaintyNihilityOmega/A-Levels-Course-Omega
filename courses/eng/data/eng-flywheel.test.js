// data/eng-flywheel.test.js: tests the model in widgets/eng-flywheel.js. Run: node data/eng-flywheel.test.js
'use strict';
const assert = require('assert');
const path = require('path');
const { model, drive, loadAt, STEPS } = require(path.join(__dirname, '..', 'widgets', 'eng-flywheel.js'));
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, `${label}: ${got} not ${want}`);
const TAU = 2 * Math.PI;

// independent check: integrate I dw/dt = T_drive - T_load in TIME (RK4), from the model's speed at theta = 0
function simulate(I, N, T0, press, revs = 3) {
  const m = model(I, N, T0, press);
  let th = 0, w = m.w[0], lo = w, hi = w;
  const acc = (a) => (drive(T0, a) - loadAt(T0, a, press)) / I;
  const dt = TAU / m.wMean / 20000;
  while (th < revs * TAU) {
    const k1 = acc(th), k2 = acc(th + w * dt / 2), w2 = w + k1 * dt / 2;
    const k3 = acc(th + w2 * dt / 2), w3 = w + k2 * dt / 2;
    const k4 = acc(th + w3 * dt), w4 = w + k3 * dt;
    th += dt * (w + 2 * w2 + 2 * w3 + w4) / 6;
    w += dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6;
    lo = Math.min(lo, w); hi = Math.max(hi, w);
  }
  return { m, lo, hi };
}

let runs = 0;
for (const I of [0.6, 2, 10]) for (const N of [600, 1500, 3000]) for (const T0 of [30, 100, 300]) for (const press of [false, true]) {
  const { m, lo, hi } = simulate(I, N, T0, press);
  if (m.stall) continue;
  const tag = `I=${I} N=${N} T0=${T0} press=${press}`;
  // the readout formula Cs = dE / (I w^2), and the simulation, agree within 2% for small ripple
  near(m.Cs, m.dE / (I * m.wMean * m.wMean), 1e-12, tag + ' formula');
  if (m.Cs < 0.1) {
    near((hi - lo) / ((hi + lo) / 2), m.dE / (I * m.wMean * m.wMean), 0.02 * m.Cs, tag + ' simulated Cs');
    near(I * (hi * hi - lo * lo) / 2, m.dE, 0.02 * m.dE, tag + ' simulated energy');
  }
  near(m.w[0], m.w[STEPS], 1e-9, tag + ' periodic');
  runs++;
}
// the chapter's figures
const c = model(2, 600, 100, false);
near(c.dE, 150, 0.01, 'steady dE');
near(c.Cs * 600, 11.4, 0.05, 'ripple');
near(model(4, 600, 100, false).Cs * 600, 5.7, 0.05, 'double I');
near(model(2, 1200, 100, false).Cs * 1200, 5.7, 0.05, 'double N');
near(model(2, 600, 100, true).dE, 421, 1, 'press dE');
near(model(1.52, 600, 80, false).Cs, 0.02, 2e-4, 'chapter engine');
assert(model(0.2, 200, 300, true).stall, 'stall detected');
assert(runs > 30, 'enough runs');
console.log('ok', runs, 'runs');

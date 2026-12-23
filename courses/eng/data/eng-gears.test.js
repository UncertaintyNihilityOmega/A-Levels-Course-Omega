// data/eng-gears.test.js: node test of the gear maths in widgets/eng-gears.js
const assert = require('assert');
const { solve, mod1 } = require('../widgets/eng-gears.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
const base = { rpm: 3000, torque: 150, eff: 0.97 };
const epi = (fixed, input, n = [30, 24]) => solve({ ...base, type: 'epicyclic', n, fixed, input });
let r = epi('ring', 'sun');
near(r.ratio, 3.6, 1e-12, 'ring fixed'); near(r.out, 833.333, 0.001, 'carrier speed'); near(r.torque, 523.8, 1e-9, 'torque'); assert.strictEqual(r.epi.Nr, 78);
near(epi('sun', 'ring').ratio, 1 + 30 / 78, 1e-12, 'sun fixed'); near(epi('carrier', 'sun').ratio, -2.6, 1e-12, 'carrier fixed');
for (const f of ['sun', 'ring', 'carrier']) for (const i of ['sun', 'ring', 'carrier']) if (f !== i) {
  const s = epi(f, i), w = s.epi.w; near(w.sun * 30 + w.ring * 78 - w.carrier * 108, 0, 1e-9, 'equation ' + f + i); near(w[f], 0, 0, 'fixed stays');
}
r = solve({ type: 'compound', n: [15, 45, 15, 60], rpm: 1440, torque: 2.5, eff: 0.9216 });
near(r.ratio, 12, 1e-12, 'compound'); near(r.out, 120, 1e-9, 'compound speed'); near(r.torque, 27.648, 1e-9, 'compound torque');
r = solve({ type: 'simple', n: [20, 60, 30], idler: true, rpm: 960, torque: 4, eff: 0.9 });
near(r.ratio, 3, 1e-12, 'idler same way'); near(r.torque, 10.8, 1e-9, 'idler torque');
near(solve({ type: 'simple', n: [20, 60, 30], idler: false, rpm: 960, torque: 4, eff: 0.9 }).ratio, -3, 1e-12, 'pair reverses');

// teeth stay meshed (tooth in gap) while turning
const TAU = 2 * Math.PI, half = (x, label) => near(Math.abs(mod1(x) - 0.5), 0, 1e-9, label);
for (const c of [{ type: 'simple', n: [13, 37, 21], idler: true }, { type: 'compound', n: [15, 45, 17, 59] }]) {
  const g = solve({ ...base, ...c }).gears;
  const pairs = c.type === 'simple' ? [[0, 1], [1, 2]] : [[0, 1], [2, 3]];
  for (const t of [0, 0.0123]) for (const [i, j] of pairs) {
    const a = g[i], b = g[j], tha = a.ph + a.w * TAU / 60 * t, thb = b.ph + b.w * TAU / 60 * t;
    half(mod1(a.N * (0 - tha) / TAU) + mod1(b.N * (Math.PI - thb) / TAU), c.type + ' mesh ' + i);
  }
}
let count = 0;
for (let Ns = 12; Ns <= 60; Ns++) for (let Np = 12; Np <= 48; Np++) {
  const E = epi('carrier', 'sun', [Ns, Np]).epi;
  for (const t of [0, 0.0071]) {
    const R = t * TAU / 60;
    for (const p of E.planets) {
      const psi = p.psi + E.w.carrier * R, thp = p.ph + E.wp * R, ths = E.w.sun * R, thr = E.ringPh + E.w.ring * R;
      half(mod1(E.Ns * (psi - ths) / TAU) + mod1(E.Np * (psi + Math.PI - thp) / TAU), 'sun mesh ' + Ns + ' ' + Np);
      half(E.Np * (psi - thp) / TAU - E.Nr * (psi - thr) / TAU, 'ring mesh ' + Ns + ' ' + Np);
    }
  }
  // neighbouring planets do not collide
  const k = E.planets.length; assert(2 * E.d * Math.sin(Math.PI / k) > E.Np + 2 || k === 2, 'collision'); count++;
}
console.log('ok', count, 'epicyclic sets checked');

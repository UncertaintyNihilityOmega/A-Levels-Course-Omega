// data/eng-vibration.test.js: node test of the formulas in widgets/eng-vibration.js
const assert = require('assert');
const { mag, trans, lag, free, props } = require('../widgets/eng-vibration.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
// the free motion satisfies x'' + 2 z wn x' + wn^2 x = 0 from x = 1 at rest, in every damping case
for (const z of [0, 0.05, 0.3, 0.999, 1, 1.5, 2]) {
  const wn = 10, h = 1e-4;
  near(free(0, z, wn), 1, 1e-12, 'x0 ' + z); near((free(h, z, wn) - free(-h, z, wn)) / (2 * h), 0, 1e-5, 'v0 ' + z);
  for (let t = 0.05; t < 2; t += 0.13) {
    const x = free(t, z, wn), v = (free(t + h, z, wn) - free(t - h, z, wn)) / (2 * h), a = (free(t + h, z, wn) - 2 * x + free(t - h, z, wn)) / (h * h);
    near(a + 2 * z * wn * v + wn * wn * x, 0, 2e-3, 'ode z=' + z + ' t=' + t);
  }
}
// steady forced response satisfies the equation of motion
for (const [r, z] of [[0.3, 0.1], [1, 0.05], [2.5, 0.5]]) {
  const wn = 1, w = r, M = mag(r, z), p = lag(r, z);
  for (let t = 0; t < 10; t += 0.7) near(-w * w * M * Math.sin(w * t - p) + 2 * z * wn * w * M * Math.cos(w * t - p) + M * Math.sin(w * t - p), Math.sin(w * t), 1e-9, 'forced');
}
near(mag(Math.sqrt(2) * 0 + 1, 0.1), 5, 1e-12, 'resonance 1/2z');
near(mag(43.9823 / 50, 0.1), 3.489, 0.001, 'chapter machine'); near(trans(157.0796 / Math.sqrt(176000 / 45), 0.05), 0.194, 0.0005, 'chapter mounts');
for (const z of [0, 0.1, 1]) near(trans(Math.SQRT2, z), 1, 1e-12, 'TR at sqrt2');
assert(trans(3, 0.5) > trans(3, 0.05)); assert(trans(1, 0.5) < trans(1, 0.05));
const p = props(80, 200000, 800); near(p.wn, 50, 1e-12, 'wn'); near(p.z, 0.1, 1e-12, 'zeta');
console.log('ok');

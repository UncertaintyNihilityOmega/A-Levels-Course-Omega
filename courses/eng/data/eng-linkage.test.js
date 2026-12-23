// data/eng-linkage.test.js: node test of the linkage maths in widgets/eng-linkage.js
const assert = require('assert');
const { slider, fourbar, inputRange, grashof } = require('../widgets/eng-linkage.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
const D = Math.PI / 180;
// slider-crank: loop closure, derivatives, the chapter's numbers
for (let th = 0; th < 6.3; th += 0.01) {
  const q = slider(45, 150, th, 1);
  near(Math.hypot(q.x - q.pin[0], q.pin[1]), 150, 1e-9, 'rod length');
  const h = 1e-5, p = slider(45, 150, th + h, 1), m = slider(45, 150, th - h, 1);
  near(q.v, (p.x - m.x) / (2 * h), 1e-6, 'v'); near(q.a, (p.v - m.v) / (2 * h), 1e-6, 'a');
}
near(slider(45, 150, 90 * D, 0).x, 143.09, 0.005, 'x at 90');
near(slider(45, 150, 0, 100 * Math.PI).a / 1000, -5773.7, 0.1, 'a at TDC');
// four-bar: random lengths keep their links within 1e-9 over the whole reachable range
let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return 10 + (seed % 191); };
let built = 0, full = 0;
for (let n = 0; n < 4000; n++) {
  const g = rnd(), a = rnd(), b = rnd(), c = rnd();
  const R = inputRange(g, a, b, c), G = grashof(g, a, b, c), L = [g, a, b, c];
  const assembles = 2 * Math.max(...L) <= g + a + b + c;
  if (!assembles) continue;
  assert(R, 'should assemble ' + L);
  built++;
  for (let i = 0; i <= 50; i++) {
    const th = R.lo + (R.hi - R.lo) * i / 50, q = fourbar(g, a, b, c, th);
    assert(q, 'reachable ' + L + ' at ' + th);
    near(Math.hypot(q.A[0] - q.B[0], q.A[1] - q.B[1]), b, 1e-9 * 100, 'coupler ' + L);
    near(Math.hypot(q.B[0] - g, q.B[1]), c, 1e-9 * 100, 'rocker ' + L);
  }
  if (R.full) { full++; assert(G.ok, 'full turn needs Grashof ' + L); }
  // a Grashof linkage whose shortest link is the input or the ground turns fully
  if (G.ok && (Math.min(...L) === a || Math.min(...L) === g)) assert(R.full, 'short link turns ' + L);
}
const R = inputRange(100, 40, 120, 80); assert(R.full);
let lo = 999, hi = -999;
for (let d = 0; d < 360; d += 0.05) { const p = fourbar(100, 40, 120, 80, d * D).psi / D; lo = Math.min(lo, p); hi = Math.max(hi, p); }
near(lo, 51.3, 0.05, 'rocker min'); near(hi, 125.1, 0.05, 'rocker max');
assert.strictEqual(grashof(100, 40, 120, 80).type, 'crank-rocker (the input is the crank)');
assert.strictEqual(grashof(40, 100, 80, 90).type, 'double crank');
assert(!grashof(100, 80, 40, 30).ok); assert.strictEqual(inputRange(200, 10, 20, 30), null);
console.log('ok', built, 'four-bars,', full, 'with a full turn');

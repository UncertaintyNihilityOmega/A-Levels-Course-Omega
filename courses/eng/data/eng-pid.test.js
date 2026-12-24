// data/eng-pid.test.js: node test of widgets/eng-pid.js against eng.control
const assert = require('assert');
const { PLANTS, simulate, measure } = require('../widgets/eng-pid.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
const base = { plant: 'oven', kp: 4, ki: 0, kd: 0, delay: 0, limit: false, windup: true, dist: false };
const run = (o) => measure(Object.assign({}, base, o));

// P only, first-order plant: error = 1/(1 + Kp K) within 0.5%
for (const kp of [0.5, 1, 4, 9, 20]) near(run({ kp }).error, 1 / (1 + kp), 0.005 / (1 + kp), 'P error ' + kp);
// and on the other two plants (dc gain 1)
for (const plant of ['motor', 'mass']) near(run({ plant, kp: 4 }).error, 0.2, 0.002, plant + ' P error');
// integral removes it
near(run({ ki: 0.05 }).error, 0, 1e-3, 'PI');
// delayed oven, the numbers quoted in the chapter
let m = run({ kp: 2, delay: 10 }); near(m.overshoot, 0, 1, 'Kp 2'); near(m.settle, 52, 2, 'Kp 2 settle');
m = run({ kp: 5, delay: 10 }); near(m.overshoot, 33, 2, 'Kp 5'); near(m.settle, 85, 2, 'Kp 5 settle');
m = run({ kp: 9, delay: 10 }); near(m.overshoot, 92, 3, 'Kp 9'); near(m.settle, 500, 20, 'Kp 9 settle');
assert.strictEqual(run({ kp: 12, delay: 10 }).state, 'unstable');
m = run({ kp: 10, delay: 10 }); assert(m.state !== 'unstable' && (m.settle === null || m.settle > 1000), 'just below the ultimate gain');
assert.strictEqual(run({ kp: 10.2, delay: 10 }).state, 'unstable', 'just above');
m = run({ kp: 6.04, ki: 0.321, kd: 28.4, delay: 10 }); near(m.overshoot, 56, 2, 'ZN'); near(m.settle, 96, 2, 'ZN settle');
m = run({ kp: 4, ki: 0.05, kd: 20, delay: 10 }); assert(m.overshoot < 1, 'gentle'); near(m.settle, 50, 2, 'gentle settle');
// slider: the chapter's P, PI, PID
m = run({ plant: 'mass', kp: 8 }); near(m.final, 8 / 9, 0.001, 'mass final'); near(m.overshoot, 77, 2, 'mass P overshoot');
m = run({ plant: 'mass', kp: 8, ki: 4, kd: 3.7 }); near(m.overshoot, 15, 2, 'mass PID'); near(m.settle, 4, 0.4, 'mass PID settle');
// every preset of every plant is stable
for (const [name, p] of Object.entries(PLANTS)) for (const [k, g] of Object.entries(p.pre)) {
  m = run({ plant: name, kp: g[0], ki: g[1], kd: g[2] });
  assert.strictEqual(m.state, 'stable', name + ' ' + k + ' ' + m.state);
}
// limits: the integral winds up without anti-windup
const a = run({ kp: 4, ki: 0.2, limit: true }), b = run({ kp: 4, ki: 0.2, limit: true, windup: false });
assert(b.overshoot > a.overshoot + 5, 'windup ' + a.overshoot + ' ' + b.overshoot);
// the disturbance moves the output at half time and integral action brings it back
let r = simulate(Object.assign({}, base, { ki: 0.05 }), 600, true);
const at = (t) => r.y[r.t.findIndex((v) => v >= t)];
assert(at(330) < 0.99, 'dip'); near(at(600), 1, 0.01, 'recovered');
// nothing blows up at the slider extremes
for (const [name, p] of Object.entries(PLANTS)) for (const i of [0, 1]) {
  m = run({ plant: name, kp: p.r.kp[i], ki: p.r.ki[i], kd: p.r.kd[i], delay: p.r.delay[i] });
  assert(m.state, name + i);
  if (m.state === 'stable') assert(isFinite(m.final) && isFinite(m.overshoot), 'finite');
}
console.log('ok');

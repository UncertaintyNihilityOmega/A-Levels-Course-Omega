// data/eng-opamp.test.js: node test of widgets/eng-opamp.js against eng.opamps
const assert = require('assert');
const { simulate, gain, noiseGain, thresholds, nodes, step, inputs } = require('../widgets/eng-opamp.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
const base = { c: 'inverting', r1: 10, rf: 100, vin: 0.5, f: 1000, vs: 9, gbp: 1e6, sr: 0.5, sat: true, bw: true, slew: true, noise: true };
const run = (o) => simulate(Object.assign({}, base, o));

near(gain(base), -10, 1e-12, 'inverting gain');
let r = run({ f: 100 });
near(r.peak, 5, 0.01, 'gain -10 at low f'); assert(!r.clipped && !r.slewed, 'clean');
near(r.inp[500].v1 * -10, r.out[500], 0.01, 'sign');
r = run({ c: 'follower', vin: 2 }); near(r.peak, 2, 0.001, 'follower'); near(noiseGain(Object.assign({}, base, { c: 'follower' })), 1, 0, 'ng');
r = run({ vin: 1.5 }); assert(r.clipped, 'clips'); near(r.peak, 9, 1e-9, 'at the supply');
r = run({ f: 100000 }); assert(r.slewed, 'slew limited'); near(r.peak, 0.5e6 / (4 * 100000), 0.06, 'triangle SR·T/4');
r = run({ f: 100000, slew: false, sat: false }); near(r.fc, 1e6 / 11, 1, 'fc'); near(r.peak, 5 / Math.sqrt(1 + (100000 * 11 / 1e6) ** 2), 0.02, 'roll-off');
r = run({ f: 100000, slew: false, sat: false, bw: false }); near(r.peak, 5, 1e-3, 'ideal');
r = run({ vin: 1.5, sat: false }); near(r.peak, 15, 0.05, 'no supply limit');
r = run({ f: 20000 }); assert(r.slewed, '0.63 V/us needed at 20 kHz');

// Schmitt thresholds ±V_S R1/(R1+RF), one switch each way per cycle even with noise
const sch = { c: 'schmitt', r1: 10, rf: 82, vin: 3, f: 100 };
const th = thresholds(Object.assign({}, base, sch));
near(th.ut, 9 * 10 / 92, 1e-12, 'UT'); near(th.lt, -9 * 10 / 92, 1e-12, 'LT');
r = run(sch); assert.strictEqual(r.switches, 2, 'schmitt switches ' + r.switches);
r = run(Object.assign({}, sch, { c: 'comparator' })); assert(r.switches > 4, 'comparator chatters ' + r.switches);
r = run(Object.assign({}, sch, { c: 'comparator', noise: false })); assert.strictEqual(r.switches, 2, 'clean comparator');
r = run(Object.assign({}, sch, { vin: 0.5, noise: false })); assert.strictEqual(r.switches, 0, 'stuck below threshold');

// node voltages satisfy Kirchhoff
let s = Object.assign({}, base, { c: 'difference', r1: 10, rf: 100, vin: 0.3 });
let i = inputs(s, 1), vo = 10 * (i.v2 - i.v1), n = nodes(s, i, vo); near(n.p, n.m, 1e-9, 'difference V+ = V-');
s.c = 'summing'; i = inputs(s, 1); vo = -10 * (i.v1 + i.v2); near(nodes(s, i, vo).m, 0, 1e-9, 'virtual earth');
s.c = 'inverting'; near(nodes(s, { v1: 0.5 }, -5).m, 0, 1e-9, 'inv virtual earth');
assert.strictEqual(step(10, 1), 11); assert.strictEqual(step(10, -1), 9.1); assert.strictEqual(step(91, 1), 100); assert.strictEqual(step(1000, 1), 1000); assert.strictEqual(step(0.1, -1), 0.1);
// 5 V in at 1 kHz clips; it needs 0.31 V per us at most, so it must not also be called slew limited
r = run({ vin: 5 }); assert(r.clipped && !r.slewed, 'clipped only'); r = run({ f: 20000 }); assert(r.slewed && !r.clipped, 'slew limited only');
console.log('ok');

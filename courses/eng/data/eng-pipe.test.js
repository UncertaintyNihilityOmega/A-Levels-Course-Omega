// data/eng-pipe.test.js: node test of widgets/eng-pipe.js against the worked examples of eng.flow
const assert = require('assert');
const { solve } = require('../widgets/eng-pipe.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);

const house = { L: 30, D: 20, eps: 0.0015, Q: 0.30, dz: 5, K: 10.15, eta: 0.6 };
let r = solve(house);
near(r.v, 0.955, 5e-4, 'speed'); near(r.Re, 19099, 1, 'Re'); near(r.f, 0.02616, 5e-6, 'f'); near(r.hf, 1.824, 5e-4, 'hf');
near(r.hm, 0.472, 5e-4, 'hm'); near(r.H, 7.30, 5e-3, 'H'); assert.strictEqual(r.regime, 'turbulent');
near(r.Pin, 1000 * 9.81 * 3e-4 * r.H / 0.6, 1e-9, 'power');
near(solve({ ...house, D: 10 }).hf / r.hf, 27.4, 0.05, 'halving D');
near(solve({ ...house, D: 15 }).H, 13.67, 0.01, '15 mm');
const sump = solve({ L: 60, D: 80, eps: 0.045, Q: 12, dz: 18, K: 8, eta: 0.65 });
near(sump.H, 24.47, 0.005, 'sump head'); near(sump.Pin, 4432, 2, 'sump power');
const oil = solve({ L: 20, D: 50, eps: 0, Q: 0.0001, dz: 0, K: 0, eta: 0.5 });
assert.strictEqual(oil.regime, 'laminar'); near(oil.f, 64 / oil.Re, 1e-12, 'laminar f');
assert.strictEqual(solve({ ...house, Q: 0.04 }).regime, 'transitional');
assert.strictEqual(solve({ ...house, dz: -20 }).Pin, 0);
console.log('ok');

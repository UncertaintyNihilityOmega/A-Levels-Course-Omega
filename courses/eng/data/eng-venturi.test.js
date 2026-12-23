// data/eng-venturi.test.js: node test of widgets/eng-venturi.js against eng.fluids
const assert = require('assert');
const { solve, diameter } = require('../widgets/eng-venturi.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
const base = { d1: 100, d2: 50, v1: 1.5, fluid: 'water', friction: false };
let r = solve(base);
near(r.v2, 6, 1e-12, 'v2'); near(r.Q, 11.781, 1e-3, 'flow'); near(r.drop, 16.875, 1e-9, 'drop'); assert(!r.boils);
for (let i = 0; i <= 50; i++) near(r.at(i / 50).total, 101.125, 1e-9, 'total flat');
near(r.at(0.5).p, 100 - 16.875, 1e-9, 'throat'); near(r.at(1).p, 100, 1e-9, 'recovered');
assert(solve({ ...base, d2: 25 }).boils, 'cavitation at 25 mm');
const f = solve({ ...base, friction: true });
assert(f.at(1).total < f.at(0).total && f.at(1).p < 100, 'friction lowers the total');
assert(!solve({ ...base, fluid: 'air', v1: 30, d2: 20 }).boils);
assert(diameter(0, 100, 50) === 100 && diameter(0.5, 100, 50) === 50);
console.log('ok');

// data/eng-wall.test.js: node test of widgets/eng-wall.js against eng.heat
const assert = require('assert');
const { compute, parse, resist } = require('../widgets/eng-wall.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);

const after = parse('brick:102.5,cavity:50,wool:100,block:100');
assert(!after.bad.length && after.layers.length === 4, 'parse');
let r = compute(after.layers, 20, 0);
near(r.R, 3.6875, 1e-3, 'R after'); near(r.U, 0.271, 5e-4, 'U after'); near(r.lossW, 542, 0.5, 'Q after');
near(r.T[1], 0.2, 0.05, 'outer face'); near(r.T[2], 1.1, 0.05, 'T2'); near(r.T[3], 2.1, 0.05, 'T3'); near(r.T[4], 15.7, 0.05, 'T4'); near(r.inner, 19.3, 0.05, 'inner face');
near(r.T[r.T.length - 1], 20, 1e-9, 'closes at the inside air');
assert(r.dew.kind === 'inside' && r.dew.layer === 2, 'dew in the wool'); near(r.dew.depth, 27.1, 0.1, 'dew depth');

r = compute(parse('brick:102.5,cavity:50,block:100').layers, 20, 0);
near(r.R, 1.1875, 1e-3, 'R before'); near(r.U, 0.842, 5e-4, 'U before'); near(r.lossW, 1684, 1, 'Q before');

// order of layers does not change U
const swapped = compute(parse('wool:100,brick:102.5,block:100,cavity:50').layers, 20, 0);
near(swapped.U, compute(after.layers, 20, 0).U, 1e-12, 'order');
assert(compute(parse('glass:4').layers, 20, 0).dew.kind === 'surface', 'single glazing mists');
near(compute(parse('glass:4').layers, 20, 0).U, 5.71, 5e-3, 'glass U');
assert(compute(after.layers, 30, 20).dew.kind === 'none', 'warm outside');
assert(compute(after.layers, 10, 0).dew.kind === 'room', 'cold room');
assert(compute(after.layers, 0, 20).lossW < 0, 'heat gain');
near(resist({ id: 'cavity', mm: 10 }), 0.18, 0, 'cavity fixed');
const bad = parse('cheese:10,brick:abc,wool:9999,,');
assert(bad.layers.length === 2 && bad.bad.length === 3 && bad.layers[1].mm === 300, 'bad input ' + JSON.stringify(bad));
assert(parse('').layers.length === 0);
console.log('ok');

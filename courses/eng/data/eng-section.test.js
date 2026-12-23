// data/eng-section.test.js: node test of the section maths in widgets/eng-section.js
const assert = require('assert');
const { props, stress } = require('../widgets/eng-section.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
let p = props('rect', { b: 50, d: 100 }, 'bend');
near(p.I / 1e4, 416.7, 0.05, 'rect I'); near(p.Z / 1e3, 83.3, 0.05, 'rect Z');
p = props('circle', { d: 50 }, 'torsion');
near(p.I / 1e4, 61.4, 0.05, 'circle J'); near(p.Z, Math.PI * 50 ** 3 / 16, 1e-6, 'J/r'); near(p.Z / p.sq.Z, 1, 1e-9, 'same circle');
p = props('tube', { d: 50, t: 10 }, 'torsion');
near(p.I, Math.PI * (50 ** 4 - 30 ** 4) / 32, 1e-6, 'tube J'); near(p.Z / p.sq.Z, 1.7, 0.005, 'tube vs solid');
p = props('i', { D: 203.2, B: 133.2, T: 7.8, t: 5.7 }, 'bend');
near(p.I / 1e4, 2298, 1, 'UB I without root radius'); assert(p.Z / p.sq.Z > 7);
p = props('box', { b: 100, d: 150, t: 5 }, 'bend'); near(p.I, 7545000, 1e-6, 'box I');
p = props('rect', { b: 50, d: 50 }, 'bend'); near(p.Z / p.sq.Z, 1, 1e-9, 'square vs square');
assert(props('tube', { d: 20, t: 10 }, 'bend').err); assert(props('box', { b: 20, d: 50, t: 10 }, 'bend').err);
assert(props('i', { D: 50, B: 30, T: 25, t: 5 }, 'bend').err);
near(stress(10, 1e5), 100, 1e-9, 'stress units');
console.log('ok');

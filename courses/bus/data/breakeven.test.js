// node data/breakeven.test.js: the widget's arithmetic against hand values
const { calc } = require('../widgets/breakeven.js'), a = require('assert');
const eq = (g, w) => a(Math.abs(g - w) < 1e-6, g + ' != ' + w);
let r = calc(4800, 20, 8, 600); eq(r.be, 400); eq(r.beRev, 8000); eq(r.mos, 200); eq(r.profit, 2400); eq(r.mosPct, 33.3333333333);
r = calc(5000, 20, 8, 600); eq(r.be, 417); eq(r.profit, 2200);
r = calc(4800, 8, 8, 600); a(r.be === undefined); eq(r.profit, -4800);
r = calc(0.3, 0.4, 0.3, 5); eq(r.be, 3); // floating point: not 4
r = calc(1200, 3.6, 1.2, 400); eq(r.be, 500); eq(r.mos, -100); eq(r.profit, -240);
console.log('ok');

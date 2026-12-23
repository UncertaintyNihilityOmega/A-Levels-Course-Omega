// node data/eng-fatigue.test.js: checks the P4 widgets' numbers against their chapter examples.
'use strict';
const assert = require('assert');
const f = require('../widgets/eng-fatigue.js');
const s = require('../widgets/eng-stressstrain.js');
const a = require('../widgets/eng-ashby.js');
const sf = (x, n) => Number(x.toPrecision(n || 3));

// eng.failure, Miner example: 2000 at 300, 10 000 at 260, 40 000 at 230 MPa
assert.strictEqual(sf(f.life(300, 360, 0.085, 200)), 8540);
assert.strictEqual(sf(f.life(260, 360, 0.085, 200)), 46000);
assert.strictEqual(sf(f.life(230, 360, 0.085, 200)), 195000);
assert.strictEqual(sf(f.miner([{ s: 300, n: 2000 }, { s: 260, n: 10000 }, { s: 230, n: 40000 }], 360, 0.085, 200)), 0.657);
assert.strictEqual(f.life(180, 360, 0.085, 200), Infinity);
assert.deepStrictEqual(f.params({ a: 'x', b: '-3', limit: '9999' }), { a: 360, b: 0.03, limit: 342 });

// eng.materials curves: the values the chapter quotes
assert.strictEqual(sf(s.MAT.steel.f(0.17)), 410);
assert.strictEqual(sf(s.MAT.aluminium.f(260 / 70000 + 0.002)), 260);
assert.strictEqual(sf(s.MAT.castiron.f(0.006)), 250);
assert.strictEqual(sf(s.MAT.polymer.f(0.6)), 90);
assert.strictEqual(sf(s.MAT.cfrp.f(s.MAT.cfrp.ef)), 600);
assert.strictEqual(sf(s.energy('steel', 0.25)), 90.7);
assert.strictEqual(s.state('steel', 0.001), 'elastic');
assert.strictEqual(s.state('steel', 0.2), 'necking');
assert.strictEqual(s.state('steel', 0.25), 'broken');

// eng.selection: tie index puts steel, aluminium and titanium close together; beam index separates them
const get = (n) => a.M.find((m) => m[0] === n);
const t = ['low-carbon steel', 'aluminium alloys', 'titanium alloys'].map((n) => a.index(get(n), 'E', 'tie'));
assert(Math.max(...t) / Math.min(...t) < 1.3);
assert(a.index(get('aluminium alloys'), 'E', 'beam') > 1.6 * a.index(get('low-carbon steel'), 'E', 'beam'));
const top = a.above('E', 'beam', 3).map((m) => m[0]);
assert(top.includes('CFRP') && top.includes('wood (along grain)') && !top.includes('low-carbon steel'));
console.log('ok: tie ' + t.map((v) => v.toFixed(1)).join(' ') + '; beam above 3: ' + top.join(', '));

// data/lat_endings_test.js: node data/lat_endings_test.js  (tests the pure functions of widgets/lat-endings.js); "print" lists some paradigms
const path = require('path'); const assert = require('assert');
const core = require(path.join(__dirname, '..', 'widgets', 'lat-endings.js'));
const D = core.DATA; const find = (e) => Object.values(D.sets).flat().find((r) => r.entry.startsWith(e + ','));
const show = (r) => ['sg', 'pl'].map((n) => ['nom', 'voc', 'acc', 'gen', 'dat', 'abl'].map((c) => r.f[n + '|' + c]).join(' ')).join(' // ');
if (process.argv[2] === 'print') { for (const e of ['pater', 'mare', 'animal', 'nox', 'mōns', 'diēs', 'rēs', 'cornū', 'nōmen', 'caput', 'cīvis', 'fīlius', 'deus', 'dea', 'urbs', 'homō']) console.log(e, '|', show(find(e))); process.exit(0); }
// parseSets
assert.deepStrictEqual(core.parseSets('').sets, ['1', '2']); assert.deepStrictEqual(core.parseSets(undefined).sets, ['1', '2']);
assert.deepStrictEqual(core.parseSets(' 3I , adj ,3i,x ').sets, ['3i', 'adj']); assert.deepStrictEqual(core.parseSets('x,9').bad, ['x', '9']);
assert.deepStrictEqual(core.parseSets('9').sets, []);
// readings
const rd = (e, shown, fc) => core.readings(find(e), shown, fc);
const keys = (r) => r.need.map((p) => p.join('|')).sort();
assert.deepStrictEqual(keys(rd('puella', 'puella')), ['sg|abl', 'sg|nom']); assert.deepStrictEqual(rd('puella', 'puella').free, [['sg', 'voc']]);
assert.deepStrictEqual(keys(rd('puella', 'puellae')), ['pl|nom', 'sg|dat', 'sg|gen']);
assert.deepStrictEqual(keys(rd('servus', 'servi')), ['pl|nom', 'sg|gen']); assert.deepStrictEqual(keys(rd('servus', 'serve')), ['sg|voc']);
assert.deepStrictEqual(keys(rd('servus', 'servo')), ['sg|abl', 'sg|dat']);
assert.deepStrictEqual(keys(rd('bellum', 'bellum')), ['sg|acc', 'sg|nom']); assert.deepStrictEqual(keys(rd('bellum', 'bella')), ['pl|acc', 'pl|nom']);
assert.deepStrictEqual(keys(rd('fīlius', 'fili')), ['sg|gen', 'sg|voc']);
assert.deepStrictEqual(keys(rd('puella', 'puellam', 'acc')), ['sg|acc']); assert.deepStrictEqual(keys(rd('puella', 'puella', 'abl')), ['sg|abl']);
assert.deepStrictEqual(keys(rd('manus', 'manus')), ['pl|acc', 'pl|nom', 'sg|gen', 'sg|nom']);
assert.deepStrictEqual(keys(rd('exercitus', 'exercitus')), ['pl|acc', 'pl|nom', 'sg|gen', 'sg|nom']);
assert.deepStrictEqual(keys(rd('rēx', 'reges')), ['pl|acc', 'pl|nom']);
assert.deepStrictEqual(keys(rd('diēs', 'dies')), ['pl|acc', 'pl|nom', 'sg|nom']);
// every task in every set has at least one reading, and the displayed form is among them; check() logic
for (const k of Object.keys(D.sets)) for (const r of D.sets[k]) for (const n of ['sg', 'pl']) for (const c of ['nom', 'acc', 'gen', 'dat', 'abl', 'voc']) {
  const t = core.makeTask(r, n, c, false); assert(t.read.need.length + t.read.free.length >= 1, r.entry + n + c);
  for (let i = 0; i < 3; i++) { const u = core.makeTask(r, n, c, true); assert(u.read.need.length + u.read.free.length >= 1, u.phrase); }
}
for (const p of D.adj) for (const n of ['sg', 'pl']) for (const c of ['nom', 'acc', 'gen', 'dat', 'abl']) {
  const r = { pair: true, adj: p.adj, noun: p.noun, g: p.g }; const t = core.makeTask(r, n, c, false);
  assert(t.read.need.length >= 1 && t.shown.split(' ').length === 2, t.phrase); assert(t.read.need.some((q) => q[0] === n && q[1] === c), t.phrase);
}
const t = core.makeTask(find('puella'), 'sg', 'gen', false); assert.strictEqual(t.phrase, 'puellae');
assert.strictEqual(core.check(t, ['sg|gen', 'sg|dat', 'pl|nom']).right, true); assert.strictEqual(core.check(t, ['sg|gen']).right, false);
assert.deepStrictEqual(core.check(t, ['sg|gen', 'pl|acc']).extra, ['pl|acc']); assert.deepStrictEqual(core.check(t, ['sg|gen']).missed.sort(), ['pl|nom', 'sg|dat']);
const t2 = core.makeTask(find('puella'), 'sg', 'nom', false);               // free vocative: accepted, not required
assert.strictEqual(core.check(t2, ['sg|nom', 'sg|abl']).right, true); assert.strictEqual(core.check(t2, ['sg|nom', 'sg|abl', 'sg|voc']).right, true);
console.log('lat-endings: all tests pass');

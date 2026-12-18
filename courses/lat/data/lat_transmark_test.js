// node data/lat_transmark_test.js (run from the course folder): tests the logic of widgets/lat-transmark.js (runs, matching, marks, bad attributes)
const path = require('path'); const core = require(path.join(process.cwd(), 'widgets', 'lat-transmark.js')); const assert = require('assert');
const D = core.DATA;
assert.deepStrictEqual(core.parseOpts({}).bad, []); assert.strictEqual(core.parseOpts({ 'data-set': 'nope' }).set, 'horatius'); assert.strictEqual(core.parseOpts({ 'data-set': 'nope' }).bad.length, 1);
assert.strictEqual(core.parseOpts({ 'data-set': 'CANNAE', 'data-start': '3' }).start, 2); assert.strictEqual(core.parseOpts({ 'data-start': '99' }).start, 0); assert.strictEqual(core.parseOpts({ 'data-start': 'x' }).bad.length, 1);
assert.strictEqual(core.parseOpts({ set: 'icarus' }).items.length, 5); assert.strictEqual(core.parseOpts(null).set, 'horatius'); assert.strictEqual(core.parseOpts(undefined).start, 0);
assert.deepStrictEqual(core.runsOf([false, true, true, false, true]), [{ a: 1, b: 2 }, { a: 4, b: 4 }]); assert.deepStrictEqual(core.runsOf([]), []); assert.deepStrictEqual(core.runsOf([true]), [{ a: 0, b: 0 }]);
let n = 0;
for (const s of Object.keys(D.sets)) for (const it of D.sets[s]) {
  n++;
  const taps = it.tokens.map(() => false), kinds = {};
  it.errors.forEach(e => e.spans.forEach(sp => { for (let i = sp[0]; i <= sp[1]; i++) taps[i] = true; }));
  const runs = core.runsOf(taps); runs.forEach(r => { const hit = it.errors.find(e => e.spans.some(sp => !(r.b < sp[0] || r.a > sp[1]))); kinds[core.runKey(r)] = hit.kind; });
  const a = core.analyse(it, taps, kinds, it.mark);
  assert.strictEqual(a.found, a.total, it.id + ': perfect play should find every error'); assert.strictEqual(a.falseAlarms, 0, it.id); assert.strictEqual(a.markNote, 'Your mark matches ours.');
  assert(a.rows.every(r => r.kindOk === true || r.errs.length > 1), it.id + ": kinds");
  const none = core.analyse(it, it.tokens.map(() => false), {}, null); assert.strictEqual(none.missed.length, it.errors.length); assert.strictEqual(none.markNote, 'You did not choose a mark.');
  const all = core.analyse(it, it.tokens.map(() => true), {}, 0); assert.strictEqual(all.rows.length, 1);
  for (let t = 0; t < 30; t++) { const rt = it.tokens.map(() => Math.random() < 0.3); core.analyse(it, rt, {}, 3); }
  const fa = it.tokens.map(() => false); const free = it.tokens.findIndex((w, i) => !it.errors.some(e => e.spans.some(sp => i >= sp[0] && i <= sp[1]))); fa[free] = true;
  const r = core.analyse(it, fa, {}, null); assert.strictEqual(r.falseAlarms, 1); assert(r.rows[0].fine.length > 5);
  assert(it.mark >= 2 && it.mark <= 5);
}
console.log('lat-transmark logic ok:', n, 'exercises');

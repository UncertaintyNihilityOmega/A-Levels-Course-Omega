// data/lat_clause_test.js: logic tests for widgets/lat-clause.js (run from the course folder: node data/lat_clause_test.js)
const path = require('path'); const assert = require('assert');
const c = require(path.join(process.cwd(), 'widgets', 'lat-clause.js'));
let n = 0;
Object.keys(c.DATA.sentences).forEach(function (id) {
  const s = c.DATA.sentences[id], r = c.newRun(id);
  s.path.forEach(function (right, k) {
    const node = c.DATA.tree[r.node];
    node.opts.forEach(function (o) {
      if (o.id !== right) { const before = r.trail.length, w = c.choose(r, o.id); assert(!w.ok && w.msg && w.msg.split('. ').length <= 2, id + ' ' + o.id); assert.strictEqual(r.trail.length, before); n++; }
    });
    const res = c.choose(r, right); assert(res.ok, id + ' step ' + k);
  });
  assert(r.done && r.leaf && r.leaf.name, id); assert.strictEqual(r.trail[r.trail.length - 1].opt.to, s.leaf);
  assert(c.back(r) && !r.done && r.trail.length === s.path.length - 1, id + ' back');
  c.restart(r); assert(r.trail.length === 0 && r.node === 'root' && !r.done);
});
assert.strictEqual(c.parseOpts({ 'data-set': 'ut' }).set, 'ut');
assert.strictEqual(c.parseOpts({ set: 'CUM ' }).set, 'cum');
const bad = c.parseOpts({ 'data-set': 'nonsense', 'data-start': 'x' }); assert(bad.set === 'all' && bad.bad.length === 1 && bad.start === 0);
assert.strictEqual(c.parseOpts({ 'data-start': '3', 'data-set': 'time' }).start, 2);
assert.strictEqual(c.parseOpts({ 'data-start': '99', 'data-set': 'time' }).start, 0);
assert.strictEqual(c.parseOpts(null).set, 'all'); assert.strictEqual(c.parseOpts(undefined).ids.length, Object.keys(c.DATA.sentences).length);
['ut', 'cum', 'indirect', 'time', 'si'].forEach(function (k) { const ids = c.DATA.sets[k]; assert(ids.length >= 8 && ids.length <= 10, k); });
console.log('ok: ' + Object.keys(c.DATA.sentences).length + ' sentences, ' + n + ' wrong turns checked');

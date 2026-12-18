// data/lat_scan_test.js: logic tests for widgets/lat-scan.js (run from the course folder: node data/lat_scan_test.js)
const path = require('path'); const assert = require('assert');
const c = require(path.join(process.cwd(), 'widgets', 'lat-scan.js'));
let n = 0;
// mark scheme
[[12, 5], [11, 5], [10, 4], [9, 4], [8, 3], [7, 3], [6, 2], [5, 2], [4, 1], [3, 1], [2, 0], [1, 0], [0, 0]].forEach(function (p) { assert.strictEqual(c.markFor(p[0]), p[1], 'markFor ' + p[0]); });
assert.strictEqual(c.cycle(null), 'L'); assert.strictEqual(c.cycle('L'), 'S'); assert.strictEqual(c.cycle('S'), 'x'); assert.strictEqual(c.cycle('x'), null);
Object.keys(c.DATA.items).forEach(function (id) {
  const it = c.newItem(id);
  // an empty item scores nothing and says so
  let r = c.checkItem(it); assert.strictEqual(r.correct, 0, id + ' empty'); assert.strictEqual(r.total, it.lines.length * 6, id);
  // the shown scansion is all right
  c.showItem(it); r = c.checkItem(it); assert.strictEqual(r.correct, r.total, id + ' shown'); if (it.lines.length === 2) assert.strictEqual(r.mark, 5);
  // each line has six feet with the right syllable counts, and the data are consistent
  it.lines.forEach(function (ls) {
    const ln = ls.ln, sp = c.spans(ln); assert.strictEqual(sp.length, 6, id + ' feet');
    const sizes = sp.map(function (f) { return f.to - f.from + 1; });
    if (ln.metre === 'hex') { assert(sizes.slice(0, 5).every(function (x) { return x === 2 || x === 3; }) && sizes[5] === 2, id + ' hex sizes ' + sizes); assert.strictEqual(ln.syl.length, sizes.reduce(function (a, b) { return a + b; }, 0)); }
    else { assert(sizes[0] >= 2 && sizes[1] >= 2 && sizes[2] === 1 && sizes[3] === 3 && sizes[4] === 3 && sizes[5] === 1, id + ' pent sizes ' + sizes); }
    ln.syl.forEach(function (s) { assert(s.why && s.why.length > 10 && (s.w === 'L' || s.w === 'S' || s.w === 'x'), id + ' reason'); });
    ln.seq.forEach(function (q) { assert(q[0] === 's' ? ln.syl[q[1]] : ln.el[q[1]], id + ' seq'); });
    // wrong turns: flip one mark in turn, a break away, a break added
    ln.syl.forEach(function (s, k) {
      const t = c.newItem(id); c.showItem(t); const l2 = t.lines[it.lines.indexOf(ls)];
      if (k < ln.syl.length - 1) {
        c.setMark(l2, k, s.w === 'L' ? 'S' : 'L'); const rr = c.checkItem(t); assert.strictEqual(rr.correct, rr.total - 1, id + ' flip ' + k);
        const f = rr.lines[it.lines.indexOf(ls)].feet.filter(function (f) { return !f.ok; })[0]; const msg = c.footMessage(l2, f); assert(msg.length > 20 && /marked|mark/.test(msg), id + ' message'); n++;
        c.setMark(l2, k, null); const r3 = c.checkItem(t); assert.strictEqual(r3.correct, r3.total - 1, id + ' unmarked ' + k);
        if (l2.breaks[k]) { c.toggleBreak(l2, k); const r4 = c.checkItem(t); assert(r4.correct < r4.total, id + ' break removed'); } else { c.toggleBreak(l2, k); const r5 = c.checkItem(t); assert(r5.correct < r5.total, id + ' break added'); }
      } else { c.setMark(l2, k, 'S'); assert.strictEqual(c.checkItem(t).correct, 6 * t.lines.length, id + ' last syllable either'); c.setMark(l2, k, null); assert(c.checkItem(t).correct < 6 * t.lines.length, id + ' last unmarked'); }
    });
  });
  // hints: from a clear item, they finish the whole scansion, and then say so
  const h = c.newItem(id); let guard = 0, last;
  do { last = c.hint(h); guard++; } while (!/Nothing left/.test(last.msg) && guard < 200);
  assert(guard < 200 && c.checkItem(h).correct === h.lines.length * 6, id + ' hints finish it');
  assert(h.hints === guard - 1, id + ' hint count'); c.clearItem(h); assert.strictEqual(c.checkItem(h).correct, 0); assert.strictEqual(h.hints, 0);
  // the first hint is the last syllable, then the one before it (hexameter)
  const h2 = c.newItem(id); const first = c.hint(h2); assert.strictEqual(first.k, h2.lines[0].ln.syl.length - 1, id + ' first hint');
});
assert.strictEqual(c.parseOpts({ 'data-set': 'pent' }).set, 'pent');
assert.strictEqual(c.parseOpts({ set: 'HEX2 ' }).set, 'hex2');
const bad = c.parseOpts({ 'data-set': 'nonsense', 'data-start': 'x' }); assert(bad.set === 'hex1' && bad.bad.length === 1 && bad.start === 0);
assert.strictEqual(c.parseOpts({ 'data-start': '3', 'data-set': 'met' }).start, 2);
assert.strictEqual(c.parseOpts({ 'data-start': '99', 'data-set': 'met' }).start, 0);
assert.strictEqual(c.parseOpts(null).set, 'hex1'); assert.strictEqual(c.parseOpts(undefined).ids.length, c.DATA.sets.hex1.length);
['hex1', 'hex2', 'pent', 'met'].forEach(function (k) { assert(c.DATA.sets[k].length >= 6 && c.DATA.sets[k].length <= 12, k); });
console.log('ok: ' + Object.keys(c.DATA.items).length + ' items, ' + n + ' wrong turns checked');

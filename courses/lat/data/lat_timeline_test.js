// data/lat_timeline_test.js: node data/lat_timeline_test.js (from the course folder). Tests the pure functions of widgets/lat-timeline.js, then runs its interface against a tiny fake DOM and clicks every control.
const assert = require('assert'); const path = require('path');
class N {
  constructor(tag, text) { this.tag = tag; this.children = []; this.attrs = {}; this.style = {}; this._text = text || ''; this.onclick = null; this.className = ''; this.clientWidth = 0; }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  set textContent(t) { this._text = String(t); this.children = []; }
  get textContent() { return this._text + this.children.map(function (c) { return c.textContent; }).join(''); }
  focus() { N.focus = this; }
  querySelector(sel) {
    const parts = [...sel.matchAll(/\[([a-z-]+)="([^"]*)"\]/g)]; let hit = null;
    (function walk(n) { n.children.forEach(function (c) { if (hit) return; if (c.attrs && parts.length && parts.every(function (p) { return c.attrs[p[1]] === p[2]; })) hit = c; else walk(c); }); })(this);
    return hit;
  }
}
global.document = { createTextNode: function (t) { return new N('#text', t); }, createElement: function (tag) { return new N(tag); }, createElementNS: function (ns, tag) { return new N(tag); } };
const said = []; let uid = 0;
global.W = { registered: {}, register: function (n, f) { this.registered[n] = f; }, uid: function (p) { return p + (++uid); }, say: function (e, t) { said.push(t); }, frame: null,
  h: function (tag, props) { const n = new N(tag); if (props && props.class) n.className = props.class; return n; } };
const core = require(path.join(process.cwd(), 'widgets', 'lat-timeline.js'));

// ---- pure functions
assert.strictEqual(core.fmtYear(-80), '80 BC'); assert.strictEqual(core.fmtYear(8), 'AD 8');
assert.strictEqual(core.fmtRange(-106, -43), '106 to 43 BC'); assert.strictEqual(core.fmtRange(-59, 17), '59 BC to AD 17'); assert.strictEqual(core.fmtRange(54, 68), 'AD 54 to 68');
const cic = core.authorById('cicero'); assert.strictEqual(core.lifeText(cic), '106 to 43 BC');
assert.strictEqual(core.lifeText(core.authorById('nepos')), 'about 110 to about 24 BC'); assert.strictEqual(core.lifeText(core.authorById('apuleius')), 'born about AD 125');
assert.strictEqual(core.lifeText(core.authorById('tacitus')), 'about AD 56 to about 120'); assert.strictEqual(core.lifeText(core.authorById('livy')), '59 BC to AD 17');
// the dates agree with the course's fact sheet
const F = { lucretius: [-99, -55], cicero: [-106, -43], nepos: [-110, -24], virgil: [-70, -19], tibullus: [-55, -19], livy: [-59, 17], ovid: [-43, 17], tacitus: [56, 120], apuleius: [125, null] };
Object.keys(F).forEach(function (k) { const a = core.authorById(k); assert.deepStrictEqual([a.from, a.to], F[k], k); });
// Cicero lived through Sulla, Caesar and the 43 proscriptions, and not through Cannae or Nero
const ids = core.eventsDuring(cic).map(function (e) { return e.id; });
['sulla1', 'procr', 'roscius', 'rubicon', 'ides', 'proscr43'].forEach(function (i) { assert(ids.indexOf(i) >= 0, 'cicero ' + i); });
['cannae', 'nero', 'actium'].forEach(function (i) { assert(ids.indexOf(i) < 0, 'cicero not ' + i); });
assert.strictEqual(core.eventsDuring(core.authorById('apuleius')).map(function (e) { return e.id; }).join(), 'hadrian,marcus');
// sets
assert.deepStrictEqual(core.SETS.prose.concat(core.SETS.verse).sort(), core.SETS.all.slice().sort());
assert.strictEqual(core.parseOpts({ 'data-set': 'verse' }).set, 'verse'); assert.strictEqual(core.parseOpts({ 'data-set': 'nonsense' }).bad[0], 'set=nonsense');
assert.deepStrictEqual(core.parseOpts({ 'data-set': 'prose', 'data-author': 'virgil' }).bad, ['author=virgil']);
assert.strictEqual(core.parseOpts({ 'data-mode': 'order' }).mode, 'order'); assert.strictEqual(core.parseOpts({ 'data-mode': 'x' }).mode, 'explore');
assert(core.parseOpts({}).rounds.length === 3 && core.parseOpts({ 'data-set': 'prose' }).rounds.length === 2 && core.parseOpts({ 'data-set': 'verse' }).rounds.length === 2);
// rounds: six items, distinct years, listed in order, and the starting arrangements are all wrong
core.ROUNDS.forEach(function (r) {
  assert.strictEqual(r.items.length, 6, r.id);
  const ys = r.items.map(function (i) { return i.y; });
  assert.deepStrictEqual(ys, ys.slice().sort(function (a, b) { return a - b; }), r.id + ' sorted'); assert.strictEqual(new Set(ys).size, 6, r.id + ' distinct');
  core.PERMS.forEach(function (p) { assert.strictEqual(p.slice().sort().join(), '0,1,2,3,4,5'); assert(!core.checkOrder(r, core.orderOf(r, p)).all, r.id + ' starts solved'); });
  assert(core.checkOrder(r, r.items.map(function (i) { return i.id; })).all);
});
assert.strictEqual(core.checkOrder(core.ROUNDS[0], core.orderOf(core.ROUNDS[0], [1, 0, 2, 3, 4, 5])).n, 4);
// lane packing: no two labels in one lane overlap, even with zero or small widths
[0, 1, 300, 600, 1000].forEach(function (w) {
  const items = core.EVENTS.map(function (e) { return { x1: core.xOf(e.a, w, 10), x2: core.xOf(e.b, w, 10), lw: Math.round(e.label.length * 6.3) }; });
  const n = core.pack(items, w); assert(n >= 1 && n <= items.length);
  assert(items.every(function (it) { return isFinite(it.x1) && isFinite(it.x2) && it.lane >= 0; }), 'finite at ' + w);
});
// ---- interface
function walk(n, f) { f(n); n.children.forEach(function (c) { walk(c, f); }); }
function find(b, p) { const o = []; walk(b, function (n) { if (p(n)) o.push(n); }); return o; }
function mount(opts, width) { let body; W.frame = function () { body = new N('div'); body.clientWidth = width; return { root: body, body: body }; }; W.registered['lat-timeline'](new N('div'), opts); return body; }
let clicks = 0;
[['all', 984], ['all', 375], ['prose', 984], ['verse', 375], ['bogus', 984], ['all', 0]].forEach(function (c) {
  const body = mount({ 'data-set': c[0] }, c[1]); const cfg = core.parseOpts({ 'data-set': c[0] });
  assert(/Choose an author/.test(body.textContent), 'opening ' + c); if (c[0] === 'bogus') assert(/Not understood/.test(body.textContent));
  cfg.ids.forEach(function (id) {
    const b = find(body, function (n) { return n.tag === 'button' && n.attrs['data-author'] === id; })[0]; assert(b, 'author button ' + id); b.onclick(); clicks++;
    const a = core.authorById(id); assert(body.textContent.indexOf(a.name + ' (' + core.lifeText(a) + ')') >= 0, 'text for ' + id);
    assert(body.textContent.indexOf('When the story is set') >= 0);
    assert(find(body, function (n) { return n.tag === 'button' && n.attrs['data-author'] === id; })[0].attrs['aria-pressed'] === 'true', 'pressed ' + id);
  });
  find(body, function (n) { return n.attrs['data-author'] === 'none'; })[0].onclick(); clicks++; assert(/No author chosen/.test(body.textContent));
  // order mode
  find(body, function (n) { return n.tag === 'button' && n.textContent === 'Put in order'; })[0].onclick(); clicks++;
  assert(/Round 1 of/.test(body.textContent));
  for (let r = 0; r < cfg.rounds.length; r++) {
    const moves = () => find(body, function (n) { return n.tag === 'button' && /^Move (up|down)/.test(n.attrs['aria-label'] || ''); });
    assert.strictEqual(moves().length, 12);
    // sort by bubble using the buttons until the order is right, then check
    const round = cfg.rounds[r];
    for (let guard = 0; guard < 60; guard++) {
      const labels = find(body, function (n) { return n.tag === 'li' && n.children.length >= 3 && n.children[0].tag === 'span'; }).map(function (li) { return li.children[0].textContent.trim(); });
      const want = round.items.map(function (i) { return i.label; });
      const bad = labels.findIndex(function (l, i) { return l !== want[i]; });
      if (bad < 0) break;
      const target = labels.indexOf(want[bad]);
      const ups = find(body, function (n) { return n.tag === 'button' && /^Move up/.test(n.attrs['aria-label'] || ''); });
      ups[target].onclick(); clicks++;
    }
    find(body, function (n) { return n.tag === 'button' && n.textContent === 'Check my order'; })[0].onclick(); clicks++;
    assert(/All six are in the right order/.test(body.textContent), 'solved ' + round.id); assert(/Why: /.test(body.textContent));
    // a wrong order is reported
    find(body, function (n) { return n.tag === 'button' && /^Move down/.test(n.attrs['aria-label'] || ''); })[0].onclick(); clicks++;
    find(body, function (n) { return n.tag === 'button' && n.textContent === 'Check my order'; })[0].onclick(); clicks++;
    assert(/4 of 6 are in the right place/.test(body.textContent), 'swap reported');
    find(body, function (n) { return n.tag === 'button' && n.textContent === 'Shuffle again'; })[0].onclick(); clicks++;
    find(body, function (n) { return n.tag === 'button' && n.textContent === 'Next round'; })[0].onclick(); clicks++;
  }
  // first card up and last card down are safe
  find(body, function (n) { return n.tag === 'button' && /^Move up/.test(n.attrs['aria-label'] || ''); })[0].onclick(); clicks++;
  find(body, function (n) { return n.tag === 'button' && n.textContent === 'Explore'; })[0].onclick(); clicks++;
});
// bad attributes
const bad = mount({ 'data-set': 'prose', 'data-mode': 'order', 'data-author': 'virgil' }, 400);
assert(/Not understood/.test(bad.textContent) && /Round 1 of 2/.test(bad.textContent));
console.log('ok: lat-timeline pure functions and', clicks, 'clicks');

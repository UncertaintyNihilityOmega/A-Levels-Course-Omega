// data/lat_point_dom_test.js: node data/lat_point_dom_test.js (from the course folder) runs the widget's logic and interface code against a tiny fake DOM and clicks every control
const assert = require('assert'); const path = require('path');
class N {
  constructor(tag, text) { this.tag = tag; this.children = []; this.attrs = {}; this.style = {}; this._text = text || ''; this.onclick = null; this.className = ''; }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  set textContent(t) { this._text = String(t); this.children = []; }
  get textContent() { return this._text + this.children.map(function (c) { return c.textContent; }).join(''); }
  focus() { N.focus = this; }
  querySelector(sel) {
    const parts = [...sel.matchAll(/\[([a-z-]+)="([^"]*)"\]/g)]; let hit = null;
    (function walk(n) { n.children.forEach(function (c) { if (hit) return; if (c.attrs && parts.every(function (p) { return c.attrs[p[1]] === p[2]; })) hit = c; else walk(c); }); })(this);
    return hit;
  }
}
global.document = { createTextNode: function (t) { const n = new N('#text', t); return n; }, createElement: function (tag) { return new N(tag); } };
const said = []; let uid = 0;
global.W = { registered: {}, register: function (n, f) { this.registered[n] = f; }, uid: function (p) { return p + (++uid); }, say: function (e, t) { said.push(t); }, frame: null };
const core = require(path.join(process.cwd(), 'widgets', 'lat-point.js'));
function walk(n, f) { f(n); n.children.forEach(function (c) { walk(c, f); }); }
function find(b, p) { const o = []; walk(b, function (n) { if (p(n)) o.push(n); }); return o; }
function mount(opts) { let body; W.frame = function () { body = new N('div'); return { root: body, body: body }; }; W.registered['lat-point'](new N('div'), opts); return body; }
const btns = (b, f) => find(b, n => n.tag === 'button' && f(n));
const D = core.DATA;
// 1. data: every set has 4-5 passages, every passage two good quotations and one poor, every step three options of strengths 0, 1, 2
for (const s of ['start', 'prose', 'verse']) {
  assert(D.sets[s].length >= 4 && D.sets[s].length <= 5, s);
  D.sets[s].forEach(function (it) {
    assert.strictEqual(it.quotes.length, 3); assert.strictEqual(it.quotes.filter(q => q.ok).length, 2); assert(it.q && it.intro && it.tr && it.la.length >= 2);
    it.quotes.forEach(q => { if (q.ok) ['name', 'effect', 'link'].forEach(k => assert.deepStrictEqual(q[k].map(o => o.s).sort(), [0, 1, 2])); else assert(q.note); });
  });
}
// 2. the rating
assert.strictEqual(core.rate(null, 2, 2).key, 'open');
assert.strictEqual(core.rate(2, 0, 2).key, 'wrong'); assert.strictEqual(core.rate(0, 2, 2).key, 'badname'); assert.strictEqual(core.rate(2, 1, 2).key, 'generic');
assert.strictEqual(core.rate(2, 2, 0).key, 'offlink'); assert.strictEqual(core.rate(2, 2, 1).key, 'weaklink'); assert.strictEqual(core.rate(1, 2, 2).key, 'vaguename'); assert.strictEqual(core.rate(2, 2, 2).key, 'strong');
let combos = 0; for (let n = 0; n < 3; n++) for (let e = 0; e < 3; e++) for (let l = 0; l < 3; l++) { assert(core.rate(n, e, l).words.length > 20); combos++; }
// 3. attributes
assert.strictEqual(core.parseOpts({}).set, 'start'); assert.strictEqual(core.parseOpts({ 'data-set': 'Verse' }).set, 'verse'); assert.strictEqual(core.parseOpts({ 'data-set': 'prose', 'data-start': '3' }).start, 2);
assert.deepStrictEqual(core.parseOpts({ 'data-set': 'zzz', 'data-start': '99' }).bad, ['set=zzz', 'start=99']); assert.strictEqual(core.parseOpts({ 'data-start': '-1' }).start, 0);
// 4. the interface: for every passage, a poor quote, then each good quote with the weakest and the strongest choices
let clicks = 0;
for (const set of ['start', 'prose', 'verse', 'bogus', undefined]) {
  const o = set ? { 'data-set': set } : {}; const cfg = core.parseOpts(o); const body = mount(o);
  assert(/Passage 1 of/.test(body.textContent), 'first screen'); if (set === 'bogus') assert(/Not understood/.test(body.textContent));
  cfg.items.forEach(function (it, k) {
    assert(body.textContent.indexOf(it.la[0].slice(0, 14)) >= 0 && body.textContent.indexOf(it.q) >= 0, 'passage shown ' + it.id);
    const qb = () => btns(body, n => n.attrs['aria-pressed'] !== undefined && n.children.length === 2 && n.children[0].tag === 'em');
    assert.strictEqual(qb().length, 3);
    // a poor quotation: a note, no steps
    const poor = it.quotes.findIndex(q => !q.ok); qb()[poor].onclick(); clicks++;
    assert(/Not the best phrase to quote/.test(body.textContent) && !/Step 2/.test(body.textContent), 'poor quotation ' + it.id); assert(/Not the best phrase/.test(said.pop()));
    it.quotes.forEach(function (q, qi) {
      if (!q.ok) return;
      qb()[qi].onclick(); clicks++;
      assert(/A good phrase to quote/.test(body.textContent) && /Step 2/.test(body.textContent) && /Step 4/.test(body.textContent), 'steps ' + it.id);
      assert.strictEqual(qb()[qi].attrs['aria-pressed'], 'true');
      const opt = (step, j) => btns(body, n => n.attrs['aria-pressed'] !== undefined && n.children.length > 0 && n.children[0].tag !== 'em' || false).filter(n => true);
      // option buttons are the 9 buttons after the three quotations, in order name, effect, link
      const all = () => btns(body, n => n.attrs['aria-pressed'] !== undefined); const o = () => all().slice(3, 12);
      assert.strictEqual(o().length, 9, 'nine options');
      assert(/\[name the feature\]/.test(body.textContent) && /open|Choose a name/.test(body.textContent), 'gaps shown');
      // weakest: wrong effect, wrong name, off link
      const idx = (key, s) => q[key].findIndex(x => x.s === s); const click = (key, s) => { const base = { name: 0, effect: 3, link: 6 }[key]; o()[base + idx(key, s)].onclick(); clicks++; };
      click('name', 2); click('effect', 0); click('link', 2);
      assert(/Level 1 to 2/.test(body.textContent) && /Wrong\./.test(body.textContent), 'wrong effect ' + it.id);
      click('effect', 1); assert(/Level 2 to 3/.test(body.textContent) && /True but weak\./.test(body.textContent), 'generic ' + it.id);
      click('effect', 2); click('link', 0); assert(/Level 3\: Tie/.test(body.textContent.replace(/\s+/g, ' ')) || /answers a different question/.test(body.textContent), 'off link');
      click('link', 1); assert(/Level 3 to 4/.test(body.textContent));
      click('name', 1); click('link', 2); assert(/Level 4 to 5/.test(body.textContent));
      click('name', 0); assert(/not in this phrase/.test(body.textContent));
      click('name', 2); assert(/A strong point/.test(body.textContent) && /Level 5/.test(body.textContent), 'strong ' + it.id);
      assert(said.pop().indexOf('A strong point') === 0);
      // the paragraph is assembled from the choices
      const plain = core.plain(core.paragraph(q, { name: idx('name', 2), effect: idx('effect', 2), link: idx('link', 2) }));
      assert(plain.indexOf(q.la) === 0 && plain.indexOf(q.tr) > 0 && plain.indexOf(q.effect[idx('effect', 2)].t) > 0);
      // strong version: shown, then hidden; and switching the quotation clears the choices
      btns(body, n => n.attrs['data-role'] === 'strong')[0].onclick(); clicks++; assert(/A strong version, with the five steps/.test(body.textContent) && /Hide the strong version/.test(body.textContent));
      assert(N.focus.attrs['data-role'] === 'strong', 'focus stays on the strong-version button');
      btns(body, n => n.attrs['data-role'] === 'strong')[0].onclick(); clicks++; assert(!/A strong version/.test(body.textContent));
    });
    // start again clears; next passage moves on and wraps
    btns(body, n => n.textContent === 'Start this passage again')[0].onclick(); clicks++; assert(!/Step 2/.test(body.textContent));
    btns(body, n => n.textContent === 'Next passage')[0].onclick(); clicks++;
    if (k < cfg.items.length - 1) assert(new RegExp('Passage ' + (k + 2) + ' of').test(body.textContent), 'next'); else assert(/Passage 1 of/.test(body.textContent), 'wraps round');
  });
  btns(body, n => n.textContent === 'Previous passage')[0].onclick(); assert(new RegExp('Passage ' + cfg.items.length + ' of').test(body.textContent));
}
console.log('lat-point logic and interface ok:', combos, 'rating combinations,', clicks, 'clicks');

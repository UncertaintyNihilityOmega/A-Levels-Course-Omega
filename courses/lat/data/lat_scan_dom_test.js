// data/lat_scan_dom_test.js: node data/lat_scan_dom_test.js (from the course folder) runs the widget's interface code against a tiny fake DOM and uses every control
const assert = require('assert'); const path = require('path');
class N {
  constructor(tag, text) { this.tag = tag; this.children = []; this.attrs = {}; this.style = {}; this._text = text || ''; this.onclick = null; this.onkeydown = null; this.disabled = false; }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  set textContent(t) { this._text = String(t); this.children = []; }
  get textContent() { return this._text + this.children.map(function (c) { return c.textContent; }).join(''); }
  get firstChild() { return this.children[0]; }
  focus() { N.focus = this; }
  querySelector(sel) {
    const m = sel.match(/^\[([a-z-]+)(?:="([^"]*)")?\]$/); let hit = null;
    (function walk(n) { if (hit) return; n.children.forEach(function (c) { if (hit) return; if (c.attrs && m[1] in c.attrs && (m[2] === undefined || c.attrs[m[1]] === m[2])) hit = c; else walk(c); }); })(this);
    return hit;
  }
}
global.document = { createTextNode: function (t) { return new N('#text', t); } };
const said = [];
global.W = { registered: {}, register: function (n, f) { this.registered[n] = f; }, h: function (tag) { return new N(tag); }, frame: function () { const b = new N('div'); return { root: b, body: b }; }, uid: function (p) { return p + '-1'; }, say: function (el, t) { said.push(t); } };
require(path.join(process.cwd(), 'widgets', 'lat-scan.js'));
const core = require(path.join(process.cwd(), 'widgets', 'lat-scan.js'));
function walk(n, f) { f(n); n.children.forEach(function (c) { walk(c, f); }); }
function find(b, p) { const o = []; walk(b, function (n) { if (p(n)) o.push(n); }); return o; }
function mount(opts) { let body; W.frame = function () { body = new N('div'); return { root: body, body: body }; }; W.registered['lat-scan'](new N('div'), opts); return body; }
function byText(b, t) { return find(b, function (n) { return n.tag === 'button' && n._text === t; })[0]; }
let clicks = 0;
['hex1', 'hex2', 'pent', 'met', 'all', 'bogus', undefined].forEach(function (set) {
  const o = set ? { 'data-set': set } : {}; const cfg = core.parseOpts(o); const body = mount(o);
  assert(/Item 1 of/.test(body.textContent), 'first screen');
  if (set === 'bogus') assert(/Not understood/.test(body.textContent), 'bad attribute shown');
  cfg.ids.forEach(function (id, k) {
    const it = core.DATA.items[id];
    assert(body.textContent.indexOf(it.ref) >= 0, 'item shown ' + id);
    const sylBtns = function () { return find(body, function (n) { return n.tag === 'button' && 'data-syl' in n.attrs; }); };
    const total = it.lines.reduce(function (a, l) { return a + core.DATA.lines[l].syl.length; }, 0);
    assert.strictEqual(sylBtns().length, total, 'one button per syllable ' + id);
    assert(sylBtns().filter(function (b) { return b.attrs.tabindex === '0'; }).length === it.lines.length, 'one tab stop per line');
    // click cycles: ? - ˘ × ?
    const b0 = sylBtns()[0]; const seq = ['?'];
    for (let i = 0; i < 4; i++) { sylBtns()[0].onclick(); clicks++; seq.push(sylBtns()[0]._text); }
    assert.deepStrictEqual(seq, ['?', '–', '˘', '×', '?'], 'cycle ' + id);
    // keyboard: L sets long and moves nothing; arrows move the tab stop; B toggles a break
    sylBtns()[0].onkeydown({ key: 'l', preventDefault: function () {} }); assert.strictEqual(sylBtns()[0]._text, '–');
    sylBtns()[0].onkeydown({ key: 'ArrowRight', preventDefault: function () {} }); assert.strictEqual(sylBtns()[1].attrs.tabindex, '0'); assert(N.focus === sylBtns()[1], 'focus follows');
    sylBtns()[1].onkeydown({ key: 'b', preventDefault: function () {} });
    const gaps = find(body, function (n) { return n.tag === 'button' && 'data-gap' in n.attrs; }); assert.strictEqual(gaps[1].attrs['aria-pressed'], 'true', 'break set by key'); assert.strictEqual(gaps[1]._text, '|');
    gaps[1].onclick(); assert.strictEqual(find(body, function (n) { return n.tag === 'button' && 'data-gap' in n.attrs; })[1].attrs['aria-pressed'], 'false', 'break toggled by click');
    sylBtns()[0].onkeydown({ key: 'Delete', preventDefault: function () {} }); assert.strictEqual(sylBtns()[0]._text, '?');
    // check on a nearly empty line, then hint, show, check again
    byText(body, 'Check').onclick(); assert(/Feet right: 0 of /.test(body.textContent), 'check text ' + id); assert(/not yet/.test(body.textContent));
    byText(body, 'Hint').onclick(); assert(/Hint: /.test(body.textContent) || said.length, 'hint'); assert(/Hints used: 1/.test(body.textContent));
    byText(body, 'Show the scansion').onclick(); assert(/Our translation: /.test(body.textContent), 'translation after show');
    byText(body, 'Check').onclick(); const tot = it.lines.length * 6; assert(new RegExp('Feet right: ' + tot + ' of ' + tot).test(body.textContent), 'all right after show ' + id);
    if (it.lines.length === 2) assert(/Mark by the OCR scheme[^:]*: 5 out of 5/.test(body.textContent), 'mark 5');
    byText(body, 'Clear').onclick(); assert(/No hints used/.test(body.textContent)); clicks++;
    const next = byText(body, 'Next item');
    if (k < cfg.ids.length - 1) { next.onclick(); assert(new RegExp('Item ' + (k + 2) + ' of').test(body.textContent), 'next'); byText(body, 'Previous item').onclick(); assert(new RegExp('Item ' + (k + 1) + ' of').test(body.textContent), 'previous'); next.onclick(); next.disabled || 0; }
    else assert(next.disabled, 'next disabled at the end');
  });
});
// data-start opens at the item asked for
const b2 = mount({ 'data-set': 'pent', 'data-start': '3' }); assert(/Item 3 of 11/.test(b2.textContent));
console.log('ok: ' + clicks + ' clicks, every set, bad attribute shown');

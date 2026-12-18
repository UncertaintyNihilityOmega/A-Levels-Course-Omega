// data/lat_clause_dom_test.js: node data/lat_clause_dom_test.js (from the course folder) runs the widget's interface code against a tiny fake DOM and clicks every control
const assert = require('assert'); const path = require('path');
class N {
  constructor(tag, text) { this.tag = tag; this.children = []; this.attrs = {}; this.style = {}; this._text = text || ''; this.onclick = null; this.disabled = false; this.focused = false; }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  set textContent(t) { this._text = String(t); this.children = []; }
  get textContent() { return this._text + this.children.map(function (c) { return c.textContent; }).join(''); }
  get firstChild() { return this.children[0]; }
  focus() { this.focused = true; N.focus = this; }
  querySelector(sel) {
    const m = sel.match(/^\[([a-z-]+)(?:="([^"]*)")?\]$/); let hit = null;
    (function walk(n) { if (hit) return; n.children.forEach(function (c) { if (hit) return; if (c.attrs && m[1] in c.attrs && (m[2] === undefined || c.attrs[m[1]] === m[2])) hit = c; else walk(c); }); })(this);
    return hit;
  }
}
global.document = { createTextNode: function (t) { return new N('#text', t); } };
const said = [];
global.W = { registered: {}, register: function (n, f) { this.registered[n] = f; }, h: function (tag) { return new N(tag); }, frame: function () { const b = new N('div'); return { root: b, body: b }; }, uid: function (p) { return p + '-1'; }, say: function (el, t) { said.push(t); } };
require(path.join(process.cwd(), 'widgets', 'lat-clause.js'));
const core = require(path.join(process.cwd(), 'widgets', 'lat-clause.js'));
function walk(n, f) { f(n); n.children.forEach(function (c) { walk(c, f); }); }
function find(b, p) { const o = []; walk(b, function (n) { if (p(n)) o.push(n); }); return o; }
function mount(opts) { let body; W.frame = function () { body = new N('div'); return { root: body, body: body }; }; W.registered['lat-clause'](new N('div'), opts); return body; }
let clicks = 0;
['ut', 'cum', 'indirect', 'time', 'si', 'all', 'bogus', undefined].forEach(function (set) {
  const o = set ? { 'data-set': set } : {}; const cfg = core.parseOpts(o); const body = mount(o);
  assert(/Sentence 1 of/.test(body.textContent), 'first screen');
  cfg.ids.forEach(function (id, k) {
    const s = core.DATA.sentences[id];
    assert(body.textContent.indexOf(s.la.slice(0, 10)) >= 0, 'sentence shown ' + id);
    s.path.forEach(function (right, step) {
      const opts = find(body, function (n) { return n.tag === 'button' && 'data-opt' in n.attrs; });
      assert(opts.length >= 2, 'options at ' + id);
      const wrong = opts.filter(function (b) { return b.attrs['data-opt'] !== right; })[0]; wrong.onclick(); clicks++;
      assert(/Not this one\./.test(body.textContent), 'wrong turn explained ' + id); assert(N.focus && N.focus.attrs['data-opt'] === wrong.attrs['data-opt'], 'focus stays on the wrong button');
      const again = find(body, function (n) { return n.tag === 'button' && n.attrs['data-opt'] === right; })[0]; again.onclick(); clicks++;
      assert(!/Not this one\./.test(body.textContent), 'feedback cleared');
    });
    assert(/Clause: /.test(body.textContent) && /Natural English: /.test(body.textContent), 'result ' + id);
    // back, then again to the end
    const bBack = find(body, function (n) { return n.tag === 'button' && n._text === 'Back one step'; })[0]; assert(!bBack.disabled); bBack.onclick(); clicks++;
    assert(!/Clause: /.test(body.textContent), 'back leaves the result');
    const last = find(body, function (n) { return n.tag === 'button' && n.attrs['data-opt'] === s.path[s.path.length - 1]; })[0]; last.onclick(); clicks++;
    find(body, function (n) { return n.tag === 'button' && n._text === 'Start this sentence again'; })[0].onclick(); clicks++;
    assert(find(body, function (n) { return n._text === 'Back one step' && n.disabled; }).length === 1, 'back disabled at the start');
    find(body, function (n) { return n.tag === 'button' && n._text === 'Next sentence'; })[0].onclick(); clicks++;
  });
  assert(/Sentence 1 of/.test(body.textContent), 'wraps round to the first sentence');
  find(body, function (n) { return n.tag === 'button' && n._text === 'Previous sentence'; })[0].onclick(); clicks++;
});
const bad = mount({ 'data-set': 'nonsense' }); assert(/Not understood in the data attributes: set=nonsense/.test(bad.textContent));
console.log('ok: ' + clicks + ' clicks, every set, bad attribute shown');

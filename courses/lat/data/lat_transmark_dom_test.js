// data/lat_transmark_dom_test.js: node data/lat_transmark_dom_test.js (from the course folder) runs the widget's interface code against a tiny fake DOM and clicks every control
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
global.document = { createTextNode: function (t) { return new N('#text', t); }, createElement: function (tag) { return new N(tag); } };
const said = []; let uid = 0;
global.W = { registered: {}, register: function (n, f) { this.registered[n] = f; }, uid: function (p) { return p + (++uid); }, say: function (e, t) { said.push(t); }, frame: null };
const core = require(path.join(process.cwd(), 'widgets', 'lat-transmark.js'));
function walk(n, f) { f(n); n.children.forEach(function (c) { walk(c, f); }); }
function find(b, p) { const o = []; walk(b, function (n) { if (p(n)) o.push(n); }); return o; }
function mount(opts) { let body; W.frame = function () { body = new N('div'); return { root: body, body: body }; }; W.registered['lat-transmark'](new N('div'), opts); return body; }
const btns = (b, f) => find(b, n => n.tag === 'button' && f(n));
let clicks = 0;
for (const set of ['horatius', 'cannae', 'icarus', 'bogus', undefined]) {
  const o = set ? { 'data-set': set } : {}; const cfg = core.parseOpts(o); const body = mount(o);
  assert(/Exercise 1 of/.test(body.textContent), 'first screen'); if (set === 'bogus') assert(/Not understood/.test(body.textContent));
  cfg.items.forEach(function (it, k) {
    assert(body.textContent.indexOf(it.la.split('\n')[0].slice(0, 12)) >= 0, 'Latin shown ' + it.id);
    // show with nothing done
    btns(body, n => n.attrs['data-role'] === 'show')[0].onclick(); clicks++;
    assert(/The mark scheme: /.test(body.textContent) && /You did not choose a mark/.test(body.textContent), 'result without answers ' + it.id);
    // tap the word of every error, then say slight/major, then the mark
    const tokList = () => btns(body, n => 'aria-pressed' in n.attrs && !n.attrs['data-kind'] && !/^Mark /.test(n.attrs['aria-label'] || '')).slice(0, it.tokens.length);
    const toks = () => btns(body, n => /^(true|false)$/.test(n.attrs['aria-pressed'] || '') && n.attrs.type === 'button' && !n.attrs['data-kind'] && !/^Mark /.test(n.attrs['aria-label'] || '') && n.textContent.length > 0).filter(n => it.tokens.includes(n.textContent));
    assert(toks().length >= it.tokens.length - 2, 'token buttons ' + it.id);
    it.errors.forEach(function (e) { e.spans.forEach(function (s) { for (let i = s[0]; i <= s[1]; i++) { const b = tokList()[i]; assert.strictEqual(b.textContent, it.tokens[i]); b.onclick(); clicks++; assert.strictEqual(b.attrs['aria-pressed'], 'true'); } }); });
    assert(!/The mark scheme: /.test(body.textContent), 'a tap hides the old result');
    core.runsOf(it.tokens.map((w, i) => it.errors.some(e => e.spans.some(s => i >= s[0] && i <= s[1])))).forEach(function (r) {
      const hit = it.errors.find(e => e.spans.some(s => !(r.b < s[0] || r.a > s[1])));
      const kb = btns(body, n => n.attrs['data-key'] === core.runKey(r) && n.attrs['data-kind'] === hit.kind)[0]; assert(kb, 'kind button ' + core.runKey(r)); kb.onclick(); clicks++;
      assert(N.focus === find(body, n => n.attrs && n.attrs['data-key'] === core.runKey(r) && n.attrs['data-kind'] === hit.kind)[0], 'focus returns to the kind button');
    });
    btns(body, n => n.attrs['aria-label'] === 'Mark ' + it.mark + ' out of 5')[0].onclick(); clicks++;
    assert.strictEqual(btns(body, n => n.attrs['aria-label'] === 'Mark ' + it.mark + ' out of 5')[0].attrs['aria-pressed'], 'true');
    btns(body, n => n.attrs['data-role'] === 'show')[0].onclick(); clicks++;
    const t = body.textContent;
    assert(new RegExp('Your mark: ' + it.mark + '/5\\. Our mark: ' + it.mark + '/5\\. Your mark matches ours').test(t), 'marks compared ' + it.id);
    assert(t.indexOf('You found ' + it.errors.length + ' of ' + it.errors.length) >= 0, 'all found ' + it.id); assert(t.indexOf('A corrected version') >= 0 && t.indexOf(it.fix) >= 0);
    assert(said.pop().indexOf('Mark scheme shown') === 0);
    // next exercise
    btns(body, n => n.textContent === 'Next exercise')[0].onclick(); clicks++;
    if (k < cfg.items.length - 1) assert(new RegExp('Exercise ' + (k + 2) + ' of').test(body.textContent), 'next');
    else assert(/Exercise 1 of/.test(body.textContent), 'wraps round');
  });
  // previous wraps to the last, clear works
  btns(body, n => n.textContent === 'Previous exercise')[0].onclick(); assert(new RegExp('Exercise ' + cfg.items.length + ' of').test(body.textContent));
  btns(body, n => n.textContent === 'Clear my answers')[0].onclick(); clicks += 2; assert(!/The mark scheme/.test(body.textContent));
}
console.log('lat-transmark interface ok:', clicks, 'clicks');

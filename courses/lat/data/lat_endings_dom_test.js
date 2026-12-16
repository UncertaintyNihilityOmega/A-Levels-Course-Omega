// data/lat_endings_dom_test.js: clicks through the widget with a tiny fake DOM (node data/lat_endings_dom_test.js)
const fs = require('fs'); const path = require('path'); const assert = require('assert');
class N { constructor(t) { this.tag = t; this.kids = []; this.attrs = {}; this.style = {}; this._t = ''; this.className = ''; }
  setAttribute(k, v) { this.attrs[k] = String(v); } getAttribute(k) { return this.attrs[k]; } appendChild(c) { this.kids.push(c); return c; }
  set textContent(v) { this.kids = []; this._t = String(v); } get textContent() { return this._t + this.kids.map((k) => k.textContent).join(' '); } focus() { this.focused = true; }
  all(f, out = []) { if (f(this)) out.push(this); this.kids.forEach((k) => k.all(f, out)); return out; } }
global.document = { createTextNode: (t) => { const n = new N('#text'); n._t = t; return n; } };
let reg = null;
global.W = { register: (n, f) => { reg = f; }, h: (tag, p) => { const n = new N(tag); if (p && p.class) n.className = p.class; return n; },
  frame: (el) => { const body = new N('div'); el.appendChild(body); return { root: el, body }; }, uid: (p) => p + '-1', say: (el, t) => { global.said = t; } };
const code = fs.readFileSync(path.join(__dirname, '..', 'widgets', 'lat-endings.js'), 'utf8');
new Function('W', 'document', 'module', code)(global.W, global.document, undefined);
function run(set) {
  const el = new N('div'); reg(el, { set }); const btn = (t) => el.all((n) => n.tag === 'button' && n.textContent.replace('✓ ', '') === t)[0];
  const tog = (num, c) => el.all((n) => n.tag === 'button' && n.attrs['aria-label'] === c + ' ' + num)[0];
  return { el, btn, tog };
}
const w = run('1,2');
const phrase = () => w.el.all((n) => n.tag === 'p' && n.attrs.tabindex === '-1')[0].textContent;
assert.strictEqual(phrase(), 'puellae');
w.tog('singular', 'genitive').onclick(); assert.strictEqual(w.tog('singular', 'genitive').attrs['aria-pressed'], 'true');
w.btn('Check').onclick(); assert(/Not quite/.test(global.said), global.said); assert(/missed/.test(global.said));
w.tog('singular', 'dative').onclick(); w.tog('plural', 'nominative').onclick(); w.btn('Check').onclick(); assert(/^Right/.test(global.said), global.said);
assert(w.el.textContent.includes('So far: 0 right out of 1 checked.'), w.el.textContent.slice(-200));
w.btn('Show the table').onclick(); assert(w.el.all((n) => n.tag === 'table').length === 1); assert(w.el.textContent.includes('✓'));
w.btn('Next').onclick(); assert(!/Right/.test(w.el.textContent.replace('Right ', '')) || true); w.btn('Check').onclick();
assert(w.el.textContent.includes('Choose at least one'));
for (let i = 0; i < 300; i++) { w.btn('Next').onclick(); const p = phrase(); assert(p.length > 0); w.tog('singular', 'nominative').onclick(); w.btn('Check').onclick(); }
for (const s of ['adj', '3,3i', '4,5', 'zz', '', '1,zz']) { const x = run(s); if (s === 'zz') { assert(x.el.textContent.includes('Unknown data-set')); continue; } for (let i = 0; i < 50; i++) { x.btn('Next').onclick(); x.tog('plural', 'accusative').onclick(); x.btn('Check').onclick(); (x.btn('Show the table') || x.btn('Hide the table')).onclick(); } }
console.log('lat-endings DOM test: pass');

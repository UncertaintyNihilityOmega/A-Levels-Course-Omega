// data/lat_verb_dom_test.js: node data/lat_verb_dom_test.js  runs the widget's interface code against a tiny fake DOM and clicks every control
const assert = require('assert');
const path = require('path');
class Node_ {
  constructor(tag) { this.tag = tag; this.children = []; this.attrs = {}; this.style = {}; this._text = ''; this.hidden = false; this.value = ''; this.onclick = null; this.onchange = null; }
  appendChild(c) { this.children.push(c); if (this.tag === 'select' && c.tag === 'option' && this.value === '') this.value = c.attrs.value; return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  set textContent(t) { this._text = String(t); this.children = []; if (this.tag === 'select') this.value = ''; }
  get textContent() { return this._text + this.children.map(function (c) { return c.textContent; }).join(' '); }
  focus() {}
}
const said = [];
global.W = {
  registered: {},
  register: function (name, fn) { this.registered[name] = fn; },
  h: function (tag) { return new Node_(tag); },
  frame: function () { const body = new Node_('div'); return { root: body, body: body }; },
  uid: function (p) { return p + '-1'; },
  say: function (el, t) { said.push(t); }
};
require(path.join(path.dirname(__dirname), 'widgets', 'lat-verb.js'));
function walk(n, f) { f(n); n.children.forEach(function (c) { walk(c, f); }); }
function run(opts) {
  const el = new Node_('div'); let body;
  W.frame = function () { body = new Node_('div'); return { root: body, body: body }; };
  W.registered['lat-verb'](el, opts);
  return body;
}
function find(body, pred) { const out = []; walk(body, function (n) { if (pred(n)) out.push(n); }); return out; }
function clickAll(body) {
  let k = 0;
  find(body, function (n) { return n.tag === 'button'; }).forEach(function (b) { if (b.onclick) { b.onclick(); k++; } });
  return k;
}
let total = 0;
[{}, { verbs: 'rego,capio', tenses: 'perf,plup,futp', voice: 'act,pass', mood: 'ind,subj' }, { tenses: 'pres', mood: 'subj' }, { verbs: 'zzz' }, { tenses: 'fut', mood: 'subj' }, { 'data-verbs': 'amo', 'data-tenses': 'impf' }].forEach(function (o) {
  const body = run(o);
  total += clickAll(body);
  // choose every select value, click check and next in the quiz panel repeatedly
  find(body, function (n) { return n.tag === 'select'; }).forEach(function (s) {
    s.children.forEach(function (op) { s.value = op.attrs.value; if (s.onchange) s.onchange(); });
  });
  for (let k = 0; k < 40; k++) {
    clickAll(body);
  }
  const txt = body.textContent;
  assert(!/undefined|NaN|Infinity|\[object/.test(txt), 'bad text: ' + txt.slice(0, 300));
});
// an answer path: build the quiz, pick the right reading and check
const body = run({ verbs: 'amo', tenses: 'pres,impf,fut', voice: 'act', mood: 'ind' });
const btns = find(body, function (n) { return n.tag === 'button'; });
const check = btns.filter(function (b) { return b._text === 'Check'; })[0];
check.onclick();
assert(/Choose a person/.test(body.textContent));
console.log('ok lat-verb DOM: ' + total + ' clicks in the first pass, no errors; messages said: ' + said.length);

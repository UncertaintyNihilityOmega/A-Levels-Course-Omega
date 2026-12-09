// UI-logic test for widgets/ita-verbs.js with a tiny fake DOM: Enter checks, Enter again moves on, wrong tries do not score,
// Show answer does not score, the round ends with a score, bad attributes never throw.
// Run: node data/ita-verbs-ui-test.js   (from the course folder)
'use strict';
function node(tag, props, kids) {
  const n = { tag, props: props || {}, kids: [], hidden: false, disabled: false, value: '', textContent: '', handlers: {}, focused: false };
  Object.keys(n.props).forEach(function (k) { if (k === 'onclick') n.onclick = n.props[k]; if (k === 'text') n.textContent = n.props[k]; });
  (kids || []).forEach(function (k) { if (k) n.kids.push(k); });
  n.appendChild = function (c) { n.kids.push(c); return c; };
  n.addEventListener = function (t, f) { n.handlers[t] = f; };
  n.focus = function () { n.focused = true; };
  n.setAttribute = function () {};
  Object.defineProperty(n, 'text', { get: function () { return n.textContent + n.kids.map(function (k) { return k.text; }).join(''); } });
  return n;
}
let init = null;
global.W = {
  register: function (name, f) { init = f; },
  h: function (tag, props) { return node(tag, props, Array.prototype.slice.call(arguments, 2)); },
  frame: function () { return { root: node('div'), body: node('div') }; },
  stat: function () { const el = node('div'); return { el: el, set: function (v) { el.textContent = v; } }; },
  uid: function (p) { return p + '1'; },
  rng: function (seed) { let s = seed >>> 0 || 1; const r = function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; return r; }
};
global.document = { createTextNode: function (t) { const n = node('#text'); n.textContent = t; return n; } };
const E = require('../widgets/ita-verbs.js');
let n = 0; const errors = [];
function eq(label, got, want) { n++; if (got !== want) errors.push(label + ': got ' + JSON.stringify(got) + ', want ' + JSON.stringify(want)); }

function find(root, pred, out) {
  out = out || [];
  if (pred(root)) out.push(root);
  root.kids.forEach(function (k) { find(k, pred, out); });
  return out;
}
function build(opts) {
  const el = node('div');
  init(el, opts);
  // the frame body is the node the widget appended to: recover it from W.frame by re-creating through a spy
  return el;
}
// spy on the frame body
let lastBody = null;
const origFrame = W.frame;
W.frame = function () { const f = origFrame.apply(null, arguments); lastBody = f.body; return f; };

function mount(opts) {
  init(node('div'), opts);
  const b = lastBody;
  const input = find(b, function (x) { return x.tag === 'input'; })[0];
  const btn = function (t) { return find(b, function (x) { return x.tag === 'button' && x.props.text === t; })[0]; };
  const fb = find(b, function (x) { return x.props['aria-live'] === 'polite' && x.tag === 'div'; })[0];
  const prompt = find(b, function (x) { return x.tag === 'div' && x.props.style && x.props.style.fontSize === '1.15em'; })[0];
  const score = b.kids[0].kids[1];
  return { b: b, input: input, btn: btn, fb: fb, prompt: prompt, score: score, enter: function () { input.handlers.keydown({ key: 'Enter', preventDefault: function () {} }); } };
}

// 1. a round of 3 reflexive questions in the present: right, wrong then right, show answer
let m = mount({ tense: 'presente', verbs: 'reflexive', count: '3' });
eq('first prompt shows a question', /·/.test(m.prompt.textContent), true);
function answerOf(prompt) {
  const parts = prompt.split(' · ');
  const who = parts[0];
  const p = { 'io': 0, 'tu': 1, 'lui / lei': 2, 'noi': 3, 'voi': 4, 'loro': 5 }[who];
  return E.form(parts[1], 'presente', p).main;
}
m.input.value = answerOf(m.prompt.textContent); m.enter();
eq('right answer shows a tick word', /^✓ Right/.test(m.fb.kids[m.fb.kids.length - 1].textContent), true);
eq('score after one right', m.score.textContent, '1 / 3');
m.enter();   // Enter again = next
eq('second question has a new prompt and empty box', m.input.value, '');
m.input.value = 'sbagliato'; m.enter();
eq('wrong shows a cross word', /^✗ Not quite/.test(m.fb.kids[m.fb.kids.length - 1].textContent), true);
m.input.value = answerOf(m.prompt.textContent); m.enter();
eq('right after a wrong try is not counted', m.score.textContent, '1 / 3');
m.enter();
m.btn('Show answer').onclick();
eq('show answer reveals and does not score', /not counted/.test(m.fb.kids[m.fb.kids.length - 1].textContent) && m.score.textContent === '1 / 3', true);
m.enter();
eq('round ends', /Round finished: 1 out of 3/.test(m.prompt.textContent), true);
eq('check and show answer are disabled, new round is shown', m.btn('Check').disabled && m.btn('Show answer').disabled && !m.btn('New round').hidden, true);
m.btn('New round').onclick();
eq('new round starts at 0', m.score.textContent, '0 / 3');

// 2. accent: "almost", not scored, can be retried
m = mount({ tense: 'presente', verbs: 'essere', count: '2' });
const parts = m.prompt.textContent.split(' · ');
const pi = { 'io': 0, 'tu': 1, 'lui / lei': 2, 'noi': 3, 'voi': 4, 'loro': 5 }[parts[0]];
const ans = E.form('essere', 'presente', pi).main;
m.input.value = ans.normalize('NFD').replace(/[̀-ͯ]/g, '') === ans ? ans + 'x' : ans.normalize('NFD').replace(/[̀-ͯ]/g, '');
m.enter();
eq('accent slip is almost (or wrong when no accent exists)', /^(~ Almost|✗ Not quite)/.test(m.fb.kids[m.fb.kids.length - 1].textContent), true);

// 3. passato with essere: wrong gender gets a pointed message
m = mount({ tense: 'passato', verbs: 'andare', count: '4' });
for (let i = 0; i < 4; i++) {
  const pr = m.prompt.textContent.split(' · ');
  const gender = /\(f\.\)|^lei/.test(pr[0]) ? 'f' : 'm';
  const who = pr[0].replace(/ \([fm]\.\)/, '');
  const p = { 'io': 0, 'tu': 1, 'lui': 2, 'lei': 2, 'noi': 3, 'voi': 4, 'loro': 5 }[who];
  const other = E.form('andare', 'passato', p, gender === 'f' ? 'm' : 'f').main;
  m.input.value = other; m.enter();
  eq('wrong gender message', /participle ending/.test(m.fb.kids[m.fb.kids.length - 1].textContent), true);
  m.input.value = E.form('andare', 'passato', p, gender).main; m.enter();
  m.enter();
}
eq('four questions then the end', /Round finished/.test(m.prompt.textContent), true);

// 4. agree mode
m = mount({ mode: 'agree', count: '2' });
m.input.value = 'zzz'; m.enter();
eq('agree: wrong answer', /^✗/.test(m.fb.kids[m.fb.kids.length - 1].textContent), true);
m.btn('Show answer').onclick();
eq('agree: answer shown', /^Answer: /.test(m.fb.kids[m.fb.kids.length - 1].textContent), true);

// 5. bad attributes do not throw, empty sets give a friendly message
['', 'abc', '-5', '0', '1e9'].forEach(function (c) {
  try { mount({ tense: 'qqq', verbs: 'volere,potere', count: c, mode: 'weird' }); eq('bad attrs ok ' + c, true, true); } catch (e) { errors.push('threw for count ' + c + ': ' + e.message); }
});
m = mount({ tense: 'imperativo', verbs: 'volere,potere', count: '5' });
eq('no questions message', /No questions/.test(m.prompt.textContent), true);
try { m.btn('Check').onclick(); m.enter(); m.btn('Next').onclick(); m.btn('Show answer').onclick(); eq('buttons survive an empty round', true, true); } catch (e) { errors.push('empty round threw: ' + e.message); }

if (errors.length) { console.log(errors.length + ' of ' + n + ' UI checks FAILED'); errors.forEach(function (e) { console.log('  ' + e); }); process.exit(1); }
console.log('ok: ' + n + ' UI checks');

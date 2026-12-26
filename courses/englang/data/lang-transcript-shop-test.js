// data/lang-transcript-shop-test.js: press every control of lang-transcript with the set "shop" on a fake DOM.
// Run from the course folder: node data/lang-transcript-shop-test.js
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert');
const { El, reg } = require('./lang-fakedom.js');
global.W.say = () => {};
const match = (e, sel) => {
  let m;
  if ((m = /^\.([\w-]+)$/.exec(sel))) return (e.attrs.class || '').split(' ').includes(m[1]);
  if ((m = /^\[([\w-]+)="([^"]+)"\]$/.exec(sel))) return e.attrs[m[1]] === m[2];
  return e.tag === sel;
};
El.prototype.querySelectorAll = function (sel) { return this.find(e => e !== this && match(e, sel)); };
El.prototype.querySelector = function (sel) { return this.querySelectorAll(sel)[0] || null; };
El.prototype.getBoundingClientRect = () => ({ left: 0 });   // the fake page has no layout
const widgets = path.join(__dirname, '..', 'widgets');
eval(fs.readFileSync(path.join(widgets, 'lang-transcript.js'), 'utf8'));
eval(fs.readFileSync(path.join(widgets, 'lang-transcript-shop.js'), 'utf8'));

const set = window.LangTranscript.shop;
assert.equal(set.lines.length, 44);
const root = new El('div');
reg['lang-transcript'](root, { set: 'shop' });
const symbols = () => root.find(e => e.tag === 'button' && (e.attrs.class || '').includes('lt-sym'));
const panel = () => root.find(e => (e.attrs.class || '') === 'lt-panel')[0];

// every symbol button opens an explanation with a note written for that line, and closes again
const keys = symbols().map(b => b.attrs['data-key']);
let generic = [];
for (const k of keys) {
  symbols().find(b => b.attrs['data-key'] === k).click();
  const text = panel().textContent;
  if (text.includes('Read the lines around it')) generic.push(k);
  symbols().find(b => b.attrs['data-key'] === k).click();
}
assert.deepStrictEqual(generic, [], 'symbols without a note (line-token): ' + generic.join(', '));
// no note is left over: each note kind has a symbol of that kind in its line
const kinds = { '(': 'pause', '//': 'overlap', '↗': 'up', '°': 'quiet' };
set.lines.forEach((l, i) => Object.keys(l.notes).forEach(k => {
  const here = symbols().filter(b => b.attrs['data-key'].split('-')[0] === String(i + 1) && b.attrs['data-kind'] === k).length;
  assert(here > 0, 'line ' + (i + 1) + ' has a note for ' + k + ' but no such symbol');
  if (Array.isArray(l.notes[k])) assert.equal(l.notes[k].length, here, 'line ' + (i + 1) + ' ' + k);
}));

// layers: this transcript has no phonemic symbols, so no Sounds switch is offered
assert.equal(root.find(e => e.tag === 'button' && /Sounds/.test(e.textContent)).length, 0);
for (const name of ['Pauses', 'Overlap', 'Stress and pitch', 'Actions']) {
  const before = symbols().length;
  const b = root.find(e => e.tag === 'button' && e.textContent === '✓ ' + name)[0];
  b.click();
  assert.equal(b.attrs['aria-pressed'], 'false');
  assert(symbols().length < before, name);
  b.click();
  assert.equal(symbols().length, before);
}

// questions: a wrong line, then the right one, to the end and Start again
const pick = n => root.find(e => e.tag === 'button' && (e.attrs['aria-label'] || '') === 'Choose line ' + n)[0];
const button = t => root.find(e => e.tag === 'button' && e.textContent === t)[0];
set.questions.forEach((q, i) => {
  assert(root.textContent.includes('Question ' + (i + 1) + ' of 5'));
  const right = [].concat(q.answer);
  const hinted = Number(Object.keys(q.hints)[0]);
  assert(!right.includes(hinted));
  pick(hinted).click();
  assert(root.textContent.includes('✕ Not line ' + hinted + '. ' + q.hints[hinted]));
  right.forEach(n => { pick(n).click(); assert(root.textContent.includes('✓ Yes, line ' + n + '.')); });
  button(i < 4 ? 'Next question' : 'Start again').click();
});
assert(root.textContent.includes('Question 1 of 5'));
console.log('ok: lang-transcript shop, ' + keys.length + ' symbols, 5 questions');

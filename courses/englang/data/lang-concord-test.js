// data/lang-concord-test.js: press every control of lang-concord on a fake DOM; counts and collocates against an
// independent count (split on spaces, strip punctuation). Run from the course folder: node data/lang-concord-test.js
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert');
const { El, reg } = require('./lang-fakedom.js');
eval(fs.readFileSync(path.join(__dirname, '..', 'widgets', 'lang-concord.js'), 'utf8'));
const T = window.LangConcordTest;

const bare = t => t.toLowerCase().replace(/’/g, "'").replace(/^[^a-z]+|[^a-z]+$/g, '');
const mine = {};
for (const k of Object.keys(T.CORPORA)) mine[k] = T.CORPORA[k].split('\n\n').map(d => d.split(/\s+/).map(bare).filter(Boolean));
const total = k => mine[k].reduce((n, d) => n + d.length, 0);
function myCount(k, w) { return mine[k].reduce((n, d) => n + d.filter(x => x === w).length, 0); }
function myColl(k, w, drop) {
  const c = {};
  for (const d of mine[k]) d.forEach((x, i) => {
    if (x !== w) return;
    d.slice(Math.max(0, i - 4), i).concat(d.slice(i + 1, i + 5)).forEach(y => { if (y !== w && !(drop && T.STOP.has(y))) c[y] = (c[y] || 0) + 1; });
  });
  return Object.entries(c).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 5);
}
const words = ['shall', 'pray', 'post', 'smart', 'very', 'today', 'to-day', 'will', 'the', 'you', 'letter', 'free', "don't", 'fetch', 'zzz'];
for (const k of Object.keys(T.CORPORA)) {
  assert.equal(T.size(k), total(k), 'size ' + k + ' ' + T.size(k) + ' ' + total(k));
  assert(total(k) >= 1350 && total(k) <= 1900, k + ' ' + total(k));
  for (const w of words) {
    assert.equal(T.hits(k, w).length, myCount(k, w), k + ' count ' + w);
    for (const drop of [true, false]) assert.deepEqual(T.collocates(k, w, 4, drop, 5), myColl(k, w, drop), k + ' collocates ' + w + ' ' + drop);
    T.hits(k, w).forEach(h => { const c = T.context(h, 7); assert.equal(bare(c.node), w); assert((c.left + c.node + c.right).length > 0); });
  }
}
assert(total('letters') + total('adverts') >= 2800, 'about 3,000 words');
assert.equal(T.clean('').error, 'Type a word first.');
assert(T.clean('   ').error && T.clean('two words').error && T.clean('?!').error && T.clean('12').error && T.clean('<b>').error);
assert.equal(T.clean(' Shall ').word, 'shall');
assert.equal(T.clean("'phone").word, 'phone');

let root;
const tag = (t, cls) => root.find(e => e.tag === t && (!cls || (e.attrs.class || '').includes(cls)));
const btn = label => root.find(e => e.tag === 'button' && e.textContent === label)[0];
const text = () => root.textContent;
const input = () => tag('input').find(e => e.attrs.type !== 'checkbox');
const box = () => tag('input').find(e => e.attrs.type === 'checkbox');
const lineCount = () => tag('strong').length;
const summary = (k, w) => '“' + w + '” occurs ' + myCount(k, w) + (myCount(k, w) === 1 ? ' time' : ' times');
const neighbours = (k, w, drop) => myColl(k, w, drop).map(c => c[0] + ' (' + c[1] + ')').join(', ');

for (const corpus of ['letters', 'adverts']) {
  root = new El('div'); reg['lang-concord'](root, { corpus });
  assert(text().includes('written for this course'));
  assert(text().includes(summary(corpus, 'shall')), 'default word ' + corpus);
  assert(text().includes((myCount(corpus, 'shall') / total(corpus) * 1000).toFixed(1) + ' per 1,000'));
  for (const w of ['shall', 'pray', 'post', 'smart', 'very', 'today', 'to-day']) {
    btn(w).click();
    assert(text().includes(summary(corpus, w)), 'pick ' + w);
    assert.equal(lineCount(), Math.min(12, myCount(corpus, w)), 'lines ' + w);
    assert.equal(input().value, w);
    if (myCount(corpus, w)) assert(text().includes('left out): ' + (neighbours(corpus, w, true) || 'none')), 'neighbours ' + w + ' ' + text());
    else assert(text().includes('It is not in this collection'));
  }
  // typed words, Enter key, not found, empty, symbols
  const type = v => { input().value = v; btn('Search').click(); };
  type('  Very '); assert(text().includes(summary(corpus, 'very')));
  input().value = 'you'; input().listeners.keydown({ key: 'Enter' }); assert(text().includes(summary(corpus, 'you')));
  assert(text().includes('The first 12 of ' + myCount(corpus, 'you') + ' lines') && lineCount() === 12);
  type('zebra'); assert(text().includes(summary(corpus, 'zebra')) && text().includes('not in this collection') && lineCount() === 0);
  type(''); assert(text().includes('Type a word first.') && lineCount() === 0);
  type('!!!'); assert(text().includes('using letters only'));
  type('two words'); assert(text().includes('using letters only'));
  // the stop-word box, on and off
  type('very');
  box().checked = false; box().onchange();
  assert(text().includes('within four words: ' + neighbours(corpus, 'very', false) + '.'), 'stop words shown');
  box().checked = true; box().onchange();
  assert(text().includes('left out): ' + neighbours(corpus, 'very', true)));
  // compare the two
  const c = btn('Compare the two');
  c.click();
  for (const k of ['letters', 'adverts']) assert(text().includes(': ' + myCount(k, 'very') + ' times in ' + total(k) + ' words, ' + (myCount(k, 'very') / total(k) * 1000).toFixed(1) + ' per 1,000.'), 'compare ' + k);
  assert.equal(c.getAttribute('aria-pressed'), 'true');
  type('zebra'); assert(text().includes(': 0 times in'));
  type(''); assert(!text().includes('times in ' + total('letters')));
  type('shall');
  c.click(); assert.equal(c.textContent, 'Compare the two'); assert(!text().includes('times in ' + total('adverts') + ' words,'));
  // switch collection with the tabs
  const other = corpus === 'letters' ? 'adverts' : 'letters';
  tag('button', 'w-tab')[other === 'adverts' ? 1 : 0].click();
  assert(text().includes(summary(other, 'shall')), 'tab switch');
}
root = new El('div'); reg['lang-concord'](root, {}); assert(text().includes(summary('letters', 'shall')));
root = new El('div'); reg['lang-concord'](root, { corpus: 'x' }); assert(text().includes('no collection called "x"'));
const top = k => ['shall', 'pray', 'post', 'smart', 'very', 'today', 'to-day'].map(w => w + ' ' + myCount(k, w)).join(', ');
console.log('ok lang-concord: letters ' + total('letters') + ' words (' + top('letters') + '); adverts ' + total('adverts') + ' words (' + top('adverts') + ')');

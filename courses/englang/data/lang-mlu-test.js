// data/lang-mlu-test.js: press every control of lang-mlu on a fake DOM and check the arithmetic against an independent
// count made from the answers written out below. Run from the course folder: node data/lang-mlu-test.js
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert');
const { El, reg } = require('./lang-fakedom.js');
eval(fs.readFileSync(path.join(__dirname, '..', 'widgets', 'lang-mlu.js'), 'utf8'));
El.prototype.querySelector = function (sel) {
  const k = /data-key="([^"]+)"/.exec(sel)[1];
  return this.find(e => e.attrs['data-key'] === k)[0] || null;
};

// the right cuts, written by hand: | is a morpheme cut, (x) is not counted
const ANSWERS = [
  ['more bubble|s', 'doggie jump|ing', '(my) my teddy', 'daddy|s hat', '(um) shoe|s'],
  ['i go|ed there', 'she|s rid|ing it', 'i do|nt want it', 'we saw duck|s', '(um) (he) he jump|ed']
];
const morphemes = a => a.split(' ').filter(w => w[0] !== '(').reduce((n, w) => n + w.split('|').length, 0);
const TOTAL = ANSWERS.map(a => a.reduce((n, u) => n + morphemes(u), 0));
assert.deepStrictEqual(TOTAL, [13, 21]);
const MLU = TOTAL.map((t, i) => (t / ANSWERS[i].length).toFixed(2));
assert.deepStrictEqual(MLU, ['2.60', '4.20']);

const set = window.LangMlu.ana;
set.ages.forEach((a, i) => a.utts.forEach((u, j) => {
  const words = ANSWERS[i][j].split(' ');
  assert.equal(u.length, words.length, ANSWERS[i][j]);
  u.forEach((w, k) => {
    const out = words[k][0] === '(';
    const plain = words[k].replace(/[()|]/g, '');
    assert.equal(w[0], plain);
    assert.equal(!!w[4], out, plain);
    const cuts = [];
    let at = 0;
    words[k].replace(/[()]/g, '').split('|').slice(0, -1).forEach(p => { at += p.length; cuts.push(at); });
    assert.deepStrictEqual(w[2], cuts, plain);
    cuts.forEach(c => assert(w[1].includes(c), 'right cut is offered: ' + plain));
  });
}));
// every utterance offers at least one wrong cut
set.ages.forEach(a => a.utts.forEach(u => assert(u.some(w => w[1].some(p => !w[2].includes(p))), 'a trap in ' + u.map(w => w[0]).join(' '))));

const root = new El('div');
reg['lang-mlu'](root, { set: 'ana' });
const all = f => root.find(f);
const buttons = () => all(e => e.tag === 'button');
const btn = text => { const b = buttons().filter(e => e.textContent === text); assert(b.length >= 1, 'button ' + text); return b[0]; };
const has = s => assert(root.textContent.includes(s), 'missing text: ' + s + '\n' + root.textContent);
const hasNot = s => assert(!root.textContent.includes(s), 'unexpected text: ' + s);
const byKey = k => { const b = all(e => e.tag === 'button' && e.attrs['data-key'] === k); assert.equal(b.length, 1, k); return b[0]; };
const current = (i, j) => has('Utterance ' + (j + 1) + ' of 5 at age ' + set.ages[i].age);

function press(i, j, mode) {
  // mode: 'right', 'missing' (nothing done), 'wrong' (every offered cut, nothing left out)
  const u = set.ages[i].utts[j];
  u.forEach((w, k) => {
    w[1].forEach(p => {
      const want = mode === 'right' ? w[2].includes(p) : mode === 'wrong';
      const b = byKey('c' + k + '-' + p);
      if ((b.attrs['aria-pressed'] === 'true') !== want) b.click();
    });
    const want = mode === 'right' && !!w[4];
    const o = byKey('o' + k);
    if ((o.attrs['aria-pressed'] === 'true') !== want) o.click();
  });
}
const expected = (i, j, mode) => {
  const u = set.ages[i].utts[j];
  if (mode === 'right') return morphemes(ANSWERS[i][j]);
  return u.reduce((n, w) => n + 1 + (mode === 'wrong' ? w[1].length : 0), 0);
};

for (const mode of ['missing', 'wrong', 'right']) {
  btn('Start again').click();
  has('nothing checked yet');
  let running = [0, 0];
  for (let i = 0; i < 2; i++) for (let j = 0; j < 5; j++) {
    current(i, j);
    press(i, j, mode);
    const n = expected(i, j, mode);
    has('Your count for this utterance: ' + n + ' morpheme');
    btn('Check').click();
    running[i] += n;
    if (n === morphemes(ANSWERS[i][j]) && mode === 'right') has('✓ Correct: ' + n + ' morpheme');
    else { has('✕ Not yet. You counted ' + n + '; by the rules this utterance has ' + morphemes(ANSWERS[i][j])); hasNot('✓ Correct:'); }
    has('your MLU ' + (running[i] / (j + 1)).toFixed(2));
    has('(' + (j + 1) + ' of 5 checked)');
    // Next, including from the last utterance of each age
    btn(j < 4 ? 'Next utterance' : i === 0 ? 'Next: age 3;6' : 'Back to age 2;4').click();
    hasNot('Not yet'); hasNot('✓ Correct');
  }
  current(0, 0);
  has('All checked. Between 2;4 and 3;6 your MLU changes from ' + (running[0] / 5).toFixed(2) + ' to ' + (running[1] / 5).toFixed(2) + '.');
  if (mode === 'right') {
    assert.deepStrictEqual(running, TOTAL);
    has('Age 2;4: 13 morphemes ÷ 5 utterances = your MLU 2.60; by the rules 2.60');
    has('Age 3;6: 21 morphemes ÷ 5 utterances = your MLU 4.20; by the rules 4.20');
  }
}

// leaving out the second of two identical words is the same answer as leaving out the first
btn('Start again').click();
btn('Next utterance').click(); btn('Next utterance').click();
byKey('o1').click(); btn('Check').click(); has('✓ Correct: 2 morphemes.');
// a change after Check removes the verdict and the utterance from the running total
byKey('o1').click(); hasNot('✓ Correct'); has('nothing checked yet');
// Previous from the first utterance goes to the last of the other age; the age tabs work
btn('Start again').click();
btn('Previous').click(); current(1, 4);
btn('Age 2;4').click(); current(0, 0);
btn('Age 3;6').click(); current(1, 0);
assert.equal(btn('Age 3;6').attrs['aria-pressed'], 'true');

// bad and unknown sets do not throw
for (const s of ['nope', 'constructor', '__proto__']) {
  const r = new El('div');
  reg['lang-mlu'](r, { set: s });
  assert(r.textContent.includes('no usable set'), s);
}
console.log('ok: lang-mlu, MLU ' + MLU.join(' and '));

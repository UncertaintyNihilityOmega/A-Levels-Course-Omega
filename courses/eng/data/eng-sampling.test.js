// data/eng-sampling.test.js: node test of the models in widgets/eng-sampling.js and widgets/eng-counter.js
const assert = require('assert');
const path = require('path');
const file = (n) => path.join(__dirname, '..', 'widgets', n);
const S = require(file('eng-sampling.js'));
const C = require(file('eng-counter.js'));
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);

// ---------- aliases: the chapter's numbers ----------
assert.strictEqual(S.aliasOf(7, 10), 3);
assert.strictEqual(S.aliasOf(3, 10), 3);
assert.strictEqual(S.aliasOf(25, 44.1), 19.1);
assert.strictEqual(S.aliasOf(13, 20), 7);
assert.strictEqual(S.aliasOf(50, 80), 30);
assert.strictEqual(S.aliasOf(9, 12), 3);
assert.strictEqual(S.aliasOf(21, 10), 1);
assert.strictEqual(S.aliasOf(20, 10), 0);
// every alias lies between 0 and fs/2 and gives the same samples
for (let f = 0.5; f <= 140; f += 0.5) for (const fs of [2, 7.5, 10, 33, 100]) {
  assert(S.aliasOf(f, fs) <= fs / 2 + 1e-9);
  const g = S.folded(f, fs);
  for (let n = 0; n < 12; n++) near(Math.sin(2 * Math.PI * f * n / fs), Math.sin(2 * Math.PI * g * n / fs), 1e-7, 'samples ' + f + ' ' + fs);
}
// the wave that comes back passes through every sample
for (const wave of ['sine', 'square', 'speech']) for (const f of [1, 3.5, 7, 20]) for (const fs of [2, 10, 14, 40, 100]) {
  const m = S.model(f, fs, 3, wave);
  for (let n = 0; n < 30; n++) near(m.y(n / fs), m.x(n / fs), 1e-7, wave + ' ' + f + ' ' + fs);
}
let m = S.model(7, 10, 3, 'sine');
assert(m.aliased && m.words === '7 Hz aliased to 3 Hz.', m.words);
assert.strictEqual(m.rate, 30); assert.strictEqual(m.nyq, 5); near(m.step, 0.25, 0, 'step');
assert(!S.model(3, 10, 8, 'sine').aliased);
assert(S.model(5, 10, 3, 'sine').words.includes('lost'));
assert(S.model(3, 14, 3, 'square').aliased, 'square harmonics alias');
// quantisation: codes stay in range and the error is at most half a step inside the range
for (const bits of [1, 3, 8]) for (let x = -1; x <= 1; x += 0.001) {
  const q = S.quantise(x, bits);
  assert(q.code >= 0 && q.code < 2 ** bits);
  assert(Math.abs(q.value - x) <= q.step / 2 + 1e-9);
}

// ---------- counters ----------
const run = (type, n, mod, start, k, inBit, table) => {
  const seq = [start]; let s = start;
  for (let i = 0; i < k; i++) { s = C.tick(type, n, mod, s, inBit, table).next; seq.push(s); }
  return seq;
};
assert.deepStrictEqual(run('ripple', 3, 8, 0, 9), [0, 1, 2, 3, 4, 5, 6, 7, 0, 1]);
assert.deepStrictEqual(C.tick('ripple', 4, 16, 7).path, [6, 4, 0, 8]);
assert.deepStrictEqual(C.tick('ripple', 4, 10, 9).path, [8, 10, 0]);
assert(C.tick('ripple', 4, 10, 9).cleared);
for (let n = 2; n <= 4; n++) for (let mod = 2; mod <= 2 ** n; mod++) {
  const want = Array.from({ length: 2 * mod }, (_, i) => i % mod);
  assert.deepStrictEqual(run('ripple', n, mod, 0, 2 * mod - 1), want, 'ripple mod ' + mod);
  assert.deepStrictEqual(run('sync', n, mod, 0, 2 * mod - 1), want, 'sync mod ' + mod);
}
// shift: the bits 1,0,1,1 read back from Q3 to Q0
let s = 0; for (const b of [1, 0, 1, 1]) s = C.tick('shift', 4, 16, s, b).next;
assert.strictEqual(s.toString(2), '1011');
assert.deepStrictEqual(run('ring', 4, 16, 1, 4), [1, 2, 4, 8, 1]);
assert.deepStrictEqual(C.loops(C.TABLE), [[1, 3, 6, 4]]);
const trap = C.TABLE.slice(); trap[0] = 0;
assert.deepStrictEqual(C.loops(trap), [[0], [1, 3, 6, 4]]);
assert.deepStrictEqual(C.parseTable('1,3,1,6,1,1,4,1'), C.TABLE);
assert.strictEqual(C.parseTable('1,2'), null);
assert.strictEqual(C.parseTable('1,3,1,6,1,1,4,9'), null);
assert.strictEqual(C.parseTable('1,3,1,,1,1,4,1'), null);
console.log('eng-sampling and eng-counter model tests passed');

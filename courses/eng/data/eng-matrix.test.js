// data/eng-matrix.test.js: node test of the totals, ranking and sensitivity search in widgets/eng-matrix.js
const assert = require('assert');
const path = require('path');
const M = require(path.join(__dirname, '..', 'widgets', 'eng-matrix.js'));
const same = (a, b, label) => assert.deepStrictEqual(a, b, label + ': ' + JSON.stringify(a));

// the chapter's desk matrix
const d = M.parse({});
same(d.bad, [], 'defaults are clean');
const W = d.criteria.map((c) => c[1]), S = d.scores;
same(M.totals(W, S), [94, 92, 67], 'totals');
same(M.winners([94, 92, 67]), [0], 'winner');
same(M.rank([5, 9, 9]).map((r) => [r.i, r.place, r.joint]), [[1, 1, true], [2, 1, true], [0, 3, false]], 'joint places');

// low cost: 8 to 7 ties, 6 gives B; easy to adjust: 7 gives B
let r = M.sensitivity(W, S, 0);
same(r.down, [{ w: 7, winners: [0, 1] }, { w: 6, winners: [1] }], 'cost down');
same(r.up, [], 'cost up');
r = M.sensitivity(W, S, 1);
same(r.up, [{ w: 7, winners: [1] }], 'ease up');
assert.strictEqual(M.sensitivityText(r, W, d.options, d.criteria, 1), 'Easy to adjust weight 6 → 7 makes Crank and screw the winner.');
// a criterion on which the two leaders score the same never changes the winner
r = M.sensitivity(W, S, 2);
same([r.up, r.down], [[], []], 'stability');
assert(M.sensitivityText(r, W, d.options, d.criteria, 2).includes('never changes the result: Pin and holes always wins.'));

// the search agrees with brute force on random matrices
let seed = 7;
const rnd = (n) => { seed = (seed * 48271) % 2147483647; return seed % n; };
for (let t = 0; t < 4000; t++) {
  const nc = 1 + rnd(5), no = 2 + rnd(4);
  const w = Array.from({ length: nc }, () => rnd(11)), s = Array.from({ length: no }, () => Array.from({ length: nc }, () => 1 + rnd(5)));
  const k = rnd(nc), res = M.sensitivity(w, s, k), now = M.winners(M.totals(w, s)).join();
  for (const [list, dir] of [[res.up, 1], [res.down, -1]]) {
    let first = null;
    for (let v = w[k] + dir; v >= 0 && v <= 10; v += dir) { const ws = w.slice(); ws[k] = v; const win = M.winners(M.totals(ws, s)); if (win.join() !== now) { first = { w: v, winners: win }; break; } }
    same(list.length ? list[0] : null, first, 'first change');
    if (list.length > 1) { assert.strictEqual(list[1].winners.length, 1); assert(dir * (list[1].w - list[0].w) > 0); }
  }
}

// bad input is replaced and reported
let p = M.parse({ options: 'A', criteria: 'Cost:50,Looks', scores: '9,0; x' });
assert(p.bad.length >= 3, p.bad.join());
assert(p.criteria.every((c) => c[1] >= 0 && c[1] <= 10));
assert(p.scores.every((row) => row.length === p.criteria.length && row.every((x) => x >= 1 && x <= 5)));
p = M.parse({ options: 'X,Y', criteria: 'a:1,b:2', scores: '1,2; 3,4' });
same([p.options, p.scores, p.bad], [['X', 'Y'], [[1, 2], [3, 4]], []], 'good input');
assert.strictEqual(M.sensitivityText(M.sensitivity([0, 0], p.scores, 0), [0, 0], p.options, p.criteria, 0), 'All weights are zero, so nothing can be chosen.');
console.log('eng-matrix: all tests passed');

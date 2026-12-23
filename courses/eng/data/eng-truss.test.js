// data/eng-truss.test.js: tests the solver in widgets/eng-truss.js. Run: node data/eng-truss.test.js
'use strict';
const assert = require('assert');
const path = require('path');
const { solve, PRESETS } = require(path.join(__dirname, '..', 'widgets', 'eng-truss.js'));
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, `${label}: ${got} not ${want}`);
let runs = 0;

// every preset, every loadable joint, several depths: each joint must balance
for (const [key, P] of Object.entries(PRESETS)) {
  assert(P.loadable.includes(P.node) && P.members.includes(P.member), key + ' defaults');
  for (const hf of [0.5, 1, 1.5]) for (const node of P.loadable) for (const load of [0, 20, 50]) {
    const nodes = P.nodes(P.h * hf), r = solve(nodes, P.members, P.supports, { [node]: load });
    assert(r, key + ' solved');
    for (const j of Object.keys(nodes)) {
      let x = 0, y = j === node ? -load : 0;
      if (r.R[j]) { x += r.R[j][0]; y += r.R[j][1]; }
      for (const m of P.members) if (m.includes(j)) {
        const o = nodes[m[0] === j ? m[1] : m[0]], dx = o[0] - nodes[j][0], dy = o[1] - nodes[j][1], L = Math.hypot(dx, dy);
        x += r.F[m] * dx / L; y += r.F[m] * dy / L;
      }
      near(x, 0, 1e-6, `${key} ${j} x`); near(y, 0, 1e-6, `${key} ${j} y`);
    }
    runs++;
  }
}

// hand solution 1: the chapter's footbridge, 12 kN at B, C and D
const w = PRESETS.warren, f = solve(w.nodes(w.h), w.members, w.supports, { B: 12, C: 12, D: 12 });
for (const [m, v] of Object.entries({ AB: 10.4, BC: 24.2, FG: -20.8, GH: -27.7, AF: -20.8, FB: 20.8, BG: -6.93, GC: 6.93 })) near(f.F[m], v, 0.05, m);
near(f.R.A[1], 18, 1e-9, 'RA');

// hand solution 2: the crane jib is the chapter's wall truss upside down, so the same sizes with signs reversed
const c = PRESETS.crane, g = solve(c.nodes(c.h), c.members, c.supports, { C: 10 });
for (const [m, v] of Object.entries({ AB: 26.667, BC: 16.667, DC: -13.333, ED: -13.333, EB: -16.667, BD: 0 })) near(g.F[m], v, 0.001, 'crane ' + m);

// hand solution 3: zero-force members of the chapter's roof truss, 12 kN at the apex
const q = PRESETS.roof, z = solve(q.nodes(q.h), q.members, q.supports, { D: 12 });
for (const m of ['GE', 'IF', 'EH', 'FH', 'HD']) near(z.F[m], 0, 1e-9, 'zero ' + m);
near(z.F.AE, -10, 1e-9, 'AE'); near(z.F.AG, 8, 1e-9, 'AG');

// deeper truss, smaller chord forces
const deep = solve(w.nodes(2 * w.h), w.members, w.supports, { C: 20 }), flat = solve(w.nodes(w.h), w.members, w.supports, { C: 20 });
near(deep.F.BC, flat.F.BC / 2, 1e-9, 'depth');
// mechanisms are reported, not solved
assert.strictEqual(solve({ A: [0, 0], B: [1, 0], C: [1, 1], D: [0, 1] }, ['AB', 'BC', 'CD', 'DA'], { A: 'pin', B: 'roller' }, {}), null);
assert.strictEqual(solve({ A: [0, 0], B: [1, 0], C: [2, 0] }, ['AB', 'BC', 'AC'], { A: 'pin', C: 'roller' }, {}), null);
console.log('ok', runs, 'load cases');

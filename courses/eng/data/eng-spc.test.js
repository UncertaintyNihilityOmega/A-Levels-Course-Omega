// data/eng-spc.test.js: node test of the model and of every button of widgets/eng-spc.js
const assert = require('assert');
const path = require('path');
const file = path.join(__dirname, '..', 'widgets', 'eng-spc.js');
const S = require(file);
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);

// ---------- normal tail areas against known values ----------
near(S.Phi(0), 0.5, 1e-7, 'Phi 0');
near(S.Phi(1), 0.8413447461, 2e-7, 'Phi 1');
near(S.Phi(2), 0.9772498681, 2e-7, 'Phi 2');
near(S.Phi(-3), 0.001349898, 2e-9, 'Phi -3');
near(S.Phi(-4), 3.1671e-5, 1e-9, 'Phi -4');
// the chapter's shaft: 2.29% off centre, 0.43% centred, Cp 0.952, Cpk 0.667
let o = S.outside(25.006, 0.007, 24.98, 25.02);
near(o.above, 0.022750132, 1e-7, 'above'); near(o.below, 0.000101889, 1e-8, 'below');
o = S.outside(25, 0.007, 24.98, 25.02);
near(100 * (o.below + o.above), 0.4275, 0.001, 'centred');
near(S.cp(0.007, 24.98, 25.02), 0.952381, 1e-5, 'cp');
near(S.cpk(25.006, 0.007, 24.98, 25.02), 0.666667, 1e-5, 'cpk');
near(S.cpk(25, 0.007, 24.98, 25.02), 0.952381, 1e-5, 'cpk centred');

// ---------- control limits ----------
let lim = S.limits(25, 0.007, 4);
near(lim.ucl, 25.0105, 1e-9, 'ucl'); near(lim.lcl, 24.9895, 1e-9, 'lcl'); near(lim.cl, 25, 0, 'cl');

// ---------- signals on the chapter's 15 means ----------
const means = [25.0025, 24.9970, 25.0010, 24.9955, 25.0120, 24.9985, 25.0020, 24.9980, 25.0015, 25.0030, 25.0025, 25.0050, 25.0045, 25.0070, 25.0085];
let g = S.signals(means, lim);
assert.deepStrictEqual(g.map((x, i) => (x.out ? i + 1 : 0)).filter(Boolean), [5]);
assert.deepStrictEqual(g.map((x, i) => (x.run ? i + 1 : 0)).filter(Boolean), [15]);
assert(g.every((x) => !x.trend));
g = S.signals([1, 2, 3, 4, 5, 6, 7, 8].map((k) => 24.99 + k * 0.001), lim);
assert(g[6].trend === 'rising' && !g[5].trend, 'trend starts at the 7th point');
g = S.signals([8, 7, 6, 5, 4, 3, 2].map((k) => 24.99 + k * 0.001), lim);
assert(g[6].trend === 'falling');
g = S.signals([24.999, 24.998, 24.999, 24.998, 24.999, 24.998, 24.999], lim);
assert(g[6].run === 'below' && !g[5].run);
assert(S.signals([25, 25, 25, 25, 25, 25, 25, 25], lim).every((x) => !x.run && !x.trend && !x.out), 'on the line is no run');

// after an adjustment (index 6 here) runs and trends count from one again
g = S.signals([1, 2, 3, 4, 5, 6, 7, 8].map((k) => 25 + k * 0.001), lim, [6]);
assert(!g[6].run && !g[7].run && !g[6].trend && !g[7].trend, 'an adjustment restarts the run');
g = S.signals([1, 2, 3, 4, 5, 6, 7, 8, 9].map((k) => 25 + k * 0.001), lim, [2]);
assert(!g[7].run && g[8].run === 'above' && g[8].trend === 'rising', 'seven after the adjustment signal again');

// ---------- settings and bad attributes ----------
let s = S.settings({ mean: '25.000', sigma: '0.007', lsl: '24.980', usl: '25.020', n: '4' });
assert(s.bad.length === 0 && s.n === 4 && s.usl === 25.02);
assert.strictEqual(S.settings({}).bad.length, 0);
for (const bad of [{ sigma: '0' }, { sigma: '-1' }, { sigma: 'abc' }, { n: '0' }, { n: '2.5' }, { n: '1000' }, { mean: 'Infinity' },
  { lsl: '30', usl: '20' }, { lsl: 'x', usl: 'y' }, { lsl: '26', usl: '27' }]) {
  s = S.settings(bad);
  assert(s.bad.length > 0, JSON.stringify(bad));
  assert(s.sigma > 0 && s.n >= 1 && s.usl > s.lsl && s.mean > s.lsl && s.mean < s.usl, JSON.stringify(bad));
}

// ---------- the machine ----------
const rng = () => { let a = 7; const r = () => ((a = (a * 48271) % 2147483647) / 2147483647); r.normal = (mu, sd) => mu + sd * Math.sqrt(-2 * Math.log(r())) * Math.cos(2 * Math.PI * r()); return r; };
s = S.settings({});
let m = S.machine(s, rng());
for (let i = 0; i < 400; i++) m.sample();
const avg = m.xs.reduce((a, b) => a + b, 0) / m.xs.length;
near(avg, 25, 0.0006, 'stable mean');
near(Math.sqrt(m.xs.reduce((a, b) => a + (b - avg) ** 2, 0) / m.xs.length), 0.0035, 0.0006, 'sd of means is sigma / 2');
m.jump(); near(m.mu, 25 + 1.5 * 0.007, 1e-12, 'jump');
m.adjust(); near(m.mu, 25, 0, 'adjust');
m.wear = true; for (let i = 0; i < 10; i++) m.sample(); near(m.mu, 25 + 10 * 0.1 * 0.007, 1e-12, 'wear');
for (let i = 0; i < 1000; i++) m.sample();
assert(m.mu <= 25 + 6 * 0.007 + 1e-12 && m.xs.length === 500 && m.first === 911, 'wear stops and the list is capped');
m.adjust(); assert(!m.wear); m.clear(); assert(m.xs.length === 0 && m.first === 1);
// wear: the chart signals before many parts are out of tolerance
m = S.machine(s, rng()); m.wear = true;
let at = 0;
while (!at) { m.sample(); const q = S.signals(m.xs, S.limits(25, 0.007, 4)).pop(); if (q.out || q.run || q.trend) at = m.xs.length; }
const early = S.outside(m.mu, 0.007, 24.98, 25.02);
assert(at < 15 && early.above + early.below < 0.1, 'early warning at sample ' + at);

// ---------- the widget itself, with a stand-in for the page ----------
delete require.cache[require.resolve(file)];
const made = [], said = [], draws = [];
const h = (tag, props = {}, ...kids) => {
  const node = { tag, ...props, kids, checked: false, textContent: props.text || '', append(...k) { this.kids.push(...k); } };
  made.push(node); return node;
};
const ctx = new Proxy({}, { get: (t, k) => (k in t ? t[k] : () => {}), set: (t, k, v) => { t[k] = v; return true; } });
let widget;
global.W = {
  register: (name, fn) => { assert.strictEqual(name, 'eng-spc'); widget = fn; },
  frame: () => ({ body: h('div') }), h, say: (el, t) => said.push(t), rng: () => rng(), fmt: String,
  canvas: (parent, o) => { const c = { redraw() { for (const [w, ht] of [[0, 0], [340, o.height], [700, o.height]]) o.draw(ctx, w, ht, {}); o.describe(); draws.push(o.label); } }; return c; },
  stat: (label) => { const e = h('div'); return { el: e, set: (v) => { e.value = v; e.label = label; assert(!/NaN|undefined|Infinity/.test(v), label + ' ' + v); } }; }
};
const savedModule = module.constructor.prototype;
const src = require('fs').readFileSync(file, 'utf8');
new Function('W', 'module', src)(global.W, undefined);
widget({}, { mean: '25.000', sigma: '0.007', lsl: '24.980', usl: '25.020', n: '4' });
const button = (t) => made.find((x) => x.tag === 'button' && x.text === t);
const status = () => made.find((x) => x.tag === 'p' && /Sample|No samples/.test(x.textContent)).textContent;
const stat = (l) => made.find((x) => x.label === l).value;
assert(status().startsWith('Sample 6:'), status());
assert.strictEqual(stat('Cp'), '0.95');
button('Make a sample').onclick(); assert(status().startsWith('Sample 7:'));
button('Make 5 samples').onclick(); assert(status().startsWith('Sample 12:'));
assert(said[said.length - 1].startsWith('Sample 12:'));
button('Jump the machine').onclick(); assert.strictEqual(stat('True mean now'), '25.0105'); assert.strictEqual(stat('Cpk (true mean)'), '0.45');
button('Adjust the machine').onclick(); assert.strictEqual(stat('True mean now'), '25.0000');
const wear = made.find((x) => x.tag === 'input'); wear.checked = true; wear.onchange({ target: wear });
for (let i = 0; i < 12; i++) button('Make 5 samples').onclick();
assert(/Signal: outside the upper control limit/.test(status()), status());
button('Adjust the machine').onclick(); assert(!wear.checked);
button('Clear chart').onclick(); assert.strictEqual(made.find((x) => x.tag === 'p' && /No samples/.test(x.textContent)).textContent, 'No samples yet.');
assert(draws.length > 10);
console.log('ok eng-spc');

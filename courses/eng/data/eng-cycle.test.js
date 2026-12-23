// data/eng-cycle.test.js: node test of widgets/eng-cycle.js (formulas, then every control on a fake DOM)
const assert = require('assert');
const path = require('path');
const { model, RANGE } = require('../widgets/eng-cycle.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);

near(100 * model('otto', 10, 1500, 300).eta, 60.2, 0.05, 'otto r=10');
const o = model('otto', 10, 1500, 300).corners;
near(o[1].T, 754, 0.5, 'T2'); near(o[2].T, 2843, 1, 'T3'); near(o[3].T, 1132, 1, 'T4');
near(100 * model('diesel', 20, 1000, 300).eta, 64.7, 0.05, 'diesel');
near(100 * model('brayton', 10, 800, 288).eta, 48.2, 0.05, 'brayton');
// the loop areas on p-V and T-s both equal the net work, and each path ends at the next corner
for (const cy of Object.keys(RANGE)) for (const r of [RANGE[cy][0], RANGE[cy][3], RANGE[cy][1]]) for (const q of [200, 1200, 2500]) for (const t1 of [250, 400]) {
  const m = model(cy, r, q, t1);
  let pv = 0, ts = 0;
  for (let i = 0; i < 4; i++) {
    const end = m.point(i, 1), next = m.corners[(i + 1) % 4];
    for (const k of ['p', 'v', 'T', 's']) near(end[k], next[k], 1e-6 * (1 + Math.abs(next[k])), cy + ' joint ' + i + ' ' + k);
    let a = m.point(i, 0);
    for (let n = 1; n <= 400; n++) { const b = m.point(i, n / 400); pv += (a.p + b.p) / 2 * (b.v - a.v); ts += (a.T + b.T) / 2 * (b.s - a.s); near(b.p * b.v, 0.2872 * b.T, 1e-3 * b.T, cy + ' gas law'); a = b; }
  }
  near(pv, m.w, 2e-3 * m.w + 0.05, cy + ' pv area r=' + r + ' q=' + q); near(ts, m.w, 2e-3 * m.w + 0.05, cy + ' ts area');
  assert(m.eta > 0 && m.eta < m.carnot, 'below Carnot ' + cy);
  assert(m.corners[2].v <= m.corners[3].v + 1e-12, 'expansion goes outwards ' + cy);
}

// drive every control on a fake DOM
function node(tag) {
  return { tag, children: [], style: {}, attrs: {}, textContent: '', checked: false, className: '',
    append(...k) { this.children.push(...k); }, setAttribute(n, v) { this.attrs[n] = v; } };
}
const texts = [];
const ctx = new Proxy({}, { get: (t, k) => (k in t ? t[k] : (...a) => { a.forEach((v) => { if (typeof v === 'number') assert(isFinite(v), k + ' got ' + v); }); }), set: (t, k, v) => { t[k] = v; return true; } });
const canvases = [], sliders = [], buttons = [], inputs = [];
let tick = null, size = [360, 320];
global.W = {
  register: (n, f) => { global.init = f; },
  frame: () => ({ body: node('div') }),
  h: (tag, props, ...kids) => { const n = node(tag); for (const k in props || {}) { if (k === 'text') n.textContent = props[k]; else if (k === 'style') Object.assign(n.style, props[k]); else n[k] = props[k]; } n.append(...kids); if (tag === 'button') buttons.push(n); if (tag === 'input') inputs.push(n); if (n.class === 'w-err') texts.push(n.textContent); return n; },
  slider: (o) => { let v = o.value; const s = { el: node('div'), o, set: (x) => { v = x; }, get: () => v }; assert(typeof o.fmt(v) === 'string'); sliders.push(s); return s; },
  canvas: (p, o) => { const c = { o, redraw: () => { o.draw(ctx, size[0], size[1], { font: 'x' }); if (o.describe) assert(!/NaN|undefined|Infinity/.test(o.describe())); } }; canvases.push(c); return c; },
  axes: () => ({ X: (v) => 40 + v, Y: (v) => 300 - v / 100 }),
  readout: () => { const got = {}; global.got = got; return { el: node('div'), set: (k, v) => { assert(!/NaN|undefined|Infinity/.test(v), v); got[k] = v; } }; },
  fmt: (x, n) => String(Number(x.toPrecision(n || 3))), fix: (x, d) => x.toFixed(d),
  reducedMotion: () => false, say: () => {},
  animate: (f) => { tick = f; return { start() {}, stop() {} }; }
};
delete require.cache[require.resolve('../widgets/eng-cycle.js')];
const src = require('fs').readFileSync(path.join(__dirname, '..', 'widgets', 'eng-cycle.js'), 'utf8');
new Function('W', src)(global.W);
global.init(node('div'), { cycle: 'otto', r: '10', q: '1500', t1: '300' });
assert.strictEqual(global.got.e, '60.2%');
const press = (label) => buttons.find((b) => b.textContent === label).onclick();
for (const label of ['Diesel', 'Brayton', 'Otto', 'T–s', 'p–V']) press(label);
inputs[0].checked = true; inputs[0].onchange(); press('Brayton'); press('T–s'); press('p–V');
for (const s of sliders) for (const v of [s.o.min, s.o.max]) s.o.oninput(v);
press('Play'); for (let i = 0; i < 500; i++) tick(0.05); press('Pause');
size = [0, 0]; canvases.forEach((c) => c.redraw());
texts.length = 0;
global.init(node('div'), { cycle: 'wankel', r: '999', q: 'abc', t1: '-5' });
assert(/unknown cycle/.test(texts.join()) && /data-q is not a number/.test(texts.join()) && /data-r is limited/.test(texts.join()), texts.join());
console.log('ok');

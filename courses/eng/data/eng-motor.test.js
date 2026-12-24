// data/eng-motor.test.js: node test of widgets/eng-motor.js and widgets/eng-phasor.js (formulas, then every control on a fake DOM)
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
const file = (n) => path.join(__dirname, '..', 'widgets', n);

// ---------- motor formulas: the chapter's example motor ----------
const M = require(file('eng-motor.js'));
const base = { v: 12, r: 2, k: 0.05, tf: 0.01, tl: 0.06, n: 1, imax: 2, load: 'constant' };
near(M.noLoad(base), 232, 1e-9, 'no-load speed');
near(M.motorTorque(base, 0), 0.29, 1e-12, 'stall torque');
let o = M.operate(base);
near(o.w, 184, 1e-6, 'hoist speed'); near(o.i, 1.4, 1e-9, 'hoist current'); near(o.pout, 11.04, 1e-6, 'out'); near(o.eta, 11.04 / 16.8, 1e-9, 'eta');
o = M.operate({ ...base, tl: 0 }); near(o.w, 232, 1e-6, 'no load'); near(o.i, 0.2, 1e-9, 'no load current'); near(o.pout, 0, 1e-12, 'no output');
o = M.operate({ ...base, tl: 0.29 }); assert(o.stalled && o.w === 0, 'stall'); near(o.i, 6, 1e-12, 'stall current'); near(o.eta, 0, 0, 'stall eta'); assert(o.over);
o = M.operate({ ...base, tl: 0.08, load: 'fan' }); near(o.w, 180.1, 0.05, 'fan speed'); near(o.i, 1.497, 0.001, 'fan current');
o = M.operate({ ...base, n: 3 }); near(o.i, 0.6, 1e-9, 'geared current'); near(o.out, o.w / 3, 1e-9, 'output speed');
let w = 0, t = 0; while (w < 0.9 * 232) { w = M.step({ ...base, tl: 0 }, w, 1e-5); t += 1e-5; }
near(t, 0.2 * Math.log(10), 0.002, 'run-up time constant');

// ---------- phasor formulas ----------
const P = require(file('eng-phasor.js'));
for (const r of [1, 20, 500]) for (const l of [null, 1, 100, 1000]) for (const c of [null, 0.1, 10, 500]) for (const f of [10, 50, 159, 2000]) {
  const m = P.model(r, l, c, 10, f);
  near(Math.hypot(m.vr, m.vl - m.vc), 10, 1e-9, '|V_R + j(V_L - V_C)| = V');
  near(m.p * m.p + m.q * m.q, m.s * m.s, 1e-9 * (1 + m.s * m.s), 'power triangle');
}
const q = P.model(20, 100, 10, 10, P.model(20, 100, 10, 10, 50).f0);
near(q.phi, 0, 1e-9, 'resonance'); near(q.i, 0.5, 1e-9, 'resonant current'); near(q.vl, 50, 1e-6, 'Q times supply');

// ---------- drive every control on a fake DOM ----------
function node(tag) {
  return { tag, children: [], style: {}, attrs: {}, textContent: '', checked: false, className: '',
    append(...k) { this.children.push(...k); }, setAttribute(n, v) { this.attrs[n] = v; } };
}
const ctx = new Proxy({}, { get: (t, k) => (k in t ? t[k] : (...a) => { a.forEach((v) => { if (typeof v === 'number') assert(isFinite(v), k + ' got ' + v); }); }), set: (t, k, v) => { t[k] = v; return true; } });
function run(widget, attrs, reduced) {
  const canvases = [], sliders = [], buttons = [], inputs = [], texts = [], got = {};
  let tick = null, still = null, running = false, size = [360, 270], init;
  const bad = (v) => /NaN|undefined|Infinity/.test(v);
  const W = {
    register: (n, f) => { init = f; },
    frame: () => ({ body: node('div') }),
    h: (tag, props, ...kids) => { const n = node(tag); for (const k in props || {}) { if (k === 'text') n.textContent = props[k]; else if (k === 'style') Object.assign(n.style, props[k]); else n[k] = props[k]; } n.append(...kids); if (tag === 'button') buttons.push(n); if (tag === 'input') inputs.push(n); texts.push(n); return n; },
    sliderNum: (o) => { const s = { el: node('div'), o, set() {}, get: () => o.value }; sliders.push(s); return s; },
    canvas: (p, o) => { const c = { o, redraw: () => { o.draw(ctx, size[0], size[1], { font: 'x' }); if (o.describe) assert(!bad(o.describe()), o.describe()); } }; canvases.push(c); return c; },
    axes: () => ({ X: (v) => 40 + v / 10, Y: (v) => 200 - v }),
    readout: (rows) => ({ el: node('div'), set: (k, v) => { assert(rows.some((r) => r[0] === k), 'row ' + k); assert(!bad(v), k + ' ' + v); got[k] = v; } }),
    fmt: (x, n) => String(Number(x.toPrecision(n || 3))), fix: (x, d) => x.toFixed(d),
    reducedMotion: () => reduced, say: () => {},
    animate: (f, opt) => { tick = f; still = opt.still; return { start() { if (reduced) still(); else running = true; }, stop() { running = false; }, get running() { return running; } }; }
  };
  global.W = W;
  new Function('W', fs.readFileSync(file(widget + '.js'), 'utf8'))(W);
  init(node('div'), attrs);
  const press = (label) => { const b = buttons.find((x) => x.textContent === label); assert(b, 'button ' + label); b.onclick(); };
  const pump = (n) => { for (let i = 0; i < n && running; i++) if (tick(0.05) === false) running = false; };
  return { got, sliders, buttons, inputs, texts, canvases, press, pump, size: (w, h) => { size = [w, h]; canvases.forEach((c) => c.redraw()); } };
}

for (const reduced of [false, true]) {
  let a = run('eng-motor', { v: '12', r: '2', k: '0.05', tf: '0.01', load: 'constant' }, reduced);
  assert.strictEqual(a.got.w, '1760 rev/min'); assert.strictEqual(a.got.i, '1.4 A'); assert.strictEqual(a.got.eta, '65.7%');
  a.press('Start from rest'); a.pump(2000);
  a.press('Fan'); a.press('Start from rest'); a.pump(2000); a.press('Constant torque');
  for (const s of a.sliders) for (const v of [s.o.min, s.o.max, s.o.value]) s.o.oninput(v);
  a.sliders[1].o.oninput(1); a.press('Start from rest'); a.pump(100);
  assert(a.texts.some((n) => /overheats/.test(n.textContent)), 'warning words');
  a.size(0, 0);

  a = run('eng-phasor', { r: '20', l: '100', c: '10', v: '10', f: '100' }, reduced);
  assert.strictEqual(a.got.xl, '62.8 Ω'); assert.strictEqual(a.got.xc, '159 Ω'); assert(/current leads/.test(a.got.phi));
  a.press('Play'); a.pump(100); a.sliders[3].o.oninput(159); a.pump(20); a.press(reduced ? 'Play' : 'Pause'); a.press('Stop and reset');
  for (const s of a.sliders) for (const v of [s.o.min, s.o.max, s.o.value]) s.o.oninput(v);
  for (const box of a.inputs) { box.checked = false; box.onchange(); }
  assert.strictEqual(a.got.f0, 'needs both L and C'); assert.strictEqual(a.got.pf, '1');
  a.size(0, 0); a.size(120, 120);
}
for (const attrs of [{ v: '-1', r: 'x', k: '0', tf: '9', tl: '99', n: '0', load: 'pump' }, {}]) run('eng-motor', attrs, false);
for (const attrs of [{ r: '0', l: 'abc', c: '-3', v: '1e9', f: '' }, { l: 'none', c: 'none' }, {}]) run('eng-phasor', attrs, false);
console.log('ok');

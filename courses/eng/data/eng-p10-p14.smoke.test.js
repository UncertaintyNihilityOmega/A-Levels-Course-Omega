// data/eng-p10-p14.smoke.test.js: drives every control of eng-phasor, eng-motor, eng-opamp, eng-sampling, eng-counter and
// eng-matrix on a stand-in page (as eng-p5-p9.smoke.test.js), then checks what the controls change. eng-flowchart and eng-pid:
// see eng-p13.smoke.test.js. Not covered here: real layout, focus rings and native key handling.
const assert = require('assert');
const vm = require('vm');
const fs = require('fs');
const path = require('path');
const WIDGETS = path.join(path.dirname(__dirname), 'widgets');

let root = null, shown = {}, said = [];
const walk = (n) => [n].concat(...n.children.filter((c) => c instanceof Node).map(walk));
const canvases = [], bad = [];
const see = (t) => { if (/NaN|undefined|Infinity/.test(String(t))) bad.push(String(t)); return t; };
class Node {
  constructor(tag, props = {}) {
    this.tag = tag; this.children = []; this.style = {}; this.attrs = {}; this.options = []; this.listeners = {}; this.clientWidth = 700; this._text = ''; this.value = '';
    for (const [k, v] of Object.entries(props || {})) {
      if (k === 'style') Object.assign(this.style, v);
      else if (k === 'text') this.textContent = v;
      else if (k.startsWith('on')) this[k] = v;
      else { this[k] = v; this.attrs[k] = v; }
    }
  }
  set textContent(v) { this._text = see(v); this.children = []; this.options = []; }
  get textContent() { return this._text; }
  set innerHTML(v) { this._html = see(v); this.children = []; }
  get innerHTML() { return this._html; }
  get firstChild() { return this.children[0] || null; }
  append(...c) { c.forEach((x) => { this.children.push(x); if (x && x.tag === 'option') this.options.push(x); }); }
  setAttribute(k, v) { this.attrs[k] = v; }
  removeAttribute(k) { delete this.attrs[k]; }
  addEventListener(k, f) { this.listeners[k] = f; }
  querySelectorAll(q) { return walk(this).filter((n) => n.tag === q); }
}
// one checking function per canvas method, made once, because eng-opamp makes millions of calls
const calls = {};
const checked = (k) => calls[k] || (calls[k] = (...a) => {
  for (const x of a) {
    if (typeof x === 'number') { if (!Number.isFinite(x)) assert.fail('bad number passed to ' + String(k)); } else if (typeof x === 'string') see(x);
  }
});
const ctx = new Proxy({}, {
  get: (o, k) => (k === 'measureText' ? (t) => ({ width: 7 * String(t).length }) : k in o ? o[k] : checked(k)),
  set: (o, k, v) => { o[k] = v; return true; }
});
const colors = new Proxy({}, { get: () => '#000' });
const makers = {};
const slider = ({ min, max, value, fmt, oninput, label }) => {
  const el = new Node('label'); let v = value; if (fmt) see(fmt(v));
  el.ctl = { el, min: +min, max: +max, label, get: () => v, user: (x) => { v = x; if (fmt) see(fmt(x)); oninput(x); }, set: (x) => { v = x; } };
  return el.ctl;
};
let uid = 0;
// W must match the real engine (kit/WIDGETS.md): animate().running is a true/false property, not a function
const W = {
  register: (name, f) => { makers[name] = f; }, uid: (p) => p + (++uid), say: (el, t) => said.push(see(t)), esc: String,
  frame: () => { root = new Node('div'); return { body: root }; },
  ticks: (a, b, n) => Array.from({ length: n + 1 }, (_, i) => a + (b - a) * i / n),
  h: (tag, props, ...c) => { const n = new Node(tag, props); n.append(...c); return n; },
  slider, sliderNum: (o) => slider(Object.assign({}, o, { fmt: null })),
  canvas: (parent, o) => {
    const c = { describe: o.describe, wrap: new Node('div') };
    c.redraw = () => { [600, 300, 0].forEach((w) => o.draw(ctx, w, w ? o.height : 0, colors)); if (c.describe) see(c.describe()); };
    canvases.push(c); return c;
  },
  readout: () => ({ el: new Node('div'), set: (k, v) => { shown[k] = see(v); } }),
  axes: (c, w, h, v) => ({ X: (x) => w * (x - v.x0) / (v.x1 - v.x0), Y: (y) => h * (v.y1 - y) / (v.y1 - v.y0) }),
  animate: (step, o = {}) => {
    const a = { on: false, get running() { return a.on; }, reset: () => {}, stop: () => { a.on = false; },
      start: () => { if (W.reduced) { if (o.still) o.still(); return; } a.on = true; for (let i = 0; i < W.frames && a.on; i++) if (step(0.05) === false) a.on = false; } };
    return a;
  },
  reducedMotion: () => W.reduced, reduced: false, frames: 8,
  fmt: (x, sf) => String(Number(Number(x).toPrecision(sf))), fix: (x, dp) => Number(x).toFixed(dp)
};
const NAMES = ['eng-phasor', 'eng-motor', 'eng-opamp', 'eng-sampling', 'eng-counter', 'eng-matrix'];
// not runInNewContext: in a separate context every use of Math is a slow lookup, and eng-opamp's simulation then takes minutes on a busy machine
for (const name of NAMES) vm.runInThisContext('(function (W) {' + fs.readFileSync(path.join(WIDGETS, name + '.js'), 'utf8') + '\n})', { filename: name + '.js' })(W);

const open = (name, opts) => { canvases.length = 0; shown = {}; said = []; makers[name](new Node('div'), opts); };
const live = () => walk(root);
const buttons = () => live().filter((n) => n.tag === 'button');
const button = (t) => { const b = buttons().find((n) => n.textContent.indexOf(t) === 0); assert(b, 'no button ' + t); return b; };
const ctl = (t) => { const s = live().filter((n) => n.ctl).map((n) => n.ctl).find((c) => c.label.indexOf(t) === 0); assert(s, 'no slider ' + t); return s; };
const boxes = () => live().filter((n) => n.tag === 'input' && n.type === 'checkbox');
const tick = (cb, on) => { cb.checked = on; cb.onchange({ target: cb }); };
const choose = (sel, v) => { sel.value = v; sel.onchange({ target: sel }); };
const boxOf = (text) => { const l = live().find((n) => n.tag === 'label' && n.children.some((c) => c._text === text)); assert(l, 'no box ' + text); return l.children.find((c) => c.tag === 'input'); };
const has = (re) => live().some((n) => re.test(n._text));

function exercise(name, opts) {
  open(name, opts);
  const redraw = () => canvases.forEach((c) => c.redraw());
  const sweep = () => {
    live().filter((n) => n.ctl).map((n) => n.ctl).forEach((s) => { const old = s.get(); [s.min, (s.min + s.max) / 2, s.max].forEach((v) => { s.user(v); redraw(); }); s.user(old); });
    boxes().forEach((cb) => { tick(cb, !cb.checked); redraw(); tick(cb, !cb.checked); });
    live().filter((n) => n.tag === 'input' && n.type === 'number').forEach((i) => { const old = i.value; ['', '-1', '99', '3'].forEach((v) => { i.value = v; i.listeners.input(); }); i.value = old; i.listeners.input(); });
    buttons().filter((b) => b.class !== 'w-tab').forEach((b) => { b.onclick(); redraw(); b.onclick(); redraw(); });
  };
  sweep();
  buttons().filter((b) => b.class === 'w-tab').forEach((t) => {
    t.onclick(); assert.strictEqual(t.attrs['aria-pressed'], 'true');
    assert.strictEqual(buttons().filter((b) => b.class === 'w-tab' && b.attrs['aria-pressed'] === 'true').length, 1); sweep();
  });
  live().filter((n) => n.tag === 'select').forEach((sel) => sel.options.map((o) => o.value).forEach((v) => { choose(sel, v); redraw(); if (opts.circuit === 'inverting' && !W.reduced) sweep(); }));
}
const cases = [
  ['eng-phasor', { r: '20', l: '100', c: '10', v: '10', f: '100' }], ['eng-phasor', { l: 'none', c: 'none' }], ['eng-phasor', { r: 'x', l: '9999', f: '' }],
  ['eng-motor', { v: '12', r: '2', k: '0.05', tf: '0.01', load: 'constant' }], ['eng-motor', { load: 'fan', n: '5' }], ['eng-motor', { load: 'zz', v: '-4', tl: 'q' }],
  ['eng-opamp', { circuit: 'inverting', r1: '10', rf: '100', vin: '0.5', f: '1000', vs: '9', gbp: '1000000', sr: '0.5' }],
  ['eng-opamp', { circuit: 'schmitt', r1: '10', rf: '82', vin: '3', f: '100', vs: '9' }], ['eng-opamp', { circuit: 'q', r1: 'a', f: '1e9' }],
  ['eng-sampling', { f: '7', fs: '10', bits: '3', wave: 'sine' }], ['eng-sampling', { f: 'x', fs: '1e6', bits: '0', wave: 'saw' }],
  ['eng-counter', { type: 'ripple', n: '4', mod: '16' }], ['eng-counter', { type: 'custom', n: '3', table: '1,3,1,6,1,1,4,1' }], ['eng-counter', { type: 'ring', n: '9', mod: 'x', table: '1,2' }],
  ['eng-matrix', { options: 'Pin and holes,Crank and screw,Electric actuator', criteria: 'Low cost:8,Easy to adjust:6,Stability:7,Easy to maintain:4', scores: '5,1,4,5; 3,4,4,4; 1,5,3,2' }],
  ['eng-matrix', { options: 'A', criteria: '', scores: '9' }]
];
const at = (name, k) => cases.filter((c) => c[0] === name)[k][1];
for (const reduced of [false, true]) {
  W.reduced = reduced;
  for (const [name, opts] of cases) {
    try { exercise(name, opts); } catch (e) { console.error(name, JSON.stringify(opts), 'reduced=' + reduced); throw e; }
    assert(!bad.length, name + ' ' + JSON.stringify(opts) + ' showed: ' + bad.slice(0, 3).join(' | '));
  }
}

// what the controls do
W.reduced = false;
const { model } = require(path.join(WIDGETS, 'eng-phasor.js'));
let m = model(40, 150, null, 230, 50); assert(Math.abs(m.z - 61.81) < 0.01 && Math.abs(m.i - 3.72) < 0.005 && m.phi > 0);
m = model(20, 100, 10, 10, 159.155); assert(Math.abs(m.phi) < 1e-3 && Math.abs(m.i - 0.5) < 1e-4 && Math.abs(m.p * m.p + m.q * m.q - m.s * m.s) < 1e-9);
open('eng-phasor', at('eng-phasor', 0)); assert(/leads/.test(shown.phi)); ctl('Frequency').user(400); assert(/lags/.test(shown.phi));
tick(boxOf('Include the capacitor'), false); assert.strictEqual(shown.xc, 'no capacitor'); assert.strictEqual(shown.f0, 'needs both L and C');
tick(boxOf('Include the inductor'), false); assert(/in phase/.test(shown.phi)); assert.strictEqual(shown.pf, '1');
button('Play').onclick(); assert(button('Pause')); ctl('Resistance').user(50); button('Pause').onclick(); assert(button('Play')); button('Stop and reset').onclick();

open('eng-motor', at('eng-motor', 0)); assert.strictEqual(shown.i, '1.4 A'); assert.strictEqual(shown.w, '1760 rev/min');
ctl('Load torque').user(0.12); assert(has(/Warning: overheats/)); ctl('Gear ratio').user(4); assert(has(/within the/));
ctl('Load torque').user(1); ctl('Gear ratio').user(1); assert(has(/^Stalled/));
ctl('Load torque').user(0.06); W.frames = 1e6; button('Start from rest').onclick(); assert(said.some((t) => /^Run-up finished: 90%/.test(t))); W.frames = 8;
const before = shown.w; button('Fan').onclick(); assert.notStrictEqual(shown.w, before);

open('eng-opamp', at('eng-opamp', 0)); assert.strictEqual(shown.ideal, '−10'); assert.strictEqual(shown.state, 'clean');
ctl('Input peak').user(2); assert(/clipped/.test(shown.state)); tick(boxOf('Supply limit'), false); assert(!/clipped/.test(shown.state)); tick(boxOf('Slew rate'), false);
ctl('Input peak').user(0.5); ctl('Frequency').user(5.3); assert(/bandwidth/.test(shown.state), shown.state); tick(boxOf('Bandwidth'), false); assert.strictEqual(shown.state, 'clean');
open('eng-opamp', at('eng-opamp', 1)); assert.strictEqual(shown.state, 'switches 2 times per cycle');
choose(live().find((n) => n.tag === 'select'), 'comparator'); assert(+/(\d+) times/.exec(shown.state)[1] > 2, shown.state); tick(boxOf('Add noise to input'), false); assert.strictEqual(shown.state, 'switches 2 times per cycle');

open('eng-sampling', at('eng-sampling', 0)); assert.strictEqual(shown.nyq, '5 Hz'); const alias = shown.al; ctl('Sampling').user(20); assert.notStrictEqual(shown.al, alias); ctl('Number of bits').user(4); assert(/16 levels/.test(shown.res));

open('eng-counter', at('eng-counter', 0)); for (let i = 0; i < 8; i++) button('Clock').onclick();
assert.strictEqual(shown.bin, '1000'); assert.strictEqual(shown.hex, '8'); assert.strictEqual(shown.n, '8'); assert(has(/7 → 6 → 4 → 0 → 8/), 'false states listed');
const sels = () => live().filter((n) => n.tag === 'select');
choose(sels()[1], '10'); assert.strictEqual(shown.n, '0'); for (let i = 0; i < 10; i++) button('Clock').onclick(); assert.strictEqual(shown.dec, '0'); assert(has(/reached 10 for a moment and was cleared/));
choose(sels()[0], '3'); assert.strictEqual(sels()[1].options.length, 7); assert.strictEqual(shown.bin, '000');
button('Sync').onclick(); for (let i = 0; i < 9; i++) button('Clock').onclick(); assert.strictEqual(shown.dec, '1');
button('Shift').onclick(); button('Clock').onclick(); button('Serial input bit: 1').onclick(); button('Clock').onclick(); assert.strictEqual(shown.bin, '010');
button('Ring').onclick(); assert.strictEqual(shown.bin, '001'); for (let i = 0; i < 3; i++) button('Clock').onclick(); assert.strictEqual(shown.bin, '001');
W.frames = 60; button('Run').onclick(); assert(button('Pause')); assert(+shown.n >= 4, 'Run clocks by itself'); button('Pause').onclick(); W.frames = 8;
button('Reset').onclick(); assert.strictEqual(shown.n, '0'); assert(/^Reset to/.test(said[said.length - 1]));
button('Custom').onclick(); assert(has(/^Every state leads into one loop/));
const next2 = sels().find((n) => n.attrs['aria-label'] === 'Next state after 010'); choose(next2, '2'); assert(has(/010 \(stuck\)/));
choose(sels()[sels().length - 1], '2'); button('Clock').onclick(); assert.strictEqual(shown.bin, '010', 'trapped');

open('eng-matrix', at('eng-matrix', 0));
const field = (l) => live().find((n) => n.attrs['aria-label'] === l), type = (l, v) => { const i = field(l); i.value = v; i.listeners.input(); };
assert(has(/^Ranking: 1st Pin and holes \(94 of 125\), 2nd Crank and screw \(92/));
type('Weight of Easy to adjust', '7'); assert(has(/^Ranking: 1st Crank and screw \(96/)); type('Weight of Easy to adjust', '11'); assert(has(/must be a number from 0 to 10/)); assert.strictEqual(field('Weight of Easy to adjust').attrs['aria-invalid'], 'true');
button('Reset').onclick(); assert(has(/^Ranking: 1st Pin and holes \(94/)); assert(!has(/must be a number/)); choose(sels()[0], '1'); assert(has(/Easy to adjust weight 6 → 7 makes Crank and screw the winner/));
for (const c of ['Low cost', 'Easy to adjust', 'Stability', 'Easy to maintain']) type('Weight of ' + c, '0'); assert(has(/^All weights are zero, so there is no ranking/));
assert(!bad.length, bad.slice(0, 3).join(' | '));
console.log('ok', cases.length, 'set-ups used with every control');

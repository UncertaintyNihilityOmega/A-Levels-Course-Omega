// data/eng-p5-p9.smoke.test.js: as eng-p6.smoke.test.js, for the widgets of P5, P7, P8 and P9. Walks the live tree, so
// controls that a widget rebuilds (the layer rows of eng-wall) are used too. Also checks what some controls change.
const assert = require('assert');
const vm = require('vm');
const fs = require('fs');
const path = require('path');

let focused = null, root = null, shown = {};
const walk = (n) => [n].concat(...n.children.filter((c) => c instanceof Node).map(walk));
const all = [], canvases = [], texts = [];
const see = (t) => { if (/NaN|undefined|Infinity/.test(String(t))) texts.push(String(t)); return t; };
class Node {
  constructor(tag, props = {}) {
    this.tag = tag; this.children = []; this.style = {}; this.dataset = {}; this.attrs = {}; this.options = []; this.clientWidth = 700; this._text = ''; this.value = '';
    for (const [k, v] of Object.entries(props)) {
      if (k === 'style') Object.assign(this.style, v);
      else if (k === 'text') this.textContent = v;
      else if (k.startsWith('on')) this[k] = v;
      else { this[k] = v; this.attrs[k] = v; }
    }
    all.push(this);
  }
  set textContent(v) { this._text = see(v); this.children = []; }
  get textContent() { return this._text; }
  append(...c) { c.forEach((x) => { this.children.push(x); if (x && x.tag === 'option') this.options.push(x); }); }
  setAttribute(k, v) { this.attrs[k] = v; }
  appendChild(c) { this.children.push(c); }
  querySelectorAll() { return []; }
  querySelector(q) { const m = /data-key="(\w+)"/.exec(q); return m ? walk(this).find((n) => n.dataset.key === m[1]) || null : null; }
  focus() { focused = this; }
}
const ctx = new Proxy({}, {
  get: (o, k) => (k === 'measureText' ? (t) => ({ width: 7 * String(t).length }) : k in o ? o[k] : (...a) => { a.forEach((x) => { if (typeof x === 'number') assert(!Number.isNaN(x), 'NaN passed to ' + String(k)); if (typeof x === 'string') see(x); }); }),
  set: (o, k, v) => { o[k] = v; return true; }
});
const colors = new Proxy({}, { get: (o, k) => (k === 'series' ? [] : '#000') });
const makers = {};
const slider = ({ min, max, value, fmt, oninput }) => {
  const input = new Node('input'); input.min = min; input.max = max;
  const el = new Node('label'); let v = value;
  if (fmt) see(fmt(v));
  const api = { el, input, get: () => v, set: (x) => { v = x; if (fmt) see(fmt(x)); }, user: (x) => { v = x; if (fmt) see(fmt(x)); oninput(x); }, isSlider: true };
  el.ctl = api; return api;
};
let anims = [];
const W = {
  register: (name, f) => { makers[name] = f; },
  frame: (el) => { root = new Node('div'); return { body: root }; },
  say: (el, t) => see(t), ticks: (a, b, n) => Array.from({ length: n + 1 }, (_, i) => a + (b - a) * i / n),
  h: (tag, props, ...c) => { const n = new Node(tag, props || {}); n.append(...c); return n; },
  slider, sliderNum: (o) => slider(Object.assign({}, o, { fmt: null })),
  canvas: (parent, o) => {
    const c = { redraw: () => { o.draw(ctx, 600, o.height, colors); o.draw(ctx, 340, o.height, colors); o.draw(ctx, 0, 0, colors); if (o.describe) see(o.describe()); }, wrap: new Node('div') };
    canvases.push(c); return c;
  },
  readout: () => ({ el: new Node('div'), set: (k, v) => { shown[k] = see(v); } }),
  axes: (c, w, h, v) => ({ X: (x) => w * (x - v.x0) / (v.x1 - v.x0), Y: (y) => h * (v.y1 - y) / (v.y1 - v.y0) }),
  animate: (step) => { const a = { start: () => { a.on = true; for (let i = 0; i < 6 && a.on; i++) step(0.05); }, stop: () => { a.on = false; } }; anims.push(a); return a; },
  reducedMotion: () => W.reduced, reduced: false,
  fmt: (x, sf) => String(Number(Number(x).toPrecision(sf))), fix: (x, dp) => Number(x).toFixed(dp)
};
for (const name of ['eng-flywheel', 'eng-venturi', 'eng-pipe', 'eng-cycle', 'eng-wall', 'eng-grid']) {
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'widgets', name + '.js'), 'utf8'), { W, console, document: { createElementNS: (ns, tag) => new Node(tag) } });
}

function exercise(name, opts) {
  canvases.length = 0; shown = {};
  makers[name](new Node('div'), opts);
  const live = () => walk(root);
  const sliders = () => live().filter((n) => n.ctl && n.style.display !== 'none').map((n) => n.ctl);
  const buttons = () => live().filter((n) => n.tag === 'button');
  const boxes = () => live().filter((n) => n.tag === 'input' && n.type === 'checkbox');
  const redraw = () => canvases.forEach((c) => c.redraw());
  const extremes = () => {
    sliders().forEach((s) => { const old = s.get(); [+s.input.min, (+s.input.min + +s.input.max) / 2, +s.input.max].forEach((v) => { s.user(v); redraw(); }); s.user(old); });
    sliders().forEach((s) => s.user(+s.input.min)); redraw();
    sliders().forEach((s) => s.user(+s.input.max)); redraw();
  };
  const plain = () => { for (let i = 0; i < buttons().length && i < 40; i++) { const b = buttons()[i]; if (b.class !== 'w-tab') { b.onclick(); const c = buttons()[i]; if (c) c.onclick(); redraw(); } } };
  const boxesTwice = () => boxes().forEach((cb) => [0, 1].forEach(() => { cb.checked = !cb.checked; cb.onchange({ target: cb }); plain(); extremes(); }));
  const tabs = buttons().filter((b) => b.class === 'w-tab');
  if (!tabs.length) { plain(); boxesTwice(); extremes(); }
  tabs.forEach((t) => { t.onclick(); redraw(); plain(); boxesTwice(); extremes(); t.onclick(); });
  live().filter((n) => n.tag === 'select').forEach((sel) => sel.options.forEach((o) => { sel.value = o.value; buttons().find((b) => /^Add/.test(b.textContent)).onclick(); redraw(); }));
}
const button = (t) => walk(root).filter((n) => n.tag === 'button').find((b) => b.textContent === t);

const cases = [
  ['eng-flywheel', { i: '2', speed: '600', load: 'constant' }], ['eng-flywheel', { load: 'press' }], ['eng-flywheel', { load: 'press', i: '0.2', speed: '200', torque: '300' }], ['eng-flywheel', { i: 'x', load: 'y' }],
  ['eng-venturi', { d1: '100', d2: '50', v1: '1.5' }], ['eng-venturi', { fluid: 'air', v1: '20' }], ['eng-venturi', { d1: '40', d2: '200', v1: '-3' }],
  ['eng-pipe', {}], ['eng-pipe', { dz: '-80', l: '300', flow: '0.05' }], ['eng-pipe', { d: 'abc', eta: '9' }],
  ['eng-cycle', { cycle: 'otto', r: '8', q: '1200', t1: '300' }], ['eng-cycle', { cycle: 'diesel', view: 'ts' }], ['eng-cycle', { cycle: 'brayton' }], ['eng-cycle', { cycle: 'x', r: '' }],
  ['eng-wall', {}], ['eng-wall', { layers: 'glass:4,cavity:16,glass:4', to: '-5' }], ['eng-wall', { layers: 'nonsense' }],
  ['eng-grid', {}], ['eng-grid', { wind: '999', storage: 'q' }]
];
for (const reduced of [false, true]) {
  W.reduced = reduced;
  for (const [name, opts] of cases) {
    try { exercise(name, opts); } catch (e) { console.error(name, JSON.stringify(opts), 'reduced=' + reduced); throw e; }
    assert(!texts.length, name + ' ' + JSON.stringify(opts) + ' showed: ' + texts.slice(0, 3).join(' | '));
  }
}
// what the controls do
W.reduced = false;
const open = (name, opts) => { canvases.length = 0; shown = {}; makers[name](new Node('div'), opts); };
open('eng-flywheel', {}); assert.strictEqual(shown.dE, '150 J'); assert(/^11.4 /.test(shown.rip));
button('Press stroke').onclick(); assert.strictEqual(shown.dE, '421 J');
button('Play').onclick(); assert(button('Pause')); button('Pause').onclick(); assert(button('Play'));
open('eng-cycle', { cycle: 'otto', r: '10', q: '1500', t1: '300' }); assert.strictEqual(shown.e, '60.2%'); button('Diesel').onclick(); assert.notStrictEqual(shown.e, '60.2%');
open('eng-wall', {}); const u0 = shown.u;
const down = walk(root).filter((n) => n.tag === 'button' && /^Remove layer 3/.test(n.attrs['aria-label'])); down[0].onclick();
assert(+shown.u > 2 * u0, 'taking out the wool raises U'); assert(focused && /^Remove/.test(focused.attrs['aria-label']), 'focus stays in the list');
open('eng-grid', {}); assert.strictEqual(shown.low, '88%'); button('Wind only').onclick(); assert.strictEqual(shown.gas, '401 GWh');
console.log('ok', cases.length, 'set-ups used with every control');

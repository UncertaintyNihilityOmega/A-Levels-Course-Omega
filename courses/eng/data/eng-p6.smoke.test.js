// data/eng-p6.smoke.test.js: runs the three P6 widgets against a stand-in for W and the DOM, then uses every
// button, slider, select and checkbox (and draws at zero size). Fails on any exception or NaN on screen.
const assert = require('assert');
const vm = require('vm');
const fs = require('fs');
const path = require('path');

const all = [], canvases = [], texts = [];
const see = (t) => { if (/NaN|undefined|Infinity/.test(String(t))) texts.push(String(t)); return t; };
class Node {
  constructor(tag, props = {}) {
    this.tag = tag; this.children = []; this.style = {}; this.attrs = {}; this.options = []; this.clientWidth = 700; this._text = ''; this.value = '';
    for (const [k, v] of Object.entries(props)) {
      if (k === 'style') Object.assign(this.style, v);
      else if (k === 'text') this.textContent = v;
      else if (k.startsWith('on')) this[k] = v;
      else { this[k] = v; this.attrs[k] = v; }
    }
    all.push(this);
  }
  set textContent(v) { this._text = see(v); }
  get textContent() { return this._text; }
  append(...c) { c.forEach((x) => { this.children.push(x); if (x && x.tag === 'option') this.options.push(x); }); }
  setAttribute(k, v) { this.attrs[k] = v; }
  querySelectorAll() { return []; }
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
  frame: () => ({ body: new Node('div') }),
  h: (tag, props, ...c) => { const n = new Node(tag, props || {}); n.append(...c); return n; },
  slider, sliderNum: slider,
  canvas: (parent, o) => {
    const c = { redraw: () => { o.draw(ctx, 600, o.height, colors); o.draw(ctx, 340, o.height, colors); o.draw(ctx, 0, 0, colors); if (o.describe) see(o.describe()); }, wrap: new Node('div') };
    canvases.push(c); c.redraw(); return c;
  },
  readout: () => ({ el: new Node('div'), set: (k, v) => see(v) }),
  axes: (c, w, h, v) => ({ X: (x) => w * (x - v.x0) / (v.x1 - v.x0), Y: (y) => h * (v.y1 - y) / (v.y1 - v.y0) }),
  animate: (step) => { const a = { start: () => { a.on = true; for (let i = 0; i < 6 && a.on; i++) step(0.05); }, stop: () => { a.on = false; } }; anims.push(a); return a; },
  reducedMotion: () => W.reduced, reduced: false,
  fmt: (x, sf) => String(Number(Number(x).toPrecision(sf))), fix: (x, dp) => Number(x).toFixed(dp)
};
for (const name of ['eng-gears', 'eng-linkage', 'eng-vibration']) {
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'widgets', name + '.js'), 'utf8'), { W, console });
}

function exercise(name, opts) {
  all.length = 0; canvases.length = 0;
  const el = new Node('div'); makers[name](el, opts);
  const controls = () => all.slice();
  const buttons = controls().filter((n) => n.tag === 'button');
  const sliders = controls().filter((n) => n.ctl).map((n) => n.ctl);
  const selects = controls().filter((n) => n.tag === 'select');
  const boxes = controls().filter((n) => n.tag === 'input' && n.type === 'checkbox');
  const extremes = () => {
    sliders.forEach((s) => { const lo = +s.input.min, hi = +s.input.max, old = s.get(); [lo, (lo + hi) / 2, hi, old].forEach((v) => s.user(v)); });
    sliders.forEach((s) => s.user(+s.input.min)); canvases.forEach((c) => c.redraw());
    sliders.forEach((s) => s.user(+s.input.max)); canvases.forEach((c) => c.redraw());
  };
  const press = () => buttons.forEach((b) => { b.onclick(); b.onclick(); });
  buttons.filter((b) => b.class === 'w-tab').forEach((tab) => {
    tab.onclick(); press(); tab.onclick();
    boxes.forEach((cb) => { cb.checked = !cb.checked; cb.onchange(); press(); tab.onclick(); });
    selects.forEach((sel) => sel.options.forEach((o) => { sel.value = o.value; sel.onchange(); press(); tab.onclick(); }));
    extremes(); tab.onclick();
  });
}

const cases = [
  ['eng-gears', { type: 'compound', n1: '15', n2: '45', n3: '15', n4: '60', rpm: '1440' }], ['eng-gears', { type: 'epicyclic', n1: '30', n2: '24' }],
  ['eng-gears', { type: 'simple', n1: '20', n2: '60', n3: '30' }], ['eng-gears', {}],
  ['eng-linkage', { type: 'slider', r: '45', l: '150' }], ['eng-linkage', { type: 'fourbar' }],
  ['eng-linkage', { type: 'fourbar', ground: '100', crank: '80', coupler: '40', rocker: '30' }], ['eng-linkage', { type: 'fourbar', ground: '40', crank: '100', coupler: '80', rocker: '90' }],
  ['eng-vibration', { mode: 'free', m: '8', k: '21000', c: '40' }], ['eng-vibration', { mode: 'forced', c: '0' }], ['eng-vibration', { mode: 'isolate', m: '45', k: '176000', c: '282' }]
];
for (const reduced of [false, true]) {
  W.reduced = reduced;
  for (const [name, opts] of cases) {
    try { exercise(name, opts); } catch (e) { console.error(name, JSON.stringify(opts), 'reduced=' + reduced); throw e; }
    console.log("done", name, opts.type || opts.mode || "", reduced);
    assert(!texts.length, name + ' ' + JSON.stringify(opts) + ' showed: ' + texts.slice(0, 3).join(' | '));
  }
}
console.log('ok', cases.length, 'set-ups used with every control');

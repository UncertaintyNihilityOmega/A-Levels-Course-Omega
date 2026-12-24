// data/eng-p13.smoke.test.js: drives every control of eng-flowchart and eng-pid on a fake DOM
const assert = require('assert');
const vm = require('vm');
const fs = require('fs');
const path = require('path');

let bad = [], shown = {}, said = [];
const see = (t) => { if (/NaN|undefined|Infinity/.test(String(t))) bad.push(String(t).slice(0, 200)); return t; };
class Node {
  constructor(tag, props = {}) {
    this.tag = tag; this.children = []; this.style = {}; this.attrs = {}; this._text = ''; this.isConnected = true;
    for (const [k, v] of Object.entries(props)) {
      if (k === 'style') Object.assign(this.style, v);
      else if (k === 'text') this.textContent = v;
      else if (k.startsWith('on')) this[k] = v;
      else { this[k] = v; this.attrs[k] = v; }
    }
  }
  set textContent(v) { this._text = see(v); this.children = []; }
  get textContent() { return this._text; }
  set innerHTML(v) { this._html = see(v); }
  get innerHTML() { return this._html || ''; }
  append(...c) { this.children.push(...c); }
  setAttribute(k, v) { this.attrs[k] = v; }
}
const walk = (n) => [n].concat(...n.children.filter((c) => c instanceof Node).map(walk));
const ctx = new Proxy({}, {
  get: (o, k) => (k in o ? o[k] : (...a) => { a.forEach((x) => { if (typeof x === 'number') assert(!Number.isNaN(x), 'NaN to ' + String(k)); }); }),
  set: (o, k, v) => { o[k] = v; return true; }
});
const colors = new Proxy({}, { get: () => '#000' });
const makers = {}; let root;
const slider = ({ min, max, value, oninput }) => {
  const el = new Node('slider'); el.min = min; el.max = max; let v = value;
  el.user = (x) => { v = x; oninput(x); };
  return { el, get: () => v, set: (x) => { v = x; } };
};
const W = {
  register: (name, f) => { makers[name] = f; },
  frame: () => { root = new Node('div'); return { body: root }; },
  say: (el, t) => said.push(see(t)), uid: (p) => p + '1', esc: (s) => String(s),
  h: (tag, props, ...c) => { const n = new Node(tag, props || {}); n.append(...c); return n; },
  slider, sliderNum: slider,
  canvas: (parent, o) => ({ redraw: () => { o.draw(ctx, 600, o.height, colors); o.draw(ctx, 340, o.height, colors); o.draw(ctx, 0, 0, colors); see(o.describe()); } }),
  readout: () => ({ el: new Node('div'), set: (k, v) => { shown[k] = see(v); } }),
  stat: (label) => { const el = new Node('stat'); el.label = label; return { el, set: (v) => { el.value = see(v); } }; },
  axes: (c, w, h, v) => ({ X: (x) => w * (x - v.x0) / (v.x1 - v.x0), Y: (y) => h * (v.y1 - y) / (v.y1 - v.y0) })
};
const timers = [];
const sandbox = { W, setInterval: (f) => { timers.push(f); return timers.length; }, clearInterval: (i) => { timers[i - 1] = null; }, Math, Float64Array, parseFloat, parseInt, isFinite, String, Object, Array, Number };
for (const f of ['eng-flowchart', 'eng-pid']) vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'widgets', f + '.js'), 'utf8'), sandbox);

const find = (tag, test) => walk(root).filter((n) => n.tag === tag && (!test || test(n)));
const btn = (t) => { const b = find('button', (n) => n.textContent.indexOf(t) === 0)[0]; assert(b, 'no button ' + t); return b; };

// flowchart: each program, step, run, swap, reset, inputs
makers['eng-flowchart'](new Node('div'), { program: 'button-led' });
const table = () => find('table')[0].innerHTML;
const stat = (label) => find('stat', (n) => n.label === label)[0].value;
btn('Button: released').onclick(); assert.strictEqual(btn('Button: pressed').attrs['aria-pressed'], 'true');
for (let i = 0; i < 4; i++) btn('Step').onclick();
assert.strictEqual(stat('LED'), '● on'); assert(table().includes('LED on'));
for (let i = 0; i < 12; i++) btn('Step').onclick();
assert.strictEqual((table().match(/<tr>/g) || []).length, 9, 'header + last 8 rows');
btn('Swap Yes and No').onclick(); for (let i = 0; i < 4; i++) btn('Step').onclick(); assert.strictEqual(stat('LED'), '○ off', 'swapped');
btn('Yes and No: swapped').onclick();
btn('Run').onclick(); assert.strictEqual(timers.length, 1); timers[0](); timers[0](); btn('Pause').onclick(); assert.strictEqual(timers[0], null);
btn('Reset').onclick(); assert(table().includes('Press Step'));
for (const name of ['Traffic', 'Counter', 'Robot']) {
  btn(name).onclick();
  assert.strictEqual(btn(name).attrs['aria-pressed'], 'true');
  for (const sl of find('slider')) { sl.user(sl.max); sl.user(sl.min); }
  for (let i = 0; i < 20; i++) btn('Step').onclick();
}
const dist = find('slider', (n) => n.max === 100)[0];
dist.user(3); btn('Reset').onclick(); for (let i = 0; i < 5; i++) btn('Step').onclick(); assert.strictEqual(stat('Right motor'), '○ off', 'turning');

// pid: every plant, preset, slider end, checkbox and the disturbance button
makers['eng-pid'](new Node('div'), { plant: 'oven', kp: '4', ki: '0.05', kd: '20', delay: '10' });
assert.strictEqual(shown.state, 'stable');
const sliders = () => find('slider');
sliders()[0].user(12); assert(/unstable/.test(shown.state), shown.state);
btn('P preset').onclick(); assert(/%/.test(shown.err), shown.err);
btn('PID preset').onclick();
btn('Disturbance at half time: off').onclick(); assert.strictEqual(btn('Disturbance at half time: on').attrs['aria-pressed'], 'true');
const boxes = () => find('input', (n) => n.type === 'checkbox');
boxes()[0].onchange({ target: { checked: true } }); boxes()[1].onchange({ target: { checked: false } }); boxes()[1].onchange({ target: { checked: true } });
const sel = find('select')[0];
for (const plant of ['motor', 'mass', 'oven']) {
  sel.onchange({ target: { value: plant } });
  for (const k of ['P', 'PI', 'PID']) { btn(k + ' preset').onclick(); assert.strictEqual(shown.state, 'stable', plant + ' ' + k); }
  for (let i = 0; i < 4; i++) { const sl = sliders()[i]; sl.user(sl.max); sl.user(sl.min); }
}
assert.deepStrictEqual(bad, []);
console.log('ok');

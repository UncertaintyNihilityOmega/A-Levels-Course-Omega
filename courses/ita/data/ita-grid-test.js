// Test for widgets/ita-grid.js: runs the widget against a tiny fake DOM and a fake W, then "uses" it as a keyboard user would
// (buttons are real buttons with onclick, sliders are range inputs with oninput).
// Run: node data/ita-grid-test.js   (from the course folder)
'use strict';
let n = 0;
function eq(label, got, want) { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { console.error('FAIL ' + label + ': got ' + JSON.stringify(got) + ', want ' + JSON.stringify(want)); process.exit(1); } }
function ok(label, c) { n++; if (!c) { console.error('FAIL ' + label); process.exit(1); } }

class El {
  constructor(tag) { this.tag = tag; this.children = []; this.attrs = {}; this.style = {}; this.textContent = ''; this.value = ''; this.focused = false; }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  focus() { this.focused = true; }
  all(pred, out) { out = out || []; if (pred(this)) out.push(this); this.children.forEach(c => c.all(pred, out)); return out; }
  text() { return this.textContent + this.children.map(c => c.text()).join(' '); }
}
let uid = 0;
global.W = {
  _reg: {},
  register(name, fn) { this._reg[name] = fn; },
  h(tag, props) {
    const e = new El(tag);
    Object.keys(props || {}).forEach(k => {
      if (k === 'text') e.textContent = props[k];
      else if (k === 'style') Object.assign(e.style, props[k]);
      else if (k === 'class') e.cls = props[k];
      else if (k.slice(0, 2) === 'on') e[k] = props[k];
      else if (k === 'value' || k === 'min' || k === 'max') { e[k] = String(props[k]); e.attrs[k] = String(props[k]); }
      else e.attrs[k] = props[k];
    });
    for (let i = 2; i < arguments.length; i++) if (arguments[i]) e.appendChild(arguments[i]);
    return e;
  },
  frame(el, title) { const body = new El('div'); el.appendChild(body); el.title = title; return { root: el, body }; },
  stat(label) { const e = new El('div'); e.label = label; return { el: e, set(t) { e.textContent = t; } }; },
  readout(rows) { const e = new El('table'); const vals = {}; return { el: e, set(k, t) { vals[k] = t; e.vals = vals; } }; },
  uid(p) { return p + (++uid); }
};
require('../widgets/ita-grid.js');

function build(opts) {
  const root = new El('div');
  W._reg['ita-grid'](root, opts);
  return root;
}
const isBtn = e => e.tag === 'button' && e.cls === 'w-tab';
function state(root) {
  const stats = root.all(e => e.label !== undefined);
  return { total: stats[0].textContent, pct: stats[1].textContent };
}

// 1. essay: defaults, band buttons, slider
let root = build({ task: 'essay' });
let tabs = root.all(isBtn);
eq('essay: 6 + 6 + 6 band buttons', tabs.length, 18);
eq('essay: the default bands are 9-12, 9-12, 5-6 and the middle marks 10, 10, 5', state(root).total, '25 / 50');
// choose top band of the first grid with the "keyboard" (click handler = Enter / Space on a button)
tabs[5].onclick();
eq('essay: top AO4 band gives 18 of 20', state(root).total, '33 / 50');
ok('essay: the chosen button is focused and pressed', tabs[5].focused && tabs[5].attrs['aria-pressed'] === 'true');
ok('essay: the others are not pressed', tabs.slice(0, 5).every(b => b.attrs['aria-pressed'] === 'false'));
// move the slider of the first grid to 20
let ranges = root.all(e => e.tag === 'input' && e.attrs.type === 'range');
eq('essay: three sliders', ranges.length, 3);
eq('essay: slider limits follow the band', [ranges[0].min, ranges[0].max], ['17', '20']);
ranges[0].value = '20'; ranges[0].oninput();
eq('essay: 20 + 10 + 5', state(root).total, '35 / 50');
ranges[0].value = '99'; ranges[0].oninput();
eq('essay: a value outside the band is clamped (20)', state(root).total, '35 / 50');
ranges[0].value = 'abc'; ranges[0].oninput();
eq('essay: a non-number goes to the bottom of the band (17)', state(root).total, '32 / 50');
// band 0: the slider row is hidden and the mark is 0
tabs[0].onclick();
eq('essay: band 0 gives 0 for AO4', state(root).total, '15 / 50');
ok('essay: slider row hidden at band 0', root.all(e => e.cls === 'w-row' && e.style.display === 'none').length === 1);
// reset
const reset = root.all(e => e.tag === 'button' && e.textContent === 'Start again')[0];
reset.onclick();
eq('essay: start again restores the default', state(root).total, '25 / 50');
eq('essay: percentage', state(root).pct, '50%');
// the maximum
tabs = root.all(isBtn);
[5, 11, 17].forEach(i => tabs[i].onclick());
ranges = root.all(e => e.tag === 'input' && e.attrs.type === 'range');
[20, 20, 10].forEach((v, i) => { ranges[i].value = String(v); ranges[i].oninput(); });
eq('essay: maximum is 50 / 50', state(root).total, '50 / 50');
ok('text for the top band says you are in the top band', root.text().indexOf('You are in the top band') >= 0);
ok('text for a middle band says how to move up', build({ task: 'essay' }).text().indexOf('To move up to 13–16') >= 0);

// 2. task1 and task2 totals
root = build({ task: 'task1' });
eq('task1: 4-6, 4-6, 3-4 -> 5 + 5 + 3 = 13 of 30', state(root).total, '13 / 30');
eq('task1: 3 grids x (5 / 5 / 4 buttons)', root.all(isBtn).length, 5 + 5 + 4);
root = build({ task: 'task2' });
eq('task2: 12 + 12 + 12 + 6 = 42', state(root).total.split('/')[1].trim(), '42');
root.all(isBtn)[1].onclick();
ok('task2 AO2 band 1-3 mentions the one-source limit', root.text().indexOf('A single source: at most 3 marks') >= 0);
eq('task2: four grids', root.all(e => e.tag === 'input' && e.attrs.type === 'range').length, 4);

// 3. bad attributes
root = build({ task: 'nonsense' });
ok('bad task: shows a note', root.all(e => e.cls === 'w-err').length === 1);
eq('bad task: still builds the essay grids', state(root).total, '25 / 50');
root = build({});
eq('no attributes: essay', state(root).total, '25 / 50');
root = build({ task: ' ESSAY ', title: 'Mine' });
eq('case and spaces tolerated', state(root).total, '25 / 50');
eq('title used', root.title, 'Mine');
root = build({ task: '__proto__' });
ok('__proto__ is not a task', root.all(e => e.cls === 'w-err').length === 1);
root = build({ task: 'constructor' });
ok('constructor is not a task', root.all(e => e.cls === 'w-err').length === 1);
root = build(undefined);
eq('undefined opts: essay', state(root).total, '25 / 50');

console.log('ita-grid: ok (' + n + ' checks)');

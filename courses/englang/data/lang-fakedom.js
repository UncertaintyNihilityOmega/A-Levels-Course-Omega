// data/lang-fakedom.js: a tiny fake DOM and fake W helpers, used by the lang-ngram and lang-concord press tests.
'use strict';
class El {
  constructor(tag) { this.tag = tag; this.kids = []; this.attrs = {}; this.style = {}; this.listeners = {}; this._text = ''; this.value = ''; this.checked = false; }
  get textContent() { return this._text + this.kids.map(k => typeof k === 'string' ? k : k.textContent).join(''); }
  set textContent(v) { this._text = String(v); this.kids = []; }
  get children() { return this.kids.filter(k => k instanceof El); }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return this.attrs[k]; }
  append(...c) { c.flat().forEach(x => { if (x != null) this.kids.push(x); }); }
  replaceChildren(...c) { this.kids = []; this._text = ''; this.append(...c); }
  querySelectorAll(tag) { return this.find(e => e !== this && e.tag === tag); }
  focus() {}
  addEventListener(t, f) { this.listeners[t] = f; }
  click() { (this.onclick || this.listeners.click).call(this); }
  find(f, acc = []) { if (f(this)) acc.push(this); this.kids.forEach(k => k instanceof El && k.find(f, acc)); return acc; }
}
const reg = {};
const sliders = [], canvases = [];
global.window = global;
global.W = {
  register: (n, f) => { reg[n] = f; },
  uid: p => p + Math.random().toString(36).slice(2),
  h: (tag, props, ...ch) => {
    const e = new El(tag);
    for (const [k, v] of Object.entries(props || {})) {
      if (v == null) continue;
      if (k === 'text') e.textContent = v; else if (k === 'class') e.attrs.class = v;
      else if (k === 'style') Object.assign(e.style, v); else if (k.startsWith('on')) e[k] = v; else if (k === 'value') e.value = v; else e.attrs[k] = String(v);
    }
    e.append(...ch); return e;
  },
  frame: (el, title, sub) => { const body = new El('div'); el.append(title, sub || '', body); return { root: el, body }; },
  slider: o => {
    let v = o.value;
    const s = { el: new El('div'), label: o.label, get: () => v, set: x => { v = x; }, move: x => { v = Math.min(o.max, Math.max(o.min, x)); o.oninput && o.oninput(v); } };
    s.el.append(o.label);
    sliders.push(s); return s;
  },
  field: o => {
    const input = new El('input'); input.value = o.value == null ? '' : o.value;
    const el = new El('label'); el.append(o.label, input);
    return { el, input, get: () => input.value };
  },
  canvas: (parent, o) => {
    const texts = [];
    const ctx = new Proxy({}, { get: (t, k) => k === 'fillText' ? (s => texts.push(String(s))) : (k in t ? t[k] : () => {}), set: (t, k, v) => { t[k] = v; return true; } });
    const c = { texts, label: o.label, redraw: () => { texts.length = 0; o.draw(ctx, 600, 260, { font: 'x', ink: 'k', ink2: 'k', ink3: 'k', rule: 'k', sc: 'a', sc2: 'b', red: 'c' }); }, describe: o.describe, zero: () => o.draw(ctx, 0, 0, {}) };
    canvases.push(c); return c;
  }
};
module.exports = { El, reg, sliders, canvases };

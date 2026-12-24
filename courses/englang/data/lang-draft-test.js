// Tests for widgets/lang-draft.js: the counting functions, then every button on a tiny fake DOM.
// Run from the course folder: node data/lang-draft-test.js
const fs = require('fs'), assert = require('assert');
let focused = null, now = 1000000, timers = [], said = [];
const store = {};
class El {
  constructor(tag) { this.tag = tag; this.kids = []; this.attrs = {}; this.style = {}; this.listeners = {}; this._text = ''; this.value = ''; }
  get textContent() { return this._text + this.kids.map(k => typeof k === 'string' ? k : k.textContent).join(''); }
  set textContent(v) { this._text = String(v); this.kids = []; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  append(...c) { c.flat().forEach(x => { if (x != null) this.kids.push(x); }); }
  replaceChildren(...c) { this.kids = []; this._text = ''; this.append(...c); }
  focus() { focused = this; }
  addEventListener(t, f) { this.listeners[t] = f; }
  click() { this.onclick.call(this); }
  find(f, acc = []) { if (f(this)) acc.push(this); this.kids.forEach(k => k instanceof El && k.find(f, acc)); return acc; }
}
const reg = {};
let uid = 0;
global.window = global;
global.setInterval = f => { timers.push(f); return timers.length; };
global.clearInterval = i => { timers[i - 1] = null; };
global.setTimeout = f => { f(); return 0; };
global.clearTimeout = () => {};
Date.now = () => now;
global.W = {
  register: (n, f) => { reg[n] = f; },
  uid: p => p + (++uid),
  say: (el, m) => said.push(m),
  store: { get: (k, d) => k in store ? store[k] : d, set: (k, v) => { store[k] = v; } },
  h: (tag, props, ...ch) => {
    const e = new El(tag);
    for (const [k, v] of Object.entries(props || {})) {
      if (v == null) continue;
      if (k === 'text') e.textContent = v; else if (k === 'style') Object.assign(e.style, v); else if (k.startsWith('on')) e[k] = v; else e.attrs[k] = String(v);
    }
    e.append(...ch); return e;
  },
  frame: el => { const body = new El('div'); el.append(body); return { root: el, body }; }
};
eval(fs.readFileSync('widgets/lang-draft.js', 'utf8'));
const L = window.LangDraft;

// words: same rule as the check scripts (tokens with a letter or digit)
assert.equal(L.words('').length, 0);
assert.equal(L.words("It's a well-known fact – isn't it? 40,000 people.").length, 8);
assert.equal(L.words('one—two … three').length, 3);
// sentences and paragraphs
assert.equal(L.sentences('Mr. Shah arrived at 6.30 p.m. and sat down. Then he left.').length, 2);
assert.equal(L.sentences('“Run!” she said. “Now.”').length, 2);
assert.equal(L.sentences('Stop! Who is there? Nobody…').length, 3);
assert.equal(L.paragraphs('One.\n\nTwo.\nThree.\n\n\n').length, 3);
assert.equal(L.sentences('A title with no stop\nThen a sentence.').length, 2);
// repeated words leave out common words
assert.deepEqual(L.repeated('The door and the door. A key, the key, the door.'), [['door', 3], ['key', 2]]);
// openers
const op = L.openers(L.sentences('She ran. She hid. She waited. The end. The sun. A dog.'));
assert.deepEqual(op.counts, [['she', 3]]);
assert.deepEqual(op.runs, [['she', 3]]);
// comma splices: flagged
const bad = ['The bus was late, we walked home.', 'I opened the door, there was nobody there.', 'He laughed at me, I did not care.',
  'The lights went out, the whole street was black.', 'When I got home, the door was open, it was very dark.', 'She kept the key, it was hers now.',
  'I knocked, then the door opened.', 'It was late, however we stayed.', 'The queue was long, however the queue moved.'];
for (const s of bad) assert.equal(L.splices(L.sentences(s)).length >= 1, true, 'missed: ' + s);
// not flagged
const good = ['When the bus was late, we walked home.', 'If I am honest, it was my fault.', 'In the morning, she was gone.',
  'The bus was late, so we walked.', 'The bus was late, and we walked.', '“Go now,” she said.', 'Turning the key, I heard a voice.',
  'The next day, it rained.', 'However, we were not ready.', 'The key, which was new, would not turn.', 'I bought bread, a lamp and a map.',
  'Because the lift had stopped, he was late.', 'The bus was late; we walked.',
  'The bus was late; however, we walked.', 'The shop, however, was shut.', 'If it rains, then the match is off.', 'I knocked, and then the door opened.'];
for (const s of good) assert.equal(L.splices(L.sentences(s)).length, 0, 'false alarm: ' + s);
// whole report
const r = L.analyse('The key is small. The key is brass.\n\nIt opens nothing that I know of, and yet I keep it.');
assert.equal(r.words, 20); assert.equal(r.sentences, 3); assert.equal(r.paragraphs, 2); assert.equal(r.average, 6.7); assert.equal(r.longest.words, 12);
// state in words
assert.equal(L.state(142, 150, 200).text, '142 words: 8 short of the range');
assert.equal(L.state(1, 0, 400).text, '1 word: inside the limit of 400');
assert.equal(L.state(950, 600, 900).text, '950 words: 50 over the range');
assert.equal(L.state(600, 600, 900).key, 'in'); assert.equal(L.state(900, 600, 900).key, 'in');
assert.equal(L.clock(2520), '42:00'); assert.equal(L.clock(65), '1:05');

// every control
const make = opts => { const root = new El('div'); reg['lang-draft'](root, opts); return root; };
const btn = (r, label) => { const b = r.find(e => e.tag === 'button' && e.textContent === label)[0]; assert(b, 'no button ' + label); return b; };
let root = make({ task: 'Write about a key.', min: '10', max: '20', mins: '11' });
const box = root.find(e => e.tag === 'textarea')[0];
const type = t => { box.value = t; box.listeners.input(); };
assert(root.textContent.includes('0 words: 10 short of the range'));
assert.equal(box.attrs.spellcheck, 'false');
btn(root, 'Check my draft').click();
assert(root.textContent.includes('nothing to count'));
btn(root, 'Clear draft').click();
assert(root.textContent.includes('already empty'));
type('The bus was late, we walked home.');
assert(root.textContent.includes('7 words: 3 short of the range'));
btn(root, 'Check my draft').click();
assert(root.textContent.includes('What the counter found') && root.textContent.includes('Possible comma splices: 1'));
assert.equal(focused.textContent, 'What the counter found');
type('The bus was late, so we walked home. It was a long way.');
assert(root.textContent.includes('changed the draft since'));
assert(root.textContent.includes('13 words: inside the range (10–20)'));
assert(said.includes('13 words: inside the range (10–20)'));
btn(root, 'Check my draft').click();
assert(root.textContent.includes('No comma splice was spotted') && !root.textContent.includes('changed the draft since'));
// stored, and restored in a second desk with the same task
assert(Object.values(store).includes(box.value));
assert.equal(make({ task: 'Write about a key.', min: '10', max: '20' }).find(e => e.tag === 'textarea')[0].value, box.value);
assert.equal(make({ task: 'Another task.' }).find(e => e.tag === 'textarea')[0].value, '');
// spelling toggle
const cb = root.find(e => e.tag === 'input')[0];
cb.checked = true; cb.onchange.call(cb); assert.equal(box.attrs.spellcheck, 'true');
cb.checked = false; cb.onchange.call(cb); assert.equal(box.attrs.spellcheck, 'false');
// clear: keep, then delete
btn(root, 'Clear draft').click();
assert.equal(focused.textContent, 'Keep it');
btn(root, 'Keep it').click();
assert(box.value.length > 0 && !root.textContent.includes('Delete this draft?'));
btn(root, 'Clear draft').click(); btn(root, 'Yes, delete it').click();
assert.equal(box.value, ''); assert.equal(focused, box);
assert(!Object.values(store).some(v => v.includes('bus')));
assert(!root.textContent.includes('What the counter found'));
// timer: start, run, pause, resume, warnings, time up, reset
assert(root.textContent.includes('11:00'));
btn(root, 'Start timer').click();
now += 65000; timers.filter(Boolean).forEach(f => f());
assert(root.textContent.includes('9:55'));
assert(said.includes('10 minutes left'));
btn(root, 'Pause timer').click();
assert.equal(timers.filter(Boolean).length, 0);
now += 100000;
btn(root, 'Resume timer').click();
now += 300000; timers.filter(Boolean).forEach(f => f());
assert(root.textContent.includes('4:55') && said.includes('5 minutes left'));
now += 400000; timers.filter(Boolean).forEach(f => f());
assert(root.textContent.includes('Time is up') && timers.filter(Boolean).length === 0);
btn(root, 'Reset timer').click();
assert(root.textContent.includes('11:00') && !root.textContent.includes('Time is up'));
// no timer, bad settings
assert(!make({ mins: '0' }).textContent.includes('Start timer'));
const odd = make({ min: 'abc', max: '-4', mins: 'x' });
assert(odd.textContent.includes('not usable') && odd.textContent.includes('(600–900 words)'));
assert(make({ min: '900', max: '100' }).textContent.includes('no more than 100 words'));
console.log('lang-draft: counting and every button, ok');

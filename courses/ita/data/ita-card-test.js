// Test for widgets/ita-card.js: fake DOM + fake W, clock driven by a fake Date.now and fake setInterval, then used like a keyboard user (click handlers on buttons).
// Run: node data/ita-card-test.js   (from the course folder)
'use strict';
let n = 0;
function eq(label, got, want) { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { console.error('FAIL ' + label + ': got ' + JSON.stringify(got) + ', want ' + JSON.stringify(want)); process.exit(1); } }
function ok(label, c) { n++; if (!c) { console.error('FAIL ' + label); process.exit(1); } }

class El {
  constructor(tag) { this.tag = tag; this.children = []; this.attrs = {}; this.style = {}; this.textContent = ''; this.focused = false; this.disabled = false; this.parent = null; }
  get firstChild() { return this.children[0] || null; }
  appendChild(c) { c.parent = this; this.children.push(c); return c; }
  removeChild(c) { this.children = this.children.filter(x => x !== c); return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  focus() { this.focused = true; El.lastFocus = this; }
  all(pred, out) { out = out || []; if (pred(this)) out.push(this); this.children.forEach(c => c.all(pred, out)); return out; }
  text() { return this.textContent + ' ' + this.children.map(c => c.text()).join(' '); }
}
let uid = 0, said = [];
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
      else e.attrs[k] = props[k];
    });
    for (let i = 2; i < arguments.length; i++) if (arguments[i]) e.appendChild(arguments[i]);
    return e;
  },
  frame(el) { const body = new El('div'); el.appendChild(body); return { root: el, body }; },
  say(el, t) { said.push(t); },
  uid(p) { return p + (++uid); }
};
// fake time and intervals
let NOW = 1000000, ivs = new Map(), ivId = 0;
Date.now = () => NOW;
global.setInterval = (fn) => { ivs.set(++ivId, fn); return ivId; };
global.clearInterval = (id) => { ivs.delete(id); };
function advance(sec) { // move the clock forward, ticking twice a second like the widget's interval
  for (let t = 0; t < sec * 2; t++) { NOW += 500; Array.from(ivs.values()).forEach(f => f()); }
}
require(require('path').resolve('widgets/ita-card.js'));
const L = W.itaCardLogic;

// ---- pure logic ----
eq('fmt', [L.fmt(0), L.fmt(59), L.fmt(300), L.fmt(425), L.fmt(-3), L.fmt('x')], ['0:00', '0:59', '5:00', '7:05', '0:00', '0:00']);
eq('theme: empty = all', L.parseTheme('').theme, 0);
eq('theme: 3', L.parseTheme('3').theme, 3);
ok('theme: 7 is rejected with a message', L.parseTheme('7').theme === 0 && L.parseTheme('7').err.length > 0);
ok('theme: abc is rejected', L.parseTheme('abc').err.length > 0);
ok('theme: 2.5 is rejected', L.parseTheme('2.5').err.length > 0);
ok('cards: empty = built-in, no error', L.parseCards('').cards === null && L.parseCards('').err === '');
ok('cards: bad JSON', L.parseCards('{oops').err.length > 0);
ok('cards: wrong shape', L.parseCards('[{"theme":1}]').err.length > 0);
ok('cards: empty list', L.parseCards('[]').err.length > 0);
const mine = { theme: 2, sub: 'Mia', A: { text: 'a', points: ['p', 'q'], q: ['1?', '2?'] }, B: { text: 'b', points: ['p'], q: ['3?', '4?'] }, part2: ['x?'] };
const pc = L.parseCards(JSON.stringify([mine]));
ok('cards: a valid custom card is accepted and numbered', pc.cards && pc.cards.length === 1 && pc.cards[0].n === 1 && pc.err === '');
// pair: two different themes, 1000 random draws
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const cards = JSON.parse(require('fs').readFileSync('widgets/ita-card.js', 'utf8').match(/\/\*CARDS\*\/(.*?)\/\*END\*\//s)[1]);
eq('12 cards', cards.length, 12);
let bad = 0, seen = new Set();
for (let i = 0; i < 1000; i++) { const p = L.pickPair(cards, rnd); if (p.length !== 2 || p[0].theme === p[1].theme) bad++; p.forEach(c => seen.add(c.n)); }
eq('pair: always two cards of two different themes', bad, 0);
eq('pair: every card can be offered', seen.size, 12);
const t2 = cards.filter(c => c.theme === 2);
const p2 = L.pickPair(t2, rnd);
ok('pair: one theme only gives two different cards', p2.length === 2 && p2[0] !== p2[1]);
eq('pair: one card gives one', L.pickPair([cards[0]], rnd).length, 1);
eq('pair: no cards gives none', L.pickPair([], rnd).length, 0);
const sq = L.sequence(cards[4], 'A', 0);
eq('sequence: 2 compulsory + 1 follow-up + 4 part 2', sq.length, 7);
eq('sequence: order and parts', sq.map(s => s.part), [1, 1, 1, 2, 2, 2, 2]);
eq('sequence: compulsory questions come from the chosen statement, in order', [sq[0].text, sq[1].text], cards[4].A.q);
eq('sequence B uses B', L.sequence(cards[4], 'B', 0)[0].text, cards[4].B.q[0]);
eq('English names', [L.enName(cards[4]), L.enName(cards[11])], ['Media', 'From dictatorship to democracy']);

// ---- the widget as a user ----
function build(opts) { const root = new El('div'); root.isConnected = true; W._reg['ita-card'](root, opts || {}); return root; }
const btns = r => r.all(e => e.tag === 'button');
const byText = (r, t) => btns(r).filter(b => b.textContent.indexOf(t) >= 0)[0];
const choicesOf = r => btns(r).filter(b => (b.cls || '').indexOf('choice') >= 0);
let root = build();
ok('starts at the offer', root.text().indexOf('Step 1 of 4') >= 0 && !!byText(root, 'Offer me two sub-themes'));
byText(root, 'Offer me two sub-themes').onclick();
ok('the invigilator speaks English: "You may choose"', root.text().indexOf('You may choose:') >= 0);
eq('two choices', choicesOf(root).length, 2);
ok('card not shown before choosing', root.text().indexOf('Scegliere UNA') < 0);
choicesOf(root)[0].onclick();
ok('card shown after choosing', root.text().indexOf('Scegliere UNA delle affermazioni') >= 0 && root.text().indexOf('Step 2 of 4') >= 0);
// no statement: Start the discussion shows the message
const err = root.all(e => e.cls === 'w-err')[0];
eq('error hidden at first', err.style.display, 'none');
byText(root, 'Start the discussion').onclick();
ok('cannot start without a statement', err.style.display === '' && root.text().indexOf('Step 3 of 4') < 0);
// timer: start, 61 s, pause, resume, reset
const timer = () => root.all(e => e.attrs.role === 'timer')[0];
eq('prep shows 5:00', timer().textContent, '5:00');
const startB = byText(root, 'Start the 5 minutes');
startB.onclick();
advance(61);
eq('after 61 s: 3:59', timer().textContent, '3:59');
eq('a minute is announced once', said.filter(s => /minutes of preparation left/.test(s)), ['4 minutes of preparation left']);
startB.onclick();
eq('pause button says Resume', startB.textContent, 'Resume');
advance(30);
eq('paused: no change', timer().textContent, '3:59');
eq('no interval while paused', ivs.size, 0);
startB.onclick(); advance(10);
eq('resumed', timer().textContent, '3:49');
byText(root, 'Reset').onclick();
eq('reset 5:00', timer().textContent, '5:00');
eq('no interval after reset', ivs.size, 0);
startB.onclick(); advance(305);
eq('end: 0:00', timer().textContent, '0:00');
eq('interval cleared at the end', ivs.size, 0);
ok('the end is announced', said.indexOf('Preparation time is up.') >= 0);
// choose statement A with the keyboard (Enter on the toggle)
const tabs = root.all(e => e.cls === 'w-tab');
tabs[0].onclick();
eq('A pressed, B not', [tabs[0].attrs['aria-pressed'], tabs[1].attrs['aria-pressed']], ['true', 'false']);
byText(root, 'Start the discussion').onclick();
ok('discussion stage', root.text().indexOf('Step 3 of 4') >= 0);
const cardNow = cards.find(c => root.text().indexOf(c.A.q[0]) >= 0);
ok('first compulsory question of statement A is shown', !!cardNow);
const dTimer = () => root.all(e => e.attrs.role === 'timer')[0];
eq('discussion clock shows 0:00 / 7:00', dTimer().textContent, '0:00 / 7:00');
const next = () => byText(root, 'Next question');
const prev = () => byText(root, 'Previous question');
ok('previous disabled on the first question', prev().disabled === true);
next().onclick();
ok('second compulsory question', root.text().indexOf(cardNow.A.q[1]) >= 0 && root.text().indexOf('compulsory question 2 of 2') >= 0);
next().onclick();
ok('follow-up question', root.text().indexOf('follow-up question') >= 0);
for (let i = 0; i < 4; i++) next().onclick();
ok('last question: next disabled, part 2 shown', next().disabled === true && root.text().indexOf('question 4 of 4') >= 0);
prev().onclick();
ok('previous works', root.text().indexOf('question 3 of 4') >= 0);
byText(root, 'Start the clock').onclick();
advance(359);
ok('before 6:00 no mark', root.text().indexOf('6:00 reached') < 0);
advance(2);
ok('6:00 is marked', root.text().indexOf('6:00 reached') >= 0 && said.indexOf('Six minutes: Task 1 may end now.') >= 0);
advance(100);
eq('7:00 stops the clock', dTimer().textContent, '7:00 / 7:00');
eq('no interval at 7:00', ivs.size, 0);
// hear: no speech synthesis in node -> friendly message
byText(root, 'Hear the question').onclick();
ok('hear without a voice gives a message', root.text().indexOf('cannot read aloud') >= 0);
byText(root, 'Finish').onclick();
ok('finish stage with 8 checks', root.text().indexOf('Step 4 of 4') >= 0 && root.all(e => e.tag === 'input').length === 8);
ok('reached 7 of 7 questions or fewer', /You reached \d of 7 questions/.test(root.text()));
const cbs = root.all(e => e.tag === 'input');
cbs.forEach(c => { c.checked = true; c.onchange(); });
ok('all ticked says top-band behaviour', root.text().indexOf('8 of 8 ticked: that is top-band behaviour.') >= 0);
cbs[0].checked = false; cbs[1].checked = false; cbs[2].checked = false; cbs[3].checked = false; cbs.forEach(c => c.onchange());
ok('four ticked suggests two items to work on', root.text().indexOf('4 of 8 ticked: choose two unticked items') >= 0);
byText(root, 'Same card again').onclick();
ok('same card again goes back to preparation with no statement chosen', root.text().indexOf('Step 2 of 4') >= 0 && root.all(e => e.cls === 'w-tab').every(b => b.attrs['aria-pressed'] === 'false'));
byText(root, 'Choose a different sub-theme').onclick();
ok('back to the offer', root.text().indexOf('Step 1 of 4') >= 0);

// ---- the clock stops itself when the widget is removed or hidden ----
root = build(); byText(root, 'Offer me two sub-themes').onclick();
choicesOf(root)[0].onclick();
byText(root, 'Start the 5 minutes').onclick();
eq('one interval running', ivs.size, 1);
root.isConnected = false; advance(1);
eq('interval cleared when the widget leaves the page', ivs.size, 0);
root = build(); byText(root, 'Offer me two sub-themes').onclick();
choicesOf(root)[1].onclick();
byText(root, 'Start the 5 minutes').onclick();
root.getClientRects = () => []; advance(1);
eq('interval cleared when the widget is hidden', ivs.size, 0);
ok('and it says paused', root.text().indexOf('Paused.') >= 0);
// changing stage stops the clock
root = build(); byText(root, 'Offer me two sub-themes').onclick();
choicesOf(root)[0].onclick();
byText(root, 'Start the 5 minutes').onclick();
byText(root, 'Choose a different sub-theme').onclick();
eq('leaving the preparation stops the clock', ivs.size, 0);

// ---- bad attributes ----
root = build({ theme: '9', cards: '{nope' });
eq('two friendly messages', root.all(e => e.cls === 'w-err').length, 2);
ok('still usable', !!byText(root, 'Offer me two sub-themes'));
root = build({ theme: '4' });
byText(root, 'Offer me two sub-themes').onclick();
ok('theme 4 only: names are theme 4 sub-themes', /The rise of Mussolini|Fascism in WW2|From dictatorship to democracy/.test(root.text()) && root.text().indexOf('Theme 4 only') >= 0);
root = build({ cards: JSON.stringify([mine]) });
byText(root, 'Offer me two sub-themes').onclick();
ok('one custom card: one choice', root.text().indexOf('Only one card is available: Mia.') >= 0);
root = build({ theme: '1', cards: JSON.stringify([mine]) });
ok('theme with no cards says so', root.text().indexOf('There are no cards for that theme.') >= 0);
console.log('ok ' + n + ' checks');

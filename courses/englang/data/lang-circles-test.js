// data/lang-circles-test.js: press every control of lang-circles on a fake DOM and check what the page says.
// Each country in each circle, each person in each circle, the switch between the parts and the end of each part.
// Run from the course folder: node data/lang-circles-test.js
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert');
const { El, reg } = require('./lang-fakedom.js');
eval(fs.readFileSync(path.join(__dirname, '..', 'widgets', 'lang-circles.js'), 'utf8'));

// the usual places, written out by hand
const USUAL = {
  'United Kingdom': 'I', 'United States': 'I', 'Australia': 'I', 'Canada': 'I',
  'India': 'O', 'Nigeria': 'O', 'Singapore': 'O', 'Kenya': 'O', 'Philippines': 'O',
  'China': 'E', 'Japan': 'E', 'South Korea': 'E', 'Netherlands': 'E', 'Brazil': 'E',
  'South Africa': 'IO', 'Jamaica': 'IO'
};
const CIRC = ['Inner', 'Outer', 'Expanding'];
const countries = window.LangCircles, people = window.LangCirclesPeople;
assert.equal(countries.length, 16);
assert.equal(people.length, 5);
countries.forEach(c => assert.equal(c.usual.map(x => x[0]).join(''), USUAL[c.name], c.name));

function make(opts) {
  const root = new El('div');
  reg['lang-circles'](root, opts);
  return root;
}
const vis = e => { let out = e._text; e.kids.forEach(k => { if (typeof k === 'string') out += k; else if (k.style.display !== 'none') out += vis(k); }); return out; };
const buttons = root => {
  const out = [];
  (function walk(e) { if (e.style.display === 'none') return; if (e.tag === 'button') out.push(e); e.kids.forEach(k => k instanceof El && walk(k)); })(root);
  return out;
};
const btn = (root, re) => { const b = buttons(root).filter(x => re.test(x.textContent)); assert(b.length >= 1, 'no button ' + re); return b[0]; };
const has = (root, s) => assert(vis(root).includes(s), 'missing: ' + s + '\n' + vis(root));
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const circleB = (root, c) => btn(root, new RegExp('^(● )?' + c + ' circle$'));

// part 1: every country in every circle
const root = make({ start: 'kachru' });
has(root, '0 of 16 placed');
let good = 0;
countries.forEach((c, i) => {
  CIRC.forEach(circ => {
    btn(root, new RegExp('^(● )?' + esc(c.name) + '(:|$)')).click();
    has(root, 'Where would you place ' + (/^(United|Neth|Phil)/.test(c.name) ? 'the ' : '') + c.name + '?');
    circleB(root, circ).click();
    const ok = USUAL[c.name].includes(circ[0]);
    has(root, c.fact);
    has(root, c.strain);
    if (USUAL[c.name].length > 1) has(root, ok ? 'A choice you can defend' : 'Hard to defend');
    else has(root, ok ? 'Yes: the usual place is the ' + circ + ' circle' : 'You chose ' + circ);
    assert.equal(circleB(root, circ).attrs['aria-pressed'], 'true');
    btn(root, new RegExp('^(● )?' + esc(c.name) + ': ' + circ + (ok ? ' ✓' : ' ✕') + '$'));
  });
});
// the last choice for each was Expanding: only the five Expanding countries are right
has(root, 'All 16 placed, 5 in a usual or defensible circle');
// change every answer to the usual one
countries.forEach(c => { btn(root, new RegExp('^(● )?' + esc(c.name) + ':')).click(); circleB(root, { I: 'Inner', O: 'Outer', E: 'Expanding' }[USUAL[c.name][0]]).click(); });
has(root, 'All 16 placed, 16 in a usual or defensible circle');
// Next country goes on, round the end, and Start again clears
btn(root, /^(● )?Jamaica:/).click();
btn(root, /^Next country$/).click();
has(root, 'Where would you place the United Kingdom?');
btn(root, /^Start again$/).click();
has(root, '0 of 16 placed');
circleB(root, 'Inner').click();
btn(root, /^Next country$/).click();
has(root, 'Where would you place India?');

// switch to part 2 and back
btn(root, /^Go to part 2$/).click();
has(root, 'Person 1 of 5: Femke');
assert(!vis(root).includes('Where would you place'));
btn(root, /^1\. Place the countries$/).click();
has(root, 'Where would you place India?');
btn(root, /^2\. What the model misses$/).click();

// part 2: every person in every circle
const root2 = make({ start: 'people' });
has(root2, 'Person 1 of 5');
people.forEach((p, i) => {
  has(root2, 'Person ' + (i + 1) + ' of 5: ' + p.name);
  CIRC.forEach(circ => {
    circleB(root2, circ).click();
    has(root2, 'You chose ' + circ + '.');
    has(root2, p.lesson);
    has(root2, circ === p.circle ? 'the same as your choice' : 'not your choice');
  });
  has(root2, (i + 1) + ' of 5 people answered');
  if (i < 4) btn(root2, /^Next person$/).click();
});
btn(root2, /^Show the summary$/).click();
people.forEach(p => has(root2, p.name + ': country’s circle ' + p.circle + '; you chose Expanding.'));
btn(root2, /^Hide the summary$/).click();
assert(!vis(root2).includes('Summary'));
btn(root2, /^Show the summary$/).click();
btn(root2, /^Start again$/).click();
has(root2, 'Person 1 of 5');
has(root2, '0 of 5 people answered');
// skipping to the summary without answering
for (let i = 0; i < 4; i++) btn(root2, /^Next person$/).click();
btn(root2, /^Show the summary$/).click();
has(root2, 'you chose nothing yet');

// bad attribute
const bad = make({ start: 'zzz' });
has(bad, 'There is no part called "zzz"');
has(bad, '0 of 16 placed');
const none = make({});
has(none, '0 of 16 placed');
console.log('ok: 16 countries in 3 circles, 5 people in 3 circles, both ends, the switch and bad attributes');

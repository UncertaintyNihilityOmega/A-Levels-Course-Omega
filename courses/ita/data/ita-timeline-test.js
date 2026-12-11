// Test for widgets/ita-timeline.js: the pure functions (date parsing, events, quiz pairs, ticks).
// Run: node data/ita-timeline-test.js   (from the course folder)
'use strict';
const E = require('../widgets/ita-timeline.js');
let n = 0;
function eq(label, got, want) { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { console.error('FAIL ' + label + ': got ' + JSON.stringify(got) + ', want ' + JSON.stringify(want)); process.exit(1); } }
function ok(label, c) { n++; if (!c) { console.error('FAIL ' + label); process.exit(1); } }

// dates
eq('full date', E.parseDate('1922-10-28'), { y: 1922, m: 10, d: 28 });
eq('month only', E.parseDate('1920-09'), { y: 1920, m: 9, d: 0 });
eq('year only', E.parseDate('1946'), { y: 1946, m: 0, d: 0 });
eq('bad month', E.parseDate('1922-13-01'), null);
eq('bad day', E.parseDate('1922-02-30'), null);
eq('leap day 1944', E.parseDate('1944-02-29'), { y: 1944, m: 2, d: 29 });
eq('not a leap day 1943', E.parseDate('1943-02-29'), null);
eq('text', E.parseDate('ottobre'), null);
eq('null', E.parseDate(null), null);
eq('undefined', E.parseDate(undefined), null);
eq('year too small', E.parseDate('12'), null);
eq('too many parts', E.parseDate('1922-10-28-1'), null);

// formats
eq('IT 1 October', E.fmtIt({ y: 1941, m: 10, d: 1 }), '1° ottobre 1941');
eq('IT 28 October', E.fmtIt({ y: 1922, m: 10, d: 28 }), '28 ottobre 1922');
eq('IT month', E.fmtIt({ y: 1920, m: 9, d: 0 }), 'settembre 1920');
eq('IT year', E.fmtIt({ y: 1946, m: 0, d: 0 }), '1946');
eq('EN date', E.fmtEn({ y: 1922, m: 10, d: 28 }), '28 October 1922');
eq('EN month', E.fmtEn({ y: 1921, m: 11, d: 0 }), 'November 1921');

// events string
const p = E.parseEvents('1925-01-03 ~ Il discorso ~ The speech | 1922-10-28 ~ La marcia ~ The march | rubbish | 1924-02-31 ~ x ~ y | 1920 ~ Solo Italiano');
eq('good events', p.events.length, 2);
eq('bad events', p.bad, 3);
eq('sorted by date', p.events.map(e => e.y), [1922, 1925]);
eq('empty string', E.parseEvents('').events.length, 0);
eq('null string', E.parseEvents(null).bad, 0);
eq('only separators', E.parseEvents(' |  | ').bad, 0);

// built-in list
const all = E.parseEvents(E.BUILTIN.join(' | '));
eq('every built-in event parses', all.bad, 0);
eq('built-in count is 35', all.events.length, 35);
ok('25 to 35 events', all.events.length >= 25 && all.events.length <= 35);
eq('built-in list is already in date order', E.BUILTIN.map(s => s.split(' ~ ')[0]), E.BUILTIN.map(s => s.split(' ~ ')[0]).slice().sort());
ok('every caption has Italian and English', all.events.every(e => e.it && e.en && e.it !== e.en));
const def = E.inRange(all.events, 1919, 1957);
eq('default range drops only the 1918 event', def.length, 34);
eq('rise range 1918-1925', E.inRange(all.events, 1918, 1925).length, 15);
eq('regime range 1925-1939', E.inRange(all.events, 1925, 1939).length, 10);
eq('war range 1939-1943', E.inRange(all.events, 1939, 1943).length, 7);
eq('empty range', E.inRange(all.events, 1800, 1810).length, 0);

// comparable
ok('different years', E.comparable({ y: 1920, m: 0, d: 0 }, { y: 1921, m: 0, d: 0 }));
ok('same year, no month', !E.comparable({ y: 1921, m: 0, d: 0 }, { y: 1921, m: 5, d: 1 }));
ok('same month different day', E.comparable({ y: 1922, m: 10, d: 28 }, { y: 1922, m: 10, d: 31 }));
ok('same month, one has no day', !E.comparable({ y: 1920, m: 9, d: 0 }, { y: 1920, m: 9, d: 3 }));
ok('different months', E.comparable({ y: 1920, m: 9, d: 0 }, { y: 1920, m: 10, d: 3 }));
ok('same day', !E.comparable({ y: 1920, m: 9, d: 3 }, { y: 1920, m: 9, d: 3 }));

// quiz pairs
const r = E.makeRng(42);
for (let i = 0; i < 300; i++) {
  const pr = E.pickPair(def, r);
  ok('pair exists', !!pr);
  ok('pair comparable', E.comparable(pr.a, pr.b));
  ok('answer matches order', pr.firstIsA === (E.key(pr.a) < E.key(pr.b)));
}
eq('no pair from one event', E.pickPair([def[0]], r), null);
eq('no pair from none', E.pickPair([], r), null);
eq('no pair when nothing is comparable', E.pickPair([{ y: 1921, m: 0, d: 0 }, { y: 1921, m: 3, d: 2 }], r), null);
const a1 = E.pickPair(def, E.makeRng(7)), a2 = E.pickPair(def, E.makeRng(7));
eq('same seed, same pair', [a1.a.it, a1.b.it], [a2.a.it, a2.b.it]);
const seen = {}; for (let i = 0; i < 200; i++) { const pr = E.pickPair(def, r); seen[pr.firstIsA] = 1; }
ok('A and B are both sometimes first', seen.true && seen.false);

// axis
eq('tick step 8 years', E.tickStep(8), 1);
eq('tick step 39 years', E.tickStep(39), 5);
eq('tick step 100 years', E.tickStep(100), 20);
eq('tick step huge', E.tickStep(1000), 50);
ok('frac increases with date', E.frac({ y: 1922, m: 10, d: 28 }) < E.frac({ y: 1922, m: 10, d: 31 }));
ok('frac stays inside the year', E.frac({ y: 1922, m: 12, d: 31 }) < 1923);

// attributes
eq('default year', E.readYear(undefined, 1919), { value: 1919, ok: true });
eq('empty year', E.readYear('', 1919), { value: 1919, ok: true });
eq('good year', E.readYear('1925', 1919), { value: 1925, ok: true });
eq('bad year text', E.readYear('abc', 1919), { value: 1919, ok: false });
eq('bad year short', E.readYear('25', 1919), { value: 1919, ok: false });
eq('bad year float', E.readYear('19.5', 1919), { value: 1919, ok: false });
console.log('ok (' + n + ' checks)');

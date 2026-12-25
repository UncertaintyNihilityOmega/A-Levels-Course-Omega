// data/lang-ngram-test.js: press every control of lang-ngram on a fake DOM and check numbers against independent code.
// Run from the course folder: node data/lang-ngram-test.js
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert');
const { El, reg, sliders, canvases } = require('./lang-fakedom.js');
eval(fs.readFileSync(path.join(__dirname, '..', 'widgets', 'lang-ngram.js'), 'utf8'));
const T = window.LangNgramTest;
const YEARS = []; for (let y = 1700; y <= 2020; y += 5) YEARS.push(y);

// independent moving average: prefix sums
function avg(v, n) {
  const p = [0]; v.forEach(x => p.push(p[p.length - 1] + x));
  return v.map((_, i) => { const a = Math.max(0, i - n), b = Math.min(v.length, i + n + 1); return (p[b] - p[a]) / (b - a); });
}
const pmOf = v => v * 0.00001 * 10000;
const raw = set => T.SERIES[set].map(s => s[1]);
for (const set of Object.keys(T.SERIES)) for (const s of T.SERIES[set]) {
  assert.equal(s[1].length, 65, set + s[0]);
  for (const n of [0, 1, 3, 10]) T.smooth(s[1], n).forEach((x, i) => assert(Math.abs(x - avg(s[1], n)[i]) < 1e-9, 'smoothing ' + n));
}

// the accurate statements are true of the raw series (and the sets are what the statements say)
const cross = (a, b) => YEARS.filter((y, i) => i && (a[i - 1] - b[i - 1]) * (a[i] - b[i]) < 0);
const peak = v => YEARS[v.indexOf(Math.max(...v))];
{
  const [td, tdh, t] = raw('today');
  assert(td[0] > tdh[0] && td[64] < td[0] / 10, 'to day fades');
  assert(peak(tdh) >= 1910 && peak(tdh) <= 1930 && tdh[64] > 0 && tdh[64] < Math.max(...tdh) / 5, 'to-day rises and falls');
  const x = cross(t, tdh); assert(x.length && x[x.length - 1] > 1935 && x[x.length - 1] <= 1960, 'today overtakes mid-century ' + x);
  assert(t[60] * 0.00001 > 0.008 && t[60] * 0.00001 < 0.011, 'the 96 per cent misreading is about 0.0096 per cent');
}
{
  const [sh, wi, go] = raw('shall');
  assert(wi.every((v, i) => v > sh[i]), 'will above shall');
  assert(sh[YEARS.indexOf(2020)] < sh[YEARS.indexOf(1850)] / 4, 'shall falls');
  const x = cross(go, sh); assert(x.length && x[x.length - 1] > 1975 && x[x.length - 1] <= 2005, 'going to passes shall ' + x);
  assert(go.every((v, i) => v < wi[i]));
}
{
  const [up, un, on] = raw('upon');
  assert(up[64] < up[0] / 5 && up[64] > 0 && un[64] < un[0] / 10 && un[64] > 0 && on[0] < 50 && on[64] > 20 * on[0]);
  const x = cross(on, un); assert(x.length && x[x.length - 1] >= 1950 && x[x.length - 1] <= 2000, 'onto passes unto ' + x);
  assert(Math.abs(up[0] * 0.00001 - 0.25) < 0.03);
}

const text = () => root.textContent;
let root;
const boxes = () => root.find(e => e.tag === 'input' && e.attrs.type === 'checkbox');
const tabs = () => root.find(e => e.tag === 'button' && e.attrs.class === 'w-tab');
const says = () => root.find(e => e.tag === 'button' && /btn-sec/.test(e.attrs.class));
const slider = start => sliders.filter(s => s.label.startsWith(start)).pop();
const line = word => root.find(e => e.tag === 'p' && e.textContent.startsWith(word + ': in '))[0];
const tick = (i, v) => { const b = boxes()[i]; b.checked = v; b.onchange(); };

for (const set of ['today', 'shall', 'upon']) {
  sliders.length = 0; canvases.length = 0;
  root = new El('div'); reg['lang-ngram'](root, { set });
  assert(text().includes('Invented data'), 'banner');
  const words = T.SERIES[set].map(s => s[0]);
  const c = canvases[0];
  assert(c.texts.some(t => t.endsWith('%')), 'axis labels');
  c.zero();
  assert(c.describe().includes(words[0]) && /starts at .*highest in \d{4}.*ends at/.test(c.describe()), c.describe());
  // readouts at the default year against independent numbers
  words.forEach((w, i) => {
    const v = raw(set)[i][YEARS.indexOf(1900)];
    assert(line(w).textContent.includes('about ' + (pmOf(v) >= 100 ? Math.round(pmOf(v)) : Number(pmOf(v).toFixed(pmOf(v) >= 10 ? 0 : 1))) + ' per million'), w + ' ' + line(w).textContent);
    assert(line(w).textContent.includes('Highest in ' + peak(raw(set)[i])), 'peak ' + line(w).textContent);
  });
  // each word off and on
  for (let i = 0; i < 3; i++) {
    tick(i, false);
    assert(!line(words[i]), 'unticked word still shown');
    tick(i, true);
    assert(line(words[i]));
  }
  for (let i = 0; i < 3; i++) tick(i, false);
  assert(text().includes('Tick at least one word'));
  c.redraw();
  assert.equal(c.describe(), 'No words ticked.');
  for (let i = 0; i < 3; i++) tick(i, true);
  // smoothing 0 and 10 against the separate moving average
  for (const n of [10, 0]) {
    slider('Smoothing').move(n);
    words.forEach((w, i) => {
      const v = avg(raw(set)[i], n)[YEARS.indexOf(1900)];
      const pm = pmOf(v), s = pm >= 100 ? String(Math.round(pm)) : String(Number(pm.toFixed(pm >= 10 ? 0 : 1)));
      assert(line(w).textContent.includes('about ' + s + ' per million'), 'smoothed ' + n + ' ' + w + ' ' + s + ' ' + line(w).textContent);
      assert(line(w).textContent.includes('Highest in ' + peak(avg(raw(set)[i], n))), 'smoothed peak');
    });
  }
  // the sliders crossed over, both ways, and equal
  slider('First').move(2000); slider('Last').move(1800);
  assert(text().includes('sliders crossed'), 'crossed note');
  assert(text().includes('Years 1800 to 2000'), text());
  slider('First').move(2020); slider('Last').move(2020);
  assert(text().includes('at least 20 years') && text().includes('Years 2000 to 2020'));
  slider('First').move(1700); slider('Last').move(2020);
  slider('Year to read').move(1700);
  slider('First').move(1900);
  assert(text().includes('outside the window') && line(words[0]).textContent.includes('in 1900'), 'reading year clamp');
  slider('First').move(1700);
  // crossing text against an independent scan
  for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
    const p = root.find(e => e.tag === 'p' && e.textContent.startsWith(words[i] + ' and ' + words[j] + ':'))[0];
    const x = cross(raw(set)[i], raw(set)[j]);
    if (!x.length) assert(p.textContent.includes('do not cross'), p.textContent);
    else {
      const got = p.textContent.match(/\d{4}/g).map(Number);
      const want = x.length > 1 ? [x[0], x[x.length - 1]] : x;
      if (x.length > 1) assert(p.textContent.includes('cross ' + x.length + ' times'), p.textContent);
      assert.equal(got.length, want.length, p.textContent + ' ' + x);
      got.forEach((y, k) => assert(y <= want[k] && y >= want[k] - 5, y + ' vs ' + want[k]));
    }
  }
  // every statement, right and wrong
  const n = says().length; assert.equal(n, 3);
  let right = 0;
  for (let i = 0; i < 3; i++) {
    const before = text();
    says()[i].click();
    assert.notEqual(text(), before);
    const good = T.SAY[set][i][1];
    assert(text().includes((good ? '✓ Accurate. ' : '✗ Not this one. ') + T.SAY[set][i][2]));
    assert.equal(says().filter(b => b.getAttribute('aria-pressed') === 'true').length, 1);
    if (good) right++;
  }
  assert.equal(right, 1);
}
// the tabs switch sets
sliders.length = 0; canvases.length = 0;
root = new El('div'); reg['lang-ngram'](root, { set: 'today' });
tabs()[1].click();
assert(line('shall') && !line('to day') && tabs()[1].getAttribute('aria-pressed') === 'true' && boxes().length === 3);
tabs()[2].click(); assert(line('onto'));
tabs()[0].click(); assert(line('today'));
root = new El('div'); reg['lang-ngram'](root, {}); assert(line('today'), 'no data-set');
root = new El('div'); reg['lang-ngram'](root, { set: 'x' }); assert(text().includes('no set called "x"'));
console.log('ok lang-ngram: all controls pressed; smoothing, peaks, crossings and statements match independent code');

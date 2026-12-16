// data/lat_verb_test.js: node data/lat_verb_test.js  tests the logic of widgets/lat-verb.js (parsing, splitting, English, readings)
const assert = require('assert');
const path = require('path');
const core = require(path.join(path.dirname(__dirname), 'widgets', 'lat-verb.js'));
const D = core.DATA.verbs;
let n = 0, boxes = {};
const all = { verbs: 'amo,moneo,rego,capio,audio', tenses: 'pres,impf,fut,perf,plup,futp', voice: 'act,pass', mood: 'ind,subj' };
const cfg = core.parseOpts(all);
assert.strictEqual(cfg.bad.length, 0); assert.strictEqual(cfg.combos.length, 20); // 12 indicative + 8 subjunctive
Object.keys(D).forEach(function (k) {
  const v = D[k];
  cfg.combos.forEach(function (c) {
    for (let i = 0; i < 6; i++) {
      const form = core.formsOf(v, c.key)[i];
      const parts = core.split(v, c.t, c.m, c.v, i);
      assert.strictEqual(parts.map(function (p) { return p.t; }).join(''), form.replace(' ', ''), k + ' ' + c.key + ' ' + i + ' ' + form);
      parts.forEach(function (p) { assert(p.t.length > 0 && p.l.length > 0, 'empty piece in ' + form); });
      if (parts.length === 1) throw new Error('not split: ' + form + ' ' + c.key);
      boxes[parts.length] = (boxes[parts.length] || 0) + 1;
      const en = core.english(v, c.t, c.m, c.v, i);
      assert(!/undefined|NaN/.test(JSON.stringify(en)), form);
      assert(en.main || en.note, form);
      const shown = core.strip(form);
      const r = core.readings(v, cfg.combos, shown, false);
      assert(r.some(function (x) { return x.i === i && x.c.key === c.key; }), 'own reading missing: ' + form);
      const r2 = core.readings(v, cfg.combos, form, true);
      assert(r2.some(function (x) { return x.i === i && x.c.key === c.key; }) && r2.length <= r.length);
      assert(core.check({ read: r }, i, c.t, c.v, c.m).right);
      core.describe(r[0], cfg);
      n++;
    }
  });
});
// the samples used in the chapter
const R = D.rego, M = D.moneo;
const txt = function (parts) { return parts.map(function (p) { return p.t; }); };
assert.deepStrictEqual(txt(core.split(M, 'imp', 'ind', 'act', 3)), ['mon', 'ē', 'bā', 'mus']);
assert.deepStrictEqual(txt(core.split(R, 'fut', 'ind', 'act', 5)), ['reg', 'e', 'nt']);
assert.deepStrictEqual(txt(core.split(D.amo, 'fut', 'ind', 'act', 1)), ['am', 'ā', 'bi', 's']);
assert.deepStrictEqual(txt(core.split(D.amo, 'fut', 'ind', 'act', 0)), ['am', 'ā', 'b', 'ō']);
assert.deepStrictEqual(txt(core.split(D.amo, 'pres', 'ind', 'act', 0)), ['am', 'ō']);
assert.strictEqual(core.english(D.amo, 'imp', 'ind', 'act', 3).main, 'we were loving');
assert.strictEqual(core.english(D.rego, 'fut', 'ind', 'act', 2).main, 'he/she/it will rule');
assert.strictEqual(core.english(D.capio, 'perf', 'ind', 'pass', 5).main, 'they were taken');
const c3 = core.parseOpts({ verbs: 'rego', tenses: 'pres,fut', voice: 'act', mood: 'ind' });
assert.strictEqual(core.readings(R, c3.combos, 'regent', false).length, 1);
assert.strictEqual(core.readings(D.amo, core.parseOpts({}).combos, 'amat', false).length, 1);
// the attributes
assert.strictEqual(core.parseOpts({}).combos.length, 3);
assert.strictEqual(core.parseOpts({ 'data-tenses': 'impf', 'data-verbs': 'amō' }).combos.length, 1);
const bad = core.parseOpts({ verbs: 'xyz', tenses: 'later', voice: 'middle', mood: 'opt' });
assert(bad.bad.length === 4 && bad.verbs.length === 0 && bad.combos.length === 0);
assert.strictEqual(core.parseOpts({ tenses: 'fut', mood: 'subj' }).combos.length, 0);       // no future subjunctive
assert.strictEqual(core.parseOpts({ tenses: 'pres,impf,perf,plup', mood: 'subj' }).combos.length, 4);
assert.strictEqual(core.parseOpts({ tenses: ' ', verbs: '', voice: '', mood: '' }).combos.length, 3);
for (let k = 0; k < 300; k++) { const t = core.makeTask(cfg, k % 2 === 0, null); assert(t.read.length > 0 && t.shown.length > 0); }
assert(core.makeTask(core.parseOpts({ verbs: 'amo', tenses: 'pres' }), false, null).shown);
console.log('ok lat-verb: ' + n + ' forms split, English and readings tested; pieces per form', JSON.stringify(boxes));

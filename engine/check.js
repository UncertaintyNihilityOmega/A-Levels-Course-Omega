// check.js — validates the whole project without writing anything.
//   node engine/check.js              errors for everything + a checklist summary per course
//   node engine/check.js math core    details for some courses (core = Organizer chapters)
//   node engine/check.js --py         also run every courses/*/checks/*.py (several at a time)
//   node engine/check.js --py math    the same, but only the number checks of the named courses
'use strict';
const path = require('path');
const fs = require('fs');
const { buildSite } = require('./site');
const os = require('os');
const { spawn } = require('child_process');
const { loadCore, loadCourse, runPython } = require('./util');
const { lintChapter } = require('./lint');

const ROOT = path.join(__dirname, '..');
const args = process.argv.slice(2);
const runPy = args.includes('--py');
const only = args.filter(a => !a.startsWith('--'));
const { core, sources: coreSources } = loadCore(path.join(ROOT, 'core'));
const courses = fs.readdirSync(path.join(ROOT, 'courses')).filter(d => fs.existsSync(path.join(ROOT, 'courses', d, 'course.json')))
  .map(d => loadCourse(path.join(ROOT, 'courses', d)));
const sources = [...coreSources, ...courses].sort((a, b) => core.order.indexOf(a.id) - core.order.indexOf(b.id));
const res = buildSite(sources, { order: core.order, formulaSheets: core.formulaSheets, linkSheets: core.linkSheets, assets: require('./assets'), write: false });

/** run python scripts a few at a time (half the processors); results in the order given. A script has 3 minutes: they
 *  share the machine, so a slow one must not fail only because others run beside it. */
function runAll(jobs) {
  const exe = jobs.length ? runPython(['-c', '']).exe : null;
  const out = new Array(jobs.length);
  let next = 0;
  const env = { ...process.env, PYTHONUTF8: '1', PYTHONIOENCODING: 'utf-8' };
  const one = () => new Promise((done) => {
    const i = next++;
    if (i >= jobs.length) return done(false);
    if (!exe) { out[i] = { ok: false, out: 'Python not found' }; return done(true); }
    const p = spawn(exe, [jobs[i].file], { cwd: jobs[i].cwd, env, timeout: 180000 });
    let text = '';
    p.stdout.on('data', d => { text += d; });
    p.stderr.on('data', d => { text += d; });
    p.on('error', e => { out[i] = { ok: false, out: String(e.message) }; done(true); });
    p.on('close', (code, signal) => { out[i] = out[i] || { ok: code === 0, out: signal ? 'stopped after 3 minutes' : text }; done(true); });
  });
  const worker = async () => { while (await one()); };
  return Promise.all(Array.from({ length: Math.max(2, Math.floor(os.cpus().length / 2)) }, worker)).then(() => out);
}

(async () => {
let bad = res.errors.length;
const rows = [], jobs = [];
for (const s of sources) {
  const group = s.kind === 'core' ? 'core' : s.id;
  const chs = res.chapters.filter(c => c.src === s); // by source file (core about.<c> pages show in a course section)
  let notes = 0;
  const row = { pyRun: 0, pyFail: 0 };
  const detail = [];
  for (const c of chs) {
    const text = s.files.find(f => f.name === c.file).text;
    const check = s.dir ? path.join(s.dir, 'checks', c.id + '.py') : null;
    const L = lintChapter(c, text, { course: s.id, hasCheck: check ? fs.existsSync(check) : undefined });
    bad += L.errors.length;
    notes += L.notes.length;
    for (const e of L.errors) res.errors.push(`[${c.id}] ${e}`);
    if (L.notes.length) detail.push(`  ${c.id}: ${L.notes.join('; ')}`);
    if (runPy && check && fs.existsSync(check) && (!only.length || only.includes(s.id))) { row.pyRun++; jobs.push({ id: c.id, file: check, cwd: s.dir, row }); }
  }
  rows.push(Object.assign(row, { id: s.id, group, n: chs.length, p: s.chapters.length, notes, detail }));
}
(await runAll(jobs)).forEach((r, k) => {
  if (r.ok) return;
  const { id, row } = jobs[k];
  row.pyFail++; bad++;
  res.errors.push(`[${id}] checks/${id}.py failed: ${r.out.trim().split('\n').slice(-2).join(' | ')}`);
});
for (const r of rows) r.py = runPy && r.pyRun ? `${r.pyRun - r.pyFail}/${r.pyRun} py ok` : '';

console.log('section   written  checklist notes' + (runPy ? '  python checks' : ''));
for (const r of rows) console.log(`${r.id.padEnd(9)} ${String(r.n).padStart(3)}/${String(r.p).padEnd(4)} ${String(r.notes).padStart(6)}${runPy ? '           ' + r.py : ''}`);
for (const r of rows) if (only.includes(r.id) || only.includes(r.group)) { console.log(`\n${r.id} checklist:`); console.log(r.detail.join('\n') || '  (nothing)'); }
if (res.errors.length) { console.log(`\n${res.errors.length} ERROR(S):`); for (const e of res.errors.slice(0, 150)) console.log(' - ' + e); }
else console.log('\n0 errors');
if (args.includes('--warn')) for (const w of res.warnings) console.log(' · ' + w);
process.exit(bad ? 1 : 0);
})();

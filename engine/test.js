// test.js — engine self-test: builds a tiny in-memory course and checks what the engine must keep doing.
//   node engine/test.js        exit 1 if any check fails (run in CI before the real build)
// It guards the 380+ written chapters against an engine change that silently alters every page.
'use strict';
const { buildSite } = require('./site');
const { lintChapter } = require('./lint');
const assets = require('./assets');
const { staticPages } = require('./pages');

let fails = 0, n = 0;
function ok(cond, what) { n++; if (!cond) { fails++; console.log(' FAIL ' + what); } }

const ONE = `@chapter tst.one
@title Forces and motion
@level as
@paper P1
@time 2 hours
@summary A test chapter.

:::why
Why it matters.
:::

Speed is \\(v = \\dfrac{s}{t}\\) and water is \\(\\ce{H2O}\\). See [the second chapter](#tst.two), the
[old name](#tst.old), a [planned chapter](#tst.three) and [its section](#tst.two--more).

:::def Velocity
The rate of change of displacement.
:::

:::key Speed
\\[v = \\frac{s}{t}\\]
:::

:::eg [2 marks] Find the speed
\\(v = 10 / 2\\) [M1]

\\(v = 5\\,\\mathrm{m\\,s^{-1}}\\) [A1]
:::

:::try Practice
Q: [3 marks] (#tst.two) Solve \\(2x = 6\\).
H: Divide both sides by 2.
A: \\(2x = 6\\) [M1] so \\(x = 3\\) [A1] [A1]
Q: What is \\(1 + 1\\)?
A: 2
:::

:::quiz Check
? Which is a vector?
- speed
+ velocity
- mass
> Velocity has a direction.
:::

:::html
<div class="widget" data-w="tst-missing"></div>
<svg viewBox="0 0 10 10" role="img" aria-label="A dot"><circle cx="5" cy="5" r="2" class="f-ink"/></svg>
:::

:::recap
- One point.
:::

Next: [More](#tst.two)
`;
const TWO = `@chapter tst.two
@title More
@level as
@paper P1
@time 1 hour
@summary Second test chapter.

## More

Text with a < sign and an & sign.
`;
const course = (files, extra) => Object.assign({
  id: 'tst', kind: 'course', title: 'Test', short: 'Test', code: '0000', desc: 'd', json: { papers: [{ id: 'P1', title: 'Paper 1', chapters: ['tst.one', 'tst.two'] }] },
  chapters: [{ id: 'tst.one', title: 'Forces and motion', group: 'A' }, { id: 'tst.two', title: 'More', group: 'A' }, { id: 'tst.three', title: 'Planned', group: 'B' }],
  aliases: { 'tst.old': 'tst.two' }, files, widgets: ''
}, extra || {});
const build = (files, opts, extra) => buildSite([course(files, extra)], Object.assign({ order: ['tst'], assets }, opts || {}));

// ---------- a good course ----------
const res = build([{ name: 'tst.one.md', text: ONE }, { name: 'tst.two.md', text: TWO }], { issues: 'https://github.com/o/r/issues' });
const index = res.files['index.html'] || '', chunk = res.files['c/tst.js'] || '', pageOne = res.files['c/tst/tst.one.js'] || '', searchFile = res.files['c/tst.search.js'] || '';
const one = res.written.get('tst.one');
ok(res.errors.length === 0, 'good course builds with no errors: ' + res.errors.join(' | '));
ok(res.chapters.length === 2 && res.stats.planned === 3, 'two chapters written of three planned');
ok(!!one && /<math/.test(one.html) && !/\\\(|\\\[/.test(one.html), 'maths becomes MathML, no raw \\( left');
ok(/<a href="#tst\.two">the second chapter<\/a>/.test(one.html), 'link to a written chapter');
ok(/<a href="#tst\.two">old name<\/a>/.test(one.html), 'alias link is rewritten');
ok(/<span class="soon"[^>]*>planned chapter<\/span>/.test(one.html), 'link to a planned chapter is plain text');
ok(/<a href="#tst\.two--more">its section<\/a>/.test(one.html), 'section link keeps its anchor');
ok(/data-marks="3"/.test(one.html) && /data-rev="tst\.two"/.test(one.html), 'try question carries marks and its revise chapter');
ok(/Revise: More/.test(one.html), 'revise link shows the chapter title');
ok(res.stats.quiz === 1 && res.stats.glossary === 1, 'one quiz question and one glossary term collected');
ok(/ZTA\.chunk\("tst"/.test(chunk) && !/c-tst\.one/.test(chunk), 'the course base file has quiz and key terms, no chapter');
ok(/^ZTA\.page\("tst", "tst\.one", "/.test(pageOne) && /id=\\"c-tst\.one\\"/.test(pageOne) && !/c-tst\.two/.test(pageOne), 'each course chapter has its own file');
const rows = JSON.parse((searchFile.match(/^ZTA\.searchData\("tst", (.*)\);\s*$/) || [0, '[]'])[1]);
ok(rows.length === 2 && rows[0][0] === 'tst.one' && /Speed is/.test(rows[0][2]) && !/[<>]|\\dfrac/.test(rows[0][2]), 'search file has each chapter as plain text (no tags, no LaTeX source)');
ok(rows[1][1].length === 1 && rows[1][1][0][0] === 'tst.two--more' && /a < sign and an & sign/.test(rows[1][2]), 'search file has headings, and entities decoded');
const P = staticPages(res, { css: 'body{}', homepage: 'https://example.org/site' });
ok(/<link rel="canonical" href="https:\/\/example\.org\/site\/p\/tst\.one\.html">/.test(P['p/tst.one.html'] || ''), 'static page has its canonical URL');
ok(/<a href="tst\.two\.html">the second chapter<\/a>/.test(P['p/tst.one.html']) && /<a href="tst\.two\.html#tst\.two--more">its section<\/a>/.test(P['p/tst.one.html']), 'static page links go to static pages');
ok(/index\.html#tst\.one"/.test(P['p/tst.one.html']) && !/class="quiz"/.test(P['p/tst.one.html']), 'static page links into the guide and replaces the quiz');
ok((P['sitemap.xml'].match(/<loc>/g) || []).length === 4 && /p\/index\.html/.test(P['sitemap.xml']), 'sitemap lists the site, the chapter list and each chapter');
ok(!('sitemap.xml' in staticPages(res, { css: '' })), 'no sitemap without a public URL');
ok(!/id="c-tst\.one"/.test(index), 'course chapters are not in index.html');
ok(/window\.GUIDE=\{/.test(index) && /"tst\.one":\{/.test(index), 'index.html carries the navigation data');
ok(/data-nav="tst\.one"/.test(index), 'sidebar lists the chapter');
ok(/issues\/new\?title=%5Btst\.one%5D/.test(pageOne), 'report-a-mistake link names the chapter');
ok(res.warnings.some(w => /tst-missing/.test(w)), 'unregistered widget is a warning');
ok(!/<script>[^]*<\/script>[^]*\u2028/.test(index), 'no raw line separators in the data');
const q = Object.values(JSON.parse((chunk.match(/"quiz":(\{.*\}),"gloss"/) || [0, '{}'])[1]))[0] || {};
ok(q.a === 1 && q.o && q.o.length === 3 && q.c === 'tst.one', 'quiz answer index and chapter are right');
{
  // the options of a quiz are shuffled on the page, except where the explanation names an option by its place
  const { createRenderer } = require('./lib');
  const kept = (e) => { const r = createRenderer(); r.renderFile(`@chapter t.q\n@title T\n@level as\n\n:::quiz\n? Q\n- a\n+ b\n- c\n> ${e}\n:::\n`, 't', 't.q.md'); return r.st.QUIZ[0].f === 1; };
  ok(['The last option is a volume.', 'The first two are passive and the third is natural.', 'Only the third compares.', 'Option B is reversed.'].every(kept), 'quiz options keep their order when the explanation names one by its place');
  ok(!['The first festival ran in 1951.', 'The other three protect species.', 'The second law is about disorder.'].some(kept), 'other quiz options are shuffled');
}
const L = lintChapter(one, ONE, { course: 'tst', hasCheck: true });
ok(L.errors.length === 0, 'good chapter lints clean: ' + L.errors.join(' | '));
ok(/"tst\.one":\{[^}]*"q":1/.test(index) && !/"tst\.two":\{[^}]*"q":/.test(index), 'navigation data counts each chapter\'s quiz questions (spaced re-testing)');
ok(/id="tocBtn"/.test(index) && /id="sheetToc"/.test(index) && /id="readProg"/.test(index), 'the shell has the "On this page" button, sheet and reading progress line');
// a try question that reuses a worked example's numbers is a checklist note
const REUSE = ONE.replace(':::eg [2 marks] Find the speed', ':::eg [2 marks] A car of mass 1200 kg travels 450 m in 36 s. Find the speed')
  .replace('Q: What is \\(1 + 1\\)?', 'Q: A car of mass 1200 kg travels 450 m in 36 s. Find its speed.');
const reuseNotes = (text) => lintChapter(build([{ name: 'tst.one.md', text }, { name: 'tst.two.md', text: TWO }]).written.get('tst.one'), text, { course: 'tst', hasCheck: true }).notes.filter(x => /reuses the numbers/.test(x));
ok(reuseNotes(REUSE).length === 1 && /1200, 450, 36/.test(reuseNotes(REUSE)[0]), 'a try question with a worked example\'s numbers gets a note');
ok(reuseNotes(REUSE.replace('travels 450 m in 36 s. Find its', 'travels 520 m in 36 s. Find its')).length === 0 && reuseNotes(ONE).length === 0, 'changed numbers get no note');

// lines of working and bars over letters
const working = [...build([{ name: 'tst.one.md', text: ONE.replace('Why it matters.', 'Why it matters.\n\nLine 1: \\(\\bar x = 2\\)\nLine 2: \\(y = 3\\)') }, { name: 'tst.two.md', text: TWO }]).written.values()].map(c => c.html || '').join('');
ok(/<p>Line 1: [^]*?<\/p>\s*<p>Line 2: /.test(working), 'consecutive "Line n:" lines are separate paragraphs');
ok(/<mover><mi>x<\/mi><mo scriptlevel="0">\u00af<\/mo><\/mover>/.test(working) && !/\u02c9/.test(working), 'a bar over a letter is the maths font\'s macron, clear of the letter');

// ---------- things that must be errors ----------
const errs = (text, name) => { const r = build([{ name: name || 'tst.one.md', text }, { name: 'tst.two.md', text: TWO }]); const c = r.written.get('tst.one'); return r.errors.concat(c ? lintChapter(c, text, { course: 'tst', hasCheck: true }).errors : []).join(' | '); };
ok(/unknown chapter/.test(errs(ONE.replace('#tst.three', '#tst.nowhere'))), 'link to an unknown id is an error');
ok(/marks: a try question says \[3 marks\]/.test(errs(ONE.replace('[A1] [A1]', '[A1]'))), 'try marks that do not add up are an error');
ok(/marks: worked example/.test(errs(ONE.replace('[M1]\n', '\n'))), 'worked-example marks that do not add up are an error');
ok(/role="img"/.test(errs(ONE.replace(' role="img" aria-label="A dot"', ''))), 'an unlabelled SVG is an error');
ok(/never colours/.test(errs(ONE.replace('class="f-ink"', 'fill="red"'))), 'a coloured SVG is an error');
{
  const { createRenderer, sumMarks, splitMarks } = require('./lib');
  ok(sumMarks('[M1] [AO1] [L4] [A1]') === 2, 'objective and level tokens are not marks');
  ok(splitMarks('[AO2 AO4]') === '[AO2] [AO4]', 'objective tokens written together are split');
  const html = createRenderer().renderFile('@chapter t.x\n@title T\n@level as\n\n:::eg A\nGood point. [AO1 L4]\n\nSum. [M1]\n:::\n\n:::text Text A\nOne.\n\nTwo.\n:::\n', 't', 't.x.md').chapters[0].html;
  ok(/mk-o">AO1<\/span><span class="mk mk-o">L4</.test(html) && /mk mk-M">M1</.test(html), 'objective tokens sit in the examiner margin beside marks');
  ok(/co-text/.test(html), 'a source text block');
}
ok(/rename it/.test(errs(ONE, 'wrong.md')), 'a file not named after its chapter is an error');
ok(/must start with "tst\."/.test(build([], {}, { chapters: [{ id: 'other.one', title: 'x' }] }).errors.join(' | ')), 'a chapter id outside its course is an error');
ok(/alias .* unknown id/.test(build([], {}, { aliases: { 'tst.old': 'tst.none' } }).errors.join(' | ')), 'an alias to an unknown id is an error');

console.log(fails ? `\n${fails} of ${n} engine checks FAILED` : `engine self-test: ${n} checks ok`);
process.exit(fails ? 1 : 0);

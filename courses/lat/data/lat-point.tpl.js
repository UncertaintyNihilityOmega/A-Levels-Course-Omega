/* Widget lat-point (package P14): build one point of a 15-mark answer, step by step: Quote · Translate · Name · Explain · Link.
   TEMPLATE: data/lat_point_build.py fills in DATA and writes widgets/lat-point.js. Edit this file, not the generated one.
   The reader (1) picks a phrase to quote from a short Latin passage, (2) chooses how to name the feature, (3) what it does here, (4) the link to the question.
   Each choice has three options (strong, weak but true, wrong). The paragraph is assembled live and rated in words; a wrong or weak choice says why.
   "See a strong version" shows the best paragraph for the quotation chosen.
   Attributes: data-set="start" (also prose, verse; default start) · data-start="2" (the passage to open at, counted from 1).
   start = passages that are not set texts; prose and verse = lines of the set texts, with the same method. Used in lat.l.commentary (start) and the set-text chapters (prose, verse). */
(function () {
  'use strict';
  const DATA = /*DATA*/null;
  const SETS = ['start', 'prose', 'verse'];

  function pick(opts, name) { if (!opts) return undefined; return opts[name] !== undefined ? opts[name] : opts['data-' + name]; }
  function parseOpts(opts) {
    const bad = [], raw = pick(opts, 'set');
    let set = String(raw == null ? 'start' : raw).toLowerCase().replace(/\s+/g, '');
    if (!DATA.sets[set]) { if (set !== '') bad.push('set=' + set); set = 'start'; }
    const items = DATA.sets[set];
    const rs = pick(opts, 'start');
    let start = parseInt(rs, 10);
    if (!(start >= 1 && start <= items.length)) { if (rs != null && String(rs).trim() !== '') bad.push('start=' + rs); start = 1; }
    return { set: set, items: items, start: start - 1, bad: bad };
  }

  // strength of each step: 2 strong, 1 true but weak, 0 wrong. rate() says how strong the whole point is.
  function rate(n, e, l) {
    if (n == null || e == null || l == null) return { key: 'open', words: 'Choose a name, an explanation and a link, and the point will be rated here.' };
    if (e === 0) return { key: 'wrong', words: 'This says something about the effect that the Latin does not support: Level 1 to 2. Go back to the translation and ask what the phrase really says.' };
    if (n === 0) return { key: 'badname', words: (e === 2 && l === 2) ? 'The explanation and the link are good, but the feature you named is not in this phrase: Level 2 to 3. A wrong name shows that you have not seen what the Latin does.' : 'The feature you named is not in this phrase: Level 2 at best. A wrong name shows that you have not seen what the Latin does; the explanation and the link need work too.' };
    if (e === 1) return { key: 'generic', words: 'This names the feature but says only something general about what it does: Level 2 to 3. Say what it does in this passage (the picture, the pace, the mood, the argument).' };
    if (l === 0) return { key: 'offlink', words: 'This explains the Latin but answers a different question: Level 3. Tie the explanation to the question, in its own words.' };
    if (l === 1) return { key: 'weaklink', words: 'A good explanation, but the link is vague or only repeats the story: Level 3 to 4. Say how the effect answers the question.' };
    if (n === 1) return { key: 'vaguename', words: 'Strong: explained and linked, but the feature is not named exactly: Level 4 to 5. Give the exact name if the feature has one.' };
    return { key: 'strong', words: 'A strong point: quoted, translated, named, explained and linked to the question. Level 5.' };
  }
  function best(opts) { let b = 0; opts.forEach(function (o, i) { if (o.s > opts[b].s) b = i; }); return b; }
  function strongPicks(q) { return { name: best(q.name), effect: best(q.effect), link: best(q.link) }; }
  function strengths(q, picks) {
    return ['name', 'effect', 'link'].map(function (k) { return picks[k] == null ? null : q[k][picks[k]].s; });
  }
  // the paragraph as a list of segments: the Latin quotation is {la: ...}, the rest plain text; missing steps leave a gap marker
  function paragraph(q, picks) {
    const segs = [{ la: q.la }, { t: ' (\u2018' + q.tr + '\u2019). ' }];
    ['name', 'effect', 'link'].forEach(function (k) { if (picks[k] != null) segs.push({ t: q[k][picks[k]].t + ' ' }); else segs.push({ gap: k }); });
    return segs;
  }
  function plain(segs) { return segs.map(function (s) { return s.la != null ? s.la : s.t != null ? s.t : '[' + s.gap + ']'; }).join(''); }
  const core = { parseOpts: parseOpts, rate: rate, best: best, strongPicks: strongPicks, strengths: strengths, paragraph: paragraph, plain: plain, DATA: DATA };
  if (typeof module !== 'undefined' && module.exports) module.exports = core;
  if (typeof W === 'undefined' || !W.register) return;

  W.register('lat-point', function (el, opts) {
    function mk(tag, cls, attrs, text) {
      const n = document.createElement(tag);
      if (cls) n.className = cls;
      if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
      if (text != null) n.textContent = text;
      return n;
    }
    // text with *italic* parts (Latin) as DOM nodes
    function rich(parent, s) {
      String(s).split('*').forEach(function (part, i) {
        if (part === '') return;
        if (i % 2) { const e = mk('em', null, { lang: 'la' }, part); parent.appendChild(e); } else parent.appendChild(document.createTextNode(part));
      });
      return parent;
    }
    const cfg = parseOpts(opts);
    const frame = W.frame(el, 'Build a point for the 15-mark question', 'Quote, translate, name, explain, link');
    const body = frame.body;
    if (cfg.bad.length) body.appendChild(mk('p', 'w-err', { role: 'alert' }, 'Not understood in the data attributes: ' + cfg.bad.join(', ') + '. Sets: start, prose, verse. Starting with the first passage of ' + cfg.set + '.'));
    const area = mk('div');
    body.appendChild(area);
    const nav = mk('div', 'w-row'); nav.style.cssText = 'gap:6px;margin-top:10px';
    body.appendChild(nav);
    let idx = cfg.start, qi = null, picks = { name: null, effect: null, link: null }, poorNote = null, showStrong = false;
    let quoteBtns = [], optBtns = { name: [], effect: [], link: [] }, stepBox, paraBox, rateBox, strongBox, noteBox, fbBox = {};

    function item() { return cfg.items[idx]; }
    function reset() { qi = null; picks = { name: null, effect: null, link: null }; poorNote = null; showStrong = false; }
    function btn(label, onclick, extra) { const b = mk('button', 'btn btn-sec' + (extra || ''), { type: 'button' }, label); b.onclick = onclick; return b; }
    function card() { const c = mk('div'); c.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:10px 12px;margin:6px 0 10px;background:var(--card)'; return c; }

    function build() {
      const it = item();
      area.textContent = ''; quoteBtns = []; optBtns = { name: [], effect: [], link: [] }; fbBox = {};
      area.appendChild(mk('p', 'w-lab', null, 'Passage ' + (idx + 1) + ' of ' + cfg.items.length + ' \u00b7 ' + DATA.titles[cfg.set] + ' \u00b7 ' + it.ref));
      const c = card();
      c.appendChild(mk('p', null, null, it.intro));
      const la = mk('div', null, { lang: 'la' }); la.style.cssText = 'font-size:1.1em;line-height:1.5;font-style:italic;margin:0 0 6px';
      it.la.forEach(function (ln) { la.appendChild(mk('div', null, null, ln)); });
      c.appendChild(la);
      c.appendChild(mk('p', 'w-lab', null, 'Our translation: ' + it.tr));
      area.appendChild(c);
      const qp = mk('p'); qp.appendChild(mk('strong', null, null, 'Question: ')); qp.appendChild(document.createTextNode(it.q + ' You should refer both to the content and to the language of the passage.'));
      area.appendChild(qp);
      const t1 = W.uid('lat-pt-q');
      area.appendChild(mk('p', null, { id: t1 }, 'Step 1. Choose the phrase you will quote.'));
      const g = mk('div', null, { role: 'group', 'aria-labelledby': t1 }); g.style.cssText = 'display:flex;flex-direction:column;gap:6px;margin:4px 0 8px';
      quoteBtns = it.quotes.map(function (q, k) {
        const b = mk('button', 'btn btn-sec', { type: 'button', 'aria-pressed': qi === k ? 'true' : 'false' });
        b.style.cssText = 'display:block;text-align:left;white-space:normal;height:auto;padding:6px 10px';
        const l1 = mk('em', null, { lang: 'la' }, q.la); const l2 = mk('span', 'w-lab', null, ' (\u2018' + q.tr + '\u2019)'); l2.style.display = 'block';
        b.appendChild(l1); b.appendChild(l2);
        b.onclick = function () { choose(k); };
        g.appendChild(b); return b;
      });
      area.appendChild(g);
      noteBox = mk('div', null, { 'aria-live': 'polite' }); area.appendChild(noteBox);
      stepBox = mk('div'); area.appendChild(stepBox);
      paraBox = mk('div'); area.appendChild(paraBox);
      rateBox = mk('p', null, { role: 'status' }); rateBox.style.fontWeight = '700'; area.appendChild(rateBox);
      strongBox = mk('div'); area.appendChild(strongBox);
      area.appendChild(mk('p', 'w-note', null, 'Try: pick a phrase, then make a weak choice on purpose to see what it costs. Then go back and build the strongest point you can, and compare it with the strong version.'));
      paint();
    }
    function paintQuotes() {
      quoteBtns.forEach(function (b, k) { b.setAttribute('aria-pressed', qi === k ? 'true' : 'false'); b.style.fontWeight = qi === k ? '700' : '400'; b.style.borderWidth = qi === k ? '3px' : '1px'; b.style.borderStyle = qi === k ? 'double' : 'solid'; });
    }
    function choose(k) {
      const q = item().quotes[k];
      noteBox.textContent = '';
      if (!q.ok) {
        qi = null; poorNote = q.note; picks = { name: null, effect: null, link: null }; showStrong = false;
        const p = mk('p', 'w-note'); p.appendChild(mk('strong', null, null, 'Not the best phrase to quote: ')); rich(p, q.note + ' Choose another phrase.'); noteBox.appendChild(p);
        W.say(el, 'Not the best phrase to quote. ' + q.note.replace(/\*/g, ''));
      } else {
        if (qi !== k) { picks = { name: null, effect: null, link: null }; showStrong = false; }
        qi = k; poorNote = null;
        const p = mk('p', 'w-note'); p.appendChild(mk('strong', null, null, 'A good phrase to quote: ')); rich(p, q.note); noteBox.appendChild(p);
      }
      paintQuotes(); buildSteps(); paint();
    }
    const STEPS = [['name', 'Step 2. Name: which feature is this?'], ['effect', 'Step 3. Explain: what does it do here?'], ['link', 'Step 4. Link: how does it answer the question?']];
    function buildSteps() {
      stepBox.textContent = ''; optBtns = { name: [], effect: [], link: [] }; fbBox = {};
      if (qi == null) return;
      const q = item().quotes[qi];
      STEPS.forEach(function (st) {
        const key = st[0], tid = W.uid('lat-pt-' + key);
        stepBox.appendChild(mk('p', null, { id: tid }, st[1]));
        const g = mk('div', null, { role: 'group', 'aria-labelledby': tid }); g.style.cssText = 'display:flex;flex-direction:column;gap:6px;margin:4px 0 6px';
        optBtns[key] = q[key].map(function (o, k) {
          const b = mk('button', 'btn btn-sec', { type: 'button', 'aria-pressed': picks[key] === k ? 'true' : 'false' });
          b.style.cssText = 'display:block;text-align:left;white-space:normal;height:auto;padding:6px 10px';
          rich(b, o.t);
          b.onclick = function () { pickOpt(key, k); };
          g.appendChild(b); return b;
        });
        stepBox.appendChild(g);
        fbBox[key] = mk('p', 'w-note'); stepBox.appendChild(fbBox[key]);
        paintOpts(key);
      });
    }
    function paintOpts(key) {
      optBtns[key].forEach(function (b, k) { const on = picks[key] === k; b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.style.fontWeight = on ? '700' : '400'; b.style.borderWidth = on ? '3px' : '1px'; b.style.borderStyle = on ? 'double' : 'solid'; });
      const fb = fbBox[key]; fb.textContent = '';
      if (picks[key] == null) return;
      const o = item().quotes[qi][key][picks[key]];
      const lab = o.s === 2 ? 'Strong. ' : o.s === 1 ? 'True but weak. ' : 'Wrong. ';
      fb.appendChild(mk('strong', null, null, lab)); rich(fb, o.why);
    }
    function pickOpt(key, k) {
      picks[key] = k; showStrong = false; paintOpts(key); paint();
      const r = rate.apply(null, strengths(item().quotes[qi], picks));
      W.say(el, (r.key === 'open' ? '' : r.words));
    }
    function paint() {
      paraBox.textContent = ''; strongBox.textContent = '';
      if (qi == null) { rateBox.textContent = ''; return; }
      const q = item().quotes[qi];
      const box = card(); box.appendChild(mk('p', 'w-lab', null, 'Your paragraph so far'));
      const p = mk('p');
      paragraph(q, picks).forEach(function (s) {
        if (s.la != null) p.appendChild(mk('em', null, { lang: 'la' }, s.la));
        else if (s.t != null) rich(p, s.t);
        else p.appendChild(mk('span', 'w-lab', null, '[' + ({ name: 'name the feature', effect: 'explain what it does', link: 'link to the question' })[s.gap] + '] '));
      });
      box.appendChild(p); paraBox.appendChild(box);
      const r = rate.apply(null, strengths(q, picks));
      rateBox.textContent = r.words;
      const row = mk('div', 'w-row'); row.style.cssText = 'gap:6px;margin-top:6px';
      const bs = btn(showStrong ? 'Hide the strong version' : 'See a strong version', function () { showStrong = !showStrong; paint(); const b = area.querySelector('[data-role="strong"]'); if (b) b.focus(); }, ' btn-primary');
      bs.setAttribute('data-role', 'strong'); row.appendChild(bs);
      row.appendChild(btn('Start this passage again', function () { reset(); build(); const b = quoteBtns[0]; if (b) b.focus(); }));
      strongBox.appendChild(row);
      if (showStrong) {
        const sp = strongPicks(q), sb = card(); sb.appendChild(mk('p', 'w-lab', null, 'A strong version, with the five steps'));
        const p2 = mk('p');
        paragraph(q, sp).forEach(function (s) { if (s.la != null) p2.appendChild(mk('em', null, { lang: 'la' }, s.la)); else rich(p2, s.t); });
        sb.appendChild(p2); strongBox.appendChild(sb);
      }
    }
    nav.appendChild(btn('Previous passage', function () { go(-1); }));
    nav.appendChild(btn('Next passage', function () { go(1); }));
    function go(d) { idx = (idx + d + cfg.items.length) % cfg.items.length; reset(); build(); W.say(el, 'Passage ' + (idx + 1) + ' of ' + cfg.items.length + '.'); }
    build();
  });
})();

/* Widget lat-transmark (package P10): mark a student's translation of one 5-mark section of Latin.
   TEMPLATE: data/lat_transmark_build.py fills in DATA and writes widgets/lat-transmark.js. Edit this file, not the generated one.
   The reader (1) taps each word of the student's English that is an error, (2) says slight or major for each marked place, (3) gives a mark 0-5;
   the widget then shows every error with its Latin and its reason, what was missed, what was marked wrongly, the mark and a corrected version.
   Attributes: data-set="horatius" (also cannae, icarus; default horatius) · data-start="3" (the exercise to open at, counted from 1).
   Used in lat.s.method (horatius), lat.s.unseenprose (cannae), lat.s.unseenverse (icarus). */
(function () {
  'use strict';
  const DATA = /*DATA*/null;
  const GRID = '5 accurate (one slight error allowed) · 4 mostly correct · 3 more than half right · 2 less than half · 1 little relation to the Latin · 0 nothing worth credit';

  function pick(opts, name) { if (!opts) return undefined; return opts[name] !== undefined ? opts[name] : opts['data-' + name]; }
  function parseOpts(opts) {
    const bad = [], raw = pick(opts, 'set');
    let set = String(raw == null ? 'horatius' : raw).toLowerCase().replace(/\s+/g, '');
    if (!DATA.sets[set]) { if (set !== '') bad.push('set=' + set); set = 'horatius'; }
    const items = DATA.sets[set];
    const rs = pick(opts, 'start');
    let start = parseInt(rs, 10);
    if (!(start >= 1 && start <= items.length)) { if (rs != null && String(rs).trim() !== '') bad.push('start=' + rs); start = 1; }
    return { set: set, items: items, start: start - 1, bad: bad };
  }

  // ---- the logic: runs of tapped words, matched to the errors of the exercise
  function runsOf(taps) {                      // taps: array of booleans, one per word
    const runs = []; let a = -1;
    for (let i = 0; i <= taps.length; i++) {
      if (taps[i]) { if (a < 0) a = i; } else if (a >= 0) { runs.push({ a: a, b: i - 1 }); a = -1; }
    }
    return runs;
  }
  function runKey(r) { return r.a + '-' + r.b; }
  function overlaps(r, s) { return !(r.b < s[0] || r.a > s[1]); }
  function analyse(item, taps, kinds, mark) {
    const runs = runsOf(taps), found = {}, rows = [];
    runs.forEach(function (r) {
      const errs = [];
      item.errors.forEach(function (e, ei) { if (e.spans.some(function (s) { return overlaps(r, s); })) errs.push(ei); });
      const text = item.tokens.slice(r.a, r.b + 1).join(' ');
      const kind = kinds[runKey(r)] || null;
      let fine = null;
      if (!errs.length) { const f = item.fine.filter(function (f) { return overlaps(r, f.span); })[0]; fine = f ? f.why : 'These words match the Latin. Nothing is wrong here.'; }
      errs.forEach(function (ei) { found[ei] = true; });
      rows.push({ a: r.a, b: r.b, text: text, errs: errs, error: errs.length ? errs[0] : -1, kind: kind, kindOk: errs.length && kind ? errs.every(function (ei) { return item.errors[ei].kind === kind; }) : null, fine: fine });
    });
    const missed = item.errors.map(function (e, i) { return i; }).filter(function (i) { return !found[i]; });
    const nFound = item.errors.length - missed.length;
    let markNote;
    if (mark == null) markNote = 'You did not choose a mark.';
    else if (mark === item.mark) markNote = 'Your mark matches ours.';
    else markNote = 'Your mark is ' + Math.abs(mark - item.mark) + ' too ' + (mark > item.mark ? 'high' : 'low') + '.';
    return { rows: rows, missed: missed, found: nFound, total: item.errors.length, falseAlarms: rows.filter(function (r) { return !r.errs.length; }).length, markNote: markNote };
  }
  const core = { parseOpts: parseOpts, runsOf: runsOf, runKey: runKey, analyse: analyse, DATA: DATA };
  if (typeof module !== 'undefined' && module.exports) module.exports = core;
  if (typeof W === 'undefined' || !W.register) return;

  W.register('lat-transmark', function (el, opts) {
    function mk(tag, cls, attrs, text) {
      const n = document.createElement(tag);
      if (cls) n.className = cls;
      if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
      if (text != null) n.textContent = text;
      return n;
    }
    const cfg = parseOpts(opts);
    const frame = W.frame(el, 'Mark a translation', 'Tap the errors, call each one slight or major, give a mark');
    const body = frame.body;
    if (cfg.bad.length) body.appendChild(mk('p', 'w-err', { role: 'alert' }, 'Not understood in the data attributes: ' + cfg.bad.join(', ') + '. Sets: horatius, cannae, icarus. Starting with the first exercise of ' + cfg.set + '.'));
    const area = mk('div');
    body.appendChild(area);
    let idx = cfg.start, taps = [], kinds = {}, mark = null, shown = false;

    function item() { return cfg.items[idx]; }
    function reset() { taps = item().tokens.map(function () { return false; }); kinds = {}; mark = null; shown = false; }
    reset();
    function btn(label, onclick, extra) {
      const b = mk('button', 'btn btn-sec' + (extra || ''), { type: 'button' }, label);
      b.onclick = onclick; return b;
    }
    let tokBtns = [], markBtns = [], runsBox, resBox;
    // text with *Latin* in it: the starred parts go in <em lang="la">
    function rich(node, text) {
      String(text).split('*').forEach(function (s, i) { if (s) node.appendChild(i % 2 ? mk('em', null, { lang: 'la' }, s) : document.createTextNode(s)); });
      return node;
    }
    function press(b, on) {
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.style.fontWeight = on ? '700' : '';
      b.style.borderColor = on ? 'var(--sc)' : '';
      b.style.background = on ? 'color-mix(in srgb, var(--sc) 24%, var(--card))' : '';
      b.style.boxShadow = on ? 'inset 0 0 0 1px var(--sc)' : '';
    }

    function build() {
      const it = item();
      area.textContent = '';
      area.appendChild(mk('p', 'w-lab', null, 'Exercise ' + (idx + 1) + ' of ' + cfg.items.length + ' · ' + DATA.titles[cfg.set]));
      // the Latin
      const card = mk('div'); card.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:10px 12px;margin:6px 0 10px;background:var(--card)';
      const la = mk('div', null, { lang: 'la' }); la.style.cssText = 'font-size:1.1em;line-height:1.5;font-style:italic;margin:0 0 6px';
      it.la.split('\n').forEach(function (ln) { la.appendChild(mk('div', null, null, ln)); });
      card.appendChild(la);
      card.appendChild(mk('p', 'w-lab', null, it.ref + ' · worth 5 marks'));
      card.appendChild(mk('p', 'w-lab', null, 'Words: ' + it.words));
      area.appendChild(card);
      // step 1
      const t1 = W.uid('lat-tm-t');
      area.appendChild(mk('p', null, { id: t1 }, 'Step 1. Here is a student\'s English. Tap every word that is wrong, and tap again to undo.'));
      const grp = mk('div', null, { role: 'group', 'aria-labelledby': t1 });
      grp.style.cssText = 'display:flex;flex-wrap:wrap;gap:4px;margin:6px 0 10px';
      tokBtns = it.tokens.map(function (w, i) {
        const b = mk('button', 'btn btn-sec btn-sm', { type: 'button', 'aria-pressed': taps[i] ? 'true' : 'false' }, w);
        b.style.cssText = 'min-height:32px;padding:2px 7px;white-space:normal';
        b.onclick = function () { taps[i] = !taps[i]; paintTok(i); hide(); buildRuns(); };
        paintTok(i, b); grp.appendChild(b); return b;
      });
      area.appendChild(grp);
      // step 2
      runsBox = mk('div'); area.appendChild(runsBox); buildRuns();
      // step 3
      const t3 = W.uid('lat-tm-m');
      area.appendChild(mk('p', null, { id: t3 }, 'Step 3. Your mark for this section, out of 5.'));
      const mg = mk('div', 'w-row', { role: 'group', 'aria-labelledby': t3 }); mg.style.cssText = 'gap:6px;margin:4px 0';
      markBtns = [5, 4, 3, 2, 1, 0].map(function (n) {
        const b = mk('button', 'btn btn-sec', { type: 'button', 'aria-pressed': mark === n ? 'true' : 'false', 'aria-label': 'Mark ' + n + ' out of 5' }, String(n));
        b.onclick = function () { mark = n; paintMarks(); hide(); }; press(b, mark === n); mg.appendChild(b); return b;
      });
      area.appendChild(mg);
      area.appendChild(mk('p', 'w-note', null, 'The scale: ' + GRID + '. A major error limits a section to 4; two usually bring it to 3.'));
      // actions
      const row = mk('div', 'w-row'); row.style.cssText = 'gap:6px;margin-top:8px';
      const bShow = btn('Show the mark scheme', function () { reveal(); }, ' btn-primary'); bShow.setAttribute('data-role', 'show');
      row.appendChild(bShow);
      row.appendChild(btn('Clear my answers', function () { reset(); build(); W.say(el, 'Answers cleared.'); }));
      row.appendChild(btn('Previous exercise', function () { go(-1); }));
      row.appendChild(btn('Next exercise', function () { go(1); }));
      area.appendChild(row);
      resBox = mk('div'); area.appendChild(resBox);
      area.appendChild(mk('p', 'w-note', null, 'Try: read the Latin, find the student\'s mistakes, then compare with the mark scheme. A word may be right even if it differs from ours.'));
    }
    function paintTok(i, b) {
      b = b || tokBtns[i]; const on = !!taps[i];
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.style.fontWeight = on ? '700' : '400';
      b.style.textDecoration = on ? 'underline wavy' : 'none';
      b.style.borderStyle = on ? 'double' : 'solid';
      b.style.borderWidth = on ? '3px' : '1px';
      b.style.borderColor = on ? 'var(--sc)' : '';
      b.style.background = on ? 'color-mix(in srgb, var(--sc) 24%, var(--card))' : '';
    }
    function paintMarks() { markBtns.forEach(function (b, k) { press(b, mark === [5, 4, 3, 2, 1, 0][k]); }); }
    function buildRuns(focusKey, focusKind) {
      runsBox.textContent = '';
      const runs = runsOf(taps);
      const t2 = W.uid('lat-tm-r');
      runsBox.appendChild(mk('p', null, { id: t2 }, runs.length ? 'Step 2. How serious is each place you marked? (Slight: does not damage the sense. Major: a wrong construction, case, meaning or a word left out.)' : 'Step 2. Places you mark will be listed here, and you say slight or major for each.'));
      runs.forEach(function (r) {
        const key = runKey(r), text = item().tokens.slice(r.a, r.b + 1).join(' ');
        const row = mk('div', 'w-row', { role: 'group', 'aria-label': 'Marked: ' + text }); row.style.cssText = 'gap:6px;margin:2px 0;align-items:center';
        const lab = mk('span', null, null, '“' + text + '”'); lab.style.fontWeight = '700'; row.appendChild(lab);
        ['slight', 'major'].forEach(function (k) {
          const b = mk('button', 'btn btn-sec btn-sm', { type: 'button', 'aria-pressed': kinds[key] === k ? 'true' : 'false', 'aria-label': text + ': ' + k, 'data-key': key, 'data-kind': k }, k);
          b.onclick = function () { kinds[key] = k; hide(); buildRuns(key, k); }; press(b, kinds[key] === k); row.appendChild(b);
        });
        runsBox.appendChild(row);
      });
      if (focusKey) { const f = runsBox.querySelector('[data-key="' + focusKey + '"][data-kind="' + focusKind + '"]'); if (f) f.focus(); }
    }
    function hide() { if (shown) { shown = false; resBox.textContent = ''; } }
    function reveal() {
      const it = item(), res = analyse(it, taps, kinds, mark);
      shown = true; resBox.textContent = '';
      const box = mk('div'); box.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:10px 12px;margin:10px 0;background:var(--card)';
      const h = mk('p', null, { tabindex: '-1' }, 'The mark scheme: ' + it.mark + '/5'); h.style.fontWeight = '700'; box.appendChild(h);
      box.appendChild(mk('p', null, null, (mark == null ? 'You did not choose a mark.' : 'Your mark: ' + mark + '/5. Our mark: ' + it.mark + '/5. ' + res.markNote) + ' You found ' + res.found + ' of ' + res.total + ' error' + (res.total === 1 ? '' : 's') + (res.falseAlarms ? ' and marked ' + res.falseAlarms + ' place' + (res.falseAlarms === 1 ? '' : 's') + ' that ' + (res.falseAlarms === 1 ? 'is' : 'are') + ' not wrong.' : '.')));
      box.appendChild(mk('p', 'w-lab', null, 'The errors in this translation'));
      it.errors.forEach(function (e, i) {
        const row = res.rows.filter(function (r) { return r.errs.indexOf(i) >= 0; })[0];
        const p = mk('p'); p.style.margin = '4px 0';
        const t = e.spans.map(function (s) { return '“' + it.tokens.slice(s[0], s[1] + 1).join(' ') + '”'; }).join(' and ');
        let state = row ? 'You found this one.' : 'You missed this one.';
        if (row) state += row.kind ? (row.kind === e.kind ? ' You called it ' + row.kind + ', which is right.' : ' You called it ' + row.kind + ', but it is ' + e.kind + '.') : ' You did not say whether it is slight or major; it is ' + e.kind + '.';
        if (row && row.errs.length > 1) state += ' Your marked place covers more than one error, and they are listed separately here.';
        p.appendChild(mk('strong', null, null, (i + 1) + '. ' + t + ': ' + e.name + ' (' + e.kind + '). '));
        rich(p, 'Latin: *' + e.la + '*. ' + e.why + ' ' + state);
        box.appendChild(p);
      });
      const fines = res.rows.filter(function (r) { return !r.errs.length; });
      if (fines.length) {
        box.appendChild(mk('p', 'w-lab', null, 'Places you marked that are not errors'));
        fines.forEach(function (r) { const p = mk('p'); p.style.margin = '4px 0'; p.appendChild(mk('strong', null, null, '“' + r.text + '”: ')); rich(p, r.fine); box.appendChild(p); });
      }
      box.appendChild(mk('p', 'w-lab', null, 'Why this mark'));
      box.appendChild(rich(mk('p'), it.whymark));
      box.appendChild(mk('p', 'w-lab', null, 'A corrected version'));
      box.appendChild(rich(mk('p'), it.fix));
      resBox.appendChild(box);
      h.focus();
      W.say(el, 'Mark scheme shown. Our mark ' + it.mark + ' out of 5. You found ' + res.found + ' of ' + res.total + ' errors.');
    }
    function go(d) { idx = (idx + d + cfg.items.length) % cfg.items.length; reset(); build(); const b = area.querySelector('[data-role="show"]'); if (b) b.focus(); }
    build();
  });
})();

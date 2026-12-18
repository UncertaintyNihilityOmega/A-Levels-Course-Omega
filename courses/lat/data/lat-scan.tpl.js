/* Widget lat-scan (package P11): scan Latin verse. The syllables of a line are shown already divided; elided ones are struck through and explained.
   The reader sets each syllable (long, short, or either for the last one) and then the foot breaks. Check counts the feet that are right
   (6 for a line, 12 for a pair of lines, with the mark from the OCR scheme), gives the reason for each wrong foot, Hint reveals one sure syllable, Show gives the whole scansion.
   TEMPLATE: data/lat_scan_build.py fills in DATA and writes widgets/lat-scan.js. Edit this file, not the generated one.
   Attributes: data-set="hex1" (also hex2, pent, met, all; default hex1) · data-start="3" (the item to open at, counted from 1).
   Used in lat.s.scansion (hex1, hex2, pent) and lat.s.unseenverse (pent); met = lines of the set texts for Papers 3 and 4. */
(function () {
  'use strict';
  const DATA = /*DATA*/null;
  const MARK_TXT = { L: '–', S: '˘', x: '×' };
  const MARK_NAME = { L: 'long', S: 'short', x: 'either' };
  const SCHEME = [[11, 12, 5], [9, 10, 4], [7, 8, 3], [5, 6, 2], [3, 4, 1], [0, 2, 0]];

  function markFor(n) { for (let i = 0; i < SCHEME.length; i++) if (n >= SCHEME[i][0] && n <= SCHEME[i][1]) return SCHEME[i][2]; return 0; }
  function pick(opts, name) { if (!opts) return undefined; return opts[name] !== undefined ? opts[name] : opts['data-' + name]; }
  function parseOpts(opts) {
    const bad = [], raw = pick(opts, 'set');
    let set = String(raw == null ? 'hex1' : raw).toLowerCase().replace(/\s+/g, '');
    if (!DATA.sets[set]) { if (set !== '') bad.push('set=' + set); set = 'hex1'; }
    const ids = DATA.sets[set];
    let start = parseInt(pick(opts, 'start'), 10);
    if (!(start >= 1 && start <= ids.length)) start = 1;
    return { set: set, ids: ids, start: start - 1, bad: bad };
  }
  // ---- the state of one item (one or two lines)
  function newItem(id) {
    const it = DATA.items[id];
    return { id: id, it: it, lines: it.lines.map(function (lid) {
      const ln = DATA.lines[lid];
      return { lid: lid, ln: ln, marks: ln.syl.map(function () { return null; }), breaks: ln.syl.map(function () { return false; }), hinted: {}, checked: false, shown: false, cur: 0 };
    }), result: null, hints: 0 };
  }
  function cycle(m) { return m === null ? 'L' : m === 'L' ? 'S' : m === 'S' ? 'x' : null; }
  function setMark(ls, k, m) { if (k < 0 || k >= ls.marks.length) return false; ls.marks[k] = m; ls.checked = false; return true; }
  function toggleBreak(ls, k) { if (k < 0 || k >= ls.breaks.length - 1) return false; ls.breaks[k] = !ls.breaks[k]; ls.checked = false; return true; }
  function spans(ln) {
    const out = [];
    ln.syl.forEach(function (s, k) { const last = out[out.length - 1]; if (last && last.foot === s.foot) last.to = k; else out.push({ foot: s.foot, from: k, to: k }); });
    return out;
  }
  function expectedMark(ln, k) { return k === ln.syl.length - 1 ? 'x' : ln.syl[k].w; }
  function markOk(ln, ls, k) { const m = ls.marks[k]; return k === ln.syl.length - 1 ? m !== null : m === ln.syl[k].w; }
  function sylText(ln, sp) { return ln.syl.slice(sp.from, sp.to + 1).map(function (s) { return s.t; }).join(' '); }
  function checkLine(ls) {
    const ln = ls.ln, sp = spans(ln), nfeet = sp.length;
    const feet = sp.map(function (f) {
      const badMarks = []; let breaksOk = true;
      for (let k = f.from; k <= f.to; k++) if (!markOk(ln, ls, k)) badMarks.push(k);
      for (let k = f.from; k < f.to; k++) if (ls.breaks[k]) breaksOk = false;
      if (f.foot < nfeet - 1 && !ls.breaks[f.to]) breaksOk = false;
      return { foot: f.foot, from: f.from, to: f.to, text: sylText(ln, f), badMarks: badMarks, marksOk: !badMarks.length, breaksOk: breaksOk, ok: !badMarks.length && breaksOk };
    });
    ls.checked = true;
    return { feet: feet, correct: feet.filter(function (f) { return f.ok; }).length, total: nfeet };
  }
  function footMessage(ls, f) {
    const ln = ls.ln;
    if (f.ok) return 'right';
    if (!f.marksOk) {
      const k = f.badMarks[0], s = ln.syl[k], m = ls.marks[k];
      const want = k === ln.syl.length - 1 ? 'the last syllable may be marked either way, so mark it (×)' : 'it is ' + MARK_NAME[s.w];
      const had = m === null ? 'no mark yet' : 'you marked it ' + MARK_NAME[m];
      return '‘' + s.t + '’: ' + had + '; ' + want + '. ' + s.why.charAt(0).toUpperCase() + s.why.slice(1) + '.';
    }
    return 'the marks are right, but the feet are not divided correctly: put a break after ‘' + ln.syl[f.to].t + '’ and none inside this foot.';
  }
  function checkItem(item) {
    let correct = 0, total = 0; const lines = item.lines.map(function (ls) { const r = checkLine(ls); correct += r.correct; total += r.total; return r; });
    item.result = { lines: lines, correct: correct, total: total, mark: item.lines.length === 2 ? markFor(correct) : null };
    return item.result;
  }
  function hintOrder(ln) {
    const n = ln.syl.length, order = [], seen = {};
    function add(k) { if (k >= 0 && k < n && !seen[k]) { seen[k] = true; order.push(k); } }
    add(n - 1); if (ln.metre === 'hex') add(n - 2);
    ln.syl.forEach(function (s, k) { if (s.foot === 4) add(k); });
    ln.syl.forEach(function (s, k) { if (s.kind === 'nature' || s.kind === 'diph' || s.kind === 'pos') add(k); });
    ln.syl.forEach(function (s, k) { add(k); });
    return order;
  }
  function hint(item) {
    for (let i = 0; i < item.lines.length; i++) {
      const ls = item.lines[i], ln = ls.ln, ord = hintOrder(ln);
      for (let j = 0; j < ord.length; j++) {
        const k = ord[j];
        if (!markOk(ln, ls, k) || ls.marks[k] === null) {
          ls.marks[k] = expectedMark(ln, k); ls.hinted[k] = true; ls.checked = false; ls.cur = k; item.hints += 1; item.result = null;
          const s = ln.syl[k];
          return { line: i, k: k, msg: 'Hint: ‘' + s.t + '’ is set. ' + s.why.charAt(0).toUpperCase() + s.why.slice(1) + '.' };
        }
      }
    }
    for (let i = 0; i < item.lines.length; i++) {
      const ls = item.lines[i], sp = spans(ls.ln);
      for (let j = 0; j < sp.length - 1; j++) {
        if (!ls.breaks[sp[j].to]) { ls.breaks[sp[j].to] = true; ls.checked = false; item.hints += 1; item.result = null; return { line: i, k: sp[j].to, msg: 'Hint: a foot break is set after ‘' + ls.ln.syl[sp[j].to].t + '’.' }; }
      }
    }
    return { line: 0, k: 0, msg: 'Nothing left to hint: every mark and break is right. Press Check.' };
  }
  function showItem(item) {
    item.lines.forEach(function (ls) {
      const ln = ls.ln, sp = spans(ln);
      ls.marks = ln.syl.map(function (s, k) { return expectedMark(ln, k); });
      ls.breaks = ln.syl.map(function () { return false; });
      sp.forEach(function (f, j) { if (j < sp.length - 1) ls.breaks[f.to] = true; });
      ls.shown = true; ls.checked = false;
    });
    item.result = null;
  }
  function clearItem(item) {
    item.lines.forEach(function (ls) { ls.marks = ls.marks.map(function () { return null; }); ls.breaks = ls.breaks.map(function () { return false; }); ls.hinted = {}; ls.checked = false; ls.shown = false; ls.cur = 0; });
    item.result = null; item.hints = 0;
  }
  function scanText(ls) {
    const ln = ls.ln;
    return ln.syl.map(function (s, k) { return s.t + (k === ln.syl.length - 1 ? '' : ls.breaks[k] ? ' | ' : ' '); }).join('');
  }
  const core = { parseOpts: parseOpts, newItem: newItem, cycle: cycle, setMark: setMark, toggleBreak: toggleBreak, checkLine: checkLine, checkItem: checkItem, footMessage: footMessage,
    hint: hint, showItem: showItem, clearItem: clearItem, markFor: markFor, spans: spans, hintOrder: hintOrder, DATA: DATA };
  if (typeof module !== 'undefined' && module.exports) module.exports = core;
  if (typeof W === 'undefined' || !W.register) return;

  W.register('lat-scan', function (el, opts) {
    function mk(tag, cls, attrs, text) {
      const n = W.h(tag, cls ? { class: cls } : {});
      if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
      if (text != null) n.textContent = text;
      return n;
    }
    const cfg = parseOpts(opts);
    const frame = W.frame(el, 'Scan the lines', DATA.setTitles[cfg.set]);
    const body = frame.body;
    if (cfg.bad.length) body.appendChild(mk('p', 'w-err', { role: 'alert' }, 'Not understood in the data attributes: ' + cfg.bad.join(', ') + '. Sets: hex1, hex2, pent, met, all. Showing hex1.'));
    const area = mk('div');
    body.appendChild(area);
    const status = mk('p', 'w-note', { role: 'status', 'aria-live': 'polite' }, '');
    let idx = cfg.start, item = newItem(cfg.ids[idx]), msg = '', focusKey = '';
    const states = {};
    states[cfg.ids[idx]] = item;

    function btn(label, onclick, extra) { const b = mk('button', 'btn btn-sec' + (extra || ''), { type: 'button' }, label); b.onclick = onclick; return b; }
    function goto(i) {
      if (i < 0 || i >= cfg.ids.length) return;
      idx = i; const id = cfg.ids[i]; if (!states[id]) states[id] = newItem(id); item = states[id]; msg = ''; focusKey = ''; render();
    }
    function say(t) { msg = t; status.textContent = t; W.say(el, t); }
    function render() {
      area.textContent = '';
      const it = item.it;
      area.appendChild(mk('p', 'w-lab', null, 'Item ' + (idx + 1) + ' of ' + cfg.ids.length + '. ' + it.ref + (it.lines.length === 2 ? '. Two lines: 12 feet in all.' : '. One line: 6 feet.')));
      area.appendChild(mk('p', 'w-note', null, 'Tap a syllable to cycle: ? then long (–), short (˘), either (×, for the last syllable). Keys: L, S, X, Delete, arrows, B for a foot break after the syllable.'));
      item.lines.forEach(function (ls, li) {
        const ln = ls.ln;
        const card = mk('div', null, { role: 'group', 'aria-label': 'Line ' + (li + 1) + ': ' + ln.la });
        card.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:8px 10px;margin:6px 0;background:var(--card)';
        const la = mk('p', null, { lang: 'la' }, ln.la); la.style.cssText = 'margin:0 0 6px;font-size:1.05em;font-style:italic';
        card.appendChild(la);
        const row = mk('div'); row.style.cssText = 'display:flex;flex-wrap:wrap;align-items:flex-end;gap:2px 0';
        ln.seq.forEach(function (q) {
          if (q[0] === 'e') {
            const e = ln.el[q[1]];
            const cell = mk('span', null, { title: e.why }); cell.style.cssText = 'display:inline-flex;flex-direction:column;align-items:center;margin:0 3px;color:var(--ink-2)';
            const x = mk('span', null, null, '∅'); x.setAttribute('aria-hidden', 'true');
            const t = mk('span', null, null, e.t); t.style.cssText = 'text-decoration:line-through;font-style:italic';
            const sr = mk('span', 'sr-only', null, ' (elided, not counted)');
            cell.appendChild(x); cell.appendChild(t); cell.appendChild(sr); row.appendChild(cell);
            return;
          }
          const k = q[1], s = ln.syl[k], m = ls.marks[k];
          const cell = mk('span'); cell.style.cssText = 'display:inline-flex;flex-direction:column;align-items:center;margin:0 1px';
          const b = mk('button', 'btn btn-sec btn-sm', { type: 'button', 'data-syl': li + '-' + k, 'aria-label': 'Syllable ' + (k + 1) + ', ' + s.t + ': ' + (m === null ? 'not marked' : MARK_NAME[m]) + (ls.hinted[k] ? ', set by a hint' : ''), tabindex: ls.cur === k ? '0' : '-1' }, m === null ? '?' : MARK_TXT[m]);
          b.style.cssText = 'min-width:34px;padding:4px 6px' + (item.result && item.result.lines[li] && ls.checked && !markOk(ln, ls, k) ? ';border:2px solid var(--red)' : '');
          b.onclick = function () { ls.cur = k; setMark(ls, k, cycle(ls.marks[k])); item.result = null; focusKey = li + '-' + k; render(); };
          b.onkeydown = function (ev) { keyOn(ev, ls, li, k); };
          const t = mk('span', null, null, s.t); t.style.cssText = 'font-style:italic;font-size:.95em';
          cell.appendChild(b); cell.appendChild(t); row.appendChild(cell);
          if (k < ln.syl.length - 1) {
            const g = mk('button', 'btn btn-sec btn-sm', { type: 'button', 'data-gap': li + '-' + k, 'aria-pressed': ls.breaks[k] ? 'true' : 'false', 'aria-label': 'Foot break after syllable ' + (k + 1) + ', ' + s.t, tabindex: '-1' }, ls.breaks[k] ? '|' : '·');
            g.style.cssText = 'min-width:18px;padding:4px 2px;margin:0 1px;' + (ls.breaks[k] ? 'font-weight:700' : 'opacity:.55');
            g.onclick = function () { toggleBreak(ls, k); item.result = null; focusKey = 'g' + li + '-' + k; render(); };
            row.appendChild(g);
          }
        });
        card.appendChild(row);
        const mine = mk('p', 'w-lab', null, 'Your feet: ' + scanText(ls)); card.appendChild(mine);
        area.appendChild(card);
      });
      // result
      if (item.result) {
        const r = item.result, box = mk('div'); box.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:8px 10px;margin:6px 0';
        box.appendChild(mk('p', null, null, 'Feet right: ' + r.correct + ' of ' + r.total + (r.mark !== null ? '. Mark by the OCR scheme (11 or 12 feet = 5, 9 or 10 = 4, 7 or 8 = 3, 5 or 6 = 2, 3 or 4 = 1): ' + r.mark + ' out of 5.' : '.')));
        box.firstChild.style.fontWeight = '700';
        r.lines.forEach(function (lr, li) {
          lr.feet.forEach(function (f) {
            const label = (r.lines.length > 1 ? 'Line ' + (li + 1) + ', ' : '') + 'foot ' + (f.foot + 1) + ' (' + f.text + '): ';
            box.appendChild(mk('p', null, null, label + (f.ok ? 'right.' : 'not yet. ' + footMessage(item.lines[li], f))));
          });
        });
        if (r.mark !== null) box.appendChild(mk('p', 'w-note', null, 'In the exam you also write the Latin out: without it the most you can score is 3.'));
        area.appendChild(box);
      }
      if (item.lines.every(function (ls) { return ls.shown; }) || (item.result && item.result.correct === item.result.total)) {
        const eng = mk('p', 'w-note', null, 'Our translation: ' + item.it.nat); area.appendChild(eng);
        if (item.it.note) area.appendChild(mk('p', 'w-note', null, item.it.note));
      }
      area.appendChild(mk('p', 'w-lab', null, item.hints ? 'Hints used: ' + item.hints + '.' : 'No hints used.'));
      const rowb = mk('div', 'w-row'); rowb.style.cssText = 'gap:6px;margin-top:6px';
      rowb.appendChild(btn('Check', function () { const r = checkItem(item); focusKey = 'c'; say('Feet right: ' + r.correct + ' of ' + r.total + (r.mark !== null ? '. Mark ' + r.mark + ' out of 5.' : '.')); render(); }));
      rowb.appendChild(btn('Hint', function () { const h = hint(item); focusKey = h.line + '-' + h.k; say(h.msg); render(); }));
      rowb.appendChild(btn('Show the scansion', function () { showItem(item); focusKey = 'c'; say('The full scansion is shown.'); render(); }));
      rowb.appendChild(btn('Clear', function () { clearItem(item); focusKey = '0-0'; say('Cleared.'); render(); }));
      area.appendChild(rowb);
      const nav = mk('div', 'w-row'); nav.style.cssText = 'gap:6px;margin-top:6px';
      const p = btn('Previous item', function () { goto(idx - 1); }); if (idx === 0) p.disabled = true;
      const n = btn('Next item', function () { goto(idx + 1); }); if (idx === cfg.ids.length - 1) n.disabled = true;
      nav.appendChild(p); nav.appendChild(n); area.appendChild(nav);
      area.appendChild(status);
      if (focusKey) { const q = area.querySelector('[data-syl="' + focusKey + '"]') || area.querySelector('[data-gap="' + focusKey.replace(/^g/, '') + '"]'); if (q && q.focus) q.focus(); }
    }
    function keyOn(ev, ls, li, k) {
      const key = String(ev.key || '').toLowerCase(), n = ls.ln.syl.length;
      let handled = true;
      if (key === 'l') setMark(ls, k, 'L'); else if (key === 's') setMark(ls, k, 'S'); else if (key === 'x') setMark(ls, k, 'x');
      else if (key === 'delete' || key === 'backspace' || key === '0') setMark(ls, k, null);
      else if (key === 'b' || key === '|') toggleBreak(ls, k);
      else if (key === 'arrowright') ls.cur = Math.min(n - 1, k + 1);
      else if (key === 'arrowleft') ls.cur = Math.max(0, k - 1);
      else if (key === 'home') ls.cur = 0; else if (key === 'end') ls.cur = n - 1;
      else handled = false;
      if (!handled) return;
      if (ev.preventDefault) ev.preventDefault();
      if (key.indexOf('arrow') < 0 && key !== 'home' && key !== 'end') { ls.cur = k; item.result = null; }
      focusKey = li + '-' + ls.cur; render();
    }
    render();
  });
})();

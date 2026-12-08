/* ita-transmark: write a translation, then mark it yourself against a points-based grid like Pearson's
   (1 mark per section of language). Attributes:
     data-title   heading (default "Translation self-check")
     data-dir     "it-en" (Paper 1 Section C) or "en-it" (Paper 2 Section A); sets the tolerance notes
     data-chunks  sections separated by " | "; inside each: source ~ model answer ~ also accept ~ reject
                  (alternatives separated by " / "; the last two fields may be empty)
     data-out     marks the paper gives for the task (default 20); the score is scaled to it if the grid differs */
(function () {
  'use strict';

  function norm(s, dropAccents) {
    let t = String(s || '').toLowerCase().replace(/[’`]/g, "'");
    if (dropAccents) t = t.normalize('NFD').replace(/[̀-ͯ]/g, '');
    return ' ' + t.replace(/[^a-zà-ÿ0-9']+/g, ' ').replace(/\s+/g, ' ').trim() + ' ';
  }
  function alts(field) {
    return String(field || '').split('/').map(function (a) { return a.replace(/\([^)]*\)/g, ' ').trim(); }).filter(Boolean);
  }

  W.register('ita-transmark', function (el, opts) {
    const dir = opts.dir === 'en-it' ? 'en-it' : 'it-en';
    const { body } = W.frame(el, opts.title || 'Translation self-check', 'Translate first, then press Mark and tick each section you got');
    const chunks = String(opts.chunks || '').split('|').map(function (c) {
      const f = c.split('~').map(function (x) { return x.trim(); });
      return { src: f[0] || '', model: f[1] || '', accept: f[2] || '', reject: f[3] || '' };
    }).filter(function (c) { return c.src && c.model; });
    if (!chunks.length) {
      body.appendChild(W.h('div', { class: 'w-err', text: 'This translation check has no sections (data-chunks is empty or badly formed).' }));
      return;
    }
    let out = parseInt(opts.out, 10);
    if (!(out > 0 && out <= 100)) out = 20;

    const srcBox = W.h('blockquote', { lang: dir === 'it-en' ? 'it' : 'en', style: { margin: '0 0 8px', padding: '8px 12px', borderLeft: '3px solid var(--rule)', lineHeight: '1.6' } });
    srcBox.textContent = chunks.map(function (c) { return c.src; }).join(' ').replace(/\s+([,.;:!?])/g, '$1');
    body.appendChild(W.h('div', { class: 'w-lab', text: dir === 'it-en' ? 'Translate into English' : 'Traduci in italiano (translate into Italian)' }));
    body.appendChild(srcBox);
    const taId = W.uid('itt');
    const ta = W.h('textarea', { id: taId, rows: 6, lang: dir === 'it-en' ? 'en' : 'it', style: { width: '100%', boxSizing: 'border-box', font: 'inherit', padding: '8px' }, 'aria-label': 'Your translation' });
    body.appendChild(W.h('label', { class: 'w-lab', for: taId, text: 'Your translation' }));
    body.appendChild(ta);
    const btnMark = W.h('button', { class: 'btn', type: 'button', text: 'Mark my translation' });
    const btnReset = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Clear ticks' });
    body.appendChild(W.h('div', { class: 'w-row', style: { marginTop: '8px' } }, btnMark, btnReset));
    const score = W.stat('Your mark', true);
    const outRow = W.h('div', { class: 'w-out' }, score.el);
    outRow.hidden = true;
    body.appendChild(outRow);
    const grid = W.h('div', {});
    grid.hidden = true;
    body.appendChild(grid);
    body.appendChild(W.h('div', { class: 'w-note', text: dir === 'it-en'
      ? 'Each section scores 1 only if an English speaker would understand it without the Italian. Spelling slips are tolerated unless they change the word (draught for drought); tense and meaning must be right.'
      : 'Each section scores 1 only if it is fully correct. Accent slips and spelling slips that are not grammatical are tolerated; verb endings and adjective endings must be correct.' }));

    const boxes = [];
    function update() {
      const got = boxes.filter(function (b) { return b.checked; }).length;
      const scaled = chunks.length === out ? got : Math.round(got * out / chunks.length);
      score.set(scaled + ' / ' + out + (chunks.length === out ? '' : ' (' + got + ' of ' + chunks.length + ' sections)'));
    }
    function build() {
      grid.innerHTML = '';
      boxes.length = 0;
      const text = ta.value;
      const tAcc = norm(text, dir === 'en-it');
      const table = W.h('table', { style: { width: '100%', fontSize: '0.95em' } });
      table.appendChild(W.h('thead', {}, W.h('tr', {},
        W.h('th', { text: 'Got it?' }), W.h('th', { text: 'Section' }), W.h('th', { text: 'Model answer, also accepted, rejected' }))));
      const tb = W.h('tbody', {});
      chunks.forEach(function (c, i) {
        const cands = alts(c.model).concat(alts(c.accept));
        const found = text.trim() !== '' && cands.some(function (a) { const n = norm(a, dir === 'en-it'); return n.trim() !== '' && tAcc.indexOf(n) >= 0; });
        const id = W.uid('itm');
        const cb = W.h('input', { type: 'checkbox', id: id });
        cb.checked = found;
        cb.onchange = update;
        boxes.push(cb);
        const lab = W.h('label', { for: id, style: { display: 'flex', alignItems: 'center', gap: '6px' } }, cb, W.h('span', { text: String(i + 1) }));
        const ans = W.h('td', {});
        ans.appendChild(W.h('div', { lang: dir === 'it-en' ? 'en' : 'it' }, W.h('strong', { text: c.model })));
        if (c.accept) ans.appendChild(W.h('div', { class: 'w-note', text: 'Also accepted: ' + c.accept }));
        if (c.reject) ans.appendChild(W.h('div', { class: 'w-note', text: '✗ Rejected: ' + c.reject }));
        if (found) ans.insertBefore(W.h('div', { class: 'w-note', text: '✓ Found in your text' }), ans.children[1] || null);
        tb.appendChild(W.h('tr', {}, W.h('td', {}, lab), W.h('td', { lang: dir === 'it-en' ? 'it' : 'en', text: c.src }), ans));
      });
      table.appendChild(tb);
      grid.appendChild(W.h('div', { style: { overflowX: 'auto' } }, table));
      grid.hidden = false;
      outRow.hidden = false;
      update();
    }
    btnMark.onclick = function () { build(); btnMark.textContent = 'Mark again'; };
    btnReset.onclick = function () { boxes.forEach(function (b) { b.checked = false; }); if (boxes.length) update(); };
  });
})();

/* lang-markit: "Mark the paragraph". <div class="widget" data-w="lang-markit" data-set="compare1"></div>
   The reader gives a student paragraph a level, then sees the examiner's level, two reasons marked in the
   paragraph, and chooses what would lift it. This file is the engine only. Sets live in window.LangMarkit,
   one file per set: widgets/lang-markit-<set>.js (see packages/P6.md, "Adding a set to lang-markit"):
   { title, task, ao, levels?: {5: 'one line', …, 1: '…'},
     paras: [{ text: 'student paragraph with [[1|marked words]] and [[2|more words]]', level: 1-5,
               reasons: ['about tag 1', 'about tag 2'], near: { low: 'if the reader said one lower', high: '… one higher' },
               ask?: 'question above the lifts', lifts: [[text, ok, why] x3, one ok] }] } */
(function () {
  'use strict';
  const SETS = window.LangMarkit = window.LangMarkit || {};
  const NAMES = { 5: 'Sophisticated', 4: 'Detailed', 3: 'Clear', 2: 'Limited', 1: 'Basic' };
  const GENERIC = {
    5: 'One idea, proved closely, fitted to reader and purpose.',
    4: 'Close and well-chosen; a real reason for the effect.',
    3: 'Accurate and clear; effects stated but not developed.',
    2: 'Some features; effects general or missing.',
    1: 'Retells or asserts; almost no features.'
  };

  function parse(s) {
    return String(s).split(/(\[\[\d\|[^\]]+\]\])/).filter(Boolean).map(function (p) {
      const m = /^\[\[(\d)\|([^\]]+)\]\]$/.exec(p);
      return m ? { tag: m[1], text: m[2] } : { text: p };
    });
  }
  function good(p) {
    return p && typeof p.text === 'string' && NAMES[p.level] && Array.isArray(p.reasons) && Array.isArray(p.lifts) && p.lifts.length > 1;
  }

  W.register('lang-markit', function (el, opts) {
    const h = W.h, name = opts.set || 'compare1';
    const set = Object.prototype.hasOwnProperty.call(SETS, name) ? SETS[name] : null;
    const { body } = W.frame(el, 'Mark the paragraph', set && set.title ? set.title : 'Give a level, then see why');
    if (!set || !Array.isArray(set.paras) || !set.paras.length || !set.paras.every(good)) {
      body.append(h('p', { class: 'w-err', text: 'There is no usable set of paragraphs called "' + name + '".' }));
      return;
    }
    const levels = set.levels || GENERIC, paras = set.paras;
    let at = 0, said = [];

    if (set.task) body.append(h('p', { style: { margin: '0 0 4px' } }, h('strong', { text: 'Task: ' }), set.task));
    if (set.ao) body.append(h('p', { class: 'w-note', style: { margin: '0 0 10px' }, text: set.ao }));
    const work = h('div', {});
    const rows = h('tbody', {});
    const total = h('p', { 'aria-live': 'polite', style: { margin: '6px 0 0' } });
    body.append(work,
      h('table', { style: { marginTop: '12px', width: '100%' } },
        h('caption', { class: 'w-lab', style: { textAlign: 'left' }, text: 'Your marks against the examiner\'s' }),
        h('thead', {}, h('tr', {}, h('th', { scope: 'col', text: 'Paragraph' }), h('th', { scope: 'col', text: 'You said' }), h('th', { scope: 'col', text: 'Examiner said' }))),
        rows),
      total,
      h('p', { class: 'w-note', text: 'A real examiner marks the whole answer. Here you judge one paragraph, to train your eye for what separates the levels.' }));

    function choice(text) {
      return h('button', { type: 'button', class: 'btn btn-sec', 'aria-pressed': 'false', style: { display: 'block', width: '100%', textAlign: 'left', whiteSpace: 'normal', margin: '0 0 6px' }, text: text });
    }
    function paragraph(p, tagged) {
      const q = h('p', { style: { margin: '6px 0 12px', padding: '2px 0 2px 12px', borderLeft: '3px solid var(--rule)', lineHeight: '1.7' } });
      parse(p.text).forEach(function (part) {
        if (!part.tag || !tagged) { q.append(part.text); return; }
        q.append(h('strong', { text: '[' + part.tag + '] ' }), h('span', { style: { borderBottom: '2px solid var(--sc)' }, text: part.text }));
      });
      return q;
    }
    function drawTable() {
      rows.replaceChildren.apply(rows, said.map(function (s, i) {
        return h('tr', {}, h('td', { text: String(i + 1) }), h('td', { text: 'Level ' + s }), h('td', { text: 'Level ' + paras[i].level + (s === paras[i].level ? ' ✓' : '') }));
      }));
      if (said.length === paras.length) {
        const exact = said.filter(function (s, i) { return s === paras[i].level; }).length;
        const near = said.filter(function (s, i) { return Math.abs(s - paras[i].level) <= 1; }).length;
        total.textContent = 'Exactly right: ' + exact + ' of ' + paras.length + '. Within one level: ' + near + ' of ' + paras.length + '.';
      } else total.textContent = '';
    }

    function show(focus) {
      const p = paras[at];
      let marked = false;
      const head = h('p', { class: 'w-lab', tabindex: '-1', style: { margin: '0' }, text: 'Paragraph ' + (at + 1) + ' of ' + paras.length });
      let text = paragraph(p, false);
      const out = h('div', {});
      const id = W.uid('lv');
      const buttons = [5, 4, 3, 2, 1].map(function (n) {
        const b = choice(n + '  ' + NAMES[n] + ': ' + (levels[n] || GENERIC[n]));
        b.addEventListener('click', function () { mark(n); });
        return { n: n, b: b };
      });
      const group = h('div', { role: 'group', 'aria-labelledby': id }, h('p', { id: id, class: 'w-lab', style: { margin: '0 0 6px' }, text: 'Which level is it?' }), buttons.map(function (x) { return x.b; }));
      const already = h('p', { 'aria-live': 'polite', style: { margin: '0' } });
      group.append(already);

      function mark(n) {
        if (marked) { already.textContent = 'You have marked this paragraph: Level ' + said[at] + '. Read the reasons below, then go to the next one.'; return; }
        marked = true;
        said[at] = n;
        buttons.forEach(function (x) {
          const label = x.n + '  ' + NAMES[x.n] + ': ' + (levels[x.n] || GENERIC[x.n]);
          let extra = '';
          if (x.n === n) { x.b.setAttribute('aria-pressed', 'true'); extra += ' (your mark)'; x.b.style.borderColor = 'var(--sc)'; }
          if (x.n === p.level) { extra += ' ✓ (examiner)'; x.b.style.borderColor = 'var(--ok)'; }
          x.b.textContent = label + extra;
        });
        const fresh = paragraph(p, true);
        text.replaceWith(fresh);
        text = fresh;
        feedback(n);
        drawTable();
      }

      function feedback(n) {
        const gap = n - p.level, near = p.near || {};
        let line;
        if (gap === 0) line = 'You have it: the examiner gives this Level ' + p.level + ' as well.';
        else if (Math.abs(gap) === 1) line = 'Close: ' + ((gap < 0 ? near.low : near.high) || 'the two levels are neighbours, so read the reasons below.');
        else line = 'You said Level ' + n + ', ' + Math.abs(gap) + ' levels ' + (gap < 0 ? 'lower' : 'higher') + '. Read the two marked places, then the reasons.';
        const title = h('h4', { tabindex: '-1', style: { margin: '10px 0 6px' }, text: 'Examiner: Level ' + p.level + ', ' + NAMES[p.level].toLowerCase() + '. You said Level ' + n + '.' });
        const reasons = h('ul', { style: { paddingLeft: '18px', margin: '0 0 10px' } }, p.reasons.map(function (r, i) {
          return h('li', {}, h('strong', { text: '[' + (i + 1) + '] ' }), r);
        }));
        const why = h('p', { 'aria-live': 'polite', style: { margin: '4px 0 8px', minHeight: '1.4em' } });
        const lid = W.uid('li');
        // sets list the best lift first: turn the list so that its place changes from paragraph to paragraph
        const cut = p.lifts.length - (at + 1) % p.lifts.length;
        const lifts = p.lifts.slice(cut).concat(p.lifts.slice(0, cut)).map(function (o) {
          const b = choice(o[0]);
          b.addEventListener('click', function () {
            b.setAttribute('aria-pressed', 'true');
            b.textContent = (o[1] ? '✓ ' : '✗ ') + o[0];
            b.style.borderColor = o[1] ? 'var(--ok)' : 'var(--red)';
            why.textContent = (o[1] ? 'Best choice. ' : 'Not the best. ') + o[2];
          });
          return b;
        });
        const next = h('button', { type: 'button', class: 'btn', text: at + 1 < paras.length ? 'Next paragraph' : 'Start again' });
        next.addEventListener('click', function () {
          if (at + 1 < paras.length) at++;
          else { at = 0; said = []; drawTable(); }
          show(true);
        });
        out.replaceChildren(title, h('p', { style: { margin: '0 0 8px' }, text: line }), reasons,
          h('div', { role: 'group', 'aria-labelledby': lid }, h('p', { id: lid, class: 'w-lab', style: { margin: '0 0 6px' }, text: p.ask || 'What would lift it? Choose the best.' }), lifts, why),
          next);
        title.focus();
      }

      work.replaceChildren(head, text, group, out);
      if (focus) head.focus();
    }
    show(false);
  });
})();

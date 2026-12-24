// eng-matrix: a weighted decision matrix with a sensitivity test.
// data-options="A,B,C" data-criteria="Cost:5,Strength:4" data-scores="4,2; 3,5; 1,1" (one row per option, one score per criterion)
(function () {
  'use strict';
  const DEF = {
    options: ['Pin and holes', 'Crank and screw', 'Electric actuator'],
    criteria: [['Low cost', 8], ['Easy to adjust', 6], ['Stability', 7], ['Easy to maintain', 4]],
    scores: [[5, 1, 4, 5], [3, 4, 4, 4], [1, 5, 3, 2]]
  };
  const EPS = 1e-9;
  const num = (x) => (String(x).trim() === '' ? NaN : Number(x));
  const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
  const show = (x) => String(Math.round(x * 100) / 100);

  // read the data attributes; every problem is listed in bad and replaced by something usable
  function parse(opts) {
    const bad = [];
    let options = DEF.options.slice(), criteria = DEF.criteria.map((c) => c.slice()), scores = null;
    let custom = false;
    if (opts.options !== undefined) {
      const list = String(opts.options).split(',').map((s) => s.trim()).filter(Boolean);
      if (list.length >= 2) { options = list.slice(0, 5); custom = true; if (list.length > 5) bad.push('only the first 5 options are used'); }
      else bad.push('data-options needs at least 2 names');
    }
    if (opts.criteria !== undefined) {
      const list = String(opts.criteria).split(',').map((s) => s.trim()).filter(Boolean).map((s) => {
        const i = s.lastIndexOf(':');
        const name = (i < 0 ? s : s.slice(0, i)).trim();
        let w = i < 0 ? NaN : num(s.slice(i + 1));
        if (!Number.isFinite(w)) { bad.push('no weight for ' + (name || 'a criterion') + ', so 5 is used'); w = 5; }
        else if (w < 0 || w > 10) { bad.push('weights are limited to 0 to 10'); w = clamp(w, 0, 10); }
        return [name || 'Criterion', w];
      });
      if (list.length) { criteria = list.slice(0, 8); custom = true; if (list.length > 8) bad.push('only the first 8 criteria are used'); }
      else bad.push('data-criteria is empty');
    }
    const rows = opts.scores !== undefined ? String(opts.scores).split(';').filter((r) => r.trim() !== '') : null;
    if (rows) custom = true;
    let missing = false, outside = false;
    scores = options.map((_, i) => criteria.map((__, k) => {
      if (!rows) return !custom && DEF.scores[i] ? DEF.scores[i][k] : 3;
      const x = num((rows[i] || '').split(',')[k] === undefined ? '' : (rows[i] || '').split(',')[k]);
      if (!Number.isFinite(x)) { missing = true; return 3; }
      if (x < 1 || x > 5) outside = true;
      return clamp(x, 1, 5);
    }));
    if (missing) bad.push('some scores are missing, so 3 is used');
    if (outside) bad.push('scores are limited to 1 to 5');
    return { options, criteria, scores, bad };
  }

  const totals = (weights, scores) => scores.map((row) => row.reduce((t, s, k) => t + weights[k] * s, 0));
  const winners = (t) => { const top = Math.max.apply(null, t); return t.map((v, i) => i).filter((i) => t[i] > top - EPS); };
  // options in order of total, with shared places
  function rank(t) {
    return t.map((v, i) => ({ i, v })).sort((a, b) => b.v - a.v || a.i - b.i)
      .map((o) => ({ i: o.i, total: o.v, place: 1 + t.filter((x) => x > o.v + EPS).length, joint: t.filter((x) => Math.abs(x - o.v) <= EPS).length > 1 }));
  }
  // walk the weight of criterion k up and down in whole numbers until the winner (or the set of joint winners) changes
  function sensitivity(weights, scores, k) {
    const now = winners(totals(weights, scores)), key = now.join();
    const at = (w) => { const ws = weights.slice(); ws[k] = w; return winners(totals(ws, scores)); };
    const walk = (dir) => {
      const found = [];
      for (let w = dir > 0 ? Math.floor(weights[k] + EPS) + 1 : Math.ceil(weights[k] - EPS) - 1; w >= 0 && w <= 10; w += dir) {
        const win = at(w);
        if (win.join() === key) continue;
        if (!found.length) found.push({ w, winners: win });
        // after a tie, keep going to the first weight with a different outright winner
        if (win.length === 1 && !(now.length === 1 && win[0] === now[0])) { if (found[0].w !== w) found.push({ w, winners: win }); break; }
      }
      return found;
    };
    return { now, up: walk(1), down: walk(-1) };
  }

  const names = (list, options) => list.map((i) => options[i]).join(' and ');
  function sensitivityText(res, weights, options, criteria, k) {
    if (weights.every((w) => w <= EPS)) return 'All weights are zero, so nothing can be chosen.';
    const name = criteria[k][0], cur = show(weights[k]);
    const say = (step) => name + ' weight ' + cur + ' → ' + step.w + (step.winners.length > 1 ? ' makes ' + names(step.winners, options) + ' tie' : ' makes ' + options[step.winners[0]] + ' the winner');
    const steps = res.up.concat(res.down);
    if (!steps.length) return 'Changing only the weight of ' + name + ' (0 to 10) never changes the result: ' + names(res.now, options) + (res.now.length > 1 ? ' stay tied.' : ' always wins.');
    return steps.map(say).join('. ') + '.';
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { parse, totals, winners, rank, sensitivity, sensitivityText, DEF }; return; }

  W.register('eng-matrix', function (el, opts) {
    const { body } = W.frame(el, 'Weighted decision matrix', 'Total = weight × score, added down each column');
    const data = parse(opts);
    const { options, criteria } = data;
    let weights = criteria.map((c) => c[1]);
    let scores = data.scores.map((r) => r.slice());
    let pick = 0;

    if (data.bad.length) body.append(W.h('p', { class: 'w-err', text: 'Adjusted: ' + data.bad.join('; ') + '.' }));
    const err = W.h('p', { class: 'w-err', role: 'alert' });
    err.style.display = 'none';
    const problems = new Map();
    function note(key, message) {
      if (message) problems.set(key, message); else problems.delete(key);
      err.textContent = Array.from(problems.values()).join(' ');
      err.style.display = problems.size ? '' : 'none';
    }

    const inputs = [];
    function box(label, value, lo, hi, key, set) {
      const input = W.h('input', { type: 'number', min: String(lo), max: String(hi), step: '1', 'aria-label': label, inputmode: 'numeric' });
      input.value = show(value);
      input.style.width = '3.4em'; input.style.minWidth = '0'; input.style.padding = '4px 2px'; input.style.textAlign = 'center';
      input.addEventListener('input', () => {
        const x = num(input.value);
        if (!Number.isFinite(x) || x < lo || x > hi) {
          input.setAttribute('aria-invalid', 'true');
          note(key, label + ' must be a number from ' + lo + ' to ' + hi + '; the last good value is still used.');
          return;
        }
        input.removeAttribute('aria-invalid'); note(key, '');
        set(x); update();
      });
      inputs.push({ input, key });
      return input;
    }

    const cell = (tag, text, style) => W.h(tag, { text, style: Object.assign({ padding: '4px 3px', textAlign: 'center' }, style || {}) });
    const table = W.h('table', { style: { width: '100%', borderCollapse: 'collapse', fontSize: '0.9em', margin: '0' } });
    const head = W.h('tr', null, cell('th', 'Criterion', { textAlign: 'left' }), cell('th', 'Weight'));
    options.forEach((o) => head.append(cell('th', o)));
    head.querySelectorAll('th').forEach((th) => th.setAttribute('scope', 'col'));
    table.append(W.h('thead', null, head));
    const tb = W.h('tbody');
    const weightInputs = [], scoreInputs = scores.map(() => []);
    criteria.forEach((c, k) => {
      const tr = W.h('tr', null, W.h('th', { scope: 'row', text: c[0], style: { textAlign: 'left', padding: '4px 3px', fontWeight: '600' } }));
      const wi = box('Weight of ' + c[0], weights[k], 0, 10, 'w' + k, (x) => { weights[k] = x; });
      weightInputs.push(wi);
      tr.append(W.h('td', { style: { textAlign: 'center', padding: '4px 3px', borderRight: '2px solid var(--rule)' } }, wi));
      options.forEach((o, i) => {
        const si = box('Score of ' + o + ' for ' + c[0], scores[i][k], 1, 5, 's' + i + '-' + k, (x) => { scores[i][k] = x; });
        scoreInputs[i][k] = si;
        tr.append(W.h('td', { style: { textAlign: 'center', padding: '4px 3px' } }, si));
      });
      tb.append(tr);
    });
    const totalRow = W.h('tr', null, W.h('th', { scope: 'row', text: 'Total', style: { textAlign: 'left', padding: '4px 3px' } }), cell('td', ''));
    const totalCells = options.map(() => { const td = cell('td', '', { fontWeight: '700' }); totalRow.append(td); return td; });
    tb.append(totalRow);
    table.append(tb);
    const scroller = W.h('div', { style: { overflowX: 'auto', maxWidth: '100%' }, role: 'group', 'aria-label': 'Scores and weights' }, table);
    body.append(scroller, err);

    const ranking = W.h('p', { 'aria-live': 'polite', style: { fontWeight: '600' } });
    const bars = W.h('div', { 'aria-hidden': 'true' });
    body.append(bars, ranking);

    const select = W.h('select', { onchange: () => { pick = Number(select.value); update(); } });
    criteria.forEach((c, k) => select.append(W.h('option', { value: String(k), text: c[0] })));
    body.append(W.h('div', { class: 'w-row' }, W.h('label', { class: 'w-ctl' }, W.h('span', { class: 'w-lab', text: 'Sensitivity: test the weight of' }), select)));
    const sens = W.h('p', { 'aria-live': 'polite' });
    body.append(sens);

    const reset = W.h('button', { class: 'btn btn-sm btn-sec', type: 'button', text: 'Reset', onclick: () => {
      weights = criteria.map((c) => c[1]);
      scores = data.scores.map((r) => r.slice());
      weights.forEach((w, k) => { weightInputs[k].value = show(w); });
      scores.forEach((r, i) => r.forEach((s, k) => { scoreInputs[i][k].value = show(s); }));
      inputs.forEach((x) => { x.input.removeAttribute('aria-invalid'); note(x.key, ''); });
      update();
      W.say(el, 'Reset to the starting weights and scores.');
    } });
    body.append(W.h('div', { class: 'w-row' }, reset));
    body.append(W.h('p', { class: 'w-note', text: 'Scores run from 1 (poor) to 5 (excellent), weights from 0 to 10. Change one weight and watch the ranking.' }));

    function update() {
      const t = totals(weights, scores), order = rank(t), most = 5 * weights.reduce((a, b) => a + b, 0);
      totalCells.forEach((td, i) => { td.textContent = show(t[i]); });
      bars.textContent = '';
      options.forEach((o, i) => {
        const lead = most > 0 && order[0].total - t[i] <= EPS;
        const width = most > 0 ? (100 * t[i]) / most : 0;
        bars.append(W.h('div', { style: { margin: '8px 0' } },
          W.h('div', { class: 'w-lab', text: o + ': ' + show(t[i]) + (lead ? (winners(t).length > 1 ? ' (joint highest)' : ' (highest)') : '') }),
          W.h('div', { style: { height: '12px', border: '1px solid var(--rule)', borderRadius: '6px', overflow: 'hidden' } },
            W.h('div', { style: { height: '100%', width: width + '%', background: lead ? 'var(--sc)' : 'var(--ink-3)' } }))));
      });
      ranking.textContent = most > 0
        ? 'Ranking: ' + order.map((r) => (r.joint ? 'joint ' : '') + ['1st', '2nd', '3rd', '4th', '5th'][r.place - 1] + ' ' + options[r.i] + ' (' + show(r.total) + ' of ' + show(most) + ')').join(', ') + '.'
        : 'All weights are zero, so there is no ranking.';
      sens.textContent = sensitivityText(sensitivity(weights, scores, pick), weights, options, criteria, pick);
    }
    update();
  });
})();

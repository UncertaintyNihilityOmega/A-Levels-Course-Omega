/* Widget lat-clause (package P7): a key for naming a Latin subordinate clause. A sentence stays on top; questions come one at a time until the clause has its name.
   TEMPLATE: data/lat_clause_build.py fills in DATA and writes widgets/lat-clause.js. Edit this file, not the generated one.
   Attributes: data-set="ut" (also cum, indirect, time, si, all; default all) · data-start="3" (the sentence to open at, counted from 1).
   Used in lat.g.purpose (ut), lat.g.commands (indirect), lat.g.time (cum, time), lat.g.conditionals (si); later packages may reuse it (data-set="all"). */
(function () {
  'use strict';
  const DATA = /*DATA*/null;
  const SET_TITLE = { ut: 'purpose, result and other ut clauses', cum: 'cum clauses', indirect: 'indirect commands, questions, fear and prevention', time: 'time, cause and concession', si: 'conditions (si, nisi, sin)', all: 'every kind of clause' };

  function pick(opts, name) { if (!opts) return undefined; return opts[name] !== undefined ? opts[name] : opts['data-' + name]; }
  function parseOpts(opts) {
    const bad = [], raw = pick(opts, 'set');
    let set = String(raw == null ? 'all' : raw).toLowerCase().replace(/\s+/g, '');
    if (!DATA.sets[set]) { if (set !== '') bad.push('set=' + set); set = 'all'; }
    const ids = DATA.sets[set];
    let start = parseInt(pick(opts, 'start'), 10);
    if (!(start >= 1 && start <= ids.length)) start = 1;
    return { set: set, ids: ids, start: start - 1, bad: bad };
  }
  // ---- the key: a run through the tree for one sentence
  function newRun(id) { return { id: id, s: DATA.sentences[id], trail: [], node: 'root', done: false, leaf: null, wrongs: 0 }; }
  function expected(run) { return run.s.path[run.trail.length]; }
  function choose(run, optId) {
    if (run.done) return { ok: false, msg: 'This sentence is finished: go back a step or choose the next sentence.' };
    const node = DATA.tree[run.node];
    const opt = node.opts.filter(function (o) { return o.id === optId; })[0];
    if (!opt) return { ok: false, msg: 'That is not one of the answers.' };
    if (optId !== expected(run)) { run.wrongs += 1; return { ok: false, msg: opt.no, opt: opt }; }
    run.trail.push({ node: run.node, opt: opt });
    if (DATA.tree[opt.to]) run.node = opt.to; else { run.done = true; run.leaf = DATA.leaves[opt.to]; }
    return { ok: true, opt: opt };
  }
  function back(run) {
    if (!run.trail.length) return false;
    const last = run.trail.pop(); run.node = last.node; run.done = false; run.leaf = null; return true;
  }
  function restart(run) { run.trail = []; run.node = 'root'; run.done = false; run.leaf = null; run.wrongs = 0; }
  function trailText(run) { return run.trail.map(function (t) { return t.opt.tr; }).join(' → '); }
  const core = { parseOpts: parseOpts, newRun: newRun, choose: choose, back: back, restart: restart, trailText: trailText, DATA: DATA };
  if (typeof module !== 'undefined' && module.exports) module.exports = core;
  if (typeof W === 'undefined' || !W.register) return;

  W.register('lat-clause', function (el, opts) {
    function mk(tag, cls, attrs, text) {
      const n = W.h(tag, cls ? { class: cls } : {});
      if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
      if (text != null) n.textContent = text;
      return n;
    }
    const cfg = parseOpts(opts);
    const frame = W.frame(el, 'Name the clause', 'One question at a time: ' + SET_TITLE[cfg.set]);
    const body = frame.body;
    if (cfg.bad.length) body.appendChild(mk('p', 'w-err', { role: 'alert' }, 'Not understood in the data attributes: ' + cfg.bad.join(', ') + '. Sets: ut, cum, indirect, time, si, all. Showing all.'));
    const area = mk('div');
    body.appendChild(area);
    let idx = cfg.start, run = newRun(cfg.ids[idx]), fb = '', focus = 'none', lastOpt = '';
    const scores = {}; // sentence position -> wrong turns, once finished
    function setLine() {
      const n = cfg.ids.length, done = Object.keys(scores).length;
      const clean = Object.keys(scores).filter(function (k) { return scores[k] === 0; }).length;
      return done === n ? 'Set finished: all ' + n + ' sentences named, ' + clean + ' of them with no wrong turns. Start the set again or go back to any sentence.'
        : 'Sentences finished in this set: ' + done + ' of ' + n + '.';
    }

    function btn(label, onclick, extra) {
      const b = mk('button', 'btn btn-sec' + (extra || ''), { type: 'button' }, label);
      b.onclick = onclick; return b;
    }
    function render() {
      area.textContent = '';
      const s = run.s, set = cfg.ids;
      area.appendChild(mk('p', 'w-lab', null, 'Sentence ' + (idx + 1) + ' of ' + set.length + '. Name the clause in bold.'));
      // the sentence, with the clause in bold
      const card = mk('div'); card.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:10px 12px;margin:6px 0 10px;background:var(--card)';
      const la = mk('p', null, { lang: 'la' }); la.style.cssText = 'margin:0 0 6px;font-size:1.1em;line-height:1.5;font-style:italic';
      const at = s.la.indexOf(s.focus);
      if (at >= 0) {
        la.appendChild(document.createTextNode(s.la.slice(0, at)));
        const st = mk('strong', null, null, s.focus); la.appendChild(st);
        la.appendChild(document.createTextNode(s.la.slice(at + s.focus.length)));
      } else la.appendChild(document.createTextNode(s.la));
      card.appendChild(la);
      card.appendChild(mk('p', 'w-lab', null, s.ref ? s.ref : 'Made up for practice (ours)'));
      card.appendChild(mk('p', 'w-lab', null, 'Words: ' + s.words));
      area.appendChild(card);
      // the question, or the answer
      if (!run.done) {
        const node = DATA.tree[run.node];
        const qid = W.uid('lat-clause-q');
        area.appendChild(mk('p', null, { id: qid }, 'Question ' + (run.trail.length + 1) + ': ' + node.q));
        const grp = mk('div', null, { role: 'group', 'aria-labelledby': qid });
        grp.style.cssText = 'display:flex;flex-direction:column;gap:6px;margin:6px 0';
        node.opts.forEach(function (o) {
          const b = btn(o.t, function () { pick1(o.id); });
          b.style.cssText = 'text-align:left;white-space:normal;height:auto';
          b.setAttribute('data-opt', o.id); grp.appendChild(b);
        });
        area.appendChild(grp);
        if (fb) area.appendChild(mk('p', 'w-note', null, 'Not this one. ' + fb));
      } else {
        const res = mk('div', null, { role: 'status' });
        res.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:10px 12px;margin:6px 0';
        res.appendChild(mk('p', null, null, 'Clause: ' + (s.name || run.leaf.name)));
        res.firstChild.style.fontWeight = '700';
        res.appendChild(mk('p', 'w-note', null, 'What it means: ' + run.leaf.gloss + '.'));
        res.appendChild(mk('p', null, null, 'Literal: ' + s.lit + '.'));
        res.appendChild(mk('p', null, null, 'Natural English: ' + s.nat));
        res.appendChild(mk('p', 'w-note', null, 'Why: ' + s.why));
        res.appendChild(mk('p', 'w-lab', null, run.wrongs === 0 ? 'No wrong turns.' : 'Wrong turns: ' + run.wrongs + '.'));
        res.appendChild(mk('p', 'w-lab', null, setLine()));
        area.appendChild(res);
      }
      area.appendChild(mk('p', 'w-lab', null, run.trail.length ? 'Your answers so far: ' + trailText(run) : 'Your answers so far: none yet.'));
      // controls
      const row = mk('div', 'w-row'); row.style.cssText = 'gap:6px;margin-top:6px';
      const bBack = btn('Back one step', function () { back(run); fb = ''; focus = 'first'; render(); W.say(el, 'Back one step.'); });
      if (!run.trail.length) bBack.disabled = true;
      row.appendChild(bBack);
      row.appendChild(btn('Start this sentence again', function () { restart(run); fb = ''; focus = 'first'; render(); }));
      row.appendChild(btn('Previous sentence', function () { go(-1); }));
      const lastOne = idx === set.length - 1;
      const bNext = btn(lastOne && run.done ? 'Start the set again' : 'Next sentence', function () { go(1); }, run.done ? ' btn-primary' : ''); bNext.setAttribute('data-role', 'next');
      row.appendChild(bNext);
      area.appendChild(row);
      area.appendChild(mk('p', 'w-note', null, 'Try: say the first word of the bold clause, read the verb ending, then answer. A wrong turn costs nothing: read why and try again.'));
      // focus
      const f = focus; focus = 'none';
      if (f === 'first') { const b = area.querySelector('[data-opt]') || area.querySelector('[data-role="next"]'); if (b) b.focus(); }
      else if (f === 'next') { const b = area.querySelector('[data-role="next"]'); if (b) b.focus(); }
      else if (f === 'same') { const b = area.querySelector('[data-opt="' + lastOpt + '"]'); if (b) b.focus(); }
    }
    function pick1(optId) {
      const r = choose(run, optId);
      if (r.ok) {
        fb = ''; focus = run.done ? 'next' : 'first';
        if (run.done) scores[idx] = run.wrongs;
        render();
        W.say(el, run.done ? 'Finished: ' + (run.s.name || run.leaf.name) + '. ' + setLine()
          : 'Right. Question ' + (run.trail.length + 1) + ': ' + DATA.tree[run.node].q);
      }
      else { fb = r.msg; lastOpt = optId; focus = 'same'; render(); W.say(el, 'Not this one. ' + r.msg); }
    }
    function go(d) {
      const again = d > 0 && idx === cfg.ids.length - 1 && run.done;
      if (again) Object.keys(scores).forEach(function (k) { delete scores[k]; });
      idx = (idx + d + cfg.ids.length) % cfg.ids.length; run = newRun(cfg.ids[idx]); fb = ''; focus = 'first'; render();
      W.say(el, (again ? 'The set starts again. ' : '') + 'Sentence ' + (idx + 1) + ' of ' + cfg.ids.length + '.');
    }
    render();
  });
})();

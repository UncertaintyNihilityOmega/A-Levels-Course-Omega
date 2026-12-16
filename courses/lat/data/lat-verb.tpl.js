/* Widget lat-verb (package P2): build a Latin verb form from its parts, then name a form.
   TEMPLATE: data/lat_verb_build.py fills in DATA and writes widgets/lat-verb.js. Edit this file, not the generated one.
   Attributes: data-verbs="amo,moneo,rego,capio,audio" data-tenses="pres,impf,fut" (also perf, plup, futp) data-voice="act" (or pass, or act,pass) data-mood="ind" (or subj, or ind,subj); data-mode="quiz" starts on the second tab. */
(function () {
  'use strict';
  const DATA = /*DATA*/null;
  const TENSE_NAME = { pres: 'present', imp: 'imperfect', fut: 'future', perf: 'perfect', plup: 'pluperfect', futp: 'future perfect' };
  const TENSE_ORDER = ['pres', 'imp', 'fut', 'perf', 'plup', 'futp'];
  const ATTR_TENSE = { pres: 'pres', impf: 'imp', imp: 'imp', fut: 'fut', perf: 'perf', plup: 'plup', futp: 'futp' };
  const MOOD_NAME = { ind: 'indicative', subj: 'subjunctive' };
  const VOICE_NAME = { act: 'active', pass: 'passive' };
  const PERSON = ['1st person singular', '2nd person singular', '3rd person singular', '1st person plural', '2nd person plural', '3rd person plural'];
  const PERSON_BTN = ['I', 'you (one)', 'he, she, it', 'we', 'you (all)', 'they'];
  const MAC = { 'ā': 'a', 'ē': 'e', 'ī': 'i', 'ō': 'o', 'ū': 'u', 'ȳ': 'y', 'Ā': 'A', 'Ē': 'E', 'Ī': 'I', 'Ō': 'O', 'Ū': 'U' };
  function strip(s) { return String(s).replace(/[āēīōūȳĀĒĪŌŪ]/g, function (c) { return MAC[c] || c; }).toLowerCase(); }
  function words(raw) { return String(raw == null ? '' : raw).split(/[\s,;]+/).map(function (x) { return strip(x.trim()); }).filter(Boolean); }
  function pick(opts, name) { if (!opts) return undefined; return opts[name] !== undefined ? opts[name] : opts['data-' + name]; }

  // the attributes: returns {verbs, combos, bad, multiVoice, multiMood}
  function parseOpts(opts) {
    const bad = [], ids = Object.keys(DATA.verbs);
    const given = words(pick(opts, 'verbs'));
    const verbs = [];
    (given.length ? given : ids).forEach(function (k) {
      if (ids.indexOf(k) >= 0) { if (verbs.indexOf(k) < 0) verbs.push(k); } else if (bad.indexOf(k) < 0) bad.push(k);
    });
    const tg = words(pick(opts, 'tenses')), tenses = [];
    (tg.length ? tg : ['pres', 'impf', 'fut']).forEach(function (k) {
      const t = ATTR_TENSE[k];
      if (t) { if (tenses.indexOf(t) < 0) tenses.push(t); } else if (bad.indexOf(k) < 0) bad.push(k);
    });
    tenses.sort(function (a, b) { return TENSE_ORDER.indexOf(a) - TENSE_ORDER.indexOf(b); });
    const vg = words(pick(opts, 'voice')), voices = [];
    (vg.length ? vg : ['act']).forEach(function (k) {
      if (k === 'act' || k === 'pass') { if (voices.indexOf(k) < 0) voices.push(k); } else if (bad.indexOf(k) < 0) bad.push(k);
    });
    const mg = words(pick(opts, 'mood')), moods = [];
    (mg.length ? mg : ['ind']).forEach(function (k) {
      if (k === 'ind' || k === 'subj') { if (moods.indexOf(k) < 0) moods.push(k); } else if (bad.indexOf(k) < 0) bad.push(k);
    });
    const combos = [];
    if (verbs.length) {
      const forms = DATA.verbs[verbs[0]].forms;
      moods.forEach(function (m) { voices.forEach(function (v) { tenses.forEach(function (t) {
        const key = t + '.' + m + '.' + v;
        if (forms[key]) combos.push({ t: t, m: m, v: v, key: key });
      }); }); });
    }
    return { verbs: verbs, combos: combos, bad: bad, voices: voices, moods: moods };
  }

  function formsOf(v, key) { return v.forms[key].split('|'); }

  // ---- taking a form apart: [{t: text, l: label}], the pieces always join up to the form
  const ACT = [['ō', 'm'], ['s'], ['t'], ['mus'], ['tis'], ['nt']];
  const PASS = [['r'], ['ris'], ['tur'], ['mur'], ['minī'], ['ntur']];
  const PERF_END = ['ī', 'istī', 'it', 'imus', 'istis', 'ērunt'];
  function endOf(rest, cands) { let best = ''; cands.forEach(function (c) { if (rest.length >= c.length && rest.slice(rest.length - c.length) === c && c.length > best.length) best = c; }); return best; }
  function split(v, t, m, voice, i) {
    const form = formsOf(v, t + '.' + m + '.' + voice)[i];
    const whole = [{ t: form, l: 'the whole form' }];
    if (voice === 'pass' && (t === 'perf' || t === 'plup' || t === 'futp')) {
      const p = form.split(' ');
      if (p.length !== 2) return whole;
      return [{ t: p[0], l: 'perfect participle (agrees with the subject)' }, { t: p[1], l: 'part of sum: person and tense' }];
    }
    if (voice === 'act' && (t === 'perf' || t === 'plup' || t === 'futp')) {
      const ps = v.pstem;
      if (form.slice(0, ps.length) !== ps) return whole;
      const rest = form.slice(ps.length);
      if (t === 'perf' && m === 'ind') return [{ t: ps, l: 'perfect stem' }, { t: rest, l: 'perfect ending (person)' }];
      const e = endOf(rest, ACT[i]);
      if (!e) return whole;
      const sign = rest.slice(0, rest.length - e.length);
      if (!sign) return whole;
      return [{ t: ps, l: 'perfect stem' }, { t: sign, l: m === 'subj' ? 'tense and mood sign' : 'tense sign' }, { t: e, l: 'person ending' }];
    }
    const s = v.stem;
    if (form.slice(0, s.length) !== s) return whole;
    const rest = form.slice(s.length);
    const e = endOf(rest, (voice === 'act' ? ACT : PASS)[i]);
    if (!e) return whole;
    const x = rest.slice(0, rest.length - e.length);
    const out = [{ t: s, l: 'stem' }];
    if (t === 'pres') { if (x) out.push({ t: x, l: m === 'subj' ? 'mood vowel' : 'link vowel' }); }
    else if (t === 'imp' && m === 'ind') {
      const b = x.indexOf('b'); if (b < 0) return whole;
      if (b > 0) out.push({ t: x.slice(0, b), l: 'link vowel' });
      out.push({ t: x.slice(b), l: 'tense sign' });
    } else if (t === 'imp') {
      const r = x.indexOf('r'); if (r < 0) return whole;
      if (r > 0) out.push({ t: x.slice(0, r), l: 'link vowel' });
      out.push({ t: x.slice(r), l: 'tense and mood sign' });
    } else if (t === 'fut') {
      if (v.conj === '1' || v.conj === '2') {
        out.push({ t: x.slice(0, 1), l: 'link vowel' });
        if (x.length > 1) out.push({ t: x.slice(1), l: 'tense sign' });
      } else if (x) out.push({ t: x, l: 'tense sign' });
    } else return whole;
    out.push({ t: e, l: 'person ending' });
    return out;
  }

  // ---- English
  function english(v, t, m, voice, i) {
    const e = v.en, pr = ['I', 'you', 'he/she/it', 'we', 'you (all)', 'they'][i];
    const be = ['am', 'are', 'is', 'are', 'are', 'are'][i], was = ['was', 'were', 'was', 'were', 'were', 'were'][i];
    const have = ['have', 'have', 'has', 'have', 'have', 'have'][i], will = (i === 0 || i === 3) ? 'shall' : 'will';
    const base = i === 2 ? e.s : e.base, doo = i === 2 ? 'does' : 'do';
    if (m === 'subj') return { main: '', alt: '', note: 'This is a subjunctive form. Its English depends on the clause it stands in: often "may", "would" or "should" with the verb "' + e.base + '". See The subjunctive: forms and sequence of tenses.' };
    if (voice === 'act') {
      switch (t) {
        case 'pres': return { main: pr + ' ' + base, alt: pr + ' ' + be + ' ' + e.ing + ', ' + pr + ' ' + doo + ' ' + e.base };
        case 'imp': return { main: pr + ' ' + was + ' ' + e.ing, alt: pr + ' used to ' + e.base + ', ' + pr + ' kept on ' + e.ing };
        case 'fut': return { main: pr + ' ' + will + ' ' + e.base, alt: '' };
        case 'perf': return { main: pr + ' ' + e.past, alt: pr + ' ' + have + ' ' + e.pp };
        case 'plup': return { main: pr + ' had ' + e.pp, alt: '' };
        default: return { main: pr + ' ' + will + ' have ' + e.pp, alt: '' };
      }
    }
    switch (t) {
      case 'pres': return { main: pr + ' ' + be + ' ' + e.pp, alt: '' };
      case 'imp': return { main: pr + ' ' + was + ' being ' + e.pp, alt: pr + ' used to be ' + e.pp };
      case 'fut': return { main: pr + ' ' + will + ' be ' + e.pp, alt: '' };
      case 'perf': return { main: pr + ' ' + was + ' ' + e.pp, alt: pr + ' ' + have + ' been ' + e.pp };
      case 'plup': return { main: pr + ' had been ' + e.pp, alt: '' };
      default: return { main: pr + ' ' + will + ' have been ' + e.pp, alt: '' };
    }
  }

  // ---- the quiz
  function readings(v, combos, shown, macrons) {
    const cmp = macrons ? function (x) { return x; } : strip, out = [];
    combos.forEach(function (c) {
      formsOf(v, c.key).forEach(function (f, i) { if (cmp(f) === cmp(shown)) out.push({ c: c, i: i }); });
    });
    return out;
  }
  function describe(r, cfg) {
    let s = PERSON[r.i] + ', ' + TENSE_NAME[r.c.t];
    if (cfg.voices.length > 1) s += ', ' + VOICE_NAME[r.c.v];
    if (cfg.moods.length > 1) s += ', ' + MOOD_NAME[r.c.m];
    return s;
  }
  function makeTask(cfg, macrons, last) {
    for (let k = 0; k < 40; k++) {
      const v = DATA.verbs[cfg.verbs[Math.floor(Math.random() * cfg.verbs.length)]];
      const c = cfg.combos[Math.floor(Math.random() * cfg.combos.length)];
      const i = Math.floor(Math.random() * 6);
      const form = formsOf(v, c.key)[i], shown = macrons ? form : strip(form);
      if (last && last.shown === shown && last.v === v) continue;
      return { v: v, shown: shown, read: readings(v, cfg.combos, shown, macrons), done: false, macrons: macrons };
    }
    const v0 = DATA.verbs[cfg.verbs[0]], c0 = cfg.combos[0], f0 = formsOf(v0, c0.key)[0];
    return { v: v0, shown: macrons ? f0 : strip(f0), read: readings(v0, cfg.combos, macrons ? f0 : strip(f0), macrons), done: false, macrons: macrons };
  }
  function check(task, person, t, voice, mood) {
    const hit = task.read.filter(function (r) { return r.i === person && r.c.t === t && r.c.v === voice && r.c.m === mood; });
    return { right: hit.length > 0 };
  }
  function entryText(v, combos) {
    const needPerf = combos.some(function (c) { return c.t === 'perf' || c.t === 'plup' || c.t === 'futp'; });
    const parts = needPerf ? [v.p1, v.inf, v.perf, v.sup] : [v.p1, v.inf];
    return parts.join(', ') + " '" + v.gloss + "'";
  }
  const core = { strip: strip, parseOpts: parseOpts, split: split, english: english, readings: readings, describe: describe, makeTask: makeTask, check: check, formsOf: formsOf, entryText: entryText, DATA: DATA };
  if (typeof module !== 'undefined' && module.exports) module.exports = core;
  if (typeof W === 'undefined' || !W.register) return;

  W.register('lat-verb', function (el, opts) {
    function mk(tag, cls, attrs, text, kids) {
      const n = W.h(tag, cls ? { class: cls } : {});
      if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
      if (text != null) n.textContent = text;
      (kids || []).forEach(function (c) { n.appendChild(c); });
      return n;
    }
    const frame = W.frame(el, 'Build a Latin verb form', 'Pick a verb, a tense and a person, then see the word built from its parts');
    const body = frame.body;
    const cfg = parseOpts(opts);
    if (cfg.bad.length) body.appendChild(mk('p', 'w-err', { role: 'alert' }, 'Not understood in the data attributes: ' + cfg.bad.join(', ') + '. Verbs: ' + Object.keys(DATA.verbs).join(', ') + '. Tenses: pres, impf, fut, perf, plup, futp. Voice: act, pass. Mood: ind, subj.'));
    if (!cfg.verbs.length || !cfg.combos.length) { body.appendChild(mk('p', 'w-err', { role: 'alert' }, 'There is nothing to show for these settings. A subjunctive has no future tenses.')); return; }
    const multiV = cfg.voices.length > 1, multiM = cfg.moods.length > 1;
    const tenseSet = [];
    cfg.combos.forEach(function (c) { if (tenseSet.indexOf(c.t) < 0) tenseSet.push(c.t); });
    const tenseTxt = tenseSet.map(function (t) { return TENSE_NAME[t]; }).join(', ');

    // ---- the two modes
    const tabs = mk('div', 'w-tabs', { role: 'group', 'aria-label': 'Mode' });
    const bBuild = mk('button', 'w-tab', { type: 'button', 'aria-pressed': 'true' }, 'Build a form');
    const bQuiz = mk('button', 'w-tab', { type: 'button', 'aria-pressed': 'false' }, 'What is it?');
    tabs.appendChild(bBuild); tabs.appendChild(bQuiz); tabs.style.marginBottom = '8px';
    body.appendChild(tabs);
    const pBuild = mk('div'), pQuiz = mk('div');
    pQuiz.hidden = true;
    body.appendChild(pBuild); body.appendChild(pQuiz);

    function select(labelText, options, onchange) {
      const id = W.uid('lat-verb');
      const sel = mk('select', null, { id: id });
      options.forEach(function (o) { sel.appendChild(mk('option', null, { value: o[0] }, o[1])); });
      sel.onchange = onchange;
      const wrap = mk('label', 'w-ctl', null, null, [mk('span', 'w-lab', null, labelText), sel]);
      return { el: wrap, sel: sel };
    }
    function personRow(labelText, onpick) {
      const lab = W.uid('lat-verb-p');
      const wrap = mk('div');
      wrap.appendChild(mk('span', 'w-lab', { id: lab }, labelText));
      const row = mk('div', 'w-tabs', { role: 'group', 'aria-labelledby': lab });
      row.style.cssText = 'flex-wrap:wrap;margin:4px 0';
      const btns = PERSON_BTN.map(function (txt, i) {
        const b = mk('button', 'w-tab', { type: 'button', 'aria-pressed': 'false', 'aria-label': PERSON[i] + ' (' + txt + ')' }, txt);
        b.onclick = function () { onpick(i); }; row.appendChild(b); return b;
      });
      wrap.appendChild(row);
      return { el: wrap, btns: btns, set: function (k) { btns.forEach(function (b, i) { b.setAttribute('aria-pressed', i === k ? 'true' : 'false'); }); } };
    }
    function tenseOptions() { return tenseSet.map(function (t) { return [t, TENSE_NAME[t]]; }); }
    function boxRow(parts) {
      const row = mk('div'); row.style.cssText = 'display:flex;flex-wrap:wrap;align-items:stretch;gap:6px;margin:8px 0';
      parts.forEach(function (p, k) {
        if (k > 0) { const plus = mk('span', null, { 'aria-hidden': 'true' }, '+'); plus.style.cssText = 'align-self:center;color:var(--ink-2)'; row.appendChild(plus); }
        const big = mk('div', null, null, p.t); big.style.cssText = 'font-size:1.35em;font-style:italic;color:var(--ink);overflow-wrap:anywhere';
        const small = mk('div', 'w-lab', null, p.l); small.style.cssText = 'font-size:0.78em';
        const box = mk('div', null, null, null, [big, small]);
        box.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:6px 10px;text-align:center;background:var(--card);min-width:3em;max-width:100%';
        row.appendChild(box);
      });
      return row;
    }
    function selectedVerb(sel) { return DATA.verbs[sel.value] || DATA.verbs[cfg.verbs[0]]; }

    // ---- build mode
    const verbSel = select('Verb', cfg.verbs.map(function (k) { return [k, DATA.verbs[k].p1 + ', ' + DATA.verbs[k].inf]; }), function () { paint(); });
    const tenseSel = select('Tense', tenseOptions(), function () { paint(); });
    const voiceSel = select('Voice', cfg.voices.map(function (k) { return [k, VOICE_NAME[k]]; }), function () { fixTense(); paint(); });
    const moodSel = select('Mood', cfg.moods.map(function (k) { return [k, MOOD_NAME[k]]; }), function () { fixTense(); paint(); });
    let person = 0;
    const pers = personRow('Person', function (i) { person = i; pers.set(i); paint(); });
    const ctl = mk('div', 'w-row'); ctl.appendChild(verbSel.el); ctl.appendChild(tenseSel.el);
    if (multiV) ctl.appendChild(voiceSel.el);
    if (multiM) ctl.appendChild(moodSel.el);
    pBuild.appendChild(mk('p', 'w-note', null, 'Tenses here: ' + tenseTxt + '. Macrons are shown. Change anything and watch the boxes.'));
    pBuild.appendChild(ctl); pBuild.appendChild(pers.el);
    const out = mk('div', null, { 'aria-live': 'polite' }); out.style.marginTop = '6px';
    pBuild.appendChild(out);
    function fixTense() {
      const v = multiV ? voiceSel.sel.value : cfg.voices[0], m = multiM ? moodSel.sel.value : cfg.moods[0];
      const ok = cfg.combos.filter(function (c) { return c.v === v && c.m === m; }).map(function (c) { return c.t; });
      const cur = tenseSel.sel.value;
      tenseSel.sel.textContent = '';
      ok.forEach(function (t) { tenseSel.sel.appendChild(mk('option', null, { value: t }, TENSE_NAME[t])); });
      tenseSel.sel.value = ok.indexOf(cur) >= 0 ? cur : ok[0];
    }
    function paint() {
      const v = selectedVerb(verbSel.sel);
      const t = tenseSel.sel.value, voice = multiV ? voiceSel.sel.value : cfg.voices[0], m = multiM ? moodSel.sel.value : cfg.moods[0];
      out.textContent = '';
      if (!v.forms[t + '.' + m + '.' + voice]) { out.appendChild(mk('p', 'w-err', null, 'No such form.')); return; }
      const form = formsOf(v, t + '.' + m + '.' + voice)[person];
      const parts = split(v, t, m, voice, person);
      out.appendChild(mk('p', 'w-note', null, 'From ' + entryText(v, cfg.combos) + '. ' + PERSON[person] + ', ' + TENSE_NAME[t] + (multiV ? ', ' + VOICE_NAME[voice] : '') + (multiM ? ', ' + MOOD_NAME[m] : '') + '.'));
      out.appendChild(boxRow(parts));
      const f = mk('p', null, null, form); f.style.cssText = 'font-size:1.5em;font-style:italic;margin:4px 0;overflow-wrap:anywhere';
      out.appendChild(f);
      const en = english(v, t, m, voice, person);
      if (en.main) out.appendChild(mk('p', null, null, 'English: ' + en.main + (en.alt ? ' (also: ' + en.alt + ')' : '') + '.'));
      else out.appendChild(mk('p', 'w-note', null, en.note));
    }
    // ---- quiz mode
    let macrons = false, task = null, qPerson = -1, checked = 0, right = 0, result = null, taskNo = 0;
    const qPers = personRow('Person', function (i) { qPerson = i; qPers.set(i); clearResult(); });
    const qTense = select('Tense', tenseOptions(), function () { clearResult(); });
    const qVoice = select('Voice', cfg.voices.map(function (k) { return [k, VOICE_NAME[k]]; }), function () { clearResult(); });
    const qMood = select('Mood', cfg.moods.map(function (k) { return [k, MOOD_NAME[k]]; }), function () { clearResult(); });
    const qHead = mk('p', 'w-lab', null, ''); const qForm = mk('p', null, { tabindex: '-1' }, ''); qForm.style.cssText = 'font-size:1.6em;font-style:italic;margin:6px 0;overflow-wrap:anywhere';
    const qEntry = mk('p', 'w-note', null, ''); qEntry.style.margin = '0 0 8px';
    pQuiz.appendChild(mk('p', 'w-note', null, 'A form appears, with its verb. Choose the person and the tense' + (multiV ? ', the voice' : '') + (multiM ? ' and the mood' : '') + ', then press Check. Tenses: ' + tenseTxt + '.'));
    pQuiz.appendChild(qHead); pQuiz.appendChild(qForm); pQuiz.appendChild(qEntry);
    pQuiz.appendChild(qPers.el);
    const qctl = mk('div', 'w-row'); qctl.appendChild(qTense.el);
    if (multiV) qctl.appendChild(qVoice.el);
    if (multiM) qctl.appendChild(qMood.el);
    pQuiz.appendChild(qctl);
    const qAct = mk('div', 'w-row'); qAct.style.marginTop = '8px';
    const bCheck = mk('button', 'btn', { type: 'button' }, 'Check');
    const bNext = mk('button', 'btn btn-sec', { type: 'button' }, 'Next');
    const bMac = mk('button', 'btn btn-sec', { type: 'button', 'aria-pressed': 'false' }, 'Macrons: off');
    qAct.appendChild(bCheck); qAct.appendChild(bNext); qAct.appendChild(bMac); pQuiz.appendChild(qAct);
    const qFb = mk('div', null, { 'aria-live': 'polite' }); qFb.style.marginTop = '8px';
    const qScore = mk('p', 'w-lab', { 'aria-live': 'polite' }, ''); qScore.style.marginTop = '8px';
    pQuiz.appendChild(qFb); pQuiz.appendChild(qScore);
    function clearResult() { if (result) { result = null; qFb.textContent = ''; } }
    function renderScore() { qScore.textContent = checked === 0 ? 'No forms checked yet.' : 'So far: ' + right + ' right out of ' + checked + ' checked.'; }
    function newTask() {
      task = makeTask(cfg, macrons, task); qPerson = -1; qPers.set(-1); result = null; qFb.textContent = '';
      taskNo += 1; qHead.textContent = 'Form ' + taskNo; qForm.textContent = task.shown;
      qEntry.textContent = 'From ' + entryText(task.v, cfg.combos) + (macrons ? '' : '. No macrons, as in the exam');
      qTense.sel.value = tenseSet[0];
      renderScore();
    }
    bNext.onclick = function () { newTask(); if (qForm.focus) qForm.focus(); };
    bMac.onclick = function () {
      macrons = !macrons; bMac.setAttribute('aria-pressed', macrons ? 'true' : 'false'); bMac.textContent = 'Macrons: ' + (macrons ? 'on' : 'off'); newTask();
    };
    bCheck.onclick = function () {
      if (qPerson < 0) { qFb.textContent = 'Choose a person first.'; return; }
      const t = qTense.sel.value, voice = multiV ? qVoice.sel.value : cfg.voices[0], mood = multiM ? qMood.sel.value : cfg.moods[0];
      result = check(task, qPerson, t, voice, mood);
      if (!task.done) { task.done = true; checked += 1; if (result.right) right += 1; }
      qFb.textContent = '';
      const readsTxt = task.read.map(function (r) { return describe(r, cfg); });
      let msg = result.right ? 'Right. ' : 'Not quite. ';
      msg += "'" + task.shown + "' is " + (readsTxt.length > 1 ? 'one of these: ' + readsTxt.join('; or ') : readsTxt[0] || 'a form of this verb') + '.';
      if (!result.right && task.read.length === 1) {
        const r = task.read[0], parts = [];
        if (r.i !== qPerson) parts.push('the person'); if (r.c.t !== t) parts.push('the tense');
        if (multiV && r.c.v !== voice) parts.push('the voice'); if (multiM && r.c.m !== mood) parts.push('the mood');
        if (parts.length) msg += ' You need to change: ' + parts.join(', ') + '.';
      }
      qFb.appendChild(mk('p', null, null, msg));
      if (task.read.length > 1 && !macrons) qFb.appendChild(mk('p', 'w-note', null, 'Without macrons these letters fit more than one reading. Any reading from the list is right.'));
      if (task.read.length) {
        const r0 = task.read[0], en = english(task.v, r0.c.t, r0.c.m, r0.c.v, r0.i);
        qFb.appendChild(boxRow(split(task.v, r0.c.t, r0.c.m, r0.c.v, r0.i)));
        if (en.main) qFb.appendChild(mk('p', null, null, 'English: ' + en.main + (en.alt ? ' (also: ' + en.alt + ')' : '') + '.'));
      }
      renderScore(); W.say(el, msg);
    };
    // ---- switching modes
    function mode(q) {
      pBuild.hidden = q; pQuiz.hidden = !q;
      bBuild.setAttribute('aria-pressed', q ? 'false' : 'true'); bQuiz.setAttribute('aria-pressed', q ? 'true' : 'false');
    }
    bBuild.onclick = function () { mode(false); };
    bQuiz.onclick = function () { mode(true); };
    pers.set(0); fixTense(); paint(); newTask();
    if (words(pick(opts, 'mode'))[0] === 'quiz') mode(true);
  });
})();

/* lang-draft: a writing desk.
   <div class="widget" data-w="lang-draft" data-min="600" data-max="900" data-mins="42" data-task="…"></div>
   Task line, draft box, live word count, optional timer (data-mins="0" hides it) and a "Check my draft" button that
   counts sentences, paragraphs, repeated words and sentence openers and points at possible comma splices.
   It counts; it does not mark. The draft stays in this browser (W.store, key made from the task). No network.
   The counting functions are exposed as window.LangDraft so that data/lang-draft-test.js can test them. */
(function () {
  'use strict';
  const STOP = new Set(('a an the and or but nor so yet for of to in on at by with from into onto over under up down out off ' +
    'about as than then that this these those there here is am are was were be been being has have had having do does did ' +
    'doing will would shall should can could may might must not no i me my mine we us our ours you your yours he him his ' +
    'she her hers it its they them their theirs who whom whose which what when where why how if because while although ' +
    'though until unless after before since again once all any both each few more most other some such only own same too ' +
    'very just also even still one two more much many like get got going go went said says say back through between ' +
    'around near now never ever always something anything nothing everything someone another every').split(' '));

  const WORD = /[\p{L}\p{N}]/u;
  function norm(t) { return String(t == null ? '' : t).replace(/[’‘]/g, "'").replace(/\r/g, ''); }
  function words(t) { return norm(t).split(/[\s—–]+/).filter(function (w) { return WORD.test(w); }); }
  function paragraphs(t) { return norm(t).split(/\n+/).map(function (p) { return p.trim(); }).filter(function (p) { return WORD.test(p); }); }
  function bare(w) { return w.toLowerCase().replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, ''); }

  function sentences(t) {
    const out = [];
    paragraphs(t).forEach(function (p) {
      // protect full stops that do not end a sentence
      const safe = p.replace(/\b(Mr|Mrs|Ms|Dr|St|Mt|Prof|Sgt|Rev|No|vs|etc)\./g, '$1\u0001')
        .replace(/\b(e|i)\.(g|e)\./g, '$1\u0001$2\u0001').replace(/\b([ap])\.m\./g, '$1\u0001m\u0001')
        .replace(/(\d)\.(\d)/g, '$1\u0001$2');
      const end = /[.!?…]+["'”)\]]*(?=\s|$)/g;
      let from = 0, m;
      while ((m = end.exec(safe))) {
        const stop = m.index + m[0].length;
        const next = safe.slice(stop).trim();
        if (next && /^[a-z]/.test(next)) continue;          // “Run!” she said.
        out.push(safe.slice(from, stop));
        from = stop;
      }
      out.push(safe.slice(from));
    });
    return out.map(function (s) { return s.replace(/\u0001/g, '.').trim(); }).filter(function (s) { return WORD.test(s); });
  }

  function repeated(t) {
    const n = new Map();
    words(t).forEach(function (w) {
      const k = bare(w).replace(/'s$/, '');
      if (k.length < 3 || k.indexOf("'") >= 0 || STOP.has(k) || /^\d+$/.test(k)) return;
      n.set(k, (n.get(k) || 0) + 1);
    });
    return Array.from(n).filter(function (e) { return e[1] > 1; })
      .sort(function (a, b) { return b[1] - a[1] || a[0].localeCompare(b[0]); }).slice(0, 5);
  }

  function openers(list) {
    const n = new Map(), runs = [];
    let prev = '', len = 0;
    const first = list.map(function (s) { return bare(words(s)[0] || ''); });
    first.concat(['']).forEach(function (w) {
      if (w && w === prev) { len += 1; return; }
      if (len >= 3) runs.push([prev, len]);
      prev = w; len = 1;
    });
    first.forEach(function (w) { if (w) n.set(w, (n.get(w) || 0) + 1); });
    const counts = Array.from(n).filter(function (e) { return e[1] > 2; })
      .sort(function (a, b) { return b[1] - a[1] || a[0].localeCompare(b[0]); }).slice(0, 5);
    return { counts: counts, runs: runs };
  }

  const PRON = '(?:i|you|he|she|it|we|they|there|this|that)';
  const VERB = "(?:is|am|are|was|were|has|have|had|will|would|can|could|must|did|does|do|said|went|got|came|saw|took|made|felt|knew|" +
    "thought|ran|sat|stood|left|found|heard|began|fell|held|kept|told|looked|looks|seems|wants|knows|goes|comes|[a-z]{2,}ed)";
  const RIGHT = new RegExp('^(?:then\\s+|now\\s+|suddenly\\s+)?(?:' +
    "(?:i'm|i've|i'd|i'll|it's|he's|she's|they're|we're|you're|there's|that's)(?![a-z])|" +
    PRON + '\\s+(?:(?:just|never|still|also|really|always|all|both)\\s+)?' + VERB + '(?![a-z\'])|' +
    "(?:the|a|an|my|his|her|their|our|your)\\s+(?:[a-z'-]+\\s+){1,3}(?:is|are|was|were|has|have|had|will)(?![a-z']))", 'i');
  // adverbs that look like joining words: "I knocked, then the door opened."
  const ADVERB = new RegExp('^(?:however|therefore|then|suddenly|also|instead|finally|meanwhile)\\s+(?:' + PRON + '|the|a|an|my|his|her|their|our|your)(?![a-z])', 'i');
  const HELD = /^["'“(]*(?:when|whenever|where|wherever|if|although|though|because|as|while|whilst|after|before|since|until|unless|once|even|however|by|in|on|at|for|with|without|from|to|during|despite|like|unlike|not|far|having|being|[a-z]+ing)\b/i;
  const TIME = /^(?:the (?:next|following|other|last|first) |that (?:morning|evening|night|day|afternoon|summer|winter)|this (?:time|morning)|one (?:day|morning|evening|night)|every |each |all of a |a (?:few|moment|minute|week|month|year) )/i;
  const HASVERB = new RegExp("(?:^|[^a-z'])" + VERB + "(?![a-z'])|'(?:m|re|ve|ll)(?![a-z])", 'i');
  const SUBJ = /^["'“(]*(?:i|you|he|she|it|we|they|there|the|a|an|my|his|her|their|our|this|that)\b/i;

  function splices(list) {
    const out = [];
    list.forEach(function (s, i) {
      const t = norm(s);
      const comma = /,\s+/g;
      let m;
      while ((m = comma.exec(t))) {
        const after = t.slice(m.index + m[0].length);
        const adv = ADVERB.test(after);
        if (!adv && !RIGHT.test(after)) continue;
        let left = t.slice(0, m.index).split(/[;:]|\s[–—]\s/).pop().trim();
        while (HELD.test(left) && left.indexOf(',') >= 0) left = left.slice(left.indexOf(',') + 1).trim();
        if (HELD.test(left) || TIME.test(left) || words(left).length < (adv ? 2 : 3)) continue;
        if (!HASVERB.test(left) && !SUBJ.test(left)) continue;
        const before = words(t.slice(0, m.index)), rest = words(after);
        const a = before.slice(-4).join(' '), b = rest.slice(0, 4).join(' ');
        out.push({ sentence: i + 1, snippet: (before.length > 4 ? '…' : '') + a.replace(/,$/, '') + ', ' + b + (rest.length > 4 ? '…' : '') });
      }
    });
    return out;
  }

  function analyse(t) {
    const list = sentences(t);
    const lens = list.map(function (s) { return words(s).length; });
    const total = words(t).length;
    let longest = 0;
    lens.forEach(function (n, i) { if (n > lens[longest]) longest = i; });
    return {
      words: total,
      sentences: list.length,
      average: list.length ? Math.round(10 * total / list.length) / 10 : 0,
      longest: list.length ? { words: lens[longest], start: words(list[longest]).slice(0, 6).join(' ') } : null,
      shortest: list.length ? Math.min.apply(null, lens) : 0,
      paragraphs: paragraphs(t).length,
      repeated: repeated(t),
      openers: openers(list),
      splices: splices(list)
    };
  }

  function state(n, lo, hi) {
    const w = n === 1 ? ' word' : ' words';
    if (n < lo) return { key: 'short', text: n + w + ': ' + (lo - n) + ' short of the range' };
    if (n > hi) return { key: 'over', text: n + w + ': ' + (n - hi) + ' over the range' };
    return { key: 'in', text: n + w + (lo > 0 ? ': inside the range (' + lo + '–' + hi + ')' : ': inside the limit of ' + hi) };
  }
  function clock(s) { return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function hash(s) { let h = 5381; for (let i = 0; i < s.length; i++) h = (h * 33 + s.charCodeAt(i)) >>> 0; return h.toString(36); }

  window.LangDraft = { words: words, sentences: sentences, paragraphs: paragraphs, repeated: repeated, openers: openers,
    splices: splices, analyse: analyse, state: state, clock: clock };

  W.register('lang-draft', function (el, opts) {
    const h = W.h;
    const { body } = W.frame(el, 'Writing desk', 'It counts your words and sentences. It does not mark them.');
    const problems = [];
    function num(name, dflt, lo, hi) {
      if (opts[name] === undefined) return dflt;
      const v = Number(opts[name]);
      if (opts[name] === '' || !Number.isFinite(v) || v < lo || v > hi) { problems.push('data-' + name); return dflt; }
      return Math.round(v);
    }
    let lo = num('min', 600, 0, 5000), hi = num('max', 900, 1, 5000);
    const mins = num('mins', 42, 0, 240);
    if (lo >= hi) { problems.push('data-min'); lo = 0; }
    if (problems.length) body.append(h('p', { class: 'w-err', text: 'A setting of this desk was not usable (' + problems.join(', ') + '), so a standard value is used.' }));
    const task = (opts.task || '').trim();
    const key = 'lang-draft:' + hash(task || 'free ' + lo + '-' + hi);
    const id = W.uid('draft');

    body.append(h('p', { style: { margin: '0 0 8px' } }, h('strong', { text: 'Task: ' }), task || 'Write your own piece.',
      ' ' + (lo > 0 ? '(' + lo + '–' + hi + ' words)' : '(no more than ' + hi + ' words)')));

    // timer
    let left = mins * 60, ends = 0, tick = null;
    const face = h('b', { style: { fontVariantNumeric: 'tabular-nums', fontSize: '1.15rem', minWidth: '4.5em', display: 'inline-block' } });
    const go = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Start timer', onclick: function () { if (tick) pause(); else start(); } });
    const reset = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Reset timer', onclick: function () { pause(); left = mins * 60; show(); go.textContent = 'Start timer'; } });
    function show() { face.textContent = clock(left); }
    function pause() {
      if (!tick) return;
      clearInterval(tick); tick = null;
      left = Math.max(0, Math.ceil((ends - Date.now()) / 1000)); show();
      go.textContent = 'Resume timer';
    }
    function beat() {
      if (el.isConnected === false) { clearInterval(tick); tick = null; return; }
      const now = Math.max(0, Math.ceil((ends - Date.now()) / 1000));
      if (now === left) return;
      const before = left; left = now; show();
      [600, 300].forEach(function (mark) { if (before > mark && left <= mark && mins * 60 > mark) W.say(el, mark / 60 + ' minutes left'); });
      if (left === 0) {
        clearInterval(tick); tick = null; go.textContent = 'Start timer';
        face.textContent = '0:00 Time is up';
        W.say(el, 'Time is up. Finish your sentence, then check.');
      }
    }
    function start() {
      if (left <= 0) left = mins * 60;
      ends = Date.now() + left * 1000;
      tick = setInterval(beat, 250);
      show();
      go.textContent = 'Pause timer';
    }
    if (mins > 0) {
      show();
      body.append(h('div', { class: 'w-row', style: { alignItems: 'center', marginBottom: '8px' } },
        h('span', { class: 'w-lab', text: 'Time (' + mins + ' minutes)' }), face, go, reset));
    }

    // draft box
    const box = h('textarea', { id: id, rows: '14', spellcheck: 'false', style: { width: '100%', boxSizing: 'border-box', lineHeight: '1.6', resize: 'vertical' } });
    const spell = h('input', { type: 'checkbox', onchange: function () { box.setAttribute('spellcheck', this.checked ? 'true' : 'false'); const v = box.value; box.value = ''; box.value = v; } });
    const count = h('p', { style: { margin: '6px 0', fontWeight: '700' } });
    const saved = W.store.get(key, '');
    box.value = typeof saved === 'string' ? saved : '';
    body.append(
      h('label', { for: id, class: 'w-lab', text: 'Your draft (press Enter for a new paragraph)' }), box, count,
      h('label', { style: { display: 'flex', alignItems: 'center', gap: '8px', margin: '0 0 10px' } }, spell,
        h('span', { class: 'w-lab', text: 'Spelling checker (the exam room has none)' })));

    let last = state(words(box.value).length, lo, hi).key, saving = null, checked = null;
    function recount(announce) {
      const s = state(words(box.value).length, lo, hi);
      count.textContent = s.text;
      if (announce && s.key !== last) W.say(el, s.text);
      last = s.key;
    }
    function save() { saving = null; W.store.set(key, box.value); }
    function changed() {
      recount(true);
      if (saving) clearTimeout(saving);
      saving = setTimeout(save, 400);
      if (checked !== null) stale.textContent = box.value === checked ? '' : 'You have changed the draft since this check. Press Check again.';
    }
    box.addEventListener('input', changed);
    box.addEventListener('blur', function () { if (saving) { clearTimeout(saving); save(); } });

    // actions
    const report = h('div', {});
    const stale = h('p', { class: 'w-note', 'aria-live': 'polite', style: { margin: '6px 0 0' } });
    const ask = h('div', {});
    const check = h('button', { type: 'button', class: 'btn', text: 'Check my draft', onclick: runCheck });
    const clear = h('button', { type: 'button', class: 'btn btn-sec', text: 'Clear draft', onclick: askClear });
    body.append(h('div', { class: 'w-row' }, check, clear), ask, stale, report,
      h('p', { class: 'w-note', text: 'Try: write for the full time with the spelling checker off, then check. The draft is kept in this browser only, and only where the browser allows it. A counter cannot tell good writing from bad.' }));
    recount(false);

    function askClear() {
      if (!box.value) { ask.replaceChildren(h('p', { class: 'w-note', text: 'The box is already empty.' })); return; }
      const yes = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Yes, delete it', onclick: function () {
        if (saving) { clearTimeout(saving); saving = null; }
        box.value = ''; W.store.set(key, ''); ask.replaceChildren(); report.replaceChildren(); stale.textContent = ''; checked = null;
        recount(true); box.focus();
      } });
      const no = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Keep it', onclick: function () { ask.replaceChildren(); clear.focus(); } });
      ask.replaceChildren(h('p', { style: { margin: '8px 0 4px' }, text: 'Delete this draft? You cannot get it back.' }), h('div', { class: 'w-row' }, yes, no));
      no.focus();
    }

    function runCheck() {
      ask.replaceChildren(); stale.textContent = '';
      const r = analyse(box.value);
      checked = box.value;
      if (!r.words) { report.replaceChildren(h('p', { class: 'w-err', text: 'There is nothing to count yet. Write something in the box first.' })); return; }
      const head = h('h4', { tabindex: '-1', style: { margin: '12px 0 6px' }, text: 'What the counter found' });
      function line(label, text) { return h('li', {}, h('strong', { text: label + ': ' }), text); }
      const ul = h('ul', { style: { margin: '0 0 8px', paddingLeft: '20px' } },
        line('Words', state(r.words, lo, hi).text),
        line('Paragraphs', r.paragraphs + (r.paragraphs === 1 && r.words > 150 ? '. One block is hard to read: where does the focus change?' : '')),
        line('Sentences', r.sentences + ', on average ' + r.average + ' words each'),
        line('Longest sentence', r.longest.words + ' words, beginning "' + r.longest.start + '…"' + (r.longest.words > 40 ? '. Read it aloud and check that it holds together.' : '')),
        line('Shortest sentence', r.shortest + (r.shortest === 1 ? ' word' : ' words')),
        line('Most repeated words', r.repeated.length ? r.repeated.map(function (e) { return e[0] + ' (' + e[1] + ')'; }).join(', ') + '. Keep the ones you repeat on purpose.' : 'none of the longer words is repeated'),
        line('Sentence openings', r.openers.counts.length ? r.openers.counts.map(function (e) { return e[1] + ' sentences begin "' + e[0] + '"'; }).join('; ') : 'no word begins more than two sentences'));
      r.openers.runs.forEach(function (run) { ul.append(line('In a row', run[1] + ' sentences running begin "' + run[0] + '". Is that a pattern you chose?')); });
      report.replaceChildren(head, ul);
      if (r.splices.length) {
        const spl = h('ul', { style: { margin: '0 0 8px', paddingLeft: '20px' } });
        r.splices.slice(0, 8).forEach(function (s) { spl.append(h('li', { text: 'Look at this one (sentence ' + s.sentence + '): ' + s.snippet })); });
        report.append(h('p', { style: { margin: '0 0 4px' } }, h('strong', { text: 'Possible comma splices: ' + r.splices.length + '. ' }),
          'If both sides of the comma could stand alone, use a full stop, a semicolon or a joining word. The counter can be wrong.'), spl);
      } else {
        report.append(h('p', { style: { margin: '0 0 8px' }, text: 'No comma splice was spotted. The counter misses many, so read your sentence ends yourself.' }));
      }
      head.focus();
    }
  });
})();

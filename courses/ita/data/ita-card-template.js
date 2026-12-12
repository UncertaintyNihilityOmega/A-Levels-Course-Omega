/* ita-card: practise Paper 3, Task 1 with an original stimulus card, the 5-minute preparation and the 6-7 minute discussion.
   GENERATED: widgets/ita-card.js is written by data/ita-card-build.py from this template and the twelve cards of
   chapters/ita.sp.card.md. Edit the template (or the chapter), then run: py data/ita-card-build.py
   Attributes (all optional):
     data-theme  1-4: offer only cards of that theme (the real test offers two sub-themes from two different themes)
     data-cards  JSON array of your own cards (same fields as the built-in ones); wrong JSON shows a message and uses the built-in cards
   The cards are original, in Pearson's format; they are not real Pearson cards. */
(function () {
  'use strict';

  const BUILTIN = /*CARDS*/[]/*END*/;
  const EN = ['Changes in family structures', 'Education', 'World of work', 'Music', 'Media', 'Cultural Heritage',
    'Positive impact of immigration on Italian society', 'Facing the challenges of migration to Italian society', 'North/South Divide',
    'The rise of Mussolini', 'Fascism in WW2', 'From dictatorship to democracy'];
  const FOLLOW = ['Può farmi un esempio di quello che ha appena detto?', 'Perché dice questo?', 'Quali conclusioni possiamo trarre da questo?', 'Perché è importante?'];
  const PREP = 300, TALK = 420, MARK = 360;
  const CHECKS = [
    'I told the examiner which statement I chose in one clean sentence.',
    'I answered each compulsory question in about a minute, with an opinion, a fact, an example and a conclusion.',
    'I used at least two exact facts, each with its source and year.',
    'I developed at least one argument with a counter-argument and a conclusion.',
    'In Part 2 I connected to another sub-theme of the same theme.',
    'I used the subjunctive and at least one other kind of complex language.',
    'I asked the examiner two or three natural questions, not one after every answer.',
    'I did not read whole sentences from my notes.'
  ];

  function fmt(sec) {
    const s = Math.max(0, Math.floor(Number(sec) || 0));
    return Math.floor(s / 60) + ':' + (s % 60 < 10 ? '0' : '') + (s % 60);
  }
  function isStr(x) { return typeof x === 'string' && x.trim().length > 0; }
  function isStmt(s) {
    return !!s && isStr(s.text) && Array.isArray(s.points) && s.points.length >= 1 && s.points.every(isStr) &&
      Array.isArray(s.q) && s.q.length === 2 && s.q.every(isStr);
  }
  function validCard(c) {
    return !!c && Number.isInteger(c.theme) && c.theme >= 1 && c.theme <= 4 && isStr(c.sub) && isStmt(c.A) && isStmt(c.B) &&
      Array.isArray(c.part2) && c.part2.length >= 1 && c.part2.every(isStr);
  }
  function parseCards(raw) {
    if (raw === undefined || raw === null || String(raw).trim() === '') return { cards: null, err: '' };
    let v;
    try { v = JSON.parse(String(raw)); } catch (e) { return { cards: null, err: 'data-cards is not valid JSON, so the built-in cards are used.' }; }
    if (!Array.isArray(v) || !v.length || !v.every(validCard)) {
      return { cards: null, err: 'data-cards must be a list of cards with a theme (1-4), a sub-theme, statements A and B (text, points, two questions) and the Part 2 questions; the built-in cards are used.' };
    }
    return { cards: v.map(function (c, i) { return Object.assign({ n: i + 1 }, c); }), err: '' };
  }
  function parseTheme(raw) {
    if (raw === undefined || raw === null || String(raw).trim() === '') return { theme: 0, err: '' };
    const t = Number(String(raw).trim());
    if (Number.isInteger(t) && t >= 1 && t <= 4) return { theme: t, err: '' };
    return { theme: 0, err: 'data-theme must be 1, 2, 3 or 4, so all four themes are offered.' };
  }
  function pickPair(pool, rnd) {
    if (!pool.length) return [];
    const a = pool[Math.floor(rnd() * pool.length) % pool.length];
    const other = pool.filter(function (c) { return c.theme !== a.theme; });
    const rest = other.length ? other : pool.filter(function (c) { return c !== a; });
    if (!rest.length) return [a];
    const b = rest[Math.floor(rnd() * rest.length) % rest.length];
    return rnd() < 0.5 ? [a, b] : [b, a];
  }
  function enName(c) { return c.en || (c.n >= 1 && c.n <= 12 && BUILTIN[c.n - 1] && BUILTIN[c.n - 1].sub === c.sub ? EN[c.n - 1] : c.sub); }
  function sequence(card, st, k) {
    const s = card[st];
    const out = [];
    s.q.forEach(function (q, i) { out.push({ part: 1, kind: 'Part 1 · compulsory question ' + (i + 1) + ' of 2', text: q }); });
    out.push({ part: 1, kind: 'Part 1 · follow-up question', text: FOLLOW[((card.n || 0) + (k || 0)) % FOLLOW.length],
      note: 'In the real test the examiner builds the follow-up from what you just said. This is one of the kinds of question Pearson suggests.' });
    card.part2.forEach(function (q, i) { out.push({ part: 2, kind: 'Part 2 · broadening, question ' + (i + 1) + ' of ' + card.part2.length, text: q }); });
    return out;
  }
  function hostState(el) {
    if (typeof el.isConnected === 'boolean' && !el.isConnected) return 'gone';
    if (typeof el.getClientRects === 'function' && el.getClientRects().length === 0) return 'hidden';
    return 'ok';
  }
  // A clock that counts seconds from a timestamp. It stops its own interval when it ends, is paused, or when its
  // widget has been removed from the page or hidden.
  function makeClock(limit, host, cb) {
    let acc = 0, t0 = 0, iv = null, last = -1;
    const clock = {
      running: false,
      elapsed: function () { return Math.max(0, Math.min(limit, acc + (clock.running ? (Date.now() - t0) / 1000 : 0))); },
      finished: function () { return acc >= limit || clock.elapsed() >= limit; },
      start: function () {
        if (clock.running || clock.finished()) return;
        clock.running = true; t0 = Date.now();
        iv = setInterval(tick, 500);
        if (cb.state) cb.state();
        tick();
      },
      pause: function () {
        if (clock.running) { acc = clock.elapsed(); clock.running = false; }
        if (iv !== null) { clearInterval(iv); iv = null; }
        if (cb.state) cb.state();
      },
      reset: function () { clock.pause(); acc = 0; last = -1; paint(true); },
      stop: function () { clock.running = false; if (iv !== null) { clearInterval(iv); iv = null; } }
    };
    function paint(force) {
      const s = Math.floor(clock.elapsed());
      if (s !== last || force) {
        const prev = last;
        last = s;
        cb.render(s);
        if (!force && prev !== -1 && s > 0 && s % 60 === 0 && s < limit && cb.minute) cb.minute(s);
      }
    }
    function tick() {
      const h = host();
      if (h !== 'ok') { clock.pause(); return; }
      paint(false);
      if (clock.elapsed() >= limit) { acc = limit; clock.pause(); paint(true); if (cb.end) cb.end(); }
    }
    clock.paint = function () { paint(true); };
    return clock;
  }

  const logic = { fmt: fmt, validCard: validCard, parseCards: parseCards, parseTheme: parseTheme, pickPair: pickPair, sequence: sequence, makeClock: makeClock, enName: enName, hostState: hostState, CHECKS: CHECKS, PREP: PREP, TALK: TALK, MARK: MARK };
  if (typeof W !== 'undefined') W.itaCardLogic = logic;

  function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }

  W.register('ita-card', function (el, opts) {
    opts = opts || {};
    const { body } = W.frame(el, 'Task 1 practice card', 'Choose a sub-theme, prepare for 5 minutes, then answer the examiner\'s questions');
    const th = parseTheme(opts.theme);
    const pc = parseCards(opts.cards);
    const all = pc.cards || BUILTIN.map(function (c) { return c; });
    const pool = th.theme ? all.filter(function (c) { return c.theme === th.theme; }) : all;
    [th.err, pc.err].forEach(function (m) { if (m) body.appendChild(W.h('div', { class: 'w-err', text: m })); });
    if (!pool.length) { body.appendChild(W.h('div', { class: 'w-err', text: 'There are no cards for that theme.' })); return; }

    const synth = (typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined') ? window.speechSynthesis : null;
    const box = W.h('div', {});
    body.appendChild(box);
    body.appendChild(W.h('div', { class: 'w-note', text: 'These cards are original practice cards in the style of Pearson\'s, not the real ones. In the real test the invigilator chooses the pair of sub-themes with Pearson\'s own sequencing grid, the notes are on one side of A4, and a real examiner follows what you say. This tool only supplies the card, the clocks and the questions in order: record yourself, then mark the recording with the self-mark widget below.' }));

    let pair = [], card = null, stmt = null, seq = [], qi = 0, round = 0, ticks = [];
    let clock = null, offerShown = false;
    const rnd = Math.random;
    let said = null;

    function stopAll() { if (clock) { clock.stop(); clock = null; } if (synth) { try { synth.cancel(); } catch (e) { /* ignore */ } } }
    function host() { return hostState(el); }
    function heading(text) { return W.h('div', { class: 'w-lab', tabindex: '-1', style: { fontWeight: '600', margin: '2px 0 8px' }, text: text }); }
    function btn(text, fn, cls, aria) {
      const b = W.h('button', { class: cls || 'btn', type: 'button', text: text });
      if (aria) b.setAttribute('aria-label', aria);
      b.onclick = fn;
      return b;
    }
    function go(stage) { stopAll(); clear(box); stage(); }
    function focusFirst(node) { if (node && node.focus) node.focus(); }

    // ---------- stage 1: the invigilator's choice ----------
    function stageOffer() {
      const h = heading('Step 1 of 4 · The invigilator offers you two sub-themes');
      box.appendChild(h);
      box.appendChild(W.h('p', { style: { margin: '0 0 8px' }, text: th.theme ? 'Theme ' + th.theme + ' only: you will be offered two of its sub-themes.' : 'In the real test you are offered two sub-themes, in English, from two different themes. You cannot see the cards until you choose.' }));
      const offerBtn = btn(offerShown ? 'Offer me another pair' : 'Offer me two sub-themes', function () { pair = pickPair(pool, rnd); offerShown = true; go(stageOffer); focusFirst(box.querySelector ? box.querySelector('button.choice') : null); });
      box.appendChild(W.h('div', { class: 'w-row' }, offerBtn));
      if (pair.length) {
        const names = pair.map(enName);
        box.appendChild(W.h('p', { style: { margin: '10px 0 6px' }, 'aria-live': 'polite', text: pair.length === 2 ? 'You may choose: ' + names[0] + ' or ' + names[1] + '.' : 'Only one card is available: ' + names[0] + '.' }));
        const row = W.h('div', { class: 'w-row' });
        pair.forEach(function (c, i) {
          const b = btn(names[i], function () { card = c; stmt = null; round += 1; go(stagePrep); }, 'btn btn-sec choice', 'Choose ' + names[i]);
          row.appendChild(b);
        });
        box.appendChild(row);
      }
      focusFirst(h);
    }

    // ---------- stage 2: the card and the five minutes ----------
    function cardView(c) {
      const wrap = W.h('div', { style: { border: '1px solid var(--rule)', borderRadius: '8px', padding: '10px 14px', margin: '8px 0', background: 'var(--card)' }, lang: 'it' });
      wrap.appendChild(W.h('div', { style: { fontWeight: '600' }, text: 'Tema ' + c.theme + (c.themeName ? ': ' + c.themeName : '') }));
      wrap.appendChild(W.h('div', { style: { fontWeight: '600', margin: '0 0 6px' }, text: c.sub }));
      wrap.appendChild(W.h('p', { style: { margin: '0 0 8px' }, text: 'Scegliere UNA delle affermazioni sottoelencate (A o B) e preparare dei punti per la conversazione.' }));
      ['A', 'B'].forEach(function (L) {
        const s = c[L];
        const d = W.h('div', { style: { margin: '6px 0' } });
        d.appendChild(W.h('div', {}, W.h('strong', { text: L + '. ' }), W.h('span', { text: '«' + s.text + '»' })));
        d.appendChild(W.h('div', { style: { fontSize: '0.95em', color: 'var(--ink-2)' }, text: 'Da considerare: ' + s.points.map(function (p) { return '• ' + p; }).join(' ') }));
        wrap.appendChild(d);
      });
      return wrap;
    }
    function stagePrep() {
      const h = heading('Step 2 of 4 · Preparation: 5 minutes, notes on one side of A4');
      box.appendChild(h);
      box.appendChild(W.h('p', { style: { margin: '0 0 4px' }, text: card.sub + ' (' + enName(card) + ')' }));
      box.appendChild(cardView(card));
      box.appendChild(W.h('div', { class: 'w-note', text: 'Write on your own paper, not on the card. Notes are for reference only: keywords, numbers and names, never whole sentences to read out.' }));
      const chooseNote = W.h('div', { class: 'w-lab', text: 'Which statement will you choose?' });
      const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Choose statement A or B', style: { margin: '4px 0 8px' } });
      const err = W.h('div', { class: 'w-err', style: { display: 'none' }, role: 'alert', text: 'Choose statement A or B first: the examiner asks the questions for the statement you chose.' });
      const tb = {};
      ['A', 'B'].forEach(function (L) {
        const b = W.h('button', { class: 'w-tab', type: 'button', 'aria-pressed': stmt === L ? 'true' : 'false', text: 'Statement ' + L + (stmt === L ? ' ✓' : '') });
        b.onclick = function () {
          stmt = L; err.style.display = 'none';
          ['A', 'B'].forEach(function (M) { tb[M].setAttribute('aria-pressed', M === stmt ? 'true' : 'false'); tb[M].textContent = 'Statement ' + M + (M === stmt ? ' ✓' : ''); });
        };
        tb[L] = b; tabs.appendChild(b);
      });
      box.appendChild(chooseNote); box.appendChild(tabs); box.appendChild(err);

      const disp = W.h('div', { role: 'timer', 'aria-label': 'Preparation time left', style: { fontSize: '2em', fontWeight: '700', fontVariantNumeric: 'tabular-nums', margin: '6px 0' }, text: fmt(PREP) });
      const status = W.h('div', { class: 'w-note', style: { margin: '0 0 6px' }, text: 'The clock starts when you press Start. (In the real test it starts as soon as you get the card.)' });
      const startB = btn('Start the 5 minutes', function () { if (clock.running) clock.pause(); else clock.start(); });
      const resetB = btn('Reset', function () { clock.reset(); status.textContent = 'Reset to 5:00.'; }, 'btn btn-sec');
      const goB = btn('Start the discussion', function () {
        if (!stmt) { err.style.display = ''; tb.A.focus(); return; }
        go(stageTalk);
      });
      clock = makeClock(PREP, host, {
        render: function (s) { disp.textContent = fmt(PREP - s); },
        minute: function (s) { W.say(el, Math.round((PREP - s) / 60) + ' minute' + ((PREP - s) / 60 === 1 ? '' : 's') + ' of preparation left'); },
        state: function () { startB.textContent = clock.running ? 'Pause' : (clock.finished() ? 'Clock stopped: press Reset' : (clock.elapsed() > 0 ? 'Resume' : 'Start the 5 minutes')); if (!clock.running && clock.elapsed() > 0 && !clock.finished()) status.textContent = 'Paused.'; },
        end: function () { status.textContent = 'Time is up. Go in: choose your statement and begin.'; W.say(el, 'Preparation time is up.'); }
      });
      box.appendChild(disp);
      box.appendChild(W.h('div', { class: 'w-row' }, startB, resetB, goB));
      box.appendChild(status);
      box.appendChild(W.h('div', { class: 'w-row', style: { marginTop: '8px' } }, btn('Choose a different sub-theme', function () { go(stageOffer); }, 'btn btn-sm btn-sec')));
      focusFirst(h);
    }

    // ---------- stage 3: the discussion ----------
    function stageTalk() {
      seq = sequence(card, stmt, round);
      qi = 0;
      ticks = [];
      const h = heading('Step 3 of 4 · The discussion: statement ' + stmt + ', 6–7 minutes');
      box.appendChild(h);
      box.appendChild(W.h('p', { style: { margin: '0 0 6px' }, text: 'Say first: "Ho scelto l\'affermazione ' + stmt + '." Then answer each question aloud, in about a minute.' }));
      const disp = W.h('div', { role: 'timer', 'aria-label': 'Discussion time elapsed', style: { fontSize: '1.6em', fontWeight: '700', fontVariantNumeric: 'tabular-nums', margin: '4px 0' }, text: '0:00 / ' + fmt(TALK) });
      const status = W.h('div', { class: 'w-note', style: { margin: '0 0 6px' }, text: 'Press Start when you say your first word. Task 1 lasts 6 to 7 minutes.' });
      const startB = btn('Start the clock', function () { if (clock.running) clock.pause(); else clock.start(); });
      clock = makeClock(TALK, host, {
        render: function (s) { disp.textContent = fmt(s) + ' / ' + fmt(TALK); if (s >= MARK && s < TALK) status.textContent = '6:00 reached: the examiner may close Task 1 from now on. The maximum is 7:00.'; },
        minute: function (s) { W.say(el, s === MARK ? 'Six minutes: Task 1 may end now.' : Math.floor(s / 60) + ' minutes'); },
        state: function () { startB.textContent = clock.running ? 'Pause' : (clock.finished() ? 'Clock stopped at 7:00' : (clock.elapsed() > 0 ? 'Resume' : 'Start the clock')); },
        end: function () { status.textContent = '7:00: Task 1 is over. Press Finish.'; W.say(el, 'Seven minutes: Task 1 is over.'); }
      });
      const kind = W.h('div', { class: 'w-lab', style: { fontWeight: '600' } });
      const qText = W.h('p', { lang: 'it', 'aria-live': 'polite', style: { fontSize: '1.2em', margin: '4px 0 6px' } });
      const qNote = W.h('div', { class: 'w-note', style: { margin: '0 0 6px' } });
      const prevB = btn('◀ Previous question', function () { show(qi - 1); }, 'btn btn-sec');
      const nextB = btn('Next question ▶', function () { show(qi + 1); }, 'btn btn-sec');
      const hearMsg = W.h('div', { class: 'w-note', 'aria-live': 'polite', style: { margin: '4px 0' } });
      const hearB = btn('Hear the question', function () { hear(seq[qi].text, hearMsg); }, 'btn btn-sec');
      const finishB = btn('Finish', function () { go(stageFinish); });
      function show(i) {
        qi = Math.max(0, Math.min(seq.length - 1, i));
        if (ticks.indexOf(qi) < 0) ticks.push(qi);
        kind.textContent = seq[qi].kind + ' (' + (qi + 1) + ' of ' + seq.length + ')';
        qText.textContent = seq[qi].text;
        qNote.textContent = seq[qi].note || (seq[qi].part === 1 && qi < 2 ? 'The examiner may repeat a compulsory question but must not rephrase it.' : '');
        prevB.disabled = qi === 0;
        nextB.disabled = qi === seq.length - 1;
        hearMsg.textContent = '';
      }
      box.appendChild(disp);
      box.appendChild(W.h('div', { class: 'w-row' }, startB));
      box.appendChild(status);
      box.appendChild(W.h('div', { style: { borderTop: '1px solid var(--rule)', marginTop: '10px', paddingTop: '8px' } }, kind, qText, qNote));
      box.appendChild(W.h('div', { class: 'w-row' }, prevB, nextB, hearB, finishB));
      box.appendChild(hearMsg);
      show(0);
      focusFirst(h);
    }

    function hear(text, msg) {
      if (!synth) { msg.textContent = 'This browser cannot read aloud. Read the question yourself, or ask someone to read it to you.'; return; }
      let voices = [];
      try { voices = synth.getVoices().filter(function (v) { return /^it([-_]|$)/i.test(v.lang || ''); }); } catch (e) { voices = []; }
      try {
        synth.cancel();
        const u = new SpeechSynthesisUtterance(text);
        u.lang = 'it-IT'; u.rate = 0.9;
        if (voices.length) u.voice = voices[0];
        synth.speak(u);
        msg.textContent = voices.length ? 'Playing the question.' : 'No Italian voice found on this device: the reading may sound English. Read the question on screen.';
      } catch (e) { msg.textContent = 'Could not play the question. Read it on screen.'; }
    }

    // ---------- stage 4: self-assessment ----------
    function stageFinish() {
      const h = heading('Step 4 of 4 · How did it go?');
      box.appendChild(h);
      box.appendChild(W.h('p', { style: { margin: '0 0 6px' }, text: 'You reached ' + ticks.length + ' of ' + seq.length + ' questions. Tick what you really did (be strict):' }));
      const count = W.h('div', { 'aria-live': 'polite', style: { fontWeight: '600', margin: '6px 0' } });
      const boxes = CHECKS.map(function (t) {
        const cb = W.h('input', { type: 'checkbox' });
        cb.onchange = update;
        const lab = W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'flex-start', gap: '8px', margin: '4px 0' } }, cb, W.h('span', { class: 'w-lab', style: { fontSize: '1em' }, text: t }));
        box.appendChild(lab);
        return cb;
      });
      function update() {
        const k = boxes.filter(function (b) { return b.checked; }).length;
        count.textContent = k + ' of ' + CHECKS.length + ' ticked' + (k === CHECKS.length ? ': that is top-band behaviour.' : k >= 5 ? ': a good base; pick one unticked item for the next card.' : ': choose two unticked items to work on in the next card.');
      }
      update();
      box.appendChild(count);
      box.appendChild(W.h('div', { class: 'w-note', text: 'Listen to your recording and mark it with the self-mark widget for Task 1 in this chapter: it shows the real bands for knowledge and understanding (AO4), accuracy and range of language (AO3) and interaction (AO1).' }));
      box.appendChild(W.h('div', { class: 'w-row' },
        btn('Same card again', function () { stmt = null; round += 1; go(stagePrep); }, 'btn btn-sec'),
        btn('Another card', function () { pair = []; offerShown = false; go(stageOffer); })));
      focusFirst(h);
    }

    // remove the clock and the voice as soon as the widget is gone
    go(stageOffer);
  });
})();

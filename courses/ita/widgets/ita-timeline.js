/* ita-timeline: an interactive timeline of Theme 4 (Fascism to the Republic). Attributes:
     data-title   heading (optional)
     data-from    first year shown (default 1919)
     data-to      last year shown (default 1957)
     data-events  optional own events: "year-month-day ~ Italian caption ~ English gloss", separated by " | ";
                  month and day may be left out ("1920-09", "1946"). Without it the built-in list below is used.
   Browse mode: a horizontal axis with one marker per event, Back / Next (or the arrow keys) and the date, the Italian
   caption and the English gloss of the current event in a live region. Quiz mode ("Quiz me") hides the dates and asks
   which of two events came first (buttons, no dragging). The pure functions are exported for data/ita-timeline-test.js.

   Sources of the built-in events (the dates are those of the course's Theme 4 chapters):
   - 1918-1925: ANPI (Il dopoguerra e l'avvento del fascismo); Treccani (Fascismo; Marcia su Roma; Giacomo Matteotti);
     Wikipedia (1919 and 1924 Italian general elections; Italian Regency of Carnaro; Biennio Rosso); Il Post (Livorno 1921;
     3 January 1925); Italian Wikisource (speech of 3 January 1925); ISTAT ebiblio (law 2444 of 18 November 1923).
   - 1926-1939: Treccani (Fascismo; OVRA; Patti lateranensi; Autarchia; Ottant'anni fa l'oro alla patria); Il Post (leggi
     razziali; Manifesto della razza); Normattiva (RDL 17 November 1938, n. 1728); Wikipedia (Second Italo-Ethiopian War;
     Pact of Steel); Senato (League sanctions from 18 November 1935).
   - 1940-1943: Italian Wikisource (speech of 10 June 1940); Storia e memoria di Bologna (rationing); MuseoTorino (strikes of
     March 1943); Il Post (Rome, 19 July 1943; roundup of 16 October 1943).
   - 1943-1957: Camera dei deputati, Storia (25 July and 8 September 1943, 25 April 1945, 2 June 1946); Senato and Camera
     (Constitution in force 1 January 1948); Europa.eu key dates and Treccani (ECSC signed 18 April 1951; Treaties of Rome
     25 March 1957). */
(function () {
  'use strict';

  var BUILTIN = [
    '1918-11-04 ~ La guerra finisce per l\'Italia ~ The war ends for Italy',
    '1919-01-18 ~ Don Sturzo fonda il Partito popolare ~ Don Sturzo founds the Popular Party',
    '1919-03-23 ~ A Milano nascono i Fasci italiani di combattimento ~ The Fasci italiani di combattimento are founded in Milan',
    '1919-09-12 ~ D\'Annunzio occupa Fiume ~ D\'Annunzio seizes Fiume',
    '1919-11-16 ~ Elezioni: 156 seggi ai socialisti, 100 ai popolari ~ Election: 156 seats for the Socialists, 100 for the Popular Party',
    '1920-09 ~ Gli operai occupano le fabbriche ~ Workers occupy the factories',
    '1921-01-21 ~ A Livorno nasce il Partito comunista d\'Italia ~ The Communist Party of Italy is founded at Livorno',
    '1921-05-15 ~ Trentacinque fascisti entrano in Parlamento ~ Thirty-five Fascists enter Parliament',
    '1921-11 ~ I Fasci diventano il Partito Nazionale Fascista ~ The Fasci become the National Fascist Party',
    '1922-10-28 ~ Marcia su Roma: il re non firma lo stato d\'assedio ~ March on Rome: the king refuses to sign the state of siege',
    '1922-10-31 ~ Mussolini presenta il suo governo ~ Mussolini presents his government',
    '1923-11-18 ~ La legge Acerbo cambia il sistema elettorale ~ The Acerbo law changes the electoral system',
    '1924-04-06 ~ Elezioni: 374 seggi alla Lista nazionale ~ Election: 374 seats for the National List',
    '1924-06-10 ~ Matteotti viene rapito e ucciso ~ Matteotti is kidnapped and killed',
    '1925-01-03 ~ Mussolini si assume la responsabilità di quanto è avvenuto ~ Mussolini takes responsibility in the Chamber for what has happened',
    '1926-11-25 ~ Nasce il Tribunale speciale per la difesa dello Stato ~ The Special Tribunal for the defence of the State is created',
    '1929-02-11 ~ Si firmano i Patti lateranensi ~ The Lateran Pacts are signed',
    '1935-10-03 ~ L\'Italia invade l\'Etiopia ~ Italy invades Ethiopia',
    '1935-11-18 ~ La Società delle Nazioni vota le sanzioni ~ The League of Nations votes sanctions',
    '1936-05-09 ~ Mussolini proclama l\'impero ~ Mussolini announces the empire',
    '1938-07-15 ~ Esce il Manifesto della razza ~ The Manifesto of race is published',
    '1938-09-05 ~ Gli ebrei sono esclusi dalle scuole ~ Jews are excluded from schools',
    '1938-11-17 ~ Decreto-legge n. 1728 per la difesa della razza ~ Decree-law no. 1728 for the "defence of the race"',
    '1939-05-22 ~ Il Patto d\'Acciaio con la Germania ~ The Pact of Steel with Germany',
    '1940-06-10 ~ L\'Italia entra in guerra ~ Italy enters the war',
    '1941-10-01 ~ La razione normale di pane è di 200 grammi ~ The normal bread ration is 200 grams a day',
    '1943-03-05 ~ Cominciano gli scioperi di Torino ~ The Turin strikes begin',
    '1943-07-25 ~ Mussolini viene arrestato ~ Mussolini is arrested',
    '1943-09-08 ~ Si annuncia l\'armistizio ~ The armistice is announced',
    '1943-10-16 ~ Rastrellamento degli ebrei a Roma ~ Roundup of Jews in Rome',
    '1945-04-25 ~ Liberazione dell\'Italia del Nord ~ Liberation of northern Italy',
    '1946-06-02 ~ Il referendum: nasce la Repubblica ~ The referendum: the Republic is born',
    '1948-01-01 ~ Entra in vigore la Costituzione ~ The Constitution comes into force',
    '1951-04-18 ~ Si firma il trattato della CECA ~ The ECSC Treaty is signed',
    '1957-03-25 ~ I Trattati di Roma creano la CEE ~ The Treaties of Rome create the EEC'
  ];

  var MONTH_IT = ['', 'gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'];
  var MONTH_EN = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

  function daysIn(y, m) { return [0, 31, (y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0)) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m]; }

  /* "1922-10-28", "1920-09" or "1946" -> {y, m, d} (m and d are 0 when absent) or null */
  function parseDate(s) {
    var m = /^\s*(\d{4})(?:-(\d{1,2}))?(?:-(\d{1,2}))?\s*$/.exec(String(s == null ? '' : s));
    if (!m) return null;
    var y = parseInt(m[1], 10), mo = m[2] ? parseInt(m[2], 10) : 0, d = m[3] ? parseInt(m[3], 10) : 0;
    if (y < 1000 || y > 2200) return null;
    if (m[2] && (mo < 1 || mo > 12)) return null;
    if (m[3] && (!m[2] || d < 1 || d > daysIn(y, mo))) return null;
    return { y: y, m: mo, d: d };
  }

  /* "date ~ Italian ~ English | date ~ Italian ~ English" -> {events, bad} sorted by date */
  function parseEvents(text) {
    var events = [], bad = 0;
    String(text == null ? '' : text).split(' | ').forEach(function (raw) {
      var t = raw.trim();
      if (!t) return;
      var f = t.split('~').map(function (x) { return x.trim(); });
      var dt = f.length >= 3 ? parseDate(f[0]) : null;
      if (!dt || !f[1] || !f[2]) { bad++; return; }
      events.push({ y: dt.y, m: dt.m, d: dt.d, it: f[1], en: f[2] });
    });
    events.sort(function (a, b) { return key(a) - key(b); });
    return { events: events, bad: bad };
  }

  function key(e) { return e.y * 10000 + e.m * 100 + e.d; }
  /* position on the axis as a fraction of years */
  function frac(e) { return e.y + ((e.m || 1) - 1) / 12 + ((e.d || 1) - 1) / 372; }

  function fmtIt(e) {
    var mo = e.m ? MONTH_IT[e.m] : '';
    return (e.d ? (e.d === 1 ? '1°' : String(e.d)) + ' ' : '') + (mo ? mo + ' ' : '') + e.y;
  }
  function fmtEn(e) {
    var mo = e.m ? MONTH_EN[e.m] : '';
    return (e.d ? e.d + ' ' : '') + (mo ? mo + ' ' : '') + e.y;
  }

  function inRange(events, from, to) { return events.filter(function (e) { return e.y >= from && e.y <= to; }); }

  /* can we say which of a and b came first? (a year-only or month-only date cannot be compared with a finer date of the same period) */
  function comparable(a, b) {
    if (a.y !== b.y) return true;
    if (!a.m || !b.m) return false;
    if (a.m !== b.m) return true;
    if (!a.d || !b.d) return false;
    return a.d !== b.d;
  }

  function makeRng(seed) {
    var s = (seed >>> 0) || 1;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      var t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  /* two events in random A/B order, or null when no pair can be compared */
  function pickPair(events, rnd) {
    var n = events.length;
    if (n < 2) return null;
    for (var tries = 0; tries < 80; tries++) {
      var i = Math.floor(rnd() * n), j = Math.floor(rnd() * n);
      if (i === j) continue;
      var a = events[i], b = events[j];
      if (!comparable(a, b)) continue;
      return { a: a, b: b, firstIsA: key(a) < key(b) };
    }
    for (var p = 0; p < n; p++) for (var q = p + 1; q < n; q++) {
      if (comparable(events[p], events[q])) return rnd() < 0.5 ? { a: events[p], b: events[q], firstIsA: true } : { a: events[q], b: events[p], firstIsA: false };
    }
    return null;
  }

  /* tick step (in years) so that no more than about 9 labels are drawn */
  function tickStep(span) {
    var steps = [1, 2, 5, 10, 20];
    for (var k = 0; k < steps.length; k++) if (span / steps[k] <= 9) return steps[k];
    return 50;
  }

  function readYear(v, dflt) {
    if (v == null || String(v).trim() === '') return { value: dflt, ok: true };
    var y = parseInt(String(v).trim(), 10);
    if (!/^\s*\d{4}\s*$/.test(String(v)) || !(y >= 1000 && y <= 2200)) return { value: dflt, ok: false };
    return { value: y, ok: true };
  }

  var ENGINE = { BUILTIN: BUILTIN, parseDate: parseDate, parseEvents: parseEvents, fmtIt: fmtIt, fmtEn: fmtEn, inRange: inRange, comparable: comparable,
    pickPair: pickPair, makeRng: makeRng, tickStep: tickStep, frac: frac, key: key, readYear: readYear };
  if (typeof module !== 'undefined' && module.exports) module.exports = ENGINE;
  if (typeof W === 'undefined' || !W.register) return;

  var NS = 'http://www.w3.org/2000/svg';
  function svg(tag, attrs) {
    var e = document.createElementNS(NS, tag);
    Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    return e;
  }

  W.register('ita-timeline', function (el, opts) {
    var title = opts.title || 'Timeline of Theme 4';
    var ui = W.frame(el, title, 'Step through the events, then test yourself on their order');
    var body = ui.body;
    var notes = [];

    var yf = readYear(opts.from, 1919), yt = readYear(opts.to, 1957);
    var from = yf.value, to = yt.value;
    if (!yf.ok || !yt.ok || from > to) {
      notes.push('data-from and data-to must be four-digit years with from before to (for example 1919 and 1957): showing 1919 to 1957.');
      from = 1919; to = 1957;
    }
    var source = BUILTIN.join(' | ');
    if (opts.events != null && String(opts.events).trim() !== '') {
      var own = parseEvents(opts.events);
      if (own.events.length) { source = String(opts.events); if (own.bad) notes.push(own.bad + ' item(s) of data-events could not be read and were left out. Use: year-month-day ~ Italian caption ~ English gloss, items separated by " | ".'); }
      else notes.push('data-events could not be read (use: year-month-day ~ Italian caption ~ English gloss, items separated by " | "): showing the built-in events.');
    }
    var all = parseEvents(source).events;
    var events = inRange(all, from, to);

    notes.forEach(function (t) { body.appendChild(W.h('div', { class: 'w-err', role: 'alert', text: t })); });
    if (!events.length) {
      body.appendChild(W.h('div', { class: 'w-err', role: 'alert', text: 'There are no events between ' + from + ' and ' + to + '. Choose a wider range.' }));
      return;
    }

    // mode buttons
    var bBrowse = W.h('button', { class: 'w-tab', type: 'button', 'aria-pressed': 'true', text: 'Browse' });
    var bQuiz = W.h('button', { class: 'w-tab', type: 'button', 'aria-pressed': 'false', text: 'Quiz me' });
    body.appendChild(W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Mode' }, bBrowse, bQuiz));

    var browse = W.h('div', { style: { marginTop: '8px' } });
    var quiz = W.h('div', { style: { marginTop: '8px' } });
    quiz.hidden = true;
    body.appendChild(browse);
    body.appendChild(quiz);

    /* ---------- browse ---------- */
    var VB_W = 360, VB_H = 74, PAD = 14, AX_Y = 46;
    var span = to + 1 - from;
    function X(f) { return PAD + (f - from) / span * (VB_W - 2 * PAD); }
    var chart = svg('svg', { viewBox: '0 0 ' + VB_W + ' ' + VB_H, role: 'img', 'aria-label': 'Timeline axis' });
    chart.style.width = '100%'; chart.style.maxWidth = '560px'; chart.style.display = 'block'; chart.style.height = 'auto';
    var axis = svg('line', { x1: X(from), y1: AX_Y, x2: X(to + 1), y2: AX_Y });
    axis.style.stroke = 'var(--ink-3)'; axis.style.strokeWidth = '1.5';
    chart.appendChild(axis);
    var step = tickStep(span);
    for (var yy = from; yy <= to + 1; yy += step) {
      var tx = X(yy);
      var tk = svg('line', { x1: tx, y1: AX_Y, x2: tx, y2: AX_Y + 5 });
      tk.style.stroke = 'var(--ink-3)'; tk.style.strokeWidth = '1';
      chart.appendChild(tk);
      var tl = svg('text', { x: tx, y: AX_Y + 17, 'text-anchor': 'middle' });
      tl.style.fill = 'var(--ink-2)'; tl.style.fontSize = '11px';
      tl.textContent = String(yy);
      chart.appendChild(tl);
    }
    var dots = events.map(function (e, i) {
      var c = svg('circle', { cx: X(frac(e)), cy: AX_Y - 14, r: 3.5 });
      c.style.fill = 'var(--sc)'; c.style.stroke = 'var(--card)'; c.style.strokeWidth = '1'; c.style.cursor = 'pointer';
      c.addEventListener('click', function () { if (stepper) stepper.go(i); });
      chart.appendChild(c);
      return c;
    });
    var stem = svg('line', { x1: 0, y1: AX_Y - 8, x2: 0, y2: AX_Y });
    stem.style.stroke = 'var(--sc2)'; stem.style.strokeWidth = '1.5';
    chart.appendChild(stem);
    var ring = svg('circle', { cx: 0, cy: AX_Y - 14, r: 7 });
    ring.style.fill = 'none'; ring.style.stroke = 'var(--sc2)'; ring.style.strokeWidth = '2.5';
    chart.appendChild(ring);
    var yearTxt = svg('text', { x: 0, y: 11, 'text-anchor': 'middle' });
    yearTxt.style.fill = 'var(--ink)'; yearTxt.style.fontSize = '12px'; yearTxt.style.fontWeight = '700';
    chart.appendChild(yearTxt);
    browse.appendChild(chart);

    var cap = W.h('div', { 'aria-live': 'polite', style: { marginTop: '6px', lineHeight: '1.5' } });
    var capDate = W.h('div', { style: { fontWeight: '700' } });
    var capIt = W.h('div', { lang: 'it', style: { fontSize: '1.05em' } });
    var capEn = W.h('div', { class: 'w-note' });
    cap.appendChild(capDate); cap.appendChild(capIt); cap.appendChild(capEn);
    browse.appendChild(cap);

    var stepper = null;
    function show(i) {
      var e = events[i];
      var x = X(frac(e));
      ring.setAttribute('cx', x); stem.setAttribute('x1', x); stem.setAttribute('x2', x);
      var tx2 = Math.max(PAD + 14, Math.min(VB_W - PAD - 14, x));
      yearTxt.setAttribute('x', tx2); yearTxt.textContent = String(e.y);
      dots.forEach(function (d, k) { d.style.opacity = k === i ? '1' : '0.75'; });
      chart.setAttribute('aria-label', 'Timeline axis from ' + from + ' to ' + to + ' with ' + events.length + ' events. Event ' + (i + 1) + ' of ' + events.length + ': ' + fmtEn(e) + '.');
      capDate.textContent = fmtIt(e) + '  (' + fmtEn(e) + ')';
      capIt.textContent = e.it;
      capEn.textContent = e.en;
    }
    if (events.length > 1) {
      stepper = W.stepper(el, { steps: events.length, onstep: show });
      browse.appendChild(stepper.el);
      stepper.go(0);
    } else {
      show(0);
    }
    browse.appendChild(W.h('div', { class: 'w-note', text: 'Click a marker, or press Next and Back (or the left and right arrow keys). The large ring is the event shown below.' }));

    /* ---------- quiz ---------- */
    var rnd = makeRng(parseInt(opts.seed, 10) || (Date.now() % 100000));
    var asked = 0, right = 0, cur = null, answered = false;
    var score = W.stat('Score', true);
    var prompt = W.h('div', { style: { fontWeight: '600', marginBottom: '6px' } });
    var optA = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Event A', style: { display: 'block', width: '100%', textAlign: 'left', marginBottom: '6px', whiteSpace: 'normal' } });
    var optB = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Event B', style: { display: 'block', width: '100%', textAlign: 'left', marginBottom: '6px', whiteSpace: 'normal' } });
    var feedback = W.h('div', { 'aria-live': 'polite', style: { minHeight: '1.5em', lineHeight: '1.5' } });
    var btnNext = W.h('button', { class: 'btn', type: 'button', text: 'Next question' });
    var btnReset = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Restart quiz' });
    var quizMsg = W.h('div', { class: 'w-note' });
    var quizBody = W.h('div', {});
    quizBody.appendChild(prompt); quizBody.appendChild(optA); quizBody.appendChild(optB); quizBody.appendChild(feedback);
    quizBody.appendChild(W.h('div', { class: 'w-row' }, btnNext, btnReset));
    quizBody.appendChild(W.h('div', { class: 'w-out' }, score.el));
    quizBody.appendChild(W.h('div', { class: 'w-note', text: 'The dates are hidden until you answer. If you are unsure, think about what had to happen first.' }));
    quiz.appendChild(quizMsg);
    quiz.appendChild(quizBody);

    function optHtml(btn, letter, e) {
      btn.textContent = '';
      btn.appendChild(W.h('strong', { text: letter + '  ' }));
      btn.appendChild(W.h('span', { lang: 'it', text: e.it }));
      btn.appendChild(W.h('br'));
      btn.appendChild(W.h('span', { class: 'w-lab', text: e.en }));
    }
    function setScore() { score.set(right + ' of ' + asked + (asked === 1 ? ' question' : ' questions')); }
    function ask() {
      cur = pickPair(events, rnd);
      answered = false;
      feedback.textContent = '';
      btnNext.hidden = true;
      if (!cur) {
        quizBody.hidden = true;
        quizMsg.textContent = 'There are not enough events with comparable dates in this range to quiz you. Widen the range with data-from and data-to.';
        return;
      }
      quizMsg.textContent = '';
      quizBody.hidden = false;
      prompt.textContent = 'Question ' + (asked + 1) + ': which of these two events came first?';
      optHtml(optA, 'A', cur.a);
      optHtml(optB, 'B', cur.b);
      optA.disabled = false; optB.disabled = false;
      setScore();
    }
    function answer(pickedA) {
      if (answered || !cur) return;
      answered = true;
      asked++;
      var correct = pickedA === cur.firstIsA;
      if (correct) right++;
      var first = cur.firstIsA ? cur.a : cur.b, second = cur.firstIsA ? cur.b : cur.a;
      feedback.textContent = (correct ? 'Correct. ' : 'Not quite. ') + (cur.firstIsA ? 'A' : 'B') + ' came first: ' + fmtIt(first) + ' (' + fmtEn(first) + '), then ' +
        (cur.firstIsA ? 'B' : 'A') + ': ' + fmtIt(second) + ' (' + fmtEn(second) + ').';
      btnNext.hidden = false;
      btnNext.focus();
      optA.disabled = true; optB.disabled = true;
      setScore();
    }
    optA.onclick = function () { answer(true); };
    optB.onclick = function () { answer(false); };
    btnNext.onclick = function () { ask(); optA.focus(); };
    btnReset.onclick = function () { asked = 0; right = 0; ask(); optA.focus(); };

    function setMode(m) {
      var q = m === 'quiz';
      browse.hidden = q; quiz.hidden = !q;
      bBrowse.setAttribute('aria-pressed', q ? 'false' : 'true');
      bQuiz.setAttribute('aria-pressed', q ? 'true' : 'false');
      if (q && !cur && !answered) ask();
    }
    bBrowse.onclick = function () { setMode('browse'); };
    bQuiz.onclick = function () { setMode('quiz'); };
    ask();   // first question ready (hidden until Quiz me is pressed)
  });
})();

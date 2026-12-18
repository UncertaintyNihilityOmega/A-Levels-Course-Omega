/* Widget lat-timeline (package P13): a time line 270 BC to AD 180 with three rows (lives, works, events), an author selector, and a "Put in order" game.
   Dates come from the course's own fact sheet; "about" dates have a soft edge. A few dates of well-known events (Social War, Punic war ends, Britain, Hadrian, Marcus Aurelius) are standard dates.
   Attributes: data-set="all" (also prose, verse; default all) · data-mode="explore" (or order) · data-author="cicero" (the author selected at the start).
   Wide screens draw an SVG chart; a phone gets a vertical dated list. Used in lat.l.rome; later packages may reuse it (data-set="prose" or "verse").
   Node tests: node data/lat_timeline_test.js (the pure functions are exported below). */
(function () {
  'use strict';
  const AX0 = -270, AX1 = 180;
  const AUTHORS = [
    { id: 'lucretius', name: 'Lucretius', set: 'verse', from: -99, to: -55, fAbout: true, tAbout: true,
      work: 'De Rerum Natura', w0: -59, w1: -50, wAbout: true, wDate: 'the 50s BC',
      bio: 'A Roman poet who lived through the civil wars; the dates of his birth and death are only about right.',
      about: 'Six books of hexameters on the nature of things, addressed to Memmius, which set out Epicurus\'s philosophy: atoms, the gods who do not care, and why religion and the fear of death are groundless.',
      setIn: 'It is an argument, not one story. Its opening examples come from myth: the sacrifice of Iphigenia at Aulis belongs to the age of the Trojan War.' },
    { id: 'cicero', name: 'Cicero', set: 'prose', from: -106, to: -43, work: 'pro Roscio Amerino', w0: -80, w1: -80, wDate: '80 BC',
      bio: 'Born at Arpinum; consul in 63 BC; killed in 43 BC.',
      about: 'His first speech in a murder trial, made when he was 26: he defends Sextus Roscius of Ameria against a charge of killing his own father.',
      setIn: 'The murder and the trial are recent. The father was killed in Rome some months after 1 June 81 BC, and Cicero speaks in 80 BC, a year or less later.' },
    { id: 'nepos', name: 'Nepos', set: 'prose', from: -110, to: -24, fAbout: true, tAbout: true, work: 'Hannibal', w0: -39, w1: -30, wAbout: true, wDate: 'the 30s BC',
      bio: 'From northern Italy; a friend of writers in Rome. His dates are only about right.',
      about: 'A short life of the Carthaginian general, from his work On Famous Men (De viris illustribus).',
      setIn: 'Hannibal lived 247 to 183 BC, so Nepos tells in the 30s BC a story that is about 150 years old.' },
    { id: 'virgil', name: 'Virgil', set: 'verse', from: -70, to: -19, work: 'Aeneid', w0: -29, w1: -19, w0About: true, wDate: 'begun about 29 BC, unfinished at his death in 19 BC',
      bio: 'Born near Mantua; died in 19 BC.',
      about: 'An epic of twelve books on Aeneas, who escapes from Troy and sails towards Italy; Book 4 is his stay with Dido at Carthage.',
      setIn: 'The story is set in the age of myth, long before Rome existed, but it is told for the Rome of Augustus.' },
    { id: 'tibullus', name: 'Tibullus', set: 'verse', from: -55, to: -19, fAbout: true, work: 'Elegies, Books 1 and 2', w0: -27, w1: -26, wAbout: true, wDate: 'Book 1 about 27 to 26 BC; Book 2 later',
      bio: 'A poet whose patron was Messalla; he died in the year of Virgil\'s death.',
      about: 'Love elegies in couplets: Delia in Book 1, Nemesis in Book 2.',
      setIn: 'The poems are set in the poet\'s own day, in the Rome of Augustus. They do not tell one story.' },
    { id: 'livy', name: 'Livy', set: 'prose', from: -59, to: 17, work: 'Ab Urbe Condita', w0: null, w1: null, wDate: 'written during the reign of Augustus (no dates for the books are used here)',
      bio: 'From Patavium (Padua); these are the traditional dates.',
      about: 'A history of Rome in 142 books, of which 35 survive. The unseen translations in Paper 1 are drawn from Livy.',
      setIn: 'The story runs from the foundation of the city (753 BC by Roman tradition) down towards the writer\'s own time.' },
    { id: 'ovid', name: 'Ovid', set: 'verse', from: -43, to: 17, tAbout: true, work: 'Metamorphoses', w0: 8, w1: 8, wAbout: true, wDate: 'about AD 8',
      bio: 'Born at Sulmo; sent into exile at Tomis in AD 8; he died in AD 17 or 18.',
      about: 'Fifteen books of hexameters on changes of shape in myth. Book 7 tells how Medea helps Jason win the Golden Fleece.',
      setIn: 'The stories are set in the age of myth, in the generation before the Trojan War for Jason and Medea. The poem ends in Ovid\'s own day.' },
    { id: 'tacitus', name: 'Tacitus', set: 'prose', from: 56, to: 120, fAbout: true, tAbout: true, work: 'Annals', w0: 110, w1: 119, wDate: 'the 110s AD',
      bio: 'A senator who was consul in AD 97.',
      about: 'A history of the emperors from AD 14 to 68. Book 14, your set text, tells of Nero, Agrippina, Boudica\'s revolt and the death of Octavia.',
      setIn: 'Book 14 covers the years AD 59 to 62, which Tacitus writes about about fifty years later.' },
    { id: 'apuleius', name: 'Apuleius', set: 'prose', from: 125, to: null, fAbout: true, work: 'Metamorphoses (The Golden Ass)', w0: 150, w1: 180, wAbout: true, wDate: 'later in the second century AD',
      bio: 'Born about AD 125 at Madauros in north Africa. The chart does not give the year of his death.',
      about: 'A novel in eleven books about a man turned into a donkey. In Book 6 an old woman tells a captive girl the story of Cupid and Psyche.',
      setIn: 'The frame story is set in the writer\'s own world. The tale of Cupid and Psyche is a fairy tale with no date.' }
  ];
  const EVENTS = [
    { id: 'pun1', a: -264, b: -241, label: 'First Punic War', t: 'Rome and Carthage fight, mostly at sea, over Sicily, and Rome wins.' },
    { id: 'han', a: -247, b: -183, label: 'Hannibal lives', t: 'Hannibal lives (Nepos gives his age at death as seventy and says the year is disputed).' },
    { id: 'pun2', a: -218, b: -201, label: 'Second Punic War', t: 'Hannibal invades Italy and wins at Trebia, Trasimene and Cannae; Rome wins the war.' },
    { id: 'cannae', a: -216, b: -216, label: 'Cannae', t: 'Hannibal destroys a Roman army at Cannae.' },
    { id: 'zama', a: -202, b: -202, label: 'Zama', t: 'Rome defeats Hannibal at Zama.' },
    { id: 'pun3', a: -149, b: -146, label: 'Third Punic War', t: 'Rome destroys the city of Carthage in 146 BC.' },
    { id: 'social', a: -91, b: -88, label: 'Social War', t: 'Rome\'s Italian allies fight for citizenship and win it.' },
    { id: 'sulla1', a: -88, b: -88, label: 'Sulla marches on Rome', t: 'Sulla leads an army against Rome itself.' },
    { id: 'procr', a: -82, b: -81, label: 'Sulla\'s proscriptions', t: 'Sulla, dictator from 82 BC, posts lists of men who may be killed; the lists close on 1 June 81 BC.' },
    { id: 'roscius', a: -80, b: -80, label: 'Roscius trial', t: 'Cicero, aged 26, defends Sextus Roscius.' },
    { id: 'rubicon', a: -49, b: -49, label: 'Rubicon', t: 'Caesar crosses the Rubicon with his army: civil war.' },
    { id: 'ides', a: -44, b: -44, label: 'Ides of March', t: 'Caesar is murdered on 15 March by a group of senators.' },
    { id: 'proscr43', a: -43, b: -43, label: 'Proscriptions of 43', t: 'Octavian, Antony and Lepidus post new lists; Cicero is killed in December.' },
    { id: 'actium', a: -31, b: -31, label: 'Actium', t: 'Octavian defeats Antony and Cleopatra at Actium.' },
    { id: 'augustus', a: -27, b: 14, label: 'Augustus rules', t: 'Augustus rules from 27 BC to AD 14.' },
    { id: 'exile', a: 8, b: 8, label: 'Ovid exiled', t: 'Augustus sends Ovid into exile at Tomis.' },
    { id: 'britain', a: 43, b: 43, label: 'Britain invaded', t: 'Claudius\'s army invades Britain.' },
    { id: 'nero', a: 54, b: 68, label: 'Nero emperor', t: 'Nero is emperor from AD 54 to 68.' },
    { id: 'agrippina', a: 59, b: 59, label: 'Agrippina killed', t: 'Nero has his mother Agrippina murdered.' },
    { id: 'boudica', a: 61, b: 61, label: 'Boudica', t: 'Boudica\'s revolt in Britain (Tacitus gives AD 61; many historians say AD 60 to 61).' },
    { id: 'octavia', a: 62, b: 62, label: 'Octavia killed', t: 'Burrus dies; Nero divorces Octavia and has her killed.' },
    { id: 'hadrian', a: 117, b: 138, label: 'Hadrian emperor', t: 'Hadrian is emperor from AD 117 to 138.' },
    { id: 'marcus', a: 161, b: 180, label: 'Marcus Aurelius', t: 'Marcus Aurelius is emperor from AD 161 to 180.' }
  ];
  const ROUNDS = [
    { id: 'r1', sets: ['all', 'prose', 'verse'], title: 'From Hannibal to Ovid', items: [
      { id: 'cannae', label: 'Hannibal destroys a Roman army at Cannae', y: -216, d: '216 BC' },
      { id: 'procr', label: 'Sulla posts the lists of the proscribed', y: -82, d: '82 BC' },
      { id: 'roscius', label: 'Cicero defends Roscius', y: -80, d: '80 BC' },
      { id: 'ides', label: 'Caesar is murdered', y: -44, d: '44 BC' },
      { id: 'actium', label: 'Octavian wins at Actium', y: -31, d: '31 BC' },
      { id: 'exile', label: 'Ovid is sent into exile', y: 8, d: 'AD 8' }],
      why: 'Cannae is in the Second Punic War, long before the civil wars. The proscriptions (82 to 81 BC) come before the trial of Roscius (80 BC) because the dead man\'s name was put on the lists. Caesar\'s murder (44 BC) comes before Actium (31 BC), which ends the civil wars and leads to Augustus. Ovid\'s exile (AD 8) is in the reign of Augustus, after all of these.' },
    { id: 'r2', sets: ['all', 'prose'], title: 'Wars, orators and emperors', items: [
      { id: 'pun1', label: 'The First Punic War begins', y: -264, d: '264 BC' },
      { id: 'zama', label: 'Rome defeats Hannibal at Zama', y: -202, d: '202 BC' },
      { id: 'cic', label: 'Cicero is born', y: -106, d: '106 BC' },
      { id: 'livy', label: 'Livy is born (traditional date)', y: -59, d: '59 BC' },
      { id: 'nero', label: 'Nero becomes emperor', y: 54, d: 'AD 54' },
      { id: 'tac', label: 'Tacitus is consul', y: 97, d: 'AD 97' }],
      why: 'The First Punic War (264 to 241 BC) comes first and Zama (202 BC) ends the Second. Cicero (106 BC) was born before Livy (59 BC), and both were born in the Republic. Nero (AD 54) comes before Tacitus\'s consulship (AD 97), which is why Tacitus can look back on Nero from the safe side of his reign.' },
    { id: 'r3', sets: ['all', 'verse'], title: 'The poets\' world', items: [
      { id: 'luc', label: 'Lucretius dies (about)', y: -55, d: 'about 55 BC' },
      { id: 'cic43', label: 'Cicero is killed in the proscriptions', y: -43, d: '43 BC' },
      { id: 'aug', label: 'Octavian takes the name Augustus', y: -27, d: '27 BC' },
      { id: 'virg', label: 'Virgil dies and the Aeneid is unfinished', y: -19, d: '19 BC' },
      { id: 'exile', label: 'Ovid is sent into exile', y: 8, d: 'AD 8' },
      { id: 'apul', label: 'Apuleius is born (about)', y: 125, d: 'about AD 125' }],
      why: 'Lucretius (about 55 BC) wrote before the civil wars ended. Cicero (43 BC) died in the proscriptions that followed Caesar\'s murder. Octavian became Augustus in 27 BC, and Virgil died in 19 BC with the Aeneid unfinished. Ovid was exiled in AD 8, and Apuleius was born more than a century later.' }
  ];
  const SETS = { all: AUTHORS.map(function (a) { return a.id; }), prose: [], verse: [] };
  AUTHORS.forEach(function (a) { SETS[a.set].push(a.id); });
  const PERMS = [[2, 5, 0, 4, 1, 3], [4, 1, 5, 0, 3, 2], [3, 0, 4, 2, 5, 1]];

  function pick(opts, name) { if (!opts) return undefined; return opts[name] !== undefined ? opts[name] : opts['data-' + name]; }
  function parseOpts(opts) {
    const bad = [];
    let set = String(pick(opts, 'set') == null ? 'all' : pick(opts, 'set')).toLowerCase().replace(/\s+/g, '');
    if (!SETS[set]) { if (set !== '') bad.push('set=' + set); set = 'all'; }
    let mode = String(pick(opts, 'mode') == null ? 'explore' : pick(opts, 'mode')).toLowerCase().replace(/\s+/g, '');
    if (mode !== 'explore' && mode !== 'order') { if (mode !== '') bad.push('mode=' + mode); mode = 'explore'; }
    const ids = SETS[set];
    let author = String(pick(opts, 'author') == null ? '' : pick(opts, 'author')).toLowerCase().replace(/\s+/g, '');
    if (author !== '' && ids.indexOf(author) < 0) { bad.push('author=' + author); author = ''; }
    const rounds = ROUNDS.filter(function (r) { return r.sets.indexOf(set) >= 0; });
    return { set: set, mode: mode, ids: ids, author: author, rounds: rounds, bad: bad };
  }
  function fmtYear(y) { return y < 0 ? (-y) + ' BC' : 'AD ' + y; }
  function fmtRange(a, b) {
    if (a === b) return fmtYear(a);
    if (a < 0 && b < 0) return (-a) + ' to ' + (-b) + ' BC';
    if (a > 0 && b > 0) return 'AD ' + a + ' to ' + b;
    return fmtYear(a) + ' to ' + fmtYear(b);
  }
  function lifeText(a) {
    const f = (a.fAbout ? 'about ' : ''), t = (a.tAbout ? 'about ' : '');
    if (a.to == null) return 'born ' + f + fmtYear(a.from);
    if (a.from < 0 && a.to < 0) return f + (-a.from) + ' to ' + t + (-a.to) + ' BC';
    if (a.from > 0 && a.to > 0) return f + 'AD ' + a.from + ' to ' + t + a.to;
    return f + fmtYear(a.from) + ' to ' + t + fmtYear(a.to);
  }
  function authorById(id) { return AUTHORS.filter(function (a) { return a.id === id; })[0] || null; }
  function lifeEnd(a) { return a.to == null ? AX1 : a.to; }
  function eventsDuring(a) { return EVENTS.filter(function (e) { return e.b >= a.from && e.a <= lifeEnd(a); }); }
  function eventSentence(e) { return fmtRange(e.a, e.b) + ': ' + e.t; }
  function xOf(y, w, m) { const span = Math.max(1, w - 2 * m); return m + (Math.min(AX1, Math.max(AX0, y)) - AX0) / (AX1 - AX0) * span; }
  // pack items (x1, x2, lw) into lanes so that bars and their labels never overlap; returns the number of lanes
  function pack(items, w) {
    const lanes = [];
    items.sort(function (p, q) { return p.x1 - q.x1; });
    items.forEach(function (it) {
      let e1 = it.x1, e2 = Math.max(it.x2, it.x1) + 5 + it.lw; it.left = false;
      if (e2 > w - 4 && it.x1 - 5 - it.lw > 2) { it.left = true; e1 = it.x1 - 5 - it.lw; e2 = Math.max(it.x2, it.x1); }
      let k = 0;
      for (; k < lanes.length; k++) {
        if (lanes[k].every(function (iv) { return e2 + 4 < iv[0] || e1 - 4 > iv[1]; })) break;
      }
      if (k === lanes.length) lanes.push([]);
      lanes[k].push([e1, e2]); it.lane = k;
    });
    return lanes.length;
  }
  function labelW(s) { return Math.round(String(s).length * 6.3); }
  function orderOf(round, perm) { return perm.map(function (i) { return round.items[i].id; }); }
  function checkOrder(round, ids) {
    const right = round.items.map(function (it) { return it.id; });
    const marks = ids.map(function (id, i) { return id === right[i]; });
    return { right: right, marks: marks, n: marks.filter(Boolean).length, all: marks.every(Boolean) };
  }
  const core = { parseOpts: parseOpts, fmtYear: fmtYear, fmtRange: fmtRange, lifeText: lifeText, eventsDuring: eventsDuring, eventSentence: eventSentence, pack: pack, xOf: xOf,
    checkOrder: checkOrder, orderOf: orderOf, AUTHORS: AUTHORS, EVENTS: EVENTS, ROUNDS: ROUNDS, SETS: SETS, PERMS: PERMS, AX0: AX0, AX1: AX1, authorById: authorById };
  if (typeof module !== 'undefined' && module.exports) module.exports = core;
  if (typeof W === 'undefined' || !W.register) return;

  const SVGNS = 'http://www.w3.org/2000/svg';
  function sv(tag, attrs, text) {
    const n = document.createElementNS(SVGNS, tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (text != null) n.textContent = text;
    return n;
  }

  W.register('lat-timeline', function (el, opts) {
    function mk(tag, cls, attrs, text) {
      const n = W.h(tag, cls ? { class: cls } : {});
      if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
      if (text != null) n.textContent = text;
      return n;
    }
    const cfg = parseOpts(opts);
    const frame = W.frame(el, 'Time line: authors, works and events', 'Choose an author, or put six events in order');
    const body = frame.body;
    if (cfg.bad.length) body.appendChild(mk('p', 'w-err', { role: 'alert' }, 'Not understood in the data attributes: ' + cfg.bad.join(', ') + '. Sets: all, prose, verse. Modes: explore, order. Showing the defaults where a value was wrong.'));
    let mode = cfg.mode, sel = cfg.author, roundIx = 0, attempt = 0, perm = null, checked = null, focusKey = '';
    const tabs = mk('div', 'w-tabs', { role: 'group', 'aria-label': 'Mode' });
    const bExplore = mk('button', 'w-tab', { type: 'button' }, 'Explore'), bOrder = mk('button', 'w-tab', { type: 'button' }, 'Put in order');
    tabs.appendChild(bExplore); tabs.appendChild(bOrder); body.appendChild(tabs);
    const area = mk('div'); body.appendChild(area);
    let lastW = 0, timer = null;

    function setMode(m) { mode = m; checked = null; render(); W.say(el, m === 'order' ? 'Put in order. Six cards.' : 'Explore the time line.'); }
    bExplore.onclick = function () { setMode('explore'); };
    bOrder.onclick = function () { setMode('order'); };

    function widthNow() { const w = body.clientWidth || (el && el.clientWidth) || 0; return w > 0 ? w : 0; }
    // ---------- explore
    function visibleAuthors() { return cfg.ids.map(authorById); }
    function chart(w) {
      const m = 10, rowH = 18, hd = 16, axisH = 22, authors = visibleAuthors();
      const selA = sel ? authorById(sel) : null;
      const fade = function (on) { return selA && !on ? 0.3 : 1; };
      // items per row
      const lives = authors.map(function (a) {
        const e = a.to == null ? AX1 : a.to;
        return { a: a, x1: xOf(a.from, w, m), x2: xOf(e, w, m), lw: labelW(a.name), label: a.name, on: !selA || selA.id === a.id };
      });
      const works = authors.filter(function (a) { return a.w0 != null; }).map(function (a) {
        return { a: a, x1: xOf(a.w0, w, m), x2: xOf(a.w1, w, m), lw: labelW(a.work), label: a.work, on: !selA || selA.id === a.id };
      });
      const evs = EVENTS.map(function (e) {
        const on = !selA || (e.b >= selA.from && e.a <= lifeEnd(selA));
        return { e: e, x1: xOf(e.a, w, m), x2: xOf(e.b, w, m), lw: labelW(e.label), label: e.label, on: on };
      });
      const nL = pack(lives, w), nW = pack(works, w), nE = pack(evs, w);
      let y = axisH; const rows = [];
      [['Lives', nL], ['Works', nW], ['Events', nE]].forEach(function (r) { rows.push({ name: r[0], y0: y, n: Math.max(1, r[1]) }); y += hd + Math.max(1, r[1]) * rowH + 8; });
      const H = y;
      const svg = sv('svg', { viewBox: '0 0 ' + w + ' ' + H, width: '100%', role: 'img', 'aria-label': describe(selA) });
      svg.style.cssText = 'display:block;max-width:100%;height:auto;font-size:11px;font-family:inherit';
      const gid = W.uid('tl');
      const defs = sv('defs');
      const gl = sv('linearGradient', { id: gid + 'l', x1: '0', x2: '1', y1: '0', y2: '0' });
      gl.appendChild(sv('stop', { offset: '0', 'stop-color': 'var(--sc)', 'stop-opacity': '0' })); gl.appendChild(sv('stop', { offset: '1', 'stop-color': 'var(--sc)', 'stop-opacity': '1' }));
      const gr = sv('linearGradient', { id: gid + 'r', x1: '0', x2: '1', y1: '0', y2: '0' });
      gr.appendChild(sv('stop', { offset: '0', 'stop-color': 'var(--sc)', 'stop-opacity': '1' })); gr.appendChild(sv('stop', { offset: '1', 'stop-color': 'var(--sc)', 'stop-opacity': '0' }));
      defs.appendChild(gl); defs.appendChild(gr); svg.appendChild(defs);
      // band for the selected author's life
      if (selA) {
        const bx1 = xOf(selA.from, w, m), bx2 = xOf(lifeEnd(selA), w, m);
        svg.appendChild(sv('rect', { x: bx1, y: axisH - 4, width: Math.max(2, bx2 - bx1), height: H - axisH + 4, fill: 'var(--sc)', 'fill-opacity': '0.10' }));
      }
      // axis ticks
      [-250, -200, -150, -100, -50, 50, 100, 150].forEach(function (t) {
        const x = xOf(t, w, m);
        svg.appendChild(sv('line', { x1: x, x2: x, y1: 14, y2: H, stroke: 'var(--rule)', 'stroke-width': '1' }));
        svg.appendChild(sv('text', { x: x, y: 10, 'text-anchor': 'middle', fill: 'var(--ink-3)' }, t < 0 ? (-t) + ' BC' : 'AD ' + t));
      });
      const x0 = xOf(0, w, m);
      svg.appendChild(sv('line', { x1: x0, x2: x0, y1: 14, y2: H, stroke: 'var(--ink-3)', 'stroke-width': '1.5' }));
      svg.appendChild(sv('text', { x: x0, y: 10, 'text-anchor': 'middle', fill: 'var(--ink-2)' }, 'BC | AD'));
      rows.forEach(function (r) { svg.appendChild(sv('text', { x: m, y: r.y0 + 11, fill: 'var(--ink-2)', 'font-weight': '700' }, r.name)); });
      function bar(it, row, fromAbout, toAbout, point, kind) {
        const yy = row.y0 + hd + it.lane * rowH, g = sv('g', { opacity: String(it.on ? 1 : 0.5) });
        const x1 = it.x1, x2 = Math.max(it.x2, it.x1);
        const hh = kind === 'life' ? 8 : 7;
        if (point || x2 - x1 < 5) {
          const cx = (x1 + x2) / 2;
          g.appendChild(sv('rect', { x: cx - 3, y: yy + 2, width: 6, height: 6, transform: 'rotate(45 ' + cx + ' ' + (yy + 5) + ')', fill: kind === 'event' ? 'var(--ink-2)' : 'var(--sc2)' }));
        } else {
          const fill = kind === 'event' ? 'var(--ink-2)' : (kind === 'work' ? 'var(--sc2)' : 'var(--sc)');
          const fz = Math.min(12, (x2 - x1) / 2), r = sv('rect', { x: x1, y: yy + 1, width: x2 - x1, height: hh, rx: 2, fill: fill });
          g.appendChild(r);
          if (fromAbout) g.appendChild(sv('rect', { x: x1 - 0.5, y: yy + 1, width: fz + 1, height: hh, fill: 'var(--card)', 'fill-opacity': '0.78' }));
          if (toAbout) g.appendChild(sv('rect', { x: x2 - fz - 0.5, y: yy + 1, width: fz + 1, height: hh, fill: 'var(--card)', 'fill-opacity': '0.78' }));
        }
        const lx = it.left ? x1 - 5 : x2 + 5, anchor = it.left ? 'end' : 'start';
        const isSel = selA && it.on && kind !== 'event' ? true : false;
        g.appendChild(sv('text', { x: lx, y: yy + 9, 'text-anchor': anchor, fill: isSel ? 'var(--ink)' : 'var(--ink-2)', 'font-weight': isSel ? '700' : '400' }, it.label));
        svg.appendChild(g);
      }
      lives.forEach(function (it) { bar(it, rows[0], !!it.a.fAbout, !!it.a.tAbout || it.a.to == null, false, 'life'); });
      works.forEach(function (it) { bar(it, rows[1], !!it.a.w0About || !!it.a.wAbout, !!it.a.wAbout, it.a.w0 === it.a.w1, 'work'); });
      evs.forEach(function (it) { bar(it, rows[2], false, false, it.e.a === it.e.b, 'event'); });
      return svg;
    }
    function describe(a) {
      const names = visibleAuthors().map(function (x) { return x.name; }).join(', ');
      return 'Time line from 270 BC to AD 180 in three rows: the lives of ' + names + '; their works; and events. ' +
        (a ? a.name + ' is selected: ' + lifeText(a) + '. Events in his lifetime: ' + eventsDuring(a).map(function (e) { return e.label; }).join(', ') + '.' : 'No author is selected.') + ' The text below gives the same facts in words.';
    }
    function verticalList() {
      const selA = sel ? authorById(sel) : null, authors = visibleAuthors(), rows = [];
      authors.forEach(function (a) {
        rows.push({ y: a.from, kind: 'Life', text: a.name + ': ' + lifeText(a), on: !selA || selA.id === a.id, in: selA ? (a.from <= lifeEnd(selA) && lifeEnd(a) >= selA.from) : false });
        if (a.w0 != null) rows.push({ y: a.w0, kind: 'Work', text: a.work + ' (' + a.name + '): ' + a.wDate, on: !selA || selA.id === a.id, in: selA ? (a.w1 >= selA.from && a.w0 <= lifeEnd(selA)) : false });
      });
      EVENTS.forEach(function (e) { rows.push({ y: e.a, kind: 'Event', text: (e.a === e.b ? '' : fmtRange(e.a, e.b) + ': ') + e.t, on: true, in: selA ? (e.b >= selA.from && e.a <= lifeEnd(selA)) : false }); });
      rows.sort(function (p, q) { return p.y - q.y; });
      const ol = mk('ol', null, { 'aria-label': 'Dates in order, earliest first' });
      ol.style.cssText = 'list-style:none;margin:8px 0;padding:0;border-left:3px solid var(--rule)';
      rows.forEach(function (r) {
        const li = mk('li');
        li.style.cssText = 'margin:0;padding:4px 8px;font-size:0.92em;' + (r.in ? 'border-left:4px solid var(--sc);margin-left:-3px;background:var(--card);' : '') + (selA && !r.in && r.kind !== 'Life' ? 'opacity:0.75;' : '');
        const b = mk('strong', null, null, r.kind + ' · ' + fmtYear(r.y) + (r.in ? ' · overlaps his life' : ''));
        li.appendChild(b); li.appendChild(mk('span', null, null, ' ' + r.text));
        ol.appendChild(li);
      });
      return ol;
    }
    function explain(a) {
      const box = mk('div', null, { 'aria-live': 'polite' });
      box.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:10px 12px;margin:8px 0;background:var(--card)';
      if (!a) {
        box.appendChild(mk('p', null, null, 'No author chosen. Choose one of the buttons to see his life, his work, what the work is about, when its story is set, and the events he lived through.'));
        return box;
      }
      const p1 = mk('p'); p1.appendChild(mk('strong', null, null, a.name + ' (' + lifeText(a) + '). ')); p1.appendChild(document.createTextNode(a.bio));
      box.appendChild(p1);
      box.appendChild(mk('p', null, null, 'Work: ' + a.work + ', written ' + a.wDate + '. ' + a.about));
      box.appendChild(mk('p', null, null, 'When the story is set: ' + a.setIn));
      const ev = eventsDuring(a);
      box.appendChild(mk('p', null, null, ev.length ? 'Events he lived through (' + ev.length + '):' : 'No event on this chart falls in the part of his life that the chart can show.'));
      if (ev.length) {
        const ul = mk('ul'); ul.style.cssText = 'margin:4px 0 0;padding-left:20px';
        ev.forEach(function (e) { ul.appendChild(mk('li', null, null, eventSentence(e))); });
        box.appendChild(ul);
      }
      return box;
    }
    function renderExplore() {
      area.appendChild(mk('p', 'w-lab', null, 'Choose an author.'));
      const grp = mk('div', 'w-tabs', { role: 'group', 'aria-label': 'Authors' });
      grp.style.flexWrap = 'wrap';
      const all = mk('button', 'w-tab', { type: 'button', 'aria-pressed': sel ? 'false' : 'true', 'data-author': 'none' }, 'No author');
      all.onclick = function () { sel = ''; focusKey = 'none'; render(); W.say(el, 'No author selected.'); };
      grp.appendChild(all);
      cfg.ids.forEach(function (id) {
        const a = authorById(id), b = mk('button', 'w-tab', { type: 'button', 'aria-pressed': sel === id ? 'true' : 'false', 'data-author': id }, a.name);
        b.onclick = function () { sel = id; focusKey = id; render(); W.say(el, a.name + ', ' + lifeText(a) + '. ' + eventsDuring(a).length + ' events in his lifetime.'); };
        grp.appendChild(b);
      });
      area.appendChild(grp);
      const w = widthNow(); lastW = w;
      const narrow = w > 0 && w < 520;
      const holder = mk('div'); holder.style.cssText = 'margin:8px 0;overflow:hidden';
      if (narrow) holder.appendChild(verticalList()); else holder.appendChild(chart(w > 0 ? w : 600));
      area.appendChild(holder);
      area.appendChild(explain(sel ? authorById(sel) : null));
      area.appendChild(mk('p', 'w-note', null, 'A date marked "about" has a soft edge on the chart: the evidence does not fix the year. Try each author in turn and notice which events he lived through.'));
    }
    // ---------- put in order
    function curRound() { return cfg.rounds[roundIx % cfg.rounds.length]; }
    function newPerm() { perm = PERMS[(attempt + roundIx) % PERMS.length].slice(); }
    function move(i, d) {
      const j = i + d;
      if (j < 0 || j >= perm.length) { W.say(el, d < 0 ? 'Already first.' : 'Already last.'); return; }
      const t = perm[i]; perm[i] = perm[j]; perm[j] = t; checked = null; focusKey = (d < 0 ? 'up' : 'down') + j; render();
      W.say(el, curRound().items[perm[j]].label + ' is now number ' + (j + 1) + '.');
    }
    function renderOrder() {
      const round = curRound();
      if (!perm) newPerm();
      area.appendChild(mk('p', 'w-lab', null, 'Round ' + ((roundIx % cfg.rounds.length) + 1) + ' of ' + cfg.rounds.length + ': ' + round.title + '. Put the six events in order, earliest at the top.'));
      const ol = mk('ol', null, { 'aria-label': 'Six events, in your order' });
      ol.style.cssText = 'margin:8px 0;padding-left:24px';
      perm.forEach(function (idx, i) {
        const it = round.items[idx], li = mk('li'); li.style.cssText = 'margin:4px 0;padding:4px 0';
        li.appendChild(mk('span', null, null, it.label + ' '));
        const up = mk('button', 'btn btn-sec btn-sm', { type: 'button', 'aria-label': 'Move up: ' + it.label, 'data-key': 'up' + i }, 'Up');
        const dn = mk('button', 'btn btn-sec btn-sm', { type: 'button', 'aria-label': 'Move down: ' + it.label, 'data-key': 'down' + i }, 'Down');
        if (i === 0) up.setAttribute('aria-disabled', 'true'); if (i === perm.length - 1) dn.setAttribute('aria-disabled', 'true');
        up.onclick = function () { move(i, -1); }; dn.onclick = function () { move(i, 1); };
        li.appendChild(up); li.appendChild(document.createTextNode(' ')); li.appendChild(dn);
        if (checked) li.appendChild(mk('span', null, null, checked.marks[i] ? ' Right place.' : ' Not the right place.'));
        ol.appendChild(li);
      });
      area.appendChild(ol);
      const row = mk('div', 'w-row'); row.style.cssText = 'gap:6px';
      const bCheck = mk('button', 'btn btn-sec', { type: 'button', 'data-role': 'check' }, 'Check my order');
      bCheck.onclick = function () {
        checked = checkOrder(round, orderOf(round, perm)); focusKey = 'result'; render();
        W.say(el, checked.all ? 'All six in the right order.' : checked.n + ' of 6 in the right place.');
      };
      const bShuf = mk('button', 'btn btn-sec', { type: 'button' }, 'Shuffle again');
      bShuf.onclick = function () { attempt += 1; newPerm(); checked = null; focusKey = 'check'; render(); W.say(el, 'Shuffled.'); };
      const bNext = mk('button', 'btn btn-sec', { type: 'button' }, 'Next round');
      bNext.onclick = function () { roundIx += 1; attempt = 0; perm = null; checked = null; focusKey = 'check'; render(); W.say(el, 'Next round.'); };
      row.appendChild(bCheck); row.appendChild(bShuf); row.appendChild(bNext); area.appendChild(row);
      if (checked) {
        const res = mk('div', null, { role: 'status', 'data-role': 'result', tabindex: '-1' });
        res.style.cssText = 'border:1px solid var(--rule);border-radius:8px;padding:10px 12px;margin:8px 0;background:var(--card)';
        const head = mk('p', null, null, checked.all ? 'All six are in the right order.' : checked.n + ' of 6 are in the right place.');
        head.style.fontWeight = '700'; res.appendChild(head);
        res.appendChild(mk('p', null, null, 'The right order, earliest first:'));
        const ol2 = mk('ol'); ol2.style.cssText = 'margin:4px 0;padding-left:22px';
        round.items.forEach(function (it) { ol2.appendChild(mk('li', null, null, it.d + ': ' + it.label)); });
        res.appendChild(ol2);
        res.appendChild(mk('p', 'w-note', null, 'Why: ' + round.why));
        area.appendChild(res);
      } else area.appendChild(mk('p', 'w-note', null, 'Use the Up and Down buttons next to each card, then press Check. A date marked "about" is only approximately right.'));
    }
    function render() {
      area.textContent = '';
      bExplore.setAttribute('aria-pressed', mode === 'explore' ? 'true' : 'false'); bOrder.setAttribute('aria-pressed', mode === 'order' ? 'true' : 'false');
      if (mode === 'order' && cfg.rounds.length === 0) mode = 'explore';
      if (mode === 'order') renderOrder(); else renderExplore();
      const f = focusKey; focusKey = '';
      if (f) {
        let t = null;
        if (f === 'none') t = area.querySelector('[data-author="none"]');
        else if (f === 'check') t = area.querySelector('[data-role="check"]');
        else if (f === 'result') t = area.querySelector('[data-role="result"]');
        else if (/^(up|down)\d+$/.test(f)) t = area.querySelector('[data-key="' + f + '"]') || area.querySelector('[data-key="' + (/^up/.test(f) ? 'down' : 'up') + f.replace(/^(up|down)/, '') + '"]');
        else t = area.querySelector('[data-author="' + f + '"]');
        if (t && t.focus) t.focus();
      }
    }
    function onResize() {
      if (timer) clearTimeout(timer);
      timer = setTimeout(function () {
        const w = widthNow();
        if (mode === 'explore' && w > 0 && (Math.abs(w - lastW) > 40 || ((w < 520) !== (lastW < 520)))) render();
      }, 150);
    }
    if (typeof window !== 'undefined' && window.addEventListener) window.addEventListener('resize', onResize);
    if (cfg.mode === 'order' && cfg.rounds.length === 0) mode = 'explore';
    render();
  });
})();

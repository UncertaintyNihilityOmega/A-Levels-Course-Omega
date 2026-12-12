/* ita-card: practise Paper 3, Task 1 with an original stimulus card, the 5-minute preparation and the 6-7 minute discussion.
   GENERATED: widgets/ita-card.js is written by data/ita-card-build.py from this template and the twelve cards of
   chapters/ita.sp.card.md. Edit the template (or the chapter), then run: py data/ita-card-build.py
   Attributes (all optional):
     data-theme  1-4: offer only cards of that theme (the real test offers two sub-themes from two different themes)
     data-cards  JSON array of your own cards (same fields as the built-in ones); wrong JSON shows a message and uses the built-in cards
   The cards are original, in Pearson's format; they are not real Pearson cards. */
(function () {
  'use strict';

  const BUILTIN = /*CARDS*/[{"n": 1, "theme": 1, "themeName": "I cambiamenti della società italiana", "sub": "L'evoluzione della famiglia italiana", "A": {"text": "Avere figli è ormai un lusso: per questo in Italia nascono così pochi bambini.", "points": ["le ragioni della bassa natalità", "il ruolo dello Stato e delle aziende"], "q": ["Secondo te, perché in Italia nascono sempre meno bambini?", "Che cosa può fare lo Stato per aiutare le giovani coppie?"]}, "B": {"text": "I nonni sono la vera assicurazione della famiglia italiana.", "points": ["il ruolo dei nonni nella cura dei nipoti", "i cambiamenti nei rapporti tra le generazioni"], "q": ["Secondo te, che ruolo hanno i nonni nelle famiglie italiane di oggi?", "In che modo sono cambiati i rapporti tra le generazioni?"]}, "part2": ["Che rapporto c'è tra il lavoro precario e le scelte familiari dei giovani?", "Quanto conta l'istruzione per le opportunità dei giovani italiani?", "Perché molti giovani laureati lasciano l'Italia?", "Che cosa possono fare le aziende per aiutare i genitori che lavorano?"]}, {"n": 2, "theme": 1, "themeName": "I cambiamenti della società italiana", "sub": "L'istruzione", "A": {"text": "L'università italiana è troppo teorica: i laureati escono senza competenze pratiche.", "points": ["il rapporto tra teoria e pratica negli studi universitari", "il ruolo degli stage e dell'esperienza di lavoro"], "q": ["Secondo te, l'università italiana prepara abbastanza al mondo del lavoro?", "Che ruolo possono avere gli stage?"]}, "B": {"text": "L'esame di maturità non serve più: sarebbe meglio valutare gli studenti durante tutto l'anno.", "points": ["lo scopo dell'esame di maturità", "i vantaggi e gli svantaggi di una valutazione continua"], "q": ["Secondo te, a che cosa serve oggi l'esame di maturità?", "Quali vantaggi avrebbe una valutazione continua?"]}, "part2": ["Perché in Italia ci sono meno laureati che nella media europea?", "Quali problemi hanno gli studenti nelle scuole italiane?", "Perché tanti giovani italiani vanno a lavorare all'estero?", "Come cambia la famiglia quando i figli studiano più a lungo?"]}, {"n": 3, "theme": 1, "themeName": "I cambiamenti della società italiana", "sub": "Il mondo del lavoro", "A": {"text": "Un salario minimo per legge è l'unico modo per proteggere i lavoratori poveri.", "points": ["la situazione dei salari e dei contratti in Italia", "il ruolo dei sindacati"], "q": ["Secondo te, perché in Italia molti lavoratori guadagnano poco?", "Che cosa possono fare i sindacati per difendere i lavoratori?"]}, "B": {"text": "Le imprese familiari sono il cuore dell'economia italiana, ma frenano i giovani.", "points": ["il ruolo delle imprese familiari nell'economia", "le difficoltà del passaggio da una generazione all'altra"], "q": ["Secondo te, quali sono i punti di forza delle imprese familiari?", "Perché il passaggio da una generazione all'altra è difficile?"]}, "part2": ["Perché in Italia lavorano meno donne che negli altri Paesi europei?", "Come ha cambiato il lavoro da casa la vita dei lavoratori?", "Com'è la situazione della disoccupazione giovanile?", "Come influisce il lavoro precario sulle scelte familiari dei giovani?"]}, {"n": 4, "theme": 2, "themeName": "La cultura politica ed artistica nei Paesi di lingua italiana", "sub": "La musica", "A": {"text": "La musica italiana di oggi parla ai giovani meglio di quella del passato.", "points": ["i generi musicali più ascoltati dai giovani", "il confronto con i cantautori del passato"], "q": ["Secondo te, quali generi musicali piacciono di più ai giovani italiani?", "In che cosa i cantautori del passato sono diversi dagli artisti di oggi?"]}, "B": {"text": "I concerti dal vivo sono ancora il modo migliore di vivere la musica.", "points": ["il valore dell'esperienza dal vivo", "l'impatto dei social e dello streaming sul rapporto con gli artisti"], "q": ["Secondo te, perché i concerti dal vivo sono ancora così popolari?", "Come sono cambiati i rapporti tra artisti e fan con i social?"]}, "part2": ["Che ruolo ha la televisione nella diffusione della musica italiana?", "Quanto influiscono i social media sui gusti musicali?", "Quali feste o tradizioni italiane sono legate alla musica?", "Perché la musica popolare è importante per l'identità di un Paese?"]}, {"n": 5, "theme": 2, "themeName": "La cultura politica ed artistica nei Paesi di lingua italiana", "sub": "I media", "A": {"text": "I giornali online hanno reso l'informazione più libera, ma anche meno affidabile.", "points": ["i vantaggi e i rischi delle notizie online", "come si riconoscono le notizie false"], "q": ["Secondo te, quali sono i vantaggi di leggere le notizie online?", "Come si può riconoscere una notizia falsa?"]}, "B": {"text": "La libertà di stampa in Italia è in pericolo.", "points": ["le minacce ai giornalisti", "il ruolo della Costituzione e delle autorità di controllo"], "q": ["Secondo te, la stampa italiana è davvero libera?", "Che cosa può fare un cittadino per difendere la libertà di espressione?"]}, "part2": ["Che ruolo ha la musica nei programmi televisivi italiani?", "Che cosa pensi del Festival di Sanremo?", "Perché i giovani leggono sempre meno i giornali di carta?", "Quali feste popolari sono ancora seguite in televisione?"]}, {"n": 6, "theme": 2, "themeName": "La cultura politica ed artistica nei Paesi di lingua italiana", "sub": "Il patrimonio culturale", "A": {"text": "Le feste religiose dei santi patroni tengono unite le comunità locali.", "points": ["il ruolo delle feste religiose nella vita di una comunità", "la partecipazione dei giovani"], "q": ["Secondo te, perché le feste del santo patrono sono ancora importanti per molte comunità?", "I giovani partecipano ancora a queste tradizioni?"]}, "B": {"text": "La cucina italiana è il patrimonio culturale più importante del Paese.", "points": ["il rapporto tra cucina e identità regionale", "il riconoscimento internazionale delle tradizioni italiane"], "q": ["Secondo te, che cosa rende la cucina italiana parte della cultura del Paese?", "Perché ogni regione difende i suoi piatti tradizionali?"]}, "part2": ["Come racconta la stampa le feste e le tradizioni italiane?", "Che rapporto c'è tra la musica e le tradizioni popolari?", "Il turismo aiuta o danneggia le tradizioni locali?", "Che cosa possono fare i giovani per conservare il patrimonio culturale?"]}, {"n": 7, "theme": 3, "themeName": "L'Italia: una società in evoluzione", "sub": "L'impatto positivo dell'immigrazione", "A": {"text": "Gli immigrati fanno i lavori che gli italiani non vogliono più fare.", "points": ["i settori in cui lavorano gli immigrati", "i salari e le condizioni di lavoro"], "q": ["Secondo te, in quali settori lavorano soprattutto gli immigrati?", "Quanto è vero che gli immigrati fanno lavori che gli italiani rifiutano?"]}, "B": {"text": "Lo sport e la cucina sono i luoghi in cui l'integrazione funziona meglio.", "points": ["il contributo degli immigrati alla cultura quotidiana", "lo sport come strumento di inclusione"], "q": ["Secondo te, perché lo sport aiuta l'integrazione?", "In che modo gli immigrati hanno cambiato la vita culturale delle città italiane?"]}, "part2": ["Quali sono i principali ostacoli all'integrazione in Italia?", "Perché la cittadinanza è un tema così discusso?", "Perché molti giovani italiani emigrano?", "In che modo l'immigrazione cambia la demografia italiana?"]}, {"n": 8, "theme": 3, "themeName": "L'Italia: una società in evoluzione", "sub": "I problemi della migrazione", "A": {"text": "Imparare l'italiano è il primo passo verso l'integrazione.", "points": ["il ruolo della lingua nel lavoro e a scuola", "i corsi di italiano per stranieri"], "q": ["Secondo te, perché la lingua è così importante per l'integrazione?", "Che cosa possono fare le scuole per i ragazzi che arrivano senza parlare italiano?"]}, "B": {"text": "I giovani italiani che emigrano sono un danno per il Paese, non un'opportunità.", "points": ["le cause dell'emigrazione dei giovani", "l'impatto sull'economia e sulle famiglie"], "q": ["Secondo te, perché tanti giovani italiani vanno a lavorare all'estero?", "Quali conseguenze ha l'emigrazione per l'Italia?"]}, "part2": ["Gli immigrati possono compensare la partenza dei giovani italiani?", "Perché i giovani del Sud lasciano la loro regione?", "Quale contributo danno gli immigrati all'economia?", "Come viene percepita l'immigrazione nelle diverse parti d'Italia?"]}, {"n": 9, "theme": 3, "themeName": "L'Italia: una società in evoluzione", "sub": "Il divario Nord/Sud", "A": {"text": "Il turismo può essere la soluzione per lo sviluppo del Sud.", "points": ["le risorse turistiche del Mezzogiorno", "i limiti di un'economia basata sul turismo"], "q": ["Secondo te, quali risorse ha il Sud per attirare turisti?", "Perché il turismo da solo non basta a ridurre il divario?"]}, "B": {"text": "I pregiudizi tra Nord e Sud sono ancora forti, soprattutto tra i giovani.", "points": ["gli stereotipi tra settentrionali e meridionali", "il ruolo della scuola e dei media"], "q": ["Secondo te, quali sono gli stereotipi più diffusi tra Nord e Sud?", "In che modo i media possono ridurre o aumentare questi pregiudizi?"]}, "part2": ["Perché i giovani laureati del Sud partono?", "Quale ruolo hanno gli immigrati nell'economia del Nord?", "Che differenze ci sono tra uomini e donne nel mercato del lavoro del Sud?", "Come influisce la criminalità organizzata sullo sviluppo del Sud?"]}, {"n": 10, "theme": 4, "themeName": "Dal fascismo ai giorni nostri", "sub": "L'ascesa di Mussolini", "A": {"text": "Il delitto Matteotti segnò la fine della democrazia liberale in Italia.", "points": ["che cosa accadde a Giacomo Matteotti nel 1924", "come reagirono il governo e l'opposizione"], "q": ["Secondo te, perché il delitto Matteotti fu un momento decisivo?", "Perché l'opposizione non riuscì a fermare Mussolini?"]}, "B": {"text": "Le squadre fasciste ebbero più peso della politica nell'ascesa di Mussolini.", "points": ["la violenza squadrista tra il 1920 e il 1922", "il sostegno degli industriali e dei proprietari terrieri"], "q": ["Secondo te, quale ruolo ebbe la violenza nell'ascesa del fascismo?", "Perché industriali e proprietari terrieri sostennero il fascismo?"]}, "part2": ["Come cambiò la vita degli italiani sotto la dittatura?", "Perché i giovani erano importanti per il regime?", "Quali conseguenze ebbe la guerra per la popolazione?", "In che modo la memoria del fascismo è ancora viva oggi?"]}, {"n": 11, "theme": 4, "themeName": "Dal fascismo ai giorni nostri", "sub": "Il fascismo durante la Seconda Guerra Mondiale", "A": {"text": "L'ingresso in guerra del 1940 fu un errore politico e militare di Mussolini.", "points": ["la preparazione dell'esercito italiano nel 1940", "l'alleanza con la Germania"], "q": ["Secondo te, perché Mussolini decise di entrare in guerra nel 1940?", "Come andò la guerra per l'esercito italiano?"]}, "B": {"text": "I giovani cresciuti sotto il fascismo erano educati a obbedire, non a pensare.", "points": ["la scuola e le organizzazioni giovanili del regime", "la propaganda e il culto del capo"], "q": ["Secondo te, come cercava il regime di educare i giovani?", "Che effetto aveva la propaganda sulla vita quotidiana?"]}, "part2": ["Come cadde il regime nel 1943?", "Quale fu il ruolo delle donne durante la guerra?", "Come fu possibile l'ascesa di Mussolini nel 1922?", "Che cosa è rimasto del fascismo nella società italiana?"]}, {"n": 12, "theme": 4, "themeName": "Dal fascismo ai giorni nostri", "sub": "Dalla dittatura alla democrazia", "A": {"text": "L'8 settembre 1943 fu il momento più tragico della storia dell'Italia unita.", "points": ["che cosa accadde dopo l'annuncio dell'armistizio", "la situazione dell'esercito e della popolazione"], "q": ["Secondo te, perché l'8 settembre 1943 è una data così importante?", "Che cosa successe all'esercito italiano dopo l'annuncio dell'armistizio?"]}, "B": {"text": "Il voto delle donne nel 1946 cambiò per sempre la politica italiana.", "points": ["il voto delle donne nel referendum del 2 giugno 1946", "le prime donne elette all'Assemblea Costituente"], "q": ["Secondo te, perché il voto delle donne nel 1946 fu un passo storico?", "Che cosa dice la Costituzione sull'uguaglianza tra donne e uomini?"]}, "part2": ["Perché la Resistenza è ancora importante per gli italiani?", "Che cosa cambiò con la Repubblica e la Costituzione?", "Come ricostruì l'Italia la sua economia dopo la guerra?", "Quale ruolo ebbe l'Italia tra i sei Paesi fondatori della Comunità europea?"]}]/*END*/;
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

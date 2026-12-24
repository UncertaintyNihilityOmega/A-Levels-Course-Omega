/* lang-ipa: the IPA symbols printed in Paper 3 (Received Pronunciation).
   <div class="widget" data-w="lang-ipa" data-mode="chart"></div>   data-mode="chart|build"
   chart: data-symbol="ʃ" picks the symbol shown first. build: data-word="bird" picks the first word.
   Data: symbol -> description and two example words; word -> accepted arrays of symbols. */
(function () {
  'use strict';

  // [symbol, type, description, partner, confused symbol, why, [before, letters, after, transcription] x2]
  const C = (s, voi, place, man, partner, conf, why, a, b) => ({ s: s, type: 'c', voi: voi, place: place, man: man, partner: partner, conf: conf, why: why, ex: [a, b] });
  const V = (s, height, pos, len, lips, conf, why, a, b) => ({ s: s, type: 'v', height: height, pos: pos, len: len, lips: lips, conf: conf, why: why, ex: [a, b] });
  const D = (s, from, to, conf, why, a, b) => ({ s: s, type: 'd', from: from, to: to, conf: conf, why: why, ex: [a, b] });
  const VL = 'voiceless', VD = 'voiced';

  const CONS = [
    C('p', VL, 'bilabial (both lips)', 'plosive', 'b', 'b', 'They differ only in voicing: pat and bat.', ['', 'p', 'en', 'pen'], ['ha', 'pp', 'y', 'hæpɪ']),
    C('b', VD, 'bilabial (both lips)', 'plosive', 'p', 'p', 'They differ only in voicing.', ['', 'b', 'ig', 'bɪg'], ['ru', 'bb', 'er', 'rʌbə']),
    C('t', VL, 'alveolar (gum ridge)', 'plosive', 'd', 'ʔ', 'Many speakers use a glottal stop for a t, as in bottle.', ['', 't', 'in', 'tɪn'], ['le', 'tt', 'er', 'letə']),
    C('d', VD, 'alveolar (gum ridge)', 'plosive', 't', 'ð', 'Day has a plosive; they has a dental fricative.', ['', 'd', 'og', 'dɒg'], ['la', 'dd', 'er', 'lædə']),
    C('k', VL, 'velar (soft palate)', 'plosive', 'g', 'g', 'Coat and goat differ only in voicing. There is no /c/ or /q/.', ['', 'c', 'at', 'kæt'], ['s', 'ch', 'ool', 'skuːl']),
    C('g', VD, 'velar (soft palate)', 'plosive', 'k', 'dʒ', 'Giant begins with /dʒ/, not /g/: check the sound, not the letter g.', ['', 'g', 'o', 'gəʊ'], ['bi', 'gg', 'er', 'bɪgə']),
    C('f', VL, 'labiodental (lip and teeth)', 'fricative', 'v', 'θ', 'In many accents thin sounds like fin.', ['', 'f', 'ish', 'fɪʃ'], ['', 'ph', 'one', 'fəʊn']),
    C('v', VD, 'labiodental (lip and teeth)', 'fricative', 'f', 'w', 'Vet and wet differ in place and manner.', ['', 'v', 'an', 'væn'], ['o', 'f', '', 'ɒv']),
    C('θ', VL, 'dental (tongue and teeth)', 'fricative', 'ð', 'f', 'Thin and fin differ only in place.', ['', 'th', 'ank', 'θæŋk'], ['ba', 'th', '', 'bɑːθ']),
    C('ð', VD, 'dental (tongue and teeth)', 'fricative', 'θ', 'v', 'In many accents brother has /v/ in the middle.', ['', 'th', 'is', 'ðɪs'], ['mo', 'th', 'er', 'mʌðə']),
    C('s', VL, 'alveolar (gum ridge)', 'fricative', 'z', 'ʃ', 'Sip and ship differ only in place.', ['', 's', 'un', 'sʌn'], ['', 'c', 'ity', 'sɪtɪ']),
    C('z', VD, 'alveolar (gum ridge)', 'fricative', 's', 's', 'The plural letter s is often /z/, as in dogs.', ['', 'z', 'oo', 'zuː'], ['dog', 's', '', 'dɒgz']),
    C('ʃ', VL, 'post-alveolar', 'fricative', 'ʒ', 's', 'The tongue is further back than for /s/.', ['', 's', 'ugar', 'ʃʊgə'], ['na', 'ti', 'on', 'neɪʃən']),
    C('ʒ', VD, 'post-alveolar', 'fricative', 'ʃ', 'dʒ', 'Pleasure has no burst at the start of the sound; jam has one.', ['plea', 's', 'ure', 'pleʒə'], ['vi', 'si', 'on', 'vɪʒən']),
    C('h', VL, 'glottal (voice box)', 'fricative', '', 'ʔ', 'Both are glottal, but /ʔ/ is a closure and /h/ a flow of air. The h is silent in hour.', ['', 'h', 'at', 'hæt'], ['', 'wh', 'o', 'huː']),
    C('tʃ', VL, 'post-alveolar', 'affricate', 'dʒ', 'ʃ', 'Chip starts with a burst; ship does not.', ['', 'ch', 'urch', 'tʃɜːtʃ'], ['na', 't', 'ure', 'neɪtʃə']),
    C('dʒ', VD, 'post-alveolar', 'affricate', 'tʃ', 'j', 'Jam begins /dʒ/, yam begins /j/.', ['', 'j', 'udge', 'dʒʌdʒ'], ['', 'g', 'iant', 'dʒaɪənt']),
    C('m', VD, 'bilabial (both lips)', 'nasal', '', 'n', 'Both are nasal; the place differs.', ['', 'm', 'an', 'mæn'], ['co', 'mb', '', 'kəʊm']),
    C('n', VD, 'alveolar (gum ridge)', 'nasal', '', 'ŋ', 'Sin and sing differ only in place.', ['', 'n', 'et', 'net'], ['', 'kn', 'ee', 'niː']),
    C('ŋ', VD, 'velar (soft palate)', 'nasal', '', 'n', 'Do not add /g/: singer is /sɪŋə/, finger /fɪŋgə/.', ['lo', 'ng', '', 'lɒŋ'], ['thi', 'n', 'k', 'θɪŋk']),
    C('l', VD, 'alveolar (gum ridge)', 'lateral approximant', '', 'r', 'Both are voiced approximants.', ['', 'l', 'eg', 'leg'], ['ye', 'll', 'ow', 'jeləʊ']),
    C('r', VD, 'post-alveolar', 'approximant', '', 'w', 'Young children often say /w/ for /r/ (gliding).', ['', 'r', 'ed', 'red'], ['ca', 'rr', 'ot', 'kærət']),
    C('w', VD, 'labial-velar (rounded lips)', 'approximant', '', 'v', 'Wet and vet differ in place and manner.', ['', 'w', 'et', 'wet'], ['q', 'u', 'een', 'kwiːn']),
    C('j', VD, 'palatal (hard palate)', 'approximant', '', 'dʒ', 'This is the first sound of you, not of jam.', ['', 'y', 'ou', 'juː'], ['c', 'u', 'be', 'kjuːb']),
    C('ʔ', VL, 'glottal (voice box)', 'plosive (glottal stop)', '', 't', 'Many speakers use it where the spelling has t.', ['', 'uh-oh', '', 'ʌʔəʊ'], ['bo', 'tt', 'le', 'bɒʔəl'])
  ];
  const VOW = [
    V('iː', 'close', 'front', 'long', 'spread', 'ɪ', 'Sheep and ship.', ['b', 'ea', 't', 'biːt'], ['k', 'ey', '', 'kiː']),
    V('ɪ', 'nearly close', 'front', 'short', 'loose', 'iː', 'Ship and sheep.', ['b', 'i', 't', 'bɪt'], ['g', 'y', 'm', 'dʒɪm']),
    V('e', 'mid', 'front', 'short', 'loose', 'æ', 'Bet and bat.', ['b', 'e', 't', 'bet'], ['h', 'ea', 'd', 'hed']),
    V('æ', 'nearly open', 'front', 'short', 'loose', 'ʌ', 'Cat and cut.', ['b', 'a', 't', 'bæt'], ['h', 'a', 'nd', 'hænd']),
    V('ʌ', 'nearly open', 'central', 'short', 'loose', 'æ', 'Cut and cat.', ['c', 'u', 'p', 'kʌp'], ['l', 'o', 've', 'lʌv']),
    V('ɑː', 'open', 'back', 'long', 'loose', 'æ', 'Many northern and American accents use /æ/ in bath.', ['c', 'ar', '', 'kɑː'], ['b', 'a', 'th', 'bɑːθ']),
    V('ɒ', 'open', 'back', 'short', 'rounded', 'ɔː', 'Cot and caught.', ['p', 'o', 't', 'pɒt'], ['w', 'a', 'sh', 'wɒʃ']),
    V('ɔː', 'mid', 'back', 'long', 'rounded', 'ɒ', 'Caught and cot.', ['p', 'or', 't', 'pɔːt'], ['s', 'aw', '', 'sɔː']),
    V('ʊ', 'nearly close', 'back', 'short', 'rounded', 'uː', 'Full and fool.', ['b', 'oo', 'k', 'bʊk'], ['p', 'u', 't', 'pʊt']),
    V('uː', 'close', 'back', 'long', 'rounded', 'ʊ', 'Fool and full.', ['f', 'oo', 'd', 'fuːd'], ['bl', 'ue', '', 'bluː']),
    V('ɜː', 'mid', 'central', 'long', 'loose', 'ə', 'Both are central; only /ɜː/ is long and stressed.', ['b', 'ir', 'd', 'bɜːd'], ['n', 'ur', 'se', 'nɜːs']),
    V('ə', 'mid', 'central', 'short (weak syllables only)', 'loose', 'ɜː', 'Schwa is weak; /ɜː/ is long.', ['', 'a', 'bout', 'əbaʊt'], ['sof', 'a', '', 'səʊfə'])
  ];
  const DIPH = [
    D('eɪ', 'e', 'ɪ', 'e', 'Pain glides; pen does not.', ['d', 'ay', '', 'deɪ'], ['r', 'ai', 'n', 'reɪn']),
    D('aɪ', 'a', 'ɪ', 'eɪ', 'Buy and bay start in different places.', ['t', 'i', 'me', 'taɪm'], ['sk', 'y', '', 'skaɪ']),
    D('ɔɪ', 'ɔ', 'ɪ', 'aɪ', 'Toy and tie.', ['b', 'oy', '', 'bɔɪ'], ['c', 'oi', 'n', 'kɔɪn']),
    D('aʊ', 'a', 'ʊ', 'əʊ', 'Now and no.', ['c', 'ow', '', 'kaʊ'], ['h', 'ou', 'se', 'haʊs']),
    D('əʊ', 'ə', 'ʊ', 'ɔː', 'Coat and caught.', ['b', 'oa', 't', 'bəʊt'], ['sn', 'ow', '', 'snəʊ']),
    D('ɪə', 'ɪ', 'ə', 'eə', 'Ear and air.', ['', 'ear', '', 'ɪə'], ['h', 'ere', '', 'hɪə']),
    D('eə', 'e', 'ə', 'ɪə', 'Air and ear.', ['', 'air', '', 'eə'], ['ch', 'air', '', 'tʃeə']),
    D('ʊə', 'ʊ', 'ə', 'ɔː', 'Many speakers say cure and tour with /ɔː/.', ['c', 'ure', '', 'kjʊə'], ['t', 'our', '', 'tʊə'])
  ];
  const GROUPS = [['Consonants (and the glottal stop)', CONS], ['Pure vowels', VOW], ['Diphthongs', DIPH]];
  const ALL = CONS.concat(VOW, DIPH);
  const BY = {};
  ALL.forEach(function (x) { BY[x.s] = x; });

  // word -> accepted transcriptions, symbols separated by spaces; easy to hard
  const WORDS = [
    ['cat', 'k æ t'], ['shoe', 'ʃ uː'], ['thin', 'θ ɪ n'], ['day', 'd eɪ'], ['time', 't aɪ m'], ['boat', 'b əʊ t'],
    ['car', 'k ɑː'], ['bird', 'b ɜː d'], ['book', 'b ʊ k'], ['cheese', 'tʃ iː z'], ['young', 'j ʌ ŋ'], ['boy', 'b ɔɪ'],
    ['house', 'h aʊ s'], ['here', 'h ɪə'], ['chair', 'tʃ eə'], ['yacht', 'j ɒ t'], ['judge', 'dʒ ʌ dʒ'], ['horse', 'h ɔː s'],
    ['about', 'ə b aʊ t'], ['cure', 'k j ʊə', 'k j ɔː'], ['pleasure', 'p l e ʒ ə'], ['language', 'l æ ŋ g w ɪ dʒ'],
    ['question', 'k w e s tʃ ə n'], ['photography', 'f ə t ɒ g r ə f ɪ', 'f ə t ɒ g r ə f iː']
  ].map(function (w) { return { word: w[0], forms: w.slice(1).map(function (f) { return f.split(' '); }) }; });

  function describe(x) {
    if (x.type === 'c') return x.voi + ' ' + x.place.replace(/ \(.*\)/, '') + ' ' + x.man.replace(/ \(.*\)/, '');
    if (x.type === 'v') return (x.len.indexOf('long') === 0 ? 'long ' : 'short ') + x.height + ' ' + x.pos + ' vowel';
    return 'diphthong gliding from /' + x.from + '/ towards /' + x.to + '/';
  }

  W.register('lang-ipa', function (el, opts) {
    const h = W.h;
    const { body } = W.frame(el, 'IPA trainer', 'The symbols Paper 3 prints, with Received Pronunciation');
    const notes = [];
    let mode = opts.mode || 'chart';
    if (mode !== 'chart' && mode !== 'build') { notes.push('There is no mode called "' + opts.mode + '", so the chart is shown.'); mode = 'chart'; }
    let current = BY[opts.symbol] || BY['ʃ'];
    if (opts.symbol && !BY[opts.symbol]) notes.push('"' + opts.symbol + '" is not one of the printed symbols.');
    let wi = 0;
    if (opts.word) {
      const at = WORDS.findIndex(function (w) { return w.word === opts.word; });
      if (at < 0) notes.push('"' + opts.word + '" is not in the word list, so the first word is shown.'); else wi = at;
    }
    notes.forEach(function (n) { body.append(h('p', { class: 'w-err', text: n })); });

    // ---------- a grid of symbol buttons with arrow-key movement ----------
    function grid(onPick, verb) {
      const wrap = h('div', {}), buttons = [], rowsOf = [], sizes = [];
      let cols = 6, here = 0;
      GROUPS.forEach(function (g) {
        const box = h('div', { role: 'group', 'aria-label': g[0], style: { display: 'grid', gap: '5px', marginBottom: '10px' } });
        sizes.push({ box: box, first: buttons.length, n: g[1].length });
        g[1].forEach(function (x) {
          const i = buttons.length;
          const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', tabindex: i ? '-1' : '0', 'aria-label': verb + ' ' + x.s + ' as in ' + x.ex[0].slice(0, 3).join(''), text: x.s,
            style: { fontSize: '17px', minWidth: '0', padding: '6px 2px', justifyContent: 'center', textAlign: 'center' }, onclick: function () { setHere(i); onPick(x); } });
          buttons.push(b); box.append(b);
        });
        wrap.append(h('p', { class: 'w-lab', text: g[0] }), box);
      });
      function setHere(i) { buttons[here].tabIndex = -1; here = i; buttons[here].tabIndex = 0; }
      function layout() {
        const want = wrap.clientWidth > 520 ? 10 : 6;
        if (want === cols && rowsOf.length) return;
        cols = want;
        rowsOf.length = 0;
        sizes.forEach(function (s) {
          s.box.style.gridTemplateColumns = 'repeat(' + cols + ', minmax(0, 1fr))';
          for (let i = 0; i < s.n; i += cols) {
            const row = [];
            for (let j = i; j < Math.min(i + cols, s.n); j++) row.push(s.first + j);
            rowsOf.push(row);
          }
        });
      }
      wrap.addEventListener('keydown', function (e) {
        const i = buttons.indexOf(e.target);
        if (i < 0) return;
        layout();
        let next = null;
        if (e.key === 'ArrowRight') next = Math.min(i + 1, buttons.length - 1);
        else if (e.key === 'ArrowLeft') next = Math.max(i - 1, 0);
        else if (e.key === 'ArrowUp' || e.key === 'ArrowDown') {
          const r = rowsOf.findIndex(function (row) { return row.indexOf(i) >= 0; });
          const c = rowsOf[r].indexOf(i);
          const nr = rowsOf[r + (e.key === 'ArrowDown' ? 1 : -1)];
          next = nr ? nr[Math.min(c, nr.length - 1)] : i;
        } else if (e.key === 'Home') next = 0;
        else if (e.key === 'End') next = buttons.length - 1;
        if (next === null) return;
        e.preventDefault(); setHere(next); buttons[next].focus();
      });
      layout();
      // deferred: changing the columns changes the height, which must not re-enter the observer
      if (window.ResizeObserver) new ResizeObserver(function () { requestAnimationFrame(layout); }).observe(wrap);
      return { el: wrap, buttons: buttons, select: function (x) {
        buttons.forEach(function (b, i) { b.setAttribute('aria-pressed', ALL[i] === x ? 'true' : 'false'); b.classList.toggle('btn-sec', ALL[i] !== x); });
        setHere(ALL.indexOf(x));
      } };
    }

    // ---------- mode tabs ----------
    const tabs = h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Mode' });
    const chartBox = h('div', {}), buildBox = h('div', {});
    const tabBtns = [['chart', 'Chart'], ['build', 'Build a word']].map(function (t) {
      const b = h('button', { type: 'button', class: 'w-tab', text: t[1], onclick: function () { show(t[0]); } });
      b.dataset.mode = t[0]; tabs.append(b); return b;
    });
    function show(m) {
      mode = m;
      tabBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.mode === m ? 'true' : 'false'); });
      chartBox.style.display = m === 'chart' ? '' : 'none';
      buildBox.style.display = m === 'build' ? '' : 'none';
    }

    // ---------- chart ----------
    const card = h('div', { style: { border: '1px solid var(--rule)', borderRadius: '8px', padding: '10px 12px', margin: '8px 0', background: 'var(--card)' } });
    const chart = grid(function (x) { pick(x, true); }, 'Show');
    function exLine(x) {
      return h('li', {}, x[0], h('strong', { style: { textDecoration: 'underline' }, text: x[1] }), x[2], '  /' + x[3] + '/');
    }
    function row(k, v) { return h('tr', {}, h('th', { scope: 'row', text: k }), h('td', { text: v })); }
    function pick(x, say) {
      current = x; chart.select(x);
      card.textContent = '';
      const rows = [];
      if (x.type === 'c') rows.push(row('Voicing', x.voi), row('Place', x.place), row('Manner', x.man), row('Voicing partner', x.partner ? '/' + x.partner + '/' : 'none'));
      else if (x.type === 'v') rows.push(row('Tongue height', x.height), row('Tongue position', x.pos), row('Length', x.len), row('Lips', x.lips));
      else rows.push(row('Kind', 'diphthong (one phoneme)'), row('Glide', 'starts near /' + x.from + '/, moves towards /' + x.to + '/'));
      rows.push(row('Easily confused with', '/' + x.conf + '/. ' + x.why));
      card.append(h('p', { style: { fontSize: '26px', margin: '0' } }, '/' + x.s + '/'),
        h('ul', { style: { margin: '4px 0 8px' } }, exLine(x.ex[0]), exLine(x.ex[1])),
        h('table', {}, h('tbody', {}, rows)));
      if (say) W.say(el, x.s + ' as in ' + x.ex[0].slice(0, 3).join('') + ', ' + describe(x));
    }
    chartBox.append(card, chart.el,
      h('p', { class: 'w-note' }, 'Choose a symbol; arrow keys move round the grid. Underlined letters show the spelling of the sound. There is no audio here: hear the sounds at ',
        h('a', { href: 'https://www.ipachart.com/', target: '_blank', rel: 'noopener', text: 'ipachart.com' }), '.'));

    // ---------- build ----------
    let chosen = [];
    const wordOut = h('p', { style: { fontSize: '24px', margin: '6px 0 2px' } });
    const ansOut = h('p', { style: { fontSize: '22px', margin: '4px 0', minHeight: '30px', overflowWrap: 'anywhere' } });
    const fb = h('p', { 'aria-live': 'polite', style: { minHeight: '22px', margin: '6px 0' } });
    const build = grid(function (x) {
      if (chosen.length < 16) chosen.push(x.s);
      paint(); fb.textContent = '';
      W.say(el, 'Added ' + x.s + '. Your answer: ' + chosen.join(' '));
    }, 'Add');
    function paint() {
      const w = WORDS[wi];
      wordOut.textContent = 'Word ' + (wi + 1) + ' of ' + WORDS.length + ': ' + w.word;
      ansOut.textContent = 'Your answer: /' + chosen.join('') + '/';
    }
    function clearFb() { fb.textContent = ''; }
    function back() { chosen.pop(); paint(); clearFb(); W.say(el, chosen.length ? 'Removed. Your answer: ' + chosen.join(' ') : 'Removed. Your answer is empty.'); }
    function diff(got, want) {
      let i = 0;
      while (i < got.length && i < want.length && got[i] === want[i]) i++;
      return i;
    }
    function check() {
      const w = WORDS[wi];
      if (!chosen.length) { fb.textContent = 'Choose some symbols first, then press Check.'; return; }
      if (w.forms.some(function (f) { return f.join(' ') === chosen.join(' '); })) {
        const alt = w.forms.filter(function (f) { return f.join(' ') !== chosen.join(' '); });
        fb.textContent = '✓ Correct: /' + chosen.join('') + '/.' + (alt.length ? ' Also accepted: /' + alt.map(function (f) { return f.join(''); }).join('/, /') + '/.' : '');
        return;
      }
      // compare with the accepted form that matches furthest
      let want = w.forms[0], best = -1;
      w.forms.forEach(function (f) { const d = diff(chosen, f); if (d > best) { best = d; want = f; } });
      const n = best;
      let msg;
      if (n >= want.length) msg = '✗ Your first ' + want.length + ' sounds are right, but there are too many: ' + w.word + ' has ' + want.length + '.' +
        (chosen[n] === 'g' && want[n - 1] === 'ŋ' ? ' There is no /g/ after /ŋ/ in this word.' : '');
      else if (n >= chosen.length) msg = '✗ Right so far, but ' + w.word + ' has more sounds: ' + want.length + ' in all. Sound ' + (n + 1) + ' is a ' + describe(BY[want[n]]) + '.';
      else {
        const t = BY[want[n]], g = BY[chosen[n]];
        const kind = t.type === 'c' ? 'consonant' : 'vowel';
        msg = '✗ First problem: sound ' + (n + 1) + ', a ' + kind + '. ';
        if (t.type === 'v') msg += 'The vowel in ' + w.word + ' at this point is ' + (t.len.indexOf('long') === 0 ? 'long' : 'short') + ', ' + t.height + ' and ' + t.pos + '. ';
        else msg += 'You need a ' + describe(t) + '. ';
        msg += 'You chose /' + g.s + '/, a ' + describe(g) + '.';
        if (g.s === 'j' && t.s === 'dʒ') msg += ' /j/ is the sound of you, not of jam.';
      }
      fb.textContent = msg;
    }
    function go(step) { wi = (wi + step + WORDS.length) % WORDS.length; chosen = []; paint(); fb.textContent = ''; W.say(el, 'Word ' + (wi + 1) + ': ' + WORDS[wi].word); }
    function reveal() { fb.textContent = 'Answer: /' + WORDS[wi].forms.map(function (f) { return f.join(''); }).join('/ or /') + '/.'; }
    const btn = function (text, fn, sec) { return h('button', { type: 'button', class: 'btn btn-sm' + (sec ? ' btn-sec' : ''), text: text, onclick: fn }); };
    buildBox.append(wordOut, ansOut,
      h('div', { class: 'w-row' }, btn('Check', check), btn('Backspace', back, true), btn('Show answer', reveal, true), btn('Previous word', function () { go(-1); }, true), btn('Next word', function () { go(1); }, true)),
      fb, build.el,
      h('p', { class: 'w-note', text: 'Say the word, then add one symbol for each sound. The Backspace key also removes the last symbol.' }));
    buildBox.addEventListener('keydown', function (e) {
      if (e.key === 'Backspace') { e.preventDefault(); back(); }
    });

    body.append(tabs, chartBox, buildBox);
    pick(current, false); paint(); show(mode);
  });
})();

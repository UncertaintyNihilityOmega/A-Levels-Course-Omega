/* lang-transcript: "Read the transcript". <div class="widget" data-w="lang-transcript" data-set="bath"></div>
   An invented transcript, line by line. Every symbol of the printed key is a button that says what the symbol means
   and what it may be doing in that line. Layer switches hide kinds of symbol. Then "Say what it shows": each prompt
   asks for the line that best supports a claim.

   This file is the engine only. Sets live in window.LangTranscript, one file per set:
   widgets/lang-transcript-<set>.js. A set file needs no other change anywhere:

   (window.LangTranscript = window.LangTranscript || {}).shop = {
     title: 'Playing shop',                              // short heading
     intro: 'Written for this course: …',                // who, ages, where; say it is invented
     lines: [ { who: 'mum', text: '…', notes: { … } } ],
     questions: [ { q: '…', answer: 4, why: '…', hints: { 2: '…' } } ]   // answer: a line number or [numbers]
   };

   Markup inside `text` (words are lower case, no apostrophes, no punctuation):
     (.)  (2)            micropause, timed pause
     //words here//      overlap: mark BOTH lines; the two lines must follow one another
     _word_              stressed word or syllable (one word, or part of a word: _to_day)
     ↗  ↘                rising, falling intonation
     WORD                loud (a whole word of two or more capital letters)
     °words here°        quiet
     /wæbɪt=rabbit/      phonemic form = the plain word shown when "Sounds" is switched off
     [laughs]            paralinguistic feature
     <points at the cat> context
   `notes` says what a symbol may be doing HERE, by kind: pause, overlap, stress, up, down, loud, quiet, sound,
   action, context. Give a string, or an array when a line has that kind more than once (in order).
   Probe a new set with: node kit/zta.js widget lang-transcript 'data-set="shop"' --probe */
(function () {
  'use strict';
  const SETS = window.LangTranscript = window.LangTranscript || {};

  const KINDS = {
    pause: ['Pause', 'The talk stops. (.) is a very short stop (a micropause); a number is the length in seconds.'],
    overlap: ['Overlap', 'Two speakers talk at the same time. // marks where the shared talk starts and ends, in both lines.'],
    stress: ['Stress', 'An underlined word or syllable is said with more force.'],
    up: ['Rising intonation', 'The pitch of the voice goes up, often to ask, to check or to show that more is coming.'],
    down: ['Falling intonation', 'The pitch of the voice goes down, often to sound finished or certain.'],
    loud: ['Increased volume', 'Words in capital letters are said more loudly.'],
    quiet: ['Decreased volume', 'Words between small circles are said more quietly.'],
    sound: ['Phonemic representation', 'The sounds are written in phonetic symbols between slashes, exactly as they were said.'],
    action: ['Paralinguistic feature', 'Something done with voice or body that is not a word, such as laughing or nodding.'],
    context: ['Contextual information', 'What the person who wrote the transcript adds about the situation.']
  };
  const LAYERS = [
    ['pauses', 'Pauses', ['pause']],
    ['overlap', 'Overlap', ['overlap']],
    ['pitch', 'Stress and pitch', ['stress', 'up', 'down', 'loud', 'quiet']],
    ['sounds', 'Sounds', ['sound']],
    ['actions', 'Actions', ['action', 'context']]
  ];
  const TOKEN = /(\(\.\)|\(\d+(?:\.\d+)?\)|\/\/|_[^_\s]+_|↗|↘|°|\/[^\/\s=]+=[^\/=]+\/|\[[^\]]*\]|<[^>]*>|\s+)/;

  function parse(text) {
    let over = false, quiet = false, gap = false;
    const out = [];
    String(text).split(TOKEN).forEach(function (p) {
      if (!p) return;
      if (!/\S/.test(p)) { gap = true; return; }
      let m;
      if (/^\((\.|\d+(\.\d+)?)\)$/.test(p)) out.push({ kind: 'pause', text: p });
      else if (p === '//') { out.push({ kind: 'overlap', text: '//', open: !over }); over = !over; }
      else if (p === '°') { out.push({ kind: 'quiet', text: '°', open: !quiet }); quiet = !quiet; }
      else if (p === '↗') out.push({ kind: 'up', text: p });
      else if (p === '↘') out.push({ kind: 'down', text: p });
      else if (/^_[^_\s]+_$/.test(p)) out.push({ kind: 'stress', text: p.slice(1, -1) });
      else if ((m = /^\/([^\/\s=]+)=([^\/=]+)\/$/.exec(p))) out.push({ kind: 'sound', text: '/' + m[1] + '/', ipa: m[1], plain: m[2] });
      else if (p[0] === '[' && p.slice(-1) === ']') out.push({ kind: 'action', text: p });
      else if (p[0] === '<' && p.slice(-1) === '>') out.push({ kind: 'context', text: p });
      else if (/^[A-Z]{2,}$/.test(p)) out.push({ kind: 'loud', text: p });
      else out.push({ kind: 'word', text: p });
      out[out.length - 1].gap = gap;   // was there a space before it in the set?
      gap = false;
    });
    return out;
  }
  function good(set) {
    return set && Array.isArray(set.lines) && set.lines.length > 0 && set.lines.every(function (l) {
      return l && typeof l.who === 'string' && typeof l.text === 'string';
    });
  }
  function goodQ(q, n) {
    if (!q || typeof q.q !== 'string') return false;
    const a = [].concat(q.answer);
    return a.length > 0 && a.every(function (x) { return Number.isInteger(x) && x >= 1 && x <= n; });
  }
  function noteFor(line, kind, i) {
    const v = line.notes && line.notes[kind];
    if (Array.isArray(v)) return v[i] || v[v.length - 1] || '';
    return v || '';
  }

  W.register('lang-transcript', function (el, opts) {
    const h = W.h, name = opts.set || 'bath';
    const set = Object.prototype.hasOwnProperty.call(SETS, name) ? SETS[name] : null;
    const frame = W.frame(el, 'Read the transcript', set && set.title ? set.title : 'Press a symbol to see what it shows');
    const body = frame.body;
    if (!good(set)) {
      body.append(h('p', { class: 'w-err', text: 'There is no usable transcript called "' + name + '".' }));
      return;
    }
    const on = { pauses: true, overlap: true, pitch: true, sounds: true, actions: true };
    const lines = set.lines.map(function (l) { return { src: l, tokens: parse(l.text) }; });
    const layerOf = {};
    LAYERS.forEach(function (l) { l[2].forEach(function (k) { layerOf[k] = l[0]; }); });
    let openKey = null, lastWidth = -1;

    if (set.intro) body.append(h('p', { style: { margin: '0 0 8px' }, text: set.intro }));
    // only the layers that this transcript has: a switch for an absent layer would do nothing
    const toggles = LAYERS.filter(function (l) {
      return lines.some(function (x) { return x.tokens.some(function (tk) { return l[2].indexOf(tk.kind) >= 0; }); });
    }).map(function (l) {
      const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': 'true', text: '✓ ' + l[1] });
      b.addEventListener('click', function () {
        on[l[0]] = !on[l[0]];
        b.setAttribute('aria-pressed', String(on[l[0]]));
        b.textContent = (on[l[0]] ? '✓ ' : '✕ ') + l[1];
        draw();
        W.say(el, l[1] + (on[l[0]] ? ' shown.' : ' hidden.'));
      });
      return b;
    });
    body.append(h('div', { class: 'w-row', role: 'group', 'aria-label': 'Layers to show' }, h('span', { class: 'w-lab', text: 'Layers' }), toggles));

    const list = h('ol', { class: 'lt-list', 'aria-label': 'Transcript', style: { listStyle: 'none', margin: '10px 0', padding: '0' } });
    const panel = h('div', { class: 'lt-panel', id: W.uid('lt'), style: { gridColumn: '1 / -1', border: '1px solid var(--rule)', borderLeft: '4px solid var(--sc)', borderRadius: '6px', padding: '8px 10px', margin: '6px 0', background: 'var(--card)' } });
    body.append(list, h('p', { class: 'w-note', text: 'Press any symbol, marked word or note in brackets. Press it again to close the explanation.' }));

    function spoken(line) {
      const words = [];
      line.tokens.forEach(function (tk) {
        const shown = tk.kind === 'word' || on[layerOf[tk.kind]];
        if (!shown) {
          if (tk.kind === 'sound') words.push(tk.plain);
          else if (tk.kind === 'stress') words.push(tk.text);
          else if (tk.kind === 'loud') words.push(tk.text.toLowerCase());
          return;
        }
        if (tk.kind === 'word') words.push(tk.text);
        else if (tk.kind === 'pause') words.push(tk.text === '(.)' ? '(short pause),' : '(pause of ' + tk.text.slice(1, -1) + (tk.text === '(1)' ? ' second),' : ' seconds),'));
        else if (tk.kind === 'overlap') words.push(tk.open ? '(overlap starts)' : '(overlap ends)');
        else if (tk.kind === 'quiet') words.push(tk.open ? '(quietly:' : ')');
        else if (tk.kind === 'up') words.push('(voice rises)');
        else if (tk.kind === 'down') words.push('(voice falls)');
        else if (tk.kind === 'stress') words.push(tk.text + ' (stressed)');
        else if (tk.kind === 'loud') words.push(tk.text.toLowerCase() + ' (loud)');
        else if (tk.kind === 'sound') words.push(tk.plain + ', said as ' + tk.text + ',');
        else words.push('(' + tk.text.slice(1, -1) + ')');
      });
      return words.join(' ').replace(/ \)/g, ')').replace(/,$/, '') || '(no words)';
    }
    function buttonName(tk) {
      if (tk.kind === 'pause') return tk.text === '(.)' ? 'micropause' : 'pause of ' + tk.text.slice(1, -1) + (tk.text === '(1)' ? ' second' : ' seconds');
      if (tk.kind === 'overlap') return tk.open ? 'start of overlap' : 'end of overlap';
      if (tk.kind === 'quiet') return tk.open ? 'start of quiet speech' : 'end of quiet speech';
      if (tk.kind === 'stress') return 'stressed: ' + tk.text;
      if (tk.kind === 'loud') return 'loud: ' + tk.text.toLowerCase();
      if (tk.kind === 'sound') return 'sounds of the word ' + tk.plain;
      if (tk.kind === 'up') return 'rising intonation';
      if (tk.kind === 'down') return 'falling intonation';
      return KINDS[tk.kind][0].toLowerCase() + ': ' + tk.text.slice(1, -1);
    }
    function symbol(tk, num, key, line, index) {
      const italic = tk.kind === 'action' || tk.kind === 'context';
      const b = h('button', {
        type: 'button', class: 'lt-sym', 'data-kind': tk.kind, 'data-key': key,
        'aria-label': 'Line ' + num + ', ' + buttonName(tk) + '. Explain',
        'aria-expanded': String(openKey === key),
        style: {
          font: 'inherit', color: 'var(--sc)', background: openKey === key ? 'var(--card)' : 'transparent', border: '1px solid var(--rule)',
          borderRadius: '5px', padding: '0 4px', margin: '1px 0', cursor: 'pointer', minWidth: '24px', minHeight: '24px', lineHeight: '1.4',
          fontStyle: italic ? 'italic' : 'normal', textDecoration: tk.kind === 'stress' ? 'underline' : 'none',
          textUnderlineOffset: '3px', whiteSpace: italic ? 'normal' : 'nowrap', textAlign: 'left',
          outline: openKey === key ? '2px solid var(--sc)' : ''
        },
        text: tk.text
      });
      b.addEventListener('click', function () {
        openKey = openKey === key ? null : key;
        draw();
        const again = list.querySelector('[data-key="' + key + '"]');
        if (again) again.focus();
        if (openKey) W.say(el, panel.textContent);
      });
      if (openKey === key) {
        b.setAttribute('aria-controls', panel.id);
        panel.replaceChildren(
          h('p', { style: { margin: '0 0 4px' } }, h('strong', { text: 'Line ' + num + ', ' + KINDS[tk.kind][0].toLowerCase() + ': ' + (tk.kind === 'stress' ? tk.text : tk.kind === 'quiet' ? '°…°' : tk.text) })),
          h('p', { style: { margin: '0 0 4px' }, text: KINDS[tk.kind][1] }),
          h('p', { style: { margin: '0' } }, h('strong', { text: 'Here: ' }), noteFor(line, tk.kind, index) || 'Read the lines around it before you decide what it shows.'));
      }
      return b;
    }

    function draw() {
      list.replaceChildren();
      lines.forEach(function (line, i) {
        const num = i + 1, seen = {};
        let open = false;
        const words = h('div', { class: 'lt-words', style: { minWidth: '0', lineHeight: '2' } });
        let prev = null, gap = false;
        line.tokens.forEach(function (tk, j) {
          gap = gap || tk.gap;
          // one note per feature: the closing // or ° shares the note of the opening one
          let index = 0;
          if (tk.kind !== 'word') {
            const closing = (tk.kind === 'overlap' || tk.kind === 'quiet') && !tk.open;
            if (!closing) seen[tk.kind] = (seen[tk.kind] || 0) + 1;
            index = (seen[tk.kind] || 1) - 1;
          }
          const shown = tk.kind === 'word' || on[layerOf[tk.kind]];
          let node = null;
          if (tk.kind === 'word') node = h('span', { 'aria-hidden': 'true', text: tk.text });
          else if (shown) node = symbol(tk, num, num + '-' + j, line.src, index);
          else if (tk.kind === 'sound') node = h('span', { 'aria-hidden': 'true', text: tk.plain });
          else if (tk.kind === 'stress') node = h('span', { 'aria-hidden': 'true', text: tk.text });
          else if (tk.kind === 'loud') node = h('span', { 'aria-hidden': 'true', text: tk.text.toLowerCase() });
          if (!node) return;
          if (prev && gap) words.append(' ');
          gap = false;
          if (tk.kind === 'overlap' && tk.open && !open) {
            open = true;
            words.append(h('span', { class: 'lt-both', 'aria-hidden': 'true', style: { display: 'none', fontSize: '0.78em', color: 'var(--ink-2)', border: '1px dashed var(--rule)', borderRadius: '4px', padding: '0 4px', marginRight: '4px', whiteSpace: 'nowrap' }, text: 'both speak' }));
          }
          words.append(node);
          prev = tk;
        });
        if (!prev) words.append(h('span', { 'aria-hidden': 'true', style: { color: 'var(--ink-2)' }, text: '(no words)' }));
        const li = h('li', { class: 'lt-line', 'data-line': String(num), style: { display: 'grid', gridTemplateColumns: '1.8em 3.4em minmax(0, 1fr)', columnGap: '6px', alignItems: 'baseline', padding: '2px 0', borderBottom: '1px solid var(--rule)' } },
          h('span', { class: 'sr-only', text: 'Line ' + num + ', ' + line.src.who + ': ' + spoken(line) }),
          h('span', { 'aria-hidden': 'true', style: { color: 'var(--ink-2)', textAlign: 'right' }, text: String(num) }),
          h('span', { 'aria-hidden': 'true', style: { fontWeight: '600', overflowWrap: 'anywhere' }, text: line.src.who }),
          words);
        if (openKey && openKey.split('-')[0] === String(num) && words.querySelector('[data-key="' + openKey + '"]')) li.append(panel);
        list.append(li);
      });
      if (openKey && !list.querySelector('[data-key="' + openKey + '"]')) openKey = null;
      mark();
      align();
    }

    // Wide screens: start the two overlapping stretches at the same place. Narrow screens: say "both speak".
    function align() {
      const width = list.clientWidth;
      const rows = Array.prototype.slice.call(list.querySelectorAll('.lt-words'));
      rows.forEach(function (r) { r.style.paddingLeft = '0'; });
      const narrow = width > 0 && width < 540;
      list.querySelectorAll('.lt-both').forEach(function (x) { x.style.display = narrow && on.overlap ? 'inline' : 'none'; });
      if (!on.overlap || width <= 0 || narrow) return;
      for (let i = 0; i + 1 < rows.length; i++) {
        const a = rows[i].querySelector('[data-kind="overlap"]'), b = rows[i + 1].querySelector('[data-kind="overlap"]');
        if (!a || !b) continue;
        const gap = (a.getBoundingClientRect().left - rows[i].getBoundingClientRect().left) - (b.getBoundingClientRect().left - rows[i + 1].getBoundingClientRect().left);
        const row = gap > 0 ? rows[i + 1] : rows[i];
        const before = row.offsetHeight;
        row.style.paddingLeft = Math.round(Math.abs(gap)) + 'px';
        // if lining up would push words onto another line, put the second speaker as far right as fits
        let pad = Math.round(Math.abs(gap));
        while (pad > 0 && row.offsetHeight > before) { pad = Math.max(0, pad - 24); row.style.paddingLeft = pad + 'px'; }
        i++;
      }
    }
    if (window.ResizeObserver) {
      new ResizeObserver(function () {
        const width = list.clientWidth;
        if (width !== lastWidth) { lastWidth = width; align(); }
      }).observe(list);
    }

    /* ---- Say what it shows ---- */
    const questions = (Array.isArray(set.questions) ? set.questions : []).filter(function (q) { return goodQ(q, lines.length); });
    let at = 0, first = 0, tried = false, solved = false, picked = 0;
    function mark() {
      list.querySelectorAll('.lt-line').forEach(function (li) {
        const is = Number(li.getAttribute('data-line')) === picked;
        li.style.boxShadow = is ? 'inset 4px 0 0 ' + (solved ? 'var(--ok)' : 'var(--red)') : '';
      });
    }
    if (questions.length) {
      const head = h('p', { class: 'w-lab', tabindex: '-1', style: { margin: '0' } });
      const ask = h('p', { style: { margin: '4px 0 8px', fontWeight: '600' } });
      const choices = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Choose a line of the transcript' });
      const out = h('p', { 'aria-live': 'polite', style: { margin: '8px 0', minHeight: '1.5em' } });
      const next = h('button', { type: 'button', class: 'btn', style: { display: 'none' }, text: 'Next question' });
      const buttons = lines.map(function (line, i) {
        const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm lt-pick', 'aria-pressed': 'false', 'aria-label': 'Choose line ' + (i + 1), style: { minWidth: '40px' }, text: String(i + 1) });
        b.addEventListener('click', function () { choose(i + 1); });
        return b;
      });
      choices.append.apply(choices, buttons);
      body.append(h('div', { style: { marginTop: '14px', borderTop: '2px solid var(--rule)', paddingTop: '10px' } },
        h('h4', { style: { margin: '0 0 6px' }, text: 'Say what it shows' }), head, ask, choices, out, next));

      function show(focus) {
        tried = false; solved = false; picked = 0;
        head.textContent = 'Question ' + (at + 1) + ' of ' + questions.length;
        ask.textContent = questions[at].q;
        out.textContent = '';
        next.style.display = 'none';
        buttons.forEach(function (b, i) { b.setAttribute('aria-pressed', 'false'); b.textContent = String(i + 1); });
        mark();
        if (focus) head.focus();
      }
      function choose(n) {
        const q = questions[at], right = [].concat(q.answer).indexOf(n) !== -1;
        picked = n;
        if (right && !solved) { solved = true; if (!tried) first++; }
        else if (!right && !solved) tried = true;
        buttons.forEach(function (b, i) {
          b.setAttribute('aria-pressed', String(i + 1 === n));
          b.textContent = String(i + 1) + (i + 1 === n ? (right ? ' ✓' : ' ✕') : '');
        });
        if (right) {
          out.textContent = '✓ Yes, line ' + n + '. ' + (q.why || '');
          const last = at === questions.length - 1;
          next.textContent = last ? 'Start again' : 'Next question';
          next.style.display = '';
          if (last) out.textContent += ' You found ' + first + ' of ' + questions.length + ' at the first try.';
        } else {
          const hint = q.hints && q.hints[n];
          out.textContent = '✕ Not line ' + n + '. ' + (hint || 'Read that line again: does it show exactly what the question asks for?') + (solved ? '' : ' Try another line.');
        }
        mark();
      }
      next.addEventListener('click', function () {
        if (at === questions.length - 1) { at = 0; first = 0; }
        else at++;
        show(true);
      });
      show(false);
    }
    draw();
  });
})();

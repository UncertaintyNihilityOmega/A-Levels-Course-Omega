/* lit-scan: scansion trainer. Sets live in window.LitScan; another file adds a set with
     (window.LitScan = window.LitScan || {}).name = { title: '…', lines: [ … ] };
   A line: { syllables: 're-mem-ber me when I am gone a-way'  (spaces between words, hyphens between syllables),
             stress: 'x/x/x/x/x/'  (x light, / stressed, one mark per syllable),
             name: 'iambic pentameter', where: 'Rossetti, "Remember", line 1', note: 'one sentence',
             alt: ['…'] (other accepted patterns, optional),
             feet: [2,2,2,2,2] (syllables per foot, optional: without it, threes for anapaestic and dactylic names, else twos) }
   A set file may load before this one, so nothing here overwrites window.LitScan. */
(function () {
  'use strict';
  var S = window.LitScan = window.LitScan || {};

  S.first = { title: 'Six lines, six metres', lines: [
    { syllables: 'When I do count the clock that tells the time', stress: 'x/x/x/x/x/', alt: ['xxx/x/x/x/'],
      name: 'iambic pentameter', where: 'Shakespeare, Sonnet 12, line 1',
      note: 'Five even iambs: the line ticks like the clock it describes.' },
    { syllables: 'Of cloud-less climes and star-ry skies', stress: 'x/x/x/x/',
      name: 'iambic tetrameter', where: 'Byron, "She Walks in Beauty", line 2',
      note: 'Four even beats, as in a song: the speaker is calm and admiring.' },
    { syllables: 'I laughed a wood-en laugh', stress: 'x/x/x/',
      name: 'iambic trimeter', where: 'Dickinson, "I Years had been from Home"',
      note: 'A short line with three hard beats: the laugh itself sounds stiff.' },
    { syllables: 'And his co-horts were gleam-ing in pur-ple and gold', stress: 'xx/xx/xx/xx/', alt: ['xx//x/xx/xx/'],
      feet: [3, 3, 3, 3], name: 'anapaestic tetrameter', where: 'Byron, "The Destruction of Semnacherib", line 2',
      note: 'Two light syllables run into each strong one, so the army seems to pour forward.' },
    { syllables: 'Can-non to right of them', stress: '/xx/xx', feet: [3, 3],
      name: 'dactylic dimeter', where: 'Tennyson, "The Charge of the Light Brigade"',
      note: 'The beat falls first and tumbles away, twice: hooves, and guns on one side.' },
    { syllables: 'Dou-ble, dou-ble, toil and trou-ble', stress: '/x/x/x/x',
      name: 'trochaic tetrameter', where: 'Macbeth, Act 4, Scene 1',
      note: 'Each foot starts on the beat, which sets the witches\' chant apart from ordinary speech.' }
  ] };

  S.breaks = { title: 'Five lines that break the pattern', lines: [
    { syllables: 'And see the brave day sunk in hid-eous night', stress: 'x/x///x/x/', alt: ['x/x/x/x/x/'],
      name: 'iambic pentameter with a spondee', where: 'Sonnet 12, line 2 (hideous said in two beats)',
      note: 'Three heavy words together (brave day sunk) slow the voice as the day goes down.' },
    { syllables: 'Nor Mars his sword nor war\'s quick fire shall burn', stress: 'x/x/x///x/', alt: ['x/x/x/x/x/'],
      name: 'iambic pentameter with a spondee', where: 'Sonnet 55, line 7 (fire said as one syllable)',
      note: 'Quick and fire collide, so the line flares up at the very thing it says will fail.' },
    { syllables: 'Let me not to the mar-riage of true minds', stress: '/x/xx/xx//',
      alt: ['xx/xx/xx//', 'x/xxx/xx//', 'x/x/x/x/x/'],
      name: 'iambic pentameter, heavily varied', where: 'Sonnet 116, line 1 (good readers differ here)',
      note: 'The sentence fights the metre, so the speaker sounds as if he is breaking into an argument.' },
    { syllables: 'Ad-mit im-ped-i-ments. Love is not love', stress: 'x/x/xx/xx/',
      alt: ['x/x/x//xx/', 'x/x/xx/x//', 'x/x/x//x//', 'x/x/x///x/', 'x/x/xx//x/'],
      name: 'iambic pentameter with a trochee after the pause', where: 'Sonnet 116, line 2',
      note: 'After the full stop the new sentence starts on a stress, so Love arrives with weight.' },
    { syllables: 'And there lay the ri-der dis-tort-ed and pale', stress: 'x/xx/xx/xx/', alt: ['x//x/xx/xx/'],
      feet: [2, 3, 3, 3], name: 'anapaestic tetrameter with an iamb first', where: 'Byron, "The Destruction of Semnacherib"',
      note: 'The first foot is a syllable short: the line starts late, as if stopped by the sight.' }
  ] };

  function parse(line) {
    var src = line && (line.syllables || line.words);
    if (Array.isArray(src)) src = src.join(' ');
    if (typeof src !== 'string' || typeof line.stress !== 'string') return null;
    var words = src.trim().split(/\s+/).map(function (w) { return w.split('-').filter(Boolean); });
    var flat = [].concat.apply([], words);
    var ok = function (p) { return typeof p === 'string' && p.length === flat.length && /^[x\/]+$/.test(p); };
    if (!flat.length || !ok(line.stress)) return null;
    var feet = line.feet;
    var sum = Array.isArray(feet) ? feet.reduce(function (a, b) { return a + b; }, 0) : 0;
    if (sum !== flat.length) {
      var size = /anapaest|dactyl/i.test(line.name || '') ? 3 : 2;
      feet = [];
      for (var left = flat.length; left > 0; left -= size) feet.push(Math.min(size, left));
    }
    var ends = [], at = 0;
    feet.forEach(function (f) { at += f; ends.push(at - 1); });
    return { words: words, flat: flat, stress: line.stress, accepted: [line.stress].concat((line.alt || []).filter(ok)),
      ends: ends, name: line.name || '', where: line.where || '', note: line.note || '' };
  }

  W.register('lit-scan', function (el, opts) {
    var h = W.h, key = opts.set || 'first';
    var set = Object.prototype.hasOwnProperty.call(S, key) ? S[key] : null;
    var lines = set && Array.isArray(set.lines) ? set.lines.map(parse).filter(Boolean) : [];
    var frame = W.frame(el, 'Scansion trainer', lines.length ? (set.title || '') : 'No lines to show');
    var body = frame.body;
    if (!lines.length) {
      body.appendChild(h('p', { class: 'w-err', text: 'There is no set of lines called "' + key + '".' }));
      return;
    }
    var at = 0;
    var state = lines.map(function (l) { return { marks: l.flat.map(function () { return 'x'; }), judged: null, shown: false, hint: -1 }; });

    var head = h('p', { class: 'w-lab', style: { margin: '0 0 4px' } });
    var row = h('div', { role: 'group', style: { display: 'flex', flexWrap: 'wrap', gap: '10px 12px', alignItems: 'flex-start', margin: '8px 0' } });
    var msg = h('div', { 'aria-live': 'polite', style: { margin: '8px 0' } });
    var buttons = [];

    function button(text, fn, main) {
      return h('button', { type: 'button', class: main ? 'btn btn-sm' : 'btn btn-sec btn-sm', text: text, onclick: fn });
    }

    function paint(i) {
      var l = lines[at], s = state[at], b = buttons[i], on = s.marks[i] === '/';
      var right = s.judged ? s.judged[i] === s.marks[i] : null;
      b.el.style.borderColor = on ? 'var(--sc)' : 'var(--rule)';
      b.el.style.borderStyle = on ? 'solid' : 'dashed';
      b.top.textContent = on ? '/' : 'x';
      b.text.style.fontWeight = on ? '700' : '400';
      b.sign.textContent = right === null ? (s.hint === i ? 'hint' : '\u00a0') : right ? '✓' : '✗';
      b.sign.style.color = right === null ? 'var(--ink-2)' : right ? 'var(--ok)' : 'var(--red)';
      b.el.setAttribute('aria-label', l.flat[i].replace(/[.,;:!?]+$/, '') + (on ? ', stressed' : ', light') +
        (right === null ? '' : right ? ', right' : ', wrong'));
    }

    function toggle(i) {
      var s = state[at];
      s.marks[i] = s.marks[i] === '/' ? 'x' : '/';
      if (s.judged || s.shown) { s.judged = null; s.shown = false; msg.textContent = ''; bars(false); }
      buttons.forEach(function (_, k) { paint(k); });
      W.say(el, buttons[i].el.getAttribute('aria-label'));
    }

    function bars(on) {
      buttons.forEach(function (b) { if (b.bar) b.bar.style.display = on ? 'inline' : 'none'; });
    }

    function draw() {
      var l = lines[at];
      head.textContent = 'Line ' + (at + 1) + ' of ' + lines.length + (l.where ? ' · ' + l.where : '');
      row.textContent = '';
      row.setAttribute('aria-label', 'Syllables of line ' + (at + 1) + ': press one to change it');
      buttons = [];
      var i = 0;
      l.words.forEach(function (word) {
        var box = h('span', { style: { display: 'inline-flex', gap: '2px', alignItems: 'stretch', whiteSpace: 'nowrap' } });
        word.forEach(function (syl) {
          var k = i++;
          var top = h('span', { 'aria-hidden': 'true', style: { display: 'block', fontFamily: 'monospace', color: 'var(--ink-2)' } });
          var text = h('span', { style: { display: 'block', fontSize: '1.05em' }, text: syl });
          var sign = h('span', { 'aria-hidden': 'true', style: { display: 'block', fontSize: '.8em', minHeight: '1.3em' } });
          var btn = h('button', { type: 'button', onclick: function () { toggle(k); },
            style: { minWidth: '34px', padding: '4px 7px', border: '2px dashed var(--rule)', borderRadius: '8px',
              background: 'var(--card)', color: 'var(--ink)', font: 'inherit', cursor: 'pointer', textAlign: 'center' } }, top, text, sign);
          box.appendChild(btn);
          var bar = null;
          if (l.ends.indexOf(k) >= 0 && k < l.flat.length - 1) {
            bar = h('span', { 'aria-hidden': 'true', text: '|', style: { alignSelf: 'center', padding: '0 3px', fontSize: '1.6em', color: 'var(--sc)', display: 'none' } });
            box.appendChild(bar);
          }
          buttons[k] = { el: btn, top: top, text: text, sign: sign, bar: bar };
        });
        row.appendChild(box);
      });
      buttons.forEach(function (_, k) { paint(k); });
      msg.textContent = '';
      if (state[at].judged || state[at].shown) report();
    }

    function feetText(l) {
      var out = '', i = 0;
      l.words.forEach(function (word) {
        word.forEach(function (syl, k) {
          var end = l.ends.indexOf(i) >= 0 && i < l.flat.length - 1, inside = k < word.length - 1;
          out += (l.stress[i] === '/' ? syl.toUpperCase() : syl) + (end ? (inside ? '|' : ' |') : (inside ? '-' : ''));
          i++;
        });
        out += ' ';
      });
      return out.trim();
    }

    function report() {
      var l = lines[at], s = state[at];
      msg.textContent = '';
      bars(true);
      var verdict;
      if (s.shown) verdict = 'This is one good reading.' + (l.accepted.length > 1 ? ' Check also accepts others.' : '');
      else {
        var wrong = s.marks.filter(function (m, k) { return m !== s.judged[k]; }).length;
        verdict = wrong === 0 ? (s.judged === l.stress ? '✓ Right: every syllable.' : '✓ Right: that is another accepted reading.')
          : '✗ Not yet: ' + wrong + ' of ' + l.flat.length + (wrong === 1 ? ' syllables differs.' : ' syllables differ.') + ' Change the marked ones and check again.';
      }
      msg.appendChild(h('p', { style: { margin: '0 0 6px', fontWeight: '700' }, text: verdict }));
      msg.appendChild(h('p', { style: { margin: '0 0 4px' }, text: 'Metre: ' + l.name + '. Feet (capitals are stressed): ' + feetText(l) }));
      msg.appendChild(h('p', { style: { margin: '0' }, text: l.note }));
    }

    function check() {
      var l = lines[at], s = state[at], best = null, fewest = Infinity;
      l.accepted.forEach(function (p) {
        var d = s.marks.filter(function (m, k) { return m !== p[k]; }).length;
        if (d < fewest) { fewest = d; best = p; }
      });
      s.judged = best; s.shown = false; s.hint = -1;
      buttons.forEach(function (_, k) { paint(k); });
      report();
    }

    function hint() {
      var l = lines[at], s = state[at], found = -1;
      for (var k = 0; k < l.flat.length && found < 0; k++) {
        if (s.marks[k] !== '/' && l.accepted.every(function (p) { return p[k] === '/'; })) found = k;
      }
      s.judged = null; s.shown = false; s.hint = found;
      if (found >= 0) s.marks[found] = '/';
      bars(false);
      buttons.forEach(function (_, k) { paint(k); });
      msg.textContent = found >= 0
        ? 'Hint: "' + l.flat[found].replace(/[.,;:!?]+$/, '') + '" (syllable ' + (found + 1) + ') is surely stressed. It is marked for you.'
        : 'You already have every stress that all readings share.';
    }

    function show() {
      var s = state[at];
      s.marks = lines[at].stress.split(''); s.judged = null; s.shown = true; s.hint = -1;
      buttons.forEach(function (_, k) { paint(k); });
      report();
    }

    function go(step) { at = (at + step + lines.length) % lines.length; draw(); W.say(el, head.textContent); }

    body.appendChild(head);
    body.appendChild(row);
    body.appendChild(h('div', { class: 'w-row' }, button('Check', check, true), button('Hint', hint), button('Show the pattern', show)));
    body.appendChild(msg);
    body.appendChild(h('div', { class: 'w-row' }, button('← Back', function () { go(-1); }), button('Next →', function () { go(1); })));
    body.appendChild(h('p', { class: 'w-note', text: 'Every syllable starts light (x, dashed edge). Say the line aloud, press the strong ones to mark them / , then check.' }));
    draw();
  });
})();

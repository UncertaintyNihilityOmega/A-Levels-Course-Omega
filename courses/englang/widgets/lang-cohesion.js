/* lang-cohesion: see the cohesive ties in a paragraph, then cut them.
   <div class="widget" data-w="lang-cohesion" data-set="column|recipe|report"></div>
   Authored data, no parsing. A paragraph is a list of plain strings and tagged items:
   R reference (b = the full noun that replaces it), C conjunction (pre+word+post replaced by b), Rp repeated word,
   S synonym or field word, E ellipsis (nothing on the page; full = the words left out). */
(function () {
  'use strict';
  const R = function (t, ch, b) { return { k: 'R', t: t, ch: ch, b: b }; };
  const C = function (pre, t, post, b, ch) { return { k: 'C', pre: pre, t: t, post: post, b: b, ch: ch }; };
  const P = function (t, ch, b) { return { k: 'Rp', t: t, ch: ch, b: b === undefined ? t : b }; };
  const S = function (t, ch, b) { return { k: 'S', t: t, ch: ch, b: b === undefined ? t : b }; };
  const E = function (full, b, ch) { return { k: 'E', t: '', full: full, b: b, ch: ch }; };
  /* G: punctuation that changes when a tie is cut (not a tie, so never marked or counted) */
  const G = function (t, b) { return { k: 'G', t: t, b: b }; };

  const TYPES = [
    { k: 'R', name: 'Reference', tag: 'R', line: 'underline solid' },
    { k: 'C', name: 'Conjunction', tag: 'C', line: 'underline double' },
    { k: 'Rp', name: 'Repeated words', tag: 'W', line: 'underline dotted' },
    { k: 'S', name: 'Synonyms and field', tag: 'S', line: 'underline wavy' },
    { k: 'E', name: 'Ellipsis', tag: 'E', line: '' }
  ];

  const SETS = {
    column: {
      title: 'From the column about the chalk line',
      text: [
        'The ', S('rules', 'rules'), ' are ', R('hers', 'Noor (named earlier in the column)', 'Noor\'s'), ' too. No phone after nine', E('is allowed', ' is allowed', 'after “No phone after nine”'),
        '. No ', S('singing', 'sound'), E('is allowed', ' is allowed', 'after “No singing”'), '. No “breathing like that”. (I have asked what “like that” is. ',
        R('She', 'Noor (named earlier in the column)', 'Noor'), ' demonstrated', C(', ', 'and', ' ', '. ', 'adds'), R('it', 'the demonstration', 'The demonstration'), ' was extraordinary.) The ',
        P('window', 'window'), ' opens exactly two fingers. ', C('', 'If', ' ', '', 'condition'), 'I cross the ', S('line', 'rules'), ' to shut ', R('it', 'the window', 'the window'),
        G(', the ', '. The '), P('alarm', 'alarm'), ' goes', C(', ', 'and', ' the ', '. The ', 'adds'), P('alarm', 'alarm'), ' is Noor. Last week ', R('she', 'Noor (named earlier in the column)', 'Noor'),
        ' was at a sleepover. I had the whole ', S('room', 'the room'), ': the ', P('window', 'window'), ', the ', S('silence', 'sound'), ', all the fingers I wanted. I opened the ',
        P('window', 'window'), ' as far as ', R('it', 'the window', 'the window'), ' went. I ', S('sang', 'sound'), '. I put my socks on ', R('her', 'Noor (named earlier in the column)', 'Noor\'s'), ' ', S('side', 'the room'),
        '. Around midnight I caught myself saying goodnight to a jar of teeth', C(', ', 'and', ' ', '. ', 'adds'), 'I closed the ', P('window', 'window'), ' to two', E('fingers', ' fingers', 'after “to two”'), '.'
      ]
    },
    recipe: {
      title: 'The dal recipe',
      text: [
        'Rinse the ', P('lentils', 'lentils'), ' until the ', P('water', 'water'), ' runs clear. Put ', R('them', 'the lentils', 'the lentils'), ' in a pan with 900 ml of ', P('water', 'water'),
        ' and the turmeric', C(', ', 'and', ' ', '. ', 'adds'), S('simmer', 'cooking verbs', 'Simmer'), E('the lentils', ' the lentils', 'after “simmer”'), ' for 20 minutes. ',
        C('', 'Meanwhile', ', ', '', 'at the same time'), S('chop', 'cooking verbs', 'Chop'), ' the onion, garlic and ginger. ', S('Fry', 'cooking verbs'), ' ', R('them', 'the onion, garlic and ginger', 'the onion, garlic and ginger'),
        ' gently in oil until soft. Add the cumin', C(' ', 'and', ' ', '. ', 'adds'), S('cook', 'cooking verbs', 'Cook'), E('the cumin', ' the cumin', 'after “cook”'), ' for one minute. ',
        S('Tip in', 'cooking verbs'), ' the tomatoes', C(' ', 'and', ' ', '. ', 'adds'), P('simmer', 'simmer', 'Simmer'), E('the tomatoes', ' the tomatoes', 'after the second “simmer”'), ' until thick. ',
        S('Stir', 'cooking verbs'), ' ', R('this mixture', 'the onion, spices and tomatoes', 'the onion, garlic, ginger, cumin and tomatoes'), ' into the ', P('lentils', 'lentils'),
        C(', ', 'then', ' add', '. Add', 'next in time'), ' the spinach. ', S('Season', 'cooking verbs'), E('the dal', ' the dal', 'after “Season”'), ' with salt and lemon juice. ',
        S('Serve', 'cooking verbs'), E('the dal', ' the dal', 'after “Serve”'), ' with rice or flatbread. Tip: the ', S('dal', 'the dish'), ' thickens as ', R('it', 'the dal', 'the dal'), ' stands. Loosen ',
        R('it', 'the dal', 'the dal'), ' with a splash of hot ', P('water', 'water'), ' before you reheat ', R('it', 'the dal', 'the dal'), '.'
      ]
    },
    report: {
      title: 'A short report on water fountains',
      text: [
        'The school\'s water ', S('fountains', 'the fountains'), ' were ', P('tested', 'test'), ' last month. Two of ', R('them', 'the fountains', 'the fountains'), ' ', P('failed', 'fail'), ' the ', P('test', 'test'),
        C(', ', 'and', ' ', '. ', 'adds'), R('they', 'the two that failed', 'The two failed fountains'), ' have been switched off. The other four', E('fountains', ' fountains', 'after “the other four”'),
        ' passed. The ', P('failed', 'fail'), ' ', S('units', 'the fountains', 'fountains'), ' are old: ', R('both', 'the two that failed', 'the two failed fountains'), ' were installed before the science block was built. Repairing ',
        R('them', 'the two that failed', 'the two failed fountains'), ' would ', S('cost', 'money'), ' more than replacing ', R('them', 'the two that failed', 'the two failed fountains'), C(', ', 'so', ' the ', '. The ', 'result'),
        'committee recommends new ', S('fountains', 'the fountains'), '. ', C('', 'However', ', ', '', 'contrast'), R('it', 'the committee', 'The committee'), ' cannot ', S('buy', 'money'), ' ', R('them', 'the new fountains', 'the new fountains'),
        ' until September, when the next ', S('budget', 'money'), ' begins. ', C('', 'Meanwhile', ', ', '', 'at the same time'), S('pupils', 'the school', 'Pupils'), ' should carry bottles. ', S('Staff', 'the school'), ' will fill large jugs in the ',
        S('canteen', 'the school'), ' each morning', C(', ', 'and', ' the ', '. The ', 'adds'), 'kitchen team will wash ', R('these', 'the jugs', 'the large jugs'), ' every evening. ', P('Pupils', 'pupils'), ' who forget',
        E('a bottle', ' a bottle', 'after “who forget”'), ' can ask for a spare', E('bottle', ' bottle', 'after “a spare”'), ' at the office.'
      ]
    }
  };

  W.register('lang-cohesion', function (el, opts) {
    const h = W.h;
    const key = opts.set || 'report';
    const set = Object.prototype.hasOwnProperty.call(SETS, key) ? SETS[key] : null;
    const { body } = W.frame(el, 'Cohesion: see it, then break it', 'Mark one kind of tie, or several');
    if (!set) {
      body.append(h('p', { class: 'w-err', text: 'There is no set called “' + key + '”. Try column, recipe or report.' }));
      return;
    }
    const items = set.text.filter(function (x) { return typeof x !== 'string'; });
    const on = {};
    let broken = false;

    const btns = TYPES.map(function (ty) {
      const n = items.filter(function (x) { return x.k === ty.k; }).length;
      const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': 'false', onclick: function () {
        on[ty.k] = !on[ty.k];
        paint();
        status.textContent = ty.name + (on[ty.k] ? ' marked: ' + n + (n === 1 ? ' item.' : ' items.') : ' unmarked.');
      } });
      b.dataset.label = ty.name + ' (' + n + ')';
      return { ty: ty, b: b };
    });
    const breakBtn = h('button', { type: 'button', class: 'btn btn-sm', onclick: function () {
      broken = !broken;
      paint();
      status.textContent = broken ? 'Ties cut. Read the paragraph again: it is now heavy and jerky.' : 'Ties restored.';
    } });

    const para = h('p', { style: { lineHeight: '2.2', margin: '0 0 10px', padding: '10px 12px', border: '1px solid var(--rule)', borderRadius: '8px', background: 'var(--card)', overflowWrap: 'break-word' } });
    const status = h('p', { class: 'w-lab', 'aria-live': 'polite', style: { minHeight: '1.4em', margin: '0 0 6px' } });
    const list = h('div', { style: { margin: '0 0 8px' } });

    body.append(
      h('p', { class: 'w-lab', text: set.title, style: { margin: '0 0 8px' } }),
      h('div', { class: 'w-row', role: 'group', 'aria-label': 'Kinds of cohesive tie', style: { gap: '6px', margin: '0 0 8px' } }, btns.map(function (x) { return x.b; })),
      h('div', { class: 'w-row', style: { gap: '8px', margin: '0 0 10px' } }, breakBtn),
      status, para, list,
      h('p', { class: 'w-note', text: 'R solid line, C double line, W dotted line, S wavy line, E a ∧ where words are left out. Press Break it: pronouns become full nouns, linking words go and left-out words come back.' }));

    function tagFor(k) {
      return TYPES.filter(function (t) { return t.k === k; })[0];
    }

    function markSpan(text, ty, extra) {
      const span = h('span', { style: { textDecoration: ty.line, textDecorationThickness: '2px', textUnderlineOffset: '4px', textDecorationColor: 'var(--sc)' } }, text);
      const tag = h('sup', { 'aria-hidden': 'true', style: { fontSize: '.7em', fontWeight: '700', color: 'var(--ink-2)' }, text: ty.tag });
      return extra ? [span, extra, tag] : [span, tag];
    }

    function renderItem(x) {
      if (x.k === 'G') return [broken ? x.b : x.t];
      const ty = tagFor(x.k);
      const lit = !!on[x.k];
      if (!broken) {
        if (x.k === 'E') {
          if (!lit) return [];
          return [h('span', { style: { fontWeight: '700' }, text: ' ∧' }), h('sup', { 'aria-hidden': 'true', style: { fontSize: '.7em', fontWeight: '700', color: 'var(--ink-2)' }, text: ty.tag })];
        }
        const body2 = lit ? markSpan(x.t, ty) : [x.t];
        return x.k === 'C' ? [x.pre].concat(body2, [x.post]) : body2;
      }
      /* broken: what replaces the tie */
      if (x.k === 'C') {
        return [h('span', { style: { fontWeight: '700' }, text: x.b })].concat(lit ? [h('sup', { 'aria-hidden': 'true', style: { fontSize: '.7em', fontWeight: '700' }, text: ty.tag })] : []);
      }
      if (x.k === 'E') {
        return [h('span', { style: { fontWeight: '700' }, text: x.b })].concat(lit ? [h('sup', { 'aria-hidden': 'true', style: { fontSize: '.7em', fontWeight: '700' }, text: ty.tag })] : []);
      }
      const changed = x.b !== x.t;
      const node = changed ? h('span', { style: { fontWeight: '700' }, text: x.b }) : x.b;
      return lit ? markSpan(node, ty) : [node];
    }

    function chains(k) {
      const mine = items.filter(function (x) { return x.k === k; });
      if (k === 'C') return mine.map(function (x) { return x.t + ': ' + x.ch; });
      if (k === 'E') return mine.map(function (x) { return x.ch + ', ' + '“' + x.full + '” is left out'; });
      const order = [], by = {};
      mine.forEach(function (x) {
        if (!by[x.ch]) { by[x.ch] = []; order.push(x.ch); }
        by[x.ch].push(x.t);
      });
      return order.map(function (c) {
        if (k === 'R') return c + ' → ' + by[c].join(' → ');
        return c + ': ' + by[c].join(' → ') + (by[c].length > 1 ? '' : k === 'Rp' ? ' (repeats a word used earlier)' : ' (tied to the words around it)');
      });
    }

    function paint() {
      btns.forEach(function (x) {
        const pressed = !!on[x.ty.k];
        x.b.setAttribute('aria-pressed', String(pressed));
        x.b.textContent = (pressed ? '✓ ' : '') + x.b.dataset.label;
      });
      breakBtn.textContent = broken ? 'Mend it' : 'Break it';
      const nodes = [];
      set.text.forEach(function (x) {
        if (typeof x === 'string') { nodes.push(x); return; }
        renderItem(x).forEach(function (n) { nodes.push(n); });
      });
      para.replaceChildren.apply(para, nodes.filter(function (n) { return n !== ''; }));
      const groups = [];
      TYPES.forEach(function (ty) {
        if (!on[ty.k]) return;
        groups.push(h('p', { style: { margin: '6px 0 2px', fontWeight: '700' }, text: ty.name + ' (' + ty.tag + ')' }));
        groups.push(h('ul', { style: { margin: '0 0 6px', paddingLeft: '20px' } }, chains(ty.k).map(function (t) { return h('li', { text: t }); })));
      });
      if (!groups.length) groups.push(h('p', { class: 'w-note', text: 'Choose a kind of tie to list its chains here.' }));
      list.replaceChildren.apply(list, groups);
    }

    on.R = true;
    paint();
  });
})();

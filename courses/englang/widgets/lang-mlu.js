/* lang-mlu: mean length of utterance counter (englang.cla.grammar).
   <div class="widget" data-w="lang-mlu" data-set="ana"></div>
   Ten utterances of one invented child, five at each of two ages, written for this course. The reader cuts words into
   morphemes (only the places listed in the data can be pressed, some of them traps), leaves out fillers and
   restarted words, then checks. The counting rules are the ones stated in the chapter. Test: node data/lang-mlu-test.js */
(function () {
  'use strict';

  // a word is [letters, offered cut places, correct cut places, reason, left out?]; a place is "letters before the cut"
  const SETS = window.LangMlu = {
    ana: {
      child: 'Ana',
      ages: [
        { age: '2;4', utts: [
          [['more', [2], [], '“more” is one morpheme; “mo” and “re” mean nothing here.'],
            ['bubbles', [3, 6], [6], '“bubble” plus the plural -s: two. “bub” is a syllable, not a morpheme.']],
          [['doggie', [3], [], 'A pet form such as “doggie” counts as one.'],
            ['jumping', [3, 4], [4], '“jump” plus -ing: two.']],
          [['my', [], [], 'The first “my” is a restart, so it is not counted.', true],
            ['my', [], [], '“my” counts once.'],
            ['teddy', [3], [], '“teddy” is one morpheme; the cut would only split it into syllables.']],
          [['daddys', [3, 5], [5], '“daddy” plus possessive -s: two.'],
            ['hat', [], [], '“hat” is one.']],
          [['um', [], [], '“um” is a filler and is not counted.', true],
            ['shoes', [3, 4], [4], '“shoe” plus the plural -s: two.']]
        ] },
        { age: '3;6', utts: [
          [['i', [], [], '“I” is one.'],
            ['goed', [2], [2], '“go” plus -ed: two. The child has added the ending, so it counts.'],
            ['there', [3], [], '“there” is one.']],
          [['shes', [3], [3], '“she” plus a shortened “is”: two.'],
            ['riding', [2, 3], [3], '“ride” plus -ing: two. The e is dropped in spelling.'],
            ['it', [], [], '“it” is one.']],
          [['i', [], [], '“I” is one.'],
            ['dont', [2, 3], [2], '“do” plus “n’t”: two.'],
            ['want', [2], [], '“want” is one.'],
            ['it', [], [], '“it” is one.']],
          [['we', [], [], '“we” is one.'],
            ['saw', [1], [], 'An irregular past such as “saw” counts as one: no ending has been added.'],
            ['ducks', [4], [4], '“duck” plus the plural -s: two.']],
          [['um', [], [], '“um” is a filler and is not counted.', true],
            ['he', [], [], 'The first “he” is a restart, so it is not counted.', true],
            ['he', [], [], '“he” counts once.'],
            ['jumped', [3, 4], [4], '“jump” plus -ed: two.']]
        ] }
      ]
    }
  };

  const RULES = [
    'Count one for each word.',
    'Add one for each ending: -ing, -ed, plural -s, possessive -s, third person -s, and a shortened is, am, are or n’t. (Some researchers count don’t as one for a very young child.)',
    'Irregular past forms (saw, went), pet forms (doggie) and names count as one.',
    'Leave out fillers (um, er) and words said again because of a restart. Count a repetition that is meant.'
  ];
  const TOP = 6;   // end of the bar scale

  function goodSet(set) {
    return set && Array.isArray(set.ages) && set.ages.length === 2 && set.ages.every(function (a) {
      return a && Array.isArray(a.utts) && a.utts.length > 0 && a.utts.every(function (u) {
        return Array.isArray(u) && u.length > 0 && u.every(function (w) {
          return Array.isArray(w) && typeof w[0] === 'string' && Array.isArray(w[1]) && Array.isArray(w[2]);
        });
      });
    });
  }
  // morphemes in an utterance: one per counted word, plus one per cut in it
  function count(words, out, cuts) {
    let n = 0;
    words.forEach(function (w, i) { if (!out[i]) n += 1 + cuts[i].size; });
    return n;
  }
  function key(words) {
    return { out: words.map(function (w) { return !!w[4]; }), cuts: words.map(function (w) { return new Set(w[2]); }) };
  }
  // which words differ from the rules. Leaving out either of two identical neighbours is the same answer.
  function wrongWords(words, out, cuts) {
    const k = key(words), bad = [];
    for (let i = 0; i < words.length; i++) {
      let j = i;
      while (j + 1 < words.length && words[j + 1][0] === words[i][0]) j++;
      let got = 0, want = 0;
      for (let m = i; m <= j; m++) { got += out[m] ? 1 : 0; want += k.out[m] ? 1 : 0; }
      for (let m = i; m <= j; m++) {
        const same = out[m] || (cuts[m].size === words[m][2].length && words[m][2].every(function (p) { return cuts[m].has(p); }));
        if (got !== want || !same) bad.push(m);
      }
      i = j;
    }
    return bad;
  }
  function parts(word, places) {
    const out = [];
    let last = 0;
    places.slice().sort(function (a, b) { return a - b; }).forEach(function (p) { out.push(word.slice(last, p)); last = p; });
    out.push(word.slice(last));
    return out.join(' + ');
  }
  function plural(n, one) { return n + ' ' + one + (n === 1 ? '' : 's'); }

  W.register('lang-mlu', function (el, opts) {
    const h = W.h, name = opts.set || 'ana';
    const set = Object.prototype.hasOwnProperty.call(SETS, name) ? SETS[name] : null;
    const frame = W.frame(el, 'Count the morphemes', 'Mean length of utterance at two ages');
    const body = frame.body;
    if (!goodSet(set)) {
      body.append(h('p', { class: 'w-err', text: 'There is no usable set of utterances called "' + name + '".' }));
      return;
    }
    let age = 0, item = 0, shownCheck = false;
    const state = set.ages.map(function (a) {
      return a.utts.map(function (u) {
        return { out: u.map(function () { return false; }), cuts: u.map(function () { return new Set(); }), checked: false, mine: 0 };
      });
    });

    body.append(h('p', { style: { margin: '0 0 8px' }, text: 'Written for this course: ' + set.child + ', an invented child, at two ages. Press a dot inside a word to cut it into morphemes. Press “leave out” for anything that should not be counted. Then press Check.' }));
    const tabs = set.ages.map(function (a, i) {
      const b = h('button', { type: 'button', class: 'w-tab', 'aria-pressed': String(i === 0), text: 'Age ' + a.age });
      b.addEventListener('click', function () { age = i; item = 0; shownCheck = false; draw(); });
      return b;
    });
    const where = h('p', { style: { margin: '10px 0 4px', fontWeight: '600' } });
    const row = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Words of this utterance', style: { alignItems: 'flex-start', gap: '10px' } });
    const mine = h('p', { style: { margin: '8px 0' }, 'aria-live': 'polite' });
    const checkB = h('button', { type: 'button', class: 'btn btn-sm', text: 'Check' });
    const prevB = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Previous' });
    const nextB = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Next utterance' });
    const resetB = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Start again' });
    const result = h('div', { 'aria-live': 'polite', style: { margin: '8px 0' } });
    const totals = h('div', { style: { margin: '10px 0' } });
    body.append(
      h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Age of the child' }, tabs),
      where, row, mine,
      h('div', { class: 'w-row' }, checkB, prevB, nextB, resetB),
      result, totals,
      h('p', { style: { margin: '8px 0 2px', fontWeight: '600' }, text: 'The counting rules used here' }),
      h('ul', { style: { margin: '0 0 8px', paddingLeft: '20px' } }, RULES.map(function (r) { return h('li', { text: r }); })),
      h('p', { class: 'w-note', text: 'Five utterances are far too few for research, which uses 50 to 100. MLU tells you less above about 4, and the exam does not ask you to calculate it: it is here to show how grammar grows.' }));

    function words() { return set.ages[age].utts[item]; }
    function st() { return state[age][item]; }

    function changed(focusKey) {
      st().checked = false;
      shownCheck = false;
      draw();
      if (focusKey) {
        const again = row.querySelector('[data-key="' + focusKey + '"]');
        if (again) again.focus();
      }
    }

    function wordBox(w, i) {
      const s = st(), letters = w[0], out = s.out[i];
      const line = h('div', { style: { display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '1.25em', textDecoration: out ? 'line-through' : 'none', color: out ? 'var(--ink-2)' : 'var(--ink)' } });
      let last = 0;
      w[1].slice().sort(function (a, b) { return a - b; }).forEach(function (p) {
        line.append(h('span', { text: letters.slice(last, p) }));
        last = p;
        const on = s.cuts[i].has(p), k = 'c' + i + '-' + p;
        const b = h('button', {
          type: 'button', 'data-key': k, 'aria-pressed': String(on), 'aria-label': 'Cut ' + letters + ' between ' + letters.slice(0, p) + ' and ' + letters.slice(p),
          style: { font: 'inherit', minWidth: '24px', minHeight: '28px', margin: '0 2px', padding: '0', cursor: 'pointer', border: on ? '2px solid var(--sc)' : '1px dashed var(--rule)', borderRadius: '4px', background: on ? 'var(--card)' : 'transparent', color: on ? 'var(--sc)' : 'var(--ink-2)', fontWeight: on ? '700' : '400' },
          text: on ? '|' : '·'
        });
        b.addEventListener('click', function () {
          if (s.cuts[i].has(p)) s.cuts[i].delete(p); else s.cuts[i].add(p);
          changed(k);
        });
        line.append(b);
      });
      line.append(h('span', { text: letters.slice(last) }));
      const lk = 'o' + i;
      const lb = h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'data-key': lk, 'aria-pressed': String(out), 'aria-label': 'Leave out word ' + (i + 1) + ', ' + letters, text: out ? '✕ left out' : 'leave out' });
      lb.addEventListener('click', function () { s.out[i] = !s.out[i]; changed(lk); });
      return h('div', { style: { border: '1px solid var(--rule)', borderRadius: '6px', padding: '6px', textAlign: 'center', background: 'var(--card)' } }, line, h('div', { style: { marginTop: '4px' } }, lb));
    }

    function showResult() {
      const s = st(), w = words(), k = key(w);
      const right = count(w, k.out, k.cuts), bad = wrongWords(w, s.out, s.cuts);
      const head = bad.length === 0
        ? '✓ Correct: ' + plural(right, 'morpheme') + '.'
        : '✕ Not yet. You counted ' + s.mine + '; by the rules this utterance has ' + plural(right, 'morpheme') + '.';
      const list = w.map(function (x, i) {
        const want = x[4] ? 'left out' : x[2].length ? parts(x[0], x[2]) : 'one morpheme';
        const got = s.out[i] ? 'left out' : s.cuts[i].size ? parts(x[0], Array.from(s.cuts[i])) : 'one morpheme';
        const ok = bad.indexOf(i) < 0;
        return h('li', {}, h('strong', { text: (ok ? '✓ ' : '✕ ') + x[0] + ': ' }),
          h('span', { text: (ok ? got : 'you had ' + got + '; the rules give ' + want) + '. ' + x[3] }));
      });
      result.replaceChildren(h('p', { style: { margin: '0 0 4px', fontWeight: '600', color: bad.length ? 'var(--red)' : 'var(--ok)' }, text: head }),
        h('ul', { style: { margin: '0', paddingLeft: '20px' } }, list));
    }

    function drawTotals() {
      totals.replaceChildren(h('p', { style: { margin: '0 0 4px', fontWeight: '600' }, text: 'Running totals (checked utterances only; the bars run from 0 to ' + TOP + ')' }));
      set.ages.forEach(function (a, i) {
        let n = 0, total = 0, right = 0;
        state[i].forEach(function (s, j) {
          if (!s.checked) return;
          const k = key(a.utts[j]);
          n++; total += s.mine; right += count(a.utts[j], k.out, k.cuts);
        });
        const text = n
          ? 'Age ' + a.age + ': ' + plural(total, 'morpheme') + ' ÷ ' + plural(n, 'utterance') + ' = your MLU ' + (total / n).toFixed(2) + '; by the rules ' + (right / n).toFixed(2) + ' (' + n + ' of ' + a.utts.length + ' checked).'
          : 'Age ' + a.age + ': nothing checked yet.';
        const bar = h('div', { 'aria-hidden': 'true', style: { height: '12px', border: '1px solid var(--rule)', borderRadius: '4px', overflow: 'hidden', margin: '2px 0 8px' } },
          h('div', { style: { height: '100%', width: (n ? Math.min(100, total / n / TOP * 100) : 0).toFixed(1) + '%', background: i ? 'var(--sc2)' : 'var(--sc)' } }));
        totals.append(h('p', { style: { margin: '0' }, text: text }), bar);
      });
      const done = state.every(function (a) { return a.every(function (s) { return s.checked; }); });
      if (done) {
        const m = state.map(function (a) { return a.reduce(function (t, s) { return t + s.mine; }, 0) / a.length; });
        totals.append(h('p', { style: { margin: '0' }, text: 'All checked. Between ' + set.ages[0].age + ' and ' + set.ages[1].age + ' your MLU changes from ' + m[0].toFixed(2) + ' to ' + m[1].toFixed(2) + '.' }));
      }
    }

    function draw() {
      const n = set.ages[age].utts.length, s = st();
      tabs.forEach(function (b, i) { b.setAttribute('aria-pressed', String(i === age)); });
      where.textContent = 'Utterance ' + (item + 1) + ' of ' + n + ' at age ' + set.ages[age].age;
      row.replaceChildren.apply(row, words().map(wordBox));
      mine.textContent = 'Your count for this utterance: ' + plural(count(words(), s.out, s.cuts), 'morpheme') + '.';
      nextB.textContent = item < n - 1 ? 'Next utterance' : age === 0 ? 'Next: age ' + set.ages[1].age : 'Back to age ' + set.ages[0].age;
      if (shownCheck) showResult(); else result.replaceChildren();
      drawTotals();
    }

    checkB.addEventListener('click', function () {
      const s = st();
      s.mine = count(words(), s.out, s.cuts);
      s.checked = true;
      shownCheck = true;
      draw();
    });
    nextB.addEventListener('click', function () {
      if (item < set.ages[age].utts.length - 1) item++;
      else { age = 1 - age; item = 0; }
      shownCheck = false;
      draw();
    });
    prevB.addEventListener('click', function () {
      if (item > 0) item--;
      else { age = 1 - age; item = set.ages[age].utts.length - 1; }
      shownCheck = false;
      draw();
    });
    resetB.addEventListener('click', function () {
      state.forEach(function (a) {
        a.forEach(function (s) {
          s.out = s.out.map(function () { return false; });
          s.cuts.forEach(function (c) { c.clear(); });
          s.checked = false;
        });
      });
      age = 0; item = 0; shownCheck = false;
      draw();
    });
    draw();
  });
})();

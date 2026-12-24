/* lang-clause: name clause elements and move a part. <div class="widget" data-w="lang-clause" data-set="basic|complex"></div>
   Sets live in window.LangClause (this file, or widgets/lang-clause-<set>.js added by another package):
   { title, items: [ { parts: [[text, 'S'|'V'|'O'|'C'|'A', reason], …],
                       start: 'front'|'middle'|'end',
                       orders: { front|middle|end: [whole sentence, the moved chunk exactly as it appears in it, comment] } } ] }
   Only the orders written here are ever shown. */
(function () {
  'use strict';
  const SETS = window.LangClause = window.LangClause || {};
  const NAMES = { S: 'Subject', V: 'Verb', O: 'Object', C: 'Complement', A: 'Adverbial' };
  const TESTS = {
    S: 'Subject test: ask “who or what” before the verb.',
    V: 'Verb test: does this part change to show time?',
    O: 'Object test: ask the verb “whom or what?”',
    C: 'Complement test: could the verb mean “equals” or “seems”, with this part renaming or describing?',
    A: 'Adverbial test: can you move it or remove it, and does it say when, where, how or why?'
  };
  const POS = { front: 'Front', middle: 'Middle', end: 'End' };

  SETS.basic = {
    title: 'Six single clauses',
    items: [
      { parts: [['On Sunday', 'A', 'It says when and can move or go.'], ['the chef', 'S', 'Who served? The chef.'], ['served', 'V', 'It changes for time: serves, served.'], ['a cold soup.', 'O', 'Served what? A cold soup.']],
        start: 'front',
        orders: {
          front: ['On Sunday the chef served a cold soup.', 'On Sunday', 'Sunday frames the event: you learn when before you learn what. The soup, at the end, gets the stress.'],
          middle: ['The chef, on Sunday, served a cold soup.', 'on Sunday', 'The commas interrupt between subject and verb. It sounds formal and careful, as if Sunday matters.'],
          end: ['The chef served a cold soup on Sunday.', 'on Sunday', 'Now the last word is the day. Use this if the day is the news.'] } },
      { parts: [['The crowd', 'S', 'Who became silent? The crowd.'], ['became', 'V', 'A linking verb that changes for time.'], ['silent', 'C', 'It describes the crowd: the crowd equals silent.'], ['after the goal.', 'A', 'It says when.']],
        start: 'end',
        orders: {
          front: ['After the goal, the crowd became silent.', 'After the goal,', 'The goal comes first, as the cause. “Silent” is last and lands with a thud.'],
          middle: ['The crowd became, after the goal, silent.', 'after the goal,', 'It holds back “silent”. This is unusual and literary: it makes us wait for the word.'],
          end: ['The crowd became silent after the goal.', 'after the goal', 'The goal is the last thing, so the reader leaves on the cause, not on the silence.'] } },
      { parts: [['Mara', 'S', 'Who opened? Mara.'], ['opened', 'V', 'Past tense of “open”.'], ['the door', 'O', 'Opened what? The door.'], ['very slowly.', 'A', 'It says how.']],
        start: 'end',
        orders: {
          front: ['Very slowly, Mara opened the door.', 'Very slowly,', 'Manner first: we are warned to go slowly before anything happens. Good for suspense.'],
          middle: ['Mara very slowly opened the door.', 'very slowly', 'The slowness sits next to the verb and feels like part of the action.'],
          end: ['Mara opened the door very slowly.', 'very slowly', 'The door opens first, then we hear how. The slowness gets the stress.'] } },
      { parts: [['My grandmother', 'S', 'Who kept? My grandmother.'], ['kept', 'V', 'Past of “keep”.'], ['the letters', 'O', 'Kept what? The letters.'], ['in a tin.', 'A', 'It says where.']],
        start: 'end',
        orders: {
          front: ['In a tin, my grandmother kept the letters.', 'In a tin,', 'The tin comes first and the letters are the surprise at the end.'],
          end: ['My grandmother kept the letters in a tin.', 'in a tin', 'The usual order. The odd hiding place is the last thing we read.'] } },
      { parts: [['At half-time,', 'A', 'It says when.'], ['the players', 'S', 'Who looked? The players.'], ['looked', 'V', 'A linking verb here, past tense.'], ['exhausted.', 'C', 'It describes the players: they seemed exhausted.']],
        start: 'front',
        orders: {
          front: ['At half-time, the players looked exhausted.', 'At half-time,', 'The moment is set first, so that “exhausted” arrives as the news.'],
          end: ['The players looked exhausted at half-time.', 'at half-time', 'Now the time is stressed. It suggests that the second half will be a struggle.'] } },
      { parts: [['Our neighbour', 'S', 'Who sells? Our neighbour.'], ['sells', 'V', 'Present tense with “-s”.'], ['fresh eggs', 'O', 'Sells what? Fresh eggs.'], ['every Friday.', 'A', 'It says when.']],
        start: 'end',
        orders: {
          front: ['Every Friday, our neighbour sells fresh eggs.', 'Every Friday,', 'The habit comes first: Friday is the thing to remember.'],
          middle: ['Our neighbour, every Friday, sells fresh eggs.', 'every Friday,', 'An aside between subject and verb, a little like speech.'],
          end: ['Our neighbour sells fresh eggs every Friday.', 'every Friday', 'The plain order. The day is stressed because it comes last.'] } }
    ]
  };

  SETS.complex = {
    title: 'Six sentences with subordinate parts',
    items: [
      { parts: [['When the rain stopped,', 'A', 'A whole clause saying when.'], ['the children', 'S', 'Who ran? The children.'], ['ran', 'V', 'Past of “run”.'], ['outside.', 'A', 'It says where.']],
        start: 'front',
        orders: {
          front: ['When the rain stopped, the children ran outside.', 'When the rain stopped,', 'The waiting comes first, then the burst of movement. The reader feels the release.'],
          middle: ['The children, when the rain stopped, ran outside.', 'when the rain stopped,', 'The clause interrupts and delays the running. It sounds careful, like a report.'],
          end: ['The children ran outside when the rain stopped.', 'when the rain stopped', 'The action comes first and the reason last, so the weather gets the stress.'] } },
      { parts: [['Because he had no ticket,', 'A', 'A clause giving a reason.'], ['the boy', 'S', 'Who waited? The boy.'], ['waited', 'V', 'Past of “wait”.'], ['by the gate.', 'A', 'It says where.']],
        start: 'front',
        orders: {
          front: ['Because he had no ticket, the boy waited by the gate.', 'Because he had no ticket,', 'The cause is a frame for what follows: we know why before we picture him.'],
          middle: ['The boy, because he had no ticket, waited by the gate.', 'because he had no ticket,', 'The reason splits subject and verb, so the boy is left hanging for a moment.'],
          end: ['The boy waited by the gate because he had no ticket.', 'because he had no ticket', 'The reason ends the sentence and takes the stress, which makes it sound like the explanation asked for.'] } },
      { parts: [['Whenever we ask,', 'A', 'A clause saying when.'], ['Gran', 'S', 'Who says? Gran.'], ['says', 'V', 'Present tense with “-s”.'], ['that the best days are the slow ones.', 'O', 'Says what? A noun clause.']],
        start: 'front',
        orders: {
          front: ['Whenever we ask, Gran says that the best days are the slow ones.', 'Whenever we ask,', 'The habit frames the saying, and Gran’s wisdom lands at the end.'],
          middle: ['Gran, whenever we ask, says that the best days are the slow ones.', 'whenever we ask,', 'Her name comes first, then a pause before the verb.'],
          end: ['Gran says that the best days are the slow ones whenever we ask.', 'whenever we ask', 'The clause at the end blurs: it can sound as if the days are slow whenever we ask. Position matters for clarity.'] } },
      { parts: [['The woman who sells flowers', 'S', 'A noun phrase with a relative clause inside it.'], ['gave', 'V', 'Past of “give”.'], ['Tom', 'O', 'Who received it: the indirect object.'], ['a rose', 'O', 'What was given: the direct object.'], ['as he passed.', 'A', 'A clause saying when.']],
        start: 'end',
        orders: {
          front: ['As he passed, the woman who sells flowers gave Tom a rose.', 'As he passed,', 'The moment comes first. The rose is the last word and the surprise.'],
          middle: ['The woman who sells flowers, as he passed, gave Tom a rose.', 'as he passed,', 'The long subject is stretched further, so the verb is delayed and the gift feels deliberate.'],
          end: ['The woman who sells flowers gave Tom a rose as he passed.', 'as he passed', 'The end stresses the timing: it happened in passing.'] } },
      { parts: [['Leaving the house,', 'A', 'A non-finite clause saying when.'], ['she', 'S', 'Who checked? She.'], ['checked', 'V', 'Past of “check”.'], ['the lock', 'O', 'Checked what? The lock.'], ['twice.', 'A', 'It says how often.']],
        start: 'front',
        orders: {
          front: ['Leaving the house, she checked the lock twice.', 'Leaving the house,', 'The departure frames the worry. “Twice” ends on it.'],
          middle: ['She, leaving the house, checked the lock twice.', 'leaving the house,', 'Stiff and literary: it slows the opening and draws attention to her.'],
          end: ['She checked the lock twice, leaving the house.', 'leaving the house', 'The action comes first. The comma shows that “leaving the house” describes her.'] } },
      { parts: [['If you are honest,', 'A', 'A clause giving a condition.'], ['the answer', 'S', 'What is simple? The answer.'], ['is', 'V', 'Present of “be”.'], ['simple.', 'C', 'It describes the answer: the answer equals simple.']],
        start: 'front',
        orders: {
          front: ['If you are honest, the answer is simple.', 'If you are honest,', 'The condition comes first and challenges the reader before the claim.'],
          middle: ['The answer, if you are honest, is simple.', 'if you are honest,', 'An aside before the verb: it sounds like a speaker pausing to press the point.'],
          end: ['The answer is simple if you are honest.', 'if you are honest', 'The claim comes first and the condition ends it, a sting in the tail.'] } }
    ]
  };

  W.register('lang-clause', function (el, opts) {
    const h = W.h, set = SETS[opts.set || 'basic'];
    const { body } = W.frame(el, 'Clause workshop', 'Name the parts, or move one and see what changes');
    if (!set || !set.items || !set.items.length) {
      body.append(h('p', { class: 'w-err', text: 'There is no set called “' + opts.set + '”. Try basic or complex.' }));
      return;
    }
    let n = 0, mode = 'name', sel = 0, state = [], right = 0, answered = 0, pos = 'front';
    const done = [];   // what has been named in each sentence, so switching mode cannot count a part twice

    const modes = h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Mode', style: { margin: '0 0 10px' } });
    const count = h('p', { class: 'w-lab', style: { margin: '0 0 6px' } });
    const stage = h('div', { style: { margin: '0 0 10px' } });
    const out = h('p', { 'aria-live': 'polite', style: { margin: '0 0 10px', minHeight: '3em' } });
    const next = h('button', { type: 'button', class: 'btn btn-sm', onclick: function () { advance(); } });
    const score = W.stat('Right first time', true);
    const scoreBox = h('div', { class: 'w-out' }, score.el);
    const note = h('p', { class: 'w-note' });
    let parts = [], picks = null, show = null, posBtns = [];

    const tabs = ['name', 'move'].map(function (m) {
      const b = h('button', { type: 'button', class: 'w-tab', text: m === 'name' ? 'Name the parts' : 'Move a part', onclick: function () { mode = m; load(); } });
      modes.append(b);
      return b;
    });
    body.append(h('p', { class: 'w-lab', text: set.title }), modes, count, stage, out,
      h('div', { class: 'w-row', style: { margin: '0 0 10px' } }, next), scoreBox, note);

    function tally() { score.set(right + ' of ' + answered + (answered === 1 ? ' part' : ' parts')); }

    function paintParts() {
      const item = set.items[n];
      parts.forEach(function (b, i) {
        const p = item.parts[i], s = state[i];
        b.setAttribute('aria-pressed', String(i === sel));
        b.style.borderColor = i === sel ? 'var(--sc)' : '';
        b.style.borderWidth = i === sel ? '3px' : '';
        b.replaceChildren(h('span', { text: p[0], style: { display: 'block', fontWeight: i === sel ? '700' : '' } }),
          h('span', { text: s.done ? p[1] + (s.shown ? ' (shown)' : ' ✓') : (i === sel ? '?' : '·'), style: { display: 'block', fontSize: '.78em', color: 'var(--ink-2)' }, 'aria-hidden': s.done ? null : 'true' }));
        b.setAttribute('aria-label', 'Part ' + (i + 1) + ': ' + p[0] + (s.done ? ', ' + NAMES[p[1]] + (s.shown ? ', shown' : ', correct') : ', not named yet'));
      });
      const s = state[sel];
      show.style.display = !s.done && s.misses >= 2 ? '' : 'none';
    }

    function select(i) {
      sel = i;
      const p = set.items[n].parts[i];
      out.textContent = state[i].done ? '“' + p[0] + '” is the ' + NAMES[p[1]] + '. ' + p[2] : 'Which element is “' + p[0] + '”?';
      paintParts();
    }

    function answer(letter) {
      const p = set.items[n].parts[sel], s = state[sel];
      if (s.done) { out.textContent = 'That part is already named: ' + NAMES[p[1]] + '. Choose another part.'; return; }
      if (letter === p[1]) {
        s.done = true; answered++; if (s.misses === 0) right++;
        out.textContent = '✓ Yes, ' + NAMES[letter] + '. ' + p[2];
        const next_ = state.findIndex(function (x) { return !x.done; });
        if (next_ >= 0) { sel = next_; out.textContent += ' Now name “' + set.items[n].parts[next_][0] + '”.'; }
        else out.textContent += ' Every part is named.';
      } else {
        s.misses++;
        out.textContent = '✗ Not ' + NAMES[letter].toLowerCase() + ' here. ' + TESTS[letter] + (s.misses >= 2 ? ' You can also press Show me.' : '');
      }
      tally();
      paintParts();
    }

    function reveal() {
      const p = set.items[n].parts[sel], s = state[sel];
      if (s.done) return;
      s.done = true; s.shown = true; answered++;
      tally();
      out.textContent = '“' + p[0] + '” is the ' + NAMES[p[1]] + '. ' + p[2];
      parts[sel].focus();
      paintParts();
    }

    function sentenceView(order, focusBtn) {
      const chunk = order[1], text = order[0], at = text.indexOf(chunk);
      const btn = h('button', {
        type: 'button', class: 'btn btn-sec', text: chunk,
        'aria-label': 'Movable part: ' + chunk + '. Press to move it to the next place.',
        style: { padding: '2px 8px', margin: '0 2px', borderColor: 'var(--sc)', borderWidth: '2px', fontWeight: '700', textAlign: 'left', whiteSpace: 'normal' },
        onclick: function () { cycle(); }
      });
      const line = h('p', { style: { lineHeight: '2.2', margin: '0 0 10px', fontSize: '1.1em' } });
      if (at < 0) line.append(text);
      else line.append(text.slice(0, at), btn, text.slice(at + chunk.length));
      return { line: line, btn: btn };
    }

    function showOrder(focusChunk) {
      const item = set.items[n], order = item.orders[pos];
      const view = sentenceView(order);
      const row = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Where to put the part', style: { gap: '6px' } });
      posBtns = Object.keys(POS).filter(function (k) { return item.orders[k]; }).map(function (k) {
        const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': String(k === pos), text: POS[k], onclick: function () { pos = k; showOrder(); posBtns.find(function (x) { return x.textContent === POS[k]; }).focus(); } });
        if (k === pos) { b.style.borderColor = 'var(--sc)'; b.style.borderWidth = '3px'; }
        row.append(b);
        return b;
      });
      stage.replaceChildren(view.line, row);
      out.textContent = POS[pos] + ': ' + order[2];
      if (focusChunk) view.btn.focus();
    }

    function cycle() {
      const keys = Object.keys(POS).filter(function (k) { return set.items[n].orders[k]; });
      pos = keys[(keys.indexOf(pos) + 1) % keys.length];
      showOrder(true);
    }

    function load() {
      const item = set.items[n];
      tabs.forEach(function (b, i) { b.setAttribute('aria-pressed', String((i === 0) === (mode === 'name'))); });
      count.textContent = 'Sentence ' + (n + 1) + ' of ' + set.items.length;
      next.textContent = n === set.items.length - 1 ? 'Start again' : 'Next sentence';
      scoreBox.style.display = mode === 'name' ? '' : 'none';
      note.textContent = mode === 'name'
        ? 'S subject, V verb, O object, C complement, A adverbial. Find the verb first.'
        : 'Press the highlighted part, or a place button. What comes first is the frame; what comes last gets the stress.';
      parts = [];
      if (mode === 'name') {
        state = done[n] || (done[n] = item.parts.map(function () { return { done: false, shown: false, misses: 0 }; }));
        sel = 0;
        const row = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Parts of the sentence', style: { gap: '6px', alignItems: 'flex-start', margin: '0 0 10px' } });
        item.parts.forEach(function (p, i) {
          const b = h('button', { type: 'button', class: 'btn btn-sec', style: { display: 'inline-flex', flexDirection: 'column', alignItems: 'flex-start', padding: '4px 10px', lineHeight: '1.35', textAlign: 'left', whiteSpace: 'normal', maxWidth: '100%' }, onclick: function () { select(i); } });
          parts.push(b);
          row.append(b);
        });
        picks = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Clause elements', style: { gap: '6px' } });
        Object.keys(NAMES).forEach(function (k) {
          picks.append(h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: k + ' · ' + NAMES[k], onclick: function () { answer(k); } }));
        });
        show = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Show me', onclick: reveal });
        picks.append(show);
        stage.replaceChildren(row, picks);
        select(0);
      } else {
        pos = item.orders[item.start] ? item.start : Object.keys(item.orders)[0];
        showOrder();
      }
    }

    function advance() {
      if (n === set.items.length - 1) { n = 0; right = 0; answered = 0; done.length = 0; tally(); } else n++;
      load();
      if (mode === 'name') { out.textContent = 'New sentence. ' + out.textContent; parts[0].focus(); }
      else posBtns[0].focus();
    }

    tally();
    load();
  });
})();

/* lit-stage: "Who knows what?" A thrust-stage plan and a stepper through the beats of a scene. Data set "log": The Tempest 3.1.
   The positions are one possible staging; the lines are from data/texts/tempest.txt (checked by checks/englit.drama.py). */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var NAMES = { F: 'Ferdinand', M: 'Miranda', P: 'Prospero' };
  var SETS = {
    log: {
      title: 'The Tempest, Act 3, Scene 1: the logs',
      beats: [
        { line: "There be some sports are painful, and their labour / Delight in them sets off", at: "3.1.1", who: 'Ferdinand, alone', pos: { F: [170, 130] }, logs: true,
          where: 'Ferdinand is near the front with a pile of logs. Miranda and Prospero are not yet on stage.',
          q: 'Does Ferdinand know that Prospero wants him to fall in love with Miranda?', yes: false, fact: 'Prospero wants these two to fall in love.', knows: ['no', 'no', 'yes', 'yes'],
          effect: "We can pity Ferdinand's hard work and still smile: we heard Prospero say in Act 1 that he means to make things difficult on purpose, so this pain has a happy limit." },
        { line: "Alas, now, pray you, / Work not so hard", at: "3.1.15", who: 'Miranda', pos: { F: [170, 130], M: [120, 120], P: [252, 62] }, logs: true,
          where: 'Miranda has come to Ferdinand by the logs. Prospero stands far back, near one of the doors, unseen by them.',
          q: 'Does Miranda know that her father is watching?', yes: false, fact: 'Prospero is watching.', knows: ['no', 'no', 'yes', 'yes'],
          effect: 'From this moment everything tender is also overheard. The audience watches the watcher as well as the lovers.' },
        { line: "My father / Is hard at study; pray now, rest yourself; / He's safe for these three hours.", at: "3.1.19", who: 'Miranda', pos: { F: [170, 150], M: [126, 148], P: [252, 62] }, logs: true,
          where: 'Ferdinand and Miranda are close together near the front. Prospero is still at the back.',
          q: 'Is Miranda right about where her father is?', yes: false, fact: 'Prospero is not at his books.', knows: ['no', 'no', 'yes', 'yes'],
          effect: 'Her confidence is comic and touching. She thinks she is stealing a free hour, under the eyes of the man she thinks she has escaped.' },
        { line: "Poor worm, thou art infected!", at: "3.1.31", who: 'Prospero, aside', pos: { F: [170, 150], M: [126, 148], P: [240, 82] }, logs: true,
          where: 'Prospero has moved a step forward and speaks towards the audience. The lovers do not turn.',
          q: 'Do the lovers hear this?', yes: false, fact: "Prospero calls Miranda's love an infection.", knows: ['no', 'no', 'yes', 'yes'],
          effect: 'An aside. The word sounds like disease, yet the tone can be fond. It reminds us whose plan this is, and the actor decides how warm it sounds.' },
        { line: "O my father, / I have broke your hest to say so!", at: "3.1.36", who: 'Miranda', pos: { F: [168, 142], M: [118, 118], P: [240, 82] }, logs: true,
          where: 'Miranda turns a little away from Ferdinand as she says her name has slipped out. Prospero is behind them.',
          q: 'Does Miranda know that her father hears her confess?', yes: false, fact: 'Her father has heard her break his order.', knows: ['no', 'no', 'yes', 'yes'],
          effect: 'She thinks she is confessing to empty air. We know the confession has arrived, and we wait to see whether he is angry. He is not.' },
        { line: "I am in my condition / A prince, Miranda; I do think, a king", at: "3.1.59", who: 'Ferdinand', pos: { F: [160, 130], M: [110, 140], P: [252, 62] }, logs: true,
          where: 'Ferdinand stands a little taller, away from the logs, facing Miranda. Prospero watches from the back.',
          q: "Does Ferdinand know that his father, King Alonso, is alive?", yes: false, fact: "King Alonso is alive.", knows: ['no', 'unsure', 'yes', 'yes'],
          note: 'Miranda was told in Act 1 that nobody was hurt, but she never connects that with his father.',
          effect: 'His grief sits inside his courtship, and we can bear it because we know it is mistaken.' },
        { line: "I am your wife, if you will marry me", at: "3.1.83", who: 'Miranda', pos: { F: [185, 148], M: [140, 148], P: [252, 62] }, logs: false,
          where: 'Miranda and Ferdinand face each other near the front. Prospero is still apart.',
          q: 'Do the lovers know that someone has heard their promise?', yes: false, fact: 'The promise has a witness.', knows: ['no', 'no', 'yes', 'yes'],
          effect: 'A secret promise is made in front of the one person it seems to defy, and he is delighted.' },
        { line: "So glad of this as they I cannot be, / Who are surprised withal", at: "3.1.92", who: 'Prospero, alone', pos: { P: [170, 120] }, logs: false,
          where: 'Ferdinand and Miranda have left by separate ways. Prospero comes forward alone.',
          q: 'Was Prospero hoping for this?', yes: true, fact: 'This match is what Prospero planned.', knows: ['no', 'no', 'yes', 'yes'],
          effect: 'The scene closes on the planner. Love is a surprise for them and a step in a plan for him.' }
      ]
    }
  };

  function sv(tag, attrs, text) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }

  function plan(beat) {
    var s = sv('svg', { viewBox: '0 0 340 222', role: 'img', 'aria-label': 'Plan of a thrust stage. ' + beat.where, style: 'display:block;width:100%;max-width:380px;height:auto;margin:0 auto' });
    var ink = 'stroke:var(--ink);stroke-width:1.5';
    var small = 'fill:var(--ink-2);font-size:12px;font-family:inherit';
    s.appendChild(sv('rect', { x: 50, y: 14, width: 240, height: 26, style: 'fill:none;' + ink }));
    s.appendChild(sv('text', { x: 170, y: 31, 'text-anchor': 'middle', style: small }, 'back wall'));
    s.appendChild(sv('path', { d: 'M62 40 H278 V180 H62 Z', style: 'fill:var(--card);' + ink }));
    [[78, 40], [236, 40]].forEach(function (d) { s.appendChild(sv('rect', { x: d[0], y: d[1] - 4, width: 26, height: 8, style: 'fill:var(--ink-3)' })); });
    s.appendChild(sv('text', { x: 91, y: 57, 'text-anchor': 'middle', style: small }, 'door'));
    s.appendChild(sv('text', { x: 170, y: 206, 'text-anchor': 'middle', style: small }, 'audience in front'));
    s.appendChild(sv('text', { x: 30, y: 112, 'text-anchor': 'middle', transform: 'rotate(-90 30 112)', style: small }, 'audience'));
    s.appendChild(sv('text', { x: 310, y: 112, 'text-anchor': 'middle', transform: 'rotate(90 310 112)', style: small }, 'audience'));
    if (beat.logs) {
      [[206, 134], [214, 142], [198, 142]].forEach(function (p) { s.appendChild(sv('rect', { x: p[0], y: p[1], width: 18, height: 6, rx: 3, style: 'fill:var(--ink-3);' + ink })); });
      s.appendChild(sv('text', { x: 216, y: 164, 'text-anchor': 'middle', style: small }, 'logs'));
    }
    Object.keys(beat.pos).forEach(function (k) {
      var p = beat.pos[k], unseen = k === 'P' && (beat.pos.F || beat.pos.M);
      s.appendChild(sv('circle', { cx: p[0], cy: p[1], r: 14, style: 'fill:var(--card);stroke:var(--sc);stroke-width:2.5' + (unseen ? ';stroke-dasharray:4 3' : '') }));
      s.appendChild(sv('text', { x: p[0], y: p[1] + 5, 'text-anchor': 'middle', style: 'fill:var(--ink);font-size:14px;font-weight:700;font-family:inherit' }, k));
    });
    return s;
  }

  var KNOW = { yes: '✓ knows', no: '✗ does not know', unsure: '? not clear' };

  W.register('lit-stage', function (el, opts) {
    var want = (opts && opts.set) || 'log';
    var set = Object.prototype.hasOwnProperty.call(SETS, want) ? SETS[want] : SETS.log;
    var body = W.frame(el, 'Who knows what?', set.title).body;
    if (!Object.prototype.hasOwnProperty.call(SETS, want)) body.appendChild(W.h('p', { class: 'w-err' }, 'There is no scene called "' + want + '". Showing the log scene.'));
    var answers = {}, current = 0;
    var view = W.h('div', {});
    var controls = W.h('div', {});
    var picture = W.h('div', {});
    var words = W.h('p', { class: 'w-note' });
    var key = W.h('p', { class: 'w-note' }, 'F Ferdinand, M Miranda, P Prospero. A dashed ring means "not seen by the others". One possible staging: the text only puts Prospero at a distance, unseen.');
    var line = W.h('p', { style: { margin: '10px 0 4px' } });
    var question = W.h('p', { style: { margin: '10px 0 6px', fontWeight: '600' } });
    var yes = W.h('button', { type: 'button', class: 'btn btn-sec', onclick: function () { answer(true); } }, 'Yes');
    var no = W.h('button', { type: 'button', class: 'btn btn-sec', onclick: function () { answer(false); } }, 'No');
    var row = W.h('div', { class: 'w-row', role: 'group', 'aria-label': 'Your guess' }, yes, no);
    var result = W.h('div', { 'aria-live': 'polite' });
    [picture, words, key, line, question, row, result].forEach(function (n) { view.appendChild(n); });
    body.appendChild(controls);
    body.appendChild(view);

    function answer(v) { answers[current] = v; show(current); }

    function show(i) {
      current = i;
      var b = set.beats[i];
      picture.textContent = '';
      picture.appendChild(plan(b));
      words.textContent = 'On stage: ' + b.where;
      line.textContent = '';
      line.appendChild(W.h('span', { style: { color: 'var(--ink-2)' } }, b.who + ' (' + b.at + '): '));
      line.appendChild(W.h('span', {}, '‘' + b.line + '’'));
      question.textContent = b.q;
      var picked = answers[i];
      yes.setAttribute('aria-pressed', String(picked === true));
      no.setAttribute('aria-pressed', String(picked === false));
      yes.textContent = picked === true ? 'Yes (your guess)' : 'Yes';
      no.textContent = picked === false ? 'No (your guess)' : 'No';
      result.textContent = '';
      if (picked === undefined) return;
      var right = picked === b.yes;
      result.appendChild(W.h('p', { style: { margin: '10px 0 6px', color: right ? 'var(--ok)' : 'var(--red)', fontWeight: '600' } },
        (right ? '✓ Right. ' : '✗ Not quite. ') + 'The answer is ' + (b.yes ? 'yes.' : 'no.')));
      var rows = [['Ferdinand', b.knows[0]], ['Miranda', b.knows[1]], ['Prospero', b.knows[2]], ['The audience', b.knows[3]]].map(function (r) {
        return W.h('tr', {}, W.h('th', { scope: 'row' }, r[0]), W.h('td', {}, KNOW[r[1]]));
      });
      var table = W.h('table', {}, W.h('caption', { style: { textAlign: 'left', padding: '0 0 4px' } }, b.fact),
        W.h('thead', {}, W.h('tr', {}, W.h('th', { scope: 'col' }, 'Who'), W.h('th', { scope: 'col' }, 'Knows it?'))));
      var tbody = W.h('tbody', {});
      rows.forEach(function (r) { tbody.appendChild(r); });
      table.appendChild(tbody);
      result.appendChild(table);
      if (b.note) result.appendChild(W.h('p', { class: 'w-note' }, b.note));
      result.appendChild(W.h('p', {}, b.effect));
    }

    var stepper = W.stepper(controls, { steps: set.beats.length, onstep: show });
    if (stepper.el && !stepper.el.parentNode) controls.appendChild(stepper.el);
    stepper.go(0);
    body.appendChild(W.h('p', { class: 'w-note' }, 'Guess before you look. Then ask how the line would sound to someone who did not know it.'));
  });
})();

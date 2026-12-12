/* ita-grid: self-mark an essay (Paper 2) or a speaking task (Paper 3) against Pearson's three or four grids, band by band.
   Attributes:
     data-task   "essay" (AO4 /20, AO3 range /20, AO3 accuracy /10 = 50), "task1" (Paper 3 Task 1: AO4 /12, AO3 /12, AO1 /6 = 30)
                 or "task2" (Task 2: AO2 /12, AO4 /12, AO3 /12, AO1 /6 = 42); anything else shows a note and uses "essay"
     data-title  heading (default depends on the task)
   The wording of each band is a short paraphrase of Pearson's grids (the Paper 2 mark scheme of June 2025 and the Paper 3
   sample assessment materials). Real examiners use best fit: they pick the band that matches the whole answer, then a mark
   inside it by how securely the descriptors are met. */
(function () {
  'use strict';

  const SPEAK_AO4 = {
    id: 'ao4', name: 'AO4 · Knowledge and understanding of society and culture', max: 12,
    bands: [
      { lo: 0, hi: 0, key: 'Nothing rewardable.', up: 'Say something relevant to the theme, with at least one fact or example.' },
      { lo: 1, hi: 3, key: 'Occasionally relevant, mostly generalised ideas; little supporting information; often loses focus on the Italian context; description, not analysis.', up: 'Stay on the theme, support each idea with a fact or example, and give a reason for your opinion.' },
      { lo: 4, hi: 6, key: 'Relevant but straightforward (standard, predictable) ideas, sometimes supported; some loss of focus; some analysis, but description in places; arguments sometimes developed and justified.', up: 'Add precise, pertinent facts to every point, develop each argument to a conclusion, and add one idea that connects two things.' },
      { lo: 7, hi: 9, key: 'Relevant, occasionally perceptive ideas, frequently supported by pertinent information; focus mostly kept; arguments frequently developed and justified, often with convincing conclusions.', up: 'Be perceptive every time: connect ideas, go beyond the obvious, and finish every argument with a convincing conclusion.' },
      { lo: 10, hi: 12, key: 'Relevant, perceptive ideas consistently supported by pertinent information; consistently focused; consistently developed, justified arguments with convincing conclusions.', up: 'You are in the top band: keep every point perceptive, supported and concluded.' }
    ]
  };
  const SPEAK_AO3 = {
    id: 'ao3', name: 'AO3 · Accuracy and range of language', max: 12,
    bands: [
      { lo: 0, hi: 0, key: 'Nothing rewardable.', up: 'Produce Italian a listener can follow.' },
      { lo: 1, hi: 3, key: 'Limited variation; limited complex language; often stilted. Few accurate sequences; errors often hinder and sometimes prevent meaning. Pronunciation inconsistent.', up: 'Link sentences, vary verbs and tenses, and fix the errors that stop the listener understanding.' },
      { lo: 4, hi: 6, key: 'Some variation, some repetitive complex or idiomatic language; some accurate sequences; errors sometimes hinder clarity. Pronunciation intelligible but sometimes inaccurate.', up: 'Use more kinds of complex language (subjunctive, passive, relatives), vary vocabulary, and cut the errors that hinder.' },
      { lo: 7, hi: 9, key: 'Frequent variation, including examples of complex and idiomatic language; accurate throughout most of the conversation; errors rarely hinder. Pronunciation mostly accurate.', up: 'Vary structures and vocabulary consistently, use different complex structures and idiom, and keep errors from hindering at all.' },
      { lo: 10, hi: 12, key: 'Consistent variation, including different complex structures and idiom; accurate throughout, immediately understandable; pronunciation accurate and authentic-sounding.', up: 'You are in the top band: keep the variety and the accuracy to the very end.' }
    ]
  };
  const SPEAK_AO1 = {
    id: 'ao1', name: 'AO1 · Interaction', max: 6,
    bands: [
      { lo: 0, hi: 0, key: 'Nothing rewardable.', up: 'Respond to the examiner.' },
      { lo: 1, hi: 2, key: 'Occasional spontaneity; frequent prompting and hesitation; development relies on the examiner; elicits views only occasionally and it may seem contrived.', up: 'Answer without waiting to be prompted, and ask the examiner for a view.' },
      { lo: 3, hi: 4, key: 'Spontaneous for extended sections; occasional prompting; frequently takes the lead; elicits views or checks understanding, though sometimes at the wrong moment.', up: 'Take the lead throughout, with minimal hesitation, and ask for views or check understanding at natural moments.' },
      { lo: 5, hi: 6, key: 'Spontaneous throughout, minimal hesitation; consistently takes the lead; elicits views and checks understanding naturally and appropriately at different points.', up: 'You are in the top band: keep the questions natural and spread through the conversation.' }
    ]
  };
  const TASKS = {
    essay: {
      title: 'Self-mark an essay (Paper 2, Sections B and C)',
      note: 'Each essay is marked on three grids: AO4 out of 20, AO3 range out of 20 and AO3 accuracy out of 10, so 50 marks. Two essays make 100 marks of the paper.',
      grids: [
        { id: 'ao4', name: 'AO4 · Critical and analytical response', max: 20, bands: [
          { lo: 0, hi: 0, key: 'Nothing rewardable.', up: 'Answer the question that was set, in Italian.' },
          { lo: 1, hi: 4, key: 'Limited focus on the question; simplistic justification; evidence only descriptive; cannot form arguments or draw conclusions.', up: 'Answer the question asked, give a reason for each point, and stop retelling the story.' },
          { lo: 5, hi: 8, key: 'Often loses focus; interpretation attempted but sometimes confused; evidence occasionally appropriate, often descriptive; arguments inconsistent; conclusions not fully linked.', up: 'Keep every paragraph on the question, pick evidence that proves the point, and end each paragraph by linking back to the question.' },
          { lo: 9, hi: 12, key: 'Relevant to particular aspects; some appropriate interpretations, sometimes justified by well-chosen evidence; logical arguments on some aspects; some points not explored; occasional loss of focus.', up: 'Explore every point (why, how, so what), justify each interpretation with precise evidence, and link your conclusions to your arguments.' },
          { lo: 13, hi: 16, key: 'Predominantly relevant; frequent critical analysis; some convincing interpretations, mostly justified with well-chosen evidence; generally detailed, logical arguments; conclusions mostly link together.', up: 'Make the interpretations convincing every time, justify all of them, and make the whole essay one argument with a thread through it.' },
          { lo: 17, hi: 20, key: 'Relevant throughout; convincing interpretations consistently justified with appropriately selected evidence; detailed, logical arguments and conclusions that consistently link.', up: 'You are in the top band: keep every paragraph relevant, justified and linked to the thesis.' }
        ] },
        { id: 'ao3r', name: 'AO3 · Range of grammatical structures and vocabulary', max: 20, bands: [
          { lo: 0, hi: 0, key: 'Nothing rewardable.', up: 'Write in Italian.' },
          { lo: 1, hi: 4, key: 'Limited variation, straightforward structures with much repetition; stilted; limited vocabulary; limited use of literary or cinematic terms.', up: 'Link sentences with conjunctions and use more than one tense and more than one verb for "show".' },
          { lo: 5, hi: 8, key: 'Occasional variation; mostly straightforward structures; infrequent complex language; mostly high-frequency vocabulary, often repetitive; occasional terminology.', up: 'Add recurring complex language (subjunctive, passive, relatives) and a bank of analytical verbs and terms.' },
          { lo: 9, hi: 12, key: 'Some variation, including some recurrent complex language; some articulate sections; some variation of vocabulary, not sustained; some terminology.', up: 'Sustain the variety through the whole essay, with different types of complex language and regular terminology.' },
          { lo: 13, hi: 16, key: 'Frequent variation, including different types of complex language; articulate for most of the essay; frequently varied vocabulary; frequent terminology.', up: 'Make the variation consistent in grammar, vocabulary and terminology, so every paragraph is articulate.' },
          { lo: 17, hi: 20, key: 'Consistent variation including complex language; consistently articulate; consistently varied vocabulary; consistent use of literary or cinematic terminology.', up: 'You are in the top band: keep the variety up to the last sentence.' }
        ] },
        { id: 'ao3a', name: 'AO3 · Accuracy of language', max: 10, bands: [
          { lo: 0, hi: 0, key: 'Nothing rewardable.', up: 'Write in Italian.' },
          { lo: 1, hi: 2, key: 'Limited accurate sequences, lapses in coherence; errors often prevent meaning.', up: 'Fix the errors that change the meaning: the wrong person of the verb, mother-tongue interference.' },
          { lo: 3, hi: 4, key: 'Some accurate sequences, some coherence; errors sometimes hinder clarity and occasionally prevent meaning.', up: 'Make whole sentences correct, especially tense formation and verb endings.' },
          { lo: 5, hi: 6, key: 'Frequent accurate sequences, generally coherent; errors occasionally hinder clarity.', up: 'Cut the errors that make the reader re-read.' },
          { lo: 7, hi: 8, key: 'Accurate throughout most of the essay, mostly coherent; errors rarely hinder clarity.', up: 'Make it accurate throughout, so that no error hinders clarity.' },
          { lo: 9, hi: 10, key: 'Accurate throughout, consistently coherent; any errors do not hinder clarity.', up: 'You are in the top band: check agreement and endings in the last minutes.' }
        ] }
      ]
    },
    task1: {
      title: 'Self-mark Task 1 (Paper 3, the stimulus card)',
      note: 'Task 1 is marked out of 30: AO4 out of 12, AO3 out of 12 and AO1 out of 6. Mark yourself on a recording, not from memory.',
      grids: [SPEAK_AO4, SPEAK_AO3, SPEAK_AO1]
    },
    task2: {
      title: 'Self-mark Task 2 (Paper 3, the research project)',
      note: 'Task 2 is marked out of 42: AO2 for the presentation (at most 2 minutes) out of 12, then AO4 out of 12, AO3 out of 12 and AO1 out of 6 for the discussion.',
      grids: [
        { id: 'ao2', name: 'AO2 · Presentation: responding to written sources', max: 12, bands: [
          { lo: 0, hi: 0, key: 'Nothing rewardable.', up: 'Name at least two written sources and summarise them.' },
          { lo: 1, hi: 3, key: 'Limited reference to named sources; generalised comments, not the authors\' main points; personal response with limited justification. A single source: at most 3 marks.', up: 'Name at least two Italian written sources and give each author\'s main points.' },
          { lo: 4, hi: 6, key: 'Refers to named sources but unclear or uneven; mostly relevant personal response, occasionally justified.', up: 'Cover both sources evenly and justify your personal response.' },
          { lo: 7, hi: 9, key: 'Mostly clear summary of named sources; generally clear outline of the authors\' main points; relevant personal response with some justification.', up: 'Make the summary and the outline of main points clear throughout, and make your response convincing.' },
          { lo: 10, hi: 12, key: 'Clear summary of named sources; clear outline of authors\' main points; convincing personal response with clear justification.', up: 'You are in the top band: keep it clear, within the 2 minutes.' }
        ] },
        SPEAK_AO4, SPEAK_AO3, SPEAK_AO1
      ]
    }
  };
  const START = { essay: [3, 3, 3], task1: [2, 2, 2], task2: [2, 2, 2, 2] };

  function sum(a) { return a.reduce(function (s, x) { return s + x; }, 0); }
  function position(v, b) {
    if (b.hi === b.lo) return '';
    const f = (v - b.lo) / (b.hi - b.lo);
    return f <= 0.25 ? 'bottom of the band' : f >= 0.75 ? 'top of the band' : 'middle of the band';
  }
  function bandLabel(b) { return b.lo === b.hi ? String(b.lo) : b.lo + '–' + b.hi; }

  W.register('ita-grid', function (el, opts) {
    const wanted = String((opts && opts.task) || 'essay').trim().toLowerCase();
    const known = Object.prototype.hasOwnProperty.call(TASKS, wanted);
    const taskId = known ? wanted : 'essay';
    const T = TASKS[taskId];
    const title = (opts && opts.title) ? String(opts.title) : T.title;
    const { body } = W.frame(el, title, 'Choose a band for each grid, then a mark inside it');
    if (!known) body.appendChild(W.h('div', { class: 'w-err', text: 'Unknown task "' + wanted + '": showing the essay grids. Use data-task="essay", "task1" or "task2".' }));
    body.appendChild(W.h('div', { class: 'w-note', text: T.note }));

    const maxTotal = sum(T.grids.map(function (g) { return g.max; }));
    const state = T.grids.map(function (g, i) {
      const bi = Math.min(START[taskId][i], g.bands.length - 1);
      return { band: bi, mark: g.bands[bi].lo + Math.floor((g.bands[bi].hi - g.bands[bi].lo) / 2) };
    });
    const total = W.stat('Your total', true);
    const totalPct = W.stat('Share of the marks');
    const readout = W.readout(T.grids.map(function (g) { return [g.id, g.name + ' (/' + g.max + ')']; }));
    const views = [];

    function refresh() {
      const marks = state.map(function (s) { return s.mark; });
      const t = sum(marks);
      total.set(t + ' / ' + maxTotal);
      totalPct.set(Math.round(t * 100 / maxTotal) + '%');
      T.grids.forEach(function (g, i) {
        const b = g.bands[state[i].band];
        readout.set(g.id, 'band ' + bandLabel(b).replace('–', '⁠–⁠') + ', mark ' + state[i].mark);
      });
    }

    T.grids.forEach(function (g, gi) {
      const sec = W.h('div', { style: { margin: '14px 0 0', paddingTop: '10px', borderTop: '1px solid var(--rule)' } });
      sec.appendChild(W.h('div', { class: 'w-lab', style: { fontWeight: '600' }, text: g.name + ' · out of ' + g.max }));
      const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': g.name + ': choose a band', style: { flexWrap: 'wrap' } });
      const buttons = g.bands.map(function (b, bi) {
        const btn = W.h('button', { class: 'w-tab', type: 'button', text: bandLabel(b), 'aria-pressed': 'false', 'aria-label': 'Band ' + bandLabel(b) });
        btn.onclick = function () { chooseBand(bi); };
        tabs.appendChild(btn);
        return btn;
      });
      sec.appendChild(tabs);
      const key = W.h('p', { style: { margin: '8px 0 4px' } });
      const sliderId = W.uid('itg');
      const out = W.h('span', { 'aria-live': 'polite', style: { minWidth: '9em' } });
      const range = W.h('input', { type: 'range', id: sliderId, min: '0', max: '0', step: '1', value: '0', style: { flex: '1 1 140px' } });
      const lab = W.h('label', { for: sliderId, class: 'w-lab', text: 'Mark inside the band' });
      const rangeRow = W.h('div', { class: 'w-row', style: { alignItems: 'center', gap: '10px' } }, lab, range, out);
      const up = W.h('p', { class: 'w-note', style: { margin: '4px 0 0' } });
      sec.appendChild(key); sec.appendChild(rangeRow); sec.appendChild(up);
      body.appendChild(sec);

      function show() {
        const s = state[gi];
        const b = g.bands[s.band];
        buttons.forEach(function (btn, bi) {
          btn.setAttribute('aria-pressed', bi === s.band ? 'true' : 'false');
          btn.textContent = bandLabel(g.bands[bi]) + (bi === s.band ? ' ✓' : '');
        });
        key.textContent = 'Band ' + bandLabel(b) + ': ' + b.key;
        range.min = String(b.lo); range.max = String(b.hi);
        range.value = String(s.mark);
        rangeRow.style.display = b.lo === b.hi ? 'none' : '';
        out.textContent = s.mark + ' / ' + g.max + (position(s.mark, b) ? ' (' + position(s.mark, b) + ')' : '');
        up.textContent = (s.band < g.bands.length - 1 ? 'To move up to ' + bandLabel(g.bands[s.band + 1]) + ': ' : '') + b.up;
      }
      function chooseBand(bi) {
        const b = g.bands[bi];
        state[gi].band = bi;
        state[gi].mark = b.lo + Math.floor((b.hi - b.lo) / 2);
        show(); refresh();
        buttons[bi].focus();
      }
      range.oninput = function () {
        const v = parseInt(range.value, 10);
        const b = g.bands[state[gi].band];
        state[gi].mark = isNaN(v) ? b.lo : Math.max(b.lo, Math.min(b.hi, v));
        out.textContent = state[gi].mark + ' / ' + g.max + (position(state[gi].mark, b) ? ' (' + position(state[gi].mark, b) + ')' : '');
        refresh();
      };
      views.push(show);
      show();
    });

    const sumRow = W.h('div', { style: { marginTop: '14px', paddingTop: '10px', borderTop: '1px solid var(--rule)' } });
    body.appendChild(sumRow);
    sumRow.appendChild(W.h('div', { class: 'w-out' }, total.el, totalPct.el));
    sumRow.appendChild(readout.el);
    const reset = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Start again', style: { marginTop: '8px' } });
    reset.onclick = function () {
      T.grids.forEach(function (g, i) {
        const bi = Math.min(START[taskId][i], g.bands.length - 1);
        state[i].band = bi;
        state[i].mark = g.bands[bi].lo + Math.floor((g.bands[bi].hi - g.bands[bi].lo) / 2);
      });
      views.forEach(function (v) { v(); });
      refresh();
    };
    sumRow.appendChild(reset);
    body.appendChild(W.h('div', { class: 'w-note', text: 'Real examiners use best fit: they choose the band that matches the whole answer, then a mark inside it by how securely the descriptors are met. The wording here is a short paraphrase of Pearson\'s grids; be honest, and ask a teacher to mark a sample too. Try: choose the band that fits your answer on every grid, then read the "to move up" line.' }));
    refresh();
  });
})();

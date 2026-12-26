/* lang-annotate: annotation trainer. <div class="widget" data-w="lang-annotate" data-set="ferry"></div>
   Reader picks a phrase in a passage, then the accurate feature name, then the comment that would earn most.
   Sets live in window.LangAnnotate (this file, or widgets/lang-annotate-<set>.js added by another package):
   { title, passage: 'text with [[key|phrase]] marks', items: { key: { features: [[text, ok, why] x3], comments: [[text, ok, why] x3] } } } */
(function () {
  'use strict';
  const SETS = window.LangAnnotate = window.LangAnnotate || {};

  SETS.ferry = {
    title: 'Text A, paragraphs 3, 5 and 6',
    passage: 'There is no airport. There is no bridge. Twice in the past twenty years the mainland has offered to build one, and twice the islanders have [[vote|thanked the engineers warmly, fed them soup, and voted no]]. … [[ask|What do you do here?]] It\'s the question I\'m asked most often, usually by people holding a phone. The honest answer is: less. … Here the Atlantic, which has had two thousand miles to practise, throws itself at the rock [[sea|with a sound like furniture being moved in heaven]]. … It rains sideways. [[rain|It rains with intent.]] … She considers the grey sea, the grey sky and [[grey|the small grey visitor dripping beside her]].',
    items: {
      vote: {
        features: [
          ['A list of three verb phrases', true, 'Yes: thanked, fed and voted share one subject, the islanders.'],
          ['A list of three adjectives', false, 'Thanked, fed and voted are verbs. Only warmly describes, and it is an adverb.'],
          ['A rhetorical question', false, 'There is no question here.']],
        comments: [
          ['The list of three makes it memorable.', false, 'True of almost any list of three. What does this one do?'],
          ['Two generous actions lead us to expect agreement, so the blunt refusal at the end is funny and shows a community that is kind but cannot be moved.', true, 'This follows the order of the list and says what it shows about these people.'],
          ['It tells us that the islanders do not want a bridge.', false, 'This retells the content. The marks are for how it is said.']]
      },
      ask: {
        features: [
          ['A rhetorical question', false, 'A rhetorical question is left unanswered. This one is answered two sentences later: less.'],
          ['Hypophora: a question the writer goes on to answer', true, 'Yes: the reply, less, soon follows.'],
          ['A tag question', false, 'A tag question is added to a statement, as in: it is late, isn\'t it?']],
        comments: [
          ['It makes the reader think.', false, 'Any question could do that. Think about what?'],
          ['It engages the reader and creates a friendly tone.', false, 'Closer, but it would fit thousands of texts.'],
          ['It voices the busy tourist\'s doubt so that the one-word answer can overturn it, turning a lack of things to do into the attraction.', true, 'This says whose voice it is and why the answer matters to the argument.']]
      },
      sea: {
        features: [
          ['A metaphor', false, 'The word like makes the comparison openly, so it is a simile.'],
          ['A simile', true, 'Yes: like introduces the comparison.'],
          ['Alliteration', false, 'No repeated opening sound stands out here.']],
        comments: [
          ['The homely image makes something huge sound close and slightly comic, which suits a writer who avoids the grand praise of a brochure.', true, 'It explains the choice of furniture and links it to the genre.'],
          ['It helps the reader to imagine the sound of the sea.', false, 'Every sound image does that. Why furniture? Why heaven?'],
          ['It shows that the sea is loud and dangerous.', false, 'Loud, yes. But moving furniture is a nuisance more than a danger, so this misses the tone.']]
      },
      rain: {
        features: [
          ['Personification, in a sentence that repeats the previous opening', true, 'Yes: intent belongs to people, and It rains is repeated (anaphora).'],
          ['Onomatopoeia', false, 'None of these words imitates a sound.'],
          ['A complex sentence', false, 'There is one clause only, so the sentence is simple.']],
        comments: [
          ['The short sentence emphasises the rain.', false, 'Emphasis of what about the rain?'],
          ['It creates a sad atmosphere because rain is miserable.', false, 'The tone is comic. Check the mood before you name the effect.'],
          ['Giving the weather a motive turns an ordinary shower into a comic opponent, and reminds the visitor who is in charge.', true, 'It examines the word intent and connects it to the idea of the whole article.']]
      },
      grey: {
        features: [
          ['A noun phrase that refers to the narrator in the third person', true, 'Yes: the visitor is the narrator, seen from outside.'],
          ['A second-person address to the reader', false, 'There is no you here.'],
          ['A proper noun', false, 'Visitor is a common noun.']],
        comments: [
          ['It describes the weather and the visitor.', false, 'This only says what the words refer to.'],
          ['The narrator becomes the last and smallest item in a list of grey things, so self-importance is washed away just before Una\'s reply.', true, 'It uses the position in the list, the repeated adjective and what comes next.'],
          ['The repetition of grey is effective.', false, 'Effective is a verdict without a reason.']]
      }
    }
  };

  function parse(s) {
    return String(s).split(/(\[\[[^\]]+\]\])/).filter(Boolean).map(function (p) {
      const m = /^\[\[([^|\]]+)\|([^\]]+)\]\]$/.exec(p);
      return m ? { key: m[1], text: m[2] } : { text: p };
    });
  }

  W.register('lang-annotate', function (el, opts) {
    const h = W.h, set = SETS[opts.set || 'ferry'];
    const { body } = W.frame(el, 'Annotation trainer', 'Name the feature, then choose the comment that would earn most');
    if (!set) { body.append(h('p', { class: 'w-err', text: 'There is no passage called "' + opts.set + '".' })); return; }

    const keys = Object.keys(set.items), done = {}, btns = {};

    body.append(h('p', { class: 'w-lab', text: set.title }));
    const para = h('p', { style: { lineHeight: '2', margin: '0 0 12px' } });
    parse(set.passage).forEach(function (part) {
      if (!part.key || !set.items[part.key]) { para.append(part.text); return; }
      const n = keys.indexOf(part.key) + 1;
      const span = h('span', { style: { borderBottom: '2px solid var(--rule)', paddingBottom: '1px' } });
      span.textContent = part.text;
      const b = h('button', {
        type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': 'false', 'aria-label': 'Phrase ' + n + ': ' + part.text,
        style: { minWidth: '30px', padding: '2px 8px', margin: '0 5px 0 0' },
        onclick: function () { open(part.key); }
      });
      b.textContent = String(n);
      btns[part.key] = { b: b, span: span, n: n };
      para.append(b, span);
    });
    body.append(para);

    const work = h('div', {}), score = W.stat('Right first time', true);
    body.append(work, h('div', { class: 'w-out' }, score.el));
    const note = h('p', { class: 'w-note', text: 'Choose a numbered phrase. A comment earns more when it could not be used about any other text.' });
    body.append(note);

    function tally() {
      const first = keys.reduce(function (t, k) { return t + (done[k] ? done[k].first : 0); }, 0);
      score.set(first + ' of ' + keys.length * 2);
    }

    // one question: a group of buttons that stay in place, with a line of feedback under them
    function question(label, options, key, stage, after) {
      const out = h('p', { 'aria-live': 'polite', style: { margin: '6px 0 12px', minHeight: '1.4em' } });
      let tries = 0, solved = false;
      const list = options.map(function (o) {
        const b = h('button', { type: 'button', class: 'btn btn-sec', 'aria-pressed': 'false', style: { display: 'block', width: '100%', textAlign: 'left', whiteSpace: 'normal', margin: '0 0 6px' } });
        b.textContent = o[0];
        b.addEventListener('click', function () {
          // after the right answer the others still say why they are wrong, without changing the score
          if (!solved) tries++;
          b.setAttribute('aria-pressed', 'true');
          b.textContent = (o[1] ? '✓ ' : '✗ ') + o[0];
          b.style.borderColor = o[1] ? 'var(--ok)' : 'var(--red)';
          out.textContent = (o[1] ? 'Right. ' : 'Not this one. ') + o[2];
          if (o[1] && !solved) {
            solved = true;
            if (!done[key][stage]) { done[key][stage] = true; if (tries === 1) done[key].first++; }
            tally();
            after();
          }
        });
        return b;
      });
      const id = W.uid('q');
      return h('div', { role: 'group', 'aria-labelledby': id }, h('p', { id: id, class: 'w-lab', style: { margin: '0 0 6px' }, text: label }), list, out);
    }

    function open(key) {
      const item = set.items[key];
      done[key] = done[key] || { first: 0 };
      keys.forEach(function (k) {
        if (!btns[k]) return;
        const on = k === key;
        btns[k].b.setAttribute('aria-pressed', String(on));
        btns[k].b.style.borderColor = on ? 'var(--sc)' : '';
        btns[k].span.style.borderBottom = on ? '3px solid var(--sc)' : '2px solid var(--rule)';
        btns[k].span.style.fontWeight = on ? '600' : '';
      });
      work.replaceChildren(question('Phrase ' + (keys.indexOf(key) + 1) + ': what is it?', item.features, key, 'a', function () {
        work.append(question('Which comment would earn most?', item.comments, key, 'b', function () {
          if (btns[key]) {
            btns[key].b.textContent = '✓ ' + btns[key].n;
            btns[key].b.setAttribute('aria-label', 'Phrase ' + btns[key].n + ', done: ' + btns[key].span.textContent);
          }
          const left = keys.filter(function (k) { return !done[k] || !done[k].b; }).length;
          note.textContent = left ? left + (left === 1 ? ' phrase' : ' phrases') + ' left.' : 'All done. Now write one of these comments out in full, in your own words, with its quotation.';
        }));
      }));
    }

    tally();
    if (keys.length) open(keys[0]);
  });
})();

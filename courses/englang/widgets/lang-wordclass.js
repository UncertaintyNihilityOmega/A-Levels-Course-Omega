/* lang-wordclass: name the class of each word. <div class="widget" data-w="lang-wordclass" data-set="basics|advert|same"></div>
   Six sentences a set. Pick a word, then a class. A wrong class gives a test to try; after two misses on a word, a
   "Show me" button. Each sentence is a list of [word (with its punctuation), class, reason]. */
(function () {
  'use strict';
  const CLASSES = ['noun', 'verb', 'adjective', 'adverb', 'pronoun', 'determiner', 'preposition', 'conjunction', 'auxiliary'];
  const TESTS = {
    noun: 'Noun test: could it follow “the” here, or be counted or made plural?',
    verb: 'Verb test: in this sentence, does it show time, or could it follow “will”?',
    adjective: 'Adjective test: does it describe a noun, and could “very” stand before it?',
    adverb: 'Adverb test: does it say how, when, where or how much, or comment on the whole sentence?',
    pronoun: 'Pronoun test: does it stand alone in place of a noun, with no noun after it?',
    determiner: 'Determiner test: does it stand before a noun to say which one, or how many?',
    preposition: 'Preposition test: is it followed by a noun or pronoun, linking it to the rest?',
    conjunction: 'Conjunction test: does it join two words or two clauses?',
    auxiliary: 'Auxiliary test: is there a main verb after it that it is helping?'
  };

  const SETS = {
    basics: {
      title: 'Everyday sentences',
      items: [
        [['The', 'determiner', '“The” stands before a noun and says which one.'], ['old', 'adjective', 'It describes “dog” and could take “very”.'], ['dog', 'noun', 'It follows “the” and could be plural.'], ['slept', 'verb', 'It shows time: the past of “sleep”.'], ['on', 'preposition', 'It links “the warm step” to the sleeping.'], ['the', 'determiner', 'It points out which step.'], ['warm', 'adjective', 'It describes “step” and could be “warmer”.'], ['step.', 'noun', 'It follows “the warm” and could be plural.']],
        [['She', 'pronoun', 'It stands in for a person’s name.'], ['quietly', 'adverb', 'It tells how she opened it, and it can move.'], ['opened', 'verb', 'It has the past ending “-ed”.'], ['a', 'determiner', 'It introduces a new letter.'], ['letter', 'noun', 'It follows “a”.'], ['from', 'preposition', 'It shows where the letter came from and is followed by a noun phrase.'], ['her', 'determiner', 'It stands before “uncle” and shows whose.'], ['uncle.', 'noun', 'It follows “her” and could be plural.']],
        [['We', 'pronoun', 'It stands in for a group of people.'], ['will', 'auxiliary', 'It helps the main verb “leave”.'], ['leave', 'verb', 'It is the main verb and follows “will”.'], ['early', 'adverb', 'It tells when.'], ['because', 'conjunction', 'It joins a reason to the main clause.'], ['the', 'determiner', 'It stands before “roads”.'], ['roads', 'noun', 'It has a plural “-s”.'], ['are', 'verb', 'It is the only verb in its clause, linking “roads” to “icy”.'], ['icy.', 'adjective', 'It describes the roads, after “are”.']],
        [['Honesty', 'noun', 'An abstract noun: it ends in “-y” and can be the subject.'], ['and', 'conjunction', 'It joins two nouns as equals.'], ['patience', 'noun', 'An abstract noun ending in “-ce”.'], ['are', 'verb', 'It is the only verb, linking the nouns to “rare”.'], ['rare', 'adjective', 'It describes them, and could take “very”.'], ['in', 'preposition', 'It is followed by a noun phrase saying where.'], ['these', 'determiner', 'It stands before a noun and points.'], ['offices.', 'noun', 'It has a plural “-s”.']],
        [['They', 'pronoun', 'It stands in for a group.'], ['have', 'auxiliary', 'It helps the main verb “seen”.'], ['never', 'adverb', 'It tells how often.'], ['seen', 'verb', 'The main verb, a past participle after “have”.'], ['a', 'determiner', 'It stands before the noun phrase.'], ['very', 'adverb', 'It turns up the adjective “strange”.'], ['strange', 'adjective', 'It describes “bird”.'], ['bird.', 'noun', 'It follows “a” and could be plural.']],
        [['If', 'conjunction', 'It makes the first clause a condition.'], ['it', 'pronoun', 'An empty “it” used for weather.'], ['rains,', 'verb', 'It takes the present “-s”.'], ['we', 'pronoun', 'It stands in for a group.'], ['can', 'auxiliary', 'A modal helping “play”.'], ['play', 'verb', 'The main verb.'], ['cards', 'noun', 'It is what is played and is plural.'], ['under', 'preposition', 'It is followed by “the stairs”, saying where.'], ['the', 'determiner', 'It stands before “stairs”.'], ['stairs.', 'noun', 'It follows “the” and is plural.']]
      ]
    },
    advert: {
      title: 'Lines from adverts',
      items: [
        [['Pack', 'verb', 'An instruction: it could become “packed”.'], ['your', 'determiner', 'It stands before “bag” and shows whose.'], ['bag', 'noun', 'It follows “your” and could be plural.'], ['and', 'conjunction', 'It joins two instructions.'], ['chase', 'verb', 'A second instruction.'], ['the', 'determiner', 'It stands before “morning”.'], ['morning.', 'noun', 'It follows “the”.']],
        [['Our', 'determiner', 'It stands before the noun phrase and shows whose.'], ['new', 'adjective', 'It describes “bottle”.'], ['bottle', 'noun', 'It is the subject and could be plural.'], ['keeps', 'verb', 'It takes the present “-s”.'], ['every', 'determiner', 'It says how many, before “drink”.'], ['drink', 'noun', 'Here it follows “every”, so it is a thing.'], ['beautifully', 'adverb', 'It turns up the adjective “cold”.'], ['cold.', 'adjective', 'It describes the drink, and could be “colder”.']],
        [['You', 'pronoun', 'It stands for the reader.'], ['will', 'auxiliary', 'A modal helping “love”.'], ['love', 'verb', 'The main verb after “will”.'], ['this', 'determiner', 'It stands before a noun phrase, so it is not a pronoun here.'], ['soft,', 'adjective', 'It describes “blanket”.'], ['generous', 'adjective', 'It also describes “blanket”.'], ['blanket.', 'noun', 'It is the head of the phrase.']],
        [['Frankly,', 'adverb', 'A sentence adverb: it gives the speaker’s attitude.'], ['nothing', 'pronoun', 'It stands alone in place of a noun.'], ['cleans', 'verb', 'It takes the present “-s”.'], ['your', 'determiner', 'It stands before “kitchen”.'], ['kitchen', 'noun', 'It follows “your”.'], ['so', 'adverb', 'It turns up the adverb “quickly”.'], ['quickly.', 'adverb', 'It tells how.']],
        [['Book', 'verb', 'An instruction here, not the noun: it could become “booked”.'], ['now,', 'adverb', 'It tells when.'], ['because', 'conjunction', 'It joins a reason to the order.'], ['these', 'determiner', 'It points to a noun.'], ['bargains', 'noun', 'It has a plural “-s”.'], ['will', 'auxiliary', 'A modal helping “vanish”.'], ['vanish', 'verb', 'The main verb.'], ['on', 'preposition', 'It is followed by “Friday”, saying when.'], ['Friday.', 'noun', 'A proper noun with a capital.']],
        [['We', 'pronoun', 'It stands for the company.'], ['bake', 'verb', 'It could be “baked”.'], ['honest', 'adjective', 'It describes “bread”.'], ['bread', 'noun', 'A non-count noun: “some bread”.'], ['for', 'preposition', 'It is followed by “people”.'], ['people', 'noun', 'A plural with no “-s”.'], ['who', 'pronoun', 'A relative pronoun standing for “people”.'], ['care.', 'verb', 'It could be “cared”.']]
      ]
    },
    same: {
      title: 'One word, several classes: watch “round”',
      items: [
        [['The', 'determiner', 'It stands before “baker”.'], ['baker', 'noun', 'It follows “the”.'], ['sells', 'verb', 'It takes the present “-s”.'], ['a', 'determiner', 'It stands before “round”.'], ['round', 'noun', 'It follows “a” and could be plural: “two rounds”.'], ['of', 'preposition', 'It is followed by “toast”.'], ['toast', 'noun', 'A non-count noun.'], ['for', 'preposition', 'It is followed by a noun phrase.'], ['one', 'determiner', 'It says how many.'], ['pound.', 'noun', 'It could be plural.']],
        [['We', 'pronoun', 'It stands for a group.'], ['sat', 'verb', 'The past of “sit”.'], ['at', 'preposition', 'It is followed by “a round table”.'], ['a', 'determiner', 'It introduces the table.'], ['round', 'adjective', 'It stands before a noun and could take “very”.'], ['table', 'noun', 'It is the head of the phrase.'], ['in', 'preposition', 'It is followed by “the corner”.'], ['the', 'determiner', 'It stands before “corner”.'], ['corner.', 'noun', 'It follows “the”.']],
        [['The', 'determiner', 'It stands before “cyclists”.'], ['cyclists', 'noun', 'It has a plural “-s”.'], ['round', 'verb', 'It is the only verb here: “the cyclists rounded”.'], ['the', 'determiner', 'It stands before “final bend”.'], ['final', 'adjective', 'It describes “bend”.'], ['bend', 'noun', 'It follows “the final”.'], ['at', 'preposition', 'It is followed by “speed”.'], ['speed.', 'noun', 'A non-count noun after “at”.']],
        [['Our', 'determiner', 'It shows whose.'], ['neighbours', 'noun', 'It has a plural “-s”.'], ['walk', 'verb', 'It is the action.'], ['round', 'preposition', 'It is followed by “the lake” and links it to the walking.'], ['the', 'determiner', 'It stands before “lake”.'], ['lake', 'noun', 'It follows “the”.'], ['every', 'determiner', 'It says how many.'], ['evening.', 'noun', 'It follows “every”.']],
        [['Do', 'auxiliary', 'It helps the main verb “come” to make a warm request.'], ['come', 'verb', 'The main verb.'], ['round', 'adverb', 'No noun follows it: it says where.'], ['later', 'adverb', 'It tells when.'], ['if', 'conjunction', 'It starts a condition.'], ['you', 'pronoun', 'It stands for the listener.'], ['are', 'verb', 'The only verb in its clause.'], ['free.', 'adjective', 'It describes “you” after “are”.']],
        [['The', 'determiner', 'It stands before “boxer”.'], ['boxer', 'noun', 'It follows “the”.'], ['won', 'verb', 'The past of “win”.'], ['the', 'determiner', 'It stands before “last round”.'], ['last', 'adjective', 'It describes “round”.'], ['round', 'noun', 'It follows “the last” and could be plural.'], ['with', 'preposition', 'It is followed by “ease”.'], ['ease.', 'noun', 'A non-count noun after “with”.']]
      ]
    }
  };

  function bare(w) { return w.replace(/[^A-Za-z’']/g, ''); }

  W.register('lang-wordclass', function (el, opts) {
    const h = W.h, set = SETS[opts.set || 'basics'];
    const { body } = W.frame(el, 'Word-class trainer', 'Choose a word, then choose its class');
    if (!set) { body.append(h('p', { class: 'w-err', text: 'There is no set called “' + opts.set + '”. Try basics, advert or same.' })); return; }

    let n = 0, sel = 0, state = [], right = 0, answered = 0;
    const count = h('p', { class: 'w-lab', style: { margin: '0 0 6px' } });
    const words = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Words of the sentence', style: { gap: '6px', alignItems: 'flex-start', margin: '0 0 12px' } });
    const picks = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Word classes', style: { gap: '6px', margin: '0 0 10px' } });
    const out = h('p', { 'aria-live': 'polite', style: { margin: '0 0 10px', minHeight: '3em' } });
    const show = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Show me', onclick: function () { reveal(); } });
    const next = h('button', { type: 'button', class: 'btn btn-sm', onclick: function () { move(); } });
    const score = W.stat('Right first time', true);
    const actions = h('div', { class: 'w-row', style: { gap: '8px', margin: '0 0 10px' } }, next, show);
    const wbtns = [], cbtns = [];

    CLASSES.forEach(function (c) {
      const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: c, onclick: function () { choose(c); } });
      cbtns.push(b);
      picks.append(b);
    });
    body.append(h('p', { class: 'w-lab', text: set.title }), count, words, picks, out, actions, h('div', { class: 'w-out' }, score.el),
      h('p', { class: 'w-note', text: 'Try the tests on the word in its sentence: position, ending, what it can stand next to.' }));

    function tally() { score.set(right + ' of ' + answered + (answered === 1 ? ' word' : ' words')); }

    function paint() {
      wbtns.forEach(function (b, i) {
        const s = state[i], w = set.items[n][i];
        b.setAttribute('aria-pressed', String(i === sel));
        b.style.borderColor = i === sel ? 'var(--sc)' : '';
        b.style.borderWidth = i === sel ? '3px' : '';
        b.replaceChildren(h('span', { text: w[0], style: { display: 'block', fontWeight: i === sel ? '700' : '' } }),
          h('span', { text: s.done ? w[1] + (s.shown ? ' (shown)' : ' ✓') : '·', style: { display: 'block', fontSize: '.72em', color: 'var(--ink-2)' }, 'aria-hidden': s.done ? null : 'true' }));
        b.setAttribute('aria-label', bare(w[0]) + (s.done ? ', ' + w[1] + (s.shown ? ', shown' : ', correct') : ', not named yet'));
      });
      const s = state[sel];
      show.style.display = !s.done && s.misses >= 2 ? '' : 'none';
      next.textContent = n === set.items.length - 1 ? 'Start again' : 'Next sentence';
      count.textContent = 'Sentence ' + (n + 1) + ' of ' + set.items.length;
    }

    function pick(i) {
      sel = i;
      const w = set.items[n][i], s = state[i];
      out.textContent = s.done ? '“' + bare(w[0]) + '” is a' + (/^[aeiou]/.test(w[1]) ? 'n ' : ' ') + w[1] + '. ' + w[2] : 'What class is “' + bare(w[0]) + '” in this sentence?';
      paint();
    }

    function choose(c) {
      const w = set.items[n][sel], s = state[sel];
      if (s.done) { out.textContent = 'You have named “' + bare(w[0]) + '” already: ' + w[1] + '. Choose another word.'; return; }
      if (c === w[1]) {
        s.done = true;
        answered++;
        if (s.misses === 0) right++;
        out.textContent = '✓ Yes, ' + c + '. ' + w[2];
      } else {
        s.misses++;
        out.textContent = '✗ Not ' + c + ' here. ' + TESTS[c] + (s.misses >= 2 ? ' You can also press Show me.' : '');
      }
      tally();
      paint();
      if (state.every(function (x) { return x.done; })) out.textContent += ' Every word in this sentence is named.';
    }

    function reveal() {
      const w = set.items[n][sel], s = state[sel];
      if (s.done) return;
      s.done = true; s.shown = true; answered++;
      tally();
      out.textContent = '“' + bare(w[0]) + '” is a' + (/^[aeiou]/.test(w[1]) ? 'n ' : ' ') + w[1] + '. ' + w[2];
      wbtns[sel].focus();
      paint();
    }

    function load() {
      state = set.items[n].map(function () { return { done: false, shown: false, misses: 0 }; });
      sel = 0;
      wbtns.length = 0;
      words.replaceChildren();
      set.items[n].forEach(function (w, i) {
        const b = h('button', { type: 'button', class: 'btn btn-sec', style: { display: 'inline-flex', flexDirection: 'column', alignItems: 'center', padding: '4px 10px', textAlign: 'center', lineHeight: '1.3' }, onclick: function () { pick(i); } });
        wbtns.push(b);
        words.append(b);
      });
      pick(0);
    }

    function move() {
      if (n === set.items.length - 1) { n = 0; right = 0; answered = 0; tally(); } else n++;
      load();
      out.textContent = 'New sentence. ' + out.textContent;
      wbtns[0].focus();
    }

    tally();
    load();
  });
})();

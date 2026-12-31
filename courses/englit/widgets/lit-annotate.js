/* lit-annotate: an annotation trainer. Choose a marked phrase, say what you notice, then pick the comment that earns most.
   Sets live in window.LitAnnotate. Another file (widgets/lit-annotate-<set>.js) only adds a set:
     (window.LitAnnotate = window.LitAnnotate || {}).name = { title, source, passage, items };
   passage: text with [[key|phrase]] marks; \n ends a verse line (a blank line between stanzas); keep a marked phrase short and on one line.
   items: { key: { look: [[text, ok, why] ×3], effect: [[text, ok, why] ×3] } } with exactly one ok in each list.
   The page shows the options in its own fixed order, so the right answer may be written first here. */
(function () {
  'use strict';
  const SETS = window.LitAnnotate = window.LitAnnotate || {};

  SETS.poe = SETS.poe || {
    title: 'The old man’s eye',
    source: 'Edgar Allan Poe, “The Tell-Tale Heart”, second paragraph',
    passage: 'It is impossible to say how first the idea entered my brain; but once conceived, it haunted me day and night. ' +
      '[[object|Object there was none]]. Passion there was none. [[loved|I loved the old man]]. He had never wronged me. He had never given me insult. ' +
      'For his gold I had no desire. [[think|I think it was his eye]]! yes, it was this! He had [[vulture|the eye of a vulture]]—a pale blue eye, with a film over it. ' +
      'Whenever it fell upon me, my blood ran cold; and so by degrees—very gradually—I made up my mind to take the life of the old man, and thus ' +
      '[[rid|rid myself of the eye]] forever.',
    items: {
      object: {
        look: [
          ['The word order is turned round: the thing comes first and the “no” comes last.', true, 'Everyday order would be “There was no object”. Turning it round makes the sentence sound formal, like a point ticked off a list. “Object” here means purpose or aim.'],
          ['He is talking about a thing, an object, that is missing from the room.', false, 'Here “object” means a purpose or reason for doing something. Old meanings are worth checking.'],
          ['The sentence is a question to the reader.', false, 'It ends with a full stop and states something flatly. The questions are in the first paragraph.']
        ],
        effect: [
          ['This is a very effective sentence that engages the reader.', false, 'True or not, it could be said of any sentence. It names no effect.'],
          ['The narrator says that he had no reason for what he did.', false, 'This retells the sentence in other words. It is a paraphrase, level 1.'],
          ['The stiff, reversed order makes him sound like a lawyer ruling out motives one by one, so the careful logic serves a deed that he says has no reason.', true, 'It links a choice (word order) to a tone, and the tone to what is disturbing about him.']
        ]
      },
      loved: {
        look: [
          ['A very short, plain sentence that states a strong feeling.', true, 'Five one-syllable words, with no explanation and no hesitation.'],
          ['A metaphor for how close the two men are.', false, 'Nothing is compared with anything. The words mean just what they say.'],
          ['A long sentence with many details about the old man.', false, 'It is one of the shortest sentences in the paragraph and gives no detail.']
        ],
        effect: [
          ['We learn that the narrator loved the old man.', false, 'This repeats the sentence. It adds nothing that the reader did not already have.'],
          ['Placed inside an account of a killing, the simple statement is shocking: it is said as flatly as the list of motives around it, so we cannot tell what “love” means to him.', true, 'It uses position and tone, and it is honest about what stays uncertain.'],
          ['The sentence shows that love is an important theme.', false, 'It names a subject and stops. What does the story do with it here?']
        ]
      },
      think: {
        look: [
          ['He begins with doubt (“I think”) and jumps at once to certainty, with two exclamations.', true, 'The small word “yes” answers himself, as if he has just found the reason while speaking.'],
          ['He has known the reason from the start and states it calmly.', false, '“I think” and the sudden “yes” show someone searching, and the exclamation marks are not calm.'],
          ['Someone else in the room tells him the reason.', false, 'There is only one voice. He is answering himself.']
        ],
        effect: [
          ['The punctuation makes the text more interesting to read.', false, 'It praises without saying what the marks do.'],
          ['He decides that the old man’s eye was the reason.', false, 'This is what happens, not how it is written or why it matters.'],
          ['We watch him invent his motive as he talks: the leap from “I think” to “yes, it was this!” suggests that the certainty comes from excitement, not from memory.', true, 'It follows the movement of the words and draws a careful conclusion from it (“suggests”).']
        ]
      },
      vulture: {
        look: [
          ['The eye is called a vulture’s: a bird that feeds on dead bodies.', true, 'The comparison brings death into the description before any deed is done.'],
          ['The old man keeps a vulture as a pet.', false, '“The eye of a vulture” describes his eye. It is a comparison, not a real bird.'],
          ['The colour of the eye is warm and bright.', false, 'The words are “pale”, “blue” and “film”: cold and clouded.']
        ],
        effect: [
          ['It is a vivid description which paints a picture.', false, 'It could be said about any adjective. What picture, and what does it make us feel?'],
          ['The old man has a pale blue eye with a film over it.', false, 'That is the next phrase of the story copied out in plain words.'],
          ['By turning the eye into a vulture’s, the narrator makes the old man seem the one who preys, so the future victim is recast as a threat.', true, 'It takes one word (“vulture”), says what comes with it, and shows what that does for the speaker’s case.']
        ]
      },
      rid: {
        look: [
          ['He speaks of getting rid of the eye, after “take the life of the old man”.', true, 'The man and the eye are separated: the aim is described as removing a thing.'],
          ['He says that he wants to get rid of the old man’s money.', false, 'He says that he had no desire for gold. The thing to be got rid of is the eye.'],
          ['He says that he will leave the house to avoid the eye.', false, 'He does not plan to leave. He has decided to kill.']
        ],
        effect: [
          ['This tells us his plan.', false, 'True and empty. Which words make the plan sound as it does?'],
          ['“Rid myself” is the language of clearing away a nuisance, so a killing is made to sound like a sensible remedy, and the person drops out of the sentence.', true, 'It names the kind of language, its effect and what it hides.'],
          ['He makes up his mind to kill the old man so that the eye will be gone.', false, 'An accurate retelling. It stops before the choice of words.']
        ]
      }
    }
  };

  SETS.remember = SETS.remember || {
    title: 'Remember',
    source: 'Christina Rossetti, “Remember”',
    passage: 'Remember me when I am gone away,\nGone far away into the silent land;\nWhen you can no more hold me by the hand,\n' +
      'Nor I [[turn|half turn to go]] yet turning stay.\nRemember me when no more, day by day,\nYou tell me of [[future|our future that you planned]]:\n' +
      '[[only|Only remember me]]; you understand\nIt will be late to counsel then or pray.\nYet if you should forget me for a while\n' +
      'And afterwards remember, do not grieve:\nFor if [[dark|the darkness and corruption]] leave\nA vestige of the thoughts that once I had,\n' +
      'Better by far you should [[smile|forget and smile]]\nThan that you should remember and be sad.',
    items: {
      turn: {
        look: [
          ['The word “turn” comes twice: a movement starts and is then taken back.', true, '“Half turn to go” and “yet turning stay” make one small movement away and back.'],
          ['The speaker describes a long journey that she has made.', false, 'This is a tiny movement of the body, the kind made when saying goodbye.'],
          ['The line says that she always left without saying goodbye.', false, 'She half turns and then stays. She does not simply leave.']
        ],
        effect: [
          ['The repetition is effective and makes the line flow.', false, '“Effective” and “flow” say nothing about this line.'],
          ['She remembers how she used to start to leave and then stay.', false, 'A paraphrase. It does not say what the pattern of words does.'],
          ['The doubled “turn” makes the line itself hesitate, so we feel what will be lost: even the chance to change her mind about leaving.', true, 'It ties the shape of the words to the feeling and to the situation of death.']
        ]
      },
      future: {
        look: [
          ['It is “our future”, but the planning is done by “you”.', true, 'The pronouns split: the future is shared, the plan is the other person’s.'],
          ['The speaker says that she planned everything alone.', false, 'The words are “you planned”.'],
          ['The future is described in bright detail.', false, 'No detail of the future is given at all.']
        ],
        effect: [
          ['The quiet shift from “our” to “you planned” can suggest that the listener did the deciding, so this farewell also steps gently away from a plan made for her.', true, 'It offers a reading from two small words and keeps it careful (“can suggest”).'],
          ['The two people had plans for the future together.', false, 'It restates the line.'],
          ['This shows that the speaker is sad about the future.', false, 'A general feeling, with no word examined. The line does not say that she is sad.']
        ]
      },
      only: {
        look: [
          ['“Only” shrinks the request: the earlier command is cut down to the least she asks.', true, 'She has said “Remember me” before; now it is “Only remember me”.'],
          ['“Only” means that she is the only person who matters.', false, '“Only” limits the request: just remember, nothing more.'],
          ['This is the first time that the poem uses the word “remember”.', false, 'It is the first word of the poem, and it returns in line 5.']
        ],
        effect: [
          ['She asks to be remembered.', false, 'The title already tells us that much.'],
          ['Repetition is used to get the point across.', false, 'It names a device and a purpose so general that it fits any repetition.'],
          ['By adding “Only”, she lowers what she asks just before she reminds the listener that advice and prayer will be too late, as if she is learning to ask for less.', true, 'It follows how the request changes, which prepares for the turn after line 8.']
        ]
      },
      dark: {
        look: [
          ['Two heavy words for death and decay, far from the gentle “silent land”.', true, '“Corruption” means the rotting of the body. The poem has avoided such plain fact until now.'],
          ['A description of a dark night on which the two people meet.', false, 'No meeting happens. The words refer to what death does.'],
          ['A comforting picture of rest.', false, '“Corruption” is not comforting. The comfort of “silent land” has gone.']
        ],
        effect: [
          ['It makes the poem dark.', false, 'It repeats the word “darkness” and stops.'],
          ['After the soft picture of a “silent land”, these words let the physical fact of death break through, which shows how much the calm advice that follows has to overcome.', true, 'It compares two choices of words in the same poem and draws an effect from the change.'],
          ['She says that death is dark and the body decays.', false, 'This is a paraphrase.']
        ]
      },
      smile: {
        look: [
          ['The poem that began “Remember” now recommends forgetting.', true, 'The word at the start is reversed near the end.'],
          ['She orders the listener never to think of her again.', false, 'She says “if” and “for a while”: forgetting is allowed, not ordered.'],
          ['She hopes that the listener will be unhappy.', false, 'The opposite: she prefers a smile to sadness.']
        ],
        effect: [
          ['The speaker changes her mind at the end.', false, 'True, but it does not say which words make the change or what it means.'],
          ['It is better to forget and be happy than to remember and be sad.', false, 'A close paraphrase of the last two lines.'],
          ['Giving “forget and smile” the higher place turns the first demand into a gift: she is ready to lose the one thing she asked for so that the other person need not suffer.', true, 'It joins the end to the beginning and says what the change shows about the feeling.']
        ]
      }
    }
  };

  SETS.semnacherib = SETS.semnacherib || {
    title: 'An army falls',
    source: 'Byron, “The Destruction of Semnacherib”, stanzas 1, 2, 3 and 6',
    passage: 'The Assyrian came down like the wolf on the fold,\nAnd his cohorts were [[gold|gleaming in purple and gold]];\n' +
      'And the sheen of their spears was [[stars|like stars on the sea]],\nWhen the blue wave rolls nightly on deep Galilee.\n\n' +
      'Like the leaves of the forest when Summer is green,\nThat host with their banners at sunset were seen:\n' +
      '[[leaves|Like the leaves of the forest]] when Autumn hath blown,\nThat host on the morrow lay withered and strown.\n\n' +
      'For the Angel of Death spread his wings on the blast,\nAnd [[breathed|breathed in the face]] of the foe as he passed;\n' +
      'And the eyes of the sleepers waxed deadly and chill,\nAnd their hearts but once heaved—and for ever grew still!\n\n' +
      'And the widows of Ashur are loud in their wail,\nAnd the idols are broke in the temple of Baal;\n' +
      'And the might of the Gentile, unsmote by the sword,\nHath [[snow|melted like snow]] in the glance of the Lord!',
    items: {
      gold: {
        look: [
          ['Rich colours and a shine: the army is all surface and splendour.', true, '“Gleaming”, “purple” and “gold” are words of wealth and power. Purple was a colour of kings.'],
          ['The soldiers are poor and dressed in rags.', false, 'Purple and gold are the colours of wealth.'],
          ['The line describes how the soldiers feel.', false, 'It describes only what can be seen.']
        ],
        effect: [
          ['This is good imagery.', false, '“Good imagery” is a label and a mark of approval, not a comment.'],
          ['By showing only shine and colour, Byron makes the army look unbeatable from outside, which gives the later fall its force.', true, 'It says what the words choose to show and links them to what comes later.'],
          ['The army wore purple and gold.', false, 'This restates the line.']
        ]
      },
      stars: {
        look: [
          ['A simile: the points of light on the spears are compared with stars reflected on water.', true, '“Like” announces the comparison. The things compared are many small, moving lights.'],
          ['A literal statement: there were stars on the sea that night.', false, 'The word “like” shows that this is a comparison for the spears.'],
          ['The spears are compared with fish in the sea.', false, 'They are compared with stars on the sea.']
        ],
        effect: [
          ['The simile helps the reader to imagine it.', false, 'Every simile can be said to do that. Imagine what, and with what feeling?'],
          ['The spears shone like stars.', false, 'The same words with one changed.'],
          ['The stars make the spears countless and calmly beautiful, but their light on moving water is also something that cannot be held: the glory is already slipping.', true, 'It draws two things from the comparison, the number and the lack of solidity, and tests them against the story.']
        ]
      },
      leaves: {
        look: [
          ['The same words that opened the stanza come back, now with autumn instead of summer.', true, 'Line 1 of the stanza has green leaves; line 3 repeats the frame and changes the season.'],
          ['A new comparison that has not been used before.', false, 'The same five words began the stanza.'],
          ['The soldiers are hiding among the leaves of a real forest.', false, '“Like” shows a comparison. There is no forest in the battle.']
        ],
        effect: [
          ['By repeating the frame and changing only the season, Byron makes a summer army into dead leaves in one night, as quick and as natural as that.', true, 'It shows that the repetition carries the meaning: the structure does the killing.'],
          ['Repetition is used for emphasis.', false, '“For emphasis” explains nothing. Emphasis on what?'],
          ['The army was alive in the evening and dead by morning.', false, 'That is the story of the stanza.']
        ]
      },
      breathed: {
        look: [
          ['Death is given wings and breath, as if it were a living being.', true, 'The Angel of Death acts gently and bodily: he spreads wings and breathes.'],
          ['The soldiers are breathing heavily after a fight.', false, '“He” who breathes is the Angel. There is no fight.'],
          ['A violent attack with weapons is described.', false, 'No weapon is used. The verb is “breathed”.']
        ],
        effect: [
          ['An angel kills the army.', false, 'This is the plot in five words.'],
          ['It is a powerful verb.', false, 'Which power? The verb is in fact very soft.'],
          ['A breath is the smallest act there is, so a huge army is destroyed with no struggle, which makes the power behind it seem far beyond any weapon.', true, 'It takes the exact verb and explains why its softness matters.']
        ]
      },
      snow: {
        look: [
          ['A simile of thawing: something solid and white disappears without being struck.', true, 'It follows “unsmote by the sword”: nobody hit it.'],
          ['A simile of a snowstorm attacking the army.', false, 'The might itself is the snow. It melts.'],
          ['The army is frozen and cannot move.', false, 'Melting is the opposite of freezing.']
        ],
        effect: [
          ['The might of the army melted like snow.', false, 'The line is copied, not explained.'],
          ['Snow looks solid and can cover a whole country, yet a little warmth removes it; so the army’s strength, unstruck by any sword, is gone at one “glance”.', true, 'It says what snow carries over to the army and connects it with “glance” and the sword.'],
          ['The last simile ends the poem in a memorable way.', false, 'Why memorable? The comment could follow any last line.']
        ]
      }
    }
  };

  /* ---------- the widget ---------- */
  const MARK = /\[\[([^|\]]+)\|([^\]]+)\]\]/g;
  // where the right option is shown (0, 1, 2) for phrase i: [first step, second step]
  const PLACE = [[1, 2], [2, 0], [0, 1], [1, 0], [2, 1], [0, 2]];
  const STEPS = [['look', 'Step 1: what do you notice?'], ['effect', 'Step 2: which comment would earn most?']];

  function keysOf(passage) {
    const out = [];
    String(passage).replace(MARK, (all, k) => { if (!out.includes(k)) out.push(k); return all; });
    return out;
  }
  function goodList(list) {
    return Array.isArray(list) && list.length === 3 && list.every(o => Array.isArray(o) && o[0] && o[2]) && list.filter(o => o[1]).length === 1;
  }
  function problem(d) {
    if (!d || typeof d.passage !== 'string' || !d.items) return 'it has no passage or no comments';
    const keys = keysOf(d.passage);
    if (!keys.length) return 'no phrase is marked';
    for (const k of keys) {
      const it = d.items[k];
      if (!it || !goodList(it.look) || !goodList(it.effect)) return 'the phrase “' + k + '” does not have two lists of three comments with one right answer each';
    }
    return '';
  }
  // the three options with the right one moved to its place; the other two keep their order
  function arrange(list, place) {
    const right = list.find(o => o[1]), rest = list.filter(o => o !== right);
    rest.splice(place, 0, right);
    return rest;
  }

  W.register('lit-annotate', function (el, opts) {
    const name = String((opts && opts.set) || '').trim();
    const d = Object.prototype.hasOwnProperty.call(SETS, name) ? SETS[name] : null;
    const bad = d ? problem(d) : '';
    if (!d || bad) {
      const f = W.frame(el, 'Annotation trainer', 'Notice, then comment');
      f.body.appendChild(W.h('p', { class: 'w-err' }, d
        ? 'This exercise cannot be shown because ' + bad + '. The chapter reads well without it.'
        : 'There is no exercise called “' + (name || '(no name)') + '”. The chapter reads well without it.'));
      return;
    }
    const { body } = W.frame(el, 'Annotate: ' + (d.title || name), d.source || 'Notice, then comment');
    const keys = keysOf(d.passage);
    const n = keys.length;
    const phrases = {};                      // key -> phrase text
    const marks = {};                        // key -> { btn, tick }
    let picked = {};                         // key -> { look: index shown, effect: index shown }
    let current = null;

    const views = keys.map((k, i) => ({
      look: arrange(d.items[k].look, PLACE[i % PLACE.length][0]),
      effect: arrange(d.items[k].effect, PLACE[i % PLACE.length][1])
    }));
    const solved = (k, step) => {
      const p = picked[k];
      return !!(p && p[step] !== undefined && views[keys.indexOf(k)][step][p[step]][1]);
    };
    const readCount = () => keys.filter(k => solved(k, 'effect')).length;

    body.appendChild(W.h('p', { class: 'w-note' }, 'Choose a marked phrase. First say what you notice, then pick the strongest comment. Every choice tells you why.'));

    /* the passage */
    const verse = d.passage.includes('\n');
    const text = W.h('div', { style: { lineHeight: '2', margin: '0 0 12px' } });
    d.passage.split('\n').forEach(line => {
      if (!line.trim()) { text.appendChild(W.h('div', { style: { height: '0.8em' } })); return; }
      const row = W.h('div', verse ? { style: { paddingLeft: '1.6em', textIndent: '-1.6em' } } : {});
      let at = 0, m;
      const re = new RegExp(MARK.source, 'g');
      while ((m = re.exec(line))) {
        if (m.index > at) row.appendChild(document.createTextNode(line.slice(at, m.index)));
        const k = m[1];
        phrases[k] = m[2];
        const tick = W.h('span', {});
        const btn = W.h('button', {
          type: 'button',
          style: {
            font: 'inherit', color: 'var(--ink)', background: 'var(--card)', border: '1px solid var(--rule)', borderBottom: '3px solid var(--sc)',
            borderRadius: '4px', padding: '0 2px', margin: '0', textIndent: '0', textAlign: 'left', whiteSpace: 'normal', maxWidth: '100%', cursor: 'pointer', lineHeight: '1.5'
          },
          onclick: () => open(k, true)
        }, m[2], tick);
        btn.setAttribute('aria-pressed', 'false');
        btn.setAttribute('data-k', k);
        marks[k] = { btn, tick };
        // keep the punctuation that follows on the same line as its phrase
        const tail = /^[^\sA-Za-z[]*/.exec(line.slice(re.lastIndex))[0];
        row.appendChild(W.h('span', { style: { whiteSpace: 'nowrap' } }, btn, tail));
        at = re.lastIndex + tail.length;
        re.lastIndex = at;
      }
      if (at < line.length) row.appendChild(document.createTextNode(line.slice(at)));
      text.appendChild(row);
    });
    body.appendChild(text);

    const panel = W.h('div', {});
    body.appendChild(panel);

    const progress = W.h('span', { class: 'w-lab' });
    const restart = W.h('button', {
      type: 'button', class: 'btn btn-sec btn-sm',
      onclick: () => {
        picked = {}; current = null;
        refresh(); intro();
        W.say(el, 'Started again. 0 of ' + n + ' read.');
      }
    }, 'Restart');
    body.appendChild(W.h('div', { class: 'w-row', style: { justifyContent: 'space-between', alignItems: 'center', marginTop: '12px' } }, progress, restart));

    function refresh() {
      progress.textContent = readCount() + ' of ' + n + ' read';
      keys.forEach(k => {
        const mk = marks[k];
        if (!mk) return;
        const done = solved(k, 'effect');
        mk.tick.textContent = done ? ' ✓' : '';
        mk.btn.setAttribute('aria-pressed', k === current ? 'true' : 'false');
        mk.btn.setAttribute('aria-label', phrases[k] + (done ? ' (read)' : ''));
        mk.btn.style.outline = k === current ? '2px solid var(--sc)' : '';
      });
    }

    function intro() {
      panel.textContent = '';
      panel.appendChild(W.h('p', { class: 'w-note' }, 'No phrase is open yet. There are ' + n + ' to work through, in any order.'));
    }

    function open(k, move) {
      current = k;
      panel.textContent = '';
      const i = keys.indexOf(k);
      const head = W.h('p', { style: { fontWeight: '700', margin: '0 0 6px' } }, 'Phrase ' + (i + 1) + ' of ' + n + ': “' + phrases[k] + '”');
      head.setAttribute('tabindex', '-1');
      panel.appendChild(head);
      step(k, 0);
      if (solved(k, 'look')) step(k, 1);
      if (solved(k, 'effect')) finish(k);
      refresh();
      if (move) head.focus();
    }

    function step(k, s) {
      const [field, label] = STEPS[s];
      const list = views[keys.indexOf(k)][field];
      const box = W.h('div', { style: { margin: '10px 0 0' } });
      box.setAttribute('role', 'group');
      box.setAttribute('aria-label', label);
      box.appendChild(W.h('p', { style: { margin: '0 0 6px', fontWeight: '600' } }, label));
      const feedback = W.h('p', { style: { margin: '6px 0 0' } });
      const buttons = list.map((o, j) => {
        const sign = W.h('strong', {});
        const b = W.h('button', {
          type: 'button', class: 'btn btn-sec',
          style: { display: 'block', width: '100%', textAlign: 'left', whiteSpace: 'normal', margin: '0 0 6px', height: 'auto', lineHeight: '1.45' },
          onclick: () => choose(k, s, j)
        }, sign, o[0]);
        b.setAttribute('aria-pressed', 'false');
        box.appendChild(b);
        return { b, sign };
      });
      box.appendChild(feedback);
      box._show = j => {
        buttons.forEach((x, m) => {
          x.sign.textContent = m === j ? (list[m][1] ? '✓ ' : '✗ ') : '';
          x.b.setAttribute('aria-pressed', m === j ? 'true' : 'false');
        });
        const o = list[j];
        feedback.textContent = (o[1] ? 'Yes. ' : (s ? 'Not the strongest. ' : 'Not quite. ')) + o[2];
        feedback.style.color = o[1] ? 'var(--ok)' : 'var(--red)';
        return feedback.textContent;
      };
      box._step = s;
      panel.appendChild(box);
      const p = picked[k];
      if (p && p[field] !== undefined) box._show(p[field]);
    }

    function finish(k) {
      const done = readCount();
      const box = W.h('div', { style: { margin: '10px 0 0' } });
      box._done = true;
      if (done === n) {
        box.appendChild(W.h('p', { style: { margin: '0', fontWeight: '600' } }, 'All ' + n + ' phrases read. Now try saying one of the strong comments in your own words.'));
      } else {
        box.appendChild(W.h('button', {
          type: 'button', class: 'btn btn-sm',
          onclick: () => {
            const from = keys.indexOf(k);
            for (let j = 1; j <= n; j++) {
              const next = keys[(from + j) % n];
              if (!solved(next, 'effect')) { open(next, true); return; }
            }
          }
        }, 'Next phrase'));
      }
      panel.appendChild(box);
    }

    function choose(k, s, j) {
      const field = STEPS[s][0];
      const before = solved(k, field);
      (picked[k] = picked[k] || {})[field] = j;
      const kids = Array.from(panel.children);
      const box = kids.find(c => c._step === s);
      let msg = box._show(j);
      const now = solved(k, field);
      // a later step or the end line appears once the right answer is found, and stays
      if (s === 0 && now && !kids.some(c => c._step === 1)) { step(k, 1); msg += ' Step 2 is now below.'; }
      if (s === 1) {
        const end = kids.find(c => c._done);
        if (now && !end) finish(k);
        if (!now && end) end.remove();
        if (now !== before) msg += ' ' + readCount() + ' of ' + n + ' read.';
      }
      refresh();
      W.say(el, msg);
    }

    refresh();
    intro();
  });
})();

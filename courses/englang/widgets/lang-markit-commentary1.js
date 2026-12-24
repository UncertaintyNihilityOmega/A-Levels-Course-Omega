/* set "commentary1" for lang-markit: four paragraphs of reflective commentary (chapter englang.write.commentary) */
(function () {
  'use strict';
  const SETS = window.LangMarkit = window.LangMarkit || {};

  SETS.commentary1 = {
    title: 'Commentary on your own writing',
    task: 'Write a reflective commentary explaining how your choices of form, structure and language fulfil the task.',
    ao: '10 marks: AO3, two strands weighed equally: analysis of form, structure and language, and how the choices relate to audience and shape meaning.',
    levels: {
      5: 'Precise analysis of form, structure and language; shows exactly how choices work on a reader, and judges them.',
      4: 'Detailed analysis of choices with evidence, tied to audience and meaning.',
      3: 'Clear points with evidence; effects stated more than developed.',
      2: 'Features named with little analysis; effects general.',
      1: 'Retells the content or lists devices with hardly any analysis.'
    },
    paras: [
      {
        level: 3,
        text: 'I began my speech with a story about going to the wrong lesson. [[1|I wrote ‘I stayed for the whole double lesson. I took notes.’ These short sentences make it funny, because the speaker says it in a calm way.]] This helps the new students to relax and shows them that other people make mistakes. [[2|I also used ‘you’ a lot, for example ‘You will call a teacher “Mum”’, which speaks to the listeners directly and makes them feel included.]]',
        reasons: [
          'Exact evidence and a real effect, humour from a calm delivery. It stops before saying why calm is funny here.',
          'Direct address is correctly named and quoted, but “feel included” is the usual answer and is not developed.'
        ],
        near: {
          low: 'It is borderline with Level 2, because both effects are general. Accurate quotation and a sense of the listeners keep it at 3.',
          high: 'It is not yet Level 4: no single word is examined, and nothing is said about the shape of the speech.'
        },
        lifts: [
          ['Explain that the calm sentences make the speaker sound as if nothing odd is happening, so the listener sees the absurdity before the speaker admits it.', true, 'It turns “makes it funny” into an account of how the humour works on a listener.'],
          ['Add that the speech also uses a list, a joke and a rhetorical question.', false, 'More features, none explained. There is also no rhetorical question in the speech.'],
          ['Say that these sentences are very effective and engaging.', false, 'Praise adds nothing that the examiner can reward.']
        ]
      },
      {
        level: 5,
        ask: 'It is already at the top level. Which change would make it sharper still?',
        text: 'I wanted the coat to know something that the family does not. [[1|The father hangs it on a hook ‘Without looking’, and the sentences that follow, ‘We had lived in the flat for nine days. None of us had found a hook there’, give the facts in the order that makes them alarming.]] [[2|The narrator draws no conclusion, so the reader must: a man who knows where an unseen hook is seems to have been here before, and unease comes from reaching that alone. The risk is that a quick reader passes over it, which is why both sentences are short.]]',
        reasons: [
          'Order is analysed as a choice, with exact quotations: the action first, then the facts that change its meaning.',
          'The effect on the reader is developed, linked to the brief and judged against a risk.'
        ],
        near: {
          low: 'It is borderline with Level 4 only if you think the evaluation is an afterthought. It stays at 5 because every sentence serves one idea about what the reader must work out.'
        },
        lifts: [
          ['Notice that ‘found’ suggests a hook has to be searched for, so reaching for it ‘Without looking’ is more than habit.', true, 'One word examined closely deepens a point already made, without adding a new subject.'],
          ['Add a list of the other things in the pockets to show the range of clues.', false, 'It retells the story and breaks the single line of thought.'],
          ['Finish by saying that the short sentences create suspense.', false, 'It swaps the exact word of the brief, unease, for a stock phrase, and repeats what is already proved.']
        ]
      },
      {
        level: 2,
        text: 'My text is a leaflet about cleaning a brook and I wanted teenagers to read it. [[1|I used a headline, subheadings and bullet points, which are features of a leaflet.]] [[2|I used numbers like ‘forty-one drinks cans’ to make it interesting for the reader.]] I also used some humour. The leaflet tells people when to come and what to wear, and it persuades them to join in because the brook is dirty and needs their help.',
        reasons: [
          'Conventions are named correctly, but nothing is said about what any of them does for a reader.',
          'A short exact quotation, followed by a general effect that would fit any number in any text.'
        ],
        near: {
          low: 'It is borderline with Level 1, because the last sentence retells the content. A real quotation and correct conventions keep it at 2.',
          high: 'It is not yet Level 3: no effect is explained clearly, and there is nothing about order or about how the reader is addressed.'
        },
        lifts: [
          ['Say what the exact number does: it sounds counted and true, so a doubtful reader believes that the brook really is full of rubbish.', true, 'It gives the quotation a precise effect on a particular reader.'],
          ['Name more features, such as the alliteration and the use of adjectives.', false, 'More names without effects is the list answer again.'],
          ['Describe the clean-up day in more detail.', false, 'Retelling the content earns very little.']
        ]
      },
      {
        level: 4,
        text: '[[1|I printed the excuse as a subheading in the reader\'s own voice, ‘It\'s not my rubbish’, so that a doubtful teenager sees the objection stated before they can make it.]] The reply begins ‘Probably not’, which agrees before it disagrees and keeps the tone from sounding like a lecture. [[2|I then used the imperative ‘Haul’ as a one-word sentence; it sounds energetic and makes the job seem physical and quick to start, which suits a reader who would rather do something than be told about it.]]',
        reasons: [
          'A layout choice is tied to the reader\'s doubt, and the evidence is exact.',
          'The imperative is named, its sound and effect are explained and the reader is considered.'
        ],
        near: {
          low: 'It is borderline with Level 3 if each point is read on its own. The attention to tone and to a particular reader lifts it to 4.',
          high: 'It is not yet Level 5: there is no judgement of a risk, and the two points are not joined into one idea about how the leaflet persuades.'
        },
        lifts: [
          ['Join the two: the leaflet takes the excuse seriously first and only then gives an order, which earns the right to say ‘Haul’.', true, 'One idea now explains the order of both choices, which is what the top level does.'],
          ['Add that the word haul has one syllable.', false, 'True, but a syllable count explains nothing about the reader by itself.'],
          ['Add that the leaflet also has a headline and a closing line.', false, 'Extra features without an effect make the paragraph longer, not better.']
        ]
      }
    ]
  };
})();

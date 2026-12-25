/* set "cla1" for lang-markit: theory paragraphs about Yusuf and Hana (chapter englang.cla.theory, Text A) */
(function () {
  'use strict';
  const SETS = window.LangMarkit = window.LangMarkit || {};

  SETS.cla1 = {
    title: 'Theory dropped in, attached or tested?',
    task: 'Analyse how Yusuf (3;2) and his aunt Hana are using language as they plant beans (Text A), using your wider study.',
    ao: 'Paper 3 Question 2 gives 15 of its 25 marks for wider study, so judge above all how each paragraph uses its theory.',
    levels: {
      5: 'A theory tested on the line: compared with another reading, limits stated, both speakers in view.',
      4: 'A theory used in detail to explain precise evidence.',
      3: 'A correct theory clearly linked to a quotation; little development.',
      2: 'A quotation and some relevant idea, loosely or wrongly joined.',
      1: 'Assertions or names; no real understanding shown.'
    },
    paras: [
      {
        level: 2,
        text: 'Yusuf says ‘more bigger tomorrow ↗’. [[1|This shows Piaget\'s telegraphic stage]], and [[2|Chomsky would say that he has a LAD]].',
        reasons: [
          'The quotation is relevant, but the idea is muddled: Piaget described stages of thinking, and the telegraphic stage is a stage of language.',
          'The LAD is named and left there. Nothing says what it has to do with a comparative.'
        ],
        near: {
          low: 'It is weak, but it quotes accurately and reaches for two relevant names, so it is just above Level 1.',
          high: 'It would need a theory that is correct and joined to the words to reach Level 3.'
        },
        lifts: [
          ['Say that the comparative is marked twice, with more and -er, a form he is unlikely to copy, so it suggests that he is building comparatives himself.', true, 'It explains the form and gives the theory something to do.'],
          ['Add the date of Chomsky\'s review and where he worked.', false, 'Biography does not explain Yusuf\'s words.'],
          ['Add Skinner and Vygotsky to the end of the sentence.', false, 'Two more names, still nothing explained.']
        ]
      },
      {
        level: 4,
        text: 'Yusuf asks ‘wheres the water ↗’ and soon after ‘wheres the big spoon ↗’. [[1|The same opening with a changing ending is what Tomasello\'s usage-based account expects of early grammar, a frame with a slot]], and [[2|the second question puts an adjective and a noun into the slot, which suggests that the frame is already flexible]].',
        reasons: [
          'The theory is correct and is used to explain a pattern across two quoted lines.',
          'The difference between the two questions is examined, with a careful verb, suggests.'
        ],
        near: {
          low: 'It does more than link a theory to a line: it reads two lines together and develops the point.',
          high: 'No rival explanation is weighed and no limit is stated, so it stops at Level 4.'
        },
        lifts: [
          ['Add that two questions cannot show a learned frame: a nativist could say he is using an ordinary adult question pattern, and many more examples would be needed to decide.', true, 'It weighs a second explanation and says what the data cannot show.'],
          ['Write that this proves Tomasello right.', false, 'Two utterances prove nothing about how all children learn.'],
          ['Explain that Tomasello has also studied apes.', false, 'True or not, it has nothing to do with these lines.']
        ]
      },
      {
        level: 3,
        text: 'At line 11 Hana says [[1|‘you hold that side (.) and ill hold this side’]]. This is scaffolding, [[2|the word Wood, Bruner and Ross used for help that lets a child do what he could not do alone]], and it helps Yusuf to open the packet.',
        reasons: [
          'The evidence is exact and well chosen.',
          'The idea is correct and correctly attributed, and it is linked to the action. It is stated more than explored.'
        ],
        near: {
          low: 'The attribution is right and the link is clear, which lifts it above Level 2.',
          high: 'It does not say which part of the task she takes over, or what his ‘me cant’ and ‘open’ show.'
        },
        lifts: [
          ['Set it between his ‘me cant’ and the success that follows, show that she reduces the task to one timed pull, and connect this to Vygotsky\'s zone of proximal development.', true, 'It shows the help working, step by step, and uses a second idea where it fits.'],
          ['Say that Hana is a very good aunt.', false, 'This judges a person and analyses no language.'],
          ['List the other five jobs of a tutor.', false, 'A list of the theory is not analysis of the talk.']
        ]
      },
      {
        level: 1,
        text: 'Yusuf is young [[1|so he makes mistakes]] like ‘me cant’. Skinner said children copy, [[2|so he has copied it wrong]].',
        reasons: [
          'Calling the form a mistake and giving his age as the cause explains nothing.',
          'The theory is misused: there is no sign that anyone said this for him to copy.'
        ],
        near: {
          low: 'This is already the lowest creditable level: one quotation is there.',
          high: 'It would need a relevant idea, correctly stated, to reach Level 2.'
        },
        lifts: [
          ['Describe the form first: he uses me as the subject, a common developing pattern, and then ask which theory expects a form that adults do not say.', true, 'It starts from the language and chooses a theory that fits.'],
          ['Replace mistakes with errors.', false, 'A new word for the same judgement.'],
          ['Add that he is in Halliday\'s stage.', false, 'Halliday described functions, not stages.']
        ]
      },
      {
        level: 5,
        text: 'Line 17, ‘°in you go bean (.) night night°’, is quiet and asks for no answer. [[1|Piaget would call this egocentric speech, talk not shaped for a listener, while Vygotsky would hear social speech, the words of a bedtime, taken over to guide what the child is doing]]. [[2|The borrowed words make the second reading attractive here, although one quiet line cannot show that the talk is steering his hands; more such talk during a harder step would be better evidence]].',
        reasons: [
          'Two theories are stated correctly and each says something different about the same line.',
          'The writer judges between them, gives a reason from the words and says what evidence would settle it.'
        ],
        near: {
          low: 'Comparing the two readings and testing them against what would count as evidence is more than detailed explanation.',
          high: 'This is the top level for a single paragraph. Bringing in how Hana responds could add to it.'
        },
        ask: 'What would add even more? Choose the best.',
        lifts: [
          ['Notice that Hana does not interrupt the line but asks next what the bean needs, keeping the pretence that it has needs.', true, 'It brings in the second speaker and shows how the two work together.'],
          ['Add a paragraph on the history of Soviet psychology.', false, 'Background, not analysis of the talk.'],
          ['Change attractive to proven.', false, 'That would claim more than one line can show.']
        ]
      }
    ]
  };
})();

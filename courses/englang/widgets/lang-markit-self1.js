/* set "self1" for lang-markit: paragraphs about the voicemail article (chapter englang.self.essay, Text A) */
(function () {
  'use strict';
  const SETS = window.LangMarkit = window.LangMarkit || {};

  SETS.self1 = {
    title: 'Is the idea helping the text?',
    task: 'Discuss the most important issues in Text A relating to the ways in which language can shape and reflect a person’s sense of self.',
    ao: 'Paper 4 Question 2 gives 10 marks for understanding the text, 10 for concepts and 5 for writing, so judge how each paragraph joins the article to wider study.',
    levels: {
      5: 'A claim of its own, built from the words, with ideas tested against it and a limit or condition.',
      4: 'Ideas used on precise details, with one point complicated.',
      3: 'A detail correctly understood and linked to a relevant idea.',
      2: 'A point from the text with general study loosely attached.',
      1: 'Theories or assertions with little use of the text.'
    },
    paras: [
      {
        level: 2,
        text: 'The writer says [[1|‘I rang myself’]] and hears a different voice. [[2|Chomsky and Whorf both wrote about language]] and Labov studied people in shops, so language is very important to identity.',
        reasons: [
          'The detail from the text is accurate and relevant.',
          'Names are listed without saying what any of them claims or how it bears on this voice.'
        ],
        near: {
          low: 'There is an accurate quotation, so it is above Level 1.',
          high: 'It would need one idea stated correctly and tied to the detail to reach Level 3.'
        },
        lifts: [
          ['Keep one idea: say that the old words are an in-group code from his flat, and explain what that suggests about who he was.', true, 'One idea is chosen and joined to the detail.'],
          ['Add Skinner and Lakoff to the list.', false, 'More names still explain nothing.'],
          ['Say that the quotation is a very short sentence.', false, 'Paper 4 does not reward comments on style.']
        ]
      },
      {
        level: 4,
        text: 'The article shows that work shaped the new voice: a landlord [[1|‘listens differently to a man who sounds as if he has a desk’]], which fits accommodation towards a listener who matters. Yet the writer also says [[2|Dee comes back by the second cup of tea]], so the old voice has not been replaced, only moved to other rooms.',
        reasons: [
          'A precise detail is explained with a fitting idea.',
          'A second detail complicates the first and leads to a conditional conclusion.'
        ],
        near: {
          low: 'It goes beyond a single link: the second detail changes what the first means.',
          high: 'It does not test the idea itself or question the words it uses, so it stops at Level 4.'
        },
        lifts: [
          ['Add that he does not decide it, so the change at home is not a deliberate choice like the one at work.', true, 'It separates two kinds of change and tests the simple idea of choice.'],
          ['Change listens differently to listens very differently.', false, 'A stronger word is not a stronger argument.'],
          ['Add the date Giles first published his theory.', false, 'A date does not develop the point.']
        ]
      },
      {
        level: 1,
        text: 'Language is very important to who we are. [[1|There are many theories, such as nativism, determinism and the deficit approach]], and [[2|this text proves that identity changes]].',
        reasons: [
          'Theories are listed although nothing in the text is about them.',
          'The claim is general and no detail from the text is used.'
        ],
        near: {
          low: 'This is the lowest creditable level: the idea of identity is at least mentioned.',
          high: 'It would need one accurate point from the article linked to one idea to reach Level 2.'
        },
        lifts: [
          ['Start from one detail, such as the daughter saying he talks like Uncle Tobi, and ask what issue it raises.', true, 'It puts the text first and gives the study a job.'],
          ['Add the names of five more linguists.', false, 'A longer list still discusses no detail.'],
          ['Repeat that identity changes using different words.', false, 'Repetition earns no further credit.']
        ]
      },
      {
        level: 5,
        text: 'The most telling line is that he was [[1|‘adding a voice, not losing one’]] and that he still tells himself that, which admits a claim he needs to believe. [[2|A network that no longer meets him daily would not keep the old words in use, yet his mother’s table can still draw them out]], so what is lost is mainly their everyday ownership, not the words themselves.',
        reasons: [
          'The wording is read closely and the writer’s need to believe the claim is noticed.',
          'The idea of a network is used to explain both the loss and the return, and the conclusion reframes the question.'
        ],
        near: {
          low: 'It goes well beyond detailed use: it makes its own claim and tests it from both sides.',
          high: 'This is the top level for one paragraph. A line on what would change the judgement could strengthen it.'
        },
        ask: 'What would add even more? Choose the best.',
        lifts: [
          ['Say that if he stopped visiting, the return at the table might stop too, which would turn the move into a loss.', true, 'It states a condition that would change the judgement.'],
          ['Add a paragraph on the history of mobile phones.', false, 'Background, not a test of the claim.'],
          ['Say that he is obviously happier now.', false, 'The text gives no such evidence.']
        ]
      },
      {
        level: 3,
        text: 'The writer finds that [[1|‘bell you’]] is something he has not said in fifteen years, and this shows that [[2|his old speech belonged to a group]], as Milroy’s idea of close networks would suggest.',
        reasons: [
          'A detail is chosen and understood.',
          'One idea is linked to it correctly, but it is stated and then left.'
        ],
        near: {
          low: 'The idea fits the detail and is joined to it, which is more than a loose mention.',
          high: 'Nothing tests the idea or says why the group matters to his sense of self.'
        },
        lifts: [
          ['Add why it matters: the same words that joined him to his flat now sound like a stranger’s, so belonging and self have changed together.', true, 'It develops the meaning for the self.'],
          ['Add that he was forty-one when he rang.', false, 'His age does not develop this point.'],
          ['Add a second linguist who studied cities.', false, 'A name alone explains nothing.']
        ]
      }
    ]
  };
})();

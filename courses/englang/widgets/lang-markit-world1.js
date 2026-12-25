/* set "world1" for lang-markit: paragraphs about the call centre article (chapter englang.world.essay, Text A) */
(function () {
  'use strict';
  const SETS = window.LangMarkit = window.LangMarkit || {};

  SETS.world1 = {
    title: 'Does the study serve the text?',
    task: 'Discuss the most important issues in Text A relating to power, identity and the use of English in the world.',
    ao: 'Paper 4 Question 1 gives 10 marks for understanding the text, 10 for concepts and 5 for writing, so judge how each paragraph joins the article to wider study.',
    levels: {
      5: 'A claim of its own, built from the text, with study tested against it and a limit or condition.',
      4: 'Two ideas used to explain precise details, with one point complicated.',
      3: 'A detail correctly understood and linked to a relevant idea.',
      2: 'A point from the text with general study loosely attached.',
      1: 'Assertions or history with little use of the text.'
    },
    paras: [
      {
        level: 3,
        text: 'The course asks staff to build a voice that [[1|‘belongs to no town in particular’]], and this shows that workers hide where they are from. [[2|Kachru’s model says inner-circle countries provide the norms]], so the workers copy the customers in Britain and Ireland.',
        reasons: [
          'The detail is chosen well and understood.',
          'The model is used correctly and linked to the case, but it is stated as if it settled the matter.'
        ],
        near: {
          low: 'The idea fits the detail and is joined to it, which is more than a loose mention.',
          high: 'Nothing tests the model or notes that it sorts countries, not workers, so it is not yet detailed.'
        },
        lifts: [
          ['Add that the model was drawn for countries, while Amira moves between a work voice and a home language in one evening, so it explains the direction but not her whole case.', true, 'It tests the model against the text and adds a limit.'],
          ['Add the year the model was first published and the year it was revised.', false, 'Dates do not change what the paragraph shows about Amira.'],
          ['Repeat that English is a powerful global language.', false, 'This adds no evidence and no idea.']
        ]
      },
      {
        level: 1,
        text: 'English spread through the British Empire and is now spoken by [[1|over a billion people]]. It is a global language. [[2|In the text there is a call centre]], which proves this.',
        reasons: [
          'History and a number that the article does not need.',
          'The text appears only as a setting and nothing in it is discussed.'
        ],
        near: {
          low: 'This is the lowest creditable level: the call centre is at least mentioned.',
          high: 'It would need one point from the article linked to an idea about it to reach Level 2.'
        },
        lifts: [
          ['Start from one detail, such as the name Sophie, ask what issue it raises and use one relevant idea on it.', true, 'It moves the study to the text and gives it a job.'],
          ['Add more figures about how many people speak English.', false, 'More numbers would still not discuss the article.'],
          ['Add that the Empire was very large.', false, 'True or not, it has no link to any point in the text.']
        ]
      },
      {
        level: 5,
        text: 'Lina Marak’s question, ‘Who trains the customers?’, matters because it moves the problem from the agents’ accents to the listeners’ habits. [[1|Being understood normally depends on both sides adapting, and Jenkins’s work suggests that only a limited set of features decides it]], so a course that trains one side alone goes further than clarity needs. [[2|This is not simply domination: the waiting list shows that workers want the job, yet the terms were set by others, which is why power and choice must be judged together]].',
        reasons: [
          'The issue is stated as a question about who adapts, and the study is used to test the company’s claim.',
          'The writer weighs a counter-fact and draws a conditional judgement.'
        ],
        near: {
          low: 'It goes well beyond detailed use: it has its own claim and tests it from two sides.',
          high: 'This is the top level for one paragraph. A short line on what would change the judgement could strengthen it further.'
        },
        ask: 'What would add even more? Choose the best.',
        lifts: [
          ['Note that software which changes both voices might shift some of the adapting, though it may also stop customers learning to listen.', true, 'It brings in a later detail and keeps the judgement conditional.'],
          ['Add a paragraph on the history of call centres.', false, 'Background, not a test of the claim.'],
          ['Say that the company is clearly doing something wrong.', false, 'A verdict without new evidence weakens a balanced paragraph.']
        ]
      },
      {
        level: 2,
        text: 'Amira says ‘Sophie pays my brother’s school fees’. [[1|This shows that English is important]]. [[2|Phillipson talked about linguistic imperialism and Bisong also talked about English]].',
        reasons: [
          'The quotation is relevant and accurate, but the comment would fit almost any text.',
          'Two names are listed without saying what either claims or how it bears on her words.'
        ],
        near: {
          low: 'There is an accurate detail from the text, so it is above Level 1.',
          high: 'It would need one idea stated correctly and tied to the quotation to reach Level 3.'
        },
        lifts: [
          ['Say that her words recall Bisong’s argument that people choose English for their own reasons, such as supporting a family.', true, 'One idea is stated and joined to the words.'],
          ['Add Ngũgĩ and Achebe to the list of names.', false, 'More names still explain nothing.'],
          ['Describe the quotation as powerful language.', false, 'Paper 4 does not reward comments on style.']
        ]
      },
      {
        level: 4,
        text: 'The case against pity is strong: Amira earns ‘nearly twice’ what her sister does and [[1|says she is not ashamed, which fits Bisong’s argument that speakers choose English for their own purposes]]. Yet the same figure shows that the choice is shaped, since [[2|the voice that pays is the one the customers accept, much as a language test acts as a gate]]. So the job may be empowering and unequal at once.',
        reasons: [
          'Two ideas are used on precise details, and the second complicates the first.',
          'The judgement follows from the evidence but is stated briefly.'
        ],
        near: {
          low: 'It goes beyond a clear link: the second idea changes what the first means.',
          high: 'It does not say what would make the choice freer or weigh another detail, so it stops at Level 4.'
        },
        lifts: [
          ['Add a condition: the choice would look freer if workers could keep their own names or if a local-language job paid the same.', true, 'It states what would change the judgement.'],
          ['Change empowering and unequal to very powerful and very unfair.', false, 'Stronger words are not stronger reasoning.'],
          ['Add the date of Bisong’s article and his nationality.', false, 'Details about a scholar do not develop the point.']
        ]
      }
    ]
  };
})();

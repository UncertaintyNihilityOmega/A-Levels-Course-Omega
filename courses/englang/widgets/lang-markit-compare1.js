/* set "compare1" for lang-markit: your email against the flower-market article (chapter englang.compare) */
(function () {
  'use strict';
  const SETS = window.LangMarkit = window.LangMarkit || {};

  SETS.compare1 = {
    title: 'The email and the article',
    task: 'Compare your email with the feature article, analysing form, structure and language.',
    ao: '15 marks: AO1 5 (understanding both texts, compared) and AO3 10 (analysis of form, structure and language).',
    levels: {
      5: 'One idea about both texts, proved by close reading and tied to each reader and purpose.',
      4: 'Compares closely, examines the evidence and gives a reason in audience or purpose.',
      3: 'Compares accurately with evidence from both; effects stated, not developed.',
      2: 'Some features; little real comparison; effects general or missing.',
      1: 'Says what the texts are about, or that they differ; almost no features.'
    },
    paras: [
      {
        level: 4,
        text: 'The two texts close differently. [[1|The article ends on Amina\'s words, ‘Somebody went to a lot of trouble’, which leave a reader thinking about the work behind a bunch of flowers.]] My email ends with a request, ‘May I come and discuss this before winter ends?’, followed by a formal sign-off. [[2|The difference follows from purpose: a magazine can finish on a thought, whereas an email to a director has to finish on a next step, so its question also sets a time limit.]]',
        reasons: [
          'The ending of the article is quoted exactly and given an effect on this reader: the thought about the work.',
          'The difference is explained by purpose and the time limit is noticed: a developed reason, not a label.'
        ],
        near: {
          low: 'It is borderline with Level 3, because each ending gets only one comment. The reason in purpose and the time limit keep it at 4.',
          high: 'It is borderline with Level 5. No single word is examined, and the endings are not tied to the idea that runs through both texts.'
        },
        lifts: [
          ['Examine May I: it asks permission, which leaves the director in control while making a refusal awkward, and set it against the article\'s unspoken request to its reader.', true, 'It reads one word closely and turns two endings into one idea about who is asked to act.'],
          ['Add that both endings are effective and leave a strong impression.', false, 'A verdict without analysis. It could be said of any two endings.'],
          ['List the other features of each ending, such as the sign-off, the punctuation and the paragraph length.', false, 'More features, no deeper meaning. Marks come from explaining.']
        ]
      },
      {
        level: 2,
        text: 'The article is a news text and my email is an email, so they are different. [[1|The article has lots of describing words like ‘pampered’ and ‘steady’, so it is more informal.]] [[2|My email is formal because it says ‘Yours sincerely’ and it is going to a boss.]] Also the sentences in my email are shorter than the ones in the article. The tone of both is serious. This makes the reader want to help the workers and it gives a good impression of the writer.',
        reasons: [
          'Two words are quoted correctly, but they do not show informality, and neither is analysed.',
          'A convention and a reader are noticed, but not how formality affects this reader, or what the article does instead.'
        ],
        near: {
          low: 'It is borderline with Level 1, because the opening only names two forms. Accurate quotation and a sense of the reader keep it at 2.',
          high: 'It is not yet Level 3: no feature is compared in both texts with a clear effect, and the last sentence would fit any text.'
        },
        lifts: [
          ['Take one feature in both texts, such as how each describes the flowers (‘pampered guests’ and ‘delicate’), and say what each does for its reader.', true, 'It puts the two texts into one comparison and asks for an effect, which is what is missing.'],
          ['Add more terms, such as adjective, noun and adverb, for the words you quoted.', false, 'Naming word classes adds no understanding unless the choice is explained.'],
          ['Add two more sentences about how long the paragraphs are in each text.', false, 'Length without effect is exactly what weak answers already do.']
        ]
      },
      {
        level: 5,
        ask: 'It is already at the top level. Which change would make it sharper still?',
        text: 'Both texts use numbers, but they ask different things of them. [[1|In the article, ‘three degrees’ sits beside a screen that ‘beeps if the figure creeps upwards’, so the number shows how closely the flowers are watched, just before the flat sentence ‘The people are not watched at all’.]] [[2|My email keeps the figure and changes its job: after ‘Your company already knows how to protect what is delicate’, the same precision becomes proof that the reader can care, which turns an irony into an argument that she would find hard to refuse.]] The article uses the figure to expose a failure to the public; mine hands the director the standard by which to repair it.',
        reasons: [
          'Close reading of the article: the number, the verb beeps and the order of the two sentences together make the irony.',
          'The email is read as closely, and the same fact is shown doing a new job for a new reader. The last sentence draws the whole comparison together.'
        ],
        near: {
          low: 'It is borderline with Level 4 only if you think the point is one feature among others. It stays at 5 because a single idea, what the figure is for, governs both texts.'
        },
        lifts: [
          ['Add that exactly, in the email\'s ‘exactly three degrees’, sharpens the figure for a reader who owns the cold rooms.', true, 'One small, precise observation deepens a point the paragraph has already made.'],
          ['Add a list of every number in both texts.', false, 'A list would break the single line of thought that earns the level.'],
          ['Finish by saying that both writers use numbers very effectively.', false, 'A judgement without a reason adds nothing to what has been proved.']
        ]
      },
      {
        level: 3,
        text: 'The two texts use different kinds of sentence. [[1|The article has a short sentence, ‘The people are not watched at all’, which stands out after a long sentence about the screen, so the reader notices it.]] [[2|My email uses a question, ‘Could you reopen one room with a heater and a kettle’, because it wants the director to act.]] A question is polite, whereas the statement in the article just tells the reader what is wrong. This suits their different purposes.',
        reasons: [
          'A short sentence is quoted and placed after a longer one, with an effect, although “the reader notices it” stops early.',
          'The email\'s question is quoted and linked to purpose, and the two sentence types are compared clearly.'
        ],
        near: {
          low: 'It is borderline with Level 2, because “the reader notices it” is thin. Accurate evidence from both texts and a real reason keep it at 3.',
          high: 'It is not yet Level 4: no word inside either quotation is examined, and the reasons are stated but not developed.'
        },
        lifts: [
          ['Look inside the question: Could keeps it polite and leaves room to refuse, and set this against the flat not … at all, which leaves no room.', true, 'It analyses words in both quotations and shows what each does to its reader.'],
          ['Mention that the article also has long sentences and that the email also has short ones.', false, 'True, but it adds a feature without an effect or a reason.'],
          ['Replace polite with very polite and effective.', false, 'A stronger word is not a stronger analysis.']
        ]
      }
    ]
  };
})();

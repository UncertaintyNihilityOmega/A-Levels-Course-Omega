/* set "diary" for lang-annotate: the student nurse's entry (chapter englang.text.lives, the diary example) */
(function () {
  'use strict';
  const SETS = window.LangAnnotate = window.LangAnnotate || {};

  SETS.diary = {
    title: 'A diary entry after a first night shift',
    passage: 'Home 8.10. [[feet|Shoes off in the hall. Can\'t feel feet.]] … Sister R. showed me the drugs trolley and then the kettle, [[order|in that order of importance]]. … B. saw. [[worse|B. pretended not to, which was worse.]] … [[nurse|they think I am a nurse]]. … Curtains don\'t meet. Postman. Dog next door. [[sleep|Sleep, idiot.]]',
    items: {
      feet: {
        features: [
          ['Imperatives', false, 'Nobody is being told to take shoes off. These report what happened.'],
          ['Ellipsis: subjects and other words are left out', true, 'Yes: I took my shoes off and I cannot feel my feet are both cut down.'],
          ['A passive', false, 'Neither sentence has be plus a past participle.']],
        comments: [
          ['It makes the reader feel as if they are there.', false, 'Any detail might. What does the clipped grammar show about the writer now?'],
          ['The clipped fragments sound like someone too tired for whole sentences, writing for no one who needs them.', true, 'It links the grammar to exhaustion and to the private reader.'],
          ['It shows that the writer has bad grammar.', false, 'Ellipsis is a normal, rule-governed feature of private writing.']]
      },
      order: {
        features: [
          ['A dry, ironic comment added after the facts', true, 'Yes: it ranks the kettle above the drugs, or pretends to.'],
          ['A tag question', false, 'There is no question here.'],
          ['A simile', false, 'Nothing is compared with like or as.']],
        comments: [
          ['It gives more information about the ward.', false, 'It gives very little information. What attitude does it show?'],
          ['It shows that the nurse dislikes Sister R.', false, 'The tone is amused and accepting. Dislike is not shown.'],
          ['The mock-serious ranking shows that the writer can still joke, and that ward life has its own priorities which a newcomer is learning.', true, 'It names the tone and connects it to being new.']]
      },
      worse: {
        features: [
          ['A conditional sentence', false, 'There is no if.'],
          ['A rhetorical question', false, 'This is a statement.'],
          ['A relative clause that passes judgement on the whole action', true, 'Yes: which refers back to pretending not to see.']],
        comments: [
          ['It is a short sentence for effect.', false, 'For what effect? Look at the last three words.'],
          ['It explains who B. is.', false, 'B. stays only an initial. That is part of the privacy.'],
          ['The added clause shows that kindness can hurt a proud beginner: being ignored tells the writer that the mistake was too bad to mention.', true, 'It examines the clause and reads the feeling behind it.']]
      },
      nurse: {
        features: [
          ['Direct speech from a patient', false, 'Nobody says this aloud. It is the writer\'s own thought.'],
          ['A hyperbole', false, 'Nothing is exaggerated. She is, in fact, training to be one.'],
          ['Reported thought, with they set against I', true, 'Yes: the thought is introduced by thinking, and the two pronouns separate the writer from the others.']],
        comments: [
          ['It informs the reader of her job.', false, 'The reason she writes it is not to inform herself of her job.'],
          ['It shows the gap between how others see the writer and how she feels, the fear under all the small details.', true, 'It uses the pronouns and finds the centre of the entry.'],
          ['It shows she is proud of being a nurse.', false, 'The setting, alone at 4 a.m. after mistakes, points to doubt more than pride.']]
      },
      sleep: {
        features: [
          ['A declarative', false, 'It does not state a fact; it gives an order.'],
          ['An imperative addressed to the writer herself', true, 'Yes: a command with a name-like insult, aimed inward.'],
          ['An address to a named reader', false, 'No reader is named. Who else could be awake and reading?']],
        comments: [
          ['It ends the entry neatly.', false, 'A diary rarely seeks neatness. What does the word idiot do?'],
          ['It shows that she is angry with the postman.', false, 'The list of noises explains why she cannot sleep. The insult is aimed at herself.'],
          ['The rough affection of the self-command shows someone coaching herself after a hard night, and the entry simply stops there, as a diary can.', true, 'It reads the tone and links the ending to the form.']]
      }
    }
  };
})();

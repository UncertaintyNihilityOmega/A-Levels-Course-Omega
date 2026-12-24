/* set "news" for lang-annotate: the investigative article about bin collections (chapter englang.text.inform, Text A) */
(function () {
  'use strict';
  const SETS = window.LangAnnotate = window.LangAnnotate || {};

  SETS.news = {
    title: 'Text A, headline and paragraphs 1, 4, 7 and 9',
    passage: '[[head|Two bins, one lorry]]. … Then he hooks up the blue one. [[same|Same lorry. Same opening. Same crunch.]] … [[know|What happened to the loads inside the gates we do not know.]] … “On occasion, [[press|operational pressures have required collections to be consolidated]],” a spokesperson said. … None of this proves that every blue bin in Sallowick has met the same fate. [[does|It does suggest]] that a rule written into the contract has not been followed.',
    items: {
      head: {
        features: [
          ['A simple sentence with a main verb', false, 'There is no verb at all, only two noun phrases.'],
          ['Two parallel noun phrases that set two against one', true, 'Yes: number plus noun, twice, with no verb.'],
          ['A noun stack', false, 'A noun stack puts several nouns in front of another noun. Here each noun has only a number before it.']],
        comments: [
          ['It is short and catches the eye.', false, 'So do most headlines. What does this shape make you see?'],
          ['It tells the reader that the article is about bins and lorries.', false, 'This only repeats the content.'],
          ['The bare numbers make the contradiction visible before any accusation: two kinds of waste were meant to travel apart.', true, 'It explains the effect of the pattern and ties it to the charge the article will make.']]
      },
      same: {
        features: [
          ['Three minor sentences with the same opening word', true, 'Yes: no main verb, and Same is repeated at the start of each.'],
          ['A tag question', false, 'There is no question here.'],
          ['Three similes', false, 'Nothing is compared using like or as.']],
        comments: [
          ['The repeated word insists that nothing was kept apart, and the closing sound, crunch, suggests that nothing can be sorted afterwards.', true, 'It joins the pattern to the sound word and to the meaning of this story.'],
          ['The list of three emphasises the point and engages the reader.', false, 'Emphasis of what? Engages is true of any text.'],
          ['It makes the lorry sound large and frightening.', false, 'The point is not the size of the lorry. Look at what is repeated.']]
      },
      know: {
        features: [
          ['A passive clause', false, 'The reporters are the subject and they do the not knowing. The sentence is active.'],
          ['A rhetorical question', false, 'It begins with What, but it is a statement, with a full stop.'],
          ['Fronting: the object clause is placed before the subject', true, 'Yes: the usual order would be We do not know what happened.']],
        comments: [
          ['It shows that the reporters did a poor job.', false, 'The admission works the other way. Who trusts a writer who says where the evidence stops?'],
          ['Putting the gap in knowledge first makes it impossible to miss, so the firmer claims elsewhere seem more reliable.', true, 'It explains the word order and its effect on trust.'],
          ['It creates mystery, so the reader wants to read on.', false, 'Read on could be said of anything. What does this do for the accusation?']]
      },
      press: {
        features: [
          ['Plain, informal speech', false, 'Operational and consolidated are long, formal, Latinate words.'],
          ['A formal quotation in which pressures, not people, are the actors', true, 'Yes: pressures require, and no one is shown deciding.'],
          ['An imperative', false, 'Nobody is being told to do anything.']],
        comments: [
          ['The jargon makes it hard to understand.', false, 'It is understandable. What does it avoid saying?'],
          ['It shows that the reporter thinks the company is dishonest.', false, 'These are the company\'s words, not the writer\'s. The writer\'s view shows in what follows.'],
          ['The wording turns mixing the bins into something that circumstances did, and the plain word mixed never appears.', true, 'It names who is kept out of sight and what is renamed.']]
      },
      does: {
        features: [
          ['An emphatic do with a cautious verb', true, 'Yes: does adds stress, while suggest stays careful.'],
          ['A hedge only', false, 'Suggest is cautious, but does pushes the other way. Look at both words.'],
          ['A question auxiliary', false, 'This is a statement. Does is here for stress.']],
        comments: [
          ['It adds emphasis to the sentence.', false, 'Say what is being stressed, and against what.'],
          ['It answers the concession just before it: not everything is proved, but something serious is, and the careful verb keeps the claim defensible.', true, 'It links the stress to the previous sentence and to the risk the paper runs.'],
          ['It proves that the company broke the law.', false, 'The text speaks of a rule in a contract not being followed, and says suggest. Do not claim more than it does.']]
      }
    }
  };
})();

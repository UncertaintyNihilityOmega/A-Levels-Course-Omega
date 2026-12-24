/* set "depot" for lang-annotate: the retiring driver's speech (chapter englang.voice, Text A) */
(function () {
  'use strict';
  const SETS = window.LangAnnotate = window.LangAnnotate || {};

  SETS.depot = {
    title: 'Text A, paragraphs 1, 5, 7, 10 and 12',
    passage: 'It means I\'ll be along in twelve, [[late|with two more of me right behind]]. … So: thank you, management. [pause] That\'s it. [[thanks|That was the thank you.]] … He said, “[[off|I seem to have nowhere to get off.]]” … Ninety seconds. [[ninety|Nobody in that office has ever died of ninety seconds.]] … Right. That\'s me. Look after each other. [[step|Mind the step.]]',
    items: {
      late: {
        features: [
          ['A rhetorical question', false, 'There is no question here. It is a statement.'],
          ['A comparison of the speaker to a late bus, built on shared knowledge', true, 'Yes: the speaker talks of themselves as a bus, and the joke needs listeners to know that late buses come in a bunch.'],
          ['An imperative', false, 'Nothing is being asked or told to anyone. The verb is will be, earlier in the sentence.']],
        comments: [
          ['The speaker turns the depot\'s oldest complaint on themselves, so colleagues laugh at the speaker first and the room relaxes.', true, 'It names the shared knowledge, the target of the joke and what it does for this speech.'],
          ['It is funny and grabs the audience\'s attention.', false, 'Any joke could do that. What makes this one funny, and to whom?'],
          ['It shows that the speaker was late.', false, 'This retells the content. Explain how the image works on these listeners.']]
      },
      thanks: {
        features: [
          ['Hyperbole', false, 'Nothing is exaggerated. The sentence says less, not more.'],
          ['Anaphora', false, 'No group of clauses starts with the same words here.'],
          ['Anticlimax: a build-up that falls to almost nothing', true, 'Yes: Kemi asked for thanks, listeners expect a speech, and one polite clause is the whole of it.']],
        comments: [
          ['The short sentence adds emphasis.', false, 'Emphasis of what? Say what is being made small.'],
          ['By announcing that the thank-you is over, the speaker makes its shortness the joke and clears the way for the thanks that matter.', true, 'It explains both the irony and the structural job: the hinge to the sincere half.'],
          ['It shows that the speaker dislikes all managers and is angry.', false, 'The tone is teasing, and the room is invited to smile. Anger is not proved.']]
      },
      off: {
        features: [
          ['Direct speech with a hedging verb, seem', true, 'Yes: the old man\'s own words are quoted, and seem softens the claim.'],
          ['Free indirect style', false, 'The words are inside speech marks with He said, so they are direct speech.'],
          ['A rhetorical question', false, 'This is a statement, not a question.']],
        comments: [
          ['It makes the audience feel sad.', false, 'Perhaps, but how? Look at the words he chooses.'],
          ['It shows he has lost his way and needs directions.', false, 'He knows the route. The problem is that there is nowhere he wants to go.'],
          ['The everyday language of bus travel carries his loss, and the polite, puzzled seem makes it quieter and therefore more moving.', true, 'It examines the word seem and the choice of bus language.']]
      },
      ninety: {
        features: [
          ['A list of three', false, 'There is one claim here, not three items.'],
          ['A comic variation on a saying, with the absolute words nobody and ever', true, 'Yes: it echoes the saying that nobody ever died of waiting, and nobody and ever make it sweeping.'],
          ['A passive verb', false, 'Nobody has ever died is active: the subject is nobody.']],
        comments: [
          ['An absurdly solemn claim about something tiny mocks the timetable and gives Kacper permission to put a passenger first.', true, 'It shows the clash that makes the joke, its target and its use in the advice.'],
          ['It tells the listeners that waiting is not dangerous.', false, 'True on the surface, but why say something so obvious at a leaving party?'],
          ['It is sarcasm that shows the speaker hates the office.', false, 'It teases the office, but its aim is to give Kacper permission. Name the purpose.']]
      },
      step: {
        features: [
          ['A question', false, 'It is an instruction in form, with no question.'],
          ['A metaphor about the speaker\'s health', false, 'Nothing about health is said. Start with the plain form.'],
          ['An imperative that is also a set phrase of the job', true, 'Yes: drivers say it to passengers every day.']],
        comments: [
          ['It is a short ending that sums up the speech.', false, 'It sums up nothing by itself. Say who usually hears it and who hears it now.'],
          ['Said to colleagues instead of passengers, and by the one who is leaving, the routine warning becomes a farewell that refuses to be grand.', true, 'It tracks the change of audience and links it to the speaker\'s own exit and persona.'],
          ['It warns listeners that there is a real step by the door.', false, 'Possibly, but the placing at the end asks for more than the literal reading.']]
      }
    }
  };
})();

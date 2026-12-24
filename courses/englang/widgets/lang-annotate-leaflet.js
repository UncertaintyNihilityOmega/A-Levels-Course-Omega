/* set "leaflet" for lang-annotate: the old-tools leaflet (chapter englang.text.persuade, Text A) */
(function () {
  'use strict';
  const SETS = window.LangAnnotate = window.LangAnnotate || {};

  SETS.leaflet = {
    title: 'Text A, sections 1, 2, 4, 6 and 10',
    passage: '[[bored|Your saw is bored.]] … [[judge|We\'re not judging. We\'ve all got that drawer.]] … He left our workshop with a canvas roll holding two saws, four chisels, a square, a mallet and [[older|a plane older than his mother]]. … “But I might need it.” [[course|Of course you might.]] Keep the ones you use. … [[shift|Give it a second shift.]]',
    items: {
      bored: {
        features: [
          ['Personification in a short declarative', true, 'Yes: bored is a human feeling, given to a tool in a four-word statement.'],
          ['A simile', false, 'There is no like or as: the saw is not compared, it is spoken of as if it felt things.'],
          ['An imperative', false, 'It states something. It gives no instruction.']],
        comments: [
          ['It grabs the reader\'s attention.', false, 'Every headline tries to. How does this one do it?'],
          ['Calling the tool bored, not the owner careless, raises the fact that the saw is idle without accusing anyone.', true, 'It explains the choice of word and the resistance it gets round.'],
          ['It shows that saws are boring objects.', false, 'Bored and boring are different. The saw feels it; the reader is not being told it is dull.']]
      },
      judge: {
        features: [
          ['Inclusive we, after a denial', true, 'Yes: we\'ve all got that drawer puts the charity among the readers.'],
          ['Exclusive we', false, 'We at the charity alone would be exclusive. All includes the reader.'],
          ['Hypophora', false, 'No question is asked and answered here.']],
        comments: [
          ['The friendly tone makes the reader like the charity.', false, 'Name what caused the worry first. Why does the reader need reassurance here?'],
          ['It shows that the charity\'s workers have too much clutter at home.', false, 'This takes the words literally. They are a way of standing beside the reader.'],
          ['After listing the reader\'s own unused things, it removes the sting by sharing the fault, so the reader can agree without feeling caught.', true, 'It links the line to the list before it and to the problem of feeling judged.']]
      },
      older: {
        features: [
          ['A noun phrase with a comparison of age', true, 'Yes: plane is the head, and older than his mother compares its age.'],
          ['An exaggeration that nobody could believe', false, 'Tools often outlast a generation. This is plausible.'],
          ['A rhetorical question', false, 'There is no question.']],
        comments: [
          ['It turns age, which could make a tool seem worthless, into a sign of value and history.', true, 'It answers the doubt that old things are no use and fits the gift-across-generations theme.'],
          ['It tells us how old the plane is.', false, 'It does not give a number. It compares, and the comparison chosen matters.'],
          ['It suggests that Joseph\'s mother is very old.', false, 'She is the yardstick, not the subject.']]
      },
      course: {
        features: [
          ['Concession: agreeing with an objection before answering it', true, 'Yes: of course grants the reader\'s point.'],
          ['A tag question', false, 'There is no question tagged on.'],
          ['An imperative', false, 'You might is a statement with a modal verb.']],
        comments: [
          ['It sounds polite and nice.', false, 'Polite, yes. What does being polite achieve at this point?'],
          ['By granting the strongest reason for keeping a tool, the voice earns the right to limit it in the next sentences.', true, 'It explains the order: concede, then narrow with Keep the ones you use.'],
          ['It gives up the argument and tells readers to keep everything.', false, 'Read on: the next sentences narrow what to keep.']]
      },
      shift: {
        features: [
          ['An imperative that puns on shift, a period of work', true, 'Yes: a shift is a turn of work, and the charity is called Second Shift.'],
          ['An oxymoron', false, 'No two opposite words are placed together.'],
          ['A passive sentence', false, 'Give is an active imperative.']],
        comments: [
          ['It tells readers to hand in tools.', false, 'That is the content. What does the word shift add?'],
          ['The command pushes the reader into buying something.', false, 'Nothing is bought, and the pun keeps the tone playful and not pushy.'],
          ['The pun gives the idle saw a new working life and echoes the charity\'s name, so the closing request feels generous and complete.', true, 'It links the pun, the personification from the headline and the name.']]
      }
    }
  };
})();

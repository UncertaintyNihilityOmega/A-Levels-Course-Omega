/* lit-annotate set "antique": Christina Rossetti, "From the Antique" (englit.rossetti.1). */
(function () {
  'use strict';
  (window.LitAnnotate = window.LitAnnotate || {}).antique = {
    title: 'From the Antique',
    source: 'Christina Rossetti, “From the Antique”',
    passage: 'It’s a weary life, it is, [[said|she said]]:—\n[[blank|Doubly blank]] in a woman’s lot:\n[[wish|I wish and I wish]] I were a man:\n' +
      'Or, better than any being, were not:\n\nWere nothing at all in all the world,\nNot a body and not a soul:\nNot so much as a grain of dust\n' +
      'Or drop of water from pole to pole.\n\nStill the world would [[wag|wag on the same]],\nStill the seasons go and come:\nBlossoms bloom as in days of old,\n' +
      'Cherries ripen and wild bees hum.\n\nNone would miss me in all the world,\nHow much less would care or weep:\nI should be nothing, while all the rest\n' +
      'Would [[weary|wake and weary and fall asleep]].',
    items: {
      said: {
        look: [
          ['Someone else’s two words are placed inside the woman’s complaint.', true, 'The “I” of the poem is being quoted. For a moment there is a reporter between her and us.'],
          ['The woman is speaking to a man who is named later.', false, 'No man is named or addressed anywhere in the poem.'],
          ['The words show that the whole poem is a dialogue between two speakers.', false, 'Only one voice gives the complaint. The other adds “she said” and nothing more.']
        ],
        effect: [
          ['It tells us that a woman is speaking.', false, 'True, but it stops at who. What does the phrase do to the way we hear her?'],
          ['Because her words are reported, we hear them at a small distance, as something one woman said and others may have said before.', true, 'It takes a tiny phrase, says what it changes and connects it to the old-sounding title.'],
          ['She said that life was weary and that she wished she were a man.', false, 'A retelling of the first stanza. The phrase itself is not examined.']
        ]
      },
      blank: {
        look: [
          ['A word for emptiness is doubled by the word before it.', true, '“Blank” means empty, without anything written or seen. “Doubly” says that a woman gets twice the share of it.'],
          ['The word describes the colour of the woman’s clothes.', false, 'Nothing here is about clothes or colour. “Lot” means the share of life that falls to a person.'],
          ['The speaker says that life is equally empty for everyone.', false, '“Doubly … in a woman’s lot” says that it is emptier for a woman.']
        ],
        effect: [
          ['This is a powerful word choice that engages the reader.', false, '“Powerful” and “engages” would fit any word.'],
          ['The speaker feels that a woman’s life is empty.', false, 'A fair paraphrase. It does not say what the word choice adds.'],
          ['“Blank” offers no detail at all, so the emptiness cannot even be described, and “Doubly” makes it a matter of being a woman as well as being alive.', true, 'It reads two words together and says what each contributes.']
        ]
      },
      wish: {
        look: [
          ['The verb is said twice, joined by “and”.', true, 'It could have been said once. The second “wish” adds no new information, only more of the same.'],
          ['The line asks a question that the next line answers.', false, 'There is no question here. It is a statement of a wish.'],
          ['The speaker says that she used to wish and has now stopped.', false, 'The present tense “wish” shows that the wishing goes on.']
        ],
        effect: [
          ['Repetition is used to emphasise the point and make it flow.', false, 'Which point, and how? “Flow” is praise with nothing inside it.'],
          ['The doubled verb sounds like a wish gone round many times without result, which makes the leap to wishing not to exist sound like weariness more than a sudden outburst.', true, 'It links the sound to the feeling and to what comes next in the stanza.'],
          ['She wishes that she were a man, or else that she did not exist.', false, 'This restates the two lines.']
        ]
      },
      wag: {
        look: [
          ['An easy, everyday expression for carrying on as usual.', true, '“Wag on” is relaxed, even cheerful, compared with the grave words of the stanza before.'],
          ['The world would stop moving if she were gone.', false, 'The words say the opposite: it would go on “the same”.'],
          ['The speaker is describing a dog.', false, '“Wag” here means to go along in the ordinary way. It is the world that does it.']
        ],
        effect: [
          ['The casual phrase makes the world sound carelessly content, so that its going on hurts more than if it were described solemnly.', true, 'It hears the register of the words and says what that does to the thought.'],
          ['The world would continue without her.', false, 'Accurate, and only a paraphrase.'],
          ['It shows that the poem is about nature.', false, 'It names a subject and stops.']
        ]
      },
      weary: {
        look: [
          ['Three verbs run together for the life of “all the rest”.', true, '“Weary”, the word of line 1, returns, now as something that everyone else does.'],
          ['Only the speaker falls asleep.', false, 'The line is about “all the rest”, those who are still there.'],
          ['The last line is full of excitement and new hope.', false, 'Waking, tiring and sleeping is a dull round.']
        ],
        effect: [
          ['The list of three is a good way to end a poem.', false, 'Good in what way? Nothing is said about these three words.'],
          ['Other people will wake up, get tired and go to sleep.', false, 'This repeats the line in plainer words.'],
          ['The round of three verbs spreads her weariness to everyone, so the poem ends by suggesting that those who would not miss her are hardly more alive.', true, 'It ties the ending back to the first line and offers a careful reading (“suggesting”).']
        ]
      }
    }
  };
})();

/* lit-annotate set "jude": the boy and the birds in Jude the Obscure, Part 1, Chapter 2 (englit.passage). */
(function () {
  'use strict';
  (window.LitAnnotate = window.LitAnnotate || {}).jude = {
    title: 'The boy and the birds',
    source: 'Thomas Hardy, Jude the Obscure (1895), Part 1, Chapter 2',
    passage: 'He sounded the clacker till [[ache|his arm ached]], and at length his heart grew sympathetic with the birds’ thwarted desires. ' +
      'They seemed, [[himself|like himself]], to be living in a world which [[want|did not want them]]. Why should he frighten them away? ' +
      'They took upon more and more the aspect of gentle [[friends|friends and pensioners]]—the only friends he could claim as being in the least degree ' +
      'interested in him, for [[aunt|his aunt had often told him that she was not]]. He ceased his rattling, and they alighted anew.',
    items: {
      ache: {
        look: [
          ['The narrator tells us about the boy’s body before telling us about his feelings.', true, 'The tired arm comes first, and “at length” then brings the change of heart. The order matters.'],
          ['It is a metaphor for the sadness in his life.', false, 'Nothing is being compared. His arm really aches from shaking the rattle.'],
          ['It is the farmer speaking.', false, 'This is the narrator. The farmer has not yet appeared.']
        ],
        effect: [
          ['This shows that Jude is tired.', false, 'True, but it only says the words again.'],
          ['The ache makes the work real and slow, so that pity grows out of tiredness as well as kindness: he has a child’s body and a child’s limits.', true, 'It links the detail to the change that follows.'],
          ['The detail paints a vivid picture for the reader.', false, '“Vivid picture” could be said of any detail and explains nothing.']
        ]
      },
      himself: {
        look: [
          ['A short comparison, set between commas, that joins the boy to the birds.', true, 'The commas make us pause on it. It is the hinge of the paragraph.'],
          ['A simile that compares the birds to armour.', false, 'The armour comparison is in the paragraph before, about their wings.'],
          ['The narrator proving that the birds really have feelings.', false, 'Notice the word “seemed”: this is how things look to Jude.']
        ],
        effect: [
          ['Jude and the birds are alike.', false, 'This repeats the phrase without saying why it matters.'],
          ['It is used to engage the reader.', false, 'Say what the reader understands, not that the reader is engaged.'],
          ['His pity for the birds is also pity for himself, so that when he feeds them he is giving what nobody gives him.', true, 'This reads the comparison as a sign of the boy’s need, which the rest of the sentence supports.']
        ]
      },
      want: {
        look: [
          ['Four plain words, placed at the end of the sentence.', true, 'No long or learned word softens them. The sentence ends on “not want them”.'],
          ['A long, formal phrase of the kind the narrator uses for the fields.', false, 'These are short everyday words, a child’s words.'],
          ['An exclamation.', false, 'It is a calm statement, which is part of its force.']
        ],
        effect: [
          ['The blunt ending lets the narrator state a large truth about a whole “world” in the simple words a lonely child might think.', true, 'It joins the plain diction, the position and the size of the claim.'],
          ['Jude feels that the world does not want the birds.', false, 'This is paraphrase. It stops where the analysis should start.'],
          ['It makes the writing flow.', false, '“Flow” is not an effect on meaning.']
        ]
      },
      friends: {
        look: [
          ['“Pensioners” means people who live on another’s charity.', true, 'So Jude, who is himself fed by his aunt’s grudging help, now imagines that he has people to provide for.'],
          ['“Pensioners” means that the birds are very old.', false, 'In this older sense a pensioner is someone who is paid or fed by a patron.'],
          ['It is a list of two words with the same meaning.', false, 'A friend is an equal; a pensioner depends on you.']
        ],
        effect: [
          ['Jude thinks of the birds as friends.', false, 'True, but it retells the phrase.'],
          ['The pair of nouns gives the child two roles at once, companion and protector, and both show how much he wants to matter to someone.', true, 'It weighs both words and draws one idea from the pair.'],
          ['The writer uses a clever technique here.', false, 'Name the technique and what it does, or say nothing about it.']
        ]
      },
      aunt: {
        look: [
          ['A fact about the aunt is slipped in at the end, after the word “for”, as a reason.', true, 'The cruelty arrives as an explanation, in the calmest part of the sentence.'],
          ['It is direct speech from the aunt.', false, 'Her words are reported. There are no speech marks.'],
          ['It is the narrator’s guess about what the aunt might think.', false, 'The text says that she had told him, and often.']
        ],
        effect: [
          ['His aunt is not interested in him.', false, 'This is only the fact again.'],
          ['The aunt is a flat character.', false, 'A label is not an effect. Ask what the clause does here.'],
          ['Reporting it so quietly, with “often”, shows that rejection is ordinary to him, and explains why a flock of rooks can count as friends.', true, 'Tone, one word and the link to the friendship are all used.']
        ]
      }
    }
  };
})();

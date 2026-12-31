/* lit-annotate set "free": free indirect discourse in the first paragraph of "Miss Brill" (englit.prose). */
(function () {
  'use strict';
  (window.LitAnnotate = window.LitAnnotate || {}).free = {
    title: 'Whose voice is it?',
    source: 'Katherine Mansfield, “Miss Brill”, from the first paragraph',
    passage: '[[hand|Miss Brill put up her hand and touched her fur]]. [[thing|Dear little thing]]! It was nice to feel it again. ' +
      'She had taken it out of its box that afternoon, shaken out the moth-powder, given it a good brush, and rubbed the life back into the dim little eyes. ' +
      '“What has been happening to me?” [[eyes|said the sad little eyes]]. [[sweet|Oh, how sweet it was]] to see them snap at her again from the red eiderdown!... ' +
      'But the nose, which was of some black composition, wasn’t at all firm. It must have had a knock, somehow. [[mind|Never mind]]—a little dab of black ' +
      'sealing-wax when the time came—when it was absolutely necessary....',
    items: {
      hand: {
        look: [
          ['It reports an action that anyone watching could see.', true, 'No feeling or private wording is in it. This is plain narration, and it is a useful contrast with what comes next.'],
          ['It is free indirect discourse, because it uses “her”.', false, 'The third person alone is not enough. Free indirect discourse carries a character’s own words or feelings.'],
          ['It is direct speech.', false, 'Nothing is spoken and there are no speech marks.']
        ],
        effect: [
          ['This sentence helps the story to flow.', false, 'It could be said of almost any sentence, and names no effect.'],
          ['The calm, outside report lets the next two exclamations stand out as her own voice breaking in.', true, 'It compares two kinds of telling and says what the change does.'],
          ['Miss Brill touches the fur that she is wearing.', false, 'This only says again what happens.']
        ]
      },
      thing: {
        look: [
          ['An exclamation with no verb and no “she thought”, in words of affection.', true, 'These are the words she might say to a pet. A neutral narrator would not call a fur collar “dear”.'],
          ['The narrator’s calm description of the fur.', false, 'The warmth and the exclamation mark belong to someone who is fond of it.'],
          ['Reported speech, announced by a verb of saying.', false, 'No verb of saying or thinking comes before it.']
        ],
        effect: [
          ['Miss Brill likes her fur very much.', false, 'True, but it only translates the words.'],
          ['The exclamation is a powerful technique.', false, '“Powerful” is praise, not an effect.'],
          ['We fall inside her fondness without warning, and may notice that she talks to an object as if it were company.', true, 'It gives sympathy from inside and a little distance from outside at once.']
        ]
      },
      eyes: {
        look: [
          ['The glass eyes of the fur are given a voice and a feeling.', true, 'The fur cannot speak. The voice is one that Miss Brill is inventing for it, which is personification inside her point of view.'],
          ['An animal in the story really speaks.', false, 'This is a fur collar with artificial eyes, taken out of a box. The speech is imagined.'],
          ['The narrator says that the eyes are broken.', false, 'It is the nose that is not firm, a few lines later.']
        ],
        effect: [
          ['The eyes ask what has been happening to them.', false, 'This repeats the line.'],
          ['Her habit of giving objects a voice hints at loneliness and prepares the ending, when she thinks she hears something crying.', true, 'It links the detail to character and to the structure of the story.'],
          ['Personification is used here to engage the reader.', false, 'Naming a device and adding “engage” explains nothing.']
        ]
      },
      sweet: {
        look: [
          ['“Oh” and “how sweet” are her own delighted reaction, kept in the past tense.', true, 'Change “was” to “is” and you have speech: “Oh, how sweet it is!” That is the test for free indirect discourse.'],
          ['A fact about the taste of something.', false, '“Sweet” here means charming.'],
          ['Direct speech, because it has “Oh” in it.', false, 'There are no speech marks, and the verb is “was”, not “is”.']
        ],
        effect: [
          ['It shows that she is happy.', false, 'A label, with nothing about how the telling works.'],
          ['The sentence is very descriptive and paints a picture.', false, 'It could be said of nearly anything.'],
          ['The childlike delight comes in her own rhythm, so that the later cruelty will fall on a feeling we have already shared.', true, 'It says whose words these are and what they set up.']
        ]
      },
      mind: {
        look: [
          ['The phrase we use to comfort ourselves or someone else, with no tag.', true, 'She is brushing aside the damage to the nose. The narrator does not announce that she does.'],
          ['An order from the narrator to the reader.', false, 'The narrator of this story does not address us. The words are part of Miss Brill’s thought.'],
          ['The first words of a speech by another person.', false, 'Nobody else is there: she is remembering taking the fur out of its box.']
        ],
        effect: [
          ['She decides not to worry about the nose.', false, 'A paraphrase.'],
          ['Her quick self-comfort lets us see her covering a fault, as she will try to keep up her picture of a pleasant Sunday.', true, 'A small verbal habit is connected to a larger pattern.'],
          ['The dash is used effectively.', false, 'What does the dash do, and for whom?']
        ]
      }
    }
  };
})();

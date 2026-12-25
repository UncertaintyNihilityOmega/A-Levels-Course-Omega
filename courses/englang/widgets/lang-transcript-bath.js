/* lang-transcript set "bath": an invented bath-time conversation, written for this course (englang.cla.sounds).
   Format: see the header of lang-transcript.js. checks/englang.cla.sounds.py proves every /child=word/ form. */
(window.LangTranscript = window.LangTranscript || {}).bath = {
  title: 'Bath time',
  intro: 'Written for this course: Kofi (2;9) is in the bath with a toy boat, a rubber duck and a plastic cup. His dad is kneeling beside him.',
  lines: [
    { who: 'dad', text: 'ready to _wash_ that hair ↗', notes: {
      stress: 'Dad pushes “wash”, the event he is preparing Kofi for.',
      up: 'The rise makes a question of it: it invites Kofi to agree before anything happens.' } },
    { who: 'kofi', text: 'no (.) me /wɒsɪŋ=washing/ duck', notes: {
      pause: 'After “no”, a tiny gap before he offers his own plan.',
      sound: '/wɒsɪŋ/ for washing /wɒʃɪŋ/: the fricative /ʃ/ is fronted to /s/. The word ending -ing is in place.' } },
    { who: 'dad', text: 'oh (.) youre washing the duck (1) is he //very dirty ↗//', notes: {
      pause: ['A micropause as Dad takes in the answer and accepts it.', 'One second: time for Kofi to look at the duck, and a turn Dad offers him.'],
      overlap: 'Kofi starts answering while Dad is still asking. It is eager, not rude: the two are on the same topic.',
      up: 'A question about the duck: Dad follows Kofi’s topic instead of returning to hair.' } },
    { who: 'kofi', text: '//he _dirty_// (.) he go in mud', notes: {
      overlap: 'He knows the answer before the question ends and says it over Dad’s last words.',
      stress: 'He takes up Dad’s word “dirty” and stresses it: yes, very.',
      pause: 'A short break before he adds the reason, a new clause.' } },
    { who: 'dad', text: '[gasps] in the mud ↗ (.) poor duck', notes: {
      action: 'A pretend gasp: Dad joins the story and shows that Kofi’s news matters.',
      up: 'The rise repeats and checks Kofi’s words, and adds the determiner “the”.',
      pause: 'A tiny stop between the question and the sympathy.' } },
    { who: 'kofi', text: '<pours water from a cup> more /wɔːwɔː=water/', notes: {
      context: 'The action shows what the words are about: without it, “more water” could be a request.',
      sound: '/wɔːwɔː/ for water /wɔːtə/: reduplication of the first syllable.' } },
    { who: 'dad', text: 'more water (.) °careful° (.) not on the //floor//', notes: {
      pause: ['A gap after repeating Kofi’s words in the adult form.', 'Another short gap before the warning gets its reason.'],
      quiet: 'A soft warning: it steers Kofi without spoiling the game.',
      overlap: 'Kofi splashes before Dad finishes the warning.' } },
    { who: 'kofi', text: '//SPLASH// [laughs]', notes: {
      overlap: 'The shout covers Dad’s word “floor”: the fun wins for a moment.',
      loud: 'Capitals: he shouts the sound of what he is doing.',
      action: 'Laughter shows that the splash is a joke he expects Dad to share.' } },
    { who: 'dad', text: '[laughs] you got me (.) my socks are all wet', notes: {
      action: 'Dad laughs too, so the splash is treated as play.',
      pause: 'A beat between taking the joke and reporting the damage.' } },
    { who: 'kofi', text: 'daddy sock wet', notes: {} },
    { who: 'dad', text: 'daddys socks _are_ wet (.) very wet', notes: {
      stress: 'Dad stresses “are”, the verb Kofi left out, and shows it in a full sentence without saying that anything was wrong.',
      pause: 'A short gap before he adds “very”.' } },
    { who: 'kofi', text: 'where boat gone ↗', notes: {
      up: 'A question made with a question word and a rising voice. The auxiliary “has” is not there yet.' } },
    { who: 'dad', text: 'hmm (2) where do _you_ think it is ↗', notes: {
      pause: 'Two seconds of pretend thinking: it gives Kofi time and keeps the mystery going.',
      stress: 'The stress on “you” hands the question back: Kofi is to find the answer.',
      up: 'The rise keeps the turn open for Kofi.' } },
    { who: 'kofi', text: '<points under the bubbles> in /deə=there/', notes: {
      context: 'The point does the work that “there” needs: it shows where.',
      sound: '/deə/ for there /ðeə/: the fricative /ð/ is stopped to /d/.' } },
    { who: 'dad', text: 'under the bubbles (.) there it is ↗', notes: {
      pause: 'A gap between naming the place and finding the boat.',
      up: 'An excited rise: discovery, not a real question.' } },
    { who: 'kofi', text: 'my /bəʊ=boat/ (.) my boat', notes: {
      sound: '/bəʊ/ for boat /bəʊt/: the final consonant is missing.',
      pause: 'After the pause he says the word again, this time with its /t/: he repairs it himself.' } },
    { who: 'dad', text: 'thats your boat (.) your _blue_ boat', notes: {
      pause: 'A short gap before Dad adds new information.',
      stress: 'The new word, the colour, carries the stress.' } },
    { who: 'kofi', text: '/buː=blue/ boat /tiːp=sleep/ now', notes: {
      sound: ['/buː/ for blue /bluː/: the cluster /bl/ is reduced to /b/. He takes up Dad’s new word at once.', '/tiːp/ for sleep /sliːp/: the cluster loses /l/ and the fricative /s/ is stopped to /t/. Two processes in one word.'] } },
    { who: 'dad', text: 'the blue boat is going to sleep ↗ (.) °night night boat°', notes: {
      up: 'Dad checks the new story and accepts it.',
      pause: 'A gap as the game turns to bedtime.',
      quiet: 'He lowers his voice as if the boat really is asleep.' } },
    { who: 'kofi', text: '°night night° ↘', notes: {
      quiet: 'Kofi copies the quiet voice: he has understood the pretend.',
      down: 'The fall closes the little ritual.' } }
  ],
  questions: [
    { q: 'Which line shows Kofi repairing his own word?', answer: 16,
      why: 'He first says /bəʊ/ without the final /t/, pauses, and says boat in full. Nobody asked him to.',
      hints: { 18: 'Line 18 has two simplified words, but he does not go back to correct either.', 2: 'Line 2 has a simplified word, but he does not say it again.' } },
    { q: 'Which line shows Dad putting back a verb that Kofi left out, and stressing it?', answer: 11,
      why: '“daddys socks are wet” turns “daddy sock wet” into a full sentence, with the stress on the missing verb.',
      hints: { 3: 'Line 3 does give a fuller sentence, but no verb there is stressed.', 10: 'Line 10 is Kofi’s own utterance, with the verb missing.', 19: 'Line 19 expands Kofi’s idea, but the stress marks are not there.' } },
    { q: 'Which line has one word with two processes at work at once?', answer: 18,
      why: '/tiːp/ for sleep: the cluster /sl/ is reduced, and then the /s/ is stopped to /t/.',
      hints: { 2: 'Line 2 has one change in washing: /ʃ/ to /s/.', 16: 'Line 16 drops one consonant from boat: one process.', 14: 'Line 14 changes one sound in there: one process.', 6: 'Line 6 is reduplication of water: one process.' } },
    { q: 'Which line shows Dad handing the question back, so that Kofi has to find the answer?', answer: 13,
      why: 'He thinks aloud for two seconds, then stresses “you” and raises his voice: the turn is Kofi’s.',
      hints: { 3: 'Line 3 asks about the duck, but it follows Kofi’s story rather than returning his own question.', 12: 'Line 12 is Kofi asking.' } },
    { q: 'Which line shows Kofi answering before his dad has finished asking?', answer: 4,
      why: 'The // marks show that “he dirty” is said at the same time as the end of Dad’s question.',
      hints: { 8: 'Line 8 overlaps too, but it is a shout during a warning, not an answer to a question.', 3: 'Line 3 is Dad asking: look for the other half of the overlap.' } }
  ]
};

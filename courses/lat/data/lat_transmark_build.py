"""data/lat_transmark_build.py: builds data/lat-transmark.json and widgets/lat-transmark.js from data/lat-transmark.tpl.js.
  py data/lat_transmark_build.py     (run it again after editing the exercises here or the template)
Each exercise is one 5-mark section of Latin (Livy or Ovid), one student translation (written by us), the errors in it (each with a kind, a name, the Latin and the reason),
the mark with its reason and a corrected version. The build checks that the Latin is in data/texts word for word, that every phrase marked is found in the student's English,
that no two errors overlap, and that the mark follows the grid of FACTS 4: one slight error alone = 5; one major error alone = 4; two or more major errors = 3 at most; 2 needs three or more errors."""
import sys, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import text, _norm

SETS = {
 'horatius': ('Horatius at the bridge (Livy 2.10)', [
  dict(id='h1', ref='Livy 2.10.2, section 1 of the Horatius passage', src='livy', refs=['2.10.2'],
       la='pons sublicius iter paene hostibus dedit, ni unus vir fuisset, Horatius Cocles;',
       words='pōns sublicius wooden bridge on piles · iter way · paene almost · nī if not · Horātius Coclēs a Roman, the hero of the story',
       student='The wooden bridge had almost given the enemy a way in, if there had not been one man, Horatius Cocles;',
       errors=[dict(at=['had almost given'], kind='slight', name='tense', la='dedit',
                    why="*dedit* is a perfect: 'gave' (or 'almost gave'). 'Had given' is a pluperfect. One past tense for another is a slight error.")],
       fine=[('a way in', "*iter … dedit* is 'gave a way'. 'A way in' makes the sense clear and is a good rendering."),
             ('if there had not been', "*ni … fuisset* is a pluperfect subjunctive in a condition that did not come true: 'if there had not been'. Correct.")],
       mark=5, whymark="One slight error is allowed, so this is a full 5. Everything else, including the pluperfect after *ni*, is accurate.",
       fix='The wooden bridge almost gave the enemy a way in, if there had not been one man, Horatius Cocles;'),
  dict(id='h2', ref='Livy 2.10.3, section 2 of the Horatius passage', src='livy', refs=['2.10.3'],
       la='qui positus forte in statione pontis, cum captum repentino impetu Ianiculum atque inde citatos decurrere hostes vidisset',
       words='positus placed · forte by chance · statiō guard post · captum captured · repentīnus sudden · Iāniculum the Janiculum, the hill beyond the Tiber · citātus hurrying · dēcurrō I run down',
       student='who, placed by chance at the guard post of the bridge, when he saw the enemy captured by a sudden attack and the Janiculum hurrying down from there',
       errors=[dict(at=['saw'], kind='slight', name='tense', la='vidisset',
                    why="*vidisset* is a pluperfect subjunctive after *cum*: 'had seen'. 'Saw' is one past tense for another, a slight error."),
               dict(at=['the enemy captured', 'the Janiculum hurrying'], kind='major', name='participles with the wrong nouns', la='captum … Ianiculum, citatos … hostes',
                    why="*captum* is neuter and agrees with *Ianiculum* (the hill was captured). *citatos* is masculine plural and agrees with *hostes* (the enemy were hurrying). The student swapped them, twice. It is one mistake repeated, so it counts once: major, because it changes who did what.")],
       fine=[('by chance', "*forte* 'by chance' is kept: a small word, and it is there."), ('from there', "*inde* 'from there', that is from the Janiculum. Correct.")],
       mark=4, whymark="One major error limits a section to 4. The slight error costs nothing, and the repeated major error counts once.",
       fix='who, posted by chance on guard at the bridge, when he had seen the Janiculum captured by a sudden attack and the enemy hurrying down from it'),
  dict(id='h3', ref='Livy 2.10.4, section 4 of the Horatius passage', src='livy', refs=['2.10.4'],
       la='obsistens obtestansque deum et hominum fidem testabatur nequiquam deserto praesidio eos fugere;',
       words='obsistō I stand in the way · obtestor I appeal to · fidēs good faith · testor I declare · nēquīquam in vain · dēserō, dēsertus I abandon · praesidium guard post',
       student='standing in the way and appealing to the faith of god and men, he was testing in vain the abandoned guard, that they fled;',
       errors=[dict(at=['god'], kind='slight', name='number', la='deum',
                    why="*deum* is a short form of *deorum*, 'of gods'. The student took it for a singular. Where the number hardly matters it is slight."),
               dict(at=['he was testing'], kind='major', name='wrong meaning', la='testabatur',
                    why="*testor* is 'I declare, I bear witness', not 'I test'. A wrong meaning that changes the sense is major."),
               dict(at=['the abandoned guard, that they fled;'], kind='major', name='construction lost', la='deserto praesidio eos fugere',
                    why="*eos fugere* is an indirect statement, 'that they fled', and *deserto praesidio* is an ablative absolute, 'their post having been abandoned'. The student has made the guard the object of 'testing' and lost both constructions. Major.")],
       fine=[('standing in the way', "*obsistens* 'standing in the way'. Correct."), ('appealing to', "*obtestans* 'appealing to'. Correct, and the participle is kept."), ('in vain', "*nequiquam* 'in vain': the right word, though it belongs with 'fled', not with 'testing'. The mistake is counted in the error below.")],
       mark=3, whymark="Two major errors in one short section are likely to limit the mark to 3 (the 2025 report). The slight error adds nothing.",
       fix='standing in their way and appealing to the good faith of gods and men, kept declaring that they fled in vain, now that their post was abandoned;'),
  dict(id='h4', ref='Livy 2.10.4, section 5 of the Horatius passage', src='livy', refs=['2.10.4'],
       la='si transitum pontem a tergo reliquissent, iam plus hostium in Palatio Capitolioque quam in Ianiculo fore.',
       words='trānseō, trānsīre, trānsiī, trānsitus I cross · tergum back · plus hostium more of the enemy · Palātium the Palatine hill · Capitōlium the Capitol · fore = futurum esse, to be going to be',
       student='if the enemy crossed the bridge, there were more of them on the Palatine and the Capitol and on the Janiculum.',
       errors=[dict(at=['the enemy'], kind='major', name='wrong subject', la='si … reliquissent',
                    why="The subject of *reliquissent* is 'they', the Romans who are running away (*eos* in the section before). Horatius warns them: if they cross and leave the bridge behind them, the enemy will follow. Major."),
               dict(at=['the bridge,'], kind='major', name='a phrase left out', la='a tergo reliquissent',
                    why="*transitum pontem* is 'the bridge, once crossed', but the clause has its own verb: *a tergo reliquissent*, 'left it behind them'. The whole phrase is missing. Major."),
               dict(at=['there were'], kind='major', name='tense, and a word left out', la='iam … fore',
                    why="*fore* is a future infinitive in an indirect statement: 'there would be'. 'Were' is the wrong tense. *iam*, here 'soon', is also missing. Major."),
               dict(at=['and on the Janiculum.'], kind='major', name='comparison lost', la='quam in Ianiculo',
                    why="*quam* after *plus* is 'than': more of the enemy in the city than on the hill outside. 'And' puts them everywhere at once. Major.")],
       fine=[('crossed', "'Crossed the bridge' is a fair way to give *transitum pontem*, 'the bridge, once crossed'."), ('more of them', "*plus hostium* 'more of the enemy': correct, since 'them' is the enemy."), ('on the Palatine and the Capitol', "*in Palatio Capitolioque* 'on the Palatine and the Capitol'. Correct.")],
       mark=2, whymark="Four major errors in one short section. The bridge, 'more of the enemy' and two of the places are right, but who crosses, when it will happen and the comparison are lost: less than half of the sense, so 2.",
       fix='that if they crossed the bridge and left it behind them, there would soon be more of the enemy on the Palatine and the Capitol than on the Janiculum.'),
  dict(id='h5', ref='Livy 2.10.5, section 7 of the Horatius passage', src='livy', refs=['2.10.5'],
       la='obversis comminus ad ineundum proelium armis ipso miraculo audaciae obstupefecit hostes.',
       words='obversus turned towards · comminus at close quarters · ineō I enter · mīrāculum marvel · audācia boldness · obstupefaciō, obstupefēcī I astonish',
       student='with his weapons turned face to face to avoid battle, he astonished the enemy by the very marvel of his boldness.',
       errors=[dict(at=['to avoid'], kind='major', name='wrong meaning', la='ad ineundum proelium',
                    why="*ineundum* is a gerundive of *eo*, *ineo* 'I go into, I enter': 'for entering battle'. 'To avoid' gives the opposite sense. Major.")],
       fine=[('face to face', "*comminus* is 'at close quarters'. 'Face to face' is a good rendering."), ('he astonished the enemy', "*obstupefecit hostes*. Correct."), ('the very marvel of his boldness', "*ipso miraculo audaciae*. Correct.")],
       mark=4, whymark="One major error and nothing else wrong: 4.",
       fix='with his weapons turned towards them at close quarters for joining battle, he astonished the enemy by the very marvel of his boldness.'),
  dict(id='h6', ref='Livy 2.10.6, section 8 of the Horatius passage', src='livy', refs=['2.10.6'],
       la='duos tamen cum eo pudor tenuit, Spurium Larcium ac Titum Herminium, ambos claros genere factisque.',
       words='pudor shame · teneō, tenuī I hold · ambō both · clārus distinguished · genus birth · factum deed',
       student='Two men, however, held shame with him, Spurius Larcius and Titus Herminius, both famous in their family.',
       errors=[dict(at=['held shame'], kind='major', name='subject and object swapped', la='duos … pudor tenuit',
                    why="*pudor* is nominative, the subject; *duos* is accusative, the object. 'Shame held two men'. The student has made the men the subject of 'held'. Major."),
               dict(at=['in their family.'], kind='major', name='a word left out', la='genere factisque',
                    why="*genere factisque* is 'in birth and in deeds'. 'Deeds' is missing, and *genere* is 'birth', which 'family' only half gives. A word left out: major.")],
       fine=[('however', "*tamen* 'however'. Correct: and it would only be slight if it were missing."), ('with him', "*cum eo* 'with him'. Correct."), ('Spurius Larcius and Titus Herminius', "The names are given as in the text.")],
       mark=3, whymark="Two major errors: the section is more than half right, but not mostly right: 3.",
       fix='But shame held two men with him, Spurius Larcius and Titus Herminius, both distinguished in birth and in deeds.'),
 ]),
 'cannae': ('Paullus at Cannae (Livy 22.49)', [
  dict(id='c1', ref='Livy 22.49.7, section 3 of the Cannae passage', src='livy', refs=['22.49.7'],
       la='cape hunc equum, dum et tibi virium aliquid superest et comes ego te tollere possum ac protegere.',
       words='cape take! · vīrēs strength · supersum I am left over · comes companion · tollō I lift · protegō I protect',
       student='take this horse, while you still have a little strength left and I, as your companion, can lift you up and protect you.',
       errors=[dict(at=['a little strength'], kind='slight', name='a word close in meaning', la='virium aliquid',
                    why="*aliquid virium* is 'some strength', 'something of strength'. 'A little' is close in meaning but narrower. A word close to the right meaning is slight.")],
       fine=[('take this horse,', "*cape hunc equum*: *cape* is an imperative, 'take'. Correct."), ('as your companion,', "*comes* is in apposition to *ego*. Correct."), ('lift you up and protect you.', "*te tollere … ac protegere*. Correct, and nothing is left out.")],
       mark=5, whymark="One slight error is allowed: a full 5.",
       fix='take this horse, while you have some strength left and I, as your companion, can lift you up and protect you.'),
  dict(id='c2', ref='Livy 22.49.7, section 2 of the Cannae passage', src='livy', refs=['22.49.7'],
       la='‘Luci Aemili,’ inquit ‘quem unum insontem culpae cladis hodiernae dei respicere debent,',
       words='inquit he said · īnsōns innocent · culpa guilt · clādēs disaster · hodiernus of today · respiciō I look on (with favour) · dēbeō I ought',
       student="'Lucius Aemilius,' he said, 'whom alone the gods ought to regard as guilty of the fault of today's disaster,'",
       errors=[dict(at=['guilty of the fault'], kind='major', name='opposite meaning', la='insontem culpae',
                    why="*insons* is the opposite of 'guilty': *in-* 'not' + *sons* 'guilty'. *insontem culpae* is 'innocent of the guilt'. The gods are to look on him as the one innocent man, so the student has reversed the sense. Major.")],
       fine=[('he said,', "*inquit* 'he said'. Correct."), ('whom alone', "*quem unum*. Correct."), ("of today's disaster,", "*cladis hodiernae*. Correct.")],
       mark=4, whymark="One major error and nothing else wrong: 4.",
       fix="'Lucius Aemilius,' he said, 'you whom alone, innocent of the guilt of today's disaster, the gods ought to regard,'"),
  dict(id='c3', ref='Livy 22.49.11, section 9 of the Cannae passage', src='livy', refs=['22.49.11'],
       la='me in hac strage militum meorum patere expirare, ne aut reus iterum e consulatu sim',
       words='strāgēs slaughter · patior I allow · exspīrō I breathe my last · reus defendant · iterum again · cōnsulātus consulship',
       student='he allows me to breathe my last in this storm of my soldiers, so that I may not be a defendant again after my consulship',
       errors=[dict(at=['he allows'], kind='major', name='imperative taken as a statement', la='patere',
                    why="*patere* is the imperative of *patior*, 'allow (me)!', a request to Lentulus. The consul is speaking in the first person. 'He allows' is wrong in person and mood. Major."),
               dict(at=['storm'], kind='major', name='wrong meaning', la='strage',
                    why="*strages* is 'slaughter, heap of dead'. 'Storm' is a guess that does not fit the story: his soldiers have been cut down. A wrong meaning that changes the sense is major.")],
       fine=[('to breathe my last', "*expirare* 'to breathe out (his life)'. Correct."), ('so that I may not be a defendant again', "*ne … reus iterum … sim* 'lest I be a defendant again'. A good rendering of the negative purpose."), ('after my consulship', "*e consulatu*, 'on leaving my consulship'. Correct.")],
       mark=3, whymark="Two major errors: 3.",
       fix='Let me breathe my last in this slaughter of my soldiers, so that I may not again be a defendant after my consulship'),
  dict(id='c4', ref='Livy 22.49.10, section 7 of the Cannae passage', src='livy', refs=['22.49.10'],
       la='abi, nuntia publice patribus, urbem Romanam muniant ac, priusquam victor hostis advenit, praesidiis firment;',
       words='abī go away! · nūntiā announce! · pūblicē officially · patrēs the senators · mūniō I fortify · praesidium garrison · firmō I strengthen · priusquam before',
       student='Go away, announce to the people that the Roman city is being fortified and, before the victor comes to the enemy, is being strengthened by guards;',
       errors=[dict(at=['to the people'], kind='major', name='wrong meaning, and a word left out', la='publice patribus',
                    why="*patres* here is 'the senators', and *publice* 'officially' is missing. 'The people' is another word altogether. Major."),
               dict(at=['is being fortified'], kind='major', name='mood and construction', la='urbem Romanam muniant',
                    why="*muniant* is a subjunctive, 'let them fortify', an order to the senators. *urbem* is its object. 'Is being fortified' makes the city the subject, in the passive. Major."),
               dict(at=['the victor comes to the enemy,'], kind='major', name='noun taken wrongly', la='victor hostis advenit',
                    why="*victor* is an adjective with *hostis*: 'the victorious enemy arrives'. The student has made *victor* a noun and *hostis* a goal. Major."),
               dict(at=['is being strengthened by guards;'], kind='major', name='mood and construction', la='praesidiis firment',
                    why="*firment* is the second subjunctive: 'let them strengthen (it)', with *praesidiis* 'with garrisons'. 'Is being strengthened' is again a passive statement. Major.")],
       fine=[('Go away,', "*abi* 'go away!'. Correct."), ('the Roman city', "*urbem Romanam*. Correct (the case is lost, but that is the other error).")],
       mark=2, whymark="Four major errors in one short section: less than half is right, so 2.",
       fix='Go, announce publicly to the senators that they should fortify the city of Rome and, before the victorious enemy arrives, strengthen it with garrisons;'),
  dict(id='c5', ref='Livy 22.49.10, section 8 of the Cannae passage', src='livy', refs=['22.49.10'],
       la='privatim Quinto Fabio, Lucium Aemilium praeceptorum eius memorem et vixisse adhuc et mori.',
       words='prīvātim privately · praeceptum instruction · memor mindful (+ genitive) · vīvō, vīxī I live · adhūc up to now',
       student='and privately to Quintus Fabius that Lucius Aemilius, mindful of his instructions, is living up to now and is dying.',
       errors=[dict(at=['is living'], kind='major', name='tense', la='vixisse',
                    why="*vixisse* is a perfect infinitive: 'has lived'. The student wrote a present, 'is living', which cannot go with 'up to now' and loses the sense that he has lived his life and is now dying. A wrong tense is major.")],
       fine=[('and privately', "*privatim* 'privately', with 'and' supplied because *nuntia* in the section before governs it. Good."), ('to Quintus Fabius', "*Quinto Fabio* is dative. Correct."), ('mindful of his instructions,', "*praeceptorum eius memorem*. Correct."), ('is dying.', "*mori* 'is dying': a present infinitive. Correct.")],
       mark=4, whymark="One major error and nothing else wrong: 4.",
       fix='and privately (tell) Quintus Fabius that Lucius Aemilius, mindful of his instructions, has lived up to now and is dying.'),
  dict(id='c6', ref='Livy 22.49.11, section 10 of the Cannae passage', src='livy', refs=['22.49.11'],
       la='aut accusator collegae existam, ut alieno crimine innocentiam meam protegam.’',
       words='accūsātor accuser · collēga colleague · existō I become · aliēnus another\'s · crimen guilt, charge · innocentia innocence · protegō I protect',
       student="or become the accused of my colleague, so as to defend another's innocence by my own guilt.",
       errors=[dict(at=['the accused of my colleague,'], kind='major', name='accuser and accused confused', la='accusator collegae',
                    why="*accusator* is 'accuser' (the one who brings a charge). *collegae* is genitive: 'of my colleague'. Paullus does not want to be the one who blames Varro. Major."),
               dict(at=["another's innocence by my own guilt."], kind='major', name='adjectives with the wrong nouns', la='alieno crimine innocentiam meam',
                    why="*alieno* agrees with *crimine* ('another's guilt') and *meam* with *innocentiam* ('my own innocence'). The student swapped them, which reverses the meaning. Major.")],
       fine=[('or become', "*aut … existam*. Correct."), ('so as to defend', "*ut … protegam*, a purpose clause. Correct.")],
       mark=3, whymark="Two major errors: 3.",
       fix='or become the accuser of my colleague, so as to defend my own innocence by another man\'s guilt.'),
 ]),
 'icarus': ('Icarus (Ovid, Metamorphoses 8)', [
  dict(id='i1', ref='Ovid, Metamorphoses 8.223–224', src='met', refs=['8.223', '8.224'],
       la='cum puer audaci coepit gaudere volatu\ndeseruitque ducem caelique cupidine tractus',
       words='audāx bold · coepī I began · gaudeō I rejoice · volātus flight · dēserō, dēseruī I desert · dux guide · cupīdō longing · tractus drawn',
       student='when the boy began to rejoice in his bold flight, and had deserted his guide and, drawn by longing for the sky,',
       errors=[dict(at=['had deserted'], kind='slight', name='tense', la='deseruit',
                    why="*deseruit* is a perfect: 'deserted'. 'Had deserted' is a pluperfect. One past tense for another is slight.")],
       fine=[('began to rejoice', "*coepit gaudere*. Correct."), ('bold flight,', "*audaci volatu*, ablative. Correct."), ('drawn by longing for the sky,', "*caeli cupidine tractus*: 'drawn by a longing for the sky'. Correct.")],
       mark=5, whymark="One slight error is allowed: 5.",
       fix='when the boy began to rejoice in his bold flight, and deserted his guide and, drawn by longing for the sky,'),
  dict(id='i2', ref='Ovid, Metamorphoses 8.225–226', src='met', refs=['8.225', '8.226'],
       la='altius egit iter. rapidi vicinia solis\nmollit odoratas, pennarum vincula, ceras.',
       words='altius higher · ēgit he drove · iter course · rapidus scorching · vīcīnia nearness · molliō I soften · odōrātus fragrant · penna wing · vinculum bond · cera wax',
       student='He made his flight higher. The nearness of the rushing sun is softened by the fragrant wax, the bonds of his wings.',
       errors=[dict(at=['is softened by the fragrant wax,'], kind='major', name='subject and object swapped', la='vicinia … mollit … ceras',
                    why="*mollit* is active: the nearness of the sun (*vicinia*) softens (*mollit*) the wax (*ceras*, accusative plural). The student has made the wax the agent and the sun's nearness the thing softened. Major.")],
       fine=[('He made his flight higher.', "*altius egit iter* 'drove his course higher'. 'Made his flight higher' is a good paraphrase."), ('rushing sun', "*rapidi solis*: 'rushing' is close enough to 'scorching'. Accepted."), ('the bonds of his wings.', "*pennarum vincula*, in apposition to the wax. Correct.")],
       mark=4, whymark="One major error and nothing else wrong: 4.",
       fix='He drove his course higher. The nearness of the scorching sun softens the fragrant wax, the bonds of his wings.'),
  dict(id='i3', ref='Ovid, Metamorphoses 8.227–228', src='met', refs=['8.227', '8.228'],
       la='tabuerant cerae: nudos quatit ille lacertos,\nremigioque carens non ullas percipit auras,',
       words='tabeō, tabuī I melt · nudus bare · quatiō I shake · lacertus arm · remigium oarage, rowing · careō I lack · percipiō I catch hold of · aura breeze',
       student='The wax melts: he shakes his bare arms and, caring for his rowing, takes no breezes,',
       errors=[dict(at=['melts:'], kind='major', name='tense', la='tabuerant',
                    why="*tabuerant* is a pluperfect: the wax had already melted. 'Melts' is a present. Any other wrong tense is major."),
               dict(at=['caring for'], kind='major', name='wrong meaning', la='carens',
                    why="*careo* means 'I lack, I am without', so *carens* is 'lacking'. 'Caring for' is the opposite sense: the boy has no wings left to row with. Major.")],
       fine=[('he shakes his bare arms', "*nudos quatit ille lacertos*. Correct."), ('his rowing,', "*remigio* is 'rowing, oarage' (the wings are his oars). Close enough."), ('takes no breezes,', "*non ullas percipit auras*: 'catches no air'. 'Takes' is close to 'catches'.")],
       mark=3, whymark="Two major errors: 3.",
       fix='The wax had melted: he shakes his bare arms and, with no oarage, catches no air at all,'),
  dict(id='i4', ref='Ovid, Metamorphoses 8.229–230', src='met', refs=['8.229', '8.230'],
       la='oraque caerulea patrium clamantia nomen\nexcipiuntur aqua: quae nomen traxit ab illo.',
       words='ōs, ōris mouth · caeruleus blue · patrius of a father · clāmō I shout · excipiō I catch, receive · trahō, trāxī I draw',
       student="and the blue shores shouting his father's name receive the water, which took its name from him.",
       errors=[dict(at=['shores'], kind='major', name='wrong word', la='ora',
                    why="*ora* here is the plural of *os, oris* 'mouth': *clamantia* is neuter plural and agrees with it, and the verb *excipiuntur* is plural. A single *ora* 'shore' would be feminine singular. Major."),
               dict(at=['blue'], kind='major', name='adjective with the wrong noun', la='caerulea … aqua',
                    why="*caerulea* is ablative singular and goes with *aqua* at the end of the next line: 'the blue water'. It cannot go with *ora*, which is plural. Major."),
               dict(at=['receive the water,'], kind='major', name='voice', la='excipiuntur aqua',
                    why="*excipiuntur* is passive: 'are received', with *aqua* in the ablative, 'by the water'. The student has made it active and the water the object. Major.")],
       fine=[("shouting his father's name", "*patrium clamantia nomen*. Correct."), ('which took its name from him.', "*quae nomen traxit ab illo*. Correct.")],
       mark=2, whymark="Three major errors: less than half is right, so 2.",
       fix="and his lips shouting his father's name were received by the blue water, which took its name from him."),
  dict(id='i5', ref='Ovid, Metamorphoses 8.231–232', src='met', refs=['8.231', '8.232'],
       la='at pater infelix, nec iam pater, ‘Icare,’ dixit,\n‘Icare,’ dixit ‘ubi es? qua te regione requiram?’',
       words='infēlīx unhappy · nec iam no longer · dīxit he said · ubi where · regiō region · requīrō I look for',
       student="But his unhappy father, not yet a father, said 'Icarus,' said 'Icarus, where are you? In what region shall I look for you?'",
       errors=[dict(at=['not yet'], kind='major', name='wrong meaning', la='nec iam',
                    why="*nec iam* is 'no longer'. 'Not yet' says the opposite: Daedalus has just lost his son. Major.")],
       fine=[('But his unhappy father,', "*at pater infelix*. Correct."), ('where are you?', "*ubi es?* Correct."), ('shall I look for you?', "*requiram* is a deliberative subjunctive, 'am I to look for?', or 'shall I look for?'. Correct.")],
       mark=4, whymark="One major error and nothing else wrong: 4.",
       fix="But his unhappy father, no longer a father, said 'Icarus,' said 'Icarus, where are you? In what region shall I look for you?'"),
 ]),
}

def toks(s): return s.split(' ')
def key(w): return re.sub(r"[^\w]", '', w.lower().replace('’', "'"))
def find(tokens, phrase):
    p = [key(x) for x in toks(phrase)]; k = [key(x) for x in tokens]
    for i in range(len(k) - len(p) + 1):
        if k[i:i + len(p)] == p: return (i, i + len(p) - 1)
    raise AssertionError(f'phrase not found in the student text: {phrase!r} in {" ".join(tokens)!r}')

def build():
    out = {'sets': {}, 'order': list(SETS), 'titles': {}}
    texts = {}
    for name, (title, items) in SETS.items():
        out['titles'][name] = title; out['sets'][name] = []
        for it in items:
            T = texts.setdefault(it['src'], text(it['src']))
            hay = ' ' + _norm(' '.join(T[r] for r in it['refs'])) + ' '
            for ln in it['la'].split('\n'): assert ' ' + _norm(ln) + ' ' in hay, f"Latin not in {it['src']} {it['refs']}: {ln!r}"
            tk = toks(it['student']); used = set(); errs = []
            for e in it['errors']:
                spans = [find(tk, p) for p in e['at']]
                for a, b in spans:
                    for i in range(a, b + 1):
                        assert i not in used, f"errors overlap in {it['id']} at word {i}"; used.add(i)
                errs.append(dict(spans=[list(s) for s in spans], kind=e['kind'], name=e['name'], la=e['la'], why=e['why']))
            fine = []
            for p, why in it['fine']:
                a, b = find(tk, p); fine.append(dict(span=[a, b], why=why))
            kinds = [e['kind'] for e in errs]; maj = kinds.count('major')
            if not errs: assert it['mark'] == 5
            elif maj == 0 and len(errs) == 1: assert it['mark'] == 5, it['id']
            elif maj == 1 and len(errs) == 1: assert it['mark'] == 4, it['id']
            elif maj >= 2: assert it['mark'] <= 3, it['id']
            elif maj == 1: assert it['mark'] == 4, it['id']
            if it['mark'] == 2: assert len(errs) >= 3, it['id']
            assert it['mark'] in (5, 4, 3, 2), it['id']
            out['sets'][name].append(dict(id=it['id'], ref=it['ref'], la=it['la'], words=it['words'], tokens=tk, errors=errs, fine=fine, mark=it['mark'], whymark=it['whymark'], fix=it['fix']))
        marks = [x['mark'] for x in out['sets'][name]]
        assert max(marks) == 5 and min(marks) == 2 and 5 <= len(marks) <= 6, (name, marks)
    return out

if __name__ == '__main__':
    data = build()
    (ROOT / 'data' / 'lat-transmark.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    tpl = (ROOT / 'data' / 'lat-transmark.tpl.js').read_text(encoding='utf-8')
    js = '/* widgets/lat-transmark.js: GENERATED by data/lat_transmark_build.py from data/lat-transmark.tpl.js and data/lat-transmark.json. Edit the template or the build script, not this file. */\n' + tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    (ROOT / 'widgets' / 'lat-transmark.js').write_text(js, encoding='utf-8')
    print('built:', {k: [x['mark'] for x in v] for k, v in data['sets'].items()})

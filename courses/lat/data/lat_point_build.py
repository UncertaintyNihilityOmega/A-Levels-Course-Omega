"""data/lat_point_build.py: builds data/lat-point.json and widgets/lat-point.js from data/lat-point.tpl.js.
  py data/lat_point_build.py     (run it again after editing the passages here or the template)
Each passage: an intro that tells the story round the lines (read from the text), 3-6 lines of Latin (checked word for word against data/texts), our translation, the question,
and three phrases to quote: two good ones, each with three choices (strong, weak but true, wrong) for Name, Explain and Link, and one poor phrase with the reason.
The build checks that the Latin is in data/texts, that every phrase is in the lines, and that every step has exactly one option of each strength."""
import sys, json, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import text, _norm

GEN_EFFECT = ['This makes the passage more vivid and interesting.', 'This adds emphasis and makes the reader pay attention.', 'This is a skilful technique that makes the writing more effective.', 'This makes the language more dramatic.']
GEN_LINK = ['This shows what happens at this point in the story.', 'This is an example of the writer\u2019s skill.', 'This helps the reader to follow what is going on.', 'This is one of the ways the writer tells the story.']
WHY_VAGUE_NAME = 'True, but vague: it does not say which feature it is. Give the exact name if the feature has one, and if it has none, say exactly what you see in the Latin.'
WHY_GEN_EFFECT = 'This could be said of any feature in any passage, so it says nothing about this phrase. Say what the Latin does here: the picture, the pace, the mood or the argument.'
WHY_GEN_LINK = 'This repeats the story or praises the writer, and does not use the question. Say how the effect answers the question, in its own words.'
WHY_STRONG = {'name': 'Exact: the name fits this phrase, and says what you see.', 'effect': 'It says what the feature does in this passage, not only that it is there.', 'link': 'It uses the idea of the question and says how the effect answers it.'}
_gen = [0]

def Q(la, tr, note, name, bname, eff, beff, link, blink, vague):
    """name, bname, eff, beff, link, blink: (text, why) or text (strong ones: why is the standard line)."""
    def w(x, key): return x if isinstance(x, tuple) else (x, WHY_STRONG[key])
    g = _gen[0]; _gen[0] += 1
    return dict(la=la, tr=tr, ok=True, note=note,
      name=[dict(t=w(name, 'name')[0], s=2, why=w(name, 'name')[1]), dict(t='This is an effect of ' + vague + '.', s=1, why=WHY_VAGUE_NAME), dict(t=bname[0], s=0, why=bname[1])],
      effect=[dict(t=w(eff, 'effect')[0], s=2, why=w(eff, 'effect')[1]), dict(t=GEN_EFFECT[g % 4], s=1, why=WHY_GEN_EFFECT), dict(t=beff[0], s=0, why=beff[1])],
      link=[dict(t=w(link, 'link')[0], s=2, why=w(link, 'link')[1]), dict(t=GEN_LINK[g % 4], s=1, why=WHY_GEN_LINK), dict(t=blink[0], s=0, why=blink[1])])
def P(la, tr, note): return dict(la=la, tr=tr, ok=False, note=note)

SETS = {
 'start': ('Passages that are not set texts', [
  dict(id='s1', ref='Livy 2.10.8', src='livy', refs=['2.10.8'],
   intro='Horatius Cocles has held the bridge against the Etruscan army while the Romans cut it down behind him, and two helpers have gone back. Alone, he looks round at the Etruscan chiefs.',
   la=['circumferens inde truces minaciter oculos ad proceres Etruscorum', 'nunc singulos provocare, nunc increpare omnes:', 'servitia regum superborum, suae libertatis inmemores alienam oppugnatum venire.'],
   tr='Then, turning grim and threatening eyes on the leaders of the Etruscans, he now challenged them one by one, now rebuked them all: slaves of arrogant kings, forgetful of their own freedom, they were coming to attack another\u2019s.',
   q='How does Livy make Horatius\u2019s challenge to the Etruscans seem scornful?',
   quotes=[
    Q('servitia regum superborum', 'slaves of arrogant kings', 'it is the insult itself, a phrase with a feature and a clear effect.',
      'This is an abstract noun used for people: *servitia* (\u2018slavery\u2019) stands for the slaves themselves.', ('This is a simile.', 'There is no \u2018like\u2019 or \u2018as\u2019, so it is not a simile.'),
      'Calling them \u2018slavery\u2019 and not \u2018slaves\u2019 turns men into a condition, and *superborum* (\u2018arrogant\u2019) recalls Tarquinius Superbus, the last king, whom these men serve.',
      ('It shows that Horatius respects the Etruscans as brave opponents.', 'The phrase is an insult: nothing in it shows respect.'),
      'So Horatius\u2019s scorn is in the very name he gives them: before any fighting, he has already made them slaves.',
      ('So Livy shows that Horatius is afraid of the Etruscans.', 'The phrase mocks them; it shows no fear, so it does not answer the question.'), 'word choice'),
    Q('nunc singulos provocare, nunc increpare omnes', 'now challenging them one by one, now rebuking them all', 'two balanced halves with a clear effect.',
      'The two main verbs are historic infinitives, set in balanced halves by *nunc \u2026 nunc* (\u2018now \u2026 now\u2019).', ('This is a golden line.', 'A golden line has two adjectives, a verb and two nouns in a matched order. This phrase is not one.'),
      'The bare infinitives run on without a subject or a tense, and the halves move from *singulos* (\u2018one by one\u2019) to *omnes* (\u2018all\u2019), so that we see Horatius\u2019s eyes pick out one man and then insult the whole line.',
      ('It shows that Horatius cannot decide between two plans.', 'The two halves are not alternatives: he does both, one after the other.'),
      'So the scorn is complete: he singles out each man and then treats all of them alike, and no one on the Etruscan side is left out.',
      ('So Livy shows that the Etruscans were afraid of him.', 'This may be true elsewhere, but here the phrase shows his scorn, which is what the question asks.'), 'sentence shape'),
    P('ad proceres Etruscorum', 'at the leaders of the Etruscans', 'it only names who he is looking at. A phrase to quote must have something in the Latin that you can explain.')]),
  dict(id='s2', ref='Ovid, Metamorphoses 8.223\u2013226', src='met', refs=['8.223', '8.224', '8.225', '8.226'],
   intro='Daedalus and his son Icarus are flying away from Crete on wings of feathers and wax. Daedalus has told the boy to fly neither too low nor too high, and to follow him.',
   la=['cum puer audaci coepit gaudere volatu', 'deseruitque ducem caelique cupidine tractus', 'altius egit iter. rapidi vicinia solis', 'mollit odoratas, pennarum vincula, ceras.'],
   tr='when the boy began to delight in his bold flight, and abandoned his leader and, drawn by desire for the sky, drove his course higher. The nearness of the swift sun softens the scented wax, the bonds of the feathers.',
   q='How does Ovid show that Icarus is to blame for what happens next?',
   quotes=[
    Q('deseruitque ducem', 'and he abandoned his leader', 'a short phrase whose verb is the boy\u2019s act, with a clear effect.',
      'The verb *deseruit* (\u2018he abandoned\u2019) begins the line and follows straight on from the end of the line before.', ('This is a simile.', 'There is no \u2018like\u2019 or \u2018as\u2019, so it is not a simile.'),
      'The verb that names his fault is the first word of the line, so \u2018abandoned\u2019 comes as suddenly as the act itself, and *ducem* (\u2018leader\u2019) calls back his father\u2019s words *me duce carpe viam* (\u2018take your path with me as guide\u2019).',
      ('It shows that Icarus is flying very fast.', 'The phrase says that he leaves his guide, not that he is quick.'),
      'So Ovid makes the fault Icarus\u2019s own: he does not slip, he chooses to desert the one who had told him the safe way.',
      ('So Ovid shows that Daedalus is a bad father.', 'The phrase says what Icarus does. It does not criticise Daedalus, so it does not answer the question.'), 'word order'),
    Q('caelique cupidine tractus', 'drawn by desire for the sky', 'a phrase with a passive participle and a clear effect.',
      'The participle *tractus* (\u2018drawn, dragged\u2019) is passive, and the abstract noun *cupidine* (\u2018by desire\u2019) is the force that moves him.', ('This is an apostrophe.', 'An apostrophe is a speech to a person or thing that is not there. Nobody is addressed here.'),
      'The passive makes desire the active force and Icarus its passenger: he is pulled, not pushing, so that the reader sees both his guilt and his helplessness.',
      ('It shows that the sky itself is pulling him up.', 'The pull is *cupido*, a feeling in him, not the sky itself.'),
      'So the blame is Icarus\u2019s, but a child\u2019s blame: the cause is a passion and not a plan, which is how Ovid can condemn and pity the boy together.',
      ('So Ovid shows that Icarus does not know how to fly.', 'Nothing here says that he cannot fly. The problem is what he wants.'), 'word choice'),
    P('puer', 'the boy', 'it is a single common word. It names the person, and there is nothing to explain.')]),
  dict(id='s3', ref='Livy 22.7.13', src='livy', refs=['22.7.13'],
   intro='In 217 BC the news reaches Rome that Hannibal has destroyed a Roman army at Lake Trasimene. For days the women crowd at the gates waiting for news of their sons. Livy says that their joy and their grief were the most striking.',
   la=['unam in ipsa porta sospiti filio repente oblatam in complexu eius expirasse ferunt;', 'alteram, cui mors fili falso nuntiata erat, maestam sedentem domi', 'ad primum conspectum redeuntis filii gaudio nimio exanimatam.'],
   tr='They say that one woman, at the very gate, when her son was suddenly presented to her safe, died in his embrace; another, to whom her son\u2019s death had falsely been reported, sitting sad at home, was struck lifeless at the first sight of her son returning, by too much joy.',
   q='How does Livy make these two deaths memorable?',
   quotes=[
    Q('gaudio nimio exanimatam', 'struck lifeless by too much joy', 'a short phrase with a paradox at its centre.',
      'This is a paradox: joy, which gives life, is the cause of death, and *nimio* (\u2018too much\u2019) carries it.', ('This is praeteritio.', 'Praeteritio is \u2018I will not mention \u2026\u2019 while mentioning it. Nothing like that is here.'),
      '*exanimatam* (\u2018deprived of breath, struck lifeless\u2019) is the word for being killed by a shock, so the happy moment kills as the bad news would have done.',
      ('It shows that the mother was already ill.', 'Nothing in the Latin says she was ill. The cause is the joy.'),
      'So the deaths are memorable because the feeling that should save the mothers kills them, and the strangeness is what is remembered.',
      ('So Livy shows that the news of the defeat was false.', 'The news of the defeat was true. What was false was the news of this one son\u2019s death.'), 'word choice'),
    Q('maestam sedentem domi', 'sad, sitting at home', 'the contrast of place and posture is something you can explain.',
      'This is a contrast of place and posture with the first woman: *in ipsa porta* (\u2018at the very gate\u2019) against *domi* (\u2018at home\u2019), standing in public against sitting alone.', ('This is alliteration.', 'The words do not repeat a sound, so it is not alliteration.'),
      'The first mother dies in an embrace at the edge of the city, in public and in a moment; the second sits in private grief for a sorrow that was false, so the same ending falls on two opposite scenes and makes a pair.',
      ('It shows that the second mother is lazy.', '*sedentem* means that she is sitting in grief, not that she is idle.'),
      'So the two deaths are memorable as a pair of mirror stories, one prepared by hope and the other by false despair.',
      ('So Livy shows that Roman women stayed at home.', 'The passage places one woman at the gate and one at home, and says nothing about all women, so this is off the question.'), 'word order'),
    P('redeuntis filii', 'of her returning son', 'it only says who is coming back. There is no feature in it to explain.')]),
  dict(id='s4', ref='Virgil, Aeneid 2.50\u201353', src='aeneid', refs=['2.50', '2.51', '2.52', '2.53'],
   intro='The Trojans are arguing about the huge wooden horse that the Greeks have left. Laocoon, a priest, has warned them not to trust it, and now throws a spear at its side. Aeneas is telling the story to Dido.',
   la=['sic fatus, validis ingentem viribus hastam', 'in latus inque feri curvam compagibus alvum', 'contorsit: stetit illa tremens, uteroque recusso', 'insonuere cavae gemitumque dedere cavernae.'],
   tr='Having said this, with strong strength he hurled his huge spear into its side and into the curved belly of the beast, with its joints: it stood quivering, and, as the belly was shaken, the hollow chambers rang and gave a groan.',
   q='How does Virgil make the wooden horse seem alive?',
   quotes=[
    Q('gemitumque dedere cavernae', 'and the chambers gave a groan', 'the last words of the passage, with a clear effect.',
      'This is personification: the hollow spaces (*cavernae*) \u2018give a groan\u2019 (*gemitum*), the sound that a living creature makes in pain.', ('This is a simile.', 'There is no \u2018like\u2019 or \u2018as\u2019, so it is not a simile.'),
      'The sound the wooden horse makes is called a groan, not an echo, so the wood is given a body that can be hurt, and the reader hears it suffer. It is also the sound of something hollow, which is what betrays that the horse holds men.',
      ('It shows that the horse is empty and harmless.', '*cavae* means a hollow space, and the groan is the warning that something is inside.'),
      'So Virgil makes the horse alive by letting it cry out when it is struck, and that is also what makes the Trojans\u2019 failure to listen so tragic.',
      ('So Virgil shows that Laocoon is a strong warrior.', 'The question is about the horse. Laocoon\u2019s strength is not what this phrase shows.'), 'sound'),
    Q('feri curvam compagibus alvum', 'the curved belly of the beast, with its joints', 'a phrase that names the horse and has a clear effect.',
      'The genitive *feri* (\u2018of the beast\u2019) calls the horse a wild animal, and *alvum* (\u2018belly\u2019) is a living part of the body.', ('This is a golden line.', 'A golden line is two adjectives, a verb and two nouns in a matched order, in one line. This is not one.'),
      'Aeneas speaks of a wooden machine as an animal with a belly: the spear strikes flesh and not planks, so the horse is a creature before it makes a sound.',
      ('It shows that the horse is made of strong wood.', '*compagibus* (\u2018joints\u2019) does name the planks, but the phrase calls the horse a beast, and that is the effect.'),
      'So the horse is alive even before it groans: the weapon thrown at it is described as wounding a beast.',
      ('So Virgil shows that the Trojans are cowards.', 'The phrase is about the horse, not about the Trojans.'), 'word choice'),
    P('sic fatus', 'having said this', 'it only links this passage to the speech before it. There is no feature in it to explain.')]),
 ]),
 'prose': ('Prose set texts', [
  dict(id='p1', ref='Cicero, pro Roscio 29', src='roscius', refs=['29'],
   intro='In 80 BC Cicero is defending Sextus Roscius, accused of murdering his own father. He has said that the men who had the father killed and took his property now hand over the son to be convicted. Now he turns to the jury.',
   la=['quid primum querar aut unde potissimum, iudices, ordiar aut quod aut a quibus auxilium petam?', 'deorumne immortalium, populine Romani, vestramne qui summam potestatem habetis hoc tempore fidem implorem?'],
   tr='What shall I complain of first, or where shall I best begin, judges, or what help shall I seek, and from whom? Shall I call on the faith of the immortal gods, or of the Roman people, or of you, who hold the highest power at this time?',
   q='How does Cicero make the judges feel responsible for the outcome?',
   quotes=[
    Q('deorumne immortalium, populine Romani, vestramne', 'the immortal gods, or the Roman people, or you?', 'three members with a clear shape and a clear effect.',
      'This is a tricolon whose third member is the longest, an ascending tricolon: each member opens with a word that carries the question marker *-ne*, and the third runs on to the end of the sentence.', ('This is praeteritio.', 'Praeteritio is \u2018I will not mention \u2026\u2019 while mentioning it. Cicero names all three.'),
      'The appeal climbs from the gods to the Roman people to the judges, and the judges, last and longest, are made the final court: they \u2018hold the highest power at this time\u2019.',
      ('It shows that Cicero does not believe in the gods.', 'The gods come first, with respect. They are the first court he names.'),
      'So Cicero makes the judges feel that everything depends on them: after the gods and the people, nobody is left.',
      ('So Cicero shows that he is a clever speaker.', 'This may be true of the whole speech, but it does not use the question about the judges\u2019 responsibility.'), 'sentence shape'),
    Q('quid primum querar aut unde potissimum, iudices, ordiar', 'what shall I complain of first, or where shall I best begin, judges?', 'a run of questions with a clear effect.',
      'These are rhetorical questions, and the vocative *iudices* (\u2018judges\u2019) is set in the middle of them.', ('This is a historic present.', 'The verbs are subjunctive questions (*querar*, *ordiar*), not present tenses that stand for the past.'),
      'Cicero pretends not to know where to begin, as if there were too many wrongs to count, and names the judges in the middle so that they are drawn in.',
      ('It shows that Cicero has not prepared his speech.', 'It is a planned effect: a pretended helplessness that makes the crimes seem too many to list.'),
      'So the judges are made to feel the weight of the wrongs before they have been listed, and to feel that they are the ones addressed.',
      ('So Cicero shows that the jury is foolish.', 'He calls them *iudices* with respect. This does not answer the question.'), 'sentence shape'),
    P('iudices', 'judges', 'it is a single word of address. A phrase to quote needs more than a name, and something that you can explain.')]),
  dict(id='p2', ref='Nepos, Hannibal 2.4', src='nepos-hannibal', refs=['2.4'],
   intro='Hannibal is speaking to King Antiochus, to prove that he hates Rome. He tells how his father Hamilcar, about to take him to Spain as a boy of nine, made him swear at an altar.',
   la=['quae divina res dum conficiebatur, quaesivit a me vellemne secum in castra proficisci.', 'id cum libenter accepissem atque ab eo petere coepissem ne dubitaret ducere, tum ille \u2018faciam\u2019 inquit \u2018si mihi fidem quam postulo dederis.\u2019', 'simul me ad aram adduxit, apud quam sacrificare instituerat, eamque ceteris remotis tenentem iurare iussit numquam me in amicitia cum Romanis fore.'],
   tr='While this holy rite was being done, he asked me whether I wanted to go with him to the camp. When I accepted gladly and began to beg him not to hesitate to take me, he said: \u201cI will, if you give me the pledge that I ask.\u201d At once he led me to the altar at which he had begun to sacrifice, and, sending the others away, made me hold it and swear that I would never be a friend of the Romans.',
   q='How does Nepos make Hannibal\u2019s oath seem solemn and binding?',
   quotes=[
    Q('eamque ceteris remotis tenentem iurare iussit', 'and, with the others sent away, he made me hold it and swear', 'a long phrase, but a unit, with an ablative absolute and a participle to explain.',
      'This has an ablative absolute, *ceteris remotis* (\u2018the others having been sent away\u2019), and a participle, *tenentem* (\u2018holding\u2019), that agrees with *me*.', ('This is a historic infinitive.', '*iurare* depends on *iussit* (\u2018made me swear\u2019). A historic infinitive stands alone as a main verb.'),
      'The ablative absolute clears the scene so that only father and son are left, and the participle puts the boy\u2019s hand on the altar: the oath is private, physical and sacred, a ritual and not just a promise.',
      ('It shows that Hamilcar had many assistants.', '*ceteris remotis* says that the others were sent away.'),
      'So Nepos makes the oath binding by placing it in a holy place, alone, with the boy touching the altar, so that Hannibal could not later say that he had not sworn.',
      ('So Nepos shows that Hamilcar was a cruel father.', 'The question is about the oath\u2019s solemnity. Nothing in the phrase calls Hamilcar cruel.'), 'sentence shape'),
    Q('apud quam sacrificare instituerat', 'at which he had begun to sacrifice', 'a relative clause that gives the altar its history.',
      'This is a relative clause with a pluperfect, *instituerat* (\u2018he had begun\u2019), that looks back to the sacrifice.', ('This is a rhetorical question.', 'There is no question here.'),
      'The clause reminds us that the altar is the one where the sacrifice had just begun, so the oath is taken at a place already made holy, before the gods who had been invoked, and not in an ordinary quarrel.',
      ('It shows that Hamilcar had forgotten the sacrifice.', 'The clause says the opposite: the sacrifice is what the altar was for.'),
      'So Nepos makes the oath binding by tying it to the gods: it is sworn at the altar of a sacrifice, as a sacred act.',
      ('So Nepos shows that Hannibal was a pious boy.', 'The question is about how binding the oath is, and not about the boy\u2019s character.'), 'sentence shape'),
    P('quaesivit a me vellemne secum in castra proficisci', 'he asked me whether I wanted to go with him to the camp', 'it is a plain question that tells what happened. There is no feature in it to explain.')]),
  dict(id='p3', ref='Tacitus, Annals 14.63', src='annals', refs=['14.63'],
   intro='In AD 62 Nero divorces his wife Octavia and sends her to the island of Pandateria. Tacitus says that no exile ever moved the onlookers to more pity. He compares her with two earlier women exiled by emperors, who at least had known some happiness.',
   la=['huic primum nuptiarum dies loco funeris fuit,', 'deductae in domum in qua nihil nisi luctuosum haberet,', 'erepto per venenum patre et statim fratre; \u2026'],
   tr='For her the first day of her marriage had been in place of a funeral; she had been led into a house in which she had nothing but mourning, her father having been snatched away by poison, and soon her brother; \u2026',
   q='How does Tacitus make us pity Octavia?',
   quotes=[
    Q('nuptiarum dies loco funeris', 'the wedding day in place of a funeral', 'a short phrase with a clear effect.',
      'This is a paradox: a wedding day is described as a funeral, a day of joy turned into its opposite by *loco* (\u2018in place of\u2019).', ('This is a simile.', 'A simile says \u2018like\u2019 or \u2018as\u2019. This says the day was in place of a funeral.'),
      'The two opposite days are fused, so that the reader sees her marriage as a funeral from the first day, with no happy time before the grief.',
      ('It shows that Octavia was glad to be married.', 'The phrase says that the wedding was a funeral: the opposite of gladness.'),
      'So Tacitus makes us pity her by telling her story from the day that should have been the happiest, which was the start of her suffering.',
      ('So Tacitus shows that Nero was a clever politician.', 'The phrase does not mention Nero\u2019s skill, and the question is about pity.'), 'word choice'),
    Q('erepto per venenum patre et statim fratre', 'her father having been snatched away by poison, and soon her brother', 'an ablative absolute with a clear effect.',
      'This is an ablative absolute, *erepto \u2026 patre et \u2026 fratre* (\u2018her father and her brother having been snatched away\u2019), joined by *et statim* (\u2018and soon\u2019).', ('This is asyndeton.', 'Asyndeton has no joining word. There is a joining word, *et*.'),
      'Two murders are packed into a single clause, so the two losses seem to come as fast as the words, and *erepto* (\u2018snatched away\u2019) makes them violent; the poison is named, so the reader knows these were not natural deaths.',
      ('It shows that the poisoners were caught.', 'Nothing here says that anyone was caught.'),
      'So Tacitus makes us pity her as a woman left with no family, in a house shadowed by the deaths of her father and brother.',
      ('So Tacitus shows that poison was common in Rome.', 'The phrase is about her family, not about Rome in general, so it does not answer the question.'), 'sentence shape'),
    P('in domum', 'into the house', 'it is a small phrase of place. There is no feature in it to explain.')]),
  dict(id='p4', ref='Apuleius, Metamorphoses 6.21', src='apuleius', refs=['6.21'],
   intro='Psyche has been sent to the Underworld to fetch a box from Proserpina for Venus, and has opened it, against orders. It held only a deadly sleep, and she lies as if dead. Her husband Cupid, who has recovered from his wound, flies to her.',
   la=['detersoque somno curiose et rursum in pristinam pyxidis sedem recondito,', 'Psychen innoxio punctulo sagittae suae suscitat,', 'et \u2018ecce\u2019 inquit \u2018rursum perieras, misella, simili curiositate. \u2026'],
   tr='and, wiping the sleep away carefully and putting it back in its old place in the box, he woke Psyche with the harmless little prick of his arrow, and said: \u201cLook, you were dying again, poor little thing, from the same curiosity. \u2026\u201d',
   q='How does Apuleius show Cupid\u2019s tenderness towards Psyche at this moment?',
   quotes=[
    Q('innoxio punctulo sagittae suae', 'with the harmless little prick of his own arrow', 'a short phrase with a diminutive and a clear effect.',
      'This is a diminutive, *punctulo* (\u2018little prick\u2019), with the adjective *innoxio* (\u2018harmless\u2019).', ('This is an ablative absolute.', 'An ablative absolute needs a participle or a second noun in agreement. This is an ablative of means.'),
      'The arrow that first wounded Psyche with love is now used to wake her, and it is \u2018little\u2019 and \u2018harmless\u2019: the weapon of love is made gentle, and the god who wounds is now the husband who rescues.',
      ('It shows that Psyche was not really asleep.', '*suscitat* means \u2018wakes\u2019: she was asleep and he wakes her.'),
      'So Apuleius shows Cupid\u2019s tenderness by making his weapon small and harmless in her service.',
      ('So Apuleius shows that Venus is cruel.', 'Venus does not appear in this phrase, so it does not answer the question.'), 'word choice'),
    Q('misella', 'poor little thing', 'a single word, but a diminutive in a speech, with a clear effect.',
      'This is a diminutive, *misella*, formed from *misera* (\u2018wretched\u2019).', ('This is litotes.', 'Litotes says a thing by denying its opposite. This is not that.'),
      'After \u2018you were dying again\u2019, the diminutive is a word of pity and teasing affection: the god smiles at her as at a child who has been silly.',
      ('It shows that Cupid is angry with Psyche.', '*misella* is affectionate. The rebuke is in *curiositate*, and it is gentle.'),
      'So his speech shows love as well as rebuke, which is what makes the moment tender.',
      ('So Apuleius shows that Psyche is guilty of a crime.', 'The question is about tenderness, not about guilt.'), 'word choice'),
    P('rursum', 'again', 'it is a single adverb. A phrase to quote needs more, and something that you can explain.')]),
 ]),
 'verse': ('Verse set texts', [
  dict(id='v1', ref='Virgil, Aeneid 4.68\u201373', src='aeneid', refs=['4.68', '4.69', '4.70', '4.71', '4.72', '4.73'],
   intro='Dido, queen of Carthage, has fallen in love with Aeneas, who has landed there after the fall of Troy, and she cannot hide it. She wanders through the city out of her mind.',
   la=['uritur infelix Dido, totaque vagatur', 'urbe furens, qualis coniecta cerva sagitta,', 'quam procul incautam nemora inter Cresia fixit', 'pastor agens telis, liquitque volatile ferrum', 'nescius; illa fuga silvas saltusque peragrat', 'Dictaeos; haeret lateri letalis arundo.'],
   tr='Unhappy Dido burns, and wanders mad through the whole city, like a deer struck by an arrow, which a shepherd hunting with his missiles has pierced from far off, unaware, among the woods of Crete, and, not knowing, has left the winged iron in her: in flight she roams the woods and glades of Dicte; the deadly shaft sticks in her side.',
   q='How does Virgil make Dido\u2019s love seem like a wound?',
   quotes=[
    Q('haeret lateri letalis arundo', 'the deadly shaft sticks in her side', 'the last words of the passage, with a clear effect.',
      'This is alliteration of *l* (*lateri letalis*), in a clause that begins with the verb *haeret* (\u2018sticks\u2019).', ('This is personification.', '*haeret* is an ordinary verb for an arrow that sticks. The shaft is not given a human life.'),
      'After five lines of running (*vagatur*, *fuga*, *peragrat*), the line stops on *haeret* and a heavy phrase: the deer\u2019s flight does not take the arrow out, so Dido cannot run from her love, and *letalis* (\u2018deadly\u2019) says that the wound will kill.',
      ('It shows that the deer is escaping from the hunter.', 'The line says that the arrow stays in her side: it is not an escape.'),
      'So Virgil makes love a wound that cannot be escaped and that is fatal: the simile ends with the mark of death in Dido\u2019s side.',
      ('So Virgil shows that Dido is about to go hunting with Aeneas.', 'This is true of the next scene, but this phrase is about the wound and the question asks about the wound.'), 'sound'),
    Q('uritur infelix Dido', 'unhappy Dido burns', 'the opening phrase, with a metaphor and the poet\u2019s own voice.',
      'This is a metaphor from fire: *uritur* (\u2018is burned\u2019), with the adjective *infelix* (\u2018unhappy\u2019) in the poet\u2019s own voice.', ('This is a simile.', 'A simile uses \u2018like\u2019 or \u2018as\u2019. The simile of the deer begins later, with *qualis*.'),
      'Love is a fire that is done to her (the verb is passive), so she does not choose it, and *infelix* is the poet\u2019s own pity: the reader is told at once that the love will end badly.',
      ('It shows that Dido is lighting a fire for Aeneas.', '*uritur* is passive: she is burned, she does not light anything.'),
      'So the passage begins by making love a burning that is done to her, which prepares the simile of the wound: both are things that happen to her.',
      ('So Virgil shows that Aeneas is cruel.', 'Aeneas is not mentioned here, so it does not answer the question.'), 'word choice'),
    P('Dictaeos', 'of Dicte', 'it is the name of a place in Crete. A phrase to quote needs something in the Latin that you can explain.')]),
  dict(id='v2', ref='Lucretius 1.62\u201365', src='lucretius', refs=['1.62', '1.63', '1.64', '1.65'],
   intro='Lucretius is about to praise Epicurus for freeing people from fear of the gods. First he describes the world as it was.',
   la=['humana ante oculos foede cum vita iaceret', 'in terris oppressa gravi sub religione,', 'quae caput a caeli regionibus ostendebat', 'horribili super aspectu mortalibus instans,'],
   tr='When human life lay foully before all eyes, crushed on the earth under the weight of religion, which showed its head from the regions of the sky, standing over mortals with a horrible look,',
   q='How does Lucretius make religion seem like a monster?',
   quotes=[
    Q('oppressa gravi sub religione', 'crushed under heavy religion', 'a short phrase with a metaphor of weight.',
      'This is a metaphor of weight: religion is a load, with the participle *oppressa* (\u2018crushed\u2019) and the adjective *gravi* (\u2018heavy\u2019).', ('This is a simile.', 'There is no \u2018like\u2019 or \u2018as\u2019, so it is not a simile.'),
      'Human life is a body flattened on the ground (*iaceret \u2026 oppressa*) and religion is the weight on it, so that what is supposed to protect people is shown as what crushes them.',
      ('It shows that human life is hard because of work.', 'The weight is *religio*, not work.'),
      'So Lucretius makes religion a monster by what it does to people: it flattens them.',
      ('So Lucretius shows that he believes in the gods.', 'He is arguing against the fear of the gods, so this does not answer the question.'), 'word choice'),
    Q('horribili super aspectu mortalibus instans', 'standing over mortals with a horrible look', 'a phrase with a personification.',
      'This is personification: religion has a look and stands over people like a monster, and *instans* (\u2018looming\u2019) is the word for a threatening presence.', ('This is anaphora.', 'Anaphora repeats a word at the start of clauses. No word is repeated.'),
      'Religion is given a face that stares from the sky, so that vague fear becomes a creature that leans over humanity, and a creature can be named and faced, as Epicurus will face it in the next lines.',
      ('It shows that religion is beautiful.', '*horribili* means \u2018horrible\u2019, the opposite of beautiful.'),
      'So Lucretius makes religion a monster by giving it a head, an appearance and a menacing position over mortals.',
      ('So Lucretius shows that Epicurus was a Greek.', 'Epicurus is named in the next lines, and nationality does not answer the question.'), 'word choice'),
    P('in terris', 'on the earth', 'it is a small phrase of place. There is no feature in it to explain.')]),
  dict(id='v3', ref='Ovid, Metamorphoses 7.19\u201321', src='met', refs=['7.19', '7.20', '7.21'],
   intro='Medea, a princess of Colchis, has seen Jason, who has come with the Argonauts for the Golden Fleece, and has fallen in love with him against her will. Alone, she argues with herself.',
   la=['sed trahit invitam nova vis, aliudque cupido,', 'mens aliud suadet. video meliora proboque,', 'deteriora sequor. \u2026'],
   tr='But a new force drags me, unwilling; desire urges one thing, my mind another. I see the better and approve it; I follow the worse. \u2026',
   q='How does Ovid show that Medea is torn between reason and passion?',
   quotes=[
    Q('video meliora proboque, deteriora sequor', 'I see the better and approve it; I follow the worse', 'a short sentence with a clear shape.',
      'This is an antithesis: *meliora* (\u2018the better\u2019) against *deteriora* (\u2018the worse\u2019), and the two verbs *video \u2026 proboque* against the one verb *sequor*.', ('This is a tricolon.', 'A tricolon has three members. This sentence has two halves.'),
      'The two verbs of knowing and approving are outnumbered by one verb of doing, which wins, so reason sees and approves and passion acts; the two halves meet at the comma, where she is divided.',
      ('It shows that Medea has decided to follow her reason.', 'The sentence says that she follows the worse.'),
      'So Ovid makes Medea\u2019s division into a sentence that is itself divided in the middle, which is how the line shows her torn.',
      ('So Ovid shows that Medea is a witch.', 'Nothing here is about magic, and the question is about being torn.'), 'sentence shape'),
    Q('trahit invitam nova vis', 'a new force drags me, unwilling', 'a short phrase with a force as its subject.',
      'This is a force as the subject: *nova vis* (\u2018a new force\u2019) is the agent, the verb *trahit* (\u2018drags\u2019) acts on Medea, and *invitam* (\u2018unwilling\u2019) names her.', ('This is chiasmus.', 'Chiasmus is an ABBA order. The words here do not cross.'),
      'Medea is the object of the sentence, dragged by a force that she cannot name (*nova*, \u2018new\u2019), so the passion seems to come from outside her, as it would to a girl who has not felt love before.',
      ('It shows that Medea is already in Jason\u2019s arms.', 'She is alone, and the force is inside her.'),
      'So Ovid presents Medea as passive under a force that she did not choose, and that is the first half of her being torn.',
      ('So Ovid shows that Jason is dragging her.', 'The force is her passion, not a person.'), 'word choice'),
    P('sed trahit invitam nova vis, aliudque cupido, mens aliud suadet', 'but a new force drags me, unwilling; desire urges one thing, my mind another', 'it is a whole sentence of two clauses. A quotation should be a phrase that you can explain, and a long quotation makes the explanation too thin.')]),
  dict(id='v4', ref='Tibullus 1.5.1\u20134', src='tibullus', refs=['1.5.1', '1.5.2', '1.5.3', '1.5.4'],
   intro='The poet has been left by his girlfriend Delia, who has gone to a richer man. At the start of the poem he remembers how he boasted that he could bear it.',
   la=['asper eram et bene discidium me ferre loquebar,', 'at mihi nunc longe gloria fortis abest.', 'namque agor ut per plana citus sola verbere turben,', 'quem celer adsueta versat ab arte puer.'],
   tr='I was hard, and I kept saying that I bore the parting well; but now the courage I boasted of is far away. For I am driven like a top that spins fast over level ground under the whip, which a quick boy turns with his practised skill.',
   q='How does Tibullus show that he is no longer in control of himself?',
   quotes=[
    Q('agor ut per plana citus sola verbere turben', 'I am driven like a top that spins fast over level ground under the whip', 'a single comparison with a clear effect.',
      'This is a simile (*ut \u2026 turben*, \u2018like a top\u2019), and it begins with the passive *agor* (\u2018I am driven\u2019).', ('This is a metaphor with no \u2018as\u2019.', '*ut* (\u2018like\u2019) shows that it is a simile.'),
      'The lover is compared to a toy that is whipped and kept spinning by someone else, so his helplessness is both pitiful and a little ridiculous, and the passive *agor* puts him at the mercy of a will that is not his own.',
      ('It shows that Tibullus enjoys the game.', 'The whip and the passive show that he is driven, not that he is playing.'),
      'So Tibullus shows his loss of control with a picture of a thing that cannot stop itself spinning.',
      ('So Tibullus shows that Delia has been cruel.', 'Delia is not mentioned here, and the question is about his loss of control.'), 'sentence shape'),
    Q('asper eram et bene discidium me ferre loquebar', 'I was hard, and I kept saying that I bore the parting well', 'a line with a contrast of time that you can explain.',
      'This is a contrast of tenses: the imperfects *eram* and *loquebar* (\u2018I was\u2019, \u2018I kept saying\u2019) are set against *nunc* (\u2018now\u2019) in the next line.', ('This is apostrophe.', 'Nobody is addressed in this line.'),
      'The imperfects make the proud words a habit of the past, and the *nunc* of the next line pulls it down: his boast is shown to be empty by what follows.',
      ('It shows that Tibullus is still tough and in control.', 'The next line says that his courage is far away.'),
      'So Tibullus shows his loss of control by first showing the control that he claimed to have.',
      ('So Tibullus shows that he is a good poet.', 'It is not an answer to the question about his loss of control.'), 'word choice'),
    P('per plana', 'over level ground', 'it is a small phrase of place. There is no feature in it to explain.')]),
 ]),
}

def pieces(lines):
    return [p.strip() for ln in lines for p in ln.split('\u2026') if p.strip()]

def build():
    out = {'sets': {}, 'titles': {}}
    texts = {}
    for name, (title, items) in SETS.items():
        out['titles'][name] = title; out['sets'][name] = []
        assert 4 <= len(items) <= 5, (name, len(items))
        for it in items:
            T = texts.setdefault(it['src'], text(it['src']))
            hay = ' ' + _norm(' '.join(T[r] for r in it['refs'])) + ' '
            for p in pieces(it['la']): assert ' ' + _norm(p) + ' ' in hay, f"Latin not in {it['src']} {it['refs']}: {p!r}"
            joined = _norm(' '.join(pieces(it['la'])))
            for q in it['quotes']:
                assert ' ' + _norm(q['la']) + ' ' in ' ' + joined + ' ', f"quotation not in the lines of {it['id']}: {q['la']!r}"
                if q['ok']:
                    for k in ('name', 'effect', 'link'): assert sorted(o['s'] for o in q[k]) == [0, 1, 2], (it['id'], q['la'], k)
                    assert len(q['la'].split()) <= 8, (it['id'], q['la'])
            ok = [q for q in it['quotes'] if q['ok']]
            assert len(ok) == 2 and len(it['quotes']) == 3, it['id']
            # shuffle quotation and option order with a seed, so that the strong option is not always first
            rng = random.Random(sum(map(ord, it['id'])))
            qs = list(it['quotes']); rng.shuffle(qs)
            for q in qs:
                if q['ok']:
                    for k in ('name', 'effect', 'link'): rng.shuffle(q[k])
            out['sets'][name].append(dict(id=it['id'], ref=it['ref'], intro=it['intro'], la=it['la'], tr=it['tr'], q=it['q'], quotes=qs))
    return out

if __name__ == '__main__':
    data = build()
    (ROOT / 'data' / 'lat-point.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    tpl = (ROOT / 'data' / 'lat-point.tpl.js').read_text(encoding='utf-8')
    js = '/* widgets/lat-point.js: GENERATED by data/lat_point_build.py from data/lat-point.tpl.js and data/lat-point.json. Edit the template or the build script, not this file. */\n' + tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    (ROOT / 'widgets' / 'lat-point.js').write_text(js, encoding='utf-8')
    print('built:', {k: [x['id'] for x in v] for k, v in data['sets'].items()})

"""data/lat_clause_build.py: builds data/lat-clause.json and widgets/lat-clause.js from data/lat-clause.tpl.js.
  py data/lat_clause_build.py     (run it again after editing the data here or the template)
The key is a tree of questions (TREE) that ends in a clause name (LEAVES). Every sentence stores the path of right answers
through the tree. The build checks that every path is valid, that every Roman sentence is in data/texts, and the set sizes."""
import sys, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import text, _norm

# ---- the tree: node id -> (question, [(option id, button text, short trail text, next node or leaf, why this is wrong when the sentence is not like this)])
TREE = {
 'root': ('Which word opens the clause in bold?', [
   ('ut', 'ut', 'opens with ut', 'n_ut', 'The clause does not open with ut.'),
   ('ne', 'ne', 'opens with ne', 'n_ne', 'The clause does not open with ne.'),
   ('quo', 'quo, with a comparative (facilius, celerius …)', 'opens with quo', 'L_quo', 'The clause does not open with quo and a comparative.'),
   ('cum', 'cum', 'opens with cum', 'n_cum', 'The clause does not open with cum.'),
   ('qw', 'a question word (quis, quid, cur, ubi, quomodo, num …)', 'opens with a question word', 'n_qw', 'The clause does not open with a question word.'),
   ('prev', 'quominus or quin', 'opens with quominus or quin', 'n_prev', 'The clause does not open with quominus or quin.'),
   ('dum', 'dum, donec or quoad', 'opens with dum', 'n_dum', 'The clause does not open with dum, donec or quoad.'),
   ('prius', 'priusquam or antequam (also split: prius … quam)', 'opens with priusquam', 'n_prius', 'The clause does not open with priusquam or antequam.'),
   ('post', 'postquam, posteaquam, ubi (when) or simul atque', 'opens with postquam or ubi', 'L_post', 'The clause does not open with postquam, ubi or simul atque.'),
   ('cause', 'quod, quia or quoniam', 'opens with quod or quia', 'n_cause', 'The clause does not open with quod, quia or quoniam.'),
   ('conc', 'quamquam, etsi, quamvis or licet', 'opens with quamquam, quamvis or licet', 'n_conc', 'The clause does not open with quamquam, etsi, quamvis or licet.'),
   ('si', 'si, nisi or sin', 'opens with si, nisi or sin', 'n_si', 'The clause does not open with si, nisi or sin.'),
   ('rel', 'a relative word (qui, quae, quod)', 'opens with a relative word', 'n_rel', 'The clause does not open with a relative word.')]),
 'n_si': ('What are the moods and tenses of the two verbs, the one in the "if" clause and the one in the conclusion?', [
   ('open', 'indicative in the "if" clause (any tense, future and future perfect included); the conclusion is indicative or a command', 'indicative: open', 'L_si_open', 'The "if" verb is subjunctive, and an open condition has an indicative there.'),
   ('ideal', 'present (or perfect) subjunctive in both clauses', 'present subjunctive twice', 'L_si_ideal', 'The verbs are not both present subjunctive: an ideal condition has no past-tense subjunctive and no indicative.'),
   ('now', 'imperfect subjunctive in both clauses', 'imperfect subjunctive twice', 'L_si_now', 'The verbs are not both imperfect subjunctive.'),
   ('past', 'pluperfect subjunctive in both clauses', 'pluperfect subjunctive twice', 'L_si_past', 'The verbs are not both pluperfect subjunctive.'),
   ('mixed', 'a different tense in each clause (for example pluperfect in the "if" clause, imperfect in the conclusion)', 'two different tenses', 'L_si_mixed', 'Both verbs are in the same tense, and a mixed condition has a different tense in each clause.')]),
 'n_ut': ('What is the mood of the verb?', [
   ('ind', 'indicative', 'verb indicative', 'L_utind', 'The verb is not indicative: it ends in a subjunctive ending such as -et, -ret, -at, -erit.'),
   ('subj', 'subjunctive', 'verb subjunctive', 'n_ut2', 'The verb is indicative, so this is not a subjunctive clause.')]),
 'n_ut2': ('Is there a signpost in the main clause (tam, tantus, talis, tot, ita, adeo, ea) or a comparative with quam?', [
   ('yes', 'yes, there is a signpost', 'a signpost', 'L_result', 'No: there is no signpost such as tam, tantus, adeo or ita, and no comparative with quam.'),
   ('no', 'no signpost', 'no signpost', 'n_ut3', 'There is a signpost (tam, tantus, adeo, ita, talis, ea) or a comparative with quam: look again at the main clause.')]),
 'n_ut3': ('What does the main verb mean?', [
   ('order', 'ordering, asking, persuading, warning', 'main verb of ordering', 'L_icmd', 'The main verb is not a verb of ordering, asking, persuading or warning.'),
   ('effect', 'bringing about (efficio, facio, fit, accidit)', 'main verb of bringing about', 'L_result2', 'The main verb is not a verb of bringing something about.'),
   ('fear', 'fearing (timeo, vereor, metuo)', 'main verb of fearing', 'L_fear_ut', 'The main verb is not a verb of fearing.'),
   ('how', 'seeing or asking, with ut meaning how', 'ut means how', 'L_iq_ut', 'Here ut does not mean how, and no verb of seeing or asking leads in.'),
   ('none', 'none of these: the clause says what the main action was for', 'what it was for', 'L_purpose', 'The main verb says what is done, and the clause says what it was done for: it is not one of the other kinds.')]),
 'n_ne': ('What does the main verb mean?', [
   ('order', 'ordering, asking, persuading, warning', 'main verb of ordering', 'L_icmd_neg', 'The main verb is not a verb of ordering, asking, persuading or warning.'),
   ('fear', 'fearing (timeo, vereor, metuo)', 'main verb of fearing', 'L_fear_ne', 'The main verb is not a verb of fearing.'),
   ('care', 'taking care (caveo, curo, video ne)', 'main verb of taking care', 'L_care', 'The main verb is not a verb of taking care.'),
   ('none', 'none of these: the clause says what the main action was for', 'what it was for', 'L_purpose_neg', 'The main verb says what is done, and the clause says what it was done for: it is not one of the other kinds.')]),
 'n_cum': ('Is there a verb in the clause that cum opens?', [
   ('noverb', 'no: cum is followed only by an ablative noun', 'no verb after cum', 'L_cumprep', 'There is a verb after cum, so cum is a conjunction.'),
   ('verb', 'yes, there is a verb', 'a verb after cum', 'n_cum2', 'There is no verb after cum: only an ablative noun, so cum is a preposition.')]),
 'n_cum2': ('What is the mood of the verb after cum?', [
   ('ind', 'indicative', 'verb indicative', 'n_cum3', 'The verb is not indicative: it has a subjunctive ending.'),
   ('subj', 'subjunctive', 'verb subjunctive', 'n_cum4', 'The verb is indicative, so this is not a circumstantial, causal or concessive cum.')]),
 'n_cum3': ('Is the cum clause the main event, after a short main clause with nondum, vix or iam?', [
   ('inverse', 'yes: the sudden event is in the cum clause', 'inverse order', 'L_inverse', 'The main clause does not set a scene with nondum, vix or iam: this is not an inverse cum.'),
   ('plain', 'no: cum only says when', 'cum only says when', 'L_cumind', 'The main clause has nondum, vix or iam and sets the scene: the cum clause carries the main event.')]),
 'n_cum4': ('What does the cum clause add to the main verb?', [
   ('when', 'the time or setting only (when, after)', 'gives the setting', 'L_cum_circ', 'The clause gives more than the setting: it gives a reason or a contrast.'),
   ('since', 'the reason (since)', 'gives a reason', 'L_cum_causal', 'The clause does not give the reason for the main verb.'),
   ('although', 'a contrast, often with tamen (although)', 'gives a contrast', 'L_cum_conc', 'There is no contrast here and no tamen: the clause does not mean although.')]),
 'n_qw': ('Is the clause itself what is asked, known, seen or wondered at, or does it describe a noun already named?', [
   ('yes', 'it is the thing asked, known or seen', 'it is the question', 'L_iq', 'The clause is not the thing asked or known: it describes a person or thing already named.'),
   ('no', 'it describes a person or thing already named', 'it describes a noun', 'L_relative', 'The clause is the thing that is asked, known or wondered at, and no noun stands before it.')]),
 'n_prev': ('What is the main verb before the clause like?', [
   ('pos', 'positive: a verb of hindering or refusing (impedit, deterret, deprecor)', 'positive hindering verb', 'L_quominus', 'The main verb is not a positive verb of hindering: it is negative or about doubt.'),
   ('neg', 'negative or doubting (non dubito, nemo dubitat, haud dubium, nemo est)', 'negative or doubting verb', 'L_quin', 'The main verb is not negative or about doubt: it is a positive verb of hindering.')]),
 'n_dum': ('What is the mood of the verb?', [
   ('ind', 'indicative', 'verb indicative', 'L_dum_ind', 'The verb is not indicative: it is a subjunctive of aim.'),
   ('subj', 'subjunctive', 'verb subjunctive', 'L_dum_subj', 'The verb is indicative: a plain fact in time.')]),
 'n_prius': ('What is the mood of the verb?', [
   ('ind', 'indicative', 'verb indicative', 'L_prius_ind', 'The verb is not indicative: it is a subjunctive of anticipation.'),
   ('subj', 'subjunctive', 'verb subjunctive', 'L_prius_subj', 'The verb is indicative: a plain fact in time.')]),
 'n_cause': ('Whose reason is it?', [
   ('own', "the writer's own, as a fact (indicative)", "writer's own reason", 'L_cause_ind', 'The reason is not given as the writer\'s own fact: the verb is subjunctive and reports someone else\'s reason.'),
   ('other', "someone else's reason, or one that is denied (subjunctive)", "someone else's reason", 'L_cause_subj', 'The verb is indicative, so the writer states the reason as a fact.')]),
 'n_conc': ('What is the mood of the verb?', [
   ('ind', 'indicative', 'verb indicative', 'L_conc_ind', 'The verb is not indicative: it is a subjunctive.'),
   ('subj', 'subjunctive', 'verb subjunctive', 'L_conc_subj', 'The verb is indicative: it states a fact.')]),
 'n_rel': ('Does the verb have a subjunctive that says what the main verb was for?', [
   ('purpose', 'yes: it says what it was for (purpose)', 'subjunctive of purpose', 'L_relpurpose', 'The verb is indicative or does not say what the main verb was for: it is a plain description.'),
   ('plain', 'no: it is a plain description', 'a plain description', 'L_relative', 'The verb is subjunctive and says what the main verb was for.')]),
}

# ---- the clause names, as an examiner accepts them: leaf id -> (name, what it means)
LEAVES = {
 'L_quo': ('purpose clause with quo and a comparative', 'quo + a comparative + subjunctive: "so that … the more easily"'),
 'L_post': ('time clause with postquam, ubi or simul atque and a perfect indicative', 'the perfect indicative needs "had" in English: "after he had come"'),
 'L_utind': ('ut with the indicative', '"as" or "when, as soon as"; there is no subjunctive, so it is not purpose or result'),
 'L_result': ('result clause', 'signpost + ut + subjunctive: "so … that"; the negative is ut non, ut nemo, ut nihil'),
 'L_result2': ('result clause after a verb of bringing about', 'ut + subjunctive after efficio, facio, fit, accidit: "that"; there is no signpost'),
 'L_icmd': ('indirect command', 'ut + subjunctive after a verb of ordering or asking: "to do …"'),
 'L_fear_ut': ('fearing clause (ut = that … not)', 'after a verb of fearing ut means "that … not": the thing wished for may not happen'),
 'L_iq_ut': ('indirect question with ut meaning how', 'ut + subjunctive after a verb of seeing or asking: "how …"'),
 'L_purpose': ('purpose clause', 'ut + subjunctive: "in order that, so that … may"; the negative is ne'),
 'L_icmd_neg': ('indirect command (negative)', 'ne + subjunctive after a verb of ordering or asking: "not to do …"'),
 'L_fear_ne': ('fearing clause (ne = that)', 'after a verb of fearing ne means "that": the thing feared may happen'),
 'L_care': ('clause of precaution', 'ne or ut + subjunctive after caveo, curo, video: "take care that … not"'),
 'L_purpose_neg': ('negative purpose clause', 'ne + subjunctive: "so that … not", "lest"'),
 'L_cumprep': ('cum the preposition', 'cum + ablative noun: "with"; there is no clause'),
 'L_inverse': ('inverse cum clause', 'the main event is in the cum clause: "he had scarcely … when …"'),
 'L_cumind': ('cum with the indicative', '"when" or "whenever": pure time'),
 'L_cum_circ': ('circumstantial cum clause', 'cum + imperfect or pluperfect subjunctive: "when, after"'),
 'L_cum_causal': ('causal cum clause', 'cum + subjunctive giving a reason: "since, as"'),
 'L_cum_conc': ('concessive cum clause', 'cum + subjunctive giving a contrast, usually with tamen: "although"'),
 'L_iq': ('indirect question', 'a question word + subjunctive after a verb of asking, knowing or seeing'),
 'L_relative': ('relative clause with the indicative', 'a plain description of a person or thing already named'),
 'L_quominus': ('clause of preventing with quominus', 'quominus + subjunctive after a verb of hindering or refusing: "from doing"'),
 'L_quin': ('quin clause', 'quin + subjunctive after a negative or doubting main verb: "that", "who … not"'),
 'L_dum_ind': ('dum with the indicative', '"while" (present), "as long as" (any tense) or "until" (a fact)'),
 'L_dum_subj': ('dum with the subjunctive', '"until" with an aim or an expectation'),
 'L_prius_ind': ('priusquam clause with the indicative', '"before", a plain fact'),
 'L_prius_subj': ('priusquam clause with the subjunctive', '"before … could": the event is expected, intended or prevented'),
 'L_cause_ind': ("causal clause with the indicative (the writer's own reason)", 'quod, quia, quoniam + indicative: "because, since"'),
 'L_cause_subj': ('causal clause with the subjunctive (a reported or denied reason)', 'quod or quia + subjunctive: "because (as he said)", or "not because"'),
 'L_conc_ind': ('concessive clause with the indicative', 'quamquam or etsi + indicative: "although", a fact'),
 'L_conc_subj': ('concessive clause with the subjunctive', 'quamvis or licet + subjunctive: "however much, although"'),
 'L_relpurpose': ('relative clause of purpose', 'qui + subjunctive: "who was to, to do …"'),
 'L_si_open': ('open condition (indicative)', 'the speaker does not say whether the "if" is true; a future "if" uses the future or future perfect, which English translates with a present'),
 'L_si_ideal': ('ideal condition (present or perfect subjunctive)', '"if … were to …, … would …": imagined, not expected'),
 'L_si_now': ('unreal condition, present time (imperfect subjunctive)', '"if … were …, … would …": false now'),
 'L_si_past': ('unreal condition, past time (pluperfect subjunctive)', '"if … had …, … would have …": false in the past'),
 'L_si_mixed': ('mixed condition', 'the "if" and the conclusion are in different tenses, so they speak of different times: "if … had …, … would now …"'),
}

# ---- the sentences: id, sets, Latin, reference ('' = ours), clause in bold, words, path of right answers, literal, natural, why [, name override]
S = []
def add(i, sets, la, ref, focus, words, path, lit, nat, why, name=None):
    S.append(dict(id=i, sets=sets.split(), la=la, ref=ref, focus=focus, words=words, path=path.split(), lit=lit, nat=nat, why=why, name=name))
# set ut
add('u1', 'ut all', 'equiti admoti equi, ut persequi hostem posset', 'Livy 2.20.12', 'ut persequi hostem posset', 'eques the cavalry (a group) · admoveō, admōtus I bring up · equus horse · persequor I pursue · hostis enemy',
    'ut subj no none', 'the horses were brought up to the cavalry, in order that it might pursue the enemy', 'The cavalry were given their horses so that they could pursue the enemy.',
    'ut + the subjunctive posset, with no signpost in the main clause and no verb of ordering or fearing: the horses were brought up with an aim.')
add('u2', 'ut all', 'iam res Romana adeo erat valida, ut cuilibet finitimarum civitatum bello par esset', 'Livy 1.9.1', 'ut cuilibet finitimarum civitatum bello par esset', 'iam by now · rēs Rōmāna the Roman state · adeō so · validus strong · cuilibet to any · fīnitimus neighbouring · cīvitās state · bellō in war · pār equal',
    'ut subj yes', 'by now the Roman state was so strong that it was equal in war to any neighbouring state', 'By now Rome was so strong that she could match any neighbouring state in war.',
    'adeo is the signpost, and esset is subjunctive: a result, not an aim.')
add('u3', 'ut all', 'quo facilius collatis utrorumque factis, qui viri praeferendi sint, possit iudicari', 'Nepos, Hannibal 13.4', 'quo facilius collatis utrorumque factis, qui viri praeferendi sint, possit iudicari',
    'facilius more easily · cōferō, collātus I compare · uterque each of two · factum deed · praeferō I prefer · iūdicō I judge', 'quo',
    'by which more easily, the deeds of both having been compared, it may be judged which men are to be preferred', 'so that, when the deeds of both have been compared, it may be more easily judged which men should be preferred',
    'quo is used instead of ut because the clause has a comparative, facilius.')
add('u4', 'ut all', 'ut vidit iuvenem, specie praesentis inarsit', 'Ovid, Metamorphoses 7.83', 'ut vidit iuvenem', 'videō, vīdī I see · iuvenis young man · speciēs appearance · praesēns present · inārdescō, inārsī I catch fire',
    'ut ind', 'as she saw the young man, she caught fire at the sight of him', 'As soon as she saw the young man, she caught fire at the sight of him.',
    'vidit is a perfect indicative, so ut means "as soon as"; a subjunctive would be needed for purpose or result.')
add('u5', 'ut all', 'effecit ut ea elephantus ornatus ire posset, qua antea unus homo inermis vix poterat repere', 'Nepos, Hannibal 3.4', 'ut ea elephantus ornatus ire posset', 'efficiō, effēcī I bring about · elephantus elephant · ōrnātus loaded · īre to go · quā where · antea before · inermis unarmed · vix hardly · rēpō I crawl',
    'ut subj no effect', 'he brought it about that a loaded elephant could go where before a single unarmed man could hardly crawl', 'He made it possible for a loaded elephant to go where before a lone unarmed man could hardly crawl.',
    'effecit is a verb of bringing about; the ut clause says what was achieved, so it is a result clause with no signpost.')
add('u6', 'ut all', 'sit procul omne nefas; ut ameris, amabilis esto', 'Ovid, Ars Amatoria 2.107', 'ut ameris', 'prōcul far off · nefās wrong · amō, amātus I love · amābilis lovable · estō be (future imperative)',
    'ut subj no none', 'let all wrong be far off; in order that you may be loved, be lovable', 'Keep every wrong far off; to be loved, be lovable.',
    'ameris is a present subjunctive passive, there is no signpost, and the clause says what "be lovable" is for: a purpose.')
add('u7', 'ut all', 'rex milites mittit ne hostes urbem capiant.', '', 'ne hostes urbem capiant', 'rēx king · mīles soldier · mittō I send · hostis enemy · urbs city · capiō I take',
    'ne none', 'the king sends soldiers lest the enemy take the city', 'The king sends soldiers so that the enemy may not take the city.',
    'ne + the subjunctive capiant, and the main verb says what is done, not ordering or fearing: a negative purpose.')
add('u8', 'ut all', 'tam celeriter fugit ut nemo eum videret.', '', 'ut nemo eum videret', 'tam so · celeriter quickly · fugiō I flee · nēmō nobody · videō I see',
    'ut subj yes', 'he fled so quickly that nobody saw him', 'He fled so quickly that nobody saw him.', 'tam is the signpost, and ut nemo is the negative of a result clause.')
add('u9', 'ut all', 'dux legatos misit qui pacem peterent.', '', 'qui pacem peterent', 'dux general · lēgātus envoy · mittō I send · pāx peace · petō I seek',
    'rel purpose', 'the general sent envoys who might seek peace', 'The general sent envoys to seek peace.', 'qui + the subjunctive peterent says what the envoys were sent for: a relative clause of purpose.')
add('u10', 'ut all', 'flumen latius erat quam ut milites id transirent.', '', 'ut milites id transirent', 'flūmen river · lātus wide · mīles soldier · trānseō I cross',
    'ut subj yes', 'the river was wider than that the soldiers might cross it', 'The river was too wide for the soldiers to cross it.',
    'latius is a comparative, and quam ut + the subjunctive gives "too … to".', 'result clause: comparative + quam ut ("too … to")')
# set indirect
add('i1', 'indirect all', 'item imperat, ut hastas equites erigerent', 'Livy 1.27.9', 'ut hastas equites erigerent', 'item likewise · imperō I order · hasta spear · eques horseman · ērigō I raise',
    'ut subj no order', 'likewise he orders that the cavalry should raise their spears', 'He likewise orders the cavalry to raise their spears.', 'imperat is a verb of ordering, and ut + the subjunctive erigerent says what is ordered.')
add('i2', 'indirect all', 'regem rogaverunt ne bellum gereret.', '', 'ne bellum gereret', 'rēx king · rogō I ask · bellum war · gerō I wage',
    'ne order', 'they asked the king that he should not wage war', 'They asked the king not to wage war.', 'rogaverunt is a verb of asking, so ne + the subjunctive gives what they asked him not to do.')
add('i3', 'indirect all', 'umbrarumque rogat rapta cum coniuge regem, ne properent artus anima fraudare senili', 'Ovid, Metamorphoses 7.249–250', 'ne properent artus anima fraudare senili',
    'umbrae shades · rogō I ask · rapta cum coniuge with his stolen wife · rēx king · properō I hurry · artūs limbs · anima breath · fraudō I cheat · senīlis old',
    'ne order', 'she asks the king of the shades, with his stolen wife, that they should not hurry to cheat the limbs of an old man\'s breath', 'She asks the king of the shades and his stolen wife not to hurry to cheat the old man\'s limbs of their breath.',
    'rogat is a verb of asking, so ne + the subjunctive properent gives what she asks them not to do.')
add('i4', 'indirect all', 'quae mora sit sociis, miratur Agenore natus', 'Ovid, Metamorphoses 3.51', 'quae mora sit sociis', 'mora delay · sociī companions · mīror I wonder · Agenore nātus son of Agenor (Cadmus)',
    'qw yes', 'what the delay is to his companions the son of Agenor wonders', 'The son of Agenor wonders what is delaying his companions.',
    'quae is a question word, the clause is what Cadmus wonders about, and sit is subjunctive: an indirect question.')
add('i5', 'indirect all', 'sed timuit, ne forte sacer tot ab ignibus aether conciperet flammas longusque ardesceret axis', 'Ovid, Metamorphoses 1.254–255', 'ne forte sacer tot ab ignibus aether conciperet flammas longusque ardesceret axis',
    'timeō, timuī I fear · forte perhaps · sacer sacred · ignis fire · aethēr the upper air · concipiō I catch · flamma flame · ārdescō I blaze up · axis axis of the sky',
    'ne fear', 'but he feared that the sacred upper air might perhaps catch flames from so many fires and the long axis blaze up', 'But he feared that the sacred upper air might catch fire from so many fires and the long axis of the sky blaze up.',
    'timuit is a verb of fearing, so ne means "that": the thing feared is that the sky will catch fire.')
add('i6', 'indirect all', 'statim ad Eumenem deductus est, quod nemo dubitabat quin aliquid de pace esset scriptum', 'Nepos, Hannibal 11.2', 'quin aliquid de pace esset scriptum',
    'statim at once · dēdūcō, dēductus I take · quod because · nēmō nobody · dubitō I doubt · aliquid something · pāx peace · scrībō, scrīptus I write',
    'prev neg', 'he was taken at once to Eumenes, because nobody doubted that something about peace had been written', 'He was taken at once to Eumenes, because nobody doubted that something about peace was written in it.',
    'nemo dubitabat is a negative main verb of doubting, so the clause after it opens with quin.')
add('i7', 'indirect all', 'neque illum se deprecari, quo minus pergat, ut coeperit', 'Livy 3.9.10', 'quo minus pergat',
    'neque and not · deprecor I plead against · quominus from (doing) · pergō I go on · incipiō, coepī I begin', 'prev pos',
    'and that he did not plead against his going on as he had begun', 'He said that he did not beg the tribune not to go on as he had begun.',
    'deprecari is a positive verb of refusing or pleading against, so the clause after it opens with quo minus, "from doing".')
add('i8', 'indirect all', 'dux militibus imperavit ut castra munirent.', '', 'ut castra munirent', 'dux general · mīles soldier · imperō I order (+ dative) · castra camp · mūniō I fortify',
    'ut subj no order', 'the general ordered the soldiers that they should fortify the camp', 'The general ordered the soldiers to fortify the camp.', 'imperavit takes a dative and means ordering, so ut + the subjunctive gives the order.')
add('i9', 'indirect all', 'rogavit nuntium ubi hostes essent.', '', 'ubi hostes essent', 'rogō I ask · nūntius messenger · ubi where · hostis enemy',
    'qw yes', 'he asked the messenger where the enemy were', 'He asked the messenger where the enemy were.', 'ubi is a question word here, the clause is what was asked, and essent is subjunctive: an indirect question.')
add('i10', 'indirect all', 'timeo ut amicus veniat.', '', 'ut amicus veniat', 'timeō I fear · amīcus friend · veniō I come',
    'ut subj no fear', 'I fear that my friend may not come', 'I fear that my friend will not come.', 'timeo is a verb of fearing, so ut means "that … not": I want him to come and fear that he will not.')
# set cum
add('c1', 'cum all', 'invitati hospitaliter per domos cum situm moeniaque et frequentem tectis urbem vidissent, mirantur tam brevi rem Romanam crevisse', 'Livy 1.9.9', 'cum situm moeniaque et frequentem tectis urbem vidissent',
    'invītō, invītātus I invite · hospitāliter hospitably · domus house · situs site · moenia walls · frequēns crowded · tēcta buildings · mīror I marvel · tam brevī in so short a time · crēscō I grow',
    'cum verb subj when', 'when they had seen the site and the walls and the city crowded with buildings, they marvel that the Roman state had grown in so short a time', 'When they had seen the site, the walls and a city crowded with buildings, they marvelled that Rome had grown so quickly.',
    'cum has a verb after it (vidissent, pluperfect subjunctive) and only sets the scene: a circumstantial clause.')
add('c2', 'cum all', 'itaque plenus minarum iraeque profectus in castra cum maximis itineribus isset, non tamen praevenire famam … potuit', 'Livy 8.30.12, shortened', 'cum maximis itineribus isset',
    'plēnus full · minae threats · īra anger · proficīscor, profectus I set out · castra camp · iter, itineris march · eō, īre, iī I go · tamen yet · praevenīre to forestall · fāma report',
    'cum verb subj although', 'since he had gone by the longest marches, yet he could not forestall the report', 'Although he had gone by very long marches, he could not forestall the report of his arrival.',
    'cum + the pluperfect subjunctive isset, and the main clause has non tamen: a contrast, so a concessive clause.')
add('c3', 'cum all', 'cum puerum vidit visumque optavit habere', 'Ovid, Metamorphoses 4.316', 'cum puerum vidit visumque optavit habere',
    'puer boy · videō, vīdī I see · optō I want · habēre to have', 'cum verb ind plain', 'when she saw the boy and, once seen, wanted to have him', 'When she saw the boy, she wanted him as soon as she had seen him.',
    'vidit and optavit are perfect indicatives, and the main clause does not set a scene: cum only says when.')
add('c4', 'cum all', 'nondum Hannibal e castris exierat, cum pugnantium clamorem audivit', 'Livy 27.42.1', 'cum pugnantium clamorem audivit',
    'nōndum not yet · castra camp · exeō, exīre, exiī I go out · pugnō I fight · clāmor shout · audiō, audīvī I hear', 'cum verb ind inverse',
    'Hannibal had not yet gone out of the camp, when he heard the shouting of the fighters', 'Hannibal had not yet left the camp when he heard the shouting of the fighters.',
    'nondum and a pluperfect in the main clause set the scene, and the sudden event is in the cum clause with a perfect indicative.')
add('c5', 'cum all', 'cum iam virium haud paeniteret, consilium deinde viribus parat', 'Livy 1.8.6', 'cum iam virium haud paeniteret',
    'iam by now · vīrēs strength · haud not · paenitet it displeases · cōnsilium plan · deinde then · parō I prepare', 'cum verb subj since',
    'since by now he was not at all dissatisfied with his strength, he then prepares a plan for his strength', 'Since he was by now quite satisfied with his strength, he then prepares a plan to match it.',
    'cum + the imperfect subjunctive paeniteret gives the reason for the main verb, helped by iam: a causal clause.')
add('c6', 'cum all', 'cum amico ad urbem venit.', '', 'cum amico', 'amīcus friend · urbs city · veniō I come', 'cum noverb', 'with a friend he comes to the city', 'He comes to the city with a friend.',
    'amico is an ablative noun and there is no verb in the phrase: cum is a preposition.')
add('c7', 'cum all', 'cum rex fortis esset, milites tamen eum non amabant.', '', 'cum rex fortis esset', 'rēx king · fortis brave · mīles soldier · tamen yet · amō I love',
    'cum verb subj although', 'when the king was brave, the soldiers yet did not love him', 'Although the king was brave, the soldiers did not love him.', 'cum + the subjunctive esset, and the main clause has tamen: a contrast, so a concessive clause.')
add('c8', 'cum all', 'cum rex venisset, milites tacuerunt.', '', 'cum rex venisset', 'rēx king · veniō I come · mīles soldier · taceō I am silent', 'cum verb subj when',
    'when the king had come, the soldiers were silent', 'When the king had come, the soldiers were silent.', 'cum + the pluperfect subjunctive venisset, with no reason or contrast: a circumstantial clause.')
add('c9', 'cum all', 'cum Caesar venit, Galli timent.', '', 'cum Caesar venit', 'Caesar Caesar · veniō I come · Gallī the Gauls · timeō I fear', 'cum verb ind plain',
    'when Caesar comes, the Gauls are afraid', 'Whenever Caesar comes, the Gauls are afraid.', 'venit is indicative and the main clause does not set a scene: cum only says when, or whenever.')
add('c10', 'cum all', 'cum dixisset Sabinus centenis milibus sibi constare singulos servos', 'Seneca, Letters 27.7', 'cum dixisset Sabinus centenis milibus sibi constare singulos servos',
    'dīcō, dixisset he had said · centēnī a hundred each · mīlia thousands · cōnstō I cost · singulī one each · servus slave', 'cum verb subj when',
    'when Sabinus had said that each slave cost him a hundred thousand', 'When Sabinus had said that each of his slaves cost him a hundred thousand sesterces,', 'cum + the pluperfect subjunctive dixisset only sets the scene: a circumstantial clause.')
# set time
add('t1', 'time all', 'ad Alpes posteaquam venit, qua Italiam ab Gallia seiungunt', 'Nepos, Hannibal 3.4', 'posteaquam venit', 'Alpēs the Alps · posteāquam after · veniō, vēnī I come · quā where · seiungō I separate',
    'post', 'after he came to the Alps, where they separate Italy from Gaul', 'After he had come to the Alps, where they separate Italy from Gaul,', 'posteaquam + the perfect indicative venit: English needs "had".')
add('t2', 'time all', 'postquam consul ad urbem pervenit, portas clausit.', '', 'postquam consul ad urbem pervenit', 'postquam after · cōnsul consul · urbs city · perveniō, pervēnī I reach · porta gate · claudō, clausī I shut',
    'post', 'after the consul reached the city, he shut the gates', 'After the consul had reached the city, he shut the gates.', 'postquam + the perfect indicative pervenit: English needs "had".')
add('t3', 'time all', 'dum haec geruntur, nostris omnibus occupatis qui erant in agris reliqui discesserunt', 'Caesar, Gallic War 4.34.3', 'dum haec geruntur', 'dum while · gerō I do · noster ours · occupō I occupy · ager field · reliquī the rest · discēdō, discessī I go away',
    'dum ind', 'while these things are being done, the rest who were in the fields went away', 'While this was going on, all our men being busy, the others who were in the fields went off.', 'dum + the present indicative geruntur: "while", and the present is translated as a past ("were being done").')
add('t4', 'time all', 'consul exspectavit dum milites ad flumen pervenirent.', '', 'dum milites ad flumen pervenirent', 'cōnsul consul · exspectō, exspectāvī I wait · mīles soldier · flūmen river · perveniō I reach',
    'dum subj', 'the consul waited until the soldiers should reach the river', 'The consul waited until the soldiers should reach the river.', 'dum + the subjunctive pervenirent: the consul was waiting for it, so "until" with an aim.')
add('t5', 'time all', 'rex, priusquam hostes advenerunt, urbem reliquit.', '', 'priusquam hostes advenerunt', 'rēx king · priusquam before · hostis enemy · adveniō, advēnī I arrive · urbs city · relinquō, relīquī I leave',
    'prius ind', 'the king, before the enemy arrived, left the city', 'The king left the city before the enemy arrived.', 'priusquam + the indicative advenerunt: the enemy did arrive, a plain fact.')
add('t6', 'time all', 'haerens in tergo Romanus, priusquam fores portarum obicerentur, velut agmine uno inrumpit', 'Livy 1.14.11', 'priusquam fores portarum obicerentur',
    'haereō I stick · tergum back · fōrēs doors · porta gate · obiciō I shut · velut as if · agmen column · inrumpō I burst in', 'prius subj',
    'sticking to their rear, the Roman, before the doors of the gates were shut, bursts in as if in one column', 'Sticking to their rear, the Romans burst in as if in one column before the doors of the gates could be shut.', 'priusquam + the subjunctive obicerentur: the shutting was prevented, so "before … could".')
add('t7', 'time all', 'ille omnibus primo precibus petere contendit ut in Gallia relinqueretur, partim quod insuetus navigandi mare timeret', 'Caesar, Gallic War 5.6.3 (shortened)', 'quod insuetus navigandi mare timeret',
    'preces pleas · contendō I strive · relinquō I leave · partim partly · īnsuētus unused · nāvigō I sail · mare sea · timeō I fear', 'cause other',
    'he strove with every kind of plea to be left in Gaul, partly because he feared the sea, being unused to sailing', 'He begged with every kind of plea to be left in Gaul, partly because (he said) he feared the sea, being unused to sailing.',
    'quod + the subjunctive timeret gives Dumnorix\'s reason as he gave it, not Caesar\'s own.')
add('t8', 'time all', 'nuntius in urbe mansit quia hostes timebat.', '', 'quia hostes timebat', 'nūntius messenger · urbs city · maneō, mānsī I stay · quia because · hostis enemy · timeō I fear',
    'cause own', 'the messenger stayed in the city because he feared the enemy', 'The messenger stayed in the city because he was afraid of the enemy.', 'quia + the indicative timebat: the writer states the reason as a fact.')
add('t9', 'time all', 'sis licet antiquo Nireus adamatus Homero', 'Ovid, Ars Amatoria 2.109', 'licet', 'sum, sīs you may be · licet although · antīquus old · Nīreus Nireus, a handsome Greek · adamō, adamātus I love · Homērus Homer',
    'conc subj', 'although you be Nireus, loved by old Homer', 'Even though you were Nireus, loved by old Homer,', 'licet + the subjunctive sis: "although", with an assumption.')
add('t10', 'time all', 'quamquam hostes multi erant, milites non fugerunt.', '', 'quamquam hostes multi erant', 'quamquam although · hostis enemy · multī many · mīles soldier · fugiō, fūgī I flee',
    'conc ind', 'although the enemy were many, the soldiers did not flee', 'Although the enemy were many, the soldiers did not flee.', 'quamquam + the indicative erant: it states a fact.')
# set si (conditions)
add('s1', 'si all', 'si adfinitatis inter vos, si conubii piget, in nos vertite iras', 'Livy 1.13.3', 'si adfinitatis inter vos, si conubii piget',
    'adfīnitās relationship by marriage · cōnūbium marriage · piget it disgusts (+ genitive of what disgusts) · vertō I turn · īra anger',
    'si open', 'if of the family tie between you, if of the marriage it disgusts you, turn your anger on us', 'If you are disgusted by the family tie and the marriages between you, turn your anger on us.',
    'piget is indicative and the conclusion vertite is a command: the Sabine women leave open whether the men are really disgusted.')
add('s2', 'si all', 'si tu is es, cui nuptam esse me arbitror, et virum et regem appello', 'Livy 1.47.3', 'si tu is es, cui nuptam esse me arbitror',
    'is the man · nūptus married · arbitror I think · vir husband · rēx king · appellō I call',
    'si open', 'if you are that man to whom I think I am married, I call you both husband and king', 'If you are the man I think I am married to, I call you both husband and king.',
    'es and appello are both indicative: Tullia leaves open whether he is the man, and his actions will answer.')
add('s3', 'si all', 'quod bellum, si prima satis prospera fuissent, haud dubie ad Romanos pervenisset', 'Livy 8.3.6', 'si prima satis prospera fuissent',
    'quod bellum and that war · prīma the first events · satis enough · prosperus successful · haud dubiē without doubt · perveniō, pervēnī I reach',
    'si past', 'which war, if the first things had been successful enough, would without doubt have reached the Romans', 'And that war would undoubtedly have reached the Romans, if the first events had been successful enough.',
    'fuissent and pervenisset are both pluperfect subjunctive: the first events were not successful enough, and the war never came.')
add('s4', 'si all', 'falleret et posset credi Latonia, si non corneus huic arcus, si non foret aureus illi', 'Ovid, Metamorphoses 1.696–697', 'si non corneus huic arcus, si non foret aureus illi',
    'fallō I deceive · crēdō I believe · Lātōnia daughter of Latona (Diana) · corneus of horn · arcus bow · aureus golden · foret = esset',
    'si now', 'she would deceive and could be believed to be Latona\'s daughter, if the bow of the one were not of horn, if that of the other were not golden', 'She would deceive, and might be taken for Latona\'s daughter, if the bow of one were not horn and that of the other were not gold.',
    'falleret, posset and foret are all imperfect subjunctive, and the bows do differ: the "if" is false now.')
add('s5', 'si all', 'atque ego, si virtus in me dubitabilis esset, nobilitate potens essem', 'Ovid, Metamorphoses 13.21–22', 'si virtus in me dubitabilis esset',
    'virtūs courage · dubitābilis open to doubt · nōbilitās noble birth · potēns powerful',
    'si now', 'and I, if courage in me were open to doubt, would be powerful by noble birth', 'And I, if my courage were in doubt, would be strong in my noble birth.',
    'esset and essem are both imperfect subjunctive: Ajax is sure that his courage is not in doubt.')
add('s6', 'si all', 'si cum hac exceptione detur sapientia, ut illam inclusam teneam nec enuntiem, reiciam', 'Seneca, Letters 6.4', 'si cum hac exceptione detur sapientia, ut illam inclusam teneam nec enuntiem',
    'exceptiō condition · dō, dare I give · sapientia wisdom · inclūdō, inclūsus I shut in · teneō I keep · ēnūntiō I tell out · rēiciō I reject',
    'si ideal', 'if wisdom were given with this condition, that I should keep it shut up and not tell it out, I should reject it', 'If wisdom were offered me on the condition that I keep it shut up and tell nobody, I should refuse it.',
    'detur and reiciam are both present subjunctive: Seneca imagines an offer that he does not expect to be made. (reiciam looks like a future, but the mood of the "if" decides.)')
add('s7', 'si all', 'si nuntius venerit, consul urbem relinquet.', '', 'si nuntius venerit', 'nūntius messenger · veniō I come · cōnsul consul · urbs city · relinquō I leave',
    'si open', 'if the messenger shall have come, the consul will leave the city', 'If the messenger comes, the consul will leave the city.',
    'venerit is a future perfect indicative, and the conclusion relinquet is a future indicative: an open condition about the future, where English says "comes".')
add('s8', 'si all', 'si quis hoc dicat, ei non credam.', '', 'si quis hoc dicat', 'quis anyone · dīcō I say · crēdō I believe (+ dative)',
    'si ideal', 'if anyone should say this, I should not believe him', 'If anyone were to say this, I should not believe him.',
    'dicat and credam are both present subjunctive: "were to … would", an imagined case.')
add('s9', 'si all', 'nisi consul adfuisset, milites urbem non servavissent.', '', 'nisi consul adfuisset', 'nisi unless, if … not · cōnsul consul · adsum, adfuī I am present · mīles soldier · urbs city · servō I save',
    'si past', 'unless the consul had been present, the soldiers would not have saved the city', 'If the consul had not been there, the soldiers would not have saved the city.',
    'adfuisset and servavissent are both pluperfect subjunctive, so this is unreal about the past: the consul was there, and the soldiers did save the city.')
add('s10', 'si all', 'si dux nobiscum mansisset, nunc urbem teneremus.', '', 'si dux nobiscum mansisset', 'dux general · nōbīscum with us · maneō, mānsī I stay · nunc now · urbs city · teneō I hold',
    'si mixed', 'if the general had stayed with us, we should now be holding the city', 'If the general had stayed with us, we should be holding the city now.',
    'mansisset is pluperfect (the past) and teneremus is imperfect (now): the "if" is about the past and the result about the present, so the condition is mixed.')

# ---- build checks
leaf_ids = set(LEAVES)
for nid, (q, opts) in TREE.items():
    ids = [o[0] for o in opts]; assert len(ids) == len(set(ids)), nid
    for o in opts: assert o[3] in TREE or o[3] in leaf_ids, (nid, o[3])
src = {w: _norm(' '.join(text(w).values())) for w in ('livy', 'met', 'nepos-hannibal', 'seneca-ep', 'ars', 'caesar-bg', 'roscius', 'aeneid')}
WORK = {'Livy': 'livy', 'Ovid, Metamorphoses': 'met', 'Ovid, Ars': 'ars', 'Nepos': 'nepos-hannibal', 'Seneca': 'seneca-ep', 'Caesar': 'caesar-bg'}
for s in S:
    node = 'root'
    for k, oid in enumerate(s['path']):
        assert node in TREE, (s['id'], 'path longer than the tree', oid)
        opt = {o[0]: o for o in TREE[node][1]}.get(oid); assert opt, (s['id'], node, oid)
        node = opt[3]
    assert node in leaf_ids, (s['id'], 'path ends before a leaf', node)
    s['leaf'] = node
    assert s['focus'] in s['la'], (s['id'], 'focus not in the sentence')
    if s['ref']:
        w = next(v for k, v in WORK.items() if s['ref'].startswith(k))
        for piece in re.split('…', s['la']):
            p = _norm(piece)
            if len(p.split()) >= 2: assert f' {p} ' in f' {src[w]} ', (s['id'], 'Roman Latin not found:', piece)
ids = [s['id'] for s in S]; assert len(ids) == len(set(ids))
sets = {}
for s in S:
    for z in s['sets']: sets.setdefault(z, []).append(s['id'])
for z, v in sets.items():
    if z != 'all': assert 8 <= len(v) <= 10, (z, len(v))
    ours = sum(1 for i in v if not next(s for s in S if s['id'] == i)['ref'])
print({z: (len(v), 'ours', sum(1 for i in v if not next(s for s in S if s['id'] == i)['ref'])) for z, v in sets.items()})

tree = {nid: {'q': q, 'opts': [{'id': o[0], 't': o[1], 'tr': o[2], 'to': o[3], 'no': o[4]} for o in opts]} for nid, (q, opts) in TREE.items()}
leaves = {k: {'name': v[0], 'gloss': v[1]} for k, v in LEAVES.items()}
sentences = {s['id']: {k: s[k] for k in ('la', 'ref', 'focus', 'words', 'path', 'lit', 'nat', 'why', 'name', 'leaf')} for s in S}
data = {'tree': tree, 'leaves': leaves, 'sentences': sentences, 'sets': sets}
(ROOT / 'data' / 'lat-clause.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
tpl = (ROOT / 'data' / 'lat-clause.tpl.js').read_text(encoding='utf-8')
js = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
head = '/* widgets/lat-clause.js: GENERATED by data/lat_clause_build.py from data/lat-clause.tpl.js and data/lat-clause.json. Edit the template or the build script, not this file. */\n'
(ROOT / 'widgets' / 'lat-clause.js').write_text(head + js, encoding='utf-8')
print('widgets/lat-clause.js', len(head + js), 'bytes;', len(S), 'sentences')

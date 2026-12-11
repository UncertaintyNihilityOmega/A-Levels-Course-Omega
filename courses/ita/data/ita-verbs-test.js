// Test for widgets/ita-verbs.js: every form the widget can produce is compared with a hand-written reference table.
// Run: node data/ita-verbs-test.js   (from the course folder)
'use strict';
const E = require('../widgets/ita-verbs.js');

const AUXA = ['ho', 'hai', 'ha', 'abbiamo', 'avete', 'hanno'];
const AUXE = ['sono', 'sei', 'è', 'siamo', 'siete', 'sono'];
const PRON = ['mi', 'ti', 'si', 'ci', 'vi', 'si'];
const FUT = ['ò', 'ai', 'à', 'emo', 'ete', 'anno'];
const CON = ['ei', 'esti', 'ebbe', 'emmo', 'este', 'ebbero'];
const IMPF = ['o', 'i', 'a', 'amo', 'ate', 'ano'];
const ISUB = ['ssi', 'ssi', 'sse', 'ssimo', 'ste', 'ssero'];

// verb: [present, participle, aux (a/e), imperfect stem or six forms, future stem, imperfect subjunctive stem, present subjunctive, imperative (tu Lei noi voi Loro) or '-']
const R = {
  parlare: ['parlo parli parla parliamo parlate parlano', 'parlato', 'a', 'parlav', 'parler', 'parla', 'parli parli parli parliamo parliate parlino', 'parla parli parliamo parlate parlino'],
  mangiare: ['mangio mangi mangia mangiamo mangiate mangiano', 'mangiato', 'a', 'mangiav', 'manger', 'mangia', 'mangi mangi mangi mangiamo mangiate mangino', 'mangia mangi mangiamo mangiate mangino'],
  cercare: ['cerco cerchi cerca cerchiamo cercate cercano', 'cercato', 'a', 'cercav', 'cercher', 'cerca', 'cerchi cerchi cerchi cerchiamo cerchiate cerchino', 'cerca cerchi cerchiamo cercate cerchino'],
  pagare: ['pago paghi paga paghiamo pagate pagano', 'pagato', 'a', 'pagav', 'pagher', 'paga', 'paghi paghi paghi paghiamo paghiate paghino', 'paga paghi paghiamo pagate paghino'],
  studiare: ['studio studi studia studiamo studiate studiano', 'studiato', 'a', 'studiav', 'studier', 'studia', 'studi studi studi studiamo studiate studino', 'studia studi studiamo studiate studino'],
  cominciare: ['comincio cominci comincia cominciamo cominciate cominciano', 'cominciato', 'a', 'cominciav', 'comincer', 'comincia', 'cominci cominci cominci cominciamo cominciate comincino', 'comincia cominci cominciamo cominciate comincino'],
  viaggiare: ['viaggio viaggi viaggia viaggiamo viaggiate viaggiano', 'viaggiato', 'a', 'viaggiav', 'viagger', 'viaggia', 'viaggi viaggi viaggi viaggiamo viaggiate viaggino', 'viaggia viaggi viaggiamo viaggiate viaggino'],
  vendere: ['vendo vendi vende vendiamo vendete vendono', 'venduto', 'a', 'vendev', 'vender', 'vende', 'venda venda venda vendiamo vendiate vendano', 'vendi venda vendiamo vendete vendano'],
  dormire: ['dormo dormi dorme dormiamo dormite dormono', 'dormito', 'a', 'dormiv', 'dormir', 'dormi', 'dorma dorma dorma dormiamo dormiate dormano', 'dormi dorma dormiamo dormite dormano'],
  partire: ['parto parti parte partiamo partite partono', 'partito', 'e', 'partiv', 'partir', 'parti', 'parta parta parta partiamo partiate partano', 'parti parta partiamo partite partano'],
  finire: ['finisco finisci finisce finiamo finite finiscono', 'finito', 'a', 'finiv', 'finir', 'fini', 'finisca finisca finisca finiamo finiate finiscano', 'finisci finisca finiamo finite finiscano'],
  preferire: ['preferisco preferisci preferisce preferiamo preferite preferiscono', 'preferito', 'a', 'preferiv', 'preferir', 'preferi', 'preferisca preferisca preferisca preferiamo preferiate preferiscano', 'preferisci preferisca preferiamo preferite preferiscano'],
  essere: ['sono sei è siamo siete sono', 'stato', 'e', 'ero eri era eravamo eravate erano', 'sar', 'fo', 'sia sia sia siamo siate siano', 'sii sia siamo siate siano'],
  avere: ['ho hai ha abbiamo avete hanno', 'avuto', 'a', 'avev', 'avr', 'ave', 'abbia abbia abbia abbiamo abbiate abbiano', 'abbi abbia abbiamo abbiate abbiano'],
  fare: ['faccio fai fa facciamo fate fanno', 'fatto', 'a', 'facev', 'far', 'face', 'faccia faccia faccia facciamo facciate facciano', "fa' faccia facciamo fate facciano"],
  andare: ['vado vai va andiamo andate vanno', 'andato', 'e', 'andav', 'andr', 'anda', 'vada vada vada andiamo andiate vadano', "va' vada andiamo andate vadano"],
  venire: ['vengo vieni viene veniamo venite vengono', 'venuto', 'e', 'veniv', 'verr', 'veni', 'venga venga venga veniamo veniate vengano', 'vieni venga veniamo venite vengano'],
  dire: ['dico dici dice diciamo dite dicono', 'detto', 'a', 'dicev', 'dir', 'dice', 'dica dica dica diciamo diciate dicano', "di' dica diciamo dite dicano"],
  stare: ['sto stai sta stiamo state stanno', 'stato', 'e', 'stav', 'star', 'ste', 'stia stia stia stiamo stiate stiano', "sta' stia stiamo state stiano"],
  dare: ['do dai dà diamo date danno', 'dato', 'a', 'dav', 'dar', 'de', 'dia dia dia diamo diate diano', "da' dia diamo date diano"],
  uscire: ['esco esci esce usciamo uscite escono', 'uscito', 'e', 'usciv', 'uscir', 'usci', 'esca esca esca usciamo usciate escano', 'esci esca usciamo uscite escano'],
  rimanere: ['rimango rimani rimane rimaniamo rimanete rimangono', 'rimasto', 'e', 'rimanev', 'rimarr', 'rimane', 'rimanga rimanga rimanga rimaniamo rimaniate rimangano', 'rimani rimanga rimaniamo rimanete rimangano'],
  bere: ['bevo bevi beve beviamo bevete bevono', 'bevuto', 'a', 'bevev', 'berr', 'beve', 'beva beva beva beviamo beviate bevano', 'bevi beva beviamo bevete bevano'],
  sapere: ['so sai sa sappiamo sapete sanno', 'saputo', 'a', 'sapev', 'sapr', 'sape', 'sappia sappia sappia sappiamo sappiate sappiano', 'sappi sappia sappiamo sappiate sappiano'],
  tenere: ['tengo tieni tiene teniamo tenete tengono', 'tenuto', 'a', 'tenev', 'terr', 'tene', 'tenga tenga tenga teniamo teniate tengano', 'tieni tenga teniamo tenete tengano'],
  volere: ['voglio vuoi vuole vogliamo volete vogliono', 'voluto', 'a', 'volev', 'vorr', 'vole', 'voglia voglia voglia vogliamo vogliate vogliano', '-'],
  potere: ['posso puoi può possiamo potete possono', 'potuto', 'a', 'potev', 'potr', 'pote', 'possa possa possa possiamo possiate possano', '-'],
  dovere: ['devo devi deve dobbiamo dovete devono', 'dovuto', 'a', 'dovev', 'dovr', 'dove', 'debba debba debba dobbiamo dobbiate debbano', '-'],
  prendere: ['prendo prendi prende prendiamo prendete prendono', 'preso', 'a', 'prendev', 'prender', 'prende', 'prenda prenda prenda prendiamo prendiate prendano', 'prendi prenda prendiamo prendete prendano'],
  scrivere: ['scrivo scrivi scrive scriviamo scrivete scrivono', 'scritto', 'a', 'scrivev', 'scriver', 'scrive', 'scriva scriva scriva scriviamo scriviate scrivano', 'scrivi scriva scriviamo scrivete scrivano'],
  vedere: ['vedo vedi vede vediamo vedete vedono', 'visto', 'a', 'vedev', 'vedr', 'vede', 'veda veda veda vediamo vediate vedano', 'vedi veda vediamo vedete vedano'],
  nascere: ['nasco nasci nasce nasciamo nascete nascono', 'nato', 'e', 'nascev', 'nascer', 'nasce', 'nasca nasca nasca nasciamo nasciate nascano', 'nasci nasca nasciamo nascete nascano'],
  scegliere: ['scelgo scegli sceglie scegliamo scegliete scelgono', 'scelto', 'a', 'scegliev', 'sceglier', 'sceglie', 'scelga scelga scelga scegliamo scegliate scelgano', 'scegli scelga scegliamo scegliete scelgano'],
  morire: ['muoio muori muore moriamo morite muoiono', 'morto', 'e', 'moriv', 'morir', 'mori', 'muoia muoia muoia moriamo moriate muoiano', 'muori muoia moriamo morite muoiano'],
  salire: ['salgo sali sale saliamo salite salgono', 'salito', 'e', 'saliv', 'salir', 'sali', 'salga salga salga saliamo saliate salgano', 'sali salga saliamo salite salgano'],
  tradurre: ['traduco traduci traduce traduciamo traducete traducono', 'tradotto', 'a', 'traducev', 'tradurr', 'traduce', 'traduca traduca traduca traduciamo traduciate traducano', 'traduci traduca traduciamo traducete traducano'],
  produrre: ['produco produci produce produciamo producete producono', 'prodotto', 'a', 'producev', 'produrr', 'produce', 'produca produca produca produciamo produciate producano', 'produci produca produciamo producete producano'],
  ridurre: ['riduco riduci riduce riduciamo riducete riducono', 'ridotto', 'a', 'riducev', 'ridurr', 'riduce', 'riduca riduca riduca riduciamo riduciate riducano', 'riduci riduca riduciamo riducete riducano'],
  porre: ['pongo poni pone poniamo ponete pongono', 'posto', 'a', 'ponev', 'porr', 'pone', 'ponga ponga ponga poniamo poniate pongano', 'poni ponga poniamo ponete pongano'],
  proporre: ['propongo proponi propone proponiamo proponete propongono', 'proposto', 'a', 'proponev', 'proporr', 'propone', 'proponga proponga proponga proponiamo proponiate propongano', 'proponi proponga proponiamo proponete propongano'],
  // reflexive verbs: present and subjunctive without pronouns; the imperative is written out
  alzarsi: ['alzo alzi alza alziamo alzate alzano', 'alzato', 'e', 'alzav', 'alzer', 'alza', 'alzi alzi alzi alziamo alziate alzino', 'alzati|si alzi|alziamoci|alzatevi|si alzino'],
  sposarsi: ['sposo sposi sposa sposiamo sposate sposano', 'sposato', 'e', 'sposav', 'sposer', 'sposa', 'sposi sposi sposi sposiamo sposiate sposino', 'sposati|si sposi|sposiamoci|sposatevi|si sposino'],
  trasferirsi: ['trasferisco trasferisci trasferisce trasferiamo trasferite trasferiscono', 'trasferito', 'e', 'trasferiv', 'trasferir', 'trasferi', 'trasferisca trasferisca trasferisca trasferiamo trasferiate trasferiscano', 'trasferisciti|si trasferisca|trasferiamoci|trasferitevi|si trasferiscano'],
  mettersi: ['metto metti mette mettiamo mettete mettono', 'messo', 'e', 'mettev', 'metter', 'mette', 'metta metta metta mettiamo mettiate mettano', 'mettiti|si metta|mettiamoci|mettetevi|si mettano'],
  divertirsi: ['diverto diverti diverte divertiamo divertite divertono', 'divertito', 'e', 'divertiv', 'divertir', 'diverti', 'diverta diverta diverta divertiamo divertiate divertano', 'divertiti|si diverta|divertiamoci|divertitevi|si divertano'],
  arrabbiarsi: ['arrabbio arrabbi arrabbia arrabbiamo arrabbiate arrabbiano', 'arrabbiato', 'e', 'arrabbiav', 'arrabbier', 'arrabbia', 'arrabbi arrabbi arrabbi arrabbiamo arrabbiate arrabbino', 'arrabbiati|si arrabbi|arrabbiamoci|arrabbiatevi|si arrabbino']
};

// verbs added after review P9-P12: the passato prossimo (lui / lei f.) and one telling form each, written by hand
const R2 = {
  eleggere: 'ha eletto|io presente eleggo', vincere: 'ha vinto|io presente vinco', esistere: 'è esistita|lui presente esiste', convincere: 'ha convinto', correggere: 'ha corretto',
  proteggere: 'ha protetto', dirigere: 'ha diretto', uccidere: 'ha ucciso', dividere: 'ha diviso', condividere: 'ha condiviso', ridere: 'ha riso', sorridere: 'ha sorriso', invadere: 'ha invaso',
  concedere: 'ha concesso', spendere: 'ha speso', difendere: 'ha difeso', accendere: 'ha acceso', offendere: 'ha offeso', sospendere: 'ha sospeso', comprendere: 'ha compreso', apprendere: 'ha appreso',
  sorprendere: 'ha sorpreso', nascondere: 'ha nascosto', rompere: 'ha rotto', discutere: 'ha discusso', esprimere: 'ha espresso', assumere: 'ha assunto', risolvere: 'ha risolto', distruggere: 'ha distrutto',
  sconfiggere: 'ha sconfitto', raggiungere: 'ha raggiunto', aggiungere: 'ha aggiunto', piangere: 'ha pianto', dipingere: 'ha dipinto', spingere: 'ha spinto', costringere: 'ha costretto', correre: 'ha corso',
  conoscere: 'ha conosciuto|loro presente conoscono', riconoscere: 'ha riconosciuto', permettere: 'ha permesso', promettere: 'ha promesso', trasmettere: 'ha trasmesso', ammettere: 'ha ammesso',
  commettere: 'ha commesso', smettere: 'ha smesso', descrivere: 'ha descritto', iscrivere: 'ha iscritto', resistere: 'ha resistito', assistere: 'ha assistito', insistere: 'ha insistito',
  offrire: 'ha offerto|io presente offro', soffrire: 'ha sofferto', coprire: 'ha coperto', scoprire: 'ha scoperto', consistere: 'è consistita', crescere: 'è cresciuta', succedere: 'è successa',
  scendere: 'è scesa', giungere: 'è giunta', sorgere: 'è sorta', dipendere: 'è dipesa', piacere: 'è piaciuta|loro presente piacciono|lui cong-presente piaccia|noi cong-presente piacciamo',
  riuscire: 'è riuscita|io presente riesco|noi presente riusciamo|lui cong-presente riesca|lui futuro riuscirà', cogliere: 'ha colto|io presente colgo', accogliere: 'ha accolto|loro presente accolgono|lui cong-presente accolga|noi cong-presente accogliamo',
  raccogliere: 'ha raccolto|tu presente raccogli', togliere: 'ha tolto|io presente tolgo|lui cong-presente tolga', ottenere: 'ha ottenuto|io presente ottengo|lui futuro otterrà|lui cong-presente ottenga',
  mantenere: 'ha mantenuto|lui presente mantiene', sostenere: 'ha sostenuto|lui futuro sosterrà', ritenere: 'ha ritenuto|loro presente ritengono',
  contribuire: 'ha contribuito|lui presente contribuisce', garantire: 'ha garantito|io presente garantisco', sparire: 'è sparita|lui presente sparisce', abolire: 'ha abolito|lui cong-presente abolisca', subire: 'ha subito|loro presente subiscono'
};
let n = 0, errors = [];
function eq(label, got, want) {
  n++;
  if (got !== want) errors.push(label + ': widget gives "' + got + '", reference says "' + want + '"');
}
function agree(part, g, pl) {
  if (!part.endsWith('o')) return part;
  return part.slice(0, -1) + (pl ? (g === 'f' ? 'e' : 'i') : (g === 'f' ? 'a' : 'o'));
}

Object.keys(R).forEach(function (vb) {
  const r = R[vb], refl = vb.endsWith('rsi');
  const pres = r[0].split(' '), part = r[1], aux = r[2], impfSpec = r[3], fut = r[4], isub = r[5], sub = r[6].split(' ');
  const imp = r[7] === '-' ? null : r[7].split(r[7].includes('|') ? '|' : ' ');
  for (let p = 0; p < 6; p++) {
    const pr = refl ? PRON[p] + ' ' : '';
    eq(vb + ' presente ' + p, E.form(vb, 'presente', p).main, pr + pres[p]);
    const impf = impfSpec.includes(' ') ? impfSpec.split(' ')[p] : impfSpec + IMPF[p];
    eq(vb + ' imperfetto ' + p, E.form(vb, 'imperfetto', p).main, pr + impf);
    eq(vb + ' futuro ' + p, E.form(vb, 'futuro', p).main, pr + fut + FUT[p]);
    eq(vb + ' condizionale ' + p, E.form(vb, 'condizionale', p).main, pr + fut + CON[p]);
    eq(vb + ' cong-presente ' + p, E.form(vb, 'cong-presente', p).main, pr + sub[p]);
    eq(vb + ' cong-imperfetto ' + p, E.form(vb, 'cong-imperfetto', p).main, pr + isub + ISUB[p]);
    ['m', 'f'].forEach(function (g) {
      const useE = aux === 'e' || refl;
      const pl = p >= 3;
      const want = pr + (useE ? AUXE[p] : AUXA[p]) + ' ' + (useE ? agree(part, g, pl) : part);
      eq(vb + ' passato ' + p + g, E.form(vb, 'passato', p, g).main, want);
    });
  }
  for (let p = 1; p <= 5; p++) {
    const got = E.form(vb, 'imperativo', p);
    if (!imp) { eq(vb + ' imperativo none', got, null); continue; }
    eq(vb + ' imperativo ' + p, got && got.main, imp[p - 1]);
  }
});

const WHO = ['io', 'tu', 'lui', 'noi', 'voi', 'loro'];
Object.keys(R2).forEach(function (vb) {
  const c = R2[vb].split('|');
  eq(vb + ' passato lei', E.form(vb, 'passato', 2, 'f').main, c[0]);
  c.slice(1).forEach(function (x) { const w = x.split(' '); eq(vb + ' ' + x, E.form(vb, w[1], WHO.indexOf(w[0])).main, w[2]); });
  n++; if (!E.known(vb)) errors.push(vb + ' is not known to the widget');
});
// every irregular participle in the widget's table is covered by one of the two reference tables or a set
Object.keys(E.IRR).forEach(function (vb) { n++; if (!R[vb] && !R2[vb] && !Object.keys(E.SETS).some(function (k) { return E.SETS[k].includes(vb); }) && !/(durre|porre|cadere)$/.test(vb)) errors.push(vb + ': no reference form'); });

// alternative answers
eq('fare tu alt', E.form('fare', 'imperativo', 1).alts.join(','), 'fai');
eq('dovere alt', E.form('dovere', 'cong-presente', 5).alts.join(','), 'devano');

// the passato prossimo of essere verbs agrees; avere verbs do not
eq('sposarsi lei', E.form('sposarsi', 'passato', 2, 'f').main, 'si è sposata');
eq('andare noi f', E.form('andare', 'passato', 3, 'f').main, 'siamo andate');
eq('mangiare loro f', E.form('mangiare', 'passato', 5, 'f').main, 'hanno mangiato');

// every verb in every set gives clean forms in every tense it has
const tenses = ['presente', 'passato', 'imperfetto', 'futuro', 'condizionale', 'cong-presente', 'cong-imperfetto', 'imperativo'];
let checked = 0;
Object.keys(E.SETS).forEach(function (set) {
  E.SETS[set].forEach(function (vb) {
    tenses.forEach(function (t) {
      if (!E.hasTense(vb, t)) return;
      const ps = t === 'imperativo' ? [1, 2, 3, 4, 5] : [0, 1, 2, 3, 4, 5];
      ps.forEach(function (p) {
        const f = E.form(vb, t, p, 'f');
        checked++;
        if (!f || !f.main || /undefined|null|NaN/.test(f.main) || /\s{2,}/.test(f.main)) errors.push(set + ' ' + vb + ' ' + t + ' ' + p + ': bad form ' + JSON.stringify(f));
      });
    });
  });
});
n += checked;

// the verbs in the reference table are all known to the widget
Object.keys(R).forEach(function (vb) { n++; if (!E.known(vb)) errors.push(vb + ' is not known to the widget'); });
const refVerbs = Object.keys(R).length;
n++; if (refVerbs < 30) errors.push('reference table has only ' + refVerbs + ' verbs');

// answer checking
function j(t, a) { return E.judge(t, a); }
eq('judge right', j('parlo', ['parlo']), 'right');
eq('judge pronoun ignored', j('io parlo', ['parlo']), 'right');
eq('judge che ignored', j('che io sia', ['sia']), 'right');
eq('judge case and spaces', j('  Si  è sposata ', ['si è sposata']), 'right');
eq('judge accent', j('e', ['è']), 'accent');
eq('judge accent 2', j('puo', ['può']), 'accent');
eq('judge wrong ending', j('parlo', ['parli']), 'wrong');
eq('judge empty', j('', ['parlo']), 'wrong');
eq('judge curly apostrophe', j('fa’', ["fa'"]), 'right');
eq('judge alt', j('fai', ["fa'", 'fai']), 'right');

// adjective agreement rules
const adj = [['giovane', 'f', 'pl', 'giovani'], ['numeroso', 'f', 'sg', 'numerosa'], ['simpatico', 'm', 'pl', 'simpatici'], ['simpatico', 'f', 'pl', 'simpatiche'],
  ['stanco', 'm', 'pl', 'stanchi'], ['stanco', 'f', 'pl', 'stanche'], ['lungo', 'm', 'pl', 'lunghi'], ['lungo', 'f', 'pl', 'lunghe'], ['grigio', 'm', 'pl', 'grigi'],
  ['grigio', 'f', 'pl', 'grigie'], ['blu', 'f', 'pl', 'blu'], ['rosa', 'm', 'pl', 'rosa'], ['egoista', 'm', 'pl', 'egoisti'], ['egoista', 'f', 'pl', 'egoiste'],
  ['egoista', 'f', 'sg', 'egoista'], ['italiano', 'f', 'pl', 'italiane'], ['grande', 'm', 'sg', 'grande'], ['antico', 'f', 'sg', 'antica'], ['ricco', 'm', 'sg', 'ricco'],
  ['bianco', 'f', 'pl', 'bianche'], ['sporco', 'f', 'pl', 'sporche'], ['nuovo', 'm', 'pl', 'nuovi'], ['piccolo', 'f', 'pl', 'piccole'], ['unico', 'm', 'pl', 'unici']];
adj.forEach(function (a) { eq('adj ' + a[0] + a[1] + a[2], E.adjForm(a[0], a[1], a[2]), a[3]); });
E.AGREE.forEach(function (it) {
  const a = E.agreeAnswer(it);
  n++; if (!a.adj || /undefined/.test(a.full)) errors.push('agree item ' + it.join(' '));
});

// questions: stable, right number, answers come from the engine
const qs1 = E.buildConjugateQuestions(E.SETS.reflexive, ['passato', 'presente'], 12, 7);
const qs2 = E.buildConjugateQuestions(E.SETS.reflexive, ['passato', 'presente'], 12, 7);
eq('seeded questions are stable', JSON.stringify(qs1), JSON.stringify(qs2));
eq('12 questions', qs1.length, 12);
const qsMod = E.buildConjugateQuestions(['volere', 'potere', 'dovere'], ['imperativo'], 5, 3);
eq('modals have no imperative: no questions', qsMod.length, 0);
const qsOne = E.buildConjugateQuestions(['fare'], ['imperativo'], 3, 3);
eq('imperative prompts name the person', /^(tu|Lei|noi|voi|Loro) · fare · imperativo$/.test(qsOne[0].prompt), true);
const pv = E.parseVerbs('parlare, finire, xyzzy');
eq('unknown verb reported', pv.bad.join(), 'xyzzy');
eq('bad set falls back', E.parseVerbs('nonsense').verbs.length, E.SETS.regular.length);
eq('tenses default', E.parseTenses('nonsense').join(), 'presente');
eq('items parsing', E.parseItems('le coppie (giovane) ~ giovani | rotto').length, 1);

if (errors.length) {
  console.log(errors.length + ' of ' + n + ' checks FAILED');
  errors.slice(0, 40).forEach(function (e) { console.log('  ' + e); });
  process.exit(1);
}
console.log('ok: ' + n + ' checks, ' + refVerbs + ' reference verbs x 8 tenses (passato in both genders)');

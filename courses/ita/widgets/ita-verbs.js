/* ita-verbs: conjugation and agreement drill. Attributes:
     data-title   heading (optional)
     data-tense   presente (default), passato, imperfetto, futuro, condizionale, cong-presente, cong-imperfetto,
                  imperativo; several may be given separated by commas (each question picks one)
     data-verbs   comma list of infinitives or a set name: regular (default), isc, irregular, reflexive, modal
     data-mode    conjugate (default) or agree (noun + adjective)
     data-items   agree mode: own items, separated by " | ", each  phrase with (adjective) ~ agreeing form
                  e.g. le coppie (giovane) ~ giovani
     data-count   questions per round (default 10, 1-50)
   The forms come from rules plus the table of irregular verbs below. data/ita-verbs-test.js checks every form
   against a hand-written reference table. The engine is exported for that test when `module` exists. */
(function () {
  'use strict';

  var PERSONS = ['io', 'tu', 'lui / lei', 'noi', 'voi', 'loro'];
  var PRON = ['mi', 'ti', 'si', 'ci', 'vi', 'si'];
  var AUX = { a: ['ho', 'hai', 'ha', 'abbiamo', 'avete', 'hanno'], e: ['sono', 'sei', 'è', 'siamo', 'siete', 'sono'] };
  var TENSE_NAMES = {
    presente: 'presente',
    passato: 'passato prossimo',
    imperfetto: 'imperfetto',
    futuro: 'futuro semplice',
    condizionale: 'condizionale presente',
    'cong-presente': 'congiuntivo presente',
    'cong-imperfetto': 'congiuntivo imperfetto',
    imperativo: 'imperativo'
  };
  var IMP_PERSONS = [null, 'tu', 'Lei', 'noi', 'voi', 'Loro'];

  // Irregular verbs. pres: all six present forms; part: past participle; aux 'e': takes essere;
  // impf: imperfect stem (endings o i a amo ate ano) or impfArr; fut: future/conditional stem;
  // sub: [singular and 3rd plural stem, noi/voi stem] (endings a, a, a, iamo, iate, ano); subAlt: alternative forms;
  // isub: imperfect subjunctive stem (endings ssi ssi sse ssimo ste ssero); imp: overrides {tu, voi} (first = main);
  // noimp: no imperative.
  var IRR = {
    essere: { pres: ['sono', 'sei', 'è', 'siamo', 'siete', 'sono'], impfArr: ['ero', 'eri', 'era', 'eravamo', 'eravate', 'erano'], part: 'stato', aux: 'e', fut: 'sar', sub: ['si', 's'], isub: 'fo', imp: { tu: ['sii'], voi: ['siate'] } },
    avere: { pres: ['ho', 'hai', 'ha', 'abbiamo', 'avete', 'hanno'], fut: 'avr', sub: ['abbi', 'abb'], imp: { tu: ['abbi'], voi: ['abbiate'] } },
    fare: { pres: ['faccio', 'fai', 'fa', 'facciamo', 'fate', 'fanno'], part: 'fatto', impf: 'facev', fut: 'far', sub: ['facci', 'facc'], isub: 'face', imp: { tu: ["fa'", 'fai'] } },
    andare: { pres: ['vado', 'vai', 'va', 'andiamo', 'andate', 'vanno'], aux: 'e', fut: 'andr', sub: ['vad', 'and'], imp: { tu: ["va'", 'vai'] } },
    venire: { pres: ['vengo', 'vieni', 'viene', 'veniamo', 'venite', 'vengono'], part: 'venuto', aux: 'e', fut: 'verr', sub: ['veng', 'ven'] },
    dire: { pres: ['dico', 'dici', 'dice', 'diciamo', 'dite', 'dicono'], part: 'detto', impf: 'dicev', fut: 'dir', sub: ['dic', 'dic'], isub: 'dice', imp: { tu: ["di'"] } },
    stare: { pres: ['sto', 'stai', 'sta', 'stiamo', 'state', 'stanno'], aux: 'e', fut: 'star', sub: ['sti', 'st'], isub: 'ste', imp: { tu: ["sta'", 'stai'] } },
    dare: { pres: ['do', 'dai', 'dà', 'diamo', 'date', 'danno'], fut: 'dar', sub: ['di', 'd'], isub: 'de', imp: { tu: ["da'", 'dai'] } },
    uscire: { pres: ['esco', 'esci', 'esce', 'usciamo', 'uscite', 'escono'], aux: 'e', sub: ['esc', 'usc'] },
    rimanere: { pres: ['rimango', 'rimani', 'rimane', 'rimaniamo', 'rimanete', 'rimangono'], part: 'rimasto', aux: 'e', fut: 'rimarr', sub: ['rimang', 'riman'] },
    bere: { pres: ['bevo', 'bevi', 'beve', 'beviamo', 'bevete', 'bevono'], part: 'bevuto', impf: 'bevev', fut: 'berr', sub: ['bev', 'bev'], isub: 'beve' },
    sapere: { pres: ['so', 'sai', 'sa', 'sappiamo', 'sapete', 'sanno'], fut: 'sapr', sub: ['sappi', 'sapp'], imp: { tu: ['sappi'], voi: ['sappiate'] } },
    tenere: { pres: ['tengo', 'tieni', 'tiene', 'teniamo', 'tenete', 'tengono'], fut: 'terr', sub: ['teng', 'ten'] },
    volere: { pres: ['voglio', 'vuoi', 'vuole', 'vogliamo', 'volete', 'vogliono'], fut: 'vorr', sub: ['vogli', 'vogl'], noimp: true },
    potere: { pres: ['posso', 'puoi', 'può', 'possiamo', 'potete', 'possono'], fut: 'potr', sub: ['poss', 'poss'], noimp: true },
    dovere: { pres: ['devo', 'devi', 'deve', 'dobbiamo', 'dovete', 'devono'], fut: 'dovr', sub: ['debb', 'dobb'], subAlt: ['deva', 'deva', 'deva', null, null, 'devano'], noimp: true },
    vedere: { part: 'visto', fut: 'vedr' },
    prendere: { part: 'preso' },
    mettere: { part: 'messo' },
    scrivere: { part: 'scritto' },
    leggere: { part: 'letto' },
    aprire: { part: 'aperto' },
    chiudere: { part: 'chiuso' },
    decidere: { part: 'deciso' },
    rispondere: { part: 'risposto' },
    chiedere: { part: 'chiesto' },
    perdere: { part: 'perso' },
    vivere: { part: 'vissuto', fut: 'vivr' },
    nascere: { part: 'nato', aux: 'e' },
    morire: { pres: ['muoio', 'muori', 'muore', 'moriamo', 'morite', 'muoiono'], part: 'morto', aux: 'e', sub: ['muoi', 'mor'] },
    scegliere: { pres: ['scelgo', 'scegli', 'sceglie', 'scegliamo', 'scegliete', 'scelgono'], part: 'scelto', sub: ['scelg', 'scegl'] },
    salire: { pres: ['salgo', 'sali', 'sale', 'saliamo', 'salite', 'salgono'], aux: 'e', sub: ['salg', 'sal'] }
  };
  // -durre verbs (tradurre: traduco, tradotto, traducevo, tradurrò) and -porre verbs (porre: pongo, posto, ponevo, porrò)
  ['tradurre', 'produrre', 'ridurre', 'condurre', 'introdurre'].forEach(function (inf) {
    var r = inf.slice(0, -4);
    IRR[inf] = { pres: ['uco', 'uci', 'uce', 'uciamo', 'ucete', 'ucono'].map(function (e) { return r + e; }), part: r + 'otto', impf: r + 'ucev', fut: r + 'urr', sub: [r + 'uc', r + 'uc'], isub: r + 'uce' };
  });
  ['porre', 'proporre', 'comporre', 'imporre', 'supporre'].forEach(function (inf) {
    var r = inf.slice(0, -5);
    IRR[inf] = { pres: ['pongo', 'poni', 'pone', 'poniamo', 'ponete', 'pongono'].map(function (e) { return r + e; }), part: r + 'posto', impf: r + 'ponev', fut: r + 'porr', sub: [r + 'pong', r + 'pon'], isub: r + 'pone' };
  });
  // verbs whose only irregular form is the past participle (the second list takes essere)
  var PART_A = { eleggere: 'eletto', vincere: 'vinto', convincere: 'convinto', correggere: 'corretto', proteggere: 'protetto', dirigere: 'diretto', uccidere: 'ucciso', dividere: 'diviso', condividere: 'condiviso', ridere: 'riso', sorridere: 'sorriso', invadere: 'invaso', concedere: 'concesso', spendere: 'speso', difendere: 'difeso', accendere: 'acceso', offendere: 'offeso', sospendere: 'sospeso', comprendere: 'compreso', apprendere: 'appreso', sorprendere: 'sorpreso', nascondere: 'nascosto', rompere: 'rotto', discutere: 'discusso', esprimere: 'espresso', assumere: 'assunto', risolvere: 'risolto', distruggere: 'distrutto', sconfiggere: 'sconfitto', raggiungere: 'raggiunto', aggiungere: 'aggiunto', piangere: 'pianto', dipingere: 'dipinto', spingere: 'spinto', costringere: 'costretto', correre: 'corso', conoscere: 'conosciuto', riconoscere: 'riconosciuto', permettere: 'permesso', promettere: 'promesso', trasmettere: 'trasmesso', ammettere: 'ammesso', commettere: 'commesso', smettere: 'smesso', descrivere: 'descritto', iscrivere: 'iscritto', resistere: 'resistito', assistere: 'assistito', insistere: 'insistito', offrire: 'offerto', soffrire: 'sofferto', coprire: 'coperto', scoprire: 'scoperto' };
  var PART_E = { esistere: 'esistito', consistere: 'consistito', crescere: 'cresciuto', succedere: 'successo', scendere: 'sceso', giungere: 'giunto', sorgere: 'sorto', dipendere: 'dipeso' };
  Object.keys(PART_A).forEach(function (inf) { IRR[inf] = { part: PART_A[inf] }; });
  Object.keys(PART_E).forEach(function (inf) { IRR[inf] = { part: PART_E[inf], aux: 'e' }; });
  IRR.piacere = { pres: ['piaccio', 'piaci', 'piace', 'piacciamo', 'piacete', 'piacciono'], part: 'piaciuto', aux: 'e', sub: ['piacci', 'piacc'] };
  IRR.riuscire = { pres: ['riesco', 'riesci', 'riesce', 'riusciamo', 'riuscite', 'riescono'], aux: 'e', sub: ['riesc', 'riusc'] };
  // -cogliere and togliere (accolgo, accolto); compounds of tenere (ottengo, otterrò)
  ['cogliere', 'accogliere', 'raccogliere', 'togliere'].forEach(function (inf) {
    var r = inf.slice(0, -7);
    IRR[inf] = { pres: ['olgo', 'ogli', 'oglie', 'ogliamo', 'ogliete', 'olgono'].map(function (e) { return r + e; }), part: r + 'olto', sub: [r + 'olg', r + 'ogl'] };
  });
  ['ottenere', 'mantenere', 'sostenere', 'ritenere'].forEach(function (inf) {
    var r = inf.slice(0, -6);
    IRR[inf] = { pres: ['tengo', 'tieni', 'tiene', 'teniamo', 'tenete', 'tengono'].map(function (e) { return r + e; }), fut: r + 'terr', sub: [r + 'teng', r + 'ten'] };
  });
  // regular verbs that take essere in the passato prossimo
  var ESS_REG = ['arrivare', 'partire', 'entrare', 'tornare', 'restare', 'diventare', 'cadere', 'sparire'];
  var ISC = ['finire', 'capire', 'preferire', 'pulire', 'costruire', 'spedire', 'restituire', 'unire', 'guarire', 'obbedire', 'trasferire', 'contribuire', 'garantire', 'sostituire', 'istituire', 'distribuire', 'abolire', 'proibire', 'colpire', 'punire', 'tradire', 'favorire', 'impedire', 'stabilire', 'fornire', 'subire', 'gestire', 'sparire'];
  IRR.cadere = { fut: 'cadr', part: 'caduto', aux: 'e' };

  var SETS = {
    regular: ['parlare', 'mangiare', 'cercare', 'pagare', 'studiare', 'cominciare', 'lavorare', 'abitare', 'ascoltare', 'comprare', 'lasciare', 'viaggiare', 'credere', 'vendere', 'ricevere', 'ripetere', 'dormire', 'sentire', 'partire', 'seguire', 'arrivare', 'tornare'],
    isc: ['finire', 'capire', 'preferire', 'pulire', 'costruire', 'spedire', 'restituire', 'unire', 'guarire', 'obbedire'],
    irregular: ['essere', 'avere', 'fare', 'andare', 'venire', 'dire', 'stare', 'dare', 'uscire', 'rimanere', 'bere', 'sapere', 'tenere', 'volere', 'potere', 'dovere', 'vedere', 'prendere', 'mettere', 'scrivere', 'leggere', 'aprire', 'chiudere', 'nascere', 'morire', 'scegliere', 'salire', 'vivere', 'decidere', 'rispondere', 'chiedere', 'perdere', 'tradurre', 'porre'],
    reflexive: ['alzarsi', 'svegliarsi', 'lavarsi', 'vestirsi', 'sposarsi', 'trasferirsi', 'divertirsi', 'sentirsi', 'chiamarsi', 'fermarsi', 'mettersi', 'addormentarsi', 'laurearsi', 'incontrarsi', 'innamorarsi', 'riposarsi', 'prepararsi', 'arrabbiarsi'],
    modal: ['volere', 'potere', 'dovere', 'sapere']
  };

  function has(list, x) { return list.indexOf(x) >= 0; }

  // ---------- engine ----------
  function known(inf) {
    inf = String(inf || '').toLowerCase().trim();
    for (var k in SETS) if (has(SETS[k], inf)) return true;
    return !!IRR[inf] || has(ESS_REG, inf) || has(ISC, inf);
  }

  function info(inf) {
    inf = String(inf).toLowerCase().trim();
    var refl = /rsi$/.test(inf);
    var base = refl ? inf.slice(0, -2) + 'e' : inf;
    var cls = base.slice(-3);
    var irr = IRR[base] || null;
    var v = { inf: inf, base: base, refl: refl, cls: cls, stem: base.slice(0, -3), irr: irr, isc: has(ISC, base) };
    v.ess = refl || !!(irr && irr.aux === 'e') || has(ESS_REG, base);
    return v;
  }

  // join a stem and an ending, with the spelling rules of regular -are verbs
  function join(v, s, e) {
    if (v.cls === 'are' && !(v.irr && v.irr.pres)) {
      if (/[cg]$/.test(s) && /^[ei]/.test(e)) return s + 'h' + e;
      if (/i$/.test(s) && /^i/.test(e)) return s.slice(0, -1) + e;
    }
    return s + e;
  }

  function fromEnds(v, s, ends) { return ends.map(function (e) { return join(v, s, e); }); }

  function presArr(v) {
    if (v.irr && v.irr.pres) return v.irr.pres.slice();
    var E = v.cls === 'are' ? ['o', 'i', 'a', 'iamo', 'ate', 'ano']
      : v.cls === 'ere' ? ['o', 'i', 'e', 'iamo', 'ete', 'ono']
      : v.isc ? ['isco', 'isci', 'isce', 'iamo', 'ite', 'iscono']
      : ['o', 'i', 'e', 'iamo', 'ite', 'ono'];
    return fromEnds(v, v.stem, E);
  }

  function impfArr(v) {
    if (v.irr && v.irr.impfArr) return v.irr.impfArr.slice();
    if (v.irr && v.irr.impf) return ['o', 'i', 'a', 'amo', 'ate', 'ano'].map(function (e) { return v.irr.impf + e; });
    var th = { are: 'av', ere: 'ev', ire: 'iv' }[v.cls];
    return fromEnds(v, v.stem, ['o', 'i', 'a', 'amo', 'ate', 'ano'].map(function (e) { return th + e; }));
  }

  function futStem(v) {
    if (v.irr && v.irr.fut) return v.irr.fut;
    var s = v.stem;
    if (v.cls === 'are') {
      if (/[cg]$/.test(s)) return s + 'her';
      if (/(ci|gi|sci)$/.test(s)) return s.slice(0, -1) + 'er';
      return s + 'er';
    }
    return s + (v.cls === 'ere' ? 'er' : 'ir');
  }

  function subArr(v) {
    if (v.irr && v.irr.sub) {
      var s = v.irr.sub[0], n = v.irr.sub[1];
      return [s + 'a', s + 'a', s + 'a', n + 'iamo', n + 'iate', s + 'ano'];
    }
    var E = v.cls === 'are' ? ['i', 'i', 'i', 'iamo', 'iate', 'ino']
      : v.isc ? ['isca', 'isca', 'isca', 'iamo', 'iate', 'iscano']
      : ['a', 'a', 'a', 'iamo', 'iate', 'ano'];
    return fromEnds(v, v.stem, E);
  }

  function isubArr(v) {
    var s = (v.irr && v.irr.isub) ? v.irr.isub : join(v, v.stem, { are: 'a', ere: 'e', ire: 'i' }[v.cls]);
    return ['ssi', 'ssi', 'sse', 'ssimo', 'ste', 'ssero'].map(function (e) { return s + e; });
  }

  function participle(v) {
    if (v.irr && v.irr.part) return v.irr.part;
    return join(v, v.stem, { are: 'ato', ere: 'uto', ire: 'ito' }[v.cls]);
  }

  function agreeEnding(part, g, plural) {
    if (!/o$/.test(part)) return part;
    var st = part.slice(0, -1);
    return st + (plural ? (g === 'f' ? 'e' : 'i') : (g === 'f' ? 'a' : 'o'));
  }

  function impArr(v) {
    var out = [null, null, null, null, null, null];
    if (v.irr && v.irr.noimp) return out;
    var pres = presArr(v), sub = subArr(v), ov = (v.irr && v.irr.imp) || {};
    var tu = ov.tu ? ov.tu[0] : (v.cls === 'are' ? pres[2] : pres[1]);
    var voi = ov.voi ? ov.voi[0] : pres[4];
    out[1] = tu; out[2] = sub[2]; out[3] = pres[3]; out[4] = voi; out[5] = sub[5];
    return out;
  }

  // form(inf, tense, p, g): p 0-5 (io tu lui/lei noi voi loro; for imperativo 1-5 tu Lei noi voi Loro),
  // g 'm' or 'f' (only the participle of essere verbs). Returns {main, alts[]} or null.
  function form(inf, tense, p, g) {
    var v = info(inf), alts = [], main;
    g = g === 'f' ? 'f' : 'm';
    var pro = v.refl ? PRON[p] + ' ' : '';
    switch (tense) {
      case 'presente': main = pro + presArr(v)[p]; break;
      case 'imperfetto': main = pro + impfArr(v)[p]; break;
      case 'futuro': main = pro + join(v, futStem(v), ['ò', 'ai', 'à', 'emo', 'ete', 'anno'][p]); break;
      case 'condizionale': main = pro + join(v, futStem(v), ['ei', 'esti', 'ebbe', 'emmo', 'este', 'ebbero'][p]); break;
      case 'cong-presente':
        main = pro + subArr(v)[p];
        if (v.irr && v.irr.subAlt && v.irr.subAlt[p]) alts.push(v.irr.subAlt[p]);
        break;
      case 'cong-imperfetto': main = pro + isubArr(v)[p]; break;
      case 'passato': {
        var aux = AUX[v.ess ? 'e' : 'a'][p];
        var part = participle(v);
        if (v.ess) part = agreeEnding(part, g, p >= 3);
        main = pro + aux + ' ' + part;
        break;
      }
      case 'imperativo': {
        var arr = impArr(v);
        if (!arr[p]) return null;
        var f = arr[p];
        if (v.refl) {
          if (p === 1) f = f + 'ti';
          else if (p === 3) f = f + 'ci';
          else if (p === 4) f = f + 'vi';
          else f = 'si ' + f;
        }
        main = f;
        if (v.irr && v.irr.imp && v.irr.imp.tu && p === 1) alts = v.irr.imp.tu.slice(1);
        break;
      }
      default: return null;
    }
    return { main: main, alts: alts };
  }

  function hasTense(inf, tense) {
    if (tense !== 'imperativo') return true;
    return !!form(inf, 'imperativo', 1, 'm');
  }

  // ---------- adjective agreement ----------
  var CHI = ['antico', 'bianco', 'stanco', 'ricco', 'fresco', 'sporco', 'tedesco', 'poco', 'secco', 'greco'];
  var INVARIABLE = ['blu', 'rosa', 'viola', 'beige'];
  function adjForm(adj, g, n) {
    var plural = n === 'pl';
    if (has(INVARIABLE, adj)) return adj;
    if (/e$/.test(adj)) return adj.slice(0, -1) + (plural ? 'i' : 'e');
    if (/a$/.test(adj)) return adj.slice(0, -1) + (plural ? (g === 'f' ? 'e' : 'i') : 'a');
    if (/o$/.test(adj)) {
      var st = adj.slice(0, -1);
      if (!plural) return st + (g === 'f' ? 'a' : 'o');
      if (/co$/.test(adj)) return (adj.slice(0, -2) + (g === 'f' ? 'che' : (has(CHI, adj) ? 'chi' : 'ci')));
      if (/go$/.test(adj)) return adj.slice(0, -2) + (g === 'f' ? 'ghe' : 'ghi');
      if (/io$/.test(adj)) return st.slice(0, -1) + (g === 'f' ? 'ie' : 'i');
      return st + (g === 'f' ? 'e' : 'i');
    }
    return adj;
  }
  // [text before, adjective, text after, gender, number]
  var AGREE = [
    ['le coppie', 'giovane', '', 'f', 'pl'], ['una famiglia', 'numeroso', '', 'f', 'sg'], ['i nonni', 'simpatico', '', 'm', 'pl'],
    ['le amiche', 'italiano', '', 'f', 'pl'], ['gli zii', 'generoso', '', 'm', 'pl'], ['un ragazzo', 'alto', '', 'm', 'sg'],
    ['le mani', 'sporco', '', 'f', 'pl'], ['i problemi', 'grande', '', 'm', 'pl'], ['la città', 'antico', '', 'f', 'sg'],
    ['le strade', 'lungo', '', 'f', 'pl'], ['i capelli', 'lungo', '', 'm', 'pl'], ['gli amici', 'stanco', '', 'm', 'pl'],
    ['le studentesse', 'stanco', '', 'f', 'pl'], ['un uomo', 'ricco', '', 'm', 'sg'], ['le camicie', 'bianco', '', 'f', 'pl'],
    ['le gonne', 'blu', '', 'f', 'pl'], ['i pantaloni', 'rosa', '', 'm', 'pl'], ['le camicie', 'grigio', '', 'f', 'pl'],
    ['i giornalisti', 'egoista', '', 'm', 'pl'], ['le pianiste', 'famoso', '', 'f', 'pl'], ['la madre', 'preoccupato', '', 'f', 'sg'],
    ['i genitori', 'preoccupato', '', 'm', 'pl'], ['le sorelle', 'maggiore', '', 'f', 'pl'], ['il fratello', 'minore', '', 'm', 'sg'],
    ['le feste', 'tradizionale', '', 'f', 'pl'], ['i figli', 'unico', '', 'm', 'pl'], ['le mamme', 'moderno', '', 'f', 'pl'],
    ['una', 'grande', 'famiglia', 'f', 'sg'], ['due', 'nuovo', 'amici', 'm', 'pl'], ['le', 'piccolo', 'sorelle', 'f', 'pl'],
    ['una', 'vecchio', 'casa', 'f', 'sg'], ['i', 'giovane', 'insegnanti', 'm', 'pl'], ['tre', 'bravo', 'studentesse', 'f', 'pl'],
    ['gli', 'altro', 'genitori', 'm', 'pl'], ['le', 'prossimo', 'vacanze', 'f', 'pl']
  ];
  function agreeAnswer(item) {
    var a = adjForm(item[1], item[3], item[4]);
    return { adj: a, full: [item[0], a, item[2]].filter(Boolean).join(' ') };
  }

  // ---------- answer checking ----------
  function norm(s) {
    return String(s || '').toLowerCase().replace(/[’‘`´]/g, "'").replace(/\s+/g, ' ').trim();
  }
  function stripAccents(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  var LEAD = ['che', 'io', 'tu', 'lui', 'lei', 'noi', 'voi', 'loro', 'egli', 'ella', 'essi', 'esse'];
  function stripLead(s) {
    var w = s.split(' ');
    while (w.length > 1 && has(LEAD, w[0])) w.shift();
    return w.join(' ');
  }
  // user text against a list of accepted answers -> 'right' | 'accent' | 'wrong'
  function judge(text, accepted) {
    var t = stripLead(norm(text));
    if (!t) return 'wrong';
    var acc = accepted.map(function (a) { return norm(a); });
    if (has(acc, t)) return 'right';
    var ts = stripAccents(t);
    for (var i = 0; i < acc.length; i++) if (stripAccents(acc[i]) === ts) return 'accent';
    return 'wrong';
  }

  // ---------- question building ----------
  function parseTenses(s) {
    var out = [];
    String(s || '').split(',').forEach(function (x) {
      x = x.trim().toLowerCase();
      if (TENSE_NAMES[x] && !has(out, x)) out.push(x);
    });
    return out.length ? out : ['presente'];
  }
  function parseVerbs(s) {
    var raw = String(s || '').trim().toLowerCase();
    var bad = [];
    if (!raw) return { verbs: SETS.regular.slice(), bad: bad };
    if (SETS[raw]) return { verbs: SETS[raw].slice(), bad: bad };
    var verbs = [];
    raw.split(',').forEach(function (x) {
      x = x.trim();
      if (!x) return;
      if (SETS[x]) { SETS[x].forEach(function (y) { if (!has(verbs, y)) verbs.push(y); }); return; }
      if (known(x)) { if (!has(verbs, x)) verbs.push(x); } else bad.push(x);
    });
    return { verbs: verbs.length ? verbs : SETS.regular.slice(), bad: bad };
  }

  function makeRng(seed) {
    if (typeof W !== 'undefined' && W.rng) return W.rng(seed);
    var s = seed >>> 0 || 1;
    return function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  }

  function buildConjugateQuestions(verbs, tenses, count, seed) {
    var r = makeRng(seed), pool = [];
    verbs.forEach(function (vb) {
      tenses.forEach(function (t) {
        if (!hasTense(vb, t)) return;
        var ps = t === 'imperativo' ? [1, 2, 3, 4, 5] : [0, 1, 2, 3, 4, 5];
        var ess = info(vb).ess && t === 'passato';
        ps.forEach(function (p) {
          if (ess) {
            var gs = p === 2 ? ['m', 'f'] : ['m', 'f'];
            gs.forEach(function (g) { pool.push({ verb: vb, tense: t, p: p, g: g, ess: true }); });
          } else pool.push({ verb: vb, tense: t, p: p, g: 'm', ess: false });
        });
      });
    });
    for (var i = pool.length - 1; i > 0; i--) {
      var j = Math.floor(r() * (i + 1));
      var tmp = pool[i]; pool[i] = pool[j]; pool[j] = tmp;
    }
    var qs = [];
    for (var k = 0; k < count && pool.length; k++) qs.push(pool[k % pool.length]);
    return qs.map(function (q) {
      var f = form(q.verb, q.tense, q.p, q.g);
      var label;
      if (q.tense === 'imperativo') label = IMP_PERSONS[q.p];
      else if (q.ess && q.p === 2) label = q.g === 'f' ? 'lei' : 'lui';
      else if (q.ess) label = PERSONS[q.p] + (q.g === 'f' ? ' (f.)' : ' (m.)');
      else label = PERSONS[q.p];
      var other = null;
      if (q.ess) { var o = form(q.verb, q.tense, q.p, q.g === 'f' ? 'm' : 'f'); other = o && o.main !== f.main ? o.main : null; }
      return { prompt: label + ' · ' + q.verb + ' · ' + TENSE_NAMES[q.tense], accepted: [f.main].concat(f.alts), shown: f.main, other: other, gender: q.g };
    });
  }

  function buildAgreeQuestions(items, count, seed) {
    var r = makeRng(seed), pool = items.slice();
    for (var i = pool.length - 1; i > 0; i--) {
      var j = Math.floor(r() * (i + 1));
      var tmp = pool[i]; pool[i] = pool[j]; pool[j] = tmp;
    }
    var qs = [];
    for (var k = 0; k < count && pool.length; k++) qs.push(pool[k % pool.length]);
    return qs;
  }

  function parseItems(s) {
    var out = [];
    String(s || '').split('|').forEach(function (c) {
      var f = c.split('~');
      if (f.length < 2) return;
      var phrase = f[0].trim(), ans = f[1].trim();
      var m = phrase.match(/^(.*?)\(([^)]+)\)(.*)$/);
      if (!m || !ans) return;
      var before = m[1].trim(), after = m[3].trim();
      out.push({ prompt: phrase, accepted: [[before, ans, after].filter(Boolean).join(' '), ans], shown: [before, ans, after].filter(Boolean).join(' ') });
    });
    return out;
  }
  function defaultItems() {
    return AGREE.map(function (it) {
      var a = agreeAnswer(it);
      return { prompt: [it[0], '(' + it[1] + ')', it[2]].filter(Boolean).join(' ') + (it[2] ? '' : ''), accepted: [a.full, a.adj], shown: a.full };
    });
  }

  var ENGINE = { form: form, info: info, known: known, adjForm: adjForm, judge: judge, SETS: SETS, IRR: IRR, AGREE: AGREE, agreeAnswer: agreeAnswer, buildConjugateQuestions: buildConjugateQuestions, hasTense: hasTense, parseVerbs: parseVerbs, parseTenses: parseTenses, parseItems: parseItems, defaultItems: defaultItems };
  if (typeof module !== 'undefined' && module.exports) module.exports = ENGINE;
  if (typeof W === 'undefined' || !W.register) return;

  // ---------- the widget ----------
  W.register('ita-verbs', function (el, opts) {
    var mode = opts.mode === 'agree' ? 'agree' : 'conjugate';
    var count = parseInt(opts.count, 10);
    if (!(count >= 1)) count = 10;
    if (count > 50) count = 50;
    var notes = [];
    var tenses = parseTenses(opts.tense);
    var pv = parseVerbs(opts.verbs);
    if (opts.tense && String(opts.tense).split(',').some(function (x) { return !TENSE_NAMES[x.trim().toLowerCase()]; })) notes.push('Some tenses in data-tense are not known and were ignored.');
    if (pv.bad.length) notes.push('Not in this widget\'s verb list, skipped: ' + pv.bad.join(', ') + '.');
    var items = null;
    if (mode === 'agree') {
      items = opts.items ? parseItems(opts.items) : [];
      if (opts.items && !items.length) notes.push('data-items was empty or badly formed (use: le coppie (giovane) ~ giovani); the built-in list is used.');
      if (!items.length) items = defaultItems();
    }
    var title = opts.title || (mode === 'agree' ? 'Agreement drill: make the adjective agree' : 'Conjugation drill');
    var sub = mode === 'agree' ? 'Type the adjective with the right ending (or the whole phrase)' : 'Type the form, press Enter to check';
    var frame = W.frame(el, title, sub);
    var body = frame.body;

    var round = 0, qs = [], idx = 0, state = 'ask', score = 0, wrongSeen = false, answered = 0;
    var scoreStat = W.stat('Score', true);
    var progress = W.h('span', { class: 'w-lab', 'aria-hidden': 'true' });
    var prompt = W.h('div', { style: { fontSize: '1.15em', fontWeight: '600', margin: '8px 0 4px', overflowWrap: 'anywhere' } });
    var inId = W.uid('ivi');
    var input = W.h('input', { type: 'text', id: inId, autocomplete: 'off', autocapitalize: 'none', spellcheck: 'false', lang: 'it', style: { width: '100%', maxWidth: '22em', boxSizing: 'border-box' } });
    var inLab = W.h('label', { class: 'w-lab', for: inId, text: mode === 'agree' ? 'Your answer' : 'Your answer (Italian)' });
    var feedback = W.h('div', { 'aria-live': 'polite', style: { minHeight: '1.6em', margin: '6px 0' } });
    var btnCheck = W.h('button', { class: 'btn', type: 'button', text: 'Check' });
    var btnShow = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Show answer' });
    var btnNext = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Next' });
    var btnAgain = W.h('button', { class: 'btn', type: 'button', text: 'New round' });
    btnAgain.hidden = true;

    body.appendChild(W.h('div', { class: 'w-row' }, progress, scoreStat.el));
    body.appendChild(prompt);
    body.appendChild(inLab);
    body.appendChild(input);
    body.appendChild(W.h('div', { class: 'w-row', style: { marginTop: '8px' } }, btnCheck, btnShow, btnNext, btnAgain));
    body.appendChild(feedback);
    var tip = mode === 'agree'
      ? 'Find the noun first: its gender and number decide every ending. A wrong ending scores nothing in the exam.'
      : 'Accents count: a missing or wrong accent shows "almost" and does not score, because verb forms are marked exactly.' + (has(tenses, 'passato') ? ' With essere the prompt gives the gender for the participle.' : '') + ' A che or a pronoun in front of your answer is ignored.';
    body.appendChild(W.h('div', { class: 'w-note', text: tip }));
    notes.forEach(function (n) { body.appendChild(W.h('div', { class: 'w-err', text: n })); });

    function say(kind, text) {
      feedback.textContent = '';
      var sym = { ok: '✓ ', no: '✗ ', almost: '~ ', info: '' }[kind] || '';
      var s = W.h('span', { style: kind === 'ok' ? { color: 'var(--ok)', fontWeight: '600' } : kind === 'no' ? { color: 'var(--red)', fontWeight: '600' } : { fontWeight: '600' } });
      s.textContent = sym + text;
      feedback.appendChild(s);
    }
    function showScore() { scoreStat.set(score + ' / ' + qs.length); }

    function start() {
      round++;
      if (mode === 'agree') qs = buildAgreeQuestions(items, count, 11 * round);
      else qs = buildConjugateQuestions(pv.verbs, tenses, count, 7 * round);
      idx = 0; score = 0; answered = 0;
      btnAgain.hidden = true;
      if (!qs.length) { prompt.textContent = 'No questions: check data-verbs and data-tense.'; return; }
      ask();
    }
    function ask() {
      state = 'ask'; wrongSeen = false;
      var q = qs[idx];
      prompt.textContent = q.prompt;
      progress.textContent = 'Question ' + (idx + 1) + ' of ' + qs.length;
      input.value = ''; input.disabled = false;
      btnCheck.disabled = false; btnShow.disabled = false;
      btnNext.textContent = idx === qs.length - 1 ? 'Finish' : 'Next';
      feedback.textContent = '';
      showScore();
      input.focus();
    }
    function check() {
      if (!qs.length) return;
      var q = qs[idx];
      if (state === 'done') { next(); return; }
      var res = judge(input.value, q.accepted);
      if (res === 'right') {
        if (!wrongSeen) { score++; answered++; }
        state = 'done';
        say('ok', 'Right: ' + q.shown + (wrongSeen ? ' (not counted: you had a wrong try)' : ''));
        showScore();
        btnCheck.textContent = idx === qs.length - 1 ? 'Finish' : 'Next question';
      } else if (res === 'accent') {
        say('almost', 'Almost: check the accent. The letters are right, but this exact spelling is what is marked.');
      } else {
        wrongSeen = true;
        var t = stripLead(norm(input.value));
        if (q.other && t && norm(q.other) === t) say('no', 'Right verb, but check the participle ending: the subject is ' + (q.gender === 'f' ? 'feminine' : 'masculine') + '.');
        else say('no', 'Not quite. Try again, or press Show answer.');
      }
    }
    function reveal() {
      if (!qs.length || state === 'done') return;
      state = 'done';
      say('info', 'Answer: ' + qs[idx].shown + ' (not counted)');
      btnCheck.textContent = idx === qs.length - 1 ? 'Finish' : 'Next question';
      input.focus();
    }
    function next() {
      btnCheck.textContent = 'Check';
      if (idx >= qs.length - 1) { finish(); return; }
      idx++; ask();
    }
    function finish() {
      state = 'end';
      prompt.textContent = 'Round finished: ' + score + ' out of ' + qs.length + '.';
      progress.textContent = '';
      input.value = ''; input.disabled = true;
      btnCheck.disabled = true; btnShow.disabled = true;
      btnAgain.hidden = false;
      feedback.textContent = '';
      showScore();
      say('info', score === qs.length ? 'Full marks. Try a harder verb set or tense.' : 'Questions answered right at the first try count. Press New round for a different order.');
      btnAgain.focus();
    }
    btnCheck.onclick = function () { if (state === 'end') return; if (state === 'done') next(); else check(); input.focus(); };
    btnShow.onclick = reveal;
    btnNext.onclick = function () { if (state === 'end') return; state = 'done'; next(); };
    btnAgain.onclick = function () { btnCheck.textContent = 'Check'; start(); };
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); if (state === 'done') next(); else if (state === 'ask') check(); }
    });
    start();
  });
})();

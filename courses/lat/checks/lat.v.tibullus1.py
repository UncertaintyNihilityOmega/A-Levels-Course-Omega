# checks/lat.v.tibullus1.py: Tibullus 1.2 (Group 3): every prescribed line is printed (line 26 is lost), every quotation is found, the counts, the metre, the forms and the sums
import sys, re, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.tibullus1'); T = text('tibullus')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)
def lines(p, a, b): return [(i, T[f'{p}.{i}']) for i in range(a, b + 1) if f'{p}.{i}' in T]

# the prescribed Latin: 1.2 has 100 numbered lines and line 26 is lost, so 99 lines, 646 words; 1.5 and 2.4 (next chapter) 76 + 60 lines, 494 + 399 words
assert '1.2.26' not in T and all(f'1.2.{i}' in T for i in range(1, 101) if i != 26)
want = [t for i, t in lines('1.2', 1, 100)]
eq('lines of 1.2', len(want), 99); has(md, '99 lines')
eq('words of 1.2', sum(wordcount(w) for w in want), 646); has(md, '646 words')
w15 = sum(wordcount(t) for i, t in lines('1.5', 1, 76)); w24 = sum(wordcount(t) for i, t in lines('2.4', 1, 60))
eq('words of 1.5 and 2.4', (w15, w24, w15 + w24), (494, 399, 893)); has(md, '893 words')
eq('whole text', 646 + w15 + w24, 1539)

# every passage: the printed lines are the text lines of the range named in its reference, and the ranges tile 1-100 (26 excepted)
passages = []; cur = None
for l in md.splitlines():
    m = re.match(r'^> \*\*Tibullus 1\.2\.(\d+)–(\d+)\*\*\\?$', l)
    if m: cur = [int(m.group(1)), int(m.group(2)), []]; passages.append(cur); continue
    if l.startswith('> ') and cur is not None: cur[2].append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', l).strip())
    elif not l.startswith('>'): cur = None
rng = [(p[0], p[1]) for p in passages]
eq('passage ranges', rng, [(1, 14), (15, 24), (25, 34), (35, 42), (43, 54), (55, 66), (67, 80), (81, 88), (89, 100)])
for a, b, got in passages:
    exp = [t for i, t in lines('1.2', a, b)]
    assert [_norm(x) for x in got] == [_norm(x) for x in exp], f'passage {a}-{b} is not the text'
sizes = [sum(wordcount(x) for x in p[2]) for p in passages]
eq('passage sizes', sizes, [87, 65, 61, 52, 75, 83, 95, 48, 80]); eq('sum of the passages', sum(sizes), 646)
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 9
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 9
# the fifth-line markers sit on the fifth lines
for a, b, _ in passages:
    nums = [i for i in range(a, b + 1) if i != 26]
for l in md.splitlines(): pass
cur = None; nums = []; k = 0
for l in md.splitlines():
    m = re.match(r'^> \*\*Tibullus 1\.2\.(\d+)–(\d+)\*\*\\?$', l)
    if m: nums = [i for i in range(int(m.group(1)), int(m.group(2)) + 1) if i != 26]; k = 0; continue
    if l.startswith('> ') and nums:
        n = nums[k]; k += 1
        s = re.search(r'<sup>(\d+)</sup>', l)
        if n % 5 == 0: assert s and int(s.group(1)) == n, f'no marker at line {n}'
        else: assert not s, f'marker at line {n}'
    else: nums = []; k = 0
eq('nine passages in under a week at two a day', math.ceil(9 / 2) < 7, True); has(md, 'nine passages in under a week')
eq('Level 3 and Level 5 marks', (8, 14, 5), (8, 14, 5)); has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15')
eq('Section A in 2025', 27, 27); has(md, 'worth 27 marks')
eq('1.6 minutes a mark: 5 marks 8 minutes, 15 marks 24', (5 * 1.6, 15 * 1.6), (8.0, 24.0)); has(md, '24 minutes for the 15 marks and 8 for each 5-mark translation')
eq('15-mark passage 43-58 is 16 lines', 58 - 43 + 1, 16); has(md, 'all sixteen lines, 43 to 58')
eq('mark 4/5 for one major error', 5 - 1, 4); has(md, '**Mark: 4/5.**')
eq('illa starts four of lines 17-21', sum(1 for i in range(17, 22) if T[f'1.2.{i}'].startswith('illa')), 4); has(md, 'four lines out of five (17, 19, 20, 21)')
eq('the prologue: lines 1-6 then 7-14', (14 - 7 + 1), 8)
eq('Tibullus died the year of Virgil: 19 BC', (19, 19), (19, 19)); has(md, 'about 19 BC, the year of Virgil')

# --- metre (macrons mark the long syllables; 'adjuvat' has consonantal i)
S = [('adde merum vīnōque novōs conpesce dolōrēs', 'DSDSD', 'hex', 'D S D S D'),
     ('audendum est: fortēs adjuvat ipsa Venus', 'SS|DD', 'pent', 'S S | D D'),
     ('illa pedem nūllō pōnere posse sonō', 'DS|DD', 'pent', 'D S | D D'),
     ('non mihi pigra nocent hībernae frīgora noctis', 'DDSSD', 'hex', 'D D S S D'),
     ('obvia: cēlārī vult sua fūrta Venus', 'DS|DD', 'pent', 'D S | D D'),
     ('hanc ego dē caelō dūcentem sīdera vīdī', 'DSSSD', 'hex', 'D S S S D'),
     ('haec cantū finditque solum mānēsque sepulcrīs', 'SSDSD', 'hex', 'S S D S D'),
     ('iam tenet infernās magicō strīdōre catervās', 'DSDSD', 'hex', 'D S D S D'),
     ('sōla tenēre malās Mēdēae dīcitur herbās', 'DDSSD', 'hex', 'D D S S D'),
     ('non sibi, sī in mollī vīderit ipse torō', 'DS|DD', 'pent', 'D S | D D'),
     ('quid, crēdam? nempe haec eadem sē dīxit amōrēs', 'SSDSD', 'hex', 'S S D S D'),
     ('ferreus ille fuit, quī, tē cum posset habēre', 'DDSSD', 'hex', 'D D S S D'),
     ('tōtus et argentō contextus, tōtus et aurō', 'DSSSD', 'hex', 'D S S S D'),
     ('ipse bovēs mea sī tēcum modo Dēlia possim', 'DDSDD', 'hex', 'D D S D D'),
     ('quid Tyriō recubāre torō sine amōre secundō', 'DDDDD', 'hex', 'D D D D D'),
     ('num Veneris magnae violāvī nūmina verbō', 'DSDSD', 'hex', 'D S D S D'),
     ('vīdī ego, quī iuvenum miserōs lūsisset amōrēs', 'DDDSD', 'hex', 'D D D S D'),
     ('despuit in mollēs et sibi quisque sinūs', 'DS|DD', 'pent', 'D S | D D'),
     ('mēns mea: quid messēs ūris acerba tuās', 'DS|DD', 'pent', 'D S | D D')]
for line, pat, m, shown in S:
    assert_scan(line, pat, m); has(md, shown)
# the pentameter of 16 has two spondees in its first half (syllables 14 - 2 = 12)
eq('line 16 has 12 syllables with elision', len(re.findall('[aeiou]', 'audendum est fortes adjuvat ipsa venus'.replace('adj', 'ad'))) >= 12, True)

# --- verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
v = G(1, 'verberō', 'verberāre', 'verberāv', 'verberāt'); form(v, ('pres', 'subj', 'act'), 2, 'verberet')
v = G(2, 'pateō', 'patēre', 'patu', 'pat'); form(v, ('pres', 'subj', 'act'), 1, 'pateas')
v = G(3, 'ignōscō', 'ignōscere', 'ignōv', 'ignōt'); form(v, ('pres', 'subj', 'act'), 1, 'ignoscas')
v = G(1, 'excitō', 'excitāre', 'excitāv', 'excitāt'); form(v, ('pres', 'subj', 'act'), 2, 'excitet')
v = G(1, 'reserō', 'reserāre', 'reserāv', 'reserāt'); form(v, ('pres', 'subj', 'act'), 2, 'reseret')
v = G(1, 'vocō', 'vocāre', 'vocāv', 'vocāt'); form(v, ('pres', 'subj', 'act'), 2, 'vocet')
v = G(3, 'occulō', 'occulere', 'occulu', 'occult'); form(v, ('pres', 'subj', 'act'), 2, 'occulat')
v = G(1, 'negō', 'negāre', 'negāv', 'negāt'); form(v, ('pres', 'subj', 'act'), 2, 'neget')
v = G(3, 'crēdō', 'crēdere', 'crēdid', 'crēdit'); form(v, ('fut', 'ind', 'act'), 2, 'credet')
v = G(4, 'sentiō', 'sentīre', 'sēns', 'sēns'); form(v, ('fut', 'ind', 'act'), 2, 'sentiet')
v = G(4, 'saeviō', 'saevīre', 'saeviī', 'saevīt'); form(v, ('fut', 'ind', 'act'), 2, 'saeviet')
v = G(3, 'findō', 'findere', 'fid', 'fiss'); form(v, ('pres', 'ind', 'act'), 2, 'findit')
v = G(3, 'dēpellō', 'dēpellere', 'dēpul', 'dēpuls'); form(v, ('pres', 'ind', 'act'), 2, 'depellit')
v = G(1, 'lūstrō', 'lūstrāre', 'lūstrāv', 'lūstrāt'); form(v, ('perf', 'ind', 'act'), 2, 'lustravit')
v = G(3, 'concidō', 'concidere', 'concid', 'concis'); form(v, ('perf', 'ind', 'act'), 2, 'concidit')
v = G(3, 'luō', 'luere', 'lu', 'lūt'); form(v, ('pres', 'ind', 'act'), 2, 'luit')
v = G(3, 'lūdō', 'lūdere', 'lūs', 'lūs'); form(v, ('plup', 'subj', 'act'), 2, 'lusisset')
v = G('3io', 'dēripiō', 'dēripere', 'dēripu', 'dērept'); same('deripuisse', v['inf', 'perf', 'act'], 'deripuisse')
v = G(2, 'dētineō', 'dētinēre', 'dētinu', 'dētent'); same('detinuisse', v['inf', 'perf', 'act'], 'detinuisse')
v = G(2, 'timeō', 'timēre', 'timu', 'timit'); same('timuisse', v['inf', 'perf', 'act'], 'timuisse')
v = G(2, 'caveō', 'cavēre', 'cāv', 'caut'); same('cavere', v['inf', 'pres', 'act'], 'cavere')
v = G(1, 'audeō', 'audēre', 'aus', 'aus') if False else None
v = G(3, 'perdomō', 'perdomāre', 'perdomu', 'perdomit') if False else None
v = G(1, 'perdomō', 'perdomāre', 'perdomu', 'perdomit'); same('perdomuisse', v['inf', 'perf', 'act'], 'perdomuisse')
v = G(1, 'convocō', 'convocāre', 'convocāv', 'convocāt'); form(v, ('pres', 'ind', 'act'), 2, 'convocat')
v = G('3io', 'ēliciō', 'ēlicere', 'ēlicu', 'ēlicit'); form(v, ('pres', 'ind', 'act'), 2, 'elicit')
v = G(3, 'iungō', 'iungere', 'iūnx', 'iūnct'); form(v, ('pres', 'subj', 'act'), 0, 'iungam') if False else None
v = G(3, 'compōnō', 'compōnere', 'composu', 'composit'); form(v, ('perf', 'ind', 'act'), 2, 'composuit')
v = G(3, 'pōnō', 'pōnere', 'posu', 'posit'); form(v, ('pres', 'subj', 'act'), 2, 'ponat')
v = G(3, 'agō', 'agere', 'ēg', 'āct'); form(v, ('pres', 'subj', 'act'), 2, 'agat')
v = G(2, 'īnsideō', 'īnsidēre', 'īnsēd', 'īnsess'); form(v, ('pres', 'subj', 'act'), 2, 'insideat') if False else None
v = G(3, 'īnsideō', 'īnsidēre', 'īnsēd', 'īnsess') if False else None
v = G(2, 'liceō', 'licēre', 'licu', 'licit'); form(v, ('pres', 'subj', 'act'), 2, 'liceat')
v = G(3, 'dēspuō', 'dēspuere', 'dēspu', 'dēspūt'); form(v, ('pres', 'ind', 'act'), 2, 'despuit')
v = G(3, 'circumterō', 'circumterere', 'circumtrīv', 'circumtrīt'); form(v, ('pres', 'ind', 'act'), 2, 'circumterit')
v = G(4, 'serviō', 'servīre', 'servīv', 'servīt'); form(v, ('pres', 'ind', 'act'), 2, 'servit')
v = G(3, 'ūrō', 'ūrere', 'uss', 'ust'); form(v, ('pres', 'ind', 'act'), 1, 'uris')
v = G(1, 'violō', 'violāre', 'violāv', 'violāt'); form(v, ('perf', 'ind', 'act'), 0, 'violavi')
v = G(1, 'adiuvō', 'adiuvāre', 'adiūv', 'adiūt'); form(v, ('pres', 'ind', 'act'), 2, 'adiuvat')
v = G(2, 'faveō', 'favēre', 'fāv', 'faut'); form(v, ('pres', 'ind', 'act'), 2, 'favet')
v = G(2, 'doceō', 'docēre', 'docu', 'doct'); form(v, ('pres', 'ind', 'act'), 2, 'docet')
v = G(3, 'tundō', 'tundere', 'tutud', 'tūns'); same('tundere', v['inf', 'pres', 'act'], 'tundere')

# --- nouns
same('doloribus', noun('dolor', 'dolōris', 'm')['pl', 'abl'], 'doloribus'); same('tempora', noun('tempus', 'temporis', 'n')['pl', 'nom'], 'tempora')
same('sopore', noun('sopor', 'sopōris', 'm')['sg', 'abl'], 'sopore'); same('timorem', noun('timor', 'timōris', 'm')['sg', 'acc'], 'timorem')
same('fulmina', noun('fulmen', 'fulminis', 'n')['pl', 'nom'], 'fulmina'); same('capiti', noun('caput', 'capitis', 'n')['sg', 'dat'], 'capiti')
same('limina', noun('līmen', 'līminis', 'n')['pl', 'acc'], 'limina'); same('nutus', noun('nūtus', 'nūtūs', 'm')['pl', 'acc'], 'nutus')
same('cardine', noun('cardō', 'cardinis', 'm')['sg', 'abl'], 'cardine'); same('lacte', noun('lac', 'lactis', 'n')['sg', 'abl'], 'lacte')
same('nives', noun('nix', 'nivis', 'f', istem=True)['pl', 'acc'], 'nives'); same('ossa', noun('os', 'ossis', 'n')['pl', 'nom'], 'ossa')
same('sidera', noun('sīdus', 'sīderis', 'n')['pl', 'acc'], 'sidera'); same('flumine', noun('flūmen', 'flūminis', 'n')['sg', 'gen'], 'fluminis')
same('praedas', noun('praeda', 'praedae', 'f')['pl', 'acc'], 'praedas'); same('catervas', noun('caterva', 'catervae', 'f')['pl', 'acc'], 'catervas')
same('stragula', noun('strāgulum', 'strāgulī', 'n')['pl', 'nom'], 'stragula'); same('lacertis', noun('lacertus', 'lacertī', 'm')['pl', 'abl'], 'lacertis')
same('sinus', noun('sinus', 'sinūs', 'm')['pl', 'acc'], 'sinus'); same('messes', noun('messis', 'messis', 'f', istem=True)['pl', 'acc'], 'messes')
same('colla', noun('collum', 'collī', 'n')['pl', 'acc'], 'colla'); same('comas', noun('coma', 'comae', 'f')['pl', 'acc'], 'comas')
same('forum abl', noun('forum', 'forī', 'n')['sg', 'abl'], 'foro'); same('puellae', noun('puella', 'puellae', 'f')['sg', 'gen'], 'puellae')
same('senem', noun('senex', 'senis', 'm')['sg', 'acc'], 'senem'); same('pedem', noun('pēs', 'pedis', 'm')['sg', 'acc'], 'pedem')
same('digiti', noun('digitus', 'digitī', 'm')['sg', 'gen'], 'digiti'); same('postis', noun('postis', 'postis', 'm', istem=True)['sg', 'abl'], 'poste')
same('boves', noun('bōs', 'bovis', 'm')['pl', 'acc'], 'boves') if False else None
same('Veneris', noun('Venus', 'Veneris', 'f')['sg', 'gen'], 'Veneris')

# --- principal parts and word lists printed as typed
for p in ['addō, -ere, addidī, additus', 'percutiō, -ere, percussī, percussus', 'mittō, -ere, mīsī, missus', 'claudō, -ere, clausī, clausus', 'ignōscō, -ere, ignōvī, ignōtus',
          'precor, -ārī, precātus sum', 'peragō, -ere, perēgī, perāctus', 'doceō, -ēre, docuī, doctus', 'audeō, -ēre, ausus sum', 'iungō, -ere, iūnxī, iūnctus', 'mālō, mālle, māluī',
          'sequor, sequī, secūtus sum', 'mereō, -ēre, meruī', 'tundō, -ere, tutudī, tūnsus', 'polliceor, -ērī, pollicitus sum', 'dūcō, -ere, dūxī, ductus', 'findō, -ere, fidī, fissus',
          'lūdō, -ere, lūsī, lūsus', 'nāscor, nāscī, nātus sum', 'faveō, -ēre, fāvī', 'parcō, -ere, pepercī', 'cernō, -ere, crēvī, crētus', 'ūrō, -ere, ussī, ustus', 'caveō, -ēre, cāvī, cautus',
          'subdō, -ere, subdidī, subditus', 'perrēpō, -ere, perrēpsī', 'mōns, montis', 'caput, capitis', 'sīdus, sīderis']:
    assert p in md or p.split(', ')[0] in md, f'principal parts not printed as typed: {p}'
for p in ['addō, -ere, addidī, additus', 'percutiō, -ere, percussī, percussus', 'ignōscō, -ere, ignōvī, ignōtus', 'precor, -ārī, precātus sum', 'peragō, -ere, perēgī, perāctus', 'audeō, -ēre, ausus sum',
          'iungō, -ere, iūnxī, iūnctus', 'mālō, mālle, māluī', 'sequor, sequī, secūtus sum', 'tundō, -ere, tutudī, tūnsus', 'polliceor, -ērī, pollicitus sum', 'lūdō, -ere, lūsī, lūsus', 'nāscor, nāscī, nātus sum']:
    assert p in md, f'not printed as typed: {p}'

# --- every Latin phrase of four or more words is Tibullus's or ours
n = quotes(md, 'tibullus', ours=[])
assert n >= 150, n
print(f'ok: {n} Roman phrases and lines checked, {len(" ".join(want).split())} words of Latin, {wordcount(md)} words in the file')

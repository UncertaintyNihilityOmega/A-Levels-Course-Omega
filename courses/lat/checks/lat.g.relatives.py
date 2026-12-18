# checks/lat.g.relatives.py: the relative pronoun by rule, every Roman phrase against data/texts, principal parts, word counts and the period
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.relatives'); R = rows(md)

# the relative pronoun, typed from Allen and Greenough (not taken from the chapter): masculine, feminine, neuter
QUI = {('sg', 'Nominative'): 'quī quae quod', ('sg', 'Accusative'): 'quem quam quod', ('sg', 'Genitive'): 'cuius cuius cuius', ('sg', 'Dative'): 'cui cui cui', ('sg', 'Ablative'): 'quō quā quō',
       ('pl', 'Nominative'): 'quī quae quae', ('pl', 'Accusative'): 'quōs quās quae', ('pl', 'Genitive'): 'quōrum quārum quōrum', ('pl', 'Dative'): 'quibus quibus quibus', ('pl', 'Ablative'): 'quibus quibus quibus'}
tabs = [r for r in R if len(r) == 4 and r[0] in ('Nominative', 'Accusative', 'Genitive', 'Dative', 'Ablative') and r[1] in ('quī', 'quem', 'cuius', 'cui', 'quō', 'quōs', 'quōrum', 'quibus')]
assert len(tabs) == 10, len(tabs)
for i, r in enumerate(tabs):
    num = 'sg' if i < 5 else 'pl'
    eq(f'qui {num} {r[0]}', ' '.join(r[1:]), QUI[(num, r[0])])

# the imperfect subjunctive of the warm-up, by rule
petere = verb(3, 'petō', 'petere', 'petīv', 'petīt'); eq('peterent', petere['imp', 'subj', 'act'][5], 'peterent'); has(md, 'peterent')

# principal parts typed from Allen and Greenough, each printed in the chapter
PP = ['cadō, cadere, cecidī', 'cognōscō, cognōscere, cognōvī, cognitus', 'condō, condere, condidī, conditus', 'corrumpō, corrumpere, corrūpī, corruptus', 'cōnferō, cōnferre, contulī, collātus',
      'dō, dare, dedī, datus', 'fugiō, fugere, fūgī', 'fundō, fundere, fūdī, fūsus', 'gignō, gignere, genuī, genitus', 'incendō, incendere, incendī, incēnsus', 'incutiō, incutere, incussī, incussus',
      'interficiō, interficere, interfēcī, interfectus', 'inveniō, invenīre, invēnī, inventus', 'invādō, invādere, invāsī', 'moveō, movēre, mōvī, mōtus', 'offendō, offendere, offendī, offensus',
      'petō, petere, petīvī, petītus', 'prōpōnō, prōpōnere, prōposuī, prōpositus', 'prōspiciō, prōspicere, prōspexī', 'removeō, removēre, remōvī, remōtus', 'vulgō, vulgāre, vulgāvī, vulgātus']
has(md, *PP)
for c, p1, inf, pf, sp, want in ((1, 'vulgō', 'vulgāre', 'vulgāv', 'vulgāt', 'vulgō, vulgāre, vulgāvī, vulgātus'), (3, 'petō', 'petere', 'petīv', 'petīt', 'petō, petere, petīvī, petītus'),
                                  (3, 'condō', 'condere', 'condid', 'condit', 'condō, condere, condidī, conditus'), (3, 'incendō', 'incendere', 'incend', 'incēns', 'incendō, incendere, incendī, incēnsus')):
    v = verb(c, p1, inf, pf, sp); eq(p1, f"{p1}, {inf}, {v['perf', 'ind', 'act'][0]}, {v['part', 'perf']}", want)

# the periods: counts and the main verb of the worked one
T = text('livy')
n161, n354, n164, n541 = (wordcount(T[k]) for k in ('1.6.1', '5.35.4', '1.6.4', '5.41.9'))
eq('Livy 1.6.1 is fifty-two words', n161, 52); eq('Livy 5.35.4 is fifty words', n354, 50); has(md, 'A period of fifty-two words', 'a period of fifty words')
assert T['1.6.1'].split()[-1].strip('.') == 'ostendit' and T['1.6.4'].split()[-1] == 'capiunt.'
assert strip(T['5.36.11']).count('quo facto') == 1 and 'quibus' in T['5.35.5'] and 'quorum de poena agebatur' in T['5.36.10']
# the 'sunt qui' lines of Livy and Ovid are all subjunctive in the verb we name; the Ovid ones are indicative
for k, w in (('1.4.7', 'putent'), ('4.61.10', 'credant')): assert w in T[k]
assert 'mota est' in text('met')['8.729'] and 'ius est' in text('met')['8.730']

# the figure: nine lines of subordinate material (labels) and the main verb last
fig = md[md.index('<figure class="fig small"><svg viewBox="0 0 340 408"'):]; fig = fig[:fig.index('</figure>')]
words161 = strip(T['1.6.1']).replace(',', '').replace('.', '').split()
for w in ('numitor', 'invasisse', 'avocasset', 'perpetrata', 'advocato', 'educati', 'ostendit'): assert w in words161 and w in strip(fig)

n = quotes(md, 'livy', 'roscius', 'nepos-hannibal', 'annals', 'met', 'ars', 'seneca-ep', 'pliny', ours=[
    'consul milites misit qui pontem custodirent', 'quas urbes ceperat, eas delevit', 'altior est murus quam quem hostes scandere possint',
    'ego, qui litteras Graecas numquam didicissem, tamen carmen Homeri legere conabar', 'erat pons quem hostes delere conabantur.', 'quae cum audivisset, consul duces arcessivit.', 'legatos misit qui pacem peterent.',
    'dux milites in vicum misit ut eum incenderent. sunt qui dicant milites vicum incendisse. incolae arma non habebant et fugerunt.',
    'dux milites in vicum misit qui eum incenderent. sunt qui dicant eum a militibus incensum esse. incolae, qui arma non haberent, fugerunt.', 'incolae, qui arma non haberent', 'qui arma non habebant',
    'puella cui librum dedit.', 'legatos misit qui peterent', 'ut qui timidus esset', 'nemo est qui non rideat', 'rex quos in urbe invenit interfecit.',
    'nemo erat qui regem defenderet.', 'quo cognito dux castra movit.', 'exploratores praemisit qui viam monstrarent.', 'dux, qui hostes numquam viderat, tamen fortiter pugnabat.', 'virum misit qui reginae nuntiaret', 'milites misit ne hostes pontem caperent',
    'sunt qui credant eum ibi fuisse.', 'mulier quam amavit abiit.'])
assert n >= 40, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')

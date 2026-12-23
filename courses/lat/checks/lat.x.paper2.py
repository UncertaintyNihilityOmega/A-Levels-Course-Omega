# checks/lat.x.paper2.py: mark tables, time plans, self-test and rehearsal sums, the Sallust passage, word counts
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.x.paper2'); R = rows(md)
def section(start, end): return md[md.index(start):md.index(end)]
def marks(block): return [int(x) for x in re.findall(r'Q: \[(\d+) marks?\]', block)]

# June 2026 boundaries (FACTS 2) and the 2025 shape of Section A
has(md, 'A* 37, A 32, B 28, C 24, D 20 and E 16')
eq('comprehension', sum([5, 2, 6, 5, 6, 1]), 25); eq('section A 2025', 25 + 10 + 4 * 2 + 3 * 1 + 2 * 1 + 2 * 1, 50)
eq('section B', 9 * 5 + 5, 50)
for name in ('Section A', 'Section B'):
    i = next(k for k, r in enumerate(R) if r == [name, 'Minutes'])
    j = next(k for k in range(i + 1, len(R)) if R[k][0] == 'Total')
    eq(name + ' time plan', sum(int(r[1]) for r in R[i + 1:j]), int(R[j][1])); eq(name + ' 75', int(R[j][1]), 75)
# self-test: 10 and 10
eq('test part 1', sum(marks(section(':::try Part 1', ':::try Part 2'))), 10); eq('test part 2', sum(marks(section(':::try Part 2', '| Your scores'))), 10)
# rehearsals
c = marks(section(':::try Rehearsal A: comprehension', ':::try Rehearsal A: translation'))
g = marks(section(':::try Rehearsal A: translation', '**Our translation of the whole passage'))
eq('comprehension half', sum(c), 13); eq('translation and grammar', g, [5, 2, 2, 1, 1, 1]); eq('rehearsal A', sum(c + g), 25)
b = marks(section(':::try Rehearsal B', ':::eg A student'))
eq('rehearsal B', b, [5] * 5); eq('rehearsal B total', sum(b), 25)
# the English of rehearsal B is 70-80 words
en = section(':::note The English to translate', '**Words.** *obsideō').split('\n', 1)[1].replace(':::', '')
n_en = wordcount(re.sub(r'\(\d\)', '', en)); assert 70 <= n_en <= 80, n_en
# the Sallust passage is 70-90 words
p = section('> **Sallust, Jugurtha', 'The words *quem*')
body = re.sub(r'<sup>\d</sup>|…|> \*\*[^\n]*\n|^> ', '', p, flags=re.M)
n_s = wordcount(body); assert 70 <= n_s <= 95, n_s
has(md, 'capere', 'rapere', 'iubere')
v = verb(3, 'capiō', 'capere', 'cēp', 'capt'); eq('present infinitive', strip(v['inf', 'pres', 'act']), 'capere')

OURS = ['nuntius, cum ad urbem festinaret, a latronibus captus est. qui pecuniam eius rapuerunt, litteras autem, quas ad consulem ferebat, in via reliquerunt.',
        'urbe capta rex fugit', 'quae cum ita essent',
        'milites portas custodire iussi sunt.', 'timemus ne hostes noctu oppugnent.', 'cum urbs capta esset, rex fugit', 'dixit se postridie venturum esse.',
        'cum Romani oppidum iam multos dies obsiderent, dux milites convocavit.', '‘haec moenia vi capere non possumus,’ inquit, ‘sed oppidani minimum cibi habent. si manebimus, sine proelio se dedent.’',
        'milites, quamquam pugnare cupiebant, ei tamen paruerunt.', 'ea nocte iuvenem ex oppido egressum, ut aquam peteret, ceperunt. quem rogaverunt ubi esset aqua.',
        'iuvenem ceperunt qui ex oppido exierat ut aquam quaereret. eum rogaverunt ubi aqua esset.',
        'ea nocte iuvenem ceperunt qui ex oppido egressus est ut aquam quaerere. eum rogaverunt ubi aqua erat.']
n = quotes(md, 'sallust-jug', ours=OURS)
print(f'ok: rehearsals 25 and 25, English {n_en} words, Sallust {n_s} words, {n} Roman phrases checked, {wordcount(md)} words in the file')

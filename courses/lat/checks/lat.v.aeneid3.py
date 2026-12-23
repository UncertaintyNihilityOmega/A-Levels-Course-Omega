# checks/lat.v.aeneid3.py: Aeneid 4, the English sections and the essay (Group 4): quotations are Virgil's and at the lines named, line counts, marks, essay sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.aeneid3'); T = text('aeneid')

# the sizes of the English parts
eq('lines of Book 1 read in English', 722 - 613 + 1, 110); has(md, '110 lines of Book 1')
eq('lines of Book 4 read in English', (258 - 1 + 1) + (415 - 397 + 1) + (705 - 504 + 1), 479); has(md, '479 lines of Book 4')
eq('Book 4: English plus Latin lines', 479 + (396 - 259 + 1) + (503 - 416 + 1), 705)

# phrases quoted with a line number are on that line (or the two lines named)
def at(phrase, ref):
    a, _, b = ref.partition('–'); bk, n = a.split('.')
    src = ' '.join(T[f'{bk}.{i}'] for i in range(int(n), int(b or n) + 1))
    assert _norm(phrase) in _norm(src), f'{phrase!r} is not at {ref}'
for p, r in [('non ignara mali, miseris succurrere disco', '1.630'), ('Tyriosque bilingues', '1.661'), ('infelix, pesti devota futurae', '1.712'), ('paulatim abolere Sychaeum incipit', '1.720–721'),
             ('vulnus alit venis, et caeco carpitur igni', '4.2'), ('adgnosco veteris vestigia flammae', '4.23'), ('ante, Pudor, quam te violo', '4.27'), ('solvitque pudorem', '4.55'),
             ('pendent opera interrupta', '4.88'), ('ille dies primus leti primusque malorum causa fuit', '4.169–170'), ('coniugium vocat; hoc praetexit nomine culpam', '4.172'), ('ille Paris', '4.215'),
             ('naviget: haec summa est', '4.237'), ('improbe amor, quid non mortalia pectora cogis', '4.412'), ('saevit amor', '4.532'), ('quin morere, ut merita es', '4.547'), ('non servata fides cineri promissa Sychaeo', '4.552'),
             ('varium et mutabile semper femina', '4.569–570'), ('exoriare aliquis nostris ex ossibus ultor', '4.625'), ('litora litoribus contraria, fluctibus undas imprecor, arma armis; pugnent ipsique nepotesque', '4.628–629'),
             ('dulces exuviae', '4.651'), ('vixi, et, quem dederat cursum fortuna, peregi', '4.653'), ('urbem praeclaram statui; mea moenia vidi', '4.655'), ('felix, heu nimium felix, si litora tantum numquam Dardaniae tetigissent nostra carinae', '4.657–658'),
             ('hoc illud, germana, fuit? me fraude petebas', '4.675'), ('sed misera ante diem, subitoque accensa furore', '4.697'), ('in ventos vita recessit', '4.705'),
             ('Italiam non sponte sequor', '4.361'), ('curam sub corde premebat', '4.332'), ('magnoque animum labefactus amore', '4.395'), ('mens immota manet; lacrimae volvuntur inanes', '4.449'),
             ('dissimulare etiam sperasti, perfide', '4.305'), ('nec coniugis umquam praetendi taedas', '4.338–339'), ('at pius Aeneas', '4.393'), ('mortem orat', '4.451'), ('classem aptent taciti sociosque ad litora cogant', '4.289'),
             ('obnixus curam sub corde premebat', '4.332'), ('Fama, malum qua non aliud velocius ullum', '4.174'), ('quis tibi tum, Dido, cernenti talia sensus', '4.408'), ('ne quid inexpertum frustra moritura relinquat', '4.415'), ('haud ignara futuri', '4.508'), ('en, quid ago', '4.534'), ('infelix Dido, nunc te facta impia tangunt', '4.596'), ('sed moriamur', '4.660'), ('exstinxti te meque, soror, populumque patresque Sidonios urbemque tuam', '4.682–683'), ('mille trahens varios adverso sole colores', '4.701'), ('Ascanium surgentem et spes heredis Iuli respice', '4.274–275'), ('vox faucibus haesit', '4.280'), ('pugnent ipsique nepotesque', '4.629')]:
    at(p, r); assert p in md, f'{p!r} is listed in the check but not quoted'

# the essay: marks and ceilings
has(md, '20 marks', 'AO2 10 + AO3 10', 'Level 3 at most (12 marks)', 'Level 4 at most (16 marks)', 'Level 5, 18/20 (AO2 9/10, AO3 9/10)', 'Level 2 (5–8 marks)')
eq('AO marks add to the essay total', 10 + 10, 20); eq('model essay mark', 9 + 9, 18)
eq('essay time plan', 5 + 27 + 3, 35); has(md, '35 minutes: 5 to plan, 27 to write and 3 to check')

n = quotes(md, 'aeneid', ours=[])
assert n >= 40, n
print(f'ok: {n} Roman phrases and lines checked, {wordcount(md)} words in the file')

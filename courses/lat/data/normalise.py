"""data/normalise.py: run once (LEAD, Dec 2026) on data/texts to bring the set texts to OCR's printed spelling:
accusative plural -is -> -es (specification p. 9: "Consonantal u will be printed as v and accusative plural endings in
-is will be printed as -es"), vo- -> vu- (vulnus, vultus, divum), praenomina in full. Kept as a record of every change."""
import re
from pathlib import Path
T = Path(__file__).resolve().parent / 'texts'
ES = {  # text: {reference: [words that are accusative plural, as the edition prints them]}
 'aeneid': {'4.21': ['penatis'], '4.26': ['pallentis'], '4.33': ['dulcis'], '4.34': ['manis'], '4.57': ['bidentis'],
   '4.59': ['omnis'], '4.62': ['pinguis'], '4.270': ['celeris'], '4.277': ['mortalis'], '4.281': ['dulcisque'],
   '4.286': ['partisque'], '4.342': ['dulcisque'], '4.357': ['celeris'], '4.387': ['manis'], '4.423': ['mollis'],
   '4.427': ['Manisve'], '4.428': ['auris'], '4.430': ['ferentis'], '4.437': ['talisque'], '4.440': ['auris'],
   '4.470': ['duplicis'], '4.490': ['manis'], '4.496': ['omnis'], '4.559': ['crinis']},
 'lucretius': {'1.3': ['frugiferentis'], '1.7': ['suavis'], '1.12': ['volucris'], '1.14': ['amnis'], '1.17': ['montis', 'rapacis'],
   '1.18': ['virentis'], '1.30': ['omnis'], '1.32': ['mortalis'], '1.39': ['suavis'], '1.50': ['auris'], '1.66': ['mortalis'],
   '1.91': ['civis'], '1.106': ['omnis'], '1.119': ['gentis'], '1.151': ['mortalis', 'omnis'], '1.201': ['montis'], '1.209': ['melioris']},
 'roscius': {'5': ['talis'], '7': ['omnis'], '20': ['tris'], '21': ['omnis'], '25': ['nobilis'], '30': ['testis'], '47': ['tribulis'], '53': ['omnis']},
 'annals': {'14.29': ['navisque'], '14.31': ['omnis'], '14.33': ['hostis', 'comitantis'], '14.34': ['testis'],
   '14.36': ['inanis', 'imbellis', 'inermis'], '14.37': ['hostis'], '14.64': ['omnis']},
}
VU = [('volnus', 'vulnus'), ('volner', 'vulner'), ('voltus', 'vultus'), ('voltu', 'vultu'), ('voltis', 'vultis'), ('volt', 'vult'), ('divom', 'divum')]
PRAE = {'Sex.': 'Sext', 'T.': 'Tit', 'A.': 'Aul', 'C.': 'Gai', 'L.': 'Luci', 'M.': 'Marc', 'P.': 'Publi', 'Cn.': 'Gnae', 'Q.': 'Quint'}
FIX = {'aeneid': [('laomedonteae', 'Laomedonteae')], 'annals': [('caesennio', 'Caesennio')], 'nepos-hannibal': [('confiixit', 'conflixit'), ("'pater", '‘pater'), ("meus'", 'meus’'), ("'Hamilcar", '‘Hamilcar')],
 'tibullus': [('multo percussum tempora baccho', 'multo percussum tempora Baccho'), ('fomlam', 'formam')], 'lucretius': [('aura favoni', 'aura Favoni')],
 'roscius': [('sex. ', 'Sex. ')], 'apuleius': [('etiam. Mercurio', 'etiam Mercurio')]}
def expand(m):
    stem, name = PRAE[m.group(1)], m.group(2)
    end = next((e for a, e in (('ius', 'us'), ('ium', 'um'), ('io', 'o'), ('ii', 'i'), ('i', 'i'), ('us', 'us'), ('um', 'um'), ('o', 'o'), ('onis', 'i'), ('onem', 'um'), ('one', 'o')) if name.endswith(a)), None)
    return f'{stem}{end} {name}' if end else m.group(0)
if __name__ == '__main__':
    for f in sorted(T.glob('*.txt')):
        out = []
        for l in f.read_text(encoding='utf-8').splitlines():
            if '\t' in l:
                r, s = l.split('\t', 1)
                if f.stem == 'tibullus' and r.startswith('2.4.'):
                    s = re.sub(r'(?<![^\W\d_])u(?=[aeiou])|(?<=[aeio])u(?=[aeiou])|(?<=[lrn])u(?=[aeio])', 'v', s); s = s.replace('ingvine', 'inguine')
                for a, b in FIX.get(f.stem, []): s = s.replace(a, b)
                for w in ES.get(f.stem, {}).get(r, []):
                    new = re.sub(r'is(que|ve|ne)?$', r'es\1', w)
                    if not re.search(rf'\b{w}\b', s): print('  already changed or missing:', f.stem, r, w)
                    s = re.sub(rf'\b{w}\b', new, s)
                for a, b in VU: s = re.sub(rf'\b{a}', b, s)
                s = re.sub(r'\b(Sex\.|Cn\.|[TACLMPQ]\.) ([A-Z]\w+)', expand, s)
                l = f'{r}\t{s}'
                for x in re.findall(r"\b(?:[A-Z][a-z]?[a-z]?\.) [A-Z]\w+|\w*[uv]olt\w*|'", s): print('  check', f.stem, r, x)
            out.append(l)
        f.write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')

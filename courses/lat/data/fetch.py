"""data/fetch.py: copies a passage of Latin from a named public-domain edition (Perseus, canonical-latinLit) into
data/texts/<work>.txt, in OCR's spelling, so that chapters and checks quote one checked copy.

  py data/fetch.py works                       list of works and editions
  py data/fetch.py livy 21.1-21.3              prose: book.chapter (or book.chapter.section)
  py data/fetch.py met 11.419-448              verse: book.line-line   (poem books: tristia 5.7.39-60)
  py data/fetch.py nepos-hannibal 1-13         one-book works: chapter or line only
  add --print to show the passage without saving it

File format: one unit per line, "<reference><TAB><Latin>". Spelling follows OCR's papers: v for consonantal u, i for j,
no capital at the start of a sentence, single quotation marks. Accusative plurals in -is are NOT changed here: OCR
prints -es, so change them by hand in the saved file (the set texts in data/texts are already done).
The XML files are cached in scratch/src (not backed up; downloaded again when missing).
"""
import re, sys, pickle, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'scratch' / 'src'
OUT = HERE / 'texts'
BASE = 'https://raw.githubusercontent.com/PerseusDL/canonical-latinLit/master/data/'
WORKS = {  # name: (path, edition, kind)
 'roscius': ('phi0474/phi002/phi0474.phi002.perseus-lat2', 'Cicero, pro Sexto Roscio Amerino, ed. A. C. Clark (Oxford, 1908)'),
 'nepos-hannibal': ('phi0588/abo023/phi0588.abo023.perseus-lat2', 'Nepos, Hannibal, ed. A. Fleckeisen and K. Halm (Leipzig, 1886)'),
 'annals': ('phi1351/phi005/phi1351.phi005.perseus-lat2', 'Tacitus, Annals, ed. C. D. Fisher (Oxford, 1906)'),
 'apuleius': ('phi1212/phi002/phi1212.phi002.perseus-lat1', 'Apuleius, Metamorphoses, ed. S. Gaselee (London, 1915)'),
 'aeneid': ('phi0690/phi003/phi0690.phi003.perseus-lat2', 'Virgil, Aeneid, ed. J. B. Greenough (Boston, 1881)'),
 'tibullus': ('phi0660/phi001/phi0660.phi001.perseus-lat2', 'Tibullus, ed. J. P. Postgate (Oxford, 1915)'),
 'lucretius': ('phi0550/phi001/phi0550.phi001.perseus-lat1', 'Lucretius (Perseus text; compare with C. Bailey, Oxford, 1900)'),
 'met': ('phi0959/phi006/phi0959.phi006.perseus-lat2', 'Ovid, Metamorphoses, ed. H. Magnus (Gotha, 1892)'),
 'fasti': ('phi0959/phi007/phi0959.phi007.perseus-lat2', 'Ovid, Fasti, ed. J. G. Frazer (London, 1931)'),
 'ars': ('phi0959/phi004/phi0959.phi004.perseus-lat2', 'Ovid, Ars Amatoria, ed. R. Ehwald (Leipzig, 1907)'),
 'tristia': ('phi0959/phi008/phi0959.phi008.perseus-lat2', 'Ovid, Tristia, ed. A. L. Wheeler (London, 1924)'),
 'ponto': ('phi0959/phi009/phi0959.phi009.perseus-lat2', 'Ovid, Ex Ponto, ed. A. L. Wheeler (London, 1924)'),
 'amores': ('phi0959/phi001/phi0959.phi001.perseus-lat2', 'Ovid, Amores, ed. R. Ehwald (Leipzig, 1907)'),
 'heroides': ('phi0959/phi002/phi0959.phi002.perseus-lat2', 'Ovid, Heroides (Perseus text)'),
 'livy': ('phi0914/phi001/phi0914.phi001.perseus-lat2', 'Livy, ed. W. Weissenborn and H. J. Müller (Leipzig, 1884-1911)'),
 'catiline': ('phi0474/phi013/phi0474.phi013.perseus-lat2', 'Cicero, In Catilinam (Perseus text)'),
 'caesar-bg': ('phi0448/phi001/phi0448.phi001.perseus-lat2', 'Caesar, Gallic War (Perseus text)'),
 'sallust-cat': ('phi0631/phi001/phi0631.phi001.perseus-lat3', 'Sallust, Catilina (Perseus text)'),
 'sallust-jug': ('phi0631/phi002/phi0631.phi002.perseus-lat3', 'Sallust, Jugurtha (Perseus text)'),
 'curtius': ('phi0860/phi001/phi0860.phi001.perseus-lat2', 'Curtius Rufus (Perseus text)'),
 'pliny': ('phi1318/phi001/phi1318.phi001.perseus-lat1', 'Pliny, Letters (Perseus text)'),
 'seneca-ep': ('phi1017/phi015/phi1017.phi015.perseus-lat2', 'Seneca, Letters (Perseus text)'),
 'gellius': ('phi1254/phi001/phi1254.phi001.perseus-lat2', 'Aulus Gellius, Attic Nights (Perseus text)'),
}
DROP = {'note', 'head', 'bibl', 'desc', 'rdg', 'orig', 'sic', 'abbr', 'milestone', 'pb', 'lb', 'gap', 'label', 'index', 'num'}
tag = lambda e: e.tag.split('}')[-1] if isinstance(e.tag, str) else ''

def source(work):
    path, _ = WORKS[work]
    f = SRC / (path.split('/')[-1].replace('.perseus', '') + '.xml')
    if not f.exists():
        SRC.mkdir(parents=True, exist_ok=True)
        f.write_bytes(urllib.request.urlopen(BASE + path + '.xml', timeout=120).read())
    return f

def units(work):
    """[(reference, raw text)] in order: prose per section, verse per line."""
    f = source(work); cache = f.with_suffix('.pkl')
    if cache.exists() and cache.stat().st_mtime > max(f.stat().st_mtime, Path(__file__).stat().st_mtime):
        return pickle.loads(cache.read_bytes())
    body = next(e for e in ET.parse(f).iter() if tag(e) == 'body')
    out = []; cur = [None, []]
    def flush():
        s = re.sub(r'\s+', ' ', ''.join(cur[1])).strip()
        if cur[0] and s:
            if out and out[-1][0] == cur[0]: out[-1] = (cur[0], out[-1][1] + ' ' + s)
            else: out.append((cur[0], s))
        cur[1] = []
    def walk(e, ref):
        t = tag(e)
        if t not in DROP and t:
            n = e.get('n'); sub = e.get('subtype') or e.get('type')
            level = None
            if t == 'div' and n and sub in ('book', 'chapter', 'section', 'poem', 'letter', 'verse', 'speech'): level = n
            elif t in ('l',) and n: level = n
            elif t == 'seg' and n: level = n
            if level is not None:
                flush(); ref = ref + [level]; cur[0] = '.'.join(ref)
            q = t in ('q', 'quote')
            if q: cur[1].append('‘')
            if e.text: cur[1].append(e.text)
            for c in e:
                walk(c, ref)
                if level is not None and cur[0] != '.'.join(ref): flush(); cur[0] = '.'.join(ref)
                if c.tail: cur[1].append(c.tail)
            if q: cur[1].append('’ ')
            if level is not None: flush(); cur[0] = None
    walk(body, [])
    cache.write_bytes(pickle.dumps(out))
    return out

PRAE = r'(?:[A-Z]|Cn|Sex|Ti|Sp|Ser|Mam)\.'
def ocr_spelling(s):
    s = s.replace('j', 'i').replace('J', 'I').replace('—', ' - ').replace('“', '‘').replace('”', '’')
    s = re.sub(r'[\[\]<>†⟨⟩〈〉]', '', s)
    s = re.sub(r'‘\s+', '‘', s);
    s = re.sub(r"\s+([,.;:?!’])", r'\1', s); s = re.sub(r'\s+', ' ', s).strip()
    return s

_names = None
def names():
    """words that are capitalised inside sentences (proper names), counted over every cached text"""
    global _names
    if _names is None:
        up, low = {}, {}
        for w in WORKS:
            f = SRC / (WORKS[w][0].split('/')[-1].replace('.perseus', '') + '.xml')
            if not f.exists(): continue
            for ref, s in units(w):
                toks = re.findall(r"[^\W\d_]+|[.?!:‘’]", s)
                for i, t in enumerate(toks):
                    if not t[0].isalpha(): continue
                    if i == 0: continue
                    if i and toks[i-1] in '.?!:‘’': continue
                    d = up if t[0].isupper() else low
                    d[t.lower()] = d.get(t.lower(), 0) + 1
        _names = {w for w in up if up[w] > low.get(w, 0)}
    return _names

def lower_starts(s):
    """lower case except proper names, as OCR prints"""
    return re.sub(rf"\b{PRAE}|[^\W\d_]+", lambda m: m.group(0) if m.group(0).endswith('.') or (not m.group(0)[0].isupper())
                  or m.group(0).lower() in names() else m.group(0)[0].lower() + m.group(0)[1:], s)

def key(ref): return [int(x) if x.isdigit() else x for x in ref.split('.')]
def select(work, a, b=None):
    a, b = key(a), key(b or a)
    got = []
    for ref, s in units(work):
        k = key(ref)
        try:
            if a <= k and (k <= b or k[:len(b)] == b): got.append((ref, lower_starts(ocr_spelling(s))))
        except TypeError: continue
    for i in range(len(got) - 1):               # the Aeneid file closes and reopens a speech on every line
        if work == 'aeneid' and got[i][1].endswith('’') and got[i+1][1].startswith('‘'):
            got[i] = (got[i][0], got[i][1][:-1].rstrip()); got[i+1] = (got[i+1][0], got[i+1][1][1:])
    return got

def main():
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    if not args or args[0] == 'works':
        for w, (p, e) in WORKS.items(): print(f'{w:15} {e}')
        return
    work, rng = args
    a, _, b = rng.partition('-')
    if b and b.count('.') < a.count('.'): b = '.'.join(a.split('.')[:a.count('.') - b.count('.')] + [b])
    got = select(work, a, b or None)
    if not got: sys.exit(f'nothing found for {work} {rng}')
    for r, s in got: print(f'{r}\t{s}')
    if '--print' in sys.argv: return
    f = OUT / f'{work}.txt'; head = f'# {WORKS[work][1]}'
    old = {}
    if f.exists():
        for l in f.read_text(encoding='utf-8').splitlines():
            if '\t' in l: r, s = l.split('\t', 1); old[r] = s
    for r, s in got: old.setdefault(r, s)       # never overwrites a line already corrected by hand
    f.write_text('\n'.join([head] + [f'{r}\t{old[r]}' for r in sorted(old, key=lambda r: key(r))]) + '\n', encoding='utf-8', newline='\n')
    print(f'-> {f.name}: {len(old)} lines')
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); main()

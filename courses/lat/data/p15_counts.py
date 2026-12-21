# data/p15_counts.py: word and distinct-form counts of the prose set texts (used in lat.p.study and its check)
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import text, strip, wordcount

def secs(name, refs):
    t = text(name); return ' '.join(t[r] for r in refs)
def forms(s): return re.findall(r"[a-z]+", strip(s))
def stats(s):
    f = forms(s); d = set(f); once = sum(1 for w in d if f.count(w) == 1)
    return wordcount(s), len(f), len(d), once
def rng(a, b): return [str(i) for i in range(a, b + 1)]
if __name__ == '__main__':
    r = text('roscius')
    print('G1', stats(secs('roscius', rng(5, 29))))
    g2 = rng(29, 32) + rng(37, 57)
    print('G2', stats(secs('roscius', g2)))
    t = text('nepos-hannibal'); print(sorted(t)[:6], len(t))
    print('nepos', stats(' '.join(t.values())))

def roscius_g1():
    t = text('roscius'); s29 = t['29']; cut = s29.index('tradiderunt') + len('tradiderunt')
    return {**{str(i): t[str(i)] for i in range(5, 29)}, '29': s29[:cut]}
def roscius_g2():
    t = text('roscius'); s29 = t['29']; a = s29.index('quid primum')
    d = {'29': s29[a:]}; d.update({str(i): t[str(i)] for i in list(range(30, 33)) + list(range(37, 58))})
    # section 32 ends iuguletis aut condemnetis? (checked below)
    return d
def nepos(a, b):
    t = text('nepos-hannibal'); return {k: v for k, v in t.items() if a <= int(k.split('.')[0]) <= b}

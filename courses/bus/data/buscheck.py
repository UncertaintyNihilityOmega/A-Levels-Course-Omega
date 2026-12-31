"""Shared checks for Business chapters. Use from checks/<id>.py:

    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'))
    from buscheck import Chapter, eq, up, money, pct
    c = Chapter('bus.breakeven')
    be = up(4800 / (20 - 8)); eq('LC break-even', be, 400); c.has('400 candles', money(be * 20))
    c.marks()          # AO tokens against the tariffs, 'The mark' lines, model-answer lengths, quiz size
    c.done()           # prints ok (or lists every problem and exits 1)

What marks() checks
 - Every question 'Q: [n marks]' in a :::try and every ':::eg ... (n marks)' whose answer has AO tokens.
   n = 1, 2, 3, 5, 8: the number of [AO1] [AO2] [AO3] tokens equals the tariff in FACTS.md (one token per mark).
   n = 12, 20: a line '**The mark:** AO1 2 · AO2 2 · AO3 2 · AO4 6 = 12.' that adds up and stays inside the tariff.
   A question with parts '(a) … [2]', '(b) … [3]' is checked against the sum of the parts' tariffs.
 - Model answers are written in blockquotes ('> …'); their length must fit the exam time (LEN below).
 - 'Spot the error' examples and answers with calculation marks only ([M1] [A1] [B1]) are skipped.
"""
import re, os, sys, math
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TARIFF = {1: (1, 0, 0, 0), 2: (2, 0, 0, 0), 3: (1, 2, 0, 0), 5: (1, 2, 2, 0), 8: (2, 2, 4, 0), 12: (2, 2, 2, 6), 20: (3, 2, 8, 7)}
LEN = {3: (30, 80), 5: (70, 130), 8: (130, 270), 12: (260, 430), 20: (500, 780)}
PROBLEMS = []

def bad(msg): PROBLEMS.append(msg)
def eq(label, got, want, tol=1e-6):
    if not math.isclose(got, want, rel_tol=0, abs_tol=tol): bad(f'{label}: computed {got}, chapter says {want}')
def up(x): return math.ceil(x - 1e-9)                      # break-even output rounds up
def dp(x, n): return math.floor(abs(x) * 10**n + 0.5 + 1e-9) / 10**n * (1 if x >= 0 else -1)   # round half up
def money(x, n=None):
    n = (0 if abs(x - round(x)) < 1e-9 else 2) if n is None else n
    return ('−' if x < 0 else '') + f'${abs(dp(x, n)):,.{n}f}'
def pct(x, n=1): return ('−' if x < 0 else '') + f'{abs(dp(x, n)):.{n}f}%'
def num(x, n=0): return ('−' if x < 0 else '') + f'{abs(dp(x, n)):,.{n}f}'
def words(s):
    s = re.sub(r'\[(AO|L|M|A|B)\d?[^\]]*\]', '', s); s = re.sub(r'\*\*|\[|\]\(#[^)]*\)|^> ?', '', s, flags=re.M)
    return len(re.findall(r"[A-Za-z0-9$][\w$%.,'’–-]*", s))
def tokens(s):
    t = [0, 0, 0, 0]
    for g in re.findall(r'\[((?:AO\d ?)+)\]', s):
        for d in re.findall(r'AO(\d)', g): t[int(d) - 1] += 1
    return tuple(t)

class Chapter:
    def __init__(self, id):
        self.id = id; self.t = open(os.path.join(HERE, 'chapters', id + '.md'), encoding='utf8').read(); self.n = 0
        self.plain = self.t.replace('**', '').replace('\u00a0', ' ')
    def has(self, *ss):
        for s in ss:
            if s not in self.plain: bad(f'not in the text: {s!r}')
    def lacks(self, *ss):
        for s in ss:
            if s in self.plain: bad(f'should not be in the text: {s!r}')
    def items(self):
        """(label, marks or None, question, answer) for every try question and worked example"""
        out = []
        for m in re.finditer(r'^:::(try|eg)([^\n]*)\n(.*?)^:::\s*$', self.t, re.S | re.M):
            kind, title, body = m.groups()
            if kind == 'eg':
                k = re.search(r'\((\d+) marks?\)', title); out.append((title.strip(), int(k[1]) if k else None, title, body)); continue
            for q in re.split(r'^Q: ', body, flags=re.M)[1:]:
                a = re.split(r'^A: ?', q, maxsplit=1, flags=re.M)
                k = re.match(r'\[(\d+) marks?\]', a[0]); out.append((a[0][:60].replace('\n', ' '), int(k[1]) if k else None, a[0], a[1] if len(a) > 1 else ''))
        return out
    def marks(self, lengths=True):
        full = 0
        for lab, n, q, a in self.items():
            if n is None or lab.startswith('Spot the error'): continue
            parts = [int(x) for x in re.findall(r'\[(\d+)\]', q)] or [n]
            if sum(parts) != n: bad(f'{lab}: parts add up to {sum(parts)}, not {n}')
            for p in parts:
                if p not in TARIFF and not re.search(r'\[(M|A|B)\d', a): bad(f'{lab}: {p} marks is not a real question size')
            marks = re.findall(r'\*\*The mark:\*\* AO1 (\d) · AO2 (\d) · AO3 (\d) · AO4 (\d) = (\d+)', a)
            if any(p >= 12 for p in parts):
                if not marks: bad(f'{lab}: no "The mark" line'); continue
                big = max(parts)
                for r in marks:
                    v = [int(x) for x in r]
                    if sum(v[:4]) != v[4] or any(x > y for x, y in zip(v, TARIFF[big])): bad(f'{lab}: The mark {v} does not fit {TARIFF[big]}')
                if tokens(a)[3] == 0: bad(f'{lab}: no [AO4] token')
                full += 1
            else:
                t = tokens(a)
                if sum(t) and not re.search(r'\[(M|A|B)\d', a):
                    want = tuple(sum(TARIFF[p][i] for p in parts if p in TARIFF) for i in range(4))
                    if t != want: bad(f'{lab}: tokens {t}, tariff {want}')
            quote = '\n'.join(l for l in a.split('\n') if l.startswith('>'))
            if lengths and quote and len(parts) == 1 and n in LEN:
                w = words(quote); lo, hi = LEN[n]
                if not lo <= w <= hi: bad(f'{lab}: model answer {w} words, should be {lo}–{hi}')
        self.n = full
    def done(self):
        if PROBLEMS:
            print('\n'.join('PROBLEM ' + p for p in PROBLEMS)); sys.exit(1)
        print('ok')

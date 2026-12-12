# data/ita-card-build.py: writes widgets/ita-card.js from data/ita-card-template.js and the twelve cards of chapters/ita.sp.card.md.
# Run from the course folder: py data/ita-card-build.py   (checks/ita.sp.card.py recomputes the same parse and compares)
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
root = Path(__file__).resolve().parent.parent
T = (root / 'chapters' / 'ita.sp.card.md').read_text(encoding='utf-8')
cards = []
for b in re.split(r"\n(?=> \*\*Carta \d+ ·)", T)[1:]:
    lines = [l[2:] if l.startswith('> ') else l[1:] for l in b.split('\n') if l.startswith('>')]
    txt = '\n'.join(lines)
    m = re.match(r"\*\*Carta (\d+) · Tema (\d): (.*?) · (.*?)\*\*", txt)
    c = {'n': int(m.group(1)), 'theme': int(m.group(2)), 'themeName': m.group(3), 'sub': m.group(4)}
    for L in 'AB':
        mm = re.search(rf"\*\*{L}\.\*\* «(.*?)»\nDa considerare: • (.*?); • (.*?)\.", txt)
        q = re.search(rf"\*Teacher-examiner, statement {L}:\* 1\. (.*?\?) 2\. (.*?\?)\n", txt + '\n')
        c[L] = {'text': mm.group(1), 'points': [mm.group(2), mm.group(3)], 'q': [q.group(1), q.group(2)]}
    p2 = re.search(r"\*Part 2 \(broadening\):\* 1\. (.*?\?) 2\. (.*?\?) 3\. (.*?\?) 4\. (.*?\?)(\n|$)", txt)
    c['part2'] = [p2.group(i) for i in range(1, 5)]
    cards.append(c)
assert [c['n'] for c in cards] == list(range(1, 13))
tpl = (root / 'data' / 'ita-card-template.js').read_text(encoding='utf-8')
out = re.sub(r"/\*CARDS\*/.*?/\*END\*/", lambda m: '/*CARDS*/' + json.dumps(cards, ensure_ascii=False) + '/*END*/', tpl, count=1, flags=re.S)
(root / 'widgets' / 'ita-card.js').write_text(out, encoding='utf-8')
print('wrote widgets/ita-card.js with', len(cards), 'cards,', len(out), 'bytes')

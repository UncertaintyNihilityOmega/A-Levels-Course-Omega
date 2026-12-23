"""data/p25_lucretius_rest.py (package P25): saves the lines of De Rerum Natura 1 that are not set in Latin
(225-796, read in English, and 921-950, the honey on the cup) to data/texts/lucretius-rest.txt, so that
checks/lat.v.lucretius1.py and lucretius3.py can verify every quotation of them word for word.
The set lines 1-224 stay in data/texts/lucretius.txt, which this script never touches."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
out = ['# Lucretius, De Rerum Natura 1.225-796 and 1.921-950 (not set in Latin); Perseus text, quoted briefly in lat.v.lucretius1 and lucretius3']
for ref in ('1.225-796', '1.921-950'):
    r = subprocess.run([sys.executable, str(ROOT / 'data' / 'fetch.py'), 'lucretius', ref, '--print'], capture_output=True, text=True, encoding='utf-8', check=True)
    out += [l for l in r.stdout.splitlines() if '\t' in l]
(ROOT / 'data' / 'texts' / 'lucretius-rest.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(len(out) - 1, 'lines saved')

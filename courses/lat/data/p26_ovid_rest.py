"""data/p26_ovid_rest.py (package P26): saves the lines of Ovid's Metamorphoses that P26 quotes but that are not set
in Latin (7.228-865, read in English, and the opening 1.1-4) to data/texts/ovid-rest.txt, so that
checks/lat.v.ovid1.py to ovid3.py can verify every quotation word for word.
The set lines 7.1-227 stay in data/texts/met.txt, which this script never touches."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
out = ['# Ovid, Metamorphoses 1.1-4 and 7.228-865 (not set in Latin); Magnus 1892 (Perseus), quoted briefly in lat.v.ovid1 to ovid3']
for ref in ('1.1-4', '7.228-865'):
    r = subprocess.run([sys.executable, str(ROOT / 'data' / 'fetch.py'), 'met', ref, '--print'], capture_output=True, text=True, encoding='utf-8', check=True)
    out += [l for l in r.stdout.splitlines() if '\t' in l]
(ROOT / 'data' / 'texts' / 'ovid-rest.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(len(out) - 1, 'lines saved')

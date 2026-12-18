"""data/lat_scan_build.py: builds data/lat-scan.json and widgets/lat-scan.js from data/lat-scan.tpl.js.
  py data/lat_scan_build.py     (run it again after editing the lines in data/lat_scan_lines.py, the items here or the template)
Every line is scanned by rule (data/lat_scan_lib.py) and checked against data/texts (data/lat_scan_lines.py); the widget stores the result, with a reason for every syllable."""
import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
import lat_scan_lines as R
sys.stdout.reconfigure(encoding='utf-8')

# item id -> (reference shown, [line ids], our translation, note)
ITEMS = {
 'a45': ('Virgil, Aeneid 4.5', ['h3'], 'and his words; and anxiety gives no peaceful rest to her limbs.', ''),
 'a417': ('Virgil, Aeneid 4.17', ['h4'], 'after her first love, cheated by death, had failed her.', 'Dido is speaking to her sister Anna.'),
 'a44': ('Virgil, Aeneid 4.4', ['h2'], 'the honour of his race; his looks stay fixed in her heart.', ''),
 'a43': ('Virgil, Aeneid 4.3', ['h1'], 'The man’s great courage keeps coming back to her mind, and so does …', ''),
 'a418': ('Virgil, Aeneid 4.18', ['h5'], 'if I had not been sick of the marriage bed and the wedding torch,', 'Dido is speaking to her sister Anna.'),
 'a419': ('Virgil, Aeneid 4.19', ['h6'], 'perhaps I could have given way to this one fault.', 'Dido is speaking to her sister Anna. The fault is her love for Aeneas.'),
 'a416': ('Virgil, Aeneid 4.16', ['h7'], 'that I did not wish to join myself to anyone in the bond of marriage,', 'The line has four spondees in its first five feet.'),
 'm720': ('Ovid, Metamorphoses 7.20', ['h8'], 'My mind urges one thing: I see the better course and approve it,', 'Medea is speaking. The next line says what she does instead.'),
 'a49': ('Virgil, Aeneid 4.9', ['e4'], 'Anna, sister, what dreams frighten me and keep me anxious!', 'One elision: -am of suspensam before insomnia.'),
 'a412': ('Virgil, Aeneid 4.12', ['e3'], 'I do believe, and it is no empty belief, that he is of the race of the gods.', 'One elision: -o of credo before equidem.'),
 'a21': ('Virgil, Aeneid 2.1', ['e2'], 'They all fell silent and held their faces turned towards him.', 'Two elisions.'),
 'a13': ('Virgil, Aeneid 1.3', ['e1'], 'to its shores, a man much tossed about on land and on the deep.', 'Two syllables are elided, side by side: -tum and -le.'),
 'a379': ('Virgil, Aeneid 4.379', ['n1'], 'Of course! That is a task for the gods above, that is the care that disturbs their peace.', 'ea is two short syllables, and the line has no spondee at all. Dido is speaking to Aeneas.'),
 # pairs of hexameters
 'p_a41': ('Virgil, Aeneid 4.1–2', ['w3', 'w4'], 'But the queen, long since wounded by heavy care, feeds the wound in her veins and is consumed by a hidden fire.', 'The first line of Book 4: Dido has fallen in love.'),
 'p_a43': ('Virgil, Aeneid 4.3–4', ['h1', 'h2'], 'The man’s great courage and the great honour of his race keep coming back to her mind.', ''),
 'p_a44': ('Virgil, Aeneid 4.4–5', ['h2', 'h3'], 'the honour of his race; his looks stay fixed in her heart, and his words, and anxiety gives no peaceful rest to her limbs.', ''),
 'p_a417': ('Virgil, Aeneid 4.17–18', ['h4', 'h5'], 'after her first love, cheated by death, had failed her; if I had not been sick of the marriage bed and the wedding torch,', 'Dido is speaking to her sister Anna.'),
 'p_m720': ('Ovid, Metamorphoses 7.20–21', ['h8', 'h9'], 'My mind urges one thing: I see the better course and approve it; I follow the worse. Why, royal maiden, (do you) … a stranger?', 'Medea is speaking. Her words sum up the whole story.'),
 'p_m8229': ('Ovid, Metamorphoses 8.229–230', ['w5', 'w6'], 'and his lips, shouting his father’s name, are caught by the blue water, which took its name from him.', 'Icarus falls into the sea that is called after him.'),
 # elegiac couplets
 'c_tib1': ('Tibullus 1.2.1–2', ['c1a', 'c1b'], 'Add pure wine and soothe new pains with wine, so that sleep may take hold of my tired, defeated eyes.', 'The poet is speaking to a slave at a party.'),
 'c_tib3': ('Tibullus 1.2.3–4', ['c2a', 'c2b'], 'And let no one wake a man whose temples the wine has struck, while his unhappy love lies at rest.', 'The hexameter has four spondees in its first five feet.'),
 'c_ars': ('Ovid, Ars Amatoria 2.107–108', ['c3a', 'c3b'], 'Let all wrong be far off; to be loved, be lovable: neither looks nor beauty alone will give you that.', 'Neither line has a single spondee.'),
 'c_tr15': ('Ovid, Tristia 1.9.5–6', ['c4a', 'c4b'], 'While you are safe, you will count many friends; if the times turn cloudy, you will be alone.', ''),
 'c_tr34': ('Ovid, Tristia 3.4.25–26', ['c5a', 'c5b'], 'Believe me, he who has lived hidden has lived well, and everyone ought to stay within his own fortune.', 'In the first line, mihi is long at its end here (the metre decides).'),
 'c_am': ('Ovid, Amores 1.9.3–4', ['c6a', 'c6b'], 'The age that is fit for war suits Venus too. An old soldier is a disgrace, and an old man’s love is a disgrace.', 'est after a vowel loses its e.'),
 'c_tr19': ('Ovid, Tristia 1.9.9–10', ['c7a', 'c7b'], 'Ants do not march to empty granaries; no friend will go to riches that are lost.', ''),
 'c_tr17': ('Ovid, Tristia 1.9.7\u20138', ['c8a', 'c8b'], 'You see how doves come to a bright house; a dirty tower takes in no birds.', ''),
 'c_am56': ('Ovid, Amores 1.9.5\u20136', ['a56a', 'a56b'], 'The qualities that commanders look for in a brave soldier, a pretty girl looks for in a man who is her companion.', ''),
 'c_fasti99': ('Ovid, Fasti 2.99\u2013100', ['f3', 'f4'], 'For the helmsman stood with his sword drawn, and the rest of the crew, his accomplices, with weapons in their hands.', 'cetera(que) is elided before armata.'),
 'c_fasti': ('Ovid, Fasti 2.83–84', ['f1', 'f2'], 'What sea does not know, what land is ignorant of Arion? By his song he held the running waters.', 'The first couplet of the exam-length passage in the unseen chapter.'),
 'm_a379': None,
}
del ITEMS['m_a379']
SETS = {
 'hex1': ['a417', 'a45', 'a44', 'a43', 'a418', 'a419', 'a416', 'm720', 'a49', 'a412', 'a21', 'a13'],
 'hex2': ['p_a41', 'p_a43', 'p_a44', 'p_a417', 'p_m720', 'p_m8229'],
 'pent': ['c_tib1', 'c_tib3', 'c_ars', 'c_tr15', 'c_tr34', 'c_am', 'c_tr19', 'c_tr17', 'c_am56', 'c_fasti', 'c_fasti99'],
 'met': ['p_a41', 'p_a43', 'p_a417', 'p_m720', 'c_tib1', 'c_tib3', 'a379', 'a416'],
}
SET_TITLES = {'hex1': 'single hexameters, 6 feet each', 'hex2': 'two hexameters, 12 feet and a mark', 'pent': 'elegiac couplets, 12 feet and a mark',
              'met': 'lines of the set texts for Papers 3 and 4', 'all': 'every line'}
SETS['all'] = list(dict.fromkeys(SETS['hex1'] + SETS['hex2'] + SETS['pent'] + SETS['met']))

lines = {}
scans = R.verify()
used = {lid for v in ITEMS.values() for lid in v[1]}
for lid in sorted(used):
    L = scans[lid]; work, ref, mac, metre = R.LINES[lid]
    la = R.line_text(work, ref).strip().strip('‘’“”')
    lines[lid] = dict(la=la, metre=metre,
        syl=[dict(t=s['t'], w=s['w'], why=s['why'], foot=s['foot'], kind=s['kind']) for s in L.syl],
        el=[dict(t=e['t'], why=e['why'], after=e['after'], prodel=bool(e['prodel'])) for e in L.el],
        seq=[[a, b] for a, b in L.seq])
    n = len(L.syl); assert (metre == 'hex' and 12 <= n <= 17) or (metre == 'pent' and 12 <= n <= 14), (lid, n)
items = {k: dict(id=k, ref=v[0], lines=v[1], nat=v[2], note=v[3]) for k, v in ITEMS.items()}
for z, ids in SETS.items():
    for i in ids: assert i in items, (z, i)
for z in ('hex1', 'hex2', 'pent', 'met'):
    assert 6 <= len(SETS[z]) <= 12, (z, len(SETS[z]))
for k, v in items.items(): assert len(v['lines']) in (1, 2), k
assert all(len(items[i]['lines']) == 1 for i in SETS['hex1'])
assert all(len(items[i]['lines']) == 2 for i in SETS['hex2'] + SETS['pent'])
data = {'items': items, 'lines': lines, 'sets': SETS, 'setTitles': SET_TITLES}
(ROOT / 'data' / 'lat-scan.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
tpl = (ROOT / 'data' / 'lat-scan.tpl.js').read_text(encoding='utf-8')
js = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
head = '/* widgets/lat-scan.js: GENERATED by data/lat_scan_build.py from data/lat-scan.tpl.js and data/lat-scan.json. Edit the template or the build script, not this file. */\n'
(ROOT / 'widgets' / 'lat-scan.js').write_text(head + js, encoding='utf-8')
print({k: len(v) for k, v in SETS.items()}, len(lines), 'lines', len(head + js), 'bytes')

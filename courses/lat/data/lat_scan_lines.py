"""data/lat_scan_lines.py: every scanned line of P11 (chapters lat.s.scansion and lat.s.unseenverse, widget lat-scan).
Each entry: id -> (work, reference in data/texts/<work>.txt, the line with macrons on every long-by-nature vowel, metre).
verify() checks that the plain line is the line in data/texts and that it scans (data/lat_scan_lib.py)."""
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import text, _norm
from lat_scan_lib import scan_line, plain

LINES = {
 # worked lines
 'w1': ('aeneid', '1.1', 'arma virumque canō Trōiae quī prīmus ab ōrīs', 'hex'),
 'w2': ('aeneid', '1.33', 'tantae mōlis erat Rōmānam condere gentem', 'hex'),
 'w3': ('aeneid', '4.1', 'at rēgīna gravī iamdūdum saucia cūrā', 'hex'),
 'w4': ('aeneid', '4.2', 'vulnus alit vēnīs, et caecō carpitur ignī', 'hex'),
 'w5': ('met', '8.229', 'ōraque caeruleā patrium clāmantia nōmen', 'hex'),
 'w6': ('met', '8.230', 'excipiuntur aquā: quae nōmen traxit ab illō', 'hex'),
 # elision, est, ea
 'e1': ('aeneid', '1.3', 'lītora, multum ille et terrīs iactātus et altō', 'hex'),
 'e2': ('aeneid', '2.1', 'conticuēre omnēs, intentīque ōra tenēbant', 'hex'),
 'e3': ('aeneid', '4.12', 'crēdō equidem, nec vāna fidēs, genus esse deōrum', 'hex'),
 'e4': ('aeneid', '4.9', 'Anna soror, quae mē suspensam īnsomnia terrent', 'hex'),
 'n1': ('aeneid', '4.379', 'scīlicet is superīs labor est, ea cūra quiētōs', 'hex'),
 'n2': ('aeneid', '4.380', 'sollicitat. neque tē teneō, neque dicta refellō', 'hex'),
 'h11': ('aeneid', '4.15', 'sī mihi nōn animō fīxum immōtumque sedēret', 'hex'),
 'p1': ('met', '8.201', 'imposita est, geminās opifex lībrāvit in ālās', 'hex'),
 # practice hexameters
 'h1': ('aeneid', '4.3', 'multa virī virtūs animō, multusque recursat', 'hex'),
 'h2': ('aeneid', '4.4', 'gentis honōs: haerent infīxī pectore vultūs', 'hex'),
 'h3': ('aeneid', '4.5', 'verbaque, nec placidam membrīs dat cūra quiētem', 'hex'),
 'h4': ('aeneid', '4.17', 'postquam prīmus amor dēceptam morte fefellit', 'hex'),
 'h5': ('aeneid', '4.18', 'sī nōn pertaesum thalamī taedaeque fuisset', 'hex'),
 'h6': ('aeneid', '4.19', 'huic ūnī forsan potuī succumbere culpae', 'hex'),
 'h7': ('aeneid', '4.16', 'nē cui mē vinclō vellem sociāre iugālī', 'hex'),
 'h8': ('met', '7.20', 'mēns aliud suādet. videō meliōra probōque', 'hex'),
 'h9': ('met', '7.21', 'dēteriōra sequor. quid in hospite, rēgia virgō', 'hex'),
 'h10': ('tibullus', '1.2.5', 'nam posita est nostrae custōdia saeva puellae', 'hex'),
 # couplets: hexameter, then pentameter
 'c1a': ('tibullus', '1.2.1', 'adde merum vīnōque novōs conpēsce dolōrēs', 'hex'),
 'c1b': ('tibullus', '1.2.2', 'occupet ut fessī lūmina victa sopor', 'pent'),
 'c2a': ('tibullus', '1.2.3', 'neu quisquam multō percussum tempora Bacchō', 'hex'),
 'c2b': ('tibullus', '1.2.4', 'excitet, infēlix dum requiēscit amor', 'pent'),
 'c3a': ('ars', '2.107', 'sit procul omne nefās; ut amēris, amābilis estō', 'hex'),
 'c3b': ('ars', '2.108', 'quod tibi nōn faciēs sōlave forma dabit', 'pent'),
 'c4a': ('tristia', '1.9.5', 'dōnec eris sospes, multōs numerābis amīcōs', 'hex'),
 'c4b': ('tristia', '1.9.6', 'tempora sī fuerint nūbila, sōlus eris', 'pent'),
 'c5a': ('tristia', '3.4.25', 'crēde mihī, bene quī latuit bene vīxit, et intrā', 'hex'),
 'c5b': ('tristia', '3.4.26', 'fortūnam dēbet quisque manēre suam', 'pent'),
 'c6a': ('amores', '1.9.3', 'quae bellō est habilis, Venerī quoque convenit aetās', 'hex'),
 'c6b': ('amores', '1.9.4', 'turpe senex mīles, turpe senīlis amor', 'pent'),
 'c7a': ('tristia', '1.9.9', 'horrea formīcae tendunt ad inānia numquam', 'hex'),
 'c7b': ('tristia', '1.9.10', 'nullus ad āmissās ībit amīcus opēs', 'pent'),
 'c8a': ('tristia', '1.9.7', 'aspicis, ut veniant ad candida tecta columbae', 'hex'),
 'c8b': ('tristia', '1.9.8', 'accipiat nullās sordida turris avēs', 'pent'),
 'a56a': ('amores', '1.9.5', 'quōs petiēre ducēs animōs in mīlite fortī', 'hex'),
 'a56b': ('amores', '1.9.6', 'hōs petit in sociō bella puella virō', 'pent'),
 'f3': ('fasti', '2.99', 'namque gubernātor dēstrictō constitit ēnse', 'hex'),
 'f4': ('fasti', '2.100', 'cēteraque armātā cōnscia turba manū', 'pent'),
 'f1': ('fasti', '2.83', 'quod mare nōn nōvit, quae nescit Arīona tellūs', 'hex'),
 'f2': ('fasti', '2.84', 'carmine currentēs ille tenēbat aquās', 'pent'),
}
def line_text(work, ref): return text(work)[ref]
def source_ok(i):
    work, ref, mac, metre = LINES[i]
    src = _norm(line_text(work, ref)); mine = _norm(plain(mac))
    return src == mine

def scanned(i):
    work, ref, mac, metre = LINES[i]
    m = mac
    return scan_line(m, metre)

def verify():
    out = {}
    for i in LINES:
        assert source_ok(i), f'{i}: not the line in data/texts: {LINES[i][2]!r} vs {line_text(LINES[i][0], LINES[i][1])!r}'
        out[i] = scanned(i)
    return out

if __name__ == '__main__':
    import io
    sys.stdout.reconfigure(encoding='utf-8')
    for i, L in verify().items() if True else []:
        print(f'{i:4} {L.pattern:6} {L.caesura:15} {L.marked}')

# checks/ita.f.past.py: rebuilds the participles, helper verbs, agreement and imperfetto tables from rules and adds up the marks.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.f.past.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(s):
    ok(f"text not found in chapter: {s!r}", s in T)

PERSONS = ["io", "tu", "lui / lei", "noi", "voi", "loro"]
AVERE = ["ho", "hai", "ha", "abbiamo", "avete", "hanno"]
ESSERE = ["sono", "sei", "è", "siamo", "siete", "sono"]
PRON = ["mi", "ti", "si", "ci", "vi", "si"]

# ---------- participles ----------
IRR = {"fare": "fatto", "dire": "detto", "prendere": "preso", "mettere": "messo", "vedere": "visto", "scrivere": "scritto", "leggere": "letto",
       "aprire": "aperto", "chiudere": "chiuso", "bere": "bevuto", "perdere": "perso", "scegliere": "scelto", "rispondere": "risposto",
       "chiedere": "chiesto", "decidere": "deciso", "offrire": "offerto", "vivere": "vissuto", "conoscere": "conosciuto", "essere": "stato",
       "venire": "venuto", "nascere": "nato", "morire": "morto", "rimanere": "rimasto", "succedere": "successo"}
ESS = {"essere", "venire", "nascere", "morire", "rimanere", "succedere", "andare", "arrivare", "partire", "entrare", "uscire", "tornare", "salire", "scendere", "cadere", "diventare", "stare", "restare"}
def participle(inf):
    if inf in IRR: return IRR[inf]
    return inf[:-3] + {"are": "ato", "ere": "uto", "ire": "ito"}[inf[-3:]]
for v, p in [("parlare", "parlato"), ("credere", "creduto"), ("dormire", "dormito"), ("finire", "finito"), ("avere", "avuto"), ("sapere", "saputo")]:
    ok(f"participle {v}", participle(v) == p)
    has(f"| {v} |" if False else f"| {p} |")
GLOSS = {"fare": "done, made", "dire": "said", "prendere": "taken", "mettere": "put", "vedere": "seen", "scrivere": "written", "leggere": "read", "aprire": "opened",
         "chiudere": "closed", "bere": "drunk", "perdere": "lost", "scegliere": "chosen", "rispondere": "answered", "chiedere": "asked", "decidere": "decided",
         "offrire": "offered", "vivere": "lived", "conoscere": "known, met", "essere": "been", "venire": "come", "nascere": "born", "morire": "died",
         "rimanere": "stayed, remained", "succedere": "happened"}
for v, p in IRR.items():
    helper = "essere" if v in ESS else "avere"
    has(f"| {v} | {p} | {GLOSS[v]} | {helper} |")
ok("24 irregular participles listed", len(IRR) == 24)
ok("-ato -uto -ito rule", [participle(v) for v in ["mangiare", "vendere", "capire", "cercare"]] == ["mangiato", "venduto", "capito", "cercato"])

# ---------- passato prossimo table ----------
def agree(p, g, pl):
    return p[:-1] + (("e" if g == "f" else "i") if pl else ("a" if g == "f" else "o"))
def pp_avere(inf):
    return [a + " " + participle(inf) for a in AVERE]
def pp_essere(inf, refl=False):
    out = []
    for i, a in enumerate(ESSERE):
        pl = i >= 3
        m, f = agree(participle(inf), "m", pl), agree(participle(inf), "f", pl)
        pre = PRON[i] + " " if refl else ""
        out.append(f"{pre}{a} {m} / {f}")
    return out
cols = [pp_avere("parlare"), pp_essere("andare"), pp_essere("alzare", True)]
cols[2] = [c.replace("alzato", "alzato").replace("alzata", "alzata") for c in cols[2]]
for i, p in enumerate(PERSONS):
    has("| " + p + " | " + " | ".join(c[i] for c in cols) + " |")
ok("agreement forms", [agree("andato", "f", False), agree("andato", "m", True), agree("andato", "f", True)] == ["andata", "andati", "andate"])
ok("sposarsi plural masc", pp_essere("sposare", True)[5] == "si sono sposati / sposate")

# eg: Marta e andata, si sono sposati, l'ho vista
for s in ["**Marta è andata a Roma ieri.**", "**I miei genitori si sono sposati nel 1990.**", "**Hai visto Anna? Sì, l'ho vista.**"]:
    has(s)
ok("l'ho vista: la = feminine singular", agree(participle("vedere"), "f", False) == "visto"[:-1] + "a")
for s in ["Non ho mangiato", "Non sono andato", "Ho già mangiato", "Non ho ancora mangiato", "Non sono mai stato a Roma", "È appena arrivata", "Ho dovuto studiare", "Marta si è lavata le mani"]:
    has(s)

# ---------- imperfetto ----------
def imperfetto(inf):
    if inf == "essere": return ["ero", "eri", "era", "eravamo", "eravate", "erano"]
    irr = {"fare": "facev", "dire": "dicev", "bere": "bevev"}
    th = {"are": "av", "ere": "ev", "ire": "iv"}[inf[-3:]]
    stem = irr[inf] if inf in irr else inf[:-3] + th
    ends = ["o", "i", "a", "amo", "ate", "ano"]
    if inf in irr:
        return [stem + e for e in ends]
    ends = ["o", "i", "a", "amo", "ate", "ano"]
    return [stem + e for e in ends]
cols = [imperfetto(v) for v in ["parlare", "credere", "dormire", "essere", "fare"]]
for i, p in enumerate(PERSONS):
    has("| " + p + " | " + " | ".join(c[i] for c in cols) + " |")
ok("imperfetto: ero avevo facevo dicevo bevevo", [imperfetto("essere")[0], imperfetto("avere")[0], imperfetto("fare")[0], imperfetto("dire")[0], imperfetto("bere")[0]] == ["ero", "avevo", "facevo", "dicevo", "bevevo"])
ok("imperfetto: avevo andavo stavo davo finivo", [imperfetto(v)[0] for v in ["avere", "andare", "stare", "dare", "finire"]] == ["avevo", "andavo", "stavo", "davo", "finivo"])
ok("cercavo pagavo mangiavo", [imperfetto(v)[0] for v in ["cercare", "pagare", "mangiare"]] == ["cercavo", "pagavo", "mangiavo"])
for s in ["facevo, dicevo, bevevo, traducevo", "cercavo, pagavo", "mangiavo", "Dormivo quando è suonato il telefono.", "Stavo uscendo quando è arrivata Marta.", "Mentre io studiavo, mio fratello giocava."]:
    has(s)
ok("imperfetto noi / loro of exercises", [imperfetto("parlare")[3], imperfetto("credere")[3], imperfetto("dormire")[3], imperfetto("essere")[3], imperfetto("cercare")[3]] == ["parlavamo", "credevamo", "dormivamo", "eravamo", "cercavamo"])
ok("exercise answers io/tu/noi/loro/lui/voi", [imperfetto("essere")[0], imperfetto("avere")[1], imperfetto("fare")[3], imperfetto("bere")[5], imperfetto("dire")[2], imperfetto("andare")[4]] == ["ero", "avevi", "facevamo", "bevevano", "diceva", "andavate"])

# narrated memory: helper and participle of each passato prossimo in the text
for s in ["ho visto arrivare", "ho gridato", "sono usciti", "abbiamo fatto", "è stato"]:
    has(f"| *{s}*" if False else s)
ok("gridare/vedere/fare take avere, uscire takes essere", "uscire" in ESS and "vedere" not in ESS and "fare" not in ESS and "gridare" not in ESS)
ok("sono usciti agrees with a masculine plural subject", agree(participle("uscire"), "m", True) == "usciti")

# helper rule used in the tries
ok("helper test", all((v in ESS) == e for v, e in [("andare", True), ("alzare", False), ("mangiare", False), ("fare", False), ("uscire", True), ("prendere", False), ("rimanere", True), ("arrivare", True)]))
ok("participles of the tries", [participle(v) for v in ["vedere", "scrivere", "aprire", "bere", "nascere"]] == ["visto", "scritto", "aperto", "bevuto", "nato"])
ok("participles of the stretch", [participle(v) for v in ["salutare", "partire", "arrivare"]] == ["salutato", "partito", "arrivato"])

# translation sections
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
rows = re.findall(r"^\| (\d{1,2}) ", T, flags=re.M)
ok("worked translations: 14 + 12 sections", [int(x) for x in rows] == list(range(1, 15)) + list(range(1, 13)))
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
src = re.search(r"\*Da bambino passavo le vacanze.*?dieci anni\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(secs[:14]).split() == src.split())
ok(f"Italian passage about 65 words (got {len(src.split())})", 55 <= len(src.split()) <= 75)
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections rebuild the model passage", model == "Quando ero piccolo abitavamo in un piccolo appartamento a Napoli. Ogni domenica mia nonna veniva a pranzo e portava un dolce. Un giorno è arrivata tardi perché pioveva e l'autobus non passava.")

# marks
blocks = re.findall(r":::try Exam practice.*?\n:::\n|:::try Stretch.*?\n:::\n", T, flags=re.S)
ok("two exam blocks", len(blocks) == 2)
total = pairs = 0
for b in blocks:
    for q in re.finditer(r"^Q: \[(\d+) marks?\].*?\n(?:H: .*\n)*A: (.*)$", b, flags=re.M):
        pairs += 1
        marks, ans = int(q.group(1)), q.group(2)
        ok(f"{marks} marks but {ans.count('(1)')} (1)s in: {ans[:60]}", ans.count("(1)") == marks)
        total += marks
ok("seven exam questions and three stretch", pairs == 10)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len(re.sub(r"[#*|:>`-]", " ", T).split())
ok(f"chapter length {words} words is 5,000-8,000", 5000 <= words <= 8000)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

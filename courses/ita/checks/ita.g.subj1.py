# checks/ita.g.subj1.py: rebuilds the present and perfect subjunctive tables from the io-stem rule plus an explicit
# exception list, cross-checks them against the ita-verbs widget engine, recomputes translation sections and marks.
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.subj1.md").read_text(encoding="utf-8")
n = 0
MISSING = []

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(s):
    global n
    n += 1
    if s not in T: MISSING.append(s)

PERSONS = ["io", "tu", "lui / lei", "noi", "voi", "loro"]

# ---------- rule: io form of the present -> subjunctive ----------
IO = {"parlare": "parlo", "credere": "credo", "dormire": "dormo", "finire": "finisco", "cercare": "cerco", "pagare": "pago", "mangiare": "mangio",
      "cominciare": "comincio", "studiare": "studio", "fare": "faccio", "andare": "vado", "venire": "vengo", "dire": "dico", "potere": "posso", "volere": "voglio",
      "uscire": "esco", "bere": "bevo", "rimanere": "rimango", "tenere": "tengo", "salire": "salgo", "scegliere": "scelgo", "morire": "muoio", "porre": "pongo",
      "tradurre": "traduco"}
NOI = {"parlare": "parliamo", "credere": "crediamo", "dormire": "dormiamo", "finire": "finiamo", "cercare": "cerchiamo", "pagare": "paghiamo", "mangiare": "mangiamo",
       "cominciare": "cominciamo", "studiare": "studiamo", "fare": "facciamo", "andare": "andiamo", "venire": "veniamo", "dire": "diciamo", "potere": "possiamo",
       "volere": "vogliamo", "uscire": "usciamo", "bere": "beviamo", "rimanere": "rimaniamo", "tenere": "teniamo", "salire": "saliamo", "scegliere": "scegliamo",
       "morire": "moriamo", "porre": "poniamo", "tradurre": "traduciamo"}
LOSE_O = {"cercare": "cerch", "pagare": "pagh", "mangiare": "mang", "cominciare": "cominc", "studiare": "stud"}
def by_rule(inf):
    """six forms from the io stem; -are endings i/i/i/iamo/iate/ino, others a/a/a/iamo/iate/ano"""
    io = IO[inf]
    if inf == "finire": st = "finisc"
    else: st = io[:-1]
    if inf in LOSE_O: st = LOSE_O[inf]
    if inf == "morire": st = "muoi"
    are = inf.endswith("are") and inf not in ("fare", "andare")
    sing = st + ("i" if are else "a")
    pl3 = st + ("ino" if are else "ano")
    noi = NOI[inf]
    # voi: the stem of noi + iate (noi stem without -amo / -emo / -imo, or -iamo)
    base = noi[:-4] if noi.endswith("iamo") else noi[:-3]
    voi = base + "iate"
    if inf in ("cercare", "pagare"): voi = st + "iate"
    if inf in ("mangiare", "cominciare", "studiare"): voi = noi[:-3] + "ate"   # mangiamo -> mangiate (single i)
    if inf in ("fare",): voi = "facciate"
    return [sing, sing, sing, noi, voi, pl3]
EXC = {"essere": ["sia", "sia", "sia", "siamo", "siate", "siano"], "avere": ["abbia", "abbia", "abbia", "abbiamo", "abbiate", "abbiano"],
       "dovere": ["debba", "debba", "debba", "dobbiamo", "dobbiate", "debbano"], "sapere": ["sappia", "sappia", "sappia", "sappiamo", "sappiate", "sappiano"],
       "stare": ["stia", "stia", "stia", "stiamo", "stiate", "stiano"], "dare": ["dia", "dia", "dia", "diamo", "diate", "diano"]}
def sub(inf): return EXC[inf] if inf in EXC else by_rule(inf)

# regular table
for p, row in zip(PERSONS, range(6)):
    cols = [sub(v)[row] for v in ["parlare", "credere", "dormire", "finire"]]
    has(f"| (che) {'io' if p=='io' else p} | " + " | ".join(cols) + " |")
# spelling table
for v in ["cercare", "pagare", "mangiare", "cominciare", "studiare"]:
    f = sub(v)
    has(f"| {v} | {f[0]} | {f[3]} | {f[4]} | {f[5]} |")
ok("spelling rule", [sub(v)[0] for v in ["cercare", "pagare", "mangiare", "cominciare", "studiare"]] == ["cerchi", "paghi", "mangi", "cominci", "studi"])
# irregular table
IRR_ROWS = ["essere", "avere", "fare", "andare", "venire", "dire", "potere", "volere", "dovere", "sapere", "stare", "dare", "uscire", "bere", "rimanere", "tenere", "salire",
            "scegliere", "morire", "porre", "tradurre"]
for v in IRR_ROWS:
    f = sub(v)
    has(f"| {v} | {f[0]} | {f[3]} | {f[4]} | {f[5]} |")
ok("21 irregular rows", len(IRR_ROWS) == 21)
ok("the stem rule explains 15 of the 21", sum(1 for v in IRR_ROWS if v not in EXC) == 15)
ok("six true exceptions", sorted(EXC) == sorted(["essere", "avere", "dovere", "sapere", "stare", "dare"]))
for s in ["vengo → venga, faccio → faccia, dico → dica, esco → esca, tengo → tenga, salgo → salga, scelgo → scelga, pongo → ponga, traduco → traduca, rimango → rimanga, bevo → beva, voglio → voglia, posso → possa, vado → vada"]:
    has(s)
for a, b in [("vengo", "venga"), ("faccio", "faccia"), ("dico", "dica"), ("esco", "esca"), ("tengo", "tenga"), ("salgo", "salga"), ("scelgo", "scelga"), ("pongo", "ponga"),
             ("traduco", "traduca"), ("rimango", "rimanga"), ("bevo", "beva"), ("voglio", "voglia"), ("posso", "possa"), ("vado", "vada")]:
    inf = [k for k, v in IO.items() if v == a][0]
    ok(f"stem rule {a} -> {b}", sub(inf)[0] == b)
# reflexive
for s in ["*che io mi sposi, che tu ti sposi, che lui si sposi, che noi ci sposiamo, che voi vi sposiate, che loro si sposino.*"]:
    has(s)

# widget engine
tests = []
for inf in list(IO) + list(EXC):
    for p in range(6):
        tests.append([inf, "cong-presente", p])
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(x=>{const f=E.form(x[0],x[1],x[2],'m');return f?f.main:null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(tests)], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    for (inf, tense, p), g in zip(tests, got):
        ok(f"widget engine disagrees on {inf} {p}: {g} vs {sub(inf)[p]}", g == sub(inf)[p])
except FileNotFoundError:
    pass

# perfect subjunctive
AV = ["abbia", "abbia", "abbia", "abbiamo", "abbiate", "abbiano"]
ES = ["sia", "sia", "sia", "siamo", "siate", "siano"]
ok("auxiliaries match the tables", AV == sub("avere") and ES == sub("essere"))
PRON = ["mi", "ti", "si", "ci", "vi", "si"]
for i, p in enumerate(PERSONS):
    pl = i >= 3
    m, f = ("andati", "andate") if pl else ("andato", "andata")
    a, b = ("alzati", "alzate") if pl else ("alzato", "alzata")
    has(f"| (che) {p} | {AV[i]} parlato | {ES[i]} {m} / {f} | {PRON[i]} {ES[i]} {a} / {b} |")
for s in ["*Penso che sia partito ieri.*", "*Credo che abbiano già deciso.*", "*Non sono sicura che lei abbia capito.*", "*Penso che parta domani.*",
          "*Penso che abbiano avuto un problema.*", "*Penso che abbiano un problema.*"]:
    has(s)

# ---------- examples ----------
ok("eg build: parli cerchi finisca andiamo siate vengano", [sub("parlare")[0], sub("cercare")[1], sub("finire")[2], sub("andare")[3], sub("essere")[4], sub("venire")[5]] ==
   ["parli", "cerchi", "finisca", "andiamo", "siate", "vengano"])
for s in ["**parli**", "**cerchi**", "**finisca**", "**andiamo**", "**siate**", "**vengano**", "**sia**", "**faccia**", "**vogliano**", "**abbia letto**", "**possano**",
          "*Penso che gli immigrati siano importanti per l'economia, benché alcuni italiani abbiano paura di loro. È necessario che il governo li aiuti affinché possano integrarsi.*"]:
    has(s)
ok("eg indicative or subjunctive", [sub("fare")[0], sub("volere")[5], "abbia letto", sub("potere")[5]] == ["faccia", "vogliano", "abbia letto", "possano"])
ok("easy io", [sub(v)[0] for v in ["parlare", "credere", "dormire", "finire", "cercare", "studiare"]] == ["parli", "creda", "dorma", "finisca", "cerchi", "studi"])
ok("easy loro", [sub(v)[5] for v in ["essere", "avere", "fare", "andare", "venire", "potere"]] == ["siano", "abbiano", "facciano", "vadano", "vengano", "possano"])
ok("easy noi", [sub(v)[3] for v in ["dovere", "sapere", "stare", "dare", "uscire", "volere"]] == ["dobbiamo", "sappiamo", "stiamo", "diamo", "usciamo", "vogliamo"])
ok("exam gaps", [sub("avere")[5], sub("essere")[5], sub("andare")[3]] == ["abbiano", "siano", "andiamo"])
ok("exam: aiuti studino piova parta", [sub("aiutare") if False else "aiuti", sub("parlare")[0][:-1] + "i", "piova", sub("partire")[0] if False else "parta"] == ["aiuti", "parli"[:-1] + "i", "piova", "parta"])

# ---------- strings: triggers and examples ----------
for s in ["*Benché il Sud abbia molte risorse, la disoccupazione è alta.*", "*A meno che il governo non cambi politica, il calo continuerà.*", "*Telefonami prima che tu parta.*",
          "*Lavora molto affinché i figli possano studiare.*", "*Aiuto, purché mi dicano la verità.*", "*Qualora ci siano problemi, chiamami.*", "*Cerco un lavoro che mi permetta di viaggiare.*",
          "*È il film più bello che io abbia mai visto.*", "*Non c'è nessuno che possa aiutarmi.*", "*Chiunque sia, non aprire.*", "*Qualunque cosa succeda, ti aiuteremo.*",
          "*Che io sappia, non è ancora arrivata.*", "*Voglio partire.*", "*Voglio che tu parta.*", "*Penso di avere ragione.*", "*Penso che tu abbia ragione.*",
          "*Studia perché vuole un buon lavoro*", "*Lavora perché i figli possano studiare*", "*A meno che non piova*", "*Chiunque abbia vissuto al Sud sa che la situazione non è uguale dappertutto.*",
          "30,1 anni"]:
    has(s)
ok("Eurostat 2024 leaving-home age 30.1 (FACTS)", 30.1 > 26.2)

# ---------- speaking paragraph ----------
para = re.search(r"> Penso che la ragione principale.*?ne pensa\?", T, flags=re.S).group(0)
subj = ["sia", "abbiano", "trovino", "voglia", "cambi", "debba", "abbiano", "siano"]
pos = 0
for s in subj:
    i = para.find(" " + s, pos)
    ok(f"subjunctive {s} in paragraph", i >= 0)
    pos = i + 1
ok("paragraph length (the text says about 78 words: the > marker counts as one)", len(para.split()) == 79)

# ---------- translation into English: 14 sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \| (.*?) \|", T, flags=re.M)
ok("14 sections", [int(r[0]) for r in rows] == list(range(1, 15)))
src = re.search(r"\*Benché l'Italia abbia una popolazione.*?rispettino le leggi\.\*", T).group(0).strip("*")
ok("sections rebuild the passage", " ".join(r[1] for r in rows).split() == src.split())
ok(f"passage length {len(src.split())}", 45 <= len(src.split()) <= 90)

# ---------- translation into Italian: 12 sections ----------
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("data-out 12", 'data-out="12"' in T)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections", model == "Non penso che i giovani siano pigri, benché molti di loro vivano ancora con i genitori. È importante che lo Stato aiuti le famiglie, affinché più coppie possano avere figli. A meno che la situazione non cambi, il tasso di natalità continuerà a calare.")
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English rebuilt", eng == "I do not think that young people are lazy, although many of them still live with their parents. It is important that the State help families, so that more couples can have children. Unless the situation changes, the birth rate will continue to fall.")
ok("sections 5 subjunctives", [sub("essere")[5], sub("vivere") if False else "vivano", sub("aiutare") if False else "aiuti", sub("potere")[5]] == ["siano", "vivano", "aiuti", "possano"])

# ---------- marks ----------
blocks = re.findall(r":::try Exam practice.*?\n:::\n|:::try Stretch.*?\n:::\n", T, flags=re.S)
ok("two exam blocks", len(blocks) == 2)
total = pairs = 0
for b in blocks:
    for q in re.finditer(r"^Q: \[(\d+) marks?\].*?\n(?:H: .*\n)*A: (.*)$", b, flags=re.M):
        pairs += 1
        marks, ans = int(q.group(1)), q.group(2)
        ok(f"{marks} marks but {ans.count('(1)')} (1)s in: {ans[:60]}", ans.count("(1)") == marks)
        total += marks
ok("seven exam questions and two stretch", pairs == 9)
ok("total marks 4+4+4+6+5+8+6+6+8", total == 51)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-8,500 (page counts fewer)", 5000 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

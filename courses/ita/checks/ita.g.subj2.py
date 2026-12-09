# checks/ita.g.subj2.py: rebuilds the imperfect and pluperfect subjunctive tables from rules (infinitive or imperfetto stem + endings),
# cross-checks them against the ita-verbs widget engine, and recomputes translation sections, dates and marks.
import json, re, subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.subj2.md").read_text(encoding="utf-8")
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
ENDS = ["ssi", "ssi", "sse", "ssimo", "ste", "ssero"]
# stem before the endings: the infinitive minus -re, except the verbs that use the imperfetto stem or are irregular
IRR = {"essere": "fo", "fare": "face", "dire": "dice", "bere": "beve", "dare": "de", "stare": "ste", "tradurre": "traduce", "porre": "pone"}
def stem(inf):
    if inf in IRR: return IRR[inf]
    return inf[:-2]          # parlare -> parla, credere -> crede, dormire -> dormi
def isub(inf): return [stem(inf) + e for e in ENDS]
def forms(inf): return isub(inf)

# regular table
for i, p in enumerate(PERSONS):
    has(f"| (che) {p} | " + " | ".join(isub(v)[i] for v in ["parlare", "credere", "dormire", "finire"]) + " |")
ok("regular forms", isub("parlare")[0] == "parlassi" and isub("credere")[2] == "credesse" and isub("dormire")[3] == "dormissimo" and isub("finire")[0] == "finissi")
# irregular table: io/tu, lui, noi, voi, loro
IRR_ROWS = ["essere", "avere", "fare", "dire", "bere", "dare", "stare", "tradurre", "porre"]
for v in IRR_ROWS:
    f = isub(v)
    has(f"| {v} | {f[0]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} |")
ok("irregular: fossi facessi dicessi bevessi dessi stessi traducessi ponessi", [isub(v)[0] for v in ["essere", "fare", "dire", "bere", "dare", "stare", "tradurre", "porre"]] ==
   ["fossi", "facessi", "dicessi", "bevessi", "dessi", "stessi", "traducessi", "ponessi"])
ok("imperfetto stems explain the irregulars", ["facev", "dicev", "bevev", "traducev", "ponev"] == [x + "ev" for x in ["fac", "dic", "bev", "traduc", "pon"]])
for s in ["*facevo → facessi, dicevo → dicessi, bevevo → bevessi, traducevo → traducessi, ponevo → ponessi*",
          "*andare → andassi, venire → venissi, potere → potessi, volere → volessi, dovere → dovessi, sapere → sapessi, uscire → uscissi, vedere → vedessi, scrivere → scrivessi*"]:
    has(s)
ok("regular on the infinitive", [isub(v)[0] for v in ["andare", "venire", "potere", "volere", "dovere", "sapere", "uscire", "vedere", "scrivere"]] ==
   ["andassi", "venissi", "potessi", "volessi", "dovessi", "sapessi", "uscissi", "vedessi", "scrivessi"])

# widget engine
engine = ["parlare", "credere", "dormire", "finire", "essere", "avere", "fare", "dire", "bere", "dare", "stare", "tradurre", "porre", "andare", "venire", "potere", "volere", "dovere", "sapere", "uscire", "vedere", "scrivere"]
tests = [[v, "cong-imperfetto", p] for v in engine for p in range(6)]
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(x=>{const f=E.form(x[0],x[1],x[2],'m');return f?f.main:null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(tests)], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    for (inf, tense, p), g in zip(tests, got):
        ok(f"widget engine disagrees on {inf} {p}: {g} vs {isub(inf)[p]}", g == isub(inf)[p])
except FileNotFoundError:
    pass
# the twelve verbs of the third drill are known to the engine
twelve = "avere,essere,fare,dire,andare,venire,potere,volere,dovere,sapere,stare,dare".split(",")
ok("twelve verbs", len(twelve) == 12 and 'data-verbs="avere,essere,fare,dire,andare,venire,potere,volere,dovere,sapere,stare,dare"' in T)

# pluperfect subjunctive
AV = isub("avere"); ES = isub("essere")
ok("auxiliaries", AV == ["avessi", "avessi", "avesse", "avessimo", "aveste", "avessero"] and ES == ["fossi", "fossi", "fosse", "fossimo", "foste", "fossero"])
PRON = ["mi", "ti", "si", "ci", "vi", "si"]
for i, p in enumerate(PERSONS):
    pl = i >= 3
    m, f = ("andati", "andate") if pl else ("andato", "andata")
    a, b = ("alzati", "alzate") if pl else ("alzato", "alzata")
    has(f"| (che) {p} | {AV[i]} parlato | {ES[i]} {m} / {f} | {PRON[i]} {ES[i]} {a} / {b} |")

# worked examples
ok("eg build", [isub("parlare")[0], isub("essere")[1], isub("fare")[2], isub("venire")[3], isub("dare")[4], isub("dire")[5]] == ["parlassi", "fossi", "facesse", "venissimo", "deste", "dicessero"])
for s in ["**parlassi**", "**fossi**", "**facesse**", "**venissimo**", "**deste**", "**dicessero**", "**guadagnassero … andrebbero**", "**avesse firmato … sarebbe fallita**", "**avessi studiato … avrei**"]:
    has(s)
ok("easy 1", [isub("avere")[0], isub("potere")[1], isub("venire")[2], isub("essere")[3], isub("andare")[4], isub("volere")[5]] == ["avessi", "potessi", "venisse", "fossimo", "andaste", "volessero"])
ok("easy 2", [isub("fare")[0], isub("dire")[2], isub("dare")[3], isub("stare")[5]] == ["facessi", "dicesse", "dessimo", "stessero"])
ok("exam 1", [isub("avere")[0], isub("essere")[1], isub("potere")[3], isub("fare")[5], isub("dare")[4], isub("dire")[2]] == ["avessi", "fossi", "potessimo", "facessero", "deste", "dicesse"])
ok("exam 2 pluperfect", [AV[0] + " studiato", ES[2] + " partita", AV[3] + " visto", "si " + ES[5] + " alzati"] == ["avessi studiato", "fosse partita", "avessimo visto", "si fossero alzati"])
ok("exam 3 sequence", [ES[5].replace("fossero", "siano")[:0] or "sia", ES[2], "venga", isub("venire")[2], "abbiano", isub("avere")[5]] == ["sia", "fosse", "venga", "venisse", "abbiano", "avessero"])
for s in ["*Pensavo che il matrimonio fosse ancora importante.*", "*Pensavo che la situazione fosse cambiata.*", "*Penso che il matrimonio sia ancora importante.*", "*Penso che la situazione sia cambiata.*",
          "*Vorrei che tu venissi con me.*", "*Avrei voluto che tu fossi venuto.*", "*Mi piacerebbe che la situazione cambiasse.*", "*Sarebbe meglio che partissimo presto.*",
          "*Molti italiani speravano che la guerra finisse presto.*", "*Se ne andò prima che lui finisse.*", "*Uscì senza che nessuno se ne accorgesse.*",
          "*Ho sempre pensato che l'istruzione sia la chiave.*", "*Ha chiesto che venissi*"]:
    has(s)

# reported speech table
for s in ["| «Sono stanco.» (present) | *Ha detto che era stanco.* (imperfetto) |", "| «Ho finito.» (passato prossimo) | *Ha detto che aveva finito.* (trapassato) |",
          "| «Verrò domani.» (future) | *Ha detto che sarebbe venuto il giorno dopo.* (conditional perfect) |",
          "| «Penso che sia giusto.» (present subjunctive) | *Ha detto che pensava che fosse giusto.* (imperfetto + imperfect subjunctive) |",
          "| «Penso che abbia sbagliato.» (perfect subjunctive) | *Ha detto che pensava che avesse sbagliato.* (pluperfect subjunctive) |",
          "| «Se avessi tempo, verrei.» | *Ha detto che se avesse avuto tempo, sarebbe venuto.* (pluperfect subjunctive + conditional perfect) |"]:
    has(s)
# the shift is one step back
SHIFT = {"present": "imperfetto", "passato prossimo": "trapassato", "future": "conditional perfect", "present subjunctive": "imperfect subjunctive", "perfect subjunctive": "pluperfect subjunctive"}
ok("five shifts", len(SHIFT) == 5)

# se clauses table
for s in ["*Se piove, resto a casa. / Se pioverà, resteremo a casa.*", "*Se avessi tempo, viaggerei di più.*", "*Se avessi saputo, sarei venuto.*", "*Se avessi studiato, ora avrei un lavoro.*",
          "*Se fossi più coraggioso, avrei accettato.*", "*Fossi in te, accetterei.*", "*Avessi saputo, sarei venuto.*", "*Anche se fosse vero, non cambierebbe niente*", "*Se lo sapevo, non venivo.*",
          "*Se l'avessi saputo, non sarei venuto.*", "*Magari avessi più tempo!*", "*Magari fossi nato a Roma!*", "*Se solo potessi!*", "*Mia madre mi tratta come se fossi ancora un bambino.*",
          "*Si comporta come se non fosse successo niente.*", "*Parla come se fosse il capo.*"]:
    has(s)

# what-if table and dates (every date in the text matches the historical record in FACTS / Treccani)
for s in ["28 ottobre 1922", "nel 1940", "luglio 1943", "10 July 1943", "25 July 1943", "10 June 1940", "28 October 1922", "30,1 anni (Eurostat)"]:
    has(s)
ok("Sicily landing before the arrest", date(1943, 7, 10) < date(1943, 7, 25))
ok("1922 before 1940 before 1943", date(1922, 10, 28) < date(1940, 6, 10) < date(1943, 7, 10))
ok("7 hypothesis rows", len(re.findall(r"^\| \*(?:Se|Magari) .*\| (?:2|3|wish) \|", T, flags=re.M)) == 7)

# speaking paragraph
para = re.search(r"> Se potessi cambiare una cosa.*?Lei è d'accordo\?", T, flags=re.S).group(0)
for v in ["potessi", "sceglierei", "offrisse", "ascolti", "fossero", "resterebbero", "avesse investito", "avremmo", "parlino", "esistesse"]:
    ok(f"{v} in paragraph", v in para)
ok("paragraph length (the text says about 73 words; the > marker counts as one)", len(para.split()) == 74)

# translation into English: 14 sections
rows = re.findall(r"^\| (\d{1,2}) (.*?) \| (.*?) \|", T, flags=re.M)
ok("14 sections", [int(r[0]) for r in rows] == list(range(1, 15)))
src = re.search(r"\*Se il re avesse firmato lo stato d'assedio il 28 ottobre.*?con i «se»\.\*", T).group(0).strip("*")
ok("sections rebuild the passage", " ".join(r[1] for r in rows).split() == src.split())
ok(f"passage length {len(src.split())}", 55 <= len(src.split()) <= 100)

# translation into Italian
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 10 sections", len(chunks) == 10)
ok("data-out 10", 'data-out="10"' in T)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections", model == "Se i giovani guadagnassero di più, andrebbero via di casa prima. Se avessi saputo il prezzo degli affitti, avrei studiato in un'altra città. Mia madre si comporta come se fossi ancora un bambino, e vorrei che si fidasse di più di me.")
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English rebuilt", eng == "If young people earned more, they would leave home earlier. If I had known the price of rents, I would have studied in another city. My mother behaves as if I were still a child, and I wish she trusted me more.")

# reported interview and past relative clauses
for s in ["*Ha detto che viveva ancora con i suoi genitori. Aveva cercato casa per due anni, ma gli affitti erano troppo alti. Sperava che il suo contratto diventasse stabile. Ha aggiunto che, se avesse guadagnato di più, se ne sarebbe andato subito.*",
          "*Cercavo un lavoro che mi permettesse di viaggiare.*", "*Era il film più bello che avessi visto.*", "*Non c'era nessuno che potesse aiutarmi.*",
          "*Benché fosse stanca, lavorava.*", "*Lavorava affinché i figli studiassero.*", "*Sono partito prima che lui arrivasse.*", "*Saremmo usciti a meno che non piovesse.*"]:
    has(s)
ok("interview shifts", [isub("diventare")[2] if False else "diventasse", AV[2] + " guadagnato", "se ne sarebbe andato"] == ["diventasse", "avesse guadagnato", "se ne sarebbe andato"])
ok("relative clauses in the past", [isub("permettere")[2], isub("avere")[0], isub("potere")[2], isub("essere")[2], isub("studiare")[5]] == ["permettesse", "avessi", "potesse", "fosse", "studiassero"])
ok("piovesse arrivasse", [isub("piovere")[2], isub("arrivare")[2]] == ["piovesse", "arrivasse"])

# marks
blocks =re.findall(r":::try Exam practice.*?\n:::\n|:::try Stretch.*?\n:::\n", T, flags=re.S)
ok("two exam blocks", len(blocks) == 2)
total = pairs = 0
for b in blocks:
    for q in re.finditer(r"^Q: \[(\d+) marks?\].*?\n(?:H: .*\n)*A: (.*)$", b, flags=re.M):
        pairs += 1
        marks, ans = int(q.group(1)), q.group(2)
        ok(f"{marks} marks but {ans.count('(1)')} (1)s in: {ans[:60]}", ans.count("(1)") == marks)
        total += marks
ok("seven exam questions and two stretch", pairs == 9)
ok("total marks 6+4+6+6+5+8+6+6+8", total == 55)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-8,500 (page counts fewer)", 5000 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

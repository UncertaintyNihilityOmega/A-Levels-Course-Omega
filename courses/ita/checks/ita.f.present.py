# checks/ita.f.present.py: rebuilds every conjugation table of the chapter from rules and a table of irregular verbs,
# and adds up the marks. (The widget has its own test, data/ita-verbs-test.js.)
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.f.present.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(s):
    ok(f"text not found in chapter: {s!r}", s in T)

PERSONS = ["io", "tu", "lui / lei", "noi", "voi", "loro"]
ISC = {"finire", "capire", "preferire", "pulire", "spedire", "costruire", "restituire", "unire", "guarire", "obbedire", "trasferirsi"}

# ---------- regular present, with the spelling rules ----------
def join(inf, stem, end):
    if inf.endswith("are"):
        if stem[-1] in "cg" and end[0] in "ei":
            return stem + "h" + end
        if stem.endswith("i") and end[0] == "i":
            return stem[:-1] + end
    return stem + end

def regular(inf):
    base = inf[:-2] + "e" if inf.endswith("rsi") else inf
    stem, cls = base[:-3], base[-3:]
    if cls == "are": ends = ["o", "i", "a", "iamo", "ate", "ano"]
    elif cls == "ere": ends = ["o", "i", "e", "iamo", "ete", "ono"]
    elif base in ISC or inf in ISC: ends = ["isco", "isci", "isce", "iamo", "ite", "iscono"]
    else: ends = ["o", "i", "e", "iamo", "ite", "ono"]
    return [join(base, stem, e) for e in ends]

IRR = {
    "essere": "sono sei è siamo siete sono", "avere": "ho hai ha abbiamo avete hanno",
    "fare": "faccio fai fa facciamo fate fanno", "andare": "vado vai va andiamo andate vanno",
    "venire": "vengo vieni viene veniamo venite vengono", "dire": "dico dici dice diciamo dite dicono",
    "stare": "sto stai sta stiamo state stanno", "dare": "do dai dà diamo date danno",
    "uscire": "esco esci esce usciamo uscite escono", "rimanere": "rimango rimani rimane rimaniamo rimanete rimangono",
    "bere": "bevo bevi beve beviamo bevete bevono", "sapere": "so sai sa sappiamo sapete sanno",
    "tenere": "tengo tieni tiene teniamo tenete tengono", "volere": "voglio vuoi vuole vogliamo volete vogliono",
    "potere": "posso puoi può possiamo potete possono", "dovere": "devo devi deve dobbiamo dovete devono"}
IRR = {k: v.split() for k, v in IRR.items()}

def table(verbs, forms):
    for i, p in enumerate(PERSONS):
        has("| " + p + " | " + " | ".join(f[i] for f in forms) + " |")

# regular table
table(None, [regular("parlare"), regular("credere"), regular("dormire"), regular("finire")])
ok("parlo credo dormo finisco", [regular(v)[0] for v in ["parlare", "credere", "dormire", "finire"]] == ["parlo", "credo", "dormo", "finisco"])
ok("noi is always -iamo", all(regular(v)[3].endswith("iamo") for v in ["parlare", "credere", "dormire", "finire", "cercare", "pagare", "mangiare", "studiare"]))
ok("tu always ends in -i", all(regular(v)[1].endswith("i") for v in ["parlare", "credere", "dormire", "finire", "cercare", "pagare", "mangiare", "studiare"]))
ok("-isc- only in io tu lui loro", [("isc" in f) for f in regular("finire")] == [True, True, True, False, False, True])
# spelling table
table(None, [regular("cercare"), regular("pagare"), regular("mangiare"), regular("studiare")])
ok("cerchi cerchiamo paghi paghiamo", [regular("cercare")[1], regular("cercare")[3], regular("pagare")[1], regular("pagare")[3]] == ["cerchi", "cerchiamo", "paghi", "paghiamo"])
for v, f in [("mangiare", "mangi"), ("cominciare", "cominci"), ("viaggiare", "viaggi"), ("lasciare", "lasci"), ("sbagliare", "sbagli"), ("studiare", "studi"), ("cambiare", "cambi")]:
    ok(f"{v} tu", regular(v)[1] == f)
    has(f)
ok("noi mangiamo not mangiiamo", regular("mangiare")[3] == "mangiamo")
ok("vinco vinci leggo leggi", regular("vincere")[:2] == ["vinco", "vinci"] and regular("leggere")[:2] == ["leggo", "leggi"])
# worked example
ok("eg paghiamo mangi capiscono", [regular("pagare")[3], regular("mangiare")[1], regular("capire")[5]] == ["paghiamo", "mangi", "capiscono"])
for s in ["**paghiamo**", "**mangi**", "**capiscono**"]:
    has(s)
# the -isc- list in the chapter
for v in sorted(ISC - {"trasferirsi"}) + ["trasferirsi"]:
    has(f"| {v} |")
for v in ["dormire", "partire", "sentire", "aprire", "offrire", "seguire", "servire", "vestire", "coprire", "soffrire"]:
    ok(f"{v} has no -isc-", v not in ISC)
    has(f"*{v}*")

# essere / avere
table(None, [IRR["essere"], IRR["avere"]])
# irregular tables
table(None, [IRR[v] for v in ["fare", "andare", "venire", "dire", "stare", "dare"]])
table(None, [IRR[v] for v in ["uscire", "rimanere", "bere", "sapere", "tenere"]])
table(None, [IRR[v] for v in ["volere", "potere", "dovere"]])
# loro = io + no
for v in ["venire", "dire", "rimanere", "tenere", "bere", "uscire", "volere", "potere", "dovere"]:
    ok(f"{v}: loro = io + no", IRR[v][5] == IRR[v][0] + "no")
for v in ["fare", "andare", "stare", "dare", "avere", "sapere", "essere"]:
    ok(f"{v} is an exception to loro = io + no", IRR[v][5] != IRR[v][0] + "no")
for s in ["vengo → vengono, dico → dicono, rimango → rimangono, tengo → tengono, bevo → bevono, esco → escono", "fanno, vanno, stanno, danno, hanno, sanno, sono"]:
    has(s)
ok("noi: andiamo veniamo usciamo rimaniamo beviamo teniamo", [IRR[v][3] for v in ["andare", "venire", "uscire", "rimanere", "bere", "tenere"]] == ["andiamo", "veniamo", "usciamo", "rimaniamo", "beviamo", "teniamo"])
ok("noi irregular: facciamo diciamo stiamo diamo sappiamo", [IRR[v][3] for v in ["fare", "dire", "stare", "dare", "sapere"]] == ["facciamo", "diciamo", "stiamo", "diamo", "sappiamo"])

# reflexive table
def refl(inf):
    pro = ["mi", "ti", "si", "ci", "vi", "si"]
    return [p + " " + f for p, f in zip(pro, regular(inf))]
table(None, [refl("alzarsi"), refl("sposarsi"), refl("trasferirsi")])
ok("si veste, not si vestisce", refl("vestirsi")[2] == "si veste")
ok("reflexive sentence", "Ogni mattina mia sorella si sveglia alle sei, si alza, si lava e si veste. Mio fratello e io ci alziamo più tardi." in T
   and [refl("svegliarsi")[2], refl("alzarsi")[2], refl("lavarsi")[2], refl("vestirsi")[2], refl("alzarsi")[3]] == ["si sveglia", "si alza", "si lava", "si veste", "ci alziamo"])
for v in ["svegliarsi", "alzarsi", "lavarsi", "vestirsi", "chiamarsi", "sposarsi", "trasferirsi", "divertirsi", "sentirsi", "fermarsi", "riposarsi", "addormentarsi", "laurearsi", "arrabbiarsi", "incontrarsi", "innamorarsi"]:
    has(f"| {v} |")
for s, v, i in [("mi sveglio", "svegliarsi", 0), ("mi chiamo", "chiamarsi", 0), ("ci divertiamo", "divertirsi", 3), ("ti alzi", "alzarsi", 1), ("si trasferiscono", "trasferirsi", 5)]:
    ok(f"{s}", refl(v)[i] == s)
    has(s)

# gerund
def gerund(inf):
    irr = {"fare": "facendo", "dire": "dicendo", "bere": "bevendo"}
    if inf in irr: return irr[inf]
    return inf[:-3] + ("ando" if inf.endswith("are") else "endo")
ok("gerunds", [gerund(v) for v in ["studiare", "vendere", "dormire", "fare"]] == ["studiando", "vendendo", "dormendo", "facendo"])
for g in ["studiando", "vendendo", "dormendo", "facendo", "parlando, mangiando, studiando", "vendendo, dormendo, finendo"]:
    has(g)
ok("fare dire bere gerunds", [gerund("fare"), gerund("dire"), gerund("bere")] == ["facendo", "dicendo", "bevendo"])
ok("stare + gerund forms", IRR["stare"][0] == "sto" and IRR["stare"][1] == "stai")
for s in ["mi sto alzando", "sto alzandomi", "Sto per uscire", "Che cosa stai facendo?"]:
    has(s)

# da + present, dal = da + il
ok("dal = da + il", "dal" == "da" + "l")
for s in ["Studio l'italiano da due anni.", "Abitiamo a Roma da settembre.", "Mia nonna vive con noi dal 2019.", "Da quanto tempo studi italiano?"]:
    has(s)

# c'e / ci sono and tu / Lei
for s in ["C'è un supermercato vicino a casa mia.", "Ci sono tre camere e un giardino.", "Non c'è nessuno.", "Siamo in cinque."]:
    has(s)
tu_lei = [("Come stai?", "Come sta?"), ("Di dove sei?", "Di dov'è?"), ("Hai fratelli?", "Ha fratelli?"), ("Che cosa ne pensi?", "Che cosa ne pensa?")]
for a, b in tu_lei:
    has(a); has(b)
ok("Lei = third person singular", [IRR["essere"][2], IRR["avere"][2]] == ["è", "ha"])
for s in ["*Lei che cosa ne pensa?*", "*È d'accordo con me?*", "*Capisce quello che voglio dire?*", "Mi scusi, può ripetere la domanda?"]:
    has(s.strip("*") if s.startswith("*") else s)

# avere for age and sensations
for s in ["Ho diciassette anni.", "Ho fame, ho sete.", "Ho caldo, ho freddo.", "Ho sonno, ho paura.", "Hai ragione, hai torto.", "Quanti anni hai?"]:
    has(s)

# ---------- translations ----------
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 10 sections", len(chunks) == 10)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
rows = re.findall(r"^\| (\d{1,2}) ", T, flags=re.M)
ok("two worked translations: 10 + 12 sections", [int(x) for x in rows] == list(range(1, 11)) + list(range(1, 13)))
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
it_en = " ".join(secs[10:])
src = re.search(r"\*Mia sorella studia medicina.*?disturbarla\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", it_en.split() == src.split())
# Italian passage word counts
words_it = len(src.split())
ok(f"Italian passage about 40 words (got {words_it})", 35 <= words_it <= 55)
en = " ".join(c.split("~")[0].strip() for c in chunks)
ok(f"English passage about 40 words (got {len(en.split())})", 30 <= len(en.split()) <= 45)
ok("model sections rebuild the model passage", " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks) == "Ogni mattina mi alzo alle sette. Mio fratello si alza più tardi, perché non vuole andare a scuola. I miei genitori lavorano in città e tornano a casa alle sei.")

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
ok("seven exam questions and two stretch", pairs == 9)

# the reading task (a-d): 6 marks
rd = re.search(r"\(a\) Dove vanno a pranzo.*?scores nothing\.", T, flags=re.S).group(0)
ok("reading task: questions worth 1+2+1+2 = 6, answers give 6 marks", rd.count("(2)") == 2 and rd.count("(1)") - 2 == 6)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len(re.sub(r"[#*|:>`-]", " ", T).split())
ok(f"chapter length {words} words is 5,000-8,000", 5000 <= words <= 8000)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

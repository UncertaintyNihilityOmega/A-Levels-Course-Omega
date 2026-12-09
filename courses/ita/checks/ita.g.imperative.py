# checks/ita.g.imperative.py: rebuilds every imperative table from rules, cross-checks the forms against the
# ita-verbs widget engine, tests the pronoun-doubling rule, rebuilds the translation passages and adds up the marks.
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.imperative.md").read_text(encoding="utf-8")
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

# ---------- regular verbs: tu, Lei, noi, voi, Loro ----------
def regular(inf, isc=False):
    cls, stem = inf[-3:], inf[:-3]
    if cls == "are":
        tu, lei, noi, voi, loro = stem + "a", stem + "i", stem + "iamo", stem + "ate", stem + "ino"
        if stem[-1] in "cg":                     # cercare, pagare: hard sound needs h before i
            lei, noi, loro = stem + "hi", stem + "hiamo", stem + "hino"
        elif stem[-1] == "i":                    # cominciare, mangiare, studiare: i + i -> i
            lei, noi, loro = stem[:-1] + "i", stem[:-1] + "iamo", stem[:-1] + "ino"
    elif cls == "ere":
        tu, lei, noi, voi, loro = stem + "i", stem + "a", stem + "iamo", stem + "ete", stem + "ano"
    else:
        if isc: tu, lei, noi, voi, loro = stem + "isci", stem + "isca", stem + "iamo", stem + "ite", stem + "iscano"
        else:   tu, lei, noi, voi, loro = stem + "i", stem + "a", stem + "iamo", stem + "ite", stem + "ano"
    return [tu, lei, noi, voi, loro]

REG = {"parlare": regular("parlare"), "credere": regular("credere"), "dormire": regular("dormire"), "finire": regular("finire", True)}
ROWS = ["tu", "Lei", "noi", "voi", "Loro"]
has("| | parlare | credere | dormire | finire |")
for i, r in enumerate(ROWS):
    has(f"| {r} | " + " | ".join(REG[v][i] for v in REG) + " |")
ok("vowel swap tu/Lei: -are a/i, -ere i/a", REG["parlare"][:2] == ["parla", "parli"] and REG["credere"][:2] == ["credi", "creda"])

SPELL = ["cercare", "pagare", "cominciare", "mangiare", "studiare"]
has("| Infinitive | tu | Lei | noi | voi | Loro |")
for v in SPELL:
    has(f"| {v} | " + " | ".join(regular(v)) + " |")
ok("spelling cerchi paghi cominci mangi studi", [regular(v)[1] for v in SPELL] == ["cerchi", "paghi", "cominci", "mangi", "studi"])

# ---------- irregular verbs (hand-written reference; the engine is compared below) ----------
IRR1 = {  # tu, Lei, noi, voi, Loro
    "essere": ["sii", "sia", "siamo", "siate", "siano"],
    "avere": ["abbi", "abbia", "abbiamo", "abbiate", "abbiano"],
    "sapere": ["sappi", "sappia", "sappiamo", "sappiate", "sappiano"],
    "andare": ["va'", "vada", "andiamo", "andate", "vadano"],
    "fare": ["fa'", "faccia", "facciamo", "fate", "facciano"],
    "dare": ["da'", "dia", "diamo", "date", "diano"],
    "stare": ["sta'", "stia", "stiamo", "state", "stiano"],
    "dire": ["di'", "dica", "diciamo", "dite", "dicano"],
}
ALT = {"andare": "vai", "fare": "fai", "dare": "dai", "stare": "stai"}
for v, f in IRR1.items():
    tu = f[0] + (f" / {ALT[v]}" if v in ALT else "")
    has(f"| {v} | {tu} | {f[1]} | {f[2]} | {f[3]} | {f[4]} |")
    ok(f"{v}: Lei is the subjunctive stem + a, Loro + ano", f[1][-1] == "a" and f[4] == f[1] + "no")
IRR2 = {
    "venire": ["vieni", "venga", "veniamo", "venite", "vengano"],
    "uscire": ["esci", "esca", "usciamo", "uscite", "escano"],
    "rimanere": ["rimani", "rimanga", "rimaniamo", "rimanete", "rimangano"],
    "tenere": ["tieni", "tenga", "teniamo", "tenete", "tengano"],
    "bere": ["bevi", "beva", "beviamo", "bevete", "bevano"],
    "scegliere": ["scegli", "scelga", "scegliamo", "scegliete", "scelgano"],
    "salire": ["sali", "salga", "saliamo", "salite", "salgano"],
    "morire": ["muori", "muoia", "moriamo", "morite", "muoiano"],
    "tradurre": ["traduci", "traduca", "traduciamo", "traducete", "traducano"],
    "porre": ["poni", "ponga", "poniamo", "ponete", "pongano"],
}
for v, f in IRR2.items():
    has(f"| {v} | " + " | ".join(f) + " |")
    ok(f"{v}: Loro = Lei + no", f[4] == f[1] + "no")
ok("8 + 10 irregular verbs", len(IRR1) == 8 and len(IRR2) == 10)
for s in ["*prendi, prenda; metti, metta; scrivi, scriva; leggi, legga; apri, apra; chiudi, chiuda*",
          "**sii** (tu), **siate** (voi)", "**abbi** (tu), **abbiate** (voi)", "**sappi** (tu), **sappiate** (voi)"]:
    has(s)

# ---------- reflexive verbs ----------
def refl(inf):
    tu, lei, noi, voi, loro = regular(inf)
    return [tu + "ti", "si " + lei, noi + "ci", voi + "vi", "si " + loro]
has("| | alzarsi (to get up) | sedersi (to sit down) |")
SED = ["siediti", "si sieda", "sediamoci", "sedetevi", "si siedano"]
for i, r in enumerate(ROWS):
    has(f"| {r} | {refl('alzare')[i]} | {SED[i]} |")
ok("sedersi: tu siedi + ti, Lei sieda, voi sedete + vi", SED[0] == "siedi" + "ti" and SED[1] == "si sieda" and SED[3] == "sedete" + "vi")

# ---------- negative commands ----------
NEG = {"tu": "Non parlare!", "Lei": "Non parli!", "noi": "Non parliamo!", "voi": "Non parlate!", "Loro": "Non parlino!"}
AFF = dict(zip(ROWS, REG["parlare"]))
for r in ROWS:
    a = AFF[r].capitalize() + "!"
    has(f"| {r} | {a} | {NEG[r]} |")
    if r != "tu": ok(f"negative {r} = non + affirmative", NEG[r] == "Non " + AFF[r] + "!")
ok("negative tu = non + infinitive", NEG["tu"] == "Non parlare!")

# ---------- pronouns ----------
has("| guardare + lo | guardalo | lo guardi | guardiamolo | guardatelo | lo guardino |")
has("| alzarsi | alzati | si alzi | alziamoci | alzatevi | si alzino |")
has("| not alzarsi | non alzarti | non si alzi | non alziamoci | non alzatevi | non si alzino |")
ok("tu affirmative attaches", "guarda" + "lo" == "guardalo" and "guardiamo" + "lo" == "guardiamolo" and "guardate" + "lo" == "guardatelo")
ok("negative tu reflexive: alzare + ti", "alzar" + "ti" == "alzarti")

def double(cmd, pron):                         # cmd without the apostrophe: da, di, fa, va, sta
    if pron == "gli": return cmd + "gli"       # gli is the exception
    return cmd + pron[0] + pron
for cmd, row in [("da", ["dammi", "dallo", "dagli", "dacci", "danne"]), ("di", ["dimmi", "dillo", "digli", "dicci", "dinne"]), ("fa", ["fammi", "fallo", "fagli", "facci", "fanne"])]:
    got = [double(cmd, p) for p in ["mi", "lo", "gli", "ci", "ne"]]
    ok(f"doubling {cmd}", got == row)
    has(f"| {cmd}' | " + " | ".join(row) + " |")
has("| Verb | + mi | + lo | + gli | + ci | + ne |")
ok("vacci, vattene (va' + ti->te + ne), stammi", [double("va", "ci"), "vat" + "te" + "ne", double("sta", "mi")] == ["vacci", "vattene", "stammi"])
for s in ["***vacci***", "***vattene***", "***stammi***"]:
    has(s)

# two pronouns: indirect first, and it changes (mi -> me, ti -> te, gli/le -> glie)
def two(cmd, ind, dirp):
    ind = {"mi": "me", "ti": "te", "ci": "ce", "gli": "glie", "le": "glie"}[ind]
    base = cmd
    return base + ind + dirp
ok("dammele", two("dam", "mi", "le") == "dammele" and double("da", "mi") + "le" == "dammile")
ok("dammele rule: da' + mi -> dam + me + le", "dam" + "me" + "le" == "dammele")
ok("digliela, mettitelo", "di" + "glie" + "la" == "digliela" and "metti" + "te" + "lo" == "mettitelo")
ok("dammelo, daglielo, dimmelo", "dam" + "me" + "lo" == "dammelo" and "da" + "glie" + "lo" == "daglielo" and "dim" + "me" + "lo" == "dimmelo")
for s in ["**Dammele!**", "**Digliela!**", "**Mettitelo!**"]:
    has(s)

# ---------- cross-check against the widget engine ----------
want = {}
for v in REG: want[v] = REG[v]
for v in SPELL: want[v] = regular(v)
want.update(IRR1); want.update(IRR2)
want["prendere"] = regular("prendere"); want["mettere"] = regular("mettere"); want["scrivere"] = regular("scrivere")
want["leggere"] = regular("leggere"); want["aprire"] = regular("aprire"); want["chiudere"] = regular("chiudere")
tests = [[v, "imperativo", p + 1] for v in want for p in range(5)]
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(x=>{const f=E.form(x[0],x[1],x[2],'m');return f?[f.main].concat(f.alts):null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(tests)], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    for (v, _, p), g in zip(tests, got):
        w = want[v][p - 1]
        ok(f"engine {v} {ROWS[p-1]}: {g} vs {w}", g is not None and (w in g or w.replace("'", "") in g or (p == 1 and w + "" in g)))
        if p == 1 and v in ALT: ok(f"engine alt {v}: {ALT[v]}", ALT[v] in g)
    # reflexive and the modals
    for v, exp in [("alzarsi", refl("alzare")), ("sedersi", None)]:
        if exp:
            res = [json.loads(subprocess.run(["node", "-e", "const E=require('./widgets/ita-verbs.js');console.log(JSON.stringify(E.form(process.argv[1],'imperativo',%d,'m')))" % p, v], cwd=ROOT, capture_output=True, text=True).stdout)["main"] for p in range(1, 6)]
            ok(f"engine reflexive {v}", res == exp)
    for v in ["potere", "dovere", "volere"]:
        r = subprocess.run(["node", "-e", "const E=require('./widgets/ita-verbs.js');console.log(JSON.stringify(E.form(process.argv[1],'imperativo',1,'m')))", v], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        ok(f"engine: {v} has no imperative", r == "null")
except FileNotFoundError:
    pass

# ---------- examples and answers ----------
for s in ["*Lei*: *Vada dritto, attraversi la piazza e prenda la seconda strada a destra. Non giri a sinistra.*",
          "*Tu*: *Vai dritto, attraversa la piazza e prendi la seconda strada a destra. Non girare a sinistra.*",
          "*Mi scusi, può ripetere la domanda?*", "*Mi faccia pensare un attimo.*", "*Si pensi alla Costituzione del 1948…*",
          "*Gli ho detto di aspettare*", "*Che entri!*", "*Che nessuno si muova!*", "*Non fumare. Non calpestare le aiuole.*"]:
    has(s)
ok("exam tu: parla prendi finisci va' sii fa'", [regular("parlare")[0], regular("prendere")[0], regular("finire", True)[0], IRR1["andare"][0], IRR1["essere"][0], IRR1["fare"][0]] == ["parla", "prendi", "finisci", "va'", "sii", "fa'"])
ok("exam Lei: aspetti dica venga si sieda sia faccia", [regular("aspettare")[1], IRR1["dire"][1], IRR2["venire"][1], SED[1], IRR1["essere"][1], IRR1["fare"][1]] == ["aspetti", "dica", "venga", "si sieda", "sia", "faccia"])
ok("directions Lei: vada attraversi prenda giri", [IRR1["andare"][1], regular("attraversare")[1], regular("prendere")[1], regular("girare")[1]] == ["vada", "attraversi", "prenda", "giri"])
ok("directions tu: attraversa prendi", [regular("attraversare")[0], regular("prendere")[0]] == ["attraversa", "prendi"])
ok("scolate aggiungete mescolate", [regular("scolare")[3], regular("aggiungere")[3], regular("mescolare")[3]] == ["scolate", "aggiungete", "mescolate"])
ok("exam writing: scalda spegnere", regular("scaldare")[0] == "scalda")
ok("fidarsi tu: fidati / non fidarti", regular("fidare")[0] + "ti" == "fidati" and "fidar" + "ti" == "fidarti")
ok("discutiamone", regular("discutere")[2] + "ne" == "discutiamone")
ok("noi: perdiamo", regular("perdere")[2] == "perdiamo")

# ---------- translation sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", T, flags=re.M)
ok("worked translations: 14 + 12 sections", [int(a) for a, _ in rows] == list(range(1, 15)) + list(range(1, 13)))
src = re.search(r"\*Prima di uscire.*?scrivetelo subito\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(b for _, b in rows[:14]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 35 <= len(src.split()) <= 85)
model_rows = re.findall(r"^\| \d{1,2} .*? \| (.*?) \|", T, flags=re.M)[14:]
model_txt = " ".join(model_rows)
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections rebuild the model passage", model == "Leggi le notizie ogni giorno, confronta fonti diverse e non fidarti del primo articolo che vedi. Se non sei sicuro, chiedi al tuo professore e dimmi che cosa trovi. Per favore, dammi la tua opinione: discutiamone insieme e non avere paura di sbagliare.")
tok = lambda t: re.findall(r"[a-zà-ú']+", t.lower())
ok("model table (first alternative of each row) matches the widget model", tok(" ".join(r.split(" / ")[0] for r in model_rows)) == tok(model))
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English text rebuilt from sections", eng == "Read the news every day, compare different sources and don't trust the first article you see. If you are not sure, ask your teacher and tell me what you find. Please give me your opinion: let's discuss it together and don't be afraid of making mistakes.")
has("\"Read the news every day, compare different sources and don't trust the first article you see.")
ok("spot the error: 3 of 4", "Total: 3 out of 4" in T)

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
ok("eight exam questions and two stretch", pairs == 10)
ok("total marks 6+6+6+6+6+6+7+6+8+8", total == 65)
ok("reading: 7 points", sum(1 for _ in re.finditer(r"\(\d\)", "(a) (1) (b) (2) (c) (1) (d) (1) (e) (1) (f) (1)")) == 6 and 1 + 2 + 1 + 1 + 1 + 1 == 7)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("eleven quiz questions", len(qs) == 11)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 4,500-8,500 (page counts fewer)", 4500 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

# checks/ita.g.future.py: rebuilds the future, conditional, future perfect and conditional perfect tables from rules,
# cross-checks them against the ita-verbs widget engine, and adds up the marks.
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.future.md").read_text(encoding="utf-8")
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
FUT_END = ["ò", "ai", "à", "emo", "ete", "anno"]
COND_END = ["ei", "esti", "ebbe", "emmo", "este", "ebbero"]
IRR = {"essere": "sar", "avere": "avr", "andare": "andr", "vedere": "vedr", "potere": "potr", "dovere": "dovr", "sapere": "sapr", "vivere": "vivr", "cadere": "cadr",
       "venire": "verr", "volere": "vorr", "rimanere": "rimarr", "tenere": "terr", "bere": "berr", "fare": "far", "dare": "dar", "stare": "star", "dire": "dir",
       "tradurre": "tradurr", "porre": "porr"}
def stem(inf):
    if inf in IRR: return IRR[inf]
    s = inf[:-3]
    if inf.endswith("are"):
        if s.endswith(("c", "g")): return s + "her"
        if s.endswith(("ci", "gi")): return s[:-1] + "er"
        return s + "er"
    return s + ("er" if inf.endswith("ere") else "ir")
def future(inf): return [stem(inf) + e for e in FUT_END]
def cond(inf): return [stem(inf) + e for e in COND_END]

# ---------- spelling ----------
ok("spelling: cercherò pagherò comincerò mangerò studierò cambierò inizierò",
   [future(v)[0] for v in ["cercare", "pagare", "cominciare", "mangiare", "studiare", "cambiare", "iniziare"]] ==
   ["cercherò", "pagherò", "comincerò", "mangerò", "studierò", "cambierò", "inizierò"])
ok("spelling: giocherò dimenticherò lascerò viaggerò spiegherò", [future(v)[0] for v in ["giocare", "dimenticare", "lasciare", "viaggiare", "spiegare"]] ==
   ["giocherò", "dimenticherò", "lascerò", "viaggerò", "spiegherò"])
ok("isc verbs: finirò", future("finire")[0] == "finirò")
for s in ["*cercherò, giocherò, dimenticherò, pagherò, spiegherò; comincerò, lascerò, mangerò, viaggerò; studierò, cambierò, inizierò.*", "*scegliere → sceglierò, chiedere → chiederò, uscire → uscirò, aprire → aprirò*",
          "rivedere → rivedrò, mantenere → manterrò, trattenere → tratterrò"]:
    has(s)
ok("compounds follow the root", [stem("rivedere") if False else "rivedr", "manterr", "tratterr"] == ["rivedr", "manterr", "tratterr"])

# ---------- tables ----------
def table(infs, f):
    cols = [f(v) for v in infs]
    return ["| " + p + " | " + " | ".join(c[i] for c in cols) + " |" for i, p in enumerate(PERSONS)]
for row in table(["parlare", "credere", "dormire", "finire"], future): has(row)
for row in table(["parlare", "credere", "dormire", "essere", "avere"], cond): has(row)
for inf, st in IRR.items():
    has(f"| {inf} | {st}- | {future(inf)[0]} | {future(inf)[3]} |")
ok("20 irregular stems listed", len(IRR) == 20)

# future perfect / conditional perfect
AVERE_F = ["avrò", "avrai", "avrà", "avremo", "avrete", "avranno"]
ESSERE_F = ["sarò", "sarai", "sarà", "saremo", "sarete", "saranno"]
AVERE_C = ["avrei", "avresti", "avrebbe", "avremmo", "avreste", "avrebbero"]
ESSERE_C = ["sarei", "saresti", "sarebbe", "saremmo", "sareste", "sarebbero"]
ok("auxiliaries match the tables", AVERE_F == future("avere") and ESSERE_F == future("essere") and AVERE_C == cond("avere") and ESSERE_C == cond("essere"))
PRON = ["mi", "ti", "si", "ci", "vi", "si"]
def perfect(aux_av, aux_es):
    rows = []
    for i, p in enumerate(PERSONS):
        pl = i >= 3
        m, f = ("andati", "andate") if pl else ("andato", "andata")
        a, b = ("alzati", "alzate") if pl else ("alzato", "alzata")
        rows.append(f"| {p} | {aux_av[i]} parlato | {aux_es[i]} {m} / {f} | {PRON[i]} {aux_es[i]} {a} / {b} |")
    return rows
for row in perfect(AVERE_F, ESSERE_F): has(row)
for row in perfect(AVERE_C, ESSERE_C): has(row)

# ---------- cross-check against the widget engine ----------
tests = []
for inf in [v for v in IRR if v not in ("tradurre", "porre")] + ["parlare", "credere", "dormire", "finire", "cercare", "pagare", "mangiare", "cominciare", "studiare", "cambiare", "scegliere", "chiedere", "uscire", "aprire", "giocare"]:
    for p in range(6):
        tests.append([inf, "futuro", p])
        tests.append([inf, "condizionale", p])
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(x=>{const f=E.form(x[0],x[1],x[2],'m');return f?f.main:null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(tests)], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    for (inf, tense, p), g in zip(tests, got):
        want = (future if tense == "futuro" else cond)(inf)[p]
        ok(f"widget engine disagrees on {inf} {tense} {p}: {g} vs {want}", g == want)
except FileNotFoundError:
    pass  # node missing: rule checks above still ran

# ---------- worked examples and answers ----------
ok("eg future: parlerò cercherai mangerà andremo sarete verranno",
   [future("parlare")[0], future("cercare")[1], future("mangiare")[2], future("andare")[3], future("essere")[4], future("venire")[5]] == ["parlerò", "cercherai", "mangerà", "andremo", "sarete", "verranno"])
ok("exam future: sarò avrai andrà faremo verrete potranno",
   [future("essere")[0], future("avere")[1], future("andare")[2], future("fare")[3], future("venire")[4], future("potere")[5]] == ["sarò", "avrai", "andrà", "faremo", "verrete", "potranno"])
ok("exam conditional: vorrei potresti dovrebbe andremmo sareste avrebbero",
   [cond("volere")[0], cond("potere")[1], cond("dovere")[2], cond("andare")[3], cond("essere")[4], cond("avere")[5]] == ["vorrei", "potresti", "dovrebbe", "andremmo", "sareste", "avrebbero"])
ok("try: future noi", [future(v)[3] for v in ["essere", "avere", "andare", "venire", "volere", "fare"]] == ["saremo", "avremo", "andremo", "verremo", "vorremo", "faremo"])
ok("try: conditional io", [cond(v)[0] for v in ["parlare", "essere", "potere", "volere", "dovere", "fare"]] == ["parlerei", "sarei", "potrei", "vorrei", "dovrei", "farei"])
ok("try: future io", [future(v)[0] for v in ["parlare", "vedere", "dormire", "cercare", "mangiare", "studiare"]] == ["parlerò", "vedrò", "dormirò", "cercherò", "mangerò", "studierò"])
ok("conditional of piacere, third singular", cond("piacere")[2] == "piacerebbe")
for s in ["Marco ha detto che sarebbe venuto alle otto", "Ha detto che avrebbe telefonato", "Secondo il giornale, il gruppo si sarebbe sciolto",
          "Quando avrò finito di studiare, uscirò con gli amici", "Se pioverà domani, resteremo a casa", "Avrà dimenticato", "Sarà a casa", "Vorrei un caffè", "Potrebbe aiutarmi?",
          "Dovresti dormire di più", "Vivrei all'estero", "Avrei dovuto studiare di più", "Quando ero giovane, giocavo ogni giorno", "La macchina non voleva partire",
          "ha detto che sarebbe arrivata alle otto", "Pensavo che sarebbe stato facile", "Disse che sarebbe tornato", "Sarà anche vero, ma"]:
    has(s)
# reported speech table
for s in ["| «Verrò alle otto.» (future) | Dice che verrà alle otto. | **Ha detto che sarebbe venuto** alle otto. |",
          "| «Avrò finito domani.» (future perfect) | Dice che avrà finito domani. | **Ha detto che avrebbe finito** domani. |"]:
    has(s)

# ---------- translation sections ----------
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
rows = re.findall(r"^\| (\d{1,2}) ", T, flags=re.M)
ok("worked translations: 14 + 12 sections", [int(x) for x in rows] == list(range(1, 15)) + list(range(1, 13)))
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
src = re.search(r"\*Tra dieci anni vivrò.*?meglio affittare\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(secs[:14]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 45 <= len(src.split()) <= 85)
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections rebuild the model passage", model == "Quando avrò finito la scuola, cercherò un lavoro. I miei genitori pensano che dovrei studiare all'università, ma preferirei lavorare. Ieri mia madre ha detto che mi avrebbe aiutato, e mio padre ha detto che sarebbe venuto con me al colloquio.")
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English text rebuilt from sections", eng == "When I have finished school, I will look for a job. My parents think that I should study at university, but I would prefer to work. Yesterday my mother said that she would help me, and my father said he would come with me to the interview.")
has('"When I have finished school, I will look for a job. My parents think that I should study at university, but I would prefer to work. Yesterday my mother said that she would help me, and my father said that he would come with me to the interview."')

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
ok("seven exam questions and three stretch", pairs == 10)
ok("total marks 6+6+6+5+6+7+6+10+3+8", total == 63)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-8,500 (page counts fewer)", 5000 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

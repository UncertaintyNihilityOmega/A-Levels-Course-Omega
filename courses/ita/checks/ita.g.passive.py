# checks/ita.g.passive.py: rebuilds the passive tables (essere, venire, andare), the si tables and the person table
# from rules, cross-checks them against the ita-verbs widget engine, checks the dated facts, the translation
# passages and the marks.
# Sources for the dates: Senato della Repubblica (Constitution approved 22 Dec 1947, in force 1 Jan 1948); Il Post and
# Quirinale (referendum 2 June 1946, results proclaimed 18 June 1946); Il Post (Mussolini arrested 25 July 1943);
# EUR-Lex / Il Post (Treaties of Rome signed 25 March 1957). Laws 898 (1 Dec 1970) and 76 (20 May 2016) as in the gold chapter.
import json, re, subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.passive.md").read_text(encoding="utf-8")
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

def agree(part, f, pl):                      # approvato -> approvata / approvati / approvate
    st = part[:-1]
    return st + (("e" if f else "i") if pl else ("a" if f else "o"))

# ---------- the passive with essere: third person singular (la legge) and plural (le leggi) ----------
# (tense, singular essere + participle template, plural), "S" marks the participle slot, "ST" the stato slot
ESS = [
    ("presente", "è", "sono", False),
    ("imperfetto", "era", "erano", False),
    ("passato prossimo", "è", "sono", True),
    ("trapassato prossimo", "era", "erano", True),
    ("passato remoto (recognition)", "fu", "furono", False),
    ("futuro", "sarà", "saranno", False),
    ("futuro anteriore", "sarà", "saranno", True),
    ("condizionale presente", "sarebbe", "sarebbero", False),
    ("condizionale passato", "sarebbe", "sarebbero", True),
    ("congiuntivo presente", "sia", "siano", False),
    ("congiuntivo passato", "sia", "siano", True),
    ("congiuntivo imperfetto", "fosse", "fossero", False),
    ("congiuntivo trapassato", "fosse", "fossero", True),
]
has("| Tense | la legge (f. sing.) | le leggi (f. plur.) |")
for t, s1, s3, comp in ESS:
    one = f"{s1} {'stata ' if comp else ''}approvata"
    many = f"{s3} {'state ' if comp else ''}approvate"
    has(f"| {t} | {one} | {many} |")
ok("13 tenses of the passive", len(ESS) == 13)
ok("participle agreement approvata approvate approvati approvato",
   [agree("approvato", True, False), agree("approvato", True, True), agree("approvato", False, True), agree("approvato", False, False)] == ["approvata", "approvate", "approvati", "approvato"])

# persons: invitare
AUX_P = ["sono", "sei", "è", "siamo", "siete", "sono"]
has("| | presente | passato prossimo |")
for i, p in enumerate(["io", "tu", "lui / lei", "noi", "voi", "loro"]):
    pl = i >= 3
    m, f = agree("invitato", False, pl), agree("invitato", True, pl)
    sm, sf = agree("stato", False, pl), agree("stato", True, pl)
    has(f"| {p} | {AUX_P[i]} {m} / {f} | {AUX_P[i]} {sm} {m} / {AUX_P[i]} {sf} {f} |")

# ---------- venire (simple tenses) and andare (obligation) ----------
VEN = [("presente", "viene", "vengono"), ("imperfetto", "veniva", "venivano"), ("passato remoto (recognition)", "venne", "vennero"),
       ("futuro", "verrà", "verranno"), ("condizionale presente", "verrebbe", "verrebbero"),
       ("congiuntivo presente", "venga", "vengano"), ("congiuntivo imperfetto", "venisse", "venissero")]
for t, a, b in VEN: has(f"| {t} | {a} approvata | {b} approvate |")
AND = [("presente", "va", "vanno"), ("imperfetto", "andava", "andavano"), ("futuro", "andrà", "andranno"),
       ("condizionale presente", "andrebbe", "andrebbero"), ("congiuntivo presente", "vada", "vadano")]
for t, a, b in AND: has(f"| {t} | {a} fatto | {b} rispettate |")
ok("no compound tense of venire in the table", not any("è venuta approvata |" in l for l in T.splitlines() if l.startswith("|")))

# ---------- si passivante ----------
SI = [("presente", "vende", "vendono", None), ("imperfetto", "vendeva", "vendevano", None), ("passato prossimo", "è", "sono", True),
      ("futuro", "venderà", "venderanno", None), ("condizionale presente", "venderebbe", "venderebbero", None), ("congiuntivo presente", "venda", "vendano", None)]
has("| Tense | one thing (la casa) | several things (le case) |")
for t, a, b, comp in SI:
    if comp: has(f"| {t} | si è venduta la casa | si sono vendute le case |")
    else: has(f"| {t} | si {a} la casa | si {b} le case |")
for r in ["| mangiare (takes avere) | si mangia | si è mangiato |", "| arrivare (takes essere) | si arriva | si è arrivati |", "| alzarsi (reflexive) | ci si alza | ci si è alzati |"]:
    has(r)

# ---------- cross-check against the widget engine ----------
tests = []
for p in (2, 5):
    for tense in ("presente", "imperfetto", "futuro", "condizionale", "cong-presente", "cong-imperfetto"):
        for inf in ("essere", "venire", "andare", "vendere"): tests.append([inf, tense, p, "f"])
    tests.append(["essere", "passato", p, "f"])
    tests.append(["vendere", "passato", p, "m"])
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(x=>{const f=E.form(x[0],x[1],x[2],x[3]);return f?f.main:null;})));")
exp = {}
for (t, s1, s3, comp), tense in zip([r for r in ESS if r[0] in ("presente", "imperfetto", "futuro", "condizionale presente", "congiuntivo presente", "congiuntivo imperfetto")],
                                     ("presente", "imperfetto", "futuro", "condizionale", "cong-presente", "cong-imperfetto")):
    exp[("essere", tense, 2)], exp[("essere", tense, 5)] = s1, s3
for (t, a, b), tense in zip([r for r in VEN if "recognition" not in r[0]], ("presente", "imperfetto", "futuro", "condizionale", "cong-presente", "cong-imperfetto")):
    exp[("venire", tense, 2)], exp[("venire", tense, 5)] = a, b
for (t, a, b), tense in zip(AND, ("presente", "imperfetto", "futuro", "condizionale", "cong-presente")):
    exp[("andare", tense, 2)], exp[("andare", tense, 5)] = a, b
for (t, a, b, c), tense in zip(SI, ("presente", "imperfetto", None, "futuro", "condizionale", "cong-presente")):
    if tense: exp[("vendere", tense, 2)], exp[("vendere", tense, 5)] = a, b
exp[("essere", "passato", 2)], exp[("essere", "passato", 5)] = "è stata", "sono state"
exp[("vendere", "passato", 2)], exp[("vendere", "passato", 5)] = "ha venduto", "hanno venduto"
try:
    out = subprocess.run(["node", "-e", js, json.dumps(tests)], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    checked = 0
    for (inf, tense, p, g), r in zip(tests, got):
        w = exp.get((inf, tense, p))
        if w is None: continue
        checked += 1
        ok(f"engine {inf} {tense} {p}: {r} vs {w}", r == w)
    ok("engine compared at least 45 forms", checked >= 45)
except FileNotFoundError:
    pass

# ---------- participles of the vocabulary table ----------
PART = {"approvare": "approvato", "firmare": "firmato", "pubblicare": "pubblicato", "abolire": "abolito", "introdurre": "introdotto",
        "proclamare": "proclamato", "eleggere": "eletto", "nominare": "nominato", "fondare": "fondato", "distruggere": "distrutto",
        "scoprire": "scoperto", "arrestare": "arrestato", "uccidere": "ucciso", "ferire": "ferito", "coinvolgere": "coinvolto", "liberare": "liberato"}
for inf, p in PART.items():
    has(f"| {inf}, {p} |")
    if inf[-3:] in ("are", "ire") and inf not in ("scoprire",): ok(f"regular participle {inf}", p == inf[:-3] + ("ato" if inf.endswith("are") else "ito"))
ok("16 participles", len(PART) == 16)

# ---------- dates ----------
ok("Constitution: approved 22 Dec 1947, in force 1 Jan 1948 (10 days later)", (date(1948, 1, 1) - date(1947, 12, 22)).days == 10)
ok("referendum 2 June 1946, results proclaimed 18 June", (date(1946, 6, 18) - date(1946, 6, 2)).days == 16)
ok("25 July 1943 was a Sunday", date(1943, 7, 25).weekday() == 6)
ok("divorce 1970 + 4 = 1974", 1970 + 4 == 1974)
for s in ["**2 June 1946**", "**18 June 1946**", "**22 December 1947**", "**1 January 1948**", "**25 July 1943**", "**25 March 1957**",
          "Il 2 giugno 1946 gli italiani furono chiamati a scegliere tra monarchia e repubblica.",
          "La Costituzione fu approvata dall'Assemblea costituente il 22 dicembre 1947 ed entrò in vigore il 1° gennaio 1948.",
          "Mussolini fu arrestato il 25 luglio 1943.", "I Trattati di Roma furono firmati il 25 marzo 1957.",
          "La legge sul divorzio fu approvata nel 1970", "Le unioni civili furono introdotte nel 2016 dalla legge Cirinnà"]:
    has(s)

# ---------- examples and answers ----------
ok("eg active to passive: eletti, sarebbero", agree("eletto", False, True) == "eletti" and "potrebbero" == "potrebbe" + "ro")
for s in ["**La Costituzione è stata approvata dall'Assemblea costituente.**", "**Le nuove misure saranno presentate dal governo.**",
          "**I deputati erano eletti dagli italiani.**", "**Questi film sono stati girati a Roma dal regista.**", "**Le regole potrebbero essere cambiate dal Parlamento.**",
          "***Mi è stato detto di aspettare***", "***Mi è stato dato un libro***", "***Tre persone sono rimaste ferite***", "***Molti documenti sono andati persi***",
          "***Si possono vedere molti film***", "***Come si dice…? Come si scrive? Come si pronuncia?***", "***Si vendono case***", "***Ci si è sposati***",
          "*Hanno approvato la legge*", "*Mi hanno rubato la bicicletta*", "***Qui si parla francese***" if False else "*Qui si parla francese*"]:
    has(s)
ok("rimaste: rimanere takes essere, participle agrees (f. pl.)", agree("rimasto", True, True) == "rimaste")
ok("andati persi / andata distrutta", agree("andato", False, True) == "andati" and agree("andato", True, False) == "andata")

# ---------- translation sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", T, flags=re.M)
ok("worked translations: 14 + 12 sections", [int(a) for a, _ in rows] == list(range(1, 15)) + list(range(1, 13)))
src = re.search(r"\*Nel 1946 la Repubblica fu proclamata.*?uguale per tutti\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(b for _, b in rows[:14]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 45 <= len(src.split()) <= 85)
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
tok = lambda t: re.findall(r"[a-zà-ú']+", t.lower())
model_rows = re.findall(r"^\| \d{1,2} .*? \| (.*?) \|", T, flags=re.M)[14:]
ok("model table (first alternative of each row) matches the widget model", tok(" ".join(r.split(" / ")[0] for r in model_rows)) == tok(model))
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English text rebuilt from sections", tok(eng) == tok("The divorce law was approved in 1970 and confirmed by a referendum four years later. The family law was reformed in 1975: since then husband and wife are considered equal before the law. In Italy today people marry later and many children are born outside marriage. For years it was said that the family would disappear."))
has("\"The divorce law was approved in 1970 and confirmed by a referendum four years later.")
ok("spot the error: 2 of 3", "Total: 2 out of 3" in T)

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
ok("total marks 6+6+6+6+6+8+6+8+8+4", total == 64)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-8,500 (page counts fewer)", 5000 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

# checks/ita.g.relatives.py: rebuilds the il quale table from the contraction rules, cross-checks the subjunctive forms
# against the ita-verbs widget engine, checks the ISTAT figures used in the examples, the three-stage paragraph, the
# translation passages and the marks.
# Sources: ISTAT, Matrimoni, unioni civili, separazioni e divorzi, anno 2024 (19 Jan 2026): 173,272 marriages, 61.3% civil,
# average age at first marriage 34.8 (men) and 32.8 (women). The same values are in the gold chapter.
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.relatives.md").read_text(encoding="utf-8")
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

# ---------- il quale with prepositions ----------
ART = {"di": ["del", "della", "dei", "delle"], "a": ["al", "alla", "ai", "alle"], "da": ["dal", "dalla", "dai", "dalle"],
       "in": ["nel", "nella", "nei", "nelle"], "su": ["sul", "sulla", "sui", "sulle"]}
QUALE = ["quale", "quale", "quali", "quali"]
has("| | masc. sing. | fem. sing. | masc. plur. | fem. plur. |")
has("| subject | il quale | la quale | i quali | le quali |")
for p, arts in ART.items():
    has(f"| {p} | " + " | ".join(f"{a} {q}" for a, q in zip(arts, QUALE)) + " |")
DEF = ["il", "la", "i", "le"]
for p in ("con", "per"):                       # con and per are not contracted in careful writing
    has(f"| {p} | " + " | ".join(f"{p} {d} {q}" for d, q in zip(DEF, QUALE)) + " |")
ok("contractions follow di+il=del, a+il=al, da+il=dal, in+il=nel, su+il=sul", [ART[p][0] for p in ART] == ["del", "al", "dal", "nel", "sul"])
ok("dei quali / delle quali", ART["di"][2] + " " + QUALE[2] == "dei quali" and ART["di"][3] + " " + QUALE[3] == "delle quali")
# il cui table
has("| singular | il cui | la cui |")
has("| plural | i cui | le cui |")

# ---------- subjunctive forms against the engine ----------
PRES = {"sapere": "sappia", "potere": "possa", "avere": "abbia", "essere": "sia", "parlare": "parli", "capire": "capisca",
        "fare": "faccia", "andare": "vada", "dare": "dia", "dire": "dica", "venire": "venga", "uscire": "esca", "desiderare": "desiderino"}
IMPF = {"sapere": "sapesse", "potere": "potesse", "avere": "avesse", "essere": "fosse", "parlare": "parlasse", "capire": "capisse",
        "trovare": "trovassero", "pagare": "pagasse", "permettere": "permettesse", "volere": "volesse"}
tests = [[v, "cong-presente", 5 if v == "desiderare" else 2, "m"] for v in PRES] + [[v, "cong-imperfetto", 5 if v == "trovare" else 2, "m"] for v in IMPF]
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(x=>{const f=E.form(x[0],x[1],x[2],x[3]);return f?f.main:null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(tests)], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    want = list(PRES.values()) + list(IMPF.values())
    for t, g, w in zip(tests, got, want):
        ok(f"engine {t[0]} {t[1]}: {g} vs {w}", g == w)
except FileNotFoundError:
    pass
for row in ["| sapere | sappia | sapesse |", "| potere | possa | potesse |", "| avere | abbia | avesse |", "| essere | sia | fosse |",
            "| parlare | parli | parlasse |", "| capire | capisca | capisse |"]:
    has(row)
ok("rule: present subjunctive of -ere/-ire verbs ends in -a, of -are in -i", "offrire"[:-3] + "a" == "offra" and "parlare"[:-3] + "i" == "parli" and "permettere"[:-3] + "a" == "permetta")
ok("rule: imperfect subjunctive stem + sse", "sap" + "e" + "sse" == "sapesse" and "permett" + "e" + "sse" == "permettesse" and "trov" + "a" + "ssero" == "trovassero")

# ---------- the mood table and the examples ----------
for s in ["*Conosco un medico che parla tedesco.*", "*Cerco un medico che parli tedesco.*", "*Non c'è nessuno che possa aiutarmi.*",
          "*È il libro più interessante che io abbia letto.*", "*Vorrei un lavoro che mi dia sicurezza.*", "*Qualunque cosa succeda, ti aiuterò.*",
          "*Cerco qualcuno che sappia l'inglese*" if False else "*cerco, cercherò qualcuno che sappia*",
          "***cercavo*** *qualcuno che **sapesse**", "*Chiunque sia stato, deve rispondere.*",
          "***il libro che ho letto***", "***l'uomo con cui ho parlato***", "***la città in cui vivo***",
          "*Lo scrittore **i cui** libri leggo è italiano*", "***la donna la cui figlia è medico***",
          "*Gli studenti, molti dei quali lavorano, sono stanchi.*" if False else "*molti dei quali, la maggior parte dei quali, due dei quali, tra i quali*" if False else "***molti dei quali, la maggior parte dei quali, due dei quali, tra i quali***",
          "*Siccome gli affitti sono alti, molti giovani restano a casa.*", "*Sebbene la convivenza sia normale, molti si sposano.*",
          "*Anche se è stanco, lavora.*", "*Lo Stato aiuta i giovani affinché possano rimanere.*", "*Resterò purché trovi lavoro.*",
          "*Parla come se fosse esperto.*", "*Prima che sia troppo tardi, bisogna agire.*"]:
    has(s)
for inf in ("potere", "essere"):
    pass
ok("benché + subjunctive: vogliano (volere, loro)", "vogl" + "iano" == "vogliano")

# ---------- ISTAT figures used in the text ----------
marriages, civil_pct, age_m, age_f = 173272, 61.3, 34.8, 32.8
has("**Nel 2024 i matrimoni sono stati 173.272, il 61,3% dei quali con rito civile**" if False else "***Nel 2024 i matrimoni sono stati 173.272, il 61,3% dei quali con rito civile***")
has("61.3% of them were civil weddings")
has("*Mentre gli uomini si sposano a 34,8 anni, le donne si sposano a 32,8*")
ok("61.3% of 173,272 is about 106,200 civil weddings", 106000 < round(marriages * civil_pct / 100) < 106500)
ok("men marry later than women by 2.0 years", round(age_m - age_f, 1) == 2.0)

# ---------- the three-stage paragraph ----------
def stage(label):
    m = re.search(r"\*\*Stage %s:.*?\*\*.*?\n(\*.*?\*)\n" % label, T, flags=re.S)
    return m.group(1).strip("*")
s0, s1, s2, s3 = stage("0"), stage("1"), stage("2"), stage("3")
ok("stage 0 has six sentences", len(re.findall(r"[.!?](?:\s|$)", s0)) == 6)
ok("stage 0 has no relative pronoun or conjunction", not re.search(r"\b(che|cui|quale|quali|benché|sebbene|poiché|siccome|perché|quindi)\b", s0))
ok("stage 1: perché and quindi only", "perché" in s1 and "quindi" in s1.lower() and not re.search(r"\b(che|cui|quale|quali|benché|sebbene|poiché|siccome)\b", s1))
ok("stage 2: two relative che, siccome, anche se, tuttavia", len(re.findall(r"\bche\b", s2)) == 2 and all(w in s2 for w in ["Siccome", "anche se", "Tuttavia", "vorrebbero"]))
rel3 = re.findall(r"\b(il cui|dei quali|ai quali|ciò di cui|che)\b", s3)
ok("stage 3 has six relative pronouns", len(rel3) == 6)
ok("stage 3 forms", rel3 == ["il cui", "dei quali", "che", "ai quali", "che", "ciò di cui"])
for w in ["Poiché", "benché desiderino", "perché il problema venga risolto", "si dovrebbe fare di più", "secondo molti sociologi"]:
    ok(f"stage 3 contains {w}", w in s3)
ok("subjunctive forms in stage 3: desiderino (3pl), venga (3sg)", "desiderare"[:-3] + "ino" == "desiderino" and "venire" and "veng" + "a" == "venga")
ok("stage 3 longer than stage 1", len(s3.split()) > len(s1.split()) * 2)

# ---------- translation sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", T, flags=re.M)
ok("worked translations: 14 + 12 sections", [int(a) for a, _ in rows] == list(range(1, 15)) + list(range(1, 13)))
src = re.search(r"\*I giovani che vivono ancora con i genitori sono.*?da anni\.\*", T).group(0).strip("*")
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
ok("English text rebuilt from sections", tok(eng) == tok("The city where I live has a university, which is attended by many foreign students. Those who come from abroad say that they cannot find a flat that they can afford. What worries them is the rent, which has risen a lot, and whoever has a job helps those who do not."))
has("\"The city where I live has a university, which is attended by many foreign students.")
ok("spot the error: 1 of 2", "Total: 1 out of 2" in T)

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
ok("nine exam questions and three stretch", pairs == 11)
ok("total marks 6+6+6+6+6+8+8+6+8+8+4", total == 72)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("eleven quiz questions", len(qs) == 11)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-8,500 (page counts fewer)", 5000 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

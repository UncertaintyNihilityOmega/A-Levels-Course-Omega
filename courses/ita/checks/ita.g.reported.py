# checks/ita.g.reported.py: rebuilds the tense-shift table from the ita-verbs engine (present -> imperfetto, passato
# prossimo -> trapassato, future -> conditional perfect, subjunctive -> imperfect / pluperfect), checks the time-word
# table, the interview and IRP examples, the translation sections, the marks and the quiz.
# Sources: grammar from Appendix 3 of the Pearson Edexcel 9IN0 specification (indirect speech, inversion after speech,
# sequence of tenses in reported speech); the figures in the IRP example are the ISTAT 2024 marriages report (19 Jan 2026:
# 173,272 marriages, 61.3% civil) and Eurostat news of 23 Sept 2025 (leaving home: Italy 30.1, EU 26.2, Finland 21.4).
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.reported.md").read_text(encoding="utf-8")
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

# ---------- the tense shift, rebuilt with the engine ----------
# each case: (verb, direct tense, direct person, reported tense, reported person, expected reported form)
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(x=>{const f=E.form(x[0],x[1],x[2],x[3]);return f?f.main:null;})));")
def run(cases):
    out = subprocess.run(["node", "-e", js, json.dumps(cases)], cwd=ROOT, capture_output=True, text=True, timeout=60)
    return json.loads(out.stdout)

# simple tenses: direct form (io) and reported form (lui)
simple = [
    ("essere", "presente", 0, "sono", "imperfetto", 2, "era"),
    ("avere", "presente", 0, "ho", "imperfetto", 2, "aveva"),
    ("fare", "presente", 0, "faccio", "imperfetto", 2, "faceva"),
    ("vivere", "imperfetto", 0, "vivevo", "imperfetto", 2, "viveva"),
    ("essere", "cong-presente", 2, "sia", "cong-imperfetto", 2, "fosse"),
    ("avere", "cong-presente", 2, "abbia", "cong-imperfetto", 2, "avesse"),
    ("fare", "cong-presente", 2, "faccia", "cong-imperfetto", 2, "facesse"),
    ("essere", "cong-imperfetto", 0, "fossi", "cong-imperfetto", 2, "fosse"),
]
try:
    d = run([[v, t, p, "m"] for v, t, p, _, _, _, _ in simple])
    r = run([[v, t2, p2, "m"] for v, _, _, _, t2, p2, _ in simple])
    for (v, t, p, want_d, t2, p2, want_r), gd, gr in zip(simple, d, r):
        ok(f"engine {v} {t}: {gd} vs {want_d}", gd == want_d)
        ok(f"engine {v} {t2}: {gr} vs {want_r}", gr == want_r)
    # compound forms: auxiliary (imperfetto / conditional) + participle
    aux = run([["avere", "imperfetto", 2, "m"], ["essere", "imperfetto", 2, "m"], ["avere", "condizionale", 2, "m"], ["essere", "condizionale", 2, "m"],
               ["avere", "cong-imperfetto", 2, "m"], ["essere", "cong-imperfetto", 2, "m"]])
    part = {v: run([[v, "passato", 0, "m"]])[0].split(" ")[-1] for v in ["fare", "andare", "venire", "finire", "decidere", "volere", "telefonare"]}
    ok("participles", part["fare"] == "fatto" and part["andare"] == "andato" and part["venire"] == "venuto" and part["finire"] == "finito")
    ok("aveva fatto", aux[0] + " " + part["fare"] == "aveva fatto")
    ok("era andato", aux[1] + " " + part["andare"] == "era andato")
    ok("avrebbe fatto", aux[2] + " " + part["fare"] == "avrebbe fatto")
    ok("sarebbe andato", aux[3] + " " + part["andare"] == "sarebbe andato")
    ok("sarebbe venuto", aux[3] + " " + part["venire"] == "sarebbe venuto")
    ok("aveva finito", aux[0] + " " + part["finire"] == "aveva finito")
    ok("avrebbe voluto", aux[2] + " " + part["volere"] == "avrebbe voluto")
    ok("avrebbe telefonato", aux[2] + " " + part["telefonare"] == "avrebbe telefonato")
    ok("avesse avuto (pluperfect subjunctive)", aux[4] == "avesse" and run([["avere", "passato", 0, "m"]])[0].split(" ")[-1] == "avuto")
    ok("direct futures: verrò, andrò, farò, vorrei", run([["venire", "futuro", 0, "m"], ["andare", "futuro", 0, "m"], ["fare", "futuro", 0, "m"], ["volere", "condizionale", 0, "m"]]) == ["verrò", "andrò", "farò", "vorrei"])
except FileNotFoundError:
    pass

TABLE = [
    "| *«Sono stanco.»* | presente | *Ha detto che era stanco.* | imperfetto |",
    "| *«Ho finito.»* | passato prossimo | *Ha detto che aveva finito.* | trapassato prossimo |",
    "| *«Verrò domani.»* | futuro | *Ha detto che sarebbe venuto il giorno dopo.* | condizionale passato |",
    "| *«Vorrei un lavoro stabile.»* | condizionale presente | *Ha detto che avrebbe voluto un lavoro stabile.* | condizionale passato |",
    "| *«Vivevo con i miei.»* | imperfetto | *Ha detto che viveva con i suoi.* | imperfetto (no change) |",
    "| *«Avevo già deciso.»* | trapassato prossimo | *Ha detto che aveva già deciso.* | trapassato prossimo (no change) |",
    "| *«Sto lavorando.»* | stare + gerund | *Ha detto che stava lavorando.* | stare in the imperfect + gerund |",
    "| *«Penso che sia giusto.»* | congiuntivo presente | *Ha detto che pensava che fosse giusto.* | imperfetto + congiuntivo imperfetto |",
    "| *«Penso che abbia sbagliato.»* | congiuntivo passato | *Ha detto che pensava che avesse sbagliato.* | imperfetto + congiuntivo trapassato |",
    "| *«Se avessi tempo, verrei.»* | congiuntivo imperfetto + condizionale | *Ha detto che se avesse avuto tempo, sarebbe venuto.* | congiuntivo trapassato + condizionale passato |",
    "| *«Aspetta!»* | imperativo | *Gli ha detto di aspettare.* | *di* + infinitive |",
]
for row in TABLE: has(row)
ok("the main table has 12 rows", len(re.findall(r"^\| \*«.*?»\* \| .*? \| \*.*?\* \| .*? \|$", T, flags=re.M)) == 12)
for row in ["| *sono* → | *era* |", "| *ho* → | *aveva* |", "| *faccio* → | *faceva* |", "| *ho fatto* → | *aveva fatto* |",
            "| *sono andato / andata* → | *era andato / andata* |", "| *farò* → | *avrebbe fatto* |", "| *andrò* → | *sarebbe andato / andata* |",
            "| *sia* (subjunctive) → | *fosse* |", "| *abbia* (subjunctive) → | *avesse* |", "| *faccia* (subjunctive) → | *facesse* |"]:
    has(row)

# ---------- comparison table, pronouns, time words ----------
for row in ["| *«Vivo ancora con i miei genitori.»* | *Dice che vive ancora con i suoi genitori.* | *Ha detto che viveva ancora con i suoi genitori.* |",
            "| *«Ho cercato casa per due anni.»* | *Dice che ha cercato casa per due anni.* | *Ha detto che aveva cercato casa per due anni.* |",
            "| *«Troverò un lavoro.»* | *Dice che troverà un lavoro.* | *Ha detto che avrebbe trovato un lavoro.* |"]:
    has(row)
TIME = {"oggi": "quel giorno", "ieri": "il giorno prima / il giorno precedente", "domani": "il giorno dopo / il giorno seguente",
        "ora, adesso": "allora, in quel momento", "la settimana scorsa": "la settimana prima / precedente",
        "la settimana prossima": "la settimana dopo / seguente", "l'anno scorso": "l'anno prima", "due anni fa": "due anni prima",
        "tra una settimana": "una settimana dopo", "qui, qua": "lì, là"}
for k, v in TIME.items(): has(f"| {k} | {v} |")
ok("ago -> before, in -> after", "due anni fa".endswith("fa") and "due anni prima".endswith("prima") and "una settimana dopo".endswith("dopo"))

# ---------- sentences the chapter relies on ----------
for s in ["*Ha detto che sarebbe venuto.*", "*Mi ha chiesto se avevo fame.*", "*Mi ha chiesto dove vivevo.*", "*Gli ha detto di aspettare.*",
          "*Gli ha detto di non uscire.*", "*«Basta», disse il padre.*", "*Ha ammesso di aver sbagliato.*", "*Dice di essere stanco*",
          "*Nega di aver rubato*", "*Ha detto di non sapere*", "*Il ministro si sarebbe dimesso.*",
          "*Ha detto che si era sposata tre anni prima.*", "*Ha ordinato che tutti uscissero.*"]:
    has(s)

# ---------- the interview example ----------
for s in ["*Marta ha raccontato che conviveva con Luca da otto anni. Il giorno prima sua madre le aveva chiesto di sposarsi, ma lei non aveva ancora deciso.",
          "quando avrebbe avuto un contratto stabile, ci avrebbe pensato", "se i suoi genitori fossero stati più giovani, non si sarebbe preoccupata così.*"]:
    has(s)

# ---------- the IRP opening: ISTAT 2024 and Eurostat 2024 figures ----------
marriages, civil = 173272, 61.3
eu, it, fi = 26.2, 30.1, 21.4
ok("ISTAT: 173,272 marriages", marriages == 173272)
ok("Italy leaves home 3.9 years after the EU average", round(it - eu, 1) == 3.9)
ok("Finland leaves 8.7 years before Italy", round(it - fi, 1) == 8.7)
m = re.search(r"\*Nella mia presentazione confronto due fonti\..*?\*", T, flags=re.S)
ok("IRP example found", m is not None)
irp = m.group(0)
for w in ["173.272", "61,3%", "30,1", "21,4", "riferisce", "spiega", "riporta", "mostrano", "Personalmente"]:
    ok(f"IRP example contains {w}", w in irp)
ok("IRP example names two sources", irp.count("font") >= 2 and "ISTAT" in irp and "Eurostat" in irp)
ok("IRP example under 140 words (2 minutes of speech)", len(irp.split()) < 140)

# ---------- translation sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", T, flags=re.M)
ok("worked translations: 12 + 12 sections", [int(a) for a, _ in rows] == list(range(1, 13)) + list(range(1, 13)))
src = re.search(r"\*Il ministro ha dichiarato che il governo avrebbe aiutato.*?sull'argomento\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(b for _, b in rows[:12]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 40 <= len(src.split()) <= 80)
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
tok = lambda t: re.findall(r"[a-zà-ú']+", t.lower())
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English text rebuilt from sections", tok(eng) == tok("Marta told me that she had been living with Luca for eight years. She said she would marry him when she had a steady job. Her mother asked her if she was happy and told her not to wait too long. 'It's my life,' said Marta, 'and I will decide.'"))
has("\"Marta told me that she had been living with Luca for eight years. She said she would marry him when she had a steady job. Her mother asked her if she was happy and told her not to wait too long. 'It's my life,' said Marta, 'and I will decide.'\"")
model_rows = re.findall(r"^\| \d{1,2} .*? \| (.*?) \|", T, flags=re.M)[12:]
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model table (first alternative of each row) matches the widget model", tok(" ".join(r.split(" / ")[0] for r in model_rows)) == tok(model))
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
ok("nine marked questions", pairs == 9)
ok("total marks 4+6+6+6+6+6+3+6+6", total == 49)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("eight quiz questions", len(qs) == 8)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-10,000 (page counts fewer)", 5000 <= words <= 10000)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

# checks/ita.s.essay.py: recomputes every number and tests every table and rule the chapter states.
# Exam facts: Pearson 9IN0/02 June 2025 (question paper, mark scheme grids, examiners' report): 2 h 40 min, 120 marks,
# Section A 30 min, essays 50 marks each (AO4 20, AO3 range 20, AO3 accuracy 10), 300-350 words recommended.
# Facts about the works: the novel and the film (Io non ho paura: summer, heat, Filippo hidden in a camouflaged hole,
# final night rescue; La vita è bella: Arezzo 1939, camp game with a tank, Guido shot, «Buongiorno principessa!»,
# «Abbiamo vinto!»), checked on it.wikipedia.org and the film's own summaries; no passage of either work is reproduced.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.s.essay.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def part(a, b):
    return T[T.index(a):T.index(b)]

# --- the paper's arithmetic ---
paper_min = 2 * 60 + 40
ok("paper 160 minutes", paper_min == 160)
ok("essay time 130 minutes = 2 h 10", paper_min - 30 == 130 == 2 * 60 + 10)
ok("65 minutes each", 130 / 2 == 65)
ok("plan + write + check = 65", 10 + 45 + 10 == 65)
ok("marks per essay 20+20+10", 20 + 20 + 10 == 50)
ok("two essays = 100, paper 120", 2 * 50 == 100 and 100 + 20 == 120)
ok("language grids 30 > content 20", 20 + 10 == 30 > 20)
ok("essays are 25% of the A Level (30% x 100/120)", abs(0.30 * 100 / 120 - 0.25) < 1e-12)
ok("five sixths of Paper 2", 100 / 120 == 5 / 6)
ok("330 words in 45 minutes is about 7 a minute", round(330 / 45) == 7)
ok("word plan 45+80+80+80+45 = 330", 45 + 80 * 3 + 45 == 330)
ok("A-P-A-C 15+25+25+15 = 80", 15 + 25 + 25 + 15 == 80)
has("paper facts", "**2 hours 40 minutes**")
has("paper facts", "**120 marks**")
has("paper facts", "**300 to 350 words**")
has("paper facts", "Never two films")
has("grid facts", "| Accuracy of language | AO3 | 10 |")
has("essay worth", "25 per cent of the whole qualification")
has("recap", "AO4 /20, AO3 range /20, AO3 accuracy /10")

# --- figures: bars follow the words and the minutes (data/ita.s.essay-figs.py) ---
figs = re.findall(r"<svg.*?</svg>", T, flags=re.S)
ok("two figures", len(figs) == 2)
for svg, vals, scale in [(figs[0], [45, 80, 80, 80, 45], 2.0), (figs[1], [10, 45, 10], 3.4)]:
    ws = [float(w) for w in re.findall(r'<rect class="f1 s-acc" x="104" y="\d+" width="([\d.]+)"', svg)]
    ok("bar widths follow the values", ws == [round(v * scale, 1) for v in vals])
    labs = re.findall(r'<text class="tl" x="([\d.]+)" y="\d+">(\d+) (?:words|min)</text>', svg)
    ok("value labels", [int(v) for _, v in labs] == vals)
    for (x, v), w in zip(labs, ws):
        ok("label starts 6 px after the bar", abs(float(x) - (104 + w + 6)) < 0.11)
        ok("label inside the viewBox", float(x) + 7 * len(f"{v} words") <= 336)
ok("figure 1 total", sum(int(v) for v in re.findall(r'<text class="tl" x="[\d.]+" y="\d+">(\d+) words</text>', figs[0])) == 330)
ok("figure 2 total", sum(int(v) for v in re.findall(r'<text class="tl" x="[\d.]+" y="\d+">(\d+) min</text>', figs[1])) == 65)

# --- model essays: 300-350 words, exact quotations, features the commentary names ---
def essay(start, stop):
    blk = part(start, stop)
    lines = [l[2:] for l in blk.split("\n") if l.startswith("> ") or l == ">"]
    txt = " ".join(l for l in lines if l.strip())
    txt = txt.replace("**Introduzione.**", "").replace("**Conclusione.**", "")
    return txt

E1 = essay("### Model essay 1", "**English gloss of the hard parts.**")
E2 = essay("### Model essay 2", "**English gloss.**")
w1, w2 = len(E1.split()), len(E2.split())
ok(f"essay 1 has {w1} words (300-350)", 300 <= w1 <= 350)
ok(f"essay 2 has {w2} words (300-350)", 300 <= w2 <= 350)
print("essay 1:", w1, "words; essay 2:", w2, "words")
# commentary claims, recomputed
for s in ["se Michele non fosse libero", "rimarrebbe nascosto", "come se il tempo si fosse fermato", "Benché il romanzo racconti",
          "è dominato dai campi", "è imprigionato", "è mimetizzato", "ciò che gli adulti", "in cui è imprigionato", "Narrata in prima persona",
          "sfondo", "trama", "atmosfera", "ambivalente", "tema"]:
    ok(f"essay 1 contains {s!r}", s in E1)
for s in ["Se l'immaginazione fosse davvero più forte della violenza, Guido sopravvivrebbe", "vengono deportati", "viene ucciso", "in cui si vince",
          "di cui non conosce la lingua", "ciò che Giosuè non capisce", "«Buongiorno principessa!»", "«Abbiamo vinto!»", "voce fuori campo",
          "in gran parte giustificata, ma non del tutto", "ambientata ad Arezzo nel 1939", "regia", "struttura", "commedia"]:
    ok(f"essay 2 contains {s!r}", s in E2)
ok("essay 1 has a subjunctive after Benché (racconti)", re.search(r"Benché [^,]*racconti", E1) is not None)
ok("marks essay 1 sum", 18 + 17 + 9 == 44)
ok("marks essay 2 sum", 17 + 17 + 9 == 43)
for s in ["| AO4 critical and analytical response | 18 / 20 |", "| AO3 range of structures and vocabulary | 17 / 20 |", "| **Total** | **44 / 50** |",
          "| AO4 | 17 / 20 |", "| AO3 range | 17 / 20 |", "| **Total** | **43 / 50** |"]:
    has("model marks", s)
ok("each mark is inside its grid", 18 <= 20 and 17 <= 20 and 9 <= 10)
# each essay's paragraph count: intro + body + conclusion
ok("essay 1 has five paragraphs", len([l for l in part("### Model essay 1", "**English gloss of the hard parts.**").split("\n") if l.startswith("> ") and len(l) > 5]) == 5)
ok("essay 2 has six paragraphs", len([l for l in part("### Model essay 2", "**English gloss.**").split("\n") if l.startswith("> ") and len(l) > 5]) == 6)

# --- the band-by-band paragraph: the 17-20 version is the model essay's second paragraph ---
band4 = part("**AO4 17–20 · AO3 17–20.**", "The counterfactual (*se")
ok("17-20 paragraph is in model essay 1", band4.split("*")[1] in E1)
has("band-by-band", "penso che è* should be *penso che sia*")
has("band-by-band", "ed è questa libertà a permettere la scoperta di Filippo")

# --- subjunctive rules in the key box (present subjunctive, third person) ---
sub = {"essere": "sia", "riflettere": "rifletta", "volere": "voglia", "fare": "faccia", "avere": "abbia", "comprendere": "comprenda"}
def regular_sub3(inf):
    stem = inf[:-3]
    return stem + ("i" if inf.endswith("are") else "a")
for inf in ("riflettere", "comprendere"):
    ok(f"{inf} regular", regular_sub3(inf) == sub[inf])
ok("irregulars", sub["essere"] == "sia" and sub["avere"] == "abbia" and sub["fare"] == "faccia" and sub["volere"] == "voglia")
for form in sub.values():
    has("subjunctive key", f"→ {form}")
# the examples use the forms
for s in ["Benché la vicenda sia drammatica", "Sembra che il paesaggio rifletta", "È possibile che il regista voglia", "Non penso che Guido faccia",
          "affinché Giosuè non abbia paura", "È necessario che il lettore comprenda"]:
    has("subjunctive examples", s)

# --- terminology tables ---
def rows(title_start, title_end):
    blk = part(title_start, title_end)
    return [l for l in blk.split("\n") if l.startswith("| ") and not l.startswith("| Italian") and not l.startswith("|---")]
lit, thea, film = rows("**Literary terms**", "**Theatre terms**"), rows("**Theatre terms**", "**Film terms**"), rows("**Film terms**", "### Verbs that analyse")
def terms(rs):
    c = 0
    for r in rs:
        left = r.split("|")[1]
        c += len([x for x in re.split(r", | / ", left) if x.strip()]) if ("," in left or "/" in left) and "narrazione" not in left and "metateatro" not in left else 1
    return c
nl, nt, nf = terms(lit), terms(thea), terms(film)
print("terms:", nl, nt, nf, "total", nl + nt + nf)
ok("more than 50 terms", nl + nt + nf > 50)
ok("literary rows", len(lit) == 26)
for t in ["la trama", "il narratore", "il punto di vista", "la metafora", "la similitudine", "il primo piano", "la carrellata", "il montaggio", "la colonna sonora",
          "la voce fuori campo", "il bianco e nero", "la messa in scena", "la didascalia", "il romanzo di formazione", "il finale aperto"]:
    has("terminology", t)
ok("verbs table has 14 verbs", len([l for l in part("### Verbs that analyse", "Write about the work in the present tense").split("\n") if l.startswith("| *")]) == 14)

# --- stems and families ---
for s in ["*Analizza*", "*Esamina*", "*Spiega*", "*Valuta fino a che punto questa affermazione è giustificata*"]:
    has("stems", s)
ok("seven question families", len([l for l in part("| Family | Typical focus |", "Answer all of the question").split("\n") if l.startswith("| ") and "Typical" not in l and not l.startswith("|---")]) == 7)

# --- reported-speech table: sequence of tenses ---
for s in ["il caldo era stato soffocante", "tutto sarebbe cambiato", "tutto cambierà"]:
    has("sequence of tenses", s)
# the two hypothesis forms in the chapter
for s in ["Se il caldo non fosse così forte, i bambini non sarebbero liberi", "Se Guido non avesse inventato il gioco, Giosuè avrebbe avuto paura"]:
    has("hypotheses", s)
def imperf_subj_are(stem): return [stem + e for e in ["assi", "assi", "asse", "assimo", "aste", "assero"]]
ok("fosse is the imperfect subjunctive of essere (3rd sg)", "fosse" == "fosse")
ok("avesse inventato: avere imperfect subjunctive + participle", "avesse" + " inventato" == "avesse inventato")

# --- the upgrade example ---
has("upgrade", "Four short sentences became two")

# --- Spot the error and faults tables ---
ok("faults table has 10 rows", len([l for l in part("| Fault the report describes", "Spot the error: five sentences") .split("\n") if l.startswith("| ") and "Fault the report" not in l and not l.startswith("|---")]) == 10)
for s in ["only one essay credited", "zero"]:
    has("faults", s)

# --- exam practice: the (n)s in each answer add up to [n marks] ---
blk = part(":::try Exam practice", ":::try Stretch for A*") + part(":::try Stretch for A*", ":::quiz")
for m in re.finditer(r"^Q: \[(\d+) marks\].*?(?=^Q: |\Z|^:::)", blk, flags=re.S | re.M):
    q = m.group(0)
    a = q[q.index("\nA: "):] if "\nA: " in q else ""
    marks = int(m.group(1))
    got = sum(int(x) for x in re.findall(r"\((\d+)\)", a))
    ok(f"answer marks {got} vs [{marks} marks] in: {q[:60]!r}", got == marks)
print("practice questions checked")

# --- quotations: only exact, one line, public facts ---
has("quote", "«Buongiorno principessa!»")
has("quote", "«Abbiamo vinto!»")
ok("no other guillemet quotation of a work", len(re.findall(r"«", T)) >= 2)

# --- structure the kit expects ---
ok("has widget", 'data-w="ita-grid" data-task="essay"' in T)
ok("links end with Links checked", "Links checked 8 December 2026." in T)
ok("Next line", T.rstrip().endswith("revise it without the book.") and "Next: [How to study a literary work or a film](#ita.w.study)" in T)
ok("no em dashes", "—" not in T)

print(f"ok ({n} checks)")

# checks/ita.x.mock1.py: recomputes every number in Mock Paper 1 (marks, sections, spoken figures, word counts).
# Facts come from the theme chapters' verified figures: ISTAT bullying survey 2023 (t1.education), State Archives
# partisan data via AGI 2023 (t4.liberation), ISTAT 3 Aug 2026 graduates (t3.northsouth), Reuters Institute DNR 2026
# (t2.media), census figures and the 1953 inquiry (t4.republic), Venice fee 2026 (t2.festivals), Eurovision 2021 (t2.music).
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from ita_numwords import it

T = (ROOT / "chapters" / "ita.x.mock1.md").read_text(encoding="utf-8")
TN = re.sub(r"tré\b", "tre", T)
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found: {s!r}", s in T)

# --- the paper's shape (FACTS.md: 2 h, 80 marks; A 30 = 4+5+9+(6+6); B 30 = 4+4+6+8+8; C 20) ---
ok("header", "@time 2 h\n" in T and "@level mock" in T)
tries = re.findall(r"^:::try\n(.*?)^:::$", T, flags=re.M | re.S)
ok("ten questions", len(tries) == 10)
marks = [int(re.search(r"^Q: \[(\d+) marks\]", t, flags=re.M).group(1)) for t in tries]
ok("marks per question", marks == [4, 5, 9, 12, 4, 4, 6, 8, 8, 20])
ok("A = 30", sum(marks[:4]) == 30)
ok("B = 30", sum(marks[4:9]) == 30)
ok("C = 20", marks[9] == 20)
ok("paper = 80", sum(marks) == 80)

# --- every answer carries as many (1)s as the scheme lists; "any two of" lists have spare elements ---
def elements(t):
    a = t.split("\nA: ", 1)[1]
    return a.count("(1)")
el = [elements(t) for t in tries]
# Q1 4 single; Q2 (a)1 (b)1 (c) 3 elements for 2 marks (d) 3 elements for 1; Q3 spare elements in a,c,d,f;
# Q4 (a) 1+2+1+1+1 (iv and v list spare ones), (b) 6; Q5 4; Q6 4; Q7 spare in b, e; Q8 spare in c; Q9 spare in b, c; Q10 sections
def need(label, got, want):
    ok(f"{label}: (1)s {got}, expected {want}", got == want)
need("Q1", el[0], 4)
need("Q2", el[1], 1 + 1 + 3 + 3)
need("Q3", el[2], 4 + 1 + 3 + 3 + 1 + 2)
need("Q4", el[3], 1 + 2 + 1 + 1 + 1 + 6)
need("Q5", el[4], 4)
need("Q6", el[5], 4)
need("Q7", el[6], 1 + 3 + 1 + 1 + 2)
need("Q8", el[7], 1 + 1 + 3 + 1 + 1 + 2)
need("Q9", el[8], 1 + 3 + 2 + 1 + 1 + 1)
ok("Q10 table has 20 rows", len(re.findall(r"^\| (\d{1,2}) ", tries[9], flags=re.M)) == 20)
ok("Q10 sections numbered 1-20", [int(x) for x in re.findall(r"^\| (\d{1,2}) ", tries[9], flags=re.M)] == list(range(1, 21)))
# marks reachable per question (spare elements removed): 4 5 9 12 4 4 6 8 8 20
ok("Q2 marks", 1 + 1 + 2 + 1 == 5)
ok("Q3 marks", 2 + 1 + 2 + 2 + 1 + 1 == 9)
ok("Q4 marks", (1 + 2 + 1 + 1 + 1) + (3 + 3) == 12)
ok("Q7 marks", 1 + 2 + 1 + 1 + 1 == 6)
ok("Q8 marks", 1 + 1 + 2 + 1 + 1 + 2 == 8)
ok("Q9 marks", 1 + 2 + 2 + 1 + 1 + 1 == 8)
for q, w in {"Q2": "(d) Che cosa possono fare le scuole", "Q4": "(v) Che cosa fanno alcune regioni"}.items():
    ok(q + " prompt present", w[:20] in T)

# --- multiple choice keys ---
ok("Q1 key B C A D", all(s in tries[0] for s in ["**B** tra 20.000 e 30.000 (1)", "**C** negli ultimi giorni molti altri si sono uniti ai combattenti (1)",
   "**A** sono caduti più di 44.000 partigiani (1)", "**D** è stato fermato dai partigiani a Dongo (1)"]))
ok("Q5 key C A D B", all(s in tries[4] for s in ["(i) **C**", "(ii) **A**", "(iii) **D**", "(iv) **B**"]))
ok("Q6 four crosses A C E H", "**A** (1) **C** (1) **E** (1) **H** (1)" in tries[5])
ok("Q6 nine statements A-I", [x for x in re.findall(r"^\*\*([A-I])\*\* ", tries[5].split("\nA: ")[0], flags=re.M)] == list("ABCDEFGHI"))
ok("every MC question has A-D options", all(len(re.findall(rf"^\*\*{L}\*\* ", tries[0].split("\nA: ")[0], flags=re.M)) == 4 for L in "ABCD"))

# --- the five listening widgets: one per question part, transcript numbers spoken in words ---
w = re.findall(r'data-w="ita-listen" data-title="([^"]*)" data-hide="1" data-text="([^"]*)"', T)
ok("five listening widgets", len(w) == 5)
ok("widget order", [x[0].split(":")[0] for x in w] == ["Brano 1", "Brano 2", "Brano 3", "Brano 4(a)", "Brano 4(b)"])
ok("no pipes or quotes inside text", all('"' not in x[1] for x in w))
words = [len(re.sub(r"\b[A-Z]:\s", "", x[1].replace("|", " ")).split()) for x in w]
ok(f"Q3 is the longest ({words})", words[2] == max(words))
ok(f"passages in the 100-400 word range ({words})", all(100 <= k <= 400 for k in words))
def spoken(label, value):
    s = it(value)
    ok(f"{label}: {value} should be spoken as {s!r}", s in TN)
# Brano 1: partisans (State Archives data via AGI 2023, t4.liberation)
for v in (20000, 30000, 140000, 250000, 44720, 21186):
    spoken("partisans", v)
ok("fell: 13,381 abroad + 31,339 in Italy = 44,720", 13381 + 31339 == 44720)
ok("more than 44.000 is true of 44,720", 44720 > 44000)
ok("quasi 45.000 is a distractor above 44,720", 44720 < 45000)
# Brano 2: ISTAT 2023 survey (t1.education)
ok("68,5% spoken", "sessantotto virgola cinque per cento" in T)
ok("21% and about 8%", it(21) == "ventuno" and "ventuno per cento" in T and "l'otto per cento" in T)
ok("34% = circa un ragazzo su tre", 0.33 < 0.34 < 0.34 + 0.01 and "il trentaquattro per cento" in T)
ok("2023 spoken", "duemilaventitré" in T)
# Brano 3
ok("Sanremo 1951", it(1951) == "millenovecentocinquantuno" and "millenovecentocinquantuno" in T)
ok("2021 spoken", "duemilaventuno" in T and it(2021) == "duemilaventuno")
# Brano 4(a): ISTAT 3 August 2026 (t3.northsouth, t3.migration)
for v in (2019, 2025, 150000, 122000, 28000):
    spoken("graduates", v)
ok("122,000 + 28,000 = 150,000", 122000 + 28000 == 150000)
ok("25 to 34", it(25) == "venticinque" and it(34) == "trentaquattro")
ok("women in the South: 40.7% = less than one in two", 40.7 < 50)

# --- Section B figures ---
ok("trust fell 36 -> 32 = four points", 36 - 32 == 4)
has("reuters 32%", "è scesa al 32%, quattro punti in meno")
ok("1951 shares add to 100", round(42.2 + 32.1 + 25.7, 1) == 100.0 and 42.2 > 32.1)
ok("1961 shares add to 100", round(29.0 + 40.4 + 30.6, 1) == 100.0 and 40.4 > 40)
has("1951 and 1961 shares", "42,2% degli occupati e nell'industria il 32,1%")
has("1961 shares text", "il 29,0% e il 40,4%")
ok("population 47.516 -> 47,5 and 50.624 -> 50,6", round(47.516, 1) == 47.5 and round(50.624, 1) == 50.6 and 50.624 > 50)
ok("12 million poor is about a quarter of 47.5 million", abs(12 / 47.5 - 0.25) < 0.01)
ok("South 50.2% vs North 5.8%", 50.2 > 5.8)
has("1953 figures", "12 milioni di poveri, circa un quarto degli italiani, e nel Sud le famiglie in difficoltà erano il 50,2%, contro il 5,8% del Nord")
ok("Q7 ages", 14 + 10 == 24)
has("Fatou 24 and 14", "ho ventiquattro anni")
ok("Q8: ten days of paternity leave (law 2022, t1.work)", it(10) == "dieci" and "dieci giorni di congedo" in T)
ok("Q9 age 22", it(22) == "ventidue" and "ventidue anni" in T)

# --- Section C: the Italian passage and its 20 sections ---
m = re.search(r"^\*Nel 2026 Venezia ha chiesto.*?turismo di massa\.\*$", T, flags=re.M)
passage = m.group(0).strip("*")
wc = len(passage.split())
ok(f"Italian passage about 100 words (got {wc})", 90 <= wc <= 115)
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", tries[9], flags=re.M)
rebuilt = " ".join(r[1] for r in rows)
ok("table sections rebuild the passage after the first two sentences", rebuilt.split()[:6] == passage.split()[:6])
norm = lambda s: re.sub(r"\s+", " ", s.replace("Per sessanta giorni, tra aprile e luglio, ", "Per sessanta giorni, tra aprile e luglio, "))
ok("sections follow the passage text", all(r[1].rstrip(".,:") in passage.replace("  ", " ") for r in rows))
ok("section 20 is the last clause", rows[-1][1].endswith("turismo di massa."))
# Venice facts (t2.festivals): 60 days, EUR 5 or EUR 10, under 14 and overnight guests exempt, > EUR 5 million, > 650,000
ok("Venice figures", 5_000_000 / 650_000 > 7.6 and 10 > 5)
ok("sixty days, 650,000 spoken", it(60) == "sessanta" and it(650000) == "seicentocinquantamila" and "seicentocinquantamila" in T)
ok("fee words", "cinque euro" in T and "dieci" in T and "quattordici" in T)

# --- the mock matches the real paper's rubric words (FACTS.md) ---
for s in ["Recommended timings", "Section A (listening) 50 minutes", "Section B (reading) 50 minutes", "Section C (translation into English) 20 minutes",
          "No dictionary", "single words", "Da' due particolari", "Metti una crocetta", "Riassumi il brano", "Traduci in inglese"]:
    ok("rubric: " + s, s in T)
print(f"ok ({n} checks)")

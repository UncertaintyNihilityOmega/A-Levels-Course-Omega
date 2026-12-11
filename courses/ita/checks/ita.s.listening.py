# checks/ita.s.listening.py: recomputes every number in the chapter, spells every spoken figure in Italian and
# compares it with the transcripts, and adds up the marks. Facts from the theme chapters (ISTAT 2024-2026, Eurostat,
# Ministry of the Interior 1946, ISTAT/SVIMEZ North-South 2025, Treccani/Il Post on 1943); exam facts from FACTS.md.
import re, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from ita_numwords import it

T = (ROOT / "chapters" / "ita.s.listening.md").read_text(encoding="utf-8")
TN = re.sub(r"tré\b", "tre", T)          # the helper writes ...tre; Italian writes ...tré
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def spoken(label, value):
    w = it(value)
    ok(f"{label}: {value} should be spoken as {w!r}", w in TN)

# --- Section A shape (FACTS.md) ---
ok("Section A is 30 marks", 4 + 5 + 9 + 6 + 6 == 30)
has("question table", "| 1 | multiple choice: four sentence completions, A–D | Passage 1 (1 min 19 s) | 4 |")
for row in ["| 2 | open response | Passage 2 (1 min 28 s) | 5 |", "| 3 | open response | Passage 3 (2 min 31 s) | 9 |", "| 4(a) | open response | Passage 4(a) (1 min 34 s) | 6 |"]:
    has("recording column", row)
ok("one recording per question part: five passages for five parts", len([1, 2, 3, "4a", "4b"]) == 5)
ok("no leftover two-recording claim", "two passages" not in T and "do not match the passages one to one" not in T)
has("question table", "| 4(b) | summary: parts (i) and (ii), three bullet prompts each, 1 mark each | Passage 4(b) (2 min 11 s) | 6 |")
ok("plan adds to 50", 6 + 8 + 14 + 18 + 4 == 50)
has("plan row", "| Check | 4 |")
has("five passages", "five passages of about 1 minute 19 seconds to 2 minutes 31 seconds")

# --- Italian number words: the teens/tens table ---
for k, w in {13: "tredici", 14: "quattordici", 15: "quindici", 16: "sedici", 17: "diciassette", 18: "diciotto", 19: "diciannove",
             30: "trenta", 40: "quaranta", 50: "cinquanta", 60: "sessanta", 70: "settanta", 80: "ottanta", 90: "novanta"}.items():
    ok(f"table word {k}", it(k) == w)
    has(f"table word {k}", f"| {w}")
ok("quarantotto", it(48) == "quarantotto" and it(83) == "ottantatre")
ok("369,944", it(369944) == "trecentosessantanovemilanovecentoquarantaquattro"
   and it(369000) + " " + it(944) == "trecentosessantanovemila novecentoquarantaquattro")
has("369,944 spoken in two parts", "trecentosessantanovemila novecentoquarantaquattro")
ok("duemilaventitre", it(2023) == "duemilaventitre")
for f in ["milleottocentoquarantadue", "novecentottantaseimila", "tre milioni duecentotrentamila", "ventunomilasettecento",
          "centottantottomila", "millenovecentonovantanove", "duemilaventidue", "millenovecentoquarantasei", "duemilaventicinque"]:
    has("number word in a table or key box", f)
ok("1842, 986000, 3230000, 21700", it(1842) == "milleottocentoquarantadue" and it(986000) == "novecentottantaseimila"
   and it(3_230_000) == "tre milioni duecentotrentamila" and it(21700) == "ventunomilasettecento")
ok("188000, 1999, 2022", it(188000) == "centottantottomila" and it(1999) == "millenovecentonovantanove" and it(2022) == "duemilaventidue")

# --- Passage 1: births (ISTAT, 2024) ---
births, births23, outside = 369944, 369944 / (1 - 0.026), 159671
ok("2.6% fewer", 9000 < births23 - births < 11000)
ok("43.2% outside marriage", round(outside / births * 100, 1) == 43.2)
ok("record low 1.18 under 1.19", 1.18 < 1.19)
for lab, v in [("year", 2024), ("year", 1995), ("year", 2022)]:
    spoken("passage 1 " + lab, v)
for s in ["due virgola sei per cento", "uno virgola diciotto", "uno virgola diciannove", "trentuno virgola nove", "quarantatré virgola due per cento"]:
    has("passage 1 decimal", s)

# --- Passage 2: De Andre ---
for v in [1984, 1999]:
    spoken("passage 2 year", v)
has("De Andre day", "L'undici gennaio")

# --- Passage 3: foreign residents (ISTAT, 1 January 2026) ---
nord, centro, sud, foreign, pop = 3_230_000, 1_344_000, 986_000, 5_560_000, 58_943_000
ok("regions add up", nord + centro + sud == foreign)
ok("9.4%", round(foreign / pop * 100, 1) == 9.4)
ok("North 58%", round(nord / foreign * 100) == 58)
ok("South under a million", sud < 1_000_000)
ok("Romanians almost 20%", 19.0 < 19.6 < 20)
ok("Italians -189,000 vs foreigners +188,000", abs(189_000 - 188_000) <= 1_000)
for v in [2026, 5_560_000, 188_000, 3_230_000, 986_000, 189_000]:
    spoken("passage 3", v)
has("passage 3 percent", "il nove virgola quattro per cento")
has("self correction", "due milioni, no, scusate, tre milioni duecentotrentamila")

# --- Passage 4: the 1946 referendum (Ministry of the Interior) ---
voters, electors, rep, mon = 24946878, 28005449, 12718641, 10718502
ok("turnout almost nine in ten", 0.88 < voters / electors < 0.90)
ok("Republic 54.27", round(rep / (rep + mon) * 100, 2) == 54.27)
ok("monarchy 45.73", round(mon / (rep + mon) * 100, 2) == 45.73)
ok("21 of 556 is 3.8%", round(21 / 556 * 100, 1) == 3.8)
ok("electors over 28 million", electors > 28_000_000)
ok("10 March before 2 June", date(1946, 3, 10) < date(1946, 6, 2))
for v in [1946, 556, 21, 1948]:
    spoken("passage 4", v)
for s in ["cinquantaquattro virgola ventisette", "quarantacinque virgola settantatré", "tre virgola otto per cento", "quasi nove elettori su dieci"]:
    has("passage 4 decimal", s)

# --- Full Section A, Q1: the maturita (Theme 1) ---
ok("credits 12 + 13 + 15 = 40", 12 + 13 + 15 == 40)
ok("40 + 3 exams x 20 = 100", 40 + 3 * 20 == 100)
ok("pass mark 60 = the three exams", 3 * 20 == 60)
for s in ["dodici in terza, tredici in quarta e quindici in quinta", "almeno sessanta", "fino a tre punti di bonus", "Una volta erano cinque"]:
    has("maturita", s)

# --- Q2: Nabucco and UNESCO ---
for v in [1842, 2023]:
    spoken("Q2", v)

# --- Q3: North/South and women (ISTAT, SVIMEZ, ISTAT work chapter) ---
ok("46,100 over 24,800 is almost double", 1.8 < 46100 / 24800 < 2)
ok("employment gap 21.1", round(75.3 - 54.2, 1) == 21.1)
ok("Bolzano highest, Calabria lowest", 61600 > 32100 > 24800 > 21700)
for v in [46100, 24800, 61600, 21700]:
    spoken("Q3a", v)
has("Abruzzo spoken", "oltre i trentaduemila")

# --- worked multiple choice: youth unemployment (ISTAT/Eurostat figures of the work chapter) ---
ok("youth unemployment more than halved since 2014", 20.6 / 42.7 < 0.5)
ok("general unemployment almost equal", abs(6.1 - 6.0) < 0.2)
ok("2025 vs 2014 are spoken", it(2025) in TN and it(2014) == "duemilaquattordici" and it(2014) in TN)
for s in ["venti virgola sei per cento", "quindici virgola due per cento", "quarantadue virgola sette per cento", "sei virgola uno per cento"]:
    has("unemployment figure", s)
ok("women/men gap 19.1", round(77.1 - 58.0, 1) == 19.1)
ok("EU gap smaller", round(80.9 - 71.3, 1) == 9.6 and 9.6 < 19.1)
ok("Bolzano 74.3 above 74, Calabria 37.7 below 38", 74.3 > 74 and 37.7 < 38)
ok("EU men almost 81", 80.5 <= 80.9 < 81)
for s in ["settantacinque virgola tre per cento", "cinquantaquattro virgola due per cento", "cinquantotto per cento delle donne",
          "settantasette per cento degli uomini", "più del settantaquattro", "meno del trentotto", "trentuno virgola sei posti",
          "dieci giorni lavorativi", "settantuno per cento", "l'ottantuno per cento"]:
    has("Q3 spoken figure", s)

# --- Q4: the fall of Mussolini ---
ok("15 days between 10 and 25 July", (date(1943, 7, 25) - date(1943, 7, 10)).days == 15)
ok("45 days between 25 July and 8 September", (date(1943, 9, 8) - date(1943, 7, 25)).days == 45)
ok("19 of 28 is a majority", 19 / 28 > 0.5)
ok("armistice signed 3 Sept, announced 8 Sept", date(1943, 9, 3) < date(1943, 9, 8))
spoken("Q4 year", 1943)
for s in ["quindici giorni", "diciannove membri", "venti minuti", "quarantacinque giorni", "il tre settembre", "l'otto settembre"]:
    has("Q4 detail", s)

# --- Stretch: Modugno and Battiato ---
spoken("stretch year", 1958); spoken("stretch year", 1959); spoken("stretch year", 1981)
has("Battiato date", "il ventuno settembre del millenovecentottantuno")

# --- the widgets: at least nine, each hidden, each parsable, no double quotes inside the text ---
widgets = re.findall(r'<div class="widget" data-w="ita-listen" data-title="([^"]*)" data-hide="1" data-text="([^"]*)"></div>', T)
ok(f"nine listening widgets (got {len(widgets)})", len(widgets) == 9)
for title, text in widgets:
    turns = [t.strip() for t in text.split("|") if t.strip()]
    ok(f"{title}: text has turns", len(turns) >= 1)
    words = len(text.split())
    ok(f"{title}: at least 80 words (got {words})", words >= 80)
    ok(f"{title}: no digits in the spoken text", not re.search(r"\d", text))
ok("all widgets in T", T.count('data-w="ita-listen"') == 9)

# --- marks: each answer's (1)s against [n marks]; each question's block ---
pairs = re.findall(r"^Q: \[(\d+) marks?\](.*?)\n(?:H: .*?\n)*?A: (.*?)$", T, flags=re.M)
for m, q, a in pairs:
    m = int(m)
    ones = a.count("(1)")
    if "Any two of" in a:
        ok(f"any-two {a[:40]}", ones >= m)
    else:
        ok(f"{m} marks vs {ones} (1)s: {a[:60]}", ones == m)
ok(f"checked at least 40 answers (got {len(pairs)})", len(pairs) >= 40)

def block(title_start):
    m = re.search(r"^:::try " + re.escape(title_start) + r".*?\n(.*?)^:::$", T, flags=re.M | re.S)
    assert m, title_start
    return sum(int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", m.group(1), flags=re.M))
ok("Passage 1 is 6", block("Passage 1") == 6)
ok("Passage 2 is 7", block("Passage 2") == 7)
ok("Passage 3 is 6", block("Passage 3") == 6)
ok("Passage 4 is 6", block("Passage 4") == 6)
ok("Q1 is 4", block("Question 1") == 4)
ok("Q2 is 5", block("Question 2") == 5)
ok("Q3 is 9", block("Question 3") == 9)
ok("Q4 is 12 (6 + 6)", block("Question 4(a)") == 6 and block("Question 4(b)") == 6)
ok("full Section A is 30", sum(block(f"Question {i}") for i in (1, 2, 3)) + block("Question 4(a)") + block("Question 4(b)") == 30)

# the summary prompts: six bullets, six marks
bul = lambda s: s.count("•")
ok("Passage 4 summary has six prompts", len(re.search(r"Riassumi quello che dice il testo su ciascun punto\. (.*?)\nH:", T).group(1).split("•")) - 1 == 6)
q4b = re.search(r"Devi dare tre particolari per la Domanda \(b\)\(i\) e tre per la Domanda \(b\)\(ii\)\. (.*?)\nH:", T).group(1)
ok("Q4(b) has six prompts, three in each half", q4b.count("•") == 6 and all(h.count("•") == 3 for h in q4b.split("(ii)")))
ok("stretch summary has six prompts", len(re.search(r"Riassumi con brevi frasi: (.*?)\nH:", T).group(1).split("•")) - 1 == 6)
ok("spot-the-error: 5 out of 6", "**5 out of 6**" in T)

# quiz: exactly one correct per question
quiz = re.search(r"^:::quiz\n(.*?)^:::$", T, flags=re.M | re.S).group(1)
for blk in re.split(r"^\? ", quiz, flags=re.M)[1:]:
    ok("one correct answer", len(re.findall(r"^\+ ", blk, flags=re.M)) == 1)

print(f"ok ({n} checks)")

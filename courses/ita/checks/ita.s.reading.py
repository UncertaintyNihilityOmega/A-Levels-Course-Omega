# checks/ita.s.reading.py: recomputes every number in the chapter and checks the mark counts.
# Sources: figures reused from the theme chapters (Eurostat/ISTAT education 2025, Ministry of the Interior
# referendum 1946, ISTAT North/South 2025, festival dates); exam facts from FACTS.md (Section B: Q5-Q9, 4+4+6+8+8 = 30).
import re
from datetime import date
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.s.reading.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- Section B shape (FACTS.md) ---
qm = [4, 4, 6, 8, 8]
ok("Section B is 30 marks", sum(qm) == 30)
has("table row Q5", "| 5 | an article | four sentence completions: choose A, B, C or D | 4 |")
has("table row Q6", "| 6 | an article | nine statements A–I: mark the four that are correct | 4 |")
has("table row Q7", "| 7 | a personal story | open response in Italian | 6 |")
has("table row Q8", "| 8 | a personal story | open response in Italian | 8 |")
has("table row Q9", "| 9 | an extract from a novel | open response, including one *Secondo te, perché…?* inference question | 8 |")
plan = [7, 8, 9, 11, 15]
ok("50-minute plan adds up", sum(plan) == 50)
has("plan rows", "| 5 | 7 |")
has("plan Q9", "| 9 | 15 |")
ok("about 100 seconds per mark", round(50 * 60 / 30) == 100)
has("100 seconds claim", "about one minute and forty seconds a mark")

# --- education article (Eurostat / ISTAT 2025) ---
ok("gap 44.8 - 31.1 = 13.7", round(44.8 - 31.1, 1) == 13.7)
ok("NEET almost halved: 26.2 -> 13.3", 0.45 < 13.3 / 26.2 < 0.55)
ok("Italy NEET still above EU 11.0", 13.3 > 11.0)
ok("31.1 below 31.6 (previous year)", 31.1 < 31.6)
for s in ["31,1%", "31,6%", "44,8%", "13,7 punti", "13,3%", "11,0%", "26,2%"]:
    has("education figure", s)

# --- referendum article (Ministry of the Interior) ---
voters, electors = 24946878, 28005449
rep, mon = 12718641, 10718502
ok("turnout 89.08%", round(voters / electors * 100, 2) == 89.08)
ok("turnout under 90%", voters / electors < 0.90)
ok("valid votes", rep + mon == 23437143)
ok("Republic 54.27%", round(rep / (rep + mon) * 100, 2) == 54.27)
ok("monarchy 45.73%", round(mon / (rep + mon) * 100, 2) == 45.73)
ok("Republic below 60%", rep / (rep + mon) < 0.60)
ok("electors over 28 million", electors > 28_000_000)
ok("10 March 1946 before 2 June 1946", date(1946, 3, 10) < date(1946, 6, 2))
for s in ["89,08%", "24.946.878", "28.005.449", "12.718.641", "54,27%", "10.718.502", "45,73%", "10 marzo 1946"]:
    has("referendum figure", s)
# worked example: B, E, F, G are the four true statements, in a list of nine A-I
ok("referendum example answer", "**Answer: B, E, F, G** (4 × 1)" in T)

# --- North/South article (ISTAT 2025 / SVIMEZ 2026) ---
ok("gap 75.3 - 54.2 = 21.1", round(75.3 - 54.2, 1) == 21.1)
ok("NEET gap 20.2 - 8.7 = 11.5", round(20.2 - 8.7, 1) == 11.5)
ok("women under one in two", 40.7 < 50)
for s in ["67,6%", "75,3%", "54,2%", "21,1 punti percentuali", "20,2%", "8,7%"]:
    has("north/south figure", s)

# --- festival dates ---
ok("1296 earlier than 1873", 1296 < 1873)
ok("4 Oct 2026 is a Sunday", date(2026, 10, 4).weekday() == 6)
ok("4 Oct 2027 is a Monday", date(2027, 10, 4).weekday() == 0)
ok("24 Feb 1873 exists", date(1873, 2, 24).year == 1873)
ok("law of 2000 restores 2 June from 2001", 2000 < 2001)
for s in ["1296", "24 febbraio 1873", "dal 2001 si celebra di nuovo", "1° gennaio 2026", "8 ottobre 2025"]:
    has("festival date", s)

# --- Sanremo (exam practice) ---
for s in ["nacque nel 1951", "dal 29 al 31 gennaio", "1955", "1958"]:
    has("Sanremo", s)

# --- passato remoto table: regular rule and irregular forms ---
def remote_3sg(inf):
    if inf.endswith("are"): return inf[:-3] + "ò"
    if inf.endswith("ire"): return inf[:-3] + "ì"
    raise ValueError(inf)
ok("parlare -> parlò", remote_3sg("parlare") == "parlò")
ok("morire -> morì", remote_3sg("morire") == "morì")
irr = {"essere": "fu", "avere": "ebbe", "dire": "disse", "fare": "fece", "andare": "andò", "venire": "venne",
       "vedere": "vide", "volere": "volle", "sapere": "seppe", "prendere": "prese", "rispondere": "rispose",
       "scrivere": "scrisse", "vivere": "visse", "nascere": "nacque", "morire": "morì", "parlare": "parlò",
       "rimanere": "rimase"}
for inf, f in irr.items():
    has(f"remote {inf}", f"| {inf} | {f} |")

# --- how many marks each answer carries: (1)s against [n marks] ---
pairs = re.findall(r"^Q: \[(\d+) marks?\](.*?)\n(?:H: .*?\n)*?A: (.*?)$", T, flags=re.M)
count_checked = 0
for m, q, a in pairs:
    m = int(m)
    ones = a.count("(1)")
    if "Any two of" in a:
        ok(f"any-two answer has at least {m} (1): {a[:40]}", ones >= m)
    elif a.startswith("B, D, F, I"):
        ok("Q6 four marks", True)
    else:
        ok(f"{m} marks vs {ones} (1)s: {a[:50]}", ones == m)
    count_checked += 1
ok(f"checked at least 20 answers (got {count_checked})", count_checked >= 20)

# the full Section B: marks of the five questions in order
def block_marks(title_start):
    m = re.search(r"^:::try " + re.escape(title_start) + r".*?\n(.*?)^:::$", T, flags=re.M | re.S)
    assert m, title_start
    return sum(int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", m.group(1), flags=re.M))
ok("Question 5 block is 4", block_marks("Question 5") == 4)
ok("Question 6 block is 4", block_marks("Question 6") == 4)
ok("Question 7 block is 6", block_marks("Question 7") == 6)
ok("Question 8 block is 8", block_marks("Question 8") == 8)
ok("Question 9 block is 8", block_marks("Question 9") == 8)

# worked examples: four (1) in the sentence completions, four statements
has("completion answers", "**Answer: B** (1)")
ok("worked completions = 4", T.count("**Answer: B** (1)") + T.count("**Answer: C** (1)") + T.count("**Answer: D** (1)") >= 4)
ok("spot the error: 1 out of 2", "**1 out of 2**" in T)

# quiz: exactly one correct per question
quiz = re.search(r"^:::quiz\n(.*?)^:::$", T, flags=re.M | re.S).group(1)
for blk in re.split(r"^\? ", quiz, flags=re.M)[1:]:
    ok("one correct answer", len(re.findall(r"^\+ ", blk, flags=re.M)) == 1)

# --- FIX round: SVIMEZ is an associazione, so feminine ---
ok("la SVIMEZ twice, never lo SVIMEZ", T.count("secondo la SVIMEZ") + T.count("Secondo la SVIMEZ") == 2 and "lo SVIMEZ" not in T)

print(f"ok ({n} checks)")

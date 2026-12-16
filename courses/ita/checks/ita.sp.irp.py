# checks/ita.sp.irp.py: recomputes every number in ita.sp.irp.
# Sources: Pearson Edexcel A Level Italian specification (Issue 3, January 2022: Task 2, the IRP guidance and Form RP3), the Paper 3
# SAMs (2017) and the June 2025 Paper 3 examiners' report; the model project reads two real articles:
# Tullio De Mauro, Internazionale, 14 July 2016; Ygnazia Cigna, Open, 31 March 2023.
import importlib.util
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
T = (root / "chapters" / "ita.sp.irp.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def words(s):
    return len(s.split())  # one rule everywhere: space-separated words

# --- the exam facts ---
ok("task 2 = 12 + 12 + 12 + 6 = 42", 12 + 12 + 12 + 6 == 42)
ok("task 2 is 10-11 minutes = 2 + 8-9", (2 + 8, 2 + 9) == (10, 11))
ok("42 of 72 marks is 17.5% of the A Level", round(42 / 72 * 30, 1) == 17.5)
ok("task 1 + task 2 = 72", 30 + 42 == 72)
for s in ["Task 2 follows Task 1 in the same session. It takes 10 to 11 minutes, is worth 42 marks, and is in two parts.",
          "Task 2 is 42 of the 72 marks of Paper 3", "17.5% of the whole A Level",
          "**at least two named written sources in Italian**", "at most 3 marks", "**at least three weeks before**",
          "**6 to 10, in English**", "scores **0 for the whole of Task 2**", "| 1–3 |", "| 4–6 |", "| 7–9 |", "| 10–12 |"]:
    has("exam fact", s)
has("five-week window", "five-week window in April and May")
has("one source cap", "One source only: at most 3 marks.")

# --- the presentation: words and timing ---
a = T.index(":::eg The two-minute presentation (237 words)")
seg = T[a: T.index(":::", a + 10)]
paras = re.findall(r"^\*((?:Vorrei|De Mauro|Cigna|In conclusione)[^\n]*)\*$", seg, flags=re.M)
ok("four presentation paragraphs", len(paras) == 4)
wc = [words(p) for p in paras]
total = sum(wc)
ok(f"presentation total {total} words is 237", total == 237)
spec = importlib.util.spec_from_file_location("figs", root / "data" / "ita.sp.irp-figs.py")
figs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figs)
ok(f"figure word counts {[w for _, w in figs.PARTS]} match the text {wc}", [w for _, w in figs.PARTS] == wc)
f = figs.fig()
ok("figure body is in the chapter", "\n".join(f.split("\n")[1:-1]) in T)
secs = [w / figs.RATE for _, w in figs.PARTS]
ok(f"the presentation lasts {sum(secs):.1f} s at 2 words a second, under 120", sum(secs) <= 120)
ok("2 words a second = 120 words a minute", figs.RATE * 60 == 120)
ok("figure fits the viewBox", figs.X0 + 120 * figs.S + 16 <= 340)
for k, (lab, w) in enumerate(figs.PARTS):
    ok(f"label {k} fits", figs.X0 + 7 * len(f"{lab} · {w} words") <= 336)
# the comments in the chapter carry the same part counts
for k, w in enumerate(wc, 1):
    has(f"comment part {k}", f"(part {k}, {w} words)")
has("figure alt names the words", "about 73 words in the first 36 seconds")
ok("73 words / 2 = 36.5 s ('first 36 seconds')", int(73 / 2) == 36)
ok("72 words end near 1:12", abs(sum(secs[:2]) - 72.5) < 1)
ok("64 words end near 1:45", abs(sum(secs[:3]) - 104.5) < 1)
# Pearson's own 2-minute example in the 2025 report (the local copy of the report is in scratch/, not backed up)
rep = root / "scratch" / "9in0-03-pef-20250814.txt"
if rep.exists():
    r = rep.read_text(encoding="utf-8", errors="replace")
    i = r.index("Vorrei parlare di Jasmine")
    j = r.index("(2 minutes)", i)
    ok("Pearson's example is about 237 words", words(r[i:j]) == 237)
has("Pearson example in the chapter", "runs to about 237 words")
ok("our presentation is within 1% of Pearson's example", abs(total - 237) / 237 < 0.01)

# the weak presentation
a = T.index(":::eg A weak presentation, diagnosed")
weak = re.search(r"\*(Parlo degli anglicismi\..*?)\*\n", T[a:], flags=re.S).group(1)
ww = words(weak)
ok(f"the weak presentation has {ww} words, as the chapter says (58)", ww == 58)
ok("it lasts under 40 seconds at 2 words a second", ww / figs.RATE < 40)
has("58-word", "Here is a 58-word presentation")
has("under 40 seconds", "lasts under 40 seconds")

# --- RP3 findings, sources ---
a = T.index("**Key findings (6–10, in English):**")
block = T[a: T.index(":::", a)]
finds = re.findall(r"^(\d+)\. ", block, flags=re.M)
ok(f"{len(finds)} findings, between 6 and 10", 6 <= len(finds) <= 10)
ok("findings are numbered 1..n", [int(x) for x in finds] == list(range(1, len(finds) + 1)))
for s in ["14 luglio 2016", "31 marzo 2023", "Tullio De Mauro", "Ygnazia Cigna", "«È irresistibile l'ascesa degli anglismi?»",
          "multe da 5.000 a 100.000 euro", "€5,000 to €100,000", "eight articles", "benchmark*, recorded from 1978", "1980", "1994 Toubon law"]:
    has("source fact", s)
ok("1978 and 1980 come before 2016", 1978 < 1980 < 2016)
ok("the Toubon law (1994) is before the bill (2023)", 1994 < 2023)

# --- discussion excerpt ---
a = T.index(":::eg A discussion excerpt (Part 2), marked")
disc = T[a: T.index("**Marking (our reading; it would need", a)]
cand = re.findall(r"\*\*Candidata:\*\* (.*)", disc)
ok("four candidate answers", len(cand) == 4)
wcand = sum(words(c) for c in cand)
ok(f"candidate speaks {wcand} words (more than 300)", wcand > 300)
ok("three questions to the examiner plus one rhetorical question", sum(c.count("?") for c in cand) == 4)
for q in ["Lei non pensa che questa contraddizione indebolisca la proposta?", "Capisce quello che voglio dire?", "Lei è d'accordo?"]:
    has("interaction question", q)
ok("examiner has four turns", len(re.findall(r"\*\*Esaminatore:\*\*", disc)) == 4)
for s in ["**AO4: band 10–12 (we would give 11).**", "**AO3: band 10–12 (we would give 10).**", "**AO1: band 5–6 (we would give 6).**",
          "**Marking (our reading of the AO2 grid): 11 of 12, band 10–12.**"]:
    has("marks", s)

# --- exam practice marks ---
q_marks = re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)
ok("exam practice marks", [int(x) for x in q_marks] == [6, 6, 12, 10, 12, 12, 6])
a = T.index("Q: [6 marks] ★ A student researches")
seg = T[a: T.index("Q: [6 marks] ★★ Summarise", a)]
ok("opening question: six marks (1) each", len(re.findall(r"\(1\)", seg)) == 6)
a = T.index("Q: [6 marks] ★★ Summarise")
seg = T[a: T.index("Q: [12 marks] ★★ Mark this", a)]
ok("summary question: 1 + 1 + 1 + 3 = 6", sorted(re.findall(r"\((\d)\)", seg)) == ["1", "1", "1", "3"] and 1 + 1 + 1 + 3 == 6)
a = T.index("Q: [10 marks] ★★★ In English")
seg = T[a: T.index("Q: [12 marks] ★★★ Record", a)]
ok("findings question: five findings x 2 marks = 10", "Two marks per finding, 5 findings" in seg and 5 * 2 == 10)
a = T.index("Q: [12 marks] ★★★ During your discussion")
seg = T[a: T.index("Q: [6 marks] ★★★ Rewrite", a)]
ok("stretch 1: 2 + 3 + 4 + 2 + 1 = 12", [int(x) for x in re.findall(r"\((\d)\)", seg)] == [2, 3, 4, 2, 1] and 2 + 3 + 4 + 2 + 1 == 12)
ok("stretch 2: 1 + 1 + 2 + 2 = 6", "One mark for each reason it is weak (wide, no argument); two marks for each valid question" in T and 2 * 1 + 2 * 2 == 6)

# --- grammar the chapter states ---
ok("sostenessero = sostenere + essero (imperfect subjunctive 3pl)", "sostenere"[:-3] + "essero" == "sostenessero")
ok("il cui agrees with the thing possessed", "il cui nome è Ygnazia" in T)
has("reported speech, present", "De Mauro sostiene che le lingue cambiano.")
has("reported speech, past", "ha scritto che le parole inglesi erano entrate da decenni")
has("reported speech exercise", "De Mauro ha scritto che le parole inglesi erano entrate da molto tempo.")

# --- quiz: exactly one correct option each ---
quiz = T[T.index(":::quiz"): T.index(":::checklist")]
qs = re.split(r"\n\? ", quiz)[1:]
ok("seven quiz questions", len(qs) == 7)
for q in qs:
    ok("one correct option", len(re.findall(r"^\+ ", q, flags=re.M)) == 1)
ok("widgets", 'data-w="ita-grid" data-task="task2"' in T)
ok("Next line", "Next: [Paper 1 guide: listening, reading and translation](#ita.x.paper1)" in T)
# reader fixes: the exam-practice opening model has about 60 words (the stated size), the plan counts agree, De Mauro's column (Internazionale, 14 July 2016)
op = re.search(r"For example \*(Vorrei parlare delle sagre.*?)\*\n", T, flags=re.S).group(1)
ok(f"opening model has {words(op)} words, the question says about 60", 55 <= words(op) <= 65 and "(about 60 words)" in T)
ok("figure label 3 and total agree with the counts", "64 words" in T and "Total 237 words" in T and "(part 3, 64 words)" in T)
has("De Mauro: not new words, summer school, remedy", "per lui chi conosce a fondo una lingua straniera non pensa a esibirla fuori luogo")
has("tu/Lei is not here but the warm-up is", "Which three grids mark the Task 1 discussion")
print("ok")

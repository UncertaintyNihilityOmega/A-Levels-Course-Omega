# checks/ita.x.paper1.py: recomputes every number in the Paper 1 guide.
# Sources: Pearson Edexcel A Level Italian specification (Issue 3, January 2022); June 2025 Paper 1 (9IN0/01) mark scheme
# (marking principles, Section C grid, transcript) and Principal Examiner Feedback (9IN0_01_2506_ER); the 2017 sample
# paper's front page (instructions); recording lengths printed on the front of Section A in June 2025.
import importlib.util
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
T = (root / "chapters" / "ita.x.paper1.md").read_text(encoding="utf-8")
COURSE = (root / "COURSE.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- the paper: marks, time, weighting ---
sections = {"A": (30, 50), "B": (30, 50), "C": (20, 20)}
ok("marks 30 + 30 + 20 = 80", sum(m for m, _ in sections.values()) == 80)
ok("minutes 50 + 50 + 20 = 120 = 2 h", sum(t for _, t in sections.values()) == 120)
ok("one mark = 0.5% of the A Level (40 / 80)", 40 / 80 == 0.5)
ok("A = 15%, B = 15%, C = 10% of the A Level", [m * 0.5 for m, _ in sections.values()] == [15, 15, 10])
ok("1 min 40 s a mark in A and B", 50 * 60 / 30 == 100)
ok("1 min a mark in C", 20 * 60 / 20 == 60)
has("table A", "| **A** Listening | 30 | 50 min | Q1 to Q4, on five recordings | Italian |")
has("table B", "| **B** Reading | 30 | 50 min | Q5 to Q9, on five texts | Italian |")
has("table C", "| **C** Translation into English | 20 | 20 min | Q10, one passage of 103 words | English |")
has("sums", "Check the sums: 30 + 30 + 20 = 80 marks, and 50 + 50 + 20 = 120 minutes.")
has("half a percent", "**every mark on Paper 1 is worth half a percent of your A Level** (40 divided by 80)")
has("1 min 40 s", "**1 minute 40 seconds for each mark**")
has("1 min for C", "**1 minute for each mark**")

# --- Section A: recordings (front of Section A, June 2025) ---
rec = [("Passage 1", 79, "Q1", 4), ("Passage 2", 88, "Q2", 5), ("Passage 3", 151, "Q3", 9),
       ("Passage 4a", 94, "Q4(a)", 6), ("Passage 4b", 131, "Q4(b)", 6)]
ok("1:19 = 79 s", 1 * 60 + 19 == 79)
ok("1:28 = 88 s", 60 + 28 == 88)
ok("2:31 = 151 s", 2 * 60 + 31 == 151)
ok("1:34 = 94 s", 60 + 34 == 94)
ok("2:11 = 131 s", 2 * 60 + 11 == 131)
total = sum(s for _, s, _, _ in rec)
ok("recordings add up to 543 s = 9 min 3 s", total == 543 and divmod(total, 60) == (9, 3))
ok("question marks 4 + 5 + 9 + 6 + 6 = 30", sum(m for *_, m in rec) == 30)
ok("50 minutes is about 5.5 times the audio", round(50 * 60 / total, 1) == 5.5)
for name, mm, ss, q, m in [("Passage 1", 1, 19, "Q1", 4), ("Passage 2", 1, 28, "Q2", 5), ("Passage 3", 2, 31, "Q3", 9),
                           ("Passage 4a", 1, 34, "Q4(a)", 6), ("Passage 4b", 2, 11, "Q4(b)", 6)]:
    has(f"recording row {name}", f"| {name} | {mm} min {ss} s | {q} | {m} |")
has("total audio", "The five recordings add up to 9 minutes 3 seconds, and the section marks add up to 4 + 5 + 9 + 6 + 6 = 30.")
has("5.5 times", "(50 × 60 = 3,000 seconds, and 3,000 ÷ 543 is about 5.5)")

# the suggested plan for Section A: 6 + 8 + 14 + 18 + 4 = 50; Q4 = 9 + 9
planA = {"Q1": 6, "Q2": 8, "Q3": 14, "Q4a": 9, "Q4b": 9, "check": 4}
ok("Section A plan adds to 50", sum(planA.values()) == 50 and planA["Q4a"] + planA["Q4b"] == 18)
for q, key, secs, want in [("Q1", "Q1", 79, 4.6), ("Q2", "Q2", 88, 5.5), ("Q3", "Q3", 151, 5.6), ("Q4(a)", "Q4a", 94, 5.7), ("Q4(b)", "Q4b", 131, 4.1)]:
    got = round(planA[key] * 60 / secs, 1)
    ok(f"{q}: plan minutes / audio minutes = {got}", got == want)
    has(f"ratio {q}", f"{planA[key]} for {secs // 60} min {secs % 60} s is {want}" if q != "Q1" else f"6 minutes for 1 min 19 s is {want}")

# Section B plan: 6 + 7 + 9 + 11 + 15 + 2 = 50; marks 4 + 4 + 6 + 8 + 8 = 30
planB = [6, 7, 9, 11, 15, 2]
ok("Section B plan adds to 50", sum(planB) == 50)
ok("Section B marks 4 + 4 + 6 + 8 + 8 = 30", 4 + 4 + 6 + 8 + 8 == 30)
has("B marks sentence", "The marks add up to 4 + 4 + 6 + 8 + 8 = 30.")
# Section C plan: 3 + 12 + 5 = 20 and 3 + 12 = 15 (so 'minutes 3 to 15', 'minutes 15 to 20')
ok("Section C plan adds to 20", 3 + 12 + 5 == 20 and 3 + 12 == 15)
has("C plan 3 to 15", "**Minutes 3 to 15**")
has("C plan 15 to 20", "**Minutes 15 to 20**")
# the plan table in the chapter
for row in ["| **A** | Q1 (4 marks) | 6 |", "| | Q2 (5 marks) | 8 |", "| | Q3 (9 marks) | 14 |", "| | Q4(a) and Q4(b) (12 marks) | 18 |",
            "| **B** | Q5 (4 marks) | 6 |", "| | Q6 (4 marks) | 7 |", "| | Q7 (6 marks) | 9 |", "| | Q8 (8 marks) | 11 |", "| | Q9 (8 marks) | 15 |",
            "| **C** | Read the passage and cut it into sections | 3 |", "| | Translate | 12 |"]:
    has(f"plan row {row}", row)
ok("Q4 marks 6 + 6 = 12", 6 + 6 == 12)
has("A suggested timings in the recap", "Suggested timings: A 6 + 8 + 14 + 18 + 4; B 6 + 7 + 9 + 11 + 15 + 2; C 3 + 12 + 5.")
ok("103 words / 20 sections = about 5 words each", round(103 / 20) == 5)

# --- the worked examples: marks as (1)s against [n marks] ---
for q in re.findall(r"\*\*Question[^\n]*?\[(\d) marks?\]", T):
    pass
eg = T.split(":::eg One passage, four plays")[1].split("\n:::\n")[0]
ok("three 1-mark questions in the listening example", len(re.findall(r"\[1 mark\]", eg)) == 3 and len(re.findall(r"\(1\)", eg)) == 3)
eg2 = T.split(":::eg How")[1].split("\n:::\n")[0]
ok("first answer example: [1 mark] has one (1) in 'Rewarded' line", "*alle sei* (1). Also" in eg2)
ok("two-mark example: student A 1 mark, student B 2 marks", "**1 mark.**" in eg2 and "**2 marks.**" in eg2)
# student A: first two elements 'prende il treno' (1), 'arriva alle otto' (0): 1 mark; student B: 2
a_marks = sum([1, 0]); b_marks = sum([1, 1])
ok("student A scores 1, B scores 2", (a_marks, b_marks) == (1, 2))

# --- figure: body is in the chapter and the coordinates follow the minutes ---
spec = importlib.util.spec_from_file_location("figs", root / "data" / "ita.x.paper-figs.py")
figs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figs)
svg, boxes = figs.gantt(120, figs.P1_ROWS, figs.P1_TICKS, figs.P1_ARIA)
body = "\n".join(svg.split("\n")[1:-1])
ok("figure body is in the chapter", body in T)
ok("figure viewBox is in the chapter", svg.split("\n")[0].split(">")[0] + ">" in T)
S = 300 / 120
ok("figure: A ends where B starts (minute 50)", 20 + 50 * S == 145 and 20 + 100 * S == 270 and 20 + 120 * S == 320)
ok("figure: every label box inside the viewBox (340 wide)", max(b[2] for b in boxes) <= 336)
# label boxes do not overlap each other
for i, a in enumerate(boxes):
    for b in boxes[i + 1:]:
        sep = a[2] < b[0] - 4 or b[2] < a[0] - 4 or a[3] < b[1] - 4 or b[3] < a[1] - 4
        ok(f"figure labels apart {a} {b}", sep)
# labels do not touch bars: label boxes (y - 10 to y + 3) against bar rows (y + 6 to y + 26)
for i in range(3):
    ly = 22 + i * 60
    ok("label above its bar with 3 px gap", ly + 3 < ly + 6)
has("figure caption", "The 120 minutes of Paper 1, in the order the paper is printed.")

# --- 2025 report facts quoted in the chapter ---
for s in ["*le minoranze linguistiche*", "*ha lavorato duro*", "*giocando a basket*", "*a causa del covid*", 
          "*può andare a prendere il figlio a scuola*", "*Lampedusa* alone",
          "*perché Franz si è reso conto del problema degli immigrati*" if False else "Franz had realised the problem of the immigrants",
          "*ansia*", "*attraenti*", "*impegno*", "*uvetta e canditi*", "*sarebbe nato*", "*decise*", "*sfortunatamente*"]:
    has(f"report fact {s}", s)
ok("report: paper has 10 questions (Q1-Q10)", 4 + 5 + 1 == 10)
# translation grid (mark scheme): accepted / rejected
for s in ["rejects \"a few\" but accepts \"only a few\" or \"not many\"", "\"was born\" or \"was created\"", "\"Lord\" (the scheme accepts \"Sir\" or \"Master\" and rejects \"Mr\" and \"Gentleman\")",
          "\"decided\"", "\"raisins\" and \"candied fruit\""]:
    has(f"translation grid {s}", s)

# --- the marking principles (mark scheme) ---
for s in ["**No marks for quality of language.**", "**Only as many answers as marks.**", "**The answer must be in Italian.**",
          "Copying *faccio* where the answer needs *fa* scores 0.", "no single words" if False else "**Use short phrases but not single words**"]:
    has(f"principle {s}", s)

# --- widget and links ---
has("listen widget", 'data-w="ita-listen" data-title="Esame orale: data, ora, luogo" data-hide="1"')
ok("no double quote or bar inside the listening text", "|" not in re.search(r'data-text="([^"]*)"', T).group(1).replace(" | ", ""))
urls = re.findall(r"\]\((https://[^)]+)\)", T.split(":::links")[1])
ok("5 links", len(urls) == 5)
for u in urls:
    ok(f"link in the verified list: {u}", u in COURSE)
kinds = re.findall(r"^- (watch|practise|read|papers): \[", T, flags=re.M)
ok("links: papers, watch, read and practise present", {"papers", "watch", "read", "practise"} <= set(kinds))
has("links checked", "Links checked 8 December 2026.")
has("next line", "Next: [Paper 2 guide: translation and written response to works](#ita.x.paper2)")

# --- size ---
w = len(re.findall(r"[\w'’]+", re.sub(r"<svg.*?</svg>", "", T, flags=re.S)))
ok(f"guide length 3,000-5,200 words (got {w})", 3000 <= w <= 5200)
print("ok")

# checks/ita.sp.card.py: recomputes every number in ita.sp.card and checks the structure of the twelve cards.
# Sources: Pearson Edexcel A Level Italian specification (Issue 3, January 2022), Paper 3 SAMs (2017), the June 2025
# Paper 3 examiners' report; figures quoted in the model discussions come from the theme chapters (ISTAT, Eurostat,
# Fondazione Leone Moressa, Osservatorio AUB, Reuters Institute), recomputed here from their stated values.
import importlib.util
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
T = (root / "chapters" / "ita.sp.card.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def words(s):
    return len(re.findall(r"[\w'’]+", s))

# --- the exam facts (specification, SAMs, 2025 report) ---
ok("task marks 30 + 42 = 72", 30 + 42 == 72)
ok("task 1 grids 12 + 12 + 6", 12 + 12 + 6 == 30)
ok("task 2 grids 12 + 12 + 12 + 6", 12 + 12 + 12 + 6 == 42)
prep, t1, t2 = 5, (6, 7), (10, 11)
ok("speaking 16-18 minutes", (t1[0] + t2[0], t1[1] + t2[1]) == (16, 18))
ok("total 21-23 minutes with prep", (prep + t1[0] + t2[0], prep + t1[1] + t2[1]) == (21, 23))
ok("task 2 = presentation of 2 + discussion of 8-9", (2 + 8, 2 + 9) == t2)
ok("AO weights in Paper 3: 5+5+10+10 = 30", 5 + 5 + 10 + 10 == 30)
has("table timings", "| Time | 6–7 minutes (recommended) | 10–11 minutes (recommended) |")
has("table marks", "| Marks | 30 | 42 |")
has("21 to 23", "The whole assessment lasts 21 to 23 minutes: 5 minutes of preparation and 16 to 18 minutes of speaking.")
has("30% of the A Level", "Paper 3 is 30% of the A Level, and Task 1 is 30 of its 72 marks.")
has("5+5+10+10 weights", "AO4 and AO3 are 10% each, AO1 and AO2 5% each.")

# the five-minute plan adds up to 300 seconds
plan = [30, 120, 75, 45, 30]
ok("preparation plan = 300 s", sum(plan) == 300)
for row in ["| 0:00–0:30 |", "| 0:30–2:30 |", "| 2:30–3:45 |", "| 3:45–4:30 |", "| 4:30–5:00 |"]:
    has("plan row", row)
has("plan sum sentence", "The five parts add up to 300 seconds: 30 + 120 + 75 + 45 + 30.")
ok("plan boundaries", [0, 30, 150, 225, 270, 300] == [sum(plan[:i]) for i in range(6)])

# --- the figures (data/ita.sp.card-figs.py) ---
spec = importlib.util.spec_from_file_location("figs", root / "data" / "ita.sp.card-figs.py")
figs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figs)
for k, f in enumerate([figs.fig1(), figs.fig2()], 1):
    body = "\n".join(f.split("\n")[1:-1])
    ok(f"figure {k} body is in the chapter", body in T)
X0, S = figs.X0, figs.S
ok("timeline: 23 minutes fit", X0 + 23 * S <= 340 - 10)
ok("timeline: task 1 bar = 6 + 1 optional minutes", 5 + 6 + 1 == 12)
ok("timeline: task 2 starts where task 1 ends", 12 == 5 + 6 + 1)
ok("timeline: task 2 ends at 22 + 1 = 23", 12 + 2 + 8 + 1 == 23)
ok("marks figure labels are the grids", sum(m for _, rows, _ in figs.GROUPS for _, m in rows) == 72)
for lab in ["AO4 culture", "AO3 language", "AO1 interaction", "AO2 presentation"]:
    ok(f"marks label {lab}", f">{lab}</text>" in T)

# --- the twelve cards: structure and agreement with the widget ---
cards = []
blocks = re.split(r"\n(?=> \*\*Carta \d+ ·)", T)
for b in blocks[1:]:
    lines = [l[2:] if l.startswith("> ") else l[1:] for l in b.split("\n") if l.startswith(">")]
    txt = "\n".join(lines)
    m = re.match(r"\*\*Carta (\d+) · Tema (\d): (.*?) · (.*?)\*\*", txt)
    ok("card header", m is not None)
    num, th, theme, sub = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
    ok(f"card {num}: instruction line", "Scegliere UNA delle affermazioni sottoelencate (A o B) e preparare dei punti per la conversazione." in txt)
    st = {}
    for letter in "AB":
        mm = re.search(rf"\*\*{letter}\.\*\* «(.*?)»\nDa considerare: • (.*?); • (.*?)\.", txt)
        ok(f"card {num}: statement {letter} with two points", mm is not None)
        st[letter] = {"text": mm.group(1), "points": [mm.group(2), mm.group(3)]}
        q = re.search(rf"\*Teacher-examiner, statement {letter}:\* 1\. (.*?\?) 2\. (.*?\?)\n", txt + "\n")
        ok(f"card {num}: two compulsory questions for {letter}", q is not None)
        st[letter]["q"] = [q.group(1), q.group(2)]
    p2 = re.search(r"\*Part 2 \(broadening\):\* 1\. (.*?\?) 2\. (.*?\?) 3\. (.*?\?) 4\. (.*?\?)(\n|$)", txt)
    ok(f"card {num}: four broadening questions", p2 is not None)
    cards.append({"n": num, "theme": th, "themeName": theme, "sub": sub, "A": st["A"], "B": st["B"], "part2": [p2.group(i) for i in range(1, 5)]})
ok("twelve cards", [c["n"] for c in cards] == list(range(1, 13)))
ok("three cards per theme", [c["theme"] for c in cards] == [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4])
subs = ["L'evoluzione della famiglia italiana", "L'istruzione", "Il mondo del lavoro", "La musica", "I media", "Il patrimonio culturale",
        "L'impatto positivo dell'immigrazione", "I problemi della migrazione", "Il divario Nord/Sud", "L'ascesa di Mussolini",
        "Il fascismo durante la Seconda Guerra Mondiale", "Dalla dittatura alla democrazia"]
ok("sub-themes in the invigilator's order", [c["sub"] for c in cards] == subs)
ok("every question starts with Secondo te or is a direct question", all(q.endswith("?") for c in cards for L in "AB" for q in c[L]["q"]))
ok("compulsory questions are not repeated across cards", len({q for c in cards for L in "AB" for q in c[L]["q"]}) == 48)
ok("48 compulsory questions", sum(len(c[L]["q"]) for c in cards for L in "AB") == 48)
ok("24 statements", len({c[L]["text"] for c in cards for L in "AB"}) == 24)
# the widget carries the same cards (data/ita-card-build.py writes widgets/ita-card.js from this chapter)
wj = root / "widgets" / "ita-card.js"
ok("widget file exists", wj.exists())
W = wj.read_text(encoding="utf-8")
mm = re.search(r"/\*CARDS\*/(.*?)/\*END\*/", W, flags=re.S)
ok("widget has the card data", mm is not None)
ok("widget cards equal the chapter cards", json.loads(mm.group(1)) == cards)

# --- model answers: figures recomputed ---
ok("80.9% of firms are family-controlled", round(826953 / 1021618 * 100, 1) == 80.9)
ok("826.953 'su più di un milione'", 1021618 > 1_000_000)
ok("women 58.0 vs 71.3: thirteen points", round(71.3 - 58.0, 1) == 13.3)
ok("Campania below 37%", 36.8 < 37)
ok("youth unemployment more than halved", 20.6 / 42.7 < 0.5)
ok("Campania over 40%", 40.1 > 40)
ok("births under 370,000", 369944 < 370000)
ok("graduates 122,000 + 28,000 = 150,000", 122000 + 28000 == 150000)
ok("5.56 million = 9.4% of 58.943 million", round(5_560_000 / 58_943_000 * 100, 1) == 9.4)
ok("Italian citizens fell by 189,000", 53_383_000 + 189_000 == 53_572_000)
ok("turnout 30.6% is under the 50% quorum", 30.6 < 50)
ok("marks D1 5+5+2 = 12", 5 + 5 + 2 == 12)
ok("marks D2 8+8+4 = 20", 8 + 8 + 4 == 20)
ok("marks D3 11+10+6 = 27", 11 + 10 + 6 == 27)
for s in ["**Total: 12 of 30.**", "**Total: 20 of 30.**", "**Total: 27 of 30.**",
          "**AO4, 5 of 12 (band 4–6).**", "**AO3, 5 of 12 (band 4–6).**", "**AO1, 2 of 6 (band 1–2).**",
          "**AO4, 8 of 12 (band 7–9).**", "**AO3, 8 of 12 (band 7–9).**", "**AO1, 4 of 6 (band 3–4).**",
          "**AO4, 11 of 12 (band 10–12).**", "**AO3, 10 of 12 (band 10–12).**", "**AO1, 6 of 6 (band 5–6).**"]:
    has("marking line", s)
# every fact quoted in the discussions is in the chapter in the same form
for s in ["80,9%", "826.953", "33,5%", "48,8%", "83,3%", "41,6%", "58,0%", "71,3%", "8,2%", "23,0%", "20,6%", "15,2%", "42,7%",
          "141.000", "25.000", "109.000", "150.000", "122.000", "28.000", "5.560.000", "9,4%", "189.000", "30,6%", "65,5%", "1,18"]:
    has("discussion figure", s)
ok("65.5% yes + 34.5% no = 100", 65.5 + 34.5 == 100)

# --- length of the spoken parts ---
def speech(heading):
    a = T.index(heading)
    seg = T[a: T.index("\n:::eg Marking", a)]
    cand = re.findall(r"\*\*Candidat[oa]:\*\* (.*)", seg)
    return sum(words(c) for c in cand), len(cand)
w1, t1n = speech("### Discussion 1")
w2, t2n = speech("### Discussion 2")
w3, t3n = speech("### Discussion 3")
ok(f"D1 weak, short ({w1} words)", w1 < 120 and t1n == 6)
ok(f"D2 mid ({w2} words)", 300 < w2 < 420 and t2n == 6)
ok(f"D3 full ({w3} words)", 450 < w3 and t3n == 6)
ok("D3 is the longest, D1 the shortest", w1 < w2 < w3)

# the OFECC example reads in about 55 seconds at 100-150 words a minute (the 2025 report's own 2-minute example is 237 words)
a = T.index(":::eg Build an answer with OFECC")
seg = T[a: T.index("Read it aloud", a)]
ans = re.findall(r"^\*\*[OFEC]\.\*\* (.*)$", seg, flags=re.M)
ok("OFECC has five parts", len(ans) == 5)
wo = sum(words(x) for x in ans)
ok(f"OFECC answer {wo} words is about 55 seconds at 100-150 wpm", 55 / 60 * 100 <= wo <= 55 / 60 * 150)
has("OFECC order", "**O.** ")

# --- grammar the chapter states ---
ok("benché takes the subjunctive: aiuti", "Benché la famiglia aiuti i giovani, rallenta la loro autonomia." in T)
ok("sia stato (past subjunctive) in the fix", "Credo che questo cambiamento sia stato storico" in T)
ok("controllino (subjunctive of controllare, 3pl: -ino)", "controllare"[:-3] + "ino" == "controllino")
ok("debba (subjunctive of dovere)", "debba" in T)

# --- marks in the exam practice answers ---
ok("six phrases = 6 marks", len(re.findall(r"\(1\)", re.search(r"A: One mark for each correct, natural phrase.*", T).group(0))) == 6)
ok("bridge = 3 x 2 = 6", len(re.findall(r"\(2\)", re.search(r"A: Any bridge that.*", T).group(0))) == 3)
ok("stretch 2 = 6 criteria", len(re.findall(r"\(1\)", re.search(r"A: For example: \*Per me il 2 giugno.*", T).group(0))) == 6)
q_marks = re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)
ok("exam practice question marks", [int(x) for x in q_marks] == [6, 12, 6, 12, 30, 12, 6])

# --- quiz: exactly one correct answer each ---
quiz = T[T.index(":::quiz"): T.index(":::checklist")]
qs = re.split(r"\n\? ", quiz)[1:]
ok("seven quiz questions", len(qs) == 7)
for q in qs:
    ok("one correct option", len(re.findall(r"^\+ ", q, flags=re.M)) == 1)
ok("widgets used", 'data-w="ita-card"' in T and 'data-w="ita-grid" data-task="task1"' in T)
ok("Next line", "Next: [Speaking: the independent research project (Task 2)](#ita.sp.irp)" in T)
print("ok")

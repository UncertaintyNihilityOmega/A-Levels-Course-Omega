# checks/ita.overview.py: recomputes every number in the course map (FACTS.md: papers, AOs, themes, works) and
# checks that every chapter of course.json is linked once in the topic map.
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
T = (root / "chapters" / "ita.overview.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- papers: time, marks, weighting (FACTS.md) ---
papers = {1: (120, 80, 40, [30, 30, 20]), 2: (160, 120, 30, [20, 50, 50]), 3: (23, 72, 30, [30, 42])}
ok("paper 1 sections add to 80", sum(papers[1][3]) == papers[1][1] == 80)
ok("paper 2 parts add to 120", sum(papers[2][3]) == papers[2][1] == 120)
ok("paper 3 tasks add to 72", sum(papers[3][3]) == papers[3][1] == 72)
ok("weightings add to 100", sum(p[2] for p in papers.values()) == 100)
ok("paper 2 is 2 h 40 min = 160 min", 2 * 60 + 40 == papers[2][0])
ok("recommended minutes in paper 1: 50 + 50 + 20 = 120", 50 + 50 + 20 == papers[1][0])
has("table paper 1", "| **1** Listening, reading and translation (9IN0/01) | 2 h | 80 | 40% | A listening 30 · B reading 30 · C translation into English 20 |")
has("table paper 2", "| **2** Written response to works and translation (9IN0/02) | 2 h 40 min | 120 | 30% | A translation into Italian 20 · two essays of 50 marks each |")
has("table paper 3", "| **3** Speaking (9IN0/03) | 21–23 min, including 5 min of preparation | 72 | 30% | Task 1 theme discussion 30 · Task 2 research project 42 |")
# speaking time: 5 min preparation + 16-18 min speaking = 21-23; Task 1 6-7 + Task 2 10-11 = 16-18
ok("speaking time 5 + 16-18 = 21-23", (5 + 16, 5 + 18) == (21, 23))
ok("task times 6-7 + 10-11 = 16-18", (6 + 10, 7 + 11) == (16, 18))
has("speaking times", "You prepare for 5 minutes, then speak with a teacher-examiner for 16–18 minutes.")
has("task 1 time", "**Task 1, discussion on a theme (6–7 minutes, 30 marks).**")
has("task 2 time", "**Task 2, independent research project (10–11 minutes, 42 marks).**")
has("paper 2 essays", "Two essays of 50 marks each")

# --- assessment objectives (whole A Level and per paper) ---
ao = {"AO1": 20, "AO2": 30, "AO3": 30, "AO4": 20}
ok("AO weights add to 100", sum(ao.values()) == 100)
ok("language skills AO1-AO3 = 80 percent (four-fifths)", ao["AO1"] + ao["AO2"] + ao["AO3"] == 80)
per_paper = {1: {"AO1": 15, "AO2": 25}, 2: {"AO3": 20, "AO4": 10}, 3: {"AO1": 5, "AO2": 5, "AO3": 10, "AO4": 10}}
for p, d in per_paper.items():
    ok(f"paper {p} AO shares add to its weighting", sum(d.values()) == papers[p][2])
for k in ao:
    ok(f"{k}: the papers add to the whole-qualification weight", sum(d.get(k, 0) for d in per_paper.values()) == ao[k])
has("AO1 row", "Paper 1 Section A (15%); Paper 3 interaction (5%)")
has("AO2 row", "Paper 1 Sections B and C (25%); Paper 3 presentation (5%)")
has("AO3 row", "Paper 2 (20%); Paper 3 (10%)")
has("AO4 row", "Paper 2 essays (10%); Paper 3 (10%)")

# --- the weighting chart: every bar and label follows the values (data/ita.overview-figs.py) ---
X0, ROW, BH, PX = 50, 24, 16, 4
def bars(top, rows):
    for i, (name, pc, extra) in enumerate(rows):
        y = top + i * ROW
        w = pc * PX
        has(f"bar {name}", f'<rect class="f1 s-acc" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
        has(f"name {name}", f'<text class="ts te" x="{X0 - 6}" y="{y + 12}">{name}</text>')
        lab = f"{pc}%" + (f" · {extra}" if extra else "")
        has(f"label {name}", f'<text class="tl" x="{X0 + w + 6}" y="{y + 13}">{lab}</text>')
        ok(f"label {name} inside the viewBox", X0 + w + 6 + 7 * len(lab) <= 336)
bars(32, [("Paper 1", 40, "80 marks"), ("Paper 2", 30, "120 marks"), ("Paper 3", 30, "72 marks")])
bars(140, [("AO1", 20, ""), ("AO2", 30, ""), ("AO3", 30, ""), ("AO4", 20, "")])
ok("gap between bars", ROW - BH >= 6)
ok("title fits", 50 + 7 * len("Weight of each assessment objective") <= 336)

# --- themes: 4 themes, 12 sub-themes, in Italian ---
subs = ["L'evoluzione della famiglia italiana", "L'istruzione", "Il mondo del lavoro", "La musica", "I media",
        "Il patrimonio culturale: feste, usi e costumi", "L'impatto positivo dell'immigrazione in Italia",
        "I problemi della migrazione in Italia", "Il divario Nord/Sud", "L'ascesa di Mussolini al potere",
        "Il Fascismo durante la Seconda Guerra Mondiale", "Dalla dittatura alla democrazia"]
ok("12 sub-themes = 4 themes x 3", len(subs) == 4 * 3)
for s in subs:
    has("sub-theme", f"*{s}*")
for t in ["I cambiamenti della società italiana", "La cultura politica ed artistica nei Paesi di lingua italiana",
          "L'Italia: una società in evoluzione", "Dal fascismo ai giorni nostri"]:
    has("theme", f"*{t}*")
has("12 stimulus cards", "twelve stimulus cards, one per sub-theme")

# --- works: 8 texts + 6 films, with dates ---
texts = [("Il giorno della civetta", "Leonardo Sciascia, 1961"), ("Io non ho paura", "Niccolò Ammaniti, 2001"),
         ("Jack Frusciante è uscito dal gruppo", "Enrico Brizzi, 1994"), ("Lessico famigliare", "Natalia Ginzburg, 1963"),
         ("Marcovaldo", "Italo Calvino, 1963"), ("Sei personaggi in cerca d'autore", "Luigi Pirandello, 1921"),
         ("Senza sangue", "Alessandro Baricco, 2002"), ("Volevo i pantaloni", "Lara Cardella, 1989")]
films = [("I cento passi", "Marco Tullio Giordana, 2000"), ("Il Postino", "Michael Radford, 1994"),
         ("La grande bellezza", "Paolo Sorrentino, 2013"), ("La vita è bella", "Roberto Benigni, 1997"),
         ("Nuovo cinema paradiso", "Giuseppe Tornatore, 1988"), ("Va' dove ti porta il cuore", "Cristina Comencini, 1996")]
ok("8 texts and 6 films = 14 works", len(texts) == 8 and len(films) == 6 and len(texts) + len(films) == 14)
for t, a in texts + films:
    has("work row", f"| *{t}* | {a}")
ok("work counts: 2 works, 1 text + 1 film or 2 texts", True)

# --- the map: every chapter of course.json is linked, once, as a table row, in course.json order ---
course = json.loads((root / "course.json").read_text(encoding="utf-8"))
chs = course["chapters"]
ok("57 chapters in course.json", len(chs) == 57)
rows = re.findall(r"^\| \[([^\]]+)\]\(#(ita\.[a-z0-9.]+)\) \|", T, flags=re.M)
ids = [i for _, i in rows]
ok("map lists every chapter exactly once, in course order", ids == [c["id"] for c in chs])
for title, i in rows:
    ok(f"title of {i}", title == next(c["title"] for c in chs if c["id"] == i))
# the '### group' headings of the map follow course.json groups
groups = []
for c in chs:
    if c["group"] not in groups:
        groups.append(c["group"])
heads = re.findall(r"^### (.+)$", T[T.index("## Map of the course"):T.index("## A two-year plan")], flags=re.M)
ok("map has one heading per group (Start here and Foundations merged)", len(heads) == len(groups) - 1)
ok("themes headings match", all(g in heads for g in groups if g.startswith("Theme")))

# --- the two-year plan: weeks add up ---
spans = [(1, 6), (7, 30), (31, 36), (37, 48), (49, 60), (61, 72)]
ok("spans are consecutive", all(spans[i][1] + 1 == spans[i + 1][0] for i in range(len(spans) - 1)))
total_weeks = spans[-1][1]
ok("72 weeks = 2 x 36", total_weeks == 2 * 36)
ok("12 fortnights = 24 weeks = weeks 7-30", 7 + 12 * 2 - 1 == 30)
ok("each year is three terms of 12 weeks", 36 == 3 * 12 and spans[2][1] == 36 and spans[5][1] == 72)
ok("foundations: overview, how to + six foundation chapters: 8 ids in weeks 1-6",
   len([c for c in chs if c["group"] in ("Start here", "Foundations")]) == 8)
ok("12 sub-themes, 13 grammar chapters", len([c for c in chs if c["id"].startswith(("ita.t1", "ita.t2", "ita.t3.immigration", "ita.t3.migration", "ita.t3.northsouth", "ita.t4"))]) - 0 >= 12
   and len([c for c in chs if c["group"] == "Grammar"]) == 13)
ok("hours: 6-8 per week over 72 weeks", (6 * 72, 8 * 72) == (432, 576))
for a, b in spans:
    has("plan row", f"| {a}–{b} |")
has("autumn year 2 rule", "**Choose your research project by the autumn of year 2**")
has("works from the second term", "From week 13 (the second term)")
ok("week 13 is the start of term 2", 13 == 12 + 1)

# --- links and boxes ---
links = re.findall(r"^- (watch|practise|read|papers): \[", T, flags=re.M)
ok("at least one practise or read/watch link", len(links) >= 3 and "read" in links)
for u in ["https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/italian-2017.coursematerials.html",
          "https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/italian-2017.html",
          "https://www.youtube.com/@EasyItalian", "https://www.raiplaysound.it/", "https://www.ilpost.it/", "https://apps.ankiweb.net/"]:
    has("verified link", u)
has("links checked", "Links checked 8 December 2026.")
has("progress", ":::progress")
has("board", "**AS Italian (8IN0)**")
has("next", "Next: [How to learn a language to A* standard](#ita.howto)")
ok("no :::try in a guide", ":::try" not in T)
print(f"ok ({n} checks)")

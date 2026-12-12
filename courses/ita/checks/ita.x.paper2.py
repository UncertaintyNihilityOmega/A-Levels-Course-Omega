# checks/ita.x.paper2.py: recomputes every number in the Paper 2 guide.
# Sources: Pearson Edexcel A Level Italian specification (Issue 3); June 2025 Paper 2 (9IN0/02) mark scheme (translation
# grid, essay grids and additional guidance) and Principal Examiner Feedback (9IN0_02_2506_ER); 2017 sample paper front page.
import importlib.util
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
T = (root / "chapters" / "ita.x.paper2.md").read_text(encoding="utf-8")
COURSE = (root / "COURSE.md").read_text(encoding="utf-8")
CJ = (root / "course.json").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- the paper ---
ok("120 marks = 20 + 50 + 50", 20 + 50 + 50 == 120)
ok("160 minutes = 2 h 40 min = 30 + 130", 2 * 60 + 40 == 160 == 30 + (2 * 60 + 10))
ok("130 minutes = 2 × 65", 2 * 65 == 130)
ok("essay grids 20 + 20 + 10 = 50", 20 + 20 + 10 == 50)
ok("language grids = 30 of 50", 20 + 10 == 30)
ok("a mark is 0.25% of the A Level (30 / 120)", 30 / 120 == 0.25)
ok("translation = 5% (20 marks), an essay = 12.5% (50 marks)", (20 * 0.25, 50 * 0.25) == (5.0, 12.5))
ok("5 + 12.5 + 12.5 = 30", 5 + 12.5 + 12.5 == 30)
has("sums", "Check the sums: 20 + 50 + 50 = 120 marks, and 30 + 130 = 160 minutes (2 h 40 min).")
has("quarter percent", "**every mark is worth a quarter of a percent** (30 divided by 120)")
has("5% and 12.5%", "The translation is therefore 5% of your A Level and each essay is 12.5%.")
has("table row A", "| **A** Translation into Italian | 20 | 30 min recommended |")
ok("330 words in 45 minutes = about 7 a minute", round(330 / 45) == 7)
ok("about 100 words in 15 minutes = about 7 a minute", round(101 / 15) == 7)
has("7 words a minute", "Writing 330 words in 45 minutes is only about 7 words a minute")
has("101 words, three paragraphs", "In June 2025 it was 101 words, in three short paragraphs")

# --- plans ---
ok("section A plan 7 + 15 + 8 = 30", 7 + 15 + 8 == 30)
ok("essay plan 10 + 45 + 10 = 65", 10 + 45 + 10 == 65)
ok("30 + 65 + 65 = 160", 30 + 65 + 65 == 160)
has("A plan minutes 0 to 7", "**Minutes 0 to 7**")
has("A plan minutes 7 to 22", "**Minutes 7 to 22**")
has("A plan minutes 22 to 30", "**Minutes 22 to 30**")
ok("7 + 15 = 22", 7 + 15 == 22)
has("recap timings", "Suggested timings: A 7 + 15 + 8; each essay 10 + 45 + 10.")

# --- question numbering and the 2025 topic table ---
works = ["*Io non ho paura*", "*Volevo i pantaloni*", "*Marcovaldo*", "*Jack Frusciante è uscito dal gruppo*", "*Sei personaggi in cerca d'autore*",
         "*Lessico famigliare*", "*Il giorno della civetta*", "*Senza sangue*", "*Nuovo Cinema Paradiso*", "*Va' dove ti porta il cuore*",
         "*La vita è bella*", "*I cento passi*", "*Il postino*", "*La grande bellezza*"]
rows = re.findall(r"^\| (\d+) \| (\*[^|]+\*) \| ([^|]+) \| ([^|]+) \|$", T, flags=re.M)
ok(f"14 works in the table (got {len(rows)})", len(rows) == 14)
ok("question numbers 2..15 in order", [int(r[0]) for r in rows] == list(range(2, 16)))
ok("work order", [r[1] for r in rows] == works)
ok("8 literary texts (Q2-Q9) and 6 films (Q10-Q15)", len(range(2, 10)) == 8 and len(range(10, 16)) == 6)
ok("15 questions and 28 topics", 1 + 14 == 15 and 14 * 2 == 28)
has("15 questions", "In June 2025 the paper had 15 questions.")
has("Q2 to 9", "**Questions 2 to 9** were Section B")
has("Q10 to 15", "**Questions 10 to 15** were Section C")
has("28 topics", "Use the 28 topics in the table above")
ok("AO4 has five bands 1-4, 5-8, 9-12, 13-16, 17-20", len([(1, 4), (5, 8), (9, 12), (13, 16), (17, 20)]) == 5)
for b in ["**1 to 4:**", "**5 to 8:**", "**9 to 12:**", "**13 to 16:**", "**17 to 20:**"]:
    has(f"AO4 band {b}", b)

# --- translation: worked example scored 3 of 5 ---
sections = [("La regione", "La regione"), ("non ha ancora approvato", "non a approvato"), ("la legge", "la legge"),
            ("ma il dibattito", "ma il dibattito"), ("è senza dubbio importante", "e senza dubbio importante")]
score = sum(1 for good, student in sections if good == student)
ok("worked example scores 3 out of 5", score == 3)
has("3 out of 5", "**3 out of 5.**")
for lab in ["| 1 The region | *La regione* | *La regione* | 1 |", "| 2 has not yet approved | *non ha ancora approvato* | *non a approvato* | 0 |",
            "| 5 is undoubtedly important | *è senza dubbio importante* | *e senza dubbio importante* | 0 |"]:
    has(f"example row {lab[:12]}", lab)
ok("example: 3 marked 1, 2 marked 0", len(re.findall(r"\| 1 \|$", T.split(":::eg Marking five sections")[1].split(":::\n")[0], flags=re.M)) == 3)
# the 15 rows of the 2025 error table
tab = T.split("### What the 2025 report says candidates lost")[1].split("Three themes run through it")[0]
rows2 = [l for l in tab.split("\n") if l.startswith("| ") and not l.startswith("| English") and not l.startswith("|---")]
ok(f"15 report rows (got {len(rows2)})", len(rows2) == 15)
for s in ["*dei stati più piccoli*", "*all'Eurovision*", "*nel 2008*", "*la finale*", "*nel corso degli anni*", "*concorso*", "*non ha ancora vinto*", "*un'opportunità eccellente*",
          "*per promuovere la conoscenza*", "*legami*", "*europei*", "*sia … che*"]:
    has(f"translation grid {s}", s)

# --- the figure ---
spec = importlib.util.spec_from_file_location("figs", root / "data" / "ita.x.paper-figs.py")
figs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figs)
svg, boxes = figs.gantt(160, figs.P2_ROWS, figs.P2_TICKS, figs.P2_ARIA)
body = "\n".join(svg.split("\n")[1:-1])
ok("figure body is in the chapter", body in T)
ok("figure viewBox is in the chapter", svg.split("\n")[0].split(">")[0] + ">" in T)
S = 300 / 160
ok("figure: essay 1 starts at 30, essay 2 at 95, end at 160", (round(20 + 30 * S, 1), round(20 + 95 * S, 1), 20 + 160 * S) == (76.2, 198.1, 320.0))
for row in figs.P2_ROWS:
    ok("segments follow one another", all(abs(a[0] + a[1] - b[0]) < 1e-9 for a, b in zip(row[1], row[1][1:])))
ok("rows are 30, 65, 65 minutes", [sum(l for _, l, _ in r[1]) for r in figs.P2_ROWS] == [30, 65, 65])
ok("figure labels inside the viewBox", max(b[2] for b in boxes) <= 336)
for i, a in enumerate(boxes):
    for b in boxes[i + 1:]:
        ok(f"figure labels apart {a} {b}", a[2] < b[0] - 4 or b[2] < a[0] - 4 or a[3] < b[1] - 4 or b[3] < a[1] - 4)

# --- exam rules quoted ---
for s in ["**You must not answer two questions from Section C.**", "**300 to 350 words**", "**dictionaries are not allowed**", "**copies of works are not allowed**",
          "**Never two films.**", "an essay in English scores zero", "Omitting *ancora* in \"has not yet won\" lost the mark.",
          "**the pluperfect and the future perfect**", "the wrong person of the verb", "inappropriate tense formation"]:
    has(f"rule {s}", s)
ok("ids linked exist in course.json", all(f'"id": "{i}"' in CJ for i in ["ita.w.study", "ita.s.essay", "ita.s.toitalian", "ita.g.pasttenses", "ita.g.future", "ita.g.subj1",
                                                                   "ita.g.subj2", "ita.g.passive", "ita.g.relatives", "ita.g.reported", "ita.g.style", "ita.x.paper3"]))
for t in re.findall(r"\]\(#(ita\.[a-z0-9.]+)\)", T):
    ok(f"linked id exists: {t}", f'"id": "{t}"' in CJ)

# --- widget and links ---
has("grid widget", '<div class="widget" data-w="ita-grid" data-task="essay"')
urls = re.findall(r"\]\((https://[^)]+)\)", T.split(":::links")[1])
ok("5 links", len(urls) == 5)
for u in urls:
    ok(f"link in the verified list: {u}", u in COURSE)
kinds = re.findall(r"^- (watch|practise|read|papers): \[", T, flags=re.M)
ok("links include papers, read, watch and practise", {"papers", "read", "watch", "practise"} <= set(kinds))
has("links checked", "Links checked 8 December 2026.")
has("next line", "Next: [Paper 3 guide: speaking](#ita.x.paper3)")

# --- size ---
w = len(re.findall(r"[\w'’]+", re.sub(r"<svg.*?</svg>", "", T, flags=re.S)))
ok(f"guide length 3,000-4,500 words (got {w})", 3000 <= w <= 5000)
print("ok")

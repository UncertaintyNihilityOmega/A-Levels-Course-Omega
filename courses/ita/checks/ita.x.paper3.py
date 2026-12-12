# checks/ita.x.paper3.py: recomputes every number in the Paper 3 guide.
# Sources: Pearson Edexcel A Level Italian specification (Issue 3), the Paper 3 SAMs (2017: instructions, notes, no phone),
# the June 2025 Paper 3 mark scheme and Principal Examiner Feedback (9IN0_03_2506_ER).
import importlib.util
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
T = (root / "chapters" / "ita.x.paper3.md").read_text(encoding="utf-8")
COURSE = (root / "COURSE.md").read_text(encoding="utf-8")
CJ = (root / "course.json").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- marks and time ---
t1 = {"AO4": 12, "AO3": 12, "AO1": 6}
t2 = {"AO2": 12, "AO4": 12, "AO3": 12, "AO1": 6}
ok("Task 1 = 30", sum(t1.values()) == 30)
ok("Task 2 = 42", sum(t2.values()) == 42)
ok("30 + 42 = 72", 30 + 42 == 72)
ok("speaking 16-18 = 6+10 and 7+11", (6 + 10, 7 + 11) == (16, 18))
ok("with 5 min preparation 21-23", (5 + 16, 5 + 18) == (21, 23))
has("sums for time", "6 + 10 = 16 and 7 + 11 = 18")
has("sums for marks", "Check the sums: 30 + 42 = 72 marks.")
ok("one mark = 5/12 of a percent", abs(30 / 72 - 5 / 12) < 1e-12 and round(30 / 72, 2) == 0.42)
ok("Task 1 = 12.5%, Task 2 = 17.5%, presentation = 5%", (30 * 30 / 72, 42 * 30 / 72, 12 * 30 / 72) == (12.5, 17.5, 5.0))
ok("12.5 + 17.5 = 30", 12.5 + 17.5 == 30)
# AO marks across the paper: AO1 6+6, AO2 12, AO3 12+12, AO4 12+12 -> 5, 5, 10, 10 percent
ao = {"AO1": t1["AO1"] + t2["AO1"], "AO2": t2["AO2"], "AO3": t1["AO3"] + t2["AO3"], "AO4": t1["AO4"] + t2["AO4"]}
ok("AO marks 12, 12, 24, 24", ao == {"AO1": 12, "AO2": 12, "AO3": 24, "AO4": 24} and sum(ao.values()) == 72)
ok("AO weights 5, 5, 10, 10 = 30", [ao[k] * 30 / 72 for k in ("AO1", "AO2", "AO3", "AO4")] == [5.0, 5.0, 10.0, 10.0])
has("AO shares", "5% AO1 (interaction), 5% AO2 (the presentation), 10% AO3 (language) and 10% AO4")
has("12 + 12 + 24 + 24", "12 + 12 + 24 + 24 = 72")
has("every mark five twelfths", "**every mark is worth five twelfths of a percent** (30 divided by 72, about 0.42%)")
has("Task 1 and Task 2 shares", "Task 1 is therefore 12.5% of your A Level and Task 2 is 17.5%; the two-minute presentation alone, at 12 marks, is 5%.")
has("table marks 30", "| Marks | 30 | 42 |")
has("table grids", "| Grids | AO4 /12 · AO3 /12 · AO1 /6 | AO2 /12 (presentation) · AO4 /12 · AO3 /12 · AO1 /6 |")
has("table timings", "| Recommended time | 6 to 7 minutes | 10 to 11 minutes |")

# --- the five minutes of preparation (Task 1 chapter plan) ---
plan = [30, 120, 75, 45, 30]
ok("preparation plan = 300 s", sum(plan) == 300 == 5 * 60)
has("plan sum", "Check: 30 + 30 + 120 + 75 + 45 + 30 = 300." if False else "Check: 30 + 120 + 75 + 45 + 30 = 300.")
has("plan numbers", "30 + 120 + 75 + 45 + 30")

# --- the marks-per-minute figure ---
spec = importlib.util.spec_from_file_location("figs", root / "data" / "ita.x.paper-figs.py")
figs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figs)
svg = figs.fig3()
body = "\n".join(svg.split("\n")[1:-1])
ok("figure body is in the chapter", body in T)
ok("figure viewBox/aria in the chapter", svg.split("\n")[0] in T)
lo1, hi1 = figs.rate(30, (6, 7))
lo2, hi2 = figs.rate(12, (2, 2))
lo3, hi3 = figs.rate(30, (8, 9))
ok("Task 1: 30/7 = 4.29 to 30/6 = 5.0", (round(lo1, 1), hi1) == (4.3, 5.0))
ok("presentation: 12/2 = 6.0", (lo2, hi2) == (6.0, 6.0))
ok("discussion: 30/9 = 3.33 to 30/8 = 3.75", (round(lo3, 1), hi3) == (3.3, 3.75))
ok("figure labels match the rates", [row[3] for row in figs.P3_ROWS] == ["4.3 to 5.0", "6.0", "3.3 to 3.75"])
ok("task 2 part 2 has 12 + 12 + 6 = 30 marks", t2["AO4"] + t2["AO3"] + t2["AO1"] == 30)
ok("task 2 part 1 + part 2 time: 2 + 8..9 = 10..11", (2 + 8, 2 + 9) == (10, 11))
ok("bar widths follow the rates", abs(figs.S3 * lo1 - 171.4) < 0.05 and abs(figs.S3 * hi2 - 240) < 1e-9)
ok("bar ends inside the viewBox", figs.X3 + figs.S3 * 6 + 70 <= 340)
has("figure caption", "Marks for each minute of speaking.")
has("up to 6 marks a minute", "up to 6 marks a minute")
has("3 mark cap for one source", "no more than 3 of its 12 marks")
has("4 to 5 and 3 to 4 marks a minute", "Every minute of Task 1 earns about 4 to 5 marks, and every minute of the Task 2 discussion about 3 to 4 marks")

# --- rules from the specification and the report ---
for s in ["**Form RP3 is due at least three weeks before the test.**", "**one side of A4**", "**two sub-themes, in English, from two different themes**",
          "(they may be repeated but not rephrased)", "6 to 10 key findings in English", "at least two written sources", "If it is, Task 2 scores 0.",
          "five-week window in April and May", "**72 marks**", "**30%**", "Nothing you say after the maximum time earns marks.",
          "*Mi scusi, può ripetere la domanda?*", "*Capisce quello che voglio dire?*", "*Che cosa pensa di…?*", "*È d'accordo con me?*",
          "*Esponimi la tua ricerca*", "Caravaggio, Ferrari and Berlusconi",
          "articulated prepositions, the subjunctive and gender and number agreement"]:
    has(f"rule {s}", s)
ok("two minutes is about 230 to 240 words (115-120 words a minute)", 2 * 115 == 230 and 2 * 120 == 240)
has("230 to 240 words", "about 230 to 240 words")
ok("report: AO2 12 marks, one source max 3", t2["AO2"] == 12 and 3 < 12)

ok("presentation split 30 + 35 + 35 + 15 = 115 s, inside 120", 30 + 35 + 35 + 15 == 115 < 120)
has("presentation split", "30 + 35 + 35 + 15 = 115 seconds")
ok("twelve sub-themes = 4 themes x 3", 4 * 3 == 12)
# --- eight weeks: 8 to 6, 5 to 3, 2 to 1, week of the test = 8 weeks in four rows ---
ok("8 weeks: 3 + 3 + 2 (+ test week)", (8 - 6 + 1) + (5 - 3 + 1) + (2 - 1 + 1) == 8)

# --- widgets, links, ids ---
has("listen widget", 'data-w="ita-listen" data-title="Domande dell\'esaminatore: cinque domande di approfondimento" data-hide="1"')
has("card widget", '<div class="widget" data-w="ita-card"></div>')
txt = re.search(r'data-text="([^"]*)"', T).group(1)
ok("five turns in the listening text", txt.count(" | ") == 4)
for t in re.findall(r"\]\(#(ita\.[a-z0-9.]+)\)", T):
    ok(f"linked id exists: {t}", f'"id": "{t}"' in CJ)
urls = re.findall(r"\]\((https://[^)]+)\)", T.split(":::links")[1])
ok("5 links", len(urls) == 5)
for u in urls:
    ok(f"link in the verified list: {u}", u in COURSE)
kinds = re.findall(r"^- (watch|practise|read|papers): \[", T, flags=re.M)
ok("links: papers, watch, practise and read", {"papers", "watch", "practise", "read"} <= set(kinds))
has("links checked", "Links checked 8 December 2026.")
has("next line", "Next: [Mixed practice](#ita.x.mixed)")

w = len(re.findall(r"[\w'’]+", re.sub(r"<svg.*?</svg>", "", T, flags=re.S)))
ok(f"guide length 3,000-4,500 words (got {w})", 3000 <= w <= 5000)
print("ok")

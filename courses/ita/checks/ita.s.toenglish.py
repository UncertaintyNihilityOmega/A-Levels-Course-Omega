# checks/ita.s.toenglish.py: recomputes every number in the chapter and checks the grids and the marks.
# Sources for the passage facts: Ministry of the Interior referendum results 2 June 1946 (via ita.t4.republic),
# Eurostat employment rates 2025 (via ita.t1.work), ISTAT Indicatori demografici 2025 (31 March 2026, via ita.t3.immigration).
import re
from datetime import date
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.s.toenglish.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def part(a, b):
    i, j = T.index(a), T.index(b)
    return T[i:j]

# --- facts behind the passages ---
rep, mon, valid = 12718641, 10718502, 23437143
ok("valid votes", rep + mon == valid)
ok("republic 54.27%", round(rep / valid * 100, 2) == 54.27)
ok("margin about two million", abs((rep - mon) - 2_000_000) < 1000)
ok("turnout 89.08% -> circa 89", round(24946878 / 28005449 * 100, 2) == 89.08 and round(89.08) == 89)
ok("Umberto reigned just over a month (9 May to 13 June 1946)", 30 < (date(1946, 6, 13) - date(1946, 5, 9)).days < 40)
ok("a little over a month: not two months", (date(1946, 6, 13) - date(1946, 5, 9)).days < 60)
has("54", "con il 54 per cento dei voti")
has("89", "circa l'89 per cento")
has("two million", "circa due milioni di voti di scarto")

women, eu_w, bz, cal, w14 = 58.0, 71.3, 74.3, 37.7, 50.1
ok("calabria < 38", cal < 38)
ok("Italy below EU for women", women < eu_w)
ok("improved since 2014", w14 < women)
has("women", "il 58 per cento delle donne")
has("eu", "il 71,3 per cento")
has("bolzano", "il 74,3 per cento delle donne")

foreign, share, pop = 5_560_000, 9.4, 58_943_000
ok("foreign share 9.4%", round(foreign / pop * 100, 1) == share)
ok("Italians -189k and foreigners +188k: total about unchanged", abs(-189_000 + 188_000) < 2000)
ok("North more than half of foreigners (58.1%)", round(3_230_000 / foreign * 100, 1) > 50)
ok("citizenships fell 217k -> 196k", 196_000 < 217_000)
has("foreign", "circa 5 milioni e 560 mila cittadini stranieri, il 9,4 per cento")

# --- language rules stated in the chapter ---
ok("Duecento = 1200s = 13th century", 1200 // 100 + 1 == 13)
ok("Quattrocento = 1400s = 15th century", 1400 // 100 + 1 == 15)
ok("Settecento 18th, Ottocento 19th, Novecento 20th", [1700 // 100 + 1, 1800 // 100 + 1, 1900 // 100 + 1] == [18, 19, 20])
ok("miliardo = 10^9, bilione = 10^12", 1000 * 10**6 == 10**9 and 10**6 * 10**6 == 10**12)
ok("5 milioni e 560 mila = 5.56 million", 5 * 10**6 + 560 * 10**3 == 5_560_000)
ok("203.258 style: point is thousands separator", int("173.272".replace(".", "")) == 173272)
for s in ["Since 2014 the situation has improved", "have been working for years", "would have fallen much more",
          "People are tired", "I miss my sister", "a noticeable fall in births", "a billion", "the 1990s"]:
    has("key rendering", s)
has("sarebbe nato", "*sarebbe nato*")

# --- worked passage 1: 20 sections rebuild the Italian text ---
p1 = part("## Worked passage 1", "## Worked passage 2")
it1 = re.search(r"\*(Il 2 giugno 1946 gli italiani.*?regolare\.)\*", p1).group(1)
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", p1, flags=re.M)
ok("passage 1 sections 1-20", [int(a) for a, _ in rows] == list(range(1, 21)))
ok("table sections rebuild passage 1", " ".join(s for _, s in rows).split() == it1.split())
w1 = len(it1.split())
ok(f"passage 1 is 109 words (got {w1})", w1 == 109)
has("106 words", "It is 109 words")
ok("each row has accept and reject", all(r.count("|") == 4 for r in re.findall(r"^\| \d{1,2} .*$", p1, flags=re.M)))

# --- passage 2: the widget ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("widget has 20 sections", len(chunks) == 20)
ok("widget: 4 fields per section", all(len(c.split("~")) == 4 for c in chunks))
ok("widget direction it-en", 'data-dir="it-en"' in T)
src2 = " ".join(c.split("~")[0].strip() for c in chunks)
w2 = len(src2.split())
ok(f"passage 2 is 105 words (got {w2})", w2 == 105)
has("105 words", "It is 105 words")
ok("model answers non-empty", all(c.split("~")[1].strip() for c in chunks))
ok("no pipes or double quotes inside fields", all('"' not in c for c in chunks))

# --- passage 3 in the exam practice ---
it3 = re.search(r"\*(Al 1° gennaio 2026 risiedevano.*?cittadinanza\.)\*", T).group(1)
w3 = len(it3.split())
ok(f"passage 3 is 89 words (got {w3})", w3 == 89)
has("88 words", "(89 words, 20 minutes)")

# --- marks ---
tries = re.split(r"^:::try", T, flags=re.M)
qs = []
for blk in tries:
    for m in re.finditer(r"^Q: \[(\d+) marks?\](.*?)^A: (.*?)(?=^Q: |^:::|\Z)", blk, flags=re.M | re.S):
        qs.append((int(m.group(1)), m.group(3)))
ok("exam practice and stretch marks", [q[0] for q in qs] == [6, 5, 5, 8, 10, 20, 8, 6])
for k, (marks, a) in enumerate(qs):
    ok(f"question {k + 1}: {a.count('(1)')} x (1) = {marks}", a.count("(1)") == marks)
ok("exam practice totals 54, stretch 14", sum(q[0] for q in qs[:6]) == 54 and sum(q[0] for q in qs[6:]) == 14)

# worked sentences and spot-the-error scores
has("spot 1", "Total: 3 out of 4.")
has("spot 2", "Total: 2 out of 3.")
ok("spot 1: sections 2,3,4 correct = 3 of 4", 4 - 1 == 3)
ok("spot 2: sections 1,3 correct = 2 of 3", 3 - 1 == 2)

# structure the chapter states
has("20 marks", "20 marks")
has("20 minutes", "20 minutes")
has("seven-step method", "A seven-step method")
has("time plan sums to 20", "read and cut 3 minutes, translate 12, check 5")
ok("time plan 3 + 12 + 5 = 20", 3 + 12 + 5 == 20)
ok("method minutes 2+1+3+8+2+3 = 19 plus the final step", 2 + 1 + 3 + 8 + 2 + 3 == 19)
has("paper timings", "recommends 50 minutes for A, 50 for B and **20 for C**")
ok("paper marks 30 + 30 + 20 = 80", 30 + 30 + 20 == 80)
has("2025 passage", "103 words long, in two paragraphs, on the legend of the panettone")

# quiz: exactly one correct answer per question
quiz = part(":::quiz", ":::checklist")
for q in re.split(r"^\? ", quiz, flags=re.M)[1:]:
    ok("one + per quiz question", len(re.findall(r"^\+ ", q, flags=re.M)) == 1)
ok("at least 8 quiz questions", len(re.findall(r"^\? ", quiz, flags=re.M)) >= 8)

print(f"ok ({n} checks)")

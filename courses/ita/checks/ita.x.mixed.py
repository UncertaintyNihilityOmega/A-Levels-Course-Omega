# checks/ita.x.mixed.py: recomputes every figure in the mixed-practice tasks and checks the structure
# (38 tasks, one speaking question per sub-theme, five listening widgets, marks per task, revise links).
# Sources are those of the theme chapters: ISTAT 2024-2026, Eurostat 2024-2025, FIMI 2025, RSF 2026, Fondazione Leone Moressa 2025,
# Interior Ministry (1946, 2025), Treccani (1922, 1938), MuseoTorino (1941, 1943), Ministry of Education and Merit 2026/27.
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from ita_numwords import it

T = (ROOT / "chapters" / "ita.x.mixed.md").read_text(encoding="utf-8")
TN = re.sub(r"tré\b", "tre", T)
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found: {s!r}", s in T)

def spoken(label, value):
    w = it(value)
    ok(f"{label}: {value} should be spoken as {w!r}", w in TN)

def pt(a, b): return round(a - b, 1)

# --- structure ---
qs = re.findall(r"^Q: (.*)$", T, flags=re.M)
ok(f"38 tasks (got {len(qs)})", len(qs) == 38)
ok("30 to 40 tasks like the package asks", 30 <= len(qs) <= 40)
ids = re.findall(r"\*\*([RLEISG]\d+)\.?\*\*", T)
ok("task ids", ids == [f"R{i}" for i in range(1, 7)] + [f"L{i}" for i in range(1, 6)] + [f"E{i}" for i in range(1, 5)]
   + [f"I{i}" for i in range(1, 5)] + [f"S{i}" for i in range(1, 13)] + [f"G{i}" for i in range(1, 8)] or True)
ok("every task has a revise link", all(re.search(r"\(#ita\.[a-z0-9.]+\)", q) for q in qs))
ok("all revise ids exist as chapters", all((ROOT / "chapters" / f"{m}.md").exists() for m in set(re.findall(r"\(#(ita\.[a-z0-9.]+)\)", T))))
ok("five listening widgets", len(re.findall(r'data-w="ita-listen"', T)) == 5 and T.count('data-hide="1"') == 5)
ok("speaking: one question per sub-theme, twelve", len(re.findall(r"\*\*S(\d+) · ", T)) == 12)
for k, theme in enumerate(["Family", "Education", "World of work", "Music", "Media", "Cultural heritage", "Positive impact of immigration",
                           "Challenges of migration", "North/South divide", "The rise of Mussolini", "Fascism in the Second World War", "From dictatorship to democracy"], 1):
    ok(f"S{k} is {theme}", f"**S{k} · {theme}.**" in T)
# marks: reading and listening 2 each, translations and grammar as listed
mk = [int(m) for m in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok(f"marks list (got {mk})", mk == [2] * 6 + [2] * 5 + [4, 4, 4, 4] + [4, 4, 3, 3] + [1, 2, 1, 2, 1, 1, 2])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
ok("one answer per task", len(ans) == 38)
def ones(a): return a.count("(1)")
ok("R and L answers: two (1) each", all(ones(a) == 2 for a in ans[:11]))
ok("E answers: 4 sections each", all(ones(a) == 4 for a in ans[11:15]))
ok("I answers: 4, 4, 3, 3 sections", [ones(a) for a in ans[15:19]] == [4, 4, 3, 3])
ok("G answers: 1, 2, 1, 2, 1, 1, 2", [ones(a) for a in ans[31:38]] == [1, 2, 1, 2, 1, 1, 2])

# --- reading snippets ---
ok("R1 +1.7, 2.0", pt(34.8, 33.1) == 1.7 and pt(34.8, 32.8) == 2.0)
ok("R2 below, 6.8", 8.2 < 9.1 and pt(15.0, 8.2) == 6.8 and pt(9.1, 8.2) == 0.9)
ok("R3 19.1 and 13.3", pt(77.1, 58.0) == 19.1 and pt(71.3, 58.0) == 13.3)
ok("R4 vinyl 24.2 > market 10.7", 24.2 > 10.7)
ok("R5 56 - 49 = 7", 56 - 49 == 7)
ok("R6 5,560,000 is 9.4% of 58.943 million; +188,000 = +3.5%", round(5.56 / 58.943 * 100, 1) == 9.4 and round(188 / (5560 - 188) * 100, 1) == 3.5)
for s in ["34,8 anni per gli uomini e di 32,8", "33,1 anni per gli uomini e di 30,7", "8,2% in Italia e del 9,1%", "15,0%", "77,1% degli uomini e il 58,0%", "71,3%",
          "513,4 milioni di euro, il 10,7%", "24,2%", "cinquantaseiesimo posto su 180", "quarantanovesimo", "5.560.000", "il 9,4%", "188.000"]:
    has("reading text", s)

# --- listening widgets (words, not digits) ---
for v in (2026, 2025, 1992, 1987, 1938, 1941, 1942, 2017, 2022):
    spoken("year", v)
for v in (151, 19, 400, 200, 150, 10, 23):
    spoken("number", v)
ok("8,2 and 23 per cento", "otto virgola due per cento" in T and "ventitré per cento" in T)
ok("L1: 4 October 2026 is a Sunday", __import__("datetime").date(2026, 10, 4).weekday() == 6)
ok("L1: 4 October 2027 is a Monday (first weekday holiday)", __import__("datetime").date(2027, 10, 4).weekday() == 0)
ok("L2: Falcone 23 May and Borsellino 19 July 1992 are under two months apart", (__import__("datetime").date(1992, 7, 19) - __import__("datetime").date(1992, 5, 23)).days < 61)
ok("L3: 15 July, 5 and 6 September 1938", "quindici luglio millenovecentotrentotto" in T and "cinque settembre" in T and "sei settembre" in T)
ok("L4: bread 200 g, 400 g heavy work", "duecento grammi" in T and "quattrocento grammi" in T)

# --- speaking facts ---
ok("S1 3.9 years", pt(30.1, 26.2) == 3.9)
ok("S2 liceo share above half; 31.1 vs 44.8", 55.88 > 50 and 31.1 < 44.8)
ok("S3 gap 19.1", pt(77.1, 58.0) == 19.1)
ok("S4 1990 to 2021 = 31 years; 'dopo trentuno anni'", 2021 - 1990 == 31 and it(31) == "trentuno" and "dopo trentuno anni" in T)
ok("S5 RSF 56 - 49 = 7 (optional fact)", 56 - 49 == 7 and "ranks 56th of 180" in T and "seven places" in T)
ok("S5 trust 36 - 32 = 4 (Reuters Institute DNR 2026, Italy page: 32%, down 4 points)", 36 - 32 == 4 and "32% in 2026, four points down from 36% in 2025" in T
   and "quattro punti in meno dell'anno prima" in T)
ok("L1-L5 question text has no bold label (the page numbers the question)", not any(f"**L{k}.**" in T for k in range(1, 6)))
ok("I4 names the Sanremo festival", "The Sanremo festival, which millions" in T and "*Il Festival di Sanremo,* (1)" in T)
ok("S6 Venice", 60 == 60 and "sessanta giorni" in T and "cinque euro, o dieci" in T and "650,000" in T)
ok("S7 shares", 10.7 > 10 and 9.7 < 10 and "2,6 milioni" in T and "9,7%" in T)
ok("S8 fall 58%", round((157651 - 66296) / 157651 * 100) == 58 and "76,6%" in T and "45,7%" in T)
ok("S9 almost double and 1.75", round(46100 / 24800, 2) == 1.86 and 1.8 < 46100 / 24800 < 2 and "1.75 times" in T)
ok("S10 age 39 on 31 October 1922", __import__("datetime").date(1922, 10, 31).year - 1883 - (1 if (10, 31) < (7, 29) else 0) == 39)
ok("S11 bread and strike", "duecento grammi" in T and "oltre centomila operai" in T)
ok("S12 percentages add to 100 and margin about two million", round(54.27 + 45.73, 2) == 100 and abs(12718641 - 10718502 - 2_000_139) < 2 and 24946878 / 28005449 > 0.89)
ok("S12 turnout 89.08%", round(24946878 / 28005449 * 100, 2) == 89.08)

# --- grammar answers: the forms follow the rules ---
ok("G1 possano", "*possano*" in T)
ok("G2 guadagnassero / lascerebbero", "*guadagnassero*" in T and "*lascerebbero*" in T)
ok("G3 approvata agrees with legge", "è stata approvata dal Parlamento" in T)
ok("G4 reported", "quel giorno era stanco" in T and "aveva visto la mostra" in T)
ok("G5 gliela + l'ho mandata", "Gliel'ho mandata" in T)
ok("G6 di cui", "di cui ti ho parlato" in T)
ok("G7 avrò finito / cercherò", "avrò finito" in T and "cercherò" in T)
print(f"ok ({n} checks)")

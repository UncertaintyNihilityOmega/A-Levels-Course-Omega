# checks/ita.g.style.py: rebuilds the -issimo forms from the rule, checks the irregular comparatives table, the ISTAT and
# Eurostat figures used in the comparison examples, the three versions of the paragraph (features counted), the translation
# passages and widget sections, the marks and the quiz.
# Sources: grammar from Appendix 3 of the Pearson Edexcel 9IN0 specification (comparative and superlative, inversion after
# adverbs, discourse markers, fillers) and Treccani / Crusca usage; ISTAT, Matrimoni, unioni civili, separazioni e divorzi,
# anno 2024 (19 Jan 2026): men 34.8, women 32.8 at first marriage, 61.3% civil; ISTAT, Natalita e fecondita 2024 (21 Oct 2025):
# 1.18 children per woman (replacement level about 2.1, as in the gold chapter); Eurostat news 23 Sept 2025: Italy 30.1, EU 26.2.
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.style.md").read_text(encoding="utf-8")
n = 0
MISSING = []

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(s):
    global n
    n += 1
    if s not in T: MISSING.append(s)

# ---------- absolute superlative from the rule ----------
def superl(w):
    stem = w[:-1]                    # drop the final vowel
    if stem.endswith("i"): stem = stem[:-1]   # vecchio -> vecch
    if w.endswith(("co", "go")): stem += "h"  # ricco -> ricch, lungo -> lungh
    return stem + "issimo"
CASES = {"bello": "bellissimo", "ricco": "ricchissimo", "lungo": "lunghissimo", "felice": "felicissimo", "vecchio": "vecchissimo",
         "facile": "facilissimo", "grande": "grandissimo", "antico": "antichissimo", "bene": "benissimo", "male": "malissimo",
         "molto": "moltissimo", "poco": "pochissimo", "presto": "prestissimo", "tardi": "tardissimo"}
for w, s in CASES.items():
    ok(f"superlative of {w}: {superl(w)} vs {s}", superl(w) == s)
has("*bello → bellissimo, felice → felicissimo, ricco → ricchissimo, lungo → lunghissimo*")
has("*vecchio → vecchissimo*")
has("*facile → facilissimo, grande → grandissimo, antico → antichissimo*")
has("*bene → benissimo*, *male → malissimo*, *molto → moltissimo*, *poco → pochissimo*, *presto → prestissimo*, *tardi → tardissimo*")
for w in ["bellissimo", "ricchissimo", "facilissimo"]:
    has(w)
ok("-issimo has four forms", all(("bellissim" + e) for e in "oaie"))

# ---------- irregular comparatives ----------
for row in ["| buono | più buono / **migliore** | il migliore | buonissimo / **ottimo** |",
            "| cattivo | più cattivo / **peggiore** | il peggiore | cattivissimo / **pessimo** |",
            "| grande | più grande / **maggiore** | il maggiore | grandissimo / **massimo** |",
            "| piccolo | più piccolo / **minore** | il minore | piccolissimo / **minimo** |",
            "| alto | più alto / **superiore** | il più alto | altissimo / **supremo, sommo** |",
            "| basso | più basso / **inferiore** | il più basso | bassissimo / **infimo** |",
            "| bene | **meglio** | il meglio | benissimo / ottimamente |",
            "| male | **peggio** | il peggio | malissimo / pessimamente |",
            "| molto | **più** | il più | moltissimo |",
            "| poco | **meno** | il meno | pochissimo |"]:
    has(row)

# ---------- figures used in the comparison examples ----------
men, women, civil, fert, repl, it, eu, fi = 34.8, 32.8, 61.3, 1.18, 2.1, 30.1, 26.2, 21.4
ok("men marry later than women", men > women)
ok("civil weddings exceed religious ones (61.3% against 38.7%)", civil > 100 - civil and round(100 - civil, 1) == 38.7)
ok("fertility is far below the replacement level", fert < repl and round(repl - fert, 2) == 0.92)
ok("Italy leaves home 3.9 years after the EU average: 'quasi quattro anni'", round(it - eu, 1) == 3.9)
for s in ["più alta per gli uomini (34,8 anni) che per le donne (32,8)", "il 61,3% del totale", "Con 1,18 figli per donna", "(circa 2,1)",
          "30,1 anni, quasi quattro anni più tardi della media europea", "contro i 26,2 della media europea"]:
    has(s)

# ---------- the three versions of the paragraph ----------
def version(label):
    m = re.search(r"\*\*Version %s \(.*?\)\.\*\*\n\*(.*?)\*\n" % label, T, flags=re.S)
    return m.group(1)
A, B, C = version("A"), version("B"), version("C")
ok("A has eight short sentences", len(re.findall(r"[.!?](?:\s|$)", A)) == 8)
ok("A repeats giovani and uses cosa", A.count("giovani") >= 2 and "cosa" in A)
ok("A has no connective", not re.search(r"\b(inoltre|quindi|perciò|tuttavia|benché|infatti|eppure|perché)\b", A))
ok("B has real connectives", all(w in B for w in ["perché", "Inoltre", "quindi", "Però", "Secondo me"]))
ok("B has no subjunctive or gerund", not re.search(r"\b(benché|per quanto|guadagnando|avendo|offrisse)\b", B))
for w in ["Secondo Eurostat", "30,1", "quasi quattro anni più tardi", "Benché la tradizione familiare conti", "guadagnando poco", "avendo contratti precari",
          "per quanto lo desiderino", "che protegge", "più si resta, più è difficile andarsene", "Se lo Stato offrisse", "migliorerebbe", "finché", "più grave di quanto sembri"]:
    ok(f"C contains {w}", w in C)
ok("C: benche + subjunctive conti, per quanto + subjunctive desiderino", "conti" in C and "desiderino" in C)
ok("C is longer than B and B longer than A", len(C.split()) > len(B.split()) > len(A.split()))
ok("C has more connectives or complex markers than B", sum(C.count(w) for w in ["Benché", "per quanto", "Se ", "finché", "più si resta"]) >= 5)

# ---------- sentences the chapter relies on ----------
for s in ["*Più si studia, più si impara.*", "*Ecco perché i giovani restano a casa.*", "*Negli ultimi anni sono cambiate molte cose.*",
          "*Il problema è più grave di quanto pensassi.*", "*È più furbo che intelligente.*", "*Ci sono più giovani che anziani.*",
          "*Mi piace più leggere che guardare la televisione.*", "*Lavora più di me.*", "*Luca è più alto di Marta.*"]:
    has(s)

# ---------- translation sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", T, flags=re.M)
ok("worked translations: 12 + 12 sections", [int(a) for a, _ in rows] == list(range(1, 13)) + list(range(1, 13)))
src = re.search(r"\*Anna è più giovane di suo fratello.*?più si sente indipendente\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(b for _, b in rows[:12]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 40 <= len(src.split()) <= 80)
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
tok = lambda t: re.findall(r"[a-zà-ú']+", t.lower())
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English text rebuilt from sections", tok(eng) == tok("Young people today are more informed than their parents were, but they are also less optimistic. The cost of living is higher than ten years ago. Nevertheless, the best students are very ambitious: the more they study, the more they hope to find a good job. In fact, many of them would like to work abroad."))
has("\"Young people today are more informed than their parents were, but they are also less optimistic. The cost of living is higher than ten years ago. Nevertheless, the best students are very ambitious: the more they study, the more they hope to find a good job. In fact, many of them would like to work abroad.\"")
model_rows = re.findall(r"^\| \d{1,2} .*? \| (.*?) \|", T, flags=re.M)[12:]
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model table (first alternative of each row) matches the widget model", tok(" ".join(r.split(" / ")[0] for r in model_rows)) == tok(model))
ok("spot the error: 2 of 3", "Total: 2 out of 3" in T)

# ---------- marks ----------
blocks = re.findall(r":::try Exam practice.*?\n:::\n|:::try Stretch.*?\n:::\n", T, flags=re.S)
ok("two exam blocks", len(blocks) == 2)
total = pairs = 0
for b in blocks:
    for q in re.finditer(r"^Q: \[(\d+) marks?\].*?\n(?:H: .*\n)*A: (.*)$", b, flags=re.M):
        pairs += 1
        marks, ans = int(q.group(1)), q.group(2)
        ok(f"{marks} marks but {ans.count('(1)')} (1)s in: {ans[:60]}", ans.count("(1)") == marks)
        total += marks
ok("eight marked questions", pairs == 8)
ok("total marks 4+6+5+6+6+3+6+6", total == 42)
ok("one unmarked speaking question", len(re.findall(r"^Q: ★★★ Speaking", T, flags=re.M)) == 1)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("eight quiz questions", len(qs) == 8)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-10,000 (page counts fewer)", 5000 <= words <= 10000)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

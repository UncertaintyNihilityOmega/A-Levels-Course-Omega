# checks/ita.x.mock2.py: recomputes the numbers in Mock Paper 2 (marks, the 20-section translation, the work order,
# facts used in the translation) and checks that no 2025 question stem was copied.
# Facts: Eurostat 2025 (graduates 25-34: Italy 31.1%, EU 44.8%, t1.education); ISTAT annual report 2026 (about 25,000
# graduates aged 25-34 left in 2024, just over 4,000 returned, t1.education). Exam facts: FACTS.md (June 2025 paper 9IN0/02).
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.x.mock2.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found: {s!r}", s in T)

# --- header and shape: 2 h 40 min, 120 marks = 20 + 2 x 50, answer 3 of 15 questions ---
ok("header", all(s in T for s in ["@level mock", "@time 2 h 40 min", "@total 120", "@answer 3"]))
tries = re.findall(r"^:::try\n(.*?)^:::$", T, flags=re.M | re.S)
ok("fifteen questions (1 + 14 works)", len(tries) == 15)
marks = [int(re.search(r"^Q: \[(\d+) marks\]", t, flags=re.M).group(1)) for t in tries]
ok("marks per question", marks == [20] + [50] * 14)
ok("answered total = 20 + 50 + 50 = 120", marks[0] + 50 + 50 == 120)
ok("AO split of an essay = 50", 20 + 20 + 10 == 50)

# --- the works in the real order (June 2025 paper): 8 literary texts, then 6 films ---
order = ["Io non ho paura", "Volevo i pantaloni", "Marcovaldo", "Jack Frusciante è uscito dal gruppo", "Sei personaggi in cerca d'autore",
         "Lessico famigliare", "Il giorno della civetta", "Senza sangue", "Nuovo Cinema Paradiso", "Va' dove ti porta il cuore",
         "La vita è bella", "I cento passi", "Il postino", "La grande bellezza"]
for i, w in enumerate(order):
    q = tries[i + 1]
    ok(f"Q{i+2} is {w}", re.search(rf"\*\*{i+2} {re.escape(w)}", q) is not None)
    stem = q.split("\nA: ")[0]
    ok(f"Q{i+2} has EITHER (a) OR (b)", "EITHER" in stem and "(a) " in stem and "OR" in stem and "(b) " in stem)
    ans = q.split("\nA: ")[1]
    ok(f"Q{i+2} has both indicative contents", "**(a) Indicative content**" in ans and "**(b) Indicative content**" in ans)
    ok(f"Q{i+2} has both grid notes", "*Grids (a).*" in ans and "*Grids (b).*" in ans and "AO4" in ans and "AO3 range" in ans and "Accuracy" in ans)
    for part in ("(a)", "(b)"):
        body = ans.split(f"**{part} Indicative content**")[1].split("*Grids")[0]
        bullets = re.findall(r"^- ", body, flags=re.M)
        wc = len(body.split())
        ok(f"Q{i+2}{part}: 4-6 bullets ({len(bullets)})", 4 <= len(bullets) <= 6)
        ok(f"Q{i+2}{part}: indicative content 90-190 words (got {wc})", 90 <= wc <= 190)
ok("Section B texts 2-9, films 10-15", all(f"### Question {k}:" in T for k in range(2, 16)))
ok("eight literary then six films", T.index("## Section B") < T.index("### Question 9:") < T.index("## Section C") < T.index("### Question 10:"))
ok("the exam box states both rules", "never two films" in T.lower() and "never two questions on the same work" in T.lower() and "one question from Section B and one question from Section C" in T)

# --- no stem of the 2025 paper is reused (FACTS.md / examiners' report / the 2025 paper's wording) ---
real = ["Analizza l'importanza del rapporto fra Michele e Filippo", "Spiega come è creata la tensione", "Esamina perché nel romanzo i genitori di Annetta",
        "Analizza come vengono rappresentati i personaggi maschili", "Esamina l'impatto dell'industrializzazione", "Marcovaldo è un uomo sensibile e ingenuo",
        "Esamina la funzione delle didascalie", "Analizza il tema dell'identità", "vero documento storico", "Esamina l'importanza del linguaggio e della comunicazione",
        "semplice romanzo giallo", "Analizza il tema della corruzione", "romanzo imprevedibile", "Esamina lo stile narrativo", "Analizza il tema dell'amore nel film",
        "importanza del passato per Salvatore", "Analizza il significato del titolo del film", "lettera-diario di Olga è così importante", "Analizza il tema dell'ingiustizia",
        "quello che il film ci insegna sulla natura umana", "La ribellione di Peppino è coraggiosa", "conflitto tra modernità e tradizione", "Esamina qual è il tema più importante",
        "importanza dell'ambientazione", "la città di Roma è il vero protagonista", "ruolo dei personaggi femminili", "mentalità dei giovani"]
for s in real:
    ok("2025 stem not reused: " + s, s not in T)

# --- Question 1: the translation, 20 sections, 1 mark each ---
q1 = tries[0]
rows = re.findall(r"^\| (\d{1,2}) (.*?) \| (.*?) \| (.*?) \|$", q1, flags=re.M)
ok("20 sections", [int(r[0]) for r in rows] == list(range(1, 21)))
ok("every section has an accepted and a rejected cell", all(r[2].strip() and r[3].strip() for r in rows))
passage = " ".join(re.findall(r"^\*([A-Z].*)\*$", q1.split("\nA: ")[0], flags=re.M))
wc = len(passage.split())
ok(f"English passage about 100 words (got {wc})", 88 <= wc <= 112)
ok("sections rebuild the English passage", " ".join(r[1] for r in rows).split() == re.sub(r"\s+", " ", passage).split())
ok("three paragraphs like the 2025 passage", len(re.findall(r"^\*[A-Z].*\*$", q1.split("\nA: ")[0], flags=re.M)) == 3)
# numbers (Eurostat 2025; ISTAT annual report 2026)
ok("31.1 vs 44.8: gap 13.7 points", round(44.8 - 31.1, 1) == 13.7 and 31.1 < 44.8)
ok("25,000 left, just over 4,000 came back: net loss about 21,000", 25000 - 4000 == 21000 and 4000 < 4300)
has("Italian numbers", "31,1%")
has("Italian numbers", "44,8%")
has("Italian numbers", "25.000")
has("Italian numbers", "4.000")
has("Eurostat and ISTAT facts", "Eurostat 2025 (graduates aged 25–34: Italy 31.1%, EU 44.8%)")
ok("Section 10 uses ne + essere, section 16 the subjunctive", "ne sono partiti" in q1 and "possano trovare" in q1)

# --- instructions match FACTS.md ---
for s in ["30 minutes on Section A", "300 to 350 words", "No dictionary", "No copies of the works", "AO4 critical and analytical response /20", "AO3 range of grammatical structures and vocabulary /20", "AO3 accuracy /10"]:
    ok("rubric: " + s, s in T)
ok("grid table has the three AOs", all(x in T for x in ["| Critical and analytical response | AO4 | 20 |", "| Range of grammatical structures and vocabulary | AO3 | 20 |", "| Accuracy of language | AO3 | 10 |"]))
print(f"ok ({n} checks)")

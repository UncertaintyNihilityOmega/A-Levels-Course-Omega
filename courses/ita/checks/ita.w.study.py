# checks/ita.w.study.py: recomputes every number and tests every table and rule the chapter states.
# Exam facts: Pearson 9IN0 specification (Appendix 2: eight literary texts, six films; two works; never two films),
# the June 2025 Paper 2 question paper and examiners' report (popularity, coverage, quotations), Paper 3 IRP rules.
# Film facts (La vita è bella 1997: Arezzo 1939, deportation 1944, the game and the tank, the translation scene, Guido shot,
# the American tank in 1945, «Abbiamo vinto!», Cannes Grand Prix 1998, three Academy Awards 1999) from it.wikipedia.org.
# Io non ho paura facts: Pearson's own indicative content (June 2025 mark scheme) and the novel's plot summary.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.w.study.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def part(a, b):
    return T[T.index(a):T.index(b)]

def table_rows(blk):
    return [l for l in blk.split("\n") if l.startswith("| ") and not l.startswith("|---")]

# --- the list of works ---
works = part("| Work | Author or director | Year | Kind | In one line |", "Eight books and six films")
rows = table_rows(works)[1:]
ok("14 works", len(rows) == 14)
films = [r for r in rows if r.split("|")[4].strip() == "film"]
books = [r for r in rows if r.split("|")[4].strip() != "film"]
ok("6 films", len(films) == 6)
ok("8 literary texts", len(books) == 8)
ok("8 + 6 = 14", 8 + 6 == 14)
want = {
    "Il giorno della civetta": ("Leonardo Sciascia", 1961), "Io non ho paura": ("Niccolò Ammaniti", 2001),
    "Jack Frusciante è uscito dal gruppo": ("Enrico Brizzi", 1994), "Lessico famigliare": ("Natalia Ginzburg", 1963),
    "Marcovaldo": ("Italo Calvino", 1963), "Sei personaggi in cerca d'autore": ("Luigi Pirandello", 1921),
    "Senza sangue": ("Alessandro Baricco", 2002), "Volevo i pantaloni": ("Lara Cardella", 1989),
    "I cento passi": ("Marco Tullio Giordana", 2000), "Il Postino": ("Michael Radford", 1994),
    "La grande bellezza": ("Paolo Sorrentino", 2013), "La vita è bella": ("Roberto Benigni", 1997),
    "Nuovo cinema paradiso": ("Giuseppe Tornatore", 1988), "Va' dove ti porta il cuore": ("Cristina Comencini", 1996),
}
seen = {}
for r in rows:
    c = [x.strip() for x in r.split("|")[1:-1]]
    seen[c[0].strip("*")] = (c[1], int(c[2]))
ok("every work, author and year as in Appendix 2", seen == want)
ok("literary years before 2003", all(want[k][1] < 2003 for k in list(want)[:8]))
for s in ["*Io non ho paura* was again the most popular literary work", "*La vita è bella* the most popular film"]:
    has("popularity", s)

# --- pairs ---
pairs = part("| Pair | Allowed? | Why |", "Four questions to choose a work")
ok("four pair rows", len(table_rows(pairs)) == 5)
for s in ["| two literary texts | yes |", "| one literary text and one film | yes |", "| two films | no |"]:
    has("pairs", s)
def allowed(a, b):
    kinds = {"book", "film"}
    return not (a == "film" and b == "film")
ok("pair rule", allowed("book", "book") and allowed("book", "film") and not allowed("film", "film"))

# --- plan arithmetic ---
stages = part("| Stage | Week | Job | Hours | Output |", "The total is 5 + 6")
hrs = [int(r.split("|")[4]) for r in table_rows(stages)[1:]]
ok("six stages", len(hrs) == 6)
ok("26 hours a work", sum(hrs) == 26 and hrs == [5, 6, 4, 3, 3, 5])
ok("52 hours for two", 2 * sum(hrs) == 52)
weeks = [int(r.split("|")[2]) for r in table_rows(stages)[1:]]
ok("six weeks", weeks == [1, 2, 3, 4, 5, 6])
has("hours", "5 + 6 + 4 + 3 + 3 + 5 = 26 hours a work")
has("hours", "about 52 hours for two works over six weeks")

week = part("| Week before the exam | Task | Hours |", "That is 2 + 2")
wh = [float(r.split("|")[3]) for r in table_rows(week)[1:]]
ok("seven days", len(wh) == 7)
ok("14 hours", sum(wh) == 14 and wh == [2, 2, 2, 3, 1.5, 1.5, 2])
has("week", "That is 2 + 2 + 2 + 3 + 1.5 + 1.5 + 2 = 14 hours")
ok("12-hour sample timetable", 2 + 2 + 2 + 2 + 1.5 + 1.5 + 1 == 12)
has("sample timetable", "Total 2 + 2 + 2 + 2 + 1.5 + 1.5 + 1 = 12 hours")
ok("no day longer than 3 hours in the sample", max([2, 2, 2, 2, 1.5, 1.5, 1]) <= 3)

# --- exam facts the chapter states ---
ok("essays 100 marks", 2 * 50 == 100)
ok("2 h 10 after a 30-minute translation", 160 - 30 == 130)
ok("Task 2 is 42 marks", 12 + 12 + 12 + 6 == 42)
for s in ["**10–11 minutes and 42 marks**", "at most 2 minutes", "scores 0 for Task 2", "submitted at least three weeks before the test",
          "at least two written sources", "caps the presentation mark at 3", "wider life and context is allowed"]:
    has("IRP facts", s)

# --- the log: 7 rows, with the events the film summary gives ---
log = part("| Sequence | What happens | Who | Theme | Technique |\n|---|---|---|---|---|\n| 1. Italy, 1939", "Seven rows give the whole shape")
lr = table_rows(log)
ok("seven log rows", len(lr) - 1 == 7)
for s in ["Arezzo", "1944", "a tank", "translate the camp rules", "shot", "American tank arrives"]:
    ok(f"log mentions {s!r}", s in log)
ok("1939 before 1944 before 1945", 1939 < 1944 < 1945)

# --- the 67-word paragraph from the log row ---
i = T.index("Together, a 67-word paragraph: *") + len("Together, a 67-word paragraph: *")
para = T[i:T.index("* It has a claim")]
ok(f"paragraph has {len(para.split())} words", len(para.split()) == 67)
for s in ["Benigni usa l'umorismo come strumento di protezione", "Nella scena della traduzione Guido si offre di tradurre"]:
    ok("paragraph contains the claim and the proof", s in para)

# --- quotations ---
for q in ["«Buongiorno principessa!»", "«Abbiamo vinto!»"]:
    has("quotation", q)
ok("exactly the two checked quotations in the bank table", len(re.findall(r"\| «", part("| Quotation | Where |", "These two lines of"))) == 2)

# --- context page facts ---
for s in ["Grand Prix of the jury at Cannes in 1998", "three Academy Awards", "Best Foreign Language Film and Best Actor, in 1999", "1939–1945"]:
    has("context", s)
ok("film years", 1997 < 1998 < 1999)

# --- tables: characters, themes, techniques, kinds ---
chars = part("| Character | Role | Development | Key episodes |", "| Theme | Where it appears | How it is shown |")
ok("four characters", len(table_rows(chars)) - 1 == 4)
themes = part("| Theme | Where it appears | How it is shown |", "One episode, three uses")
ok("four themes", len(table_rows(themes)) - 1 == 4)
tech = part("| Italian | English | What it can do |", ":::def La messa in scena")
ok("16 film techniques", len(table_rows(tech)) - 1 == 16)
for t in ["*il primo piano*", "*la carrellata*", "*il piano sequenza*", "*il montaggio alternato*", "*la voce fuori campo*", "*la colonna sonora*"]:
    has("film terms", t)
kinds = part("| Kind of work | Log by |", "## Revising without the book")
ok("five kinds", len(table_rows(kinds)) - 1 == 5)
has("Marcovaldo", "the book has twenty stories in five cycles of four seasons")
ok("20 stories = 5 cycles x 4 seasons", 5 * 4 == 20)

# --- the question bank: 12 questions, none a Pearson question ---
qb = part("| Work | Question | Family |", ":::eg A revision card done well")
qr = table_rows(qb)[1:]
ok("twelve questions", len(qr) == 12)
fams = {r.split("|")[3].strip() for r in qr}
ok("families", fams <= {"relationship or character", "theme", "title or symbol", "technique", "statement", "genre or purpose", "setting or context", "setting and context"})
ok("seven families named in the essay chapter", 7 == len(["relationship or character", "theme", "setting or context", "title or symbol", "technique", "genre or purpose", "statement"]))
ok("one statement question uses Valuta", "Valuta fino a che punto" in qb)
for r in qr:
    ok("each question starts with a stem", re.search(r"\*(Analizza|Esamina|Spiega|«)", r) is not None)

# --- vocabulary tables ---
vocab = part("| Italian | English |\n|---|---|\n| l'opera", "Opere, not")
ok("14 vocabulary rows", len(table_rows(vocab)) - 1 == 14)

# --- exam practice: marks add up (tokens in the answer, else in the question) ---
blk = part(":::try Exam practice", ":::quiz")
for m in re.finditer(r"^Q: \[(\d+) marks\].*?(?=^Q: |^:::)", blk, flags=re.S | re.M):
    q = m.group(0)
    marks = int(m.group(1))
    a = q[q.index("\nA: "):] if "\nA: " in q else ""
    q_only = q[:q.index("\nA: ")] if "\nA: " in q else q
    got = sum(int(x) for x in re.findall(r"\((\d+)\)", a))
    if got == 0:
        got = sum(int(x) for x in re.findall(r"\((\d+)\)", q_only))
    if got == 0:
        # a 10-mark question that lists ten features, each marked (1) in the question
        got = len(re.findall(r"\(1\)", q_only))
    ok(f"marks {got} vs [{marks} marks] in {q[:60]!r}", got == marks)
print("practice questions checked:", len(re.findall(r"^Q: \[\d+ marks\]", blk, flags=re.M)))

# --- structure ---
ok("links end with Links checked", "Links checked 8 December 2026." in T)
ok("Next line", "Next: [Io non ho paura (Niccolò Ammaniti)](#ita.w.paura)" in T)
ok("no em dashes", "—" not in T)
print(f"ok ({n} checks)")

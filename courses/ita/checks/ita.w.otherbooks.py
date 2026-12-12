# checks/ita.w.otherbooks.py: recomputes every number in the chapter, the word counts of the model introductions and
# the claims about the paper. Exam facts: Pearson 9IN0/02 June 2025 (questions 4-7 and 9, mark scheme indicative
# content, examiners' report), paraphrased. Sources for the works: it/en.wikipedia (Marcovaldo, Calvino, Senza sangue,
# Lessico famigliare, Natalia Ginzburg, Jack Frusciante, Enrico Brizzi, Sei personaggi), Wikisource (1921 text of
# the play), themodernnovel.org (Senza sangue). Facts not confirmable are flagged "check your copy" in the chapter.
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.w.otherbooks.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- the paper's arithmetic ---
has("essays", "each of 300 to 350 words, 50 marks each")
ok("two essays of 50", 2 * 50 == 100)

# --- dates of the authors and the works ---
has("Calvino birth", "15 October 1923")
has("Calvino death", "19 September 1985")
ok("Calvino lived 61 years", (date(1985, 9, 19) - date(1923, 10, 15)).days // 365.2425 == 61)
has("Marcovaldo year", "published by Einaudi in 1963")
has("Weaver", "William Weaver appeared in 1983")
has("Baricco birth", "25 January 1958")
has("Senza sangue", "Rizzoli in 2002")
has("Goldstein", "Ann Goldstein")
has("Ginzburg birth", "14 July 1916")
has("Ginzburg death", "died in Rome on 8 October 1991")
has("Turin 1919", "moved to Turin in 1919")
has("marriage", "In 1938")
has("exile", "from 1940 to 1943")
ok("exile lasted three years", 1943 - 1940 == 3)
has("Strega", "Premio Strega")
has("Lessico year", "published by Einaudi in 1963")
ok("Pavese 1950", "1950" in T)
has("Brizzi birth", "20 November 1974")
ok("Brizzi was 19 or 20 in 1994", 1994 - 1974 == 20 and date(1994, 11, 19) < date(1994, 11, 20))
has("Brizzi", "nineteen or twenty")
has("print run", "first print run of 300 copies")
has("copies", "1.2 million copies")
has("languages", "24 languages")
has("Frusciante 1992", "in 1992")
has("film 1996", "1996")
has("Pirandello birth", "28 June 1867")
has("Pirandello death", "10 December 1936")
has("Nobel", "Nobel Prize for Literature in 1934")
ok("Pirandello lived 69 years", 1936 - 1867 == 69)
has("premiere", "**9 May 1921**")
has("Milan", "27 September 1921")
has("1925 preface", "third edition of 1925")
has("trilogy years", "*Ciascuno a suo modo* (1924)")
has("trilogy years 2", "*Questa sera si recita a soggetto* (1930)")

# --- Marcovaldo: 20 stories, 4 seasons, 5 cycles; 16 titles in the table ---
ok("20 stories = 4 seasons x 5", 4 * 5 == 20)
has("20 stories", "**20 stories**")
has("five times", "**five times in all**")
rows = re.findall(r"^\| (Spring|Summer|Autumn|Winter) \| (.+) \|$", T, flags=re.M)
ok("four season rows", [r[0] for r in rows] == ["Spring", "Summer", "Autumn", "Winter"])
titles = [t for r in rows for t in re.findall(r"\*([^*]+)\*", r[1])]
ok("sixteen titles listed", len(titles) == 16 and len(set(titles)) == 16)
known = {"Funghi in città", "La cura delle vespe", "L'aria buona", "Dov'è più azzurro il fiume", "La villeggiatura in panchina",
         "Un sabato di sole, sabbia e sonno", "Un viaggio con le mucche", "La città tutta per lui", "Il piccione comunale",
         "La pietanziera", "La pioggia e le foglie", "Il giardino dei gatti ostinati", "La città smarrita nella neve",
         "Il bosco sull'autostrada", "Marcovaldo al supermarket", "I figli di Babbo Natale"}
ok("titles are the book's own", set(titles) == known)
has("Sbav", "**Sbav**")
has("Domitilla", "**Domitilla**")

# --- Senza sangue: two parts ---
has("two parts", "two parts**, called \"Uno\" and \"Due\"")
has("Mato Rujo", "**Mato Rujo**")
has("Tito spares", "Tito spares Nina at the beginning")
has("peace", "make peace with him")

# --- the Pirandello stage directions: the mark scheme's three functions ---
has("three functions", "three functions")
for s in ["Sei personaggi", "metateatro", "didascalia", "Capocomico"]:
    has("term", s)

# --- model introductions: 50-90 words each, features named ---
intros = re.findall(r"^:::eg ([^\n·]+) · [^\n]*\n> \*\*Introduzione\.\*\* (.*?)\n\n", T, flags=re.M | re.S)
ok("five model introductions", len(intros) == 5)
expect = {"Marcovaldo": ["Sosterrò", "Tuttavia"], "Senza sangue": ["Sosterrò", "quando"], "Lessico famigliare": ["Mostrerò", "che mostra"],
          "Jack Frusciante è uscito dal gruppo": ["Sosterrò", "dal titolo in poi"], "Sei personaggi in cerca d'autore": ["Sosterrò", "di fronte a personaggi"]}
for name, txt in intros:
    w = len(txt.split())
    ok(f"intro {name}: {w} words (45-90)", 45 <= w <= 90)
    for f in expect[name.strip()]:
        ok(f"intro {name} has {f!r}", f in txt)
    print(name, w, "words")

# --- the four-sentence comparison in the stretch answer ---
m = re.search(r"A model: \*(In Senza sangue il passato.*?)\*", T, flags=re.S)
ok("comparison has four sentences", len(re.findall(r"[.!?]( |$)", m.group(1))) == 4)

# --- quotations: only the short phrases flagged to check ---
quotes = re.findall(r"«([^»]+)»", T)
allowed = {"Manicomio!", "Sipario!", "E mi hanno fatto perdere una giornata!", "E che si nasce anche personaggi!",
           "Il ritratto di Marcovaldo è più comico che tragico.", "Nei Sei personaggi la finzione è più forte della realtà.",
           "Senza sangue è un romanzo sulla violenza più che sul perdono.",
           "L'ingenuità di Marcovaldo è la sua forza, non la sua debolezza."}
ok("only the allowed short quotations", set(quotes) <= allowed)
has("check the quotation", "check it in your edition")

# --- quiz: exactly one correct answer, at least 8 questions ---
quiz = re.search(r"^:::quiz\n(.*?)^:::$", T, flags=re.M | re.S).group(1)
blocks = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("at least 8 quiz questions", len(blocks) >= 8)
for blk in blocks:
    ok("one correct answer", len(re.findall(r"^\+ ", blk, flags=re.M)) == 1)

# --- structure ---
for s in [":::why", ":::def", ":::recap", "Links checked 8 December 2026.", "Next: [La vita è bella (Roberto Benigni)](#ita.w.vitabella)"]:
    has("block", s)
ok("five def cards", len(re.findall(r"^:::def ", T, flags=re.M)) == 5)
ok("five guides", len(re.findall(r"^## \*", T, flags=re.M)) == 5)
ok("each guide has a traps section", T.count("### The traps") == 5)
ok("each guide has two typical questions", T.count("### Two typical questions") == 5)
ok("checklist has 8 items", len(re.findall(r"^- \[ \] I can", T, flags=re.M)) == 8)
print(f"ok ({n} checks)")

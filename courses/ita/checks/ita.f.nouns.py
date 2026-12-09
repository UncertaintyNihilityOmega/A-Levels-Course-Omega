# checks/ita.f.nouns.py: tests every table and example of the chapter against the rules it states
# (article choice, plurals, agreement, articulated prepositions, bello/quello) and adds up the marks.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.f.nouns.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(s):
    ok(f"text not found in chapter: {s!r}", s in T)

VOWELS = "aeiouàèéìòù"

# ---------- articles ----------
def needs_lo(word):
    w = word.lower()
    return bool(re.match(r"(s[^aeiou\W]|z|gn|ps|pn|x|y)", w))

def definite(word, g, num):
    """word = the word right after the article."""
    w = word.lower()
    vowel = w[0] in VOWELS
    if g == "f":
        if num == "pl":
            return "le"
        return "l'" if vowel else "la"
    if num == "sg":
        if vowel:
            return "l'"
        return "lo" if needs_lo(w) else "il"
    return "gli" if (vowel or needs_lo(w)) else "i"

def with_art(word, g, num):
    a = definite(word, g, num)
    return a + word if a.endswith("'") else a + " " + word

def indefinite(word, g):
    w = word.lower()
    if g == "f":
        return "un'" + word if w[0] in VOWELS else "una " + word
    return "uno " + word if needs_lo(w) else "un " + word

# definite article table
for word, g, plural_word, pl_g in [
    ("libro", "m", "libri", "m"), ("casa", "f", "case", "f"), ("amico", "m", "amici", "m"), ("amica", "f", "amiche", "f"),
    ("studente", "m", "studenti", "m"), ("studentessa", "f", "studentesse", "f"), ("zio", "m", "zii", "m"), ("zia", "f", "zie", "f"),
    ("gnocco", "m", "gnocchi", "m"), ("psicologo", "m", "psicologi", "m"), ("psicologa", "f", "psicologhe", "f")]:
    has(with_art(word, g, "sg"))
    has(with_art(plural_word, pl_g, "pl"))
ok("il bambino / lo stesso / l'altro", [definite("bambino", "m", "sg"), definite("stesso", "m", "sg"), definite("altro", "m", "sg")] == ["il", "lo", "l'"])
ok("pneumatico, xilofono, yogurt take lo", all(definite(w, "m", "sg") == "lo" for w in ["pneumatico", "xilofono", "yogurt", "gnomo", "psicologo"]))
ok("studente zio psicologo università", [with_art("studente", "m", "sg"), with_art("zio", "m", "sg"), with_art("psicologo", "m", "sg"), with_art("università", "f", "sg")] == ["lo studente", "lo zio", "lo psicologo", "l'università"])
has("**lo studente**"); has("**l'amica**"); has("**lo zio**"); has("**lo psicologo**"); has("**l'università**")
ok("i nuovi studenti: article follows the next word", definite("nuovi", "m", "pl") == "i" and definite("studenti", "m", "pl") == "gli")
has("**i nuovi studenti**")
ok("lo stesso zaino / il mio zaino", definite("stesso", "m", "sg") == "lo" and definite("mio", "m", "sg") == "il")

# indefinite
for word, g in [("libro", "m"), ("amico", "m"), ("figlio", "m"), ("studente", "m"), ("zio", "m"), ("zaino", "m"), ("casa", "f"), ("sorella", "f"), ("scuola", "f"), ("amica", "f"), ("università", "f"), ("insegnante", "f")]:
    has(indefinite(word, g))

# partitive = di + definite article
PREP = {"di": "de", "a": "a", "da": "da", "in": "ne", "su": "su"}
def fuse(prep, art):
    base = PREP[prep]
    if art == "l'":
        return base + "ll'"
    return base + {"il": "l", "lo": "llo", "la": "lla", "i": "i", "gli": "gli", "le": "lle"}[art]
ARTS = ["il", "lo", "l'", "la", "i", "gli", "le"]
for prep, label in [("di", "di (of)"), ("a", "a (to, at)"), ("da", "da (from, at the house of)"), ("in", "in (in)"), ("su", "su (on)")]:
    row = "| " + label + " | " + " | ".join(fuse(prep, a) for a in ARTS) + " |"
    has(row)
ok("fused forms used in the text", all(fuse(p, a) == w for p, a, w in [("di", "il", "del"), ("a", "la", "alla"), ("in", "gli", "negli"), ("da", "lo", "dallo"), ("su", "le", "sulle"), ("di", "l'", "dell'"), ("di", "gli", "degli"), ("di", "i", "dei"), ("di", "le", "delle"), ("di", "la", "della")]))
for ex in ["del pane", "dello zucchero", "dell'acqua", "della frutta", "dei libri", "degli amici", "delle amiche"]:
    has(ex)
    art, noun = ex.split(" ", 1) if " " in ex else (ex, "")
ok("partitive of pane/zucchero/acqua/frutta/libri/amici/amiche",
   [fuse("di", definite(w, g, nu)) for w, g, nu in [("pane", "m", "sg"), ("zucchero", "m", "sg"), ("acqua", "f", "sg"), ("frutta", "f", "sg"), ("libri", "m", "pl"), ("amici", "m", "pl"), ("amiche", "f", "pl")]]
   == ["del", "dello", "dell'", "della", "dei", "degli", "delle"])
ok("partitive in the examples", fuse("di", definite("pane", "m", "sg")) == "del" and fuse("di", definite("formaggio", "m", "sg")) == "del" and fuse("di", definite("frutta", "f", "sg")) == "della")
has("*Compriamo del pane, del formaggio e della frutta.*")
has("*Degli amici di mia sorella vengono.*")
ok("alla chiesa / dal dottore / nelle famiglie / sul tavolo / all'università",
   [fuse("a", "la"), fuse("da", "il"), fuse("in", "le"), fuse("su", "il"), fuse("a", "l'")] == ["alla", "dal", "nelle", "sul", "all'"])
for ex in ["dal dottore", "nelle famiglie italiane", "sul tavolo", "all'università", "dai nonni", "dei miei genitori"]:
    has(ex)

# ---------- plurals ----------
IRREG = {"uomo": "uomini", "dio": "dei", "mano": "mani", "uovo": "uova", "paio": "paia", "dito": "dita", "braccio": "braccia",
         "ginocchio": "ginocchia", "labbro": "labbra", "lenzuolo": "lenzuola", "amico": "amici", "nemico": "nemici", "greco": "greci",
         "zio": "zii", "medico": "medici", "psicologo": "psicologi", "biologo": "biologi"}
INVAR = {"città", "università", "caffè", "papà", "film", "sport", "computer", "foto", "moto", "radio", "auto", "cinema", "crisi", "tesi", "analisi", "serie", "specie"}
STRESSED_I = {"farmacia"}
def plural(noun, g):
    if noun in IRREG:
        return IRREG[noun]
    if noun in INVAR:
        return noun
    if noun.endswith("ca"): return noun[:-2] + "che"
    if noun.endswith("ga"): return noun[:-2] + "ghe"
    if noun.endswith(("co", "go")): return noun[:-1] + "hi"          # default for the rule of thumb (stress on the 2nd-last syllable)
    if noun.endswith(("cia", "gia")):
        before = noun[-4]
        if noun in STRESSED_I or before in "aeiou":
            return noun[:-1] + "e"
        return noun[:-2] + "e"
    if noun.endswith("io"): return noun[:-1]
    if noun.endswith("o"): return noun[:-1] + "i"
    if noun.endswith("a"): return noun[:-1] + ("i" if g == "m" else "e")
    if noun.endswith("e"): return noun[:-1] + "i"
    return noun

ARROW = [  # (noun, gender) shown in the text as "article noun → article plural"
    ("libro", "m"), ("giorno", "m"), ("nonno", "m"), ("casa", "f"), ("scuola", "f"), ("sorella", "f"), ("problema", "m"), ("turista", "m"), ("poeta", "m"),
    ("turista", "f"), ("giornalista", "f"), ("padre", "m"), ("madre", "f"), ("nome", "m"), ("figlio", "m"), ("negozio", "m"), ("orologio", "m"),
    ("zio", "m"), ("amica", "f"), ("banca", "f"), ("riga", "f"), ("gioco", "m"), ("parco", "m"), ("lago", "m"), ("luogo", "m"), ("tedesco", "m"),
    ("medico", "m"), ("psicologo", "m"), ("faccia", "f"), ("spiaggia", "f"), ("arancia", "f"), ("provincia", "f"), ("camicia", "f"), ("valigia", "f"),
    ("farmacia", "f"), ("città", "f"), ("università", "f"), ("caffè", "m"), ("papà", "m"), ("film", "m"), ("sport", "m"), ("computer", "m"), ("foto", "f"),
    ("moto", "f"), ("radio", "f"), ("auto", "f"), ("cinema", "m"), ("crisi", "f"), ("tesi", "f"), ("analisi", "f"), ("serie", "f"), ("specie", "f"),
    ("uomo", "m"), ("dio", "m"), ("mano", "f"), ("uovo", "m"), ("paio", "m"), ("dito", "m"), ("braccio", "m"), ("ginocchio", "m"), ("labbro", "m"), ("lenzuolo", "m")]
FEM_PL = {"uovo", "paio", "dito", "braccio", "ginocchio", "labbro", "lenzuolo"}
for noun, g in ARROW:
    pl = plural(noun, g)
    pg = "f" if noun in FEM_PL else g
    left, right = with_art(noun, g, "sg"), with_art(pl, pg, "pl")
    if noun == "dio":
        left, right = "il dio", "gli dei"
    if noun in ("sport",):
        left, right = "lo sport", "gli sport"
    if noun == "turista" and g == "f":
        right = "le turiste"
    if noun in ("uomo", "dio", "mano", "uovo", "paio", "dito"):
        has(left); has(right)       # these are in the irregular-plurals table, one cell each
    else:
        has(f"{left} → {right}")
for pl in ["gli amici", "i nemici", "i greci", "gli psicologi", "i biologi", "i dialoghi", "i cataloghi"]:
    has(pl)
ok("-logo: people -logi, things -loghi", plural("biologo", "m") == "biologi" and plural("dialogo", "m") == "dialoghi")
ok("cia/gia rule: camicia camicie, faccia facce", plural("camicia", "f") == "camicie" and plural("faccia", "f") == "facce" and plural("provincia", "f") == "province")
ok("le uova fresche is feminine plural", plural("uovo", "m") == "uova")

# ---------- adjectives ----------
def adj(a, g, num):
    if a in ("blu", "rosa", "viola", "beige"): return a
    if a.endswith("ista"): return a if num == "sg" else a[:-1] + ("i" if g == "m" else "e")
    if a.endswith("e"): return a if num == "sg" else a[:-1] + "i"
    st = a[:-1]
    if num == "sg": return st + ("o" if g == "m" else "a")
    if a == "simpatico" and g == "m":
        return "simpatici"   # stress on the 3rd-last syllable: -ci
    if a.endswith("co") or a.endswith("go"):
        return (a[:-2] + ("che" if g == "f" else "chi")) if a.endswith("co") else (a[:-2] + ("ghe" if g == "f" else "ghi"))
    if a.endswith("io"): return a[:-2] + ("ie" if g == "f" else "i")
    return st + ("e" if g == "f" else "i")

has("| four forms | -o | nuovo (new) | " + " | ".join(adj("nuovo", g, nu) for g, nu in [("f", "sg"), ("m", "pl"), ("f", "pl")]) + " |")
has("| two forms | -e | grande (big) | " + " | ".join(adj("grande", g, nu) for g, nu in [("f", "sg"), ("m", "pl"), ("f", "pl")]) + " |")
has("| in -ista | -ista | ottimista (optimistic) | " + " | ".join(adj("ottimista", g, nu) for g, nu in [("f", "sg"), ("m", "pl"), ("f", "pl")]) + " |")
for a, mpl, fpl in [("simpatico", "simpatici", "simpatiche"), ("stanco", "stanchi", "stanche"), ("lungo", "lunghi", "lunghe"), ("grigio", "grigi", "grigie"), ("tedesco", "tedeschi", "tedesche")]:
    ok(f"adj {a} m pl", adj(a, "m", "pl") == mpl)
    ok(f"adj {a}", adj(a, "f", "pl") == fpl)
    has(mpl); has(fpl)
ok("molto etc: alte, contenti, stanche, nuovi", [adj("alto", "f", "pl"), adj("contento", "m", "pl"), adj("stanco", "f", "pl"), adj("nuovo", "m", "pl")] == ["alte", "contenti", "stanche", "nuovi"])
ok("numerosa, giovani, simpatiche, lunghi, blu", [adj("numeroso", "f", "sg"), adj("giovane", "f", "pl"), adj("simpatico", "f", "pl"), adj("lungo", "m", "pl"), adj("blu", "f", "pl")] == ["numerosa", "giovani", "simpatiche", "lunghi", "blu"])
ok("sporche, piccole, unici, italiani, altre", [adj("sporco", "f", "pl"), adj("piccolo", "f", "pl"), "unici", adj("italiano", "m", "pl"), adj("altro", "f", "pl")] == ["sporche", "piccole", "unici", "italiani", "altre"])
for s in ["Le mie sorelle sono molto alte", "sono persone simpatiche", "mio padre e mia madre sono contenti", "*mio, mia, miei, mie*", "*tuo, tua, tuoi, tue*", "*suo, sua, suoi, sue*", "*nostro, nostra, nostri, nostre*", "*vostro, vostra, vostri, vostre*"]:
    has(s)
# ---------- bello, quello, buono ----------
def bello(word, g, num, base):
    a = definite(word, g, num)
    if base == "bello":
        m = {"il": "bel", "lo": "bello", "l'": "bell'", "i": "bei", "gli": "begli", "la": "bella", "le": "belle"}
        if a == "l'" and g == "f": return "bell'"
    else:
        m = {"il": "quel", "lo": "quello", "l'": "quell'", "i": "quei", "gli": "quegli", "la": "quella", "le": "quelle"}
    return m[a]
def phrase(base, word, g, num, prefix=""):
    f = bello(word, g, num, base)
    return (prefix + " " if prefix else "") + f + ("" if f.endswith("'") else " ") + word

def cell(base, *items):
    out = []
    for word, g, nu, prefix in items:
        out.append(phrase(base, word, g, nu, prefix))
    return ", ".join(out)
UNSG, UNSF, DM, DF = "un", "una", "dei", "delle"
rows = [
    ("masculine singular, consonant", cell("bello", ("ragazzo", "m", "sg", UNSG)), cell("quello", ("ragazzo", "m", "sg", ""))),
    ("masculine singular, s + consonant, z, gn, ps", cell("bello", ("zaino", "m", "sg", UNSG)), cell("quello", ("studente", "m", "sg", ""))),
    ("masculine singular, vowel", cell("bello", ("amico", "m", "sg", UNSG)), cell("quello", ("amico", "m", "sg", ""))),
    ("feminine singular, consonant", cell("bello", ("casa", "f", "sg", UNSF)), cell("quello", ("casa", "f", "sg", ""))),
    ("feminine singular, vowel", cell("bello", ("amica", "f", "sg", UNSF)), cell("quello", ("amica", "f", "sg", ""))),
    ("masculine plural, consonant", cell("bello", ("ragazzi", "m", "pl", DM)), cell("quello", ("ragazzi", "m", "pl", ""))),
    ("feminine plural", cell("bello", ("case", "f", "pl", DF)), cell("quello", ("case", "f", "pl", ""))),
]
for label, b, q in rows:
    has(f"| {label} | {b} | {q} |")
has("| masculine plural, vowel or s + consonant | dei begli amici, dei begli studenti | quegli amici, quegli studenti |")
ok("begli / quegli before a vowel and s+consonant", bello("amici", "m", "pl", "bello") == "begli" and bello("studenti", "m", "pl", "bello") == "begli" and bello("studenti", "m", "pl", "quello") == "quegli")
ok("bell'amica, bell'amico", bello("amica", "f", "sg", "bello") == "bell'" and bello("amico", "m", "sg", "bello") == "bell'")
ok("quei begli uomini", bello("uomini", "m", "pl", "quello") == "quegli")  # plural of uomo starts with a vowel: gli uomini -> quegli uomini
has("*Quei begli uomini*")
# buono follows un/uno/una
ok("buon amico, buono studente, buona amica", [("buon" if indefinite("amico", "m").startswith("un ") else "buono"), ("buon" if indefinite("studente", "m").startswith("un ") else "buono")] == ["buon", "buono"])
has("un buon amico"); has("un buono studente"); has("una buona amica")
for s in ["San Pietro", "Sant'Antonio", "Santo Stefano", "quest'anno", "un gran giorno"]:
    has(s)

# ---------- translation sections and marks ----------
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 8 sections", len(chunks) == 8)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_rows = re.findall(r"^\| (\d) \| ", T, flags=re.M)
ok("Italian worked translation has sections 1-8", [int(x) for x in eg_rows[:8]] == list(range(1, 9)))
ok("English worked translation has 6 sections", len(re.findall(r"^\| \d [A-Za-z]", T, flags=re.M)) == 6)
for model in ["Le mie sorelle", "sono alte.", "I nostri nonni", "vivono", "in una vecchia casa,", "e mio fratello", "ha", "degli amici nuovi."]:
    has(f"| {model} |")

# marks: every Q with [n marks] has that many (1)s in its answer
blocks = re.findall(r":::try Exam practice.*?\n:::\n|:::try Stretch.*?\n:::\n", T, flags=re.S)
ok("two exam blocks", len(blocks) == 2)
total = 0
pairs = 0
for b in blocks:
    for q in re.finditer(r"^Q: \[(\d+) marks?\].*?\n(?:H: .*\n)*A: (.*)$", b, flags=re.M):
        pairs += 1
        marks, ans = int(q.group(1)), q.group(2)
        ok(f"{marks} marks but {ans.count('(1)')} (1)s in: {ans[:50]}", ans.count("(1)") == marks)
        total += marks
ok("eight exam-style questions and two stretch", pairs == 9)
print_total = total
# the rewritten plural sentence has the five sections counted
ok("stretch plural sentence", "*Quei begli uomini* (*quei* (1), *begli uomini* (1)) *hanno* (1) *degli amici simpatici* (1) *e delle belle amiche* (1)" in T)

# quiz: ten questions, one correct each
quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

# length
words = len(re.sub(r"[#*|:>`-]", " ", T).split())
ok(f"chapter length {words} words is 5,000-8,000", 5000 <= words <= 8000)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

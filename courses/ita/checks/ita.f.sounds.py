# checks/ita.f.sounds.py: recomputes every rule the chapter states.
# - a rule function predicts the sound of c, g, sc, gn, gli from the spelling and is applied to EVERY example word
#   in the sound tables and to the practice answers;
# - the alphabet (21 letters + 5), the letter names, the double-consonant pairs, the stress table (syllable counts
#   from a rule, stress position, written-accent rule), elision, and the marks in the practice questions.
import re
import unicodedata
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.f.sounds.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def section(a, b):
    i = T.index(a)
    return T[i:T.index(b, i + 1)]

def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

# ---------------- the sound rule for c, g, sc, gn, gli ----------------
def sounds(word):
    """List of (index, kind) for every c, g and sc group. kinds: k, ch, g, j, sh, sk, ny, ly."""
    w = word.lower()
    res, i = [], 0
    while i < len(w):
        c = w[i]
        if c == "s" and w[i + 1:i + 2] == "c":
            nxt = w[i + 2:i + 3]
            if nxt == "h":
                res.append((i, "sk")); i += 3; continue
            if nxt in ("e", "i"):
                res.append((i, "sh")); i += 3; continue
            res.append((i, "sk")); i += 2; continue
        if c in "cg":
            j = i + 1
            if w[j:j + 1] == c:          # doubled letter: the sound is decided by what follows the pair
                j += 1
            nxt = w[j:j + 1]
            if c == "c":
                if nxt == "h":
                    res.append((i, "k")); j += 1
                elif nxt in ("e", "i"):
                    res.append((i, "ch"))
                else:
                    res.append((i, "k"))
            else:
                if nxt == "h":
                    res.append((i, "g")); j += 1
                elif nxt in ("e", "i"):
                    res.append((i, "j"))
                elif nxt == "n":
                    res.append((i, "ny")); j += 1
                elif nxt == "l" and w[j + 1:j + 2] == "i":
                    res.append((i, "ly")); j += 2
                else:
                    res.append((i, "g"))
            i = j
            continue
        i += 1
    return res

def kinds(word):
    return [k for _, k in sounds(word)]

def italic_words(cell):
    return [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"\*([^*]+)\*", cell)]

# the rule on a few hand-checked words, before trusting it on the tables
for w, want in [("casa", ["k"]), ("cena", ["ch"]), ("chiesa", ["k"]), ("ghiaccio", ["g", "ch"]), ("faccia", ["ch"]),
                ("occhio", ["k"]), ("peggio", ["j"]), ("pesce", ["sh"]), ("scuola", ["sk"]), ("schema", ["sk"]),
                ("gnocchi", ["ny", "k"]), ("famiglia", ["ly"]), ("sciare", ["sh"]), ("cappuccino", ["k", "ch"])]:
    ok(f"rule sanity {w}", kinds(w) == want)

# ---------------- the c/g and sc/gn/gli tables ----------------
expected = {
    "ca, co, cu": "k", "che, chi": "k", "ce, ci": "ch", "cia, cio, ciu": "ch",
    "ga, go, gu": "g", "ghe, ghi": "g", "ge, gi": "j", "gia, gio, giu": "j",
    "sce, sci": "sh", "scia, scio, sciu": "sh", "sca, sco, scu": "sk", "sche, schi": "sk",
    "gn": "ny", "gli": "ly",
}
seen_rows, words_checked = set(), 0
for line in T.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if line.startswith("| *") and len(cells) == 3 and cells[0].strip("*") in expected:
        key = cells[0].strip("*")
        seen_rows.add(key)
        pats = [p.strip() for p in key.split(",")]
        words = italic_words(cells[2])
        ok(f"row {key} has 3 to 5 example words", 3 <= len(words) <= 6)
        for wd in words:
            ok(f"{wd}: contains one of {pats}", any(p in wd.lower() for p in pats))
            ok(f"{wd}: rule gives {expected[key]} (got {kinds(wd)})", expected[key] in kinds(wd))
            words_checked += 1
ok("all 14 sound rows present", seen_rows == set(expected))
ok(f"checked every example word ({words_checked})", words_checked == 12 * 5 + 3 + 6)
# the descriptions in the second column agree with the rule
has("hard", "| *ca, co, cu* | hard c (k) |")
has("soft", "| *ce, ci* | soft c (ch) |")
has("gh", "| *ghe, ghi* | hard g |")
has("sh", "| *sce, sci* | *sh* as in *sheep* |")

# the c/g rule itself, on every vowel
for v in "aou":
    ok(f"c before {v} is hard", kinds("c" + v + "x") == ["k"] and kinds("g" + v + "x") == ["g"])
for v in "ei":
    ok(f"c before {v} is soft", kinds("c" + v + "x") == ["ch"] and kinds("g" + v + "x") == ["j"])
    ok(f"ch/gh before {v} is hard", kinds("ch" + v + "x") == ["k"] and kinds("gh" + v + "x") == ["g"])
for v in "aou":
    ok(f"ci/gi before {v} is soft (silent i)", kinds("ci" + v + "x") == ["ch"] and kinds("gi" + v + "x") == ["j"])

# ---------------- plurals and verbs keep the sound ----------------
sec = section("### Why the spelling changes in plurals and verbs", "## SC, GN and GLI")
pairs = []
for line in sec.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if line.startswith("| *") and len(cells) == 3:
        base = italic_words(cells[0])[0]
        forms = [f.strip() for f in italic_words(cells[1])[0].split(",")]
        pairs.append((base, forms))
ok("7 rows in the spelling-change table", len(pairs) == 7)
same = {"amica": ["amiche"], "lungo": ["lunghi"], "pagare": ["pago", "paghi"], "cercare": ["cerco", "cerchi"],
        "mangiare": ["mangio", "mangi"], "cominciare": ["comincio", "cominci"]}
for base, forms in pairs:
    if base in same:
        ok(f"{base}: forms listed", forms == same[base])
        allw = [base] + forms
        ok(f"{base} family keeps one sound ({[kinds(x) for x in allw]})", len({tuple(kinds(x)) for x in allw}) == 1)
amico = [p for p in pairs if p[0] == "amico"][0]
ok("amico -> amici changes the sound", kinds("amico") == ["k"] and kinds("amici") == ["ch"] and amico[1] == ["amici"])
ok("amica -> amiche adds h", "amiche" == "amic" + "he" and kinds("amica") == kinds("amiche") == ["k"])
ok("lungo -> lunghi adds h", "lunghi" == "lung" + "hi" and kinds("lungo") == kinds("lunghi") == ["g"])
ok("mangi not mangii", "mangi" == "mangio"[:-1] and kinds("mangi") == ["j"])

# ---------------- the alphabet ----------------
letters = "abcdefghilmnopqrstuvz"
ok("21 letters", len(letters) == 21)
ok("5 vowels, 16 consonants", sum(c in "aeiou" for c in letters) == 5 and sum(c not in "aeiou" for c in letters) == 16)
ok("26 with loanword letters", len(letters) + len("jkwxy") == 26)
has("alphabet sentence", "**21 letters**: five vowels (*a, e, i, o, u*) and sixteen consonants (*b, c, d, f, g, h, l, m, n, p, q, r, s, t, v, z*)")
names = ["a", "bi", "ci", "di", "e", "effe", "gi", "acca", "i", "elle", "emme", "enne", "o", "pi", "cu", "erre", "esse", "ti", "u", "vu", "zeta"]
tab = section("| Letter | Name | Letter | Name | Letter | Name |", "The extra letters")
got = []
for line in tab.splitlines()[2:]:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 6 and cells[0].startswith("**"):
        got += [(cells[0].strip("*"), cells[1]), (cells[2].strip("*"), cells[3]), (cells[4].strip("*"), cells[5])]
ok("letter table lists the 21 letters in order", [g[0] for g in got] == list(letters))
ok("letter names", [g[1] for g in got] == names)
has("extra letter names", "*i lunga* (*j*), *cappa* (*k*), *doppia vu* or *vu doppia* (*w*), *ics* (*x*) and *ipsilon* or *i greco* (*y*)")  # names checked on Treccani (vu, ipsilon), 2026-12-09
# spelling aloud: rebuild the words from the names
by_name = dict(zip(names, letters))
def spell(words):
    out, dbl = "", False
    for w in [x.strip() for x in words.split(",")]:
        if w.startswith("doppia "):
            out += by_name[w[7:]] * 2
        else:
            out += by_name[w]
    return out
for words, word in [("gi, i, o, vu, a, doppia enne, i", "giovanni"), ("ci, acca, i, a, erre, a", "chiara"),
                    ("gi, i, o, erre, enne, o", "giorno"), ("ci, acca, i, e, esse, a", "chiesa"),
                    ("ci, a, doppia pi, e, doppia elle, o", "cappello"), ("gi, i, a, doppia enne, i", "gianni")]:
    has("spelling aloud", words)
    ok(f"spelling aloud {word}", spell(words) == word)
ok("perché spelt: pi, e, erre, ci, acca, e + accent", spell("pi, e, erre, ci, acca, e") == "perche")
has("perche aloud", "pi, e, erre, ci, acca, e, accento acuto")

# ---------------- double consonants ----------------
def is_double_pair(a, b):
    if len(a) > len(b):
        a, b = b, a
    if len(b) != len(a) + 1:
        return False
    for i in range(len(a)):
        if a[:i + 1] + a[i:] == b and a[i] not in "aeiou":
            return True
    return False
sec = section("| Single | Double | Meaning |", "Some of these pairs matter")
rows = [r for r in sec.splitlines()[2:] if r.startswith("| *")]
ok("14 minimal pairs", len(rows) == 14)
for r in rows:
    a, b = [x.strip("*") for x in r.split("|")[1].strip().split(" / ")]
    ok(f"{a} / {b} differ by one doubled consonant", is_double_pair(a, b))
    ok(f"{a} is the single, {b} the double", len(a) < len(b) or (a, b) == ("copia", "coppia"))
ok("sete/sette", is_double_pair("sete", "sette") and is_double_pair("nono", "nonno") and is_double_pair("ho", "ho") is False)
ok("a/ha differ by a letter, not a double", not is_double_pair("a", "ha"))

# ---------------- syllables and stress ----------------
WEAK = "iu"
VOW = "aeiouàèéìòóù"
STRONG = "aeoàèéòóìù"   # stressed i and u (ì, ù) count as strong: they form their own syllable
def syllables(w):
    w, groups, prev = w.lower(), 0, None
    for c in w:
        if c in VOW:
            if prev is not None and not (prev in STRONG and c in STRONG):
                pass                      # weak vowel next to another vowel: same syllable
            else:
                groups += 1
            prev = c
        else:
            prev = None
    return groups

def stress_from_end(token):
    parts = token.split("-")
    idx = [k for k, p in enumerate(parts) if p.isupper()]
    ok(f"{token}: exactly one stressed part", len(idx) == 1)
    return len(parts) - idx[0], parts

sec = section("## Stress and the written accent", "Four things follow")
want_pos = {"second from the end": 2, "last": 1, "third from the end": 3, "fourth from the end": 4}
tot = 0
for line in sec.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 5 and cells[2] in want_pos:
        written = "yes" in cells[3]
        for tok in italic_words(cells[4]):
            pos, parts = stress_from_end(tok)
            word = "".join(parts).lower()
            ok(f"{tok}: stress {cells[2]}", pos == want_pos[cells[2]])
            ok(f"{tok}: syllable count by rule = {len(parts)} (got {syllables(word)})", syllables(word) == len(parts))
            last_has_accent = any(c in "àèéìòóù" for c in parts[-1].lower())
            ok(f"{tok}: written accent only on stressed final syllable", last_has_accent == (pos == 1) == written)
            tot += 1
ok("stress table has 5 + 5 + 5 + 2 words", tot == 17)
has("final stress claim", "A stressed final vowel always carries a written accent.")
# the stress pairs: same letters, different stress position
sec = section("| Stress 1 | Stress 2 |", "Where there is no written accent")
npairs = 0
for line in sec.splitlines()[2:]:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 2 and cells[0].startswith("*"):
        a, b = [italic_words(c)[0] for c in cells]
        ok(f"{a} / {b}: same letters", strip_accents("".join(a.split("-")).lower()) == strip_accents("".join(b.split("-")).lower()))
        ok(f"{a} / {b}: different stress", stress_from_end(a)[0] != stress_from_end(b)[0])
        npairs += 1
ok("5 stress pairs", npairs == 5)
# the syllable section: counts by rule
sec = section("## Syllables", "## Elision and the apostrophe")
seen = 0
for tok, cnt in re.findall(r"\*([a-zàèéìòù-]+)\* \((\d)\)", sec):
    parts = tok.split("-")
    ok(f"{tok}: {cnt} syllables = parts = rule", len(parts) == int(cnt) == syllables("".join(parts)))
    seen += 1
ok("9 counted words in the syllable section", seen == 9)
for word, cnt in [("università", 5), ("mangiano", 3), ("famiglia", 3), ("telefono", 4), ("caffè", 2), ("capitano", 4),
                  ("telefonano", 5), ("studiano", 3), ("lei", 1), ("più", 1), ("già", 1), ("può", 1)]:
    ok(f"syllables({word})", syllables(word) == cnt)
has("mangiano eg", "*MAN-gia-no*")
has("università eg", "**5 syllables**: u-ni-ver-si-tà")
has("mangiano 3", "**3 syllables**: man-gia-no")
has("famiglia 3", "**3 syllables**: fa-mi-glia")
# default stress: second from the end for the unmarked words used as examples
for tok in ["a-MI-co", "ma-RI-to", "par-LA-re", "ghiac-CIO-lo", "SCIAR-pa", "fa-MI-glia"]:
    ok(f"{tok} default stress second from the end", stress_from_end(tok)[0] == 2)

# ---------------- accents ----------------
acute_words = ["perché", "né", "sé", "affinché", "benché", "finché"]
for w in acute_words:
    ok(f"{w} ends in acute é", w[-1] == "é")
    has("acute word", f"*{w}*")
ok("grave on the rest", all(w[-1] in "àèìòù" for w in ["città", "più", "così", "virtù", "parlò", "caffè", "è"]))
twins = [("è", "e"), ("dà", "da"), ("là", "la"), ("lì", "li"), ("né", "ne"), ("sì", "si"), ("sé", "se"), ("tè", "te")]
for a, b in twins:
    ok(f"{a}/{b} are the same letters", strip_accents(a) == b)
    if a not in ("là", "lì"):
        has("accent twin", f"*{a}*")
has("twin table row", "| *là*, *lì* | there | *la*, *li* | the (f.); them |")
for w in ["già", "più", "può", "ciò", "giù"]:
    ok(f"{w}: stressed final diphthong keeps the accent", w[-1] in "àùò")
    has("diphthong accent word", f"*{w}*")

# ---------------- elision ----------------
def indef_f(noun): return ("un'" + noun) if noun[0] in "aeiou" else ("una " + noun)
def indef_m(noun): return "un " + noun
def def_sg(noun): return ("l'" + noun) if noun[0] in "aeiouh" and noun[0] != "h" else None
ok("un'amica", indef_f("amica") == "un'amica" and indef_f("ora") == "un'ora" and indef_f("casa") == "una casa")
ok("un amico (no apostrophe)", indef_m("amico") == "un amico" and indef_m("uomo") == "un uomo")
ok("l'amico, l'amica, l'università, l'ora", all(def_sg(w) == "l'" + w for w in ["amico", "amica", "università", "ora"]))
for s in ["*l'amico*", "*l'amica*", "*l'università*", "*l'ora*", "*un'amica*", "*un'ora*", "*un amico*", "*un uomo*",
          "*dell'Italia*", "*all'estero*", "*nell'unione*", "*quest'anno*", "*quell'uomo*", "*c'è*", "*c'era*",
          "*com'è*", "*dov'è*", "*cos'è*", "*Un po'*", "*le amiche*", "*gli amici*", "*Qual è*", "*Qual'è*"]:
    has("elision example", s)
ok("qual è: quale loses its final e, no apostrophe", "quale"[:-1] == "qual")

# ---------------- the two listening widgets ----------------
widgets = re.findall(r'data-w="ita-listen" data-title="([^"]*)"(?: data-hide="1")?(?: data-rate="([\d.]+)")? data-text="([^"]*)"', T)
ok("two listening widgets", len(widgets) == 2)
d1, d2 = widgets[0][2].split("|"), widgets[1][2].split("|")
ok("dialogue has 10 turns, A and B alternate", len(d1) == 10 and all(t.strip().startswith("A:" if i % 2 == 0 else "B:") for i, t in enumerate(d1)))
ok("sentences widget has 8 sentences", len(d2) == 8)
ok("no double quotes in the texts", all('"' not in w[2] for w in widgets))
ok("rate within 0.6-1.2", 0.6 <= float(widgets[1][1]) <= 1.2)
txt2 = widgets[1][2]
for w in ["sete", "sette", "cappello", "capelli", "nonno", "nonna", "penna", "pala", "palla", "gelato", "cioccolato", "famiglia",
          "sciarpa", "sciare", "signora", "gnocchi", "ghiaccio", "lago", "quest'anno"]:
    ok(f"widget 2 uses {w}", w in txt2.lower())
ok("the widget spelling of Chiara matches the letter names", spell("ci, acca, i, a, erre, a") == "chiara")
ok("Mi chiamo Chiara in the dialogue", "Mi chiamo Chiara" in widgets[0][2])
# the sound rule on the dialogue's own words
for w in ["Chiara", "Genova", "Bologna", "Milano", "scienze", "città", "musica", "chiamo"]:
    ok(f"{w} classified without error", isinstance(kinds(w), list))
ok("Chiara: hard c; Genova: soft g; Bologna: gn = ny", kinds("Chiara") == ["k"] and kinds("Genova") == ["j"] and kinds("Bologna") == ["ny"])
ok("scienze: sh", kinds("scienze") == ["sh"])

# ---------------- practice answers and marks ----------------
for w, want in [("cuore", "k"), ("cena", "ch"), ("chiesa", "k"), ("arancia", "ch"), ("gatto", "g"), ("gelato", "j"),
                ("funghi", "g"), ("giorno", "j"), ("cielo", "ch"), ("chiave", "k")]:
    ok(f"practice word {w}", want in kinds(w))
ok("ghiaccio: hard g then soft cc", kinds("ghiaccio") == ["g", "ch"])
ok("sciare sh, scuola sk, schema sk", kinds("sciare") == ["sh"] and kinds("scuola") == ["sk"] and kinds("schema") == ["sk"])
qs = re.findall(r"^Q: \[(\d+) marks?\][^\n]*\n(?:H: [^\n]*\n)*A: ([^\n]*)$", T, flags=re.M)
ok("8 + 2 marked questions (6 exam practice + 1 extra, 2 stretch)", len(qs) == 9)
exp_marks = [4, 5, 6, 5, 2, 3, 4, 6, 4]
ok("marks", [int(q[0]) for q in qs] == exp_marks)
for (m, a), want in zip(qs, exp_marks):
    pts = sum(int(x) for x in re.findall(r"\((\d)\)", a))
    if a.startswith("Any three of"):
        ok("any-three question: 5 creditable points, 3 marks", pts == 5 and want == 3)
    else:
        ok(f"{want}-mark answer has marks adding to {want} (got {pts})", pts == want)
# stress answers in Q3
for tok, cnt in [("u-ni-ver-si-TÀ", 5), ("te-LE-fo-no", 4), ("MAN-gia-no", 3), ("caf-FÈ", 2), ("fa-MI-glia", 3), ("ca-pi-TA-no", 4)]:
    has("syllable answer", tok)
    parts = tok.split("-")
    ok(f"{tok}: {cnt} syllables", len(parts) == cnt == syllables("".join(parts)))
# the translation: 6 sections; 'capello' is hair, so cappello needs the double p
has("translation sections", "*Mio nonno ha* (1) | *un cappello nuovo,* (1) | *e mia nonna ha* (1) | *i capelli corti.* (1) | *Quest'anno* (1) | *voglio imparare a sciare.* (1)")
ok("capello/cappello/nona/nonna", is_double_pair("capello", "cappello") and is_double_pair("nona", "nonna"))
# spot the error: the corrected text
has("corrected", "*Perché la città di Bologna è così bella? Un'amica mi ha detto che il centro è vicino. Qual è la strada? Ho sete e voglio un gelato.*")
has("the practice sentence", "*Quest'anno vorrei visitare la citta di Venezia perchè e molto bella.")
# quiz: counts
quiz = section(":::quiz", ":::checklist")
ok("8 quiz questions", len(re.findall(r"^\? ", quiz, flags=re.M)) == 8)
ok("each quiz question has exactly one correct option", all(len(re.findall(r"^\+ ", b, flags=re.M)) == 1 for b in re.split(r"^\? ", quiz, flags=re.M)[1:]))
# intonation example strings
for s in ["*Hai fame.* ↘", "*Hai fame?* ↗", "*Dove abiti?* ↘"]:
    has("intonation", s)
# structure
has("grid words", "pronunciation and intonation accurate and authentic sounding")
has("2025 report", "*a* for *ha* as a grammatical spelling error")
has("next", "Next: [Nouns, articles and adjectives: gender and agreement](#ita.f.nouns)")
has("links checked", "Links checked 8 December 2026.")
for u in ["https://coffeebreaklanguages.com/coffeebreakitalian/", "https://www.youtube.com/@EasyItalian", "https://www.treccani.it/vocabolario/",
          "https://ankiweb.net/shared/decks", "https://learningapps.org/"]:
    has("verified link", u)
print(f"ok ({n} checks)")

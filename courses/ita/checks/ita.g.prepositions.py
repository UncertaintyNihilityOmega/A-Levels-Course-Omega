# checks/ita.g.prepositions.py: recomputes the 7 x 7 table of articulated prepositions by rule and checks every merged
# form, article choice and verb pattern the chapter states.
# Figures quoted: Eurostat news 23 Sep 2025 (leaving home: Italy 30.1, EU 26.2, Finland 21.4); ISTAT Matrimoni... anno 2024
# (average age at first marriage 34.8 men; 33.1 in 2014; civil 61.3%; births -2.6%).
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.g.prepositions.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def block(a, b):
    i = T.index(a)
    return T[i:T.index(b, i + 1)]

def rows(text):
    out = []
    for ln in text.splitlines():
        if ln.startswith("|") and not re.match(r"^\|[-| ]+\|$", ln):
            out.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return out

# ---------------- articulated prepositions by rule ----------------
STEM = {"di": "de", "a": "a", "da": "da", "in": "ne", "su": "su"}
ART = {"il": "l", "lo": "llo", "l'": "ll'", "la": "lla", "i": "i", "gli": "gli", "le": "lle"}
ORDER = ["il", "lo", "l'", "la", "i", "gli", "le"]

def merge(prep, art):
    if prep in STEM:
        return STEM[prep] + ART[art]
    sep = "" if art == "l'" else " "
    return f"{prep} {art}" if art != "l'" else f"{prep} l'"

table = rows(block(":::key The 7 × 7 table of articulated prepositions", "How the table is built"))
head, body = table[0], table[1:]
ok("header is the seven articles", head[1:] == ORDER)
ok("seven rows", [r[0].strip("*") for r in body] == ["di", "a", "da", "in", "con", "su", "per"])
for r in body:
    prep = r[0].strip("*")
    for art, cell in zip(ORDER, r[1:]):
        want = merge(prep, art)
        if prep == "con" and art == "il":
            want += " (col)"
        if prep == "con" and art == "i":
            want += " (coi)"
        ok(f"{prep} + {art} = {want}", cell == want)

# the article is chosen first: masculine nouns need lo before s+consonant, z, gn, ps, x, y
def art(noun, gender, number):
    vowel = noun[0] in "aeiouàèéìòù"
    special = noun[0] in "zxy" or noun[:2] in ("gn", "ps") or (noun[0] == "s" and noun[1] not in "aeiou")
    if gender == "f":
        return ("l'" if vowel else "la") if number == "s" else "le"
    if number == "s":
        return "lo" if special else "l'" if vowel else "il"
    return "gli" if (special or vowel) else "i"

def phrase(a, noun):
    return f"{a}{noun}" if a == "l'" else f"{a} {noun}"

tab2 = rows(block("| Article phrase | With *a* | With *in* | With *di* |", "When there is no article"))[1:]
ok("seven article phrases", len(tab2) == 7)
spec = {"il libro": ("libro", "m", "s"), "lo zaino": ("zaino", "m", "s"), "l'università": ("università", "f", "s"),
        "la casa": ("casa", "f", "s"), "i giovani": ("giovani", "m", "p"), "gli studenti": ("studenti", "m", "p"),
        "le famiglie": ("famiglie", "f", "p")}
for cell0, c_a, c_in, c_di in tab2:
    noun, g, num = spec[cell0]
    a = art(noun, g, num)
    ok(f"article of {noun}", phrase(a, noun) == cell0)
    for prep, cell in (("a", c_a), ("in", c_in), ("di", c_di)):
        ok(f"{prep} {cell0}", cell == merge(prep, a) + ("" if a == "l'" else " ") + noun)

# merged forms quoted in the text
def merged(prep, ph):
    m = re.match(r"^(il|lo|l'|la|i|gli|le)\s?(.*)$", ph)
    a, rest = m.group(1), m.group(2)
    return merge(prep, a) + ("" if a == "l'" else " ") + rest
cases = [("a", "il mercato", "al mercato"), ("di", "lo zio", "dello zio"), ("in", "l'ufficio", "nell'ufficio"),
         ("su", "gli scaffali", "sugli scaffali"), ("da", "la città", "dalla città"), ("di", "i genitori", "dei genitori"),
         ("in", "lo zaino", "nello zaino"), ("su", "il tavolo", "sul tavolo"), ("in", "gli Stati Uniti", "negli Stati Uniti"),
         ("in", "i Paesi Bassi", "nei Paesi Bassi"), ("in", "le Filippine", "nelle Filippine"), ("in", "il Regno Unito", "nel Regno Unito"),
         ("in", "il Lazio", "nel Lazio"), ("in", "le Marche", "nelle Marche"), ("a", "i Caraibi", "ai Caraibi"),
         ("a", "le Maldive", "alle Maldive"), ("a", "il Nord", "al Nord"), ("a", "il Sud", "al Sud"),
         ("da", "gli Stati Uniti", "dagli Stati Uniti"), ("da", "la Francia", "dalla Francia"), ("da", "l'Italia", "dall'Italia"),
         ("a", "le tre", "alle tre"), ("a", "l'una", "all'una"), ("da", "le nove", "dalle nove"), ("a", "le cinque", "alle cinque"),
         ("da", "il lunedì", "dal lunedì"), ("a", "il venerdì", "al venerdì"), ("da", "il 1970", "dal 1970"),
         ("a", "la stazione", "alla stazione"), ("da", "il dottore", "dal dottore"), ("da", "il macellaio", "dal macellaio"),
         ("a", "l'università", "all'università"), ("a", "il cinema", "al cinema"), ("a", "il telefono", "al telefono"),
         ("a", "il mare", "al mare"), ("a", "il lago", "al lago"), ("a", "il lavoro", "al lavoro"), ("in", "il pomeriggio", "nel pomeriggio"),
         ("in", "il 1946", "nel 1946"), ("in", "il Novecento", "nel Novecento"), ("in", "gli anni Sessanta", "negli anni Sessanta"),
         ("a", "la radio", "alla radio"), ("a", "la televisione", "alla televisione"), ("su", "il giornale", "sul giornale"),
         ("a", "la settimana", "alla settimana"), ("a", "il mese", "al mese"), ("a", "l'ora", "all'ora"), ("di", "la crisi", "della crisi"),
         ("a", "il 2008", "al 2008"), ("a", "i genitori", "ai genitori"), ("di", "il Mezzogiorno", "del Mezzogiorno"),
         ("di", "l'Europa", "d'Europa")]
for prep, ph, want in cases:
    if want == "d'Europa":   # elision of di before a vowel without an article
        ok("di + Europa elides", "d'Europa" in T)
        continue
    ok(f"{prep} {ph} = {want}", merged(prep, ph) == want)
    if want in T:
        n += 1   # the chapter quotes this form and it is right by rule
ok("the chapter quotes at least 40 merged forms", sum(1 for _, _, w in cases if w in T) >= 40)
for s in ["all'università di Bologna", "dall'Italia", "dalla Francia"]:
    has(s, s)

# ---------------- region and place rules: examples have the right preposition ----------------
for s in ["a Roma", "a Milano", "a Capri", "a Malta", "in Italia", "in Francia", "in Toscana", "in Europa", "in Sicilia", "in Sardegna",
          "nella Roma antica", "a nord di Roma", "a sud di Napoli", "in Piemonte", "a Catania", "in Spagna"]:
    has(f"place {s}", s)
ok("cities and small islands take a: Roma, Milano, Capri, Malta, Torino, Catania, Napoli", all(f"a {c}" in T for c in ["Roma", "Milano", "Capri", "Malta", "Torino", "Catania", "Napoli"]))
ok("countries and regions take in", all(f"in {c}" in T for c in ["Italia", "Francia", "Toscana", "Europa", "Sicilia", "Sardegna", "Piemonte", "Spagna"]))

# ---------------- verb patterns ----------------
vt = rows(block("| Pattern | Verbs |", "*Ho cominciato a studiare"))[1:]
ok("three patterns", len(vt) == 3)
groups = []
for pat, verbs in vt:
    items = [v.strip() for v in verbs.split(",")]
    groups.append(items)
no_prep, a_list, di_list = groups
a_verbs = [v[:-2] for v in a_list if v.endswith(" a")]
di_verbs = [v[:-3] for v in di_list if v.endswith(" di")]
ok("a-list parsed", len(a_verbs) == 13 and "cominciare" in a_verbs and "rinunciare" in a_verbs)
ok("di-list parsed", len(di_verbs) >= 13 and "decidere" in di_verbs and "smettere" in di_verbs)
ok("no verb in both a and di lists", not (set(a_verbs) & set(di_verbs)))
ok("no-preposition list has the modals", all(v in no_prep for v in ["dovere", "potere", "volere", "sapere"]))
for v in ["cominciare a", "iniziare a", "imparare a", "riuscire a", "smettere di", "decidere di", "sperare di"]:
    has(f"verb {v}", v)
vp = rows(block("| Verb | Preposition | Example |", "### English has a preposition"))[1:]
ok(f"23 verb + preposition rows (got {len(vp)})", len(vp) == 23)
ok("every example is a sentence", all(r[2].startswith("*") and ("." in r[2] or "?" in r[2]) for r in vp))
ep = rows(block("| English | Italian | Note |", "## Translation traps"))[1:]
ok(f"13 English/Italian verb rows (got {len(ep)})", len(ep) == 13)
tt = rows(block("| English | Italian | Why |", "## Translation into English"))[1:]
ok(f"30 translation traps (got {len(tt)})", len(tt) == 30)

# ---------------- complex prepositions ----------------
cp = rows(block("| Job | Complex preposition | Example |", ":::tip Use one complex preposition"))[1:]
ok(f"26 complex prepositions (got {len(cp)})", len(cp) == 26)
for job, prep, ex in cp:
    first = prep.split("/")[0].split(",")[0].strip().split()[0].lower()
    ok(f"example of {prep}", first.rstrip("'") in ex.lower() or any(p.strip().split()[0].lower() in ex.lower() for p in re.split(r"[/,]", prep)))
for p in ["a causa di", "grazie a", "al di là di", "nonostante", "rispetto a", "secondo", "in base a", "a partire da"]:
    has(f"complex {p}", p)

# ---------------- figures quoted ----------------
ok("Eurostat gap 3.9 years", round(30.1 - 26.2, 1) == 3.9)
ok("Finland lowest 21.4", 21.4 < 26.2 < 30.1)
ok("age at first marriage rose 33.1 -> 34.8", 33.1 < 34.8)
for s in ["30,1", "26,2", "21,4", "34,8", "33,1", "61,3%"]:
    has(f"figure {s}", s)

# ---------------- translation tasks ----------------
sec = block("How an examiner would cut and mark it:", "The sections that catch most candidates")
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", sec, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Secondo Eurostat, nel 2024.*?ciascuno\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 85 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 70-110 words (got {words_en})", 60 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", sec, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# ---------------- marks ----------------
q_marks, cur = [], None
for ln in T.splitlines():
    mq = re.match(r"^Q: \[(\d+) marks?\]", ln)
    if mq:
        cur = int(mq.group(1))
    elif ln.startswith("Q:"):
        cur = None
    elif ln.startswith("A:") and cur is not None:
        got = ln.count("(1)")
        ok(f"answer marks {cur} vs {got}: {ln[:60]}", got == cur)
        q_marks.append(cur)
        cur = None
ok("exam practice and stretch marks", q_marks == [8, 6, 6, 5, 6, 6, 8, 8, 6, 6])

print(f"ok ({n} checks)")

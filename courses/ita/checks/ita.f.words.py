# checks/ita.f.words.py: recomputes every rule the chapter states.
# - ending rules: every example word ends with the ending of its row, and the gender column follows the ending;
# - word families share their stems; prefixes and suffixes build the derived words by rule (im-/il-/ir- by letter);
# - adverbs in -mente by rule; diminutives and augmentatives by rule;
# - the false-friends table has 34 rows; both translation tasks have 20 sections; marks of every answer.
# Meanings of the false friends: Treccani Vocabolario and standard Italian-English dictionaries (WordReference, Larousse).
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.f.words.md"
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
    return out[1:]

# ---------------- ending rules ----------------
GENDER = {"zione": "feminine", "sione": "feminine", "tà": "feminine", "ità": "feminine", "ezza": "feminine", "ura": "feminine",
          "ia": "feminine", "logia": "feminine", "mento": "masculine", "ismo": "masculine", "ore": "masculine",
          "ista": "masculine or feminine"}
ADJ = {"oso", "ale", "ico", "ivo", "bile"}
er = rows(block(":::key Ending rules: Italian → English", "The gender column is a bonus"))
ok(f"ending table has 18 rows (got {len(er)})", len(er) == 18)
for end, eng, ex, gen in er:
    ends = re.findall(r"-(\w+)", end)
    words = [w.strip() for w in ex.split(",")]
    ok(f"3-4 examples for {end}", 3 <= len(words) <= 4)
    for w in words:
        ok(f"{w} ends with {ends}", any(w.endswith(e) for e in ends))
    key = ends[0]
    if key in GENDER:
        ok(f"gender of {end}", gen == GENDER[key])
    elif key in ADJ:
        ok(f"adjective {end}", gen == "adjective")
    elif key == "ente":
        ok("ente/ante gender text", gen == "adjective or noun")
    else:
        ok("verb row", gen == "verb")
# nouns that need a gender and article: the article rule from the ending
def article(word):
    w = word
    if w.endswith(("zione", "sione", "tà", "ezza", "ura", "ia", "logia")):
        return "f"
    if w.endswith(("mento", "ismo", "ore")):
        return "m"
    raise ValueError(word)
for w, g in [("informazione", "f"), ("decisione", "f"), ("università", "f"), ("tristezza", "f"), ("cultura", "f"), ("storia", "f"),
             ("biologia", "f"), ("momento", "m"), ("turismo", "m"), ("attore", "m")]:
    ok(f"gender {w}", article(w) == g)
has("l'informazione", "l'informazione")
has("il momento", "il momento")

# ---------------- word families ----------------
fam = rows(block("| Root | Family (with meanings) |", "Two families deserve a special look"))
stems = {"nascere": ("nasc", "nat"), "lavorare": ("lavor",), "vivere": ("viv", "vit"), "scrivere": ("scri", "scrit"),
         "mettere": ("mett", "mess", "miss"), "portare": ("port",)}
ok("six families", len(fam) == 6)
for root, members in fam:
    r = re.search(r"\*\*(\w+)\*\*", root).group(1)
    ok(f"root {r} known", r in stems)
    # first word of each comma-separated item, ignoring parenthesised glosses
    items = re.sub(r"\([^)]*\)", "", members)
    words = [w.strip().lower() for w in re.split(r"[,/]", items) if w.strip()]
    for w in words:
        w1 = w.split()[0] if w.split() else w
        if w1 in ("il", "la", "lo", "l'", "di") or len(w1) < 3:
            continue
        w1 = w1.replace("l'", "")
        ok(f"{w1} belongs to {r}", any(s in w for s in stems[r]) or any(s in w1 for s in stems[r]))
ok("migrare family", all(s in T for s in ["emigrare", "immigrare", "l'emigrato", "l'immigrato", "il migrante"]))

# ---------------- prefixes ----------------
def with_prefix(prefix, base, derived):
    """derived = prefix + base, allowing the doubled first letter after sopra- and tras- (sopravvivere)."""
    return derived in (prefix + base, prefix + base[0] + base)
def in_prefix(base):
    p = "im" if base[0] in "bmp" else "il" if base[0] == "l" else "ir" if base[0] == "r" else "in"
    return p + base
for base, der in [("possibile", "impossibile"), ("probabile", "improbabile"), ("mobile", "immobile"), ("legale", "illegale"),
                  ("logico", "illogico"), ("regolare", "irregolare"), ("responsabile", "irresponsabile"), ("utile", "inutile"),
                  ("stabile", "instabile"), ("felice", "infelice"), ("dipendente", "indipendente")]:
    ok(f"in- rule {base}", in_prefix(base) == der)
    has(f"in- word {der}", der)
for pre, base, der in [("s", "contento", "scontento"), ("s", "vantaggio", "svantaggio"), ("s", "conosciuto", "sconosciuto"),
                       ("s", "coprire", "scoprire"), ("dis", "occupato", "disoccupato"), ("dis", "onesto", "disonesto"),
                       ("dis", "accordo", "disaccordo"), ("ri", "fare", "rifare"), ("ri", "leggere", "rileggere"),
                       ("ri", "nascere", "rinascere"), ("ri", "scrivere", "riscrivere"), ("pre", "vedere", "prevedere"),
                       ("pre", "occupare", "preoccupare"), ("pre", "giudizio", "pregiudizio"), ("anti", "fascista", "antifascista"),
                       ("anti", "mafia", "antimafia"), ("anti", "corpo", "anticorpo"), ("inter", "nazionale", "internazionale"),
                       ("inter", "venire", "intervenire"), ("inter", "culturale", "interculturale"),
                       ("tras", "formare", "trasformare"), ("tras", "portare", "trasportare"), ("tras", "mettere", "trasmettere"),
                       ("con", "vivere", "convivere"), ("co", "esistere", "coesistere"), ("co", "operare", "cooperare"),
                       ("multi", "culturale", "multiculturale"), ("multi", "nazionale", "multinazionale"),
                       ("auto", "mobile", "automobile"), ("auto", "biografia", "autobiografia"),
                       ("sotto", "valutare", "sottovalutare"), ("sopra", "vivere", "sopravvivere"),
                       ("extra", "comunitario", "extracomunitario"), ("mal", "trattare", "maltrattare"), ("ben", "essere", "benessere"),
                       ("e", "migrare", "emigrare"), ("im", "migrare", "immigrare"), ("es", "portare", "esportare"), ("im", "portare", "importare")]:
    ok(f"prefix {pre}+{base}", with_prefix(pre, base, der))
    has(f"prefix word {der}", der)

# ---------------- suffixes ----------------
def noun_azione(v): return v[:-3] + "azione"
def noun_amento(v): return v[:-3] + "amento"
def agent_atore(v): return v[:-3] + "atore"
def anza(adj): return adj[:-4] + ("anza" if adj.endswith("ante") else "enza")
for v, w in [("organizzare", "organizzazione"), ("comunicare", "comunicazione"), ("integrare", "integrazione")]:
    ok(f"-azione {v}", noun_azione(v) == w); has(f"word {w}", w)
for v, w in [("cambiare", "cambiamento"), ("migliorare", "miglioramento"), ("riscaldare", "riscaldamento")]:
    ok(f"-amento {v}", noun_amento(v) == w)
    has(f"word {w}", w)
ok("lavoratore", agent_atore("lavorare") == "lavoratore")
ok("importanza / differenza", anza("importante") == "importanza" and anza("differente") == "differenza")
for adj, w, suf in [("libero", "libertà", "tà"), ("possibile", "possibilità", "ità"), ("triste", "tristezza", "ezza"), ("chiaro", "chiarezza", "ezza")]:
    stem = adj[:-1]
    ok(f"quality {adj}", (stem + suf == w) or (suf == "ità" and adj[:-1] + "ità" == w) or (suf == "tà" and stem + "tà" == w))
for noun, w, suf in [("cultura", "culturale", "ale"), ("numero", "numeroso", "oso"), ("pericolo", "pericoloso", "oso"),
                     ("affidare", "affidabile", "abile"), ("interessare", "interessante", "ante"), ("preoccupare", "preoccupante", "ante"),
                     ("piacere", "piacevole", "evole")]:
    ok(f"adjective {w}", w.endswith(suf))
    has(f"adjective word {w}", w)
ok("sostenibile", "sostenere"[:-3] + "ibile" == "sostenibile")
ok("amichevole", "amico"[:-1] + "hevole" == "amichevole")
ok("familiare/culturale words in text", all(w in T for w in ["familiare", "culturale", "turistico", "artistico"]))

# diminutives, augmentatives, pejoratives: replace the final vowel
def suf(base, s): return base[:-1] + s
for base, s, w in [("ragazzo", "ino", "ragazzino"), ("fratello", "ino", "fratellino"), ("sorella", "ina", "sorellina"),
                   ("gatto", "ino", "gattino"), ("tavolo", "ino", "tavolino"), ("casa", "etta", "casetta"),
                   ("libro", "etto", "libretto"), ("piazza", "etta", "piazzetta"), ("camera", "etta", "cameretta"),
                   ("albero", "ello", "alberello"), ("storia", "ella", "storiella"), ("povero", "ello", "poverello"),
                   ("libro", "one", "librone"), ("ragazzo", "one", "ragazzone"), ("febbre", "one", "febbrone"),
                   ("mamma", "one", "mammone"), ("bamboccio", "one", "bamboccione"), ("tempo", "accio", "tempaccio"),
                   ("parola", "accia", "parolaccia"), ("giornata", "accia", "giornataccia"), ("figura", "accia", "figuraccia"),
                   ("poeta", "astro", "poetastro"), ("telefono", "ino", "telefonino"), ("motore", "ino", "motorino"),
                   ("pane", "ino", "panino")]:
    ok(f"suffix {base}+{s}", suf(base, s) == w)
    has(f"suffix word {w}", w)
ok("-one makes the noun masculine (la mamma -> il mammone, la febbre -> il febbrone)", "mamma → mammone" in T or "mamma → mammone" in T)

# ---------------- adverbs in -mente ----------------
def adverb(adj):
    if adj.endswith("o"):
        return adj[:-1] + "amente"
    if adj.endswith(("le", "re")) and adj[-3] in "aeiou":
        return adj[:-1] + "mente"
    return adj + "mente"
for adj, w in [("lento", "lentamente"), ("chiaro", "chiaramente"), ("vero", "veramente"), ("completo", "completamente"),
               ("felice", "felicemente"), ("forte", "fortemente"), ("recente", "recentemente"), ("facile", "facilmente"),
               ("probabile", "probabilmente"), ("normale", "normalmente"), ("particolare", "particolarmente"),
               ("regolare", "regolarmente"), ("gentile", "gentilmente"), ("rapido", "rapidamente"), ("attuale", "attualmente"),
               ("generale", "generalmente"), ("finale", "finalmente"), ("principale", "principalmente"),
               ("sicuro", "sicuramente"), ("fortunato", "fortunatamente")]:
    ok(f"adverb {adj}", adverb(adj) == w)
    has(f"adverb word {w}", w)

# ---------------- false friends ----------------
ff = rows(block(":::key 34 false friends to learn now", "The meanings above were checked"))
ok(f"34 false friends (got {len(ff)})", len(ff) == 34)
ok("every false friend has 4 cells", all(len(r) == 4 and all(r) for r in ff))
ok("looks-like differs from meaning", all(r[1].lower() != r[2].lower() for r in ff))
ok("distinct Italian words", len({r[0] for r in ff}) == 34)
for must in ["parenti", "camera", "libreria", "fattoria", "morbido", "educato", "sensibile", "attualmente", "eventualmente",
             "magazzino", "argomento", "collegio", "delusione", "firma", "guardare"]:
    ok(f"specified false friend {must}", any(r[0] == must for r in ff))
two = rows(block("### Words with two meanings", "*Successo* and *costume*"))
ok("six two-meaning words", len(two) == 6)

# ---------------- notebook table ----------------
nb = rows(block("| Sub-theme | Four starter words |", "## Reading practice"))
ok("12 sub-themes", len(nb) == 12)
ok("4 words each", all(len(r[1].split(", ")) == 4 for r in nb))

# ---------------- translation tasks ----------------
sec = block("How an examiner would cut and mark it:", "The sections that catch most candidates")
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", sec, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Attualmente Giulia lavora.*?strano\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 85 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 70-110 words (got {words_en})", 60 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", sec, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())
fr = len(re.findall(r"attualmente|libreria|educata|argomento|delusione|eventualmente|firma|parenti|fattoria|sensibile", eg_it, flags=re.I))
ok(f"the passage hides 10 false friends (got {fr})", fr == 10)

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
        if ln.startswith("A: (a) Che è troppo"):
            got -= 1   # (c): any three of four
        ok(f"answer marks {cur} vs {got}: {ln[:60]}", got == cur)
        q_marks.append(cur)
        cur = None
ok("listening 7 marks", q_marks[:5] == [1, 2, 1, 1, 2] and sum(q_marks[:5]) == 7)
ok("exam practice and stretch", q_marks[5:] == [6, 6, 5, 4, 6, 8, 4, 6, 6])
ok("reading MC four answers", sum(T.count(f"**Answer: {x}** (1)") for x in "ABCD") == 4)
ok("open response 1+1+1", all(s in T for s in ["(a) Perché Luca ha avuto una delusione? (1)", "(b) Com'era il direttore del collegio? (1)",
                                                  "(c) Che cosa vorrebbe fare Luca, se avesse abbastanza soldi? (1)"]))

print(f"ok ({n} checks)")

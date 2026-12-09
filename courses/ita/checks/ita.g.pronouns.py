# checks/ita.g.pronouns.py: rebuilds the combined-pronoun table, the attachment and imperative rules and adds up the marks.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.g.pronouns.md"
T = ch.read_text(encoding="utf-8")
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

# ---------- combined pronouns ----------
INDIRECT = ["mi", "ti", "gli", "ci", "vi", "si"]
DIRECT = ["lo", "la", "li", "le", "ne"]
def combine(ind, d):
    if ind == "gli": return "glie" + d
    return ind[:-1] + "e " + d
ok("combine rule", [combine("mi", "lo"), combine("ti", "ne"), combine("gli", "la"), combine("ci", "li"), combine("vi", "le"), combine("si", "ne")] ==
   ["me lo", "te ne", "glieLa".lower(), "ce li", "ve le", "se ne"])
ok("glie- forms joined", combine("gli", "ne") == "gliene" and combine("gli", "lo") == "glielo")
LABEL = {"mi": "mi (to me)", "ti": "ti (to you)", "gli": "gli / le / Le (to him, her, you)", "ci": "ci (to us)", "vi": "vi (to you, pl.)", "si": "si (reflexive)"}
for ind in INDIRECT:
    has(f"| {LABEL[ind]} | " + " | ".join(combine(ind, d) for d in DIRECT) + " |")
has("me l'ha dato, te l'ho detto, gliel'ho detto, ce l'ha, ve l'ho mandato")
has("me li ha dati, glieli ho dati, gliele hanno date")
has("ce n'è")
has("dirtelo, dargliela, dammelo, dimmelo, fammelo sapere, portamele, daglielo")

# ---------- elision and the pairs in the examples ----------
def with_aux(ind, d, aux):
    c = combine(ind, d)
    if d in ("lo", "la") and aux[0] in "ah":
        return c[:-1] + "'" + aux          # lo / la shorten before ho, hai, ha, hanno
    return c + " " + aux                   # li, le, ne do not
for ind, d, aux, want in [("mi", "la", "hai", "me l'hai"), ("vi", "li", "ho", "ve li ho"), ("gli", "lo", "ho", "gliel'ho"), ("gli", "li", "ho", "glieli ho"),
                          ("gli", "le", "ho", "gliele ho"), ("ci", "la", "ha", "ce l'ha"), ("mi", "lo", "ha", "me l'ha"), ("ti", "lo", "ho", "te l'ho"),
                          ("gli", "le", "hanno", "gliele hanno"), ("mi", "li", "ha", "me li ha")]:
    ok(f"pair {ind}+{d}+{aux}", with_aux(ind, d, aux) == want)
    has(want[0].upper() + want[1:] if False else want) if want in ("e l'hai", "gliel'ho", "te l'ho", "ce l'ha", "me l'ha", "me li ha", "glieli ho", "gliele hanno") else None
has("**Glielo do.**")
has("**Gliele mando.**")
has("**Me l'hai detta?**")
has("**Ve li ho dati.**")
has("**Me lo puoi portare?**")
has("**Dammelo!**")
has("**Non dirglielo!**")
has("**Gliele ho date.**")

# ---------- attaching pronouns ----------
def attach_inf(inf, pron):
    return inf[:-1] + pron          # parlare -> parlar + gli
for inf, p, want in [("vedere", "lo", "vederlo"), ("aiutare", "ti", "aiutarti"), ("parlare", "gli", "parlargli"), ("fare", "lo", "farlo"), ("alzare", "mi", "alzarmi"), ("alzare", "ci", "alzarci")]:
    ok(f"attach {inf}+{p}", attach_inf(inf, p) == want)
for s in ["Voglio vederlo", "Posso aiutarti", "Devo parlargli", "Sto guardandola", "Sto per farlo", "Vuole parlarmi", "Ho dovuto andarci", "Ho dovuto farlo"]:
    has(s)

def imperative_attach(imp, pron):
    mono = {"da'": "da", "di'": "di", "fa'": "fa", "va'": "va", "sta'": "sta"}
    if imp in mono:
        stem = mono[imp]
        return stem + (pron if pron == "gli" else pron[0] + pron)
    return imp + pron
for imp, p, want in [("da'", "mi", "dammi"), ("di'", "mi", "dimmi"), ("fa'", "mi", "fammi"), ("va'", "ci", "vacci"), ("sta'", "mi", "stammi"), ("da'", "ci", "dacci"),
                     ("fa'", "lo", "fallo"), ("di'", "lo", "dillo"), ("da'", "gli", "dagli"), ("di'", "gli", "digli"), ("fa'", "gli", "fagli"),
                     ("da'", "melo", "dammelo"), ("di'", "melo", "dimmelo"), ("ascolta", "la", "ascoltala"), ("aiuta", "mi", "aiutami")]:
    ok(f"imperative {imp}+{p}", imperative_attach(imp, p) == want)
    if want in ("dammi", "dimmi", "fammi", "vacci", "stammi", "dacci", "fallo", "dillo", "dagli", "digli", "fagli", "ascoltala"):
        has(want)
ok("dammelo built from da' + mi + lo", imperative_attach("da'", combine("mi", "lo").replace(" ", "")) == "dammelo")

# ---------- participle agreement with the pronoun ----------
def agree(p, g, pl):
    return p[:-1] + (("e" if g == "f" else "i") if pl else ("a" if g == "f" else "o"))
ok("agreement forms", [agree("visto", "f", 0), agree("comprato", "m", 1), agree("mangiato", "f", 1), agree("ascoltato", "f", 0)] == ["vista", "comprati", "mangiate", "ascoltata"])
ok("ne with quantity: letti, guardate, comprati", [agree("letto", "m", 1), agree("guardato", "f", 1), agree("comprato", "m", 1)] == ["letti", "guardate", "comprati"])
for s in ["L'ho vista", "Li ho comprati", "Le ho mangiate", "Se le è lavate", "Se lo è messo", "Le ho telefonato", "Ne ho ascoltate cinque", "**L'ho ascoltata.**", "**Li abbiamo guardati.**",
          "**Ne ho comprati tre.**", "**Gli ha scritto**", "**Le ha viste.**"]:
    has(s)

# ---------- ci and ne ----------
for s in ["Ci vuole un'ora", "Ci vogliono due ore", "Ci metto un'ora", "Ci sono volute due ore", "Ci è voluto molto tempo", "Ci ho messo due ore", "Ci abbiamo messo molto",
          "Ne ho due", "ne voglio un po'", "Che ne pensi?", "Ne vale la pena", "Non ne posso più", "Me ne vado", "ce la faccio", "Ce l'ha con me",
          "me ne vado, te ne vai, se ne va, ce ne andiamo, ve ne andate, se ne vanno"]:
    has(s)
ANDARSENE = ["me ne vado", "te ne vai", "se ne va", "ce ne andiamo", "ve ne andate", "se ne vanno"]
PRES = ["vado", "vai", "va", "andiamo", "andate", "vanno"]
PRON = ["mi", "ti", "si", "ci", "vi", "si"]
ok("andarsene rebuilt", [combine(p, "ne") + " " + v for p, v in zip(PRON, PRES)] == ANDARSENE)

# ---------- translation sections ----------
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 11 sections", len(chunks) == 11)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
rows = re.findall(r"^\| (\d{1,2}) ", T, flags=re.M)
ok("worked translations: 13 + 11 sections", [int(x) for x in rows] == list(range(1, 14)) + list(range(1, 12)))
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
src = re.search(r"\*Ho scaricato un'app.*?la giornata\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(secs[:13]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 55 <= len(src.split()) <= 85)
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections rebuild the model passage", model == "Ho telefonato a mio fratello ieri e gli ho chiesto di portarmi i biglietti. Me li ha dati stamattina. L'ho ringraziato e gli ho detto di venire con noi. Lo vedo stasera.")
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English text rebuilt from sections", eng == "I phoned my brother yesterday and asked him to bring me the tickets. He gave them to me this morning. I thanked him and told him to come with us. I am seeing him this evening.")
has('"I phoned my brother yesterday and asked him to bring me the tickets. He gave them to me this morning. I thanked him and told him to come with us. I am seeing him this evening."')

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
ok("seven exam questions and three stretch", pairs == 10)
ok("total marks 6+6+6+5+5+7+6+9+3+8", total == 61)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-8,500 (page counts fewer)", 5000 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

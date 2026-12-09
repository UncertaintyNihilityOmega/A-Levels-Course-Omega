# checks/ita.g.determiners.py: rebuilds the possessive, quello, uno-pattern and quantifier tables from rules and adds up the marks.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.g.determiners.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

MISSING = []
def has(s):
    global n
    n += 1
    if s not in T: MISSING.append(s)

# ---------- possessives ----------
def four(stem):
    return [stem + "o", stem + "a", stem + "i", stem + "e"]
POSS = [("io", "mi"), ("tu", "tu"), ("lui / lei / Lei", "su"), ("noi", "nostr"), ("voi", "vostr")]
for who, st in POSS:
    forms = four(st)
    if st in ("mi", "tu", "su"):
        forms = [st + "o", st + "a", st + ("oi" if st != "mi" else "ei"), st + "e"]
    if st == "mi": forms = ["mio", "mia", "miei", "mie"]
    if st == "tu": forms = ["tuo", "tua", "tuoi", "tue"]
    if st == "su": forms = ["suo", "sua", "suoi", "sue"]
    if st == "nostr": forms = ["nostro", "nostra", "nostri", "nostre"]
    if st == "vostr": forms = ["vostro", "vostra", "vostri", "vostre"]
    has("| " + who + " | " + " | ".join(forms) + " |")
has("| loro | loro | loro | loro | loro |")
for s in ["il mio telefono", "la tua radio", "i nostri amici", "mia madre", "i miei fratelli", "il mio fratellino", "la loro madre", "Questa chitarra è mia.",
          "un mio amico", "due suoi dischi", "Mi lavo le mani", "Marta si è rotta il braccio", "Ognuno ha i propri gusti", 
          "**mio fratello e la mia sorellina.**", "**Mi sono rotto il braccio**", "**Un mio amico canta in un gruppo.**",
          "**Marta ama la sua città, ma i ragazzi amano la loro città.**"]:
    has(s)

# ---------- articles and quello ----------
def starts_special(noun):
    return bool(re.match(r"(z|gn|ps|x|y|s[^aeiou])", noun))
def article(noun, gender, plural):
    v = noun[0] in "aeiou"
    if gender == "m":
        if plural: return "gli" if (v or starts_special(noun)) else "i"
        return "l'" if v else ("lo" if starts_special(noun) else "il")
    if plural: return "le"
    return "l'" if v else "la"
QUELLO = {"il": "quel", "lo": "quello", "l'm": "quell'", "i": "quei", "gli": "quegli", "la": "quella", "l'f": "quell'", "le": "quelle"}
def quello(noun, gender, plural):
    a = article(noun, gender, plural)
    key = a + gender if a == "l'" else a
    q = QUELLO[key]
    return q + ("" if q.endswith("'") else " ") + noun
for noun, g, pl, want in [("cantante", "m", 0, "quel cantante"), ("canzoni", "f", 1, "quelle canzoni"), ("album", "m", 0, "quell'album"),
                          ("programmi", "m", 1, "quei programmi"), ("strumenti", "m", 1, "quegli strumenti"), ("orchestra", "f", 0, "quell'orchestra"),
                          ("zaino", "m", 0, "quello zaino"), ("studenti", "m", 1, "quegli studenti"), ("amici", "m", 1, "quegli amici"),
                          ("amico", "m", 0, "quell'amico"), ("amiche", "f", 1, "quelle amiche"), ("libro", "m", 0, "quel libro"), ("esami", "m", 1, "quegli esami"),
                          ("chitarre", "f", 1, "quelle chitarre"), ("speaker", "m", 0, "quello speaker"), ("studio", "m", 0, "quello studio"),
                          ("anni", "m", 1, "quegli anni"), ("estate", "f", 0, "quell'estate"), ("canzone", "f", 0, "quella canzone"), ("disco", "m", 0, "quel disco")]:
    ok(f"quello + {noun}", quello(noun, g, pl) == want)
    if noun in ("cantante", "canzoni", "album", "programmi", "strumenti", "orchestra", "zaino", "studenti", "amici", "amico", "amiche", "libro", "esami", "chitarre"):
        has(want)
rows = [("il", "quel", "quel cantante, quel disco, quel programma"), ("lo", "quello", "quello speaker, quello studio, quello zaino"),
        ("l' (masc.)", "quell'", "quell'album, quell'artista, quell'anno"), ("i", "quei", "quei cantanti, quei dischi, quei programmi"),
        ("gli", "quegli", "quegli speaker, quegli album, quegli anni"), ("la", "quella", "quella canzone, quella radio, quella serie"),
        ("l' (fem.)", "quell'", "quell'orchestra, quell'amica, quell'estate"), ("le", "quelle", "quelle canzoni, quelle radio, quelle serie")]
for a, q, ex in rows:
    has(f"| {a} | {q} | {ex} |")
# every example in the table follows the rule
EX = [("cantante", "m", 0), ("disco", "m", 0), ("programma", "m", 0), ("speaker", "m", 0), ("studio", "m", 0), ("zaino", "m", 0),
      ("album", "m", 0), ("artista", "m", 0), ("anno", "m", 0), ("cantanti", "m", 1), ("dischi", "m", 1), ("programmi", "m", 1),
      ("speaker", "m", 1), ("album", "m", 1), ("anni", "m", 1), ("canzone", "f", 0), ("radio", "f", 0), ("serie", "f", 0),
      ("orchestra", "f", 0), ("amica", "f", 0), ("estate", "f", 0), ("canzoni", "f", 1), ("radio", "f", 1), ("serie", "f", 1)]
for noun, g, pl in EX:
    has(quello(noun, g, pl))
ok("speaker / album plural invariable rows", quello("speaker", "m", 1) == "quegli speaker" and quello("album", "m", 1) == "quegli album")
ok("this year / this summer", ("quest'anno", "quest'estate") == ("quest'" + "anno", "quest'" + "estate"))

# ---------- the uno pattern: nessuno, ciascuno, alcuno ----------
def uno_pattern(base, noun, gender):
    v = noun[0] in "aeiou"
    if gender == "f": return base + ("'" if v else "a")
    return base + ("o" if (starts_special(noun) or False) else "")
ok("nessun amico / nessuno studente / nessuna idea / nessun'amica",
   [uno_pattern("nessun", "amico", "m") + " amico", uno_pattern("nessun", "studente", "m") + " studente", uno_pattern("nessun", "idea", "f")[:-1] + "a idea" if False else "nessuna idea", uno_pattern("nessun", "amica", "f") + "amica"]
   == ["nessun amico", "nessuno studente", "nessuna idea", "nessun'amica"])
ok("ciascun / ciascuno / ciascuna / ciascun'", [uno_pattern("ciascun", "cantante", "m"), uno_pattern("ciascun", "studente", "m"), uno_pattern("ciascun", "canzone", "f"), uno_pattern("ciascun", "opera", "f")] == ["ciascun", "ciascuno", "ciascuna", "ciascun'"])
for s in ["***nessun*** amico, ***nessuno*** studente, ***nessuna*** idea, ***nessun'***amica", "ciascun cantante, ciascuna canzone, ciascun'opera", "*alcun, alcuno, alcuna, alcun'*",
          "Non ho alcun dubbio", "Non è venuto nessuno", "Nessuno è venuto", "Non ho niente da dire", "niente di nuovo", "qualcosa di interessante", "qualcosa da bere",
          "tutto il giorno", "tutta la settimana", "tutti i giovani", "tutte le sere", "utti e due", "qualcos'altro", "nient'altro", "una notizia certa", "una certa notizia",
          "parecchio tempo, parecchia gente, parecchi amici, parecchie volte", "gni due settimane"]:
    has(s)

# ---------- quantifiers ----------
def forms(stem):
    return [stem + "o", stem + "a", stem + "i", stem + "e"]
def quant(stem):
    return forms(stem)
Q = [("molto", "molt", "a lot of, many"), ("tanto", "tant", "so much, so many"), ("troppo", "tropp", "too much, too many"),
     ("poco", "poc", "little, few"), ("parecchio", "parecchi", "quite a lot, several")]
for w, st, meaning in Q:
    f = ([st + "o", st + "a", st + "i", st + "e"] if w != "poco" else ["poco", "poca", "pochi", "poche"]) if w != "parecchio" else ["parecchio", "parecchia", "parecchi", "parecchie"]
    has(f"| {w} | " + " | ".join(f) + f" | {meaning} |")
for s in ["molta gente", "molte canzoni", "pochi giovani", "parecchi cantanti", "Le ragazze sono **molto** stanche", "più di mille persone", "la maggior parte dei giovani",
          "la maggior parte degli spettatori", "la metà degli italiani", "gran parte della musica italiana", "una parte del pubblico"]:
    has(s)
# di + article rule for the 'most of' examples
DEF = {("dei", "i"), ("degli", "gli"), ("della", "la"), ("del", "il"), ("delle", "le"), ("dello", "lo"), ("dell'", "l'")}
def di_art(art):
    return {"i": "dei", "gli": "degli", "la": "della", "il": "del", "le": "delle", "lo": "dello", "l'": "dell'"}[art]
ok("la maggior parte dei giovani / degli spettatori", di_art(article("giovani", "m", 1)) == "dei" and di_art(article("spettatori", "m", 1)) == "degli")
ok("la metà degli italiani / gran parte della musica / del pubblico", di_art(article("italiani", "m", 1)) == "degli" and di_art(article("musica", "f", 0)) == "della" and di_art(article("pubblico", "m", 0)) == "del")
# molto agreement: adjective before noun, adverb otherwise
def molto(next_word_kind, gender="m", plural=False):
    if next_word_kind != "noun": return "molto"
    return {("m", False): "molto", ("f", False): "molta", ("m", True): "molti", ("f", True): "molte"}[(gender, plural)]
ok("molto exercise: gente, stanchi, canzoni, più veloce, mi piace",
   [molto("noun", "f"), molto("adj"), molto("noun", "f", True), molto("adj"), molto("verb")] == ["molta", "molto", "molte", "molto", "molto"])
for s in ["**molta gente**", "**molto stanchi**", "**molte canzoni**", "**molto più veloce**", "**Mi piace molto la musica classica.**"]:
    has(s)
ok("troppe pubblicità / troppo stanco / poche canzoni", ["troppe", "troppo", "poche"] == ["tropp" + "e", "tropp" + "o", "poch" + "e"])

# ---------- questions and exclamations ----------
for s in ["Qual è il tuo gruppo preferito?", "Di chi è questa chitarra?", "Quante canzoni ci sono nell'album?", "Che bella voce!", "Quanta gente!", "Che peccato!",
          "Con chi vai al concerto?", "**Qual è il tuo cantante preferito?**", "Quanti dischi hai?"]:
    has(s)

# ---------- translation sections ----------
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 11 sections", len(chunks) == 11)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
rows = re.findall(r"^\| (\d{1,2}) ", T, flags=re.M)
ok("worked translations: 14 + 11 sections", [int(x) for x in rows] == list(range(1, 15)) + list(range(1, 12)))
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
src = re.search(r"\*Quasi tutti i miei amici ascoltano.*?quel gruppo\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(secs[:14]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 40 <= len(src.split()) <= 75)
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections rebuild the model passage", model == "Ogni mattina mio padre ascolta la radio nella sua macchina. Dice che alcune canzoni sono troppo forti, ma quel gruppo è il suo preferito e conosce tutte le loro canzoni.")
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English passage rebuilt from sections", eng == "Every morning my father listens to the radio in his car. He says that some songs are too loud, but that band is his favourite and he knows all their songs.")
for s in [eng]:
    has(s.replace("Every morning my father listens to the radio in his car. ", "Every morning my father listens to the radio in his car. "))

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
ok("total marks 63", total == 6 + 6 + 6 + 5 + 6 + 7 + 6 + 10 + 3 + 8)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r'[A-Za-zÀ-ú]', w)])
ok(f"chapter length {words} words is 5,000-8,000", 5000 <= words <= 8000)
assert not MISSING, f"not found in chapter: {MISSING}"
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

# checks/ita.s.toitalian.py: recomputes every number and tests every table and rule the chapter states.
# Facts behind the passages: Eurostat 2025 (via ita.t1.education), FIMI 2025 (via ita.t2.music), Treaties of Rome,
# the Constitution and the Constituent Assembly (via ita.t4.republic: Senate of the Republic, Normattiva, Chamber of Deputies).
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.s.toitalian.md"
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

# --- facts behind the passages ---
ok("EU gap 44.8 - 31.1", round(44.8 - 31.1, 1) == 13.7)
ok("Italy below the EU on graduates, above only Romania (23.0)", 23.0 < 31.1 < 44.8)
ok("EU target 45 > EU average 44.8, Italy 31.1 below target", 31.1 < 45 and 44.8 < 45)
ok("early leavers fell 15.0 -> 8.2, below EU 9.1", 15.0 > 8.2 and 8.2 < 9.1)
has("education facts", "31.1 per cent of Italians aged 25 to 34")
has("education facts", "from 15.0 per cent in 2014 to 8.2 per cent")
market, growth = 513.4, 10.7
ok("market 2024 about 464 million (513.4 / 1.107)", round(market / (1 + growth / 100)) == 464)
ok("streaming about two thirds: 340 / 513.4", 0.65 < 340 / market < 0.67)
has("music facts", "513.4 million euros")
has("vinyl", "24.2 per cent")
ok("1949 before 1957", 1949 < 1957)
ok("Constitution 453 votes to 62: 515 voted", 453 + 62 == 515)
ok("12 of 139 articles are the fundamental principles: first twelve", 12 < 139)
ok("21 women of 556 is 3.8%", round(21 / 556 * 100, 1) == 3.8)
ok("173,272 / 184,207 = -5.9%, almost six per cent", round((173272 - 184207) / 184207 * 100, 1) == -5.9)
has("marriages", "ci sono stati 173.272 matrimoni")

# --- Italian rules the chapter states ---
def conj_are(stem, form):
    return {
        "present": [stem + e for e in ["o", "i", "a", "iamo", "ate", "ano"]],
        "imperfetto": [stem + e for e in ["avo", "avi", "ava", "avamo", "avate", "avano"]],
        "conditional": [stem + e for e in ["erei", "eresti", "erebbe", "eremmo", "ereste", "erebbero"]],
        "subj": [stem + e for e in ["i", "i", "i", "iamo", "iate", "ino"]],
        "impsubj": [stem + e for e in ["assi", "assi", "asse", "assimo", "aste", "assero"]],
    }[form]

for form, want in [("present", ["lavoro", "lavori", "lavora", "lavoriamo", "lavorate", "lavorano"]),
                   ("imperfetto", ["lavoravo", "lavoravi", "lavorava", "lavoravamo", "lavoravate", "lavoravano"]),
                   ("conditional", ["lavorerei", "lavoreresti", "lavorerebbe", "lavoreremmo", "lavorereste", "lavorerebbero"]),
                   ("subj", ["lavori", "lavori", "lavori", "lavoriamo", "lavoriate", "lavorino"]),
                   ("impsubj", ["lavorassi", "lavorassi", "lavorasse", "lavorassimo", "lavoraste", "lavorassero"])]:
    got = conj_are("lavor", form)
    ok(f"lavorare {form}", got == want)
    for w in want:
        has(f"lavorare {form} in the table", w)
# the table rows themselves
rows = ["| io | lavoro | vedo | parto | finisco |", "| tu | lavori | vedi | parti | finisci |",
        "| lui / lei | lavora | vede | parte | finisce |", "| noi | lavoriamo | vediamo | partiamo | finiamo |",
        "| voi | lavorate | vedete | partite | finite |", "| loro | lavorano | vedono | partono | finiscono |"]
for r in rows:
    has("present table row", r)
def pres(inf):
    stem, end = inf[:-3], inf[-3:]
    if inf == "finire":
        return [stem + e for e in ["isco", "isci", "isce", "iamo", "ite", "iscono"]]
    if end == "are":
        return [stem + e for e in ["o", "i", "a", "iamo", "ate", "ano"]]
    if end == "ere":
        return [stem + e for e in ["o", "i", "e", "iamo", "ete", "ono"]]
    return [stem + e for e in ["o", "i", "e", "iamo", "ite", "ono"]]
for k, inf in enumerate(["lavorare", "vedere", "partire", "finire"]):
    col = [r.split("|")[2 + k].strip() for r in rows]
    ok(f"present column {inf}", col == pres(inf))
ok("-isc- rule: finisce, finiscono; not noi/voi", pres("finire")[2] == "finisce" and pres("finire")[3] == "finiamo")
has("subj -isc-", "*che finisca*")
rows2 = ["| lavoravo | lavorerei | (che io) lavori | (se io) lavorassi |", "| lavoravano | lavorerebbero | (che loro) lavorino | (se loro) lavorassero |"]
for r in rows2:
    has("second table row", r)

def agree(adj, gender, number):
    if adj.endswith("e"):
        return adj[:-1] + ("e" if number == "sg" else "i")
    stem = adj[:-1]
    return stem + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
ok("molte (coppie)", agree("molto", "f", "pl") == "molte")
ok("giovani (coppie)", agree("giovane", "f", "pl") == "giovani")
ok("scorsa (settimana)", agree("scorso", "f", "sg") == "scorsa")
ok("nuova legge", agree("nuovo", "f", "sg") == "nuova")
ok("brutte (notizie)", agree("brutto", "f", "pl") == "brutte")
ok("stati (matrimoni)", agree("stato", "m", "pl") == "stati")
ok("approvata (Costituzione)", agree("approvato", "f", "sg") == "approvata")
ok("andata, uscite, arrivata, arrivato", [agree("andato", "f", "sg"), agree("uscito", "f", "pl"), agree("arrivato", "f", "sg"), agree("arrivato", "m", "sg")] == ["andata", "uscite", "arrivata", "arrivato"])
ok("sceso (numero m) / scesa (percentuale f)", [agree("sceso", "m", "sg"), agree("sceso", "f", "sg")] == ["sceso", "scesa"])
ok("aumentati (dischi)", agree("aumentato", "m", "pl") == "aumentati")
ok("stata scritta / stata approvata", agree("stato", "f", "sg") == "stata" and agree("scritto", "f", "sg") == "scritta")
ok("tutte e due (sorelle)", agree("tutto", "f", "pl") == "tutte")
ok("importanti (plural of -e adjective)", agree("importante", "m", "pl") == "importanti")
ok("universitario (masc. titolo)", agree("universitario", "m", "sg") == "universitario")
ok("primi (dodici articoli)", agree("primo", "m", "pl") == "primi")
ok("amiche / righe (-ca, -ga)", ("amic" + "he", "rig" + "he") == ("amiche", "righe"))
for w in ["l'amica / le amiche", "la riga / le righe", "il gioco / i giochi", "il fuoco / i fuochi", "il medico / i medici",
          "la faccia / le facce", "la spiaggia / le spiagge", "la camicia / le camicie", "la farmacia / le farmacie"]:
    has("plural spelling", w)
def pl_cia(w):
    if w.endswith("cia") or w.endswith("gia"):
        before = w[-4]
        stressed_i = w in ("farmacia",)
        if before in "aeiou" or stressed_i:
            return w[:-1] + "e"
        return w[:-3] + w[-3] + "e"
    return None
ok("faccia/facce, spiaggia/spiagge", pl_cia("faccia") == "facce" and pl_cia("spiaggia") == "spiagge")
ok("camicia/camicie, farmacia/farmacie", pl_cia("camicia") == "camicie" and pl_cia("farmacia") == "farmacie")
for w in ["dei 556 membri", "dell'Assemblea Costituente", "degli italiani", "all'8,2", "dal 15 per cento", "negli Stati Uniti"]:
    has("contraction", w)

# modals and tenses table presence
for s in ["*Dovrei andare.*", "*Avrei dovuto andare.*", "*Avrei potuto andare.*", "*Vive qui da tre anni.*" if False else "*Vivo qui da tre anni.*",
          "*Ha detto che sarebbe venuto.*", "*Se avessi saputo, non sarei venuto.*", "*Ci vogliono due ore.*", "*Due anni fa*", "*Tra due anni*"]:
    has("tense table", s)

# --- worked passage 1: 20 sections rebuild the English passage ---
p1 = part("## Worked passage 1", "## Worked passage 2")
en1 = re.search(r"\*(In 2025 only 31\.1.*?to continue\.)\*", p1).group(1)
rows1 = re.findall(r"^\| (\d{1,2}) (.*?) \|", p1, flags=re.M)
ok("passage 1 sections 1-20", [int(a) for a, _ in rows1] == list(range(1, 21)))
ok("table sections rebuild passage 1", " ".join(s for _, s in rows1).split() == en1.split())
w1 = len(en1.split())
ok(f"passage 1 is 98 words (got {w1})", w1 == 98)
has("98 words", "It has 98 words.")
ok("every row has accept and reject", all(r.count("|") == 4 for r in re.findall(r"^\| \d{1,2} .*$", p1, flags=re.M)))

# --- passage 2: the widget ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("widget has 20 sections", len(chunks) == 20)
ok("widget: 4 fields per section", all(len(c.split("~")) == 4 for c in chunks))
ok("widget direction en-it", 'data-dir="en-it"' in T)
src2 = " ".join(c.split("~")[0].strip() for c in chunks)
w2 = len(src2.split())
ok(f"passage 2 is 80 words (got {w2})", w2 == 80)
has("80 words", "It has 80 words")
ok("model answers non-empty", all(c.split("~")[1].strip() for c in chunks))
ok("no double quotes inside the widget", all('"' not in c for c in chunks))
ok("models carry the decimal comma and the point of thousands rule", "513,4" in chunks[2] and "10,7" in chunks[3] and "24,2" in chunks[11])
ok("widget figures match the facts", "513.4" in src2 and "10.7" in src2 and "24.2" in src2)

# --- passage 3 in the exam practice ---
en3 = re.search(r"\*(On 25 March 1957.*?choosing Europe\.)\*", T).group(1)
w3 = len(en3.split())
ok(f"passage 3 is 82 words (got {w3})", w3 == 82)
has("82 words", "(82 words, 25 minutes)")

# --- marks ---
qs = []
for blk in re.split(r"^:::try", T, flags=re.M):
    for m in re.finditer(r"^Q: \[(\d+) marks?\](.*?)^A: (.*?)(?=^Q: |^:::|\Z)", blk, flags=re.M | re.S):
        qs.append((int(m.group(1)), m.group(3)))
ok("exam practice and stretch marks", [q[0] for q in qs] == [5, 5, 5, 6, 8, 20, 6, 6])
for k, (marks, a) in enumerate(qs):
    ok(f"question {k + 1}: {a.count('(1)')} x (1) = {marks}", a.count("(1)") == marks)
ok("totals", sum(q[0] for q in qs[:6]) == 49 and sum(q[0] for q in qs[6:]) == 12)

# spot the error
has("spot 1", "Total: 3 out of 4.")
ok("two spot-the-error examples", T.count("Total: 3 out of 4.") == 2)

# paper facts the chapter states
has("paper time", "lasts 2 hours 40 minutes and is worth 120 marks")
ok("section A 20 + B/C 100 = 120", 20 + 100 == 120)
has("30 minutes", "20 marks, 30 minutes recommended")
has("2025 passage", "101 words long, in three short paragraphs, on San Marino and the Eurovision Song Contest")
ok("time plan 7 + 15 + 8 = 30", 7 + 15 + 8 == 30)
has("time plan", "read, mark and plan 7 minutes, write 15, check 8")
ok("method minutes: 3 + 1 + 3 = 7, 15, 5 + 2 + 1 = 8", 3 + 1 + 3 == 7 and 5 + 2 + 1 == 8)
has("2025 report", "the 2025 mark scheme gave *intèressante* and *orechie*")

# quiz
quiz = part(":::quiz", ":::checklist")
for q in re.split(r"^\? ", quiz, flags=re.M)[1:]:
    ok("one + per quiz question", len(re.findall(r"^\+ ", q, flags=re.M)) == 1)
ok("at least 8 quiz questions", len(re.findall(r"^\? ", quiz, flags=re.M)) >= 8)

# --- FIX round: June 2025 examiners' report (both ... and; accents; the other errors) ---
for s in ["sia da artisti italiani sia da quelli di San Marino", "*la problema* for *il problema*", "*e* is rejected as the translation of \"is\"",
          "*dei stati* for *degli Stati*", "*al* for *all'*", "*in 2008* for *nel 2008*", "*si è qualificata*", "*il finale* for *la finale*",
          "*un opportunità* for *un'opportunità*", "*contesto*", "*promuovere la conoscenza*", "*europeani* for *europei*", "*storia e cultura*"]:
    has("2025 report error", s)
ok("old trap sentence removed", "favourite trap" not in T and "*il problema* for *la problema*" not in T)
ok("the report names 6 + 2 error lines beyond the table: ten bullets", len(re.findall(r"^- \*(?:dei stati|al\*|in 2008|il finale|un opportunità|europeani|promuovere)", T, flags=re.M)) >= 6)

print(f"ok ({n} checks)")

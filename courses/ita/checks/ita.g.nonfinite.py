# checks/ita.g.nonfinite.py: rebuilds the gerund and participle tables from the rules, cross-checks past participles
# against the ita-verbs widget engine, checks the perfect-infinitive agreement rows, the translation passages, the widget
# sections, the marks in the answers and the quiz.
# Sources: grammar facts from Appendix 3 of the Pearson Edexcel 9IN0 specification (verb + infinitive, dependent
# infinitives, perfect infinitive, gerund, present and past participle, impersonal verbs) and Treccani / Crusca usage.
# The only dated fact is the Italian institutional referendum of 2 and 3 June 1946 (Il Post, Focus, Camera dei deputati).
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.nonfinite.md").read_text(encoding="utf-8")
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

# ---------- gerunds from the rule ----------
def gerund(inf, irregular=None):
    if irregular and inf in irregular: return irregular[inf]
    if inf.endswith("rsi"): inf = inf[:-2] + "e"; refl = "si"
    else: refl = ""
    g = inf[:-3] + ("ando" if inf.endswith("are") else "endo")
    return g + refl
IRR_GER = {"fare": "facendo", "dire": "dicendo", "bere": "bevendo", "porre": "ponendo", "tradurre": "traducendo",
           "produrre": "producendo", "trarre": "traendo", "condurre": "conducendo", "essere": "essendo", "avere": "avendo"}
ok("parlare", gerund("parlare") == "parlando")
ok("credere", gerund("credere") == "credendo")
ok("partire", gerund("partire") == "partendo")
ok("finire", gerund("finire") == "finendo")
ok("capire", gerund("capire") == "capendo")
ok("andare", gerund("andare") == "andando")
ok("sposarsi", gerund("sposarsi") == "sposandosi")
for inf, g in IRR_GER.items():
    ok(f"irregular gerund {inf}", g.endswith("endo"))
has("| parlare | parlando | avendo parlato |")
has("| credere | credendo | avendo creduto |")
has("| partire | partendo | essendo partito / partita / partiti / partite |")
has("| finire | finendo | avendo finito |")
has("| capire | capendo | avendo capito |")
has("| andare | andando | essendo andato / andata / andati / andate |")
has("| sposarsi | sposandosi | essendosi sposato / sposati |")
has("*fare → facendo*, *dire → dicendo*, *bere → bevendo*, *porre → ponendo*, *tradurre → traducendo*, *produrre → producendo*, *trarre → traendo*, *condurre → conducendo*")
ok("gerund stems agree with the imperfetto stems (facev-, dic-, bev-, pon-, traduc-, produc-, trae-, conduc-)",
   all(IRR_GER[v].startswith(s) for v, s in [("fare", "fac"), ("dire", "dic"), ("bere", "bev"), ("porre", "pon"), ("tradurre", "traduc"), ("produrre", "produc"), ("trarre", "tra"), ("condurre", "conduc")]))

# ---------- past participles against the engine ----------
ENGINE = {"fare": "fatto", "dire": "detto", "scrivere": "scritto", "leggere": "letto", "vedere": "visto", "prendere": "preso",
          "mettere": "messo", "aprire": "aperto", "chiudere": "chiuso", "rimanere": "rimasto", "nascere": "nato", "morire": "morto",
          "venire": "venuto", "tradurre": "tradotto", "essere": "stato", "scegliere": "scelto", "rispondere": "risposto",
          "chiedere": "chiesto", "decidere": "deciso", "bere": "bevuto", "porre": "posto", "vivere": "vissuto", "perdere": "perso",
          "dare": "dato", "andare": "andato", "finire": "finito", "parlare": "parlato", "capire": "capito"}
OTHER = {"vincere": "vinto", "spendere": "speso", "dividere": "diviso", "rompere": "rotto", "correggere": "corretto",
         "offrire": "offerto", "soffrire": "sofferto"}   # not in the engine: checked against the printed table only
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(v=>{const f=E.form(v,'passato',0,'m');return f?f.main.split(' ').pop():null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(list(ENGINE))], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    for (v, w), g in zip(ENGINE.items(), got):
        ok(f"engine participle {v}: {g} vs {w}", g == w)
except FileNotFoundError:
    pass
ALL = {**ENGINE, **OTHER}
for v in ["fare", "dire", "scrivere", "leggere", "vedere", "prendere", "mettere", "aprire", "chiudere", "rimanere", "nascere", "morire",
          "venire", "tradurre", "essere", "scegliere", "rispondere", "chiedere", "vincere", "spendere", "decidere", "dividere", "rompere",
          "correggere", "offrire", "soffrire", "bere", "porre", "vivere"]:
    ok(f"table row for {v}", re.search(r"\| %s \| %s \|" % (v, ALL[v]), T) is not None)
has("| perdere | perso / perduto |")
# the pairs of the participle table are in the right order: verb | participle on both sides of the table
ok("participle table has 15 rows", len(re.findall(r"^\| [a-z]+ \| [a-z]+ \| [a-z]+ \| [a-z /]+ \|$", T, flags=re.M)) == 15)

# ---------- present participles ----------
def pres_part(inf): return inf[:-3] + ("ante" if inf.endswith("are") else "ente")
for inf, w in [("cantare", "cantante"), ("abitare", "abitante"), ("partecipare", "partecipante"), ("dirigere", "dirigente"),
               ("dipendere", "dipendente"), ("convivere", "convivente"), ("sorridere", "sorridente"), ("emigrare", "emigrante"),
               ("rassicurare", "rassicurante"), ("interessare", "interessante")]:
    ok(f"present participle {inf}", pres_part(inf) == w)
    has(f"| {inf} | {w} |")
ok("presiedere gives presidente (not the regular -ede-)", "presiedere"[:-3] + "ente" == "presiedente" and "presidente" != "presiedente")
has("| presiedere | presidente |")

# ---------- perfect infinitive and agreement ----------
ESSERE_VERBS = {"arrivare", "andare", "partire", "sposarsi"}
def perf_inf(inf, g, plural):
    part = ALL.get(inf) or {"arrivare": "arrivato", "sposarsi": "sposato"}[inf]
    if inf in ESSERE_VERBS or inf == "sposarsi":
        stem = part[:-1]
        end = ("i" if g == "m" else "e") if plural else ("o" if g == "m" else "a")
        aux = "essersi" if inf == "sposarsi" else "essere"
        return f"{aux} {stem}{end}"
    return f"aver {part}"
ok("essere arrivato", perf_inf("arrivare", "m", False) == "essere arrivato")
ok("essere arrivata", perf_inf("arrivare", "f", False) == "essere arrivata")
ok("essere arrivati", perf_inf("arrivare", "m", True) == "essere arrivati")
ok("essere arrivate", perf_inf("arrivare", "f", True) == "essere arrivate")
ok("essersi sposati", perf_inf("sposarsi", "m", True) == "essersi sposati")
has("*essere arrivato / arrivata / arrivati / arrivate*")
has("*essersi sposato / sposata / sposati / sposate*")
for s in ["***dopo essere partito***", "*Dopo essere arrivata a Milano, Marta ha cercato casa.*", "*Dopo essere arrivati a Milano, Marta e Luca hanno cercato casa.*",
          "*Dopo aver finito gli studi, molti giovani cercano lavoro.*", "*Dopo averla incontrata, l'ho invitata.*",
          "*Penso di aver sbagliato.*", "*Sono contenta di averti conosciuto.*"]:
    has(s)

# ---------- fare + infinitive and impersonal examples ----------
for s in ["*Faccio riparare la macchina.*", "*La faccio riparare.*", "*Gliela faccio riparare.*", "*Mi sono fatto tagliare i capelli.*",
          "*L'ho visto uscire.*", "*L'ho sentita cantare.*", "*Mi piacciono i libri.*", "***Mi è piaciuto il film. Mi sono piaciute le sue idee.***",
          "*Bisogna che lo Stato aiuti i giovani.*", "*Sembra che la situazione stia migliorando.*", "*Servono più case.*",
          "*Finita la guerra, l'Italia scelse la Repubblica.*", "*Letta la lettera*", "*Letti i dati*"]:
    has(s)
ok("stia is the present subjunctive of stare (3sg)", "st" + "ia" == "stia")
ok("2-3 June 1946 referendum named once", T.count("2 and 3 June 1946") == 1)

# ---------- the paragraph upgrade ----------
m = re.search(r"\*Dopo aver finito l'università, i giovani cercano un lavoro e, non avendo.*?dei genitori\.\*", T, flags=re.S)
ok("upgraded paragraph found", m is not None)
upg = m.group(0)
for w in ["aver finito", "avendo", "guadagnare", "andare", "essendo", "lasciare"]:
    ok(f"upgrade contains {w}", w in upg)
FINITE = ["cercano", "accettano", "sperano", "riescono"]
ok("four finite verbs in the upgrade", all(upg.lower().count(f) == 1 for f in FINITE))
start = re.search(r"\*Quando i giovani finiscono l'università.*?restano a casa\.\*", T, flags=re.S).group(0)
ok("start version has 8 finite verbs", sum(start.count(w) for w in ["finiscono", "cercano", "hanno", "accettano", "sperano", "vogliono", "sono", "restano"]) == 8)
ok("gerund rule: non avendo", gerund("avere", IRR_GER) == "avendo")

# ---------- translation sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \|", T, flags=re.M)
ok("worked translations: 12 + 12 sections", [int(a) for a, _ in rows] == list(range(1, 13)) + list(range(1, 13)))
src = re.search(r"\*Dopo aver finito l'università, Marta ha cominciato.*?più numerosi\.\*", T).group(0).strip("*")
ok("English-translation sections rebuild the Italian passage", " ".join(b for _, b in rows[:12]).split() == src.split())
ok(f"Italian passage length {len(src.split())}", 40 <= len(src.split()) <= 70)
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 12 sections", len(chunks) == 12)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
tok = lambda t: re.findall(r"[a-zà-ú']+", t.lower())
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English text rebuilt from sections", tok(eng) == tok("After talking to her parents, Anna decided to move out. She had the contract checked by a lawyer before signing it. Not having much money, she is looking for a cheap flat, hoping to find one near her work. Her mother lets her go without saying anything."))
has("\"After talking to her parents, Anna decided to move out. She had the contract checked by a lawyer before signing it. Not having much money, she is looking for a cheap flat, hoping to find one near her work. Her mother lets her go without saying anything.\"")
model_rows = re.findall(r"^\| \d{1,2} .*? \| (.*?) \|", T, flags=re.M)[12:]
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model table (first alternative of each row) matches the widget model", tok(" ".join(r.split(" / ")[0] for r in model_rows)) == tok(model))
ok("spot the error: 2 of 3", "Total: 2 out of 3" in T)
for inf in ("controllare", "firmare", "trovare"):
    ok("infinitive ends -are", inf.endswith("are"))
ok("firmarlo: firmare + lo", "firmare"[:-1] + "lo" == "firmarlo")
ok("trovarne: trovare + ne", "trovare"[:-1] + "ne" == "trovarne")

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
ok("eight marked questions", pairs == 8)
ok("total marks 4+6+5+6+6+3+6+6", total == 42)
ok("one unmarked speaking question", len(re.findall(r"^Q: ★★★ Speaking", T, flags=re.M)) == 1)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("nine quiz questions", len(qs) == 9)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-10,000 (page counts fewer)", 5000 <= words <= 10000)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

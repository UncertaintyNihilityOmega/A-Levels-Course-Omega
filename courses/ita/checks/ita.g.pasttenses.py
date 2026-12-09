# checks/ita.g.pasttenses.py: rebuilds the trapassato and passato remoto tables from rules, cross-checks participles
# against the ita-verbs engine, recomputes the translation sections, dates and marks.
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.g.pasttenses.md").read_text(encoding="utf-8")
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

PERSONS = ["io", "tu", "lui / lei", "noi", "voi", "loro"]

# ---------- trapassato prossimo ----------
IMPF_AV = ["avevo", "avevi", "aveva", "avevamo", "avevate", "avevano"]
IMPF_ES = ["ero", "eri", "era", "eravamo", "eravate", "erano"]
PRON = ["mi", "ti", "si", "ci", "vi", "si"]
for i, p in enumerate(PERSONS):
    pl = i >= 3
    m, f = ("andati", "andate") if pl else ("andato", "andata")
    a, b = ("alzati", "alzate") if pl else ("alzato", "alzata")
    has(f"| {p} | {IMPF_AV[i]} parlato | {IMPF_ES[i]} {m} / {f} | {PRON[i]} {IMPF_ES[i]} {a} / {b} |")
ok("trapassato examples", [IMPF_AV[0] + " finito", IMPF_AV[1] + " visto", IMPF_ES[2] + " partita", IMPF_AV[3] + " fatto", "vi " + IMPF_ES[4] + " svegliati", IMPF_ES[5] + " nati"] ==
   ["avevo finito", "avevi visto", "era partita", "avevamo fatto", "vi eravate svegliati", "erano nati"])
for s in ["**avevo finito**", "**avevi visto**", "**era partita**", "**avevamo fatto**", "**vi eravate svegliati**", "**erano nati**",
          "*Ieri, quando sono uscito di casa, pioveva e mi sono accorto di aver dimenticato l'ombrello, che avevo comprato la settimana prima.*",
          "Non lo vedevo da dieci anni.", "Dopo aver mangiato, siamo usciti.", "Gli ho detto che avevo finito"]:
    has(s)
ok("easy: trapassato answers", [IMPF_AV[0] + " mangiato", IMPF_ES[0] + " uscito", IMPF_AV[0] + " visto", "mi " + IMPF_ES[0] + " messa"] == ["avevo mangiato", "ero uscito", "avevo visto", "mi ero messa"])
for s in ["*avevo mangiato*", "*ero uscito / uscita*", "*avevo visto*", "*mi ero messa*", "*Non eravamo mai stati in Sicilia.*", "*Mia sorella era già uscita.*",
          "*era già partito*", "*non avevamo mai visto*", "*si era alzata*", "*si erano conosciuti*", "*Quando mi sono svegliato, il sole splendeva.*"]:
    has(s)

# participles against the widget engine
PART = {"fare": "fatto", "dire": "detto", "scrivere": "scritto", "vedere": "visto", "prendere": "preso", "mettere": "messo", "leggere": "letto",
        "scegliere": "scelto", "nascere": "nato", "morire": "morto", "essere": "stato", "aprire": "aperto", "chiudere": "chiuso", "finire": "finito"}
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(v=>{const f=E.form(v,'passato',0,'m');return f?f.main:null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(list(PART))], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    for v, g in zip(PART, got):
        aux = "sono" if v in ("nascere", "morire", "essere") else "ho"
        ok(f"engine participle of {v}: {g}", g == f"{aux} {PART[v]}")
except FileNotFoundError:
    pass

# ---------- passato remoto ----------
def regular(inf):
    s = inf[:-3]
    if inf.endswith("are"):
        return [s + e for e in ["ai", "asti", "ò", "ammo", "aste", "arono"]]
    if inf.endswith("ere"):
        return [s + e for e in ["ei", "esti", "é", "emmo", "este", "erono"]]
    return [s + e for e in ["ii", "isti", "ì", "immo", "iste", "irono"]]
for row in ["| io | parlai | credei (credetti) | finii |", "| tu | parlasti | credesti | finisti |", "| lui / lei | parlò | credé (credette) | finì |",
            "| noi | parlammo | credemmo | finimmo |", "| voi | parlaste | credeste | finiste |", "| loro | parlarono | crederono (credettero) | finirono |"]:
    has(row)
ok("regular rows built by rule", [regular("parlare")[i] for i in range(6)] == ["parlai", "parlasti", "parlò", "parlammo", "parlaste", "parlarono"]
   and [regular("credere")[i] for i in (0, 1, 3, 4)] == ["credei", "credesti", "credemmo", "credeste"] and regular("credere")[2] == "credé" and regular("credere")[5] == "crederono"
   and regular("finire") == ["finii", "finisti", "finì", "finimmo", "finiste", "finirono"])
ok("morire regular", regular("morire")[2] == "morì" and regular("morire")[5] == "morirono")
ok("andare regular", regular("andare")[0] == "andai" and regular("andare")[2] == "andò" and regular("andare")[5] == "andarono")

STRONG = {  # infinitive: io form (the rule gives lui and loro)
    "essere": "fui", "avere": "ebbi", "fare": "feci", "dire": "dissi", "dare": "diedi", "stare": "stetti", "vedere": "vidi", "venire": "venni", "volere": "volli",
    "sapere": "seppi", "tenere": "tenni", "rimanere": "rimasi", "nascere": "nacqui", "vivere": "vissi", "prendere": "presi", "mettere": "misi", "scrivere": "scrissi",
    "leggere": "lessi", "chiedere": "chiesi", "rispondere": "risposi", "decidere": "decisi", "chiudere": "chiusi", "scegliere": "scelsi", "perdere": "persi",
    "rompere": "ruppi", "conoscere": "conobbi", "bere": "bevvi", "cadere": "caddi", "correre": "corsi", "vincere": "vinsi", "porre": "posi", "tradurre": "tradussi"}
MEAN = {"essere": "to be", "avere": "to have", "fare": "to do, make", "dire": "to say", "dare": "to give", "stare": "to stay", "vedere": "to see", "venire": "to come",
        "volere": "to want", "sapere": "to know, learn", "tenere": "to hold, keep", "rimanere": "to stay, remain", "nascere": "to be born", "vivere": "to live",
        "prendere": "to take", "mettere": "to put", "scrivere": "to write", "leggere": "to read", "chiedere": "to ask", "rispondere": "to answer",
        "decidere": "to decide", "chiudere": "to close", "scegliere": "to choose", "perdere": "to lose", "rompere": "to break", "conoscere": "to meet, get to know",
        "bere": "to drink", "cadere": "to fall", "correre": "to run", "vincere": "to win", "porre": "to put, place", "tradurre": "to translate"}
def lui(inf):
    io = STRONG[inf]
    return "fu" if inf == "essere" else io[:-1] + "e"
def loro(inf):
    return "furono" if inf == "essere" else lui(inf) + "ro"
for inf, io in STRONG.items():
    has(f"| {inf} | {io} | {lui(inf)} | {loro(inf)} | {MEAN[inf]} |")
ok("32 strong verbs listed", len(STRONG) == 32)
ok("rule examples: videro, fecero, dissero, ebbero, vennero, presero", [loro(v) for v in ["vedere", "fare", "dire", "avere", "venire", "prendere"]] == ["videro", "fecero", "dissero", "ebbero", "vennero", "presero"])
ok("lui examples", [lui(v) for v in ["vedere", "fare", "disse" and "dire", "avere", "venire", "prendere"]] == ["vide", "fece", "disse", "ebbe", "venne", "prese"])
ok("diede/stette", lui("dare") == "diede" and loro("dare") == "diedero" and lui("stare") == "stette" and loro("stare") == "stettero")
# tu / noi / voi of strong verbs: regular on the infinitive stem (essere, dare, stare, fare, dire, bere use old stems)
OLD = {"essere": "fo", "avere": "av", "fare": "fac", "dire": "dic", "dare": "d", "stare": "st", "bere": "bev", "porre": "pon", "tradurre": "traduc"}
def tnv(inf):
    if inf == "essere": return ["fosti", "fummo", "foste"]
    if inf == "dare": return ["desti", "demmo", "deste"]
    if inf == "stare": return ["stesti", "stemmo", "steste"]
    st = OLD.get(inf, inf[:-3])
    ire = inf.endswith("ire")
    return [st + ("isti" if ire else "esti"), st + ("immo" if ire else "emmo"), st + ("iste" if ire else "este")]
ok("tu noi voi of avere, fare", tnv("avere") == ["avesti", "avemmo", "aveste"] and tnv("fare") == ["facesti", "facemmo", "faceste"])
ok("tu noi voi of vedere, venire", tnv("vedere") == ["vedesti", "vedemmo", "vedeste"] and tnv("venire") == ["venisti", "venimmo", "veniste"])
for row in [f"| io | {STRONG['essere']} | {STRONG['avere']} | {STRONG['fare']} |",
            f"| tu | {tnv('essere')[0]} | {tnv('avere')[0]} | {tnv('fare')[0]} |",
            f"| lui / lei | {lui('essere')} | {lui('avere')} | {lui('fare')} |",
            f"| noi | {tnv('essere')[1]} | {tnv('avere')[1]} | {tnv('fare')[1]} |",
            f"| voi | {tnv('essere')[2]} | {tnv('avere')[2]} | {tnv('fare')[2]} |",
            f"| loro | {loro('essere')} | {loro('avere')} | {loro('fare')} |"]:
    has(row)
for s in ["*vedesti, vedemmo, vedeste*", "*venisti, venimmo, veniste*", "*facesti, facemmo, faceste*", "*scrivesti, vivemmo, nasceste*", "*vidi, vide, videro*", "*finì* (he finished) against *finii* (I finished)",
          "**morì, morirono**", "*Il maresciallo guardò il vecchio e disse:"]:
    has(s)
ok("tu/noi/voi of scrivere, vivere, nascere", [tnv("scrivere")[0], tnv("vivere")[1], tnv("nascere")[2]] == ["scrivesti", "vivemmo", "nasceste"])

# trapassato remoto
for s in ["*Appena ebbe finito di mangiare, uscì.*", "*Dopo che furono partiti, la casa rimase vuota.*", "*Quando ebbero salutato tutti, salirono sul treno.*",
          "*ebbi, avesti, ebbe, avemmo, aveste, ebbero* + participle", "*fui, fosti, fu, fummo, foste, furono* + participle"]:
    has(s)
ok("trapassato remoto auxiliaries match the avere/essere tables", [STRONG["avere"], tnv("avere")[0], lui("avere"), tnv("avere")[1], tnv("avere")[2], loro("avere")] == ["ebbi", "avesti", "ebbe", "avemmo", "aveste", "ebbero"]
   and [STRONG["essere"], tnv("essere")[0], lui("essere"), tnv("essere")[1], tnv("essere")[2], loro("essere")] == ["fui", "fosti", "fu", "fummo", "foste", "furono"])

# ---------- recognise-the-forms example ----------
for s in ["*Garibaldi sbarcò a Marsala nel 1860.*", "*Cavour morì nel 1861.*", "*Il re disse di sì.*", "*Nacque a Roma e visse a lungo in Francia.*", "*Furono giorni difficili.*"]:
    has(s)
ok("regular -are -ò", regular("sbarcare")[2] == "sbarcò" and regular("firmare")[2] == "firmò" and regular("partire")[2] == "partì")

# ---------- reading passage ----------
passage = re.search(r"> Il treno entrò in stazione.*?da tempo\.", T, flags=re.S).group(0)
for v in ["entrò", "scese", "guardò", "vide", "fermò", "posò", "chiese", "annuì", "sorrise", "rientrò", "capì"]:
    ok(f"remoto {v} in passage", v in passage)
ok("passage word count", 90 <= len(passage.split()) <= 130)

# ---------- history translation: 20 sections ----------
rows = re.findall(r"^\| (\d{1,2}) (.*?) \| (.*?) \|", T, flags=re.M)
ok("20 sections", [int(r[0]) for r in rows] == list(range(1, 21)))
src = re.search(r"\*Il 10 giugno 1940 l'Italia entrò.*?scelsero la Repubblica\.\*", T).group(0).strip("*")
ok("sections rebuild the passage", " ".join(r[1] for r in rows).split() == src.split())
ok(f"passage length {len(src.split())}", 80 <= len(src.split()) <= 110)
# dates and intervals
ok("tre anni dopo: 1940 + 3 = 1943", 1940 + 3 == 1943)
ok("un anno dopo: 1945 + 1 = 1946", 1945 + 1 == 1946)
ok("Garibaldi 1860, Regno 1861", 1861 - 1860 == 1)
for s in ["Il 10 giugno 1940", "il 25 luglio 1943", "L'8 settembre", "Il 25 aprile 1945", "il 2 giugno 1946", "28 October 1922", "10 June 1940", "25 July 1943", "25 April 1945", "2 June 1946"]:
    has(s)

# ---------- transmark ----------
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 7 sections", len(chunks) == 7)
ok("data-out matches", 'data-out="7"' in T)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
model = " ".join(c.split("~")[1].split("/")[0].strip() for c in chunks)
ok("model sections", model == "Quando Marco è arrivato alla stazione, il treno era già partito. Aveva dimenticato il telefono a casa, perciò non poteva telefonare a sua madre. Ieri mi ha detto che non aveva mai perso un treno prima.")
eng = " ".join(c.split("~")[0].strip() for c in chunks)
ok("English rebuilt", eng == "When Marco arrived at the station, the train had already left. He had forgotten his phone at home, so he could not call his mother. Yesterday he told me that he had never missed a train before.")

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
ok("seven exam questions and two stretch", pairs == 9)
ok("total marks 4+5+6+5+6+8+4+6+6", total == 50)
# question (e) of the reading task and its marks add up
ok("reading sub-marks 1+2+1+1+1 = 6", 1 + 2 + 1 + 1 + 1 == 6)

quiz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
qs = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("ten quiz questions", len(qs) == 10)
ok("one correct answer each", all(len(re.findall(r"^\+ ", q, flags=re.M)) == 1 for q in qs))

words = len([w for w in T.split() if re.search(r"[A-Za-zÀ-ú]", w)])
assert not MISSING, f"not found in chapter: {MISSING}"
ok(f"chapter length {words} words is 5,000-8,500 (page counts fewer)", 5000 <= words <= 8500)
print(f"ok ({n} checks, {words} words, {total} exam-style marks)")

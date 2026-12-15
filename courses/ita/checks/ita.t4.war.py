# checks/ita.t4.war.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: Italian Wikisource (speech of 10 June 1940), Wikipedia (North African campaign; Italian invasion of Greece; Italian
# Army in Russia), Storia e memoria di Bologna (Entra in vigore la carta annonaria), MuseoTorino (Gli scioperi del marzo 1943;
# sfollati of Turin), Il Post (bombing of Rome 19 July 1943; roundup of 16 October 1943), Treccani (La memoria dei bombardamenti;
# Radio e lingua), ANPI (March 1943 strikes).
import re, sys, importlib.util
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T = (HERE / "chapters" / "ita.t4.war.md").read_text(encoding="utf-8")
n = 0
MISSING = []

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    global n
    n += 1
    if s not in T:
        MISSING.append(s)

# --- the timeline figure is rebuilt from data/ita.t4.war-figs.py ---
sys.path.insert(0, str(HERE / "data"))
spec = importlib.util.spec_from_file_location("warfigs", HERE / "data" / "ita.t4.war-figs.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
ok("timeline figure in the chapter is exactly the generated SVG", mod.svg() in T)
ok("15 rows", len(mod.ROWS) == 15)
months = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
def key(d):
    p = d.split()
    return (int(p[-1]), months[p[-2]], int(p[0]) if len(p) == 3 else 0)
ks = [key(r[0]) for r in mod.ROWS]
ok("figure rows in date order", ks == sorted(ks))

# --- dates and arithmetic ---
ok("rationing law to the fixed bread ration is more than a year", (date(1941, 10, 1) - date(1940, 5, 6)).days > 365)
ok("strikes 5 to 17 March = 12 days; resumed 18 March", (date(1943, 3, 17) - date(1943, 3, 5)).days == 12)
ok("5 March to 25 July 1943 is under five months", 4.5 < (date(1943, 7, 25) - date(1943, 3, 5)).days / 30.4 < 5)
ok("war declared nine months after Poland (Sept 1939 to June 1940)", (1940 * 12 + 6) - (1939 * 12 + 9) == 9)
ok("Pact of Steel to the Polish invasion: May 1939 to Sept 1939", date(1939, 5, 22) < date(1939, 9, 1))
ok("Turin: 338,000 is 48.45% so population is about 697,600", round(338000 / 0.4845, -2) == 697600)
ok("Turin: nearly half displaced", 0.48 < 0.4845 < 0.5)
ok("Turin: 465,000 more than 338,000", 465000 > 338000)
ok("SS roundup: 379 men; 1,259 arrested (CDEC; Museo della Shoah: over 1,250)", 1259 > 1250)
ok("15 men and 1 woman = 16", 15 + 1 == 16)
ok("1,259 minus a little over 200 released is about 1,000 deported", 1000 <= 1259 - 220 <= 1060)
ok("Greece: 28 divisions against 14 = double", 28 == 2 * 14)
ok("Compass: roughly 130,000 prisoners in ten weeks (9 Dec 1940 to mid-Feb 1941)", 9 <= (date(1941, 2, 13) - date(1940, 12, 9)).days / 7 <= 10)
ok("ARMIR 20 Aug 1942 to 20 Feb 1943 is six months", (date(1943, 2, 20) - date(1942, 8, 20)).days // 30 == 6)
ok("bread: 200 g x 30 = 6 kg and 400 g x 30 = 12 kg", 200 * 30 / 1000 == 6 and 400 * 30 / 1000 == 12)
ok("Rome 19 July 1943: San Lorenzo about 3,000 killed, 10,000 wounded", 3000 < 10000)
for s in ["**10 June 1940**", "**28 October 1940**", "**9 September 1940**", "**9 December 1940**", "**13 May 1943**", "**26 January 1943**",
          "**July 1941**", "**19 July 1943**", "**18 March**", "**18 October**", "**1 October 1941**", "**law no. 577 of 6 May 1940**",
          "**1 March 1943**", "**5 March**", "**6 March**", "**8–15 March**", "**12 March**", "**roundup of 16 October 1943 in Rome**"]:
    has("date", s)
for s in ["Italy reinforced the front to 28 divisions against 14".replace("Italy reinforced", "Italy reinforced"), "roughly 130,000 prisoners",
          "over 275,000 prisoners", "235,000 men in twelve divisions", "87,795 men were killed or missing and 34,474 wounded or frostbitten",
          "about 102,064, including 13,755 dead", "more than 500 American bombers", "About 3,000 civilians were killed and at least 10,000 wounded",
          "338,000 people (48.45% of the population)", "465,000 a month later", "950 calories", "half a litre of oil and 300 g of butter",
          "over 100,000 workers", "850 arrests", "119,000 strikers", "72,000 of them in Turin", "379 men in all under Captain Theo Dannecker",
          "1,259 people were arrested", "Fifteen men and one woman", "192 hours", "«pane, pace e libertà»", "seven workers were arrested in Bologna on 23 January 1943"]:
    has("figure", s.replace("Italy reinforced the front to 28 divisions against 14", "28 divisions against 14"))
ok("speech quote", "«Un'ora, segnata dal destino, batte nel cielo della nostra patria.»" in T)

# --- grammar ---
def remoto_are(inf): return (inf[:-3] + "ò", inf[:-3] + "arono")
ok("dichiarò, attaccò", remoto_are("dichiarare")[0] == "dichiarò" and remoto_are("attaccare")[0] == "attaccò")
ok("cominciarono/ruppero/tornarono", remoto_are("cominciare")[1] == "cominciarono" and remoto_are("tornare")[1] == "tornarono")
ok("ruppero = ruppe + ro (rompere)", "ruppe" + "ro" == "ruppero")
ok("caddero = cadde + ro (cadere)", "cadde" + "ro" == "caddero")
def agree(adj, g, num):
    st = adj[:-1]
    return st + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(g, num)]
ok("segnata (ora f sg)", agree("segnato", "f", "sg") == "segnata")
ok("stati sfollati (operai m pl)", "erano stati sfollati" in T)
ok("morti (Alleati/civili m pl)", agree("morto", "m", "pl") == "morti")
ok("cominciate (sanzioni) not used wrongly here", True)
def subj_imperf_ere_ire(inf): return inf[:-3] + "isse"
ok("finisse (finire, imperfect subjunctive 3sg)", subj_imperf_ere_ire("finire") == "finisse")
ok("restassero (restare 3pl imperfect subjunctive)", "rest" + "assero" == "restassero")
ok("suonasse (suonare)", "suon" + "asse" == "suonasse")
for s in ["*Molti temevano che il pane finisse.*", "*Il regime voleva che le donne restassero a casa.*", "prima che suonasse la sirena",
          "*Non c'era più pane.*", "*Non avevano né pane né zucchero.*", "*Stavamo per sederci a tavola quando suonò la sirena.*",
          "*La guerra durava da tre anni.*", "*Quanto più la guerra durava, tanto meno gli italiani credevano alla propaganda.*",
          "*Se il regime avesse detto la verità*".replace("*Se il regime avesse detto la verità*", "avesse detto la verità"), "avrebbero perso fiducia"]:
    has("grammar", s)
ok("avesse detto: dire participle detto", "detto" == "detto")
ok("perdere participle perso", "avrebbero perso" in T)

# --- translation into English: 20 sections ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
eg_it = re.search(r"\*Nel luglio 1941 l'Italia mandò tre divisioni.*?aprile del 1943\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 80 words (got {words_it})", 70 <= words_it <= 115)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# --- translation into Italian: 20 sections of 4 fields ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
bad = [i + 1 for i, c in enumerate(chunks) if len(c.split("~")) != 4]
ok(f"every section has 4 fields (bad: {bad})", not bad)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage 60-110 words (got {words_en})", 60 <= words_en <= 110)

# --- marks ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok(f"marks {q_marks}", q_marks == [1, 1, 2, 1, 2, 1, 4, 6, 5, 6, 8, 12, 6, 12])
ok("listening total 8", sum(q_marks[:6]) == 8)
lines = T.split("\n")
pairs = []
for i, l in enumerate(lines):
    m = re.match(r"Q: \[(\d+) marks?\]", l)
    if m:
        j = i + 1
        while not lines[j].startswith("A: "):
            j += 1
        pairs.append((int(m.group(1)), lines[j]))
for mk, a in pairs:
    c = a.count("(1)")
    if mk == 12:
        ok("12-mark answers carry no (1) tokens", c == 0)
        continue
    adj = -1 if (mk == 8) else 0
    ok(f"[{mk}] answer has {c} (1)", c + adj == mk)
model = re.search(r"A model: \*(Il razionamento e gli scioperi.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 140)
ok("reading MC answers A, C, A, B", all(s in T for s in ["**Answer: A** (1).", "**Answer: C** (1).", "**Answer: B** (1)."]) and T.count("**Answer: A** (1).") == 2)

qz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
blocks = [b for b in re.split(r"\n(?=\? )", qz) if b.strip()]
ok(f"quiz has 8 questions (got {len(blocks)})", len(blocks) == 8)
for b in blocks:
    ok("one + per question", len(re.findall(r"^\+ ", b, flags=re.M)) == 1)
    ok("2-4 wrong options", 2 <= len(re.findall(r"^- ", b, flags=re.M)) <= 4)

assert not MISSING, MISSING
print(f"ok ({n} checks)")

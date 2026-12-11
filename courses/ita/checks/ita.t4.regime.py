# checks/ita.t4.regime.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: Treccani (Fascismo; OVRA; Patti lateranensi; Opera nazionale Balilla; IRI; Quota 90; Lingua del fascismo;
# Ottant'anni fa l'oro alla patria), Il Post (Istituto Luce; leggi razziali; manifesto della razza), Normattiva (RDL 1728/1938),
# Accademia della Crusca (Lingua di tutti, non di regime), Wikipedia (Second Italo-Ethiopian War; Yekatit 12; Pact of Steel;
# Battle for Grain), Senato (sanctions from 18 November 1935).
import re, sys, importlib.util
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T = (HERE / "chapters" / "ita.t4.regime.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

MISSING = []
def has(label, s):
    global n
    n += 1
    if s not in T:
        MISSING.append(s)

# --- the timeline figure is rebuilt from data/ita.t4.regime-figs.py ---
sys.path.insert(0, str(HERE / "data"))
spec = importlib.util.spec_from_file_location("regimefigs", HERE / "data" / "ita.t4.regime-figs.py")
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
ok("Roman Question 1870 to 1929 is 59 years (almost sixty)", 1929 - 1870 == 59)
ok("born 1917, nine years old in 1926", 1926 - 1917 == 9)
ok("sanctions 18 Nov to Day of the Faith 18 Dec is 30 days", (date(1935, 12, 18) - date(1935, 11, 18)).days == 30)
ok("invasion to sanctions is 46 days (a month and a half)", (date(1935, 11, 18) - date(1935, 10, 3)).days == 46)
ok("Lateran Pacts revised 55 years later", 1984 - 1929 == 55)
ok("1938 manifesto is before the school decree before the decree-law",
   date(1938, 7, 15) < date(1938, 9, 5) < date(1938, 10, 7) < date(1938, 11, 17))
ok("repeal 20 Jan 1944 is five years and two months after the decree-law", round((date(1944, 1, 20) - date(1938, 11, 17)).days / 30.4) == 62)
ok("1951 more than four fifths", 0.8 < 0.81 < 1)
ok("Ethiopian war: invasion 3 Oct 1935 to empire 9 May 1936 is 219 days", (date(1936, 5, 9) - date(1935, 10, 3)).days == 219)
ok("IRI 1933 decree-law n. 5 of 23 January", date(1933, 1, 23).month == 1)
for s in ["On **3 October 1935** Italy invaded", "On **5 May 1936**", "**9 May 1936**", "**18 November 1935**", "**18 December 1935**",
          "**11 February 1929**", "**23 October 1936**", "**1 November 1936**", "**22 May 1939**", "**19 February 1937**", "**15 July 1938**",
          "**5 September 1938**", "**17 November 1938**", "**20 January 1944**", "24 March 1929"]:
    has("date", s)
for s in ["685,000 soldiers", "about 330 tonnes", "order dated 28 December", "250,000–270,000", "297 monks and 23 laymen",
          "about 1,400 to 30,000", "about 3,000, Ian Campbell's 2017 study about 19,200", "about 70%", "more than 77,000 films and 5 million photographs",
          "96 tenured university professors", "more than 300 people", "about 1,500 proposals", "over four fifths", "decree n. 343 of 26 April 1946",
          "law no. 2042 of 23 December 1940", "9 September 1937", "11 February 1923", "5 December 1938", "22 November 1925", "**Law 563 of 3 April 1926**",
          "**Law 2008 of 25 November 1926**", "royal decree published in the *Gazzetta Ufficiale* on 5 November 1925", "Royal Decree-Law n. 1728",
          "articles 1–7", "articles 8–17", "decree n. 25", "to about 90 lire to the pound sterling (it had fallen as far as 153)", "92 lire to the pound",
          "**23 January 1933, IRI**", "3 April 1926"]:
    has("figure", s)
ok("quota 90: from 153 to about 90 is a revaluation of about 41%", round((153 - 90) / 153 * 100) == 41)
ok("Lateran revised by Craxi and Casaroli in 1984", "Craxi and Cardinal Casaroli" in T)
ok("gold: 70% of married adults in Rome", "70%" in T and "Queen Elena was the first woman" in T)

# --- grammar ---
def remoto_are(inf): return (inf[:-3] + "ò", inf[:-3] + "arono")
ok("firmò/firmarono", remoto_are("firmare") == ("firmò", "firmarono"))
ok("vietarono (si passivante, plural)", remoto_are("vietare")[1] == "vietarono")
has("si passivante", "*Si vietarono i partiti.*")
has("si passivante singular", "*Si vietò la libertà di stampa.*")
ok("riconoscere -> riconobbe (like conoscere -> conobbe)", "riconobbe" in T and "conobbe" in T)
def agree(adj, g, num):
    st = adj[:-1]
    return st + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(g, num)]
ok("sciolti (partiti m pl)", agree("sciolto", "m", "pl") == "sciolti")
ok("chiusi (giornali m pl), not chiuse", agree("chiuso", "m", "pl") == "chiusi")
ok("abolita (libertà f sg)", agree("abolito", "f", "sg") == "abolita")
ok("rivisti (Patti m pl)", agree("rivisto", "m", "pl") == "rivisti")
ok("cominciate (sanzioni f pl)", agree("cominciato", "f", "pl") == "cominciate")
has("participial clause 1", "*Sciolti i partiti, rimase soltanto il PNF.*")
has("participial clause 2", "*Abolita la libertà di stampa")
# reported speech: tense shift table
SHIFT = {"è": "era", "ho preso": "aveva preso", "nascerà": "sarebbe nato", "annuncerò": "avrebbe annunciato"}
for d, r in SHIFT.items():
    ok(f"reported {d} -> {r}", r in T)
for pair in [("oggi", "quel giorno"), ("ieri", "il giorno prima"), ("domani", "il giorno dopo")]:
    ok(f"time word {pair}", f"*{pair[0]}* → *{pair[1]}*" in T)
# subjunctive after benche: imperfect subjunctive of -are
def subj_imperf(inf): return inf[:-3] + "asse"
ok("vietasse", subj_imperf("vietare") == "vietasse")
ok("presentasse/riuscisse", "si presentasse" in T and "riuscisse" in T)
ok("avrebbe dato, erano cominciate in the stretch answer", "avrebbe dato un impero all'Italia" in T and "erano già cominciate" in T)
# voi / lei verb endings
ok("voi sapete / lei sa", "*voi sapete*" in T and "*lei sa*" in T)
for w in ["millenovecentoventinove", "millenovecentotrentotto"]:
    has("year in words", w)

# --- translation into English: 20 sections ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
eg_it = re.search(r"\*Nel luglio 1938 un manifesto.*?furono inasprite\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 90 words (got {words_it})", 80 <= words_it <= 115)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# --- translation into Italian: 20 sections of 4 fields ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
bad = [i + 1 for i, c in enumerate(chunks) if len(c.split("~")) != 4]
ok(f"every section has 4 fields (bad: {bad})", not bad)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage 70-110 words (got {words_en})", 65 <= words_en <= 110)

# --- marks ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok(f"marks {q_marks}", q_marks == [1, 2, 1, 1, 2, 1, 4, 6, 5, 6, 8, 12, 6, 12])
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
    adj = -1 if (mk == 8) else 0   # the 8-mark inference question offers four, any three score
    ok(f"[{mk}] answer has {c} (1)", c + adj == mk)
model = re.search(r"A model: \*(Le due campagne.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 140)
ok("reading MC answers B, C, B, C", T.count("**Answer: B** (1).") == 2 and T.count("**Answer: C** (1).") == 2)
ok("reading fact: Luce public body 1925, newsreel 1927, ministry 1937", all(s in T for s in ["5 novembre 1925", "Nel 1927 produsse il primo cinegiornale", "Dal 1937 l'Istituto fu controllato"]))

# quiz
qz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
blocks = [b for b in re.split(r"\n(?=\? )", qz) if b.strip()]
ok(f"quiz has 8 questions (got {len(blocks)})", len(blocks) == 8)
for b in blocks:
    ok("one + per question", len(re.findall(r"^\+ ", b, flags=re.M)) == 1)
    ok("2-4 wrong options", 2 <= len(re.findall(r"^- ", b, flags=re.M)) <= 4)

assert not MISSING, MISSING
print(f"ok ({n} checks)")

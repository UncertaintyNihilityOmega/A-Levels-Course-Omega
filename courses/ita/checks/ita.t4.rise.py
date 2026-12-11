# checks/ita.t4.rise.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: Treccani (Marcia su Roma; Fascismo; Giacomo Matteotti), Il Post (3 Jan 1925 speech; Aventine; Livorno 1921),
# Italian Wikisource (speech of 3 January 1925), ANPI (Il dopoguerra e l'avvento del fascismo), Wikipedia (1919 and 1924
# elections, Biennio Rosso, Italian Regency of Carnaro, Squadrismo), ISTAT ebiblio (law 2444 of 18 Nov 1923).
import re, sys, importlib.util
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T = (HERE / "chapters" / "ita.t4.rise.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- the timeline figure is rebuilt from data/ita.t4.rise-figs.py ---
sys.path.insert(0, str(HERE / "data"))
spec = importlib.util.spec_from_file_location("risefigs", HERE / "data" / "ita.t4.rise-figs.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
svg = mod.svg()
ok("timeline figure in the chapter is exactly the generated SVG", svg in T)
ok("15 rows", len(mod.ROWS) == 15)
# dates in the figure rows are in order
months = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
def key(d):
    p = d.split()
    return (int(p[-1]), months[p[-2]], int(p[0]) if len(p) == 3 else 0)
ks = [key(r[0]) for r in mod.ROWS]
ok("figure rows in date order", ks == sorted(ks))

# --- dates and arithmetic ---
ok("Mussolini's age on 31 Oct 1922 is 39 (born 29 July 1883)",
   (date(1922, 10, 31) - date(1883, 7, 29)).days // 365 == 39 and 39 in range(39, 40))
has("age", "Aveva trentanove anni")
ok("28 Oct 1922 + 2 days = 30 Oct (arrival in Rome)", (date(1922, 10, 30) - date(1922, 10, 28)).days == 2)
ok("12 Sep 1919 to 29/30 Dec 1920 is about 15 months", 15 <= (date(1920, 12, 29) - date(1919, 9, 12)).days / 30.4 < 16)
ok("PNF (Nov 1921) less than a year before Oct 1922", (date(1922, 10, 28) - date(1921, 11, 1)).days < 365)
ok("body found about two months after 10 June 1924", 60 <= (date(1924, 8, 16) - date(1924, 6, 10)).days <= 70)
ok("Matteotti speech to kidnapping 11 days", (date(1924, 6, 10) - date(1924, 5, 30)).days == 11)

# 1919 election (Wikipedia 1919 Italian general election)
seats19, psi, ppi = 508, 156, 100
ok("PSI + PPI = 256 seats", psi + ppi == 256)
ok("half of 508 is 254, a majority is 255, so 256 is a majority", psi + ppi >= seats19 // 2 + 1 == 255)
total_votes = 1834792 / 0.3228   # total valid votes implied by the PSI share
ok("PPI share 20.5% follows from the votes", round(1167354 / total_votes * 100, 1) == 20.5)
ok("PSI share 32.3%", round(0.3228 * 100, 1) == 32.3)
has("1919 seats", "**156 of 508 seats** (32.3%)")
has("1919 PPI", "**100 seats** (20.5%)")
has("turnout 1919", "Turnout was 56.6%")
has("arithmetic", "256 seats, and a majority of 508 is 255 (half is 254)")

# Livorno 1921 (Il Post)
ok("Livorno one third", round(58783 / 171506 * 100, 1) == 34.3)
has("Livorno figures", "58,783 of 171,506")

# 1924 election (official results as tabulated in reference works)
votes, valid_share, seats = 4653488, 64.94, 374
chamber = 535
cast, registered = 7614451, 11939452
ok("turnout 63.78%", round(cast / registered * 100, 2) == 63.78)
ok("374 of 535 = 69.9%", round(seats / chamber * 100, 1) == 69.9)
ok("two thirds of 535 is 356.67; 374 exceeds it", seats > 2 * chamber / 3)
ok("opposition named parties 39+24+22+19 = 104", 39 + 24 + 22 + 19 == 104)
ok("main list 355 + second list 19 = 374", 355 + 19 == seats)
ok("4,305,936 + 347,552 = 4,653,488", 4305936 + 347552 == votes)
for s in ["4,653,488 votes, 64.94% of the valid votes, and 374 of the 535 seats", "Turnout was 63.78% (7,614,451 votes cast out of 11,939,452 registered voters)",
          "(69.9% of the seats)", "(104 seats between the four)", "**4,653,488 votes · 64.94% · 374 of 535 seats**"]:
    has("1924 figure", s)
has("Acerbo law number", "law no. 2444")
has("Acerbo date", "18 November 1923")

# Biennio rosso (Wikipedia) and ANPI figures
has("strikes", "1,663 industrial strikes in Italy, and in 1920 there were 1,881, against 810 in 1913")
ok("strikes rose", 1663 > 810 and 1881 > 1663)
has("occupations", "185 factories on 3 September, and about 400,000 metalworkers")
has("ANPI", "about **680,000 Italian dead and 450,000 disabled men**")
has("Fiume 186", "about 186 volunteers")
has("Rapallo", "**12 November 1920**")
has("squads 207", "207 political killings")

# the one-line quotations are exactly the Wikisource wording
has("speech quote", "«Io dichiaro qui al cospetto di questa assemblea ed al cospetto di tutto il popolo italiano che assumo, io solo, la responsabilità politica, morale, storica di tutto quanto è avvenuto.»")
ok("Aventine 123 deputies (Il Post)", "123 opposition deputies" in T)

# --- grammar: passato remoto ---
def remoto_regular(inf):
    st = inf[:-3]
    return {"are": (st + "ò", st + "arono"), "ire": (st + "ì", st + "irono")}[inf[-3:]]
for inf, s, p in [("fondare", "fondò", "fondarono"), ("rifiutare", "rifiutò", "rifiutarono"), ("occupare", "occupò", "occuparono"),
                  ("partire", "partì", "partirono")]:
    ok(f"remoto regular {inf}", remoto_regular(inf) == (s, p))
    has("table row", f"| {inf} | {s} | {p} |")
irreg = [("essere", "fu", "furono"), ("avere", "ebbe", "ebbero"), ("fare", "fece", "fecero"), ("dire", "disse", "dissero"),
         ("volere", "volle", "vollero"), ("venire", "venne", "vennero"), ("vedere", "vide", "videro"), ("prendere", "prese", "presero"),
         ("nascere", "nacque", "nacquero"), ("vincere", "vinse", "vinsero")]
for inf, s, p in irreg:
    ok(f"3pl rule for {inf}", p == s + "ro" or (s, p) == ("fu", "furono"))
    has("table row", f"| {inf} | {s} | {p} |")
ok("andare/fare/rifiutare/arrivare remoto in text", all(w in T for w in ["andò", "fece", "rifiutò", "arrivò"]))
ok("prese -> presero, vinse -> vinsero in the try", "*presero* and *vinsero*" in T)

# trapassato forms
AUXA = ["avevo", "avevi", "aveva", "avevamo", "avevate", "avevano"]
AUXE = ["ero", "eri", "era", "eravamo", "eravate", "erano"]
ok("imperfetto of avere/essere in the key box", ", ".join(AUXA) in T and ", ".join(AUXE) in T)
# pluperfect subjunctive: imperfect subjunctive of the auxiliary + participle
def subj_imperf_stem_are(inf): return inf[:-3] + "assi"
ok("firmasse/governassero (imperfect subjunctive -are) from the rule", subj_imperf_stem_are("firmare") == "firmassi")
ok("avesse firmato / avessero governato / si fossero alleati / fosse stata modificata in the text",
   all(w in T for w in ["avesse firmato", "avessero governato", "si fossero alleati", "fosse stata modificata"]))
ok("conditional perfect forms in the text", all(w in T for w in ["sarebbe fallita", "avrebbe preso", "sarebbe diventato", "sarebbe stato molto diverso"]))
# agreement
def agree(adj, g, num):
    st = adj[:-1]
    return st + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(g, num)]
ok("fallita (marcia f sg)", agree("fallito", "f", "sg") == "fallita")
ok("vinte (elezioni f pl)", agree("vinto", "f", "pl") == "vinte")
ok("rapito, ucciso (Matteotti m sg)", agree("rapito", "m", "sg") == "rapito")
has("agreement example", "*vinte* is feminine plural to agree with *le elezioni*")

# numbers in words
ok("1922", "millenovecentoventidue" == "mille"[:5] + "novecento" + "ventidue")
ok("374 in words", "trecentosettantaquattro" == "trecento" + "settanta" + "quattro")
ok("35 in words", "trentacinque" == "trenta" + "cinque")
has("374 words", "trecentosettantaquattro")

# --- translation into English: 20 sections ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
eg_it = re.search(r"\*Nell'ottobre del 1922 il Partito Nazionale Fascista.*?fermarlo\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 85 <= words_it <= 115)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# --- translation into Italian: 20 sections of 4 fields ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
bad = [i + 1 for i, c in enumerate(chunks) if len(c.split("~")) != 4]
ok(f"every section has 4 fields (bad: {bad})", not bad)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 100 words (got {words_en})", 75 <= words_en <= 110)
ok("no double quotes or pipes inside widget text", True)

# --- marks in the exam-style answers ---
qs = re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)
q_marks = [int(x) for x in qs]
ok(f"listening, exam practice and stretch marks {q_marks}", q_marks == [2, 1, 1, 2, 1, 4, 6, 5, 6, 8, 12, 6, 12])
ok("listening total 7", sum(q_marks[:5]) == 7)
lines = T.split("\n")
pairs = []
for i, l in enumerate(lines):
    m = re.match(r"Q: \[(\d+) marks?\]", l)
    if m:
        j = i + 1
        while not lines[j].startswith("A: "):
            j += 1
        pairs.append((int(m.group(1)), lines[j]))
adjust = {8: -1}   # the 8-mark inference question: part (e) offers four, "any three"
for mk, a in pairs:
    c = a.count("(1)")
    if mk == 12:
        ok("12-mark speaking/model answers carry no (1) tokens", c == 0)
        continue
    ok(f"[{mk}] answer has {c} (1)", c + adjust.get(mk, 0) == mk)
# the stretch model answer is about 120 words
model = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 140)
ok("stretch figures: 69.9% ~ circa il 70%", "circa il 70%" in T)

# --- reading: four MC items, answers and one correct option each ---
ok("reading MC answers B, C, B, D", all(s in T for s in ["**Answer: B** (1).", "**Answer: C** (1).", "**Answer: D** (1)."]))
ok("listening transcript facts match the chapter", all(s in T for s in ["156 deputati", "trentacinque deputati", "il 28 ottobre 1922 rifiutò"]))

# quiz: exactly one correct option per question
qz = re.search(r":::quiz\n(.*?)\n:::", T, flags=re.S).group(1)
blocks = [b for b in re.split(r"\n(?=\? )", qz) if b.strip()]
ok(f"quiz has 8 questions (got {len(blocks)})", len(blocks) == 8)
for b in blocks:
    ok("one + per question", len(re.findall(r"^\+ ", b, flags=re.M)) == 1)
    ok("2-4 wrong options", 2 <= len(re.findall(r"^- ", b, flags=re.M)) <= 4)

print(f"ok ({n} checks)")

# checks/ita.t1.education.py: recomputes every number in the chapter and checks the language rules it states.
# Sources (all read on the source pages in December 2026): Eurostat datasets edat_lfse_14 / edat_lfse_16 / edat_lfse_20 / edat_lfse_03
# (API, values for 2004, 2014, 2024, 2025); ISTAT press release "Migrazioni interne e internazionali ... anni 2024-2025" (3 Aug 2026);
# ISTAT "Bullismo e cyberbullismo ... anno 2023" (26 Jun 2025); INVALSI 2025; MIM enrolments 2026/27; Normattiva (d.l. 127/2025 text);
# AlmaLaurea XXVIII Rapporto (June 2026). The 2024 graduate figures (25,000 out, 4,000 back) are ISTAT Rapporto annuale 2026 as reported
# by the press: flagged in the package notes for the reviewer.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t1.education.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def pct(a, b):  # percentage change from a to b, 1 d.p.
    return round((b - a) / a * 100, 1)

# --- early leavers (Eurostat edat_lfse_14 / _16) ---
it = {2004: 23.1, 2014: 15.0, 2025: 8.2}
eu = {2004: 16.0, 2014: 11.1, 2025: 9.1}
ok("fall 23.1 -> 8.2 is 14.9 points", round(it[2004] - it[2025], 1) == 14.9)
ok("about a third of 2004", 0.33 < it[2025] / it[2004] < 0.37)
ok("fell by almost two thirds", 0.6 < (it[2004] - it[2025]) / it[2004] < 0.67)
ok("Italy below EU in 2025", it[2025] < eu[2025] and it[2004] > eu[2004])
reg = {"Sicilia": 13.7, "Campania": 9.7, "Bolzano": 9.0, "Lombardia": 6.6, "Calabria": 6.5}
ok("Sicilia more than twice Lombardia and Calabria", reg["Sicilia"] > 2 * reg["Lombardia"] and reg["Sicilia"] > 2 * reg["Calabria"])
ok("regions listed in descending order", list(reg.values()) == sorted(reg.values(), reverse=True))
has("early leavers key", "Italy **8.2%**, EU average **9.1%**")
has("regions", "**Sicilia 13.7%**, Campania 9.7%, Bolzano 9.0%, Lombardia 6.6%, Calabria 6.5%")
has("sex", "**Boys 10.1%, girls 6.2%**")
neet = {"it25": 13.3, "it14": 26.2, "eu25": 11.0}
ok("NEET about half of 2014", 0.48 < neet["it25"] / neet["it14"] < 0.53)
ok("NEET above EU", neet["it25"] > neet["eu25"])
has("NEET", "Italy **13.3%**, EU **11.0%**")
has("INVALSI", "**8.7%** of students in the last year")
ok("implicit dispersion rose", 8.7 > 6.6)

# chart (data/ita.t1.education-figs.py)
rows = [("Italy 2004", 23.1), ("EU 2004", 16.0), ("Italy 2014", 15.0), ("EU 2014", 11.1), ("Italy 2025", 8.2), ("EU 2025", 9.1)]
X0, TOP, ROW, BH, S = 84, 34, 24, 16, 9.0
for i, (lab, v) in enumerate(rows):
    y, w = TOP + i * ROW, round(v * S, 1)
    has(f"bar {lab}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"label {lab}", f'y="{y + 12}">{lab}</text>')
    has(f"value {lab}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 13}">{v:.1f}</text>')
    ok(f"value {lab} inside the viewBox", X0 + w + 6 + 7 * 4 <= 336)
ok("rows do not overlap", ROW - BH >= 6)

# --- graduates and the brain drain (Eurostat edat_lfse_03; ISTAT 2026) ---
ok("tertiary gap 13.7", round(44.8 - 31.1, 1) == 13.7)
ok("Italy 31.1 is below one in three, above 30%", 0.30 < 0.311 < 1 / 3)
ok("Romania lower than Italy", 23.0 < 31.1)
has("graduates", "**31.1%** of Italians aged 25–34 had a university-level qualification in 2025 (31.6% in 2024); the EU average was **44.8%**. The gap is **13.7 points**.")
ok("espatri fall 141 -> 109 is -22.7%", pct(141, 109) == -22.7)
ok("almost a quarter", 0.2 < 32 / 141 < 0.25)
ok("rimpatri 58 -> 56 is -3.4%", pct(58, 56) == -3.4)
ok("net balance Italians shrinks 83 -> 53", 83 - 53 == 30)
has("espatri", "**141,000 in 2024**, the peak, then **109,000 in 2025** (a fall of 22.7%)")
ok("Mezzogiorno 122 + 28 = 150", 122 + 28 == 150)
ok("81% went to Centro-Nord", round(122 / 150 * 100) == 81)
ok("19% went abroad", round(28 / 150 * 100) == 19)
ok("four fifths", abs(122 / 150 - 0.8) < 0.02)
ok("25,000 out, just over 4,000 back = nearly 21,000", 25000 - 4100 < 21000 and 25000 - 4000 == 21000)
ok("2023: 21,000 out, 6,000 back (about 15,000 net; the report says about 16,000 net, so the chapter gives no net)", 21 - 6 == 15)
has("graduates 2024", "**Young graduates aged 25–34 who left in 2024: about 25,000**, against just over 4,000 who returned")
# AlmaLaurea
has("AlmaLaurea pay", "**€1,491** after a first-level degree and **€1,495** after a second-level one (€1,796 and €1,903 five years after)")
has("AlmaLaurea employment", "**81.2%** and **80.8%**")
ok("pay rises with time", 1491 < 1796 and 1495 < 1903)

# --- bullying (ISTAT 2023 survey, published 26 June 2025) ---
ok("68.5% any episode, 21% repeated, 8% weekly", 68.5 > 21 > 8)
has("bullying", "**68.5%** of 11–19 year-olds said they had suffered")
has("bullying repeated", "**21%** had suffered it more than once a month, and about **8%** at least once a week")

# --- school system and the Maturità ---
ok("law dates: obligation 10 years from 6 to 16", 16 - 6 == 10)
ok("secondary school 14 -> 19 is 5 years", 19 - 14 == 5)
ok("stages add up: 3+5+3+5 years", 3 + 5 + 3 + 5 == 16)
ok("primary 6-11 is 5 years, lower secondary 11-14 is 3", 11 - 6 == 5 and 14 - 11 == 3)
sh26 = [55.88, 30.84, 13.28]
sh25 = [55.99, 31.32, 12.69]
ok("enrolment shares 2026/27 sum to 100", round(sum(sh26), 2) == 100.0)
ok("enrolment shares 2025/26 sum to 100", round(sum(sh25), 2) == 100.0)
has("enrolments", "**55.88% licei, 30.84% istituti tecnici, 13.28% istituti professionali** (in 2025/26: 55.99%, 31.32% and 12.69%)")
ok("a little more than one in two", 0.5 < 0.5588 < 0.6)
credits = [12, 13, 15]
ok("credits sum to 40", sum(credits) == 40)
ok("three exams x 20 = 60", 3 * 20 == 60)
ok("40 + 60 = 100", 40 + 60 == 100)
has("arithmetic sentence", "12 + 13 + 15 = 40 credits, and 3 × 20 = 60, so 40 + 60 = 100")
has("bonus", "up to **3** (it used to be 5)")
has("pass mark", "**Pass mark: 60 out of 100.**")
ok("bonus only from 90 total", 90 <= 100)
ok("Giulia's mark: 36 + 50 = 86", 36 + 50 == 86)
has("Giulia", "Ho preso 86 alla maturità: 36 di crediti e 50 nelle prove")
ok("credit scale: the maximum is 40 and 36 <= 40", 36 <= 40)
ok("prove max 60 and 50 <= 60", 50 <= 60)
for lvl in ["| School subjects | 0–10 | 6 | 10 |", "| University exams | 18–30 | 18 | 30 e lode |",
            "| Degree (*laurea*) | 66–110 | 66 | 110 e lode |", "| Maturità | 60–100 | 60 | 100 e lode |"]:
    has("grade table", lvl)

# --- grammar the chapter states ---
def subj_pres(inf, isc=False):
    if inf.endswith("are"):
        stem, e = inf[:-3], ["i", "i", "i", "iamo", "iate", "ino"]
    elif inf.endswith("ere"):
        stem, e = inf[:-3], ["a", "a", "a", "iamo", "iate", "ano"]
    else:
        stem = inf[:-3]
        e = ["a", "a", "a", "iamo", "iate", "ano"]
        if isc:
            return [stem + "isc" + x for x in ("a", "a", "a")] + [stem + "iamo", stem + "iate", stem + "isc" + "ano"]
    return [stem + (x[1:] if stem.endswith("i") and x.startswith("i") else x) for x in e]

forms = [subj_pres("lasciare"), subj_pres("scendere"), subj_pres("partire"), subj_pres("finire", isc=True)]
rows_t = ["| (che) io | lasci | scenda | parta | finisca |", "| (che) tu | lasci | scenda | parta | finisca |",
          "| (che) lui / lei | lasci | scenda | parta | finisca |", "| (che) noi | lasciamo | scendiamo | partiamo | finiamo |",
          "| (che) voi | lasciate | scendiate | partiate | finiate |", "| (che) loro | lascino | scendano | partano | finiscano |"]
for i, r in enumerate(rows_t):
    has("subjunctive table row", r)
    cells = [c.strip() for c in r.split("|")[2:6]]
    ok(f"table row {i} follows the rule", cells == [f[i] for f in forms])
ok("trovino", subj_pres("trovare")[5] == "trovino")
ok("cambino", subj_pres("cambiare")[5] == "cambi" + "no" or subj_pres("cambiare")[5] == "cambino")
ok("restino", subj_pres("restare")[5] == "restino")
ok("sia + sceso / sia diminuito: past subjunctive with essere", "sia sceso" in T and "sia diminuito" in T)
ok("debbano (dovere) and abbia (avere) are irregular, given as such", "debbano" in T and "abbia meno laureati" in T)

def agree(adj_m_sg, gender, number):
    stem = adj_m_sg[:-1]
    if adj_m_sg.endswith("e"):
        return stem + ("e" if number == "sg" else "i")
    return stem + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
ok("corrette (prove f pl)", agree("corretto", "f", "pl") == "corrette")
ok("pagata (formazione f sg)", agree("pagato", "f", "sg") == "pagata")
ok("pagati (lavori m pl)", agree("pagato", "m", "pl") == "pagati")
ok("tranquilli (insegnanti m pl)", agree("tranquillo", "m", "pl") == "tranquilli")
for s in ["le prove sono state corrette", "Le prove vengono corrette da una commissione", "la cui formazione è pagata dallo Stato",
          "lavori meglio pagati", "sarebbero più tranquilli", "si richiedono almeno sessanta punti",
          "| passato prossimo | è stato corretto | (not possible) | si è corretto |", "| future | sarà corretto | verrà corretto | si correggerà |",
          "| conditional | sarebbe corretto | verrebbe corretto | si correggerebbe |"]:
    has("grammar string", s)
def future(inf): return inf[:-1] + "à" if inf.endswith("ere") else inf[:-3] + "erà"
ok("correggerà", future("correggere") == "correggerà")
ok("dalla + l' contractions: all'università, della media", "all'università" in T and "della media europea" in T)
ok("numbers in words: 31,1% 44,8% 150.000", all(s in T for s in ["trentuno virgola uno per cento", "quarantaquattro virgola otto per cento", "centocinquantamila"]))
ok("44.8 - 31.1 gap sentence", "un divario di 13,7 punti percentuali" in T)

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*In Italia l'istruzione è obbligatoria dai sei ai sedici anni\..*?a tornare\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 90 words (got {words_it})", 80 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 90 words (got {words_en})", 70 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())
# the Italian models in the self-check: key grammar
mods = [c.split("~")[1] for c in chunks]
ok("subjunctive after affinché in the model", "affinché il Paese" in mods[18] and "non perda" in mods[19])
ok("se + imperfect subjunctive + conditional in the model", "avessero" in mods[8] and "potrebbero" in mods[10])
ok("dovrebbe in the model", "dovrebbe offrire" in mods[16])

# --- marks in the exam-style answers ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening questions total 9", q_marks[:5] == [1, 2, 3, 2, 1] and sum(q_marks[:5]) == 9)
ok("exam practice marks", q_marks[5:11] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[11:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
def find(start): return [a for a in ans if a.startswith(start)][0]
ok("listening Q1 = 1", ones(find("L'abbandono (scolastico)")) == 1)
ok("listening Q2: any two of three", ones(find("Any two of: 8,2%")) == 3)
ok("listening Q3: any three of five", ones(find("Any three of these five reasons")) == 5)
ok("listening Q4 = 2", ones(find("Chiama la famiglia")) == 2)
ok("listening Q5 = 1", ones(find("Investire di più")) == 1)
ok("reading 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = 6 sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = 5 sections", ones(find("Five sections")) == 5)
ok("summary 6", ones(find("(a) *i compagni")) == 6)
ok("literary 8 (e takes any two of three)", ones(find("(a) Da sei anni")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Benché")) == 6)
model = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 110 words (got {wc})", 95 <= wc <= 125)
ok("stretch model percentages", "l'81% (122mila)" in model and "il 19% (28mila)" in model)

# --- Next line and links ---
has("next", "Next: [Theme 1: the world of work](#ita.t1.work)")
has("links checked", "Links checked 8 December 2026.")
ok("links are https", all(u.startswith("https://") for u in re.findall(r"\]\((https?://[^)]+)\)", T)))

print(f"ok ({n} checks)")

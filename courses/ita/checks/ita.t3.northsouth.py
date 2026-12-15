# checks/ita.t3.northsouth.py: recomputes every number in the chapter and checks the language rules it states.
# Sources (all read in December 2026): ISTAT, Conti economici territoriali 2022-2024 (22 Dec 2025);
# ISTAT, Stima preliminare del Pil e dell'occupazione territoriale, anno 2025 (26 Jun 2026);
# ISTAT, Migrazioni interne e internazionali 2024-2025 (3 Aug 2026); ISTAT, Indicatori demografici 2025 (Mar 2026);
# ISTAT, Il mercato del lavoro IV trim. 2025 (12 Mar 2026); ISTAT BES 2026 (20-64 employment 54.2 / 75.3; Italy 67.6);
# ISTAT, Livelli di istruzione e ritorni occupazionali 2025; ISTAT annual report 2026 (NEET 20.2 / 8.7, Italy 13.3);
# ISTAT, I flussi turistici anno 2024 (9 Mar 2026); SVIMEZ Rapporto 2026 (10 Nov 2026, via Avvenire and L'Espresso);
# Comune di Torino statistics office (719,300 in 1951; 1,167,968 in 1971); law 646/1950; Corte costituzionale sentenza 192/2024.
import re
from math import log, ceil
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t3.northsouth.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def near(label, got, want, tol):
    ok(f"{label}: computed {got}, chapter says {want}", abs(got - want) <= tol)

# --- statistical areas ---
areas = {"Nord-ovest": 4, "Nord-est": 4, "Centro": 4, "Sud": 6, "Isole": 2}
ok("20 regions", sum(areas.values()) == 20)
for r in ["Piemonte, Valle d'Aosta, Lombardia, Liguria", "Trentino-Alto Adige, Veneto, Friuli-Venezia Giulia, Emilia-Romagna",
          "Toscana, Umbria, Marche, Lazio", "Abruzzo, Molise, Campania, Puglia, Basilicata, Calabria", "Sicilia, Sardegna"]:
    has("region row", r)
    ok("count of regions in row", len(r.split(",")) in areas.values())

# --- GDP per head 2024 ---
gdp = {"Nord-ovest": 46.1, "Nord-est": 43.6, "Centro": 40.0, "Mezzogiorno": 24.8}
near("ratio Centro-Nord / Mezzogiorno = 1.75 (gap 18.7)", (gdp["Mezzogiorno"] + 18.7) / gdp["Mezzogiorno"], 1.75, 0.01)
near("quasi il doppio: 46.1/24.8", gdp["Nord-ovest"] / gdp["Mezzogiorno"], 1.86, 0.005)
ok("quasi il doppio (1.8 to 2)", 1.8 < gdp["Nord-ovest"] / gdp["Mezzogiorno"] < 2)
near("circa la metà: 24.8/46.1", gdp["Mezzogiorno"] / gdp["Nord-ovest"], 0.54, 0.005)
ok("a little under 70%: 17.8/25.9", 0.65 < 17.8 / 25.9 < 0.70)
near("Abruzzo / Calabria", 32.1 / 21.7, 1.48, 0.005)
ok("almost half as high again", 1.4 < 32.1 / 21.7 < 1.5)
near("Bolzano / Calabria factor 2.8", 61.6 / 21.7, 2.8, 0.05)
ok("Bolzano highest, Calabria lowest", 61.6 > max(gdp.values()) and 21.7 < gdp["Mezzogiorno"])
for s in ["**46,100 euro**, Nord-est **43,600**, Centro **40,000**, Mezzogiorno **24,800**", "**1.75 times**", "**18,700 euro**", "(32,100)" if False else "(**32,100**)"]:
    has("GDP key box", s)

# figure 1 (data/ita.t3.northsouth-figs.py): bar widths follow values
X0, TOP, ROW, BH, SC = 92, 40, 30, 20, 4.4
for i, (name, v) in enumerate(gdp.items()):
    y, w = TOP + i * ROW, round(v * SC, 1)
    has(f"fig1 bar {name}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"fig1 label {name}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 15}">{v:.1f}</text>')
    ok(f"fig1 label {name} inside viewBox", X0 + w + 6 + 7 * len(f"{v:.1f}") <= 336)

# --- rates, figure 2 ---
emp_m, emp_n, neet_m, neet_n, esl_m, esl_n = 54.2, 75.3, 20.2, 8.7, 10.1, 6.9
near("employment gap 21.1 points", emp_n - emp_m, 21.1, 1e-9)
has("gap in text", "**21.1 percentage points**")
ok("NEET more than double", neet_m / neet_n > 2)
near("early leavers fell 2.3 points: 12.4 in 2024", esl_m + 2.3, 12.4, 1e-9)
ok("Mezzogiorno early-leaver rate above Centro 7.7 and Nord 6.9 and Italy 8.2", esl_m > 7.7 > esl_n and esl_m > 8.2)
X0b, SC2, y = 84, 2.5, 34
for title, bars in [("Employment rate, ages 20–64 (2025)", [("Mezzogiorno", emp_m), ("Nord", emp_n)]),
                    ("NEET, ages 15–29 (ISTAT annual report 2026)", [("Mezzogiorno", neet_m), ("Nord", neet_n)]),
                    ("Early school leavers, 18–24 (2025)", [("Mezzogiorno", esl_m), ("Nord", esl_n)])]:
    has("fig2 title", f'y="{y + 11}">{title}</text>')
    y += 20
    for name, v in bars:
        w = round(v * SC2, 1)
        has(f"fig2 bar {name} {v}", f'x="{X0b}" y="{y}" width="{w}" height="18"')
        has(f"fig2 label {v}", f'<text class="tl" x="{round(X0b + w + 6, 1)}" y="{y + 14}">{v:.1f}%</text>')
        ok("fig2 label inside viewBox", X0b + w + 6 + 7 * len(f"{v:.1f}%") <= 336)
        y += 24
    y += 20
for s in ["**54.2%**", "**75.3%**", "67.6%", "62.5%", "**40.7% in the South**", "**20.2%**", "**8.7%**", "13.3%", "**10.1%**", "Centro 7.7%", "Nord 6.9%", "Italy 8.2%"]:
    has("work and school box", s)

# --- health and population (ISTAT 2025) ---
near("life expectancy gap men Campania/Trentino", 82.8 - 80.1, 2.7, 1e-9)
near("life expectancy gap women Campania/Trentino", 86.8 - 84.1, 2.7, 1e-9)
ok("Mezzogiorno below North for both sexes", 80.8 < 82.3 and 84.9 < 86.2)
ok("fertility Mezzogiorno 1.16 vs Nord 1.15", 1.16 > 1.15 and abs(1.16 - 1.15) < 0.02)
has("life expectancy", "Mezzogiorno 80.8 and 84.9; Nord 82.3 and 86.2")
has("Campania lowest", "the lowest is Campania (80.1 and 84.1), 2.7 years below the highest for both sexes")
has("fertility", "Mezzogiorno **1.16**, Nord 1.15, Centro 1.07")

# --- growth and catching up (ISTAT 26 Jun 2026; SVIMEZ 10 Nov 2026) ---
ok("Mezzogiorno employed +1.5 ahead of Centro 1.1, NO 0.9, NE 0.8", 1.5 > 1.1 > 0.9 > 0.8)
f = 1.095 / 1.066
near("relative growth factor", f, 1.0272, 0.0001)
r0 = 1 / 1.75
near("ratio after 4 years", r0 * f, 0.587, 0.001)
near("1 / that ratio = 1.70", 1 / (r0 * f), 1.70, 0.005)
years = log(1.75) / log(f) * 4
ok(f"about 83 years exactly, so 21 steps of four years (got {years:.1f})", round(years) == 83 and ceil(years / 4) == 21)
ok("1.0272 to the 21st is about 1.75 (21 x 4 = 84 years)", abs(1.0272 ** 21 - 1.75) < 0.02)
has("example numbers", "1.095 ÷ 1.066 = 1.0272")
has("example 0.587", "0.571 × 1.0272 = 0.587, a ratio of 1.70")
has("example 21 steps", "after 21 steps (21 × 4 = 84 years) it reaches about 1.75")
has("more than eighty years", "più di ottant'anni")
ok("568,000 and 70,000: share of the 25-34s about 12 per cent (SVIMEZ 2026, executive summary p. 27)", round(70 / 568 * 100) == 12)

# --- internal migration (ISTAT, 3 Aug 2026) ---
ok("112,000 - 67,000 = 45,000", 112_000 - 67_000 == 45_000)
ok("122,000 + 28,000 = 150,000", 122_000 + 28_000 == 150_000)
near("1,385,000 +5.1% = 1,455,000", 1_385_000 * 1.051, 1_455_000, 1_000)
ok("179,000 = the wrong sum in the quiz", 112_000 + 67_000 == 179_000)
ok("67,000 up 6.3%: about 63,000 in 2024", 62_000 < 67_000 / 1.063 < 64_000)
ok("flow to the Centro-Nord down 1.6%: about 114,000 in 2024", 113_000 < 112_000 / 0.984 < 115_000)
ok("Campania + Sicilia + Puglia", abs(29 + 23.6 + 17.7 - 70.3) < 1e-9)
for s in ["1,455,000 in 2025, 5.1% more than the 1,385,000 of 2024", "about **112,000**", "about **67,000**", "about **45,000** residents",
          "Nord-est +1.6, Nord-ovest +1.3, Centro +0.5, Sud −2.6, Isole −1.8", "Basilicata (−5.5)", "Calabria (−3.8)", "Emilia-Romagna gains most (+2.1)",
          "about **150,000**: **122,000**", "**28,000** abroad", "29%, 23.6% and 17.7%", "**154,000**", "135 billion euro", "**67,000 people moved the other way in 2025**"]:
    has("migration box", s)

# --- history ---
near("Turin 1951 to 1971: +62%", (1_167_968 / 719_300 - 1) * 100, 62, 0.5)
has("Turin figures", "**719,300 inhabitants in 1951** and **1,167,968 in the 1971 census**")
has("Cassa law", "law 646 of 10 August 1950")
has("Kingdom", "On 17 March 1861 the Kingdom of Italy was proclaimed")
ok("Alfasud founded 1968, production 1972", 1972 - 1968 == 4)
has("Alfasud", "the company was founded in 1968, much of the investment came through the Cassa, and the factory began producing cars in 1972")
has("ILVA seizure", "On **26 July 2012**")
has("autonomia", "law 86 of 2024")
has("sentenza", "judgment 192 of 2024 (filed on 3 December 2024)")
has("SVIMEZ report date", "presented its 2026 report on 10 November 2026")

# --- tourism (ISTAT, I flussi turistici 2024, 9 Mar 2026) ---
near("Sud share of overnight stays 12.3% (ISTAT's rounding)", 57.6 / 466.2 * 100, 12.3, 0.1)
has("tourism", "**466.2 million overnight stays**")
has("tourism Sud", "**57.6 million**, 12.3% of the national total, up 3.8%")
has("tourism regions", "presences rose 6.4% in Puglia, 3.3% in Campania and 5.5% in Sicilia")

# --- grammar rules stated in the chapter ---
def participle_are_ere_ire(inf):  # regular past participles
    return inf[:-3] + {"are": "ato", "ere": "uto", "ire": "ito"}[inf[-3:]]
ok("istituita", participle_are_ere_ire("istituire")[:-1] + "a" == "istituita")
ok("finanziate", participle_are_ere_ire("finanziare")[:-1] + "e" == "finanziate")
ok("creata", participle_are_ere_ire("creare")[:-1] + "a" == "creata")
ok("sequestrata", participle_are_ere_ire("sequestrare")[:-1] + "a" == "sequestrata")
for s in ["Molte strade sono state finanziate dalla Cassa", "La Cassa per il Mezzogiorno è stata istituita nel 1950", "La Cassa è stata creata dallo Stato nel 1950",
          "L'area a caldo dello stabilimento è stata sequestrata il 26 luglio 2012", "Sono stati investiti miliardi di euro"]:
    has("passive example", s)
def subj_imperfect(inf, person):  # imperfect subjunctive, regular and the two used irregulars
    irr = {"essere": ["fossi", "fossi", "fosse", "fossimo", "foste", "fossero"], "avere": ["avessi", "avessi", "avesse", "avessimo", "aveste", "avessero"]}
    if inf in irr: return irr[inf][person]
    stem = inf[:-3]; vowel = {"are": "a", "ere": "e", "ire": "i"}[inf[-3:]]
    return stem + vowel + ["ssi", "ssi", "sse", "ssimo", "ste", "ssero"][person]
ok("avesse", subj_imperfect("avere", 2) == "avesse")
ok("offrissero", subj_imperfect("offrire", 5) == "offrissero")
ok("potrebbero (conditional of potere, 3pl)", "potr" + "ebbero" == "potrebbero")
ok("resterebbero", "rester" + "ebbero" == "resterebbero")
for s in ["se avessimo" if False else "che se il Sud avesse", "Se le imprese offrissero contratti stabili, molti di questi giovani resterebbero", "potrebbero", "avrebbero potuto lavorare"]:
    has("hypothesis forms", s)
ok("sia cresciuto = present subjunctive of essere + participle", "sia" == ["sia", "sia", "sia", "siamo", "siate", "siano"][2] and participle_are_ere_ire("crescere")[:-3] == "cresc")
# reported speech table: tense shifts after a reporting verb in the past
shift = {"cresce": "cresceva", "è cresciuto": "era cresciuto", "crescerà": "sarebbe cresciuto"}
for a, b in shift.items():
    has("report row", f"*Il Sud {a}.*")
    has("report row", f"*…il Sud {b}.*")
ok("three tense shifts", len(shift) == 3)
for s in ["Benché il Sud sia cresciuto", "Benché il divario sia ancora ampio", "Pur essendo cresciuto", "il cui tasso di emigrazione è il più alto del Sud", "La SVIMEZ prevede che nel 2027 il Sud cresca meno del Centro-Nord"]:
    has("grammar example", s)
def gerund(inf):
    if inf == "essere": return "essendo"
    return inf[:-3] + ("ando" if inf.endswith("are") else "endo")
ok("essendo", gerund("essere") == "essendo")
# decimal comma and thousands full stop: every figure written in Italian uses them
for s in ["54,2%", "150.000", "1,75 volte", "719.000", "1.160.000", "568.000", "46,1 ÷ 24,8 = 1,86", "24,8 ÷ 46,1 = 0,54"]:
    has("Italian number format", s)
near("1,86 in text", 46.1 / 24.8, 1.86, 0.005)
near("0,54 in text", 24.8 / 46.1, 0.54, 0.005)

# --- 20-section translation into English ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
eg_it = re.search(r"\*Negli anni Cinquanta e Sessanta milioni.*?di restare\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 90 <= words_it <= 115)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())
ok("every row has accept and reject", all(len(r.split("|")) >= 4 for r in re.findall(r"^\| \d{1,2} .*$", T, flags=re.M)))

# --- 20-section translation into Italian (ita-transmark) ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 100 words (got {words_en})", 70 <= words_en <= 110)
ok("English passage starts and ends as expected", en.startswith("The gap between the North and the South of Italy has existed since 1861.") and en.endswith("to keep graduates at home."))
models = [c.split("~")[1].strip().split(" / ")[0] for c in chunks]
it_model = " ".join(models)
ok("model answer reads as one text", "Benché il Sud sia cresciuto" in it_model and "dal 1861" in it_model and "partono ancora" in it_model)

# --- marks in the exam-style answers ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening questions total 8", q_marks[:5] == [1, 2, 1, 2, 2] and sum(q_marks[:5]) == 8)
ok("exam practice marks", q_marks[5:11] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[11:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
ok("MCQ 4 = 4 x (1)", ones([a for a in ans if a.startswith("(i) B (1) (ii) B (1)")][0]) == 4)
ok("translation 6 = 6 sections", ones([a for a in ans if a.startswith("Six sections, 1 mark each: South working")][0]) == 6)
ok("translation 5 = 5 sections", ones([a for a in ans if a.startswith("Five sections: *Il Sud ha perso*")][0]) == 5)
ok("summary 6", ones([a for a in ans if a.startswith("(a) *il padre ha lavorato")][0]) == 6)
lit = [a for a in ans if a.startswith("(a) Un laboratorio")][0]
ok("literary 8: (a)-(e) one each, (f) any three of four", ones(lit) - 1 == 8)
ok("stretch translation 6", ones([a for a in ans if a.startswith("Six sections: *La ricercatrice ha detto*")][0]) == 6)
# listening: Q5 is 'any two of four'
ok("listening Q5 lists four creditable points for 2 marks", ones([a for a in ans if a.startswith("Any two of: investire")][0]) == 4)
ok("listening Q1-Q4 add up", ones([a for a in ans if a.startswith("È cresciuto del 9,5%")][0]) == 1 and ones([a for a in ans if a.startswith("54,2% (nel Sud")][0]) == 2
   and ones([a for a in ans if a.startswith("Molti nuovi posti")][0]) == 2)
# reading practice (open response) marks in the worked example
for s in ["(a) Quanti curriculum ha mandato Giulia? (1)", "(b) Che cosa dice Marco dello stipendio e dell'affitto? Da' due particolari. (2)", "(c) Perché, secondo gli economisti, il South working non basta? (1)"]:
    has("open response marks", s)
ok("answers marked (1) in open response", T.count("(1) One word is enough") == 1)
# word counts of models
m1 = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(m1.split())
ok(f"stretch model about 120 words (got {wc})", 105 <= wc <= 140)
# speaking model: recount the features named in the commentary
a1012 = re.search(r"\*Il luogo comune dice che i giovani del Sud.*?problema di contratti\?\*", T, flags=re.S).group(0)
for tok in ["benché i posti aumentino", "se le imprese offrissero", "resterebbero", "Eppure", "Quindi", "sia soprattutto"]:
    ok(f"10-12 model contains {tok!r}", tok.lower() in a1012.lower())
ok("one 'benché' + present subjunctive, one 'Se' + imperfect subjunctive", a1012.lower().count("benché") == 1 and a1012.count("Se le imprese offrissero") == 1)
ok("10-12 model ends with a question to the examiner", a1012.rstrip("*").rstrip().endswith("?"))
a79 = re.search(r"\*Secondo l'ISTAT, tra il 2019 e il 2025 il Mezzogiorno ha perso circa 150.000 laureati tra i 25 e i 34 anni\. Credo.*?\*", T, flags=re.S).group(0)
ok("7-9 answer has two figures with year and source", "54%" in a79 and "75%" in a79 and "150.000" in a79 and "ISTAT" in a79 and "2025" in a79)
near("54% and 75% are rounded honestly", round(54.2), 54, 0)
near("75% rounded", round(75.3), 75, 0)

# --- speaking card format ---
for s in ["Scegliere UNA delle affermazioni sottoelencate (A o B) e preparare dei punti per la conversazione.", "Da considerare:", "Teacher-examiner, statement A:", "Teacher-examiner, statement B:"]:
    has("card format", s)
ok("two compulsory questions per statement", len(re.findall(r"\b[12]\. [A-Z][^?]*\?", re.search(r"Teacher-examiner, statement A:.*?Teacher-examiner, statement B:.*?\n", T, flags=re.S).group(0))) == 4)
ok("card 9", "card 9" in T and "North/South Divide" in T)
# quiz: exactly one correct option per question
quiz = re.search(r":::quiz\n(.*?)\n:::\n", T, flags=re.S).group(1)
qs = [b for b in quiz.split("\n? ") if b.strip()]
ok("8 quiz questions", len(qs) == 8)
ok("one + per question", all(b.count("\n+ ") == 1 for b in qs))
# links block: all https and a practise link
links = re.search(r":::links\n(.*?)\n:::", T, flags=re.S).group(1)
ok("links are https and include practise, read, watch, papers", all(("](https://" in l) for l in links.splitlines() if l.startswith("- ")) and all(k in links for k in ["- practise:", "- read:", "- watch:", "- papers:"]))
ok("Next line", "Next: [Theme 3: organised crime and the fight against the mafias](#ita.t3.crime)" in T)

print(f"ok ({n} checks)")

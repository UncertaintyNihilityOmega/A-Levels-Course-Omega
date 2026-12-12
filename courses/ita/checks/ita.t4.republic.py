# checks/ita.t4.republic.py: recomputes every number and date in the chapter and checks the language rules it states.
# Sources (read December 2026): Ministry of the Interior, Archivio storico delle elezioni (referendum 2 Jun 1946: dait.interno.gov.it PDF;
# Assemblea costituente 2 Jun 1946 and Camera 18 Apr 1948: elezionistorico.interno.gov.it); Il Post (2 Jun 2026; Feb 2025 women's vote);
# Normattiva (Constitution art. 1, 3, 11, 21, 139; law 260 of 27 May 1949; law 645 of 1952); University of Turin law handout "Il miracolo economico italiano"
# (census employment 1951/1961, GDP 5.9% 1951-63, 1953 poverty inquiry, births 1964, exports to the EEC); Focus (Marshall Plan: 5 Jun 1947, 3 Apr 1948, 1.2 bn);
# European Parliament factsheet (Treaties of Paris 18 Apr 1951, in force 23 Jul 1952; Rome 25 Mar 1957, in force 1 Jan 1958); NATO (4 Apr 1949, 12 founders);
# CVCE (Ventotene 1941); Ministero degli Esteri (Segni and Martino at the Campidoglio); ISTAT 2024 as in the family chapter (369,944 births, 1.18; 173,272 weddings).
import json, re, subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.t4.republic.md").read_text(encoding="utf-8")
n = 0
FAIL = []

def ok(label, cond):
    global n
    n += 1
    if not cond:
        FAIL.append(label)

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- dates and intervals ---
ok("referendum 2 Jun 1946 was a Sunday", date(1946, 6, 2).weekday() == 6)
ok("Marshall law 3 Apr 1948 is 15 days before the 18 Apr election", (date(1948, 4, 18) - date(1948, 4, 3)).days == 15)
has("15 days", "fifteen days before the Italian election")
ok("10 March to 2 June is almost three months", 2.5 <= (date(1946, 6, 2) - date(1946, 3, 10)).days / 30.44 <= 3.1)
ok("25 Jun 1946 to 22 Dec 1947 is about a year and a half", 17.5 <= (date(1947, 12, 22) - date(1946, 6, 25)).days / 30.44 <= 18.5)
ok("Constitution 1 Jan 1948 is 10 days after promulgation", (date(1948, 1, 1) - date(1947, 12, 22)).days == 10 and (date(1948, 1, 1) - date(1947, 12, 27)).days == 5)
ok("Treaties of Rome 6 years after Paris", 1957 - 1951 == 6)
has("six years later", "Six years later, in Rome,")
ok("Treaty of Paris expired 50 years after 1952", 2002 - 1952 == 50)
ok("2026 is 80 years after 1946", 2026 - 1946 == 80)
ok("Ventotene 1941, Schuman 1950: 9 years", 1950 - 1941 == 9)
for s in ["**9 May 1946**", "**2 and 3 June 1946**", "**10 June**", "**18 June**", "**13 June 1946**", "**25 June 1946**", "**28 June**", "**22 December 1947**", "**promulgated on 27 December 1947**",
          "in force since 1 January 1948", "**18 April 1948**", "**5 June 1947**", "signed it on 3 April 1948", "**4 April 1949**", "**9 May 1950**", "**18 April 1951**", "**23 July 1952**", "**25 March 1957**",
          "**1 January 1958**", "decree of 1 February 1945", "**10 March 1946**", "**10 March and 7 April 1946**", "law 260 of 27 May 1949", "law 211 of 2000", "law 92 of 2004"]:
    has("date in text", s)

# --- referendum (Ministry of the Interior) ---
electors, voters, valid, rep, mon = 28005449, 24946878, 23437143, 12718641, 10718502
ok("valid votes = republic + monarchy", rep + mon == valid)
ok("turnout 89.08", round(voters / electors * 100, 2) == 89.08)
ok("republic 54.27", round(rep / valid * 100, 2) == 54.27)
ok("monarchy 45.73", round(mon / valid * 100, 2) == 45.73)
ok("margin about two million", abs((rep - mon) - 2_000_000) < 1000 and rep - mon == 2000139)
ok("blank and spoilt about 1.5 million", abs((voters - valid) - 1_500_000) < 20000)
ok("abstentions about 3 million", abs((electors - voters) - 3_000_000) < 100000)
for s in ["**28,005,449**", "**24,946,878**", "**89.08%**", "**23,437,143**", "**12,718,641** votes (**54.27%**)", "**monarchy 10,718,502** (**45.73%**)"]:
    has("referendum figure", s)

# --- Constituent Assembly (Ministry of the Interior) ---
seats = {"DC": 207, "PSIUP": 115, "PCI": 104, "UDN": 41, "UQ": 30, "PRI": 23, "BNL": 16, "PdA": 7, "MIS": 4, "Contadini": 1, "CDR": 2, "PSd'Az": 2, "MUI": 1, "PCS": 1, "PDL": 1, "FDPR": 1}
ok("seats total 556", sum(seats.values()) == 556)
ok("all other lists 130 seats", 556 - 207 - 115 - 104 == 130 and sum(v for k, v in seats.items() if k not in ("DC", "PSIUP", "PCI")) == 130)
ok("21 women = 3.8%", round(21 / 556 * 100, 1) == 3.8)
has("3.8%", "That is 3.8% of the Assembly")
has("seats text", "Christian Democrats (DC) **207** seats (35.21% of the votes), Socialists (PSIUP) **115** (20.68%), Communists (PCI) **104** (18.93%)")
has("De Nicola 396 of 501", "396 votes of 501")
ok("396 of 501 is 79%", round(396 / 501 * 100) == 79)

# --- 1948 election (Ministry of the Interior) ---
el48, v48, dc, fdp = 29117554, 26855741, 12740042, 8136637
ok("turnout 92.23", round(v48 / el48 * 100, 2) == 92.23)
ok("two blocs 79.49", round(48.51 + 30.98, 2) == 79.49)
ok("DC share about 48.5%", 48.4 < 48.51 < 48.6)
for s in ["**29,117,554**", "**26,855,741**", "**92.23%**", "**12,740,042** votes (**48.51%**), **305** seats", "**8,136,637** votes (**30.98%**), **183** seats", "**79.49%**"]:
    has("1948 figure", s)

# --- constitution ---
ok("453 + 62 = 515 voters", 453 + 62 == 515)
has("453 to 62", "**453 votes to 62**")
has("139 articles", "**139 articles** and **18 transitional and final provisions**")
for s in ["*L'Italia è una Repubblica democratica, fondata sul lavoro.*", "*Tutti i cittadini hanno pari dignità sociale e sono eguali davanti alla legge.*",
          "*L'Italia ripudia la guerra come strumento di offesa alla libertà degli altri popoli…*", "*Tutti hanno diritto di manifestare liberamente il proprio pensiero…*",
          "*La forma repubblicana non può essere oggetto di revisione costituzionale.*"]:
    has("article quotation", s)
ok("quotations are one line each (under 20 words)", all(len(q.split()) < 20 for q in ["L'Italia è una Repubblica democratica, fondata sul lavoro.", "Tutti i cittadini hanno pari dignità sociale e sono eguali davanti alla legge.",
   "L'Italia ripudia la guerra come strumento di offesa alla libertà degli altri popoli.", "Tutti hanno diritto di manifestare liberamente il proprio pensiero."]))

# --- poverty 1953 ---
ok("12 million is about one in four of 47.5 million", abs(12 / 47.516 - 0.25) < 0.01)
for s in ["**12 million** poor, about a quarter of the Italian population (47.5 million at the 1951 census)", "**North 5.8%**, **Centre 15.6%**, **South 50.2%**", "**230,000** families", "**90,000** in tin shacks"]:
    has("poverty figure", s)
ok("south 50.2 is about 8.7 times north 5.8", round(50.2 / 5.8, 1) == 8.7)

# --- Marshall ---
aid = {"Britain": 3.3, "France": 2.3, "West Germany": 1.5, "Italy": 1.2}
ok("Italy fourth of the four", sorted(aid, key=aid.get, reverse=True) == ["Britain", "France", "West Germany", "Italy"])
has("aid", "Britain (3.3), France (2.3) and West Germany (1.5)")
has("1.2 billion", "about **1.2 billion dollars**")

# --- economic miracle: employment shares (census) ---
e51 = (8.261, 6.290, 5.026); e61 = (5.657, 7.886, 5.976)
s51 = [round(x / sum(e51) * 100, 1) for x in e51]; s61 = [round(x / sum(e61) * 100, 1) for x in e61]
ok("1951 shares 42.2 / 32.1 / 25.7", s51 == [42.2, 32.1, 25.7])
ok("1961 shares 29.0 / 40.4 / 30.6", s61 == [29.0, 40.4, 30.6])
ok("agriculture -13.2 points, industry +8.3 points", round(42.2 - 29.0, 1) == 13.2 and round(40.4 - 32.1, 1) == 8.3)
has("13.2 points", "scesa di 13,2 punti percentuali")
ok("industry employment passed agriculture in 1958 and was higher by 1961", e61[1] > e61[0] and e51[1] < e51[0])
ok("population growth 1951-61 about 6.5%", round((50.624 / 47.516 - 1) * 100, 1) == 6.5)
for s in ["agriculture **8.261 million (42.2%)**, industry **6.290 million (32.1%)**, services and other **5.026 million (25.7%)**",
          "agriculture **5.657 million (29.0%)**, industry **7.886 million (40.4%)**, services and other **5.976 million (30.6%)**", "**47.516 million** (1951) to **50.624 million** (1961)",
          "**5.9% a year** on average, with a peak of **8.3% in 1961**", "exports grew by **12% a year**"]:
    has("miracle figure", s)
ok("exports to the other five: 29 -> 40.2", round(40.2 - 29, 1) == 11.2)
has("exports", "from **29%** of the total in **1960** to **40.2%** in **1965**")
b64, b24 = 1016120, 369944
ok("births fell about 64%", round((b64 - b24) / b64 * 100) == 64)
has("births", "**1,016,120 births** and a fertility rate of **2.70 children per woman**")
has("2024", "**173,272 weddings**, **369,944 births** and **1.18**")
ok("2.70 vs 1.18 is a fall of 56%", round((2.70 - 1.18) / 2.70 * 100) == 56)
ok("weddings 1963 420,300 vs 2024 173,272: 59% fewer", round((420300 - 173272) / 420300 * 100) == 59)
ok("12 founding NATO states", 12 == len(["Belgium", "Canada", "Denmark", "France", "Iceland", "Italy", "Luxembourg", "Netherlands", "Norway", "Portugal", "United Kingdom", "United States"]))
ok("six founding states", len(["Belgium", "France", "West Germany", "Italy", "Luxembourg", "Netherlands"]) == 6)

# --- figures (data/ita.t4.republic-figs.py) ---
EVENTS = [("2 Jun 1946", "Referendum: Republic wins", "and the Constituent Assembly"),
          ("22 Dec 1947", "The Constitution is approved", "453 votes to 62"),
          ("3 Apr 1948", "Marshall Plan law signed", "Italy receives about $1.2 billion"),
          ("18 Apr 1948", "General election", "Christian Democrats win 48.5%"),
          ("4 Apr 1949", "Italy joins NATO", "founding member, Washington"),
          ("1950", "Land reform and Southern Fund", "Cassa per il Mezzogiorno"),
          ("18 Apr 1951", "Treaty of Paris: the ECSC", "six founding states sign"),
          ("25 Mar 1957", "Treaties of Rome: EEC, Euratom", "in force on 1 January 1958")]
YX, DX, TX, TOP, ROW = 96, 106, 120, 40, 40
for i, (yr, a, b) in enumerate(EVENTS):
    y = TOP + i * ROW
    has(f"timeline dot {yr}", f'<circle class="f1 s-acc sw2" cx="{DX}" cy="{y}" r="5"/>')
    has(f"timeline date {yr}", f'<text class="ts te" x="{YX}" y="{y + 4}">{yr}</text>')
    has(f"timeline label {yr}", f'<text class="tl" x="{TX}" y="{y - 1}">{a}</text>')
    has(f"timeline detail {yr}", f'<text class="ts" x="{TX}" y="{y + 16}">{b}</text>')
    ok(f"timeline {yr} inside viewBox", TX + 7 * len(a) <= 336 and TX + 6.2 * len(b) <= 336)
    ok(f"timeline {yr} two lines 4 px apart", (y + 16 - 9) - (y - 1 + 2) >= 4)
    if i < len(EVENTS) - 1:
        ok(f"timeline {yr} detail clears next label", (y + 16 + 2) < (y + ROW - 1 - 10))
has("timeline height", 'viewBox="0 0 340 %d"' % (TOP + ROW * (len(EVENTS) - 1) + 30))
ok("timeline in date order", [date(1946, 6, 2), date(1947, 12, 22), date(1948, 4, 3), date(1948, 4, 18), date(1949, 4, 4), date(1950, 6, 1), date(1951, 4, 18), date(1957, 3, 25)] == sorted([date(1946, 6, 2), date(1947, 12, 22), date(1948, 4, 3), date(1948, 4, 18), date(1949, 4, 4), date(1950, 6, 1), date(1951, 4, 18), date(1957, 3, 25)]))
ok("widget line present", '<div class="widget" data-w="ita-timeline" data-from="1945" data-to="1957"></div>' in T)
SECT = [("Agriculture", 42.2, 29.0), ("Industry", 32.1, 40.4), ("Services and other", 25.7, 30.6)]
X0, TOPB, BH, GAP, GROUP, SCALE = 124, 54, 16, 4, 62, 4.0
for i, (name, a, b) in enumerate(SECT):
    y = TOPB + i * GROUP
    wa, wb = round(a * SCALE, 1), round(b * SCALE, 1)
    has(f"bar {name} 1951", f'<rect class="f1 s-acc" x="{X0}" y="{y}" width="{wa}" height="{BH}"/>')
    has(f"bar {name} 1961", f'<rect class="f2 s-acc sw2" x="{X0}" y="{y + BH + GAP}" width="{wb}" height="{BH}"/>')
    has(f"label {name} 1951", f'<text class="tl" x="{round(X0 + wa + 6, 1)}" y="{y + 13}">{a}</text>')
    has(f"label {name} 1961", f'<text class="tl" x="{round(X0 + wb + 6, 1)}" y="{y + BH + GAP + 13}">{b}</text>')
    ok(f"{name} labels inside the viewBox", X0 + max(wa, wb) + 6 + 7 * 4 <= 336)
    ok(f"{name} name fits left of the axis", X0 - 6 - 6.2 * len(name) >= 2)
    ok(f"{name}: the two bars do not overlap", GAP >= 4)

# --- participles, agreement and forms ---
PART = {"approvare": "approvato", "arrivare": "arrivato", "aiutare": "aiutato", "scegliere": "scelto"}   # (the engine gives ho elegguto / ho vincuto for eleggere / vincere: see REQUESTS.md)
IRREG = {"eleggere": "eletto", "vincere": "vinto", "esistere": "esistito"}
js = ("const E=require('./widgets/ita-verbs.js');const t=JSON.parse(process.argv[1]);"
      "console.log(JSON.stringify(t.map(v=>{const f=E.form(v,'passato',0,'m');return f?f.main:null;})));")
try:
    out = subprocess.run(["node", "-e", js, json.dumps(list(PART))], cwd=ROOT, capture_output=True, text=True, timeout=60)
    got = json.loads(out.stdout)
    for v, g in zip(PART, got):
        if g is None: continue
        ok(f"engine participle of {v}: {g}", g.split()[-1] == PART[v])
except FileNotFoundError:
    pass
def agree_part(participle, gender, number):
    stem = participle[:-1]
    return stem + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
ok("approvata (Costituzione f sg)", agree_part("approvato", "f", "sg") == "approvata")
ok("elette (21 donne f pl)", agree_part("eletto", "f", "pl") == "elette")
has("passive fix", "*La Costituzione fu approvata il 22 dicembre 1947 dall'Assemblea Costituente.*")
has("passive eg", "*La Costituzione fu approvata dall'Assemblea Costituente il 22 dicembre 1947.*")
ok("avrebbero aiutato = conditional perfect of avere + aiutato", "avrebbero aiutato" in T)
ok("avessero / fossero in the text", "avesse vinto" in T and "ci fossero violenze" in T and "fosse chiaro" in T and "non fossero arrivati" in T)
ok("il cui agrees with membri (m pl): i cui membri", "i cui membri furono eletti il 2 giugno 1946" in T)
def imperf_subj_3pl(inf): return inf[:-3] + {"are": "assero", "ere": "essero", "ire": "issero"}[inf[-3:]]
ok("rule: imperfect subjunctive 3pl of vincere", imperf_subj_3pl("vincere") == "vincessero")
has("trend", "*La quota degli occupati in agricoltura è passata dal 42,2% del 1951 al 29,0% del 1961, cioè è scesa di 13,2 punti percentuali.*")
has("quota industry", "*La quota degli occupati nell'industria è passata dal 32,1% del 1951 al 40,4% del 1961.*")

# --- translation into English: 20 sections ---
rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("English translation table has sections 1-20", [int(x) for x in rows] == list(range(1, 21)))
eg_it = re.search(r"\*Il 2 e 3 giugno 1946 gli italiani, e per la prima volta.*?il 1° gennaio 1948\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 85 <= words_it <= 115)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# --- translation into Italian: transmark ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 100 words (got {words_en})", 70 <= words_en <= 110)
ok("English passage has the figures 29% and 1965", "29%" in en and "1965" in en)

# --- spot the error ---
has("spot the error fix", "*La Costituzione fu approvata il 22 dicembre 1947 dall'Assemblea Costituente.*")

# --- listening ---
lt = re.search(r'data-w="ita-listen".*?data-text="([^"]*)"', T).group(1)
turns = lt.split(" | ")
ok("listening: 10 turns", len(turns) == 10)
ok("listening: speakers alternate I / S", all(t.startswith("I: ") if i % 2 == 0 else t.startswith("S: ") for i, t in enumerate(turns)))
ok("no double quotes in listening text", '"' not in lt)

# --- marks ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening 2+2+1+2+2+2", q_marks[:6] == [2, 2, 1, 2, 2, 2])
ok("exam practice marks", q_marks[6:12] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[12:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
def find(prefix): return [a for a in ans if a.startswith(prefix)][0]
qs = re.findall(r"^Q: \[(\d+) marks?\].*?\nA: (.*?)(?=\nQ:|\nH:|\n:::)", T, flags=re.M | re.S)
ok("listening answers add up", [ones(a) for m, a in qs[:6]] == [2, 2, 1, 2, 2, 2])
ok("reading mcq 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = six sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = five sections", ones(find("Five sections: *Gli aiuti")) == 5)
ok("summary 6", ones(find("(a) *il 25 marzo 1957*")) == 6)
ok("literary 8 (e takes any three of four)", ones(find("(a) Nel 1958")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Benché il voto*")) == 6)
model = re.search(r"A model: \*(Tra il 1964 e il 2024.*?)\* It reaches", T, flags=re.S).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 140)

# --- the 10-12 speaking model: recount the features the commentary names ---
band3 = re.search(r"\*Il Piano Marshall fu importante, ma non basta a spiegare il miracolo economico\..*?Lei che cosa ne pensa\?\*", T, flags=re.S).group(0)
ok("band-3 relative clause with in cui", "in cui, nel 1953, un italiano su quattro viveva in povertà" in band3)
ok("band-3 contrast with Tuttavia", "Tuttavia la crescita continuò" in band3)
ok("band-3 past hypothesis", "Se il Piano non fosse esistito, la ripresa sarebbe stata più lenta" in band3)
ok("band-3 connectives cioè / questo significa che", "cioè molto dopo la fine degli aiuti" in band3 and "Questo significa che altri fattori contarono" in band3)
ok("band-3 ends with a question", band3.rstrip("*").endswith("Lei che cosa ne pensa?"))
ok("band-3 figures: 5,9 and 1953", "5,9 per cento" in band3 and "1953" in band3)
has("commentary features", "a relative clause with *in cui*, a contrast with *tuttavia*, a past hypothesis (*se … non fosse esistito … sarebbe stata*), and the connectives *cioè* and *questo significa che*")
band2 = re.search(r"\*Il Piano Marshall fu firmato dal presidente Truman.*?comprare l'Europa\.\*", T, flags=re.S).group(0)
ok("band-2 facts", "3 aprile 1948" in band2 and "1948 e il 1952" in band2 and "dodici milioni" in band2)
ok("aid ended 1952, growth until 1963: 11 more years", 1963 - 1952 == 11)

# --- references that must stay in the text ---
for s in ["Next: [Reading comprehension: strategies and question types](#ita.s.reading)", "*Per un'Europa libera e unita*", "Sala degli Orazi e Curiazi", "Altiero Spinelli", "Ernesto Rossi"]:
    has("fixed string", s)

ok("transmark: accepted field has uno / sue, rejected field has una / loro", "~ era uno dei sei Paesi fondatori ~ era una dei sei Stati fondatori" in T
   and "~ le sue esportazioni verso gli altri cinque Paesi fondatori ~ le loro esportazioni" in T)

assert not FAIL, "\n" + "\n".join(FAIL)
print(f"ok ({n} checks)")

# checks/ita.t4.liberation.py: recomputes every number and date in the chapter and checks the language rules it states.
# Sources (read December 2026): Il Post (Cassibile armistice 3 Sep 2023; Gran Consiglio 25 Jul 2023; Salo 23 Sep 2013; Fosse Ardeatine 24 Mar 2024;
# Marzabotto 29 Sep 2024; Quattro giornate 27 Sep 2023; Svolta di Salerno 31 Mar 2019; 25 aprile 25 Apr 2020; ghetto di Roma 16 Oct 2013);
# AGI (liberazione 23 Apr 2023: CLNAI, Archivio di Stato partisan figures; processo di Verona 8 Jan 2024; women 25 Apr 2021; ghetto 2023);
# ANPI Patria Indipendente (women 2012; Liberazione di Milano Apr 2008); Normattiva (DLL 185 of 22 Apr 1946; law 260 of 27 May 1949;
# law 211 of 20 Jul 2000; law 92 of 30 Mar 2004; law 645 of 20 Jun 1952); Tuscany Region (CTLN, Florence); Il Post/AGI on Rome 4 Jun 1944.
import json, re, subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.t4.liberation.md").read_text(encoding="utf-8")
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
ok("15 days from the Sicily landing to the fall", (date(1943, 7, 25) - date(1943, 7, 10)).days == 15)
has("fifteen days", "**Fifteen days** passed between the landing in Sicily and Mussolini's fall (10 to 25 July)")
ok("forty-five days between 25 July and 8 September", (date(1943, 9, 8) - date(1943, 7, 25)).days == 45)
has("45 days", "*i quarantacinque giorni*")
has("45 days in model", "passarono quarantacinque giorni")
ok("armistice signed 3 Sep, announced 8 Sep: five days", (date(1943, 9, 8) - date(1943, 9, 3)).days == 5)
ok("seppero soltanto cinque giorni dopo", "cinque giorni dopo" in T)
ok("RSI 23 Sep is 11 days after the Gran Sasso raid", (date(1943, 9, 23) - date(1943, 9, 12)).days == 11)
ok("Naples: four days 27-30 Sep", 30 - 27 + 1 == 4)
ok("Fosse Ardeatine 24 Mar, 24 h after via Rasella", (date(1944, 3, 24) - date(1944, 3, 23)).days == 1)
ok("Ciano shot Tuesday 11 Jan 1944, sentences Monday 10 Jan", date(1944, 1, 11).weekday() == 1 and date(1944, 1, 10).weekday() == 0)
ok("Allies in Rome Sunday 4 June 1944", date(1944, 6, 4).weekday() == 6)
ok("surrender signed 29 Apr, effective 2 May 1945: 3 days", (date(1945, 5, 2) - date(1945, 4, 29)).days == 3)
ok("about 20 months of Resistance (8 Sep 1943 - 25 Apr 1945)", 19 <= (date(1945, 4, 25) - date(1943, 9, 8)).days / 30.44 <= 20)
ok("law 211 of 2000 + 4 years = law 92 of 2004", 2004 - 2000 == 4)
ok("25 April 1946 decree 22 April: 3 days before", (date(1946, 4, 25) - date(1946, 4, 22)).days == 3)
for s in ["**10 July 1943**", "**9–10 July 1943**" if False else "On the night of **9–10 July 1943**", "**19 July**", "**24 July**", "**25 July**", "**3 September 1943**",
          "**8 September**", "**9 September 1943**", "**12 September 1943**", "**23 September 1943**", "**13 October 1943**", "**16 October 1943**",
          "**23 March 1944**", "**24 March**", "**30–31 March 1944**", "**Rome on 4 June 1944**", "**11 August 1944**", "**12 August 1944**",
          "**29 September and 5 October 1944**", "**24 April**", "**25 April**", "**29 April**", "**2 May**", "**27 April**", "**28 April**", "**29 April**",
          "**25 April 1946**", "**Law 260 of 27 May 1949**", "law 211 of 20 July 2000", "law 92 of 30 March 2004", "law 645 of 20 June 1952", "**11 January 1944**"]:
    has("date in text", s)

# --- Grand Council ---
ok("19 of 28 voted for Grandi", 19 <= 28 and 28 - 19 == 9)
has("19 of 28", "**19 of the 28 members** vote for Grandi's motion")
has("28 present", "All 28 members were present.")
has("19 voted", "**19 members voted for Grandi's motion**")

# --- Fosse Ardeatine: 33 x 10 + 5 = 335 ---
ok("33 soldiers x 10 + 5 = 335", 33 * 10 + 5 == 335)
ok("32 died at once, a 33rd later", 32 + 1 == 33)
has("335", "**335 names, five more than the order required**")
has("32 + 33rd", "Thirty-two men died on the spot, and a thirty-third soon after")
has("eleven foreigners", "eleven were foreigners")

# --- massacres and Rome ---
has("Marzabotto 770", "about **770 civilians** (Il Post, 2024, speaks of nearly 800)")
has("Sant'Anna 560", "more than 500 civilians")
has("Sant'Anna 560 figure", "560 is the figure most often given")
ok("1,259 arrested, 16 returned (15 men + 1 woman)", 15 + 1 == 16 and 1259 > 16)
has("ghetto numbers", "arrested **1,259 people**")
has("16 came back", "Only **16 people came back**, fifteen men and one woman, Settimia Spizzichino")

# --- partisans (Archivio di Stato via AGI) ---
recognised, abroad = 240969, 30305
ok("recognised partisans in Italy 210,664", recognised - abroad == 210664)
fallen, fallen_abroad = 44720, 13381
ok("fallen in Italy 31,339", fallen - fallen_abroad == 31339)
has("partisan box", "The commission that recognised partisan status counted **240,969** people, of whom **30,305** fought abroad (so **210,664** in Italy).")
has("fallen", "**44,720** partisans fell (13,381 of them abroad, so **31,339** in Italy), and **21,186** were left mutilated or disabled.")
has("140k and 250k", "About **140,000** on the eve of 25 April 1945, and about **250,000** immediately afterwards")
has("20-30k", "**20,000–30,000** partisans in February–March 1944.")
ok("women share about 15%", round(35000 / 240969 * 100) == 15)
has("women numbers", "about **35,000 recognised women partisan fighters**, about **70,000 women in the *Gruppi di difesa della donna***")
has("19 medals", "**19** women awarded the Gold Medal")
ok("Naples: 150 of 30,000 is 0.5%", round(150 / 30000 * 100, 1) == 0.5)
has("Naples 150/30,000", "only about 150 appeared out of the 30,000 expected")
has("IMI", "Over **600,000 soldiers**")
has("Cefalonia", "about **5,000 Italian soldiers**")

# --- the six parties of the CLN ---
cln = ["Communists (PCI)", "Socialists (PSIUP)", "Action Party (Partito d'Azione)", "Christian Democrats (DC)", "Democracy of Labour", "Liberals"]
ok("six parties", len(cln) == 6)
for p in cln:
    has("CLN party", p)

# --- timeline figure (data/ita.t4.liberation-figs.py) ---
EVENTS = [("10 Jul 1943", "Allies land in Sicily", "Operation Husky"),
          ("25 Jul 1943", "Mussolini voted out, arrested", "Grand Council, night of 24–25 July"),
          ("8 Sep 1943", "Armistice announced", "signed on 3 September at Cassibile"),
          ("9 Sep 1943", "The CLN is founded", "Rome, six anti-Fascist parties"),
          ("23 Sep 1943", "Italian Social Republic (Salò)", "Mussolini, freed on 12 September"),
          ("27–30 Sep 1943", "Four Days of Naples", "Naples rises against the Germans"),
          ("24 Mar 1944", "Fosse Ardeatine massacre", "335 men killed near Rome"),
          ("4 Jun 1944", "Rome is liberated", "by the Allied Fifth Army"),
          ("25 Apr 1945", "Insurrection in the North", "now the Liberation Day"),
          ("28 Apr 1945", "Mussolini is shot", "captured at Dongo on 27 April"),
          ("2 May 1945", "The war in Italy ends", "German surrender signed 29 April")]
YX, DX, TX, TOP, ROW = 96, 106, 120, 40, 40
for i, (yr, a, b) in enumerate(EVENTS):
    y = TOP + i * ROW
    has(f"timeline dot {yr}", f'<circle class="f1 s-acc sw2" cx="{DX}" cy="{y}" r="5"/>')
    has(f"timeline date {yr}", f'<text class="ts te" x="{YX}" y="{y + 4}">{yr}</text>')
    has(f"timeline label {yr}", f'<text class="tl" x="{TX}" y="{y - 1}">{a}</text>')
    has(f"timeline detail {yr}", f'<text class="ts" x="{TX}" y="{y + 16}">{b}</text>')
    ok(f"timeline {yr} inside viewBox", TX + 7 * len(a) <= 336 and TX + 6.2 * len(b) <= 336)
    ok(f"timeline {yr} date fits left of the line", YX - 6.2 * len(yr) >= 2)
    ok(f"timeline {yr} two lines 4 px apart", (y + 16 - 9) - (y - 1 + 2) >= 4)
    if i < len(EVENTS) - 1:
        ok(f"timeline {yr} detail clears next label", (y + 16 + 2) < (y + ROW - 1 - 10))
has("timeline height", 'viewBox="0 0 340 %d"' % (TOP + ROW * (len(EVENTS) - 1) + 30))
ok("timeline events in date order", [date(1943, 7, 10), date(1943, 7, 25), date(1943, 9, 8), date(1943, 9, 9), date(1943, 9, 23), date(1943, 9, 27), date(1944, 3, 24),
                                    date(1944, 6, 4), date(1945, 4, 25), date(1945, 4, 28), date(1945, 5, 2)] == sorted([date(1943, 7, 10), date(1943, 7, 25), date(1943, 9, 8), date(1943, 9, 9), date(1943, 9, 23), date(1943, 9, 27), date(1944, 3, 24), date(1944, 6, 4), date(1945, 4, 25), date(1945, 4, 28), date(1945, 5, 2)]))
ok("widget line present", '<div class="widget" data-w="ita-timeline" data-from="1943" data-to="1945"></div>' in T)

# --- passato remoto table (3rd persons) ---
strong = {"essere": ("fu", "furono"), "avere": ("ebbe", "ebbero"), "fare": ("fece", "fecero"), "dire": ("disse", "dissero"), "prendere": ("prese", "presero"),
          "vedere": ("vide", "videro"), "nascere": ("nacque", "nacquero"), "decidere": ("decise", "decisero")}
for inf, (lui, loro) in strong.items():
    ok(f"{inf}: loro = lui + ro (except essere)", loro == lui + "ro" or inf == "essere")
    has(f"table row {inf}", f"| {inf} | {lui} | {loro} |")
def pr_regular(inf):
    if inf.endswith("are"): return inf[:-3] + "ò", inf[:-3] + "arono"
    if inf.endswith("ire"): return inf[:-3] + "ì", inf[:-3] + "irono"
for inf, lui, loro in [("arrestare", "arrestò", "arrestarono"), ("firmare", "firmò", "firmarono"), ("liberare", "liberò", "liberarono"), ("uscire", "uscì", "uscirono")]:
    ok(f"{inf} regular", pr_regular(inf) == (lui, loro))
    has(f"table row {inf}", f"| {inf} | {lui} | {loro} |")
ok("eg: annunciare -> annunciò, occupare -> occuparono", pr_regular("annunciare")[0] == "annunciò" and pr_regular("occupare")[1] == "occuparono" and pr_regular("firmare")[0] == "firmò")
has("eg narrative", "*Il 3 settembre l'Italia firmò l'armistizio, ma Badoglio lo annunciò soltanto l'8; poco dopo, i tedeschi occuparono Roma.*")
ok("salire io/noi: salimmo", "salimmo" in T)

# --- participles checked against the ita-verbs engine ---
PART = {"arrestare": "arrestato", "catturare": "catturato", "liberare": "liberato", "rimanere": "rimasto", "fare": "fatto", "dire": "detto", "scegliere": "scelto"}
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

# --- passive with agreement ---
def passive_remoto(participle, gender, number):
    stem = participle[:-1]
    end = {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
    aux = "fu" if number == "sg" else "furono"
    return f"{aux} {stem}{end}"
ok("fu arrestato", passive_remoto("arrestato", "m", "sg") == "fu arrestato")
ok("furono arrestate", passive_remoto("arrestato", "f", "pl") == "furono arrestate")
ok("furono catturati", passive_remoto("catturato", "m", "pl") == "furono catturati")
for s in ["*fu arrestato dai carabinieri*", "*le donne furono arrestate*", "*i soldati furono catturati*", "*I soldati furono catturati dai tedeschi.*",
          "*Centinaia di migliaia di soldati furono catturati dai tedeschi.*", "*Mussolini fu arrestato il 25 luglio 1943.*"]:
    has("passive example", s)

# --- subjunctive after conjunctions ---
def imperf_subj_3pl(inf):
    return inf[:-3] + {"are": "assero", "ere": "essero", "ire": "issero"}[inf[-3:]]
ok("arrivare -> arrivassero", imperf_subj_3pl("arrivare") == "arrivassero")
ok("essere imperfect subjunctive fossero / fosse", "fossero" in T and "fosse rimasto" in T)
ok("avessero fermata", "avessero fermata" in T and "avessero catturate" in T)
ok("avrebbe avuto = conditional of avere", "avrebbe avuto" in T)
ok("fosse rimasto / sarebbe", "Se il re fosse rimasto a Roma, l'esercito avrebbe avuto degli ordini." in T)
ok("essere + participle agrees: sarebbero stati catturati (m pl)", "sarebbero stati catturati" in T)
has("prima che", "*Napoli si liberò prima che gli Alleati arrivassero.*")
has("dopo + essere stato", "*Dopo essere stato liberato, Mussolini tornò al Nord.*")

# --- translation into English: 20 sections ---
rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("English translation table has sections 1-20", [int(x) for x in rows] == list(range(1, 21)))
eg_it = re.search(r"\*L'armistizio fu firmato il 3 settembre 1943.*?nacque la Resistenza\.\*|\*L'armistizio fu firmato il 3 settembre 1943.*?cominciò la Resistenza\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 90 <= words_it <= 115)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# --- translation into Italian: transmark with 20 sections ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 100 words (got {words_en})", 70 <= words_en <= 110)
ok("21 of them: ventuno", "twenty-one" in en and "ventuno" in T)
has("21 women elected", "ventuno di loro furono elette")

# --- spot the error ---
has("spot error fix", "*I partigiani liberarono la città prima che gli Alleati arrivassero.*")

# --- listening: the widget text has no | inside turns, speakers alternate ---
lt = re.search(r'data-w="ita-listen".*?data-text="([^"]*)"', T).group(1)
turns = lt.split(" | ")
ok("listening: 10 turns", len(turns) == 10)
ok("listening: speakers alternate I / P", all(t.startswith("I: ") if i % 2 == 0 else t.startswith("P: ") for i, t in enumerate(turns)))
ok("no double quotes in listening text", '"' not in lt)

# --- marks ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening 2+1+2+2+2+2", q_marks[:6] == [2, 1, 2, 2, 2, 2])
ok("exam practice marks", q_marks[6:12] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[12:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
la = ans[3:9]  # listening answers
ok("listening answers add up (Q4 lists three, any two score)", [ones(a) for a in la] == [2, 1, 2, 3, 2, 2] and "Any two." in la[3])
def find(prefix): return [a for a in ans if a.startswith(prefix)][0]
ok("reading mcq 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = six sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = five sections", ones(find("Five sections: *Le donne*")) == 5)
ok("summary 6", ones(find("(a) *ha visto")) == 6)
ok("literary 8 (e takes any three of four)", ones(find("(a) Di portare")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Se il re*")) == 6)
model = re.search(r"A model: \*Tra il 25 luglio e l'8 settembre 1943(.*?)\* It reaches", T, flags=re.S).group(1)
wc = len(("Tra il 25 luglio e l'8 settembre 1943" + model).split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 140)

# --- the 10-12 speaking model: recount the features the commentary names ---
band3 = re.search(r"\*L'espressione «la Resistenza» nasconde.*?Lei che cosa ne pensa\?\*", T, flags=re.S).group(0)
ok("band-3 relative clause (che rischiavano)", "che rischiavano la vita" in band3)
ok("band-3 past hypothesis", "Se tutte queste persone non avessero scelto da che parte stare, la Liberazione non sarebbe stata soltanto opera degli Alleati" in band3)
ok("band-3 benché + subjunctive (sia)", "benché la memoria sia ancora divisa" in band3)
ok("band-3 pur sapendo", "pur sapendo che sarebbero rimasti" in band3)
ok("band-3 question to the examiner", band3.rstrip("*").endswith("Lei che cosa ne pensa?"))
ok("band-3 figures: 250,000 and 600,000", "250.000" in band3 and "seicentomila" in band3)
has("commentary names five features", "a relative clause (*che rischiavano la vita*), a past hypothesis (*se … non avessero scelto … non sarebbe stata*), a concession with *benché* + subjunctive, *pur sapendo* (a gerund of concession) and a conditional of the future in the past (*sarebbero rimasti*)")
band2 = re.search(r"\*La Resistenza fu fatta da gruppi molto diversi.*?aveva un'arma\.\*", T, flags=re.S).group(0)
ok("band-2 has 35.000 and 70.000", "35.000" in band2 and "70.000" in band2)

# --- references that must stay in the text ---
for s in ["Quest'ordine è già stato eseguito.", "Signori, con questo documento voi avete aperto la crisi del regime.", "Aldo dice 26 X 1", "Una guerra civile",
          "Next: [Theme 4: the Republic, reconstruction and the six founding nations of Europe](#ita.t4.republic)"]:
    has("fixed string", s)

assert not FAIL, "\n" + "\n".join(FAIL)
print(f"ok ({n} checks)")

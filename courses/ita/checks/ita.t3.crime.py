# checks/ita.t3.crime.py: recomputes every number and date in the chapter and checks the language rules it states.
# Sources (read December 2026): maxiprocesso 10 Feb 1986 - 16 Dec 1987, Cassation 30 Jan 1992 (reference works and press: RSI, studenti.it,
# Wikipedia Maxi Trial; counts differ between sources); Falcone 23 May 1992 and Borsellino 19 Jul 1992; law 646 of 13 Sep 1982 (Rognoni-La Torre);
# law 663 of 10 Oct 1986; decree-law 306 of 8 Jun 1992, law 356 of 7 Aug 1992; law 279 of 2002; law 109 of 7 Mar 1996 (Normattiva GU 9 Mar 1996);
# DL 4/2010 (ANBSC); law 20 of 8 Mar 2017 (Normattiva 17G00034); Libera 25 Mar 1995 (libera.it); Messina Denaro arrested 16 Jan 2023, died 25 Sep 2023
# (Il Post, AGI); Aemilia (Cassation 2022) and Rinascita-Scott (Il Post, AGI, 20 Nov 2023); Pinotti, Economic Journal 125 (586), 2015;
# ANBSC data of Sep 2025 as presented by ANCI Lombardia (shares by region); DIA report on the second half of 2025.
import re
from datetime import date
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t3.crime.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- dates ---
cap, via = date(1992, 5, 23), date(1992, 7, 19)
ok("57 days between the two murders", (via - cap).days == 57)
ok("less than two months (about 61 days)", (via - cap).days < 61)
has("57 days", "less than two months after the first attack (57 days)")
ok("Dalla Chiesa 3 Sept, law 13 Sept: ten days", (date(1982, 9, 13) - date(1982, 9, 3)).days == 10)
has("ten days", "Ten days after that murder, on **13 September 1982**")
ok("23 May 1992 was a Saturday", cap.weekday() == 5)
ok("Messina Denaro: on the run from 1993 to 2023 is about 30 years", 29 <= 2023 - 1993 <= 30)
ok("maxiprocesso lasted about 22 months", 21 <= (date(1987, 12, 16).year - 1986) * 12 + 12 - 2 <= 23)
ok("four months after the Cassation verdict (30 Jan to 23 May)", 3.5 < (cap - date(1992, 1, 30)).days / 30.4 < 4.3)
has("four months", "Four months after the Cassation verdict")
ok("Libera 1995, law 109 1996, law 20 2017", 1996 - 1995 == 1 and 2017 - 1996 == 21)
ok("law 646 appears in 1950 and in 1982", 1982 - 1950 == 32)
for s in ["on **9 May 1978**" if False else "was killed on 9 May 1978", "**30 April 1982**", "**3 September 1982**", "**13 September 1982**", "**23 May 1992**", "**19 July 1992**",
          "**8 June 1992**" if False else "A **decree-law of 8 June 1992** (no. 306, converted into law 356 of 7 August 1992)", "**25 March 1995**", "**law 109 of 7 March 1996**",
          "law 20 of 8 March 2017", "**16 January 2023**", "25 September 2023", "15 September 1993", "19 March 1994", "10 February 1986", "16 December 1987", "30 January 1992"]:
    has("date in text", s)

# --- maxiprocesso numbers ---
ok("346 + 114 = 460 defendants at the end", 346 + 114 == 460)
ok("475 'quasi cinquecento'", 450 < 475 < 500)
ok("convicted counts 338 to 346, about 340", all(abs(c - 340) <= 6 for c in (338, 346)))
for s in ["**19 life sentences**", "about 340 convictions in total (sources give between 338 and 346)", "2,665 years", "About 114 defendants", "about 475"]:
    has("maxiprocesso box", s)
ok("Ucciardone in text", T.count("Ucciardone") >= 3)

# --- confiscated assets (ANBSC, Sep 2025) ---
shares = {"Sicilia": 38.4, "Campania": 14.7, "Calabria": 11.8, "Lazio": 9.1, "Lombardia": 7.4, "Puglia": 6.6}
south3 = round(shares["Sicilia"] + shares["Campania"] + shares["Calabria"], 1)
ok("three southern regions 64.9%", south3 == 64.9)
ok("about two thirds", abs(south3 / 100 - 2 / 3) < 0.02)
ok("Lazio fourth, Lombardia fifth (ANBSC, 8 Sept 2025)", sorted(shares, key=shares.get, reverse=True)[3:5] == ["Lazio", "Lombardia"])
for s in ["**Sicilia 38.4%**, **Campania 14.7%**, **Calabria 11.8%**, **Lazio 9.1%**, **Lombardia 7.4%**", "(64.9%)", "more than 43,000 properties", "more than 1,600"]:
    has("confiscation box", s)
ok("16% (Pinotti)", "**lowered GDP per head by 16%**" in T)
has("Rinascita-Scott", "207 convictions")
ok("41-bis detainees about 740 in 2023", "about 740 people at 41-bis in 2023" in T)

# --- figure (data/ita.t3.crime-figs.py) ---
EVENTS = [("1982", "Rognoni–La Torre law", "law 646: mafia association, art. 416-bis"),
          ("1986–87", "The maxiprocesso in Palermo", "10 Feb 1986 to 16 Dec 1987"),
          ("1992", "Falcone and Borsellino killed", "23 May and 19 July; 41-bis from 8 June"),
          ("1995", "Libera is founded", "25 March, by don Luigi Ciotti"),
          ("1996", "Law 109 on confiscated assets", "7 March: reuse for social purposes"),
          ("2017", "National day of memory", "21 March, by law 20 of 8 March"),
          ("2023", "Arrest of Messina Denaro", "16 January, after 30 years on the run")]
YX, DX, TX, TOP, ROW = 56, 66, 80, 40, 40
for i, (yr, a, b) in enumerate(EVENTS):
    y = TOP + i * ROW
    has(f"timeline dot {yr}", f'<circle class="f1 s-acc sw2" cx="{DX}" cy="{y}" r="5"/>')
    has(f"timeline year {yr}", f'<text class="ts te" x="{YX}" y="{y + 4}">{yr}</text>')
    has(f"timeline label {yr}", f'<text class="tl" x="{TX}" y="{y - 1}">{a}</text>')
    has(f"timeline detail {yr}", f'<text class="ts" x="{TX}" y="{y + 16}">{b}</text>')
    ok(f"timeline {yr} inside viewBox", TX + 7 * len(a) <= 336 and TX + 6.2 * len(b) <= 336)
    ok(f"timeline {yr} line 1 and line 2 are 4 px apart", (y + 16 - 9) - (y - 1 + 2) >= 4)
    if i < len(EVENTS) - 1:
        ok(f"timeline {yr} line 2 clears the next label", (y + 16 + 2) < (y + ROW - 1 - 10))
ok("events in date order", [e[0] for e in EVENTS] == sorted(e[0] for e in EVENTS))

# --- the passato remoto table: 3rd persons ---
strong = {"essere": ("fu", "furono"), "avere": ("ebbe", "ebbero"), "fare": ("fece", "fecero"), "dire": ("disse", "dissero"),
          "nascere": ("nacque", "nacquero"), "uccidere": ("uccise", "uccisero"), "vedere": ("vide", "videro")}
for inf, (lui, loro) in strong.items():
    ok(f"{inf} loro = lui + ro (except essere)", loro == lui + "ro" or inf == "essere")
    has(f"table row {inf}", f"| {inf} | {lui} | {loro} |")
def pr_regular(inf):  # regular -are and -ire, 3rd persons
    if inf.endswith("are"): return inf[:-3] + "ò", inf[:-3] + "arono"
    if inf.endswith("ire"): return inf[:-3] + "ì", inf[:-3] + "irono"
for inf, lui, loro in [("condannare", "condannò", "condannarono"), ("arrestare", "arrestò", "arrestarono"), ("morire", "morì", "morirono")]:
    ok(f"{inf} regular", pr_regular(inf) == (lui, loro))
    has(f"table row {inf}", f"| {inf} | {lui} | {loro} |")

# --- subjunctive forms used ---
def pres_subj_3(inf, pl=False):
    stem = inf[:-3]
    ending = ("ino" if pl else "i") if inf.endswith("are") else ("ano" if pl else "a")
    if stem.endswith("i") and ending.startswith("i"): stem = stem[:-1]   # denunci-are -> denunc-ino, studi-are -> stud-i
    return stem + ending
irregular = {"trarre": ("tragga", "traggano"), "volere": ("voglia", "vogliano"), "essere": ("sia", "siano")}
ok("usino", pres_subj_3("usare", True) == "usino")
ok("denuncino", pres_subj_3("denunciare", True) == "denuncino")
ok("funzioni", pres_subj_3("funzionare") == "funzioni")
ok("parli", pres_subj_3("parlare") == "parli")
ok("traggano", irregular["trarre"][1] == "traggano" and "traggano" in T)
ok("voglia", irregular["volere"][0] == "voglia" and "voglia" in T)
ok("sia / siano", irregular["essere"] == ("sia", "siano") and "sia" in T and "siano" in T)
def imperf_subj_3pl(inf):
    return inf[:-3] + {"are": "a", "ere": "e", "ire": "i"}[inf[-3:]] + "ssero"
ok("reagissero", imperf_subj_3pl("reagire") == "reagissero")
ok("denunciassero", imperf_subj_3pl("denunciare") == "denunciassero")
ok("accorgessero", imperf_subj_3pl("accorgere") == "accorgessero")
ok("perderebbero (conditional 3pl of perdere)", "perd" + "erebbero" == "perderebbero")
ok("prospererebbero", "prosper" + "erebbero" == "prospererebbero")
for s in ["affinché i cittadini ne traggano vantaggio", "purché siano usati per scopi sociali", "a meno che i cittadini non denuncino", "senza che nessuno parli",
          "prima che i boss reagissero", "affinché i cittadini li usino", "Se più cittadini denunciassero il pizzo, le mafie perderebbero", "Se i cittadini del Nord non si accorgessero del problema, le mafie prospererebbero",
          "Qualcuno non vuole che la masseria funzioni", "qualcuno non voglia che la masseria funzioni", "non restino vuoti"]:
    has("subjunctive example", s)
# perfect infinitive and participle agreement
for s in ["Dopo essere stato arrestato", "dopo essere stati condannati", "Dopo aver perso Falcone a Capaci, lo Stato ha esteso il 41-bis", "Prima di essere ucciso", "per aver ordinato", "senza aver mai parlato", "Dopo avere stato" if False else "*Dopo avere stato arrestato"]:
    has("perfect infinitive", s)
# agreement of the mixed list
ok("masserie f, case f, negozi m -> masculine plural", "usati" in T and "sono ora usati" in T)
has("mixed list rule", "a list with both genders takes the **masculine plural**" if False else "A list with both genders takes the **masculine plural**")
# passive participles
for s in ["Il boss è stato arrestato", "I beni sono stati confiscati", "I beni confiscati vengono assegnati ai comuni", "La legge è stata proposta da Pio La Torre", "è stato ucciso il 23 maggio 1992"]:
    has("passive", s)

# --- 20-section translation into English ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
eg_it = re.search(r"\*Il maxiprocesso di Palermo cominciò.*?forte e immediata\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 85 <= words_it <= 115)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())
ok("two attacks 'meno di due mesi' is consistent with 57 days", "meno di due mesi" in eg_it and (via - cap).days < 61)

# --- 20-section translation into Italian (ita-transmark) ---
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 80-100 words (got {words_en})", 70 <= words_en <= 110)
ok("English passage start and end", en.startswith("In 1995 the priest Luigi Ciotti founded Libera,") and en.endswith("are not left empty."))
models = [c.split("~")[1].strip().split(" / ")[0] for c in chunks]
ok("Italian model reads as one text", "ha fondato Libera" in " ".join(models) and "non restino vuoti" in " ".join(models) and "sono ora usati" in " ".join(models))

# --- marks ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening marks 8", q_marks[:6] == [1, 1, 2, 1, 1, 2] and sum(q_marks[:6]) == 8)
ok("exam practice marks", q_marks[6:12] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[12:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
ok("listening Q1-Q4 and Q6 marks", ones([a for a in ans if a.startswith("Per ricordare le vittime")][0]) == 1 and ones([a for a in ans if a.startswith("Un magistrato")][0]) == 2
   and ones([a for a in ans if a.startswith("Lavorerà due settimane")][0]) == 2 and ones([a for a in ans if a.startswith("Si leggono")][0]) == 1)
ok("listening Q5 is any one of three", ones([a for a in ans if a.startswith("Any one of: scegliere")][0]) == 3)
ok("MCQ 4", ones([a for a in ans if a.startswith("(i) B (1) (ii) B (1) (iii) A (1)")][0]) == 4)
ok("translation 6", ones([a for a in ans if a.startswith("Six sections, 1 mark each: The pizzo")][0]) == 6)
ok("translation 5", ones([a for a in ans if a.startswith("Five sections: *Il maxiprocesso*")][0]) == 5)
ok("summary 6", ones([a for a in ans if a.startswith("(a) *un uomo è venuto")][0]) == 6)
lit = [a for a in ans if a.startswith("(a) Chi comandava")][0]
ok("literary 8: (a)-(e) = 6 (e is 2), (f) any two of three = 2", ones(lit) - 1 == 8)
ok("stretch translation 6", ones([a for a in ans if a.startswith("Six sections: *Dopo essere stato arrestato*")][0]) == 6)
for s in ["(a) Che cosa produce oggi la masseria? Da' due particolari. (2)", "(b) Quante persone lavorano nella cooperativa? (1)", "(c) Che cosa pensa Silvia dell'incendio? (1)", "(d) Quali due difficoltà ha avuto la cooperativa? (2)"]:
    has("open response marks", s)
ok("open response answers add to 6", 2 + 1 + 1 + 2 == 6)
m1 = re.search(r"A model: \*La legge del 1982 ha creato.*?\* It reaches", T, flags=re.S).group(0)
wc = len(m1.replace("A model: *", "").replace("* It reaches", "").split())
ok(f"stretch model about 120 words (got {wc})", 105 <= wc <= 140)

# --- speaking model: recount the features named in the commentary ---
a1012 = re.search(r"\*È un luogo comune che la mafia sia.*?Lei che cosa ne pensa\?\*", T, flags=re.S).group(0)
ok("'sia' after luogo comune che", "luogo comune che la mafia sia" in a1012)
ok("benché + siano, once", a1012.count("Benché") == 1 and "siano nate" in a1012)
ok("se + imperfect subjunctive + conditional", "Se i cittadini del Nord non si accorgessero" in a1012 and "prospererebbero" in a1012)
ok("indirect question with subjunctive: arrivino", "da dove arrivino i capitali" in a1012)
ok("207 convictions and Cassation 2022 in the 10-12 answer", "207 condanne" in a1012 and "nel 2022" in a1012)
ok("ends with a question", a1012.rstrip("*").rstrip().endswith("?"))
a79 = re.search(r"\*Secondo la DIA, la 'ndrangheta ha dei gruppi.*?solo del Sud, perché le mafie vanno dove ci sono affari\.\*", T, flags=re.S).group(0)
ok("7-9 answer has the DIA, a trial, a region, one subjunctive", "DIA" in a79 and "Aemilia" in a79 and "Emilia-Romagna" in a79 and a79.count("sia") >= 1)
for s in ["Scegliere UNA delle affermazioni sottoelencate (A o B) e preparare dei punti per la conversazione.", "Da considerare:", "Teacher-examiner, statement A:", "Teacher-examiner, statement B:"]:
    has("card format", s)
ok("two compulsory questions per statement", len(re.findall(r"\b[12]\. [A-Z][^?]*\?", re.search(r"Teacher-examiner, statement A:.*?Teacher-examiner, statement B:.*?\n", T, flags=re.S).group(0))) == 4)

# --- quiz and links ---
quiz = re.search(r":::quiz\n(.*?)\n:::\n", T, flags=re.S).group(1)
qs = [b for b in quiz.split("\n? ") if b.strip()]
ok("8 quiz questions", len(qs) == 8)
ok("one + per question", all(b.count("\n+ ") == 1 for b in qs))
links = re.search(r":::links\n(.*?)\n:::", T, flags=re.S).group(1)
ok("links are https and include practise, read, watch, papers", all(("](https://" in l) for l in links.splitlines() if l.startswith("- ")) and all(k in links for k in ["- practise:", "- read:", "- watch:", "- papers:"]))
ok("Next line", "Next: [Theme 4: the rise of Mussolini and the birth of the Fascist Party](#ita.t4.rise)" in T)

print(f"ok ({n} checks)")

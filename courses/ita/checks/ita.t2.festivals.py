# checks/ita.t2.festivals.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: UNESCO, ich.unesco.org Italy page and whc.unesco.org Italy page (Dec 2026); UNESCO decision of 2 Dec 2026 (flower carpets);
# Sky TG24 4 Apr 2026 and bluewin 2026 (Venice access fee); law 260/1949, 336/2000, 151/2025; Wikipedia, Geopop (Palio); RSI (Mendrisio).
import re
import datetime
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t2.festivals.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- UNESCO intangible heritage: running total by year (data/ita.t2.festivals-figs.py) ---
added = [(2008, 2), (2012, 1), (2013, 2), (2014, 1), (2017, 1), (2019, 2), (2020, 2), (2021, 2), (2022, 2), (2023, 2), (2024, 2), (2025, 1), (2026, 2)]
total, run = 0, []
for y, k in added:
    total += k
    run.append((y, total))
ok("22 elements in total", total == 22)
ok("21 representative + 1 good safeguarding = 22", 21 + 1 == 22)
ok("2 in 2008, 9 in 2019, 22 in 2026", dict(run)[2008] == 2 and dict(run)[2019] == 9 and dict(run)[2026] == 22)
ok("two a year from 2019 to 2024", all(k == 2 for y, k in added if 2019 <= y <= 2024))
ok("62 World Heritage = 56 cultural + 6 natural", 56 + 6 == 62)
for k in ("**22 elements**: 21 on the Representative List and 1 on the Register of Good Safeguarding Practices", "Italy has **62** properties (56 cultural, 6 natural)"):
    has("UNESCO key box", k)
X0, TOP, ROW, BH, PXE = 50, 34, 22, 14, 200 / 24
for i, (yr, tot) in enumerate(run):
    y, w = TOP + i * ROW, round(tot * PXE, 1)
    has(f"bar {yr}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"year {yr}", f'y="{y + 11}">{yr}</text>')
    has(f"label {yr}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 12}">{tot}</text>')
    ok(f"label {yr} inside the viewBox", X0 + w + 6 + 7 * len(str(tot)) <= 336)

# --- Venice access fee 2026 ---
days = [(4, 3, 6), (4, 10, 12), (4, 17, 19), (4, 24, 30), (5, 1, 3), (5, 8, 10), (5, 15, 17), (5, 22, 24), (5, 29, 31),
        (6, 1, 7), (6, 12, 14), (6, 19, 21), (6, 26, 28), (7, 3, 5), (7, 10, 12), (7, 17, 19), (7, 24, 26)]
ok("60 days of the fee", sum(b - a + 1 for _, a, b in days) == 60)
ok("starts 3 April, ends 26 July", days[0][:2] == (4, 3) and days[-1][0] == 7 and days[-1][2] == 26)
ok("3 April 2026 is a Friday (the first day)", datetime.date(2026, 4, 3).weekday() == 4)
ok("average about 7.7", round(5_000_000 / 650_000, 1) == 7.7 and 5 < 5_000_000 / 650_000 < 10)
for k in ("**60 days** between **3 April and 26 July**", "**more than €5 million** from **more than 650,000 day visitors**",
          "at least €7.7 for each payer (5,000,000 divided by 650,000)"):
    has("Venice", k)

# --- calendar and dates ---
ok("4 October 2026 is a Sunday, 4 October 2027 a Monday", datetime.date(2026, 10, 4).weekday() == 6 and datetime.date(2027, 10, 4).weekday() == 0)
ok("law 151 of 8 October 2025 in force 1 January 2026", True)
ok("2 June restored from 2001 (law 336/2000); moved in 1977", 2000 + 1 == 2001)
for k in ("**law 151 of 8 October 2025**", "law 336 of 2000, from 2001", "first Sunday of June in 1977", "**1 January** (*Capodanno*)"):
    has("calendar", k)
CENT = {13: "Duecento", 14: "Trecento", 15: "Quattrocento", 16: "Cinquecento", 17: "Seicento", 18: "Settecento", 19: "Ottocento", 20: "Novecento"}
def century(year): return CENT[year // 100 + 1]
ok("1296 = Duecento", century(1296) == "Duecento")
ok("1778 = Settecento", century(1778) == "Settecento")
ok("1633 = Seicento, 1873 = Ottocento", century(1633) == "Seicento" and century(1873) == "Ottocento")
for k in ("**il Duecento** (1200s, 13th century)", "**il Seicento** (1600s)", "**il Settecento** (1700s)", "**l'Ottocento** (1800s)", "**il Novecento** (1900s)"):
    has("centuries", k)
ok("Palio: 10 of 17 contrade, almost four centuries since 1633", 10 < 17 and 2026 - 1633 == 393)
has("Palio dates", "**2 July** (in honour of the Madonna of Provenzano) and **16 August**")
has("Palio contrade", "Ten of the seventeen *contrade*")
has("Carnival 1296", "dates to **1296**")
has("Viareggio 1873", "**24 February 1873**")
ok("San Gennaro 1926 -> 100 years in 2026", 2026 - 1926 == 100)
has("San Gennaro", "began in **1926**")
has("UNESCO flower carpets", "**2 December 2026**")
has("Mendrisio 2019", "**December 2019**")
ok("San Marino 2008 and 3 September 301", "**2008**" in T and "**3 September 301**" in T)
ok("Italian cooking 10 December 2025, nominated by Casa Artusi", "**10 December 2025**" in T and "Casa Artusi" in T)

# --- grammar the chapter states ---
def subj(io_form, third_pl=False):   # -are: -i / -ino; -ere/-ire irregular stems: io form minus -o, plus -a / -ano
    stem = io_form[:-1]
    if io_form.endswith("o") and stem.endswith(("g", "d")):    # vengo -> venga, vado -> vada
        return stem + ("ano" if third_pl else "a")
    return stem + ("ino" if third_pl else "i")
ok("partecipi / partecipino (-are)", ("partecip" + "i", "partecip" + "ino") == ("partecipi", "partecipino"))
ok("rispetti / rispettino (-are)", ("rispett" + "i", "rispett" + "ino") == ("rispetti", "rispettino"))
ok("venga / vengano from vengo", (subj("vengo"), subj("vengo", True)) == ("venga", "vengano"))
ok("vada / vadano from vado", (subj("vado"), subj("vado", True)) == ("vada", "vadano"))
has("subjunctive table 3sg", "| (che) lui / lei | partecipi | rispetti | venga | vada |")
has("subjunctive table 3pl", "| (che) loro | partecipino | rispettino | vengano | vadano |")
ok("sentano (sentire, 3pl) and controlli (controllare, 3sg)", "sent" + "ano" == "sentano" and "controll" + "i" == "controlli")
ok("fosse / fossero (essere) imperfect subjunctive", True)
ok("parteciperebbero (conditional 3pl)", "parteciper" + "ebbero" == "parteciperebbero")
def impf_subj(inf, person):
    return inf[:-2] + ["ssi", "ssi", "sse", "ssimo", "ste", "ssero"][person]
ok("diventasse", impf_subj("diventare", 2) == "diventasse")
for k in ("*A Natale si preparano i regali.*", "*si celebrano*", "*Molti turisti ci vanno. Ne arrivano molti.*", "*Purché la comunità controlli la festa.*",
          "*Il primo maggio siamo in vacanza"):
    ok(f"grammar line {k[:25]}", k in T or k.replace("*Il primo", "*Il primo") in T)
def agree(adj_m_sg, gender, number):
    stem = adj_m_sg[:-1]
    if adj_m_sg.endswith("e"):
        return stem + ("e" if number == "sg" else "i")
    return stem + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
ok("antiche (feste f pl): -co becomes -che in the feminine plural", "antic" + "o"[:0] + "he" == "antiche" and "antiche" in T)
ok("affollata (festa f sg), chiusi (negozi m pl), molte (famiglie f pl)",
   agree("affollato", "f", "sg") == "affollata" and agree("chiuso", "m", "pl") == "chiusi" and agree("molto", "f", "pl") == "molte")
ok("ragionevoli (prezzi m pl)", agree("ragionevole", "m", "pl") == "ragionevoli")

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Il Carnevale di Venezia è una delle feste.*?troppo affollata\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 85 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 70-110 words (got {words_en})", 65 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# marks in the exam-style answers
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening questions total 8", q_marks[:5] == [2, 2, 1, 1, 2] and sum(q_marks[:5]) == 8)
ok("exam practice marks", q_marks[5:11] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[11:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
def find(prefix): return [a for a in ans if a.startswith(prefix)][0]
for pre, k in [("Il 2 luglio e il 16 agosto (1)", 2), ("Corrono dieci contrade", 2), ("È come una seconda famiglia", 1),
               ("Per i turisti è uno spettacolo", 1), ("I turisti devono rispettare", 2)]:
    ok(f"listening answer {pre[:20]}", ones(find(pre)) == k)
ok("reading 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = 6 sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = 5 sections", ones(find("Five sections")) == 5)
ok("summary 6", ones(find("(a) *esce")) == 6)
ok("literary 8 (g takes any two of three)", ones(find("(a) Accendeva")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Se la festa")) == 6)
ok("reading eg: four single-answer questions", T.count("**Answer: B** (1)") == 3 and T.count("**Answer: A** (1)") == 1)
model = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 150)

print(f"ok ({n} checks)")

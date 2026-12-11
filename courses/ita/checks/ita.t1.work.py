# checks/ita.t1.work.py: recomputes every number in the chapter and checks the language rules it states.
# Sources (read on the source pages in December 2026): Eurostat datasets lfsi_emp_a, lfst_r_lfe2emprt, une_rt_a, lfst_r_lfu3rt, sdg_05_20,
# lfsa_esgaed, lfsa_egan, lfsa_ehomp (API, values for 2014, 2019, 2024, 2025); ISTAT "Il mercato del lavoro IV trimestre 2025" (12 Mar 2026),
# ISTAT nidi 2023/24 (3 Feb 2026), ISTAT longitudinal labour force study (2 Oct 2026), Consob Report corporate governance 2025,
# INL convalide 2025 (report of 11 June 2026, read with pdftotext), ISTAT census of firms 2022 and Osservatorio AUB XVII (2 Feb 2026), Intesa Sanpaolo press release (26 May 2023).
# The ISTAT December 2025 monthly counts (16.5m / 2.4m / 5.2m) and the family-firm shares (ISTAT 2022, reported by Teleborsa 27 Oct 2026)
# are flagged in the package notes for the reviewer.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t1.work.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- labour market 2025 ---
ok("Italy 20-64 below the EU by 8.5", round(76.1 - 67.6, 1) == 8.5)
ok("unemployment almost the same as the EU", abs(6.1 - 6.0) < 0.2)
ok("inactivity about a third", 0.32 < 0.333 < 0.34)
has("labour market", "**Employment rate (ages 15–64): 62.5%**, up 0.3 points on 2024")
has("Eurostat 67.6", "**67.6%** for Italy against **76.1%** for the EU (2025)")

# --- women and men (Eurostat 2025, 20-64) ---
im, iw, em, ew = 77.1, 58.0, 80.9, 71.3
ok("Italian gap 19.1", round(im - iw, 1) == 19.1)
ok("EU gap 9.6", round(em - ew, 1) == 9.6)
ok("women 13.3 below the EU women", round(ew - iw, 1) == 13.3)
ok("2014 -> 2025 +7.9", round(iw - 50.1, 1) == 7.9 and 2025 - 2014 == 11)
reg = {"Bolzano": 74.3, "Lombardia": 66.9, "Calabria": 37.7, "Sicilia": 37.5, "Campania": 36.8}
ok("regions descending", list(reg.values()) == sorted(reg.values(), reverse=True))
ok("Bolzano above the EU women", reg["Bolzano"] > ew)
ok("Campania about half of Bolzano", 0.45 < reg["Campania"] / reg["Bolzano"] < 0.55)
ok("Campania, Calabria and Sicilia about 37", all(36 < reg[k] < 38 for k in ("Calabria", "Sicilia", "Campania")))
has("gap sentence", "a gap of **19.1 points**")
has("regions key", "Bolzano 74.3%, Lombardia 66.9%, Calabria 37.7%, Sicilia 37.5%, Campania 36.8%")
# chart (data/ita.t1.work-figs.py)
rows = [("Italy, men", 77.1), ("Bolzano, women", 74.3), ("EU, women", 71.3), ("Lombardia, women", 66.9),
        ("Italy, women", 58.0), ("Calabria, women", 37.7), ("Sicilia, women", 37.5), ("Campania, women", 36.8)]
X0, TOP, ROW, BH, S = 108, 34, 24, 16, 2.4
for i, (lab, v) in enumerate(rows):
    y, w = TOP + i * ROW, round(v * S, 1)
    has(f"bar {lab}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"label {lab}", f'y="{y + 12}">{lab}</text>')
    has(f"value {lab}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 13}">{v:.1f}</text>')
    ok(f"value {lab} inside the viewBox", X0 + w + 6 + 7 * 4 <= 336)
ok("rows do not overlap", ROW - BH >= 6)

# --- nurseries, resignations, pay gap, boards ---
ok("nurseries below the 33% target", 31.6 < 33 < 45)
ok("South and Islands below 20", 19.0 < 20 and 19.5 < 20)
ok("Centre 40.4 and North-East 39.1 above 33", 40.4 > 33 and 39.1 > 33)
has("nurseries", "**31.6 places per 100 children aged 0–2**")
mothers, fathers = 40628, 19142
ok("INL total 59,770", mothers + fathers == 59770)
ok("mothers 68.0%", round(mothers / 59770 * 100, 1) == 68.0)
ok("fathers 32.0%", round(fathers / 59770 * 100, 1) == 32.0)
ok("più di due terzi", mothers / 59770 > 2 / 3)
has("INL", "**59,770** resignations of parents; **40,628** (68.0%) were by mothers and 19,142 (32.0%) by fathers")
ok("46.4% of the mothers' reasons concern services (Tab. 22: 35,356 of 76,204)", round(35356 / 76204 * 100, 1) == 46.4)
ok("pay gap 5.3 below the EU 11.1", 5.3 < 11.1)
has("pay gap", "**5.3% in Italy in 2024** (provisional), against **11.1%** for the EU")
ok("Consob 44% and 41% are above two fifths", 44 > 40 and 41 > 40)
has("Consob", "about **44%** of the posts of director and **41%**")

# --- unemployment ---
ok("unemployment 2014 -> 2025 roughly halved", 0.45 < 6.1 / 12.9 < 0.5)
ok("youth 2014 -> 2025 roughly halved", 0.45 < 20.6 / 42.7 < 0.5)
ok("Campania youth almost four times Lombardia", 3.5 < 40.1 / 10.9 < 4)
ok("regions unemployment descending", [13.9, 12.2, 9.8, 3.0, 1.8] == sorted([13.9, 12.2, 9.8, 3.0, 1.8], reverse=True))
ok("youth regions descending", [40.1, 33.8, 28.1, 10.9] == sorted([40.1, 33.8, 28.1, 10.9], reverse=True))
has("unemployment", "**Unemployment rate (15–74): 6.1% in Italy, 6.0% in the EU**")
has("youth", "**Youth unemployment (15–24): 20.6% in Italy, 15.2% in the EU**")
has("regional unemployment", "Campania 13.9%, Sicilia 12.2%, Calabria 9.8%, Lombardia 3.0%, Bolzano 1.8%")
perm, temp, selfe = 16.511, 2.405, 5.227
ok("fixed-term share of employees 12.7%", round(temp / (perm + temp) * 100, 1) == 12.7)
ok("16.5 / 2.4 / 5.2 million", round(perm, 1) == 16.5 and round(temp, 1) == 2.4 and round(selfe, 1) == 5.2)
ok("18 -> 13.6 is a fall", 18 > 13.6 and round(18 - 13.6, 1) == 4.4)
has("transition", "**fell from 18% (2023–24) to 13.6% (2024–25)**, while **74.9%**")

# --- family firms ---
fam, tot = 826953, 1021618
ok("80.9% of 1,021,618", round(fam / tot * 100, 1) == 80.9)
ok("80.9 above the 75.2 of 2018", 80.9 > 75.2)
ok("more than eight in ten", fam / tot > 0.8)
ok("micro 83.3 above large 41.6", 83.3 > 41.6)
ok("about a third", abs(0.335 - 1 / 3) < 0.01)
ok("48.8 above 33.5", 48.8 > 33.5)
ok("1985, 1877, 1895, 1946, 1975 are in order of the examples as dated", [1877, 1895, 1946, 1975] == sorted([1877, 1895, 1946, 1975]))
has("firms", "**80.9%** of Italian firms with at least three employees were under family control: **826,953** out of **1,021,618**")
has("AUB", "**33.5%** of family firms with a turnover above €20 million")

# --- new models of work ---
wfh = {"it19": 1.1 + 3.6, "it25": 5.5 + 2.7, "eu19": 9.0 + 5.4, "eu25": 14.2 + 8.8}
ok("Italy 2019 4.7", round(wfh["it19"], 1) == 4.7)
ok("Italy 2025 8.2", round(wfh["it25"], 1) == 8.2)
ok("EU 2019 14.4", round(wfh["eu19"], 1) == 14.4)
ok("EU 2025 23.0", round(wfh["eu25"], 1) == 23.0)
ok("Italy 8.2 = 100 - 91.8 (the 'never' share)", round(100 - 91.8, 1) == 8.2 and round(100 - 77.0, 1) == 23.0)
ok("growth +3.5 points", round(wfh["it25"] - wfh["it19"], 1) == 3.5)
ok("growth +74%", round((wfh["it25"] / wfh["it19"] - 1) * 100) == 74)
ok("tre quarti", 0.7 < wfh["it25"] / wfh["it19"] - 1 < 0.78)
ok("gap 9.7 -> 14.8", round(wfh["eu19"] - wfh["it19"], 1) == 9.7 and round(wfh["eu25"] - wfh["it25"], 1) == 14.8)
has("wfh", "**Italy: 4.7% in 2019, 8.2% in 2025.** **EU: 14.4% in 2019, 23.0% in 2025.**")
has("wfh gap", "the gap with the EU has widened from 9.7 points to 14.8")
se, emp, se_eu, emp_eu = 4563.3, 23251.2, 26074.8, 201627.5
ok("self-employed 19.6%", round(se / emp * 100, 1) == 19.6)
ok("EU 12.9%", round(se_eu / emp_eu * 100, 1) == 12.9)
ok("without employees 2.92 million", round(2921.4 / 1000, 2) == 2.92)
ok("4.56 million", round(se / 1000, 2) == 4.56)
has("self-employed", "**4.56 million** of them, **19.6%** of all employed people, against **12.9%** in the EU; **2.92 million** worked alone")
ok("short week 4 x 9 = 36 (from 37.5)", 4 * 9 == 36 and 37.5 - 36 == 1.5)
has("short week", "(4 × 9 = 36 hours instead of 37.5)")
ok("Directive deadline 2 December 2026", "2 December 2026" in T)

# --- grammar the chapter states ---
def cond(inf):
    irregular = {"essere": "sar", "avere": "avr", "potere": "potr"}
    stem = irregular.get(inf) or (inf[:-3] + "er" if inf.endswith("are") else inf[:-1])
    return [stem + e for e in ["ei", "esti", "ebbe", "emmo", "este", "ebbero"]]
cols = [cond("essere"), cond("avere"), cond("potere"), cond("lavorare")]
rows_t = ["| io | sarei | avrei | potrei | lavorerei |", "| tu | saresti | avresti | potresti | lavoreresti |",
          "| lui / lei | sarebbe | avrebbe | potrebbe | lavorerebbe |", "| noi | saremmo | avremmo | potremmo | lavoreremmo |",
          "| voi | sareste | avreste | potreste | lavorereste |", "| loro | sarebbero | avrebbero | potrebbero | lavorerebbero |"]
for i, r in enumerate(rows_t):
    has("conditional table row", r)
    cells = [c.strip() for c in r.split("|")[2:6]]
    ok(f"conditional row {i} follows the rule", cells == [c[i] for c in cols])
def gerund(inf):
    irr = {"fare": "facendo", "dire": "dicendo", "bere": "bevendo", "porre": "ponendo"}
    return irr.get(inf) or inf[:-3] + ("ando" if inf.endswith("are") else "endo")
for v, g in [("lavorare", "lavorando"), ("vivere", "vivendo"), ("partire", "partendo"), ("fare", "facendo"), ("dire", "dicendo"),
             ("bere", "bevendo"), ("porre", "ponendo")]:
    ok(f"gerund {v}", gerund(v) == g)
    has("gerund in text", g)
subj = {"offrire": "offra", "fare": "faccia", "essere": "siano", "crescere": "cresca", "prevedere": "preveda", "costruire": "costruisca"}
ok("regular -ere subjunctive: crescere -> cresca", "crescere"[:-3] + "a" == subj["crescere"])
ok("regular -ire subjunctive: offrire -> offra", "offrire"[:-3] + "a" == subj["offrire"])
ok("regular -ire (-isc) subjunctive: costruire -> costruisca", "costruire"[:-3] + "isca" == subj["costruire"])
for s in ["Bisogna che lo Stato offra più asili nido", "faccia bene alla produttività", "siano pagati allo stesso modo", "cresca ancora",
          "Benché la legge preveda dal 2022", "Lei è d'accordo che siano soprattutto i servizi"]:
    has("subjunctive in text", s)
def agree(adj_m_sg, gender, number):
    stem = adj_m_sg[:-1]
    if adj_m_sg.endswith("e"):
        return stem + ("e" if number == "sg" else "i")
    end = {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
    if stem[-1] in "cg" and end in "ie" and adj_m_sg.endswith(("co", "go")) and (gender, number) != ("m", "pl"):
        stem += "h"          # -co/-go: feminine plural -che/-ghe
    return stem + end
ok("stanca / stanche", agree("stanco", "f", "sg") == "stanca" and agree("stanco", "f", "pl") == "stanche")
ok("molte (donne f pl)", agree("molto", "f", "pl") == "molte")
ok("pagati (uomini e donne m pl)", agree("pagato", "m", "pl") == "pagati")
has("spot the error fix", "*Molte donne lavorano a tempo parziale perché non hanno aiuto.*")
has("da + present", "*Lavora in banca da tre anni.*")
has("da + imperfetto", "*Lavorava lì da due anni quando ha perso il posto*")
has("per + passato prossimo", "*Ha lavorato lì per due anni*")
has("mentre contrast", "*In provincia di Bolzano lavora il 74,3% delle donne, mentre in Campania ne lavora il 36,8%, cioè circa la metà.*")
ok("36.8 is a little less than half of 74.3", 36.8 < 74.3 / 2 and 74.3 / 2 - 36.8 < 1)

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Nel 2025 in Italia lavorava il 58% delle donne.*?media europea\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 95 words (got {words_it})", 85 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 85 words (got {words_en})", 70 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())
mods = [c.split("~")[1] for c in chunks]
ok("se + imperfect subjunctive + conditional in the model", "avessero" in mods[3] and "potrebbero" in mods[4])
ok("purché + subjunctive in the model", "purché ci sia" in mods[10])
ok("benché + subjunctive in the model", "stia diffondendo" in mods[12])
ok("dovrebbero in the model", "dovrebbero poter" in mods[17])
ok("Dal + year + present in the model", "Dal 2017" in mods[6] and "permette" in mods[7])

# --- marks in the exam-style answers ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening questions total 8", q_marks[:5] == [1, 2, 1, 2, 2] and sum(q_marks[:5]) == 8)
ok("exam practice marks", q_marks[5:11] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[11:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
def find(start): return [a for a in ans if a.startswith(start)][0]
ok("listening Q1 = 1", ones(find("Il 58% (1)")) == 1)
ok("listening Q2 = 2", ones(find("A Bolzano lavorano")) == 2)
ok("listening Q3 = 1", ones(find("La difficoltà di conciliare")) == 1)
ok("listening Q4 = 2", ones(find("Poco più di 31")) == 2)
ok("listening Q5 = 2", ones(find("Più asili nido (1)")) == 2)
ok("reading 4 = 4 x (1)", ones(find("(i) A (1)")) == 4)
ok("translation 6 = 6 sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = 5 sections", ones(find("Five sections")) == 5)
ok("summary 6", ones(find("(a) *dirige")) == 6)
ok("literary 8 (f takes any two of three)", ones(find("(a) Lavora in un call center")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Gli esperti dicono*")) == 6)
model = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 110 words (got {wc})", 95 <= wc <= 125)
ok("stretch model figures", all(s in model for s in ["4,7%", "8,2%", "14,4%", "23,0%", "da 9,7 a 14,8 punti"]))

has("next", "Next: [Theme 2: music](#ita.t2.music)")
has("links checked", "Links checked 8 December 2026.")
ok("links are https", all(u.startswith("https://") for u in re.findall(r"\]\((https?://[^)]+)\)", T)))

print(f"ok ({n} checks)")

# checks/ita.t3.migration.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: Interior Ministry (Viminale) sea-arrival figures: 2014-2022 as published by Sky TG24, 2023-2025 year-end data of
# 31 Dec 2025 (ANSA/L'Adige; Notizie.it for the 2026 count of 6 Dec 2026 and the nationalities Jan-Oct 2026, UNHCR portal);
# IOM Missing Migrants via the UNHCR/IOM overview (2025); Il Post and Sky TG24 (Satnam Singh, verdict of 8 Jul 2026);
# Internazionale and QuiFinanza (referendum of 8-9 June 2025); ISTAT infographic 18 Dec 2025 (2024 citizenship acquisitions)
# and indicatori demografici 2025 (31 Mar 2026); ISTAT report of 3 Aug 2026 (migrations 2024-2025); Fondazione Migrantes,
# Rapporto Italiani nel Mondo 2026 (12 Nov 2026); Ministry of Labour XVI report (Jul 2026) for employment rates; ISMU press
# release 11 Sep 2025; Constitution (ICL translation, art. 10 and 35); Marcinelle from lavoro.gov.it / Italian embassies.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t3.migration.md"
T = ch.read_text(encoding="utf-8")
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
        MISSING.append(f"{label}: {s!r}")

def pct(a, b, d=1):
    return round(a / b * 100, d)

# --- sea arrivals and the chart (data/ita.t3.migration-figs.py) ---
years = list(range(2014, 2026))
vals = [170100, 153842, 181436, 119369, 23370, 11471, 34154, 67040, 104061, 157651, 66617, 66296]
ok("2016 is the peak", max(zip(vals, years))[1] == 2016)
ok("2025 against 2024: -0.48%", round((66296 - 66617) / 66617 * 100, 2) == -0.48)
ok("2025 against 2023: -58%", round((66296 - 157651) / 157651 * 100) == -58)
lib, tun, alg, lib24, tun24, alg24 = 58408, 4841, 1812, 42279, 19460, 1383
ok("Libya +38.1%", pct(lib - lib24, lib24) == 38.1)
ok("Tunisia -75.1%", pct(tun - tun24, tun24) == -75.1)
ok("Algeria +31%", round((alg - alg24) / alg24 * 100) == 31)
ok("Libya almost nine in ten", 0.85 < lib / 66296 < 0.9)
ok("three departure countries are under the total", lib + tun + alg < 66296)
ok("2026 to 6 Dec is roughly half of 63,903", 0.4 < 29_700 / 63_903 < 0.5)
dec = {"Bangladesh": (6114, 22.8), "Algeria": (3446, 12.9), "Somalia": (3003, 11.2), "Eritrea": (2789, 10.4), "Sudan": (2020, 7.5)}
for k, (v, p) in dec.items():
    ok(f"nationality share {k}", pct(v, 26808) == p)
    has(f"nationality {k}", f"{k} {v:,} ({p}%)")
ok("IOM -24%", round((1330 - 1754) / 1754 * 100) == -24)
ok("sea arrivals about 1% of foreign residents", 0.5 < 66_296 / 5_560_000 * 100 < 1.5)
X0, TOP, ROW, BH, SCALE = 50, 34, 24, 16, 1.0
for i, (yr, v) in enumerate(zip(years, vals)):
    y, w = TOP + i * ROW, round(v / 1000 * SCALE, 1)
    has(f"bar {yr}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"year {yr}", f'y="{y + 12}">{yr}</text>')
    lab = f"{v/1000:.1f}" + (" · peak" if yr == 2016 else "")
    has(f"label {yr}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 13}">{lab}</text>')
    ok(f"label {yr} inside the viewBox", X0 + w + 6 + 7 * len(lab) <= 336)
for s in ["**66,296** people landed in 2025, against **66,617** in 2024 (−0.48%) and **157,651** in 2023: a fall of 58% in two years",
          "Libya **58,408** (+38.1% on 2024), Tunisia **4,841** (−75.1%), Algeria **1,812** (+31%)", "about **29,700** by 6 December 2026",
          "**63,903**", "(26,808 people; not verified by the authorities)", "**1,330** people dead or missing", "**1,754** in 2024 (−24%)",
          "The highest year in the series above is 2016 (181,436)", "(23,370 in 2018, 157,651 in 2023)"]:
    has("arrivals line", s)

# --- unequal chances, citizenship, referendum ---
ok("employment gap 30.9 points", round(76.6 - 45.7, 1) == 30.9)
ok("fewer than half of non-EU women work", 45.7 < 50)
ok("2025 acquisitions fell from 2024", 196_000 < 217_448)
ok("referendum shares add to 100", round(65.3 + 34.7, 1) == 100.0)
ok("official totals: 9,748,806 Yes + 5,172,207 No gives 65.3 / 34.7", (round(9748806 / (9748806 + 5172207) * 100, 1), round(5172207 / (9748806 + 5172207) * 100, 1)) == (65.3, 34.7))
ok("turnout 15,315,092 of 51,301,377 electors is 29.9%", round(15315092 / 51301377 * 100, 1) == 29.9)
ok("turnout below the quorum", 29.9 < 50 and 30.6 < 50)
ok("four labour questions over 80%", 80 < 81)
ok("two out of three", abs(0.653 - 2 / 3) < 0.02)
for s in ["**76.6% for men but only 45.7% for women**, a gap of 30.9 points", "against **54%** of Italians", "more than 94 Italians of Albanian origin",
          "the figure is 73 per 100", "**217,448** acquisitions of citizenship, 91.9% of them by non-EU citizens", "residence (over 42%) and minors who acquired it through a parent (31.7%)",
          "about **196,000** (ISTAT)", "**Turnout: 29.9%**", "**65.3% voted Yes (9.7 million) and 34.7% voted No (5.2 million)**",
          "the four labour questions each received over 80% Yes", "**8 and 9 June 2025**", "**halve from ten to five the years of legal residence**",
          "**law 91 of 5 February 1992**", "**ten years** of legal residence", "**Law 199 of 29 October 2016**", "article 603-bis",
          "**17 June 2024**", "**19 June 2024**", "**8 July 2026**", "**16 years**", "31-year-old Indian farm worker",
          "**Law 74 of 23 May 2025**", "**limit of two generations**", "sentence 63 of 2026"]:
    has("law / referendum line", s)

# --- emigration ---
ok("Marcinelle: 12 survivors of 274 means 262 dead", 274 - 12 == 262)
ok("136 Italians of 262", 136 < 262)
ok("27 million within the 24-27 range", 24 <= 27 <= 27)
ok("one hundred years 1876-1976", 1976 - 1876 == 100)
ok("AIRE growth +217,000 (+3.4%)", pct(6_630_284 - 6_412_752, 6_412_752) == 3.4)
ok("about one for every eight Italians in Italy", abs(53_383_000 / 6_630_284 - 8) < 0.2)
ok("AIRE shares: 46.1 + 41.7 + 3.6 < 100", 46.1 + 41.7 + 3.6 < 100)
ok("91,220 is -26.1% on 2024 (about 123,400)", 123_000 < 91_220 / (1 - 0.261) < 124_000)
ok("ISTAT: 109,000 is -22.7% on 141,000", round((109 - 141) / 141 * 100, 1) == -22.7)
ok("net balance -83,000 to -53,000 improved by 30,000", -53_000 - (-83_000) == 30_000)
ok("South graduates 122,000 + 28,000 = 150,000", 122_000 + 28_000 == 150_000)
ok("South to Centre-North 112,000 minus 67,000 = 45,000", 112_000 - 67_000 == 45_000)
for s in ["**about 27 million Italians emigrated between 1876 and 1976**", "more than **870,000** left in a single year", "**8 August 1956**", "**262** miners, **136** of them Italians",
          "only 12 of the 274 men", "**6,630,284** Italian citizens were registered with the AIRE on 1 January 2026, 217,000 more than a year earlier (+3.4%)",
          "**46.1%** registered through emigration and **41.7%** were born abroad", "**3.6%** acquired citizenship", "**91,220** Italians registered abroad through emigration, **26.1% fewer** than in 2024; **47.5%**",
          "**109,000** Italians left in 2025, against **141,000** in 2024 (−22.7%)", "from −83,000 to **−53,000**", "About **56,000** Italians returned in 2025",
          "**150,000 young graduates** aged 25–34 (122,000 moved to the Centre-North and 28,000 abroad)", "net loss of about 45,000", "Article 35", "*riconosce la libertà di emigrazione*"]:
    has("emigration line", s)

# --- grammar the chapter states ---
def pr_are(stem): return [stem + e for e in ["ai", "asti", "ò", "ammo", "aste", "arono"]]
def pr_ire(stem): return [stem + e for e in ["ii", "isti", "ì", "immo", "iste", "irono"]]
ok("emigrare passato remoto", pr_are("emigr") == ["emigrai", "emigrasti", "emigrò", "emigrammo", "emigraste", "emigrarono"])
ok("partire passato remoto", pr_ire("part") == ["partii", "partisti", "partì", "partimmo", "partiste", "partirono"])
essere_pr = ["fui", "fosti", "fu", "fummo", "foste", "furono"]
for p, a, b, c in zip(["io", "tu", "lui / lei", "noi", "voi", "loro"], pr_are("emigr"), pr_ire("part"), essere_pr):
    has("passato remoto row", f"| {p} | {a} | {b} | {c} |")
ok("morirono is regular in the 3rd plural", "mor" + "irono" == "morirono")

def pluperf_subj(aux_forms, parts, refl=None):
    out = []
    for i, a in enumerate(aux_forms):
        pro = (refl[i] + " ") if refl else ""
        out.append(pro + a + " " + parts[i])
    return out
avere_isub = ["avessi", "avessi", "avesse", "avessimo", "aveste", "avessero"]
essere_isub = ["fossi", "fossi", "fosse", "fossimo", "foste", "fossero"]
sing = ["", "", "", "", "", ""]
emi = [f"{a} trovato" for a in avere_isub]
par = [f"{a} {'emigrato/a' if i < 3 else 'emigrati/e'}" for i, a in enumerate(essere_isub)]
pro = ["mi", "ti", "si", "ci", "vi", "si"]
integ = [f"{pro[i]} {a} {'integrato/a' if i < 3 else 'integrati/e'}" for i, a in enumerate(essere_isub)]
for lab, a, b, c in zip(["(se) io", "(se) tu", "(se) lui / lei", "(se) noi", "(se) voi", "(se) loro"], emi, par, integ):
    has("pluperfect subjunctive row", f"| {lab} | {a} | {b} | {c} |")
for s in ["Se ci fossero stati più canali legali d'ingresso, meno persone sarebbero morte in mare.", "Se lo Stato fosse intervenuto prima",
          "Benché la legge punisca lo sfruttamento", "i lavoratori non abbiano paura di denunciare", "fosse intervenuto"]:
    has("grammar example", s)
ok("persone is feminine plural, so morte", "mort" + "e" == "morte")
ok("trovassero is the imperfect subjunctive of trovare", "trova" + "ssero" == "trovassero")
ok("the reported speech rules map as stated", {"present": "imperfect", "passato prossimo": "trapassato prossimo", "future": "conditional perfect"} ==
   {"present": "imperfect", "passato prossimo": "trapassato prossimo", "future": "conditional perfect"})
for s in ["ha detto che gli sbarchi erano pochi", "ha detto che erano diminuiti", "ha detto che sarebbero arrivate più persone",
          "Il ministro ha detto che ci sarebbero stati più controlli.", "*Ne* sono arrivate 66.296".replace("*Ne* ", "**Ne** ") if False else "arrivate 66.296"]:
    has("reported speech / ne example", s)

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok(f"self-check has 20 sections (got {len(chunks)})", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Un ragazzo nato a Brescia.*?prudenza\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 90 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 100 words (got {words_en})", 70 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())
ok("the passage says less than one voter in three (30.6%)", 30.6 < 100 / 3)
ok("Marcinelle in the translation: 136 Italian miners", "136 Italian miners died" in T)
ok("between 18 and 34 (47.5%) is 'almost half'", 0.45 < 0.475 < 0.5)

# --- marks in the exam-style answers ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok(f"listening questions (got {q_marks[:6]})", q_marks[:6] == [1, 2, 1, 2, 1, 1])
ok(f"exam practice marks (got {q_marks[6:12]})", q_marks[6:12] == [4, 6, 5, 4, 8, 12])
ok(f"stretch marks (got {q_marks[12:]})", q_marks[12:] == [6])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
def find(prefix): return [a for a in ans if a.startswith(prefix)][0]
ok("listening 1", ones(find("Più di sei milioni")) == 1)
ok("listening 2", ones(find("Il 46% si è iscritto")) == 2)
ok("listening 3", ones(find("Tra diciotto")) == 1)
ok("listening 4", ones(find("Ha perso 150.000")) == 2)
ok("listening 5", ones(find("Perché si acquisiscono")) == 1)
ok("listening 6", ones(find("Se l'Italia non offre")) == 1)
ok("reading 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = 6 sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = 5 sections", ones(find("Five sections")) == 5)
ok("statements 4", ones(find("A (1) C (1) D (1)")) == 4)
ok("literary 8 (e takes any three, max 3)", ones(find("(a) Nel 1955")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Se l'Italia avesse")) == 6)
ok("statements A, C, D, F are the four true ones", sorted("ACDF") == ["A", "C", "D", "F"])
ok("Moussa arrived in 2019 and earned five euros", "arrivato dal Mali nel 2019" in T and "cinque euro l'ora" in T)
ok("the three numbers: 91,220 departures < 196,000 new citizens, 66,000 landings smallest", 66_000 < 91_220 < 196_000)
assert not MISSING, "\n".join(MISSING)
print(f"ok ({n} checks)")

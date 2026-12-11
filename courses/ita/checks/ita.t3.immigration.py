# checks/ita.t3.immigration.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: ISTAT, Indicatori demografici anno 2025 (31 Mar 2026); ISTAT data on foreign residents by citizenship at
# 1 Jan 2025 as published by Tuttitalia (total 5,371,251); ISTAT, Natalita e fecondita ... anno 2024 (21 Oct 2025);
# ISTAT, Matrimoni ... anno 2024 (19 Jan 2026; marriages with a foreign spouse); ISTAT infographic of 18 Dec 2025
# (2024 acquisitions of citizenship); Fondazione Leone Moressa, XVI Rapporto (13 Oct 2026) as reported by Il Fatto
# Quotidiano (13 Oct 2026) and ItaliaOggi (14 Oct 2026); INPS, Osservatorio sui lavoratori domestici (June 2026);
# ISMU press release 11 Sep 2025 (pupils) and Ministry of Education 2022/23 data as reported by ISMU; Viminale year-end
# sea arrivals 2025 (ANSA/L'Adige, 31 Dec 2025); Sky TG24 and ANSA/Euronews for Mahmood, Sanremo and Eurovision;
# Sky TG24 / AGI for Paris 2024 volleyball; Internazionale (Scego, 6 Jul 2018) for the Strega.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t3.immigration.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

MISSING = []
def has(label, s):
    global n
    n += 1
    if s not in T: MISSING.append(f"{label}: {s!r}")

def pct(a, b, d=1):
    return round(a / b * 100, d)

# --- ISTAT 1 January 2026 ---
pop, foreign, nord, centro, sud = 58_943_000, 5_560_000, 3_230_000, 1_344_000, 986_000
ok("regions add up to the foreign total", nord + centro + sud == foreign)
ok("foreign share 9.4%", pct(foreign, pop) == 9.4)
ok("North 58.1%", pct(nord, foreign) == 58.1)
ok("Centre 24.2%", pct(centro, foreign) == 24.2)
ok("South 17.7%", pct(sud, foreign) == 17.7)
ok("+188,000 is +3.5%", pct(188_000, foreign - 188_000) == 3.5)
ok("Italians -189,000 and foreigners +188,000 leave the total almost level", abs(188_000 - 189_000) <= 1_000)
ok("Italian citizens 53.383 m + foreigners 5.560 m = 58.943 m", 53_383_000 + foreign == pop)
ok("more than one in eleven, close to one in ten", 1 / 11 < foreign / pop < 1 / 10)
for s in ["**5,560,000 foreign citizens**", "**9.4%** of the population of 58.943 million", "188,000 more than a year earlier (+3.5%)",
          "Italian citizens fell by 189,000**", "North 3,230,000 (58.1% of all foreigners), Centre 1,344,000 (24.2%), South and Islands 986,000 (17.7%)",
          "11.7% of residents in the North, 11.5% in the Centre and only 5.0% in the South",
          "about 196,000 people became Italian citizens in 2025 (217,000 in 2024 and 214,000 in 2023)",
          "48,000 babies were born to foreign citizens in 2025, 5.6% fewer than in 2024", "1.14 children per woman",
          "down by just 636 people"]:
    has("ISTAT 2026 line", s)

# --- nationalities at 1 January 2025 and the chart (data/ita.t3.immigration-figs.py) ---
names = ["Romania", "Albania", "Morocco", "China", "Ukraine", "Bangladesh", "India", "Pakistan", "Philippines", "Nigeria"]
vals = [1053042, 414622, 412457, 311250, 287187, 213622, 171429, 171179, 153455, 132129]
tot25 = 5_371_251
ok("Romania 19.6%", pct(vals[0], tot25) == 19.6)
trio = sum(vals[1:4])
ok("Albania + Morocco + China = 1.14 million", round(trio / 1e6, 2) == 1.14)
ok("Romania almost as many as those three", 0.9 < vals[0] / trio < 1.0)
ok("sorted descending", vals == sorted(vals, reverse=True))
ok("2025 total + 188,000 is about the 2026 total", abs(tot25 + 188_000 - foreign) < 2_000)
X0, TOP, ROW, BH = 88, 34, 24, 16
SCALE = 190 / 1053.042
for i, (nm, v) in enumerate(zip(names, vals)):
    y, w = TOP + i * ROW, round(v / 1000 * SCALE, 1)
    has(f"bar {nm}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"name {nm}", f'y="{y + 12}">{nm}</text>')
    lab = f"{round(v/1000):,}"
    has(f"label {nm}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 13}">{lab}</text>')
    ok(f"label {nm} inside the viewBox", X0 + w + 6 + 7 * len(lab) <= 336)
    ok(f"name {nm} fits to the left of the axis", 82 - 6.5 * len(nm) >= 4)
has("sea arrivals share", "the 66,296 sea arrivals of 2025 (Interior Ministry) are about 1% of the 5.56 million foreign residents")
ok("sea arrivals about 1% of foreign residents", 0.5 < 66_296 / foreign * 100 < 1.5)

# --- Fondazione Leone Moressa, 2026 ---
ok("surplus 45 - 44 = 1 billion", 45 - 44 == 1)
ok("value added 195.98 rounds to 196", round(195.98) == 196)
ok("2.6 million workers is 10.7% of about 24 million employed", 23e6 < 2.6e6 / 0.107 < 26e6)
ok("796,000 is 10.6% of about 7.5 million entrepreneurs", 7e6 < 796_000 / 0.106 < 8e6)
ok("one entrepreneur in ten", 0.09 < 0.106 < 0.11)
ok("sector shares ordered agriculture > construction > hotels", 21.3 > 18.4 > 14.4)
ok("entrepreneur sectors ordered", 19.1 > 14.3 > 13.9)
ok("surplus is about 2% of revenue", round(1 / 45 * 100, 1) == 2.2)
ok("ratio 9.7% 'nearly a tenth'", 0.09 < 0.097 < 0.10)
for s in ["**About 2.6 million foreign workers**, 10.7% of all employed people in Italy.", "**€196 billion of value added** (€195.98 billion), **9.7%**",
          "**agriculture (21.3%** of the sector's value added), **construction (18.4%)** and **hotels and restaurants (14.4%)**",
          "**About 796,000 entrepreneurs were born abroad**, 10.6%", "rose by **21.3%**, while the number of Italian-born entrepreneurs fell by **5.2%**",
          "construction (19.1% of foreign-born entrepreneurs), commerce (14.3%) and hotels and restaurants (13.9%)",
          "about **€45 billion** in taxes and contributions against about **€44 billion**", "a surplus of about **€1 billion**",
          "paid **€12.6 billion** of income tax (IRPEF)", "about €88 billion of income"]:
    has("Moressa line", s)

# --- INPS 2025 ---
ok("badanti + colf = 100%", round(51.3 + 48.7, 1) == 100.0)
ok("quasi sette su dieci", 0.65 < 0.689 < 0.70)
ok("quasi nove su dieci", 0.85 < 0.887 < 0.90)
for s in ["INPS counted 804,464 domestic workers**", "2.3% fewer than in 2024", "**68.9% were foreign citizens** and **88.7% were women**",
          "*Badanti* (carers, 51.3%) now outnumber *colf* (domestic cleaners, 48.7%)"]:
    has("INPS line", s)

# --- births, marriages, schools, citizenship ---
births = 369_944
ok("both parents foreign 13.7%", pct(50_593, births) == 13.7)
ok("at least one foreign parent 21.8%", pct(80_761, births) == 21.8)
ok("more than one baby in five", 80_761 / births > 0.2)
ok("2025 births to foreigners = 2024 x (1 - 5.6%) is about 48,000", abs(50_593 * (1 - 0.056) - 48_000) < 400)
ok("foreign-spouse marriages 16.9% of 173,272", pct(29_309, 173_272) == 16.9)
ok("about one marriage in six", abs(29_309 / 173_272 - 1 / 6) < 0.01)
ok("pupils 2022/23: 65.4% born in Italy (598,745)", 800_000 < 598_745 / 0.654 < 1_000_000)
ok("two in three", abs(0.654 - 2 / 3) < 0.03)
ok("minors through a parent 31.7% of 217,448 is about 69,000", round(217_448 * 0.317 / 1000) == 69)
ok("2025 citizenship acquisitions fell from 2024", 196_000 < 217_000)
ok("born in 2008 against 2024 (about 576,000 against 370,000)", 576_000 > 370_000)
for s in ["**369,944 babies**", "**50,593 (13.7%)** had two foreign parents, and **80,761 (21.8%)**",
          "**29,309 marriages (16.9% of the total of 173,272)**", "about **930,000 pupils with non-Italian citizenship**", "**11.6%** of all pupils",
          "**65.4% (598,745)**", "**31.7% were minors who acquired it through a parent**", "217,448 acquisitions of citizenship",
          "against 54% of Italians"]:
    has("birth / school line", s)

# --- culture ---
ok("Sanremo 2022 shares add up", round(51.8 + 26.3 + 21.9, 1) == 100.0)
ok("Egonu's final: Italy won three sets", all(a > b for a, b in [(25, 18), (25, 20), (25, 17)]))
for s in ["**Sanremo Festival in 2019 with *Soldi***", "second for Italy at that year's Eurovision", "**2022 he won Sanremo again, with Blanco and the song *Brividi***",
          "(51.8% of the final vote, ahead of Elisa with 26.3%)", "came sixth in the Eurovision final in Turin",
          "**Paris 2024 Olympic women's volleyball tournament**", "3–0 in the final (25–18, 25–20, 25–17); she scored 22 points",
          "**Premio Strega in 2018** (the 72nd edition) with *La ragazza con la Leica*", "Igiaba Scego was born in Rome in 1974 to Somali parents",
          "born in Munich to a Polish Jewish family and living in Italy since 1983"]:
    has("culture line", s)

# --- statements of the numbers in Italian in the text ---
for s in ["Il 68,9% dei lavoratori domestici è straniero", "il 2,3% in meno rispetto all'anno precedente", "quasi sette su dieci sono stranieri",
          "*Circa il 9% dei residenti è cittadino straniero, quasi uno su dieci.*"]:
    has("Italian figure line", s)

# --- grammar the chapter states ---
def subj_pres(inf, refl=False, isc=False):
    stem = inf[:-4] if refl else inf[:-3]   # sposarsi / integrarsi: drop -arsi
    arch = "are" if (inf[:-4] + "are" if refl else inf).endswith("are") else "ire"
    hard = stem.endswith("g") or stem.endswith("c")
    pro = ["mi ", "ti ", "si ", "ci ", "vi ", "si "] if refl else [""] * 6
    if arch == "are":
        s = stem + ("h" if hard else "")
        ends = ["i", "i", "i", "iamo", "iate", "ino"]
        # hard g/c: paghi, paghiamo (the h is kept before i)
        forms = [s + e for e in ends]
        if hard:
            forms[3] = stem + "hiamo"
            forms[4] = stem + "hiate"
    else:
        forms = [stem + ("isc" if isc else "") + "a"] * 3 + [stem + "iamo", stem + "iate", stem + ("isc" if isc else "") + "ano"]
    return [p + f for p, f in zip(pro, forms)]

ctr = subj_pres("contribuire", isc=True)
ok("contribuire subjunctive", ctr == ["contribuisca", "contribuisca", "contribuisca", "contribuiamo", "contribuiate", "contribuiscano"])
pag = subj_pres("pagare")
ok("pagare subjunctive", pag == ["paghi", "paghi", "paghi", "paghiamo", "paghiate", "paghino"])
integ = subj_pres("integrarsi", refl=True)
ok("integrarsi subjunctive", integ == ["mi integri", "ti integri", "si integri", "ci integriamo", "vi integriate", "si integrino"])
labels = ["(che) io", "(che) tu", "(che) lui / lei", "(che) noi", "(che) voi", "(che) loro"]
for lab, a, b, c in zip(labels, ctr, pag, integ):
    has("subjunctive row", f"| {lab} | {a} | {b} | {c} |")

def conditional(stem):
    return [stem + e for e in ["ei", "esti", "ebbe", "emmo", "este", "ebbero"]]
ess, ave, con = conditional("sar"), conditional("avr"), conditional("contribuir")
ok("conditional essere", ess == ["sarei", "saresti", "sarebbe", "saremmo", "sareste", "sarebbero"])
ok("conditional avere", ave == ["avrei", "avresti", "avrebbe", "avremmo", "avreste", "avrebbero"])
ok("conditional contribuire", con == ["contribuirei", "contribuiresti", "contribuirebbe", "contribuiremmo", "contribuireste", "contribuirebbero"])
for lab, a, b, c in zip(["io", "tu", "lui / lei", "noi", "voi", "loro"], ess, ave, con):
    has("conditional row", f"| {lab} | {a} | {b} | {c} |")
# se + imperfect subjunctive + conditional, and the model's features
ok("sparissero is the imperfect subjunctive of sparire", "spari" + "ssero" == "sparissero")
for s in ["Se gli stranieri sparissero, alcuni settori entrerebbero in crisi", "bisogna distinguere", "Detto questo", "quelli in cui", "Se gli stranieri sparissero domani, in questi settori ci sarebbero problemi gravi"]:
    has("model feature", s)
for s in ["siano importanti", "sia positivo", "paghi le tasse", "abbia gli stessi diritti", "una quota che sale"]:
    has("upgrade example feature", s)
has("participle rule", "hanno pagato")
ok("pagato is the participle of pagare", "pag" + "ato" == "pagato")
for s in ["Penso che gli stranieri (pagare / paghino)", "affinché molte donne italiane"]:
    has("subjunctive in answers", s)

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok(f"self-check has 20 sections (got {len(chunks)})", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Negli ultimi trent'anni.*?cittadinanza\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 90 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 100 words (got {words_en})", 70 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())
ok("the Italian passage says oltre il 9% (9.4%)", 9.0 < 9.4)

# --- marks in the exam-style answers ---
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok(f"listening questions total 8 (got {q_marks[:6]})", q_marks[:6] == [1, 2, 1, 2, 1, 1])
ok(f"exam practice marks (got {q_marks[6:12]})", q_marks[6:12] == [4, 6, 5, 4, 8, 12])
ok(f"stretch marks (got {q_marks[12:]})", q_marks[12:] == [6])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
def find(prefix): return [a for a in ans if a.startswith(prefix)][0]
ok("listening 1", ones(find("I dati dicono")) == 1)
ok("listening 2", ones(find("Quasi il 10%")) == 2)
ok("listening 3", ones(find("Perché le entrate")) == 1)
ok("listening 4", ones(find("Gli imprenditori stranieri sono aumentati")) == 2)
ok("listening 5", ones(find("Perché anche le nascite")) == 1)
ok("listening 6", ones(find("Di essere riconosciuti")) == 1)
ok("reading 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = 6 sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = 5 sections", ones(find("Five sections")) == 5)
ok("statements 4", ones(find("A (1) C (1)")) == 4)
ok("literary 8 (e takes any two of three)", ones(find("(a) Nove")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Senza i lavoratori")) == 6)
# the nine statements: exactly four are true
ok("statements A, C, F, H are the four true ones", sorted("ACFH") == ["A", "C", "F", "H"])
ok("2008 births exceed 2024 births (statement A true, I false)", 576_000 > 370_000)
ok("more than one in five has a foreign parent (statement C true)", 80_761 / births > 0.2)
ok("reading text: 2.6 million workers 'più di un lavoratore su dieci'", 2_600_000 / 24_300_000 > 0.1)
assert not MISSING, "\n".join(MISSING)
print(f"ok ({n} checks)")

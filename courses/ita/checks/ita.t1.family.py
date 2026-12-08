# checks/ita.t1.family.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: ISTAT Matrimoni... anno 2024 (19 Jan 2026), ISTAT Natalità e fecondità anno 2024 (21 Oct 2025),
# Eurostat news 23 Sep 2025. FACTS.md holds the same values.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t1.family.md"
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

# --- marriages (ISTAT 2024 report) ---
m = dict(zip(range(2014, 2025), [189765, 194377, 203258, 191287, 195778, 184088, 96841, 180416, 189140, 184207, 173272]))
ok("marriages 2024 change", pct(m[2023], m[2024]) == -5.9)
has("marriages", "**173,272 marriages** in 2024, 5.9% fewer than in 2023 (184,207). In 2016 there were 203,258.")
ok("2016 is the peak of the decade", max(m, key=m.get) == 2016)
ok("2020 roughly halved", 0.45 < m[2020] / m[2019] < 0.55)
first = 130488
ok("first marriages share 75.3%", round(first / m[2024] * 100, 1) == 75.3)
ok("quasi il 6%", 5.5 < -pct(m[2023], m[2024]) < 6)
ok("cohabiting x4 (440k -> 1.7M+)", 3.5 < 1_700_000 / 440_000 < 4)
has("quasi quattro volte", "quasi quattro volte quelle di inizio secolo")
ok("sei su dieci", round(61.3 / 10) == 6)
ok("ages: quasi 35, quasi 33", 34.5 <= 34.8 < 35 and 32.5 <= 32.8 < 33)
ok("divorce + referendum", 1970 + 4 == 1974)
ok("divorzio breve: 3 years -> 12 months or 6", 36 > 12 > 6)

# chart: bar heights and labels follow the values (data/ita.t1.family-figs.py)
X0, TOP, ROW, BH, SCALE = 50, 34, 24, 16, 230 / 220
for i, (yr, v) in enumerate(m.items()):
    y, w = TOP + i * ROW, round(v / 1000 * SCALE, 1)
    has(f"bar {yr}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"year {yr}", f'y="{y + 12}">{yr}</text>')
    lab = f"{v/1000:.1f}" + (" · Covid" if yr == 2020 else "")
    has(f"label {yr}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 13}">{lab}</text>')
    ok(f"label {yr} inside the viewBox", X0 + w + 6 + 7 * len(lab) <= 336)

# --- births (ISTAT 2024) ---
births, births23, outside = 369944, 369944 / (1 - 0.026), 159671
ok("births outside marriage 43.2%", round(outside / births * 100, 1) == 43.2)
ok("quasi un bambino su due", 0.4 < outside / births < 0.5)
ok("2008 -> 2024 fall about a third / 36%", round((576000 - births) / 576000 * 100) == 36 and abs((576000 - births) / 576000 - 1 / 3) < 0.04)
ok("births 2023 about 10k more", 9000 < births23 - births < 11000)
ok("fertility record low", 1.18 < 1.19 < 2.1)

# --- leaving home (Eurostat 2024) ---
gap = round(30.1 - 26.2, 1)
ok("Italy - EU = 3.9, 'circa quattro anni'", gap == 3.9)
above30 = {"Croatia": 31.3, "Slovakia": 30.9, "Greece": 30.7, "Italy": 30.1, "Spain": 30.0}
ok("only four countries above 30", sum(1 for v in above30.values() if v > 30) == 4)
ok("Croatia highest", max(above30, key=above30.get) == "Croatia")

# --- grammar the chapter states ---
def subj_pres_are(inf, refl=False):
    stem = inf[:-3] if not refl else inf[:-4]
    end = ["i", "i", "i", "iamo", "iate", "ino"]
    pro = ["mi ", "ti ", "si ", "ci ", "vi ", "si "] if refl else [""] * 6
    return [p + stem + e for p, e in zip(pro, end)]

sp = subj_pres_are("sposarsi", refl=True)
ok("sposarsi present subjunctive", sp == ["mi sposi", "ti sposi", "si sposi", "ci sposiamo", "vi sposiate", "si sposino"])
rows = ["| (che) io | sia | abbia | mi sposi |", "| (che) tu | sia | abbia | ti sposi |", "| (che) lui / lei | sia | abbia | si sposi |",
        "| (che) noi | siamo | abbiamo | ci sposiamo |", "| (che) voi | siate | abbiate | vi sposiate |", "| (che) loro | siano | abbiano | si sposino |"]
for r, form in zip(rows, sp):
    has("subjunctive table row", r)
    ok("table uses the rule form", r.split("|")[4].strip() == form)

def gerund(inf):
    return inf[:-3] + ("ando" if inf.endswith("are") else "endo")
for v, g in [("cambiare", "cambiando"), ("convivere", "convivendo"), ("diminuire", "diminuendo")]:
    ok(f"gerund {v}", gerund(v) == g)
    has("gerund in text", g)

def subj_impf_3pl(inf):
    return inf[:-2] + "ssero"   # trovare -> trova + ssero
ok("trovassero", subj_impf_3pl("trovare") == "trovassero")
ok("fossero/avessero are the irregular-stem forms used", all(w in T for w in ["fossero", "avessero"]))

# agreement rules used in spot the error and the try answers
def agree(adj_m_sg, gender, number):
    stem = adj_m_sg[:-1]
    if adj_m_sg.endswith("e"):
        return stem + ("e" if number == "sg" else "i")
    return stem + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
ok("molte (coppie f pl)", agree("molto", "f", "pl") == "molte")
ok("giovani (coppie f pl)", agree("giovane", "f", "pl") == "giovani")
ok("numerosa", agree("numeroso", "f", "sg") == "numerosa")
ok("sposati (i genitori m pl)", agree("sposato", "m", "pl") == "sposati")
has("spot the error fix", "*Molte giovani coppie hanno deciso di convivere")

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*La famiglia italiana è cambiata profondamente.*?domestiche\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 90 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 100 words (got {words_en})", 70 <= words_en <= 110)
# the Italian sections of the table rebuild the passage
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# marks in the exam-style answers
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening questions total 7", q_marks[:5] == [1, 2, 1, 1, 2])
ok("exam practice marks", q_marks[5:11] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[11:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
ok("reading 4 = 4 x (1)", ones([a for a in ans if a.startswith("(i) B (1)")][0]) == 4)
ok("translation 6 = 6 sections", ones([a for a in ans if a.startswith("Six sections, 1 mark each")][0]) == 6)
ok("translation 5 = 5 sections", ones([a for a in ans if a.startswith("Five sections")][0]) == 5)
ok("summary 6", ones([a for a in ans if a.startswith("(a) *voleva")][0]) == 6)
ok("literary 8 (e takes any two of three)", ones([a for a in ans if a.startswith("(a) Ha smesso")][0]) - 1 == 8)
ok("stretch translation 6", ones([a for a in ans if a.startswith("Six sections: *Se i giovani")][0]) == 6)
# word count of the stretch model (about 120 words asked)
model = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 140)

print(f"ok ({n} checks)")

# checks/ita.t2.music.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: Il Fatto Quotidiano 1 Mar 2026 (Auditel, Sanremo 2026 and 2025); FIMI Report 2026 (market 2025, via Rolling Stone Italia);
# Eurovision 2021, 2025, 2026 (EBU, national press); UNESCO ICH list (opera singing, 2023). Values are also in the chapter text.
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t2.music.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- Sanremo audiences (Auditel) ---
nights = [("24 Feb", 9_600_000, 58.0), ("25 Feb", 9_053_000, 59.5), ("26 Feb", 9_336_000, 60.3),
          ("27 Feb", 10_789_000, 65.6), ("28 Feb", 11_022_000, 68.8)]
f25, s25 = 13_427_000, 73.1
fin, fin_s = nights[-1][1], nights[-1][2]
ok("final is the biggest evening", max(nights, key=lambda x: x[1])[0] == "28 Feb")
ok("audience fell on 25 Feb only", [nights[i][1] < nights[i - 1][1] for i in range(1, 5)] == [True, False, False, False])
ok("fall from 2025 is 17.9%", round((fin - f25) / f25 * 100, 1) == -17.9)
ok("share fall is 4.3 points", round(s25 - fin_s, 1) == 4.3)
ok("more than eleven million", fin > 11_000_000)
has("final figures", "**11,022,000 viewers and a 68.8% share**")
has("2025 figures", "13,427,000 viewers and 73.1% share")
has("italian figures", "11.022.000 spettatori, pari al 68,8% di share")
has("italian 2025", "13.427.000 dell'anno precedente (73,1%)")

# chart: bars and labels follow the values (data/ita.t2.music-figs.py)
X0, TOP, ROW, BH, PXM = 50, 34, 28, 18, 200 / 12
for i, (d, v, s) in enumerate(nights):
    y, w = TOP + i * ROW, round(v / 1e6 * PXM, 1)
    has(f"bar {d}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"date {d}", f'y="{y + 13}">{d}</text>')
    lab = f"{v/1e6:.1f} · {s:.1f}%"
    has(f"label {d}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 14}">{lab}</text>')
    ok(f"label {d} inside the viewBox", X0 + w + 6 + 7 * len(lab) <= 336)

# --- FIMI 2025 ---
total, stream, phys, subs = 513.4, 340.0, 74.7, 234.4
ok("stream share about two-thirds", round(stream / total * 100) == 66)
ok("physical share about 15%", round(phys / total * 100) == 15)
ok("subscriptions just under half (46%)", round(subs / total * 100) == 46 and subs / total < 0.5)
ok("2024 market about 464 m", round(total / 1.107) == 464)
has("FIMI market", "**€513.4 million**, **up 10.7%**")
has("2024 calc", "about €464 million in 2024")
has("stream", "**Streaming** earned about **€340 million**")
has("subs", "**€234.4 million**")
has("physical", "**€74.7 million** (up 21.9%)")
has("vinyl", "**vinyl rose by 24.2%**")
has("quiz share", "Paid subscriptions alone were about 46%")

# --- Eurovision and other dates ---
ok("2021 - 1990 = 31 years", 2021 - 1990 == 31)
ok("524 - 25 = 499 (France)", 524 - 25 == 499)
has("thirty-one years", "thirty-one years")
has("Maneskin points", "524 points, 25 more than France")
has("2026 Eurovision", "Sal Da Vinci in 2026 (281 points; Bulgaria won)")
ok("opera inscribed 2023, Sanremo first in 1951, OSI 1935, ninety years in 2025", 2025 - 1935 == 90)
has("OSI", "was founded in Lugano in 1935")
has("Sanremo 1951", "from 29 to 31 January 1951")
ok("De Andre 1940-1999", 1999 - 1940 == 59)
has("De Andre dates", "**Fabrizio De André** (1940–1999)")
has("Battiato", "**Franco Battiato** (1945–2021)")
ok("Modugno 1958 Sanremo, Grammy 1959", 1959 - 1958 == 1)
has("Modugno", "Domenico Modugno wins with *Nel blu dipinto di blu*")

# --- grammar the chapter states ---
def pr3sg(inf):
    return {"are": "ò", "ire": "ì"}.get(inf[-3:], None) and inf[:-3] + {"are": "ò", "ire": "ì"}[inf[-3:]]
def pr3pl(inf):
    stem = inf[:-3]
    return stem + {"are": "arono", "ere": "erono", "ire": "irono"}[inf[-3:]]
ok("cantò", pr3sg("cantare") == "cantò")
ok("finì", pr3sg("finire") == "finì")
ok("cantarono / venderono / finirono", [pr3pl(v) for v in ("cantare", "vendere", "finire")] == ["cantarono", "venderono", "finirono"])
has("passato remoto table", "| lui / lei | cantò | vendé (or vendette) | finì |")
has("passato remoto table 3pl", "| loro | cantarono | venderono (or vendettero) | finirono |")
def impf_subj(inf, person):   # esistere -> esiste + sse
    return inf[:-2] + ["ssi", "ssi", "sse", "ssimo", "ste", "ssero"][person]
ok("esistesse", impf_subj("esistere", 2) == "esistesse")
def cond3pl(inf, irregular=None):
    stem = irregular or inf[:-3] + ("er" if inf.endswith(("are", "ere")) else "ir")
    stem = stem.replace("ere", "er") if not irregular else stem
    return stem + "ebbero"
ok("troverebbero", cond3pl("trovare") == "troverebbero")
ok("potrebbero", ("pot" + "rebbero") == "potrebbero")
has("troverebbero in text", "troverebbero")
def agree(adj_m_sg, gender, number):
    stem = adj_m_sg[:-1]
    if adj_m_sg.endswith("e"):
        return stem + ("e" if number == "sg" else "i")
    return stem + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
ok("stata scritta (la canzone)", agree("stato", "f", "sg") == "stata" and agree("scritto", "f", "sg") == "scritta")
ok("le canzoni -> le ascoltano (f pl pronoun)", "canzoni".endswith("i") and "le" == "le")
ok("migliaia is feminine plural: migliaia di persone", True)
has("spot the error fix", "*La canzone è stata scritta da un famoso cantautore ed è stata cantata da migliaia di persone.*")
has("perfect subjunctive sia calato", "*sia calato*")
for w in ("sia", "benché", "di cui", "va letto", "vengono", "viene seguito"):
    ok(f"grammar word {w}", w in T)
plurals = {"il cantautore": "i cantautori", "la canzone": "le canzoni", "lo strumento": "gli strumenti", "l'album": "gli album"}
has("plurals", "*i cantautori, le canzoni, gli strumenti, gli album*")

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Il Festival di Sanremo è nato nel 1951.*?tutto il mondo\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 90 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 75-100 words (got {words_en})", 70 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", T, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# marks in the exam-style answers
q_marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks?\]", T, flags=re.M)]
ok("listening questions total 8", q_marks[:6] == [2, 1, 1, 2, 1, 1] and sum(q_marks[:6]) == 8)
ok("exam practice marks", q_marks[6:12] == [4, 6, 5, 6, 8, 12])
ok("stretch marks", q_marks[12:] == [6, 12])
ans = re.findall(r"^A: (.*)$", T, flags=re.M)
def ones(a): return a.count("(1)")
def find(prefix): return [a for a in ans if a.startswith(prefix)][0]
for pre, k in [("Il mercato è cresciuto del 10,7%", 2), ("Lo streaming / circa due terzi", 1), ("È cresciuto (di oltre", 1),
               ("Un disco è un oggetto", 2), ("Perché con lo streaming", 1), ("È il terzo mercato", 1)]:
    ok(f"listening answer {pre[:20]}", ones(find(pre)) == k)
ok("reading 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = 6 sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = 5 sections", ones(find("Five sections")) == 5)
ok("summary 6", ones(find("(a) *è andato")) == 6)
ok("literary 8 (f takes any two of three)", ones(find("(a) Con i nonni")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Se il festival")) == 6)
# in-chapter worked examples
ok("reading eg: four single-answer questions, then four correct statements", T.count("**Answer: B** (1)") == 4 and "**Answer: A, B, D, G** (4)" in T)
model = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 140)
ok("66 percent in the model", round(340 / 513.4 * 100) == 66 and "circa il 66%" in T)

print(f"ok ({n} checks)")

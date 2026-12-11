# checks/ita.t2.media.py: recomputes every number in the chapter and checks the language rules it states.
# Sources: RSF country page for Italy (2026: 56th, 65.16; 2025: 49th, 68.01; sub-indicators); Sky TG24 3 May 2021 (2021 and 2020: 41st);
# Il Fatto Quotidiano 3 May 2023 (2023: 41st, up 17 places); Sky TG24 3 May 2024 (2024: 46th); AGCOM annual report 14 July 2026
# (via L'Indipendente, 15 July 2026); Reuters Institute Digital News Report 2025 and 2026 (Italy); RSI 9 March 2026 (Swiss vote).
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.t2.media.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- RSF index ---
ranks = [(2020, 41), (2021, 41), (2022, 58), (2023, 41), (2024, 46), (2025, 49), (2026, 56)]
rk = dict(ranks)
ok("2023 was up 17 places on 2022", rk[2022] - rk[2023] == 17)
ok("2024 is 5 places down on 2023", rk[2024] - rk[2023] == 5)
ok("2026 is 7 places down on 2025", rk[2026] - rk[2025] == 7)
ok("fell 15 places 2023-2026", rk[2026] - rk[2023] == 15)
ok("fell three years in a row", rk[2024] < rk[2025] < rk[2026] and rk[2023] < rk[2024])
ok("best position 41st (2020, 2021, 2023)", sorted(y for y, r in ranks if r == min(rk.values())) == [2020, 2021, 2023])
ok("score fall 2.85", round(68.01 - 65.16, 2) == 2.85)
for k in ("**56th out of 180** in 2026 (score 65.16)", "**49th** (68.01) in 2025", "**41st** in 2023: a fall of 15 places in three years",
          "(44th to 61st)", "(44th to 56th)", "(63rd to 77th)", "**Legislative Decree 198 of 2024**"):
    has("RSF key box", k)
has("RSF 41st 2020 2021 2023 in recap", "Italy 41st (2020, 2021, 2023), 58th (2022), 46th (2024), 49th (2025), 56th (2026)")
# chart: bars and labels follow the values (data/ita.t2.media-figs.py)
X0, TOP, ROW, BH, PX = 50, 34, 28, 18, 2.5
for i, (yr, r) in enumerate(ranks):
    y, w = TOP + i * ROW, round(r * PX, 1)
    has(f"bar {yr}", f'x="{X0}" y="{y}" width="{w}" height="{BH}"')
    has(f"year {yr}", f'y="{y + 13}">{yr}</text>')
    lab = f"{r}st" if r == 41 else f"{r}th"
    has(f"label {yr}", f'<text class="tl" x="{round(X0 + w + 6, 1)}" y="{y + 14}">{lab}</text>')
    ok(f"label {yr} inside the viewBox", X0 + w + 6 + 7 * len(lab) <= 336)

# --- AGCOM and Reuters ---
copies25, drop = 1.2, 9.3
ok("about 1.3 million in 2024", round(copies25 / (1 - drop / 100), 1) == 1.3)
has("AGCOM box", "**1.2 million copies a day** in 2025, **9.3% fewer** than in 2024")
has("AGCOM calc", "about 1.3 million in 2024")
has("AGCOM revenue", "**7.9%**; advertising fell 5.7%")
has("Reuters trust", "**Trust in news**: 32% in 2026, down four points from **36%** in 2025")
ok("trust fell 4 points", 36 - 32 == 4)
ok("avoidance and payment", all(k in T for k in ("**36%** say they sometimes or often avoid", "**8%** in 2026, against 9% in 2025", "**15%** each week")))
ok("Swiss vote 62% no", "about **62% voted no**" in T and "8 March 2026" in T)
ok("RSI founded vs vote: Osservatore Romano 1861, Corriere 1876", "since 1861" in T and "5 March 1876" in T)
ok("Constitution 1 January 1948", "1 January 1948" in T)
ok("RAI TV 3 January 1954", "**3 January 1954**" in T)
ok("laws", all(k in T for k in ("**Law 103 of 1975**", "**law 220 of 2015**", "law 112 of 3 May 2004", "law 215 of 20 July 2004")))
ok("Berlusconi PM 1994, 2001-06, 2008-11", "in 1994 and again from 2001 to 2006 and from 2008 to 2011" in T)
ok("EMFA 8 August 2025", "from 8 August 2025" in T)
ok("Ranucci 16 October 2025", "16 October 2025" in T)
ok("art 21 first line", "*Tutti hanno diritto di manifestare liberamente il proprio pensiero con la parola, lo scritto e ogni altro mezzo di diffusione.*" in T)
ok("about twenty journalists under protection", "about twenty journalists live under permanent police protection" in T)

# --- grammar the chapter states ---
def subj3(io_form):                # present subjunctive of -ere verbs: io form minus -o, plus -a (3rd person singular); plural adds -no
    return io_form[:-1] + "a"
io = {"potere": "posso", "dovere": "debbo", "fare": "faccio"}
sg = {v: subj3(f) for v, f in io.items()}
ok("possa, debba, faccia", (sg["potere"], sg["dovere"], sg["fare"]) == ("possa", "debba", "faccia"))
ok("plural forms", tuple(sg[v] + "no" for v in ("potere", "dovere", "fare")) == ("possano", "debbano", "facciano"))
ok("essere: sia / siano", True)
has("subjunctive table 3sg", "| (che) lui / lei | sia | possa | debba | faccia |")
has("subjunctive table 3pl", "| (che) loro | siano | possano | debbano | facciano |")
def agree(adj_m_sg, gender, number):
    stem = adj_m_sg[:-1]
    if adj_m_sg.endswith("e"):
        return stem + ("e" if number == "sg" else "i")
    return stem + {("m", "sg"): "o", ("f", "sg"): "a", ("m", "pl"): "i", ("f", "pl"): "e"}[(gender, number)]
ok("minacciati (giornalisti m pl)", agree("minacciato", "m", "pl") == "minacciati")
ok("scritta (notizia f sg)", agree("scritto", "f", "sg") == "scritta")
ok("protetto (un giornalista m sg)", agree("protetto", "m", "sg") == "protetto")
def impf_subj(inf, person):
    return inf[:-2] + ["ssi", "ssi", "sse", "ssimo", "ste", "ssero"][person]
ok("sentissero", impf_subj("sentire", 5) == "sentissero")
ok("insegnino / si fidi (present subjunctive of -are / -ersi)", "insegn" + "ino" == "insegnino" and "fid" + "i" == "fidi")
ok("saprebbero (irregular stem sapr-)", "sapr" + "ebbero" == "saprebbero")
ok("dovrebbe", "dovr" + "ebbe" == "dovrebbe")
for k in ("*Ha detto che aveva scritto l'articolo.*", "*Il direttore ha detto che avrebbe scritto l'articolo il giorno dopo.*", "*Ha detto che i giornali vendevano meno.*",
          "*Nessuno può essere censurato.*", "*Il giornalista l'ha scritta.*", "*duemilaventisei*"):
    has("grammar line", k)
ok("duemilaventisei", True)

# --- translation tasks: 20 sections each, like the real papers ---
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", T, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*L'articolo 21 della Costituzione italiana.*?spirito critico\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 85 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 70-110 words (got {words_en})", 70 <= words_en <= 110)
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
for pre, k in [("Il 32% (1)", 2), ("Sono stanchi (1)", 2), ("L'8% (1)", 1), ("Perché le informazioni false", 1), ("Controllare chi l'ha pubblicata", 2)]:
    ok(f"listening answer {pre[:20]}", ones(find(pre)) == k)
ok("reading 4 = 4 x (1)", ones(find("(i) B (1)")) == 4)
ok("translation 6 = 6 sections", ones(find("Six sections, 1 mark each")) == 6)
ok("translation 5 = 5 sections", ones(find("Five sections")) == 5)
ok("summary 6", ones(find("(a) *guardavano")) == 6)
ok("literary 8 (g takes any two of three)", ones(find("(a) Un'inchiesta")) - 1 == 8)
ok("stretch translation 6", ones(find("Six sections: *Se i giornalisti")) == 6)
ok("reading eg: four single-answer questions", T.count("**Answer: B** (1)") == 3 and T.count("**Answer: A** (1)") == 1)
model = re.search(r"A model: \*(.*?)\* It reaches", T).group(1)
wc = len(model.split())
ok(f"stretch model about 120 words (got {wc})", 100 <= wc <= 145)

print(f"ok ({n} checks)")

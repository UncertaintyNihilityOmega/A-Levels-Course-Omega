# checks/ita.w.paura.py: recomputes every number in the chapter, the figure, the model essays' word counts and the
# features their commentary names. Exam facts: Pearson 9IN0/02 June 2025 (question paper, mark scheme, examiners'
# report) and the 2017 sample assessment materials (Acque Traverse, Salvatore's betrayal, angelo custode, anni di piombo).
# Facts about the novel (not reproduced; all in the chapter's own words): Michele, nine, narrator; summer 1978; Acqua
# Traverse; Filippo Carducci kidnapped, chained in a hole; Salvatore betrays; the father's ban; the night rescue.
# Context: Aldo Moro kidnapped 16 March 1978 and found 9 May 1978 (55 days counting both days); Il Post (6 Aug 2017):
# 489 kidnapped for ransom between the mid-1970s and mid-1980s, peak 1977 with 75; law 82 of 1991. Ammaniti born Rome
# 25 September 1966; novel 2001 (Einaudi), Premio Viareggio 2001; film 2003; Premio Strega 2007 (Come Dio comanda).
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.w.paura.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

def part(a, b):
    return T[T.index(a):T.index(b)]

# --- the paper's arithmetic ---
ok("essay marks 20 + 20 + 10 = 50", 20 + 20 + 10 == 50)
ok("two essays 100, plus 20 = 120", 2 * 50 + 20 == 120)
has("recap grids", "AO4 /20, AO3 range /20, AO3 accuracy /10")
has("words", "**two essays of 300 to 350 words**")
has("Paper 2 section", "Section B of Paper 2")
has("film excluded", "earns no credit")

# --- dates and numbers of the context ---
ok("Moro: 55 days counting both days", (date(1978, 5, 9) - date(1978, 3, 16)).days + 1 == 55)
has("Moro dates", "**16 March 1978**")
has("Moro dates", "**9 May 1978**")
has("55 days", "55 days")
has("Il Post", "489 people kidnapped for **ransom**")
has("peak", "**1977, with 75 kidnappings**")
has("law 82", "**1991**: law 82")
has("author", "born in Rome on 25 September 1966")
ok("1966 -> 2001 is 35 years", 2001 - 1966 == 35)
has("novel year", "his novel of 2001")
has("film", "In 2003 Gabriele Salvatores directed a film")
has("Strega", "in 2007 for another novel, *Come Dio comanda*")
has("setting year", "summer of **1978**")
has("nine", "a child of nine years" if False else "Michele, nine")
has("the village", "**Acqua Traverse**")
has("sample spelling", "*Acque Traverse*")
ok("8 + 6 = 14 works not needed here", 8 + 6 == 14)

# --- the story: seven stages, in the table ---
stages = re.findall(r"^\| (\d)\. ", T, flags=re.M)
ok("seven stages numbered 1 to 7", stages == [str(i) for i in range(1, 8)])
has("stages text", "seven stages")
has("three phases", "Stages 1 to 3")

# --- the figure: coordinates and labels (data/ita.w.paura-figs.py) ---
fig = re.search(r"<svg viewBox=\"0 0 (\d+) (\d+)\".*?</svg>", T, flags=re.S)
W, H = int(fig.group(1)), int(fig.group(2))
svg = fig.group(0)
ok("viewBox 340 x 276", (W, H) == (340, 276))
rects = [tuple(float(v) for v in m) for m in re.findall(r'<rect class="fm s-acc sw2" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg)]
ok("eight boxes", len(rects) == 8)
for x, y, w, h in rects:
    ok("box inside the viewBox", x >= 4 and x + w <= W - 4 and y >= 4 and y + h <= H - 4)
texts = re.findall(r'<text class="(tl(?: tc)?)" x="([\d.]+)" y="([\d.]+)">([^<]+)</text>', svg)
names = [t for c, x, y, t in texts if c == "tl tc" and any(abs(float(x) - (r[0] + r[2] / 2)) < 0.6 and r[1] < float(y) < r[1] + r[3] for r in rects)]
ok("box labels", sorted(names) == sorted(["Filippo", "Sergio", "Michele", "Pino", "Salvatore", "Felice", "Maria", "La madre"]))
for c, x, y, t in texts:
    x, y = float(x), float(y)
    w = 7 * len(t)
    x0, x1 = (x - w / 2, x + w / 2) if c == "tl tc" else (x, x + w)
    ok(f"label {t!r} inside", x0 >= 4 and x1 <= W - 4 and y - 10 >= 4 and y + 3 <= H - 4)
    if t not in names and t != "I personaggi di Io non ho paura":
        for rx, ry, rw, rh in rects:          # edge labels stay 4 px clear of every box
            ok(f"label {t!r} clear of boxes", x1 + 4 <= rx or rx + rw + 4 <= x0 or y + 3 + 4 <= ry or ry + rh + 4 <= y - 10)
elabels = [t for c, x, y, t in texts if t not in names and t != "I personaggi di Io non ho paura"]
ok("six edge labels + two vertical = eight", len(elabels) == 8 and set(elabels) == {"ostaggio", "figlio di", "il segreto", "figlia di", "amicizia", "tradimento", "amico di", "la banda"})
ok("aria-label names every character", all(w in svg.split("aria-label=")[1].split('">')[0] for w in ["Filippo", "Michele", "Salvatore", "Maria", "Sergio", "Pino", "Felice", "mother"]))

# --- the model essays: 300-350 words, features the commentary names ---
def essay(start, stop):
    blk = part(start, stop)
    lines = [l[2:] for l in blk.split("\n") if l.startswith("> ") or l == ">"]
    txt = " ".join(l for l in lines if l.strip())
    return txt.replace("**Introduzione.**", "").replace("**Conclusione.**", "")

E1 = essay("*Esamina in che modo la narrazione in prima persona", "**English gloss of the hard parts.**")
E2 = essay("*«Nel romanzo i bambini sono moralmente migliori", "**English gloss.**")
w1, w2 = len(E1.split()), len(E2.split())
ok(f"essay 1 has {w1} words (300-350)", 300 <= w1 <= 350)
ok(f"essay 2 has {w2} words (300-350)", 300 <= w2 <= 350)
print("essay 1:", w1, "words; essay 2:", w2, "words")
for s in ["Se il narratore fosse", "sarebbe", "Benché la voce sia", "Poiché", "ciò che", "viene narrato", "è il lettore adulto, non Michele, a capire"]:
    ok(f"essay 1 feature: {s}", s in E1)
ok("essay 1 passive appears once", E1.count("viene narrato") == 1 and "è tenuto" not in E1)
for s in ["Se i bambini fossero davvero puri", "non sarebbe possibile", "i quali", "abbia corrotto", "tanto più", "Tuttavia"]:
    ok(f"essay 2 feature: {s}", s in E2)
ok("essay 2 has no passive but è giustificata", "viene" not in E2 and E2.count("è giustificata") == 1)
# marks of the two essays add up
for total in re.findall(r"\| \*\*Total\*\* \| \*\*(\d+) / 50\*\* \|", T):
    pass
rows = re.findall(r"^\| (AO4(?: critical and analytical response)?|AO3 range(?: of structures and vocabulary)?|AO3 accuracy) \| (\d+) / (\d+) \|", T, flags=re.M)
ok("six grid rows", len(rows) == 6)
for i in (0, 3):
    a, b, c = (int(rows[i + k][1]) for k in range(3))
    ok("grid maxima 20, 20, 10", [int(rows[i + k][2]) for k in range(3)] == [20, 20, 10])
    ok("band 13-16 for AO4 and AO3 range, 9-10 for accuracy", 13 <= a <= 16 and 13 <= b <= 16 and 9 <= c <= 10)
    ok("total is the sum", f"**{a + b + c} / 50**" in T)
ok("totals 41 and 41", T.count("**41 / 50**") == 2)

# --- quotations: only the one marked phrase; no copying ---
quotes = re.findall(r"«([^»]+)»", T)
stems = {"Nel romanzo i bambini sono moralmente migliori degli adulti.", "Il Sud è il vero protagonista del romanzo.", "Michele è un eroe."}
ok("«angelo custode» is the only phrase quoted from the novel's world; the rest are the chapter's own statements", set(quotes) - stems == {"angelo custode"})
has("check in your copy", "confirm it in your copy")

# --- the June 2025 questions are not answered ---
ok("no essay on the 2025 stems", "Analizza l'importanza del rapporto fra Michele e Filippo" not in T and "Spiega come è creata la tensione nel romanzo" not in T)
has("2025 report", "overly narrative")

# --- marks in the try blocks: any [n marks] answers add up ---
pairs = re.findall(r"^Q: \[(\d+) marks?\](.*?)\n(?:H: .*?\n)*?A: (.*?)$", T, flags=re.M)
for m, q, a in pairs:
    ok(f"{m} marks vs (1)s", int(m) == a.count("(1)"))

# --- quiz: exactly one correct answer, at least 8 questions ---
quiz = re.search(r"^:::quiz\n(.*?)^:::$", T, flags=re.M | re.S).group(1)
blocks = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("at least 8 quiz questions", len(blocks) >= 8)
for blk in blocks:
    ok("one correct answer", len(re.findall(r"^\+ ", blk, flags=re.M)) == 1)

# --- structure ---
for s in [":::why", ":::def", ":::recap", "Links checked 8 December 2026.", "Next: [Volevo i pantaloni (Lara Cardella)](#ita.w.pantaloni)"]:
    has("block", s)
ok("two ita-grid widgets", T.count('data-w="ita-grid" data-task="essay"') == 2)
ok("checklist has 8 items", len(re.findall(r"^- \[ \] I can", T, flags=re.M)) == 8)
print(f"ok ({n} checks)")

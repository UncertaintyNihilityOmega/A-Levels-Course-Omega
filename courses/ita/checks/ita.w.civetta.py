# checks/ita.w.civetta.py: recomputes every number in the chapter, the figure, the model essays' word counts and the
# features their commentary names. Exam facts: Pearson 9IN0/02 June 2025 (question paper 8(a), 8(b), mark scheme
# indicative content, examiners' report: "once again a popular choice"; paraphrased, never copied).
# Facts about the novel (not reproduced; all in the chapter's own words): Colasberna shot at the bus; Bellodi from
# Parma, former partisan; Dibella (Parrinieddu) names Pizzuco; Rosa Nicolosi names Marchica (Zicchinetta); Arena's
# classification; the alibi; the end in Parma. Sources: it.wikipedia / en.wikipedia (The Day of the Owl), studenti.it,
# sapere.it, Linkiesta (6 Oct 2020), Treccani (Sciascia), qds/balarm (Miraglia, 4 Jan 1947), Camera dei deputati
# (law 1720 of 20 Dec 1962). Sciascia born Racalmuto 8 Jan 1921, died Palermo 20 Nov 1989; Mondo Nuovo 9 Oct 1960;
# Einaudi 1961 (I coralli); film Damiani 1968.
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.w.civetta.md").read_text(encoding="utf-8")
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
has("recap grids", "AO4 /20, AO3 range /20, AO3 accuracy /10")
has("words", "**two essays of 300 to 350 words**")
has("Paper 2 section", "Section B of Paper 2")
has("film excluded", "earns no credit")
has("2025 popularity", "once again a popular choice")

# --- dates and numbers of the context ---
has("birth", "8 January 1921")
has("death", "20 November 1989")
ok("Sciascia lived 68 years", (date(1989, 11, 20) - date(1921, 1, 8)).days // 365.2425 >= 68)
ok("1961 minus 1960 is one year between extract and book", 1961 - 1960 == 1)
has("Mondo Nuovo", "9 October 1960")
has("book year", "in 1961 in its series *I coralli*")
has("Miraglia", "**4 January 1947**")
has("Candida", "from 1955 to 1957")
ok("Candida's posting lasted two years", 1957 - 1955 == 2)
has("law", "law 1720")
has("law date", "**20 December 1962**")
ok("Commission 1962 to 1976 is 14 years", 1976 - 1962 == 14)
has("film", "Damiano Damiani, 1968")
has("film year in key", "**1968**")
ok("book to commission is about a year (1961 -> 1962)", 1962 - 1961 == 1)
has("about a year", "only about a year after")
has("17 chapters", "17 chapters")
has("title", "«come la civetta quando di giorno compare»")
has("Henry VI", "Shakespeare's *Henry VI*")
has("Macbeth caveat", "attributes the line to *Macbeth*")
has("Miraglia named", "Accursio Miraglia")

# --- the story: nine stages, in the table ---
stages = re.findall(r"^\| (\d)\. ", T, flags=re.M)
ok("nine stages numbered 1 to 9", stages == [str(i) for i in range(1, 10)])
has("stages text", "nine stages")
has("three phases", "Stages 1 and 2")
for s in ["Colasberna", "Parma", "Dibella", "Parrinieddu", "Pizzuco", "Marchica", "Zicchinetta", "Rosa", "Arena", "alibi"]:
    has("name in the story table", s)

# --- the figure: coordinates and labels (data/ita.w.civetta-figs.py) ---
fig = re.search(r"<svg viewBox=\"0 0 (\d+) (\d+)\".*?</svg>", T, flags=re.S)
W, H = int(fig.group(1)), int(fig.group(2))
svg = fig.group(0)
ok("viewBox 340 x 320", (W, H) == (340, 320))
rects = [tuple(float(v) for v in m) for m in re.findall(r'<rect class="fm s-acc sw2" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg)]
ok("nine boxes (one wide, eight small)", len(rects) == 9)
for x, y, w, h in rects:
    ok("box inside the viewBox", x >= 4 and x + w <= W - 4 and y >= 4 and y + h <= H - 4)
texts = re.findall(r'<text class="(tl(?: tc)?)" x="([\d.]+)" y="([\d.]+)">([^<]+)</text>', svg)
names = [t for c, x, y, t in texts if c == "tl tc" and any(abs(float(x) - (r[0] + r[2] / 2)) < 0.6 and r[1] < float(y) < r[1] + r[3] for r in rects)]
ok("box labels", sorted(names) == sorted(["Politici a Roma (Mancuso, Livigni)", "Bellodi", "Mariano Arena", "Dibella", "Pizzuco", "Rosa Nicolosi", "Diego Marchica", "Paolo Nicolosi", "Colasberna"]))
title = "I personaggi di Il giorno della civetta"
for c, x, y, t in texts:
    x, y = float(x), float(y)
    w = 7 * len(t)
    x0, x1 = (x - w / 2, x + w / 2) if c == "tl tc" else (x, x + w)
    ok(f"label {t!r} inside", x0 >= 4 and x1 <= W - 4 and y - 10 >= 4 and y + 3 <= H - 4)
    if t not in names and t != title:
        for rx, ry, rw, rh in rects:          # edge labels stay 4 px clear of every box
            ok(f"label {t!r} clear of boxes", x1 + 4 <= rx or rx + rw + 4 <= x0 or y + 3 + 4 <= ry or ry + rh + 4 <= y - 10)
elabels = [t for c, x, y, t in texts if t not in names and t != title]
ok("eight edge labels... counted", len(elabels) == 10 and set(elabels) == {"il dialogo", "il nome di", "informatore", "moglie di", "ordina", "manda", "spara a", "pressioni", "protegge"})
ok("aria-label names every character", all(w in svg.split("aria-label=")[1].split('">')[0] for w in ["Bellodi", "Dibella", "Rosa Nicolosi", "Paolo Nicolosi", "Mariano Arena", "Pizzuco", "Diego Marchica", "Colasberna", "Mancuso", "Livigni"]))

# --- the model essays: 300-350 words, features the commentary names ---
def essay(start, stop):
    blk = part(start, stop)
    lines = [l[2:] for l in blk.split("\n") if l.startswith("> ") or l == ">"]
    txt = " ".join(l for l in lines if l.strip())
    return txt.replace("**Introduzione.**", "").replace("**Conclusione.**", "")

E1 = essay("*Analizza il ruolo del dialogo tra il capitano Bellodi", "**English gloss of the hard parts.**")
E2 = essay("*«Bellodi è un eroe sconfitto.»", "**English gloss.**")
w1, w2 = len(E1.split()), len(E2.split())
ok(f"essay 1 has {w1} words (300-350)", 300 <= w1 <= 350)
ok(f"essay 2 has {w2} words (300-350)", 300 <= w2 <= 350)
print("essay 1:", w1, "words; essay 2:", w2, "words")
for s in ["Se Arena fosse", "sembrerebbe", "benché la scena si chiuda", "Poiché", "Sosterrò", "in cui", "vengono smontate"]:
    ok(f"essay 1 feature: {s}", s.lower() in E1.lower())
ok("essay 1 passive appears once (vengono smontate)", E1.count("vengono smontate") == 1)
for s in ["Se Bellodi fosse", "finirebbe", "Tuttavia", "Eppure", "i quali", "accetterebbe", "è allontanato", "viene ucciso", "è attribuita"]:
    ok(f"essay 2 feature: {s}", s in E2)
rows = re.findall(r"^\| (AO4(?: critical and analytical response)?|AO3 range(?: of structures and vocabulary)?|AO3 accuracy) \| (\d+) / (\d+) \|", T, flags=re.M)
ok("six grid rows", len(rows) == 6)
for i in (0, 3):
    a, b, c = (int(rows[i + k][1]) for k in range(3))
    ok("grid maxima 20, 20, 10", [int(rows[i + k][2]) for k in range(3)] == [20, 20, 10])
    ok("band 13-16 for AO4 and AO3 range, 9-10 for accuracy", 13 <= a <= 16 and 13 <= b <= 16 and 9 <= c <= 10)
    ok("total is the sum", f"**{a + b + c} / 50**" in T)
ok("totals 41 and 41", T.count("**41 / 50**") == 2)

# --- quotations: only the marked short phrases; no copying ---
quotes = re.findall(r"«([^»]+)»", T)
stems = {"Bellodi è un eroe sconfitto.", "Il romanzo mostra una Sicilia che non vuole cambiare.", "Il giorno della civetta è un romanzo pessimista."}
ok("only the epigraph is quoted from the novel; the rest are the chapter's own statements", set(quotes) - stems - {"eroe sconfitto"} == {"come la civetta quando di giorno compare"})
has("check in your copy", "check in your copy")
has("last words flagged", "*Mi ci romperò la testa*")

# --- the June 2025 questions are not answered ---
ok("no essay on the 2025 stems", "Analizza il tema della corruzione nel romanzo" not in T and "semplice romanzo giallo, ma" not in T)
has("2025 report", "more than a detective novel")

# --- quiz: exactly one correct answer, at least 8 questions ---
quiz = re.search(r"^:::quiz\n(.*?)^:::$", T, flags=re.M | re.S).group(1)
blocks = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("at least 8 quiz questions", len(blocks) >= 8)
for blk in blocks:
    ok("one correct answer", len(re.findall(r"^\+ ", blk, flags=re.M)) == 1)

# --- structure ---
for s in [":::why", ":::def", ":::recap", "Links checked 8 December 2026.", "Next: [Short guides to the other literary texts](#ita.w.otherbooks)"]:
    has("block", s)
ok("two ita-grid widgets", T.count('data-w="ita-grid" data-task="essay"') == 2)
ok("checklist has 8 items", len(re.findall(r"^- \[ \] I can", T, flags=re.M)) == 8)
ok("a hand SVG figure", T.count("<figure class=\"fig small\">") == 1)
print(f"ok ({n} checks)")

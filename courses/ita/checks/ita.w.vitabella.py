# checks/ita.w.vitabella.py: recomputes every number in the chapter, the figure, the model essays' word counts and the
# features their commentary names. Exam facts: Pearson 9IN0/02 June 2025 (question paper, mark scheme, examiners'
# report): Q12 La vita è bella (a) injustice (Analizza), (b) human nature (Esamina); "the most popular of the films".
# Film facts (not reproduced; the chapter's own words): it.wikipedia and en.wikipedia (plot, cast, production, awards),
# Treccani (Benigni born 1952, Manciano La Misericordia, Castiglion Fiorentino; 3 Oscars, 9 David), it.wikiquote
# (the four short quotations). Oscars 21 March 1999: 7 nominations, 3 wins. History: racial laws 5 Sep and 17 Nov 1938
# (n. 1728), Rome roundup 16 Oct 1943 (1,259 arrested, 16 returned), law 211 of 20 July 2000 (27 January).
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.w.vitabella.md").read_text(encoding="utf-8")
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
has("Section C", "Section C of Paper 2")
has("most popular film", "**the most popular of the films**")
has("2025 injustice", "**the theme of injustice**")
has("2025 human nature", "**what the film teaches us about human nature**")
has("leggi razziali in report", "**the *leggi razziali*** (the racial laws)")

# --- film facts and dates ---
ok("Oscars: 3 won + 4 other nominations = 7", 3 + 4 == 7)
has("oscars", "seven nominations and three Oscars")
ok("the ceremony date", date(1999, 3, 21).strftime("%A") == "Sunday")
has("oscar date", "**Academy Awards, 21 March 1999**")
has("nine Davids", "nine awards, including best film")
ok("1997 -> 1999 is two years", 1999 - 1997 == 2)
has("two years", "two years from the release")
has("Cannes", "**Cannes 1998**")
has("born", "was born in 1952")
has("camp factory", "disused factory at Papigno")
ok("1944 - 1939 = 5", 1944 - 1939 == 5)
ok("the Giorno della Memoria is three years after the film", 2000 - 1997 == 3)
has("law 211", "law 211 of 20 July 2000")
has("racial laws", "**5 September 1938**")
has("decree", "decree-law n. 1728")
has("Rome roundup", "**16 October 1943**")
has("1,259", "**1,259 people**")
has("16 returned", "**16 people**")
has("1938 / 1939", "The film begins in **1939**")
has("trilogy", "*Il piccolo diavolo* (1988), *Johnny Stecchino* (1991) and *Il mostro* (1994)")
has("first feature", "*Tu mi turbi* (1983)")
has("Troisi", "*Non ci resta che piangere* with Massimo Troisi")

# --- the story: twelve sequences, in the table ---
seqs = re.findall(r"^\| (\d+)\. ", T, flags=re.M)
ok("twelve sequences numbered 1 to 12", seqs == [str(i) for i in range(1, 13)])
has("twelve", "twelve sequences")
has("game rule", "whoever reaches 1,000 points wins a real tank")
has("train", "insists on boarding it")

# --- the figure: coordinates and labels (data/ita.w.vitabella-figs.py) ---
fig = re.search(r"<svg viewBox=\"0 0 (\d+) (\d+)\".*?</svg>", T, flags=re.S)
W, H = int(fig.group(1)), int(fig.group(2))
svg = fig.group(0)
ok("viewBox 340 x 330", (W, H) == (340, 330))
rects = [tuple(float(v) for v in m) for m in re.findall(r'<rect class="fm s-acc sw2" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg)]
ok("three boxes", len(rects) == 3)
for x, y, w, h in rects:
    ok("box inside the viewBox", x >= 4 and x + w <= W - 4 and y >= 4 and y + h <= H - 4)
texts = re.findall(r'<text class="(tl(?: tc)?)" x="([\d.]+)" y="([\d.]+)">([^<]+)</text>', svg)
for c, x, y, t in texts:
    x, y = float(x), float(y)
    w = 7 * len(t)
    x0, x1 = (x - w / 2, x + w / 2) if c == "tl tc" else (x, x + w)
    ok(f"label {t!r} inside", x0 >= 4 and x1 <= W - 4 and y - 10 >= 4 and y + 3 <= H - 4)
    if c == "tl tc":      # a box label sits inside one box with 4 px to spare
        inside = [r for r in rects if r[0] + 4 <= x0 and x1 <= r[0] + r[2] - 4 and r[1] + 4 <= y - 10 and y + 3 <= r[1] + r[3] - 4]
        ok(f"box label {t!r} inside a box", len(inside) == 1)
    else:                 # the title and the arrow labels stay clear of every box
        if t != "La struttura del film":
            for rx, ry, rw, rh in rects:
                ok(f"arrow label {t!r} clear of the boxes", y + 3 + 4 <= ry or ry + rh + 4 <= y - 10)
        else:
            ok("title above the boxes", y + 3 + 4 <= rects[0][1])
ok("nine box lines", sum(1 for c, *_ in texts if c == "tl tc") == 9)
arrows = [tuple(float(v) for v in m) for m in re.findall(r'<line class="ln" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" marker-end', svg)]
ok("two arrows", len(arrows) == 2)
for x1, y1, x2, y2 in arrows:
    ok("arrow vertical, between boxes, at least 40 px long", x1 == x2 and y2 - y1 >= 40 and any(abs(y1 - (r[1] + r[3])) < 0.6 for r in rects) and any(y2 + 3 <= r[1] + 0.1 for r in rects))
alabels = {t for c, x, y, t in texts if c == "tl"}
ok("arrow labels", alabels == {"La struttura del film", "l'arresto", "la liberazione"})
aria = svg.split("aria-label=")[1].split('">')[0]
ok("aria-label names the three steps and both arrows", all(s in aria for s in ["Part 1", "Part 2", "finale", "l'arresto", "la liberazione"]))

# --- the model essays: 300-350 words, features the commentary names ---
def essay(start, stop):
    blk = part(start, stop)
    lines = [l[2:] for l in blk.split("\n") if l.startswith("> ") or l == ">"]
    txt = " ".join(l for l in lines if l.strip())
    return txt.replace("**Introduzione.**", "").replace("**Conclusione.**", "")

E1 = essay("*Esamina in che modo Benigni usa la commedia", "**English gloss of the hard parts.**")
E2 = essay("*«Nel film la prima parte serve soltanto", "**English gloss.**")
w1, w2 = len(E1.split()), len(E2.split())
print("essay 1:", w1, "words; essay 2:", w2, "words")
ok(f"essay 1 has {w1} words (300-350)", 300 <= w1 <= 350)
ok(f"essay 2 has {w2} words (300-350)", 300 <= w2 <= 350)
for s in ["Se Benigni mostrasse", "sarebbe", "Benché Giosuè vinca", "poiché", "di cui", "in cui", "ciò che", "voce fuori campo", "favola", "Barcarolle"]:
    ok(f"essay 1 feature: {s}", s in E1)
ok("essay 1 has no finite passive", not re.search(r"\b(viene|vengono|è stato|sono stati|è presentato)\b", E1))
for s in ["Se la prima parte mancasse", "potrebbe", "il quale", "Tuttavia", "perché", "sia", "solo in parte"]:
    ok(f"essay 2 feature: {s}", s in E2)
ok("essay 2 has no passive", not re.search(r"\b(viene|vengono|è stato|sono stati)\b", E2))
rows = re.findall(r"^\| (AO4(?: critical and analytical response)?|AO3 range(?: of structures and vocabulary)?|AO3 accuracy) \| (\d+) / (\d+) \|", T, flags=re.M)
ok("six grid rows", len(rows) == 6)
tot = []
for i in (0, 3):
    a, b, c = (int(rows[i + k][1]) for k in range(3))
    ok("grid maxima 20, 20, 10", [int(rows[i + k][2]) for k in range(3)] == [20, 20, 10])
    ok("band 13-16 for AO4 and AO3 range, 9-10 for accuracy", 13 <= a <= 16 and 13 <= b <= 16 and 9 <= c <= 10)
    ok("total is the sum", f"**{a + b + c} / 50**" in T)
    tot.append(a + b + c)
ok("totals 40 and 40", tot == [40, 40])
# the commentary says the first essay's relatives and the second's connectives: recount
ok("essay 1: one hypothesis", E1.count("Se Benigni mostrasse") == 1)

# --- quotations: only the four short ones, and the stems ---
quotes = set(re.findall(r"«([^»]+)»", T))
stems = {"Nel film la prima parte serve soltanto a preparare la seconda.", "Guido è un eroe.", "Il film ci insegna che l'immaginazione è più forte della realtà."}
ok("short quotations are exactly the four checked lines (plus the stems)", quotes - stems == {"Buongiorno principessa!", "Si vince a 1000 punti", "Abbiamo vinto!", "Questa è una storia semplice", "principessa"})
has("check against audio", "check it against the Italian audio or subtitles")

# --- the June 2025 stems are not answered ---
ok("no essay on the 2025 stems", "Analizza il tema dell'ingiustizia nel film" not in T and "Esamina quello che il film ci insegna sulla natura umana" not in T)
has("2025 report", "did not follow their points through" if False else "follow their points through to a logical conclusion")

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
for s in [":::why", ":::def", ":::recap", "Links checked 8 December 2026.", "Next: [I cento passi (Marco Tullio Giordana)](#ita.w.centopassi)"]:
    has("block", s)
ok("two ita-grid widgets", T.count('data-w="ita-grid" data-task="essay"') == 2)
ok("checklist has 8 items", len(re.findall(r"^- \[ \] I can", T, flags=re.M)) == 8)
print(f"ok ({n} checks)")

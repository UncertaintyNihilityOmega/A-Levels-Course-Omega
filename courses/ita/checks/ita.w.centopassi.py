# checks/ita.w.centopassi.py: recomputes every number in the chapter, the figure, the model essays' word counts and the
# features their commentary names. Exam facts: Pearson 9IN0/02 June 2025 (question paper, mark scheme, examiners'
# report): Q13 I cento passi (a) quotation "courageous but futile" + Valuta, (b) modernity and tradition (Analizza).
# Film facts (the chapter's own words): it.wikipedia, en.wikipedia, Treccani (Giordana b. Milan 1950; Impastato b. 1948),
# it.wikiquote and MYmovies (the three short quotations). Real case: Peppino Impastato b. 5 Jan 1948, killed 9 May 1978;
# Moro kidnapped 16 Mar 1978, found 9 May 1978; ruling May 1984 (Caponnetto); Palazzolo 5 Mar 2001, 30 years;
# Badalamenti 11 Apr 2002, life; Felicia Bartolotta d. 7 Dec 2004 aged 88; Giovanni b. 1953; Constitutional Court no. 202/1976.
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.w.centopassi.md").read_text(encoding="utf-8")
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
has("popular", "**popular once again**")
has("courageous but futile", "**courageous but futile**")
has("modernity and tradition", "**the conflict between modernity and tradition**")
has("not entirely futile", "**not entirely futile**")
has("overly narrative", "**overly narrative**")

# --- the real case: dates and numbers ---
born, killed = date(1948, 1, 5), date(1978, 5, 9)
age = killed.year - born.year - ((killed.month, killed.day) < (born.month, born.day))
ok("Peppino was 30 when he was killed", age == 30)
has("age 30", "He is **30 years old**")
has("born", "**5 January 1948**")
has("killed", "**9 May 1978**")
ok("Moro: kidnapped 16 March, found 9 May", (date(1978, 5, 9) - date(1978, 3, 16)).days + 1 == 55)
has("Moro", "kidnapped by the Red Brigades on 16 March")
ok("2002 - 1978 = 24", 2002 - 1978 == 24)
has("24 years", "(2002 − 1978 = 24)")
ok("the election was five days after the murder", (date(1978, 5, 14) - killed).days == 5)
has("election", "**14 May 1978**")
ok("1976 + 1 = 1977 (the free radios, Radio Aut)", 1976 + 1 == 1977)
has("sentence 202", "sentence no. 202, filed 28 July 1976")
has("Radio Aut", "**Radio Aut**")
has("Manzella 1963", "**1963** by a car bomb")
has("1965", "**1965**")
has("ruling 1984", "**May 1984**")
has("report 2000", "**6 December 2000**")
has("Palazzolo", "**5 March 2001**: Vito Palazzolo is sentenced to 30 years")
has("Badalamenti", "**11 April 2002**: **Gaetano Badalamenti**")
has("Felicia", "7 December 2004 at the age of 88")
ok("Felicia 1916-2004 -> 88", 2004 - 1916 - 1 <= 88 <= 2004 - 1916)
has("Giovanni 1953", "born in 1953")
ok("Giovanni five years younger", 1953 - 1948 == 5)
has("film date", "**Released in Italy on 1 September 2000**")
has("Giordana", "born in Milan in 1950")
has("Locarno", "*Maledetti vi amerò* (1980)")
has("Venice", "**Venice 2000**")
has("David", "**David di Donatello 2001**")

# --- the story: twelve sequences, in the table ---
seqs = re.findall(r"^\| (\d+)\. ", T, flags=re.M)
ok("twelve sequences numbered 1 to 12", seqs == [str(i) for i in range(1, 13)])
has("twelve", "twelve sequences")

# --- the figure: coordinates and labels (data/ita.w.centopassi-figs.py) ---
fig = re.search(r"<svg viewBox=\"0 0 (\d+) (\d+)\".*?</svg>", T, flags=re.S)
W, H = int(fig.group(1)), int(fig.group(2))
svg = fig.group(0)
ok("viewBox 340 x 214", (W, H) == (340, 214))
rects = [tuple(float(v) for v in m) for m in re.findall(r'<rect class="fm s-acc sw2" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg)]
ok("six boxes", len(rects) == 6)
for x, y, w, h in rects:
    ok("box inside the viewBox", x >= 4 and x + w <= W - 4 and y >= 4 and y + h <= H - 4)
texts = re.findall(r'<text class="(tl(?: tc)?)" x="([\d.]+)" y="([\d.]+)">([^<]+)</text>', svg)
names = [t for c, x, y, t in texts if c == "tl tc" and any(abs(float(x) - (r[0] + r[2] / 2)) < 0.6 and r[1] < float(y) < r[1] + r[3] for r in rects)]
ok("box labels", sorted(names) == sorted(["Stefano Venuti", "Cesare Manzella", "Peppino", "Badalamenti", "Felicia", "Luigi"]))
for c, x, y, t in texts:
    x, y = float(x), float(y)
    w = 7 * len(t)
    x0, x1 = (x - w / 2, x + w / 2) if c == "tl tc" else (x, x + w)
    ok(f"label {t!r} inside", x0 >= 4 and x1 <= W - 4 and y - 10 >= 4 and y + 3 <= H - 4)
    if t in names:
        r = [r for r in rects if abs(x - (r[0] + r[2] / 2)) < 0.6 and r[1] < y < r[1] + r[3]][0]
        ok(f"box label {t!r} fits its box", x0 >= r[0] + 2 and x1 <= r[0] + r[2] - 2)
    elif t != "I personaggi del film":
        for rx, ry, rw, rh in rects:      # edge labels stay 4 px clear of every box
            ok(f"label {t!r} clear of boxes", x1 + 4 <= rx or rx + rw + 4 <= x0 or y + 3 + 4 <= ry or ry + rh + 4 <= y - 10)
elabels = [t for c, x, y, t in texts if t not in names and t != "I personaggi del film"]
ok("six edge labels", set(elabels) == {"avversari", "denuncia", "moglie di", "maestro di", "figlio di", "amico di"} and len(elabels) == 6)
lines = [tuple(float(v) for v in m) for m in re.findall(r'<line class="ln" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', svg)]
ok("six lines", len(lines) == 6)
aria = svg.split("aria-label=")[1].split('">')[0]
ok("aria-label names every character", all(s in aria for s in ["Stefano Venuti", "Peppino", "Felicia", "Cesare Manzella", "Badalamenti", "Luigi"]))

# --- the model essays: 300-350 words, features the commentary names ---
def essay(start, stop):
    blk = part(start, stop)
    lines = [l[2:] for l in blk.split("\n") if l.startswith("> ") or l == ">"]
    txt = " ".join(l for l in lines if l.strip())
    return txt.replace("**Introduzione.**", "").replace("**Conclusione.**", "")

E1 = essay("*Spiega come Giordana usa la radio", "**English gloss of the hard parts.**")
E2 = essay("*«Il vero nemico di Peppino", "**English gloss.**")
w1, w2 = len(E1.split()), len(E2.split())
print("essay 1:", w1, "words; essay 2:", w2, "words")
ok(f"essay 1 has {w1} words (300-350)", 300 <= w1 <= 350)
ok(f"essay 2 has {w2} words (300-350)", 300 <= w2 <= 350)
for s in ["se bastasse", "morirebbe", "Poiché", "Quanto più", "tanto più", "su cui", "permesse dalla Corte costituzionale", "Eppure", "Tuttavia", "modernità", "satira"]:
    ok(f"essay 1 feature: {s}", s in E1)
ok("essay 1 has no subjunctive of opinion or concession", not re.search(r"\b(Benché|Sebbene|Credo che|Penso che)\b", E1))
for s in ["Se il silenzio fosse", "sarebbe stato ucciso", "Benché la minaccia sia evidente", "ciò che", "Tuttavia", "sia più pericoloso", "solo in parte"]:
    ok(f"essay 2 feature: {s}", s in E2)
rows = re.findall(r"^\| (AO4(?: critical and analytical response)?|AO3 range(?: of structures and vocabulary)?|AO3 accuracy) \| (\d+) / (\d+) \|", T, flags=re.M)
ok("six grid rows", len(rows) == 6)
tot = []
for i in (0, 3):
    a, b, c = (int(rows[i + k][1]) for k in range(3))
    ok("grid maxima 20, 20, 10", [int(rows[i + k][2]) for k in range(3)] == [20, 20, 10])
    ok("band 13-16 for AO4 and AO3 range, 9-10 for accuracy", 13 <= a <= 16 and 13 <= b <= 16 and 9 <= c <= 10)
    ok("total is the sum", f"**{a + b + c} / 50**" in T)
    tot.append(a + b + c)
ok("totals 41 and 40", tot == [41, 40])

# --- quotations: only the three checked lines (and the stems); the coarse title is not in guillemets ---
quotes = set(re.findall(r"«([^»]+)»", T))
stems = {"La ribellione di Peppino è…", "Il vero nemico di Peppino non è la mafia ma il silenzio.", "Con la sua morte Peppino ottiene più di quanto ottiene in vita.", "Peppino è un eroe."}
ok("short quotations are exactly the four checked lines (it.wikipedia for the Mafiopoli line) (plus the stems)", quotes - stems == {"Cento passi ci sono da casa nostra, cento passi!", "La mafia uccide, il silenzio pure!", "Non ci vuole niente a distruggere la bellezza.", "sentiamo l'inno nazionale di Mafiopoli"})
has("check against audio", "check it against the Italian audio or subtitles")

# --- the June 2025 stems are not answered ---
ok("no essay on the 2025 stems", "Analizza il conflitto tra modernità e tradizione" not in T)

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
for s in [":::why", ":::def", ":::recap", "Links checked 8 December 2026.", "Next: [Short guides to the other films](#ita.w.otherfilms)"]:
    has("block", s)
ok("two ita-grid widgets", T.count('data-w="ita-grid" data-task="essay"') == 2)
ok("checklist has 8 items", len(re.findall(r"^- \[ \] I can", T, flags=re.M)) == 8)
print(f"ok ({n} checks)")

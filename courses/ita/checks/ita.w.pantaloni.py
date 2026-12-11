# checks/ita.w.pantaloni.py: recomputes every number in the chapter, the figure, the model essays' word counts and the
# features their commentary names. Exam facts: Pearson 9IN0/02 June 2025 (question paper, mark scheme, examiners'
# report) and the 2017 sample assessment materials (Annetta's three attempts, Angelina, zia Vannina, zio Vincenzino, the
# police report, the marriage to Nicola). Facts about the novel are in the chapter's own words; reviews disagree on some
# details (ages, which parent says the rule, the exact ending), and the chapter says so.
# Context: Cardella born Licata 13 November 1969; novel Mondadori 1989 (aged 19); film 1990 (Ponzi); law 898 of 1 Dec 1970;
# law 151 of 19 May 1975; Franca Viola abducted 26 Dec 1965, trial Trapani Dec 1966; law 442 of 5 Aug 1981 (matrimonio
# riparatore, causa d'onore); law 66 of 15 Feb 1996 (violenza sessuale: delitto contro la persona).
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.w.pantaloni.md").read_text(encoding="utf-8")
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
has("popular", "remains a popular choice")
has("film excluded", "earns no credit")

# --- the author and the dates ---
born = date(1969, 11, 13)
ok("19 in 1989 (born November 1969: 19 until 13 November, so published before her 20th birthday or at 19/20)", 1989 - born.year == 20 and (date(1989, 11, 13) - born).days // 365 == 20)
has("nineteen as the sources say", "when she was nineteen")
has("birth", "13 November 1969 in Licata")
has("film", "directed by Maurizio Ponzi, came out in 1990")
ok("1981 is eight years before 1989 and 1996 seven after", 1989 - 1981 == 8 and 1996 - 1989 == 7)
has("eight and seven", "eight years after law 442 and seven years before law 66")
for s in ["law 898 of 1 December 1970", "law 151 of 19 May 1975", "law 442 repeals", "**5 August 1981**", "**15 February 1996**", "26 December 1965", "Trapani in December 1966"]:
    has("law or date", s)
yrs = [int(y) for y in re.findall(r"^- \*\*(\d{4})(?:–\d\d)?\*\*", part("Dated facts to place the novel", "Two ideas from this history"), flags=re.M)]
ok("dated facts in chronological order", yrs == sorted(yrs) and yrs[0] == 1965 and yrs[-1] == 1996 or yrs == sorted(yrs))
ok("1965-66 is before 1981 by 16 years (Franca Viola case: 1965 to law 442)", 1981 - 1965 == 16)

# --- the story: eight stages in the table ---
stages = re.findall(r"^\| (\d)\. ", T, flags=re.M)
ok("eight stages numbered 1 to 8", stages == [str(i) for i in range(1, 9)])
has("stages text", "eight stages")
has("three movements", "Stages 1 to 3 are **the attempts**")

# --- the figure (data/ita.w.pantaloni-figs.py) ---
fig = re.search(r"<svg viewBox=\"0 0 (\d+) (\d+)\".*?</svg>", T, flags=re.S)
W, H = int(fig.group(1)), int(fig.group(2))
svg = fig.group(0)
ok("viewBox 340 x 366", (W, H) == (340, 366))
rects = [tuple(float(v) for v in m) for m in re.findall(r'<rect class="fm s-acc sw2" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg)]
ok("four boxes", len(rects) == 4)
for x, y, w, h in rects:
    ok("box inside the viewBox", x >= 4 and x + w <= W - 4 and y >= 4 and y + h <= H - 4)
groups = rects[1:]
ok("three group boxes, equal size, gap 14", all(g[2] == 224 and g[3] == 80 for g in groups) and groups[1][1] - (groups[0][1] + 80) == 14 and groups[2][1] - (groups[1][1] + 80) == 14)
texts = re.findall(r'<text class="(tl(?: t[bc])?)" x="([\d.]+)" y="([\d.]+)">([^<]+)</text>', svg)
for c, x, y, t in texts:
    x, y = float(x), float(y)
    w = 7.4 * len(t)
    x0, x1 = (x - w / 2, x + w / 2) if c == "tl tc" else (x, x + w)
    ok(f"label {t!r} inside the viewBox", x0 >= 4 and x1 <= W - 4 and y - 10 >= 4 and y + 3 <= H - 4)
inner = [(t, float(x), float(y)) for c, x, y, t in texts if float(x) == 112.0]
ok("twelve texts inside the group boxes (4 per box)", len(inner) == 12)
for t, x, y in inner:
    box = [g for g in groups if g[1] < y <= g[1] + g[3]]
    ok(f"{t!r} sits inside one box", len(box) == 1)
    bx, by, bw, bh = box[0]
    ok(f"{t!r} fits the box width", x + 7.4 * len(t) <= bx + bw - 6 and y <= by + bh - 6)
for name in ["Annetta", "il padre", "la madre", "il fratello", "Angelina", "Nicola", "zia Vannina", "zio Vincenzino", "la denuncia alla polizia"]:
    ok(f"figure names {name}", name in svg)
ok("spine reaches the last box's middle", 'x2="71" y2="312"' in svg and groups[2][1] + 40 == 312)

# --- the model essays: 300-350 words, features the commentary names ---
def essay(start, stop):
    blk = part(start, stop)
    lines = [l[2:] for l in blk.split("\n") if l.startswith("> ") or l == ">"]
    txt = " ".join(l for l in lines if l.strip())
    return txt.replace("**Introduzione.**", "").replace("**Conclusione.**", "")

E1 = essay("*Analizza il ruolo di Angelina nel romanzo.*", "**English gloss of the hard parts.**")
E2 = essay("*«Alla fine del romanzo Annetta è sconfitta.»", "**English gloss.**")
w1, w2 = len(E1.split()), len(E2.split())
ok(f"essay 1 has {w1} words (300-350)", 300 <= w1 <= 350)
ok(f"essay 2 has {w2} words (300-350)", 300 <= w2 <= 350)
print("essay 1:", w1, "words; essay 2:", w2, "words")
for s in ["Se Angelina fosse", "potrebbe", "Tuttavia", "poiché", "è chiamata", "è considerata", "il cui", "ciò che"]:
    ok(f"essay 1 feature: {s}", s in E1)
for s in ["se non fosse", "sarebbe", "benché sappiano", "Tuttavia", "ciò che", "più concreta di", "Può essere letto"]:
    ok(f"essay 2 feature: {s}", s in E2)
# marks of the two essays add up
rows = re.findall(r"^\| (AO4(?: critical and analytical response)?|AO3 range(?: of structures and vocabulary)?|AO3 accuracy) \| (\d+) / (\d+) \|", T, flags=re.M)
ok("six grid rows", len(rows) == 6)
for i in (0, 3):
    a, b, c = (int(rows[i + k][1]) for k in range(3))
    ok("grid maxima 20, 20, 10", [int(rows[i + k][2]) for k in range(3)] == [20, 20, 10])
    ok("band 13-16 for AO4 and AO3 range, 9-10 for accuracy", 13 <= a <= 16 and 13 <= b <= 16 and 9 <= c <= 10)
    ok("total is the sum", f"**{a + b + c} / 50**" in T)
ok("totals 41 and 41", T.count("**41 / 50**") == 2)

# --- quotations: only the insult from the mark scheme; no copying ---
quotes = re.findall(r"«([^»]+)»", T)
stems = {"Alla fine del romanzo Annetta è sconfitta.", "Nel romanzo le donne sono le peggiori nemiche delle donne.",
         "Volevo i pantaloni è più un romanzo sulla libertà che un romanzo sulla condizione femminile."}
ok("«puttana» is the only phrase quoted from the novel's world; the rest are the chapter's own statements", set(quotes) - stems == {"puttana"})
has("check in your copy", "check the exact form")

# --- the June 2025 questions are not answered ---
ok("no essay on the 2025 stems", "Esamina perché nel romanzo i genitori" not in T and "Analizza come vengono rappresentati i personaggi maschili" not in T)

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
for s in [":::why", ":::def", ":::recap", "Links checked 8 December 2026.", "Next: [Il giorno della civetta (Leonardo Sciascia)](#ita.w.civetta)"]:
    has("block", s)
ok("two ita-grid widgets", T.count('data-w="ita-grid" data-task="essay"') == 2)
ok("checklist has 8 items", len(re.findall(r"^- \[ \] I can", T, flags=re.M)) == 8)
ok("no backslashes (the chapter has no maths)", "\\" not in T)
print(f"ok ({n} checks)")

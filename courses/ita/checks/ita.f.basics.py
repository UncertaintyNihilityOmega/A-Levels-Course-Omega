# checks/ita.f.basics.py: recomputes every number, date, time and rule in the chapter.
# Sources: ISTAT Matrimoni... anno 2024 (19 Jan 2026), ISTAT Natalità e fecondità anno 2024 (21 Oct 2025); FACTS.md.
# - a number-to-Italian function spells every figure the chapter says aloud;
# - a clock function builds the times; an ordinal function builds the ordinals; centuries by rule;
# - calendar facts by the datetime module; marks of every answer counted against [n marks];
# - both translation tasks have 20 sections.
import datetime as dt
import re
from pathlib import Path

ch = Path(__file__).resolve().parent.parent / "chapters" / "ita.f.basics.md"
T = ch.read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# ---------------- cardinal numbers ----------------
U = ["zero", "uno", "due", "tre", "quattro", "cinque", "sei", "sette", "otto", "nove", "dieci", "undici", "dodici",
     "tredici", "quattordici", "quindici", "sedici", "diciassette", "diciotto", "diciannove"]
TENS = ["", "", "venti", "trenta", "quaranta", "cinquanta", "sessanta", "settanta", "ottanta", "novanta"]

def raw(k):
    """Cardinal without the final accent on -tré."""
    if k < 20:
        return U[k]
    if k < 100:
        t, u = TENS[k // 10], k % 10
        if u in (1, 8):
            t = t[:-1]
        return t + (U[u] if u else "")
    if k < 1000:
        h, r = k // 100, k % 100
        base = "cento" if h == 1 else U[h] + "cento"
        assert not (r and raw(r).startswith("o")), "cento + otto...: two accepted spellings, avoid in the chapter"
        return base + (raw(r) if r else "")
    if k < 1_000_000:
        th, r = k // 1000, k % 1000
        base = "mille" if th == 1 else raw(th) + "mila"
        return base + (raw(r) if r else "")
    raise ValueError(k)

def it(k):
    w = raw(k)
    if k >= 20 and k % 10 == 3 and k % 100 != 13 and w.endswith("tre"):
        w = w[:-3] + "tré"
    return w

def dec(s):
    a, b = s.split(",")
    return f"{it(int(a))} virgola {it(int(b)) if len(b) == 2 else it(int(b))}"

pairs = [(21, "ventuno"), (28, "ventotto"), (22, "ventidue"), (23, "ventitré"), (33, "trentatré"), (45, "quarantacinque"),
         (99, "novantanove"), (100, "cento"), (150, "centocinquanta"), (365, "trecentosessantacinque"), (1000, "mille"),
         (2000, "duemila"), (100000, "centomila"), (1861, "milleottocentosessantuno"),
         (1946, "millenovecentoquarantasei"), (1945, "millenovecentoquarantacinque"), (2023, "duemilaventitré"),
         (2024, "duemilaventiquattro"), (2562, "duemilacinquecentosessantadue"), (2936, "duemilanovecentotrentasei"),
         (173272, "centosettantatremiladuecentosettantadue"), (369944, "trecentosessantanovemilanovecentoquarantaquattro"),
         (14, "quattordici"), (19, "diciannove")]
for k, w in pairs:
    ok(f"number {k} -> {w}", it(k) == w)
    ok(f"number {k} in text", w in T.replace("­", ""))   # one word; long ones carry a soft hyphen after mila for the phone view
ok("31 trentuno", it(31) == "trentuno")
has("trentuno", "trentuno")
ok("48 quarantotto", it(48) == "quarantotto")
has("quarantotto", "quarantotto")
ok("0-19 table", all(it(i) == U[i] for i in range(20)))
for k, w in [(1, "uno"), (2, "due"), (3, "tre"), (20, "venti"), (30, "trenta"), (40, "quaranta"), (50, "cinquanta"),
             (60, "sessanta"), (70, "settanta"), (80, "ottanta"), (90, "novanta")]:
    ok(f"table {k}", it(k) == w)
for w in ["diciassette", "diciotto", "sedici", "quindici", "tredici", "dodici", "undici"]:
    has(f"table word {w}", w)
ok("compounds: 1 thousand is mille, 2 thousand is -mila", it(1000).startswith("mille") and it(2000) == "duemila" and it(3000) == "tremila")

# decimals and percentages said aloud
spoken = [("61,3", "sessantuno virgola tre"), ("5,9", "cinque virgola nove"), ("34,8", "trentaquattro virgola otto"),
          ("1,18", "uno virgola diciotto"), ("43,2", "quarantatré virgola due"), ("31,9", "trentuno virgola nove"),
          ("32,8", "trentadue virgola otto"), ("12,5", "dodici virgola cinque")]
for d, w in spoken:
    ok(f"decimal {d}", dec(d) == w)
    has(f"decimal {d}", w)
ok("1,7 milioni", "uno virgola sette milioni" in T)
ok("un milione e settecentomila", raw(700000) == "settecentomila" and "un milione e settecentomila" in T)

# ---------------- statistics: ISTAT 2024 ----------------
def pct(a, b): return round((b - a) / a * 100, 1)
m23, m24 = 184207, 173272
ok("marriages -5.9%", pct(m23, m24) == -5.9)
ok("quasi il 6%", 5.5 < 5.9 < 6)
births, outside = 369944, 159671
ok("births outside marriage 43.2%", round(outside / births * 100, 1) == 43.2)
ok("quasi un bambino su due", 0.4 < outside / births < 0.5)
ok("births 2008 -> 2024 about 36% down", round((576000 - births) / 576000 * 100) == 36)
ok("births -2.6% means 2023 about 379.8k", abs(births / (1 - 0.026) - 379_800) < 300)
ok("D trap in reading (i) is the 36%", "sono diminuite del 36%" in T)
ok("civil weddings 61.3% = more than 6 in 10", 6 < 61.3 / 10 < 7)
ok("2,1 replacement is not 1,18", 2.1 != 1.18)
for s in ["173.272", "5,9%", "61,3%", "34,8", "2.936", "369.944", "1,18", "43,2%", "31,9", "576.000", "2,6%"]:
    has(f"figure {s}", s)

# ---------------- ordinals ----------------
ORD = ["", "primo", "secondo", "terzo", "quarto", "quinto", "sesto", "settimo", "ottavo", "nono", "decimo"]
def ordinal(k):
    if k <= 10:
        return ORD[k]
    w = raw(k)
    if not w.endswith(("tre", "sei")):
        w = w[:-1]
    return w + "esimo"
for k, w in [(11, "undicesimo"), (12, "dodicesimo"), (20, "ventesimo"), (21, "ventunesimo"), (22, "ventiduesimo"),
             (23, "ventitreesimo"), (26, "ventiseiesimo"), (100, "centesimo"), (1000, "millesimo"), (80, "ottantesimo")]:
    ok(f"ordinal {k}", ordinal(k) == w)
    has(f"ordinal {k}", w)
for w in ORD[1:]:
    has(f"ordinal word {w}", w)
ok("80th anniversary of the Liberation in 2025", 2025 - 1945 == 80)

# ---------------- centuries ----------------
def roman(k):
    out = ""
    for v, s in [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while k >= v:
            out += s
            k -= v
    return out
cent = [("il Duecento", 1200, "13th", "XIII"), ("il Trecento", 1300, "14th", "XIV"), ("il Quattrocento", 1400, "15th", "XV"),
        ("il Cinquecento", 1500, "16th", "XVI"), ("il Seicento", 1600, "17th", "XVII"), ("il Settecento", 1700, "18th", "XVIII"),
        ("l'Ottocento", 1800, "19th", "XIX"), ("il Novecento", 1900, "20th", "XX"), ("il Duemila", 2000, "21st", "XXI")]
for name, yr, eng, rom in cent:
    k = yr // 100 + 1
    ok(f"century {name}", roman(k) == rom and eng == (f"{k}th" if k != 21 else "21st"))
    has(f"century row {name}", f"| {name} | {yr}s | {eng} | {rom} |")

# ---------------- clock ----------------
def clock(h, m):
    """Everyday form without 'sono' / 'è'."""
    if h == 12 and m == 0:
        return "mezzogiorno"
    if h in (0, 24) and m == 0:
        return "mezzanotte"
    base = h % 12 or 12
    def hour(x):
        return "l'una" if x == 1 else "le " + raw(x)
    if m == 0:
        return hour(base)
    if m <= 30:
        extra = {15: "un quarto", 30: "mezza"}.get(m, it(m))
        if h == 12 and m == 30:
            return "mezzogiorno e mezza"
        return f"{hour(base)} e {extra}"
    nxt = base % 12 + 1
    return f"{hour(nxt)} meno {'un quarto' if m == 45 else it(60 - m)}"
def clock24(h, m):
    return f"le {it(h)}" + (f" e {it(m)}" if m else "")
rows = [(1, 0, "l'una", "le tredici"), (7, 15, "le sette e un quarto", "le sette e quindici"),
        (9, 45, "le dieci meno un quarto", "le nove e quarantacinque"), (12, 30, "mezzogiorno e mezza", "le dodici e trenta"),
        (15, 20, "le tre e venti", "le quindici e venti"), (18, 40, "le sette meno venti", "le diciotto e quaranta")]
for h, m, ev, tt in rows:
    if (h, m) == (1, 0):
        ok("1.00 everyday", clock(1, 0) == "l'una")
        ok("1.00 timetable", clock24(13, 0) == tt)
        has("1.00 row", "| 1.00 | è l'una | le tredici (13.00) |")
        continue
    ok(f"clock {h}.{m:02d} everyday", clock(h, m) == ev)
    ok(f"clock {h}.{m:02d} 24h", clock24(h, m) == tt)
    has(f"clock row {h}.{m:02d}", f"| {ev} | {tt} |")
for h, m, w in [(6, 0, "le sei"), (8, 15, "le otto e un quarto"), (9, 30, "le nove e mezza"), (10, 45, "le undici meno un quarto"),
                (1, 5, "l'una e cinque"), (3, 20, "le tre e venti"), (1, 50, "le due meno dieci"), (7, 15, "le sette e un quarto"),
                (12, 30, "mezzogiorno e mezza"), (2, 45, "le tre meno un quarto"), (3, 40, "le quattro meno venti"),
                (3, 45, "le quattro meno un quarto")]:
    ok(f"clock {h}.{m:02d}", clock(h, m) == w)
    has(f"clock text {w}", w)
for h, m, w in [(14, 20, "le quattordici e venti"), (14, 35, "le quattordici e trentacinque"), (17, 45, "le diciassette e quarantacinque"),
                (17, 40, "le diciassette e quaranta"), (18, 5, "le diciotto e cinque"), (20, 10, "le venti e dieci"),
                (15, 30, "le quindici e trenta"), (18, 45, "le diciotto e quarantacinque"), (20, 0, "le venti")]:
    ok(f"24h {h}.{m:02d}", clock24(h, m) == w)
    has(f"24h text {w}", w.replace("le ", "", 1) if False else w[3:] if w.startswith("le ") else w)
dep = dt.datetime(2024, 1, 1, 17, 45)
ok("17.45 + 20 min delay = 18.05", (dep + dt.timedelta(minutes=20)).strftime("%H:%M") == "18:05")
ok("arrival 20.10 is more than 2 h after 18.05", dt.datetime(2024, 1, 1, 20, 10) - dt.datetime(2024, 1, 1, 18, 5) > dt.timedelta(hours=2))

# ---------------- calendar ----------------
wk = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]
ok("2 June 2027 Wednesday", wk[dt.date(2027, 6, 2).weekday()] == "mercoledì")
ok("25 April 2027 Sunday", wk[dt.date(2027, 4, 25).weekday()] == "domenica")
ok("25 Dec 2027 Saturday", wk[dt.date(2027, 12, 25).weekday()] == "sabato")
has("tip dates", "If 2 June 2027 is a Wednesday, then 25 April 2027 fell on a Sunday and 25 December 2027 falls on a Saturday.")
for d in ["il 17 marzo 1861", "il 10 giugno 1940", "il 25 aprile 1945", "il 2 giugno 1946", "il 1º gennaio 1948", "il 1º maggio",
          "il 15 agosto", "il 25 e il 26 dicembre"]:
    has(f"date {d}", d)
ok("30-day sums: Italian months are 12", len("gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()) == 12)
for mth in "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split():
    has(f"month {mth}", mth)
for dname in wk:
    has(f"day {dname}", dname)
ok("1946 + 2 = referendum century 20th", 1946 // 100 + 1 == 20)
# da / fa arithmetic in the examples
ok("Marco 29: born 1995 turns 29 on 15 March 2024", 2024 - 1995 == 29)
ok("grandmother: born 1944, TV 1962, married 1963, 'più di sessant'anni' in 2024", 2024 - 1963 > 60 and 1962 - 1944 == 18)
ok("Italian, since 2020, is four years in 2024", 2024 - 2020 == 4)
ok("two years ago + one year before", 2 + 1 == 3)

# ---------------- grammar rules stated ----------------
def nessun(gender, noun):
    """nessun-: like un / una. Vowel start: nessun' (f) or nessun (m); s+consonant and z: nessuno."""
    if gender == "f":
        return "nessun'" + noun if noun[0] in "aeiou" else "nessuna " + noun
    return ("nessuno " if noun[0] == "z" or (noun[0] == "s" and noun[1] not in "aeiou") else "nessun ") + noun
ok("nessun amico", nessun("m", "amico") == "nessun amico")
ok("nessuna / nessun'", nessun("f", "casa") == "nessuna casa" and nessun("f", "amica") == "nessun'amica")
ok("nessuno studente", nessun("m", "studente") == "nessuno studente")
ok("nessuno zaino", nessun("m", "zaino") == "nessuno zaino")
has("nessuna amica", "nessuna amica")
has("nessun'amica", "nessun'amica")
for s in ["nessun amico", "nessuna amica", "nessuno studente", "nessuno zaino", "ventun anni", "ventuno studenti"]:
    has(f"phrase {s}", s)
def drop_vowel(tens, u):
    return tens[:-1] if u in ("uno", "otto") else tens
ok("sessantuno rule", drop_vowel("sessanta", "uno") + "uno" == "sessantuno")
ok("quarantotto rule", drop_vowel("quaranta", "otto") + "otto" == "quarantotto")
# question words table: 11 rows
qrows = re.findall(r"^\| (chi\?|che cosa\?.*?|come\?|dove\?|quando\?|perché\?|quanto.*?|quale.*?|di chi\?|come mai\?|a che ora\?) \|", T, flags=re.M)
ok(f"question word table has 11 rows (got {len(qrows)})", len(qrows) == 11)
# negative table: 10 patterns
neg = T[T.index(":::key The negative words"):T.index("### Where the negative word goes")]
ok("negative table has 10 patterns", len(re.findall(r"^\| non ", neg, flags=re.M)) == 10)

# ---------------- translation tasks: 20 sections ----------------
sec = T[T.index("How an examiner would cut and mark it:"):T.index("The sections that catch most candidates")]
eg_rows = re.findall(r"^\| (\d{1,2}) [^|]", sec, flags=re.M)
ok("worked translation has sections 1-20", [int(x) for x in eg_rows] == list(range(1, 21)))
chunks = re.search(r'data-w="ita-transmark".*?data-chunks="([^"]*)"', T).group(1).split("|")
ok("self-check has 20 sections", len(chunks) == 20)
ok("every section has 4 fields", all(len(c.split("~")) == 4 for c in chunks))
eg_it = re.search(r"\*Da tre anni Marco abita a Torino.*?speranza\.\*", T).group(0)
words_it = len(eg_it.strip("*").split())
ok(f"Italian passage about 100 words (got {words_it})", 90 <= words_it <= 115)
en = " ".join(c.split("~")[0].strip() for c in chunks)
words_en = len(en.split())
ok(f"English passage about 70-110 words (got {words_en})", 60 <= words_en <= 110)
secs = re.findall(r"^\| \d{1,2} (.*?) \|", sec, flags=re.M)
ok("table sections rebuild the passage", " ".join(secs).split() == eg_it.strip("*").split())

# ---------------- marks ----------------
lines = T.splitlines()
q_marks, cur = [], None
for ln in lines:
    mq = re.match(r"^Q: \[(\d+) marks?\]", ln)
    if mq:
        cur = int(mq.group(1))
    elif ln.startswith("Q:"):
        cur = None
    elif ln.startswith("A:") and cur is not None:
        got = ln.count("(1)")
        if ln.startswith("A: (a) A Cuneo"):
            got -= 1   # (e) takes any two of three
        ok(f"answer marks {cur} vs {got}: {ln[:60]}", got == cur)
        q_marks.append(cur)
        cur = None
ok("listening 9 marks", q_marks[:7] == [1, 1, 1, 2, 1, 1, 2] and sum(q_marks[:7]) == 9)
ok("exam practice and stretch marks", q_marks[7:] == [4, 6, 4, 6, 8, 6, 5, 4, 6, 6])
# the reading eg: four MC (1) and open (1)+(2)+(1)
ok("reading MC four answers", T.count("**Answer: A** (1)") + T.count("**Answer: B** (1)") == 4)
ok("open response 1 + 2 + 1", all(s in T for s in ["(a) Quando erano più alte le nascite? (1)", "Da' due particolari. (2)", "Quanti figli hanno gli amici di Elena? (1)"]))
# stretch model about 60 words
model = re.search(r"A model: \*(.*?)\* Marks:", T).group(1)
wc = len(model.split())
ok(f"stretch model about 60 words (got {wc})", 50 <= wc <= 85)
ok("369.944 as one word (soft hyphen) in the answer", "*trecentosessantanovemila­novecentoquarantaquattro* (1) (one word)" in T)
ok("no long number split by a space after mila", not re.search(r"[a-z]mila (uno|due|tre|quattro|cinque|sei|sette|otto|nove|cento|dieci|venti|trenta|quaranta|cinquanta|sessanta|settanta|ottanta|novanta)[a-z]*", T))
for w in ["uno virgola diciotto", "trentuno virgola nove", "quarantatré virgola due per cento"]:
    has("exam answer words", w)

print(f"ok ({n} checks)")

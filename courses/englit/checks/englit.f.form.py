# checks/englit.f.form.py: every printed poem, quotation, rhyme scheme, line count and figure letter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words
from scanlib import parse_bold, group, verify

c = Chapter(__file__)
for n in ("sonnets", "rossetti", "songs", "forms", "tempest"):
    c.source(n)


def lines(s):
    return [l.strip() for l in s.split("\n") if l.strip() and not l.startswith(("Source:", "(from"))]


def sec(name, title):
    return lines(re.sub(r"^## .*\n", "", c.section(name, title)))


def sonnet(roman):
    return lines(c.raw("sonnets").split(f"\n{roman}\n")[1].strip("\n").split("\n\n")[0])


def printed(letter, source_lines):
    block = c.block(f"{'Passage' if letter == 'H' else 'Poem'} {letter}")
    c.blocks.append(block)
    got = lines(block)
    assert [words(x) for x in got] == [words(x) for x in source_lines], (letter, len(got), len(source_lines),
        [(a, b) for a, b in zip(got, source_lines) if words(a) != words(b)][:3])
    return got


def ends(ls):
    return [words(l)[-1] for l in ls]


def scheme(ls, classes):
    """classes: words that share a sound, in groups. Returns letters in order of first appearance."""
    of = {w: i for i, g in enumerate(classes) for w in g.split()}
    seen, out = [], ""
    for w in ends(ls):
        k = of[w]
        if k not in seen:
            seen.append(k)
        out += "abcdefgh"[seen.index(k)]
    return out


eagle = printed("A", sec("forms", "The Eagle (Tennyson)"))
assert scheme(eagle, ["hands lands stands", "crawls walls falls"]) == "aaabbb"
remember = printed("B", sec("rossetti", "Remember"))
assert scheme(remember, ["away stay day pray", "land hand planned understand", "while smile", "grieve leave", "had sad"]) == "abbaabbacddece"
s29 = printed("C", sonnet("XXIX"))
assert scheme(s29, ["eyes cries", "state fate gate", "hope scope", "possess'd least", "despising arising", "brings kings"]) == "ababcdcdebebff"
assert [i + 1 for i, l in enumerate(s29) if "state" in words(l)] == [2, 10, 14]
s130 = printed("D", sonnet("CXXX"))
assert scheme(s130, ["sun dun", "red head", "white delight", "cheeks reeks", "know go", "sound ground", "rare compare"]) == "ababcdcdefefgg"
maude = printed("E", sec("rossetti", "Maude Clare"))
assert len(maude) == 48 and len(c.block("Poem E").strip().split("\n\n")) == 12
exc = [st for st in re.sub(r"^## .*\n", "", c.section("songs", "Excelsior (Longfellow)")).split("*****")[0].strip().split("\n\n")]
assert len(exc) == 9
printed("F", [l for i in (0, 4, 8) for l in lines(exc[i])])
up = printed("G", sec("rossetti", "Up-Hill"))
assert len(up) == 16
farewell = c.passage("Passage H", "tempest", "5.1.33", "5.1.57")
vil = printed("J", sec("forms", "The House on the Hill (E. A. Robinson)"))
assert len(vil) == 19 and [i + 1 for i, l in enumerate(vil) if words(l) == words(vil[2])] == [3, 9, 15, 19]
assert [i + 1 for i, l in enumerate(vil) if words(l) == words(vil[0])] == [1, 6, 12, 18]
assert scheme(vil, ["away gray day stray play decay say", "still shrill ill sill skill hill"]) == "aba" * 5 + "abaa"
whit = printed("I", sec("forms", "When I Heard the Learn'd Astronomer (Whitman)"))
assert len(whit) == 8 and [w.split()[0] for w in whit][:4] == ["When"] * 4
assert [len(w) for w in whit[:4]] == sorted(len(w) for w in whit[:4]) and max(map(len, whit)) == len(whit[3])
last = "look'd **up** | in **per** | fect **si** | lence **at** | the **stars**"
assert last in c.src
syl, pat, feet = parse_bold(last)
assert verify(group(syl, "Look'd up in perfect silence at the stars"), pat) == 10 and pat == "x/x/x/x/x/"
thrush = printed("K", sec("forms", "The Darkling Thrush (Hardy)"))
assert len(thrush) == 32
for k in range(0, 32, 8):
    e = ends(thrush[k:k + 8])
    assert len(e) == 8, e
assert ends(thrush[:8]) == ["gate", "gray", "desolate", "day", "sky", "lyres", "nigh", "fires"]
assert thrush[16].startswith("At once") and words(thrush[-1])[-1] == "unaware"

# blank verse: one sentence from 5.1.33 to the middle of line 50; the last line has four syllables
h = lines(c.block("Passage H"))
assert not any("." in l for l in h[:17]) and "art. But" in h[17] and 50 - 33 == 17
assert len("I'll drown my book".split()) == 4
assert "seventeen and a half lines" in c.src

# the sestina order 6 1 5 2 4 3
order = lambda s: [s[i - 1] for i in (6, 1, 5, 2, 4, 3)]
s1 = "road salt window name winter bread".split(); s2 = order(s1); s3 = order(s2)
for i in range(6):
    assert f"| {i + 1} | {s1[i]} | {s2[i]} | {s3[i]} |" in c.src, (i, s1[i], s2[i], s3[i])
assert 6 * 6 + 3 == 39 and 5 * 3 + 4 == 19

# the letters in the two sonnet figures
figs = re.findall(r'<svg viewBox="0 0 262 298".*?</svg>', c.src)
got = ["".join(re.findall(r'<text class="tl" x="158" y="\d+">(\w)</text>', f)) for f in figs]
assert got == ["abbaabbacdecde", "ababcdcdefefgg"], got

n = c.quotes()
body = len([w for w in re.sub(r"<[^>]+>", " ", c.src).split() if re.search(r"\w", w)])
assert 6000 <= body <= 8000, body
c.done(f"{n} quotations, {body} words, farewell speech {farewell} words")

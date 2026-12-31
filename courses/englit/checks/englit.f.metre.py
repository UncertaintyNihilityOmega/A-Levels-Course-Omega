# checks/englit.f.metre.py: quotations, the printed poem, every scansion (syllables, stresses, feet) and every count
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words
from scanlib import parse_bold, group, verify

c = Chapter(__file__)
for n in ("sonnets", "rossetti", "byron", "songs", "forms", "tempest"):
    c.source(n)
poem = c.section("forms", "Meeting at Night (Browning)").split("\n", 1)[1]
block = c.block("Poem A"); c.blocks.append(block)
assert words(block) == words(poem), "Poem A differs from forms.txt"

# every scansion printed in the chapter: (line, scansion as printed, foot lengths, words the metre may bend, elided words)
S = [
 ("When I do count the clock that tells the time", "when **I** | do **count** | the **clock** | that **tells** | the **time**", [2,2,2,2,2], (), ()),
 ("And see the brave day sunk in hideous night", "and **see** | the **brave** | **day** **sunk** | in **hid** | eous **night**", [2,2,2,2,2], (), ("hideous",)),
 ("I laughed a wooden laugh", "i **laughed** | a **wood** | en **laugh**", [2,2,2], (), ()),
 ("Remember me when I am gone away", "re**mem** | ber **me** | when **I** | am **gone** | a**way**", [2,2,2,2,2], (), ()),
 ("As through an Alpine village passed", "as **through** | an **Al** | pine **vil** | lage **passed**", [2,2,2,2], (), ()),
 ("Of cloudless climes and starry skies", "of **cloud** | less **climes** | and **star** | ry **skies**", [2,2,2,2], (), ()),
 ("The Assyrian came down like the wolf on the fold", "the As**syr** | ian came **down** | like the **wolf** | on the **fold**", [3,3,3,3], (), ("assyrian",)),
 ("And there lay the rider distorted and pale", "and **there** | lay the **ri** | der dis**tor** | ted and **pale**", [2,3,3,3], (), ()),
 ("Double double toil and trouble", "**Dou**ble, | **dou**ble, | **toil** and | **trou**ble;", [2,2,2,2], (), ()),
 ("Cannon to right of them", "**Can**non to | **right** of them,", [3,3], (), ()),
 ("Half a league half a league", "**Half** a league, | **half** a league,", [3,3], (), ()),
 ("Season of mists and mellow fruitfulness", "**Sea**son | of **mists** | and **mel** | low **fruit** | ful**ness**", [2,2,2,2,2], ("fruitfulness",), ()),
 ("Nor Mars his sword nor war's quick fire shall burn", "nor **Mars** | his **sword** | nor **war's** | **quick** **fire** | shall **burn**", [2,2,2,2,2], (), ("fire",)),
 ("Let me not to the marriage of true minds", "**Let** me | **not** to | the **mar** | riage of | **true** **minds**", [2,2,2,2,2], (), ()),
 ("Admit impediments Love is not love", "ad**mit** | im**ped** | i·ments. | **Love** is | not **love**", [2,2,2,2,2], (), ()),
 ("Farewell thou art too dear for my possessing", "fare**well**! | thou **art** | too **dear** | for **my** | pos**sess**ing", [2,2,2,2,3], (), ()),
 ("A tap at the pane the quick sharp scratch", "a **tap** | at the **pane**, | the **quick** | **sharp** **scratch**", [2,3,2,2], (), ()),
 ("Let me not to the marriage of true minds", "let **me** | not **to** | the **mar** | riage **of** | true **minds**", [2,2,2,2,2], (), ()),
 ("The shades of night were falling fast", "the **shades** | of **night** | were **fall** | ing **fast**", [2,2,2,2], (), ()),
 ("Close to the sun in lonely lands", "**Close** to | the **sun** | in **lone** | ly **lands**", [2,2,2,2], (), ()),
 ("Into the valley of Death", "**In**to the | **val**ley of | **Death**", [3,3,1], (), ()),
 ("For the Angel of Death spread his wings on the blast", "for the **An** | gel of **Death** | spread his **wings** | on the **blast**", [3,3,3,3], (), ()),
 ("Rough winds do shake the darling buds of May", "**Rough** **winds** | do **shake** | the **dar** | ling **buds** | of **May**", [2,2,2,2,2], (), ()),
 ("The lowing herd winds slowly o'er the lea", "the **low** | ing **herd** | winds **slow** | ly **o'er** | the **lea**", [2,2,2,2,2], (), ()),
 ("The door was shut I looked between", "the **door** | was **shut**. | I **looked** | be**tween**", [2,2,2,2], (), ()),
 ("True wit is nature to advantage dressed", "true **wit** | is **na** | ture to | ad**van** | tage **dressed**", [2,2,2,2,2], (), ()),
 ("And so my patent back again is swerving", "and **so** | my **pat** | ent **back** | a**gain** | is **swerv**ing", [2,2,2,2,3], (), ()),
]
syllables = {}
for line, shown, feet, allow, elide in S:
    assert shown in c.src, f"scansion not printed: {shown}"
    syl, pat, got = parse_bold(shown)
    assert got == feet, f"{line}: feet {got}"
    n = verify(group(syl, line), pat, allow=allow, elide=elide, where=line)
    syllables[line] = n
    assert any(" ".join(words(line)) in h for h in c.hay), f"not a source line: {line}"
# no other scansion slipped into the chapter unchecked
rest = c.src
for _, shown, *_ in S:
    rest = rest.replace(shown, "")
extra = [l for l in rest.splitlines() if re.search(r"\*\*[^*]+\*\*[^|]*\|[^|]*\*\*", l) and not l.startswith(("|", "**How to read the marks."))]
assert not extra, extra

# counts the chapter states
for line, n in [("When I do count the clock that tells the time", 10), ("And see the brave day sunk in hideous night", 10),
                ("Remember me when I am gone away", 10), ("Of cloudless climes and starry skies", 8),
                ("The Assyrian came down like the wolf on the fold", 12), ("For the Angel of Death spread his wings on the blast", 12),
                ("Farewell thou art too dear for my possessing", 11), ("And so my patent back again is swerving", 11),
                ("The lowing herd winds slowly o'er the lea", 10), ("I laughed a wooden laugh", 6)]:
    assert syllables[line] == n, (line, syllables[line])
assert len("house") == 5
assert len(["fire", "burn", "and", "caul", "dron", "bub", "ble"]) == 7 and "Fire, burn; and cauldron, bubble" in c.src
# Sonnet 87: 12 of the 14 lines have a feminine ending; lines 2 and 4 do not
son = c.raw("sonnets").split("\nLXXXVII\n")[1].strip("\n").split("\n\n")[0].split("\n")
assert len(son) == 14, son
fem = [i + 1 for i, l in enumerate(son) if words(l)[-1] in "possessing releasing granting deserving wanting swerving knowing mistaking growing making flatter matter".split()]
assert fem == [1, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], fem
assert words(son[1])[-1] == "estimate" and words(son[3])[-1] == "determinate"
assert "12 of the 14 lines" in c.src
# Meeting at Night rhymes a b c c b a twice
ends = [words(l)[-1] for l in poem.strip().split("\n") if l.strip() and not l.startswith("Source")]
assert ends == ["land", "low", "leap", "sleep", "prow", "sand", "beach", "appears", "scratch", "match", "fears", "each"], ends

# the lit-scan sets: syllable and mark counts, dictionary stresses, feet, and the lines are source lines
import subprocess, json
js = "global.window={};global.W={register(){}};require('./widgets/lit-scan.js');process.stdout.write(JSON.stringify(window.LitScan))"
sets = json.loads(subprocess.run(["node", "-e", js], cwd=c.root, capture_output=True, encoding="utf-8", check=True).stdout)
assert [len(sets["first"]["lines"]), len(sets["breaks"]["lines"])] == [6, 5]
for key, st in sets.items():
    if key not in ("first", "breaks"):
        continue
    for L in st["lines"]:
        syl = L["syllables"]
        k = verify(syl, L["stress"], elide=("fire", "hideous"), allow=(), where=syl)
        for alt in L.get("alt", []):
            assert len(alt) == k and set(alt) <= {"x", "/"}, (syl, alt)
        assert sum(L.get("feet", [])) in (0, k), (syl, "feet")
        assert any(" ".join(words(syl.replace("-", ""))) in h for h in c.hay), f"widget line not in a source: {syl}"

n = c.quotes()
body = len([w for w in re.sub(r"<[^>]+>", " ", c.src).split() if re.search(r"\w", w)])
assert 6000 <= body <= 8000, body
c.done(f"{len(S)} scansions, {n} quotations, {body} words")

# checks/englit.poetry.py: quotations, printed poems and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
for s in ("rossetti", "songs", "byron", "sonnets", "stories-pd", "foundation"):
    c.source(s)

pa = c.passage("Poem A", "rossetti", "Remember")
pb = c.passage("Poem B", "songs", "I Years had been from Home")
pc = c.passage("Poem C", "byron", "So, We'll Go No More a Roving")
pd = c.passage("Poem D", "foundation", first="That's my last Duchess", last="her looks went everywhere")
pe = c.passage("Poem E", "foundation", "Neutral Tones")
pf = c.passage("Poem F", "foundation", "When I was one-and-twenty")
# the four-line openings printed as plain quotations
for block, src, title in (("> Remember me when I am gone away", "rossetti", "Remember"),
                          ("> Only remember me; you understand", "rossetti", "Remember"),
                          ("> Woman much missed", "foundation", "The Voice")):
    lines = []
    for l in c.src[c.src.index(block):].splitlines():
        if not l.startswith(">"):
            break
        lines.append(l[1:])
    assert " ".join(words(" ".join(lines))) in " ".join(words(c.section(src, title))), block
n = c.quotes()

# counts the chapter states
def poem(src, title):
    return [l for l in c.section(src, title).splitlines() if l.strip() and not l.startswith("#")]
R = poem("rossetti", "Remember")
assert len(R) == 14
have = [i + 1 for i, l in enumerate(R) if "remember me" in l.lower()]
assert have == [1, 5, 7], have
assert sum(words(l).count("remember") for l in R) == 5
assert words(R[8])[0] == "yet" and "darkness" in R[10]
end = [words(l)[-1] for l in R]
rhyme = "away land hand stay day planned understand pray while grieve leave had smile sad".split()
assert end == rhyme, end                       # ABBAABBA CDDECE, so the last two lines do not rhyme
B = poem("byron", "So, We'll Go No More a Roving")
assert len(B) == 12 and [words(l)[0] for l in B[5:8]] == ["and"] * 3
assert " ".join(words(" ".join(B))).count("still as") == 2
H = poem("foundation", "When I was one-and-twenty")
assert words(H[0]) == words(H[8]) and len(H) == 16
D = poem("foundation", "My Last Duchess (Browning)")
assert "then all smiles stopped together" in " ".join(words(" ".join(D)))
prose = re.sub(r"<[^>]+>", " ", c.src)
print(f"ok (poems {pa}, {pb}, {pc}, {pd}, {pe}, {pf} words; {n} quotations; chapter about {len(prose.split())} words)")

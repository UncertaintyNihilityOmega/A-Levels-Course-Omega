# checks/englit.f.imagery.py: quotations, printed poems and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
for s in ("rossetti", "songs", "byron", "sonnets", "stories-pd", "tempest", "foundation"):
    c.source(s)

pa = c.passage("Poem A", "byron", first="She walks in Beauty, like the night", last="to gaudy day denies")
pb = c.passage("Poem B", "sonnets", first="My mistress' eyes are nothing", last="with false compare")
pc = c.passage("Poem C", "sonnets", first="That time of year thou mayst", last="leave ere long")
pd = c.passage("Poem D", "rossetti", "A Better Resurrection")
pf = c.passage("Poem F", "rossetti", "In an Artist's Studio")
pg = c.passage("Poem G", "rossetti", "Shut Out")

# Byron's army: the source has stanza numbers and a date, which the chapter leaves out
S = c.section("byron", "The Destruction of Semnacherib")
semn = [l for l in S.splitlines() if l.strip() and not re.fullmatch(r"\s*[IVX]+\.\s*", l) and "Seaham" not in l]
blk = c.block("Poem E")
got = words(re.sub(r"<b>\d+</b>", " ", blk))
assert got == words(" ".join(semn)), "Poem E differs from the source"
assert len(semn) == 24
c.blocks.append(blk); c.hay.append(" ".join(got))

# the plain verse quotation from The Tempest
i = c.src.index("> We are such stuff")
q = []
for l in c.src[i:].splitlines():
    if not l.startswith(">"):
        break
    q.append(l[1:])
T = " ".join(words(" ".join(c.lines[k] for k in ("4.1.156", "4.1.157", "4.1.158"))))
assert " ".join(words(" ".join(q))) in T, "Prospero's lines"

n = c.quotes()

# counts and line claims the chapter states
def poem(title):
    return [l for l in c.section("rossetti", title).splitlines() if l.strip() and not l.startswith("#")]
assert len(poem("A Better Resurrection")) == 24 and len(poem("In an Artist's Studio")) == 14 and len(poem("Shut Out")) == 28
A = " ".join(words(" ".join(poem("In an Artist's Studio"))))
assert A.count("not as she is") == 2
pcl = [l for l in c.block("Poem C").splitlines() if l.strip()]
assert len(pcl) == 14 and "autumn" not in " ".join(pcl).lower()
for w in ("gleaming", "purple and gold", "sheen", "stars", "withered", "chill", "pale", "rust", "silent"):
    assert w in " ".join(words(" ".join(semn))), w
prose = re.sub(r"<[^>]+>", " ", c.src)
print(f"ok (poems {pa}, {pb}, {pc}, {pd}, {len(got)}, {pf}, {pg} words; {n} quotations; chapter about {len(prose.split())} words)")

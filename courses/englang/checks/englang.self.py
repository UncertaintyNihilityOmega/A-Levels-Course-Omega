# checks/englang.self.py: text lengths, quotations, turn and paragraph references, the syllable-stream and geometry figures
import sys, re, pathlib, random
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
A = c.text("Text A:")
B = c.text("Text B:")
# the chapter says both texts are shorter than the exam's 400 to 500 words; the package asks for 250 each
c.length(A, 235, 275)
c.length(B, 235, 275)

# quotations of real writers are in double quotes; every ‘…’ must be in a text (or be the two phrases taught as words)
c.quotes([A, B], allow={"wrong street"})

def parts(title):
    body = c.block(title)
    return {int(m.group(1)): plain(m.group(2)) for m in re.finditer(r"^\*\*(\d+)\*\* (.*)$", body, flags=re.M)}

a, b = parts("Text A:"), parts("Text B:")
assert sorted(a) == list(range(1, 19)) and sorted(b) == [1, 2, 3, 4]
# turn references made by the chapter
for n, q in [(3, "He's copying, and when he gets it, we clap"), (3, "He did it again"), (4, "He did it before you clapped"),
             (5, "You start with nothing and people fill you up"), (8, "The cat isn't built for it. He is"),
             (10, "Born ready to catch whatever's flying around him"), (11, "Then it makes no difference what we say to him"),
             (13, "Either it's inside him or we put it there"), (14, "remembering something, not learning it")]:
    assert q in a[n], (n, q)
assert a[16].startswith("GRANDMOTHER") and "not one person clapped" in a[16]
assert "A skill that turns up in every human being, without lessons, is not something we learn" in b[2]
assert "She will be fine either way" in b[3] and "in the box" in b[3]
assert "wrong street" in b[4]

# the geometry: side 2 has area 4; doubling the side gives 16; side 3 gives 9; the diagonal square has area 8
assert (2**2, 4**2, 3**2) == (4, 16, 9)
pts = [(150, 20), (250, 120), (150, 220), (50, 120)]
area = abs(sum(pts[i][0]*pts[(i+1) % 4][1] - pts[(i+1) % 4][0]*pts[i][1] for i in range(4))) / 2
assert area / (200*200) * 16 == 8

# statistical learning: simulate the stream of the worked example and of the practice question
def stream(words, n=20000):
    random.seed(1)
    out, last = [], None
    for _ in range(n):
        w = random.choice([x for x in words if x != last])
        out += [w[i:i+2] for i in range(0, len(w), 2)]
        last = w
    return out

def tp(s, x, y):
    after = [s[i+1] for i in range(len(s)-1) if s[i] == x]
    return after.count(y) / len(after)

s = stream(["tupiro", "golabu", "bidaku", "padoti"])
assert tp(s, "tu", "pi") == 1 and tp(s, "pi", "ro") == 1
assert abs(tp(s, "ro", "go") - 1/3) < 0.02 and round(1/3, 2) == 0.33
s = stream(["lomi", "pane", "gota"])
assert tp(s, "lo", "mi") == 1 and abs(tp(s, "mi", "pa") - 0.5) < 0.02

# exam facts stated: marks of Question 2
assert 10 + 5 + 10 == 25 and "400 to 500 words" in c.src
c.done()

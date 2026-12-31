# checks/englit.f.reading.py: quotations, printed passages and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
c.source("stories-pd"); c.source("byron")

a = c.passage("Text A", "stories-pd", first="True! nervous", last="the whole story")
b = c.passage("Text B", "stories-pd", first="North Richmond Street", last="of his house to his sister")
t = c.passage("Text C", "stories-pd", first="Now this is the point", last="before I killed him")
n = c.quotes()

# counts the chapter states, taken from the printed passages
def body(title):
    return re.sub(r"\(from [^)]*\)", "", c.block(title))
A = body("Text A"); w = words(A)
assert A.count("—") == 5, ("dashes", A.count("—"))
assert w.count("mad") == 2 and w.count("very") == 2 and A.count("?") == 2 and A.count("!") == 2
assert " ".join(w).count("i heard") == 2
B1 = words(body("Text B").split("**2**")[0]); assert B1.count("blind") == 2
C = " ".join(words(body("Text C")))
assert C.count("you should have seen") == 2 and C.count("with what") == 3 and "madmen" in C

# the paragraph the chapter calls "about 120 words" (draft 5)
d = c.src.split("**Draft 5: effect and link.**")[1].split("Five things changed")[0]
size = len(re.findall(r"[A-Za-zÀ-ÿ'‘’]+(?:-[A-Za-z]+)*", "\n".join(l.strip().lstrip(">") for l in d.splitlines() if l.strip().startswith(">"))))
assert 105 <= size <= 135, size
prose = re.sub(r"<[^>]+>", " ", c.src)
print(f"ok (passages {a}, {b}, {t} words; {n} quotations; draft 5 {size} words; chapter about {len(prose.split())} words)")

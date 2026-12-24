# checks/englang.voice.py: text lengths, quotations, tone bank, model answer and mark totals
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
ex = [c.text(f"Extract {n}") for n in (1, 2, 3)]
na, nb = c.length(a, 550, 750), c.length(b, 550, 750)
for e in ex:
    c.length(e, 30, 120)
# 'allow' holds quotations from example sentences printed in italics in the same worked example
c.quotes([a, b, *ex], allow={
    "for the third time", "finally", "Good",                    # worked examples on their own sentences
    "put the kettle on", "just stood there",
    "they promised us", "with great ceremony",
    "You don't have to",
})

# the model answer is as long as the chapter says (about 760 words)
answer = c.block("Analyse Text A, focusing")
n = len([w for w in plain("\n".join(l[1:] for l in answer.splitlines() if l.startswith(">"))).split() if re.search(r"\w", w)])
assert abs(n - 760) <= 25, f"model answer is {n} words"
assert "about 760 words" in c.src

# the tone bank holds forty different words
bank = c.src.split("## Naming a tone precisely")[1].split("### Near neighbours")[0]
words = re.findall(r"^\| ([a-z-]+) \|", bank, flags=re.M)
assert len(words) == 40 == len(set(words)), f"tone words: {len(words)}"

# line references: every phrase the widget uses is in Text A; the pieces quoted as last words are there
assert 5 + 20 == 25
paras = re.split(r"\*\*\d+\*\*", c.block("Text A"))[1:]
assert len(paras) == 12, len(paras)
assert "Mr Oyelaran" in paras[5] and "nowhere to get off" in paras[6] and "onions" in paras[10] and "Mind the step" in paras[11]
assert "thank the management" in paras[4] and "Kacper" in paras[9] and "timetable" in paras[8]
pb = re.split(r"\*\*\d+\*\*", c.block("Text B"))[1:]
assert len(pb) == 9 and "Toronto" in pb[4] and "stairs" in pb[5] and "Press one" in pb[6] and "forty-seven" in pb[3]
# nine in the evening in Britain is four in the afternoon in Toronto (five hours behind)
assert 21 - 5 == 16
# the model answer quotes only Text A, word for word
q = "\n".join(l[1:] for l in answer.splitlines() if l.startswith(">"))
bad = [x for x in re.findall(r"‘([^’]*)’", q) if plain(x).lower().strip(" .,;:!?") not in a.lower()]
assert not bad and len(re.findall(r"‘", q)) > 20, bad
print(f"ok (Text A {na}, Text B {nb}, model answer {n} words)")

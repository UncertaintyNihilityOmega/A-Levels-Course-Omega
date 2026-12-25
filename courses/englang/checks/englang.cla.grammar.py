# checks/englang.cla.grammar.py: transcripts, quotations, every MLU and utterance count in the chapter
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
texts = [c.text("Text %s:" % x) for x in "ABCD"]
src = c.src

def rows(title):
    out = []
    for l in c.block(title).splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|(.*)\|\s*$", l)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3).strip()))
    assert [r[0] for r in out] == list(range(1, len(out) + 1)), title
    return out

A, B, C = (rows("Text %s:" % x) for x in "ABC")
assert [len(A), len(B), len(C)] == [20, 24, 24]
assert all(10 <= len(t) <= 25 for t in (A, B, C))

# transcript rules: no punctuation or capitals; overlaps in pairs on two different neighbouring speakers
for name, r in (("A", A), ("B", B), ("C", C)):
    for num, who, w in r:
        bare = re.sub(r"<\/?u>|&lt;.*?&gt;|\[\*.*?\*\]|\(\.\)|\(\d\)|↗|↘|°|//|\*", " ", w)
        assert not re.search(r"[’'\"“”.,;:!?]", bare), (name, num, bare)
        for tok in bare.split():
            assert tok.islower() or (tok.isupper() and len(tok) > 1), (name, num, tok)
        assert who.islower(), (name, num, who)
        assert w.count("//") in (0, 2), (name, num)

c.quotes(texts, allow=set())

# ---- morpheme counting by the chapter's rules ----
SPLIT = {"shoes": "shoe s", "crying": "cry ing", "daddys": "daddy s", "jumped": "jump ed", "boots": "boot s",
         "hes": "he s", "going": "go ing", "falled": "fall ed", "dont": "do nt", "cats": "cat s",
         "sleeping": "sleep ing", "wants": "want s", "running": "run ing", "goed": "go ed", "its": "it s"}
FILLERS = {"um", "er"}

def morphemes(utt, restarts=()):
    words = [w for w in re.sub(r"\(\.\)|\[\*.*?\*\]|↗|↘", " ", utt).split() if w not in FILLERS]
    for i in sorted(restarts, reverse=True):
        del words[i]
    out = []
    for w in words:
        out += SPLIT.get(w, w).split()
    return len(out)

# Noor, Text A: line -> utterances (line 20 is two)
noor = {2: ["ball"], 4: ["ball up"], 6: ["moon ball"], 8: ["more moon"], 10: ["duck"], 12: ["duck go"],
        14: ["bye duck"], 16: ["my shoe"], 18: ["no shoe (.) daddy"], 20: ["under bed", "me get"]}
for line, utts in noor.items():
    num, who, w = A[line - 1]
    assert who == "noor"
    clean = re.sub(r"\[\*.*?\*\]|↗|↘", " ", w)
    assert " ".join(utts).replace("(.)", "").split() == clean.replace("(.)", "").split(), (line, w)
assert sorted(noor) == [n for n, who, w in A if who == "noor"]
counts = [morphemes(u) for u in sum([noor[k] for k in sorted(noor)], [])]
assert (sum(counts), len(counts)) == (21, 11)
assert f"{sum(counts)/len(counts):.2f}" == "1.91"
assert "There are 21 morphemes in 11 utterances. MLU = 21 ÷ 11 = 1.91" in src
# the table in the worked example
table = re.findall(r"^\| (\d+) \| ([^|]+?) \| ([^|]+?) \| (\d+) \|\s*$", c.block("Counting the MLU of Noor in Text A"), re.M)
assert [int(t[3]) for t in table] == counts
for _, utt, split, n in table:
    assert len(split.split(", ")) == int(n), (utt, split)

# Jonah, Text D
D = rows("Text D:")
assert len(D) == 20
D = [(n, age, w) for n, age, w in D]
restart = {9: (1,)}          # "me me do": the second "me" is a restart
cnt = [morphemes(w, restart.get(n, ())) for n, age, w in D]
early, late = cnt[:10], cnt[10:]
assert [a for n, a, w in D] == ["2;2"] * 10 + ["3;5"] * 10
assert ", ".join(map(str, late)) == "5, 4, 4, 5, 4, 4, 4, 4, 5, 5", late
assert early == [2, 2, 2, 3, 3, 2, 3, 1, 2, 1], early
assert (sum(early), sum(late)) == (21, 44)
assert f"{sum(early)/10:.2f}" == "2.10" and f"{sum(late)/10:.2f}" == "4.40"
assert "The total is 21 morphemes in 10 utterances, so the MLU is 2.10." in src
assert "The total is 44 morphemes in 10 utterances, so the MLU is 4.40." in src

# the pencil-and-paper alternative and the quiz item
assert [morphemes("mummy running"), morphemes("two cats"), morphemes("um I I goed", restarts=(1,)),
        morphemes("its not mine")] == [3, 3, 3, 4]
assert "(They have 3, 3, 3 and 4 morphemes.)" in src
assert morphemes("um shes running running".replace("shes", "she s"), restarts=(3,)) == 4   # she s run ing
assert "+ 4\n" in src

# Brown's table: 14 morphemes, numbered 1-14
brown = [l for l in src.split("### Brown's fourteen")[1].split("Three points")[0].splitlines() if re.match(r"\| \d+ \|", l)]
assert [int(l.split("|")[1]) for l in brown] == list(range(1, 15))
c.done()

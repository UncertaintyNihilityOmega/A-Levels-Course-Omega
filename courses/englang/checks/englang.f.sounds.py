# checks/englang.f.sounds.py: every transcription uses only the printed symbols; texts, quotations and counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)

# the printed table (FACTS.md "Printed tables")
CONS = "f v θ ð s z ʃ ʒ h p t k b d g tʃ dʒ m n ŋ l j w r ʔ".split()
VOWELS = "iː ɪ e æ ʌ ɑː ɒ ɔː ə ɜː ʊ uː".split()
DIPH = "eɪ aɪ ɔɪ aʊ əʊ ɪə eə ʊə".split()
assert len(CONS) == 25 and len(VOWELS) == 12 and len(DIPH) == 8, "table counts"
TOKENS = sorted(CONS + VOWELS + DIPH, key=len, reverse=True)


def ok(s):
    s = s.replace(" ", "")
    while s:
        for t in TOKENS:
            if s.startswith(t):
                s = s[len(t):]
                break
        else:
            return False
    return True


# wrong forms shown on purpose (Spot the error, warnings, the letters that are not symbols)
WRONG = {"jʌjes", "thɪng", "fix", "yes", "c", "x", "q", "y", "ː"}  # ː: the length mark itself
# these are letter symbols a warning mentions, not transcriptions
src = c.src
src = re.sub(r"<svg.*?</svg>", " ", src, flags=re.S)
src = re.sub(r"https?://\S+", " ", src)
src = re.sub(r"<[^>\n]*>", " ", src)
src = src.replace("//", " ")
found = re.findall(r"(?<![\w/])/([^/\n|]{1,40}?)/(?![\w/])", src)
assert len(found) > 150, f"only {len(found)} transcriptions found"
bad = sorted({f for f in found if not ok(f) and f not in WRONG})
assert not bad, "symbols outside the printed table: " + " | ".join(bad)

a = c.text("Text A")
b = c.text("Text B")
ex = [c.text(f"Extract {n}") for n in (1, 2, 3)]
na = c.length(a, 60, 90)
c.quotes([a, b, *ex])

# the figure names every place
fig = c.src.split("8 glottal (vocal folds)")[0]
for place in ["bilabial", "labiodental", "dental", "alveolar", "post-alveolar", "palatal", "velar"]:
    assert place in fig, place
# practice counts from the package: 10 to read, 8 to write, 4 minimal pairs, 3 sound-effect paragraphs
for title, n in [("Read the transcriptions", 10), ("Write the transcriptions", 8), ("Minimal pairs", 4), ("Sound-effect paragraphs", 3)]:
    got = len(re.findall(r"^Q:", c.block(title), flags=re.M))
    assert got == n, f"{title}: {got}"
# the sound counts in the knight/thick/taxi example
for word, parts in [("naɪt", "n aɪ t"), ("θɪk", "θ ɪ k"), ("tæksɪ", "t æ k s ɪ")]:
    assert "".join(parts.split()) == word and ok(word) and f"/{word}/" in c.src, word
print(f"ok ({len(found)} transcriptions, Text A {na} words)")

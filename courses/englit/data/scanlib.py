# data/scanlib.py: helpers for the metre chapter, the form chapter and the lit-scan widget checks.
# A scanned line is written as syllables ("re-mem-ber me when I am gone a-way": spaces between words, hyphens between
# syllables) plus a pattern of x (light) and / (stressed), one mark per syllable.
# verify() compares each word of two or more syllables with the CMU Pronouncing Dictionary extract in
# data/stress-cmudict.txt: its main-stress syllable must be marked / and its unstressed syllables x, except where the
# line's "allow" list names the word (metre lifts a weak syllable, or a main stress is demoted), and every syllable
# count must match unless the word is in "elide" (said with fewer syllables) or "stretch".
import re, pathlib

DICT = pathlib.Path(__file__).resolve().parent / "stress-cmudict.txt"


def cmu():
    out = {}
    for row in DICT.read_text(encoding="utf-8").splitlines():
        if row and not row.startswith("#"):
            w, *pats = row.split("\t")
            out[w] = pats
    return out


def key(w):
    return re.sub(r"[^a-z']", "", w.lower().replace("’", "'")).strip("'")


def verify(syl, pattern, allow=(), elide=(), where=""):
    """syl: 're-mem-ber me …'; pattern: 'x/x/…'. Returns the number of syllables."""
    words = syl.split()
    n = sum(len(w.split("-")) for w in words)
    assert n == len(pattern), f"{where}: {n} syllables but {len(pattern)} marks: {syl}"
    assert set(pattern) <= {"x", "/"}, f"{where}: bad pattern {pattern}"
    d, i = cmu(), 0
    for w in words:
        parts = w.split("-")
        k, got = key("".join(parts)), pattern[i:i + len(parts)]
        i += len(parts)
        if len(parts) == 1 and k not in d:
            continue
        assert k in d, f"{where}: no dictionary entry for {k!r}"
        pats = d[k]
        same = [p for p in pats if len(p) == len(parts)]
        if not same:
            assert k in elide, f"{where}: {k!r} split into {len(parts)}, dictionary has {pats}"
            continue
        if len(parts) == 1 or k in allow:
            continue
        ok = any(all(not (s == "1" and m != "/") and not (s == "0" and m != "x") for s, m in zip(p, got)) for p in same)
        assert ok, f"{where}: {k!r} marked {got}, dictionary {same}"
    return n


def parse_bold(line):
    """'re**mem** | ber **me**' -> (['re','mem','ber','me'], 'x/x/', [2, 2]). Bold = stressed, '|' = foot, '·' = syllable."""
    syl, pat, feet = [], "", []
    for foot in line.split("|"):
        before = len(syl)
        for k, piece in enumerate(foot.split("**")):
            for s in re.split(r"[\s·]+", piece):
                s = key(s)
                if s:
                    syl.append(s)
                    pat += "/" if k % 2 else "x"
        feet.append(len(syl) - before)
    return syl, pat, feet


def same_text(syl_parts, text):
    a = "".join(syl_parts)
    b = "".join(key(w) for w in re.split(r"[\s\-]+", text))
    assert a.replace("'", "") == b.replace("'", ""), f"scansion {a!r} is not the line {b!r}"


def group(syls, text):
    """Join a flat list of syllables into words of `text`: ['re','mem','ber','me'] -> 're-mem-ber me'."""
    words = [key(w) for w in re.split(r"[\s\-]+", text) if key(w)]
    out, i = [], 0
    for w in words:
        got = []
        while i < len(syls) and len("".join(got).replace("'", "")) < len(w.replace("'", "")):
            got.append(syls[i])
            i += 1
        assert "".join(got).replace("'", "") == w.replace("'", ""), f"word {w!r}: syllables {got} in {text!r}"
        out.append("-".join(got))
    assert i == len(syls), f"syllables left over in {text!r}: {syls[i:]}"
    return " ".join(out)

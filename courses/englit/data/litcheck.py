# data/litcheck.py: shared helpers for checks/<id>.py in the Literature course (adapted from englang's langcheck.py).
# A check script proves that every quotation is word for word in its source, that act.scene.line references are right,
# that printed passages are complete, and that the word counts the chapter states are true.
#
#   import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
#   from litcheck import Chapter
#   c = Chapter(__file__)
#   t = c.source("tempest")                  # data/texts/tempest.txt (plays and chaucer-wife know their line numbers)
#   c.section("rossetti", "Remember")        # one poem or story from a file with "## Title" headings
#   c.text("Text A")                         # an original text printed in the chapter (:::text whose title starts "Text A")
#   c.passage("Passage A", "tempest", "1.2.331", "1.2.365")   # the :::text block has exactly the words of those lines
#   c.passage("Poem A", "rossetti", title="Remember")          # … or of one poem / c.passage(…, first="It was", last="end.") for prose
#   c.quotes(allow={"…"})                    # every ‘…’ is in a source or text; (1.2.345) after a play quotation is checked too
#   c.short({"No more words": "Vintage, p. 12"}, limit=15)     # quotations from copyright texts: listed, short, with place
#   n = c.answer("Model essay", 800, 1000)   # words in the "> " lines of the block with that title
#   c.done()
#
# Conventions this relies on: quotations in curly single quotes ‘ ’ with straight apostrophes ('); line breaks in verse shown as " / ";
# an omission is … ; a word you add or change is in [square brackets]; the place follows in round brackets: (1.2.345) or (1.2.345–8).
# Punctuation and capitals are ignored when comparing (editions differ in them); the words are not.
import re, pathlib

SMART = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "—": " ", "–": " ", "æ": "ae", "Æ": "AE"})


def words(s):
    s = re.sub(r"<[^>\n]{1,40}>", " ", s).replace("--", " ").replace("_", "").translate(SMART).lower()
    s = re.sub(r"\s+'(s|t|rt|ll|ld|re|ve)\b", r"'\1", s)              # the Globe text prints "in 't", "That 's"
    s = re.sub(r"[^a-zà-ÿ0-9' ]", " ", s.replace("\n", " "))
    return [w for w in (x.strip("'") for x in s.split()) if w]


def norm(s):
    return " ".join(words(s))


def plain(s):
    """Words of a Markdown block without line numbers, speakers in bold, tables and marks."""
    s = re.sub(r"<[^>\n]{1,40}>", " ", s)
    s = re.sub(r"^\s*\*\*\d+\*\*\s*", "", s, flags=re.M)
    return re.sub(r"\s+", " ", s.replace("|", " ").replace("*", "").replace("#", "")).strip()


class Chapter:
    def __init__(self, check_file):
        p = pathlib.Path(check_file).resolve()
        self.root, self.id = p.parents[1], p.stem
        self.src = (self.root / "chapters" / (self.id + ".md")).read_text(encoding="utf-8")
        self.hay, self.lines, self.blocks, self.shorts = [], {}, [], {}

    # sources -----------------------------------------------------------------
    def raw(self, name):
        return (self.root / "data/texts" / (name + ".txt")).read_text(encoding="utf-8")

    def source(self, name):
        s = self.raw(name)
        rows = [r.split("\t") for r in s.splitlines() if r.count("\t") == 2]
        if rows:
            for r in rows:
                if not r[0].endswith("sd"):
                    self.lines[r[0]] = (self.lines.get(r[0], "") + " " + r[2]).strip()   # two speeches can share a verse line
            self.hay.append(norm(" ".join(r[2] for r in rows if not r[0].endswith("sd"))))
            self.hay.append(norm(" ".join(r[2] for r in rows)))                # with stage directions
        else:
            self.hay.append(norm(s))
        return s

    def section(self, name, title):
        m = re.search(r"^## " + re.escape(title) + r".*?\n(.*?)(?=^## |\Z)", self.raw(name), flags=re.M | re.S)
        assert m, f"no section {title!r} in {name}.txt"
        self.hay.append(norm(m[1]))
        return m[1]

    # blocks of the chapter ----------------------------------------------------
    def block(self, title):
        m = re.search(r"^:::\w+ " + re.escape(title) + r".*?\n(.*?)^:::\s*$", self.src, flags=re.M | re.S)
        assert m, f"no block titled {title!r}"
        return m[1]

    def text(self, title):
        b = self.block(title); self.blocks.append(b); self.hay.append(norm(plain(b)))
        return plain(b)

    def passage(self, title, name, a=None, b=None, first=None, last=None):
        """The block's words = the source's words. Speakers go in bold (**PROSPERO**), stage directions in *[…]*, line numbers in <b>…</b> or (n)."""
        blk = self.block(title); self.blocks.append(blk)
        t = re.sub(r"\*\*[^*\n]+\*\*", " ", blk); t = re.sub(r"\*?\[[^\]\n]*\]\*?", " ", t)
        t = re.sub(r"\(from [^)]*\)|\(\d+\)|<b>.*?</b>", " ", t); got = words(plain(t))
        s = self.raw(name)
        if a and "\t" in s:
            rows = [r.split("\t") for r in s.splitlines() if r.count("\t") == 2 and not r.split("\t")[0].endswith("sd")]
            keys = [r[0] for r in rows]; end = len(keys) - 1 - keys[::-1].index(b.rstrip("+")) if b.endswith("+") else keys.index(b)   # "1.2.344+" = both halves of a shared line
            want = words(" ".join(r[2] for r in rows[keys.index(a):end + 1]))
            at = {}
            for r in rows:
                at[r[0]] = at.get(r[0], "") + " " + norm(r[2])
            for line in blk.splitlines():                                    # printed line numbers are right
                m = re.search(r"<b>(\d+)</b>", line)
                if m:
                    w = norm(re.sub(r"\*\*[^*]+\*\*|<b>.*?</b>|\*?\[[^\]]*\]\*?", " ", line)); k = f"{a.rsplit('.', 1)[0]}.{m[1]}"
                    assert w and w in at.get(k, ""), f"{title}: line {m[1]} should read: {at.get(k)}"
        elif a:
            want = words(self.section(name, a))
        else:
            n = norm(s); i = n.index(norm(first)); j = n.index(norm(last), i) + len(norm(last)); want = n[i:j].split()
        for k, (x, y) in enumerate(zip(got + ["<end>"], want + ["<end>"])):
            assert x == y, f"{title}: word {k + 1} is {x!r}, source has {y!r} (… {' '.join(want[max(0, k - 6):k])})"
        self.hay.append(" ".join(got))
        return len(got)

    # quotations ----------------------------------------------------------------
    def short(self, quotes, limit=15):
        """Quotations from copyright works: {words: where opened}. Each at most `limit` words; no more than 12 in a chapter."""
        for q in quotes:
            assert len(words(q)) <= limit, f"too long for a copyright text: {q}"
        assert len(quotes) <= 12, "more than 12 quotations from copyright texts"
        self.shorts = {norm(q) for q in quotes}

    def quotes(self, allow=()):
        rest = self.src
        for b in self.blocks:
            rest = rest.replace(b, "")
        ok = {norm(a) for a in allow} | set(self.shorts); bad = []; n = 0
        for m in re.finditer(r"‘([^’]*)’(?:\s*\((\d\.\d\.\d+)(?:–\d+)?\))?", rest):
            q = plain(m[1]); n += 1
            if norm(q) in ok:
                continue
            parts = [norm(x) for x in re.split(r"…|\[[^\]]*\]", q)]
            for part in filter(None, parts):
                if not any(re.search(r"(?<![a-z'])" + re.escape(part) + r"(?![a-z])", h) for h in self.hay):
                    bad.append(q); break
            else:
                if m[2] and self.lines:
                    x = m[2]; w = (parts[0] or parts[-1]).split()[:3]; s, l = x.rsplit(".", 1)
                    near = norm(self.lines.get(x, "") + " " + self.lines.get(f"{s}.{int(l) + 1}", ""))
                    here = norm(self.lines.get(x, ""))
                    if not (" ".join(w) in near and w[0] in here.split()):
                        bad.append(f"{q} is not at {x} ({here})")
        assert not bad, "quotations to fix:\n  " + "\n  ".join(bad)
        return n

    def answer(self, title, lo, hi):
        body = "\n".join(l[1:] for l in self.block(title).splitlines() if l.startswith(">"))
        n = len([w for w in plain(body).split() if re.search(r"\w", w)])
        assert lo <= n <= hi, f"{title}: {n} words, wanted {lo} to {hi}"
        return n

    def length(self, text, lo, hi):
        n = len([w for w in text.split() if re.search(r"\w", w)])
        assert lo <= n <= hi, f"{n} words, wanted {lo} to {hi}: {text[:50]}…"
        return n

    def done(self, note=""):
        print("ok" + (f" ({note})" if note else ""))

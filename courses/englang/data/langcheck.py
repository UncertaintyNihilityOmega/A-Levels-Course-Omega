# data/langcheck.py: shared helpers for checks/<id>.py in the English Language course.
# Every check script proves two things: text lengths are what the chapter says, and every quotation is really in its text.
#
#   import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
#   from langcheck import Chapter
#   c = Chapter(__file__)
#   a = c.text("Text A")                 # body of the block whose title starts with "Text A"
#   c.length(a, 550, 750)                # fails outside the range; returns the count
#   c.quotes([a], allow={"example"})     # every ‘…’ outside the texts must occur in one of them, or be in allow
#   c.table_rows("Collocates", 6)        # optional: rows in a Markdown table inside a block
#   c.done()
#
# Conventions this relies on: quotations from a text are in curly single quotes ‘ ’; apostrophes are straight (');
# speech inside a text is in curly double quotes “ ”; an omission is written …
import re, pathlib


def plain(s):
    """Text without markup, line breaks, paragraph numbers, table pipes or footnote marks."""
    s = re.sub(r"<[^>\n]{1,40}>", "", s)
    s = s.replace("&lt;", "<").replace("&gt;", ">")
    s = re.sub(r"^\*\*\d+\*\*\s*", "", s, flags=re.M)      # **3** paragraph numbers
    s = re.sub(r"^\|?[\s:|-]+\|\s*$", "", s, flags=re.M)     # table rule rows
    s = s.replace("|", " ").replace("*", "").replace("#", "")
    return re.sub(r"\s+", " ", s).strip()


class Chapter:
    def __init__(self, check_file):
        p = pathlib.Path(check_file).resolve()
        self.id = p.stem
        self.src = (p.parents[1] / "chapters" / (self.id + ".md")).read_text(encoding="utf-8")
        self.blocks = []

    def block(self, title):
        m = re.search(r"^:::\w+ " + re.escape(title) + r".*?\n(.*?)^:::\s*$", self.src, flags=re.M | re.S)
        assert m, f"no block titled {title!r}"
        return m.group(1)

    def text(self, title):
        body = self.block(title)
        self.blocks.append(body)
        return plain(body)

    def length(self, text, lo, hi):
        n = len([w for w in text.split() if re.search(r"\w", w)])
        assert lo <= n <= hi, f"{n} words, wanted {lo} to {hi}: {text[:50]}…"
        return n

    def answer(self, title, lo, hi):
        """Length of the quoted answer (lines starting '> ') in a block, e.g. a 150–200 word response."""
        body = "\n".join(l[1:] for l in self.block(title).splitlines() if l.startswith(">"))
        return self.length(plain(body), lo, hi)

    def quotes(self, texts, allow=()):
        rest = self.src
        for b in self.blocks:
            rest = rest.replace(b, "")
        hay = " ".join(t.lower() for t in texts)
        bad = []
        for q in re.findall(r"‘([^’]*)’", rest):
            if q in allow:
                continue
            for part in re.split(r"\s*…\s*", plain(q).lower()):
                part = part.strip(" .,;:!?")
                if part and part not in hay:
                    bad.append(q)
                    break
        assert not bad, "quotations not found in the texts: " + " | ".join(bad)

    def table_rows(self, title, n):
        rows = [l for l in self.block(title).splitlines() if l.startswith("|")]
        assert len(rows) - 2 == n, f"{title}: {len(rows) - 2} rows, wanted {n}"

    def done(self):
        print("ok")

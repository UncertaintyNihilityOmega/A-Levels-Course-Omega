# data/eng_mockcheck.py: shared checks for the H404 mock chapters: part marks add up to each question and to the paper.
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def chapter(cid):
    return (ROOT / "chapters" / f"{cid}.md").read_text(encoding="utf-8")

def tokens(s):
    """Marks of a scheme: [M1] [A1] [B1] tokens, plus a whole question marked in levels.
    The kit adds up tokens too, so a levels part beside point-marked parts needs a token ("up to 6 marks. [B6]");
    a question that is one levels answer needs none ("Marked in levels: up to 14 marks", with a colon)."""
    points = sum(int(m) for m in re.findall(r"\[(?:D?M|D?A|B)(\d+)(?: FT)?\]", s))
    return points + sum(int(m) for m in re.findall(r"Marked in levels: up to (\d+) marks", s))

def questions(text):
    """(question, answer) pairs of the bare :::try blocks."""
    out = []
    for block in re.findall(r"^:::try[ \t]*\n(Q: .*?)(?=^:::try[ \t]*$|^## After)", text, re.S | re.M):
        q, a = block.split("\nA: ", 1)
        out.append((q, a))
    return out

def check_marks(text, question_totals, total):
    qs = questions(text)
    assert len(qs) == len(question_totals), f"{len(qs)} questions"
    got = []
    for i, ((q, a), want) in enumerate(zip(qs, question_totals), 1):
        head = int(re.match(r"Q: \[(\d+) marks\] \(#[a-z0-9.]+\)", q).group(1))
        assert head == want, f"Q{i} header {head}"
        parts = [int(x) for x in re.findall(r"\[(\d+)\]$", q, re.M)] or [head]
        assert sum(parts) == head, f"Q{i} parts {parts} do not add to {head}"
        segs = [tokens(s) for s in re.split(r"^(?=\*\*\()", a, flags=re.M)]
        segs = [s for s in segs if s] if len(parts) == 1 else [s for s in segs if s]
        if len(parts) == 1:
            assert sum(segs) == head, f"Q{i} scheme {segs}"
        else:
            assert segs == parts, f"Q{i} scheme by part {segs}, question {parts}"
        got.append(head)
    assert sum(got) == total, f"total {sum(got)}"
    return qs

def has(text, *strings):
    for s in strings:
        assert s in text, f"missing: {s!r}"

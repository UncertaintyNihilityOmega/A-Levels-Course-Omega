# checks/englang.world.future.py: text lengths, every quotation, the Latin figure and the dates
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
a = c.text("Text A:")
b = c.text("Text B:")
c.length(a, 150, 240)
c.length(b, 150, 240)

# quotations from published speakers, seen at source (see packages/P17.md)
c.quotes([a, b], allow={"a key competitive advantage", "English corrupted by Singaporeans"})

# figure: every label box inside the viewBox and clear of the other labels
fig = re.search(r'<svg viewBox="0 0 (\d+) (\d+)".*?</svg>', c.src, flags=re.S)
W, H = int(fig.group(1)), int(fig.group(2))
boxes = []
for x, y, t in re.findall(r'<text class="tl" x="(\d+)" y="(\d+)">([^<]+)</text>', fig.group(0)):
    x, y = int(x), int(y)
    boxes.append((x, y - 11, x + 7 * len(t), y + 3, t))
for b0 in boxes:
    assert b0[0] >= 0 and b0[2] <= W and b0[1] >= 0 and b0[3] <= H, b0
for i, p in enumerate(boxes):
    for q in boxes[i + 1:]:
        assert p[2] <= q[0] or q[2] <= p[0] or p[3] <= q[1] or q[3] <= p[1], (p, q)
assert len(boxes) == 13, len(boxes)
assert "**29** words" in c.src and "**110** languages" in c.src
c.done()

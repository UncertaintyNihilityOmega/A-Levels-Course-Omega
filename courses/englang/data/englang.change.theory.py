# data/englang.change.theory.py: draws the tree, wave and gravity figures of englang.change.theory and checks their labels.
# Run: py data/englang.change.theory.py   (prints the <figure> blocks to paste into the chapter)
# The S-curve is a :::plot in the chapter. The towns in the gravity figure are invented.
import math, sys
sys.stdout.reconfigure(encoding="utf-8")


class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.parts, self.boxes, self.segs, self.circs = w, h, [], [], [], []

    def text(self, x, y, s, anchor="middle", cls="tl"):
        wd = 7.0 * len(s)
        x0 = x if anchor == "start" else x - wd if anchor == "end" else x - wd / 2
        self.boxes.append((s, x0, y - 10, x0 + wd, y + 3))
        self.parts.append(f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>')

    def line(self, x1, y1, x2, y2, cls="ln", head=False):
        self.segs.append((x1, y1, x2, y2))
        end = ' marker-end="url(#ah)"' if head else ""
        self.parts.append(f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{end}/>')

    def circle(self, x, y, r, cls, ring=False):
        if ring:
            self.circs.append((x, y, r))
        self.parts.append(f'<circle class="{cls}" cx="{x}" cy="{y}" r="{r}"' + (' fill="none"' if ring else "") + "/>")

    def check(self):
        for i, (s, x0, y0, x1, y1) in enumerate(self.boxes):
            assert x0 >= 0 and x1 <= self.w and y0 >= 0 and y1 <= self.h, f"label outside: {s}"
            for s2, a0, b0, a1, b1 in self.boxes[i + 1:]:
                assert x1 + 3 < a0 or a1 + 3 < x0 or y1 + 1 < b0 or b1 + 1 < y0, f"labels overlap: {s} / {s2}"
            for ax, ay, bx, by in self.segs:
                for k in range(101):
                    px, py = ax + (bx - ax) * k / 100, ay + (by - ay) * k / 100
                    assert not (x0 - 3 < px < x1 + 3 and y0 - 3 < py < y1 + 3), f"line crosses label {s} at {px:.0f},{py:.0f}"
            for cx, cy, r in self.circs:
                near = math.hypot(max(x0 - cx, 0, cx - x1), max(y0 - cy, 0, cy - y1))
                far = max(math.hypot(px - cx, py - cy) for px in (x0, x1) for py in (y0, y1))
                assert near > r + 2 or far < r - 2, f"ring crosses label {s} (r={r} at {cx},{cy}: {near:.0f}..{far:.0f})"

    def out(self, aria, caption):
        self.check()
        print(f'<figure class="fig small"><svg viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{aria}">'
              f'{"".join(self.parts)}</svg><figcaption>{caption}</figcaption></figure>\n')


# tree
t = Fig(344, 222)
t.text(172, 22, "Germanic")
for x, name in ((82, "West"), (224, "North"), (306, "East")):
    t.line(172, 31, x, 90)
    t.text(x, 108, name)
for x, name in ((28, "Dutch"), (88, "English"), (148, "German")):
    t.line(82, 117, x, 188)
    t.text(x, 208, name)
for x, parent, name in ((224, 224, "Swedish"), (306, 306, "Gothic")):
    t.line(parent, 117, x, 188)
    t.text(x, 208, name)
t.out("A family tree. Germanic at the top splits into West, North and East. West splits into Dutch, English and German; "
      "North leads to Swedish; East leads to Gothic.",
      "Tree model: each language comes from one parent and, once split, goes its own way. Only some branches and "
      "languages are shown. Gothic has no living speakers.")

# wave
w = Fig(344, 232)
for cx, cy, cls in ((118, 116, "c1 sw2"), (226, 116, "c2 sw2 dash")):
    for r in (36, 68, 100):
        w.circle(cx, cy, r, cls, ring=True)
w.text(118, 121, "A")
w.text(226, 121, "B")
for x, y, name in ((68, 116, "P"), (172, 109, "Q"), (275, 116, "R")):
    w.circle(x, y + 11, 4, "fi")
    w.text(x, y, name)
w.out("Two sets of three rings, like ripples from two stones. One set spreads from place A, the other, dashed, from place B. "
      "The outer rings cross. Village P is inside only the rings of A, village R only inside those of B, village Q inside both.",
      "Wave model: change A and change B each spread outwards from where they start, weaker with distance. "
      "Village P gets only A, village R only B, and village Q, between them, gets both.")

# gravity
g = Fig(344, 248)
g.circle(66, 70, 36, "fm s-acc sw2")
g.circle(280, 70, 23, "fm s-acc sw2")
g.circle(66, 188, 8, "fm s-acc sw2")
g.text(66, 20, "Port Alder")
g.text(66, 75, "900,000")
g.text(280, 20, "Kestrel Bay")
g.text(280, 110, "300,000")
g.text(84, 193, "Mill Ford 3,000", "start")
g.line(112, 70, 248, 70, "c1 sw3", head=True)
g.text(180, 58, "1st: 120 km")
g.line(66, 114, 66, 170, "c1 sw2 dash", head=True)
g.text(78, 146, "2nd: 30 km", "start")
g.text(172, 232, "circle size shows population")
g.out("Three invented towns. A thick arrow marked 1st goes from Port Alder, 900,000 people, to Kestrel Bay, 300,000 people, "
      "120 kilometres away. A dashed arrow marked 2nd goes from Port Alder to the village of Mill Ford, 3,000 people, only 30 kilometres away.",
      "Gravity model (invented towns): a change jumps from a big city to the next big city before it reaches the village next door.")

pull = lambda p1, p2, d: p1 * p2 / d ** 2
ab, am = pull(900_000, 300_000, 120), pull(900_000, 3_000, 30)
print(f"pull Alder-Kestrel {ab:,.0f}; Alder-Mill Ford {am:,.0f}; ratio {ab / am}")

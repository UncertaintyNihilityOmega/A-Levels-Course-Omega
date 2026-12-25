# data/englang.change.grammar.py: draws the Great Vowel Shift chart of englang.change.grammar and checks its labels.
# Run: py data/englang.change.grammar.py   (prints the <figure> block to paste into the chapter)
# Vowel values: the table in the English Wikipedia article "Great Vowel Shift" (read 25 Dec 2026), with British /əʊ/ for boat.
import math, sys
sys.stdout.reconfigure(encoding="utf-8")

W, H = 344, 318
R = 17
FX, BX = 42, 302
YS = [56, 128, 200, 272]
FRONT = [("iː", "bite", "aɪ"), ("eː", "meet", "iː"), ("ɛː", "meat", "iː"), ("aː", "mate", "eɪ")]
BACK = [("uː", "out", "aʊ"), ("oː", "boot", "uː"), ("ɔː", "boat", "əʊ")]

parts, boxes = [], []


def text(x, y, s, anchor="start", cls="tl"):
    w = 7.0 * len(s)
    x0 = x if anchor == "start" else x - w if anchor == "end" else x - w / 2
    boxes.append((s, x0, y - 10, x0 + w, y + 3))
    parts.append(f'<text class="{cls}" x="{x}" y="{y}"' + (f' text-anchor="{anchor}"' if anchor != "start" else "") + f">{s}</text>")


text(12, 20, "front of mouth")
text(W - 12, 20, "back of mouth", "end")
text(W - 12, 270, "top: tongue high", "end")
text(W - 12, 288, "bottom: tongue low", "end")
segments = []


def arrow(x1, y1, x2, y2):
    segments.append((x1, y1, x2, y2))
    parts.append(f'<line class="c1 sw2" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#ah)"/>')


for x, col in ((FX, FRONT), (BX, BACK)):
    for i, (old, word, new) in enumerate(col):
        y = YS[i]
        parts.append(f'<circle class="fm s-acc sw2" cx="{x}" cy="{y}" r="{R}"/>')
        parts.append(f'<text class="tl" x="{x}" y="{y + 5}" text-anchor="middle">{old}</text>')
        label = f"{word} → /{new}/"
        if x == FX:
            text(x + R + 7, y + (14 if i == 0 else 4), label)
        else:
            text(x - R - 7, y + (14 if i == 0 else 4), label, "end")
        if i:
            arrow(x, y - R - 3, x, YS[i - 1] + R + 4)
# the two top vowels leave the ladder and break into diphthongs
for x, sign in ((FX, 1), (BX, -1)):
    sx, sy = x + sign * 16, 56 - 13
    ex, ey = W / 2 - sign * 12, 104
    path = f"M {sx} {sy} C {sx + sign * 60} {sy - 16}, {ex} {ey - 68}, {ex} {ey}"
    parts.append(f'<path class="c2 sw2 dash" fill="none" d="{path}" marker-end="url(#ah)"/>')
    p = [(sx, sy), (sx + sign * 60, sy - 16), (ex, ey - 68), (ex, ey)]
    pts = []
    for k in range(21):
        t = k / 20
        c = [(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3]
        pts.append((sum(a * q[0] for a, q in zip(c, p)), sum(a * q[1] for a, q in zip(c, p))))
    segments += [(*pts[k], *pts[k + 1]) for k in range(20)]

# label boxes: inside the view, apart from each other, clear of arrows and circles
circles = [(FX, y) for y in YS] + [(BX, y) for y in YS[:3]]
for i, (s, x0, y0, x1, y1) in enumerate(boxes):
    assert x0 >= 0 and x1 <= W and y0 >= 0 and y1 <= H, f"label outside: {s} {x0} {x1}"
    for s2, a0, b0, a1, b1 in boxes[i + 1:]:
        assert x1 + 3 < a0 or a1 + 3 < x0 or y1 + 1 < b0 or b1 + 1 < y0, f"labels overlap: {s} / {s2}"
    for cx, cy in circles:
        dx, dy = max(x0 - cx, 0, cx - x1), max(y0 - cy, 0, cy - y1)
        assert math.hypot(dx, dy) >= R + 3, f"label touches circle: {s}"
    for ax, ay, bx, by in segments:
        for k in range(21):
            px, py = ax + (bx - ax) * k / 20, ay + (by - ay) * k / 20
            assert not (x0 - 4 < px < x1 + 4 and y0 - 4 < py < y1 + 4), f"arrow crosses label: {s} at {px:.0f},{py:.0f}"

label = ("A vowel chart for the Great Vowel Shift. Front column from the top: long i in bite, now aɪ; long e in meet, now iː; "
         "open long e in meat, now iː; long a in mate, now eɪ. Back column: long u in out, now aʊ; long o in boot, now uː; "
         "open long o in boat, now əʊ. Arrows show the lower vowels rising, and the two top vowels becoming two-part vowels.")
print(f'<figure class="fig small"><svg viewBox="0 0 {W} {H - 20}" role="img" aria-label="{label}">{"".join(parts)}</svg>'
      '<figcaption>The Great Vowel Shift. Each circle holds the long vowel of about 1400. The words beside it say which word '
      'has that vowel and how it sounds in Received Pronunciation now. Solid arrows: the vowel moved up. Dashed arrows: a '
      'top vowel had nowhere higher to go, and became a diphthong.</figcaption></figure>')

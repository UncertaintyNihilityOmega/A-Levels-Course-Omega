# data/englang.change.py: draws the figures for englang.change. Run: py data/englang.change.py [timeline|graph]
# The timeline SVG matches the main events of widgets/lang-timeline.js (same years and lanes).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ngram import figure

# lane: p = print and technology (circle), w = people and power (square), r = dictionaries and rules (diamond)
EVENTS = [(1476, "p", "Caxton's press"), (1526, "p", "Tyndale's New Testament"), (1553, "r", "Wilson mocks inkhorn terms"),
          (1604, "r", "Cawdrey's word list"), (1607, "w", "Jamestown settled"), (1611, "p", "King James Bible"),
          (1712, "r", "Swift asks for fixed rules"), (1755, "r", "Johnson's Dictionary"), (1762, "r", "Lowth's grammar"),
          (1803, "p", "The Times drops long s"), (1828, "r", "Webster's Dictionary"), (1840, "p", "Penny post"),
          (1870, "w", "Education Act"), (1922, "p", "BBC founded"), (1948, "w", "Windrush arrives"),
          (1971, "w", "Ms magazine"), (1991, "p", "World Wide Web"), (2007, "p", "First iPhone")]
BANDS = [(1450, 1500, "Middle", "fm2"), (1500, 1700, "Early Modern English", "fm"), (1700, 1900, "Late Modern English", "fm2"),
         (1900, 2030, "Present-day", "fm")]

W, TOP, PX = 340, 62, 1.12
Y = lambda yr: TOP + (yr - 1450) * PX

def marker(x, y, lane):
    if lane == "p":
        return f'<circle class="fi" cx="{x}" cy="{y:.0f}" r="4.5"/>'
    if lane == "w":
        return f'<rect class="fp ln" x="{x-4}" y="{y-4:.0f}" width="8" height="8"/>'
    return f'<path class="fa s-acc sw2" d="M {x} {y-6:.0f} L {x+6} {y:.0f} L {x} {y+6:.0f} L {x-6} {y:.0f} Z"/>'

def spread(ys, gap, lo, hi):
    out = []
    for y in ys:
        out.append(max(y, out[-1] + gap if out else lo))
    if out[-1] > hi:
        out[-1] = hi
        for i in range(len(out) - 2, -1, -1):
            out[i] = min(out[i], out[i + 1] - gap)
    return out

def timeline():
    H = int(Y(2030)) + 14
    s = []
    for a, b, name, cls in BANDS:
        y0, y1 = Y(a), Y(b)
        s.append(f'<rect class="{cls} ln-m thin" x="6" y="{y0:.0f}" width="20" height="{y1-y0:.0f}"/>')
        if y1 - y0 > 70:
            cy = (y0 + y1) / 2
            s.append(f'<text class="tl" x="20" y="{cy:.0f}" text-anchor="middle" transform="rotate(-90 20 {cy:.0f})">{name}</text>')
    s.append(f'<path class="ln thick" d="M 66 {Y(1450):.0f} L 66 {Y(2030):.0f}"/>')
    for yr in (1500, 1600, 1700, 1800, 1900, 2000):
        s.append(f'<path class="ln" d="M 61 {Y(yr):.0f} L 66 {Y(yr):.0f}"/><text class="ts" x="58" y="{Y(yr)+4:.0f}" text-anchor="end">{yr}</text>')
    ly = spread([Y(e[0]) for e in EVENTS], 19, TOP, H - 12)
    for (yr, lane, label), y in zip(EVENTS, ly):
        s.append(f'<path class="ln-m thin" fill="none" d="M 66 {Y(yr):.0f} L 76 {Y(yr):.0f} L 88 {y:.0f}"/>')
        s.append(marker(94, y, lane))
        s.append(f'<text class="tl" x="106" y="{y+4:.0f}">{yr} {label.replace(chr(39), "&#39;")}</text>')
    key = [("p", 14, "print, technology"), ("w", 152, "people, power"), ("r", 14, "dictionaries, rules")]
    s.append(marker(14, 14, "p") + '<text class="tl" x="24" y="18">print and technology</text>')
    s.append(marker(190, 14, "w") + '<text class="tl" x="200" y="18">people and power</text>')
    s.append(marker(14, 36, "r") + '<text class="tl" x="24" y="40">dictionaries and rules</text>')
    label = ("A vertical timeline from 1450 to 2030 with four periods: Middle English to 1500, Early Modern English 1500 to 1700, "
             "Late Modern English 1700 to 1900 and Present-day English from 1900. Events: " +
             "; ".join(f"{yr} {t}" for yr, _, t in EVENTS) + ".").replace("'", "&#39;")
    return (f'<figure class="fig small"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}">' + "".join(s) +
            '</svg><figcaption>Five hundred years on one line. The shape of each marker shows its lane: circles for print and technology, '
            'squares for people and power, diamonds for dictionaries and rules. The boundaries between periods are round numbers chosen for convenience.</figcaption></figure>')

def graph():
    return figure(series=[("hath", [(1600, 62), (1650, 58), (1700, 40), (1750, 27), (1800, 18), (1850, 12), (1900, 6), (2000, 2)]),
                          ("has",  [(1600, 8), (1650, 14), (1700, 30), (1750, 46), (1800, 54), (1850, 60), (1900, 66), (2000, 72)])],
                  x=(1600, 2000), xstep=100, ymax=80, unit=0.004,
                  caption="N-gram graph for <i>hath</i> and <i>has</i>, 1600 to 2000 (invented data).", wobble=2, seed=7, small=True)

if __name__ == "__main__":
    print(timeline() if sys.argv[1:] == ["timeline"] else graph())

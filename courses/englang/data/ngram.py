# data/ngram.py: draws an exam-style n-gram graph (invented data) as one line of SVG for a :::html block.
# Keep each graph's call in data/<chapter-id>.py so that the numbers can be checked later.
#
#   from ngram import figure
#   print(figure(
#       series=[("shall", [(1750, 90), (1800, 85), (1900, 50), (2000, 12)]),     # (year, value) points, joined smoothly
#               ("will",  [(1750, 60), (1800, 70), (1900, 82), (2000, 80)])],
#       x=(1750, 2000), xstep=50, ymax=100, unit=0.00001,                          # value * unit = percentage on the axis
#       caption="N-gram graph for <i>shall</i> and <i>will</i>, 1750 to 2000 (invented data).",
#       wobble=2, seed=3))
# small=True (use it in every new chapter): drawn 345 wide, so the labels keep their size on a phone. Then at most six year
# labels (choose xstep) and series names of nine letters or fewer. The default, 560 wide, is unreadable at 375 px.
# Two or three series at most: solid, dashed, dotted. Labels sit at the right-hand end of each line (kept 16 px apart).
import random, html


def interp(pts, x):
    if x <= pts[0][0]: return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x <= x1:
            t = (x - x0) / (x1 - x0)
            t = t * t * (3 - 2 * t)
            return y0 + (y1 - y0) * t
    return pts[-1][1]


def figure(series, x, xstep, ymax, unit, caption, wobble=0, seed=1, ysteps=4, step=5, small=False):
    W, H, L, R, T, B = (345, 250, 60, 66, 14, 34) if small else (560, 270, 74, 92, 14, 34)
    r = random.Random(seed)
    X = lambda v: L + (v - x[0]) / (x[1] - x[0]) * (W - L - R)
    Y = lambda v: H - B - max(0, min(ymax, v)) / ymax * (H - T - B)
    dec = max(5, len(f"{ymax / ysteps * unit:.10f}".rstrip("0").split(".")[1]))
    out, ends, desc = [], [], []
    for i in range(ysteps + 1):
        v = ymax * i / ysteps
        out.append(f'<line class="{"gr" if i else "ln-m thin"}" x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}"/>'
                   f'<text class="ts" x="{L - 6}" y="{Y(v) + 4:.1f}" text-anchor="end">{v * unit:.{dec}f}%</text>')
    for yr in range(x[0], x[1] + 1, xstep):
        out.append(f'<text class="ts" x="{X(yr):.1f}" y="{H - 12}" text-anchor="middle">{yr}</text>')
    styles = ["c1 sw2", "c2 sw2 dash", "c3 sw2 dot"]
    for k, (name, pts) in enumerate(series):
        line = []
        for yr in range(x[0], x[1] + 1, step):
            damp = 1.6 if yr < x[0] + (x[1] - x[0]) * .3 else 1      # early years are spikier: fewer books
            line.append((X(yr), Y(interp(pts, yr) + r.uniform(-wobble, wobble) * damp)))
        out.append(f'<polyline class="{styles[k]}" fill="none" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in line) + '"/>')
        ends.append([line[-1][1], name])
        desc.append(f"{name}: " + ", ".join(f"{v * unit:.{dec}f}% in {yr}" for yr, v in pts))
    ends.sort()
    for i in range(1, len(ends)):
        ends[i][0] = max(ends[i][0], ends[i - 1][0] + 16)
    for y, name in ends:
        out.append(f'<text class="tl" x="{W - R + 6}" y="{y + 4:.1f}">{html.escape(name)}</text>')
    label = html.escape(f"Line graph of invented data, {x[0]} to {x[1]}. " + "; ".join(desc) + ".", quote=True)
    return (f'<figure class="{"fig small" if small else "fig"}"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}">' + "".join(out)
            + f"</svg><figcaption>{caption}</figcaption></figure>")

# data/englang.change.essay.py: the three invented n-gram graphs (Text C of Sets 1, 2 and 3) of englang.change.essay.
# Run: py data/englang.change.essay.py [name ...]   prints the :::html line(s) to paste into the chapter.
# checks/englang.change.essay.py imports GRAPHS, figure_html and plotted.
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ngram import figure, interp

STEP = 10
GRAPHS = {
    "know": dict(x=(1700, 2000), xstep=50, ymax=400, unit=0.00001, wobble=4, seed=13, caption=
        "Set 1, Text C: n-gram graph for <i>I know not</i> and <i>I do not know</i>, 1700 to 2000 (invented data).", series=[
        ("know not", [(1700, 330), (1750, 260), (1800, 190), (1850, 140), (1900, 90), (1950, 30), (2000, 12)]),
        ("do not", [(1700, 60), (1750, 105), (1800, 140), (1850, 170), (1900, 275), (1950, 300), (2000, 210)])]),
    "today": dict(x=(1800, 2000), xstep=50, ymax=120, unit=0.0001, ysteps=4, wobble=1, seed=6, caption=
        "Set 2, Text C: n-gram graph for <i>to-day</i> and <i>today</i>, 1800 to 2000 (invented data).", series=[
        ("to-day", [(1800, 10), (1850, 20), (1875, 32), (1900, 53), (1925, 94), (1950, 58), (1975, 12), (2000, 8)]),
        ("today", [(1800, 1), (1850, 2), (1900, 3), (1925, 8), (1950, 73), (1975, 100), (2000, 95)])]),
    "week": dict(x=(1880, 2000), xstep=20, ymax=120, unit=0.0001, wobble=0.8, seed=8, caption=
        "Set 3, Text C: n-gram graph for <i>week-end</i> and <i>weekend</i>, 1880 to 2000 (invented data).", series=[
        ("week-end", [(1880, 1), (1900, 8), (1920, 30), (1940, 52), (1950, 42), (1960, 27), (1980, 10), (2000, 3)]),
        ("weekend", [(1880, 0), (1900, 1), (1930, 5), (1950, 28), (1960, 50), (1980, 84), (2000, 105)])]),
}


def figure_html(name):
    g = dict(GRAPHS[name])
    g.setdefault("ysteps", 4)
    out = figure(step=STEP, small=True, **g)
    return out.replace('viewBox="0 0 560 270"', 'viewBox="0 0 572 270"')


def plotted(name):
    """The points exactly as ngram.figure draws them: {series: {year: value}} (same random sequence)."""
    g = GRAPHS[name]
    r, x, w = random.Random(g["seed"]), g["x"], g["wobble"]
    res = {}
    for label, pts in g["series"]:
        res[label] = {}
        for yr in range(x[0], x[1] + 1, STEP):
            damp = 1.6 if yr < x[0] + (x[1] - x[0]) * .3 else 1
            res[label][yr] = max(0, min(g["ymax"], interp(pts, yr) + r.uniform(-w, w) * damp))
    return res


if __name__ == "__main__":
    for n in sys.argv[1:] or GRAPHS:
        print(figure_html(n))

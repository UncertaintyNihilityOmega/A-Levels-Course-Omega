# data/englang.change.data.py: the six invented n-gram graphs of englang.change.data.
# Run: py data/englang.change.data.py [name ...]   prints the :::html line(s) to paste into the chapter.
# checks/englang.change.data.py imports GRAPHS, figure_html and plotted to prove every value the chapter states.
import sys, pathlib, random, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ngram import figure, interp

STEP = 10
GRAPHS = {
    "upon": dict(x=(1700, 2000), xstep=50, ymax=600, unit=0.001, wobble=4, seed=4, caption=
        "Graph 1: <i>upon</i> and <i>on</i>, 1700 to 2000 (invented data).", series=[
        ("upon", [(1700, 250), (1750, 210), (1800, 160), (1850, 150), (1900, 105), (1950, 50), (2000, 28)]),
        ("on", [(1700, 215), (1750, 285), (1800, 410), (1850, 445), (1900, 485), (1950, 515), (2000, 490)])]),
    "shall": dict(x=(1700, 2000), xstep=50, ymax=250, unit=0.001, ysteps=5, wobble=2, seed=7, caption=
        "Graph 2: <i>shall</i> and <i>will</i>, 1700 to 2000 (invented data).", series=[
        ("shall", [(1700, 105), (1750, 100), (1800, 98), (1850, 102), (1900, 72), (1950, 60), (2000, 22)]),
        ("will", [(1700, 200), (1750, 218), (1800, 196), (1850, 182), (1900, 180), (1950, 192), (2000, 155)])]),
    "burnt": dict(x=(1800, 2000), xstep=50, ymax=40, unit=0.0001, wobble=0.5, seed=5, caption=
        "Graph 3: the past forms <i>burnt</i> and <i>burned</i>, 1800 to 2000 (invented data).", series=[
        ("burnt", [(1800, 32), (1850, 27), (1900, 21), (1950, 14), (2000, 7)]),
        ("burned", [(1800, 9), (1850, 13), (1900, 11), (1950, 10), (2000, 17)])]),
    "access": dict(x=(1900, 2020), xstep=20, ymax=120, unit=0.0001, wobble=0.8, seed=2, caption=
        "Graph 4: <i>access</i> tagged as a noun and as a verb, 1900 to 2020 (invented data).", series=[
        ("noun", [(1900, 18), (1930, 18), (1950, 24), (1970, 40), (1990, 92), (2000, 112), (2020, 96)]),
        ("verb", [(1900, 0), (1950, 0), (1970, 1), (1990, 5), (2000, 11), (2020, 15)])]),
    "wireless": dict(x=(1880, 2020), xstep=20, ymax=200, unit=0.00001, wobble=1.5, seed=9, caption=
        "Graph 5: <i>wireless</i> and two phrases that contain it, 1880 to 2020 (invented data).", series=[
        ("wireless", [(1880, 0), (1900, 6), (1910, 45), (1920, 140), (1930, 190), (1940, 185), (1960, 70),
                      (1980, 26), (1990, 36), (2000, 68), (2010, 84), (2020, 55)]),
        ("+ set", [(1880, 0), (1910, 1), (1920, 22), (1940, 50), (1960, 14), (1980, 4), (2020, 2)]),
        ("+ network", [(1880, 0), (1980, 0), (1990, 3), (2000, 20), (2010, 32), (2020, 22)])]),
    "omnibus": dict(x=(1830, 2000), xstep=40, ymax=300, unit=0.0001, ysteps=3, wobble=3, seed=11, caption=
        "Graph 6: <i>omnibus</i> and <i>bus</i>, 1830 to 2000 (invented data).", series=[
        ("omnibus", [(1830, 30), (1850, 46), (1870, 43), (1900, 50), (1920, 58), (1950, 34), (1980, 18), (2000, 12)]),
        ("bus", [(1830, 6), (1850, 9), (1870, 18), (1900, 30), (1920, 70), (1950, 165), (1980, 225), (2000, 270)])]),
}


def figure_html(name):
    g = dict(GRAPHS[name])
    g.setdefault("ysteps", 4)
    out = figure(step=STEP, small=True, **g)
    # make room for longer line labels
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

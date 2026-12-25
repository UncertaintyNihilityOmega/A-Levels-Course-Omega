# data/englang.mixed.a2.py: the two invented n-gram graphs of Mixed practice: A Level. Run: py data/englang.mixed.a2.py
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ngram import figure

UNIT = 0.00001   # one value = 0.00001 per cent

GRAPH1 = [("-ing form", [(1750, 40), (1800, 55), (1850, 35), (1900, 12), (1950, 4), (2000, 2)]),
          ("being -ed", [(1750, 0), (1800, 3), (1850, 28), (1900, 50), (1950, 62), (2000, 66)])]
GRAPHC = [("two words", [(1750, 40), (1800, 70), (1850, 38), (1900, 10), (1950, 3), (2000, 1)]),
          ("one word", [(1750, 2), (1800, 8), (1850, 40), (1900, 72), (1950, 80), (2000, 85)])]


def draw():
    g1 = figure(GRAPH1, x=(1750, 2000), xstep=50, ymax=80, unit=UNIT, wobble=1, seed=4, small=True,
                caption="Graph 1: <i>the house is building</i> (labelled -ing form) and <i>the house is being built</i> (labelled being -ed), 1750 to 2000 (invented data).")
    gc = figure(GRAPHC, x=(1750, 2000), xstep=50, ymax=100, unit=UNIT, wobble=1, seed=9, small=True,
                caption="Text C: n-gram graph for <i>every body</i> (two words) and <i>everybody</i> (one word), 1750 to 2000 (invented data).")
    return g1, gc


if __name__ == "__main__":
    for f in draw():
        print(f)

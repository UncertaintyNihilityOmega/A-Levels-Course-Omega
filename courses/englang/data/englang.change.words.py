# data/englang.change.words.py: draws the invented n-gram graph for englang.change.words. Run: py data/englang.change.words.py
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ngram import figure

RADIO = [(1900, 1), (1910, 4), (1920, 18), (1930, 52), (1940, 68), (1950, 60), (1960, 52), (1970, 46), (1980, 40), (1990, 38), (2000, 36)]
WIRELESS = [(1900, 3), (1910, 17), (1920, 30), (1930, 22), (1940, 13), (1950, 7), (1960, 5), (1970, 4), (1980, 5), (1990, 11), (2000, 33)]

if __name__ == "__main__":
    print(figure(series=[("radio", RADIO), ("wireless", WIRELESS)], x=(1900, 2000), xstep=20, ymax=80, unit=0.0001,
                 caption="N-gram graph for <i>radio</i> and <i>wireless</i>, 1900 to 2000 (invented data).", wobble=1.5, seed=11, small=True))

# The n-gram graph (invented data) for chapters/englang.mock.p3.md, Text C. Run: py data/englang.mock.p3.py
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ngram import figure, interp

# (year, value); value * UNIT = percentage on the axis. Shape modelled on the real trend: huswife fades out in the
# 1600s and 1700s, housewife takes over, peaks in the mid-1900s and falls.
HUSWIFE = [(1600, 55), (1625, 48), (1650, 30), (1675, 20), (1700, 10), (1750, 3), (1800, 1), (1900, 0.3), (2019, 0.2)]
HOUSEWIFE = [(1600, 20), (1650, 30), (1700, 38), (1750, 40), (1800, 45), (1850, 60), (1900, 62), (1950, 100),
             (1970, 108), (2000, 68), (2019, 55)]
UNIT = 0.00001

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(figure([("huswife", HUSWIFE), ("housewife", HOUSEWIFE)], x=(1600, 2019), xstep=100, ymax=120, unit=UNIT,
                 caption="N-gram graph for <i>huswife</i> and <i>housewife</i>, 1600 to 2019 (invented data).",
                 wobble=1.5, seed=7, small=True))

# data/eng.energy.figs.py: draws the figures of eng.energy from the chapter's numbers and checks the labels.
# Run: py data/eng.energy.figs.py [name|all]   (prints compact SVG; with no name it only lists label clashes)
import sys, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("heatfigs", os.path.join(here, "eng.heat.figs.py"))
H = importlib.util.module_from_spec(spec); spec.loader.exec_module(H)     # reuse the Fig class and its label check
Fig, n = H.Fig, H.n

MIX = [("gas (fossil)", 31.8), ("wind", 29.5), ("bioenergy", 14.0), ("nuclear", 12.2), ("solar", 6.9), ("hydro", 1.8), ("everything else", 3.8)]
DEMAND = [28, 26, 25, 25, 26, 29, 33, 38, 40, 39, 38, 37, 37, 36, 36, 37, 40, 44, 45, 43, 40, 37, 33, 30]   # GW, example day (as in eng-grid)

FIGS = {}
def fig(name, cap, cls="fig small"):
    def d(fn): FIGS[name] = (fn, cap, cls); return fn
    return d

@fig("mix", "Where Britain's electricity came from in 2025, as a percentage of 293.6 TWh generated (Digest of UK Energy Statistics 2026).")
def _():
    f = Fig(340, 224, "Bar chart of UK electricity generation in 2025. Gas 31.8 per cent, wind 29.5, bioenergy 14.0, nuclear 12.2, solar 6.9, hydro 1.8, everything else 3.8.")
    x0 = 130
    for i, (name, v) in enumerate(MIX):
        y = 10 + 30 * i
        f.rect(x0, y, 5 * v, 20, ("f2" if i == 0 else "f1") + " s-ink sw1")
        f.text(x0 - 8, y + 15, name, "tl", "end"); f.text(x0 + 5 * v + 6, y + 15, f"{v:.1f}%", "tl", "start")
    f.line(x0, 4, x0, 218, "ax", check=False)
    return f

@fig("day", "One example day with the same output from the generators every hour, equal to the average demand. Storage fills up when demand is below that level and empties when demand is above it. Losses are ignored here.")
def _():
    f = Fig(344, 232, "Demand over 24 hours as a step graph, from 25 gigawatts at night to 45 gigawatts in the early evening. A dashed line marks a steady supply of 35.1 gigawatts. Below the line, from about 22:00 to 07:00, storage charges; above it, mainly from 07:00 to 09:00 and 16:00 to 22:00, storage discharges. About 61 gigawatt hours move each way.")
    mean = sum(DEMAND) / 24
    X = lambda t: 42 + 12 * t; Y = lambda g: 196 - (g - 20) * 6
    for h, d in enumerate(DEMAND):
        a, b = sorted((Y(d), Y(mean)))
        f.rect(X(h), a, 12, b - a, "f2" if d > mean else "f1")
    pts = []
    for h, d in enumerate(DEMAND): pts += [(X(h), Y(d)), (X(h + 1), Y(d))]
    f.poly(pts, "c1 sw2", check=True)
    f.line(X(0), Y(mean), X(24), Y(mean), "ln thin dash", check=False)
    f.line(42, 16, 42, 196, "ax"); f.line(42, 196, 334, 196, "ax")
    for g in (20, 30, 40, 50): f.line(38, Y(g), 42, Y(g), "ax", check=False); f.text(34, Y(g) + 4, str(g), "ts", "end")
    for t in (0, 6, 12, 18, 24): f.line(X(t), 196, X(t), 200, "ax", check=False); f.text(X(t), 213, str(t), "ts")
    f.text(46, 12, "GW", "tl", "start"); f.text(188, 228, "hour of the day", "ts")
    f.text(X(3.2), Y(31.6), "charging")
    f.text(X(18.5), Y(47.6), "discharging")
    f.text(X(12.5), Y(30), "supply 35.1 GW")
    f.line(X(12.5), Y(31.6), X(12.5), Y(mean) + 2, "ln-m thin", check=False)
    return f

@fig("life", "The life of a product. Each stage uses energy and materials and causes emissions; the loops back are where a circular economy saves them.")
def _():
    f = Fig(340, 268, "A loop of five stages: raw materials, manufacture, transport, use and end of life, joined by arrows clockwise. From end of life, an arrow labelled recycle goes back to manufacture and an arrow labelled reuse goes back to use.")
    B = {"raw": (170, 26, "raw materials"), "make": (276, 108, "manufacture"), "move": (256, 230, "transport"), "use": (92, 230, "use"), "end": (66, 108, "end of life")}
    for x, y, t in B.values():
        f.rect(x - 56, y - 15, 112, 30, "f1 s-ink sw1"); f.text(x, y + 4, t)
    f.line(214, 46, 262, 86, "ln", "ahs", False)
    f.line(278, 128, 266, 208, "ln", "ahs", False)
    f.line(194, 230, 154, 230, "ln", "ahs", False)
    f.line(64, 212, 48, 130, "ln", "ahs", False)
    f.line(78, 88, 124, 48, "ln", "ahs", False)
    f.line(128, 108, 212, 108, "c2 sw2 dash", "ahs", False); f.text(170, 101, "recycle")
    f.line(84, 128, 100, 208, "c2 sw2 dash", "ahs", False); f.text(103, 170, "reuse", "tl", "start")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap, cls) in FIGS.items():
        f = fn(); f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap, cls)); print()
    print("checked", len(FIGS), "figures")

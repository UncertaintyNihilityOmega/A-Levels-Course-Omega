# data/eng.project.figs.py: figures of eng.project. Run: py data/eng.project.figs.py [name|all|check]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p15fig import Fig, registry, run, n

FIGS, fig = registry()

PLAN = [("Choose and plan", 1, 2), ("Research", 2, 3), ("Design", 3, 4), ("Build", 4, 6), ("Test", 6, 8), ("Improve", 8, 9), ("Report", 9, 10)]

@fig("timeline", "A ten-week plan. Tasks overlap, the logbook runs through all of it, and the two diamonds are dates when you stop and check.")
def _():
    f = Fig(340, 268, "Gantt chart of a ten-week project. Choose and plan in weeks 1 to 2, research 2 to 3, design 3 to 4, build 4 to 6, test 6 to 8, improve 8 to 9, report 9 to 10. A logbook runs through all ten weeks. Check points at the end of week 3 and week 8.")
    X = lambda w: 122 + 21 * w                        # end of week w
    for w in range(1, 11):
        f.text(X(w) - 10.5, 18, str(w), "ts")
    f.text(8, 18, "week", "ts", "start")
    f.line(X(0), 26, X(10), 26, "ax", check=False)
    for i, (name, a, b) in enumerate(PLAN):
        y = 36 + 24 * i
        f.text(8, y + 12, name, "tl", "start")
        f.rect(X(a - 1) + 1, y, 21 * (b - a + 1) - 2, 16, "fa s-acc sw2")
    y = 36 + 24 * 7
    f.text(8, y + 12, "Logbook", "tl", "start")
    f.rect(X(0) + 1, y, 208, 16, "fm s-ink sw1")
    for w in (3, 8):
        x = X(w)
        f.raw(f'<path class="fi" d="M{n(x)} {n(232)}l6 6l-6 6l-6-6Z"/>')
        f.text(x, 260, "check", "ts")
    return f

@fig("rig", "A cantilever rig for measuring the Young modulus. The strip is clamped to a bench; masses hang at the free end; a ruler beside the tip measures how far it drops.")
def _():
    f = Fig(340, 236, "A thin aluminium strip on a bench top, sticking out a length L of 300 millimetres. A mass hanger at the free end pulls it down. A vertical ruler beside the tip measures the deflection delta. The unloaded position is dashed and the loaded position curves downwards.")
    f.rect(10, 92, 84, 100, "f2 s-ink sw1")
    f.text(52, 148, "bench")
    f.rect(36, 78, 46, 9, "f3 s-ink sw1")
    f.text(59, 58, "clamp block")
    f.line(94, 86, 270, 86, "ln-m dash")
    f.raw('<path class="ln thick" d="M10 88L94 88Q190 90 270 118"/>')
    f.segs += [(94, 88, 140, 90), (140, 90, 190, 95), (190, 95, 230, 104), (230, 104, 270, 118)]
    f.line(270, 118, 270, 158, "ln thin")
    f.rect(256, 158, 28, 20, "f1 s-ink sw1")
    f.text(270, 196, "masses")
    f.line(302, 40, 302, 200, "ln")
    for k in range(17):
        y = 46 + 9 * k
        f.line(302, y, 309 if k % 4 == 0 else 306, y, "ln thin", check=False)
    f.text(314, 32, "ruler", "tl", "end")
    f.line(322, 86, 322, 118, "c1 sw2")
    f.line(316, 86, 328, 86, "c1 sw2"); f.line(316, 118, 328, 118, "c1 sw2")
    f.text(328, 140, "δ", "tl")
    f.line(94, 26, 94, 42, "ln-m thin"); f.line(270, 26, 270, 42, "ln-m thin")
    f.line(94, 34, 270, 34, "ln-m thin")
    f.text(182, 24, "L = 300 mm")
    f.text(170, 222, "dashed: unloaded position", "ts")
    return f

if __name__ == "__main__":
    run(FIGS)

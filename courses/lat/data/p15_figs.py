# data/p15_figs.py: the three figures of lat.p.study and lat.p.roscius; prints the SVG and checks label boxes
import itertools
def tw(s): return 7 * len(s)
class Fig:
    def __init__(s, w, h): s.w, s.h, s.items, s.boxes, s.shapes = w, h, [], [], []
    def rect(s, x, y, w, h, cls='f1 s-acc sw2', rx=4):
        s.items.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'); s.shapes.append((x, y, x + w, y + h, 'rect'))
    def text(s, x, y, t, anchor='start', cls='tl'):
        w = tw(t); x0 = x if anchor == 'start' else (x - w / 2 if anchor == 'middle' else x - w)
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t)); a = '' if anchor == 'start' else f' text-anchor="{anchor}"'
        s.items.append(f'<text class="{cls}" x="{x}" y="{y}"{a}>{t}</text>')
    def line(s, d, cls='ln', marker=False, pts=None):
        m = ' marker-end="url(#ah)"' if marker else ''
        s.items.append(f'<path class="{cls}" d="{d}"{m}/>')
        if pts: s.shapes.append((*pts, 'line'))
    def check(s):
        bad = []
        for a, b in itertools.combinations(s.boxes, 2):
            if a[0] - 4 < b[2] and b[0] - 4 < a[2] and a[1] - 4 < b[3] and b[1] - 4 < a[3]: bad.append(('label-label', a[4], b[4]))
        for t in s.boxes:
            for r in s.shapes:
                if r[4] == 'rect':   # label must be fully inside or fully outside a rect, 4px clear
                    inside = t[0] >= r[0] + 3 and t[2] <= r[2] - 3 and t[1] >= r[1] + 1 and t[3] <= r[3] - 1
                    outside = t[2] < r[0] - 3 or t[0] > r[2] + 3 or t[3] < r[1] - 3 or t[1] > r[3] + 3
                    if not (inside or outside): bad.append(('label-rect', t[4], r[:4]))
                else:
                    x1, y1, x2, y2 = r[:4]; lo = (min(x1, x2) - 4, min(y1, y2) - 4, max(x1, x2) + 4, max(y1, y2) + 4)
                    if t[0] < lo[2] and t[2] > lo[0] and t[1] < lo[3] and t[3] > lo[1]: bad.append(('label-line', t[4], r[:4]))
        for t in s.boxes:
            if t[0] < 2 or t[2] > s.w - 2: bad.append(('edge', t[4], t[:4]))
        return bad
    def svg(s, label, caption, cls='fig small'):
        return f'<figure class="{cls}"><svg viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{label}">' + ''.join(s.items) + f'</svg><figcaption>{caption}</figcaption></figure>'

def paper_bar():
    f = Fig(340, 138); k = 4; x = 20
    for name, m, grp, mins in (('A', 27, 'Group 1', 43), ('B', 28, 'Group 2', 45), ('C', 20, 'essay', 32)):
        f.rect(x, 22, m * k, 34); f.text(x + m * k / 2, 44, f'{name}: {m}', 'middle'); f.text(x + m * k / 2, 78, f'{mins} min', 'middle'); f.text(x + m * k / 2, 98, grp, 'middle'); x += m * k
    f.line('M20 112H320', 'ln-m thin dash', pts=(20, 112, 320, 112)); f.text(170, 132, '75 marks, 120 minutes', 'middle')
    return f, f.svg('A bar of 75 marks in three parts. Section A, on the Group 1 text, 27 marks, about 43 minutes. Section B, on the Group 2 text, 28 marks, about 45 minutes. Section C, the essay on the Group 2 text, 20 marks, about 32 minutes. Together 75 marks in 120 minutes.',
        'Paper 3 at 1.6 minutes a mark. The minutes are our plan, not the paper\u2019s rule.')

def family():
    f = Fig(340, 352)
    def box(cx, y, w, a, b):
        f.rect(cx - w / 2, y, w, 44); f.text(cx, y + 18, a, 'middle'); f.text(cx, y + 36, b, 'middle')
    box(170, 8, 150, 'Sulla', 'dictator'); box(170, 88, 150, 'Chrysogonus', 'buys for 2,000')
    f.line('M170 52V78', marker=True, pts=(170, 52, 170, 78)); f.text(178, 70, 'his freed slave', 'start')
    box(80, 170, 150, 'Roscius Magnus', 'agent, in Rome'); box(260, 170, 150, 'Roscius Capito', 'envoy, 3 farms')
    f.line('M150 132L100 160', marker=True, pts=(150, 132, 100, 160)); f.line('M190 132L240 160', marker=True, pts=(190, 132, 240, 160))
    box(80, 290, 150, 'Roscius, father', 'killed in Rome'); box(260, 290, 150, 'Roscius, son', 'the defendant')
    f.line('M80 214V280', marker=True, pts=(80, 214, 80, 280)); f.text(88, 252, 'old enemy', 'start')
    f.line('M260 214V280', marker=True, pts=(260, 214, 260, 280)); f.text(268, 252, 'plots', 'start')
    f.line('M155 312H185', 'ln-m dash', pts=(155, 312, 185, 312))
    return f, f.svg('A chart of six people. Sulla, the dictator, stands at the top. His freed slave Chrysogonus, who buys the estate for 2,000 sesterces, is below him. Below Chrysogonus are two men named Roscius: Magnus, his agent in Rome, and Capito, an envoy who gets three farms. Below them are the murdered father and his son, the defendant. An arrow runs from Magnus to the father, marked old enemy, and an arrow from Capito to the son, marked plots. A dashed line joins father and son.',
        'Who stands where in the Roscius case, as Cicero tells it. The two men named Roscius were old enemies of the father (17) and, with Chrysogonus behind them, they plot against the son (28).')

def speech():
    f = Fig(340, 236); X0, K = 112, 220 / 154
    xs = lambda a: X0 + (a - 1) * K; xe = lambda b: X0 + b * K
    for lab, a, b in (('E', 1, 14), ('N', 15, 29), ('', 30, 36), ('A1', 37, 82), ('A2', 83, 121), ('A3', 122, 142), ('P', 143, 154)):
        f.rect(round(xs(a), 1), 28, round(xe(b) - xs(a), 1), 26, 'f2 s-acc sw2', 2)
        if lab: f.text(round((xs(a) + xe(b)) / 2, 1), 46, lab, 'middle')
    f.text(8, 46, 'The speech')
    rows = ((('Group 1, Latin', 74, [(5, 29)])), ('Group 2, Latin', 100, [(29, 32), (37, 57)]), ('Group 2, English', 126, [(35, 36), (58, 78)]))
    for name, y, rs in rows:
        f.text(8, y + 11, name)
        for a, b in rs: f.rect(round(xs(a), 1), y, max(round(xe(b) - xs(a), 1), 3), 14, 'f1 s-acc sw2' if 'Latin' in name else 'fa s-acc sw2', 2)
    for i, t in enumerate(('E opening 1\u201314 \u00b7 N story 15\u201329', 'A1 the charge 37\u201382 \u00b7 A2 the Roscii 83\u2013121', 'A3 Chrysogonus 122\u2013142 \u00b7 P ending 143\u2013154', 'Sections 30\u201336: the turn and the plan')):
        f.text(8, 168 + 20 * i, t)
    return f, f.svg('A bar for the whole speech, sections 1 to 154: the opening 1 to 14, the story 15 to 29, a turn and plan 30 to 36, the charge 37 to 82, the Roscii 83 to 121, Chrysogonus 122 to 142 and the ending 143 to 154. Under it three bars: Group 1 Latin 5 to 29; Group 2 Latin 29 to 32 and 37 to 57; Group 2 English 35 to 36 and 58 to 78.',
        'The speech in sections, and which sections each group reads. The bars follow the section numbers, not the length in words.', 'fig small')
if __name__ == '__main__':
    import sys
    for name, fn in (('paper', paper_bar), ('family', family), ('speech', speech)):
        f, s = fn(); print(name, 'PROBLEMS:', f.check())
        open(f'scratch/fig_{name}.svg.html', 'w', encoding='utf-8').write(s)

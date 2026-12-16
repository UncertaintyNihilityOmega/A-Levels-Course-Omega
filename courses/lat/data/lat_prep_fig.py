"""data/lat_prep_fig.py: builds and checks the SVG of lat.f.prepositions (a house with labelled arrows). Run: py data/lat_prep_fig.py  -> prints the figure and asserts clearances."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
CH = 7; TH = 13                       # label: ~7 px per character, 13 px tall (baseline y, top y-10)
labels = [  # (text, x, y, anchor)
 ("domus 'house'", 180, 90, 'middle'),
 ('ad + acc: to', 14, 90, 'start'), ('in + acc: into', 14, 162, 'start'), ('in + abl: in', 230, 162, 'end'),
 ('ex + abl: out', 244, 100, 'start'), ('ab + abl: away', 244, 170, 'start'),
 ('sub + acc: to under', 14, 222, 'start'), ('sub + abl: under', 162, 202, 'start'),
 ('circum + acc: around', 175, 258, 'start'), ('per + acc: through', 14, 292, 'start')]
arrows = [(14,100,105,100), (14,140,175,140), (200,110,320,110), (245,150,335,150), (14,200,108,200), (14,302,330,302)]
rects = [(125,70,110,100), (195,282,70,40), (175,268,110,68)]       # house, small house, dashed ring
dot = (210, 140, 4); dot2 = (150, 195, 4)
def box(t, x, y, a):
    w = len(t) * CH; x0 = x if a == 'start' else x - w if a == 'end' else x - w / 2
    return (x0, y - 10, x0 + w, y + 3)
B = [box(*l) for l in labels]
def gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0); dy = max(b[1] - a[3], a[1] - b[3], 0); return (dx * dx + dy * dy) ** .5
for i in range(len(B)):
    for j in range(i + 1, len(B)): assert gap(B[i], B[j]) >= 4, (labels[i][0], labels[j][0], gap(B[i], B[j]))
def seg_box(s, b):    # distance from an axis-parallel segment to a box
    x0, y0, x1, y1 = min(s[0], s[2]), min(s[1], s[3]), max(s[0], s[2]), max(s[1], s[3]); return gap((x0, y0, x1, y1), b)
for k, a in enumerate(arrows):
    for l, b in zip(labels, B): assert seg_box(a, b) >= 4, ('arrow', a, l[0], seg_box(a, b))
for r in rects:
    edges = [(r[0], r[1], r[0] + r[2], r[1]), (r[0], r[1] + r[3], r[0] + r[2], r[1] + r[3]), (r[0], r[1], r[0], r[1] + r[3]), (r[0] + r[2], r[1], r[0] + r[2], r[1] + r[3])]
    for e in edges:
        for l, b in zip(labels, B): assert seg_box(e, b) >= 4, ('wall', r, l[0], seg_box(e, b))
for d in (dot, dot2):
    for l, b in zip(labels, B): assert gap((d[0]-d[2], d[1]-d[2], d[0]+d[2], d[1]+d[2]), b) >= 4, ('dot', d, l[0])
for a in arrows:
    for b2 in arrows:
        if a is not b2 and a[0] != b2[0]: pass
for a in arrows[:5]:
    for d in (dot, dot2):
        assert gap((min(a[0],a[2]), min(a[1],a[3]), max(a[0],a[2]), max(a[1],a[3])), (d[0]-d[2], d[1]-d[2], d[0]+d[2], d[1]+d[2])) >= 10 or a == arrows[4] and False, (a, d)
assert max(b[2] for b in B) <= 345 and min(b[0] for b in B) >= 5
t = lambda s, x, y, a='start': f'<text class="tl" x="{x}" y="{y}"' + ('' if a == 'start' else f' text-anchor="{a}"') + f'>{s}</text>'
svg = ('<svg viewBox="0 0 350 350" role="img" aria-label="A box labelled domus, house, with arrows. ad plus accusative: an arrow that stops before the wall, to. in plus accusative: an arrow that crosses the wall and ends inside, into. in plus ablative: a dot inside the box, in. ex plus ablative: an arrow from inside to outside, out of. ab plus ablative: an arrow that starts at the wall and moves away. sub plus accusative: an arrow that ends under the box, to under. sub plus ablative: a dot under the box, under. Below, a small box inside a dashed ring: circum plus accusative, around, and an arrow passing straight through both, per plus accusative, through.">'
  '<rect class="f1 s-acc sw2" x="125" y="70" width="110" height="100" rx="4"/>' + t("domus 'house'", 180, 90, 'middle')
  + '<path class="ln" d="M14 100H105" marker-end="url(#ah)"/>' + t('ad + acc: to', 14, 90)
  + '<path class="ln" d="M14 140H175" marker-end="url(#ah)"/>' + t('in + acc: into', 14, 162)
  + '<circle class="f2 s-acc sw2" cx="210" cy="140" r="4"/>' + t('in + abl: in', 230, 162, 'end')
  + '<path class="ln" d="M200 110H320" marker-end="url(#ah)"/>' + t('ex + abl: out', 244, 100)
  + '<path class="ln" d="M245 150H335" marker-end="url(#ah)"/>' + t('ab + abl: away', 244, 170)
  + '<path class="ln" d="M14 200H108" marker-end="url(#ah)"/>' + t('sub + acc: to under', 14, 222)
  + '<circle class="f2 s-acc sw2" cx="150" cy="195" r="4"/>' + t('sub + abl: under', 162, 202)
  + t('circum + acc: around', 175, 258)
  + '<rect class="ln-m thin dash" x="175" y="268" width="110" height="68" rx="8" fill="none"/>'
  + '<rect class="f1 s-acc sw2" x="195" y="282" width="70" height="40" rx="4"/>'
  + '<path class="ln" d="M14 302H330" marker-end="url(#ah)"/>' + t('per + acc: through', 14, 292) + '</svg>')
print(svg)

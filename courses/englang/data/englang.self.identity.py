# Generator for the two figures in chapters/englang.self.identity.md. Run: py data/englang.self.identity.py
# Labov, New York department stores (fieldwork 1962): per cent of staff who used some or all /r/, and staff asked.
STORES = [("Saks", 62, 68), ("Macy's", 51, 125), ("S. Klein", 20, 71)]


def bar_chart():
    base, top, px = 196, 36, 2.0            # 0 % at y=196; 80 % at y=36
    out = ['<figure class="fig small"><svg viewBox="0 0 330 248" role="img" aria-label="Bar chart. Per cent of staff who '
           'pronounced some or all /r/: Saks 62, Macy&#39;s 51, S. Klein 20. Staff asked: 68, 125 and 71.">']
    out.append('<text class="tl" x="8" y="16">some or all /r/ (% of staff)</text>')
    for v in (0, 20, 40, 60, 80):
        y = base - v * px
        out.append(f'<line class="ln-m thin dash" x1="40" y1="{y:.0f}" x2="320" y2="{y:.0f}"/>' if v else
                   f'<line class="ax" x1="40" y1="{y:.0f}" x2="320" y2="{y:.0f}"/>')
        out.append(f'<text class="ts" x="32" y="{y + 4:.0f}" text-anchor="end">{v}</text>')
    for i, (name, pct, n) in enumerate(STORES):
        cx = 92 + i * 90
        h = pct * px
        out.append(f'<rect class="fm s-acc sw2" x="{cx - 26}" y="{base - h:.0f}" width="52" height="{h:.0f}"/>')
        out.append(f'<text class="tl" x="{cx}" y="{base - h + 18:.0f}" text-anchor="middle">{pct}%</text>')
        out.append(f'<text class="tl" x="{cx}" y="216" text-anchor="middle">{name}</text>')
        out.append(f'<text class="tl" x="{cx}" y="236" text-anchor="middle">{n} staff</text>')
    out.append('</svg><figcaption>Labov&#39;s New York department store study (fieldwork 1962), figures rounded to whole per cent: '
               'the more expensive the store, the more often its staff pronounced the /r/.</figcaption></figure>')
    return "".join(out)


def networks():
    out = ['<figure class="fig small"><svg viewBox="0 0 330 170" role="img" aria-label="Two social networks of five people each. '
           'In the dense network, labelled dense, every person is joined to every other. In the loose network, labelled loose, '
           'one person in the middle is joined to four others who are not joined to each other.">']
    dense = [(78, 34), (128, 72), (108, 128), (48, 128), (28, 72)]
    for i in range(5):
        for j in range(i + 1, 5):
            out.append(f'<line class="ln thin" x1="{dense[i][0]}" y1="{dense[i][1]}" x2="{dense[j][0]}" y2="{dense[j][1]}"/>')
    loose = [(252, 34), (302, 76), (282, 128), (222, 128), (202, 76)]
    centre = (252, 84)
    for p in loose:
        out.append(f'<line class="ln thin" x1="{centre[0]}" y1="{centre[1]}" x2="{p[0]}" y2="{p[1]}"/>')
    for x, y in dense + loose + [centre]:
        out.append(f'<circle class="fm s-acc sw2" cx="{x}" cy="{y}" r="8"/>')
    out.append('<text class="tl" x="78" y="158" text-anchor="middle">dense: many links</text>')
    out.append('<text class="tl" x="252" y="158" text-anchor="middle">loose: few links</text>')
    out.append('</svg><figcaption>Density is the share of possible links that exist. In a dense network news of how you talk '
               'travels fast, and so does pressure to talk like everyone else.</figcaption></figure>')
    return "".join(out)


if __name__ == "__main__":
    print(bar_chart())
    print(networks())

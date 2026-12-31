# data/make_plays.py: data/texts/{tempest,henry4,shrew,winter}.txt from the Globe text (Perseus TEI, ed. Clark and Wright), with Globe line
# numbers. The file marks a line number about every ten lines; between two marks we count, and where there are more printed lines than numbers
# we let a speech that completes the verse line before it share its number. So a number can be a line out inside such a stretch.
import re, html, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; G = R / "scratch/web/g"
syl = lambda s: max(1, len(re.findall(r"[aeiouy]+", re.sub(r"(?<=[^aeiou])e\b|ed\b", "", s.lower()))))
def play(src, name, title):
    s = (G / src).read_bytes().decode("utf-8", "replace"); s = s[s.index("<body"):]
    tok = re.findall(r'<div1[^>]*n="(\d+)"|<div2[^>]*n="(\d+)"[^>]*type="scene"|<div2[^>]*type="scene"[^>]*n="(\d+)"|<speaker>(.*?)</speaker>|<stage[^>]*>(.*?)</stage>|<lb ed="G"(?: n="(\d+)")? ?/>|<head>(.*?)</head>|<lb[^>]*>|<[^>]+>|([^<]+)', s, re.S)
    act = sc = 0; sp = ""; rows = []; new = True; mark = None; cl = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()
    raw = re.finditer(r'(<div1[^>]*>)|(<div2[^>]*>)|<speaker>(.*?)</speaker>|<stage[^>]*>(.*?)</stage>|<lb ed="G"(?: n="(\d+)")? ?/>|<head>(.*?)</head>|<[^>]+>|([^<]+)', s, re.S)
    for m in raw:
        if m[1]: a = re.search(r'n="(\d+)"', m[1]); act = int(a[1]) if a else 0; sc = 0; new = True; mark = None
        elif m[2]:
            a = re.search(r'n="(\d+)"', m[2]); t = re.search(r'type="(\w+)"', m[2]); sc = int(a[1]) if a and t and t[1].lower() == "scene" else 0; new = True; mark = None; sp = ""
            rows.append(["H", act, sc, "", cl(t[1]) if t else "", None])
        elif m[3] is not None: sp = cl(m[3]).rstrip(".").upper(); new = True
        elif m[4] is not None: rows.append(["S", act, sc, "", cl(m[4]).strip("[]"), None])
        elif m[0].startswith("<lb ed=\"G\""): new = True; mark = int(m[5]) if m[5] else mark
        elif m[6] is not None: pass
        elif m[7] and m[7].strip():
            x = cl(m[7])
            if new or not rows or rows[-1][0] != "L" and new: rows.append(["L", act, sc, sp, x, mark]); new = False; mark = None
            else:
                k = next(i for i in range(len(rows) - 1, -1, -1) if rows[i][0] == "L"); rows[k][4] += " " + x
    out = []; scenes = {}
    for r in rows:
        if r[0] == "L": scenes.setdefault((r[1], r[2]), []).append(r)
    slack = 0
    for L in scenes.values():
        for r in L: r.append(None)
        pts = [(0, 1)] + [(i, r[5]) for i, r in enumerate(L) if r[5] and i]; pts = [p for q, p in enumerate(pts) if q == 0 or p[1] > pts[q - 1][1]]
        for (i, a), (j, b) in zip(pts, pts[1:] + [(len(L), None)]):
            cand = sorted((abs(syl(L[k - 1][4]) + syl(L[k][4]) - 10), k) for k in range(i + 1, j) if L[k][3] != L[k - 1][3])
            k_ = max(0, (j - i) - (b - a)) if b else sum(1 for d, _ in cand if d <= 1)
            share = {k for _, k in cand[:k_]}; n = a
            for q in range(i, j):
                if q > i and q not in share: n += 1
                L[q][6] = min(n, b - 1) if b else n
            if b and abs(n + 1 - b) > 1: slack += 1
    last = None
    for r in rows:
        if (r[1], r[2]) != last and r[1]: last = (r[1], r[2]); out.append(f"\n## Act {r[1]}, Scene {r[2]}")
        if r[0] == "S": out.append(f"{r[1]}.{r[2]}.sd\t\t[{r[4]}]")
        elif r[0] == "L": out.append(f"{r[1]}.{r[2]}.{r[6]}\t{r[3]}\t{r[4]}")
    (R / "data/texts" / name).write_text(f"# Shakespeare, {title}; Globe edition, ed. W. G. Clark and W. Aldis Wright, from the Perseus Digital Library (perseus.tufts.edu); Globe line numbers; opened 31 December 2026\n" + "\n".join(out).strip() + "\n", encoding="utf-8")
    print(name, len(rows), "rows; stretches off by more than one:", slack, {k: L[-1][6] for k, L in scenes.items()})
play("p_tempest.xml", "tempest.txt", "The Tempest"); play("p_h4_41.xml", "henry4.txt", "Henry IV, Part 1")
play("p_shrew.xml", "shrew.txt", "The Taming of the Shrew"); play("p_winter.xml", "winter.txt", "The Winter's Tale")

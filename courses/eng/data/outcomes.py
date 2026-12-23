# data/outcomes.py: copies the numbered outcomes of packages/*.md into FACTS.md (below the marker). Run: py -X utf8 data/outcomes.py
import re, glob, json
order = [c["id"] for c in json.load(open("course.json", encoding="utf-8"))["chapters"]]
found = {}
for f in glob.glob("packages/P*.md"):
    for ch, body in re.findall(r"^## (eng\.[\w.]+)(.*?)(?=^## |\Z)", open(f, encoding="utf-8").read(), re.S | re.M):
        m = re.search(r"\*\*Outcomes\*\*\n((?:\d+\. .*\n)+)", body)
        if m: found[ch] = m.group(1)
found["eng.beams"] = """1. Describe simply supported, overhanging and cantilever beams, and point and distributed loads. (S, C)
2. Find the reactions of a beam with point loads and UDLs. (B B1.1.3, S)
3. Explain shear force and bending moment by imagining a cut. (S, C)
4. Calculate V and M at any section with the right signs. (S)
5. Draw shear force and bending moment diagrams. (S, C)
6. Use dV/dx = -w, dM/dx = V and areas. (S Statics 1)
7. Find the greatest sagging and hogging moments and points of contraflexure. (S)
8. Use standard results and superposition. (S, C)
9. Find the worst position of a moving load and choose a beam from a table. (first-year design)
"""
s = open("FACTS.md", encoding="utf-8").read()
head = s.split("<!-- outcomes -->")[0]
out = "".join(f"\n### {i}\n{found[i]}" for i in order if i in found)
open("FACTS.md", "w", encoding="utf-8", newline="\n").write(head + "<!-- outcomes -->\n" + out)
print(len(found), "chapters with outcomes;", "without (guides and mocks):", [i for i in order if i not in found])

# data/esat_tex.py: used by checks/eng.exam.esat.py and checks/eng.mock.admissions.py.
# Reads the options printed in a chapter and turns their LaTeX into numbers, so that a check can compare
# what the page says with an answer it has worked out for itself.
import re
from math import sqrt, pi
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def chapter(cid):
    return (ROOT / "chapters" / f"{cid}.md").read_text(encoding="utf-8")

def _group(s, i):
    """The argument of a command that starts at s[i]: {…}, \\name, \\sqrt…, or one character. Returns (text, end)."""
    while s[i] == " ": i += 1
    if s[i] == "{":
        depth, j = 0, i
        while True:
            depth += {"{": 1, "}": -1}.get(s[j], 0)
            if depth == 0: return s[i + 1:j], j + 1
            j += 1
    if s[i] == "\\":
        m = re.match(r"\\[a-zA-Z]+", s[i:])
        if m.group() == "\\sqrt":
            inner, end = _group(s, i + 5)
            return "\\sqrt{" + inner + "}", end
        return m.group(), i + len(m.group())
    return s[i], i + 1

def _strip(s, cmd):
    """Remove a command and its braced argument (used for units)."""
    while cmd in s:
        i = s.index(cmd)
        _, end = _group(s, i + len(cmd))
        s = s[:i] + s[end:]
    return s

def _convert(s):
    out, i = "", 0
    while i < len(s):
        m = re.match(r"\\[a-zA-Z]+", s[i:])
        if m:
            name = m.group()[1:]; i += len(name) + 1
            if name in ("frac", "dfrac", "tfrac"):
                a, i = _group(s, i); b, i = _group(s, i)
                out += f"(({_convert(a)})/({_convert(b)}))"
            elif name == "sqrt":
                a, i = _group(s, i); out += f"sqrt({_convert(a)})"
            elif name == "times": out += "*"
            elif name == "pi": out += " pi "
            elif name in ("left", "right"): pass
            else: raise ValueError("unknown command \\" + name + " in " + s)
        elif s[i] == "^":
            a, i = _group(s, i + 1); out += f"**({_convert(a)})"
        elif s[i] == "{": out += "("; i += 1
        elif s[i] == "}": out += ")"; i += 1
        else: out += s[i]; i += 1
    return out

def expr(tex):
    """LaTeX (the inside of \\( \\), units and all) to a Python expression."""
    t = tex.strip()
    for a in ("\\,", "\\;", "^\\circ", "\\circ", "\\%", "\\big", "\\Big"): t = t.replace(a, "")
    for cmd in ("\\mathrm",): t = _strip(t, cmd)
    t = t.replace("\\mathbf ", "").replace("\\mathbf", "")
    t = _convert(t)
    toks = re.findall(r"\d+\.?\d*|sqrt|pi|[a-z]|\*\*|[-+*/()]", t)
    if "".join(toks) != t.replace(" ", ""): raise ValueError("cannot read " + tex + " -> " + t)
    out = []
    for k in toks:
        if out:
            p = out[-1]
            ends = p == ")" or p == "pi" or re.fullmatch(r"\d+\.?\d*|[a-z]", p)
            starts = k == "(" or k in ("sqrt", "pi") or re.fullmatch(r"\d+\.?\d*|[a-z]", k)
            if ends and starts: out.append("*")
        out.append(k)
    return " ".join(out)

def val(option, **env):
    """Value of an option such as '\\(6\\pi - 9\\sqrt3\\)', '£48.00' or '\\(x = 4\\)'."""
    m = re.search(r"\\\((.*?)\\\)", option)
    t = m.group(1) if m else re.sub(r"[^0-9.+\-]", "", option)
    t = re.sub(r"^\s*[a-zA-Z]\s*=", "", t)
    return float(eval(expr(t), {"__builtins__": {}}, {"sqrt": sqrt, "pi": pi, **env}))

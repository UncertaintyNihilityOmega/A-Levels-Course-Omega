# data/englang.skills.py: prints the annotated-page figure of englang.skills (paste into the chapter)
# Each marked word or phrase is its own <text> with a forced width, so rings and underlines sit exactly on it.
X0 = 44
def width(s):                      # estimated drawn width of a .tl string, in viewBox units
    w = {" ": 3.6, "m": 10.8, "w": 9.6, "s": 6.0, "I": 3.8}
    for ch in "ijl.,:;'!": w[ch] = 3.3
    for ch in "ftr": w[ch] = 4.6
    for ch in "ckvxyz": w[ch] = 6.5
    return sum(w.get(ch, 8.6 if ch.isupper() else 7.2) for ch in s)
# rows: (y, [pieces]); a piece in [brackets] is marked
rows = [(34, "The window opens exactly"), (54, "[two] fingers. If I cross the"), (74, "line to shut it, the alarm"),
        (94, "goes, and [the alarm is Noor]."), (140, "I had the whole room: the"), (160, "window, the silence, [all the]"),
        (180, "[fingers I wanted]. I opened"), (200, "the window as far as it went."), (220, "I sang. I put my socks on her"),
        (240, "side. Around midnight I caught"), (260, "myself saying goodnight to a"), (280, "jar of [teeth], and I closed the"),
        (300, "window to [two].")]
out = ['<figure class="fig small"><svg viewBox="0 0 356 316" role="img" aria-label="Part of the column, annotated. The word two is circled in the line about the window and again in the last line, and an arrow in the left margin joins them, labelled rule returns. The alarm is Noor is underlined with the margin word comic. All the fingers I wanted is underlined with the word freedom. The word teeth is circled with the words odd comfort.">']
marks = []
import re
for y, line in rows:
    x = X0
    for piece in re.split(r"(\[.*?\])", line):
        if not piece:
            continue
        marked = piece.startswith("[")
        t = piece.strip("[]")
        lead = len(t) - len(t.lstrip(" "))
        x += width(" " * lead)
        core = t.strip(" ")
        gap = 3 if marked and core in ("two", "teeth") else 0      # room for the ring
        x += gap
        out.append(f'<text class="tl" x="{x:.0f}" y="{y}" textLength="{width(core):.0f}" lengthAdjust="spacingAndGlyphs">{core}</text>')
        if marked:
            marks.append((core, x, x + width(core), y))
        x += width(core) + gap + width(t[len(t.rstrip(" ")):])
    assert x < 256, (line, x)
def ring(a, b, y):
    out.append(f'<ellipse class="c1" fill="none" cx="{(a+b)/2:.0f}" cy="{y-4}" rx="{(b-a)/2+4:.0f}" ry="10"/>')
def under(a, b, y):
    out.append(f'<line class="c2 sw2" x1="{a:.0f}" y1="{y+4}" x2="{b:.0f}" y2="{y+4}"/>')
twos = [m for m in marks if m[0] == "two"]
for t, a, b, y in marks:
    (ring if t in ("two", "teeth") else under)(a, b, y)
(a1, b1, y1), (a2, b2, y2) = [(m[1], m[2], m[3]) for m in twos]
# arrow down the left margin from the first ring to the start of the last line
out.append(f'<path class="c1" fill="none" d="M {a1-4:.0f} {y1-4} C 8 {y1-4}, 8 140, 8 170 C 8 {y2-4}, 14 {y2-4}, 34 {y2-4}" marker-end="url(#ah)"/>')
for word, y in [("comic", 94), ("freedom", 170), ("odd comfort", 280), ("rule returns", 300)]:
    assert 262 + len(word) * 7.5 <= 356, word
    out.append(f'<text class="tb" x="262" y="{y}">{word}</text>')
out.append('</svg><figcaption>An annotated extract from paragraphs 3 and 5. Each mark answers a question: which word repeats, which phrase does something, what idea does it serve?</figcaption></figure>')
print("".join(out))

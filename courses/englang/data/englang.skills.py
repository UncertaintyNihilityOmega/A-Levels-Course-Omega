# data/englang.skills.py: prints the annotated-page figure of englang.skills (paste into the chapter)
CW, X0 = 6.6, 44                       # drawn width per character (forced with textLength) and text start
rows = [("The window opens exactly", 34), ("two fingers. If I cross the", 54), ("line to shut it, the alarm", 74),
        ("goes, and the alarm is Noor.", 94), ("I had the whole room: the", 140), ("window, the silence, all the", 160),
        ("fingers I wanted. I opened", 180), ("the window as far as it went.", 200), ("I sang. I put my socks on her", 220),
        ("side. Around midnight I caught", 240), ("myself saying goodnight to a", 260), ("jar of teeth, and I closed the", 280),
        ("window to two.", 300)]
def span(row, sub):
    t, y = rows[row]
    i = t.index(sub)
    return X0 + i * CW, X0 + (i + len(sub)) * CW, y
out = ['<figure class="fig small"><svg viewBox="0 0 356 338" role="img" aria-label="Part of the column, annotated. The word two is circled in the line about the window and again in the last line, and an arrow in the left margin joins them, labelled rule returns. The alarm is Noor is underlined with the margin word comic. All the fingers I wanted is underlined with the word freedom. The word teeth is circled with the words odd comfort.">']
for t, y in rows:
    out.append(f'<text class="tl" x="{X0}" y="{y}" textLength="{len(t)*CW:.0f}" lengthAdjust="spacingAndGlyphs">{t}</text>')
def ring(row, sub):
    a, b, y = span(row, sub)
    out.append(f'<ellipse class="c1" fill="none" cx="{(a+b)/2:.0f}" cy="{y-4}" rx="{(b-a)/2+4:.0f}" ry="10"/>')
    return (a, b, y)
def under(row, sub):
    a, b, y = span(row, sub)
    out.append(f'<line class="c2 sw2" x1="{a:.0f}" y1="{y+4}" x2="{b:.0f}" y2="{y+4}"/>')
    return (a, b, y)
r1 = ring(1, "two"); r2 = ring(12, "two")
under(3, "the alarm is Noor")
under(5, "all the"); under(6, "fingers I wanted")
ring(11, "teeth")
# arrow down the left margin from the first circle to the second
out.append(f'<path class="c1" fill="none" d="M {r1[0]-4:.0f} {r1[2]-4} C 8 {r1[2]-4}, 8 140, 8 170 C 8 {r2[2]-4}, 14 {r2[2]-4}, 34 {r2[2]-4}" marker-end="url(#ah)"/>')
for word, y in [("comic", 94), ("freedom", 170), ("odd comfort", 280), ("rule returns", 300)]:
    out.append(f'<text class="tb" x="262" y="{y}">{word}</text>')
out.append('<text class="tl" x="44" y="328">margin words on the right</text>')
out.append('</svg><figcaption>An annotated extract from paragraphs 3 and 5. Each mark answers a question: which word repeats, which phrase does something, what idea does it serve?</figcaption></figure>')
print("".join(out))
# every label stays inside the viewBox and margin words do not touch the text
for word, y in [("comic", 94), ("freedom", 170), ("odd comfort", 280), ("rule returns", 300)]:
    assert 262 + len(word) * 7.5 <= 356, word
for t, y in rows:
    assert X0 + len(t) * CW + 8 < 262, t

# REQUESTS: Engineering → Organizer

Engine bugs, new block types, design changes, or anything that needs another course. One line each:
`- [ ] YYYY-MM-DD · <what you need> · <why>`. The Organizer answers below the line and ticks it.

- [x] 2026-12-23 · Confirm the site copes with `"papers"` S1–S4 in course.json, which here are topic areas (this course has no board papers) · `:::progress S1` in eng.overview uses them; if the site prints the word "Paper", it should print the title only.
  Organizer: it works. `:::progress S1` prints the area's title only, and the practice page lists the areas by title. Never use `:::progress` without an id here: that one is headed "All papers".
- [x] 2026-12-23 · `check` could report a widget div with two `data-w` attributes as an error · the browser silently drops the second one; the present message ("widget "4" is not built yet") hides the cause.
  Organizer: done. `check` now fails on a widget div with two `data-w` attributes and says why. Kit re-synced.
- [x] 2026-12-23 · In "Spot the error", show consecutive "Line 1: …", "Line 2: …" source lines on separate lines (engine), or correct kit/EXAMPLE.md and let `check` flag them · the model chapter writes them on consecutive lines, and the page joins them into one paragraph; this probably affects the other courses too. The 12 reviewed Engineering chapters (P1–P4 and eng.beams) now have blank lines between them, which works either way.
  Organizer: done in the engine. Every line that starts "Line n:" is now a paragraph of its own, in all courses (205 chapters had them joined). Blank lines between them stay fine.
- [x] 2026-12-23 · Inline `\(\bar y\)` shows as a plain y: raise the bar above the letter (`<mover accent="true">` with ˉ) in inline maths · measured in the preview, the bar's box ends where the letter's box begins, about 1 px high, and it cannot be seen even at 200% zoom; displayed `\[\bar y\]` is faint but visible. Seen in eng.bending "Centroid" (eng.statics also uses it); it matters most for x̄ in the statistics chapters of other courses.
  Organizer: done in the engine, for all courses. The bar now sits clear of the letter, inline and displayed.

- [x] 2026-12-24 · `W.sliderNum`: when a typed number is outside min–max, put the limited value in the box on `change` (when the reader leaves it) · the widget uses the limit but the box keeps the typed number, so in eng-sampling a typed 50 Hz stays on show while the graphs use 20 Hz. It affects every widget with typed values.
  Organizer: done in the engine, for all courses. On leaving the box, a number outside min–max becomes the limit and an empty box goes back to the slider's value. Tried in eng-sampling: a typed 50 becomes 20.
- [x] 2026-12-24 · FACTS.md and P15 outcome 7 said "four ethical principles" (from the P15 Writer) · the statement was revised in February 2026.
  Organizer: checked in the published PDF: five principles, as eng.safety teaches. FACTS.md and P15.md corrected; one wording slip ("lift eyes") fixed in eng.safety.

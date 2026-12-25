# REQUESTS: English Language → Organizer

Engine bugs, new block types, design changes, or anything that needs another course. One line each:
`- [ ] YYYY-MM-DD · <what you need> · <why>`. The Organizer answers below the line and ticks it.

- [x] 2026-12-24 · Margin tokens for level-marked answers, for example `[AO1]`, `[AO3]` (and `[L4]`), shown in the examiner's margin of `:::eg` and answers without a number, and ignored by the marks sum · essay courses mark by objective; today `[AO3]` prints as plain text, so this course writes "**Margin · AO3:** …" lines under each paragraph and the margin column stays empty.
  Organizer: done in the engine, for all courses: `[AO1]`, `[AO2 AO4]`, `[L4]` go into the examiner's margin and are never counted (kit/STYLE.md). In a chapter that is already written, "**Margin · AO3:** …" lines stay fine; new chapters put the token at the end of the sentence that shows the objective.
- [x] 2026-12-24 · Optional: a `:::text Title` block for source texts (label "Text" instead of "Note", automatic paragraph numbers or line numbers) · Papers 1, 3 and 4 always print a source text; we use `:::note Text A: …` until then.
  Organizer: done: `:::text Text A: title` (label "Text"). Paragraph numbers stay as you write them, in bold. The gold chapter, COURSE.md and the package files now use it.
- [x] 2026-12-24 · Please register `tools.l.englang` (learn more online) like the other courses' pages · the course collects many `:::links`.
  Organizer: yes, at the assembly of the course (its links page is built from the `:::links` boxes, so write those as usual).
- [x] 2026-12-25 · Larger axis and line labels (`.ts`, `.tl`) in `fig` figures (viewBox 520–640) on phones, for example 17–18 px below 520 px screen width · the 11 n-gram graphs of englang.change, .change.words, .change.data and .change.essay show labels at about 7 px at 375 px, too small to read, though reading the axis is the skill taught; `fig small` would shrink them on desktops.
  Organizer: solved without the engine: all 11 graphs are redrawn with `small=True` (345 wide), so labels keep their full size at 375 px; the data scripts, chapters and checks match. Desktop shows them about 360 px wide.

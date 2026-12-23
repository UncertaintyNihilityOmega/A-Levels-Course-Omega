# REQUESTS: Engineering → Organizer

Engine bugs, new block types, design changes, or anything that needs another course. One line each:
`- [ ] YYYY-MM-DD · <what you need> · <why>`. The Organizer answers below the line and ticks it.

- [x] 2026-12-23 · Confirm the site copes with `"papers"` S1–S4 in course.json, which here are topic areas (this course has no board papers) · `:::progress S1` in eng.overview uses them; if the site prints the word "Paper", it should print the title only.
  Organizer: it works. `:::progress S1` prints the area's title only, and the practice page lists the areas by title. Never use `:::progress` without an id here: that one is headed "All papers".
- [x] 2026-12-23 · `check` could report a widget div with two `data-w` attributes as an error · the browser silently drops the second one; the present message ("widget "4" is not built yet") hides the cause.
  Organizer: done. `check` now fails on a widget div with two `data-w` attributes and says why. Kit re-synced.


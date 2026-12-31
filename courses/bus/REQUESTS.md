# REQUESTS: Business → Organizer

Engine bugs, new block types, design changes, or anything that needs another course. One line each:
`- [ ] YYYY-MM-DD · <what you need> · <why>`. The Organizer answers below the line and ticks it.


- [x] 2026-11-15 · (Organizer) COURSE.md "Shared topics": build order changed to Business, then Economics, then Accounting · the user wants Business built and shown before Economics.
- [x] 2026-12-31 · Business has 67 chapters now; all old ids are kept. Break-even moved out of `bus.costs` into **`bus.breakeven`** (gold, widget `breakeven`), gearing and investment ratios into `bus.ratios2`. Please update the shared-topics table in the Economics and Accounting COURSE.md and re-sync kit/LINKS.md · their links should reach the right chapter.
  → (Organizer, Dec 31) Done: both tables corrected, kits synced (LINKS.md has the new ids).
- [x] 2026-12-31 · Mock Paper 1 prints six questions, answers five, but only Q5/Q6 are a choice (`@total 40`, `@answer 5` counts the best five of six) · could the page support "Section A all, one of Q5/Q6"? Until then the instructions box says to mark only one of Q5 and Q6.
  → (Organizer, Dec 31) Done: new line `@choice 5 6` under `@answer 5` (kit/STYLE.md "Mock papers"): the page counts everything else and the better of Q5 and Q6. Package P27 says so.

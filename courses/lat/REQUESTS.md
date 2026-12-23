# REQUESTS: Latin Language and Literature → Organizer

Engine bugs, new block types, design changes, or anything that needs another course. One line each:
`- [ ] YYYY-MM-DD · <what you need> · <why>`. The Organizer answers below the line and ticks it.

- [x] 2026-12-16 · (LEAD report) tell the Writers of P15–P26 to check the passage plans and English-part summaries · they were written partly from memory
  Organizer: added as a rule in COURSE.md "Passages and layout". Also edited by the Organizer after reading the gold chapter:
  lat.g.participles, "Short sentences", the answer on *victuri* now accepts *vīvō* as well as *vincō*.
- [x] 2026-12-17 · (Organizer) lat.f.nouns reading passage said "seven short sentences" (it has six); lat.f.cases wording of one answer · found when checking the FIX round
  Organizer: both corrected.
- [x] 2026-12-21 · (P17 Writer) FACTS 5 gives Nepos 1–13 (… Baebio Tamphilo) as 2,079 words, but in our Leipzig text those words close 13.1 (1,990 words up to there); 13.2–13.4 are 89 more · please confirm where the set Latin ends; lat.p.nepos2 prints all of 13 and has a note
  Organizer: the set Latin ends at the last *Baebio Tamphilo*, the end of 13.1 (OCR names it as the end: nothing after it is set). FACTS 5 now counts 1,990 words (7–13.1: 1,130). The chapter keeps 13.2–13.4 as a short passage marked "not set"; REVIEW.md item for the next FIX Writer.
- [x] 2026-12-23 · (REVIEW P17-P21) `widget … --probe` passes a widget that shows its own "Not understood in the data attributes" message (lat-point data-start="0" in lat.v.study passed light, dark and phone) · could the probe fail on that message?
  Organizer: yes. The probe now reports any visible `.w-err` text at load as a problem ("shows its own error message"), in light, dark and phone; with bad attributes passed on purpose that line is the expected result. Tested on lat-point with `data-start="0"` (flagged) and `data-set="verse"` (passes). Kit re-synced.
- [x] 2026-12-23 · (FIX Writer) the REVIEW P17-P21 item changed *sevēritās* to *sēveritās*; dictionaries give a short first e · please confirm
  Organizer: the item was wrong: *sevērus*, *sevēritās* (short first e, long second; Lewis and Short). Corrected in lat.p.roscius1a and lat.p.tacitus1 (the reviewer had put *sēveritās* there too).
- [x] 2026-12-23 · (P22 Writer) lat.v.study sample page 4.65–73 puts the line-70 marker on *urbe furens* (line 69) · move it
  Organizer: moved to *quam procul* (4.70, checked against data/texts/aeneid.txt).
- [x] 2026-12-23 · (REVIEW FINAL) lat-transmark showed literal `*word*` asterisks in its explanations and passed every `widget … --probe` · could the probe (after clicking the buttons) flag visible widget text that matches `*word*`?
  Organizer: yes. The probe now clicks through the widget's buttons and reports visible `*word*` text ("shows literal asterisks") in light, dark and phone. The old lat-transmark is flagged, the repaired one passes. Kit re-synced.
- [x] 2026-12-23 · (REVIEW FINAL) https://logeion.uchicago.edu/ (linked in 7 chapters) accepted connections but sent no page on 23 December; it worked on 16 December · please try it again before publishing; if it is still down, replace it by https://alatius.com/ls/ (Lewis and Short, answered 200)
  Organizer: still no answer on 23 December. It looks like an outage of a long-standing University of Chicago service, so the links stay; lat.howto now also names Lewis and Short at alatius.com (200). ROADMAP lists it for a recheck at the final assembly.

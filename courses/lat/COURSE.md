# COURSE: Latin Language and Literature (lat)

> **Starting notes from the Organizer (2026-12-11).** The Specialist's LEAD session rewrites this file into the
> real course plan (CLAUDE.md, LEAD step 5). course.json holds a sketch of 44 chapters: the set-text chapters are
> placeholders to replace from the specification.

## Course
- **Board: OCR A Level Latin (H443)**, four written papers, linear, no coursework. Confirmed Dec 11 2026 only through
  web search results of OCR's pages (ocr.org.uk could not be opened that day), so LEAD checks every line below on the
  specification itself:
  - 01 Unseen Translation: 100 marks, 1 h 45 min, 33%; a prose passage and a verse passage (with scansion of two
    lines); the unseen authors are Livy and Ovid.
  - 02 Prose Composition or Comprehension: 50 marks, 1 h 15 min, 17%; the candidate chooses one.
  - 03 Prose Literature: 75 marks, 2 h, 25%. 04 Verse Literature: 75 marks, 2 h, 25%. Two set texts each, one from
    each group.
- **Set texts:** OCR's advance notice says the fifth cycle is extended to three years and is examined in 2027, 2028 and
  2029. Third-party sites still say two years, and the titles came back garbled in search: take the list, the line
  numbers and what is read in English **only from the current issue of the specification** (the AS specification,
  H043, was at version 2.1, July 2026, so H443 probably has a 2026 issue too). Never mix up the AS, A Level and GCSE
  lists. Put the years in course.json `"years"`.
- Find out from OCR whether any other board offers A Level Latin now, and whether AS Latin (H043) is being withdrawn
  (third parties say the last AS exam is June 2028), before either is stated on a page.
- Real papers (LEAD step 3): OCR publishes H443 question papers, mark schemes and examiners' reports. Read one recent
  series of all four and record what each prints and allows. If a paper differs from the specification, the paper wins.
- Set texts change: the method chapters (how to study a prose or verse text, style, essay) must stay useful when the
  list changes, and each set-text chapter names the exam years it serves.

## Who it is for
- "Zero to A*": a student who may never have studied Latin. The Foundations group brings a beginner to the level the
  A Level assumes; it is short but complete and links forward.
- The guide is written in **English** (British spelling). Every Latin example has an English translation at first use.

## Rules for this course
- Essay course in the linter (`engine/lint.js` ESSAY): no `[M1]` marks. Worked examples are model translations and
  answers marked against the real mark schemes, saying why each mark is given or lost.
- `checks/<id>.py`: check what can be checked: every declension and conjugation table against a rule, agreement and
  principal parts the chapter states, scansion (the syllable and foot count of every scanned line), dates, word counts.
- **Copyright:** the Latin authors are in the public domain, so short passages may be printed, each with its reference
  and checked word for word against a reliable edition (The Latin Library, Perseus). Modern translations, notes and
  OCR's adapted passages are in copyright: write our own translations and label them as ours. Never invent a line and
  give it to a Roman author; a made-up practice sentence is labelled as ours.
- Macrons: decide one policy in LEAD (for example macrons in grammar tables and scansion, none in exam-style
  passages, as the real papers print them) and keep to it. Use i/u/v as the real papers do.
- Links to Italian (`ita`) are welcome where Latin explains an Italian word or form, and the other way round.
- `:::board` boxes: at most one other board and one difference you are sure of, or none.

## Exam readiness
- A guide per paper, mixed practice, and one mock for each of the four written papers in the real time, marks and
  question style.

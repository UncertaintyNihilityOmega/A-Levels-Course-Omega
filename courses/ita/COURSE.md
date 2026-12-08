# COURSE: Italian Language and Literature (ita)

> **Starting notes from the Organizer (2026-12-08).** The Specialist's LEAD session rewrites this file into the
> real course plan (CLAUDE.md, LEAD step 5). course.json holds a sketch of 48 chapters: Theme 3, Theme 4 and the
> set works are placeholders to replace from the specification.

## Course
- **Board: Pearson Edexcel GCE A Level Italian (9IN0)**, first teaching 2017, linear (all exams at the end; the AS
  is a separate qualification, 8IN0, covering Themes 1 and 2). Cambridge International has no AS or A Level Italian
  (its Pre-U Italian 9783 ended with the 2023 re-sits); AQA withdrew A Level Italian. 9IN0 is the A Level Italian
  that students can take now, in the UK and at Pearson centres abroad.
- Specification: find the current issue on qualifications.pearson.com (A Level Italian 2017) and put its URL in
  course.json `"syllabus"`; `"years"` = the exam years it covers (it has no end date yet: write e.g. "2018 onwards"
  only if the kit accepts it, else the years the current issue names).
- Real papers (LEAD step 3): Pearson publishes 9IN0 papers and mark schemes (June 2024 and June 2025 are public on
  qualifications.pearson.com, e.g. `.../A-Level/Italian/2017/Exam-materials/9in0-01-que-20250614.pdf`). Record from
  the June 2025 papers: time, marks, sections, question types, what is allowed (dictionaries are not), how the
  listening is given (students control the recording on Paper 1), the speaking test's timings and the stimulus
  cards. Where the specification issue and a paper differ, the paper wins; note it.
- The list of **prescribed literary works and films** (specification appendix) decides the set-work chapters:
  Paper 2 asks for two works, either two literary works or one literary work and one film (never two films). Write
  a full chapter for the works most centres choose (examiners' reports: Ammaniti, *Io non ho paura*, is the most
  popular novel) and at least one film, and a short guide to every other work and film on the list.

## Who it is for
- "Zero to A*": a student who may start from GCSE level or below. The Foundations group brings a beginner to the
  level the A Level assumes; it is short but complete and links forward.
- The guide is written in **English**. Italian appears in examples, model answers and vocabulary, always with an
  English translation at first use. Model answers for Papers 2 and 3 are in Italian, as the exam requires, with a
  short English commentary on what earns the marks.

## Rules for this course
- Essay course in the linter (`engine/lint.js` ESSAY): no `[M1]` marks. Worked examples are model answers marked
  against the real mark-scheme grids (AO1–AO4 as 9IN0 defines them), with the band each answer reaches and why.
- `checks/<id>.py`: check what can be checked: verb tables and agreement rules the chapter states (e.g. every
  conjugation table against a rule), numbers and dates in theme chapters (statistics from ISTAT, Eurostat or
  government sources, with the year), word counts of model answers against any limit the paper sets.
- **Copyright:** never reproduce passages of the set works or films beyond a short quotation (one line, cited with
  chapter or scene). Summaries, analysis, character and theme notes are the student's tools; quotations to learn
  are short. Never invent a quotation: check every one against a reliable source or leave it out.
- Theme chapters: current facts about Italy, dated and sourced (e.g. ISTAT birth rate 2024), the key vocabulary
  (Italian, English), opinions and debates, and model spoken and written answers.
- Listening: the site has no recordings. A widget may read Italian text aloud with the browser's speech synthesis
  (`speechSynthesis`, an `it-IT` voice); it must show the transcript, work without a voice (text only), and say
  that a real exam uses recorded native speakers. Point students to free real audio (RAI, podcasts) in `:::links`.
- Accents: Italian spelling exactly (è, é, perché, più, città). British English spelling in the English text.
- `:::board` boxes: at most one other board and one difference you are sure of, or none (e.g. the Edexcel AS
  8IN0 covers Themes 1 and 2 only).

## Exam readiness
- A guide per paper (Paper 1, Paper 2, Paper 3), mixed practice, and one mock per written paper (Paper 1, Paper 2)
  in the real time, marks and question style. Paper 1's listening section is given as transcripts read by the
  widget or printed, with a note. Paper 3 (speaking) gets practice cards and model answers, not a mock.

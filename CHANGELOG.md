# Changelog

Versions: the guide is a snapshot (0.x, notes in this file only) until every course is built. GitHub Releases start
at v1 and go up in whole numbers (v1, v2, …).

Planned snapshots:
- 0.8.0: Business, Economics, Accounting and "Other A Levels at a glance" complete.
- 0.9.0: the English courses, Information Technology, Marine Science, Physical Education and Environmental Management
  complete.

## Unreleased
- Engineering: new sections so that every point of the Eduqas Electronics and OCR Design Engineering (H404) specifications is
  taught: safety law, feasibility studies, system design, designers and movements, projectiles, design for manufacture,
  eco-materials, testing products, multiplexers, tone controls, phase control and more.
- English Language (Cambridge International 9093, exams 2027–2028) complete: 56 chapters (how English works, from word classes to
  discourse; analysing texts; directed and creative writing; language change; child language acquisition; English in the world;
  language and the self; a guide per paper, mixed practice, four mock papers, and a guide to the new papers from 2029),
  with widgets for annotating texts, transcripts, the sounds of English and language data, and an "English Language:
  learn more online" page in the Toolbox.
- Home page: the names of the six steps no longer run into each other at medium window widths.
- Quizzes: the options now come in a new order each time (in Italian and Biology the right answer was almost always the first one).
  Questions whose explanation mentions "the first option" or "the last option" keep their order, also on the practice page.
- Mock papers with a choice between certain questions (English Language Paper 2, Latin Papers 3 and 4): the self-marking now counts only
  the best answer of each choice, as the real paper does.

## 0.7.0 (2026-12-24)
- Engineering complete: 53 chapters, from A Level Maths and Physics to first-year degree level (structures and
  materials, machines, thermofluids, electronics, control, design and making), 24 widgets, guides to the ESAT, OCR H404
  and Eduqas Electronics papers, seven mock papers (three ESAT modules, both H404 papers, both Eduqas components), and an
  "Engineering: learn more online" page in the Toolbox.
- New logo: the end of a log, "AΩ" in dark green Caudex on a white face with tree rings (app icons, favicon, top bar).
- Settings page (last in the sidebar): theme, text size, course colours, background and highlighter colours, return
  to default; export, import and clear progress; protect stored data; offline downloads (everything, core pages only,
  or chosen courses), with a notice when the offline copy is ready or updated.
- Settings: reading font (serif Literata or sans serif Atkinson Hyperlegible) and animations (follow the device, or
  off: no transitions, no drawn-in roadmap, widgets stay still).
- Further Mathematics (9231) complete, inside the Maths course: 50 chapters (Further Pure 1 and 2, Further
  Mechanics, Further Probability and Statistics, a guide per paper, pure and applied mixed practice and four mock
  papers); its links are on the "Maths: learn more online" page.
- Computer Science (9618) complete: 49 chapters (AS and A Level theory, Python and pseudocode, a guide per paper,
  mixed practice and four mock papers), 16 widgets, and a "Computer Science: learn more online" page in the Toolbox.
- Italian Language and Literature (Pearson Edexcel 9IN0) complete: 57 chapters (foundations for a complete beginner,
  grammar, the four themes, translation and essay skills, guides to the fourteen set works and films, the two speaking
  tasks, a guide per paper, mixed practice and two mock papers), 6 widgets (listening, speaking cards, marking grids,
  translation marking, verbs, timeline), and an "Italian: learn more online" page in the Toolbox.
- Latin Language and Literature (OCR H443, exams 2027–2029) complete: 78 chapters (foundations for a complete
  beginner, grammar, unseen translation, scansion, comprehension and prose composition, the prose and verse set texts of
  all four groups, a guide per paper, mixed practice and four mock papers), 7 widgets (endings, verbs, clauses, scansion, timeline,
  translation marking, the 15-mark point), and a "Latin: learn more online" page in the Toolbox.
- One course = one A Level: Further Mathematics is a course of its own (same addresses; saved progress stays), with its
  own formula sheet and links page. The planned "Sciences and Technology" is now four courses (Information Technology,
  Marine Science, Physical Education, and Environmental Management, an AS Level), and English is two (English Language,
  Literature in English), each with an About page. "Other subjects" is now the guide section "Other A Levels at a glance".
- Faster loading: each chapter is its own file and search has its own index, so opening a chapter no longer loads
  its whole course and searching no longer loads every chapter (a History chapter: 0.7 s, was 2.2 s; first search:
  1.8 s, was 16.8 s).
- Findable pages: every chapter is also a plain web page (`p/<chapter>.html`) that search engines can read, with a
  sitemap; links shared in a chat show the title, a description and the icon.
- "Found a mistake on this page? Report it on GitHub" under every chapter (the page and build date are filled in).
- Engine self-test (41 checks) runs before every build on GitHub.
- Phone reading: an "On this page" button opens the chapter's sections in a sheet; a thin line under the top bar
  shows how far through the chapter you are; the guide remembers your section, so Home and the chapter take you back.
- Re-tests: a chapter you mark as learned brings its quiz questions back 1, 3, 7 and 21 days later on
  "What to revise next" (and a reminder on Home).
- Search shows results from the course you are reading first, then the others as they arrive; on a phone the
  results use the full width of the screen.
- Kit check: a note when a practice question reuses a worked example's numbers.
- Maths: the bar over a letter (the mean x̄, the centroid ȳ) can be seen; it was drawn on top of the letter.
- "Spot the error": each numbered line of working stands on its own line (205 chapters ran them together).
- Glossary: the letter links cover every letter (they stopped at E, the end of the first 600 terms).
- Whole-site check (`engine/sitecheck.js`) and a warning for dated facts that have passed; two dead links fixed.
- The guide is now called "Zero to A* Ω" (page titles, the installed app, shared links; file names and the progress
  backup keep the plain name `zero-to-a-star`).
- Sidebar: Business comes before Economics; lines separate the guide, the sciences, the business subjects, the
  humanities and the tools.
- Fixed: the Graph plotter and the Periodic table showed "being built" since chapters became separate files (a
  Toolbox page did not load the course file that holds its tool).
- Top bar and Home heading: the name is a hand-drawn wordmark, "ZERO TO A* Ω" in storybook capitals cut from the logo's wood (white
  with green rings in dark-green bark; the star and Ω in crimson).
- Settings: your own picture as the icon in the top bar and on the browser tab; sections in boxes; "On this page"
  (the list at the side, or the round button on a phone) lists the sections.
- Widgets with typed values: a number outside the allowed range becomes the nearest limit when you leave the box, so the
  box always shows the value the widget uses.


## 0.6.0 (2026-11-13)
- Biology complete: 64 chapters (Cambridge 9700), 17 widgets, five mock papers, links page; read through by a beginner Reader.
- History complete: 96 chapters (Cambridge 9489, 2027–2029; replaces Psychology, now a summary under Other subjects),
  Connections boxes, four mock papers, links page.
- Installable web app: manifest, icons and an offline service worker (add to home screen on iPhone, Android, Mac, PC);
  build and kit tools run on macOS.
- Accessibility pass to WCAG 2.2 AA: keyboard use of every page and widget, screen-reader labels for figures, widgets
  and maths, contrast in light and dark, focus outlines, text zoom to 200%, reduced motion.
- Mathematics and Physics read through by a beginner Reader: 169 and 109 items fixed (methods taught at first use,
  skipped steps shown, wrong lab steps and numbers corrected; Physics paper guides state the real front-page
  instructions; the Mathematics normal table checked against the real MF19).
- Phones: larger plot labels, table headings wrap, light theme keeps native controls light on a dark-mode device.
- Licence: content CC BY 4.0, code MIT, credit to UncertaintyNihilityOmega (was the Unlicense).
- About pages sit in each unbuilt course's own sidebar section until its first chapter is written.
- Home page and README: written by Claude, can make mistakes; report them as GitHub issues.

## 0.5.0 (2026-10-24)
- Chemistry complete: 49 chapters (Cambridge 9701), 23 widgets, five mock papers; read through by a beginner Reader.
- About pages for every course still to be built, linked from the home page.
- GitHub Pages: every push to `main` checks, builds and publishes the site.
- Checks: false-charge `\ce{}` fragments flagged; multiple-choice option format; mock marks clamped to the maximum.
- Exam facts: Cambridge science papers print the Periodic Table and important values only (no Data booklet).

## 0.4.0 (2026-10-15)
- Physics complete: 39 chapters (Cambridge 9702), five mock papers.
- "What to revise next" page; READER step; syllabus years on home cards; verified `:::links` in every topic chapter.

## 0.3.0 (2026-10-13)
- Mathematics complete: 62 chapters (Cambridge 9709).
- Mock papers with clock and self-marking, practice by paper, checklists and progress, hints, proofs.
- Phone-width checks; long inline maths wraps.

## 0.2.0 (2026-10-03)
- Restructure into core pages and per-course folders with their own kits; new engine (chunks, plots, formula sheets).
- "Marked script" design: examiner's margin, chalkboard dark mode, embedded fonts, fully offline.

## 0.1.0 (2026-10-01)
- First engine, Start Here, Roadmap, first widgets and Mathematics drafts.

# ROADMAP: build queue and current state

## Now
- Automatic runs: **the schedule is off** (seen disabled in the app on Dec 24, 06:50 UTC; that day's run was started by hand).
  Runs start only when the user presses "Run now" or switches it on. App scheduled task `zta-agent-run` (every 2 hours, Auto
  mode; prompt in `~/.claude/scheduled-tasks/zta-agent-run/SKILL.md`), fresh Organizer session per run, lock `.run/run.lock`.
- Now: queue item 19, English Language (`englang`, Cambridge 9093, exams 2027–2028; 56 chapters, 24 packages, gold chapter
  `englang.analysis`; the 2029 syllabus has its own chapter): P1–P9 written Dec 24 (foundations, Paper 1, Paper 2; 22 chapters).
  P1–P8 reviewed and fixed, no open items. **Next: Writers on P10 and P11** (A Level theory starts), then P12, then the review
  of P9–P12 (P9: judge the models, level paragraphs, marks and widget set `commentary1`; Tab through its two writing desks).
- Run of Dec 25 (started 07:36 on this PC): P10 and P11 being written. The user is here: the preview server may be used, and the
  usage gate does not hold agents back in this run (the user resets the limits when they are near 100%).
- English Language Writers: the prompt is the shared brief `courses/englang/scratch/WRITER-BRIEF.md` (git-ignored; if missing,
  use the templates of AGENT-RUN.md) plus a few notes on the package. They check theory facts at a good source first
  (FACTS.md "Not verified", and any date there without a source). After this course: Literature in English (`englit`).
- Writers came out 15–25% under the package's word estimate until the prompt asked them to go through every outcome and
  every "Cover", "Pitfalls" and "Examples" point before `done`: keep that paragraph in the Writer prompts.
- Writers see widgets borrowed from other courses only as placeholders: after each package the Organizer tries them on the
  full site.
- A review with the preview server found dead or wrong controls that every headless probe had passed (P10–P14: a Play button
  that did nothing). When the user allows the server, use it for reviews; else have every button pressed by script.
- The kit allows 8 packages past the last review: a Writer launched beyond that stops at `claim`.
- Usage gate: AGENT-RUN.md "Usage gate" (points per kind of agent); user rule, confirmed Dec 24 for all runs: keep launching
  agents as long as the run does not hit the 100% wall (5-hour and weekly); do not leave the week's usage unused.
- Name: "Zero to A* Ω" (titles, installed app, shared links). Top bar and Home heading: the hand-drawn wordmark "Log end"
  (`engine/wordmark.py --shell` writes it into shell.html; colours in style.css `.wm-*`).
- Site check, Nov 15 (every page opened in the app at phone width, every built file and every external link
  checked): no script errors, no broken internal links. Left as they are:
  - widgets `breakeven` and `npv` on `tools.calc` show "being built" until Business and Accounting write them;
  - `https://www.nelsonmandela.org/` answered 526 (its server's certificate) on Nov 15; it is linked from
    hist.d.safrica.1–3: check it again at the final assembly and replace it if it is still down.
- Links to check again at the final assembly: `https://logeion.uchicago.edu/` (7 Latin chapters and the resources page)
  did not answer on Dec 23. If it is still down, use `https://alatius.com/ls/` (Lewis and Short).
- Per-course numbers: `node engine/status.js` (it also lists dated facts in core pages that are now in the past).

## Rules
- Work down the queue with automatic agent runs (AGENT-RUN.md "Automatic runs"): a scheduled task (every 2 hours) starts a
  fresh Organizer session; 1 Opus Specialist + up to 2 Sonnet Writers, one course at a time, guard on that course.
- After each step: check, commit, push, update "Now".
- **The queue holds unfinished items only.** At the end of every run: move each finished queue item to "Done" (one
  line: its number, what it is, the date), delete finished lines from "Now", and put anything only the user can do
  under "For the user" (never in the queue). Queue numbers never change (commits and docs refer to them).
- **"Done" covers the current snapshot only.** It lists what was finished since the last CHANGELOG.md version, as
  short lines (queue number, date, decisions left out on purpose, user checks); what readers notice goes under
  "Unreleased" in CHANGELOG.md. When a snapshot is cut (its version heading written in CHANGELOG.md), empty "Done".
- A course ends with: REVIEW FINAL, the assembly session (ORGANIZER.md), guard off, preview stopped.
- A run stopped by a usage limit leaves a stale lock; the next scheduled session checkpoints and continues.
- From 2027 `status.js` warns about syllabuses in their last exam year (math, phys, chem and bio end in 2027): plan
  update passes for the new syllabuses then.
- User tasks ("For the user") are written as numbered steps: where to go, what to click or type, what should appear.
- Versions: 0.x snapshots are notes in CHANGELOG.md only (0.7.0 = Computer Science and Engineering; 0.8.0 = Business,
  Economics, Accounting and Other A Levels at a glance; 0.9.0 = the English courses, Information Technology, Marine
  Science, Physical Education and Environmental Management). GitHub Releases start at v1 and go up in whole numbers.

## Queue
**Course rule (user, Dec 24): every course is one A Level of its own; a subject with no A Level gets a course that prepares
students for the real exams closest to it (Engineering: H404, Eduqas Electronics, ESAT).** Not one A Level = split it.
Order of work (user, Dec 24): 19, then 12, 18, 13, 14, 15, 16.
12. **Business** (`bus`), then **Economics** (`econ`), then **Accounting** (`acc`): shared-topic owners in their COURSE.md
   (Business pages that use an Economics widget or link show a placeholder or plain text until Economics is written).
13. **Other A Levels at a glance** (`other`; a guide section, not a course): 15 short summaries, including Psychology
   (`other.psychology`).
14. Final assembly: whole-site check, link check of every `:::links` URL, phone pass.
15. **Dated facts for 2028 entry** (Organizer, core pages): when UCAS and the test providers publish the 2028-entry
   dates (spring 2027), renew the deadlines and test sittings that `node engine/status.js` lists as past, in
   FACTS.md and the core pages.
18. **Information Technology** (`it`, 9626), then **Marine Science** (`marine`, 9693), **Physical Education** (`pe`, 9396) and
   **Environmental Management** (`envm`, 8291, AS only): four separate courses.
19. **English Language** (`englang`, 9093), then **Literature in English** (`englit`, 9695): two separate courses.
16. **Fact-check upgrades** (Organizer, engine; from the Nov 15 look at the system):
   - each course's paper facts (time, marks, number of questions) in `course.json` `papers`, and a check that every
     mock's `@time` and `@total` match them (now compared by hand at REVIEW FINAL);
   - root FACTS.md keeps only facts shared by several courses; a course's own paper facts live in its FACTS.md alone
     (the root file has no line for 9618 or 9489, so the "update both copies" rule is already broken);
   - a `check` note when an expected number in `checks/<id>.py` is no longer in the chapter (a FIX changed the text
     but not the check; measured Nov 15: 94–97% of expected numbers are found, the rest are format differences).

## Done
Since 0.7.0 (Dec 24 2026). Earlier work: CHANGELOG.md, and git for the decisions behind it.
- Engineering, second round (Dec 24): checked against the Eduqas Electronics and OCR H404 specifications; every missing point
  is taught (25 items), reviewed and published.

## For the user
Things only you can do. None of them stops the automatic runs.
- **Free usage-limit reset (holiday gift): use it before Dec 25, 10:59 AM your time.** It clears the 5-hour **and** the
  weekly limit, once (Anthropic's help page), so it gives the most when the weekly limit is nearly full.
  1. The time is right: on Dec 24, 23:05 your time, the weekly limit was at 90% and the 5-hour limit at 93%.
  2. Use the reset now, or at the latest on Dec 25 before 10:59 AM: an unused reset is lost. In the Claude app: Settings → Usage.
  3. Both limits should then show about 0%. The usual reset times stay the same.
  4. Then press "Run now" on the task `zta-agent-run` (or tell the Organizer) so that the next packages start.
- **Google sitemap: wait, then look again.** The sitemap is published and valid (382 pages). "Couldn't fetch" is what
  Search Console usually shows for the first days of a new site.
  1. In 3 to 7 days open Google Search Console → Sitemaps.
  2. The status should read "Success" with about 382 discovered pages ("videos 0" is correct: the site has none).
  3. If it still says "Couldn't fetch": remove the sitemap (⋮ → Remove sitemap), then add it again as the full address
     `https://uncertaintynihilityomega.github.io/A-Levels-Course-Omega/sitemap.xml`. If that fails too, tell the Organizer.
- **Default colours of the courses and sidebar sections.**
  1. Try colours first: open the guide → Settings → "Course and section colours". A colour changes at once, on your
     device only. Look at a chapter, the sidebar and a figure, in paper and in chalkboard mode.
  2. To make a colour the default for everyone, open `engine/style.css`. Lines 36–50 (inside the first `:root {`) hold
     the paper-mode colours: `--c-math: #3442B4;` is the main colour of Mathematics, `--c2-math` its second colour in
     figures. The ids: start, road, math, phys, chem, bio, eng, bus, econ, acc, other, cs, hist, tools, practice.
  3. The chalkboard colours are the same names, written twice (lines 61–68 and 77–84): change both copies the same way.
  4. Save, run `node engine/build.js`, open `site/index.html` and look.
  5. Tell the Organizer "check the colours". It measures every colour against the page in both modes (text needs a
     contrast of 4.5 to 1), and for any that fail it proposes the nearest colour that passes and tells you which.
  6. Only then are the colours committed and published.

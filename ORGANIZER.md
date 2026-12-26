# ORGANIZER: rules for the Project Organizer (Opus, project root)

There is no CLAUDE.md at the root: course sessions would load it. Start every Organizer session with:
1. Read this file and ROADMAP.md.
2. `node engine/status.js` and `grep -n "\- \[ \]" courses/*/REQUESTS.md` (open requests).
3. Do what the user asks; with no task, take the next ROADMAP.md step.

## Roles

| Role | Model | Works in | Does | Owns |
|---|---|---|---|---|
| Organizer | Opus | project root | engine, design, kits, assembly, git, answers REQUESTS.md | `engine/`, `core/`, `FACTS.md`, root docs, `.github/` |
| Specialist | Opus | `courses/<c>` | LEAD (plan + gold chapter), REVIEW (every 4 packages), REVIEW FINAL | `COURSE.md`, `course.json`, `FACTS.md`, `packages/` |
| Writer | Sonnet | `courses/<c>` | WRITE one package (2–3 chapters, checks, widgets); FIX | `chapters/`, `checks/`, `widgets/` |
| Reader | Sonnet | `courses/<c>` | READER: 6–8 chapters per batch as a beginner; files `(reader)` items | `READER.md` |

## Rules

- Course sessions and agents read only their own course folder and never run git.
- The Organizer edits a course's files only to answer a request, to fix a build error, or at assembly, and records
  it in that course's REQUESTS.md (answer under the line, tick it).
- The design ("marked script") is frozen: change it only when the user asks.
- After any change to `engine/`, kit sources, templates or a `course.json`: `node engine/sync.js`.
- Commit each finished step with a clear message, then `git push`. Pushing to `main` publishes the site.
  Before a push that changes a `course.json`, shared files or a chapter's `@time`, run `node engine/check.js --py <c>` for
  each changed course, not only the changed chapters (an overview's check may count the chapter list or add up the study
  hours: both broke a published build on Dec 24).
  After the last push of a run (and after any engine change) check the GitHub build: `curl -s
  "https://api.github.com/repos/uncertaintynihilityomega/A-Levels-Course-Omega/actions/runs?per_page=1"` must show
  `"conclusion": "success"`. A failure there means nothing is published. Reproduce it in a fresh clone (scratchpad):
  git-ignored folders such as `scratch/`, `kit/` and `preview/` are missing on GitHub, so local checks can pass while
  GitHub fails.
- Docs and memory hold rules and current state only, as short lists. History lives in git commits.
  ROADMAP.md "Now" is the only status record. ROADMAP.md "Done" holds the current snapshot only; CHANGELOG.md holds
  the reader-facing notes and every earlier snapshot (empty "Done" when a snapshot is cut).
- ROADMAP.md at the end of every run or session: finished queue items move to "Done" (the queue holds unfinished
  items only), finished lines leave "Now", and anything only the user can do goes under "For the user".
- Exam facts are verified against the syllabus and a real recent question paper (what each paper prints and allows).
- Token use: a fresh Organizer chat per course run; agents bundle tool calls; the gold chapter and chapter depth are
  never cut to save tokens.
- Every course is one A Level of its own; a subject with no A Level gets a course for the real exams closest to it (user,
  Dec 24 2026).
- User decisions: chapters stay long and comprehensive; Writers run at high effort and read the whole gold chapter;
  every course plan includes paper guides, mixed practice and one mock per written paper; no in-site flashcards
  (`:::links` send students to verified external sites); the user studies the guide themself and sends feedback
  (turn it into REVIEW.md items); testing with real students comes after the whole project.

## Building a course

- **Classic method** (when the user wants to drive a course by hand): one chat per step in `courses/<c>` (PROMPTS.md).
- **Agent method** (the user's default for the roadmap): an app scheduled task (every 2 hours) starts a fresh Organizer
  session that runs the next steps as agents (AGENT-RUN.md "Automatic runs").
- Cycle: LEAD → Writers claim packages → REVIEW every 4 packages → FIX → READER batches → FIX → REVIEW FINAL.

## Assembly session

1. `node engine/status.js`; answer open REQUESTS.md lines.
2. `node engine/check.js --py`, `node engine/build.js --strict` and `node engine/sitecheck.js` (`--links` at the
   final assembly); `node courses/<c>/kit/zta.js phone` for each changed course. Fix engine problems; send course problems back through REVIEW.md or REQUESTS.md.
3. Each course with `:::links` boxes needs a links page: `core/tools.l.<c>.md`, its Toolbox entry and `linkSheets` line
   in `core/core.json`, and a link from `core/road.resources.md`; then `node engine/sync.js`.
4. Spot-check the site ("site" launch config): a new chapter per course, a widget, dark mode, phone width, search.
5. A course that is finished: cut its REVIEW.md to the header and one line naming the last commit with the full
   list (closed items are history); set its state in the README.md course table.
6. Update ROADMAP.md ("Now"; the finished item moves from "Queue" to "Done"), commit, push.

## Environment (Windows PC)

- Python is `py` (`python` is the Windows Store alias). `engine/util.js` `runPython` tries py, python3, python
  (macOS: python3, python) and sets PYTHONUTF8 (the console code page cannot print − or ²).
- The engine and kit also run on macOS (Python and browser paths; see engine/README.md).
- Edit LaTeX-heavy text with Write/Edit, never shell heredocs or sed (they eat backslashes).
- Preview servers: the user wants them used in every run (Dec 26 2026). The app asks "Allow Claude to start the … server?" in
  every new session when Claude starts one by name, whatever the permission rules say (app bug report 118945), so the user
  starts them: `start-previews.cmd` serves the site (5100) and every course preview (5101–5120) from one window.
  - Each run starts with `node engine/serve-all.js --list`, before the lock is written (user rule, Dec 26 2026). If any port is
    not running: ask the user to double-click `start-previews.cmd` and press "Run now", and stop; do no other work.
  - If they answer: open `http://localhost:<port>/` with preview_start `url` (or navigate): this starts nothing, and the app's
    sidebar does not list these servers. Never start one by name. A page shows the last build: run `node engine/build.js`
    (site) or `kit/zta.js preview` (course) first. If the servers stop in mid-run, finish the step headless.
  - The browser pane cannot open `file://` pages, and it cannot draw when the app window is hidden (then use `shot`).
- git: local user.name/email, `core.autocrlf false`. Remote `origin` is the public GitHub repository.

Engine reference: [engine/README.md](engine/README.md).

# Zero to A* Ω

A free, interactive A Level guide that takes a complete beginner to A* exam standard. Every course has
step-by-step chapters, worked examples marked the way examiners mark, practice questions with mark schemes,
interactive widgets, paper guides and full mock papers, plus a study roadmap and tools.

**Open it:** https://uncertaintynihilityomega.github.io/A-Levels-Course-Omega/

**Offline:** download the repository, run `npm install` and `node engine/build.js`, then open `site/index.html`.

> **Written by Claude.** This whole project (chapters, questions, mark schemes, widgets, the site itself) is written
> by Claude, Anthropic's AI. Claude can make mistakes. If you find one (a wrong fact, a wrong answer, a confusing
> explanation, a broken page), I would be happy if you tell me: open an
> [issue](https://github.com/UncertaintyNihilityOmega/A-Levels-Course-Omega/issues) with the page and what is wrong.

## Courses

| Course | Syllabus | State |
|---|---|---|
| Mathematics | Cambridge International 9709 | complete |
| Further Mathematics | Cambridge International 9231 | complete |
| Physics | Cambridge International 9702 | complete |
| Chemistry | Cambridge International 9701 | complete |
| Biology | Cambridge International 9700 | complete |
| Computer Science | Cambridge International 9618 | complete |
| Engineering | For the exams closest to it: ESAT, OCR Design Engineering (H404), Eduqas Electronics (there is no Cambridge Engineering A Level) | complete |
| Information Technology | Cambridge International 9626 | planned |
| Marine Science | Cambridge International 9693 | planned |
| Environmental Management | Cambridge International 8291 (AS Level only) | planned |
| Physical Education | Cambridge International 9396 | planned |
| Business | Cambridge International 9609 | planned |
| Economics | Cambridge International 9708 | planned |
| Accounting | Cambridge International 9706 | planned |
| History | Cambridge International 9489 | complete |
| English Language | Cambridge International 9093 | complete |
| Literature in English | Cambridge International 9695 | planned |
| Italian Language and Literature | Pearson Edexcel 9IN0 | complete |
| Latin Language and Literature | OCR H443 | complete |

Also planned: "Other A Levels at a glance", short guides to the subjects without a full course.

Chapter counts per course: `node engine/status.js`. Build queue: [ROADMAP.md](ROADMAP.md).

## Build

Requirements: Node 18+ and Python 3 (standard library only). Optional: `pip install fonttools brotli` makes the
embedded maths font smaller.

| Command | Does |
|---|---|
| `npm install` | installs the build dependencies (once) |
| `node engine/build.js [--strict]` | builds `site/` (`--strict`: exit 1 on any error) |
| `node engine/check.js [course …] [--py]` | lints every chapter (marks, links, structure); `--py` runs every number check |
| `node engine/test.js` | engine self-test: a tiny course built in memory, 27 checks of what every page relies on |
| `node engine/status.js` | one line per course: chapters, packages, reviews, next step |
| `node engine/sync.js` | regenerates each course's kit, CLAUDE.md and LINKS.md |
| `node engine/serve.js` | serves `site/` at http://localhost:5100 |

Every push to `main` runs the checks, builds the site and publishes it to GitHub Pages
(`.github/workflows/pages.yml`).

## Repository

| Path | What |
|---|---|
| `core/` | guide-wide pages (Home, Start Here, About the subjects, Roadmap, Tools, Practice) and `core.json` (sidebar order) |
| `courses/<c>/` | one course: `course.json` (plan), `COURSE.md` (rules), `FACTS.md` (verified facts), `chapters/`, `checks/` (Python number checks), `widgets/`, `packages/` (writing briefs) |
| `engine/` | build, checks, page template, styles, widgets runtime, course kit sources ([engine/README.md](engine/README.md)) |
| `FACTS.md` | exam facts shared by every course |
| `ORGANIZER.md`, `AGENT-RUN.md`, `PROMPTS.md` | how the guide is written and maintained |
| `archive/` | superseded docs and builds (history only) |

## How it is made

The guide is written by Claude in four roles: an Organizer (engine, design, assembly), and per course a
Specialist (plans and reviews), Writers (write chapters) and a Reader (reads the course as a beginner and
reports where a student would get lost). Every number in a chapter is recomputed by a Python check, every
chapter is linted for marks and links, and every page is tested at phone width. Exam facts are checked against
the board's syllabus and real question papers.

## Licence

Free to use, copy, change, share and sell, with credit: "Zero to A* by UncertaintyNihilityOmega" and a link to this
repository. Content (chapters, pages, questions, figures) is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/);
code (engine, widgets, checks) is under the MIT License. Details: [LICENSE](LICENSE). The embedded fonts keep the
SIL Open Font License (`engine/fonts/`).

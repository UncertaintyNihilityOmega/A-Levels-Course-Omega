# COURSE: Business (bus)

Rules for every Writer. Exam facts, mark tariffs, formulae, theory dates and all 357 learning outcomes are in FACTS.md (grep it, never guess).
**Gold chapter: `bus.breakeven`** (and `checks/bus.breakeven.py`): copy its depth, tone, blocks and marking pattern. Your package file has everything else.

## Scope
- **Cambridge International AS & A Level Business 9609**, exams 2026, 2027 and 2028. Papers 1 and 2 (AS), 3 and 4 (A Level). FACTS.md has every detail.
- 67 chapters: 4 to start, 27 AS topics, a case-study guide, 26 A Level topics, then calculations, paper guides, mixed practice and one mock per paper. Every outcome belongs to exactly one
  chapter (FACTS.md, "→"). Teach it there in full; elsewhere recall it in one sentence with a link.
- Readers start from nothing. [Business from zero](#bus.f.basics) and [Numbers for business](#bus.f.numbers) come first; every later chapter assumes only earlier chapters.
- AS chapters use only AS ideas. An A Level idea may be named in an AS chapter only as a link ("later: [Elasticity](#bus.elasticity)").

## Depth and tone
- The user wants **long, comprehensive** chapters. A topic chapter is 6,500–9,500 words with its answers (your package gives the range), foundation chapters 5,000–6,500, guides 4,000–6,000. Over the range?
  Cut repetition, never teaching.
- Warm, plain, exact. Short sentences. Everyday picture first, then the business term, then the exam-quality definition in a `:::def`.
- Every idea is shown in a named business with numbers or details. No list of advantages without the reason and the consequence for that business.
- **Advantages and disadvantages are written as chains**: point → because → so → effect on costs, revenue, profit, cash, people or reputation. Lists of bare bullets earn 1 mark in the exam, so they do not appear here either.
- After each advantage/disadvantage pair, one line on **what it depends on** (size, market, finance, skills, time). That line is the seed of evaluation.
- **One `:::def` per term in the whole course**, in the chapter that owns the outcome (`grep -h "^:::def" chapters/*.md`). Use the syllabus's word first and give the common alternatives once ("inventory, also called stock").

## Businesses in examples (the most important rule)
- **Invent them.** Your package gives each chapter a main business with its numbers. Add small ones as you need. They are plausible, varied in size and trade, and from all over the world (a noodle maker in Hanoi, a bus
  company in Lima). No stereotypes, no joke names, no real brands as the invented business. A business name is used in one chapter only, unless the package says it returns.
- **Numbers agree everywhere in a chapter**: price, cost, staff, dates, percentages. Before `check`, list each business with its numbers and re-read every mention.
- Exam-style tasks and mocks copy Cambridge's way: an invented name with initials ("Lumo Lighting (LL)"), "country A", "city X", money in $. Teaching text may name real countries and cities.
- **Real companies**: only with a checked source you opened and a year, written so that it stays true ("In 2023 …"), at most two in a chapter, never needed to answer a question. If you cannot check it, leave it out. The same
  for statistics about countries. Never invent a quotation, a survey or a figure about anything real.
- Theorists: names, ideas and years from FACTS.md only. No quotation marks around their words.

## Conventions
- Money as text: `$4.50`, `$12,500`, `$2.4m`; never inside `\( … \)`. Commas for thousands (Cambridge prints a space: say so once, in Numbers for business). Negative money and adverse variances in brackets or with a minus: use a minus
  in text (−$3,000) and brackets in financial tables, and say that both mean the same.
- Calculations in words, not symbols: a Markdown table or a line such as "Break-even output = $18,000 ÷ $15 = 1,200 units". Use `\[ … \]` only for a formula in a `:::formula` box: `\[\text{Break-even output} = \frac{\text{fixed costs}}{\text{contribution per unit}}\]`.
  `\text{}` cannot hold `$` or `%` safely: write "× 100" and say "as a percentage" in the text.
- Rounding: money to the cent or whole dollar as the data suggest; percentages and ratios to 1 or 2 decimal places, stated; units always (%, times, days, units, $). Break-even output rounds **up**. Never reuse a rounded number.
- **Formulae exactly as in FACTS.md.** ARR uses average investment. Ratios use the syllabus's names (trade receivables turnover, not debtor days; give the old name once).
- Terms: *revenue* (not turnover, which this syllabus also uses for labour and inventory), *inventory*, *trade receivables*, *trade payables*, *statement of profit or loss*, *statement of financial position*,
  *profit from operations* (operating profit), *employees*. The Boston Matrix, Just in Time (JIT), the 4Ps.
- Dates of invented events: 2024–2028. Do not write about "today".

## Marking pattern (use it in every chapter)
FACTS.md "How each size of question is marked" is the law. In worked examples and answers:
- **Written answers of 1–8 marks**: one token per mark, `[AO1]`, `[AO2]`, `[AO3]`, at the end of the sentence or clause that earns it. The number of each must equal the tariff (8 marks = 2 AO1, 2 AO2, 4 AO3).
  A developed chain has two links, so two `[AO3]`.
- **12 and 20 marks**: the same tokens where each skill is shown (`[AO4]` on every evaluative sentence that earns credit), then a last line in exactly this form:
  `**The mark:** AO1 2 · AO2 2 · AO3 2 · AO4 6 = 12.` and one sentence that says why AO4 reaches that level (context, balance, supported judgement).
- **Calculations**: `[M1]`, `[A1]`, `[B1]`, one per mark; the kit adds them up. Say where the own-figure rule would help.
- Give `[n marks]` in every exam-style question and "(n marks)" in a worked example's title. Real sizes only: 1, 2, 3, 5, 8, 12 (AS); 8, 12, 20 and calculations of 1–4 (A Level).
- **Building an evaluation**, step by step and in this order: the point with its chain; the other side with its chain; the judgement for *this* business; the evidence that decides it (a number from the case); what it depends on or what
  would change it. Never "it depends" alone. Never a judgement that repeats the analysis.
- At least one **12-mark answer per chapter climbs the levels**: the same evaluation written at Level 1, 2 and 3, with a line on what lifts it (AS: from the gold chapter; A Level strategy chapters: one 20-mark question, planned and answered).
- **Model answers sound like a very good 18-year-old and fit the time** (about 1.5 minutes a mark in Paper 3): 3 marks about 40–60 words, 5 marks 80–110, 8 marks 140–240, 12 marks 280–380, 20 marks 550–700. The check script proves it.
- **Put every model answer in a blockquote** (`> …`, a `>` line between paragraphs): the margin shows its tokens and the script measures it. Comments on the marks stay outside it.
- **Weak answer repaired** (`:::eg Spot the error: …`): one numerical slip or one weak written paragraph in each chapter; name the line, the lost marks and the fix.
- Questions ask what Cambridge asks: exactly one or two reasons, a named business, the syllabus's words. Never copy or paraphrase a real question, text or mark scheme.

## What every topic chapter has (order as in the gold chapter)
`:::why` · before you start and warm-up (3 questions from earlier chapters, linked) · sections with `:::def`, `:::key`/`:::formula`, figures or tables, at least 5 `:::eg` (a definition, an explain, a calculation if the topic has one, an analyse,
an evaluate) · spot the error · practice (`:::try`, 6–8 short) · Exam practice ★ to ★★★ (7–9, built round **one short case** printed first in a `:::text` box with bold paragraph numbers, 150–350 words; include every question size of its papers) · Stretch for A* (1–2) · quiz (7+) · `:::checklist`
(one line per learning outcome) · `:::recap` · `:::links` · `Next:`.
- A chapter with no calculation still uses numbers in its cases, and a chapter with a calculation always goes on to what the number means and what the business should do.
- Practice never reuses a worked example's data or business.

## Check scripts
`checks/<id>.py` uses `data/buscheck.py` (read its header and the gold's script). It recomputes every number, asserts that the text contains it (`c.has`), checks the AO tariffs, the "The mark" lines and model-answer
lengths, and lists each business's numbers. A chapter with no calculation still checks tariffs, lengths and its case numbers.

## Figures and widgets
- Figures that teach: break-even charts, product life cycle, inventory control chart, organisation charts, networks, decision trees, matrices. Hand SVG or `:::plot`; generator scripts in data/. No decoration. Default to `fig small` with a viewBox about 350–390 wide (the gold's charts): a 640-wide figure is unreadable on a phone. Read the figure rules in kit/STYLE.md first.
- Widgets, one package each: `bus-marker` (P2), `bus-boston` (P9), `bus-inventory` (P10), `bus-cashflow` (P11), `breakeven` (P12, built), `bus-tree` (P15), `bus-elasticity` and `bus-forecast` (P19),
  `bus-cpa` (P22), `ratios` (P23), `npv` (P24). A later chapter may embed an earlier widget with its own data. `breakeven`, `npv` and `ratios` are also used by other courses and the Toolbox: never rename them or their attributes.

## Shared topics with Economics and Accounting
Business is written first; links to `econ.*` and `acc.*` show as plain text until those courses exist: write them as planned (ids in kit/LINKS.md).

| Topic | Owner | Here |
|---|---|---|
| Demand, supply, equilibrium | econ.demand, econ.prices | `bus.marketing`: what a business needs; link |
| Elasticity (PED, YED) | econ.elasticity | `bus.elasticity`: 9609's own treatment, with **promotional** elasticity and business decisions; link |
| Market structures, competition policy | econ.firms, econ.efficiency | `bus.political`, `bus.external` link |
| Inflation, unemployment, interest and exchange rates, policies | econ.inflation, econ.unemployment, econ.money, econ.exchange, econ.policy | `bus.economy`: the effect on businesses; link |
| Labour markets and wages | econ.labour | `bus.hrm`, `bus.motivators` link |
| Costs, contribution, special orders | **bus.costs** | acc.marginal, econ.costs link here |
| Break-even | **bus.breakeven** (`breakeven`) | acc.marginal embeds the widget |
| Investment appraisal (payback, ARR, NPV) | **bus.investment** (`npv`) | acc.investment embeds it |
| Ratio analysis | **bus.ratios**, **bus.ratios2** (`ratios`) | acc.analysis, acc.analysis2 embed it |
| Financial statements | acc.statements, acc.companies | `bus.accounts`: reading and amending them for decisions; link |
| Budgets and variances | acc.budgets, acc.standard | `bus.budgets`: the AS business angle; link |

Other links that help: `math.s1.data` (averages, charts), `road.commands`, `road.technique`, `tools.calc`, `tools.f.bus`.

## Board boxes
One board, one difference, or none. Sure facts about **AQA A Level Business (7132)** (from its specification): three written papers of 2 hours; multiple choice at the start of Paper 1; it names the 7Ps, the Tannenbaum Schmidt continuum, the
Blake Mouton grid, Hackman and Oldham's job design, Carroll's CSR pyramid, Elkington's triple bottom line, Kaplan and Norton's Balanced Scorecard, Bowman's strategic clock, Greiner's model of growth, Kotter and Schlesinger on resistance
to change, Handy's cultures, Hofstede's national cultures, Lewin's force field analysis, market mapping, total float (not free float). 9609 does not name most of these: they are welcome in an answer, never required.

## Links for `:::links` (use only these; end the block with "Links checked 31 December 2026.")
**practise** · Save My Exams, topic questions for 9609 [paid beyond a few], base `https://www.savemyexams.com/a-level/business/cie/23/topic-questions/` +
`business-and-its-environment/`: `enterprise/` `business-structure/` `size-of-business/` `business-objectives/` `stakeholders-in-a-business/` `external-influences-on-business/` `business-strategy/` ·
`human-resource-management/`: `human-resource-management-hrm/` `motivation/` `management/` `organisational-structure/` `business-communication/` `leadership/` `human-resource-strategy/` ·
`marketing/`: `the-nature-of-marketing/` `market-research/` `the-marketing-mix/` `marketing-analysis/` `marketing-strategy/` ·
`operations-management/`: `the-nature-of-operations/` `inventory-management/` `capacity-utilisation-and-outsourcing/` `location-and-scale/` `quality-management/` `operations-strategy/` ·
`finance-and-accounting/`: `business-finance/` `sources-of-finance/` `forecasting-and-managing-cash-flows/` `costs/` `budgets/` `financial-statements/` `analysing-published-accounts/` `investment-appraisal/`
**read** · tutor2u topic pages (notes and videos, written for UK boards), base `https://www.tutor2u.net/business/topics/` + one of: added-value · entrepreneurship · business-plan · sole-trader · private-limited-company · public-limited-company-plc · franchising · social-enterprise ·
organic-growth · takeover · merger · joint-venture · mission-statement · smart-objectives · corporate-social-responsibility · stakeholder · stakeholder-conflict · workforce-planning · labour-turnover · recruitment · redundancy · trade-union · training · taylor-scientific-management ·
mayo-human-relations-theory · maslow-hierarchy-of-needs · herzberg · piece-rate · job-enrichment · empowerment · leadership-style · market-share · market-segmentation · niche-market · customer-relationship-management-crm · sampling · qualitative-research · product-life-cycle ·
boston-matrix · price-skimming · penetration-pricing · dynamic-pricing · promotional-mix · distribution-channel · batch-production · mass-customisation · productivity · stock-control-chart · just-in-time-jit · supply-chain-management · capacity-utilisation · outsourcing ·
working-capital · sources-of-finance · crowdfunding · cash-flow-forecast · costs · contribution · breakeven-analysis · margin-of-safety · budgeting · variance-analysis · zero-based-budgeting · privatisation · nationalisation · interest-rate · exchange-rate · inflation · fiscal-policy ·
demographic-change · sustainability · tariffs · multinational · swot-analysis · pestle-analysis · porters-five-forces-model · core-competencies · ansoff-matrix · decision-tree · scenario-planning · corporate-culture · strategic-change · contingency-planning · crisis-management · delegation ·
span-of-control · delayering · matrix-structure · centralisation · communication · hard-hrm · soft-hrm · zero-hours-contracts · flexible-working · price-elasticity-of-demand · income-elasticity-of-demand · new-product-development · sales-forecasting · moving-averages · marketing-plan ·
marketing-strategy · international-expansion · location · offshoring · reshoring · economies-of-scale · quality-assurance · benchmarking · enterprise-resource-planning-erp · lean-production · kaizen · cell-production · critical-path-analysis-cpa · income-statement · balance-sheet · depreciation ·
current-ratio · acid-test-ratio · gross-profit-margin · return-on-capital-employed-roce · inventory-turnover · debtor-days · gearing-ratio · dividend-yield · price-earnings-pe-ratio · payback-period · average-rate-of-return · net-present-value-npv · investment-appraisal · ratio-analysis
(its ARR divides by the **initial cost**, as UK boards do: say so whenever you link it) ·
[ZNotes AS](https://znotes.org/caie/as-level/business-9609/) · [ZNotes A Level](https://znotes.org/caie/a-level/business-9609/) · [Save My Exams notes](https://www.savemyexams.com/a-level/business/cie/23/revision-notes/) [paid] ·
OpenStax free textbooks: `https://openstax.org/details/books/` + `introduction-business` `principles-management` `principles-marketing` `principles-finance` `organizational-behavior` `entrepreneurship` ·
[Simply Psychology, Maslow](https://www.simplypsychology.org/maslow.html) · [Simply Psychology, Herzberg](https://www.simplypsychology.org/herzbergs-two-factor-theory.html) · [Toyota Production System](https://global.toyota/en/company/vision-and-philosophy/production-system/) ·
[Lean Enterprise Institute](https://www.lean.org/explore-lean/what-is-lean/) · [What is the WTO?](https://www.wto.org/english/thewto_e/whatis_e/whatis_e.htm) · [International Labour Organization](https://www.ilo.org/) · [Co-operative identity](https://www.ica.coop/en/cooperatives/cooperative-identity) ·
[UN Sustainable Development Goals](https://sdgs.un.org/goals) · [Acas advice on work](https://www.acas.org.uk/advice) (UK law) · [Bank of England explainers](https://www.bankofengland.co.uk/explainers) · [Corporate Finance Institute](https://corporatefinanceinstitute.com/resources/) ·
Harvard Business Review (a few articles free) [Porter 1979](https://hbr.org/1979/03/how-competitive-forces-shape-strategy) · [Core competence 1990](https://hbr.org/1990/05/the-core-competence-of-the-corporation) · [Blue ocean 2004](https://hbr.org/2004/10/blue-ocean-strategy)
**watch** · [tutor2u on YouTube](https://www.youtube.com/@tutor2u-official) · [Two Teachers](https://www.youtube.com/@twoteachers) · [Bizconsesh](https://www.youtube.com/@BizconSesh) · [Crash Course Business: Entrepreneurship](https://www.youtube.com/playlist?list=PL8dPuuaLjXtNamNKW5qlS-nKgA0on7Qze) ·
Khan Academy `https://www.khanacademy.org/` + `math/arithmetic` `math/pre-algebra` `economics-finance-domain/core-finance` `economics-finance-domain/core-finance/interest-tutorial` `economics-finance-domain/core-finance/accounting-and-financial-stateme` `economics-finance-domain/microeconomics` `economics-finance-domain/macroeconomics`
**papers** · [9609 past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-business-9609/past-papers/) · [9609 syllabus page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-business-9609/) ·
[2026–2028 syllabus](https://www.cambridgeinternational.org/Images/697371-2026-2028-syllabus.pdf)
**explore** · [Percentages, Maths is Fun](https://www.mathsisfun.com/percentage.html) · [Data and charts, Maths is Fun](https://www.mathsisfun.com/data/index.html) · [Economic growth, Our World in Data](https://ourworldindata.org/economic-growth)

Links checked 31 December 2026. Sites that refuse automatic checks, so name them without a link: Investopedia, Quizlet, World Bank data, Mind Tools, CIPD, ASQ.

## Other rules
- Order: `Next:` follows course.json. Warm-ups name earlier chapters with `(#id)`.
- No "how often this comes up" claims and no predicted topics. FACTS.md's lists of past calculations may be used once each, in the guides and `bus.calcs`.
- Law, tax and employment rules differ by country: teach the idea and say "in many countries"; never state one country's rule as universal.
- Financial topics teach calculation and business decisions. Never give personal investment advice.
- A quiz explanation names an option by its words, never by its place.
- **Fairness**: gender, age, disability, religion and nationality of owners and employees vary and never explain a weakness.

## Packages
P1 map, zero, numbers · P2 how answers earn marks, case studies · P3 activity, enterprise, ownership · P4 size, growth · P5 objectives, stakeholders · P6 HRM · P7 motivation, management · P8 marketing, research · P9 marketing mix ·
P10 operations · P11 finance, cash flow · P12 costs, break-even (gold, written), budgets · P13 politics, economy · P14 other influences, trade · P15 strategy, choice · P16 planning, culture, change · P17 organisation, communication · P18 leadership, HRM strategy ·
P19 elasticity, forecasting · P20 marketing strategy · P21 location, quality · P22 operations strategy, lean, CPA · P23 accounts, ratios · P24 investment, finance strategy · P25 paper guides · P26 calculations, mixed practice · P27 Mocks 1, 2 · P28 Mocks 3, 4.
**Order of work:** P2 first or beside P1 (its marking chapter and `bus-marker` are used by all), then P3–P12, then P13–P24, then P25–P28 last. Inside each block packages are independent and can run four at a time: no Writer needs another's
unfinished file. Teach from FACTS.md, link by id, and do not wait.

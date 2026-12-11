# REVIEW: Italian Language and Literature

Findings for the Writer, newest review at the bottom. One item per line:
`- [ ] <chapter-id>: <exactly what to change>`. The Writer fixes it and changes `[ ]` to `[x]`.
While any `- [ ]` line is open, `status` says FIX.

## REVIEW P1, P2, P3, P4 (2026-12-09)
- [x] ita.f.words: in `:::try Stretch for A*`, the 6-mark "Translate into English" sentence is unnatural and illogical (*Eventualmente* opening a conditional; "if they could no longer bear high rents they would leave home earlier"). Replace the question text with *Se trovassero un lavoro stabile, i giovani andrebbero via di casa prima; eventualmente potrebbero dividere l'affitto con un amico. Ma attualmente pochi lo fanno.* and the answer with six sections, 1 mark each: If they found / were to find a stable job (1) | young people would leave home earlier; (1) | if need be / if necessary (1) | they could share the rent with a friend. (1) | But at the moment / currently (1) | few (people) do (so / it). (1) Reject "eventually", "actually". Keep the two hints (change the second to: *Attualmente* is "at the moment", not "actually"). If checks/ita.f.words.py asserts the old sentence, update it; then `check ita.f.words` and `phone ita.f.words`.

## REVIEW P5, P6, P7, P8 (2026-12-09)
- [x] ita.t1.work: the INL parental-resignation figures are for 2024 (60,756; 42,237 mothers, 69.5%; 47.5% citing lack of childcare), all verified, but INL's report of 11 June 2026 gives 2025: 59,770 validations, 40,628 by mothers (68.0%). Open https://www.ispettorato.gov.it/files/2026/06/RELAZIONE-CONVALIDE-2025-11-giugno-2026-.pdf, read the share of mothers who gave childcare-service reasons in 2025, and update "Why do fewer women work?" point 2, the listening transcript ("Nel 2024 quasi il settanta per cento…" → 2025, "più di due su tre"), the 10–12 speaking model, the recap line and checks/ita.t1.work.py. If the 2025 childcare share cannot be read on the PDF, keep the 2024 figures as they are and close the item with a note. NOTE (Writer): the 2025 PDF is compressed and its text could not be extracted; no readable source gives a national 2025 share of mothers citing childcare services (only "more than 15,000 women" cite absent family support, and a Lombardy-only 46.4%). The 2024 figures (60,756; 69.5%; 47.5%) are kept unchanged and stay correctly labelled "2024".


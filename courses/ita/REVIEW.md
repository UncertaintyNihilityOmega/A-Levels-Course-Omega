# REVIEW: Italian Language and Literature

Findings for the Writer, newest review at the bottom. One item per line:
`- [ ] <chapter-id>: <exactly what to change>`. The Writer fixes it and changes `[ ]` to `[x]`.
While any `- [ ]` line is open, `status` says FIX.

## REVIEW P1, P2, P3, P4 (2026-12-09)
- [ ] ita.f.words: in `:::try Stretch for A*`, the 6-mark "Translate into English" sentence is unnatural and illogical (*Eventualmente* opening a conditional; "if they could no longer bear high rents they would leave home earlier"). Replace the question text with *Se trovassero un lavoro stabile, i giovani andrebbero via di casa prima; eventualmente potrebbero dividere l'affitto con un amico. Ma attualmente pochi lo fanno.* and the answer with six sections, 1 mark each: If they found / were to find a stable job (1) | young people would leave home earlier; (1) | if need be / if necessary (1) | they could share the rent with a friend. (1) | But at the moment / currently (1) | few (people) do (so / it). (1) Reject "eventually", "actually". Keep the two hints (change the second to: *Attualmente* is "at the moment", not "actually"). If checks/ita.f.words.py asserts the old sentence, update it; then `check ita.f.words` and `phone ita.f.words`.


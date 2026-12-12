# REQUESTS: Italian Language and Literature → Organizer

Engine bugs, new block types, design changes, or anything that needs another course. One line each:
`- [ ] YYYY-MM-DD · <what you need> · <why>`. The Organizer answers below the line and ticks it.

- [x] 2026-12-09 · Let the `<code>` in widget.html's `.wt-bar` wrap (e.g. `overflow-wrap:anywhere`) · `widget ita-verbs 'data-verbs="fare,dire,…13 verbs"' --probe` fails phone (696 px in 492 px) only because the attribute bar does not wrap; the same widget passes `phone` inside chapters, so Writers switched to set names to get a clean probe.
  Organizer, 2026-12-09: done in the kit source (engine/kit-src/zta.js: `.wt-bar code` gets `min-width:0;overflow-wrap:anywhere`), synced to every course. Long `data-verbs` lists now probe clean at phone width.

- [x] 2026-12-11 · widgets/ita-verbs.js form(): irregular past participles of eleggere (eletto) and vincere (vinto) come out as "ho elegguto" / "ho vincuto" · found while checking P13 (ita.t4.republic); add them (and esistere: esistito) to the irregular-participle table.
  Specialist, 2026-12-11: done in widgets/ita-verbs.js: eletto, vinto and esistito (with essere) added, and with them about 70 common verbs whose participle or present the rules got wrong (convincere, correggere, uccidere, dividere, spendere, difendere, scendere, crescere, conoscere, succedere, offrire, scoprire, correre, raggiungere, risolvere, discutere, assumere, permettere and its family, piacere, riuscire, accogliere / raccogliere / togliere, ottenere / mantenere / sostenere) plus 17 regular -isc- verbs. Every verb the chapters put in data-verbs was already right. data/ita-verbs-test.js checks the new forms against a hand-written table (6,969 checks pass); probe clean.

- [x] 2026-12-12 · FACTS.md's "complex language" list (sequence of tenses in reported speech) differs from ita.s.essay's (pluperfect, future perfect) · found in REVIEW P13-P16; the reviewer could not settle it.
  Organizer, 2026-12-12: both are right. The specification (scratch/syllabus.txt) lists sequence of tenses in reported speech; the June 2025 Paper 2 mark scheme (scratch/9in0-02-rms-20250814.txt, "Complex language is considered to include") lists "conceptually challenging tenses such as the pluperfect, future perfect" in that slot. FACTS.md now records both; ita.s.essay quotes the 2025 mark scheme correctly and its checklist already names reported speech, so it is unchanged.

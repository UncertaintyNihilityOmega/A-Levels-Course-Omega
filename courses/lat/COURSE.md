# COURSE: Latin Language and Literature (lat)

The plan and the rules. A Writer reads this file, kit/STYLE.md, the gold chapter (`lat.g.participles`) and its own `packages/Pn.md`. Exam facts,
dates, text lengths and the syllabus are in FACTS.md: grep it, quote from it.

## Scope
- **OCR A Level Latin (H443)**, specification Version 2.0 (June 2026). Four written papers. Exam years served: **2027, 2028 and 2029**
  (fifth set-text cycle). The board is "OCR" everywhere; `lat.overview` says once that it now calls itself Cambridge OCR.
- 78 chapters: Start here 2 · Foundations 12 · Grammar 14 · Language skills 7 · Literature skills 4 · Prose set texts 15 · Verse set texts 15 · Exam readiness 9.
- Method chapters (`s.*`, `l.*`, `p.study`, `v.study`, the paper guides) must stay useful when the set texts change: use set texts as examples, never as the subject.
- Never mix in the AS (H043) or GCSE (J282) lists or papers. No `:::board` box: there is no second board we can be sure of.

## Who it is for, depth and tone
- A student who may never have studied Latin. Foundations (12 chapters) bring a beginner to the level the A Level assumes; they are short sentences, small
  steps and much practice. Grammar reaches everything in Appendix 5d (FACTS 6). Set-text chapters assume Foundations and Grammar.
- Guide language: English, British spelling, decimal points. Short sentences, "you", no idioms a second-language reader would miss. Warm, concrete, a little
  humour from the stories. No hype, no em-dash asides.
- Chapters are long and complete: about 5,000–9,000 words in grammar and skills, as long as the Latin needs in set texts. Every paragraph teaches.
- Order inside a grammar chapter: hook in English → the idea → forms → how to recognise it → how to translate it → Livy → Ovid → how to write it
  (composition) → what the papers ask → practice.

## Rules for every chapter
1. **No hedges about the making of the course.** Never "the sources I found", "I could not confirm", "check your copy for what happens". Verify a fact and state it, or
   leave it out. Real scholarly doubt is taught as content ("Editors disagree about …, because …").
2. **English at first use.** In each chapter every Latin word and every technical term has its English the first time it appears, in the sentence or in a word list. Nothing is used before it is
   taught: if a passage contains a later construction, translate that bit and link the later chapter.
3. **One fact, one place.** Dates, marks, line numbers, word counts and boundaries come from FACTS.md. Missing: verify, use it in your chapter, and note it at the end of the package file.
4. **Word counts** in a chapter use one rule, space-separated words, and are asserted in its check (`wordcount`).
5. **Latin that is Roman** is checked word for word against data/texts (see Tools) and carries its reference. **Latin that is ours** has no reference and is listed as `ours` in the check. Never give a made-up
   or altered line to a Roman author; if you shorten a passage, write "(shortened)" and cut only, with …
6. **Translations are ours.** Never copy a published translation, note or exam mark scheme. Say "Our translation" once per passage set or use the fixed line below.
7. Never reproduce OCR's passages, questions or mark schemes: describe them, and link the OCR page. Single short phrases of question wording are allowed as printed in FACTS.md.
8. Essay course in the linter: no `[M1]` marks. Marks in answers are bold numbers (**1**, **5/5**); `Q: [n marks]` matches the sum.
9. Our own marks are estimates: use the fixed marking note. Never print a mark for a student answer without saying what earned or lost it.
10. Meanings of Latin words in single quotes ('gate'); quoted English (a mark scheme, a rule, a student's phrase) in double quotes.
11. **The story round a quotation must be true** (from REVIEW P1–P4, where this was the commonest fault): before you write who speaks, to whom and when, read at least ten lines before and after the line in the text. Never cut a quotation so that its meaning changes (*minor quinque et viginti annis natus* is not 'twenty-five years old'), show every cut with `…`, and translate every word you print.
12. **Claims about examiners, markers or "common mistakes" come from FACTS.md or are not made.** Style credit in the composition is for subordination, linking, word order and choice of words, never for a correct tense. Never write the name of a course file (FACTS, COURSE) in a chapter.
13. **Paper 2 grammar answers follow the June 2025 mark scheme (FACTS 4):** "Give the present infinitive" is the infinitive of the dictionary entry, also for a passive form (*captus est* → *capere*; deponents → *loquī*); "State and explain the case" gives the meaning in context or a translation, never only the word that governs it ("after *in*" earned nothing); a subjunctive is explained by the kind of clause ("causal") or a translation.
14. **"Slight" and "major" in our remarks on a translation follow FACTS 4 exactly** (from REVIEW P20–P25, where most chapters called a lost small word slight): slight is one past tense for another, a word close to the right meaning, or a lost *sed*, *tamen*, *igitur* (*autem* is ignored). Any other lost word (*iam*, *modo*, *semel*, *adeo*) and any other wrong tense (a future perfect as a past, a perfect as a present) is major. A fair paraphrase of a construction is no error.
15. **Set-text readings.** The saved texts come from Perseus and can hold slips that make no sense (*et ius* for *eius*, Apuleius 6.8). Compare every passage with The Latin Library. Where it has a really different reading that changes the sense, teach both in one short note (Apuleius 6.13, 6.15). Before you call a form or reading open, test it with the metre and the grammar (*paret* in Tibullus 1.5.34 can only be from *paro*).
16. **Model answers obey our own advice** (from REVIEW P24–P28): in a Level 5 answer every Latin quotation has its translation, also in an essay. Name a figure only after checking the order of the words: *nubila pello nubilaque induco* is no chiasmus. In a marking remark never call an exact or equally good rendering ("had tried" for *conatus esset*, "orders" for *mandata*) a slight error.
17. **In a mock, everything that gives an answer away stands inside `A:`** (from REVIEW P29, P30): the page hides only `A:` until Finish, so a model answer in an `:::eg` box, or a tip that names a word of a passage, is seen by the candidate. In every "Slight" list, test each entry against rule 16: 'defeat' for *clades*, 'river' for *flumen* or 'mound' for *tumulus* is right, and goes under "Not an error" or "Also right".

## Spelling, macrons, print
- **v** for consonantal u, **i** never j (*iam*, *Iuppiter*), accusative plural **-es** (never -is), no capital at the start of a Latin sentence or verse line, capitals for names only, praenomina in full: as
  OCR prints. `lat.p.study` and `lat.v.study` explain -is once. Unassimilated prefixes as in data/texts (*adloquitur*, *inritat*).
- **Macrons: yes** in paradigm tables, endings quoted alone (*-ā*), dictionary forms and principal parts, word lists, and scanned lines. **No macrons** in sentences and passages, or in words quoted from them, as in the exam.
  Where a long vowel decides the meaning in a sentence, say so in the text (*caeruleā*, "its last vowel is long").
- Vowel lengths follow Allen and Greenough's grammar (DCC links below), and Lewis's dictionary on Logeion for other words; vowels are long before *ns* and *nf*.
  Settled words (REVIEW P24–P28): *trīstis* (long, as Wiktionary and de Vaan's etymological dictionary give it), *ārdeō* and *ārdor*, *ignis*, *ignōscō* and *ignōtus* (short before *gn*), *fōrma* and *trifōrmis*, *māgālia*.
- Order of cases in every table: nominative, (vocative), accusative, genitive, dative, ablative. Vocative only where it differs. Persons: I, you (sg.), he/she/it, we, you (pl.), they.
- Conjugation names: 1st, 2nd, 3rd, "3rd in -iō", 4th. Model verbs: amō, moneō, regō, capiō, audiō. Model nouns: puella, servus, puer, ager, bellum, rēx, cīvis, urbs, nōmen, mare, manus, cornū, diēs, rēs. Model adjectives: bonus, miser, pulcher, ācer, fortis, ingēns.
- Verbs are cited with all principal parts in macrons: *capiō, capere, cēpī, captus* (fourth part in -us; -ūrus or "no fourth part" when that is all there is). Nouns: *rēx, rēgis (m)*.
- Latin in running text in *italics*, meaning in quotes. English grammar terms as OCR prints them: "present infinitive", "perfect participle", "ablative absolute", "purpose clause", "indirect statement".

## Fixed wordings (copy exactly; they repeat across chapters)
- **Under "Before you start"** in every chapter with Latin sentences: `**The Latin here:** a sentence with a reference, such as (Livy 1.7.2), is by that Roman writer. A sentence without one was made up for practice. All translations are ours.`
- **Exam-years line**, first line after the summary box of every set-text chapter: `**Exam years:** this text is set for 2027, 2028 and 2029 (Group N, read in Latin: …; read in English: …).` with the group and line numbers from FACTS 5.
- **Text note**, once, in `lat.p.study`, `lat.v.study` and each first chapter of a text: `**The text:** the exam prints the Bloomsbury edition. Our Latin is from [named edition], in OCR's spelling. Where a word differs from your copy, learn your copy.`
- **Marking note**, wherever we mark a 15-mark or 20-mark answer: `**Marking (an estimate with OCR's grid):** Level N, n/15: …`. For translations: `**n/5**` with the error named "slight" or "major". Compare every marked version with our own model answer first: a correct alternative, or a word the model itself uses, is never an error, and a historic present put into the past is right. One slight error is still 5; one major is 4.
- **The three families of set-text question** (always in this order and with these names): **1. Translate** (5 marks) · **2. Say what it says** (short comprehension, 1–5 marks) · **3. Show how it works** (15 marks, content and language). Group 2 and 4 texts add **4. Argue** (the 20-mark essay).
- **The 15-mark point** (taught in `lat.l.commentary`, used everywhere): **Quote · Translate · Name · Explain · Link**: quote a whole phrase, translate it, name the feature if it has a name, explain what it does here, link it to the question.
- **The essay plan** (taught in `lat.l.essay`, used in `p.*3`, `v.*3`, guides, mocks): **Answer · three or four arguments, each with evidence from the Latin and from the English parts · the other side · judgement**. Skeleton answers map to it with those words.
- **Reading order for a passage** (taught in `lat.s.method`): **Story · Verbs · Nouns · Links · English**: read the English introduction, find the main verbs, match nouns and adjectives, see how clauses link, then write good English.

## Passages and layout
- A Roman passage is a blockquote whose first line is the bold reference ending in `\`. Prose: running text with `<sup>1</sup>` at the start of each 5-mark section (not printed lines, which break on phones); questions refer to sections and quote first … last words.
  Verse: one line per line, each ending in `\` (not the last), `<sup>5</sup>` before every fifth line. Nothing but Latin goes in a blockquote.
- Word help: a `**Words.**` paragraph, `*word* meaning · *word* meaning`, grouped by section. No four-column vocabulary tables (too wide on phones). Tables have at most 5 short columns.
- **Set-text chapters print all the prescribed Latin**, passage by passage (40–90 words or 8–16 lines), each with: words → our translation → "What it says" → "How it works" (3–6 style points in the five-step pattern) → questions from families 1–3 with answers.
  The reader must be able to learn the text from the chapter alone.
  Length: a set-text chapter on 800–1,200 Latin words may run to 14,000–17,000 words, because every line is taught (P16 was reviewed and kept). Stay inside it by
  keeping each passage to that pattern, 2–4 questions a passage, and never repeating the background chapter or the method of `lat.l.commentary`: link them.
  (REVIEW P17–P21: chapters reached 19,000–24,000 words with passages of 800–1,200 words each. Aim at about 700 words a passage, all included; a part of a text
  that is not set gets the Latin, Words and our translation only.)
  (REVIEW P20–P25: prose passages of about 55 words came out at 750–800 words and are right; verse passages of 8–16 lines may take up to 1,000. Keep the Words lists: there is no
  dictionary, and cutting the easy words saves only 3–5 per cent. What to cut is repetition: in "How it works" quote at most about 14 Latin words, only those the point explains, never two or more whole
  lines that stand printed just above, and give a word once per chapter in the Words lists unless its meaning changes.)
  Where a pronoun's reference is not obvious (*hic* the client, *iste* the opponent, a *hunc* that could be either), say in the translation or a note whom it means.
- **The passage plans and the summaries of the English parts in packages P15–P26 are a guide, not a source.** Before you write, check every division, line or chapter number, quoted word and style point in the plan against the Latin in data/texts, and every event of a part read in English against a full text (the Latin or a public-domain translation from the link list). Where the plan is wrong, follow the text and say so in the Writer's notes.
- Each set-text chapter has at least: two 5-mark translations marked by section, six short questions, one full 15-mark question with a Level 3 answer and a Level 5 answer, a spot-the-weak-paragraph, quiz, checklist, recap.

## Tools (data/) and checks
- `py data/fetch.py <work> <ref>` copies a passage from a named edition into data/texts/<work>.txt in OCR's spelling (`py data/fetch.py works` lists 23 works: all set texts, Livy, all Ovid's elegies, Caesar, Sallust, Curtius, Pliny, Seneca, Gellius). Change any -is accusative plural and abbreviated first name by hand in the saved file. It never overwrites a saved line. Proofread every new passage against The Latin Library or PHI: the source files have typing slips (*uicti* for *victi*), and a name that opens a sentence or line may lose its capital.
- `py data/find.py "phrase" [--in livy,met] [--max 20]` finds real examples; patterns may be regular expressions. The set texts are complete in data/texts: never retype them.
- `data/latlib.py` for checks (read its first 30 lines): `noun`, `adj`, `adj3`, `comparative`, `verb` build paradigms by rule; `rows(md)` reads the chapter's tables; `has`; `quotes(md, 'livy', …, ours=[…])`; `wordcount`; `assert_scan(line, 'DDSSD')`.
- **Every chapter's check must:** (a) compare **every paradigm table** cell by cell with a rule (irregular words: a full list typed in the check from Allen and Greenough, not copied from the chapter); (b) call `quotes` with every source used; (c) assert principal parts of practice verbs with `verb`;
  (d) scan every scanned line with `assert_scan`, and any vowel length the text argues from; (e) recompute word counts, dates and mark totals stated. See checks/lat.g.participles.py.
- Set-text chapters also assert that **every prescribed line** of their section is printed (loop over `text(name)`).
- Writers may add helpers in their own check, not in latlib.py (ask in REQUESTS.md or the package notes).

## Gold chapter
`lat.g.participles` (grammar). Copy its shape: tables by rule, short made-up pairs, then Livy and Ovid, a passage marked in 5-mark sections, an error marked with the reason, composition, four levels of practice (Warm-up, Practice, Exam practice ★–★★★, Stretch). Set-text and guide chapters follow "Passages and layout" and their package file.

## Links to other courses
Italian is welcome both ways: `ita.f.words`, `ita.g.pasttenses`, `ita.g.subj1` (Latin explains the Italian forms). English derivatives in every vocabulary section. History of language only in a `:::story` or `:::note`.

## Link list for `:::links` (all 200 on 16 December 2026; use only these)
End each block with `Links checked 16 December 2026.` 3–6 links, at least one `practise` and one `watch` or `read`.
- Grammar, read: Dickinson College Commentaries (DCC), Allen and Greenough's New Latin Grammar: `https://dcc.dickinson.edu/grammar/latin/<slug>`. Checked slugs: alphabet, accents, quantity-syllables, case-endings-five-declensions, construction-cases, 1st-declension-case-forms,
  2nd-declension-case-forms, 3rd-declension-classes, 3rd-declension-i-stems, 4th-declension-case-forms, 5th-declension-case-forms, agreement-adjectives, comparison-adjectives, comparison-adverbs, irregular-and-defective-comparison-adjectives, verb-conjugations, present-system, perfect-system,
  sum, irregular-verbs-fio, impersonal-verbs, defective-verbs, deponent-verbs, personal-pronouns, demonstrative-pronouns, relative-pronouns, indefinite-pronouns, cardinal-and-ordinal-numbers, uses-prepositions, questions, negative-particles, order-words, ablative, ablative-means, ablative-comparison,
  ablative-absolute, genitive, dative, accusative, expressions-time, relations-space, forms-participle, uses-participles, tense-participles, infinitive, accusative-and-infinitive, subjunctive-mood, hortatory-subjunctive, optative-subjunctive, deliberative-subjunctive, potential-subjunctive, purpose-clauses,
  result-clauses, substantive-clauses-purpose, indirect-questions, sequence-tenses, cum-clauses, temporal-clauses, antequam-and-priusquam, causal-clauses, concessive-clauses, conditional-sentences, clauses-proviso, quin-and-quominus, clauses-characteristic, clauses-comparison, gerund-and-gerundive, supine,
  indirect-discourse, conditions-indirect-discourse, subordinate-clauses-indirect-discourse, structure-period, glossary.
- Grammar, watch: LatinTutorial `https://latintutorial.com/videos/<slug>`: ablative-absolute, deponent-verbs, first-declension, second-declension, third-declension, fourth-declension, fifth-declension. Whole channel: https://www.youtube.com/@latintutorial
- Practise: Magistrula https://www.magistrula.com/ (forms) · Hexameter https://hexameter.co/ (scansion) · DCC Latin Core Vocabulary https://dcc.dickinson.edu/latin-core-list1 · Cambridge School Classics Project https://www.cambridgescp.com/
- Dictionaries: Logeion https://logeion.uchicago.edu/ · Whitaker's Words https://archives.nd.edu/words.html
- Papers: OCR question papers, mark schemes and reports https://www.ocr.org.uk/qualifications/as-and-a-level/latin-h043-h443-from-2016/assessment/ · the specification page https://www.ocr.org.uk/qualifications/as-and-a-level/latin-h043-h443-from-2016/
- Listen: ScorpioMartianus https://www.youtube.com/@ScorpioMartianus (spoken Latin) · In Our Time (BBC Radio 4) https://www.bbc.co.uk/programmes/b006qykl · MASSOLIT on YouTube https://www.youtube.com/@MASSOLIT
- Cicero: Latin https://www.thelatinlibrary.com/cicero/sex.rosc.shtml · https://en.wikipedia.org/wiki/Pro_Roscio_Amerino · Plutarch, *Life of Cicero* https://classics.mit.edu/Plutarch/cicero.html (checked 23 December 2026; replaces LacusCurtius, whose certificate had expired)
- Nepos: DCC edition with notes https://dcc.dickinson.edu/nepos-hannibal/preface · Latin https://www.thelatinlibrary.com/nepos/nepos.han.shtml · English (1886) https://www.tertullian.org/fathers/nepos.htm
- Tacitus: Latin https://www.thelatinlibrary.com/tacitus/tac.ann14.shtml · English https://en.wikisource.org/wiki/The_Annals_%28Tacitus%29/Book_14 (whole book; checked 23 December 2026) · Nero https://www.livius.org/articles/person/nero
- Apuleius: Latin https://www.thelatinlibrary.com/apuleius/apuleius6.shtml · English https://en.wikisource.org/wiki/The_Golden_Ass · https://www.gutenberg.org/ebooks/1666
- Virgil: DCC edition https://dcc.dickinson.edu/vergil-aeneid/preface · Latin https://www.thelatinlibrary.com/vergil/aen4.shtml · English https://www.theoi.com/Text/VirgilAeneid4.html · https://www.gutenberg.org/ebooks/228
- Tibullus: Latin https://www.thelatinlibrary.com/tib.html · Ovid's *Amores* for comparison https://dcc.dickinson.edu/ovid-amores/preface
- Lucretius: Latin https://www.thelatinlibrary.com/lucretius/lucretius1.shtml · English https://www.gutenberg.org/ebooks/785 · https://plato.stanford.edu/entries/lucretius/ · https://plato.stanford.edu/entries/epicurus/
- Ovid: Latin https://www.thelatinlibrary.com/ovid/ovid.met7.shtml · English https://www.theoi.com/Text/OvidMetamorphoses7.html · https://www.gutenberg.org/ebooks/21765
- Livy and all Ovid in Latin: https://www.thelatinlibrary.com/liv.html · https://www.thelatinlibrary.com/ovid.html · Perseus https://www.perseus.tufts.edu/hopper/ · Myths and gods https://www.theoi.com/

## Packages and widgets
Core first (P1–P9), language skills (P10–P12), literature skills (P13–P14), set texts (P15–P26, any order after P14; P16, P18 need P15; P22, P24 need P21), exam readiness (P27–P30, last).
Widgets, one package each: `lat-endings` P1 · `lat-verb` P2 · `lat-clause` P7 · `lat-transmark` P10 · `lat-scan` P11 · `lat-timeline` P13 · `lat-point` P14. Later packages may use a finished widget from another package (its attributes are in that package's notes); no other new widgets.
Writers end their package file with `## Writer's notes` (facts added, widget attributes, anything the reviewer must check).

# COURSE: English Language (englang)

Rules for every Writer. Exam facts and theory facts are in FACTS.md (grep it). **Gold chapter: `englang.analysis`**: copy its depth,
tone, blocks and marking pattern. Your package file has everything else.

## Scope
- **Cambridge International AS & A Level English Language 9093**, exams **2027–2028**, all four papers, a full course of its own for a
  student who may be alone and may speak English as a second language.
- 56 chapters: 7 foundation chapters (`pre`), 15 AS chapters, 22 A Level chapters (`a2`), then guides, mixed practice, one mock per paper,
  a chapter on the 2029 papers and the course map.
- The syllabus changes in 2029. Teach the 2027–2028 papers. Say "from 2029" only where your package asks for it, and always link to
  [Exams from 2029](#englang.exam.2029).
- Literature in English (`englit`) is a neighbour. Teach here everything 9093 needs; link to `englit.*` at most once in a chapter, for wider
  reading. Other links that help: `lat.l.style` (rhetoric), `lat.f.words` (Latin roots in English), `hist.int.empire.1` (empire), `ita.f.words`
  (cognates), `hist.interp.skills`, `road.commands`, `math.s1.data` (reading data).

## Depth and tone
- A topic chapter is 6,000–9,000 words including its texts, tasks and answers. Foundation chapters 4,500–6,500. Exam guides 3,500–5,000.
- Warm, plain, exact. Short sentences. Define a term before you use it, then use it. Show a thing in a real sentence before naming it.
- Every idea is tied to a text, a transcript or data on the page. No section of terms without examples.
- Terms: use the syllabus's word first and give the common alternatives once ("child-directed speech, also called caretaker speech").
- Descriptive, not judging: no variety of English, accent or child is "wrong", "broken" or "behind". Say *non-standard*. The exam itself needs standard
  written English, and we say so honestly.
- **One `:::def` per term in the whole course**, in the chapter that first teaches it (`grep -h "^:::def" chapters/*.md`). Later chapters recall it in one sentence with a link. A
  term with two senses gets a qualifier: "Voice (active and passive)" in Verbs, "Voice" in `englang.voice`.
- A later term used early gets a one-line gloss and a link where it first appears.
- There is no "future tense" in this course: *will* is a modal verb.
- Over the word range? Cut repetition, never teaching. A chapter may go a little over when nothing repeats.
- Write *the writer*, *the speaker*, *they*. Characters, names and places come from all over the world. Topics suit 15-year-olds.

## Texts (the most important rule)
- **Write original texts** in every form the paper uses. They must read like the real thing: a real situation, a voice, surprising detail, and features worth
  analysing at every level. Avoid school-worksheet topics written blandly.
- Lengths: Paper 1 texts **550–750 words**; Paper 3 Text A **300–400**; Paper 4 texts **400–500**; transcripts 35–50 lines in exam tasks; short practice
  extracts 30–120 words. The check script proves every length.
- Put each in `:::text Text A: <one line saying what it is and where it appeared>`. Number the paragraphs in bold (`**1** …`). The page has no line numbers:
  refer to paragraphs or, in a transcript, to its Line column. Explain once per exam chapter that the real paper prints line numbers.
- An invented text must agree with itself and with its title: days, dates, times, ages, sums, who is where. Letter or number the texts in the order they appear.
  An invented person's full name belongs to one text in the whole course: grep it first.
- A comment may claim only what the text shows. Recount every "n words", "n modals", "n times", and test each grammar label on its own sentence (is *tomorrow* the subject here, or an adverb?).
- Say that it was written for this course (once per chapter is enough). Never give an invented text a real publication, person or organisation as its source.
- An answer about a text keeps people in the roles the text gives them (who owns, who employs, who only reported it), keeps the text's degree of certainty, and does not ask
  for something the text says exists already. A Level 5 directed response lifts no sentence or image from the source; plain facts, figures and names may repeat.
- Old texts that describe other peoples: give the context, then read the words (who is named, who speaks, what a passive hides), fairly in both directions. No verdict without evidence.
- Historical texts: either a **genuine extract** out of copyright, with author, title, date and place, its spelling kept, checked against a scan or scholarly edition you
  opened; or a **text written in the style of a period**, labelled exactly so ("written for this course in the style of about 1720"). An invented period text
  must be right for its date: check each spelling, word and construction (first dates in the OED or Johnson).
- **Never invent**: a quotation from a real person or study, a result, a corpus figure, a dictionary date. Quote copyright works in one line at most, with the source.
- Invented figures say **"invented data"** in the title or caption. That includes every n-gram graph and collocate table.

## Conventions
- Quotations from a text: curly single quotes ‘ ’. Apostrophes: straight `'`. Speech inside a text: curly double quotes “ ”. Words as words, and
  examples: *italics*. Phonemes in slashes with the symbols of the printed table (FACTS.md): /kæt/. Meanings after a word: (*nice*, 'foolish').
- A quotation keeps the text's capitals and words exactly (‘a trial is’, not ‘A trial is’). The script ignores case, so check this by eye.
- The last vowel of *happy*, *city*, *baby* is always **/ɪ/** (/hæpɪ/): the printed table has no /i/. The Sounds chapter explains it; accept /iː/ in answers.
- `langcheck.py` relies on this: every ‘…’ outside a text must be found in a text of the chapter, or be in the script's `allow` set.
- Transcripts: a table `| Line | Speaker | Words |`, no capitals, apostrophes or punctuation, the printed key's symbols only: `(.)` `(1)` `//` `<u>stress</u>`
  `[*laughs*]` `*&lt;shakes the dice&gt;*` `LOUD` `°quiet°` ↗ ↘ /wɪv/. Put `//` at the start and end of the overlapping words of both speakers.
- Invented tables and graphs: say "invented data" in the title, and never write a sentence that uses their numbers as evidence about real English ("in these invented figures …").
- N-gram graphs: `data/ngram.py` (read its header; use `small=True` for new graphs, so that labels can be read on a phone); keep the call in `data/<chapter-id>.py`. Collocate tables: Markdown, five rows, two columns.
- A task that prints a transcript also prints the key (in exam chapters and mocks, the IPA table too).

## Marking pattern (levels, not points)
Never use mark tokens (`[M1]`, `[E1]`, `[AO1]`): marks here come from levels. Every chapter that teaches an exam question shows, in this order:
1. **The task**, with its text or data, marks and objectives.
2. **A plan**: overview, then ideas, with evidence under each.
3. **One paragraph through the levels**: the same point at Level 2, 3, 4, 5, each followed by one or two lines on what holds it back or lifts it.
4. **A full model answer** at Level 5 in blockquotes (`> …`), one paragraph at a time, each followed by `**Margin · AO1:** … **AO3:** …` naming what earns credit. In the short graded paragraphs of `:::eg` and `:::try` answers, use the margin tokens instead: `[AO1]`, `[AO3]`, `[L4]` at the end of the sentence that earns it.
   Close with **The mark**: marks per objective and the reason. Its length must be possible in the time (about 700–850 words for 25 marks).
5. **A weak paragraph repaired** (`:::eg Spot the error: …`): what is wrong line by line, then the repair with the same evidence.
6. **Practice** with new texts: `Q: [25 marks] ★★★ …`, hints, and an answer that gives possible points under headings, one model paragraph and how to mark yourself.
- Level names: 5 sophisticated, 4 detailed or effective, 3 clear, 2 limited, 1 basic. Descriptors are always in **our own words** (FACTS.md "Levels").
- Marks per objective per question: FACTS.md table. Worked-example titles give the total in words: "(25 marks)".
- Model answers sound like a very good 18-year-old, not a professor. No perfect-sounding nonsense: every claim must be true of the text.
- **Full marks are explained.** Say in a line what is still imperfect, or give 23 or 24 and the reason. If a model is longer than a student can write in the time (about 18 words a minute),
  say so and give a realistic length.
- Model stories and descriptions keep standard punctuation: no comma splice for the sake of a voice, because the course teaches students to hunt for them.
- Banned in model answers, and mocked gently elsewhere: "engages the reader", "makes the reader want to read on", "creates a vivid image", "flows".

## Theories and names
- Use only facts in FACTS.md, or check and name a good source (university, publisher, encyclopedia of philosophy). Give name, idea, date. No quotation marks around
  anyone's words unless you have the page open.
- Teach a theory in four moves: what it claims, the evidence for it, the problem with it, how to use it on **this** data. A theory in an exam answer always hangs on evidence.
- A figure or claim seen only in a search summary is not checked: open the page, or write it softly and list it. Say whose estimate it is (the person who made it, not the one who reports it), and re-read every percentage for **what it is a percentage of**.
- Items under "Not verified" in FACTS.md: name and idea only, or check first and say so in your Writer's notes.

## Check scripts
`checks/<id>.py` uses `data/langcheck.py` (see its header and `checks/englang.analysis.py`): text lengths, every quotation, model-answer lengths,
mark totals and any figures. Foundation chapters with example sentences only still check their totals, counts and tables.

## Other rules
- `:::board`: one box, one sure difference (AQA 7702 is the best known). Leave it out if you are not sure.
- Paper guides point to real papers by date and component; they never reproduce the board's texts, questions or mark schemes.
- The words of a link to a chapter are its title, or the first part of it, so that a reader can find it in the menu.
- Warm-ups (three questions) come from earlier chapters and name them with `(#id)`. `Next:` follows course.json order.
- No "how often this comes up" claims, no predicted topics.
- A quiz explanation names an option by its words, never by its place ("the first option"): the page may show the options in another order.
- Figures: hand SVG or `:::plot`; label everything. Do not draw decorative figures.
- Widgets: only the ones in the packages. `lang-annotate` reads sets from `window.LangAnnotate`; `lang-markit`, `lang-clause`, `lang-transcript` work the same way
  (`window.LangMarkit` …). To reuse one in your chapter, add a data file `widgets/<widget>-<set>.js` that only adds a set, and probe it with `data-set`.

## Links for `:::links` (use only these; end the block with "Links checked 24 December 2026.")
**papers** · [9093 past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-english-language-9093/past-papers/) · [9093 syllabus page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-english-language-9093/) · [AQA 7702 papers](https://www.aqa.org.uk/subjects/english/a-level/english-7702/assessment-resources) (another board: extra texts and transcripts)
**practise** · [Seneca revision notes](https://senecalearning.com/en-gb/revision-notes) (written for UK A Levels) · [Save My Exams, A Level English Language](https://www.savemyexams.com/a-level/english-language/) (some pages paid) · [Khan Academy grammar](https://www.khanacademy.org/humanities/grammar) · [Interactive IPA chart](https://www.ipachart.com/) · [Google Books Ngram Viewer](https://books.google.com/ngrams/) · [Voyant Tools](https://voyant-tools.org/) (word counts of any text) · [BBC Learning English](https://www.bbc.co.uk/learningenglish/)
**watch / listen** · TED: [Boroditsky, language and thought](https://www.ted.com/talks/lera_boroditsky_how_language_shapes_the_way_we_think) · [Kuhl, babies](https://www.ted.com/talks/patricia_kuhl_the_linguistic_genius_of_babies) · [Roy, the birth of a word](https://www.ted.com/talks/deb_roy_the_birth_of_a_word) · [McWhorter, texting](https://www.ted.com/talks/john_mcwhorter_txtng_is_killing_language_jk) · [Curzan, what makes a word real](https://www.ted.com/talks/anne_curzan_what_makes_a_word_real) · [Ryan, don't insist on English](https://www.ted.com/talks/patricia_ryan_don_t_insist_on_english) · [Crash Course Linguistics](https://www.youtube.com/playlist?list=PL8dPuuaLjXtP5mp25nStsuDzk2blncJDW) · [The History of English Podcast](https://historyofenglishpodcast.com/) · [BBC Word of Mouth](https://www.bbc.co.uk/sounds/brand/b006qtnz)
**read / explore** · [Oxford English Dictionary](https://www.oed.com/) (many entries need a library card) · [Johnson's Dictionary Online](https://johnsonsdictionaryonline.com/) · [Cambridge Dictionary](https://dictionary.cambridge.org/) · [Project Gutenberg](https://www.gutenberg.org/) · [Language Log](https://languagelog.ldc.upenn.edu/nll/) · [EngLangBlog](https://englishlangsfx.blogspot.com/) · [David Crystal](https://www.davidcrystal.com/) · [About the Ngram Viewer](https://books.google.com/ngrams/info) · [Speech Accent Archive](https://accent.gmu.edu/) · [eWAVE: varieties of English](https://ewave-atlas.org/) · [Accent Bias in Britain](https://accentbiasbritain.org/) · [WALS](https://wals.info/) · [Whorfianism, SEP](https://plato.stanford.edu/entries/linguistics/whorfianism.html) · [Innateness, SEP](https://plato.stanford.edu/entries/innateness-language/) · [Simply Psychology: language](https://www.simplypsychology.org/language.html) · [Simply Psychology: Vygotsky](https://www.simplypsychology.org/zone-of-proximal-development.html) · [UNC Writing Center](https://writingcenter.unc.edu/tips-and-tools/) · [Purdue OWL](https://owl.purdue.edu/owl/general_writing/index.html) · [International Phonetic Association](https://www.internationalphoneticassociation.org/)

Links checked 24 December 2026. Good sites that refuse automatic checks, so name them in the text without a link: Etymonline, English-Corpora.org, Old Bailey Online, CHILDES, Ethnologue,
the Endangered Languages Project.

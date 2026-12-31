# COURSE: Literature in English (englit)

Rules for every Writer. Exam facts are in FACTS.md (grep it). **Gold chapter: `englit.tempest`**: copy its depth, tone, blocks and
marking pattern. Your package file has everything else.

## Scope
- **Cambridge International AS & A Level Literature in English 9695**, exams **2027 and 2028**, all four papers, for a student who may be alone, has
  never written a literature essay, and may speak English as a second language.
- 66 chapters: the course map; 9 foundation chapters (`pre`); Shakespeare's theatre; 6 skills chapters for AS; 16 text chapters for AS; 2 skills and 21
  text chapters for A Level; then a guide per paper, mixed practice and one mock per paper.
- The exams from 2029 differ a little (FACTS.md). Only the course map says so.
- English Language (`englang`) teaches grammar, rhetoric and style: link to it, do not teach it twice. Best targets: `englang.f.meaning` (denotation, connotation, metaphor),
  `englang.f.sounds` (phonemes), `englang.f.verbs`, `englang.f.pragmatics` (implicature: subtext), `englang.voice` (rhetoric), `englang.skills`, `englang.text.lives`. Also
  `lat.l.style`, `lat-scan` (metre in Latin), `hist.interp.skills` (how interpretations differ), `hist.eu.france.3` (the Terror), `hist.d.safrica.2` (apartheid),
  `hist.us.civilwar.1` (slavery), `hist.us.depression.1` (the Depression), `road.commands`.

## Which texts get what, and why
A student answers on **seven** set texts and chooses (or the school does) from about 35. So:
1. **Set in both years: a full chapter** (two for a collection or for Chaucer's language). These are the likeliest choices and serve every reader of this course.
2. **Set in one year only: half a chapter**, two texts together (`prose.2027`, `prose.2028`, `drama.2027`, `drama.2028`, `victorian`, `nigeria`). Exception: *The Taming of the Shrew* (2027) and
   *The Winter's Tale* (2028) have full chapters, because Paper 3 Section A offers only two plays a year.
3. **Out of copyright gets the most**: passages printed and analysed, full practice with texts. In copyright: the same teaching, but the student works from their own copy.
4. No paper is left thin. A student working **alone** can prepare every section from free texts: *The Tempest* or *The Rover*, Rossetti, *Stories of Ourselves 3* (the book is needed for seven stories), the unseen,
   *Henry IV Part 1*, a modern play (must be bought), and for Paper 4 the sonnets, Chaucer or Byron with Mansfield's stories.

## Copyright (never break these)
- **Out of copyright in this course** = the author died before 1957 **and** the work was published before 1931. Quote freely and exactly, from the file in `data/texts/`.
- **Everything else is in copyright** (Albee, Ellams, Plath, Kunial, Winch, Waugh, Whitehead, Abani, Steinbeck, Wertenbaker, Nottage, Soyinka, Greig, Letts, Bishop, Coetzee, Powers, Vuong, Okara, Achebe; the living and modern
  writers in the two anthologies; also Masefield, Sitwell, Slessor, Fairburn, Alun Lewis, Edward Taylor's poem, first printed in the twentieth century). Discuss, paraphrase, never reproduce:
  - quote **a word, a phrase or at most one line of a poem** (15 words at most), never two lines of the same poem side by side, **at most 12 quotations in a chapter and 2 from any one poem**;
  - only from a page you opened yourself (publisher, Poetry Foundation, Poets.org, a preview, a review that quotes it); list each with its address in the check script (`c.short`);
  - no line opened, no quotation: describe it ("the speaker compares…") and send the reader to their copy.
- **Never print a practice passage from a copyright text.** Point to it: "In your copy, read from the entrance of … to …" (act, scene, chapter, or the first and last action, not the words).
- **Never invent** a line, a title, a stage direction, a critic, a critic's view, a production or a date. A summary made by a search engine is not a source.
- Unseen practice: out-of-copyright writers, or original texts written for this course. Label the second kind exactly: "written for this course". In the exam author and date are not given; in our practice, name them in the answer.

## The local texts (`data/texts/`, source and date on the first line of each)
| File | What | How to cite |
|---|---|---|
| tempest, henry4, shrew, winter | Globe text; lines `act.scene.line` TAB speaker TAB words | (1.2.331): Globe numbers |
| sonnets | the 154 sonnets | Sonnet 73, line 4 |
| rover | *The Rover*, 1677 (Summers) | (Act 2, Scene 1): no line numbers |
| chaucer-wife | Prologue 1–856, Tale 857–1264 (Skeat) | (line 35) |
| byron, rossetti | the set poems under `## Title` | line numbers counted in the poem |
| songs | nine poems of *Songs of Ourselves 2* | same |
| stories-pd | eight set stories (The Black Veil … Atrophy) | no pages: say where in the story |
| kmansfield | four collections with the set stories (not A Cup of Tea) | section number, or where in the story |
| mansfieldpark, jude, middlemarch, twocities | whole novels | volume or book and chapter |
| hazlitt, coleridge | Hazlitt, *Characters of Shakespear's Plays* (1817); Coleridge's lectures and notes | name the critic and date |
- Never Read a novel or a play whole into your session. Use `grep -n` for a phrase and `sed -n 'a,bp'` for the scene you teach.
- Say once per text chapter: "Line numbers follow the Globe edition; your copy may differ by a few lines, and its spelling and punctuation may differ too."
- In *The Tempest* the Globe text gives "Abhorred slave" (1.2.351) to Prospero; the Folio and most modern editions give it to Miranda (see the gold chapter). Fix nothing in the files.
- Need another out-of-copyright text? Fetch it from Project Gutenberg, a scholarly site or a scan, save it as `data/texts/<name>.txt` in plain text with "# author, title, edition, address, date opened" on line 1.
- `data/make_texts.py` and `data/make_plays.py` record how the files were made. Never run them again.

## Conventions
- Quotations: curly single quotes ‘ ’; apostrophes straight `'`. Verse run on in a sentence: ` / ` between lines. Omission `…`. Your own words inside a quotation in [square brackets]. The place follows:
  ‘This island's mine’ (1.2.331). Two or more verse lines at once: a `:::text` block or a `> ` block with two spaces at the end of each line.
- `data/litcheck.py` relies on this: **every ‘…’ must be found in a source** or be in the `allow` set. So use *italics* for words as words and for your own examples, straight double quotes "…" for a term
  or an exam phrase, never ‘ ’.
- A passage block: `:::text Passage A: The Tempest, Act 1 Scene 2`. Speakers bold and full (**PROSPERO**), two spaces at the end of each verse line, every fifth line of the original ends with `<b>335</b>`, stage directions `*[Enter ARIEL]*`,
  then a source line `(from Act 1, Scene 2)`. Prose passages: no line numbers; number the paragraphs (`**1** …`). Lengths as in the real paper: 35–55 lines of verse or 450–650 words of prose; shorter ones for teaching.
- Titles of plays, novels, collections: *italics*. Poems and stories: "Remember", "Araby" in straight double quotes.
- Write about a text in the present tense: "Prospero frees Ariel". Say *the speaker* of a poem, *the narrator* of a story, *the audience* of a play, *the poet* or *Rossetti* for the maker. Use *they* for a critic or reader you do not know.
- Every hard word in a printed old text is glossed under it (one line, *word*: meaning), as the exam does for unseens.

## Depth and tone
- A text chapter on a work out of copyright: **9,000–12,000 words** with its passages, tasks and answers; on a work in copyright 7,000–9,000; half chapters 3,500–4,500 per text. Foundation chapters 5,000–7,000. Skills chapters 7,000–9,000. Exam guides 3,500–5,000.
- Warm, plain, exact. Short sentences. Show a thing in a real line before naming it. Define a term, then use it.
- The student has to **know the book**: a clear account of what happens comes first, with the turning points explained, and never replaces reading: say what to read before each section.
- Every claim about a text rests on a quotation or an exact moment. No list of themes without scenes.
- **One `:::def` per term in the whole course**, in the chapter that first teaches it (`grep -h "^:::def" chapters/*.md`). The packages say which chapter owns which terms. Later chapters recall it in half a sentence with a link; a term needed early gets a short gloss and a link. The gold chapter owns Usurpation, Unities and Epilogue.
- **Difficult subjects** (rape and attempted rape, racism, slavery, suicide, abuse, war) are named plainly and calmly, without detail that is not needed. Say in the opening box that the text deals with them. With suicide (Plath, *Jude the Obscure*): never as an answer or an attraction, never a method;
  read the poem, not the life. Offensive words in a text: say that the text uses a racist word; do not print it.
- Other cultures: no exotic "tribal" background. Use the writer's own country, people and history by name.
- Topics and examples suit 15-year-olds.

## The shape of a text chapter (as the gold chapter does it)
1. `:::why`; before you start (links); warm-up (three questions from earlier chapters).
2. **The text at a glance**: a table (date, form, setting, the exam paper, what is printed), then the story in stages with a figure or widget where structure helps.
3. **The world of the text**: only context that changes a reading; each fact is followed at once by what it does to a line or scene.
4. **People, or voices**: how each is made (what they say, how they speak, what others say, what they do), not a list of adjectives.
5. **Methods**: dramatic, poetic or narrative, each on a real moment.
6. **Concerns**: three to five, as questions the text asks, each with evidence that pulls both ways.
7. **A passage read closely**: the passage, then a slow reading in steps, from "what is happening" to "what it adds".
8. **The (b) question** and **the (a) question**: the marking pattern below, at least one of them with a full model essay, the other with a plan and the opening and one paragraph.
9. **Other readers**: AS chapters briefly ("not marked at AS, but it sharpens your view"); A Level chapters fully: two or three real critics or productions, what each sees, what it misses, how to use it in a sentence.
10. **A quotation bank**: 15–25 short exact quotations with place and what each can prove (copyright texts: "find these moments" with the place, no words). Closed book: say how to learn them.
11. Practice (`:::try`), stretch, `:::quiz`, checklist, recap, links, `Next:`.

## Marking pattern (levels, not points)
Never use point tokens (`[M1]`, `[B1]`). Cambridge gives **one mark out of 25** for all the objectives together: never split it per objective. Every chapter that teaches an exam question shows:
1. **The task**, worded like the real paper (FACTS.md "How the questions are worded"), "(25 marks)", with the time: 60 minutes: 10 to read and plan, 45 to write, 5 to check.
2. **A plan**: the answer in one sentence (thesis), then three to five steps of an argument, each with its evidence.
3. **One paragraph through the levels**: the same point at Level 3, 4, 5 and 6 (add Level 2 in the foundations), each followed by one or two lines on what holds it back or lifts it.
4. **A full model essay** in blockquotes (`> …`), one paragraph at a time, each followed by `**Margin · AO1:** … **AO2:** …` naming what earns credit. **750–950 words** (the gold essay has about 860): what a fast, prepared student can write in 45 minutes (18–20 words a minute). Close with **The mark**: level, mark out of 25 and the reason, and what would still improve it.
5. **A weak paragraph repaired** (`:::eg Spot the error: …`): what is wrong line by line, then the repair with the same evidence.
6. **Practice**: `Q: [25 marks] ★★★ …`, hints, and an answer that gives possible points under headings, one model paragraph and how to mark yourself. A task without a full essay carries no marks.
- In short graded paragraphs use margin tokens at the end of a sentence: `[AO2]`, `[AO1 AO3]`, `[L5]`.
- Level names (FACTS.md): 6 perceptive and assured, 5 confident and thorough, 4 sound and competent, 3 straightforward and partial, 2 basic and limited, 1 generalised and restricted. Descriptors only in **our own words**.
- Model essays sound like a very good 18-year-old, not a professor. Quotations in them are what a student can remember: two to eight words. In a (b) essay they may be longer because the passage is printed.
- **AS (b)** answers stay with the passage and use the rest of the text to deepen it. **A Level (b)** answers must join passage and whole text in nearly every paragraph, and every A Level essay weighs at least two other readings (AO5).
- Banned in model answers, and gently mocked elsewhere: "engages the reader", "makes the reader want to read on", "paints a vivid picture", "flows", "relatable", "the poet uses enjambement" with nothing after it.

## Critics, productions and context
- AO5 needs real readers. Name a critic only if you opened a page of theirs or a reliable account of their argument (university, encyclopedia, journal abstract, publisher), and give the source in your notes. Paraphrase; quote only out-of-copyright critics (Hazlitt, Coleridge, Johnson) from a local file.
- A production counts when you opened a review, the company's page or a film record: say company, director, year and one choice that changes the meaning.
- "Some readers feel…" is fine for a view the evidence invites, but say what in the text supports it.
- A critic must be possible for the date. No Freud on what Shakespeare meant; Freud on what a modern reader sees is allowed.
- Context: never a paragraph of biography. The test: "Which line do I now read differently?"

## Check scripts
`checks/<id>.py` uses `data/litcheck.py` (read its header and `checks/englit.tempest.py`): every quotation, act.scene.line places, printed passages, model essay lengths, sums and counts (`n lines`, `n times`), dates used twice. Copyright chapters use `c.short({...})`.
Foundation chapters check their quotations and counts too (syllables, stresses, rhyme schemes: recount every one).

## Other rules
- `:::board`: one box, one sure difference (AQA 7712 is a UK board: its A Level has two exams and coursework). Leave it out if you are not sure.
- Paper guides point to real papers by date and component; never reproduce Cambridge's questions, passages or mark schemes. No predicted questions, no "how often this comes up".
- The words of a link to a chapter are its title or the first part of it. Warm-ups name their chapter with `(#id)`. `Next:` follows course.json order.
- A quiz explanation names an option by its words, never by its place.
- Figures: hand SVG (plot map, family tree, stage plan, rhyme scheme); label everything; never decorative. Read the figure rules in kit/STYLE.md and check coordinates with Python.
- Widgets: only those in the packages. `lit-annotate` (built in P1) and `lit-scan` (P2) read their sets from `window.LitAnnotate` and `window.LitScan`: to reuse one, add `widgets/<widget>-<set>.js` that only adds a set, and probe it with `data-set`. If the widget is not built yet, write the set in the format of the package P1 or P2 spec and leave the probe to the reviewer (say so in your notes).

## Links for `:::links` (use only these, plus a page you opened and checked yourself; end the block with "Links checked 31 December 2026.")
**papers** · [9695 past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-english-literature-9695/past-papers/) · [9695 syllabus page](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-english-literature-9695/)
**practise** · [Seneca revision notes](https://senecalearning.com/en-gb/revision-notes) · [Save My Exams, A Level English Literature](https://www.savemyexams.com/a-level/english-literature/) (some pages paid) · [For Better For Verse](https://prosody.lib.virginia.edu/) (practise scansion) · [LitCharts](https://www.litcharts.com/) (summaries, some paid) · [StudySmarter: English Literature](https://www.studysmarter.co.uk/explanations/english-literature/) · [RSC Shakespeare Learning Zone](https://www.rsc.org.uk/shakespeare-learning-zone)
**watch / listen** · [Crash Course Literature](https://www.youtube.com/playlist?list=PL8dPuuaLjXtOeEc9ME62zTfqc0h6Pe8vb) · [National Theatre on YouTube](https://www.youtube.com/@NationalTheatre) · Oxford podcasts: [Approaching Shakespeare](https://podcasts.ox.ac.uk/series/approaching-shakespeare), [Great Writers Inspire](https://podcasts.ox.ac.uk/series/great-writers-inspire), [The Tempest](https://podcasts.ox.ac.uk/tempest-0) · [LibriVox](https://librivox.org/) (free audiobooks) · [Poetry Archive](https://poetryarchive.org/) (poets reading) · [Ocean Vuong, On Being](https://onbeing.org/programs/ocean-vuong-a-life-worthy-of-our-breath-2022/) · BBC In Our Time: [The Tempest](https://www.bbc.co.uk/programmes/b03h6px5), [Aphra Behn](https://www.bbc.co.uk/programmes/b0977v4t), [Christina Rossetti](https://www.bbc.co.uk/programmes/b017mvwy), [Henry IV Part 1](https://www.bbc.co.uk/programmes/m002qth3), [Shakespeare's Sonnets](https://www.bbc.co.uk/programmes/m000x6tr), [Chaucer](https://www.bbc.co.uk/programmes/p003hycq), [Middlemarch](https://www.bbc.co.uk/programmes/b09z1dd7), [The Later Romantics](https://www.bbc.co.uk/programmes/p004y24r), [Tragedy](https://www.bbc.co.uk/programmes/p005464v), [The Sonnet](https://www.bbc.co.uk/programmes/p00547gy), [Literary Modernism](https://www.bbc.co.uk/programmes/p00547fv), [Dickens](https://www.bbc.co.uk/programmes/p00547hx), [The Novel](https://www.bbc.co.uk/programmes/p005463z), [Edgar Allan Poe](https://www.bbc.co.uk/programmes/m001svfv)
**read / explore** · [Folger: Shakespeare's works](https://www.folger.edu/explore/shakespeares-works/) (add /the-tempest/, /henry-iv-part-1/, /the-taming-of-the-shrew/, /the-winters-tale/) · [Shakespeare Documented](https://shakespearedocumented.folger.edu/) · [Shakespeare's Globe: Shakespeare's world](https://www.shakespearesglobe.com/discover/shakespeares-world/) · [Shakespeare Birthplace Trust](https://www.shakespeare.org.uk/explore-shakespeare/) · [Project Gutenberg](https://www.gutenberg.org/) · [Poets.org](https://poets.org/) and its [glossary](https://poets.org/glossary), [Bishop](https://poets.org/poet/elizabeth-bishop), [Plath](https://poets.org/poet/sylvia-plath), [Vuong](https://poets.org/poet/ocean-vuong) · [Poetry Archive glossary](https://poetryarchive.org/glossary/) · [Victorian Web](https://victorianweb.org/), [Rossetti there](https://victorianweb.org/authors/crossetti/index.html) · [Luminarium](https://www.luminarium.org/) (Chaucer to 1700) · [Writers Inspire](https://writersinspire.org/) · [British Library](https://www.bl.uk/) · [V&A Theatre and Performance](https://www.vam.ac.uk/collections/theatre-performance) · [Katherine Mansfield Society](https://katherinemansfieldsociety.org/) · [Jane Austen Society of North America](https://jasna.org/) · [Thomas Hardy Society](https://www.hardysociety.org/) · Nobel Prize: [Coetzee's lecture](https://www.nobelprize.org/prizes/literature/2003/coetzee/lecture/), [Soyinka](https://www.nobelprize.org/prizes/literature/1986/soyinka/biographical/), [Steinbeck](https://www.nobelprize.org/prizes/literature/1962/steinbeck/biographical/) · [The Paris Review interviews](https://www.theparisreview.org/interviews) (some paid) · [Purdue OWL: writing about literature](https://owl.purdue.edu/owl/subject_specific_writing/writing_in_literature/index.html) · [UNC Writing Center](https://writingcenter.unc.edu/tips-and-tools/literature-fiction/) · [Oxford English Dictionary](https://www.oed.com/)

Links checked 31 December 2026. Good sites that refuse automatic checks, so name them in the text without a link: Poetry Foundation, Harvard's Geoffrey Chaucer Website, Encyclopaedia Britannica, SparkNotes, Faber.

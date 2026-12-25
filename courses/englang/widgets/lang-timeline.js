/* lang-timeline: the story of English since 1450 (englang.change).
   data-focus = all | print | people | words  (which lane is shown first)
   Modes: a timeline in three lanes, and "Date this text" (8 lines written for this course; pick a 50-year band).

   Sources for dates (opened 25 December 2026):
   - FACTS.md "Facts for language change": Caxton c.1476; King James Bible 1611; Cawdrey 1604 (2,543 headwords);
     Johnson 1755; long s: new type dropped it from the mid-1790s, The Times on 10 September 1803.
   - English Wikipedia: Tyndale Bible (New Testament 1526); Great Bible (1539); Jamestown (1607); Royal Society
     (28 November 1660); London Gazette (first as The Oxford Gazette, 7 November 1665); Jonathan Swift (Proposal, 1712);
     Battle of Plassey (1757); Robert Lowth (grammar 1762); First Fleet (1788); Lindley Murray (grammar 1795);
     Webster's Dictionary (1828); Uniform Penny Post (1840); Elementary Education Act 1870; Invention of the telephone
     (Bell's patent application, 1876); Oxford English Dictionary (publication from 1884); BBC (1922); BBC Advisory
     Committee on Spoken English (1926 to 1939); A Dictionary of Modern English Usage (1926); HMT Empire Windrush (1948);
     Webster's Third (1961); Ms. magazine (co-founded 1971); World Wide Web (1991); SMS (first message 3 December 1992);
     British National Corpus (1991 to 1994); iPhone (2007); Emoji (Oxford word of the year 2015); Liverpool and
     Manchester Railway (opened 15 September 1830); Television licensing in the UK (radio licence, 1920s).
   - Wikipedia, "Google (verb)": google as a verb first recorded 1998.
   - Thomas Wilson, The Arte of Rhetorique, 1553 (EEBO-TCP transcription). */
(function () {
  'use strict';

  const LANES = { print: 'Print and technology', people: 'People and power', words: 'Dictionaries and rules' };
  const SHORT = { print: 'Print', people: 'Power', words: 'Rules' };
  const ORDER = ['print', 'people', 'words'];

  // [year, lane, title, two sentences, what it did to English]
  const EVENTS = [
    [1476, 'print', 'Caxton sets up a printing press', 'William Caxton began printing in Westminster in about 1476. His books could reach many more readers than hand copying ever had.', 'Printers had to choose spellings and forms, and the choices of London printers began to spread.'],
    [1526, 'print', 'Tyndale\'s New Testament is printed', 'William Tyndale\'s English New Testament was printed abroad in 1526. Copies were smuggled into England.', 'It put the Bible into everyday English and shaped the phrasing of later versions.'],
    [1539, 'people', 'The Great Bible is read in churches', 'Henry VIII authorised an English Bible to be read aloud in church services. It was printed partly in Paris and finished in London in 1539.', 'One English text began to be heard across the country.'],
    [1553, 'words', 'Wilson attacks inkhorn terms', 'Thomas Wilson\'s handbook on persuasive speaking told readers to avoid strange learned words. He wrote a mock letter full of them.', 'It shows that borrowing from Latin and Greek was already controversial.'],
    [1604, 'words', 'Cawdrey\'s list of hard words', 'Robert Cawdrey\'s A Table Alphabeticall is usually called the first English dictionary. It explained 2,543 hard words, mostly borrowed ones.', 'English vocabulary had grown so fast that readers needed help.'],
    [1607, 'people', 'Jamestown is settled in Virginia', 'English settlers began a lasting colony at Jamestown. English now had a second home across an ocean.', 'American and British English began to change along different paths.'],
    [1611, 'print', 'The King James Bible', 'A new English translation was published and read aloud in churches for centuries. It was printed in black letter.', 'Its rhythms and phrases became part of everyday English, and it kept -eth forms alive.'],
    [1660, 'people', 'The Royal Society is founded', 'A society for science was founded in London. Its members wanted clear reports of experiments.', 'It encouraged a plainer style of scientific writing and new technical words.'],
    [1665, 'print', 'The Oxford Gazette, later The London Gazette', 'A printed newspaper began, first under the name of Oxford. It is often called the oldest surviving English newspaper.', 'Regular news in print carried the same forms to many readers.'],
    [1712, 'words', 'Swift proposes fixing the language', 'Jonathan Swift asked for an official body to correct and settle English. No academy was set up.', 'It shows the wish to stop change, which linguists still study as an attitude.'],
    [1755, 'words', 'Johnson\'s Dictionary', 'Samuel Johnson published a large dictionary with meanings and quotations from real writers. It took years to make.', 'It steadied spelling and recorded how words were used.'],
    [1757, 'people', 'Battle of Plassey', 'The East India Company\'s victory led to British rule in Bengal. English became a language of power in South Asia.', 'Contact brought South Asian words into English and pressed many people to learn it.'],
    [1762, 'words', 'Lowth\'s grammar', 'Robert Lowth published A Short Introduction to English Grammar. It told readers which constructions to use.', 'Prescriptive rules shaped school grammar for a long time.'],
    [1788, 'people', 'British settlement in Australia', 'The First Fleet arrived in New South Wales. English met many Aboriginal languages.', 'English took in names for plants, animals and places, and a new variety of English grew.'],
    [1795, 'words', 'Murray\'s English Grammar', 'Lindley Murray published a school grammar that was widely used. It drew on earlier grammarians.', 'It spread rules about correct usage into classrooms.'],
    [1803, 'print', 'The Times drops the long s', 'New type had begun to drop the long s in the mid-1790s, and The Times changed on 10 September 1803. Handwriting kept it longer.', 'A printed text with long s is probably from before about 1800.'],
    [1828, 'words', 'Webster\'s American Dictionary', 'Noah Webster published An American Dictionary of the English Language. He favoured simpler American spellings.', 'It helped to make American spelling distinct.'],
    [1840, 'print', 'The Penny Post', 'Cheap postage meant that many more people could send letters. Writing became part of ordinary life.', 'Letter styles, polite formulas and spelling spread more widely.'],
    [1870, 'people', 'Education Act (England and Wales)', 'The Act began to bring elementary schooling within reach of every child. Attendance became compulsory everywhere in 1880.', 'Schools spread one written standard and often discouraged local speech.'],
    [1876, 'print', 'The telephone', 'Alexander Graham Bell applied for a patent on the telephone. Voices could now travel by wire.', 'New words and new habits of talking at a distance followed.'],
    [1884, 'words', 'First part of the Oxford English Dictionary', 'A historical dictionary began to appear in parts, showing how words had changed. The full work was finished in 1928.', 'It gave scholars dated evidence for the history of words.'],
    [1914, 'people', 'The First World War', 'Soldiers from many regions and countries served together. A second world war followed in 1939.', 'War mixed accents and brought words such as tank and blitz into daily use.'],
    [1922, 'print', 'The BBC begins', 'Radio broadcasting reached homes across Britain. Millions heard the same announcers.', 'One style of speech became familiar to very large audiences.'],
    [1926, 'words', 'Advice on usage and speech', 'H. W. Fowler published his guide to usage, and the BBC set up a committee on spoken English. The committee lasted until 1939.', 'Both tried to advise on what sounded and read correctly.'],
    [1948, 'people', 'Empire Windrush arrives', 'The ship brought passengers from the Caribbean to Britain. Many more people followed from the Caribbean, South Asia and Africa.', 'New varieties of English and new words fed into British city speech.'],
    [1961, 'words', 'Webster\'s Third', 'A large American dictionary reported how people actually used words. Some critics said it was too permissive.', 'It opened a public quarrel between describing and prescribing.'],
    [1971, 'people', 'Ms magazine begins', 'A feminist magazine took the title Ms. Campaigns for equality changed how people addressed and named one another.', 'Ms and job words such as chairperson and firefighter became common.'],
    [1991, 'print', 'The World Wide Web goes public', 'The Web became available beyond the laboratory where it was made. Anyone with a connection could publish.', 'New words and new, informal forms of writing spread fast.'],
    [1992, 'print', 'The first text message', 'The first SMS message said Merry Christmas and was sent over a British network. Messages later had to be short and quick to type.', 'Clipped forms and initialisms became common.'],
    [1994, 'words', 'The British National Corpus', 'A large collection of British English, gathered from 1991, was completed. Linguists could now count forms.', 'Claims about change could be tested with data.'],
    [2007, 'print', 'The first iPhone', 'A phone that was also a small computer went on sale. Writing, pictures and video moved into people\'s pockets.', 'Writing often mixes text, emoji and images.'],
    [2015, 'words', 'An emoji is named word of the year', 'Oxford Dictionaries chose the face with tears of joy as its word of the year. It was a picture, not a word.', 'It shows that images had become part of how people write.']
  ];

  // features you would expect in a text of each period: [from year, name, spelling and letters, grammar, words]
  const PERIODS = [
    [1450, 'Late Middle English, 1450 to 1499', 'Very variable spelling; y often written for i (yf); u and v chosen by position.', '-eth and -es endings vary by region; thou and ye; no do needed in questions.', 'Many French and Latin words already; regional variants such as egges and eyren.'],
    [1500, 'Early Modern English, 1500s', 'Variable spelling; final -e; u/v and i/j by position; long s in print.', '-eth common beside -s; thou to friends and children; questions and negatives often without do.', 'A rush of Latin and Greek borrowings and the inkhorn quarrel.'],
    [1600, 'Early Modern English, 1600s', 'Spelling slowly settles; u/v and i/j take modern roles from the 1630s; long s; capitals on many nouns.', '-s gains on -eth; thou sounds old-fashioned or literary by about 1650; do becoming usual.', 'Lists of hard words; new words from contact with other lands.'],
    [1700, 'Late Modern English, 1700s', 'Print spelling largely fixed; long s until the 1790s; capitals on nouns early in the century.', 'Long, balanced sentences; grammar books lay down rules.', 'Polite, refined vocabulary; words from trade and empire; new scientific words.'],
    [1800, 'Late Modern English, 1800s', 'Standard spelling; no long s in new print after about 1800.', 'Formal sentences with many clauses; polite formulas such as begs to inform.', 'Industry and science (railway, photograph, scientist); words from across the empire.'],
    [1900, 'Present-day English, 1900s', 'Standard spelling in print.', 'Shorter sentences; contractions and informal address grow in print, adverts and broadcasting.', 'War and broadcasting words; American influence; fairer job titles from the 1960s and 1970s.'],
    [1990, 'Present-day English, 1990 to now', 'Standard spelling in formal writing; deliberate shortcuts online (pls, 2nite) and emoji.', 'Fragments, light punctuation and typed talk in messages.', 'Internet words (google, wifi, selfie), blends, clippings and initialisms.']
  ];

  const BANDS = [1450, 1500, 1550, 1600, 1650, 1700, 1750, 1800, 1850, 1900, 1950, 2000];
  const bandName = b => b + ' to ' + (b + 49);

  // lines written for this course; best = the strongest answer, also = defensible answers
  const QUIZ = [
    { line: 'I praye yow sende me word by the brynger herof how my moder fareth, and yf she hath receyued the cloth.', best: 1450, also: [1500],
      clues: ['y is used where we write i (yf, brynger).', 'moder has d where we have th.', 'fareth and hath carry the -eth ending.', 'receyued uses u for the sound of v.'],
      why: 'These forms point to the late 1400s or early 1500s. They cannot be told apart more finely than that.' },
    { line: 'The Tobacco newly brought from Virginia is to be had at the signe of the Blacke Bull, where thou mayst haue an ounce for two shillings.', best: 1600, also: [],
      clues: ['Virginia became an English colony from 1607, so the line is not earlier.', 'haue with u for v belongs before about the 1630s.', 'thou, signe and Blacke with final -e fit Early Modern spelling.'],
      why: 'The colony gives the earliest date and the u for v gives a latest one.' },
    { line: 'Juſt publiſhed, and ſold by all Bookſellers, A New Treatiſe on the Management of Bees, with Directions how to preſerve them through the Winter. Price One Shilling.', best: 1700, also: [1750],
      clues: ['The long s (ſ) points to print before about 1800.', 'Capitals on common nouns (Bees, Winter) are an eighteenth-century habit, strongest early.', 'The spelling is otherwise modern.'],
      why: 'The first half of the century is the best bet, but the second half is defensible.' },
    { line: 'Our new Steam Carriages now convey Passengers from Liverpool to Manchester in under two hours. Apply at the Railway Office.', best: 1800, also: [],
      clues: ['The Liverpool and Manchester Railway opened in 1830.', 'The word new suggests the line had not long been open.', 'No long s, although some capitals remain.'],
      why: 'A named event is the safest clue you can have.' },
    { line: 'Mr Ellis has had a telephone fitted at the shop, and we are all invited round on Saturday to hear it speak.', best: 1850, also: [1900],
      clues: ['The telephone was patented in 1876, so the line is not earlier.', 'Being invited to hear it speak suggests it was still a novelty.'],
      why: 'Soon after 1876 is most likely. A village might still have been amazed after 1900.' },
    { line: 'Listeners are reminded that the wireless licence must be renewed at the Post Office before the end of the month.', best: 1900, also: [1950],
      clues: ['wireless means a radio set here.', 'A licence for receiving radio dates from the 1920s in Britain.', 'The formal passive (are reminded) is typical of official notices.'],
      why: 'Wireless in this meaning is mainly from the first half of the century, although radio licences lasted later.' },
    { line: 'Ms Rivera, our new chairperson, will open the meeting. Please fax your apologies to the secretary by Friday.', best: 1950, also: [],
      clues: ['Ms spread in the 1970s.', 'chairperson is a fairer replacement for chairman.', 'fax was everyday office technology in the last decades of the century.'],
      why: 'Social change and technology both point to the later twentieth century.' },
    { line: 'omg the wifi is down AGAIN 😭 can someone google the number for the landlord? dm me x', best: 2000, also: [],
      clues: ['google as a verb is first recorded in 1998.', 'wifi and dm belong to the internet age.', 'Lower case, an emoji and capitals for stress are features of messaging.'],
      why: 'A new thing or a new word fixes the earliest date.' }
  ];

  W.register('lang-timeline', function (el, opts) {
    const { body } = W.frame(el, 'English since 1450: timeline and dating', 'Step through the events, then date eight lines');
    const raw = (opts.focus || 'all').toLowerCase();
    const focus0 = raw === 'all' || LANES[raw] ? raw : 'all';
    const h = W.h;
    if (raw !== focus0) body.append(h('div', { class: 'w-err', text: 'Unknown data-focus "' + raw + '": showing all lanes.' }));

    let mode = 'line', focus = focus0, cur = 0;
    let q = 0, picked = null, first = {}, done = false;

    function tabs(label, items, onPick) {
      const row = h('div', { class: 'w-tabs', role: 'group', 'aria-label': label, style: { flexWrap: 'wrap' } });
      const btns = items.map(([key, text]) => {
        const b = h('button', { type: 'button', class: 'w-tab', text: text, onclick: () => onPick(key) });
        row.append(b);
        return [key, b];
      });
      return { el: row, set: k => btns.forEach(([key, b]) => b.setAttribute('aria-pressed', String(key === k))) };
    }

    const modeTabs = tabs('Mode', [['line', 'Timeline'], ['date', 'Date this text']], m => { mode = m; show(); });
    body.append(modeTabs.el);

    /* ---------- timeline ---------- */
    const lineBox = h('div', {});
    const dateBox = h('div', {});
    body.append(lineBox, dateBox);

    const laneTabs = tabs('Lanes shown', [['all', 'All'], ...ORDER.map(k => [k, LANES[k]])], k => {
      focus = k;
      const vis = visible();
      if (!vis.includes(cur)) cur = vis.find(i => EVENTS[i][0] >= EVENTS[cur][0]) ?? vis[vis.length - 1];
      render();
    });
    lineBox.append(laneTabs.el);

    const visible = () => EVENTS.map((e, i) => i).filter(i => focus === 'all' || EVENTS[i][1] === focus);

    let geo = [];
    const cv = W.canvas(lineBox, {
      height: 118,
      label: 'Timeline from 1450 to 2030',
      describe: () => {
        const e = EVENTS[cur];
        return 'Three lanes of events from 1450 to 2030. ' + visible().length + ' events are shown. Selected: ' + e[0] + ', ' + e[2] + '.';
      },
      draw: (ctx, w, hh, c) => {
        geo = [];
        if (w <= 0 || hh <= 0) return;
        const L = 50, R = 10;
        const X = y => L + (y - 1450) / (2030 - 1450) * (w - L - R);
        const laneY = k => 18 + ORDER.indexOf(k) * 30;
        ctx.clearRect(0, 0, w, hh);
        ctx.font = '12px ' + c.font;
        ctx.textBaseline = 'middle';
        ORDER.forEach(k => {
          const on = focus === 'all' || focus === k;
          ctx.fillStyle = on ? c.ink2 : c.ink3;
          ctx.textAlign = 'left';
          ctx.fillText(SHORT[k], 4, laneY(k));
          ctx.strokeStyle = c.rule;
          ctx.lineWidth = 1;
          ctx.beginPath(); ctx.moveTo(L, laneY(k)); ctx.lineTo(w - R, laneY(k)); ctx.stroke();
        });
        const step = w < 420 ? 200 : 100;
        ctx.textAlign = 'center';
        ctx.fillStyle = c.ink3;
        for (let y = 1500; y <= 2000; y += step) {
          ctx.fillText(String(y), X(y), 106);
          ctx.strokeStyle = c.rule;
          ctx.beginPath(); ctx.moveTo(X(y), 94); ctx.lineTo(X(y), 99); ctx.stroke();
        }
        const sel = EVENTS[cur];
        ctx.strokeStyle = c.sc2 || c.sc;
        ctx.setLineDash([3, 3]);
        ctx.beginPath(); ctx.moveTo(X(sel[0]), 6); ctx.lineTo(X(sel[0]), 94); ctx.stroke();
        ctx.setLineDash([]);
        EVENTS.forEach((e, i) => {
          const on = focus === 'all' || e[1] === focus;
          const x = X(e[0]), y = laneY(e[1]);
          ctx.fillStyle = on ? c.sc : c.rule2 || c.rule;
          ctx.beginPath(); ctx.arc(x, y, on ? 4 : 2.5, 0, 7); ctx.fill();
          if (i === cur) {
            ctx.strokeStyle = c.ink; ctx.lineWidth = 2;
            ctx.beginPath(); ctx.arc(x, y, 8, 0, 7); ctx.stroke();
          }
          if (on) geo.push([x, y, i]);
        });
      }
    });
    cv.cv.addEventListener('click', ev => {
      const r = cv.cv.getBoundingClientRect();
      const x = ev.clientX - r.left, y = ev.clientY - r.top;
      let best = null, d = 1e9;
      geo.forEach(([gx, gy, i]) => { const dd = Math.hypot(gx - x, gy - y); if (dd < d) { d = dd; best = i; } });
      if (best !== null && d < 20) { cur = best; render(); }
    });

    const nav = h('div', { class: 'w-row', style: { alignItems: 'center', gap: '10px' } });
    const prev = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: '◀ Earlier', 'aria-label': 'Previous event', onclick: () => stepBy(-1) });
    const next = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Later ▶', 'aria-label': 'Next event', onclick: () => stepBy(1) });
    const count = h('span', { class: 'w-lab', 'aria-live': 'polite' });
    nav.append(prev, next, count);
    lineBox.append(nav);

    const card = h('div', { 'aria-live': 'polite', style: { border: '1px solid var(--rule)', borderRadius: '8px', padding: '10px 12px', margin: '8px 0', background: 'var(--card)' } });
    lineBox.append(card);
    const feat = h('div', { style: { margin: '8px 0' } });
    lineBox.append(feat);

    const listHead = h('p', { class: 'w-lab', text: 'All events in this view (choose one)' });
    const list = h('ol', { 'aria-label': 'Events in date order', style: { listStyle: 'none', padding: '0', margin: '4px 0', maxHeight: '220px', overflowY: 'auto', border: '1px solid var(--rule)', borderRadius: '8px' } });
    lineBox.append(listHead, list);
    const rows = EVENTS.map((e, i) => {
      const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', style: { width: '100%', textAlign: 'left', whiteSpace: 'normal', border: '0' }, onclick: () => { cur = i; render(); } });
      b.textContent = e[0] + ': ' + e[2] + ' (' + LANES[e[1]] + ')';
      const li = h('li', {}, b);
      list.append(li);
      return [li, b];
    });

    function stepBy(d) {
      const vis = visible();
      const at = vis.indexOf(cur);
      const to = at + d;
      if (to < 0 || to >= vis.length) {
        count.textContent = (d < 0 ? 'This is the first event. ' : 'This is the last event. ') + 'Event ' + (at + 1) + ' of ' + vis.length;
        return;
      }
      cur = vis[to];
      render();
    }

    function periodOf(year) {
      let p = PERIODS[0];
      PERIODS.forEach(x => { if (year >= x[0]) p = x; });
      return p;
    }

    function render() {
      const vis = visible();
      const at = vis.indexOf(cur);
      laneTabs.set(focus);
      prev.setAttribute('aria-disabled', String(at <= 0));
      next.setAttribute('aria-disabled', String(at >= vis.length - 1));
      count.textContent = 'Event ' + (at + 1) + ' of ' + vis.length;
      const e = EVENTS[cur];
      card.textContent = '';
      card.append(
        h('p', { class: 'w-lab', text: e[0] + ' · ' + LANES[e[1]], style: { margin: '0' } }),
        h('p', { text: e[2], style: { fontWeight: '700', margin: '4px 0' } }),
        h('p', { text: e[3], style: { margin: '4px 0' } }),
        h('p', { style: { margin: '4px 0 0' } }, h('strong', { text: 'What it did to English: ' }), e[4])
      );
      const p = periodOf(e[0]);
      feat.textContent = '';
      feat.append(h('p', { style: { margin: '0 0 4px', fontWeight: '700' }, text: 'Features you would see in a text of this date (' + p[1] + ')' }));
      const ul = h('ul', { style: { margin: '0', paddingLeft: '18px' } });
      [['Spelling and letters', p[2]], ['Grammar', p[3]], ['Words', p[4]]].forEach(([k, v]) => ul.append(h('li', {}, h('strong', { text: k + ': ' }), v)));
      feat.append(ul);
      rows.forEach(([li, b], i) => {
        const on = vis.includes(i);
        li.style.display = on ? '' : 'none';
        b.setAttribute('aria-current', i === cur ? 'true' : 'false');
        b.style.fontWeight = i === cur ? '700' : '400';
        b.textContent = (i === cur ? '▶ ' : '') + EVENTS[i][0] + ': ' + EVENTS[i][2] + ' (' + LANES[EVENTS[i][1]] + ')';
      });
      const li = rows[cur][0];
      if (list.clientHeight && li.offsetParent) {
        const lr = list.getBoundingClientRect(), ir = li.getBoundingClientRect();
        if (ir.top < lr.top || ir.bottom > lr.bottom) list.scrollTop += ir.top - lr.top - 40;
      }
      cv.redraw();
    }

    /* ---------- date this text ---------- */
    const qHead = h('p', { style: { fontWeight: '700', margin: '8px 0 4px' } });
    const qLine = h('blockquote', { style: { margin: '0 0 8px', padding: '8px 12px', borderLeft: '4px solid var(--sc)', background: 'var(--card)' } });
    const qAsk = h('p', { class: 'w-lab', text: 'Pick the 50-year band' });
    const qBands = h('div', { class: 'w-row', role: 'group', 'aria-label': 'Fifty-year bands', style: { gap: '6px' } });
    const bandBtns = BANDS.map(b => {
      const btn = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: bandName(b), 'aria-pressed': 'false', onclick: () => choose(b) });
      qBands.append(btn);
      return [b, btn];
    });
    const qOut = h('div', { 'aria-live': 'polite', style: { margin: '8px 0' } });
    const qNav = h('div', { class: 'w-row', style: { gap: '8px', alignItems: 'center' } });
    const qBack = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: '◀ Previous line', onclick: () => go(-1) });
    const qNext = h('button', { type: 'button', class: 'btn btn-sm', text: 'Next line ▶', onclick: () => go(1) });
    const qScore = h('span', { class: 'w-lab', 'aria-live': 'polite' });
    qNav.append(qBack, qNext, qScore);
    dateBox.append(qHead, qLine, qAsk, qBands, qOut, qNav,
      h('p', { class: 'w-note', text: 'All eight lines were written for this course. Find the newest thing first, then look for features of print and grammar.' }));

    const rightFirst = () => Object.values(first).filter(Boolean).length;

    function go(d) {
      if (done) { q = 0; first = {}; done = false; picked = null; renderQ(); return; }
      if (d > 0 && q === QUIZ.length - 1) { done = true; renderQ(); return; }
      const t = q + d;
      if (t < 0) { qScore.textContent = 'This is the first line.'; return; }
      q = t; picked = null; renderQ();
    }

    function choose(b) {
      if (done) return;
      picked = b;
      const it = QUIZ[q];
      if (!(q in first)) first[q] = b === it.best || it.also.includes(b);
      renderQ();
    }

    function renderQ() {
      const it = QUIZ[q];
      bandBtns.forEach(([b, btn]) => btn.setAttribute('aria-pressed', String(!done && b === picked)));
      qOut.textContent = '';
      // on the score page the bands and Previous have nothing to do: hide them
      [qAsk, qBands, qBack].forEach(x => { x.style.display = done ? 'none' : ''; });
      if (done) {
        qHead.textContent = 'Finished';
        qLine.textContent = 'You answered ' + rightFirst() + ' of ' + QUIZ.length + ' with a right or defensible band at the first try.';
        qNext.textContent = 'Start again';
        qScore.textContent = '';
        return;
      }
      qHead.textContent = 'Line ' + (q + 1) + ' of ' + QUIZ.length;
      qLine.textContent = it.line;
      qNext.textContent = q === QUIZ.length - 1 ? 'See my score ▶' : 'Next line ▶';
      qScore.textContent = 'Right or defensible at first try: ' + rightFirst() + ' of ' + Object.keys(first).length + ' answered';
      if (picked === null) return;
      const best = picked === it.best, ok = it.also.includes(picked);
      let head;
      if (best) head = '✓ Yes: ' + bandName(it.best) + ' is the strongest answer.';
      else if (ok) head = '✓ Defensible: ' + bandName(picked) + ' is possible, but ' + bandName(it.best) + ' is stronger.';
      else head = '✗ Not that band: it is too ' + (picked < it.best ? 'early' : 'late') + '. The strongest answer is ' + bandName(it.best) + '.';
      const col = best || ok ? 'var(--ok)' : 'var(--red)';
      qOut.append(h('p', { style: { fontWeight: '700', color: col, margin: '0 0 4px' }, text: head }));
      const ul = h('ul', { style: { margin: '0', paddingLeft: '18px' } });
      it.clues.forEach(c => ul.append(h('li', { text: c })));
      qOut.append(ul, h('p', { style: { margin: '6px 0 0' }, text: it.why }));
    }

    function show() {
      modeTabs.set(mode);
      lineBox.style.display = mode === 'line' ? '' : 'none';
      dateBox.style.display = mode === 'date' ? '' : 'none';
      if (mode === 'line') render(); else renderQ();
    }

    cur = visible()[0];
    lineBox.append(h('p', { class: 'w-note', text: 'Try the Dictionaries and rules lane, then step through it with Earlier and Later.' }));
    show();
  });
})();

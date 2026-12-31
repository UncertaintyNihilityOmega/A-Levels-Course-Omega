/* lit-timeline: every set text on a band from 1380 to today, with filters and a "Which came first?" quiz (englit.context).
   data-filter="all|poetry|prose|drama|p1|p2|p3|p4" and data-mode="explore|quiz" set the start. Arrows move between texts. */
(function () {
  'use strict';

  const PERIODS = [
    { k: 'm', name: 'Medieval (to 1500)', short: 'Medieval', from: 1380, to: 1500 },
    { k: 'r', name: 'Renaissance and Civil War (1500–1660)', short: 'Renaissance', from: 1500, to: 1660 },
    { k: 'e', name: 'Restoration and 18th century (1660–1785)', short: '1660–1785', from: 1660, to: 1785 },
    { k: 'ro', name: 'Romantic (1785–1837)', short: 'Romantic', from: 1785, to: 1837 },
    { k: 'v', name: 'Victorian (1837–1901)', short: 'Victorian', from: 1837, to: 1901 },
    { k: 'md', name: 'Modernist and between the wars (1901–1945)', short: 'Modern', from: 1901, to: 1945 },
    { k: 'mc', name: 'Mid-century (1945–1970)', short: '1945–70', from: 1945, to: 1970 },
    { k: 'c', name: 'Since 1970', short: 'Since 1970', from: 1970, to: 2030 }
  ];

  /* id, title, author, date shown, year used for order and place, form, paper, years set, period key, what the period changes */
  const T = [
    ['wife', 'The Wife of Bath’s Prologue and Tale', 'Geoffrey Chaucer', 'about 1390s', 1392, 'poetry', 4, 'both', 'm', 'A woman argues from her own experience against clerks and their books, in an age when learning belonged mostly to churchmen.'],
    ['shrew', 'The Taming of the Shrew', 'William Shakespeare', 'about 1590–92', 1591, 'drama', 3, '2027', 'r', 'A wife passed under her husband’s authority, so the last speech can sound very different to us.'],
    ['henry4', 'Henry IV, Part 1', 'William Shakespeare', 'mid-1590s (printed 1598)', 1596, 'drama', 3, 'both', 'r', 'Who should rule, and by what right, was a live question late in Elizabeth’s reign.'],
    ['sonnets', 'Sonnets (selected)', 'William Shakespeare', 'printed 1609', 1609, 'poetry', 4, 'both', 'r', 'Sonnets usually praised a lady; many of these address a young man, and others a woman who breaks the ideal.'],
    ['tempest', 'The Tempest', 'William Shakespeare', 'performed 1611', 1611, 'drama', 1, 'both', 'r', 'Colonies were news, so an island taken from its people raises the question of who owns a place.'],
    ['winter', 'The Winter’s Tale', 'William Shakespeare', 'about 1610–11', 1610.5, 'drama', 3, '2028', 'r', 'A king’s power over his wife and his subjects is close to unlimited, and that drives the first half.'],
    ['rover', 'The Rover', 'Aphra Behn', '1677', 1677, 'drama', 1, 'both', 'e', 'Actresses had arrived on the public stage, so women played women who choose.'],
    ['mpark', 'Mansfield Park', 'Jane Austen', '1814', 1814, 'prose', 4, 'both', 'ro', 'A great house is supported partly by an estate in Antigua, and a poor cousin depends on the family.'],
    ['byron', 'Selected poetry', 'Lord Byron', 'from the 1800s to 1824', 1815, 'poetry', 4, 'both', 'ro', 'Romantic feeling meets sharp wit: private loss beside public rebellion.'],
    ['cities', 'A Tale of Two Cities', 'Charles Dickens', '1859', 1859, 'prose', 4, '2028', 'v', 'It looks back to the French Revolution while Victorian Britain watched its own poor.'],
    ['rossetti', 'Selected poems', 'Christina Rossetti', 'first volume 1862', 1862, 'poetry', 1, 'both', 'v', 'A devout Anglican weighs earthly love against heaven, at a time when women’s choices were narrow.'],
    ['march', 'Middlemarch', 'George Eliot', '1871–72', 1871, 'prose', 4, '2027', 'v', 'Set just before the Reform Act of 1832 and written forty years later: who may take part, and in what.'],
    ['jude', 'Jude the Obscure', 'Thomas Hardy', '1895', 1895, 'prose', 4, 'both', 'v', 'A working man at the gates of a university, and a couple at odds with the marriage laws and church teaching.'],
    ['kmansfield', 'Selected stories', 'Katherine Mansfield', '1910s to 1920s', 1920, 'prose', 4, 'both', 'md', 'Modernist stories stay inside a mind and seldom stop to explain.'],
    ['waugh', 'A Handful of Dust', 'Evelyn Waugh', '1934', 1934, 'prose', 2, '2027', 'md', 'Between the wars: a comic surface over a society that seems to have lost its bearings.'],
    ['steinbeck', 'The Grapes of Wrath', 'John Steinbeck', '1939', 1939, 'prose', 2, '2028', 'md', 'The Great Depression and drought drive farming families west.'],
    ['bishop', 'Poems', 'Elizabeth Bishop', '1946 to 1970s', 1955, 'poetry', 4, 'both', 'mc', 'Exact, controlled description at a time when many poets wrote openly about themselves.'],
    ['albee', 'Who’s Afraid of Virginia Woolf?', 'Edward Albee', '1962', 1962, 'drama', 1, 'both', 'mc', 'The picture of the happy American marriage is torn apart in one living room.'],
    ['plath', 'Ariel', 'Sylvia Plath', 'published 1965', 1965, 'poetry', 1, 'both', 'mc', 'Written in the early 1960s and published after her death: private feeling turned into performance and myth.'],
    ['soyinka', 'Kongi’s Harvest', 'Wole Soyinka', '1965', 1965.5, 'drama', 3, '2027', 'mc', 'Written a few years after Nigerian independence: power, ceremony and a ruler in a new state.'],
    ['okara', 'Collected Poems (selected)', 'Gabriel Okara', 'poems from the 1950s on', 1953, 'poetry', 4, '2027', 'mc', 'Written as Nigeria moved to independence, where older ways and European ways meet.'],
    ['achebe', 'Collected Poems (selected)', 'Chinua Achebe', 'many from about 1971', 1971, 'poetry', 4, '2028', 'c', 'Many poems are shaped by the Nigerian Civil War of 1967–70.'],
    ['coetzee', 'Waiting for the Barbarians', 'J M Coetzee', '1980', 1980, 'prose', 4, 'both', 'c', 'Written in apartheid South Africa but set in an unnamed empire: the reader supplies the parallel.'],
    ['goodcountry', 'Our Country’s Good', 'Timberlake Wertenbaker', '1988', 1988, 'drama', 3, 'both', 'c', 'A play of 1988 about convicts in Australia in the 1780s who put on a play.'],
    ['abani', 'GraceLand', 'Chris Abani', '2004', 2004, 'prose', 2, '2028', 'c', 'A teenage boy in Lagos looks for a way out of poverty.'],
    ['letts', 'August: Osage County', 'Tracy Letts', '2007', 2007, 'drama', 3, '2028', 'c', 'A family in Oklahoma gathers and comes apart: a modern family drama on a large scale.'],
    ['greig', 'Dunsinane', 'David Greig', '2010', 2010, 'drama', 3, '2028', 'c', 'It takes up the story after Macbeth and asks what an army does once it has won.'],
    ['nottage', 'Sweat', 'Lynn Nottage', '2015', 2015, 'drama', 3, '2027', 'c', 'A working town, Reading in Pennsylvania, where jobs in industry are disappearing.'],
    ['whitehead', 'The Underground Railroad', 'Colson Whitehead', '2016', 2016, 'prose', 2, '2027', 'c', 'A novel of 2016 about slavery, which makes the secret escape network into a real railway.'],
    ['vuong', 'Night Sky with Exit Wounds', 'Ocean Vuong', '2016', 2016.4, 'poetry', 4, 'both', 'c', 'A Vietnamese American poet writes of war’s aftermath, migration and family.'],
    ['ellams', 'Barber Shop Chronicles', 'Inua Ellams', '2017', 2017, 'drama', 1, 'both', 'c', 'Barber shops in African cities and in London on one day: a global present.'],
    ['powers', 'The Overstory', 'Richard Powers', '2018', 2018, 'prose', 4, 'both', 'c', 'Trees and the people who try to save forests, in an age of environmental alarm.'],
    ['winch', 'The Yield', 'Tara June Winch', '2019', 2019, 'prose', 2, 'both', 'c', 'A Wiradjuri writer: land, history and a language being brought back.'],
    ['kunial', 'England’s Green', 'Zaffar Kunial', '2022', 2022, 'poetry', 1, 'both', 'c', 'A poet born in Birmingham asks where belonging is found, partly through words.'],
    ['songs', 'Songs of Ourselves, Volume 2', 'many poets', 'poems from the 1500s to today', 1590, 'poetry', 1, 'both', 'a', 'An anthology: the period is a new question for every poem, so date each one you study.'],
    ['stories', 'Stories of Ourselves, Volume 3', 'many writers', 'stories from the 1830s to today', 1836, 'prose', 2, 'both', 'a', 'An anthology: from Dickens to writers of this century, so each story needs its own date.']
  ];
  const texts = T.map(a => ({ id: a[0], title: a[1], author: a[2], date: a[3], year: a[4], form: a[5], paper: a[6], set: a[7], per: a[8], note: a[9] }));
  const byId = {};
  texts.forEach(t => { byId[t.id] = t; });

  /* "Which came first?": fifteen fixed pairs, the earlier one not always on the same side */
  const PAIRS = [['wife', 'tempest'], ['winter', 'henry4'], ['sonnets', 'rover'], ['mpark', 'rover'], ['byron', 'rossetti'], ['march', 'cities'],
    ['march', 'jude'], ['tempest', 'shrew'], ['waugh', 'steinbeck'], ['albee', 'steinbeck'], ['albee', 'soyinka'], ['goodcountry', 'coetzee'],
    ['greig', 'letts'], ['vuong', 'ellams'], ['powers', 'winch']];

  const FILTERS = [['all', 'All'], ['poetry', 'Poetry'], ['prose', 'Prose'], ['drama', 'Drama'], ['p1', 'Paper 1'], ['p2', 'Paper 2'], ['p3', 'Paper 3'], ['p4', 'Paper 4']];
  const shows = (t, f) => f === 'all' || t.form === f || 'p' + t.paper === f;
  const setWord = t => t.set === 'both' ? '2027 and 2028' : t.set + ' only';

  /* horizontal place of a year, as a fraction of the band: the later centuries are stretched */
  const STOPS = [[1380, 0], [1660, 0.22], [1785, 0.35], [1837, 0.47], [1945, 0.70], [2030, 1]];
  const at = y => {
    for (let i = 1; i < STOPS.length; i++) {
      const a = STOPS[i - 1], b = STOPS[i];
      if (y <= b[0]) return a[1] + (b[1] - a[1]) * (y - a[0]) / (b[0] - a[0]);
    }
    return 1;
  };

  W.register('lit-timeline', function (el, opts) {
    const o = opts || {};
    let filter = FILTERS.some(f => f[0] === o.filter) ? o.filter : 'all';
    let mode = o.mode === 'quiz' ? 'quiz' : 'explore';
    let chosen = 'tempest';
    let pair = 0, score = 0, answered = -1;

    const { body } = W.frame(el, 'Set texts through time', 'From Chaucer to today');
    const badFilter = o.filter && !FILTERS.some(f => f[0] === o.filter);
    if (badFilter) body.appendChild(W.h('p', { class: 'w-err' }, 'The starting filter “' + o.filter + '” is not one of the choices, so all texts are shown.'));

    const modes = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Choose a view', style: { marginBottom: '8px' } });
    const modeBtns = [['explore', 'Explore'], ['quiz', 'Which came first?']].map(m => {
      const b = W.h('button', { type: 'button', class: 'w-tab', onclick: () => { mode = m[0]; draw(); } }, m[1]);
      modes.appendChild(b);
      return [m[0], b];
    });
    body.appendChild(modes);
    const explore = W.h('div', {});
    const quiz = W.h('div', {});
    body.appendChild(explore);
    body.appendChild(quiz);

    /* ---- explore ---- */
    const stretched = W.h('span', {}, ' After 1660 the band is stretched, so equal widths are not equal numbers of years.');
    explore.appendChild(W.h('p', { class: 'w-note' }, 'Choose a paper or a form, then a text. The arrow keys move from text to text.', stretched));
    const filterRow = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Show which texts', style: { flexWrap: 'wrap', marginBottom: '8px' } });
    const filterBtns = FILTERS.map(f => {
      const b = W.h('button', {
        type: 'button', class: 'w-tab',
        onclick: () => {
          filter = f[0];
          const vis = visible();
          if (!vis.some(t => t.id === chosen)) chosen = vis[0].id;
          draw();
          W.say(el, f[1] + ': ' + vis.length + ' texts shown.');
        }
      }, f[1]);
      filterRow.appendChild(b);
      return [f[0], b];
    });
    explore.appendChild(filterRow);

    const bandHolder = W.h('div', {});
    explore.appendChild(bandHolder);
    const band = W.canvas(bandHolder, {
      height: 170, label: 'Time band of the set texts',
      describe: () => visible().length + ' texts marked between 1380 and today. Chosen: ' + byId[chosen].title + ', ' + byId[chosen].date + '.',
      draw: (ctx, w, h, c) => {
        if (w <= 0 || h <= 0) return;
        const L = 8, R = w - 8, X = y => L + at(y) * (R - L);
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        PERIODS.forEach((p, i) => {
          const x0 = X(p.from), x1 = X(p.to);
          ctx.fillStyle = i % 2 ? c.card : c.hl;
          ctx.globalAlpha = i % 2 ? 1 : 0.35;
          ctx.fillRect(x0, 4, x1 - x0, 40);
          ctx.globalAlpha = 1;
          ctx.strokeStyle = c.rule;
          ctx.strokeRect(x0, 4, x1 - x0, 40);
          ctx.fillStyle = c.ink;
          ctx.font = '11px ' + c.font;
          ctx.fillText(p.short, (x0 + x1) / 2, i % 2 ? 33 : 15);
        });
        /* one dot per text (anthologies are bars); dots that would touch move down a lane */
        const lanes = [];
        const list = visible().filter(t => t.per !== 'a').slice().sort((a, b) => a.year - b.year);
        let mark = null;
        list.forEach(t => {
          const x = X(t.year);
          let n = 0;
          while (lanes[n] !== undefined && x - lanes[n] < 11) n++;
          lanes[n] = x;
          const y = 54 + n * 11;
          if (t.id === chosen) mark = [x, y, t];
          ctx.beginPath();
          ctx.arc(x, y, 4, 0, 2 * Math.PI);
          ctx.fillStyle = c.sc;
          ctx.fill();
        });
        visible().filter(t => t.per === 'a').forEach(t => {
          const y = t.id === 'songs' ? 134 : 144;
          const x0 = X(t.year), x1 = X(2025);
          ctx.strokeStyle = t.id === chosen ? c.red : c.sc2;
          ctx.lineWidth = t.id === chosen ? 4 : 2;
          ctx.beginPath();
          ctx.moveTo(x0, y);
          ctx.lineTo(x1, y);
          ctx.stroke();
          ctx.lineWidth = 1;
          ctx.fillStyle = c.ink2;
          ctx.textAlign = 'right';
          ctx.font = '11px ' + c.font;
          ctx.fillText(t.id === 'songs' ? 'Songs anthology' : 'Stories anthology', x0 - 4, y);
          ctx.textAlign = 'center';
        });
        if (mark) {
          ctx.beginPath();
          ctx.arc(mark[0], mark[1], 7, 0, 2 * Math.PI);
          ctx.strokeStyle = c.red;
          ctx.lineWidth = 2.5;
          ctx.stroke();
          ctx.lineWidth = 1;
          ctx.strokeStyle = c.red;
          ctx.setLineDash([3, 3]);
          ctx.beginPath();
          ctx.moveTo(mark[0], 45);
          ctx.lineTo(mark[0], mark[1] - 8);
          ctx.stroke();
          ctx.setLineDash([]);
        }
        ctx.fillStyle = c.ink2;
        ctx.font = '11px ' + c.font;
        [1400, 1600, 1700, 1800, 1900, 1950, 2000].forEach(y => ctx.fillText(String(y), X(y), 160));
      }
    });

    /* the band needs width: on a narrow screen the list alone is the timeline */
    function fit() {
      const narrow = body.clientWidth > 0 && body.clientWidth < 560;
      const want = narrow ? 'none' : '';
      stretched.style.display = want;
      if (bandHolder.style.display !== want) {
        bandHolder.style.display = want;
        if (!narrow) band.redraw();
      }
    }
    window.addEventListener('resize', fit);

    const panel = W.h('div', { 'aria-live': 'polite', style: { border: '1px solid var(--rule)', borderRadius: '6px', padding: '8px 12px', margin: '8px 0', background: 'var(--card)' } });
    explore.appendChild(panel);
    const listBox = W.h('div', { role: 'group', 'aria-label': 'Set texts in date order', style: { display: 'flex', flexWrap: 'wrap', gap: '8px 16px', alignItems: 'flex-start' } });
    explore.appendChild(listBox);

    const groups = PERIODS.concat([{ k: 'a', name: 'Anthologies (many periods)' }]);
    const btns = {};
    const boxes = groups.map(g => {
      const box = W.h('div', { style: { flex: '1 1 220px', minWidth: '0' } });
      box.appendChild(W.h('div', { class: 'w-lab', style: { fontWeight: '700', margin: '4px 0' } }, g.name));
      texts.filter(t => t.per === g.k).sort((a, b) => a.year - b.year).forEach(t => {
        const b = W.h('button', {
          type: 'button', class: 'btn btn-sec btn-sm',
          style: { display: 'block', width: '100%', textAlign: 'left', whiteSpace: 'normal', margin: '0 0 4px' },
          onclick: () => choose(t.id, false),
          onkeydown: e => {
            const step = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
            if (!step && e.key !== 'Home' && e.key !== 'End') return;
            e.preventDefault();
            const vis = visible();
            let i = vis.findIndex(x => x.id === t.id);
            i = e.key === 'Home' ? 0 : e.key === 'End' ? vis.length - 1 : (i + step + vis.length) % vis.length;
            choose(vis[i].id, true);
          }
        });
        btns[t.id] = b;
        box.appendChild(b);
      });
      listBox.appendChild(box);
      return [g.k, box];
    });

    /* visible texts, in the order the list shows them */
    function visible() {
      const out = [];
      groups.forEach(g => texts.filter(t => t.per === g.k && shows(t, filter)).sort((a, b) => a.year - b.year).forEach(t => out.push(t)));
      return out;
    }

    function choose(id, focus) {
      chosen = id;
      marks();
      details();
      band.redraw();
      if (focus) btns[id].focus();
    }

    function marks() {
      texts.forEach(t => {
        const b = btns[t.id], on = t.id === chosen;
        b.style.display = shows(t, filter) ? 'block' : 'none';
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
        b.setAttribute('tabindex', on ? '0' : '-1');
        const who = t.per === 'a' ? '' : t.author.split(' ').pop() + ': ';
        b.textContent = (on ? '▸ ' : '') + who + t.title + ' · ' + t.date;
        b.style.borderColor = on ? 'var(--sc)' : '';
        b.style.fontWeight = on ? '700' : '';
      });
      boxes.forEach(p => { p[1].style.display = texts.some(t => t.per === p[0] && shows(t, filter)) ? '' : 'none'; });
    }

    function details() {
      const t = byId[chosen];
      const g = groups.filter(x => x.k === t.per)[0];
      panel.textContent = '';
      panel.appendChild(W.h('div', { style: { fontWeight: '700' } }, t.title + ', ' + t.author));
      panel.appendChild(W.h('div', { class: 'w-lab' }, t.date + ' · ' + t.form + ' · Paper ' + t.paper + ' · set ' + setWord(t)));
      panel.appendChild(W.h('div', { class: 'w-lab' }, 'Period: ' + g.name));
      panel.appendChild(W.h('div', { style: { marginTop: '4px' } }, t.note));
    }

    /* ---- quiz ---- */
    function drawQuiz() {
      quiz.textContent = '';
      if (pair >= PAIRS.length) {
        const end = W.h('p', { tabindex: '-1', style: { fontWeight: '700' } }, 'Done: ' + score + ' of ' + PAIRS.length + ' right.');
        quiz.appendChild(end);
        quiz.appendChild(W.h('button', { type: 'button', class: 'btn', onclick: () => { pair = 0; score = 0; answered = -1; drawQuiz(); focusChoice(); } }, 'Start again'));
        return;
      }
      const two = PAIRS[pair].map(id => byId[id]);
      const first = two[0].year < two[1].year ? 0 : 1;
      quiz.appendChild(W.h('p', { style: { fontWeight: '700' } }, 'Pair ' + (pair + 1) + ' of ' + PAIRS.length + ': which came first?'));
      const row = W.h('div', { class: 'w-row', role: 'group', 'aria-label': 'Which came first?' });
      const say = W.h('p', { 'aria-live': 'polite' });
      const next = W.h('button', {
        type: 'button', class: 'btn btn-sec',
        onclick: () => { if (answered < 0) return; pair++; answered = -1; drawQuiz(); if (pair < PAIRS.length) focusChoice(); else quiz.querySelector('p').focus(); }
      }, pair === PAIRS.length - 1 ? 'See the score' : 'Next pair');
      next.style.display = 'none';
      const choices = two.map((t, i) => {
        const b = W.h('button', {
          type: 'button', class: 'btn btn-sec', style: { flex: '1 1 200px', whiteSpace: 'normal', textAlign: 'left' },
          onclick: () => {
            if (answered >= 0) return;
            answered = i;
            const right = i === first;
            if (right) score++;
            choices.forEach((c, j) => {
              c.textContent = (j === first ? '✓ earlier: ' : '✗ later: ') + two[j].title + ' (' + two[j].date + ')';
              c.setAttribute('aria-pressed', j === i ? 'true' : 'false');
            });
            say.textContent = (right ? 'Yes. ' : 'Not this one. ') + two[first].title + ' came first: ' + two[first].date + '; ' + two[1 - first].title + ': ' + two[1 - first].date + '. Score ' + score + ' of ' + (pair + 1) + '.';
            next.style.display = '';
            next.focus();
          }
        }, t.title + ', ' + t.author);
        row.appendChild(b);
        return b;
      });
      quiz.appendChild(row);
      quiz.appendChild(say);
      quiz.appendChild(next);
    }
    function focusChoice() {
      const b = quiz.querySelector('[role=group] button');
      if (b) b.focus();
    }

    function draw() {
      modeBtns.forEach(m => m[1].setAttribute('aria-pressed', m[0] === mode ? 'true' : 'false'));
      filterBtns.forEach(f => f[1].setAttribute('aria-pressed', f[0] === filter ? 'true' : 'false'));
      explore.style.display = mode === 'explore' ? '' : 'none';
      quiz.style.display = mode === 'quiz' ? '' : 'none';
      marks();
      details();
      fit();
      band.redraw();
    }

    const start = visible();
    if (!start.some(t => t.id === chosen)) chosen = start[0].id;
    drawQuiz();
    draw();
    requestAnimationFrame(fit);
  });
})();

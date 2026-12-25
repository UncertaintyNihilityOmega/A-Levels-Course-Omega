/* lang-circles: Kachru's three circles, and what the model misses (englang.world).
   <div class="widget" data-w="lang-circles" data-start="kachru"></div>   data-start: "kachru" (place countries) or "people"
   Part 1: sixteen countries, placed in the Inner, Outer or Expanding circle, with one fact and one "where it strains" note.
   Part 2: five invented people, to show that countries are not speakers. Test: node data/lang-circles-test.js
   Facts and usual places (checked December 2026):
   circles: Kachru 1985/1992 as given in FACTS.md; examples per circle also in the Purdue OWL "World Englishes" page.
   UK: Trudgill, "Standard English: what it isn't" (1999). USA: Webster 1828 (chapter englang.change).
   Australia: AIATSIS 2005 report and Third National Indigenous Languages Survey (2019). Canada: Official Languages Act 1969;
   2021 census mother tongue, Quebec. India: Official Languages Act 1963. Nigeria: eWAVE (Nigerian English), OED January 2020.
   Singapore: Department of Statistics, Census 2020 and General Household Survey 2025. Kenya: Constitution 2010, Article 7. Philippines: 1987 Constitution;
   American rule 1898–1946. China, Brazil, Netherlands: D. Crystal, English as a Global Language, 2nd ed. 2003 (sample
   chapter, Cambridge). Japan: MEXT curriculum from 2020. South Korea: compulsory from grade 3 since 1997; OED September
   2021. South Africa: Census 2022 (press reports of Statistics South Africa). Jamaica: APiCS, "Jamaican" (Farquharson). */
(function () {
  'use strict';

  const CIRCLES = ['Inner', 'Outer', 'Expanding'];
  // usual: the circle(s) that count as usual or arguable; more than one means there is no single usual place
  const COUNTRIES = window.LangCircles = [
    { name: 'United Kingdom', usual: ['Inner'],
      fact: 'Standard English is one dialect, not an accent: Peter Trudgill estimated that perhaps 9–12% of people in Britain speak it with a regional accent.',
      strain: 'Welsh, Gaelic and many home languages mean that not everyone has English as a first language.' },
    { name: 'India', usual: ['Outer'],
      fact: 'The Official Languages Act of 1963 kept English in use alongside Hindi for central government.',
      strain: 'Many people in India never use English at all, so one circle hides very different lives.' },
    { name: 'China', usual: ['Expanding'],
      fact: 'David Crystal (2003) names China among the more than 100 countries where English is the foreign language most widely taught.',
      strain: 'Hong Kong was a British colony until 1997, so one country can hold more than one history.' },
    { name: 'Nigeria', usual: ['Outer'],
      fact: 'English was taught in mission schools from the nineteenth century, and in January 2020 the Oxford English Dictionary added 29 Nigerian words and meanings.',
      strain: 'Nigerian Pidgin is widely used too, and many people move between several languages.' },
    { name: 'United States', usual: ['Inner'],
      fact: 'Noah Webster’s dictionary of 1828 helped to fix American spellings, and American power carried English further after 1945.',
      strain: 'Many residents have another first language. The circle describes the country, not each person.' },
    { name: 'South Africa', usual: ['Inner', 'Outer'],
      fact: 'About 8.7% of people gave English as their main home language in the 2022 census, although it is used far more widely than that.',
      strain: 'First-language speakers and many second-language users live side by side: Inner and Outer at once.' },
    { name: 'Netherlands', usual: ['Expanding'],
      fact: 'Crystal (2003) points to very high levels of fluency in English among speakers from the Netherlands and Scandinavia.',
      strain: 'A foreign-language circle hides that many people use English fluently and often.' },
    { name: 'Singapore', usual: ['Outer'],
      fact: 'In the 2020 census, 48.3% of residents spoke English most often at home. A government survey in 2025 put it at about 58%.',
      strain: 'For many it is a first language, so the country looks partly like the Inner circle.' },
    { name: 'Australia', usual: ['Inner'],
      fact: 'English arrived with British settlement in 1788. More than 250 Indigenous languages were spoken then; a 2019 survey found only 12 still learned by children as a first language.',
      strain: 'For some Indigenous Australians, English is a second language.' },
    { name: 'Brazil', usual: ['Expanding'],
      fact: 'Brazil is on Crystal’s 2003 list of countries where English is the foreign language most widely taught.',
      strain: 'One label cannot show who gets good English teaching and who does not.' },
    { name: 'Kenya', usual: ['Outer'],
      fact: 'The 2010 constitution names Kiswahili and English as official languages.',
      strain: 'Kiswahili is the national language. English is one part of a multilingual life.' },
    { name: 'South Korea', usual: ['Expanding'],
      fact: 'English has been compulsory from the third year of primary school since 1997, and in 2021 the Oxford English Dictionary added Korean words such as hallyu and skinship.',
      strain: 'The original model places it in the Expanding circle; some argue that mixed forms and the reach of Korean culture could be moving it.' },
    { name: 'Canada', usual: ['Inner'],
      fact: 'The Official Languages Act of 1969 made English and French equal in the federal government.',
      strain: 'In Quebec about three quarters of people have French as their mother tongue (2021 census).' },
    { name: 'Philippines', usual: ['Outer'],
      fact: 'The 1987 constitution names Filipino and, until a law says otherwise, English as official languages.',
      strain: 'English came mainly through American rule (1898–1946), so the Outer circle is not only a British story.' },
    { name: 'Japan', usual: ['Expanding'],
      fact: 'From 2020 English became a formal school subject in the fifth and sixth years of primary school.',
      strain: 'A school subject does not show how well people use it: the circle says nothing about proficiency.' },
    { name: 'Jamaica', usual: ['Inner', 'Outer'],
      fact: 'English is the official language, while most people speak Jamaican Creole as their mother tongue.',
      strain: 'A creole-speaking majority fits no circle well, because the model has no place for creoles.' }
  ];

  const PEOPLE = window.LangCirclesPeople = [
    { name: 'Femke', who: 'a Dutch engineer who works in English all day and speaks Dutch at home', country: 'the Netherlands', circle: 'Expanding',
      lesson: 'She uses English daily and very fluently, but “Expanding circle” suggests a foreign language that is mainly studied. The model leaves out proficiency and use.' },
    { name: 'Devi', who: 'a poet in Singapore who has spoken English since childhood and writes in it', country: 'Singapore', circle: 'Outer',
      lesson: 'For her English is a first language and she helps to set its norms. She looks like an Inner-circle speaker living in an Outer-circle country.' },
    { name: 'Rosa', who: 'a farm worker in rural Texas whose first language is Spanish and who uses little English', country: 'the United States', circle: 'Inner',
      lesson: 'She lives in an Inner-circle country, but she is not providing anyone’s norms: English is a second language that she seldom uses.' },
    { name: 'Suresh', who: 'a retired farmer in an Indian village who speaks two Indian languages and no English', country: 'India', circle: 'Outer',
      lesson: 'As a speaker of English he is in no circle at all. The model describes a country’s history with English; it does not count who speaks it.' },
    { name: 'Minji', who: 'a Korean teenager who talks in English every night with players in other countries', country: 'South Korea', circle: 'Expanding',
      lesson: 'She uses English as a lingua franca with other second-language users. The norms are made among the players, not handed down by the Inner circle.' }
  ];

  W.register('lang-circles', function (el, opts) {
    const h = W.h;
    const frame = W.frame(el, 'Kachru’s three circles', 'Place countries, then test the model on people');
    const body = frame.body;
    const start = opts.start || 'kachru';
    if (start !== 'kachru' && start !== 'people') {
      body.append(h('p', { class: 'w-err', text: 'There is no part called "' + start + '". Showing the countries.' }));
    }
    let part = start === 'people' ? 1 : 0;
    let cur = 0, placed = {};                         // part 1
    let who = 0, chosen = {}, summary = false;        // part 2

    function circleRow(onPick, label) {
      const buttons = CIRCLES.map(function (c) {
        const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': 'false', text: c + ' circle' });
        b.addEventListener('click', function () { onPick(c); });
        return b;
      });
      return { buttons: buttons, el: h('div', { class: 'w-row', role: 'group', 'aria-label': label, style: { margin: '6px 0' } }, buttons) };
    }
    function press(row, value) {
      row.buttons.forEach(function (b, i) {
        const on = CIRCLES[i] === value;
        b.setAttribute('aria-pressed', String(on));
        b.textContent = (on ? '● ' : '') + CIRCLES[i] + ' circle';
      });
    }
    function good(i) { return COUNTRIES[i].usual.indexOf(placed[i]) >= 0; }

    const tabs = ['1. Place the countries', '2. What the model misses'].map(function (t, i) {
      const b = h('button', { type: 'button', class: 'w-tab', 'aria-pressed': String(i === part), text: t });
      b.addEventListener('click', function () { part = i; draw(); });
      return b;
    });

    // ----- part 1
    const countryBs = COUNTRIES.map(function (c, i) {
      const b = h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': 'false', text: c.name });
      b.addEventListener('click', function () { cur = i; draw(); });
      return b;
    });
    const ask = h('p', { style: { margin: '10px 0 2px', fontWeight: '600' } });
    const rowOne = circleRow(function (c) { placed[cur] = c; draw(); }, 'Choose a circle for the country');
    const fb = h('div', { 'aria-live': 'polite', style: { margin: '6px 0', minHeight: '2em' } });
    const count = h('p', { style: { margin: '6px 0' }, 'aria-live': 'polite' });
    const nextC = h('button', { type: 'button', class: 'btn btn-sm', text: 'Next country' });
    const againC = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Start again' });
    const toPeople = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Go to part 2' });
    const one = h('div', {},
      h('p', { style: { margin: '8px 0' }, text: 'Press a country, then choose its circle. You can change an answer.' }),
      h('div', { class: 'w-row', role: 'group', 'aria-label': 'Countries' }, countryBs),
      ask, rowOne.el, fb,
      h('div', { class: 'w-row' }, nextC, againC, toPeople), count);
    nextC.addEventListener('click', function () {
      let n = (cur + 1) % COUNTRIES.length;
      for (let k = 1; k <= COUNTRIES.length; k++) {
        const j = (cur + k) % COUNTRIES.length;
        if (!(j in placed)) { n = j; break; }
      }
      cur = n;
      draw();
    });
    againC.addEventListener('click', function () { placed = {}; cur = 0; draw(); });
    toPeople.addEventListener('click', function () { part = 1; draw(); tabs[1].focus(); });

    // ----- part 2
    const whoLine = h('p', { style: { margin: '10px 0 2px', fontWeight: '600' } });
    const desc = h('p', { style: { margin: '0 0 2px' } });
    const rowTwo = circleRow(function (c) { chosen[who] = c; summary = false; draw(); }, 'Choose a circle for the person');
    const fb2 = h('div', { 'aria-live': 'polite', style: { margin: '6px 0', minHeight: '2em' } });
    const count2 = h('p', { style: { margin: '6px 0' }, 'aria-live': 'polite' });
    const nextP = h('button', { type: 'button', class: 'btn btn-sm', text: 'Next person' });
    const againP = h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Start again' });
    const two = h('div', {},
      h('p', { style: { margin: '8px 0' }, text: 'Which circle fits this person? There is no mark here: compare your choice with the country’s circle.' }),
      whoLine, desc, rowTwo.el, fb2,
      h('div', { class: 'w-row' }, nextP, againP), count2);
    nextP.addEventListener('click', function () {
      if (who < PEOPLE.length - 1) { who++; summary = false; }
      else summary = !summary;
      draw();
    });
    againP.addEventListener('click', function () { chosen = {}; who = 0; summary = false; draw(); });

    function drawOne() {
      const c = COUNTRIES[cur];
      countryBs.forEach(function (b, i) {
        const done = i in placed;
        b.textContent = (i === cur ? '● ' : '') + COUNTRIES[i].name + (done ? ': ' + placed[i] + (good(i) ? ' ✓' : ' ✕') : '');
        b.setAttribute('aria-pressed', String(i === cur));
      });
      ask.textContent = 'Where would you place ' + (/^(United|Neth|Phil)/.test(c.name) ? 'the ' : '') + c.name + '?';
      press(rowOne, placed[cur]);
      const n = Object.keys(placed).length;
      if (cur in placed) {
        const ok = good(cur), many = c.usual.length > 1;
        const head = many
          ? (ok ? '✓ A choice you can defend. There is no single usual place here: ' + c.usual.join(' or ') + ' can be argued.'
                : '✕ Hard to defend: English has a long official role here. ' + c.usual.join(' or ') + ' can be argued, and neither fits well.')
          : (ok ? '✓ Yes: the usual place is the ' + c.usual[0] + ' circle.'
                : '✕ Not the usual place. You chose ' + placed[cur] + '; it is usually placed in the ' + c.usual[0] + ' circle.');
        fb.replaceChildren(
          h('p', { style: { margin: '0 0 4px', fontWeight: '600', color: ok ? 'var(--ok)' : 'var(--red)' }, text: head }),
          h('p', { style: { margin: '0 0 4px' }, text: c.fact }),
          h('p', { style: { margin: '0' } }, h('strong', { text: 'Where the model strains: ' }), c.strain));
      } else fb.replaceChildren();
      const right = Object.keys(placed).filter(function (k) { return good(+k); }).length;
      count.textContent = n === COUNTRIES.length
        ? 'All ' + n + ' placed, ' + right + ' in a usual or defensible circle. Now try part 2: the model places countries, not people.'
        : n + ' of ' + COUNTRIES.length + ' placed, ' + right + ' in a usual or defensible circle.';
    }

    function drawTwo() {
      const p = PEOPLE[who];
      whoLine.textContent = 'Person ' + (who + 1) + ' of ' + PEOPLE.length + ': ' + p.name;
      desc.textContent = p.name + ' is ' + p.who + '.';
      press(rowTwo, chosen[who]);
      const n = Object.keys(chosen).length;
      if (summary) {
        const list = PEOPLE.map(function (q, i) {
          return h('li', { text: q.name + ': country’s circle ' + q.circle + '; you chose ' + (chosen[i] || 'nothing yet') + '.' });
        });
        fb2.replaceChildren(
          h('p', { style: { margin: '0 0 4px', fontWeight: '600' }, text: 'Summary' }),
          h('ul', { style: { margin: '0 0 4px', paddingLeft: '20px' } }, list),
          h('p', { style: { margin: '0' }, text: 'A circle tells you about a country’s history with English. To say something about a person, you need to know how, how often and with whom they use it.' }));
      } else if (who in chosen) {
        const same = chosen[who] === p.circle;
        fb2.replaceChildren(
          h('p', { style: { margin: '0 0 4px', fontWeight: '600' }, text: 'You chose ' + chosen[who] + '. ' + p.name + ' lives in ' + p.country + ', which the model puts in the ' + p.circle + ' circle' + (same ? ', the same as your choice.' : ', not your choice.') }),
          h('p', { style: { margin: '0' }, text: p.lesson }));
      } else fb2.replaceChildren();
      nextP.textContent = who < PEOPLE.length - 1 ? 'Next person' : summary ? 'Hide the summary' : 'Show the summary';
      count2.textContent = n + ' of ' + PEOPLE.length + ' people answered.';
    }

    function draw() {
      tabs.forEach(function (b, i) { b.setAttribute('aria-pressed', String(i === part)); });
      one.style.display = part === 0 ? '' : 'none';
      two.style.display = part === 1 ? '' : 'none';
      if (part === 0) drawOne(); else drawTwo();
    }

    body.append(h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Part of the activity' }, tabs), one, two,
      h('p', { class: 'w-note', text: 'A model is a simplification. The circles are about countries and their histories, and they are not a ranking of speakers.' }));
    draw();
  });
})();

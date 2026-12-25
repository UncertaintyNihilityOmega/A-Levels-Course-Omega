/* lang-concord: a tiny concordancer. <div class="widget" data-w="lang-concord" data-corpus="letters|adverts"></div>
   Two small collections of ORIGINAL text written for this course: household letters in the style of the early 1800s
   ("letters") and modern messages and advertisements ("adverts"). Each item between blank lines is one document;
   collocates are counted within four words inside the same document. Tests: data/lang-concord-test.js */
(function () {
  'use strict';
  const CORPORA = {};
  CORPORA.letters = `My dear Caroline, I take up my pen to-day to tell you that we are all very well, though Papa has a cold and will not own it. Your letter came by the morning post and I read it twice. Pray do not trouble yourself about the green muslin; Mrs Bell says she shall have it ready upon Friday, and if she does not I shall go and fetch it myself. The weather has been very wet, and the lower road is so deep in mud that the carrier would not come up it. We have had no coals since Tuesday. Mamma bids me say that you are to take a warm shawl to the assembly, whatever your aunt may tell you about fashion.

My dear Mother, I am arrived safe at Mrs Pratt's and am very comfortably lodged. The room is small but clean, and there is a very good fire whenever I ask for one, though I do not like to ask too often. I go to the counting house at eight and shall not return till seven. Mr Holloway is a smart man of business and expects the same of his clerks. Pray send my other shirts by the Wednesday waggon, and the grey stockings, which I find I have not packed. I shall write again on Sunday. Give my love to Jane and tell her that I shall look for a ribbon for her in the town.

Dear Sir, I beg leave to acquaint you that the two chairs you ordered are finished and may be fetched any day this week. I have used the best walnut, as you desired, and I hope you will find the work to your satisfaction. The charge is one pound and six shillings, which I shall be obliged to you to settle at your convenience. If the chairs do not suit, pray let me know without delay, and I will alter them at no further cost. I remain, Sir, your humble servant.

My dearest Edward, the children are very anxious to have you home and ask me each night whether to-morrow is the day. Little Anne has cut a tooth and is very cross about it. The new cook does very well, though she will not make the pudding as your mother did, and says it cannot be done without more eggs than we can spare. I have paid the butcher and the chandler, and there is something left over, which I shall put by for the boy's boots. Do write by the return of post, if only three lines, for I cannot bear to see the postman go past our door.

Dear Aunt, we thank you very much for the basket. The apples are all eaten and the cheese is very much admired, even by Frederick, who admires nothing. Mamma would have written herself but she has the headache, and so the task falls to me, which you will say is very good for my hand. We were at church on Sunday and saw the new curate, a smart young gentleman with a very loud voice, who preached for upwards of an hour upon the sin of idleness. I shall not say that I slept. Pray come to us in June, and bring the dog if he is well enough to travel.

My dear Caroline, you will not believe what has happened. The chimney took fire on Saturday evening, and Papa, who would not send for the sweep last month, was obliged to throw a wet blanket down it from the roof in his night cap. All the neighbours came out to watch. We are none of us hurt, though the parlour smells very badly and the carpet is ruined. Mamma says she shall never forgive him, but she said that about the pig. I shall send you the particulars when I have recovered my spirits, which will not be to-day.

Dear Sir, I am to inform you that the rent for the half year is now due, and that Mr Carey will call upon Monday next to receive it. Should it not be convenient, I beg you will let me know by post before that day, so that some other arrangement may be made. The repair of the back gate, of which you complained at Easter, shall be attended to as soon as the carpenter is at liberty. I remain your obedient servant.

My dear Jane, your brother tells me you are learning to make a tart, and that the first one was very hard. Do not be discouraged; mine were so hard that your grandfather used them to prop the door. Take a cold slab, very cold water and as little handling as you can. Pray do not add more butter because it smells good, for it will run out in the oven. Send me one by the carrier when you have done it, and I shall tell you honestly what I think, which is more than your mother will do.

My dear Mother, your parcel came yesterday and I am very grateful for it. Mr Holloway has raised my wages by two shillings a week and said that I had done the accounts very neatly, which is the first kind word I have had from him. I shall send part of it home on quarter day. I met a gentleman at my lodging who knows our parish, and we talked for an hour about the mill. He thinks it will be sold before harvest. Pray tell me if Father has heard the same, for I would not have him caught unawares. Your loving son, William.

Dear Mrs Bell, I shall want the green muslin made up in the plain fashion, with long sleeves and no frill, as my daughter wishes it. She has grown very tall since the spring, so I beg you will measure her again. If it may be ready before the harvest supper I shall be very much obliged, and if it may not, pray say so at once, that we may think of something else. I enclose a sovereign on account.

My dear Edward, we had a very fine frost this morning and the children made a slide across the yard, on which the cook fell. She is not hurt, only very angry. The coals have come at last and at a higher price, which I suppose was to be expected. I shall not light the parlour fire until evening. Write soon, and tell me how long the business in the city is likely to detain you, for the neighbours ask, and I should like to have something to say that is not merely I do not know.

Dear Caroline, I have no news at all, which is a very poor reason for writing, but the post goes at five and I cannot let it go without a line to you. We are all well. Frederick has gone to the fair to spend money he does not have. I am trimming a bonnet with a very smart blue ribbon that I mean to keep from Jane as long as possible. Pray burn this letter when you have read it, for Mamma would say I ought to be at my sewing. Your affectionate friend.

My dear Sister, the doctor has been and says that Mother must keep her bed for a fortnight and take broth twice a day. She will not do it, of course, and I shall be very much obliged if you would write and order her to, for she minds you better than she minds me. He left a bottle of something very bitter, which she pours into the geraniums when she thinks I am not looking. The geraniums are not improved. I have engaged the Bell girl to come mornings, and Father has learned to light the kitchen fire, at which he is very proud of himself.

Dear Sir, in answer to yours of the ninth, I beg to say that the pianoforte shall be tuned on Friday if the roads permit. The charge is five shillings, with a further shilling for any broken string. I should be glad to have the instrument placed away from the damp wall, as I mentioned on my last visit, for otherwise it will not hold its pitch a month. I am, Sir, yours respectfully.

My dear Mother, I write by the light of one candle, so pray forgive the blots. There has been a great stir in the town on account of the new steam coach, which is to carry passengers to the county seat in two hours. Half of my neighbours say that it will blow up and the other half that it will ruin the horses. I mean to see it for myself on Saturday, but I shall not ride in it, so you may sleep easy. Mr Holloway calls it very smart work and has bought shares. I have bought a penny cake. Your loving son, William.`;

  CORPORA.adverts = `Hi all, quick reminder that the bin collection is moving to Thursday this week. Please put them out the night before. Thanks!

Smart meter fitting available in your area. Book a free appointment online today and see exactly what you are spending. No call centre queues, no paperwork, just pick a slot that suits you.

Hey, running ten mins late, the bus is stuck behind a tractor. Order me a flat white? I'll send you the money.

New this week at Lotus Kitchen: jollof rice boxes, peri peri wraps and a very good mango lassi. Free delivery on orders over twenty pounds. Order in the app and track your driver.

Can someone tell me if the school is open today? The message from last night was not very clear and my phone says it is snowing, although I can't see any.

Smart watch, smart price. Track your steps, sleep and heart rate. Seven day battery. Get yours today and pay nothing for thirty days.

lol no I did not text him back. I am not replying to someone who spells my name with two Ls. Should I? no. ok maybe. no.

Parents and carers, the trip to the science museum is going ahead on Friday. Please bring a packed lunch and a water bottle. No fizzy drinks. Reply YES to confirm your child's place.

Lost: grey cat with one white paw, answers to Biscuit, or does not answer at all because she is a cat. If you see her, please message me. Very worried, she has not had her tea.

Upgrade your home with a smart speaker. Ask it for music, news or the weather, and it will do its best. Buy two and save ten pounds.

Thanks so much for the lovely flowers! You really did not need to, but I am very glad you did. See you Sunday, bring the kids.

Join our free cooking class on Saturday mornings. No experience needed. We supply the ingredients, you supply the appetite. Spaces are limited, so sign up today.

Update: the lift in Block B is out of order again. An engineer is booked for tomorrow afternoon. Sorry for any inconvenience. Please do not post complaints on the group, email the office instead.

Are you free tonight? I have pizza and a very bad film and nobody to complain about it with. Text me.

Your parcel has been delivered to your safe place. If you are not happy with where we left it, tap here to tell us. We may send you a short survey about your driver.

Big summer sale now on! Up to half price on sofas, beds and garden furniture. Order today and get free delivery. Offer ends Monday, so do not miss out.

Morning team, the client meeting has moved to two. Can whoever has the slides post them in the channel before lunch? Also the coffee machine is fixed, you're welcome.

Gran, I've set up the smart TV for you. Press the red button for your programmes. If it asks you for a password, it is on the sticky note. Do NOT throw the sticky note away.

We are looking for weekend staff at the Corner Bakery. Early starts, very friendly team, free bread at the end of the shift. Message us on the page or pop in for a chat.

Text STOP to opt out of offers. Standard network rates apply. Your data is used only to send you the deals you asked for.

Hi, is the bike still available? I can pick it up today if so. Would you take fifteen? No worries if not, just asking.

Book your smart home check today. Our friendly experts will set up your heating controls, smart meter and doorbell camera in one visit. No hidden fees, and we clean up after ourselves.

omg the results are out. I got a B in chemistry. I thought I failed. I am literally crying in the car park. My mum is crying more. Call me.

Residents: a reminder that the car park will be resurfaced next week. Please move your cars by eight on Monday. Cars left behind may be towed, and we really do not want to do that.

New season, new you. Our gym is offering three months for the price of one. Smart equipment tracks your progress so you do not have to. Join today.

Sorry I missed your call, I was in a lecture. Is it urgent? If it is about the flat deposit, I sent the form on Friday, I promise. I will forward it again.

Free to a good home: two very enthusiastic hamsters and their entire collection of tiny furniture. Must collect by Sunday. Serious replies only please.

Our online shop is now open all day and all night. Browse, click and collect, or choose home delivery. Smart shoppers order early.

Hey Sam, did you see the post about the concert? Tickets go on sale at ten on Friday. If we both queue online one of us might get through. Set an alarm.

Volunteers needed for the park clean up on Saturday. Gloves and bags provided, tea and biscuits afterwards. Bring friends, bring family, bring your own good mood.

Your appointment is tomorrow at quarter past nine. Please arrive ten minutes early and bring your card. If you cannot attend, reply CANCEL so that someone else can use the slot.

Had a very long day. Got soaked, lost my pass, then found it in the fridge. Do not ask. Going to bed.

Love a smart casual Friday. Said no one with a suit that still fits. See you at the office, I will be the one in trainers.

Try our new plant based burgers, made fresh every day. Order now for quick delivery, or call in and eat with us. Very messy. Worth it.

Big news from the library: you can now renew books online. No queue, no stamp, no fines if you renew in time. Ask at the desk if you need a hand.

Quick question, does anyone have a ladder we could borrow this weekend? Ours broke and the gutter is full of leaves. We can pay you in cake.

Hi love, don't forget your lunch is in the blue bag, not the red one, the red one is your brother's football kit. Text me when you get there. x

Grand opening this Saturday at the Riverside Centre! Free face painting, a smart climbing wall and food stalls from all over the city. Doors open at ten.

Reminder to all members: the annual fee is due this month. You can pay online, by phone or at reception. Thank you for supporting your club.

Sale ends tonight. Get a very warm coat before the cold arrives. Free returns for thirty days, no questions asked.

Happy birthday Nana! We are all thinking of you today and we hope you have a very lovely day. The present is in the post, so do not worry if it is late. Ring us when you have opened it.

Meet the new smart bin for busy kitchens. It opens without a touch, keeps smells in and reminds you when it is full. Order online today, with free delivery to your door.

Room to rent in a friendly shared house, five minutes from the station. Bills and fast internet included. No smoking. Pets welcome if they are very polite. Message us to arrange a viewing, and tell us a bit about yourself.

Team, please remember that the fire alarm test is at eleven today. You do not need to leave your desks unless it carries on for more than a minute. If it does, take your coat and go to the car park. Do not use the lift.

We noticed you left something in your basket. It is still waiting for you, and for one more day we will send it free. Tap to finish your order, or ignore this and we will stop asking. Offer ends at midnight.

So proud of you for the exam, seriously. You worked so hard. Celebrate tonight, sleep tomorrow, and then we can plan the trip. I will bring the map and you bring the playlist.

can you text me the address? my phone died and I'm borrowing Priya's. thanks. also bring snacks, the good ones, not the ones that taste of cardboard.`;

  const STOP = new Set(('a an and are as at be been but by can could did do does for from had has have he her him his i if in into is it its ' +
    'me my no not of off on or our out so some than that the their them then there they this to too up was we were what when which who ' +
    'with would you your yours am is should may might must').split(' '));
  const TOKEN = /[A-Za-z]+(?:['’-][A-Za-z]+)*/g;

  function parse(text) {
    return text.split(/\n\s*\n/).map(function (doc) {
      const toks = [];
      let m;
      TOKEN.lastIndex = 0;
      while ((m = TOKEN.exec(doc))) toks.push({ w: m[0].toLowerCase().replace(/’/g, "'"), raw: m[0], a: m.index, b: m.index + m[0].length });
      return { text: doc, toks: toks };
    });
  }
  const parsed = {};
  const docs = name => parsed[name] || (parsed[name] = parse(CORPORA[name]));
  const size = name => docs(name).reduce((n, d) => n + d.toks.length, 0);

  // returns {word} or {error}
  function clean(input) {
    const s = String(input == null ? '' : input).trim().toLowerCase().replace(/’/g, "'");
    if (!s) return { error: 'Type a word first.' };
    if (!/^'?[a-z]+(?:['-][a-z]+)*$/.test(s)) return { error: 'Type one word, using letters only (hyphens and apostrophes are fine).' };
    return { word: s.replace(/^'/, '') };
  }
  function hits(name, word) {
    const out = [];
    docs(name).forEach(function (d) {
      d.toks.forEach(function (t, i) { if (t.w === word) out.push({ doc: d, i: i }); });
    });
    return out;
  }
  const per1000 = (name, n) => n / size(name) * 1000;
  // shall and will are left in on purpose: they are what the widget is often used to study
  // words within `span` of the node in the same document; [word, count] sorted by count, then alphabetically
  function collocates(name, word, span, dropCommon, top) {
    const count = new Map();
    hits(name, word).forEach(function (h) {
      const t = h.doc.toks;
      for (let j = Math.max(0, h.i - span); j <= Math.min(t.length - 1, h.i + span); j++) {
        const w = t[j].w;
        if (j === h.i || w === word || (dropCommon && STOP.has(w))) continue;
        count.set(w, (count.get(w) || 0) + 1);
      }
    });
    return Array.from(count).sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).slice(0, top);
  }
  // the text to the left and right of one hit, up to `n` words each way
  function context(h, n) {
    const t = h.doc.toks, s = h.doc.text, k = t[h.i];
    const from = t[Math.max(0, h.i - n)].a;
    const to = t[Math.min(t.length - 1, h.i + n)].b;
    const rest = s.slice(k.b, to), tail = /^[.,;:!?]/.exec(s.slice(to));
    return { left: s.slice(from, k.a), node: k.raw, right: rest + (tail ? tail[0] : '') };
  }
  const NAMES = { letters: 'Household letters (1800s style)', adverts: 'Modern messages and adverts' };
  window.LangConcordTest = { CORPORA: CORPORA, clean: clean, hits: hits, size: size, per1000: per1000, collocates: collocates, context: context, STOP: STOP };

  W.register('lang-concord', function (el, opts) {
    const { body } = W.frame(el, 'Concordancer', 'Two small collections written for this course');
    let corpus = CORPORA[opts.corpus] ? opts.corpus : 'letters';
    let word = 'shall';
    let drop = true, both = false;
    body.append(W.h('p', { class: 'w-note', text: 'Both collections were written for this course: they are not real letters or messages, so never quote their counts as facts about English.' }));
    if (opts.corpus && !CORPORA[opts.corpus]) body.append(W.h('p', { class: 'w-err', text: 'There is no collection called "' + opts.corpus + '". Showing the letters.' }));

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Collection' });
    Object.keys(CORPORA).forEach(function (k) {
      tabs.append(W.h('button', { type: 'button', class: 'w-tab', 'aria-pressed': String(k === corpus), 'data-k': k, onclick: function () {
        corpus = k;
        Array.from(tabs.children).forEach(b => b.setAttribute('aria-pressed', String(b.getAttribute('data-k') === k)));
        show();
      } }, NAMES[k]));
    });
    body.append(tabs);

    const field = W.field({ label: 'Word', type: 'text', value: word, placeholder: 'shall', oninput: function () {} });
    const go = W.h('button', { type: 'button', class: 'btn btn-sm', onclick: function () { run(field.get()); } }, 'Search');
    if (field.input.addEventListener) field.input.addEventListener('keydown', function (e) { if (e.key === 'Enter') run(field.get()); });
    body.append(W.h('div', { class: 'w-row' }, field.el, go));

    const picks = W.h('div', { class: 'w-row', role: 'group', 'aria-label': 'Words to try' });
    ['shall', 'pray', 'post', 'smart', 'very', 'today', 'to-day'].forEach(function (w) {
      picks.append(W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', onclick: function () { field.input.value = w; run(w); } }, w));
    });
    body.append(picks);

    const stopBox = W.h('input', { type: 'checkbox', onchange: function () { drop = stopBox.checked; show(); } });
    stopBox.checked = true;
    const cmp = W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': 'false', onclick: function () {
      both = !both;
      cmp.setAttribute('aria-pressed', String(both));
      cmp.textContent = both ? 'Hide the comparison' : 'Compare the two';
      show();
    } }, 'Compare the two');
    body.append(W.h('div', { class: 'w-row' },
      W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, stopBox, W.h('span', { class: 'w-lab', text: 'Leave out very common words from the neighbours' })), cmp));

    const err = W.h('p', { class: 'w-err', 'aria-live': 'polite' });
    const sum = W.h('div', { 'aria-live': 'polite' });
    const lines = W.h('div', {});
    body.append(err, sum, lines);

    function run(input) {
      const c = clean(input);
      if (c.error) { err.textContent = c.error; sum.replaceChildren(); lines.replaceChildren(); word = ''; return; }
      word = c.word;
      show();
    }
    function bar(name, n) {
      const rate = per1000(name, n);
      const max = Math.max(per1000('letters', hits('letters', word).length), per1000('adverts', hits('adverts', word).length));
      return W.h('div', { style: { margin: '6px 0' } },
        W.h('p', { style: { margin: '0 0 3px' }, text: NAMES[name] + ': ' + n + (n === 1 ? ' time' : ' times') + ' in ' + size(name) + ' words, ' + rate.toFixed(1) + ' per 1,000.' }),
        W.h('div', { 'aria-hidden': 'true', style: { height: '10px', width: (max ? rate / max * 100 : 0) + '%', background: 'var(--sc)', borderRadius: '3px' } }));
    }
    function show() {
      err.textContent = '';
      sum.replaceChildren();
      lines.replaceChildren();
      if (!word) return;
      const found = hits(corpus, word), n = found.length;
      sum.append(W.h('p', { text: '“' + word + '” occurs ' + n + (n === 1 ? ' time' : ' times') + ' in ' + NAMES[corpus].toLowerCase() + ' (' + size(corpus) + ' words): ' + per1000(corpus, n).toFixed(1) + ' per 1,000 words.' }));
      if (both) sum.append(bar('letters', hits('letters', word).length), bar('adverts', hits('adverts', word).length));
      if (!n) {
        sum.append(W.h('p', { text: 'It is not in this collection. Try another word, or the other collection.' }));
        return;
      }
      const top = collocates(corpus, word, 4, drop, 5);
      sum.append(W.h('p', { text: 'Most frequent neighbours within four words' + (drop ? ' (very common words left out)' : '') + ': ' + (top.length ? top.map(t => t[0] + ' (' + t[1] + ')').join(', ') : 'none') + '.' }));
      lines.append(W.h('p', { class: 'w-lab', text: n > 12 ? 'The first 12 of ' + n + ' lines' : 'All ' + n + (n === 1 ? ' line' : ' lines') }));
      found.slice(0, 12).forEach(function (h) {
        const c = context(h, 6);
        lines.append(W.h('p', { style: { display: 'flex', flexWrap: 'wrap', columnGap: '6px', margin: '0 0 8px', borderBottom: '1px solid var(--rule)', paddingBottom: '6px' } },
          W.h('span', { style: { flex: '1 1 13em', textAlign: 'right' } }, c.left),
          W.h('strong', { style: { flex: '0 0 auto', color: 'var(--sc)' } }, c.node),
          W.h('span', { style: { flex: '1 1 13em' } }, c.right)));
      });
    }
    show();
  });
})();

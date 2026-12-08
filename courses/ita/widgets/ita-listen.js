/* ita-listen: reads an Italian transcript aloud with the browser's speech synthesis (it-IT voice), sentence by
   sentence, like the exam's individual recording control. Works without any voice: the transcript is always
   available. Attributes:
     data-title  heading (default "Listening practice")
     data-text   the transcript; speakers as "A: …" at the start of a turn, turns separated by " | "
     data-hide   "1" = transcript starts hidden behind "Show transcript" (shown anyway when no voice exists)
     data-rate   starting speed, 0.6–1.2 (default 0.9) */
(function () {
  'use strict';

  function splitTurns(text) {
    const turns = [];
    String(text || '').split('|').forEach(function (raw) {
      let t = raw.trim();
      if (!t) return;
      let who = '';
      const m = t.match(/^([A-Za-zÀ-ÿ0-9]{1,12}):\s+(.*)$/);
      if (m) { who = m[1]; t = m[2]; }
      // sentences: end at . ! ? … followed by a space (keeps abbreviations short enough for listening)
      const parts = t.match(/[^.!?…]+[.!?…]+[»”"']?|[^.!?…]+$/g) || [t];
      parts.forEach(function (p, k) {
        const s = p.trim();
        if (s) turns.push({ who: who, text: s, first: k === 0 });
      });
    });
    return turns;
  }

  W.register('ita-listen', function (el, opts) {
    const title = opts.title || 'Listening practice';
    const { body } = W.frame(el, title, 'Listen, pause, replay a sentence, slow it down; then check the transcript');
    const segs = splitTurns(opts.text);
    if (!segs.length) {
      body.appendChild(W.h('div', { class: 'w-err', text: 'This listening widget has no transcript (data-text is empty).' }));
      return;
    }
    const synth = (typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined') ? window.speechSynthesis : null;
    let rate = parseFloat(opts.rate);
    if (!(rate >= 0.6 && rate <= 1.2)) rate = 0.9;
    let voices = [], voice = null, cur = 0, playing = false, token = 0;
    const speakers = [];
    segs.forEach(function (s) { if (s.who && speakers.indexOf(s.who) < 0) speakers.push(s.who); });

    const status = W.h('div', { class: 'w-note', 'aria-live': 'polite' });
    const btnPlay = W.h('button', { class: 'btn', type: 'button', text: '▶ Play' });
    const btnPrev = W.h('button', { class: 'btn btn-sec', type: 'button', text: '◀ Previous sentence' });
    const btnRep = W.h('button', { class: 'btn btn-sec', type: 'button', text: '↺ Repeat sentence' });
    const btnNext = W.h('button', { class: 'btn btn-sec', type: 'button', text: 'Next sentence ▶' });
    const btnStop = W.h('button', { class: 'btn btn-sec', type: 'button', text: '■ Back to start' });
    const speed = W.slider({ label: 'Speed', min: 0.6, max: 1.2, step: 0.05, value: rate, fmt: function (v) { return '× ' + Number(v).toFixed(2); }, oninput: function (v) { rate = Number(v); } });
    const voiceSel = W.h('select', { 'aria-label': 'Italian voice' });
    const voiceCtl = W.h('label', { class: 'w-ctl' }, W.h('span', { class: 'w-lab', text: 'Voice' }), voiceSel);
    voiceCtl.style.display = 'none';
    body.appendChild(W.h('div', { class: 'w-row' }, btnPlay, btnPrev, btnRep, btnNext, btnStop));
    body.appendChild(W.h('div', { class: 'w-row' }, speed.el, voiceCtl));
    body.appendChild(status);

    // transcript
    const hide = String(opts.hide || '') === '1';
    const tId = W.uid('itl');
    const btnShow = W.h('button', { class: 'btn btn-sm btn-sec', type: 'button', 'aria-expanded': hide ? 'false' : 'true', 'aria-controls': tId, text: hide ? 'Show transcript' : 'Hide transcript' });
    const list = W.h('ol', { id: tId, style: { margin: '6px 0 0', paddingLeft: '1.6em', lineHeight: '1.6' } });
    const items = segs.map(function (s, i) {
      const li = W.h('li', {});
      if (s.who && s.first) li.appendChild(W.h('strong', { text: s.who + ': ' }));
      li.appendChild(document.createTextNode(s.text));
      list.appendChild(li);
      li.dataset.i = i;
      return li;
    });
    function setShown(on) {
      list.hidden = !on;
      btnShow.setAttribute('aria-expanded', on ? 'true' : 'false');
      btnShow.textContent = on ? 'Hide transcript' : 'Show transcript';
    }
    btnShow.onclick = function () { setShown(list.hidden); };
    body.appendChild(W.h('div', { class: 'w-row', style: { marginTop: '8px' } }, W.h('span', { class: 'w-lab', text: 'Transcript (' + segs.length + ' sentences)' }), btnShow));
    body.appendChild(list);
    setShown(!hide);
    body.appendChild(W.h('div', { class: 'w-note', text: 'A computer voice, not a recording. The exam uses recorded native speakers at natural speed; use this to practise the skills, and real Italian audio (RAI, podcasts) for the sound of real speech.' }));

    function mark(i) {
      items.forEach(function (li, k) {
        const on = k === i;
        li.style.fontWeight = on ? '600' : '';
        li.style.textDecoration = on ? 'underline' : '';
        if (on) li.setAttribute('aria-current', 'true'); else li.removeAttribute('aria-current');
      });
    }
    function say(msg) { status.textContent = msg; }
    function pitchFor(who) {
      const k = speakers.indexOf(who);
      return k <= 0 ? 1 : (k % 2 ? 0.8 : 1.2);
    }
    function voiceFor(who) {
      const it = voices;
      if (!it.length) return null;
      const k = Math.max(0, speakers.indexOf(who));
      if (voiceSel.value === 'auto' && it.length > 1) return it[k % it.length];
      return voice || it[0];
    }
    function speak(i, chain) {
      if (!synth) return;
      if (i < 0 || i >= segs.length) { stopAll('End of the passage. Press Play to hear it again from the start.'); cur = 0; return; }
      cur = i;
      mark(i);
      const my = ++token;
      synth.cancel();
      const u = new SpeechSynthesisUtterance(segs[i].text);
      u.lang = 'it-IT';
      const v = voiceFor(segs[i].who);
      if (v) u.voice = v;
      u.rate = rate;
      u.pitch = voices.length > 1 && voiceSel.value === 'auto' ? 1 : pitchFor(segs[i].who);
      u.onend = function () {
        if (my !== token) return;
        if (chain && playing) speak(i + 1, true);
        else { playing = false; syncButtons(); }
      };
      u.onerror = function () { if (my === token) { playing = false; syncButtons(); } };
      say('Sentence ' + (i + 1) + ' of ' + segs.length + (segs[i].who ? ' · speaker ' + segs[i].who : ''));
      synth.speak(u);
    }
    function stopAll(msg) {
      token++;
      playing = false;
      if (synth) synth.cancel();
      syncButtons();
      if (msg) say(msg);
    }
    function syncButtons() {
      btnPlay.textContent = playing ? '❚❚ Pause' : '▶ Play';
      btnPlay.setAttribute('aria-label', playing ? 'Pause' : 'Play from sentence ' + (cur + 1));
    }
    btnPlay.onclick = function () {
      if (!synth) return;
      if (playing) { stopAll('Paused at sentence ' + (cur + 1) + '. Press Play to go on, or Repeat sentence.'); return; }
      playing = true; syncButtons(); speak(cur, true);
    };
    btnRep.onclick = function () { playing = false; syncButtons(); speak(cur, false); };
    btnPrev.onclick = function () { playing = false; syncButtons(); speak(Math.max(0, cur - 1), false); };
    btnNext.onclick = function () { playing = false; syncButtons(); speak(Math.min(segs.length - 1, cur + 1), false); };
    btnStop.onclick = function () { stopAll('Back at the start.'); cur = 0; mark(-1); };

    function noVoice(msg) {
      [btnPlay, btnPrev, btnRep, btnNext, btnStop].forEach(function (b) { b.disabled = true; });
      setShown(true);
      say(msg);
    }
    function loadVoices() {
      if (!synth) return;
      const all = synth.getVoices() || [];
      voices = all.filter(function (v) { return /^it([-_]|$)/i.test(v.lang || ''); });
      voiceSel.innerHTML = '';
      if (voices.length > 1) {
        voiceSel.appendChild(W.h('option', { value: 'auto', text: 'One voice per speaker' }));
      }
      voices.forEach(function (v, k) { voiceSel.appendChild(W.h('option', { value: String(k), text: v.name })); });
      voiceCtl.style.display = voices.length > 1 ? '' : 'none';
      voice = voices[0] || null;
      if (voices.length) say('Italian voice ready (' + voices.length + ' found). Press Play.');
      else if (all.length) { setShown(true); say('No Italian voice on this device: the reading may sound English. Read the transcript, or add an Italian voice in your system settings.'); }
    }
    voiceSel.onchange = function () {
      const k = parseInt(voiceSel.value, 10);
      voice = isNaN(k) ? voices[0] : voices[k];
    };
    if (!synth) {
      noVoice('This browser cannot read text aloud. Use the transcript: read it once for gist, then again for detail.');
    } else {
      loadVoices();
      if (synth.addEventListener) synth.addEventListener('voiceschanged', loadVoices);
      setTimeout(function () { if (!synth.getVoices().length) noVoice('No voices are installed in this browser. Use the transcript: read it once for gist, then again for detail.'); }, 2500);
      document.addEventListener('visibilitychange', function () { if (document.hidden && playing) stopAll('Paused.'); });
    }
    syncButtons();
  });
})();

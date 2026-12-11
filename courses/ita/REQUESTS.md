# REQUESTS: Italian Language and Literature → Organizer

Engine bugs, new block types, design changes, or anything that needs another course. One line each:
`- [ ] YYYY-MM-DD · <what you need> · <why>`. The Organizer answers below the line and ticks it.

- [x] 2026-12-09 · Let the `<code>` in widget.html's `.wt-bar` wrap (e.g. `overflow-wrap:anywhere`) · `widget ita-verbs 'data-verbs="fare,dire,…13 verbs"' --probe` fails phone (696 px in 492 px) only because the attribute bar does not wrap; the same widget passes `phone` inside chapters, so Writers switched to set names to get a clean probe.
  Organizer, 2026-12-09: done in the kit source (engine/kit-src/zta.js: `.wt-bar code` gets `min-width:0;overflow-wrap:anywhere`), synced to every course. Long `data-verbs` lists now probe clean at phone width.

- [ ] 2026-12-11 · widgets/ita-verbs.js form(): irregular past participles of eleggere (eletto) and vincere (vinto) come out as "ho elegguto" / "ho vincuto" · found while checking P13 (ita.t4.republic); add them (and esistere: esistito) to the irregular-participle table.

# COURSE: Engineering (eng)

Course plan by the Specialist (LEAD, 23 December 2026). A Writer reads this file, kit/STYLE.md, the gold chapter
(`chapters/eng.beams.md`) and one package file. Everything here is a rule, not a suggestion.

## Course and reader
- **There is no Cambridge Engineering A Level**, so there is no syllabus code and no board paper to prepare for. The course takes a student
  who has (or is taking) A Level Maths and Physics to the point where the first year of an engineering degree or apprenticeship feels
  familiar. It also covers what these courses teach: OCR A Level Design and Technology: Design Engineering (H404), Eduqas A Level Electronics,
  BTEC and T Level engineering. The outcomes in FACTS.md come from those specifications and from first-year university modules.
- The reader has GCSE maths and science and is learning A Level Maths and Physics now. They know **no engineering**. They may be 16 and working alone.
- **Link, don't re-teach.** The Maths, Further Maths, Physics, Chemistry and Computer Science courses are finished. Recall the result you
  need in one or two sentences, link its chapter ("as in [Deformation of solids](#phys.solids)"), then go further: real components, real
  numbers, design decisions, limits of the model. The package file names the chapters to link.
- `as` chapters need AS Maths and Physics only. `a2` chapters may use A Level ideas (calculus of standard functions, exponentials, complex numbers where the package says so).
  Anything beyond A Level is taught here in full, from its first line.

## `@paper`, `:::board` and exam claims
- `@paper` line: the routes that use the chapter, for example `First-year degree · H404 section 6 · BTEC Unit 1`. The package gives the exact text.
- `:::board` box: **one** qualification and **one** content difference from FACTS.md or the package file ("Eduqas Electronics prints this formula in its Data Booklet"), or no box.
- Exam facts (times, marks, what is printed) only from FACTS.md. Never say how often a topic comes up.
- `[n marks]` in this course means "about a mark a minute, one mark per creditable step", in the style of A Level Physics. ESAT-style questions are worth 1 mark each and have no working marks.
- A Level style command words: calculate, show that, state, explain, sketch, suggest, evaluate, justify.

## Conventions (one set for the whole course)
**Numbers and units.** g = 9.81 m s⁻² (only the ESAT chapters use g = 10 N kg⁻¹). Answers to 3 significant figures. Units as `\(\mathrm{kN\,m}\)`, `\(\mathrm{N\,mm^{-2}}\)`.
Structures: kN, m and kN m for loads and moments; N, mm and MPa for stress (1 MPa = 1 N mm⁻²; 1 kN m = 10⁶ N mm). Say each time you change units.

**Statics.** Anticlockwise moments are positive in equilibrium equations, but state the direction in words. Reactions are named by their support: \(R_A\), \(R_B\), or \(H_A\), \(V_A\) when there are two components.
A roller gives one force, a pin two, a fixed (built-in) support two forces and a moment. Axial force \(N\) and normal stress: **tension positive**.

**Beams** (fixed by the gold chapter).
- \(x\) runs from the left end. **Shear force \(V\)** at a section = (upward forces) − (downward forces) on the part to the **left**.
- **Bending moment \(M\)** = sum of the moments about the section of the forces on the left part, **clockwise positive**, which makes **sagging positive** (the beam smiles) and hogging negative.
- Then \(\dfrac{\mathrm dV}{\mathrm dx} = -w\) and \(\dfrac{\mathrm dM}{\mathrm dx} = V\), with \(w\) the downward load per metre. Diagrams are drawn with positive values **above** the axis.
- Loads: point load \(P\) or \(W\) (kN), distributed load \(w\) (kN m⁻¹). Deflection \(\delta\), downwards positive.

**Sections.** Second moment of area \(I\) (mm⁴ or cm⁴), never "moment of inertia" for this. Distance from the neutral axis \(y\); section modulus \(Z = I/y_{\max}\); bending stress \(\sigma = My/I\). Polar second moment of area \(J\);
torsion \(\tau = Tr/J\), twist \(\theta = TL/(GJ)\). Radius of gyration \(k\) only in the buckling section; elsewhere \(k\) is defined on use.

**Materials.** σ normal stress, τ shear stress, ε strain, \(E\), \(G\), ν; \(\sigma_y\) yield stress, \(\sigma_{ts}\) tensile strength (say "tensile strength", with UTS once in brackets), \(K_{IC}\) fracture toughness. Safety factor = failure value ÷ working value.

**Dynamics.** ω in rad s⁻¹ (convert from rev/min in the open, first step); torque \(T\); **mass moment of inertia \(I_m\)** (subscript always, kg m²) so that it cannot be confused with \(I\). Damping ratio ζ, natural frequency \(\omega_n\), \(f_n\).

**Fluids and heat.** Pressure \(p\) (gauge or absolute: say which); velocity \(v\); volume flow rate \(\dot V\) (m³ s⁻¹), mass flow rate \(\dot m\), heat flow rate \(\dot Q\) (W). Dynamic viscosity μ in the fluids chapters; μ is the coefficient of friction in the mechanics chapters;
never both in one chapter. **Darcy** friction factor \(f\) (laminar: \(f = 64/Re\)); if a source uses the Fanning factor, it is a quarter of this. Temperature \(T\) in K for gas laws and cycles; θ in °C may be used in heat transfer for differences.

**First law, engineering sign convention:** \(Q\) is heat supplied **to** the system, \(W\) is work done **by** the system, \(\Delta U = Q - W\). A Level Physics (Cambridge) uses \(\Delta U = q + W\) with work done **on** the gas: say so once per thermo chapter, in a `:::warn`.

**Electrical.** Conventional current. Capital V, I for d.c. and rms values, lower case v, i for instantaneous values, V₀ for peak. The imaginary unit is **j**. Impedance \(Z\), reactances \(X_L, X_C\) as positive sizes; power factor cos φ with φ positive when the current **lags**. \(P\) in W, \(Q\) in var, \(S\) in V A.
Three-phase: line and phase values named with subscripts L and ph. Op-amp inputs \(V_+\) and \(V_-\); supplies ±V_S; the output saturates at the supply unless a value is given. \(V_{BE} = 0.7\) V, silicon diode 0.7 V, unless told otherwise. IEC rectangular resistor symbols; standard logic-gate shapes (the distinctive ones).

**Control.** Reference \(r\), output \(y\), error \(e = r - y\), controller \(C\), plant \(G\), feedback \(H\). Negative feedback, closed-loop gain \(\dfrac{CG}{1 + CGH}\). Blocks are rectangles, the summing junction is a circle with + and − signs, signals run left to right.

## Working data table (use exactly these values; sources and ranges in FACTS.md)
| Material | ρ / kg m⁻³ | E / GPa | σ_y / MPa | σ_ts / MPa | K_IC / MPa √m |
|---|---|---|---|---|---|
| Structural steel S275 | 7850 | 210 | 275 | 410 | 60 |
| Structural steel S355 | 7850 | 210 | 355 | 470 | 60 |
| Stainless steel (304) | 7900 | 200 | 210 | 520 | 100 |
| Grey cast iron (EN-GJL-250) | 7200 | 110 | – (brittle in tension) | 250 | – |
| Aluminium alloy 6082-T6 | 2700 | 70 | 260 | 310 | 30 |
| Copper | 8930 | 120 | 70 | 220 | 60 |
| Titanium alloy Ti-6Al-4V | 4430 | 114 | 880 | 950 | 60 |
| CFRP | 1550 | 110 | – | 600 | 40 |
| GFRP | 1850 | 20 | – | 180 | 15 |
| Wood, along the grain | 650 | 12 | 40 | 60 | 6 |
| Concrete | 2400 | 30 | 40 (compression) | 3 | 0.4 |
| Soda-lime glass | 2460 | 70 | – | 33 | 0.6 |
| Alumina | 3800 | 350 | – | 400 | 4 |
| ABS | 1050 | 2.2 | 40 | 45 | 2 |
| Nylon | 1130 | 2.9 | 60 | 90 | 3 |
| Polycarbonate | 1200 | 2.2 | 62 | 66 | 3 |
| Polyethylene (HDPE) | 950 | 0.8 | 25 | 30 | 1.5 |
| Polypropylene | 900 | 1.2 | 30 | 35 | 4 |

- Shear modulus G: steel 81 GPa, aluminium 26 GPa. Poisson's ratio: steel 0.3, aluminium 0.33.
- Expansion α / 10⁻⁶ K⁻¹: steel 12, aluminium 23, copper 16.5, glass 9.0, Invar 1.5. Conductivity k / W m⁻¹ K⁻¹: copper 385, aluminium 205, steel 50, glass 0.8, concrete 0.8, brick 0.6, water 0.6, wood 0.12, mineral wool 0.04, polystyrene foam 0.033, still air 0.024.
- Water: ρ = 1000 kg m⁻³ (998 at 20 °C), μ = 1.00 × 10⁻³ Pa s, c = 4180 J kg⁻¹ K⁻¹. Air: ρ = 1.20 kg m⁻³ at 20 °C, μ = 1.8 × 10⁻⁵ Pa s, R = 287 J kg⁻¹ K⁻¹, c_p = 1005, c_v = 718 J kg⁻¹ K⁻¹, γ = 1.40. Atmospheric pressure 101 kPa.
- Universal beams (I_xx, Z_xx, area): the FACTS.md table (grep "Universal beams").
- E24 values: 10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91 and their decades.
- UK mains: 230 V rms, 50 Hz; three-phase 400 V line voltage.
- A typical property varies with grade and treatment: say "typical value" once per chapter, then use the number.
- Prices, fatigue data, motor data, component data sheets: invent realistic values **inside the question** ("The data sheet gives …"), never as facts about a real product.

## Depth, structure and tone
- Every topic chapter has every section of kit/STYLE.md and goes from zero to first-year level: **5,000–9,000 words** where the topic needs it. Never thin a chapter to save effort; never pad.
- Per topic chapter at least: 5 `:::def`, 5 worked examples (`:::eg`) including one design decision ("choose a size", "is it safe?"), one `Spot the error`, 6–8 practice questions, 6–8 exam-practice questions ★ to ★★★ with marks, 1–2 stretch problems, 6–8 quiz questions, 6–10 checklist lines (one per outcome of the package), a recap, links.
- At least 3 figures or widgets per topic chapter, each doing a job the text cannot.
- **The engineer's loop** runs through every calculation chapter: sketch → model and assumptions → calculate → check (units, limiting case, order of magnitude) → decide. Every worked example ends with a check or a decision, not only a number.
- One `:::story` or `:::career` box per chapter at most, about a real structure, machine or job, with facts you have verified. If a date or number cannot be verified, leave it out.
- End each topic chapter with a short section "**Limits of the model**" (3–6 lines): what the simple theory ignores and where the first year goes next.
- Prose: British English, short sentences, "you". Define a term before using it. No em-dash asides, no hype, no emojis.

## Course rules (learned in the other courses)
1. **Verify a fact and state it, or leave it out.** No hedges about the making of the course ("at the time of writing", "we could not confirm", "check this").
2. Every number is recomputed in checks/`<id>`.py from unrounded values: worked examples, answers, quiz options, figure labels, table entries. Carry unrounded values; show rounded ones.
3. Every figure is drawn by a generator in data/ that checks its own labels against lines and other labels: copy the `Fig` class of `data/eng.beams.figs.py`. Then look at it once in light and once in dark at phone width.
   Arrowheads: use `marker-end="url(#ahs)"` (small). `#ah` grows with the line width and hides short arrows. Keep value labels beside dashed guide lines, never on them. Use one exact Bézier (`Q`) for a parabola: it keeps the SVG short.
4. A **drawing must be physically right**: forces in balance on a free-body diagram, diagrams that close to zero, currents that add up, arrows on the correct side. Compute plotted shapes; never sketch them by eye.
5. Never put an answer in the question's figure, `aria-label` or caption.
6. Quiz: exactly one right answer; the options are of similar length; the right answers are spread over the positions.
7. Mark lines: one token per creditable step; the total equals `[n marks]`. Spot-the-error blocks name the line, the lost mark and the fix.
8. Practice never repeats the numbers or the wording of a worked example.
9. Every hint adds a step; the last hint is not the answer.
10. A widget is introduced by what to try and followed by what the reader should have seen. The page makes sense without it.
11. Do not use a symbol for two things in one chapter. If two topics clash, add a subscript and say so.
12. Refer forward sparingly ("you will use this in [Bending stress and deflection](#eng.bending)") and never depend on a later chapter.
13. `Next:` goes to the next chapter in course.json order.
14. Safety: no instructions for mains wiring, pressurised systems, engines or machine tools beyond what a school workshop teaches; practical suggestions use low voltage (up to 12 V d.c.), hand tools and safe loads.
15. Edit chapters with Write/Edit only; Python figure generators go in data/ and print SVG that you paste.

Added after the review of P1–P4:

16. **Depth check before `done`.** Read the package's outcomes and "Cover" list line by line and point to the place in the chapter that teaches each one. A mention is not teaching: a quantity you define must be used in a worked example or a question, a formula you quote needs its reason, and a case study the package names needs its evidence, its cause and its lesson. A chapter more than about 1,500 words under the package's estimate is nearly always missing something on that list. Add what is missing, never padding.
17. A `:::proof` shows every step. Never "working this through gives" or "it can be shown that".
18. Spot the error: put a **blank line between** "Line 1: …", "Line 2: …" and so on, and between the steps of the correct working. Lines that follow each other directly run together into one paragraph. **The same holds in every worked example and answer:** each step that starts with a bold name ("**Gain.** …", "**Check.** …") needs a blank line before it. A wrong step **earns** [M0]; it does not "lose" it.
19. Trace every flowchart and block diagram once round its loop: does it do again what must be done again (such as reading the sensor)?
20. Do not name parts of a figure or widget by colour or by "dark" and "light" (dark mode swaps them): say thick, dashed, left, or use a label.
21. When a widget has a filter or a mode, every readout and list must follow it. Try each button once and read the text output as well as the picture.
22. **Every outcome needs a question, not only an example.** Before `done`, write the outcome numbers beside your Practice and Exam practice questions: each outcome of the package appears at least once, in practice or exam practice.
23. "Turns out to be", "integrating gives" and "by analogy" before a result count as a missing proof: write the steps in a `:::proof`. Rule 17 covers formulas in the running text too.
24. Check every everyday comparison with a number before you write it (30 °C water does not scald). When two sources disagree on a detail of a story, leave the detail out.
25. Labels on a widget's canvas: look at the lowest and highest slider settings and at every mode; a label may not touch a curve, a tick label or the frame. Give each mode a `data-` attribute, so `shot` can show it.
26. A node test's stand-in for `W` must behave as kit/WIDGETS.md says: `W.animate(…).running` is a true/false property, so `anim.running()` throws in the page (a wrong stand-in hid a dead Play button in eng-phasor). Press every button once in the real preview; neither the probe nor a node test does that.

Added after the review of P15–P18:

27. A free-body diagram must balance in **moments** as well as in forces: put equal and opposite arrows on one line, and check the distances of the others. A "bottom edge" or "pivot" named in the text must be visible in the figure. A shaft enters a drum or wheel along its axis: draw the drum from the side.
28. Before you write "without this part it would fail", remove the part from the model and check. (In a truss a zero-force member may brace a joint, but so may its neighbour.) Before you write "n times more shaking", say of what: force, movement or stress; stiffness changes them differently.
29. Substitute the number the question gives, not a more exact one you know (0.0222, not 0.02218). Use the FACTS.md value for exactly that material (glulam 0.512 kg CO₂e per kg, not softwood 0.263).
30. A practical setting must be safe as described: no stored hot tap water below 60 °C, no loose lithium cells in student projects.

## Widgets
Names start with `eng-`; each belongs to one package (specs in the package files). Never use `data-w` for a value: it is the widget's name, and the browser ignores a second one (`eng-beam` uses `data-u` for its distributed load). `eng-beam` (gold chapter) may be used in P3 and P17 chapters.
Reuse these from other courses (they show as placeholders in the preview, and work in the full site): `phys-divider`, `phys-rc`, `phys-ac`, `phys-iv`, `phys-shm`, `phys-stretch`, `phys-gas`, `phys-wave`, `resultant`, `incline`, `vt`, `projectile`,
`graph`, `normal`, `units`, `argand`, `fm-de`, `fm-matrix`, `cs-logic`, `cs-kmap`, `cs-binary`. Use one only where its package names it, with the attributes below and no others. You cannot see them (placeholders in the preview), so
write the "what to try" and "what you should have seen" text only for what this list says they do (from the Organizer, 23 December 2026):
- `graph`: plots functions of x. With no attributes it shows y = x² and **has no input box**. `data-fns="k + (s - k)*exp(-x/a); k"` (up to a few, separated by ;) `data-x="0,10"` `data-y="-1,10"` `data-params="s=9,0,9,0.5; k=4,0,9,0.5"` (sliders: name=start,min,max,step; single letters) `data-labels="…; …"`; `data-edit="1"` adds a box to type functions.
- `fm-de`: only **second order, unforced**: a y″ + b y′ + c y = 0. `data-a data-b data-c data-y0 data-v0`. Good for free vibration (a = mass, b = damping, c = stiffness), wrong for first-order systems: use `graph` for those.
- `units`: converter for length, mass, time, volume, energy, pressure and temperature. **No areas, speeds, forces or rev/min.** `data-tab="convert|prefix|base"` `data-q="pressure"` `data-v="2.2"`.
- `argand`: `data-mode="ops" data-z1="3,2" data-z2="1,-1"` (sum, product …) or `data-mode="locus" data-locus="circle" data-a="3,2" data-k="2"`. It uses i, not j: say so.
- `fm-matrix`: a 2 × 2 matrix acting on a shape. `data-m="3,1,2,2" data-shape="square|triangle|L" data-show="grid,det,invariant,eigen"`.
- `normal`: areas under a normal curve. `data-mu="50" data-sigma="8" data-a="42" data-b="60" data-mode="between"` (or `below` with `data-a` only).
- `resultant`: adds up to four forces, size@angle. `data-forces="12@0; 10@120"`. No moments, no free-body diagram.
- `incline`: a block on a rough slope, **g = 10**: say so. `data-angle data-mu data-mass data-force data-fangle data-m2` (hanging mass). Limits: block mass 0.5–20 kg, hanging mass 0–20 kg in steps of 0.5, angle 0–70°, μ 0–1.5, force 0–150 N. Values outside a borrowed widget's limits are cut and show a warning, so choose example numbers that fit.
- `vt`: velocity–time graph of straight segments with displacement. `data-segs="0,0; 8,20; 38,20; 50,0"`. `projectile`: `data-speed="20" data-angle="45" data-height="0"`.
- `phys-divider`: potential divider with a sensor. `data-mode="thermistor|ldr" data-pos="top|bottom" data-vin="6" data-r="10"` (kΩ).
- `phys-rc`: capacitor through a resistor. `data-c="100"` (µF) `data-r="50"` (kΩ) `data-v="9" data-mode="discharge|charge" data-show="v|q|i|ln"`.
- `phys-ac`: rectifying and smoothing only (no phasors, no impedance). `data-v0="10" data-f="50" data-mode="none|half|full" data-c="100"` (µF) `data-r="1"` (kΩ).
- `phys-iv`: `data-c="resistor|lamp|diode|thermistor"`. `phys-stretch`: a wire stretched and unloaded, `data-material="steel|copper|rubber" data-l="2.0"` (m) `data-d="0.50"` (mm); its steel and copper values differ from our table: quote none.
- `phys-shm`: `data-mode="shm" data-x0="0.05" data-f="0.5" data-damp="none|light|critical|heavy"` or `data-mode="resonance" data-ratio="0.8" data-b="0.3"` (b is damping ÷ ω₀, not ζ).
- `phys-gas`: molecules in a box with a movable wall. `data-n="60" data-t="300" data-gas="n2"`. `phys-wave`: `data-mode="progressive|stationary" data-a data-lambda data-f data-n`.
- `cs-logic`: `data-tab="gates" data-gate="XOR"` or `data-tab="expr" data-expr="(A AND B) OR NOT C"` (A to D). `cs-kmap`: `data-vars="4" data-ones="0,1,2,5"`. `cs-binary`: `data-bits="8" data-value="-37" data-mode="convert|add"`.
Name the reused widgets and the text beside them in your note for the reviewer: the Organizer tries them on the full site.

## Exam-readiness plan (why these chapters)
- **ESAT**: a guide (`eng.exam.esat`) and three full practice modules (`eng.mock.admissions` = Mathematics 1, `eng.mock.maths2`, `eng.mock.physics`): 27 questions, 40 minutes, no calculator each. They are three chapters because the real modules are timed separately.
- **H404**: `eng.exam.design`. The papers mix calculation with sketches, notes and extended answers judged by levels, which Maths and Physics students have never practised, so a guide with model answers is needed. Two full mocks (`eng.mock.h404a`, `eng.mock.h404b`; user decision, 24 Dec 2026): Paper 2 comes with its own original resource booklet on the page.
- **Eduqas Electronics**: `eng.exam.electronics`. The papers test circuit design, timing diagrams and assembler with a Data Booklet, so the guide teaches using the booklet and design answers. Two full mocks (`eng.mock.eduqas1`, `eng.mock.eduqas2`; user decision, 24 Dec 2026).
- `eng.problems`, `eng.problems2`: mixed problems across chapters, which is how first-year examples papers and interviews feel.

## Gold chapter
**`eng.beams`** (Beams: shear force and bending moment), with `checks/eng.beams.py`, `widgets/eng-beam.js` and `data/eng.beams.figs.py` (figure generator). Copy its structure, depth, figure style and check style.

## Packages
P1 Foundations · P2 Statics and trusses · P3 Stress, bending, torsion · P4 Materials · P5 Dynamics and rotation · P6 Mechanisms and vibrations · P7 Fluids · P8 Thermodynamics · P9 Heat and energy · P10 Circuits, AC power, machines ·
P11 Analogue electronics · P12 Signals and digital · P13 Microcontrollers, sensors, control · P14 Design and manufacturing · P15 Quality, safety, project · P16 Careers and applications · P17 Mixed problems · P18 ESAT guide and Mathematics 1 mock ·
P19 ESAT mocks: Mathematics 2, Physics · P20 Written-paper guides and course map · P21 H404 mocks · P22, P23 Eduqas mocks. P16 to P20 come after P1 to P15 are written, because they link to and draw on them.

## Verified links for `:::links`
Use only these (all returned 200, or opened in a browser, on 23 December 2026). End each block with `Links checked 23 December 2026.`

**General, every area**
- watch: The Efficient Engineer https://efficientengineer.com/topics/ · short animated videos on mechanics and fluids; sections: /statics/ /strength-of-materials/ /material-properties/ /materials-science/ /mechanical-design/ /dynamics/ /fluid-mechanics/ /heat-transfer/
- practise: Isaac Science https://isaacscience.org/ · free physics, maths and chemistry problems with hints, from GCSE to university entry
- practise: I Want to Study Engineering https://i-want-to-study-engineering.org/ · problem sets for engineering applicants
- read: The Engineering ToolBox https://www.engineeringtoolbox.com/ · tables and formulae
- read: HyperPhysics https://hyperphysics.gsu.edu/hbase/index.html · concept maps
- explore: PhET (University of Colorado) simulations, addresses under each area
- practise: Save My Exams, OCR A Level Physics topic questions https://www.savemyexams.com/a-level/physics/ocr/17/topic-questions/ [paid] · AQA Physics topic questions https://www.savemyexams.com/a-level/physics/aqa/17/topic-questions/ [paid]
- practise: Physics & Maths Tutor, Engineering Physics (AQA) https://www.physicsandmathstutor.com/physics-revision/a-level-aqa/engineering-physics/ [unofficial] · rotational dynamics, first law, engines, heat pumps

**Maths, units, drawing**: watch Khan Academy physics https://www.khanacademy.org/science/physics · explore Desmos https://www.desmos.com/calculator · explore Underground Mathematics https://undergroundmathematics.org/ · read SI units (NPL) https://www.npl.co.uk/resources/the-si-units · read GD&T Basics https://www.gdandtbasics.com/ · explore Onshape for education https://www.onshape.com/en/education/ · explore FreeCAD https://www.freecad.org/

**Statics, stress, beams**: read and practise Engineering Statics (open textbook with interactive exercises): equilibrium of rigid bodies https://engineeringstatics.org/Chapter_05.html · structures and trusses https://engineeringstatics.org/Chapter_06.html · centroids https://engineeringstatics.org/Chapter_07.html · internal forces https://engineeringstatics.org/Chapter_08.html · second moments of area https://engineeringstatics.org/Chapter_10.html ·
watch shear force and bending moment diagrams https://efficientengineer.com/shear-force-and-bending-moment-diagrams/ · explore SkyCiv beam calculator https://skyciv.com/free-beam-calculator/ · truss calculator https://skyciv.com/free-truss-calculator/ · section calculator https://skyciv.com/free-moment-of-inertia-calculator/ · read MechaniCalc beams https://mechanicalc.com/reference/beam-analysis · strength of materials https://mechanicalc.com/reference/strength-of-materials · buckling https://mechanicalc.com/reference/column-buckling · bolted joints https://mechanicalc.com/reference/bolted-joint-analysis ·
read trusses in real buildings https://steelconstruction.info/topics/design/trusses/ · practise IndiaBIX strength of materials (multiple choice) https://www.indiabix.com/civil-engineering/strength-of-materials/ [unofficial] · explore Balancing Act https://phet.colorado.edu/en/simulations/balancing-act · read MIT Mechanics & Materials I https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/ · MIT Mechanics of Materials https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/ · watch Practical Engineering https://practical.engineering/ · read beam bending https://www.doitpoms.ac.uk/tlplib/beam_bending/index.php

**Materials**: DoITPoMS (University of Cambridge), all `read`/`explore`: https://www.doitpoms.ac.uk/tlplib/ + mechanical_testing_metals, mechanical_properties, deformation, dislocations, steel, polymerbasics, fibre_composites, brittle_fracture, creep, casting, metal-forming-1, add_manuf, recycling-metals, tribology, batteries, semiconductors, thermal_electrical, fem (each + `/index.php`) · read MechaniCalc material properties https://mechanicalc.com/reference/mechanical-properties-of-materials · fracture mechanics https://mechanicalc.com/reference/fracture-mechanics · fatigue crack growth https://mechanicalc.com/reference/fatigue-crack-growth · explore Hooke's law https://phet.colorado.edu/en/simulations/hookes-law

**Dynamics, machines, vibration**: read MIT Engineering Dynamics https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/ · explore gears https://ciechanow.ski/gears/ · bicycle https://ciechanow.ski/bicycle/ · mechanical watch https://ciechanow.ski/mechanical-watch/ · 507 Mechanical Movements https://507movements.com/ · read tec-science, mechanical power transmission https://www.tec-science.com/mechanical-power-transmission/ · explore masses and springs https://phet.colorado.edu/en/simulations/masses-and-springs · normal modes https://phet.colorado.edu/en/simulations/normal-modes · practise IndiaBIX mechanical engineering https://www.indiabix.com/mechanical-engineering/ [unofficial]

**Fluids**: explore PhET fluid pressure and flow https://phet.colorado.edu/en/simulations/fluid-pressure-and-flow · under pressure https://phet.colorado.edu/en/simulations/under-pressure · watch and practise LearnChemE fluid mechanics https://learncheme.com/screencasts/fluid-mechanics/ · quizzes https://learncheme.com/quiz-yourself/interactive-self-study-modules/ · read NASA aerodynamics https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/learn-about-aerodynamics/ · Bernoulli https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/bernoullis-equation/ · drag https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/ · explore airfoil https://ciechanow.ski/airfoil/ · read Moody diagram https://www.engineeringtoolbox.com/moody-diagram-d_618.html · MIT Fluid Dynamics https://ocw.mit.edu/courses/2-06-fluid-dynamics-spring-2013/

**Thermodynamics, heat, energy**: watch LearnChemE thermodynamics https://learncheme.com/screencasts/thermodynamics/ · heat transfer https://learncheme.com/screencasts/heat-transfer/ · explore gas properties https://phet.colorado.edu/en/simulations/gas-properties · energy forms https://phet.colorado.edu/en/simulations/energy-forms-and-changes · explore internal combustion engine https://ciechanow.ski/internal-combustion-engine/ · Animated Engines https://animatedengines.com/ · read MIT thermodynamics notes https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/notes.html ·
read heat pumps https://www.explainthatstuff.com/heatpumps.html · Energy Saving Trust heat-pump guide https://energysavingtrust.org.uk/advice/in-depth-guide-to-heat-pumps/ · explore live GB grid https://grid.iamkate.com/ · read UK energy statistics (DUKES) https://www.gov.uk/government/collections/digest-of-uk-energy-statistics-dukes · Our World in Data https://ourworldindata.org/energy · Sustainable Energy without the Hot Air https://www.withouthotair.com/ · circular economy https://www.ellenmacarthurfoundation.org/topics/circular-economy-introduction/overview

**Electrical, electronics**: watch and practise Khan Academy electrical engineering https://www.khanacademy.org/science/electrical-engineering · explore Falstad circuit simulator https://www.falstad.com/circuit/ · PhET d.c. kit https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc · a.c. kit https://phet.colorado.edu/en/simulations/circuit-construction-kit-ac · generator https://phet.colorado.edu/en/simulations/generator · Tinkercad Circuits https://www.tinkercad.com/circuits · read Ultimate Electronics https://ultimateelectronicsbook.com/ ·
read SparkFun tutorials https://learn.sparkfun.com/tutorials + /transistors /diodes /analog-to-digital-conversion /pulse-width-modulation /motors-and-selecting-the-right-one · Adafruit motor guide https://learn.adafruit.com/adafruit-motor-selection-guide · electric motors https://www.explainthatstuff.com/electricmotors.html · watch The Engineering Mindset https://theengineeringmindset.com/ · MIT Circuits and Electronics https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/ ·
practise and papers Eduqas Electronics (official page) https://www.eduqas.co.uk/qualifications/electronics-asa-level/ · papers https://www.savemyexams.com/a-level/engineering/wjec-eduqas/electronics/past-papers/ [unofficial]

**Signals, digital, micro, control**: explore circles, sines and signals https://jackschaedler.github.io/circles-sines-signals/ · Fourier: making waves https://phet.colorado.edu/en/simulations/fourier-making-waves · watch 3Blue1Brown Fourier transform https://www.3blue1brown.com/lessons/fourier-transforms/ · explore CircuitVerse https://circuitverse.org/simulator · read and practise CircuitVerse book https://learn.circuitverse.org/ · explore Logicly demo https://logic.ly/demo/ · read Arduino examples https://docs.arduino.cc/built-in-examples/ · Arduino learn https://docs.arduino.cc/learn/ · micro:bit Python https://python.microbit.org/v/3 ·
watch Engineering Media (Brian Douglas, control) https://engineeringmedia.com/videos · read PID explained https://pidexplained.com/pid-controller-explained/ · MIT feedback control https://ocw.mit.edu/courses/2-14-analysis-and-design-of-feedback-control-systems-spring-2014/

**Design, making, quality, safety**: read Design Council Double Diamond https://www.designcouncil.org.uk/resources/the-double-diamond/ · James Dyson Foundation resources https://www.jamesdysonfoundation.co.uk/resources · Hubs knowledge base https://www.hubs.com/knowledge-base/ · CNC guide https://www.hubs.com/guides/cnc-machining/ · injection moulding https://www.hubs.com/knowledge-base/injection-molding/ · Protolabs design tips https://www.protolabs.com/en-gb/resources/design-tips/ · NIST process control handbook https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm ·
read HSE risk assessment https://www.hse.gov.uk/simple-health-safety/risk/index.htm · HSE examples https://www.hse.gov.uk/simple-health-safety/risk/risk-assessment-template-and-examples.htm · watch CSB accident videos https://www.csb.gov/videos/ · read rail and air accident reports https://www.gov.uk/raib-reports https://www.gov.uk/aaib-reports · ethical principles (Engineering Council) https://www.engc.org.uk/resources-and-guidance/guidance-for-the-profession/ethical-principles · RAEng ethics https://raeng.org.uk/ethics ·
explore CREST Awards https://www.crestawards.org/ · Instructables https://www.instructables.com/ · papers OCR Design and Technology (official) https://www.ocr.org.uk/qualifications/as-and-a-level/design-and-technology-h004-h006-h404-h406-from-2017/assessment/ · papers H404 https://www.savemyexams.com/a-level/design-and-technology/ocr/design-engineering/past-papers/ [unofficial]

**Careers, applications, ESAT**: read UAT-UK prepare page https://esat-tmua.ac.uk/prepare/ · papers and practise ESAT guides, ENGAA and NSAA past papers https://esat-tmua.ac.uk/esat-preparation-materials/ · practise Pearson VUE practice tests https://www.pearsonvue.com/us/en/uatuk.html · read Find an apprenticeship https://www.findapprenticeship.service.gov.uk/ · Become an apprentice https://www.gov.uk/become-apprentice · T Levels https://www.tlevels.gov.uk/ · BTEC Engineering https://qualifications.pearson.com/en/qualifications/btec-nationals/engineering-aaq.html · Engineering Council https://www.engc.org.uk/ · IMechE careers https://www.imeche.org/careers-education ·
ICE what is civil engineering https://www.ice.org.uk/what-is-civil-engineering · RAEng https://raeng.org.uk/education-and-skills/schools/stem-resources · Cambridge Engineering https://www.undergraduate.study.cam.ac.uk/courses/engineering-ba-hons-meng · Oxford Engineering and the ESAT https://eng.ox.ac.uk/study/undergraduate/applications/engineering-and-science-admissions-test

Links checked 23 December 2026.

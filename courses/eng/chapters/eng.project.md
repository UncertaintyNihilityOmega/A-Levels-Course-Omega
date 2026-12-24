@chapter eng.project
@title Your own engineering project
@level guide
@paper H404 Iterative Design Project · Eduqas Component 3 · BTEC Unit 4 · EPQ and applications
@time 2 hours to read, about 10 weeks to do
@summary Nothing teaches engineering like building something, testing it and finding out why it did not behave. This guide shows you how to choose a project, plan it, keep a logbook, test fairly, report honestly and talk about it, with six ideas you can start this month.

:::why
An interviewer can learn from your grades that you can pass exams. A project shows that you can turn a vague idea into something that works, notice when it does not, and improve it. That is the daily work of an engineer, and almost anyone can practise it with a ruler, a few cheap parts and a notebook.
:::

## Why do a project

A project helps you in four ways.

- **It tests whether you enjoy engineering.** Fixing a wobbly frame at nine in the evening tells you more than any careers leaflet.
- **It turns theory into judgement.** A calculation says a beam should bend 2.2 mm. Your beam bends 2.8 mm. Explaining the difference is where learning happens.
- **It gives you evidence for applications.** The UCAS personal statement now asks three questions, including what you have done to prepare outside education and why it was useful. A project answers it with facts.
- **It gives you something to talk about.** Apprenticeship and university interviews often ask about something you have made or investigated.

You do not need expensive equipment. A clear question, honest measurements and a careful write-up matter far more than how impressive the object looks.

## Choosing a problem

A good project problem is **small**, **real** and **measurable**.

| Test | Ask yourself | Weak | Strong |
|---|---|---|---|
| Small | Can I finish a first version in three weeks? | build a flying car | hold a drone camera steady in one axis |
| Real | Does anyone, including me, care about the answer? | an object with no purpose | keep my family's tomato plants watered for a week away |
| Measurable | What number will show success? | make it better | lose no more than 5 °C in 20 minutes |

Start with a need or a question, then write one or two **success criteria** as numbers with a test, exactly as in a specification in [The design process](#eng.design). For example:

> **Question.** Which wrapping keeps a drink warm for longest?
> **Success criterion.** Temperature falls no more than 10 °C in 20 minutes from 50 °C, measured with the same thermistor every time.

:::tip Narrow it until it feels too easy
Most projects fail by being too big. Decide on the smallest version that would still answer your question. Everything else is a "stretch" that you attempt only after the first version works.
:::

Talk to someone who has the problem. Watch how they cope with it now. Their answer often changes the design: the gardener may care more that the reservoir is easy to refill than that the sensor is precise.

### Choosing between two ideas

If you cannot decide, score each idea against what matters to you, as in a weighted decision matrix. Give each factor a weight from 1 to 3 and each idea a score from 1 to 5, then multiply and add. The table compares a beam rig with a PID robot (ideas 2 and 4 under Six project ideas).

| Factor | Weight | Beam rig | PID robot |
|---|---|---|---|
| I can finish in ten weeks | 3 | 4 | 5 |
| I can measure the result well | 3 | 5 | 2 |
| Parts I can get cheaply | 2 | 3 | 2 |
| I want to learn it | 2 | 4 | 3 |
| Weighted total | | 41 | 31 |

The beam rig wins mainly because its result is easy to measure. If the totals are close, the matrix has not decided for you: pick the one you would still enjoy in week 7.

### Parts, budget and a risk check

Write a parts list in week 3 with a price and a source for each line, and a total. Borrow measuring tools. Add a spare for anything that can break, and order early because parcels are slow.

Then write a short risk assessment in the same table as your parts. For the beam rig it might be:

| Hazard | Who and how | Control |
|---|---|---|
| Falling masses | me, on my feet | keep masses near the floor, feet clear |
| Sharp strip ends | anyone handling it | file the ends, wear gloves when filing |
| Strip springing free | face or eyes | clamp at two places, do not release it suddenly |

## A ten-week plan

Ten weeks, at three to five hours a week, is enough for a solid project. Plan backwards from your deadline, and leave the last two weeks free of building.

| Week | Main task | What you should have at the end |
|---|---|---|
| 1 | Choose a problem, talk to users, write the question and criteria | a one-page brief |
| 2 | Research: how others solved it, relevant theory | notes, sources and first sketches |
| 3 | Design: compare two or three ideas, make a parts list and risk assessment | a chosen design, **check point** |
| 4 | Buy and test parts separately | each part working on its own |
| 5 | Build the first prototype | something that does the job badly |
| 6 | Finish the build; plan the tests | a test plan with variables |
| 7 | Test and record | first results and graphs |
| 8 | Analyse; find the biggest weakness | a change to make, **check point** |
| 9 | Improve and retest | before-and-after data |
| 10 | Write the report and poster | the finished work |

:::html
<figure class="fig small"><svg viewBox="0 0 340 268" role="img" aria-label="Gantt chart of a ten-week project. Choose and plan in weeks 1 to 2, research 2 to 3, design 3 to 4, build 4 to 6, test 6 to 8, improve 8 to 9, report 9 to 10. A logbook runs through all ten weeks. Check points at the end of week 3 and week 8."><text class="ts" x="132.5" y="18" text-anchor="middle">1</text><text class="ts" x="153.5" y="18" text-anchor="middle">2</text><text class="ts" x="174.5" y="18" text-anchor="middle">3</text><text class="ts" x="195.5" y="18" text-anchor="middle">4</text><text class="ts" x="216.5" y="18" text-anchor="middle">5</text><text class="ts" x="237.5" y="18" text-anchor="middle">6</text><text class="ts" x="258.5" y="18" text-anchor="middle">7</text><text class="ts" x="279.5" y="18" text-anchor="middle">8</text><text class="ts" x="300.5" y="18" text-anchor="middle">9</text><text class="ts" x="321.5" y="18" text-anchor="middle">10</text><text class="ts" x="8" y="18">week</text><path class="ax" d="M122 26L332 26"/><text class="tl" x="8" y="48">Choose and plan</text><rect class="fa s-acc sw2" x="123" y="36" width="40" height="16"/><text class="tl" x="8" y="72">Research</text><rect class="fa s-acc sw2" x="144" y="60" width="40" height="16"/><text class="tl" x="8" y="96">Design</text><rect class="fa s-acc sw2" x="165" y="84" width="40" height="16"/><text class="tl" x="8" y="120">Build</text><rect class="fa s-acc sw2" x="186" y="108" width="61" height="16"/><text class="tl" x="8" y="144">Test</text><rect class="fa s-acc sw2" x="228" y="132" width="61" height="16"/><text class="tl" x="8" y="168">Improve</text><rect class="fa s-acc sw2" x="270" y="156" width="40" height="16"/><text class="tl" x="8" y="192">Report</text><rect class="fa s-acc sw2" x="291" y="180" width="40" height="16"/><text class="tl" x="8" y="216">Logbook</text><rect class="fm s-ink sw1" x="123" y="204" width="208" height="16"/><path class="fi" d="M185 232l6 6l-6 6l-6-6Z"/><text class="ts" x="185" y="260" text-anchor="middle">check</text><path class="fi" d="M290 232l6 6l-6 6l-6-6Z"/><text class="ts" x="290" y="260" text-anchor="middle">check</text></svg><figcaption>A ten-week plan. Tasks overlap, the logbook runs through all of it, and the two diamonds are dates when you stop and check.</figcaption></figure>
:::

At each **check point**, ask three questions. Is the question still the right one? Am I on time? What will I cut if I am not? Cutting a stretch goal in week 3 is good planning. Cutting the tests in week 9 ruins the project.

:::tip Test the risky part first
Find the part you are least sure about, a sensor you have never used or a joint that must take a large load, and try it in week 4 on its own. It is cheap to change your mind then.
:::

## The logbook

A **logbook** is a dated record of what you did, what you measured and what you decided, written at the time. It is your memory, your evidence that the work is yours, and the source of your report.

Each entry should have:

- the **date** and what you set out to do;
- **sketches**, with sizes and labels;
- **measurements** with units and, where you can, the uncertainty;
- what **happened**, including failures;
- **decisions** with a reason;
- the **next step**.

Write as you work, not at the weekend from memory. Never rub out or tear out a page. If something is wrong, draw one line through it and write the correction, so that the reader can see what changed. Photograph parts and rigs, and note which photo goes with which entry.

:::html
<figure class="fig">
<div style="border:1px solid var(--rule);border-radius:10px;padding:14px 16px;background:var(--card);line-height:1.55;text-align:left">
<p style="margin:0"><strong>Tue 3 March</strong> · Test 4: deflection of aluminium strip</p>
<p style="margin:8px 0 0"><strong>Aim.</strong> Find how deflection changes with mass, strip 25 × 3 mm, free length 300 mm.</p>
<p style="margin:8px 0 0"><strong>Setup.</strong> Strip clamped under a flat block; ruler fixed to a stand beside the tip; eye level with the tip.</p>
<p style="margin:8px 0 0"><strong>Readings</strong> (ruler, ± 0.5 mm): 0 g: 0.0 mm · 100 g: 2.5 · 200 g: 4.5 · 300 g: 6.5 · 400 g: 9.0 · 500 g: 11.0</p>
<p style="margin:8px 0 0"><strong>Problem.</strong> <s>Reading at 300 g was 9.0</s> Misread scale; repeated, 6.5 mm. Clamp moved slightly at 500 g.</p>
<p style="margin:8px 0 0"><strong>Decision.</strong> Add a second G-clamp. Repeat 500 g and take each reading twice, loading and unloading.</p>
<p style="margin:8px 0 0"><strong>Next.</strong> Measure thickness with a micrometer in five places.</p>
</div>
<figcaption>A sample logbook page. It records the failed reading and the loose clamp, which a tidy report would have hidden.</figcaption>
</figure>
:::

## Testing fairly

A test answers a question only if you control what else changes.

- The **independent variable** is what you change on purpose (the mass).
- The **dependent variable** is what you measure (the deflection).
- **Control variables** are kept the same (strip, length, clamp, where you read).

Change one thing at a time. Cover a good range with at least five values. Repeat each reading, and repeat the whole test after you rebuild. Check the zero before you start. If you compare two designs, test both in the same way on the same day.

### Uncertainty

No measurement is exact. State how far it might be out.

- For a single reading, use half the smallest division, or the resolution of a digital display, or more if the reading is hard to make.
- For repeated readings, quote the mean and **half the range**.
- The **percentage uncertainty** is (uncertainty ÷ value) × 100%.
- When you multiply or divide quantities, **add** their percentage uncertainties. When a quantity is raised to a power, multiply its percentage uncertainty by that power.

:::eg In the logbook rig, the deflection is plotted against the mass, and the best line through the origin has a gradient of 22.2 mm per kg. The strip is 25.0 ± 0.1 mm wide, 3.00 ± 0.01 mm thick and 300 ± 1 mm long, and the gradient is uncertain by 3%. Find the Young modulus and its uncertainty. A cantilever with an end load deflects by \(\delta = PL^3/(3EI)\) with \(I = bd^3/12\).
\(I = \dfrac{25.0 \times 3.00^3}{12} = 56.25\,\mathrm{mm^4} = 5.625 \times 10^{-11}\,\mathrm{m^4}\)

The load is \(P = mg\), so \(\dfrac{\delta}{m} = \dfrac{gL^3}{3EI}\), and the gradient \(k = 22.2 \times 10^{-3}\,\mathrm{m\,kg^{-1}}\).

\[E = \frac{gL^3}{3Ik} = \frac{9.81 \times 0.300^3}{3 \times 5.625 \times 10^{-11} \times 0.0222} = 7.07 \times 10^{10}\,\mathrm{Pa}\]

**Uncertainty.** Width 0.4%. Thickness 0.33%, cubed: 1.0%. Length 0.33%, cubed: 1.0%. Gradient 3%. Total \(0.4 + 1.0 + 1.0 + 3 = 5.4\%\), which is about 4 GPa.

**Result.** \(E = 71 \pm 4\,\mathrm{GPa}\). The typical value for this aluminium alloy, 70 GPa, lies inside the range, so the result agrees with it.

**Check.** Thickness is cubed, so a thickness error matters three times as much as a width error of the same percentage. Measuring 3 mm with a ruler to ± 0.5 mm would give 17%, or 50% after cubing, and the result would be worthless. Choose the instrument for the term that matters.
:::

### Graphs that answer the question

Plot graphs with labelled axes and units, and draw a best-fit line. A straight-line graph is powerful: its gradient gives a property, and its intercept or curvature shows where your model fails.

- Put the independent variable on the horizontal axis and use most of the paper.
- If theory says \(y = kx^3\), plot \(y\) against \(x^3\): a straight line through the origin supports the law. To **find** an unknown power, plot \(\ln y\) against \(\ln x\); the gradient is the power, as in [Exponentials and logarithms](#math.p3.logs).
- A line that misses the origin suggests a zero error or a fixed effect, such as the sag of the strip under its own weight.
- Points that bend away from the line at high load show where the model stops being true: the material yields, the deflection is too large, or the clamp slips.

For a single number, compare it with the value you expected using the **percentage difference**, (yours − expected) ÷ expected × 100%. A rig that gives 71 GPa where 70 GPa is expected differs by 1.4%, well inside its 5.4% uncertainty. A beam that bends 2.8 mm where theory says 2.24 mm differs by 25%: far more than the uncertainty, so something real is going on, and finding it is the best part of your report.

### When it does not work

Something will not work. Treat it as a small investigation.

1. **Describe** the fault exactly: what you expected, what happened, and when.
2. **Split** the system and test each part alone: does the sensor read correctly? Does the motor turn on a battery?
3. **Measure**, do not guess: check the supply voltage and each connection with a meter.
4. **Change one thing** at a time and write down the result.
5. **Look at the joins**: loose wires, glue, clamps and solder cause most faults in student projects.

:::warn Honest results
Never invent a reading or delete one because it does not fit. If you leave a point out of a line, say so and give your reason. A result that disagrees with theory, explained, is worth more than a perfect one that was adjusted. Changing data to look right breaks the first rule of engineering ethics, honesty, described in [Safety, risk, reliability and ethics](#eng.safety).
:::

## Six project ideas

Each idea uses low voltage, hand tools and cheap parts. Do a short risk assessment first. The prices of parts vary, so set yourself a budget before you start.

### 1. Model bridge tested to failure

**Aim.** Build a truss bridge of a fixed span that holds the most load for its own mass.

**What to measure.** The mass of the bridge, the load at failure and the **efficiency** (load held ÷ mass of bridge). Film the failure to see which member went first.

**Parts.** Lollipop sticks, balsa strips or dry spaghetti; wood glue; a bucket, sand or water to load it; kitchen scales.

**Theory.** [Trusses](#eng.trusses) for the forces in each member; [Torsion and buckling](#eng.torsion) for why long thin members buckle first in compression.

**First version.** A flat truss on two books, loaded with coins in a bag, before you build the full one.

**Watch out for.** Glue joints usually fail before the sticks do, and a truss that twists sideways fails early. Build two matching sides and join them with cross-bracing.

**Stretch.** Calculate the force in the failed member and compare it with a test of a single stick. An 80 g bridge that holds 12 kg has an efficiency of 150.

Load it just above the floor so that nothing falls far, and keep your feet and hands clear of the bucket.

### 2. Beam deflection rig to measure the Young modulus

**Aim.** Find \(E\) for an aluminium strip from how far it bends, and compare it with the table value.

**What to measure.** Deflection against mass, the strip's size and its free length.

**Parts.** An aluminium strip about 25 mm × 3 mm × 400 mm, two G-clamps, a ruler on a stand, slotted masses or bags of coins weighed on scales, a micrometer or vernier caliper (borrow one).

**Theory.** [Bending stress and deflection](#eng.bending).

**First version.** Clamp the strip, hang one mass, and see whether you can read the drop.

**Watch out for.** With 100 g on the strip above, theory predicts only 2.2 mm, so use several masses and read carefully. Stop adding load if the strip stays bent when unloaded: it has yielded.

**Stretch.** Repeat with a wooden strip, or with a longer free length, and check whether \(\delta \propto L^3\).

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="A thin aluminium strip on a bench top, sticking out a length L of 300 millimetres. A mass hanger at the free end pulls it down. A vertical ruler beside the tip measures the deflection delta. The unloaded position is dashed and the loaded position curves downwards."><rect class="f2 s-ink sw1" x="10" y="92" width="84" height="100"/><text class="tl" x="52" y="148" text-anchor="middle">bench</text><rect class="f3 s-ink sw1" x="36" y="78" width="46" height="9"/><text class="tl" x="59" y="58" text-anchor="middle">clamp block</text><path class="ln-m dash" d="M94 86L270 86"/><path class="ln thick" d="M10 88L94 88Q190 90 270 118"/><path class="ln thin" d="M270 118L270 158"/><rect class="f1 s-ink sw1" x="256" y="158" width="28" height="20"/><text class="tl" x="270" y="196" text-anchor="middle">masses</text><path class="ln" d="M302 40L302 200"/><path class="ln thin" d="M302 46L309 46"/><path class="ln thin" d="M302 55L306 55"/><path class="ln thin" d="M302 64L306 64"/><path class="ln thin" d="M302 73L306 73"/><path class="ln thin" d="M302 82L309 82"/><path class="ln thin" d="M302 91L306 91"/><path class="ln thin" d="M302 100L306 100"/><path class="ln thin" d="M302 109L306 109"/><path class="ln thin" d="M302 118L309 118"/><path class="ln thin" d="M302 127L306 127"/><path class="ln thin" d="M302 136L306 136"/><path class="ln thin" d="M302 145L306 145"/><path class="ln thin" d="M302 154L309 154"/><path class="ln thin" d="M302 163L306 163"/><path class="ln thin" d="M302 172L306 172"/><path class="ln thin" d="M302 181L306 181"/><path class="ln thin" d="M302 190L309 190"/><text class="tl" x="314" y="32" text-anchor="end">ruler</text><path class="c1 sw2" d="M322 86L322 118"/><path class="c1 sw2" d="M316 86L328 86"/><path class="c1 sw2" d="M316 118L328 118"/><text class="tl" x="328" y="140" text-anchor="middle">δ</text><path class="ln-m thin" d="M94 26L94 42"/><path class="ln-m thin" d="M270 26L270 42"/><path class="ln-m thin" d="M94 34L270 34"/><text class="tl" x="182" y="24" text-anchor="middle">L = 300 mm</text><text class="ts" x="170" y="222" text-anchor="middle">dashed: unloaded position</text></svg><figcaption>A cantilever rig for measuring the Young modulus. The strip is clamped to a bench; masses hang at the free end; a ruler beside the tip measures how far it drops.</figcaption></figure>
:::

The strip is clamped flat, so the fixed end can be treated as built in. If the clamp allows the root to tilt, the tip drops more than the theory says and your \(E\) comes out low. Read the ruler with your eye level with the tip to avoid parallax.

### 3. Wind-turbine blade angle

**Aim.** Find the blade pitch angle (the angle between the flat of the blade and the plane in which the blades spin) that gives the most electrical power from a desk fan.

**What to measure.** Voltage across a resistor at each angle; power \(P = V^2/R\). For example, 1.2 V across 10 Ω is 0.144 W. Keep the fan speed, distance and resistor the same.

**Parts.** A small d.c. motor used as a generator, a hub with card or thin plastic blades, a protractor template, a 10 Ω resistor, a multimeter, a desk fan with its guard fitted.

**Theory.** [Transformers, motors and generators](#eng.motors) (a motor driven round works as a generator) and [Energy systems and sustainability](#eng.energy).

**First version.** Card blades on a cork, turning the motor, with the meter across the resistor.

**Watch out for.** The wind from a desk fan varies across its face, so fix the turbine in one marked place. Unbalanced blades shake and lose power. Let the speed settle before you read.

**Stretch.** Change the number of blades, or the load resistance, and find the best combination. Keep your face and hands away from the spinning blades and wear safety glasses.

### 4. Line follower or ball balancer with PID control

**Aim.** Make a small robot follow a line smoothly, or tilt a beam to hold a ball at its centre.

**What to measure.** Lap time, the overshoot after a bend and the settling time, for each set of gains \(K_p\), \(K_i\), \(K_d\).

**Parts.** A micro:bit or Arduino board, two small geared motors with a driver (or one servo for the balancer), two reflectance sensors or a distance sensor, a battery pack of a few volts.

**Theory.** [Control systems and feedback](#eng.control) and [Microcontrollers and programming](#eng.micro).

**First version.** Proportional control only (\(K_i = K_d = 0\)). Get it following, however badly, before adding the other terms.

**Watch out for.** Battery voltage falls during testing and changes the behaviour, so note it in the logbook. Sensor readings change with the room's light: calibrate on the day.

**Stretch.** Log the error over time and plot it. Explain what each gain did, using your graphs.

### 5. Plant-watering controller

**Aim.** Water a plant only when the soil is dry, and keep it between two moisture levels for a week.

**What to measure.** Sensor readings over time, the number of pump runs and the water used. Compare with watering by hand on a fixed timetable.

**Parts.** A microcontroller, a soil-moisture sensor, a small 5 V pump with a transistor or MOSFET driver and a flyback diode, tubing and a reservoir.

**Theory.** [Sensors, actuators and instrumentation](#eng.sensors), [Diodes, transistors and power supplies](#eng.electronics) for the driver, and hysteresis (two thresholds) so that the pump does not flicker on and off.

**First version.** Sensor and light-emitting diode only: the lamp shows "water me". Add the pump once the readings make sense.

**Watch out for.** Cheap resistive probes corrode, so capacitive sensors last longer. Give the pump its own supply with a shared 0 V, or its start may reset the controller.

**Stretch.** Add a float switch that stops the pump when the reservoir is empty (a fail-safe feature). Keep water and electronics apart, with the electronics higher than any possible leak.

### 6. Insulation test with thermistors

**Aim.** Compare how quickly warm water cools in containers wrapped in different materials.

**What to measure.** Temperature every minute for 30 minutes. Plot \(\ln(\theta - \theta_{room})\) against time: a straight line means exponential cooling, and its gradient is \(-1/\tau\), where \(\tau\) is the time constant.

**Parts.** Identical cans or cups with lids, thermistors read by a microcontroller (or thermometers), foam, wool, foil, bubble wrap, a kettle used by an adult or warm tap water, about 50 °C.

**Theory.** [Heat transfer](#eng.heat) and [Sensors, actuators and instrumentation](#eng.sensors).

**First version.** One cup, one thermistor or thermometer, readings every minute, and a graph.

**Watch out for.** Use the same mass of water, the same starting temperature and the same place in the room. Draughts and sunlight change the result. Lids matter a lot, so always fit them.

**Stretch.** For water at 50 °C in a room at 20 °C that reads 40 °C after 10 minutes, \(\tau = 10/\ln(30/20) = 24.7\) minutes. Predict the temperature at 30 minutes, then measure it. Also change the lid to see how much heat leaves from the top.

## Safety

:::warn Project safety
- Use low voltage only, up to 12 V d.c., from batteries or a ready-made power adapter. Never work on mains wiring.
- Use ordinary AA cells (alkaline or rechargeable NiMH) in a holder. Do not use loose lithium cells or packs: they can catch fire if they are short-circuited, damaged or charged wrongly.
- Use hand tools and school-workshop tools you have been taught. Do not use engines, pressurised containers or machine tools without trained supervision.
- Keep loads small and close to the ground, and stand clear of anything that could fall or spring.
- Wear safety glasses when cutting, breaking or spinning things.
- Write a short risk assessment before building, using [the five steps](#eng.safety), and show it to a teacher or adult.
:::

## Writing the report and the poster

Write the report for someone clever who has never seen your project. Keep it short and clear.

| Section | What goes in it |
|---|---|
| Title and summary | the question, what you built, the main result, in under 100 words |
| Problem and criteria | who has it, why it matters, the numbers that define success |
| Research | what others did, the theory you used, sources |
| Design | the ideas you compared, your choice and why, calculations |
| Method | how you built and tested it, enough for someone to repeat it |
| Results | tables and graphs with units and uncertainties |
| Analysis | what the results mean; why they differ from theory |
| Evaluation | did it meet the criteria? What would you change next? |
| References and thanks | every source, and anyone who helped |

Three habits make a report much stronger. Put your **main result** where nobody can miss it. Refer to every figure in the text. In the evaluation, name a **specific** weakness with its evidence ("the clamp slipped at 500 g, which adds to the deflection") and a specific fix, not "I would make it better".

The evaluation is where reports differ most. Compare two answers to "Did your rig work?"

| Weak | Strong |
|---|---|
| "The rig worked quite well but the results were not exact. Next time I would be more careful." | "The measured modulus, 71 ± 4 GPa, agrees with the table value of 70 GPa. The largest uncertainty, 3%, came from reading the ruler to 0.5 mm. A dial test indicator reading to 0.01 mm would make this term negligible, leaving the measurements of thickness and length as the next to improve." |

The strong answer states the result, compares it, names the largest error with its size, and proposes a change that targets it.

**Referencing.** Record every source as you use it, not at the end. For a web page give the author or organisation, the title, the address and the date you read it. For a book give the author, title, edition and page. Mark quotations as quotations. If code or a circuit came from somewhere, say where and what you changed. A reader should be able to find each source and see which ideas are yours.

A **poster** is a different thing: it is read standing up, in a minute or two. Use a large title, one photo of the finished rig, one clear graph, three or four short points on what you found, and your name and email only if your school allows it. Leave space; a crowded poster is not read.

:::tip Say what did not work
Failures belong in the report. "The first joint failed at 4 kg because the glue area was too small, so I doubled the overlap" shows exactly the engineering thinking a reader is looking for.
:::

## How coursework is marked

If your project is part of a qualification, its rules come first. In outline:

| Qualification | Project work |
|---|---|
| OCR A Level Design and Technology: Design Engineering (H404) | Iterative Design Project, coursework, 100 marks, 50% |
| Eduqas A Level Electronics | Component 3 coursework, 70 marks, 20%: a microcontroller system (20 marks) and a substantial system (50 marks) |
| BTEC National in Engineering (Extended Certificate) | Unit 4 Project is coursework |

An **Extended Project Qualification** (EPQ) is a separate qualification in which you choose your own topic and can produce a made artefact with a report, or a longer essay. Your school decides whether it offers it.

For the exact requirements, mark bands, hours and deadlines, read the current specification and ask your teacher. In all of them, **the work must be your own**. Say what help you had, cite every source, follow your centre's rules on the use of AI and other tools, and never present someone else's design, code or data as yours.

## Talking about your project in an interview

Interviewers are less interested in whether the thing worked than in how you thought. Practise a two-minute account:

1. **The problem** and why you chose it.
2. **Your decision**: one choice where you compared options and used a number or a reason.
3. **What went wrong** and what you did about it.
4. **What you learned**, and what you would do with another month.

Then expect follow-up questions.

| Question | A good answer does this |
|---|---|
| Why did you use that material? | names a property and a trade-off |
| How accurate is your result? | gives the uncertainty and its largest source |
| What would happen if the load doubled? | reasons from the model, then says where it breaks down |
| Which part was yours? | is exact and honest about help and team work |

Oxford says that shortlisted applicants have problem-based interviews, so you may be asked to reason aloud about a new situation. A project is good practice: say your assumptions, sketch, estimate and check. See [Applying for engineering: tests and interviews](#eng.university) for more.

:::exam Using your project in applications
- In a personal statement, write what you did and what you learned, not a list of parts. One well-explained decision beats five adjectives.
- Keep your logbook and photos: they let you answer a question accurately months later.
- Never claim results you did not get. A follow-up question will find the gap.
:::

:::recap
- A good problem is small, real and measurable, with success criteria as numbers.
- Plan ten weeks: brief, research, design, build, test, improve, report, with check points and the risky part tested early.
- Keep a dated logbook as you go; cross out mistakes, never erase them.
- Test fairly: change one variable, control the others, repeat, and give uncertainties. Add percentage uncertainties when multiplying; multiply by the power for powers.
- Report honestly, including failures, and name specific improvements.
- Six starting points: bridge, beam rig, turbine blades, PID robot, plant waterer, insulation test.
- Use only low voltage and hand tools, keep loads small and write a risk assessment.
- Coursework must be your own work; the specification and your teacher give the exact rules.
- In an interview, tell the story of one decision, one failure and one improvement.
:::

:::links
- explore: [CREST Awards](https://www.crestawards.org/) · British Science Association · project awards for students, with ideas and guidance
- explore: [Instructables](https://www.instructables.com/) · Instructables · step-by-step builds to learn techniques from
- read: [Design resources](https://www.jamesdysonfoundation.co.uk/resources) · James Dyson Foundation · design and prototyping guides
- explore: [micro:bit Python editor](https://python.microbit.org/v/3) · Micro:bit Educational Foundation · program a microcontroller in the browser, with a simulator
- practise: [Problem sets](https://i-want-to-study-engineering.org/) · I Want to Study Engineering · questions for applicants, good interview practice
- read: [Find an apprenticeship](https://www.findapprenticeship.service.gov.uk/) · GOV.UK · what employers ask for

Links checked 23 December 2026.
:::

Next: [Applying for engineering: tests and interviews](#eng.university)

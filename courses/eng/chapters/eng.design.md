@chapter eng.design
@title The design process
@level as
@paper H404 sections 1, 2, 4 and 8 · BTEC Units 3 and 4 · First-year design
@time 9–11 hours
@summary Good products are not guessed. You will follow one design brief from the first question to the market: research the users, write a specification that can be tested, size a product for real bodies with percentiles, choose between ideas with a decision matrix, plan the work, and protect the result.

:::why
Most of engineering is not solving a set problem. It is working out what the problem is, and then choosing between answers that each give something up. A method stops you falling in love with your first idea, and it leaves evidence that others can check.
:::

## Before you start

You need tolerances from [Engineering drawings and tolerances](#eng.drawings), constraints and objectives from [Choosing a material](#eng.selection), moments from [Statics: forces, moments and free-body diagrams](#eng.statics) and the normal distribution from [The normal distribution](#math.s1.normal).

:::try Warm-up
Q: (#eng.drawings) A drawing gives a shaft diameter as \(30 \pm 0.2\,\mathrm{mm}\). A part measures 30.25 mm. Is it acceptable?
A: No. The limits are 29.8 mm and 30.2 mm.
Q: (#eng.selection) In choosing a material, what is the difference between a constraint and an objective?
A: A constraint must be met (pass or fail). An objective is something to make as large or as small as possible.
Q: (#math.s1.normal) A length is normally distributed with mean 100 mm and standard deviation 10 mm. What fraction of lengths lies above 119.6 mm?
A: \(z = 1.96\), so 0.025 (2.5%).
:::

## One brief, followed all the way

This chapter follows a single job from start to finish.

> A school workshop wants a **height-adjustable desk**. Students aged 16 to 18 will use it standing, for drawing, soldering and assembling small projects. At least one student uses a wheelchair. Staff would like to make a batch of ten in the workshop.

That short paragraph is a **design brief**. It says who has a problem and what they want, but it does not say what to build.

:::def Design brief
A short statement of the problem to be solved, the people it is for and the main limits, written before any solution is chosen.
:::

A good brief leaves room for more than one answer. "Design a desk with an electric motor" has already decided too much.

## The iterative design process

A beginner imagines design as a straight line: think of an idea, draw it, make it. Real projects loop. You make something rough, find out what is wrong with it, and change it.

:::def Iterative design
A design process that repeats a cycle of exploring needs, creating ideas and evaluating them, using what each cycle teaches to improve the next, until the design meets its specification.
:::

OCR's design courses describe the cycle with three words: **explore** (find out what is needed), **create** (produce ideas and models) and **evaluate** (test and judge them).

:::html
<figure class="fig small"><svg viewBox="0 0 340 268" role="img" aria-label="A loop of three stages joined by arrows: Explore (needs and context), then Create (ideas and models), then Evaluate (test and compare), then back to Explore. The brief enters at Explore. A final design leaves from Evaluate when it meets the specification."><rect class="f1 s-acc sw2" x="110" y="24" width="120" height="46"/><text class="tl tb" x="170" y="44" text-anchor="middle">Explore</text><text class="ts" x="170" y="61" text-anchor="middle">needs, context</text><rect class="f1 s-acc sw2" x="204" y="150" width="120" height="46"/><text class="tl tb" x="264" y="170" text-anchor="middle">Create</text><text class="ts" x="264" y="187" text-anchor="middle">ideas, models</text><rect class="f1 s-acc sw2" x="16" y="150" width="120" height="46"/><text class="tl tb" x="76" y="170" text-anchor="middle">Evaluate</text><text class="ts" x="76" y="187" text-anchor="middle">test, compare</text><path class="ln sw2" d="M234 47Q288 68 272 142" marker-end="url(#ahs)"/><path class="ln sw2" d="M200 173L144 173" marker-end="url(#ahs)"/><path class="ln sw2" d="M68 146Q52 68 104 49" marker-end="url(#ahs)"/><text class="ts" x="170" y="128" text-anchor="middle">go round again</text><path class="c3 sw2" d="M54 16L108 32" marker-end="url(#ahs)"/><text class="tl" x="12" y="16">brief</text><path class="c3 sw2" d="M76 196L76 232" marker-end="url(#ahs)"/><text class="tl" x="92" y="220">meets the specification?</text><text class="tl" x="76" y="254" text-anchor="middle">release the design</text></svg><figcaption>Iterative design: each turn of the loop uses what the last test taught. The design leaves the loop only when it meets the specification.</figcaption></figure>
:::

The UK Design Council draws a similar idea as the **Double Diamond**, with four stages: discover, define, develop and deliver. The first diamond widens (learn about the problem) and then narrows (state it clearly). The second widens (many solutions) and then narrows (one tested answer). The point is the same: **diverge** before you **converge**.

Why loop at all? A mistake found on paper costs a few minutes. The same mistake found after a mould has been cut can cost thousands of pounds. Cheap, early tests move the discoveries to the front.

:::eg A student makes a cardboard model of the desk, asks three classmates to lean on a mock top, finds that it feels too low for soldering, and changes the height range in the specification. Name the stage of each action and say why this is iteration.
Making the cardboard model is **create**. [B1]

Asking classmates to try it is **evaluate**. [B1]

Changing the specification uses what was learnt to revisit **explore** (what is needed), so the cycle has started again with better information. [B1]

**Check.** Iteration is more than repeating. If nothing learnt from the test had changed anything, it would only be a second attempt.
:::

:::story Five thousand prototypes
James Dyson saw an industrial cyclone separating dust from air at a sawmill and wondered whether a small one could replace the bag in a vacuum cleaner. His company says he built 5,127 prototypes on the way to the first bagless cleaner that worked as he wanted. His DC01 went on sale in 1993.
:::

## Explore: context, users and stakeholders

Before any sketch, find out about the **context**: where the product will be used, by whom, how often and in what conditions. A workshop desk meets solder, sawdust, knocks and careless users. A home desk does not.

:::def User
A person who directly uses the product.
:::

:::def Stakeholder
Anyone who affects a design or is affected by it: users, buyers, makers, installers, maintenance staff, and people who live with its consequences.
:::

For the desk, the users are the students. The other stakeholders include teachers (they manage the room), technicians (they build and repair it), the school's finance officer (who pays), cleaners (who move it) and students who use the room for other lessons. Their wishes often conflict, and part of your job is to notice this early.

### Ways of finding out

**Primary research** is information you collect yourself. **Secondary research** is information others have already published, such as tables of body sizes, standards, product catalogues and reviews.

| Method | What you do | Good for | Weakness |
|---|---|---|---|
| Interview | Ask one person open questions | reasons, stories, detail | slow; small sample |
| Observation | Watch people doing the task | what they really do | you do not learn why |
| Questionnaire | Ask many people the same questions | numbers and patterns | shallow; badly worded questions mislead |
| Focus group | Lead a discussion with 6 to 10 people | ideas sparking ideas | loud voices can dominate |
| Product analysis | Take existing products apart and test them | how others solved it | copies their mistakes too |
| Market research | Study buyers, prices and rivals | whether it will sell | describes today, not tomorrow |

:::warn People do not do what they say
Ask students whether they adjust a desk when they sit down, and most will say yes. Watch them and you may find that nobody does. Use observation to check what interviews claim.
:::

A good question is **open** and does not suggest its own answer. "What is difficult about working at this bench?" teaches you something. "Would you like a better, adjustable desk?" only gets a polite yes.

### SWOT analysis

:::def SWOT analysis
A four-part review of an idea or organisation: **strengths** and **weaknesses** (inside your control) and **opportunities** and **threats** (outside it).
:::

:::eg Write a SWOT analysis of the plan to make ten desks in the school workshop.
| | Helps | Harms |
|---|---|---|
| Inside (our own) | **Strengths**: designed around our users; technician can repair it; students learn from it | **Weaknesses**: ten is a tiny batch, so each costs a lot of staff time; limited machines |
| Outside | **Opportunities**: other classrooms or schools may want copies; a local firm may donate steel | **Threats**: a cheap commercial desk may appear; prices of parts may rise |

[B1] [B1] [B1] [B1] (B1 for at least one sensible point in each box)

**Decision.** The strengths are real, but the weakness in time means the design must be **simple to make**. That goes straight into the specification.
:::

:::eg Plan the research for the desk. State two methods, what each will find out and from whom.
**Observation**: watch six students soldering and drawing at the existing benches, and note posture, stooping and where tools are put. [B1] This shows the real problems without relying on memory. [B1]

**Interview**: talk to the technician and the wheelchair user about repairs, access and what gets in the way. [B1] This gives reasons and requirements that watching cannot show. [B1]

**Check.** Two methods that see different things cover each other's blind spots. Two questionnaires would not.
:::

## The specification

Research turns into a **specification**: the list of things the finished product must do, each written so that you can check it.

:::def Design specification
A list of measurable requirements that a design must meet, used to judge ideas during the project and to test the finished product at the end.
:::

:::key A requirement is a statement, a number and a test
1. **Statement:** what must be true ("the top carries a load").
2. **Number:** how much, with a unit ("100 kg, at any height").
3. **Test:** how you will check it ("load with weights for 10 minutes; measure height before and after").

If you cannot say how you would test a requirement, it is a wish, not a requirement.
:::

Mark each one **essential** (the design fails without it) or **desirable** (better if present). Essential ones are pass or fail, like the constraints of [Choosing a material](#eng.selection). Desirable ones are where ideas compete. Cover every angle: function, users, size, loads, safety, cost, materials, environment, maintenance, standards and time.

:::eg Turn these six vague requirements into measurable ones: the desk should be strong, easy to adjust, stable, safe, cheap and long-lasting.
| Vague | Measurable requirement | Test |
|---|---|---|
| strong | carries 100 kg on the top at any height with no permanent bend [B1] | load with weights for 10 min; compare heights before and after |
| easy to adjust | lowest to highest in under 45 s with a hand force of 40 N or less [B1] | stopwatch and spring balance |
| stable | a 100 N sideways push at the front edge moves it no more than 5 mm [B1] | spring balance and ruler at the highest setting |
| safe | no exposed screws or shearing edges; corners rounded to 3 mm radius or more [B1] | inspect with a radius gauge |
| cheap | bought-in parts and materials cost £120 or less per desk [B1] | costed parts list |
| long-lasting | 5000 raise-and-lower cycles with 50 kg on top without failure [B1] | cycle test on one prototype |

**Check.** Every row has a number you could fail. The numbers are choices that need a reason: 100 kg is a student sitting on the edge plus equipment, with some margin.
:::

:::warn "Should be strong" is not a requirement
Words such as strong, light, easy, safe and nice cannot be tested. Replace each with a number and a way to measure it.
:::

A specification is allowed to change, but only for a reason you write down. That is iteration, not cheating.

### Checking a requirement with physics

Some requirements can be checked long before anything is built. A desk must not tip over when someone leans on its edge.

:::eg The desk has a mass of 40 kg, with its centre of mass over the middle of the feet. Each foot reaches 300 mm forwards and backwards from that middle, and the top's front edge is 50 mm beyond the front of the feet. A student presses down with 600 N on the front edge. Does it tip? Would shorter feet, reaching 225 mm, be acceptable?
**Model.** Tipping would rotate the desk about the front end of the feet. The push acts outside that line and turns it over; the weight acts inside it and holds it down.

**Long feet.** Restoring moment \(= 40 \times 9.81 \times 0.300 = 118\,\mathrm{N\,m}\). [M1] Overturning moment \(= 600 \times 0.050 = 30\,\mathrm{N\,m}\). [M1] Restoring is larger, so it does not tip. [A1]

**Short feet.** The edge now overhangs by 125 mm. Restoring \(= 40 \times 9.81 \times 0.225 = 88.3\,\mathrm{N\,m}\); overturning \(= 600 \times 0.125 = 75\,\mathrm{N\,m}\). [A1]

**Decision.** The short feet stay upright, but only by a factor of 1.18. A heavier push or a knock would tip it. Use the 300 mm reach, which has a factor of 3.9. [B1]

**Check.** With long feet the edge would need \(118 / 0.050 = 2350\,\mathrm{N}\) to tip it, about the weight of three adults.
:::

## Is it worth doing? The feasibility study

Before anyone spends real money on an idea, someone should ask whether it can be done and whether it should be.

:::def Feasibility study
A short, early investigation of whether a proposed product can be made and sold successfully, ending with a decision to go ahead, change the plan or stop.
:::

It works through a list of questions.

| Area | Question to ask |
|---|---|
| Performance | Can it meet the key requirements? |
| Technical difficulty | Have we the skills and machines to make it? |
| Materials and components | Can we get enough of them, in stock and on time? |
| Cost and profit | Will the money coming in exceed the money going out? |
| Timescale | Can it be ready by the date needed? |
| Supply and demand | How many will people buy, and can we supply that many? |
| Similar products | What competes with it, and why choose ours? |
| Promotion | How will buyers hear about it? |
| Packaging and appeal | Will it survive delivery and look worth buying? |

:::eg The workshop's enterprise group wants to make and sell the desk lamp it has designed. It would sell at £24. Parts and materials cost £9.50 a lamp, and packaging £1.50. A jig, safety testing and printing cost £1040 in total. A survey suggests about 150 sales. Is it feasible?
Each lamp leaves \(24 - 9.50 - 1.50 = £13\) towards the fixed costs. [M1]

To cover £1040 the group must sell \(1040 / 13 = 80\) lamps: the **break-even** number. [A1]

At 150 sales the profit is \(150 \times 13 - 1040 = £910\). [A1]

**Judgement.** The money works if at least 80 lamps sell, and the survey suggests well above that. Before going ahead, check the other rows: whether the parts can be bought in time, whether the workshop can solder 150 lamps before the deadline, and how they will be tested for electrical safety. [B1]

**Check.** A survey shows what people say, not what they will pay. At 60 sales the group loses \(1040 - 60 \times 13 = £260\), so order parts in two batches.
:::

Profit is income minus all the costs. [Quality, cost and production](#eng.quality) shows how to draw the break-even graph.

## Designing for human bodies

A desk, a handle or a doorway has to fit people, and people differ. Two words are often mixed up.

:::def Anthropometrics
The measurement of the sizes and reach of human bodies, collected from many people and presented as data.
:::

:::def Ergonomics
The study of how people interact with products and surroundings, and the design of those to suit people's bodies, senses, strength and behaviour, for comfort, safety and efficiency.
:::

Anthropometrics is the **data**. Ergonomics is what you **do with it**, together with forces, grip, posture, lighting, sound and how easy the controls are to understand.

### Percentiles

:::def Percentile
The value below which a stated percentage of a population falls. 5% of people are smaller than the 5th percentile, and 95% are smaller than the 95th.
:::

Most body measurements in one group are close to a normal distribution, with mean \(\mu\) and standard deviation \(\sigma\). So a percentile is a number of standard deviations from the mean.

:::formula Percentiles of a normally distributed measurement
\[\text{value} = \mu + z\sigma\]
\(\mu\) is the mean, \(\sigma\) the standard deviation. \(z = -1.645\) for the 5th percentile, 0 for the 50th and \(+1.645\) for the 95th. For the 1st and 99th use \(z = \mp 2.326\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="A bell-shaped normal curve. A shaded tail below the mean minus 1.645 standard deviations holds 5 per cent of people, and a shaded tail above the mean plus 1.645 standard deviations holds 5 per cent. These two points are the 5th and 95th percentiles; the mean is the 50th percentile. The middle holds 90 per cent."><path class="fa2 s-acc sw1" d="M30 160L30 159.7L34.6 159.6L39.3 159.4L43.9 159.1L48.6 158.7L53.2 158.2L57.8 157.5L62.5 156.5L67.1 155.2L71.7 153.6L76.4 151.6L81 149.1L85.6 145.9L90.3 142.2L94.9 137.7L99.6 132.4L104.2 126.4L104.2 160Z"/><path class="fa2 s-acc sw1" d="M235.8 160L235.8 126.4L240.4 132.4L245.1 137.7L249.7 142.2L254.4 145.9L259 149.1L263.6 151.6L268.3 153.6L272.9 155.2L277.5 156.5L282.2 157.5L286.8 158.2L291.4 158.7L296.1 159.1L300.7 159.4L305.4 159.6L310 159.7L310 160Z"/><path class="c1 sw2" d="M30 159.7L34 159.6L38 159.4L42 159.2L46 158.9L50 158.6L54 158.1L58 157.4L62 156.6L66 155.6L70 154.3L74 152.7L78 150.8L82 148.4L86 145.7L90 142.4L94 138.6L98 134.3L102 129.4L106 123.9L110 117.8L114 111.2L118 104.2L122 96.7L126 89L130 81.2L134 73.3L138 65.6L142 58.2L146 51.4L150 45.3L154 40L158 35.7L162 32.6L166 30.6L170 30L174 30.6L178 32.6L182 35.7L186 40L190 45.3L194 51.4L198 58.2L202 65.6L206 73.3L210 81.2L214 89L218 96.7L222 104.2L226 111.2L230 117.8L234 123.9L238 129.4L242 134.3L246 138.6L250 142.4L254 145.7L258 148.4L262 150.8L266 152.7L270 154.3L274 155.6L278 156.6L282 157.4L286 158.1L290 158.6L294 158.9L298 159.2L302 159.4L306 159.6L310 159.7"/><path class="ax" d="M22 160L318 160"/><path class="ln-m thin dash" d="M104.2 163L104.2 126.4"/><path class="ln-m thin dash" d="M235.8 163L235.8 126.4"/><path class="ln-m thin dash" d="M170 160L170 30"/><text class="tl" x="68" y="139" text-anchor="middle">5%</text><text class="tl" x="272" y="139" text-anchor="middle">5%</text><text class="tl" x="202" y="112" text-anchor="middle">90%</text><text class="tl" x="104.2" y="179" text-anchor="middle">μ − 1.645σ</text><text class="ts" x="104.2" y="195" text-anchor="middle">5th</text><text class="tl" x="170" y="179" text-anchor="middle">μ</text><text class="ts" x="170" y="195" text-anchor="middle">50th</text><text class="tl" x="235.8" y="179" text-anchor="middle">μ + 1.645σ</text><text class="ts" x="235.8" y="195" text-anchor="middle">95th</text><text class="ts" x="170" y="210" text-anchor="middle">percentile of the measurement</text></svg><figcaption>A measurement such as elbow height follows a normal distribution. The 5th and 95th percentiles cut off 5% of people at each end.</figcaption></figure>
:::

### Which end of the range?

The big mistake is to design for the average person. A doorway of average height would hit half the people who walk through it. Ask which people would **fail** if the size were wrong.

:::key Which percentile to design for
- **Reach** (a button, a shelf): design for the **small** user, the 5th percentile. If they can reach it, everyone larger can.
- **Clearance** (a doorway, knee room, seat width): design for the **large** user, the 95th percentile. If they fit, everyone smaller fits.
- **Adjustable**: cover the range from the 5th percentile of the smaller group to the 95th of the larger.
- **Safety** (guards, gaps): choose the end that keeps the most people safe, often the 1st or 99th.
:::

For the desk, the number that matters is **elbow height**. For light work at a standing bench, the Canadian Centre for Occupational Health and Safety puts the work surface about 5 to 10 cm below elbow height. The data below is an **example set for this chapter**, not a survey of real students.

| Standing elbow height, barefoot, ages 16 to 18 (example) | mean \(\mu\) | standard deviation \(\sigma\) |
|---|---|---|
| female | 1000 mm | 45 mm |
| male | 1090 mm | 50 mm |

:::eg Use the example data to set the height range of the desk surface. Allow 25 mm for shoes, and put the surface 50 to 100 mm below elbow height (use 75 mm).
**The lowest setting** serves the smaller user: the female 5th percentile.
\[1000 - 1.645 \times 45 = 926\,\mathrm{mm}\] [M1]
Add shoes and subtract the drop: \(926 + 25 - 75 = 876\,\mathrm{mm}\). [A1]

**The highest setting** serves the larger user: the male 95th percentile.
\[1090 + 1.645 \times 50 = 1172\,\mathrm{mm}\] [M1]
so the surface is \(1172 + 25 - 75 = 1122\,\mathrm{mm}\). [A1]

**Decision.** The surface must move between about 875 mm and 1125 mm. Specify **870 mm to 1130 mm**, a travel of 260 mm. [B1]

**Check.** The range is about 25 cm, a believable amount for one telescopic stage.
:::

The range above was built from the 5th and 95th percentiles, so it leaves out a few of the smallest and tallest students. How many? Take a student whose ideal surface is their elbow height minus 50 mm (the answer above with shoes and drop combined: \(+25 - 75\)). A female student's ideal is below 870 mm if her elbow height is below 920 mm: \(z = (920 - 1000)/45 = -1.78\), which is 3.8% of female students. That is a number to discuss with the school, not to hide.

### Percentiles are per measurement

A person at the 5th percentile in height is not at the 5th percentile for everything. Arm length, hip width and hand size vary partly independently. So check each measurement that matters, and do not add up percentiles as if they were one person.

:::eg A new doorway must let 99% of male students walk through without ducking. Stature (standing height) of male students is taken as normal with mean 1760 mm and standard deviation 70 mm (example data). Shoes add 25 mm. Find the doorway height. What fraction would duck under a 1900 mm doorway?
**Clearance means the large user**, so take the 99th percentile: \(z = 2.326\). [B1]
\[1760 + 2.326 \times 70 + 25 = 1948\,\mathrm{mm}\] [M1]
Specify **1950 mm**. [A1]

**At 1900 mm,** a student ducks if stature exceeds \(1900 - 25 = 1875\,\mathrm{mm}\): \(z = (1875 - 1760)/70 = 1.64\). [M1] \(P(Z > 1.64) = 0.050\), so 5.0% would duck. [A1]

**Check.** 1875 mm is almost exactly the male 95th percentile, so about 5% above it is what we expect. Female students are shorter on average, so they are covered by the same height.
:::

### Designing for inclusion

:::def Inclusive design
Designing mainstream products so that as many people as reasonably possible can use them, including people with disabilities, older people and left-handed people, without the need for special adaptation.
:::

The idea comes from a British Standard on managing inclusive design (BS 7000-6). It is wider than adding a ramp at the end: the product that suits a wheelchair user often suits others too.

:::eg The wheelchair user in the workshop needs a surface of 720 mm (measured with them, not guessed). How does this change the desk, and why is it better than a separate low table?
The travel becomes \(1130 - 720 = 410\,\mathrm{mm}\), instead of 260 mm. [B1]

A single telescopic stage that must overlap for strength cannot easily travel 410 mm, so the legs need **two stages** or a different mechanism. [B1]

One desk serves everyone, so the wheelchair user works next to classmates rather than apart. [B1] The space under the top must be clear of a cross-bar, for knees and footplates. [B1]

**Check.** The requirement came from the real user. A table of averages could not have told you 720 mm.
:::

### A written question about ergonomics

Exam questions often ask you to discuss the ergonomic features of a product. Build each point as **point → explanation → evidence or example**. One well-made point beats three bare words.

:::eg Discuss the ergonomic features of a cordless drill. [6 marks]
**Grip.** The handle is coated in a soft rubber with a textured surface [B1]; this raises friction, so the user can hold the drill with less squeezing force and tires more slowly. [B1]

**Balance.** The heavy battery sits at the foot of the handle, so the centre of mass is close to the grip [B1]. The drill's weight then has a small turning moment about the wrist: for a 1.6 kg drill, moving the centre of mass from 80 mm to 20 mm from the wrist line cuts it from 1.26 N m to 0.31 N m, so the user can aim for longer. [B1]

**Controls.** A wide trigger suits one finger, and the reverse button can be pushed by thumb or finger from either side [B1], so left-handed users are not excluded. [B1]

**Check.** Each point names a feature, says what it does for a person and, where possible, gives a number.
:::

:::exam Levels answers
For 8 marks or more, examiners usually judge the whole answer by level.
- **Basic:** lists features with little explanation ("it has a rubber grip and a light").
- **Clear:** several features, each linked to the user ("the rubber grip reduces squeezing force").
- **Thorough:** a range of features, linked to different users and conditions, with a judgement ("good for short jobs, but overhead work would still tire the arm because of the battery's weight").

To move up a level, add **because** to each point, and finish with a balanced judgement.
:::

### Looks and lifestyle

People choose with their eyes as well as their bodies.

:::def Aesthetics
How a product looks and feels to the senses: its form, colour, texture, proportion and finish.
:::

Take an electric kettle. **Form** is its overall shape: tall and slim, or round and squat. **Colour** can match a kitchen, or warn (a red switch). **Texture** is how a surface feels: a ribbed handle grips better than a glossy one. **Proportion** is how the sizes of the parts relate: a huge lid on a tiny body looks wrong. **Finish** is the surface treatment, such as brushed steel or gloss paint; it also protects and decides how easy the kettle is to wipe clean. Looks must never fight function: a smooth, shiny handle may look good and slip from a wet hand.

A product also has an **impact on the user's lifestyle**: the way it changes daily habits. A cordless kettle can be filled and carried without a trailing cable. A height-adjustable desk lets a student change posture during a long session. A smartphone puts maps, banking and work in one pocket, and can also keep people checking it at night. Ask who benefits and what habits change, good and bad.

### Controls and screens

The controls of a machine, and the screen of an app, are its **user interface**: everything the user touches or reads to use it. The same rules serve both.

- **Grouping:** put controls that do related jobs together, with a gap between groups.
- **Order of use:** arrange them in the order they are used, left to right or top to bottom.
- **Size and spacing:** make common and urgent controls large, and leave space so that a finger cannot press two.
- **Feedback:** show at once that something happened (a light, a click, a reading on screen).
- **Consistent symbols and words:** the same symbol always means the same thing, in the usual way (▶ to start, ■ to stop).
- **Not by colour alone:** add a word or a shape, because many people cannot tell some colours apart.

:::eg Improve the control panel of a microwave oven that has two unlabelled lamps and nine identical small buttons with codes such as "ST" and "DF".
:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Two control panels for a microwave oven. Before: two unlabelled lamps and nine identical small round buttons in a square, labelled P plus, P minus, T plus, T minus, M1, M2, DF, ST and SP. After: a display reading 800 W and 2 minutes, a row 1 power with minus and plus buttons, a row 2 time with minus and plus buttons, a large button 3 Start with a triangle, and a Stop button with a square."><text class="tl" x="85" y="18" text-anchor="middle">before</text><text class="tl" x="255" y="18" text-anchor="middle">after</text><rect class="f1 s-ink sw1" x="8" y="26" width="154" height="216"/><rect class="f1 s-ink sw1" x="178" y="26" width="154" height="216"/><circle class="fm s-ink sw1" cx="64" cy="48" r="5"/><circle class="fm s-ink sw1" cx="106" cy="48" r="5"/><text class="ts" x="85" y="72" text-anchor="middle">two lamps</text><circle class="f2 s-ink sw1" cx="40" cy="96" r="10"/><text class="tl" x="40" y="121" text-anchor="middle">P+</text><circle class="f2 s-ink sw1" cx="85" cy="96" r="10"/><text class="tl" x="85" y="121" text-anchor="middle">P−</text><circle class="f2 s-ink sw1" cx="130" cy="96" r="10"/><text class="tl" x="130" y="121" text-anchor="middle">T+</text><circle class="f2 s-ink sw1" cx="40" cy="144" r="10"/><text class="tl" x="40" y="169" text-anchor="middle">T−</text><circle class="f2 s-ink sw1" cx="85" cy="144" r="10"/><text class="tl" x="85" y="169" text-anchor="middle">M1</text><circle class="f2 s-ink sw1" cx="130" cy="144" r="10"/><text class="tl" x="130" y="169" text-anchor="middle">M2</text><circle class="f2 s-ink sw1" cx="40" cy="192" r="10"/><text class="tl" x="40" y="217" text-anchor="middle">DF</text><circle class="f2 s-ink sw1" cx="85" cy="192" r="10"/><text class="tl" x="85" y="217" text-anchor="middle">ST</text><circle class="f2 s-ink sw1" cx="130" cy="192" r="10"/><text class="tl" x="130" y="217" text-anchor="middle">SP</text><rect class="fp s-ink sw1" x="192" y="36" width="126" height="34"/><text class="tl tb" x="255" y="58" text-anchor="middle">800 W · 2:00</text><rect class="f2 s-ink sw1" x="188" y="94" width="32" height="26"/><text class="tl" x="204" y="111.5" text-anchor="middle">−</text><rect class="f2 s-ink sw1" x="290" y="94" width="32" height="26"/><text class="tl" x="306" y="111.5" text-anchor="middle">+</text><text class="tl" x="255" y="111.5" text-anchor="middle">1 power</text><rect class="f2 s-ink sw1" x="188" y="132" width="32" height="26"/><text class="tl" x="204" y="149.5" text-anchor="middle">−</text><rect class="f2 s-ink sw1" x="290" y="132" width="32" height="26"/><text class="tl" x="306" y="149.5" text-anchor="middle">+</text><text class="tl" x="255" y="149.5" text-anchor="middle">2 time</text><rect class="fm2 s-acc sw2" x="192" y="170" width="126" height="34"/><text class="tl" x="255" y="191.5" text-anchor="middle">3 Start ▶</text><rect class="f2 s-ink sw1" x="192" y="212" width="126" height="22"/><text class="tl" x="255" y="227.5" text-anchor="middle">Stop ■</text></svg><figcaption>The same microwave oven controls, before and after. After: a display shows what is set, related buttons are grouped and numbered in order of use, and Start and Stop carry both a word and a shape.</figcaption></figure>
:::

**Faults.** The codes must be learned, the buttons are all alike, and lamps alone do not say what is set. [B1]

**Grouping and order.** Put power first, then time, then Start, top to bottom, with a gap between the groups. [B1]

**Size and feedback.** Make Start large and Stop separate from it, and add a display that shows the power and time, with a beep at the end. [B1] [B1]

**Symbols and colour.** Label Start and Stop with words and shapes, not red and green lamps alone. [B1]

**Check.** Ask a first-time user to heat a cup of water without help, and time them. An interface is only proved by watching it used.
:::

## Create: generating and developing ideas

Now produce many ideas, without judging them yet. Early ideas should be fast and rough.

### A morphological chart

Split the product into **functions**, list ways to do each, and then combine one choice from every row.

| Function | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| raise the top | telescopic tubes | scissor linkage | pivoting arms |
| move it | by hand | crank and screw | electric actuator |
| hold the height | pin through holes | screw thread | clamp |
| support it | two legs | four legs | one central column |

Three choices per row give \(3^4 = 81\) combinations. Most are silly, but some are surprising, and you would not have found them by sketching only your first idea.

### Sketches, annotation and concepts

Sketches are quick thinking on paper. **Annotate** them: name parts, materials and joints, say how it works, and write doubts. A sketch with notes can be judged by someone else; a sketch without them cannot.

From the chart, the team keeps three concepts:

- **A, pin and holes:** telescopic legs raised by hand and locked with a spring pin.
- **B, crank and screw:** one crank turns a screw inside each leg.
- **C, electric actuator:** a motor drives the legs at the press of a button.

:::html
<figure class="fig small"><svg viewBox="0 0 340 330" role="img" aria-label="Annotated sketch of one telescopic desk leg. The desk top sits on an inner tube that slides inside a fixed outer tube. A vertical screw stands in the outer tube and passes through a nut fixed to the bottom of the inner tube. A crank turns a horizontal shaft, and bevel gears turn the screw. Notes: screw lead 4 millimetres, crank radius 120 millimetres."><rect class="fm2 s-ink sw1" x="96" y="16" width="208" height="14"/><text class="tl" x="62" y="27" text-anchor="middle">desk top</text><rect class="f2 s-ink sw1" x="166" y="30" width="8" height="160"/><rect class="f2 s-ink sw1" x="224" y="30" width="8" height="160"/><rect class="fm s-ink sw1" x="154" y="114" width="10" height="172"/><rect class="fm s-ink sw1" x="236" y="114" width="10" height="172"/><path class="ln sw3" d="M199 98L199 266"/><path class="ln thin" d="M193 106l12 -6M193 115l12 -6M193 124l12 -6M193 133l12 -6M193 142l12 -6M193 151l12 -6M193 160l12 -6M193 169l12 -6M193 178l12 -6M193 187l12 -6M193 196l12 -6M193 205l12 -6M193 214l12 -6M193 223l12 -6M193 232l12 -6M193 241l12 -6M193 250l12 -6M193 259l12 -6"/><rect class="f3 s-ink sw1" x="174" y="176" width="18" height="14"/><rect class="f3 s-ink sw1" x="206" y="176" width="18" height="14"/><path class="f3 s-ink sw1" d="M199 256L188 270L210 270Z"/><path class="f3 s-ink sw1" d="M214 264L214 288L204 276Z"/><path class="ln sw3" d="M214 276L278 276"/><path class="ln sw3" d="M278 276L278 244"/><path class="ln sw3" d="M278 244L304 244"/><rect class="fm2 s-ink sw1" x="130" y="288" width="140" height="10"/><text class="tl" x="8" y="72">inner tube slides</text><path class="ln-m thin" d="M132 68L162 60" marker-end="url(#ahs)"/><text class="tl" x="8" y="126">outer tube fixed</text><path class="ln-m thin" d="M125 122L150 140" marker-end="url(#ahs)"/><text class="tl" x="8" y="172">screw turns</text><path class="ln-m thin" d="M90 168L188 156" marker-end="url(#ahs)"/><text class="tl" x="8" y="214">nut on inner tube</text><path class="ln-m thin" d="M132 210L178 194" marker-end="url(#ahs)"/><text class="tl" x="8" y="264">bevel gears</text><path class="ln-m thin" d="M90 260L186 270" marker-end="url(#ahs)"/><text class="tl" x="332" y="214" text-anchor="end">crank</text><path class="ln-m thin" d="M292 210L286 240" marker-end="url(#ahs)"/><text class="tl" x="8" y="318">lead 4 mm</text><text class="tl" x="96" y="318">crank radius 120 mm</text></svg><figcaption>Concept B on a sketch sheet: a hand crank turns a screw inside each leg, and the nut carries the inner tube up or down. The notes record first guesses, to be tested.</figcaption></figure>
:::

### Models, CAD and CAE

:::def Prototype
An early model or sample built to test an idea before the final product is made.
:::

A **looks-like** model shows size, shape and appearance (card, foam, a printed shell). A **works-like** model shows how it functions, even if ugly (one leg with a real screw). Testing them separately is cheap and tells you which part failed. A **breadboard** does the same job for electronics.

**CAD** (computer-aided design) builds the parts in 3D and produces the drawings, as in [Engineering drawings and tolerances](#eng.drawings). **CAE** (computer-aided engineering) goes further and simulates behaviour: finite element analysis (FEA) predicts stresses and deflections, motion simulation checks that linkages do not clash, and flow simulation checks air or water. A simulation is only as good as its loads and assumptions, so a physical test still follows.

### A first calculation on concept B

A sketch becomes a design when numbers test it. The screw works like the lifting screws in [Machines and mechanisms](#eng.mechanics): one turn raises the nut by the **lead**.

:::eg The top (25 kg) with a 100 kg load is raised by concept B. The crank turns both screws through 1:1 bevel gears (toothed wheels that pass the turning through a right angle), the crank radius is 120 mm and the efficiency of the whole drive is 0.30. The specification says 260 mm of travel in under 45 s with a hand force of 40 N or less, at one crank turn per second. Choose a lead from 4 mm, 6 mm or 8 mm.
**Model.** In one crank turn the load rises by the lead \(l\). The hand does work \(F \times 2\pi R\), and only 30% of it lifts the load.
\[0.30 \times F \times 2\pi R = mgl \quad\Rightarrow\quad F = \frac{mgl}{0.30 \times 2\pi R}\] [M1]

For \(l = 4\,\mathrm{mm}\): \(F = \dfrac{125 \times 9.81 \times 0.004}{0.30 \times 2\pi \times 0.120} = 21.7\,\mathrm{N}\) [A1]

For 6 mm: 32.5 N. For 8 mm: 43.4 N. [A1]

**Time.** Turns needed are \(260/l\): 65, 43 and 33 turns, so 65 s, 43 s and 33 s. [B1]

**Decision.** 4 mm is too slow and 8 mm needs too much force. **Choose a 6 mm lead** (32.5 N, 43 s), and change the note on the sketch. [B1]

**Check.** Energy is the same every time: \(mgh/0.30 = 1063\,\mathrm{J}\). A faster lift means more force on the handle, which is why the two limits pull against each other. A screw drive with an efficiency well below 50% also holds its load without a brake.
:::

This small loop, sketch then calculate then change the sketch, is iteration again.

## Evaluate and choose

With concepts on the table, choose using the specification. First, **screen**: throw out anything that fails an essential requirement. Then compare the survivors on the desirable ones.

### The weighted decision matrix

You met the [weighted decision matrix](#eng.selection) for materials. Concepts work the same way.

:::formula Weighted total
\[T_i = \sum_{\text{criteria } k} w_k\,s_{ik}\]
\(w_k\) is the weight of criterion \(k\), \(s_{ik}\) the score of option \(i\) on it. Weights here run from 0 to 10 and scores from 1 (poor) to 5 (excellent).
:::

Weights that add to 1 give the same ranking: dividing every weight by their sum divides every total by the same number.

:::eg The team scores the three desk concepts. Find the totals and say which wins.
| Criterion | weight | A pin and holes | B crank and screw | C electric |
|---|---|---|---|---|
| Low cost | 8 | 5 | 3 | 1 |
| Easy to adjust | 6 | 1 | 4 | 5 |
| Stability | 7 | 4 | 4 | 3 |
| Easy to maintain | 4 | 5 | 4 | 2 |

A: \(8 \times 5 + 6 \times 1 + 7 \times 4 + 4 \times 5 = 94\) [M1] [A1]

B: \(8 \times 3 + 6 \times 4 + 7 \times 4 + 4 \times 4 = 92\). C: \(8 \times 1 + 6 \times 5 + 7 \times 3 + 4 \times 2 = 67\). [A1]

**Reading.** A wins, but only by 2 points in 125. C is clearly last. [B1]

**Check.** The largest possible total is \(5 \times (8 + 6 + 7 + 4) = 125\), so every total is possible.
:::

### Sensitivity: how sure is the winner?

The weights are opinions. A good designer asks how much a weight would need to change to give a different winner.

:::def Sensitivity analysis
Changing the weights or scores by sensible amounts to see whether the result of a decision changes.
:::

:::formula Weight change that creates a tie
If the weight of one criterion \(k\) changes by \(\Delta\), every total changes by \(\Delta \times s_{ik}\). Winner W and rival R are tied when
\[\Delta = \frac{T_W - T_R}{s_{Rk} - s_{Wk}}\]
The rival catches up only by gaining weight where it scores higher (\(\Delta > 0\)) or losing weight where it scores lower (\(\Delta < 0\)). If both options score the same on \(k\), that weight cannot change their order.
:::

:::proof Why the tie formula works
Changing \(w_k\) by \(\Delta\) changes only the term \(w_k s_{ik}\) in each total.
So the new totals are \(T_W + \Delta s_{Wk}\) and \(T_R + \Delta s_{Rk}\).
They are equal when \(T_W + \Delta s_{Wk} = T_R + \Delta s_{Rk}\).
Collect \(\Delta\): \(\Delta (s_{Rk} - s_{Wk}) = T_W - T_R\).
Divide by \(s_{Rk} - s_{Wk}\), which is allowed when the two scores differ.
:::

:::eg For the desk, how much must the weight of "easy to adjust" (6) change before B overtakes A? And the weight of "low cost" (8)?
**Easy to adjust:** \(\Delta = \dfrac{94 - 92}{4 - 1} = 0.67\). [M1] B ties when the weight is 6.67, so with a whole-number weight of **7**, B wins: A = 95, B = 96. [A1]

**Low cost:** \(\Delta = \dfrac{94 - 92}{3 - 5} = -1\). [M1] A tie at weight **7**, and B wins at 6. [A1]

**Decision.** A change of one point, which any two people might disagree about, changes the winner. The matrix does **not** settle it. Test A and B with prototypes and ask the users how much ease of adjustment matters. [B1]

**Check.** C never enters the argument: its weakness on cost and stability is too large.
:::

Try it yourself. The widget starts with these scores. Change one weight at a time and read the sensitivity line, then use the button to reset. You should see that the winner moves between A and B very easily, and that raising a weight helps whichever option scores highest on that criterion.

:::html
<div class="widget" data-w="eng-matrix" data-options="Pin and holes,Crank and screw,Electric actuator" data-criteria="Low cost:8,Easy to adjust:6,Stability:7,Easy to maintain:4" data-scores="5,1,4,5; 3,4,4,4; 1,5,3,2"></div>
:::

:::warn Do not fill in the matrix to confirm a choice
Agree the criteria and weights **before** you score. If you decide first and then tune the numbers until your favourite wins, the table proves nothing. Write down a reason for every score.
:::

### Testing with users

A matrix compares ideas on paper. Prototypes test them in the world. Plan each test from the specification: what you measure, how, how many people and what counts as a pass. Watch users without helping them; the places where they hesitate or make mistakes are design faults, not user faults. At the end, evaluate the finished product **line by line against the specification**, and record what to change next.

:::def Evaluation
Judging a design or product against its specification and the users' needs, with evidence from tests, and deciding what to improve.
:::

## Approaches to design

Designers have named ways of thinking and of organising work. Each suits a different kind of problem.

### User-centred design

:::def User-centred design
An approach that keeps the needs, abilities and behaviour of users at the centre of every stage, involving real users in research and testing.
:::

The desk brief already uses it: the wheelchair user helped set the height, and students test the prototype.

### Systems thinking

:::def Systems thinking
Looking at a product as a set of connected parts with inputs, processes and outputs, sitting inside a larger system, so that changes to one part are followed through to the others.
:::

For concept B: the **input** is hand force and turning; the **process** is the gears and screws; the **output** is the change of height. The user watching the height is feedback, and the loop [Control systems and feedback](#eng.control) makes automatic. Systems thinking also asks what the desk connects to: the floor, power sockets, the soldering iron's cable, the cleaner's mop.

### System design

When a product has electronics and software, its design is split into three smaller jobs. Take a smart room thermostat, the kind you can set from a phone app.

| Sub-task | The question it answers | For the thermostat |
|---|---|---|
| **User-interface design** | What does the user see and do? | shows room and set temperature; a dial or app button changes the set temperature; a symbol shows when heating is on |
| **Data design** | What is stored, and in what form? | current and set temperature (numbers in °C); a weekly timetable (times with temperatures); heating on or off (a yes/no value); a log of readings |
| **Process design** | What happens to the data? | read the sensor, compare with the set temperature, switch the boiler on or off, save the reading, then repeat |

The three fit together: a screen can only show what the data holds, and the process needs both. To stop the boiler switching on and off every few seconds, the process uses two thresholds, called hysteresis, as in [Control systems and feedback](#eng.control).

### Working together online

Design teams are often spread across places. **Online collaboration** lets them work on one shared model held on a server, not on copies sent by email. A cloud CAD program such as Onshape shows the ideas.

:::def Version control
Keeping a record of every saved change to a file or model, with who made it and when, so that any earlier version can be recovered.
:::

- **Version control:** the team can go back to an earlier state, or try an idea on a separate **branch** (a copy of the history) without spoiling the main design.
- **Working at the same time:** several designers can edit the same part or assembly at once, and each sees the others' changes.
- **Comments from stakeholders:** a client or technician can open a shared link, view the model and pin a comment to the exact feature, without being able to change it.

The costs: it needs an internet connection, and someone must control who may see and edit the model.

### Circular economy

As in [Energy systems and sustainability](#eng.energy), a circular economy keeps products and materials in use. For the desk: use bolts instead of glue so that it can be repaired and taken apart, choose few materials, make worn parts (top, feet) replaceable, and plan where the steel goes at the end. Designing for disassembly is cheapest at this stage.

### Critical path analysis

A project is a set of tasks, some of which must wait for others. Which delays would push back the finish?

:::def Critical path
The longest chain of dependent activities in a project. It sets the shortest time the project can take, and any delay on it delays the whole project.
:::

:::def Float
The time by which an activity can be delayed without delaying the finish. Activities on the critical path have zero float.
:::

:::steps
1. List each activity, its duration and what must finish before it can start.
2. **Forward pass:** earliest start = the largest earliest finish of the activities before it; earliest finish = start + duration.
3. **Backward pass:** latest finish = the smallest latest start of the activities after it; latest start = finish − duration.
4. **Float** = latest start − earliest start. Activities with zero float form the critical path.
:::

:::eg The prototype desk has these activities (days). Find the shortest time, the critical path and the float of each activity not on it.

| | Activity | Days | After |
|---|---|---|---|
| A | research users | 3 | — |
| B | write specification | 2 | A |
| C | sketch and model | 4 | B |
| D | order parts | 6 | B |
| E | CAD drawings | 3 | C |
| F | make the frame | 4 | E, D |
| G | make the top | 2 | E |
| H | assemble and test | 3 | F, G |

**Forward pass.** A 0–3, B 3–5, C 5–9, D 5–11, E 9–12. F waits for both D (11) and E (12), so F is 12–16; G is 12–14. H waits for F (16) and G (14): 16–19. [M1] [A1] The shortest time is **19 days**.

**Backward pass** from day 19: H 16–19; F 12–16; G 14–16; E must finish by the smaller of 12 and 14, so 9–12; D 6–12; C 5–9; B 3–5; A 0–3. [M1]

**Critical path:** A → B → C → E → F → H (\(3+2+4+3+4+3 = 19\)). [A1]

**Float:** D has \(6 - 5 = 1\) day; G has \(14 - 12 = 2\) days. [A1]

**Check.** If the parts take 8 days instead of 6, D finishes on day 13, F runs 13–17 and the project takes 20 days. The one day of float is used up and the critical path moves to A → B → D → F → H.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 336 440" role="img" aria-label="Activity network drawn top to bottom. A leads to B. B leads to C and D. C leads to E. E and D lead to F. E leads to G. F and G lead to H. Each box shows the activity, its duration and its earliest and latest start and finish days. The critical path A, B, C, E, F, H takes 19 days; D has 1 day of float and G has 2."><rect class="f1 s-ink sw3" x="104" y="8" width="112" height="52"/><text class="tl tb" x="160" y="24" text-anchor="middle">A: 3 days</text><text class="ts" x="160" y="40" text-anchor="middle">E 0–3</text><text class="ts" x="160" y="54" text-anchor="middle">L 0–3</text><rect class="f1 s-ink sw3" x="104" y="82" width="112" height="52"/><text class="tl tb" x="160" y="98" text-anchor="middle">B: 2 days</text><text class="ts" x="160" y="114" text-anchor="middle">E 3–5</text><text class="ts" x="160" y="128" text-anchor="middle">L 3–5</text><rect class="f1 s-ink sw3" x="20" y="156" width="112" height="52"/><text class="tl tb" x="76" y="172" text-anchor="middle">C: 4 days</text><text class="ts" x="76" y="188" text-anchor="middle">E 5–9</text><text class="ts" x="76" y="202" text-anchor="middle">L 5–9</text><rect class="f1 s-ink sw1" x="194" y="156" width="112" height="52"/><text class="tl tb" x="250" y="172" text-anchor="middle">D: 6 days</text><text class="ts" x="250" y="188" text-anchor="middle">E 5–11</text><text class="ts" x="250" y="202" text-anchor="middle">L 6–12</text><rect class="f1 s-ink sw3" x="20" y="230" width="112" height="52"/><text class="tl tb" x="76" y="246" text-anchor="middle">E: 3 days</text><text class="ts" x="76" y="262" text-anchor="middle">E 9–12</text><text class="ts" x="76" y="276" text-anchor="middle">L 9–12</text><rect class="f1 s-ink sw1" x="20" y="318" width="112" height="52"/><text class="tl tb" x="76" y="334" text-anchor="middle">G: 2 days</text><text class="ts" x="76" y="350" text-anchor="middle">E 12–14</text><text class="ts" x="76" y="364" text-anchor="middle">L 14–16</text><rect class="f1 s-ink sw3" x="194" y="318" width="112" height="52"/><text class="tl tb" x="250" y="334" text-anchor="middle">F: 4 days</text><text class="ts" x="250" y="350" text-anchor="middle">E 12–16</text><text class="ts" x="250" y="364" text-anchor="middle">L 12–16</text><rect class="f1 s-ink sw3" x="104" y="394" width="112" height="44"/><text class="tl tb" x="160" y="410" text-anchor="middle">H: 3 days</text><text class="ts" x="160" y="429" text-anchor="middle">E = L = 16–19</text><path class="ln sw3" d="M160 62L160 77" marker-end="url(#ahs)"/><path class="ln sw3" d="M130 136L76 151" marker-end="url(#ahs)"/><path class="ln-m" d="M190 136L250 151" marker-end="url(#ahs)"/><path class="ln sw3" d="M76 210L76 225" marker-end="url(#ahs)"/><path class="ln-m" d="M250 210L250 313" marker-end="url(#ahs)"/><path class="ln-m" d="M76 284L76 313" marker-end="url(#ahs)"/><path class="ln sw3" d="M112 284L220 313" marker-end="url(#ahs)"/><path class="ln sw3" d="M220 372L194 389" marker-end="url(#ahs)"/><path class="ln-m" d="M106 372L126 389" marker-end="url(#ahs)"/></svg><figcaption>The completed network. E is the earliest window and L the latest, as start to finish in days. Thick boxes and lines form the critical path, A, B, C, E, F, H.</figcaption></figure>
:::

### Scrum

Some work, especially software, cannot be planned in detail far ahead. **Scrum** is a way of working in short, fixed periods.

:::def Scrum
A framework in which a small team delivers work in short cycles called sprints, of one month or less, reviewing the product and the way of working after each one.
:::

A **Product Owner** keeps a ranked list of what is wanted (the **product backlog**). The **Developers** choose what they can finish in the next sprint. A **Scrum Master** helps the team work well. Each day there is a short meeting; at the end of the sprint the team shows the result (**review**) and asks how to work better (**retrospective**). It is iteration applied to managing people.

### Six sigma

**Six sigma** is a method for making a process produce very few faults, using data. Its usual cycle is DMAIC: define, measure, analyse, improve, control. A process at "six sigma" level is quoted as giving **3.4 defects per million opportunities**, allowing for the process mean drifting over time by 1.5 standard deviations. At a "four sigma" level the same convention gives about 6200 per million. The level is the number of standard deviations of the process that fit between its target mean and the nearest tolerance limit (the edge of what is accepted). So more sigmas means fewer parts outside the limit. You will study process variation in [Quality, cost and production](#eng.quality).

:::eg A factory drills 2 million holes a year. How many faulty holes would you expect at four sigma and at six sigma level?
Four sigma: \(2 \times 6210 = 12\,400\) faulty holes. [M1] [A1]

Six sigma: \(2 \times 3.4 = 6.8\), about 7 faulty holes. [A1]

**Check.** The effort to reach six sigma costs money, so it is worth it where one fault is expensive or dangerous, such as brake parts.
:::

## Designers and movements that changed products

A **movement** is a group of designers who share ideas about what good design is. Knowing a few cases gives you evidence for a long answer: each has an idea, a product and an effect.

### The Arts and Crafts movement

This British movement of the late 19th century, much influenced by the designer William Morris, took its name from the Arts and Crafts Exhibition Society, founded in London in 1887.

- **Idea:** objects should be honestly made, with good materials and skilled handwork, not cheap, over-decorated factory copies.
- **Product:** wallpapers and furniture sold by Morris's firm, Morris & Co.
- **Effect:** it aimed to give workers a more varied job, making a thing from start to finish, and it influenced later European modern design. Careful handwork cost more, so many of its goods were beyond ordinary buyers.

### The Bauhaus

The Bauhaus was a German school of art, craft and design, founded by the architect Walter Gropius in Weimar in 1919. It moved to Dessau in 1925 and was closed in 1933 under pressure from the Nazis.

- **Idea:** join art with industry, so that well-designed goods can be made by machine.
- **Product:** Marcel Breuer's chairs made from bent steel tube, from the mid-1920s.
- **Effect:** plain forms and industrial materials suited mass production, and shaped much later furniture and architecture.

### Ford and the moving assembly line

In 1913 Henry Ford's company started a moving assembly line at its Highland Park factory near Detroit, to build the Model T car.

- **Idea:** bring the work to the worker, who does one small task over and over.
- **Product:** the Model T, whose assembly time fell from about 12 hours to about 1 hour 30 minutes.
- **Effect:** the price fell from $825 in 1908 to $260 by 1925, so many more people could own a car. The work was repetitive, many workers left, and in 1914 Ford offered $5 a day to keep them. More cars also meant more fuel burnt and more pollution.

### Dieter Rams

Rams was head of design at the German maker Braun from 1961. He later set out **ten principles of good design**: for example, good design is long-lasting, environmentally friendly and "as little design as possible".

- **Idea:** remove everything that does not help the user.
- **Product:** the Braun SK 4 record player and radio (1956, with Hans Gugelot), with its plain case and clear lid; and the 606 shelving system for Vitsoe (1960).
- **Effect:** clear, quiet products that are easy to understand; a case for keeping things a long time rather than replacing them for fashion.

### James Dyson

The engineer and designer of the story above.

- **Idea:** use a spinning flow of air (a **cyclone**) to fling dust out of the air, and test prototype after prototype.
- **Product:** the DC01 bagless vacuum cleaner, on sale in 1993.
- **Effect:** users no longer had to buy and throw away dust bags. It also showed that engineering can be a selling point, with the cyclone on view.

:::exam Using a case in a long answer
Do not tell the whole history. Use one case to support a point, in four moves: **name** it, give the **idea**, show a **product**, then state the **effect** and link it to the question. "Ford's moving line cut the cost of a car by splitting the work into small tasks, but made the work dull: a gain for buyers and a cost for workers." Finish with a judgement.
:::

## Protecting ideas: intellectual property

A new idea can be copied. The law gives some protection to creations of the mind.

:::def Intellectual property
Creations of the mind, such as inventions, designs, brand names and written or artistic works, which the law lets their owner control.
:::

These are the main kinds in the UK.

| Right | Protects | Registration | How long |
|---|---|---|---|
| Patent | how an invention works or is made | apply; examined | up to 20 years; renewed yearly from the 4th anniversary |
| Registered design | appearance: shape, pattern, decoration | apply | up to 25 years, renewed every 5 |
| Design right | shape and configuration of a 3D object | automatic | 10 years from first sale or 15 from creation, whichever ends first |
| Trade mark | names, logos and other signs of a brand | apply | 10 years, renewable again and again |
| Copyright | written, artistic, musical works, software | automatic | usually the creator's life plus 70 years |

Design right is counted to the **end of the year** concerned. There is also a short unregistered right for the look of a design, which lasts 3 years from when it is made public.

:::warn Tell nobody before you apply for a patent
A patent needs an invention to be new: not already made public anywhere. If you show it at a fair, post a video or publish it before filing, you can lose the chance. If you must talk about it, use a non-disclosure agreement: a signed promise to keep what you are shown secret.
:::

:::eg A student designs a new self-locking leg clutch for the desk, gives the desk a distinctive curved foot, names it "LiftLab" and writes an assembly manual. Which protection fits each?
Clutch: a **patent**, because it protects how something works. It must be new and not obvious, and kept secret until filed. [B1]

Curved foot: a **registered design** (or design right), which protects appearance or shape. [B1]

Name "LiftLab": a **trade mark**. [B1]

Manual and drawings: **copyright**, which arises automatically. [B1]

**Check.** Copyright in a drawing stops people copying the drawing. It does not protect the working idea drawn on it: for that you need a patent.
:::

:::eg A designer creates a new shape of stool in 2027 and first sells it in 2029. When does its unregistered design right end?
15 years from the end of the year of creation: the end of \(2027 + 15 = 2042\). [M1]

10 years from the end of the year of first sale: the end of \(2029 + 10 = 2039\). [M1]

The earlier date applies: the right ends at the **end of 2039**. [A1]

**Check.** Selling soon after creating gives a shorter life than 15 years, as expected.
:::

### Consumer rights

Buyers have rights too. Under the **Consumer Rights Act 2015**, goods that a trader sells to a consumer (a private buyer) must be:

- **of satisfactory quality:** what a reasonable person would expect, including safety, finish and durability;
- **fit for purpose:** able to do their job, including a job you told the seller you wanted them for;
- **as described:** matching the description, or the sample shown.

If goods fail these tests, the buyer has rights against the seller, such as a refund, repair or replacement. These apply whatever a warranty says.

Copies and fake marks harm buyers. A copied charger may leave out safety parts and overheat, and a false UKCA or CE mark tells the buyer that it meets the law when nobody has shown that it does. The honest maker also loses sales and reputation, which is why intellectual property and consumer rights support each other.

## Into the market

### The product life cycle

A product is not finished when it is made. Its sales follow a pattern.

:::def Product life cycle (market)
The stages of a product's sales: introduction, growth, maturity and decline.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 204" role="img" aria-label="A graph of sales against time in four stages. Introduction: sales rise slowly. Growth: sales rise steeply. Maturity: sales level off at their highest. Decline: sales fall. A dashed line shows an extension strategy that lifts sales again after maturity."><path class="ax" d="M30 172L332 172" marker-end="url(#ahs)"/><path class="ax" d="M30 172L30 14" marker-end="url(#ahs)"/><path class="gr dash" d="M106 30L106 172"/><path class="gr dash" d="M180 30L180 172"/><path class="gr dash" d="M256 30L256 172"/><text class="ts" x="70" y="26" text-anchor="middle">introduction</text><text class="ts" x="143" y="26" text-anchor="middle">growth</text><text class="ts" x="218" y="26" text-anchor="middle">maturity</text><text class="ts" x="294" y="26" text-anchor="middle">decline</text><path class="c1 sw2" d="M30 170C60 168 88 162 106 150C130 134 150 82 180 70C204 60 234 60 256 68C284 80 308 130 328 150"/><path class="c2 sw2 dash" d="M256 68C272 56 286 46 302 50C314 54 322 66 330 80"/><text class="tl" x="284" y="186" text-anchor="middle">time</text><text class="tl" x="36" y="46">sales</text><text class="ts" x="172" y="198" text-anchor="middle">dashed: an extension strategy</text></svg><figcaption>The market life cycle of a product. Without development of the product or its market, sales fall away in the decline stage.</figcaption></figure>
:::

| Stage | What happens | Typical engineering and business work |
|---|---|---|
| Introduction | few buyers; high cost per unit; often a loss | fix early faults; explain the product |
| Growth | sales rise fast; rivals appear | scale up production; improve quality |
| Maturity | most who want one have one | cut cost; add versions |
| Decline | newer products take over | stop, replace or update; support old users |

An **extension strategy** lifts or lengthens sales: a new version, a new use, a new market or a price change. Designers also think about the whole physical life, from raw materials to disposal, as in [Energy systems and sustainability](#eng.energy).

### Enterprise and routes to innovation

:::def Enterprise
The initiative and willingness to take risks in order to turn an idea into a product, a service or a business.
:::

:::def Innovation
Putting a new idea, or an improved one, into practical use so that it creates value.
:::

Innovation is more than invention: an invention that nobody can make or buy has not yet been innovated. New products come by different routes.

- **Market pull:** users have a need and the company designs to meet it (a lighter pushchair for buses).
- **Technology push:** a new technology appears and the company looks for uses for it (a new sensor).
- **Incremental innovation:** small steady improvements to an existing product.
- **Radical or disruptive innovation:** a new way of doing the job that changes a whole market.

A person who sets up a business and takes the financial risk of bringing an idea to market is an **entrepreneur**, as James Dyson did with his vacuum cleaner.

Research comes in two kinds as well. **Blue-sky research** follows curiosity with no product in mind: the isolation of graphene, in [Materials and their structure](#eng.materials), began that way. Incremental innovation starts from a product and a known problem. Blue-sky work is slow and risky, but it can open whole new markets.

An enterprising team needs money to develop an idea.

- **Its own savings, a bank loan or a grant.** A loan must be repaid with interest; a grant usually need not be.
- **Crowdfunding:** many people each give a small amount, often paying for the product before it is made. It tests demand, and the team usually keeps control.
- **Venture capital:** investors put in a large sum in exchange for a **share** of the company. They expect it to grow fast, and they usually gain a say in decisions.

:::def Venture capital
Money invested in a young business that is expected to grow quickly, in exchange for a share of its ownership.
:::

A team can also form a **commercial partnership** with another firm, for example a maker or a shop chain, sharing the cost, the skills and the risk. It can make the product itself or **license** the patent to another company in return for a fee or a share of sales. Universities often start **spin-out** companies to take research to market.

### Marketing, trends and brands

**Social media** has changed how products are sold. Firms can show a product in short videos, aim adverts at particular groups, pay **influencers** (people with many followers) to use it, launch a crowdfunding campaign and read buyers' comments. Those comments are cheap research, but the loudest voices may not be typical users.

Design also follows what is around it.

- **Trends** (what is popular now) affect colours, shapes and features. A product that chases a trend may soon look dated.
- **Style** is the recognisable look of a design. It should suit the users and where the product is used.
- **Branding** is the name, logo and consistent look that make a firm's products recognisable. A new product must fit the family: Dyson's cleaners show their cyclones.

:::eg A firm sells a desk lamp. Sales were 800, 2600, 5100, 5300, 4200 and 3100 units in six years. Which stage is it in, and what would you suggest?
Sales rose steeply, levelled off near 5300 and are now falling year after year, so it is in **decline**. [B1]

An extension strategy: add USB charging and a warmer light option (incremental innovation), or sell to a new market such as colleges. [B1] [B1]

**Check.** One bad year would not show decline. Two falling years after a level top is better evidence.
:::

:::board
OCR A Level Design and Technology: Design Engineering (H404) marks its extended-response questions with an asterisk (*), so look for it and plan a linked answer before you write.
:::

:::eg Spot the error: a student sizes a wall-mounted emergency stop button so that everyone can reach it. Forward reach of female students is normal with mean 720 mm and standard deviation 35 mm (example data).
The student wrote:

Line 1: The button is for everyone, so use the average reach, 720 mm.

Line 2: A button 720 mm away can be reached by the average student.

Line 3: So place the button 720 mm from the standing position.

**Line 1 is the error:** a reach dimension must suit the **small** user, not the average, so this earns [M0], and the final answer [A0]. With the button at 720 mm, half of these students cannot reach it.

Correct working: use the 5th percentile. [B1]

\(720 - 1.645 \times 35 = 662\,\mathrm{mm}\) [M1]

Place it **no more than 660 mm** away. [A1]

Check: the 5th percentile is less than the mean, as it must be for a reach limit.
:::

:::try Practice
Q: Explain the difference between a linear design process and an iterative one, and give one advantage of the iterative one.
A: A linear process goes through each stage once, in order. An iterative one returns to earlier stages with what testing has shown. Advantage: faults are found early, while they are cheap to fix.
Q: A team wants to know how students really adjust the desks they have now. Which research method fits best, and why not rely on interviews alone?
A: Observation. People often report what they think they do, not what they do; watching shows the real behaviour. Follow up with interviews to learn why.
Q: Two students plan to sell repaired bicycles. Sort these into a SWOT table, then say how one of them should change the plan: they are skilled at repairs; a large shop nearby may start a repair service; they have no storage; the council is building new cycle lanes.
A: Strength: skilled at repairs. Weakness: no storage. Opportunity: new cycle lanes, so more cyclists. Threat: the large shop. For example, with no storage they should repair bicycles to order rather than buy a stock of them.
Q: A process makes 50 000 joints a month at about 6200 faults per million. (a) How many faulty joints is that a month? (b) Name the five steps of DMAIC and say what the first would produce here.
A: (a) \(50\,000 \times 6200/10^6 = 310\). (b) Define, measure, analyse, improve, control. Define gives a clear statement of the problem and target, for example "cut faulty joints from 310 a month to under 30".
Q: Rewrite "the desk lamp must be bright" as a measurable requirement with a test.
A: For example: "At least 500 lux on the desk surface at the centre of the work area, measured with a light meter with the room lights off." (The number is a design choice: state it and the test.)
Q: A sketch and a card model of a kettle are shown to users. What would a works-like model add, and name one thing CAE could test on a kettle handle.
A: A works-like model shows that it functions, for example that the lid and switch work. CAE (FEA) could find the stress in the handle when the kettle is full.
Q: Sitting hip breadth for female students is normal with mean 390 mm and standard deviation 30 mm (example data). How wide should a chair seat be, allowing 25 mm for clothing?
A: Clearance, so the large user: \(390 + 1.645 \times 30 = 439\,\mathrm{mm}\), plus 25 gives about **465 mm**.
Q: Two designs score on cost (weight 4), size (weight 3) and looks (weight 2). P scores 5, 2, 3 and Q scores 3, 5, 4. Find the totals and the change in the weight of cost that makes a tie.
A: P \(= 20 + 6 + 6 = 32\); Q \(= 12 + 15 + 8 = 35\). Q wins. Tie: \(\Delta = (35 - 32)/(5 - 3) = 1.5\), so a cost weight of 5.5.
Q: Activities: P takes 2 days; Q (5 days) and R (3 days) both follow P; S (4 days) follows Q and R. Find the project time, the critical path and the float of R.
A: P 0–2, Q 2–7, R 2–5, S 7–11. Time 11 days, critical path P → Q → S. R's latest finish is 7, so its float is 2 days.
Q: A team is designing a smart plant waterer. Say what each approach would add: user-centred design, systems thinking and scrum.
A: User-centred design: watch and involve real gardeners, so it suits how they water. Systems thinking: trace inputs (soil moisture, power), process (controller, pump) and outputs (water), and how a fault in one part affects the rest. Scrum: build the app and controller in short sprints, showing a working version after each and reordering the backlog.
Q: A new pen has a novel refill mechanism, a distinctive shape, a brand name and a printed leaflet. State how each could be protected.
A: Mechanism: patent. Shape: registered design or design right. Name: trade mark. Leaflet: copyright.
Q: Decide whether each is market pull or technology push: (a) a firm makes a cool bag because hikers ask for one; (b) a firm finds uses for a new flexible battery.
A: (a) market pull; (b) technology push.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Name the three stages of an iterative design cycle and explain why the last one feeds back into the first.
A: Explore, create, evaluate. [B1] Evaluation tests ideas against needs [B1] and reveals what was not understood, so the team explores again with better information. [B1]
Q: [4 marks] ★ "The bicycle rack must be strong and must not rust." Rewrite both as measurable requirements, each with a test.
A: For example: "Holds four bicycles of 25 kg each with no permanent bend" [B1], tested by loading with 100 kg and measuring the frame before and after [B1]. "No red rust after 240 hours of salt-water spray" [B1], tested on a sample in a spray cabinet. [B1]
Q: [7 marks] ★★ A bus designer wants standing passengers to hold an overhead rail. Overhead grip reach of female passengers is normal with mean 1900 mm, standard deviation 80 mm; male stature is mean 1760 mm, standard deviation 70 mm (example data, shoes included in both). (a) Find the highest rail height that the 5th-percentile woman can reach. (b) Find the 95th-percentile male height. (c) Explain the design problem and suggest a solution.
H: Reach is limited by the small user; head clearance by the large user.
H: Compare your two numbers: what happens if a rail hangs at the first height over the aisle?
A: (a) \(1900 - 1.645 \times 80\) [M1] \(= 1768\,\mathrm{mm}\) [A1]

(b) \(1760 + 1.645 \times 70\) [M1] \(= 1875\,\mathrm{mm}\) [A1]

(c) A rail low enough to reach is below the heads of tall passengers [B1], so it must not cross the walking space. Put it above the seat backs, beside the aisle [B1], and add vertical poles that can be held at any height [B1].
Q: [7 marks] ★★ Two concepts for a parcel trolley are scored on low mass (weight 6), low cost (weight 8) and durability (weight 5): X scores 4, 2, 5 and Y scores 3, 5, 3. (a) Find the totals. (b) Find the weight of durability that would give a tie. (c) Find the weight of low cost that would give a tie, and comment on how secure the result is.
H: A total is each weight times its score, added.
H: Use the tie formula with the current winner as W. A rival that scores lower on a criterion can only catch up if that weight falls.
A: (a) X \(= 24 + 16 + 25 = 65\) [M1]; Y \(= 18 + 40 + 15 = 73\), so Y wins. [A1]

(b) \(\Delta = (73 - 65)/(5 - 3) = 4\) [M1], so a tie at a durability weight of 9. [A1]

(c) \(\Delta = (73 - 65)/(2 - 5) = -2.67\) [M1], so a tie at a cost weight of 5.33. [A1] Durability would have to rise a lot, but a cost weight of 5 instead of 8 gives X the win, so check how much cost really matters to the buyer. [B1]
Q: [6 marks] ★★ A project has activities A (4 days), B (3 days, after A), C (6 days, after A), D (2 days, after B and C), E (5 days, after B). (a) Find the shortest time. (b) State the critical path and the float of B. (c) State the effect of a 2-day delay to B.
A: (a) Earliest: A 0–4, B 4–7, C 4–10, D 10–12, E 7–12 [M1]. Shortest time 12 days. [A1]

(b) Latest: E finishes day 12 so E starts 7; D starts 10; B must finish by the smaller of 7 and 10, so B is 4–7; C 4–10. [M1] Critical paths: A → B → E and A → C → D, both 12 days, so B has zero float. [A1]

(c) B's delay pushes E to 9–14 [M1], so the project takes 14 days. [A1]
Q: [5 marks] ★★ A company files a patent on 1 March 2027 for a clip mechanism. It first sells the product, whose shape is new, in 2028. The shape was created in 2026. (a) State the latest date the patent can protect the invention and when the first renewal is due. (b) Find when the unregistered design right in the shape ends.
H: A patent lasts up to 20 years from filing; renewal starts at the fourth anniversary.
A: (a) Up to 1 March 2047 [B1] if renewed; the first renewal is due from the fourth anniversary, 1 March 2031, by the end of that month. [B1]

(b) Creation: end of \(2026 + 15 = 2041\) [M1]. Sale: end of \(2028 + 10 = 2038\) [M1]. It ends at the end of 2038. [A1]
Q: [6 marks] ★★ Choose one designer or design movement you have studied and explain how it influenced products, industry or people.
A: Model answer (Ford). Ford's company started a moving assembly line in 1913 [B1], splitting the work into small tasks done in turn [B1]. It built the Model T far faster [B1], so the price fell and many more people could own a car [B1]. The work was repetitive and many workers left [B1]. Judgement: a large gain for buyers and industry, at a cost to workers' job satisfaction and, with many more cars, to the environment. [B1] (Any other case marked the same way: idea, product, effects, judgement.)
Q: [6 marks] ★★ A group plans to sell 500 bicycle lights at £12 each. Parts and packaging cost £7 a light, and tooling and testing £3000. (a) Calculate the profit or loss at 500 sales. (b) Find the number needed to break even. (c) State two other questions a feasibility study should ask.
A: (a) \(500 \times (12 - 7) - 3000\) [M1] \(= -£500\), a loss of £500 [A1]

(b) \(3000 / 5\) [M1] \(= 600\) lights [A1]

(c) Any two: can the lights be made with the skills and machines available; can the parts be got in time; who will buy them and how many; what competes with them; how will they be promoted. [B1] [B1]
Q: [6 marks] ★★ A washing machine has 14 identical small buttons with tiny labels, and only a red and a green lamp to show its state. Suggest three improvements to the user interface and explain each.
A: Any three, two marks each. Group the programme, temperature and spin buttons [B1], so the user finds the right set quickly. [B1] Larger labels with words and symbols [B1], so people with poor sight can read them. [B1] A screen or words that show the stage and time left [B1], giving feedback that does not rely on colour. [B1] (Also: make Start large and set apart; arrange controls in order of use.)
Q: [6 marks] ★★ A team designs a smart kitchen scale with a phone app. (a) Give one decision for each of user-interface design, data design and process design. (b) State two advantages of working on one shared online CAD model. (c) State what version control allows.
A: (a) Interface: show the weight in large digits with the unit. [B1] Data: store the weight as a number in grams, and recipes as lists. [B1] Process: read the sensor, subtract the empty-bowl weight (tare), and update the display. [B1]

(b) Any two: several people can work at once; everyone sees the latest model; stakeholders can comment on features. [B1] [B1]

(c) Going back to an earlier saved version of the model. [B1]
Q: [5 marks] ★★ An inventor has a prototype folding cycle helmet and no money. (a) Explain one difference between crowdfunding and venture capital. (b) Suggest one way social media could help. (c) Explain the difference between blue-sky research and incremental innovation.
A: (a) Crowdfunding collects many small payments, often for the product in advance, and the inventor usually keeps control. [B1] Venture capital gives a large sum for a share of the company, and the investors gain a say. [B1]

(b) Any one: show the helmet folding in a short video to reach cyclists; read comments to improve it; launch a crowdfunding campaign. [B1]

(c) Blue-sky research follows curiosity with no product in mind. [B1] Incremental innovation makes small improvements to an existing product. [B1]
Q: [4 marks] ★★ A shopper buys a kettle described as "1.7 litre, stainless steel". (a) State the three things the Consumer Rights Act 2015 requires of the goods. (b) Explain one way a copy with a false UKCA mark could harm a buyer.
A: (a) Satisfactory quality, fit for purpose and as described. [B1] [B1] [B1]

(b) It may not have been made safely, for example it may overheat, because the mark claims a check of the legal requirements that was never made. [B1]
Q: [8 marks] ★★★ Discuss the ergonomic features a designer should consider for a pair of garden shears (hedge clippers) used for long periods.
H: Think about the hands, the forces, the posture and different users.
H: For each point, say what the feature is, what it does for the user and why it matters.
A: Model answer (each point developed earns two marks, up to 8). **Handle shape** that fits the hand and keeps the wrist straight [B1] reduces strain over long use. [B1] **Soft, textured grips** large enough for big and small hands [B1] lower the squeezing force needed. [B1] **Low mass and balance** near the hands [B1] means less effort from the arms when held up to a hedge. [B1] **A shock absorber** at the stop of the blades [B1] protects the hands and wrists from the jar of each cut. [B1] A thorough answer also covers left-handed users (symmetrical handles) and judges the trade-off: longer handles give more leverage but make the tool heavier and harder to control.
Q: [8 marks] ★★★ A small firm sells a folding stool. Sales have been level for three years and a rival now sells a cheaper one. Explain two things the firm should find out and two changes it could make, including one that follows circular-economy thinking.
H: Separate finding out (research) from changing (design).
H: Name a method for each thing you want to find out.
H: For the circular change, think of repair and reuse.
A: Model answer. **Find out** why buyers choose the rival, using interviews or a focus group [B1], so the firm solves the real problem and not a guess [B1]. **Find out** which parts fail, using returns records or observation of the stool in use [B1], which shows where durability is weak [B1]. **Change** the product with a lighter or stronger version or a new use (an extension strategy) to lift sales in the maturity stage [B1] [B1]. **Circular change:** make the seat and feet replaceable with screws [B1] so that the stool is repaired rather than thrown away, which keeps materials in use. [B1]
:::

:::try Stretch for A*
Q: [8 marks] ★★★ A school buys a fixed-height bench instead of an adjustable desk. Use the elbow-height data (female 1000 mm, sd 45; male 1090 mm, sd 50) and take the ideal surface as elbow height minus 50 mm. (a) The bench is set at 995 mm, the ideal for someone of average elbow height. Find the fraction of a half female, half male group for whom it is within 25 mm of ideal. (b) The adjustable desk runs from 870 mm to 1130 mm. Find the fraction whose ideal surface is inside its range. (c) State what (a) shows about designing for the average.
H: In (a), "within 25 mm" means elbow height between 1020 mm and 1070 mm.
H: In (b), an ideal surface between 870 and 1130 mm means elbow height between 920 mm and 1180 mm.
H: Work out each sex separately, then average the two fractions.
A: (a) Female: \(z\) from 0.444 to 1.556, \(P = 0.268\) [M1]. Male: \(z\) from \(-1.40\) to \(-0.40\), \(P = 0.264\) [M1]. Average 0.266, about 27%. [A1]

(b) Female: \(z\) from \(-1.78\) to 4.00, \(P = 0.962\) [M1]. Male: \(z\) from \(-3.40\) to 1.80, \(P = 0.964\) [M1]. Average 0.963. [A1]

(c) A fixed height chosen from the average suits only about a quarter of users well [B1], against about 96% with adjustment. There is no single "average person" to design for. [B1]
Q: [8 marks] ★★★ In the desk matrix the weight of low cost is \(w_c\) and of easy adjustment is \(w_e\), both from 0 to 10, with the other weights fixed at 7 and 4. (a) Show that \(T_A - T_B = 2w_c - 3w_e + 4\). (b) State when B beats A. (c) Show that C can beat A but can never be the winner.
H: Write each total with \(w_c\) and \(w_e\) left as letters.
H: For (c), compare C with B as well as with A.
A: (a) \(T_A = 5w_c + w_e + 28 + 20\) and \(T_B = 3w_c + 4w_e + 28 + 16\) [M1], so \(T_A - T_B = 2w_c - 3w_e + 4\). [A1]

(b) B beats A when \(3w_e > 2w_c + 4\). [B1]

(c) \(T_C = w_c + 5w_e + 21 + 8\), so \(T_C - T_A = -4w_c + 4w_e - 19\) [M1], positive when \(w_e - w_c > 4.75\) [A1].
\(T_C - T_B = -2w_c + w_e - 15\) [M1], which is positive only if \(w_e > 15 + 2w_c\) [A1]. No weight up to 10 can do this, so B always beats C: C cannot win. [B1]
:::

:::quiz
? Which describes an iterative design process?
- Each stage is done once, in a fixed order
+ Stages are repeated as testing teaches more
- The team builds the first idea and sells it
- Only the final product is ever tested
> Iteration means going round the loop again with new knowledge. A fixed one-pass order is a linear process.

? Which is an example of anthropometric data?
- The colour that users prefer
- The force needed to work a lever
+ The hand breadth of adults
- The level of noise in a workshop
> Anthropometrics measures human bodies. Forces and noise are things ergonomics considers when using that data.

? A door must be high enough for almost everyone. Which user decides its height?
- The 5th percentile
- The average person
- The smallest child
+ The 95th percentile or more
> Clearance is set by the large user. If they fit, everyone smaller fits too.

? Which is the best requirement?
- The lamp should be bright and pleasant
+ At least 500 lux at the centre of the desk
- The lamp must be better than others
- The light should be adjustable enough
> It has a number and a unit, and a light meter can test it.

? A UK patent protects
+ how an invention works, for up to 20 years
- the look of a product, for ever
- the name of a brand, for 5 years
- every drawing, without applying
> A patent covers inventions and must be applied for and renewed. Looks are protected by design rights, names by trade marks, drawings by copyright.

? An activity with zero float
- can be delayed by one day with no effect
- is always the longest single activity
- cannot start until the project ends
+ delays the whole project if it is delayed
> Zero float means it lies on the critical path.

? In a decision matrix two options have the same score on one criterion. Changing its weight
- makes the better option win by more
+ cannot change their order
- swaps their order
- always creates a tie
> Both totals change by the same amount, so their difference stays the same.

? A lamp sells for £20. Materials and packaging cost £12 a lamp, and tooling costs £400. How many must be sold to break even?
- 20
- 33
+ 50
- 80
> Each lamp leaves £8 towards the tooling: 400 ÷ 8 = 50. Dividing by £20 forgets that each lamp costs money to make.

? Users ask for a suitcase that stands more steadily and the firm designs one. This is
- technology push
- planned obsolescence
+ market pull
- an example of a trade mark
> Demand from users starts the design: market pull. Technology push starts with a new technology.
:::

:::checklist What you can now do
- [ ] I can describe an iterative design process of explore, create and evaluate, and say why it loops.
- [ ] I can research context, users and stakeholders with interviews, observation, focus groups, market research and SWOT.
- [ ] I can write a measurable specification with a number and a test for each requirement.
- [ ] I can carry out a feasibility study, including a break-even and profit check, and reach a judgement.
- [ ] I can consider aesthetics, lifestyle and the layout of controls and screens, and improve a control panel.
- [ ] I can describe user-interface, data and process design and how online collaboration works.
- [ ] I can use a designer or movement (idea, product, effect) as evidence in a long answer.
- [ ] I can generate and develop ideas with morphological charts, annotated sketches, models, CAD and CAE.
- [ ] I can compare concepts with a weighted decision matrix and test how sensitive the winner is.
- [ ] I can use percentiles of body data, choose the right end of the range and design inclusively.
- [ ] I can explain user-centred design, systems thinking, the circular economy, critical path analysis, scrum and six sigma.
- [ ] I can tell a patent, a registered design, design right, a trade mark and copyright apart.
- [ ] I can describe a product's market life cycle, enterprise, funding, marketing and routes to innovation.
- [ ] I can state a buyer's rights under the Consumer Rights Act 2015 and why copies and fake marks harm buyers.
:::

## Limits of the model

- Body data describe the group that was measured. Another age, country or decade gives different numbers, so use current data for a real product.
- A normal distribution fits the middle well and the extremes less well. Treat figures for the 1st and 99th percentiles with care.
- A decision matrix turns judgements into numbers. It records them; it does not make them correct.
- The screw calculation used one efficiency for every lead. In reality efficiency rises with lead, which a first-year course on machine design calculates.
- Intellectual property law differs between countries. This chapter is about the UK only.

:::recap
- A brief states the problem; a specification states measurable requirements, each with a number and a test.
- Iterative design: explore, create, evaluate, and go round again.
- Research with more than one method: observation shows what people do; interviews show why.
- Percentile \(= \mu + z\sigma\), with \(z = \pm 1.645\) for the 95th and 5th. Reach suits the small user, clearance the large; adjustment covers both.
- Anthropometrics is body data; ergonomics is designing with it and everything else about people.
- Choose with a weighted matrix, then test its sensitivity: \(\Delta = (T_W - T_R)/(s_{Rk} - s_{Wk})\).
- Critical path: longest chain; float = latest start − earliest start.
- Patent (how it works), registered design and design right (appearance and shape), trade mark (brand), copyright (works).
- Market life cycle: introduction, growth, maturity, decline. Innovation comes by market pull or technology push, incremental or radical; blue-sky research has no product in mind. Entrepreneurs fund ideas with loans, crowdfunding, venture capital (for a share) or partnerships.
- Feasibility study: can it be made and sold? Check performance, difficulty, stock, cost and profit, time, demand, rivals, promotion and packaging.
- Aesthetics: form, colour, texture, proportion, finish. Controls: group, order of use, size and spacing, feedback, consistent symbols, not colour alone.
- System design: user interface, data, process. Shared cloud CAD gives version control, simultaneous work and comments.
- Cases: Arts and Crafts (honest handwork), Bauhaus (art with industry), Ford (moving line), Rams (as little design as possible, made to last), Dyson (cyclone, prototypes).
- Consumer Rights Act 2015: satisfactory quality, fit for purpose, as described.
:::

:::links
- read: [The Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/) · Design Council · the official account of the four stages
- explore: [Design resources](https://www.jamesdysonfoundation.co.uk/resources) · James Dyson Foundation · design challenges and activities to try
- practise: [H404 assessment and past papers](https://www.ocr.org.uk/qualifications/as-and-a-level/design-and-technology-h004-h006-h404-h406-from-2017/assessment/) · OCR · real Design Engineering papers and mark schemes
- practise: [H404 past papers](https://www.savemyexams.com/a-level/design-and-technology/ocr/design-engineering/past-papers/) · Save My Exams · papers in one place [unofficial]
- watch: [Mechanical design videos](https://efficientengineer.com/topics/) · The Efficient Engineer · how engineering choices are made, animated

Links checked 23 December 2026.
:::

Next: [Manufacturing processes](#eng.manufacturing)

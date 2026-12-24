@chapter eng.trusses
@title Trusses and frames
@level as
@paper First-year degree: statics · H404 section 6.1 (triangulation)
@time 6–8 hours
@summary Roofs, footbridges, crane jibs and pylons are built from straight bars joined in triangles. You will find the pull or push in every bar, spot the bars that carry nothing, and choose a layout that puts the metal where it is needed.

:::why
A truss spans a long gap with very little material, because every bar is only pulled or pushed, never bent. That makes the forces easy to find with the statics you already know. It also tells you exactly which bars to make thick and which can be thin.
:::

## Before you start

You need free-body diagrams and the three equations from [Statics: forces, moments and free-body diagrams](#eng.statics), and right-angled trigonometry from [Trigonometry](#math.p1.trig).

:::try Warm-up
Q: (#eng.statics) A light beam 4.0 m long rests on a support at each end. A 10 kN load sits 1.0 m from the left end. Find the two support forces.
A: Moments about the left end: \(4R = 10 \times 1\), so the right support gives 2.5 kN and the left gives 7.5 kN.
Q: (#eng.statics) A straight link has a pin at each end and no other load. What can you say about the force in it?
A: It is a two-force member: the force acts along the line joining the pins.
Q: (#math.p1.trig) A right-angled triangle has sides 3 m, 4 m and 5 m. Find the sine and cosine of the angle between the 4 m and 5 m sides.
A: \(\sin\theta = \tfrac35 = 0.6\) and \(\cos\theta = \tfrac45 = 0.8\).
:::

## Why triangles

Join four bars with pins to make a square and push one corner. The square folds into a slanted shape, although no bar has changed length. Add one diagonal and the frame locks. The diagonal turns the square into two triangles, and a triangle with sides of fixed length has only one shape.

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Left: a square of four bars joined by pins, pushed sideways at the top; it leans over into a parallelogram, drawn dashed. Right: the same square with one diagonal bar, pushed the same way; it holds its shape."><text class="tl tb" x="81" y="16" text-anchor="middle">four bars</text><path class="ln" d="M22 148L150 148"/><path class="ln thin" d="M28 148l-6 7M46 148l-6 7M64 148l-6 7M82 148l-6 7M100 148l-6 7M118 148l-6 7M136 148l-6 7"/><path class="ln-m thin dash" d="M36 140L70 57L160 57L126 140"/><path class="ln sw3" d="M36 140L36 50L126 50L126 140"/><path class="ln sw3" d="M36 140L126 140"/><circle class="fp s-ink sw1" cx="36" cy="50" r="4.5"/><circle class="fp s-ink sw1" cx="126" cy="50" r="4.5"/><circle class="fp s-ink sw1" cx="36" cy="140" r="4.5"/><circle class="fp s-ink sw1" cx="126" cy="140" r="4.5"/><path class="c2 sw2" d="M8 50L29 50" marker-end="url(#ahs)"/><text class="tl tb" x="251" y="16" text-anchor="middle">with a diagonal</text><path class="ln" d="M192 148L320 148"/><path class="ln thin" d="M198 148l-6 7M216 148l-6 7M234 148l-6 7M252 148l-6 7M270 148l-6 7M288 148l-6 7M306 148l-6 7"/><path class="ln sw3" d="M206 140L206 50L296 50L296 140"/><path class="ln sw3" d="M206 140L296 140"/><path class="c1 sw3" d="M206 140L296 50"/><circle class="fp s-ink sw1" cx="206" cy="50" r="4.5"/><circle class="fp s-ink sw1" cx="296" cy="50" r="4.5"/><circle class="fp s-ink sw1" cx="206" cy="140" r="4.5"/><circle class="fp s-ink sw1" cx="296" cy="140" r="4.5"/><path class="c2 sw2" d="M178 50L199 50" marker-end="url(#ahs)"/><text class="tl" x="99" y="176" text-anchor="middle">a mechanism</text><text class="tl" x="251" y="176" text-anchor="middle">stiff</text></svg><figcaption>Four pinned bars can fold flat. A fifth bar along a diagonal makes two triangles, and a triangle cannot change shape unless a bar changes length.</figcaption></figure>
:::

Making a structure out of triangles is called **triangulation**. It is why bicycle frames, pylons and crane jibs look the way they do.

:::def Truss
A structure of straight members joined at their ends, arranged in triangles, that carries loads applied at its joints.
:::

:::def Member and joint
A **member** is one bar of a truss. A **joint** (or node) is a point where members meet. Joints are named by letters, and a member by the letters at its two ends, such as BC.
:::

## The pin-jointed model

To make a truss solvable by hand, engineers idealise it.

:::key The pin-jointed model
1. Members are straight.
2. Each joint behaves as a frictionless pin, so it cannot pass a moment into a member.
3. Loads and reactions act only at joints.
4. The members' own weight is small, or is shared half and half to the joints at their ends.
:::

Now look at one member. It has forces at its two ends and nothing else. It is a two-force member, so the two forces are equal, opposite and along the member. The only thing a member can do is **pull** or **push** along its length. It is never bent.

:::def Tie
A member in tension: it is being stretched, and it pulls each joint towards the other end of the member.
:::

:::def Strut
A member in compression: it is being squashed, and it pushes each joint away from the other end.
:::

Real joints are bolted or welded, not true pins. A stiff joint does bend the members a little, but in a triangulated truss with loads at the joints the forces along the members are very close to those of the pin model, which is why the model is used.

:::warn A load between joints breaks the model
A load hung from the middle of a member bends it. The member is then no longer a two-force member. Add a joint there, or treat the structure as a frame (see the end of this chapter).
:::

## Can statics solve it?

Count before you calculate. Each joint is a point where the forces must balance, which gives two equations, \(\sum F_x = 0\) and \(\sum F_y = 0\). The unknowns are one force in each member and the support reactions.

:::formula The truss count
\[m + r = 2j\]
\(m\) is the number of members, \(r\) the number of reaction components (a pin gives 2, a roller 1) and \(j\) the number of joints.
- \(m + r = 2j\): may be statically determinate.
- \(m + r < 2j\): a mechanism. It can move.
- \(m + r > 2j\): statically indeterminate. It has spare (**redundant**) members or supports.
:::

The square in the first figure, on a pin and a roller, has \(m = 4\), \(r = 3\) and \(j = 4\): \(7 < 8\), a mechanism. Add the diagonal and \(5 + 3 = 8 = 2 \times 4\).

The count is **necessary but not sufficient**. It cannot see where the members are.

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Two frames, each of two square panels on a pin and a roller. First: one diagonal in each panel; it is stiff. Second: two diagonals in the left panel and none in the right; the right panel can fold, shown dashed."><path class="ln sw2" d="M90 82L165 82"/><path class="ln sw2" d="M165 82L240 82"/><path class="ln sw2" d="M90 20L165 20"/><path class="ln sw2" d="M165 20L240 20"/><path class="ln sw2" d="M90 82L90 20"/><path class="ln sw2" d="M165 82L165 20"/><path class="ln sw2" d="M240 82L240 20"/><path class="c1 sw2" d="M90 82L165 20"/><path class="c1 sw2" d="M165 20L240 82"/><circle class="fp s-ink sw1" cx="90" cy="82" r="3.5"/><circle class="fp s-ink sw1" cx="90" cy="20" r="3.5"/><circle class="fp s-ink sw1" cx="165" cy="82" r="3.5"/><circle class="fp s-ink sw1" cx="165" cy="20" r="3.5"/><circle class="fp s-ink sw1" cx="240" cy="82" r="3.5"/><circle class="fp s-ink sw1" cx="240" cy="20" r="3.5"/><path class="f2 s-ink sw1" d="M90 85L82 98L98 98Z"/><path class="ln thin" d="M77 98L103 98"/><circle class="f2 s-ink sw1" cx="240" cy="91.5" r="6"/><path class="ln thin" d="M227 98L253 98"/><text class="tl tb" x="12" y="56">stiff</text><path class="ln-m thin dash" d="M165 197L165 135L242 159L240 197"/><path class="ln sw2" d="M90 197L165 197"/><path class="ln sw2" d="M165 197L240 197"/><path class="ln sw2" d="M90 135L165 135"/><path class="ln sw2" d="M165 135L240 135"/><path class="ln sw2" d="M90 197L90 135"/><path class="ln sw2" d="M165 197L165 135"/><path class="ln sw2" d="M240 197L240 135"/><path class="c1 sw2" d="M90 197L165 135"/><path class="c1 sw2" d="M90 135L165 197"/><circle class="fp s-ink sw1" cx="90" cy="197" r="3.5"/><circle class="fp s-ink sw1" cx="90" cy="135" r="3.5"/><circle class="fp s-ink sw1" cx="165" cy="197" r="3.5"/><circle class="fp s-ink sw1" cx="165" cy="135" r="3.5"/><circle class="fp s-ink sw1" cx="240" cy="197" r="3.5"/><circle class="fp s-ink sw1" cx="240" cy="135" r="3.5"/><path class="f2 s-ink sw1" d="M90 200L82 213L98 213Z"/><path class="ln thin" d="M77 213L103 213"/><circle class="f2 s-ink sw1" cx="240" cy="206.5" r="6"/><path class="ln thin" d="M227 213L253 213"/><text class="tl tb" x="12" y="171">folds</text></svg><figcaption>Both frames have 9 members, 3 reactions and 6 joints, so both pass the count. Only the first is stiff: in the second, one panel has a spare bar and the other can still fold.</figcaption></figure>
:::

So count first, then look: every part of the truss must be triangulated, and the supports must not let it slide or spin.

:::eg A footbridge truss on a pin and a roller has 9 joints and 15 members. To make it "stronger", a designer adds a second diagonal across one of the gaps, giving 16 members. What has changed?
**Before:** \(m + r = 15 + 3 = 18 = 2 \times 9\). Determinate. [B1]

**After:** \(16 + 3 = 19 > 18\). The truss is now statically indeterminate to degree 1. [B1]

**What it means.** The joint equations no longer fix the forces: how they share depends on how much each member stretches. The extra member gives a second path for the load, so the bridge might survive one member failing. It also costs material and can lock in forces if the new bar is made slightly too short or too long.

**Decide.** Add a spare member only for a reason, such as that second load path, and then analyse the truss by a method that includes the stretching.
:::

## Method of joints

Take one joint at a time as a free body. The forces on it come from its members, loads and reactions, all passing through one point, so only \(\sum F_x = 0\) and \(\sum F_y = 0\) are needed.

:::key Sign convention
Draw **every unknown member force pulling away from the joint**, as if it were a tie. Solve. A **positive** answer is **tension** (T). A **negative** answer is **compression** (C). Do not turn arrows round halfway.
:::

:::steps
1. Find the support reactions from the whole truss.
2. Start at a joint with at most two unknown members.
3. Write \(\sum F_x = 0\) and \(\sum F_y = 0\) and solve.
4. Move to the next joint with at most two unknowns, carrying the forces you have found (with their signs).
5. Check at the last joint: its equations must already be satisfied.
6. Put every force in a table with T or C.
:::

:::eg A roof truss has a span AB of 8 m and an apex D 3 m above the middle. A bottom joint C lies below D, and CD is a vertical member. A 12 kN load hangs on D. Find every member force.
**Reactions.** By symmetry each support gives \(6\,\mathrm{kN}\) upwards. [B1]

**Geometry.** Each rafter is the slope of a 3-4-5 triangle: \(AD = \sqrt{4^2 + 3^2} = 5\,\mathrm{m}\), so \(\sin\theta = 0.6\) and \(\cos\theta = 0.8\).

**Joint A.** Forces: 6 kN up, \(F_{AD}\) along the rafter and \(F_{AC}\) along the bottom.
\[\begin{aligned} \sum F_y&:\ 6 + 0.6F_{AD} = 0 \\ \sum F_x&:\ F_{AC} + 0.8F_{AD} = 0 \end{aligned}\] [M1]
\(F_{AD} = -10\,\mathrm{kN}\) (10 kN compression) and \(F_{AC} = +8\,\mathrm{kN}\) (tension). [A1]

**Joint C.** \(\sum F_y\): the only force with a vertical part is \(F_{CD}\), so \(F_{CD} = 0\). [B1]

**By symmetry** \(F_{DB} = -10\,\mathrm{kN}\) and \(F_{CB} = +8\,\mathrm{kN}\).

**Check at D.** Vertically, two struts push up: \(2 \times 10 \times 0.6 = 12\,\mathrm{kN}\), which balances the load. [B1]
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 232" role="img" aria-label="Roof truss with span 8 metres and height 3 metres carrying 12 kilonewtons at the apex D. Reactions 6 kilonewtons at A and B. Rafters AD and DB carry 10 kilonewtons compression, bottom members AC and CB 8 kilonewtons tension, and the vertical CD carries nothing."><path class="c2 dash" style="stroke-width:3.9" d="M34 160L170 58"/><path class="c2 dash" style="stroke-width:3.9" d="M170 58L306 160"/><path class="c1" style="stroke-width:3.4" d="M34 160L170 160"/><path class="c1" style="stroke-width:3.4" d="M170 160L306 160"/><path class="ln-m" style="stroke-width:1.2" d="M170 160L170 58"/><circle class="fp s-ink sw1" cx="34" cy="160" r="3"/><circle class="fp s-ink sw1" cx="170" cy="160" r="3"/><circle class="fp s-ink sw1" cx="306" cy="160" r="3"/><circle class="fp s-ink sw1" cx="170" cy="58" r="3"/><path class="f2 s-ink sw1" d="M34 163L26 176L42 176Z"/><path class="ln thin" d="M21 176L47 176"/><circle class="f2 s-ink sw1" cx="306" cy="169.5" r="6"/><path class="ln thin" d="M293 176L319 176"/><path class="ln sw2" d="M170 26.2L170 55" marker-end="url(#ahs)"/><text class="tl" x="178" y="38.2">12 kN</text><path class="c3 sw2" d="M34 193.4L34 179" marker-end="url(#ahs)"/><text class="tl" x="34" y="207.4" text-anchor="middle">6 kN</text><path class="c3 sw2" d="M306 193.4L306 179" marker-end="url(#ahs)"/><text class="tl" x="306" y="207.4" text-anchor="middle">6 kN</text><text class="tl" x="24" y="160" text-anchor="end">A</text><text class="tl" x="316" y="160">B</text><text class="tl" x="160" y="56" text-anchor="end">D</text><text class="tl" x="164" y="177" text-anchor="end">C</text><text class="tl" x="94" y="99" text-anchor="end">10.0 C</text><text class="tl" x="246" y="99">10.0 C</text><text class="tl" x="108.8" y="177" text-anchor="middle">8.0 T</text><text class="tl" x="231.2" y="177" text-anchor="middle">8.0 T</text><text class="tl" x="177" y="126">0</text></svg><figcaption>The 3-4-5 roof truss solved. Solid members are in tension (T), dashed members in compression (C), and the thin vertical carries nothing under this load.</figcaption></figure>
:::

The rafters push down and outwards on the supports, so the roof wants to spread. The bottom chord AB (the chords are the top and bottom members of a truss) is a tie that stops it. Old roofs without a tie push their walls outwards.

:::eg The same roof now also carries a ceiling load of 6 kN hanging at C. Find the forces.
**Reactions:** \((12 + 6)/2 = 9\,\mathrm{kN}\) each. [B1]

**Joint C.** \(F_{CD} - 6 = 0\), so \(F_{CD} = +6\,\mathrm{kN}\): the vertical is now a tie that carries the ceiling up to the apex. [B1]

**Joint A.** \(9 + 0.6F_{AD} = 0\) gives \(F_{AD} = -15\,\mathrm{kN}\), and \(F_{AC} = 0.8 \times 15 = +12\,\mathrm{kN}\) [M1] [A1]

**Check at D.** Upward parts of the struts: \(2 \times 15 \times 0.6 = 18\,\mathrm{kN}\). Downward: the 12 kN load plus 6 kN pulled by the tie CD. Balanced. [B1]
:::

A member that carries nothing under one load may carry a great deal under another. That leads to the next idea.

## Zero-force members

Some members can be seen to carry nothing before any calculation, from the shape of the truss and where the loads are.

:::def Zero-force member
A member that carries no force under a particular set of loads.
:::

:::key Spotting zero-force members
At a joint with **no load and no support**:
- if only **two** members meet and they are not in a straight line, **both** are zero;
- if **three** members meet and two of them are in a straight line, the **third** is zero.

And if a load acts along one of two members at a joint, and the two are not in a straight line, the **other** member is zero.
:::

Why? At a two-member joint, neither force can have a part at right angles to the other member, so each must be zero. At a three-member joint, only the odd member can have a part at right angles to the straight line, so it must be zero. For the loaded joint, the load and the first member share a line, so nothing can balance a sideways part of the other member's force: it must be zero.

Once a member is found to be zero, cross it out and look again. One zero often reveals another.

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="A roof truss with rafters, a bottom chord, three verticals and two inner diagonals, loaded at the apex D. Members GE, IF, HD, EH and FH carry no force and are drawn thin. The rafters are in compression and the bottom chord in tension."><path class="c1" style="stroke-width:3.5" d="M34 150L102 150"/><path class="c1" style="stroke-width:3.5" d="M102 150L170 150"/><path class="c1" style="stroke-width:3.5" d="M170 150L238 150"/><path class="c1" style="stroke-width:3.5" d="M238 150L306 150"/><path class="c2 dash" style="stroke-width:4.0" d="M34 150L102 99"/><path class="c2 dash" style="stroke-width:4.0" d="M102 99L170 48"/><path class="c2 dash" style="stroke-width:4.0" d="M170 48L238 99"/><path class="c2 dash" style="stroke-width:4.0" d="M238 99L306 150"/><path class="ln-m" style="stroke-width:1.2" d="M102 150L102 99"/><path class="ln-m" style="stroke-width:1.2" d="M170 150L170 48"/><path class="ln-m" style="stroke-width:1.2" d="M238 150L238 99"/><path class="ln-m" style="stroke-width:1.2" d="M102 99L170 150"/><path class="ln-m" style="stroke-width:1.2" d="M238 99L170 150"/><circle class="fp s-ink sw1" cx="34" cy="150" r="3"/><circle class="fp s-ink sw1" cx="102" cy="150" r="3"/><circle class="fp s-ink sw1" cx="170" cy="150" r="3"/><circle class="fp s-ink sw1" cx="238" cy="150" r="3"/><circle class="fp s-ink sw1" cx="306" cy="150" r="3"/><circle class="fp s-ink sw1" cx="102" cy="99" r="3"/><circle class="fp s-ink sw1" cx="170" cy="48" r="3"/><circle class="fp s-ink sw1" cx="238" cy="99" r="3"/><path class="f2 s-ink sw1" d="M34 153L26 166L42 166Z"/><path class="ln thin" d="M21 166L47 166"/><circle class="f2 s-ink sw1" cx="306" cy="159.5" r="6"/><path class="ln thin" d="M293 166L319 166"/><path class="ln sw2" d="M170 14L170 42.8" marker-end="url(#ahs)"/><text class="tl" x="178" y="26">12 kN</text><text class="tl" x="24" y="150" text-anchor="end">A</text><text class="tl" x="316" y="150">B</text><text class="tl" x="160" y="46" text-anchor="end">D</text><text class="tl" x="102" y="167" text-anchor="middle">G</text><text class="tl" x="170" y="167" text-anchor="middle">H</text><text class="tl" x="238" y="167" text-anchor="middle">I</text><text class="tl" x="94" y="93" text-anchor="end">E</text><text class="tl" x="246" y="93">F</text></svg><figcaption>With 12 kN at the apex, five of the thirteen members carry nothing: the thin lines. The rest behave as one plain triangle.</figcaption></figure>
:::

:::eg In the truss above, the 12 kN load hangs on the apex D. Which members are zero-force members?
**Joint G:** AG and GH are in a straight line and there is no load, so \(F_{GE} = 0\). In the same way at I, \(F_{IF} = 0\). [B1]

**Joint E:** with GE gone, AE and ED are in a straight line, and EH is the odd one out: \(F_{EH} = 0\). Likewise \(F_{FH} = 0\). [B1]

**Joint H:** with EH and FH gone, GH and HI are in a straight line, so \(F_{HD} = 0\). [B1]

**Check.** What is left is the plain triangle ADB with a bottom chord, the same as the first roof truss: the rafters carry 10 kN compression and the bottom chord 8 kN tension.
:::

Zero-force members are not wasted steel. They carry loads in other cases, such as wind or a hanging load, and they hold long struts in place so that they are less likely to buckle (bend sideways and give way under a push; more in Choosing a layout, below).

## A footbridge, joint by joint

A **Warren truss** uses diagonals that lean alternately one way and the other, making a row of near-equilateral triangles. This footbridge has four panels of 3 m and is 2.6 m deep. The deck loads each inner bottom joint with 12 kN.

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Left half of a Warren footbridge truss, 2.6 metres deep with 3 metre panels, carrying 12 kilonewtons at each inner bottom joint, reaction 18 kilonewtons at A. Forces: AF 20.8 compression, FB 20.8 tension, BG 6.9 compression, GC 6.9 tension, AB 10.4 tension, BC 24.2 tension, FG 20.8 compression, GH 27.7 compression."><path class="c1" style="stroke-width:2.9" d="M28 170L169 170"/><path class="c1" style="stroke-width:4.5" d="M169 170L310 170"/><path class="c2 dash" style="stroke-width:4.1" d="M98.5 47.8L239.5 47.8"/><path class="c2 dash" style="stroke-width:5.0" d="M239.5 47.8L310 47.8"/><path class="c2 dash" style="stroke-width:4.1" d="M28 170L98.5 47.8"/><path class="c1" style="stroke-width:4.1" d="M98.5 47.8L169 170"/><path class="c2 dash" style="stroke-width:2.4" d="M169 170L239.5 47.8"/><path class="c1" style="stroke-width:2.4" d="M239.5 47.8L310 170"/><circle class="fp s-ink sw1" cx="28" cy="170" r="3"/><circle class="fp s-ink sw1" cx="169" cy="170" r="3"/><circle class="fp s-ink sw1" cx="310" cy="170" r="3"/><circle class="fp s-ink sw1" cx="98.5" cy="47.8" r="3"/><circle class="fp s-ink sw1" cx="239.5" cy="47.8" r="3"/><path class="f2 s-ink sw1" d="M28 173L20 186L36 186Z"/><path class="ln thin" d="M15 186L41 186"/><path class="ln-m thin dot" d="M310 24L310 224"/><text class="ts" x="306" y="18" text-anchor="end">line of symmetry</text><path class="c3 sw2" d="M28 221.4L28 189" marker-end="url(#ahs)"/><text class="tl" x="35" y="218">18 kN</text><path class="ln sw2" d="M169 175L169 196.6" marker-end="url(#ahs)"/><text class="tl" x="163" y="214" text-anchor="end">12 kN</text><path class="ln sw2" d="M310 175L310 196.6" marker-end="url(#ahs)"/><text class="tl" x="304" y="214" text-anchor="end">12 kN</text><text class="tl" x="19" y="167" text-anchor="end">A</text><text class="tl" x="164" y="187" text-anchor="end">B</text><text class="tl" x="319" y="174">C</text><text class="tl" x="98.5" y="39.8" text-anchor="middle">F</text><text class="tl" x="239.5" y="39.8" text-anchor="middle">G</text><text class="tl" x="104.5" y="187" text-anchor="middle">10.4 T</text><text class="tl" x="239.5" y="187" text-anchor="middle">24.2 T</text><text class="tl" x="169" y="38.8" text-anchor="middle">20.8 C</text><text class="tl" x="281.8" y="38.8" text-anchor="middle">27.7 C</text><text class="tl" x="54.2" y="104.9" text-anchor="end">20.8 C</text><text class="tl" x="124.8" y="126.9" text-anchor="end">20.8 T</text><text class="tl" x="197.2" y="98.9" text-anchor="end">6.9 C</text><text class="tl" x="262.8" y="124.9" text-anchor="end">6.9 T</text><text class="ts" x="170" y="250" text-anchor="middle">forces in kN</text></svg><figcaption>The left half of the footbridge truss with its forces in kN; the right half is a mirror image. Solid: tension. Dashed: compression. Thicker lines carry more.</figcaption></figure>
:::

:::eg Solve the Warren footbridge truss: bottom joints A, B, C, D, E at 0, 3, 6, 9 and 12 m; top joints F, G, H, I midway above each panel, 2.6 m up; 12 kN at B, C and D.
**Reactions:** \(3 \times 12/2 = 18\,\mathrm{kN}\) at each end. [B1]

**Geometry.** Each diagonal runs 1.5 m across and 2.6 m up, so its length is \(\sqrt{1.5^2 + 2.6^2} = 3.00\,\mathrm{m}\). Then \(\sin\theta = 2.6/3.00 = 0.866\) and \(\cos\theta = 1.5/3.00 = 0.500\).

**Joint A** (unknowns AF, AB):
\[18 + 0.866F_{AF} = 0 \qquad F_{AB} + 0.500F_{AF} = 0\] [M1]
\(F_{AF} = -20.8\,\mathrm{kN}\), \(F_{AB} = +10.4\,\mathrm{kN}\) [A1]

**Joint F** (unknowns FB, FG; AF pushes into F).
\(\sum F_y\): the strut AF pushes F up and FB pulls it down, so \(F_{FB} = +20.8\,\mathrm{kN}\).
\(\sum F_x\): \(F_{FG} = -(20.8 \times 0.500 + 20.8 \times 0.500) = -20.8\,\mathrm{kN}\) [M1] [A1]

**Joint B** (12 kN load; unknowns BG, BC):
\[0.866F_{FB} + 0.866F_{BG} - 12 = 0\] [M1]
\(F_{BG} = -6.93\,\mathrm{kN}\)
\(\sum F_x\) then gives \(F_{BC} = +24.2\,\mathrm{kN}\) [A1]

**Joint G** (unknowns GC, GH): \(\sum F_y\) gives \(F_{GC} = +6.93\,\mathrm{kN}\) and \(\sum F_x\) gives \(F_{GH} = -27.7\,\mathrm{kN}\) [A1]

**Check at C.** The two diagonals at C each carry 6.93 kN tension, so they pull up with \(2 \times 6.93 \times 0.866 = 12.0\,\mathrm{kN}\), exactly the load. [B1]
:::

The full results, with the right half by symmetry:

| Member | Force / kN | T or C |
|---|---|---|
| AB, DE | 10.4 | T |
| BC, CD | 24.2 | T |
| FG, HI | 20.8 | C |
| GH | 27.7 | C |
| AF, IE | 20.8 | C |
| FB, DI | 20.8 | T |
| BG, HD | 6.9 | C |
| GC, CH | 6.9 | T |

## Method of sections

The method of joints works through the whole truss. If you need only one or two members near the middle, there is a much faster way.

:::def Method of sections
Cut the truss right through, take one side as a free body, and treat each cut member as an external force along its line. Apply the three equations to that side.
:::

:::steps
1. Find the reactions.
2. Make one cut through the members you want, through **no more than three** members whose forces are unknown.
3. Keep the side with fewer forces on it.
4. Draw each cut member pulling **away** (tension positive).
5. Take moments about the point where two of the unknowns cross: only the third remains.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 240" role="img" aria-label="The footbridge truss cut through GH, GC and BC. The left part has the reaction 18 kilonewtons up at A, 12 kilonewtons down at B, a force of 27.7 kilonewtons at G pushing left along GH, 6.9 kilonewtons at G pulling down and right along GC, and 24.2 kilonewtons at B-side pulling right along BC."><path class="ln sw2" d="M26 150L134 150"/><path class="ln sw2" d="M26 150L80 56.4"/><path class="ln sw2" d="M80 56.4L134 150"/><path class="ln sw2" d="M134 150L188 56.4"/><path class="ln sw2" d="M80 56.4L188 56.4"/><circle class="fp s-ink sw1" cx="26" cy="150" r="3"/><circle class="fp s-ink sw1" cx="134" cy="150" r="3"/><circle class="fp s-ink sw1" cx="80" cy="56.4" r="3"/><circle class="fp s-ink sw1" cx="188" cy="56.4" r="3"/><path class="ln sw2" d="M188 56.4L215 56.4"/><path class="ln sw2" d="M134 150L215 150"/><path class="ln sw2" d="M188 56.4L215 103.2"/><path class="ln-m dash" d="M218 24L201 176"/><text class="ts" x="227" y="186">cut</text><path class="c2 sw2" d="M258.5 56.4L192 56.4" marker-end="url(#ahs)"/><path class="c1 sw2" d="M215 103.2L223.3 117.6" marker-end="url(#ahs)"/><path class="c1 sw2" d="M215 150L273.2 150" marker-end="url(#ahs)"/><path class="c3 sw2" d="M26 198.2L26 155" marker-end="url(#ahs)"/><path class="ln sw2" d="M134 154L134 182.8" marker-end="url(#ahs)"/><text class="tl" x="34" y="190">18 kN</text><text class="tl" x="127" y="180" text-anchor="end">12 kN</text><text class="tl" x="228" y="47.4">27.7 kN</text><text class="tl" x="231" y="123">6.9 kN</text><text class="tl" x="245" y="167">24.2 kN</text><text class="tl" x="19" y="146" text-anchor="end">A</text><text class="tl" x="140" y="167">B</text><text class="tl" x="73" y="56.4" text-anchor="end">F</text><text class="tl" x="184" y="47.4" text-anchor="end">G</text></svg><figcaption>The part of the truss to the left of the cut, as a free body. The three cut members now act as external forces, drawn here in their true directions and to scale.</figcaption></figure>
:::

:::eg Find the forces in GH, GC and BC of the footbridge truss by one section.
**Cut** through GH, GC and BC and keep the left part, with A, B, F and G. It carries 18 kN up at A (\(x = 0\)) and 12 kN down at B (\(x = 3\)).

**BC: moments about G** (4.5 m along, 2.6 m up), where GH and GC cross:
\[F_{BC} \times 2.6 = 18 \times 4.5 - 12 \times 1.5\] [M1]
\(F_{BC} = 63/2.6 = +24.2\,\mathrm{kN}\) [A1]

**GH: moments about C** (6 m along, at the bottom), where GC and BC cross:
\[F_{GH} \times 2.6 = -(18 \times 6 - 12 \times 3) = -72\] [M1]
\(F_{GH} = -27.7\,\mathrm{kN}\) [A1]

**GC: vertical forces.** GC is the only cut member with a vertical part, and as a tie it pulls the left part **down**:
\[18 - 12 - 0.866F_{GC} = 0\] [M1]
\(F_{GC} = +6.93\,\mathrm{kN}\) [A1]

**Check.** All three match the method of joints, with three short lines instead of four joints.
:::

:::tip Choose the moment point to kill two unknowns
The point where two of the cut members' lines cross may lie outside the part you kept, or even outside the truss. That is fine: it is only a point to take moments about.
:::

### A cantilever without finding reactions

A truss fixed to a wall at one end is often easiest to solve from the free end. The part beyond a cut contains no reactions.

:::html
<figure class="fig small"><svg viewBox="0 0 340 206" role="img" aria-label="Cantilever truss fixed to a wall by pins at A (top) and E (bottom), 1.5 metres apart, reaching 4 metres out to the tip C, which carries 10 kilonewtons. AB and BC are in 13.3 kilonewtons tension, AD in 16.7 tension, CD in 16.7 compression, ED in 26.7 compression, and BD carries nothing."><path class="ln thick" d="M58 30L58 166"/><path class="ln thin" d="M58 32l-7 6M58 41l-7 6M58 50l-7 6M58 59l-7 6M58 68l-7 6M58 77l-7 6M58 86l-7 6M58 95l-7 6M58 104l-7 6M58 113l-7 6M58 122l-7 6M58 131l-7 6M58 140l-7 6M58 149l-7 6M58 158l-7 6"/><path class="c1" style="stroke-width:3.2" d="M74 54L186 54"/><path class="c1" style="stroke-width:3.2" d="M186 54L298 54"/><path class="c2 dash" style="stroke-width:3.6" d="M298 54L186 138"/><path class="ln-m" style="stroke-width:1.2" d="M186 54L186 138"/><path class="c1" style="stroke-width:3.6" d="M74 54L186 138"/><path class="c2 dash" style="stroke-width:4.8" d="M74 138L186 138"/><circle class="fp s-ink sw1" cx="74" cy="54" r="3"/><circle class="fp s-ink sw1" cx="186" cy="54" r="3"/><circle class="fp s-ink sw1" cx="298" cy="54" r="3"/><circle class="fp s-ink sw1" cx="186" cy="138" r="3"/><circle class="fp s-ink sw1" cx="74" cy="138" r="3"/><path class="ln sw2" d="M58 54L71 54"/><path class="ln sw2" d="M58 138L71 138"/><path class="ln sw2" d="M298 59L298 101" marker-end="url(#ahs)"/><text class="tl" x="302" y="82">10 kN</text><text class="tl" x="74" y="27" text-anchor="middle">A</text><text class="tl" x="186" y="27" text-anchor="middle">B</text><text class="tl" x="298" y="27" text-anchor="middle">C</text><text class="tl" x="186" y="156" text-anchor="middle">D</text><text class="tl" x="74" y="156" text-anchor="middle">E</text><text class="tl" x="130" y="45" text-anchor="middle">13.3 T</text><text class="tl" x="242" y="45" text-anchor="middle">13.3 T</text><text class="tl" x="118" y="112" text-anchor="end">16.7 T</text><text class="tl" x="248" y="114">16.7 C</text><text class="tl" x="130" y="156" text-anchor="middle">26.7 C</text><text class="tl" x="192" y="96">0</text></svg><figcaption>A wall truss with 10 kN at its tip. The vertical BD carries nothing; the pins on the wall pull at the top and push at the bottom.</figcaption></figure>
:::

:::eg A wall truss is 1.5 m deep and reaches 4 m in two 2 m panels, with A and E on the wall (A above E), B and C along the top, D below B. Its members are AB, BC, CD, BD, AD and ED. It carries 10 kN at C. Find AB, AD and ED.
**Cut** through AB, AD and ED and keep the right part (B, C, D). No reaction is involved. Each diagonal is the slope of a 3-4-5 triangle: \(\sin\theta = 0.6\), \(\cos\theta = 0.8\).

**AB: moments about D,** where AD and ED cross:
\[F_{AB} \times 1.5 = 10 \times 2\] [M1]
\(F_{AB} = +13.3\,\mathrm{kN}\) [A1]

**ED: moments about A,** where AB and AD cross:
\[F_{ED} \times 1.5 = -10 \times 4\] [M1]
\(F_{ED} = -26.7\,\mathrm{kN}\) [A1]

**AD: vertical forces** on the right part: \(0.6F_{AD} = 10\), so \(F_{AD} = +16.7\,\mathrm{kN}\) [A1]

**Check.** Horizontal: the cut members pull and push with \(13.3 + 0.8 \times 16.7 = 26.7\,\mathrm{kN}\) towards the wall, matched by 26.7 kN of compression in ED pushing back. [B1]
:::

The wall pins must pull at A with \(26.7\,\mathrm{kN}\) horizontally, far more than the 10 kN load. The deeper the truss, the smaller that pull.

## Chords and diagonals: a truss is a hollow beam

The top and bottom members of a truss are its **chords**. The inclined and upright members between them are the **web**. They share the work in a neat way:

- the **chords carry the bending**: the top chord in compression, the bottom chord in tension;
- the **web carries the shear**: the upward or downward force passed along the span.

Compare the footbridge with a solid beam. At mid-span the bending moment (the moment of the forces on one side) is \(18 \times 6 - 12 \times 3 = 72\,\mathrm{kN\,m}\), and \(72/2.6 = 27.7\,\mathrm{kN}\) is exactly the force in the middle top chord GH. At G, \(63/2.6 = 24.2\,\mathrm{kN}\) is the force in BC.

:::formula Chord force
\[F_{\text{chord}} \approx \frac{M}{h}\]
\(M\) is the bending moment at the section (taken about the joint opposite the chord) and \(h\) the depth between chords.
:::

So a truss that is twice as deep has chord forces half as large. In [Beams: shear force and bending moment](#eng.beams) you will plot \(M\) along a whole span.

The diagonals follow the **shear**, the net vertical force to one side of a cut. Between A and B it is 18 kN, and AF's vertical part is \(20.8 \times 0.866 = 18\,\mathrm{kN}\). Between B and C it is \(18 - 12 = 6\,\mathrm{kN}\), and BG's vertical part is \(6.93 \times 0.866 = 6\,\mathrm{kN}\). So diagonals near the supports work hardest and those near mid-span hardly at all.

### More than one load: add the answers

The joint equations are linear: double every load and every force doubles. So the force from several loads together is the **sum** of the forces from each load alone. This is **superposition**, and it saves solving the whole truss again when one load moves.

:::eg A 30 kN maintenance buggy stops at joint B of the footbridge, on top of the three 12 kN deck loads. Find the new forces in AF and GC.
**The buggy alone.** \(R_A = 30 \times \dfrac{9}{12} = 22.5\,\mathrm{kN}\) and \(R_E = 7.5\,\mathrm{kN}\). [B1]

**AF**, from joint A: \(F_{AF} = -22.5/0.866 = -26.0\,\mathrm{kN}\) [M1] [A1]

**GC**, from the section through GH, GC and BC (vertical forces on the left part):
\[22.5 - 30 - 0.866F_{GC} = 0\] [M1]
\(F_{GC} = -8.66\,\mathrm{kN}\) [A1]

**Add the deck loads.**
\[\begin{aligned} F_{AF} &= -20.8 - 26.0 = -46.8\,\mathrm{kN} \\ F_{GC} &= 6.93 - 8.66 = -1.73\,\mathrm{kN} \end{aligned}\] [A1]

**Decide.** AF stays a strut but carries more than twice as much. GC has **changed from a tie to a strut**. A thin flat bar chosen for tension alone would buckle, so GC must be designed for both.
:::

Try the truss below. Move the loaded joint from the middle towards one end and watch that reaction grow. Then make the truss deeper and shallower and watch the chord forces. Choose members with the buttons to read each force, and switch to the roof and crane shapes.

:::html
<div class="widget" data-w="eng-truss" data-truss="warren" data-load="20"></div>
:::

You should have found that doubling the depth halves the chord forces, that the force flows from the load to both supports along the diagonals, and that some members carry nothing when the load is on certain joints.

## Choosing a layout

For a given span and load there are many ways to arrange the web. Three classic ones are the **Warren**, **Pratt** and **Howe** trusses. Pratt has vertical posts with diagonals that fall towards the middle of the span; Howe has diagonals that rise towards it.

:::html
<figure class="fig small"><svg viewBox="0 0 340 404" role="img" aria-label="Warren, Pratt and Howe trusses, each with six panels and 10 kilonewtons at every inner bottom joint. Warren: the diagonals alternate between tension and compression. Pratt: the inner diagonals are in tension and the inner verticals in compression. Howe: the inner diagonals are in compression and the verticals in tension."><text class="tl tb" x="8" y="18">Warren</text><path class="c1" style="stroke-width:2.1" d="M26 92L74 92"/><path class="c1" style="stroke-width:3.0" d="M74 92L122 92"/><path class="c1" style="stroke-width:3.5" d="M122 92L170 92"/><path class="c1" style="stroke-width:3.5" d="M170 92L218 92"/><path class="c1" style="stroke-width:3.0" d="M218 92L266 92"/><path class="c1" style="stroke-width:2.1" d="M266 92L314 92"/><path class="c2 dash" style="stroke-width:2.7" d="M50 29.6L98 29.6"/><path class="c2 dash" style="stroke-width:3.3" d="M98 29.6L146 29.6"/><path class="c2 dash" style="stroke-width:3.6" d="M146 29.6L194 29.6"/><path class="c2 dash" style="stroke-width:3.3" d="M194 29.6L242 29.6"/><path class="c2 dash" style="stroke-width:2.7" d="M242 29.6L290 29.6"/><path class="c2 dash" style="stroke-width:3.1" d="M26 92L50 29.6"/><path class="c1" style="stroke-width:3.1" d="M50 29.6L74 92"/><path class="c2 dash" style="stroke-width:2.5" d="M74 92L98 29.6"/><path class="c1" style="stroke-width:2.5" d="M98 29.6L122 92"/><path class="c2 dash" style="stroke-width:1.9" d="M122 92L146 29.6"/><path class="c1" style="stroke-width:1.9" d="M146 29.6L170 92"/><path class="c1" style="stroke-width:1.9" d="M170 92L194 29.6"/><path class="c2 dash" style="stroke-width:1.9" d="M194 29.6L218 92"/><path class="c1" style="stroke-width:2.5" d="M218 92L242 29.6"/><path class="c2 dash" style="stroke-width:2.5" d="M242 29.6L266 92"/><path class="c1" style="stroke-width:3.1" d="M266 92L290 29.6"/><path class="c2 dash" style="stroke-width:3.1" d="M290 29.6L314 92"/><circle class="fp s-ink sw1" cx="26" cy="92" r="3"/><circle class="fp s-ink sw1" cx="74" cy="92" r="3"/><circle class="fp s-ink sw1" cx="122" cy="92" r="3"/><circle class="fp s-ink sw1" cx="170" cy="92" r="3"/><circle class="fp s-ink sw1" cx="218" cy="92" r="3"/><circle class="fp s-ink sw1" cx="266" cy="92" r="3"/><circle class="fp s-ink sw1" cx="314" cy="92" r="3"/><circle class="fp s-ink sw1" cx="50" cy="29.6" r="3"/><circle class="fp s-ink sw1" cx="98" cy="29.6" r="3"/><circle class="fp s-ink sw1" cx="146" cy="29.6" r="3"/><circle class="fp s-ink sw1" cx="194" cy="29.6" r="3"/><circle class="fp s-ink sw1" cx="242" cy="29.6" r="3"/><circle class="fp s-ink sw1" cx="290" cy="29.6" r="3"/><path class="f2 s-ink sw1" d="M26 95L18 108L34 108Z"/><path class="ln thin" d="M13 108L39 108"/><circle class="f2 s-ink sw1" cx="314" cy="101.5" r="6"/><path class="ln thin" d="M301 108L327 108"/><path class="ln" d="M74 97L74 114" marker-end="url(#ahs)"/><path class="ln" d="M122 97L122 114" marker-end="url(#ahs)"/><path class="ln" d="M170 97L170 114" marker-end="url(#ahs)"/><path class="ln" d="M218 97L218 114" marker-end="url(#ahs)"/><path class="ln" d="M266 97L266 114" marker-end="url(#ahs)"/><text class="tl tb" x="8" y="152">Pratt</text><path class="c1" style="stroke-width:2.7" d="M26 226L74 226"/><path class="c1" style="stroke-width:2.7" d="M74 226L122 226"/><path class="c1" style="stroke-width:3.3" d="M122 226L170 226"/><path class="c1" style="stroke-width:3.3" d="M170 226L218 226"/><path class="c1" style="stroke-width:2.7" d="M218 226L266 226"/><path class="c1" style="stroke-width:2.7" d="M266 226L314 226"/><path class="c2 dash" style="stroke-width:3.3" d="M74 163.6L122 163.6"/><path class="c2 dash" style="stroke-width:3.6" d="M122 163.6L170 163.6"/><path class="c2 dash" style="stroke-width:3.6" d="M170 163.6L218 163.6"/><path class="c2 dash" style="stroke-width:3.3" d="M218 163.6L266 163.6"/><path class="c2 dash" style="stroke-width:3.4" d="M26 226L74 163.6"/><path class="c2 dash" style="stroke-width:3.4" d="M266 163.6L314 226"/><path class="c1" style="stroke-width:2.2" d="M74 163.6L74 226"/><path class="c2 dash" style="stroke-width:1.9" d="M122 163.6L122 226"/><path class="ln-m" style="stroke-width:1.2" d="M170 163.6L170 226"/><path class="c2 dash" style="stroke-width:1.9" d="M218 163.6L218 226"/><path class="c1" style="stroke-width:2.2" d="M266 163.6L266 226"/><path class="c1" style="stroke-width:2.7" d="M74 163.6L122 226"/><path class="c1" style="stroke-width:2.0" d="M122 163.6L170 226"/><path class="c1" style="stroke-width:2.0" d="M218 163.6L170 226"/><path class="c1" style="stroke-width:2.7" d="M266 163.6L218 226"/><circle class="fp s-ink sw1" cx="26" cy="226" r="3"/><circle class="fp s-ink sw1" cx="74" cy="226" r="3"/><circle class="fp s-ink sw1" cx="122" cy="226" r="3"/><circle class="fp s-ink sw1" cx="170" cy="226" r="3"/><circle class="fp s-ink sw1" cx="218" cy="226" r="3"/><circle class="fp s-ink sw1" cx="266" cy="226" r="3"/><circle class="fp s-ink sw1" cx="314" cy="226" r="3"/><circle class="fp s-ink sw1" cx="74" cy="163.6" r="3"/><circle class="fp s-ink sw1" cx="122" cy="163.6" r="3"/><circle class="fp s-ink sw1" cx="170" cy="163.6" r="3"/><circle class="fp s-ink sw1" cx="218" cy="163.6" r="3"/><circle class="fp s-ink sw1" cx="266" cy="163.6" r="3"/><path class="f2 s-ink sw1" d="M26 229L18 242L34 242Z"/><path class="ln thin" d="M13 242L39 242"/><circle class="f2 s-ink sw1" cx="314" cy="235.5" r="6"/><path class="ln thin" d="M301 242L327 242"/><path class="ln" d="M74 231L74 248" marker-end="url(#ahs)"/><path class="ln" d="M122 231L122 248" marker-end="url(#ahs)"/><path class="ln" d="M170 231L170 248" marker-end="url(#ahs)"/><path class="ln" d="M218 231L218 248" marker-end="url(#ahs)"/><path class="ln" d="M266 231L266 248" marker-end="url(#ahs)"/><text class="tl" x="104" y="155.6" text-anchor="middle">diagonals T</text><text class="tl tb" x="8" y="286">Howe</text><path class="c1" style="stroke-width:2.7" d="M26 360L74 360"/><path class="c1" style="stroke-width:3.3" d="M74 360L122 360"/><path class="c1" style="stroke-width:3.6" d="M122 360L170 360"/><path class="c1" style="stroke-width:3.6" d="M170 360L218 360"/><path class="c1" style="stroke-width:3.3" d="M218 360L266 360"/><path class="c1" style="stroke-width:2.7" d="M266 360L314 360"/><path class="c2 dash" style="stroke-width:2.7" d="M74 297.6L122 297.6"/><path class="c2 dash" style="stroke-width:3.3" d="M122 297.6L170 297.6"/><path class="c2 dash" style="stroke-width:3.3" d="M170 297.6L218 297.6"/><path class="c2 dash" style="stroke-width:2.7" d="M218 297.6L266 297.6"/><path class="c2 dash" style="stroke-width:3.4" d="M26 360L74 297.6"/><path class="c2 dash" style="stroke-width:3.4" d="M266 297.6L314 360"/><path class="c1" style="stroke-width:3.0" d="M74 297.6L74 360"/><path class="c1" style="stroke-width:2.5" d="M122 297.6L122 360"/><path class="c1" style="stroke-width:2.2" d="M170 297.6L170 360"/><path class="c1" style="stroke-width:2.5" d="M218 297.6L218 360"/><path class="c1" style="stroke-width:3.0" d="M266 297.6L266 360"/><path class="c2 dash" style="stroke-width:2.7" d="M74 360L122 297.6"/><path class="c2 dash" style="stroke-width:2.0" d="M122 360L170 297.6"/><path class="c2 dash" style="stroke-width:2.0" d="M170 297.6L218 360"/><path class="c2 dash" style="stroke-width:2.7" d="M218 297.6L266 360"/><circle class="fp s-ink sw1" cx="26" cy="360" r="3"/><circle class="fp s-ink sw1" cx="74" cy="360" r="3"/><circle class="fp s-ink sw1" cx="122" cy="360" r="3"/><circle class="fp s-ink sw1" cx="170" cy="360" r="3"/><circle class="fp s-ink sw1" cx="218" cy="360" r="3"/><circle class="fp s-ink sw1" cx="266" cy="360" r="3"/><circle class="fp s-ink sw1" cx="314" cy="360" r="3"/><circle class="fp s-ink sw1" cx="74" cy="297.6" r="3"/><circle class="fp s-ink sw1" cx="122" cy="297.6" r="3"/><circle class="fp s-ink sw1" cx="170" cy="297.6" r="3"/><circle class="fp s-ink sw1" cx="218" cy="297.6" r="3"/><circle class="fp s-ink sw1" cx="266" cy="297.6" r="3"/><path class="f2 s-ink sw1" d="M26 363L18 376L34 376Z"/><path class="ln thin" d="M13 376L39 376"/><circle class="f2 s-ink sw1" cx="314" cy="369.5" r="6"/><path class="ln thin" d="M301 376L327 376"/><path class="ln" d="M74 365L74 382" marker-end="url(#ahs)"/><path class="ln" d="M122 365L122 382" marker-end="url(#ahs)"/><path class="ln" d="M170 365L170 382" marker-end="url(#ahs)"/><path class="ln" d="M218 365L218 382" marker-end="url(#ahs)"/><path class="ln" d="M266 365L266 382" marker-end="url(#ahs)"/><text class="tl" x="104" y="289.6" text-anchor="middle">diagonals C</text><text class="ts" x="332" y="18" text-anchor="end">10 kN at each arrow</text></svg><figcaption>Three layouts with the same span, depth and loads. Solid: tension. Dashed: compression. Thicker means a larger force; thin lines carry nothing.</figcaption></figure>
:::

The reason to care about the difference is **buckling**. A thin bar can carry a large pull, but the same bar pushed hard bends sideways and gives way. The longer the strut, the less it can take. You will calculate this in [Torsion and buckling](#eng.torsion).

- In a **Pratt** truss under downward loads, the long inner diagonals are ties and the shorter inner verticals are struts. That suits steel: the long members can be slender.
- In a **Howe** truss the long diagonals are struts and the verticals are ties. It suited early timber bridges, whose thick wooden diagonals took compression well while iron rods took the tension.
- A **Warren** truss uses fewer members and repeats one triangle, which is simple to make, but every other diagonal is a strut.

:::warn Wind and moving loads can reverse forces
A member that is a tie under dead weight may become a strut when the load moves or the wind lifts a roof. Check each load case separately, and design each member for the worst of them.
:::

### Sizing: a design decision

A tie needs enough cross-section to keep the stress \(\sigma = F/A\) below a safe value. A strut needs more: its size is usually set by buckling, so makers give a **safe compressive load** for each length. (You will meet stress properly in [Stress, strain and safety factors](#eng.stress).)

:::eg The footbridge's bottom chord member BC is to be a round steel rod with a working stress of no more than 150 MPa. The 3.0 m top chord member GH is to be a tube: the data sheet gives safe compressive loads for a 3.0 m length of 18 kN (tube P, 424 mm²), 36 kN (tube Q, 537 mm²) and 70 kN (tube R, 688 mm²). Rods come in 12, 16 and 20 mm diameters. Choose the sizes.
**Tie BC.** \(F = 24.2\,\mathrm{kN} = 24\,200\,\mathrm{N}\) and \(150\,\mathrm{MPa} = 150\,\mathrm{N\,mm^{-2}}\).
\[A = \frac{F}{\sigma} = \frac{24\,231}{150} = 162\,\mathrm{mm^2}\] [M1] [A1]

A 12 mm rod has \(\pi \times 6^2 = 113\,\mathrm{mm^2}\), too small; a 16 mm rod has \(201\,\mathrm{mm^2}\). **Choose 16 mm.** [B1]

**Strut GH.** It carries 27.7 kN. Tube P (18 kN) fails; tube Q (36 kN) passes. **Choose tube Q.** [B1]

**Compare.** The strut carries 14% more force than the tie but needs \(537/162 = 3.3\) times as much metal as the tie needs. Its stress is only \(27\,700/537 = 52\,\mathrm{MPa}\). That is the price of compression. [B1]
:::

## Frames: when a member is bent

Not every structure of bars is a truss.

:::def Frame
A structure with at least one member that carries forces at three or more points, or a load between its ends, so that it bends as well as stretches or squashes.
:::

A stepladder, a trestle and the A-shaped legs of a swing are frames. You cannot solve them joint by joint, because the force in a bent member is not along it. Instead, take the frame apart and use all three equations on each member, as you did for pliers in [Statics](#eng.statics).

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Left: an A-frame with legs AC and BC pinned at the top C, a tie DE between them near the bottom and a 700 newton load on a step of leg AC. Right: leg BC alone, with the floor force 233 newtons up at B, the tie force 117 newtons to the left at E, and at C the pin force components 117 newtons to the right and 233 newtons down."><path class="ln" d="M8 208L148 208"/><path class="ln thin" d="M14 208l-6 7M32 208l-6 7M50 208l-6 7M68 208l-6 7M86 208l-6 7M104 208l-6 7M122 208l-6 7M140 208l-6 7"/><path class="ln sw3" d="M24 204L78 42"/><path class="ln sw3" d="M132 204L78 42"/><path class="c2 sw2" d="M42 150L114 150"/><path class="ln sw3" d="M48 96L64 96"/><circle class="fp s-ink sw1" cx="78" cy="42" r="3.5"/><circle class="fp s-ink sw1" cx="42" cy="150" r="3.5"/><circle class="fp s-ink sw1" cx="114" cy="150" r="3.5"/><path class="c1 sw2" d="M51 52L51 94" marker-end="url(#ahs)"/><text class="tl" x="46" y="68" text-anchor="end">700 N</text><text class="tl" x="24" y="228" text-anchor="middle">A</text><text class="tl" x="132" y="228" text-anchor="middle">B</text><text class="tl" x="78" y="33" text-anchor="middle">C</text><text class="tl" x="32" y="154" text-anchor="end">D</text><text class="tl" x="124" y="154">E</text><path class="ln sw3" d="M268 204L214 42"/><circle class="fp s-ink sw1" cx="214" cy="42" r="3.5"/><circle class="fp s-ink sw1" cx="250" cy="150" r="3.5"/><circle class="fp s-ink sw1" cx="268" cy="204" r="3.5"/><path class="c3 sw2" d="M268 254.7L268 208" marker-end="url(#ahs)"/><text class="tl" x="261" y="240" text-anchor="end">233 N</text><path class="c2 sw2" d="M246 150L208.7 150" marker-end="url(#ahs)"/><text class="tl" x="204" y="141" text-anchor="middle">117 N</text><path class="c1 sw2" d="M218 42L255.3 42" marker-end="url(#ahs)"/><text class="tl" x="260" y="39">117 N</text><path class="c1 sw2" d="M214 46L214 92.7" marker-end="url(#ahs)"/><text class="tl" x="207" y="88" text-anchor="end">233 N</text><text class="tl" x="278" y="202">B</text><text class="tl" x="208" y="33" text-anchor="end">C</text><text class="tl" x="259" y="150">E</text></svg><figcaption>An A-frame with a person on one leg, and the free-body diagram of the other leg, BC. Leg BC carries forces at three points, so it can be solved on its own.</figcaption></figure>
:::

:::eg An A-frame has feet A and B 1.2 m apart on a smooth floor and its apex C 1.8 m up. A tie DE joins the legs 0.6 m above the floor. A person weighing 700 N stands on a step on leg AC, 1.2 m up. Find the floor forces, the tension in the tie and the force in the pin at C.
**Whole frame.** The floor is smooth, so only vertical forces. The step is \(0.6 \times 1.2/1.8 = 0.4\,\mathrm{m}\) from A, horizontally.
\[R_B \times 1.2 = 700 \times 0.4\] [M1]
\(R_B = 233\,\mathrm{N}\) and \(R_A = 700 - 233 = 467\,\mathrm{N}\) [A1]

**Leg BC alone.** Forces: \(R_B\) at B, the tie tension \(T\) at E pulling towards D, and the pin at C.

**Moments about C.** \(R_B\) acts 0.6 m to the side; \(T\) acts \(1.8 - 0.6 = 1.2\,\mathrm{m}\) below.
\[T \times 1.2 = 233.3 \times 0.6\] [M1]
\(T = 117\,\mathrm{N}\) [A1]

**Pin at C on leg BC.** \(\sum F_x\): \(H_C = 117\,\mathrm{N}\) to the right. \(\sum F_y\): \(V_C = 233\,\mathrm{N}\) downwards. The pin force is \(261\,\mathrm{N}\). [A1]

**Check on leg AC.** It receives 233 N up and 117 N left from the pin. With \(R_A = 467\,\mathrm{N}\) up, the 700 N load down and the tie pulling 117 N towards E, both directions balance. [B1]
:::

:::story A truss is only as good as its joints
On 1 August 2007 the Interstate 35W bridge in Minneapolis, a steel deck truss over the Mississippi River, collapsed in the evening rush hour. Thirteen people died and 145 were injured. The US National Transportation Safety Board found the probable cause was inadequate load capacity from a design error in some **gusset plates**, the steel plates that join the members at a joint. Investigators said some were about half the thickness they should have been. Their weakness showed up under weight added to the bridge over the years, together with traffic and construction loads. Member forces are only half of a design: every joint must carry them too.
:::

:::exam Setting out a truss answer
- Show the reactions first, unless you solve from a free end.
- Keep the tension-positive convention, and write T or C after every value.
- Name the joint or the cut before its equations.
- For a section, say which side you kept and the point you took moments about.
- Mention zero-force members you spotted, with the joint that proves them.
:::

:::board
OCR A Level Design and Technology: Design Engineering (H404) covers triangulation in section 6.1, as a way of making structures resist forces. Calculating the force in each member, as here, is what a first-year engineering statics course adds.
:::

:::eg Spot the error: a 3-4-5 roof truss (span 8 m, apex 3 m up) carries 20 kN at its apex D. Find the force in the rafter AD.
A student wrote this answer.

Line 1: each support gives 10 kN

Line 2: at joint A, drawing \(F_{AD}\) pulling away: \(10 + 0.6F_{AD} = 0\), so \(F_{AD} = -16.7\,\mathrm{kN}\)

Line 3: the answer is negative, so I reverse it: \(F_{AD} = 16.7\,\mathrm{kN}\) **tension**

Lines 1 and 2 are correct [B1] [M1] [A1]. **Line 3 is wrong: a negative value means compression.** Reversing the arrow keeps the size 16.7 kN but changes it from a pull to a push, so it cannot be tension. The final statement earns [A0].

Correct: \(F_{AD} = 16.7\,\mathrm{kN}\) **compression** [A1]

Check: the two rafters must push up on the apex to hold up the 20 kN load, so they must be struts.
:::

:::try Practice
Q: Use the count to classify each truss, assuming the supports are a pin and a roller: (a) 7 joints, 11 members; (b) 5 joints, 8 members; (c) 4 joints, 4 members.
A: (a) \(11 + 3 = 14 = 2 \times 7\): determinate, if the members are well arranged. (b) \(8 + 3 = 11 > 10\): indeterminate, one spare member. (c) \(4 + 3 = 7 < 8\): a mechanism.
Q: A roof truss with a span of 10 m has two rafters at 30° to the horizontal joined by a horizontal tie, and carries 14 kN at its apex. Find the forces.
A: Each support gives 7 kN. At a support, \(7 + F_r \sin 30^\circ = 0\), so the rafters carry **14 kN compression**. The tie: \(F_t = 14\cos 30^\circ\), **12.1 kN tension**.
Q: No load acts at joint P, where two members meet at right angles. No load acts at joint Q, where two members are in line and a third leaves at 40°. At joint R two members are in line and a third is at right angles to them, and a 5 kN load acts along the line of the third. Which of the members described carry nothing?
A: At P both are zero. At Q the third member is zero. At R the third member is **not** zero: it carries the 5 kN load.
Q: A Warren truss spans 12 m with three 4 m panels, is 3 m deep and carries 9 kN at each of its two inner bottom joints. By one section through the middle panel, find the top chord, bottom chord and diagonal forces.
A: Each support gives 9 kN. Cut the middle panel. Moments about the top joint at 6 m: \(F_b \times 3 = 9 \times 6 - 9 \times 2\), so the bottom chord is **12 kN tension**. Moments about the bottom joint at 4 m: the top chord is **12 kN compression**. Vertically \(9 - 9 = 0\), so the diagonal carries **nothing**: there is no shear in the middle panel.
Q: A triangular truss has a horizontal tie AB 6 m long and apex C 4 m above its middle, with 24 kN down at C. A student's table reads: AC 15 kN C, BC 15 kN C, AB 9 kN C. Find the error.
A: The supports give 12 kN each. Each sloping member is 5 m long, so \(12/0.8 = 15\,\mathrm{kN}\) C is right. But AB is **9 kN tension**: the struts push the supports apart and AB holds them together. A bottom chord of a simply supported truss under downward loads is in tension.
Q: A simply supported truss spans 18 m and has a greatest bending moment of 162 kN m at mid-span. Estimate the chord force for depths of 1.5 m and 2.0 m.
A: \(F \approx M/h\): \(162/1.5 = 108\,\mathrm{kN}\) and \(162/2.0 = 81\,\mathrm{kN}\). The deeper truss needs less chord steel, but longer web members.
Q: A tie carries 32 kN and the working stress is 160 MPa. Which is the smallest of 12, 16 and 20 mm diameter rod that will do?
A: \(A = 32\,000/160 = 200\,\mathrm{mm^2}\). A 16 mm rod has \(\pi \times 8^2 = 201\,\mathrm{mm^2}\): just enough. **16 mm**.
Q: A steel footbridge can be built as a Pratt or a Howe truss with the same members' lengths. Which would you choose for downward deck loads, and why?
A: The Pratt. Its long diagonals are in tension, which steel carries well even when slender, and its struts are the shorter verticals, which resist buckling better.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State two assumptions of the pin-jointed model, and what they mean for the force in each member.
A: Any two of: joints are frictionless pins; loads act only at joints; members are straight; member weight is negligible or shared to joints. [B1] [B1]
Each member carries only a force along its length, tension or compression. [B1]
Q: [4 marks] ★ A wall bracket has a horizontal tie AC, 1.2 m long, from the wall to the tip C, and a strut from the wall 0.90 m below A up to C. A 4.5 kN load hangs at C. Find both forces.
A: The strut is \(\sqrt{1.2^2 + 0.9^2} = 1.5\,\mathrm{m}\) long, so \(\sin\theta = 0.6\). [B1]
Vertical at C: \(0.6F_s = 4.5\), so the strut carries **7.5 kN compression** [M1] [A1]
Horizontal: \(F_t = 7.5 \times 0.8 =\) **6.0 kN tension** [A1]
Q: [8 marks] ★★ A Pratt truss has four 3 m panels and is 4 m deep: bottom joints A, B, C, D, E; top joints F, G, H above B, C, D; end posts AF and HE; verticals BF, CG, DH; diagonals FC and HC. It carries 20 kN at each of B, C and D. Find the forces in AF, AB, BF, FC, FG and CG.
H: Each support gives 30 kN. The end post is the slope of a 3-4-5 triangle.
H: Do the joints in the order A, B, F, G.
A: Joint A: \(30 + 0.8F_{AF} = 0\), so AF **37.5 kN C** [M1] [A1], and AB \(= 0.6 \times 37.5 =\) **22.5 kN T** [A1]
Joint B: BF **20 kN T** [A1]
Joint F: \(0.8 \times 37.5 - 20 - 0.8F_{FC} = 0\), so FC **12.5 kN T** [M1] [A1]
\(F_{FG} = -(0.6 \times 37.5 + 0.6 \times 12.5)\), so FG **30 kN C** [A1]
Joint G: no vertical force to balance, so CG **0** [B1]
Q: [6 marks] ★★ A six-panel Pratt truss (2 m panels, 2.6 m deep) carries 10 kN at each inner bottom joint; each support gives 25 kN. Using one section in the third panel from the left, find the forces in the top chord, the diagonal and the bottom chord.
H: The third panel runs from x = 4 m to x = 6 m. The diagonal goes from the top at 4 m to the bottom at 6 m.
H: Take moments about each end of the diagonal in turn.
A: Loads left of the cut: 10 kN at 2 m and at 4 m. Moments about the bottom joint at 6 m:
\(F_t \times 2.6 = -(25 \times 6 - 10 \times 4 - 10 \times 2)\) [M1], so the top chord is **34.6 kN C** [A1]
Moments about the top joint at 4 m: \(F_b \times 2.6 = 25 \times 4 - 10 \times 2\) [M1], so the bottom chord is **30.8 kN T** [A1]
Vertical: \(25 - 20 - F_d \sin\theta = 0\) with \(\sin\theta = 2.6/3.28\) [M1], so the diagonal is **6.31 kN T** [A1]
Q: [7 marks] ★★ A roof truss has two rafters and a horizontal tie, span 12 m, apex 4.5 m above the tie, and carries 30 kN at the apex. The tie is a steel rod with a working stress of 150 MPa; rods are 12, 16 or 20 mm. The data sheet gives safe compressive loads of 14, 28 and 50 kN for three sections of the rafters' length. Choose both sizes.
H: Each rafter is 7.5 m long: a 3-4-5 triangle again.
H: Compression members are chosen from the safe load, not from the stress alone.
A: \(\sin\theta = 4.5/7.5 = 0.6\) [B1]
Rafter: \(15/0.6 = 25\,\mathrm{kN}\) compression [M1] [A1]
Tie: \(25 \times 0.8 = 20\,\mathrm{kN}\) tension [A1]
Tie area \(= 20\,000/150 = 133\,\mathrm{mm^2}\) [M1], so a 16 mm rod (201 mm²) [B1]
Rafters: the 28 kN section [B1]
Q: [8 marks] ★★★ The wall truss of the worked example now carries 8 kN at B and 8 kN at C. Find all the member forces and the horizontal force at each wall pin.
H: Start at joint C, then B, then D.
H: B now has a load, so BD is no longer a zero-force member.
A: Joint C: \(0.6F_{CD} = -8\), so CD **13.3 kN C**, and BC **10.7 kN T** [M1] [A1]
Joint B: BD **8 kN C** and AB **10.7 kN T** [A1]
Joint D, vertically: \(0.6F_{AD} = 13.33 \times 0.6 + 8\), so AD **26.7 kN T** [M1] [A1]
Horizontally: DE **32 kN C** [A1]
Each pin carries 32 kN horizontally: the wall pulls at A and pushes at E [B1]
Check: moments about E, \(1.5H = 8 \times 2 + 8 \times 4 = 48\), so \(H = 32\,\mathrm{kN}\) [B1]
Q: [9 marks] ★★★ A trestle has legs hinged at the top C, 2.4 m above a smooth floor, with feet 1.6 m apart and a tie 0.80 m above the floor. A 600 N load sits on leg AC, 1.6 m above the floor. Find the floor forces, the tie tension and the pin force at C.
H: Take moments about one foot for the whole trestle.
H: Then take the unloaded leg on its own, and take moments about C.
A: The load is \(0.8 \times 1.6/2.4 = 0.533\,\mathrm{m}\) from A horizontally [B1]
\(R_B \times 1.6 = 600 \times 0.533\) [M1], so \(R_B = 200\,\mathrm{N}\) [A1] and \(R_A = 400\,\mathrm{N}\) [A1]
Leg BC, moments about C: \(T \times 1.6 = 200 \times 0.80\) [M1], so \(T = 100\,\mathrm{N}\) [A1]
Pin on BC: \(H = 100\,\mathrm{N}\) and \(V = 200\,\mathrm{N}\) [M1] [A1]
so the pin force is \(224\,\mathrm{N}\) [A1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A triangular roof truss has a span \(2a\), rafters at \(\theta\) to the horizontal, and load \(P\) at the apex. Every member is sized to the same working stress \(\sigma\), so its volume is \(FL/\sigma\). (a) Show that the total volume is \(\dfrac{Pa}{\sigma}\left(\tan\theta + \dfrac{2}{\tan\theta}\right)\). (b) Find the angle that uses the least metal.
H: Find the rafter and tie forces in terms of \(P\) and \(\theta\), and their lengths in terms of \(a\) and \(\theta\).
H: Use \(1 + \tan^2\theta = 1/\cos^2\theta\) to tidy the sum. Then differentiate with respect to \(t = \tan\theta\).
A: (a) Rafter force \(\dfrac{P}{2\sin\theta}\), length \(\dfrac{a}{\cos\theta}\), and there are two. Tie force \(\dfrac{P}{2\tan\theta}\), length \(2a\). [B1] [B1]
\[V = \frac{Pa}{\sigma}\left(\frac{1}{\sin\theta\cos\theta} + \frac{1}{\tan\theta}\right)\] [M1]
Since \(\dfrac{1}{\sin\theta\cos\theta} = \tan\theta + \dfrac{1}{\tan\theta}\), the result follows. [A1]
(b) With \(t = \tan\theta\), \(\dfrac{\mathrm d}{\mathrm dt}\left(t + \dfrac{2}{t}\right) = 1 - \dfrac{2}{t^2} = 0\) [M1], so \(t = \sqrt2\) and \(\theta = 54.7^\circ\) [A1]
Real roofs are much flatter, because buckling punishes long rafters and a steep roof catches more wind. [B1]
Q: [6 marks] ★★★ In the wall truss of the worked example, a load \(P\) at C gives member forces in proportion to \(P\). Each tie can safely carry 40 kN and each strut 30 kN. Find the greatest \(P\). Then say what happens if ED alone is changed for a strut that can carry 60 kN.
H: Divide every force found for 10 kN by 10 to get the force per kilonewton of load.
H: Test each member against its own limit; the smallest allowed load wins.
A: Per kN of load: AD \(+1.67\), AB and BC \(+1.33\), CD \(-1.67\), ED \(-2.67\). [B1]
Ties: AD limits \(P\) to \(40/1.667 = 24\,\mathrm{kN}\) [M1]
Struts: ED limits \(P\) to \(30/2.667 = 11.25\,\mathrm{kN}\); CD allows 18 kN [M1]
So \(P_{\max} = 11.25\,\mathrm{kN}\), set by ED [A1]
With ED at 60 kN, ED allows 22.5 kN, so CD now governs [M1]: \(P_{\max} = 18\,\mathrm{kN}\) [A1]
:::

:::quiz
? Why does a member of a pin-jointed truss carry only a force along its length?
+ It has forces at its two ends only
- It is always made of steel
- The joints are welded rigidly
- The loads are spread along it
> With forces at just two points and no couple, the two must be equal, opposite and along the line joining them.

? In the sign convention of this chapter, a member force of −14 kN means
- a tie carrying 14 kN
- a member carrying no force
+ a strut carrying 14 kN
- a wrong answer to redo
> Negative means compression: the member pushes on its joints.

? A truss has 9 members, 6 joints and 3 reaction components. What can you say for certain?
- It is stiff and statically determinate
+ The count allows it to be determinate
- It has one redundant member
- It is a mechanism that can fold
> 9 + 3 = 12 = 2 × 6. The count is necessary but not sufficient: the arrangement still has to be checked.

? A joint with no load has two members in a straight line and a third at an angle. Which member is zero?
- Both of the members in line
- All three of the members
- None until the reactions are known
+ The third, angled member
> Only the odd member could have a part at right angles to the line, and nothing balances it.

? How many cut members with unknown forces can one section of a plane truss solve?
- Two
+ Three
- Four
- As many as the truss has
> Three equations of equilibrium for the free body give at most three unknowns.

? A truss is made deeper, with the same span and loads. What happens to the chord forces?
- They grow in proportion to the depth
- They stay the same size as before
+ They fall in inverse proportion
- They fall to zero at mid-span
> Chord force is about M/h, and M depends only on the loads and span.

? Which member of a Pratt truss under downward deck loads is normally a long slender tie?
- A top chord member
- An inner vertical
- An end post at a support
+ An inner diagonal
> In a Pratt truss the inner diagonals stretch and the inner verticals squash.

? Which of these needs the most cross-section for the same force and length?
+ A long strut in compression
- A long tie in tension
- A short tie in tension
- All need the same area
> A long strut can buckle long before its material yields, so it needs a larger, stiffer section.
:::

:::checklist What you can now do
- [ ] I can explain why triangles make a frame stiff and what the pin-jointed model assumes.
- [ ] I can find member forces by the method of joints, with tension positive.
- [ ] I can find chosen member forces by the method of sections.
- [ ] I can spot zero-force members by inspection.
- [ ] I can use \(m + r = 2j\) and recognise a mechanism or a redundant truss.
- [ ] I can choose a truss layout, say which members are ties and struts, and explain why struts need more metal.
- [ ] I can compare a truss with a solid beam: chords carry the bending, the web carries the shear.
:::

## Limits of the model

- Real joints are stiff, so members carry a little bending as well as axial force.
- Self-weight is shared to the joints; a long member also sags under it.
- Everything is in one plane. A real roof or bridge has several trusses braced to each other.
- Struts fail by buckling and joints can fail first; both need their own checks.

:::recap
- Triangulation makes a frame stiff. A truss is pin-jointed, loaded at joints, so each member is in pure tension (tie) or compression (strut).
- Count \(m + r = 2j\): fewer means a mechanism, more means redundant. Also check the arrangement.
- Joints: draw unknowns pulling away; negative is compression; work from a joint with two unknowns.
- Sections: cut at most three unknown members, and take moments where two of them cross.
- Zero force: two members not in line at an unloaded joint, or the odd one of three with two in line.
- Chords take the bending, \(F \approx M/h\); the web takes the shear.
- Pratt: long diagonals in tension. Struts need more metal than ties because they can buckle.
- Frames have bent members: take them apart and use all three equations.
:::

:::links
- practise: [Structures: trusses and frames](https://engineeringstatics.org/Chapter_06.html) · Engineering Statics · an open textbook chapter with interactive questions that mark themselves
- read: [Trusses](https://steelconstruction.info/topics/design/trusses/) · SteelConstruction.info · how real steel trusses are laid out in buildings
- explore: [Free truss calculator](https://skyciv.com/free-truss-calculator/) · SkyCiv · build your own truss and check your forces
- watch: [The Efficient Engineer](https://efficientengineer.com/topics/) · The Efficient Engineer · short animated videos on statics and trusses

Links checked 23 December 2026.
:::

Next: [Stress, strain and safety factors](#eng.stress)

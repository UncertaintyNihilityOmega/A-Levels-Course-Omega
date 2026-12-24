@chapter eng.statics
@title Statics: forces, moments and free-body diagrams
@level as
@paper First-year degree: statics · BTEC Unit 1 (B1) · H404 section 6.3
@time 7–9 hours
@summary Bridges, cranes and ladders stay put because every force and every turning effect on them cancels. You will isolate any object, draw all the forces on it, and use three equations to find the ones you do not know.

:::why
Before an engineer can choose a material or a size, they must know the forces. A bolt, a beam or a crane leg can only be checked once you know what is pushing and pulling on it. **Statics** gives you those forces. Almost everything in the structures and machines chapters starts with the drawing you learn here.
:::

## Before you start

You need forces and moments from [Forces, density and pressure](#phys.forces) and [Forces and equilibrium](#math.m.forces), components of a vector from [The engineer's maths toolkit](#eng.maths), and right-angled trigonometry. [Vectors](#math.p3.vectors) takes components into three dimensions, which this chapter does not need.

:::try Warm-up
Q: (#eng.units) Find the weight of a 75 kg person. Use \(g = 9.81\,\mathrm{m\,s^{-2}}\).
A: \(W = mg = 75 \times 9.81 = 736\,\mathrm{N}\).
Q: (#eng.maths) A 200 N force acts at 30° above the horizontal. Find its horizontal and vertical components.
A: \(200\cos 30^\circ = 173\,\mathrm{N}\) horizontally and \(200\sin 30^\circ = 100\,\mathrm{N}\) vertically.
Q: (#phys.forces) A 60 N force acts at right angles to a door, 0.25 m from the hinge. Find its moment about the hinge.
A: \(60 \times 0.25 = 15\,\mathrm{N\,m}\).
:::

## Equilibrium: the idea behind the chapter

Look at a shelf bracket, a parked car or a bridge. Nothing is speeding up and nothing is starting to spin. By Newton's laws this can only happen if the forces cancel and their turning effects cancel too. That one sentence is all the physics in this chapter. The skill is in finding the forces.

:::def Equilibrium
A body is in equilibrium when the resultant force on it is zero and the resultant moment on it, about any point, is zero. It then stays at rest, or keeps moving at a constant velocity without spinning faster or slower.
:::

:::def Statics
The branch of mechanics that deals with bodies in equilibrium: finding the forces and moments that hold them.
:::

:::def Rigid body
A body whose shape is taken not to change under load, so the distances between its points stay fixed. Real parts bend and stretch a little; in statics that is ignored when the forces are found.
:::

A single point where several forces meet needs only the forces to cancel. Try that first. The tool below adds up to four forces, each given as a size and a direction (degrees anticlockwise from the x-axis), and shows the resultant and the force that would balance it. Start with the three forces shown. Then make all three 100 N, at 0°, 120° and 240°.

:::html
<div class="widget" data-w="resultant" data-forces="120@20; 90@150; 100@260"></div>
:::

With the three equal forces at 120° to one another the resultant disappears: the point is in equilibrium. For the first set, the balancing force is the single extra force that would do the same job. On a real structure that balancing force comes from a support.

A body with a size, such as a beam, needs more. Two equal and opposite forces that do not share a line cancel as forces but still spin the body. So you need moments.

## Moments, by components

:::def Moment of a force
The turning effect of a force about a point: the size of the force times the perpendicular distance from the point to the line along which the force acts. Unit: N m or kN m.
:::

The line along which a force acts, extended both ways, is its **line of action**. Sliding a force along its own line of action changes neither the distance nor the moment.

When the force is at an angle, the perpendicular distance is often awkward to find. There is an easier way: split the force into components, find the moment of each, and add them.

:::key Moment of a force
\[M = F d\]
\(F\) is the force and \(d\) the **perpendicular** distance from the point to its line of action.

With components, for a point of application \(x\) to the right of and \(y\) above the point:
\[M = x F_y - y F_x \quad \text{(anticlockwise positive)}\]
State the direction in words: "19.8 N m anticlockwise about A".
:::

:::proof Why the moments of the components add up to the moment of the force
Put the point at the origin. The force \((F_x, F_y)\) acts at \((x, y)\) and makes angle \(\theta\) with the x-axis.

So \(F_x = F\cos\theta\) and \(F_y = F\sin\theta\).

The line of action has direction \((\cos\theta, \sin\theta)\).

The perpendicular distance from the origin to that line is \(d = x\sin\theta - y\cos\theta\), with a sign for the sense of turning.

So \(Fd = x(F\sin\theta) - y(F\cos\theta) = xF_y - yF_x\).
:::

:::eg A 250 N force acts at point B at 40° above the horizontal. B is 0.60 m to the right of A and 0.40 m above it. Find the moment of the force about A, and the perpendicular distance from A to its line of action.
**Components.** \(F_x = 250\cos 40^\circ = 191.5\,\mathrm{N}\) and \(F_y = 250\sin 40^\circ = 160.7\,\mathrm{N}\) [B1]

**Moments.** \(F_y\) tries to turn the body anticlockwise about A with arm 0.60 m. \(F_x\) tries to turn it clockwise with arm 0.40 m.
\[M = 160.7 \times 0.60 - 191.5 \times 0.40\] [M1]
\(M = 96.4 - 76.6 = 19.8\,\mathrm{N\,m}\) anticlockwise [A1]

**Perpendicular distance.** \(d = \dfrac{M}{F} = \dfrac{19.8}{250} = 0.0793\,\mathrm{m}\) [B1]

**Check.** \(d\) is small, so the line of action passes close to A. The figure shows it does. The distance \(AB = 0.72\,\mathrm{m}\) is the largest \(d\) could ever be, so 0.079 m is possible.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 260" role="img" aria-label="Point A and point B, 0.60 metres to the right of A and 0.40 metres above it. A 250 newton force acts at B at 40 degrees above the horizontal. Its components, F cos 40 to the right and F sin 40 up, are shown dashed. The dashed line of action passes just below and to the right of A, and d is the perpendicular distance from A to that line."><path class="ln-m thin dash" d="M234 84L64 226.6"/><path class="ln thin" d="M60 200L74.8 217.6"/><path class="c1 sw2" d="M234 84L295.3 32.6" marker-end="url(#ahs)"/><text class="tl" x="299.3" y="28.6">250 N</text><path class="c2 sw2 dash" d="M234 84L295.3 84" marker-end="url(#ahs)"/><path class="c2 sw2 dash" d="M234 84L234 32.6" marker-end="url(#ahs)"/><text class="tl" x="268" y="102">F cos 40°</text><text class="tl" x="228" y="36.6" text-anchor="end">F sin 40°</text><circle class="fi" cx="60" cy="200" r="4"/><circle class="fi" cx="234" cy="84" r="4"/><text class="tl" x="52" y="204" text-anchor="end">A</text><text class="tl" x="228" y="77" text-anchor="end">B</text><text class="tl" x="61.4" y="220.8" text-anchor="end">d</text><path class="ln-m thin" d="M60 232L234 232"/><path class="ln-m thin" d="M60 227L60 237"/><path class="ln-m thin" d="M234 227L234 237"/><text class="tl" x="147" y="247" text-anchor="middle">0.60 m</text><path class="ln-m thin dot" d="M60 212L60 232"/><path class="ln-m thin dot" d="M234 92L234 200"/><text class="tl" x="242" y="154">0.40 m</text></svg><figcaption>The moment of the 250 N force about A, found two ways: force times the perpendicular distance d, or the moments of its two components.</figcaption></figure>
:::

:::warn The distance is not the length of the bar
The arm in \(M = Fd\) is measured at right angles to the force, not along the object. A 100 N force pulling straight along a 2 m bar, towards or away from the pivot, has no moment at all.
:::

## Couples

Turn a tap or a steering wheel with two hands. You push one side and pull the other with equal forces. The wheel turns but is not pushed anywhere.

:::def Couple
A pair of forces that are equal in size, opposite in direction and not along the same line. Its resultant force is zero, and its moment is \(Fd\), where \(d\) is the perpendicular distance between the two lines of action.
:::

A couple has a special property: **its moment is the same about every point**. So you may draw it anywhere on a rigid body, as a curved arrow labelled with its size. A motor shaft delivers a couple; we usually call it a torque.

:::proof Why a couple has the same moment about every point
Take forces \(F\) up at \(x = d\) and \(F\) down at \(x = 0\).

About a point at \(x = p\), the upward force has moment \(F(d - p)\) anticlockwise.

The downward force is at distance \(p\) to the left of the point, so it has moment \(Fp\) anticlockwise.

The total is \(F(d - p) + Fp = Fd\).

The position \(p\) has cancelled, so the point does not matter.
:::

For example, two forces of 150 N on the arms of a tap wrench, 0.24 m apart, make a couple of \(150 \times 0.24 = 36\,\mathrm{N\,m}\).

### Moving a force

Sliding a force along its line of action is free. Moving it **sideways** to a new line is not: you must add a couple to keep the same turning effect.

:::key Moving a force to another point
A force \(F\) may be moved to a parallel line a distance \(d\) away if you add a couple of size \(Fd\), turning the way the original force turned about the new point.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 300" role="img" aria-label="Three stages. First: a bar with point A at the left and a downward force F at point B, a distance d to the right. Second: two equal and opposite forces F are added at A, drawn dashed. Third: the force F now acts downward at A, together with a clockwise couple of size F times d."><path class="ln thick" d="M80 48L260 48"/><circle class="fi" cx="80" cy="48" r="4"/><circle class="fi" cx="260" cy="48" r="4"/><path class="ln thick" d="M80 158L260 158"/><circle class="fi" cx="80" cy="158" r="4"/><circle class="fi" cx="260" cy="158" r="4"/><path class="ln thick" d="M80 250L260 250"/><circle class="fi" cx="80" cy="250" r="4"/><circle class="fi" cx="260" cy="250" r="4"/><path class="c1 sw2" d="M260 9L260 45" marker-end="url(#ahs)"/><text class="tl" x="270" y="26">F</text><text class="tl" x="68" y="53" text-anchor="end">A</text><text class="tl" x="272" y="53">B</text><path class="ln-m thin" d="M80 66L260 66"/><path class="ln-m thin" d="M80 61L80 71"/><path class="ln-m thin" d="M260 61L260 71"/><text class="tl" x="170" y="81" text-anchor="middle">d</text><path class="c1 sw2" d="M260 119L260 155" marker-end="url(#ahs)"/><text class="tl" x="270" y="136">F</text><path class="c2 sw2 dash" d="M80 197L80 161" marker-end="url(#ahs)"/><path class="c2 sw2 dash" d="M80 119L80 155" marker-end="url(#ahs)"/><text class="tl" x="70" y="136" text-anchor="end">F</text><text class="tl" x="70" y="188" text-anchor="end">F</text><path class="c1 sw2" d="M80 211L80 247" marker-end="url(#ahs)"/><text class="tl" x="70" y="228" text-anchor="end">F</text><path class="c2 sw2" d="M80 228A22 22 0 0 1 80 272" marker-end="url(#ahs)"/><text class="tl" x="110" y="276">couple Fd</text><text class="ts" x="170" y="118" text-anchor="middle">add a pair at A</text><text class="ts" x="170" y="212" text-anchor="middle">regroup</text></svg><figcaption>Moving a force. Add two equal and opposite forces at A (dashed); they change nothing. The force at B and the upward force at A are then a couple, leaving the same force at A plus a couple Fd.</figcaption></figure>
:::

:::eg A lever 0.35 m long sticks out to the right of a shaft. A 400 N force pushes straight down on its end. What force and couple act on the shaft's centre?
**Move the force** 0.35 m to the shaft: the same 400 N downwards, now through the centre. [B1]

**Add the couple** \(Fd = 400 \times 0.35 = 140\,\mathrm{N\,m}\) [M1]
clockwise, because a downward force to the right of the centre turns it clockwise. [A1]

**Why it matters.** The shaft's bearings must hold 400 N, and the shaft itself must carry a torque of 140 N m. They are two different design jobs, and this step separates them.
:::

Do this with every force on a body and add up. In a plane you end with one force at your chosen point and one couple. In three dimensions you can go one step further: to a single force and a couple about the force's own line, like the push and twist of a screwdriver. That pair is called a **wrench**. In a plane you never need it, because a force and a couple can always be replaced by a single force on another line (or by the couple alone, if the force is zero).

## The free-body diagram

This is the most important skill in the chapter, and perhaps in all of mechanics. Most wrong answers in statics come from a wrong or missing drawing, not from wrong algebra.

:::def Free-body diagram (FBD)
A drawing of one body on its own, cut free from everything that touches it, showing every external force and couple that acts **on** it, with its weight, its key dimensions and the axes.
:::

:::steps
1. **Choose the body.** Say what is inside your boundary: the whole crane, or just its boom (the long arm that carries the load).
2. **Draw it alone**, as a simple outline or line.
3. **Go round the boundary.** Everywhere you cut a contact (a pin, a floor, a rope), draw the force that the removed thing put on your body.
4. **Add the weight** at the centre of gravity, unless the question says the body is light.
5. **Add dimensions, angles and axes.** Give each unknown force a letter and a direction. If you guess the direction wrongly, the answer comes out negative: it simply points the other way.
:::

Forces that act between two parts **inside** your boundary are not drawn: they come in equal and opposite pairs and cancel. Forces that your body puts **on** other things are not drawn either: they belong on the other thing's diagram.

### What each support can do

A support can push or turn your body only in the directions in which it stops it moving. That rule gives every row of this table.

| Support | What it stops | What it gives |
|---|---|---|
| Roller | movement into or away from the surface | one force, at right angles to the surface |
| Pin (hinge) | movement in any direction | two forces, \(H\) and \(V\) |
| Fixed (built in) | movement and turning | two forces and a moment |
| Cable or rope | stretching | one tension along the cable, pulling only |
| Smooth surface | sinking into it | one normal force, pushing only |
| Rough surface | sinking and sliding | a normal force \(N\) and friction \(F\) |

:::html
<figure class="fig small"><svg viewBox="0 0 340 476" role="img" aria-label="Table of six supports. Roller: one force at right angles to the surface. Pin: two forces, H and V. Fixed support: two forces H and V and a moment M. Cable: one tension T along the cable. Smooth surface: one normal force N. Rough surface: normal force N and friction F."><text class="tl tb" x="8" y="18">Roller</text><text class="ts" x="332" y="18" text-anchor="end">1 unknown</text><path class="ln thick" d="M40 46L120 46"/><circle class="f2 s-ink sw1" cx="52" cy="52.5" r="6"/><path class="ln thin" d="M39 59L65 59"/><path class="ln thick" d="M200 46L280 46"/><path class="c1 sw2" d="M212 76L212 49" marker-end="url(#ahs)"/><text class="tl" x="222" y="70">R</text><text class="tl tb" x="8" y="96">Pin</text><text class="ts" x="332" y="96" text-anchor="end">2 unknowns</text><path class="ln thick" d="M52 124L120 124"/><path class="f2 s-ink sw1" d="M52 124L44 137L60 137Z"/><path class="ln thin" d="M39 137L65 137"/><path class="ln thick" d="M204 124L280 124"/><path class="c1 sw2" d="M171 124L201 124" marker-end="url(#ahs)"/><path class="c1 sw2" d="M204 154L204 127" marker-end="url(#ahs)"/><text class="tl" x="178" y="117" text-anchor="middle">H</text><text class="tl" x="214" y="148">V</text><text class="tl tb" x="8" y="174">Fixed (built in)</text><text class="ts" x="332" y="174" text-anchor="end">3 unknowns</text><path class="ln thick" d="M46 184L46 220"/><path class="ln thin" d="M46 186l-7 6M46 195l-7 6M46 204l-7 6M46 213l-7 6"/><path class="ln thick" d="M46 202L120 202"/><path class="ln thick" d="M208 202L280 202"/><path class="c1 sw2" d="M175 202L205 202" marker-end="url(#ahs)"/><path class="c1 sw2" d="M208 232L208 205" marker-end="url(#ahs)"/><path class="c2 sw2" d="M222 219A19 19 0 0 0 222 185" marker-end="url(#ahs)"/><text class="tl" x="248" y="193" text-anchor="middle">M</text><text class="tl" x="181" y="195" text-anchor="middle">H</text><text class="tl" x="198" y="226" text-anchor="end">V</text><text class="tl tb" x="8" y="252">Cable</text><text class="ts" x="332" y="252" text-anchor="end">1 unknown</text><path class="ln" d="M58 254L98 254"/><path class="ln thin" d="M64 254l-6 -7M73 254l-6 -7M82 254l-6 -7M91 254l-6 -7"/><path class="ln" d="M74 254L74 280"/><path class="ln thick" d="M74 280L120 280"/><path class="ln thick" d="M212 280L280 280"/><path class="c1 sw2" d="M212 278L212 250" marker-end="url(#ahs)"/><text class="tl" x="222" y="266">T</text><text class="tl tb" x="8" y="330">Smooth surface</text><text class="ts" x="332" y="330" text-anchor="end">1 unknown</text><path class="ln" d="M40 366L120 366"/><path class="ln thin" d="M46 366l-6 7M55 366l-6 7M64 366l-6 7M73 366l-6 7M82 366l-6 7M91 366l-6 7M100 366l-6 7M109 366l-6 7M118 366l-6 7"/><path class="fm s-ink sw1" d="M62 342L98 342L98 366L62 366Z"/><path class="fm s-ink sw1" d="M222 342L258 342L258 366L222 366Z"/><path class="c1 sw2" d="M240 391L240 367" marker-end="url(#ahs)"/><text class="tl" x="250" y="385">N</text><text class="tl tb" x="8" y="408">Rough surface</text><text class="ts" x="332" y="408" text-anchor="end">2 unknowns</text><path class="ln" d="M40 444L120 444"/><path class="ln thin" d="M46 444l-6 7M55 444l-6 7M64 444l-6 7M73 444l-6 7M82 444l-6 7M91 444l-6 7M100 444l-6 7M109 444l-6 7M118 444l-6 7"/><path class="fm s-ink sw1" d="M62 420L98 420L98 444L62 444Z"/><path class="ln-m sw2" d="M30 432L58 432" marker-end="url(#ahs)"/><text class="ts" x="30" y="424">push</text><path class="fm s-ink sw1" d="M222 420L258 420L258 444L222 444Z"/><path class="c1 sw2" d="M240 469L240 445" marker-end="url(#ahs)"/><text class="tl" x="250" y="463">N</text><path class="c2 sw2" d="M256 444L226 444" marker-end="url(#ahs)"/><text class="tl" x="208" y="451" text-anchor="middle">F</text></svg><figcaption>The common supports, and the forces each one can put on the body. Count the arrows: that is the number of unknowns the support brings.</figcaption></figure>
:::

## The three equations

For a body in a plane, equilibrium gives three independent equations.

:::formula Equations of equilibrium in a plane
\[\sum F_x = 0 \qquad \sum F_y = 0 \qquad \sum M = 0\]
The sum of the force components in two directions at right angles is zero, and the sum of the moments about **any one point** is zero (couples included). Anticlockwise moments are positive.
:::

Three equations can find three unknowns. You may choose other sets if they are easier: two moment equations and one force equation (the two points must not lie on a line at right angles to the force direction), or three moment equations about three points that are not in one straight line. A fourth equation never gives anything new, but it makes an excellent check.

:::steps
1. Draw the free-body diagram.
2. Count the unknowns. Three or fewer, and you can go on.
3. Take moments about the point where the most unknown forces cross: those forces then drop out.
4. Use \(\sum F_x = 0\) and \(\sum F_y = 0\) for the rest.
5. Check with a moment equation about a **different** point.
:::

## A worked bracket

A wall bracket is a horizontal arm AB, 1.2 m long, pinned to the wall at A. A straight tie (a rod or wire) runs from B up to the wall, making 35° with the arm. This arrangement appears as shop signs, balconies, shelf supports and crane arms.

:::html
<figure class="fig small"><svg viewBox="0 0 340 456" role="img" aria-label="Top: a horizontal arm AB, 1.2 metres long, pinned to a wall at A, with a tie from B up to the wall at 35 degrees and a 2.0 kilonewton load hanging 0.9 metres from A. Bottom: free-body diagram of the arm: tension 2.96 kilonewtons along the tie at B, wall forces 2.43 kilonewtons to the right and 0.70 upwards at A, the 2.0 kilonewton load and the 0.40 kilonewton weight of the arm downwards."><text class="tl tb" x="8" y="16">(a) the bracket</text><path class="ln thick" d="M50 30L50 220"/><path class="ln thin" d="M50 32l-7 6M50 41l-7 6M50 50l-7 6M50 59l-7 6M50 68l-7 6M50 77l-7 6M50 86l-7 6M50 95l-7 6M50 104l-7 6M50 113l-7 6M50 122l-7 6M50 131l-7 6M50 140l-7 6M50 149l-7 6M50 158l-7 6M50 167l-7 6M50 176l-7 6M50 185l-7 6M50 194l-7 6M50 203l-7 6M50 212l-7 6"/><path class="ln thick" d="M60 196L276 196"/><path class="c2 sw2" d="M276 196L60 44.8"/><circle class="fp s-ink sw1" cx="60" cy="196" r="4"/><circle class="fp s-ink sw1" cx="276" cy="196" r="4"/><circle class="fp s-ink sw1" cx="60" cy="44.8" r="4"/><path class="ln thin" d="M222 196L222 210"/><path class="fm s-ink sw1" d="M210 210L234 210L234 230L210 230Z"/><text class="tl" x="240" y="226">2.0 kN</text><text class="tl" x="68" y="214">A</text><text class="tl" x="284" y="201">B</text><text class="tl" x="72" y="39.8">C</text><text class="tl" x="180" y="120">tie</text><path class="ln thin" d="M240 196A36 36 0 0 1 246.5 175.4"/><text class="tl" x="232" y="188" text-anchor="end">35°</text><text class="tl tb" x="8" y="246">(b) free-body diagram of the arm</text><path class="ln thick" d="M100 352L316 352"/><path class="c1 sw2" d="M316 352L233.5 294.2" marker-end="url(#ahs)"/><text class="tl" x="239.5" y="286.2">T = 2.96 kN</text><path class="c3 sw2" d="M14.5 352L97 352" marker-end="url(#ahs)"/><text class="tl" x="55.7" y="343" text-anchor="middle">H = 2.43 kN</text><path class="c3 sw2" d="M100 378.8L100 355" marker-end="url(#ahs)"/><text class="tl" x="92" y="374" text-anchor="end">V = 0.70 kN</text><path class="c1 sw2" d="M208 354L208 367.6" marker-end="url(#ahs)"/><text class="tl" x="208" y="382" text-anchor="middle">0.40 kN</text><path class="c1 sw2" d="M262 354L262 422" marker-end="url(#ahs)"/><text class="tl" x="270" y="418">2.0 kN</text><text class="tl" x="98" y="326" text-anchor="middle">A</text><text class="tl" x="326" y="357">B</text><path class="ln thin" d="M276 352A40 40 0 0 1 283.2 329.1"/><text class="tl" x="268" y="344" text-anchor="end">35°</text><path class="ln-m thin" d="M100 434L208 434"/><path class="ln-m thin" d="M100 429L100 439"/><path class="ln-m thin" d="M208 429L208 439"/><text class="tl" x="154" y="449" text-anchor="middle">0.60 m</text><path class="ln-m thin" d="M208 434L262 434"/><path class="ln-m thin" d="M262 429L262 439"/><text class="tl" x="235" y="449" text-anchor="middle">0.30 m</text><path class="ln-m thin" d="M262 434L316 434"/><path class="ln-m thin" d="M316 429L316 439"/><text class="tl" x="289" y="449" text-anchor="middle">0.30 m</text></svg><figcaption>Above: the bracket as built. Below: the free-body diagram of the arm AB alone, with every force drawn to the same scale.</figcaption></figure>
:::

:::eg The arm weighs 0.40 kN (at its middle) and carries 2.0 kN hanging 0.90 m from A. Find the tension in the tie and the force of the pin at A.
**Free body: the arm.** Cut the pin at A and the tie at B. The pin gives \(H\) and \(V\). The tie can only pull, along its own length, so it gives one unknown \(T\). That is three unknowns. [B1]

**Moments about A.** \(H\) and \(V\) pass through A and drop out. Only the vertical part of \(T\) has a moment about A, because its horizontal part points straight through A.
\[T\sin 35^\circ \times 1.2 = 2.0 \times 0.90 + 0.40 \times 0.60\] [M1]
\(T = \dfrac{2.04}{1.2\sin 35^\circ} = 2.96\,\mathrm{kN}\) [A1]

**Horizontal forces.** \(H = T\cos 35^\circ = 2.43\,\mathrm{kN}\), to the right (away from the wall). [B1]

**Vertical forces.** \(V + T\sin 35^\circ = 2.0 + 0.40\) [M1]
so \(V = 2.4 - 1.70 = 0.70\,\mathrm{kN}\), upwards. [A1]

**Pin force.** \(R_A = \sqrt{2.43^2 + 0.70^2} = 2.53\,\mathrm{kN}\) at 16.1° above the horizontal. [B1]

**Check with moments about B.** \(V \times 1.2 = 2.0 \times 0.30 + 0.40 \times 0.60\) gives \(V = 0.70\,\mathrm{kN}\), as before.

**Look at the answer.** The tie tension is larger than the whole load. A shallow tie needs a large tension to give a modest upward part, and the wall pin must resist the matching horizontal push.
:::

:::warn A pin force is rarely vertical
A common slip is to draw the reaction at a pin straight up. The pin here pushes mostly **sideways**. Draw two components, \(H\) and \(V\), and let the equations tell you their sizes.
:::

Now a design decision. The arm is meant to carry the 2.0 kN load anywhere along it, so the tie must be chosen for the worst position.

:::eg A supplier offers three wire ropes for the tie, with safe working loads of 3 kN, 5 kN and 8 kN. The 2.0 kN load may hang anywhere along the arm. Which rope should you choose?
**Worst position.** The tie tension comes from the moment about A, \(T\sin 35^\circ \times 1.2 = 2.0x + 0.24\), which grows with \(x\). The worst place is the end B, \(x = 1.2\,\mathrm{m}\). [B1]

\[T = \frac{2.0 \times 1.2 + 0.24}{1.2 \sin 35^\circ} = 3.84\,\mathrm{kN}\] [M1] [A1]

**Decision.** The 3 kN rope would pass if the load stayed at 0.90 m (2.96 kN), but fails with the load at the end. Choose the 5 kN rope. [B1]

**Check.** The answer grows from \(0.24/(1.2\sin 35^\circ) = 0.35\,\mathrm{kN}\) with the load at the wall (only the arm's weight) to 3.84 kN at the end. Both ends of the range make sense.
:::

## Two-force and three-force members

Some members can be solved by looking at them, before any algebra.

:::def Two-force member
A body with forces at only two points and no couple (its weight neglected). The two forces must be equal, opposite and along the straight line joining the two points.
:::

Why? If there were two forces on different lines, they would leave a resultant force or a couple, and the body could not be in equilibrium. The tie in the bracket is a two-force member: that is why its force lies along it. A curved link with a pin at each end is also a two-force member, and its force acts along the straight line between the pins, not along the curve.

:::def Three-force member
A body with forces at only three points and no couple. For equilibrium the three lines of action must meet at one point (or all be parallel).
:::

The reason: take moments about the point where two of the lines cross. Those two forces have no moment there, so the third must have none either. So its line passes through the same point.

This gives you the direction of an unknown pin force without any equations. Take the bracket again and ignore the arm's own weight. The lines of the tie and of the load meet at P, so the pin force at A must point through P.

:::html
<figure class="fig small"><svg viewBox="0 0 340 290" role="img" aria-label="The bracket arm with its own weight ignored. The line of the tie, the line of the 2 kilonewton load and the line of the pin force at A, all dashed, meet at one point P above the arm. Below, the load, the tie tension and the pin force are drawn nose to tail and form a closed triangle."><path class="ln thick" d="M40 100L268 100"/><path class="ln-m thin dash" d="M268 100L173.3 33.7"/><path class="ln-m thin dash" d="M211 20.1L211 100"/><path class="ln-m thin dash" d="M40 100L255.8 49.6"/><path class="c1 sw2" d="M268 100L220.9 67" marker-end="url(#ahs)"/><path class="c3 sw2" d="M40 100L87.1 89" marker-end="url(#ahs)"/><path class="c1 sw2" d="M211 102L211 146" marker-end="url(#ahs)"/><circle class="fi" cx="211" cy="60.1" r="4"/><text class="tl" x="202" y="78.1" text-anchor="end">P</text><text class="tl" x="226" y="92" text-anchor="end">T</text><text class="tl" x="74" y="117" text-anchor="middle">R</text><text class="tl" x="219" y="134">W</text><text class="tl" x="31" y="105" text-anchor="end">A</text><text class="tl" x="277" y="105">B</text><path class="c1 sw2" d="M214 188L214 260" marker-end="url(#ahs)"/><path class="c1 sw2" d="M214 260L136.9 206" marker-end="url(#ahs)"/><path class="c3 sw2" d="M136.9 206L214 188" marker-end="url(#ahs)"/><text class="tl" x="222" y="228">W = 2.00 kN</text><text class="tl" x="160.9" y="258" text-anchor="end">T = 2.62 kN</text><text class="tl" x="167.4" y="189" text-anchor="end">R = 2.20 kN</text></svg><figcaption>Three forces in equilibrium: their lines of action meet at one point P, and the three arrows placed nose to tail close into a triangle.</figcaption></figure>
:::

The point P is directly above the load, \(0.30\tan 35^\circ = 0.210\,\mathrm{m}\) above the arm. So the pin force makes \(\tan^{-1}(0.210/0.90) = 13.1^\circ\) with the horizontal. Three forces that add to zero form a closed triangle, so you can then find their sizes by drawing to scale or with the sine rule.

The angles of the triangle come from the directions. The tie is at \(35^\circ\) to the horizontal, so it makes \(55^\circ\) with the vertical line of the weight. The pin force makes \(90^\circ - 13.1^\circ = 76.9^\circ\) with that line. The third angle, between \(T\) and \(R_A\), is \(180^\circ - 55^\circ - 76.9^\circ = 48.1^\circ\).

In the sine rule each side goes with the angle opposite it:
\[\frac{2.00}{\sin 48.1^\circ} = \frac{T}{\sin 76.9^\circ} = \frac{R_A}{\sin 55^\circ}\]
This gives \(T = 2.62\,\mathrm{kN}\) and \(R_A = 2.20\,\mathrm{kN}\).

:::tip Two-force members first
Before writing any equation, look for two-force members. Each one tells you the direction of a force for free, and that removes an unknown.
:::

## Two bodies: taking a machine apart

A machine with several parts is solved one part at a time. Draw each part's free-body diagram separately. Where two parts touch, Newton's third law says the forces are equal and opposite: draw them that way, and use the same letter.

:::html
<figure class="fig small"><svg viewBox="0 0 340 296" role="img" aria-label="Top: pliers with two crossing halves joined by a pin, gripping a nut while a hand squeezes the handles. Bottom: the free-body diagram of one half: hand force 80 newtons down at the end of the handle, 120 millimetres from the pin; the nut pushes down with 384 newtons 25 millimetres from the pin; the pin pushes up with 464 newtons."><text class="tl tb" x="8" y="16">(a) the whole tool</text><path class="c2 sw3" d="M48 42L228 62"/><path class="c2 sw3" d="M228 62L265.5 74"/><path class="ln sw3" d="M48 82L228 62"/><path class="ln sw3" d="M228 62L265.5 50"/><circle class="fm s-ink sw1" cx="265.5" cy="62" r="9"/><circle class="fp s-ink sw1" cx="228" cy="62" r="4.5"/><path class="c1 sw2" d="M54 22L54 38" marker-end="url(#ahs)"/><path class="c1 sw2" d="M54 102L54 86" marker-end="url(#ahs)"/><text class="ts" x="62" y="32">squeeze</text><text class="ts" x="228" y="90" text-anchor="middle">pin</text><text class="ts" x="279.5" y="66">nut</text><text class="tl tb" x="8" y="124">(b) one half alone</text><path class="c2 sw3" d="M48 162L228 170"/><path class="c2 sw3" d="M228 170L265.5 178"/><path class="c1 sw2" d="M48 143L48 159" marker-end="url(#ahs)"/><text class="tl" x="56" y="152">P = 80 N</text><path class="c1 sw2" d="M265.5 180L265.5 256.8" marker-end="url(#ahs)"/><text class="tl" x="272.5" y="250">Q = 384 N</text><path class="c3 sw2" d="M228 264.8L228 172" marker-end="url(#ahs)"/><text class="tl" x="220" y="266" text-anchor="end">pin 464 N</text><circle class="fp s-ink sw1" cx="228" cy="170" r="4.5"/><path class="ln-m thin" d="M48 272L228 272"/><path class="ln-m thin" d="M48 267L48 277"/><path class="ln-m thin" d="M228 267L228 277"/><text class="tl" x="138" y="287" text-anchor="middle">120 mm</text><path class="ln-m thin" d="M228 272L265.5 272"/><path class="ln-m thin" d="M265.5 267L265.5 277"/><text class="tl" x="273.5" y="276">25 mm</text></svg><figcaption>Taking the pliers apart. One half feels the hand force P, the push Q of the nut, and the force of the pin, which is larger than either.</figcaption></figure>
:::

:::eg A hand squeezes each handle of a pair of pliers with 80 N, 120 mm from the pin. The jaws grip a nut 25 mm from the pin. Find the grip force on the nut and the force in the pin.
**Choose one half** of the tool as the free body. Three forces act on it: the hand \(P = 80\,\mathrm{N}\), the nut's push \(Q\), and the pin. [B1]

**Moments about the pin** (the pin force drops out):
\[Q \times 25 = 80 \times 120\] [M1]
\(Q = 384\,\mathrm{N}\) [A1]

**Vertical forces.** On this half, \(P\) and \(Q\) both act downwards, so the pin pushes up with \(80 + 384 = 464\,\mathrm{N}\). [B1]

**Check and decide.** The tool multiplies your force by \(\dfrac{120}{25} = 4.8\). The pin carries the largest force of all, so it is the part to size carefully, which you will do with shear stress in [Stress, strain and safety factors](#eng.stress).
:::

## A crane: does it tip?

A mobile crane lifts at a long reach. Its own weight and a heavy **counterweight** at the back hold it down, and it stands on **outriggers**, legs that widen its base. It tips about the outrigger on the load side when the other outrigger lifts off the ground, that is, when the force under the other one reaches zero.

:::html
<figure class="fig small"><svg viewBox="0 0 340 602" role="img" aria-label="Top: a truck crane standing on two outriggers 5 metres apart, with a counterweight behind, a boom rising to the right and a load hanging 10 metres from the centre. Bottom: the free-body diagram: weights of 60 kilonewtons at 3.5 metres behind the centre, 180 kilonewtons at the centre, 20 kilonewtons at 3 metres and 50 kilonewtons at 10 metres ahead, and ground forces of 85 and 225 kilonewtons upwards under the outriggers."><text class="tl tb" x="8" y="16">(a) the crane</text><path class="ln" d="M8 220L332 220"/><path class="ln thin" d="M14 220l-6 7M32 220l-6 7M50 220l-6 7M68 220l-6 7M86 220l-6 7M104 220l-6 7M122 220l-6 7M140 220l-6 7M158 220l-6 7M176 220l-6 7M194 220l-6 7M212 220l-6 7M230 220l-6 7M248 220l-6 7M266 220l-6 7M284 220l-6 7M302 220l-6 7M320 220l-6 7"/><path class="fm s-ink sw1" d="M29.2 160L160.3 160L160.3 190L29.2 190Z"/><path class="f2 s-ink sw1" d="M7.7 144L37.8 144L37.8 160L7.7 160Z"/><circle class="fm2 s-ink sw1" cx="70" cy="196" r="12"/><circle class="fm2 s-ink sw1" cx="126" cy="196" r="12"/><path class="ln sw3" d="M44.2 190L44.2 215"/><path class="ln sw3" d="M33.2 216L55.2 216"/><path class="ln sw3" d="M151.8 190L151.8 215"/><path class="ln sw3" d="M140.8 216L162.8 216"/><path class="c2 sw3" d="M98 160L313 44"/><path class="ln thin" d="M313 44L313 140"/><path class="f1 s-ink sw1" d="M302 140L324 140L324 162L302 162Z"/><text class="ts" x="8" y="134">counterweight</text><text class="tl" x="221" y="80" text-anchor="end">boom</text><text class="tl" x="299" y="176" text-anchor="end">load</text><text class="ts" x="159.8" y="208">outrigger</text><g transform="translate(0 30)"><text class="tl tb" x="8" y="252">(b) free-body diagram</text><path class="ln-m thin dash" d="M29.2 348L160.3 348L160.3 378L29.2 378Z"/><path class="ln-m thin dash" d="M98 348L313 232"/><path class="c1 sw2" d="M22.8 340L22.8 370" marker-end="url(#ahs)"/><text class="tl" x="22.8" y="334" text-anchor="middle">60 kN</text><path class="c1 sw2" d="M98 363L98 453" marker-end="url(#ahs)"/><text class="tl" x="105" y="442">180 kN</text><path class="c1 sw2" d="M162.5 313L162.5 323" marker-end="url(#ahs)"/><text class="tl" x="169.5" y="323">20 kN at 3 m</text><path class="c1 sw2" d="M313 232L313 257" marker-end="url(#ahs)"/><text class="tl" x="313" y="271" text-anchor="middle">50 kN</text><path class="c3 sw2" d="M44.2 422.5L44.2 380" marker-end="url(#ahs)"/><text class="tl" x="37.2" y="416" text-anchor="end">85 kN</text><path class="c3 sw2" d="M151.8 492.5L151.8 380" marker-end="url(#ahs)"/><text class="tl" x="158.8" y="464">225 kN</text><path class="ln-m thin" d="M44.2 514L98 514"/><path class="ln-m thin" d="M44.2 509L44.2 519"/><path class="ln-m thin" d="M98 509L98 519"/><text class="tl" x="71.1" y="529" text-anchor="middle">2.5 m</text><path class="ln-m thin" d="M98 514L151.8 514"/><path class="ln-m thin" d="M151.8 509L151.8 519"/><text class="tl" x="124.9" y="529" text-anchor="middle">2.5 m</text><path class="ln-m thin" d="M22.8 548L98 548"/><path class="ln-m thin" d="M22.8 543L22.8 553"/><path class="ln-m thin" d="M98 543L98 553"/><text class="tl" x="60.4" y="563" text-anchor="middle">3.5 m</text><path class="ln-m thin" d="M98 548L313 548"/><path class="ln-m thin" d="M313 543L313 553"/><text class="tl" x="205.5" y="563" text-anchor="middle">10 m</text><text class="tl" x="55.2" y="394">A</text><text class="tl" x="158.8" y="392">B</text></g></svg><figcaption>Above: a mobile crane on its outriggers. Below: its free-body diagram. The outrigger on the load side carries far more than the other.</figcaption></figure>
:::

:::eg A crane stands on outriggers A and B, 2.5 m behind and 2.5 m ahead of its centre. Its body weighs 180 kN (at the centre), its counterweight 60 kN (3.5 m behind) and its boom 20 kN (3.0 m ahead). (a) Find the outrigger forces with a 50 kN load 10 m ahead. (b) Find the load that would tip it at this reach. (c) A site rule allows no more than 75% of the tipping load. May it lift 8.0 t at 10 m?
**(a) Moments about A** (this removes \(R_A\)). Weights ahead of A turn the crane one way and the counterweight, behind A, the other:
\[R_B \times 5.0 + 60 \times 1.0 = 180 \times 2.5 + 20 \times 5.5 + 50 \times 12.5\] [M1]
\(R_B = 225\,\mathrm{kN}\) [A1]

**Vertical forces:** \(R_A = 180 + 60 + 20 + 50 - 225 = 85\,\mathrm{kN}\) [A1]

**(b) At tipping** \(R_A = 0\). Take moments about B:
\[180 \times 2.5 + 60 \times 6.0 = 20 \times 0.5 + W \times 7.5\] [M1]
\(W = \dfrac{810 - 10}{7.5} = 107\,\mathrm{kN}\) [A1]

**(c)** The load is \(8000 \times 9.81 = 78.5\,\mathrm{kN}\). The rule allows \(0.75 \times 106.7 = 80.0\,\mathrm{kN}\). [M1]

**Decision:** yes, but only just. At a longer reach it would not be allowed. [A1]

**Check.** With no load at all, moments about A show the counterweight (60 kN at 1.0 m behind A) is far too small to tip the crane backwards, which is the other way it could fail.
:::

## Centroids: where the weight acts

To put the weight on a diagram you must know where it acts.

:::def Centre of gravity and centroid
The **centre of gravity** is the point through which the whole weight of a body acts, whichever way up it is. The **centroid** is the geometric centre of a shape or volume. For a uniform body in uniform gravity they are the same point.
:::

A shape with a line of symmetry has its centroid on that line. A rectangle's is at its middle, a circle's at its centre and a triangle's one third of the height from each side. For shapes made of simple pieces, take moments of the areas.

:::formula Centroid of a composite shape
\[\bar x = \frac{\sum A_i x_i}{\sum A_i} \qquad \bar y = \frac{\sum A_i y_i}{\sum A_i}\]
\(A_i\) is the area of piece \(i\) and \((x_i, y_i)\) the position of its centroid, measured from chosen axes. A **hole** counts as a piece with a **negative** area.
:::

The rule is just "moment of the whole weight equals the sum of the moments of the parts", with the weight per unit area cancelled. For shapes without simple pieces the sums become integrals, as in [Centres of mass](#math.fm.com).

:::html
<figure class="fig small"><svg viewBox="0 0 340 290" role="img" aria-label="An L-shaped plate made of a tall rectangle 20 millimetres wide and 100 tall, centroid C1, and a rectangle 60 wide and 20 tall to its right, centroid C2. The centroid C of the whole plate is 25 millimetres from the left edge and 35 millimetres above the bottom, on the dashed line joining C1 and C2, outside the material."><path class="f1 s-ink sw1" d="M70 246L114 246L114 26L70 26Z"/><path class="f2 s-ink sw1" d="M114 246L246 246L246 202L114 202Z"/><path class="ln-m thin dash" d="M92 136L180 224"/><circle class="fi" cx="92" cy="136" r="3.5"/><circle class="fi" cx="180" cy="224" r="3.5"/><circle class="fr" cx="125" cy="169" r="5"/><text class="tl" x="92" y="128" text-anchor="middle">C1</text><text class="tl" x="194" y="220" text-anchor="middle">C2</text><text class="tl" x="134" y="167">C (25, 35)</text><path class="ln-m thin" d="M70 262L114 262"/><path class="ln-m thin" d="M70 257L70 267"/><path class="ln-m thin" d="M114 257L114 267"/><text class="tl" x="92" y="277" text-anchor="middle">20</text><path class="ln-m thin" d="M114 262L246 262"/><path class="ln-m thin" d="M246 257L246 267"/><text class="tl" x="180" y="277" text-anchor="middle">60</text><path class="ln-m thin" d="M48 26L48 246"/><path class="ln-m thin" d="M43 26L53 26"/><path class="ln-m thin" d="M43 246L53 246"/><text class="tl" x="40" y="140" text-anchor="end">100</text><path class="ln-m thin" d="M270 202L270 246"/><path class="ln-m thin" d="M265 202L275 202"/><path class="ln-m thin" d="M265 246L275 246"/><text class="tl" x="278" y="228">20</text><text class="ts" x="330" y="20" text-anchor="end">dimensions in mm</text></svg><figcaption>An L-shaped plate split into two rectangles. Each has its centroid at its middle; the centroid C of the whole lies on the line joining them, nearer the larger part.</figcaption></figure>
:::

:::eg Find the centroid of the L-shaped plate in the figure: an upright 20 mm wide and 100 mm tall, with a foot 60 mm long and 20 mm tall to its right.
Measure from the bottom left corner.

| Piece | Area / mm² | \(x\) / mm | \(y\) / mm |
|---|---|---|---|
| upright | 2000 | 10 | 50 |
| foot | 1200 | 50 | 10 |

\[\bar x = \frac{2000 \times 10 + 1200 \times 50}{3200} = 25\,\mathrm{mm}\] [M1] [A1]
\[\bar y = \frac{2000 \times 50 + 1200 \times 10}{3200} = 35\,\mathrm{mm}\] [A1]

**Check.** With two pieces the centroid must lie on the line joining their centroids, closer to the bigger one. It does. Notice that C is **not in the material**: it falls in the empty corner of the L. That is allowed.
:::

## Distributed loads

Wind on a wall, water on a gate and sand in a hopper are spread over an area. For equilibrium of the whole body, replace a distributed load by its total force acting through the centroid of the load diagram.

:::key Resultant of a distributed load
- **Uniform** load \(w\) per metre over length \(L\): total \(wL\), at the middle.
- **Triangular** load rising from zero to \(w\) per metre over length \(L\): total \(\tfrac12 wL\), at \(\tfrac13 L\) from the **big** end (\(\tfrac23 L\) from the zero end).
- A **trapezium** is a rectangle plus a triangle. Treat the two parts separately.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Top: a beam of length L carrying a distributed load that rises evenly from zero at the left end to w at the right end. Bottom: the same beam with a single force of one half w L, two thirds of L from the left end and one third of L from the right end."><path class="ln thick" d="M50 92L290 92"/><path class="c2" d="M50 90L290 30"/><path class="c2" d="M110 76.5L110 88" marker-end="url(#ahs)"/><path class="c2" d="M140 68.8L140 88" marker-end="url(#ahs)"/><path class="c2" d="M170 61L170 88" marker-end="url(#ahs)"/><path class="c2" d="M200 53.2L200 88" marker-end="url(#ahs)"/><path class="c2" d="M230 45.5L230 88" marker-end="url(#ahs)"/><path class="c2" d="M260 37.8L260 88" marker-end="url(#ahs)"/><path class="c2" d="M290 30L290 88" marker-end="url(#ahs)"/><text class="tl" x="298" y="36">w</text><path class="ln thick" d="M50 190L290 190"/><path class="c1 sw3" d="M210 128L210 186" marker-end="url(#ahs)"/><text class="tl" x="219" y="144">½wL</text><path class="ln-m thin" d="M50 212L210 212"/><path class="ln-m thin" d="M50 207L50 217"/><path class="ln-m thin" d="M210 207L210 217"/><text class="tl" x="130" y="227" text-anchor="middle">2L/3</text><path class="ln-m thin" d="M210 212L290 212"/><path class="ln-m thin" d="M290 207L290 217"/><text class="tl" x="250" y="227" text-anchor="middle">L/3</text><text class="ts" x="170" y="118" text-anchor="middle">same total, same moment</text></svg><figcaption>A load that grows evenly from zero to w per metre has a total of half w L, acting two thirds of the way from the thin end.</figcaption></figure>
:::

Water gives the commonest triangular load. The pressure at depth \(h\) is \(p = \rho g h\), so on a flat gate of constant width it grows evenly from zero at the surface.

:::html
<figure class="fig small"><svg viewBox="0 0 340 280" role="img" aria-label="Side view of a vertical gate hinged at the top, 0.3 metres above the water surface, with water 2.0 metres deep on its left. Pressure arrows grow from zero at the surface to a maximum at the bottom. The resultant 29.4 kilonewtons acts two thirds of a metre above the bottom. The stop at the bottom pushes back with 20.9 kilonewtons and the hinge with 8.5 kilonewtons."><path class="c2 sw2" d="M20 60L206 60"/><text class="ts" x="24" y="54">water surface</text><path class="ln thick" d="M210 30L210 260"/><circle class="fp s-ink sw1" cx="210" cy="30" r="5"/><text class="ts" x="210" y="18" text-anchor="middle">hinge</text><path class="ln" d="M20 266L250 266"/><path class="ln thin" d="M26 266l-6 7M44 266l-6 7M62 266l-6 7M80 266l-6 7M98 266l-6 7M116 266l-6 7M134 266l-6 7M152 266l-6 7M170 266l-6 7M188 266l-6 7M206 266l-6 7M224 266l-6 7M242 266l-6 7"/><path class="c2" d="M206 60L126 260"/><path class="c2" d="M190 110L206 110" marker-end="url(#ahs)"/><path class="c2" d="M180 135L206 135" marker-end="url(#ahs)"/><path class="c2" d="M170 160L206 160" marker-end="url(#ahs)"/><path class="c2" d="M160 185L206 185" marker-end="url(#ahs)"/><path class="c2" d="M150 210L206 210" marker-end="url(#ahs)"/><path class="c2" d="M140 235L206 235" marker-end="url(#ahs)"/><path class="c2" d="M130 260L206 260" marker-end="url(#ahs)"/><path class="c1 sw2 dash" d="M213 193.3L263 193.3" marker-end="url(#ahs)"/><text class="tl" x="268" y="197.3">29.4 kN</text><path class="c3 sw2" d="M248.5 260L213 260" marker-end="url(#ahs)"/><text class="tl" x="255.5" y="264">20.9 kN</text><path class="c3 sw2" d="M236.2 30L213 30" marker-end="url(#ahs)"/><text class="tl" x="243.2" y="34">8.5 kN</text><text class="ts" x="218" y="254">stop</text><path class="ln-m thin" d="M44 60L44 260"/><path class="ln-m thin" d="M39 60L49 60"/><path class="ln-m thin" d="M39 260L49 260"/><text class="tl" x="52" y="164">2.0 m</text><path class="ln-m thin" d="M194 30L194 60"/><path class="ln-m thin" d="M189 30L199 30"/><path class="ln-m thin" d="M189 60L199 60"/><text class="tl" x="186" y="49" text-anchor="end">0.3 m</text></svg><figcaption>The sluice gate. Water pressure grows with depth, so the load is a triangle; its resultant acts one third of the water depth above the bottom.</figcaption></figure>
:::

:::eg A vertical sluice gate 1.5 m wide is hinged 0.30 m above the water and held shut by a stop at its bottom edge. The water is 2.0 m deep against it and the gate's bottom is at the bed. The stop is rated for 25 kN. (a) Find the force on the stop. (b) Is the stop still safe if the water rises to the hinge?
**(a) Pressure at the bottom.** \(p = \rho g h = 1000 \times 9.81 \times 2.0 = 19.6\,\mathrm{kPa}\) [B1]

**Total force:** the pressure averages half its bottom value over the wetted area.
\[F = \tfrac12 \times 19.62 \times (1.5 \times 2.0) = 29.4\,\mathrm{kN}\] [M1] [A1]

It acts \(\tfrac13 \times 2.0 = 0.667\,\mathrm{m}\) above the bottom, that is \(0.30 + \tfrac23 \times 2.0 = 1.63\,\mathrm{m}\) below the hinge. [B1]

**Moments about the hinge** (the hinge force drops out):
\[R \times 2.3 = 29.43 \times 1.633\] [M1]
\(R = 20.9\,\mathrm{kN}\), within the 25 kN rating. [A1]

**(b) Water at the hinge,** 2.3 m deep:
\[F = \tfrac12 \times 1000 \times 9.81 \times 2.3 \times (1.5 \times 2.3) = 38.9\,\mathrm{kN}\] [M1]
acting \(\tfrac23 \times 2.3\) below the hinge, so \(R = 38.9 \times \tfrac23 = 25.9\,\mathrm{kN}\) [A1]

**Decision.** 25.9 kN is more than 25 kN, so **no**: fit a stronger stop or a spillway (a channel that lets surplus water over) that keeps the water below about 2.2 m. [B1]

**Check.** The water height rose by 15%, but the force rose by 32% (it goes with the square of the depth). That is why floods are so hard on gates.
:::

## Friction

Rough surfaces can push along themselves as well as at right angles. That sideways push is **friction**, and it acts to oppose sliding.

:::def Coefficient of friction, \(\mu\)
The ratio of the largest friction force two surfaces can supply to the normal force pressing them together. It has no unit, and its value depends on the pair of surfaces.
:::

:::formula Friction
\[F \le \mu N\]
\(F\) is the friction force, \(N\) the normal force, \(\mu\) the coefficient of friction. \(F = \mu N\) **only** when the surfaces are sliding or just about to slide. Otherwise \(F\) is whatever equilibrium needs, from zero up to \(\mu N\).
:::

Push a heavy box gently. Friction pushes back exactly as hard, and nothing moves. Push harder and friction grows with you, until it reaches its limit \(\mu N\). Beyond that the box slides. The state just before sliding is called **limiting friction**. Here, as in A Level, the same \(\mu\) is used for sliding and for the limit.

:::warn Friction is not always \(\mu N\)
The most common friction error is writing \(F = \mu N\) for a body that is standing still and is not on the point of sliding. Find \(F\) from equilibrium first, then **compare** it with \(\mu N\).
:::

On a slope, friction can hold a block if the slope is not too steep. A block on the point of sliding has \(\mu N = mg\sin\theta\) and \(N = mg\cos\theta\), so \(\tan\theta = \mu\). That angle is the **angle of friction** \(\varphi\), where \(\tan\varphi = \mu\). The tool below draws a block on a rough slope with its forces. It takes \(g = 10\,\mathrm{N\,kg^{-1}}\), so its force values differ slightly from this course's \(9.81\). Start at 15° with \(\mu = 0.4\), then raise the angle and watch the friction.

:::html
<div class="widget" data-w="incline" data-angle="15" data-mu="0.4" data-mass="5" data-force="0" data-fangle="0"></div>
:::

You should have seen friction grow with the slope while the block stays still, and the block start to slide once the angle passes about 22°, where \(\tan\theta = 0.40\). The mass makes no difference to that angle.

### Ladders

:::eg A uniform ladder 5.0 m long, of weight 150 N, stands at 70° on a rough floor (\(\mu = 0.30\)) against a smooth wall. A person of mass 80 kg is 4.0 m up the ladder. (a) Does the ladder slip? (b) How far up can the person safely climb?
**Free body: the ladder.** The smooth wall can only push at right angles to itself, so it gives a horizontal \(H\). The floor gives \(N\) up and friction \(F\) towards the wall. The weights are 150 N at 2.5 m and \(80 \times 9.81 = 785\,\mathrm{N}\) at 4.0 m along the ladder. [B1]

**Vertical forces:** \(N = 150 + 785 = 935\,\mathrm{N}\) [B1]

**Moments about the foot** (this removes \(N\) and \(F\)). The horizontal distances are \(d\cos 70^\circ\) and the wall force is \(5.0\sin 70^\circ\) above the foot:
\[H \times 5.0\sin 70^\circ = 150 \times 2.5\cos 70^\circ + 785 \times 4.0\cos 70^\circ\] [M1]
\(H = 256\,\mathrm{N}\) [A1]

**Horizontal forces:** \(F = H = 256\,\mathrm{N}\)

**(a)** The most the floor can give is \(\mu N = 0.30 \times 935 = 280\,\mathrm{N}\). The ladder needs 256 N, so it does **not** slip. [B1]

**(b)** It slips when \(F\) reaches 280 N. With the person at distance \(d\):
\[280.4 \times 5.0\sin 70^\circ = (150 \times 2.5 + 785\,d)\cos 70^\circ\] [M1]
\(d = 4.43\,\mathrm{m}\) [A1]

**Decide.** The top 0.57 m is not safe at this angle. HSE (the Health and Safety Executive, Britain's regulator of safety at work) guidance advises a "1 in 4" angle, one unit out for every four up, about 75°. At 75° the floor force needed with the person at the very top is only 230 N, so it holds. [B1]
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 456" role="img" aria-label="A ladder leaning at 70 degrees from a rough floor to a smooth wall. Forces: its weight 150 newtons at the middle, the person's weight 785 newtons four fifths of the way up, the floor's normal force 935 newtons upwards and friction 256 newtons towards the wall at the foot, and the wall's force 256 newtons horizontally away from the wall at the top."><path class="ln" d="M30 330L206 330"/><path class="ln thin" d="M36 330l-6 7M54 330l-6 7M72 330l-6 7M90 330l-6 7M108 330l-6 7M126 330l-6 7M144 330l-6 7M162 330l-6 7M180 330l-6 7M198 330l-6 7"/><path class="ln thick" d="M206 22L206 330"/><path class="ln thin" d="M206 24l7 6M206 42l7 6M206 60l7 6M206 78l7 6M206 96l7 6M206 114l7 6M206 132l7 6M206 150l7 6M206 168l7 6M206 186l7 6M206 204l7 6M206 222l7 6M206 240l7 6M206 258l7 6M206 276l7 6M206 294l7 6M206 312l7 6"/><path class="ln sw3" d="M100 330L206 38.7"/><circle class="fi" cx="153" cy="184.3" r="3.5"/><path class="c1 sw2" d="M153 184.3L153 200.8" marker-end="url(#ahs)"/><text class="tl" x="143" y="200.3" text-anchor="end">150 N</text><circle class="fi" cx="184.8" cy="97" r="3.5"/><path class="c1 sw2" d="M184.8 97L184.8 183.3" marker-end="url(#ahs)"/><text class="tl" x="181.8" y="197.3" text-anchor="middle">785 N</text><path class="c1 sw2" d="M100 434.8L100 332" marker-end="url(#ahs)"/><text class="tl" x="108" y="410">N = 935 N</text><path class="c3 sw2" d="M68.9 329L97 329" marker-end="url(#ahs)"/><text class="tl" x="92" y="321" text-anchor="end">F = 256 N</text><path class="c3 sw2" d="M204 38.7L175.9 38.7" marker-end="url(#ahs)"/><text class="tl" x="200" y="29.7" text-anchor="end">H = 256 N</text><path class="ln thin" d="M126 330A26 26 0 0 0 108.9 305.6"/><text class="tl" x="132" y="322">70°</text><text class="tl" x="86" y="348" text-anchor="end">A</text><text class="tl" x="222" y="42.7">B</text></svg><figcaption>Free-body diagram of the ladder with the person 4.0 m up it. All five forces are drawn to the same scale.</figcaption></figure>
:::

### Slide or topple?

Push a tall filing cabinet. Near the floor it slides. Near the top it tips over its far edge. Which happens first?

As you push, the normal force from the floor moves towards the far edge, so that it can balance the turning effect of the push. It cannot move beyond the edge, because there is no floor contact there. So:

- it **slides** when the friction needed reaches \(\mu N\);
- it **topples** when the normal force needs to act at or beyond the edge.

Whichever needs the smaller push happens.

:::html
<figure class="fig small"><svg viewBox="0 0 340 300" role="img" aria-label="Two filing cabinets, each 0.45 metres deep and 1.32 metres high, weight 350 newtons. Left: pushed 0.40 metres above the floor, about to slide, push 140 newtons, friction 140 newtons, normal force 350 newtons acting 0.16 metres towards the far side of the centre. Right: pushed 1.10 metres above the floor, about to topple, push and friction 72 newtons, normal force 350 newtons at the far edge."><text class="tl tb" x="99.2" y="14" text-anchor="middle">(a) push low</text><path class="fm s-ink sw1" d="M70 32.4L128.5 32.4L128.5 204L70 204Z"/><path class="ln" d="M46 204L162.5 204"/><path class="ln thin" d="M52 204l-6 7M70 204l-6 7M88 204l-6 7M106 204l-6 7M124 204l-6 7M142 204l-6 7M160 204l-6 7"/><path class="c1 sw2" d="M41.8 152L67 152" marker-end="url(#ahs)"/><text class="tl" x="66" y="145" text-anchor="end">140 N</text><circle class="fi" cx="99.2" cy="118.2" r="3"/><path class="c1 sw2" d="M99.2 118.2L99.2 181.2" marker-end="url(#ahs)"/><text class="tl" x="93.2" y="158.2" text-anchor="end">W</text><path class="c3 sw2" d="M120 268L120 205" marker-end="url(#ahs)"/><text class="tl" x="128.1" y="256">N</text><path class="c2 sw2" d="M157.7 199L132.5 199" marker-end="url(#ahs)"/><text class="tl" x="136.5" y="192">F</text><text class="ts" x="66" y="167" text-anchor="end">0.40 m up</text><text class="tl" x="99.2" y="288" text-anchor="middle">slides first</text><text class="tl tb" x="259.2" y="14" text-anchor="middle">(b) push high</text><path class="fm s-ink sw1" d="M230 32.4L288.5 32.4L288.5 204L230 204Z"/><path class="ln" d="M206 204L322.5 204"/><path class="ln thin" d="M212 204l-6 7M230 204l-6 7M248 204l-6 7M266 204l-6 7M284 204l-6 7M302 204l-6 7M320 204l-6 7"/><path class="c1 sw2" d="M214.1 61L227 61" marker-end="url(#ahs)"/><text class="tl" x="226" y="54" text-anchor="end">72 N</text><circle class="fi" cx="259.2" cy="118.2" r="3"/><path class="c1 sw2" d="M259.2 118.2L259.2 181.2" marker-end="url(#ahs)"/><text class="tl" x="253.2" y="158.2" text-anchor="end">W</text><path class="c3 sw2" d="M288.5 268L288.5 205" marker-end="url(#ahs)"/><text class="tl" x="296.5" y="256">N</text><path class="c2 sw2" d="M305.4 199L292.5 199" marker-end="url(#ahs)"/><text class="tl" x="296.5" y="192">F</text><text class="ts" x="226" y="76" text-anchor="end">1.10 m up</text><text class="tl" x="259.2" y="288" text-anchor="middle">tips first</text></svg><figcaption>The same cabinet pushed low and pushed high. Pushed low, it reaches the friction limit first and slides. Pushed high, the normal force reaches the far edge first and it tips.</figcaption></figure>
:::

:::eg A filing cabinet weighs 350 N and is 0.45 m deep. The coefficient of friction with the floor is 0.40. It is pushed horizontally (a) 1.10 m and (b) 0.40 m above the floor. Find the smallest push that moves it in each case, and say how it moves.
**To slide:** \(N = W = 350\,\mathrm{N}\), so the push needed is \(\mu N = 0.40 \times 350 = 140\,\mathrm{N}\). [B1]

**To topple:** at the point of tipping the normal and friction forces act at the far edge. Moments about that edge:
\[P h = W \times \frac{0.45}{2}\] [M1]

**(a)** \(h = 1.10\): \(P = \dfrac{350 \times 0.225}{1.10} = 72\,\mathrm{N}\). This is below 140 N, so it **topples** at 72 N. [A1]

**(b)** \(h = 0.40\): \(P = \dfrac{350 \times 0.225}{0.40} = 197\,\mathrm{N}\). The slide comes first, at 140 N. [A1]

**Check.** The change-over height satisfies \(140 h = 350 \times 0.225\), giving \(h = 0.563\,\mathrm{m}\). Above that it tips. Decide: push a tall cabinet below about half a metre, or take out the top drawers first.
:::

### Wedges

A wedge turns a small sideways push into a large lifting force. Door stops, chisels, axes and the folding wedges that level a machine all work this way.

:::html
<figure class="fig small"><svg viewBox="0 0 340 444" role="img" aria-label="Top: free-body diagram of the block: its 5 kilonewton weight down, the guide force 2.02 kilonewtons to the right, and from the wedge a normal force 5.23 kilonewtons tilted up and left with friction 1.31 kilonewtons down the slope. Bottom: free-body diagram of the wedge: push P 3.27 kilonewtons to the left, floor forces 5.00 up and 1.25 to the right, and the block's normal and friction forces reversed."><text class="tl tb" x="8" y="16">(a) the block</text><path class="fm s-ink sw1" d="M130 90L260 90L260 141.7L130 160Z"/><path class="c1 sw2" d="M185 112L185 154" marker-end="url(#ahs)"/><text class="tl" x="193" y="128">W = 5.00</text><path class="c3 sw2" d="M98.7 112L127 112" marker-end="url(#ahs)"/><text class="tl" x="93.7" y="116" text-anchor="end">G = 2.02</text><path class="c3 sw2" d="M194.2 219.6L185 154.3" marker-end="url(#ahs)"/><text class="tl" x="199" y="218.3">N = 5.23</text><path class="c2 sw2" d="M262 146.7L222.1 152.3" marker-end="url(#ahs)"/><text class="tl" x="268" y="147.7">f = 1.31</text><text class="ts" x="332" y="16" text-anchor="end">forces in kN</text><text class="tl tb" x="8" y="254">(b) the wedge</text><path class="f1 s-ink sw1" d="M80 348L250 324.1L250 364L80 364Z"/><path class="c3 sw2" d="M155.8 268.8L165 334.1" marker-end="url(#ahs)"/><text class="tl" x="151" y="280.1" text-anchor="end">N = 5.23</text><path class="c2 sw2" d="M188 326.8L227.9 321.2" marker-end="url(#ahs)"/><text class="tl" x="196" y="310.8">f = 1.31</text><path class="c1 sw2" d="M298.8 344L253 344" marker-end="url(#ahs)"/><text class="tl" x="256" y="334">P = 3.27</text><path class="c3 sw2" d="M150 429L150 366" marker-end="url(#ahs)"/><text class="tl" x="142" y="420" text-anchor="end">5.00</text><path class="c2 sw2" d="M190 374L225 374" marker-end="url(#ahs)"/><text class="tl" x="233" y="379">1.25</text></svg><figcaption>A wedge driven to the left lifts the block. The two free-body diagrams share the contact forces: equal in size, opposite in direction.</figcaption></figure>
:::

:::eg A wedge of angle 8° is pushed horizontally under a 5.0 kN block that can only move up and down in a smooth guide. \(\mu = 0.25\) on the floor and on the sloping face. The wedge's own weight is small. Find the push needed to lift the block.
**Block first.** It moves up the slope relative to the wedge, so friction on the block points **down** the slope. Its forces are the weight, the guide force \(G\), the normal force \(N\) from the slope (tilted 8° from vertical) and friction \(0.25N\) along the slope.
\[N\cos 8^\circ - 0.25N\sin 8^\circ = 5.0\] [M1]
\(N = 5.23\,\mathrm{kN}\) [A1]

**Horizontal:** \(G = N(\sin 8^\circ + 0.25\cos 8^\circ) = 2.02\,\mathrm{kN}\) [B1]

**Wedge.** The floor pushes up with 5.00 kN (all the weight above), and floor friction \(0.25 \times 5.00 = 1.25\,\mathrm{kN}\) opposes the motion. The block pushes back on the wedge with the same \(N\) and friction, reversed.
\[P = 2.02 + 1.25\] [M1]
\(P = 3.27\,\mathrm{kN}\) [A1]

**Decide.** The wedge lifts 5 kN with 3.3 kN. When you let go, it stays in, because its angle (8°) is less than twice the angle of friction, \(2\tan^{-1}0.25 = 28^\circ\). A wedge that holds itself like this is called **self-locking**.

**Why twice?** With no push, only two forces act on the light wedge: the total force from the floor and the total force from the block. To balance, they must lie along one line. Friction lets each of them tilt by up to the angle of friction \(\varphi\) from the line at right angles to its face, and those two lines are \(8^\circ\) apart. So the two forces can line up, and the wedge stays put, as long as the wedge angle is no more than \(\varphi + \varphi = 2\varphi\). Friction on both faces would have to be overcome for it to slide out.
:::

## Can statics solve it at all?

Before you solve, count.

:::def Statically determinate, indeterminate, mechanism
A structure is **statically determinate** if the equations of equilibrium are just enough to find all the unknown forces. It is **statically indeterminate** if there are more unknowns than equations: it has spare supports or members. It is a **mechanism** if it can move, because there are too few constraints or they are badly placed.
:::

For one rigid body in a plane there are three equations. Count the unknown reactions:

- fewer than 3: it can move (a mechanism);
- exactly 3, well placed: statically determinate;
- more than 3: statically indeterminate, to the **degree** (number of unknowns − 3).

"Well placed" matters. Three reactions that are all parallel, or whose lines all pass through one point, cannot stop every motion. For several connected bodies, give each its own three equations.

:::html
<figure class="fig small"><svg viewBox="0 0 340 330" role="img" aria-label="Four beams. A pin and a roller: 3 unknowns, statically determinate. Two pins: 4 unknowns, statically indeterminate. Two rollers: 2 unknowns, a mechanism that can slide. Three rollers on level ground: 3 unknowns but all the forces are vertical, so it is still a mechanism."><path class="ln thick" d="M60 26L260 26"/><path class="f2 s-ink sw1" d="M60 26L52 39L68 39Z"/><path class="ln thin" d="M47 39L73 39"/><circle class="f2 s-ink sw1" cx="260" cy="32.5" r="6"/><path class="ln thin" d="M247 39L273 39"/><text class="tl" x="170" y="60" text-anchor="middle">pin + roller: 3, determinate</text><path class="ln thick" d="M60 106L260 106"/><path class="f2 s-ink sw1" d="M60 106L52 119L68 119Z"/><path class="ln thin" d="M47 119L73 119"/><path class="f2 s-ink sw1" d="M260 106L252 119L268 119Z"/><path class="ln thin" d="M247 119L273 119"/><text class="tl" x="170" y="140" text-anchor="middle">two pins: 4, indeterminate</text><path class="ln thick" d="M60 186L260 186"/><circle class="f2 s-ink sw1" cx="60" cy="192.5" r="6"/><path class="ln thin" d="M47 199L73 199"/><circle class="f2 s-ink sw1" cx="260" cy="192.5" r="6"/><path class="ln thin" d="M247 199L273 199"/><path class="c1 sw2" d="M268 186L300 186" marker-end="url(#ahs)"/><text class="tl" x="170" y="220" text-anchor="middle">two rollers: 2, can slide</text><path class="ln thick" d="M60 266L260 266"/><circle class="f2 s-ink sw1" cx="60" cy="272.5" r="6"/><path class="ln thin" d="M47 279L73 279"/><circle class="f2 s-ink sw1" cx="160" cy="272.5" r="6"/><path class="ln thin" d="M147 279L173 279"/><circle class="f2 s-ink sw1" cx="260" cy="272.5" r="6"/><path class="ln thin" d="M247 279L273 279"/><path class="c1 sw2" d="M268 266L300 266" marker-end="url(#ahs)"/><text class="tl" x="170" y="300" text-anchor="middle">three rollers: 3, still slides</text></svg><figcaption>Count the unknown forces and compare with the three equations. The last beam has three unknowns and is still free to move, so counting alone is not enough.</figcaption></figure>
:::

An indeterminate structure is not a bad one. Many real bridges and buildings are indeterminate on purpose, so that if one member fails the load can find another path. Solving them needs a fourth kind of information: how much each part deforms. That starts in [Stress, strain and safety factors](#eng.stress).

:::story One rod became two
In July 1981 two walkways suspended over the lobby of the Hyatt Regency hotel in Kansas City collapsed, killing more than 100 people. The design hung the upper walkway and the one below it from single long rods, so each connection under the upper walkway only had to hold its own deck. During construction each long rod was replaced by two shorter ones: one from the roof to the upper walkway and one from the upper walkway down to the lower. Now the upper connection carried the lower walkway as well. The US National Bureau of Standards investigation found that this change essentially doubled the load on those connections, which were too weak even for the original design. A free-body diagram of the connection, drawn before the change was approved, shows the doubling at once.
:::

:::exam Setting out a statics answer
- Draw the free-body diagram first and say which body it is.
- Show each moment equation with the point: "moments about A".
- Use perpendicular distances, or resolve first.
- Carry unrounded values and round only the final answer.
- Give every force with a unit and a **direction**.
:::

:::eg Spot the error: a light horizontal beam AB, 2.0 m long, is pinned at A. A cable at B, 30° above the beam, holds it, and a 600 N load hangs from the middle. Find the tension and the pin force.
A student wrote this answer.

Line 1: moments about A: \(T \times 2.0 = 600 \times 1.0\), so \(T = 300\,\mathrm{N}\)

Line 2: \(H = T\cos 30^\circ = 260\,\mathrm{N}\)

Line 3: \(V = 600 - T\sin 30^\circ = 450\,\mathrm{N}\)

**Line 1 is wrong: 2.0 m is not the perpendicular distance from A to the cable.** Only the vertical part \(T\sin 30^\circ\) has a moment arm of 2.0 m. The method is wrong, so line 1 earns [M0] [A0]. Lines 2 and 3 use the right method on a wrong \(T\) [B1 FT] [B1 FT]. (FT means follow through: right working on an earlier wrong number still earns the mark.)

Correct working: \(T\sin 30^\circ \times 2.0 = 600 \times 1.0\) [M1]
\(T = 600\,\mathrm{N}\) [A1]
so \(H = 520\,\mathrm{N}\) [B1]
and \(V = 600 - 300 = 300\,\mathrm{N}\) [B1]

Check: with the load at the middle and the cable's upward part at B, symmetry says each end should carry 300 N vertically. It does.
:::

:::try Practice
Q: A spanner handle is 0.28 m long. A 90 N force is applied at its end at 60° to the handle. Find the moment about the nut.
A: The perpendicular distance is \(0.28\sin 60^\circ\), so \(M = 90 \times 0.28 \times \sin 60^\circ = 21.8\,\mathrm{N\,m}\).
Q: A driver pushes and pulls on a steering wheel of diameter 0.38 m with 25 N at each side. Find the couple.
A: \(Fd = 25 \times 0.38 = 9.5\,\mathrm{N\,m}\). It is the same about every point, so it is the torque on the column.
Q: A light beam AB, 4.0 m long, has a pin at A and a roller at B. A 6.0 kN force acts 3.0 m from A, pushing down and to the right at 60° to the horizontal. Find the reactions.
A: Moments about A: \(4.0R_B = 6.0\sin 60^\circ \times 3.0\), so \(R_B = 3.90\,\mathrm{kN}\).
The roller gives no horizontal force, so the pin gives \(H = 6.0\cos 60^\circ = 3.00\,\mathrm{kN}\) to the left.
\(V = 6.0\sin 60^\circ - 3.90 = 1.30\,\mathrm{kN}\) up. The pin force is \(3.27\,\mathrm{kN}\) at 23.4° above the horizontal, up and to the left.
Q: A T-shaped section has a web (the upright part) 20 mm wide and 80 mm tall with a flange (the flat cross-piece) 100 mm wide and 20 mm thick on top of it. Find the height of the centroid above the bottom of the web.
A: Areas \(1600\) at 40 mm and \(2000\) at 90 mm. \(\bar y = \dfrac{1600 \times 40 + 2000 \times 90}{3600} = 67.8\,\mathrm{mm}\).
Q: Soil presses on a retaining wall 1.8 m high. On a 1 m length of wall the load per metre of height grows from zero at the top to 12 kN/m at the base. Find the force on a 1 m length of wall and its moment about the base.
A: \(F = \tfrac12 \times 12 \times 1.8 = 10.8\,\mathrm{kN}\), acting \(0.60\,\mathrm{m}\) above the base. Moment \(= 10.8 \times 0.60 = 6.48\,\mathrm{kN\,m}\).
Q: A 45 kg crate stands on a floor with \(\mu = 0.35\). Find the friction force when it is pushed horizontally with (a) 120 N, (b) 180 N.
A: \(\mu N = 0.35 \times 45 \times 9.81 = 155\,\mathrm{N}\). (a) 120 N is less, so it stays still and friction is **120 N**. (b) 180 N is more, so it slides and friction is **155 N**.
Q: A block 0.20 m wide and 0.60 m tall (\(\mu = 0.25\)) is pushed horizontally at its top. Does it slide or topple first?
A: Toppling needs \(P \times 0.60 = W \times 0.10\), so \(P = 0.17W\). Sliding needs \(0.25W\). The smaller comes first: it **topples**.
Q: State whether each is determinate, indeterminate or a mechanism: (a) a beam built in at one end with a roller under the other; (b) a beam on three rollers on level ground; (c) a beam with a pin at one end and a vertical cable at the other.
A: (a) 3 + 1 = 4 unknowns: indeterminate to degree 1. (b) All three forces are vertical: a mechanism (it can slide). (c) 2 + 1 = 3, well placed: determinate.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State the conditions for a rigid body in a plane to be in equilibrium.
A: The resultant force is zero, so the force components in two perpendicular directions each add to zero [B1] [B1]; and the resultant moment about any point is zero. [B1]
Q: [4 marks] ★ A shop sign rod 1.6 m long is pinned to a wall and held level by a wire from its free end at 40° to the rod. A sign weighing 180 N hangs 1.2 m from the wall. Neglecting the rod's weight, find the tension and the pin force components.
A: Moments about the pin: \(T\sin 40^\circ \times 1.6 = 180 \times 1.2\) [M1]
\(T = 210\,\mathrm{N}\) [A1]
\(H = T\cos 40^\circ = 161\,\mathrm{N}\) away from the wall [B1]
\(V = 180 - T\sin 40^\circ = 45\,\mathrm{N}\) up [B1]
Q: [6 marks] ★★ A plank 4.0 m long, weighing 200 N, rests on two trestles, each 0.50 m in from an end. A painter weighing 750 N stands on it. (a) Find the trestle forces when the painter is 1.0 m from the left end. (b) How close to the right end can the painter stand before the plank tips?
H: Draw the plank alone. The trestles are 3.0 m apart.
H: At tipping, the force from the left trestle is zero.
A: (a) Moments about the left trestle: \(3.0 R_B = 750 \times 0.50 + 200 \times 1.5\) [M1]
\(R_B = 225\,\mathrm{N}\) and \(R_A = 950 - 225 = 725\,\mathrm{N}\) [A1]
(b) Tipping about the right trestle with \(R_A = 0\): \(750x = 200 \times 1.5\) [M1]
\(x = 0.40\,\mathrm{m}\) beyond the right trestle [A1]
That is 0.10 m from the right end [B1]. A sensible rule: never stand outside the trestles [B1].
Q: [8 marks] ★★ A uniform ladder 4.0 m long, weight 120 N, stands at 65° against a smooth wall on a floor with \(\mu = 0.35\). A 700 N person stands 3.0 m up it. (a) Show that the ladder does not slip. (b) Find how far up the person can go.
H: Take moments about the foot of the ladder.
H: Compare the friction needed with \(\mu N\).
A: (a) \(N = 820\,\mathrm{N}\) [B1]
\(H \times 4.0\sin 65^\circ = (120 \times 2.0 + 700 \times 3.0)\cos 65^\circ\) [M1]
\(H = 273\,\mathrm{N}\) [A1], and \(F = H\) [B1]
\(\mu N = 0.35 \times 820 = 287\,\mathrm{N} > 273\,\mathrm{N}\), so it does not slip [B1]
(b) \(287 \times 4.0\sin 65^\circ = (240 + 700d)\cos 65^\circ\) [M1] [A1]
\(d = 3.17\,\mathrm{m}\) [A1]
Q: [7 marks] ★★ A rectangular plate 300 mm wide and 200 mm tall has a circular hole of diameter 80 mm whose centre is 220 mm from the left edge and 100 mm above the bottom. The plate is hung freely from its top left corner. Find the angle between its left edge and the vertical.
H: The hole is a piece with a negative area.
H: A freely hung body settles with its centroid directly below the point of suspension.
A: Areas: \(60\,000\) and \(-\pi \times 40^2 = -5027\,\mathrm{mm^2}\) [B1]
\[\bar x = \frac{60\,000 \times 150 - 5027 \times 220}{54\,973}\] [M1]
\(\bar x = 143.6\,\mathrm{mm}\) [A1] and \(\bar y = 100\,\mathrm{mm}\) by symmetry [B1]
From the top left corner the centroid is 143.6 mm across and 100 mm down [M1]
The plate swings until this line is vertical, so the left edge makes \(\tan^{-1}(143.6/100)\) [M1]
\(= 55.1^\circ\) with the vertical [A1]
Q: [8 marks] ★★★ A rectangular flap 1.2 m tall and 2.0 m wide closes an opening in the side of a water tank. Its hinge is along its top edge, 0.80 m below the water surface. A catch at the bottom edge holds it shut. Find the force on the catch and on the hinge. Take \(\rho = 1000\,\mathrm{kg\,m^{-3}}\).
H: The pressure is not zero at the top of the flap: the load is a trapezium.
H: Split it into a rectangle (the top pressure) and a triangle (the rise), and take moments about the hinge.
A: Pressure at top \(7.85\,\mathrm{kPa}\), at bottom \(19.6\,\mathrm{kPa}\) [B1]
Rectangle: \(7.848 \times 2.0 \times 1.2 = 18.8\,\mathrm{kN}\), \(0.60\,\mathrm{m}\) below the hinge [M1] [A1]
Triangle: \(\tfrac12 \times 11.77 \times 2.0 \times 1.2 = 14.1\,\mathrm{kN}\), \(0.80\,\mathrm{m}\) below the hinge [M1] [A1]
Moments about the hinge: \(R \times 1.2 = 18.84 \times 0.60 + 14.13 \times 0.80\) [M1]
catch force \(R = 18.8\,\mathrm{kN}\) [A1]
hinge force \(= 32.96 - 18.84 = 14.1\,\mathrm{kN}\) [A1]
Q: [9 marks] ★★★ A horizontal jib (the arm of a small crane) 3.0 m long, weighing 1.2 kN, is pinned to a post. A cable from its free end makes 30° with the jib. A trolley and load of 8.0 kN runs along it at distance \(x\) from the pin. (a) Show that the tension is \(T = (8x + 1.8)/1.5\) kN. (b) Choose a cable from working loads of 12, 16 and 20 kN. (c) Find the pin force with the trolley at the free end.
H: Take moments about the pin so that the pin force drops out.
H: The tension is largest when the trolley is furthest from the pin.
A: (a) \(T\sin 30^\circ \times 3.0 = 8x + 1.2 \times 1.5\) [M1] [A1]
so \(1.5T = 8x + 1.8\) [A1]
(b) Largest at \(x = 3.0\): \(T = 17.2\,\mathrm{kN}\) [A1], so choose 20 kN [B1]
(c) \(H = 17.2\cos 30^\circ = 14.9\,\mathrm{kN}\) [M1]
\(V = 8.0 + 1.2 - 17.2\sin 30^\circ = 0.60\,\mathrm{kN}\) [M1] [A1]
The pin force is \(14.9\,\mathrm{kN}\), almost horizontal, pushing the jib away from the post. [B1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ Three identical uniform bricks of length \(L\) are stacked at the edge of a table, each sticking out beyond the one below. (a) Find the largest distance the far end of the top brick can reach beyond the table edge without the stack falling. (b) Give the value for bricks 215 mm long.
H: Start from the top. The top brick's weight must act no further out than the edge of the brick below.
H: Then treat the top two bricks together, and find where their combined centroid is.
A: (a) The top brick can overhang the one below by \(\tfrac L2\). [B1]
Measure from the far end of the top brick back towards the table: the weights of the top two bricks act \(\tfrac L2\) and \(L\) from it, so their centroid is \(\tfrac{3L}{4}\) from it [M1]. So the second brick sticks out \(\tfrac{3L}{4} - \tfrac L2 = \tfrac L4\) beyond the third [A1].
The three bricks have centroids \(\tfrac L2\), \(L\) and \(\tfrac{3L}{4} + \tfrac L2 = \tfrac{5L}{4}\) from the far end, whose average is \(\tfrac{11L}{12}\) [M1]
So the far end is \(\tfrac{11L}{12}\) beyond the table edge [A1]
(b) \(\tfrac{11}{12} \times 215 = 197\,\mathrm{mm}\) [B1]
Q: [6 marks] ★★★ A uniform ladder rests on a rough floor (\(\mu_f = 0.35\)) and against a rough wall (\(\mu_w = 0.25\)). Find the smallest angle to the floor at which it can rest without slipping, and compare it with a smooth wall.
H: At the limit friction is limiting at both ends. The ladder is about to slide down the wall, so wall friction acts upwards.
H: Write \(N_w = \mu_f N_f\) and \(N_f + \mu_w N_w = W\), then take moments about the foot.
A: Horizontal: \(N_w = \mu_f N_f\). Vertical: \(N_f + \mu_w N_w = W\), so \(N_f = \dfrac{W}{1 + \mu_f\mu_w}\) [M1]
Moments about the foot: \(N_w L\sin\theta + \mu_w N_w L\cos\theta = W \tfrac L2 \cos\theta\) [M1]
\[\tan\theta = \frac{W}{2N_w} - \mu_w = \frac{1 - \mu_f\mu_w}{2\mu_f}\] [A1]
\(\tan\theta = 1.304\), so \(\theta = 52.5^\circ\) [A1]
With a smooth wall \(\tan\theta = \dfrac{1}{2\mu_f}\), so \(\theta = 55.0^\circ\) [B1]. The wall friction buys only 2.5°; the floor matters far more. [B1]
:::

:::quiz
? Which force belongs on the free-body diagram of a ladder leaning on a wall?
- The push of the ladder on the wall
- The push of the ladder on the floor
+ The push of the wall on the ladder
- The weight of the wall on the floor
> Only forces acting on the chosen body are drawn. The pushes of the ladder on the wall and floor belong to their diagrams.

? A couple of 36 N m acts on a plate. What is its moment about a corner 1 m away from the two forces?
+ Still 36 N m
- 36 N m less a moment for the distance
- Zero, because the forces cancel
- It depends on which corner is chosen
> A couple has zero resultant force and the same moment about every point.

? A roller sits on a surface sloped at 20° to the horizontal. In which direction is its force?
- Vertically upwards
- Along the slope, up the hill
- Horizontally away from the slope
+ At right angles to the slope
> A roller can only stop movement into or out of its surface, so its force is normal to that surface.

? A 200 N box rests on a floor with μ = 0.5 and is pushed with 60 N without moving. What is the friction force?
- 100 N
+ 60 N
- 200 N
- 40 N
> The box is in equilibrium, so friction equals the push. 100 N is only the most it could supply.

? A curved link has a pin at each end and no other load. In which direction is the force in it?
- Along the curve at each end
- Vertical at both ends
+ Along the line joining the pins
- At right angles to that line
> It is a two-force member: the two forces must be equal, opposite and on the same line, which is the line through the pins.

? Where does the resultant of a triangular load act?
+ One third of the length from the large end
- At the middle of the length
- One third of the length from the zero end
- At the large end of the load
> It acts at the centroid of the load triangle, which is nearer the end where the load is greater.

? A body is held by three non-parallel forces. What must be true of them?
- All three are equal in size
- They act at one point on the body
- Two of them are at right angles
+ Their lines of action meet at a point
> Take moments about where two lines cross: the third force must pass through the same point. The points of application can be anywhere on those lines.

? A beam rests on three rollers on flat ground and carries only vertical loads. What is it?
- Statically determinate
+ A mechanism
- A two-force member
- Rigidly fixed
> Three unknowns, but all vertical: nothing stops it sliding sideways. It only stays put while no sideways force acts.
:::

:::checklist What you can now do
- [ ] I can isolate a body and draw a complete free-body diagram.
- [ ] I can state what forces and moments a roller, pin, fixed support, cable and surface can supply.
- [ ] I can write and solve the three equations of equilibrium, and check them with another moment.
- [ ] I can work with couples and move a force to another point.
- [ ] I can find the centroid of a composite shape and replace a distributed load by its resultant.
- [ ] I can use friction, and decide whether a body slides or topples.
- [ ] I can recognise two-force and three-force members and use them.
- [ ] I can say whether a structure is determinate, indeterminate or a mechanism.
:::

## Limits of the model

- Bodies are rigid: the small changes in shape under load are ignored, which [Stress, strain and safety factors](#eng.stress) takes up.
- Friction is a single constant \(\mu\). Real surfaces vary with dirt, water, speed and time.
- Everything is in one plane. Real frames, cranes and cabinets need three dimensions, with six equations for one body.
- Loads are applied slowly. A dropped or swinging load can produce much larger forces.

:::recap
- Equilibrium: \(\sum F_x = 0\), \(\sum F_y = 0\), \(\sum M = 0\). Three equations find three unknowns.
- Draw the free-body diagram first: one body, every force **on** it, including its weight.
- Supports give forces only where they stop motion: roller 1, pin 2, fixed 3, cable 1, rough surface 2.
- Moment = force × perpendicular distance. A couple has the same moment about every point.
- Two-force members act along the line of their two points; three forces in equilibrium are concurrent (their lines meet at one point) or parallel.
- Composite centroid: \(\bar x = \sum A_i x_i / \sum A_i\). Triangular load: \(\tfrac12 wL\) at \(\tfrac13 L\) from the big end.
- \(F \le \mu N\), with equality only when sliding or about to slide. Compare sliding with toppling.
- Count unknowns against equations, and check that the supports are well placed.
:::

:::links
- practise: [Equilibrium of rigid bodies](https://engineeringstatics.org/Chapter_05.html) · Engineering Statics · an open textbook chapter with interactive questions that mark themselves
- practise: [Centroids](https://engineeringstatics.org/Chapter_07.html) · Engineering Statics · composite shapes and distributed loads with worked practice
- watch: [The Efficient Engineer](https://efficientengineer.com/topics/) · The Efficient Engineer · short animated videos on statics and mechanics
- explore: [Balancing Act](https://phet.colorado.edu/en/simulations/balancing-act) · PhET · feel moments by placing masses on a beam
- practise: [Isaac Science](https://isaacscience.org/) · Isaac Science · mechanics problems with hints, at A Level and beyond

Links checked 23 December 2026.
:::

Next: [Trusses and frames](#eng.trusses)

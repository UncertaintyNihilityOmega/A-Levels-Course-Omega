@chapter eng.beams
@title Beams: shear force and bending moment
@level a2
@paper First-year degree: structures · BTEC Unit 1 (static systems) · H404 section 6.3
@time 7–9 hours
@summary Every floor, bridge, wing and shelf is a beam. You will find the hidden forces inside a beam, the shear force \(V\) and the bending moment \(M\), draw how they vary along its length, and find the one section where the beam is most likely to break.

:::why
A beam does not usually fail where the load sits. It fails where the **bending moment** inside it is largest, and that place is often somewhere else. The two diagrams in this chapter show you where to look. Structural engineers, aircraft designers and machine designers all draw them before they choose a single size.
:::

## Before you start

You need moments and equilibrium from [Forces, density and pressure](#phys.forces) and [Statics: forces, moments and free-body diagrams](#eng.statics), and simple calculus from [Differentiation](#math.p1.diff) and [Integration](#math.p1.integ).

:::try Warm-up
Q: (#phys.forces) A 40 N force acts at right angles to a spanner, 0.30 m from the nut. Find its moment about the nut.
A: Moment = force × perpendicular distance \(= 40 \times 0.30 = 12\,\mathrm{N\,m}\).
Q: (#phys.forces) A light plank 3.0 m long rests on a support at each end. A 60 N load hangs from its middle. Find the force from each support.
A: By symmetry each support carries half: 30 N upwards.
Q: (#math.p1.diff) Find the greatest value of \(y = 12x - 3x^2\).
A: \(\dfrac{\mathrm dy}{\mathrm dx} = 12 - 6x = 0\) gives \(x = 2\), so \(y = 24 - 12 = 12\).
:::

## What a beam does

Put a ruler across the gap between two books and press down on the middle. The load is in the middle, but the support comes from the ends. The ruler carries the load **sideways** to where it can be held up. That is the job of a beam.

:::def Beam
A long, slender member that carries loads acting across its length (at right angles to it) and passes them to its supports.
:::

How the beam is held matters as much as the load. Three arrangements cover most of this chapter.

:::def Simply supported beam
A beam resting on a pin at one support and a roller at the other. Both supports push on the beam, but neither can stop its ends from tilting.
:::

:::def Cantilever
A beam built in rigidly at one end and free at the other. The built-in end supplies a force and also a moment that stops the beam from tilting.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 292" role="img" aria-label="Three beams. Simply supported: pin at one end, roller at the other, point load W. Overhanging: supports at A and B with the beam continuing past B, uniformly distributed load w. Cantilever: built into a wall at the left end, point load W at the free end."><text class="tl tb" x="165" y="16" text-anchor="middle">Simply supported</text><path class="ln thick" d="M50 62L280 62"/><path class="f2 s-ink sw1" d="M50 62L42 75L58 75Z"/><path class="ln thin" d="M37 75L63 75"/><circle class="f2 s-ink sw1" cx="280" cy="68.5" r="6"/><path class="ln thin" d="M267 75L293 75"/><path class="c1 sw2" d="M165 28L165 58" marker-end="url(#ahs)"/><text class="tl" x="178" y="40">W</text><text class="tl" x="30" y="76" text-anchor="middle">A</text><text class="tl" x="302" y="76" text-anchor="middle">B</text><text class="tl tb" x="165" y="112" text-anchor="middle">Overhanging</text><path class="ln thick" d="M50 160L280 160"/><path class="f2 s-ink sw1" d="M50 160L42 173L58 173Z"/><path class="ln thin" d="M37 173L63 173"/><circle class="f2 s-ink sw1" cx="215" cy="166.5" r="6"/><path class="ln thin" d="M202 173L228 173"/><path class="c2" d="M50 143L280 143"/><path class="c2" d="M50 143L50 156" marker-end="url(#ahs)"/><path class="c2" d="M96 143L96 156" marker-end="url(#ahs)"/><path class="c2" d="M142 143L142 156" marker-end="url(#ahs)"/><path class="c2" d="M188 143L188 156" marker-end="url(#ahs)"/><path class="c2" d="M234 143L234 156" marker-end="url(#ahs)"/><path class="c2" d="M280 143L280 156" marker-end="url(#ahs)"/><text class="tl" x="296" y="146">w</text><text class="tl" x="30" y="174" text-anchor="middle">A</text><text class="tl" x="237" y="174" text-anchor="middle">B</text><text class="tl tb" x="165" y="204" text-anchor="middle">Cantilever</text><path class="ln thick" d="M50 230L50 274"/><path class="ln thin" d="M50 230l-8 7M50 238l-8 7M50 246l-8 7M50 254l-8 7M50 262l-8 7"/><path class="ln thick" d="M50 252L280 252"/><path class="c1 sw2" d="M280 218L280 248" marker-end="url(#ahs)"/><text class="tl" x="291" y="230">W</text><text class="ts" x="165" y="280" text-anchor="middle">free to move at the right-hand end</text></svg><figcaption>Three common beams. A pin or roller lets the beam tilt; a built-in end does not.</figcaption></figure>
:::

An **overhanging** beam is simply supported, but it carries on past one or both of its supports, like a diving board bolted down near the middle.

Loads come in two kinds here. A **point load** (in kN) acts at one place, such as a column standing on the beam or a wheel. The other kind is spread out.

:::def Uniformly distributed load (UDL)
A load spread evenly along a length of beam, given as a force per metre, \(w\), in \(\mathrm{kN\,m^{-1}}\). Its total is \(w \times\) (loaded length).
:::

Snow, water in a trough, a brick wall and the beam's own weight are all close to uniform. A steel beam with a mass of 25.1 kg per metre has a weight of \(25.1 \times 9.81 = 246\,\mathrm{N}\) per metre, so \(w = 0.246\,\mathrm{kN\,m^{-1}}\).

## Step 1: find the reactions

Nothing inside the beam can be found until you know every force outside it. The forces from the supports are called **reactions**. For a beam in equilibrium two conditions are enough:

- the upward forces equal the downward forces;
- the anticlockwise moments about any point equal the clockwise moments about that point.

A UDL needs one extra idea. For equilibrium of the **whole** beam, a UDL acts like a single force equal to its total, placed at the middle of the loaded length (its centre of mass).

:::key Finding the reactions
1. Replace each UDL by its total load \(w \times\) length at the middle of the loaded length.
2. Take moments about one support. Its own reaction has no moment there, so only one unknown is left.
3. Balance the vertical forces to find the other reaction.
4. Check by taking moments about the other support.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 142" role="img" aria-label="Beam AB, 8 metres long, on a pin at A and a roller at B, carrying 3 kilonewtons per metre along its whole length and a 10 kilonewton point load 2 metres from A. Upward reactions R A and R B at the supports."><path class="ln thick" d="M40 72L296 72"/><path class="f2 s-ink sw1" d="M40 72L32 85L48 85Z"/><path class="ln thin" d="M27 85L53 85"/><circle class="f2 s-ink sw1" cx="296" cy="78.5" r="6"/><path class="ln thin" d="M283 85L309 85"/><path class="c2" d="M40 55L296 55"/><path class="c2" d="M40 55L40 68" marker-end="url(#ahs)"/><path class="c2" d="M82.7 55L82.7 68" marker-end="url(#ahs)"/><path class="c2" d="M125.3 55L125.3 68" marker-end="url(#ahs)"/><path class="c2" d="M168 55L168 68" marker-end="url(#ahs)"/><path class="c2" d="M210.7 55L210.7 68" marker-end="url(#ahs)"/><path class="c2" d="M253.3 55L253.3 68" marker-end="url(#ahs)"/><path class="c2" d="M296 55L296 68" marker-end="url(#ahs)"/><path class="c1 sw2" d="M104 22L104 68" marker-end="url(#ahs)"/><text class="tl" x="112" y="30">10 kN</text><text class="tl" x="232" y="45" text-anchor="middle">3 kN/m</text><text class="tl" x="16" y="77" text-anchor="middle">A</text><text class="tl" x="320" y="77" text-anchor="middle">B</text><path class="ln-m thin" d="M40 118L104 118"/><text class="tl" x="72" y="133" text-anchor="middle">2 m</text><path class="ln-m thin" d="M104 118L296 118"/><text class="tl" x="200" y="133" text-anchor="middle">6 m</text><path class="ln-m thin" d="M40 113L40 123"/><path class="ln-m thin" d="M104 113L104 123"/><path class="ln-m thin" d="M296 113L296 123"/><path class="c3 sw2" d="M40 108L40 91" marker-end="url(#ahs)"/><path class="c3 sw2" d="M296 108L296 91" marker-end="url(#ahs)"/><text class="tl" x="49" y="105">R<tspan class="ts" dy="3">A</tspan></text><text class="tl" x="287" y="105" text-anchor="end">R<tspan class="ts" dy="3">B</tspan></text></svg><figcaption>The beam of the first worked example: a uniformly distributed load of 3 kN/m and a point load of 10 kN.</figcaption></figure>
:::

:::eg A beam AB, 8 m long, is simply supported at its ends. It carries a UDL of \(3\,\mathrm{kN\,m^{-1}}\) over its whole length and a point load of 10 kN at 2 m from A. Find the reactions at A and B.
**Replace the UDL.** Its total is \(3 \times 8 = 24\,\mathrm{kN}\), acting at the middle, 4 m from A.

**Moments about A** (this removes \(R_A\)):
\[R_B \times 8 = 10 \times 2 + 24 \times 4 = 116\] [M1]
\(R_B = 14.5\,\mathrm{kN}\) [A1]

**Vertical forces:** \(R_A + 14.5 = 10 + 24\) [M1]
so \(R_A = 19.5\,\mathrm{kN}\) [A1]

**Check.** Moments about B: \(19.5 \times 8 = 156\), and \(10 \times 6 + 24 \times 4 = 156\). They agree. It also makes sense that A carries more, because the point load is nearer to A.
:::

:::warn The single-force trick stops at a cut
Replacing the whole UDL by one force is right for the reactions. When you cut the beam later in this chapter, use only the part of the UDL that sits on the piece you are looking at, placed at the middle of **that** piece.
:::

## What happens inside the beam

Now ask what one half of the beam does to the other half. The way to see an internal force is always the same: **imagine a cut, throw one part away, and ask what forces the thrown-away part must have been supplying.**

Cut a loaded beam at a distance \(x\) from its left end and look at the left part alone. The reaction pushes it up and the loads push it down. In general these do not balance, so the left part would shoot off and spin. It does not, so the right part must be holding it with two things:

- a vertical force along the cut face, the **shear force** \(V\);
- a turning effect on the cut face, the **bending moment** \(M\).

:::html
<figure class="fig small"><svg viewBox="0 0 340 128" role="img" aria-label="A beam cut into two parts. On the cut face of the left part the shear force V points down and the bending moment M turns anticlockwise. On the cut face of the right part V points up and M turns clockwise."><rect class="fm s-ink sw1" x="10" y="47" width="98" height="22"/><rect class="fm s-ink sw1" x="232" y="47" width="98" height="22"/><text class="ts" x="59" y="63" text-anchor="middle">left part</text><text class="ts" x="281" y="63" text-anchor="middle">right part</text><path class="c1 sw2" d="M114 40L114 86" marker-end="url(#ahs)"/><path class="c1 sw2" d="M226 76L226 30" marker-end="url(#ahs)"/><path class="c2 sw2" d="M124 79A21 21 0 0 0 124 37" marker-end="url(#ahs)"/><path class="c2 sw2" d="M216 79A21 21 0 0 1 216 37" marker-end="url(#ahs)"/><text class="tl" x="114" y="106" text-anchor="middle">V</text><text class="tl" x="226" y="20" text-anchor="middle">V</text><text class="tl" x="155" y="63" text-anchor="middle">M</text><text class="tl" x="185" y="63" text-anchor="middle">M</text><text class="ts" x="59" y="112" text-anchor="middle">cut at x</text><text class="ts" x="281" y="112" text-anchor="middle">same cut</text></svg><figcaption>Cut the beam and each part needs a force V and a moment M on its cut face. All the arrows are drawn in the positive directions; the pairs are equal and opposite.</figcaption></figure>
:::

Below, \(V\) and \(M\) are worked out as sums of the forces on the left part and of their moments. The force and moment on its cut face must balance those forces, so they point the opposite way to the sum that defines them: positive \(V\) is drawn downwards and positive \(M\) anticlockwise on the left part.

:::def Shear force, \(V\)
The internal force acting along the face of a cut section, at right angles to the beam. Its size equals the resultant of all the external forces across the beam (transverse forces) on one side of the section. Unit: N or kN.
:::

:::def Bending moment, \(M\)
The internal moment acting on the face of a cut section. Its size equals the resultant moment, about the section, of all the external forces on one side of the section. Unit: N m or kN m.
:::

:::analogy
Hold a long loaf of bread level by gripping one end. Your hand supplies an upward push (shear force) and a twist of the wrist (bending moment). Cut the loaf anywhere in your mind: the slice nearer your hand does exactly the same two jobs for the rest of the loaf.
:::

### A sign convention, and why you need one

A force of 5 kN on a cut face could act up or down, so \(V\) and \(M\) need signs. This course uses one convention everywhere. Always work with the part to the **left** of the cut.

:::key Shear force and bending moment at a section
Work with every external force to the **left** of the section.
- \(V\) = (sum of upward forces) − (sum of downward forces).
- \(M\) = sum of the moments of those forces about the section, **clockwise positive**.

An upward force on the left turns the beam clockwise about the section, so it adds to \(M\); a downward force subtracts. Positive \(M\) is **sagging**; negative \(M\) is **hogging**.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 128" role="img" aria-label="Two short lengths of beam. Sagging: ends turned up, bottom face stretched, top face squashed, M positive. Hogging: ends turned down, top face stretched, M negative."><path class="fm s-ink sw1" d="M20 43Q85 71 150 43V67Q85 95 20 67Z"/><text class="ts" x="85" y="48" text-anchor="middle">squashed</text><text class="ts" x="85" y="98" text-anchor="middle">stretched</text><text class="tl" x="85" y="118" text-anchor="middle">sagging, M &gt; 0</text><path class="fm s-ink sw1" d="M180 57Q245 29 310 57V81Q245 53 180 81Z"/><text class="ts" x="245" y="34" text-anchor="middle">stretched</text><text class="ts" x="245" y="84" text-anchor="middle">squashed</text><text class="tl" x="245" y="118" text-anchor="middle">hogging, M &lt; 0</text></svg><figcaption>Positive bending moment sags; negative bending moment hogs. The stretched side is where a concrete beam needs its steel bars.</figcaption></figure>
:::

The sign of \(M\) is not a formality. Concrete is about ten times weaker in tension than in compression, so steel bars go on the stretched side: near the bottom where a beam sags, near the top where it hogs. Put the bars on the wrong side and the beam cracks through.

:::eg For the 8 m beam above (\(R_A = 19.5\,\mathrm{kN}\), 10 kN at 2 m, UDL \(3\,\mathrm{kN\,m^{-1}}\)), find the shear force and the bending moment at 3 m from A.
Cut at \(x = 3\,\mathrm{m}\). On the left part there are three forces: 19.5 kN up at A, 10 kN down at 2 m, and \(3 \times 3 = 9\,\mathrm{kN}\) of the UDL, acting at the middle of the 3 m piece, 1.5 m from the cut.

**Shear force:** \(V = 19.5 - 10 - 9\) [M1]
\(V = 0.5\,\mathrm{kN}\) [A1]

**Bending moment** about the cut. The lever arms are 3 m, 1 m and 1.5 m:
\[M = 19.5 \times 3 - 10 \times 1 - 9 \times 1.5 = 58.5 - 10 - 13.5\] [M1]
\(M = 35.0\,\mathrm{kN\,m}\), sagging [A1]

**Check from the right-hand part.** It is 5 m long and carries \(3 \times 5 = 15\,\mathrm{kN}\) and \(R_B = 14.5\,\mathrm{kN}\). Its moment about the cut is \(14.5 \times 5 - 15 \times 2.5 = 35.0\,\mathrm{kN\,m}\). The same answer from the other side means the reactions and the section are both right.
:::

:::tip Use whichever side is easier
The right-hand part gives the same \(M\) if you count **anticlockwise** moments as positive there, and the same \(V\) if you use (downward) − (upward). When the right part has fewer forces on it, use it.
:::

## Drawing the diagrams

One section is not enough: you want the worst section. So let \(x\) vary, and plot \(V\) and \(M\) against \(x\).

:::def Shear force diagram and bending moment diagram
Graphs of the shear force \(V\) and the bending moment \(M\) against position \(x\) along the beam, drawn directly under the loading diagram and to the same length scale.
:::

:::steps
1. Find the reactions and check them.
2. Mark every place where something changes: supports, point loads, the start and end of each UDL. These cut the beam into **lengths**.
3. In each length, cut at a general distance \(x\) and write \(V\) and \(M\) as formulas in \(x\).
4. Plot them, one under the other. Label the value at every change and at every peak.
5. Check that the diagrams close: \(V\) returns to zero after the last force, and \(M\) is zero at a free end and at a simple support at the end of a beam.
:::

:::eg A light beam AB, 6 m long, is simply supported at its ends and carries 12 kN at 2 m from A. Draw the shear force and bending moment diagrams.
**Reactions.** Moments about A: \(6R_B = 12 \times 2\), so \(R_B = 4\,\mathrm{kN}\) and \(R_A = 12 - 4 = 8\,\mathrm{kN}\) [M1] [A1]

**Length 1,** \(0 < x < 2\). Only \(R_A\) is to the left of the cut:
\(V = 8\,\mathrm{kN}\) and \(M = 8x\) [B1]

**Length 2,** \(2 < x < 6\). Now \(R_A\) and the load are to the left:
\[\begin{aligned} V &= 8 - 12 = -4\,\mathrm{kN} \\ M &= 8x - 12(x - 2) = 24 - 4x \end{aligned}\] [M1] [A1]

**Key values.** At \(x = 2\), both formulas give \(M = 16\,\mathrm{kN\,m}\). At \(x = 6\), \(M = 24 - 24 = 0\). [A1]

**Check.** The two formulas for \(M\) agree where the lengths join, as they must, because a beam cannot have two different bending moments at one place. The shear force ends at \(-4\) and the reaction of 4 kN at B brings it back to zero.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 330" role="img" aria-label="Three diagrams in line. Loading: 12 kilonewtons at 2 metres on a 6 metre beam, reactions 8 at A and 4 at B. Shear force: plus 8 from 0 to 2 metres, then minus 4 to 6 metres. Bending moment: rises in a straight line from 0 to 16 kilonewton metres at 2 metres, then falls in a straight line to 0 at 6 metres."><path class="ln thick" d="M60 58L300 58"/><path class="f2 s-ink sw1" d="M60 58L52 71L68 71Z"/><path class="ln thin" d="M47 71L73 71"/><circle class="f2 s-ink sw1" cx="300" cy="64.5" r="6"/><path class="ln thin" d="M287 71L313 71"/><path class="c1 sw2" d="M140 18L140 54" marker-end="url(#ahs)"/><text class="tl" x="149" y="28">12 kN</text><path class="c3 sw2" d="M60 97L60 77" marker-end="url(#ahs)"/><path class="c3 sw2" d="M300 97L300 77" marker-end="url(#ahs)"/><text class="tl" x="68" y="95">8 kN</text><text class="tl" x="292" y="95" text-anchor="end">4 kN</text><path class="f1" d="M60 160L60 124.8L140 124.8L140 177.6L300 177.6L300 160Z"/><path class="c1 sw2" d="M60 160L60 124.8L140 124.8L140 177.6L300 177.6L300 160"/><path class="ax" d="M54 160L310 160"/><text class="tl" x="100" y="118" text-anchor="middle">+8</text><text class="tl" x="220" y="192" text-anchor="middle">−4</text><text class="tl" x="8" y="118">V / kN</text><path class="f1" d="M60 296L140 225.6L300 296Z"/><path class="c1 sw2" d="M60 296L140 225.6L300 296"/><path class="ax" d="M54 296L310 296"/><text class="tl" x="148" y="220">16</text><text class="tl" x="8" y="224">M / kN m</text><path class="ln-m thin dash" d="M140 66L140 296"/><text class="ts" x="60" y="313" text-anchor="middle">0</text><text class="ts" x="140" y="313" text-anchor="middle">2</text><text class="ts" x="220" y="313" text-anchor="middle">4</text><text class="ts" x="300" y="313" text-anchor="middle">6</text><text class="ts" x="260" y="313" text-anchor="middle">x / m</text></svg><figcaption>A 12 kN load 2 m from A on a 6 m span. The shear force is constant between loads and jumps by 12 kN at the load; the bending moment is made of straight lines and peaks under the load.</figcaption></figure>
:::

At the load itself \(V\) has no single value: it is \(+8\) just to the left and \(-4\) just to the right. A real load is spread over a small patch, so the real diagram drops very steeply instead of jumping.

Now try it yourself. The widget starts with the beam you have just solved. Slide the section along and watch \(V\) stay constant while \(M\) climbs. Then move the load to mid-span and see the peak of \(M\) grow. Last, take \(P\) down to 0, turn on the distributed load, and look at the shape of each diagram.

:::html
<div class="widget" data-w="eng-beam" data-mode="simple" data-l="6" data-p="12" data-a="2" data-u="0" data-x="1"></div>
:::

You should have found that a load at mid-span gives the largest moment (18 kN m for this beam), and that a distributed load makes \(V\) a sloping line and \(M\) a curve.

## Distributed loads

With a UDL, the load to the left of the cut grows as \(x\) grows, so \(V\) falls steadily and \(M\) curves.

:::eg A beam of span 6 m is simply supported at its ends and carries a UDL of \(5\,\mathrm{kN\,m^{-1}}\) over its whole length. Find formulas for \(V\) and \(M\), and the greatest bending moment.
**Reactions.** The total load is \(5 \times 6 = 30\,\mathrm{kN}\), shared equally: 15 kN each. [B1]

**Cut at \(x\).** To the left there is 15 kN up at distance \(x\) from the cut, and \(5x\) kN of UDL acting \(\tfrac{x}{2}\) from the cut:
\(V = 15 - 5x\) [B1]
\[M = 15x - 5x \times \frac{x}{2} = 15x - 2.5x^2\] [M1] [A1]

**Greatest \(M\).** \(\dfrac{\mathrm dM}{\mathrm dx} = 15 - 5x = 0\) at \(x = 3\,\mathrm{m}\) [M1]
\(M_{\max} = 15 \times 3 - 2.5 \times 9 = 22.5\,\mathrm{kN\,m}\) at mid-span [A1]

**Check.** \(M = 0\) at \(x = 0\) and \(M = 90 - 90 = 0\) at \(x = 6\). Compare a single 30 kN load at mid-span: each reaction is 15 kN, so \(M = 15 \times 3 = 45\,\mathrm{kN\,m}\). Spreading the load out has halved the bending moment.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 330" role="img" aria-label="Three diagrams in line. Loading: 5 kilonewtons per metre on a 6 metre beam, reactions 15 at each end. Shear force: a straight line from plus 15 at A through zero at 3 metres to minus 15 at B. Bending moment: a parabola from 0 up to 22.5 kilonewton metres at 3 metres and back to 0."><path class="ln thick" d="M60 52L300 52"/><path class="f2 s-ink sw1" d="M60 52L52 65L68 65Z"/><path class="ln thin" d="M47 65L73 65"/><circle class="f2 s-ink sw1" cx="300" cy="58.5" r="6"/><path class="ln thin" d="M287 65L313 65"/><path class="c2" d="M60 35L300 35"/><path class="c2" d="M60 35L60 48" marker-end="url(#ahs)"/><path class="c2" d="M108 35L108 48" marker-end="url(#ahs)"/><path class="c2" d="M156 35L156 48" marker-end="url(#ahs)"/><path class="c2" d="M204 35L204 48" marker-end="url(#ahs)"/><path class="c2" d="M252 35L252 48" marker-end="url(#ahs)"/><path class="c2" d="M300 35L300 48" marker-end="url(#ahs)"/><text class="tl" x="180" y="24" text-anchor="middle">5 kN/m</text><path class="c3 sw2" d="M60 91L60 71" marker-end="url(#ahs)"/><path class="c3 sw2" d="M300 91L300 71" marker-end="url(#ahs)"/><text class="tl" x="68" y="89">15 kN</text><text class="tl" x="292" y="89" text-anchor="end">15 kN</text><path class="f1" d="M60 152L60 116L300 188L300 152Z"/><path class="c1 sw2" d="M60 152L60 116L300 188L300 152"/><path class="ax" d="M54 152L310 152"/><text class="tl" x="86" y="117">+15</text><text class="tl" x="308" y="192">−15</text><text class="tl" x="4" y="113">V / kN</text><path class="f1" d="M60 296Q180 152 300 296Z"/><path class="c1 sw2" d="M60 296Q180 152 300 296"/><path class="ax" d="M54 296L310 296"/><text class="tl" x="188" y="216">22.5</text><text class="tl" x="4" y="224">M / kN m</text><path class="ln-m thin dash" d="M180 60L180 296"/><text class="ts" x="60" y="313" text-anchor="middle">0</text><text class="ts" x="180" y="313" text-anchor="middle">3</text><text class="ts" x="300" y="313" text-anchor="middle">6</text><text class="ts" x="240" y="313" text-anchor="middle">x / m</text></svg><figcaption>A uniformly distributed load of 5 kN/m on a 6 m span. V falls steadily through zero at mid-span; M is a parabola whose peak is exactly there.</figcaption></figure>
:::

## The calculus link

Look at the formulas in that example: \(M = 15x - 2.5x^2\) and \(V = 15 - 5x\). The second is the derivative of the first, and the derivative of \(V\) is \(-5\), which is minus the load per metre. This always works.

:::formula Load, shear force and bending moment
\[\frac{\mathrm dV}{\mathrm dx} = -w \qquad\qquad \frac{\mathrm dM}{\mathrm dx} = V\]
\(w\) is the downward load per metre, \(V\) the shear force and \(M\) the bending moment (sagging positive), with \(x\) measured from the left. So the **slope** of the shear force diagram is \(-w\), and the **slope** of the bending moment diagram is \(V\).
:::

:::proof Why \(\mathrm dM/\mathrm dx = V\)
Look at a short element of beam, \(\delta x\) long, between two cuts, as in the figure below.

Vertical forces balance: \(V = (V + \delta V) + w\,\delta x\), so \(\dfrac{\delta V}{\delta x} = -w\).

Moments about the right-hand face balance. \(M\) and \(V\,\delta x\) act clockwise; \(M + \delta M\) and the load, \(\tfrac{\delta x}{2}\) away, act anticlockwise:

\[M + V\,\delta x = (M + \delta M) + w\,\delta x \times \frac{\delta x}{2}\]

Rearrange and divide by \(\delta x\): \(\dfrac{\delta M}{\delta x} = V - \dfrac{w\,\delta x}{2}\).

As \(\delta x \to 0\) the last term vanishes, and \(\dfrac{\mathrm dM}{\mathrm dx} = V\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 150" role="img" aria-label="A short element of beam of length delta x. On its left face the shear force V acts up and the moment M clockwise; on its right face V plus delta V acts down and M plus delta M anticlockwise. The load w delta x acts down on top."><rect class="fm s-ink sw1" x="125" y="52" width="80" height="44"/><path class="c2" d="M128 34L202 34"/><path class="c2" d="M128 34L128 48" marker-end="url(#ahs)"/><path class="c2" d="M152.7 34L152.7 48" marker-end="url(#ahs)"/><path class="c2" d="M177.3 34L177.3 48" marker-end="url(#ahs)"/><path class="c2" d="M202 34L202 48" marker-end="url(#ahs)"/><text class="tl" x="165" y="26" text-anchor="middle">w</text><path class="c1 sw2" d="M118 96L118 50" marker-end="url(#ahs)"/><path class="c1 sw2" d="M212 52L212 98" marker-end="url(#ahs)"/><text class="tl" x="109" y="42" text-anchor="middle">V</text><text class="tl" x="222" y="112" text-anchor="middle">V + δV</text><path class="c2 sw2" d="M105 95A21 21 0 0 1 105 53" marker-end="url(#ahs)"/><path class="c2 sw2" d="M225 95A21 21 0 0 0 225 53" marker-end="url(#ahs)"/><text class="tl" x="70" y="79" text-anchor="middle">M</text><text class="tl" x="252" y="79">M + δM</text><path class="ln-m thin" d="M125 124L205 124"/><path class="ln-m thin" d="M125 119L125 129"/><path class="ln-m thin" d="M205 119L205 129"/><text class="tl" x="165" y="141" text-anchor="middle">δx</text></svg><figcaption>A short length of beam, δx long, in equilibrium. The load on it is w δx.</figcaption></figure>
:::

Three useful facts follow straight away.

:::key Reading one diagram from another
- **Peak of \(M\).** \(M\) has a local maximum or minimum where \(V = 0\), or where \(V\) jumps from one sign to the other at a point load or support.
- **Areas.** The change in \(M\) between two sections equals the **area under the shear force diagram** between them (area below the axis counts as negative).
- **Shapes.** Each kind of load leaves its own mark, as in the table.
:::

| On this length or at this point | Shear force diagram | Bending moment diagram |
|---|---|---|
| no load | horizontal line | straight line of slope \(V\) |
| point load \(P\) (down) | jumps down by \(P\) | slope changes suddenly (a corner) |
| reaction \(R\) (up) | jumps up by \(R\) | slope changes suddenly (a corner) |
| UDL \(w\) | straight line of slope \(-w\) | parabola |
| a turning moment applied at a point | no change | jumps by that moment |

The area rule is the fastest way to the greatest bending moment. You do not need a formula for \(M\) at all.

:::eg Use areas to find the greatest bending moment in the 8 m beam (\(R_A = 19.5\,\mathrm{kN}\), 10 kN at 2 m, UDL \(3\,\mathrm{kN\,m^{-1}}\)).
**Shear force values.** At A, \(V = 19.5\). Just before the load, \(V = 19.5 - 3 \times 2 = 13.5\). Just after it, \(V = 13.5 - 10 = 3.5\,\mathrm{kN}\). [M1]

**Where is \(V = 0\)?** After the load, \(V\) falls by 3 kN every metre, so it reaches zero \(\dfrac{3.5}{3} = 1.17\,\mathrm{m}\) further on, at \(x = 3.17\,\mathrm{m}\) [A1]

**Area up to there.** A trapezium from 0 to 2 m, then a triangle:
\[M_{\max} = \frac{19.5 + 13.5}{2} \times 2 + \frac12 \times \frac{3.5}{3} \times 3.5\] [M1]
\(= 33.0 + 2.04 = 35.0\,\mathrm{kN\,m}\) [A1]

**Check.** The earlier cut at 3 m gave \(V = 0.5\,\mathrm{kN}\) and \(M = 35.0\,\mathrm{kN\,m}\). A small positive \(V\) there means \(M\) was still rising, but only just. Note that the greatest \(M\) is **not** under the 10 kN load, where \(M = 33.0\,\mathrm{kN\,m}\).
:::

## Cantilevers and overhangs

### Cantilevers

A cantilever has one support, so the wall must supply both a force and a moment. Everything to the left of a cut includes that wall moment, which is easy to forget. There is a shortcut: work from the **free end**, where nothing is unknown.

:::eg A balcony beam is a cantilever 1.5 m long, built into a wall at its left end. It carries a UDL of \(4\,\mathrm{kN\,m^{-1}}\) and a railing load of 2 kN at the tip. Find the shear force and the bending moment at the wall, and say where steel bars are needed if the beam is concrete.
**Shear force at the wall.** The wall holds up everything: \(V = 4 \times 1.5 + 2 = 8\,\mathrm{kN}\) [M1] [A1]

**Bending moment at the wall.** Take moments of the loads about the wall. The UDL totals 6 kN and acts 0.75 m away:
\[2 \times 1.5 + 6 \times 0.75 = 3 + 4.5 = 7.5\,\mathrm{kN\,m}\] [M1]
The loads bend the tip down, so the beam hogs: \(M = -7.5\,\mathrm{kN\,m}\) [A1]

**Decision.** Hogging stretches the **top** face, so the main bars go near the top, and they must run well into the wall, where \(M\) is greatest. [B1]

**Check.** From the wall, \(M = -7.5 + 8x - 2x^2\). At the free end, \(x = 1.5\): \(-7.5 + 12 - 4.5 = 0\), as a free end must be.
:::

:::warn Nothing is zero at a wall
\(M = 0\) at a simple support at the end of a beam, and at a free end. At a built-in end the moment is usually the **largest** in the whole beam.
:::

### Overhanging beams

When a beam carries on past a support, the overhang pulls the beam down on the far side, so it hogs over that support and sags between the supports. Somewhere in between, \(M\) passes through zero.

:::def Point of contraflexure
A section where the bending moment is zero and changes sign, so the beam changes from sagging to hogging. (Also called a point of inflexion of the bent beam.)
:::

:::eg A beam ABC is 8 m long, with supports at A (\(x = 0\)) and B (\(x = 6\,\mathrm{m}\)). It carries a UDL of \(4\,\mathrm{kN\,m^{-1}}\) over its whole length and 2 kN at the free end C. Find the greatest sagging and hogging moments and the point of contraflexure.
**Reactions.** The UDL totals 32 kN at 4 m. Moments about A: \(6R_B = 32 \times 4 + 2 \times 8 = 144\) [M1]
so \(R_B = 24\,\mathrm{kN}\) and \(R_A = 34 - 24 = 10\,\mathrm{kN}\) [A1]

**Between A and B:** \(V = 10 - 4x\) and \(M = 10x - 2x^2\) [M1] [A1]

**Greatest sagging.** \(V = 0\) at \(x = 2.5\,\mathrm{m}\): \(M = 25 - 12.5 = 12.5\,\mathrm{kN\,m}\) [A1]

**Greatest hogging,** over B. From the free end: \(M_B = -(2 \times 2 + 8 \times 1) = -12\,\mathrm{kN\,m}\) [M1] [A1]

**Contraflexure.** \(10x - 2x^2 = 0\) gives \(x = 0\) (the end support) or \(x = 5\,\mathrm{m}\) [A1]

**Check.** The formula for the first length gives \(M_B = 60 - 72 = -12\,\mathrm{kN\,m}\), the same as from the free end.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 352" role="img" aria-label="Overhanging beam with supports at 0 and 6 metres and a free end at 8 metres, carrying 4 kilonewtons per metre and 2 kilonewtons at the tip. Shear force: from plus 10 at A down to minus 14 just before B, up to plus 10 just after B, down to plus 2 at the tip. Bending moment: up to 12.5 at 2.5 metres, zero at 5 metres, minus 12 at B, back to zero at the tip."><path class="ln thick" d="M56 52L304 52"/><path class="f2 s-ink sw1" d="M56 52L48 65L64 65Z"/><path class="ln thin" d="M43 65L69 65"/><circle class="f2 s-ink sw1" cx="242" cy="58.5" r="6"/><path class="ln thin" d="M229 65L255 65"/><path class="c2" d="M56 35L304 35"/><path class="c2" d="M56 35L56 48" marker-end="url(#ahs)"/><path class="c2" d="M97.3 35L97.3 48" marker-end="url(#ahs)"/><path class="c2" d="M138.7 35L138.7 48" marker-end="url(#ahs)"/><path class="c2" d="M180 35L180 48" marker-end="url(#ahs)"/><path class="c2" d="M221.3 35L221.3 48" marker-end="url(#ahs)"/><path class="c2" d="M262.7 35L262.7 48" marker-end="url(#ahs)"/><path class="c2" d="M304 35L304 48" marker-end="url(#ahs)"/><text class="tl" x="149" y="24" text-anchor="middle">4 kN/m</text><path class="c1 sw2" d="M304 10L304 48" marker-end="url(#ahs)"/><text class="tl" x="296" y="20" text-anchor="end">2 kN</text><path class="c3 sw2" d="M56 91L56 71" marker-end="url(#ahs)"/><path class="c3 sw2" d="M242 91L242 71" marker-end="url(#ahs)"/><text class="tl" x="64" y="89">10 kN</text><text class="tl" x="234" y="89" text-anchor="end">24 kN</text><path class="f1" d="M56 152L56 122L242 194L242 122L304 146L304 152Z"/><path class="c1 sw2" d="M56 152L56 122L242 194L242 122L304 146L304 152"/><path class="ax" d="M50 152L314 152"/><text class="tl" x="80" y="122">+10</text><text class="tl" x="230" y="209" text-anchor="middle">−14</text><text class="tl" x="256" y="116">+10</text><text class="tl" x="312" y="141">+2</text><text class="tl" x="4" y="113">V / kN</text><path class="f1" d="M56 272Q149 170 242 312.8Q273 278.8 304 272Z"/><path class="c1 sw2" d="M56 272Q149 170 242 312.8Q273 278.8 304 272"/><path class="ax" d="M50 272L314 272"/><text class="tl" x="133.5" y="221" text-anchor="middle">12.5</text><text class="tl" x="226" y="317" text-anchor="end">−12</text><text class="tl" x="4" y="224">M / kN m</text><circle class="fi" cx="211" cy="272" r="3.5"/><path class="ln-m thin" d="M56 326L56 331"/><text class="ts" x="56" y="344" text-anchor="middle">0</text><path class="ln-m thin" d="M211 326L211 331"/><text class="ts" x="211" y="344" text-anchor="middle">5</text><path class="ln-m thin" d="M242 326L242 331"/><text class="ts" x="242" y="344" text-anchor="middle">6</text><path class="ln-m thin" d="M304 326L304 331"/><text class="ts" x="304" y="344" text-anchor="middle">8</text><path class="ln-m thin" d="M56 326L304 326"/><text class="ts" x="149" y="344" text-anchor="middle">x / m</text><text class="tl" x="209" y="260">M = 0</text></svg><figcaption>The overhanging beam. The bending moment is zero at 5 m, where the beam changes from sagging to hogging: the point of contraflexure.</figcaption></figure>
:::

The next widget holds the same beam. Move support B towards the middle and watch the sagging moment shrink while the hogging moment grows. Try to find the position of B that makes the two equal: that is the most economical place for it, and one of the stretch problems below asks for the exact answer in a similar case.

:::html
<div class="widget" data-w="eng-beam" data-mode="overhang" data-l="8" data-p="2" data-a="8" data-u="4" data-b="6" data-x="5"></div>
:::

:::story The people who explained a bridge
In 1887 Benjamin Baker explained his design for the Forth Bridge with a living model. Two men sat on chairs with their arms stretched out, holding sticks that ran back down to the chair seats. A third man, the Japanese engineer Kaichi Watanabe, sat on a board hung between them, and piles of bricks held down the outer ends. The men's arms were pulled and the sticks were pushed: a cantilever, balanced on each side of its support. The bridge opened in 1890 and still carries trains.
:::

## Standard results and superposition

Five cases come up so often that engineers remember them. Derive each one once yourself with the methods above, then use it.

| Beam and load | Greatest \(\lvert V\rvert\) | Greatest \(\lvert M\rvert\) | Where |
|---|---|---|---|
| Simply supported, \(P\) at mid-span | \(\dfrac{P}{2}\) | \(\dfrac{PL}{4}\) | under the load |
| Simply supported, \(P\) at \(a\) from one end, \(b\) from the other | \(\dfrac{Pb}{L}\) if \(b > a\) | \(\dfrac{Pab}{L}\) | under the load |
| Simply supported, UDL \(w\) | \(\dfrac{wL}{2}\) | \(\dfrac{wL^2}{8}\) | mid-span |
| Cantilever, \(P\) at the free end | \(P\) | \(PL\) | at the wall (hogging) |
| Cantilever, UDL \(w\) | \(wL\) | \(\dfrac{wL^2}{2}\) | at the wall (hogging) |

:::key Superposition
If a beam stays elastic and bends only a little, the effect of several loads together is the sum of the effects of each load alone. So bending moments at the **same section** can be added.
:::

For example, a simply supported beam of span \(L\) with a UDL \(w\) and a mid-span load \(P\) has its greatest moment at mid-span for both loads, so \(M_{\max} = \dfrac{wL^2}{8} + \dfrac{PL}{4}\). Take care: you may add two maximum values only if they occur at the same place. For the 8 m beam with its load at 2 m, the greatest UDL moment (24.0 kN m, at 4 m) and the greatest point-load moment (15.0 kN m, at 2 m) add to 39.0 kN m, but the true maximum is only 35.0 kN m.

Doubling a span is expensive. With the same \(w\), \(\dfrac{wL^2}{8}\) becomes **four** times as large. That is why long bridges are rarely plain beams.

## Moving loads and a design decision

A hoist, a train or a crowd can stop anywhere, so a designer asks: where is the worst place for the load to be?

:::proof The worst position for one moving load
Let the load \(P\) be at distance \(a\) from A on a span \(L\). The greatest moment is under the load, \(M = \dfrac{Pa(L - a)}{L}\).

\(\dfrac{\mathrm dM}{\mathrm da} = \dfrac{P}{L}(L - 2a) = 0\) when \(a = \dfrac{L}{2}\), and the second derivative \(-\dfrac{2P}{L}\) is negative, so this is a maximum.

So the worst place for bending is **mid-span**, where \(M = \dfrac{PL}{4}\). The worst place for shear is right beside a support, where \(V\) approaches \(P\).
:::

:::eg A workshop hoist runs along a steel beam that spans 5.0 m between walls (treat it as simply supported). The hoist and its greatest load weigh 20 kN, and the beam weighs \(0.50\,\mathrm{kN\,m^{-1}}\). The design rule is to multiply all loads by 1.5. A supplier lists three beams with safe bending moments of 22, 30 and 45 kN m. Which should you choose?
**Worst case for bending:** the hoist at mid-span, where the beam's own weight also gives its greatest moment, so the two maxima add. [B1]

\[M = \frac{PL}{4} + \frac{wL^2}{8} = \frac{20 \times 5.0}{4} + \frac{0.50 \times 5.0^2}{8} = 25 + 1.56 = 26.6\,\mathrm{kN\,m}\] [M1] [A1]

**With the safety factor:** \(1.5 \times 26.56 = 39.8\,\mathrm{kN\,m}\) [A1]

**Decision.** The 30 kN m beam would carry the plain 26.6 kN m but fails the design rule. Choose the 45 kN m beam. [B1]

**Check the shear too.** With the hoist beside a support, \(V = 20 + \dfrac{0.50 \times 5.0}{2} = 21.3\,\mathrm{kN}\), or 31.9 kN with the factor. The supplier's shear figure should be compared with this before ordering.
:::

Where do numbers like "45 kN m" come from? They come from the shape of the cross-section and the strength of the material. You will calculate them yourself in [Bending stress and deflection](#eng.bending).

:::exam Setting out a beam question
- Draw the beam with every force on it, and write the reactions on it as soon as you have them.
- State the direction of a moment in words: "clockwise about A".
- Give the size, the sign or the word (sagging or hogging) **and the position** of the greatest bending moment. A value with no position is half an answer.
- On a diagram, label the value at each change and at each peak. Mark straight lines and curves clearly.
- Do the ten-second check: does \(M\) go to zero at simple end supports and at free ends?
:::

:::board
Unit 1 of the Pearson BTEC National in Engineering (Extended Certificate) covers simply supported beams with point loads, UDLs and mixtures of the two. Cantilevers, overhanging beams and the calculus link in this chapter go further than that unit and prepare you for a first-year degree course.
:::

:::eg Spot the error: a simply supported beam of span 5 m carries a UDL of \(6\,\mathrm{kN\,m^{-1}}\). Find the bending moment 2 m from the left-hand support.
A student wrote this answer.

Line 1: total load \(= 6 \times 5 = 30\,\mathrm{kN}\), so \(R_A = 15\,\mathrm{kN}\)

Line 2: load to the left of the section \(= 6 \times 2 = 12\,\mathrm{kN}\)

Line 3: \(M = 15 \times 2 - 12 \times 2 = 6\,\mathrm{kN\,m}\)

Lines 1 and 2 are correct [B1] [B1]. **Line 3 is wrong: the 12 kN is spread over the 2 m piece, so it acts at the middle of that piece, 1 m from the section, not 2 m.** The method for the moment is wrong, so it earns [M0] [A0].

Correct working: \(M = 15 \times 2 - 12 \times 1\) [M1]
\(= 18\,\mathrm{kN\,m}\), sagging [A1]

Check: the greatest moment is \(\dfrac{wL^2}{8} = \dfrac{6 \times 25}{8} = 18.75\,\mathrm{kN\,m}\) at 2.5 m, so 18 kN m half a metre away is sensible and 6 kN m is not.
:::

:::try Practice
Q: A light simply supported beam of span 4 m carries 10 kN at 1 m from the left-hand end A. Find the reactions and the greatest bending moment.
A: Moments about A: \(4R_B = 10\), so \(R_B = 2.5\,\mathrm{kN}\) and \(R_A = 7.5\,\mathrm{kN}\). The greatest moment is under the load: \(M = 7.5 \times 1 = 7.5\,\mathrm{kN\,m}\). Check with \(\dfrac{Pab}{L} = \dfrac{10 \times 1 \times 3}{4} = 7.5\).
Q: A simply supported beam of span 5 m carries a UDL of \(8\,\mathrm{kN\,m^{-1}}\). Find \(V\) and \(M\) at 1 m from one end, and the greatest \(M\).
A: Each reaction is \(\tfrac12 \times 40 = 20\,\mathrm{kN}\). At 1 m: \(V = 20 - 8 = 12\,\mathrm{kN}\) and \(M = 20 \times 1 - 8 \times 0.5 = 16\,\mathrm{kN\,m}\). Greatest \(M = \dfrac{8 \times 25}{8} = 25\,\mathrm{kN\,m}\) at mid-span.
Q: A light cantilever 2 m long, built in at its left end, carries 3 kN at its free end. Find \(M\) at the wall and at 0.5 m from the free end.
A: At the wall \(M = -3 \times 2 = -6\,\mathrm{kN\,m}\). At 0.5 m from the free end \(M = -3 \times 0.5 = -1.5\,\mathrm{kN\,m}\). Both are hogging.
Q: A light beam of span 10 m is simply supported at A and B. It carries 6 kN at 2 m and 14 kN at 6 m from A. Find the shear force in each length and the bending moment under each load.
A: \(10R_B = 6 \times 2 + 14 \times 6 = 96\), so \(R_B = 9.6\,\mathrm{kN}\) and \(R_A = 10.4\,\mathrm{kN}\).
\(V\) is \(+10.4\), then \(+4.4\), then \(-9.6\,\mathrm{kN}\).
Under the 6 kN load, \(M = 10.4 \times 2 = 20.8\,\mathrm{kN\,m}\). By areas, under the 14 kN load \(M = 20.8 + 4.4 \times 4 = 38.4\,\mathrm{kN\,m}\). Check from B: \(9.6 \times 4 = 38.4\).
Q: The shear force diagram of a light simply supported beam is \(+9\,\mathrm{kN}\) from 0 to 3 m, then \(-6\,\mathrm{kN}\) from 3 m to 7.5 m. Describe the load and find the greatest bending moment.
A: The diagram drops by \(9 + 6 = 15\,\mathrm{kN}\) at 3 m, so there is one point load of 15 kN there. The greatest \(M\) is the area up to 3 m: \(9 \times 3 = 27\,\mathrm{kN\,m}\). Check: the area after it is \(-6 \times 4.5 = -27\), so \(M\) returns to zero.
Q: A simply supported beam of span 6 m carries a UDL of \(6\,\mathrm{kN\,m^{-1}}\) on its left half only. Find the position and size of the greatest bending moment.
A: The load is 18 kN acting 1.5 m from the left end. \(6R_B = 18 \times 1.5\), so \(R_B = 4.5\,\mathrm{kN}\) and \(R_A = 13.5\,\mathrm{kN}\).
\(V = 13.5 - 6x = 0\) at \(x = 2.25\,\mathrm{m}\), which is inside the loaded half.
\(M = \tfrac12 \times 2.25 \times 13.5 = 15.2\,\mathrm{kN\,m}\).
Q: A light beam ABC has supports at A (\(x = 0\)) and B (\(x = 4\,\mathrm{m}\)) and a free end C at \(x = 5\,\mathrm{m}\). It carries 8 kN at \(x = 2\,\mathrm{m}\) and 4 kN at C. Find the moments under the 8 kN load and at B, and the point of contraflexure.
A: \(4R_B = 8 \times 2 + 4 \times 5 = 36\), so \(R_B = 9\,\mathrm{kN}\) and \(R_A = 3\,\mathrm{kN}\).
Under the 8 kN load \(M = 3 \times 2 = 6\,\mathrm{kN\,m}\). At B, from the free end, \(M = -4 \times 1 = -4\,\mathrm{kN\,m}\).
Between them \(V = 3 - 8 = -5\,\mathrm{kN}\), so \(M = 6 - 5(x - 2) = 0\) at \(x = 3.2\,\mathrm{m}\).
Q: A simply supported beam of span 8 m carries a UDL of \(2\,\mathrm{kN\,m^{-1}}\) and 5 kN at mid-span. Use superposition to find the greatest bending moment.
A: Both maxima are at mid-span: \(\dfrac{2 \times 64}{8} + \dfrac{5 \times 8}{4} = 16 + 10 = 26\,\mathrm{kN\,m}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by the bending moment at a section of a beam. State the value of the shear force at a section, away from any point load, where the bending moment is a maximum.
A: The resultant moment about the section [B1] of all the external forces on one side of the section [B1]. The shear force there is zero. [B1]
Q: [4 marks] ★ A bookshelf rests on brackets 0.90 m apart, one at each end. The books and the shelf together weigh \(250\,\mathrm{N\,m^{-1}}\). Calculate the force on each bracket and the greatest bending moment in the shelf.
A: Total load \(= 250 \times 0.90 = 225\,\mathrm{N}\) [M1], so each bracket carries 113 N (112.5 N) [A1].
\(M_{\max} = \dfrac{wL^2}{8} = \dfrac{250 \times 0.90^2}{8}\) [M1]
\(= 25.3\,\mathrm{N\,m}\) at the middle of the shelf [A1]
Q: [8 marks] ★★ A footbridge spans 12 m and is simply supported at A and B. It weighs \(4.0\,\mathrm{kN\,m^{-1}}\). A maintenance vehicle, treated as a point load of 15 kN, stands 4.0 m from A. (a) Find the reactions. (b) Find the bending moment under the vehicle. (c) Find the position and size of the greatest bending moment.
H: For (a), the weight of the bridge acts as 48 kN at its middle.
H: For (c), work out \(V\) just to the right of the vehicle. If it is still positive, \(M\) is still rising.
A: (a) Moments about A: \(12R_B = 48 \times 6 + 15 \times 4 = 348\) [M1], so \(R_B = 29\,\mathrm{kN}\) [A1] and \(R_A = 63 - 29 = 34\,\mathrm{kN}\) [A1]

(b) \(M = 34 \times 4 - 16 \times 2\) [M1]
\(= 104\,\mathrm{kN\,m}\) [A1]

(c) Just to the right of the vehicle \(V = 34 - 16 - 15 = 3\,\mathrm{kN}\), which falls to zero \(\dfrac{3}{4.0} = 0.75\,\mathrm{m}\) further on [M1], at 4.75 m from A [A1].
\(M_{\max} = 104 + \tfrac12 \times 0.75 \times 3 = 105\,\mathrm{kN\,m}\) [A1]
Q: [6 marks] ★★ A road sign hangs from a cantilever arm 2.4 m long, built into a post at its left end. The arm weighs \(0.80\,\mathrm{kN\,m^{-1}}\) and the sign weighs 1.5 kN, acting 1.8 m from the post. Calculate the shear force and the bending moment at the post, and the shear force 2.0 m from the post.
A: At the post \(V = 0.80 \times 2.4 + 1.5\) [M1] \(= 3.42\,\mathrm{kN}\) [A1]
The moments of the loads about the post: \(0.80 \times 2.4 \times 1.2 + 1.5 \times 1.8\) [M1]
\(= 2.304 + 2.7 = 5.00\,\mathrm{kN\,m}\) [A1], hogging, so \(M = -5.00\,\mathrm{kN\,m}\) [B1]
At 2.0 m only 0.4 m of arm lies beyond the section: \(V = 0.80 \times 0.4 = 0.32\,\mathrm{kN}\) [B1]
Q: [7 marks] ★★ The bending moment in a beam of length 6.0 m is \(M = 18x - 3x^2\), with \(M\) in kN m and \(x\) in metres from the left-hand end. (a) Find an expression for the shear force. (b) Deduce the load on the beam. (c) Find the greatest bending moment. (d) Suggest how the beam is supported, with a reason.
H: Differentiate once for \(V\), and again for the load.
H: For (d), look at the values of \(M\) and \(V\) at the two ends.
A: (a) \(V = \dfrac{\mathrm dM}{\mathrm dx} = 18 - 6x\) [M1] [A1]

(b) \(\dfrac{\mathrm dV}{\mathrm dx} = -6\), so there is a UDL of \(6\,\mathrm{kN\,m^{-1}}\) acting downwards [B1]

(c) \(V = 0\) at \(x = 3.0\,\mathrm{m}\) [M1], \(M_{\max} = 54 - 27 = 27\,\mathrm{kN\,m}\) [A1]

(d) \(M = 0\) at both ends [B1], and \(V = \pm 18\,\mathrm{kN}\) there, so the beam is simply supported at its ends with reactions of 18 kN [B1]
Q: [9 marks] ★★★ A roof beam ABC is 10 m long. It rests on supports at A (\(x = 0\)) and B (\(x = 8.0\,\mathrm{m}\)). It carries a UDL of \(3.0\,\mathrm{kN\,m^{-1}}\) over its whole length and a hanging unit of weight 6.0 kN at the free end C. Find (a) the reactions, (b) the greatest sagging moment, (c) the moment at B, (d) the position of the point of contraflexure. (e) State where the beam is most likely to fail in bending.
H: The whole UDL acts at 5.0 m from A when you find the reactions.
H: For (c), use the 2.0 m overhang on its own.
H: Between A and B, \(M = R_A x - 1.5x^2\).
A: (a) Moments about A: \(8R_B = 30 \times 5 + 6 \times 10 = 210\) [M1], so \(R_B = 26.3\,\mathrm{kN}\) (26.25) and \(R_A = 36 - 26.25 = 9.75\,\mathrm{kN}\) [A1]

(b) \(V = 9.75 - 3x = 0\) at \(x = 3.25\,\mathrm{m}\) [M1]
\(M = 9.75 \times 3.25 - 1.5 \times 3.25^2 = 15.8\,\mathrm{kN\,m}\) [A1]

(c) From the free end: \(M_B = -(6 \times 2 + 6 \times 1)\) [M1] \(= -18\,\mathrm{kN\,m}\) [A1]

(d) \(9.75x - 1.5x^2 = 0\) [M1], so \(x = 6.5\,\mathrm{m}\) [A1]

(e) At B, where the moment has its greatest size, 18 kN m [B1]
Q: [8 marks] ★★★ A crane trolley of total weight 30 kN runs along a beam of span 6.0 m that weighs \(1.0\,\mathrm{kN\,m^{-1}}\). The beam is simply supported. (a) The trolley is \(a\) metres from the left-hand support. Show that the moment due to the trolley alone, at the trolley, is \(5a(6 - a)\) kN m. (b) Use calculus to find the worst position of the trolley. (c) Find the greatest bending moment in the beam, including its weight. (d) Find the greatest shear force the beam must resist.
H: For (a), first find the left-hand reaction due to the trolley.
H: For (d), move the trolley right up to one support.
A: (a) Due to the trolley, \(R_A = \dfrac{30(6 - a)}{6} = 5(6 - a)\) [M1], and \(M = R_A \times a = 5a(6 - a)\) [A1]

(b) \(\dfrac{\mathrm dM}{\mathrm da} = 30 - 10a = 0\) [M1], so \(a = 3.0\,\mathrm{m}\), mid-span [A1]

(c) \(M = 5 \times 3 \times 3 + \dfrac{1.0 \times 6.0^2}{8}\) [M1] \(= 45 + 4.5 = 49.5\,\mathrm{kN\,m}\) [A1]

(d) Trolley beside a support: \(V = 30 + \dfrac{1.0 \times 6.0}{2}\) [M1] \(= 33\,\mathrm{kN}\) [A1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A uniform beam of length \(L\) and weight \(w\) per metre rests on two supports, each a distance \(a\) in from its end. (a) Show that the bending moment at mid-span is \(\dfrac{w(L - 2a)^2}{8} - \dfrac{wa^2}{2}\). (b) Find \(a\), as a fraction of \(L\), that makes the greatest bending moment in the beam as small as possible. (c) Compare this moment with the one when the supports are at the ends.
H: The part between the supports is a simply supported beam of span \(L - 2a\) with a hogging moment \(\dfrac{wa^2}{2}\) at each end.
H: As \(a\) grows, the hogging moment grows and the sagging moment shrinks. The best \(a\) makes them equal in size.
A: (a) Each reaction is \(\dfrac{wL}{2}\), and mid-span is \(\dfrac{L}{2} - a\) from it: \(M = \dfrac{wL}{2}\left(\dfrac L2 - a\right) - \dfrac{w}{2}\left(\dfrac L2\right)^2 = \dfrac{wL^2}{8} - \dfrac{wLa}{2}\) [M1]
Expanding \(\dfrac{w(L - 2a)^2}{8} - \dfrac{wa^2}{2} = \dfrac{wL^2}{8} - \dfrac{wLa}{2} + \dfrac{wa^2}{2} - \dfrac{wa^2}{2}\) gives the same [A1]

(b) Set the sizes equal: \(\dfrac{w(L - 2a)^2}{8} - \dfrac{wa^2}{2} = \dfrac{wa^2}{2}\) [M1]
so \((L - 2a)^2 = 8a^2\) and \(L - 2a = 2\sqrt2\,a\) [A1]
\[a = \frac{L}{2 + 2\sqrt2} = 0.207L\] [A1]

(c) The moment is \(\dfrac{wa^2}{2} = 0.0214wL^2\) [M1], against \(\dfrac{wL^2}{8} = 0.125wL^2\): about 17% of it [A1]. Two people carrying a long plank should hold it about a fifth of the way in from each end.
Q: [7 marks] ★★★ A two-axle truck crosses a light simply supported beam of span 9.0 m. Its axles are 3.0 m apart and press on the beam with 20 kN (left) and 10 kN (right). The 20 kN axle is \(x\) metres from the left-hand support, and both axles are on the beam. Find the greatest bending moment under the 20 kN axle as the truck moves, and compare it with a single 30 kN load at mid-span.
H: Find the left-hand reaction in terms of \(x\) by taking moments about the right-hand support.
H: The moment under the 20 kN axle is (left-hand reaction) × \(x\), because nothing else is to its left.
A: Moments about the right-hand support: \(9R_A = 20(9 - x) + 10(6 - x) = 240 - 30x\) [M1] [A1]
\(M = R_A x = \dfrac{240x - 30x^2}{9}\) [M1]
\(\dfrac{\mathrm dM}{\mathrm dx} = \dfrac{240 - 60x}{9} = 0\) at \(x = 4.0\,\mathrm{m}\) [M1] [A1], where the other axle is at 7.0 m, still on the beam.
\(M = \dfrac{960 - 480}{9} = 53.3\,\mathrm{kN\,m}\) [A1]
A single 30 kN load at mid-span gives \(\dfrac{30 \times 9}{4} = 67.5\,\mathrm{kN\,m}\), so spreading the load over two axles cuts the moment by about 21%. [B1]
:::

:::quiz
? What happens to the shear force diagram at a downward point load of 7 kN, moving from left to right?
+ It drops suddenly by 7 kN
- It rises suddenly by 7 kN
- Its slope changes but its value does not
- It becomes zero at that point
> A downward force is subtracted from the sum on the left, so V jumps down by exactly the load. The bending moment diagram gets a corner there, not a jump.

? On a length of beam with no load, the shear force is +4 kN. What does the bending moment do on that length?
- It stays constant at 4 kN m
- It follows a parabola that opens downwards
+ It rises steadily by 4 kN m every metre
- It falls steadily by 4 kN m every metre
> dM/dx = V, so the slope of M is +4 kN, which is +4 kN m per metre. A constant V gives a straight line, and only V = 0 gives a constant M.

? Where is the bending moment greatest in a cantilever that carries a UDL?
- At the free end
- At the middle of its length
- At a quarter of its length from the wall
+ At the built-in end
> At the wall every part of the load has its largest lever arm. The moment there is wL²/2, and it is zero at the free end.

? A simply supported beam carries a UDL. The span is doubled and the load per metre stays the same. The greatest bending moment becomes
- the same size
- twice as large
+ four times as large
- eight times as large
> M = wL²/8, so M depends on the square of the span. The total load doubles and so does its lever arm.

? A concrete balcony slab is a cantilever. Where should its main steel bars go?
+ Near the top face
- Near the bottom face
- Along the middle of its depth
- Only at the free end
> A cantilever hogs, so the top face is stretched, and concrete is weak in tension. Bars near the bottom would sit in the squashed part and do little.

? In the middle of a loaded length, V is found to be zero at one section. What is true of the bending moment there?
- It must also be zero
+ It has a local maximum or minimum
- It changes sign
- It jumps to a new value
> dM/dx = V = 0 means the M diagram is level at that section. M is zero at a point of contraflexure, which is a different place.

? A point load W at mid-span is replaced by the same total load W spread evenly over the span. The greatest bending moment is
- unchanged
- doubled
- a quarter of what it was
+ half of what it was
> WL/4 becomes (W/L)L²/8 = WL/8. Much of the spread load is near the supports, where its effect on bending is small.

? A section is 3 m from the left end of a beam with a UDL of 2 kN/m over the whole length. In the moment about the section, how does the UDL on the left part count?
- As 6 kN with a lever arm of 3 m
+ As 6 kN with a lever arm of 1.5 m
- As 2 kN with a lever arm of 1.5 m
- As the whole load on the beam at its centre
> The 3 m piece carries 2 × 3 = 6 kN, and its centre is 1.5 m from the cut. Using 3 m is the most common slip in beam questions.
:::

:::checklist What you can now do
- [ ] I can describe simply supported, overhanging and cantilever beams, and point and distributed loads.
- [ ] I can find the reactions of a beam with point loads and UDLs, and check them.
- [ ] I can explain what shear force and bending moment are by imagining a cut.
- [ ] I can calculate \(V\) and \(M\) at any section with the right signs.
- [ ] I can draw labelled shear force and bending moment diagrams for point loads and UDLs.
- [ ] I can use \(\mathrm dV/\mathrm dx = -w\), \(\mathrm dM/\mathrm dx = V\) and areas under the shear force diagram.
- [ ] I can find the size and position of the greatest sagging and hogging moments, and any point of contraflexure.
- [ ] I can use the standard results and superposition, and say when two maxima may be added.
- [ ] I can find the worst position of a moving load and choose a beam from a table of safe bending moments.
:::

## Limits of the model

- The beam is taken as straight, with small deflections, so the loads keep their lever arms as it bends.
- Loads are vertical and act in the plane of the beam, so it does not twist. For twisting, see [Torsion and buckling](#eng.torsion).
- A built-in end is taken as perfectly rigid. Real walls and bolted joints give a little.
- With three or more supports, or two built-in ends, equilibrium alone cannot give the reactions. Such beams are **statically indeterminate**, and first-year courses solve them by also using deflections.

:::recap
- A beam carries loads across its length to its supports. Find the reactions first: moments about one support, then vertical forces, then a check.
- Cut the beam at \(x\) and use the left part: \(V\) = up − down; \(M\) = sum of clockwise moments about the cut. Sagging is positive, hogging negative.
- At a cut, only the part of the UDL on your piece counts, acting at the middle of that piece.
- \(\dfrac{\mathrm dV}{\mathrm dx} = -w\) and \(\dfrac{\mathrm dM}{\mathrm dx} = V\). The change in \(M\) is the area under the \(V\) diagram.
- \(M\) peaks where \(V = 0\) or changes sign. It is zero at free ends and at simple end supports, and greatest at the wall of a cantilever.
- Standard greatest moments: \(\dfrac{PL}{4}\), \(\dfrac{Pab}{L}\), \(\dfrac{wL^2}{8}\) for simply supported beams; \(PL\), \(\dfrac{wL^2}{2}\) for cantilevers.
- Add moments from different loads only at the same section.
- One moving load bends a beam most at mid-span and shears it most beside a support.
:::

:::links
- watch: [Shear force and bending moment diagrams](https://efficientengineer.com/shear-force-and-bending-moment-diagrams/) · The Efficient Engineer · the cut and the diagrams, animated
- practise: [Statics: internal forces](https://engineeringstatics.org/Chapter_08.html) · Engineering Statics · an open textbook chapter with interactive questions that mark themselves
- practise: [Strength of materials questions](https://www.indiabix.com/civil-engineering/strength-of-materials/) · IndiaBIX · multiple-choice questions, many on beams [unofficial]
- explore: [Free beam calculator](https://skyciv.com/free-beam-calculator/) · SkyCiv · build your own beam and check your hand-drawn diagrams
- read: [Beam analysis](https://mechanicalc.com/reference/beam-analysis) · MechaniCalc · a second explanation, with a table of standard cases
- read: [Mechanics & Materials I](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/) · MIT OpenCourseWare · what a first-year university course does next

Links checked 23 December 2026.
:::

Next: [Bending stress and deflection](#eng.bending)

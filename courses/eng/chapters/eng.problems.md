@chapter eng.problems
@title Mixed problems: structures, machines and materials
@level guide
@paper First-year degree examples papers · interview practice · revision for BTEC and H404
@time 8–10 hours
@summary Problems that do not tell you which method to use. You will learn what to do in the first five minutes, then practise on short questions, two-chapter questions, five design problems and three estimates.

:::why
At the end of a chapter you know which method to use, because it is the one you have just read. In an examination, an interview or a real job, nobody tells you. Choosing the method is a skill of its own, and it grows only by practising on problems that are mixed up.
:::

## How to use this chapter

The problems come in three sets. **Set A** (★) has eight short problems with one idea each. **Set B** (★★) has eight problems that join two chapters. **Set C** (★★★) has five design problems that join three chapters and end with a decision. After them come three **open problems**, where the data are yours to choose.

Work on paper before you open anything. Spend about a minute a mark. If you stall, open one hint, then try again. A table near the end shows which chapters each question uses, so you can pick the topics you want.

All the data you need are in the question, or in the property values below, which are the same as in the rest of the course. Take \(g = 9.81\,\mathrm{m\,s^{-2}}\).

| Material | \(\rho\) / kg m⁻³ | \(E\) / GPa | \(\sigma_y\) / MPa |
|---|---|---|---|
| Structural steel S275 | 7850 | 210 | 275 |
| Structural steel S355 | 7850 | 210 | 355 |
| Aluminium 6082-T6 | 2700 | 70 | 260 |
| Grey cast iron | 7200 | 110 | brittle |
| Softwood, along the grain | 650 | 12 | 40 |

## How to start when you do not know how

A blank page is the hardest part. Do not search your memory for "the formula". Do these five things in order, and the formula usually finds you.

:::steps
1. **Draw it.** A simple sketch of the whole thing, then a free-body diagram of the part you care about, with every force on it.
2. **List what you know and what you want**, with units. Convert to N, mm and MPa, or to m, kg and s, before you begin, not halfway through.
3. **Name the principle.** Equilibrium, energy, Newton's second law, a stress formula, a failure rule. Say it in words first.
4. **Count the unknowns and the equations.** If you have fewer equations than unknowns, you have missed a principle or a piece of geometry.
5. **Estimate the answer** before you calculate it. A power of ten is enough.
:::

The words in a question are clues to the principle.

| If the question says | Think of | Revise |
|---|---|---|
| at rest, holds, supports, reaction | equilibrium: forces and moments balance | [Statics](#eng.statics) |
| pin-jointed frame, tie, strut | joints and sections | [Trusses and frames](#eng.trusses) |
| stretches, safety factor, rod, bolt | \(\sigma = F/A\), \(\delta = FL/(AE)\) | [Stress and strain](#eng.stress) |
| spans, bends, deflects | \(M\), then \(\sigma = M/Z\) and a deflection formula | [Bending and deflection](#eng.bending) |
| shaft, twists, slender column | torsion formula, Euler buckling | [Torsion and buckling](#eng.torsion) |
| accelerates, speed after a drop | Newton's second law, or energy | [Dynamics](#eng.dynamics) |
| spins, flywheel, rev/min | \(T = I_m\alpha\), \(\tfrac12 I_m\omega^2\), \(P = T\omega\) | [Rotating machinery](#eng.rotation) |
| shakes, mounts, resonance | natural frequency and frequency ratio | [Vibrations](#eng.vibrations) |
| cracks, cycles, years of service | fracture and fatigue rules | [Failure](#eng.failure) |
| lightest, cheapest, which material | a material index, or cost and carbon per job | [Selection](#eng.selection) |

Then finish every answer with a check. Four checks catch most mistakes.

- **Units.** Does the unit of your answer match the quantity you wanted?
- **Size.** Is it near your estimate? A school bench does not carry 4 MN.
- **Dependence.** Does the answer change with everything it should change with? If you made a length longer, would the answer move the right way?
- **A second route.** Take moments about another point, or find the answer by energy as well as by force.

### A worked example with a wrong turn

This one is written as the thinking happens, mistake included. Read the question in the box, spend five minutes on it yourself, and only then read on.

:::html
<figure class="fig small"><svg viewBox="0 0 345 232" role="img" aria-label="Left, front view: a 3.0 metre steel tube beam on two posts, with two swings hanging 0.9 metres in from each end. Right, side view: one swing on a 2.2 metre chain, released from 60 degrees to the vertical."><path class="ln thick" d="M12 40L168 40"/><path class="ln sw2" d="M12 40L12 190"/><path class="ln sw2" d="M168 40L168 190"/><path class="ln thin" d="M58.8 40L58.8 160"/><rect class="f2 s-ink sw1" x="45.8" y="160" width="26" height="6"/><path class="ln thin" d="M121.2 40L121.2 160"/><rect class="f2 s-ink sw1" x="108.2" y="160" width="26" height="6"/><path class="ln-m thin" d="M12 22L58.8 22"/><path class="ln-m thin" d="M12 17L12 27"/><path class="ln-m thin" d="M58.8 17L58.8 27"/><text class="tl" x="35.4" y="14" text-anchor="middle">0.9 m</text><path class="ln-m thin" d="M121.2 22L168 22"/><path class="ln-m thin" d="M121.2 17L121.2 27"/><path class="ln-m thin" d="M168 17L168 27"/><text class="tl" x="144.6" y="14" text-anchor="middle">0.9 m</text><path class="ln-m thin" d="M12 202L168 202"/><path class="ln-m thin" d="M12 197L12 207"/><path class="ln-m thin" d="M168 197L168 207"/><text class="tl" x="90" y="219" text-anchor="middle">3.0 m</text><path class="ln thick" d="M276 40L308 40"/><circle class="fi" cx="292" cy="40" r="3.5"/><path class="ln thin" d="M292 40L195 96"/><circle class="f2 s-ink sw1" cx="195" cy="96" r="7"/><path class="ln-m thin dash" d="M292 40L292 152"/><circle class="fp s-ink sw1" cx="292" cy="152" r="7"/><path class="ln thin" d="M292 74A34 34 0 0 1 262.6 57"/><text class="tl" x="275" y="95" text-anchor="middle">60°</text><text class="tl" x="299" y="110">2.2 m</text><text class="tl" x="292" y="190" text-anchor="middle">lowest point</text></svg><figcaption>The swing frame: front view on the left, side view of one swing on the right. The beam is a steel tube.</figcaption></figure>
:::

:::eg A steel tube 3.0 m long rests on two frames and carries two swings, each hung 0.90 m in from an end. Each child and seat has a mass of 42 kg, the chains are 2.2 m long, and a child swings up to 60° from the vertical. The tube is 48.3 mm in outside diameter with a 3.2 mm wall, in S275 steel. Is it strong enough? [9 marks]
**Draw and list.** The tube is a beam, simply supported, with two equal loads. I want the greatest bending stress and compare it with 275 MPa. [B1]

**Principles.** A bending stress needs a bending moment. The moment needs the pull of the chains. The tube's size gives \(Z\). So: force, then moment, then stress.

**Estimate.** A child weighs about 400 N and the load is 0.90 m from a support, so the moment is a few hundred newton metres.

**First attempt.** The chain holds up the child, so its pull is \(mg = 42 \times 9.81 = 412\,\mathrm{N}\). With two equal loads \(P\), each a distance \(a\) from an end, the moment between them is \(Pa\), here \(412 \times 0.90 = 371\,\mathrm{N\,m}\). This leads to a stress of about 77 MPa and a safety factor of 3.6. Comfortable.

**The check that caught it.** Does the answer depend on everything it should? The chain length and the swing angle never appeared. A child who swings higher must load the chain more, so the method is wrong. At the lowest point the child is moving in a circle, not at rest.

**Speed at the bottom,** by energy, falling a height \(L(1 - \cos 60^\circ)\):
\[v^2 = 2gL(1 - \cos 60^\circ) = gL = 21.6\,\mathrm{m^2\,s^{-2}}\] [M1] [A1]

**Chain pull,** from Newton's second law towards the centre of the circle:
\[T - mg = \frac{mv^2}{L} \quad\Rightarrow\quad T = mg + mg = 824\,\mathrm{N}\] [M1] [A1]

**Moment,** with both swings at the bottom together, the worst case: \(M = 824 \times 0.90 = 742\,\mathrm{N\,m}\). [M1]

**Section.**
\[I = \frac{\pi(48.3^4 - 41.9^4)}{64} = 1.159 \times 10^5\,\mathrm{mm^4}, \qquad Z = \frac{I}{24.15} = 4797\,\mathrm{mm^3}\] [M1]

**Stress.** \(\sigma = M/Z = 741\,600/4797 = 155\,\mathrm{MPa}\), a safety factor of \(275/155 = 1.78\). [A1]

**Decide.** It is strong enough for two children. An 80 kg adult swinging just as high, on both seats, pulls \(2 \times 80 \times 9.81 = 1570\,\mathrm{N}\) on each chain: \(M = 1413\,\mathrm{N\,m}\) and \(\sigma = 294\,\mathrm{MPa}\), above yield. So the frame needs a "children only" notice, or a bigger tube. [B1]

**What is left out.** The load repeats many thousands of times, so a real design also checks fatigue at any weld, as in [Failure](#eng.failure).
:::

**What the wrong turn teaches.** Nothing in the first attempt was wrong arithmetic. The model was wrong: it treated a moving child as a hanging one. No amount of checking the sums would have found it. What found it was asking what the answer ought to depend on.

You can push that check further with a general formula. For release from an angle \(\theta_0\), energy gives \(v^2 = 2gL(1 - \cos\theta_0)\), so at the bottom \(T = mg(3 - 2\cos\theta_0)\). Test the ends. At \(\theta_0 = 0\) the child hangs still and \(T = mg\). At \(\theta_0 = 90^\circ\) the formula gives \(3mg\). At \(60^\circ\) it gives \(2mg\), as above. A formula that behaves sensibly at its limits is far more trustworthy than a single number.

### When you are still stuck

Five steps do not always open a problem. These moves usually do.

- **Work backwards from what you want.** Write "I want \(\sigma\)". What gives \(\sigma\)? \(M/Z\). What gives \(M\)? A force times a distance. What gives the force? Follow the chain until you reach something in the question, then calculate it in the opposite order.
- **Cut the machine at its joints.** In a chain such as motor, gearbox, drum, rope and load, only one or two quantities pass across each joint: a force and a speed, or a torque and an angular speed. Carry those across, one stage at a time.
- **Solve an easier problem first.** Remove the friction, the self-weight or the efficiency. Solve that. Then put one complication back and see what changes.
- **Use a letter for what you do not have.** If a size is unknown, call it \(d\) and carry on. The strength or deflection limit will give you an equation for it.
- **Guess a size, then check it.** Many designs cannot be solved in one pass, because the self-weight depends on the answer. Pick a section, check it, and change it if it fails.

In an interview, say these moves aloud. "I would draw the forces on the seat first" earns more than silence, even before any number appears.

### Choosing from a list

Design questions rarely want "d = 16.65 mm". They offer sizes you can buy and ask you to pick one. Follow the same routine each time.

1. Turn the limit round. Solve for the smallest (or largest) value that passes.
2. Round the **safe** way to the next size on offer. A shaft diameter goes up. A current-limiting resistor goes up. A speed that must not be exceeded goes down.
3. Recalculate with the chosen size. State the stress, deflection or factor it really gives.
4. Check the other ways it can fail, because the size that passes one test may fail another.
5. Say what would make you choose the next size instead.

A section that only just passes is not wrong, but it has no room for the load you forgot. Say so, and name the load.

### Laying out an answer

An examiner and a colleague read in the same way: they look for the result and then for how you got it. Start each part with its letter. Write the formula, then the numbers with their units, then the answer. Keep one line for one step. End each part with a sentence when the question asks you to decide. If a later part needs an earlier result that you could not find, assume a sensible value, say that you have, and carry on.

## Set A ★: one idea each

:::try Set A
Q: [4 marks] ★ (#eng.stress) **A1.** A steel tie rod, 14 mm in diameter and 2.6 m long, carries a pull of 27 kN. Find the stress in it and how far it stretches.
H: Stress first, then strain from \(E\), then extension from strain and length.
A: Area \(= \pi \times 14^2/4 = 154\,\mathrm{mm^2}\). \(\sigma = 27\,000/153.9\) [M1] \(= 175\,\mathrm{MPa}\) [A1].

\(\delta = \sigma L/E = 175.4 \times 2600/210\,000\) [M1] \(= 2.17\,\mathrm{mm}\) [A1].

Check: about 2 mm on 2.6 m is less than 0.1%, a normal elastic strain for steel.
Q: [3 marks] ★ (#eng.mechanics) **A2.** In the gear train below the motor turns at 2760 rev/min. Find the output speed, and say which way the output turns compared with the motor.

:::html
<figure class="fig small"><svg viewBox="0 0 330 190" role="img" aria-label="A compound gear train. Gear A with 16 teeth, on the motor shaft, drives gear B with 48 teeth. Gear C with 18 teeth is on the same shaft as B and drives gear D with 54 teeth, on the output shaft."><circle class="fm s-ink sw1" cx="152" cy="90" r="40.5"/><circle class="f2 s-ink sw1" cx="50" cy="90" r="12"/><circle class="fm s-ink sw1" cx="98" cy="90" r="36"/><circle class="f2 s-ink sw1" cx="98" cy="90" r="13.5"/><circle class="fi" cx="50" cy="90" r="2.5"/><circle class="fi" cx="98" cy="90" r="2.5"/><circle class="fi" cx="152" cy="90" r="2.5"/><text class="tl" x="46" y="121" text-anchor="middle">A: 16</text><text class="tl" x="98" y="45" text-anchor="middle">B: 48</text><text class="tl" x="98" y="143" text-anchor="middle">C: 18</text><text class="tl" x="152" y="40.5" text-anchor="middle">D: 54</text><text class="tl" x="50" y="166" text-anchor="middle">motor</text><text class="tl" x="152" y="166" text-anchor="middle">output</text></svg><figcaption>Problem A2: a compound gear train. B and C share a shaft. C and D lie in a plane behind A and B.</figcaption></figure>
:::

H: Find the two pairs of teeth that touch.
A: Ratio \(= \dfrac{48}{16} \times \dfrac{54}{18} = 9\) [M1], so the output turns at \(2760/9 = 307\,\mathrm{rev\,min^{-1}}\) [A1].

There are two meshes in turn, and each reverses the direction, so the output turns the same way as the motor [B1].
Q: [3 marks] ★ (#eng.vibrations) **A3.** A pump of mass 240 kg settles 3.5 mm onto its rubber mounts when it is lowered into place. Estimate the natural frequency of the pump on its mounts.
H: The amount it sinks already tells you how stiff the mounts are compared with the mass.
A: \(\omega_n = \sqrt{g/\delta_{st}} = \sqrt{9.81/0.0035}\) [M1] \(= 52.9\,\mathrm{rad\,s^{-1}}\) [A1], so \(f_n = 52.9/2\pi = 8.43\,\mathrm{Hz}\) [A1].

The mass is not needed: a heavier pump on the same mounts would also sag further.
Q: [4 marks] ★ (#eng.statics) **A4.** A 65 kg crate rests on a ramp at 18° to the horizontal. The coefficient of friction is 0.40. Show that it does not slide on its own, and find the force along the ramp needed to push it up at a steady speed.

:::html
<figure class="fig small"><svg viewBox="0 0 300 140" role="img" aria-label="A crate of 65 kilograms resting on a ramp that slopes at 18 degrees to the horizontal."><path class="f2 s-ink sw1" d="M20 118L257.8 118L257.8 40.7Z"/><path class="fm s-ink sw1" d="M128.4 82.8L177.9 66.7L166.8 32.5L117.3 48.5Z"/><text class="tl" x="147.6" y="61.6" text-anchor="middle">65 kg</text><path class="ln thin" d="M90 118A70 70 0 0 0 86.6 96.4"/><text class="tl" x="106" y="111" text-anchor="middle">18°</text></svg><figcaption>Problem A4: a crate on a sloping loading ramp.</figcaption></figure>
:::

H: Resolve the weight along and at right angles to the ramp.
A: It slides only if \(\tan\theta > \mu\). Here \(\tan 18^\circ = 0.325\) [M1], less than 0.40, so it stays [A1].

Pushing up, friction acts down the slope:
\(F = mg(\sin\theta + \mu\cos\theta) = 65 \times 9.81 \times (0.309 + 0.40 \times 0.951)\) [M1] \(= 440\,\mathrm{N}\) [A1].
Q: [3 marks] ★ (#eng.torsion) **A5.** A drill spindle delivers a torque of 14 N m at 650 rev/min. What power is it delivering?
H: Power in rotation is torque times angular speed, in radians per second.
A: \(\omega = 2\pi \times 650/60 = 68.1\,\mathrm{rad\,s^{-1}}\) [B1]. \(P = T\omega = 14 \times 68.07\) [M1] \(= 953\,\mathrm{W}\) [A1].
Q: [4 marks] ★ (#eng.failure) **A6.** A wide 6082-T6 plate (\(K_{IC} = 30\,\mathrm{MPa\,\sqrt m}\), \(\sigma_y = 260\,\mathrm{MPa}\)) has a central crack 8.0 mm long, at right angles to the pull. As the pull rises, does the plate fracture before it yields?
H: Find the stress that would make the crack run, then compare it with the yield stress.
A: For a central crack, \(a\) is half the length: \(a = 4.0\,\mathrm{mm}\) [B1], and \(Y = 1\).

\(\sigma_f = \dfrac{K_{IC}}{\sqrt{\pi a}} = \dfrac{30}{\sqrt{\pi \times 0.004}}\) [M1] \(= 268\,\mathrm{MPa}\) [A1].

This is above the yield stress, so the plate yields first [B1]. The margin is small: a slightly longer crack would change the answer.
Q: [4 marks] ★ (#eng.manufacturing) **A7.** A 40 mm diameter bar is turned at a cutting speed of 120 m per minute, with a feed of 0.15 mm per revolution. Find the spindle speed, and the time for one pass along 180 mm.
H: In one revolution a point on the surface travels one circumference, and the tool advances by the feed.
A: \(N = \dfrac{v}{\pi D} = \dfrac{120}{\pi \times 0.040}\) [M1] \(= 955\,\mathrm{rev\,min^{-1}}\) [A1].

\(t = \dfrac{L}{fN} = \dfrac{180}{0.15 \times 955}\) [M1] \(= 1.26\,\mathrm{min}\), about 75 s [A1].
Q: [3 marks] ★ (#eng.materials) **A8.** Which can store more elastic energy in each cubic metre before it takes a permanent set: polycarbonate (\(E = 2.2\,\mathrm{GPa}\), \(\sigma_y = 62\,\mathrm{MPa}\)) or S355 steel?
H: It is the area under the straight part of the stress–strain graph, up to yield.
A: Resilience \(U_r = \sigma_y^2/(2E)\). Polycarbonate: \(62^2/(2 \times 2200)\) [M1] \(= 0.874\,\mathrm{MJ\,m^{-3}}\) [A1].

S355: \(355^2/(2 \times 210\,000) = 0.300\,\mathrm{MJ\,m^{-3}}\), so polycarbonate stores about 2.9 times as much [A1].
:::

### After Set A: where the traps were

Mark your work, then read the line for each question you lost.

- **A1.** Forces in kN and areas in mm² give stresses a thousand times too small. Put the force in newtons and the answer comes out in MPa.
- **A2.** For a compound train, multiply the ratios of the pairs that mesh. Gears on one shaft do not mesh, so 48 and 18 never form a ratio.
- **A3.** The sag must be in metres. With 3.5 left in millimetres the frequency comes out about 30 times too low.
- **A4.** "Does it slide?" and "what force pushes it up?" are different questions. In the first, friction takes only the value it needs. In the second it is at its limit and points down the slope.
- **A5.** Rev/min is not rad/s. Convert in the open, as a first line.
- **A6.** The crack length in the formula is half of a central crack, in metres. Always compare with yield before you say "it fractures".
- **A7.** Cutting speed is the speed of the work surface past the tool, so it sets \(\pi D N\).
- **A8.** Stiffness is not the same as stored energy. At a given stress, the less stiff material stretches more and so stores more.

## Set B ★★: two chapters each

Each of these needs two ideas in the right order. Before you calculate, write one line saying what the first idea will give you for the second.

:::try Set B
Q: [7 marks] ★★ (#eng.statics) **B1.** A shop sign of mass 35 kg hangs from the free end of a uniform boom of mass 12 kg and length 1.4 m. The boom is hinged to the wall and held level by a stainless steel tie rod at 35° to it. (a) Find the tension in the rod. (b) Find the two components of the force from the hinge. (c) The rod has a tensile strength of 520 MPa. Choose the smallest whole number of millimetres for its diameter that gives a safety factor of 5.

:::html
<figure class="fig small"><svg viewBox="0 0 330 222" role="img" aria-label="A horizontal boom 1.4 metres long, hinged to a wall at its left end. A tie rod runs from the wall down to the free end at 35 degrees to the boom. A sign hangs from the free end."><path class="ln thick" d="M50 136L50 160"/><path class="ln thin" d="M50 136l-8 7M50 144l-8 7M50 152l-8 7"/><path class="ln thick" d="M50 148L240 148"/><circle class="fp s-ink sw1" cx="54" cy="148" r="4"/><path class="c2 sw2" d="M50 15L240 148"/><path class="ln thick" d="M50 6L50 24"/><path class="ln thin" d="M50 6l-8 7M50 14l-8 7"/><path class="ln thin" d="M240 148L240 172"/><rect class="f2 s-ink sw1" x="206" y="172" width="68" height="30"/><text class="tl" x="240" y="192" text-anchor="middle">sign</text><path class="ln thin" d="M188 148A52 52 0 0 1 197.4 118.2"/><text class="tl" x="170" y="138" text-anchor="middle">35°</text><text class="tl" x="160" y="70">tie rod</text><text class="tl" x="112" y="170" text-anchor="middle">boom: 1.4 m</text></svg><figcaption>Problem B1: a shop sign on a hinged boom with a tie rod.</figcaption></figure>
:::

H: Take moments about the hinge. The unknown hinge force then drops out.
H: Only the part of the tension at right angles to the boom, \(T\sin 35^\circ\), has a moment about the hinge. The boom's own weight acts at its middle.
A: **(a)** Moments about the hinge, with the boom's weight at its middle:
\[T\sin 35^\circ \times 1.4 = 35 \times 9.81 \times 1.4 + 12 \times 9.81 \times 0.7\] [M1]
\(T = 701\,\mathrm{N}\) [A1].

**(b)** Horizontal: the hinge pushes the boom away from the wall with \(H = T\cos 35^\circ = 574\,\mathrm{N}\) [B1].

Vertical: \(V = (35 + 12) \times 9.81 - T\sin 35^\circ\) [M1] \(= 58.9\,\mathrm{N}\) upwards [A1].

**(c)** Allowable stress \(520/5 = 104\,\mathrm{MPa}\), so \(A \ge 701/104 = 6.74\,\mathrm{mm^2}\) [M1], \(d \ge 2.93\,\mathrm{mm}\): use 3 mm [A1].

**Check.** Moments about the free end: \(V \times 1.4 = 12 \times 9.81 \times 0.7\), so \(V = 58.9\,\mathrm{N}\). Stainless steel yields at 210 MPa, so the factor on yield is about 2.
Q: [8 marks] ★★ (#eng.trusses) **B2.** The bracket below carries 5.4 kN. (a) Find the force in each member and say whether it is a tie or a strut. (b) Member BC is an aluminium 6082-T6 square tube. From 20 × 20 × 1.5, 25 × 25 × 1.5 and 30 × 30 × 2 mm (outside width and wall), choose the smallest with a factor of at least 2.5 against buckling. Treat its ends as pinned.

:::html
<figure class="fig small"><svg viewBox="0 0 330 246" role="img" aria-label="A wall bracket. Pin A on the wall is 0.8 metres above pin B. A horizontal member runs 0.6 metres from A to joint C. A sloping member runs from B up to C. A 5.4 kilonewton load hangs at C."><path class="ln thick" d="M44 26L44 230"/><path class="ln thin" d="M44 28l-8 7M44 38l-8 7M44 48l-8 7M44 58l-8 7M44 68l-8 7M44 78l-8 7M44 88l-8 7M44 98l-8 7M44 108l-8 7M44 118l-8 7M44 128l-8 7M44 138l-8 7M44 148l-8 7M44 158l-8 7M44 168l-8 7M44 178l-8 7M44 188l-8 7M44 198l-8 7M44 208l-8 7M44 218l-8 7"/><path class="ln" d="M44 40L60 40"/><path class="ln" d="M44 216L60 216"/><path class="ln thick" d="M60 40L192 40"/><path class="ln thick" d="M60 216L192 40"/><circle class="fp s-ink sw1" cx="60" cy="40" r="4"/><circle class="fp s-ink sw1" cx="192" cy="40" r="4"/><circle class="fp s-ink sw1" cx="60" cy="216" r="4"/><path class="c1 sw2" d="M192 46L192 98" marker-end="url(#ahs)"/><text class="tl" x="192" y="116" text-anchor="middle">5.4 kN</text><text class="tl" x="68" y="31" text-anchor="middle">A</text><text class="tl" x="66" y="235" text-anchor="middle">B</text><text class="tl" x="206" y="34" text-anchor="middle">C</text><text class="tl" x="126" y="30" text-anchor="middle">0.6 m</text><path class="ln-m thin" d="M244 40L244 216"/><path class="ln-m thin" d="M239 40L249 40"/><path class="ln-m thin" d="M239 216L249 216"/><text class="tl" x="251" y="132">0.8 m</text><text class="tl" x="108" y="172">square tube</text></svg><figcaption>Problem B2: a wall bracket made of two pin-jointed members.</figcaption></figure>
:::

H: Start at joint C, where there are only two unknowns. The sloping member is the diagonal of a 0.6 by 0.8 rectangle.
H: For a hollow square, \(I = (b^4 - (b - 2t)^4)/12\).
A: Length of BC \(= \sqrt{0.6^2 + 0.8^2} = 1.0\,\mathrm{m}\) [B1].

**(a)** At C, vertically only BC can hold the load: \(F_{BC} \times 0.8/1.0 = 5.4\) [M1], so \(F_{BC} = 6.75\,\mathrm{kN}\), a strut [A1]. Horizontally, \(F_{AC} = 6.75 \times 0.6 = 4.05\,\mathrm{kN}\), a tie [A1].

**(b)** \(P_{cr} = \pi^2 EI/L^2\) with \(E = 70\,000\,\mathrm{MPa}\) and \(L = 1000\,\mathrm{mm}\) [M1].

| Tube | \(I\) / mm⁴ | \(P_{cr}\) / kN | \(P_{cr}\) ÷ 6.75 kN |
|---|---|---|---|
| 20 × 20 × 1.5 | 6370 | 4.40 | 0.65 |
| 25 × 25 × 1.5 | 13 000 | 9.00 | 1.33 |
| 30 × 30 × 2 | 29 400 | 20.3 | 3.01 |

[A1] Choose 30 × 30 × 2 [A1].

Its area is \(224\,\mathrm{mm^2}\), so the direct stress is only \(6750/224 = 30\,\mathrm{MPa}\): buckling, not crushing, decides the size [B1].
Q: [8 marks] ★★ (#eng.bending) **B3.** One arm of an entrance canopy is a steel cantilever 1.6 m long. It carries 2.2 kN m⁻¹ along its length and 1.5 kN at its tip. Under these loads the bending stress must not exceed 165 MPa and the tip must not move more than length/180. Two rectangular hollow sections are in stock, used with the long side upright: 100 × 50 × 3 mm and 120 × 60 × 4 mm. Which will do? Ignore self-weight at first.

:::html
<figure class="fig small"><svg viewBox="0 0 330 150" role="img" aria-label="A cantilever 1.6 metres long built into a wall at the left, carrying a uniformly distributed load of 2.2 kilonewtons per metre and a point load of 1.5 kilonewtons at the free end."><path class="ln thick" d="M40 54L40 106"/><path class="ln thin" d="M40 54l-8 7M40 62l-8 7M40 70l-8 7M40 78l-8 7M40 86l-8 7M40 94l-8 7"/><path class="ln thick" d="M40 80L250 80"/><path class="c2" d="M42 63L250 63"/><path class="c2" d="M42 63L42 76" marker-end="url(#ahs)"/><path class="c2" d="M83.6 63L83.6 76" marker-end="url(#ahs)"/><path class="c2" d="M125.2 63L125.2 76" marker-end="url(#ahs)"/><path class="c2" d="M166.8 63L166.8 76" marker-end="url(#ahs)"/><path class="c2" d="M208.4 63L208.4 76" marker-end="url(#ahs)"/><path class="c2" d="M250 63L250 76" marker-end="url(#ahs)"/><path class="c1 sw2" d="M250 24L250 59" marker-end="url(#ahs)"/><text class="tl" x="258" y="34">1.5 kN</text><text class="tl" x="130" y="54" text-anchor="middle">2.2 kN/m</text><path class="ln-m thin" d="M40 118L250 118"/><path class="ln-m thin" d="M40 113L40 123"/><path class="ln-m thin" d="M250 113L250 123"/><text class="tl" x="145" y="135" text-anchor="middle">1.6 m</text></svg><figcaption>Problem B3: one arm of an entrance canopy, built into the wall.</figcaption></figure>
:::

H: Both loads bend a cantilever most at the wall. Add their moments, and later add their deflections.
H: Cantilever tip deflections are \(PL^3/(3EI)\) for the end load and \(wL^4/(8EI)\) for the spread load. In N and mm, 1 kN m⁻¹ is 1 N mm⁻¹.
A: \(M = \dfrac{wL^2}{2} + PL = \dfrac{2.2 \times 1.6^2}{2} + 1.5 \times 1.6\) [M1] \(= 5.22\,\mathrm{kN\,m}\) [A1].

For a hollow rectangle \(I = (bd^3 - b_i d_i^3)/12\) and \(Z = I/(d/2)\).

**100 × 50 × 3:** \(I = 1.12 \times 10^6\,\mathrm{mm^4}\), \(Z = 22\,400\,\mathrm{mm^3}\) [M1], \(\sigma = 233\,\mathrm{MPa}\): fails [A1].

**120 × 60 × 4:** \(I = 2.55 \times 10^6\,\mathrm{mm^4}\), \(Z = 42\,500\,\mathrm{mm^3}\), \(\sigma = 123\,\mathrm{MPa}\): passes [A1].

**Deflection** of the larger one:
\[\delta = \frac{PL^3}{3EI} + \frac{wL^4}{8EI} = 3.82 + 3.36 = 7.18\,\mathrm{mm}\] [M1] [A1]

The limit is \(1600/180 = 8.89\,\mathrm{mm}\), so choose 120 × 60 × 4 [B1].

**Check.** Its own weight is about 0.11 kN m⁻¹, which raises the stress to 126 MPa and the deflection to 7.35 mm. It still passes.
Q: [8 marks] ★★ (#eng.motors) **B4.** A small winch uses a d.c. motor (\(K = 0.085\,\mathrm{N\,m\,A^{-1}}\), \(R = 0.90\,\mathrm{\Omega}\)) on 24 V. It drives a drum of radius 40 mm through a 20 : 1 gearbox of efficiency 0.80, and lifts 30 kg at a steady speed. Find the current, the motor speed, the lifting speed and the overall efficiency.
H: Work from the load backwards to find the motor's torque. The torque fixes the current.
H: A gearbox of efficiency \(\eta\) and ratio \(n\) gives an output torque of \(\eta n\) times the motor's. Then \(V = E + IR\) gives the speed.
A: Drum torque \(= 30 \times 9.81 \times 0.040 = 11.8\,\mathrm{N\,m}\) [B1].

Motor torque \(= \dfrac{11.77}{20 \times 0.80} = 0.736\,\mathrm{N\,m}\) [M1], so \(I = T/K = 8.66\,\mathrm{A}\) [A1].

Back e.m.f. \(E = V - IR = 24 - 8.66 \times 0.90 = 16.2\,\mathrm{V}\), and \(\omega = E/K\) [M1] \(= 191\,\mathrm{rad\,s^{-1}}\) (1820 rev/min) [A1].

\(v = \dfrac{191}{20} \times 0.040 = 0.381\,\mathrm{m\,s^{-1}}\) [A1].

Efficiency \(= \dfrac{30 \times 9.81 \times 0.381}{24 \times 8.66}\) [M1] \(= \dfrac{112}{208} = 0.54\) [A1].

**Check** by following the power: 112 W lifts the load, \(I^2R = 67\,\mathrm{W}\) heats the winding and 28 W is lost in the gearbox. These add to 208 W.
Q: [7 marks] ★★ (#eng.rotation) **B5.** A solid steel disc, 300 mm in diameter and 40 mm thick, is brought from rest to 1500 rev/min in 2.5 s at a constant angular acceleration. Find (a) its mass moment of inertia, (b) the torque needed, (c) the smallest diameter of solid shaft that keeps the shear stress under 60 MPa, and (d) the energy stored at full speed.
H: Find the mass from the density and the volume first. Then \(I_m = \tfrac12 mr^2\) for a disc.
H: The shaft carries the torque that accelerates the disc. For a solid shaft, \(\tau = 16T/(\pi d^3)\).
A: **(a)** \(m = 7850 \times \pi \times 0.15^2 \times 0.040 = 22.2\,\mathrm{kg}\) [M1]; \(I_m = \tfrac12 mr^2 = 0.250\,\mathrm{kg\,m^2}\) [A1].

**(b)** \(\omega = 157\,\mathrm{rad\,s^{-1}}\), \(\alpha = 157/2.5 = 62.8\,\mathrm{rad\,s^{-2}}\) [B1]; \(T = I_m\alpha = 15.7\,\mathrm{N\,m}\) [A1].

**(c)** \(\tau = \dfrac{16T}{\pi d^3}\), so \(d = \left(\dfrac{16 \times 15\,690}{\pi \times 60}\right)^{1/3}\) [M1] \(= 11.0\,\mathrm{mm}\) [A1].

**(d)** \(E = \tfrac12 I_m\omega^2 = 3.08\,\mathrm{kJ}\) [B1].

**Comment.** That is the energy of a 70 kg person falling 4.5 m, so a wheel like this needs a guard. A real shaft would be much thicker than 11 mm, to keep it stiff and to allow for bending and a keyway.
Q: [8 marks] ★★ (#eng.selection) **B6.** A camera arm is a cantilever 0.90 m long with 60 N at its tip. The tip may move 4.0 mm. The arm has a solid square section of side \(b\). (a) Show that the mass needed is proportional to \(\rho/\sqrt E\). (b) Find the mass for S355 steel (£1.10 per kg), 6082-T6 aluminium (£3.50 per kg) and CFRP (carbon-fibre reinforced polymer: \(\rho = 1550\,\mathrm{kg\,m^{-3}}\), \(E = 110\,\mathrm{GPa}\), £28 per kg). (c) The film crew values every kilogram saved at £20. Which material should they buy?
H: Write the deflection formula with \(I = b^4/12\), solve for \(b^2\), and put it into \(m = \rho b^2 L\).
H: For (c), give each arm one total: its price plus £20 for each kilogram of its mass.
A: **(a)** \(\delta = \dfrac{FL^3}{3EI}\) with \(I = b^4/12\) gives \(b^2 = \sqrt{\dfrac{4FL^3}{E\delta}}\) [M1], so
\[m = \rho L b^2 = \rho L\sqrt{\frac{4FL^3}{E\delta}} \propto \frac{\rho}{\sqrt E}\] [A1]

**(b)** and **(c)**

| Material | \(b\) / mm | Mass / kg | Price / £ | Price + £20 per kg |
|---|---|---|---|---|
| S355 | 21.4 | 3.22 | 3.55 | 68.0 |
| 6082-T6 | 28.1 | 1.92 | 6.72 | 45.1 |
| CFRP | 25.1 | 0.880 | 24.6 | 42.2 |

[M1] [A1] [A1] (one for the method, one for the masses, one for the prices)

Total \(=\) price \(+\ 20 \times\) mass [M1] [A1]. Buy the CFRP arm [B1].

**How firm is this?** Aluminium and CFRP would tie when \(6.72 + 1.92v = 24.6 + 0.880v\), that is at \(v\) of about £17 per kilogram. A crew that valued mass a little less should buy aluminium.
Q: [7 marks] ★★ (#eng.failure) **B7.** A 6082-T6 rod of diameter 12 mm carries a pull that swings between 2 kN and 14 kN. Its fatigue strength for the life required, allowing for its surface, is 95 MPa, and its tensile strength is 310 MPa. (a) Find the safety factor on the Goodman line. (b) Find the smallest even number of millimetres for the diameter that gives a factor of at least 1.5.
H: Split the load into a mean and an amplitude before you turn either into a stress.
H: The Goodman line is \(\sigma_a/\sigma_e + \sigma_m/\sigma_{ts} = 1/n\). In (b), ask how each stress changes when \(d\) changes.
A: **(a)** Mean load 8 kN, amplitude 6 kN [B1].

\(A = 113\,\mathrm{mm^2}\), so \(\sigma_a = 53.1\,\mathrm{MPa}\) and \(\sigma_m = 70.7\,\mathrm{MPa}\) [M1] [A1].

\[\frac1n = \frac{\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_{ts}} = \frac{53.05}{95} + \frac{70.74}{310} = 0.787\] [M1]
\(n = 1.27\) [A1].

**(b)** Both stresses fall as \(1/d^2\), so \(n\) grows as \(d^2\): \(d \ge 12\sqrt{1.5/1.271} = 13.03\,\mathrm{mm}\) [M1]. Use 14 mm [A1].

**Check** for yield as well: the peak stress in the 12 mm rod is \(14\,000/113 = 124\,\mathrm{MPa}\), well under 260 MPa. Fatigue is the thing that matters here.
Q: [8 marks] ★★ (#eng.vibrations) **B8.** A 48 kg motor running at 930 rev/min sits on the end of an S275 flat strip 0.5 m long, 80 mm wide and 10 mm thick. Ignore the strip's mass and any damping. (a) Find the natural frequency. (b) The out-of-balance force is harmonic at the running speed. Find the magnification factor. (c) Find the bending stress at the wall from the motor's weight. (d) A colleague says: "Double the thickness. It will be safer." Is that right?

:::html
<figure class="fig small"><svg viewBox="0 0 330 170" role="img" aria-label="A flat steel strip 0.5 metres long, 80 millimetres wide and 10 millimetres thick, built into a wall at the left and carrying a 48 kilogram motor at its free end. The motor runs at 930 revolutions per minute."><path class="ln thick" d="M36 76L36 124"/><path class="ln thin" d="M36 76l-8 7M36 84l-8 7M36 92l-8 7M36 100l-8 7M36 108l-8 7M36 116l-8 7"/><rect class="fm2 s-ink sw1" x="36" y="97" width="184" height="6"/><rect class="f2 s-ink sw1" x="186" y="53" width="62" height="44"/><circle class="fp s-ink sw1" cx="217" cy="75" r="11"/><text class="tl" x="217" y="44" text-anchor="middle">motor, 48 kg</text><text class="tl" x="256" y="80">930</text><text class="tl" x="256" y="96">rev/min</text><path class="ln-m thin" d="M36 132L220 132"/><path class="ln-m thin" d="M36 127L36 137"/><path class="ln-m thin" d="M220 127L220 137"/><text class="tl" x="128" y="149" text-anchor="middle">0.5 m</text><text class="tl" x="115" y="90" text-anchor="middle">strip 80 × 10 mm</text></svg><figcaption>Problem B8: a motor at the end of a flat steel strip.</figcaption></figure>
:::

H: A cantilever acts as a spring of stiffness \(3EI/L^3\), and the thickness enters \(I\) cubed.
H: In (d), recalculate the frequency ratio and compare it with 1 and with \(\sqrt2\).
A: **(a)** \(I = 80 \times 10^3/12 = 6667\,\mathrm{mm^4}\) [B1]; \(k = 3EI/L^3 = 33.6\,\mathrm{kN\,m^{-1}}\) [M1]; \(f_n = \dfrac{1}{2\pi}\sqrt{33\,600/48} = 4.21\,\mathrm{Hz}\) [A1].

**(b)** 930 rev/min is 15.5 Hz, so \(r = 15.5/4.21 = 3.68\) and the magnification is \(1/|1 - r^2| = 0.080\) [A1].

**(c)** \(M = 48 \times 9.81 \times 0.5 = 235\,\mathrm{N\,m}\), \(Z = 80 \times 10^2/6 = 1333\,\mathrm{mm^3}\) [M1], \(\sigma = 177\,\mathrm{MPa}\), a factor of 1.56 on yield [A1].

**(d)** At 20 mm, \(I\) and \(k\) are 8 times larger, \(f_n = 11.9\,\mathrm{Hz}\), \(r = 1.30\) and the magnification is 1.44 [M1].

The static stress falls to 44 MPa, but the running speed is now close to resonance. The shaking force passed to the wall grows \(1.44/0.080\), about 18 times. The strip is 8 times stiffer, so the motor moves about \(18/8 = 2.3\) times as far. The section modulus is 4 times larger, so the alternating stress is about \(18/4 = 4.5\) times as large. It is not safer: it shakes harder and is more likely to fail by fatigue [A1].

A 15 mm strip is a fair compromise: 78 MPa, with \(r = 2.00\), still beyond \(\sqrt2\).
:::

### After Set B: what joins the two halves

In each of these, one chapter hands a single quantity to the next. Find it, and the question splits into two you have done before.

| Question | First half gives | Second half uses it for |
|---|---|---|
| B1 | the rod tension | the rod's diameter |
| B2 | the force in the strut | a buckling check |
| B3 | the moment at the wall | stress, then deflection |
| B4 | the motor torque | the current and speed |
| B5 | the accelerating torque | the shaft size |
| B6 | the side of the section | mass and cost |
| B7 | mean and amplitude of load | the Goodman line |
| B8 | stiffness of the strip | frequency and response |

If you got the first half wrong but used it correctly afterwards, you would still earn most of the later marks in an examination. So write the handed-over number clearly, with its unit, and carry on even if you doubt it.

## Set C ★★★: design problems

Allow 15 to 20 minutes each. Each ends with a decision, and a decision needs a reason. State the assumption that worries you most.

Read the whole question before you start. The later parts often tell you why the earlier ones matter, and the data for part (a) may be in the last sentence. Lay the answer out in the order of the parts, so that a reader can find each result.

:::try Set C
Q: [14 marks] ★★★ (#eng.bending) **C1. A footbridge.** A footbridge spans 9.0 m and is 1.8 m wide, on two simply supported beams, one under each edge. The design crowd load is 5.0 kN m⁻². The deck and handrails put 0.90 kN m⁻¹ on each beam. The rules are: a load factor of 1.5 on all loads for strength; a deflection under the unfactored load of no more than span/300; and a first natural frequency, with no people on it, above 3.0 Hz. For a uniform beam on two supports, \(f = \dfrac{\pi}{2}\sqrt{\dfrac{EI}{mL^4}}\), where \(m\) is the mass per metre that it carries, including itself.

| Universal beam | Mass / kg m⁻¹ | \(I\) / cm⁴ | \(Z\) / cm³ |
|---|---|---|---|
| 254 × 146 × 31 | 31 | 4413 | 351 |
| 305 × 165 × 40 | 40 | 8503 | 560 |
| 406 × 178 × 54 | 54 | 18 893 | 939 |

(a) Find the crowd load on each beam. (b) Choose the lightest suitable universal beam in S275. (c) Check its frequency. (d) Check a softwood glulam beam, 180 mm wide and 495 mm deep, with a design bending strength of 24 MPa. (Glulam is timber built up from glued layers.) (e) The embodied carbon is 2.45 kg CO₂e per kg for steel sections and 0.512 for glulam. Which should be built?
H: Each beam carries half the width of the deck.
H: Try the lightest section first. It may pass for strength and still fail on deflection. Remember to add its own weight.
H: For (d) use the table at the top of the chapter for softwood, and repeat the same three loads: crowd, deck and self-weight.
A: **(a)** Each beam carries a strip 0.90 m wide: \(5.0 \times 0.90 = 4.5\,\mathrm{kN\,m^{-1}}\) [B1].

**(b) Strength,** before self-weight: factored load \(1.5 \times (4.5 + 0.90) = 8.10\,\mathrm{kN\,m^{-1}}\), \(M = wL^2/8 = 82.0\,\mathrm{kN\,m}\) [M1]. Needed \(Z = 82.0 \times 10^6/275 = 298 \times 10^3\,\mathrm{mm^3}\), so even the 254 beam is strong enough [A1].

**Deflection** of the 254 beam, \(w = 5.40 + 0.304 = 5.70\,\mathrm{N\,mm^{-1}}\):
\(\delta = \dfrac{5wL^4}{384EI} = 52.6\,\mathrm{mm}\) [M1], above \(9000/300 = 30\,\mathrm{mm}\): fails [A1].

**305 × 165 × 40:** \(w = 5.79\,\mathrm{N\,mm^{-1}}\), \(\delta = 27.7\,\mathrm{mm}\): passes [A1].

With self-weight, the factored load is 8.69 kN m⁻¹, \(M = 88.0\,\mathrm{kN\,m}\) and \(\sigma = 157\,\mathrm{MPa}\): strength passes [A1].

**(c)** \(m = 900/9.81 + 40 = 132\,\mathrm{kg\,m^{-1}}\) [M1], and \(EI = 210 \times 10^9 \times 8503 \times 10^{-8} = 1.79 \times 10^7\,\mathrm{N\,m^2}\), so \(f = 7.14\,\mathrm{Hz}\): passes [A1].

**(d)** Mass \(0.180 \times 0.495 \times 650 = 57.9\,\mathrm{kg\,m^{-1}}\), so \(w = 5.40 + 0.568 = 5.97\,\mathrm{N\,mm^{-1}}\) [B1]. \(I = 180 \times 495^3/12 = 1.82 \times 10^9\,\mathrm{mm^4}\) and \(\delta = 23.4\,\mathrm{mm}\): passes [M1].

\(M = 1.5 \times 5.97 \times 9.0^2/8 = 90.6\,\mathrm{kN\,m}\), \(Z = 7.35 \times 10^6\,\mathrm{mm^3}\), \(\sigma = 12.3\,\mathrm{MPa}\), under 24 MPa: passes. Its frequency is 7.4 Hz [A1].

**(e)** Steel: \(2 \times 9.0 \times 40 \times 2.45 = 1760\,\mathrm{kg\,CO_2e}\). Glulam: \(2 \times 9.0 \times 57.9 \times 0.512 = 534\,\mathrm{kg\,CO_2e}\) [M1].

**Decision.** Build in glulam, about 70% less carbon, if the extra 190 mm of depth leaves enough clearance underneath and the timber is protected from standing water. If either cannot be met, use the 305 beam [A1].

**What the model leaves out:** the carbon of coatings and repairs, timber's creep under long loads, and the sideways stability of the beams.
Q: [14 marks] ★★★ (#eng.failure) **C2. A bicycle crank.** A 75 kg rider puts their whole weight on one pedal with the crank level. The crank is 170 mm long, the chainring has 44 teeth and the chain pitch (the distance between pins) is 12.7 mm. (a) Find the torque about the axle and the tension in the top run of the chain.

For hard riding the designer doubles the pedal force. (b) The aluminium crank arm at X, 130 mm from the pedal, is 30 mm deep (vertically) and 14 mm wide. Find the greatest bending stress. (c) The stress at X goes from zero to this value once in every turn. The alloy's fatigue strength at \(10^7\) cycles, with this finish, is 95 MPa and its tensile strength is 310 MPa. Find the Goodman safety factor.

(d) The steel pedal spindle is solid, with a shoulder 55 mm from the line of the pedal force. It turns with the crank while the force stays downwards. Its fatigue limit is 400 MPa and the shoulder raises the stress by a factor of 1.6. Choose 16, 17 or 18 mm for a factor of at least 1.4. (e) The rider pedals at 80 rev/min for 45 minutes a day on 250 days a year. What should the maker say about the crank's life?

:::html
<figure class="fig small"><svg viewBox="0 0 340 386" role="img" aria-label="Top, side view: a chainring of 44 teeth on the axle, and a level crank 170 millimetres long from the axle to the pedal, with the pedal force F downwards at its end. The chain leaves the top of the chainring backwards. Section X is 130 millimetres from the pedal. Bottom, view from above: the pedal spindle sticks out sideways from the end of the crank, and the pedal force acts on it 55 millimetres from the shoulder."><circle class="fm s-ink sw1" cx="100" cy="100" r="89"/><path class="f2 s-ink sw1" d="M100 90H270a10 10 0 0 1 0 20H100a10 10 0 0 1 0 -20Z"/><circle class="fp s-ink sw1" cx="100" cy="100" r="5"/><circle class="fp s-ink sw1" cx="270" cy="100" r="5"/><path class="c2 sw2" d="M100 11L8 11"/><text class="tl" x="4" y="25">chain</text><path class="c1 sw2" d="M270 112L270 162" marker-end="url(#ahs)"/><text class="tl" x="280" y="156">F</text><path class="ln thin dash" d="M140 83L140 117"/><text class="tl" x="142" y="77" text-anchor="middle">X</text><path class="ln-m thin" d="M140 222L270 222"/><path class="ln-m thin" d="M140 217L140 227"/><path class="ln-m thin" d="M270 217L270 227"/><text class="tl" x="205" y="238" text-anchor="middle">130 mm</text><path class="ln-m thin" d="M100 250L270 250"/><path class="ln-m thin" d="M100 245L100 255"/><path class="ln-m thin" d="M270 245L270 255"/><text class="tl" x="185" y="266" text-anchor="middle">170 mm</text><text class="tl" x="96" y="54" text-anchor="middle">44 teeth</text><text class="tl" x="20" y="290">from above</text><rect class="f2 s-ink sw1" x="70" y="300" width="172" height="14"/><rect class="fm2 s-ink sw1" x="232" y="314" width="10" height="66"/><text class="tl" x="150" y="332" text-anchor="middle">crank</text><circle class="fi" cx="237" cy="369" r="3"/><text class="tl" x="222" y="373" text-anchor="end">F here</text><text class="tl" x="256" y="346">55 mm</text><path class="ln-m thin" d="M250 314L250 369"/><path class="ln-m thin" d="M245 314L255 314"/><path class="ln-m thin" d="M245 369L255 369"/><text class="tl" x="222" y="348" text-anchor="end">spindle</text></svg><figcaption>Problem C2: the right-hand crank, level and pointing forwards, seen from the side (top) and from above (bottom).</figcaption></figure>
:::

H: The chain wraps round a circle whose circumference is 44 pitches.
H: The arm is a cantilever. At X its arm length is measured from the pedal, not from the axle.
H: In (d), picture one point on the spindle as the crank turns half a revolution. It moves from the stretched side to the squashed side.
A: **(a)** Torque \(= 75 \times 9.81 \times 0.170 = 125\,\mathrm{N\,m}\) [B1].

Pitch radius \(= \dfrac{44 \times 12.7}{2\pi} = 88.9\,\mathrm{mm}\) [M1]; tension \(= 125/0.0889 = 1.41\,\mathrm{kN}\) [A1].

**(b)** Force \(= 2 \times 736 = 1470\,\mathrm{N}\); \(M = 1470 \times 0.130 = 191\,\mathrm{N\,m}\) [M1]. \(Z = bd^2/6 = 14 \times 30^2/6 = 2100\,\mathrm{mm^3}\) [B1]. \(\sigma = 91.1\,\mathrm{MPa}\) [A1].

**(c)** A load from zero to a maximum has \(\sigma_a = \sigma_m = 45.5\,\mathrm{MPa}\) [B1].
\[\frac1n = \frac{45.5}{95} + \frac{45.5}{310} = 0.626\] [M1]
\(n = 1.60\) [A1].

**(d)** The stress at each point of the spindle swings from tension to equal compression: it is fully reversed, with no mean. \(M = 1470 \times 0.055 = 80.9\,\mathrm{N\,m}\) and \(\sigma = 32M/(\pi d^3)\).

16 mm: \(201 \times 1.6 = 322\,\mathrm{MPa}\), \(n = 400/322 = 1.24\): not enough [M1].

17 mm: \(168 \times 1.6 = 268\,\mathrm{MPa}\), \(n = 1.49\) [A1]. Choose 17 mm [A1].

**(e)** Cycles a year \(= 80 \times 45 \times 250 = 900\,000\) [M1], so \(10^7\) cycles take about 11 years.

**Decision.** Aluminium has no true fatigue limit, so the crank does not last for ever. The maker should give a service life, say replacement at 10 years, with a yearly look for cracks at the pedal hole and the axle end [A1].

**Assumption to worry about:** the sideways offset of the pedal also twists the arm, which this model ignores. It would raise the stress and lower the factor.
Q: [13 marks] ★★★ (#eng.mechanics) **C3. A workshop hoist.** A hoist must lift 260 kg (hook included) at about 0.25 m s⁻¹, starting with an acceleration of 0.50 m s⁻². The rope winds on a drum of diameter 200 mm. The induction motor runs at 1420 rev/min under load. (a) Find the rope tension while the load accelerates. (b) Choose a gear ratio from 30 : 1, 60 : 1 and 100 : 1. (c) The gearbox efficiency is 0.65. Choose a motor from 0.55, 0.75, 1.1 and 1.5 kW. (d) The drum shaft has an allowable shear stress of 40 MPa, a low value that leaves room for bending. Choose 30, 35 or 40 mm for its diameter, from the torque. (e) The workshop rule is a factor of 8 on a rope's breaking load. Ropes of 6, 7 and 8 mm break at 19, 26 and 34 kN. Choose one, and say what else the hoist must have.

:::html
<figure class="fig small"><svg viewBox="0 0 330 240" role="img" aria-label="An electric motor drives a gearbox, which turns a drum of 200 millimetre diameter. A wire rope wound on the drum holds a load of 260 kilograms."><rect class="f2 s-ink sw1" x="14" y="40" width="62" height="46"/><text class="tl" x="45" y="68" text-anchor="middle">motor</text><rect class="f2 s-ink sw1" x="98" y="34" width="72" height="58"/><text class="tl" x="134" y="68" text-anchor="middle">gearbox</text><path class="ln thick" d="M76 63L98 63"/><path class="ln thick" d="M170 63L206 63"/><path class="ln thick" d="M262 63L278 63"/><rect class="fm s-ink sw1" x="206" y="33" width="56" height="60"/><text class="tl" x="234" y="22" text-anchor="middle">drum, 200 mm diameter</text><path class="c2 sw2" d="M219 33L219 93"/><path class="c2 sw2" d="M224 33L224 93"/><path class="c2 sw2" d="M229 33L229 93"/><path class="c2 sw2" d="M234 33L234 160"/><rect class="f2 s-ink sw1" x="206" y="160" width="56" height="40"/><text class="tl" x="234" y="185" text-anchor="middle">260 kg</text><text class="tl" x="242" y="126">rope</text><path class="c1 sw2" d="M182 190L182 154" marker-end="url(#ahs)"/><text class="tl" x="174" y="178" text-anchor="end">lift</text></svg><figcaption>Problem C3: the workshop hoist.</figcaption></figure>
:::

H: The rope must both hold the load and accelerate it.
H: The drum turns once for each \(\pi D\) of rope. That gives the drum speed you need.
H: The torque on the drum is the tension times the drum's radius. Power is torque times angular speed, divided by the efficiency.
A: **(a)** \(T = m(g + a) = 260 \times (9.81 + 0.50)\) [M1] \(= 2.68\,\mathrm{kN}\) [A1].

**(b)** Drum speed wanted \(= \dfrac{0.25}{\pi \times 0.200} \times 60 = 23.9\,\mathrm{rev\,min^{-1}}\) [M1]; ratio \(= 1420/23.87 = 59.5\) [A1]. Choose 60 : 1, giving 23.7 rev/min and \(0.248\,\mathrm{m\,s^{-1}}\) [A1].

**(c)** Drum torque \(= 2681 \times 0.100 = 268\,\mathrm{N\,m}\), \(\omega = 2.48\,\mathrm{rad\,s^{-1}}\) [M1]. Motor power \(= T\omega/\eta = 1022\,\mathrm{W}\) [A1]. Choose 1.1 kW [A1].

**(d)** \(d^3 = \dfrac{16T}{\pi\tau} = \dfrac{16 \times 268\,060}{\pi \times 40}\) [M1], \(d = 32.4\,\mathrm{mm}\) [A1]. Choose 35 mm, which works at 32 MPa [A1].

**(e)** Breaking load needed \(= 8 \times 2.68 = 21.4\,\mathrm{kN}\): the 7 mm rope (factor 9.7; the 6 mm rope gives only 7.1) [B1].

**Decision.** A drive with an efficiency above 50% can be driven backwards by its load, as a screw can in [Mechanisms](#eng.mechanics). So the hoist needs a brake that holds when the power is off [B1].

**Check.** Useful power at speed is \(260 \times 9.81 \times 0.248 = 632\,\mathrm{W}\), and \(632/0.65 = 973\,\mathrm{W}\), close to (c), which includes the acceleration.
Q: [12 marks] ★★★ (#eng.rotation) **C4. A flywheel for a press.** A press blanks discs 80 mm in diameter from 5.0 mm steel sheet of shear strength 320 MPa. The work for one stroke is about \(0.6F_{\max}t\), where \(t\) is the sheet thickness. It makes 40 strokes a minute. A flywheel turning at a mean 360 rev/min supplies the punching energy, with a coefficient of fluctuation of speed of 0.15. (a) Find the greatest punching force and the work per stroke. (b) The drive is 85% efficient. Choose a motor of 0.75, 1.1 or 1.5 kW. (c) Find the mass moment of inertia required. (d) The flywheel is a solid disc 60 mm thick, inside a guard that takes at most 650 mm diameter. Find the diameter and mass in grey cast iron (£1.00 per kg), S275 steel (£1.10) and aluminium (£3.50). (e) Choose, and check the stress at the rim.
H: The punch shears a cylinder of metal: its area is the circumference times the thickness.
H: The motor runs all the time, so it needs only the average power.
H: \(\Delta E = I_m\omega^2 C_s\). For a solid disc \(I_m = \tfrac12 \rho\pi R^4 t\).
A: **(a)** \(F = \pi D t \tau = \pi \times 80 \times 5.0 \times 320\) [M1] \(= 402\,\mathrm{kN}\) [A1]. Work \(= 0.6 \times 402\,000 \times 0.005 = 1.21\,\mathrm{kJ}\) [A1].

**(b)** Average power \(= 1206 \times 40/60 = 804\,\mathrm{W}\); input \(= 804/0.85 = 946\,\mathrm{W}\) [M1]. Choose 1.1 kW [A1].

**(c)** \(\omega = 37.7\,\mathrm{rad\,s^{-1}}\). \(I_m = \dfrac{\Delta E}{\omega^2 C_s} = \dfrac{1206}{37.7^2 \times 0.15}\) [M1] \(= 5.66\,\mathrm{kg\,m^2}\) [A1].

**(d)** \(R = \left(\dfrac{2I_m}{\rho\pi t}\right)^{1/4}\), and mass \(= \rho\pi R^2 t\) [M1].

| Material | Diameter / mm | Mass / kg | Cost / £ |
|---|---|---|---|
| cast iron | 604 | 124 | 124 |
| S275 | 591 | 129 | 142 |
| aluminium | 772 | 75.9 | 266 |

[A1] [A1]

**(e)** Aluminium does not fit the guard. **Choose cast iron**: cheapest, fits, and can be cast with its hub in one piece [B1].

Rim speed \(= \omega R = 11.4\,\mathrm{m\,s^{-1}}\), so the hoop stress is about \(\rho v^2 = 0.93\,\mathrm{MPa}\), tiny beside the tensile strength of grey cast iron, about 250 MPa (the value in [Choosing a material](#eng.selection)). Cast iron's brittleness is acceptable at this speed [B1].

**Check.** The speed runs between 333 and 387 rev/min. The wheel holds \(\tfrac12 I_m\omega^2 = 4.02\,\mathrm{kJ}\) and lends 1.21 kJ of it on each stroke.
Q: [14 marks] ★★★ (#eng.trusses) **C5. A jib crane.** The wall crane below lifts 400 kg. The design load is 1.3 times the weight, to allow for jerks. Ignore the weight of the crane. A light side brace, not drawn, holds C against moving sideways. (a) Find two members that carry no force. (b) Find the forces in the top and lower chords. (c) Find the forces from the wall on pins A and B. (d) The top chord is a solid S275 rod with an allowable stress of 150 MPa. Choose 10, 12 or 16 mm. (e) The lower chord is one continuous steel tube with a 3.2 mm wall. Choose an outside diameter of 42.4, 48.3 or 60.3 mm for a factor of at least 3 against buckling. Then explain what would happen if someone took out both of the members you found in (a).

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="A wall crane. Pin B on the wall is 1.5 metres above pin A. A horizontal top chord runs from B through joint E to the tip D, 4.0 metres out. A straight sloping lower chord runs from A through joint C to D. A vertical member joins C to E and a diagonal joins B to C. E and C are half way along. The load W hangs at D."><path class="ln thick" d="M30 36L30 180"/><path class="ln thin" d="M30 38l-8 7M30 48l-8 7M30 58l-8 7M30 68l-8 7M30 78l-8 7M30 88l-8 7M30 98l-8 7M30 108l-8 7M30 118l-8 7M30 128l-8 7M30 138l-8 7M30 148l-8 7M30 158l-8 7M30 168l-8 7"/><path class="ln" d="M30 160L44 160"/><path class="ln" d="M30 61L44 61"/><path class="ln sw2" d="M44 61L176 61"/><path class="ln sw2" d="M176 61L308 61"/><path class="ln sw2" d="M44 160L176 110.5"/><path class="ln sw2" d="M176 110.5L308 61"/><path class="ln sw2" d="M176 110.5L176 61"/><path class="ln sw2" d="M44 61L176 110.5"/><circle class="fp s-ink sw1" cx="44" cy="160" r="3.5"/><circle class="fp s-ink sw1" cx="44" cy="61" r="3.5"/><circle class="fp s-ink sw1" cx="176" cy="110.5" r="3.5"/><circle class="fp s-ink sw1" cx="308" cy="61" r="3.5"/><circle class="fp s-ink sw1" cx="176" cy="61" r="3.5"/><text class="tl" x="48" y="180" text-anchor="middle">A</text><text class="tl" x="50" y="52" text-anchor="middle">B</text><text class="tl" x="182" y="130.5" text-anchor="middle">C</text><text class="tl" x="322" y="55" text-anchor="middle">D</text><text class="tl" x="176" y="52" text-anchor="middle">E</text><path class="c1 sw2" d="M308 67L308 119" marker-end="url(#ahs)"/><text class="tl" x="308" y="137" text-anchor="middle">W</text><path class="ln-m thin" d="M44 200L176 200"/><path class="ln-m thin" d="M44 195L44 205"/><path class="ln-m thin" d="M176 195L176 205"/><text class="tl" x="110" y="217" text-anchor="middle">2.0 m</text><path class="ln-m thin" d="M176 200L308 200"/><path class="ln-m thin" d="M176 195L176 205"/><path class="ln-m thin" d="M308 195L308 205"/><text class="tl" x="242" y="217" text-anchor="middle">2.0 m</text><text class="tl" x="94" y="30">1.5 m from A to B</text></svg><figcaption>Problem C5: a wall-mounted jib crane. All joints are pinned.</figcaption></figure>
:::

H: Look for a joint with no load where two members are in line.
H: Then start at D, where the load is. The lower chord falls 0.75 m over each 2.0 m.
H: Buckling depends on the unbraced length. Ask what stops point C from moving in the plane of the frame.
A: **(a)** At E, BE and ED are in line and no load acts, so CE carries nothing [B1]. Then at C, AC and CD are in line and CE is empty, so BC carries nothing [B1].

**(b)** \(W = 1.3 \times 400 \times 9.81 = 5.10\,\mathrm{kN}\) [B1]. Length CD \(= \sqrt{2.0^2 + 0.75^2} = 2.14\,\mathrm{m}\). At D: \(F_{CD} \times 0.75/2.136 = 5.10\) [M1], so the lower chord carries 14.5 kN in compression [A1] and the top chord \(14.53 \times 2.0/2.136 = 13.6\,\mathrm{kN}\) in tension [A1].

**(c)** At B the wall holds the top chord back with 13.6 kN, horizontally [M1]. At A it pushes along the lower chord with 14.5 kN: 13.6 kN horizontally away from the wall and 5.10 kN upwards [A1].

**(d)** \(A \ge 13\,600/150 = 90.7\,\mathrm{mm^2}\), so \(d \ge 10.7\,\mathrm{mm}\) [M1]. Choose 12 mm [A1].

**(e)** The unbraced length is 2.14 m. \(P_{cr} = \pi^2EI/L^2\) [M1]:

| Tube | \(I\) / mm⁴ | \(P_{cr}\) / kN | factor |
|---|---|---|---|
| 42.4 × 3.2 | 76 200 | 34.6 | 2.4 |
| 48.3 × 3.2 | 116 000 | 52.6 | 3.6 |

Choose 48.3 mm [A1].

BC ties C to the wall, so C cannot move in the plane of the frame. With BC and CE gone, nothing holds the middle of the chord, and the unbraced length becomes 4.27 m [M1]. \(P_{cr}\) falls to a quarter, 13.2 kN, which is less than the 14.5 kN it carries: the chord buckles [A1].

**Decision.** Keep both members, although they carry no force in the simple analysis. BC braces the chord, and CE holds joint E in place. Do not forget the side brace: a flat frame gives C no support out of its own plane.
:::

### Change one thing

Examiners and interviewers like to ask "what if?" after a design. Try each of these before you read the reply.

**C1, if the span were 10 m.** Deflection grows as \(L^4\), so the 305 beam's 27.7 mm becomes \(27.7 \times (10/9)^4 = 42\,\mathrm{mm}\), over the new limit of 33 mm. An extra metre, 11% more span, costs 52% more deflection. You would move up to the 406 beam. Here the self-weight hardly changes the story, because the loads on the deck are far bigger.

**C2, if the rider weighed 100 kg.** Every stress rises in proportion to the weight, so every safety factor falls to three quarters. The crank drops from 1.60 to 1.20 and the 17 mm spindle from 1.49 to 1.12, under the 1.4 wanted. One design for all riders must use the heaviest rider it promises to carry, and should print that limit.

**C3, with a 100 : 1 gearbox.** The drum turns at 14.2 rev/min and the load rises at 0.149 m s⁻¹, 40% slower. The motor now needs only about 610 W, so 0.75 kW would do. Power buys speed. The rope and shaft forces barely change, because they come from the load.

**C4, with half the speed fluctuation.** \(C_s = 0.075\) doubles \(I_m\). For the same thickness the radius grows by \(2^{1/4}\), and the cast-iron wheel becomes about 719 mm across: too big for the guard. Keep the diameter and double the thickness instead, which doubles the mass.

**C5, with the load hanging from E.** CE is now in compression with the full 5.10 kN. It passes the load to C, where the lower chord part AC and the diagonal BC share it: 7.26 kN each, AC squashed and BC stretched. CD and ED carry nothing. A member with "no force" is only idle for one position of the load, so a crane with a travelling hoist needs every member checked at every position.

### After Set C: what makes a design answer good

A calculation says what happens to one design. An engineer is paid for the next step.

- **The limit that decides.** In C1 the beam was strong enough long before it was stiff enough. In C5 buckling, not stress, sized the tube. Name the limit that governs, because it tells you what to change.
- **What a change would do.** Depth helps deflection with its cube, width only in proportion. Halving an unbraced length multiplies the buckling load by four.
- **What you assumed.** Pinned joints, a steady load, a perfect surface. Each answer above named the one most likely to be untrue.
- **A decision a person could act on.** "17 mm", "brace at C", "replace at 10 years". "It depends" is not a decision; "17 mm, unless the rider is heavier than 75 kg" is.

## Open problems

These have no single right answer. State your assumptions, work to one or two figures, and give a range. See the Fermi method in [Units and estimation](#eng.units). One model answer follows each.

A marker reads an estimate for three things: a model simple enough to calculate, numbers you can defend from everyday experience, and a comment on which assumption moves the answer most. An answer outside the model range is not wrong if your assumptions are sensible and your working follows from them.

:::try Open problems
Q: (#eng.dynamics) **O1.** Estimate the motor power of a busy escalator that climbs one floor of a station, a rise of 5 m.
H: Count the people standing on it at one moment. Each is being raised at the vertical part of the escalator's speed.
A: **Assume** a slope of 30°, so the slope length is 10 m; a step about 0.4 m deep, so 25 steps; one 75 kg person on each; and a speed of 0.5 m s⁻¹.

Vertical speed \(= 0.5\sin 30^\circ = 0.25\,\mathrm{m\,s^{-1}}\). Useful power \(= 25 \times 75 \times 9.81 \times 0.25 = 4.6\,\mathrm{kW}\). With a drive 75% efficient, about 6 kW.

**Range:** 3 to 10 kW. Half as many riders halves the lifting power, while moving the steps and handrail costs a few kilowatts even when empty.
Q: (#eng.mechanics) **O2.** Roughly what dynamic load rating \(C\) should a car's wheel bearing have?
H: First count the revolutions in the car's life. A ball bearing's life is \((C/F)^3\) million revolutions.
A: **Assume** a life of 200 000 km and a tyre 0.63 m in diameter. Circumference 1.98 m, so about \(1.0 \times 10^8\) revolutions, or 101 million.

Then \(C/F = 101^{1/3} = 4.7\). A 1500 kg car puts about 4 kN on each wheel, so \(C \approx 19\,\mathrm{kN}\).

**Range:** 20 to 40 kN in practice, because potholes and cornering add to the load, and very few bearings are allowed to fail early.
Q: (#eng.torsion) **O3.** How thick must the softwood legs of a four-legged stool be, if each is 450 mm long?
H: Think about the worst way of sitting down, and about which failure a long thin leg suffers.
A: **Assume** a 100 kg person who drops onto the stool (factor 3), and an uneven floor so that two legs take it all: \(100 \times 9.81 \times 3/2 = 1.47\,\mathrm{kN}\) per leg.

A leg is a strut. With pinned ends and a factor of 5 against buckling, \(I = \dfrac{5PL^2}{\pi^2E} = 12\,600\,\mathrm{mm^4}\). For a round leg \(d = (64I/\pi)^{1/4} = 22.5\,\mathrm{mm}\).

**Range:** 20 to 35 mm. The direct stress in a 25 mm leg is only about 3 MPa. Real legs are decided by their joints and by sideways forces when someone tips back.
:::

## Which question uses what

| Question | Chapters | What it tests |
|---|---|---|
| A1 | Stress and strain | stress and extension |
| A2 | Mechanisms | compound gear ratio |
| A3 | Vibrations | frequency from static sag |
| A4 | Statics | friction on a slope |
| A5 | Torsion | power from torque |
| A6 | Failure | fracture or yield |
| A7 | Manufacturing | cutting speed and time |
| A8 | Materials | resilience |
| B1 | Statics, Stress | moments, then sizing a tie |
| B2 | Trusses, Torsion and buckling | joint method, Euler |
| B3 | Beams, Bending | strength and deflection |
| B4 | Motors, Mechanisms | torque, current, losses |
| B5 | Rotating machinery, Torsion | inertia, shaft size |
| B6 | Selection, Bending | index and value of mass |
| B7 | Failure, Stress | mean and amplitude |
| B8 | Vibrations, Bending | resonance against strength |
| C1 | Bending, Vibrations, Selection | a footbridge |
| C2 | Statics, Bending, Failure | a crank and spindle |
| C3 | Dynamics, Mechanisms, Torsion | a hoist |
| C4 | Manufacturing, Rotating machinery, Selection | a flywheel |
| C5 | Trusses, Stress, Torsion and buckling | a crane |
| O1 to O3 | Dynamics, Mechanisms, Torsion and buckling | estimating |

:::recap
- Five minutes: draw, list knowns with units, name the principle, count unknowns, estimate.
- Ask whether the answer depends on everything it should. A missing length or speed means a missing principle.
- Moving things need \(F = ma\), energy or rotation, not only equilibrium.
- A design has several ways to fail: check strength, deflection, buckling, fatigue and vibration, and see which one decides.
- Choose from the sizes on offer by rounding the safe way, then check the chosen one.
- Include self-weight once you have a trial size.
- End with a decision, its reason, and the assumption that worries you most.
:::

:::links
- practise: [I Want to Study Engineering](https://i-want-to-study-engineering.org/) · i-want-to-study-engineering.org · problem sets that do not name the method
- practise: [Isaac Science](https://isaacscience.org/) · Isaac Science · mechanics problems with hints
- watch: [The Efficient Engineer](https://efficientengineer.com/topics/) · The Efficient Engineer · short videos to revise a method you have forgotten
- read: [Engineering Statics: internal forces](https://engineeringstatics.org/Chapter_08.html) · Engineering Statics · worked problems on shear and moment
- read: [MechaniCalc: strength of materials](https://mechanicalc.com/reference/strength-of-materials) · MechaniCalc · a formula reference to check against
Links checked 23 December 2026.
:::

Next: [Mixed problems: thermofluids, electronics and systems](#eng.problems2)

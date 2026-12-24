@chapter eng.stress
@title Stress, strain and safety factors
@level as
@paper First-year degree: solid mechanics · BTEC Unit 1 (B1.2) · H404 section 6.3
@time 7–9 hours
@summary Knowing the force in a part is only half the job. You will turn forces into stresses in rods, pins, joints and pressure vessels, allow for heat and holes, and choose sizes with a safety factor.

:::why
A 10 kN force is harmless in a thick steel bar and snaps a thin wire. What matters is how much force each square millimetre has to carry. That quantity is **stress**, and almost every decision about the size of a real part starts with it.
:::

## Before you start

You need [Deformation of solids](#phys.solids) (stress, strain, Young modulus), [Statics: forces, moments and free-body diagrams](#eng.statics) and [Units, dimensions and estimation](#eng.units).

:::try Warm-up
Q: (#phys.solids) A wire with a cross-sectional area of \(2.0\,\mathrm{mm^2}\) carries a tension of 300 N. Find the stress in pascals.
A: \(\sigma = \dfrac{300}{2.0 \times 10^{-6}} = 1.5 \times 10^8\,\mathrm{Pa}\).
Q: (#eng.statics) A light bar 1.5 m long is hinged at its left end and held level by a vertical cable at its right end. A 600 N load hangs 1.0 m from the hinge. Find the cable tension.
A: Moments about the hinge: \(T \times 1.5 = 600 \times 1.0\), so \(T = 400\,\mathrm{N}\).
Q: (#eng.units) Write 210 GPa in \(\mathrm{N\,mm^{-2}}\).
A: \(1\,\mathrm{GPa} = 1000\,\mathrm{N\,mm^{-2}}\), so it is \(210\,000\,\mathrm{N\,mm^{-2}}\).
:::

## Stress and strain, quickly

Statics tells you the **internal force** in a member: the tension in a tie, the compression in a strut. Now share that force over the area that carries it.

:::def Normal stress, \(\sigma\)
The internal force at right angles to a cut face, divided by the area of the face: \(\sigma = F/A\). Unit: pascal (Pa). Tension is positive, compression negative.
:::

:::def Normal strain, \(\varepsilon\)
The change in length divided by the original length: \(\varepsilon = \delta/L\). It has no unit.
:::

Below the elastic limit, stress is proportional to strain. The constant is the **Young modulus** \(E = \sigma/\varepsilon\), a property of the material, not of the part. Put the three relations together and you can find how far any bar stretches.

:::html
<figure class="fig small"><svg viewBox="0 0 330 196" role="img" aria-label="Three views of a bar built into a wall. Unloaded it has length L. Pulled by a force F it stretches by delta. Cut across, the cut face carries a uniform stress sigma equal to F divided by A."><path class="ln thick" d="M40 16L40 48"/><path class="ln thin" d="M40 16l-8 7M40 24l-8 7M40 32l-8 7M40 40l-8 7"/><rect class="fm s-ink sw1" x="40" y="22" width="190" height="20"/><text class="tl" x="135" y="15" text-anchor="middle">unloaded</text><path class="ln-m thin" d="M40 54L230 54"/><path class="ln-m thin" d="M40 50L40 58"/><path class="ln-m thin" d="M230 50L230 58"/><text class="tl" x="135" y="69" text-anchor="middle">L</text><path class="ln thick" d="M40 90L40 122"/><path class="ln thin" d="M40 90l-8 7M40 98l-8 7M40 106l-8 7M40 114l-8 7"/><rect class="f1 s-ink sw1" x="40" y="96" width="222" height="20"/><path class="c1 sw2" d="M264 106L304 106" marker-end="url(#ahs)"/><text class="tl" x="314" y="110" text-anchor="middle">F</text><path class="ln-m thin dash" d="M230 46L230 130"/><path class="ln-m thin dash" d="M262 118L262 130"/><path class="ln-m thin" d="M230 126L262 126"/><path class="ln-m thin" d="M230 122L230 130"/><path class="ln-m thin" d="M262 122L262 130"/><text class="tl" x="246" y="141" text-anchor="middle">δ</text><path class="ln thick" d="M40 151L40 183"/><path class="ln thin" d="M40 151l-8 7M40 159l-8 7M40 167l-8 7M40 175l-8 7"/><rect class="fm s-ink sw1" x="40" y="152" width="110" height="30"/><path class="c2 sw2" d="M152 156L188 156" marker-end="url(#ahs)"/><path class="c2 sw2" d="M152 167L188 167" marker-end="url(#ahs)"/><path class="c2 sw2" d="M152 178L188 178" marker-end="url(#ahs)"/><text class="tl" x="238" y="171" text-anchor="middle">σ = F / A</text><text class="tl" x="100" y="145" text-anchor="middle">cut here: area A</text></svg><figcaption>A bar in tension stretches by δ. Cut it anywhere: the stress is spread over the whole cut face, and the stresses add up to F.</figcaption></figure>
:::

:::formula Stress, strain and extension of a uniform bar
\[\sigma = \frac{F}{A} \qquad \varepsilon = \frac{\delta}{L} \qquad E = \frac{\sigma}{\varepsilon} \qquad \delta = \frac{FL}{AE}\]
\(F\) is the axial force, \(A\) the cross-sectional area, \(L\) the original length, \(\delta\) the extension and \(E\) the Young modulus. The **stiffness** of the bar (force per unit extension) is \(k = AE/L\).
:::

:::key Work in newtons and millimetres
\(1\,\mathrm{N\,mm^{-2}} = 1\,\mathrm{MPa}\). So put forces in N, lengths in mm, areas in \(\mathrm{mm^2}\) and \(E\) in \(\mathrm{N\,mm^{-2}}\): steel has \(E = 210\,000\,\mathrm{N\,mm^{-2}}\). Stresses then come out in MPa and extensions in mm, with no powers of ten to lose.
:::

These are the values this chapter uses. They are typical values: real ones vary with grade and treatment.

| Material | \(E\) / GPa | yield stress / MPa | \(\alpha\) / \(10^{-6}\,\mathrm{K^{-1}}\) |
|---|---|---|---|
| Structural steel S275 | 210 | 275 | 12 |
| Aluminium alloy 6082-T6 | 70 | 260 | 23 |
| Copper | 120 | 70 | 16.5 |
| Concrete | 30 | 40 (in compression) | not used here |

The last column is the thermal expansion coefficient, which you meet later in this chapter.

:::eg A machine of mass 1500 kg hangs from a solid steel rod 12 mm in diameter and 3.0 m long. Find the stress, strain and extension of the rod.
**Model.** The rod is in simple tension. Ignore its own weight (about 3 kg against 1500 kg).

**Force:** \(F = 1500 \times 9.81 = 14\,715\,\mathrm{N}\) [B1]

**Area:** \(A = \dfrac{\pi \times 12^2}{4} = 113\,\mathrm{mm^2}\) [M1]

**Stress:** \(\sigma = \dfrac{14\,715}{113.1} = 130\,\mathrm{MPa}\) [A1]

**Strain:** \(\varepsilon = \dfrac{130.1}{210\,000} = 6.20 \times 10^{-4}\) [A1]

**Extension:** \(\delta = \varepsilon L = 6.196 \times 10^{-4} \times 3000 = 1.86\,\mathrm{mm}\) [A1]

**Check and decide.** 130 MPa is less than half of the 275 MPa yield stress, so the rod stays elastic and returns to its length when the machine is removed. A stretch of under 2 mm in 3 m is what you expect of steel.
:::

:::warn Diameter is not radius, and mm² is not m²
The area of a round bar is \(\pi d^2/4\) from the diameter, or \(\pi r^2\) from the radius. Writing \(\pi d^2\) makes the area four times too big and the stress four times too small. And \(1\,\mathrm{m^2} = 10^6\,\mathrm{mm^2}\), not \(10^3\).
:::

## Safety factors and allowable stress

A part that reaches its **yield stress** takes a permanent stretch. A part that reaches its **tensile strength** (UTS), the greatest stress the material can stand in a tensile test, breaks. You never design a part to work at either. Loads may be bigger than expected, the material may be weaker than its typical value, holes and scratches raise the stress, and corrosion eats area away.

:::def Safety factor, \(n\)
The failure value divided by the working value, for example \(n = \sigma_y / \sigma\) for a safety factor on yield. It must be greater than 1.
:::

:::def Allowable stress
The greatest working stress the design permits: the failure stress divided by the required safety factor, \(\sigma_{allow} = \sigma_y / n\).
:::

The designer chooses \(n\), or a design standard sets it. It is larger when the loads are uncertain, when failure would be sudden, and when people could be hurt. It is smaller where weight is precious and everything is tested, as in aircraft.

:::key Choosing a size for strength
1. Find the greatest force the part must carry.
2. Choose the failure stress (usually yield for a metal) and the safety factor. Work out \(\sigma_{allow}\).
3. Required area: \(A \ge F/\sigma_{allow}\).
4. Turn the area into a dimension and round **up** to a size you can buy.
5. Check the actual stress with the size you chose.
:::

:::eg A tie in a roof truss carries a tension of 48 kN. It is to be a solid round S275 steel rod with a safety factor of at least 2.5 on yield. Rods come in diameters of 16, 20, 24 and 30 mm. Choose one.
**Allowable stress:** \(\sigma_{allow} = \dfrac{275}{2.5} = 110\,\mathrm{MPa}\) [M1]

**Required area:** \(A \ge \dfrac{48\,000}{110} = 436\,\mathrm{mm^2}\) [M1]

**Required diameter:** \(d \ge \sqrt{\dfrac{4 \times 436.4}{\pi}} = 23.6\,\mathrm{mm}\) [A1]

**Decision:** choose the 24 mm rod. [B1]

**Check.** Its area is 452 mm², so \(\sigma = 48\,000/452.4 = 106\,\mathrm{MPa}\) and the safety factor is \(275/106.1 = 2.59\). The 20 mm rod would have run at 153 MPa. If the rod ends are threaded, the area at the thread root (the bottom of the groove of the screw thread) is smaller than 452 mm², so the threads need their own check.
:::

:::warn Use the safety factor once
Either divide the strength by \(n\) (as above), or multiply the load by \(n\) and compare with the full strength. Do not do both: you would be designing with \(n^2\) and buying far too much metal.
:::

### When stiffness decides the size

Strength is not the only test. A part can be nowhere near breaking and still be useless because it stretches too much: a tie that lets a roof sag, or a machine frame that lets a tool wander. Then you size for **stiffness**, using \(A \ge FL/(E\delta_{max})\), and check the strength afterwards.

:::eg A horizontal tie 6.0 m long holds two walls of a workshop together. It carries 30 kN and must not stretch by more than 2.0 mm. Choose between steel and aluminium alloy rods, and size the chosen one for a safety factor of 2.5 on yield as well.
**Area needed for stiffness, steel:** \(A \ge \dfrac{FL}{E\delta} = \dfrac{30\,000 \times 6000}{210\,000 \times 2.0} = 429\,\mathrm{mm^2}\) [M1] [A1]

**Aluminium:** \(E\) is one third as large, so it needs three times the area: \(1286\,\mathrm{mm^2}\). [A1]

**Area needed for strength, steel:** \(\dfrac{30\,000}{275/2.5} = 273\,\mathrm{mm^2}\) [M1] [A1]

**Decision.** Stiffness asks for more steel than strength does, so stiffness decides. A solid steel rod needs \(d \ge 23.4\,\mathrm{mm}\): choose 24 mm. [A1]

**Check.** With \(A = 452\,\mathrm{mm^2}\) the stretch is \(\dfrac{30\,000 \times 6000}{452.4 \times 210\,000} = 1.89\,\mathrm{mm}\), inside the limit. Note that a stronger steel would not help at all: S355 has the same \(E\) as S275.
:::

## Shear stress: pins, bolts and rivets

Cut paper with scissors and the blades push in opposite directions, slightly offset. The paper fails by one face sliding past the other. That is **shear**.

:::def Shear stress, \(\tau\)
The force acting **along** a face, divided by the area of the face. The average shear stress is \(\tau = F/A\). Unit: Pa.
:::

A bolt or pin that holds two parts together is loaded in shear across its cross-section, the **shear plane**. How many shear planes it has depends on the joint.

:::def Single shear and double shear
A pin is in single shear when one cross-section carries the load, as in two overlapping plates. It is in double shear when two cross-sections share the load, as in a plate held in a forked end (a clevis).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 262" role="img" aria-label="Top: two overlapping plates joined by a pin, pulled opposite ways with force F. The pin has one shear plane where the plates meet. Bottom: a plate held in a fork by a pin. The pin has two shear planes, one above and one below the middle plate."><text class="tl tb" x="165" y="15" text-anchor="middle">Single shear</text><rect class="fm s-ink sw1" x="50" y="42" width="150" height="16"/><rect class="f1 s-ink sw1" x="130" y="58" width="150" height="16"/><rect class="f2 s-ink sw1" x="156" y="32" width="18" height="52"/><path class="c1 sw2" d="M48 50L14 50" marker-end="url(#ahs)"/><text class="tl" x="24" y="40" text-anchor="middle">F</text><path class="c1 sw2" d="M282 66L316 66" marker-end="url(#ahs)"/><text class="tl" x="306" y="56" text-anchor="middle">F</text><path class="ln thick dash" d="M146 58L184 58"/><text class="tl" x="165" y="102" text-anchor="middle">1 shear plane</text><text class="tl tb" x="165" y="132" text-anchor="middle">Double shear</text><rect class="f1 s-ink sw1" x="130" y="156" width="150" height="14"/><rect class="fm s-ink sw1" x="50" y="170" width="150" height="24"/><rect class="f1 s-ink sw1" x="130" y="194" width="150" height="14"/><rect class="f2 s-ink sw1" x="156" y="146" width="18" height="72"/><path class="c1 sw2" d="M48 182L14 182" marker-end="url(#ahs)"/><text class="tl" x="24" y="172" text-anchor="middle">F</text><path class="c1 sw2" d="M282 163L316 163" marker-end="url(#ahs)"/><text class="tl" x="306" y="153" text-anchor="middle">F/2</text><path class="c1 sw2" d="M282 201L316 201" marker-end="url(#ahs)"/><text class="tl" x="306" y="222" text-anchor="middle">F/2</text><path class="ln thick dash" d="M146 170L184 170"/><path class="ln thick dash" d="M146 194L184 194"/><text class="tl" x="165" y="240" text-anchor="middle">2 shear planes</text><text class="ts" x="165" y="256" text-anchor="middle">(dashed)</text></svg><figcaption>Single shear: one plane of the pin is cut. Double shear: two planes share the load, so each carries half.</figcaption></figure>
:::

:::formula Average shear stress in a pin or bolt
\[\tau = \frac{F}{N A} \qquad A = \frac{\pi d^2}{4}\]
\(F\) is the force carried by the pin, \(N\) the number of shear planes (1 for single shear, 2 for double), \(d\) the pin diameter.
:::

The word "average" matters. The real shear stress is greatest in the middle of the pin and zero at its edge, but design rules are written in terms of the average. Ductile steel yields in shear at roughly 0.6 of its yield stress in tension, so allowable shear stresses are lower than allowable tensile ones.

:::eg A 10 mm steel pin in a clevis joint is in double shear and carries 18 kN. The design limits the average shear stress to 100 MPa. Is the pin suitable? If not, would a 12 mm pin do?
**Area of one cross-section:** \(A = \dfrac{\pi \times 10^2}{4} = 78.5\,\mathrm{mm^2}\) [M1]

**Two shear planes:** \(\tau = \dfrac{18\,000}{2 \times 78.54} = 115\,\mathrm{MPa}\) [M1] [A1]

This is above 100 MPa, so the 10 mm pin is not suitable. [B1]

**12 mm pin:** \(\tau = \dfrac{18\,000}{2 \times 113.1} = 79.6\,\mathrm{MPa}\), which is acceptable. [A1]

**Decision:** use 12 mm. **Check:** the area ratio is \((12/10)^2 = 1.44\), and \(114.6/1.44 = 79.6\). Stress falls with the square of the diameter.
:::

## Bearing stress

The pin also presses against the side of the hole. If that contact stress is too high, the hole stretches into an oval and the joint works loose.

:::def Bearing stress, \(\sigma_b\)
The compressive contact stress between a pin and the side of its hole, taken as the force divided by the projected area \(d\,t\): the pin diameter times the thickness of the plate.
:::

The contact is really on a curved surface and is not uniform. The projected area \(d\,t\), the rectangle you see looking along the force, is the agreed simple measure: \(\sigma_b = F/(d\,t)\).

## A bolted lap joint: the weakest part governs

A joint can fail in more than one way, so you check every way and the smallest strength wins. Take two plates that overlap and are held by bolts.

:::html
<figure class="fig small"><svg viewBox="0 0 330 228" role="img" aria-label="Plan view: two steel plates 60 millimetres wide overlap and are joined by two bolts, one behind the other along the line of the 30 kilonewton pull. The net section passes through the first bolt hole. Side view: each plate is 6 millimetres thick, so each bolt is in single shear."><rect class="fm s-ink sw1" x="50" y="36" width="166" height="72"/><rect class="f1 s-ink sw1" x="124" y="36" width="166" height="72"/><circle class="f2 s-ink sw1" cx="150" cy="72" r="7.8"/><circle class="f2 s-ink sw1" cx="190" cy="72" r="7.8"/><path class="c3 sw2 dash" d="M150 24L150 62"/><path class="c3 sw2 dash" d="M150 82L150 120"/><text class="tl" x="150" y="17" text-anchor="middle">net section</text><path class="c1 sw2" d="M48 72L12 72" marker-end="url(#ahs)"/><text class="tl" x="27" y="62" text-anchor="middle">30 kN</text><path class="c1 sw2" d="M292 72L326 72" marker-end="url(#ahs)"/><text class="tl" x="311" y="62" text-anchor="middle">30 kN</text><path class="ln-m thin" d="M50 122L124 122"/><path class="ln-m thin" d="M50 118L50 126"/><path class="ln-m thin" d="M124 118L124 126"/><text class="tl" x="87" y="137" text-anchor="middle">plate A</text><path class="ln-m thin" d="M216 122L290 122"/><path class="ln-m thin" d="M216 118L216 126"/><path class="ln-m thin" d="M290 118L290 126"/><text class="tl" x="253" y="137" text-anchor="middle">plate B</text><rect class="fm s-ink sw1" x="50" y="166" width="166" height="10"/><rect class="f1 s-ink sw1" x="124" y="176" width="166" height="10"/><rect class="f2 s-ink sw1" x="143" y="166" width="14" height="20"/><rect class="f2 s-ink sw1" x="139" y="158" width="22" height="8"/><rect class="f2 s-ink sw1" x="139" y="186" width="22" height="8"/><rect class="f2 s-ink sw1" x="183" y="166" width="14" height="20"/><rect class="f2 s-ink sw1" x="179" y="158" width="22" height="8"/><rect class="f2 s-ink sw1" x="179" y="186" width="22" height="8"/><path class="c1 sw2" d="M48 171L12 171" marker-end="url(#ahs)"/><path class="c1 sw2" d="M292 181L326 181" marker-end="url(#ahs)"/><text class="tl" x="170" y="214" text-anchor="middle">one shear plane in each bolt</text></svg><figcaption>The lap joint of the worked example, seen from above and from the side. The plate is weakest across a bolt hole, where the net width is 47 mm.</figcaption></figure>
:::

:::key The three checks on a bolted joint
1. **Bolt shear:** \(\tau = F_{bolt}/(N A)\), with \(F_{bolt}\) the share of the load on one bolt.
2. **Bearing:** \(\sigma_b = F_{bolt}/(d\,t)\) on the thinner plate.
3. **Plate tension at the holes:** \(\sigma = F/A_{net}\), where \(A_{net} = (\text{width} - \text{holes across the width}) \times t\).
:::

:::eg Two S275 plates, each 60 mm wide and 6 mm thick, are joined by two 12 mm bolts in line with a 30 kN pull, in 13 mm holes. The limits are 150 MPa for bolt shear, 300 MPa for bearing and 165 MPa for tension on the net section. Check the joint and find the greatest load it may carry.
**Share the load.** Take each bolt to carry half: \(15\,\mathrm{kN}\). [B1]

**Bolt shear** (single): \(\tau = \dfrac{15\,000}{113.1} = 133\,\mathrm{MPa} < 150\) [M1] [A1]

**Bearing:** \(\sigma_b = \dfrac{15\,000}{12 \times 6} = 208\,\mathrm{MPa} < 300\) [A1]

**Plate tension.** At the first hole the plate still carries the whole 30 kN. Net area \(= (60 - 13) \times 6 = 282\,\mathrm{mm^2}\), so \(\sigma = \dfrac{30\,000}{282} = 106\,\mathrm{MPa} < 165\) [M1] [A1]

**All three pass.** For the greatest load, turn each limit into a force:

- bolt shear: \(2 \times 150 \times 113.1 = 33.9\,\mathrm{kN}\)
- bearing: \(2 \times 300 \times 72 = 43.2\,\mathrm{kN}\)
- plate tension: \(165 \times 282 = 46.5\,\mathrm{kN}\) [M1]

**Decision.** The joint may carry 33.9 kN, set by bolt shear. [A1] To strengthen it, work on the bolts first: thicker plates would not help at all.
:::

:::exam Name the failure you are checking
Write "bolt shear", "bearing" or "plate tension" before each calculation, and finish with one sentence saying which governs. Three correct numbers with no decision is an unfinished design.
:::

:::board
Unit 1 of the Pearson BTEC National in Engineering (Extended Certificate) is a written exam that comes with a formulae booklet, so practise choosing the right formula and naming every symbol in it, including the number of shear planes.
:::

## Poisson's ratio and shear modulus

Stretch a rubber band and it gets thinner. Metals do the same, by amounts too small to see.

:::def Poisson's ratio, \(\nu\)
For a bar in simple tension or compression, \(\nu = -\dfrac{\text{lateral strain}}{\text{axial strain}}\). It has no unit. Typical values are 0.3 for steel and 0.33 for aluminium.
:::

The minus sign keeps \(\nu\) positive: a positive axial strain (longer) goes with a negative lateral strain (thinner).

Shear also strains a material. A square face pushed sideways becomes a rhombus.

:::def Shear strain, \(\gamma\), and shear modulus, \(G\)
The shear strain is the small angle, in radians, by which a right angle in the material changes. Below the elastic limit \(\tau = G\gamma\), where \(G\) is the shear modulus.
:::

A shear can be seen as a stretch along one diagonal and a squash along the other, so \(G\) is not independent of \(E\) and \(\nu\). For a material whose properties are the same in every direction (most metals, near enough):

:::formula Linking the elastic constants
\[E = 2G(1 + \nu)\]
\(E\) is the Young modulus, \(G\) the shear modulus and \(\nu\) Poisson's ratio. For steel, \(G = 81\,\mathrm{GPa}\); for aluminium, \(G = 26\,\mathrm{GPa}\).
:::

:::eg An aluminium alloy rod, 20 mm in diameter, is pulled with 30 kN. Find the change in its diameter, and estimate \(G\) from \(E = 70\,\mathrm{GPa}\) and \(\nu = 0.33\).
**Axial stress:** \(\sigma = \dfrac{30\,000}{314.2} = 95.5\,\mathrm{MPa}\) [M1]

**Axial strain:** \(\varepsilon = \dfrac{95.49}{70\,000} = 1.364 \times 10^{-3}\) [A1]

**Lateral strain:** \(-\nu\varepsilon = -0.33 \times 1.364 \times 10^{-3} = -4.50 \times 10^{-4}\) [M1]

**Change in diameter:** \(-4.502 \times 10^{-4} \times 20 = -0.0090\,\mathrm{mm}\): the rod gets 9 thousandths of a millimetre thinner. [A1]

**Shear modulus:** \(G = \dfrac{E}{2(1 + \nu)} = \dfrac{70}{2 \times 1.33} = 26.3\,\mathrm{GPa}\) [A1]

**Check.** This agrees with the measured 26 GPa. A diameter change this small matters in precision machines: it can turn a sliding fit into a loose one.
:::

## Temperature and thermal stress

Heat a bar and it grows. For a rise of \(\Delta T\), the **thermal strain** is \(\varepsilon_T = \alpha \Delta T\), where \(\alpha\) is the coefficient of linear expansion. A free bar simply gets longer by \(\alpha L \Delta T\), with **no stress at all**.

Now stop it. Picture it in two steps: let the bar expand freely, then push it back to its old length. The push is a compressive strain \(\alpha\Delta T\), and strain times \(E\) is stress.

:::def Thermal stress
The stress set up in a part when its change in length due to a temperature change is wholly or partly prevented.
:::

:::formula Stress when expansion is fully prevented
\[\sigma = E \alpha \Delta T\]
\(E\) is the Young modulus, \(\alpha\) the coefficient of linear expansion and \(\Delta T\) the temperature change. Heating gives compression; cooling gives tension. The length and the area do not appear.

If a gap \(g\) lets the part grow a little before it touches, \(\sigma = E\left(\alpha\Delta T - \dfrac{g}{L}\right)\), provided the gap closes.
:::

:::eg A long length of continuous welded rail has a cross-section of \(7500\,\mathrm{mm^2}\) and is held so that it cannot expand. It was fixed down stress-free and then warms by 30 K. Find the stress and the force in the rail. Then find how much a free 36 m rail would have lengthened.
**Stress:** \(\sigma = E\alpha\Delta T = 210\,000 \times 12 \times 10^{-6} \times 30 = 75.6\,\mathrm{MPa}\), compressive [M1] [A1]

**Force:** \(F = \sigma A = 75.6 \times 7500 = 567\,000\,\mathrm{N} = 567\,\mathrm{kN}\) [A1]

**Free expansion of 36 m:** \(\delta = \alpha L \Delta T = 12 \times 10^{-6} \times 36\,000 \times 30 = 13.0\,\mathrm{mm}\) [A1]

**Check and decide.** The stress is well below yield, but a force of 567 kN can buckle a long thin member sideways. That is why welded track is clipped firmly to heavy sleepers bedded in stone, and fixed down at a carefully chosen temperature. Older jointed track leaves a gap between rails instead: you hear it as the wheels cross.
:::

:::warn Thermal stress does not depend on length
A 1 m bar and a 1 km rail, both fully held and warmed by 30 K, have the same stress. A longer bar wants to grow more, but it also has more length over which to be squashed. The **gap** you need, though, does grow with length.
:::

Bridges therefore sit on bearings that let one end slide, with a toothed or rubber-filled expansion joint in the road. Long pipes get loops or bellows. The design choice is always the same: allow the movement, or carry the stress.

## Two materials sharing a load

A concrete column has steel bars inside. How much of the load does each take? Equilibrium gives one equation and two unknowns. The second equation comes from the shape: the two materials are bonded, so they shorten together.

:::def Compatibility
The geometric condition that the deformations of connected parts must fit together, for example that two bonded bars of equal length have equal strain.
:::

:::steps
1. **Equilibrium:** the two forces add to the load, \(F = \sigma_1 A_1 + \sigma_2 A_2\).
2. **Compatibility:** equal strains, \(\dfrac{\sigma_1}{E_1} = \dfrac{\sigma_2}{E_2}\).
3. Solve. The quickest way is to find the common strain: \(\varepsilon = \dfrac{F}{E_1 A_1 + E_2 A_2}\), then \(\sigma_1 = E_1 \varepsilon\) and \(\sigma_2 = E_2 \varepsilon\).
:::

:::eg A short square concrete column, 300 mm by 300 mm, contains four steel bars of 20 mm diameter and carries 900 kN in compression. Find the stress in each material.
**Areas.** Steel: \(4 \times \dfrac{\pi \times 20^2}{4} = 1257\,\mathrm{mm^2}\). Concrete: \(300^2 - 1257 = 88\,743\,\mathrm{mm^2}\). [B1]

**Common strain:**
\[\varepsilon = \frac{900\,000}{210\,000 \times 1257 + 30\,000 \times 88\,743} = 3.08 \times 10^{-4}\] [M1] [A1]

**Stresses:** steel \(210\,000 \times 3.076 \times 10^{-4} = 64.6\,\mathrm{MPa}\) [A1] and concrete \(30\,000 \times 3.076 \times 10^{-4} = 9.23\,\mathrm{MPa}\) [A1]

**Check.** Forces: \(64.59 \times 1256.6 = 81.2\,\mathrm{kN}\) and \(9.227 \times 88\,743 = 818.8\,\mathrm{kN}\), total 900 kN. The steel is 1.4% of the area but takes 9% of the load, because it is seven times stiffer. The concrete stress is far below 40 MPa, so this short column is safe in compression.
:::

:::key The stiffer part takes more stress
Parts that are forced to strain equally share stress in proportion to \(E\). The share of **force** depends on \(EA\). The stiffer path always attracts the load.
:::

### Temperature in a compound bar

A **compound bar** is made of two materials fixed together along or at their ends. When its temperature changes, each material wants to change length by a different amount, and neither gets its way.

:::html
<figure class="fig small"><svg viewBox="0 0 330 300" role="img" aria-label="A steel rod inside a copper tube. First panel, free to expand separately when heated: the copper grows further than the steel. Second panel, joined by rigid end plates: both finish at the same length in between, with the copper in compression and the steel in tension."><text class="tl" x="165" y="15" text-anchor="middle">Heated, not yet joined</text><path class="ln thick" d="M40 28L40 104"/><path class="ln thin" d="M40 28l-8 7M40 36l-8 7M40 44l-8 7M40 52l-8 7M40 60l-8 7M40 68l-8 7M40 76l-8 7M40 84l-8 7M40 92l-8 7"/><rect class="f2 s-ink sw1" x="40" y="32" width="239.5" height="20"/><rect class="f1 s-ink sw1" x="40" y="56" width="226" height="20"/><rect class="f2 s-ink sw1" x="40" y="80" width="239.5" height="20"/><text class="ts" x="125" y="46" text-anchor="middle">copper</text><text class="ts" x="125" y="70" text-anchor="middle">steel</text><text class="ts" x="125" y="94" text-anchor="middle">copper</text><path class="ln-m thin dash" d="M230 24L230 108"/><text class="ts" x="200" y="116" text-anchor="middle">cold length</text><text class="tl" x="165" y="148" text-anchor="middle">Joined: one common length</text><path class="ln thick" d="M40 158L40 234"/><path class="ln thin" d="M40 158l-8 7M40 166l-8 7M40 174l-8 7M40 182l-8 7M40 190l-8 7M40 198l-8 7M40 206l-8 7M40 214l-8 7M40 222l-8 7"/><rect class="f2 s-ink sw1" x="40" y="162" width="232.6" height="20"/><rect class="f1 s-ink sw1" x="40" y="186" width="232.6" height="20"/><rect class="f2 s-ink sw1" x="40" y="210" width="232.6" height="20"/><text class="ts" x="125" y="176" text-anchor="middle">copper</text><text class="ts" x="125" y="200" text-anchor="middle">steel</text><text class="ts" x="125" y="224" text-anchor="middle">copper</text><rect class="f3 s-ink sw1" x="272.6" y="156" width="10" height="80"/><path class="ln-m thin dash" d="M230 232L230 244"/><path class="c1 sw2" d="M322 172L290 172" marker-end="url(#ahs)"/><path class="c2 sw2" d="M290 196L322 196" marker-end="url(#ahs)"/><path class="c1 sw2" d="M322 220L290 220" marker-end="url(#ahs)"/><text class="tl" x="165" y="262" text-anchor="middle">copper: compression</text><text class="tl" x="165" y="282" text-anchor="middle">steel: tension</text></svg><figcaption>Heated apart, the copper would grow more than the steel. Joined end to end by rigid plates, they must finish at one length: the copper ends up squashed and the steel stretched.</figcaption></figure>
:::

There is no outside load, so the two internal forces are equal and opposite. Compatibility now says that the **total** strain (thermal plus stress) is the same for both.

:::eg A steel rod of area \(300\,\mathrm{mm^2}\) lies inside a copper tube of area \(500\,\mathrm{mm^2}\). Rigid plates join their ends. The assembly is stress-free, then warmed by 50 K. Find the stress in each.
**Equilibrium.** Steel in tension, copper in compression: \(\sigma_s \times 300 = \sigma_c \times 500\), so \(\sigma_c = 0.6\,\sigma_s\). [B1]

**Compatibility.** Steel strain \(=\) copper strain:
\[\alpha_s \Delta T + \frac{\sigma_s}{E_s} = \alpha_c \Delta T - \frac{\sigma_c}{E_c}\] [M1]

so \(\dfrac{\sigma_s}{210\,000} + \dfrac{0.6\,\sigma_s}{120\,000} = (16.5 - 12) \times 10^{-6} \times 50\) [M1]

**Solve:** \(\sigma_s = 23.0\,\mathrm{MPa}\) (tension) and \(\sigma_c = 13.8\,\mathrm{MPa}\) (compression) [A1] [A1]

**Check.** Each carries \(23.05 \times 300 = 6.91\,\mathrm{kN}\). The common strain, about \(7.1 \times 10^{-4}\), lies between the free strains \(6.0 \times 10^{-4}\) (steel) and \(8.25 \times 10^{-4}\) (copper), as it must.
:::

Bond two thin strips with different \(\alpha\) side by side instead, and heating makes the pair bend. This bimetallic strip has switched many thermostats.

## Thin-walled pressure vessels

A boiler, a gas bottle, a drinks can and a water pipe all hold a fluid under pressure. The wall is in tension, like the skin of a balloon.

:::def Thin-walled cylinder
A cylinder whose wall thickness \(t\) is small compared with its radius \(r\), usually less than about \(r/10\). The stress may then be taken as uniform through the wall.
:::

:::def Hoop stress and longitudinal stress
The hoop stress \(\sigma_h\) acts around the circumference of the cylinder. The longitudinal stress \(\sigma_l\) acts along its axis.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 344" role="img" aria-label="Top: end view of half a thin cylinder. Pressure p pushes outwards on the inside; the hoop stress in the two cut walls pulls down. Bottom: side view of one end of the cylinder cut across. Pressure pushes on the end cap; the longitudinal stress in the cut wall pulls back."><path class="fm s-ink sw1" d="M69 124A96 96 0 0 1 261 124H250A85 85 0 0 0 80 124Z"/><path class="c2 sw2" d="M210.3 102.9L233.9 91.9" marker-end="url(#ahs)"/><path class="c2 sw2" d="M192.2 82.1L206.4 60.3" marker-end="url(#ahs)"/><path class="c2 sw2" d="M165 74L165 48" marker-end="url(#ahs)"/><path class="c2 sw2" d="M137.8 82.1L123.6 60.3" marker-end="url(#ahs)"/><path class="c2 sw2" d="M119.7 102.9L96.1 91.9" marker-end="url(#ahs)"/><text class="tl" x="165" y="108" text-anchor="middle">pressure p</text><path class="ln-m thin dash" d="M80 124L250 124"/><text class="tl" x="165" y="142" text-anchor="middle">width 2r</text><path class="c1 sw2" d="M74.5 126L74.5 160" marker-end="url(#ahs)"/><path class="c1 sw2" d="M255.5 126L255.5 160" marker-end="url(#ahs)"/><text class="tl" x="107" y="160" text-anchor="middle">σₕtL</text><text class="tl" x="223" y="160" text-anchor="middle">σₕtL</text><rect class="fm s-ink sw1" x="100" y="206" width="132" height="10"/><rect class="fm s-ink sw1" x="100" y="278" width="132" height="10"/><rect class="fm s-ink sw1" x="232" y="206" width="10" height="82"/><path class="c2 sw2" d="M196 227L228 227" marker-end="url(#ahs)"/><path class="c2 sw2" d="M196 247L228 247" marker-end="url(#ahs)"/><path class="c2 sw2" d="M196 267L228 267" marker-end="url(#ahs)"/><text class="tl" x="165" y="251" text-anchor="middle">p on πr²</text><path class="c1 sw2" d="M98 211L62 211" marker-end="url(#ahs)"/><path class="c1 sw2" d="M98 283L62 283" marker-end="url(#ahs)"/><text class="tl" x="46" y="215" text-anchor="middle">σₗ</text><text class="tl" x="46" y="287" text-anchor="middle">σₗ</text><text class="tl" x="165" y="312" text-anchor="middle">ring of wall, area 2πrt</text><text class="ts" x="165" y="332" text-anchor="middle">L is the length of the half cylinder</text></svg><figcaption>Cut a pressure vessel in half. Along the cylinder, the pressure on the cut area 2rL is held by two strips of wall. Across it, the pressure on the end is held by a ring of wall.</figcaption></figure>
:::

:::formula Thin-walled cylinder under internal pressure
\[\sigma_h = \frac{pr}{t} \qquad \sigma_l = \frac{pr}{2t}\]
\(p\) is the **gauge** pressure (inside minus outside), \(r\) the inside radius and \(t\) the wall thickness.
:::

:::proof Where the two formulas come from
Cut a length \(L\) of the cylinder in half along its axis, and keep one half together with the fluid in it.

The pressure acts on the flat cut surface of the fluid, a rectangle \(2r\) by \(L\), with force \(p \times 2rL\).

Two strips of cut wall, each \(t\) by \(L\), hold it: force \(2 \times \sigma_h\, tL\).

Equilibrium: \(2\sigma_h tL = 2prL\), so \(\sigma_h = \dfrac{pr}{t}\).

Now cut across the cylinder instead. The pressure on the end, over an area \(\pi r^2\), gives force \(p\pi r^2\).

The ring of cut wall has area close to \(2\pi r t\), because \(t\) is small, so its force is \(\sigma_l \times 2\pi r t\).

Equilibrium: \(2\pi r t\,\sigma_l = p\pi r^2\), so \(\sigma_l = \dfrac{pr}{2t}\).
:::

The hoop stress is **twice** the longitudinal stress. So a thin cylinder that bursts usually splits along its length, pulled apart by the hoop stress. You have seen this in a sausage that splits in the pan: the steam inside raises the pressure, and the skin tears lengthwise.

:::eg A fire extinguisher is a cylinder of radius 60 mm with a wall 2.0 mm thick, holding a gauge pressure of 1.5 MPa. Find the hoop and longitudinal stresses.
**Thin?** \(r/t = 30\), comfortably above 10. [B1]

**Hoop:** \(\sigma_h = \dfrac{pr}{t} = \dfrac{1.5 \times 60}{2.0} = 45\,\mathrm{MPa}\) [M1] [A1]

**Longitudinal:** \(\sigma_l = \dfrac{45}{2} = 22.5\,\mathrm{MPa}\) [A1]

**Check.** \(p\) in MPa with \(r\) and \(t\) in mm gives MPa. The stress is 30 times the pressure, because the wall is 30 times thinner than the radius.
:::

:::eg A workshop compressed-air receiver (the tank that stores the compressed air) is a steel cylinder of inside diameter 400 mm working at 1.0 MPa gauge. Using S275 steel and a safety factor of 4 on yield, what is the least wall thickness for the cylindrical part?
**Allowable stress:** \(\sigma_{allow} = \dfrac{275}{4} = 68.8\,\mathrm{MPa}\) [M1]

**Hoop stress governs**, being the larger: \(t \ge \dfrac{pr}{\sigma_{allow}} = \dfrac{1.0 \times 200}{68.75} = 2.91\,\mathrm{mm}\) [M1] [A1]

**Decision:** 3 mm is the smallest sheet that passes; a designer would go thicker to allow for corrosion by condensed water. [B1]

Real pressure vessels are designed and tested to codes of practice that also cover welds, openings and ends. This calculation is the first step of that process, not a way to build one.
:::

:::warn Gauge pressure, and the inside radius
Atmospheric pressure pushes on the outside too, so use the gauge pressure, the amount above atmospheric. A tyre gauge already reads this.
:::

## Stress on a slanting plane

So far each cut has been square to the bar. Cut at an angle and the same force acts on a bigger face, partly pulling it apart and partly sliding it.

:::html
<figure class="fig small"><svg viewBox="0 0 330 168" role="img" aria-label="A bar in tension cut on a slanting plane whose normal is at angle theta to the axis. The force F on the cut face is resolved into F cos theta along the normal and F sin theta along the face."><path class="fm s-ink sw1" d="M48 36L190 36L150 116L48 116Z"/><path class="c1 sw2" d="M46 76L12 76" marker-end="url(#ahs)"/><text class="tl" x="22" y="66" text-anchor="middle">F</text><path class="c1 sw2" d="M170 76L280 76" marker-end="url(#ahs)"/><text class="tl" x="294" y="80" text-anchor="middle">F</text><path class="c2 sw2" d="M170 76L258 120" marker-end="url(#ahs)"/><path class="c3 sw2" d="M170 76L192 32" marker-end="url(#ahs)"/><path class="ln-m thin dash" d="M258 120L280 76"/><path class="ln-m thin dash" d="M192 32L280 76"/><text class="tl" x="264" y="138" text-anchor="middle">F cos θ</text><text class="tl" x="218" y="26" text-anchor="middle">F sin θ</text><path class="ln thin" d="M204 76A34 34 0 0 1 200.4 91.2"/><text class="tl" x="220" y="89" text-anchor="middle">θ</text><text class="tl" x="95" y="80" text-anchor="middle">bar</text><text class="tl" x="96" y="140" text-anchor="middle">slanting face</text><text class="tl" x="96" y="156" text-anchor="middle">area A / cos θ</text></svg><figcaption>The pull F on a slanting cut splits into a part at right angles to the face, F cos θ, and a part along the face, F sin θ. The face is larger than the straight cross-section: A / cos θ.</figcaption></figure>
:::

Let the normal to the face make an angle \(\theta\) with the axis. The face has area \(A/\cos\theta\), so with \(\sigma = F/A\):

:::formula Stresses on a plane at angle θ, in a bar with axial stress σ
\[\sigma_\theta = \sigma\cos^2\theta \qquad \tau_\theta = \sigma\sin\theta\cos\theta = \tfrac12\sigma\sin 2\theta\]
\(\theta\) is the angle between the bar's axis and the normal to the plane. The greatest shear stress is \(\sigma/2\), on planes at 45°.
:::

:::proof Resolving on the slanting face
The normal part of the force is \(F\cos\theta\) and it acts on area \(A/\cos\theta\):
\[\sigma_\theta = \frac{F\cos\theta}{A/\cos\theta} = \frac{F}{A}\cos^2\theta\]
The part along the face is \(F\sin\theta\) on the same area:
\[\tau_\theta = \frac{F\sin\theta}{A/\cos\theta} = \frac{F}{A}\sin\theta\cos\theta\]
Since \(\sin 2\theta = 2\sin\theta\cos\theta\), this is largest when \(2\theta = 90^\circ\).
:::

:::eg Two timber strips are glued end to end in a scarf joint, a slanting cut. The bar is 40 mm by 20 mm and carries 4.0 kN. The normal to the glue line is at 70° to the axis. Find the stresses on the glue, and compare with a square butt joint.
**Axial stress:** \(\sigma = \dfrac{4000}{40 \times 20} = 5.0\,\mathrm{MPa}\) [B1]

**Normal stress on the glue:** \(\sigma\cos^2 70^\circ = 0.585\,\mathrm{MPa}\) [M1] [A1]

**Shear stress on the glue:** \(\sigma \sin 70^\circ \cos 70^\circ = 1.61\,\mathrm{MPa}\) [A1]

**Compare and decide.** A square butt joint (\(\theta = 0\)) puts the whole 5.0 MPa on the glue in tension. The scarf cuts the direct pull on the glue to about a ninth and lets it work mainly in shear, over a glue line nearly three times as long as a square one. Glued joints are designed to be loaded in shear rather than pulled apart, so woodworkers splice with long slopes.
:::

So a bar in plain tension has shear stress inside it. A ductile metal is weaker in shear than in tension, which is why a mild steel test piece breaks with slopes at about 45° round its edge (the "cup and cone"). A brittle material such as cast iron is weak in tension and snaps straight across. A first-year course extends this to stresses in two directions at once with a construction called **Mohr's circle**; you do not need it here.

## Holes, corners and stress concentration

\(F/A\) assumes the stress is spread evenly. Near a hole, a notch or a sharp step it is not. The force has to get round the obstacle and crowds beside it.

:::html
<figure class="fig small"><svg viewBox="0 0 330 190" role="img" aria-label="A plate pulled from left to right with a round hole in the middle. Evenly spaced lines of force bend round the hole and crowd together just above and below it, where the stress is greatest, about three times the stress far away."><rect class="fm s-ink sw1" x="45" y="20" width="240" height="150"/><circle class="fp s-ink sw1" cx="165" cy="95" r="24"/><path class="c1" d="M45 88.8L81 88.5L105 87.9L119 86.8L129 84.8L137 80.7L143 76.1L150 71.6L157 68.9L165 67.8L173 68.9L180 71.6L187 76.1L193 80.7L201 84.8L211 86.8L225 87.9L249 88.5L285 88.8"/><path class="c1" d="M45 101.2L81 101.5L105 102.1L119 103.2L129 105.2L137 109.3L143 113.9L150 118.4L157 121.1L165 122.2L173 121.1L180 118.4L187 113.9L193 109.3L201 105.2L211 103.2L225 102.1L249 101.5L285 101.2"/><path class="c1" d="M45 74.2L81 73.3L105 71.8L119 69.7L129 67.3L137 64.7L143 62.8L150 60.9L157 59.5L165 59L173 59.5L180 60.9L187 62.8L193 64.7L201 67.3L211 69.7L225 71.8L249 73.3L285 74.2"/><path class="c1" d="M45 115.8L81 116.7L105 118.2L119 120.3L129 122.7L137 125.3L143 127.2L150 129.1L157 130.5L165 131L173 130.5L180 129.1L187 127.2L193 125.3L201 122.7L211 120.3L225 118.2L249 116.7L285 115.8"/><path class="c1" d="M45 55.6L81 54.3L105 52.5L119 50.7L129 49.2L137 48L143 47.1L150 46.2L157 45.6L165 45.4L173 45.6L180 46.2L187 47.1L193 48L201 49.2L211 50.7L225 52.5L249 54.3L285 55.6"/><path class="c1" d="M45 134.4L81 135.7L105 137.5L119 139.3L129 140.8L137 142L143 142.9L150 143.8L157 144.4L165 144.6L173 144.4L180 143.8L187 142.9L193 142L201 140.8L211 139.3L225 137.5L249 135.7L285 134.4"/><path class="c1" d="M45 33L81 31.7L105 30.2L119 29.1L129 28.3L137 27.7L143 27.3L150 26.9L157 26.7L165 26.6L173 26.7L180 26.9L187 27.3L193 27.7L201 28.3L211 29.1L225 30.2L249 31.7L285 33"/><path class="c1" d="M45 157L81 158.3L105 159.8L119 160.9L129 161.7L137 162.3L143 162.7L150 163.1L157 163.3L165 163.4L173 163.3L180 163.1L187 162.7L193 162.3L201 161.7L211 160.9L225 159.8L249 158.3L285 157"/><path class="c1 sw2" d="M43 48L12 48" marker-end="url(#ahs)"/><path class="c1 sw2" d="M287 48L318 48" marker-end="url(#ahs)"/><path class="c1 sw2" d="M43 95L12 95" marker-end="url(#ahs)"/><path class="c1 sw2" d="M287 95L318 95" marker-end="url(#ahs)"/><path class="c1 sw2" d="M43 142L12 142" marker-end="url(#ahs)"/><path class="c1 sw2" d="M287 142L318 142" marker-end="url(#ahs)"/><text class="tl" x="27" y="36" text-anchor="middle">σ</text><text class="tl" x="303" y="36" text-anchor="middle">σ</text><text class="ts" x="165" y="186" text-anchor="middle">crowded lines: high stress</text></svg><figcaption>A picture of how the force flows through a plate with a hole (a schematic). The lines cannot pass through the hole, so they crowd beside it, and the stress there is higher.</figcaption></figure>
:::

:::def Stress concentration factor, \(K_t\)
The greatest local stress near a hole, notch or corner divided by the nominal stress: \(K_t = \sigma_{max}/\sigma_{nom}\).
:::

The **nominal stress** \(\sigma_{nom}\) is the simple \(F/A\) you would calculate ignoring the crowding. Design charts give \(K_t\) for common shapes and say which area to use, often the net area at the hole.

:::formula Stress concentration
\[\sigma_{max} = K_t\,\sigma_{nom}\]
For a small round hole in a wide plate in tension, \(K_t \approx 3\). It does not depend on the size of the hole, as long as the hole is small compared with the plate.
:::

Three lessons follow:

- Sharp is bad. A deeper, sharper notch gives a larger \(K_t\). Designers round inside corners with a **fillet** radius.
- Change section gradually, and put holes where the nominal stress is low.
- A ductile metal loaded once can yield locally and spread the stress. A brittle material cannot, and a part loaded again and again can grow a **fatigue** crack from the peak, as you will see in [Why things break](#eng.failure).

:::eg A flat aluminium 6082-T6 bar, 50 mm wide and 6 mm thick, has a 10 mm hole on its centre line and carries 25 kN. A design chart gives \(K_t = 2.5\), based on the net section. The load is switched on and off thousands of times. Is 6 mm thick enough if the peak stress should stay below 200 MPa?
**Net area:** \((50 - 10) \times 6 = 240\,\mathrm{mm^2}\) [M1]

**Nominal stress:** \(\sigma_{nom} = \dfrac{25\,000}{240} = 104\,\mathrm{MPa}\) [A1]

**Peak stress:** \(\sigma_{max} = 2.5 \times 104.2 = 260\,\mathrm{MPa}\) [M1] [A1]

**Decision.** No. The edge of the hole is at the yield stress, though \(F/A\) looked comfortable. An 8 mm bar has a net area of 320 mm² and a peak of \(2.5 \times 25\,000/320 = 195\,\mathrm{MPa}\), so use 8 mm. [B1]

**Check.** Stress is inversely proportional to thickness: \(260.4 \times 6/8 = 195\).
:::

:::story The Comet and its cut-outs
The pressure cabin of the Comet jet airliner had openings cut in its skin for windows, hatches and aerials. A cut-out is a hole, and a hole raises stress: at its edge, and at the small holes for fasteners around it, the stress was far higher than in the skin as a whole. In 1954 two Comets broke up in flight after cracks grew from such places. Aircraft designers have treated every opening with great care ever since. The evidence and the fatigue behind it are in [Why things break](#eng.failure).
:::

## The engineer's loop for a stress problem

:::key From sketch to decision
1. **Sketch** the part and cut it where you suspect trouble.
2. **Model**: which force crosses the cut, and is it normal or shear?
3. **Calculate** the stress on the right area, with \(K_t\) if there is a sharp feature.
4. **Check** units, size of answer and whether the material stays elastic.
5. **Decide**: safe or not, and what to change.
:::

:::eg Spot the error: a 16 mm pin in double shear carries 30 kN. Find the average shear stress.
A student wrote this answer.

Line 1: \(A = \dfrac{\pi \times 16^2}{4} = 201\,\mathrm{mm^2}\)

Line 2: \(\tau = \dfrac{30\,000}{201}\)

Line 3: \(\tau = 149\,\mathrm{MPa}\)

Line 1 is correct [M1]. **Line 2 is wrong: a pin in double shear has two shear planes, so the area resisting is \(2 \times 201 = 402\,\mathrm{mm^2}\).** The method is wrong, so it earns [M0], and line 3 earns [A0].

Correct working: \(\tau = \dfrac{30\,000}{2 \times 201.1}\) [M1]
\(= 74.6\,\mathrm{MPa}\) [A1]

A quick guard: before dividing, draw the joint and count the faces that would have to be cut for it to come apart.
:::

:::try Practice
Q: An aluminium alloy 6082-T6 bar of diameter 25 mm and length 0.80 m is in tension under 40 kN. Find its stress and extension.
A: \(A = 490.9\,\mathrm{mm^2}\), \(\sigma = 40\,000/490.9 = 81.5\,\mathrm{MPa}\). \(\delta = \sigma L/E = 81.49 \times 800/70\,000 = 0.931\,\mathrm{mm}\).
Q: A square timber post, 100 mm by 100 mm and 2.4 m tall, carries 60 kN along the grain (\(E = 12\,\mathrm{GPa}\)). Find the stress and the shortening.
A: \(\sigma = 60\,000/10\,000 = 6.0\,\mathrm{MPa}\) (compression). \(\varepsilon = 6.0/12\,000 = 5.0 \times 10^{-4}\), so it shortens by \(5.0 \times 10^{-4} \times 2400 = 1.2\,\mathrm{mm}\).
Q: A chain breaks at 84 kN and is used to lift loads of up to 12 kN. Find its safety factor.
A: \(n = 84/12 = 7\).
Q: A 10 mm bolt in single shear carries 7.0 kN. Find the average shear stress.
A: \(\tau = 7000/78.54 = 89.1\,\mathrm{MPa}\).
Q: A 20 mm hole is punched through aluminium sheet 3.0 mm thick whose shear strength (the shear stress at which it fails) is 180 MPa. Find the force the punch must exert.
A: The sheared face is the curved surface of a disc: \(A = \pi d t = \pi \times 20 \times 3.0 = 188.5\,\mathrm{mm^2}\). \(F = 180 \times 188.5 = 33.9\,\mathrm{kN}\).
Q: A pin in double shear must carry 40 kN with an average shear stress of at most 90 MPa. Choose from 12, 16, 18 and 20 mm.
A: Area per plane \(\ge 40\,000/(2 \times 90) = 222\,\mathrm{mm^2}\), so \(d \ge 16.8\,\mathrm{mm}\). Choose 18 mm.
Q: A 4.0 m copper pipe warms by 40 K. Find its free expansion, and the stress if its ends were held rigidly.
A: \(\delta = 16.5 \times 10^{-6} \times 4000 \times 40 = 2.64\,\mathrm{mm}\). Held: \(\sigma = 120\,000 \times 16.5 \times 10^{-6} \times 40 = 79.2\,\mathrm{MPa}\) in compression, which is above the 70 MPa yield stress of soft copper, so pipe runs must be free to move.
Q: A steel bar 30 mm in diameter is stretched to a stress of 150 MPa. By how much does its diameter change?
A: Lateral strain \(= -0.3 \times 150/210\,000 = -2.14 \times 10^{-4}\). Change \(= -2.14 \times 10^{-4} \times 30 = -0.0064\,\mathrm{mm}\).
Q: A gas cylinder of radius 100 mm and wall 4.0 mm holds 2.0 MPa gauge. Find \(\sigma_h\) and \(\sigma_l\).
A: \(\sigma_h = 2.0 \times 100/4.0 = 50\,\mathrm{MPa}\); \(\sigma_l = 25\,\mathrm{MPa}\).
Q: A wide plate carries a uniform stress of 60 MPa and has a small round hole. Estimate the greatest stress.
A: \(\sigma_{max} = 3 \times 60 = 180\,\mathrm{MPa}\), at the edge of the hole, at the two ends of the diameter that lies across the load.
Q: A bar has an axial stress of 80 MPa. Find the normal and shear stresses on a plane whose normal is at 30° to the axis, and state the greatest shear stress.
A: \(\sigma_\theta = 80\cos^2 30^\circ = 60\,\mathrm{MPa}\), \(\tau_\theta = 80 \sin 30^\circ \cos 30^\circ = 34.6\,\mathrm{MPa}\). The greatest shear stress is 40 MPa, at 45°.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by the safety factor of a part, and give two reasons for using a value well above 1.
A: The failure load (or stress) divided by the working load (or stress). [B1]
Any two, one mark each: loads may be larger than expected; the material may be weaker than its typical value; holes and corners raise the stress; corrosion or wear removes material; failure could injure people. [B1] [B1]
Q: [4 marks] ★ A sign of mass 25 kg hangs from a single steel wire 1.8 m long and 1.6 mm in diameter. Calculate the stress in the wire and its extension.
A: \(F = 25 \times 9.81 = 245\,\mathrm{N}\) and \(A = 2.011\,\mathrm{mm^2}\) [M1]
\(\sigma = 245.25/2.011 = 122\,\mathrm{MPa}\) [A1]
\(\delta = \sigma L/E = 122.0 \times 1800/210\,000\) [M1]
\(= 1.05\,\mathrm{mm}\) [A1]
Q: [6 marks] ★★ A hitch pin on a trailer is in double shear and carries 24 kN. The pin steel yields in shear at 170 MPa and a safety factor of 3 is required. The middle plate is 14 mm thick and its bearing stress must not exceed 130 MPa. Choose a pin from 10, 12, 14, 16, 18 and 20 mm.
H: Find the smallest diameter that satisfies each condition separately.
H: Shear uses two cross-sections; bearing uses diameter times thickness.
A: \(\tau_{allow} = 170/3 = 56.7\,\mathrm{MPa}\) [M1]
Area per plane \(\ge 24\,000/(2 \times 56.67) = 212\,\mathrm{mm^2}\) [M1]
\(d \ge 16.4\,\mathrm{mm}\) for shear [A1]
Bearing: \(d \ge 24\,000/(130 \times 14)\) [M1] \(= 13.2\,\mathrm{mm}\) [A1]
Both must be met, so choose the 18 mm pin. [B1]
Q: [6 marks] ★★ A steel footbridge deck 24 m long is fixed at one end at 10 °C, leaving a gap of 5.0 mm at the other. On a summer day it reaches 40 °C. (a) Find its free expansion. (b) Find the stress in the deck. (c) The deck's cross-section is \(9000\,\mathrm{mm^2}\). Find the force it exerts on its supports.
H: The gap takes up part of the expansion. Only the rest is prevented.
A: (a) \(\delta = 12 \times 10^{-6} \times 24\,000 \times 30\) [M1] \(= 8.64\,\mathrm{mm}\) [A1]

(b) Prevented expansion \(= 8.64 - 5.0 = 3.64\,\mathrm{mm}\) [M1]
\(\sigma = 210\,000 \times 3.64/24\,000\) [M1] \(= 31.9\,\mathrm{MPa}\), compressive [A1]

(c) \(F = 31.85 \times 9000 = 287\,\mathrm{kN}\) [A1]
Q: [7 marks] ★★ A solid steel core 30 mm in diameter fits inside an aluminium alloy tube of outside diameter 50 mm and inside diameter 30 mm. They are the same length and are squashed together between rigid plates by 150 kN. (a) State the two conditions that fix the stresses. (b) Find the stress in each.
H: Equilibrium and compatibility: what do the two forces add up to, and what is equal for the two parts?
H: Find the common strain first.
A: (a) The forces in the core and tube add up to 150 kN (equilibrium) [B1] and the two have equal strains (compatibility) [B1].

(b) \(A_s = 706.9\,\mathrm{mm^2}\), \(A_a = 1257\,\mathrm{mm^2}\) [B1]
\(\varepsilon = \dfrac{150\,000}{210\,000 \times 706.9 + 70\,000 \times 1257}\) [M1]
\(= 6.35 \times 10^{-4}\) [A1]
\(\sigma_s = 133\,\mathrm{MPa}\) [A1] and \(\sigma_a = 44.4\,\mathrm{MPa}\) [A1]
Q: [9 marks] ★★★ A steel air receiver (a tank that stores compressed air) has an inside diameter of 500 mm and works at 0.80 MPa gauge. The steel yields at 275 MPa and a safety factor of 5 is required. (a) State which of the two wall stresses is larger and by what factor. (b) Calculate the least whole number of millimetres for the wall. (c) State both stresses at that thickness. (d) A small opening in the wall has \(K_t = 2.5\) on the hoop stress. Find the peak stress and the safety factor on yield at the opening.
H: Size the wall with the hoop stress and the allowable stress.
H: For (d), multiply the hoop stress by \(K_t\), then compare with 275 MPa.
A: (a) The hoop stress is larger [B1], twice the longitudinal stress [B1].

(b) \(\sigma_{allow} = 275/5 = 55\,\mathrm{MPa}\), so \(t \ge \dfrac{0.80 \times 250}{55}\) [M1] \(= 3.64\,\mathrm{mm}\) [A1], so 4 mm [B1]

(c) \(\sigma_h = 50\,\mathrm{MPa}\) [A1] and \(\sigma_l = 25\,\mathrm{MPa}\) [A1]

(d) \(\sigma_{max} = 2.5 \times 50\) [M1] \(= 125\,\mathrm{MPa}\), a safety factor of \(275/125 = 2.2\) on yield [A1]
Q: [9 marks] ★★★ Two plates 80 mm wide and 8 mm thick overlap and are joined by two 10 mm bolts placed **side by side** across the width, in 11 mm holes. The limits are 120 MPa for bolt shear, 250 MPa for bearing and 150 MPa for plate tension. (a) Find the greatest load the joint may carry, and what limits it. (b) The bolts are replaced by two 16 mm bolts in 17 mm holes. Find the new greatest load.
H: Both holes are in the same cross-section, so both widths come out of the net area.
H: For each way of failing, write force = limit × area.
A: (a) Shear: \(2 \times 120 \times 78.54\) [M1] \(= 18.8\,\mathrm{kN}\) [A1]
Bearing: \(2 \times 250 \times 10 \times 8\) [M1] \(= 40\,\mathrm{kN}\) [A1]
Tension: \(150 \times (80 - 22) \times 8\) [M1] \(= 69.6\,\mathrm{kN}\) [A1]
The joint may carry 18.8 kN, limited by bolt shear. [B1]

(b) Shear \(48.3\,\mathrm{kN}\), bearing \(64\,\mathrm{kN}\), tension \(150 \times (80 - 34) \times 8 = 55.2\,\mathrm{kN}\) [M1]
The new limit is 48.3 kN, still bolt shear. [A1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A stepped steel bar fits exactly between two rigid walls. One part is 300 mm long with area \(400\,\mathrm{mm^2}\); the other is 200 mm long with area \(200\,\mathrm{mm^2}\). The bar is warmed by 40 K. Find the stress in each part, and compare with a uniform bar held the same way.
H: The two parts carry the same force \(P\). Why?
H: Walls that do not move mean that the free expansion of the whole bar is cancelled by the total shortening due to \(P\).
A: Equilibrium: the same compressive force \(P\) passes through both parts. [B1]
Free expansion: \(12 \times 10^{-6} \times 40 \times 500 = 0.24\,\mathrm{mm}\) [M1]
Shortening due to \(P\): \(\dfrac{P}{210\,000}\left(\dfrac{300}{400} + \dfrac{200}{200}\right)\) [M1]
Setting them equal gives \(P = 28\,800\,\mathrm{N}\) [A1]
Stresses: \(72\,\mathrm{MPa}\) in the thick part and \(144\,\mathrm{MPa}\) in the thin part [A1] [A1]
A uniform bar would have \(E\alpha\Delta T = 100.8\,\mathrm{MPa}\). The narrow part suffers more than that, because the thick part hardly gives. [B1]
Q: [8 marks] ★★★ A steel rod of area \(500\,\mathrm{mm^2}\) and length 400 m hangs down a mine shaft with a 20 kN pump on its lower end. (a) Find the stress at the bottom and at the top, including the rod's own weight. (b) Find the total extension. (c) How long could such a rod be before the top reached 355 MPa?
H: The stress at any height comes from everything hanging below that point.
H: The extension due to self weight uses the average stress from the weight, which is half its value at the top.
A: (a) Bottom: \(20\,000/500 = 40\,\mathrm{MPa}\) [B1]
Self weight adds \(\rho g L = 7850 \times 9.81 \times 400 = 30.8\,\mathrm{MPa}\) at the top [M1], so the top has \(70.8\,\mathrm{MPa}\) [A1]

(b) Due to the pump: \(40 \times 400\,000/210\,000 = 76.2\,\mathrm{mm}\) [M1]
Due to self weight, average stress \(15.4\,\mathrm{MPa}\): \(29.3\,\mathrm{mm}\) [M1]
Total \(106\,\mathrm{mm}\) [A1]

(c) \(\rho g L = (355 - 40) \times 10^6\) [M1], so \(L = 4090\,\mathrm{m}\) [A1]. The area cancels from the self-weight term, so a thicker rod does not help with its own weight.
:::

:::quiz
? Two round bars carry the same tension. Bar Q has twice the diameter of bar P. The stress in Q is
- half the stress in P
+ a quarter of the stress in P
- the same as the stress in P
- twice the stress in P
> Area goes as the square of the diameter, so Q has four times the area and a quarter of the stress.

? A rod is twice as long as another of the same material and area, with the same load. Compared with the shorter one, it has
- twice the stress and twice the extension
- the same stress and the same extension
- half the stress and twice the extension
+ the same stress and twice the extension
> Stress is F/A and does not involve length. Extension is FL/(AE), so it doubles.

? A pin in double shear carries a load F. The force on each shear plane is
+ F/2
- F
- 2F
- F/4
> Two cross-sections share the load equally. Using F on one area doubles the stress you calculate.

? A steel bar held between rigid walls is warmed. Which change would raise the thermal stress in it?
- making the bar longer
- making the bar thicker
+ warming it through a larger temperature rise
- using a larger cross-section at the same rise
> σ = EαΔT contains the material and the temperature change only. A thicker bar pushes harder on the walls, but its stress is the same.

? Which stress is larger in the wall of a thin cylinder under internal pressure, and where would it tend to split?
- longitudinal; around the circumference
- hoop; around the circumference
+ hoop; along the length
- they are equal; at the ends
> The hoop stress pr/t is twice pr/2t. It pulls the wall apart around the circle, so the crack runs along the length.

? A concrete column with steel bars is compressed. The steel and concrete have the same
- stress
- force
- Young modulus
+ strain
> They are bonded and shorten together. The steel, being stiffer, has the higher stress for that shared strain.

? A small round hole is drilled in a wide plate in tension. The greatest stress is about
- equal to the nominal stress
+ three times the nominal stress
- half as much again as the nominal stress
- ten times the nominal stress
> For a small circular hole, K_t is about 3, whatever the size of the hole.

? A bar is in simple tension with stress σ. The greatest shear stress on any plane inside it is
+ σ/2, on planes at 45° to the axis
- zero, because the load is purely tensile
- σ, on planes at 45° to the axis
- σ/2, on planes at right angles to the axis
> τ = (σ/2) sin 2θ, which peaks at θ = 45°. On a square cross-section (θ = 0) there is no shear.
:::

:::checklist What you can now do
- [ ] I can calculate normal stress, strain and extension in newtons and millimetres.
- [ ] I can calculate shear stress in pins and bolts in single and double shear, and bearing stress.
- [ ] I can use a safety factor and an allowable stress to choose a size.
- [ ] I can check a bolted joint in shear, bearing and tension and say which governs.
- [ ] I can use Poisson's ratio and \(E = 2G(1 + \nu)\).
- [ ] I can find thermal strain and the stress when expansion is prevented.
- [ ] I can solve two materials sharing a load using equilibrium and equal strain.
- [ ] I can calculate hoop and longitudinal stress in thin-walled cylinders.
- [ ] I can find the stresses on a slanting plane and the greatest shear stress.
- [ ] I can explain stress concentration and use \(\sigma_{max} = K_t\sigma_{nom}\).
:::

## Limits of the model

- \(F/A\) holds well away from the points where loads are applied; close to them the stress is uneven.
- Pin and bearing stresses are averages. Real contact is uneven, and clamped bolts also carry load by friction.
- The cylinder formulas fail for thick walls, and near the ends and openings.
- Everything here is elastic and in one or two directions. First-year solid mechanics combines stresses in all directions with a yield criterion.

:::recap
- \(\sigma = F/A\), \(\varepsilon = \delta/L\), \(\delta = FL/(AE)\); \(1\,\mathrm{N\,mm^{-2}} = 1\,\mathrm{MPa}\).
- Safety factor = failure value ÷ working value. Size with \(A \ge F/\sigma_{allow}\) and round up.
- Shear: \(\tau = F/(NA)\), with \(N\) shear planes. Bearing: \(F/(d\,t)\). Check every way of failing.
- \(\nu\) = − lateral strain ÷ axial strain; \(E = 2G(1 + \nu)\).
- Prevented expansion: \(\sigma = E\alpha\Delta T\), whatever the length or area.
- Two materials: forces add to the load, strains are equal.
- Thin cylinder: \(\sigma_h = pr/t\), \(\sigma_l = pr/(2t)\), with gauge pressure.
- Greatest shear in a tensile bar is \(\sigma/2\) at 45°. A small hole triples the stress.
:::

:::links
- watch: [Strength of materials](https://efficientengineer.com/strength-of-materials/) · The Efficient Engineer · short animations on stress, strain and stress concentration
- practise: [Strength of materials questions](https://www.indiabix.com/civil-engineering/strength-of-materials/) · IndiaBIX · multiple-choice questions on stress and strain [unofficial]
- read: [Strength of materials](https://mechanicalc.com/reference/strength-of-materials) · MechaniCalc · a second explanation with more cases
- read: [Bolted joint analysis](https://mechanicalc.com/reference/bolted-joint-analysis) · MechaniCalc · how professionals check joints
- explore: [Hooke's law](https://phet.colorado.edu/en/simulations/hookes-law) · PhET · force, extension and stiffness for springs
- read: [Mechanics of Materials](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/) · MIT OpenCourseWare · the first-year university treatment

Links checked 23 December 2026.
:::

Next: [Beams: shear force and bending moment](#eng.beams)

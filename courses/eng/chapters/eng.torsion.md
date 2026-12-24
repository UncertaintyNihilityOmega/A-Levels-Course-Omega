@chapter eng.torsion
@title Torsion and buckling
@level a2
@paper First-year degree: solid mechanics · H404 section 6.3 (torsion, modes of failure)
@time 8–10 hours
@summary Drive shafts twist and slender struts buckle. You will size shafts and springs from the torque they carry, and find the load at which a long column suddenly bows sideways and collapses.

:::why
Two failures catch out designers who only think about stress. A shaft can twist too far while every part of it is still well within strength. A long thin strut can collapse at a tiny fraction of the load that would crush it. Both are controlled by shape: this chapter shows how.
:::

## Before you start

You need [Stress, strain and safety factors](#eng.stress), [Bending stress and deflection](#eng.bending), and [Motion in a circle](#phys.circular) for angular speed. The buckling proof uses the equation of [Oscillations](#phys.oscillations).

:::try Warm-up
Q: (#phys.circular) A wheel turns at 120 revolutions per minute. Find its angular speed in \(\mathrm{rad\,s^{-1}}\).
A: \(\omega = 2\pi \times 120/60 = 4\pi = 12.6\,\mathrm{rad\,s^{-1}}\).
Q: (#eng.stress) A steel block is sheared by a stress of 40 MPa (\(G = 81\,\mathrm{GPa}\)). Find the shear strain.
A: \(\gamma = \tau/G = 40/81\,000 = 4.9 \times 10^{-4}\,\mathrm{rad}\).
Q: (#eng.bending) State the second moment of area of a circle about a diameter.
A: \(I = \pi d^4/64\).
:::

## Twisting a shaft

Twist a long sponge, or a rubber tube with a straight line drawn on it. The line turns into a slow spiral. Each cross-section turns a little more than the one before, while staying round and flat. The turning effect you apply is the **torque**.

:::def Torque, \(T\)
A moment that twists a member about its own axis. Unit: N m.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 176" role="img" aria-label="A round shaft held at its left end and twisted at its right end by a torque T. A straight line along the surface, shown dashed, moves to a sloping curve. At the free end a radius turns through the angle theta. The slope of the line near the wall is the shear strain gamma. The shaft has length L."><path class="ln thick" d="M50 24L50 136"/><path class="ln thin" d="M50 24l-8 7M50 32l-8 7M50 40l-8 7M50 48l-8 7M50 56l-8 7M50 64l-8 7M50 72l-8 7M50 80l-8 7M50 88l-8 7M50 96l-8 7M50 104l-8 7M50 112l-8 7M50 120l-8 7M50 128l-8 7"/><path class="fm s-ink sw1" d="M50 36H240A13 44 0 0 1 240 124H50Z"/><ellipse class="f2 s-ink sw1" cx="240" cy="80" rx="13" ry="44"/><path class="ln-m dash" d="M50 54.8L240 54.8"/><path class="c1 sw2" d="M50 54.8L57.9 56.6L65.8 58.6L73.8 60.5L81.7 62.6L89.6 64.7L97.5 66.8L105.4 68.9L113.3 71.1L121.2 73.3L129.2 75.5L137.1 77.8L145 80L152.9 82.2L160.8 84.5L168.8 86.7L176.7 88.9L184.6 91.1L192.5 93.2L200.4 95.3L208.3 97.4L216.2 99.5L224.2 101.4L232.1 103.4L240 105.2"/><path class="ln-m dash" d="M240 80L250.6 54.8"/><path class="c1 sw2" d="M240 80L250.6 105.2"/><text class="tl" x="266" y="88" text-anchor="middle">θ</text><path class="c2 sw2" d="M280 46A18 40 0 0 1 280 114" marker-end="url(#ahs)"/><text class="tl" x="312" y="84" text-anchor="middle">T</text><text class="tl" x="90" y="86" text-anchor="middle">γ</text><path class="ln-m thin" d="M50 150L240 150"/><path class="ln-m thin" d="M50 145L50 155"/><path class="ln-m thin" d="M240 145L240 155"/><text class="tl" x="145" y="168" text-anchor="middle">L</text></svg><figcaption>A line drawn along a round shaft becomes part of a helix when the shaft is twisted. The far end turns through the angle of twist θ; the line tilts by the shear strain γ.</figcaption></figure>
:::

:::def Angle of twist, \(\theta\)
The angle through which one end of a shaft turns relative to the other. It is measured in radians in the formulas.
:::

The tilt of the line is a **shear strain**: a right angle drawn on the surface is no longer a right angle. So the shaft is in shear, not tension.

### The torsion formula

:::proof From a twisted line to T/J = τ/r = Gθ/L
**Geometry.** Take a thin cylindrical layer of radius \(r\). Its end turns through \(\theta\), moving a distance \(r\theta\). The line along the length \(L\) tilts by the small angle
\[\gamma = \frac{r\theta}{L}\]
**Material.** Below the elastic limit, \(\tau = G\gamma\), so
\[\tau = \frac{Gr\theta}{L}\]
The stress grows in proportion to the radius.

**Equilibrium.** A small area \(\mathrm dA\) at radius \(r\) carries a force \(\tau\,\mathrm dA\) at a lever arm \(r\). Adding them all gives the torque:
\[T = \int \tau r\,\mathrm dA = \frac{G\theta}{L}\int r^2\,\mathrm dA = \frac{G\theta}{L}J\]
**Combine.** Since \(G\theta/L = \tau/r\), we have \(T/J = \tau/r = G\theta/L\).
:::

The integral \(J = \int r^2\,\mathrm dA\) appeared already in the previous chapter's circle proof.

:::def Polar second moment of area, \(J\)
The sum of each small area times the square of its distance from the axis of twist, \(J = \int r^2\,\mathrm dA\). Unit: \(\mathrm{mm^4}\).
:::

:::formula Torsion of a circular shaft
\[\frac{\tau}{r} = \frac{T}{J} = \frac{G\theta}{L}\]
\(T\) torque, \(J\) polar second moment of area, \(\tau\) shear stress at radius \(r\), \(G\) shear modulus, \(\theta\) angle of twist in radians, \(L\) length. The greatest stress is at the outer surface, \(r = d/2\).
:::

:::formula Polar second moments of area
\[J_{solid} = \frac{\pi d^4}{32} \qquad J_{hollow} = \frac{\pi(D^4 - d^4)}{32}\]
\(d\) is the diameter of a solid shaft, or the inner diameter of a hollow one; \(D\) is the outer diameter. Note that \(J = 2I\) for a circle.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 182" role="img" aria-label="Two cross-sections. Solid circle: arrows along a radius grow from zero at the centre to the greatest value at the outer surface. Hollow circle: the arrows start at the inner surface with a value above zero and reach the greatest value at the outer surface."><circle class="fm s-ink sw1" cx="75" cy="80" r="60"/><path class="ln thin" d="M75 80L135 80"/><path class="c1 sw2" d="M105 80L105 103" marker-end="url(#ahs)"/><path class="c1 sw2" d="M120 80L120 114.5" marker-end="url(#ahs)"/><path class="c1 sw2" d="M135 80L135 126" marker-end="url(#ahs)"/><path class="c1 thin dash" d="M75 80L135 126"/><text class="tl tb" x="75" y="170" text-anchor="middle">solid</text><circle class="fm s-ink sw1" cx="230" cy="80" r="60"/><circle class="fp s-ink sw1" cx="230" cy="80" r="36"/><path class="ln thin" d="M230 80L290 80"/><path class="c1 sw2" d="M266 80L266 107.6" marker-end="url(#ahs)"/><path class="c1 sw2" d="M278 80L278 116.8" marker-end="url(#ahs)"/><path class="c1 sw2" d="M290 80L290 126" marker-end="url(#ahs)"/><path class="c1 thin dash" d="M266 107.6L290 126"/><text class="tl tb" x="230" y="170" text-anchor="middle">hollow</text><text class="ts" x="75" y="62" text-anchor="middle">centre τ = 0</text><text class="tl" x="146" y="140" text-anchor="middle">τ max</text><text class="tl" x="300" y="140" text-anchor="middle">τ max</text></svg><figcaption>Shear stress in a twisted shaft grows in proportion to the distance from the centre. The middle of a solid shaft does little, so a hollow shaft loses little by leaving it out.</figcaption></figure>
:::

:::warn Circular sections only
These formulas are exact for solid and hollow **circular** shafts, whose sections stay flat when twisted. A square or I-shaped section warps out of its plane, and needs other formulas. Do not put a rectangle's \(I\) into the torsion formula.
:::

:::key Units for torsion
Work in N and mm: \(T\) in N mm, \(J\) in mm⁴, \(G\) in MPa (steel: 81 000), so \(\tau\) comes out in MPa. The formula \(G\theta/L\) needs \(\theta\) in **radians**: multiply by \(180/\pi\) only at the end.
:::

:::eg A car's steel drive shaft carries a torque of 150 N m. Model it as a solid bar 20 mm in diameter and 1.2 m long. Find the greatest shear stress and the angle of twist.
**Torque:** \(T = 150\,000\,\mathrm{N\,mm}\) [B1]

\[J = \frac{\pi \times 20^4}{32} = 15\,708\,\mathrm{mm^4}\] [M1] [A1]

**Stress:** \(\tau = \dfrac{Tr}{J} = \dfrac{150\,000 \times 10}{15\,708} = 95.5\,\mathrm{MPa}\) [M1] [A1]

**Twist:** \(\theta = \dfrac{TL}{GJ} = \dfrac{150\,000 \times 1200}{81\,000 \times 15\,708} = 0.141\,\mathrm{rad} = 8.1^\circ\) [M1] [A1]

**Check.** \(\theta = \gamma L/r\), with \(\gamma = 95.5/81\,000 = 1.18 \times 10^{-3}\): \(1.18 \times 10^{-3} \times 1200/10 = 0.14\,\mathrm{rad}\). An 8° wind-up is a lot, which is why real drive shafts are fatter hollow tubes.
:::

:::eg A screwdriver shank is 6.0 mm in diameter and 100 mm long. You turn it with a torque of 4.0 N m. Find the greatest stress and the twist.
**Polar second moment:** \(J = \dfrac{\pi \times 6^4}{32} = 127\,\mathrm{mm^4}\) [M1]

**Stress:** \(\tau = \dfrac{4000 \times 3}{127.2} = 94.3\,\mathrm{MPa}\) [A1]

**Twist:** \(\theta = \dfrac{4000 \times 100}{81\,000 \times 127.2} = 0.0388\,\mathrm{rad} = 2.2^\circ\) [M1] [A1]

**Check and decide.** Screwdriver steel is hardened and far stronger than 94 MPa in shear, so the shank is safe. The twist is enough to feel as a slight springiness.
:::

### Why chalk breaks in a spiral

Twist a stick of chalk until it snaps and the break runs round it as a slanting spiral, not straight across. In a twisted shaft the material is in **pure shear**: shear stress only, with no direct pull or push, on the cross-section.

Picture a small square on the surface, with its sides along and across the shaft. The shear on its four sides pushes it into a diamond shape: one diagonal is stretched and the other is squeezed. Cut the square along the squeezed diagonal and balance one half: the two shear forces add to a force at right angles to the cut, \(\sqrt2\) times as large as either, on a face \(\sqrt2\) times as long as a side. So on a surface at 45° to the axis the same stress state appears as a **pure tension**, of the same size \(\tau\). Chalk is brittle and weak in tension, so it tears along that 45° surface. A ductile steel bar, weaker in shear than in tension, shears straight across its section instead. One broken part can tell you how it failed.

### Several torques on one shaft

A real shaft often carries gears or pulleys at several places, each putting torque in or taking it out. Treat it as you treated a beam: cut the shaft in each segment and add the torques on one side. That gives the **torque in each segment**. Then the stress in each segment is \(Tr/J\), and the total twist is the sum of the segment twists, \(\sum TL/(GJ)\).

:::eg A solid steel shaft of diameter 40 mm has a motor gear A at its left end putting in 500 N m, gear B 0.50 m along taking 200 N m, and gear C a further 0.80 m on taking 300 N m. Find the greatest stress in each segment and the twist of C relative to A. Then see what happens if the motor is moved to the middle, with B at the left end.
**Torques:** segment AB carries \(200 + 300 = 500\,\mathrm{N\,m}\); segment BC carries 300 N m. [B1]

**Stresses**, with \(J = 251\,300\,\mathrm{mm^4}\): AB \(\dfrac{500\,000 \times 20}{251\,300} = 39.8\,\mathrm{MPa}\), BC \(23.9\,\mathrm{MPa}\) [M1] [A1]

**Twist:** \(\theta = \dfrac{500\,000 \times 500 + 300\,000 \times 800}{81\,000 \times 251\,300} = 0.0241\,\mathrm{rad} = 1.38^\circ\) [M1] [A1]

**Motor in the middle** (order B, A, C, with BA 0.50 m and AC 0.80 m): segment BA carries 200 N m and AC 300 N m, so the greatest stress falls to \(23.9\,\mathrm{MPa}\). [B1]

**Check and decide.** Putting the input between the outputs splits the flow of torque, so no segment carries the whole 500 N m. That is good layout, at no extra cost in metal.
:::

### Bolted couplings and stress raisers

Two shafts are often joined by a pair of flanges bolted together. Each bolt is in shear, and they act on a circle of radius \(R\), so with \(n\) bolts of area \(A_b\) the coupling carries \(T = n\,\tau A_b R\).

:::eg A flange coupling has six 10 mm bolts on a pitch circle (here, the circle through the bolt centres) of 120 mm diameter. The allowable shear stress in a bolt is 80 MPa. Find the torque it can carry.
**One bolt:** \(F = 80 \times \dfrac{\pi \times 10^2}{4} = 6283\,\mathrm N\) [M1] [A1]

**Torque:** each acts at \(R = 60\,\mathrm{mm}\): \(T = 6 \times 6283 \times 60 = 2.26 \times 10^6\,\mathrm{N\,mm} = 2.26\,\mathrm{kN\,m}\) [M1] [A1]

**Check.** This assumes the bolts share the load equally, which needs close-fitting holes. It is the shear check of [Stress, strain and safety factors](#eng.stress), with a lever arm.
:::

Steps in diameter, keyways and grooves concentrate shear stress just as holes concentrate tensile stress. Multiply the nominal value by a **stress concentration factor** \(K_t\) read from a chart, \(\tau_{max} = K_t \times 16T/(\pi d^3)\) (the nominal part is \(Tr/J\) for a solid shaft), where \(d\) is the smaller diameter at the step. A sharp inside corner gives a large \(K_t\). A **fillet**, the rounded corner between the two diameters, gives a smaller one, and the bigger its radius the better.

:::eg A shaft carrying 200 N m steps down from 45 mm to 30 mm diameter. The chart gives \(K_t = 1.65\) for a fillet of radius 1 mm and \(K_t = 1.25\) for a radius of 5 mm. The allowable shear stress is 55 MPa. Which radius should you use?
**Nominal stress at the step,** from the smaller diameter: \(\tau = \dfrac{16 \times 200\,000}{\pi \times 30^3} = 37.7\,\mathrm{MPa}\) [M1] [A1]

**1 mm fillet:** \(\tau_{max} = 1.65 \times 37.7 = 62.2\,\mathrm{MPa}\), above 55 MPa. [M1] [A1]

**5 mm fillet:** \(\tau_{max} = 1.25 \times 37.7 = 47.2\,\mathrm{MPa}\), below 55 MPa. [A1]

**Decision.** Use the 5 mm radius. [B1]

**Check.** On nominal stress alone the shaft looked safe at 37.7 MPa, and the thick part carries only 11.2 MPa. The corner decides. If a bearing has to sit against the shoulder, its own corner must be rounded enough to clear a 5 mm fillet, so check that before you draw it.
:::

## Power, torque and speed

A motor gives power, but a shaft feels torque. For rotation, power is torque times angular speed, as force times speed is for straight-line motion.

:::formula Power transmitted by a shaft
\[P = T\omega \qquad \omega = \frac{2\pi n}{60}\]
\(P\) power in W, \(T\) torque in N m, \(\omega\) angular speed in \(\mathrm{rad\,s^{-1}}\), \(n\) rotational speed in revolutions per minute.
:::

A slow shaft carries a huge torque for the same power. That is why the shaft behind a slowly turning wind-turbine rotor is enormous.

:::key Sizing a shaft
1. Convert the speed to \(\omega\), then find \(T = P/\omega\).
2. **Strength:** \(d^3 \ge \dfrac{16T}{\pi\tau_{allow}}\) for a solid shaft.
3. **Stiffness:** \(J \ge \dfrac{TL}{G\theta_{allow}}\), then find \(d\) from \(J\).
4. Take the **larger** diameter and round up to a standard size.
:::

:::proof The solid-shaft strength formula
At the surface, \(\tau = \dfrac{T(d/2)}{\pi d^4/32} = \dfrac{16T}{\pi d^3}\). Rearranging for \(d\) gives the rule in step 2.
:::

:::eg A wind turbine's main shaft transmits 2.0 MW at 15 revolutions per minute. The design shear stress is 60 MPa (given). Find the diameter of a solid shaft, and of a hollow one whose inner diameter is 0.6 times its outer diameter. Compare their masses per metre in steel (\(\rho = 7850\,\mathrm{kg\,m^{-3}}\)).
**Speed and torque:** \(\omega = \dfrac{2\pi \times 15}{60} = 1.571\,\mathrm{rad\,s^{-1}}\), \(T = \dfrac{2.0 \times 10^6}{1.571} = 1.27 \times 10^6\,\mathrm{N\,m}\) [M1] [A1]

**Solid:** \(d = \sqrt[3]{\dfrac{16 \times 1.273 \times 10^9}{\pi \times 60}} = 476\,\mathrm{mm}\), so choose 480 mm. [M1] [A1]

**Hollow:** \(J\) is multiplied by \(1 - 0.6^4 = 0.870\), so \(D = \sqrt[3]{\dfrac{16T}{\pi \times 60 \times 0.8704}} = 499\,\mathrm{mm}\). Choose \(D = 500\,\mathrm{mm}\) and \(d = 300\,\mathrm{mm}\). [M1] [A1]

**Mass per metre:** solid \(\dfrac{\pi}{4} \times 0.48^2 \times 7850 = 1420\,\mathrm{kg}\); hollow \(\dfrac{\pi}{4}(0.5^2 - 0.3^2) \times 7850 = 986\,\mathrm{kg}\). [A1] [A1]

**Decision.** The hollow shaft saves about 31% of the steel for 20 mm more diameter, and the hole can carry cables. **Check:** for 500/300 the stress is 59.6 MPa. A real turbine shaft also bends under the rotor's weight and must survive fatigue, which this first estimate leaves out.
:::

:::eg A 15 kW motor at 1450 rev/min drives a machine through a solid steel shaft 1.5 m long. The design shear stress is 40 MPa and the total twist must not exceed 1.0°. Choose a diameter from 25, 30, 35 and 40 mm.
**Torque:** \(\omega = \dfrac{2\pi \times 1450}{60} = 151.8\,\mathrm{rad\,s^{-1}}\), \(T = \dfrac{15\,000}{151.8} = 98.8\,\mathrm{N\,m}\) [M1] [A1]

**Strength:** \(d \ge \sqrt[3]{\dfrac{16 \times 98\,786}{\pi \times 40}} = 23.3\,\mathrm{mm}\) [M1] [A1]

**Stiffness:** \(1.0^\circ = 0.01745\,\mathrm{rad}\), so \(J \ge \dfrac{98\,786 \times 1500}{81\,000 \times 0.01745} = 1.048 \times 10^5\,\mathrm{mm^4}\) and \(d \ge 32.1\,\mathrm{mm}\) [M1] [A1]

**Decision.** Stiffness governs: choose 35 mm. [B1]

**Check.** With \(d = 35\,\mathrm{mm}\) the twist is 0.71° and the stress only 11.7 MPa. A shaft sized on strength alone (25 mm) would have twisted well over 1°.
:::

## Solid or hollow?

The middle of a solid shaft carries little stress, at a short lever arm. Removing it costs little torque capacity and saves a lot of mass.

:::eg A solid shaft of diameter 40 mm and a hollow one of outer diameter 50 mm and inner diameter 30 mm have the same cross-sectional area. Compare their torque capacity and twist for the same torque.
**Same area:** \(50^2 - 30^2 = 40^2\). [B1]

**J:** solid \(\dfrac{\pi \times 40^4}{32} = 251\,300\,\mathrm{mm^4}\), hollow \(\dfrac{\pi(50^4 - 30^4)}{32} = 534\,100\,\mathrm{mm^4}\) [M1] [A1]

**Torque for the same \(\tau\)** is proportional to \(J/r\): \(\dfrac{534\,100/25}{251\,300/20} = 1.70\). [M1] [A1]

**Twist** is inversely proportional to \(J\): the hollow shaft twists \(1/2.125 = 0.47\) times as much. [A1]

**Check and decide.** Same mass, 70% more torque, less than half the twist. Hollow shafts cost more to make, and very thin walls can buckle in torsion.
:::

The tool below shows the shear stress in a section under a torque. It starts with a tube of 60 mm diameter and 5 mm wall. Note the greatest stress, then raise the wall to 15 mm, then switch to the solid circle of 60 mm and compare. Last, tick the box to draw a solid round bar with the same area as your section.

:::html
<div class="widget" data-w="eng-section" data-shape="tube" data-mode="torsion" data-m="1"></div>
:::

You should have found that the 15 mm tube has a stress only about 7% higher than the solid bar's, with three quarters of the metal. Against a solid bar of the same area, any tube wins, and the thinner its wall for that area, the bigger the gain.

## Helical springs

A coil spring looks as if it bends or stretches, but its wire is mainly **twisted**. Pull the spring and every part of the wire carries a torque \(FD/2\), where \(D\) is the mean coil diameter.

:::html
<figure class="fig small"><svg viewBox="0 0 330 236" role="img" aria-label="A helical coil spring seen from the side with six coils, loaded by a force F along its axis. D is the mean coil diameter, measured between wire centres, and d is the diameter of the wire."><path class="c1 sw3" d="M140 52L159.1 53.4L175.4 54.8L186.2 56.1L190 57.5L186.2 58.9L175.4 60.2L159.1 61.6L140 63L120.9 64.4L104.6 65.8L93.8 67.1L90 68.5L93.8 69.9L104.6 71.2L120.9 72.6L140 74L159.1 75.4L175.4 76.8L186.2 78.1L190 79.5L186.2 80.9L175.4 82.2L159.1 83.6L140 85L120.9 86.4L104.6 87.8L93.8 89.1L90 90.5L93.8 91.9L104.6 93.2L120.9 94.6L140 96L159.1 97.4L175.4 98.8L186.2 100.1L190 101.5L186.2 102.9L175.4 104.2L159.1 105.6L140 107L120.9 108.4L104.6 109.8L93.8 111.1L90 112.5L93.8 113.9L104.6 115.2L120.9 116.6L140 118L159.1 119.4L175.4 120.8L186.2 122.1L190 123.5L186.2 124.9L175.4 126.2L159.1 127.6L140 129L120.9 130.4L104.6 131.8L93.8 133.1L90 134.5L93.8 135.9L104.6 137.2L120.9 138.6L140 140L159.1 141.4L175.4 142.8L186.2 144.1L190 145.5L186.2 146.9L175.4 148.2L159.1 149.6L140 151L120.9 152.4L104.6 153.8L93.8 155.1L90 156.5L93.8 157.9L104.6 159.2L120.9 160.6L140 162L159.1 163.4L175.4 164.8L186.2 166.1L190 167.5L186.2 168.9L175.4 170.2L159.1 171.6L140 173L120.9 174.4L104.6 175.8L93.8 177.1L90 178.5L93.8 179.9L104.6 181.2L120.9 182.6L140 184"/><path class="c1 sw2" d="M140 14L140 49" marker-end="url(#ahs)"/><text class="tl" x="154" y="26" text-anchor="middle">F</text><path class="ln-m thin" d="M90 204L190 204"/><path class="ln-m thin" d="M90 198L90 210"/><path class="ln-m thin" d="M190 198L190 210"/><text class="tl" x="140" y="222" text-anchor="middle">D (mean)</text><path class="ln thin" d="M196 79.5L232 79.5"/><text class="tl" x="236" y="83.5">wire, dia. d</text><text class="tl" x="40" y="122" text-anchor="middle">n coils</text></svg><figcaption>A helical spring under an axial load F. The wire is twisted, so the shear modulus G, not E, sets the stiffness.</figcaption></figure>
:::

:::def Spring stiffness (spring rate), \(k_s\)
The load per unit deflection of a spring, \(k_s = F/\delta\). Unit: \(\mathrm{N\,mm^{-1}}\).
:::

This chapter writes it \(k_s\), because \(k\) alone is used for something else in the buckling section.

:::formula Helical spring stiffness
\[k_s = \frac{Gd^4}{8nD^3}\]
\(G\) shear modulus of the wire, \(d\) wire diameter, \(D\) mean coil diameter, \(n\) number of **active** coils: the coils that are free to twist, not the flattened end coils.
:::

:::proof Where Gd⁴/8nD³ comes from
The wire is a shaft of length \(L = \pi Dn\) under torque \(T = FD/2\), so it twists through
\[\theta = \frac{TL}{GJ} = \frac{(FD/2)(\pi Dn)}{G\,\pi d^4/32} = \frac{16FD^2n}{Gd^4}\]
Each bit of twist acts at radius \(D/2\) from the spring's axis, so the end moves \(\delta = \theta D/2 = \dfrac{8FD^3n}{Gd^4}\). Then \(k_s = F/\delta\).
:::

:::eg A spring is wound from 4.0 mm steel wire with a mean coil diameter of 30 mm and 10 active coils (\(G = 81\,\mathrm{GPa}\)). Find its stiffness, and the compression and wire stress under 96 N.
**Stiffness:** \(k_s = \dfrac{81\,000 \times 4^4}{8 \times 10 \times 30^3} = 9.6\,\mathrm{N\,mm^{-1}}\) [M1] [A1]

**Compression:** \(\delta = F/k_s = 96/9.6 = 10\,\mathrm{mm}\) [A1]

**Wire stress** (torsion only): \(\tau = \dfrac{16T}{\pi d^3} = \dfrac{8FD}{\pi d^3} = \dfrac{8 \times 96 \times 30}{\pi \times 4^3} = 115\,\mathrm{MPa}\) [M1] [A1]

**Check.** The torsion-only value slightly underestimates the real peak on the inside of the coil; spring designers multiply it by a correction factor. The stiffness formula itself is accurate.
:::

The fourth power again: a wire 10% thicker makes a spring 46% stiffer, while a coil 10% wider makes it 25% softer.

## Buckling

Push down on a long thin ruler held upright. Nothing happens at first. Then, quite suddenly, it bows sideways, and it takes almost no more force to bend it further. It has **buckled**.

:::def Buckling
A sudden sideways deflection of a slender member in compression, at a load that may be far below the load that would make the material yield.
:::

:::def Strut
A member in compression. A long slender strut fails by buckling; a short stocky one yields or crushes.
:::

Buckling is a failure of **stability**, not of strength. The stress may be tiny when it happens, so no amount of extra yield strength helps.

### Euler's load

:::proof Euler's formula for a strut pinned at both ends
Let the strut be bowed sideways by \(v(x)\), with a compressive load \(P\). At height \(x\) the load has a moment \(Pv\) about the section, and it bends the strut further, so
\[EI\,\frac{\mathrm d^2 v}{\mathrm dx^2} = -Pv\]
This is the equation of simple harmonic motion, as in [Oscillations](#phys.oscillations), with \(x\) in place of time. Its solutions are
\[v = A\sin\left(x\sqrt{\tfrac{P}{EI}}\right) + B\cos\left(x\sqrt{\tfrac{P}{EI}}\right)\]
The ends cannot move sideways: \(v(0) = 0\) gives \(B = 0\), and \(v(L) = 0\) then needs \(A\sin\left(L\sqrt{P/EI}\right) = 0\). Apart from the straight strut (\(A = 0\)), this needs \(L\sqrt{P/EI} = \pi\), 2π, 3π, and so on. The smallest load is
\[P_{cr} = \frac{\pi^2 EI}{L^2}\]
:::

:::formula Euler's critical load
\[P_{cr} = \frac{\pi^2 EI}{(KL)^2}\]
\(E\) Young modulus, \(I\) the **smallest** second moment of area of the section, \(L\) the actual length, \(K\) the effective length factor, and \(KL\) the **effective length**.
:::

### Effective length

The formula is derived for pinned ends. A pin lets the end turn, so there is no bending moment there, and between its two pins the strut bows in **one half wave** of a sine curve. Other end conditions change the shape of the bow. But you can match each of them to the pinned strut: find the points where the bending moment is zero. The piece between two such points carries its load exactly as a pinned strut would, so its length is the effective length \(KL\).

- **Pinned at both ends.** The pins are the zero-moment points. The half wave is the whole strut: \(K = 1\).
- **Fixed at both ends.** A fixed end cannot turn, so the curve leaves each end along the original line and then bends back. The curvature changes sign twice, at **points of inflexion** a quarter of the length from each end. Curvature is \(M/EI\), so the moment there is zero. The middle half, of length \(L/2\), behaves as a pinned strut: \(K = 0.5\).
- **Fixed at the bottom, free at the top.** The free top moves sideways, and the load there has no moment about it. Reflect the strut in its base and you get a pinned strut \(2L\) long bowing in one half wave. Your strut is half of it: \(K = 2\).
- **Fixed at one end, pinned at the other.** Only the fixed end resists turning, so there is one point of inflexion. Symmetry does not locate it. Solving the buckling equation with these end conditions puts it about \(0.7L\) from the pinned end: \(K = 0.7\).

:::html
<figure class="fig small"><svg viewBox="0 0 350 386" role="img" aria-label="Four vertical struts under a downward load, each bowed sideways, with its half wave measured and marked KL. Pinned at both ends: the half wave is the whole strut, K equals 1. Fixed at both ends: the half wave is the middle half, between points of inflexion a quarter of the length from each end, K equals 0.5. Fixed at the bottom and pinned at the top: the half wave runs from the pinned top down about 0.7 of the length, K equals 0.7. Fixed at the bottom and free at the top: the half wave is the strut plus its mirror image below the base, twice the length, K equals 2."><path class="ln-m thin dash" d="M44 50L44 180"/><path class="c1 sw2" d="M44 180L45.7 175.7L47.3 171.3L48.9 167L50.5 162.7L52 158.3L53.4 154L54.7 149.7L55.9 145.3L56.9 141L57.9 136.7L58.6 132.3L59.2 128L59.7 123.7L59.9 119.3L60 115L59.9 110.7L59.7 106.3L59.2 102L58.6 97.7L57.9 93.3L56.9 89L55.9 84.7L54.7 80.3L53.4 76L52 71.7L50.5 67.3L48.9 63L47.3 58.7L45.7 54.3L44 50"/><path class="c1 sw2" d="M44 14L44 44" marker-end="url(#ahs)"/><circle class="f2 s-ink sw1" cx="44" cy="180" r="4.5"/><circle class="f2 s-ink sw1" cx="44" cy="50" r="4.5"/><circle class="fi" cx="44" cy="180" r="3"/><circle class="fi" cx="44" cy="50" r="3"/><path class="ln thin" d="M14 50L14 104"/><path class="ln thin" d="M14 126L14 180"/><path class="ln thin" d="M9 50L19 50"/><path class="ln thin" d="M9 180L19 180"/><text class="tl" x="14" y="119" text-anchor="middle">KL</text><text class="tl tb" x="44" y="336" text-anchor="middle">K = 1</text><text class="tl" x="44" y="356" text-anchor="middle">pin, pin</text><path class="ln-m thin dash" d="M130 50L130 180"/><path class="c1 sw2" d="M130 180L130.2 175.7L130.7 171.3L131.5 167L132.6 162.7L134 158.3L135.5 154L137.2 149.7L138.8 145.3L140.5 141L142 136.7L143.4 132.3L144.5 128L145.3 123.7L145.8 119.3L146 115L145.8 110.7L145.3 106.3L144.5 102L143.4 97.7L142 93.3L140.5 89L138.8 84.7L137.2 80.3L135.5 76L134 71.7L132.6 67.3L131.5 63L130.7 58.7L130.2 54.3L130 50"/><path class="c1 sw2" d="M130 9L130 39" marker-end="url(#ahs)"/><path class="ln thick" d="M114 180L146 180"/><path class="ln thin" d="M116 180l-6 7M124 180l-6 7M132 180l-6 7M140 180l-6 7M148 180l-6 7"/><path class="ln thick" d="M114 50L146 50"/><path class="ln thin" d="M116 50l-6 -7M124 50l-6 -7M132 50l-6 -7M140 50l-6 -7M148 50l-6 -7"/><circle class="fi" cx="138" cy="147.5" r="3"/><circle class="fi" cx="138" cy="82.5" r="3"/><path class="ln thin" d="M100 82.5L100 104"/><path class="ln thin" d="M100 126L100 147.5"/><path class="ln thin" d="M95 82.5L105 82.5"/><path class="ln thin" d="M95 147.5L105 147.5"/><text class="tl" x="100" y="119" text-anchor="middle">KL</text><text class="tl tb" x="130" y="336" text-anchor="middle">K = 0.5</text><text class="tl" x="130" y="356" text-anchor="middle">fix, fix</text><path class="ln-m thin dash" d="M216 50L216 180"/><path class="c1 sw2" d="M216 180L216.1 175.7L216.5 171.3L217.1 167L217.9 162.7L218.9 158.3L220 154L221.3 149.7L222.6 145.3L224 141L225.3 136.7L226.7 132.3L227.9 128L229.1 123.7L230.1 119.3L230.9 115L231.5 110.7L231.9 106.3L232 102L231.9 97.7L231.5 93.3L230.9 89L230 84.7L228.8 80.3L227.5 76L225.9 71.7L224.1 67.3L222.2 63L220.2 58.7L218.1 54.3L216 50"/><path class="c1 sw2" d="M216 14L216 44" marker-end="url(#ahs)"/><path class="ln thick" d="M200 180L232 180"/><path class="ln thin" d="M202 180l-6 7M210 180l-6 7M218 180l-6 7M226 180l-6 7M234 180l-6 7"/><circle class="f2 s-ink sw1" cx="216" cy="50" r="4.5"/><circle class="fi" cx="224" cy="140.9" r="3"/><circle class="fi" cx="216" cy="50" r="3"/><path class="ln thin" d="M186 50L186 84.4"/><path class="ln thin" d="M186 106.4L186 140.9"/><path class="ln thin" d="M181 50L191 50"/><path class="ln thin" d="M181 140.9L191 140.9"/><text class="tl" x="186" y="99.4" text-anchor="middle">KL</text><text class="tl tb" x="216" y="336" text-anchor="middle">K = 0.7</text><text class="tl" x="216" y="356" text-anchor="middle">fix, pin</text><path class="ln-m thin dash" d="M302 50L302 180"/><path class="c1 sw2" d="M302 180L302 175.7L302.1 171.3L302.3 167L302.5 162.7L302.7 158.3L303.1 154L303.5 149.7L303.9 145.3L304.4 141L304.9 136.7L305.5 132.3L306.2 128L306.9 123.7L307.7 119.3L308.4 115L309.3 110.7L310.2 106.3L311.1 102L312 97.7L313 93.3L314 89L315.1 84.7L316.1 80.3L317.2 76L318.3 71.7L319.4 67.3L320.6 63L321.7 58.7L322.8 54.3L324 50"/><path class="c1 sw2" d="M324 14L324 44" marker-end="url(#ahs)"/><path class="ln thick" d="M286 180L318 180"/><path class="ln thin" d="M288 180l-6 7M296 180l-6 7M304 180l-6 7M312 180l-6 7M320 180l-6 7"/><path class="c1 dash" d="M302 180L302 184.3L302.1 188.7L302.3 193L302.5 197.3L302.7 201.7L303.1 206L303.5 210.3L303.9 214.7L304.4 219L304.9 223.3L305.5 227.7L306.2 232L306.9 236.3L307.7 240.7L308.4 245L309.3 249.3L310.2 253.7L311.1 258L312 262.3L313 266.7L314 271L315.1 275.3L316.1 279.7L317.2 284L318.3 288.3L319.4 292.7L320.6 297L321.7 301.3L322.8 305.7L324 310"/><circle class="fi" cx="324" cy="310" r="3"/><circle class="fi" cx="324" cy="50" r="3"/><path class="ln thin" d="M272 50L272 169"/><path class="ln thin" d="M272 191L272 310"/><path class="ln thin" d="M267 50L277 50"/><path class="ln thin" d="M267 310L277 310"/><text class="tl" x="272" y="184" text-anchor="middle">KL</text><text class="tl tb" x="302" y="336" text-anchor="middle">K = 2</text><text class="tl" x="302" y="356" text-anchor="middle">fix, free</text><text class="ts" x="175" y="376" text-anchor="middle">bottom end, top end</text></svg><figcaption>The four end conditions, with the shape each strut takes as it buckles. Each measure marked KL spans one half wave, the length of the equivalent pinned strut. Dots mark points of zero moment. The dashed curve under the fixed and free strut is its mirror image.</figcaption></figure>
:::

| Ends | \(K\) | Buckling load compared with pinned |
|---|---|---|
| pinned at both ends | 1 | 1 |
| fixed at both ends | 0.5 | 4 |
| fixed one end, pinned the other | 0.7 | about 2 |
| fixed one end, free the other | 2 | a quarter |

These are the ideal values. Real joints are never perfectly fixed, so designers often take a slightly larger \(K\) than the ideal.

### Which way will it buckle?

A strut buckles about the axis with the **smallest** \(I\), because that is the easiest way. A flat ruler bows across its thickness, never across its width.

:::eg A steel rule is 300 mm between pinned ends, 25 mm wide and 1.0 mm thick (\(E = 210\,\mathrm{GPa}\)). Estimate its buckling load.
**Smallest \(I\):** \(I = \dfrac{25 \times 1.0^3}{12} = 2.08\,\mathrm{mm^4}\). The other axis has \(1302\,\mathrm{mm^4}\). [B1]

**Load:** \(P_{cr} = \dfrac{\pi^2 \times 210\,000 \times 2.083}{300^2} = 48.0\,\mathrm N\) [M1] [A1]

**Check.** About the weight of a 5 kg bag. The yield load of this strip is \(275 \times 25 = 6.9\,\mathrm{kN}\) for mild steel, more than 100 times larger: the rule fails by buckling long before the material is troubled.
:::

:::eg A scaffold tube of outside diameter 48.3 mm and wall 4.0 mm, 2.0 m long, is used as a strut with pinned ends. Take S275 steel. Find the Euler load and compare it with the yield load.
**Inner diameter:** \(48.3 - 8.0 = 40.3\,\mathrm{mm}\). [B1]

**Section:** \(I = \dfrac{\pi(48.3^4 - 40.3^4)}{64} = 1.377 \times 10^5\,\mathrm{mm^4}\), \(A = \dfrac{\pi(48.3^2 - 40.3^2)}{4} = 556.7\,\mathrm{mm^2}\) [M1] [A1]

**Euler:** \(P_{cr} = \dfrac{\pi^2 \times 210\,000 \times 137\,700}{2000^2} = 71.3\,\mathrm{kN}\) [M1] [A1]

**Yield:** \(275 \times 556.7 = 153\,\mathrm{kN}\). [A1]

**Decision.** Buckling comes first, at less than half the yield load. A working load must be lower still, with a safety factor on 71 kN. [B1]

**Check.** Halving the length would multiply \(P_{cr}\) by four, to 285 kN, and then yield would govern.
:::

## Slenderness: yield or buckle?

Which failure wins depends on how slender the strut is.

:::def Radius of gyration, \(k\)
\(k = \sqrt{I/A}\): the distance from the axis at which all the area could be concentrated to give the same \(I\). Unit: mm.
:::

:::def Slenderness ratio, \(\lambda\)
The effective length divided by the radius of gyration: \(\lambda = KL/k\).
:::

Divide Euler's load by the area and use \(I = Ak^2\). The **critical stress** depends only on \(E\) and \(\lambda\):

:::formula Critical stress and the dividing slenderness
\[\sigma_{cr} = \frac{\pi^2 E}{\lambda^2} \qquad \lambda_1 = \pi\sqrt{\frac{E}{\sigma_y}}\]
\(\lambda_1\) is where the Euler stress equals the yield stress. Above it a strut buckles elastically; below it, yield (or a mixture of yield and buckling) governs.
:::

For S275 steel \(\lambda_1 = \pi\sqrt{210\,000/275} = 86.8\); for aluminium 6082-T6 it is 51.5.

:::plot The critical stress of a steel strut against slenderness. Below λ = 87 the yield stress limits the load; above it, Euler's curve does.
--f "2072616/x**2+0*sqrt(x-78)" --f "275+0*sqrt(86.8-x)" --x 0 210 --y 0 400 --label "Euler σ = π²E/λ²" --label "yield, 275 MPa" --legend tr --vline 86.8 --pt "86.8,275,λ = 87@ne" --xlabel "slenderness λ" --ylabel "stress / MPa" --alt "A level line at 275 MPa for slenderness up to 87, then Euler's curve falling steeply to about 50 MPa at slenderness 200."
:::

:::warn Euler is optimistic for middling struts
Real struts are not perfectly straight or centrally loaded. Near \(\lambda_1\) they fail at loads well below both lines, because bending and compression add. Design codes use curves that lie below both. A first estimate that allows for this is the **Rankine** formula:
\[\frac{1}{P_R} = \frac{1}{P_y} + \frac{1}{P_{cr}} \qquad P_y = \sigma_y A\]
:::

For the scaffold tube above, \(1/P_R = 1/153 + 1/71.3\) gives \(P_R = 48.7\,\mathrm{kN}\), well below Euler's 71.3 kN.

:::eg A solid aluminium 6082-T6 rod 25 mm in diameter is a pinned strut. Does it yield or buckle at a length of 200 mm, and at 1.0 m? At what length do the two loads match?
**Section:** \(A = 490.9\,\mathrm{mm^2}\), \(I = 19\,175\,\mathrm{mm^4}\), so the yield load is \(260 \times 490.9 = 127.6\,\mathrm{kN}\). [B1]

**200 mm:** \(P_{cr} = \dfrac{\pi^2 \times 70\,000 \times 19\,175}{200^2} = 331\,\mathrm{kN}\), larger than 127.6 kN: it **yields**. [M1] [A1]

**1.0 m:** \(P_{cr} = 13.2\,\mathrm{kN}\): it **buckles**, at a tenth of the yield load. [A1]

**Match:** \(L = \sqrt{\dfrac{\pi^2 EI}{P_y}} = 322\,\mathrm{mm}\) [M1] [A1]

**Check.** \(k = d/4 = 6.25\,\mathrm{mm}\), so \(\lambda = 322/6.25 = 51.5 = \lambda_1\). The two methods agree.
:::

:::eg A strut 1.2 m long with pinned ends in a truss carries 30 kN. It is to be a solid round steel bar with a factor of 3 against buckling. Choose a diameter from 25, 30, 35 and 40 mm, and compare with a tie carrying the same load.
**Required Euler load:** \(3 \times 30 = 90\,\mathrm{kN}\) [B1]

**Required \(I\):** \(I \ge \dfrac{PL^2}{\pi^2 E} = \dfrac{90\,000 \times 1200^2}{\pi^2 \times 210\,000} = 62\,530\,\mathrm{mm^4}\) [M1] [A1]

**Diameter:** \(d \ge \sqrt[4]{\dfrac{64I}{\pi}} = 33.6\,\mathrm{mm}\), so choose 35 mm. [M1] [A1]

**Check yield:** \(\sigma = 30\,000/962 = 31.2\,\mathrm{MPa}\), far below 275 MPa. [A1]

**Tie for comparison:** \(A = 30\,000/(275/3) = 327\,\mathrm{mm^2}\), a diameter of only 20.4 mm. [B1]

**Decision.** The strut needs nearly three times the metal of the tie. That is why truss designers keep compression members short, as you saw in [Trusses and frames](#eng.trusses). A tube would do better still.
:::

:::eg A vertical steel post of 60.3 mm tube with a 3.2 mm wall is 2.5 m tall and carries a sign on top. Find its Euler load if the base is fixed and the top free, and compare with the same tube fixed at both ends.
**Section:** \(I = 2.347 \times 10^5\,\mathrm{mm^4}\), \(A = 574\,\mathrm{mm^2}\). [B1]

**Fixed, free** (\(K = 2\), \(KL = 5000\,\mathrm{mm}\)): \(P_{cr} = \dfrac{\pi^2 \times 210\,000 \times 2.347 \times 10^5}{5000^2} = 19.5\,\mathrm{kN}\) [M1] [A1]

**Fixed, fixed** (\(KL = 1250\,\mathrm{mm}\)): Euler gives 311 kN, sixteen times more, but the yield load is only \(275 \times 574 = 158\,\mathrm{kN}\), so it would **yield** first. [M1] [A1]

**Check.** The factor of 16 is \((2/0.5)^2\). Fixing ends matters enormously for a slender member.
:::

## Choosing a strut section

Buckling depends on \(I\), not just on area, so the best struts put their metal far from the centre, as in a tube.

:::eg A pinned steel strut is 1.5 m long. Compare a solid round rod of diameter 30 mm with a tube of outer diameter 50 mm and inner diameter 40 mm, which has the same area of steel.
**Areas:** \(\dfrac{\pi \times 30^2}{4} = 707\,\mathrm{mm^2} = \dfrac{\pi(50^2 - 40^2)}{4}\), the same mass. [B1]

**I:** rod \(\dfrac{\pi \times 30^4}{64} = 39\,760\,\mathrm{mm^4}\), tube \(\dfrac{\pi(50^4 - 40^4)}{64} = 181\,100\,\mathrm{mm^4}\) [M1] [A1]

**Euler loads:** rod 36.6 kN, tube 167 kN, 4.6 times more. [A1]

**Yield load** (S275): \(275 \times 707 = 194\,\mathrm{kN}\). The tube is close to it, the rod far below. [A1]

**Slenderness:** rod \(\lambda = 1500/7.5 = 200\); tube \(\lambda = 93.7\). [A1]

**Decision.** The tube uses the same steel and carries about four times the load. **Check:** at \(\lambda = 93.7\), just above 86.8, the real tube would fall short of Euler's 167 kN, as the warning above says.
:::

:::lab Buckle a ruler
Stand a 300 mm plastic ruler on a kitchen scale and press straight down on the top with one finger, keeping the ruler upright. Note the reading when it suddenly bows. Then repeat with only 150 mm of the ruler (hold it halfway).

Euler says the second reading should be about **four times** the first. Why might yours differ? Think about how firmly your finger and the scale fix the ends (the value of \(K\)). Wear safety glasses and keep your face to one side, in case the ruler springs away.
:::

:::story The Quebec Bridge, 1907
In 1907 the Quebec Bridge in Canada collapsed while it was still being built, when a compression member in one arm, a lower chord, buckled. A Royal Commission blamed the weak latticing (the criss-cross bars) that held the parts of the compression chords together, and poor oversight of the work. It is a lasting lesson that a strut is not safe just because its stress is low.
:::

Thin sheets and tubes can also buckle locally: an empty drinks can stands a heavy, even load on top, but one dent in its wall makes it crumple in ripples. First-year courses study this **local buckling** separately.

## Combining the loads

Real shafts carry torque and bending together, and real columns carry compression and bending. Find each stress with its own formula, and be clear **where** on the part each one is greatest.

### Torque and bending in a shaft

A shaft that carries a gear or a pulley is twisted by the drive and bent by the force on the wheel. For a solid circular shaft, put \(y = d/2\) and \(I = \pi d^4/64\) into \(\sigma = My/I\), and keep the torsion result from earlier:

:::formula Surface stresses in a solid shaft
\[\sigma = \frac{32M}{\pi d^3} \qquad \tau = \frac{16T}{\pi d^3}\]
\(M\) bending moment and \(T\) torque at the section, \(d\) diameter. \(\sigma\) is tension on one side of the shaft and compression on the other.
:::

:::eg A 30 mm shaft rests on bearings 400 mm apart. At mid-span it carries a belt pulley of radius 100 mm, with belt tensions of 1500 N and 500 N, both pulling downwards. The shaft is driven from one end. The allowable stresses are 90 MPa in bending and 40 MPa in shear. Ignore the weights. Which stress governs?
**Model:** a simply supported beam with a central load \(P = 1500 + 500 = 2000\,\mathrm N\), twisted between the drive and the pulley.

**Torque:** \(T = (1500 - 500) \times 0.100 = 100\,\mathrm{N\,m}\). It acts only on the driven side of the pulley. [B1]

**Bending moment:** greatest at the pulley and zero at the bearings, \(M = \dfrac{PL}{4} = \dfrac{2000 \times 0.400}{4} = 200\,\mathrm{N\,m}\). [M1] [A1]

**Stresses:** \(\sigma = \dfrac{32 \times 200\,000}{\pi \times 30^3} = 75.5\,\mathrm{MPa}\) and \(\tau = \dfrac{16 \times 100\,000}{\pi \times 30^3} = 18.9\,\mathrm{MPa}\) [M1] [A1] [A1]

**Each on its own:** bending uses \(75.5/90 = 84\%\) of its allowable value, shear only \(18.9/40 = 47\%\). **Bending governs.** [A1]

**Check.** The worst section is just on the driven side of the pulley, where both act together, so the true state there is worse than either figure alone. The shaft also turns: each point on its surface goes from tension to compression once a revolution, so it must be checked for [fatigue](#eng.failure).
:::

On bending alone this shaft could be as thin as 28.3 mm, and on torsion alone 23.4 mm. Choosing 30 mm leaves a little room for the two acting together.

### A strut loaded off its axis

A load that misses the centre of the section by a distance \(e\), the **eccentricity**, is the same as a central load \(P\) together with a bending moment \(M = Pe\). So two stresses add:

:::formula Eccentric compression
\[\sigma = \frac{P}{A} \pm \frac{Pe}{Z}\]
Here \(\sigma\) is a compressive stress. The plus sign is for the side nearer the load, the minus sign for the far side, where the bending stretches the metal. \(Z = I/y_{\max}\) is the section modulus.
:::

:::eg A short post of 60.3 mm steel tube with a 3.2 mm wall (\(A = 574\,\mathrm{mm^2}\), \(Z = 7784\,\mathrm{mm^3}\)) carries 50 kN. Find the greatest stress if the load is central, and if it is 5 mm off centre. What offset would reach the allowable stress of 140 MPa?
**Central load:** \(\sigma = \dfrac{P}{A} = \dfrac{50\,000}{574} = 87.1\,\mathrm{MPa}\) [M1] [A1]

**Bending part, \(e = 5\,\mathrm{mm}\):** \(\dfrac{Pe}{Z} = \dfrac{50\,000 \times 5}{7784} = 32.1\,\mathrm{MPa}\) [M1] [A1]

**Greatest stress:** \(87.1 + 32.1 = 119\,\mathrm{MPa}\). The far side carries \(87.1 - 32.1 = 55.0\,\mathrm{MPa}\). [A1]

**Largest offset:** \(\dfrac{50\,000\,e}{7784} \le 140 - 87.1\), so \(e \le 8.2\,\mathrm{mm}\). [M1] [A1]

**Decision.** Specify that the load sits within 8 mm of the axis. **Check:** 5 mm of offset, less than a tenth of the diameter, raised the stress by 37%. A slender strut is worse still, because its bending deflection adds to \(e\).
:::

A first-year degree course goes one step further with a **yield criterion**, a rule that says when a mixture of normal and shear stress makes a metal yield. Until you have it, check each stress separately and keep the safety factor generous.

:::eg Spot the error: a 5.5 kW motor runs at 960 rev/min. Find the torque on its shaft.
A student wrote this answer.

Line 1: \(P = T\omega\), so \(T = P/\omega\)

Line 2: \(\omega = 960\)

Line 3: \(T = 5500/960 = 5.73\,\mathrm{N\,m}\)

Line 1 is correct [M1]. **Line 2 is wrong: 960 is in revolutions per minute, not radians per second.** The conversion step is missing, so it earns [M0], and line 3 earns [A0].

Correct working: \(\omega = \dfrac{2\pi \times 960}{60} = 100.5\,\mathrm{rad\,s^{-1}}\) [M1]
\(T = \dfrac{5500}{100.5} = 54.7\,\mathrm{N\,m}\) [A1]

A quick guard: the true torque is about ten times the wrong one, because \(2\pi/60 \approx 0.105\).
:::

:::try Practice
Q: A solid steel shaft 30 mm in diameter carries 200 N m. Find the greatest shear stress.
A: \(J = \pi \times 30^4/32 = 79\,522\,\mathrm{mm^4}\), \(\tau = 200\,000 \times 15/79\,522 = 37.7\,\mathrm{MPa}\).
Q: A tube of outer diameter 40 mm and inner diameter 32 mm carries 300 N m. Find the greatest shear stress.
A: \(J = \pi(40^4 - 32^4)/32 = 1.484 \times 10^5\,\mathrm{mm^4}\), \(\tau = 300\,000 \times 20/J = 40.4\,\mathrm{MPa}\).
Q: Find the twist of a 25 mm diameter steel shaft, 0.80 m long, under 100 N m.
A: \(J = 38\,350\,\mathrm{mm^4}\), \(\theta = 100\,000 \times 800/(81\,000 \times 38\,350) = 0.0258\,\mathrm{rad} = 1.48^\circ\).
Q: A pump motor delivers 3.0 kW at 1400 rev/min. Find the torque.
A: \(\omega = 146.6\,\mathrm{rad\,s^{-1}}\), \(T = 3000/146.6 = 20.5\,\mathrm{N\,m}\).
Q: A spring has 12 active coils, mean diameter 24 mm and wire diameter 3.0 mm (\(G = 81\,\mathrm{GPa}\)). Find its stiffness.
A: \(k_s = 81\,000 \times 3^4/(8 \times 12 \times 24^3) = 4.94\,\mathrm{N\,mm^{-1}}\).
Q: A 50 mm square timber strut 2.0 m long has pinned ends (\(E = 12\,\mathrm{GPa}\)). Find the Euler load.
A: \(I = 50^4/12 = 5.208 \times 10^5\,\mathrm{mm^4}\), \(P_{cr} = \pi^2 \times 12\,000 \times I/2000^2 = 15.4\,\mathrm{kN}\).
Q: The same strut is now fixed at the foot and free at the top. Find the new load.
A: \(K = 2\), so the load is a quarter: 3.86 kN.
Q: A solid round steel rod 20 mm in diameter and 600 mm long has pinned ends. Find its slenderness and critical stress.
A: \(k = d/4 = 5.0\,\mathrm{mm}\), \(\lambda = 600/5 = 120\), above 86.8, so \(\sigma_{cr} = \pi^2 \times 210\,000/120^2 = 144\,\mathrm{MPa}\).
Q: Which axis will a 100 mm by 40 mm solid timber strut buckle about, and why?
A: About the axis giving the smaller \(I\), \(100 \times 40^3/12\): it bows across the 40 mm thickness, the direction with least stiffness.
Q: A 50 mm diameter steel shaft carries 800 N m over its first 400 mm and 350 N m over the next 600 mm, both in the same direction. Find the total twist and the greatest stress.
A: \(J = \pi \times 50^4/32 = 6.136 \times 10^5\,\mathrm{mm^4}\). 
\[\theta = \frac{800\,000 \times 400 + 350\,000 \times 600}{81\,000 J} = 0.0107\,\mathrm{rad} = 0.61^\circ\]
The greatest stress is in the first part: \(800\,000 \times 25/J = 32.6\,\mathrm{MPa}\).
Q: A coupling has four 12 mm bolts on a 100 mm diameter pitch circle (the circle through their centres), with an allowable shear stress of 60 MPa. Find its torque capacity.
A: \(F = 60 \times \pi \times 12^2/4 = 6786\,\mathrm N\) each. \(T = 4 \times 6786 \times 50 = 1.36\,\mathrm{kN\,m}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by buckling, and give one change to the length and one to the cross-section that raise the Euler load.
A: A sudden sideways deflection of a slender member in compression [B1]. Make it shorter (or fix its ends) [B1]. Increase the smallest \(I\), for example by using a tube [B1].
Q: [4 marks] ★ Calculate \(J\) and the greatest shear stress for a solid shaft of diameter 45 mm carrying 800 N m.
A: \(J = \pi \times 45^4/32\) [M1] \(= 4.03 \times 10^5\,\mathrm{mm^4}\) [A1]
\(\tau = 800\,000 \times 22.5/J\) [M1] \(= 44.7\,\mathrm{MPa}\) [A1]
Q: [6 marks] ★★ A water-pump shaft transmits 24 kW at 720 rev/min. The design shear stress is 35 MPa. Choose a diameter from 30, 35, 40 and 45 mm, then find the twist over 1.0 m with your choice.
H: Convert to rad/s before finding \(T\).
H: \(d^3 = 16T/(\pi\tau)\).
A: \(\omega = 75.4\,\mathrm{rad\,s^{-1}}\), \(T = 24\,000/75.4 = 318\,\mathrm{N\,m}\) [M1] [A1]
\(d \ge \sqrt[3]{16 \times 318\,300/(\pi \times 35)} = 35.9\,\mathrm{mm}\), so choose 40 mm [M1] [A1]
\(\theta = 318\,300 \times 1000/(81\,000 \times \pi \times 40^4/32)\) [M1] \(= 0.0156\,\mathrm{rad} = 0.90^\circ\) [A1]
Q: [7 marks] ★★ A hollow steel propeller shaft has outer diameter 75 mm and inner diameter 65 mm, is 1.8 m long and carries 1.2 kN m. Find (a) the greatest stress, (b) the twist in degrees, (c) its mass, and (d) the mass of a solid shaft of the same length with the same greatest stress.
H: For (d), find the solid diameter from \(\tau = 16T/(\pi d^3)\).
A: \(J = \pi(75^4 - 65^4)/32 = 1.354 \times 10^6\,\mathrm{mm^4}\) [M1]
(a) \(\tau = 1.2 \times 10^6 \times 37.5/J = 33.2\,\mathrm{MPa}\) [A1]
(b) \(\theta = 1.2 \times 10^6 \times 1800/(81\,000 \times J)\) [M1] \(= 0.0197\,\mathrm{rad} = 1.13^\circ\) [A1]
(c) \(m = \dfrac{\pi}{4}(75^2 - 65^2) \times 1800 \times 7850 \times 10^{-9} = 15.5\,\mathrm{kg}\) [B1]
(d) \(d = \sqrt[3]{16 \times 1.2 \times 10^6/(\pi \times 33.24)} = 56.9\,\mathrm{mm}\) [M1], mass 35.9 kg [A1]
Q: [6 marks] ★★ A valve spring must carry 200 N at a compression of 12 mm. Its mean diameter is 32 mm and its wire 5.0 mm (\(G = 81\,\mathrm{GPa}\)). Find the number of active coils and the wire stress (torsion only).
H: Find \(k_s\) first, then rearrange the spring formula.
A: \(k_s = 200/12 = 16.67\,\mathrm{N\,mm^{-1}}\) [B1]
\(n = \dfrac{Gd^4}{8D^3 k_s}\) [M1] \(= \dfrac{81\,000 \times 5^4}{8 \times 32^3 \times 16.67} = 11.6\) coils [A1]
\(\tau = 8FD/(\pi d^3)\) [M1] \(= 8 \times 200 \times 32/(\pi \times 5^3)\) [M1] \(= 130\,\mathrm{MPa}\) [A1]
Q: [8 marks] ★★★ A steel bar of rectangular section 60 mm by 20 mm and length 1.5 m is a strut with pinned ends (S275). (a) Find the Euler load and compare it with the yield load. (b) A brace now holds the middle of the bar so that it cannot move sideways across its 20 mm thickness. Find the new Euler load, and say about which axis it buckles.
H: Use the smallest \(I\) first.
H: The brace halves the length for one axis only.
A: (a) Weak axis \(I = 60 \times 20^3/12 = 40\,000\,\mathrm{mm^4}\) [B1]
\(P_{cr} = \pi^2 \times 210\,000 \times 40\,000/1500^2 = 36.8\,\mathrm{kN}\) [M1] [A1]; yield \(275 \times 1200 = 330\,\mathrm{kN}\), so it buckles [B1]

(b) The brace makes the middle a point that cannot move, so about the weak axis the bar now bows in two half waves, each 750 mm long.

Weak axis, \(L = 750\,\mathrm{mm}\): \(P_{cr} = 147\,\mathrm{kN}\) [M1] [A1]
Strong axis, \(I = 360\,000\,\mathrm{mm^4}\) and \(L = 1500\,\mathrm{mm}\): 332 kN [A1]
The weak axis still governs: \(147\,\mathrm{kN}\), still below yield. [B1]
Q: [9 marks] ★★★ A truss strut 1.8 m long with pinned ends carries 20 kN. A factor of at least 3 against buckling is needed. Check (a) a 42.4 mm tube with a 3.2 mm wall and then (b) a 48.3 mm tube with a 3.2 mm wall, and (c) state the yield factor of the tube you choose (S275).
H: Compute \(I\) from the outer and inner diameters for each tube.
H: The factor is \(P_{cr}\) divided by 20 kN.
A: (a) \(d_i = 36.0\,\mathrm{mm}\), \(I = \pi(42.4^4 - 36.0^4)/64\) [M1] \(= 7.62 \times 10^4\,\mathrm{mm^4}\) [A1]
\(P_{cr} = 48.7\,\mathrm{kN}\), factor 2.44: **not enough** [M1] [A1]

(b) \(I = 1.159 \times 10^5\,\mathrm{mm^4}\) [M1], \(P_{cr} = 74.1\,\mathrm{kN}\), factor 3.71: acceptable [A1] [B1]

(c) \(A = 453\,\mathrm{mm^2}\), yield load \(125\,\mathrm{kN}\) [M1], factor 6.2 on yield [A1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A torque of 200 N m is applied to a composite shaft: a solid steel core 20 mm in diameter inside an aluminium tube of outer diameter 30 mm, bonded together. Find the torque carried by each part and the greatest stress in each. (\(G\): steel 81 GPa, aluminium 26 GPa.)
H: Bonded parts twist through the same angle.
H: Torque splits in proportion to \(GJ\).
A: \(J_s = \pi \times 20^4/32 = 15\,710\,\mathrm{mm^4}\), \(J_a = \pi(30^4 - 20^4)/32 = 63\,810\,\mathrm{mm^4}\) [M1] [A1]
Same twist: \(T_s/(G_s J_s) = T_a/(G_a J_a)\) [M1]
\(G_sJ_s : G_aJ_a = 1.272 : 1.659\), so \(T_s = 86.8\,\mathrm{N\,m}\) and \(T_a = 113\,\mathrm{N\,m}\) [A1] [A1]
\(\tau_s = 86\,800 \times 10/J_s = 55.3\,\mathrm{MPa}\) [A1], \(\tau_a = 113\,200 \times 15/J_a = 26.6\,\mathrm{MPa}\) [A1]
Q: [6 marks] ★★★ A steel rod 10 mm in diameter and 800 mm long is pinned at both ends between rigid walls, fitting exactly. By how much must it be warmed before it buckles? (\(\alpha = 12 \times 10^{-6}\,\mathrm{K^{-1}}\).)
H: The thermal stress is \(E\alpha\Delta T\): see [Stress, strain and safety factors](#eng.stress).
H: Set it equal to Euler's critical stress.
A: \(k = d/4 = 2.5\,\mathrm{mm}\), \(\lambda = 800/2.5 = 320\) [M1] [A1]
\(E\alpha\Delta T = \pi^2 E/\lambda^2\) [M1], so \(\Delta T = \pi^2/(\alpha\lambda^2)\) [A1]
\(= 8.03\,\mathrm K\) [A1]
The modulus cancels. A small rise in temperature buckles a slender restrained rod, which is why long pipes and rails need care. [B1]
:::

:::quiz
? A solid shaft's diameter is doubled and the torque stays the same. The greatest shear stress becomes
- half as large
- a quarter as large
+ an eighth as large
- a sixteenth as large
> τ = 16T/(πd³), so doubling d divides the stress by 2³ = 8. The twist divides by 16.

? In a twisted solid circular shaft, where is the shear stress greatest?
- at the centre
+ at the outer surface
- halfway from centre to surface
- at the two ends only
> τ = Tr/J grows in proportion to r, so it peaks at the surface.

? A spring is made from wire twice as thick, with the same coil diameter and number of coils. Its stiffness is
- twice as large
- four times as large
- eight times as large
+ sixteen times as large
> k_s = Gd⁴/8nD³ depends on the fourth power of the wire diameter.

? A strut pinned at both ends buckles at load P. With both ends fixed, it buckles at about
- P/4
- 2P
+ 4P
- P
> K changes from 1 to 0.5, and P is proportional to 1/K², so 1/0.5² = 4.

? A rectangular strut of 50 mm by 20 mm buckles about
- the axis giving the larger I
+ the axis giving the smaller I
- its long axis in both directions at once
- whichever end is loaded
> Buckling takes the easiest route, the direction with the smallest second moment of area.

? A very long, slender steel strut is replaced by one made of a stronger steel of the same size. Its buckling load
- rises in proportion to the strength
- falls slightly
+ stays almost the same
- doubles
> Euler's load depends on E and the shape, not on the yield stress, and all steels have about the same E.

? A shaft must transmit 10 kW. Which speed gives the smallest torque?
- 100 rev/min
- 500 rev/min
- 1000 rev/min
+ 3000 rev/min
> T = P/ω: for a fixed power, the faster the shaft, the smaller the torque.

? A strut has a slenderness well below the dividing value. What limits its load?
+ yielding (or crushing) of the material
- Euler buckling
- the angle of twist
- the number of end supports
> For stocky struts the Euler load is larger than the yield load, so yield comes first.
:::

:::checklist What you can now do
- [ ] I can explain shear stress and twist in a circular shaft and use τ/r = T/J = Gθ/L.
- [ ] I can calculate J for solid and hollow shafts.
- [ ] I can size a shaft from power and speed with P = Tω, for strength and for twist.
- [ ] I can find the torque in each part of a shaft and the capacity of a bolted coupling.
- [ ] I can compare solid and hollow shafts for strength and mass.
- [ ] I can calculate the stiffness of a helical spring.
- [ ] I can explain buckling and use Euler's load with the effective length factor.
- [ ] I can decide whether a strut fails by yielding or buckling.
- [ ] I can find the stresses when torque, bending and compression act together, and say which governs.
:::

## Limits of the model

- Torsion formulas hold for circular sections only, below the elastic limit, away from shoulders and keyways, which concentrate stress.
- Euler assumes a perfectly straight, centrally loaded, elastic strut. Real ones are weaker near \(\lambda_1\).
- Spring stiffness ignores the direct shear in the wire and the coil's curvature.
- Shafts in service also bend, and fluctuating stress causes fatigue.

:::recap
- \(\tau/r = T/J = G\theta/L\), with \(\theta\) in radians. \(J = \pi d^4/32\), or \(\pi(D^4 - d^4)/32\) if hollow.
- \(P = T\omega\) with \(\omega = 2\pi n/60\). Check both strength and twist; take the larger diameter.
- Hollow shafts carry more torque per kilogram than solid ones.
- Spring: \(k_s = Gd^4/(8nD^3)\).
- Euler: \(P_{cr} = \pi^2 EI/(KL)^2\) with the smallest \(I\). \(K\) = 1 (pinned), 0.5 (fixed), 0.7, 2 (cantilever).
- \(\lambda = KL/k\), \(\sigma_{cr} = \pi^2E/\lambda^2\). Above \(\lambda_1 = \pi\sqrt{E/\sigma_y}\) buckling governs.
- Shaft: \(\sigma = 32M/(\pi d^3)\), \(\tau = 16T/(\pi d^3)\). Off-centre load: \(\sigma = P/A \pm Pe/Z\).
:::

:::links
- watch: [Strength of materials](https://efficientengineer.com/strength-of-materials/) · The Efficient Engineer · animations of torsion and buckling
- practise: [Strength of materials questions](https://www.indiabix.com/civil-engineering/strength-of-materials/) · IndiaBIX · multiple-choice questions on torsion and columns [unofficial]
- read: [Column buckling](https://mechanicalc.com/reference/column-buckling) · MechaniCalc · Euler and the design curves beyond it
- read: [Strength of materials](https://mechanicalc.com/reference/strength-of-materials) · MechaniCalc · torsion of shafts and more
- read: [Mechanics of Materials](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/) · MIT OpenCourseWare · first-year treatment
- watch: [Practical Engineering](https://practical.engineering/) · Practical Engineering · videos on real structures and how they fail

Links checked 23 December 2026.
:::

Next: [Materials: structure and properties](#eng.materials)

@chapter eng.rotation
@title Rotating machinery
@level a2
@paper First-year degree: dynamics · BTEC Unit 1 (B2.2, B2.3) · AQA Physics option: Engineering Physics
@time 8–10 hours
@summary Motors, wheels, gears, clutches and flywheels all turn. You will learn the rotating versions of mass, force and momentum, size a flywheel to keep an engine or press running smoothly, carry a load's inertia through a gearbox, and balance a rotor so that it does not shake itself apart.

:::why
Almost every machine has a shaft. How fast it can speed up, how much energy it can store, how smoothly it runs and how hard it shakes its bearings all depend on where its mass is, not only on how much there is. These are the sums behind motor selection, engine flywheels and wheel balancing.
:::

## Before you start

You need circular motion from [Motion in a circle](#phys.circular) and [Circular motion: horizontal circles](#math.fm.circular), force and energy methods from [Dynamics for engineers](#eng.dynamics), and torque and power in shafts from [Torsion and buckling](#eng.torsion).

:::try Warm-up
Q: (#phys.circular) A wheel makes 5.0 revolutions each second. Find its angular speed.
A: \(\omega = 2\pi f = 2\pi \times 5.0 = 31.4\,\mathrm{rad\,s^{-1}}\).
Q: (#eng.dynamics) A resultant force of 60 N acts on a 12 kg mass. Find its acceleration.
A: \(a = F/m = 5.0\,\mathrm{m\,s^{-2}}\).
Q: (#eng.torsion) A shaft carries a torque of 20 N m at \(100\,\mathrm{rad\,s^{-1}}\). Find the power it transmits.
A: \(P = T\omega = 20 \times 100 = 2.0\,\mathrm{kW}\).
:::

## Describing rotation

Every point of a spinning wheel moves in a circle. A point near the rim moves fast and a point near the hub moves slowly, but all of them sweep through the **same angle** in the same time. So engineers describe a rotating body by its angle.

:::def Angular velocity, \(\omega\)
The rate of change of the angle turned, \(\omega = \mathrm d\theta/\mathrm dt\). Unit: \(\mathrm{rad\,s^{-1}}\). Its size is the angular speed.
:::

:::def Angular acceleration, \(\alpha\)
The rate of change of angular velocity, \(\alpha = \mathrm d\omega/\mathrm dt\). Unit: \(\mathrm{rad\,s^{-2}}\).
:::

Data sheets give speeds in revolutions per minute. Convert in the first line of every calculation.

:::key Revolutions per minute to radians per second
\[\omega = \frac{2\pi N}{60}\]
\(N\) is the speed in rev/min. One revolution is \(2\pi\) radians. A point at radius \(r\) has speed \(v = \omega r\) and tangential acceleration \(a = \alpha r\).
:::

For constant angular acceleration the equations of motion are the ones you know, with new letters.

| Linear | Rotational | Link at radius \(r\) |
|---|---|---|
| displacement \(s\) | angle \(\theta\) | \(s = r\theta\) |
| velocity \(v\) | angular velocity \(\omega\) | \(v = r\omega\) |
| acceleration \(a\) | angular acceleration \(\alpha\) | \(a = r\alpha\) |
| mass \(m\) | moment of inertia \(I_m\) | \(I_m = \sum mr^2\) |
| force \(F\) | torque \(T\) | \(T = Fr\) |
| \(F = ma\) | \(T = I_m\alpha\) | |
| momentum \(mv\) | angular momentum \(I_m\omega\) | |
| kinetic energy \(\tfrac12 mv^2\) | \(\tfrac12 I_m\omega^2\) | |
| work \(Fs\) | work \(T\theta\) | |
| power \(Fv\) | power \(T\omega\) | |
| \(v = u + at\) | \(\omega = \omega_0 + \alpha t\) | |
| \(s = ut + \tfrac12 at^2\) | \(\theta = \omega_0 t + \tfrac12\alpha t^2\) | |
| \(v^2 = u^2 + 2as\) | \(\omega^2 = \omega_0^2 + 2\alpha\theta\) | |

:::eg A motor starts from rest and reaches 1450 rev/min in 2.5 s with constant angular acceleration. Find the angular acceleration and the number of revolutions made.
**Convert:** \(\omega = \dfrac{2\pi \times 1450}{60} = 151.8\,\mathrm{rad\,s^{-1}}\) [B1]

**Acceleration:** \(\alpha = \dfrac{151.8}{2.5} = 60.7\,\mathrm{rad\,s^{-2}}\) [M1] [A1]

**Angle:** \(\theta = \tfrac12(0 + 151.8) \times 2.5 = 190\,\mathrm{rad}\) [M1]
Revolutions \(= \dfrac{189.8}{2\pi} = 30.2\) [A1]

**Check.** The average speed is half of 1450, so 725 rev/min. In 2.5 s that is \(725 \times 2.5/60 = 30.2\) revolutions. The two routes agree.
:::

## Moment of inertia

Push a bicycle wheel to start it spinning, then push a solid disc of the same mass and size. The wheel is harder to start. Its mass is all at the rim, far from the axle. How hard something is to spin up depends on the mass and on **how far from the axis** that mass is.

:::def Mass moment of inertia, \(I_m\)
The measure of a body's resistance to angular acceleration about an axis: \(I_m = \sum mr^2\), the sum of each small mass times the square of its distance from the axis. Unit: \(\mathrm{kg\,m^2}\).
:::

:::warn \(I_m\) is not \(I\)
In bending, \(I\) is the **second moment of area** of a cross-section, in \(\mathrm{mm^4}\), and it says how stiff a beam is. \(I_m\) is about **mass**, in \(\mathrm{kg\,m^2}\), and it says how hard a body is to spin. Both are sometimes called "moment of inertia" in books. Always check the units.
:::

Because \(r\) is squared, moving a mass twice as far from the axis makes its contribution four times as large. For shapes with many small masses, the sum becomes an integral. You do not need to integrate each time: the standard results are worth learning.

:::html
<figure class="fig small"><svg viewBox="0 0 340 392" role="img" aria-label="Six bodies with their axes. Thin hoop about its central axis: m r squared. Solid disc or cylinder about its central axis: half m r squared. Thin rod about its centre: m L squared over 12. Thin rod about one end: m L squared over 3. Solid sphere about a diameter: two fifths m r squared. Parallel axis theorem: I equals I G plus m d squared."><path class="c3 dash" d="M85 12L85 30"/><ellipse class="f1 s-ink sw2" cx="85" cy="52" rx="44" ry="17"/><ellipse class="fp s-ink sw1" cx="85" cy="52" rx="37" ry="12"/><path class="c3 dash" d="M85 66L85 88"/><text class="tl" x="85" y="106" text-anchor="middle">thin hoop</text><text class="tl" x="85" y="124" text-anchor="middle">I<tspan class="ts" dy="3">m</tspan><tspan dy="-3"> = mr²</tspan></text><path class="c3 dash" d="M255 12L255 34"/><path class="fm s-ink sw1" d="M211 48V60A44 16 0 0 0 299 60V48"/><ellipse class="fm s-ink sw1" cx="255" cy="48" rx="44" ry="16"/><path class="c3 dash" d="M255 76L255 88"/><text class="tl" x="255" y="106" text-anchor="middle">solid disc or cylinder</text><text class="tl" x="255" y="124" text-anchor="middle">I<tspan class="ts" dy="3">m</tspan><tspan dy="-3"> = ½mr²</tspan></text><path class="c3 dash" d="M85 142L85 210"/><rect class="f2 s-ink sw1" x="35" y="172" width="100" height="9"/><text class="tl" x="85" y="228" text-anchor="middle">rod, about centre</text><text class="tl" x="85" y="246" text-anchor="middle">I<tspan class="ts" dy="3">m</tspan><tspan dy="-3"> = mL²/12</tspan></text><path class="c3 dash" d="M205 142L205 210"/><rect class="f2 s-ink sw1" x="205" y="172" width="100" height="9"/><text class="tl" x="255" y="228" text-anchor="middle">rod, about one end</text><text class="tl" x="255" y="246" text-anchor="middle">I<tspan class="ts" dy="3">m</tspan><tspan dy="-3"> = mL²/3</tspan></text><path class="c3 dash" d="M85 262L85 284"/><circle class="fm s-ink sw1" cx="85" cy="314" r="30"/><path class="ln thin" d="M55 314A30 9 0 0 0 115 314"/><path class="c3 dash" d="M85 344L85 352"/><text class="tl" x="85" y="368" text-anchor="middle">solid sphere</text><text class="tl" x="85" y="386" text-anchor="middle">I<tspan class="ts" dy="3">m</tspan><tspan dy="-3"> = ⅖mr²</tspan></text><ellipse class="fm s-ink sw1" cx="232" cy="314" rx="38" ry="22"/><path class="c3 dash" d="M232 270L232 346"/><path class="c3 dash" d="M298 270L298 346"/><text class="tl" x="220" y="284" text-anchor="middle">G</text><path class="ln-m thin" d="M232 336L298 336"/><text class="tl halo" x="282" y="329" text-anchor="middle">d</text><text class="tl" x="255" y="368" text-anchor="middle">parallel axis</text><text class="tl" x="255" y="386" text-anchor="middle">I<tspan class="ts" dy="3">m</tspan><tspan dy="-3"> = </tspan>I<tspan class="ts" dy="3">G</tspan><tspan dy="-3"> + md²</tspan></text></svg><figcaption>Mass moments of inertia of common shapes about the dashed axis, and the parallel-axis theorem. Here m is the whole mass of each body, r its radius and L its length.</figcaption></figure>
:::

:::formula Moments of inertia of standard shapes
| Body and axis | \(I_m\) |
|---|---|
| point mass at radius \(r\) | \(mr^2\) |
| thin hoop, central axis | \(mr^2\) |
| solid disc or cylinder, central axis | \(\tfrac12 mr^2\) |
| thick ring (radii \(r_1\), \(r_2\)), central axis | \(\tfrac12 m(r_1^2 + r_2^2)\) |
| thin rod, through centre, at right angles | \(\tfrac{1}{12}mL^2\) |
| thin rod, through one end, at right angles | \(\tfrac13 mL^2\) |
| solid sphere, any diameter | \(\tfrac25 mr^2\) |

The moment of inertia of a body made of parts is the sum of the parts' values **about the same axis**.
:::

:::proof Why a solid disc has \(I_m = \tfrac12 mR^2\)
Take a disc of radius \(R\), thickness \(t\) and density \(\rho\). Its mass is \(m = \rho\,\pi R^2 t\).

Cut it into thin rings. A ring of radius \(r\) and width \(\mathrm dr\) has area \(2\pi r\,\mathrm dr\).

Its mass is \(\mathrm dm = \rho t \times 2\pi r\,\mathrm dr\).

All of it is at distance \(r\) from the axis, so it adds \(r^2\,\mathrm dm = 2\pi\rho t\, r^3\,\mathrm dr\).

Add all the rings from the centre to the rim:
\[I_m = 2\pi\rho t\int_0^R r^3\,\mathrm dr = \frac{\pi\rho t R^4}{2}\]

Since \(m = \rho\pi R^2 t\), this is \(I_m = \tfrac12 mR^2\).

Starting the integral at an inner radius gives the thick ring result \(\tfrac12 m(r_1^2 + r_2^2)\).
:::

### Parallel axes

The table gives axes through the centre of mass, but a part is often turned about some other axis. A cam (a shaped disc that pushes another part to and fro as it turns), a robot's forearm or a door does not spin about its middle.

:::key Parallel-axis theorem
\[I_m = I_G + md^2\]
\(I_G\) is the moment of inertia about an axis through the centre of mass G; \(I_m\) is about a **parallel** axis a distance \(d\) away. The axis through G always gives the smallest value.
:::

:::proof Why the parallel-axis theorem works
Measure positions from G, so that \(\sum m_i x_i = 0\) (that is what "centre of mass" means).

Move the axis a distance \(d\) along the \(x\) direction. A small mass at \((x_i, y_i)\) is now at distance squared \((x_i + d)^2 + y_i^2\).

Expand and add up all the masses:
\[I_m = \sum m_i(x_i^2 + y_i^2) + 2d\sum m_i x_i + d^2\sum m_i\]

The first sum is \(I_G\), the middle one is zero, and the last is \(md^2\).
:::

For example, the rod formulae obey it: about one end, \(d = L/2\), so \(\tfrac1{12}mL^2 + m(L/2)^2 = \tfrac13 mL^2\).

:::eg A robot arm is a uniform rod of mass 2.0 kg and length 0.60 m, pivoted at one end, with a 1.5 kg gripper at the other end. Treat the gripper as a point mass. Find the moment of inertia about the pivot.
**Rod about its end:** \(\tfrac13 \times 2.0 \times 0.60^2 = 0.240\,\mathrm{kg\,m^2}\) [M1] [A1]

**Gripper:** \(1.5 \times 0.60^2 = 0.540\,\mathrm{kg\,m^2}\) [M1]

**Total:** \(I_m = 0.780\,\mathrm{kg\,m^2}\) [A1]

**Check.** The gripper is lighter than the rod, but gives more than twice as much of the total, because all of it is at the far end. To make the arm quicker, you would lighten the gripper first.
:::

:::eg A designer has 40 kg of steel for a flywheel of outer radius 0.30 m. Compare a solid disc with a thin rim on light spokes. Which should be chosen?
**Solid disc:** \(I_m = \tfrac12 \times 40 \times 0.30^2 = 1.80\,\mathrm{kg\,m^2}\) [M1] [A1]

**Thin rim:** \(I_m = 40 \times 0.30^2 = 3.60\,\mathrm{kg\,m^2}\) (ignoring the spokes) [A1]

**Decision.** The rim gives **twice** the inertia for the same mass and size, so it is the better use of steel. The disc is simpler and cheaper to make, and stronger at high speed, so a disc is used when the speed is high or space is tight. [B1]
:::

## Torque, work, power and energy

Newton's second law has a rotating twin.

:::key Rotational second law
\[\sum T = I_m\alpha\]
The resultant torque about the axis equals the moment of inertia about that axis times the angular acceleration. It is \(F = ma\) applied to every small mass and added up.
:::

:::proof examinable Why \(\sum T = I_m\alpha\)
Take one small particle of mass \(m_i\) at radius \(r_i\) in a rigid body turning about a fixed axis.

Its acceleration along its circle is \(r_i\alpha\), so by \(F = ma\) the total tangential force on it is \(m_i r_i\alpha\).

The moment of that force about the axis is force times radius: \(m_i r_i^2\alpha\). Forces towards the axis, or parallel to it, have no moment about it.

The force on the particle is partly external (\(T_i\) is its moment) and partly from its neighbours (moment \(t_i\)): \(T_i + t_i = m_i r_i^2\alpha\).

Add over every particle, taking \(\alpha\) outside because all share it:
\[\sum T_i + \sum t_i = \left(\sum m_i r_i^2\right)\alpha\]

The internal forces come in pairs that are equal, opposite and along the line joining the two particles (Newton's third law). Such a pair has the same line of action, so its two moments cancel, and \(\sum t_i = 0\).

The bracket is \(I_m\), and \(\sum T_i\) is the resultant external torque \(\sum T\). So \(\sum T = I_m\alpha\).
:::

:::formula Rotational work, power and energy
\[W = T\theta \qquad P = T\omega \qquad E_k = \tfrac12 I_m\omega^2\]
\(T\) torque (N m), \(\theta\) angle (rad), \(\omega\) angular speed (\(\mathrm{rad\,s^{-1}}\)), \(I_m\) mass moment of inertia (\(\mathrm{kg\,m^2}\)). Angles must be in radians.
:::

:::proof Why \(E_k = \tfrac12 I_m\omega^2\)
A small mass \(m_i\) at radius \(r_i\) moves at speed \(v_i = \omega r_i\).

Its kinetic energy is \(\tfrac12 m_i v_i^2 = \tfrac12 m_i\omega^2 r_i^2\).

All the masses share the same \(\omega\), so take it outside the sum:
\[E_k = \tfrac12\omega^2\sum m_i r_i^2 = \tfrac12 I_m\omega^2\]
:::

:::warn Torque and energy are both N m
They are different things. A torque of 10 N m that turns nothing does no work at all. Write torque in N m and energy in J, and the confusion goes away.
:::

:::eg A grinding wheel is a solid disc of mass 3.6 kg and radius 0.10 m. Its motor gives 0.60 N m and bearing friction opposes with 0.10 N m. Find the time to reach 2850 rev/min from rest, the energy then stored, and the time it takes to stop when switched off.
**Inertia:** \(I_m = \tfrac12 \times 3.6 \times 0.10^2 = 0.018\,\mathrm{kg\,m^2}\) [B1]

**Speed:** \(\omega = 2\pi \times 2850/60 = 298.5\,\mathrm{rad\,s^{-1}}\) [B1]

**Spin-up:** resultant torque \(= 0.60 - 0.10 = 0.50\,\mathrm{N\,m}\), so
\(\alpha = \dfrac{0.50}{0.018} = 27.8\,\mathrm{rad\,s^{-2}}\) [M1]
and \(t = \dfrac{298.5}{27.78} = 10.7\,\mathrm{s}\) [A1]

**Energy:** \(\tfrac12 \times 0.018 \times 298.5^2 = 802\,\mathrm{J}\) [M1] [A1]

**Coasting:** only friction acts, \(\alpha = 0.10/0.018 = 5.56\,\mathrm{rad\,s^{-2}}\) backwards, so \(t = 298.5/5.556 = 53.7\,\mathrm{s}\) [A1]

**Check.** Coasting takes 5 times as long as speeding up, because the friction torque is one fifth of the driving resultant. The guard stays closed until the wheel has stopped: 800 J is enough to do real harm.
:::

### A rope on a drum: two bodies at once

When a drum lifts a load, one body rotates and one moves in a straight line. Draw them separately, as in [Dynamics for engineers](#eng.dynamics), and join them with \(a = \alpha r\).

:::html
<figure class="fig small"><svg viewBox="0 0 340 200" role="img" aria-label="Two free-body diagrams. Drum: motor torque T turning it one way and the rope tension F pulling down at radius r, angular acceleration alpha. Load: tension F upwards, weight mg downwards, acceleration a upwards."><text class="tl tb" x="90" y="16" text-anchor="middle">drum</text><circle class="fm s-ink sw1" cx="90" cy="92" r="46"/><circle class="fi" cx="90" cy="92" r="3"/><path class="ln thin" d="M90 92L136 92"/><text class="tl" x="113" y="86" text-anchor="middle">r</text><path class="c1 sw2" d="M136 92L136 162" marker-end="url(#ahs)"/><text class="tl" x="150" y="150" text-anchor="middle">F</text><path class="c2 sw2" d="M50 130A55 55 0 0 1 50 54" marker-end="url(#ahs)"/><text class="tl" x="18" y="96" text-anchor="middle">T, α</text><text class="tl tb" x="260" y="16" text-anchor="middle">load</text><rect class="fm s-ink sw1" x="232" y="76" width="56" height="40"/><path class="c1 sw2" d="M260 76L260 34" marker-end="url(#ahs)"/><text class="tl" x="272" y="52" text-anchor="middle">F</text><path class="c1 sw2" d="M260 116L260 164" marker-end="url(#ahs)"/><text class="tl" x="278" y="154" text-anchor="middle">mg</text><path class="c3 sw2" d="M312 120L312 76" marker-end="url(#ahs)"/><text class="tl" x="324" y="100" text-anchor="middle">a</text></svg><figcaption>The winch and its load drawn as two free bodies. The same rope tension F pulls up on the load and turns the drum backwards.</figcaption></figure>
:::

:::eg A winch drum of radius 0.15 m has \(I_m = 0.80\,\mathrm{kg\,m^2}\). Its motor gives a torque of 200 N m and it lifts a 100 kg load on a light rope. Find the acceleration of the load and the tension in the rope.
**Load** (up positive): \(F - 100 \times 9.81 = 100a\) [M1]

**Drum** (lifting direction positive): \(200 - F \times 0.15 = 0.80\alpha\) [M1]

**Link:** \(\alpha = a/0.15\) [B1]

**Solve.** Put \(F = 100(9.81 + a)\) into the drum equation:
\[200 - 147.15 = \left(15 + \frac{0.80}{0.15}\right)a\] [M1]
\(a = 2.60\,\mathrm{m\,s^{-2}}\) [A1]
\(F = 100 \times (9.81 + 2.599) = 1240\,\mathrm{N}\) [A1]

**Check.** Drum: \(200 - 1240.9 \times 0.15 = 13.9\,\mathrm{N\,m}\), and \(I_m\alpha = 0.80 \times 17.33 = 13.9\,\mathrm{N\,m}\). The rope tension is well above the weight, 981 N, because the load is accelerating upwards.
:::

## Rolling

A rolling wheel both moves along and spins. Its kinetic energy is the sum of the two parts. If it rolls without slipping, \(v = \omega r\).

:::key Kinetic energy of a rolling body
\[E_k = \tfrac12 mv^2 + \tfrac12 I_m\omega^2, \qquad v = \omega r\]
Writing \(I_m = \beta mr^2\) (\(\beta = 1\) for a hoop, \(\tfrac12\) for a disc, \(\tfrac25\) for a sphere), \(E_k = \tfrac12 mv^2(1 + \beta)\).
:::

Let a hoop, a disc and a solid sphere roll from rest down the same slope, dropping a height \(h\). Gravity gives each \(mgh\), and it is shared between moving and spinning: \(mgh = \tfrac12 mv^2(1 + \beta)\), so
\[v = \sqrt{\frac{2gh}{1 + \beta}}\]
The mass and the radius cancel. For \(h = 0.50\,\mathrm{m}\), the sphere reaches \(2.65\,\mathrm{m\,s^{-1}}\), the disc \(2.56\,\mathrm{m\,s^{-1}}\) and the hoop \(2.21\,\mathrm{m\,s^{-1}}\). The sphere wins: it puts the least of its energy into spinning.

:::eg A car has four wheels, each with \(I_m = 0.90\,\mathrm{kg\,m^2}\) and radius 0.30 m. What extra mass would the car have to carry to be as hard to accelerate as it is with spinning wheels?
**Kinetic energy of the spinning** of four wheels: \(4 \times \tfrac12 I_m\omega^2\) with \(\omega = v/r\) [M1]

This equals \(\tfrac12 m_e v^2\) when \(m_e = \dfrac{4I_m}{r^2} = \dfrac{4 \times 0.90}{0.30^2} = 40\,\mathrm{kg}\) [M1] [A1]

**Check.** The wheels' own mass is counted in the car's mass already. This 40 kg is on top of it, about 2.5% for a 1600 kg car: small, but why light wheels help acceleration twice.
:::

A road or track vehicle's drivetrain is often handled this way: the \(ma\) term of [Dynamics for engineers](#eng.dynamics) is multiplied by a factor slightly above 1.

### Rolling by forces: does it slip?

Energy gives the speed, but not the friction. Draw the forces on a body rolling down a slope. Here \(\theta\) is the angle of the slope (not the angle turned), \(F_N\) is the normal force and \(F\) the friction, which acts up the slope.

**Along the slope:** \(mg\sin\theta - F = ma\).

**About the centre:** only the friction has a moment (the weight acts through the centre, and \(F_N\) points at it), so \(Fr = I_m\alpha\). With \(I_m = \beta mr^2\) and \(\alpha = a/r\), this gives \(F = \beta ma\).

:::proof Acceleration and the friction needed
Put \(F = \beta ma\) into the force equation: \(mg\sin\theta = ma(1 + \beta)\).

So \(a = g\sin\theta/(1 + \beta)\).

Then \(F = \beta ma = \dfrac{\beta mg\sin\theta}{1 + \beta}\).

At right angles to the slope nothing accelerates, so \(F_N = mg\cos\theta\).

No slipping needs \(F \le \mu F_N\), where \(\mu\) is the coefficient of friction. Divide by \(mg\cos\theta\): \(\mu \ge \dfrac{\beta\tan\theta}{1 + \beta}\).
:::

:::formula Rolling down a slope without slipping
\[a = \frac{g\sin\theta}{1 + \beta} \qquad\qquad \mu_{\min} = \frac{\beta\tan\theta}{1 + \beta}\]
Friction is needed to make the body spin, yet it does no work: the point of contact is momentarily at rest. That is why the energy method above may ignore it.
:::

:::eg A solid cylinder and a hoop are released on a 20° slope with \(\mu = 0.15\). Find which of them roll without slipping, and the time each takes to travel 1.5 m from rest.
**Cylinder** (\(\beta = \tfrac12\)): \(\mu_{\min} = \dfrac{0.5 \tan 20^\circ}{1.5} = 0.121\). This is below 0.15, so it rolls [M1] [A1]

\(a = \dfrac{9.81\sin 20^\circ}{1.5} = 2.24\,\mathrm{m\,s^{-2}}\), and \(t = \sqrt{2s/a} = 1.16\,\mathrm{s}\) [A1]

**Hoop** (\(\beta = 1\)): \(\mu_{\min} = \tfrac12\tan 20^\circ = 0.182\). This is above 0.15, so it **slips** [A1]

Slipping, friction is at its greatest, \(\mu F_N\), and the hoop's centre moves like a sliding block: \(a = g(\sin 20^\circ - 0.15\cos 20^\circ) = 1.97\,\mathrm{m\,s^{-2}}\), so \(t = 1.23\,\mathrm{s}\) [M1] [A1]

**Check.** Without slipping the hoop would have had \(a = 9.81 \sin 20^\circ/2 = 1.68\,\mathrm{m\,s^{-2}}\). Slipping, it gets less friction than rolling needs, so it moves faster along and spins too slowly.
:::

## Angular momentum and clutches

:::def Angular momentum
The product \(I_m\omega\) of a body's moment of inertia about an axis and its angular velocity about that axis. Unit: \(\mathrm{kg\,m^2\,s^{-1}}\).
:::

:::key Angular impulse and conservation
A torque acting for a time changes the angular momentum: \(T\,\Delta t = \Delta(I_m\omega)\).
If no external torque acts about an axis, the total angular momentum about it stays the same.
:::

A spinning skater shows it. Pulling in the arms makes \(I_m\) smaller, so \(\omega\) must rise.

:::eg A skater has \(I_m = 3.6\,\mathrm{kg\,m^2}\) with arms out, spinning at 1.8 rev/s. With arms in, \(I_m = 1.2\,\mathrm{kg\,m^2}\). Find the new spin rate and the change in kinetic energy.
**Conservation:** \(3.6 \times 1.8 = 1.2 f\), so \(f = 5.4\,\mathrm{rev\,s^{-1}}\) [M1] [A1]

**Kinetic energy before:** \(\tfrac12 \times 3.6 \times (2\pi \times 1.8)^2 = 230\,\mathrm{J}\) [M1]

**After:** \(\tfrac12 \times 1.2 \times (2\pi \times 5.4)^2 = 691\,\mathrm{J}\) [A1]

**Check.** The energy trebles. It comes from the work the skater's muscles do in pulling the arms inwards against the "outward pull" of the circular motion. Angular momentum is conserved; kinetic energy is not.
:::

A **clutch** is a pair of friction faces that connects a spinning shaft to a stationary one. They slip at first, then grip, and end up turning together. The friction torques on the two faces are equal and opposite, so they are internal to the pair.

:::eg An engine side of a clutch has \(I_m = 0.25\,\mathrm{kg\,m^2}\) and turns at 2000 rev/min. It is engaged with a gearbox side of \(I_m = 0.10\,\mathrm{kg\,m^2}\), initially at rest. No other torques act. Find the common speed and the energy lost. If the clutch transmits 60 N m while slipping, how long does engagement take?
**Conservation:** \(0.25 \times 209.4 = (0.25 + 0.10)\,\omega\) [M1]
\(\omega = 149.6\,\mathrm{rad\,s^{-1}}\), which is 1430 rev/min [A1]

**Energy before:** \(\tfrac12 \times 0.25 \times 209.4^2 = 5480\,\mathrm{J}\) [M1]

**After:** \(\tfrac12 \times 0.35 \times 149.6^2 = 3920\,\mathrm{J}\)

**Lost as heat:** 1570 J [A1]

**Time.** The 60 N m gives the gearbox side its angular momentum: \(60t = 0.10 \times 149.6\) [M1]
\(t = 0.25\,\mathrm{s}\) [A1]

**Check.** The fraction lost is \(0.10/0.35 = 29\%\) of the starting energy, whatever the clutch torque. A gentler clutch takes longer but loses the same energy. That heat is why clutches wear.
:::

## Flywheels

Some torques are uneven. A single-cylinder engine pushes hard once every two revolutions and coasts the rest of the time. A punch press does almost all its work in a short part of each cycle. Without help, the speed would surge and sag.

:::def Flywheel
A heavy wheel, usually on the main shaft, with a large moment of inertia. It takes in energy when the driving torque exceeds the load torque and gives it back when it falls short, so the speed changes only a little.
:::

A **turning-moment diagram** plots the torque on a shaft against the angle turned. Work is \(\int T\,\mathrm d\theta\), so **area is energy**. For an engine the angle is the **crank angle**: the crank is the offset arm on the shaft that the piston pushes round.

:::html
<figure class="fig small"><svg viewBox="0 0 340 254" role="img" aria-label="Torque against crank angle over one revolution. The engine torque is a wave between minus 40 and 200 newton metres around a steady load of 80 newton metres. Areas above the load line are 120 joules each and speed the shaft up; areas below are 120 joules each and slow it down."><path class="f1" d="M46 122L48.2 112.6L50.5 103.3L52.8 94.2L55 85.4L57.2 77L59.5 69.1L61.8 61.8L64 55.1L66.2 49.2L68.5 44.1L70.8 39.8L73 36.4L75.2 34L77.5 32.5L79.8 32L82 32.5L84.2 34L86.5 36.4L88.8 39.8L91 44.1L93.2 49.2L95.5 55.1L97.8 61.8L100 69.1L102.2 77L104.5 85.4L106.8 94.2L109 103.3L111.2 112.6L113.5 122Z"/><path class="f2" d="M113.5 122L115.8 131.4L118 140.7L120.2 149.8L122.5 158.6L124.8 167L127 174.9L129.2 182.2L131.5 188.9L133.8 194.8L136 199.9L138.2 204.2L140.5 207.6L142.8 210L145 211.5L147.2 212L149.5 211.5L151.8 210L154 207.6L156.2 204.2L158.5 199.9L160.8 194.8L163 188.9L165.2 182.2L167.5 174.9L169.8 167L172 158.6L174.2 149.8L176.5 140.7L178.8 131.4L181 122Z"/><path class="f1" d="M181 122L183.2 112.6L185.5 103.3L187.8 94.2L190 85.4L192.2 77L194.5 69.1L196.8 61.8L199 55.1L201.2 49.2L203.5 44.1L205.8 39.8L208 36.4L210.2 34L212.5 32.5L214.8 32L217 32.5L219.2 34L221.5 36.4L223.8 39.8L226 44.1L228.2 49.2L230.5 55.1L232.8 61.8L235 69.1L237.2 77L239.5 85.4L241.8 94.2L244 103.3L246.2 112.6L248.5 122Z"/><path class="f2" d="M248.5 122L250.8 131.4L253 140.7L255.2 149.8L257.5 158.6L259.8 167L262 174.9L264.2 182.2L266.5 188.9L268.8 194.8L271 199.9L273.2 204.2L275.5 207.6L277.8 210L280 211.5L282.2 212L284.5 211.5L286.8 210L289 207.6L291.2 204.2L293.5 199.9L295.8 194.8L298 188.9L300.2 182.2L302.5 174.9L304.8 167L307 158.6L309.2 149.8L311.5 140.7L313.8 131.4L316 122Z"/><path class="c1 sw2" d="M46 122L48.2 112.6L50.5 103.3L52.8 94.2L55 85.4L57.2 77L59.5 69.1L61.8 61.8L64 55.1L66.2 49.2L68.5 44.1L70.8 39.8L73 36.4L75.2 34L77.5 32.5L79.8 32L82 32.5L84.2 34L86.5 36.4L88.8 39.8L91 44.1L93.2 49.2L95.5 55.1L97.8 61.8L100 69.1L102.2 77L104.5 85.4L106.8 94.2L109 103.3L111.2 112.6L113.5 122L115.8 131.4L118 140.7L120.2 149.8L122.5 158.6L124.8 167L127 174.9L129.2 182.2L131.5 188.9L133.8 194.8L136 199.9L138.2 204.2L140.5 207.6L142.8 210L145 211.5L147.2 212L149.5 211.5L151.8 210L154 207.6L156.2 204.2L158.5 199.9L160.8 194.8L163 188.9L165.2 182.2L167.5 174.9L169.8 167L172 158.6L174.2 149.8L176.5 140.7L178.8 131.4L181 122L183.2 112.6L185.5 103.3L187.8 94.2L190 85.4L192.2 77L194.5 69.1L196.8 61.8L199 55.1L201.2 49.2L203.5 44.1L205.8 39.8L208 36.4L210.2 34L212.5 32.5L214.8 32L217 32.5L219.2 34L221.5 36.4L223.8 39.8L226 44.1L228.2 49.2L230.5 55.1L232.8 61.8L235 69.1L237.2 77L239.5 85.4L241.8 94.2L244 103.3L246.2 112.6L248.5 122L250.8 131.4L253 140.7L255.2 149.8L257.5 158.6L259.8 167L262 174.9L264.2 182.2L266.5 188.9L268.8 194.8L271 199.9L273.2 204.2L275.5 207.6L277.8 210L280 211.5L282.2 212L284.5 211.5L286.8 210L289 207.6L291.2 204.2L293.5 199.9L295.8 194.8L298 188.9L300.2 182.2L302.5 174.9L304.8 167L307 158.6L309.2 149.8L311.5 140.7L313.8 131.4L316 122"/><path class="c2 sw2 dash" d="M46 122L316 122"/><path class="ax" d="M46 182L324 182"/><path class="ax" d="M46 228L46 20"/><text class="ts" x="38" y="186" text-anchor="end">0</text><text class="ts" x="38" y="126" text-anchor="end">80</text><text class="ts" x="38" y="36" text-anchor="end">200</text><text class="tl" x="4" y="12">T / N m</text><text class="tl" x="89.5" y="22" text-anchor="middle">speeds up</text><text class="tl" x="214.8" y="20" text-anchor="middle">speeds up</text><text class="tl" x="147.2" y="232" text-anchor="middle">slows</text><text class="tl" x="282.2" y="232" text-anchor="middle">slows</text><text class="tl halo" x="79.8" y="101" text-anchor="middle">+120 J</text><text class="tl halo" x="147.2" y="143" text-anchor="middle">−120 J</text><text class="tl" x="324" y="113" text-anchor="end">load</text><text class="ts" x="46" y="248" text-anchor="middle">0°</text><text class="ts" x="113.5" y="248" text-anchor="middle">90°</text><text class="ts" x="181" y="248" text-anchor="middle">180°</text><text class="ts" x="248.5" y="248" text-anchor="middle">270°</text><text class="ts" x="316" y="248" text-anchor="middle">360°</text><text class="tl" x="335" y="186" text-anchor="end">θ</text></svg><figcaption>Turning-moment diagram of an engine whose torque is 80(1 + 1.5 sin 2θ) N m, driving a steady 80 N m load. Area above the load line speeds the shaft up; area below slows it down.</figcaption></figure>
:::

Over a whole cycle at steady running, the areas above and below the load line are equal: the engine gives exactly as much as the load takes. Within the cycle they differ, and the speed rises through each area above the line and falls through each area below it.

:::def Fluctuation of energy, \(\Delta E\)
The difference between the greatest and least energy stored in the rotating parts during a cycle. It is found from the areas of the turning-moment diagram.
:::

:::def Coefficient of speed fluctuation, \(C_s\)
\(C_s = \dfrac{\omega_{\max} - \omega_{\min}}{\omega_{\text{mean}}}\), where \(\omega_{\text{mean}} = \tfrac12(\omega_{\max} + \omega_{\min})\). A small value means smooth running.
:::

:::formula Flywheel size
\[\Delta E = I_m\,\omega_{\text{mean}}^2\,C_s\]
\(\Delta E\) fluctuation of energy (J), \(I_m\) total moment of inertia on the shaft (\(\mathrm{kg\,m^2}\)), \(\omega_{\text{mean}}\) mean angular speed (\(\mathrm{rad\,s^{-1}}\)). Smoother running needs a bigger flywheel; higher speed needs a much smaller one.
:::

:::proof examinable Why \(\Delta E = I_m\omega_{\text{mean}}^2 C_s\)
The energy stored is greatest at \(\omega_{\max}\) and least at \(\omega_{\min}\):
\[\Delta E = \tfrac12 I_m(\omega_{\max}^2 - \omega_{\min}^2)\]

Factorise the difference of two squares:
\[\Delta E = I_m \times \tfrac12(\omega_{\max} + \omega_{\min}) \times (\omega_{\max} - \omega_{\min})\]

The first bracket with its half is \(\omega_{\text{mean}}\). The second is \(C_s\,\omega_{\text{mean}}\).

So \(\Delta E = I_m\,\omega_{\text{mean}}^2\,C_s\), with no approximation.
:::

:::eg The engine in the diagram above runs at a mean speed of 600 rev/min. The speed may vary by no more than \(C_s = 0.020\). Find the moment of inertia needed.
**Fluctuation:** each area is 120 J and they alternate, so the energy swings between a lowest and a highest value 120 J apart: \(\Delta E = 120\,\mathrm{J}\) [B1]

**Speed:** \(\omega = 2\pi \times 600/60 = 62.83\,\mathrm{rad\,s^{-1}}\) [B1]

**Inertia:** \(I_m = \dfrac{\Delta E}{\omega^2 C_s} = \dfrac{120}{62.83^2 \times 0.020}\) [M1]
\(I_m = 1.52\,\mathrm{kg\,m^2}\) [A1]

**Check.** Speeds: \(600 \times (1 \pm 0.010)\), so 594 to 606 rev/min. A ripple of 12 rev/min, which a generator or pump would not notice.
:::

Try it with the widget. It shows the same kind of engine: the torque diagram on top, the speed below, and a wheel turning at a speed that follows the graph. Start with the defaults. Double \(I_m\) and watch the speed ripple. Then double the mean speed. Last, change the load to a press, which takes its energy in one short burst each revolution.

:::html
<div class="widget" data-w="eng-flywheel" data-i="2" data-speed="600" data-load="constant"></div>
:::

With \(I_m = 2\) and 600 rev/min, \(\Delta E\) is 150 J and the speed varies by 11.4 rev/min. Doubling \(I_m\) halves the ripple. Doubling the speed instead cuts \(C_s\) to a quarter, so the ripple in rev/min halves. The press load needs \(\Delta E\) of about 420 J, nearly three times as much, because it demands its energy all at once.

:::eg A punch press does 3000 J of work in one stroke per revolution, at 120 rev/min. The work is done while the crank turns through 60°. A motor drives it with a steady torque. The speed fluctuation must be at most 0.10. Find the motor power, the flywheel inertia, and the mass of a thin steel rim of radius 0.60 m that would supply it.
**Motor.** It supplies 3000 J per revolution, at 2 revolutions per second: \(P = 6.0\,\mathrm{kW}\) [B1]. Its torque is \(T = \dfrac{3000}{2\pi} = 477\,\mathrm{N\,m}\).

**Fluctuation.** During the 60° of the punch the motor supplies only one sixth of 3000 J, which is 500 J. The flywheel gives the other 2500 J: \(\Delta E = 2500\,\mathrm{J}\) [M1] [A1]

**Inertia:** \(\omega = 2\pi \times 120/60 = 12.57\,\mathrm{rad\,s^{-1}}\), so
\[I_m = \frac{2500}{12.57^2 \times 0.10} = 158\,\mathrm{kg\,m^2}\] [M1] [A1]

**Rim mass:** \(m = \dfrac{I_m}{r^2} = \dfrac{158.3}{0.60^2} = 440\,\mathrm{kg}\) [A1]

**Check and decide.** Without a flywheel the motor would have to give 3000 J in the \(\tfrac1{12}\) s of the punch, which is 36 kW. With one, a 6 kW motor is enough. The rim moves at only \(7.5\,\mathrm{m\,s^{-1}}\), well within what steel can bear, and the speed stays between 114 and 126 rev/min.
:::

### Storing energy

A flywheel is also a way of storing energy for later, like a battery that charges and discharges in seconds. The energy grows with \(\omega^2\), so speed is worth more than mass, until the rim stress limits it.

:::eg A city bus carries a steel flywheel of mass 1500 kg and radius 0.80 m, a solid disc. It is spun to 3000 rev/min and may run down to 1500 rev/min. The drive is 80% efficient and the resistance to motion is 1500 N. How far can the bus travel between charges?
**Inertia:** \(I_m = \tfrac12 \times 1500 \times 0.80^2 = 480\,\mathrm{kg\,m^2}\) [B1]

**Speeds:** \(\omega_1 = 314.2\) and \(\omega_2 = 157.1\,\mathrm{rad\,s^{-1}}\) [B1]

**Energy released:** \(\tfrac12 \times 480 \times (314.2^2 - 157.1^2) = 17.8\,\mathrm{MJ}\) [M1] [A1]

**Distance:** \(d = \dfrac{0.80 \times 17.77 \times 10^6}{1500} = 9.47\,\mathrm{km}\) [M1] [A1]

**Check.** Running to half speed uses three quarters of the energy stored, because \(E \propto \omega^2\). The range is short, so such a bus suits a route with a charger at each end.
:::

How fast may a rim go? Every piece of it moves in a circle, so the rest of the rim must pull it inwards. That pull is a tensile stress running round the rim, the **hoop stress**.

:::formula Hoop stress of a thin spinning rim
\[\sigma = \rho v^2\]
\(\rho\) is the density and \(v = \omega r\) the rim speed. The radius and the thickness do not appear: only the material and the rim speed matter.
:::

:::proof Why \(\sigma = \rho v^2\)
Cut a thin rim of radius \(r\) and cross-section area \(A\) along a diameter, and look at one half.

A short piece covering an angle \(\mathrm d\phi\) has mass \(\rho A r\,\mathrm d\phi\) and acceleration \(\omega^2 r\) towards the axis.

So it needs an inward force \(\rho A r^2\omega^2\,\mathrm d\phi\).

Add over the half rim. By symmetry only the parts at right angles to the cut survive, so each force is multiplied by \(\sin\phi\):
\[\int_0^{\pi}\rho A r^2\omega^2\sin\phi\,\mathrm d\phi = 2\rho A r^2\omega^2\]

The only forces on the half rim that can supply this are the pulls on its two cut ends, each \(\sigma A\), both at right angles to the cut.

So \(2\sigma A = 2\rho A r^2\omega^2\), which gives \(\sigma = \rho r^2\omega^2 = \rho v^2\).
:::

The punch press rim above moves at only 7.5 m s⁻¹, so its hoop stress is \(7850 \times 7.5^2 = 0.44\,\mathrm{MPa}\), a tiny load for steel. A fast store of energy is another matter. The kinetic energy of a thin rim is \(\tfrac12 mv^2\), so each kilogram holds \(\tfrac12 v^2 = \sigma/(2\rho)\). The best rim material has a **high allowable stress and a low density**.

:::eg A thin flywheel rim of radius 0.50 m is to store energy for a machine. Compare structural steel (\(\rho = 7850\,\mathrm{kg\,m^{-3}}\), allowable stress 200 MPa) with a carbon-fibre composite wound round the rim (\(\rho = 1550\,\mathrm{kg\,m^{-3}}\), allowable stress 300 MPa). Find the greatest speed, the energy per kilogram, and the rim mass needed to store 3.6 MJ (1 kWh).
**Steel:** \(v = \sqrt{\sigma/\rho} = \sqrt{200 \times 10^6/7850} = 160\,\mathrm{m\,s^{-1}}\) [M1] [A1]

\(\omega = v/r = 319\,\mathrm{rad\,s^{-1}}\), which is 3050 rev/min. Energy per kilogram \(= \tfrac12 v^2 = 12.7\,\mathrm{kJ\,kg^{-1}}\) [A1]

**Composite:** \(v = \sqrt{300 \times 10^6/1550} = 440\,\mathrm{m\,s^{-1}}\), which is 8400 rev/min, and \(96.8\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**Mass for 3.6 MJ:** steel \(3.6 \times 10^6/12\,740 = 283\,\mathrm{kg}\); composite \(3.6 \times 10^6/96\,770 = 37\,\mathrm{kg}\) [B1]

**Decision.** For a flywheel on a vehicle, choose the composite: it is about 7.6 times lighter for the same energy. It needs better bearings for the higher speed and a strong case in case it bursts. For a stationary press that stores little energy at low speed, mass hardly matters and cheap steel is the sensible choice. [B1]
:::

A solid disc, like the bus flywheel, is less highly stressed than a thin rim at the same rim speed, because material nearer the centre holds some of the load: its greatest stress is about \(0.41\rho v^2\), at the centre.

:::story The buses that ran on a flywheel
In the 1950s the Swiss firm Oerlikon built the **Gyrobus**, a bus powered by a large spinning flywheel. At charging points an electric motor spun it up to as much as 3000 rev/min, which took between 30 seconds and 3 minutes. On the road the same machine worked as a generator, supplying the motor that drove the wheels. Gyrobuses carried passengers in Yverdon-les-Bains, Switzerland, from 1953 to 1960.
:::

## Motors, gears and reflected inertia

A motor spins fast and gives little torque. Most loads want the opposite. A gearbox swaps speed for torque. It also changes how much of the load's inertia the motor feels.

:::def Gear ratio, \(n\)
For a speed-reducing gearbox, the motor speed divided by the load speed: \(n = \omega_m/\omega_L\). The load torque is \(n\eta\) times the motor torque, where \(\eta\) is the efficiency.
:::

:::key Reflected inertia
\[I_{\text{eq}} = I_{\text{motor}} + \frac{I_{\text{load}}}{n^2}\]
The load's inertia, as the motor feels it, is divided by the **square** of the gear ratio.
:::

:::proof Why the square of the ratio
Write the kinetic energy of both sides with \(\omega_L = \omega_m/n\):
\[E_k = \tfrac12 I_{\text{motor}}\omega_m^2 + \tfrac12 I_{\text{load}}\left(\frac{\omega_m}{n}\right)^2\]

Factor out \(\tfrac12\omega_m^2\):
\[E_k = \tfrac12\left(I_{\text{motor}} + \frac{I_{\text{load}}}{n^2}\right)\omega_m^2\]

The bracket is the single inertia on the motor shaft that stores the same energy.
:::

:::eg A turntable with \(I_m = 0.50\,\mathrm{kg\,m^2}\) must accelerate at \(10\,\mathrm{rad\,s^{-2}}\). It is driven by a servo motor whose rotor has \(I_m = 2.0 \times 10^{-4}\,\mathrm{kg\,m^2}\) through a 50 : 1 gearbox. Find the motor torque, first with a perfect gearbox, then with 80% efficiency.
**Motor acceleration:** \(\alpha_m = 50 \times 10 = 500\,\mathrm{rad\,s^{-2}}\) [B1]

**Perfect gearbox:** \(I_{\text{eq}} = 2.0 \times 10^{-4} + \dfrac{0.50}{2500} = 4.0 \times 10^{-4}\,\mathrm{kg\,m^2}\) [M1]
\(T = 4.0 \times 10^{-4} \times 500 = 0.20\,\mathrm{N\,m}\) [A1]

**At 80%:** the motor spins itself with \(2.0 \times 10^{-4} \times 500 = 0.10\,\mathrm{N\,m}\), and drives the load with
\[\frac{I_L\alpha_L}{n\eta} = \frac{0.50 \times 10}{50 \times 0.80} = 0.125\,\mathrm{N\,m}\] [M1]
Total \(0.225\,\mathrm{N\,m}\) [A1]

**Check.** The load is 2500 times heavier to spin than the motor, yet after the gearbox they weigh the same. With a perfect gearbox, half the torque goes into spinning the motor's own rotor.
:::

Most loads also resist steadily: friction, a weight to hold, or a tool cutting. That load torque is not an inertia. It reaches the motor divided by \(n\), not by \(n^2\), and by the efficiency.

:::formula Motor torque with a steady load
\[T_m = I_{\text{motor}}\,n\alpha_L + \frac{I_L\alpha_L + T_L}{n\eta}\]
\(I_L\) and \(\alpha_L\) are the load's inertia and angular acceleration, \(T_L\) its steady torque, \(n\) the gear ratio and \(\eta\) the gearbox efficiency. At a steady speed only \(T_L/(n\eta)\) is left.
:::

:::eg A rotary feeder has a load inertia of 1.2 kg m² and resists with a steady 15 N m. It must accelerate at 12 rad s⁻² and reach 120 rev/min. The motor has a rotor inertia of \(5.0 \times 10^{-4}\,\mathrm{kg\,m^2}\), a top speed of 3000 rev/min and can give 2.5 N m. Gearboxes of 20 : 1 and 40 : 1 are offered, both 85% efficient. Choose one.
**Motor speed at the greatest load speed:** 20 : 1 needs \(20 \times 120 = 2400\,\mathrm{rev/min}\); 40 : 1 needs 4800 rev/min [M1] [A1]

**Load side:** \(I_L\alpha_L + T_L = 1.2 \times 12 + 15 = 29.4\,\mathrm{N\,m}\) [B1]

**20 : 1:** \(T_m = 5.0 \times 10^{-4} \times 20 \times 12 + \dfrac{29.4}{20 \times 0.85} = 0.12 + 1.73 = 1.85\,\mathrm{N\,m}\) [M1] [A1]

**40 : 1:** \(T_m = 5.0 \times 10^{-4} \times 40 \times 12 + \dfrac{29.4}{40 \times 0.85} = 0.24 + 0.86 = 1.10\,\mathrm{N\,m}\) [A1]

**Decision.** 40 : 1 asks for less torque, but the motor cannot turn at 4800 rev/min, so the load would never reach its speed. Choose **20 : 1**: 1.85 N m is within the 2.5 N m available, and 2400 rev/min is within 3000. At steady speed the motor gives only \(15/(20 \times 0.85) = 0.88\,\mathrm{N\,m}\). [B1]
:::

The choice of ratio matters. With a low ratio the load dominates; with a high ratio the motor wastes torque spinning itself very fast.

:::plot Motor torque needed against gear ratio for the turntable (perfect gearbox). The lowest point is at 50 : 1, where the reflected load inertia equals the motor's.
--f "0.002*x+5/x+0*sqrt(x-5)" --x 0 215 --y 0 1.3 --pt "50,0.2,50 : 1 needs 0.20 N m@se" --pt "10,0.52,10 : 1@e" --pt "200,0.425,200 : 1@nw" --xlabel "gear ratio n" --ylabel "motor torque / N m" --alt "A curve of motor torque against gear ratio. It falls steeply from 1.0 newton metres at 5 to 1 down to a minimum of 0.20 newton metres at 50 to 1, then rises gently to 0.43 newton metres at 200 to 1."
:::

:::key Inertia matching
For pure acceleration with a perfect gearbox, the motor torque is least when \(I_{\text{load}}/n^2 = I_{\text{motor}}\), so \(n = \sqrt{I_{\text{load}}/I_{\text{motor}}}\). The reason: for a load acceleration \(\alpha_L\) the motor torque is \(\alpha_L(nI_{\text{motor}} + I_{\text{load}}/n)\), and it is least where its derivative with respect to \(n\), \(\alpha_L(I_{\text{motor}} - I_{\text{load}}/n^2)\), is zero (shown in full in the first Stretch problem below). Real designs also check the motor's top speed and the steady torque the load needs.
:::

## Balancing

Put a mass \(m\) at radius \(r\) on a spinning disc. The disc must pull it inwards with the centripetal force \(mr\omega^2\) to keep it going round. So the mass pulls the shaft outwards with the same force, and that pull turns with the shaft. The bearings feel it as vibration.

:::def Static balance
A rotor is in static balance when its centre of mass lies on the axis of rotation, so that \(\sum mr = 0\) as vectors. It then has no tendency to roll to one position, and no net rotating force.
:::

A small mass has a big effect at speed. A 10 g piece of mud at 0.15 m on a wheel at 3000 rev/min gives
\[F = mr\omega^2 = 0.010 \times 0.15 \times 314.2^2 = 148\,\mathrm{N}\]
That is 15 times the weight of a 1 kg bag of sugar, hammering round 50 times a second.

:::key Balancing masses in one plane
Treat each mass as a vector of size \(m r\) pointing from the axis to the mass. The rotor is balanced when
\[\sum mr = 0 \quad\text{(as vectors)}\]
The \(\omega^2\) cancels, so a rotor balanced at one speed is balanced at all speeds. Add the vectors head to tail; the balance mass closes the polygon.
:::

:::eg A disc carries a 40 g mass at radius 0.12 m and angle 0°, and a 30 g mass at radius 0.12 m and angle 90°. A third mass is to be added at radius 0.15 m. Find its size and angle, and the force it removes at 3000 rev/min.
**\(mr\) values:** \(40 \times 0.12 = 4.8\) and \(30 \times 0.12 = 3.6\,\mathrm{g\,m}\), at right angles [B1]

**Resultant:** \(\sqrt{4.8^2 + 3.6^2} = 6.0\,\mathrm{g\,m}\), at \(\tan^{-1}(3.6/4.8) = 36.9^\circ\) [M1] [A1]

**Balance mass** must give 6.0 g m the other way: \(m = 6.0/0.15 = 40\,\mathrm{g}\) at \(36.9^\circ + 180^\circ = 216.9^\circ\) [M1] [A1]

**Force removed:** \(6.0 \times 10^{-3} \times 314.2^2 = 592\,\mathrm{N}\) [A1]
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Left: a rotor seen along its axis with 40 grams at 0 degrees and 30 grams at 90 degrees, both at 120 millimetres, and a balance mass at 217 degrees and 150 millimetres. Right: the vectors m r of 4.8, 3.6 and 6.0 gram metres form a closed right-angled triangle."><circle class="fm s-ink sw1" cx="84" cy="98" r="68"/><circle class="fi" cx="84" cy="98" r="3"/><path class="ln thin" d="M84 98L132 98"/><circle class="f2 s-ink sw1" cx="132" cy="98" r="6"/><text class="tl halo" x="132" y="85" text-anchor="middle">40 g</text><path class="ln thin" d="M84 98L84 50"/><circle class="f2 s-ink sw1" cx="84" cy="50" r="6"/><text class="tl halo" x="110" y="54" text-anchor="middle">30 g</text><path class="ln thin" d="M84 98L36 134"/><circle class="f2 s-ink sw1" cx="36" cy="134" r="6"/><text class="tl halo" x="52" y="146" text-anchor="middle">?</text><text class="tl tb" x="84" y="192" text-anchor="middle">rotor</text><path class="c1 sw2" d="M208 138L289.6 138" marker-end="url(#ahs)"/><path class="c2 sw2" d="M289.6 138L289.6 76.8" marker-end="url(#ahs)"/><path class="c3 sw2" d="M289.6 76.8L208 138" marker-end="url(#ahs)"/><text class="tl" x="248.8" y="156" text-anchor="middle">4.8</text><text class="tl" x="297.6" y="111.4">3.6</text><text class="tl" x="228" y="98" text-anchor="middle">6.0</text><text class="tl tb" x="252" y="192" text-anchor="middle">mr / g m</text></svg><figcaption>Two out-of-balance masses and the mass that balances them. Added head to tail, the three mr vectors form a closed triangle.</figcaption></figure>
:::

When the masses are not at right angles, use components.

:::eg A car wheel is out of balance as if it had 25 g at radius 0.20 m at 30°, and 15 g at radius 0.18 m at 150°. Find the single mass to fix on the rim (radius 0.20 m) and the force it removes at 900 rev/min.
**\(mr\):** 5.0 g m at 30° and 2.7 g m at 150° [B1]

**Components:** \(x = 5.0\cos 30^\circ + 2.7\cos 150^\circ = 1.99\,\mathrm{g\,m}\) [M1]
\(y = 5.0\sin 30^\circ + 2.7\sin 150^\circ = 3.85\,\mathrm{g\,m}\) [M1]

**Resultant:** \(\sqrt{1.992^2 + 3.85^2} = 4.33\,\mathrm{g\,m}\) at \(\tan^{-1}(3.85/1.992) = 62.6^\circ\) [A1]

**Correction:** \(m = 4.335/0.20 = 21.7\,\mathrm{g}\) at \(62.6^\circ + 180^\circ = 242.6^\circ\) [A1]

**Force removed:** \(\omega = 94.25\,\mathrm{rad\,s^{-1}}\), so \(F = 4.335 \times 10^{-3} \times 94.25^2 = 38.5\,\mathrm{N}\) [A1]
:::

A balance weight clipped to a car's wheel rim does exactly this. A garage machine spins the wheel, measures the force on its bearings and tells the fitter how much weight to add and where.

:::board AQA Physics, Engineering Physics option
AQA writes the moment of inertia as \(I\). This course writes \(I_m\), to keep it apart from the second moment of area in bending.
:::

## Spot the error

:::eg Spot the error: a solid disc of mass 4.0 kg and diameter 0.50 m is driven from rest by a torque of 2.0 N m. Find the time to reach 600 rev/min.
A student wrote this answer.

Line 1: \(I_m = \tfrac12 \times 4.0 \times 0.50^2 = 0.50\,\mathrm{kg\,m^2}\)
Line 2: \(\alpha = T/I_m = 2.0/0.50 = 4.0\,\mathrm{rad\,s^{-2}}\)
Line 3: \(\omega = 2\pi \times 600/60 = 62.8\), so \(t = 62.8/4.0 = 15.7\,\mathrm{s}\)

**Line 1 is wrong: 0.50 m is the diameter; the radius is 0.25 m.** The formula is right, so the line still earns its method mark [M1]. Lines 2 and 3 use the method correctly, so each keeps its method mark, but the values are wrong: line 2 [M1] [A0], line 3 [M1] [A0].

Correct working: \(I_m = \tfrac12 \times 4.0 \times 0.25^2 = 0.125\,\mathrm{kg\,m^2}\) [M1]
\(\alpha = 2.0/0.125 = 16\,\mathrm{rad\,s^{-2}}\) [M1] [A1]
\(t = 62.8/16 = 3.93\,\mathrm{s}\) [M1] [A1]

Check: the wrong answer is exactly four times too long, because \(I_m\) depends on the radius squared. When an answer is out by 4, look for a diameter used as a radius.
:::

## Practice

:::try Practice
Q: A fan turning at 720 rev/min is switched off and stops after 12 s with constant deceleration. Find the angular deceleration and the number of revolutions.
A: \(\omega_0 = 75.4\,\mathrm{rad\,s^{-1}}\), so \(\alpha = 75.4/12 = 6.28\,\mathrm{rad\,s^{-2}}\). The average speed is 360 rev/min, so it makes \(360 \times 12/60 = 72\) revolutions.
Q: A solid disc of mass 6.0 kg and radius 0.20 m has a torque of 3.0 N m on it and no friction. Find its angular acceleration.
A: \(I_m = \tfrac12 \times 6.0 \times 0.20^2 = 0.12\,\mathrm{kg\,m^2}\), so \(\alpha = 3.0/0.12 = 25\,\mathrm{rad\,s^{-2}}\).
Q: A thin rod of mass 3.0 kg and length 1.2 m swings about one end. Find its moment of inertia there, and about its centre.
A: \(\tfrac13 \times 3.0 \times 1.2^2 = 1.44\,\mathrm{kg\,m^2}\); about the centre \(\tfrac1{12} \times 3.0 \times 1.2^2 = 0.36\,\mathrm{kg\,m^2}\). The difference, 1.08, is \(md^2 = 3.0 \times 0.60^2\).
Q: A flywheel with \(I_m = 5.0\,\mathrm{kg\,m^2}\) turns at 1500 rev/min. How much energy does it store?
A: \(\omega = 157.1\,\mathrm{rad\,s^{-1}}\), so \(E = \tfrac12 \times 5.0 \times 157.1^2 = 61.7\,\mathrm{kJ}\).
Q: An engine gives a torque of 40 N m at 3000 rev/min. Find its power.
A: \(P = T\omega = 40 \times 314.2 = 12.6\,\mathrm{kW}\).
Q: A disc with \(I_m = 0.40\,\mathrm{kg\,m^2}\) turning at \(90\,\mathrm{rad\,s^{-1}}\) is dropped onto a stationary disc with \(I_m = 0.20\,\mathrm{kg\,m^2}\) on the same axis. Find the common speed and the energy lost.
A: \(0.40 \times 90 = 0.60\,\omega\), so \(\omega = 60\,\mathrm{rad\,s^{-1}}\). Energy falls from 1620 J to 1080 J: 540 J lost.
Q: A load with \(I_m = 2.0\,\mathrm{kg\,m^2}\) is driven through a 10 : 1 gearbox. Find the inertia it adds at the motor shaft.
A: \(2.0/10^2 = 0.020\,\mathrm{kg\,m^2}\).
Q: A 50 g mass is at radius 0.10 m on a rotor. Where, and how large, is a balance mass at radius 0.25 m?
A: \(mr = 50 \times 0.10 = 5.0\,\mathrm{g\,m}\), so \(m = 5.0/0.25 = 20\,\mathrm{g}\), directly opposite.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ (#eng.torsion) A motor delivers 1.5 kW at 1440 rev/min. Calculate its torque.
A: \(\omega = 2\pi \times 1440/60\) [M1]
\(= 150.8\,\mathrm{rad\,s^{-1}}\) [A1]
\(T = P/\omega = 1500/150.8 = 9.95\,\mathrm{N\,m}\) [A1]
Q: [5 marks] ★★ A solid steel disc of mass 50 kg and radius 0.25 m is coasting. It slows from 900 rev/min to rest in 150 s. Calculate the friction torque and the number of revolutions it makes while stopping.
H: Find \(I_m\) and \(\omega\), then the angular deceleration from the time.
H: For the revolutions, use the average speed.
A: \(I_m = \tfrac12 \times 50 \times 0.25^2 = 1.56\,\mathrm{kg\,m^2}\) [B1]
\(\omega = 94.25\,\mathrm{rad\,s^{-1}}\) and \(\alpha = 94.25/150 = 0.628\,\mathrm{rad\,s^{-2}}\) [M1]
\(T = I_m\alpha = 0.982\,\mathrm{N\,m}\) [A1]
Average speed 450 rev/min for 2.5 min [M1]
\(= 1125\) revolutions [A1]
Q: [5 marks] ★★ (#eng.rotation) A thin hollow tube and a solid cylinder roll from rest down a slope, losing 1.5 m of height. Calculate the speed of each at the bottom and explain the difference.
H: A thin tube is a hoop, \(\beta = 1\). A solid cylinder is a disc, \(\beta = \tfrac12\).
H: \(mgh\) becomes translational plus rotational kinetic energy.
A: \(mgh = \tfrac12 mv^2(1 + \beta)\) [M1]
Tube: \(v = \sqrt{9.81 \times 1.5} = 3.84\,\mathrm{m\,s^{-1}}\) [A1]
Cylinder: \(v = \sqrt{\tfrac43 \times 9.81 \times 1.5} = 4.43\,\mathrm{m\,s^{-1}}\) [A1]
The tube has all its mass at the rim, so more of the energy goes into spinning [B1]
and less into forward motion, whatever the masses and radii [B1]
Q: [4 marks] ★★ A winding drum with \(I_m = 0.80\,\mathrm{kg\,m^2}\) is driven by a motor with a rotor of \(I_m = 5.0 \times 10^{-4}\,\mathrm{kg\,m^2}\) through a 20 : 1 gearbox. Calculate the motor torque needed to give the drum \(15\,\mathrm{rad\,s^{-2}}\), ignoring losses.
H: Reflect the drum's inertia to the motor shaft, and use the motor's angular acceleration.
A: \(I_{\text{eq}} = 5.0 \times 10^{-4} + 0.80/20^2 = 2.5 \times 10^{-3}\,\mathrm{kg\,m^2}\) [M1] [A1]
\(\alpha_m = 20 \times 15 = 300\,\mathrm{rad\,s^{-2}}\) [B1]
\(T = I_{\text{eq}}\alpha_m = 0.75\,\mathrm{N\,m}\) [A1]
Q: [7 marks] ★★★ (#eng.rotation) Over one cycle of an engine driving a steady load, the areas of its turning-moment diagram above and below the load line are, in order: +120, −180, +260, −100, +40, −140 J. The mean speed is 900 rev/min and \(C_s\) must not exceed 0.015. (a) Find \(\Delta E\). (b) Find the flywheel inertia needed. (c) The flywheel is to be a solid steel disc 30 mm thick (density \(7850\,\mathrm{kg\,m^{-3}}\)). Find its diameter.
H: Keep a running total of the areas. \(\Delta E\) is the highest total minus the lowest.
H: For a disc, \(I_m = \tfrac12 mr^2\) with \(m = \rho\pi r^2 t\).
A: Running totals: 0, 120, −60, 200, 100, 140, 0 J [M1]
\(\Delta E = 200 - (-60) = 260\,\mathrm{J}\) [A1]
\(\omega = 94.25\,\mathrm{rad\,s^{-1}}\), and \(I_m = 260/(94.25^2 \times 0.015)\) [M1]
\(I_m = 1.95\,\mathrm{kg\,m^2}\) [A1]
\(I_m = \tfrac12\rho\pi t r^4\) [M1]
\(r^4 = 2 \times 1.951/(7850 \times \pi \times 0.030)\), so \(r = 0.269\,\mathrm{m}\) [A1]
Diameter \(= 0.539\,\mathrm{m}\) [A1]
Q: [7 marks] ★★★ (#eng.rotation) A 25 kg bucket hangs on a light rope wound around a solid drum of mass 30 kg and radius 0.12 m. The drum turns freely and the bucket is released. (a) Calculate the acceleration of the bucket. (b) Calculate the tension in the rope. (c) Find the speed of the bucket and the drum's speed in rev/min after it has fallen 3.0 m.
H: Write one equation for the bucket and one for the drum, joined by \(a = \alpha r\).
H: For a solid drum, \(I_m\alpha = Fr\) becomes \(F = \tfrac12 Ma\).
A: Bucket: \(25 \times 9.81 - F = 25a\) [M1]
Drum: \(F \times 0.12 = \tfrac12 \times 30 \times 0.12^2 \times a/0.12\), so \(F = 15a\) [M1] [A1]
\(a = 245.25/40 = 6.13\,\mathrm{m\,s^{-2}}\) [A1]
\(F = 15 \times 6.131 = 92.0\,\mathrm{N}\) [A1]
\(v = \sqrt{2 \times 6.131 \times 3.0} = 6.07\,\mathrm{m\,s^{-1}}\) [A1]
\(\omega = v/r = 50.5\,\mathrm{rad\,s^{-1}}\), which is 483 rev/min [A1]
Q: [6 marks] ★★★ (#eng.rotation) A rotor carries 0.30 kg at radius 80 mm at 0°, and 0.20 kg at radius 90 mm at 120°. A balance mass is to be fixed at radius 100 mm. Calculate its mass and angle, and the out-of-balance force at 1200 rev/min before it is added.
H: Work in \(mr\), in g m. Resolve each into \(x\) and \(y\) components.
H: The balance vector is equal and opposite to the sum of the other two.
A: \(mr\): 24 g m at 0° and 18 g m at 120° [B1]
\(x = 24 - 9 = 15\,\mathrm{g\,m}\) and \(y = 18\sin 120^\circ = 15.6\,\mathrm{g\,m}\) [M1]
Resultant \(21.6\,\mathrm{g\,m}\) at \(46.1^\circ\) [A1]
Balance mass \(= 21.63/0.100 = 216\,\mathrm{g}\) at \(226^\circ\) [A1]
\(F = 21.63 \times 10^{-3} \times 125.7^2\) [M1]
\(= 342\,\mathrm{N}\) [A1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ A motor with rotor inertia \(I_m\) drives a load of inertia \(I_L\) through a perfect gearbox of ratio \(n\). The load must have angular acceleration \(\alpha_L\). (a) Show that the motor torque is \(T = \alpha_L\left(nI_m + \dfrac{I_L}{n}\right)\). (b) Find the value of \(n\) that makes \(T\) smallest, and show that the two terms are then equal.
H: The motor turns \(n\) times faster than the load. The inertia at its shaft includes the reflected load.
H: Differentiate with respect to \(n\).
A: (a) \(T = I_{\text{eq}}\alpha_m\) with \(I_{\text{eq}} = I_m + I_L/n^2\) [M1]
and \(\alpha_m = n\alpha_L\), giving \(T = \alpha_L(nI_m + I_L/n)\) [A1]
(b) \(\dfrac{\mathrm dT}{\mathrm dn} = \alpha_L\left(I_m - \dfrac{I_L}{n^2}\right) = 0\) [M1]
\(n = \sqrt{I_L/I_m}\) [A1]
The second derivative \(2\alpha_L I_L/n^3\) is positive, so this is a minimum [B1]
Then \(I_L/n = \sqrt{I_LI_m}\) and \(nI_m = \sqrt{I_LI_m}\): the two terms are equal [B1]
Q: [8 marks] ★★★ A car park barrier is a uniform bar of length 3.0 m, hinged at one end. A fault releases it from the horizontal. Ignore friction. (a) Find its angular acceleration just after release. (b) Show that the free end starts with an acceleration greater than \(g\). (c) Find the speed of the free end when the bar reaches the vertical.
H: The weight acts at the middle, \(L/2\) from the hinge. Use \(I_m = \tfrac13 mL^2\).
H: For (c), the centre of mass falls \(L/2\). Use energy.
A: (a) Torque \(= mgL/2\) [M1]
\(\alpha = \dfrac{mgL/2}{mL^2/3} = \dfrac{3g}{2L} = 4.91\,\mathrm{rad\,s^{-2}}\) [M1] [A1]
(b) Tip acceleration \(= \alpha L = 1.5g = 14.7\,\mathrm{m\,s^{-2}}\), more than \(g\) [B1]
(c) \(mg\dfrac{L}{2} = \tfrac12 \times \tfrac13 mL^2\omega^2\) [M1]
\(\omega = \sqrt{3g/L} = 3.13\,\mathrm{rad\,s^{-1}}\) [A1]
Tip speed \(= \omega L = 9.40\,\mathrm{m\,s^{-1}}\) [M1] [A1]
A loose coin resting on the end would be left behind at first, because it can fall at only \(g\).
:::

:::quiz
? A wheel turns at 300 rev/min. Its angular speed in rad per second is
- 5.0
- 50
+ 31
- 1900
> ω = 2πN/60 = 2π × 5 = 31 rad/s. 5 is revolutions per second; 1900 multiplies by 2π without dividing by 60.

? A thin hoop and a solid disc have the same mass and radius. About their central axes, the hoop's moment of inertia is
+ twice the disc's
- half the disc's
- the same as the disc's
- four times the disc's
> All of the hoop's mass is at the radius r, giving mr². The disc's mass is spread inwards, giving ½mr².

? A flywheel's speed doubles. The energy it stores becomes
- twice as large
- eight times as large
+ four times as large
- half as large
> E = ½Iω², so energy goes as the square of the speed.

? A skater pulls in their arms while spinning, with no external torque. What stays the same?
- The angular speed
- The kinetic energy
- The moment of inertia
+ The angular momentum
> With no external torque, Iω is conserved. I falls, so ω rises and the kinetic energy rises as the muscles do work.

? A load of inertia 0.90 kg m² is driven through a 3 : 1 gearbox. At the motor shaft it appears as
- 0.30 kg m²
+ 0.10 kg m²
- 2.7 kg m²
- 8.1 kg m²
> Divide by the square of the ratio: 0.90/9 = 0.10 kg m².

? On a turning-moment diagram, the area above the load torque line represents
+ energy added to the flywheel, which speeds up
- energy taken from the flywheel, which slows down
- the average torque of the engine
- the power lost to friction
> Area under torque against angle is work. Above the line, the engine gives more than the load takes, so the extra is stored.

? A rotor is balanced at 1000 rev/min by adding masses in one plane. At 3000 rev/min it is
- out of balance by three times the force
- out of balance by nine times the force
+ still in static balance
- balanced only if a second mass is added
> The condition Σmr = 0 does not involve ω. All the forces grow together and still cancel.

? Which change to a flywheel increases its energy storage most, at the same mass and speed limit on the shaft?
- Making it from a solid disc instead of a rim
- Moving the mass towards the hub
+ Moving the mass out to a larger radius
- Making the disc thicker and smaller
> I = Σmr², so mass at a larger radius gives more inertia and more energy at the same ω (if the rim stress allows).
:::

:::checklist What you can now do
- [ ] I can use \(\omega\), \(\alpha\), \(\theta\) and the rotational equations of motion, converting from rev/min.
- [ ] I can calculate \(I_m\) for standard shapes and combinations, using the parallel-axis theorem.
- [ ] I can use \(T = I_m\alpha\), \(W = T\theta\), \(P = T\omega\) and \(E = \tfrac12 I_m\omega^2\), including with two bodies joined by a rope.
- [ ] I can use angular momentum and its conservation, for example in a clutch.
- [ ] I can size a flywheel from a turning-moment diagram and \(\Delta E = I_m\omega_{\text{mean}}^2 C_s\).
- [ ] I can refer a load's inertia and torque through a gear ratio and choose a sensible ratio.
- [ ] I can explain static balance and balance masses in one plane using \(mr\) vectors.
:::

## Limits of the model

- Shafts, gears and ropes are treated as rigid. Real shafts twist, and a flywheel on a long shaft can set up torsional vibration.
- Balancing here is in one plane. A long rotor can be statically balanced yet still wobble, because forces in different planes make a couple; **dynamic balancing** fixes this with masses in two planes.
- Gyroscopic effects, which make a spinning wheel resist being tilted, need three-dimensional dynamics.
- Fast flywheels are limited by the stress in the rim and by the need to contain the pieces if one bursts.

:::recap
- \(\omega = 2\pi N/60\). The rotational equations of motion copy the linear ones.
- \(I_m = \sum mr^2\): mass far from the axis counts most. Add parts about the same axis; \(I_m = I_G + md^2\).
- \(\sum T = I_m\alpha\), \(P = T\omega\), \(E = \tfrac12 I_m\omega^2\); rolling energy is moving plus spinning.
- Rolling down a slope: \(a = g\sin\theta/(1 + \beta)\), with no slip only if \(\mu \ge \beta\tan\theta/(1 + \beta)\).
- A thin spinning rim has hoop stress \(\rho v^2\), so it stores \(\sigma/(2\rho)\) joules per kilogram at stress \(\sigma\).
- A steady load torque reaches the motor as \(T_L/(n\eta)\); check the motor's speed as well as its torque.
- With no external torque, \(I_m\omega\) is conserved; a clutch loses energy as heat.
- Flywheel: \(\Delta E = I_m\omega_{\text{mean}}^2 C_s\), with \(\Delta E\) from the turning-moment diagram.
- Through a gear ratio \(n\), a load inertia appears as \(I_L/n^2\).
- One-plane balance: \(\sum mr = 0\) as vectors, at any speed.
:::

:::links
- watch: [Dynamics videos](https://efficientengineer.com/dynamics/) · The Efficient Engineer · short animations on rotation and energy
- practise: [Engineering Physics (AQA)](https://www.physicsandmathstutor.com/physics-revision/a-level-aqa/engineering-physics/) · Physics & Maths Tutor · rotational dynamics questions and summary notes [unofficial]
- explore: [Gears](https://ciechanow.ski/gears/) · Bartosz Ciechanowski · interactive pictures of how gears swap speed for torque
- read: [Engineering Dynamics](https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/) · MIT OpenCourseWare · rotation, balancing and more at first-year level
- read: [Mechanical power transmission](https://www.tec-science.com/mechanical-power-transmission/) · tec-science · gears, clutches and drives

Links checked 23 December 2026.
:::

Next: [Machines and mechanisms](#eng.mechanics)

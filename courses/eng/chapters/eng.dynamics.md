@chapter eng.dynamics
@title Dynamics for engineers
@level as
@paper First-year degree: dynamics · BTEC Unit 1 (B2) · ESAT Physics (mechanics) · H404 appendix 5c
@time 8–10 hours
@summary Dynamics is the study of forces that change motion. You will use two diagrams to set up \(\sum F = ma\), size the motor of an electric car, work out stopping distances and recovered braking energy, design against impacts, and follow a force that changes as the speed changes.

:::why
A car's motor, a lift's cable, a crash barrier and a parachute are all sized by the same few equations. You know them from physics. An engineer has to turn a messy machine into those equations without losing a force, and then decide whether the motor, cable or barrier is good enough.
:::

## Before you start

This chapter builds on motion graphs and the equations of constant acceleration from [Kinematics](#phys.kinematics), Newton's laws from [Dynamics and momentum](#phys.dynamics) and [Newton's laws and connected particles](#math.m.newton), energy and power from [Work, energy and power](#phys.energy), and free-body diagrams from [Statics](#eng.statics).

:::try Warm-up
Q: (#phys.kinematics) A van starts from rest and accelerates at \(1.5\,\mathrm{m\,s^{-2}}\) for 8.0 s. Find its final speed and the distance it travels.
A: \(v = u + at = 12\,\mathrm{m\,s^{-1}}\) and \(s = \tfrac12 at^2 = 48\,\mathrm{m}\).
Q: (#phys.dynamics) A resultant force of 5.0 N acts on a 2.0 kg trolley. Find its acceleration.
A: \(a = F/m = 2.5\,\mathrm{m\,s^{-2}}\), in the direction of the force.
Q: (#eng.statics) A 200 N block rests on level ground. The coefficient of friction is 0.30. What is the greatest friction force?
A: The normal force is 200 N, so the greatest friction is \(\mu N = 0.30 \times 200 = 60\,\mathrm{N}\).
:::

## Two diagrams, one equation

In statics every body had an acceleration of zero, so the forces on it added to nothing. Now they do not. Newton's second law says by how much.

:::key Newton's second law
\[\sum F = ma\]
The resultant of all the external forces on a body equals its mass times its acceleration, and points the same way. Choose a positive direction, usually the direction of the acceleration, and use it for every term.
:::

Most mistakes in dynamics are not in the algebra. They happen before it, when a force is forgotten or when "ma" is drawn on the body as if something were pushing it. The cure is to draw two diagrams side by side, with an equals sign between them.

The first is the free-body diagram you already know: the body alone, with every force that something else exerts on it. The second is new.

:::def Mass × acceleration diagram
A second sketch of the same body showing only the product mass × acceleration as an arrow in the direction of the acceleration (also called a kinetic diagram). It is the result of the forces, not one of them.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 274" role="img" aria-label="Two diagrams of a crate joined by an equals sign. Free-body diagram: pull P to the right, friction F to the left, normal force N upwards, weight mg downwards. Mass times acceleration diagram: a single arrow ma to the right."><text class="tl tb" x="170" y="16" text-anchor="middle">Free-body diagram</text><rect class="fm s-ink sw1" x="130" y="62" width="80" height="46"/><path class="c1 sw2" d="M210 85L278 85" marker-end="url(#ahs)"/><text class="tl" x="262" y="77" text-anchor="middle">P</text><path class="c1 sw2" d="M130 108L74 108" marker-end="url(#ahs)"/><text class="tl" x="90" y="99" text-anchor="middle">F</text><path class="c1 sw2" d="M170 62L170 30" marker-end="url(#ahs)"/><text class="tl" x="182" y="44" text-anchor="middle">N</text><path class="c1 sw2" d="M170 108L170 144" marker-end="url(#ahs)"/><text class="tl" x="186" y="136" text-anchor="middle">mg</text><text class="tl tb" x="170" y="170" text-anchor="middle">=</text><text class="tl tb" x="170" y="196" text-anchor="middle">Mass × acceleration diagram</text><rect class="fm s-ink sw1" x="130" y="212" width="80" height="46"/><path class="c3 sw2" d="M210 235L278 235" marker-end="url(#ahs)"/><text class="tl" x="250" y="225" text-anchor="middle">ma</text></svg><figcaption>A crate pulled along a floor. The free-body diagram shows only the real forces; the mass × acceleration diagram shows what they add up to.</figcaption></figure>
:::

The equals sign is read direction by direction. Horizontally, the left-hand diagram gives \(P - F\) and the right-hand one gives \(ma\). Vertically, the left gives \(N - mg\) and the right gives nothing, because the crate does not accelerate up or down.

:::steps
1. Sketch the body on its own and draw every external force: weight, contact forces, friction, tensions, drag.
2. Beside it, draw the mass × acceleration diagram with the direction you expect the body to accelerate.
3. Write one equation for each direction: forces on the left diagram = the arrow on the right one.
4. Solve, then check the signs: a negative answer means the acceleration (or force) is the other way.
:::

:::eg A 60 kg crate is pulled along a level floor by a horizontal force of 240 N. The coefficient of friction is 0.30. Find the acceleration, and the speed after 3.0 s from rest.
**Vertical:** \(N - mg = 0\), so \(N = 60 \times 9.81 = 589\,\mathrm{N}\) [B1]

**Friction.** The crate slides, so friction is at its greatest: \(F = \mu N = 0.30 \times 588.6 = 177\,\mathrm{N}\) [M1]

**Horizontal:** \(P - F = ma\), so \(240 - 176.6 = 60a\) [M1]
\(a = 1.06\,\mathrm{m\,s^{-2}}\) [A1]

**Speed:** \(v = u + at = 0 + 1.057 \times 3.0 = 3.17\,\mathrm{m\,s^{-1}}\) [A1]

**Check.** The pull (240 N) is bigger than the greatest friction (177 N), so the crate really does move. With no friction at all the acceleration would be \(240/60 = 4\,\mathrm{m\,s^{-2}}\), and our answer is below that.
:::

:::warn ma is not a force
Never draw an arrow labelled "ma" on the free-body diagram, and never add a "force of motion" pointing the way the body is moving. A crate sliding along a floor after you let go has no forward force at all. It keeps moving because nothing has stopped it yet.
:::

### On a slope

On a slope, take one direction along the slope and one at right angles to it, because the acceleration is along the slope. The weight is the only force you need to split: \(mg\sin\theta\) down the slope and \(mg\cos\theta\) into it.

The widget below shows a block of mass 10 kg on a rough slope of 20° with a coefficient of friction of 0.25, and a second mass hanging on a string to pull it. Change the hanging mass from small to large and watch what the block does. The widget uses \(g = 10\), so its numbers differ slightly from those of this course.

:::html
<div class="widget" data-w="incline" data-angle="20" data-mu="0.25" data-mass="10" data-force="0" data-m2="3"></div>
:::

With \(g = 10\), the part of the weight acting down the slope is 34.2 N and friction can be at most 23.5 N, in either direction. So you should have found that the block stays still for hanging masses between about 1.1 kg and 5.8 kg, slides down with a smaller one and is dragged up with a larger one. Friction takes whatever value it needs, up to its limit, and it always opposes the sliding that would otherwise happen.

## Connected bodies

Machines are rarely one lump. A car pulls a trailer, a rope runs over a pulley, a lift balances a counterweight. The method is one pair of diagrams **for each body**, plus the facts that link them.

:::key Connected bodies
- A taut, inextensible string or a rigid bar gives both bodies acceleration of the **same size**.
- A light string over a smooth, light pulley has the **same tension** on both sides.
- The force between two bodies acts equally and oppositely on each (Newton's third law).
- You may treat several bodies that move together as one system to find \(a\). The forces between them then cancel. To find one of those forces, look at one body alone.
:::

:::eg A car of mass 1500 kg tows a trailer of mass 600 kg along a level road. The tractive force (the forward force from the road on the driven wheels) is 4200 N. The resistances to motion are 400 N on the car and 250 N on the trailer. Find the acceleration and the force in the tow bar.
**Whole system** (the tow bar forces cancel):
\[4200 - 400 - 250 = (1500 + 600)a\] [M1]
\(a = 1.69\,\mathrm{m\,s^{-2}}\) [A1]

**Trailer alone.** The only forward force on it is the tow bar pull \(T\):
\(T - 250 = 600 \times 1.690\) [M1]
\(T = 1260\,\mathrm{N}\) (tension) [A1]

**Check with the car:** \(4200 - 400 - 1264 = 2536\,\mathrm{N}\), and \(1500 \times 1.690 = 2536\,\mathrm{N}\). Both diagrams agree.

The tow bar carries only about 30% of the tractive force, because it has to accelerate only the trailer.
:::

Now the same car brakes. Its brakes give 6000 N and the trailer has no brakes of its own. The system equation is \(-6000 - 400 - 250 = 2100a\), so \(a = -3.17\,\mathrm{m\,s^{-2}}\). For the trailer, \(T - 250 = 600 \times (-3.167)\), so \(T = -1650\,\mathrm{N}\). The minus sign says the bar is in **compression**: the trailer is pushing the car forwards. This is why heavier trailers must have their own brakes, and why a tow bar is designed for push as well as pull.

### Friction and a pulley

When a body may slide either way, friction can point either way. So before you write \(F = ma\), you must find out whether it moves, and which way.

:::steps
1. Find the two pulls along the string's line as if nothing were moving.
2. If their difference is no more than the greatest friction, \(\mu N\), nothing moves, and friction is only as large as it needs to be.
3. If the difference is more, the body moves towards the larger pull, and friction is \(\mu N\) against that motion.
:::

:::eg A 12 kg block lies on a slope of 30° with \(\mu = 0.20\). A light string runs from it up the slope, over a light smooth pulley at the top, to a 10 kg mass hanging freely. Does the system move? If so, find the acceleration and the tension.
**Pull down the slope** (weight component): \(12 \times 9.81 \times \sin 30^\circ = 58.9\,\mathrm{N}\). **Pull up the slope** (string, if nothing moves): the weight of the hanging mass, \(10 \times 9.81 = 98.1\,\mathrm{N}\) [M1]

**Greatest friction:** \(N = 12 \times 9.81 \times \cos 30^\circ = 101.9\,\mathrm{N}\), so \(\mu N = 20.4\,\mathrm{N}\) [M1]

**Does it move?** To hold the block still, friction would have to act down the slope with \(98.1 - 58.9 = 39.2\,\mathrm{N}\), more than 20.4 N. So the block moves **up** the slope, and friction is 20.4 N **down** the slope. [A1]

**Hanging mass** (down positive): \(98.1 - T = 10a\) [M1]

**Block** (up the slope positive): \(T - 58.86 - 20.39 = 12a\) [M1]

**Add** the two equations, which removes \(T\): \(98.1 - 79.25 = 22a\), so \(a = 0.857\,\mathrm{m\,s^{-2}}\) [A1]

**Tension:** \(T = 98.1 - 10 \times 0.8568 = 89.5\,\mathrm{N}\) [A1]

**Check.** The block accelerates up the slope, so \(T\) must be more than the 79.2 N with which gravity and friction pull back. The hanging mass accelerates downwards, so \(T\) must be less than its weight, 98.1 N. 89.5 N lies between the two limits.
:::

With a lighter hanging mass the same block stays put or slides down. It rests for any hanging mass from \((58.86 - 20.39)/9.81 = 3.92\,\mathrm{kg}\) to \((58.86 + 20.39)/9.81 = 8.08\,\mathrm{kg}\).

### Lifts and counterweights

A lift shows the most common error in this topic: taking the tension in a rope to be the weight of what hangs on it. That is true only when the acceleration is zero.

:::key A mass on a rope with vertical acceleration
- Accelerating **upwards** at \(a\): \(T - mg = ma\), so \(T = m(g + a)\), more than the weight.
- Accelerating **downwards** at \(a\): \(mg - T = ma\), so \(T = m(g - a)\), less than the weight.
- "Accelerating upwards" includes a lift moving **down** and slowing.
:::

A real lift hangs on one side of a drive wheel with a **counterweight** on the other. The motor turns the wheel, and the wheel grips the ropes.

:::html
<figure class="fig small"><svg viewBox="0 0 340 280" role="img" aria-label="A rope over a drive wheel holds a lift car of mass m 1 on the left and a counterweight of mass m 2 on the right. Each mass has its tension, T 1 or T 2, upwards and its weight downwards. The car accelerates upwards and the counterweight accelerates downwards."><text class="tl" x="170" y="16" text-anchor="middle">drive wheel (motor)</text><circle class="fm s-ink sw1" cx="170" cy="62" r="32"/><circle class="fi" cx="170" cy="62" r="3"/><path class="ln" d="M138 62L138 150"/><path class="ln" d="M202 62L202 182"/><rect class="fm s-ink sw1" x="108" y="150" width="60" height="66"/><text class="tl" x="138" y="188" text-anchor="middle">m<tspan class="ts" dy="3">1</tspan></text><rect class="fm s-ink sw1" x="182" y="182" width="40" height="46"/><text class="tl" x="202" y="210" text-anchor="middle">m<tspan class="ts" dy="3">2</tspan></text><path class="c1 sw2" d="M94 172L94 120" marker-end="url(#ahs)"/><text class="tl" x="80" y="140" text-anchor="middle">T<tspan class="ts" dy="3">1</tspan></text><path class="c1 sw2" d="M94 194L94 246" marker-end="url(#ahs)"/><text class="tl" x="74" y="236" text-anchor="middle">m<tspan class="ts" dy="3">1</tspan><tspan dy="-3">g</tspan></text><path class="c1 sw2" d="M246 200L246 148" marker-end="url(#ahs)"/><text class="tl" x="262" y="166" text-anchor="middle">T<tspan class="ts" dy="3">2</tspan></text><path class="c1 sw2" d="M246 212L246 260" marker-end="url(#ahs)"/><text class="tl" x="266" y="250" text-anchor="middle">m<tspan class="ts" dy="3">2</tspan><tspan dy="-3">g</tspan></text><path class="c3 sw2" d="M40 196L40 154" marker-end="url(#ahs)"/><text class="tl" x="26" y="178" text-anchor="middle">a</text><path class="c3 sw2" d="M306 186L306 228" marker-end="url(#ahs)"/><text class="tl" x="320" y="210" text-anchor="middle">a</text></svg><figcaption>A lift with a counterweight. The motor turns the drive wheel and only has to supply the difference between the two rope tensions.</figcaption></figure>
:::

Here the two tensions are **not** equal. The "same tension" rule is for a light pulley that turns freely. A drive wheel is turned by a motor, and the difference \(T_1 - T_2\) is exactly the force the motor supplies at its rim.

:::eg A lift car with its passengers has a mass of 1600 kg and the counterweight has a mass of 1300 kg. The car starts upwards with an acceleration of \(1.0\,\mathrm{m\,s^{-2}}\) and then runs at a steady \(1.6\,\mathrm{m\,s^{-1}}\). Find the force the drive wheel must supply while accelerating, and the power at steady speed. Is the counterweight worth having? Ignore friction and the mass of the ropes and wheel.
**Car** (upwards positive): \(T_1 = 1600 \times (9.81 + 1.0) = 17\,300\,\mathrm{N}\) [M1] [A1]

**Counterweight** (downwards positive, it accelerates down):
\(T_2 = 1300 \times (9.81 - 1.0) = 11\,450\,\mathrm{N}\) [A1]

**Drive force:** \(T_1 - T_2 = 17\,296 - 11\,453 = 5840\,\mathrm{N}\) [A1]

**Steady speed.** Now \(a = 0\), so \(T_1 - T_2 = (1600 - 1300) \times 9.81 = 2943\,\mathrm{N}\) and
\[P = Fv = 2943 \times 1.6 = 4.71\,\mathrm{kW}\] [M1] [A1]

**Decision.** Without a counterweight the steady force would be \(1600 \times 9.81 = 15\,700\,\mathrm{N}\) and the power 25.1 kW. The counterweight cuts the motor power needed to less than a fifth, so it is well worth its steel and shaft space.
:::

:::tip Choosing the counterweight
A counterweight usually balances the empty car plus roughly half of the greatest load. Then the motor's worst case, full car going up or empty car going down, is as small as it can be.
:::

## Force, energy or momentum?

You now have three tools. They all come from Newton's laws, but each saves work in different problems.

:::def Work done
The work done by a constant force is the force times the distance moved in the direction of the force, \(W = Fs\). Unit: joule (J).
:::

:::def Momentum
The product of a body's mass and velocity, \(p = mv\). It is a vector. Unit: \(\mathrm{kg\,m\,s^{-1}}\).
:::

| Method | Use it when | Main equation |
|---|---|---|
| Force | you need an acceleration, a tension or a time | \(\sum F = ma\) |
| Energy | forces act over known distances or heights, and time is not asked | work in = change in KE + change in PE + work against resistance |
| Momentum | bodies collide, couple or separate | total momentum before = after |
| Impulse | a force acts for a known short time | \(F_{\text{avg}}\,\Delta t = mv - mu\) |

:::key Kinetic and potential energy
Kinetic energy \(\tfrac12 mv^2\). Change in gravitational potential energy \(mg\,\Delta h\). Momentum is conserved when no external resultant force acts; kinetic energy is conserved only in an elastic collision.
:::

:::proof Why the energy method gives the same answer as the force method
Take a constant resultant force \(F\) on a mass \(m\), moving it a distance \(s\) in a straight line.

Newton's second law gives a constant acceleration \(a = F/m\).

For constant acceleration, \(v^2 = u^2 + 2as\).

Multiply each term by \(\tfrac12 m\): \(\tfrac12 mv^2 = \tfrac12 mu^2 + mas\).

But \(ma = F\), so \(Fs = \tfrac12 mv^2 - \tfrac12 mu^2\).

The work done by the resultant force equals the gain in kinetic energy. It stays true when the force varies, with the work found as the area under the force–distance graph.
:::

:::eg A loaded trolley of mass 250 kg starts from rest at the top of a ramp 8.0 m long that drops 1.2 m. A resistance of 150 N opposes it. At the bottom it couples to a stationary trolley of mass 150 kg. Find the speed just before and just after coupling, and the energy lost in the coupling.
**Down the ramp, use energy** (distance and height are known, time is not asked):
\[250 \times 9.81 \times 1.2 = \tfrac12 \times 250 v^2 + 150 \times 8.0\] [M1] [A1]
\(2943 - 1200 = 125v^2\), so \(v = 3.73\,\mathrm{m\,s^{-1}}\) [A1]

**Coupling, use momentum** (a collision, with forces we do not know):
\(250 \times 3.734 = 400V\), so \(V = 2.33\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Energy lost:** \(1743 - \tfrac12 \times 400 \times 2.334^2 = 1743 - 1089 = 654\,\mathrm{J}\) [A1]

**Check.** By force, the acceleration on the ramp is \(\dfrac{250 \times 9.81 \times 0.15 - 150}{250} = 0.872\,\mathrm{m\,s^{-2}}\), and \(\sqrt{2 \times 0.8715 \times 8.0} = 3.73\,\mathrm{m\,s^{-1}}\). The energy lost in the coupling goes into noise, heat and a little permanent deformation of the coupler.
:::

:::warn Energy is not conserved in a collision
Using \(\tfrac12 mv^2\) across a collision is one of the easiest ways to lose all the marks. Momentum carries you across the collision; energy carries you up to it and away from it.
:::

## Driving a vehicle: force and power

How big a motor does an electric car need? Add up what the tyres must push against.

:::def Tractive force
The forward force that the road exerts on the driven wheels of a vehicle, \(F_t\). It is what the motor or engine produces, after gears and tyres.
:::

:::def Rolling resistance
The force resisting a rolling wheel, mostly from the tyre flexing and not springing back fully. It is modelled as \(C_{rr}N\), where \(N\) is the normal force and \(C_{rr}\) the coefficient of rolling resistance (about 0.01 for a car tyre on tarmac).
:::

:::def Aerodynamic drag
The force from the air on a moving body, opposing its motion: \(D = \tfrac12 \rho C_d A v^2\), where \(\rho\) is the air density, \(C_d\) the drag coefficient (a number that measures how streamlined the shape is) and \(A\) the frontal area.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 215" role="img" aria-label="A vehicle on a slope of angle theta. The tractive force F t points up the slope; rolling resistance plus drag, labelled R and D, point down the slope; the weight mg points vertically down; the normal force N is at right angles to the slope."><path class="ln thick" d="M25 190L315 112"/><path class="ln-m thin dash" d="M25 190L150 190"/><path class="ln-m thin" d="M87 190A62 62 0 0 0 84.9 173.9"/><text class="tl" x="118" y="183" text-anchor="middle">θ</text><circle class="f2 s-ink sw1" cx="138.5" cy="150.1" r="9"/><circle class="f2 s-ink sw1" cx="202.3" cy="133" r="9"/><path class="fm s-ink sw1" d="M117.2 147.6L219.5 120.1L214.1 99.8L186.2 88.7L130.2 103.7L111.7 127.3Z"/><path class="c3 sw2" d="M218.1 107L276 91.4" marker-end="url(#ahs)"/><text class="tl" x="282" y="88.4">F<tspan class="ts" dy="3">t</tspan></text><path class="c2 sw2" d="M111.8 135.6L52 151.7" marker-end="url(#ahs)"/><text class="tl" x="50" y="137.7" text-anchor="middle">R + D</text><circle class="fi" cx="163.4" cy="115.5" r="3"/><path class="c1 sw2" d="M163.4 115.5L163.4 189.5" marker-end="url(#ahs)"/><text class="tl" x="172.4" y="191.5">mg</text><path class="c1 sw2" d="M157.7 94.3L144.7 46" marker-end="url(#ahs)"/><text class="tl" x="132.7" y="52" text-anchor="middle">N</text></svg><figcaption>Forces on a vehicle driving up a slope: the tractive force at the tyres works against rolling resistance, drag and the part of the weight that acts down the slope.</figcaption></figure>
:::

Resolve along the slope, with \(R\) the rolling resistance and \(D\) the drag: \(F_t - mg\sin\theta - R - D = ma\). (In the figure, \(F\) is the tractive force.) Rearranged, with each resistance written out, this is the working formula of vehicle design.

:::formula Tractive force and power of a road vehicle
\[F_t = ma + mg\sin\theta + C_{rr}\,mg\cos\theta + \tfrac12\rho C_d A v^2\]
- \(ma\): to accelerate the mass.
- \(mg\sin\theta\): to climb a slope of angle \(\theta\) (negative going downhill).
- \(C_{rr}\,mg\cos\theta\): rolling resistance, nearly independent of speed.
- \(\tfrac12\rho C_d A v^2\): drag, which grows with the **square** of the speed.

The power needed at the wheels is \(P = F_t v\). The motor must supply \(P/\eta\), where \(\eta\) is the efficiency of the drive from motor to wheels.
:::

The quantity \(C_dA\) is often given as one number: a low value needs a smooth shape, a small front, or both. Spinning wheels and gears also take energy to speed up, which this formula ignores. You will meet that in [Rotating machinery](#eng.rotation).

:::eg An electric car of mass 1600 kg has \(C_{rr} = 0.010\) and \(C_dA = 0.60\,\mathrm{m^2}\). The air density is \(1.20\,\mathrm{kg\,m^{-3}}\). Find the power needed at the wheels to cruise at \(30\,\mathrm{m\,s^{-1}}\) on a level road.
**Rolling:** \(0.010 \times 1600 \times 9.81 = 157\,\mathrm{N}\) [B1]

**Drag:** \(\tfrac12 \times 1.20 \times 0.60 \times 30^2 = 324\,\mathrm{N}\) [B1]

**Total,** with \(a = 0\) and \(\theta = 0\): \(F_t = 156.96 + 324 = 481\,\mathrm{N}\) [M1]

**Power:** \(P = F_t v = 480.96 \times 30 = 14.4\,\mathrm{kW}\) [M1] [A1]

**Check.** \(30\,\mathrm{m\,s^{-1}}\) is 108 km/h, a fast main-road speed. About 15 kW is modest: a kettle uses about 3 kW, so this is about five kettles. Drag is already twice the rolling resistance, so the shape matters more than the tyres at this speed.
:::

### How power grows with speed

Rolling power is \(C_{rr}mg \times v\), a straight line. Drag power is \(\tfrac12\rho C_dA \times v^3\). Double the speed and the drag power is **eight** times as large.

:::plot Power at the wheels needed to overcome each resistance, for the 1600 kg car on a level road. Below about 21 m/s rolling resistance takes more; above it, drag does.
--f "156.96*x/1000" --f "0.36*x**3/1000" --x 0 46 --y 0 45 --label "rolling" --label "drag" --xlabel "v / m s⁻¹" --ylabel "P / kW" --legend tr --alt "Two curves of power against speed. Rolling power is a straight line reaching about 7 kilowatts at 45 metres per second. Drag power rises as the cube of speed, crossing the rolling line near 21 metres per second and reaching about 33 kilowatts at 45 metres per second."
:::

Add the two, and add the slope term when there is a hill.

:::plot Total power at the wheels on a level road and climbing a road that rises 1 m in every 20 m. The hill adds a term that grows in step with speed.
--f "(156.96*x+0.36*x**3)/1000" --f "(156.96*x+0.36*x**3+784.8*x)/1000" --x 0 46 --y 0 100 --pt "30,14.4,14.4 kW@se" --label "level road" --label "1 in 20 climb" --xlabel "v / m s⁻¹" --ylabel "P / kW" --legend tr --alt "Total power against speed. On a level road it reaches 14.4 kilowatts at 30 metres per second and about 40 kilowatts at 45. On a 1 in 20 climb it reaches about 38 kilowatts at 30 and about 75 at 45."
:::

### Why slower is further

The energy used over a distance \(d\) is \(F_t d\). Power tells you the size of motor; force tells you how far the battery goes.

:::eg Find the energy at the wheels needed for 100 km at a steady \(30\,\mathrm{m\,s^{-1}}\) and at \(20\,\mathrm{m\,s^{-1}}\) for the car above.
**At 30 m/s:** \(E = F_t d = 480.96 \times 100\,000 = 48.1\,\mathrm{MJ}\) [M1] [A1]
In kilowatt-hours (\(1\,\mathrm{kWh} = 3.6\,\mathrm{MJ}\)): 13.4 kWh.

**At 20 m/s:** drag falls to \(\tfrac12 \times 1.20 \times 0.60 \times 20^2 = 144\,\mathrm{N}\), so \(F_t = 156.96 + 144 = 301\,\mathrm{N}\) [M1]
\(E = 30.1\,\mathrm{MJ} = 8.36\,\mathrm{kWh}\) [A1]

**Decision.** Slowing down saves 37% of the energy, so a battery goes about 1.6 times as far. The price is time: 100 km takes 83 minutes instead of 56.
:::

A real car also runs a heater, lights and computers, which draw power all the time. Going very slowly then wastes energy too, so there is a best speed. The second stretch problem finds it.

:::eg A delivery vehicle of mass 2400 kg (\(C_{rr} = 0.012\), \(C_dA = 1.8\,\mathrm{m^2}\), drive efficiency 0.90) must hold \(15\,\mathrm{m\,s^{-1}}\) up a road that rises 8 m for every 100 m of road. The data sheet offers motors rated at 40, 60 and 80 kW continuous. Choose one.
**Slope:** \(\sin\theta = 0.08\), so \(\cos\theta = \sqrt{1 - 0.08^2} = 0.9968\) [B1]

**Forces:**
\[\begin{aligned} mg\sin\theta &= 2400 \times 9.81 \times 0.08 = 1884\,\mathrm{N} \\ C_{rr}mg\cos\theta &= 0.012 \times 2400 \times 9.81 \times 0.9968 = 282\,\mathrm{N} \\ \tfrac12\rho C_dAv^2 &= \tfrac12 \times 1.20 \times 1.8 \times 15^2 = 243\,\mathrm{N} \end{aligned}\] [M1] [A1]

**Total** \(F_t = 2408\,\mathrm{N}\), so \(P = 2408 \times 15 = 36.1\,\mathrm{kW}\) at the wheels [A1]

**Motor:** \(36.1 / 0.90 = 40.1\,\mathrm{kW}\) [M1] [A1]

**Decision.** The 40 kW motor is just too small, with nothing left to accelerate or to cope with a headwind. Choose the **60 kW** motor. Most of the load here is the climb (1884 of 2408 N), so the vehicle's mass matters far more than its shape on this hill.
:::

:::warn Efficiency goes the right way up
The motor supplies **more** than the wheels receive, so divide by \(\eta\) on the way back to the motor. When energy flows the other way, from wheels to battery during braking, multiply by \(\eta\).
:::

### Grip or power: what limits the driving force

The motor does not set the tractive force on its own. Two ceilings apply.

- **Grip.** A tyre can push on the road no harder than friction allows: \(F_t \le \mu N\). Here \(\mu\) is the coefficient of friction between tyre and road, and \(N\) is the normal force on the **driven** wheels only. The other wheels roll freely and push nothing.
- **Power.** The motor can deliver only so much power \(P\) to the wheels, so at speed \(v\) the force is at most \(F_t = P/v\).

At low speed \(P/v\) is very large, so grip is the limit. As the speed rises, \(P/v\) falls.

:::key The greatest driving force
The smaller of \(\mu N\) (driven wheels) and \(P/v\). The limit changes from grip to power at the speed
\[v^* = \frac{P}{\mu N}\]
:::

:::eg The 1600 kg electric car has \(\mu = 0.90\) on a dry road and 60% of its weight on the driven wheels, and its motor can put 100 kW into the wheels. On a level road the resistance is \(157 + 0.36v^2\) newtons. Find the greatest tractive force, the speed at which the limit changes, and the greatest acceleration below and above that speed.
**Normal force on the driven wheels:** \(N = 0.60 \times 1600 \times 9.81 = 9418\,\mathrm{N}\) [B1]

**Greatest force:** \(\mu N = 0.90 \times 9418 = 8480\,\mathrm{N}\) [M1] [A1]

**Changeover speed:** \(v^* = \dfrac{100\,000}{8476} = 11.8\,\mathrm{m\,s^{-1}}\), about 42 km/h [M1] [A1]

**Below \(v^*\)** grip is the limit. The acceleration is greatest at the start, where there is no drag: \(a = \dfrac{8476 - 157}{1600} = 5.20\,\mathrm{m\,s^{-2}}\) [A1]

**Above \(v^*\)** power is the limit, and \(a = (P/v - \text{resistance})/m\). It is greatest just at \(v^*\), where drag has grown to 50 N and \(a = 5.17\,\mathrm{m\,s^{-2}}\). It then falls quickly. At \(30\,\mathrm{m\,s^{-1}}\): \(a = \dfrac{3333 - 481}{1600} = 1.78\,\mathrm{m\,s^{-2}}\) [M1] [A1]

**Decision.** Below about 42 km/h a bigger motor would not help this car: it would only spin its wheels. Better tyres, or driving all four wheels, would. Above that speed only more power helps.
:::

A real car shifts some weight on to its rear wheels as it accelerates. That helps a rear-wheel drive and hurts a front-wheel drive. This model leaves it out.

## Stopping

Stopping a vehicle takes two stages. First the driver sees the danger and reacts, while the vehicle keeps its speed. Then the brakes slow it.

:::def Stopping distance
The thinking distance (speed × reaction time) plus the braking distance (the distance travelled while the brakes act).
:::

:::key Braking distance
With a constant braking deceleration \(a\) from speed \(u\): \(d = \dfrac{u^2}{2a}\). On a level road, if the tyres grip with coefficient of friction \(\mu\) and all wheels brake as hard as they can, \(a = \mu g\). So the braking distance grows with the **square** of the speed: double the speed, four times the distance.
:::

The mass cancels in \(a = \mu g\): in this simple model a heavy car stops in the same distance as a light one. The brakes do not get the same easy ride. They turn the kinetic energy \(\tfrac12 mu^2\) into heat, and that does depend on mass.

:::eg A car of mass 1600 kg travels at \(30\,\mathrm{m\,s^{-1}}\). The driver takes 0.70 s to react. The tyres give \(\mu = 0.70\) on a dry road. Find the stopping distance and the heat the brakes must absorb.
**Thinking distance:** \(30 \times 0.70 = 21.0\,\mathrm{m}\) [B1]

**Deceleration:** \(a = \mu g = 0.70 \times 9.81 = 6.87\,\mathrm{m\,s^{-2}}\) [M1]

**Braking distance:** \(\dfrac{30^2}{2 \times 6.867} = 65.5\,\mathrm{m}\) [A1]

**Stopping distance:** \(21.0 + 65.5 = 86.5\,\mathrm{m}\) [A1]

**Heat:** \(\tfrac12 \times 1600 \times 30^2 = 720\,\mathrm{kJ}\) [M1] [A1] (drag and rolling resistance take a small share, so the brakes absorb a little less)

**Check.** At 30 m/s the car needs about the length of a football pitch, under 100 m, to stop. On a wet road with \(\mu = 0.40\) the braking distance alone would be 115 m.
:::

The velocity–time graph of that stop has a flat part and then a slope. Its total area is the distance travelled.

:::html
<div class="widget" data-w="vt" data-segs="0,30; 0.7,30; 5.07,0"></div>
:::

The flat part lasts for the 0.70 s reaction time and its area is the 21 m thinking distance. The straight fall lasts about 4.4 s, and the triangle under it is the 65.5 m braking distance. The slope of that line is the deceleration.

### Regenerative braking

:::def Regenerative braking
Braking in which the motor runs as a generator, so that some of the vehicle's kinetic energy is returned to the battery (or other store) instead of becoming heat in the brakes.
:::

Recovery is never complete. Drag and rolling resistance take their share, the generator can only handle a limited power, and the conversion to stored chemical energy loses some more. Hard stops also need the friction brakes, which work at any speed and any power.

:::eg The car above now slows gently from \(30\,\mathrm{m\,s^{-1}}\) to rest at \(1.5\,\mathrm{m\,s^{-2}}\). Its generator can absorb at most 50 kW, and 80% of what it absorbs reaches the battery. Ignoring drag and rolling resistance, how much energy is stored?
**Braking force needed:** \(F = ma = 1600 \times 1.5 = 2400\,\mathrm{N}\) [B1]

**Where does the limit bite?** Braking power \(Fv\) falls as the car slows. It equals 50 kW when \(v = 50\,000/2400 = 20.8\,\mathrm{m\,s^{-1}}\) [M1]

**Above 20.8 m/s** the generator takes 50 kW and the friction brakes take the rest. This lasts \((30 - 20.83)/1.5 = 6.11\,\mathrm{s}\), so it collects \(50 \times 6.11 = 306\,\mathrm{kJ}\) [A1]

**Below 20.8 m/s** the generator does all the braking and collects all the remaining kinetic energy: \(\tfrac12 \times 1600 \times 20.83^2 = 347\,\mathrm{kJ}\) [A1]

**Stored:** \(0.80 \times (305.6 + 347.2) = 522\,\mathrm{kJ}\) [M1] [A1] \(= 0.145\,\mathrm{kWh}\)

**Check.** The car started with 720 kJ, so 73% was saved. Braking more gently, at \(1.0\,\mathrm{m\,s^{-2}}\), would need only 48 kW at the start, inside the limit, and save the full 80%.
:::

## Impacts: impulse and momentum

When two things hit, the force between them is huge, short and complicated. You rarely know it. You do know the change of momentum.

:::def Impulse
The impulse of a force is the force multiplied by the time for which it acts, or the area under a force–time graph when the force varies. It equals the change in momentum of the body. Unit: N s.
:::

:::formula Impulse and average force
\[F_{\text{avg}}\,\Delta t = mv - mu\]
\(F_{\text{avg}}\) is the average resultant force, \(\Delta t\) the time it acts, \(u\) and \(v\) the velocities before and after (watch their signs: a bounce reverses one).
:::

For a given change of momentum, the force depends on the time you allow. That single idea is behind crumple zones, airbags, crash barriers, padded floors and the bend in your knees when you land.

:::html
<figure class="fig small"><svg viewBox="0 0 340 232" role="img" aria-label="Force against time for two impacts with equal areas. A stiff impact lasting 0.05 seconds peaks at 33 kilonewtons. A crumpling impact lasting 0.15 seconds peaks at 11 kilonewtons."><path class="f1" d="M44 196L47 179.4L50 163.1L53 147.1L56 131.6L59 116.8L62 102.9L65 90.1L68 78.3L71 67.9L74 58.9L77 51.4L80 45.4L83 41.1L86 38.5L89 37.7L92 38.5L95 41.1L98 45.4L101 51.4L104 58.9L107 67.9L110 78.3L113 90.1L116 102.9L119 116.8L122 131.6L125 147.1L128 163.1L131 179.4L134 196Z"/><path class="c1 sw2" d="M44 196L47 179.4L50 163.1L53 147.1L56 131.6L59 116.8L62 102.9L65 90.1L68 78.3L71 67.9L74 58.9L77 51.4L80 45.4L83 41.1L86 38.5L89 37.7L92 38.5L95 41.1L98 45.4L101 51.4L104 58.9L107 67.9L110 78.3L113 90.1L116 102.9L119 116.8L122 131.6L125 147.1L128 163.1L131 179.4L134 196"/><path class="f2" d="M44 196L53 190.5L62 185L71 179.7L80 174.5L89 169.6L98 165L107 160.7L116 156.8L125 153.3L134 150.3L143 147.8L152 145.8L161 144.4L170 143.5L179 143.2L188 143.5L197 144.4L206 145.8L215 147.8L224 150.3L233 153.3L242 156.8L251 160.7L260 165L269 169.6L278 174.5L287 179.7L296 185L305 190.5L314 196Z"/><path class="c2 sw2" d="M44 196L53 190.5L62 185L71 179.7L80 174.5L89 169.6L98 165L107 160.7L116 156.8L125 153.3L134 150.3L143 147.8L152 145.8L161 144.4L170 143.5L179 143.2L188 143.5L197 144.4L206 145.8L215 147.8L224 150.3L233 153.3L242 156.8L251 160.7L260 165L269 169.6L278 174.5L287 179.7L296 185L305 190.5L314 196"/><path class="ax" d="M44 196L326 196"/><path class="ax" d="M44 196L44 30"/><text class="tl" x="8" y="18">F / kN</text><text class="tl" x="130" y="40">stiff: peak 33 kN</text><text class="tl" x="228" y="130" text-anchor="middle">crumpling: 11 kN</text><path class="ax" d="M44 196L44 200"/><text class="ts" x="44" y="213" text-anchor="middle">0</text><path class="ax" d="M134 196L134 200"/><text class="ts" x="134" y="213" text-anchor="middle">0.05</text><path class="ax" d="M224 196L224 200"/><text class="ts" x="224" y="213" text-anchor="middle">0.1</text><path class="ax" d="M314 196L314 200"/><text class="ts" x="314" y="213" text-anchor="middle">0.15</text><text class="ts" x="312" y="228" text-anchor="middle">t / s</text></svg><figcaption>The same change of momentum, 1050 N s, delivered in 0.05 s and in 0.15 s. The two areas are equal; spreading the impulse over three times as long cuts the force to a third.</figcaption></figure>
:::

The curves are for a 75 kg crash-test dummy stopped from \(14\,\mathrm{m\,s^{-1}}\). The momentum change is \(75 \times 14 = 1050\,\mathrm{N\,s}\) in both cases. The average force is 21 kN over 0.05 s and 7 kN over 0.15 s. A real pulse has a peak well above its average (here by a factor of about 1.6), and it is the peak that does the damage.

When a car hits a wall, its front end folds up. You can estimate the average force from the **distance** instead of the time: the work done by the force removes the kinetic energy, \(F_{\text{avg}}s = \tfrac12 mu^2\).

:::eg A car of mass 1400 kg hits a solid wall at 50 km/h. Its front end crumples by 0.60 m while it stops. Estimate the average deceleration, the average force and the time of the impact.
**Speed:** \(50/3.6 = 13.89\,\mathrm{m\,s^{-1}}\) [B1]

**Deceleration** from \(v^2 = u^2 - 2as\) with \(v = 0\):
\(a = \dfrac{13.89^2}{2 \times 0.60} = 161\,\mathrm{m\,s^{-2}}\), about 16 times \(g\) [M1] [A1]

**Force:** \(F = ma = 1400 \times 160.8 = 225\,\mathrm{kN}\) [A1]

**Time:** \(\Delta t = \dfrac{2s}{u} = \dfrac{1.2}{13.89} = 0.0864\,\mathrm{s}\) [M1] [A1]

**Check with impulse:** \(225\,000 \times 0.0864 = 19\,400\,\mathrm{N\,s}\), which equals \(mu = 1400 \times 13.89\). A stiff front that crumpled only 0.10 m would need six times the force.
:::

The **crumple zone** is a part of a vehicle built to deform in a controlled way in a crash, so that the passenger compartment stops over a longer distance and time. The compartment itself is kept stiff, so that it stays the same shape around the people. Seat belts and airbags then do the same job for the body inside: they stretch or deflate to lengthen the time and spread the force over a large area.

:::story The car that was designed to fold
A car body that never bends sounds safe. But a rigid car stops in a very short distance, and passes a huge force to the people inside. The engineer Béla Barényi, working for Daimler-Benz, proposed a car body in three parts: a stiff middle for the passengers, with a front and rear designed to deform and absorb the energy of a crash. German patent 854157 for the idea was granted in 1952, and the 1959 Mercedes-Benz "tail fin" saloon was the first car body developed from it. Today a crumple zone is a normal part of a car, tested by crashing real ones.
:::

:::warn Average is not peak
A calculation with \(F_{\text{avg}}\) gives the average over the impact. Never call it the greatest force. A designer either measures the force–time curve or multiplies the average by a factor to allow for the peak.
:::

## When the force keeps changing

Drag grows with speed, so as a car or a falling load speeds up, the resultant force shrinks. The constant-acceleration formulas no longer work. Two ways forward are a step-by-step table and calculus.

:::def Terminal velocity
The steady velocity reached by a falling (or driven) body when the resisting force has grown to equal the driving force, so the resultant force and acceleration are zero.
:::

### Step by step

A supply package of mass 20 kg falls under a small parachute. Model the drag as \(D = 1.0v^2\), with \(D\) in newtons and \(v\) in \(\mathrm{m\,s^{-1}}\). The terminal velocity is found by setting drag equal to weight: \(1.0v^2 = 20 \times 9.81\), so \(v_t = 14.0\,\mathrm{m\,s^{-1}}\).

To find the speed on the way, pretend the acceleration stays constant for a short time \(\Delta t\), then work it out again.

:::key Step-by-step method
For each step: (1) find the forces at the current speed; (2) \(a = F/m\); (3) \(v_{\text{new}} = v + a\,\Delta t\). Smaller steps give better accuracy.
:::

With \(\Delta t = 0.5\,\mathrm{s}\), and \(a = 9.81 - D/20\):

| \(t\) / s | \(v\) at start | \(D\) / N | \(a\) | \(v\) at end |
|---|---|---|---|---|
| 0.0 | 0 | 0 | 9.81 | 4.91 |
| 0.5 | 4.91 | 24.1 | 8.61 | 9.21 |
| 1.0 | 9.21 | 84.8 | 5.57 | 11.99 |
| 1.5 | 11.99 | 144 | 2.62 | 13.30 |
| 2.0 | 13.30 | 177 | 0.96 | 13.78 |

Speeds are in \(\mathrm{m\,s^{-1}}\) and accelerations in \(\mathrm{m\,s^{-2}}\). Read the pattern: each step the drag is bigger, so the acceleration is smaller, and the speed creeps towards 14.0 without passing it.

For drag proportional to \(v^2\) there is also an exact answer for a start from rest: \(v = v_t\tanh(gt/v_t)\). The function tanh is the hyperbolic tangent, from Further Maths, \(\tanh x = \dfrac{e^x - e^{-x}}{e^x + e^{-x}}\). It starts at 0 and creeps up to 1, and your calculator has it on the hyp key.

:::proof Why \(v = v_t\tanh(gt/v_t)\) for drag \(kv^2\)
Write \(S = \tfrac12(e^x - e^{-x})\) and \(C = \tfrac12(e^x + e^{-x})\), so that \(\tanh x = S/C\).

Differentiating \(S\) gives \(C\), and differentiating \(C\) gives \(S\).

By the quotient rule, the derivative of \(\tanh x\) is \(\dfrac{C \times C - S \times S}{C^2} = 1 - \tanh^2 x\).

Now let \(v = v_t\tanh(gt/v_t)\). By the chain rule,
\[\frac{\mathrm dv}{\mathrm dt} = v_t \times \frac{g}{v_t} \times \left(1 - \tanh^2\frac{gt}{v_t}\right) = g\left(1 - \frac{v^2}{v_t^2}\right)\]

Multiply by \(m\): \(m\dfrac{\mathrm dv}{\mathrm dt} = mg - \dfrac{mg}{v_t^2}v^2\).

At terminal velocity \(kv_t^2 = mg\), so \(mg/v_t^2 = k\), and the right-hand side is \(mg - kv^2\). That is Newton's second law for this fall.

Also \(\tanh 0 = 0\), so \(v = 0\) at \(t = 0\).
:::

So the exact speed at 2.5 s is \(14.0 \times \tanh(1.751) = 13.2\,\mathrm{m\,s^{-1}}\), but the table gives 13.8. It is too high because each step uses the acceleration at the **start**, which is larger than the acceleration during the rest of the step. Halving \(\Delta t\) gives 13.5, closer. A computer takes thousands of tiny steps, and this is how most engineering simulations work.

### With calculus (A Level)

Write \(a = \dfrac{\mathrm dv}{\mathrm dt}\) and Newton's second law becomes a differential equation. If the resistance is proportional to speed, \(D = bv\) (a good model for slow motion through a thick fluid), then
\[m\frac{\mathrm dv}{\mathrm dt} = mg - bv\]
For a start from rest its solution is
\[v = \frac{mg}{b}\left(1 - e^{-bt/m}\right)\]

:::proof Solving \(m\,\mathrm dv/\mathrm dt = mg - bv\)
Separate the variables, with every \(v\) on one side and \(t\) on the other:
\[\frac{m}{mg - bv}\,\mathrm dv = \mathrm dt\]

Integrate both sides. The derivative of \(\ln(mg - bv)\) is \(-b/(mg - bv)\), so
\[-\frac mb\ln(mg - bv) = t + C\]

The logarithm exists because \(mg - bv > 0\) while the body is still speeding up.

At the start \(v = 0\) and \(t = 0\), so \(C = -\dfrac mb\ln(mg)\).

Put \(C\) back and multiply each side by \(-b/m\):
\[\ln(mg - bv) - \ln(mg) = -\frac{bt}{m}\]

Combine the logarithms and take the exponential of each side:
\[\frac{mg - bv}{mg} = e^{-bt/m}\]

So \(1 - \dfrac{bv}{mg} = e^{-bt/m}\), and rearranging for \(v\) gives the result.
:::

As \(t\) grows, the exponential dies away and \(v\) tends to the terminal value \(mg/b\). The time \(m/b\) is the **time constant**: after that long the speed has reached about 63% of its final value. [Linear motion under a variable force](#math.fm.variable) solves more cases of this kind, including drag proportional to \(v^2\).

:::eg A 0.050 kg ball sinks in oil. The drag is \(D = 0.20v\) (SI units) and upthrust is ignored. Find the terminal velocity, and the speed 0.50 s after release from rest.
**Terminal:** \(mg = bv_t\), so \(v_t = \dfrac{0.050 \times 9.81}{0.20} = 2.45\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Time constant:** \(\dfrac{m}{b} = \dfrac{0.050}{0.20} = 0.25\,\mathrm{s}\) [B1]

**Speed:** \(v = 2.4525\left(1 - e^{-0.50/0.25}\right) = 2.4525 \times 0.8647 = 2.12\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Check.** 0.50 s is two time constants, so the ball has reached 86% of its terminal velocity: reasonable, and below 2.45.
:::

:::board ESAT Physics
The ESAT Physics module takes \(g = 10\,\mathrm{N\,kg^{-1}}\). This course takes 9.81. In ESAT practice, use 10.
:::

## Motion in two directions: projectiles

A **projectile** is an object thrown or launched and then left to move under its weight alone. Parts flying off the end of a conveyor, water from a nozzle and a ball from a machine are all projectiles. If air resistance is ignored, the only force is the weight, straight down. So the two directions can be treated **separately**:

- **Horizontal:** no force, so the velocity stays the same: distance \(x = v_x t\).
- **Vertical:** constant acceleration \(g\) downwards, so use the usual equations of motion (as in [Projectiles and moments](#math.m.projectiles)).

The **time** \(t\) is the same for both, and it is the link between them.

:::key Components of a launch
A launch speed \(v\) at angle \(\theta\) above the horizontal has a horizontal component \(v\cos\theta\) and a vertical component \(v\sin\theta\). With upwards positive, after time \(t\) the horizontal distance is \(x = v\cos\theta\; t\) and the height is \(y = v\sin\theta\; t - \tfrac12 g t^2\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 350 300" role="img" aria-label="A conveyor tilted upwards releases a part, which follows a curved path down into a bin. The drop h is measured from the release point to the top of the bin, and x is the horizontal distance travelled. A small triangle shows the launch velocity v at angle theta split into v cos theta horizontally and v sin theta vertically."><path class="ln thick" d="M6.8 75.7L50 60"/><path class="c1 sw2 dash" d="M50 60Q170.2 16.3 290.4 240"/><circle class="fi" cx="50" cy="60" r="4"/><path class="ln thick" d="M245 240L245 268 335 268 335 240"/><text class="tl" x="290" y="259" text-anchor="middle">bin</text><path class="ln-m thin dash" d="M50 68L50 240"/><text class="tl" x="58" y="160">h</text><path class="ln-m thin dash" d="M50 240L240 240"/><path class="ln thin" d="M50 280L290.4 280"/><path class="ln thin" d="M50 275L50 285"/><path class="ln thin" d="M290.4 275L290.4 285"/><text class="tl" x="170.2" y="296" text-anchor="middle">x</text><path class="c2 sw2" d="M215 75L290.2 47.6" marker-end="url(#ahs)"/><path class="ln thin" d="M215 75L290.2 75" marker-end="url(#ahs)"/><path class="ln thin" d="M290.2 75L290.2 47.6" marker-end="url(#ahs)"/><text class="tl" x="248" y="52" text-anchor="middle">v</text><text class="tl" x="255" y="91" text-anchor="middle">v cos θ</text><text class="tl" x="295.2" y="66">v sin θ</text><path class="ln thin" d="M249 75A34 34 0 0 0 246.9 63.4"/><text class="tl" x="258" y="72.5" text-anchor="middle">θ</text></svg><figcaption>Parts leaving a tilted conveyor. Horizontal motion is steady and vertical motion has acceleration g; the time of flight links the two.</figcaption></figure>
:::

:::eg Parts leave a horizontal conveyor at \(1.5\,\mathrm{m\,s^{-1}}\), 0.80 m above the top of a bin. Find the time of flight and how far out they land.
The launch is horizontal, so the vertical velocity starts at zero.

**Vertical.** \(h = \tfrac12 g t^2\), so \(t = \sqrt{\dfrac{2h}{g}} = \sqrt{\dfrac{2 \times 0.80}{9.81}} = 0.404\,\mathrm{s}\). [M1] [A1]

**Horizontal.** \(x = v t = 1.5 \times 0.404 = 0.606\,\mathrm{m}\). [M1] [A1]

**Check.** Doubling the belt speed would double \(x\) but leave \(t\) unchanged, because the fall does not depend on the horizontal speed.
:::

:::eg The same parts now leave a belt tilted up at \(20^\circ\), at \(2.0\,\mathrm{m\,s^{-1}}\), from 0.60 m above the top of a bin. Where should the middle of the bin's opening go?
Components: \(v\cos\theta = 2.0\cos 20^\circ = 1.879\,\mathrm{m\,s^{-1}}\) and \(v\sin\theta = 0.684\,\mathrm{m\,s^{-1}}\). [M1]

**Vertical** (upwards positive). The parts finish 0.60 m below the start, so \(-0.60 = 0.684t - 4.905t^2\). [M1]

Rearranged, \(4.905t^2 - 0.684t - 0.60 = 0\), so \(t = \dfrac{0.684 + \sqrt{0.684^2 + 4 \times 4.905 \times 0.60}}{9.81} = 0.426\,\mathrm{s}\). [A1] (the negative root is rejected)

**Horizontal.** \(x = 1.879 \times 0.426 = 0.801\,\mathrm{m}\). [A1]

**Decision.** Put the middle of the opening about 0.80 m from the end of the belt, with a wide enough mouth: parts slide and bounce, so real landing spots spread.

**Check.** The tilted belt throws the parts further than the flat one (0.801 m against 0.606 m) although the drop is smaller, partly because it is faster and partly because they rise first.
:::

:::formula Launch and landing at the same height
\[T = \frac{2v\sin\theta}{g} \qquad R = \frac{v^2\sin 2\theta}{g}\]
\(T\) is the time of flight and \(R\) the horizontal range, only when the start and finish are level. For the belt above this gives \(T = 0.139\) s and \(R = 0.262\) m. The range is greatest at \(45^\circ\).
:::

Air resistance shortens real flights, most for light or fast objects, so test with the real parts.

## Spot the error

:::eg Spot the error: a car of mass 1000 kg travelling at 72 km/h stops in 40 m. Find the average braking force.
A student wrote this answer.

Line 1: \(u = 72\,\mathrm{m\,s^{-1}}\)
Line 2: kinetic energy \(= \tfrac12 \times 1000 \times 72^2 = 2.59\,\mathrm{MJ}\)
Line 3: \(F \times 40 = 2.59 \times 10^6\), so \(F = 64.8\,\mathrm{kN}\)

**Line 1 is the error: 72 is a speed in km/h, not \(\mathrm{m\,s^{-1}}\)** [B0]. The method in lines 2 and 3 is right, so each keeps its method mark, but both answers are wrong: line 2 [M1] [A0], line 3 [M1] [A0].

Correct working: \(u = 72/3.6 = 20\,\mathrm{m\,s^{-1}}\) [B1]
\(\tfrac12 \times 1000 \times 20^2 = 200\,\mathrm{kJ}\) [M1] [A1]
\(F = 200\,000/40 = 5.00\,\mathrm{kN}\) [M1] [A1]

Check: \(64.8\,\mathrm{kN}\) on a 1000 kg car means a deceleration of \(65\,\mathrm{m\,s^{-2}}\), more than six times \(g\). Tyres cannot do that, so the number should have rung an alarm.
:::

## Practice

:::try Practice
Q: A car of mass 1200 kg has a tractive force of 3000 N and a total resistance of 600 N. Find its acceleration and the time to reach \(20\,\mathrm{m\,s^{-1}}\) from rest.
A: \(a = (3000 - 600)/1200 = 2.0\,\mathrm{m\,s^{-2}}\), so \(t = 20/2.0 = 10\,\mathrm{s}\).
Q: A lift car of mass 750 kg accelerates downwards at \(0.80\,\mathrm{m\,s^{-2}}\). Find the tension in its cable.
A: \(mg - T = ma\), so \(T = 750 \times (9.81 - 0.80) = 6760\,\mathrm{N}\). Less than the weight of 7360 N, as it should be.
Q: An 8.0 kg block on a smooth table is joined by a light string over a smooth pulley to a 2.0 kg mass hanging freely. Find the acceleration and the tension.
A: For the system, \(2.0 \times 9.81 = 10a\), so \(a = 1.96\,\mathrm{m\,s^{-2}}\). The block alone: \(T = 8.0 \times 1.962 = 15.7\,\mathrm{N}\).
Q: A hoist lifts a 400 kg crate at a steady \(0.50\,\mathrm{m\,s^{-1}}\). The motor and gearbox are 75% efficient. Find the motor power.
A: Useful power \(= mgv = 400 \times 9.81 \times 0.50 = 1962\,\mathrm{W}\). Motor power \(= 1962/0.75 = 2.62\,\mathrm{kW}\).
Q: A van of mass 2000 kg stops from \(20\,\mathrm{m\,s^{-1}}\) in 32 m. Find the average braking force and the average deceleration.
A: \(F \times 32 = \tfrac12 \times 2000 \times 20^2\), so \(F = 12.5\,\mathrm{kN}\) and \(a = F/m = 6.25\,\mathrm{m\,s^{-2}}\).
Q: A stationary 0.16 kg ball is struck and leaves at \(30\,\mathrm{m\,s^{-1}}\). The contact lasts 5.0 ms. Find the average force.
A: \(F = \dfrac{0.16 \times 30}{0.0050} = 960\,\mathrm{N}\).
Q: A cyclist and bicycle have a total mass of 85 kg, \(C_{rr} = 0.0050\) and \(C_dA = 0.35\,\mathrm{m^2}\). Find the power needed at \(10\,\mathrm{m\,s^{-1}}\) on a level road in still air of density \(1.20\,\mathrm{kg\,m^{-3}}\).
A: Rolling \(= 0.0050 \times 85 \times 9.81 = 4.17\,\mathrm{N}\); drag \(= \tfrac12 \times 1.20 \times 0.35 \times 10^2 = 21.0\,\mathrm{N}\). Power \(= 25.17 \times 10 = 252\,\mathrm{W}\).
Q: A parcel slides from rest down a smooth chute that drops 1.8 m, then along a level floor with \(\mu = 0.40\). How far along the floor does it go?
A: Energy gives \(mgh = \mu mg d\), so \(d = h/\mu = 1.8/0.40 = 4.50\,\mathrm{m}\). The mass and the shape of the chute do not matter.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ A car of mass 900 kg accelerates at \(1.2\,\mathrm{m\,s^{-2}}\) on a level road against a resistance of 500 N. Calculate the power at the wheels at the instant when its speed is \(15\,\mathrm{m\,s^{-1}}\).
A: Tractive force \(F = ma + R = 900 \times 1.2 + 500\) [M1]
\(F = 1580\,\mathrm{N}\) [A1]
\(P = Fv = 1580 \times 15 = 23.7\,\mathrm{kW}\) [A1]
Q: [4 marks] ★★ (#phys.dynamics) A person of mass 70 kg stands on bathroom scales in a lift that is moving upwards. Calculate the force on the scales (a) when the lift speeds up at \(1.5\,\mathrm{m\,s^{-2}}\), (b) when it slows down at \(1.5\,\mathrm{m\,s^{-2}}\).
H: Draw the person alone: weight down, the push of the scales up.
H: Slowing down while moving up means the acceleration points downwards.
A: (a) \(N - mg = ma\), so \(N = 70 \times (9.81 + 1.5)\) [M1]
\(= 792\,\mathrm{N}\) [A1]
(b) \(N = 70 \times (9.81 - 1.5)\) [M1]
\(= 582\,\mathrm{N}\) [A1]
Q: [5 marks] ★★ (#eng.dynamics) A tractor of mass 3000 kg pulls a trailer of mass 5000 kg up a slope for which \(\sin\theta = 0.050\). The tractive force is 12.0 kN. The resistances are 900 N on the tractor and 1500 N on the trailer. Calculate the acceleration and the force in the tow bar.
H: Treat both vehicles as one system first; include the weight component of both.
H: Then draw the trailer alone: tow bar force up the slope; resistance and weight component down.
A: Whole system, up the slope positive:
\[\begin{aligned} 12\,000 &- 900 - 1500 \\ &- 8000 \times 9.81 \times 0.050 = 8000a \end{aligned}\] [M1]
\(a = 0.710\,\mathrm{m\,s^{-2}}\) [A1]
Trailer: \(T - 1500 - 5000 \times 9.81 \times 0.050 = 5000a\) [M1] [A1]
\(T = 7.50\,\mathrm{kN}\) [A1]
Q: [7 marks] ★★★ (#eng.dynamics) A 25 kg crate is on a ramp at 35° to the level, with \(\mu = 0.15\). A light rope runs from it up the ramp, over a light smooth pulley at the top, to an 8.0 kg mass hanging freely. (a) Show that the crate slides down the ramp. (b) Find the acceleration and the tension in the rope. (c) Find the smallest hanging mass that would hold the crate at rest.
H: Compare the crate's weight component with the hanging weight plus the greatest friction.
H: Once the crate slides down, friction acts up the ramp.
A: (a) Component down the ramp \(= 25 \times 9.81 \sin 35^\circ = 140.7\,\mathrm{N}\); \(N = 200.9\,\mathrm{N}\), so \(\mu N = 30.1\,\mathrm{N}\) [M1]
The most that can hold it back is \(78.5 + 30.1 = 108.6\,\mathrm{N}\), less than 140.7 N, so it slides down [A1]
(b) Crate: \(140.67 - 30.13 - T = 25a\). Hanging mass: \(T - 78.48 = 8.0a\) [M1]
Adding, \(32.06 = 33a\), so \(a = 0.971\,\mathrm{m\,s^{-2}}\) [A1]
\(T = 78.48 + 8.0 \times 0.9714 = 86.3\,\mathrm{N}\) [A1]
(c) At rest with the smallest mass, friction is \(\mu N\) up the ramp: \(9.81m + 30.13 = 140.67\) [M1]
\(m = 11.3\,\mathrm{kg}\) [A1]
Q: [5 marks] ★★ An electric bus of mass 12 000 kg stops 40 times a day from \(14\,\mathrm{m\,s^{-1}}\). Regenerative braking returns 60% of the kinetic energy to the battery. Electricity costs 25p per kWh. Calculate the money saved each day.
H: Find the energy recovered at one stop, then 40 stops, then change joules to kWh.
A: KE \(= \tfrac12 \times 12\,000 \times 14^2 = 1.176\,\mathrm{MJ}\) [M1] [A1]
Recovered each day: \(0.60 \times 1.176 \times 40 = 28.2\,\mathrm{MJ}\) [M1]
\(= 7.84\,\mathrm{kWh}\) [A1]
Saving \(= 7.84 \times 25 = 196\mathrm{p}\), about £1.96 [A1]
Q: [7 marks] ★★ (#eng.dynamics) Small parts leave a belt at \(2.5\,\mathrm{m\,s^{-1}}\), tilted up at \(30^\circ\), from 0.45 m above the top of a bin. Ignore air resistance. (a) Calculate the horizontal distance to where they land. (b) The belt is now set level at the same speed. Calculate the new distance.
H: Split the launch speed into two components first.
H: In the vertical direction, the parts end 0.45 m below the start.
A: (a) \(v\cos\theta = 2.165\,\mathrm{m\,s^{-1}}\) and \(v\sin\theta = 1.25\,\mathrm{m\,s^{-1}}\) [M1]
\(-0.45 = 1.25t - 4.905t^2\) [M1], so \(t = \dfrac{1.25 + \sqrt{1.25^2 + 4 \times 4.905 \times 0.45}}{9.81} = 0.456\,\mathrm{s}\) [A1]
\(x = 2.165 \times 0.456 = 0.987\,\mathrm{m}\) [A1]
(b) \(t = \sqrt{2 \times 0.45 / 9.81} = 0.303\,\mathrm{s}\) [M1] [A1], so \(x = 2.5 \times 0.303 = 0.757\,\mathrm{m}\) [A1]
Q: [8 marks] ★★★ (#eng.dynamics) An electric van has a mass of 3000 kg, \(C_{rr} = 0.011\) and \(C_dA = 2.1\,\mathrm{m^2}\). Its drive is 88% efficient and the battery holds 60 kWh of usable energy. The air density is \(1.20\,\mathrm{kg\,m^{-3}}\). (a) Calculate the tractive force needed at a steady \(25\,\mathrm{m\,s^{-1}}\) on a level road. (b) Calculate the power drawn from the battery. (c) Calculate the range. (d) Calculate the range at \(20\,\mathrm{m\,s^{-1}}\) and comment.
H: Add rolling resistance and drag for (a). Power from the battery is wheel power divided by efficiency.
H: For the range, every metre takes \(F_t/\eta\) joules from the battery, and 60 kWh is 216 MJ.
A: (a) Rolling resistance plus drag:
\[\begin{aligned} F_t &= 0.011 \times 3000 \times 9.81 \\ &\quad + \tfrac12 \times 1.20 \times 2.1 \times 25^2 \end{aligned}\] [M1]
\(F_t = 323.7 + 787.5 = 1110\,\mathrm{N}\) [A1]
(b) \(P = \dfrac{1111 \times 25}{0.88} = 31.6\,\mathrm{kW}\) [M1] [A1]
(c) Range \(= \dfrac{216 \times 10^6}{1111/0.88} = 171\,\mathrm{km}\) [M1] [A1]
(d) At \(20\,\mathrm{m\,s^{-1}}\), drag is 504 N and \(F_t = 828\,\mathrm{N}\), giving a range of 230 km [A1]
Driving more slowly increases the range by about a third, because drag depends on \(v^2\) (ignoring the power used by heating and electronics) [B1]
Q: [6 marks] ★★★ (#phys.dynamics) A pile driver drops a hammer of mass 500 kg from 2.0 m onto a pile (a post that is being hammered into the ground) of mass 300 kg. The two move together and drive the pile 80 mm into the ground. Calculate the average resistance of the ground.
H: There are three stages: a fall (energy), a collision (momentum) and a slowing down (energy).
H: In the last stage, gravity still does work on the pile and hammer as they move down.
A: Speed of hammer: \(\sqrt{2 \times 9.81 \times 2.0} = 6.26\,\mathrm{m\,s^{-1}}\) [B1]
Common speed: \(500 \times 6.264 = 800V\), so \(V = 3.92\,\mathrm{m\,s^{-1}}\) [M1] [A1]
\(R \times 0.080 = \tfrac12 \times 800 \times 3.915^2 + 800 \times 9.81 \times 0.080\) [M1] [A1]
\(R = 84.5\,\mathrm{kN}\) [A1]
Q: [7 marks] ★★★ (#eng.dynamics) A car of mass 1200 kg coasts in neutral. The total resistance in newtons is \(150 + 0.45v^2\). (a) It is travelling at \(30\,\mathrm{m\,s^{-1}}\) on a level road. Find its deceleration. (b) Use two steps of 5.0 s to estimate its speed 10 s later. (c) Find the angle of slope down which it would coast at a steady \(30\,\mathrm{m\,s^{-1}}\).
H: In each step, recalculate the resistance using the speed at the start of the step.
H: For steady speed, the part of the weight down the slope equals the resistance.
A: (a) \(a = \dfrac{150 + 0.45 \times 30^2}{1200} = 0.463\,\mathrm{m\,s^{-2}}\) [M1] [A1]
(b) After 5 s: \(v = 30 - 0.4625 \times 5 = 27.7\,\mathrm{m\,s^{-1}}\) [M1]
New deceleration \(= \dfrac{150 + 0.45 \times 27.69^2}{1200} = 0.412\,\mathrm{m\,s^{-2}}\), so after 10 s \(v = 25.6\,\mathrm{m\,s^{-1}}\) [A1]
(c) \(1200 \times 9.81 \sin\theta = 555\) [M1] [A1]
\(\theta = 2.70^\circ\) [A1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ Sand falls from a hopper on to a conveyor belt at 20 kg per second. The belt moves at a steady \(2.0\,\mathrm{m\,s^{-1}}\), and the sand lands with no horizontal velocity. (a) Find the extra force the motor must supply to keep the belt moving. (b) Find the extra power. (c) Find the rate at which the sand gains kinetic energy, and explain where the rest of the power goes.
H: In one second, 20 kg of sand changes its horizontal momentum. Force is the rate of change of momentum.
H: Think about what happens just after a grain lands: the belt is moving but the grain is not yet.
A: (a) \(F = \dfrac{\Delta p}{\Delta t} = 20 \times 2.0 = 40\,\mathrm{N}\) [M1] [A1]
(b) \(P = Fv = 40 \times 2.0 = 80\,\mathrm{W}\) [A1]
(c) Kinetic energy gained per second \(= \tfrac12 \times 20 \times 2.0^2 = 40\,\mathrm{W}\) [M1] [A1]
The other 40 W becomes heat: each grain slides on the belt while friction speeds it up to the belt's speed [B1]
Q: [6 marks] ★★★ An electric car has resistance to motion \((157 + 0.36v^2)\) newtons, and its heater and electronics draw a constant 2.0 kW. Ignore drive losses. (a) Show that the energy used per metre is \(E = 157 + 0.36v^2 + \dfrac{2000}{v}\). (b) Find the speed that gives the greatest range, and the energy per metre at that speed.
H: Power used is \(F v + 2000\). Energy per metre is power divided by speed.
H: Differentiate \(E\) with respect to \(v\) and set it to zero.
A: (a) Power \(= (157 + 0.36v^2)v + 2000\) [M1]
Energy per metre \(=\) power \(\div\) speed, which gives the expression [A1]
(b) \(\dfrac{\mathrm dE}{\mathrm dv} = 0.72v - \dfrac{2000}{v^2} = 0\) [M1]
\(v^3 = 2778\), so \(v = 14.1\,\mathrm{m\,s^{-1}}\) [A1]
\(E = 157 + 0.36 \times 14.06^2 + \dfrac{2000}{14.06} = 370\,\mathrm{J\,m^{-1}}\) [M1] [A1]
The second derivative is positive, so this is a minimum: driving slower than about 14 m/s wastes energy on the heater.
:::

:::quiz
? Two parts leave the end of a level belt at the same moment, one at 1 m/s and one at 3 m/s. Ignoring air resistance, which reaches the floor first?
- the faster one, because it covers more ground
- the slower one, because its path is shorter
+ neither: they land at the same time
- it depends on their masses
> Both start with no vertical velocity and fall with acceleration g, so the time is the same. The faster one lands three times as far out.

? A crate is pushed across a floor and then released while still moving. Which forces act on it afterwards?
+ Weight, normal force and friction
- Weight, normal force, friction and a forward force
- Weight, normal force, friction and the force ma
- Weight and normal force only
> Nothing pushes it forwards after release. Friction is the only horizontal force, and ma is its effect, not a force.

? A lift moving upwards is slowing down. The tension in its cable is
- equal to the weight of the lift
- greater than the weight of the lift
+ less than the weight of the lift
- zero
> The acceleration points downwards, so mg − T = ma and T = m(g − a).

? A car's speed doubles, with the same brakes and road. Its braking distance becomes
- the same
- twice as long
- eight times as long
+ four times as long
> d = u²/(2a), so the distance grows with the square of the speed. The thinking distance only doubles.

? A vehicle's speed doubles. The power needed to overcome drag alone becomes
- twice as large
- four times as large
+ eight times as large
- sixteen times as large
> Drag force is proportional to v², and power is force times speed, so power is proportional to v³.

? Two trucks couple together and roll on. Which is conserved in the coupling?
+ Momentum only
- Kinetic energy only
- Momentum and kinetic energy
- Neither momentum nor kinetic energy
> The coupling forces are internal and act equally and oppositely, so momentum is conserved. Some kinetic energy becomes heat and sound.

? An airbag reduces injury mainly because it
- reduces the change in the driver's momentum
+ lengthens the time over which the driver stops
- reduces the driver's kinetic energy before the crash
- increases the impulse on the driver
> The change of momentum is fixed by the speed and mass. A longer stopping time means a smaller force, spread over a larger area.

? A motor drives wheels through a gearbox that is 80% efficient. The wheels need 8 kW. The motor supplies
- 6.4 kW
- 8 kW
+ 10 kW
- 9.6 kW
> Divide by the efficiency: 8 / 0.80 = 10 kW. Multiplying would have the motor putting out less than the wheels receive.

? A step-by-step calculation of a falling body uses the acceleration at the start of each step. Compared with the true speed, its results are
- always too small
+ too large, because the acceleration falls during each step
- exact for any step size
- too large only after terminal velocity
> Drag grows during the step, so the true average acceleration is smaller than the starting value. Smaller steps reduce the error.
:::

:::checklist What you can now do
- [ ] I can draw a free-body diagram and a separate mass × acceleration diagram and write \(\sum F = ma\).
- [ ] I can analyse connected bodies, such as trailers, pulleys, lifts and counterweights, with friction.
- [ ] I can choose between force, energy and momentum methods and use more than one in a problem.
- [ ] I can find the tractive force and power of a vehicle with rolling resistance, gradient and drag, and choose a motor.
- [ ] I can find stopping distance and braking energy, and explain regenerative braking.
- [ ] I can use impulse and momentum for impacts and explain how crumple zones and airbags protect.
- [ ] I can handle a varying force with a step-by-step table or a differential equation.
- [ ] I can solve a projectile problem by splitting the launch velocity into horizontal and vertical components.
:::

## Limits of the model

- Bodies are treated as particles: they do not spin or tip over. Rotating wheels and engine parts also store energy, covered in [Rotating machinery](#eng.rotation).
- Friction, rolling resistance and drag coefficients are treated as constants. In reality they change with speed, temperature, surface and tyre pressure.
- Impacts are estimated by average forces. Crash engineers use finite element simulations to follow the folding metal.
- A first-year course goes on to motion in two and three dimensions, with polar coordinates and Coriolis effects.

:::recap
- Draw two diagrams: the forces, and the mass × acceleration. Then \(\sum F = ma\) in each direction.
- Connected bodies: one equation each; same \(a\), and same tension only over a light free pulley.
- Lift rope: \(T = m(g + a)\) accelerating up, \(m(g - a)\) accelerating down.
- Energy for distances and heights; momentum for collisions; impulse for short forces.
- Projectiles (no air resistance): horizontal velocity \(v\cos\theta\) is constant; vertical starts at \(v\sin\theta\) with acceleration \(g\) downwards; the time links them.
- \(F_t = ma + mg\sin\theta + C_{rr}mg\cos\theta + \tfrac12\rho C_dAv^2\), \(P = F_tv\); divide by efficiency to get motor power.
- The driving force is at most \(\mu N\) on the driven wheels (the limit at low speed) and \(P/v\) (at high speed).
- Braking distance \(u^2/(2a)\) grows as speed squared.
- \(F_{\text{avg}}\Delta t = mv - mu\): a longer time or distance means a smaller force.
- For varying forces, step: forces, then \(a\), then \(v + a\,\Delta t\). Terminal velocity when the resultant is zero.
:::

:::links
- watch: [Dynamics videos](https://efficientengineer.com/dynamics/) · The Efficient Engineer · short animated explanations of kinetics, energy and momentum
- practise: [Isaac Science](https://isaacscience.org/) · Isaac Science · mechanics problems with hints, from GCSE to university entry
- practise: [Engineering problem sets](https://i-want-to-study-engineering.org/) · I Want to Study Engineering · harder questions of the kind university applicants are asked
- practise: [OCR A Level Physics topic questions](https://www.savemyexams.com/a-level/physics/ocr/17/topic-questions/) · Save My Exams · forces, motion and momentum questions [paid]
- read: [Engineering Dynamics](https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/) · MIT OpenCourseWare · what a first university course in dynamics does next

Links checked 23 December 2026.
:::

Next: [Rotating machinery](#eng.rotation)

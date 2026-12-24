@chapter eng.control
@title Control systems and feedback
@level a2
@paper H404 section 6.4b (closed loop) · First-year and second-year degree: control
@time 9–11 hours
@summary A thermostat, a cruise control and a drone all compare what they want with what they have, and act on the difference. You will draw and reduce block diagrams, predict how a loop behaves, tune a PID controller, turn it into a program and learn why some loops shake themselves to pieces.

:::why
Almost every engineered system that must hold a value steady, or follow one, is a feedback loop. Get it right and a rocket lands upright. Get it slightly wrong and the same loop swings more and more wildly. The mathematics that separates the two is small enough to learn now.
:::

## Before you start

You need differential equations from [Differential equations](#math.p3.diffeq), the time constant from [The engineer's maths toolkit](#eng.maths), the damping ratio from [Vibrations](#eng.vibrations), sensors from [Sensors, actuators and instrumentation](#eng.sensors), motors from [Transformers, motors and generators](#eng.motors) and programs from [Microcontrollers and programming](#eng.micro).

:::try Warm-up
Q: (#eng.maths) A first-order sensor has a time constant of 2.0 s. What fraction of a step change has it shown after 2.0 s?
A: About 63% (\(1 - e^{-1}\)).
Q: (#eng.vibrations) What does a damping ratio \(\zeta = 1\) mean?
A: Critical damping: the fastest return to rest without any overshoot.
Q: (#math.p1.integ) Find \(\displaystyle\int_0^{3} 2\,\mathrm dt\).
A: \([2t]_0^3 = 6\): a constant added up over time grows steadily.
:::

## Open loop and closed loop

A toaster runs for a set time. It does not look at the bread. If the bread is thicker or the kitchen colder, the toast comes out wrong.

:::def Open-loop control
Control in which the output has no effect on the input: the controller acts on a plan and never checks the result.
:::

A heating thermostat measures the room and switches the boiler according to what it finds.

:::def Closed-loop (feedback) control
Control in which the output is measured and compared with the wanted value, and the difference is used to adjust the input.
:::

A cyclist holding a steady speed is a closed loop: the eyes or a speedometer report the speed, the brain compares it with the target, and the legs push harder or softer. A car's **cruise control** does the same with an engine. When the road climbs, the speed begins to fall, the controller sees the difference and opens the throttle.

The words are the same in every control book:

| Name | Symbol | Cruise control |
|---|---|---|
| reference or setpoint | \(r\) | wanted speed |
| output | \(y\) | actual speed |
| error | \(e = r - y\) | how far off |
| controller | \(C\) | the cruise computer |
| control signal | \(u\) | throttle setting |
| plant | \(G\) | engine and car |
| sensor | \(H\) | speedometer |
| disturbance | \(d\) | hill, headwind |

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Block diagram of a feedback loop. The reference r enters a summing junction with a plus sign. The error e goes to the controller C, whose output u is added to a disturbance d and goes to the plant G, giving output y. The output passes back through the sensor H to the summing junction with a minus sign."><path class="ln" d="M6 62L33 62" marker-end="url(#ahs)"/><text class="tl" x="12" y="53" text-anchor="middle">r</text><circle class="fp s-ink sw1" cx="44" cy="62" r="11"/><path class="ln thin" d="M36.2 54.2L51.8 69.8M51.8 54.2L36.2 69.8"/><path class="ln" d="M55 62L76 62" marker-end="url(#ahs)"/><text class="tl" x="65" y="53" text-anchor="middle">e</text><rect class="f1 s-ink sw1" x="76" y="44" width="52" height="36"/><text class="tl" x="102" y="66" text-anchor="middle">C</text><path class="ln" d="M128 62L157 62" marker-end="url(#ahs)"/><text class="tl" x="141" y="53" text-anchor="middle">u</text><circle class="fp s-ink sw1" cx="168" cy="62" r="11"/><path class="ln thin" d="M160.2 54.2L175.8 69.8M175.8 54.2L160.2 69.8"/><path class="ln" d="M168 16L168 51" marker-end="url(#ahs)"/><text class="tl" x="178" y="18">d, disturbance</text><path class="ln" d="M179 62L208 62" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="208" y="44" width="52" height="36"/><text class="tl" x="234" y="66" text-anchor="middle">G</text><path class="ln" d="M260 62L328 62" marker-end="url(#ahs)"/><text class="tl" x="310" y="53" text-anchor="middle">y</text><circle class="fi" cx="290" cy="62" r="2.8"/><path class="ln" d="M290 62L290 140"/><path class="ln" d="M290 140L196 140" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="144" y="122" width="52" height="36"/><text class="tl" x="170" y="144" text-anchor="middle">H</text><path class="ln" d="M144 140L44 140"/><path class="ln" d="M44 140L44 73" marker-end="url(#ahs)"/><text class="tl" x="32" y="92" text-anchor="end">−</text><text class="tl" x="28" y="79" text-anchor="end">+</text><text class="tl" x="102" y="36" text-anchor="middle">controller</text><text class="tl" x="234" y="36" text-anchor="middle">plant</text><text class="tl" x="170" y="176" text-anchor="middle">sensor</text></svg><figcaption>The standard feedback loop. The sensor's signal is subtracted from the reference; the difference, the error, drives the controller. The circle where r enters is the summing junction: it adds its inputs, each with the sign shown beside it. The second circle adds the disturbance to u.</figcaption></figure>
:::

Because the fed-back signal is **subtracted**, this is **negative feedback**: a too-large output makes a negative error, which pushes the output back down.

:::warn Positive feedback is not the good kind
If the fed-back signal were **added**, a small rise in output would push the output up further, and the system would run to a limit. Engineers use that on purpose in a few places (the Schmitt trigger) but never to hold a value steady.
:::

Feedback costs money (a sensor, a controller) and can go unstable. In return it fights disturbances and does not need the plant to be known exactly. A timed washing machine is open loop. One with a sensor that checks how dirty the water is, and rinses until it is clear, is closed loop.

James Watt fitted a spinning-ball **governor** to his steam engines from 1788: as the engine sped up, the balls swung out and closed the steam valve. James Clerk Maxwell's paper *On Governors* (1868) was one of the first to analyse such a loop mathematically.

### Signals with units

The blocks in a real loop change units. The sensor turns a speed into a voltage; the plant turns a throttle setting into a speed. The setpoint must be in the **same units as the sensor's output**, because the two are subtracted.

:::eg A motor speed sensor gives 20 mV per rad s⁻¹. The controller subtracts its signal from a setpoint voltage. What setpoint asks for 150 rad s⁻¹, and what error voltage means the motor is running 5 rad s⁻¹ slow?
**Setpoint.** \(150 \times 0.020 = 3.0\,\mathrm{V}\). [M1] [A1]

**Error voltage.** \(5 \times 0.020 = 0.10\,\mathrm{V}\). [A1]

**Check the range.** A 5 V system can ask for up to \(5.0/0.020 = 250\,\mathrm{rad\,s^{-1}}\). [B1] A motor that must go faster needs a sensor with a smaller gain, or the program must do the scaling in numbers.
:::

:::analogy
The cyclist again. **P** is pushing harder the further below your target you are. **I** is noticing that you have been slightly too slow for the last kilometre and adding a bit more for good measure. **D** is easing off because you are closing on the target quickly. A good rider does all three without thinking.
:::

## Block diagrams and how to reduce them

A **block** is a box that multiplies its input by a number (its **gain**). This is exact for the steady state, after everything has settled; for how things change in time you need differential equations, later.

- **Series** (one after another): gains multiply, \(G_1G_2\).
- **Parallel** (two paths added): gains add, \(G_1 + G_2\).
- **Feedback loop**: collapses to one block with the formula below.

:::formula Closed-loop gain
\[\frac{y}{r} = \frac{CG}{1 + CGH}\]
for negative feedback with forward path \(CG\) and feedback path \(H\).
:::

:::proof Why the closed-loop gain is CG/(1 + CGH)
The error is the reference minus the measured output: \(e = r - Hy\).

The output is the error through the controller and plant: \(y = CG\,e\).

Substitute: \(y = CG(r - Hy) = CG\,r - CGH\,y\).

Collect the \(y\) terms: \(y(1 + CGH) = CG\,r\), so \(\dfrac{y}{r} = \dfrac{CG}{1 + CGH}\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 292" role="img" aria-label="Three block diagrams in order. First, blocks C and G in series inside a loop with feedback H. Second, one block C G with feedback H. Third, a single block C G divided by 1 plus C G H between r and y."><text class="tl" x="8" y="12">1</text><path class="ln" d="M8 34L39 34" marker-end="url(#ahs)"/><text class="tl" x="16" y="26">r</text><circle class="fp s-ink sw1" cx="50" cy="34" r="11"/><path class="ln thin" d="M42.2 26.2L57.8 41.8M57.8 26.2L42.2 41.8"/><path class="ln" d="M61 34L82 34" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="82" y="19" width="44" height="30"/><text class="tl" x="104" y="38" text-anchor="middle">C</text><path class="ln" d="M126 34L154 34" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="154" y="19" width="44" height="30"/><text class="tl" x="176" y="38" text-anchor="middle">G</text><path class="ln" d="M198 34L300 34" marker-end="url(#ahs)"/><text class="tl" x="286" y="26">y</text><circle class="fi" cx="250" cy="34" r="2.8"/><path class="ln" d="M250 34L250 90"/><path class="ln" d="M250 90L162 90" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="118" y="75" width="44" height="30"/><text class="tl" x="140" y="94" text-anchor="middle">H</text><path class="ln" d="M118 90L50 90"/><path class="ln" d="M50 90L50 45" marker-end="url(#ahs)"/><text class="tl" x="36" y="64" text-anchor="end">−</text><text class="tl" x="8" y="120">2</text><path class="ln" d="M8 142L39 142" marker-end="url(#ahs)"/><text class="tl" x="16" y="134">r</text><circle class="fp s-ink sw1" cx="50" cy="142" r="11"/><path class="ln thin" d="M42.2 134.2L57.8 149.8M57.8 134.2L42.2 149.8"/><path class="ln" d="M61 142L110 142" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="110" y="127" width="60" height="30"/><text class="tl" x="140" y="146" text-anchor="middle">CG</text><path class="ln" d="M170 142L300 142" marker-end="url(#ahs)"/><text class="tl" x="286" y="134">y</text><circle class="fi" cx="250" cy="142" r="2.8"/><path class="ln" d="M250 142L250 198"/><path class="ln" d="M250 198L162 198" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="118" y="183" width="44" height="30"/><text class="tl" x="140" y="202" text-anchor="middle">H</text><path class="ln" d="M118 198L50 198"/><path class="ln" d="M50 198L50 153" marker-end="url(#ahs)"/><text class="tl" x="36" y="172" text-anchor="end">−</text><text class="tl" x="8" y="244">3</text><path class="ln" d="M8 262L74 262" marker-end="url(#ahs)"/><text class="tl" x="24" y="254">r</text><rect class="f1 s-ink sw1" x="74" y="238" width="182" height="48"/><text class="tl" x="165" y="256" text-anchor="middle">CG</text><path class="ln" d="M120 263L210 263"/><text class="tl" x="165" y="279" text-anchor="middle">1 + CGH</text><path class="ln" d="M256 262L318 262" marker-end="url(#ahs)"/><text class="tl" x="300" y="254">y</text></svg><figcaption>Reducing a loop in two steps: blocks in series multiply, then the feedback loop collapses into one block.</figcaption></figure>
:::

:::eg A loop has \(C = 5\), \(G = 4\) and \(H = 0.2\). Find the closed-loop gain. Repeat with \(C = 50\), then with the plant gain fallen to \(G = 3\). Compare with open loop.
**\(C = 5\).** \(CG = 20\), so \(y/r = 20/(1 + 20 \times 0.2) = 20/5\) [M1] \(= 4.00\) [A1]

**\(C = 50\).** \(y/r = 200/(1 + 40) = 4.88\) [A1]

**\(G\) falls to 3.** \(y/r = 150/(1 + 30) = 4.84\) [A1], a fall of 0.8%.

**Open loop**, the output would have fallen by 25%, the same as the plant. [B1]

**Check.** With a large loop gain \(CGH\), the closed-loop gain tends to \(1/H = 5\): the behaviour depends on the **sensor**, not the plant. That is the great strength of feedback, and why the sensor must be good.
:::

### What the loop does to disturbances and to a changing plant

Put a disturbance \(d\) between the controller and the plant, as in the first diagram. Then \(y = G(C e + d)\) and \(e = r - Hy\), so
\[y = \frac{CG}{1 + CGH}\,r + \frac{G}{1 + CGH}\,d\]
The second term says the loop divides the effect of the disturbance by \(1 + CGH\). Gain placed **before** the point where the disturbance enters is what fights it.

:::proof Why a plant change matters less in closed loop
Let \(T = \dfrac{CG}{1 + CGH}\). Differentiate with respect to \(G\):
\[\frac{\mathrm dT}{\mathrm dG} = \frac{C(1 + CGH) - CG \cdot CH}{(1 + CGH)^2} = \frac{C}{(1 + CGH)^2}\]

Divide by \(T/G = \dfrac{C}{1 + CGH}\):
\[\frac{\mathrm dT/T}{\mathrm dG/G} = \frac{1}{1 + CGH}\]

So a 10% change in the plant changes the closed-loop gain by only about \(10\%/(1 + CGH)\). This ratio is the **sensitivity** of the loop.
:::

:::eg A heated bath has a plant gain of 0.80 °C per % of power, a perfect sensor and a controller of 24% per °C. (a) By how much does a 25% change in plant gain (a part-empty bath) change the response? (b) A cold draught acts like −15% of power. What temperature change does it cause, with and without feedback?
**Loop gain.** \(CG = 24 \times 0.80 = 19.2\), so \(1 + CGH = 20.2\). [B1]

**(a)** The small-change rule gives about \(25/20.2 = 1.2\%\). [M1] An exact check with \(G = 0.60\): \(T = 14.4/15.4 = 0.935\) instead of \(19.2/20.2 = 0.950\), a fall of 1.6%. [A1]

**(b)** Open loop: \(0.80 \times 15 = 12\,\mathrm{°C}\) colder. [B1] Closed loop: \(12/20.2 = 0.59\,\mathrm{°C}\). [A1]

**Check.** The small-change rule and the exact figure differ because 25% is not small, but both show the loop shrinking the effect about twentyfold. [B1]
:::

Loops can be nested. Reduce the **inner** loop first, then treat it as one block inside the outer loop.

:::eg A motor drive has an inner loop: a gain of 10 with feedback 0.1. In series before it is a controller of gain 2, and an outer unity feedback (\(H = 1\)) wraps the whole. Find the overall gain.
**Inner loop.** \(10/(1 + 10 \times 0.1) = 5.0\). [M1] [A1]

**Series.** \(2 \times 5.0 = 10\). [B1]

**Outer loop.** \(10/(1 + 10) = 0.91\). [M1] [A1]

**Check.** The overall gain is below 1 and near it, as a unity-feedback loop with gain 10 should be.
:::

## On–off control with hysteresis

The simplest controller is a switch.

:::def On–off control
Control in which the actuator is either fully on or fully off, according to which side of the setpoint the output is.
:::

With a single threshold, noise makes the switch chatter on and off many times a second. So two thresholds are used, a little apart: **hysteresis**, as in the Schmitt trigger of [Op-amps and filters](#eng.opamps). The thermostat switches on below the lower value and off above the upper one.

:::eg A room cools towards 10 °C outside, and with the heater on would settle at 30 °C. Both behave as first-order systems with \(\tau = 30\) minutes. The thermostat turns on below 19.5 °C and off above 20.5 °C. Find the on and off times.
For a first-order change towards a target, \(t = \tau \ln\dfrac{\text{starting gap}}{\text{finishing gap}}\). [B1]

**Heating** from 19.5 to 20.5 towards 30: \(t = 30\ln(10.5/9.5) = 3.00\) min [M1] [A1]

**Cooling** from 20.5 to 19.5 towards 10: \(t = 30\ln(10.5/9.5) = 3.00\) min [A1]

**Per hour** the cycle is 6 minutes, so 10 starts an hour. [B1]

**Effect of a narrow band.** With thresholds 19.9 and 20.1, each time is \(30\ln(10.1/9.9) = 0.60\) min, giving 50 starts an hour. [B1]

**Decide.** A narrow band holds the temperature closer but wears the boiler and relay out faster. ±0.5 °C is a sensible compromise.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 246" role="img" aria-label="Graph of temperature against time in minutes. Starting at 16 degrees the temperature rises to 20.5, then falls to 19.5 and rises again, cycling between the two thresholds every 6 minutes. Bars under the graph show when the heater is on."><path class="ax" d="M46 177.2L46 14"/><path class="ax" d="M46 177.2L326 177.2"/><path class="ln-m thin dash" d="M46 40L322 40"/><path class="ln-m thin dash" d="M46 68L322 68"/><text class="ts" x="40" y="170" text-anchor="end">16</text><text class="ts" x="40" y="114" text-anchor="end">18</text><text class="ts" x="40" y="58" text-anchor="end">20</text><path class="ax" d="M46 177.2L46 181.2"/><text class="ts" x="46" y="195.2" text-anchor="middle">0</text><path class="ax" d="M115 177.2L115 181.2"/><text class="ts" x="115" y="195.2" text-anchor="middle">6</text><path class="ax" d="M184 177.2L184 181.2"/><text class="ts" x="184" y="195.2" text-anchor="middle">12</text><path class="ax" d="M253 177.2L253 181.2"/><text class="ts" x="253" y="195.2" text-anchor="middle">18</text><path class="ax" d="M322 177.2L322 181.2"/><text class="ts" x="322" y="195.2" text-anchor="middle">24</text><path class="c1 sw2" d="M46 166L57.1 153.5 68.3 141.5 79.4 129.8 90.6 118.5 101.7 107.5 112.9 96.9 124 86.6 135.2 76.7 146.3 67.1 157.5 57.8 168.6 48.7 179.8 40 182.7 42.4 185.5 44.9 188.4 47.3 191.3 49.6 194.2 52 197 54.4 199.9 56.7 202.8 59 205.7 61.3 208.6 63.5 211.4 65.8 214.3 68 217.2 65.6 220.1 63.1 222.9 60.7 225.8 58.4 228.7 56 231.6 53.6 234.4 51.3 237.3 49 240.2 46.7 243.1 44.5 246 42.2 248.8 40 251.7 42.4 254.6 44.9 257.5 47.3 260.3 49.6 263.2 52 266.1 54.4 269 56.7 271.9 59 274.7 61.3 277.6 63.5 280.5 65.8 283.4 68 286.2 65.6 289.1 63.1 292 60.7 294.9 58.4 297.8 56 300.6 53.6 303.5 51.3 306.4 49 309.3 46.7 312.1 44.5 315 42.2 317.9 40 318.2 40.3 318.6 40.6 318.9 40.9 319.3 41.2 319.6 41.5 319.9 41.7 320.3 42 320.6 42.3 321 42.6 321.3 42.9 321.7 43.2 322 43.5"/><text class="tl" x="52" y="14">θ / °C</text><text class="tl" x="326" y="211.2" text-anchor="end">t / min</text><text class="tl" x="160" y="30" text-anchor="middle">off above 20.5 °C</text><text class="tl" x="248" y="88" text-anchor="middle">on below 19.5 °C</text><path class="c2 sw3" d="M46 223L179.8 223"/><path class="c2 sw3" d="M214.3 223L248.8 223"/><path class="c2 sw3" d="M283.4 223L317.9 223"/><text class="tl" x="46" y="240">heater on</text></svg><figcaption>On–off control with hysteresis, computed for the room of the worked example. The heater runs on the thick bars.</figcaption></figure>
:::

On–off control is cheap and good enough for rooms, fridges and kettles. It can never settle: the output always oscillates. When a machine must hold a value smoothly, the controller has to vary its effort.

Real rooms also have **delay**: after the thermostat switches, the radiator goes on warming the room for a while. The temperature then sails past the threshold.

:::eg In the room above, after the heater is switched off the room goes on warming for 1.0 min, and after it is switched on the room goes on cooling for 1.0 min. Find the true highest and lowest temperatures.
**Highest.** Switch-off happens at 20.5 °C, but heating continues towards 30 °C for 1 min: \(\theta = 30 - (30 - 20.5)e^{-1/30}\) [M1] \(= 20.81\,\mathrm{°C}\). [A1]

**Lowest.** Switch-on happens at 19.5 °C, but cooling continues towards 10 °C for 1 min: \(\theta = 10 + (19.5 - 10)e^{-1/30}\) [M1] \(= 19.19\,\mathrm{°C}\). [A1]

**Result.** The swing is about ±0.8 °C, not the ±0.5 °C on the thermostat. [B1] Delay makes every on–off loop swing wider than its thresholds.
:::

## Where a plant model comes from

Before you can design a controller, you need to know how the plant behaves. You can measure it, or you can write its physics. A heated block with **heat capacity** \(C_h\) (J K⁻¹) and **thermal resistance** \(R_h\) to its surroundings (K W⁻¹), heated at \(P\) watts, stores what it does not lose:

\[C_h\frac{\mathrm d\theta}{\mathrm dt} = P - \frac{\theta}{R_h}\]

where \(\theta\) is its temperature above the surroundings, as in [Heat transfer](#eng.heat). Multiply by \(R_h\):

\[R_hC_h\frac{\mathrm d\theta}{\mathrm dt} + \theta = R_hP\]

This has exactly the form of the first-order plant below, with \(\tau = R_hC_h\) and gain \(K = R_h\). The same pattern appears for a motor's speed (inertia over friction and back e.m.f.) and for a tank drained through a small outlet.

:::eg An aluminium hotplate has a heat capacity of 600 J K⁻¹ and a thermal resistance of 0.50 K W⁻¹. Find its plant model for a heater of power \(P\), and the power needed to hold it 40 °C above the room.
**Time constant.** \(\tau = R_hC_h = 0.50 \times 600 = 300\,\mathrm{s}\). [B1]

**Gain.** \(K = R_h = 0.50\,\mathrm{°C\,W^{-1}}\). [B1]

**Model.** \(300\,\dot\theta + \theta = 0.50\,P\). [B1]

**Holding power.** In the steady state \(\dot\theta = 0\), so \(P = 40/0.50 = 80\,\mathrm{W}\). [M1] [A1]

**Decide.** A 100 W heater would hold it, but with little to spare for a cold draught. Choose 150 W so that the controller has room to act.
:::

## The first-order plant

Many plants, such as a heater in a room, a motor's speed or a tank filling through a drain, respond to an input gradually.

:::def Plant gain, \(K\)
The change in the steady output divided by the change in the input that caused it.
:::

A **first-order plant** obeys

\[\tau\frac{\mathrm dy}{\mathrm dt} + y = K u\]

where \(y\) is the change in output from its starting value and \(u\) the change in input. For a constant \(u\) it rises to \(Ku\) with time constant \(\tau\), as \(y = Ku\,(1 - e^{-t/\tau})\).

:::eg A heater is stepped from 0 to 40% power. The temperature rises from 20 °C to a steady 100 °C, passing 70.6 °C at 150 s. Find the plant gain and time constant.
**Gain.** \(K = \dfrac{100 - 20}{40} = 2.0\,\mathrm{°C}\) per % of power. [M1] [A1]

**Time constant.** The 63% point is \(20 + 0.632 \times 80 = 70.6\,\mathrm{°C}\), reached at \(\tau = 150\,\mathrm{s}\). [B1]

**Model.** \(150\,\dfrac{\mathrm dy}{\mathrm dt} + y = 2.0\,u\). This is called a **step test**, and it is how engineers find a plant before designing its controller.
:::

## Proportional control

The obvious controller pushes harder the further off you are.

:::def Proportional control
A controller whose output is proportional to the error: \(u = K_p e\). The constant \(K_p\) is the **proportional gain**.
:::

Put it round a first-order plant with a perfect sensor (\(H = 1\)) and a step in \(r\).

:::proof The closed-loop response with proportional control
The plant: \(\tau\dot y + y = Ku\), where \(\dot y = \mathrm dy/\mathrm dt\). The controller: \(u = K_p(r - y)\).

Substitute: \(\tau\dot y + y = KK_p r - KK_p y\).

Move the last term: \(\tau\dot y + (1 + KK_p)y = KK_p r\).

Divide by \(1 + KK_p\):
\[\frac{\tau}{1 + KK_p}\dot y + y = \frac{KK_p}{1 + KK_p}r\]

This is a first-order equation again, with a new time constant and a new final value.
:::

:::key Proportional control of a first-order plant
\[\tau_{cl} = \frac{\tau}{1 + KK_p} \qquad y_{ss} = \frac{KK_p}{1 + KK_p}r \qquad e_{ss} = \frac{r}{1 + KK_p}\]
Feedback makes the response **faster**, but leaves a **steady-state error**: the output settles short of the target.
:::

:::plot Proportional control of a first-order plant, time in units of τ. More gain: faster and closer to the target.
--f "0.5*(1-exp(-2*x))" --f "0.9*(1-exp(-10*x))" --label "KKp = 1" --label "KKp = 9" --x 0 4 --y 0 1.4 --hline 1 --xlabel "t / τ" --ylabel "y / r" --legend tr --alt "Two rising curves. With loop gain 1 the output levels off at 0.5 of the target over about two time constants. With loop gain 9 it levels off at 0.9 in under half a time constant. A dashed line marks the target at 1."
:::

Why is there an error? The heater needs some power to hold the higher temperature. With \(u = K_pe\), power only exists if \(e\) is not zero. A bigger \(K_p\) needs a smaller \(e\), but never zero.

:::eg The oven of the step test (\(K = 2.0\), \(\tau = 150\,\mathrm{s}\)) is given proportional control with \(K_p = 4.5\)% per °C and asked to warm by 50 °C. Find the new time constant, the final temperature rise and the initial control signal.
**Loop gain.** \(KK_p = 2.0 \times 4.5 = 9\). [B1]

**Time constant.** \(\tau_{cl} = 150/10 = 15\,\mathrm{s}\): ten times faster. [M1] [A1]

**Final rise.** \(y_{ss} = 50 \times 9/10 = 45\,\mathrm{°C}\), so the error is 5 °C (10%). [M1] [A1]

**Initial signal.** \(u = K_pe = 4.5 \times 50 = 225\%\). [B1]

**Check and decide.** The heater cannot give 225%. It runs flat out at 100% until the error is below \(100/4.5 = 22\,\mathrm{°C}\), so the start is slower than the model predicts. The model is only linear while the actuator is inside its limits. [B1]
:::

Feedback also resists a **disturbance**. Add \(d\) at the plant input (a cold draught, a load on a motor): \(\tau\dot y + y = K(K_p(r - y) + d)\). In the steady state \(\dot y = 0\), so

\[y_{ss} = \frac{KK_p r + Kd}{1 + KK_p}\]

A disturbance that would move an open-loop output by \(Kd\) now moves it only \(\dfrac{Kd}{1 + KK_p}\).

:::eg A motor's speed obeys \(0.5\,\dot y + y = 20u\) (speed in rad s⁻¹, \(u\) in volts). With \(K_p = 0.2\) V per rad s⁻¹ and a setpoint of 100 rad s⁻¹, find the time constant, the error, and the speed drop when a load acts like \(d = -1.0\) V, compared with open loop.
\(KK_p = 20 \times 0.2 = 4\). \(\tau_{cl} = 0.5/5 = 0.10\,\mathrm{s}\). [M1] [A1]
Error \(= 100/5 = 20\,\mathrm{rad\,s^{-1}}\): the speed is 80. [A1]
Load: the closed loop drops \(Kd/(1 + KK_p) = 20/5 = 4\,\mathrm{rad\,s^{-1}}\) [M1] [A1]. Open loop, it would drop \(20 \times 1.0 = 20\,\mathrm{rad\,s^{-1}}\). [B1]

**Decide.** Feedback cuts the effect of the load by five, but 20 rad s⁻¹ short of the setpoint is too much. Raise \(K_p\), or add integral action.
:::

:::warn More gain is not always better
In this simple model a huge \(K_p\) looks perfect. In a real loop there are other lags, delays and limits, and a large \(K_p\) makes it oscillate or go unstable, as the delay section shows.
:::

## Integral action

:::def Integral control
A controller term proportional to the **accumulated** error: \(u_i = K_i\displaystyle\int_0^t e\,\mathrm dt\).
:::

While any error remains, the integral keeps growing, so the control signal keeps changing. It can only stop changing when \(e = 0\). **Integral action removes steady-state error.** In the cruise control on a hill, the integral slowly adds throttle until the speed is right again.

A controller with proportional and integral terms is a **PI controller**.

:::proof PI control of a first-order plant
The plant: \(\tau\dot y + y = Ku\). The controller: \(u = K_p e + K_i\int e\,\mathrm dt\), with \(e = r - y\).

Differentiate both sides of the plant equation: \(\tau\ddot y + \dot y = K\dot u\), where \(\ddot y\) is the second derivative.

For \(t > 0\) the reference is constant, so \(\dot e = -\dot y\), and \(\dot u = K_p\dot e + K_i e = -K_p\dot y + K_i(r - y)\).

Substitute and collect:
\[\tau\ddot y + (1 + KK_p)\dot y + KK_i y = KK_i r\]

In the steady state the derivatives vanish, so \(y = r\) exactly: no steady-state error.
:::

This is the equation of a damped mass on a spring, from [Vibrations](#eng.vibrations). Comparing with \(\ddot y + 2\zeta\omega_n\dot y + \omega_n^2 y = \omega_n^2 r\):

\[\omega_n = \sqrt{\frac{KK_i}{\tau}} \qquad \zeta = \frac{1 + KK_p}{2\sqrt{\tau KK_i}}\]

Too much \(K_i\) makes \(\zeta\) small: the output **overshoots** and swings.

The example below uses two words. The **settling time** is how long the output takes to get within 2% of its final value and stay there, about \(4/(\zeta\omega_n)\). The **overshoot** is how far the output goes past its final value, as a percentage of the change. Both are explained, with the formula, in "Reading a step response" below.

:::eg For the motor above, keep \(K_p = 0.2\) and choose \(K_i\) for \(\zeta = 0.7\). Estimate the settling time.
\[\zeta = \frac{1 + KK_p}{2\sqrt{\tau KK_i}} = \frac{5}{2\sqrt{0.5 \times 20 K_i}} = 0.7\] [M1]
so \(\sqrt{10K_i} = 5/1.4 = 3.571\) and \(K_i = 1.28\) V per radian. [A1]

\(\omega_n = \sqrt{20 \times 1.28/0.5} = 7.14\,\mathrm{rad\,s^{-1}}\). [A1]

Settling time \(\approx 4/(\zeta\omega_n) = 4/(0.7 \times 7.14) = 0.80\,\mathrm{s}\). [M1] [A1]

**Check.** A standard second-order system with \(\zeta = 0.7\) overshoots about 5%, but a computer run of this loop gives about **14%**. The formula misses the \(K_p\) kick: at \(t = 0\) the controller jumps, so the speed starts rising with a slope that is not zero, while the standard response starts with zero slope. Always test a design by simulation.
:::

## Derivative action

:::def Derivative control
A controller term proportional to the **rate of change** of the error: \(u_d = K_d\dfrac{\mathrm de}{\mathrm dt}\).
:::

When the output is racing towards the target, the error is shrinking fast and the derivative term is negative: the controller eases off before it arrives. **Derivative action adds damping** and reduces overshoot.

A mass shows this cleanly. A slider of mass \(m\) on a spring of stiffness \(k\), with damping \(c\), pushed by a force \(u\), obeys \(m\ddot y + c\dot y + ky = u\). With \(u = K_p(r - y) - K_d\dot y\),

\[m\ddot y + (c + K_d)\dot y + (k + K_p)y = K_p r\]

so \(K_d\) simply adds to the damping, and \(K_p\) adds to the stiffness.

:::eg A slider has \(m = 1.0\) kg, \(c = 0.50\) N s m⁻¹ and \(k = 1.0\) N m⁻¹. Proportional gain is \(K_p = 8.0\) N m⁻¹. Find \(\zeta\) and the steady error, then choose \(K_d\) for \(\zeta = 0.70\).
\(\omega_n = \sqrt{(k + K_p)/m} = \sqrt{9.0} = 3.0\,\mathrm{rad\,s^{-1}}\). [B1]
P alone: \(\zeta = c/(2m\omega_n) = 0.50/6.0 = 0.083\), very lightly damped. [M1] [A1]
Steady state \(y = K_pr/(k + K_p) = 8r/9\), an error of 11%. [B1]
With \(K_d\): \(\zeta = (0.50 + K_d)/6.0 = 0.70\), so \(K_d = 3.7\,\mathrm{N\,s\,m^{-1}}\). [M1] [A1]

**Decide.** The swings are now well damped, but the 11% error remains: add integral action.
:::

The weakness of derivative action is **noise**. A tiny rapid jitter has a huge rate of change. A position noise of amplitude 0.01 m at 100 Hz has a slope of \(2\pi \times 100 \times 0.01 = 6.3\,\mathrm{m\,s^{-1}}\), which \(K_d = 3.7\) turns into a force jittering by 23 N. So derivative signals are filtered, or the term is left out.

:::tip Differentiate the measurement, not the error
When the setpoint jumps, \(\mathrm de/\mathrm dt\) jumps to a huge spike. Using \(-K_d\,\mathrm dy/\mathrm dt\) instead gives the same damping without the spike. Most real controllers do this.
:::

## The PID law

:::formula PID controller
\[u = K_pe + K_i\int_0^t e\,\mathrm dt + K_d\frac{\mathrm de}{\mathrm dt}\]
It is also written \(u = K_p\left(e + \dfrac{1}{T_i}\displaystyle\int_0^t e\,\mathrm dt + T_d\dfrac{\mathrm de}{\mathrm dt}\right)\), so \(K_i = K_p/T_i\) and \(K_d = K_pT_d\). \(T_i\) and \(T_d\) are the **integral time** and **derivative time**.
:::

| Term | Looks at | Effect | Danger |
|---|---|---|---|
| P | the present error | faster, smaller error | error remains; too much oscillates |
| I | the past (the total) | removes the error | overshoot, windup (see The controller as a program) |
| D | the trend (the rate) | damps | amplifies noise |

The units follow from the equation. If \(u\) is a voltage and \(e\) an angle in radians, \(K_p\) is V rad⁻¹, \(K_i\) is V rad⁻¹ s⁻¹ and \(K_d\) is V s rad⁻¹.

:::html
<figure class="fig small"><svg viewBox="0 0 340 356" role="img" aria-label="Two graphs of position against time in seconds for a step to 1. Both show P control with Kp 8, which oscillates and settles below the target at 0.89. The upper graph adds integral action, PI, which ends at 1 but oscillates even more. The lower graph shows PID, which overshoots by about 14 percent and settles on 1 in about 4 seconds."><text class="tl" x="40" y="14">P (solid) and PI (dashed)</text><path class="ax" d="M40 154L40 30"/><path class="ax" d="M40 154L326 154"/><path class="ln-m thin dash" d="M40 84L324 84"/><text class="ts" x="34" y="88" text-anchor="end">1</text><text class="ts" x="34" y="158" text-anchor="end">0</text><path class="ax" d="M40 154L40 158"/><text class="ts" x="40" y="171" text-anchor="middle">0</text><path class="ax" d="M134 154L134 158"/><text class="ts" x="134" y="171" text-anchor="middle">4</text><path class="ax" d="M228 154L228 158"/><text class="ts" x="228" y="171" text-anchor="middle">8</text><path class="ax" d="M322 154L322 158"/><text class="ts" x="322" y="171" text-anchor="middle">12</text><path class="c1 sw2" d="M40 154L44.2 145.4 48.5 123 52.7 94 56.9 66.9 61.2 48.9 65.4 44.1 69.6 52.7 73.8 71.2 78.1 93.7 82.3 113.8 86.5 126.1 90.8 128 95 119.9 99.2 104.8 103.5 87.5 107.7 72.8 111.9 64.6 116.1 64.4 120.4 71.7 124.6 83.9 128.8 97.1 133.1 107.8 137.3 113.1 141.5 112.2 145.8 105.9 150 96.2 154.2 86.1 158.4 78.5 162.7 75.1 166.9 76.6 171.1 82 175.4 89.7 179.6 97.2 183.8 102.6 188 104.6 192.3 103 196.5 98.4 200.7 92.4 205 86.8 209.2 83 213.4 81.9 217.7 83.6 221.9 87.4 226.1 92.1 230.3 96.2 234.6 98.8 238.8 99.3 243 97.7 247.3 94.6 251.5 91 255.7 87.9 260 86.2 264.2 86.1 268.4 87.6 272.6 90.1 276.9 92.8 281.1 95 285.3 96.2 289.6 96 293.8 94.7 298 92.7 302.3 90.7 306.5 89.1 310.7 88.3 315 88.6 319.2 89.7"/><path class="c2 sw2 dash" d="M40 154L44.2 145.3 48.5 122 52.7 91.3 56.9 61.8 61.2 41.6 65.4 35.8 69.6 45.1 73.8 66.2 78.1 92.7 82.3 116.9 86.5 132.2 90.8 134.8 95 124.5 99.2 104.7 103.5 81.4 107.7 61 111.9 49 116.1 48.2 120.4 58.4 124.6 76 128.8 95.9 133.1 112.5 137.3 121.2 141.5 120 145.8 109.7 150 93.6 154.2 76.3 158.4 62.7 162.7 56.2 166.9 58.4 171.1 68.1 175.4 82.3 179.6 96.9 183.8 107.7 188 112 192.3 108.8 196.5 99.5 200.7 86.8 205 74.3 209.2 65.6 213.4 62.8 217.7 66.3 221.9 74.9 226.1 86 230.3 96.3 234.6 103.1 238.8 104.5 243 100.6 247.3 92.5 251.5 82.8 255.7 74.2 260 68.9 264.2 68.3 268.4 72.3 272.6 79.6 276.9 87.9 281.1 95 285.3 98.9 289.6 98.7 293.8 94.7 298 88 302.3 80.8 306.5 75 310.7 72.1 315 72.7 319.2 76.6"/><text class="tl" x="40" y="186">P (solid) and PID (dashed)</text><path class="ax" d="M40 320L40 196"/><path class="ax" d="M40 320L326 320"/><path class="ln-m thin dash" d="M40 250L324 250"/><text class="ts" x="34" y="254" text-anchor="end">1</text><text class="ts" x="34" y="324" text-anchor="end">0</text><path class="ax" d="M40 320L40 324"/><text class="ts" x="40" y="337" text-anchor="middle">0</text><path class="ax" d="M134 320L134 324"/><text class="ts" x="134" y="337" text-anchor="middle">4</text><path class="ax" d="M228 320L228 324"/><text class="ts" x="228" y="337" text-anchor="middle">8</text><path class="ax" d="M322 320L322 324"/><text class="ts" x="322" y="337" text-anchor="middle">12</text><path class="c1 sw2" d="M40 320L44.2 311.4 48.5 289 52.7 260 56.9 232.9 61.2 214.9 65.4 210.1 69.6 218.7 73.8 237.2 78.1 259.7 82.3 279.8 86.5 292.1 90.8 294 95 285.9 99.2 270.8 103.5 253.5 107.7 238.8 111.9 230.6 116.1 230.4 120.4 237.7 124.6 249.9 128.8 263.1 133.1 273.8 137.3 279.1 141.5 278.2 145.8 271.9 150 262.2 154.2 252.1 158.4 244.5 162.7 241.1 166.9 242.6 171.1 248 175.4 255.7 179.6 263.2 183.8 268.6 188 270.6 192.3 269 196.5 264.4 200.7 258.4 205 252.8 209.2 249 213.4 247.9 217.7 249.6 221.9 253.4 226.1 258.1 230.3 262.2 234.6 264.8 238.8 265.3 243 263.7 247.3 260.6 251.5 257 255.7 253.9 260 252.2 264.2 252.1 268.4 253.6 272.6 256.1 276.9 258.8 281.1 261 285.3 262.2 289.6 262 293.8 260.7 298 258.7 302.3 256.7 306.5 255.1 310.7 254.3 315 254.6 319.2 255.7"/><path class="c2 sw2 dash" d="M40 320L44.2 312.8 48.5 297.3 52.7 280.1 56.9 265 61.2 253.5 65.4 245.9 69.6 241.7 73.8 239.9 78.1 239.9 82.3 240.8 86.5 242.1 90.8 243.5 95 244.8 99.2 245.8 103.5 246.6 107.7 247.2 111.9 247.6 116.1 247.9 120.4 248.1 124.6 248.3 128.8 248.4 133.1 248.6 137.3 248.7 141.5 248.8 145.8 248.9 150 249 154.2 249.1 158.4 249.2 162.7 249.3 166.9 249.3 171.1 249.4 175.4 249.5 179.6 249.5 183.8 249.6 188 249.6 192.3 249.7 196.5 249.7 200.7 249.7 205 249.7 209.2 249.8 213.4 249.8 217.7 249.8 221.9 249.8 226.1 249.8 230.3 249.9 234.6 249.9 238.8 249.9 243 249.9 247.3 249.9 251.5 249.9 255.7 249.9 260 249.9 264.2 249.9 268.4 249.9 272.6 250 276.9 250 281.1 250 285.3 250 289.6 250 293.8 250 298 250 302.3 250 306.5 250 310.7 250 315 250 319.2 250"/><text class="tl" x="328" y="351" text-anchor="end">t / s</text></svg><figcaption>A lightly damped 1 kg slider on a spring under three controllers. Solid: P only, in both panels. Dashed: PI above, PID below.</figcaption></figure>
:::

The top graph shows why integral action alone is not enough on a lightly damped plant: it removes the error but makes the swinging worse. Adding derivative action (\(K_p = 8\), \(K_i = 4\), \(K_d = 3.7\)) gives a smooth response with about 14% overshoot that settles in about 4 s.

## Choosing P, PI or PID

Not every loop needs all three terms. Fewer terms are easier to tune and harder to upset.

| Job | Usual choice | Reason |
|---|---|---|
| tank level, rough | P | a small error is acceptable |
| motor speed | PI | error must go; speed signals are noisy |
| oven temperature | PID | slow, delayed, overshoot matters |
| robot arm angle | PD or PID | must stop without overshoot |
| room heating | on–off | cheap, and a swing of 1 °C is fine |

:::eg A water tank's level controller may sit 2% away from its setpoint, the level sensor is noisy from ripples, and the valve can be set between 0 and 100%. Choose a controller and justify it.
**Error.** A small error is acceptable, so integral action is not essential. [B1]

**Noise.** Ripples make the derivative wild, so leave out D. [B1]

**Choose P control** (perhaps with a filtered sensor) [B1] with a gain high enough to meet the 2%: the error is \(1/(1 + KK_p)\), so \(KK_p \ge 49\). [M1] [A1]

**Check.** A gain that large may hit the valve's limits and can cause oscillation if the valve is slow. If so, use PI with a modest gain instead: the integral removes the error without needing \(KK_p = 49\). [B1]
:::

## Reading a step response

Engineers judge a loop by changing the setpoint suddenly and watching.

:::def Rise time
The time taken for the output to go from 10% to 90% of the way to its final value.
:::

:::def Percentage overshoot
The amount by which the first peak goes beyond the final value, as a percentage of the total change from the starting value to the final value.
:::

:::def Settling time
The time after which the output stays within a stated band (here 2% of the change) of its final value.
:::

The **steady-state error** is the setpoint minus the final value.

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Step response rising from 0, overshooting to 1.25 at 1.7 seconds and settling towards 1. Marked are the rise time from 10 percent to 90 percent, about 0.73 seconds, the overshoot of 25 percent, the settling time of 4.2 seconds into the 2 percent band and the final value 1."><path class="ax" d="M40 210L40 30"/><path class="ax" d="M40 210L328 210"/><path class="ax" d="M40 210L40 214"/><text class="ts" x="40" y="228" text-anchor="middle">0</text><path class="ax" d="M87 210L87 214"/><text class="ts" x="87" y="228" text-anchor="middle">1</text><path class="ax" d="M134 210L134 214"/><text class="ts" x="134" y="228" text-anchor="middle">2</text><path class="ax" d="M181 210L181 214"/><text class="ts" x="181" y="228" text-anchor="middle">3</text><path class="ax" d="M228 210L228 214"/><text class="ts" x="228" y="228" text-anchor="middle">4</text><path class="ax" d="M275 210L275 214"/><text class="ts" x="275" y="228" text-anchor="middle">5</text><path class="ax" d="M322 210L322 214"/><text class="ts" x="322" y="228" text-anchor="middle">6</text><text class="ts" x="34" y="84" text-anchor="end">1</text><text class="ts" x="34" y="214" text-anchor="end">0</text><text class="tl" x="40" y="20" text-anchor="middle">y</text><text class="tl" x="328" y="244" text-anchor="end">t / s</text><path class="ln-m thin dash" d="M40 77.4L326 77.4"/><path class="ln-m thin dash" d="M40 82.6L326 82.6"/><path class="c1 sw2" d="M40 210L47 204.6 54.1 190.5 61.2 170.6 68.2 147.8 75.2 124.4 82.3 102.5 89.3 83.5 96.4 68.3 103.5 57.2 110.5 50.3 117.5 47.3 124.6 47.5 131.6 50.2 138.7 54.7 145.8 60.3 152.8 66.2 159.8 72 166.9 77.2 174 81.5 181 84.7 188 86.9 195.1 88.1 202.2 88.4 209.2 87.9 216.2 86.9 223.3 85.6 230.3 84.1 237.4 82.6 244.4 81.3 251.5 80.1 258.6 79.1 265.6 78.5 272.6 78 279.7 77.9 286.8 77.9 293.8 78.1 300.8 78.4 307.9 78.8 314.9 79.2 322 79.5"/><path class="ln-m thin dash" d="M51.5 197L51.5 172"/><path class="ln-m thin dash" d="M85.8 93L85.8 172"/><path class="ln" d="M51.5 172L85.8 172"/><text class="tl" x="93.8" y="176">rise time</text><path class="c2 sw2" d="M120.6 47L120.6 80"/><text class="tl" x="128.6" y="39">overshoot 25%</text><path class="ln-m thin dash" d="M237.4 80L237.4 196"/><text class="tl" x="245.4" y="144">settling time</text><text class="tl" x="245.4" y="160">4.2 s</text></svg><figcaption>A step response with ζ = 0.4 and a natural frequency of 2 rad/s, with the four measures marked. The two close dashed lines are 2% above and below the final value.</figcaption></figure>
:::

For the standard second-order loop, the shape is fixed by \(\zeta\) and the speed by \(\omega_n\):

:::formula Standard second-order step response
\[\text{overshoot} = e^{-\pi\zeta/\sqrt{1 - \zeta^2}} \times 100\% \qquad t_{peak} = \frac{\pi}{\omega_n\sqrt{1 - \zeta^2}} \qquad t_{settle} \approx \frac{4}{\zeta\omega_n}\]
:::

:::proof Where the overshoot formula comes from
For \(0 < \zeta < 1\), released from rest, the response is
\[y = 1 - e^{-\zeta\omega_n t}\left(\cos\omega_d t + \frac{\zeta}{\sqrt{1 - \zeta^2}}\sin\omega_d t\right) \qquad \omega_d = \omega_n\sqrt{1 - \zeta^2}\]

Differentiating, the \(\cos\omega_dt\) terms cancel and
\[\frac{\mathrm dy}{\mathrm dt} = \frac{\omega_n}{\sqrt{1 - \zeta^2}}e^{-\zeta\omega_n t}\sin\omega_d t\]

The first peak is the first time after zero that \(\sin\omega_dt = 0\), which is \(\omega_dt = \pi\). There \(\cos\pi = -1\) and \(\sin\pi = 0\), so
\[y_{peak} = 1 + e^{-\zeta\omega_n\pi/\omega_d} = 1 + e^{-\pi\zeta/\sqrt{1 - \zeta^2}}\]
:::

The settling-time rule comes from the envelope \(e^{-\zeta\omega_nt}\), which falls to about 2% when \(\zeta\omega_nt = 4\).

| \(\zeta\) | 0.2 | 0.4 | 0.5 | 0.6 | 0.7 | 1 |
|---|---|---|---|---|---|---|
| overshoot | 53% | 25% | 16% | 9.5% | 4.6% | 0 |

:::eg A temperature loop is stepped from 20 °C to 60 °C. It peaks at 66.4 °C, 40 s after the step. Treating it as second order, find \(\zeta\), \(\omega_n\) and the settling time.
**Overshoot** \(= (66.4 - 60)/(60 - 20) = 16\%\). [M1] [A1] The base is the **change**, 40 °C, not the final value.
From the table, \(\zeta \approx 0.5\). [B1]

**Frequency.** \(\omega_d = \pi/t_{peak} = \pi/40 = 0.0785\,\mathrm{rad\,s^{-1}}\), and \(\omega_n = \omega_d/\sqrt{1 - 0.25} = 0.0907\,\mathrm{rad\,s^{-1}}\). [M1] [A1]

**Settling** \(\approx 4/(0.5 \times 0.0907) = 88\,\mathrm{s}\). [A1]

**Check.** The settling time is about twice the peak time, so only one or two visible swings follow the peak, as you expect for \(\zeta = 0.5\).
:::

:::eg A logger records a step from 0 to 50 units, sampled every second.

| \(t\)/s | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| \(y\) | 0 | 16 | 39 | 54 | 56 | 52 | 49 | 49.5 | 50 |

Estimate the final value, overshoot, rise time and 2% settling time.

**Final value.** The last readings approach 50. [B1]

**Overshoot.** The peak is 56, so \((56 - 50)/50 = 12\%\). [M1] [A1]

**Rise time.** 10% of the step is 5, reached at about \(5/16 = 0.31\,\mathrm{s}\). 90% is 45, between 2 s (39) and 3 s (54): \(2 + 6/15 = 2.4\,\mathrm{s}\). Rise time \(\approx 2.1\,\mathrm{s}\). [M1] [A1]

**Settling.** The 2% band is 49 to 51. The reading 52 at 5 s is outside it; from 6 s on every reading is inside. So it settles between 5 and 6 s. [B1]

**Check.** With only one sample a second, the true peak may be higher and the times are rough. Sample several times per rise time.
:::

## Delay, the main cause of instability

Turn the hot tap in a shower. Nothing changes for a few seconds, because the water has a length of pipe to travel. You turn further, then the scalding water arrives, you turn back hard, and it goes icy. You are a feedback loop with a delay, and you are oscillating.

:::def Dead time (delay), \(L\)
A time during which a change at the input produces no change at all at the output.
:::

A pipe with only delay shows the problem exactly. You watch the temperature \(y\), and every \(L\) seconds you set the tap to \(G\) times the error. The new temperature arrives one delay later:
\[y_n = G(r - y_{n-1})\]

:::proof When does a delayed loop settle?
A settled value \(y^*\) would satisfy \(y^* = G(r - y^*)\), so \(y^* = \dfrac{Gr}{1 + G}\).

Subtract this from the rule: \(y_n - y^* = G(r - y_{n-1}) - G(r - y^*) = -G\,(y_{n-1} - y^*)\).

So every delay the distance from \(y^*\) is multiplied by \(-G\): it changes sign and size. If \(G < 1\) it shrinks to zero. If \(G = 1\) it swings for ever. If \(G > 1\) the swings grow: **unstable**.
:::

With \(r = 1\):

| Step | \(G = 0.5\) | \(G = 1\) | \(G = 1.5\) |
|---|---|---|---|
| 1 | 0.500 | 1 | 1.50 |
| 2 | 0.250 | 0 | −0.75 |
| 3 | 0.375 | 1 | 2.63 |
| 4 | 0.313 | 0 | −2.44 |

### Recognising an unstable loop

A loop is **unstable** when a small disturbance produces a response that grows. In practice you see oscillations that get bigger, or an actuator slamming from one limit to the other, or a motor shaking. The usual causes are:

- **too much gain**: the correction overshoots by more than the error it was correcting;
- **too much integral**: the stored total keeps pushing after the target has passed;
- **delay** or slow sensors: the correction is based on old information;
- **a sign error**: a sensor or motor wired backwards turns negative feedback into positive, and the output runs straight to a limit.

The fix is to reduce the gains, shorten the delay (a faster sensor or a faster sampling rate) or correct the sign. A limit on the output does not make a loop stable; it only stops it growing without bound, leaving a steady oscillation.

So with delay, gain must be small, and a small gain means a large steady error. Integral action removes the error, but it must be slow. Every loop with delay, many lags or a slow computer has a largest gain it can stand.

To find that gain for a real plant, picture a small sine wave of angular frequency \(\omega\) going round the loop (\(\omega = 2\pi f\), in radians per second). Its **lag** is how far behind it has fallen, as an angle: one whole cycle is \(2\pi\). Follow the wave through each part.

**The delay.** The wave comes out \(L\) seconds late. In that time a wave moves on by \(\omega L\) radians, so the delay puts it \(\omega L\) radians behind. Its size does not change.

**The plant.** A first-order plant obeys \(\tau\dot y + y = Ku\). The RC low-pass filter of [Op-amps and filters](#eng.opamps) obeys \(RC\,\dot V_{out} + V_{out} = V_{in}\). The form is the same, with \(\tau\) in place of \(RC\), and an extra gain \(K\). The filter had gain \(1/\sqrt{1 + (f/f_b)^2}\) and lag \(\tan^{-1}(f/f_b)\), where \(f_b = 1/(2\pi RC)\). So \(f/f_b = 2\pi f RC = \omega RC\), which here is \(\omega\tau\). The plant therefore multiplies the size of the wave by \(K/\sqrt{1 + \omega^2\tau^2}\) and puts it \(\tan^{-1}\omega\tau\) radians behind.

**The controller.** Proportional control multiplies the size by \(K_p\) and adds no lag.

**The summing junction.** A lag of \(\pi\), half a cycle, turns a sine wave upside down. The subtraction at the junction turns it upside down again, so it comes back the right way up, in step with the wave that set off. It now reinforces itself.

The **loop gain** is how many times bigger the wave is after one trip: \(KK_p/\sqrt{1 + \omega^2\tau^2}\). If that is below 1, the wave still shrinks on every trip and dies away. If it is above 1, it grows.

So the edge of stability is at the frequency where the two lags add to \(\pi\) and the loop gain is exactly 1:

\[\omega L + \tan^{-1}\omega\tau = \pi \qquad \frac{KK_p}{\sqrt{1 + \omega^2\tau^2}} = 1\]

Work in radians. Solve the first equation for \(\omega\) by trying values, then the second for \(K_p\). This value of \(K_p\) is the **ultimate gain** \(K_u\), and the period of the steady oscillation is the **ultimate period** \(T_u = 2\pi/\omega\).

## Tuning a loop

**Tuning** means choosing \(K_p\), \(K_i\) and \(K_d\). A first simulation or calculation gets you close; the machine has the last word.

:::steps
1. Set \(K_i = K_d = 0\). Raise \(K_p\) until the response is quick but not badly oscillating.
2. Add \(K_i\) until the error disappears in a reasonable time.
3. Add \(K_d\) to cut overshoot, if the signal is not too noisy.
4. Change one gain at a time, and record each step response.
:::

:::eg Tune the slider of the derivative section (mass 1.0 kg, \(c = 0.50\), \(k = 1.0\)) by hand. The target: overshoot under 20% and no error.
**Step 1, P only.** \(K_p = 8\) gives \(\zeta = 0.083\): it swings wildly and stops at 89% of the target. [B1]

**Step 2, add D.** \(K_d = 3.7\) gives \(\zeta = 0.70\), a smooth approach, still with 11% error. [B1]

**Step 3, add I.** \(K_i = 4\) removes the error. A run shows about 14% overshoot and a settling time of about 4 s. [B1]

**Check the limit.** The loop must satisfy \((c + K_d)(k + K_p) > mK_i\) to stay stable: \(4.2 \times 9 = 37.8\), far above 4. [B1]

**Decide.** The targets are met. If the overshoot had been too high, reduce \(K_i\) first, since it is the slow term.
:::

That stability test comes from the third-order equation that PID gives on this plant: \(m\dddot y + (c + K_d)\ddot y + (k + K_p)\dot y + K_i y = K_i r\). For an equation \(a\lambda^3 + b\lambda^2 + c_1\lambda + d = 0\) with positive coefficients, the loop is stable only if \(bc_1 > ad\).

:::proof Where the edge of stability is
At the edge between dying and growing swings, the output swings for ever at some frequency \(\omega\), so \(\lambda = j\omega\) must be a root (\(j^2 = -1\)).

Substitute: \(-ja\omega^3 - b\omega^2 + jc_1\omega + d = 0\).

The real parts must cancel: \(b\omega^2 = d\), so \(\omega^2 = d/b\).

The imaginary parts must cancel: \(a\omega^3 = c_1\omega\), so \(\omega^2 = c_1/a\).

Both hold together only when \(d/b = c_1/a\), that is \(bc_1 = ad\). This is the only place where the loop can change from stable to unstable.

With \(d\) (here \(K_i\)) very small the loop is stable, and then \(bc_1 > ad\). So the stable side is \(bc_1 > ad\).
:::

A classic recipe, published by Ziegler and Nichols in 1942, uses the ultimate gain: with P only, raise \(K_p\) until the output oscillates steadily, note that gain \(K_u\) and the period \(T_u\), then set:

| Controller | \(K_p\) | \(T_i\) | \(T_d\) |
|---|---|---|---|
| P | \(0.5K_u\) | – | – |
| PI | \(0.45K_u\) | \(T_u/1.2\) | – |
| PID | \(0.6K_u\) | \(T_u/2\) | \(T_u/8\) |

:::eg An oven (\(K = 1\), \(\tau = 60\,\mathrm{s}\)) has a delay of 10 s. Its ultimate gain is \(K_u = 10.1\) and \(T_u = 37.6\,\mathrm{s}\). Find the Ziegler–Nichols PID gains, and judge them.
\(K_p = 0.6 \times 10.1 = 6.04\). [B1]
\(T_i = T_u/2 = 18.8\,\mathrm{s}\), so \(K_i = K_p/T_i = 0.32\,\mathrm{s^{-1}}\). [M1] [A1]
\(T_d = T_u/8 = 4.7\,\mathrm{s}\), so \(K_d = K_pT_d = 28\,\mathrm{s}\). [M1] [A1]

**Judge.** A simulation gives about 56% overshoot and a settling time of about 96 s. Those gains are lively. A gentler set, \(K_p = 4\), \(K_i = 0.05\), \(K_d = 20\), overshoots under 1% and settles in about 50 s. [B1]

**Decide.** Use Ziegler–Nichols as a starting point, then reduce the gains. For an oven, a big overshoot spoils the food.
:::

The next tool simulates the loop. Choose **oven** and set a delay of 10 s. Try proportional control first and find the gain at which the output never settles. Then try the two sets of gains above. Press **Disturbance** to add a load at half time.

:::html
<div class="widget" data-w="eng-pid" data-plant="oven" data-kp="4" data-ki="0.05" data-kd="20" data-delay="10"></div>
:::

You should have seen that the P-only loop oscillates more as \(K_p\) rises and grows without limit beyond about 10, that the integral term lifts the output to the target, and that the disturbance is pulled back towards the target when integral action is on.

:::eg Three P-only trials on the oven above gave the results in the table. Which gain would you keep, and what would you do next?

| \(K_p\) | Overshoot | Settling | Error |
|---|---|---|---|
| 2 | 0% | 52 s | 33% |
| 5 | 33% | 85 s | 17% |
| 9 | 92% | about 500 s | 10% |

**Kp = 9** gives the smallest error but it rings (oscillates before settling) for about 8 minutes, so it is too close to \(K_u = 10\). [B1]

**Kp = 2** is calm but stops at two thirds of the target. [B1]

**Keep** about 4 or 5 and **add integral action** to remove the error instead of pushing \(K_p\) higher. [B1] [B1]
Check the error values: \(1/(1 + 2) = 33\%\), \(1/6 = 17\%\), \(1/10 = 10\%\).
:::

## The controller as a program

A microcontroller does not run continuously. It samples every \(\Delta t\) seconds, computes, and holds the output until next time. The integral becomes a running total and the derivative a difference:

\[I_{k} = I_{k-1} + e_k\,\Delta t \qquad D_k = -\frac{y_k - y_{k-1}}{\Delta t}\]

:::def Integral windup
The integral growing very large while the actuator is stuck at its limit, so that the controller keeps pushing long after the error has changed sign.
:::

While a heater is at 100%, the error is still large and a naive integral grows and grows. When the target is reached, that stored total keeps the heater on and the temperature shoots far past. **Anti-windup** stops the integral growing while the output is at a limit.

This sketch is a complete PID loop. It runs every 0.1 s, uses the measurement for the derivative and stops winding up.

```
const float KP = 4, KI = 0.05, KD = 20;
const float SETPOINT = 60;       // °C
float integral = 0, lastY = 0;
unsigned long tLast = 0;

void setup() {
  pinMode(9, OUTPUT);
  lastY = readTempC();
  tLast = millis();
}

void loop() {
  unsigned long now = millis();
  if (now - tLast >= 100) {
    float dt = (now - tLast) / 1000.0;
    tLast = now;
    float y = readTempC();
    float e = SETPOINT - y;
    float d = -(y - lastY) / dt;
    lastY = y;
    float u = KP*e + KI*(integral + e*dt)
              + KD*d;
    if (u > 255) u = 255;        // limit
    else if (u < 0) u = 0;
    else integral += e * dt; // anti-windup
    analogWrite(9, (int) u);
  }
}
```

`readTempC()` is the function from [Microcontrollers and programming](#eng.micro), and `analogWrite` gives 0 to 255, so the gains here are in PWM counts per °C. `(int) u` turns `u` into a whole number by dropping the fraction. If \(u\) would leave 0 to 255, the total is not added. Note the first lines of `setup`: starting `lastY` at the first reading avoids a false derivative spike.

Trace the loop by hand with a simple case, to check that the code does what you meant.

:::eg The sketch's logic is run with \(K_p = 4\), \(K_i = 0.5\), \(K_d = 0\), limits 0 to 255, \(\Delta t = 1\) s and setpoint 60. The sensor reads 0, then 20, then 45. Find the outputs and the integral.
**Sample 1.** \(e = 60\). Trial \(u = 4 \times 60 + 0.5 \times (0 + 60) = 270\). [M1] It is above 255, so \(u = 255\) and the integral stays **0**. [A1]

**Sample 2.** \(e = 40\). \(u = 160 + 0.5 \times 40 = 180\). [M1] Within limits, so the integral becomes **40**. [A1]

**Sample 3.** \(e = 15\). \(u = 60 + 0.5 \times 55 = 87.5\), and the integral becomes **55**. [A1]

**Without anti-windup** the first sample would have left an integral of 60, and later outputs would be \(0.5 \times 60 = 30\) higher for no reason. [B1]
:::

Sampling is itself a small delay. A hand calculation shows what can go wrong.

:::eg A plant \(10\,\dot y + y = u\) has \(K_p = 4\), setpoint 50, and is computed with the simple update \(y_{k+1} = y_k + \dfrac{\Delta t}{10}(u_k - y_k)\). Find four steps with \(\Delta t = 1\), then with \(\Delta t = 5\).
**\(\Delta t = 1\).** \(u_0 = 4 \times 50 = 200\), \(y_1 = 0 + 0.1 \times 200 = 20\). [M1]
\(u_1 = 4 \times 30 = 120\), \(y_2 = 20 + 0.1 \times 100 = 30\). \(y_3 = 35\), \(y_4 = 37.5\). [A1] They approach 40, which is \(50 \times 4/5\). [B1]

**\(\Delta t = 5\).** \(y_1 = 100\), \(y_2 = -50\), \(y_3 = 175\). [M1] [A1] The swings grow. [B1]

**Why.** Each step multiplies the gap from 40 by \(1 - (\Delta t/10)(1 + 4)\), which is 0.5 when \(\Delta t = 1\) and \(-1.5\) when \(\Delta t = 5\). Sample fast compared with the closed-loop time constant (2 s here).
:::

A first control course goes much further using **Laplace transforms**, which turn differential equations like these into algebra, so that loops of any order can be designed with block diagrams. This chapter has not needed them.

:::story Minorsky and the helmsman
In 1922 the engineer Nicolas Minorsky published a study of how a ship could steer itself. He had noticed that a good helmsman responds not just to how far off course the ship is, but also to how long it has been off and how fast the heading is changing. Those are the proportional, integral and derivative terms. His ideas were tried on the US battleship New Mexico.
:::

:::exam Describing a controller's behaviour
State **what the term looks at** (present, total, rate), **what it improves** and **one cost**. "Integral action adds up the error, so it removes the steady-state error; it can cause overshoot" is a full answer. Then link to the case in the question.
:::

:::eg Spot the error: a loop with \(C = 20\), \(G = 0.5\), \(H = 1\) and negative feedback. Find the closed-loop gain.
A student wrote this.

Line 1: \(CGH = 20 \times 0.5 \times 1 = 10\)

Line 2: \(y/r = CG/(1 - CGH) = 10/(1 - 10)\)

Line 3: \(y/r = -1.11\)

Line 1 is correct [B1]. **Line 2 is wrong:** \(1 - CGH\) is for **positive** feedback. It earns [M0], so line 3 earns [A0].

Correct working: \(y/r = CG/(1 + CGH) = 10/11\) [M1]
\(= 0.91\) [A1]

A check: with negative feedback the output must be below \(1/H = 1\) and positive.
:::

:::try Practice
Q: Say whether each is open or closed loop: (a) a washing machine that runs a fixed programme; (b) one that rinses until a sensor reads clear water.
A: (a) open: the result is never checked. (b) closed: the measurement changes the action.
Q: Two blocks of gain 3 and 4 in series have a feedback path of 0.5. Find the closed-loop gain.
A: \(12/(1 + 12 \times 0.5) = 12/7 = 1.71\).
Q: A freezer's compressor turns on above −16 °C and off below −20 °C. Why not use one temperature, −18 °C?
A: With one threshold, small noise would switch the compressor rapidly on and off, wearing it out. The 4 °C gap (hysteresis) stops that.
Q: A plant with \(\tau = 40\,\mathrm{s}\) is controlled with \(KK_p = 3\). Find \(\tau_{cl}\) and the percentage error.
A: \(\tau_{cl} = 40/4 = 10\,\mathrm{s}\); error \(= 1/4 = 25\%\).
Q: A heater has \(u\) in % and error in °C. Give the units of \(K_i\) and \(K_d\).
A: \(K_i\): % per °C per second. \(K_d\): % second per °C.
Q: A setpoint is changed from 40 to 70. The output peaks at 76. Find the percentage overshoot.
A: \((76 - 70)/(70 - 40) = 20\%\).
Q: For a pure delay loop with \(G = 0.8\) and \(r = 1\), find the first four values of \(y\) and the value it settles to.
A: 0.800, 0.160, 0.672, 0.262, settling at \(0.8/1.8 = 0.444\).
Q: Describe the block diagram of a fridge's temperature loop. Say what the setpoint, controller, plant and sensor are, where the heat let in by opening the door enters, and which sign the feedback has at the summing junction.
A: The setpoint (say 4 °C) enters a summing junction with a plus sign. The sensor's signal enters it with a **minus** sign, so the junction gives the error. The error goes to the controller (the thermostat), which drives the plant: the compressor and the cold cabinet. The heat from the open door is a disturbance added between the controller and the output, at the input of the plant. The output, the cabinet temperature, goes back through the sensor (a thermistor) to the junction.
Q: The PID sketch is changed to a PI controller for a fan, with the fan speed in rev/min as `y`. Write the lines that compute `u`, limit it to 0 to 255 and stop the integral winding up.
A: `float u = KP*e + KI*(integral + e*dt);` then `if (u > 255) u = 255;` then `else if (u < 0) u = 0;` then `else integral += e*dt;`. The derivative line and `lastY` are no longer needed. The total grows only when the output is inside its limits.
Q: Explain what anti-windup prevents.
A: The integral growing while the actuator is at its limit, which would cause a large overshoot later.
Q: A loop has \(\zeta = 0.4\). What overshoot do you expect?
A: About 25%.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State the difference between open-loop and closed-loop control, and give one advantage of closed loop.
A: Open loop acts without measuring the output [B1]; closed loop compares the measured output with the setpoint and acts on the difference [B1]. Advantage: it corrects for disturbances and changes in the plant. [B1]
Q: [4 marks] ★ A controller of gain 20 drives a plant of gain 3, with sensor gain 0.1. Find the closed-loop gain and the value it would approach for a very large controller gain.
A: \(CG = 60\), \(y/r = 60/(1 + 6)\) [M1] \(= 8.57\) [A1]. As the loop gain grows, \(y/r \to 1/H\) [M1] \(= 10\) [A1]
Q: [6 marks] ★★ A motor with \(K = 5\) and \(\tau = 0.8\,\mathrm{s}\) has proportional control with \(K_p = 3\). (a) Find \(\tau_{cl}\) and the percentage steady-state error. (b) A disturbance \(d = -2\) acts at the plant input. Find the change in output.
H: Find \(KK_p\) first.
H: In the steady state the change is \(Kd/(1 + KK_p)\).
A: (a) \(KK_p = 15\) [B1], \(\tau_{cl} = 0.8/16 = 0.05\,\mathrm{s}\) [M1] [A1], error \(= 1/16 = 6.25\%\) [A1]
(b) \(\Delta y = 5 \times (-2)/16 = -0.625\) [M1] [A1]
Q: [6 marks] ★★ A position loop overshoots by 9.5% and first peaks 0.50 s after a step. Treating it as second order, find \(\zeta\), \(\omega_n\) and the settling time.
H: Use the table of overshoot against \(\zeta\).
H: \(\omega_d t_{peak} = \pi\).
A: \(\zeta \approx 0.6\) [B1]; \(\omega_d = \pi/0.50 = 6.28\,\mathrm{rad\,s^{-1}}\) [M1] [A1]
\(\omega_n = 6.28/\sqrt{1 - 0.36} = 7.85\,\mathrm{rad\,s^{-1}}\) [A1]
\(t_{settle} \approx 4/(0.6 \times 7.85) = 0.85\,\mathrm{s}\) [M1] [A1]
Q: [7 marks] ★★★ A carriage of mass 2.0 kg with viscous damping 3.0 N s m⁻¹ and no spring is positioned by \(u = K_p(r - y) - K_d\dot y\). With \(K_p = 50\) N m⁻¹: (a) choose \(K_d\) for \(\zeta = 0.70\); (b) explain why there is no steady-state error although there is no integral term; (c) find the error if a constant 5.0 N friction force opposes it.
H: Write the equation of motion and compare with the standard form.
H: At rest, what force must the controller supply?
A: (a) \(2\ddot y + (3 + K_d)\dot y + 50y = 50r\), so \(\zeta = (3 + K_d)/(2\sqrt{100})\) [M1]. \(\zeta = 0.7\) gives \(3 + K_d = 14\) [A1], \(K_d = 11\,\mathrm{N\,s\,m^{-1}}\) [A1]
(b) At rest the spring-free carriage needs no force to stay put, so the controller settles with \(u = 0\), which means \(e = 0\). [B1] The integration is already inside the plant: with no spring, a steady force keeps the carriage moving, so its position keeps adding up as long as \(u\) is not zero. It can only stay still when \(u = 0\). [B1]
(c) The controller must supply 5.0 N, so \(e = 5.0/50\) [M1] \(= 0.10\,\mathrm{m}\) [A1]
Q: [7 marks] ★★★ A water heater behaves as a first-order plant with \(K = 2.0\) and \(\tau = 20\,\mathrm{s}\), followed by a pipe that delays the water by \(L = 5.0\,\mathrm{s}\). (a) Show that at \(\omega = 0.343\,\mathrm{rad\,s^{-1}}\) the lags of the delay and the plant add to \(\pi\). (b) Find the ultimate gain and the ultimate period. (c) Find the Ziegler–Nichols settings \(K_p\) and \(T_i\) for a PI controller.
H: Work in radians. The lags are \(\omega L\) and \(\tan^{-1}\omega\tau\).
H: At the edge of stability \(KK_u = \sqrt{1 + \omega^2\tau^2}\).
A: (a) \(\omega L = 1.715\) and \(\tan^{-1}(0.343 \times 20) = \tan^{-1}6.86 = 1.426\) [M1]; the sum is 3.141, which is \(\pi\) to 3 significant figures. [A1]
(b) \(K_u = \sqrt{1 + 6.86^2}/2.0\) [M1] \(= 3.47\) [A1]; \(T_u = 2\pi/0.343 = 18.3\,\mathrm{s}\) [B1]
(c) \(K_p = 0.45K_u = 1.56\) [B1]; \(T_i = T_u/1.2 = 15.3\,\mathrm{s}\) [B1]
Q: [8 marks] ★★★ A plant \(25\,\dot y + y = 2u\) is controlled by \(u = 2\,(40 - y)\), updated every \(\Delta t = 2.5\) s with \(y_{k+1} = y_k + \dfrac{\Delta t}{25}(2u_k - y_k)\), from \(y_0 = 0\). (a) Find \(y_1\), \(y_2\), \(y_3\). (b) Find the value it tends to. (c) Find the largest \(\Delta t\) for which it does not oscillate with growing size.
H: Find the multiplier of the gap from the final value at each step.
A: (a) \(u_0 = 80\), \(y_1 = 16\) [M1] [A1]; \(u_1 = 48\), \(y_2 = 24\) [A1]; \(y_3 = 28\) [A1]
(b) \(y_{ss} = 40 \times 4/5 = 32\) [B1]
(c) Each step multiplies the gap by \(1 - \dfrac{\Delta t}{25}(1 + 4)\) [M1]. It stays bounded if this is above \(-1\) [M1], so \(\Delta t < 10\,\mathrm{s}\) [A1]
Q: [8 marks] ★★★ A greenhouse must be held at 22 °C. It has a heater that can be 0 to 100%, a slow temperature sensor and a long heating duct. (a) Compare on–off and PI control for this job. (b) Explain two problems the delay and the heater limit cause, and how the program handles each.
H: Think about what each controller does to the temperature over time.
H: The duct delay and the limit of 100% each have their own cure.
A: (a) On–off is cheap and needs no tuning [B1] but oscillates about the setpoint [B1]; PI holds the setpoint smoothly with no steady error [B1] but needs tuning [B1]
(b) Delay makes high gain unstable, so use modest gains [B1] [B1]; the limit causes integral windup, so stop integrating while the output is at 0 or 100% [B1] [B1]
:::

:::try Stretch for A*
Q: [5 marks] ★★★ A first-order plant (\(K = 4\), \(\tau = 2.0\,\mathrm{s}\)) has PI control with \(K_p = 0.50\). (a) Show that the loop cannot be unstable for any positive \(K_i\). (b) Find the \(K_i\) for critical damping.
H: Look at the signs of the coefficients of the auxiliary equation.
A: (a) The auxiliary equation is \(2\lambda^2 + 3\lambda + 4K_i = 0\) [M1]. Both coefficients are positive, so the roots have negative real parts (their sum is \(-1.5\) and product \(2K_i > 0\)) and every response dies away. [B1] [B1]
(b) Critical damping: \(3^2 = 4 \times 2 \times 4K_i\) [M1] so \(K_i = 9/32 = 0.28\,\mathrm{s^{-1}}\) [A1]
Q: [6 marks] ★★★ A plant is a delay of two sample steps: \(y_k = u_{k-2}\). The controller integrates: \(u_k = u_{k-1} + a(r - y_k)\). (a) Show that \(y_{k+2} = y_{k+1} + a(r - y_k)\). (b) Find the steady value of \(y\). (c) By solving \(\lambda^2 - \lambda + a = 0\), find the range of \(a\) for which the loop settles, and for which it does so without oscillating.
H: \(y_{k+2} = u_k\).
H: The loop settles if every root has size less than 1.
A: (a) \(y_{k+2} = u_k = u_{k-1} + a(r - y_k) = y_{k+1} + a(r - y_k)\) [M1] [A1]
(b) In the steady state the two \(y\) terms cancel: \(y = r\), so integral action removes the error despite the delay [B1]
(c) Real roots when \(a \le \tfrac14\), and both lie between 0 and 1 [M1]: settles without oscillating. For \(a > \tfrac14\) the roots are complex with \(\lvert\lambda\rvert^2 = a\) [M1], so it settles for \(a < 1\) and grows for \(a > 1\) [A1]
:::

:::quiz Quick quiz
? In a negative-feedback loop, the error is
+ the reference minus the measured output
- the reference plus the measured output
- the output minus the controller signal
> \(e = r - Hy\).
? Raising \(K_p\) in P control of a first-order plant
- removes the steady error completely
+ makes it faster and reduces the error
- makes the plant's time constant longer
> \(\tau_{cl} = \tau/(1 + KK_p)\) and the error is \(r/(1 + KK_p)\).
? Which term removes a steady-state error?
- derivative
- proportional
+ integral
> Only the integral keeps changing while any error remains.
? The main drawback of derivative action is that it
+ amplifies noise
- causes a steady error
- needs a very large integral time
> Rapid jitter has a large rate of change.
? A loop's output peaks at 130 on a change from 0 to 100. The overshoot is
- 23%
+ 30%
- 130%
> \((130 - 100)/100 = 30\%\).
? Which change most often turns a stable loop unstable?
- using a better sensor
- adding derivative action
+ adding delay
> Delay makes the correction arrive late, so it pushes the wrong way.
? A thermostat has hysteresis to
- save the cost of a sensor
+ stop rapid switching near the setpoint
- remove the temperature oscillation
> It separates the on and off thresholds, so noise cannot toggle it.
? Anti-windup is needed because
+ the actuator has limits while the integral has none
- the proportional term grows without limit
- the sensor reads slowly
> While the actuator is at a limit, the error persists and the integral would keep growing.
:::

:::checklist What you can now do
- [ ] I can compare open-loop and closed-loop control and draw block diagrams.
- [ ] I can reduce block diagrams and use \(CG/(1 + CGH)\).
- [ ] I can explain on–off control with hysteresis and find switching times.
- [ ] I can predict the time constant and steady error of a first-order plant with proportional control.
- [ ] I can explain integral and derivative action and write a PID law with its units.
- [ ] I can read rise time, overshoot, settling time and error from a step response and link them to ζ.
- [ ] I can tune a PID loop and recognise instability from too much gain or delay.
- [ ] I can turn a PID law into a short program with anti-windup.
:::

## Limits of the model

- Blocks as simple numbers hold only in the steady state; the time behaviour needs differential equations or Laplace transforms.
- Real plants have several lags, friction, backlash and dead zones, so simulated results are a guide.
- The sensor was taken as perfect and fast. Its own lag can destabilise a loop.
- Modern control adds state-space methods and observers, which first and second-year degree courses develop.

:::recap
- Open loop does not check the result; closed loop compares and corrects. Negative feedback subtracts.
- Series multiply, parallel add, a loop becomes \(CG/(1 + CGH)\). High loop gain gives about \(1/H\).
- On–off with hysteresis oscillates between thresholds; a narrower band switches more often.
- P on a first-order plant: \(\tau_{cl} = \tau/(1 + KK_p)\), error \(r/(1 + KK_p)\).
- I removes the error but can overshoot; D damps but amplifies noise. \(u = K_pe + K_i\int e\,\mathrm dt + K_d\,\mathrm de/\mathrm dt\).
- Overshoot \(e^{-\pi\zeta/\sqrt{1 - \zeta^2}}\), settling about \(4/(\zeta\omega_n)\).
- Delay and too much gain cause instability.
- In code: a running total, a difference, output limits and anti-windup, at a steady sampling time.
:::

:::links
- watch: [Control system videos](https://engineeringmedia.com/videos) · Brian Douglas · clear animated lessons on feedback, PID and stability
- read: [PID controller explained](https://pidexplained.com/pid-controller-explained/) · PID Explained · a second, practical account with examples
- read: [Analysis and design of feedback control systems](https://ocw.mit.edu/courses/2-14-analysis-and-design-of-feedback-control-systems-spring-2014/) · MIT OpenCourseWare · the next step, with Laplace transforms
- practise: [Problems](https://isaacscience.org/) · Isaac Science · differential equations and mechanics questions with hints
- explore: [Desmos](https://www.desmos.com/calculator) · plot step responses and change ζ to see the effect

Links checked 23 December 2026.
:::

Next: [The design process](#eng.design)

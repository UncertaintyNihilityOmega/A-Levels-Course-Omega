@chapter eng.maths
@title The engineer's maths toolkit
@level as
@paper First-year degree: engineering mathematics · BTEC Unit 1 (section A)
@time 6–8 hours
@summary The maths engineers use every week: splitting forces into components, rates and totals, the time constant, straight-line graphs from curved data, simultaneous equations, rotating arrows, and quick approximations you can trust.

:::why
You already know a lot of maths. An engineer uses a small part of it over and over, on quantities with units, to decide something: is this cable strong enough, how long until this sensor reads true, which part should I order? This chapter turns your school maths into that toolkit. Every later chapter leans on it.
:::

## Before you start

You need right-angled trigonometry from [Trigonometry](#math.p1.trig), logarithms from [Logarithms and exponentials](#math.p3.logs), and the idea of a derivative from [Differentiation](#math.p1.diff). The later sections also link to vectors, complex numbers, matrices and differential equations. You do not need to have studied those first.

:::try Warm-up
Q: (#math.p1.trig) A right-angled triangle has a hypotenuse of 10 cm and an angle of 30°. Find the side opposite that angle.
A: \(10 \sin 30^\circ = 5.0\,\mathrm{cm}\).
Q: (#math.p3.logs) Solve \(e^{-x} = 0.25\).
A: \(-x = \ln 0.25\), so \(x = \ln 4 = 1.39\).
Q: (#math.p1.diff) Find \(\dfrac{\mathrm dy}{\mathrm dx}\) when \(y = 5x^2 - 3x\).
A: \(\dfrac{\mathrm dy}{\mathrm dx} = 10x - 3\).
:::

## The engineer's loop

A maths exercise ends when you have a number. An engineering calculation ends when you have made a decision with it. Almost every worked example in this course follows the same loop.

:::steps
1. **Sketch** the situation and mark every quantity you know, with its unit.
2. **Model** it: say what you are ignoring (no friction, small angles, a light rope).
3. **Calculate**, carrying full accuracy and rounding only at the end.
4. **Check**: do the units work, does a limiting case give the obvious answer, is the size sensible?
5. **Decide**: choose a part, say whether it is safe, or say what to measure next.
:::

Step 4 is where beginners save their marks and engineers save their jobs. A crate that needs a force of 40 000 N to hold it on a gentle ramp is a mistake, and you should notice before anyone else does.

## Forces as components

A force has a size and a direction. You cannot add two forces by adding their sizes: two people pulling a box at 100 N each give 200 N only if they pull the same way. If they pull in opposite directions, the total is zero.

:::def Vector
A quantity with both size (magnitude) and direction, such as force, velocity or displacement. A quantity with size only, such as mass or temperature, is a **scalar**.
:::

:::def Component
The part of a vector along a chosen direction. For a force \(F\) at angle \(\theta\) to the x-axis, the components are \(F_x = F\cos\theta\) and \(F_y = F\sin\theta\).
:::

The trick is to replace every force by two forces at right angles. Components along the same axis add like ordinary signed numbers. Then you put the two totals back together.

:::key Resolving and recombining
1. Choose two axes at right angles and say which directions are positive.
2. Resolve each force: \(F\cos\theta\) along the axis the angle is measured from, \(F\sin\theta\) along the other.
3. Add each column, with signs: \(R_x = \sum F_x\) and \(R_y = \sum F_y\). (\(\sum\) means "add up all of these".)
4. The resultant has size \(R = \sqrt{R_x^2 + R_y^2}\) at angle \(\theta\) to the x-axis, where \(\tan\theta = \dfrac{R_y}{R_x}\).
:::

For vectors in three dimensions and their products, see [Vectors](#math.p3.vectors). Most first engineering problems live happily in two.

:::eg Three cables pull on a ring bolted to a wall. Measured anticlockwise from the horizontal x-axis they are 300 N at 0°, 200 N at 60° and 250 N at 135°. Find the single force that has the same effect.
**Sketch and resolve.** A table keeps the signs tidy. The 250 N force points up and to the left, so its x-component is negative.

| Force | x-component / N | y-component / N |
|---|---|---|
| 300 N at 0° | 300 | 0 |
| 200 N at 60° | \(200\cos 60^\circ = 100\) | \(200\sin 60^\circ = 173.2\) |
| 250 N at 135° | \(250\cos 135^\circ = -176.8\) | \(250\sin 135^\circ = 176.8\) |
| Total | 223.2 | 350.0 |

The two totals come from adding each column, keeping the signs. [M1] [A1]

**Recombine.**
\[R = \sqrt{223.2^2 + 350.0^2} = 415\,\mathrm{N}\] [M1] [A1]
\[\tan\theta = \frac{350.0}{223.2}, \qquad \theta = 57.5^\circ\] [A1]

**Check.** The three sizes add to 750 N, and the resultant must be less than that. Its direction lies among the directions of the three forces. Both are true.

**Decide.** The bolt must be chosen to carry 415 N at 57.5° to the horizontal, not 750 N.
:::

:::warn Vectors are not numbers
Adding the sizes (\(300 + 200 + 250 = 750\,\mathrm{N}\)) is the commonest error in the first weeks of any mechanics course. Resolve first, add each direction, then use Pythagoras.
:::

### Choosing axes to make the algebra short

The physics does not care which axes you use. Your algebra does. Put one axis along the direction in which something is unknown or along a surface, and fewer forces need resolving.

Take a block at rest on a slope. Three forces act on it: its weight \(W\) straight down, the normal force \(R\) from the surface, at right angles to it, and friction \(F\) up the slope.

:::html
<figure class="fig small"><svg viewBox="0 0 330 494" role="img" aria-label="A 500 newton block at rest on a 25 degree slope, drawn twice. First drawing: weight W downwards, normal force R at right angles to the slope and friction F up the slope, with horizontal and vertical axes. Second drawing: the same forces with axes along and across the slope, and the weight replaced by dashed components W sin 25 down the slope and W cos 25 into the slope."><text class="tl tb" x="165" y="16" text-anchor="middle">(a) axes horizontal and vertical</text><path class="ln thick" d="M40 180L266.6 74.3"/><path class="ln thin" d="M40 180L266.6 180"/><path class="ln thin" d="M80 180A40 40 0 0 0 76.3 163.1"/><text class="tl" x="92" y="172">25°</text><path class="fm s-ink sw1" d="M128.8 138.6L172.3 118.3L158.8 89.3L115.3 109.6Z"/><circle class="fi" cx="143.8" cy="113.9" r="3"/><path class="c3 sw2" d="M143.8 113.9L105.5 31.8" marker-end="url(#ahs)"/><text class="tl" x="97.5" y="33.8" text-anchor="end">R</text><path class="c2 sw2" d="M143.8 113.9L182.1 96.1" marker-end="url(#ahs)"/><text class="tl" x="188.1" y="92.1">F</text><path class="c1 sw2" d="M143.8 113.9L143.8 213.9" marker-end="url(#ahs)"/><text class="tl" x="152.8" y="213.9">W</text><path class="ln-m" d="M268 94L302 94" marker-end="url(#ahs)"/><path class="ln-m" d="M268 94L268 60" marker-end="url(#ahs)"/><text class="tl" x="310" y="99">x</text><text class="tl" x="268" y="52" text-anchor="middle">y</text><text class="tl tb" x="165" y="274" text-anchor="middle">(b) axes along and across the slope</text><path class="ln thick" d="M40 438L266.6 332.3"/><path class="ln thin" d="M40 438L266.6 438"/><path class="ln thin" d="M80 438A40 40 0 0 0 76.3 421.1"/><text class="tl" x="92" y="430">25°</text><path class="fm s-ink sw1" d="M128.8 396.6L172.3 376.3L158.8 347.3L115.3 367.6Z"/><circle class="fi" cx="143.8" cy="371.9" r="3"/><path class="c3 sw2" d="M143.8 371.9L105.5 289.8" marker-end="url(#ahs)"/><text class="tl" x="97.5" y="291.8" text-anchor="end">R</text><path class="c2 sw2" d="M143.8 371.9L182.1 354.1" marker-end="url(#ahs)"/><text class="tl" x="188.1" y="350.1">F</text><path class="c1 sw2 dash" d="M143.8 371.9L105.5 389.8" marker-end="url(#ahs)"/><path class="c1 sw2 dash" d="M143.8 371.9L182.1 454.1" marker-end="url(#ahs)"/><text class="tl" x="95.5" y="367.8" text-anchor="end">W sin 25°</text><text class="tl" x="190.1" y="456.1">W cos 25°</text><path class="ln-m" d="M268 352L298.8 337.6" marker-end="url(#ahs)"/><path class="ln-m" d="M268 352L253.6 321.2" marker-end="url(#ahs)"/><text class="tl" x="306.8" y="339.6">x</text><text class="tl" x="251.6" y="313.2" text-anchor="middle">y</text><text class="ts" x="165" y="236" text-anchor="middle">x: F cos 25° = R sin 25°</text><text class="ts" x="165" y="253" text-anchor="middle">y: R cos 25° + F sin 25° = W</text><text class="ts" x="165" y="470" text-anchor="middle">along: F = W sin 25°</text><text class="ts" x="165" y="487" text-anchor="middle">across: R = W cos 25°</text></svg><figcaption>The same block on the same slope. With horizontal and vertical axes both unknowns appear in both equations. With axes along and across the slope, only the weight needs resolving and each equation has one unknown.</figcaption></figure>
:::

In drawing (b) the unknowns \(R\) and \(F\) already lie along the axes. Only the weight is resolved, and each equation gives one unknown at once. You meet this again in [Statics: forces, moments and free-body diagrams](#eng.statics).

:::eg A 60 kg crate rests on a smooth ramp at 20° to the horizontal. A rope parallel to the ramp holds it. Find the tension in the rope and the normal force from the ramp.
**Model.** "Smooth" means no friction. The weight is \(W = mg = 60 \times 9.81 = 589\,\mathrm{N}\). Take axes along and across the ramp.

**Along the ramp:** the rope pulls up, the weight's component pulls down.
\[T = W \sin 20^\circ = 588.6 \times \sin 20^\circ = 201\,\mathrm{N}\] [M1] [A1]

**Across the ramp:**
\[R = W \cos 20^\circ = 588.6 \times \cos 20^\circ = 553\,\mathrm{N}\] [M1] [A1]

**Check the limits.** A flat floor (0°) would need \(T = 0\) and \(R = W\). A vertical wall (90°) would need \(T = W\) and \(R = 0\). The formulas do exactly that, so sine and cosine are the right way round.
:::

:::tip The limiting-case test
When you cannot remember whether a component is sine or cosine, imagine the angle is 0° or 90° and ask what the answer must be. It takes five seconds.
:::

## Rates and totals

Engineering is full of pairs of quantities where one is the **rate of change** of the other. A tank has a volume of water \(V\), and water flows in at a rate \(Q\). A battery holds a charge \(q\), and a current \(i\) carries it away.

:::def Rate of change
How fast a quantity changes, per unit time (or per unit length). It is the gradient of the graph of the quantity, written as a derivative such as \(\dfrac{\mathrm dV}{\mathrm dt}\).
:::

:::def Accumulation
The total change built up from a rate over an interval. It is the area under the graph of the rate, written as an integral such as \(\int Q\,\mathrm dt\).
:::

:::key The pairs you will meet
| Rate | is the derivative of | Total is the area under |
|---|---|---|
| velocity \(v = \dfrac{\mathrm ds}{\mathrm dt}\) | displacement \(s\) | \(v\) against \(t\) |
| acceleration \(a = \dfrac{\mathrm dv}{\mathrm dt}\) | velocity \(v\) | \(a\) against \(t\) |
| volume flow \(Q = \dfrac{\mathrm dV}{\mathrm dt}\) | volume \(V\) | \(Q\) against \(t\) |
| current \(i = \dfrac{\mathrm dq}{\mathrm dt}\) | charge \(q\) | \(i\) against \(t\) |
| power \(P = \dfrac{\mathrm dE}{\mathrm dt}\) | energy \(E\) | \(P\) against \(t\) |
| force \(F = \dfrac{\mathrm dW}{\mathrm dx}\) | work \(W\) | \(F\) against distance \(x\) |
:::

Read units to check which way you are going. A derivative **divides** units: litres become litres per second. An integral **multiplies** them: watts times seconds become joules.

The rules for powers of \(t\) are in [Differentiation](#math.p1.diff) and [Integration](#math.p1.integ). What matters here is knowing which one the question needs.

:::eg A lift's position above the ground floor during one journey is modelled by \(s = 0.5t^2 - \dfrac{t^3}{30}\) metres, for \(0 \le t \le 10\) seconds. Find its greatest speed, its greatest acceleration and the height it reaches.
**Velocity is the rate of change of position.**
\[v = \frac{\mathrm ds}{\mathrm dt} = t - \frac{t^2}{10}\] [M1] [A1]

**Acceleration is the rate of change of velocity:** \(a = 1 - \dfrac{t}{5}\) [B1]

**Greatest speed** is where \(a = 0\): \(t = 5\,\mathrm{s}\), giving \(v = 5 - 2.5 = 2.5\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Greatest acceleration** is at the start, \(t = 0\): \(a = 1.0\,\mathrm{m\,s^{-2}}\). At the end it is \(-1.0\,\mathrm{m\,s^{-2}}\), the braking. [B1]

**Height:** \(s(10) = 50 - 33.3 = 16.7\,\mathrm{m}\) [B1]

**Check.** \(v = 0\) at \(t = 0\) and at \(t = 10\): the lift starts and stops at rest. A comfortable lift keeps acceleration near \(1\,\mathrm{m\,s^{-2}}\), so the model is believable.
:::

:::eg A progressive suspension spring gets stiffer as it is squashed. Its force is \(F = 400x + 9000x^3\) newtons, with \(x\) in metres. Find the work needed to squash it by 0.10 m, and its stiffness there.
**Work is force accumulated over distance,** not force times distance, because the force changes.
\[W = \int_0^{0.10} (400x + 9000x^3)\,\mathrm dx = \Big[200x^2 + 2250x^4\Big]_0^{0.10}\] [M1]
\(W = 2.00 + 0.225 = 2.23\,\mathrm{J}\) [A1]

**Stiffness** is the rate of change of force with compression:
\[\frac{\mathrm dF}{\mathrm dx} = 400 + 27000x^2 = 670\,\mathrm{N\,m^{-1}}\] [M1] [A1]

**Check.** The force at 0.10 m is \(40 + 9 = 49\,\mathrm{N}\). A straight-line spring would need \(\tfrac12 \times 49 \times 0.10 = 2.45\,\mathrm{J}\). This spring needs less, because its force curve sags below the straight line all the way between the two ends.
:::

## Exponentials and the time constant

Pour a cup of tea and leave it. It cools fast at first, then more and more slowly, and creeps towards room temperature. A tank draining through a small pipe does the same. So does a capacitor charging through a resistor, a motor speeding up, and a thermometer put into hot water. One equation covers all of them.

:::def Exponential growth and decay
A change in which the rate is proportional to the amount present (growth) or to the amount still to go (decay). It is described by \(e^{kt}\) or \(e^{-kt}\).
:::

:::def Time constant, \(\tau\)
The time a first-order system (one in which the gap to the final value shrinks at a rate proportional to the gap itself) would take to finish its change if it carried on at its starting rate. In exactly one time constant, about 63% of the change has happened.
:::

:::formula The approach to a final value
\[y = y_\infty + (y_0 - y_\infty)\,e^{-t/\tau}\]
\(y_0\) is the starting value, \(y_\infty\) the final value (what \(y\) settles to), \(t\) the time and \(\tau\) the time constant, with the same unit as \(t\). The bracket \(y_0 - y_\infty\) is the gap at the start. The gap shrinks by the same factor in every equal time step.
:::

The fraction of the change that has happened after time \(t\) is \(1 - e^{-t/\tau}\). Learn the middle three rows of this table.

| Time | Change completed | Gap still left |
|---|---|---|
| \(\tau\) | 63% | 37% |
| \(2\tau\) | 86% | 14% |
| \(3\tau\) | 95% | 5% |
| \(4\tau\) | 98% | 2% |
| \(5\tau\) | 99% | 1% |

:::plot The fraction of a step change completed, against time measured in time constants.
--f "1-exp(-x)" --label "1 − e^(−t/τ)" --x 0 5.6 --y 0 1.25 --hline 1 --pt "1,0.632,63% at τ@se" --pt "3,0.950,95% at 3τ@se" --xlabel "t / τ" --ylabel "fraction" --legend tr
:::

Engineers use the table to think without a calculator. "The sensor has a time constant of half a second" means: within 5% after one and a half seconds, within 1% after two and a half.

Try the plotter. It draws \(y = 1 - e^{-x/a}\), so the slider \(a\) plays the part of \(\tau\) and \(x\) is the time. The other curve, \(y = 1 - e^{-x}\), stays still for comparison. Start with \(a = 1\), then slide to \(a = 2\): the curve has twice the time constant, so it takes twice as long to reach every level, but it ends at the same place.

:::html
<div class="widget" data-w="graph" data-fns="1 - exp(-x); 1 - exp(-x/a)" data-x="0,10" data-y="-0.1,1.2" data-params="a=1,0.2,4,0.1" data-labels="y = 1 − e⁻ˣ; y = 1 − e^(−x/a)"></div>
:::

You should have seen that changing \(\tau\) stretches the curve sideways and changes nothing else.

### Finding \(\tau\) from a measured curve

A data sheet may not give the time constant. You can measure it: change the input suddenly, record the output, and read \(\tau\) from the record.

:::key Three ways to measure a time constant
- **The 63% point.** Find the final value, work out 63.2% of the step, and read the time at which the curve reaches it.
- **The starting tangent.** Draw the tangent at \(t = 0\). It meets the final-value line at \(t = \tau\).
- **The log plot.** Plot \(\ln(\text{gap})\) against \(t\). The line has gradient \(-1/\tau\). This uses every reading, so it is the most reliable.
:::

For example, a heater's temperature rises from 20 °C and settles at 80 °C. The 63% point is \(20 + 0.632 \times 60 = 57.9\) °C. The time at which the record passes 57.9 °C is the time constant. Tangents drawn by eye are the least accurate method, because a small error in the slope moves the crossing a long way.

Some fields quote a **half-life** \(t_{1/2}\) instead: the time for the gap to halve. It is the same idea, with \(t_{1/2} = \tau\ln 2 = 0.693\,\tau\). A gap that halves every 8.0 s has \(\tau = 8.0/\ln 2 = 11.5\,\mathrm s\).

:::eg A temperature sensor has a time constant of 0.80 s. It is moved suddenly from a room-temperature bath into a hot one. How long must you wait until the reading is within 2% of the step?
**Within 2%** means the gap left is 0.02 of the whole step.
\[e^{-t/0.80} = 0.02\] [M1]

**Take natural logs:** \(-\dfrac{t}{0.80} = \ln 0.02\) [M1]
\(t = 0.80 \times \ln 50 = 3.13\,\mathrm{s}\) [A1]

**Check.** The table says 2% is left at about \(4\tau = 3.2\,\mathrm{s}\). Good.
:::

:::eg A cup of coffee at 85 °C stands in a room at 20 °C. After 5.0 minutes it is at 70 °C. Model the cooling as first order. Find the time constant and the total time until it reaches 40 °C.
**Model.** The gap to room temperature decays exponentially: \(\theta - 20 = (85 - 20)e^{-t/\tau}\).

**Use the reading.** \(70 - 20 = 65\,e^{-5.0/\tau}\), so \(e^{-5.0/\tau} = \dfrac{50}{65}\) [M1]
\[\tau = \frac{5.0}{\ln(65/50)} = 19.1\,\mathrm{min}\] [M1] [A1]

**Reach 40 °C.** The gap must be 20 °C: \(e^{-t/\tau} = \dfrac{20}{65}\) [M1]
\(t = \tau \ln\left(\dfrac{65}{20}\right) = 19.06 \times 1.179 = 22.5\,\mathrm{min}\) [A1]

**Check.** The first 15 °C of cooling took 5 minutes. The next 30 °C take 17.5 minutes, more than twice as long per degree, because a smaller gap drives slower cooling.
:::

:::warn Put only a ratio inside a logarithm
\(\ln 50\,\mathrm{s}\) means nothing: a logarithm needs a pure number. Always make a ratio of two quantities with the same unit first, such as \(\ln\dfrac{65}{20}\). The same rule applies to \(e^{-t/\tau}\): \(t\) and \(\tau\) must share a unit so that \(t/\tau\) has none.
:::

:::warn ln is not log
\(\ln\) is the logarithm to base \(e\), which undoes \(e^x\). On a calculator, \(\log\) means base 10. Using \(\log\) in a time-constant calculation makes the time 2.3 times too small.
:::

## Straight lines from curves

You measure how far a ruler bends when you hang a weight on its end, for several lengths. The points make a curve. Which curve? By eye you cannot tell \(x^2\) from \(x^3\). But you can tell a straight line from a curve, so the engineer's trick is to plot something that **should** be straight.

:::key Which axes make it straight
| Suspected law | Plot | Straight line has |
|---|---|---|
| power law \(y = Ax^n\) | \(\log y\) against \(\log x\) | gradient \(n\), intercept \(\log A\) |
| exponential \(y = Ae^{kx}\) | \(\ln y\) against \(x\) | gradient \(k\), intercept \(\ln A\) |

Take logs of both sides to see why: \(\log y = \log A + n\log x\) and \(\ln y = \ln A + kx\), each of the form \(Y = c + mX\).
:::

A graph with both axes logarithmic is called **log–log**. One with a logarithmic vertical axis only is **log–linear** (or ln–linear). The units rule still applies: strictly you plot \(\log(y/\mathrm{mm})\), the logarithm of the number of millimetres.

:::html
<figure class="fig small"><svg viewBox="0 0 340 300" role="img" aria-label="Log-log graph of tip deflection in millimetres against length in metres. Four points at 0.2, 0.4, 0.6 and 0.8 metres with deflections 0.097, 0.76, 2.62 and 6.10 millimetres lie on a straight line. A slope triangle from the first to the last point has a run of 0.602 and a rise of 1.80, both in decades."><path class="ax" d="M58 250L326 250"/><path class="ax" d="M58 250L58 20"/><path class="ln-m thin" d="M58 250L58 255"/><text class="ts" x="58" y="268" text-anchor="middle">0.1</text><path class="ln-m thin" d="M136.9 250L136.9 255"/><text class="ts" x="136.9" y="268" text-anchor="middle">0.2</text><path class="ln-m thin" d="M215.7 250L215.7 255"/><text class="ts" x="215.7" y="268" text-anchor="middle">0.4</text><path class="ln-m thin" d="M261.9 250L261.9 255"/><text class="ts" x="261.9" y="268" text-anchor="middle">0.6</text><path class="ln-m thin" d="M320 250L320 255"/><text class="ts" x="320" y="268" text-anchor="middle">1</text><path class="ln-m thin" d="M53 221.1L58 221.1"/><text class="ts" x="48" y="225.1" text-anchor="end">0.1</text><path class="ln-m thin" d="M53 125.1L58 125.1"/><text class="ts" x="48" y="129.1" text-anchor="end">1</text><path class="ln-m thin" d="M53 29.1L58 29.1"/><text class="ts" x="48" y="33.1" text-anchor="end">10</text><path class="c1 sw2" d="M136.9 222.4L294.6 49.7"/><circle class="fi" cx="136.9" cy="222.4" r="3.5"/><circle class="fi" cx="215.7" cy="136.5" r="3.5"/><circle class="fi" cx="261.9" cy="84.9" r="3.5"/><circle class="fi" cx="294.6" cy="49.7" r="3.5"/><path class="ln-m thin dash" d="M136.9 222.4L294.6 222.4"/><path class="ln-m thin dash" d="M294.6 222.4L294.6 49.7"/><text class="tl" x="215.7" y="215.4" text-anchor="middle">run 0.602</text><text class="tl" x="287.6" y="160" text-anchor="end">rise 1.80</text><text class="tl" x="192" y="292" text-anchor="middle">length L / m (log scale)</text><text class="tl" x="66" y="20">deflection δ / mm (log scale)</text></svg><figcaption>Tip deflection of a cantilever against its length, both on log scales. The points lie on a straight line, so the law is a power law, and the slope of the line is the power.</figcaption></figure>
:::

On a log scale, equal distances mean equal **ratios**. The gap from 0.1 to 1 is the same as from 1 to 10. Each such factor of ten is called a **decade**.

:::eg A student loads a thin steel strip clamped at one end (a cantilever) with the same weight at different lengths. The tip moves down 0.097 mm at \(L = 0.20\,\mathrm{m}\) and 6.10 mm at \(L = 0.80\,\mathrm{m}\). The points between fit a straight line on log–log axes. Find the law \(\delta = AL^n\).
**Gradient** from the two ends of the line:
\[n = \frac{\log 6.10 - \log 0.097}{\log 0.80 - \log 0.20} = \frac{\log(6.10/0.097)}{\log 4}\] [M1]
\(n = \dfrac{1.799}{0.602} = 2.99\) [A1]

So \(n = 3\) to the accuracy of the readings. Beam theory agrees: \(\delta = \dfrac{PL^3}{3EI}\), which you will meet in [Bending stress and deflection](#eng.bending).

**Constant.** With \(n = 3\), use the point at 0.80 m: \(A = \dfrac{6.10}{0.80^3} = 11.9\,\mathrm{mm\,m^{-3}}\) [M1] [A1]

**Check** at the other end: \(11.9 \times 0.20^3 = 0.095\,\mathrm{mm}\), close to the measured 0.097.

**Use it.** At 1.0 m the deflection would be about 12 mm. Doubling the length of any such cantilever multiplies the deflection by \(2^3 = 8\).
:::

:::eg A capacitor is left to discharge and its voltage is read every 10 s: 9.00, 5.46, 3.31 and 2.01 V. Show that the decay is exponential and find the time constant.
**Plot \(\ln V\) against \(t\).** The values are:

| \(t\) / s | 0 | 10 | 20 | 30 |
|---|---|---|---|---|
| \(\ln(V/\mathrm V)\) | 2.197 | 1.697 | 1.197 | 0.698 |

[M1]

Each 10 s takes away the same amount, 0.50, so the points lie on a straight line: the decay is exponential. [A1]

**Gradient** \(k = \dfrac{0.698 - 2.197}{30} = -0.0500\,\mathrm{s^{-1}}\) [M1]

Since \(V = V_0 e^{-t/\tau}\), the gradient is \(-1/\tau\), so \(\tau = 20\,\mathrm{s}\) [A1]

**Check.** After 20 s the voltage should be 37% of 9.00, which is 3.31 V. It is.
:::

## Simultaneous equations and matrices

When two or more unknowns are tied together, you get one equation per condition and solve them together. Cable tensions, currents in circuit loops and forces in truss joints all work this way.

A weight of 600 N hangs from a small ring held by two cables. One goes up and to the left at 30° to the horizontal, the other up and to the right at 45°. The ring does not move, so the forces balance in both directions.

\[\begin{aligned} T_1 \cos 30^\circ - T_2 \cos 45^\circ &= 0 \\ T_1 \sin 30^\circ + T_2 \sin 45^\circ &= 600 \end{aligned}\]

:::key Two equations, two unknowns
- **Elimination:** make one unknown's coefficient the same in both equations, then subtract or add.
- **Matrix form:** \(\mathbf{A}\mathbf{x} = \mathbf{b}\), where \(\mathbf{A}\) holds the coefficients, \(\mathbf{x}\) the unknowns and \(\mathbf{b}\) the right-hand sides.
- **Matrix times column:** take each row times the column and add. With unknowns \(x_1\) and \(x_2\), row one of the matrix below gives \(ax_1 + bx_2\) and row two gives \(cx_1 + dx_2\), so each row of \(\mathbf{A}\mathbf{x} = \mathbf{b}\) is one of your equations.
- For \(\mathbf{A} = \begin{pmatrix}a & b\\ c & d\end{pmatrix}\), the determinant is \(\det\mathbf{A} = ad - bc\) and, if it is not zero,
  \[\mathbf{x} = \frac{1}{ad - bc}\begin{pmatrix}d & -b\\ -c & a\end{pmatrix}\mathbf{b}\]
:::

:::def Determinant of a 2 × 2 matrix
The number \(ad - bc\). If it is zero, the two equations have no unique solution: they say the same thing, or they contradict each other.
:::

Matrices and their inverses are covered in [Matrices: algebra, determinants and inverses](#math.fm.matrices). Here they are a bookkeeping tool: the same pattern works for 50 unknowns on a computer.

:::eg Find the two cable tensions for the 600 N weight above.
**Write the matrix equation.**
\[\begin{pmatrix}\cos 30^\circ & -\cos 45^\circ\\ \sin 30^\circ & \sin 45^\circ\end{pmatrix}\begin{pmatrix}T_1\\ T_2\end{pmatrix} = \begin{pmatrix}0\\ 600\end{pmatrix}\] [M1]

**Determinant:** \(\cos 30^\circ \sin 45^\circ + \cos 45^\circ \sin 30^\circ = 0.9659\) [A1]

**Invert and multiply.** Because the first right-hand side is zero, only the second column of the inverse matters:
\[T_1 = \frac{600 \cos 45^\circ}{0.9659} = 439\,\mathrm{N}, \qquad T_2 = \frac{600 \cos 30^\circ}{0.9659} = 538\,\mathrm{N}\] [M1] [A1]

**Check.** Horizontally, \(439 \cos 30^\circ = 380\) and \(538 \cos 45^\circ = 380\). The steeper cable carries more, which makes sense: it is doing more of the holding up.

**Decide.** If the cable is rated for 500 N, the 45° one is overloaded. Change the angle or the cable.
:::

Flat cables are dangerous. Put both cables at only 5° to the horizontal and each must carry \(\dfrac{600}{2\sin 5^\circ} = 3440\,\mathrm{N}\), nearly six times the weight. Near 0° the determinant is nearly zero, and a tiny vertical component must hold the whole load.

For three or more unknowns, let a computer do the arithmetic. In Python, the NumPy library solves \(\mathbf{Ax} = \mathbf{b}\) with one call, `numpy.linalg.solve(A, b)`. Your job is to set up the equations correctly and to check the answer.

## First-order systems

The cooling cup, the RC circuit and the filling tank share one differential equation: a rate term plus the quantity itself equals a constant.

:::def First-order system
A system whose behaviour is described by \(\tau\dfrac{\mathrm dy}{\mathrm dt} + y = K\), with constants \(\tau\) and \(K\). Its response to a sudden change is an exponential approach to \(K\).
:::

:::formula The standard first-order response
\[\tau\frac{\mathrm dy}{\mathrm dt} + y = K \quad\Rightarrow\quad y = K + (y_0 - K)\,e^{-t/\tau}\]
\(K\) is the final value (put \(\dfrac{\mathrm dy}{\mathrm dt} = 0\) to see it) and \(\tau\) is the coefficient of the derivative once \(y\) has coefficient 1.
:::

In many books \(\dot y\) (say "y dot") is short for \(\dfrac{\mathrm dy}{\mathrm dt}\), so the equation reads \(\tau\dot y + y = K\).

:::proof Why the answer is exponential, and why \(\tau\) marks the tangent
Let \(z = y - K\), the gap from the final value. Then \(\dot z = \dot y\), and the equation becomes \(\tau\dot z = -z\).

So the gap falls at a rate proportional to itself: \(\dfrac{\mathrm dz}{\mathrm dt} = -\dfrac{z}{\tau}\).

Separate the variables, as in [Differential equations](#math.p3.diffeq): put everything with \(z\) on one side and everything with \(t\) on the other, \(\dfrac{\mathrm dz}{z} = -\dfrac{\mathrm dt}{\tau}\).

Integrate both sides. The integral of \(\dfrac1z\) is \(\ln z\), so \(\ln z = -\dfrac{t}{\tau} + c\). (If the gap is negative, use \(-z\) instead; the result is the same.)

At \(t = 0\) the gap is \(z_0\), so \(c = \ln z_0\). Then \(\ln\dfrac{z}{z_0} = -\dfrac{t}{\tau}\), and taking exponentials gives \(z = z_0 e^{-t/\tau}\).

At \(t = 0\) the rate is \(\dot y = \dfrac{K - y_0}{\tau}\). A straight line at that rate covers the whole gap \(K - y_0\) in exactly time \(\tau\).
:::

That last line gives you a way to sketch the response without any table.

:::steps
1. Mark the starting value \(y_0\) and draw a dashed line at the final value \(K\).
2. Draw a short tangent at the start that would reach \(K\) at \(t = \tau\).
3. Mark 63% of the way at \(t = \tau\) and 95% at \(t = 3\tau\).
4. Draw a smooth curve that leaves along the tangent and flattens into the dashed line.
:::

The skill that matters in engineering is **recognising** the form. Rearrange until the quantity stands alone, then read off \(\tau\) and \(K\).

| System | Equation | \(\tau\) | \(K\) |
|---|---|---|---|
| Capacitor charging through a resistor | \(RC\dot v + v = V_s\) | \(RC\) | supply voltage \(V_s\) |
| Tank with outflow \(kh\) | \(\dfrac{A}{k}\dot h + h = \dfrac{q_\text{in}}{k}\) | \(A/k\) | \(q_\text{in}/k\) |
| Rotor with drag torque \(b\omega\) | \(\dfrac{I_m}{b}\dot\omega + \omega = \dfrac{T}{b}\) | \(I_m/b\) | \(T/b\) |

Here \(h\) is water depth, \(A\) the tank's floor area, \(q_\text{in}\) the flow in, \(\omega\) the speed of rotation, \(I_m\) the moment of inertia (how hard the rotor is to spin up) and \(T\) the driving torque (turning force).

:::eg A 100 μF capacitor is charged from a 9.0 V supply through a 47 kΩ resistor. It starts empty. Find the time constant, the voltage after 10 s, and the time to reach 6.0 V.
**Time constant:** \(\tau = RC = 47 \times 10^3 \times 100 \times 10^{-6} = 4.7\,\mathrm{s}\) [B1]

**After 10 s,** with \(y_0 = 0\) and \(K = 9.0\):
\(v = 9.0\,(1 - e^{-10/4.7}) = 7.93\,\mathrm{V}\) [M1] [A1]

**Time to 6.0 V:** \(6.0 = 9.0\,(1 - e^{-t/4.7})\), so \(e^{-t/4.7} = \dfrac{3.0}{9.0}\) [M1]
\(t = 4.7 \ln 3 = 5.16\,\mathrm{s}\) [A1]

**Check.** 10 s is just over \(2\tau\), so the voltage should be just over 86% of 9 V, about 7.8 V. It is. This circuit is the heart of many simple timers: you will use it in [Analogue electronics](#eng.electronics).
:::

:::eg A control system must have a temperature reading within 1% of any sudden change after 5.0 s. Three sensors are offered: A has \(\tau = 0.50\,\mathrm{s}\) and costs £40, B has \(\tau = 1.0\,\mathrm{s}\) and costs £12, and C has \(\tau = 1.5\,\mathrm{s}\) and costs £6. Which should be fitted?
**Turn the requirement into a limit on \(\tau\).** Within 1% means \(e^{-5.0/\tau} \le 0.01\) [M1]
\[\tau \le \frac{5.0}{\ln 100} = 1.09\,\mathrm{s}\] [M1] [A1]

**Compare.** A and B meet it; C does not (\(e^{-5.0/1.5} = 3.6\%\) of the change would still be missing). [A1]

**Decide.** B is the cheapest sensor that meets the requirement. A would work, but pays for speed that the system does not need. [B1]
:::

The next tool draws the solution \(y = K + (y_0 - K)e^{-t/\tau}\) of the standard form. Here \(x\) is the time, \(k\) is the steady value \(K\), \(s\) is the starting value \(y_0\) and \(a\) is \(\tau\). The level line is \(y = k\). Slide \(s\) above and below \(k\) and watch where every curve ends.

:::html
<div class="widget" data-w="graph" data-fns="k + (s - k)*exp(-x/a); k" data-x="0,10" data-y="-1,10" data-params="s=9,0,9,0.5; k=4,0,9,0.5; a=1.5,0.3,4,0.1" data-labels="y = k + (s − k)e^(−x/a); y = k"></div>
:::

Whatever the start, the curve closes in on the steady value, from above or from below, and is almost there after about \(5a\), five time constants. More on solving these equations is in [First order differential equations](#math.fm.de).

## Rotating arrows: complex numbers

Mains voltage, a vibrating machine and a radio signal all rise and fall like a sine wave. Adding sine waves with trigonometry is slow. Engineers draw each one as an **arrow** that turns at a steady rate, and add the arrows.

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Left: an arrow of length V0 drawn from the centre of a circle at 50 degrees to the horizontal, turning anticlockwise. Right: a graph of its height against the angle turned from 0 to 360 degrees, a sine wave. A dashed line joins the tip of the arrow to the point at 50 degrees on the wave."><circle class="ln-m thin" fill="none" cx="68" cy="100" r="56"/><path class="ax" d="M6 100L130 100"/><path class="c1 sw2" d="M68 100L104 57.1" marker-end="url(#ahs)"/><text class="tl" x="70" y="70" text-anchor="end">V₀</text><path class="ln thin" d="M88 100A20 20 0 0 0 80.9 84.7"/><text class="tl" x="92" y="94">ωt</text><path class="ax" d="M146 100L332 100"/><path class="ax" d="M146 30L146 170"/><path class="c2 sw2" d="M146 100L149 94.1L152 88.4L155 82.7L158 77.2L161 72L164 67.1L167 62.5L170 58.4L173 54.7L176 51.5L179 48.8L182 46.7L185 45.2L188 44.3L191 44L194 44.3L197 45.2L200 46.7L203 48.8L206 51.5L209 54.7L212 58.4L215 62.5L218 67.1L221 72L224 77.2L227 82.7L230 88.4L233 94.1L236 100L239 105.9L242 111.6L245 117.3L248 122.8L251 128L254 132.9L257 137.5L260 141.6L263 145.3L266 148.5L269 151.2L272 153.3L275 154.8L278 155.7L281 156L284 155.7L287 154.8L290 153.3L293 151.2L296 148.5L299 145.3L302 141.6L305 137.5L308 132.9L311 128L314 122.8L317 117.3L320 111.6L323 105.9L326 100"/><path class="ln-m thin dash" d="M104 57.1L171 57.1"/><circle class="fi" cx="171" cy="57.1" r="3.5"/><path class="ln-m thin" d="M236 97L236 103"/><text class="ts" x="230" y="116" text-anchor="end">180°</text><path class="ln-m thin" d="M326 97L326 103"/><text class="ts" x="320" y="94" text-anchor="end">360°</text><text class="tl" x="152" y="24">height = V₀ sin ωt</text><text class="ts" x="240" y="186" text-anchor="middle">angle turned ωt</text><text class="ts" x="68" y="186" text-anchor="middle">turning arrow</text></svg><figcaption>An arrow of length V₀ turning at a steady rate. Its height at each moment, plotted against the angle turned, is the sine wave V₀ sin ωt.</figcaption></figure>
:::

The arrow turns through \(\omega t\) radians in time \(t\), where \(\omega\) (omega) is its **angular speed** in \(\mathrm{rad\,s^{-1}}\). Its height is \(V_0 \sin\omega t\) and its sideways position is \(V_0\cos\omega t\).

A **complex number** stores both at once. Engineers write \(j\) for \(\sqrt{-1}\), not \(i\), because \(i\) already means electric current.

:::def Complex number
A number \(a + jb\), where \(j^2 = -1\). Drawn as an arrow, \(a\) is its horizontal part (real part) and \(b\) its vertical part (imaginary part).
:::

:::key Two ways to write the same arrow
- **Parts:** \(a + jb\). Best for adding: add the real parts, add the imaginary parts.
- **Length and angle:** \(r e^{j\theta}\), also written \(r\angle\theta\). Best for multiplying: multiply the lengths, add the angles.
- Converting: \(r = \sqrt{a^2 + b^2}\), \(\tan\theta = b/a\), \(a = r\cos\theta\), \(b = r\sin\theta\).
- **Multiplying by \(j\) turns an arrow 90° anticlockwise** without changing its length.
:::

The last point is worth seeing once. Start with \(3\), an arrow along the real axis. Multiply by \(j\): you get \(3j\), pointing straight up. Multiply by \(j\) again: \(3j^2 = -3\), pointing left. Two quarter turns make a half turn, which is why \(j^2 = -1\). The full theory, including \(e^{j\theta} = \cos\theta + j\sin\theta\), is in [Complex numbers](#math.p3.complex).

:::eg Two sine-wave voltages of the same frequency are added: \(12\sin\omega t\) volts and \(5\sin(\omega t + 90^\circ)\) volts. Find the total.
**Draw each as an arrow** at its starting angle: 12 along the real axis, and 5 turned 90°.
\[\mathbf V = 12 + j5\] [M1]

**Length and angle:**
\(r = \sqrt{12^2 + 5^2} = 13\,\mathrm V\) [A1]
\(\theta = \tan^{-1}(5/12) = 22.6^\circ\) [A1]

So the total is \(13\sin(\omega t + 22.6^\circ)\) volts. [B1]

**Check.** At \(t = 0\): \(12\sin 0 + 5\sin 90^\circ = 5\), and \(13\sin 22.6^\circ = 5.0\). Note that the peak is 13 V, not 17 V: the two waves peak at different moments.
:::

This is the idea behind **phasors**, which carry the whole of [AC power](#eng.acpower).

## Good approximations: linearisation

Exact formulas are often awkward. Near a known point, a curve looks almost like its tangent, and a straight-line formula is easy to use. Replacing a curve by its tangent is **linearisation**.

:::def Linearisation
Replacing a function by the straight line that touches it at a working point, so that small changes can be handled with simple proportion.
:::

:::key Approximations to know
For small angles \(\theta\) **in radians**:
\[\sin\theta \approx \theta, \qquad \tan\theta \approx \theta, \qquad \cos\theta \approx 1 - \frac{\theta^2}{2}\]
For small \(x\) (much less than 1):
\[(1 + x)^n \approx 1 + nx\]
For any small change: \(\delta y \approx \dfrac{\mathrm dy}{\mathrm dx}\,\delta x\). (\(\delta x\), say "delta x", means a small change in \(x\).)
:::

How good are they? Compare \(\sin\theta\) with \(\theta\) itself.

| Angle | \(\theta\) / rad | \(\sin\theta\) | Error of \(\sin\theta \approx \theta\) |
|---|---|---|---|
| 5° | 0.0873 | 0.0872 | 0.1% |
| 10° | 0.1745 | 0.1736 | 0.5% |
| 30° | 0.5236 | 0.5000 | 4.7% |

For a pendulum swinging 10° either side, the small-angle formula \(T = 2\pi\sqrt{l/g}\) is excellent. At 30° you should ask whether a few percent matters. For \(\sqrt{1 + x} \approx 1 + \dfrac{x}{2}\) (the case \(n = \tfrac12\)): at \(x = 0.1\) it gives 1.05 against 1.0488, an error of 0.1%; at \(x = 0.5\) it gives 1.25 against 1.2247, an error of 2%.

:::warn Radians, always, in calculus and approximations
\(\sin\theta \approx \theta\) is false in degrees: \(\sin 5^\circ\) is 0.087, not 5. The same is true of \(\dfrac{\mathrm d}{\mathrm dx}\sin x = \cos x\) and of \(\sin\omega t\), where \(\omega t\) is in radians. Check your calculator's mode before every trigonometry question.
:::

:::warn You cannot split a sum in a denominator
\(\dfrac{1}{a + b}\) is **not** \(\dfrac1a + \dfrac1b\). Test with \(a = b = 2\): the left side is 0.25 and the right side is 1. This slip ruins resistor and spring calculations.
:::

:::eg A pendulum clock keeps perfect time with a pendulum of length \(l\). Warm weather makes the rod 0.10% longer. The period is \(T = 2\pi\sqrt{l/g}\). How much time does the clock lose in a day?
**Small change.** \(T\) is proportional to \(l^{1/2}\), so with \(n = \tfrac12\) the fractional change in the period is half the fractional change in length.
\[\frac{\delta T}{T} \approx \frac12\,\frac{\delta l}{l} = \frac12 \times 0.0010 = 0.00050\] [M1] [A1]

**Each swing takes 0.05% longer,** so the clock runs slow. In one day it loses \(0.00050 \times 24 \times 3600 = 43\,\mathrm s\) [M1] [A1]

**Decide.** Losing 43 s a day adds up to five minutes a week, too much for a good clock. Clockmakers use rods that hardly expand, or two metals whose expansions cancel.
:::

:::eg A round steel bar is ordered with a diameter of 40.0 mm but arrives 1% oversize. Estimate the change in its cross-sectional area and in its bending stiffness, which is proportional to \(d^4\).
**Use \((1 + x)^n \approx 1 + nx\)** with \(x = 0.01\).

Area is proportional to \(d^2\): change \(\approx 2 \times 1\% = 2\%\) [M1] [A1]

Stiffness is proportional to \(d^4\): change \(\approx 4 \times 1\% = 4\%\) [A1]

**Check.** Exactly, \(1.01^4 = 1.0406\), a 4.1% increase. The estimate is very good, and you did it in your head. It also shows why diameter matters so much in [Torsion and buckling](#eng.torsion).
:::

## Numbers from a computer: trapezium rule and Euler steps

Real data comes as a list of readings, not a formula. Many real differential equations have no neat solution. In both cases you work in small steps.

### The trapezium rule

To accumulate a rate measured at equal intervals \(h\), join the points with straight lines and add the areas of the strips.

:::formula Trapezium rule
\[\int y\,\mathrm dx \approx \frac h2\Big(y_0 + y_n + 2(y_1 + y_2 + \dots + y_{n-1})\Big)\]
\(h\) is the width of each strip and \(y_0\) to \(y_n\) are the readings at the strip edges.
:::

:::eg A flow meter on a pipe reads 0, 1.8, 3.1, 3.7 and 4.0 litres per second at 0, 2, 4, 6 and 8 s. How much water has passed?
**Here \(h = 2\,\mathrm s\).**
\[V \approx \frac22\Big(0 + 4.0 + 2(1.8 + 3.1 + 3.7)\Big) = 21.2\,\mathrm{L}\] [M1] [A1]

**Check.** The average flow is a bit under 3 litres per second for 8 s, so about 21 L is right. The curve bulges above the straight chords, so the true volume is a little more than 21.2 L.
:::

In a spreadsheet, put times in one column and readings in the next. Each strip is \((y_\text{this} + y_\text{next})/2 \times h\); sum the strip column.

### Euler's method

To follow a differential equation \(\dfrac{\mathrm dy}{\mathrm dt} = f(t, y)\) forwards in time, take the rate now, pretend it stays constant for a short step \(h\), and move.

:::def Euler's method
A step-by-step numerical solution: \(y_{n+1} = y_n + h \times f(t_n, y_n)\), where \(f\) is the rate given by the differential equation and \(h\) is the time step.
:::

Take \(\tau\dot y + y = K\) with \(\tau = 2.0\,\mathrm s\), \(K = 10\) and \(y = 0\) at the start, so the rate is \(\dot y = \dfrac{K - y}{\tau}\). With \(h = 0.5\,\mathrm s\):

| Step | \(t\) / s | Rate at the start of the step | New \(y\) | Exact \(y\) |
|---|---|---|---|---|
| 1 | 0.5 | \((10 - 0)/2 = 5.00\) | \(0 + 0.5 \times 5.00 = 2.50\) | 2.21 |
| 2 | 1.0 | \((10 - 2.50)/2 = 3.75\) | 4.38 | 3.93 |
| 3 | 1.5 | \((10 - 4.375)/2 = 2.81\) | 5.78 | 5.28 |

Euler runs ahead here, because it uses the steep rate at the start of each step while the true rate is already falling. A few lines of Python do the same for as many steps as you like.

```python
from math import exp
tau, K, h, y = 2.0, 10.0, 0.5, 0.0
for n in range(1, 7):
    y += h * (K - y) / tau
    exact = K * (1 - exp(-n * h / tau))
    print(n * h, round(y, 3), round(exact, 3))
```

It prints the time, the Euler value and the exact value on each line.

```output
0.5 2.5 2.212
1.0 4.375 3.935
1.5 5.781 5.276
2.0 6.836 6.321
2.5 7.627 7.135
3.0 8.22 7.769
```

Halve the step to 0.25 s and the value at 1.5 s becomes 5.51: the error falls from 0.50 to 0.24, roughly half. That is how you test a numerical answer when you have no exact one: **halve the step and see whether the result still moves**. Better methods for equations are in [Numerical solution of equations](#math.p3.numerical).

:::exam Show your working in engineering maths
- Write the formula, then the numbers with units, then the answer with its unit.
- State your sign convention or your axes in words before you resolve.
- Keep 4 or more figures in the middle of a calculation and give 3 at the end.
- State any approximation you use, such as "small angle" or "no friction".
:::

:::board
Unit 1 of the Pearson BTEC National in Engineering (Extended Certificate), Engineering Principles, is a written exam that comes with a formulae booklet. You still need to know which formula fits the situation and how to rearrange it.
:::

:::eg Spot the error: a sensor has a time constant of 2.0 s. How long after a step change is the reading within 5% of the change?
A student wrote this answer.

Line 1: \(e^{-t/2.0} = 0.05\)

Line 2: \(-t/2.0 = \log_{10} 0.05 = -1.30\)

Line 3: \(t = 2.60\,\mathrm s\)

Line 1 is correct [M1]. **Line 2 is wrong: the inverse of \(e^x\) is \(\ln\), not \(\log_{10}\).** The method is wrong, so it earns [M0], and line 3 earns [A0].

Correct working: \(-t/2.0 = \ln 0.05 = -3.00\) [M1]
\(t = 5.99\,\mathrm s\) [A1]

Check: \(3\tau = 6.0\,\mathrm s\) leaves 5%, as the table says. An answer of 2.6 s is only \(1.3\tau\), where more than a quarter of the change is still missing.
:::

:::try Practice
Q: A 150 N force acts at 35° above the horizontal. Find its horizontal and vertical components.
A: \(F_x = 150\cos 35^\circ = 123\,\mathrm N\) and \(F_y = 150\sin 35^\circ = 86.0\,\mathrm N\).
Q: A battery's current falls steadily from 2.0 A to 1.2 A over 5.0 hours. How much charge leaves it, in coulombs?
A: The area under the straight line: average current 1.6 A for \(5.0 \times 3600 = 18\,000\,\mathrm s\), so \(q = 28\,800\,\mathrm C\).
Q: After the power is cut, a fan's speed is \(\omega = 150e^{-t/4.0}\) radians per second. When has it slowed to \(10\,\mathrm{rad\,s^{-1}}\)?
A: \(e^{-t/4.0} = \dfrac{10}{150}\), so \(t = 4.0\ln 15 = 10.8\,\mathrm s\).
Q: The pressure drop along a pipe is 8.0 kPa at a flow of 2.0 L s⁻¹ and 57.6 kPa at 6.0 L s⁻¹. Assume \(\Delta p = AQ^n\) and find \(n\) and \(A\).
A: \(n = \dfrac{\log(57.6/8.0)}{\log 3.0} = 1.80\). Then \(A = \dfrac{8.0}{2.0^{1.797}} = 2.30\), in kPa when \(Q\) is in L s⁻¹.
Q: Two loop currents satisfy \(4I_1 + 2I_2 = 10\) and \(2I_1 + 5I_2 = 9\) (amperes and ohms). Solve with the matrix method.
A: \(\det = 4 \times 5 - 2 \times 2 = 16\). \(I_1 = \dfrac{5 \times 10 - 2 \times 9}{16} = 2.0\,\mathrm A\) and \(I_2 = \dfrac{4 \times 9 - 2 \times 10}{16} = 1.0\,\mathrm A\).
Q: A temperature follows \(0.50\,\dot\theta + \theta = 80\), with \(\theta = 20\) °C at \(t = 0\) and \(t\) in seconds. State \(\tau\) and the final value, and find \(\theta\) at 1.0 s.
A: \(\tau = 0.50\,\mathrm s\), final value 80 °C. \(\theta = 80 - 60e^{-1.0/0.50} = 71.9\) °C.
Q: Write \(8\angle 30^\circ\) in the form \(a + jb\), then multiply by \(j\) and give the result as a length and angle.
A: \(8\cos 30^\circ + j8\sin 30^\circ = 6.93 + j4.00\). Times \(j\): \(-4.00 + j6.93 = 8\angle 120^\circ\).
Q: Use a small-angle approximation for \(\cos 0.10\) and compare it with the calculator value.
A: \(1 - \dfrac{0.10^2}{2} = 0.995\). The calculator (in radians) gives 0.995004, so the error is tiny.
:::

:::try Exam practice ★ to ★★★
Q: [2 marks] ★ State what is meant by the time constant of a first-order system, and state the fraction of a step change completed after one time constant.
A: The time the system would take to complete the change at its initial rate [B1] (accept: the time for the gap to the final value to fall to \(1/e\) of its start). About 63%. [B1]
Q: [3 marks] ★ A 1.2 kN lamp post arm is held by two cables, each at 20° to the horizontal, meeting it symmetrically from opposite sides. Find the tension in each.
H: By symmetry the two tensions are equal. Balance the vertical forces only.
A: \(2T\sin 20^\circ = 1200\) [M1] [A1]
\(T = 1750\,\mathrm N\) [A1]
Q: [5 marks] ★★ The power from a solar panel is 80, 260, 340, 280 and 90 W at 08:00, 10:00, 12:00, 14:00 and 16:00. Estimate the energy produced between 08:00 and 16:00 in kWh, and state with a reason whether it is likely to be too big or too small.
H: The strips are 2 hours wide. Watts times hours gives watt-hours.
A: \(E \approx \dfrac22\big(80 + 90 + 2(260 + 340 + 280)\big)\) [M1]
\(= 1930\,\mathrm{Wh}\) [A1] \(= 1.93\,\mathrm{kWh}\) [B1]
Too small [B1], because the power curve bulges above the straight chords. [B1]
Q: [6 marks] ★★ A thermistor at 18 °C is put into water held at 60 °C. After 12 s it reads 45 °C. Treat it as first order. Find (a) its time constant, (b) the time until it reads 59 °C.
H: The gap starts at 42 °C and is 15 °C after 12 s.
A: (a) \(15 = 42e^{-12/\tau}\) [M1]
\(\tau = \dfrac{12}{\ln(42/15)}\) [M1] \(= 11.7\,\mathrm s\) [A1]
(b) The gap is 1 °C: \(e^{-t/\tau} = \dfrac{1}{42}\) [M1]
\(t = 11.65 \times \ln 42\) [M1] \(= 43.6\,\mathrm s\) [A1]
Q: [6 marks] ★★ The vibration of a clamped blade dies away exponentially. Its amplitude is 6.0 mm at \(t = 0\) and 2.4 mm at \(t = 2.0\,\mathrm s\). Find the decay constant \(k\) in \(A = 6.0e^{-kt}\), and the time when the amplitude is 0.10 mm.
H: Take natural logs of \(2.4/6.0\).
A: \(2.4 = 6.0e^{-2.0k}\) [M1]
\(k = \dfrac{\ln(6.0/2.4)}{2.0}\) [M1] \(= 0.458\,\mathrm{s^{-1}}\) [A1]
\(0.10 = 6.0e^{-kt}\), so \(t = \dfrac{\ln 60}{0.4581}\) [M1] [A1]
\(= 8.94\,\mathrm s\) [A1]
Q: [7 marks] ★★★ A 35 kg motor hangs at rest from two cables. Cable P rises at 50° to the horizontal and cable Q, on the other side, at 25°. Each cable has a safe working load of 300 N. Find both tensions and state whether the arrangement is acceptable.
H: Write one equation for horizontal balance and one for vertical balance.
H: The determinant comes to \(\sin 75^\circ\).
A: Weight \(= 35 \times 9.81 = 343\,\mathrm N\) [B1]
Horizontal: \(T_P\cos 50^\circ = T_Q\cos 25^\circ\) [M1]
Vertical: \(T_P\sin 50^\circ + T_Q\sin 25^\circ = 343.4\) [M1]
\(T_P = \dfrac{343.4\cos 25^\circ}{\sin 75^\circ} = 322\,\mathrm N\) [A1], \(T_Q = \dfrac{343.4\cos 50^\circ}{\sin 75^\circ} = 228\,\mathrm N\) [A1]
Not acceptable [B1]: cable P exceeds 300 N, so use a stronger cable or change the angles. [B1]
Q: [8 marks] ★★★ A motor's rotor obeys \(I_m\dot\omega + b\omega = T\), with \(I_m = 0.020\,\mathrm{kg\,m^2}\), \(b = 0.0050\,\mathrm{N\,m\,s}\) and a constant torque \(T = 0.60\,\mathrm{N\,m}\). It starts from rest. (a) Write the equation in standard first-order form and state \(\tau\) and the final speed. (b) Find the speed after 2.0 s. (c) Find the time to reach 90% of the final speed. (d) Find the angular acceleration at the start.
H: Divide every term by \(b\).
H: At the start \(\omega = 0\), so the drag term is zero.
A: (a) \(\dfrac{I_m}{b}\dot\omega + \omega = \dfrac Tb\) [M1], \(\tau = 4.0\,\mathrm s\) [A1], final speed \(120\,\mathrm{rad\,s^{-1}}\) [A1]
(b) \(\omega = 120(1 - e^{-2.0/4.0})\) [M1] \(= 47.2\,\mathrm{rad\,s^{-1}}\) [A1]
(c) \(e^{-t/4.0} = 0.10\), so \(t = 4.0\ln 10\) [M1] \(= 9.21\,\mathrm s\) [A1]
(d) \(\dot\omega = \dfrac{T}{I_m} = 30\,\mathrm{rad\,s^{-2}}\) [B1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ A sign of weight \(W\) hangs from the middle of two identical cables that run up to two anchors a horizontal distance \(a\) apart. Each cable makes an angle \(\theta\) with the horizontal. The volume of cable needed is proportional to (tension) × (total length). Find the angle that uses the least material.
H: Each tension is \(W/(2\sin\theta)\).
H: Each cable spans a horizontal distance \(a/2\), so its length is \(a/(2\cos\theta)\).
A: Total length \(= \dfrac{a}{\cos\theta}\) [B1] and \(T = \dfrac{W}{2\sin\theta}\) [B1]
Volume \(\propto T \times\) length \(= \dfrac{Wa}{2\sin\theta\cos\theta}\) [M1]
\(= \dfrac{Wa}{\sin 2\theta}\) [A1]
This is least when \(\sin 2\theta\) is greatest, \(\sin 2\theta = 1\) [M1], so \(\theta = 45^\circ\). [A1] Flatter cables are shorter but carry far more tension; steeper ones carry less but are much longer.
Q: [7 marks] ★★★ A block of metal is warming in an oven whose temperature you do not know. It reads 20, 44 and 59 °C at 0, 30 and 60 s. Assuming first-order behaviour, find the oven temperature and the time constant.
H: The gap to the final temperature shrinks by the same factor in each 30 s.
H: So \(\dfrac{\theta_\infty - 44}{\theta_\infty - 20} = \dfrac{\theta_\infty - 59}{\theta_\infty - 44}\).
A: Equal intervals give equal gap ratios [M1]:
\((\theta_\infty - 44)^2 = (\theta_\infty - 20)(\theta_\infty - 59)\) [M1]
\(\theta_\infty^2 - 88\theta_\infty + 1936 = \theta_\infty^2 - 79\theta_\infty + 1180\) [A1]
\(\theta_\infty = 84\) °C [A1]
Ratio per 30 s: \(\dfrac{40}{64} = 0.625 = e^{-30/\tau}\) [M1]
\(\tau = \dfrac{30}{\ln 1.6}\) [A1] \(= 63.8\,\mathrm s\) [A1]
:::

:::quiz
? A block rests on a slope at angle θ. What is the component of its weight W along the slope?
+ W sin θ
- W cos θ
- W tan θ
- W divided by sin θ
> Check the limit: on a flat surface (θ = 0) nothing pulls along it, so the component must be zero, and only sin θ is zero there.

? What does the area under a graph of flow rate against time represent?
- The average flow rate
+ The volume that has flowed
- The rate of change of flow
- The pressure in the pipe
> Flow rate is dV/dt, so integrating it over time gives the change in volume. The units agree: litres per second times seconds is litres.

? A first-order sensor has a time constant of 2 s. About how much of a step change has it registered after 6 s?
- 63%
- 86%
+ 95%
- 100%
> 6 s is three time constants. One, two and three give 63%, 86% and 95%. It never quite reaches 100%.

? On log–log axes a set of data gives a straight line of gradient 2. What is the relation?
- y is proportional to 2x
- y is proportional to e^(2x)
- y is proportional to √x
+ y is proportional to x²
> log y = log A + n log x, so the gradient is the power n.

? What happens to the arrow 4 + 0j when it is multiplied by j?
- Its length doubles
- It turns 180° to point left
+ It turns 90° to point up
- It turns 90° to point down
> Multiplying by j turns any arrow a quarter turn anticlockwise and keeps its length.

? The determinant of the coefficients in two simultaneous equations is zero. What does this tell you?
+ There is no unique solution
- Both unknowns are zero
- The equations are already solved
- One unknown must be negative
> The two equations are either the same equation or contradict each other, so they cannot fix both unknowns. In a structure, it can mean the cables cannot hold the load.

? For \(\tau\dot y + y = K\), where does y settle after a long time?
- at zero
- at τ
+ at K
- at K divided by τ
> When y stops changing, the derivative is zero, leaving y = K.

? Which calculator value matches the small-angle approximation for sin 4°?
- 4.00
+ 0.070
- 0.139
- 0.998
> The angle must be in radians: 4° = 4π/180 = 0.0698 rad, and sin 4° is very nearly the same.
:::

:::checklist What you can now do
- [ ] I can resolve forces into components, add them, and choose axes that keep the algebra short.
- [ ] I can read a derivative as a rate and an integral as an accumulation, with the right units.
- [ ] I can use exponentials and logarithms for growth, decay and the time constant.
- [ ] I can straighten a power law or an exponential with log axes and find its constants.
- [ ] I can solve two simultaneous equations by elimination and with a matrix, and say what a zero determinant means.
- [ ] I can recognise a first-order system, find τ and the final value, and sketch its response.
- [ ] I can use a complex number as a rotating arrow and add two sine waves with it.
- [ ] I can use small-angle and small-change approximations, the trapezium rule and Euler steps, and judge their error.
:::

## Limits of the model

- Components here are in two dimensions. Real structures need three, with vectors and their products.
- First-order behaviour is a model with one energy store. Systems with two, such as a mass on a spring, can overshoot and oscillate: see [Dynamics](#eng.dynamics) and [Vibrations](#eng.vibrations).
- Linear approximations are only good near the working point. Far from it, use the full formula.
- Euler's method is the simplest numerical method, not the best. First-year courses use more accurate ones, and you should always test the step size.

:::recap
- The loop: sketch, model, calculate, check, decide.
- Resolve forces, add each direction with signs, then \(R = \sqrt{R_x^2 + R_y^2}\). Choose axes along the unknowns.
- A derivative is a rate; an integral is the area under a rate graph, a total.
- \(y = y_\infty + (y_0 - y_\infty)e^{-t/\tau}\): 63% after \(\tau\), 95% after \(3\tau\), 99% after \(5\tau\).
- Power law: log–log gradient is \(n\). Exponential: ln–linear gradient is \(k\).
- \(\tau\dot y + y = K\): final value \(K\), time constant \(\tau\), initial tangent reaches \(K\) at \(\tau\).
- A complex number \(a + jb\) is an arrow; multiplying by \(j\) turns it 90°.
- \(\sin\theta \approx \theta\) in radians; \((1 + x)^n \approx 1 + nx\) for small \(x\).
- Trapezium rule for measured rates; Euler steps for differential equations; halve the step to check.
:::

:::links
- watch: [Physics on Khan Academy](https://www.khanacademy.org/science/physics) · Khan Academy · short videos on vectors, motion and circuits
- practise: [Isaac Science problems](https://isaacscience.org/) · Isaac Science · maths and physics questions with hints, up to university entry
- practise: [Engineering applicant problem sets](https://i-want-to-study-engineering.org/) · I Want to Study Engineering · harder problems that use this toolkit
- explore: [Desmos graphing calculator](https://www.desmos.com/calculator) · Desmos · plot responses and drag the time constant with a slider
- explore: [Underground Mathematics](https://undergroundmathematics.org/) · University of Cambridge · rich tasks that deepen the ideas
- read: [HyperPhysics concept maps](https://hyperphysics.gsu.edu/hbase/index.html) · HyperPhysics · quick second explanations of almost any formula

Links checked 23 December 2026.
:::

Next: [Units, dimensions and estimation](#eng.units)

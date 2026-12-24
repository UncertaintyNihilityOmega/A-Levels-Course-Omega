@chapter eng.sensors
@title Sensors, actuators and instrumentation
@level a2
@paper H404 section 6.4 · Eduqas Electronics (core 3) and Component 1 (section 8) · First-year degree: measurement
@time 8–10 hours
@summary A machine can only control what it can measure, and can only act through something that moves. You will follow a signal from a force or a temperature to a number in a program, choose sensors and actuators, work with strain gauges and coded discs, and say honestly how good a measurement is.

:::why
A car has dozens of sensors and a factory line thousands. A wrong or badly chosen one can waste a batch of food, ruin a part or hide a crack until it is too late. Engineers are judged by whether they can say not only **what** they measured, but **how much to trust it**.
:::

## Before you start

You need the potential divider from [D.C. circuits](#phys.dc), uncertainty and graphs from [Practical skills](#phys.practical), amplifiers and the Wheatstone bridge from [Op-amps and filters](#eng.opamps), stress and strain from [Stress, strain and safety factors](#eng.stress), and the ADC from [Microcontrollers and programming](#eng.micro).

:::try Warm-up
Q: (#phys.dc) A 12 kΩ resistor and an 18 kΩ resistor are in series across 5.0 V. Find the voltage across the 18 kΩ.
A: \(5.0 \times 18/30 = 3.0\,\mathrm{V}\).
Q: (#eng.stress) A steel rod of cross-section 50 mm² carries 6.0 kN. Find the stress.
A: \(\sigma = 6000/50 = 120\,\mathrm{MPa}\).
Q: (#eng.micro) A 10-bit ADC with a 5.0 V reference reads 512. What voltage is that?
A: \(512 \times 5/1024 = 2.5\,\mathrm{V}\).
:::

## The measurement chain

A kitchen scale shows "250 g". Between your flour and that number are several stages, each changing the signal into a more useful form.

:::def Sensor
A device that responds to a physical quantity, such as force, temperature or light, by producing an electrical signal or a change that can be turned into one.
:::

:::def Signal conditioning
The circuitry that changes a sensor's raw signal into a form the next stage can use: amplifying, shifting, filtering or linearising it.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 318" role="img" aria-label="Measurement chain shown as five boxes joined by arrows, top to bottom: quantity, a force in newtons; sensor, a strain gauge bridge giving millivolts; signal conditioning, an amplifier and filter giving volts; ADC giving a whole number; processing, which turns the number back into newtons."><rect class="f2 s-ink sw1" x="14" y="10" width="150" height="38"/><text class="tl" x="89" y="33" text-anchor="middle">quantity: force</text><text class="tl" x="182" y="33">newtons</text><path class="ln" d="M89 48L89 74" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="14" y="74" width="150" height="38"/><text class="tl" x="89" y="97" text-anchor="middle">sensor: bridge</text><text class="tl" x="182" y="97">millivolts</text><path class="ln" d="M89 112L89 138" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="14" y="138" width="150" height="38"/><text class="tl" x="89" y="161" text-anchor="middle">conditioning</text><text class="tl" x="182" y="161">volts, 0 to 5</text><path class="ln" d="M89 176L89 202" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="14" y="202" width="150" height="38"/><text class="tl" x="89" y="225" text-anchor="middle">ADC</text><text class="tl" x="182" y="225">a count, 0 to 1023</text><path class="ln" d="M89 240L89 266" marker-end="url(#ahs)"/><rect class="f1 s-ink sw1" x="14" y="266" width="150" height="38"/><text class="tl" x="89" y="289" text-anchor="middle">processing</text><text class="tl" x="182" y="289">newtons on a screen</text></svg><figcaption>A measurement chain for a weighing platform. Each stage changes the form of the signal and can add its own error.</figcaption></figure>
:::

The chain is always the same: **sensor → signal conditioning → ADC → processing**, and then a display, a record or an action. Two words from older books: a **transducer** is any device that converts energy or a signal from one form to another, so both sensors and actuators are transducers.

The engineer's job is to make sure that the weakest link is good enough. A superb ADC cannot rescue a sensor that drifts with temperature.

## How good is a sensor?

Data sheets use a fixed set of words. Learn them exactly.

:::def Range
The smallest and largest values of the quantity that the sensor can measure.
:::

:::def Sensitivity
The change in output divided by the change in the quantity that caused it, for example millivolts per newton. On a calibration graph it is the gradient.
:::

:::def Resolution
The smallest change in the quantity that produces a change you can detect in the output.
:::

:::def Accuracy
How close a measurement is to the true value.
:::

:::def Precision
How close repeated measurements of the same quantity are to each other.
:::

:::def Linearity
How closely the output follows a straight line against the quantity. It is usually quoted as the largest distance from the best straight line, as a percentage of the full-scale output.
:::

:::def Hysteresis
A difference between the outputs for the same input, depending on whether the input was rising or falling to reach it.
:::

:::def Response time
How long the output takes to follow a sudden change in the input. For a first-order sensor it is described by a time constant \(\tau\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 320 330" role="img" aria-label="Four targets. Accurate and precise: a tight group of dots at the centre. Precise but not accurate: a tight group away from the centre. Accurate but not precise: dots scattered widely around the centre. Neither: dots scattered widely away from the centre."><circle class="fp s-ink sw1" cx="80" cy="60" r="50"/><circle class="fp s-ink sw1" cx="80" cy="60" r="33"/><circle class="f1 s-ink sw1" cx="80" cy="60" r="16"/><circle class="fi" cx="76.7" cy="57.5" r="2.8"/><circle class="fi" cx="83.7" cy="55.5" r="2.8"/><circle class="fi" cx="85.7" cy="62.5" r="2.8"/><circle class="fi" cx="78.7" cy="64.5" r="2.8"/><circle class="fi" cx="80.7" cy="58.5" r="2.8"/><circle class="fi" cx="74.7" cy="61.5" r="2.8"/><text class="tl" x="80" y="130" text-anchor="middle">accurate</text><text class="tl" x="80" y="146" text-anchor="middle">and precise</text><circle class="fp s-ink sw1" cx="240" cy="60" r="50"/><circle class="fp s-ink sw1" cx="240" cy="60" r="33"/><circle class="f1 s-ink sw1" cx="240" cy="60" r="16"/><circle class="fi" cx="260.7" cy="37.5" r="2.8"/><circle class="fi" cx="267.7" cy="35.5" r="2.8"/><circle class="fi" cx="269.7" cy="42.5" r="2.8"/><circle class="fi" cx="262.7" cy="44.5" r="2.8"/><circle class="fi" cx="264.7" cy="38.5" r="2.8"/><circle class="fi" cx="258.7" cy="41.5" r="2.8"/><text class="tl" x="240" y="130" text-anchor="middle">precise,</text><text class="tl" x="240" y="146" text-anchor="middle">not accurate</text><circle class="fp s-ink sw1" cx="80" cy="226" r="50"/><circle class="fp s-ink sw1" cx="80" cy="226" r="33"/><circle class="f1 s-ink sw1" cx="80" cy="226" r="16"/><circle class="fi" cx="56.7" cy="213.8" r="2.8"/><circle class="fi" cx="98.7" cy="201.8" r="2.8"/><circle class="fi" cx="107.7" cy="237.8" r="2.8"/><circle class="fi" cx="70.7" cy="249.8" r="2.8"/><circle class="fi" cx="84.7" cy="219.8" r="2.8"/><circle class="fi" cx="61.7" cy="232.8" r="2.8"/><text class="tl" x="80" y="296" text-anchor="middle">accurate,</text><text class="tl" x="80" y="312" text-anchor="middle">not precise</text><circle class="fp s-ink sw1" cx="240" cy="226" r="50"/><circle class="fp s-ink sw1" cx="240" cy="226" r="33"/><circle class="f1 s-ink sw1" cx="240" cy="226" r="16"/><circle class="fi" cx="235.7" cy="200.8" r="2.8"/><circle class="fi" cx="277.7" cy="188.8" r="2.8"/><circle class="fi" cx="286.7" cy="224.8" r="2.8"/><circle class="fi" cx="249.7" cy="236.8" r="2.8"/><circle class="fi" cx="263.7" cy="206.8" r="2.8"/><circle class="fi" cx="240.7" cy="219.8" r="2.8"/><text class="tl" x="240" y="296" text-anchor="middle">neither</text></svg><figcaption>Accuracy is about being near the true value (the centre); precision is about repeated readings agreeing with each other.</figcaption></figure>
:::

The top-right target matters most in practice. A sensor that is precise but not accurate has a **systematic error**: it can be calibrated out. A sensor that is imprecise has **random error**: you must average or choose a better one.

:::warn Resolution is not accuracy
A 10-bit ADC splits 5 V into steps of 4.88 mV. A sensor that drifts by 50 mV is still wrong by 50 mV, however finely you read it. A display showing 23.47 °C may be 2 °C out. Never quote more digits than the accuracy supports.
:::

:::eg A temperature probe is placed in a sudden flow of hot water. It has a time constant of 8.0 s and starts at 20 °C; the water is at 100 °C. Find the reading after 10 s, and how long it takes to be within 1 °C.
The reading follows the first-order law from [The engineer's maths toolkit](#eng.maths):
\[\theta = 100 - (100 - 20)\,e^{-t/8.0}\] [M1]
At 10 s: \(\theta = 100 - 80e^{-1.25} = 77.1\,\mathrm{°C}\) [A1]
Within 1 °C when \(80e^{-t/8.0} = 1\) [M1]
so \(t = 8.0\ln 80 = 35\,\mathrm{s}\) [A1]

**Decide.** A reading taken after 10 s is 23 °C low. For a process that changes every few seconds, this probe is far too slow: choose a thinner one, with less mass and more surface.
:::

## Calibration

A sensor's data sheet gives a typical curve. Your particular sensor differs a little. **Calibration** means applying known inputs, recording the outputs, and finding the relation that turns an output back into the quantity.

:::def Calibration
Comparing a sensor's outputs with known values of the quantity, so that its readings can be corrected or converted.
:::

The known values must come from something more accurate than the sensor, such as standard masses or a checked thermometer.

A force sensor gave these readings with standard masses:

| Force / N | 0 | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| Output / V | 0.21 | 0.62 | 1.00 | 1.42 | 1.80 | 2.21 |

The points lie close to a straight line. The **line of best fit by least squares** is the line that makes the sum of the squared vertical distances to the points as small as possible. For \(y = mx + c\),

\[m = \frac{\sum (x - \bar x)(y - \bar y)}{\sum (x - \bar x)^2} \qquad c = \bar y - m\bar x\]

where \(\bar x\) and \(\bar y\) are the means, as in [Correlation and regression](#math.s.regression).

:::plot Output against force: the measured points and the least-squares line.
--f "0.039886*x+0.21286" --x 0 58 --y 0 2.8 --pt "0,0.21,@se" --pt "10,0.62,@se" --pt "20,1.00,@se" --pt "30,1.42,@se" --pt "40,1.80,@se" --pt "50,2.21,@se" --xlabel "F / N" --ylabel "V / V" --alt "Straight line rising from about 0.2 volts at zero force to about 2.2 volts at 50 newtons, passing very close to the six measured points."
:::

:::eg Fit a least-squares line to the force sensor data, find its linearity, and convert a reading of 1.57 V into a force.
**Means.** \(\bar x = 25\,\mathrm{N}\), \(\bar y = 7.26/6 = 1.21\,\mathrm{V}\). [B1]

**Sums.** \(\sum(x - \bar x)(y - \bar y) = 69.8\) and \(\sum(x - \bar x)^2 = 1750\). [M1]

**Line.** \(m = 69.8/1750 = 0.0399\,\mathrm{V\,N^{-1}}\) [A1]
and \(c = 1.21 - 0.039886 \times 25 = 0.213\,\mathrm{V}\) [A1]

**Sensitivity** is the gradient: 39.9 mV per newton.

**Linearity.** The largest vertical distance from a point to the line is 10.6 mV (at 20 N and at 30 N). The full-scale span is \(0.039886 \times 50 = 1.99\,\mathrm{V}\). [M1]
Non-linearity \(= 10.6/1994 = 0.53\%\) of full scale. [A1]

**Convert.** \(F = (V - c)/m = (1.57 - 0.21286)/0.039886\) [M1]
\(= 34.0\,\mathrm{N}\) [A1]

**Check.** 34 N lies between the readings at 30 N (1.42 V) and 40 N (1.80 V). Good. Never use the line far outside the range you calibrated.
:::

If you also take readings while **unloading** and at 25 N get 1.20 V going up and 1.23 V coming down, the hysteresis is 30 mV, about 1.5% of the 1.99 V span. No single line can remove it, so it sets a limit on the accuracy.

## Choosing a sensor

The table gives the common types. Ranges and costs are typical; a data sheet gives the real ones.

| Sensor | Principle and output | Range, cost, weakness |
|---|---|---|
| NTC thermistor | resistance falls as it warms | −40 to 125 °C, low; very non-linear |
| Pt100 (platinum) | resistance rises 0.385 Ω/°C | −200 to 600 °C, medium; small change |
| Thermocouple (type K) | about 41 μV/°C | to 1200 °C, low; tiny signal, needs a reference junction |
| IC temperature sensor | 10 mV/°C voltage | −55 to 150 °C, low; limited range |
| LDR | resistance falls in light | dim to bright, low; slow |
| Photodiode | current ∝ light | wide, low; needs an amplifier |
| Potentiometer | voltage ∝ angle | one turn or less, low; wears out |
| Slotted opto switch | beam broken: on/off | any speed, low; dirt blocks it |
| Hall sensor | responds to a magnet | on/off or analogue, low; needs a magnet |
| Tachogenerator | e.m.f. ∝ speed | wide, medium; brushes wear |
| Load cell | strain gauges: millivolts | N to MN, medium; temperature |
| Piezoelectric | charge when force changes | wide, medium; cannot hold a steady force |
| Pressure sensor | gauges on a thin disc | wide, medium; damaged by overload |
| Ultrasonic | time of an echo | about 2 cm to 4 m, low; soft or slanted targets |
| Infrared ranger | reflected light: voltage | cm to about 1 m, low; non-linear |
| Laser ranger | time of flight of light | to many metres, medium to high; reflective or dark targets |

:::steps
1. State what must be measured, its range, and how accurate the answer must be.
2. State the conditions: temperature, dirt, vibration, water, space, power.
3. Shortlist sensors whose range covers the need, with some margin.
4. Check accuracy, response time and cost. Then check the signal: what conditioning does it need?
5. Plan how to calibrate it and how you would notice if it failed.
:::

:::tip Choose the sensor that fails safely
If a broken wire looks like "temperature fine", the sensor design is wrong. Arrange the circuit so that a fault reads as an alarm, as in the fridge-door switch in [Microcontrollers and programming](#eng.micro).
:::

## How the main sensors work

### Temperature

A **thermistor** is a small bead of semiconductor. In the common **NTC** (negative temperature coefficient) type, warming frees more charge carriers, so the resistance falls steeply. It is cheap and sensitive, but its curve is far from straight, so a program converts the reading with a table or a fitted formula.

A **resistance thermometer** such as the **Pt100** is a fine platinum wire or film with a resistance of 100 Ω at 0 °C. Platinum's resistance rises almost linearly, by about 0.385 Ω for each °C. It is stable and accurate, but the change is small, so it is read in a bridge or with a constant current.

A **thermocouple** is two different metals joined at one end. Where the junction is hot and the other ends are cooler, a small voltage appears that depends on the **difference** in temperature. So the temperature of the cool end, the **reference junction**, must be measured too (usually by an IC sensor on the circuit board) and added back.

An **IC temperature sensor** does the signal conditioning inside the chip and gives a voltage such as 10 mV per °C, which is why it is the easiest to use.

:::eg A type K thermocouple gives about 41 μV per °C of difference. Its reference junction is at 25 °C, and the meter reads 8.2 mV. Find the hot temperature, and the gain needed for a 5 V ADC to cover up to 500 °C.
**Difference.** \(8.2\,\mathrm{mV}/0.041 = 200\,\mathrm{°C}\) above the reference. [M1] [A1]

**Hot temperature.** \(200 + 25 = 225\,\mathrm{°C}\). [B1]

**Gain.** The largest difference is \(500 - 25 = 475\,\mathrm{°C}\), giving \(475 \times 0.041 = 19.5\,\mathrm{mV}\). [M1] For about 4.5 V, \(G = 4.5/0.0195 = 231\): choose 220. [A1]

**Check.** Forgetting the reference junction would read 200 °C instead of 225 °C. Thermocouple voltage is not perfectly linear, so a good instrument uses published tables.
:::

### Light

An **LDR** (light-dependent resistor) has a resistance that falls as light gets brighter, from hundreds of kilohms in the dark to hundreds of ohms in bright light. It is slow, taking many milliseconds to settle, but cheap. A **photodiode** passes a small current proportional to the light falling on it and responds in less than a microsecond, so it reads fast signals such as the pulses from a slotted disc or data on an optical fibre. That tiny current is usually turned into a voltage by a resistor or an op-amp.

### Position and angle

A **potentiometer** is a resistive track with a sliding contact. Across a supply, the slider voltage is proportional to its position, which is simple and cheap. The track wears, and the reading is noisy where dirt collects.

A **Hall sensor** gives a voltage when a magnetic field passes through a thin slice of semiconductor carrying a current. With a magnet on a moving part it senses position without touching, and it is used to count wheel turns and to time motor commutation.

An **encoder** uses slots or coded rings, as in the next section. It gives digital signals with no ADC and no wear.

:::eg A 10 kΩ potentiometer on 5.0 V measures a slider's position. The ADC input takes a negligible current, but a student adds a 10 kΩ load from the slider to 0 V. Find the voltage with the slider at the middle, with and without the load.
**Without load.** Half the supply, \(2.5\,\mathrm{V}\). [B1]

**With load.** The lower half (5 kΩ) is now in parallel with 10 kΩ: \(5 \times 10/15 = 3.33\,\mathrm{k\Omega}\). [M1] [A1]

\(V = 5.0 \times 3.33/(5 + 3.33) = 2.0\,\mathrm{V}\). [M1] [A1]

**Decide.** The load has spoiled the straight line: an error of 0.5 V, or 10% of full scale. Feed the slider into a voltage follower, or use a much larger input resistance. This is a **loading error**, as in [Circuit analysis](#eng.electrical).
:::

### Speed

A **tachogenerator** is a small d.c. motor run as a generator: its e.m.f. is proportional to its speed, as in [Transformers, motors and generators](#eng.motors). The sign of the voltage tells the direction. Encoders are now more common, since a microcontroller can count pulses directly.

### Force, pressure and vibration

A **load cell** is a shaped piece of metal with strain gauges on it, so that a force gives a predictable strain and therefore a voltage. A **pressure sensor** is a thin diaphragm that bulges under pressure, with gauges (often etched into silicon) on its face. A **piezoelectric** crystal produces a charge when squeezed. It is excellent for knocks and vibration, but the charge leaks away, so it cannot measure a steady force.

### Distance

**Ultrasonic** and **laser** rangers time an echo. **Infrared** triangulation rangers shine a dot and see where the reflection lands on a detector: the voltage changes non-linearly with distance.

## Potential dividers with sensors

A resistive sensor becomes a voltage with one more resistor. Recall the divider: with the sensor \(R_T\) at the bottom and a fixed resistor \(R\) above it,

\[V_{out} = V_s \frac{R_T}{R + R_T}\]

so for an NTC thermistor, \(V_{out}\) **rises** as it gets colder.

Which fixed resistor gives the biggest change in voltage for a small change in temperature? There is a clean answer.

:::proof Why the best fixed resistor equals the sensor's resistance
The sensitivity is \(\dfrac{\mathrm dV}{\mathrm d\theta} = \dfrac{\mathrm dV}{\mathrm dR_T}\dfrac{\mathrm dR_T}{\mathrm d\theta}\), with \(\theta\) the temperature.

By the quotient rule, \(\dfrac{\mathrm dV}{\mathrm dR_T} = V_s\dfrac{(R + R_T) - R_T}{(R + R_T)^2} = \dfrac{V_s R}{(R + R_T)^2}\).

The sensor's \(\mathrm dR_T/\mathrm d\theta\) does not depend on \(R\). So find the \(R\) that makes \(g(R) = \dfrac{R}{(R + R_T)^2}\) greatest.

\(\dfrac{\mathrm dg}{\mathrm dR} = \dfrac{(R + R_T)^2 - 2R(R + R_T)}{(R + R_T)^4} = \dfrac{R_T - R}{(R + R_T)^3}\).

This is positive for \(R < R_T\) and negative for \(R > R_T\), so the greatest value is at \(R = R_T\).
:::

So choose \(R\) near the sensor's resistance **at the temperature that matters most**, not at room temperature.

:::eg A greenhouse alarm must sound below 5 °C. The data sheet gives the thermistor:

| θ / °C | 0 | 5 | 10 | 15 | 20 | 25 |
|---|---|---|---|---|---|---|
| R / kΩ | 33.6 | 25.9 | 20.2 | 15.8 | 12.5 | 10.0 |

Design a 5.0 V divider and find the ADC threshold.

**Fixed resistor.** At 5 °C the thermistor is 25.9 kΩ, so choose the nearest E24 value, **27 kΩ**, above the thermistor. [B1]

**Voltage at 5 °C.** \(V = 5.0 \times 25.9/(27 + 25.9)\) [M1]
\(= 2.45\,\mathrm{V}\) [A1]

**Threshold.** The voltage rises as it gets colder, so the alarm is for readings above \(2.45 \times 1024/5.0 = 501\). [M1] [A1]

**Sensitivity near 5 °C.** \(V(0) = 2.77\,\mathrm{V}\) and \(V(10) = 2.14\,\mathrm{V}\), so the slope is about \(63\,\mathrm{mV\,°C^{-1}}\). One ADC step (4.88 mV) is about 0.08 °C. [B1]

**Self-heating.** The current is \(5.0/52.9\,\mathrm{k\Omega} = 95\,\mathrm{\mu A}\), so the thermistor takes \(I^2R = 0.23\,\mathrm{mW}\). A data sheet dissipation constant of 2 mW per °C means it warms itself by only 0.12 °C. [B1]

**Decide.** The design is sound. The accuracy is set by the thermistor's tolerance, not by the ADC, so calibrate it at 5 °C.
:::

:::warn Self-heating
Current through a resistive sensor warms it, so it reports a temperature above its surroundings. Use the largest resistances that the noise allows, or switch the sensor on only while you read it.
:::

## The Wheatstone bridge and strain gauges

A strain gauge changes its resistance by only a tiny fraction. A single divider would give a large voltage with a tiny change on top. The bridge subtracts a second divider so that only the change remains. You met it in [Op-amps and filters](#eng.opamps); here is why it balances.

A bridge is two dividers across the same supply \(V_s\). With \(R_1\) above \(R_2\) on the left and \(R_3\) above \(R_4\) on the right,

:::key Wheatstone bridge
\[V_{out} = V_s\left(\frac{R_4}{R_3 + R_4} - \frac{R_2}{R_1 + R_2}\right)\]
It is **balanced** (\(V_{out} = 0\)) when \(\dfrac{R_1}{R_2} = \dfrac{R_3}{R_4}\).
:::

A balanced bridge ignores changes in the supply voltage to first order, which is one reason it is used with weak signals.

:::formula Strain gauge
\[\frac{\Delta R}{R} = GF\,\varepsilon \qquad V_{out} \approx \frac{V_s\,GF\,\varepsilon}{4}\ \text{(quarter bridge)}\]
\(GF\) is the gauge factor (about 2 for metal foil) and \(\varepsilon\) the strain (no units). Strains are often quoted in **microstrain**: \(1\,\mathrm{\mu\varepsilon} = 10^{-6}\).
:::

:::proof Where the factor of 4 comes from
Start with four equal resistors \(R\), so the bridge is balanced. Straining the active gauge at the bottom right changes it to \(R(1 + x)\), where \(x = GF\,\varepsilon\).

The right-hand divider now gives \(\dfrac{V_sR(1 + x)}{R + R(1 + x)} = V_s\dfrac{1 + x}{2 + x}\), while the left one still gives \(\tfrac12V_s\).

Subtract: \(V_{out} = V_s\left(\dfrac{1 + x}{2 + x} - \dfrac12\right) = V_s\dfrac{2(1 + x) - (2 + x)}{2(2 + x)} = \dfrac{V_s\,x}{2(2 + x)}\).

A metal gauge has \(x\) of about 0.001, so \(2 + x\) is very nearly 2 and \(V_{out} \approx \dfrac{V_s\,x}{4}\). The error in this last step is only about 0.05%.
:::

A gauge is also sensitive to temperature. The cure is a **dummy gauge**: an identical gauge on an unloaded piece of the same metal, in the next arm of the bridge. Both change by the same temperature amount, which the bridge cancels, while only the active gauge is strained.

:::html
<figure class="fig small"><svg viewBox="0 0 320 236" role="img" aria-label="Wheatstone bridge. Left column: two equal fixed resistors R. Right column: a dummy gauge above an active gauge. The output voltage V out is measured between the two midpoints. The supply V s is across the top and bottom."><path class="ln thick" d="M70 24L230 24"/><text class="tl" x="246" y="28">V<tspan class="ts" dy="3">s</tspan></text><path class="ln thick" d="M70 214L230 214"/><text class="tl" x="246" y="218">0 V</text><path class="ln" d="M90 24L90 48"/><rect class="f2 s-ink sw1" x="84" y="48" width="12" height="32"/><path class="ln" d="M90 80L90 154"/><rect class="f2 s-ink sw1" x="84" y="154" width="12" height="32"/><path class="ln" d="M90 186L90 214"/><circle class="fi" cx="90" cy="24" r="2.8"/><circle class="fi" cx="90" cy="214" r="2.8"/><circle class="fi" cx="90" cy="117" r="2.8"/><path class="ln" d="M210 24L210 48"/><rect class="f2 s-ink sw1" x="204" y="48" width="12" height="32"/><path class="ln" d="M210 80L210 154"/><rect class="f2 s-ink sw1" x="204" y="154" width="12" height="32"/><path class="ln" d="M210 186L210 214"/><circle class="fi" cx="210" cy="24" r="2.8"/><circle class="fi" cx="210" cy="214" r="2.8"/><circle class="fi" cx="210" cy="117" r="2.8"/><path class="ln" d="M196 184L225 156" marker-end="url(#ahs)"/><path class="ln" d="M90 117L122 117"/><circle class="fp s-ink sw1" cx="126" cy="117" r="3"/><path class="ln" d="M210 117L178 117"/><circle class="fp s-ink sw1" cx="174" cy="117" r="3"/><text class="tl" x="150" y="107" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><text class="tl" x="76" y="68" text-anchor="end">R</text><text class="tl" x="76" y="174" text-anchor="end">R</text><text class="tl" x="224" y="68">dummy</text><text class="tl" x="234" y="174">active</text></svg><figcaption>A quarter bridge with a dummy gauge. Both gauges feel the same temperature; only the active one is stretched, so temperature cancels and strain remains.</figcaption></figure>
:::

Now follow one signal through the whole chain.

:::eg A load cell is a steel bar, 10 mm × 10 mm, pulled by forces up to 10 kN. A 120 Ω gauge (\(GF = 2.1\)) along the bar is in a quarter bridge on 5.0 V, with a dummy gauge. Choose an amplifier gain for a 10-bit, 5 V ADC and find the force resolution.
**Stress.** \(\sigma = F/A = 10\,000/100 = 100\,\mathrm{MPa}\). [B1] Structural steel S275 yields at 275 MPa, so the safety factor is 2.75.

**Strain.** \(\varepsilon = \sigma/E = 100/210\,000 = 4.76 \times 10^{-4}\) (476 με). [B1]

**Resistance change.** \(\Delta R = R\,GF\,\varepsilon = 120 \times 2.1 \times 4.76 \times 10^{-4} = 0.120\,\mathrm{\Omega}\). [B1]

**Bridge output.** \(V = V_s\,GF\,\varepsilon/4 = 5.0 \times 2.1 \times 4.76 \times 10^{-4}/4\) [M1]
\(= 1.25\,\mathrm{mV}\) [A1]

**Gain.** Allow 50% overload (15 kN, 1.875 mV) without exceeding about 4.5 V: \(G \le 4.5/0.001875 = 2400\). Choose an instrumentation amplifier with \(G = 2000\): the output at 10 kN is 2.50 V. [M1] [A1]

**ADC.** \(2.50/4.883\,\mathrm{mV} = 512\) counts for 10 kN, so one count is \(10\,000/512 = 20\,\mathrm{N}\). [A1]

**Check and decide.** A resolution of 20 N in 10 kN is 0.2%. For a luggage scale that is poor. A 12-bit ADC would cut it to 5 N, and more active gauges in the bridge would cut it further. The amplifier's own offset and noise must be far below \(20\,\mathrm{N} \times 0.125\,\mathrm{\mu V\,N^{-1}} = 2.5\,\mathrm{\mu V}\) at its input, which is why load cells use good instrumentation amplifiers.
:::

### More active gauges: half and full bridges

Most small load cells are **beams that bend**. The top surface stretches and the bottom surface is squashed by the same strain. So one gauge can grow while another shrinks, and the bridge can use both.

| Bridge | Gauges that work | Output |
|---|---|---|
| quarter | one | \(V_sGF\varepsilon/4\) |
| half | one stretched, one squashed, in the same divider | \(V_sGF\varepsilon/2\) |
| full | two stretched, two squashed, in opposite places | \(V_sGF\varepsilon\) |

:::proof Why the half and full bridges give more
Put the stretched gauge \(R(1 + x)\) below the squashed one \(R(1 - x)\) in the right-hand divider. Their sum is exactly \(2R\), so this divider gives \(V_s\dfrac{1 + x}{2}\).

Subtract the left divider's \(\tfrac12V_s\): \(V_{out} = \tfrac12V_sx\), exactly proportional to the strain.

In the full bridge the left divider has the two gauges the other way up and gives \(V_s\dfrac{1 - x}{2}\). The difference is \(V_{out} = V_sx\).
:::

If the temperature changes, all the gauges in a divider change together, so its output stays the same. A half or full bridge therefore needs no dummy gauge.

:::eg A kitchen scale has a bending beam with four gauges (\(GF = 2.1\)) in a full bridge on 5.0 V. At its full load of 50 N the surface strain is 400 με. Find the bridge output, choose a gain, and find the smallest mass step with a 10-bit and with a 12-bit ADC (5.0 V range).
**Bridge output.** \(V = V_sGF\varepsilon = 5.0 \times 2.1 \times 400 \times 10^{-6} = 4.2\,\mathrm{mV}\). [M1] [A1] A quarter bridge would give only 1.05 mV.

**Gain.** \(G = 1000\) gives 4.2 V at full load, with some room left for overload. [B1]

**10-bit.** \(4.2/0.004883 = 860\) counts, so one count is \(50/860 = 0.058\,\mathrm{N}\), or 5.9 g. [M1] [A1]

**12-bit.** Each step is four times finer: 1.5 g. [A1]

**Decide.** Cooks weigh flour to the nearest few grams, so choose the 12-bit ADC. The full bridge costs three more gauges, but it gives four times the signal and cancels temperature.
:::

## Matching the sensor to the ADC

An ADC measures 0 to 5 V. A sensor that only swings from 0.2 V to 0.8 V uses a small part of that range and throws away resolution. An op-amp can **subtract** the offset and **multiply** the span.

:::eg A position sensor gives 0.20 V at one end of its travel and 0.80 V at the other. The ADC is 10-bit, 0 to 5.0 V. Improve the use of the ADC.
**Without conditioning** the span is 0.60 V, which is \(0.60/0.004883 = 123\) counts. [B1]

**Target.** Map 0.20 V to 0 V and 0.80 V to 5.0 V: the gain must be at most \(5.0/0.60 = 8.33\). [M1] [A1]

**Choose** a difference amplifier that subtracts 0.20 V with \(R_F/R_1 = 82\,\mathrm{k\Omega}/10\,\mathrm{k\Omega} = 8.2\). Then \(V = 8.2\,(V_{sensor} - 0.20)\) runs from 0 to 4.92 V. [M1] [A1]

**Result.** 1007 counts instead of 123, more than eight times finer. [A1]

**Check.** The top is 4.92 V, safely under 5.0 V, so a slightly higher sensor output is not clipped. The reference 0.20 V must itself be steady, or its drift becomes an error.
:::

### Other jobs of signal conditioning

Amplifying and shifting are not the only jobs. Conditioning may also:

- **buffer** a sensor, with a voltage follower, so that the next stage draws no current from it;
- **square up** a slow or noisy pulse with a Schmitt trigger, so that each slot of a disc gives exactly one count;
- **linearise** a curved sensor, either with a series resistor or, more often, with a table or formula in the program;
- **protect** the ADC, with a series resistor and clamp diodes, from voltages outside 0 to 5 V (clamp diodes conduct if the pin voltage goes more than a diode drop above 5 V or below 0 V, holding it close to that range);
- **isolate** the circuit from motors or mains with an optocoupler: a small LED and light sensor sealed in one package, so the signal crosses as light with no electrical connection.

## The error budget

Each stage adds some uncertainty. To estimate the total, list the sources, express each in the units of the final answer, and combine them.

:::key Combining independent errors
If the errors are independent and random, the total is about
\[e_{total} = \sqrt{e_1^2 + e_2^2 + e_3^2 + \cdots}\]
rather than their straight sum, because they are unlikely all to be at their worst, in the same direction, at once.
:::

:::eg A temperature measurement has a thermistor uncertainty of ±0.30 °C, a divider resistor tolerance equivalent to ±0.20 °C, self-heating of +0.12 °C and an ADC step of 0.08 °C. Estimate the total and say what to improve.
**Self-heating** is a one-sided, predictable error, so correct for it in software or calibrate it out. [B1]

**Random parts:** \(\sqrt{0.30^2 + 0.20^2 + 0.08^2} = \sqrt{0.1364} = 0.37\,\mathrm{°C}\) [M1] [A1]

**Improve** the biggest term: a better thermistor, or a calibration of the whole chain at one known temperature. [B1]

**Note.** The ADC step is almost irrelevant here: buying a 16-bit converter would not help.
:::

## Filtering out noise

Real signals carry **noise**: random jitter from the circuit, and hum at 50 Hz picked up from mains wiring. Two simple tools remove much of it.

**Averaging.** Take \(N\) readings and use their mean. If the noise is random and independent from reading to reading, its size falls by a factor of \(\sqrt N\), as in [Linear combinations of random variables](#math.s2.linear). Sixteen readings give a quarter of the noise.

:::proof Why averaging N readings divides the noise by √N
Each reading is the true value plus noise of variance \(\sigma^2\), where the noises are independent. The variance of a sum of independent variables is the sum of their variances: \(N\sigma^2\). Dividing the sum by \(N\) divides the variance by \(N^2\), leaving \(\sigma^2/N\). The standard deviation is the square root, \(\sigma/\sqrt N\).
:::

Averaging over exactly **20 ms**, one mains period, also removes 50 Hz hum, because a whole cycle of a sine wave averages to zero.

**RC low-pass filter.** A resistor and capacitor let slow changes through and weaken fast ones, with break frequency \(f_b = 1/(2\pi RC)\), as in [Op-amps and filters](#eng.opamps).

:::eg A weighing signal changes slowly but carries 50 Hz hum. Design an RC filter with a break near 5 Hz using \(R = 10\,\mathrm{k\Omega}\), and check the hum and the delay.
\(C = 1/(2\pi f_b R) = 1/(2\pi \times 5 \times 10\,000) = 3.18\,\mathrm{\mu F}\), so choose 3.3 μF. [M1]
Then \(f_b = 4.82\,\mathrm{Hz}\). [A1]

**Hum.** The gain of a low-pass filter is \(1/\sqrt{1 + (f/f_b)^2}\), which at 50 Hz is \(0.096\): the hum is cut to under a tenth. [B1]

**Delay.** \(\tau = RC = 33\,\mathrm{ms}\), and the output is within 1% after about \(5\tau = 165\,\mathrm{ms}\). [B1]

**Decide.** Fine for a scale read by a person. For a fast force test it would smear the peaks: raise \(f_b\) and use more stages or software filtering instead.
:::

## Measuring distance: ultrasonic ranging

An ultrasonic sensor sends a short burst of sound above human hearing (about 40 kHz) and times the echo.

:::formula Distance from an echo
\[d = \frac{vt}{2}\]
\(v\) is the speed of sound in air and \(t\) the time from sending to receiving. The division by 2 is there because the sound goes **there and back**. In air, \(v \approx 331.3 + 0.606\theta\) in m s⁻¹, with \(\theta\) in °C.
:::

:::eg A sensor mounted 1.50 m above the floor of an empty water tank measures an echo time of 5.20 ms at 20 °C. Find the depth of water.
Speed of sound \(v = 331.3 + 0.606 \times 20 = 343.4\,\mathrm{m\,s^{-1}}\). [B1]
Distance to the water \(d = 343.4 \times 0.00520/2\) [M1]
\(= 0.893\,\mathrm{m}\) [A1]
Depth \(= 1.50 - 0.893 = 0.607\,\mathrm{m}\). [A1]

**Temperature error.** If the air were at 0 °C but the program still used 343.4 m s⁻¹, the true distance would be \(331.3 \times 0.00520/2 = 0.861\,\mathrm{m}\): an error of 32 mm. [B1]

**Decide.** For a level gauge outdoors, add a temperature sensor and correct \(v\). Also check that the beam does not hit the tank wall or a pipe first.
:::

## Rotation and position: slotted and coded discs

To measure how fast a wheel turns, fix a disc with slots on the shaft and shine a light through it onto a photodiode or slotted opto switch. Each slot makes one pulse.

:::key Slotted discs
\[\text{rev s}^{-1} = \frac{\text{pulses per second}}{\text{slots}}\]
The resolution over a counting time \(T\) is one pulse, \(1/(N T)\) rev s⁻¹ for \(N\) slots.
:::

A disc with one row of slots tells you speed and how far it has turned, but not which way. Put a second sensor a quarter of a slot away. The two square waves, A and B, are then a quarter cycle apart. Look at B at the moment A goes from 0 to 1: B is 0 when the disc turns one way and 1 when it turns the other. This pair of signals is called **quadrature**, and counting every change of both gives four counts per slot.

:::eg A robot wheel of radius 35 mm carries a 20-slot disc. In 0.50 s the counter records 47 pulses. Find the speed of the robot.
Pulses per second \(= 47/0.50 = 94\). [B1]
Rev per second \(= 94/20 = 4.7\). [M1]
Speed \(v = 2\pi r \times 4.7 = 2\pi \times 0.035 \times 4.7\), the rolling rule of [Machines and mechanisms](#eng.mechanics) [M1]
\(= 1.03\,\mathrm{m\,s^{-1}}\) [A1]

**Resolution.** One pulse in 0.5 s is 0.1 rev s⁻¹, or 22 mm s⁻¹. [B1]

**Check and decide.** At a crawl of 0.05 m s⁻¹ only about 4.5 pulses arrive each second, so counting becomes very coarse. At low speed, **time the gap between pulses** instead (about 0.22 s), which gives a much finer answer.
:::

### Absolute discs: binary and Gray code

A slotted disc counts changes. An **absolute** disc gives the position straight away, even after a power cut: it has several rings, each with its own sensor, and the pattern across the rings is a code number for the sector. With \(n\) rings there are \(2^n\) sectors, so the resolution is \(360^\circ/2^n\).

A plain binary pattern has a flaw. Going from sector 3 (011) to sector 4 (100), all three bits change. The sensors never switch at exactly the same instant, so for a moment the disc may read 111 or 000, a position it never passed.

:::def Gray code
A binary code in which successive numbers differ in **one bit only**.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 280 268" role="img" aria-label="A disc with three concentric rings divided into eight equal sectors of 45 degrees. Reading clockwise from the top, the sectors give the Gray codes 000, 001, 011, 010, 110, 111, 101 and 100, with the inner ring as the first bit."><path class="fp s-ink sw1" d="M140 46A88 88 0 0 1 202.2 71.8L188.1 85.9A68 68 0 0 0 140 66Z"/><path class="fp s-ink sw1" d="M140 66A68 68 0 0 1 188.1 85.9L173.9 100.1A48 48 0 0 0 140 86Z"/><path class="fp s-ink sw1" d="M140 86A48 48 0 0 1 173.9 100.1L159.8 114.2A28 28 0 0 0 140 106Z"/><text class="tl" x="181.3" y="38.2" text-anchor="middle">000</text><path class="fi" d="M202.2 71.8A88 88 0 0 1 228 134L208 134A68 68 0 0 0 188.1 85.9Z"/><path class="fp s-ink sw1" d="M188.1 85.9A68 68 0 0 1 208 134L188 134A48 48 0 0 0 173.9 100.1Z"/><path class="fp s-ink sw1" d="M173.9 100.1A48 48 0 0 1 188 134L168 134A28 28 0 0 0 159.8 114.2Z"/><text class="tl" x="239.8" y="96.7" text-anchor="middle">001</text><path class="fi" d="M228 134A88 88 0 0 1 202.2 196.2L188.1 182.1A68 68 0 0 0 208 134Z"/><path class="fi" d="M208 134A68 68 0 0 1 188.1 182.1L173.9 167.9A48 48 0 0 0 188 134Z"/><path class="fp s-ink sw1" d="M188 134A48 48 0 0 1 173.9 167.9L159.8 153.8A28 28 0 0 0 168 134Z"/><text class="tl" x="239.8" y="179.3" text-anchor="middle">011</text><path class="fp s-ink sw1" d="M202.2 196.2A88 88 0 0 1 140 222L140 202A68 68 0 0 0 188.1 182.1Z"/><path class="fi" d="M188.1 182.1A68 68 0 0 1 140 202L140 182A48 48 0 0 0 173.9 167.9Z"/><path class="fp s-ink sw1" d="M173.9 167.9A48 48 0 0 1 140 182L140 162A28 28 0 0 0 159.8 153.8Z"/><text class="tl" x="181.3" y="237.8" text-anchor="middle">010</text><path class="fp s-ink sw1" d="M140 222A88 88 0 0 1 77.8 196.2L91.9 182.1A68 68 0 0 0 140 202Z"/><path class="fi" d="M140 202A68 68 0 0 1 91.9 182.1L106.1 167.9A48 48 0 0 0 140 182Z"/><path class="fi" d="M140 182A48 48 0 0 1 106.1 167.9L120.2 153.8A28 28 0 0 0 140 162Z"/><text class="tl" x="98.7" y="237.8" text-anchor="middle">110</text><path class="fi" d="M77.8 196.2A88 88 0 0 1 52 134L72 134A68 68 0 0 0 91.9 182.1Z"/><path class="fi" d="M91.9 182.1A68 68 0 0 1 72 134L92 134A48 48 0 0 0 106.1 167.9Z"/><path class="fi" d="M106.1 167.9A48 48 0 0 1 92 134L112 134A28 28 0 0 0 120.2 153.8Z"/><text class="tl" x="40.2" y="179.3" text-anchor="middle">111</text><path class="fi" d="M52 134A88 88 0 0 1 77.8 71.8L91.9 85.9A68 68 0 0 0 72 134Z"/><path class="fp s-ink sw1" d="M72 134A68 68 0 0 1 91.9 85.9L106.1 100.1A48 48 0 0 0 92 134Z"/><path class="fi" d="M92 134A48 48 0 0 1 106.1 100.1L120.2 114.2A28 28 0 0 0 112 134Z"/><text class="tl" x="40.2" y="96.7" text-anchor="middle">101</text><path class="fp s-ink sw1" d="M77.8 71.8A88 88 0 0 1 140 46L140 66A68 68 0 0 0 91.9 85.9Z"/><path class="fp s-ink sw1" d="M91.9 85.9A68 68 0 0 1 140 66L140 86A48 48 0 0 0 106.1 100.1Z"/><path class="fi" d="M106.1 100.1A48 48 0 0 1 140 86L140 106A28 28 0 0 0 120.2 114.2Z"/><text class="tl" x="98.7" y="38.2" text-anchor="middle">100</text><circle class="ln thin" cx="140" cy="134" r="28" fill="none"/><circle class="ln thin" cx="140" cy="134" r="48" fill="none"/><circle class="ln thin" cx="140" cy="134" r="68" fill="none"/><circle class="ln thin" cx="140" cy="134" r="88" fill="none"/><path class="ln thin" d="M140 106L140 46"/><path class="ln thin" d="M159.8 114.2L202.2 71.8"/><path class="ln thin" d="M168 134L228 134"/><path class="ln thin" d="M159.8 153.8L202.2 196.2"/><path class="ln thin" d="M140 162L140 222"/><path class="ln thin" d="M120.2 153.8L77.8 196.2"/><path class="ln thin" d="M112 134L52 134"/><path class="ln thin" d="M120.2 114.2L77.8 71.8"/><text class="tl" x="140" y="138" text-anchor="middle">disc</text></svg><figcaption>A 3-bit Gray-code disc. A filled segment reads 1. The inner ring is the most significant bit. Going round, only one ring changes at each boundary.</figcaption></figure>
:::

:::key Converting between binary and Gray code
**Binary to Gray:** keep the first bit; each later Gray bit is 1 if that binary bit **differs** from the one before it.
**Gray to binary:** keep the first bit; each later binary bit is the previous binary bit **exclusive-OR** the Gray bit (flip the previous bit whenever the Gray bit is 1).
:::

:::eg (a) Write sector 5 in Gray code. (b) A disc reads the Gray code 110. Which sector is that?
(a) 5 is 101 in binary. First bit 1. Second: binary 0 differs from 1, so 1. Third: binary 1 differs from 0, so 1. Gray code **111**. [M1] [A1]
(b) First bit 1. Second: \(1 \oplus 1 = 0\). Third: \(0 \oplus 0 = 0\). Binary 100, so sector **4**. [M1] [A1]

**Check** on the disc: sector 4 is labelled 110.
:::

A ten-ring disc has 1024 sectors, a resolution of \(0.35^\circ\). Robot joints and lathe spindles use absolute encoders so that they know their position as soon as they are switched on.

## Actuators: making things move

:::def Actuator
A device that turns an electrical or pressure signal into movement or force.
:::

| Actuator | Movement | Choose it for |
|---|---|---|
| D.c. motor with gearbox | continuous rotation | wheels, winches |
| Servo | goes to a set angle | steering, flaps |
| Stepper | fixed steps of rotation | printers, small machines |
| Solenoid | short push or pull | latches, valves |
| Relay | switches another circuit | mains loads from logic |
| Piezoelectric | very small, fast movements | buzzers, inkjet print heads, fine positioning |
| Pneumatic cylinder | fast straight push | clamping, pick and place |
| Hydraulic cylinder | very large straight force | diggers, presses |

Motors, servos and steppers are covered in [Transformers, motors and generators](#eng.motors). In short, a **d.c. motor** turns as long as it is powered and needs a sensor if its speed or position matters. A **servo** contains that sensor and its own controller, and goes to the angle you command. A **stepper** moves one fixed step for each pulse, so it can be positioned by counting, as long as the load never makes it miss a step.

A **relay** is a switch worked by a coil: a small current in the coil closes contacts that carry a larger or separate circuit, with no electrical connection between the two. Relays and the flyback diode that protects the driving transistor are in [Diodes, transistors and power supplies](#eng.electronics). A **solenoid** is a coil with a sliding iron core: current pulls the core in, and a spring returns it. Its force falls quickly as the gap grows, so strokes are short, and holding it needs continuous current, which warms it.

A **piezoelectric** actuator works the piezoelectric sensor backwards: a voltage makes the crystal change shape by a tiny amount, very quickly. A thin disc bonded to metal makes a buzzer, and stacks of crystals position things to fractions of a micrometre.

### Pneumatics

A **pneumatic** system uses compressed air, commonly at about 6 bar (0.6 MPa) above atmospheric pressure. A cylinder pushes a piston; a **valve** chooses which side gets the air; **flow restrictors** set the speed.

:::html
<figure class="fig small"><svg viewBox="0 0 330 300" role="img" aria-label="Pneumatic circuit. At the top a double acting cylinder with a piston and rod. A pipe from each end of the cylinder passes through a one way flow control, a restrictor, to a 5 by 2 valve. The valve is fed with compressed air at 6 bar and has two exhaust ports."><rect class="f2 s-ink sw1" x="40" y="24" width="200" height="44"/><rect class="fm s-ink sw1" x="120" y="24" width="12" height="44"/><rect class="fm s-ink sw1" x="132" y="40" width="164" height="12"/><text class="tl" x="206" y="16" text-anchor="middle">cylinder</text><text class="tl" x="302" y="34" text-anchor="middle">rod</text><path class="ln" d="M56 68L56 120"/><rect class="f1 s-ink sw1" x="48" y="120" width="16" height="30"/><path class="ln" d="M40 150L72 120" marker-end="url(#ahs)"/><path class="ln" d="M56 150L56 180"/><text class="tl" x="78" y="139">A</text><path class="ln" d="M224 68L224 120"/><rect class="f1 s-ink sw1" x="216" y="120" width="16" height="30"/><path class="ln" d="M208 150L240 120" marker-end="url(#ahs)"/><path class="ln" d="M224 150L224 180"/><text class="tl" x="202" y="139" text-anchor="end">B</text><path class="ln" d="M56 180L116 180"/><path class="ln" d="M116 180L116 200"/><path class="ln" d="M224 180L164 180"/><path class="ln" d="M164 180L164 200"/><rect class="f1 s-ink sw1" x="90" y="200" width="100" height="40"/><text class="tl" x="140" y="224" text-anchor="middle">5/2 valve</text><path class="ln" d="M140 264L140 244" marker-end="url(#ahs)"/><text class="tl" x="140" y="280" text-anchor="middle">supply, 6 bar</text><path class="ln" d="M104 240L104 260" marker-end="url(#ahs)"/><path class="ln" d="M176 240L176 260" marker-end="url(#ahs)"/><text class="tl" x="86" y="276" text-anchor="end">exhaust</text><text class="tl" x="194" y="276">exhaust</text><text class="tl" x="140" y="139" text-anchor="middle">flow controls</text></svg><figcaption>A double-acting cylinder driven by a 5/2 valve. A and B are one-way flow controls: each lets air pass freely into the cylinder and restricts it only on the way out. Compressed air pushes the piston one way while the other side empties through a restrictor, which sets the speed.</figcaption></figure>
:::

The valve is called 5/2 because it has five ports and two positions. In one position, air goes to the left end of the cylinder and the right end empties to the atmosphere; in the other, the reverse. A **double-acting** cylinder is pushed both ways by air; a **single-acting** one is returned by a spring.

:::formula Cylinder force
\[F = pA \qquad A_{extend} = \frac{\pi D^2}{4} \qquad A_{retract} = \frac{\pi (D^2 - d^2)}{4}\]
\(D\) is the bore, \(d\) the rod diameter and \(p\) the gauge pressure. Friction reduces the force, often by 10 to 20%.
:::

Why use air at all?

- **Force:** \(F = pA\) gives hundreds of newtons from a small, cheap cylinder.
- **Speed:** air flows fast, so strokes take a fraction of a second.
- **Exhaust:** used air goes to the room through a silencer. No return pipe is needed, and a small leak is clean.
- **Compressibility:** air squashes, which cushions shocks but makes it hard to stop part-way. **Hydraulics** uses oil, which barely squashes, at pressures often above 100 bar: stiff, precise and very strong, but it needs a return pipe and leaks make a mess.

:::eg A pneumatic clamp must press with at least 400 N, on a 6 bar supply. Friction takes 15%. Standard bores are 25, 32 and 40 mm. Choose, and find the retract force with a 12 mm rod and the free air used per cycle of 50 mm stroke.
**Area needed.** \(pA \times 0.85 \ge 400\), so \(A \ge 400/(0.85 \times 0.6 \times 10^6) = 7.84 \times 10^{-4}\,\mathrm{m^2}\). [M1]
That is \(D \ge 31.6\,\mathrm{mm}\), so choose the **32 mm** bore. [A1]

**Extend force.** \(0.6 \times 10^6 \times \pi \times 0.016^2 \times 0.85 = 410\,\mathrm{N}\). [A1] A 25 mm bore would give only 250 N.

**Retract force.** \(0.6 \times 10^6 \times \dfrac{\pi}{4}(0.032^2 - 0.012^2) \times 0.85 = 352\,\mathrm{N}\). [B1]

**Air per cycle.** Extend volume \(8.04 \times 10^{-4} \times 0.05 = 4.02 \times 10^{-5}\,\mathrm{m^3}\), retract \(6.91 \times 10^{-4} \times 0.05 = 3.46 \times 10^{-5}\,\mathrm{m^3}\), total \(7.48 \times 10^{-5}\,\mathrm{m^3}\) at 7.01 bar absolute. At 1.01 bar it would fill \(7.48 \times 10^{-5} \times 7.01/1.01 = 5.19 \times 10^{-4}\,\mathrm{m^3}\), about **0.52 litres**, assuming constant temperature. [M1] [A1]

**Decide.** 410 N only just clears 400 N. If a worn seal or a sagging supply could push it under, move to 40 mm.
:::

:::eg A kitchen bin lid of mass 1.2 kg has its centre of mass 150 mm from the hinge. It must open by hand-wave, hold open for a few seconds and run from batteries. Choose an actuator.
**Torque needed** with the lid level: \(T = mgr = 1.2 \times 9.81 \times 0.15 = 1.77\,\mathrm{N\,m}\). [M1] [A1]

**Options.** A solenoid gives a short stroke and draws a large holding current: poor. A pneumatic cylinder needs a compressor: absurd in a kitchen. A servo or a geared motor with limit switches both work. [B1]

**The catch.** A hobby servo sold as "2.0 N m" means 2.0 N m at **stall**. Holding 1.77 N m, close to stall, would overheat it and flatten the battery. [B1]

**Decision.** Add a spring that carries about 70% of the weight's torque, leaving 0.53 N m. The same servo then works with a factor of nearly 4 in hand, moves the lid quietly and holds it without strain. A distance sensor or a light beam triggers it. [B1] [B1]
:::

## Designing the whole system

:::exam Justifying a choice
Marks come from linking a property to the **need**. "A thermocouple, because the furnace reaches 900 °C, which is far above the range of a thermistor, and it is small enough to respond quickly" scores; "a thermocouple because it is good" does not. Name the conditioning it needs (amplifier, reference junction) and one weakness.
:::

:::board
The Eduqas A Level Electronics Data Booklet does not print the potential-divider equation, so you must learn it. It does print the difference-amplifier output and the ADC resolution (input range ÷ \(2^n\)).
:::

:::eg Spot the error: a 350 Ω strain gauge with \(GF = 2.1\) reads 800 microstrain. Find the change in resistance.
A student wrote this.

Line 1: \(\dfrac{\Delta R}{R} = GF \times \varepsilon\)

Line 2: \(\Delta R = 350 \times 2.1 \times 800\)

Line 3: \(\Delta R = 588\,000\,\Omega\)

Line 1 is correct [B1]. **Line 2 is wrong:** "800 microstrain" means \(800 \times 10^{-6}\), and the factor was dropped. It earns [M0], so line 3 earns [A0].

Correct working: \(\Delta R = 350 \times 2.1 \times 800 \times 10^{-6}\) [M1]
\(= 0.588\,\Omega\) [A1]

A quick check catches this: a metal gauge changes by well under 1%, so a change larger than the gauge itself is impossible.
:::

:::try Practice
Q: List the stages of the measurement chain in a digital thermometer that uses a thermistor.
A: Thermistor (sensor) → divider and filter (conditioning) → ADC → microcontroller converts the count to °C using a calibration table → display.
Q: Which sensor would you use for the air temperature in a furnace at 900 °C, and why?
A: A type K thermocouple: its range reaches beyond 900 °C and it is small and robust. It needs an amplifier and a reference junction.
Q: An LDR has 5 kΩ in bright light and 100 kΩ in the dark. It is at the bottom of a divider below 10 kΩ on 9.0 V. Find the output in each case.
A: Light: \(9.0 \times 5/15 = 3.0\,\mathrm{V}\). Dark: \(9.0 \times 100/110 = 8.2\,\mathrm{V}\).
Q: A quarter bridge on 10 V has a gauge of \(GF = 2.0\) strained by 300 με. Find its output.
A: \(10 \times 2.0 \times 300 \times 10^{-6}/4 = 1.5\,\mathrm{mV}\).
Q: Write the number 6 in 3-bit Gray code.
A: 6 is 110. First bit 1; second differs? 1 and 1 no: 0; third: 0 differs from 1: 1. Gray code 101.
Q: A 36-slot disc gives 90 pulses per second. Find the speed of the shaft in rev s⁻¹ and rev min⁻¹.
A: \(90/36 = 2.5\,\mathrm{rev\,s^{-1}} = 150\,\mathrm{rev\,min^{-1}}\).
Q: A scale reads 102.1, 102.0 and 102.2 g for a 100.0 g mass. Describe its precision and accuracy.
A: Precise (readings agree within 0.2 g) but not accurate (about 2 g high). Calibration can remove the offset.
Q: A probe with a time constant of 2.0 s moves from air at 20 °C into water at 80 °C. What does it read after 3.0 s?
A: \(80 - 60e^{-3.0/2.0} = 66.6\,\mathrm{°C}\).
Q: A bending beam has one gauge on top and one underneath, joined as a half bridge on 8.0 V, with \(GF = 2.0\). Find the output at 250 με. Why does warming the beam not change it?
A: \(V = 8.0 \times 2.0 \times 250 \times 10^{-6}/2 = 2.0\,\mathrm{mV}\). Warming changes both gauges by the same fraction, so the voltage at their midpoint stays the same.
Q: A reading has random noise of 8.0 mV. How many readings must be averaged to bring it to 1.0 mV, and how long does that take at 0.10 ms per reading?
A: \(\sqrt N = 8\), so \(N = 64\), which takes 6.4 ms.
Q: A pressure reading has independent errors of ±0.6 kPa (sensor), ±0.3 kPa (amplifier) and ±0.2 kPa (ADC). Estimate the total. Which one would you improve first?
A: \(\sqrt{0.6^2 + 0.3^2 + 0.2^2} = 0.70\,\mathrm{kPa}\). The sensor: halving its error brings the total to 0.47 kPa, while removing the ADC error altogether leaves 0.67 kPa.
Q: Choose an actuator, with a reason, for (a) firing tiny drops of ink thousands of times a second; (b) holding a greenhouse window at any angle between 0° and 60°; (c) letting a 5 V microcontroller switch a separate 24 V heater circuit; (d) lifting a loaded digger arm; (e) moving a printer's paper by exact small steps.
A: (a) Piezoelectric: tiny but very fast movement. (b) A geared servo: it has its own position sensor and goes to the angle commanded. (c) A relay, with a transistor and a flyback diode: its contacts are separate from the coil circuit. (d) A hydraulic cylinder: very large force, and the oil hardly squashes, so it holds its position. (e) A stepper: one fixed step for each pulse, so no position sensor is needed.
Q: A door latch needs a 5 mm pull for one second. Choose an actuator and give a reason.
A: A solenoid: short stroke, fast, simple on/off drive. Remember a flyback diode.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by sensitivity, resolution and hysteresis of a sensor.
A: Sensitivity: change in output divided by change in the quantity. [B1] Resolution: smallest change in the quantity that gives a detectable change in output. [B1] Hysteresis: different outputs for the same input depending on whether it was rising or falling. [B1]
Q: [4 marks] ★ A thermistor of resistance 5.30 kΩ at 40 °C is at the bottom of a divider below 10 kΩ on 5.0 V. Find the output voltage and the reading of a 10-bit, 5.0 V ADC.
A: \(V = 5.0 \times 5.30/15.30\) [M1] \(= 1.73\,\mathrm{V}\) [A1]
Reading \(= 1.732 \times 1024/5.0 = 354.7\) [M1] so 354 (or 355) [A1]
Q: [6 marks] ★★ A pressure sensor gives 0.50 V at 0 kPa and 4.50 V at 100 kPa. (a) State its sensitivity. (b) Find the pressure for 2.60 V, assuming a straight line. (c) At 50 kPa it actually reads 2.46 V. Find the non-linearity as a percentage of full-scale span.
H: The gradient is the output change divided by the pressure change.
H: Full-scale span is 4.00 V, and compare 2.46 V with the line's value at 50 kPa.
A: (a) \((4.50 - 0.50)/100 = 40\,\mathrm{mV\,kPa^{-1}}\) [B1]
(b) \(P = (2.60 - 0.50)/0.040\) [M1] \(= 52.5\,\mathrm{kPa}\) [A1]
(c) Line value at 50 kPa is 2.50 V, so the deviation is 40 mV [M1]
Non-linearity \(= 40/4000 = 1.0\%\) [A1] [B1] (B1 for stating it is of full-scale span)
Q: [6 marks] ★★ A parking sensor on a car measures an echo time of 4.60 ms when the air is at 10 °C. (a) Find the distance. (b) The program assumes \(v = 343\,\mathrm{m\,s^{-1}}\). Find the error in the distance.
H: First find the true speed of sound at 10 °C.
H: Work out the distance with 343 and subtract.
A: (a) \(v = 331.3 + 0.606 \times 10 = 337.4\,\mathrm{m\,s^{-1}}\) [B1]
\(d = 337.4 \times 0.00460/2\) [M1] \(= 0.776\,\mathrm{m}\) [A1]
(b) \(343 \times 0.00460/2 = 0.789\,\mathrm{m}\) [M1] so the error is 13 mm [A1], too large [B1]
Q: [8 marks] ★★★ An aluminium alloy bar (\(E = 70\,\mathrm{GPa}\)), 20 mm × 5 mm, carries a tensile force of 3.0 kN. A gauge (\(GF = 2.0\)) is in a quarter bridge on 5.0 V. (a) Find the strain. (b) Find the bridge output. (c) Choose a gain to give 3.0 V, and find the force per count of a 10-bit, 5 V ADC.
H: Work stress in MPa using N and mm².
H: One count is 4.88 mV; how many counts is 3.0 V?
A: (a) \(\sigma = 3000/100 = 30\,\mathrm{MPa}\) [B1], \(\varepsilon = 30/70\,000 = 4.29 \times 10^{-4}\) [M1] [A1]
(b) \(V = 5.0 \times 2.0 \times 4.29 \times 10^{-4}/4 = 1.07\,\mathrm{mV}\) [M1] [A1]
(c) \(G = 3.0/0.00107 = 2800\) [A1]
Counts \(= 3.0/0.004883 = 614\), so one count is \(3000/614 = 4.9\,\mathrm{N}\) [M1] [A1]
Q: [8 marks] ★★★ A cylinder of bore 40 mm and rod 16 mm works on 5.0 bar (gauge), with 10% lost to friction. (a) Find the forces on extending and retracting. (b) With the same air flow, which stroke is faster? (c) Explain how a flow restrictor controls speed and why it is usually placed on the exhaust side.
H: The rod takes away area on one side only.
H: For (b), the same flow fills a smaller volume.
A: (a) Extending, the whole piston area is used:
\[F_{ext} = 0.5 \times 10^6 \times \pi \times 0.020^2 \times 0.90 = 565\,\mathrm{N}\] [M1] [A1]
Retracting, the rod takes away part of the area:
\[F_{ret} = 0.5 \times 10^6 \times \pi\,(0.020^2 - 0.008^2) \times 0.90 = 475\,\mathrm{N}\] [M1] [A1]
(b) Retracting is faster, because its volume is smaller. [B1]
(c) The restrictor limits the flow, so the piston moves only as fast as air can leave [B1]. On the exhaust side the piston is squeezed between two pressures [B1], so it moves smoothly and does not jump when a load changes [B1]
Q: [8 marks] ★★★ A line-following robot must know its wheel speed and the distance to obstacles up to 1 m. Choose a sensor for each, justify both choices, and state one limitation of each.
H: One is a counting sensor on the wheel; the other measures without touching.
A: Wheel: a slotted disc with an optical switch (encoder) [B1], cheap, no contact and a digital signal for the microcontroller [B1]; limitation: coarse at low speed (time between pulses helps) [B1]. Distance: ultrasonic ranger [B1], covers 2 cm to about 4 m and needs no lighting [B1]; limitation: soft or angled surfaces reflect little and the beam is wide [B1]. Both digital, so no ADC is used [B1], and a low-voltage supply is shared with the controller [B1].
:::

:::try Stretch for A*
Q: [5 marks] ★★★ A Pt100 (0.385 Ω/°C) is connected by two leads of 0.50 Ω each. (a) Find the temperature error. (b) Explain how a third lead can cancel it.
H: The meter measures the sensor and the leads together.
A: (a) The leads add 1.0 Ω [B1], equivalent to \(1.0/0.385 = 2.6\,\mathrm{°C}\) too high [M1] [A1]
(b) Put one lead in one arm of a bridge and the other lead in the adjacent arm; the third lead carries the supply [B1]. Equal lead resistances in adjacent arms cancel, just as the dummy gauge cancels temperature [B1]
Q: [5 marks] ★★★ A reading contains 50 Hz hum of amplitude \(A\). Show that averaging over 20 ms removes it completely, and find how much remains for a 30 ms average starting when the hum is zero and rising.
H: Average \(A\sin(2\pi \times 50t)\) over time \(T\).
A: The average is \(\dfrac1T\displaystyle\int_0^T A\sin(100\pi t)\,\mathrm dt = \dfrac{A}{100\pi T}(1 - \cos 100\pi T)\) [M1] [A1]
For \(T = 0.020\), \(\cos 2\pi = 1\), so the average is 0. [B1]
For \(T = 0.030\), \(\cos 3\pi = -1\), so the average is \(\dfrac{2A}{3\pi} = 0.21A\). [M1] [A1]
:::

:::quiz Quick quiz
? A thermometer always reads 3 °C high, but the same each time. It is
- accurate but not precise
+ precise but not accurate
- neither accurate nor precise
> The readings agree (precise) but are offset from the truth (not accurate).
? An ADC with more bits improves, on its own,
- the accuracy of the sensor
- the range of the measurement
+ the resolution of the reading
> Accuracy depends on the sensor and calibration.
? In an NTC thermistor divider with the thermistor at the bottom, cooling makes the output
+ rise
- fall
- stay the same
> Its resistance rises as it cools, so it takes a larger share of the supply.
? A quarter bridge with a dummy gauge mainly cancels
- electrical noise
+ temperature effects
- the offset of the amplifier
> Both gauges change resistance with temperature by the same amount.
? An ultrasonic sensor gets an echo after 2.9 ms in air at 343 m s⁻¹. The distance is about
- 1.0 m
+ 0.50 m
- 0.99 m
> \(d = vt/2 = 343 \times 0.0029/2\); forgetting the 2 gives 0.99 m.
? Why does a Gray-code disc avoid large reading errors at boundaries?
+ only one bit changes between neighbouring sectors
- it has more sectors than a binary disc
- its sensors are placed closer together
> With one bit changing, the reading is one of the two neighbouring values.
? A force sensor gives 0.20 V to 0.80 V. Before a 5 V ADC, the best conditioning is to
- filter it only
- attenuate it to 0.1 V to 0.4 V
+ subtract the offset and amplify
> Use as much of the ADC range as possible.
? A pneumatic cylinder is preferred to a hydraulic one when you need
+ fast, clean, simple movement with moderate force
- a very large force and a rigid hold at any point
- a precise position part-way along the stroke
> Air is compressible: hard to hold mid-stroke, but fast and clean.
:::

:::checklist What you can now do
- [ ] I can describe a measurement chain from sensor to processing.
- [ ] I can choose and use sensors for temperature, light, position, speed, force, pressure and distance.
- [ ] I can design potential divider and Wheatstone bridge circuits for resistive sensors.
- [ ] I can find strain, resistance change and bridge output for a strain gauge.
- [ ] I can read slotted and coded discs, using binary and Gray code.
- [ ] I can define range, sensitivity, resolution, accuracy, precision, linearity, hysteresis and response time, and calibrate a sensor.
- [ ] I can choose actuators, and calculate forces for pneumatic cylinders.
:::

## Limits of the model

- Sensors are taken as first order or instantaneous; real ones can ring, drift and age.
- Bridge output is treated as linear in strain, which is good for metal gauges and small strains.
- Real systems add noise, ground loops and interference, handled by shielding and layout.
- First-year measurement courses add uncertainty budgets, the sampling of fast signals (see [Signals, conversion and communication](#eng.signals)) and traceability to national standards.

:::recap
- Chain: sensor → conditioning → ADC → processing.
- Accuracy is closeness to truth; precision is agreement of repeats; resolution is the smallest detectable change. None implies the others.
- Calibrate with known inputs; a least-squares line gives sensitivity and intercept.
- Divider: choose the fixed resistor near the sensor's resistance at the temperature that matters; watch self-heating.
- Strain gauge: \(\Delta R/R = GF\varepsilon\); quarter bridge \(V \approx V_sGF\varepsilon/4\); a dummy gauge cancels temperature.
- Echo: \(d = vt/2\). Slotted disc: rev s⁻¹ = pulses per second ÷ slots. Gray code changes one bit at a time.
- Average over \(N\) readings to cut random noise by \(\sqrt N\); RC filter with \(f_b = 1/(2\pi RC)\).
- Cylinder: \(F = pA\); retracting area is less by the rod. Restrict the exhaust to set speed.
:::

:::links
- read: [Analogue-to-digital conversion](https://learn.sparkfun.com/tutorials/analog-to-digital-conversion) · SparkFun · how sensor voltages become numbers
- read: [Motors and selecting the right one](https://learn.sparkfun.com/tutorials/motors-and-selecting-the-right-one) · SparkFun · actuator choice with real examples
- read: [The Engineering ToolBox](https://www.engineeringtoolbox.com/) · tables of sensor and material values
- practise: [Electronics questions](https://www.khanacademy.org/science/electrical-engineering) · Khan Academy · dividers, op-amps and circuit analysis
- practise: [Eduqas Electronics papers](https://www.savemyexams.com/a-level/engineering/wjec-eduqas/electronics/past-papers/) · Save My Exams · past questions on sensing circuits [unofficial]
- explore: [Circuit simulator](https://www.falstad.com/circuit/) · Falstad · build a bridge and watch it balance

Links checked 23 December 2026.
:::

Next: [Control systems and feedback](#eng.control)

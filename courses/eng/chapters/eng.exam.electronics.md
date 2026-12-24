@chapter eng.exam.electronics
@title Answering Eduqas Electronics papers
@level guide
@paper Eduqas A Level Electronics Component 1 · Component 2
@time 8–10 hours of reading and practice
@summary The two written papers, what the Data Booklet gives you and what it leaves out, how to set out design answers, diagrams and assembler, the extended-answer question, and twelve original questions with mark schemes.

:::why
Electronics papers test whether you can design, not only recall. You choose resistor values, draw waveforms, finish a program and explain a circuit, all against the clock and with a booklet of formulae beside you. Knowing exactly what is in that booklet, and how to set out each kind of answer, turns knowledge into marks.
:::

This guide is for **Eduqas A Level Electronics**. The electronics itself is taught in the chapters listed in the revision map near the end. Read this after you have met those topics, or use it to see what you are aiming for.

## The components on one page

| | Component 1 | Component 2 |
|---|---|---|
| Name | Principles of Electronics | Application of Electronics |
| Type | written paper | written paper |
| Time | 2 h 45 min | 2 h 45 min |
| Marks | 140 | 140 |
| Share of the A Level | 40% | 40% |
| Questions | answer all | answer all |
| You need | calculator and Data Booklet | calculator and Data Booklet |

**Component 3** is coursework, 70 marks and 20%. It has two tasks: Task 1 (20 marks), a microcontroller system, and Task 2 (50 marks), a substantial system. The habits in [Your own engineering project](#eng.project) help with both.

One part of one question on each written paper assesses the **quality of extended response** (QER). There your structure and clarity count as well as the facts.

## What the two papers ask you to do

Component 1 is about the building blocks and the signals. Component 2 is about systems that keep time, remember, run programs, send data and switch power. Four core ideas run through both: building a system from sub-systems, d.c. circuits, input and output sub-systems, and energy and power.

| Component 1 topic | Be ready to |
|---|---|
| semiconductor components | use diode, zener, transistor and MOSFET behaviour to size parts |
| logic systems | go from words to a truth table, a map and NAND gates |
| operational amplifiers | choose and design a circuit; check saturation, bandwidth, slew |
| signal conversion | find resolution and codes; describe converters |
| a.c. circuits and filters | use reactance, break frequency and resonance |
| communications and wireless | use decibels, modulation, bandwidth and channels |
| instrumentation | follow a signal from a sensor to a display |

| Component 2 topic | Be ready to |
|---|---|
| timing circuits | time an RC circuit or a 555; draw the waveforms |
| sequential logic | draw timing diagrams; design counters and registers |
| microcontrollers | read, finish and comment PIC assembler |
| digital and optical communication | explain how bits travel and what limits them |
| mains power supplies | size each stage; find ripple and regulation |
| high power switching | drive motors and lamps with transistors and thyristors |
| audio systems | find power, gain and distortion |

A question often joins several of these: a sensor, an amplifier, a comparator and a switch in one system. Draw the block diagram first, then work along it.

### Read the command word

The meanings below are this guide's own wording, not the board's.

| Word | What to give |
|---|---|
| state | the fact, value or name, with no reasons |
| describe | what happens, in order |
| explain | why it happens: cause, then effect |
| calculate or determine | working, then a value with its unit |
| design or choose | a value or circuit, with working and a check |
| complete | fill the gaps in the table, diagram or program you are given |
| sketch | the shape, with the key values labelled |
| comment | say what a line or result means here |

## The Data Booklet

The same booklet is given for both written papers. It is a help with formulae, not with understanding. Candidates lose marks in two ways: they look for something that is not there, or they copy a formula without knowing what its letters mean.

### In the booklet, or in your head?

| Topic | Printed in the booklet | Know it yourself |
|---|---|---|
| resistors | E24 values; prefixes T to p | \(V = IR\), series and parallel, potential divider |
| power and energy | \(P = I_D^2\, r_{DSon}\) | \(P = VI = I^2R = V^2/R\), \(E = Pt\) |
| capacitors | \(C = Q/V\), series and parallel | charged in about \(5RC\) |
| a.c. | \(V_{rms} = V_0/\sqrt2\), \(X_C\), \(X_L\), \(Z = \sqrt{R^2 + X^2}\), resonance, \(Q\) | what rms and reactance mean |
| transistors | \(I_C = h_{FE}I_B\), \(I_D = g_M(V_{GS} - 3)\) | how to make a switch saturate |
| followers | emitter \(V_{IN} - 0.7\), source \(V_{IN} - 3\) | why a follower is used |
| op-amps | gains of inverting, non-inverting, summing, difference and follower circuits; comparator; slew rate | which circuit does which job; drawing them |
| logic | \(A + \bar A \cdot B = A + B\) and \(A \cdot B + A = A\) | every other identity, de Morgan, gate symbols, truth tables |
| timing | charge and discharge equations, \(T = RC\), Schmitt astable, 555 formulae | \(0.69RC\) to half the supply |
| conversion and communication | ADC resolution, data rate, dB, modulation depth, FM bandwidth, \(c = f\lambda\) | when each applies |
| power supplies | \(V_r = I/(f_r C)\), \(V_L\), \(\varphi = \tan^{-1}(R/X_C)\), \(P_{MAX} = V_S^2/(8R_L)\) | the job of each stage; in \(P_{MAX}\), \(V_S\) is the voltage from rail to rail |
| microcontrollers | PIC16F88 pinout, instruction list, number notation, INTCON and STATUS registers | how to use the instructions |
| circuits | no circuit diagrams | every standard circuit, drawn from memory |

:::key Learn these by heart: the booklet does not print them
- **Resistors:** \(V = IR\); series \(R = R_1 + R_2\); parallel \(\dfrac1R = \dfrac1{R_1} + \dfrac1{R_2}\); potential divider \(V_{OUT} = V_{IN}\dfrac{R_2}{R_1 + R_2}\).
- **Power:** \(P = VI = I^2R = \dfrac{V^2}{R}\), \(E = Pt\).
- **LED resistor:** \(R = \dfrac{V_S - V_F}{I}\).
- **RC:** a charging capacitor reaches half the supply after about \(0.69RC\) and is almost full (99.3%) after \(5RC\).
- **De Morgan:** \(\overline{A \cdot B} = \bar A + \bar B\) and \(\overline{A + B} = \bar A \cdot \bar B\).
- **Other identities:** \(A \cdot 1 = A\), \(A \cdot 0 = 0\), \(A + 1 = 1\), \(A + 0 = A\), \(A \cdot A = A\), \(A + A = A\), \(A \cdot \bar A = 0\), \(A + \bar A = 1\).
:::

:::exam Use the booklet with a purpose
Before you write a formula, say what it is for. Then copy it, check every letter against the question (\(V_0\) is a peak value, \(\Delta f_c\) is a frequency deviation), substitute and give a unit. A formula copied without substitution usually earns nothing.
:::

## Booklet formulae that catch people out

A printed formula is only safe when you know what goes into it. Three examples show the usual traps: peak against rms, which frequency is meant, and which way round a ratio goes.

:::eg An audio amplifier produces a sine wave of 9.0 V peak across an 8.0 Ω loudspeaker. Find the average power delivered. (3 marks)
**Convert to rms first.** \(V_{rms} = \dfrac{9.0}{\sqrt2} = 6.36\,\mathrm{V}\) [M1]

**Power.** \(P = \dfrac{V_{rms}^2}{R} = \dfrac{6.36^2}{8.0} = 5.06\,\mathrm{W}\) [M1] [A1]

**The trap.** Putting the peak straight into \(P = V^2/R\) gives 10.1 W, exactly twice the right answer. The booklet prints \(V_{rms} = V_0/\sqrt2\), but not the power formula, so you have to join them yourself.
:::

:::eg A tuned circuit has an inductor of 2.0 mH with resistance \(r_L = 20\,\Omega\), in parallel with a capacitor of 500 pF. Find the resonant frequency, the Q-factor, the bandwidth and the dynamic resistance. (5 marks)
**Resonance.** \(f_0 = \dfrac{1}{2\pi\sqrt{LC}} = \dfrac{1}{2\pi\sqrt{2.0 \times 10^{-3} \times 500 \times 10^{-12}}} = 159\,\mathrm{kHz}\) [M1] [A1]

**Q-factor.** \(Q = \dfrac{2\pi f_0 L}{r_L} = \dfrac{2\pi \times 159\,000 \times 2.0 \times 10^{-3}}{20} = 100\) [B1]

**Bandwidth.** \(\dfrac{f_0}{Q} = 1.59\,\mathrm{kHz}\) [B1]

**Dynamic resistance.** \(R_D = \dfrac{L}{r_L C} = \dfrac{2.0 \times 10^{-3}}{20 \times 500 \times 10^{-12}} = 200\,\mathrm{k\Omega}\) [B1]

**Meaning.** A Q of 100 gives a narrow band: the circuit picks out one station and rejects its neighbours. At resonance it looks like a large resistance, so the signal across it is largest.
:::

:::eg An amplitude-modulated carrier has an envelope that swings between a maximum of 6.0 V and a minimum of 2.0 V. A separate data link has a bandwidth of 3.1 kHz. Find the depth of modulation of the carrier and the maximum data rate of the link. (3 marks)
**Depth.** \(m = \dfrac{V_{max} - V_{min}}{V_{max} + V_{min}} \times 100\% = \dfrac{4.0}{8.0} \times 100 = 50\%\) [M1] [A1]

**Data rate.** Maximum rate \(= 2 \times \text{bandwidth} = 6200\) bits per second, taking two levels per symbol. [B1]

**Check.** The top and bottom of the ratio are easy to swap: a depth above 100% from a picture with a positive minimum must be wrong.
:::

## Design questions: calculate, choose, check

When a question says "design" or "choose a suitable value", three steps earn the marks.

:::steps
1. **Calculate** the ideal value from the requirement, showing the formula and substitution.
2. **Choose** a real value from the E24 series, rounding in the safe direction.
3. **Check** by putting the chosen value back and comparing with the requirement.
:::

The E24 values in one decade are 10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82 and 91. "Safe direction" depends on the requirement: a current that must not be exceeded needs the next value **up** in resistance; a gain that must be **at least** something needs the next value up in the feedback resistor.

:::eg An LED with a forward voltage of 2.1 V is driven from a 9.0 V supply. Its current must not exceed 15 mA. Choose a series resistor from the E24 series. (3 marks)
**Calculate.** \(R = \dfrac{9.0 - 2.1}{0.015} = 460\,\Omega\) [M1]

**Choose.** The next E24 value up is \(470\,\Omega\). [B1]

**Check.** \(I = \dfrac{6.9}{470} = 14.7\,\mathrm{mA}\), which is below 15 mA. [B1]

Choosing \(430\,\Omega\), the value below, would give 16.0 mA and break the requirement.
:::

:::eg A sensor gives up to 140 mV. It must be amplified, without inverting, to at least 3.2 V but no more than 3.3 V, to feed a converter. Design the amplifier with E24 resistors. (5 marks)
**Gain needed.** Between \(\dfrac{3.2}{0.140} = 22.9\) and \(\dfrac{3.3}{0.140} = 23.6\). [M1]

**Circuit.** Non-inverting amplifier, \(G = 1 + \dfrac{R_F}{R_1}\), with the signal on \(V_+\) and \(R_F\) from output to \(V_-\), \(R_1\) from \(V_-\) to 0 V. [B1]

**Choose.** Take \(R_1 = 1.0\,\mathrm{k\Omega}\). Then \(R_F\) must be between 21.9 and 22.6 kΩ: choose \(22\,\mathrm{k\Omega}\). [M1] [A1]

**Check.** \(G = 1 + 22 = 23\), so \(V_{OUT} = 23 \times 0.140 = 3.22\,\mathrm{V}\), inside the range. [B1]
:::

:::eg A 555 monostable must give a pulse of about 12 s with a \(100\,\mathrm{\mu F}\) capacitor. Choose the resistor. (3 marks)
**Calculate.** \(T = 1.1RC\), so \(R = \dfrac{12}{1.1 \times 100 \times 10^{-6}} = 109\,\mathrm{k\Omega}\) [M1]

**Choose.** \(110\,\mathrm{k\Omega}\) [A1]

**Check.** \(T = 1.1 \times 110 \times 10^3 \times 100 \times 10^{-6} = 12.1\,\mathrm{s}\). [B1] Electrolytic capacitors have wide tolerances, so a real circuit may need a preset to trim the time.
:::

:::eg Design a simple RC low-pass filter that passes speech up to about 3.4 kHz and reduces higher frequencies. Use a 10 nF capacitor. (4 marks)
**Circuit.** Resistor in series with the signal, capacitor from the output to 0 V. [B1]

**Calculate.** The break frequency is \(f_b = \dfrac{1}{2\pi RC}\), so \(R = \dfrac{1}{2\pi \times 3400 \times 10 \times 10^{-9}} = 4680\,\Omega\) [M1]

**Choose.** \(4.7\,\mathrm{k\Omega}\) [A1]

**Check.** \(f_b = 3.39\,\mathrm{kHz}\). At \(f_b\) the output is already \(1/\sqrt2\) of the input (−3 dB), and it keeps falling above. A first-order filter falls gently; a sharper cut needs an active filter. [B1]
:::

:::eg Design a circuit whose output is \(V_{OUT} = -(3V_1 + V_2)\) with a feedback resistor of 30 kΩ, and find \(V_{OUT}\) when \(V_1 = 0.50\,\mathrm{V}\) and \(V_2 = -2.0\,\mathrm{V}\). (4 marks)
**Circuit.** An inverting summing amplifier: each input through its own resistor to \(V_-\), \(V_+\) to 0 V, \(R_F = 30\,\mathrm{k\Omega}\) from output to \(V_-\). [B1]

**Resistors.** Gain of each input is \(-R_F/R_{IN}\): \(R_1 = 30/3 = 10\,\mathrm{k\Omega}\) and \(R_2 = 30/1 = 30\,\mathrm{k\Omega}\), both E24. [B1] [B1]

**Output.** \(-(3 \times 0.50 + (-2.0)) = +0.50\,\mathrm{V}\) [B1]

**Check.** The sum inside the bracket is negative, so an inverting circuit gives a positive output.
:::

:::eg A 5.0 V logic output must switch a 12 V relay whose coil is 120 Ω. The transistor has \(h_{FE}\) of at least 100. Choose the base resistor, giving five times the minimum base current so that the transistor saturates. (4 marks)
**Collector current.** \(I_C = \dfrac{12}{120} = 100\,\mathrm{mA}\), taking \(V_{CE}\) as nearly zero when saturated. [B1]

**Base current.** Minimum \(I_B = I_C/h_{FE} = 1.0\,\mathrm{mA}\); five times that is 5.0 mA. [M1]

**Resistor.** \(R_B = \dfrac{5.0 - 0.7}{0.0050} = 860\,\Omega\). Choose \(820\,\Omega\), the value **below**, so the base current is not less than planned. [A1]

**Check and protect.** \(I_B = 4.3/820 = 5.2\,\mathrm{mA}\). A diode across the coil, reverse biased in normal use, protects the transistor when the relay switches off. [B1]
:::

:::eg A zener diode gives 5.1 V from a 12 V supply. The load takes up to 40 mA and the zener needs at least 5.0 mA to regulate. Choose the series resistor and state the power ratings needed. (5 marks)
**Current through the resistor.** At full load it must carry \(40 + 5 = 45\,\mathrm{mA}\). [B1]

**Resistor.** \(R = \dfrac{12 - 5.1}{0.045} = 153\,\Omega\). Choose \(150\,\Omega\), below, so the current is not too small. [M1] [A1]

**Resistor power.** \(\dfrac{6.9^2}{150} = 0.32\,\mathrm{W}\): use a 0.5 W resistor. [B1]

**Zener power.** With the load removed, the zener takes all \(6.9/150 = 46\,\mathrm{mA}\): \(5.1 \times 0.046 = 0.23\,\mathrm{W}\). A 0.4 W or larger device is safe. [B1]
:::

:::eg A 47 μF capacitor charges through 220 kΩ from 9.0 V. A circuit switches when the capacitor reaches 6.0 V. After how long? (3 marks)
**Formula.** The booklet prints the charging equation and its logarithm form. \(t = -RC \ln\left(1 - \dfrac{V_C}{V_S}\right)\) [M1]

**Substitute.** \(RC = 220 \times 10^3 \times 47 \times 10^{-6} = 10.3\,\mathrm{s}\), and \(t = -10.34 \times \ln\tfrac13\) [M1]

\(= 11.4\,\mathrm{s}\). [A1]

**Check.** 6.0 V is two thirds of the supply, a little above the 63% reached after one time constant, so a little more than \(RC\) is right.
:::

:::warn Rounding is a design decision
Never round to "the nearest E24 value" without asking which way is safe. State the check in words, "below the maximum", so the examiner sees why you chose it.
:::

The circuits used here are taught in [Op-amps and filters](#eng.opamps) and [Digital electronics](#eng.digital).

## Diagrams: the habits that earn marks

### Timing diagrams

Draw the given waveforms first, lightly extend every active edge down the page, then draw the output one edge at a time.

:::steps
1. Mark each rising (or falling) edge that the circuit responds to.
2. At each edge, read the inputs **just before** it.
3. Draw the output unchanged until that edge, then its new value until the next one.
4. Keep the edges vertical and aligned with the clock.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 158" role="img" aria-label="Timing diagram with three traces. CLK has five pulses. D changes between the pulses, including one short dip. Q takes the value of D at each rising edge of CLK and holds it until the next: high after the first edge, low after the second, high after the third and fourth, low after the fifth. The dip in D between edges does not reach Q."><path class="ln-m thin dash" d="M77 10L77 134"/><path class="ln-m thin dash" d="M131 10L131 134"/><path class="ln-m thin dash" d="M185 10L185 134"/><path class="ln-m thin dash" d="M239 10L239 134"/><path class="ln-m thin dash" d="M293 10L293 134"/><path class="ln sw2" d="M50 42L77 42L77 18L104 18L104 42L131 42L131 18L158 18L158 42L185 42L185 18L212 18L212 42L239 42L239 18L266 18L266 42L293 42L293 18L320 18"/><text class="tl" x="40" y="34" text-anchor="end">CLK</text><path class="c2 sw2" d="M50 86L63.5 86L63.5 62L117.5 62L117.5 86L171.5 86L171.5 62L201.2 62L201.2 86L222.8 86L222.8 62L279.5 62L279.5 86L320 86"/><text class="tl" x="40" y="78" text-anchor="end">D</text><path class="c1 sw2" d="M50 130L77 130L77 106L131 106L131 130L185 130L185 106L293 106L293 130L320 130"/><text class="tl" x="40" y="122" text-anchor="end">Q</text><text class="tl" x="185" y="152" text-anchor="middle">time</text><path class="ln thin" d="M204 148L250 148" marker-end="url(#ahs)"/></svg><figcaption>A rising-edge D-type flip-flop. Q copies D only at the dashed rising edges of CLK; the short dip in D between two edges is ignored.</figcaption></figure>
:::

The most common slips are changing Q when D changes, and using the falling edge. If the flip-flop has set or reset inputs, check them first: they act at once, whatever the clock is doing.

### Truth tables and Karnaugh maps

For a truth table, count the inputs up in binary and add a column for each intermediate signal. Then fill one column at a time, which is safer than working row by row.

For a Karnaugh map, label rows and columns in **Gray code** order (00, 01, 11, 10), so only one variable changes between neighbours. Group the ones in blocks of 1, 2, 4 or 8, as large as possible. Groups may wrap round from one edge to the other, and the four corners can form one group.

:::html
<figure class="fig small"><svg viewBox="0 0 300 262" role="img" aria-label="Karnaugh map with rows A B in the order 00, 01, 11, 10 and columns C D in the same order. Ones are in the four corner cells and in row 11, columns 00 and 01. The corners form one group of four; the two cells in row 11 form a group of two. All other cells are zero."><path class="ln thin" d="M80 56L256 56"/><path class="ln thin" d="M80 56L80 232"/><path class="ln thin" d="M80 100L256 100"/><path class="ln thin" d="M124 56L124 232"/><path class="ln thin" d="M80 144L256 144"/><path class="ln thin" d="M168 56L168 232"/><path class="ln thin" d="M80 188L256 188"/><path class="ln thin" d="M212 56L212 232"/><path class="ln thin" d="M80 232L256 232"/><path class="ln thin" d="M256 56L256 232"/><text class="tl" x="68" y="83" text-anchor="end">00</text><text class="tl" x="102" y="83" text-anchor="middle">1</text><text class="tl" x="146" y="83" text-anchor="middle">0</text><text class="tl" x="190" y="83" text-anchor="middle">0</text><text class="tl" x="234" y="83" text-anchor="middle">1</text><text class="tl" x="68" y="127" text-anchor="end">01</text><text class="tl" x="102" y="127" text-anchor="middle">0</text><text class="tl" x="146" y="127" text-anchor="middle">0</text><text class="tl" x="190" y="127" text-anchor="middle">0</text><text class="tl" x="234" y="127" text-anchor="middle">0</text><text class="tl" x="68" y="171" text-anchor="end">11</text><text class="tl" x="102" y="171" text-anchor="middle">1</text><text class="tl" x="146" y="171" text-anchor="middle">1</text><text class="tl" x="190" y="171" text-anchor="middle">0</text><text class="tl" x="234" y="171" text-anchor="middle">0</text><text class="tl" x="68" y="215" text-anchor="end">10</text><text class="tl" x="102" y="215" text-anchor="middle">1</text><text class="tl" x="146" y="215" text-anchor="middle">0</text><text class="tl" x="190" y="215" text-anchor="middle">0</text><text class="tl" x="234" y="215" text-anchor="middle">1</text><text class="tl" x="102" y="46" text-anchor="middle">00</text><text class="tl" x="146" y="46" text-anchor="middle">01</text><text class="tl" x="190" y="46" text-anchor="middle">11</text><text class="tl" x="234" y="46" text-anchor="middle">10</text><text class="tl" x="168" y="24" text-anchor="middle">CD</text><text class="tl" x="28" y="148" text-anchor="middle">AB</text><path class="c1 sw3" d="M85 96Q124 98 120 61"/><path class="c1 sw3" d="M251 96Q212 98 216 61"/><path class="c1 sw3" d="M85 192Q124 190 120 227"/><path class="c1 sw3" d="M251 192Q212 190 216 227"/><rect class="c2 sw3" x="85" y="150" width="78" height="32" rx="12"/><text class="tl" x="168" y="254" text-anchor="middle">corners: one group of four</text></svg><figcaption>A four-variable Karnaugh map with a group of four (the corners) and a group of two.</figcaption></figure>
:::

Read each group by keeping only the variables that do not change across it. The corner group has \(B = 0\) and \(D = 0\) everywhere, so it is \(\bar B \cdot \bar D\). The pair has \(A = 1\), \(B = 1\) and \(C = 0\), so it is \(A \cdot B \cdot \bar C\). Therefore

\[Q = \bar B \cdot \bar D + A \cdot B \cdot \bar C.\]

Draw the loops on the map in the exam: they are evidence for the method mark even if a term is wrong.

### From words to NAND gates

:::eg A warning light L must be on when the engine is running (E = 1) and either the seat belt is undone (B = 0) or a door is open (D = 1). Give the truth table rows where L = 1, a simplified expression, and a NAND-only circuit. (5 marks)
**Rows.** With E = 1: (B, D) = (0, 0), (0, 1) and (1, 1) light the lamp; (1, 0) does not. With E = 0 the lamp is off in all four rows. [B1]

**Expression.** \(L = E \cdot (\bar B + D)\) [M1] [A1]

**NAND form.** By de Morgan, \(\bar B + D = \overline{B \cdot \bar D}\). So \(L = E \cdot \overline{B \cdot \bar D}\). [M1]

**Circuit.** Use a NAND as a NOT gate (inputs joined) to make \(\bar D\). NAND B with \(\bar D\). NAND the result with E, then invert with one more NAND joined as a NOT gate: four gates, one quad two-input NAND chip. [A1]

**Check.** Try E = 1, B = 1, D = 0: \(B \cdot \bar D = 1\), so the NAND of B with \(\bar D\) gives 0 and L = 0. Belt on and doors shut: no light, as required.
:::

A chip holds four two-input NAND gates, so a design that needs five gates needs a second chip. Saying this shows you are thinking as a designer.

### Circuits and transfer characteristics

When you draw an op-amp circuit, label \(V_+\) and \(V_-\) (or the + and − signs), join feedback to the right input, draw resistors as rectangles and give every component a value. Show the 0 V connection.

:::html
<figure class="fig small"><svg viewBox="0 0 330 176" role="img" aria-label="Circuit of an inverting amplifier. V in connects through a 10 kilohm resistor to the inverting input, marked minus. A 47 kilohm feedback resistor joins the output to that input. The non-inverting input, marked plus, goes to 0 volts. The output is V out."><path class="ln" d="M18 80L52 80"/><rect class="f1 s-ink sw1" x="52" y="73" width="48" height="14"/><path class="ln" d="M100 80L180 80"/><path class="f2 s-ink sw1" d="M180 62L180 142L252 102Z"/><path class="ln" d="M160 122L180 122"/><path class="ln" d="M160 122L160 144"/><path class="ln sw3" d="M148 144L172 144"/><path class="ln" d="M252 102L308 102"/><path class="ln" d="M132 80L132 30"/><path class="ln" d="M132 30L166 30"/><rect class="f1 s-ink sw1" x="166" y="23" width="48" height="14"/><path class="ln" d="M214 30L278 30"/><path class="ln" d="M278 30L278 102"/><circle class="fi" cx="132" cy="80" r="3"/><circle class="fi" cx="278" cy="102" r="3"/><circle class="f1 s-ink sw1" cx="18" cy="80" r="3.5"/><circle class="f1 s-ink sw1" cx="308" cy="102" r="3.5"/><text class="tl" x="190" y="85" text-anchor="middle">−</text><text class="tl" x="190" y="127" text-anchor="middle">+</text><text class="tl" x="76" y="66" text-anchor="middle">10 kΩ</text><text class="tl" x="190" y="16" text-anchor="middle">47 kΩ</text><text class="tl" x="8" y="68">V<tspan class="ts" dy="3">IN</tspan></text><text class="tl" x="322" y="124" text-anchor="end">V<tspan class="ts" dy="3">OUT</tspan></text><text class="tl" x="160" y="162" text-anchor="middle">0 V</text></svg><figcaption>An inverting amplifier drawn with its supplies left off. Its gain is −47/10 = −4.7.</figcaption></figure>
:::

A **transfer characteristic** plots output voltage against input voltage. Mark the slope (the gain), the saturation levels and the input values where saturation starts.

:::html
<figure class="fig small"><svg viewBox="0 0 330 230" role="img" aria-label="Graph of V out against V in for an inverting amplifier. V out stays at plus 12 volts for inputs below minus 2.4 volts, falls in a straight line through the origin, and stays at minus 12 volts for inputs above plus 2.4 volts."><path class="ax" d="M27.2 112L319.6 112"/><path class="ax" d="M170 209.5L170 14.5"/><path class="c1 sw3" d="M34 34L88.4 34L251.6 190L306 190"/><path class="ln thin" d="M88.4 108L88.4 116"/><path class="ln thin" d="M251.6 108L251.6 116"/><path class="ln-m thin dash" d="M251.6 118L251.6 186"/><path class="ln-m thin dash" d="M88.4 38L88.4 106"/><text class="ts" x="251.6" y="102" text-anchor="middle">2.4</text><text class="ts" x="88.4" y="130" text-anchor="middle">−2.4</text><path class="ln thin" d="M166 34L174 34"/><path class="ln thin" d="M166 190L174 190"/><text class="ts" x="178" y="38">12</text><text class="ts" x="162" y="194" text-anchor="end">−12</text><text class="tl" x="178" y="16">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="319.6" y="102" text-anchor="end">V<tspan class="ts" dy="3">IN</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="57.8" y="26" text-anchor="middle">saturated</text><text class="tl" x="282.2" y="210" text-anchor="middle">saturated</text><text class="tl" x="190.4" y="82.8">slope −5</text></svg><figcaption>Transfer characteristic of an inverting amplifier with gain −5 and saturation at ±12 V: saturation starts at ±2.4 V in.</figcaption></figure>
:::

For a **Schmitt trigger** the characteristic has two vertical edges at different input values. In an inverting Schmitt trigger built on an op-amp, a potential divider from the output feeds \(V_+\): a resistor \(R_F\) from the output to \(V_+\) and \(R_1\) from \(V_+\) to 0 V. The threshold is the voltage on \(V_+\), and it moves when the output switches.

:::eg An inverting Schmitt trigger runs on ±12 V, with \(R_1 = 10\,\mathrm{k\Omega}\) and \(R_F = 30\,\mathrm{k\Omega}\). Find the two thresholds and sketch the characteristic. (4 marks)
**Threshold.** \(V_+ = V_{OUT} \times \dfrac{R_1}{R_1 + R_F} = V_{OUT} \times \dfrac{10}{40}\) [M1]

**Values.** With the output at +12 V the threshold is +3.0 V; with the output at −12 V it is −3.0 V. [A1]

**Sketch.** The figure below: level at +12 V until the input passes +3 V on the way up, then −12 V; on the way down it stays at −12 V until the input passes −3 V. [B1]

**Arrows.** Mark the direction on both vertical edges. [B1]

**Why it matters.** The gap of 6 V between the thresholds is the **hysteresis**: noise smaller than this cannot make the output flicker.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 236" role="img" aria-label="Graph of V out against V in for an inverting Schmitt trigger. As V in rises, V out stays at plus 12 volts until V in reaches plus 3 volts, then drops to minus 12 volts. As V in falls, V out stays at minus 12 volts until V in reaches minus 3 volts, then jumps to plus 12 volts. Arrows mark the direction round the loop."><path class="ax" d="M16.2 116L318.6 116"/><path class="ax" d="M165 212L165 20"/><path class="c1 sw3" d="M21 44L237 44"/><path class="c1 sw3" d="M93 188L309 188"/><path class="c1 sw3" d="M237 44L237 188"/><path class="c1 sw3" d="M93 188L93 44"/><path class="c1 sw3" d="M45 44L69 44" marker-end="url(#ahs)"/><path class="c1 sw3" d="M285 188L261 188" marker-end="url(#ahs)"/><path class="c1 sw3" d="M237 74L237 92" marker-end="url(#ahs)"/><path class="c1 sw3" d="M93 158L93 140" marker-end="url(#ahs)"/><text class="ts" x="245" y="108">+3</text><text class="ts" x="85" y="133" text-anchor="end">−3</text><text class="ts" x="172" y="37">12</text><text class="ts" x="158" y="204" text-anchor="end">−12</text><text class="tl" x="173" y="14">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="318.6" y="136" text-anchor="end">V<tspan class="ts" dy="3">IN</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="57" y="34" text-anchor="middle">rising</text><text class="tl" x="273" y="210" text-anchor="middle">falling</text></svg><figcaption>Transfer characteristic of an inverting Schmitt trigger. The arrows show which path is followed as the input rises and as it falls.</figcaption></figure>
:::

### Sequential circuits: divide by two

A rising-edge D-type flip-flop with its \(\bar Q\) output joined back to D changes state at every rising edge of the clock. Q is then a square wave at **half** the clock frequency. Three such stages in a chain, each clocked from the \(\bar Q\) before it, give a 3-bit up-counter. From a 1 kHz clock the outputs run at 500, 250 and 125 Hz. When you draw them, each trace changes half as often as the one above, and every change lines up with a clock edge.

:::try Diagram practice
Q: [3 marks] (#eng.digital) A rising-edge D-type flip-flop has \(\bar Q\) joined to D. Q starts at 0. Give the value of Q just after each of the first five rising edges of the clock, and the frequency of Q for a 400 Hz clock.
A: At each edge Q takes the old value of \(\bar Q\), so Q goes 1, 0, 1, 0, 1. [B1] [B1] The frequency of Q is 200 Hz. [B1]
Q: [3 marks] (#eng.opamps) The Schmitt trigger of the worked example above has its input start at 0 V with the output at +12 V. The input then rises to 5 V, falls to −1 V, and falls again to −4 V. Give the output after each of the three changes.
A: At 5 V the input has passed +3 V, so the output is −12 V. [B1] At −1 V it has not reached −3 V, so the output stays at −12 V. [B1] At −4 V it has passed −3 V, so the output returns to +12 V. [B1]
Q: [2 marks] (#eng.digital) On a four-variable Karnaugh map in Gray order, explain why the four corner cells can form one group.
A: Opposite edges of the map are neighbours, since only one variable changes across them [B1], so the four corners differ only in A and C, which drop out, leaving \(\bar B \cdot \bar D\). [B1]
:::

## Assembler questions

Component 2 asks about PIC16F88 programs. The booklet prints the instruction list and the INTCON and STATUS registers, so the marks are for **using** them: completing code, commenting lines, setting up ports and interrupts. The background is in [Microcontrollers and programming](#eng.micro).

:::key Configuring a port
- A bit of **TRIS** set to 1 makes that pin an input; 0 makes it an output.
- TRISB is in bank 1: set `RP0` in STATUS, write TRISB, then clear `RP0`.
- On the 16F88 some pins start as analogue inputs. Using port B pins RB0 to RB5 for digital signals avoids the problem.
- Two instructions used below add to the ten in [Microcontrollers and programming](#eng.micro). `clrf f` sets every bit of register f to 0. `xorwf f, d` exclusive-ORs W with f: bits where W has a 1 flip and the others stay, and `, f` stores the result back in f.
:::

:::eg A machine has a guard switch on RB1 (1 when the guard is closed) and a start button on RB0 (1 when pressed). A motor driver on RB4 (1 runs the motor) may run only while the guard is closed and the button is held; all other port B pins are outputs. Complete the four blanks. (5 marks)

```
setup   bsf    STATUS, RP0
        movlw  b'________'   ; (1)
        movwf  TRISB
        bcf    STATUS, RP0
        ______ PORTB         ; (2) all outputs off
loop    btfss  PORTB, ___    ; (3) guard closed?
        goto   stop
        btfss  PORTB, 0      ; button pressed?
        goto   stop
        bsf    PORTB, 4
        goto   loop
stop    ______ PORTB, 4      ; (4)
        goto   loop
```

**(1)** `00000011`: RB0 and RB1 are inputs, the rest outputs. [B1] [B1]

**(2)** `clrf` sets every output low before the loop starts. [B1]

**(3)** `1`: the guard switch is on RB1. `btfss` skips the `goto stop` when the bit is 1. [B1]

**(4)** `bcf` clears RB4, stopping the motor. [B1]

**Check by tracing.** Guard open (RB1 = 0): `btfss` does not skip, so `goto stop` runs and the motor is off. Guard closed and button pressed: both tests skip, `bsf PORTB, 4` runs. The guard is tested on every pass, so opening it stops the motor within a few microseconds.

A real machine also needs a hardware interlock that cuts the motor supply, because software can fail. See [Safety, risk, reliability and ethics](#eng.safety).
:::

:::eg Comment on each line marked A to E of this program, and say what it does. (6 marks)

```
        org    0x00
        goto   setup
        org    0x04
isr     movlw  b'00100000'   ; A
        xorwf  PORTB, f      ; B
        bcf    INTCON, 1     ; C
        retfie
setup   bsf    STATUS, RP0
        movlw  b'00000001'
        movwf  TRISB         ; D
        bcf    STATUS, RP0
        clrf   PORTB
        movlw  b'10010000'   ; E
        movwf  INTCON
main    goto   main
```

**A:** load W with a mask that has only bit 5 set. [B1]

**B:** exclusive-OR W into PORTB, which changes bit 5 and leaves the other bits as they are, so RB5 toggles. [B1]

**C:** clear INTF, bit 1 of INTCON, so the same interrupt does not happen again at once. [B1]

**D:** RB0 is an input; all other port B pins are outputs. [B1]

**E:** set GIE (bit 7) and INTE (bit 4): interrupts on in general and for RB0. [B1]

**Overall:** each rising edge on RB0 (the reset setting of the edge bit) changes the state of RB5, for example switching a lamp on and off with each press. [B1]

**Check.** The interrupt routine changes W. That is safe here only because the main loop does nothing with W.
:::

:::tip Good comments say why
"Move the value into W" repeats the mnemonic and earns little. "Load the mask for bit 5" says what the line is for.
:::

### Loops that count

A program that repeats something a set number of times loads a count into a register and uses `decfsz` to count down. The same idea makes delays.

:::eg A subroutine must flash an LED on RB4 five times. A subroutine `delay` already exists, and `count` is a spare register. Complete the two blanks and explain the loop. (4 marks)

```
flash   movlw  d'____'        ; (1)
        movwf  count
again   bsf    PORTB, 4
        call   delay
        bcf    PORTB, 4
        call   delay
        decfsz count, f
        goto   ______         ; (2)
        return
```

**(1)** `5`: the number of flashes. [B1]

**(2)** `again`: go back to switch the LED on once more. [B1]

**Explanation.** Each pass gives one flash, then `decfsz` takes 1 from `count` and stores it back. [B1] While the result is not zero the `goto` runs; when it reaches zero the `goto` is skipped and the subroutine returns. [B1]

**Check.** Trace the count: 5, 4, 3, 2, 1, 0, giving five passes. If `delay` used the same register `count`, the outer count would be destroyed: give each loop its own register.
:::

### Common assembler slips

- **TRIS backwards.** 1 is input, 0 is output.
- **Forgetting the bank.** TRISB and OPTION_REG are in bank 1; return to bank 0 before touching PORTB.
- **Swapping `btfsc` and `btfss`.** `btfsc` skips if the bit is **clear**; `btfss` skips if it is **set**.
- **Leaving the flag set.** An interrupt routine must clear its flag, or it runs again for ever.
- **Counting cycles wrongly.** A `goto`, a `call`, a `return` and a taken skip take two instruction cycles; most other instructions take one. At 4 MHz one cycle is 1 μs.

:::eg Spot the error: an LED on RB4 should light while a sensor on RB2 gives logic 1. RB2 is already set as an input and RB4 as an output. (3 marks)
A student wrote this loop.

Line 1: `loop   btfsc  PORTB, 2`

Line 2: `       goto   off`

Line 3: `       bsf    PORTB, 4`

Line 4: `       goto   loop`

Line 5: `off    bcf    PORTB, 4`, then `goto loop`

**Line 1 is wrong.** `btfsc` skips the next line when RB2 is 0. So with the sensor at 1 there is no skip, `goto off` runs and the LED goes **off**: the program does the opposite of the task. The test earns [M0] [A0].

Line 1 should be `btfss PORTB, 2`. [M1] With RB2 = 1 the `goto off` is skipped and the LED lights; with RB2 = 0 it is not skipped and the LED goes out. [A1]

**Check.** Trace both values of the input before you hand in a program. Two short traces find almost every slip of this kind. [B1]
:::

## The extended-response (QER) question

Plan before you write. List the stages or points, put them in order, then write a sentence or two for each, using the correct words.

:::eg Describe how a regulated 9 V d.c. supply is obtained from the 230 V mains, and explain the job of each stage. (QER: marked on the whole answer)
**Plan.** Transformer → bridge rectifier → smoothing capacitor → regulator (zener reference and op-amp with a pass transistor) → load. For each: what the voltage looks like and why.

**Model answer.** The mains supplies 230 V rms alternating at 50 Hz. A step-down **transformer** reduces this to about 12 V rms and isolates the low-voltage circuit from the mains, which matters for safety. The secondary voltage is still a sine wave, with a peak of about 17 V.

A **bridge rectifier** of four diodes turns it into a full-wave rectified voltage that never goes negative. Two diodes conduct at a time, so about 1.4 V is lost, and the peak is about 15.6 V. The output now pulses at 100 Hz.

A large **smoothing capacitor** across the output charges to near the peak and supplies the load between peaks. The voltage falls slightly each half-cycle; this ripple is about \(V_r = I/(f_r C)\). With a load of 0.20 A and \(C = 2200\,\mathrm{\mu F}\), \(V_r = 0.91\,\mathrm{V}\), so the voltage stays above 14.6 V.

A **regulator** then holds the output steady. A zener diode, fed through a resistor, gives a fixed reference of 4.7 V. An op-amp compares it with a fraction of the output, taken by a potential divider, and drives a transistor that passes the load current. If the output falls, the difference grows and the transistor conducts more, restoring it. With the divider resistors, \(R_F = 10\,\mathrm{k\Omega}\) from the output to the op-amp input and \(R_1 = 11\,\mathrm{k\Omega}\) from that input to 0 V, \(V_L \approx V_Z(1 + R_F/R_1) = 4.7 \times (1 + 10/11) = 8.97\,\mathrm{V}\).

The smoothed voltage must stay comfortably above 9 V at full load, because the regulator can only lower a voltage, not raise it. The difference is turned into heat in the transistor, so it may need a heat sink.
:::

:::cols
:::col A weaker answer
- names the stages but not what each does
- no values or waveforms
- "the capacitor makes it d.c."
- stages out of order
:::
:::col A stronger answer
- each stage: input, action, output
- correct words: rectify, smooth, ripple, regulate
- a number that shows the design works
- a point about losses or safety
:::
:::

### What makes a QER answer work

The examiner reads the whole answer and judges how well it is organised as well as what it says. Before writing, ask four things. Is there a clear order (signal path, time order or compare-and-decide)? Does each stage have an input, an action and an output? Are the technical words used correctly? Is there a number or a condition that shows the design would work?

:::eg A factory must send readings from a temperature sensor 300 m to a control room past large motors that switch on and off. Compare sending them by optical fibre with sending them by radio, and recommend one. (QER: marked on the whole answer)
**Plan.** Criteria: electrical interference, signal loss, security, power and installation, then a decision.

**Model answer.** Large motors produce strong changing magnetic and electric fields. **Optical fibre** carries pulses of light in glass, so these fields induce no voltage in it, and the data arrive unchanged. A radio link shares the air with other users, and switching noise can corrupt it, so it needs error checking and may need to resend.

Fibre loses very little signal over 300 m, so no repeater is needed, and the light does not spread into the surroundings, so it is hard to intercept. Radio signals weaken with distance and can be blocked by metal structures; they can also be received by anyone in range, so encryption is needed.

Fibre must be run along the route, which costs more to install and needs a transmitter and receiver at each end, with power at the sensor end. Radio is quick to install and suits a sensor that moves.

For a fixed sensor beside heavy motors, **optical fibre** is the better choice, because its immunity to interference matters more than the extra cost of laying it. If the sensor had to move, or no cable could be run, radio with error checking would be the choice.
:::

This is a description of a circuit, not a construction guide. Mains wiring is dangerous and is done only by qualified people; your own practical work should use a low-voltage supply of 12 V d.c. or less. Power supplies are taught in [Diodes, transistors and power supplies](#eng.electronics).

## Twelve practice questions

Questions 1 to 6 are in the style of Component 1, 7 to 12 of Component 2. All are original. Use the booklet list above to decide what you may look up. Give each about 70 seconds a mark.

:::try Component 1 practice
Q: [3 marks] (#eng.digital) Question 1. Simplify \(Q = \overline{\bar A + B} + A \cdot B\), showing each step.
H: Use de Morgan on the first term.
A: \(\overline{\bar A + B} = A \cdot \bar B\) [M1]
\(Q = A \cdot \bar B + A \cdot B = A \cdot (\bar B + B)\) [M1]
\(Q = A\) [A1]
Q: [5 marks] (#eng.digital) Question 2. A greenhouse fan must run when at least two of three temperature sensors A, B and C give logic 1. (a) Draw the truth table. (b) Simplify with a Karnaugh map. (c) Show how to build it with NAND gates only, using a three-input NAND if you need one.
A: (a) The output is 1 for ABC = 011, 101, 110 and 111, and 0 for the other four rows. [B1]
(b) Three pairs, each sharing the 111 cell [M1], give \(F = A \cdot B + B \cdot C + A \cdot C\) [A1]
(c) By de Morgan, \(F = \overline{\overline{A \cdot B} \cdot \overline{B \cdot C} \cdot \overline{A \cdot C}}\) [M1]: three two-input NANDs feed one three-input NAND. [A1]
Q: [7 marks] (#eng.opamps) Question 3 (design). An audio signal needs an inverting amplifier with a voltage gain of −15 and an input resistance of at least 10 kΩ, on ±12 V supplies. The op-amp has a gain-bandwidth product of 1.0 MHz. (a) Choose E24 resistors. (b) Find the largest input that does not saturate the output, taking saturation at ±12 V. (c) Find the bandwidth. (d) Find the slew rate needed for a 10 V peak output at 20 kHz.
H: The input resistance of an inverting amplifier is \(R_{IN}\), because \(V_-\) is a virtual earth.
A: (a) \(R_{IN} = 10\,\mathrm{k\Omega}\) [B1] and \(R_F = 15 \times 10 = 150\,\mathrm{k\Omega}\) [B1]
(b) \(\dfrac{12}{15} = 0.80\,\mathrm{V}\) peak [B1]
(c) Bandwidth \(= \dfrac{\text{GBP}}{15} = 66.7\,\mathrm{kHz}\) [M1] [A1], which covers the audio range.
(d) \(2\pi f V_P = 2\pi \times 20\,000 \times 10\) [M1] \(= 1.26\,\mathrm{V\,\mu s^{-1}}\) [A1]
Q: [4 marks] (#eng.opamps) Question 4. A comparator on a 9 V single supply has its \(V_-\) input held at 4.5 V by two equal resistors. Its \(V_+\) input is the junction of a 10 kΩ resistor to 9 V and an LDR to 0 V. The LDR is 2.0 kΩ in bright light and 40 kΩ in the dark. Find \(V_+\) in each case and state when the output is high.
A: Light: \(9 \times \dfrac{2}{12} = 1.5\,\mathrm{V}\) [M1] [A1]
Dark: \(9 \times \dfrac{40}{50} = 7.2\,\mathrm{V}\) [A1]
The output is high when \(V_+ > V_-\), so in the dark. [B1]
Q: [4 marks] (#eng.acpower) Question 5. A low-pass filter has \(R = 8.2\,\mathrm{k\Omega}\) and \(C = 10\,\mathrm{nF}\). (a) Find its break frequency. (b) Find the reactance of the capacitor at 500 Hz. (c) Explain why a 500 Hz signal passes almost unchanged.
A: (a) \(f_b = \dfrac{1}{2\pi RC} = 1.94\,\mathrm{kHz}\) [M1] [A1]
(b) \(X_C = \dfrac{1}{2\pi fC} = 31.8\,\mathrm{k\Omega}\) [B1]
(c) \(X_C\) is much larger than \(R\), so most of the voltage appears across the capacitor, which is the output. [B1]
Q: [6 marks] (#eng.signals) Question 6. (a) An 8-bit analogue-to-digital converter has an input range of 0 to 5.0 V. Find its resolution and the binary output for 1.80 V, taking the result to be rounded down. (b) A link receives 2.0 mW and its amplifier delivers 160 mW. Find the gain in decibels. (c) An FM channel has a frequency deviation of 75 kHz and carries signals up to 15 kHz. Find the bandwidth of the channel and the number of such channels that fit into 20 MHz.
A: (a) Resolution \(= \dfrac{5.0}{256} = 19.5\,\mathrm{mV}\) [B1]; \(\dfrac{1.80}{0.01953} = 92.16\), so 92, which is 01011100 [B1]
(b) \(10\log_{10}\dfrac{160}{2.0} = 19.0\,\mathrm{dB}\) [M1] [A1]
(c) \(2(75 + 15) = 180\,\mathrm{kHz}\) [B1], so \(\dfrac{20\,000}{180} = 111\) channels [B1]
:::

:::try Component 2 practice
Q: [4 marks] (#eng.digital) Question 7. A 4-bit binary up-counter, clocked at 100 Hz, has outputs Q0 (least significant) to Q3 and a reset input that clears it when high. Modify it to count 0 to 9 and repeat, and state the frequency at Q3.
H: Ten in binary is 1010.
A: Reset when the count first reaches 1010, that is when Q1 and Q3 are both 1 [B1], using an AND gate with Q1 and Q3 as inputs and its output to reset [B1]. The counter now has ten states [B1], so Q3 completes one cycle every ten clock pulses: 10 Hz [B1].
Q: [6 marks] (#eng.digital) Question 8 (design). A warning lamp must flash at 2.0 Hz (within 5%) with on and off times nearly equal. Design a 555 astable with a 10 μF capacitor.
H: \(f = \dfrac{1.44}{(R_1 + 2R_2)C}\), so first find \(R_1 + 2R_2\).
H: On time over off time is \((R_1 + R_2)/R_2\), so make \(R_1\) small compared with \(R_2\).
A: \(R_1 + 2R_2 = \dfrac{1.44}{2.0 \times 10 \times 10^{-6}} = 72\,\mathrm{k\Omega}\) [M1]
Choose \(R_1 = 2.2\,\mathrm{k\Omega}\) [B1], so \(R_2 = 34.9\,\mathrm{k\Omega}\); choose \(36\,\mathrm{k\Omega}\) [M1] [A1]
Check: \(f = \dfrac{1.44}{74.2 \times 10^3 \times 10 \times 10^{-6}} = 1.94\,\mathrm{Hz}\), within 5% [B1]
On to off \(= \dfrac{38.2}{36} = 1.06\), nearly equal [B1]
Q: [5 marks] (#eng.micro) Question 9. This subroutine is called on a PIC16F88 running at 4 MHz. (a) State what `decfsz` does. (b) Calculate the delay, including the call and return.
```
delay   movlw  d'200'
        movwf  count
d1      decfsz count, f
        goto   d1
        return
```
H: An instruction cycle at 4 MHz is 1 μs; a `goto`, a `call`, a `return` and a skip take 2 cycles, other instructions 1.
A: (a) It subtracts 1 from `count` and skips the next instruction if the result is zero. [B1]
(b) `call` 2, `movlw` 1, `movwf` 1 [M1]. The loop: 199 passes of 3 cycles, then a last `decfsz` of 2 [M1]. `return` 2.
Total \(= 4 + 597 + 2 + 2 = 605\) cycles [A1] \(= 605\,\mathrm{\mu s}\) [A1]
Q: [4 marks] (#eng.electronics) Question 10. A full-wave rectified supply (ripple frequency 100 Hz) delivers 160 mA. The ripple must not exceed 0.50 V. Choose the smoothing capacitor from E24 multiples and find the ripple with your choice.
A: \(C = \dfrac{I}{f_r V_r} = \dfrac{0.16}{100 \times 0.50} = 3200\,\mathrm{\mu F}\) [M1] [A1]
Choose the next value up, \(3300\,\mathrm{\mu F}\) [B1]; \(V_r = \dfrac{0.16}{100 \times 3300 \times 10^{-6}} = 0.48\,\mathrm{V}\) [B1]
Q: [4 marks] (#eng.electronics) Question 11. A MOSFET switch has \(g_M = 1.5\,\mathrm{S}\) and \(r_{DSon} = 0.10\,\Omega\). (a) Find the largest drain current the gate allows at \(V_{GS} = 5.0\,\mathrm{V}\). (b) The MOSFET is fully on, carrying 3.0 A: find the power it dissipates. (c) Explain why a flyback diode is needed if the load is a motor.
A: (a) \(I_D = g_M(V_{GS} - 3) = 1.5 \times 2.0 = 3.0\,\mathrm{A}\) [B1]
(b) \(P = I_D^2\, r_{DSon} = 9.0 \times 0.10 = 0.90\,\mathrm{W}\) [M1] [A1]
(c) When the MOSFET switches off, the motor's coil tries to keep the current flowing and produces a large voltage; the diode gives the current a path and protects the MOSFET. [B1]
Q: [5 marks] (#eng.electronics) Question 12. A push-pull output stage on ±12 V supplies drives an 8.0 Ω loudspeaker. (a) Find the maximum output power. (b) State the cause of crossover distortion and one way to reduce it.
H: In \(P_{MAX} = V_S^2/(8R_L)\), \(V_S\) is the whole voltage between the two supply rails.
A: (a) \(V_S = 24\,\mathrm{V}\) from rail to rail, so \(P_{MAX} = \dfrac{V_S^2}{8R_L} = \dfrac{24^2}{8 \times 8.0}\) [M1] \(= 9.0\,\mathrm{W}\) [A1]. Check: a sine wave of 12 V peak gives \(\dfrac{12^2}{2 \times 8.0} = 9.0\,\mathrm{W}\).
(b) Each transistor needs about 0.7 V between base and emitter before it conducts [B1], so near zero neither conducts and the waveform is flattened [B1]. Reduce it by placing the stage inside an op-amp's feedback loop, or by biasing the bases with a small standing voltage. [B1]
:::

### What to learn from your answers

Mark your work against the scheme line by line, then sort each lost mark.

| You lost the mark because | What to do |
|---|---|
| you did not know a formula that is not printed | add it to your own list and test yourself daily |
| you used a printed formula wrongly | write what each letter means beside it |
| a unit or prefix slipped | convert to base units in the first line, every time |
| your design had no check | make "check" the last line of every design |
| you ran out of time | practise the same type against a clock, about 70 seconds a mark |
| your explanation was vague | name the component and say what the voltage or current does |

Questions 3 and 8, the two design questions, are the ones to repeat a week later with new numbers: change the gain, the frequency or the capacitor, and design again from the start.

## Pacing

Each paper has 140 marks in 165 minutes: about **70 seconds a mark**. That leaves no time to stare at a question. A slightly faster pace of 64 seconds a mark leaves 15 minutes for checking.

| Marks answered | Latest time at 70 s a mark | Aim, leaving checking time |
|---|---|---|
| 35 | 41 min | 37 min |
| 70 | 83 min | 75 min |
| 105 | 124 min | 112 min |
| 140 | 165 min | 150 min |

:::exam Three rules for long papers
- If a part will not come out, write what you know, use a sensible value for the next part, and move on.
- Units and prefixes: convert μF, nF and kΩ to powers of ten in the first line.
- In a "show that", give one more figure than the value in the question.
:::

### The last two weeks

:::steps
1. Write every formula that the booklet does **not** print from memory each morning. Check it against the list above.
2. Draw from memory: inverting, non-inverting, summing and difference amplifiers, a comparator, a transistor switch with its diode, a bridge rectifier with smoothing, and a 555 monostable and astable.
3. Do one timed section of a past paper every other day, with the booklet beside you, so that finding a formula takes seconds.
4. Write two or three PIC programs on paper (port setup, a test-and-branch, an interrupt) and trace each one.
5. Plan one long explanation a day in five minutes: just the stages, their order and the key words.
:::

In these two weeks, also sit the two full mocks against the clock, with the Data Booklet beside you: [Component 1](#eng.mock.eduqas1) and [Component 2](#eng.mock.eduqas2).

On the day, read each question to the end before you calculate. The last part often tells you what the earlier parts are for.

## Revision map

| Specification topic | Chapters |
|---|---|
| core: system synthesis | [Digital electronics](#eng.digital), [Microcontrollers](#eng.micro) |
| core: d.c. electrical circuits | [Circuit analysis](#eng.electrical) |
| core: input and output sub-systems | [Sensors, actuators and instrumentation](#eng.sensors), [Electronics](#eng.electronics) |
| core: energy and power | [Circuit analysis](#eng.electrical), [Electronics](#eng.electronics) |
| C1.1 semiconductor components | [Diodes, transistors and power supplies](#eng.electronics) |
| C1.2 logic systems | [Digital electronics](#eng.digital) |
| C1.3 operational amplifiers | [Op-amps and filters](#eng.opamps) |
| C1.4 signal conversion | [Signals, conversion and communication](#eng.signals) |
| C1.5 a.c. circuits and passive filters | [AC circuits](#eng.acpower), [Op-amps and filters](#eng.opamps), [Maths toolkit](#eng.maths) |
| C1.6 communications systems | [Signals](#eng.signals), [Op-amps and filters](#eng.opamps) |
| C1.7 wireless transmission | [Signals](#eng.signals) |
| C1.8 instrumentation systems | [Sensors](#eng.sensors), [Op-amps and filters](#eng.opamps) |
| C2.1 timing circuits | [Digital electronics](#eng.digital), [Circuit analysis](#eng.electrical) |
| C2.2 sequential logic systems | [Digital electronics](#eng.digital) |
| C2.3 microcontrollers | [Microcontrollers and programming](#eng.micro) |
| C2.4 digital communications | [Signals](#eng.signals), [Op-amps and filters](#eng.opamps) for the Schmitt trigger |
| C2.5 optical communication | [Signals](#eng.signals) |
| C2.6 mains power supply systems | [Electronics](#eng.electronics) |
| C2.7 high power switching systems | [Electronics](#eng.electronics), [Motors](#eng.motors) |
| C2.8 audio systems | [Electronics](#eng.electronics), [Op-amps and filters](#eng.opamps) |

This course does not teach the stages of a radio receiver or how a demodulator recovers the message (they belong with C1.7), or the diac used to fire some triac circuits (it belongs with C2.7), so check these points in the board's specification and study them from its own resources.

Mixed questions across these chapters are in [Mixed problems: thermofluids, electronics and systems](#eng.problems2). For real papers, use the board's published past papers and mark schemes.

:::recap
- Components 1 and 2: 2 h 45 min and 140 marks each, 40% each; Component 3 coursework 70 marks, 20%. Calculator and Data Booklet.
- Not printed: \(V = IR\), power formulae, series and parallel resistors, the potential divider, circuit diagrams, de Morgan and most identities, \(0.69RC\) and \(5RC\).
- Design answers: calculate, choose an E24 value in the safe direction, check.
- Timing diagrams: read inputs just before each active edge. Karnaugh maps: Gray code order, largest groups, loops drawn.
- Assembler: TRIS 1 = input; comments say why; trace your code once.
- About 70 seconds a mark: keep moving.
:::

:::links
- papers: [Eduqas Electronics AS and A level](https://www.eduqas.co.uk/qualifications/electronics-asa-level/) · Eduqas · the specification, past papers and mark schemes
- papers: [Electronics past papers](https://www.savemyexams.com/a-level/engineering/wjec-eduqas/electronics/past-papers/) · Save My Exams · papers listed by year [unofficial]
- explore: [Falstad circuit simulator](https://www.falstad.com/circuit/) · draw a circuit and watch its voltages and currents
- practise: [CircuitVerse](https://circuitverse.org/simulator) · build and test logic circuits in the browser
- read: [Ultimate Electronics](https://ultimateelectronicsbook.com/) · a free book on analogue circuits
- watch: [Khan Academy electrical engineering](https://www.khanacademy.org/science/electrical-engineering) · circuits from the start

Links checked 23 December 2026.
:::

Next: [Practice ESAT module: Mathematics 1](#eng.mock.admissions)

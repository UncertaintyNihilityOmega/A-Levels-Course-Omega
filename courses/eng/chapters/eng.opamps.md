@chapter eng.opamps
@title Op-amps and filters
@level a2
@paper Eduqas Electronics Component 1 (sections 3, 5, 8) and Component 2 (section 8) · First-year degree
@time 10–12 hours
@summary The operational amplifier is the building block of analogue electronics. With a few resistors and capacitors it compares, amplifies, adds, subtracts and filters signals, and shapes the sound of an audio system. You will derive each circuit, and learn where real op-amps stop behaving like ideal ones.

:::why
A sensor gives millivolts and a loudspeaker or an analogue-to-digital converter needs volts. Between them something must amplify, subtract noise and remove unwanted frequencies. An op-amp does all of this with a handful of parts, and the same two rules solve almost every circuit. Strain gauges in aircraft, heart monitors, audio mixers and motor controllers all rely on it.
:::

## Before you start

You need potential dividers and node analysis from [Circuit analysis](#eng.electrical), reactance and the complex \(j\) from [AC circuits, power and three-phase](#eng.acpower), outputs that saturate from [Diodes, transistors and power supplies](#eng.electronics), and base-10 logarithms from [Logarithms and exponentials](#math.p3.logs).

:::try Warm-up
Q: (#eng.electrical) A 9.0 V supply feeds 22 kΩ over 10 kΩ to 0 V. Find the voltage at the junction.
A: \(9.0 \times 10/32 = 2.8\,\mathrm{V}\).
Q: (#math.p3.logs) Write \(\log_{10} 1000\) and \(\log_{10} 0.01\).
A: 3 and −2.
Q: (#eng.acpower) Find the reactance of a 100 nF capacitor at 1.0 kHz.
A: \(X_C = 1/(2\pi \times 1000 \times 100 \times 10^{-9}) = 1.59\,\mathrm{k\Omega}\).
:::

## The op-amp

:::def Operational amplifier (op-amp)
An integrated circuit with two inputs, \(V_+\) (non-inverting) and \(V_-\) (inverting), and one output, which amplifies the **difference** \(V_+ - V_-\) by a very large factor. It is powered from supplies, usually \(+V_S\) and \(-V_S\).
:::

:::def Open-loop gain, \(A\)
The gain of the op-amp with no connection from output back to input: \(V_{out} = A(V_+ - V_-)\). It is typically of the order of 100 000.
:::

The supplies are not usually drawn, but they matter: the output can never go beyond them. In this chapter the output limits are \(\pm V_S\) unless a data sheet says otherwise (many real op-amps stop a volt or two short).

To understand a circuit, we first imagine an **ideal** op-amp, then ask where a real one differs.

| Property | Ideal | Typical real op-amp |
|---|---|---|
| Open-loop gain | infinite | about 10⁵ |
| Input resistance | infinite (no input current) | 1 MΩ to over 1 TΩ |
| Output resistance | zero | tens of ohms |
| Bandwidth | infinite | gain × bandwidth of 1 to 100 MHz |
| Slew rate | infinite | 0.5 to 20 V per μs or more |
| Output with \(V_+ = V_-\) | exactly zero | a few millivolts of **offset** |

The huge gain has an important consequence. With \(A = 2 \times 10^5\) and \(\pm 12\) V supplies, the output reaches its limit when \(V_+ - V_-\) is only \(12/(2 \times 10^5) = 60\,\mathrm{\mu V}\). Apply almost any difference and the output slams to one supply.

## The comparator

Use that behaviour on purpose.

:::def Comparator
An op-amp used with no feedback to compare two voltages: the output is \(+V_S\) when \(V_+ > V_-\), and \(-V_S\) when \(V_+ < V_-\).
:::

Usually one input is a fixed **reference voltage**, set by a potential divider or a potentiometer, and the other comes from a sensor. The comparator then answers yes or no.

:::html
<figure class="fig small"><svg viewBox="0 0 330 250" role="img" aria-label="Comparator fridge alarm. A plus 9 volt rail feeds two dividers to 0 volts. Left: a 22 kilohm resistor above a thermistor, its junction joined to the minus input. Middle: two 10 kilohm resistors, their junction, 4.5 volts, joined to the plus input. The output drives a silicon diode, a 470 ohm resistor and a red LED to 0 volts."><path class="ln thick" d="M40 24L160 24"/><text class="tl" x="168" y="28">+9 V</text><path class="ln" d="M56 24L56 44"/><rect class="f2 s-ink sw1" x="50" y="44" width="12" height="32"/><text class="tl" x="43" y="64" text-anchor="end">22k</text><path class="ln" d="M56 76L56 148"/><rect class="f2 s-ink sw1" x="50" y="148" width="12" height="32"/><path class="ln" d="M56 180L56 199M47 199L65 199M50.5 203L61.5 203M54 207L58 207M40 176L72 152"/><text class="ts" x="32" y="202" text-anchor="middle">th</text><path class="ln" d="M128 24L128 44"/><rect class="f2 s-ink sw1" x="122" y="44" width="12" height="32"/><text class="tl" x="115" y="64" text-anchor="end">10k</text><path class="ln" d="M128 76L128 140"/><rect class="f2 s-ink sw1" x="122" y="140" width="12" height="32"/><text class="tl" x="115" y="160" text-anchor="end">10k</text><path class="ln" d="M128 172L128 199M119 199L137 199M122.5 203L133.5 203M126 207L130 207"/><path class="f1 s-ink sw1" d="M198 76L248 100 198 124Z"/><text class="tl" x="207" y="92" text-anchor="middle">−</text><text class="tl" x="207" y="116" text-anchor="middle">+</text><circle class="fi" cx="56" cy="88" r="2.8"/><path class="ln" d="M56 88L198 88"/><circle class="fi" cx="128" cy="112" r="2.8"/><path class="ln" d="M128 112L198 112"/><text class="tl" x="96" y="80" text-anchor="middle">V<tspan class="ts" dy="3">th</tspan></text><text class="tl" x="162" y="128" text-anchor="middle">4.5 V</text><path class="ln" d="M248 100L282 100"/><circle class="fp s-ink sw1" cx="286" cy="100" r="3"/><text class="tl" x="290" y="90" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><circle class="fi" cx="266" cy="100" r="2.8"/><path class="ln" d="M266 100L266 114"/><path class="f2 s-ink sw1" d="M273 114L259 114 266 126Z"/><path class="ln" d="M273 126L259 126M266 126L266 134"/><rect class="f2 s-ink sw1" x="260" y="134" width="12" height="32"/><text class="tl" x="280" y="154">470 Ω</text><path class="ln" d="M266 166L266 182"/><path class="f2 s-ink sw1" d="M273 182L259 182 266 194Z"/><path class="ln" d="M273 194L259 194"/><path class="ln thin" d="M276 182L284 174" marker-end="url(#ahs)"/><path class="ln thin" d="M276 189L284 181" marker-end="url(#ahs)"/><path class="ln" d="M266 194L266 213M257 213L275 213M260.5 217L271.5 217M264 221L268 221"/><text class="tl" x="292" y="196">LED</text></svg><figcaption>A fridge alarm. The − input follows the thermistor divider and the + input is a fixed 4.5 V. The op-amp runs from ±9 V, and th is the thermistor.</figcaption></figure>
:::

A **thermistor** of the negative temperature coefficient type has a resistance that **falls** as it warms. So the junction voltage in the left divider falls as the fridge warms.

:::eg The fridge alarm above should light when the fridge is warmer than 8 °C. The data sheet gives the thermistor 22 kΩ at 8 °C, 29 kΩ at 3 °C and 18 kΩ at 12 °C. The top resistor is 22 kΩ. Show how it works, and find the LED current (LED 2.0 V, silicon diode 0.7 V).
The reference at \(V_+\) is \(9.0 \times 10/20 = 4.5\,\mathrm{V}\). [B1]

At 8 °C the thermistor and top resistor are equal, so \(V_- = 4.5\,\mathrm{V}\): this is the switching point. [B1]

At 3 °C: \(V_- = 9.0 \times 29/51 = 5.1\,\mathrm{V}\). Here \(V_- > V_+\), so the output is \(-9\) V and the LED is off. [M1] [A1]

At 12 °C: \(V_- = 9.0 \times 18/40 = 4.05\,\mathrm{V}\). Now \(V_+ > V_-\), the output is \(+9\) V and the LED lights. [A1]

LED current: \((9.0 - 2.0 - 0.7)/470 = 13.4\,\mathrm{mA}\). [M1] [A1]

**Why the extra diode?** When the output is \(-9\) V the LED is reverse biased, and LEDs usually survive only about 5 V that way. The series diode blocks. [B1]
:::

:::warn A comparator does not obey \(V_+ = V_-\)
The rule that the two inputs are equal belongs to circuits with **negative feedback** only (next section). In a comparator the inputs differ, and that difference is the whole point.
:::

To make the switching temperature adjustable, replace the two 10 kΩ reference resistors with a **potentiometer** connected between the supply and 0 V, its slider going to \(V_+\). Turning it moves the reference anywhere from 0 to 9 V. With a light-dependent resistor in place of the thermistor, the same circuit becomes a light switch with an adjustable level.

:::eg A greenhouse light should come on when an LDR's resistance rises above 40 kΩ (dusk). The LDR is at the bottom of a divider from 9.0 V, with a 10 kΩ resistor above it. Which way round must the inputs go, and what reference voltage is needed?
The divider voltage at 40 kΩ is \(9.0 \times 40/50 = 7.2\,\mathrm{V}\), so the reference must be 7.2 V. [M1] [A1]

In the dark the LDR resistance rises, so the divider voltage rises. The lamp driver needs a high output in the dark, so the divider goes to \(V_+\) and the reference to \(V_-\). [B1] [B1]

**Check.** At noon the LDR might be 1 kΩ, giving \(9.0 \times 1/11 = 0.82\,\mathrm{V}\), well below 7.2 V: the output is low and the lamp is off. Swapping the inputs would invert the behaviour.
:::

Two comparators can watch for a voltage leaving a **window**, such as a supply that must stay between 4.5 and 5.5 V. One checks the upper limit, the other the lower, and their outputs are combined with diodes or logic.

Watch for one weakness: if the fridge sits near 8 °C, noise on the sensor makes the comparator flicker on and off many times. The Schmitt trigger, later, cures this.

## Negative feedback and the two golden rules

:::def Negative feedback
Returning part of the output to the inverting input, so that any change in the output acts to reduce the difference that caused it.
:::

Suppose the output is connected back to \(V_-\). If the output is too high, \(V_-\) rises, \(V_+ - V_-\) falls, and the output drops. It settles where the difference is tiny, \(V_{out}/A\): microvolts. So the circuit, not the op-amp, decides the gain. You can change op-amps and the gain hardly moves.

:::key The two golden rules (negative feedback, output not saturated)
1. **No current flows into either input.**
2. **\(V_+ = V_-\)**: the feedback makes the inputs equal.
:::

With these, every amplifier in this chapter takes two or three lines of Kirchhoff.

## The inverting amplifier

:::html
<figure class="fig small"><svg viewBox="0 0 280 140" role="img" aria-label="Inverting amplifier. V in connects through resistor R in to the minus input. A feedback resistor R F connects the output to the minus input. The plus input is connected to 0 volts."><path class="f1 s-ink sw1" d="M134 56L184 80 134 104Z"/><text class="tl" x="143" y="72" text-anchor="middle">−</text><text class="tl" x="143" y="96" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="24" cy="68" r="3"/><text class="tl" x="24" y="59" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M28 68L54 68"/><rect class="f2 s-ink sw1" x="54" y="62" width="32" height="12"/><path class="ln" d="M86 68L134 68"/><text class="tl" x="70" y="55" text-anchor="middle">R<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="110" cy="68" r="2.8"/><path class="ln" d="M110 68L110 26 154 26"/><rect class="f2 s-ink sw1" x="154" y="20" width="32" height="12"/><path class="ln" d="M186 26L212 26 212 80"/><text class="tl" x="170" y="13" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><circle class="fi" cx="212" cy="80" r="2.8"/><path class="ln" d="M184 80L251 80"/><circle class="fp s-ink sw1" cx="254" cy="80" r="3"/><text class="tl" x="254" y="71" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M134 92L122 92 122 117M113 117L131 117M116.5 121L127.5 121M120 125L124 125"/></svg><figcaption>Inverting amplifier. The input current flows on through the feedback resistor, and the − input stays at 0 V.</figcaption></figure>
:::

The \(+\) input is at 0 V, so rule 2 puts the \(-\) input at 0 V too. Because it is held at 0 V without being connected to 0 V, it is called a **virtual earth**.

:::proof The inverting gain
1. \(V_+ = 0\), so \(V_- = 0\) (rule 2).
2. The current through \(R_{in}\) is \(I = V_{in}/R_{in}\), since its ends are at \(V_{in}\) and 0 V.
3. No current enters the input (rule 1), so the same \(I\) flows through \(R_F\).
4. Current flows from the \(-\) node at 0 V to the output, so \(I = (0 - V_{out})/R_F\).
5. Therefore \(V_{out} = -IR_F = -\dfrac{R_F}{R_{in}}V_{in}\).
:::

:::formula Inverting amplifier
\[G = \frac{V_{out}}{V_{in}} = -\frac{R_F}{R_{in}}\]
The minus sign means the output is upside down compared with the input. The input resistance of the circuit is \(R_{in}\), because the other end of it is held at 0 V.
:::

:::eg An inverting amplifier has \(R_{in} = 10\,\mathrm{k\Omega}\) and \(R_F = 100\,\mathrm{k\Omega}\) with ±12 V supplies. The input is +0.25 V. Find the output, the current in the resistors and the input resistance.
\(G = -100/10 = -10\), so \(V_{out} = -2.5\,\mathrm{V}\). [M1] [A1]

Current: \(0.25/10\,000 = 25\,\mathrm{\mu A}\), flowing through both resistors. [B1]

Input resistance: \(10\,\mathrm{k\Omega}\). [B1]

**Check.** The output is well inside ±12 V, so rule 2 is valid. Through \(R_F\), \(25\,\mathrm{\mu A} \times 100\,\mathrm{k\Omega} = 2.5\,\mathrm{V}\).
:::

### Choosing the resistor values

The gain fixes only the **ratio** of the resistors. Choose their sizes too.

- **Too small** and the op-amp must supply a large current, which it cannot: outputs are often limited to about 20 mA. Small \(R_{in}\) also loads the source.
- **Too large** and tiny unwanted currents into the inputs (bias currents) make large voltage errors, and stray capacitance slows the circuit.
- For most circuits, choose resistors between about 1 kΩ and 1 MΩ.

:::eg You want a gain of −10 and a 5.0 V output. Compare \(R_{in} = 10\,\mathrm{\Omega}\), \(R_F = 100\,\mathrm{\Omega}\) with \(R_{in} = 10\,\mathrm{k\Omega}\), \(R_F = 100\,\mathrm{k\Omega}\). Then check the second choice with a 1.0 kΩ load on the output.
With 100 Ω the current through \(R_F\) is \(5.0/100 = 50\,\mathrm{mA}\), more than the op-amp can give. [B1] With 100 kΩ it is \(5.0/100\,000 = 50\,\mathrm{\mu A}\). [B1]

With the load, the output must supply \(5.0/1000 + 50 \times 10^{-6} = 5.05\,\mathrm{mA}\), well within 20 mA. [M1] [A1]

**Decide:** use 10 kΩ and 100 kΩ. The source sees 10 kΩ, so a source of a few hundred ohms loses only a few per cent of its voltage.
:::

:::warn Keep the minus sign, and keep it in one place
The inverting gain is negative, so a positive input gives a negative output, and a negative input gives a positive one. State the sign with the gain. Do not then add a second minus when you multiply: \(G = -10\) and \(V_{in} = -0.3\,\mathrm{V}\) give \(V_{out} = +3.0\,\mathrm{V}\).
:::

## The non-inverting amplifier and the voltage follower

:::html
<figure class="fig small"><svg viewBox="0 0 280 196" role="img" aria-label="Non-inverting amplifier. V in connects directly to the plus input. The output is divided by resistors R F and R 1 down to 0 volts, and the junction of the two resistors connects to the minus input."><path class="f1 s-ink sw1" d="M134 36L184 60 134 84Z"/><text class="tl" x="143" y="52" text-anchor="middle">+</text><text class="tl" x="143" y="76" text-anchor="middle">−</text><circle class="fp s-ink sw1" cx="24" cy="48" r="3"/><text class="tl" x="24" y="39" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M28 48L134 48"/><circle class="fi" cx="212" cy="60" r="2.8"/><path class="ln" d="M184 60L251 60"/><circle class="fp s-ink sw1" cx="254" cy="60" r="3"/><text class="tl" x="254" y="51" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M212 60L212 108 186 108"/><rect class="f2 s-ink sw1" x="154" y="102" width="32" height="12"/><text class="tl" x="170" y="96" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><path class="ln" d="M154 108L110 108M134 72L110 72 110 108"/><circle class="fi" cx="110" cy="108" r="2.8"/><path class="ln" d="M110 108L110 124"/><rect class="f2 s-ink sw1" x="104" y="124" width="12" height="32"/><text class="tl" x="96" y="144" text-anchor="end">R<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M110 156L110 177M101 177L119 177M104.5 181L115.5 181M108 185L112 185"/></svg><figcaption>Non-inverting amplifier. The − input receives a fraction of the output from the divider \(R_F\) over \(R_1\).</figcaption></figure>
:::

Here the signal goes straight to \(V_+\). The divider feeds back the fraction \(R_1/(R_1 + R_F)\) of the output to \(V_-\), and rule 2 says that fraction equals \(V_{in}\):

\[V_{in} = V_{out}\,\frac{R_1}{R_1 + R_F}\]

The divider is unloaded because no current enters the input. Rearranging gives the gain.

:::formula Non-inverting amplifier
\[G = 1 + \frac{R_F}{R_1}\]
The output is the same way up as the input, the gain is never less than 1, and the input resistance is extremely high because the signal goes straight into the op-amp input.
:::

Put \(R_F = 0\) and remove \(R_1\) (make it infinite) and the gain becomes 1.

:::def Voltage follower
An op-amp with its output connected directly to the inverting input, giving \(V_{out} = V_{in}\). It is used as a **buffer** between a weak source and a heavier load.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 280 120" role="img" aria-label="Voltage follower. V in connects to the plus input and the output is connected straight back to the minus input."><path class="f1 s-ink sw1" d="M134 32L184 56 134 80Z"/><text class="tl" x="143" y="48" text-anchor="middle">+</text><text class="tl" x="143" y="72" text-anchor="middle">−</text><circle class="fp s-ink sw1" cx="24" cy="44" r="3"/><text class="tl" x="24" y="35" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M28 44L134 44"/><circle class="fi" cx="212" cy="56" r="2.8"/><path class="ln" d="M184 56L251 56"/><circle class="fp s-ink sw1" cx="254" cy="56" r="3"/><text class="tl" x="254" y="47" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M212 56L212 100 112 100 112 68 134 68"/></svg><figcaption>Voltage follower. All of the output is fed back, so the output equals the input.</figcaption></figure>
:::

A follower does not amplify voltage. It takes no current from the source and can deliver current to the load, so it stops a divider or a sensor being loaded. It also cures crossover distortion when a push–pull stage sits inside its loop (see [Diodes, transistors and power supplies](#eng.electronics)): the op-amp drives the bases however it must to make the output match the input.

:::eg A microphone gives a 10 mV peak signal behind an output resistance of 2.0 kΩ. You need about 0.5 V peak. The op-amp has a gain–bandwidth product of 1 MHz. Choose between an inverting amplifier with \(R_{in} = 2.0\,\mathrm{k\Omega}\), \(R_F = 100\,\mathrm{k\Omega}\) and a non-inverting one with \(R_1 = 2.0\,\mathrm{k\Omega}\), \(R_F = 100\,\mathrm{k\Omega}\).
**Inverting:** the microphone's 2.0 kΩ is in series with \(R_{in}\), so the real gain is \(-100/(2.0 + 2.0) = -25\). The output is only 0.25 V. [M1] [A1]

**Non-inverting:** the input draws no current, so the source resistance does not matter: \(G = 1 + 100/2.0 = 51\) and the output is 0.51 V. [M1] [A1]

**Bandwidth** (defined below): \(1\,\mathrm{MHz}/51 = 19.6\,\mathrm{kHz}\), just covering the audio range. [B1]

**Choose the non-inverting circuit** [B1] because it does not load the microphone. Using E24 values the gain is 51, within 2% of the 50 asked for.
:::

## Summing amplifier

Add more input resistors to the virtual earth.

:::html
<figure class="fig small"><svg viewBox="0 0 280 160" role="img" aria-label="Summing amplifier. Three inputs V 1, V 2 and V 3 connect through resistors R 1, R 2 and R 3 to the minus input. A feedback resistor R F connects the output to the minus input. The plus input is at 0 volts."><path class="f1 s-ink sw1" d="M144 56L194 80 144 104Z"/><text class="tl" x="153" y="72" text-anchor="middle">−</text><text class="tl" x="153" y="96" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="36" cy="34" r="3"/><text class="tl" x="26" y="38" text-anchor="end">V<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M40 34L64 34"/><rect class="f2 s-ink sw1" x="64" y="28" width="32" height="12"/><path class="ln" d="M96 34L118 34"/><text class="tl" x="80" y="21" text-anchor="middle">R<tspan class="ts" dy="3">1</tspan></text><circle class="fp s-ink sw1" cx="36" cy="68" r="3"/><text class="tl" x="26" y="72" text-anchor="end">V<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M40 68L64 68"/><rect class="f2 s-ink sw1" x="64" y="62" width="32" height="12"/><path class="ln" d="M96 68L118 68"/><text class="tl" x="80" y="55" text-anchor="middle">R<tspan class="ts" dy="3">2</tspan></text><circle class="fp s-ink sw1" cx="36" cy="102" r="3"/><text class="tl" x="26" y="106" text-anchor="end">V<tspan class="ts" dy="3">3</tspan></text><path class="ln" d="M40 102L64 102"/><rect class="f2 s-ink sw1" x="64" y="96" width="32" height="12"/><path class="ln" d="M96 102L118 102"/><text class="tl" x="80" y="89" text-anchor="middle">R<tspan class="ts" dy="3">3</tspan></text><path class="ln" d="M118 16L118 102"/><circle class="fi" cx="118" cy="34" r="2.8"/><circle class="fi" cx="118" cy="68" r="2.8"/><path class="ln" d="M118 68L144 68M118 16L164 16"/><rect class="f2 s-ink sw1" x="164" y="10" width="32" height="12"/><path class="ln" d="M196 16L222 16 222 80"/><text class="tl" x="212" y="36" text-anchor="end">R<tspan class="ts" dy="3">F</tspan></text><circle class="fi" cx="222" cy="80" r="2.8"/><path class="ln" d="M194 80L257 80"/><circle class="fp s-ink sw1" cx="260" cy="80" r="3"/><text class="tl" x="260" y="71" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M144 92L132 92 132 129M123 129L141 129M126.5 133L137.5 133M130 137L134 137"/></svg><figcaption>Summing amplifier with three inputs. The − input is held at 0 V, so each input current depends only on its own voltage.</figcaption></figure>
:::

Each input resistor has 0 V at its far end, so it passes a current \(V_k/R_k\) that does not depend on the others. All these currents add at the node and flow through \(R_F\).

:::formula Summing amplifier
\[V_{out} = -R_F\left(\frac{V_1}{R_1} + \frac{V_2}{R_2} + \frac{V_3}{R_3} + \ldots\right)\]
With all resistors equal to \(R_F\) the output is minus the sum of the inputs. Unequal resistors give a **weighted** sum.
:::

:::eg An audio mixer has \(R_F = 47\,\mathrm{k\Omega}\). A vocal (0.20 V) enters through 47 kΩ, a guitar (50 mV) through 10 kΩ and a keyboard (0.10 V) through 22 kΩ. Find the output at an instant when all are at these values.
The gains are 1.0, 4.7 and 2.14. [M1]

\[V_{out} = -\left(0.20 + 4.7 \times 0.050 + \frac{47}{22} \times 0.10\right) = -0.65\,\mathrm{V}\]
[M1] [A1]

**Check.** Each source sees only its own resistor to a virtual earth, so turning one channel up does not disturb the others. To invert the output back, add an inverting stage of gain −1.
:::

## The difference amplifier

To subtract one voltage from another, use both inputs.

:::html
<figure class="fig small"><svg viewBox="0 0 280 186" role="img" aria-label="Difference amplifier. V 1 connects through resistor R 1 to the minus input, with R F from the output to the minus input. V 2 connects through an equal resistor R 1 to the plus input, with an equal R F from the plus input to 0 volts."><path class="f1 s-ink sw1" d="M144 56L194 80 144 104Z"/><text class="tl" x="153" y="72" text-anchor="middle">−</text><text class="tl" x="153" y="96" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="34" cy="68" r="3"/><text class="tl" x="24" y="72" text-anchor="end">V<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M38 68L62 68"/><rect class="f2 s-ink sw1" x="62" y="62" width="32" height="12"/><path class="ln" d="M94 68L144 68"/><text class="tl" x="78" y="56" text-anchor="middle">R<tspan class="ts" dy="3">1</tspan></text><circle class="fp s-ink sw1" cx="34" cy="92" r="3"/><text class="tl" x="24" y="96" text-anchor="end">V<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M38 92L62 92"/><rect class="f2 s-ink sw1" x="62" y="86" width="32" height="12"/><path class="ln" d="M94 92L144 92"/><text class="tl" x="78" y="112" text-anchor="middle">R<tspan class="ts" dy="3">1</tspan></text><circle class="fi" cx="120" cy="68" r="2.8"/><path class="ln" d="M120 68L120 26 164 26"/><rect class="f2 s-ink sw1" x="164" y="20" width="32" height="12"/><path class="ln" d="M196 26L222 26 222 80"/><text class="tl" x="180" y="13" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><circle class="fi" cx="222" cy="80" r="2.8"/><path class="ln" d="M194 80L257 80"/><circle class="fp s-ink sw1" cx="260" cy="80" r="3"/><text class="tl" x="260" y="71" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><circle class="fi" cx="120" cy="92" r="2.8"/><path class="ln" d="M120 92L120 120"/><rect class="f2 s-ink sw1" x="114" y="120" width="12" height="32"/><text class="tl" x="134" y="140">R<tspan class="ts" dy="3">F</tspan></text><path class="ln" d="M120 152L120 171M111 171L129 171M114.5 175L125.5 175M118 179L122 179"/></svg><figcaption>Difference amplifier. With matched pairs of resistors, only the difference between the two inputs is amplified.</figcaption></figure>
:::

:::proof The difference gain
1. No current enters \(V_+\), so \(R_1\) and the lower \(R_F\) form a divider: \(V_+ = V_2 \dfrac{R_F}{R_1 + R_F}\).
2. Rule 2: \(V_- = V_+\).
3. Rule 1: the current in the upper \(R_1\) flows on through the upper \(R_F\): \(\dfrac{V_1 - V_-}{R_1} = \dfrac{V_- - V_{out}}{R_F}\).
4. Solving for the output: \(V_{out} = V_-\left(1 + \dfrac{R_F}{R_1}\right) - \dfrac{R_F}{R_1}V_1\).
5. Put \(V_- = V_2 R_F/(R_1 + R_F)\). The first term becomes \(V_2 R_F/R_1\), so \(V_{out} = \dfrac{R_F}{R_1}(V_2 - V_1)\).
:::

:::formula Difference amplifier
\[V_{out} = \frac{R_F}{R_1}(V_2 - V_1) = V_{\mathrm{diff}}\,\frac{R_F}{R_1}\]
\(V_2\) goes to the \(+\) side. The two \(R_1\) must be equal, and the two \(R_F\) equal.
:::

A signal that appears on **both** inputs at once is called a **common-mode** voltage: mains hum picked up by two long wires is the classic case. A good difference amplifier removes it, because \(V_2 - V_1\) does not change. Real resistors have tolerances, so a little common-mode signal gets through.

:::eg A difference amplifier with \(R_1 = 10\,\mathrm{k\Omega}\) and \(R_F = 100\,\mathrm{k\Omega}\) has \(V_1 = 2.50\,\mathrm{V}\) and \(V_2 = 2.53\,\mathrm{V}\). Find the output.
\(V_{out} = (100/10) \times (2.53 - 2.50) = 0.30\,\mathrm{V}\). [M1] [A1]

**Check.** The 2.5 V that both inputs share has disappeared, and only the 30 mV difference has been amplified ten times.
:::

### Why matching matters

The rejection is only as good as the resistor matching. Suppose the lower feedback resistor is 1% high.

:::eg In the difference amplifier above, the resistor from \(V_+\) to 0 V is 101 kΩ instead of 100 kΩ. A 1.0 V hum appears on both inputs, and the wanted difference is 1.0 mV. Find the output due to each.
With both inputs at \(V_c\): \(V_+ = V_c \times 101/111\), and rules 1 and 2 give \(V_{out} = 11 V_+ - 10 V_c\). [M1]

\[V_{out} = V_c\left(11 \times \frac{101}{111} - 10\right) = 0.0090\,V_c\]
[A1]

The hum gives \(0.0090 \times 1.0 = 9.0\,\mathrm{mV}\) of output. The signal gives \(10 \times 1.0 = 10\,\mathrm{mV}\). [A1]

**Check and decide.** The hum is almost as big as the signal. The amplifier needs better matched resistors, or an integrated instrumentation amplifier, whose resistors are trimmed on the chip. 0.1% resistors would reduce the hum about ten times.
:::

## Bridges and instrumentation amplifiers

A strain gauge is a thin conductor glued to a part. When the part stretches, the gauge stretches and its resistance rises by a tiny fraction:

\[\frac{\Delta R}{R} = GF \times \varepsilon\]

where \(GF\) is the **gauge factor**, about 2 for metal foil, and \(\varepsilon\) the strain, as in [Stress, strain and safety factors](#eng.stress). A change of a tenth of an ohm in 120 Ω cannot be measured directly. A bridge turns it into a voltage.

:::def Wheatstone bridge
Two potential dividers connected across the same supply, with the output taken as the difference between their two midpoints.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 280 210" role="img" aria-label="Wheatstone bridge supplied by V s. Left column: two equal resistors R. Right column: a resistor R above a strain gauge of resistance R plus delta R. The midpoints of the two columns are the outputs V 1 on the left and V 2 on the right."><path class="ln thick" d="M60 26L220 26"/><text class="tl" x="232" y="30">V<tspan class="ts" dy="3">s</tspan></text><path class="ln thick" d="M60 188L220 188"/><text class="tl" x="232" y="192">0 V</text><path class="ln" d="M90 26L90 48"/><rect class="f2 s-ink sw1" x="84" y="48" width="12" height="32"/><path class="ln" d="M90 80L90 134"/><rect class="f2 s-ink sw1" x="84" y="134" width="12" height="32"/><path class="ln" d="M90 166L90 188"/><circle class="fi" cx="90" cy="26" r="2.8"/><circle class="fi" cx="90" cy="188" r="2.8"/><circle class="fi" cx="90" cy="106" r="2.8"/><path class="ln" d="M190 26L190 48"/><rect class="f2 s-ink sw1" x="184" y="48" width="12" height="32"/><path class="ln" d="M190 80L190 134"/><rect class="f2 s-ink sw1" x="184" y="134" width="12" height="32"/><path class="ln" d="M190 166L190 188"/><circle class="fi" cx="190" cy="26" r="2.8"/><circle class="fi" cx="190" cy="188" r="2.8"/><circle class="fi" cx="190" cy="106" r="2.8"/><path class="ln" d="M174 164L206 136" marker-end="url(#ahs)"/><text class="tl" x="76" y="68" text-anchor="end">R</text><text class="tl" x="76" y="154" text-anchor="end">R</text><text class="tl" x="204" y="68">R</text><text class="tl" x="212" y="154">gauge</text><path class="ln" d="M90 106L126 106"/><circle class="fp s-ink sw1" cx="130" cy="106" r="3"/><path class="ln" d="M190 106L156 106"/><circle class="fp s-ink sw1" cx="152" cy="106" r="3"/><text class="tl" x="130" y="96" text-anchor="middle">V<tspan class="ts" dy="3">1</tspan></text><text class="tl" x="152" y="96" text-anchor="middle">V<tspan class="ts" dy="3">2</tspan></text><text class="tl" x="216" y="172">R + ΔR</text></svg><figcaption>A quarter bridge. One arm is a strain gauge, and the output is the small difference between the two midpoint voltages.</figcaption></figure>
:::

With all four resistances equal, both midpoints are at \(V_s/2\) and the difference is zero. When the gauge's resistance rises, \(V_2\) rises. For small changes the **quarter bridge** gives:

:::formula Quarter bridge
\[V_2 - V_1 \approx \frac{V_s \, GF \, \varepsilon}{4}\]
with one active gauge. More gauges give more output.
:::

Where does the 4 come from? The right-hand midpoint is at \(V_s (R + \Delta R)/(2R + \Delta R)\). Subtract \(V_s/2\) and you get \(V_s\,\Delta R/(2(2R + \Delta R))\). Since \(\Delta R\) is tiny, the bottom is about \(4R\), leaving \(V_s \Delta R/(4R) = V_s\,GF\,\varepsilon/4\).

Gluing a second gauge on the other face of a bending beam, where the strain is equal and opposite, and putting it in the other arm of the same column doubles the output: a **half bridge**, \(V_s GF \varepsilon/2\). It also cancels changes of temperature, which stretch both gauges the same way. Four active gauges, a **full bridge**, give \(V_s GF \varepsilon\). Load cells in scales use full bridges.

:::eg A 120 Ω gauge with \(GF = 2.1\) is in a bridge with 5.0 V supply, and the strain is \(500 \times 10^{-6}\). Find the change of resistance and the bridge output, and the output of an amplifier of gain 200.
\(\Delta R = 120 \times 2.1 \times 500 \times 10^{-6} = 0.126\,\mathrm{\Omega}\). [B1]

\(V = 5.0 \times 2.1 \times 500 \times 10^{-6}/4 = 1.31\,\mathrm{mV}\). [M1] [A1]

Amplified: \(1.31\,\mathrm{mV} \times 200 = 0.26\,\mathrm{V}\). [A1]

**Check.** Exact dividers give \(5.0 \times (120.126/240.126 - 0.5) = 1.31\,\mathrm{mV}\), so the approximation is excellent. A 1.3 mV signal is small enough for hum and drift to swamp it.
:::

A single difference amplifier has a weakness. Its input resistance is only about \(R_1\), and a gain of 200 asks for a small \(R_1\), which then draws current from the bridge and spoils it. The cure is to add a buffer on each input, with gain.

:::def Instrumentation amplifier
A difference amplifier with a high-input-resistance buffering stage in front of each input, giving large gain, set by one resistor, and good rejection of common-mode signals.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 246" role="img" aria-label="Instrumentation amplifier. Input V 1 drives the plus input of op-amp A 1 and input V 2 drives the plus input of op-amp A 2. Their outputs are joined by a chain of resistors R, R G and R, and each minus input connects to one end of R G. A third op-amp A 3, wired as a difference amplifier with resistors R 2 and R 3, subtracts the two outputs."><path class="f1 s-ink sw1" d="M54 26L104 50 54 74Z"/><text class="tl" x="63" y="42" text-anchor="middle">+</text><text class="tl" x="63" y="66" text-anchor="middle">−</text><path class="f1 s-ink sw1" d="M54 166L104 190 54 214Z"/><text class="tl" x="63" y="182" text-anchor="middle">−</text><text class="tl" x="63" y="206" text-anchor="middle">+</text><path class="f1 s-ink sw1" d="M244 96L294 120 244 144Z"/><text class="tl" x="253" y="112" text-anchor="middle">−</text><text class="tl" x="253" y="136" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="22" cy="38" r="3"/><text class="tl" x="22" y="29" text-anchor="middle">V<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M26 38L54 38"/><circle class="fp s-ink sw1" cx="22" cy="202" r="3"/><text class="tl" x="22" y="222" text-anchor="middle">V<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M26 202L54 202M104 50L130 50M104 190L130 190"/><circle class="fi" cx="130" cy="50" r="2.8"/><circle class="fi" cx="130" cy="190" r="2.8"/><path class="ln" d="M130 50L130 61"/><rect class="f2 s-ink sw1" x="124" y="61" width="12" height="32"/><path class="ln" d="M130 93L130 104"/><rect class="f2 s-ink sw1" x="124" y="104" width="12" height="32"/><path class="ln" d="M130 136L130 147"/><rect class="f2 s-ink sw1" x="124" y="147" width="12" height="32"/><path class="ln" d="M130 179L130 190M54 62L44 62 44 104 130 104"/><circle class="fi" cx="130" cy="104" r="2.8"/><path class="ln" d="M54 178L44 178 44 136 130 136"/><circle class="fi" cx="130" cy="136" r="2.8"/><text class="tl" x="143" y="81">R</text><text class="tl" x="143" y="124">R<tspan class="ts" dy="3">G</tspan></text><text class="tl" x="143" y="167">R</text><path class="ln" d="M130 50L164 50"/><rect class="f2 s-ink sw1" x="164" y="44" width="32" height="12"/><path class="ln" d="M196 50L220 50 220 108 244 108"/><text class="tl" x="180" y="37" text-anchor="middle">R<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M130 190L164 190"/><rect class="f2 s-ink sw1" x="164" y="184" width="32" height="12"/><path class="ln" d="M196 190L220 190 220 132 244 132"/><text class="tl" x="180" y="210" text-anchor="middle">R<tspan class="ts" dy="3">2</tspan></text><circle class="fi" cx="220" cy="80" r="2.8"/><path class="ln" d="M220 80L244 80"/><rect class="f2 s-ink sw1" x="244" y="74" width="32" height="12"/><path class="ln" d="M276 80L312 80 312 120"/><text class="tl" x="260" y="67" text-anchor="middle">R<tspan class="ts" dy="3">3</tspan></text><circle class="fi" cx="220" cy="164" r="2.8"/><path class="ln" d="M220 164L244 164"/><rect class="f2 s-ink sw1" x="244" y="158" width="32" height="12"/><path class="ln" d="M276 164L300 164 300 183M291 183L309 183M294.5 187L305.5 187M298 191L302 191"/><text class="tl" x="260" y="186" text-anchor="middle">R<tspan class="ts" dy="3">3</tspan></text><circle class="fi" cx="312" cy="120" r="2.8"/><path class="ln" d="M294 120L325 120"/><circle class="fp s-ink sw1" cx="328" cy="120" r="3"/><text class="tl" x="324" y="140" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><text class="tl" x="80" y="20" text-anchor="middle">A1</text><text class="tl" x="80" y="232" text-anchor="middle">A2</text><text class="tl" x="266" y="124" text-anchor="middle">A3</text></svg><figcaption>Instrumentation amplifier. Two non-inverting amplifiers share one gain resistor \(R_G\), and a difference amplifier follows.</figcaption></figure>
:::

:::proof The first stage gain
1. Negative feedback in A1 and A2 puts their \(-\) inputs at \(V_1\) and \(V_2\) (rule 2).
2. So the voltage across \(R_G\) is \(V_2 - V_1\), and the current is \(I = (V_2 - V_1)/R_G\).
3. No current enters the inputs (rule 1), so \(I\) flows through both resistors \(R\) too.
4. The difference between the two outputs is \(I(R + R_G + R) = (V_2 - V_1)\left(1 + \dfrac{2R}{R_G}\right)\).
5. If \(V_1 = V_2\), \(I = 0\) and each output follows its input: common-mode signals pass with gain 1 while the difference is magnified.
:::

The second stage subtracts the two outputs with gain \(R_3/R_2\), removing the common part.

:::formula Instrumentation amplifier
\[G = \left(1 + \frac{2R}{R_G}\right)\frac{R_3}{R_2}\]
The inputs draw no current, so the bridge is not loaded.
:::

:::eg You need a gain of about 200 from an instrumentation amplifier with \(R = 100\,\mathrm{k\Omega}\) and all of \(R_2\), \(R_3\) equal to 10 kΩ. Choose \(R_G\) and give the output for a 1.31 mV input.
The second stage has gain 1, so \(1 + 200/R_G = 200\) with \(R_G\) in kΩ. [M1]

\(R_G = 200/199 = 1.005\,\mathrm{k\Omega}\). Choose E24 **1.0 kΩ**, giving \(G = 201\). [A1] [A1]

Output: \(1.31\,\mathrm{mV} \times 201 = 0.264\,\mathrm{V}\). [A1]

**Check.** The gain is 0.5% high, well inside the tolerance of the gauge and resistors.
:::

## Real op-amps: saturation, bandwidth and slew rate

### Saturation and clipping

:::def Saturation and clipping
The output cannot exceed the supply voltages. When the circuit asks for more, the output stays at the limit and the tops of the waveform are cut off: **clipping**.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Graph of voltage against time over two cycles. The small input sine has a 1.2 volt peak. A large dashed sine of 12 volts is the output asked for. The solid output follows it only up to plus or minus 9 volts and is flat beyond."><path class="ax" d="M30 98L334 98" marker-end="url(#ahs)"/><path class="ax" d="M30 186L30 12" marker-end="url(#ahs)"/><path class="ln-m thin dot" d="M30 156.5L326 156.5"/><text class="ts" x="25" y="160" text-anchor="end">−9</text><path class="ln-m thin dot" d="M30 39.5L326 39.5"/><text class="ts" x="25" y="43" text-anchor="end">+9</text><path class="ax" d="M27 176L30 176"/><text class="ts" x="25" y="180" text-anchor="end">−12</text><path class="ax" d="M27 20L30 20"/><text class="ts" x="25" y="24" text-anchor="end">+12</text><path class="ln-m thin dash" d="M30 98L34.1 84.5 38.2 71.3 42.3 59 46.4 47.9 50.5 38.2 54.6 30.5 58.7 24.7 62.8 21.2 66.9 20 71 21.2 75.1 24.7 79.2 30.5 83.3 38.2 87.4 47.9 91.5 59 95.6 71.3 99.7 84.5 103.8 98 107.9 111.5 112 124.7 116.1 137 120.2 148.1 124.3 157.8 128.4 165.5 132.5 171.3 136.6 174.8 140.7 176 144.8 174.8 148.9 171.3 153 165.5 157.1 157.8 161.2 148.1 165.3 137 169.4 124.7 173.5 111.5 177.6 98 181.7 84.5 185.8 71.3 189.9 59 194 47.9 198.1 38.2 202.2 30.5 206.3 24.7 210.4 21.2 214.5 20 218.6 21.2 222.7 24.7 226.8 30.5 230.9 38.2 235 47.9 239.1 59 243.2 71.3 247.3 84.5 251.4 98 255.5 111.5 259.6 124.7 263.7 137 267.8 148.1 271.9 157.8 276 165.5 280.1 171.3 284.2 174.8 288.3 176 292.4 174.8 296.5 171.3 300.6 165.5 304.7 157.8 308.8 148.1 312.9 137 317 124.7 321.1 111.5 325.2 98"/><path class="c2" d="M30 98L34.1 96.6 38.2 95.3 42.3 94.1 46.4 93 50.5 92 54.6 91.2 58.7 90.7 62.8 90.3 66.9 90.2 71 90.3 75.1 90.7 79.2 91.2 83.3 92 87.4 93 91.5 94.1 95.6 95.3 99.7 96.6 103.8 98 107.9 99.4 112 100.7 116.1 101.9 120.2 103 124.3 104 128.4 104.8 132.5 105.3 136.6 105.7 140.7 105.8 144.8 105.7 148.9 105.3 153 104.8 157.1 104 161.2 103 165.3 101.9 169.4 100.7 173.5 99.4 177.6 98 181.7 96.6 185.8 95.3 189.9 94.1 194 93 198.1 92 202.2 91.2 206.3 90.7 210.4 90.3 214.5 90.2 218.6 90.3 222.7 90.7 226.8 91.2 230.9 92 235 93 239.1 94.1 243.2 95.3 247.3 96.6 251.4 98 255.5 99.4 259.6 100.7 263.7 101.9 267.8 103 271.9 104 276 104.8 280.1 105.3 284.2 105.7 288.3 105.8 292.4 105.7 296.5 105.3 300.6 104.8 304.7 104 308.8 103 312.9 101.9 317 100.7 321.1 99.4 325.2 98"/><path class="c1 sw2" d="M30 98L34.1 84.5 38.2 71.3 42.3 59 46.4 47.9 50.5 39.5 54.6 39.5 58.7 39.5 62.8 39.5 66.9 39.5 71 39.5 75.1 39.5 79.2 39.5 83.3 39.5 87.4 47.9 91.5 59 95.6 71.3 99.7 84.5 103.8 98 107.9 111.5 112 124.7 116.1 137 120.2 148.1 124.3 156.5 128.4 156.5 132.5 156.5 136.6 156.5 140.7 156.5 144.8 156.5 148.9 156.5 153 156.5 157.1 156.5 161.2 148.1 165.3 137 169.4 124.7 173.5 111.5 177.6 98 181.7 84.5 185.8 71.3 189.9 59 194 47.9 198.1 39.5 202.2 39.5 206.3 39.5 210.4 39.5 214.5 39.5 218.6 39.5 222.7 39.5 226.8 39.5 230.9 39.5 235 47.9 239.1 59 243.2 71.3 247.3 84.5 251.4 98 255.5 111.5 259.6 124.7 263.7 137 267.8 148.1 271.9 156.5 276 156.5 280.1 156.5 284.2 156.5 288.3 156.5 292.4 156.5 296.5 156.5 300.6 156.5 304.7 156.5 308.8 148.1 312.9 137 317 124.7 321.1 111.5 325.2 98"/><text class="tl" x="36" y="14">V / V</text><text class="tl" x="334" y="192" text-anchor="end">time</text><text class="tl" x="80" y="22">asked for, dashed</text><text class="tl" x="176" y="176">output, solid</text><text class="tl" x="322" y="86" text-anchor="end">input</text></svg><figcaption>A gain of 10 on a 1.2 V peak input asks for 12 V peaks. With ±9 V supplies the output flattens at ±9 V.</figcaption></figure>
:::

In a clipped circuit the feedback can no longer make the inputs equal, so rule 2 fails. The largest input that avoids clipping is \(V_S/|G|\): here \(9/10 = 0.9\,\mathrm{V}\). Clipped audio sounds harsh, and a clipped sensor reading is simply wrong.

### Gain–bandwidth product

Real op-amps lose gain at high frequency. Once negative feedback fixes the gain, the circuit keeps that gain up to a limit called its **bandwidth**.

:::def Bandwidth
The range of frequencies over which the gain is at least \(1/\sqrt2\) (about 71%) of its low-frequency value.
:::

:::def Gain–bandwidth product (GBP)
The product of the gain and the bandwidth of an op-amp circuit, which is roughly constant for a given op-amp.
:::

:::formula Bandwidth from GBP
\[f_{\mathrm{bandwidth}} = \frac{\mathrm{GBP}}{G}\]
\(G\) is the size of the gain. For an inverting amplifier the exact divisor is \(1 + R_F/R_{in}\), which matters only at small gains.
:::

More gain means less bandwidth: you trade one for the other. A gain of 10 with a 1 MHz op-amp reaches 100 kHz; a gain of 1000 reaches only 1 kHz.

Why should the product be constant? The op-amp's own open-loop gain is huge only at very low frequency. Above about 10 Hz it falls steadily, halving each time the frequency doubles. A closed-loop gain can only be held while the open-loop gain is well above it. The two meet where \(G \times f = \mathrm{GBP}\).

The graph below gives gain in **dB** (decibels), a logarithmic scale in which every 20 dB is a factor of 10 in voltage gain, so 40 dB is a gain of 100: see "Decibels" below.

:::plot The open-loop gain of an op-amp with a GBP of 1 MHz, and a closed-loop gain of 40 dB (a factor of 100). They meet at 10 kHz, the bandwidth.
--f "100-10*log(1+10**(2*(x-1)))/log(10)+0*sqrt(5.2-x)" --f "40+0*sqrt(4-x)" --x 0 7 --y 0 120 --xstep 1 --ystep 20 --label "open loop" --label "closed loop" --legend tr --xlabel "log₁₀(frequency / Hz)" --ylabel "gain / dB" --pt "4,40,10 kHz@ne" --alt "Open-loop gain is 100 dB up to 10 Hz, then falls 20 dB per decade, heading for 0 dB at 1 MHz. A flat closed-loop gain of 40 dB meets it at 10 kHz."
:::

A related effect is the small **input offset voltage**: a few millivolts that the op-amp sees even when \(V_+ = V_-\). At a gain of 1000, a 2 mV offset appears as 2 V at the output. This is why high-gain circuits use low-offset op-amps, or block d.c. with a capacitor.

:::eg A preamplifier needs a gain of about 1000 and a bandwidth of at least 20 kHz, using op-amps with a GBP of 1 MHz. Show that one stage cannot do it and that two non-inverting stages of \(R_F = 30\,\mathrm{k\Omega}\), \(R_1 = 1.0\,\mathrm{k\Omega}\) can.
**One stage:** bandwidth \(= 1\,\mathrm{MHz}/961 \approx 1.0\,\mathrm{kHz}\), far too small. [B1]

**Two stages:** each has \(G = 1 + 30 = 31\), so \(31 \times 31 = 961\). [M1] [A1] Each has bandwidth \(10^6/31 = 32.3\,\mathrm{kHz}\). [A1]

**How the gain falls.** Above its bandwidth \(f_b\), a stage with low-frequency gain \(G\) gives only \(G/\sqrt{1 + (f/f_b)^2}\). This is a first-order response, explained under "RC filters" later in this chapter.

At 20 kHz each stage gives \(31/\sqrt{1 + (20/32.3)^2} = 26.3\), [M1] so together 694, which is 72% of 961. That is just inside the \(1/\sqrt2\) limit, so the bandwidth is at least 20 kHz. [A1]

**Check.** Two equal stages multiply their gains: \(G^2/(1 + (f/f_b)^2)\). This falls to \(G^2/\sqrt2\) when \(1 + (f/f_b)^2 = \sqrt2\), that is \(f = \sqrt{\sqrt2 - 1}\,f_b = 0.64f_b\), here 21 kHz. Two smaller gains beat one big gain.
:::

### Slew rate

Even with small gain and ample bandwidth, the output can only change so fast.

:::def Slew rate
The greatest rate at which an op-amp's output can change, usually quoted in volts per microsecond.
:::

A sine wave \(v = V_P \sin 2\pi f t\) changes fastest as it crosses zero, where \(\mathrm dv/\mathrm dt = 2\pi f V_P\).

:::formula Slew rate needed
\[\text{slew rate needed} = \frac{\Delta V}{\Delta t} = 2\pi f V_P\]
If the op-amp is slower than this, the output cannot keep up and a large, fast sine turns into a triangle.
:::

:::eg An output sine wave has 10 V peak at 20 kHz. Find the slew rate needed. An op-amp has 0.50 V per μs: find the highest frequency it can give at 10 V peak.
\(2\pi \times 20\,000 \times 10 = 1.26 \times 10^6\,\mathrm{V\,s^{-1}} = 1.26\,\mathrm{V\,\mu s^{-1}}\). [M1] [A1]

With 0.50 V per μs: \(f = \dfrac{0.50 \times 10^6}{2\pi \times 10} = 7.96\,\mathrm{kHz}\). [M1] [A1]

**Check.** At 20 kHz that op-amp could manage only about 4.0 V peak. Choose one with a slew rate of several V per μs for full-volume audio.
:::

### Try it

The circuit below has a gain of −10. First raise the input to 1.5 V and watch the output clip. Next set the input back to 0.5 V and raise the frequency to 100 kHz: watch the gain fall and the shape turn into a triangle. Untick the real effects one at a time to see which is responsible. Then switch to other circuits and check the gain against your formulas.

:::html
<div class="widget" data-w="eng-opamp" data-circuit="inverting" data-r1="10" data-rf="100" data-vin="0.5" data-f="1000" data-vs="9" data-gbp="1000000" data-sr="0.5"></div>
:::

You should have seen: clipping depends on the output voltage asked for; bandwidth makes the output smaller and late, but still a sine; slew limiting distorts the shape and depends on both size and frequency.

## The Schmitt trigger

A comparator watching a slowly changing, noisy voltage switches many times as the noise carries it back and forth across the reference. The cure is to move the reference when the output switches.

:::def Positive feedback
Returning part of the output to the non-inverting input, so that a change in the output pushes further in the same direction.
:::

:::def Hysteresis
The difference between the switching thresholds when the input is rising and when it is falling.
:::

:::def Schmitt trigger
A comparator with positive feedback, which has two thresholds and so ignores small fluctuations.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 280 196" role="img" aria-label="Inverting Schmitt trigger. V in connects to the minus input. The output is divided by R F and R 1 down to 0 volts, and the junction connects to the plus input."><path class="f1 s-ink sw1" d="M134 36L184 60 134 84Z"/><text class="tl" x="143" y="52" text-anchor="middle">−</text><text class="tl" x="143" y="76" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="24" cy="48" r="3"/><text class="tl" x="24" y="39" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M28 48L134 48"/><circle class="fi" cx="212" cy="60" r="2.8"/><path class="ln" d="M184 60L251 60"/><circle class="fp s-ink sw1" cx="254" cy="60" r="3"/><text class="tl" x="254" y="51" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M212 60L212 108 186 108"/><rect class="f2 s-ink sw1" x="154" y="102" width="32" height="12"/><text class="tl" x="170" y="96" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><path class="ln" d="M154 108L110 108M134 72L110 72 110 108"/><circle class="fi" cx="110" cy="108" r="2.8"/><path class="ln" d="M110 108L110 124"/><rect class="f2 s-ink sw1" x="104" y="124" width="12" height="32"/><text class="tl" x="96" y="144" text-anchor="end">R<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M110 156L110 177M101 177L119 177M104.5 181L115.5 181M108 185L112 185"/></svg><figcaption>An inverting Schmitt trigger. The + input takes a fraction of the output, so the switching point moves when the output switches.</figcaption></figure>
:::

Note the wires: the circuit looks like the non-inverting amplifier, but the signal and the feedback have swapped places. Here the feedback goes to \(V_+\), so the output is always at \(+V_S\) or \(-V_S\), and the two golden rules do **not** apply.

The \(+\) input sits at \(V_+ = \beta V_{out}\), where \(\beta = R_1/(R_1 + R_F)\).

- While the output is \(+V_S\), the threshold is \(+\beta V_S\). The output switches low when \(V_{in}\) rises above it.
- Once the output is \(-V_S\), the threshold has jumped to \(-\beta V_S\). The input must fall below this to switch back.

:::formula Schmitt thresholds
\[V_{UT} = +\beta V_S \qquad V_{LT} = -\beta V_S \qquad \beta = \frac{R_1}{R_1 + R_F}\]
The hysteresis width is \(V_{UT} - V_{LT} = 2\beta V_S\). Make it bigger than the peak-to-peak noise.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 210" role="img" aria-label="Output voltage against input voltage. With the input low the output is at plus V S. As the input rises the output stays there until the upper threshold V UT, then drops to minus V S. As the input falls it stays at minus V S until the lower threshold V LT, then rises back to plus V S."><path class="ax" d="M14 105L316 105" marker-end="url(#ahs)"/><path class="ax" d="M165 200L165 12" marker-end="url(#ahs)"/><path class="c1 sw2" d="M22.4 38.4L227 38.4M227 38.4L227 171.6M227 171.6L307.6 171.6M103 171.6L227 171.6M103 171.6L103 38.4"/><path class="c1 sw2" d="M47.2 29.4L84.4 29.4" marker-end="url(#ahs)"/><path class="c1 sw2" d="M236 68L236 93.9" marker-end="url(#ahs)"/><path class="c1 sw2" d="M282.8 180.6L245.6 180.6" marker-end="url(#ahs)"/><path class="c1 sw2" d="M94 142L94 116.1" marker-end="url(#ahs)"/><text class="tl" x="174" y="30">+V<tspan class="ts" dy="3">S</tspan></text><text class="tl" x="156" y="188" text-anchor="end">−V<tspan class="ts" dy="3">S</tspan></text><text class="tl" x="109" y="120">V<tspan class="ts" dy="3">LT</tspan></text><text class="tl" x="221" y="120" text-anchor="end">V<tspan class="ts" dy="3">UT</tspan></text><text class="tl" x="316" y="122" text-anchor="end">V<tspan class="ts" dy="3">in</tspan></text><text class="tl" x="174" y="14">V<tspan class="ts" dy="3">out</tspan></text></svg><figcaption>The transfer loop of the inverting Schmitt trigger. Follow the arrows: rising input switches at the upper threshold, falling input at the lower one.</figcaption></figure>
:::

:::eg Design a Schmitt trigger on ±9.0 V supplies with thresholds close to ±1.0 V.
\(\beta = 1.0/9.0\), so \(R_1/(R_1 + R_F) = 1/9\) and \(R_F/R_1 = 8\). [M1]

Choose \(R_1 = 10\,\mathrm{k\Omega}\), so \(R_F = 80\,\mathrm{k\Omega}\); the nearest E24 value is **82 kΩ**. [A1]

Thresholds: \(\pm 9.0 \times 10/92 = \pm 0.98\,\mathrm{V}\). [M1] [A1]

**Check.** The hysteresis width is 1.96 V, so noise of less than about 2 V peak to peak cannot make it switch back. Real outputs stop short of the supplies, which narrows the thresholds; check the data sheet.
:::

### The non-inverting Schmitt trigger

Sometimes the output should go **high** when the input goes high. Take the signal through \(R_1\) into \(V_+\), feed back through \(R_F\) from the output to the same point, and put \(V_-\) at 0 V. Now \(V_+\) is a divider between the input and the output:

\[V_+ = \frac{V_{in} R_F + V_{out} R_1}{R_1 + R_F}\]

The output switches when \(V_+\) crosses 0 V, that is when \(V_{in} = -V_{out} R_1/R_F\).

:::key Non-inverting Schmitt trigger
- Output low: it switches **high** when \(V_{in}\) rises above \(+V_S R_1/R_F\).
- Output high: it switches **low** when \(V_{in}\) falls below \(-V_S R_1/R_F\).

The input resistance is not infinite here: the source must supply the current through \(R_1\).
:::

:::eg Design check: a non-inverting Schmitt trigger on ±9.0 V has \(R_1 = 10\,\mathrm{k\Omega}\) and \(R_F = 82\,\mathrm{k\Omega}\). The input is a slow sine wave of 3.0 V peak. Find the thresholds and say what the output does.
\(V_S R_1/R_F = 9.0 \times 10/82 = 1.1\,\mathrm{V}\). [M1] [A1] So the thresholds are \(+1.1\) V and \(-1.1\) V.

As the input rises through \(+1.1\) V the output jumps to \(+9\) V. It stays there while the input falls, and jumps to \(-9\) V at \(-1.1\) V. The result is a square wave that lags the sine. [B1] [B1]

**Check.** The input must reach at least 1.1 V each way for any switching at all. A 0.8 V sine would leave the output stuck.
:::

Because a Schmitt trigger turns any slowly varying signal into a clean square wave, it is used to clean up sensor pulses, to debounce switches (remove the rapid on-off bounces of a switch's contacts), and to build oscillators (see [Digital electronics](#eng.digital)).

Try the widget in Schmitt mode, with noise added to the input. Count how often the output switches per cycle, then change the circuit to comparator and compare.

:::html
<div class="widget" data-w="eng-opamp" data-circuit="schmitt" data-r1="10" data-rf="82" data-vin="3" data-f="100" data-vs="9"></div>
:::

You should have seen the comparator switch several times at each crossing, and the Schmitt trigger switch cleanly once on the way up and once on the way down.

## Decibels

Gains in cascaded circuits multiply, and they range over many powers of ten. A logarithmic unit makes them add.

:::def Decibel (dB)
A logarithmic unit of the ratio of two powers: \(G = 10 \log_{10}(P_{out}/P_{in})\). For voltages across equal resistances, \(G = 20 \log_{10}(V_{out}/V_{in})\).
:::

The factor 20 appears because power is \(V^2/R\), and \(\log(V^2) = 2\log V\). Engineers use the voltage form for voltage gain even when the resistances differ, as a convention.

| Voltage ratio | dB | Power ratio | dB |
|---|---|---|---|
| 10 | +20 | 10 | +10 |
| 2 | +6 | 2 | +3 |
| \(1/\sqrt2 = 0.707\) | −3 | 0.5 | −3 |
| 0.1 | −20 | 0.1 | −10 |

So the bandwidth limit, \(1/\sqrt2\) of the voltage, is the same as half the power, or **−3 dB**.

:::eg Three stages of a system have voltage gains of +20 dB, −6 dB and +14 dB. Find the overall gain and the voltage ratio.
\(20 - 6 + 14 = 28\,\mathrm{dB}\). [M1] [A1]

Voltage ratio \(= 10^{28/20} = 25.1\). [M1] [A1]

**Check.** 20 dB is ×10 and 8 dB is about ×2.5, so ×25 is right. In power terms the same 28 dB would be a ratio of 631.
:::

A loss, or **attenuation**, is just a negative gain. In a communication link you add the gains and subtract the losses along the path.

:::eg A preamplifier of +40 dB drives a long cable that loses 6.0 dB, then an amplifier of +26 dB. The microphone gives 2.0 mV. Find the output.
Total: \(40 - 6 + 26 = 60\,\mathrm{dB}\). [M1] [A1]

A ratio of \(10^{60/20} = 1000\), so the output is \(1000 \times 2.0\,\mathrm{mV} = 2.0\,\mathrm{V}\). [M1] [A1]

**Check.** Each 20 dB is a factor of 10, so 60 dB is \(10^3\).
:::

Decibels also measure how well a difference amplifier rejects common-mode signals.

:::def Common-mode rejection ratio (CMRR)
The gain for the difference signal divided by the gain for the common-mode signal, usually in decibels. A larger value is better.
:::

A circuit with difference gain 200 and common-mode gain 0.010 has \(\mathrm{CMRR} = 20 \log_{10}(200/0.010) = 86\,\mathrm{dB}\).

## RC filters

:::def Filter
A circuit that passes some frequencies and reduces others.
:::

A **low-pass** filter passes low frequencies and cuts high ones, such as hiss. A **high-pass** filter does the opposite, and cuts d.c. offsets and rumble.

:::html
<figure class="fig small"><svg viewBox="0 0 340 140" role="img" aria-label="Two passive filters. Low-pass: resistor R in series from V in to the output, capacitor C from the output to 0 volts. High-pass: capacitor C in series from V in to the output, resistor R from the output to 0 volts."><text class="tl tb" x="85" y="14" text-anchor="middle">low-pass</text><text class="tl tb" x="255" y="14" text-anchor="middle">high-pass</text><circle class="fp s-ink sw1" cx="20" cy="56" r="3"/><text class="tl" x="20" y="47" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><circle class="fp s-ink sw1" cx="150" cy="56" r="3"/><text class="tl" x="150" y="47" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M24 56L54 56"/><rect class="f2 s-ink sw1" x="54" y="50" width="32" height="12"/><path class="ln" d="M86 56L147 56"/><text class="tl" x="70" y="44" text-anchor="middle">R</text><path class="ln" d="M110 56L110 83"/><path class="ln thick" d="M100 83L120 83M100 89L120 89"/><path class="ln" d="M110 89L110 112"/><text class="tl" x="126" y="90">C</text><circle class="fi" cx="110" cy="56" r="2.8"/><path class="ln" d="M110 112L110 119M101 119L119 119M104.5 123L115.5 123M108 127L112 127"/><circle class="fp s-ink sw1" cx="190" cy="56" r="3"/><text class="tl" x="190" y="47" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><circle class="fp s-ink sw1" cx="320" cy="56" r="3"/><text class="tl" x="320" y="47" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M194 56L237 56"/><path class="ln thick" d="M237 46L237 66M243 46L243 66"/><path class="ln" d="M243 56L317 56"/><text class="tl" x="240" y="40" text-anchor="middle">C</text><path class="ln" d="M280 56L280 70"/><rect class="f2 s-ink sw1" x="274" y="70" width="12" height="32"/><path class="ln" d="M280 102L280 112"/><text class="tl" x="294" y="90">R</text><circle class="fi" cx="280" cy="56" r="2.8"/><path class="ln" d="M280 112L280 119M271 119L289 119M274.5 123L285.5 123M278 127L282 127"/></svg><figcaption>First-order RC filters. The output is taken across the capacitor in the low-pass filter and across the resistor in the high-pass filter.</figcaption></figure>
:::

Each is a potential divider with a frequency-dependent part. Use the impedance of a capacitor, \(Z_C = 1/(j\omega C)\), from [AC circuits, power and three-phase](#eng.acpower).

:::proof The low-pass response
1. The divider gives \(\dfrac{V_{out}}{V_{in}} = \dfrac{Z_C}{R + Z_C}\).
2. With \(Z_C = 1/(j\omega C)\), this is \(\dfrac{1}{1 + j\omega RC}\).
3. Define the **break frequency** \(f_b = 1/(2\pi RC)\). Then \(\omega RC = 2\pi f RC = f/f_b\).
4. So \(\dfrac{V_{out}}{V_{in}} = \dfrac{1}{1 + j f/f_b}\), with size \(\dfrac{1}{\sqrt{1 + (f/f_b)^2}}\) and phase \(-\tan^{-1}(f/f_b)\).
5. For the high-pass, the output is across \(R\): \(\dfrac{V_{out}}{V_{in}} = \dfrac{R}{R + Z_C} = \dfrac{j f/f_b}{1 + j f/f_b}\), with size \(\dfrac{f/f_b}{\sqrt{1 + (f/f_b)^2}}\).
:::

:::def Break (corner) frequency, \(f_b\)
The frequency at which the gain of a first-order filter has fallen by 3 dB from its passband value (the passband is the range of frequencies passed almost unchanged): for an RC filter, \(f_b = 1/(2\pi RC)\).
:::

:::formula First-order RC filters
\[\text{low-pass: } \left|\frac{V_{out}}{V_{in}}\right| = \frac{1}{\sqrt{1 + (f/f_b)^2}}\]
\[\text{high-pass: } \left|\frac{V_{out}}{V_{in}}\right| = \frac{f/f_b}{\sqrt{1 + (f/f_b)^2}}\]
with \(f_b = 1/(2\pi RC)\). The phase at \(f_b\) is \(45^\circ\): lagging for low-pass, leading for high-pass.
:::

For a low-pass filter:

| \(f/f_b\) | Gain | Gain / dB | Phase |
|---|---|---|---|
| 0.1 | 0.995 | −0.04 | −6° |
| 1 | 0.707 | −3 | −45° |
| 10 | 0.100 | −20 | −84° |
| 100 | 0.010 | −40 | −89° |

Above \(f_b\) the gain falls by **20 dB for every tenfold rise in frequency** (a **decade**), about 6 dB per **octave** (doubling). A graph of gain in dB against a logarithmic frequency axis is a **Bode plot**.

On a **logarithmic axis** equal distances mean equal **ratios**: 10 Hz, 100 Hz and 1 kHz are equally spaced. Halfway between 100 Hz and 1 kHz is \(\sqrt{100 \times 1000} = 316\) Hz, not 550 Hz. This squeezes many decades onto one page and turns the response into two straight lines, the **asymptotes**: flat up to \(f_b\), then falling at 20 dB per decade.

:::steps
1. Find \(f_b\) and mark it on the frequency axis.
2. Draw the flat passband (0 dB for a passive filter, \(20\log_{10}(R_F/R_{in})\) for an active one).
3. From \(f_b\), draw the sloping line: 20 dB down for every decade.
4. Mark the true curve 3 dB below the corner at \(f_b\) and join it smoothly to both lines.
:::

:::plot The low-pass response of an RC filter: the exact curve and its two straight-line asymptotes, against the logarithm of frequency.
--f "-10*log(1+10**(2*x))/log(10)" --f "-10*(x+abs(x))" --x -2 2 --y -44 12 --xstep 1 --ystep 10 --label "exact" --label "asymptotes" --legend tr --xlabel "log₁₀ of f ÷ break frequency" --ylabel "gain / dB" --pt "0,-3,−3 dB at the break@sw" --alt "Gain in decibels against log frequency. Flat near 0 dB below the break frequency, 3 dB down at it, then falling 20 dB for each tenfold rise."
:::

A high-pass response is the mirror image: rising at 20 dB per decade up to \(f_b\), then flat.

:::eg A low-pass filter has \(R = 10\,\mathrm{k\Omega}\) and \(C = 10\,\mathrm{nF}\). Find \(f_b\), and the gain in dB and phase at 10 kHz.
\(f_b = 1/(2\pi \times 10^4 \times 10^{-8}) = 1.59\,\mathrm{kHz}\). [M1] [A1]

At 10 kHz: \(f/f_b = 6.28\), gain \(= 1/\sqrt{1 + 6.28^2} = 0.157\). [M1]

\(20 \log_{10}(0.157) = -16.1\,\mathrm{dB}\). [A1] Phase \(= -\tan^{-1} 6.28 = -81^\circ\). [A1]

**Check.** Using the asymptote: 10 kHz is 0.80 decades above 1.59 kHz, so about −16 dB. Good.
:::

:::eg A microphone channel has rumble and mains hum at 50 Hz. Design an RC high-pass filter with a break near 150 Hz using a 100 nF capacitor and an E24 resistor, and find the reduction at 50 Hz.
\(R = 1/(2\pi \times 150 \times 100 \times 10^{-9}) = 10.6\,\mathrm{k\Omega}\). [M1]

Choose E24 **11 kΩ**, giving \(f_b = 145\,\mathrm{Hz}\). [A1]

At 50 Hz: \(f/f_b = 0.346\), so gain \(= 0.346/\sqrt{1 + 0.346^2} = 0.327\), or \(-9.7\,\mathrm{dB}\). [M1] [A1]

**Check.** 50 Hz is cut to about a third, and speech above 500 Hz is nearly untouched (less than 0.4 dB of loss). One first-order stage is gentle; two stages cut twice as steeply.
:::

The load matters: a resistance connected to the output of a passive filter sits in parallel with \(C\) or \(R\) and changes \(f_b\). A follower between the filter and the next stage prevents this.

## Active filters

An **active filter** uses an op-amp, so it can also amplify and it does not load the next stage.

:::html
<figure class="fig small"><svg viewBox="0 0 310 275" role="img" aria-label="Two inverting amplifiers. Low-pass: a capacitor C is connected across the feedback resistor R F. High-pass: a capacitor C is in series with the input resistor R in."><text class="tl tb" x="155" y="14" text-anchor="middle">low-pass</text><path class="f1 s-ink sw1" d="M154 70L204 94 154 118Z"/><text class="tl" x="163" y="86" text-anchor="middle">−</text><text class="tl" x="163" y="110" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="20" cy="82" r="3"/><text class="tl" x="20" y="73" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="232" cy="94" r="2.8"/><path class="ln" d="M204 94L283 94"/><circle class="fp s-ink sw1" cx="286" cy="94" r="3"/><text class="tl" x="286" y="85" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M154 106L142 106 142 129M133 129L151 129M136.5 133L147.5 133M140 137L144 137M24 82L62 82"/><rect class="f2 s-ink sw1" x="62" y="76" width="32" height="12"/><path class="ln" d="M94 82L154 82"/><text class="tl" x="78" y="69" text-anchor="middle">R<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="122" cy="82" r="2.8"/><path class="ln" d="M122 82L122 37 174 37"/><rect class="f2 s-ink sw1" x="174" y="31" width="32" height="12"/><path class="ln" d="M206 37L232 37 232 94"/><circle class="fi" cx="122" cy="58" r="2.8"/><circle class="fi" cx="232" cy="58" r="2.8"/><path class="ln" d="M122 58L187 58"/><path class="ln thick" d="M187 48L187 68M193 48L193 68"/><path class="ln" d="M193 58L232 58"/><text class="tl" x="220" y="30" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><text class="tl" x="204" y="74" text-anchor="middle">C</text><text class="tl tb" x="155" y="152" text-anchor="middle">high-pass</text><path class="f1 s-ink sw1" d="M154 207L204 231 154 255Z"/><text class="tl" x="163" y="223" text-anchor="middle">−</text><text class="tl" x="163" y="247" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="20" cy="219" r="3"/><text class="tl" x="20" y="210" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="232" cy="231" r="2.8"/><path class="ln" d="M204 231L283 231"/><circle class="fp s-ink sw1" cx="286" cy="231" r="3"/><text class="tl" x="286" y="222" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M154 243L142 243 142 266M133 266L151 266M136.5 270L147.5 270M140 274L144 274M24 219L47 219"/><path class="ln thick" d="M47 209L47 229M53 209L53 229"/><path class="ln" d="M53 219L68 219"/><rect class="f2 s-ink sw1" x="68" y="213" width="32" height="12"/><path class="ln" d="M100 219L154 219"/><text class="tl" x="50" y="203" text-anchor="middle">C</text><text class="tl" x="84" y="206" text-anchor="middle">R<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="122" cy="219" r="2.8"/><path class="ln" d="M122 219L122 181 174 181"/><rect class="f2 s-ink sw1" x="174" y="175" width="32" height="12"/><path class="ln" d="M206 181L232 181 232 231"/><text class="tl" x="190" y="169" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text></svg><figcaption>First-order active filters. A capacitor across \(R_F\) makes a low-pass filter; a capacitor in series with \(R_{in}\) makes a high-pass filter.</figcaption></figure>
:::

In the low-pass circuit, the capacitor is in parallel with \(R_F\). At low frequency it passes almost no current, so the gain is \(-R_F/R_{in}\). At high frequency it shorts \(R_F\), and the gain falls.

The inverting rule still holds with impedances in place of resistances. For the low-pass, \(Z_F\) is \(R_F\) in parallel with \(C\), so \(G = -\dfrac{Z_F}{R_{in}} = -\dfrac{R_F/R_{in}}{1 + j\omega R_F C}\). For the high-pass, the input impedance is \(R_{in} + 1/(j\omega C)\), so \(G = -\dfrac{R_F}{R_{in}} \times \dfrac{j\omega R_{in}C}{1 + j\omega R_{in}C}\).

:::formula First-order active filters
\[\text{low-pass: } |G| = \frac{R_F/R_{in}}{\sqrt{1 + (f/f_b)^2}}, \qquad f_b = \frac{1}{2\pi R_F C}\]
\[\text{high-pass: } |G| = \frac{R_F}{R_{in}} \times \frac{f/f_b}{\sqrt{1 + (f/f_b)^2}}, \qquad f_b = \frac{1}{2\pi R_{in} C}\]
Note which resistor sets \(f_b\): the one that works with the capacitor.
:::

:::eg A telephone circuit needs a low-pass filter with gain −10 and a break at about 3.4 kHz. Using \(R_{in} = 4.7\,\mathrm{k\Omega}\), choose \(R_F\) and \(C\).
\(R_F = 10 \times 4.7 = 47\,\mathrm{k\Omega}\). [B1]

\(C = 1/(2\pi \times 47\,000 \times 3400) = 996\,\mathrm{pF}\). [M1]

Choose **1.0 nF**, giving \(f_b = 3.39\,\mathrm{kHz}\). [A1]

**Check.** The break is within 1% of the target. Put a high-pass stage of break 300 Hz in front and you have the classic telephone band of 300 Hz to 3.4 kHz.
:::

A passive RC filter followed by a non-inverting amplifier does the same job with the signal the right way up: the amplifier's huge input resistance leaves the RC network unloaded.

Two active stages in a row make a **band-pass filter**: a high-pass to remove the bottom and a low-pass to remove the top. Their gains multiply, or their decibels add.

:::eg A speech filter uses a high-pass stage (gain −1, \(R_{in} = 10\,\mathrm{k\Omega}\), \(C = 56\,\mathrm{nF}\)) followed by the low-pass stage above. Find the high-pass break, and the overall gain in dB at 1.0 kHz and at 100 Hz.
\(f_b = 1/(2\pi \times 10\,000 \times 56 \times 10^{-9}) = 284\,\mathrm{Hz}\). [M1] [A1]

At 1.0 kHz: the high-pass factor is \(3.52/\sqrt{1 + 3.52^2} = 0.962\), the low-pass \(10/\sqrt{1 + 0.295^2} = 9.59\). [M1]

Product \(= 9.23\), or \(19.3\,\mathrm{dB}\). [A1]

At 100 Hz: high-pass \(0.352/\sqrt{1 + 0.352^2} = 0.332\), low-pass 10.0. Product \(3.32\), or \(10.4\,\mathrm{dB}\). [M1] [A1]

**Check.** The two inversions cancel, so the output is the right way up. At 100 Hz the signal is about 9 dB below mid-band, because 100 Hz is about a third of the high-pass break, and there a first-order stage passes about a third of the voltage.
:::

## Tone controls and the audio system

A simple audio system is a chain of blocks, and you have already met most of the circuits in it.

:::html
<figure class="fig small"><svg viewBox="0 0 320 300" role="img" aria-label="A chain from top to bottom: two sources, a microphone and a music player, each with its own preamplifier; both feed a mixer, then tone controls, then a power amplifier, then a loudspeaker."><text class="tl" x="56" y="16" text-anchor="middle">microphone</text><text class="tl" x="176" y="16" text-anchor="middle">music player</text><path class="ln" d="M56 22L56 38" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="4" y="38" width="104" height="30"/><text class="tl" x="56" y="57.5" text-anchor="middle">preamplifier</text><path class="ln" d="M56 68L56 80"/><path class="ln" d="M176 22L176 38" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="124" y="38" width="104" height="30"/><text class="tl" x="176" y="57.5" text-anchor="middle">preamplifier</text><path class="ln" d="M176 68L176 80"/><path class="ln" d="M56 80L176 80"/><path class="ln" d="M116 80L116 96" marker-end="url(#ahs)"/><circle class="fi" cx="116" cy="80" r="2.8"/><rect class="f2 s-ink sw1" x="56" y="96" width="120" height="30"/><text class="tl" x="116" y="115.5" text-anchor="middle">mixer</text><text class="ts" x="186" y="115">adds the channels</text><path class="ln" d="M116 126L116 148" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="56" y="148" width="120" height="30"/><text class="tl" x="116" y="167.5" text-anchor="middle">tone controls</text><text class="ts" x="186" y="167">boost or cut</text><path class="ln" d="M116 178L116 200" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="56" y="200" width="120" height="30"/><text class="tl" x="116" y="219.5" text-anchor="middle">power amplifier</text><text class="ts" x="186" y="219">supplies current</text><path class="ln" d="M116 230L116 252" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="56" y="252" width="120" height="30"/><text class="tl" x="116" y="271.5" text-anchor="middle">loudspeaker</text><text class="ts" x="186" y="271">makes the sound</text></svg><figcaption>The blocks of a simple audio system. Each source has its own preamplifier; the mixer adds them before the sound is shaped and given power.</figcaption></figure>
:::

A **preamplifier** raises each source's small voltage, often in more than one stage to keep the bandwidth wide. The **mixer** is the summing amplifier. The **power amplifier** supplies the loudspeaker's current, as in the output stages of [Diodes, transistors and power supplies](#eng.electronics).

:::def Tone control
A filter that raises (boosts) or lowers (cuts) the low frequencies, the bass, or the high frequencies, the treble, and leaves the others at a steady gain.
:::

Each of the four is an inverting amplifier with one capacitor. Away from the capacitor's action it has a **flat** gain of \(R_F/R_{in}\). You already have two of them: the low-pass filter above is a **treble cut**, and the high-pass filter is a **bass cut**. Putting the capacitor in the other two places gives the boosts.

| Control | Where C goes | Below \(f_b\) | Above \(f_b\) |
|---|---|---|---|
| bass cut | in series with \(R_{in}\) | falls | flat |
| treble cut | across \(R_F\) | flat | falls |
| bass boost | in series with \(R_F\) | rises | flat |
| treble boost | across \(R_{in}\) | flat | rises |

In all four, \(f_b = 1/(2\pi RC)\), with \(R\) the resistor that shares the capacitor's place.

:::html
<figure class="fig small"><svg viewBox="0 0 310 280" role="img" aria-label="Two inverting op-amp circuits. Bass boost: resistor R in to the minus input, and feedback made of resistor R F in series with a capacitor C. Treble boost: capacitor C in parallel with the input resistor R in, and feedback resistor R F."><text class="tl tb" x="155" y="14" text-anchor="middle">bass boost</text><path class="f1 s-ink sw1" d="M154 66L204 90 154 114Z"/><text class="tl" x="163" y="82" text-anchor="middle">−</text><text class="tl" x="163" y="106" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="20" cy="78" r="3"/><text class="tl" x="20" y="69" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M23 78L62 78"/><rect class="f2 s-ink sw1" x="62" y="72" width="32" height="12"/><path class="ln" d="M94 78L154 78"/><text class="tl" x="78" y="65" text-anchor="middle">R<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="122" cy="78" r="2.8"/><path class="ln" d="M122 78L122 40 137 40"/><rect class="f2 s-ink sw1" x="137" y="34" width="32" height="12"/><path class="ln" d="M169 40L199 40"/><path class="ln thick" d="M199 30L199 50"/><path class="ln thick" d="M205 30L205 50"/><path class="ln" d="M205 40L232 40 232 90"/><text class="tl" x="153" y="28" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><text class="tl" x="202" y="22" text-anchor="middle">C</text><path class="ln" d="M204 90L283 90"/><circle class="fi" cx="232" cy="90" r="2.8"/><circle class="fp s-ink sw1" cx="286" cy="90" r="3"/><text class="tl" x="286" y="81" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M154 102L142 102 142 114"/><path class="ln" d="M142 114L142 121"/><path class="ln" d="M133 121L151 121"/><path class="ln" d="M136.5 125L147.5 125"/><path class="ln" d="M140 129L144 129"/><text class="tl tb" x="155" y="150" text-anchor="middle">treble boost</text><path class="f1 s-ink sw1" d="M154 208L204 232 154 256Z"/><text class="tl" x="163" y="224" text-anchor="middle">−</text><text class="tl" x="163" y="248" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="20" cy="220" r="3"/><text class="tl" x="20" y="211" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M23 220L62 220"/><rect class="f2 s-ink sw1" x="62" y="214" width="32" height="12"/><path class="ln" d="M94 220L154 220"/><text class="tl" x="78" y="240" text-anchor="middle">R<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="45" cy="220" r="2.8"/><circle class="fi" cx="112" cy="220" r="2.8"/><path class="ln" d="M45 220L45 190 75 190"/><path class="ln thick" d="M75 180L75 200"/><path class="ln thick" d="M81 180L81 200"/><path class="ln" d="M81 190L112 190 112 220"/><text class="tl" x="78" y="172" text-anchor="middle">C</text><circle class="fi" cx="134" cy="220" r="2.8"/><path class="ln" d="M134 220L134 180 160 180"/><rect class="f2 s-ink sw1" x="160" y="174" width="32" height="12"/><path class="ln" d="M192 180L232 180 232 232"/><text class="tl" x="176" y="168" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><path class="ln" d="M204 232L283 232"/><circle class="fi" cx="232" cy="232" r="2.8"/><circle class="fp s-ink sw1" cx="286" cy="232" r="3"/><text class="tl" x="286" y="223" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M154 244L142 244 142 256"/><path class="ln" d="M142 256L142 263"/><path class="ln" d="M133 263L151 263"/><path class="ln" d="M136.5 267L147.5 267"/><path class="ln" d="M140 271L144 271"/></svg><figcaption>Two tone controls. A capacitor in series with \(R_F\) boosts the bass; a capacitor across \(R_{in}\) boosts the treble.</figcaption></figure>
:::

:::proof The two boost responses
**Bass boost.** The feedback impedance is \(Z_F = R_F + 1/(j\omega C)\). So \(G = -\dfrac{Z_F}{R_{in}} = -\dfrac{R_F}{R_{in}}\left(1 + \dfrac{1}{j\omega R_FC}\right)\).

With \(f_b = 1/(2\pi R_FC)\) the bracket is \(1 - j f_b/f\), of size \(\sqrt{1 + (f_b/f)^2}\).

**Treble boost.** \(R_{in}\) and C are in parallel, so \(1/Z_{in} = 1/R_{in} + j\omega C\). So \(G = -\dfrac{R_F}{Z_{in}} = -\dfrac{R_F}{R_{in}}(1 + j\omega R_{in}C)\).

With \(f_b = 1/(2\pi R_{in}C)\) the bracket is \(1 + j f/f_b\), of size \(\sqrt{1 + (f/f_b)^2}\).
:::

:::formula Tone control boosts
\[\text{bass boost: } |G| = \frac{R_F}{R_{in}}\sqrt{1 + (f_b/f)^2}, \qquad f_b = \frac{1}{2\pi R_F C}\]
\[\text{treble boost: } |G| = \frac{R_F}{R_{in}}\sqrt{1 + (f/f_b)^2}, \qquad f_b = \frac{1}{2\pi R_{in} C}\]
The two cuts are the active low-pass and high-pass filters.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 244" role="img" aria-label="Gain in decibels, measured from the flat value, against frequency on a logarithmic scale. Bass boost rises as frequency falls below the break frequency and treble boost rises above it. Bass cut falls below the break frequency and treble cut falls above it. At the break frequency each is 3 decibels from flat."><path class="ax" d="M36 224L330 224"/><path class="ax" d="M36 8L36 224"/><path class="ln-m thin dash" d="M36 118L330 118"/><path class="ln-m thin dash" d="M176 14L176 224"/><path class="ax" d="M32 34L36 34"/><text class="ts" x="30" y="38" text-anchor="end">+20</text><path class="ax" d="M32 118L36 118"/><text class="ts" x="30" y="122" text-anchor="end">0</text><path class="ax" d="M32 202L36 202"/><text class="ts" x="30" y="206" text-anchor="end">−20</text><path class="c1 sw2" d="M68 17C77 26 86 34 95 42 104 50 113 59 122 67 131 74 140 82 149 89 158 95 167 101 176 105 185 110 194 112 203 114 212 116 221 116 230 117 239 117 248 118 257 118 266 118 275 118 284 118 293 118 302 118 311 118"/><path class="c1 sw2" d="M41 118C50 118 59 118 68 118 77 118 86 118 95 118 104 118 113 117 122 117 131 116 140 116 149 114 158 112 167 110 176 105 185 101 194 95 203 89 212 82 221 74 230 67 239 59 248 50 257 42 266 34 275 26 284 17"/><path class="c2 sw2 dash" d="M68 219C77 210 86 202 95 194 104 186 113 177 122 169 131 162 140 154 149 147 158 141 167 135 176 131 185 126 194 124 203 122 212 120 221 120 230 119 239 119 248 118 257 118 266 118 275 118 284 118 293 118 302 118 311 118"/><path class="c2 sw2 dash" d="M41 118C50 118 59 118 68 118 77 118 86 118 95 118 104 118 113 119 122 119 131 120 140 120 149 122 158 124 167 126 176 131 185 135 194 141 203 147 212 154 221 162 230 169 239 177 248 186 257 194 266 202 275 210 284 219"/><text class="tl" x="92" y="24">bass boost</text><text class="tl" x="260" y="24" text-anchor="end">treble boost</text><text class="tl" x="96" y="214">bass cut</text><text class="tl" x="256" y="214" text-anchor="end">treble cut</text><path class="ax" d="M86 224L86 228"/><text class="ts" x="86" y="238" text-anchor="middle">0.1</text><path class="ax" d="M176 224L176 228"/><text class="ts" x="176" y="238" text-anchor="middle">1</text><path class="ax" d="M266 224L266 228"/><text class="ts" x="266" y="238" text-anchor="middle">10</text><text class="ts" x="332" y="238" text-anchor="end">f / f<tspan class="ts" dy="3">b</tspan></text><text class="ts" x="40" y="14">dB</text></svg><figcaption>The four tone controls, each compared with its flat gain. Every one is 3 dB away from flat at its break frequency.</figcaption></figure>
:::

An ideal boost would rise without limit. A real one must be stopped. In the bass boost the capacitor also blocks all d.c. feedback, so the output would drift to a supply rail: a large resistor across C gives d.c. a path and sets the greatest bass gain. In the treble boost a small resistor in series with C sets the greatest treble gain.

:::eg Design a bass boost with a flat gain of −2 and \(R_{in} = 10\,\mathrm{k\Omega}\), with the boost starting at about 200 Hz. Find the gain at 50 Hz, and the greatest gain with 200 kΩ across the capacitor. [5 marks]
**Resistor.** \(R_F = 2 \times 10 = 20\,\mathrm{k\Omega}\), an E24 value. [B1]

**Capacitor.** \(C = 1/(2\pi \times 20\,000 \times 200) = 40\,\mathrm{nF}\). [M1] Choose **39 nF**, giving \(f_b = 204\,\mathrm{Hz}\). [A1]

**At 50 Hz.** \(|G| = 2\sqrt{1 + (204/50)^2} = 8.4\), which is 18.5 dB against 6 dB in the flat part. [A1]

**Limit.** At very low frequency C passes nothing and the feedback is \(20 + 200 = 220\,\mathrm{k\Omega}\), a gain of 22. [B1]

**Check.** The 200 kΩ is large compared with the capacitor's reactance at 50 Hz, \(82\,\mathrm{k\Omega}\), so it hardly changes the figure there. It matters below about 20 Hz.
:::

## Band-pass filters with inductors

To pick one frequency from many, as a radio does, use a resonant circuit.

:::def Quality factor, \(Q\)
For a band-pass circuit, \(Q = f_0/\text{bandwidth}\): the sharpness of the resonance.
:::

A parallel LC circuit has a very high impedance at its resonant frequency \(f_0\), where the currents in \(L\) and \(C\) cancel. Real coils have a resistance \(r_L\), which limits the peak.

:::formula Parallel resonant circuit
\[f_0 = \frac{1}{2\pi\sqrt{LC}} \qquad R_D = \frac{L}{r_L C} \qquad Q = \frac{f_0}{\text{bandwidth}} = \frac{2\pi f_0 L}{r_L}\]
\(R_D\) is the **dynamic resistance**: the impedance of the circuit at resonance. The bandwidth is measured between the two points 3 dB below the peak. It is large because the coil's current and the capacitor's current nearly cancel, so only the small current that feeds the coil's losses flows in from outside. For a high-\(Q\) circuit \(R_D = Q^2 r_L\).
:::

Put the parallel LC in the feedback of an inverting amplifier and the gain is large only near \(f_0\).

:::html
<figure class="fig small"><svg viewBox="0 0 310 170" role="img" aria-label="Inverting amplifier with input resistor R in. The feedback from output to minus input is a capacitor C in parallel with a branch containing an inductor L in series with its resistance r L. The plus input is at 0 volts."><path class="f1 s-ink sw1" d="M154 92L204 116 154 140Z"/><text class="tl" x="163" y="108" text-anchor="middle">−</text><text class="tl" x="163" y="132" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="20" cy="104" r="3"/><text class="tl" x="20" y="95" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M24 104L62 104"/><rect class="f2 s-ink sw1" x="62" y="98" width="32" height="12"/><path class="ln" d="M94 104L154 104"/><text class="tl" x="78" y="91" text-anchor="middle">R<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="232" cy="116" r="2.8"/><path class="ln" d="M204 116L283 116"/><circle class="fp s-ink sw1" cx="286" cy="116" r="3"/><text class="tl" x="286" y="107" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M154 128L142 128 142 151M133 151L151 151M136.5 155L147.5 155M140 159L144 159"/><circle class="fi" cx="122" cy="104" r="2.8"/><path class="ln" d="M122 104L122 26 174 26"/><path class="ln thick" d="M174 16L174 36M180 16L180 36"/><path class="ln" d="M180 26L232 26 232 116"/><circle class="fi" cx="122" cy="62" r="2.8"/><path class="ln" d="M122 62L133 62"/><rect class="f2 s-ink sw1" x="133" y="56" width="32" height="12"/><path class="ln" d="M165 62L174 62"/><path class="ln sw2" d="M174 62a4.5 4.5 0 0 1 9 0a4.5 4.5 0 0 1 9 0a4.5 4.5 0 0 1 9 0a4.5 4.5 0 0 1 9 0"/><path class="ln" d="M210 62L232 62"/><circle class="fi" cx="232" cy="62" r="2.8"/><text class="tl" x="177" y="11" text-anchor="middle">C</text><text class="tl" x="149" y="80" text-anchor="middle">r<tspan class="ts" dy="3">L</tspan></text><text class="tl" x="192" y="80" text-anchor="middle">L</text></svg><figcaption>A tuned amplifier. The feedback is a parallel LC circuit; \(r_L\) is the resistance of the coil's wire.</figcaption></figure>
:::

:::eg A coil has \(L = 1.0\,\mathrm{mH}\) and \(r_L = 5.0\,\mathrm{\Omega}\), and is in parallel with 100 nF, in the circuit above with \(R_{in} = 100\,\mathrm{\Omega}\). Find \(f_0\), \(R_D\), \(Q\), the bandwidth and the gain at resonance.
\(f_0 = 1/(2\pi\sqrt{1.0 \times 10^{-3} \times 100 \times 10^{-9}}) = 15.9\,\mathrm{kHz}\). [M1] [A1]

\(R_D = 1.0 \times 10^{-3}/(5.0 \times 100 \times 10^{-9}) = 2.0\,\mathrm{k\Omega}\). [A1]

\(Q = 2\pi \times 15\,915 \times 1.0 \times 10^{-3}/5.0 = 20\). [M1] [A1]

Bandwidth \(= f_0/Q = 796\,\mathrm{Hz}\). [A1]

At resonance the gain size is \(R_D/R_{in} = 20\), or 26 dB. [B1]

**Check.** \(Q = (1/r_L)\sqrt{L/C} = (1/5.0) \times 100 = 20\), as before. Halving the coil's resistance would double \(Q\) and halve the bandwidth.
:::

:::plot The gain of the tuned amplifier of the last example, Q = 20. The dashed line is 0.707 of the peak, 3 dB down, and the curve is above it over about 0.8 kHz.
--f "20/sqrt(1+400*(x/15.9155-15.9155/x)**2)" --x 0 26 --y 0 26 --xstep 5 --ystep 5 --hline 14.14 --label "gain" --legend tr --xlabel "frequency / kHz" --ylabel "gain" --alt "Gain against frequency. A sharp peak of 20 at 15.9 kHz, falling to 14 at about 15.5 and 16.3 kHz."
:::

:::story The idea on the ferry
In August 1927, Harold Black, an engineer working on long-distance telephony, was on the Lackawanna ferry to work in New York. Amplifiers along a telephone line added distortion, and each one added more. He saw that feeding part of the output back to **oppose** the input would give up some gain but cut the distortion. He sketched the idea and its equations on a page of The New York Times. He applied for a patent in August 1928, and it was granted in December 1937. Every negative-feedback circuit in this chapter is that idea.
:::

:::board
Eduqas Electronics prints the gain formulas of the inverting, non-inverting, summing, difference and follower circuits in its Data Booklet. The marks are for choosing the right one, working with E24 values and checking saturation, bandwidth and slew rate.
:::

:::exam Working an op-amp question
- Say which configuration it is. Is the feedback to the \(-\) input (amplifier) or to \(+\) (Schmitt), or none (comparator)?
- Write the gain formula, then the value with its sign.
- Check the output against the supplies. A calculated output beyond them is wrong: the output saturates.
- For a high-frequency question, check bandwidth \(= \mathrm{GBP}/G\) **and** slew rate \(= 2\pi fV_P\).
- In dB, use 20 for voltages and 10 for powers.
:::

:::eg Spot the error: a non-inverting amplifier has \(R_F = 91\,\mathrm{k\Omega}\), \(R_1 = 10\,\mathrm{k\Omega}\) and ±9 V supplies. Find the output for an input of 1.2 V.
A student wrote this answer.

Line 1: \(G = R_F/R_1 = 9.1\)

Line 2: \(V_{out} = 9.1 \times 1.2 = 10.9\,\mathrm{V}\)

**Line 1 is wrong: for a non-inverting amplifier the gain is \(1 + R_F/R_1\).** The formula is wrong [M0], so the gain earns [A0]. Line 2 then quotes a voltage beyond the supply, which is impossible [B0].

Correct working: \(G = 1 + 91/10 = 10.1\) [M1] [A1]

The circuit asks for \(10.1 \times 1.2 = 12.1\,\mathrm{V}\) [M1]

This exceeds the supply, so \(V_{out} = +9\,\mathrm{V}\) (saturated) [A1]

Check: an output can never exceed \(V_S\). Any answer that does is a warning to look again.
:::

## Practice

:::try Practice
Q: An inverting amplifier has \(R_{in} = 2.2\,\mathrm{k\Omega}\) and \(R_F = 33\,\mathrm{k\Omega}\) on ±12 V. Find the output for \(V_{in} = -0.40\,\mathrm{V}\).
A: \(G = -15\), so \(V_{out} = +6.0\,\mathrm{V}\), inside the supplies.
Q: A non-inverting amplifier has \(R_F = 47\,\mathrm{k\Omega}\) and \(R_1 = 4.7\,\mathrm{k\Omega}\). Find the gain and the output for 0.30 V.
A: \(G = 1 + 47/4.7 = 11\), so \(V_{out} = 3.3\,\mathrm{V}\).
Q: A summing amplifier has \(R_F = 22\,\mathrm{k\Omega}\) and inputs of 2.0 V through 10 kΩ and 1.5 V through 20 kΩ. Find the output.
A: \(V_{out} = -22 \times (2.0/10 + 1.5/20) = -6.05\,\mathrm{V}\).
Q: A comparator on ±12 V has 3.0 V on \(V_+\). Find the output when \(V_-\) is 2.6 V and when it is 3.4 V.
A: 2.6 V: \(V_+ > V_-\), so \(+12\) V. 3.4 V: \(V_+ < V_-\), so \(-12\) V.
Q: A difference amplifier with \(R_1 = 4.7\,\mathrm{k\Omega}\) and \(R_F = 47\,\mathrm{k\Omega}\) has \(V_2 = 1.20\,\mathrm{V}\) and \(V_1 = 1.05\,\mathrm{V}\). Find the output.
A: \(V_{out} = 10 \times (1.20 - 1.05) = 1.5\,\mathrm{V}\).
Q: An op-amp has a GBP of 3.0 MHz. Find the bandwidth at a gain of 100, and the largest gain that keeps a 100 kHz bandwidth.
A: \(3.0 \times 10^6/100 = 30\,\mathrm{kHz}\). Largest gain \(= 3.0 \times 10^6/10^5 = 30\).
Q: An op-amp has a slew rate of 13 V per μs. Find the highest frequency of an 8.0 V peak sine wave it can follow.
A: \(f = 13 \times 10^6/(2\pi \times 8.0) = 259\,\mathrm{kHz}\).
Q: A power amplifier takes 2.0 mW in and delivers 1.5 W. Express the gain in dB.
A: \(10 \log_{10}(1.5/0.002) = 10 \log_{10} 750 = 28.8\,\mathrm{dB}\).
Q: A non-inverting Schmitt trigger on ±12 V has \(R_1 = 5.6\,\mathrm{k\Omega}\) and \(R_F = 56\,\mathrm{k\Omega}\). Find the thresholds.
A: \(\pm 12 \times 5.6/56 = \pm 1.2\,\mathrm{V}\): high above +1.2 V, low below −1.2 V.
Q: A high-pass filter has \(f_b = 800\,\mathrm{Hz}\). Find its gain in dB at 80 Hz, and at 8.0 kHz.
A: At 80 Hz, a decade below, about −20 dB (exactly \(0.1/\sqrt{1.01} = 0.0995\), −20.0 dB). At 8.0 kHz, a decade above, \(10/\sqrt{101} = 0.995\), about 0 dB (−0.04 dB).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State three properties of an ideal op-amp.
A: Any three, one mark each: infinite open-loop gain [B1]; infinite input resistance, so no input current [B1]; zero output resistance [B1] (infinite bandwidth, infinite slew rate or zero output when the inputs are equal also score).
Q: [4 marks] ★ Design an inverting amplifier with a gain of −20 and an input resistance of at least 10 kΩ, using E24 values, and give its output for +0.15 V.
A: Choose \(R_{in} = 10\,\mathrm{k\Omega}\) [B1] and \(R_F = 20 \times 10 = 200\,\mathrm{k\Omega}\) [M1], both E24 [A1]. \(V_{out} = -20 \times 0.15 = -3.0\,\mathrm{V}\) [B1].
Q: [6 marks] ★★ A Schmitt trigger on ±12 V has \(R_1 = 4.7\,\mathrm{k\Omega}\) and \(R_F = 47\,\mathrm{k\Omega}\). (a) Find the thresholds. (b) State the hysteresis width. (c) Explain whether noise of 1.5 V peak to peak causes repeated switching.
H: Find the fraction of the output fed back first.
A: (a) \(\beta = 4.7/51.7\) [M1] \(= 0.0909\), so thresholds are \(\pm 12 \times 0.0909 = \pm 1.09\,\mathrm{V}\) [A1] [A1].

(b) \(2.18\,\mathrm{V}\) [B1].

(c) After switching, the noise would have to move the input back by more than 2.18 V to switch again [B1]. 1.5 V is smaller, so no repeated switching [B1].
Q: [6 marks] ★★ An amplifier must give a 6.0 V peak output at 15 kHz with a gain of 40, using an op-amp with GBP 1.0 MHz and slew rate 0.50 V per μs. Is it suitable? Suggest what to change.
H: Check two separate limits.
A: Bandwidth \(= 10^6/40 = 25\,\mathrm{kHz}\) [M1], above 15 kHz, so the gain holds [A1]. Slew rate needed \(2\pi \times 15\,000 \times 6.0\) [M1] \(= 0.57\,\mathrm{V\,\mu s^{-1}}\) [A1]. The op-amp gives only 0.50, so the output is slightly distorted [B1]. Use an op-amp with a slew rate of at least 1 V per μs, or reduce the output amplitude [B1].
Q: [6 marks] ★★ An active low-pass filter has \(R_{in} = 10\,\mathrm{k\Omega}\), \(R_F = 100\,\mathrm{k\Omega}\) and \(C = 1.5\,\mathrm{nF}\). Find the break frequency, the gain in dB at low frequency and the gain in dB at ten times the break frequency.
H: Which resistor does \(C\) work with?
A: \(f_b = 1/(2\pi \times 100\,000 \times 1.5 \times 10^{-9})\) [M1] \(= 1.06\,\mathrm{kHz}\) [A1]. Low frequency: \(|G| = 10\), so \(20 \log_{10} 10 = 20\,\mathrm{dB}\) [M1] [A1]. At \(10 f_b\): \(|G| = 10/\sqrt{101} = 0.995\) [M1], so \(-0.04\,\mathrm{dB}\), 20 dB lower, as the 20 dB per decade rule predicts [A1].
Q: [8 marks] ★★★ A quarter bridge on 9.0 V uses a gauge of \(GF = 2.0\) at a strain of \(800 \times 10^{-6}\). (a) Find the bridge output. (b) An instrumentation amplifier with \(R = 100\,\mathrm{k\Omega}\) and unity second stage must give 1.8 V. Choose \(R_G\) from E24 values. (c) Find the output with your value. (d) Explain why an instrumentation amplifier is used rather than a single difference amplifier.
H: The gain needed is output ÷ input.
H: Choose the E24 value below the calculated one only if a slightly higher output is acceptable; state it.
A: (a) \(9.0 \times 2.0 \times 800 \times 10^{-6}/4\) [M1] \(= 3.6\,\mathrm{mV}\) [A1].

(b) Gain \(= 1.8/0.0036 = 500\) [B1]. \(1 + 200/R_G = 500\), \(R_G = 0.401\,\mathrm{k\Omega}\) [M1]; choose 390 Ω [A1].

(c) \(G = 1 + 200/0.39 = 514\), output \(= 514 \times 3.6\,\mathrm{mV} = 1.85\,\mathrm{V}\) [A1].

(d) Its inputs take no current, so the bridge is not loaded [B1], and it rejects the common-mode voltage of about half the supply on both inputs, as well as hum [B1].
Q: [8 marks] ★★★ A tuned amplifier uses \(L = 2.2\,\mathrm{mH}\), \(r_L = 8.0\,\mathrm{\Omega}\) and \(C = 47\,\mathrm{nF}\) with \(R_{in} = 470\,\mathrm{\Omega}\). Find (a) \(f_0\), (b) \(Q\), (c) the bandwidth, (d) the gain at resonance in dB.
H: \(R_D\) sets the gain.
A: (a) \(1/(2\pi\sqrt{2.2 \times 10^{-3} \times 47 \times 10^{-9}})\) [M1] \(= 15.7\,\mathrm{kHz}\) [A1].

(b) \(Q = 2\pi f_0 L/r_L\) [M1] \(= 27.0\) [A1].

(c) \(15\,652/27.04 = 579\,\mathrm{Hz}\) [A1].

(d) \(R_D = L/(r_LC) = 5.85\,\mathrm{k\Omega}\) [A1], gain \(= 5851/470 = 12.4\) [M1], \(20 \log_{10} 12.4 = 21.9\,\mathrm{dB}\) [A1].
Q: [7 marks] ★★ (a) List, in order, the blocks of an audio system that takes a microphone signal to a loudspeaker. (b) A treble boost has \(R_{in} = R_F = 22\,\mathrm{k\Omega}\) and should start at 3.0 kHz. Choose C from the E24 values. (c) Find its gain in dB at 12 kHz. (d) State how to change the circuit into a treble cut with the same break frequency.
H: The capacitor works with the resistor beside it.
A: (a) Preamplifier, mixer, tone controls, power amplifier, loudspeaker. [B1] [B1]

(b) \(C = 1/(2\pi \times 22\,000 \times 3000) = 2.41\,\mathrm{nF}\) [M1], so choose 2.4 nF, giving \(f_b = 3.01\,\mathrm{kHz}\). [A1]

(c) \(|G| = \sqrt{1 + (12/3.01)^2} = 4.10\) [M1], which is \(12.3\,\mathrm{dB}\). [A1]

(d) Move C from across \(R_{in}\) to across \(R_F\). [B1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A Schmitt trigger on ±9 V has its \(R_1\) connected to a reference voltage \(V_{\mathrm{ref}}\) instead of 0 V, with \(R_1 = 10\,\mathrm{k\Omega}\) and \(R_F = 180\,\mathrm{k\Omega}\). (a) Show that \(V_+ = (V_{\mathrm{ref}} R_F + V_{out} R_1)/(R_1 + R_F)\). (b) Find the value of \(V_{\mathrm{ref}}\) that centres the thresholds on 4.5 V. (c) Find the two thresholds.
H: Think of \(R_1\) and \(R_F\) as a divider between \(V_{\mathrm{ref}}\) and \(V_{out}\).
H: The centre is the average of the two thresholds.
A: (a) The same current flows in \(R_1\) and \(R_F\), so \((V_+ - V_{\mathrm{ref}})/R_1 = (V_{out} - V_+)/R_F\), which rearranges to the result [M1] [A1].

(b) Averaging over \(V_{out} = \pm 9\) V, the centre is \(V_{\mathrm{ref}} R_F/(R_1 + R_F) = V_{\mathrm{ref}} \times 180/190\) [M1], so \(V_{\mathrm{ref}} = 4.75\,\mathrm{V}\) [A1].

(c) Half width \(= 9 \times 10/190 = 0.47\,\mathrm{V}\) [M1], so thresholds are \(4.97\,\mathrm{V}\) [A1] and \(4.03\,\mathrm{V}\) [A1].
Q: [6 marks] ★★★ Two identical RC low-pass sections, each with break frequency \(f_b\), are separated by a follower. (a) Show that the overall gain is \(1/(1 + (f/f_b)^2)\). (b) Find the −3 dB frequency in terms of \(f_b\). (c) State the slope far above it.
H: The gains of buffered sections multiply.
A: (a) The follower stops the second section loading the first, so the sizes multiply: \(1/\sqrt{1+x^2} \times 1/\sqrt{1+x^2} = 1/(1+x^2)\), with \(x = f/f_b\) [M1] [A1].

(b) \(1/(1+x^2) = 1/\sqrt2\) [M1], so \(x^2 = \sqrt2 - 1\) and \(f = 0.644 f_b\) [A1] [A1].

(c) Each section adds 20 dB per decade, so 40 dB per decade [B1].
:::

## Quick quiz

:::quiz
? An op-amp with no feedback has \(V_+ = 2.0\) V and \(V_- = 2.1\) V, on ±12 V supplies. What is the output?
- About +12 V, since both inputs are positive
+ About −12 V, since \(V_-\) is the larger input
- −0.1 V, the difference between the inputs
- 2.05 V, the average of the inputs
> With no feedback it compares: \(V_+ < V_-\) sends the output to \(-V_S\).
? An inverting amplifier has \(R_F = 100\) kΩ and \(R_{in} = 25\) kΩ. What is its gain?
- +5
- +4
+ −4
- −5
> \(G = -R_F/R_{in}\).
? Why use a voltage follower after a potential divider?
- To increase the voltage from the divider
- To invert the voltage from the divider
+ To stop the next circuit loading the divider
- To remove high frequencies from it
> It takes almost no current from the divider and can supply current to the load.
? A circuit with gain 50 uses an op-amp of GBP 1 MHz. What is its bandwidth?
+ 20 kHz
- 50 kHz
- 1 MHz
- 200 kHz
> \(10^6/50 = 20\) kHz.
? A large 100 kHz sine wave comes out of an op-amp as a triangle. What is the cause?
- The supply voltage is too low
+ The slew rate is too small
- The gain is negative
- The input resistance is too small
> The output cannot change fast enough, so it ramps at its maximum rate.
? In a Schmitt trigger, what does hysteresis achieve?
- It amplifies small signals linearly
- It removes the need for a supply
- It makes the two inputs equal
+ It stops noise causing repeated switching
> The threshold moves after each switch.
? A first-order low-pass filter has \(f_b = 1\) kHz. About what is the gain at 100 kHz?
- −3 dB
- −20 dB
+ −40 dB
- −100 dB
> Two decades above \(f_b\), at 20 dB per decade.
? A voltage gain of 0.1 is how many decibels?
- −10 dB
+ −20 dB
- +20 dB
- −1 dB
> \(20 \log_{10} 0.1 = -20\).
:::

:::checklist What you can now do
- [ ] I can state the ideal op-amp properties and use a comparator with a reference voltage.
- [ ] I can derive and use the inverting, non-inverting, summing and voltage-follower gains.
- [ ] I can use a difference amplifier and an instrumentation amplifier with a bridge circuit.
- [ ] I can account for saturation and clipping, gain–bandwidth product and slew rate.
- [ ] I can explain hysteresis with a Schmitt trigger and design its two thresholds.
- [ ] I can find the break frequency of RC filters and sketch their response on log axes.
- [ ] I can design first-order active filters and LC band-pass filters with a given \(Q\).
- [ ] I can name the blocks of an audio system, and draw and design bass and treble boost and cut controls.
- [ ] I can use decibels for voltage and power gain.
:::

## Limits of the model

- Real op-amps have a small input offset voltage and input bias current, which matter with high gain or very large resistors.
- Outputs often stop a volt or two short of the supplies, unless the part is "rail to rail".
- The single first-order roll-off is a simple model. Real circuits add phase shifts at high frequency that can make a feedback loop oscillate, which [Control systems and feedback](#eng.control) begins to explain.
- Higher-order filters cut far more sharply, and first-year electronics designs them.

:::recap
- Ideal op-amp: infinite gain and input resistance, zero output resistance. With negative feedback: no input current and \(V_+ = V_-\).
- Comparator: \(+V_S\) if \(V_+ > V_-\), else \(-V_S\).
- Inverting \(-R_F/R_{in}\); non-inverting \(1 + R_F/R_1\); follower 1; summing \(-R_F\sum V_k/R_k\); difference \((R_F/R_1)(V_2 - V_1)\).
- Instrumentation amplifier: \((1 + 2R/R_G)(R_3/R_2)\). Quarter bridge \(V \approx V_s GF\varepsilon/4\).
- Clipping at \(\pm V_S\); bandwidth \(= \mathrm{GBP}/G\); slew rate needed \(2\pi f V_P\).
- Schmitt: thresholds \(\pm V_S R_1/(R_1 + R_F)\).
- dB: \(10\log_{10}\) for power, \(20\log_{10}\) for voltage; −3 dB is 0.707 of voltage.
- RC filters: \(f_b = 1/(2\pi RC)\), 20 dB per decade. LC: \(f_0 = 1/(2\pi\sqrt{LC})\), \(Q = f_0/\text{bandwidth}\).
- Tone controls, one capacitor each: series with \(R_{in}\) cuts bass, across \(R_F\) cuts treble, series with \(R_F\) boosts bass, across \(R_{in}\) boosts treble. \(f_b = 1/(2\pi RC)\).
- Audio chain: preamplifier, mixer, tone controls, power amplifier, loudspeaker.
:::

:::links
- watch: [Electrical engineering](https://www.khanacademy.org/science/electrical-engineering) · Khan Academy · op-amp circuits derived step by step, with questions
- explore: [Circuit simulator](https://www.falstad.com/circuit/) · Falstad · build an amplifier or filter and watch the waveforms
- read: [Ultimate Electronics](https://ultimateelectronicsbook.com/) · an online electronics textbook with a second explanation of op-amps and filters
- watch: [The Engineering Mindset](https://theengineeringmindset.com/) · animations of components and circuits
- read: [Circuits and Electronics](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/) · MIT OpenCourseWare · where a university course goes next
- practise: [Eduqas Electronics](https://www.eduqas.co.uk/qualifications/electronics-asa-level/) · Eduqas · official page with specification and papers

Links checked 23 December 2026.
:::

Next: [Signals, conversion and communication](#eng.signals)

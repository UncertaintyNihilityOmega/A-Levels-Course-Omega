@chapter eng.digital
@title Digital electronics
@level a2
@paper Eduqas Electronics Component 1 (section 2) and Component 2 (sections 1, 2) · First-year degree
@time 9–11 hours
@summary Turn a sentence such as "sound the buzzer if anyone is unbelted" into working logic with gates or a multiplexer, connect real chips safely, clean up a bouncing switch, build timers with the 555, and design counters and sequences that remember where they are.

:::why
A washing machine, a lift, a traffic light and a microwave oven all have to remember what step they are on and decide what to do next. Logic gates decide; flip-flops remember. Even where a microcontroller does the job today, it is built from exactly these pieces.
:::

## Before you start

You need the gates and truth tables of [Logic gates and logic circuits](#cs.logic), Boolean algebra and Karnaugh maps from [Boolean algebra, Karnaugh maps, adders and flip-flops](#cs.boolean), binary from [Number systems and binary arithmetic](#cs.data), RC charging from [Circuit analysis](#eng.electrical), transistor switches from [Diodes, transistors and power supplies](#eng.electronics) and the Schmitt trigger of [Op-amps and filters](#eng.opamps).

:::try Warm-up
Q: (#cs.logic) What is the output of a two-input NAND gate when both inputs are 1?
A: 0: NAND is AND followed by NOT.
Q: (#cs.data) Write binary 1101 in denary.
A: \(8 + 4 + 0 + 1 = 13\).
Q: (#eng.electrical) Find the time constant of a 10 kΩ resistor charging a 100 µF capacitor.
A: \(\tau = RC = 10\,000 \times 100 \times 10^{-6} = 1.0\,\mathrm{s}\).
:::

## From gates to real chips

The gates of computer science are ideal: a 1 or a 0, changing instantly, driving anything. [Logic gates and logic circuits](#cs.logic) gives their truth tables. A real gate is a tiny circuit of transistors on a chip, such as the 74HC00, which holds four two-input NAND gates. Its 1s and 0s are voltages, it can drive only a small current, and it takes time to respond.

:::def Logic level
A range of voltages that a chip treats as a 1 (high) or as a 0 (low). Voltages between the two ranges give no guaranteed result.
:::

| Voltage, 74HC at 4.5 V supply | Meaning | Value |
|---|---|---|
| \(V_{IH}\) | lowest input seen as 1 | 3.15 V |
| \(V_{IL}\) | highest input seen as 0 | 1.35 V |
| \(V_{OH}\) | lowest output for a 1, at 4 mA | 3.98 V |
| \(V_{OL}\) | highest output for a 0, at 4 mA | 0.26 V |

The gap between what an output gives and what an input needs is a safety margin against noise.

:::def Noise margin
The largest noise voltage that can be added to a signal between one chip's output and the next chip's input without changing how it is read.
:::

:::eg Find the noise margins of the 74HC gate in the table.
**High:** \(V_{OH} - V_{IH} = 3.98 - 3.15 = 0.83\,\mathrm{V}\) [M1] [A1]

**Low:** \(V_{IL} - V_{OL} = 1.35 - 0.26 = 1.09\,\mathrm{V}\) [A1]

**Meaning.** A spike of 0.5 V on the wire changes nothing. A 1.2 V spike could turn a 0 into a 1.
:::

Logic chips use one of two main kinds of transistor circuit. **CMOS** chips, such as the 74HC family, are built from MOSFETs; older **TTL** chips are built from bipolar transistors. Mixing families needs care. TTL chips, and the 74HCT family (CMOS made to accept TTL voltages), read anything above 2.0 V as 1 and below 0.8 V as 0.

Two gates turn up again and again when bits are compared, so learn them as a pair. An **XOR** gate (exclusive OR) gives 1 when its two inputs are **different**: \(A\overline B + \overline A B\). An **XNOR** gate is its inverse and gives 1 when they are the **same**: \(AB + \overline A\,\overline B\). So one XNOR per bit, followed by an AND, tests whether two binary numbers are equal.

Gates also come with three inputs, and the rules stretch in the obvious way. A 3-input AND gives 1 only when all three inputs are 1, and a 3-input NOR only when all three are 0. NAND and OR are the inverses of these.

### Sourcing and sinking current

:::def Sourcing
An output supplies current to a load, which is connected between the output and 0 V. The load is on when the output is high.
:::

:::def Sinking
An output takes current from a load, which is connected between the positive supply and the output. The load is on when the output is low.
:::

A 74HC output is rated at about 25 mA at the very most, and only a few milliamps while keeping the voltages in the table. For more, the output drives a transistor or a MOSFET, as in [Diodes, transistors and power supplies](#eng.electronics).

:::eg An LED (forward voltage 2.0 V) must take no more than 5.0 mA from a gate on a 5.0 V supply. At this current the output is 4.6 V when high and 0.2 V when low. Choose an E24 resistor for sourcing and for sinking.
**Sourcing:** the resistor drops \(4.6 - 2.0 = 2.6\,\mathrm{V}\), so \(R \ge 2.6/0.0050 = 520\,\mathrm{\Omega}\). Choose 560 Ω. [M1] [A1]

**Sinking:** the resistor drops \(5.0 - 2.0 - 0.2 = 2.8\,\mathrm{V}\), so \(R \ge 560\,\mathrm{\Omega}\). Choose 560 Ω. [M1] [A1]

**Check.** With 560 Ω the currents are 4.6 mA and 5.0 mA. When sinking, the LED lights when the output is **low**, so the logic must be turned round.
:::

:::eg A 5 V buzzer takes 100 mA, and it must sound when a 74HC output is high (at least 4.5 V with a light load). A transistor with a current gain of at least 200 is available. Design the drive circuit.
**Circuit:** the buzzer goes between +5 V and the collector, the emitter to 0 V, and a resistor \(R_B\) from the gate output to the base. [B1]

**Base current needed:** \(100/200 = 0.50\,\mathrm{mA}\) at the least. Aim for five times this, 2.5 mA, as in [Diodes, transistors and power supplies](#eng.electronics), so the transistor is fully on even when it is cold and its gain is low. [M1]

**Resistor:** the base sits at about 0.7 V, so \(R_B = (4.5 - 0.7)/0.0025 = 1520\,\mathrm{\Omega}\). Round down to 1.5 kΩ, giving 2.5 mA. [M1] [A1]

**Protection.** A buzzer or relay with a coil needs a diode across it, to absorb the voltage spike when it switches off. [B1]

**Check.** The gate supplies 2.5 mA, well within its rating, while the buzzer draws 100 mA from the supply.
:::

### Pull-up and pull-down resistors

A CMOS input takes almost no current. Left unconnected (**floating**), it picks up charge from its surroundings and reads 1 or 0 at random, and may make the chip draw extra current. So every input must be connected to something.

:::def Pull-up resistor
A resistor from an input to the positive supply that holds it high unless something, such as a switch to 0 V, pulls it low. A **pull-down** resistor goes to 0 V and holds it low.
:::

:::eg A push switch connects a 74HC input to 0 V, with a 10 kΩ pull-up resistor to 5.0 V. The input leaks up to 1 µA. Find the input voltage with the switch open and the current with it closed. Why not use 10 Ω, or 10 MΩ?
**Open:** the leakage drops \(1 \times 10^{-6} \times 10\,000 = 0.01\,\mathrm{V}\), so the input is 4.99 V, a solid 1. [M1] [A1]

**Closed:** \(I = 5.0/10\,000 = 0.50\,\mathrm{mA}\) [A1]

**10 Ω** would draw 500 mA while pressed, wasting power and possibly burning the resistor. [B1] **10 MΩ** could drop up to 10 V with the leakage, so the input would not stay high, and it would pick up noise. [B1]

**Decision.** 10 kΩ is a good all-round value.
:::

Switch circuits in this chapter are often **active low**: the signal is 0 when something happens. Write a bar over the name, such as \(\overline{\text{PRESS}}\), to show it.

### Delay, glitches and decoupling

An output changes a short time after its input.

:::def Propagation delay
The time between a change at a gate's input and the resulting change at its output, typically a few to tens of nanoseconds for 74HC parts.
:::

Delays add along a chain of gates. They can also make a short, unwanted pulse called a **glitch**. Feed a signal \(A\) and its inverse into an AND gate: in theory \(A\cdot\overline A = 0\) always. In fact, when \(A\) rises, the inverter takes one delay to fall, so for a moment both are 1 and the output blips high. A counter clocked by that glitch would count an extra step.

:::eg Each gate in the seat-belt circuit later in this chapter has a delay of 10 ns. The signal \(B\) passes through an inverter, a two-input NAND and the output NAND; \(I\) passes through only the last two. Find the longest delay, and say what happens at the output when \(I\) and \(B\) change together.
**Longest path:** from \(B\), three gates: \(3 \times 10 = 30\,\mathrm{ns}\). [M1] [A1]

**From \(I\):** two gates, 20 ns. [B1]

If \(I\) and \(B\) change at the same instant, the news of \(I\) reaches the output 10 ns before the news of \(B\). For that 10 ns the output can be wrong: a glitch. [B1]

**Decision.** A warning light cannot show 10 ns, so it does not matter here. It would matter if the output clocked a counter. [B1]
:::

:::warn Every chip needs decoupling
When gates switch, they draw sharp pulses of current. A small capacitor, typically 100 nF, fitted right across each chip's supply pins supplies these pulses locally. Without it, one chip can upset its neighbours through the supply rail.
:::

## Designing combinational logic

A **combinational** circuit's output depends only on its inputs now. The design route is always the same.

:::steps
1. Name the inputs and outputs, and say what 1 means for each.
2. Write a truth table from the sentence.
3. Simplify with a Karnaugh map ([how to read one](#cs.boolean)).
4. Convert to NAND gates, using De Morgan's theorem, and draw the circuit.
5. Check a few input cases against the original sentence.
:::

:::def Combinational logic
A logic circuit whose outputs depend only on the present inputs, with no memory.
:::

:::eg A car warns (W = 1) if the ignition is on and either the driver's belt is not fastened, or someone is in the passenger seat and their belt is not fastened. Design it with NAND gates.
**Inputs:** \(I\) = 1 ignition on; \(B\) = 1 driver's belt fastened; \(S\) = 1 passenger seat occupied; \(P\) = 1 passenger's belt fastened.

**Truth table.** With \(I = 0\), \(W = 0\) in all eight rows. With \(I = 1\):

| \(B\) | \(S\) | \(P\) | \(W\) |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 0 |

[M1] [A1]

**Karnaugh map.** The four rows with \(B = 0\) form one group, \(I\cdot\overline B\). Rows 010 and 110 pair up, \(I\cdot S\cdot\overline P\). So
\[W = I\cdot\overline B + I\cdot S\cdot\overline P\] [M1] [A1]

**NAND form.** By De Morgan, \(X + Y = \overline{\overline X\cdot\overline Y}\). So W is a NAND of two NANDs: \(\overline{I\cdot\overline B}\) and \(\overline{I\cdot S\cdot\overline P}\). The inverses \(\overline B\) and \(\overline P\) come from NAND gates with their inputs joined. [M1] [A1]

**Check.** Ignition on, driver belted, nobody beside: \(W = 0\). Passenger sits down unbelted: \(W = 1\). Both as the sentence says.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 190" role="img" aria-label="NAND gate circuit. Input B passes through a NAND wired as an inverter and, with input I, feeds a two-input NAND. Input P passes through another inverter and, with inputs I and S, feeds a three-input NAND. The two NAND outputs feed a final NAND whose output is W."><circle class="fp s-ink sw1" cx="20" cy="22" r="3"/><text class="tl" x="10" y="26" text-anchor="middle">I</text><circle class="fp s-ink sw1" cx="20" cy="60" r="3"/><text class="tl" x="10" y="64" text-anchor="middle">B</text><circle class="fp s-ink sw1" cx="20" cy="112" r="3"/><text class="tl" x="10" y="116" text-anchor="middle">S</text><circle class="fp s-ink sw1" cx="20" cy="164" r="3"/><text class="tl" x="10" y="168" text-anchor="middle">P</text><path class="f2 s-ink sw1" d="M62 46h14a14 14 0 0 1 0 28h-14Z"/><circle class="fp s-ink sw1" cx="93.5" cy="60" r="3.5"/><path class="ln" d="M23 60L44 60 44 53 62 53"/><path class="ln" d="M44 60L44 67 62 67"/><circle class="fi" cx="44" cy="60" r="2.8"/><path class="f2 s-ink sw1" d="M62 150h14a14 14 0 0 1 0 28h-14Z"/><circle class="fp s-ink sw1" cx="93.5" cy="164" r="3.5"/><path class="ln" d="M23 164L44 164 44 157 62 157"/><path class="ln" d="M44 164L44 171 62 171"/><circle class="fi" cx="44" cy="164" r="2.8"/><path class="f2 s-ink sw1" d="M176 34h14a14 14 0 0 1 0 28h-14Z"/><circle class="fp s-ink sw1" cx="207.5" cy="48" r="3.5"/><path class="ln" d="M23 22L140 22 140 41 176 41"/><path class="ln" d="M97 60L160 60 160 55 176 55"/><path class="f2 s-ink sw1" d="M176 106h20a20 20 0 0 1 0 40h-20Z"/><circle class="fp s-ink sw1" cx="219.5" cy="126" r="3.5"/><path class="ln" d="M140 41L140 112 176 112"/><circle class="fi" cx="140" cy="41" r="2.8"/><path class="ln" d="M23 112L120 112 120 126 176 126"/><path class="ln" d="M97 164L150 164 150 140 176 140"/><path class="f2 s-ink sw1" d="M262 73h14a14 14 0 0 1 0 28h-14Z"/><circle class="fp s-ink sw1" cx="293.5" cy="87" r="3.5"/><path class="ln" d="M211 48L240 48 240 80 262 80"/><path class="ln" d="M223 126L240 126 240 94 262 94"/><path class="ln" d="M297 87L314 87"/><circle class="fp s-ink sw1" cx="317" cy="87" r="3"/><text class="tl" x="317" y="76" text-anchor="middle">W</text></svg><figcaption>The seat-belt warning built from NAND gates only. A gate with its inputs joined is an inverter.</figcaption></figure>
:::

In hardware, this takes one 74HC00 (four two-input NANDs: two inverters, one NAND and the output gate) and one 74HC10 (three-input NANDs). Using one gate type cuts the number of different chips to keep in stock.

The widgets below are from the computer science course. They call the inputs A, B, C and D: here they are \(I\), \(B\), \(S\) and \(P\) in that order. In the map, check that the two groups match \(A\cdot\overline B\) and \(A\cdot C\cdot\overline D\). In the expression tool, check the truth table against the sentence.

:::html
<div class="widget" data-w="cs-kmap" data-vars="4" data-ones="8,9,10,11,14"></div>
<div class="widget" data-w="cs-logic" data-tab="expr" data-expr="(A AND NOT B) OR (A AND C AND NOT D)"></div>
:::

You should have found five cells set to 1, covered by two groups, and an output of 1 only when the sentence says so.

### A second design: two out of three

:::eg A furnace has three temperature detectors, \(A\), \(B\) and \(C\), each giving 1 when it reads too hot. Sound the alarm (\(V = 1\)) when at least two agree. Design the logic in NAND form, and say why this beats a single detector.
**Truth table:** \(V = 1\) for \(ABC\) = 011, 101, 110 and 111, and 0 for the other four rows. [M1]

**Karnaugh map:** 111 can be used in three pairs, one with each of the others:
\[V = AB + BC + AC\] [M1] [A1]

**NAND form:** three two-input NAND gates make \(\overline{AB}\), \(\overline{BC}\) and \(\overline{AC}\), and one three-input NAND combines them. [A1]

**Why.** One detector stuck at 1 cannot raise a false alarm, and one stuck at 0 cannot hide a real fire: the other two still agree. [B1]

**Check.** Only \(A\) hot: all three products are 0, so \(V = 0\). \(A\) and \(C\) hot: \(AC = 1\), so \(V = 1\).
:::

Sometimes an input combination can never happen, for example codes above 9 on a decimal digit. Mark such a cell on the map as a **don't care** (X) and count it as 1 only when that makes a group bigger. The seven-segment example later uses this.

### The multiplexer: one chip for any truth table

There is a second way to build a logic system from a truth table, with no simplifying at all. It starts with a chip that works like a switch with many positions.

:::def Multiplexer (data selector)
A logic circuit with several data inputs, one output and some select inputs. The binary number on the select inputs chooses which data input is copied to the output.
:::

A **4-to-1** multiplexer has data inputs \(D_0\) to \(D_3\) and two select inputs \(S_1S_0\). An **8-to-1** multiplexer has \(D_0\) to \(D_7\) and three select inputs \(S_2S_1S_0\). In general, \(n\) select inputs choose between \(2^n\) data inputs.

:::html
<figure class="fig small"><svg viewBox="0 0 320 200" role="img" aria-label="A box with four data inputs D0, D1, D2 and D3 on the left, one output Y on the right and two select inputs S1 and S0 underneath. Inside the box a switch arm joins the output to the contact of D2. S1 is 1 and S0 is 0."><rect class="f1 s-ink sw1" x="90" y="16" width="140" height="140"/><circle class="fp s-ink sw1" cx="40" cy="36" r="3"/><text class="tl" x="28" y="40" text-anchor="end">D<tspan class="ts" dy="3">0</tspan></text><path class="ln" d="M43 36L124 36"/><circle class="fp s-ink sw1" cx="127" cy="36" r="3"/><circle class="fp s-ink sw1" cx="40" cy="68" r="3"/><text class="tl" x="28" y="72" text-anchor="end">D<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M43 68L124 68"/><circle class="fp s-ink sw1" cx="127" cy="68" r="3"/><circle class="fp s-ink sw1" cx="40" cy="100" r="3"/><text class="tl" x="28" y="104" text-anchor="end">D<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M43 100L124 100"/><circle class="fp s-ink sw1" cx="127" cy="100" r="3"/><circle class="fp s-ink sw1" cx="40" cy="132" r="3"/><text class="tl" x="28" y="136" text-anchor="end">D<tspan class="ts" dy="3">3</tspan></text><path class="ln" d="M43 132L124 132"/><circle class="fp s-ink sw1" cx="127" cy="132" r="3"/><path class="c1 sw3" d="M130 100L192 86"/><circle class="fp s-ink sw1" cx="195" cy="85" r="3"/><path class="ln" d="M198 85L277 85"/><circle class="fp s-ink sw1" cx="280" cy="85" r="3"/><text class="tl" x="296" y="89" text-anchor="middle">Y</text><circle class="fp s-ink sw1" cx="130" cy="176" r="3"/><path class="ln" d="M130 156L130 173"/><text class="tl" x="140" y="180">S<tspan class="ts" dy="3">1</tspan><tspan dy="-3"> = 1</tspan></text><circle class="fp s-ink sw1" cx="190" cy="176" r="3"/><path class="ln" d="M190 156L190 173"/><text class="tl" x="200" y="180">S<tspan class="ts" dy="3">0</tspan><tspan dy="-3"> = 0</tspan></text></svg><figcaption>A 4-to-1 multiplexer behaves like a four-way switch. Here the select inputs are 1 and 0, which is the number 2, so the output copies D2.</figcaption></figure>
:::

Written as Boolean algebra, a 4-to-1 multiplexer is four AND gates and one OR gate:

\[\begin{aligned} Y = {} & \overline{S_1}\,\overline{S_0}\,D_0 + \overline{S_1}\,S_0\,D_1 \\ & {}+ S_1\,\overline{S_0}\,D_2 + S_1\,S_0\,D_3 \end{aligned}\]

Only one of the four terms can be anything but 0 at a time. Sharing a cable by taking turns, as in [time-division multiplexing](#eng.signals), uses exactly this circuit, with a counter driving the select inputs.

Now look at what an 8-to-1 multiplexer can do. A truth table with three inputs has eight rows, numbered 0 to 7. Connect the three inputs to the select pins, so that the multiplexer reads the row number. Then tie each data input permanently to 1 (the supply) or 0 (0 V), copying the output column of the table. Any function of three inputs is made this way.

:::eg Make the furnace alarm above (at least two of the detectors \(A\), \(B\), \(C\) read too hot) with an 8-to-1 multiplexer, and compare it with the NAND design. [4 marks]
**Selects.** \(A\) to \(S_2\), \(B\) to \(S_1\), \(C\) to \(S_0\), so the row number is \(ABC\) read as a binary number. [B1]

**Data.** The table has \(V = 1\) in rows 011, 101, 110 and 111, which are rows 3, 5, 6 and 7. [M1]

Tie \(D_3, D_5, D_6, D_7\) to the supply and \(D_0, D_1, D_2, D_4\) to 0 V. The output \(Y\) is \(V\). [A1]

**Compare.** The Karnaugh map route gave \(V = AB + BC + AC\): four NAND gates on two chips (a 74HC00 and a 74HC10). The multiplexer is one chip (a 74HC151) with no algebra, and a new rule means moving wires, not redesigning. Its **enable** pin, which is active low, must also be tied to 0 V. [B1]

**Check.** \(A = 1\), \(B = 0\), \(C = 1\) selects row 101, which is \(D_5 = 1\): alarm, with two detectors hot.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 320 300" role="img" aria-label="An 8-to-1 multiplexer. Data inputs D3, D5, D6 and D7 are connected to the positive supply rail and D0, D1, D2 and D4 to the 0 volt rail. Detectors A, B and C drive the select inputs S2, S1 and S0. The output Y is the alarm signal V."><rect class="f1 s-ink sw1" x="140" y="20" width="100" height="232"/><path class="ln" d="M36 26L36 236"/><path class="ln" d="M72 26L72 236"/><text class="tl" x="36" y="18" text-anchor="middle">+V</text><text class="tl" x="72" y="250" text-anchor="middle">0 V</text><path class="ln" d="M72 38L140 38"/><circle class="fi" cx="72" cy="38" r="2.8"/><text class="tl" x="146" y="42">D<tspan class="ts" dy="3">0</tspan></text><path class="ln" d="M72 63L140 63"/><circle class="fi" cx="72" cy="63" r="2.8"/><text class="tl" x="146" y="67">D<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M72 88L140 88"/><circle class="fi" cx="72" cy="88" r="2.8"/><text class="tl" x="146" y="92">D<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M36 113L140 113"/><circle class="fi" cx="36" cy="113" r="2.8"/><text class="tl" x="146" y="117">D<tspan class="ts" dy="3">3</tspan></text><path class="ln" d="M72 138L140 138"/><circle class="fi" cx="72" cy="138" r="2.8"/><text class="tl" x="146" y="142">D<tspan class="ts" dy="3">4</tspan></text><path class="ln" d="M36 163L140 163"/><circle class="fi" cx="36" cy="163" r="2.8"/><text class="tl" x="146" y="167">D<tspan class="ts" dy="3">5</tspan></text><path class="ln" d="M36 188L140 188"/><circle class="fi" cx="36" cy="188" r="2.8"/><text class="tl" x="146" y="192">D<tspan class="ts" dy="3">6</tspan></text><path class="ln" d="M36 213L140 213"/><circle class="fi" cx="36" cy="213" r="2.8"/><text class="tl" x="146" y="217">D<tspan class="ts" dy="3">7</tspan></text><text class="tl" x="210" y="110" text-anchor="middle">8-to-1</text><path class="ln" d="M240 130L290 130"/><circle class="fp s-ink sw1" cx="293" cy="130" r="3"/><text class="tl" x="293" y="118" text-anchor="middle">V</text><text class="tl" x="228" y="134" text-anchor="middle">Y</text><path class="ln" d="M160 252L160 272"/><circle class="fp s-ink sw1" cx="160" cy="275" r="3"/><text class="tl" x="160" y="244" text-anchor="middle">S<tspan class="ts" dy="3">2</tspan></text><text class="tl" x="160" y="294" text-anchor="middle">A</text><path class="ln" d="M190 252L190 272"/><circle class="fp s-ink sw1" cx="190" cy="275" r="3"/><text class="tl" x="190" y="244" text-anchor="middle">S<tspan class="ts" dy="3">1</tspan></text><text class="tl" x="190" y="294" text-anchor="middle">B</text><path class="ln" d="M220 252L220 272"/><circle class="fp s-ink sw1" cx="220" cy="275" r="3"/><text class="tl" x="220" y="244" text-anchor="middle">S<tspan class="ts" dy="3">0</tspan></text><text class="tl" x="220" y="294" text-anchor="middle">C</text></svg><figcaption>An 8-to-1 multiplexer as the furnace alarm. Each data input is tied to the supply or to 0 V, copying one row of the truth table. The detectors choose the row.</figcaption></figure>
:::

## Switch bounce and how to clean it up

A mechanical switch does not close once. Its metal contacts hit, spring apart and hit again for a few milliseconds.

:::def Contact bounce
The rapid opening and closing of switch contacts for a few milliseconds after a switch is pressed or released.
:::

A person never notices. A counter does: it can count one press as five. The hardware cure is a resistor, a capacitor and a Schmitt inverter (such as the 74HC14). The resistor pulls the node up and the switch connects it to 0 V, with a capacitor from the node to 0 V. A closing contact empties the capacitor almost at once. During each bounce gap it can only recharge slowly through \(R\), so it does not climb far before the next contact. The Schmitt inverter's two thresholds then give one clean change.

:::html
<figure class="fig small"><svg viewBox="0 0 340 300" role="img" aria-label="Three traces over 25 milliseconds. Top: the switch voltage jumps between 5 and 0 volts several times as the switch is pressed at 2 milliseconds and again as it is released at 12 milliseconds. Middle: with the capacitor, the voltage drops to 0 when the switch is pressed, rises only slightly during the bounces, and after release climbs slowly, crossing the upper threshold of 2.7 volts at about 21 milliseconds. Bottom: the output of the Schmitt inverter is a single clean pulse from 2 to 21 milliseconds."><path class="ax" d="M32 62L330 62"/><text class="tl" x="36" y="14">switch alone</text><path class="ax" d="M32 166L330 166"/><text class="tl" x="36" y="102">with capacitor</text><path class="ax" d="M32 262L330 262"/><text class="tl" x="36" y="214">Schmitt output</text><path class="c1 sw2" d="M36 27L59.2 27 59.2 62 63.8 62 63.8 27 69.6 27 69.6 62 74.3 62 74.3 27 82.4 27 82.4 62 175.2 62 175.2 27 178.7 27 178.7 62 184.5 62 184.5 27 188 27 188 62 191.4 62 191.4 27 326 27 326 27"/><path class="c1 sw2" d="M36 111L38.9 111 41.8 111 44.7 111 47.6 111 50.5 111 53.4 111 56.3 111 59.2 111 59.2 166 63.8 166 64.6 165.7 65.3 165.3 66 165 66.7 164.6 67.5 164.3 68.2 164 68.9 163.6 69.6 163.3 69.6 166 74.3 166 75.3 165.5 76.3 165 77.3 164.6 78.3 164.1 79.4 163.6 80.4 163.2 81.4 162.7 82.4 162.3 82.4 166 175.2 166 175.6 165.8 176.1 165.6 176.5 165.4 176.9 165.2 177.4 165 177.8 164.8 178.2 164.6 178.7 164.4 178.7 166 184.5 166 184.9 165.8 185.3 165.6 185.8 165.4 186.2 165.2 186.7 165 187.1 164.8 187.5 164.6 188 164.4 188 166 191.4 166 208.3 158.6 225.1 152.2 241.9 146.6 258.7 141.8 275.5 137.6 292.4 134 309.2 130.9 326 128.2"/><path class="ln-m thin dash" d="M36 136.3L330 136.3"/><text class="ts" x="4" y="137.3">2.7 V</text><path class="ln-m thin dash" d="M36 146.2L330 146.2"/><text class="ts" x="4" y="153.2">1.8 V</text><path class="c2 sw2" d="M36 262L59.2 262 59.2 227 281.5 227 281.5 262 326 262 326 262"/><text class="ts" x="36" y="280" text-anchor="middle">0</text><text class="ts" x="94" y="280" text-anchor="middle">5</text><text class="ts" x="152" y="280" text-anchor="middle">10</text><text class="ts" x="210" y="280" text-anchor="middle">15</text><text class="ts" x="268" y="280" text-anchor="middle">20</text><text class="ts" x="326" y="280" text-anchor="middle">25</text><text class="ts" x="170" y="296" text-anchor="middle">time / ms</text></svg><figcaption>A switch bounces (top). The capacitor smooths the voltage (middle) and the Schmitt inverter turns it into one clean pulse (bottom).</figcaption></figure>
:::

The design rule: the capacitor must not reach the upper threshold during the longest bounce gap. To be safe, make the time to reach it longer than the whole bounce time.

:::eg A switch bounces for up to 10 ms. The 74HC14 data sheet gives an upper threshold of 2.7 V on a 5.0 V supply. Choose \(R\) for a 1.0 µF capacitor.
**Charging from 0** follows \(V = 5.0(1 - e^{-t/RC})\). It reaches 2.7 V when \(e^{-t/RC} = 2.3/5.0\). [M1]

\[t = RC\ln\frac{5.0}{2.3} = 0.777RC\] [A1]

**Need** \(0.777RC \ge 10\,\mathrm{ms}\), so \(RC \ge 12.9\,\mathrm{ms}\) and \(R \ge 12.9\,\mathrm{k\Omega}\). [M1] [A1]

**Decision.** Choose 15 kΩ, the next E24 value: the output then waits 11.6 ms after release, too short for a person to notice. [B1]

**Check.** The falling edge is immediate, because the switch empties the capacitor.
:::

Software can debounce too, by ignoring changes for a few milliseconds, as you will see with microcontrollers.

## The 555 timer

The 555 is a small chip that makes accurate delays and oscillations from a resistor and a capacitor. It works from 5 to 15 V and its output can drive up to 200 mA.

:::story A chip that outlived its makers' plans
Hans Camenzind designed the 555 in 1971, working under contract to the American company Signetics, which put it on sale in 1972. It is still made and sold today, long after microcontrollers took over many of its jobs.
:::

Inside, three equal resistors set two reference voltages, \(\tfrac13V_S\) and \(\tfrac23V_S\). Two comparators watch for them, and set or reset a latch, which drives the output and a discharge transistor.

- When the **trigger** input (pin 2) falls below \(\tfrac13V_S\), the output goes high and the discharge transistor turns off.
- When the **threshold** input (pin 6) rises above \(\tfrac23V_S\), the output goes low and the transistor at pin 7 turns on, emptying the capacitor.

| Pin | Name | What it does |
|---|---|---|
| 1 | ground | 0 V |
| 2 | trigger | below \(\tfrac13V_S\): output goes high |
| 3 | output | the signal |
| 4 | reset | low forces the output low; otherwise tie it to \(+V_S\) |
| 5 | control | sets the upper level; leave it, or add 10 nF to 0 V |
| 6 | threshold | above \(\tfrac23V_S\): output goes low |
| 7 | discharge | empties the capacitor while the output is low |
| 8 | supply | \(+V_S\) |

### Monostable: one pulse

:::def Monostable
A circuit with one stable state. A trigger pulse switches it to the other state for a set time, after which it returns.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 312 278" role="img" aria-label="555 monostable circuit. A resistor R runs from the positive supply to pins 7 and 6, which are joined, and a capacitor C runs from pin 6 to 0 volts. Pin 2, the trigger, is held high by a 10 kilohm pull-up resistor and pulled to 0 volts by a push switch. Pins 8 and 4 go to the supply, pin 1 to 0 volts and pin 3 is the output."><path class="ln" d="M20 24L270 24"/><text class="tl" x="24" y="14">+V<tspan class="ts" dy="3">S</tspan></text><path class="ln" d="M20 252L270 252"/><text class="tl" x="24" y="268">0 V</text><rect class="f2 s-ink sw1" x="150" y="66" width="90" height="140"/><text class="tl tb" x="195" y="141" text-anchor="middle">555</text><path class="ln" d="M175 24L175 66"/><path class="ln" d="M215 24L215 66"/><text class="ts" x="175" y="80" text-anchor="middle">8</text><text class="ts" x="215" y="80" text-anchor="middle">4</text><circle class="fi" cx="175" cy="24" r="2.8"/><circle class="fi" cx="215" cy="24" r="2.8"/><path class="ln" d="M195 206L195 252"/><text class="ts" x="195" y="200" text-anchor="middle">1</text><circle class="fi" cx="195" cy="252" r="2.8"/><path class="ln" d="M240 136L286 136"/><text class="ts" x="233" y="140" text-anchor="end">3</text><circle class="fp s-ink sw1" cx="289" cy="136" r="3"/><text class="tl" x="292" y="124" text-anchor="middle">out</text><path class="ln" d="M110 24L110 44"/><rect class="f2 s-ink sw1" x="104" y="44" width="12" height="32"/><circle class="fi" cx="110" cy="24" r="2.8"/><text class="tl" x="96" y="64" text-anchor="end">R</text><path class="ln" d="M110 76L110 136"/><path class="ln" d="M110 92L150 92"/><text class="ts" x="157" y="96">7</text><path class="ln" d="M110 120L150 120"/><text class="ts" x="157" y="124">6</text><circle class="fi" cx="110" cy="92" r="2.8"/><circle class="fi" cx="110" cy="120" r="2.8"/><path class="ln" d="M110 136L110 217"/><path class="ln thick" d="M100 217L120 217"/><path class="ln thick" d="M100 223L120 223"/><path class="ln" d="M110 223L110 252"/><circle class="fi" cx="110" cy="252" r="2.8"/><text class="tl" x="92" y="224" text-anchor="end">C</text><path class="ln" d="M150 176L60 176"/><text class="ts" x="157" y="180">2</text><path class="ln" d="M60 24L60 100"/><rect class="f2 s-ink sw1" x="54" y="100" width="12" height="32"/><path class="ln" d="M60 132L60 196"/><circle class="fi" cx="60" cy="176" r="2.8"/><circle class="fi" cx="60" cy="24" r="2.8"/><text class="ts" x="46" y="120" text-anchor="end">10 kΩ</text><path class="ln" d="M60 222L60 252"/><circle class="fp s-ink sw1" cx="60" cy="199" r="3"/><circle class="fp s-ink sw1" cx="60" cy="219" r="3"/><path class="ln thick" d="M48 194L48 224"/><path class="ln" d="M34 209L48 209"/><circle class="fi" cx="60" cy="252" r="2.8"/><text class="ts" x="44" y="190" text-anchor="end">press</text></svg><figcaption>The 555 as a monostable: one pulse of length T = 1.1RC each time the trigger pin is pulled low.</figcaption></figure>
:::

At rest the capacitor is held empty by the transistor. Pressing the switch takes pin 2 low: the output goes high and the capacitor starts charging through \(R\). When it reaches \(\tfrac23V_S\), the output goes low again and the capacitor is emptied.

:::formula Monostable pulse length
\[T = 1.1RC\]
\(R\) in ohms, \(C\) in farads, \(T\) in seconds. The supply voltage does not appear. The trigger pulse must be shorter than \(T\).
:::

:::proof Where 1.1 comes from
The capacitor charges from 0 towards \(V_S\): \(V = V_S(1 - e^{-t/RC})\).

The pulse ends when \(V = \tfrac23V_S\), so \(1 - e^{-T/RC} = \tfrac23\).

Then \(e^{-T/RC} = \tfrac13\), so \(T = RC\ln 3 = 1.10RC\).

The supply voltage cancels because both the charging curve and the threshold are fractions of it.
:::

:::eg A porch light must stay on for at least 5 s after a button is pressed. Choose \(R\) for \(C = 100\,\mathrm{\mu F}\), and comment on the accuracy.
\[R = \frac{T}{1.1C} = \frac{5.0}{1.1 \times 100 \times 10^{-6}} = 45.5\,\mathrm{k\Omega}\] [M1] [A1]

E24 offers 43 kΩ (4.73 s) and 47 kΩ. **Choose 47 kΩ:** \(T = 1.1 \times 47\,000 \times 100 \times 10^{-6} = 5.17\,\mathrm{s}\). [M1] [A1]

**Comment.** A large electrolytic capacitor (the kind that packs a large capacitance into a small can) may be ±20%, so the time could be anywhere from about 4.1 to 6.2 s. For a porch light that is fine; for a timer that must be exact, use a crystal (a small quartz part that gives a very exact frequency) and a counter instead. [B1]
:::

### Astable: it repeats

:::def Astable
A circuit with no stable state, which switches back and forth between two states on its own, giving a train of pulses.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 312 278" role="img" aria-label="555 astable circuit. Resistor R 1 runs from the positive supply to pin 7, resistor R 2 from pin 7 to pins 6 and 2, which are joined, and capacitor C from there to 0 volts. Pins 8 and 4 go to the supply, pin 1 to 0 volts and pin 3 is the output."><path class="ln" d="M20 24L270 24"/><text class="tl" x="24" y="14">+V<tspan class="ts" dy="3">S</tspan></text><path class="ln" d="M20 252L270 252"/><text class="tl" x="24" y="268">0 V</text><rect class="f2 s-ink sw1" x="150" y="66" width="90" height="140"/><text class="tl tb" x="195" y="141" text-anchor="middle">555</text><path class="ln" d="M175 24L175 66"/><path class="ln" d="M215 24L215 66"/><text class="ts" x="175" y="80" text-anchor="middle">8</text><text class="ts" x="215" y="80" text-anchor="middle">4</text><circle class="fi" cx="175" cy="24" r="2.8"/><circle class="fi" cx="215" cy="24" r="2.8"/><path class="ln" d="M195 206L195 252"/><text class="ts" x="195" y="200" text-anchor="middle">1</text><circle class="fi" cx="195" cy="252" r="2.8"/><path class="ln" d="M240 136L286 136"/><text class="ts" x="233" y="140" text-anchor="end">3</text><circle class="fp s-ink sw1" cx="289" cy="136" r="3"/><text class="tl" x="292" y="124" text-anchor="middle">out</text><path class="ln" d="M100 24L100 40"/><rect class="f2 s-ink sw1" x="94" y="40" width="12" height="32"/><circle class="fi" cx="100" cy="24" r="2.8"/><text class="tl" x="86" y="60" text-anchor="end">R<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M100 72L100 108"/><path class="ln" d="M100 92L150 92"/><text class="ts" x="157" y="96">7</text><circle class="fi" cx="100" cy="92" r="2.8"/><rect class="f2 s-ink sw1" x="94" y="108" width="12" height="32"/><text class="tl" x="86" y="128" text-anchor="end">R<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M100 140L100 217"/><path class="ln" d="M100 150L150 150"/><text class="ts" x="157" y="154">6</text><path class="ln" d="M100 176L150 176"/><text class="ts" x="157" y="180">2</text><circle class="fi" cx="100" cy="150" r="2.8"/><circle class="fi" cx="100" cy="176" r="2.8"/><path class="ln thick" d="M90 217L110 217"/><path class="ln thick" d="M90 223L110 223"/><path class="ln" d="M100 223L100 252"/><circle class="fi" cx="100" cy="252" r="2.8"/><text class="tl" x="82" y="224" text-anchor="end">C</text></svg><figcaption>The 555 as an astable: it switches on its own. The capacitor charges through R1 and R2, and discharges through R2 only.</figcaption></figure>
:::

Joining pins 6 and 2 makes the 555 trigger itself. The capacitor charges through \(R_1 + R_2\) up to \(\tfrac23V_S\), then discharges through \(R_2\) into pin 7 down to \(\tfrac13V_S\), and the cycle repeats.

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Two traces against time. The capacitor voltage rises along a curve from one third to two thirds of the supply and falls back along a second curve, repeating. The output is high during each rise, lasting t H, and low during each fall, lasting t L, which is half as long."><path class="ln-m thin dash" d="M46 54L330 54"/><text class="ts" x="40" y="58" text-anchor="end">⅔ V<tspan class="ts" dy="3">S</tspan></text><path class="ln-m thin dash" d="M46 82L330 82"/><text class="ts" x="40" y="86" text-anchor="end">⅓ V<tspan class="ts" dy="3">S</tspan></text><path class="ln-m thin dash" d="M46 26L330 26"/><text class="ts" x="40" y="30" text-anchor="end">V<tspan class="ts" dy="3">S</tspan></text><path class="ax" d="M46 110L330 110"/><path class="c1 sw2" d="M46 82L49.9 80.4 53.8 78.9 57.7 77.4 61.6 75.9 65.5 74.5 69.4 73.1 73.3 71.8 77.2 70.4 81.1 69.2 85 68 88.9 66.8 92.8 65.6 96.7 64.5 100.6 63.4 104.5 62.3 108.4 61.3 112.3 60.3 116.2 59.3 120.1 58.4 124 57.4 127.9 56.5 131.8 55.7 135.7 54.8 139.6 54 143.5 57.1 147.4 60.1 151.3 62.9 155.2 65.6 159.1 68 163 70.4 166.9 72.6 170.8 74.7 174.7 76.7 178.6 78.6 182.5 80.3 186.4 82 190.3 80.4 194.2 78.9 198.1 77.4 202 75.9 205.9 74.5 209.8 73.1 213.7 71.8 217.6 70.4 221.5 69.2 225.4 68 229.3 66.8 233.2 65.6 237.1 64.5 241 63.4 244.9 62.3 248.8 61.3 252.7 60.3 256.6 59.3 260.5 58.4 264.4 57.4 268.3 56.5 272.2 55.7 276.1 54.8 280 54 283.9 57.1 287.8 60.1 291.7 62.9 295.6 65.6 299.5 68 303.4 70.4 307.3 72.6 311.2 74.7 315.1 76.7 319 78.6 322.9 80.3 326.8 82"/><path class="c2 sw2" d="M46 136L139.6 136 139.6 166 186.4 166 186.4 136 280 136 280 166 326.8 166"/><path class="ax" d="M46 166L330 166"/><text class="ts" x="40" y="140" text-anchor="end">output</text><path class="ln thin" d="M46 180L139.6 180"/><path class="ln thin" d="M46 176L46 184"/><path class="ln thin" d="M139.6 176L139.6 184"/><text class="ts" x="92.8" y="196" text-anchor="middle">t<tspan class="ts" dy="3">H</tspan></text><path class="ln thin" d="M139.6 180L186.4 180"/><path class="ln thin" d="M139.6 176L139.6 184"/><path class="ln thin" d="M186.4 176L186.4 184"/><text class="ts" x="163" y="196" text-anchor="middle">t<tspan class="ts" dy="3">L</tspan></text><text class="ts" x="328" y="12" text-anchor="end">capacitor voltage</text></svg><figcaption>Voltages in the astable with R1 = R2. The capacitor swings between a third and two thirds of the supply; the output is high while it charges.</figcaption></figure>
:::

:::formula 555 astable
\[t_H = 0.7(R_1 + R_2)C \qquad t_L = 0.7R_2C \qquad f = \frac{1.44}{(R_1 + 2R_2)C}\]
\(t_H\) is the time high, \(t_L\) the time low. The ratio of high to low time is \((R_1 + R_2)/R_2\), always more than 1.
:::

:::proof Where 0.7 comes from
While charging, the capacitor heads towards \(V_S\) from \(\tfrac13V_S\), so the gap still to close falls from \(\tfrac23V_S\) to \(\tfrac13V_S\): it halves.

An exponential gap halves in the time \(RC\ln 2 = 0.693RC\), here with \(R = R_1 + R_2\).

While discharging, the voltage falls towards 0 from \(\tfrac23V_S\) to \(\tfrac13V_S\): it halves too, through \(R_2\) only.

So \(t_H = 0.693(R_1 + R_2)C\), \(t_L = 0.693R_2C\), and \(f = 1/(t_H + t_L) = 1.44/((R_1 + 2R_2)C)\).
:::

:::eg A warning lamp must flash at about 1 Hz. Choose \(R_1\) and \(R_2\) from E24 for \(C = 10\,\mathrm{\mu F}\), and find the times high and low.
\[R_1 + 2R_2 = \frac{1.44}{fC} = \frac{1.44}{1.0 \times 10 \times 10^{-6}} = 144\,\mathrm{k\Omega}\] [M1] [A1]

Choose \(R_1 = 10\,\mathrm{k\Omega}\) and \(R_2 = 68\,\mathrm{k\Omega}\): the total is 146 kΩ. [B1]

\(f = \dfrac{1.44}{146\,000 \times 10^{-5}} = 0.99\,\mathrm{Hz}\), \(t_H = 0.7 \times 78\,000 \times 10^{-5} = 0.55\,\mathrm{s}\), \(t_L = 0.7 \times 68\,000 \times 10^{-5} = 0.48\,\mathrm{s}\) [M1] [A1]

**Check.** The lamp is lit a little more than half the time. Making \(R_1\) small brings the times closer together, but \(R_1\) must not be too small, or pin 7 sinks a large current while discharging.
:::

For a simple square wave where accuracy matters little, one Schmitt inverter with a resistor from its output back to its input and a capacitor from input to 0 V also oscillates, at roughly \(f \approx 1/(RC)\): 10 kΩ and 100 nF give about 1 kHz.

:::warn 1.1 or 0.7?
The monostable uses \(1.1RC\) (that is \(\ln 3\)): the capacitor charges from empty to two thirds. The astable uses \(0.7RC\) (that is \(\ln 2\)): each time it only closes half of the remaining gap. Check which circuit you have before choosing.
:::

## Latches and flip-flops: circuits that remember

Combinational logic forgets. To count or to follow a sequence, a circuit must remember.

:::def Sequential logic
A logic circuit whose outputs depend on the present inputs and on its stored state, which depends on what happened before.
:::

### The SR latch

Cross-connect two NAND gates and you have one bit of memory.

:::html
<figure class="fig small"><svg viewBox="0 0 300 172" role="img" aria-label="Two NAND gates. The top gate has input S bar and, as its second input, the output of the bottom gate. The bottom gate has input R bar and the output of the top gate. The top output is Q and the bottom output is Q bar."><path class="f2 s-ink sw1" d="M120 28h16a16 16 0 0 1 0 32h-16Z"/><circle class="fp s-ink sw1" cx="155.5" cy="44" r="3.5"/><path class="f2 s-ink sw1" d="M120 112h16a16 16 0 0 1 0 32h-16Z"/><circle class="fp s-ink sw1" cx="155.5" cy="128" r="3.5"/><circle class="fp s-ink sw1" cx="40" cy="36" r="3"/><text class="tl" x="30" y="40" text-anchor="middle"><tspan text-decoration="overline">S</tspan></text><path class="ln" d="M43 36L120 36"/><circle class="fp s-ink sw1" cx="40" cy="136" r="3"/><text class="tl" x="30" y="140" text-anchor="middle"><tspan text-decoration="overline">R</tspan></text><path class="ln" d="M43 136L120 136"/><path class="ln" d="M159 44L250 44"/><circle class="fp s-ink sw1" cx="253" cy="44" r="3"/><text class="tl" x="268" y="48" text-anchor="middle">Q</text><path class="ln" d="M159 128L250 128"/><circle class="fp s-ink sw1" cx="253" cy="128" r="3"/><text class="tl" x="268" y="132" text-anchor="middle"><tspan text-decoration="overline">Q</tspan></text><path class="ln" d="M206 44L206 68 100 104 100 120 120 120"/><circle class="fi" cx="206" cy="44" r="2.8"/><path class="ln" d="M188 128L188 104 84 68 84 52 120 52"/><circle class="fi" cx="188" cy="128" r="2.8"/></svg><figcaption>An SR latch from two NAND gates. Each output feeds an input of the other gate, so the pair remembers which input was last pulled low.</figcaption></figure>
:::

:::def Latch (SR, from NAND gates)
A circuit with two stable states, set by taking \(\overline S\) low and reset by taking \(\overline R\) low. With both inputs high it holds its state.
:::

| \(\overline S\) | \(\overline R\) | \(Q\) | What happens |
|---|---|---|---|
| 0 | 1 | 1 | set |
| 1 | 0 | 0 | reset |
| 1 | 1 | unchanged | hold (memory) |
| 0 | 0 | 1, with \(\overline Q = 1\) | not allowed |

A NAND gate outputs 1 whenever **any** input is 0. So pulling \(\overline S\) low forces \(Q = 1\). That 1, with \(\overline R = 1\), makes the lower gate give \(\overline Q = 0\), which now holds the upper gate at 1 after \(\overline S\) returns high. With both inputs low both outputs are 1, and what remains when they are released is unpredictable.

:::eg A burglar alarm: a window contact gives a short low pulse on \(\overline S\), and a reset key gives a low pulse on \(\overline R\). The inputs are otherwise high. Trace \(Q\) for: window, window again, key, window.
**First window pulse:** set, \(Q = 1\), and it stays 1 after the pulse ends. [B1]

**Second:** already set, \(Q = 1\). **Key:** reset, \(Q = 0\). **Window:** set again, \(Q = 1\). [B1] [B1] [B1]

**Why it suits an alarm:** a contact that is open for a split second still leaves the siren on until someone uses the key.
:::

An SR latch with active-low inputs also debounces a two-way (changeover) switch. The moving contact is joined to 0 V, one fixed contact goes to \(\overline S\) and the other to \(\overline R\), each with a pull-up resistor.

:::steps
1. The switch rests on the \(\overline R\) side: \(\overline R = 0\), \(\overline S = 1\), so \(Q = 0\).
2. It is thrown. The contact leaves \(\overline R\) and crosses the gap: both inputs are 1 and the latch holds 0.
3. It first touches the \(\overline S\) side: \(Q\) becomes 1.
4. It bounces off: both inputs are 1 again, and the latch holds 1. Further touches change nothing.
:::

So \(Q\) changes exactly once. The moving contact cannot bounce all the way back to the other side, which is why this works with no capacitor and no delay.

### The D-type flip-flop

:::def D-type flip-flop
A circuit that copies the value at its data input D to its output Q at each active edge of its clock (usually the rising edge), and holds it until the next edge.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Timing diagram. The clock is a square wave with rising edges at 1, 3, 5 and 7 time units. D changes at 0.4, 2.3, 3.6, 4.4 and 6.2. Q takes the value of D only at the rising edges: it goes high at 1, low at 3, stays low at 5 and goes high at 7."><text class="tl" x="36" y="39" text-anchor="end">clock</text><path class="c2 sw2" d="M46 46L81 46 81 18 116 18 116 46 151 46 151 18 186 18 186 46 221 46 221 18 256 18 256 46 291 46 291 18 326 18 326 46"/><text class="tl" x="36" y="97" text-anchor="end">D</text><path class="c1 sw2" d="M46 104L60 104 60 76 126.5 76 126.5 104 172 104 172 76 200 76 200 104 263 104 263 76 326 76"/><text class="tl" x="36" y="155" text-anchor="end">Q</text><path class="c1 sw2" d="M46 162L81 162 81 134 151 134 151 162 221 162 221 162 291 162 291 134 326 134"/><path class="ln-m thin dash" d="M81 8L81 172"/><path class="ln-m thin dash" d="M151 8L151 172"/><path class="ln-m thin dash" d="M221 8L221 172"/><path class="ln-m thin dash" d="M291 8L291 172"/><text class="ts" x="326" y="186" text-anchor="end">time</text></svg><figcaption>A D-type flip-flop copies D to Q only at each rising edge of the clock (dashed lines). Changes of D between edges are ignored.</figcaption></figure>
:::

The 74HC74 holds two D-types, each with a \(\overline Q\) output and two extra inputs, **preset** and **clear**, active low, which set or reset \(Q\) at once, without waiting for the clock.

:::eg A D-type starts with \(Q = 0\). At six successive rising clock edges, \(D\) is 1, 1, 0, 1, 0, 0. The active-low clear is pulsed between the fourth and fifth edges. Give \(Q\) after each edge and after the clear.
**Edges 1 to 4:** \(Q\) copies \(D\): 1, 1, 0, 1. [M1] [A1]

**Clear:** \(Q\) falls to 0 at once, without waiting for a clock edge. [B1]

**Edges 5 and 6:** \(D = 0\), so \(Q = 0, 0\). [A1]

**Rule.** Between edges, look only at clear and preset. At an edge, look at \(D\) just **before** the edge.
:::

:::key Divide by two
Connect \(\overline Q\) back to D. At each rising edge \(Q\) takes the opposite of its old value, so it changes once per clock cycle and completes one cycle for every two clock cycles: the frequency is halved.
:::

:::eg A watch uses a 32 768 Hz crystal. How many divide-by-two stages give one pulse a second?
\(32\,768 = 2^{15}\), so **15 stages** give 1 Hz. [M1] [A1]

**Check.** After 10 stages the frequency is \(32\,768/1024 = 32\,\mathrm{Hz}\); five more halvings give 1 Hz. Watch crystals are made at this frequency for exactly this reason.
:::

### The transition gate: acting on an edge

A gate reacts to levels, 0 or 1. So how can a flip-flop react to the single moment when the clock rises?

First see what goes wrong without that. Add two NAND gates and an inverter in front of the SR latch, with an **enable** input \(E\): \(\overline S = \overline{D\cdot E}\) and \(\overline R = \overline{\overline D\cdot E}\). While \(E = 1\), \(Q\) follows every change of \(D\). While \(E = 0\), the latch holds. This is a **D latch**, and it is **level triggered**: it listens for as long as \(E\) stays high. Connect \(\overline Q\) back to \(D\) to halve a frequency and it fails. While \(E\) is high, \(Q\) changes, so \(D\) changes, so \(Q\) changes again, over and over, and where it stops is a matter of chance.

The cure is to hold \(E\) high for only a moment.

:::def Transition gate
A circuit that gives a short pulse at one edge of a signal, by feeding a gate with the signal and also with the same signal delayed and inverted.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 270" role="img" aria-label="Top: the clock goes straight to one input of an AND gate and through three inverters in a row to the other input, B. The AND output is X. Bottom: timing diagram. The clock rises at 40 ns and falls at 140 ns. B is the inverted clock delayed by 30 ns, falling at 70 ns and rising at 170 ns. X is a single pulse from 50 to 80 ns. Nothing happens at the falling edge."><circle class="fp s-ink sw1" cx="20" cy="32" r="3"/><text class="tl" x="20" y="22" text-anchor="middle">CLK</text><path class="ln" d="M23 32L240 32 240 40 252 40"/><circle class="fi" cx="50" cy="32" r="2.8"/><path class="ln" d="M50 32L50 68 66 68"/><path class="f2 s-ink sw1" d="M66 59L66 77 84 68Z"/><circle class="fp s-ink sw1" cx="87.5" cy="68" r="3.5"/><path class="ln" d="M91 68L116 68"/><path class="f2 s-ink sw1" d="M116 59L116 77 134 68Z"/><circle class="fp s-ink sw1" cx="137.5" cy="68" r="3.5"/><path class="ln" d="M141 68L166 68"/><path class="f2 s-ink sw1" d="M166 59L166 77 184 68Z"/><circle class="fp s-ink sw1" cx="187.5" cy="68" r="3.5"/><path class="ln" d="M191 68L236 68 236 58 252 58"/><text class="tl" x="214" y="84" text-anchor="middle">B</text><path class="f2 s-ink sw1" d="M252 33h16a16 16 0 0 1 0 32h-16Z"/><path class="ln" d="M284 49L314 49"/><circle class="fp s-ink sw1" cx="317" cy="49" r="3"/><text class="tl" x="312" y="39" text-anchor="middle">X</text><text class="tl" x="38" y="141" text-anchor="end">CLK</text><path class="c2 sw2" d="M50 148L105.2 148 105.2 122 243.2 122 243.2 148 326 148 326 148"/><text class="tl" x="38" y="187" text-anchor="end">B</text><path class="c2 sw2" d="M50 168L146.6 168 146.6 194 284.6 194 284.6 168 326 168 326 168"/><text class="tl" x="38" y="233" text-anchor="end">X</text><path class="c1 sw2" d="M50 240L119 240 119 214 160.4 214 160.4 240 326 240 326 240"/><path class="ln-m thin dash" d="M105.2 112L105.2 248"/><path class="ln thin" d="M119 249L160.4 249"/><path class="ln thin" d="M119 245L119 253"/><path class="ln thin" d="M160.4 245L160.4 253"/><text class="ts" x="139.7" y="265" text-anchor="middle">30 ns</text><text class="ts" x="326" y="265" text-anchor="end">time</text></svg><figcaption>A transition gate. The inverted copy of the clock arrives late, so for 30 ns after a rising edge both inputs of the AND gate are 1. The output X is one short pulse.</figcaption></figure>
:::

This is the glitch from earlier in the chapter, made on purpose. In the figure each gate takes 10 ns. Before the edge, the clock is 0, so \(X = 0\). Just after it rises, the clock is 1 and \(B\) has not yet heard the news, so it is still 1 and \(X = 1\). Three delays later \(B\) falls and \(X\) returns to 0. An **odd** number of inverters is needed, so that \(B\) is the inverse of the clock. At the falling edge the clock is 0 at once, so nothing happens.

Connect \(X\) to the latch's \(E\) and the latch copies \(D\) only at a rising edge: it has become **edge triggered**. That is one way to build an edge-triggered D-type. The pulse must be long enough for the latch to respond, but over before the new value of \(Q\) can travel round to \(D\) and change it again. Then \(\overline Q\) to \(D\) toggles exactly once per edge.

:::eg A transition gate uses an AND gate and a chain of inverters, each gate with a delay of 12 ns. The latch needs an enable pulse at least 50 ns long. Find the number of inverters, the start and end of the pulse after a rising edge, and what happens at a falling edge. [5 marks]
**Length.** The pulse lasts as long as the total delay of the inverters, so \(12n \ge 50\) and \(n \ge 4.17\). [M1]

\(n\) must be odd, so use **5 inverters**, giving \(5 \times 12 = 60\,\mathrm{ns}\). [A1]

**Start.** The AND gate takes 12 ns to respond, so the pulse starts 12 ns after the edge. [B1]

**End.** It ends 60 ns later, at 72 ns. [B1]

**Falling edge.** The direct input of the AND gate goes to 0 at once, so the output stays 0: no pulse. [B1]
:::

## Counters

A chain of toggling flip-flops counts clock pulses in binary.

### Ripple counters

:::html
<figure class="fig small"><svg viewBox="0 0 340 150" role="img" aria-label="Three D-type flip-flops in a row. In each, the inverted output Q bar is wired back to its own D input. The input clock drives the first; the Q bar output of each drives the clock of the next. The Q outputs Q0, Q1 and Q2 are the count."><rect class="f2 s-ink sw1" x="58" y="40" width="44" height="66"/><text class="ts" x="63" y="58">D</text><text class="ts" x="97" y="58" text-anchor="end">Q</text><text class="ts" x="97" y="98" text-anchor="end"><tspan text-decoration="overline">Q</tspan></text><path class="ln" d="M58 86l8 6l-8 6"/><text class="tl" x="114" y="17" text-anchor="middle">Q<tspan class="ts" dy="3">0</tspan></text><path class="ln" d="M102 54L114 54 114 26"/><path class="ln" d="M102 94L114 94 114 122 46 122 46 54 58 54"/><circle class="fi" cx="114" cy="94" r="2.8"/><path class="ln" d="M114 94L136 94 136 92 158 92"/><rect class="f2 s-ink sw1" x="158" y="40" width="44" height="66"/><text class="ts" x="163" y="58">D</text><text class="ts" x="197" y="58" text-anchor="end">Q</text><text class="ts" x="197" y="98" text-anchor="end"><tspan text-decoration="overline">Q</tspan></text><path class="ln" d="M158 86l8 6l-8 6"/><text class="tl" x="214" y="17" text-anchor="middle">Q<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M202 54L214 54 214 26"/><path class="ln" d="M202 94L214 94 214 122 146 122 146 54 158 54"/><circle class="fi" cx="214" cy="94" r="2.8"/><path class="ln" d="M214 94L236 94 236 92 258 92"/><rect class="f2 s-ink sw1" x="258" y="40" width="44" height="66"/><text class="ts" x="263" y="58">D</text><text class="ts" x="297" y="58" text-anchor="end">Q</text><text class="ts" x="297" y="98" text-anchor="end"><tspan text-decoration="overline">Q</tspan></text><path class="ln" d="M258 86l8 6l-8 6"/><text class="tl" x="314" y="17" text-anchor="middle">Q<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M302 54L314 54 314 26"/><path class="ln" d="M302 94L314 94 314 122 246 122 246 54 258 54"/><circle class="fi" cx="314" cy="94" r="2.8"/><circle class="fp s-ink sw1" cx="16" cy="92" r="3"/><path class="ln" d="M19 92L58 92"/><text class="ts" x="22" y="80" text-anchor="middle">clock</text></svg><figcaption>A 3-bit ripple up counter: D-types wired to toggle, each clocked by the inverted output of the one before.</figcaption></figure>
:::

:::def Ripple (asynchronous) counter
A counter in which each flip-flop is clocked by the output of the one before, so the changes ripple along the chain.
:::

With rising-edge flip-flops, a stage must toggle when the one below it goes from 1 to 0. At that moment its \(\overline Q\) goes from 0 to 1, a rising edge. So clock each stage from \(\overline Q\) to count **up**. Clock from \(Q\) instead and the counter counts **down**.

The catch is delay. Each stage waits for the one before. Going from 7 (0111) to 8 (1000), all four bits change, one after another.

:::html
<figure class="fig small"><svg viewBox="0 0 340 268" role="img" aria-label="Timing diagram. After a clock edge at 0 nanoseconds, Q0 falls at 30, Q1 falls at 60, Q2 falls at 90 and Q3 rises at 120. The count read at each moment is 7, then 6, then 4, then 0, then 8."><text class="tl" x="50" y="29" text-anchor="end">clock</text><path class="c2 sw2" d="M62 34L94 34 94 12 222 12 222 34 334 34"/><text class="tl" x="50" y="69" text-anchor="end">Q<tspan class="ts" dy="3">0</tspan></text><path class="c1 sw2" d="M62 52L142 52 142 74 334 74"/><text class="tl" x="50" y="109" text-anchor="end">Q<tspan class="ts" dy="3">1</tspan></text><path class="c1 sw2" d="M62 92L190 92 190 114 334 114"/><text class="tl" x="50" y="149" text-anchor="end">Q<tspan class="ts" dy="3">2</tspan></text><path class="c1 sw2" d="M62 132L238 132 238 154 334 154"/><text class="tl" x="50" y="189" text-anchor="end">Q<tspan class="ts" dy="3">3</tspan></text><path class="c1 sw2" d="M62 194L286 194 286 172 334 172"/><text class="tl tb" x="102" y="224" text-anchor="middle">7</text><text class="tl tb" x="166" y="224" text-anchor="middle">6</text><text class="tl tb" x="214" y="224" text-anchor="middle">4</text><text class="tl tb" x="262" y="224" text-anchor="middle">0</text><text class="tl tb" x="310" y="224" text-anchor="middle">8</text><path class="ln-m thin dash" d="M94 6L94 232"/><text class="ts" x="94" y="248" text-anchor="middle">0</text><path class="ln-m thin dash" d="M142 6L142 232"/><text class="ts" x="142" y="248" text-anchor="middle">30</text><path class="ln-m thin dash" d="M190 6L190 232"/><text class="ts" x="190" y="248" text-anchor="middle">60</text><path class="ln-m thin dash" d="M238 6L238 232"/><text class="ts" x="238" y="248" text-anchor="middle">90</text><path class="ln-m thin dash" d="M286 6L286 232"/><text class="ts" x="286" y="248" text-anchor="middle">120</text><text class="ts" x="12" y="224">count</text><text class="ts" x="330" y="264" text-anchor="end">time / ns</text></svg><figcaption>The count going from 7 to 8 in a 4-bit ripple counter, with each stage 30 ns behind the one before. For a moment it shows 6, 4 and then 0.</figcaption></figure>
:::

:::eg Each stage of a 4-bit ripple counter has a delay of 30 ns. Find the longest settling time and the highest clock frequency at which the count is correct before the next pulse.
**Longest ripple:** all four stages change, \(4 \times 30 = 120\,\mathrm{ns}\). [M1] [A1]

**Highest frequency:** the period must be at least 120 ns, so \(f \le 1/(120 \times 10^{-9}) = 8.3\,\mathrm{MHz}\). [M1] [A1]

**Decision.** Below that, the wrong states last only a fraction of each period. If a decoder or another counter must never see them, use a synchronous counter.
:::

The widget lets you watch this. Press **Clock** (or focus it and press Enter) to count. In ripple mode an enlarged view shows each intermediate state. Set **modulus** (the number of states before the count repeats) to 10 for a decade counter (one that counts 0 to 9), then switch to **Sync** and compare.

:::html
<div class="widget" data-w="eng-counter" data-type="ripple" data-n="4" data-mod="16"></div>
:::

You should have seen that the ripple counter passes through wrong states on some clock pulses, most on 7 to 8, and the synchronous counter never does.

### Counting to other numbers

:::def Modulus
The number of different states a counter goes through before it repeats. A modulo-10 (decade) counter runs from 0 to 9.
:::

A ripple counter can be cut short by clearing it as soon as it reaches the number after the last wanted one. For modulo 10, the count 1010 first appears when \(Q_3 = Q_1 = 1\), so a NAND of \(Q_3\) and \(Q_1\) drives the active-low clear inputs. The state 1010 exists for a few tens of nanoseconds while the clear acts: harmless for a display, but it can matter for logic.

:::eg Design a modulo-6 ripple counter from three D-types with active-low clear.
The count must run 0 to 5, so it is cleared when it reaches 6, which is 110. [B1]

At 110, \(Q_2 = Q_1 = 1\), and no earlier count has both. [M1]

**Connect** a NAND of \(Q_2\) and \(Q_1\) to all three clear inputs. [A1]

**Check.** Counts 0 to 5 have at most one of \(Q_2\), \(Q_1\) set, so the NAND stays high until 6.
:::

A clock that shows hours from 00 to 23 needs two decade-style stages: units 0 to 9, and tens 0 to 2. Each overflow of the units clocks the tens.

:::eg The units and tens of a 24-hour counter are separate 4-bit counters. The units counter is modulo 10. Design the logic that returns both to zero after 23.
**The state after 23** is 24: tens 0010 and units 0100. [B1]

**Detect it:** tens bit \(T_1 = 1\) **and** units bit \(U_2 = 1\). [M1]

**Two separate connections**, because the clear inputs are active low (a 0 clears). The tens clear inputs are driven by NAND(\(T_1\), \(U_2\)) alone. The units clear inputs are driven by AND(NAND(\(T_1\), \(U_2\)), NAND(\(U_3\), \(U_1\))), so the units clear when **either** NAND output is low: at 10 and at 24. [M1] [A1]

**Trace 09 to 10.** The units reach 1010, so NAND(\(U_3\), \(U_1\)) goes low and clears the units only. As \(U_3\) falls from 1 to 0, it clocks the tens to 1. The count reads 10.

**Trace 19 to 20.** The same happens: the units clear and the tens are clocked to 2. Now \(T_1 = 1\), but \(U_2 = 0\), so nothing clears the tens. The count reads 20.

**Trace 23 to 00.** The next pulse makes the units 0100 with the tens still 2. Both \(T_1\) and \(U_2\) are 1, so NAND(\(T_1\), \(U_2\)) goes low and clears both counters. The count reads 00.

**Check.** \(T_1 = 1\) only when the tens digit is 2, so units 4 to 7 with tens 0 or 1 clear nothing.
:::

### Synchronous counters

:::def Synchronous counter
A counter in which every flip-flop receives the same clock, so all outputs change together. Logic gates choose each flip-flop's next value.
:::

The design method is a table: write the present state and the next state, and then find logic for each D input, since a D-type's next \(Q\) is simply its D.

:::eg Design a synchronous modulo-5 counter with D-types, sending any unused state to 000.
**Next-state table** (\(Q_2Q_1Q_0\) to \(D_2D_1D_0\)):

| now | next |
|---|---|
| 000 | 001 |
| 001 | 010 |
| 010 | 011 |
| 011 | 100 |
| 100 | 000 |
| 101, 110, 111 | 000 |

[M1] [A1]

**Each D from the table.** \(D_2\) is 1 only when now = 011: \(D_2 = \overline{Q_2}\,Q_1\,Q_0\). [A1]

\(D_1\) is 1 for now = 001 and 010: \(D_1 = \overline{Q_2}\,(Q_1 \oplus Q_0)\), where \(\oplus\) means exclusive OR: 1 when the two bits differ. [A1]

\(D_0\) is 1 for now = 000 and 010: \(D_0 = \overline{Q_2}\,\overline{Q_0}\). [A1]

**Check.** Whenever \(Q_2 = 1\), all three are 0: the unused states 101, 110 and 111, and 100, all go to 000.
:::

:::cols
:::col Ripple counter
- Fewer connections and no extra gates.
- The clock drives only one flip-flop.
- Delays add, and false states appear.
- Good for dividing a frequency down.
:::
:::col Synchronous counter
- Every output changes together.
- Any sequence can be designed.
- Needs gates to work out each D input.
- The choice when other logic reads the count.
:::
:::

:::warn Four counter traps
- Check which edge the flip-flops use before drawing a timing diagram.
- Count direction depends on whether the next clock comes from \(Q\) or \(\overline Q\).
- A cleared counter shows the reset number for a moment.
- A NAND latch and most clear pins are **active low**: a 0 acts, a 1 does nothing.
:::

### Showing the count

A **seven-segment display** shows a digit with seven LED bars, labelled a to g.

:::html
<figure class="fig small"><svg viewBox="0 0 300 170" role="img" aria-label="Two seven-segment displays. The left one has its segments labelled: a on top, b upper right, c lower right, d bottom, e lower left, f upper left and g in the middle. The right one shows the digit 4, with segments b, c, f and g lit."><rect class="f2 s-ink sw1" x="50" y="16" width="50" height="10"/><rect class="f2 s-ink sw1" x="100" y="26" width="10" height="54"/><rect class="f2 s-ink sw1" x="100" y="90" width="10" height="54"/><rect class="f2 s-ink sw1" x="50" y="144" width="50" height="10"/><rect class="f2 s-ink sw1" x="40" y="90" width="10" height="54"/><rect class="f2 s-ink sw1" x="40" y="26" width="10" height="54"/><rect class="f2 s-ink sw1" x="50" y="80" width="50" height="10"/><rect class="fp s-ink sw1" x="200" y="16" width="50" height="10"/><rect class="fi" x="250" y="26" width="10" height="54"/><rect class="fi" x="250" y="90" width="10" height="54"/><rect class="fp s-ink sw1" x="200" y="144" width="50" height="10"/><rect class="fp s-ink sw1" x="190" y="90" width="10" height="54"/><rect class="fi" x="190" y="26" width="10" height="54"/><rect class="fi" x="200" y="80" width="50" height="10"/><text class="tl" x="75" y="42" text-anchor="middle">a</text><text class="tl" x="123" y="57" text-anchor="middle">b</text><text class="tl" x="123" y="121" text-anchor="middle">c</text><text class="tl" x="75" y="139" text-anchor="middle">d</text><text class="tl" x="27" y="121" text-anchor="middle">e</text><text class="tl" x="27" y="57" text-anchor="middle">f</text><text class="tl" x="75" y="104" text-anchor="middle">g</text></svg><figcaption>The seven segments of a display, labelled a to g, and the digit 4 as it is shown: b, c, f and g lit.</figcaption></figure>
:::

A **decoder** turns the four bits of a digit into seven outputs; a chip such as the 74HC4511 does it and drives the LEDs, each through its own resistor. Designing one segment shows the method, with codes above 9 as **don't cares** because they never occur.

:::eg The digit is \(Q_3Q_2Q_1Q_0\). Segment a is lit for every digit except 1 and 4. Show that \(a = Q_3 + Q_1 + Q_2Q_0 + \overline{Q_2}\,\overline{Q_0}\) works.
**Digits 8 and 9** have \(Q_3 = 1\). **Digits 2, 3, 6 and 7** have \(Q_1 = 1\). [M1]

**Of the rest,** 0, 1, 4 and 5: \(Q_2Q_0\) covers 5 (0101), and \(\overline{Q_2}\,\overline{Q_0}\) covers 0 (0000). [A1]

**1** (0001) and **4** (0100) satisfy no term, so segment a is off for them, as required. [A1]

**Check.** All ten digits give the wanted value, so the four terms are enough.
:::

## Shift registers

A chain of D-types with a common clock, each taking the previous one's \(Q\), moves bits along one place at each clock edge.

:::def Shift register
A chain of flip-flops in which the stored bits move one place along on each clock pulse.
:::

| Type | Name | Use |
|---|---|---|
| SIPO | serial in, parallel out | receiving bits one at a time and reading them together |
| PISO | parallel in, serial out | sending a word down one wire |
| SISO | serial in, serial out | delaying a bit stream |

These are the two ends of the pulse-code modulation link in [Signals, conversion and communication](#eng.signals).

:::eg A 4-bit SIPO register \(Q_0Q_1Q_2Q_3\) starts at 0000. The bits 1, 0, 1, 1 arrive in that order, each entering at \(Q_0\) on a clock edge. State the contents after each clock and where each bit ends up.
| after clock | \(Q_0\) | \(Q_1\) | \(Q_2\) | \(Q_3\) |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 | 0 |
| 3 | 1 | 0 | 1 | 0 |
| 4 | 1 | 1 | 0 | 1 |

[M1] [A1]

**After four clocks,** the first bit sent is in \(Q_3\). Read from \(Q_3\) to \(Q_0\), the register shows 1011, the word as sent. [A1]

**Check.** Read it only after all four clocks; earlier it holds a mixture of old and new bits.
:::

A PISO register first **loads** all its bits at once, then sends them out one per clock.

:::eg A 4-bit PISO register is loaded with \(Q_3Q_2Q_1Q_0 = 1011\). Bits move towards \(Q_3\), where they leave, and 0 is fed in at \(Q_0\). The line carries \(Q_3\). Give the four bits sent and the contents afterwards.
**Before clock 1:** the line shows \(Q_3 = 1\). Each clock shifts left by one: 1011, 0110, 1100, 1000, 0000. [M1]

**Line:** 1, 0, 1, 1: the most significant bit first. [A1]

**After four clocks:** 0000, ready to load the next word. [A1]

**Time.** At 64 kbit/s, the rate of a telephone channel, four bits take \(4/64\,000 = 62.5\,\mathrm{\mu s}\). [B1]
:::

Feed the last output back to the first input and you have a **ring counter**: preset one flip-flop, and a single 1 travels round, one output high at a time, giving \(n\) states. Feed back the last \(\overline Q\) instead and you get the **Johnson** (twisted ring) counter, with \(2n\) states from \(n\) flip-flops: for three, 000, 100, 110, 111, 011, 001 and back. Ring counters light sequences of lamps without any decoding. In the counter widget above, choose **Ring** or **Shift** to watch them.

:::eg A shop sign has four lamps that must light one at a time, moving along about five times a second. Design it with a 555 and a ring counter, using \(C = 1.0\,\mathrm{\mu F}\).
**Chain:** a 555 astable clocks a 4-bit ring counter preset to 1000; each output drives a lamp through a transistor. [B1]

**Frequency of 5 Hz:** \(R_1 + 2R_2 = 1.44/(5.0 \times 1.0 \times 10^{-6}) = 288\,\mathrm{k\Omega}\) [M1] [A1]

**E24 choice:** \(R_1 = 22\,\mathrm{k\Omega}\), \(R_2 = 130\,\mathrm{k\Omega}\): total 282 kΩ, \(f = 1.44/0.282 = 5.11\,\mathrm{Hz}\). [A1]

**One trip round:** \(4/5.11 = 0.78\,\mathrm{s}\). [B1]

**Check.** The ring needs no decoder, but it must be **preset**: if it powered up as 0000, no lamp would ever light.
:::

## Sequence generators and unused states

Many machines step through a fixed list of states, and the list is rarely a simple count. Design them like a synchronous counter, with the states written as a **state diagram**.

:::def State diagram
A diagram showing each state of a sequential circuit as a circle, with an arrow to the state that follows it at each clock edge.
:::

:::eg A three-bit generator must step through 001, 011, 110, 100 and back to 001. Any other state must return to 001. Design it with D-types.
**Next-state table:**

| now | next |
|---|---|
| 001 | 011 |
| 011 | 110 |
| 110 | 100 |
| 100 | 001 |
| 000, 010, 101, 111 | 001 |

[M1] [A1]

**\(D_2\)** is 1 for now = 011 and 110: \(D_2 = Q_1(Q_2 \oplus Q_0)\). [A1]

**\(D_1\)** is 1 for now = 001 and 011: \(D_1 = \overline{Q_2}\,Q_0\). [A1]

**\(D_0\)** is 1 for every state except 011 and 110, which are the states where \(D_2 = 1\): \(D_0 = \overline{D_2}\). [A1]

**Check the unused states.** 000 gives \(D = 001\); 010 gives 001; 101 gives 001; 111 gives 001. All join the sequence at once. [B1]
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 280" role="img" aria-label="State diagram with states shown as three-bit numbers. The main cycle goes 001 to 011 to 110 to 100 and back to 001. The unused states 000, 010, 101 and 111 each have an arrow leading to 001."><path class="c1 sw2" d="M132 100L205 100" marker-end="url(#ahs)"/><path class="c1 sw2" d="M230 122L230 185" marker-end="url(#ahs)"/><path class="c1 sw2" d="M208 210L135 210" marker-end="url(#ahs)"/><path class="c1 sw2" d="M110 188L110 125" marker-end="url(#ahs)"/><path class="ln dash" d="M53.1 53.9L90.6 84.3" marker-end="url(#ahs)"/><path class="ln dash" d="M124 51.2L116.9 76" marker-end="url(#ahs)"/><path class="ln dash" d="M55.4 129.5L88 111.9" marker-end="url(#ahs)"/><path class="ln dash" d="M211 41.1L131.6 87.4" marker-end="url(#ahs)"/><circle class="f1 s-ink sw1" cx="110" cy="100" r="22"/><text class="tl" x="110" y="105" text-anchor="middle">001</text><circle class="f1 s-ink sw1" cx="230" cy="100" r="22"/><text class="tl" x="230" y="105" text-anchor="middle">011</text><circle class="f1 s-ink sw1" cx="230" cy="210" r="22"/><text class="tl" x="230" y="215" text-anchor="middle">110</text><circle class="f1 s-ink sw1" cx="110" cy="210" r="22"/><text class="tl" x="110" y="215" text-anchor="middle">100</text><circle class="fp s-ink sw1" cx="36" cy="40" r="22"/><text class="tl" x="36" y="45" text-anchor="middle">000</text><circle class="fp s-ink sw1" cx="130" cy="30" r="22"/><text class="tl" x="130" y="35" text-anchor="middle">010</text><circle class="fp s-ink sw1" cx="36" cy="140" r="22"/><text class="tl" x="36" y="145" text-anchor="middle">101</text><circle class="fp s-ink sw1" cx="230" cy="30" r="22"/><text class="tl" x="230" y="35" text-anchor="middle">111</text><text class="ts" x="170" y="254" text-anchor="middle">solid: the sequence</text><text class="ts" x="170" y="270" text-anchor="middle">dashed: recovery from unused states</text></svg><figcaption>The state diagram of the sequence generator. The four states in the square repeat; each unused state leads into the sequence on the next clock edge.</figcaption></figure>
:::

The unused states matter because a circuit can wake up in any state when power is applied, or be knocked into one by noise. If an unused state led only to another unused state, the machine would be stuck for ever. Either design every unused state back into the sequence, or add a **power-on reset** that presets a known start.

The widget opens with this sequence as a table. Change the next state of 000 to 000, then clock it from 000: the machine is stuck. Restore it and check that every state reaches the loop.

:::html
<div class="widget" data-w="eng-counter" data-type="custom" data-n="3" data-table="1,3,1,6,1,1,4,1"></div>
:::

You should have found that with the original table each unused state reaches 001 in one clock, and that a state pointing to itself traps the machine.

:::eg A traffic light at a road junction uses a 3-bit counter clocked every 5 s: red for 15 s, red and amber for 5 s, green for 15 s, amber for 5 s. Find logic for the red, amber and green lamps.
**States 0 to 7:** red in 0, 1, 2; red and amber in 3; green in 4, 5, 6; amber in 7. [B1]

**Red** is on in 0 to 3, when \(Q_2 = 0\): \(R = \overline{Q_2}\). [A1]

**Amber** is on in 3 and 7, when \(Q_1 = Q_0 = 1\): \(A = Q_1Q_0\). [A1]

**Green** is on in 4, 5 and 6: \(Q_2 = 1\) and not (\(Q_1\) and \(Q_0\)): \(G = Q_2\cdot\overline{Q_1Q_0}\). [A1]

**Check.** State 3: \(R = 1\), \(A = 1\), \(G = 0\). State 7: \(R = 0\), \(A = 1\), \(G = 0\). The pattern is the UK order.
:::

### Reading a circuit backwards

You may be given the gates and asked what the circuit does. Work the D equations for each present state: they give the next state.

:::eg Two D-types on one clock are wired so that \(D_0 = \overline{Q_1}\) and \(D_1 = Q_0\). Find the sequence of \(Q_1Q_0\) from 00.
**From 00:** \(D_1 = 0\), \(D_0 = 1\), so next is 01. [M1]

**From 01:** \(D_1 = 1\), \(D_0 = 1\): 11. **From 11:** \(D_1 = 1\), \(D_0 = 0\): 10. **From 10:** \(D_1 = 0\), \(D_0 = 0\): 00. [A1] [A1]

**Sequence:** 00, 01, 11, 10, repeating. All four states are used, so none can trap it. [B1]

**Notice:** only one bit changes at each step. This two-stage Johnson counter counts in Gray code, described next.
:::

## Codes: hexadecimal, BCD and Gray

The same digital lines can stand for numbers in several ways.

**Hexadecimal** writes four bits as one symbol, 0 to 9 then A to F. It is a short way of writing binary, not a different circuit.

:::def Binary-coded decimal (BCD)
A code in which each decimal digit is written separately as four bits. The patterns 1010 to 1111 are not used.
:::

:::def Gray code
A binary code in which successive values differ in exactly one bit.
:::

| Number | Binary | Gray |
|---|---|---|
| 0 | 000 | 000 |
| 1 | 001 | 001 |
| 2 | 010 | 011 |
| 3 | 011 | 010 |
| 4 | 100 | 110 |
| 5 | 101 | 111 |
| 6 | 110 | 101 |
| 7 | 111 | 100 |

:::formula Binary and Gray conversion
\[g_i = b_i \oplus b_{i+1} \qquad b_i = g_i \oplus b_{i+1}\]
Start from the most significant bit, which is the same in both: \(g_{n-1} = b_{n-1}\).
:::

Gray code suits position sensors. A position sensor can be a disc printed with a binary code in light and dark tracks, read by a row of light sensors, one for each bit. At the boundary from 3 to 4, a disc printed in ordinary binary changes all three bits (011 to 100). If the light sensors are not perfectly in line, for an instant the disc might read 111 or 000, far from the true position. With Gray code only one bit changes, so the reading is always one of the two neighbours. Coded discs are used with [sensors](#eng.sensors).

:::eg Write the number 179 in binary, hexadecimal and BCD.
**Binary:** \(179 = 128 + 32 + 16 + 2 + 1\), so 10110011. [M1] [A1]

**Hexadecimal:** split into fours, 1011 0011, giving B3. [A1]

**BCD:** digit by digit: 0001 0111 1001. [A1]

**Check.** BCD needs 12 bits where binary needs 8, the price of easy display.
:::

:::eg A Gray-code encoder reads 1101. What position is it, in denary?
\(b_3 = g_3 = 1\). [B1]

\(b_2 = g_2 \oplus b_3 = 1 \oplus 1 = 0\), \(b_1 = 0 \oplus 0 = 0\), \(b_0 = 1 \oplus 0 = 1\). [M1]

Binary 1001, which is **9**. [A1]

**Check.** Convert back: 1001 gives Gray \(1,\ 0\oplus1,\ 0\oplus0,\ 1\oplus0\), which is 1101.
:::

The converter below shows a number's binary pattern. Try 89, and compare it with 89 in BCD, 1000 1001.

:::html
<div class="widget" data-w="cs-binary" data-bits="8" data-value="89" data-mode="convert"></div>
:::

:::board
Eduqas A Level Electronics prints the 555 formulae (\(T = 1.1RC\), \(t_H\), \(t_L\), \(f\) and the mark–space ratio \(t_H : t_L\)), \(f \approx 1/(RC)\) for a Schmitt astable and two Boolean identities in its Data Booklet. It does not print De Morgan's theorem, so learn it.
:::

:::eg Spot the error: a student designs a decade ripple counter with active-low clear inputs.
Line 1: the counter must run 0 to 9, which is ten states.

Line 2: so clear it when it reaches 9, which is 1001, using a NAND of \(Q_3\) and \(Q_0\).

Line 3: the NAND output goes low at 9 and clears all four flip-flops.

**Line 2 is wrong: clearing at 9 removes the state 9 almost as soon as it appears, giving only nine states, 0 to 8** [M0] [A0]. Line 1 is correct [B1].

Correct working: clear at the first **unwanted** number, 10, which is 1010, with a NAND of \(Q_3\) and \(Q_1\) [M1] [A1].

Check: the states are 0 to 9, ten of them; 1010 appears only for the few nanoseconds that the clear takes.
:::

:::try Practice
Q: A 74HC output at 4.5 V supply gives at least 3.98 V high. The next input needs at least 3.15 V. What is the high-state noise margin if the wire picks up 0.30 V of noise?
A: The margin is 0.83 V, so 0.30 V of noise leaves 0.53 V to spare: the signal is still read correctly.
Q: A buzzer drawing 8 mA is driven by a gate by sinking. Where is it connected, and what output turns it on?
A: Between the positive supply and the output; a low output turns it on. It should be checked against the gate's current rating.
Q: Why must an unused input of a CMOS gate not be left open?
A: It floats and reads 0 or 1 at random, which can cause false outputs and extra current. Tie it to the supply or 0 V.
Q: A monostable uses \(R = 100\,\mathrm{k\Omega}\) and \(C = 22\,\mathrm{\mu F}\). Find its pulse length.
A: \(T = 1.1 \times 100\,000 \times 22 \times 10^{-6} = 2.42\,\mathrm{s}\).
Q: A 555 astable has \(R_1 = 4.7\,\mathrm{k\Omega}\), \(R_2 = 33\,\mathrm{k\Omega}\), \(C = 100\,\mathrm{nF}\). Find its frequency.
A: \(f = \dfrac{1.44}{(4700 + 66\,000) \times 10^{-7}} = 204\,\mathrm{Hz}\).
Q: An SR latch made from NAND gates has \(Q = 0\). \(\overline S\) is taken low and then returned high, with \(\overline R\) high throughout. What is \(Q\) afterwards?
A: \(Q = 1\): the low pulse sets it, and it holds.
Q: A D-type has \(\overline Q\) joined to D and a 1.0 kHz clock. What is the frequency at \(Q\)?
A: 500 Hz.
Q: How many flip-flops does a modulo-100 counter need?
A: \(2^7 = 128 \ge 100\) but \(2^6 = 64\) is too few, so 7.
Q: Write the Gray code for the number 5 (three bits).
A: Binary 101 gives Gray \(1,\ 0\oplus1 = 1,\ 1\oplus0 = 1\): 111.
Q: A 4-bit Johnson counter has how many states?
A: \(2 \times 4 = 8\).
Q: A NAND Schmitt oscillator or a Schmitt inverter astable uses 47 kΩ and 10 µF. Estimate its frequency.
A: \(f \approx 1/(RC) = 1/(47\,000 \times 10^{-5}) = 2.1\,\mathrm{Hz}\).
Q: A ripple counter of rising-edge D-types clocks each stage from \(Q\) instead of \(\overline Q\). Which way does it count, from 000?
A: Down: 000, 111, 110 and so on, because a stage now toggles when the one below goes from 0 to 1.
Q: A signal \(A\) goes to both inputs of an XOR gate, one directly and one through an inverter with 10 ns delay. The XOR of \(A\) and \(\overline A\) should be 1 always. What appears when \(A\) changes?
A: For about 10 ns both inputs are equal, so the output dips to 0: a glitch.
Q: State two things you must do to the supply and unused inputs of a new 74HC chip on a breadboard.
A: Fit a 100 nF capacitor across the supply pins close to the chip, and tie every unused input to the supply or 0 V.
Q: A D-type starts with \(Q = 0\). \(D\) is 0, 1, 1, 0 at four successive rising edges. Give \(Q\) after each edge.
A: 0, 1, 1, 0: \(Q\) takes the value of \(D\) at each edge.
Q: Which segments of a seven-segment display light to show the digit 1, and the digit 7?
A: 1 uses b and c; 7 uses a, b and c.
Q: Write hexadecimal 2F in binary and denary.
A: 0010 1111, which is \(2 \times 16 + 15 = 47\).
Q: Two D-types on one clock have \(D_1 = Q_0\) and \(D_0 = \overline{Q_1}\cdot\overline{Q_0}\). Find the sequence from 00, and what happens from 11.
A: 00, 01, 10, 00, a modulo-3 counter. From 11, \(D_1 = 1\) and \(D_0 = 0\), giving 10, which joins the loop.
Q: A switch bounces for up to 5.0 ms and feeds a 74HC14 whose upper threshold is 2.7 V on 5.0 V. With \(C = 100\,\mathrm{nF}\), choose an E24 pull-up resistor.
A: \(0.777RC \ge 5.0\,\mathrm{ms}\) gives \(R \ge 64.4\,\mathrm{k\Omega}\), so choose 68 kΩ.
Q: A 4-bit PISO register and a 4-bit SIPO register share a clock and one data wire. What is each for, and how many clocks move a word across?
A: The PISO turns four parallel bits into a serial stream; the SIPO turns it back into four parallel bits. Four clocks.
Q: Write 58 in BCD.
A: 0101 1000.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Explain what is meant by contact bounce and why it matters to a counter.
A: When a switch closes or opens, its contacts make and break several times over a few milliseconds [B1]. Each change looks like a pulse [B1], so a counter records several counts for one press [B1].
Q: [4 marks] ★ An LED with a forward voltage of 2.2 V is connected between a 5.0 V supply and the output of a gate that sinks current, the output being 0.20 V when low. Calculate a suitable E24 resistor for a current of no more than 8.0 mA, and the current it gives.
A: \(R \ge (5.0 - 2.2 - 0.20)/0.0080 = 325\,\mathrm{\Omega}\) [M1] [A1], so choose 330 Ω [B1]
\(I = 2.6/330 = 7.9\,\mathrm{mA}\) [A1]
Q: [5 marks] ★★ A fire door alarm must sound (\(A = 1\)) when the door is open (\(D = 1\)) and either the delay timer has expired (\(T = 1\)) or the fire alarm is active (\(F = 1\)), unless the key switch is turned (\(K = 1\)). Write a Boolean expression, and draw the logic in NAND form, naming each gate.
H: Write the sentence as AND, OR and NOT first.
A: \(A = D\cdot(T + F)\cdot\overline K\) [M1] [A1]
Expand: \(A = D\cdot T\cdot\overline K + D\cdot F\cdot\overline K\) [M1]
NAND gate 1 inverts K (inputs joined). NAND 2 takes D, T and \(\overline K\); NAND 3 takes D, F and \(\overline K\); NAND 4 takes the outputs of 2 and 3 and gives A [A1] [A1]
Q: [6 marks] ★★ A door-bell chime uses a 555 monostable with \(C = 47\,\mathrm{\mu F}\). (a) Choose \(R\) from E24 for a pulse of about 3 s. (b) Calculate the pulse length. (c) State what happens if the button is held down for longer than the pulse.
A: (a) \(R = 3.0/(1.1 \times 47 \times 10^{-6}) = 58.0\,\mathrm{k\Omega}\) [M1] [A1], so 56 kΩ or 62 kΩ [B1]
(b) With 56 kΩ, \(T = 1.1 \times 56\,000 \times 47 \times 10^{-6} = 2.90\,\mathrm{s}\) [M1] [A1]
(c) The output stays high until the button is released, because pin 2 is still below \(\tfrac13V_S\) [B1]
Q: [7 marks] ★★★ A 3-bit ripple up counter must count 0 to 4 and then restart. Each stage has a delay of 25 ns and the NAND gate 10 ns; the clear acts after a further 25 ns. (a) Explain which count to decode and which outputs feed the NAND. (b) Find the longest time the unwanted state exists. (c) State one advantage of a synchronous design.
H: Clear at the first unwanted count.
A: (a) The first unwanted count is 5, which is 101 [B1], so NAND \(Q_2\) and \(Q_0\) [M1] [A1]; earlier counts never have both [B1]
(b) After 101 appears, the NAND takes 10 ns and the clear 25 ns more, so about 35 ns [M1] [A1]
(c) All outputs change together on the clock edge, so there are no false intermediate states to upset other logic [B1]
Q: [8 marks] ★★★ A synchronous counter with D-types must run 00, 01, 10 and then return to 00, with 11 going to 00. (a) Complete the next-state table. (b) Find \(D_1\) and \(D_0\). (c) Draw the state diagram. (d) Explain why the unused state is included.
H: \(D_1\) is 1 when the next state has bit 1 equal to 1.
A: (a) 00 → 01, 01 → 10, 10 → 00, 11 → 00 [M1] [A1]
(b) \(D_1\) is 1 only from 01: \(D_1 = \overline{Q_1}\,Q_0\) [A1]. \(D_0\) is 1 only from 00: \(D_0 = \overline{Q_1}\,\overline{Q_0}\) [A1]
(c) A loop 00 → 01 → 10 → 00, with an arrow from 11 into 00 [B1] [B1]
(d) The circuit may start in 11 at power-on or from noise [B1], so it must lead back into the sequence rather than stick [B1]
Q: [8 marks] ★★★ A seed planter counts seeds from a sensor whose output is a slowly rising, noisy 0 to 5 V signal. The count is shown on a two-digit display and a buzzer sounds at 50 seeds. Describe the chain of blocks needed, giving a reason for each, and state how the buzzer is triggered.
H: Think of what each block must do to the signal in turn: clean, count, decode, detect.
A: Schmitt trigger to turn the slow, noisy signal into one clean edge per seed [B1] [B1]
Two decade (BCD) counters in cascade, the units overflow clocking the tens [B1] [B1]
Two decoder-drivers and seven-segment displays, with a resistor per segment [B1]
A logic gate detecting tens = 5 (0101: bits 0 and 2) with units = 0, or simply tens = 5 [B1] [B1]
A transistor to drive the buzzer, since a gate output cannot supply much current [B1]
Q: [6 marks] ★★ (a) A lamp must light when an odd number of the three switches \(P\), \(Q\), \(R\) are on. Show how to build this with one 8-to-1 multiplexer, and explain why a Karnaugh map would not help with gates. (b) A 4-to-1 multiplexer has \(D_0 = 0\), \(D_1 = 1\), \(D_2 = 1\), \(D_3 = 0\), with \(S_1 = A\) and \(S_0 = B\). Which logic gate has it become?
H: Number the rows of the truth table from 000 to 111, then mark the rows with one or three 1s.
A: (a) \(P\), \(Q\), \(R\) to \(S_2\), \(S_1\), \(S_0\). [B1]

The output is 1 in rows 001, 010, 100 and 111, so tie \(D_1, D_2, D_4, D_7\) to the supply and \(D_0, D_3, D_5, D_6\) to 0 V. [M1] [A1]

No two of these rows differ in only one bit, so no 1s on the map are next to each other and nothing can be grouped. [B1]

(b) \(Y\) is 1 for \(AB\) = 01 or 10 only [M1], so it is an **XOR** gate. [A1]
Q: [4 marks] ★★ A transition gate feeds a two-input NOR gate with a clock signal, and with the same signal passed through five inverters. Each gate has a delay of 8 ns. State which clock edge produces a pulse, how long the pulse lasts, and the output at all other times.
H: A NOR gate gives 1 only when both of its inputs are 0.
A: Both inputs are 0 only when the clock is 0 while the late, inverted copy still shows its old value, 0. [M1]

So the pulse comes just after a **falling** edge. [A1]

It lasts \(5 \times 8 = 40\,\mathrm{ns}\). [B1]

At all other times, including after a rising edge, the output is 0. [B1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A combination lock uses a two-bit state machine with D-types. It starts in 00. It accepts keys \(X\) (X = 1 for key A, 0 for key B) on each clock. The code is A then A then B. State 11 is "open" and holds until reset; a wrong key returns to 00. (a) List the transitions. (b) Find \(D_1\) and \(D_0\).
H: Name the states 00 (none), 01 (one right), 10 (two right), 11 (open).
H: Write D equations from the rows of the table that give a 1, with X as a third input.
A: (a) 00: X = 1 → 01, X = 0 → 00; 01: X = 1 → 10, X = 0 → 00; 10: X = 0 → 11, X = 1 → 00; 11 → 11 [M1] [A1] [A1]
(b) \(D_1\) is 1 for (01, X = 1), (10, X = 0) and both rows of 11: \(D_1 = \overline{Q_1}Q_0X + Q_1\overline{Q_0}\,\overline X + Q_1Q_0\) [M1] [A1]
\(D_0\) is 1 for (00, X = 1), (10, X = 0) and both rows of 11: \(D_0 = \overline{Q_1}\,\overline{Q_0}X + Q_1\overline{Q_0}\,\overline X + Q_1Q_0\) [M1] [A1]
Q: [6 marks] ★★★ A 555 astable must give 2.0 kHz with a duty cycle (time high ÷ period) of 60%, using \(C = 10\,\mathrm{nF}\). Find \(R_1\) and \(R_2\) and choose E24 values.
H: The duty cycle is \((R_1 + R_2)/(R_1 + 2R_2)\).
A: \(R_1 + 2R_2 = 1.44/(2000 \times 10^{-8}) = 72\,\mathrm{k\Omega}\) [M1] [A1]
\((R_1 + R_2) = 0.60 \times 72 = 43.2\,\mathrm{k\Omega}\), so \(R_2 = 72 - 43.2 = 28.8\,\mathrm{k\Omega}\) [M1] [A1]
\(R_1 = 14.4\,\mathrm{k\Omega}\). Choose 15 kΩ and 27 kΩ, giving 2.09 kHz and 61% [M1] [A1]
:::

:::quiz
? A NAND gate has one input tied to 0 V. Its output is
+ always high
- always low
- the inverse of the other input
- the same as the other input
> A NAND gives 0 only when all inputs are 1. With one input 0, the output is 1 whatever the other does.

? An LED connected between a supply and a gate output lights when the output is
- high
- floating
+ low
- changing
> It is sinking current: current flows from the supply through the LED into the output when the output is low.

? A 555 monostable with 1 MΩ and 10 µF gives a pulse of about
- 1.0 s
- 7.0 s
+ 11 s
- 14 s
> T = 1.1RC = 1.1 × 10⁶ × 10⁻⁵ = 11 s. The factor 0.7 belongs to the astable.

? In a 555 astable, increasing R2 only
- lowers the time high and raises the time low
+ lengthens both times and lowers the frequency
- raises the frequency
- changes the time low only
> R2 appears in both t_H and t_L, so both grow and the period grows.

? A NAND SR latch is set by
- a high pulse on S̄
- a high pulse on R̄
- a low pulse on R̄
+ a low pulse on S̄
> Its inputs are active low: pulling S̄ low forces Q high.

? A D-type flip-flop changes its output
- whenever D changes
- while the clock is high
+ at the active clock edge
- only when D is high
> It samples D at the edge and holds that value until the next edge.

? A ripple counter is faster to design than a synchronous one, but
- it uses more flip-flops
- it cannot count down
+ it shows false states while the carry ripples
- it needs no clock
> Each stage waits for the one before, so briefly wrong numbers appear.

? Which code changes only one bit between neighbouring numbers?
- BCD
- hexadecimal
- binary
+ Gray
> That is the definition of Gray code, which is why position encoders use it.

? A sequence generator powers up in an unused state that leads to another unused state, and back. It will
- reset itself to the first state
+ stay outside the intended sequence for ever
- skip one state and then continue
- work normally after one clock
> Unless unused states lead into the sequence, or a reset is added, it can be trapped.
:::

:::checklist What you can now do
- [ ] I can design a combinational circuit from words, through a truth table and Karnaugh map, to NAND gates.
- [ ] I can explain logic levels, sourcing and sinking, and pull-up and pull-down resistors.
- [ ] I can debounce a switch with an RC network and a Schmitt inverter.
- [ ] I can design monostable and astable circuits with a 555 timer.
- [ ] I can explain the NAND SR latch and the D-type flip-flop, with timing diagrams.
- [ ] I can use a 4-to-1 or 8-to-1 multiplexer, and make any truth table of three inputs with one.
- [ ] I can explain how a transition gate uses propagation delay to act on one clock edge.
- [ ] I can design ripple, synchronous and decade counters and shift registers.
- [ ] I can design a sequence generator with a state diagram and deal with unused states.
- [ ] I can use hexadecimal, BCD and Gray code.
:::

## Limits of the model

- Real edges are not instant, and a D-type needs D steady for a short time before and after the clock edge (setup and hold times). Break that and the output can hover or be wrong.
- Fast circuits see wires as transmission lines; reflections and crosstalk need layout rules.
- Large designs are written in a hardware description language and put on a programmable chip (FPGA), which first-year courses introduce.
- Where software can do the job, a microcontroller often replaces dozens of chips: see the next chapter.

:::recap
- Logic levels have ranges; noise margins protect them. Never leave an input floating. Sinking turns a load on with a low output.
- Design: words, truth table, Karnaugh map, NAND gates, check. Delays can cause glitches; decouple every chip.
- Debounce: RC plus Schmitt inverter.
- 555: \(T = 1.1RC\); \(t_H = 0.7(R_1 + R_2)C\), \(t_L = 0.7R_2C\), \(f = 1.44/((R_1 + 2R_2)C)\).
- NAND latch is active low; a D-type samples at the clock edge; \(\overline Q\) to D halves the frequency.
- A multiplexer copies the data input chosen by the select number. Three-input table on an 8-to-1: inputs to selects, output column to \(D_0\)–\(D_7\).
- A transition gate (signal plus its delayed inverse) gives a short pulse at one edge: this makes a latch edge triggered.
- Ripple counters ripple; synchronous counters change together. Clear at the first unwanted count.
- Sequence design: state diagram, next-state table, D equations, unused states back in.
- Gray code changes one bit at a time; BCD codes each digit separately.
:::

:::links
- explore: [CircuitVerse simulator](https://circuitverse.org/simulator) · CircuitVerse · build gates, flip-flops and counters and watch them run
- practise: [CircuitVerse book](https://learn.circuitverse.org/) · CircuitVerse · lessons with exercises on combinational and sequential logic
- explore: [Falstad circuit simulator](https://www.falstad.com/circuit/) · Falstad · see 555 and Schmitt circuits with live voltages
- practise: [Eduqas Electronics past papers](https://www.savemyexams.com/a-level/engineering/wjec-eduqas/electronics/past-papers/) · Save My Exams · digital design and timing questions [unofficial]
- read: [Eduqas Electronics qualification page](https://www.eduqas.co.uk/qualifications/electronics-asa-level/) · Eduqas · specification and Data Booklet

Links checked 23 December 2026.
:::

Next: [Microcontrollers and programming](#eng.micro)

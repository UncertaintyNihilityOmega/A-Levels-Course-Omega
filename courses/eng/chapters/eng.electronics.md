@chapter eng.electronics
@title Diodes, transistors and power supplies
@level as
@paper Eduqas Electronics Component 1 (section 1) and Component 2 (sections 6 to 8) · H404 section 6.4 · First-year degree
@time 9–11 hours
@summary A few millimetres of silicon can block, steer and amplify electric current. You will design LED circuits, transistor and MOSFET switches, a power supply that turns low-voltage a.c. into steady d.c., and the output stages that drive loudspeakers and motors.

:::why
A microcontroller pin can supply a few milliamps. The motor, lamp or solenoid it has to control may need an amp. Between the two sits a semiconductor switch, and the whole thing is fed by a power supply made from diodes. If you can design these parts, you can make electronics do physical work, and you can say why a circuit that is built wrongly smokes.
:::

## Before you start

You need voltage, current, resistance and power from [Electricity](#phys.electricity) and [D.C. circuits](#phys.dc), and potential dividers and capacitors from [Circuit analysis](#eng.electrical).

:::try Warm-up
Q: (#phys.dc) A 450 Ω resistor has 9.0 V across it. Find the current.
A: \(I = V/R = 9.0 / 450 = 0.020\,\mathrm{A} = 20\,\mathrm{mA}\).
Q: (#eng.electrical) A 9.0 V supply feeds 10 kΩ in series with 5.0 kΩ to 0 V. Find the voltage across the 5.0 kΩ resistor.
A: \(V = 9.0 \times 5.0/15 = 3.0\,\mathrm{V}\).
Q: (#phys.electricity) A lamp takes 0.25 A from 12 V. Find its power.
A: \(P = VI = 12 \times 0.25 = 3.0\,\mathrm{W}\).
:::

## Semiconductors: a material you can tune

A copper wire has many electrons free to move, so it conducts. Glass has almost none, so it insulates. Silicon sits in between, and, more usefully, you can change how well it conducts by adding tiny amounts of other elements.

:::def Semiconductor
A material, such as silicon, whose conductivity lies between that of a conductor and an insulator and can be changed greatly by adding small amounts of impurities, or by heat or light.
:::

Each silicon atom has four outer electrons. In a crystal it shares them with four neighbours in covalent bonds, so at absolute zero nothing is free to move. At room temperature, heat shakes a few electrons loose. Each escaping electron leaves a gap in a bond, called a **hole**. A neighbouring electron can jump into the gap, which moves the hole the other way. So in pure silicon current is carried by both free electrons (negative) and holes (which behave as positive charges). There are very few of either, so pure silicon conducts badly, and it conducts better when warmed, the opposite of a metal.

:::def Doping
Adding a small, controlled amount of an impurity to a semiconductor to increase the number of free charge carriers.
:::

- **n-type** silicon is doped with an element that has **five** outer electrons, such as phosphorus or arsenic. Four bond with the neighbours; the fifth is barely held and becomes free. Electrons are the **majority carriers**; the few holes are the **minority carriers**.
- **p-type** silicon is doped with an element that has **three** outer electrons, such as boron. One bond is left with a gap, a hole that a neighbouring electron can fill, so the hole moves. Holes are the majority carriers.

Doping does **not** charge the material. A phosphorus atom brings an extra proton as well as an extra electron, so n-type silicon is electrically neutral. The same is true of p-type.

## The p–n junction

Join a piece of p-type to a piece of n-type in one crystal. Near the boundary, free electrons from the n side wander into the p side and fill holes there. This leaves behind, on the n side, atoms that have lost an electron and are now positive. On the p side, atoms that have gained one are negative. These ions are fixed in the crystal and cannot move.

:::def Depletion layer
The thin region at a p–n junction that has lost its free charge carriers, leaving fixed positive ions on the n side and fixed negative ions on the p side.
:::

The two sheets of fixed charge make an electric field that pushes electrons back to the n side. The junction settles when the field just stops further diffusion. In silicon this leaves a **barrier** of about 0.7 V. A carrier needs that much help to get across.

:::html
<figure class="fig small"><svg viewBox="0 0 340 342" role="img" aria-label="Two p-n junctions. Forward bias: the positive terminal of the battery is joined to the p side, the depletion layer is narrow, holes move right and electrons move left across it, and current flows. Reverse bias: the positive terminal is joined to the n side, the depletion layer is wide and only a tiny leakage current flows."><text class="tl tb" x="170" y="14" text-anchor="middle">Forward bias: current flows</text><rect class="f1 s-ink sw1" x="50" y="34" width="104" height="56"/><rect class="f3 s-ink sw1" x="186" y="34" width="104" height="56"/><rect class="fp s-ink sw1" x="154" y="34" width="32" height="56"/><text class="tl" x="64" y="48" text-anchor="middle">p</text><text class="tl" x="276" y="48" text-anchor="middle">n</text><path class="ln thin" d="M158 46h8M174 46h8M178 42v8M158 62h8M174 62h8M178 58v8M158 78h8M174 78h8M178 74v8"/><circle class="fp s-ink sw1" cx="84" cy="60" r="3.5"/><circle class="fi" cx="256" cy="60" r="3.5"/><circle class="fp s-ink sw1" cx="104" cy="72" r="3.5"/><circle class="fi" cx="236" cy="72" r="3.5"/><circle class="fp s-ink sw1" cx="124" cy="60" r="3.5"/><circle class="fi" cx="216" cy="60" r="3.5"/><path class="ln" d="M50 62L26 62 26 120 152 120"/><path class="ln" d="M188 120L314 120 314 62 290 62"/><path class="ln" d="M152 107L152 133"/><path class="ln thick" d="M188 113L188 127"/><path class="ln-m dot" d="M152 120L188 120"/><text class="tl" x="143" y="110" text-anchor="middle">+</text><text class="tl" x="197" y="110" text-anchor="middle">−</text><path class="c1 sw2" d="M100 111L62 111" marker-end="url(#ahs)"/><text class="tl" x="80" y="136" text-anchor="middle">current</text><text class="tl tb" x="170" y="190" text-anchor="middle">Reverse bias: almost none</text><rect class="f1 s-ink sw1" x="50" y="210" width="78" height="56"/><rect class="f3 s-ink sw1" x="212" y="210" width="78" height="56"/><rect class="fp s-ink sw1" x="128" y="210" width="84" height="56"/><text class="tl" x="64" y="224" text-anchor="middle">p</text><text class="tl" x="276" y="224" text-anchor="middle">n</text><path class="ln thin" d="M131 222h8M173 222h8M177 218v8M131 238h8M173 238h8M177 234v8M131 254h8M173 254h8M177 250v8M145 222h8M187 222h8M191 218v8M145 238h8M187 238h8M191 234v8M145 254h8M187 254h8M191 250v8M159 222h8M201 222h8M205 218v8M159 238h8M201 238h8M205 234v8M159 254h8M201 254h8M205 250v8"/><circle class="fp s-ink sw1" cx="68" cy="236" r="3.5"/><circle class="fi" cx="272" cy="236" r="3.5"/><circle class="fp s-ink sw1" cx="86" cy="248" r="3.5"/><circle class="fi" cx="254" cy="248" r="3.5"/><circle class="fp s-ink sw1" cx="104" cy="236" r="3.5"/><circle class="fi" cx="236" cy="236" r="3.5"/><path class="ln" d="M50 238L26 238 26 296 152 296"/><path class="ln" d="M188 296L314 296 314 238 290 238"/><path class="ln" d="M188 283L188 309"/><path class="ln thick" d="M152 289L152 303"/><path class="ln-m dot" d="M152 296L188 296"/><text class="tl" x="197" y="286" text-anchor="middle">+</text><text class="tl" x="143" y="286" text-anchor="middle">−</text><text class="tl" x="248" y="312" text-anchor="middle">leakage only</text></svg><figcaption>A p–n junction. Forward bias narrows the depletion layer and current flows. Reverse bias widens it, and only a tiny leakage current crosses. Open circles are holes, filled circles are electrons, and the signs are fixed ions.</figcaption></figure>
:::

**Forward bias** means the positive terminal of the supply is joined to the p side. The supply pushes holes and electrons towards the junction, cancels the barrier, and the depletion layer shrinks. Once the applied voltage passes about 0.7 V, a large current flows.

**Reverse bias** joins the positive terminal to the n side. The majority carriers are pulled away from the junction, so the depletion layer grows and the barrier rises. Only the few minority carriers cross, giving a tiny **leakage current** that rises with temperature.

## Diodes and their characteristics

:::def Diode
A two-terminal component made from a p–n junction that lets current flow easily in one direction only, from the anode (p side) to the cathode (n side).
:::

On a diode symbol the triangle points the way conventional current can flow, and the bar marks the cathode. Real diodes have a band printed at the cathode end.

The **characteristic** of a component is its graph of current against voltage. Explore a diode's characteristic below: find the voltage where the current begins to climb.

:::html
<div class="widget" data-w="phys-iv" data-c="diode"></div>
:::

You should have seen almost no current until about 0.6 V, then a very steep rise. For design we replace this curve with a simple model.

:::key The constant-drop model of a silicon diode
- Forward biased and conducting: the voltage across it is 0.7 V, whatever the current.
- Otherwise: it passes no current.
:::

The model is good to a few tenths of a volt, which is enough for design. An **ideal diode** (0 V when conducting) is rougher still, and is only safe when the supply is much bigger than 0.7 V.

Three special diodes matter in this chapter.

:::def Light-emitting diode (LED)
A diode that gives out light when forward biased. Its forward voltage depends on its colour.
:::

:::def Zener diode
A diode designed to be used in reverse: once the reverse voltage reaches its breakdown voltage \(V_Z\), it conducts while holding that voltage nearly constant.
:::

:::def Photodiode
A diode used in reverse bias whose reverse current is proportional to the light falling on it.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Graph of current against voltage from minus 6.5 to plus 3 volts. The silicon diode curve is flat near zero until about 0.6 volts, then rises steeply through 10 milliamps at 0.7 volts. The red LED curve rises steeply near 2 volts. The zener follows the silicon diode when forward, stays near zero in reverse until minus 5.1 volts, then the current falls steeply negative."><path class="ax" d="M30 128L332.4 128" marker-end="url(#ahs)"/><path class="ax" d="M238 244L238 12" marker-end="url(#ahs)"/><path class="ax" d="M46 125L46 131"/><text class="ts" x="46" y="143" text-anchor="middle">−6</text><path class="ax" d="M78 125L78 131M110 125L110 131"/><text class="ts" x="110" y="143" text-anchor="middle">−4</text><path class="ax" d="M142 125L142 131"/><text class="ts" x="142" y="143" text-anchor="middle">−3</text><path class="ax" d="M174 125L174 131"/><text class="ts" x="174" y="143" text-anchor="middle">−2</text><path class="ax" d="M206 125L206 131"/><text class="ts" x="206" y="143" text-anchor="middle">−1</text><path class="ax" d="M270 125L270 131"/><text class="ts" x="270" y="143" text-anchor="middle">1</text><path class="ax" d="M302 125L302 131"/><text class="ts" x="302" y="143" text-anchor="middle">2</text><path class="ax" d="M235 236L241 236"/><text class="ts" x="232" y="240" text-anchor="end">−30</text><path class="ax" d="M235 200L241 200"/><text class="ts" x="232" y="204" text-anchor="end">−20</text><path class="ax" d="M235 164L241 164"/><text class="ts" x="232" y="168" text-anchor="end">−10</text><path class="ax" d="M235 92L241 92"/><text class="ts" x="232" y="96" text-anchor="end">10</text><path class="ax" d="M235 56L241 56"/><text class="ts" x="232" y="60" text-anchor="end">20</text><path class="ax" d="M235 20L241 20"/><text class="ts" x="232" y="24" text-anchor="end">30</text><text class="tl" x="330" y="158" text-anchor="end">V / V</text><text class="tl" x="230" y="11" text-anchor="end">I / mA</text><path class="c1 sw2" d="M238 128L250.8 127.9 254 127.3 255.6 126.2 257.2 123.1 257.8 120.7 258.5 117.2 259.1 111.8 259.8 103.9 260.4 92 261 74.3 261.7 47.9 262 30.1"/><path class="c2 sw2" d="M279.6 128L292.4 126.1 295.6 122.1 297.2 117.8 298.8 110.2 300.1 100.3 301 89.3 302 74 303 52.6 303.6 33.9 303.9 22.8"/><path class="c3 sw2" d="M97.2 128L87.6 128.3 82.8 129.5 79.6 132 77 136.9 74.8 146 73.2 157.7 71.9 172.3 70.6 194 69.7 217.2 69 232"/><text class="tl" x="262.3" y="14" text-anchor="middle">diode</text><text class="tl" x="312" y="50">red</text><text class="tl" x="312" y="64">LED</text><text class="tl" x="89" y="222">zener, 5.1 V</text></svg><figcaption>Characteristics on true scales. A silicon diode conducts from about 0.7 V, this red LED from about 2 V, and the 5.1 V zener also conducts backwards once the reverse voltage reaches 5.1 V. Forward, the zener behaves like the ordinary diode.</figcaption></figure>
:::

### LEDs need a resistor

Look at the LED curve. Near 2 V a change of 0.1 V changes the current by a large factor. If you connect an LED straight across a battery, nothing sets the current except the battery and the LED's tiny resistance, and the LED is destroyed. A **series resistor** takes up the spare voltage and fixes the current.

:::formula Series resistor for an LED
\[R = \frac{V_S - V_F}{I}\]
\(V_S\) supply voltage, \(V_F\) the LED's forward voltage, \(I\) the current you want (from the data sheet, often 5 to 20 mA). Choose an E24 value **at or above** the result, then check the current and the resistor's power \(I^2R\).
:::

:::eg A red LED (data sheet: \(V_F = 2.0\,\mathrm{V}\), greatest current 20 mA) is to run at about 15 mA from a 9.0 V battery. Choose the resistor and its power rating.
\[R = \frac{9.0 - 2.0}{0.015} = 467\,\mathrm{\Omega}\]
[M1] [A1]

**Choose E24 470 Ω**, the next value up. [B1] The current is then \(I = 7.0/470 = 14.9\,\mathrm{mA}\).

Power in the resistor: \(P = I^2R = (0.0149)^2 \times 470 = 0.104\,\mathrm{W}\), so a 0.25 W resistor is comfortable. [B1]

**Check.** The current is below the 20 mA limit, even if the battery is fresh at 9.6 V: \((9.6 - 2.0)/470 = 16.2\,\mathrm{mA}\).
:::

LEDs can share one resistor if they are in **series**, because the same current flows through all of them. Three of these red LEDs from 9.0 V would need \((9.0 - 3 \times 2.0)/0.015 = 200\,\mathrm{\Omega}\). Do not put LEDs in parallel on one resistor: the one with the lowest \(V_F\) takes most of the current.

:::warn Round towards safety
Rounding a resistor **up** gives less current; rounding **down** gives more. For an LED, go up. For a transistor's base resistor, as you will see, go down. Always ask which direction is safe.
:::

### Photodiodes turn light into current

In reverse bias, light striking the junction frees extra electrons and holes, and each one adds to the leakage current. The current is proportional to the light level over a very wide range and responds in microseconds or less, so photodiodes read the flashes on optical fibres. To turn the current into a voltage, pass it through a resistor: \(V = IR\).

:::eg A data sheet gives a photodiode current of 80 nA per lux (the lux is the unit of light level). The diode is reverse biased with a 56 kΩ resistor in series. Find the voltage across the resistor in an office at 500 lux.
\(I = 500 \times 80 \times 10^{-9} = 40\,\mathrm{\mu A}\). [B1]

\(V = IR = 40 \times 10^{-6} \times 56 \times 10^{3} = 2.24\,\mathrm{V}\). [M1] [A1]

**Check.** Dark: \(I \approx 0\), so \(V \approx 0\). Ten times brighter would ask for 22 V, so the diode would run out of supply voltage: the circuit works only up to a certain light level.
:::

## The npn transistor as a switch

A transistor lets a small current control a large one. The first one you meet is the **bipolar junction transistor**, npn type: a thin p-type layer between two n-type ones.

:::def npn transistor
A three-terminal semiconductor device, with collector (C), base (B) and emitter (E), in which a small current into the base controls a much larger current from collector to emitter.
:::

To conduct, the base–emitter junction must be forward biased, which needs about 0.7 V between base and emitter. Then the collector current is a multiple of the base current.

:::def Current gain, \(h_{FE}\)
The ratio of collector current to base current while the transistor is in its active region: \(I_C = h_{FE} I_B\). Typical values range from about 20 for power transistors to several hundred for small signal types.
:::

The transistor has three states.

| State | Base condition | Collector | Behaves like |
|---|---|---|---|
| Cut-off | \(V_{BE}\) below about 0.6 V | no current | open switch |
| Active | \(V_{BE} \approx 0.7\) V, small \(I_B\) | \(I_C = h_{FE}I_B\) | amplifier |
| Saturated | plenty of \(I_B\) | set by the load | closed switch |

:::def Saturation (of a transistor)
The state in which more base current no longer increases the collector current, because the collector current is limited by the load. The collector–emitter voltage is then small, about 0.2 V.
:::

A switch must be fully off or fully on. In the active state the transistor has a large voltage across it **and** a large current through it, so it wastes power and heats up.

:::warn \(I_C = h_{FE} I_B\) stops being true at saturation
A base current of 10 mA into a transistor with \(h_{FE} = 100\) does not force 1 A through a 12 V lamp that takes 0.20 A. The load cannot pass more than about 0.20 A, so the collector current stays there and the transistor saturates. Find \(I_C\) from the **load**, never from the base current, when the switch is on.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Left: npn transistor switch. The input drives the base through resistor R B, the load connects the supply to the collector, the emitter goes to 0 volts. Right: n-channel MOSFET switch. The input drives the gate, a resistor R G connects the gate to 0 volts, the load connects the supply to the drain and the source goes to 0 volts."><text class="tl tb" x="85" y="14" text-anchor="middle">npn switch</text><text class="tl tb" x="255" y="14" text-anchor="middle">MOSFET switch</text><path class="ln" d="M109 36L109 52"/><path class="ln thick" d="M95 36L123 36"/><text class="tl" x="130" y="40">+V<tspan class="ts" dy="3">S</tspan></text><rect class="f2 s-ink sw1" x="103" y="52" width="12" height="32"/><text class="tl" x="122" y="72">load</text><path class="ln" d="M109 84L109 88M81 108L97 108"/><path class="ln thick" d="M97 97L97 119"/><path class="ln" d="M97 104L109 96 109 88M97 112L109 120 109 128"/><path class="ln" d="M98 112.7L107 118.7" marker-end="url(#ahs)"/><path class="ln" d="M109 128L109 165M100 165L118 165M103.5 169L114.5 169M107 173L111 173"/><rect class="f2 s-ink sw1" x="42" y="102" width="32" height="12"/><path class="ln" d="M74 108L81 108M42 108L24 108"/><circle class="fp s-ink sw1" cx="20" cy="108" r="3"/><text class="tl" x="58" y="94" text-anchor="middle">R<tspan class="ts" dy="3">B</tspan></text><text class="tl" x="20" y="130" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><text class="ts" x="133" y="94" text-anchor="middle">C</text><text class="ts" x="133" y="130" text-anchor="middle">E</text><text class="ts" x="88" y="99" text-anchor="middle">B</text><text class="tl" x="84" y="182" text-anchor="middle">0 V</text><path class="ln" d="M279 36L279 52"/><path class="ln thick" d="M265 36L293 36"/><text class="tl" x="300" y="40">+V<tspan class="ts" dy="3">S</tspan></text><rect class="f2 s-ink sw1" x="273" y="52" width="12" height="32"/><text class="tl" x="292" y="72">load</text><path class="ln" d="M279 84L279 88M249 108L261 108"/><path class="ln thick" d="M261 97L261 119M267 95L267 102M267 105L267 111M267 114L267 121"/><path class="ln" d="M267 98.5L279 98.5 279 88M267 117.5L279 117.5 279 128M279 117.5L279 108"/><path class="ln" d="M279 108L269 108" marker-end="url(#ahs)"/><path class="ln" d="M279 128L279 165M270 165L288 165M273.5 169L284.5 169M277 173L281 173M249 108L194 108"/><circle class="fp s-ink sw1" cx="190" cy="108" r="3"/><text class="tl" x="190" y="96" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><circle class="fi" cx="222" cy="108" r="2.8"/><path class="ln" d="M222 108L222 120"/><rect class="f2 s-ink sw1" x="216" y="120" width="12" height="32"/><path class="ln" d="M222 152L222 165M213 165L231 165M216.5 169L227.5 169M220 173L224 173"/><text class="tl" x="235" y="140">R<tspan class="ts" dy="3">G</tspan></text><text class="ts" x="303" y="94" text-anchor="middle">D</text><text class="ts" x="303" y="130" text-anchor="middle">S</text><text class="ts" x="252" y="99" text-anchor="middle">G</text></svg><figcaption>Two low-side switches. The load sits between the supply and the switch, and the control signal is measured from 0 V. The MOSFET has a resistor \(R_G\) that holds its gate at 0 V when nothing drives it.</figcaption></figure>
:::

### Designing the switch

The collector current of a saturated transistor is set by the load, so find it first. The gain \(h_{FE}\) varies a great deal between two transistors of the same type and falls in the cold, so use the **smallest** value on the data sheet, then give the base **five times** the current that would only just be enough.

:::steps
1. Find the load current \(I_C\). Taking \(V_{CE} = 0\) gives the largest current the load can draw, which keeps the design on the safe side.
2. Find the smallest base current that could work: \(I_C / h_{FE(\min)}\).
3. Make the base current five times that: \(I_B = 5 I_C / h_{FE(\min)}\).
4. Choose \(R_B = (V_{in} - 0.7)/I_B\) and round **down** to an E24 value.
5. Check the source (pin or gate) can supply \(I_B\), and that the transistor's ratings exceed \(I_C\) and the supply voltage.
:::

:::eg A 3.3 V microcontroller pin, which can supply at most 20 mA, must switch a 12 V lamp that takes 0.20 A. The transistor's data sheet gives \(h_{FE(\min)} = 100\) and \(V_{CE(\mathrm{sat})} = 0.2\,\mathrm{V}\). Design the base resistor and check the circuit.
\(I_C / h_{FE} = 0.20/100 = 2.0\,\mathrm{mA}\), so \(I_B = 5 \times 2.0 = 10\,\mathrm{mA}\). [M1] [A1]

\[R_B = \frac{3.3 - 0.7}{0.010} = 260\,\mathrm{\Omega}\]
[M1]

Round down to **240 Ω** [A1], giving \(I_B = 2.6/240 = 10.8\,\mathrm{mA}\). The pin can supply it: 10.8 mA is below 20 mA. [B1]

**Power in the transistor** when on: \(P = V_{CE}I_C + V_{BE}I_B = 0.2 \times 0.20 + 0.7 \times 0.0108 = 0.048\,\mathrm{W}\). A small transistor copes easily. [B1]

**When the pin is at 0 V:** no base current, so no collector current. The transistor then has the whole 12 V across it, so it must be rated for more than 12 V.
:::

### A night light: the transistor reads a sensor

A light-dependent resistor (LDR) has a high resistance in the dark and a low one in light. Put it at the bottom of a potential divider and the junction voltage **rises** when it gets dark. Try the divider: change the light level and watch the output voltage.

:::html
<div class="widget" data-w="phys-divider" data-mode="ldr" data-pos="bottom" data-vin="9" data-r="10"></div>
:::

You should have seen the output climb as the light falls. Now connect that junction to a transistor base.

:::html
<figure class="fig small"><svg viewBox="0 0 320 216" role="img" aria-label="Night light circuit on a 9 volt supply. A 10 kilohm resistor from plus 9 volts and a light dependent resistor to 0 volts form a potential divider. Their junction drives the base of an npn transistor. In the collector, a 330 ohm resistor and an LED connect to plus 9 volts. The emitter goes to 0 volts."><path class="ln" d="M60 28L236 28"/><text class="tl" x="250" y="32">+9 V</text><circle class="fp s-ink sw1" cx="240" cy="28" r="3"/><circle class="fi" cx="60" cy="28" r="2.8"/><path class="ln" d="M60 28L60 48"/><rect class="f2 s-ink sw1" x="54" y="48" width="12" height="32"/><text class="tl" x="47" y="68" text-anchor="end">10 kΩ</text><path class="ln" d="M60 80L60 132"/><circle class="fi" cx="60" cy="116" r="2.8"/><rect class="f2 s-ink sw1" x="54" y="132" width="12" height="32"/><path class="ln thin" d="M30 124L46 136" marker-end="url(#ahs)"/><path class="ln thin" d="M30 135L46 147" marker-end="url(#ahs)"/><text class="tl" x="46" y="172" text-anchor="end">LDR</text><path class="ln" d="M60 164L60 191M51 191L69 191M54.5 195L65.5 195M58 199L62 199M60 116L174 116M174 116L190 116"/><path class="ln thick" d="M190 105L190 127"/><path class="ln" d="M190 112L202 104 202 96M190 120L202 128 202 136"/><path class="ln" d="M191 120.7L200 126.7" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="196" y="36" width="12" height="32"/><text class="tl" x="216" y="56">330 Ω</text><circle class="fi" cx="202" cy="28" r="2.8"/><path class="ln" d="M202 28L202 36M202 68L202 76"/><path class="f2 s-ink sw1" d="M209 76L195 76 202 88Z"/><path class="ln" d="M209 88L195 88"/><path class="ln thin" d="M212 76L220 68" marker-end="url(#ahs)"/><path class="ln thin" d="M212 83L220 75" marker-end="url(#ahs)"/><text class="tl" x="228" y="88">LED</text><path class="ln" d="M202 88L202 96M202 136L202 191M193 191L211 191M196.5 195L207.5 195M200 199L204 199"/><text class="tl" x="116" y="108" text-anchor="middle">0.7 V when on</text></svg><figcaption>A night light. In the dark the LDR's resistance rises, the base voltage climbs to 0.7 V, and the transistor lights the LED.</figcaption></figure>
:::

:::eg In the circuit above, the data sheet gives the LDR as 500 Ω in daylight and 200 kΩ in darkness. The LED has \(V_F = 2.0\,\mathrm{V}\) and the transistor \(h_{FE(\min)} = 200\). Show that the LED is off in daylight and fully on in the dark.
**Load current:** \(I_C = (9.0 - 2.0)/330 = 21.2\,\mathrm{mA}\) (taking \(V_{CE} = 0\)). [B1]

**Base current needed:** \(5 \times 21.2/200 = 0.53\,\mathrm{mA}\). [M1]

**Daylight:** if the base takes nothing, the junction is at \(9.0 \times 0.5/10.5 = 0.43\,\mathrm{V}\). That is below 0.7 V, so the transistor is off and the assumption holds. [A1]

**Darkness:** the unloaded junction would be near 9 V. But the base and emitter form a diode, so the base cannot rise much above 0.7 V: it holds (clamps) the junction there. Current through the 10 kΩ resistor is \((9.0 - 0.7)/10 = 0.83\,\mathrm{mA}\). The LDR takes \(0.7/200 = 0.004\,\mathrm{mA}\), leaving \(I_B = 0.83\,\mathrm{mA}\). [M1]

This exceeds 0.53 mA, so the transistor is saturated and the LED is fully on. [A1]

**Decide.** The LED starts to glow when the LDR reaches \(0.7 \times 10/8.3 = 0.84\,\mathrm{k\Omega}\), and is fully on only above about 2.3 kΩ: saturation design needs 0.53 mA into the base, which leaves \(0.83 - 0.53 = 0.30\,\mathrm{mA}\) for the LDR, so \(R = 0.7/0.30 = 2.3\,\mathrm{k\Omega}\). At dusk the LED fades up rather than switching. To make it snap on, use the Schmitt trigger in [Op-amps and filters](#eng.opamps).
:::

Notice that the 10 kΩ resistor also protects the base: however dark it gets, the base current cannot exceed 0.83 mA. Without a resistor, a base connected straight to a supply would take a huge current and be destroyed.

## The MOSFET as a switch

:::def MOSFET (n-channel, enhancement)
A field-effect transistor with three terminals, gate (G), drain (D) and source (S), in which the voltage between gate and source controls the current from drain to source. The gate is insulated, so it takes almost no steady current.
:::

The gate is one plate of a tiny capacitor with a layer of insulating oxide under it. A positive gate voltage pulls electrons into a thin channel beneath, joining source and drain. Below a **threshold voltage** there is no channel. In this course the threshold is 3 V, and above it the drain current the channel can carry is set by the gate voltage.

:::formula MOSFET model
\[I_D = g_M (V_{GS} - 3)\]
\[P = I_D^2\, r_{DS(\mathrm{on})}\]
\(g_M\) is the transconductance in siemens (A V⁻¹), \(V_{GS}\) the gate–source voltage and \(r_{DS(\mathrm{on})}\) the drain–source resistance when fully on. The first formula gives the **most** current the channel will pass. If the load asks for less, the MOSFET is fully on and acts as a small resistor.
:::

So a MOSFET switch needs \(g_M(V_{GS} - 3)\) to be **at least** the load current, with a good margin. Then the power wasted is \(I^2 r_{DS(\mathrm{on})}\), with \(I\) the load current.

:::cols
:::col npn transistor
- Controlled by a base **current**.
- On: about 0.2 V across it, plus a little base power.
- Needs a base resistor.
- A small load: cheap and simple.
:::
:::col MOSFET
- Controlled by a gate **voltage**.
- On: a small resistance, \(r_{DS(\mathrm{on})}\).
- Gate takes current only while it charges or discharges.
- Large loads and fast switching.
:::
:::

A floating gate picks up charge and can switch itself on. The **gate resistor** \(R_G\) (often 10 kΩ to 1 MΩ, to 0 V) pulls it low when nothing drives it, for example while a microcontroller is starting up. Because the gate is a capacitor, a fast pulse train needs a driver able to charge and discharge it quickly.

:::eg A 5.0 V logic output (at most 20 mA) must switch a 12 V fan that takes 0.75 A. Choose between an npn transistor with \(h_{FE(\min)} = 50\) and \(V_{CE(\mathrm{sat})} = 0.3\,\mathrm{V}\), and a MOSFET with \(g_M = 0.50\,\mathrm{S}\) and \(r_{DS(\mathrm{on})} = 0.10\,\mathrm{\Omega}\).
**npn:** \(I_B = 5 \times 0.75/50 = 75\,\mathrm{mA}\). [M1] The logic output cannot supply that. [A1]

**MOSFET:** channel current at 5.0 V is \(I_D = 0.50 \times (5.0 - 3) = 1.0\,\mathrm{A}\). [M1] This exceeds 0.75 A, so it is fully on. [A1]

Power: \(P = 0.75^2 \times 0.10 = 0.056\,\mathrm{W}\), so no heat sink is needed. [B1]

**Choose the MOSFET.** [B1] It takes no steady gate current and wastes a quarter of the npn's \(0.3 \times 0.75 = 0.23\,\mathrm{W}\). Note the limit: from a 3.3 V output the same MOSFET passes only \(0.50 \times 0.3 = 0.15\,\mathrm{A}\) and would not switch the fan properly. A **logic-level** MOSFET with a lower threshold would be needed.
:::

### Inside the channel: bias and pinching

The steady voltage applied to a device to set how it works is called its **bias**. Two bias voltages shape a MOSFET's channel: \(V_{GS}\), from gate to source, and \(V_{DS}\), from drain to source.

**The gate bias sets how thick the channel is.** Below 3 V there is none. Above that, each extra volt on the gate pulls in more electrons, so the channel carries more.

**The drain voltage makes it uneven.** When \(V_{DS}\) is small, the whole channel is at nearly the source's voltage. It is equally thick all along and behaves as a resistor: double \(V_{DS}\) and you double the current. Now raise \(V_{DS}\). The voltage inside the channel climbs from 0 at the source to \(V_{DS}\) at the drain. What holds the channel open at any point is the gate voltage **minus** the voltage in the channel there. At the drain end that is only \(V_{GS} - V_{DS}\), so the channel is thinner there. When it falls to the 3 V threshold, the channel closes to nothing at that end.

:::def Pinch-off
The narrowing of a MOSFET's channel to nothing at the drain end, reached when \(V_{DS}\) equals \(V_{GS}\) minus the threshold voltage. Beyond it the drain current stays almost constant.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 276" role="img" aria-label="Two cross-sections of an n-channel enhancement MOSFET. Each has a p-type block with two n-type regions, source and drain, and a gate on a thin oxide layer between them. Top, small drain-source voltage: the channel joining source to drain has the same thickness all along. Bottom, large drain-source voltage: the channel is thick at the source and tapers to nothing just short of the drain."><text class="tl" x="165" y="14" text-anchor="middle">small V<tspan class="ts" dy="3">DS</tspan><tspan dy="-3">: even channel</tspan></text><rect class="fm s-ink sw1" x="30" y="70" width="270" height="56"/><rect class="f2 s-ink sw1" x="45" y="70" width="55" height="24"/><rect class="f2 s-ink sw1" x="230" y="70" width="55" height="24"/><rect class="fp s-ink sw1" x="100" y="62" width="130" height="8"/><rect class="fm2 s-ink sw1" x="108" y="46" width="114" height="16"/><path class="fi" d="M100 70H230V77H100Z"/><path class="ln" d="M66 30L66 70"/><text class="tl" x="76" y="36">S</text><path class="ln" d="M165 30L165 46"/><text class="tl" x="175" y="36">G</text><path class="ln" d="M268 30L268 70"/><text class="tl" x="278" y="36">D</text><text class="ts" x="72" y="87" text-anchor="middle">n</text><text class="ts" x="258" y="87" text-anchor="middle">n</text><text class="ts" x="165" y="117" text-anchor="middle">p-type silicon</text><text class="tl" x="165" y="152" text-anchor="middle">large V<tspan class="ts" dy="3">DS</tspan><tspan dy="-3">: pinched at the drain</tspan></text><rect class="fm s-ink sw1" x="30" y="208" width="270" height="56"/><rect class="f2 s-ink sw1" x="45" y="208" width="55" height="24"/><rect class="f2 s-ink sw1" x="230" y="208" width="55" height="24"/><rect class="fp s-ink sw1" x="100" y="200" width="130" height="8"/><rect class="fm2 s-ink sw1" x="108" y="184" width="114" height="16"/><path class="fi" d="M100 208H216L100 220Z"/><path class="ln" d="M66 168L66 208"/><text class="tl" x="76" y="174">S</text><path class="ln" d="M165 168L165 184"/><text class="tl" x="175" y="174">G</text><path class="ln" d="M268 168L268 208"/><text class="tl" x="278" y="174">D</text><text class="ts" x="72" y="225" text-anchor="middle">n</text><text class="ts" x="258" y="225" text-anchor="middle">n</text><text class="ts" x="165" y="255" text-anchor="middle">p-type silicon</text><text class="ts" x="165" y="98" text-anchor="middle">channel</text><path class="ln thin" d="M216 210L224 232"/><text class="ts" x="240" y="244" text-anchor="middle">pinch-off</text></svg><figcaption>Inside an n-channel MOSFET. A small drain voltage leaves an even channel. A large one leaves too little gate voltage near the drain to hold the channel open there.</figcaption></figure>
:::

The current does not stop at pinch-off. Electrons reaching the narrow end are swept across the small gap to the drain. Any further rise in \(V_{DS}\) falls across that gap, so the rest of the channel, and the current, hardly change.

:::html
<figure class="fig small"><svg viewBox="0 0 340 232" role="img" aria-label="Three curves of drain current against drain-source voltage for gate-source voltages of 4, 5 and 6 volts. Each rises from zero, bends over and becomes level: at 0.5 amperes from 1 volt, 1.0 ampere from 2 volts and 1.5 amperes from 3 volts. A dashed line through the points where they level off separates the ohmic region on the left from the saturation region on the right."><path class="ax" d="M44 196L326.2 196"/><path class="ax" d="M44 196L44 25.8"/><path class="ax" d="M44 196L44 200"/><text class="ts" x="44" y="213" text-anchor="middle">0</text><path class="ax" d="M112 196L112 200"/><text class="ts" x="112" y="213" text-anchor="middle">2</text><path class="ax" d="M180 196L180 200"/><text class="ts" x="180" y="213" text-anchor="middle">4</text><path class="ax" d="M248 196L248 200"/><text class="ts" x="248" y="213" text-anchor="middle">6</text><path class="ax" d="M316 196L316 200"/><text class="ts" x="316" y="213" text-anchor="middle">8</text><path class="ax" d="M40 150L44 150"/><text class="ts" x="36" y="154" text-anchor="end">0.5</text><path class="ax" d="M40 104L44 104"/><text class="ts" x="36" y="108" text-anchor="end">1.0</text><path class="ax" d="M40 58L44 58"/><text class="ts" x="36" y="62" text-anchor="end">1.5</text><path class="c1 sw2" d="M44 196Q61 150 78 150H316"/><text class="tl" x="316" y="144" text-anchor="end">V<tspan class="ts" dy="3">GS</tspan><tspan dy="-3"> = 4 V</tspan></text><path class="c1 sw2" d="M44 196Q71.2 104 112 104H316"/><text class="tl" x="316" y="98" text-anchor="end">V<tspan class="ts" dy="3">GS</tspan><tspan dy="-3"> = 5 V</tspan></text><path class="c1 sw2" d="M44 196Q78 58 146 58H316"/><text class="tl" x="316" y="52" text-anchor="end">V<tspan class="ts" dy="3">GS</tspan><tspan dy="-3"> = 6 V</tspan></text><path class="ln-m thin dash" d="M44 196L163 35"/><text class="tl" x="79.7" y="37.8" text-anchor="middle">ohmic</text><text class="tl" x="171" y="39">saturation: level</text><text class="tl" x="8" y="14">I<tspan class="ts" dy="3">D</tspan><tspan dy="-3"> / A</tspan></text><text class="tl" x="330" y="228" text-anchor="end">V<tspan class="ts" dy="3">DS</tspan><tspan dy="-3"> / V</tspan></text></svg><figcaption>Drain current against drain–source voltage in the course's model, with gate voltages of 4, 5 and 6 V and \(g_M = 0.50\,\mathrm{S}\). Left of the dashed line the MOSFET is ohmic; to the right the current is level.</figcaption></figure>
:::

:::key The two regions of a MOSFET
- **Ohmic region**, \(V_{DS} < V_{GS} - 3\): the channel acts as a resistor. A switch that is fully on works here, with a small \(V_{DS}\) and little heat.
- **Saturation region**, \(V_{DS} \ge V_{GS} - 3\): the channel is pinched off and limits the current to about \(g_M(V_{GS} - 3)\), whatever \(V_{DS}\) is.
:::

:::warn Two meanings of saturation
A **bipolar** transistor in saturation is fully on, with only about 0.2 V across it. A **MOSFET** in its saturation region is holding the current back, perhaps with volts across it. A switch must avoid it.
:::

:::eg A MOSFET with \(g_M = 0.40\,\mathrm{S}\) and \(r_{DS(\mathrm{on})} = 0.25\,\mathrm{\Omega}\) has 6.0 V on its gate and switches a load on a 12 V supply. Find the region, \(V_{DS}\) and the heat in the MOSFET for loads of (a) 20 Ω and (b) 6.0 Ω. (c) What changes for the 6.0 Ω load with 10 V on the gate? [6 marks]
**Limit.** \(g_M(V_{GS} - 3) = 0.40 \times 3.0 = 1.2\,\mathrm{A}\), [M1] and pinch-off comes at \(V_{DS} = 3.0\,\mathrm{V}\). [A1]

**(a)** Fully on, \(I = 12/20.25 = 0.593\,\mathrm{A}\), below 1.2 A: **ohmic**. \(V_{DS} = 0.593 \times 0.25 = 0.15\,\mathrm{V}\) and \(P = 0.593^2 \times 0.25 = 0.088\,\mathrm{W}\). [B1]

**(b)** Fully on would need \(12/6.25 = 1.92\,\mathrm{A}\), more than the channel passes: **saturation**, so \(I = 1.2\,\mathrm{A}\). [M1]

\(V_{DS} = 12 - 1.2 \times 6.0 = 4.8\,\mathrm{V}\), above 3.0 V as it should be, and \(P = 4.8 \times 1.2 = 5.8\,\mathrm{W}\). [A1]

**(c)** The limit becomes \(0.40 \times 7.0 = 2.8\,\mathrm{A}\), so it is ohmic again: \(I = 1.92\,\mathrm{A}\), \(V_{DS} = 0.48\,\mathrm{V}\), \(P = 0.92\,\mathrm{W}\). [B1]

**Decision.** With 6.0 V on the gate the 6.0 Ω load gets too little current and the MOSFET gets over six times the heat. Drive the gate harder, or choose a MOSFET with a larger \(g_M\).
:::

### Heat

Every switch wastes some power as heat in a tiny chip, and the data sheet gives a greatest **junction temperature**. The heat must pass through thermal resistances to reach the air, exactly as in [Heat transfer](#eng.heat). With no heat sink, \(\theta_j = \theta_a + P R_{ja}\). With a sink, \(\theta_j = \theta_a + P(R_{jc} + R_{cs} + R_{sa})\): junction to case, case to sink, sink to air.

:::eg A MOSFET with \(r_{DS(\mathrm{on})} = 0.25\,\mathrm{\Omega}\) switches a 4.0 A motor. Data: \(R_{ja} = 60\) °C W⁻¹, \(R_{jc} = 1.5\), \(R_{cs} = 0.5\). The air inside the box is at 40 °C and the junction must stay below 125 °C. Sinks of \(R_{sa}\) = 25, 15 and 8 °C W⁻¹ are available. Choose.
\(P = I^2 r_{DS(\mathrm{on})} = 4.0^2 \times 0.25 = 4.0\,\mathrm{W}\). [B1]

With no sink: \(\theta_j = 40 + 4.0 \times 60 = 280\) °C. It would fail. [B1]

Largest sink resistance allowed: \(R_{sa} \le (125 - 40)/4.0 - (1.5 + 0.5) = 19.25\) °C W⁻¹. [M1] [A1]

**Choose the 15 °C W⁻¹ sink:** \(\theta_j = 40 + 4.0 \times 17 = 108\) °C. [B1]

The 25 sink gives 148 °C and fails. The 8 sink works (80 °C) but is larger and dearer than needed.
:::

For motor **speed** control, the switch is turned on and off many times a second, as in [Transformers, motors and generators](#eng.motors). It spends almost all its time fully on or fully off, so it stays cool.

## Relays, motors and solenoids

Coils turn current into force. A **solenoid** pulls a plunger; a **motor** turns a shaft.

:::def Relay
An electrically operated switch: a current through a coil makes a magnetic field that moves contacts in a separate circuit.
:::

A relay lets a small d.c. circuit switch a different one, with no electrical connection between them. The catch in all three is **inductance**. From [Circuit analysis](#eng.electrical), \(v = L\,\mathrm di/\mathrm dt\): a coil resists a change of current. If a switch cuts the current very fast, the coil pushes the collector voltage up as far as it needs to keep the current going.

:::eg A relay coil of inductance 0.20 H carries 40 mA. A transistor switches it off in about 1.0 μs. Estimate the voltage across the coil and the energy stored in it.
\(v = L \,\Delta i/\Delta t = 0.20 \times 0.040/1.0 \times 10^{-6} = 8000\,\mathrm{V}\). [M1] [A1]

Energy: \(E = \tfrac12 L I^2 = 0.5 \times 0.20 \times 0.040^2 = 1.6 \times 10^{-4}\,\mathrm{J}\). [B1]

**Check.** A small transistor rated at 40 V would be destroyed. In practice the voltage is limited by sparks or breakdown, which is exactly the damage.
:::

The cure is a diode across the coil, the wrong way round for the supply.

:::def Flyback diode
A diode connected in reverse across a coil, so that when the current is switched off it gives the current a loop to flow round until the stored energy is used up.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 320 200" role="img" aria-label="Relay coil between plus 12 volts and the collector of an npn transistor, with a diode across the coil, its cathode to plus 12 volts. An arrow loop shows that after switch off, current flows from the bottom of the coil through the diode back to the top of the coil."><path class="ln thick" d="M120 26L236 26"/><text class="tl" x="246" y="30">+12 V</text><path class="ln" d="M150 26L150 62"/><circle class="fi" cx="150" cy="46" r="2.8"/><path class="ln sw2" d="M150 62a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9"/><path class="ln" d="M150 98L150 130"/><circle class="fi" cx="150" cy="112" r="2.8"/><text class="tl" x="137" y="84" text-anchor="end">relay coil</text><path class="ln" d="M150 46L206 46 206 74"/><path class="f2 s-ink sw1" d="M199 86L213 86 206 74Z"/><path class="ln" d="M199 74L213 74M206 86L206 112 150 112"/><text class="tl" x="222" y="84">diode</text><path class="ln" d="M122 150L138 150"/><path class="ln thick" d="M138 139L138 161"/><path class="ln" d="M138 146L150 138 150 130M138 154L150 162 150 170"/><path class="ln" d="M139 154.7L148 160.7" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="78" y="144" width="32" height="12"/><path class="ln" d="M110 150L122 150M78 150L48 150"/><circle class="fp s-ink sw1" cx="44" cy="150" r="3"/><text class="tl" x="94" y="136" text-anchor="middle">R<tspan class="ts" dy="3">B</tspan></text><text class="tl" x="44" y="172" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan><tspan dy="-3"> = 0</tspan></text><path class="ln" d="M150 170L150 185M141 185L159 185M144.5 189L155.5 189M148 193L152 193"/><path class="c1 sw2" d="M166 100L195 100" marker-end="url(#ahs)"/><path class="c1 sw2" d="M218 70L218 52" marker-end="url(#ahs)"/><path class="c1 sw2" d="M192 36L164 36" marker-end="url(#ahs)"/></svg><figcaption>When the transistor switches off, the coil's current cannot stop at once. It circulates through the diode until it dies away.</figcaption></figure>
:::

Trace the loop. While the transistor is on, the diode is reverse biased and does nothing. When the transistor turns off, the bottom of the coil jumps up until it is 0.7 V above the supply, the diode conducts, and the current circles through coil and diode. The collector never goes above about \(12 + 0.7 = 12.7\,\mathrm{V}\). The current then dies away with time constant \(L/R\), where \(R\) is the coil's resistance. The diode must carry the coil current and survive the supply voltage in reverse.

:::eg A 5.0 V logic output must switch a 12 V relay whose coil has a resistance of 300 Ω and an inductance of 0.20 H. The transistor has \(h_{FE(\min)} = 100\). Design the driver.
Coil current: \(I_C = 12/300 = 40\,\mathrm{mA}\). [B1]

\(I_B = 5 \times 40/100 = 2.0\,\mathrm{mA}\). [M1]

\(R_B = (5.0 - 0.7)/0.0020 = 2150\,\mathrm{\Omega}\), round down to **2.0 kΩ**, giving 2.15 mA. [A1]

Flyback diode across the coil, cathode to +12 V, rated above 40 mA and well above 12 V. [B1]

Decay time constant: \(L/R = 0.20/300 = 0.67\,\mathrm{ms}\), so the current has almost gone after \(5L/R = 3.3\,\mathrm{ms}\). [B1]

**Check.** The relay releases a few milliseconds late. That is usually harmless. Where it matters, a zener diode in series with the flyback diode lets the current fall faster, at the cost of a higher collector voltage.
:::

A motor behaves like a coil too, and needs the same diode. It also draws far more current when starting than when running, because a turning motor generates a voltage that opposes the supply and a stationary one does not. Size the switch for the **starting (stall)** current.

## Power supplies 1: rectifying and smoothing

Electronics needs steady d.c., but the mains supplies a.c. A transformer first steps the voltage down (see [Transformers, motors and generators](#eng.motors)). Everything here starts from the low-voltage output of a sealed transformer or a signal generator: never work on mains wiring.

A secondary quoted as "12 V" is 12 V **rms**. Its peak is \(V_0 = \sqrt2\,V_{\mathrm{rms}}\), here \(17.0\,\mathrm{V}\).

:::def Rectification
Converting alternating current into current that flows in one direction only.
:::

- A **half-wave** rectifier is a single diode in series. It passes the positive half cycles and blocks the negative ones. It wastes half the supply. Its output peak is \(V_0 - 0.7\).
- A **full-wave (bridge)** rectifier uses four diodes so that both halves of the cycle give current the same way through the load. Two diodes conduct at a time, so its output peak is \(V_0 - 1.4\).

:::html
<figure class="fig small"><svg viewBox="0 0 340 372" role="img" aria-label="Bridge rectifier drawn twice. Four diodes in two columns between a positive rail and a negative rail, with the a.c. supply between the middle points A and B and a load resistor between the rails. When A is positive the current flows from A up through D1 to the positive rail, down through the load, along the negative rail and up through D4 to B. When B is positive it flows from B up through D2, down through the load and up through D3 to A."><text class="tl tb" x="170" y="14" text-anchor="middle">Half cycle with A positive</text><path class="ln" d="M80 46L280 46M80 160L280 160M80 46L80 70"/><path class="f2 s-ink sw1" d="M73 82L87 82 80 70Z"/><path class="ln" d="M73 70L87 70M80 82L80 127"/><path class="f2 s-ink sw1" d="M73 139L87 139 80 127Z"/><path class="ln" d="M73 127L87 127M80 139L80 160"/><circle class="fi" cx="80" cy="106" r="2.8"/><text class="tl" x="102" y="79" text-anchor="middle">D1</text><text class="tl" x="102" y="136" text-anchor="middle">D3</text><path class="ln" d="M200 46L200 70"/><path class="f2 s-ink sw1" d="M193 82L207 82 200 70Z"/><path class="ln" d="M193 70L207 70M200 82L200 127"/><path class="f2 s-ink sw1" d="M193 139L207 139 200 127Z"/><path class="ln" d="M193 127L207 127M200 139L200 160"/><circle class="fi" cx="200" cy="106" r="2.8"/><text class="tl" x="178" y="79" text-anchor="middle">D2</text><text class="tl" x="178" y="136" text-anchor="middle">D4</text><circle class="fi" cx="200" cy="46" r="2.8"/><circle class="fi" cx="200" cy="160" r="2.8"/><path class="ln" d="M80 106L126 106"/><circle class="f2 s-ink sw1" cx="140" cy="106" r="14"/><path class="ln" d="M132 106q4 -9 8 0t8 0"/><path class="ln" d="M154 106L200 106"/><text class="tl" x="96" y="98" text-anchor="middle">A</text><text class="tl" x="184" y="98" text-anchor="middle">B</text><path class="ln" d="M280 46L280 90"/><rect class="f2 s-ink sw1" x="274" y="90" width="12" height="32"/><path class="ln" d="M280 122L280 160"/><text class="tl" x="268" y="110" text-anchor="end">load</text><text class="tl" x="296" y="50">+</text><text class="tl" x="296" y="164">−</text><path class="c1 sw2" d="M66 86L66 62" marker-end="url(#ahs)"/><path class="c1 sw2" d="M214 152L214 128" marker-end="url(#ahs)"/><path class="c1 sw2" d="M222 37L258 37" marker-end="url(#ahs)"/><path class="c1 sw2" d="M297 92L297 124" marker-end="url(#ahs)"/><path class="c1 sw2" d="M258 169L222 169" marker-end="url(#ahs)"/><text class="tl tb" x="170" y="204" text-anchor="middle">Half cycle with B positive</text><path class="ln" d="M80 236L280 236M80 350L280 350M80 236L80 260"/><path class="f2 s-ink sw1" d="M73 272L87 272 80 260Z"/><path class="ln" d="M73 260L87 260M80 272L80 317"/><path class="f2 s-ink sw1" d="M73 329L87 329 80 317Z"/><path class="ln" d="M73 317L87 317M80 329L80 350"/><circle class="fi" cx="80" cy="296" r="2.8"/><text class="tl" x="102" y="269" text-anchor="middle">D1</text><text class="tl" x="102" y="326" text-anchor="middle">D3</text><path class="ln" d="M200 236L200 260"/><path class="f2 s-ink sw1" d="M193 272L207 272 200 260Z"/><path class="ln" d="M193 260L207 260M200 272L200 317"/><path class="f2 s-ink sw1" d="M193 329L207 329 200 317Z"/><path class="ln" d="M193 317L207 317M200 329L200 350"/><circle class="fi" cx="200" cy="296" r="2.8"/><text class="tl" x="178" y="269" text-anchor="middle">D2</text><text class="tl" x="178" y="326" text-anchor="middle">D4</text><circle class="fi" cx="200" cy="236" r="2.8"/><circle class="fi" cx="200" cy="350" r="2.8"/><path class="ln" d="M80 296L126 296"/><circle class="f2 s-ink sw1" cx="140" cy="296" r="14"/><path class="ln" d="M132 296q4 -9 8 0t8 0"/><path class="ln" d="M154 296L200 296"/><text class="tl" x="96" y="288" text-anchor="middle">A</text><text class="tl" x="184" y="288" text-anchor="middle">B</text><path class="ln" d="M280 236L280 280"/><rect class="f2 s-ink sw1" x="274" y="280" width="12" height="32"/><path class="ln" d="M280 312L280 350"/><text class="tl" x="268" y="300" text-anchor="end">load</text><text class="tl" x="296" y="240">+</text><text class="tl" x="296" y="354">−</text><path class="c1 sw2" d="M214 276L214 252" marker-end="url(#ahs)"/><path class="c1 sw2" d="M66 342L66 318" marker-end="url(#ahs)"/><path class="c1 sw2" d="M222 227L258 227" marker-end="url(#ahs)"/><path class="c1 sw2" d="M297 282L297 314" marker-end="url(#ahs)"/><path class="c1 sw2" d="M258 359L222 359" marker-end="url(#ahs)"/></svg><figcaption>The bridge rectifier in each half cycle. A and B are the two ends of the low-voltage a.c. supply. Whichever end is positive, the current goes down through the load.</figcaption></figure>
:::

In the second half cycle the current enters from B, but still travels **down** through the load, so the load sees d.c. Each diode that is off must block nearly the whole peak voltage in reverse.

The unsmoothed output is a row of humps. Its average value, ignoring the diode drops, is \(2V_0/\pi\) for full-wave and \(V_0/\pi\) for half-wave: for a 12 V rms supply, 10.8 V and 5.4 V.

### Smoothing with a capacitor

Put a large capacitor across the load. Near each peak the rectifier charges it. Between peaks the capacitor supplies the load and its voltage falls a little. The fall is the **ripple**.

:::def Ripple voltage
The peak-to-peak variation left in the output of a smoothed power supply.
:::

The charge taken by the load in one gap is \(Q = It\), and the capacitor's voltage falls by \(\Delta V = Q/C\). The gap is at most one ripple period, \(1/f_r\).

:::formula Ripple voltage
\[V_r = \frac{I}{f_r C}\]
\(I\) load current (A), \(C\) capacitance (F), \(f_r\) the **ripple** frequency: 50 Hz after half-wave rectification of 50 Hz mains, and **100 Hz** after full-wave. This slightly overestimates the ripple, because the capacitor discharges for a little less than a full period.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 206" role="img" aria-label="Graph of voltage against time from 0 to 30 milliseconds. The dashed rectified wave reaches 15.6 volts every 10 milliseconds. The solid capacitor voltage falls gently from 15.6 volts to about 13.7 volts between peaks, a ripple of about 1.9 volts."><path class="ax" d="M36 170L326 170" marker-end="url(#ahs)"/><path class="ax" d="M36 170L36 14" marker-end="url(#ahs)"/><path class="ax" d="M33 128L36 128"/><text class="ts" x="30" y="132" text-anchor="end">5</text><path class="ax" d="M33 86L36 86"/><text class="ts" x="30" y="90" text-anchor="end">10</text><path class="ax" d="M33 44L36 44"/><text class="ts" x="30" y="48" text-anchor="end">15</text><path class="ax" d="M36 170L36 173"/><text class="ts" x="36" y="186" text-anchor="middle">5</text><path class="ax" d="M89 170L89 173"/><text class="ts" x="89" y="186" text-anchor="middle">10</text><path class="ax" d="M142 170L142 173"/><text class="ts" x="142" y="186" text-anchor="middle">15</text><path class="ax" d="M195 170L195 173"/><text class="ts" x="195" y="186" text-anchor="middle">20</text><path class="ax" d="M248 170L248 173"/><text class="ts" x="248" y="186" text-anchor="middle">25</text><path class="ax" d="M301 170L301 173"/><text class="ts" x="301" y="186" text-anchor="middle">30</text><text class="tl" x="42" y="16">V / V</text><text class="tl" x="326" y="201" text-anchor="end">t / ms</text><path class="ln-m thin dash" d="M36 39.2L41.3 41 46.6 46.2 51.9 54.7 57.2 66.4 62.5 81 67.8 98 73.1 117 78.4 137.7 83.7 159.5 89 170 94.3 159.5 99.6 137.7 104.9 117 110.2 98 115.5 81 120.8 66.4 126.1 54.7 131.4 46.2 136.7 41 142 39.2 147.3 41 152.6 46.2 157.9 54.7 163.2 66.4 168.5 81 173.8 98 179.1 117 184.4 137.7 189.7 159.5 195 170 200.3 159.5 205.6 137.7 210.9 117 216.2 98 221.5 81 226.8 66.4 232.1 54.7 237.4 46.2 242.7 41 248 39.2 253.3 41 258.6 46.2 263.9 54.7 269.2 66.4 274.5 81 279.8 98 285.1 117 290.4 137.7 295.7 159.5 301 170 306.3 159.5 311.6 137.7 316.9 117 322.2 98"/><path class="c1 sw2" d="M36 39.2L41.3 40 46.6 41 51.9 41.9 57.2 42.9 62.5 43.9 67.8 44.8 73.1 45.8 78.4 46.7 83.7 47.7 89 48.6 94.3 49.6 99.6 50.5 104.9 51.5 110.2 52.4 115.5 53.4 120.8 54.4 126.1 54.7 131.4 46.2 136.7 41 142 39.2 147.3 40 152.6 41 157.9 41.9 163.2 42.9 168.5 43.9 173.8 44.8 179.1 45.8 184.4 46.7 189.7 47.7 195 48.6 200.3 49.6 205.6 50.5 210.9 51.5 216.2 52.4 221.5 53.4 226.8 54.4 232.1 54.7 237.4 46.2 242.7 41 248 39.2 253.3 40 258.6 41 263.9 41.9 269.2 42.9 274.5 43.9 279.8 44.8 285.1 45.8 290.4 46.7 295.7 47.7 301 48.6 306.3 49.6 311.6 50.5 316.9 51.5 322.2 52.4"/><path class="ln-m thin dash" d="M36 39.2L316.9 39.2M36 55.3L316.9 55.3"/><text class="tl" x="186" y="30" text-anchor="middle">ripple 1.9 V, from 15.6 to 13.7</text></svg><figcaption>Computed for a 12 V rms bridge supply, 2200 µF and a steady 0.5 A load. The capacitor tops up near each peak and supplies the load in between.</figcaption></figure>
:::

:::eg A 12 V rms transformer feeds a bridge rectifier, a 2200 μF capacitor and a load taking 0.50 A. Find the ripple and the lowest output voltage.
Peak: \(V_0 - 1.4 = \sqrt2 \times 12 - 1.4 = 15.6\,\mathrm{V}\). [M1] [A1]

Full-wave, so \(f_r = 100\,\mathrm{Hz}\). [B1]

\(V_r = I/(f_rC) = 0.50/(100 \times 2200 \times 10^{-6}) = 2.27\,\mathrm{V}\). [M1] [A1]

Lowest voltage: \(15.6 - 2.27 = 13.3\,\mathrm{V}\). [A1]

**Check.** The computed waveform above gives 1.9 V of ripple, a little less than 2.27 V, because the capacitor starts charging again before the full 10 ms is over. The formula errs on the safe side.
:::

Choose the capacitor's **voltage rating** above the highest voltage it can ever see: with no load, 15.6 V here, so a 25 V part. The charging current flows in short, large pulses near each peak, so the diodes and transformer must handle peaks well above the average load current.

:::eg A bridge supply from a 9.0 V rms transformer must deliver 0.30 A with no more than 1.0 V of ripple. Choose the capacitor and its voltage rating.
Ripple limit: \(C \ge I/(f_r V_r) = 0.30/(100 \times 1.0) = 3000\,\mathrm{\mu F}\). [M1] [A1]

**Choose 3300 μF**, the next standard value up [B1], giving \(V_r = 0.91\,\mathrm{V}\).

Peak: \(\sqrt2 \times 9.0 - 1.4 = 11.3\,\mathrm{V}\). Choose a **16 V** rating. [B1]

**Check.** The lowest output is \(11.3 - 0.91 = 10.4\,\mathrm{V}\). A half-wave rectifier would need twice the capacitance, \(6000\,\mathrm{\mu F}\), for the same ripple.
:::

## Power supplies 2: regulators

A smoothed supply still ripples, and its voltage drops when the load or the mains changes. A **regulator** holds the output steady.

:::def Line regulation
How much the output voltage changes when the **input** voltage changes, at a fixed load.
:::

:::def Load regulation
How much the output voltage changes when the **load current** changes, at a fixed input, often quoted as the change from no load to full load as a percentage of the full-load voltage.
:::

Smaller is better for both.

### The zener regulator

:::html
<figure class="fig small"><svg viewBox="0 0 330 164" role="img" aria-label="Zener regulator. The unregulated input V in feeds a series resistor R. After it, a zener diode, cathode upwards, and the load resistor are connected in parallel down to 0 volts. Currents are labelled I R through the resistor, I Z down through the zener and I L down through the load."><circle class="fp s-ink sw1" cx="30" cy="46" r="3"/><path class="ln" d="M34 46L84 46"/><rect class="f2 s-ink sw1" x="84" y="40" width="32" height="12"/><path class="ln" d="M116 46L270 46 270 74"/><circle class="fi" cx="180" cy="46" r="2.8"/><path class="ln" d="M180 46L180 84"/><path class="f2 s-ink sw1" d="M173 96L187 96 180 84Z"/><path class="ln" d="M171 87L173 84 187 84 189 81M180 96L180 136"/><rect class="f2 s-ink sw1" x="264" y="74" width="12" height="32"/><path class="ln" d="M270 106L270 136M34 136L270 136"/><circle class="fp s-ink sw1" cx="30" cy="136" r="3"/><circle class="fi" cx="180" cy="136" r="2.8"/><path class="ln" d="M180 136L180 143M171 143L189 143M174.5 147L185.5 147M178 151L182 151"/><text class="tl" x="30" y="34" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><text class="tl" x="100" y="32" text-anchor="middle">R</text><text class="tl" x="165" y="94" text-anchor="end">zener</text><text class="tl" x="256" y="94" text-anchor="end">load</text><path class="c1 sw2" d="M46 36L72 36" marker-end="url(#ahs)"/><text class="tl" x="59" y="24" text-anchor="middle">I<tspan class="ts" dy="3">R</tspan></text><path class="c1 sw2" d="M190 60L190 76" marker-end="url(#ahs)"/><text class="tl" x="196" y="70">I<tspan class="ts" dy="3">Z</tspan></text><path class="c1 sw2" d="M280 54L280 70" marker-end="url(#ahs)"/><text class="tl" x="286" y="66">I<tspan class="ts" dy="3">L</tspan></text><text class="tl" x="225" y="34" text-anchor="middle">V<tspan class="ts" dy="3">Z</tspan></text></svg><figcaption>A zener regulator. The series resistor R drops the spare voltage. The current through R splits between the zener and the load.</figcaption></figure>
:::

The zener is reverse biased and in breakdown, so the output is held at \(V_Z\). The resistor carries \(I_R = (V_{in} - V_Z)/R\), and \(I_R = I_Z + I_L\). When the load takes less current, the zener takes more, and the other way round. It works only while the zener still has current, at least a minimum \(I_{Z(\min)}\) from the data sheet.

Note which way the zener points: its **cathode goes to the positive side**. Connected the other way, it is forward biased and behaves like an ordinary diode, so the output sits at only about 0.7 V.

:::key Designing a zener regulator
1. **Worst case for the zener staying on:** lowest \(V_{in}\), largest load current. Choose \(R \le (V_{in(\min)} - V_Z)/(I_{L(\max)} + I_{Z(\min)})\).
2. **Worst case for heating:** highest \(V_{in}\), no load. Then all of \(I_R\) goes through the zener: \(P_Z = V_Z I_R\).
3. Check the resistor's power \((V_{in(\max)} - V_Z)^2/R\).
:::

:::eg Design a 5.1 V supply from a smoothed input that varies from 9.0 V to 12 V. The load takes 0 to 20 mA and the zener needs at least 5.0 mA.
**Resistor:** at 9.0 V and full load it must pass \(20 + 5.0 = 25\,\mathrm{mA}\). \(R \le (9.0 - 5.1)/0.025 = 156\,\mathrm{\Omega}\). [M1] Round **down** to 150 Ω so that more current flows. [A1]

Check: \(I_R = 3.9/150 = 26\,\mathrm{mA}\), leaving \(I_Z = 6.0\,\mathrm{mA}\) at full load. [B1]

**Zener power:** at 12 V with no load, \(I_R = 6.9/150 = 46\,\mathrm{mA}\), all through the zener: \(P_Z = 5.1 \times 0.046 = 0.23\,\mathrm{W}\). Choose a 0.5 W zener. [M1] [A1]

**Resistor power:** \(6.9^2/150 = 0.32\,\mathrm{W}\). A 0.25 W resistor would overheat; choose 0.5 W. [B1]

**Decide.** The circuit works but wastes power: at 12 V and full load the load takes \(5.1 \times 20 = 102\,\mathrm{mW}\) while the supply gives \(12 \times 46 = 552\,\mathrm{mW}\). Zener regulators suit only small loads.
:::

A real zener is not perfectly flat. Its voltage rises slightly with current, by \(r_Z\) volts per amp (its **slope resistance**). Model it as a fixed voltage in series with \(r_Z\). For small changes, the effect of a load change is \(\Delta V \approx (R \parallel r_Z)\,\Delta I_L\), and a change in input passes through the divider formed by \(R\) and \(r_Z\): \(\Delta V_{out}/\Delta V_{in} = r_Z/(R + r_Z)\). Here \(R \parallel r_Z\) means the two resistances in parallel. They are in parallel because, seen from the load with the input held steady, both \(R\) and \(r_Z\) run to voltages that do not change, which for small changes act as 0 V. So \(R \parallel r_Z\) is the Thévenin resistance of the regulator, as in [Circuit analysis](#eng.electrical).

:::eg The zener above has \(r_Z = 10\,\mathrm{\Omega}\) and \(R = 150\,\mathrm{\Omega}\). Estimate the load regulation and line regulation.
\(R \parallel r_Z = 150 \times 10/160 = 9.4\,\mathrm{\Omega}\). Going from no load to 20 mA: \(\Delta V = 9.4 \times 0.020 = 0.19\,\mathrm{V}\), which is \(3.7\%\) of 5.1 V. [M1] [A1]

Line: \(\Delta V_{out}/\Delta V_{in} = 10/160 = 0.063\), so a 3.0 V change at the input moves the output by \(0.19\,\mathrm{V}\). [M1] [A1]

**Check.** A larger \(R\) would improve line regulation but would leave less zener current at 9.0 V.
:::

### A series regulator with an emitter follower

To supply more current, let the zener set a voltage and let a transistor deliver the current.

:::html
<figure class="fig small"><svg viewBox="0 0 330 176" role="img" aria-label="Series voltage regulator. The input V in feeds the collector of an npn transistor, and through a resistor R also its base. A zener diode connects the base to 0 volts. The emitter is the output, V L, with the load from the output to 0 volts."><circle class="fp s-ink sw1" cx="26" cy="42" r="3"/><path class="ln" d="M30 42L178 42"/><circle class="fi" cx="96" cy="42" r="2.8"/><path class="ln thick" d="M176 56L200 56"/><path class="ln" d="M188 56L188 80M182 56L178 50 178 42M194 56L210 42 270 42"/><path class="ln" d="M196 54L206 45.5" marker-end="url(#ahs)"/><path class="ln" d="M96 42L96 64"/><rect class="f2 s-ink sw1" x="90" y="64" width="12" height="32"/><path class="ln" d="M96 96L188 96 188 80"/><circle class="fi" cx="96" cy="96" r="2.8"/><path class="ln" d="M96 96L96 108"/><path class="f2 s-ink sw1" d="M89 120L103 120 96 108Z"/><path class="ln" d="M87 111L89 108 103 108 105 105M96 120L96 148"/><rect class="f2 s-ink sw1" x="264" y="76" width="12" height="32"/><path class="ln" d="M270 42L270 76M270 108L270 148M30 148L270 148"/><circle class="fp s-ink sw1" cx="26" cy="148" r="3"/><circle class="fi" cx="96" cy="148" r="2.8"/><path class="ln" d="M96 148L96 155M87 155L105 155M90.5 159L101.5 159M94 163L98 163"/><circle class="fi" cx="270" cy="42" r="2.8"/><path class="ln" d="M270 42L298 42"/><circle class="fp s-ink sw1" cx="302" cy="42" r="3"/><text class="tl" x="30" y="30" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><text class="tl" x="302" y="30" text-anchor="middle">V<tspan class="ts" dy="3">L</tspan></text><text class="tl" x="82" y="84" text-anchor="end">R</text><text class="tl" x="82" y="118" text-anchor="end">zener</text><text class="tl" x="256" y="96" text-anchor="end">load</text><text class="tl" x="152" y="112" text-anchor="middle">V<tspan class="ts" dy="3">Z</tspan></text></svg><figcaption>A series regulator. The zener fixes the base voltage, and the emitter follows it 0.7 V lower. The transistor, not the zener, carries the load current.</figcaption></figure>
:::

The base sits at \(V_Z\), so the emitter, and the load, sit at \(V_Z - 0.7\). The load current comes through the transistor from the input. Only the small base current \(I_B = I_L/h_{FE}\) comes through \(R\), so \(R\) need supply only \(I_B + I_{Z(\min)}\).

:::eg A regulator uses a 5.6 V zener and an npn transistor with \(h_{FE} = 50\). The input is 9.0 to 12 V, the load takes 0.50 A and the zener needs 5.0 mA. Find the output voltage, choose \(R\) and find the greatest power in the transistor.
\(V_L = 5.6 - 0.7 = 4.9\,\mathrm{V}\). [B1]

\(I_B = 0.50/50 = 10\,\mathrm{mA}\), so \(R\) must pass 15 mA at 9.0 V: \(R \le (9.0 - 5.6)/0.015 = 227\,\mathrm{\Omega}\). [M1] Choose 220 Ω. [A1]

Transistor, worst case at 12 V: \(P = (V_{in} - V_L)I_L = (12 - 4.9) \times 0.50 = 3.55\,\mathrm{W}\). [M1] [A1] A heat sink is needed.

**Check.** A zener alone for 0.50 A would need \(R \approx 8\,\mathrm{\Omega}\) and would heat with about 4.5 W at no load. Here the worst case for the zener is 12 V in with no load: it takes \((12 - 5.6)/220 = 29\,\mathrm{mA}\) and heats with only 0.16 W.
:::

Better still, an amplifier compares a fraction of the output, taken by a potential divider \(R_F\) over \(R_1\), with the zener voltage, and drives the transistor until the two agree. The output is then

\[V_L \approx V_Z\left(1 + \frac{R_F}{R_1}\right)\]

This comes from the divider: the amplifier settles when \(V_L R_1/(R_1 + R_F) = V_Z\). So you can choose any output voltage with two resistors, and the output hardly changes with load because the amplifier corrects any fall. The amplifier is an op-amp, the subject of the next chapter. Three-terminal regulator chips contain the reference, amplifier and pass transistor in one package. All these **linear** regulators turn the spare voltage into heat, at least \((V_{in} - V_L)I_L\).

## Big loads: thyristors and triacs

For lamps, heaters and large motors run from a.c., a transistor switch is awkward. Two other devices are made for it.

:::def Thyristor
A four-layer semiconductor with an anode, cathode and gate. It blocks until a short gate current pulse switches it on; it then stays on, even with no gate current, until the current through it falls below a small **holding current**.
:::

:::def Triac
A device that behaves like two thyristors back to back: a gate pulse switches it on for current in either direction, and it switches off whenever the current passes through zero.
:::

A thyristor conducts one way only, from anode to cathode, so the pulse works only while the anode is **positive** compared with the cathode. That suits d.c. loads. A triac works both ways, which suits a.c. loads.

Why not use a transistor or a relay?

| Compared with | Thyristor or triac: better | Thyristor or triac: worse |
|---|---|---|
| a transistor | handles hundreds of volts and tens of amperes; a short pulse is enough, with no steady base current | cannot be switched off from the gate |
| a relay | no contacts to spark and wear out; silent; switches in microseconds, so it can be timed within each cycle of the mains | drops 1 to 2 V when on, which makes heat; no electrical separation of the control circuit from the load |

A thyristor is a **latch**. A small pulse sets it, and you cannot switch it off from the gate. To reset it you must interrupt the current or let it fall below the holding current. In a d.c. circuit that makes a memory: an alarm that keeps sounding after the trigger has gone.

Three data-sheet figures decide whether it will latch.

:::def Holding current
The smallest anode current that keeps a thyristor conducting. If the current falls below it, the thyristor switches off.
:::

:::def Minimum gate voltage
The smallest voltage between gate and cathode that will switch the thyristor on.
:::

:::def Minimum gate current
The smallest current into the gate that will switch the thyristor on.
:::

The trigger circuit must supply **both** at once: at least the minimum voltage, while delivering at least the minimum current.

:::html
<figure class="fig small"><svg viewBox="0 0 320 190" role="img" aria-label="Thyristor alarm. From plus 9 volts, a normally closed reset switch and a buzzer in series lead to the anode of a thyristor whose cathode is at 0 volts. A push switch and a gate resistor R G connect plus 9 volts to the gate."><path class="ln thick" d="M56 24L244 24"/><text class="tl" x="252" y="28">+9 V</text><path class="ln" d="M220 24L220 36"/><circle class="fp s-ink sw1" cx="220" cy="39" r="3"/><circle class="fp s-ink sw1" cx="220" cy="57" r="3"/><path class="ln thick" d="M216.6 37L216.6 59"/><path class="ln" d="M220 60L220 68"/><text class="tl" x="232" y="52">reset</text><rect class="f1 s-ink sw1" x="206" y="68" width="28" height="26"/><text class="tl" x="244" y="85">buzzer</text><path class="ln" d="M220 94L220 118"/><path class="f2 s-ink sw1" d="M227 118L213 118 220 130Z"/><path class="ln" d="M227 130L213 130M220 130L220 171M211 171L229 171M214.5 175L225.5 175M218 179L222 179M216 130L190 150 150 150"/><rect class="f2 s-ink sw1" x="118" y="144" width="32" height="12"/><path class="ln" d="M118 150L80 150 80 100"/><circle class="fp s-ink sw1" cx="80" cy="97" r="3"/><circle class="fp s-ink sw1" cx="80" cy="75" r="3"/><path class="ln" d="M72 74L72 98M62 86L72 86M80 72L80 24"/><circle class="fi" cx="80" cy="24" r="2.8"/><text class="tl" x="56" y="72" text-anchor="end">press</text><text class="tl" x="134" y="138" text-anchor="middle">R<tspan class="ts" dy="3">G</tspan></text><text class="tl" x="184" y="168" text-anchor="middle">gate</text><text class="tl" x="232" y="128">thyristor</text></svg><figcaption>A thyristor latch. A short press sends a gate pulse; the buzzer then stays on until the reset switch breaks the current.</figcaption></figure>
:::

:::eg In the alarm circuit the buzzer has a resistance of 180 Ω and the thyristor drops 1.0 V when on. Data: holding current 10 mA; gate trigger needs at least 2.0 mA at 0.8 V. Check that it latches and choose \(R_G\).
On current: \(I = (9.0 - 1.0)/180 = 44\,\mathrm{mA}\). [B1] This exceeds 10 mA, so it stays on. [B1]

\(R_G \le (9.0 - 0.8)/0.0020 = 4100\,\mathrm{\Omega}\). [M1] Choose **3.9 kΩ**, giving 2.1 mA. [A1]

**Check.** A buzzer of a few kilohms would take under 10 mA, and the thyristor would drop out as soon as the switch was released.
:::

### Switching it off with a capacitor

A reset switch in series must carry the whole load current and then break it. There is another way, which also works with no mechanical switch in the load's path.

:::def Capacitor commutation
Switching off a thyristor on a d.c. supply by using a charged capacitor to drive its anode below its cathode for a short time.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 300 232" role="img" aria-label="A circuit between a positive rail and a 0 volt rail. Left branch: load resistor R L from the positive rail to point A, then a thyristor from A down to 0 volts, with a gate terminal. Right branch: resistor R from the positive rail to point B, then a push switch S from B to 0 volts. A capacitor C joins A to B."><circle class="fp s-ink sw1" cx="40" cy="20" r="3"/><text class="tl" x="22" y="24" text-anchor="middle">+V</text><path class="ln" d="M43 20L210 20"/><circle class="fp s-ink sw1" cx="40" cy="204" r="3"/><text class="tl" x="22" y="208" text-anchor="middle">0 V</text><path class="ln" d="M43 204L210 204"/><rect class="f2 s-ink sw1" x="84" y="44" width="12" height="32"/><path class="ln" d="M90 20L90 44"/><path class="ln" d="M90 76L90 134"/><text class="tl" x="72" y="64" text-anchor="end">R<tspan class="ts" dy="3">L</tspan></text><rect class="f2 s-ink sw1" x="204" y="44" width="12" height="32"/><path class="ln" d="M210 20L210 44"/><path class="ln" d="M210 76L210 134"/><text class="tl" x="226" y="64">R</text><path class="ln thick" d="M147 100L147 120"/><path class="ln thick" d="M153 100L153 120"/><path class="ln" d="M90 110L147 110"/><path class="ln" d="M153 110L210 110"/><text class="tl" x="150" y="92" text-anchor="middle">C</text><circle class="fi" cx="90" cy="110" r="2.8"/><circle class="fi" cx="210" cy="110" r="2.8"/><circle class="fi" cx="90" cy="20" r="2.8"/><circle class="fi" cx="90" cy="204" r="2.8"/><text class="tl" x="78" y="106" text-anchor="end">A</text><text class="tl" x="224" y="114">B</text><path class="f2 s-ink sw1" d="M97 134L83 134 90 146Z"/><path class="ln" d="M97 146L83 146"/><path class="ln" d="M90 146L90 204"/><path class="ln" d="M90 146L70 162"/><path class="ln" d="M70 162L50 162"/><circle class="fp s-ink sw1" cx="47" cy="162" r="3"/><text class="tl" x="47" y="180" text-anchor="middle">gate</text><text class="tl" x="108" y="144">T</text><circle class="fp s-ink sw1" cx="210" cy="137" r="3"/><circle class="fp s-ink sw1" cx="210" cy="171" r="3"/><path class="ln" d="M210 174L210 204"/><path class="ln thick" d="M218 136L218 172"/><path class="ln" d="M218 154L232 154"/><text class="tl" x="246" y="158">S</text></svg><figcaption>Capacitor commutation. While the thyristor conducts, C charges through R. Pressing S puts the charged end of C at 0 V, which drives the anode A below the cathode.</figcaption></figure>
:::

:::steps
1. The thyristor T is conducting, so A is at about 0 V. C charges through R until B is at \(+V\). The capacitor now holds \(V\), positive at B.
2. Press S. B drops to 0 V. A capacitor's voltage cannot change in an instant, because charge takes time to flow, so A is forced down from 0 to \(-V\).
3. The anode is now below the cathode. The current through T stops, which is below its holding current, and T switches off.
4. C now charges the other way through \(R_L\), and A climbs towards \(+V\). T stays off only if A is still negative when T has recovered. The time it needs is its **turn-off time**, on the data sheet.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Voltage of the thyristor anode against time. It is near 0 volts while the thyristor conducts. When S is pressed it jumps to minus V. It then rises exponentially towards plus V, passing through 0 after 0.69 times R L C. Until then the thyristor is reverse biased."><path class="ax" d="M48 86L330 86"/><text class="tl" x="34" y="42" text-anchor="end">+V</text><path class="ax" d="M42 38L48 38"/><text class="tl" x="34" y="90" text-anchor="end">0</text><path class="ax" d="M42 86L48 86"/><text class="tl" x="34" y="138" text-anchor="end">−V</text><path class="ax" d="M42 134L48 134"/><path class="ln-m thin dash" d="M48 38L330 38"/><path class="c1 sw2" d="M48 86L74 86 74 134"/><path class="c1 sw2" d="M74 134C88 113 102 98 115 87 129 76 143 69 157 63 170 58 184 54 198 51 212 48 226 46 239 45 253 43 267 42 281 41 294 41 308 40 322 40"/><circle class="fi" cx="117" cy="86" r="2.8"/><path class="ln-m thin dash" d="M117 86L117 160"/><path class="ln thin" d="M74 156L117 156"/><path class="ln thin" d="M74 152L74 160"/><text class="tl" x="74" y="173">0.69 R<tspan class="ts" dy="3">L</tspan><tspan dy="-3">C</tspan></text><text class="ts" x="74" y="189">reverse biased</text><text class="tl" x="78" y="16">S pressed</text><text class="ts" x="330" y="103" text-anchor="end">time</text></svg><figcaption>The anode voltage when S is pressed. The thyristor stays reverse biased until the capacitor has recharged to 0 V, after 0.69 time constants of the load and capacitor.</figcaption></figure>
:::

:::proof How long the anode stays negative
A starts at \(-V\) and charges through \(R_L\) towards \(+V\), a total change of \(2V\).

So \(v_A = V - 2V e^{-t/(R_LC)}\), as for any capacitor charging in [Circuit analysis](#eng.electrical).

It passes zero when \(e^{-t/(R_LC)} = \tfrac12\), that is at \(t = R_LC \ln 2 = 0.69R_LC\).
:::

:::formula Commutation
\[t = 0.69\,R_L C \ge t_{\mathrm{off}}\]
\(t\) is the time the thyristor is held reverse biased and \(t_{\mathrm{off}}\) its turn-off time.
:::

In electronic control, S is replaced by a second thyristor in the same place, so that a gate pulse does the stopping. Use a capacitor with no polarity: the voltage across C reverses.

:::eg A thyristor switches a 24 Ω load on 12 V. Its turn-off time is 20 μs. Find the smallest commutating capacitor. A 4.7 μF capacitor and \(R = 1.0\,\mathrm{k\Omega}\) are used: find the anode voltage just after S is pressed, the time it is negative, and how soon the circuit is ready to stop the load again. [5 marks]
**Smallest C.** \(0.69 \times 24 \times C \ge 20 \times 10^{-6}\), so \(C \ge 1.2\,\mathrm{\mu F}\). [M1] [A1]

**Just after S.** The anode is at \(-12\,\mathrm{V}\). [B1]

**Time negative.** \(t = 0.693 \times 24 \times 4.7 \times 10^{-6} = 78\,\mathrm{\mu s}\), about four times what is needed. [B1]

**Ready again.** After S is released and T is fired again, C recharges through R: \(5RC = 5 \times 1000 \times 4.7 \times 10^{-6} = 24\,\mathrm{ms}\). [B1]
:::

### Phase control

On a.c., a triac turns itself off at every zero crossing, so it must be fired again in every half cycle. Delaying the pulse by an angle \(\alpha\) after each zero means the load gets only the rest of the half cycle.

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Voltage against angle over one and a half cycles. The dashed curve is the sine supply. The solid load voltage is zero from 0 to 60 degrees, follows the sine from 60 to 180 degrees, is zero from 180 to 240 degrees, follows the negative half from 240 to 360 degrees, and repeats."><path class="ax" d="M30 92L334 92" marker-end="url(#ahs)"/><path class="ax" d="M30 164L30 16" marker-end="url(#ahs)"/><text class="tl" x="36" y="14">voltage</text><text class="tl" x="334" y="184" text-anchor="end">angle</text><path class="ln-m thin dash" d="M30 92L35.5 81.2 41 70.8 46.5 61 52 52.1 57.5 44.5 63 38.3 68.5 33.7 74 30.9 79.5 30 85 30.9 90.5 33.7 96 38.3 101.5 44.5 107 52.1 112.5 61 118 70.8 123.5 81.2 129 92 134.5 102.8 140 113.2 145.5 123 151 131.9 156.5 139.5 162 145.7 167.5 150.3 173 153.1 178.5 154 184 153.1 189.5 150.3 195 145.7 200.5 139.5 206 131.9 211.5 123 217 113.2 222.5 102.8 228 92 233.5 81.2 239 70.8 244.5 61 250 52.1 255.5 44.5 261 38.3 266.5 33.7 272 30.9 277.5 30 283 30.9 288.5 33.7 294 38.3 299.5 44.5 305 52.1 310.5 61 316 70.8 321.5 81.2 327 92"/><path class="c1 sw2" d="M30 92L63 92 63 38.3 68.5 33.7 74 30.9 79.5 30 85 30.9 90.5 33.7 96 38.3 101.5 44.5 107 52.1 112.5 61 118 70.8 123.5 81.2 129 92 162 92 162 145.7 167.5 150.3 173 153.1 178.5 154 184 153.1 189.5 150.3 195 145.7 200.5 139.5 206 131.9 211.5 123 217 113.2 222.5 102.8 228 92 261 92 261 38.3 266.5 33.7 272 30.9 277.5 30 283 30.9 288.5 33.7 294 38.3 299.5 44.5 305 52.1 310.5 61 316 70.8 321.5 81.2 327 92"/><text class="ts" x="63" y="184" text-anchor="middle">60°</text><text class="ts" x="129" y="184" text-anchor="middle">180°</text><text class="ts" x="228" y="184" text-anchor="middle">360°</text><path class="ax" d="M63 167L63 172M129 167L129 172M228 167L228 172"/><path class="ln-m thin" d="M30 156L63 156M30 151L30 161M63 151L63 161"/><text class="tl" x="71" y="160">delay α</text></svg><figcaption>Phase control with a triac, here delayed by 60° in every half cycle. The load receives only the part of each half cycle after the gate fires.</figcaption></figure>
:::

For a resistive load the average power is the average of \(v^2/R\), and integrating \(\sin^2\) from \(\alpha\) to \(\pi\) gives the fraction of full power:

\[\frac{P}{P_{\mathrm{full}}} = 1 - \frac{\alpha}{\pi} + \frac{\sin 2\alpha}{2\pi}\]

:::proof The power left after phase control
1. The load is resistive, so the power is \(v^2/R\), and only the part of each half cycle from \(\alpha\) to \(\pi\) radians reaches it.
2. With \(v = V_0 \sin\theta\), the average over one half cycle is \(\dfrac{V_0^2}{\pi R}\displaystyle\int_\alpha^\pi \sin^2\theta\,\mathrm d\theta\).
3. Use \(\sin^2\theta = \tfrac12(1 - \cos 2\theta)\).
4. The integral is \(\left[\tfrac{\theta}{2} - \tfrac{\sin 2\theta}{4}\right]_\alpha^\pi = \dfrac{\pi - \alpha}{2} + \dfrac{\sin 2\alpha}{4}\), since \(\sin 2\pi = 0\).
5. At full power \(\alpha = 0\) and the integral is \(\pi/2\). Divide step 4 by \(\pi/2\) to get the fraction above.
:::

At \(\alpha = 90^\circ\) the fraction is exactly one half. Because the load switches on suddenly partway through a cycle, phase control makes electrical interference; filters are fitted for this.

One way to make the delay is a resistor and capacitor across the supply. The capacitor voltage lags the supply by the angle

\[\varphi = \tan^{-1}\left(\frac{R}{X_C}\right), \qquad X_C = \frac{1}{2\pi f C}\]

so turning up \(R\) makes the gate fire later. The reason: the capacitor and resistor form a divider across the supply, and in complex form \(V_C/V_{supply} = 1/(1 + jR/X_C)\), a voltage that lags by \(\tan^{-1}(R/X_C)\). Real circuits add a trigger device that fires when the capacitor voltage reaches a set level, so \(\varphi\) is a guide to the delay, not its exact value. You meet \(X_C\) properly in [AC circuits, power and three-phase](#eng.acpower).

:::eg A low-voltage 50 Hz lamp dimmer uses \(C = 1.0\,\mathrm{\mu F}\) and a variable resistor set to 3.3 kΩ. Find the phase lag, the time delay it corresponds to and the fraction of full power, taking \(\alpha = \varphi\).
\(X_C = 1/(2\pi \times 50 \times 1.0 \times 10^{-6}) = 3183\,\mathrm{\Omega}\). [M1]

\(\varphi = \tan^{-1}(3300/3183) = 46^\circ\). [A1]

Delay: a full cycle of 20 ms is 360°, so \(t = 46/360 \times 20 = 2.6\,\mathrm{ms}\). [A1]

Power fraction, with \(\alpha = 0.803\) rad: \(1 - 0.256 + \sin 92^\circ/(2\pi) = 0.90\). [M1] [A1]

**Check.** The lamp is only 10% dimmer. A small delay at the start of a half cycle removes little power, because the voltage there is small.
:::

### Firing it with a diac

The trigger device in the gate circuit is usually a diac.

:::def Diac
A two-terminal semiconductor device that blocks current in both directions until the voltage across it reaches its **breakover voltage**, about 30 V, and then suddenly conducts.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 300 224" role="img" aria-label="An a.c. supply of 48 volts rms feeds two branches. The first is a lamp in series with a triac. The second is a variable resistor R in series with a capacitor C. The junction X between R and C connects through a diac to the gate of the triac."><circle class="f2 s-ink sw1" cx="34" cy="108" r="14"/><path class="ln" d="M26 108q4 -9 8 0t8 0"/><path class="ln" d="M34 94L34 24 240 24"/><path class="ln" d="M34 122L34 204 240 204"/><text class="tl" x="52" y="112">48 V</text><circle class="fi" cx="110" cy="24" r="2.8"/><circle class="fi" cx="110" cy="204" r="2.8"/><path class="ln" d="M110 24L110 56"/><circle class="f2 s-ink sw1" cx="110" cy="68" r="12"/><path class="ln thin" d="M101.5 59.5l17 17M118.5 59.5l-17 17"/><path class="ln" d="M110 80L110 143"/><path class="f2 s-ink sw1" d="M98 143L110 143 104 157Z"/><path class="f2 s-ink sw1" d="M110 157L122 157 116 143Z"/><path class="ln thick" d="M97 143L123 143"/><path class="ln thick" d="M97 157L123 157"/><path class="ln" d="M110 157L110 204"/><text class="tl" x="90" y="72" text-anchor="end">lamp</text><text class="tl" x="90" y="154" text-anchor="end">triac</text><rect class="f2 s-ink sw1" x="234" y="50" width="12" height="32"/><path class="ln" d="M240 24L240 50"/><path class="ln" d="M240 82L240 147"/><path class="ln thin" d="M226 86L256 46" marker-end="url(#ahs)"/><text class="tl" x="264" y="70">R</text><path class="ln thick" d="M230 147L250 147"/><path class="ln thick" d="M230 153L250 153"/><path class="ln" d="M240 153L240 204"/><text class="tl" x="264" y="154">C</text><circle class="fi" cx="240" cy="110" r="2.8"/><text class="tl" x="252" y="114">X</text><path class="f2 s-ink sw1" d="M173 98L173 110 187 104Z"/><path class="f2 s-ink sw1" d="M187 110L187 122 173 116Z"/><path class="ln thick" d="M173 97L173 123"/><path class="ln thick" d="M187 97L187 123"/><path class="ln" d="M187 110L240 110"/><text class="tl" x="180" y="90" text-anchor="middle">diac</text><path class="ln" d="M173 110L146 110 146 168 132 168 121 157"/><text class="tl" x="154" y="186">gate</text></svg><figcaption>Phase control with an RC network, a diac and a triac. The capacitor voltage lags the supply; when it reaches the diac's breakover voltage, the diac passes a pulse into the gate.</figcaption></figure>
:::

In each half cycle the same four things happen.

:::steps
1. C charges through R. Its voltage lags the supply by \(\varphi\), and its amplitude is \(V_{C0} = V_0\cos\varphi\), where \(V_0\) is the supply's amplitude.
2. While the capacitor voltage is below the breakover voltage \(V_{BO}\), the diac blocks and the gate gets nothing.
3. At \(V_{BO}\) the diac conducts and C dumps charge through it into the gate. This short, sharp pulse latches the triac on for the rest of the half cycle.
4. The current passes through zero and the triac switches off. The diac and triac both work either way round, so the negative half cycle follows in the same way.
:::

The diac gives the gate a strong pulse at the same point of every half cycle. A gate fed straight from the capacitor would see a slowly rising current, and the firing point would vary with the triac, its temperature and the direction of the current.

:::formula Firing angle with a diac
\[\varphi = \tan^{-1}\left(\frac{R}{X_C}\right), \qquad \alpha = \varphi + \sin^{-1}\left(\frac{V_{BO}}{V_0\cos\varphi}\right)\]
The capacitor voltage \(V_0\cos\varphi \sin(\theta - \varphi)\) reaches \(V_{BO}\) at \(\theta = \alpha\). If \(V_0\cos\varphi < V_{BO}\), the diac never fires.
:::

This treats the capacitor voltage as an undisturbed sine wave. Each discharge through the diac shifts the next crossing a little, so take the results as design estimates.

:::html
<figure class="fig small"><svg viewBox="0 0 340 300" role="img" aria-label="Two graphs on one time axis covering one and a half cycles. Top: the supply, dashed, of amplitude 68 volts, and the capacitor voltage, solid, of amplitude 47 volts, lagging by 46 degrees. Horizontal lines mark plus and minus 30 volts. The capacitor voltage reaches them at 85.6, 265.6 and 445.6 degrees. Bottom: the lamp voltage is zero from the start of each half cycle until the diac fires, then follows the supply to the end of the half cycle."><path class="c2 sw2 dash" d="M36 14L60 14"/><text class="tl" x="66" y="18">supply</text><path class="c1 sw2" d="M140 14L164 14"/><text class="tl" x="170" y="18">capacitor</text><path class="ln-m thin dash" d="M256 14L280 14"/><text class="tl" x="286" y="18">±30 V</text><path class="ax" d="M36 88L334 88"/><path class="ax" d="M36 226L334 226"/><path class="ln-m thin dash" d="M36 65.8L334 65.8"/><path class="ln-m thin dash" d="M36 110.2L334 110.2"/><path class="c2 sw2 dash" d="M42 88C50 75 58 62 65 52 73 43 81 38 89 38 97 38 104 43 112 52 120 62 128 75 136 88 143 101 151 114 159 124 167 133 175 138 182 138 190 138 198 133 206 124 214 114 221 101 229 88 237 75 245 62 253 52 260 43 268 38 276 38 284 38 292 43 299 52 307 62 315 75 323 88"/><path class="c1 sw2" d="M42 113C50 107 58 98 65 89 73 80 81 70 89 64 97 57 104 53 112 53 120 53 128 57 136 63 143 69 151 78 159 87 167 96 175 106 182 112 190 119 198 123 206 123 214 123 221 119 229 113 237 107 245 98 253 89 260 80 268 70 276 64 284 57 292 53 299 53 307 53 315 57 323 63"/><path class="ln-m thin dash" d="M86.5 65.8L86.5 226"/><circle class="fi" cx="86.5" cy="65.8" r="2.8"/><path class="c1 sw2" d="M42 226L86.5 226 86.5 175.9"/><path class="c1 sw2" d="M86 176C92 175 97 177 103 181 108 185 114 192 119 200 125 208 130 217 136 226"/><path class="ln-m thin dash" d="M180.1 110.2L180.1 226"/><circle class="fi" cx="180.1" cy="110.2" r="2.8"/><path class="c1 sw2" d="M135.6 226L180.1 226 180.1 276.1"/><path class="c1 sw2" d="M180 276C186 277 191 275 196 271 202 267 207 260 213 252 218 244 224 235 229 226"/><path class="ln-m thin dash" d="M273.7 65.8L273.7 226"/><circle class="fi" cx="273.7" cy="65.8" r="2.8"/><path class="c1 sw2" d="M229.2 226L273.7 226 273.7 175.9"/><path class="c1 sw2" d="M274 176C279 175 285 177 290 181 296 185 301 192 306 200 312 208 317 217 323 226"/><text class="tl" x="186" y="168">lamp voltage</text><text class="ts" x="42" y="282" text-anchor="middle">0°</text><text class="ts" x="135.6" y="282" text-anchor="middle">180°</text><text class="ts" x="229.2" y="282" text-anchor="middle">360°</text><text class="ts" x="322.8" y="282" text-anchor="middle">540°</text><text class="tl" x="64.2" y="242" text-anchor="middle">α</text><path class="ln thin" d="M42 248L86.5 248"/><path class="ln thin" d="M42 244L42 252"/><path class="ln thin" d="M86.5 244L86.5 252"/></svg><figcaption>The dimmer with a lag of 46° and a breakover voltage of 30 V. The diac fires when the capacitor voltage reaches 30 V either way, at 85.6° in each half cycle.</figcaption></figure>
:::

:::eg The dimmer above (\(C = 1.0\,\mathrm{\mu F}\), \(R = 3.3\,\mathrm{k\Omega}\), 50 Hz) runs from 48 V rms and uses a diac with a breakover voltage of 30 V. Find the capacitor amplitude, the firing angle, the delay and the fraction of full power. [6 marks]
**Phase shift.** As before, \(\varphi = 46.0^\circ\). [B1]

**Amplitude.** \(V_{C0} = 48\sqrt2 \times \cos 46.0^\circ = 67.9 \times 0.694 = 47.1\,\mathrm{V}\), which is above 30 V, so it fires. [M1] [A1]

**Firing angle.** \(\alpha = 46.03 + \sin^{-1}(30/47.1) = 46.03 + 39.53 = 85.6^\circ\). [A1]

**Delay.** \(85.6/360 \times 20 = 4.8\,\mathrm{ms}\). [B1]

**Power.** \(1 - 85.6/180 + \sin 171^\circ/(2\pi) = 0.55\). [B1]

**Check.** Taking \(\alpha = \varphi\) gave 0.90. The wait for 30 V adds nearly as much delay again as the phase shift, so it cannot be left out of a design.
:::

Mains dimmers work on the same principle. Study them in a simulator or at low voltage: never build or open a mains circuit.

## Output stages: following and pushing

An amplifier's last stage must deliver **current** to a loudspeaker or motor. Voltage gain was made earlier.

:::def Emitter follower
A transistor circuit with the collector at the supply, the input at the base and the output taken from the emitter. Its voltage gain is about 1 and its current gain is large, so \(V_{out} \approx V_{in} - 0.7\).
:::

The emitter "follows" the base, 0.7 V behind. Its value is what it does to **resistance**: the input draws only \(1/(h_{FE} + 1)\) of the load current, so a load of \(R_L\) looks to the source like about \(h_{FE} R_L\). A MOSFET version, the **source follower**, has \(V_{out} \approx V_{in} - 3\).

:::eg A sensor gives 5.0 V behind an output resistance of 10 kΩ. It must drive a 100 Ω load. Compare a direct connection with an emitter follower of \(h_{FE} = 200\).
Direct: \(V = 5.0 \times 100/(10\,000 + 100) = 0.050\,\mathrm{V}\). Nearly all the signal is lost. [B1]

Follower: the loop from the sensor through the base and emitter gives \(5.0 - 0.7 = I_B(10\,000 + 201 \times 100)\), so \(I_B = 0.143\,\mathrm{mA}\). [M1]

\(V_{out} = 201 \times I_B \times 100 = 2.87\,\mathrm{V}\). [A1]

**Check.** Much better, but not the full 4.3 V, because \(h_{FE} R_L = 20\,\mathrm{k\Omega}\) is only twice the sensor's resistance. A MOSFET follower or an op-amp buffer would load the sensor far less.
:::

An npn follower can push current into a load, but it cannot pull it out. A signal that goes both positive and negative needs a second transistor, of the other kind. A **pnp** transistor is the mirror image of the npn: it conducts when its base is about 0.7 V below its emitter, and its current flows the opposite way, so it can take current out of the load.

:::def Push–pull output stage
Two complementary transistors, npn and pnp, as followers, so that one supplies current to the load on positive half cycles and the other takes it away on negative ones.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 320 210" role="img" aria-label="Push-pull stage. An npn transistor with its collector at plus V and a pnp transistor with its collector at minus V have their emitters joined. Both bases are joined to the input. The load connects the joined emitters to 0 volts."><path class="ln thick" d="M136 22L188 22"/><text class="tl" x="196" y="26">+V</text><path class="ln" d="M162 22L162 46M134 66L150 66"/><path class="ln thick" d="M150 55L150 77"/><path class="ln" d="M150 62L162 54 162 46M150 70L162 78 162 86"/><path class="ln" d="M151 70.7L160 76.7" marker-end="url(#ahs)"/><path class="ln" d="M134 144L150 144"/><path class="ln thick" d="M150 133L150 155"/><path class="ln" d="M150 140L162 132 162 124M150 148L162 156 162 164"/><path class="ln" d="M162 132L153 138" marker-end="url(#ahs)"/><path class="ln" d="M162 86L162 124"/><circle class="fi" cx="162" cy="105" r="2.8"/><path class="ln" d="M162 164L162 188"/><path class="ln thick" d="M136 188L188 188"/><text class="tl" x="196" y="192">−V</text><path class="ln" d="M134 66L100 66 100 144 134 144"/><circle class="fi" cx="100" cy="105" r="2.8"/><path class="ln" d="M100 105L44 105"/><circle class="fp s-ink sw1" cx="40" cy="105" r="3"/><text class="tl" x="40" y="92" text-anchor="middle">input</text><path class="ln" d="M162 105L256 105 256 126"/><rect class="f2 s-ink sw1" x="250" y="126" width="12" height="32"/><path class="ln" d="M256 158L256 175M247 175L265 175M250.5 179L261.5 179M254 183L258 183"/><text class="tl" x="242" y="146" text-anchor="end">load</text><text class="tl" x="214" y="96" text-anchor="middle">output</text><text class="tl" x="184" y="60">npn</text><text class="tl" x="184" y="154">pnp</text></svg><figcaption>A push–pull output stage. The npn transistor supplies current to the load on positive half cycles; the pnp takes it on negative ones.</figcaption></figure>
:::

With no input, neither transistor conducts, so no current is wasted. But each needs 0.7 V before it starts. While the input is between −0.7 and +0.7 V, both are off and the output stays at zero.

:::def Crossover distortion
The flat step in the output of a push–pull stage around zero, where neither transistor conducts.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Two cycles of a 3 volt sine input, dashed, and the output of an unbiased push-pull stage, solid. The output is the input moved 0.7 volts towards zero, and it stays at zero while the input is between minus 0.7 and plus 0.7 volts."><path class="ax" d="M30 98L334 98" marker-end="url(#ahs)"/><path class="ax" d="M30 184L30 14" marker-end="url(#ahs)"/><path class="ax" d="M27 170L30 170M27 114.8L30 114.8M27 81.2L30 81.2M27 26L30 26"/><text class="ts" x="25" y="174" text-anchor="end">−3</text><text class="ts" x="25" y="30" text-anchor="end">3</text><text class="ts" x="25" y="83" text-anchor="end">0.7</text><text class="ts" x="25" y="122" text-anchor="end">−0.7</text><path class="ln-m thin dot" d="M30 81.2L326 81.2M30 114.8L326 114.8"/><path class="ln-m thin dash" d="M30 98L34.1 85.5 38.2 73.4 42.3 62 46.4 51.7 50.5 42.8 54.6 35.6 58.7 30.3 62.8 27.1 66.9 26 71 27.1 75.1 30.3 79.2 35.6 83.3 42.8 87.4 51.7 91.5 62 95.6 73.4 99.7 85.5 103.8 98 107.9 110.5 112 122.6 116.1 134 120.2 144.3 124.3 153.2 128.4 160.4 132.5 165.7 136.6 168.9 140.7 170 144.8 168.9 148.9 165.7 153 160.4 157.1 153.2 161.2 144.3 165.3 134 169.4 122.6 173.5 110.5 177.6 98 181.7 85.5 185.8 73.4 189.9 62 194 51.7 198.1 42.8 202.2 35.6 206.3 30.3 210.4 27.1 214.5 26 218.6 27.1 222.7 30.3 226.8 35.6 230.9 42.8 235 51.7 239.1 62 243.2 73.4 247.3 85.5 251.4 98 255.5 110.5 259.6 122.6 263.7 134 267.8 144.3 271.9 153.2 276 160.4 280.1 165.7 284.2 168.9 288.3 170 292.4 168.9 296.5 165.7 300.6 160.4 304.7 153.2 308.8 144.3 312.9 134 317 122.6 321.1 110.5 325.2 98"/><path class="c1 sw2" d="M30 98L34.1 98 38.2 90.2 42.3 78.8 46.4 68.5 50.5 59.6 54.6 52.4 58.7 47.1 62.8 43.9 66.9 42.8 71 43.9 75.1 47.1 79.2 52.4 83.3 59.6 87.4 68.5 91.5 78.8 95.6 90.2 99.7 98 103.8 98 107.9 98 112 105.8 116.1 117.2 120.2 127.5 124.3 136.4 128.4 143.6 132.5 148.9 136.6 152.1 140.7 153.2 144.8 152.1 148.9 148.9 153 143.6 157.1 136.4 161.2 127.5 165.3 117.2 169.4 105.8 173.5 98 177.6 98 181.7 98 185.8 90.2 189.9 78.8 194 68.5 198.1 59.6 202.2 52.4 206.3 47.1 210.4 43.9 214.5 42.8 218.6 43.9 222.7 47.1 226.8 52.4 230.9 59.6 235 68.5 239.1 78.8 243.2 90.2 247.3 98 251.4 98 255.5 98 259.6 105.8 263.7 117.2 267.8 127.5 271.9 136.4 276 143.6 280.1 148.9 284.2 152.1 288.3 153.2 292.4 152.1 296.5 148.9 300.6 143.6 304.7 136.4 308.8 127.5 312.9 117.2 317 105.8 321.1 98 325.2 98"/><text class="tl" x="36" y="14">V / V</text><text class="tl" x="122" y="22">input, dashed</text><text class="tl" x="230" y="180" text-anchor="middle">output, solid</text></svg><figcaption>Crossover distortion. Neither transistor conducts while the input is within 0.7 V of zero, so the output (solid) is flat there.</figcaption></figure>
:::

Two cures are used. The first is to **bias** the bases slightly apart, for example with two diodes, so each transistor is already just conducting at zero input. The second is **negative feedback**: compare the output with the input, and let the difference correct the output.

An **op-amp** does the comparing. It is an amplifier with two inputs, marked + and −, that multiplies the difference between them by a very large number ([Op-amps and filters](#eng.opamps), the next chapter, has the details). Connect the signal to +, drive the two bases from the op-amp's output, and take the − input from the **load**. Any gap between \(V_{in}\) and \(V_{out}\) is now hugely amplified, so the op-amp drives the bases to whatever voltage removes the gap: 0.7 V above the output when it is positive, 0.7 V below when negative. As the signal crosses zero, the op-amp's output races across the 1.4 V where neither transistor would respond.

:::html
<figure class="fig small"><svg viewBox="0 0 340 330" role="img" aria-label="Top: an op-amp drives the two joined bases of an npn and pnp push-pull stage. The input goes to the plus input of the op-amp. The joined emitters drive the load R L and are also wired back to the minus input. Bottom: graphs against time. The output voltage, equal to the input, is a smooth sine wave. The op-amp's output, dashed, is the sine moved 0.7 volts further from zero, with a sudden step of 1.4 volts each time the sine crosses zero."><path class="f1 s-ink sw1" d="M70 46L120 70 70 94Z"/><text class="tl" x="79" y="62" text-anchor="middle">+</text><text class="tl" x="79" y="86" text-anchor="middle">−</text><circle class="fp s-ink sw1" cx="30" cy="58" r="3"/><path class="ln" d="M33 58L70 58"/><text class="tl" x="30" y="46" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M120 70L142 70"/><path class="ln" d="M142 45L142 95"/><circle class="fi" cx="142" cy="70" r="2.8"/><path class="ln" d="M142 45L162 45"/><path class="ln" d="M142 95L162 95"/><path class="ln" d="M162 45L178 45"/><path class="ln thick" d="M178 34L178 56"/><path class="ln" d="M178 41L190 33 190 25"/><path class="ln" d="M178 49L190 57 190 65"/><path class="ln" d="M179 49.7L188 55.7" marker-end="url(#ahs)"/><path class="ln" d="M162 95L178 95"/><path class="ln thick" d="M178 84L178 106"/><path class="ln" d="M178 91L190 83 190 75"/><path class="ln" d="M178 99L190 107 190 115"/><path class="ln" d="M190 83L181 89" marker-end="url(#ahs)"/><path class="ln" d="M190 25L190 16"/><circle class="fp s-ink sw1" cx="190" cy="13" r="3"/><text class="tl" x="202" y="17">+V</text><path class="ln" d="M190 115L190 124"/><circle class="fp s-ink sw1" cx="190" cy="127" r="3"/><text class="tl" x="202" y="131">−V</text><path class="ln" d="M190 65L190 75"/><circle class="fi" cx="190" cy="70" r="2.8"/><path class="ln" d="M190 70L290 70"/><text class="tl" x="268" y="60" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><circle class="fi" cx="290" cy="70" r="2.8"/><path class="ln" d="M290 70L290 84"/><rect class="f2 s-ink sw1" x="284" y="84" width="12" height="32"/><path class="ln" d="M290 116L290 123"/><path class="ln" d="M281 123L299 123"/><path class="ln" d="M284.5 127L295.5 127"/><path class="ln" d="M288 131L292 131"/><text class="tl" x="306" y="104">R<tspan class="ts" dy="3">L</tspan></text><circle class="fi" cx="236" cy="70" r="2.8"/><path class="ln" d="M236 70L236 148 46 148 46 82 70 82"/><path class="ax" d="M30 246L334 246"/><path class="c1 sw2" d="M34 246C46 234 58 222 70 213 82 205 94 200 106 200 118 200 130 205 142 213 154 222 166 234 179 246 191 258 203 270 215 279 227 287 239 292 251 292 263 292 275 287 287 279 299 270 311 258 323 246"/><path class="c2 sw2 dash" d="M34 235C46 223 58 211 70 202 82 194 94 189 106 189 118 189 130 194 142 202 154 211 166 223 179 235"/><path class="c2 sw2 dash" d="M179 257C191 269 203 281 215 290 227 298 239 303 251 303 263 303 275 298 287 290 299 281 311 269 323 257"/><path class="c2 sw2" d="M34 246L34 235.2"/><path class="c2 sw2" d="M178.5 235.2L178.5 256.9"/><path class="c2 sw2" d="M323 256.9L323 246"/><path class="c1 sw2" d="M36 316L60 316"/><text class="tl" x="66" y="320">V<tspan class="ts" dy="3">out</tspan></text><path class="c2 sw2 dash" d="M140 316L164 316"/><text class="tl" x="170" y="320">op-amp output</text></svg><figcaption>A push–pull stage inside an op-amp's feedback loop. The output copies the input, because the op-amp's own output jumps by 1.4 V at each crossing to get over the dead band.</figcaption></figure>
:::

The jump is not instant. The fastest rate at which an op-amp's output can change is its **slew rate**, and while the output is crossing the gap, the load hears nothing new.

:::eg The op-amp in a feedback push–pull stage has a slew rate of 0.50 V per μs. The input is a sine wave of amplitude 3.0 V. Find the time to cross the gap, and how far the input moves in that time at 1.0 kHz and at 20 kHz. [4 marks]
**Time.** \(t = 1.4/0.50 = 2.8\,\mathrm{\mu s}\). [M1] [A1]

A sine wave of amplitude \(V_0\) passes through zero at \(2\pi f V_0\) volts per second.

**At 1.0 kHz:** \(2\pi \times 1000 \times 3.0 \times 2.8 \times 10^{-6} = 0.053\,\mathrm{V}\), a tiny flaw. [B1]

**At 20 kHz:** twenty times as much, \(1.1\,\mathrm{V}\): the distortion is back. [B1]

**Decision.** Feedback works well at low frequencies. For good sound at high frequencies, use a faster op-amp and keep a little bias as well.
:::

How much power can a push–pull stage give? Let \(V_S\) be the **whole** voltage between the two supply rails, so supplies of ±9 V mean \(V_S = 18\) V. The output can swing at most half of this above or below zero. A sine wave of amplitude \(V_S/2\) has rms value \(V_S/(2\sqrt2)\), so:

:::formula Greatest output of a push–pull stage
\[P_{\max} = \frac{V_S^2}{8R_L}\]
\(V_S\) is the total voltage across the two supplies and \(R_L\) the load. This ignores the 0.7 V drop, so a real stage gives a little less.
:::

:::eg A push–pull stage runs from ±9.0 V and drives an 8.0 Ω loudspeaker. Find the greatest power, then allow for the 0.7 V drop and find the efficiency at that output.
\(V_S = 18\,\mathrm{V}\): \(P_{\max} = 18^2/(8 \times 8.0) = 5.06\,\mathrm{W}\). [M1] [A1]

With the drop, the amplitude is \(9.0 - 0.7 = 8.3\,\mathrm{V}\): \(P = 8.3^2/(2 \times 8.0) = 4.31\,\mathrm{W}\). [M1] [A1]

Each rail supplies current for half of each cycle, so the average current from each is \(I_p/\pi\), where \(I_p = 8.3/8.0 = 1.04\,\mathrm{A}\). Power from the supplies: \(2 \times 9.0 \times 1.04/\pi = 5.94\,\mathrm{W}\). Efficiency: \(4.31/5.94 = 72\%\). [M1] [A1]

**Check.** The most a class B stage (a push–pull stage in which each transistor works for half of each cycle) can reach is \(\pi/4 = 79\%\), at full swing. The missing \(1.6\,\mathrm{W}\) heats the two transistors, so they need a heat sink.
:::

:::story The first transistor
In December 1947 at Bell Laboratories in the United States, John Bardeen and Walter Brattain made a small block of germanium amplify a signal through two closely spaced contacts, up to 100 times. It was shown to the laboratory's managers on 23 December and announced to the public the following June. Bardeen, Brattain and their group leader William Shockley shared the 1956 Nobel Prize in Physics. Every switch in this chapter descends from that device.
:::

:::board
Eduqas Electronics prints \(I_D = g_M(V_{GS} - 3)\) and \(P = I_D^2 r_{DS(\mathrm{on})}\) in its Data Booklet, but not \(V = IR\) or the potential divider, which you must remember.
:::

:::exam Answering a design question
- Write the data sheet values you use and the worst case you have assumed.
- Show the calculated value and then the chosen E24 value, saying why you rounded up or down.
- Finish with a check: current in limits, power rating, supply voltage, and whether the source can drive it.
- Draw the diode the right way round: cathode bar towards the positive supply for a flyback or zener diode.
:::

:::eg Spot the error: a 12 V rms transformer feeds a bridge rectifier with a 2200 μF capacitor, and the load takes 0.50 A. Find the lowest output voltage.
A student wrote this answer.

Line 1: peak output \(= 12 - 1.4 = 10.6\,\mathrm{V}\)

Line 2: ripple \(= 0.50/(100 \times 2200 \times 10^{-6}) = 2.27\,\mathrm{V}\)

Line 3: lowest voltage \(= 10.6 - 2.27 = 8.33\,\mathrm{V}\)

**Line 1 is wrong: 12 V is the rms value, not the peak.** The peak is \(\sqrt2\) times bigger, so the method for the peak is wrong [M0] and its value earns [A0]. Line 2 is correct [M1] [A1]. Line 3 subtracts correctly, so it can earn a follow-through mark [A1 FT].

Correct working: peak \(= \sqrt2 \times 12 - 1.4 = 15.6\,\mathrm{V}\) [M1] [A1]

lowest voltage \(= 15.6 - 2.27 = 13.3\,\mathrm{V}\) [A1]

Check: the rms value of a sine wave is always smaller than its peak, so a peak of less than 12 V from a 12 V supply is impossible.
:::

## Practice

:::try Practice
Q: A red LED with \(V_F = 1.8\,\mathrm{V}\) is to take about 10 mA from 5.0 V. Choose an E24 resistor and find the current.
A: \(R = (5.0 - 1.8)/0.010 = 320\,\mathrm{\Omega}\). Choose 330 Ω, giving \(I = 3.2/330 = 9.7\,\mathrm{mA}\).
Q: A reverse-biased photodiode gives 50 nA per lux through a 100 kΩ resistor. Find the voltage across the resistor at 400 lux and at 1000 lux.
A: At 400 lux, \(I = 20\,\mathrm{\mu A}\) and \(V = 2.0\,\mathrm{V}\). At 1000 lux, \(I = 50\,\mathrm{\mu A}\) and \(V = 5.0\,\mathrm{V}\).
Q: A 5.0 V logic output must switch a 6.0 V load that takes 150 mA. The transistor has \(h_{FE(\min)} = 120\). Find the base resistor.
A: \(I_B = 5 \times 150/120 = 6.25\,\mathrm{mA}\). \(R_B = (5.0 - 0.7)/0.00625 = 688\,\mathrm{\Omega}\), round down to 680 Ω.
Q: A MOSFET with \(g_M = 0.80\,\mathrm{S}\) and \(r_{DS(\mathrm{on})} = 0.15\,\mathrm{\Omega}\) has 9.0 V on its gate and switches a load taking 2.0 A. Find the greatest current it could pass and the power it wastes.
A: \(I_D = 0.80 \times (9.0 - 3) = 4.8\,\mathrm{A}\), which is more than 2.0 A, so it is fully on. \(P = 2.0^2 \times 0.15 = 0.60\,\mathrm{W}\).
Q: A 24 V relay coil has resistance 720 Ω and inductance 0.50 H. Find the current, the stored energy and the time constant of the flyback loop.
A: \(I = 24/720 = 33\,\mathrm{mA}\). Energy \(= \tfrac12 \times 0.50 \times 0.0333^2 = 0.28\,\mathrm{mJ}\). \(L/R = 0.50/720 = 0.69\,\mathrm{ms}\).
Q: A half-wave supply uses a 9.0 V rms transformer and a 4700 μF capacitor, with a 0.20 A load. Find the peak, the ripple and the lowest voltage.
A: Peak \(= \sqrt2 \times 9.0 - 0.7 = 12.0\,\mathrm{V}\). \(f_r = 50\,\mathrm{Hz}\), so \(V_r = 0.20/(50 \times 4700 \times 10^{-6}) = 0.85\,\mathrm{V}\). Lowest \(= 11.2\,\mathrm{V}\).
Q: A 6.2 V zener has a 220 Ω series resistor, a 470 Ω load and a 15 V input. Find the resistor current, the load current, the zener current and the zener power.
A: \(I_R = (15 - 6.2)/220 = 40\,\mathrm{mA}\). \(I_L = 6.2/470 = 13.2\,\mathrm{mA}\). \(I_Z = 40 - 13.2 = 26.8\,\mathrm{mA}\). \(P_Z = 6.2 \times 0.0268 = 0.17\,\mathrm{W}\).
Q: A sensor gives 6.0 V behind an output resistance of 4.7 kΩ and must drive a 220 Ω load. Find the load voltage with a direct connection, and through an emitter follower with \(h_{FE} = 150\).
A: Direct: \(6.0 \times 220/4920 = 0.27\,\mathrm{V}\). Follower: \(I_B = (6.0 - 0.7)/(4700 + 151 \times 220) = 0.140\,\mathrm{mA}\), so \(V = 151 \times I_B \times 220 = 4.6\,\mathrm{V}\).
Q: A push–pull stage runs from ±12 V into a 4.0 Ω load. Find the greatest sine-wave power, ignoring the 0.7 V drop.
A: \(V_S = 24\,\mathrm{V}\), so \(P = 24^2/(8 \times 4.0) = 18\,\mathrm{W}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Explain why n-type silicon conducts better than pure silicon, yet is not negatively charged.
A: Each doping atom has five outer electrons, and only four are used in bonds, so one extra electron is free to move [B1]. There are many more charge carriers than in pure silicon [B1]. Each doping atom also has an extra proton in its nucleus, so the total charge stays zero [B1].
Q: [4 marks] ★ Two green LEDs, each with \(V_F = 2.1\,\mathrm{V}\), are connected in series to a 12 V supply and are to carry 20 mA. Calculate the resistor and its power.
A: Voltage across resistor \(= 12 - 2 \times 2.1 = 7.8\,\mathrm{V}\) [M1]. \(R = 7.8/0.020 = 390\,\mathrm{\Omega}\) [A1]. \(P = 7.8 \times 0.020\) [M1] \(= 0.16\,\mathrm{W}\) [A1].
Q: [5 marks] ★★ A motor is switched by a transistor. Explain what happens when the transistor turns off with no flyback diode, and how the diode prevents damage.
H: Think about \(v = L\,\mathrm di/\mathrm dt\) when the current is cut in a microsecond.
A: The motor windings have inductance, so the current tries to carry on [B1]. A very fast fall in current gives a very large voltage across the coil [B1], which appears across the transistor and can destroy it [B1]. The diode is connected across the coil, reverse biased while the switch is on [B1], and on switch-off conducts, giving the current a loop so the voltage is held to about 0.7 V above the supply [B1].
Q: [6 marks] ★★ A 9.0 V supply runs a 24 Ω heater, switched by an npn transistor from a 3.3 V logic output. The transistor has \(h_{FE(\min)} = 150\) and \(V_{CE(\mathrm{sat})} = 0.25\,\mathrm{V}\). Find the base resistor and the power lost in the transistor's collector circuit.
H: Find the collector current first, taking \(V_{CE} = 0\).
A: \(I_C = 9.0/24 = 0.375\,\mathrm{A}\) [B1]. \(I_B = 5 \times 375/150\) [M1] \(= 12.5\,\mathrm{mA}\) [A1]. \(R_B = (3.3 - 0.7)/0.0125 = 208\,\mathrm{\Omega}\) [M1], round down to 200 Ω [A1]. \(P = 0.25 \times 0.375 = 0.094\,\mathrm{W}\) [B1].
Q: [7 marks] ★★ A 15 V rms transformer feeds a bridge rectifier with a 3300 μF capacitor and a load of 0.40 A. Calculate (a) the peak output, (b) the ripple, (c) the lowest output voltage, and (d) suggest a suitable voltage rating for the capacitor.
H: The ripple frequency after a bridge is not 50 Hz.
A: (a) \(\sqrt2 \times 15 - 1.4\) [M1] \(= 19.8\,\mathrm{V}\) [A1].

(b) \(V_r = 0.40/(100 \times 3300 \times 10^{-6})\) [M1] \(= 1.21\,\mathrm{V}\) [A1].

(c) \(19.8 - 1.21 = 18.6\,\mathrm{V}\) [A1].

(d) At least 25 V [B1], because it must exceed the peak voltage with no load, about 19.8 V, with a margin [B1].
Q: [7 marks] ★★ A shed alarm runs from 12 V. A thyristor is in series with a 240 Ω siren and drops 1.0 V when it conducts. Opening the door joins the gate to +12 V through a resistor \(R_G\). Data: holding current 15 mA; the gate needs at least 5.0 mA at 0.8 V. (a) Show that the siren keeps sounding when the door is closed again. (b) Choose an E24 value for \(R_G\). (c) Explain how the owner can silence the siren, and why closing the door does not.
H: Compare the siren's current with the holding current.
A: (a) \(I = (12 - 1.0)/240\) [M1] \(= 46\,\mathrm{mA}\) [A1], well above the 15 mA holding current, so the thyristor stays on without gate current. [B1]
(b) \(R_G \le (12 - 0.8)/0.0050 = 2240\,\mathrm{\Omega}\) [M1], so choose 2.2 kΩ, which gives 5.1 mA. [A1]
(c) Interrupt the current through the thyristor, for example with a normally closed reset switch in series [B1]. Closing the door only removes the gate signal, and the gate cannot switch a conducting thyristor off. [B1]
Q: [6 marks] ★★ Design a 3.3 V zener regulator for an input that varies from 8.0 V to 10 V and a load of 0 to 15 mA. The zener needs 5.0 mA. State the resistor and the greatest zener power.
H: Use the lowest input with the largest load to choose \(R\).
A: \(R \le (8.0 - 3.3)/0.020\) [M1] \(= 235\,\mathrm{\Omega}\) [A1], so choose 220 Ω [B1]. Greatest zener current at 10 V with no load: \((10 - 3.3)/220\) [M1] \(= 30.5\,\mathrm{mA}\) [A1]. \(P_Z = 3.3 \times 0.0305 = 0.10\,\mathrm{W}\) [B1].
Q: [8 marks] ★★★ A series regulator has a 9.1 V zener and an npn pass transistor with \(h_{FE} = 40\), fed from 14 V. The load takes 0.80 A and the zener needs 5.0 mA. The transistor has \(R_{jc} = 3\) and \(R_{cs} = 1\) °C W⁻¹, the air is at 35 °C and the junction must not exceed 150 °C. Find (a) the output voltage, (b) a suitable base resistor, (c) the power in the transistor, (d) the largest sink resistance.
H: The base current is the load current divided by \(h_{FE}\).
H: For the sink, rearrange the heat-sink chain.
A: (a) \(9.1 - 0.7 = 8.4\,\mathrm{V}\) [B1].

(b) \(I_B = 800/40 = 20\,\mathrm{mA}\) [B1]; \(R \le (14 - 9.1)/0.025 = 196\,\mathrm{\Omega}\) [M1], choose 180 Ω [A1].

(c) \(P = (14 - 8.4) \times 0.80\) [M1] \(= 4.48\,\mathrm{W}\) [A1].

(d) \(R_{sa} \le (150 - 35)/4.48 - (3 + 1)\) [M1] \(= 21.7\) °C W⁻¹ [A1].
Q: [8 marks] ★★★ A push–pull amplifier runs from ±15 V and drives an 8.0 Ω loudspeaker. (a) Calculate the greatest power ignoring the 0.7 V drop. (b) Calculate it allowing for the drop. (c) Explain crossover distortion and one way to reduce it. (d) Find the efficiency at the output of (b).
H: For (a) use the total supply voltage, 30 V.
H: For (d) each rail supplies an average current of \(I_p/\pi\).
A: (a) \(30^2/(8 \times 8.0) = 14.1\,\mathrm{W}\) [B1].

(b) Amplitude \(14.3\,\mathrm{V}\) [B1]; \(P = 14.3^2/16 = 12.8\,\mathrm{W}\) [B1].

(c) Neither transistor conducts while the input is within 0.7 V of zero, so the output has a flat step there [B1]. Bias the two bases with diodes, or put the stage inside an op-amp feedback loop [B1].

(d) \(I_p = 14.3/8.0 = 1.79\,\mathrm{A}\) [M1]; supply power \(= 2 \times 15 \times 1.79/\pi = 17.1\,\mathrm{W}\) [M1]; efficiency \(= 12.8/17.1 = 75\%\) [A1].
Q: [6 marks] ★★ A MOSFET with \(g_M = 0.60\,\mathrm{S}\) has 5.5 V on its gate. It is in series with a 3.0 Ω heater across 9.0 V. (a) Find the drain–source voltage at which the channel pinches off. (b) Show that the MOSFET is in its saturation region, and find \(V_{DS}\) and the power it wastes. (c) Find the smallest gate voltage that lets it pass the full heater current, ignoring \(r_{DS(\mathrm{on})}\).
H: Compare the current the channel can pass with the current the heater would take from the whole supply.
A: (a) \(V_{DS} = 5.5 - 3 = 2.5\,\mathrm{V}\). [B1]

(b) The channel passes \(0.60 \times 2.5 = 1.5\,\mathrm{A}\), [M1] but the heater alone would take \(9.0/3.0 = 3.0\,\mathrm{A}\), so the channel is pinched and limits the current. [A1]

\(V_{DS} = 9.0 - 1.5 \times 3.0 = 4.5\,\mathrm{V}\) (above 2.5 V) [B1] and \(P = 4.5 \times 1.5 = 6.75\,\mathrm{W}\). [B1]

(c) \(0.60(V_{GS} - 3) \ge 3.0\), so \(V_{GS} \ge 8.0\,\mathrm{V}\). [B1]
Q: [6 marks] ★★ A thyristor switches a 15 Ω heater on a 24 V d.c. supply and is turned off by capacitor commutation. Its turn-off time is 50 μs. (a) State what is meant by the minimum gate current. (b) Give the anode voltage just after the capacitor is connected. (c) Find the smallest capacitance. (d) The heater current rises for a moment as the thyristor switches off. Explain, with its value. (e) Explain why an electrolytic capacitor is unsuitable.
H: Just after commutation the heater has the supply at one end and \(-24\,\mathrm{V}\) at the other.
A: (a) The smallest current into the gate that will switch the thyristor on. [B1]

(b) \(-24\,\mathrm{V}\). [B1]

(c) \(0.69 \times 15 \times C \ge 50 \times 10^{-6}\) [M1], so \(C \ge 4.8\,\mathrm{\mu F}\). [A1]

(d) The heater now has \(24 - (-24) = 48\,\mathrm{V}\) across it, so it takes \(48/15 = 3.2\,\mathrm{A}\), twice normal, falling as C charges. [B1]

(e) The voltage across the capacitor reverses during commutation. [B1]
Q: [7 marks] ★★★ A diac dimmer runs from 48 V rms, 50 Hz. It has \(C = 0.47\,\mathrm{\mu F}\), \(R = 8.2\,\mathrm{k\Omega}\) and a diac with a breakover voltage of 30 V. (a) Find the phase shift of the capacitor voltage and its amplitude. (b) Find the firing angle and the delay in milliseconds. (c) Find the largest resistance at which the diac still fires.
H: The capacitor's amplitude is \(V_0\cos\varphi\).
H: The diac never fires if the capacitor's amplitude is below 30 V.
A: (a) \(X_C = 1/(2\pi \times 50 \times 0.47 \times 10^{-6}) = 6770\,\mathrm{\Omega}\) and \(\varphi = \tan^{-1}(8200/6770) = 50.4^\circ\). [M1] [A1]

\(V_{C0} = 48\sqrt2 \cos 50.4^\circ = 43.2\,\mathrm{V}\). [B1]

(b) \(\alpha = 50.4 + \sin^{-1}(30/43.2) = 94.4^\circ\) [M1], a delay of \(94.4/360 \times 20 = 5.2\,\mathrm{ms}\). [A1]

(c) The limit is \(V_{C0} = 30\,\mathrm{V}\): \(\cos\varphi = 30/67.9\), \(\varphi = 63.8^\circ\) [M1], so \(R = X_C\tan\varphi = 13.7\,\mathrm{k\Omega}\). [A1]
Q: [4 marks] ★★ A push–pull stage made of two MOSFET source followers, each needing 3.0 V between gate and source before it conducts, is driven by an op-amp with a slew rate of 13 V per μs. (a) State how far the op-amp's output must jump at each crossing. (b) Find the time this takes. (c) State where the feedback connection must be taken from, and why.
H: One transistor stops needing \(+3\,\mathrm{V}\) and the other needs \(-3\,\mathrm{V}\).
A: (a) From \(+3\,\mathrm{V}\) to \(-3\,\mathrm{V}\) relative to the output, or back: 6.0 V. [B1]

(b) \(t = 6.0/13 = 0.46\,\mathrm{\mu s}\). [M1] [A1]

(c) From the load, the output of the stage, so that the transistors are inside the loop and their dead band is corrected. [B1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A bridge supply must deliver a constant 150 mA and must never fall below 9.0 V, from a transformer marked 9.0 V rms. The mains can be 6% low. (a) Find the smallest capacitance needed at nominal voltage. (b) Find it at the low mains voltage. (c) Choose from 470, 1000 and 2200 μF, and give a voltage rating.
H: The allowed ripple is the peak minus 9.0 V.
H: At 6% low the transformer gives \(0.94 \times 9.0\) V rms.
A: (a) Peak \(= \sqrt2 \times 9.0 - 1.4 = 11.33\,\mathrm{V}\) [B1]; allowed ripple \(2.33\,\mathrm{V}\); \(C \ge 0.15/(100 \times 2.33)\) [M1] \(= 644\,\mathrm{\mu F}\) [A1].

(b) Peak \(= 0.94 \times 9.0 \times \sqrt2 - 1.4 = 10.56\,\mathrm{V}\) [B1]; ripple \(1.56\,\mathrm{V}\); \(C \ge 959\,\mathrm{\mu F}\) [A1].

(c) 1000 μF, since 470 is too small at either voltage [B1]; rating at least 16 V, above the peak with no load [B1]. The margin is small, so 2200 μF is the safer choice if the capacitor's value may be 20% low.
Q: [6 marks] ★★★ A triac dimmer controls a resistive heater. (a) Show that at \(\alpha = 90^\circ\) the power is half of full. (b) Find, by trial, the delay angle that gives a quarter of full power, to the nearest degree. (c) Suppose the delay came only from the phase shift of one RC network, \(\alpha = \varphi = \tan^{-1}(R/X_C)\). Explain why that could not give a quarter of full power, and what a diac changes.
H: For (b) try angles around 110° and 115°.
A: (a) \(1 - \tfrac12 + \sin 180^\circ/(2\pi) = 0.5\) [B1].

(b) At 110°: \(1 - 0.611 + \sin 220^\circ/(2\pi) = 0.287\) [M1]. At 115°: \(1 - 0.639 + \sin 230^\circ/(2\pi) = 0.239\) [M1]. At 114°: 0.248. So \(\alpha \approx 114^\circ\) [A1].

(c) \(\tan^{-1}\) of a positive number is always less than 90° [B1], so with \(\alpha = \varphi\) the delay cannot exceed a quarter cycle and the power cannot fall below one half. A diac adds more delay, \(\alpha = \varphi + \sin^{-1}(V_{BO}/V_{C0})\), which can pass 90° [B1].
:::

## Quick quiz

:::quiz
? Why does doping silicon with boron make it conduct better?
- It adds free electrons that carry negative charge
+ It creates holes that neighbouring electrons can move into
- It gives the silicon a positive charge overall
- It lowers the melting point of the silicon
> Boron has three outer electrons, leaving a gap in one bond. The material stays neutral.
? A diode is connected with its cathode to the positive supply. What happens?
- A large current flows as soon as the supply exceeds 0.7 V
- The voltage across it settles at 0.7 V
+ Only a tiny leakage current flows
- It behaves as a resistor of a few ohms
> This is reverse bias: the depletion layer widens.
? An npn transistor has a 0.20 A load and \(h_{FE(\min)} = 50\). What base current should a switch design use?
- 4 mA
- 10 mA
- 40 mA
+ 20 mA
> The least that could work is 0.20/50 = 4 mA, and the design rule is five times that.
? Why is there a resistor from a MOSFET's gate to 0 V?
- To limit the drain current in the load
+ To hold the gate low when nothing is driving it
- To raise the threshold voltage to 3 V
- To absorb the voltage spike from a coil
> A floating gate can pick up charge and switch on.
? A smoothed bridge supply from 50 Hz mains has its load current doubled. What happens to the ripple?
+ It roughly doubles
- It roughly halves
- It stays the same, since \(C\) is unchanged
- It rises only if the diodes overheat
> \(V_r = I/(f_rC)\): ripple is proportional to current.
? In a zener regulator the load is disconnected. What happens to the zener?
- It takes no current and switches off
- The output voltage rises to the input voltage
+ It takes all the resistor current and dissipates more power
- The resistor current falls to zero
> With no load, \(I_Z = I_R\), the worst case for heating the zener.
? A thyristor in a d.c. circuit is on. How can it be switched off?
- Remove the gate voltage
- Apply a second gate pulse
+ Reduce its current below the holding current
- Connect the gate to the anode
> The gate only turns it on.
? Where does crossover distortion appear in the output of a push–pull stage?
- At the positive and negative peaks
+ Where the signal passes through zero
- Only at high frequencies
- When the supply ripple is large
> Near zero neither transistor has 0.7 V on its base.
:::

:::checklist What you can now do
- [ ] I can explain conduction in n-type and p-type silicon and describe what happens at a p–n junction.
- [ ] I can use diode, LED, zener and photodiode characteristics and calculate series resistors.
- [ ] I can design an npn transistor switch using \(h_{FE}\), saturation and the five-times rule.
- [ ] I can design a MOSFET switch with \(g_M\) and \(r_{DS(\mathrm{on})}\), explain pinch-off and its two regions, check its heating and compare it with an npn.
- [ ] I can drive a relay, motor or solenoid safely with a flyback diode.
- [ ] I can explain half-wave and full-wave rectifiers and smoothing, and calculate peak voltage and ripple.
- [ ] I can design a zener regulator, explain line and load regulation, and describe a series regulator.
- [ ] I can use holding current, minimum gate voltage and minimum gate current, and explain capacitor commutation.
- [ ] I can draw and analyse a phase-control circuit with an RC network, a diac and a triac.
- [ ] I can describe emitter followers and push–pull stages, and remove crossover distortion by bias or negative feedback.
:::

## Limits of the model

- The 0.7 V drop is an approximation. Real diodes drop a little more at high current and less when hot.
- \(h_{FE}\) depends on current and temperature, and a MOSFET's threshold differs between parts; designs use the worst-case data-sheet value.
- Switching is not instant. Fast switching circuits must allow for charging the gate and base, and lose power during each change.
- Ripple formulas ignore the capacitor's internal resistance, and linear regulators are often replaced by switching regulators, which waste much less power. First-year courses study these, with magnetic components and control.

:::recap
- n-type has free electrons; p-type has holes. A p–n junction conducts when forward biased, above about 0.7 V in silicon.
- LED: \(R = (V_S - V_F)/I\), round up. Zener: used in reverse, holds \(V_Z\).
- npn switch: \(I_B = 5I_C/h_{FE(\min)}\), \(R_B = (V_{in} - 0.7)/I_B\), round down.
- MOSFET: gate voltage controls; \(I_D = g_M(V_{GS} - 3)\), \(P = I^2r_{DS(\mathrm{on})}\); add a gate resistor.
- Pinch-off at \(V_{DS} = V_{GS} - 3\): below it the MOSFET is ohmic, above it (saturation) the current is level.
- Coils need a flyback diode.
- Peak \(= \sqrt2 V_{\mathrm{rms}}\) minus 0.7 (half-wave) or 1.4 (bridge). \(V_r = I/(f_rC)\), \(f_r = 50\) or 100 Hz.
- Zener regulator: size \(R\) for low input and full load; size the zener for high input and no load.
- Thyristor latches on; triac does so both ways. Triggering needs the minimum gate voltage and current. Commutation: a charged capacitor reverses the anode for \(0.69R_LC\), longer than the turn-off time.
- Diac dimmer: \(\varphi = \tan^{-1}(R/X_C)\), and the diac fires when the capacitor reaches about 30 V.
- Emitter follower: \(V_{out} \approx V_{in} - 0.7\). Push–pull: \(P_{\max} = V_S^2/(8R_L)\), with crossover distortion unless biased or put inside a feedback loop.
:::

:::links
- watch: [Electrical engineering](https://www.khanacademy.org/science/electrical-engineering) · Khan Academy · diodes and transistors explained step by step, with questions
- explore: [Circuit simulator](https://www.falstad.com/circuit/) · Falstad · build a rectifier, regulator or switch and watch the currents move
- read: [Diodes](https://learn.sparkfun.com/tutorials/diodes) · SparkFun · diodes, LEDs and zeners with photographs of real parts
- read: [Transistors](https://learn.sparkfun.com/tutorials/transistors) · SparkFun · the transistor as a switch, with worked resistor choices
- watch: [The Engineering Mindset](https://theengineeringmindset.com/) · animations of power supplies and components
- practise: [Eduqas Electronics](https://www.eduqas.co.uk/qualifications/electronics-asa-level/) · Eduqas · official page with specification and papers

Links checked 23 December 2026.
:::

Next: [Op-amps and filters](#eng.opamps)

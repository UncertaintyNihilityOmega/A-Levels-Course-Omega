@chapter eng.electrical
@title Circuit analysis
@level as
@paper First-year degree: circuits · Eduqas Electronics (core section 2) · BTEC Unit 1 (C1)
@time 8–10 hours
@summary You will find every current and voltage in a circuit with several loops and sources, shrink a whole circuit to one source and one resistor, spot the loading errors that spoil real measurements, and handle capacitors, inductors and the voltage spikes that coils produce.

:::why
A phone charger, a car's wiring and the sensor board in a washing machine are all networks of sources and components. Series and parallel rules solve only the simplest of them. The methods in this chapter solve any of them, and they tell you what happens when you connect one circuit to another, which is where real designs go wrong.
:::

## Before you start

You need current, charge and potential difference from [Electricity](#phys.electricity), series and parallel resistors from [D.C. circuits](#phys.dc), and capacitors from [Capacitance](#phys.capacitance). The exponential curves come back from [The engineer's maths toolkit](#eng.maths).

:::try Warm-up
Q: (#phys.electricity) A wire carries 0.25 A for 2.0 minutes. How much charge passes a point in it?
A: \(Q = It = 0.25 \times 120 = 30\,\mathrm{C}\).
Q: (#phys.dc) Find the resistance of two 100 Ω resistors in parallel.
A: \(\dfrac1R = \dfrac1{100} + \dfrac1{100}\), so \(R = 50\,\Omega\).
Q: (#phys.capacitance) Find the charge on a 100 µF capacitor with 9.0 V across it.
A: \(Q = CV = 100 \times 10^{-6} \times 9.0 = 9.0 \times 10^{-4}\,\mathrm{C}\), which is 900 µC.
:::

## The rules every circuit obeys

A circuit is a set of **components** joined by wires. In the model used here a wire has no resistance, so every point of one unbroken wire is at the same potential. That lets you treat the whole wire as one place.

:::def Node
A point, or a set of points joined only by wire, where two or more components meet. All of a node is at one potential.
:::

:::def Branch and loop
A branch is a path through one component, or several in series, from one junction to another. A loop is any closed path through the circuit that returns to its starting point.
:::

One node is chosen as the **reference** and given the value 0 V. It is often drawn with the ground symbol (three short lines). The **voltage of a node** then means its potential difference from the reference. Choosing a different reference changes all the node voltages by the same amount, and changes no current.

Currents are drawn as **conventional current**: the direction positive charge would move, from high potential to low through a resistor.

### Kirchhoff's two laws

Gustav Kirchhoff published both laws in 1845, while he was still a student. Each is a conservation law you already trust.

:::def Kirchhoff's current law (KCL)
The sum of the currents flowing into a node equals the sum of the currents flowing out of it. It follows from conservation of charge: charge does not pile up at a junction.
:::

:::def Kirchhoff's voltage law (KVL)
Round any closed loop, the sum of the potential rises equals the sum of the potential drops. It follows from conservation of energy: a charge that returns to its starting point has its starting potential.
:::

:::key The sign method
1. Give every unknown current a name and **draw an arrow** for it. The direction is a guess; a wrong guess gives a negative answer, which is correct information, not a mistake.
2. Walk round each loop in one chosen direction.
3. Through a **resistor**, walking **with** the current arrow is a **drop** of \(IR\); walking against it is a rise of \(IR\).
4. Through a **voltage source**, walking from its − terminal to its + terminal is a **rise**; from + to − is a drop.
5. Write rises = drops. Add KCL equations until you have as many equations as unknowns.
:::

### Series and parallel, precisely

Two everyday words need an exact meaning here.

:::def Series and parallel
Components are **in series** when the same current must flow through both, because nothing else is connected between them. They are **in parallel** when both ends of one are joined to both ends of the other, so they have the same potential difference.
:::

Resistances in series add, \(R = R_1 + R_2\). In parallel the reciprocals add, and for two resistors this gives the useful short form \(R = \dfrac{R_1R_2}{R_1 + R_2}\), written \(R_1 \parallel R_2\) in this chapter.

:::warn Drawn in line is not the same as series
Two resistors drawn in a straight line are **not** in series if a third wire joins the point between them: some of the current from the first can leave before it reaches the second. Two resistors drawn far apart **are** in parallel if their ends are joined. Follow the wires, not the picture.
:::

### One circuit, four methods

The circuit below is the main example of this chapter. You will solve it four ways, with Kirchhoff's laws, node voltages, loop currents and superposition, and then shrink it with Thévenin's theorem. All the answers must agree. That is the best check there is.

:::html
<figure class="fig small"><svg viewBox="0 0 360 186" role="img" aria-label="Circuit with two sources feeding node A. Left branch: 12 volt source. Top left: resistor R1, 3 ohms, to node A. Middle branch: resistor R3, 6 ohms, from A to the bottom rail at 0 volts. Top right: resistor R2, 6 ohms, to a 6 volt source in the right branch. Current I1 flows right towards A, I2 flows left towards A and I3 flows down from A."><path class="ln" d="M62 50L62 90"/><path class="ln" d="M62 116L62 156"/><circle class="fp s-ink sw1" cx="62" cy="103" r="13"/><path class="ln thin" d="M58 96.5h8M62 92.5v8M58 109.5h8"/><path class="ln" d="M62 50L105 50"/><path class="ln" d="M137 50L180 50"/><rect class="fp s-ink sw1" x="105" y="43.5" width="32" height="13"/><path class="ln" d="M180 50L180 87"/><path class="ln" d="M180 119L180 156"/><rect class="fp s-ink sw1" x="173.5" y="87" width="13" height="32"/><path class="ln" d="M180 50L223 50"/><path class="ln" d="M255 50L298 50"/><rect class="fp s-ink sw1" x="223" y="43.5" width="32" height="13"/><path class="ln" d="M298 50L298 90"/><path class="ln" d="M298 116L298 156"/><circle class="fp s-ink sw1" cx="298" cy="103" r="13"/><path class="ln thin" d="M294 96.5h8M298 92.5v8M294 109.5h8"/><path class="ln" d="M62 156L298 156"/><circle class="fi" cx="180" cy="50" r="3"/><circle class="fi" cx="180" cy="156" r="3"/><path class="ln" d="M180 156L180 164"/><path class="ln" d="M170 164L190 164"/><path class="ln" d="M173.5 168L186.5 168"/><path class="ln" d="M177 172L183 172"/><text class="tl" x="121" y="36" text-anchor="middle">R₁ = 3 Ω</text><text class="tl" x="239" y="36" text-anchor="middle">R₂ = 6 Ω</text><text class="tl" x="194" y="108">R₃ = 6 Ω</text><text class="tl" x="42" y="108" text-anchor="end">12 V</text><text class="tl" x="318" y="108">6 V</text><text class="tl" x="180" y="36" text-anchor="middle">A</text><path class="c1 sw2" d="M76 50L92 50" marker-end="url(#ahs)"/><text class="tl" x="86" y="67" text-anchor="middle">I₁</text><path class="c1 sw2" d="M284 50L268 50" marker-end="url(#ahs)"/><text class="tl" x="274" y="67" text-anchor="middle">I₂</text><path class="c1 sw2" d="M180 58L180 78" marker-end="url(#ahs)"/><text class="tl" x="166" y="76" text-anchor="middle">I₃</text><text class="tl" x="212" y="176">0 V</text></svg><figcaption>Two sources feed node A through R₁ and R₂; the load R₃ joins A to the 0 V rail. The arrows show the directions chosen for the currents.</figcaption></figure>
:::

:::eg Use Kirchhoff's laws to find \(I_1\), \(I_2\) and \(I_3\) in the circuit above. [6 marks]
**KCL at A.** \(I_1\) and \(I_2\) flow in, \(I_3\) flows out:
\(I_3 = I_1 + I_2\) [B1]

**Left loop,** walking clockwise from the bottom left corner: up through the 12 V source (a rise), along \(R_1\) with \(I_1\) (a drop), down \(R_3\) with \(I_3\) (a drop):
\(12 = 3I_1 + 6I_3\) [M1]

**Right loop,** walking anticlockwise from the bottom right corner, so that you move with \(I_2\):
\(6 = 6I_2 + 6I_3\) [M1]

**Solve.** Put \(I_3 = I_1 + I_2\) into both:
\[\begin{aligned} 12 &= 9I_1 + 6I_2 \\ 6 &= 6I_1 + 12I_2 \end{aligned}\] [M1]
From the second, \(I_1 = 1 - 2I_2\). Then \(12 = 9 - 12I_2\), so
\(I_2 = -0.25\,\mathrm{A}\), \(I_1 = 1.5\,\mathrm{A}\) [A1]
\(I_3 = 1.25\,\mathrm{A}\) [A1]

**Meaning.** \(I_2\) is negative: the current in the right branch really flows **out** of node A and **into** the + terminal of the 6 V source. If that source is a rechargeable battery, it is being charged.

**Check.** The p.d. across \(R_3\) is \(6 \times 1.25 = 7.5\,\mathrm{V}\). Left loop: \(3 \times 1.5 + 7.5 = 12\). Right loop: \(6 \times (-0.25) + 7.5 = 6\). Both agree.
:::

## Node voltages

Kirchhoff's method needed three equations for three currents. The **node voltage method** usually needs fewer, because the unknowns are voltages and KVL is built in: once every node has a voltage, every loop closes by itself.

:::def Node voltage method
Name the voltage of each node that is not fixed by a source. At each of these nodes, write KCL with every current expressed by Ohm's law as (voltage difference) ÷ resistance. Solve the equations.
:::

:::key Writing the node equation
At node A, add up the currents **leaving** A and set the total to zero:
\[\sum \frac{V_A - V_{\text{other end}}}{R} = 0\]
A current source that pushes current **into** the node counts as a negative current leaving it. Using "leaving" for every branch, every time, removes almost all sign errors.
:::

:::eg Solve the two-source circuit by node voltages. [4 marks]
There is only one unknown node, A, with voltage \(V\). The far ends of the three branches are at 12 V, 0 V and 6 V.

**Currents leaving A:**
\[\frac{V - 12}{3} + \frac{V}{6} + \frac{V - 6}{6} = 0\] [M1]

**Multiply by 6:** \(2(V - 12) + V + (V - 6) = 0\), so \(4V = 30\) [M1]
\(V = 7.5\,\mathrm{V}\) [A1]

**Currents:** \(I_1 = \dfrac{12 - 7.5}{3} = 1.5\,\mathrm{A}\), \(I_3 = \dfrac{7.5}{6} = 1.25\,\mathrm{A}\), \(I_2 = \dfrac{6 - 7.5}{6} = -0.25\,\mathrm{A}\). [A1]

**Check.** The same three currents as before, with one equation instead of three.
:::

The method comes into its own with two or more unknown nodes. Here is a circuit with a current source, which keeps its current fixed whatever voltage is across it. It is described in words: draw it before you read on.

:::eg A 10 V source connects through 1 kΩ to node A. Node A connects to ground through 2 kΩ and to node B through 1 kΩ. Node B connects to ground through 2 kΩ, and a current source pushes 1.0 mA into B from ground. Find the voltages of A and B. [6 marks]
Work in volts, milliamps and kilohms: then \(\mathrm{V} \div \mathrm{k\Omega} = \mathrm{mA}\), and no powers of ten are needed.

**Node A:**
\[\frac{V_A - 10}{1} + \frac{V_A}{2} + \frac{V_A - V_B}{1} = 0\] [M1]

**Node B** (the source current enters, so it is \(-1\) leaving):
\[\frac{V_B - V_A}{1} + \frac{V_B}{2} - 1 = 0\] [M1]

**Tidy,** multiplying each by 2:
\[\begin{aligned} 5V_A - 2V_B &= 20 \\ -2V_A + 3V_B &= 2 \end{aligned}\] [A1]

**Solve.** Multiply the first by 3 and the second by 2 and add: \(11V_A = 64\), so
\(V_A = 5.82\,\mathrm{V}\) [M1] [A1]
Then \(V_B = \dfrac{2 + 2V_A}{3} = 4.55\,\mathrm{V}\). [A1]

**Check.** Current in from the 10 V source: \((10 - 5.818) \div 1 = 4.18\,\mathrm{mA}\). Out of A: \(2.91\) to ground and \(1.27\) to B. Into B: \(1.27 + 1.00 = 2.27\,\mathrm{mA}\), which leaves through \(B\)'s 2 kΩ: \(4.545 \div 2 = 2.27\,\mathrm{mA}\). Everything balances.
:::

Large circuits give many simultaneous equations. A computer solves them as a matrix equation, as in [The engineer's maths toolkit](#eng.maths). Circuit simulation programs build node equations like these for you.

## Loop currents

The other shortcut takes currents as the unknowns but builds KCL in from the start.

:::def Loop current (mesh current)
A current imagined to circulate round one window (mesh) of a circuit. The actual current in a branch shared by two meshes is the difference of their two loop currents.
:::

:::eg Solve the two-source circuit by loop currents. [5 marks]
Let \(I_a\) circulate clockwise round the left mesh and \(I_b\) clockwise round the right mesh. The current down \(R_3\) is then \(I_a - I_b\).

**Left mesh** (clockwise): \(12 = 3I_a + 6(I_a - I_b)\) [M1]

**Right mesh** (clockwise): the walk goes through \(R_2\) with \(I_b\), then down through the 6 V source from + to − (a drop), then up through \(R_3\), where \(I_b - I_a\) flows:
\(0 = 6I_b + 6 + 6(I_b - I_a)\) [M1]

**Tidy:**
\[\begin{aligned} 9I_a - 6I_b &= 12 \\ -6I_a + 12I_b &= -6 \end{aligned}\] [A1]

**Solve:** \(I_a = 1.5\,\mathrm{A}\) and \(I_b = 0.25\,\mathrm{A}\) [M1] [A1]

**Compare.** \(I_1 = I_a = 1.5\,\mathrm{A}\). \(I_2\) points the opposite way to \(I_b\), so \(I_2 = -0.25\,\mathrm{A}\). \(I_3 = I_a - I_b = 1.25\,\mathrm{A}\). The same as before.
:::

Which should you use? Count the unknowns. Choose node voltages when the circuit has few junctions and many branches between them. Choose loop currents when it has few windows and many junctions. Node voltages are the usual choice in electronics, where voltages are what you measure.

## Superposition

A circuit made of resistors and independent sources is **linear**: double every source and every current doubles. Linear systems obey a powerful rule, the same one you used for loads on beams.

:::def Principle of superposition
In a linear circuit with several sources, the current or voltage anywhere is the sum of the values produced by each source acting alone, with the others switched off.
:::

:::key Switching a source off
- A **voltage source** set to zero volts holds its two ends at the same potential: replace it by a **wire** (a short circuit).
- A **current source** set to zero amps passes no current: replace it by a **break** (an open circuit).
- Keep every resistor where it is, including any resistance inside a source.
:::

:::eg Find the p.d. across \(R_3\) in the two-source circuit by superposition. [5 marks]
**The 12 V source alone.** Replace the 6 V source by a wire. Now \(R_2\) runs from A to ground, in parallel with \(R_3\): \(6 \parallel 6 = 3\,\Omega\). [M1]
The divider of \(R_1\) and 3 Ω gives \(V' = 12 \times \dfrac{3}{3 + 3} = 6.0\,\mathrm{V}\) [A1]

**The 6 V source alone.** Replace the 12 V source by a wire. \(R_1\) is now in parallel with \(R_3\): \(3 \parallel 6 = 2\,\Omega\). [M1]
\(V'' = 6 \times \dfrac{2}{2 + 6} = 1.5\,\mathrm{V}\) [A1]

**Add,** since both push node A positive:
\(V = V' + V'' = 7.5\,\mathrm{V}\) [A1]

**Check.** It matches the node result, \(7.5\,\mathrm{V}\).
:::

Superposition also explains where each part of a signal comes from: in an amplifier, engineers treat the steady d.c. supply and the small a.c. signal separately in exactly this way.

:::warn Powers do not superpose
Add currents and voltages, never powers. \(P = I^2R\) is not linear. In \(R_3\) the two sources alone would give \(6^2/6 = 6.0\,\mathrm{W}\) and \(1.5^2/6 = 0.375\,\mathrm{W}\), but the true power is \(7.5^2/6 = 9.375\,\mathrm{W}\). Find the total voltage first, then the power.
:::

Superposition needs linearity. A circuit containing a diode, a filament lamp or a transistor does not obey it.

## Thévenin's theorem

Often you do not care about every current. You care about **one** component, such as a load you are going to change: a loudspeaker, a sensor input, a motor. Thévenin's theorem lets you replace everything else by two numbers.

:::def Thévenin equivalent
Any linear network of sources and resistors, seen from two terminals, behaves exactly like a single voltage source \(V_{th}\) in series with a single resistor \(R_{th}\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 300" role="img" aria-label="Top: a box labelled any network of sources and resistors, with two terminals a and b and a load resistor R L across them. Bottom: the Thévenin equivalent, a single source V th in series with a single resistor R th, feeding the same load between terminals a and b."><rect class="fm s-ink sw1" x="24" y="24" width="142" height="94"/><text class="tl" x="95" y="66" text-anchor="middle">any sources</text><text class="tl" x="95" y="84" text-anchor="middle">and resistors</text><path class="ln" d="M166 40L262 40"/><path class="ln" d="M166 102L262 102"/><path class="ln" d="M262 40L262 55"/><path class="ln" d="M262 87L262 102"/><rect class="fp s-ink sw1" x="255.5" y="55" width="13" height="32"/><circle class="fp s-ink sw1" cx="210" cy="40" r="3.5"/><circle class="fp s-ink sw1" cx="210" cy="102" r="3.5"/><text class="tl" x="210" y="30" text-anchor="middle">a</text><text class="tl" x="210" y="121" text-anchor="middle">b</text><text class="tl" x="276" y="75">R<tspan class="ts" dy="3">L</tspan></text><text class="ts" x="165" y="148" text-anchor="middle">behaves at a and b exactly like</text><path class="ln" d="M60 182L60 210"/><path class="ln" d="M60 236L60 264"/><circle class="fp s-ink sw1" cx="60" cy="223" r="13"/><path class="ln thin" d="M56 216.5h8M60 212.5v8M56 229.5h8"/><path class="ln" d="M60 182L109 182"/><path class="ln" d="M141 182L190 182"/><rect class="fp s-ink sw1" x="109" y="175.5" width="32" height="13"/><path class="ln" d="M190 182L262 182"/><path class="ln" d="M262 182L262 207"/><path class="ln" d="M262 239L262 264"/><rect class="fp s-ink sw1" x="255.5" y="207" width="13" height="32"/><path class="ln" d="M60 264L262 264"/><circle class="fp s-ink sw1" cx="210" cy="182" r="3.5"/><circle class="fp s-ink sw1" cx="210" cy="264" r="3.5"/><text class="tl" x="42" y="227" text-anchor="end">V<tspan class="ts" dy="3">th</tspan></text><text class="tl" x="125" y="168" text-anchor="middle">R<tspan class="ts" dy="3">th</tspan></text><text class="tl" x="210" y="172" text-anchor="middle">a</text><text class="tl" x="210" y="284" text-anchor="middle">b</text><text class="tl" x="276" y="227">R<tspan class="ts" dy="3">L</tspan></text></svg><figcaption>Thévenin's theorem: whatever is inside the box, its terminals a and b behave like one source in series with one resistor.</figcaption></figure>
:::

:::key Finding V th and R th
1. **Remove the load.**
2. \(V_{th}\) is the **open-circuit voltage** between the two terminals.
3. \(R_{th}\) is the resistance between the terminals with every source switched off: voltage sources replaced by a wire, current sources by a break.
4. Draw the equivalent, put the load back, and treat it as a simple series circuit:
\[I = \frac{V_{th}}{R_{th} + R_L} \qquad V_L = V_{th}\,\frac{R_L}{R_{th} + R_L}\]
:::

:::proof Why one source and one resistor are enough
Connect to the terminals a test source that draws any current \(I\) out of the network, and ask what voltage \(V\) appears.

The network is linear, so superposition applies to its own sources and the test current together.

With the test current switched off (a break), the network's own sources give the open-circuit voltage \(V_{th}\).

With the network's sources switched off and only the test current acting, the network is just resistors, with total resistance \(R_{th}\). The current \(I\) drawn out of it lowers the terminal voltage by \(IR_{th}\).

Adding the two: \(V = V_{th} - IR_{th}\), which is exactly the equation of a source \(V_{th}\) in series with \(R_{th}\). So no outside test can tell the two apart.
:::

:::eg Find the Thévenin equivalent seen by \(R_3\) in the two-source circuit. Then find the current and power in loads of 2 Ω, 6 Ω and 18 Ω. [7 marks]
**Remove \(R_3\).** A single loop remains: 12 V, 3 Ω, 6 Ω, 6 V, with the sources opposing. The current is
\(I = \dfrac{12 - 6}{3 + 6} = \dfrac23\,\mathrm{A}\) [M1]

**Open-circuit voltage** at A: start at ground, rise 12 V, drop \(3 \times \tfrac23 = 2\,\mathrm{V}\):
\(V_{th} = 10\,\mathrm{V}\) [A1]

**Sources off:** both become wires, so \(R_1\) and \(R_2\) are both between A and ground:
\(R_{th} = 3 \parallel 6 = 2.0\,\Omega\) [M1] [A1]

**Loads.** \(I = \dfrac{10}{2 + R_L}\) and \(P = I^2R_L\):

| \(R_L\) / Ω | 2 | 6 | 18 |
|---|---|---|---|
| \(I\) / A | 2.50 | 1.25 | 0.500 |
| \(P\) / W | 12.5 | 9.38 | 4.50 |

[M1] [A1] [A1]

**Check.** With 6 Ω, \(I = 1.25\,\mathrm{A}\), exactly \(I_3\) from the earlier methods. Changing the load now costs one line of arithmetic instead of a fresh circuit analysis.
:::

A **Norton equivalent** says the same thing with a current source: a source of \(I_N = V_{th}/R_{th}\) in parallel with \(R_{th}\). Use whichever is easier to draw.

### Measuring a Thévenin equivalent

You can find \(V_{th}\) and \(R_{th}\) of a real box without opening it. Measure the voltage with nothing connected: that is \(V_{th}\). Then connect a known load \(R_L\) and measure again. The loaded voltage is \(V = V_{th}R_L/(R_{th} + R_L)\), so

\[R_{th} = R_L\left(\frac{V_{th}}{V} - 1\right)\]

Do not try to measure the short-circuit current. It is \(V_{th}/R_{th}\), which for a battery can be large enough to start a fire.

:::eg An unknown signal source reads 6.0 V with nothing connected and 4.7 V with a 470 Ω load. Find its equivalent, and predict the voltage across a 1.0 kΩ load. [4 marks]
**Open circuit:** \(V_{th} = 6.0\,\mathrm{V}\) [B1]

**Resistance:** \(R_{th} = 470\left(\dfrac{6.0}{4.7} - 1\right) = 130\,\Omega\) [M1] [A1]

**Prediction:** \(V = 6.0 \times \dfrac{1000}{130 + 1000} = 5.31\,\mathrm{V}\) [A1]

**Check.** A lighter load (larger \(R_L\)) gives a voltage closer to 6.0 V, as it must.
:::

Thévenin's theorem works with current sources too.

:::eg A 12 V source connects to node A through 2 kΩ. A 3 kΩ resistor joins A to ground, and a current source pushes 1.0 mA into A from ground. Find the Thévenin equivalent between A and ground. [6 marks]
**Open circuit.** Node equation in mA and kΩ:
\[\frac{V - 12}{2} + \frac{V}{3} - 1 = 0\] [M1]
Multiplying by 6: \(3V - 36 + 2V - 6 = 0\), so
\(V_{th} = 8.4\,\mathrm{V}\) [A1]

**Sources off:** the voltage source becomes a wire and the current source a break.
\(R_{th} = 2 \parallel 3 = 1.2\,\mathrm{k\Omega}\) [M1] [A1]

**Check by superposition.** The 12 V alone (current source broken): \(12 \times \dfrac35 = 7.2\,\mathrm{V}\). The 1 mA alone (12 V shorted): \(1.0 \times 1.2 = 1.2\,\mathrm{V}\). [M1] Total \(8.4\,\mathrm{V}\). [A1]
:::

:::story Two inventors, one theorem
The German physicist Hermann von Helmholtz published this result in 1853, while studying the electrical behaviour of animal tissue. About thirty years later Léon Charles Thévenin, a French telegraph engineer, found it again and published it in 1883, apparently without knowing of the earlier work. His version was the one engineers learned, so the theorem carries his name. In some countries it is called the Helmholtz–Thévenin theorem.
:::

## Loading: what happens when you connect things

No real source is ideal. A battery, a sensor, a signal generator and even a potential divider all have a Thévenin resistance, often called their **output resistance** (for a cell, **internal resistance**). Draw current from them and their output falls.

:::def Electromotive force and terminal potential difference
The e.m.f. of a source is the energy it gives to each coulomb, which equals the p.d. across it when no current flows. The terminal p.d. is the voltage actually across its terminals when it supplies current: \(V = \mathcal{E} - Ir\).
:::

So a 9.0 V battery with internal resistance 2.0 Ω supplying 150 mA shows only \(9.0 - 0.15 \times 2.0 = 8.7\,\mathrm{V}\). The e.m.f. is \(V_{th}\), and \(r\) is \(R_{th}\).

:::def Loading
The change in the output of a circuit caused by connecting another circuit to it, which draws current from it.
:::

### The loaded potential divider

A potential divider makes a fraction of a supply voltage: \(V_{\text{out}} = V_{\text{in}} \dfrac{R_{\text{bottom}}}{R_{\text{top}} + R_{\text{bottom}}}\). That formula assumes nothing draws current from the output. Real loads do.

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="A potential divider on a 9 volt supply: two 10 kilohm resistors in series. A 10 kilohm load, drawn with dashed connections, is connected across the lower resistor. The output voltage is taken across the lower resistor."><path class="ln" d="M42 30L42 85"/><path class="ln" d="M42 111L42 166"/><circle class="fp s-ink sw1" cx="42" cy="98" r="13"/><path class="ln thin" d="M38 91.5h8M42 87.5v8M38 104.5h8"/><path class="ln" d="M42 30L140 30"/><path class="ln" d="M140 30L140 48"/><path class="ln" d="M140 80L140 98"/><rect class="fp s-ink sw1" x="133.5" y="48" width="13" height="32"/><path class="ln" d="M140 98L140 116"/><path class="ln" d="M140 148L140 166"/><rect class="fp s-ink sw1" x="133.5" y="116" width="13" height="32"/><path class="ln" d="M42 166L140 166"/><path class="ln dash" d="M140 98L236 98"/><path class="ln" d="M236 98L236 116"/><path class="ln" d="M236 148L236 166"/><rect class="fp s-ink sw1" x="229.5" y="116" width="13" height="32"/><path class="ln dash" d="M140 166L236 166"/><circle class="fi" cx="140" cy="98" r="3"/><circle class="fi" cx="140" cy="166" r="3"/><text class="tl" x="22" y="103" text-anchor="end">9 V</text><text class="tl" x="126" y="68" text-anchor="end">10 kΩ</text><text class="tl" x="126" y="136" text-anchor="end">10 kΩ</text><text class="tl" x="252" y="130">load</text><text class="tl" x="252" y="146">10 kΩ</text><text class="tl" x="188" y="88" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text></svg><figcaption>Connecting a load (dashed wires) puts it in parallel with the lower resistor, so the output falls.</figcaption></figure>
:::

:::eg A 9.0 V supply feeds a divider of two 10 kΩ resistors. Find the output with no load, and with a 10 kΩ load across the lower resistor. [5 marks]
**No load:** \(V_{\text{out}} = 9.0 \times \dfrac{10}{20} = 4.5\,\mathrm{V}\) [B1]

**Loaded:** the lower resistor and the load are in parallel: \(10 \parallel 10 = 5.0\,\mathrm{k\Omega}\). [M1]
\(V_{\text{out}} = 9.0 \times \dfrac{5}{10 + 5} = 3.0\,\mathrm{V}\) [A1]

**Thévenin view.** The divider is a source of \(V_{th} = 4.5\,\mathrm{V}\) with \(R_{th} = 10 \parallel 10 = 5.0\,\mathrm{k\Omega}\). [M1]
The load gets \(4.5 \times \dfrac{10}{5 + 10} = 3.0\,\mathrm{V}\). [A1]

**Decision.** A third of the voltage has gone. A divider is fine for providing a **reference** voltage to something that draws almost no current, and useless as a power supply.
:::

The Thévenin view gives a rule you can use for any source.

:::key The loading error
When a source with output resistance \(R_{th}\) drives a load \(R_L\), the load gets the fraction \(\dfrac{R_L}{R_{th} + R_L}\) of \(V_{th}\). The fraction lost is
\[\text{error} = \frac{R_{th}}{R_{th} + R_L}\]
So \(R_L = 10R_{th}\) loses about 9%, and \(R_L = 100R_{th}\) loses about 1%. A good signal connection has a **load resistance much larger than the source resistance**.
:::

The divider below is the kind used with sensors in [Sensors, actuators and instrumentation](#eng.sensors). It has a thermistor in one arm, so its output changes with temperature. Before you touch it, predict which way the output moves when the sensor's resistance falls. Then check, and compare with the sensor in the other arm. The divider formula here assumes that no load is connected.

:::html
<div class="widget" data-w="phys-divider" data-mode="thermistor" data-pos="top" data-vin="6" data-r="10"></div>
:::

You should have found that the output follows \(V_{\text{in}} R_{\text{bottom}}/(R_{\text{top}} + R_{\text{bottom}})\), and that moving the sensor from the top arm to the bottom arm reverses the direction of the change.

### Meters load circuits too

A voltmeter is a load connected across the thing you measure, so it needs a **very high** resistance. A typical digital multimeter has about 10 MΩ. An ammeter goes in series, so it needs a **very low** resistance.

:::eg A 9.0 V supply feeds two 1.0 MΩ resistors in series. A digital voltmeter of resistance 10 MΩ measures the voltage across one of them. What does it read? [4 marks]
**True value** without the meter: 4.50 V. [B1]

**With the meter,** the lower arm is \(1.0 \parallel 10 = \dfrac{1.0 \times 10}{11} = 0.909\,\mathrm{M\Omega}\). [M1]
\(V = 9.0 \times \dfrac{0.909}{1.0 + 0.909} = 4.29\,\mathrm{V}\) [M1] [A1]

**Meaning.** The reading is 4.8% low, although the meter is a good one. The source resistance here is \(1.0 \parallel 1.0 = 0.50\,\mathrm{M\Omega}\), and \(R_L\) is only 20 times larger.
:::

Older analogue voltmeters are far worse: their resistance can be a few hundred kilohms. An ammeter does the same harm in the other direction. A 10 Ω ammeter inserted into a 9.0 V circuit with 100 Ω of resistance reads \(9.0/110 = 81.8\,\mathrm{mA}\), when the current without it was 90.0 mA.

### Maximum power transfer

Sometimes you want the load to receive as much **power** as possible, as when an aerial feeds a radio receiver. Which load resistance does that?

:::proof The load that takes the most power
The power in the load is \(P = I^2R_L = \dfrac{V_{th}^2 R_L}{(R_{th} + R_L)^2}\).

Differentiate with respect to \(R_L\) with the quotient rule:
\[\frac{\mathrm dP}{\mathrm dR_L} = V_{th}^2\,\frac{(R_{th} + R_L)^2 - 2R_L(R_{th} + R_L)}{(R_{th} + R_L)^4} = V_{th}^2\,\frac{R_{th} - R_L}{(R_{th} + R_L)^3}\]

This is zero when \(R_L = R_{th}\).

For smaller \(R_L\) it is positive and for larger \(R_L\) negative, so this is a maximum.

Putting \(R_L = R_{th}\) back gives \(P_{\max} = \dfrac{V_{th}^2}{4R_{th}}\).
:::

:::def Maximum power transfer theorem
A source with Thévenin resistance \(R_{th}\) delivers the greatest power to a load when the load resistance equals \(R_{th}\). The efficiency is then only 50%.
:::

For the two-source circuit, \(V_{th} = 10\,\mathrm{V}\) and \(R_{th} = 2\,\Omega\):

:::plot Power delivered to the load by a 10 V source with 2 Ω of internal resistance. The peak of 12.5 W is at 2 Ω.
--f "100*x/(x+2)**2+0*sqrt(x)+0*sqrt(14-x)" --x 0 16 --y 0 16 --pt "2,12.5,2 Ω gives 12.5 W@ne" --pt "6,9.375,6 Ω: 9.38 W@ne" --vline 2 --xlabel "load resistance / Ω" --ylabel "power in load / W" --alt "A curve of load power against load resistance. It rises steeply from zero to a peak of 12.5 watts at 2 ohms, then falls slowly, to 9.38 watts at 6 ohms."
:::

The peak is broad: a load of 6 Ω, three times the matched value, still gets three quarters of the maximum. The **efficiency** is the fraction of the source's power that reaches the load:

\[\eta = \frac{I^2R_L}{I^2(R_{th} + R_L)} = \frac{R_L}{R_{th} + R_L}\]

At the matched load it is 50%: as much power heats the source as does useful work. That is acceptable when the signal is tiny and you want all of it you can get. It is terrible for a power supply or the grid, where the source resistance is made as small as possible and the load is far larger. **Match for signals; do not match for power.**

## Choosing real resistors

The calculation gives a value such as 667 Ω. Shops sell standard values.

:::def E24 series
The 24 preferred resistor values in each decade: 10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82 and 91, times any power of ten. Each is about 10% above the one before.
:::

:::def Tolerance
The range within which the true value of a component lies, as a percentage of the marked value. A 680 Ω resistor of 5% tolerance may be anything from 646 Ω to 714 Ω.
:::

:::def Power rating
The greatest power a component can turn into heat continuously without overheating. Common small resistors are rated at 0.125 W, 0.25 W, 0.5 W or 1 W.
:::

:::formula Power in a resistor
\[P = VI = I^2R = \frac{V^2}{R}\]
\(V\) is the p.d. across the resistor, not the supply voltage.
:::

A common design habit is to choose a rating at least **twice** the calculated power, so that the part runs cool and survives a warm day.

:::eg An indicator LED needs about 15 mA from a 12 V supply. The data sheet gives 2.0 V across the LED at this current. Choose an E24 resistor and its power rating. [6 marks]
**The resistor takes the rest of the voltage:** \(12 - 2.0 = 10\,\mathrm{V}\). [B1]

\(R = \dfrac{10}{0.015} = 667\,\Omega\) [M1] [A1]

**Choose 680 Ω,** the E24 value just above, so the current is slightly less than 15 mA:
\(I = \dfrac{10}{680} = 14.7\,\mathrm{mA}\) [A1]

**Power:** \(P = \dfrac{10^2}{680} = 0.147\,\mathrm{W}\) [M1]

**Decision.** A 0.25 W resistor would be running at 59% of its rating. To keep under half, choose a **0.5 W, 680 Ω** resistor. [A1]
:::

Values set by ratios need a tolerance check.

:::eg A 12 V signal must be reduced to feed an input of a microcontroller (a small computer on a chip) that must never exceed 5.0 V. Design an E24 divider with 5% resistors. The input draws negligible current. [7 marks]
**Target ratio.** A first idea is \(R_{\text{bottom}} = 15\,\mathrm{k\Omega}\) with \(R_{\text{top}} = 22\,\mathrm{k\Omega}\): \(V = 12 \times \dfrac{15}{37} = 4.86\,\mathrm{V}\). [M1]

**Worst case.** The output is highest when the bottom resistor is 5% high and the top one 5% low:
\(V = 12 \times \dfrac{15.75}{20.9 + 15.75} = 5.16\,\mathrm{V}\) [M1] [A1]
That is over 5.0 V, so reject it.

**Try** \(R_{\text{top}} = 24\,\mathrm{k\Omega}\): nominal \(12 \times \dfrac{15}{39} = 4.62\,\mathrm{V}\). [M1]
Worst case: \(12 \times \dfrac{15.75}{22.8 + 15.75} = 4.90\,\mathrm{V}\) [A1]

**Check the low side too:** \(12 \times \dfrac{14.25}{25.2 + 14.25} = 4.33\,\mathrm{V}\), which the input must still count as logic 1 (a clear "on" signal). [B1]

**Decision.** Use 24 kΩ over 15 kΩ. It is safe even with both resistors at their worst. [B1]
:::

## Capacitors in d.c. circuits

A capacitor is two conductors separated by an insulator. It stores charge, and with it energy.

:::def Capacitance
The charge stored per volt: \(C = Q/V\), in farads (F). Practical values run from picofarads (\(10^{-12}\,\mathrm F\)) to thousands of microfarads.
:::

Once a capacitor is charged and nothing changes, **no current flows through it**. In a d.c. steady state a capacitor behaves like a break.

:::key Capacitors combine the opposite way to resistors
- **In parallel,** they share the voltage, so the charges add: \(C = C_1 + C_2\).
- **In series,** they carry the same charge, so the voltages add: \(\dfrac1C = \dfrac1{C_1} + \dfrac1{C_2}\).
:::

:::eg A 100 µF and a 220 µF capacitor are connected in parallel, then in series, across 12 V. Find the combined capacitance each time, and the p.d. across each capacitor in series. [6 marks]
**Parallel:** \(C = 100 + 220 = 320\,\mathrm{\mu F}\) [B1]

**Series:** \(C = \dfrac{100 \times 220}{320} = 68.8\,\mathrm{\mu F}\) [M1] [A1]

**Charge in series.** Both carry the charge of the combination: \(Q = 68.75 \times 12 = 825\,\mathrm{\mu C}\). [M1]

\(V_1 = \dfrac{825}{100} = 8.25\,\mathrm{V}\), \(V_2 = \dfrac{825}{220} = 3.75\,\mathrm{V}\) [A1] [A1]

**Check.** \(8.25 + 3.75 = 12\). The **smaller** capacitor takes the **larger** share of the voltage, because it needs more volts to hold the same charge.
:::

### Energy stored

:::formula Energy in a capacitor
\[E = \tfrac12 QV = \tfrac12 CV^2 = \frac{Q^2}{2C}\]
:::

:::proof Where the half comes from
While a capacitor charges, its voltage is \(v = q/C\), where \(q\) is the charge so far.

Moving a further small charge \(\delta q\) onto it takes work \(v\,\delta q = \dfrac{q}{C}\,\delta q\).

Adding up from \(q = 0\) to \(q = Q\): \(E = \displaystyle\int_0^Q \frac{q}{C}\,\mathrm dq = \frac{Q^2}{2C}\).

Using \(Q = CV\) gives \(E = \tfrac12 CV^2\).

The half is there because the voltage was not \(V\) all the time: it rose from zero, so the average was \(V/2\).
:::

A 470 µF capacitor at 12 V stores \(\tfrac12 \times 470 \times 10^{-6} \times 12^2 = 33.8\,\mathrm{mJ}\). That is tiny beside a battery, but a capacitor can release it in microseconds. This is why a camera flash and a defibrillator use capacitors, and why a large capacitor must be discharged before anyone touches it.

### Charging and discharging through a resistor

Connect a capacitor to a source through a resistor, and it does not charge at once. The current starts large and dies away as the capacitor voltage rises and leaves less voltage across the resistor. The result is the first-order response you met in [The engineer's maths toolkit](#eng.maths).

:::formula RC charging and discharging
Time constant \(\tau = RC\) (seconds, with \(R\) in ohms and \(C\) in farads).
\[\text{charging: } v = V_0\left(1 - e^{-t/RC}\right) \qquad \text{discharging: } v = V_0\,e^{-t/RC}\]
The current in both cases is \(i = I_0 e^{-t/RC}\) with \(I_0 = V_0/R\). Here \(V_0\) is the source voltage when charging and the starting voltage when discharging.
:::

:::proof Solving the charging equation
The source voltage is shared: \(V_0 = iR + v\).

The current is the rate at which charge arrives, \(i = \dfrac{\mathrm dq}{\mathrm dt} = C\dfrac{\mathrm dv}{\mathrm dt}\).

So \(RC\dfrac{\mathrm dv}{\mathrm dt} = V_0 - v\).

Separate and integrate: \(\displaystyle\int \frac{\mathrm dv}{V_0 - v} = \int \frac{\mathrm dt}{RC}\), giving \(-\ln(V_0 - v) = \dfrac{t}{RC} + c\).

At \(t = 0\), \(v = 0\), so \(c = -\ln V_0\). Then \(\ln\dfrac{V_0 - v}{V_0} = -\dfrac{t}{RC}\).

Rearranged: \(v = V_0\left(1 - e^{-t/RC}\right)\).
:::

Two numbers are worth remembering.

:::key Half-time and five time constants
- The voltage reaches half way (charging) or falls to half (discharging) after \(t = RC\ln 2 \approx 0.69RC\).
- After \(\tau\) it has done 63% of the change; after \(5\tau\) over 99%. Engineers call the capacitor fully charged or discharged after \(5RC\).
:::

:::plot Charging and discharging with a time constant of 4.7 s and a 9 V supply. The two curves cross at half voltage, after 0.69 time constants.
--f "9*(1-exp(-x/4.7))+0*sqrt(x)+0*sqrt(24-x)" --f "9*exp(-x/4.7)+0*sqrt(x)+0*sqrt(24-x)" --label "charging" --label "discharging" --x 0 28 --y 0 12 --pt "4.7,5.69,5.69 V at τ@e" --pt "3.26,4.5,half@e" --hline 9 --legend tr --xlabel "time / s" --ylabel "voltage / V" --alt "Two exponential curves against time. The charging curve rises from 0 towards 9 volts, reaching 5.69 volts at 4.7 seconds. The discharging curve falls from 9 volts towards 0. They cross at 4.5 volts at 3.26 seconds."
:::

:::eg A 100 µF capacitor charges from a 9.0 V supply through 47 kΩ, starting empty. Find the time constant, the half-time, and the time to reach 6.0 V. [6 marks]
**Time constant:** \(\tau = RC = 47 \times 10^3 \times 100 \times 10^{-6} = 4.7\,\mathrm{s}\) [B1]

**Half-time:** \(0.69 \times 4.7 = 3.26\,\mathrm{s}\) (\(\tau \ln 2\)) [B1]

**Reach 6.0 V:** \(6.0 = 9.0\left(1 - e^{-t/4.7}\right)\) [M1]
so \(e^{-t/4.7} = \dfrac13\) [M1]
\(t = 4.7\ln 3 = 5.16\,\mathrm{s}\) [A1]

**Check.** Between one half-time (4.5 V at 3.3 s) and two (6.75 V at 6.5 s), as it should be. The starting current is \(9.0/47\,000 = 0.19\,\mathrm{mA}\). [B1]
:::

The tool below shows the same circuit charging. Compare its curve with the one above, and find the time at which the voltage is half of 9 V.

:::html
<div class="widget" data-w="phys-rc" data-c="100" data-r="47" data-v="9" data-mode="charge" data-show="v"></div>
:::

You should have found about 3.3 s, which is \(0.69RC\). A different resistance or capacitance would leave the final voltage the same and stretch or shrink every time in proportion to \(RC\).

RC circuits make timers, delays and smoothing. Thévenin's theorem handles the awkward cases, where the capacitor is fed by more than one resistor.

:::eg A 12 V supply feeds a divider of 20 kΩ (top) and 30 kΩ (bottom), and a 220 µF capacitor is connected across the 30 kΩ. The supply is switched on with the capacitor empty. When does the capacitor reach 5.0 V? [6 marks]
**Thévenin equivalent** seen by the capacitor:
\(V_{th} = 12 \times \dfrac{30}{50} = 7.2\,\mathrm{V}\) [M1]
\(R_{th} = 20 \parallel 30 = 12\,\mathrm{k\Omega}\) [M1] [A1]

**Time constant:** \(\tau = 12\,000 \times 220 \times 10^{-6} = 2.64\,\mathrm{s}\) [A1]

**Reach 5.0 V:** \(t = -\tau\ln\left(1 - \dfrac{5.0}{7.2}\right)\) [M1]
\(t = 3.13\,\mathrm{s}\) [A1]

**Check.** The capacitor can never pass 7.2 V, not 12 V: the divider limits it. Using 12 V and 20 kΩ would have given the wrong answer twice over.
:::

## Inductors

Wind a wire into a coil and you get a component with a different habit: it resists **changes** of current. A current builds a magnetic field, and a changing field induces an e.m.f. that opposes the change, as in [Electromagnetic induction](#phys.induction).

:::def Inductor and inductance
An inductor is a coil of wire that stores energy in its magnetic field. Its inductance \(L\), in henrys (H), is the voltage across it per rate of change of current: \(v = L\,\dfrac{\mathrm di}{\mathrm dt}\).
:::

Motor windings, the coils of relays (switches worked by an electromagnet), solenoids and transformers are all inductors. Read the formula in two ways:

- a **steady** current gives \(\mathrm di/\mathrm dt = 0\), so no voltage: an ideal inductor in a d.c. steady state is a **wire** (a real coil is its winding resistance);
- a **sudden** change of current needs a huge voltage.

A capacitor's voltage cannot jump; an inductor's current cannot jump. In mechanical terms, an inductor is like a mass or flywheel: it takes effort to speed up and effort to stop.

:::formula Energy in an inductor
\[E = \tfrac12 LI^2\]
:::

The reason mirrors the capacitor: the power going in is \(vi = L i\,\dfrac{\mathrm di}{\mathrm dt}\), and integrating from 0 to \(I\) gives \(\tfrac12 LI^2\).

### The RL time constant

Switch a coil of inductance \(L\) and resistance \(R\) on to a voltage \(V\). The supply is shared: \(V = iR + L\,\mathrm di/\mathrm dt\). At first the current is zero, so the whole supply voltage appears across the inductance. As the current grows, the resistance takes a larger share and the growth slows down.

:::formula RL circuit
Time constant \(\tau = \dfrac{L}{R}\).
\[\text{switching on: } i = \frac{V}{R}\left(1 - e^{-t/\tau}\right) \qquad \text{current dying: } i = I_0\,e^{-t/\tau}\]
:::

:::proof Solving the coil equation
Let \(I = V/R\), the current when nothing changes any more. Divide \(V = iR + L\,\dfrac{\mathrm di}{\mathrm dt}\) by \(R\): \(I - i = \tau\,\dfrac{\mathrm di}{\mathrm dt}\), with \(\tau = L/R\).

Separate the variables: \(\dfrac{\mathrm di}{I - i} = \dfrac{\mathrm dt}{\tau}\).

Integrate from \(i = 0\) at \(t = 0\): \(-\ln(I - i) + \ln I = \dfrac t\tau\), so \(\dfrac{I - i}{I} = e^{-t/\tau}\).

Rearrange: \(i = I\left(1 - e^{-t/\tau}\right)\).

With the supply replaced by a plain connection, \(V = 0\) and \(\tau\,\dfrac{\mathrm di}{\mathrm dt} = -i\). Separating and integrating from \(I_0\) gives \(\ln\dfrac{i}{I_0} = -\dfrac t\tau\), so \(i = I_0e^{-t/\tau}\).
:::

:::eg A relay coil has resistance 120 Ω and inductance 0.48 H and is switched on to 12 V. The data sheet gives 50 mA as the current at which the contacts close. Find the final current, the time constant, the time to close and the energy stored. [6 marks]
**Final current:** \(I = \dfrac{12}{120} = 0.10\,\mathrm{A}\) [B1]

**Time constant:** \(\tau = \dfrac{0.48}{120} = 4.0\,\mathrm{ms}\) [B1]

**Close at 50 mA:** \(50 = 100\left(1 - e^{-t/\tau}\right)\), so \(e^{-t/\tau} = 0.5\) [M1]
\(t = 4.0\ln 2 = 2.8\,\mathrm{ms}\) [A1]

**Energy:** \(E = \tfrac12 \times 0.48 \times 0.10^2 = 2.4\,\mathrm{mJ}\) [M1] [A1]

**Check.** The delay is set by the coil alone. The contacts move a few milliseconds after the switch closes, plus the time the metal takes to move.
:::

### Why a coil needs a flyback diode

Now open the switch. The coil's current of 0.10 A cannot stop instantly. Suppose the switch, a transistor say, stops it in 1.0 µs. Then

\[v = L\frac{\mathrm di}{\mathrm dt} = 0.48 \times \frac{0.10}{1.0 \times 10^{-6}} = 48\,000\,\mathrm{V}\]

The coil would never reach 48 kV: long before then, the voltage punches through the transistor, or sparks across the switch contacts, and the stored energy goes into damaging them. The cure costs a few pence.

:::def Flyback diode
A diode connected across a coil, reverse biased in normal use (connected so that the supply tries to push current the blocked way), which gives the coil's current a path to circulate when the supply is switched off. Also called a freewheeling or snubber diode.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 228" role="img" aria-label="A relay coil, drawn as an inductor L with resistance R, between a 12 volt rail and a switch to 0 volts. A diode is connected across the coil and resistor, pointing from the switch side up to the 12 volt rail. A dashed arrow shows the current circulating round the coil and the diode after the switch opens."><path class="ln" d="M50 34L260 34"/><text class="tl" x="44" y="38" text-anchor="end">+12 V</text><path class="ln" d="M120 34L120 47"/><path class="ln" d="M120 87L120 100"/><path class="ln" d="M120 47A5 5 0 0 0 120 57A5 5 0 0 0 120 67A5 5 0 0 0 120 77A5 5 0 0 0 120 87"/><path class="ln" d="M120 100L120 110"/><path class="ln" d="M120 142L120 152"/><rect class="fp s-ink sw1" x="113.5" y="110" width="13" height="32"/><path class="ln" d="M120 152L120 164"/><path class="ln" d="M120 152L220 152"/><path class="ln" d="M220 152L220 101"/><path class="ln" d="M220 85L220 34"/><path class="fm s-ink sw1" d="M229 101L211 101L220 85Z"/><path class="ln thick" d="M229 85L211 85"/><circle class="fi" cx="120" cy="34" r="3"/><circle class="fi" cx="220" cy="34" r="3"/><circle class="fi" cx="120" cy="152" r="3"/><circle class="fp s-ink sw1" cx="120" cy="164" r="3.5"/><circle class="fp s-ink sw1" cx="120" cy="194" r="3.5"/><path class="ln sw2" d="M120 191L139 168"/><path class="ln" d="M120 197L120 208"/><path class="ln" d="M120 208L120 216"/><path class="ln" d="M110 216L130 216"/><path class="ln" d="M113.5 220L126.5 220"/><path class="ln" d="M117 224L123 224"/><text class="tl" x="96" y="71" text-anchor="end">L</text><text class="tl" x="104" y="130" text-anchor="end">R</text><text class="tl" x="236" y="98">diode</text><text class="tl" x="148" y="186">switch opens</text><path class="c2 sw2 dash" d="M146 52L146 134L198 134L198 56" marker-end="url(#ahs)"/><text class="tl" x="172" y="92" text-anchor="middle">i</text></svg><figcaption>The flyback diode. While the switch is closed the diode is reverse biased and does nothing. When the switch opens, the coil's current carries on round the dashed loop and dies away gently.</figcaption></figure>
:::

A diode passes current one way only, and only once the forward voltage is about 0.7 V. The curve below shows it. Find where the current starts to rise, and see that in the reverse direction almost none flows.

:::html
<div class="widget" data-w="phys-iv" data-c="diode"></div>
:::

With the diode in place, the switch never sees more than the supply plus the diode drop, here \(12 + 0.7 = 12.7\,\mathrm{V}\). The current dies away with \(\tau = L/R\), and the stored energy turns into heat in the coil and diode.

The price is time: the relay takes a little longer to release, because the current decays slowly. Where that matters, designers add a zener diode (a diode that also conducts backwards at a set voltage) in series with the flyback diode. It lets the coil develop a larger reverse voltage, which stops the current sooner while still keeping within what the transistor can stand. You will use diodes and transistors to drive coils in [Diodes, transistors and power supplies](#eng.electronics).

:::lab Try it safely
Build these circuits on a breadboard with a battery or a current-limited supply of **no more than 12 V d.c.** Never connect anything you have built to the mains. Measure the divider with and without a load, then time an RC charge with a phone stopwatch and compare it with \(5RC\). Discharge large capacitors through a resistor, not by shorting the leads.
:::

## Setting out a circuit answer

:::exam
- Redraw the circuit with every node labelled and every current arrow drawn before writing an equation.
- State the reference node, and say which method you are using.
- Keep a consistent set of units: V, mA and kΩ go together.
- For Thévenin, show the open-circuit voltage and the resistance with sources off as two separate steps.
- Finish with a check: KCL at one node, or KVL round one loop. It takes twenty seconds and finds most sign errors.
:::

:::board
Eduqas Electronics prints the formulae for capacitors in series and parallel and \(T = RC\) in its Data Booklet, but not \(V = IR\), the potential divider, or the \(0.69RC\) and \(5RC\) rules: learn those.
:::

:::eg Spot the error: a 12 V supply feeds a divider of 6.0 kΩ (top) and 3.0 kΩ (bottom). Find the current in a 4.0 kΩ load across the lower resistor.
A student wrote this answer.

Line 1: open-circuit voltage \(V_{th} = 12 \times \dfrac{3}{9} = 4.0\,\mathrm{V}\)

Line 2: sources off, so \(R_{th} = 6.0 + 3.0 = 9.0\,\mathrm{k\Omega}\)

Line 3: \(I = \dfrac{4.0}{9.0 + 4.0} = 0.31\,\mathrm{mA}\)

Line 1 is correct and earns both its marks. [M1] [A1]

**Line 2 is wrong.** With the 12 V source replaced by a wire, the top resistor runs from the output terminal to ground, **in parallel** with the bottom one. The method is wrong, so it earns [M0] [A0].

Line 3 uses a wrong \(R_{th}\), but its method is right, so it can earn the follow-through mark. [M1]

Correct working: \(R_{th} = 6.0 \parallel 3.0 = 2.0\,\mathrm{k\Omega}\)

then \(I = \dfrac{4.0}{2.0 + 4.0} = 0.67\,\mathrm{mA}\)

Check: with the load in place the lower arm is \(3 \parallel 4 = 1.71\,\mathrm{k\Omega}\), so the output is \(12 \times 1.71/7.71 = 2.67\,\mathrm{V}\), and \(2.67 \div 4.0 = 0.67\,\mathrm{mA}\).
:::

:::try Practice
Q: A 9.0 V source drives 150 Ω and 300 Ω in series. Use KVL to find the current and each p.d.
A: \(9.0 = 150I + 300I\), so \(I = 20\,\mathrm{mA}\). The p.d.s are 3.0 V and 6.0 V.
Q: A 10 V source with 2.0 Ω in series and a 4.0 V source with 2.0 Ω in series both feed node X. A 3.0 Ω resistor joins X to ground. Find the voltage of X and the current from each source.
A: \(\dfrac{V - 10}{2} + \dfrac{V - 4}{2} + \dfrac{V}{3} = 0\) gives \(8V = 42\), so \(V = 5.25\,\mathrm{V}\). The 10 V source gives \(2.375\,\mathrm{A}\); the 4 V source takes \(0.625\,\mathrm{A}\); the load carries \(1.75\,\mathrm{A}\).
Q: Solve the same circuit with loop currents: \(I_a\) clockwise round the 10 V source and the 3.0 Ω resistor, \(I_b\) clockwise round the 3.0 Ω resistor and the 4.0 V source. Compare with the node-voltage answer.
A: Loop a: \(10 - 2I_a - 3(I_a - I_b) = 0\), so \(5I_a - 3I_b = 10\). Loop b: \(-3(I_b - I_a) - 2I_b - 4 = 0\), so \(3I_a - 5I_b = 4\). Solving, \(I_a = 2.375\,\mathrm{A}\) and \(I_b = 0.625\,\mathrm{A}\). The 3.0 Ω resistor carries \(I_a - I_b = 1.75\,\mathrm{A}\), the same as before. \(I_b\) flows into the 4.0 V source, which is being charged.
Q: Find the Thévenin equivalent of a 24 V divider with 6.0 kΩ above 2.0 kΩ, seen at the junction. Then find the p.d. across a 4.5 kΩ load.
A: \(V_{th} = 24 \times \tfrac28 = 6.0\,\mathrm{V}\), \(R_{th} = 6 \parallel 2 = 1.5\,\mathrm{k\Omega}\). Load p.d. \(= 6.0 \times \dfrac{4.5}{6.0} = 4.5\,\mathrm{V}\).
Q: A node has a 4.0 Ω resistor to ground and a 12 Ω resistor to a 24 V source. A current source pushes 2.0 A into it. Use superposition to find the node voltage.
A: Current source alone (24 V shorted): \(2.0 \times (4 \parallel 12) = 2.0 \times 3 = 6.0\,\mathrm{V}\). Voltage source alone (current source broken): \(24 \times \tfrac{4}{16} = 6.0\,\mathrm{V}\). Total \(12\,\mathrm{V}\).
Q: A 5.0 V supply feeds two 47 kΩ resistors in series. A 100 kΩ load goes across one of them. Find the output and the percentage fall.
A: \(R_{th} = 23.5\,\mathrm{k\Omega}\), \(V_{th} = 2.5\,\mathrm{V}\): \(V = 2.5 \times \dfrac{100}{123.5} = 2.02\,\mathrm{V}\), a fall of 19%.
Q: A 5.0 V output drives an LED that drops 3.0 V at 10 mA. Choose the series resistor and check its power.
A: \(R = 2.0 / 0.010 = 200\,\Omega\), which is an E24 value. \(P = 2.0 \times 0.010 = 20\,\mathrm{mW}\), well inside a 0.125 W resistor.
Q: Find the capacitance of 47 µF and 33 µF in series and in parallel. How much energy does the parallel pair store at 10 V?
A: Series: \(\dfrac{47 \times 33}{80} = 19.4\,\mathrm{\mu F}\). Parallel: \(80\,\mathrm{\mu F}\). Energy \(\tfrac12 \times 80 \times 10^{-6} \times 100 = 4.0\,\mathrm{mJ}\).
Q: A 1000 µF capacitor charged to 12 V discharges through 2.2 kΩ. Find the voltage after 3.0 s and the time to reach 1.0 V.
A: \(\tau = 2.2\,\mathrm{s}\). \(v = 12e^{-3.0/2.2} = 3.07\,\mathrm{V}\). \(t = 2.2\ln 12 = 5.47\,\mathrm{s}\).
Q: The current in a 20 mH inductor rises steadily from 0 to 3.0 A in 5.0 ms. Find the voltage across it and the final energy stored.
A: \(v = 0.020 \times \dfrac{3.0}{0.0050} = 12\,\mathrm{V}\). \(E = \tfrac12 \times 0.020 \times 3.0^2 = 90\,\mathrm{mJ}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State Kirchhoff's current law and Kirchhoff's voltage law, and name the conservation law behind one of them.
A: The total current into a junction equals the total current out. [B1] Round any closed loop, the sum of the e.m.f.s equals the sum of the potential drops. [B1] The current law follows from conservation of charge, or the voltage law from conservation of energy. [B1]
Q: [4 marks] ★ A 100 Ω resistor is in series with a parallel pair of 220 Ω and 330 Ω, across 9.0 V. Calculate the supply current and the p.d. across the parallel pair.
A: \(220 \parallel 330 = 132\,\Omega\) [M1], total 232 Ω.
\(I = 9.0/232 = 38.8\,\mathrm{mA}\) [A1]
\(V = 0.03879 \times 132\) [M1] \(= 5.12\,\mathrm{V}\) [A1]
Q: [6 marks] ★★ A 15 V source connects through 1.0 kΩ to node A. A 4.0 kΩ resistor joins A to ground, and a circuit drawing a constant 3.0 mA is also connected from A to ground. (a) Find the voltage of A. (b) Find the current in each resistor. (c) Find the power delivered to the circuit at A.
H: The 3 mA circuit behaves as a current source taking current out of the node.
A: (a) \(\dfrac{V - 15}{1} + \dfrac{V}{4} + 3 = 0\) [M1] [M1], so \(V = 9.6\,\mathrm{V}\) [A1]
(b) 5.4 mA in the 1.0 kΩ and 2.4 mA in the 4.0 kΩ [B1] [B1]
(c) \(P = 9.6 \times 3.0 = 28.8\,\mathrm{mW}\) [B1]
Q: [6 marks] ★★ A sensor behaves as a Thévenin source. It gives 8.0 V across a 100 Ω load and 9.0 V across a 300 Ω load. (a) Find \(V_{th}\) and \(R_{th}\). (b) Find the greatest power it can deliver.
H: Each reading gives a current, and \(V = V_{th} - IR_{th}\) for both.
A: (a) The currents are 80 mA and 30 mA. [B1]
\(8.0 = V_{th} - 0.080R_{th}\) and \(9.0 = V_{th} - 0.030R_{th}\) [M1]
\(R_{th} = 20\,\Omega\) [A1], \(V_{th} = 9.6\,\mathrm{V}\) [A1]
(b) At \(R_L = 20\,\Omega\): \(P = \dfrac{9.6^2}{4 \times 20}\) [M1] \(= 1.15\,\mathrm{W}\) [A1]
Q: [7 marks] ★★ A lamp timer charges a 470 µF capacitor through 100 kΩ from 9.0 V, and switches the lamp when the capacitor reaches 6.0 V. (a) Find the delay. (b) Find the energy stored at that moment. (c) Choose an E24 resistor to give a delay close to 30 s.
A: (a) \(\tau = 47\,\mathrm{s}\) [B1]. \(6.0 = 9.0(1 - e^{-t/47})\) [M1], so \(t = 47\ln 3 = 51.6\,\mathrm{s}\) [A1]
(b) \(E = \tfrac12 \times 470 \times 10^{-6} \times 36 = 8.46\,\mathrm{mJ}\) [B1]
(c) \(R = \dfrac{30}{470 \times 10^{-6} \times \ln 3} = 58.1\,\mathrm{k\Omega}\) [M1] [A1]. The nearest E24 value is 56 kΩ, giving 28.9 s (62 kΩ gives 32.0 s). [A1]
Q: [8 marks] ★★★ A relay coil of resistance 180 Ω and inductance 0.36 H is switched by a transistor from a 9.0 V supply. It closes at 35 mA. (a) Find the final current and the time constant. (b) Find the time to close. (c) Explain why a flyback diode is needed, and state the greatest voltage across the transistor with it fitted. (d) Estimate how long the current takes to fall to 10 mA after switch-off, ignoring the diode's voltage.
H: For (b), \(35\) mA is 70% of the final current.
H: For (d), the current decays from its final value with the same time constant.
A: (a) \(I = 9.0/180 = 50\,\mathrm{mA}\) [B1], \(\tau = 0.36/180 = 2.0\,\mathrm{ms}\) [B1]
(b) \(0.70 = 1 - e^{-t/2.0}\) [M1], \(t = -2.0\ln 0.30 = 2.41\,\mathrm{ms}\) [A1]
(c) The current in the coil cannot change suddenly; stopping it quickly would induce a very large voltage that would damage the transistor. [B1] With the diode the transistor sees about \(9.0 + 0.7 = 9.7\,\mathrm{V}\). [B1]
(d) \(10 = 50e^{-t/2.0}\) [M1], \(t = 2.0\ln 5 = 3.22\,\mathrm{ms}\) [A1]
Q: [9 marks] ★★★ Two batteries are connected in parallel across a 5.0 Ω load. Battery 1 has e.m.f. 9.0 V and internal resistance 1.0 Ω; battery 2 has e.m.f. 7.0 V and internal resistance 0.50 Ω. (a) Find the terminal voltage and the current in each battery. (b) Find the current that flows between the batteries when the load is removed. (c) Find the Thévenin equivalent of the pair and use it to check your answer to (a).
H: Take node voltages, with each battery as a source in series with its internal resistance.
A: (a) \(\dfrac{V - 9.0}{1.0} + \dfrac{V - 7.0}{0.50} + \dfrac{V}{5.0} = 0\) [M1] [M1], so \(V = 7.19\,\mathrm{V}\) [A1]. Battery 1 supplies 1.81 A; battery 2 takes in 0.375 A (it is being charged) [A1].
(b) \(I = \dfrac{9.0 - 7.0}{1.5} = 1.33\,\mathrm{A}\) [M1] [A1]
(c) \(V_{th} = 9.0 - 1.333 \times 1.0 = 7.67\,\mathrm{V}\) [A1], \(R_{th} = 1.0 \parallel 0.50 = 0.333\,\Omega\) [A1]; \(7.667 \times \dfrac{5.0}{5.333} = 7.19\,\mathrm{V}\) [A1]
Q: [5 marks] ★★ A 1.2 kΩ resistor is connected across 24 V. (a) Find the power. (b) Suggest a suitable rating. (c) The same resistance is instead made from two 2.4 kΩ resistors in parallel. Find the power in each and comment.
A: (a) \(P = 24^2/1200\) [M1] \(= 0.48\,\mathrm{W}\) [A1]
(b) At least twice 0.48 W, so a 1 W resistor. [B1]
(c) Each has the full 24 V: \(24^2/2400 = 0.24\,\mathrm{W}\) [B1]. The heat is shared, so two 0.5 W resistors would do. [B1]
:::

:::try Stretch for A*
Q: [8 marks] ★★★ A bridge is supplied with 10 V. Its left side has two 1.0 kΩ resistors in series; its right side has a 1.0 kΩ resistor above a 1.1 kΩ sensor. A meter of resistance 10 kΩ joins the two midpoints. Find the current in the meter.
H: Remove the meter and find the Thévenin equivalent between the two midpoints.
H: With the supply shorted, each side is two resistors in parallel, and the two sides are then in series between the midpoints.
A: Left midpoint: \(10 \times \tfrac12 = 5.000\,\mathrm{V}\). Right midpoint: \(10 \times \dfrac{1.1}{2.1} = 5.238\,\mathrm{V}\) [M1], so \(V_{th} = 0.238\,\mathrm{V}\) [A1].
With the supply replaced by a wire: \(R_{th} = (1.0 \parallel 1.0) + (1.0 \parallel 1.1)\) [M1] [M1] \(= 0.500 + 0.524 = 1.02\,\mathrm{k\Omega}\) [A1]
\(I = \dfrac{0.2381}{1.024 + 10}\) [M1] \(= 21.6\,\mathrm{\mu A}\) [A1], flowing from the right midpoint to the left one. [B1]
Q: [7 marks] ★★★ A 200 µF capacitor charged to 9.0 V is connected through a resistor to an uncharged 300 µF capacitor. (a) Find the final voltage. (b) Find the energy before and after. (c) Explain where the difference goes and why it does not depend on the resistance.
H: Charge is conserved. The final voltage is the same on both.
A: (a) \(Q = 200 \times 9.0 = 1800\,\mathrm{\mu C}\) is shared over \(500\,\mathrm{\mu F}\) [M1]: \(V = 3.6\,\mathrm{V}\) [A1].
(b) Before: \(\tfrac12 \times 200 \times 10^{-6} \times 81 = 8.1\,\mathrm{mJ}\) [B1]. After: \(\tfrac12 \times 500 \times 10^{-6} \times 3.6^2 = 3.24\,\mathrm{mJ}\) [B1].
(c) 4.86 mJ becomes heat in the resistor [B1]. A smaller resistance gives a larger current for a shorter time [B1], but the total energy lost is fixed by the start and end states. [B1]
:::

:::quiz
? Two resistors are drawn end to end in a straight line, with a third branch joined to the point between them. The two are
- in series, because they are in line
- in parallel, because they share a node
+ neither in series nor in parallel
- in series when the third branch is a voltage source
> Some current can leave at the middle node, so they need not carry the same current, and only one end of each is shared, so they do not have the same p.d.

? In a node voltage equation, a current source pushes 2 mA into node A. In the sum of currents leaving A it appears as
+ −2 mA
- +2 mA
- 2 mA divided by the node's resistance
- zero, because sources are switched off
> Current entering is negative current leaving. The source current is fixed, whatever the node voltage.

? To find the Thévenin resistance, a current source in the network is replaced by
- a wire joining its two terminals
+ a break between its two terminals
- a resistor equal to the load
- a voltage source of the same size
> Zero current means an open circuit. It is the voltage source that becomes a wire, at zero volts.

? A source with R th = 1 kΩ drives a load of 4 kΩ. What fraction of V th appears across the load?
- one quarter of it
- one fifth of it
+ four fifths of it
- three quarters of it
> The fraction is R L/(R th + R L) = 4/5. One fifth is the fraction lost across R th.

? A load is matched to a source for maximum power. The efficiency is then
- 100%, because the power is greatest
- 75%, the usual value for circuits
- 25%, because power is quartered
+ 50%, with equal power in source and load
> The same current flows through equal resistances, so as much heats the source as reaches the load.

? Capacitors of 2 µF and 3 µF are in series across a supply. Which has the larger p.d.?
+ the 2 µF capacitor
- the 3 µF capacitor
- both have the same p.d.
- neither has any p.d.
> In series they hold the same charge, and V = Q/C is larger for the smaller capacitance.

? A capacitor discharges through a resistor. After one time constant the voltage is about
- 63% of its starting value
- 50% of its starting value
+ 37% of its starting value
- 1% of its starting value
> e⁻¹ = 0.37. It has lost 63%. Half is reached earlier, at 0.69 time constants.

? A flyback diode across a relay coil conducts
- all the time while the coil is energised
+ just after the coil is switched off
- only when the supply is reversed
- only when the coil first switches on
> At switch-off the coil's current has nowhere else to go, so it circulates through the diode. In normal running the diode is reverse biased.
:::

:::checklist What you can now do
- [ ] I can apply Kirchhoff's current and voltage laws with a consistent sign method.
- [ ] I can analyse a circuit by node voltages and by loop currents, including a current source.
- [ ] I can find a Thévenin equivalent and use it with different loads.
- [ ] I can use superposition with more than one source, and say why powers do not add.
- [ ] I can calculate loading errors from dividers, meters and source resistance, and use maximum power transfer correctly.
- [ ] I can combine capacitors, find their stored energy, and analyse RC charging and discharging.
- [ ] I can use \(v = L\,\mathrm di/\mathrm dt\) and \(\tau = L/R\), and explain why a coil needs a flyback diode.
- [ ] I can choose E24 resistor values, allow for tolerance and pick a power rating.
:::

## Limits of the model

- Wires are taken to have no resistance. In long cables and high-current circuits their voltage drop matters.
- Components are linear and fixed. Lamps, diodes and transistors are not, and need graphs or models.
- Real capacitors leak a little and have some series resistance; real inductors have winding resistance and saturate at high current.
- At high frequencies, wires themselves act as inductors and capacitors. The next chapter handles sinusoidal signals, and a first-year course adds transients in circuits with both \(L\) and \(C\).

:::recap
- KCL: current in equals current out at a node. KVL: rises equal drops round a loop.
- Node voltage method: at each unknown node, the sum of (V node − V other)/R is zero; source currents into the node count as negative.
- Switching a source off: voltage source becomes a wire, current source a break. Superpose voltages and currents, never powers.
- Thévenin: \(V_{th}\) is the open-circuit voltage, \(R_{th}\) the resistance with sources off; then \(V_L = V_{th}R_L/(R_{th} + R_L)\).
- Loading is small when \(R_L \gg R_{th}\). Maximum power when \(R_L = R_{th}\), at 50% efficiency.
- Capacitors add in parallel and combine by reciprocals in series; \(E = \tfrac12 CV^2\); \(\tau = RC\), half-time \(0.69RC\), done after \(5RC\).
- Inductors: \(v = L\,\mathrm di/\mathrm dt\), \(E = \tfrac12 LI^2\), \(\tau = L/R\). Current cannot jump, so fit a flyback diode to every switched coil.
- Choose the nearest suitable E24 value, check the worst case with tolerance, and rate resistors for at least twice their power.
:::

:::links
- watch: [Electrical engineering](https://www.khanacademy.org/science/electrical-engineering) · Khan Academy · videos on circuit analysis, Thévenin and capacitors
- explore: [Falstad circuit simulator](https://www.falstad.com/circuit/) · build any circuit here and watch the currents move
- explore: [Circuit construction kit: d.c.](https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc) · PhET · a virtual breadboard with meters
- practise: [Isaac Science](https://isaacscience.org/) · circuit problems with hints, from GCSE upwards
- read: [Ultimate Electronics](https://ultimateelectronicsbook.com/) · a free online book on circuit analysis with live examples

Links checked 23 December 2026.
:::

Next: [AC circuits, power and three-phase](#eng.acpower)

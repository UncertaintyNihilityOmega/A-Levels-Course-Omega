@chapter eng.mock.eduqas1
@title Mock Eduqas Electronics Component 1: Principles of Electronics
@level mock
@paper Eduqas A Level Electronics Component 1
@time 2 h 45 min
@summary A full original mock of Component 1, Principles of Electronics: eleven questions, 140 marks, with mark schemes, model diagrams and a model extended answer.

:::exam Instructions
- **140 marks** in **2 hours 45 minutes**. Answer **all eleven** questions.
- You need a calculator and the **Data Booklet**. Have the board's booklet beside you; [the exam guide lists what the Data Booklet prints](#eng.exam.electronics) and what it leaves out.
- The booklet does **not** print \(V = IR\), the power formulae, resistors in series and parallel, the potential divider, circuit diagrams or de Morgan's theorem: you need these from memory. Where a question needs a formula that you are not expected to know, the question gives it.
- Show your working. The marks for each part are in square brackets.
- Question 9(e) assesses the **quality of your extended response**: organise your answer and use the correct terms.
- Draw diagrams on your own paper. Copy any axes or map you are given.
- Pace: about 70 seconds a mark. Aim to start question 6 after about 70 minutes, 75 at the latest.

These are original questions written for this course, not past questions.
:::

:::try
Q: [8 marks] (#eng.electrical) A 12 V supply feeds a potential divider: a 30 kΩ resistor from +12 V to the output point X, and a 15 kΩ resistor from X to 0 V.

(a) Calculate the voltage at X with nothing else connected. [1]

(b) Calculate the Thévenin (output) resistance of the divider at X. [2]

(c) A load of 40 kΩ is now connected from X to 0 V. Calculate the new voltage at X. [2]

(d) Calculate the power dissipated in the 30 kΩ resistor while the load is connected. [1]

(e) Name an op-amp circuit that, placed between X and the load, keeps X at its unloaded voltage. Explain why it works. [2]
A: **(a)** \(V_X = 12 \times \dfrac{15}{30 + 15} = 4.0\,\mathrm{V}\) [B1]

**(b)** With the supply replaced by a wire, the two resistors are in parallel: \(R_{th} = \dfrac{30 \times 15}{30 + 15}\,\mathrm{k\Omega}\) [M1] \(= 10\,\mathrm{k\Omega}\) [A1]

**(c)** \(V = 4.0 \times \dfrac{40}{10 + 40}\) [M1] \(= 3.2\,\mathrm{V}\) [A1]

Also accepted: the 15 kΩ and 40 kΩ in parallel (10.9 kΩ) used in the divider.

**(d)** \(P = \dfrac{(12 - 3.2)^2}{30\,000} = 2.58\,\mathrm{mW}\) [B1] (follow through your answer to (c))

**(e)** A **voltage follower** [B1]. Its input resistance is very high, so it takes almost no current from X, and its output copies its input and supplies the load current itself. [B1]
:::

:::try
Q: [12 marks] (#eng.electronics) This question is about diodes.

(a) Explain how a depletion layer forms at a p–n junction, and why a silicon diode passes almost no current until the forward voltage is about 0.7 V. [4]

(b) A smoothed supply varies between 11 V and 16 V. It feeds the regulator below, which uses a 7.5 V zener diode. The load current varies from 0 to 24 mA, and the zener needs at least 6.0 mA to regulate. Choose the largest E24 value of R that keeps the zener regulating under all these conditions. [3]

:::html
<figure class="fig small"><svg viewBox="0 0 330 166" role="img" aria-label="Zener regulator circuit. An unregulated supply of 11 to 16 volts feeds a series resistor R. After R the output node has a 7.5 volt zener diode to 0 volts, cathode uppermost, and a load to 0 volts."><circle class="fp s-ink sw1" cx="34" cy="34" r="3"/><path class="ln" d="M37 34L84 34"/><rect class="f2 s-ink sw1" x="84" y="28" width="32" height="12"/><path class="ln" d="M116 34L286 34"/><circle class="fp s-ink sw1" cx="289" cy="34" r="3"/><path class="ln" d="M168 34L168 82"/><path class="f2 s-ink sw1" d="M161 94L175 94 168 82Z"/><path class="ln" d="M159 85L161 82 175 82 177 79"/><path class="ln" d="M168 94L168 140"/><circle class="fi" cx="168" cy="34" r="2.8"/><circle class="fi" cx="168" cy="140" r="2.8"/><path class="ln" d="M242 34L242 72"/><rect class="f2 s-ink sw1" x="228" y="72" width="28" height="40"/><path class="ln" d="M242 112L242 140"/><circle class="fi" cx="242" cy="34" r="2.8"/><circle class="fi" cx="242" cy="140" r="2.8"/><circle class="fp s-ink sw1" cx="34" cy="140" r="3"/><path class="ln" d="M37 140L286 140"/><circle class="fp s-ink sw1" cx="289" cy="140" r="3"/><text class="tl" x="100" y="20" text-anchor="middle">R</text><text class="tl" x="8" y="20">11 to 16 V</text><text class="tl" x="8" y="160">0 V</text><text class="tl" x="154" y="92" text-anchor="end">7.5 V</text><text class="tl" x="264" y="96">load</text><text class="tl" x="308" y="20" text-anchor="end">V<tspan class="ts" dy="3">OUT</tspan></text></svg><figcaption>The zener regulator of part (b).</figcaption></figure>
:::

(c) With your value of R, find the greatest power dissipated in the resistor and in the zener. Choose a suitable rating for each: resistors are made in 0.25 W, 0.5 W and 1 W, and zener diodes in 0.4 W, 1.3 W and 5 W. [4]

(d) State what happens to the output voltage if the load takes 45 mA when the supply is at 11 V. [1]
A: **(a)** Near the junction, electrons diffuse from the n side into the p side and fill holes, leaving fixed positive ions on the n side and fixed negative ions on the p side. [B1]

The region near the junction is left with no free charge carriers: the depletion layer. [B1]

The fixed charges set up an electric field, a barrier of about 0.7 V in silicon, which stops further diffusion. [B1]

A forward voltage (positive to the p side) must overcome this barrier; near 0.7 V the depletion layer becomes very thin and a large current flows. [B1]

**(b)** Worst case for staying on: lowest supply and largest load. The resistor must carry \(24 + 6.0 = 30\,\mathrm{mA}\). [M1]

\[R \le \frac{11 - 7.5}{0.030} = 117\,\Omega \quad \text{[M1]}\]

Choose **110 Ω**, the largest E24 value below this. [A1]

**(c)** Worst case for heating: highest supply. \(I = \dfrac{16 - 7.5}{110} = 77.3\,\mathrm{mA}\) [B1]

Resistor: \(P = \dfrac{8.5^2}{110} = 0.66\,\mathrm{W}\), so use the **1 W** resistor. [B1]

Zener: worst when the load is removed and it takes all 77.3 mA: \(P = 7.5 \times 0.0773 = 0.58\,\mathrm{W}\) [B1], so use the **1.3 W** zener. [B1]

Follow through your value of R. With 100 Ω the powers are 0.72 W and 0.64 W, and the ratings are the same.

**(d)** The resistor can pass only \(3.5/110 = 32\,\mathrm{mA}\), so the zener stops conducting and the output falls below 7.5 V (to about \(11 - 0.045 \times 110 = 6\,\mathrm{V}\)). [B1]
:::

:::try
Q: [14 marks] (#eng.electronics) A microcontroller output of 3.3 V, which can supply up to 20 mA, must switch a 24 V solenoid lock. The solenoid coil has a resistance of 160 Ω. The npn transistor used has a minimum current gain \(h_{FE}\) of 80, \(V_{CE(\mathrm{sat})} = 0.2\,\mathrm{V}\) and \(V_{BE} = 0.7\,\mathrm{V}\).

(a) Calculate the collector current when the transistor is saturated. [2]

(b) Choose a base resistor from the E24 series. The base current must be at least three times the smallest value that would saturate the transistor. Choose the largest E24 value that achieves this, and check your choice. [4]

(c) Copy and complete the circuit diagram by adding the two missing components. [3]

:::html
<figure class="fig small"><svg viewBox="0 0 330 214" role="img" aria-label="Incomplete circuit. A solenoid joins the 24 volt rail to the collector of an npn transistor, whose emitter is at 0 volts. There is a gap between the logic output terminal and the base, and nothing is connected across the solenoid."><path class="ln" d="M60 24L274 24"/><text class="tl" x="280" y="28">+24 V</text><path class="ln" d="M192 24L192 52"/><path class="ln sw2" d="M192 52a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9"/><path class="ln" d="M192 88L192 110"/><path class="ln" d="M164 130L180 130"/><path class="ln thick" d="M180 119L180 141"/><path class="ln" d="M180 126L192 118 192 110"/><path class="ln" d="M180 134L192 142 192 150"/><path class="ln" d="M181 134.7L190 140.7" marker-end="url(#ahs)"/><path class="ln" d="M192 150L192 190"/><path class="ln" d="M60 190L274 190"/><text class="tl" x="280" y="194">0 V</text><text class="tl" x="206" y="74">solenoid</text><circle class="fp s-ink sw1" cx="52" cy="130" r="3"/><text class="tl" x="48" y="114" text-anchor="middle">logic output</text><path class="ln" d="M55 130L78 130"/><circle class="fp s-ink sw1" cx="81" cy="130" r="3"/><path class="ln" d="M142 130L164 130"/><circle class="fp s-ink sw1" cx="139" cy="130" r="3"/></svg><figcaption>The circuit for part (c). Two components are missing.</figcaption></figure>
:::

(d) Explain why the component across the solenoid is needed. [2]

(e) A student suggests replacing the transistor with a MOSFET that has \(g_M = 0.25\,\mathrm{S}\), its gate connected straight to the 3.3 V output. Using the MOSFET formula in the Data Booklet, show that this would not work properly, and find the smallest gate voltage that would allow the full solenoid current. Neglect the on-resistance of the MOSFET. [3]
A: **(a)** \(I_C = \dfrac{24 - 0.2}{160}\) [M1] \(= 149\,\mathrm{mA}\) [A1] (also accept 150 mA from 24/160)

**(b)** Smallest base current: \(I_B = \dfrac{I_C}{h_{FE}} = \dfrac{148.75}{80} = 1.86\,\mathrm{mA}\) [M1]; three times this is 5.58 mA.

\[R_B = \frac{3.3 - 0.7}{5.58 \times 10^{-3}} = 466\,\Omega \quad \text{[M1]}\]

Choose **430 Ω**, the largest E24 value below this. [A1]

Check: \(I_B = \dfrac{2.6}{430} = 6.05\,\mathrm{mA}\), more than 5.58 mA and well within the 20 mA the output can supply. [B1]

**(c)**

:::html
<figure class="fig small"><svg viewBox="0 0 330 214" role="img" aria-label="The completed switch: a 430 ohm resistor between the logic output and the base, and a diode across the solenoid with its cathode joined to the 24 volt rail."><path class="ln" d="M60 24L274 24"/><text class="tl" x="280" y="28">+24 V</text><path class="ln" d="M192 24L192 52"/><path class="ln sw2" d="M192 52a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9"/><path class="ln" d="M192 88L192 110"/><path class="ln" d="M164 130L180 130"/><path class="ln thick" d="M180 119L180 141"/><path class="ln" d="M180 126L192 118 192 110"/><path class="ln" d="M180 134L192 142 192 150"/><path class="ln" d="M181 134.7L190 140.7" marker-end="url(#ahs)"/><path class="ln" d="M192 150L192 190"/><path class="ln" d="M60 190L274 190"/><text class="tl" x="280" y="194">0 V</text><text class="tl" x="206" y="74">solenoid</text><circle class="fp s-ink sw1" cx="52" cy="130" r="3"/><text class="tl" x="48" y="114" text-anchor="middle">logic output</text><path class="ln" d="M55 130L94 130"/><rect class="f2 s-ink sw1" x="94" y="124" width="32" height="12"/><path class="ln" d="M126 130L164 130"/><text class="tl" x="110" y="152" text-anchor="middle">430 Ω</text><path class="ln" d="M192 38L142 38 142 64"/><path class="f2 s-ink sw1" d="M135 76L149 76 142 64Z"/><path class="ln" d="M135 64L149 64"/><path class="ln" d="M142 76L142 102 192 102"/><circle class="fi" cx="192" cy="38" r="2.8"/><circle class="fi" cx="192" cy="102" r="2.8"/></svg><figcaption>Model answer to part (c): the base resistor in the gap, and the flyback diode across the solenoid, cathode to +24 V.</figcaption></figure>
:::

A resistor in series between the logic output and the base [B1]; a diode connected across the solenoid [B1], with its cathode (the bar) towards +24 V so that it is reverse biased while the solenoid is on [B1].

**(d)** When the transistor switches off, the current in the coil cannot stop at once, and the coil produces a large voltage that would destroy the transistor. [B1]

The diode gives the current a path round the coil until the stored energy is used up, holding the collector at about 24.7 V. [B1]

**(e)** \(I_D = g_M(V_{GS} - 3) = 0.25 \times (3.3 - 3) = 75\,\mathrm{mA}\) [M1]

The solenoid needs \(24/160 = 150\,\mathrm{mA}\), so the MOSFET is not fully on: the solenoid gets half its current and the MOSFET drops about 12 V and heats up. [A1]

For 150 mA: \(V_{GS} = 3 + \dfrac{0.150}{0.25} = 3.6\,\mathrm{V}\) [B1]
:::

:::try
Q: [15 marks] (#eng.digital) A ventilation fan in a workshop is controlled by four logic signals: \(O = 1\) when the room is occupied, \(T = 1\) when the temperature is high, \(H = 1\) when the humidity is high and \(D = 1\) when the door is open. The fan runs (\(F = 1\)):

- when the room is occupied and the temperature or the humidity (or both) is high;
- when the room is empty, the door is shut, and both the temperature and the humidity are high.

Otherwise the fan is off.

(a) The truth table for \(F\) has 16 rows. Write down, as values of \(O\,T\,H\,D\), every row for which \(F = 1\). [3]

(b) Copy and complete the Karnaugh map, draw loops on it and write the simplest expression for \(F\). [4]

:::html
<figure class="fig small"><svg viewBox="0 0 300 252" role="img" aria-label="Blank Karnaugh map of sixteen cells. Rows are labelled O T in the order 00, 01, 11, 10 and columns H D in the order 00, 01, 11, 10."><path class="ln thin" d="M70 56L70 232"/><path class="ln thin" d="M70 56L270 56"/><path class="ln thin" d="M120 56L120 232"/><path class="ln thin" d="M70 100L270 100"/><path class="ln thin" d="M170 56L170 232"/><path class="ln thin" d="M70 144L270 144"/><path class="ln thin" d="M220 56L220 232"/><path class="ln thin" d="M70 188L270 188"/><path class="ln thin" d="M270 56L270 232"/><path class="ln thin" d="M70 232L270 232"/><text class="tl" x="95" y="46" text-anchor="middle">00</text><text class="tl" x="58" y="83" text-anchor="end">00</text><text class="tl" x="145" y="46" text-anchor="middle">01</text><text class="tl" x="58" y="127" text-anchor="end">01</text><text class="tl" x="195" y="46" text-anchor="middle">11</text><text class="tl" x="58" y="171" text-anchor="end">11</text><text class="tl" x="245" y="46" text-anchor="middle">10</text><text class="tl" x="58" y="215" text-anchor="end">10</text><text class="tl" x="170" y="24" text-anchor="middle">HD</text><text class="tl" x="20" y="148" text-anchor="middle">OT</text></svg><figcaption>Karnaugh map to complete.</figcaption></figure>
:::

(c) Draw a circuit for \(F\) using only NAND gates, with two or three inputs. [4]

(d) The door has a switch that connects a gate input to 0 V when the door is shut and is open when the door is open. State what else must be connected to the input, and show that the signal is then \(D\). [2]

(e) Another part of the system uses \(Q = \overline{\bar A + \bar B} + A \cdot \bar B + \bar A \cdot B\). Using Boolean algebra, show that \(Q = A + B\). De Morgan's theorem is not printed in the Data Booklet. [2]
A: **(a)** Seven rows: 0110, 1010, 1011, 1100, 1101, 1110 and 1111. [B1] [B1] [B1] (all seven and no others 3 marks; one row missing or extra 2 marks; two 1 mark)

**(b)** On the map: a 1 in row 01, column 10; all four cells of row 11; columns 11 and 10 of row 10; 0 everywhere else.

:::html
<figure class="fig small"><svg viewBox="0 0 300 252" role="img" aria-label="Completed Karnaugh map. Row 01 has a 1 in column 10. Row 11 is all ones. Row 10 has ones in columns 11 and 10. Three loops: the whole of row 11; a square of four in rows 11 and 10, columns 11 and 10; a pair in column 10, rows 01 and 11."><path class="ln thin" d="M70 56L70 232"/><path class="ln thin" d="M70 56L270 56"/><path class="ln thin" d="M120 56L120 232"/><path class="ln thin" d="M70 100L270 100"/><path class="ln thin" d="M170 56L170 232"/><path class="ln thin" d="M70 144L270 144"/><path class="ln thin" d="M220 56L220 232"/><path class="ln thin" d="M70 188L270 188"/><path class="ln thin" d="M270 56L270 232"/><path class="ln thin" d="M70 232L270 232"/><text class="tl" x="95" y="46" text-anchor="middle">00</text><text class="tl" x="58" y="83" text-anchor="end">00</text><text class="tl" x="145" y="46" text-anchor="middle">01</text><text class="tl" x="58" y="127" text-anchor="end">01</text><text class="tl" x="195" y="46" text-anchor="middle">11</text><text class="tl" x="58" y="171" text-anchor="end">11</text><text class="tl" x="245" y="46" text-anchor="middle">10</text><text class="tl" x="58" y="215" text-anchor="end">10</text><text class="tl" x="170" y="24" text-anchor="middle">HD</text><text class="tl" x="20" y="148" text-anchor="middle">OT</text><text class="tl" x="95" y="83" text-anchor="middle">0</text><text class="tl" x="145" y="83" text-anchor="middle">0</text><text class="tl" x="195" y="83" text-anchor="middle">0</text><text class="tl" x="245" y="83" text-anchor="middle">0</text><text class="tl" x="95" y="127" text-anchor="middle">0</text><text class="tl" x="145" y="127" text-anchor="middle">0</text><text class="tl" x="195" y="127" text-anchor="middle">0</text><text class="tl" x="245" y="127" text-anchor="middle">1</text><text class="tl" x="95" y="171" text-anchor="middle">1</text><text class="tl" x="145" y="171" text-anchor="middle">1</text><text class="tl" x="195" y="171" text-anchor="middle">1</text><text class="tl" x="245" y="171" text-anchor="middle">1</text><text class="tl" x="95" y="215" text-anchor="middle">0</text><text class="tl" x="145" y="215" text-anchor="middle">0</text><text class="tl" x="195" y="215" text-anchor="middle">1</text><text class="tl" x="245" y="215" text-anchor="middle">1</text><rect class="c1 sw3" x="75" y="153" width="190" height="26" rx="12"/><rect class="c2 sw3 dash" x="179" y="148" width="82" height="80" rx="14"/><rect class="c3 sw3" x="234" y="106" width="22" height="76" rx="10"/></svg><figcaption>Model answer: the loop along row 11 is O·T, the square of four is O·H, and the upright pair in column 10 is T·H·(not D).</figcaption></figure>
:::

Map correct, with loops of four along row 11, of four in the bottom right square, and of two in column 10 (rows 01 and 11). [M1]

Row 11: \(O \cdot T\) [A1]. Square: \(O \cdot H\) [A1]. Pair: \(T \cdot H \cdot \bar D\) [A1]

\[F = O \cdot T + O \cdot H + T \cdot H \cdot \bar D\]

The pair needs no \(\bar O\): the cell with \(O = 1\) is shared with the loops of four.

**(c)** By de Morgan:

\[F = \overline{\overline{O \cdot T} \cdot \overline{O \cdot H} \cdot \overline{T \cdot H \cdot \bar D}}\]

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="NAND gate circuit with inputs O, T, H and D. O and T feed a two-input NAND. O and H feed a second two-input NAND. D passes through a NAND wired as an inverter and, with T and H, feeds a three-input NAND. The three NAND outputs feed a final three-input NAND whose output is F."><circle class="fp s-ink sw1" cx="22" cy="26" r="3"/><text class="tl" x="22" y="16" text-anchor="middle">O</text><circle class="fp s-ink sw1" cx="44" cy="26" r="3"/><text class="tl" x="44" y="16" text-anchor="middle">T</text><circle class="fp s-ink sw1" cx="66" cy="26" r="3"/><text class="tl" x="66" y="16" text-anchor="middle">H</text><circle class="fp s-ink sw1" cx="88" cy="26" r="3"/><text class="tl" x="88" y="16" text-anchor="middle">D</text><path class="ln" d="M22 29L22 118 170 118"/><path class="ln" d="M22 63L170 63"/><circle class="fi" cx="22" cy="63" r="2.8"/><path class="ln" d="M44 29L44 181 170 181"/><path class="ln" d="M44 77L170 77"/><circle class="fi" cx="44" cy="77" r="2.8"/><path class="ln" d="M66 29L66 195 170 195"/><path class="ln" d="M66 132L170 132"/><circle class="fi" cx="66" cy="132" r="2.8"/><path class="ln" d="M88 29L88 209 98 209"/><path class="ln" d="M105 203L98 203 98 215 105 215"/><circle class="fi" cx="98" cy="209" r="2.8"/><path class="f2 s-ink sw1" d="M105 197h12a12 12 0 0 1 0 24h-12Z"/><circle class="fp s-ink sw1" cx="132.5" cy="209" r="3.5"/><path class="ln" d="M136 209L170 209"/><path class="f2 s-ink sw1" d="M170 56h14a14 14 0 0 1 0 28h-14Z"/><circle class="fp s-ink sw1" cx="201.5" cy="70" r="3.5"/><path class="f2 s-ink sw1" d="M170 111h14a14 14 0 0 1 0 28h-14Z"/><circle class="fp s-ink sw1" cx="201.5" cy="125" r="3.5"/><path class="f2 s-ink sw1" d="M170 174h21a21 21 0 0 1 0 42h-21Z"/><circle class="fp s-ink sw1" cx="215.5" cy="195" r="3.5"/><path class="f2 s-ink sw1" d="M262 111h21a21 21 0 0 1 0 42h-21Z"/><circle class="fp s-ink sw1" cx="307.5" cy="132" r="3.5"/><path class="ln" d="M205 70L246 70 246 118 262 118"/><path class="ln" d="M205 125L234 125 234 132 262 132"/><path class="ln" d="M219 195L246 195 246 146 262 146"/><path class="ln" d="M311 132L320 132"/><circle class="fp s-ink sw1" cx="323" cy="132" r="3"/><text class="tl" x="323" y="120" text-anchor="middle">F</text></svg><figcaption>Model answer to part (c). The small gate with its inputs joined inverts D.</figcaption></figure>
:::

Correct NAND-NAND form [M1]; \(\bar D\) made with a NAND whose inputs are joined [A1]; the three first-level NAND gates with correct inputs [A1]; a three-input NAND combining them [A1]. Any other circuit made only of NAND gates earns all four marks if it gives the seven rows of part (a).

**(d)** A **pull-up resistor** from the input to the positive supply. [B1]

Door shut: the switch holds the input at 0 V, \(D = 0\). Door open: no current flows in the resistor, so the input is high, \(D = 1\). [B1]

**(e)** \(\overline{\bar A + \bar B} = A \cdot B\) by de Morgan. [M1]

\(Q = A \cdot B + A \cdot \bar B + \bar A \cdot B = A \cdot (B + \bar B) + \bar A \cdot B = A + \bar A \cdot B = A + B\) [A1]
:::

:::try
Q: [14 marks] (#eng.opamps) A vibration sensor is followed by a non-inverting amplifier that runs on ±9 V supplies. The output saturates at ±9 V. A resistor \(R_1 = 1.5\,\mathrm{k\Omega}\) connects the inverting input to 0 V, and \(R_F\) connects the output to the inverting input.

(a) The voltage gain must be at least 20. Choose the smallest E24 value of \(R_F\) that achieves this and state the gain. [3]

(b) The sensor has an output resistance of 47 kΩ. Explain why a non-inverting amplifier is better here than an inverting amplifier with an input resistor of 1.5 kΩ. [2]

(c) Copy the axes and draw the transfer characteristic of your amplifier for \(V_{IN}\) from −1.0 V to +1.0 V. Show the important values. [3]

:::html
<figure class="fig small"><svg viewBox="0 0 340 268" role="img" aria-label="Blank axes for a transfer characteristic. V in runs from minus 1.0 to plus 1.0 volts in steps of 0.2 volts, and V out from minus 12 to plus 12 volts in steps of 3 volts."><path class="gr" d="M44 26V230M72 26V230M100 26V230M128 26V230M156 26V230M184 26V230M212 26V230M240 26V230M268 26V230M296 26V230M324 26V230M44 230H324M44 204.5H324M44 179H324M44 153.5H324M44 128H324M44 102.5H324M44 77H324M44 51.5H324M44 26H324"/><text class="ts" x="38" y="234" text-anchor="end">−12</text><text class="ts" x="38" y="208.5" text-anchor="end">−9</text><text class="ts" x="38" y="183" text-anchor="end">−6</text><text class="ts" x="38" y="157.5" text-anchor="end">−3</text><text class="ts" x="38" y="132" text-anchor="end">0</text><text class="ts" x="38" y="106.5" text-anchor="end">3</text><text class="ts" x="38" y="81" text-anchor="end">6</text><text class="ts" x="38" y="55.5" text-anchor="end">9</text><text class="ts" x="38" y="30" text-anchor="end">12</text><path class="ax" d="M44 128L330 128"/><path class="ax" d="M184 230L184 22"/><text class="ts" x="44" y="248" text-anchor="middle">−1.0</text><text class="ts" x="100" y="248" text-anchor="middle">−0.6</text><text class="ts" x="156" y="248" text-anchor="middle">−0.2</text><text class="ts" x="212" y="248" text-anchor="middle">0.2</text><text class="ts" x="268" y="248" text-anchor="middle">0.6</text><text class="ts" x="324" y="248" text-anchor="middle">1.0</text><text class="tl" x="184" y="264" text-anchor="middle">V<tspan class="ts" dy="3">IN</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="4" y="14">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text></svg><figcaption>Axes for part (c).</figcaption></figure>
:::

(d) The input is now a sine wave of peak value 0.60 V. Describe the output, giving values. [2]

(e) The op-amp has a gain–bandwidth product of 1.8 MHz. Calculate the bandwidth of the amplifier. [2]

(f) The op-amp has a slew rate of 0.60 V per μs. Calculate the highest frequency at which the output can be an undistorted sine wave of peak value 8.0 V. [2]
A: **(a)** \(1 + \dfrac{R_F}{1.5} \ge 20\), so \(R_F \ge 28.5\,\mathrm{k\Omega}\) [M1]

Choose \(R_F = 30\,\mathrm{k\Omega}\) [A1], giving \(G = 1 + \dfrac{30}{1.5} = 21\) [B1]

**(b)** The non-inverting input draws almost no current, so nearly all of the sensor's voltage reaches the amplifier. [B1]

The inverting amplifier has an input resistance of only 1.5 kΩ, which would load the 47 kΩ source and lose most of the signal. [B1]

**(c)**

:::html
<figure class="fig small"><svg viewBox="0 0 340 268" role="img" aria-label="Transfer characteristic: V out stays at minus 9 volts for inputs below minus 0.43 volts, rises in a straight line through the origin, and stays at plus 9 volts for inputs above plus 0.43 volts."><path class="gr" d="M44 26V230M72 26V230M100 26V230M128 26V230M156 26V230M184 26V230M212 26V230M240 26V230M268 26V230M296 26V230M324 26V230M44 230H324M44 204.5H324M44 179H324M44 153.5H324M44 128H324M44 102.5H324M44 77H324M44 51.5H324M44 26H324"/><text class="ts" x="38" y="234" text-anchor="end">−12</text><text class="ts" x="38" y="208.5" text-anchor="end">−9</text><text class="ts" x="38" y="183" text-anchor="end">−6</text><text class="ts" x="38" y="157.5" text-anchor="end">−3</text><text class="ts" x="38" y="132" text-anchor="end">0</text><text class="ts" x="38" y="106.5" text-anchor="end">3</text><text class="ts" x="38" y="81" text-anchor="end">6</text><text class="ts" x="38" y="55.5" text-anchor="end">9</text><text class="ts" x="38" y="30" text-anchor="end">12</text><path class="ax" d="M44 128L330 128"/><path class="ax" d="M184 230L184 22"/><text class="ts" x="44" y="248" text-anchor="middle">−1.0</text><text class="ts" x="100" y="248" text-anchor="middle">−0.6</text><text class="ts" x="156" y="248" text-anchor="middle">−0.2</text><text class="ts" x="212" y="248" text-anchor="middle">0.2</text><text class="ts" x="268" y="248" text-anchor="middle">0.6</text><text class="ts" x="324" y="248" text-anchor="middle">1.0</text><text class="tl" x="184" y="264" text-anchor="middle">V<tspan class="ts" dy="3">IN</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="4" y="14">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text><path class="c1 sw3" d="M44 204.5L124 204.5 244 51.5 324 51.5"/></svg><figcaption>Model answer to part (c): slope 21 through the origin, flat at ±9 V, with the corners at ±0.43 V.</figcaption></figure>
:::

A straight line through the origin with positive slope 21 [B1]; flat at +9 V and −9 V [B1]; the corners at \(V_{IN} = \pm 9/21 = \pm 0.43\,\mathrm{V}\) [B1] (follow through your gain).

**(d)** A gain of 21 would give 12.6 V peak, more than the supplies allow, so the output is **clipped** flat at +9 V and −9 V. [B1]

It keeps the same frequency and is the right way up, following the input only while \(\lvert V_{IN}\rvert < 0.43\,\mathrm{V}\). [B1]

**(e)** \(\text{bandwidth} = \dfrac{\mathrm{GBP}}{G} = \dfrac{1.8 \times 10^6}{21}\) [M1] \(= 86\,\mathrm{kHz}\) [A1]

**(f)** \(f = \dfrac{\text{slew rate}}{2\pi V_P} = \dfrac{0.60 \times 10^6}{2\pi \times 8.0}\) [M1] \(= 11.9\,\mathrm{kHz}\) [A1]
:::

:::try
Q: [10 marks] (#eng.opamps) A cooling fan in an amplifier cabinet is switched by a comparator running on a single supply of 12 V, so its output is either 12 V or 0 V. A thermistor connects +12 V to a point S, and a 10 kΩ resistor connects S to 0 V. A reference voltage comes from a 10 kΩ resistor (to +12 V) and a 15 kΩ resistor (to 0 V).

(a) Calculate the reference voltage. [1]

(b) The thermistor is 15 kΩ at 30 °C and 4.7 kΩ at 60 °C. Calculate the voltage at S at each temperature. [2]

(c) The output must be 12 V when the cabinet is hot. State which op-amp input S is connected to, with a reason. [1]

(d) The graph shows how the voltage at S changes over a few seconds near the switching temperature. Copy the graph, then draw the output voltage on the lower axes. [3]

:::html
<figure class="fig small"><svg viewBox="0 0 340 240" role="img" aria-label="Timing diagram to complete. The upper trace, V S, starts at 5 volts, rises above the dashed 7.2 volt reference line, dips briefly below it, rises above it again to a peak of 8.4 volts and then falls to 5.5 volts. The lower axes for V out, marked 0 and 12 volts, are blank."><path class="ax" d="M44 112L324 112"/><path class="ax" d="M44 112L44 22"/><path class="ax" d="M44 204L324 204"/><path class="ax" d="M44 204L44 148"/><path class="ln-m thin dash" d="M44 60.7L324 60.7"/><path class="ln-m thin dash" d="M44 156L324 156"/><path class="c1 sw2" d="M44 102.5L72 83.5 100 64.5 114 53.1 128 68.3 142 51.2 184 37.9 212 45.5 254 75.9 296 91.1 324 93"/><text class="ts" x="38" y="106.5" text-anchor="end">5</text><text class="ts" x="38" y="49.5" text-anchor="end">8</text><text class="tl" x="324" y="54.7" text-anchor="end">7.2 V</text><text class="tl" x="4" y="14">V<tspan class="ts" dy="3">S</tspan><tspan dy="-3"> / V</tspan></text><text class="ts" x="38" y="208" text-anchor="end">0</text><text class="ts" x="38" y="160" text-anchor="end">12</text><text class="tl" x="4" y="138">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="184" y="232" text-anchor="middle">time</text><path class="ln thin" d="M204 228L250 228" marker-end="url(#ahs)"/></svg><figcaption>The input to the comparator, and empty axes for part (d).</figcaption></figure>
:::

(e) Describe the problem this output would cause, and state how the circuit could be changed to prevent it. [2]

(f) An indicator LED with a forward voltage of 2.2 V is connected from the comparator output to 0 V through a resistor. Its current must not exceed 10 mA. Choose the smallest suitable E24 resistor. [1]
A: **(a)** \(V_{ref} = 12 \times \dfrac{15}{25} = 7.2\,\mathrm{V}\) [B1]

**(b)** 30 °C: \(12 \times \dfrac{10}{25} = 4.8\,\mathrm{V}\) [B1]. 60 °C: \(12 \times \dfrac{10}{14.7} = 8.2\,\mathrm{V}\) [B1]

**(c)** To the **non-inverting** input (+), with the reference on the inverting input: \(V_S\) rises as it gets hotter, and the output is high when \(V_+ > V_-\). [B1]

**(d)**

:::html
<figure class="fig small"><svg viewBox="0 0 340 240" role="img" aria-label="Timing diagram. V S rises past the 7.2 volt reference, dips below it briefly, rises above it again and later falls below it. V out is at 12 volts for a short pulse at the first crossing, at 0 volts during the dip, at 12 volts again for a long pulse, and at 0 volts after V S falls below the reference."><path class="ax" d="M44 112L324 112"/><path class="ax" d="M44 112L44 22"/><path class="ax" d="M44 204L324 204"/><path class="ax" d="M44 204L44 148"/><path class="ln-m thin dash" d="M44 60.7L324 60.7"/><path class="ln-m thin dash" d="M44 156L324 156"/><path class="c1 sw2" d="M44 102.5L72 83.5 100 64.5 114 53.1 128 68.3 142 51.2 184 37.9 212 45.5 254 75.9 296 91.1 324 93"/><text class="ts" x="38" y="106.5" text-anchor="end">5</text><text class="ts" x="38" y="49.5" text-anchor="end">8</text><text class="tl" x="324" y="54.7" text-anchor="end">7.2 V</text><text class="tl" x="4" y="14">V<tspan class="ts" dy="3">S</tspan><tspan dy="-3"> / V</tspan></text><text class="ts" x="38" y="208" text-anchor="end">0</text><text class="ts" x="38" y="160" text-anchor="end">12</text><text class="tl" x="4" y="138">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="184" y="232" text-anchor="middle">time</text><path class="ln thin" d="M204 228L250 228" marker-end="url(#ahs)"/><path class="ln-m thin dash" d="M104.7 60.7L104.7 204"/><path class="ln-m thin dash" d="M121 60.7L121 204"/><path class="ln-m thin dash" d="M134.2 60.7L134.2 204"/><path class="ln-m thin dash" d="M233 60.7L233 204"/><path class="c2 sw2" d="M44 204L104.7 204 104.7 156 121 156 121 204 134.2 204 134.2 156 233 156 233 204 324 204"/></svg><figcaption>Model answer to part (d): the output changes at each of the four crossings.</figcaption></figure>
:::

Output 0 V at the start and 12 V whenever \(V_S\) is above 7.2 V [B1]; a change at each of the four crossings, lined up with them [B1]; the short break during the dip shown, with vertical edges [B1].

**(e)** Noise makes \(V_S\) cross the reference several times, so the output switches on and off and the fan "chatters". [B1]

Add positive feedback to make a **Schmitt trigger**, whose two thresholds (hysteresis) ignore small changes. [B1]

**(f)** \(R \ge \dfrac{12 - 2.2}{0.010} = 980\,\Omega\), so choose **1.0 kΩ**. [B1]
:::

:::try
Q: [14 marks] (#eng.signals) A data logger records a sound sensor whose signal contains frequencies up to 7.0 kHz. At first the logger samples at 12 kHz with no filter.

(a) Explain what happens to a 7.0 kHz component of the signal. Give the frequency that appears in the recording. No formula for this is printed in the Data Booklet. [2]

(b) Suggest one change to the logger that would prevent this. [1]

(c) The converter has 8 bits and an input range of 0 to 3.2 V, and it gives the number of whole steps below the input. Find its resolution and its binary output for an input of 2.19 V. [3]

(d) The logger now samples at 16 kHz with 8 bits. Calculate the data rate, and the memory in megabytes needed to record for 3.0 minutes. [2]

(e) The logger replays through a 4-bit weighted-resistor digital-to-analogue converter, built as a summing amplifier. The most significant bit \(b_3\) feeds it through 20 kΩ, \(R_F = 10\,\mathrm{k\Omega}\), and a logic 1 is 5.0 V (a logic 0 is 0 V).

(i) State the resistors used for bits \(b_2\), \(b_1\) and \(b_0\). [1]

(ii) Calculate the output voltage for the input 1010. [2]

(f) A flash converter was considered instead of the converter above, which counts up in steps (a digital-ramp converter). State how many comparators an 8-bit flash converter needs, and give one advantage and one disadvantage of the flash type. [3]
A: **(a)** 7.0 kHz is above half the sampling frequency (6 kHz), so it is not sampled often enough: it **aliases**. [B1]

It appears as \(12 - 7.0 = 5.0\,\mathrm{kHz}\), indistinguishable from a real 5 kHz sound. [B1]

**(b)** A low-pass (anti-aliasing) filter before the converter, or a sampling frequency of at least 14 kHz. [B1]

**(c)** \(\text{resolution} = \dfrac{3.2}{2^8} = 12.5\,\mathrm{mV}\) [B1]

\(\dfrac{2.19}{0.0125} = 175.2\), so 175 whole steps [M1] \(= 10101111\) [A1]

**(d)** \(16\,000 \times 8 = 128\,\mathrm{kbit\,s^{-1}}\) [B1]

\(\dfrac{128\,000 \times 180}{8} = 2.88 \times 10^6\) bytes, about 2.9 MB [B1]

**(e) (i)** 40 kΩ, 80 kΩ and 160 kΩ [B1]

**(ii)** \(V_{out} = -5.0 \times 10 \times \left(\dfrac{1}{20} + \dfrac{1}{80}\right)\) [M1] \(= -3.13\,\mathrm{V}\) [A1]

**(f)** \(2^8 - 1 = 255\) comparators [B1]. Advantage: very fast, because all comparisons happen at once [B1]. Disadvantage: the large number of comparators makes it costly, large and power-hungry [B1].
:::

:::try
Q: [12 marks] (#eng.acpower) A filter in an audio circuit has a resistor \(R = 2.7\,\mathrm{k\Omega}\) in series with the signal and a capacitor \(C = 33\,\mathrm{nF}\) from the output to 0 V. The output is the voltage across \(C\). The input is a sine wave of 2.0 V rms at 5.0 kHz, and nothing is connected to the output.

(a) Calculate the reactance of the capacitor. [2]

(b) Calculate the impedance of the circuit and the current in it. [3]

(c) Calculate the rms output voltage. [1]

(d) Calculate the break frequency of the filter. [2]

(e) Copy the axes and sketch the frequency response of the filter from 100 Hz to 100 kHz. Show the gain at the break frequency and the slope at high frequencies. [3]

:::html
<figure class="fig small"><svg viewBox="0 0 340 246" role="img" aria-label="Blank axes for a frequency response. Frequency on a logarithmic scale from 100 hertz to 100 kilohertz, and gain from plus 10 to minus 40 decibels."><path class="gr" d="M46 32V202M73.7 32V202M89.9 32V202M110.3 32V202M138 32V202M165.7 32V202M181.9 32V202M202.3 32V202M230 32V202M257.7 32V202M273.9 32V202M294.3 32V202M322 32V202M46 32H322M46 100H322M46 134H322M46 168H322M46 202H322"/><text class="ts" x="40" y="36" text-anchor="end">10</text><path class="ax" d="M46 66L322 66"/><text class="ts" x="40" y="70" text-anchor="end">0</text><text class="ts" x="40" y="104" text-anchor="end">−10</text><text class="ts" x="40" y="138" text-anchor="end">−20</text><text class="ts" x="40" y="172" text-anchor="end">−30</text><text class="ts" x="40" y="206" text-anchor="end">−40</text><text class="ts" x="46" y="220" text-anchor="middle">100 Hz</text><text class="ts" x="138" y="220" text-anchor="middle">1 kHz</text><text class="ts" x="230" y="220" text-anchor="middle">10 kHz</text><text class="ts" x="316" y="220" text-anchor="middle">100 kHz</text><text class="tl" x="184" y="238" text-anchor="middle">frequency (log scale)</text><text class="tl" x="4" y="14">gain / dB</text></svg><figcaption>Axes for part (e).</figcaption></figure>
:::

(f) State how the break frequency changes if \(C\) is replaced by a capacitor of twice the value. [1]
A: **(a)** \(X_C = \dfrac{1}{2\pi fC} = \dfrac{1}{2\pi \times 5000 \times 33 \times 10^{-9}}\) [M1] \(= 965\,\Omega\) [A1]

**(b)** \(Z = \sqrt{R^2 + X_C^2} = \sqrt{2700^2 + 965^2}\) [M1] \(= 2.87\,\mathrm{k\Omega}\) [A1]

\(I = \dfrac{2.0}{2867} = 0.698\,\mathrm{mA}\) [A1] (0.70 mA is accepted)

**(c)** \(V_{out} = IX_C = 0.698 \times 0.965 = 0.67\,\mathrm{V}\) [B1]

**(d)** \(f_b = \dfrac{1}{2\pi RC} = \dfrac{1}{2\pi \times 2700 \times 33 \times 10^{-9}}\) [M1] \(= 1.79\,\mathrm{kHz}\) [A1]

**(e)**

:::html
<figure class="fig small"><svg viewBox="0 0 340 246" role="img" aria-label="Frequency response. The gain is close to 0 decibels below the break frequency of 1.8 kilohertz, is 3 decibels down there, and then falls by 20 decibels for each tenfold rise in frequency."><path class="gr" d="M46 32V202M73.7 32V202M89.9 32V202M110.3 32V202M138 32V202M165.7 32V202M181.9 32V202M202.3 32V202M230 32V202M257.7 32V202M273.9 32V202M294.3 32V202M322 32V202M46 32H322M46 100H322M46 134H322M46 168H322M46 202H322"/><text class="ts" x="40" y="36" text-anchor="end">10</text><path class="ax" d="M46 66L322 66"/><text class="ts" x="40" y="70" text-anchor="end">0</text><text class="ts" x="40" y="104" text-anchor="end">−10</text><text class="ts" x="40" y="138" text-anchor="end">−20</text><text class="ts" x="40" y="172" text-anchor="end">−30</text><text class="ts" x="40" y="206" text-anchor="end">−40</text><text class="ts" x="46" y="220" text-anchor="middle">100 Hz</text><text class="ts" x="138" y="220" text-anchor="middle">1 kHz</text><text class="ts" x="230" y="220" text-anchor="middle">10 kHz</text><text class="ts" x="316" y="220" text-anchor="middle">100 kHz</text><text class="tl" x="184" y="238" text-anchor="middle">frequency (log scale)</text><text class="tl" x="4" y="14">gain / dB</text><path class="ln-m thin dash" d="M46 66L161.2 66 322 184.9"/><path class="c1 sw3" d="M46 66L57.5 66.1 69 66.1 80.5 66.3 92 66.5 103.5 66.8 115 67.4 126.5 68.4 138 70 149.5 72.5 161 76.2 172.5 81 184 87 195.5 93.8 207 101.3 218.5 109.2 230 117.3 241.5 125.6 253 134 264.5 142.5 276 150.9 287.5 159.4 299 167.9 310.5 176.4 322 184.9"/><circle class="fi" cx="161.2" cy="76.2" r="3.5"/><path class="ln-m thin dash" d="M161.2 82.2L161.2 202"/><text class="tl halo" x="153.2" y="123.8" text-anchor="end">1.8 kHz</text><text class="tl halo" x="153.2" y="90.4" text-anchor="end">−3 dB</text></svg><figcaption>Model answer to part (e): flat at 0 dB, 3 dB down at 1.8 kHz, then 20 dB down per decade. The dashed lines are the two straight-line guides.</figcaption></figure>
:::

Flat at 0 dB at low frequencies [B1]; 3 dB down at 1.8 kHz [B1]; above it a fall of 20 dB per decade (about 6 dB per octave) [B1].

**(f)** It halves, to about 890 Hz. [B1]
:::

:::try
Q: [14 marks] (#eng.signals) A weather station on a hill is linked to a village by a cable 9.0 km long, which loses 3.0 dB per kilometre.

(a) The station sends a signal of power 20 mW. Calculate the power that reaches the village. [2]

(b) The noise power at the village end is 0.050 μW. Calculate the signal-to-noise ratio there in decibels. [2]

(c) An amplifier at the village end restores the signal to 20 mW. State the signal-to-noise ratio at its output, ignoring any noise the amplifier adds, and give a reason. [1]

(d) The cable is to carry six speech signals, each 3.4 kHz wide.

(i) Calculate the total bandwidth needed with frequency-division multiplexing and guard bands of 0.60 kHz between neighbouring channels. [1]

(ii) With time-division multiplexing instead, each signal is sampled at 8.0 kHz with 8 bits. Calculate the bit rate, and use the maximum data rate formula in the Data Booklet to find the smallest bandwidth that can carry it. [2]

(e) Compare sending speech along the cable as an analogue signal, with amplifiers, and as a digital signal, with regenerators. In your answer, describe how the speech is turned into digital form and recovered at the far end. [6] (quality of extended response)
A: **(a)** Loss \(= 9.0 \times 3.0 = 27\,\mathrm{dB}\). \(P = 20 \times 10^{-27/10}\,\mathrm{mW}\) [M1] \(= 0.0399\,\mathrm{mW} = 39.9\,\mathrm{\mu W}\) [A1]

**(b)** \(\mathrm{SNR} = 10\log_{10}\dfrac{39.9}{0.050}\) [M1] \(= 29.0\,\mathrm{dB}\) [A1]

**(c)** Still 29 dB: the amplifier multiplies the noise by the same factor as the signal. [B1]

**(d) (i)** \(6 \times 3.4 + 5 \times 0.60 = 23.4\,\mathrm{kHz}\) [B1]

**(ii)** \(6 \times 8000 \times 8 = 384\,\mathrm{kbit\,s^{-1}}\) [B1]; bandwidth \(= \dfrac{\text{data rate}}{2} = 192\,\mathrm{kHz}\) [B1]

**(e)** Marked in levels, up to 6 marks. [B6] Judge the whole answer and choose a level, then a mark in it.

| Level | Marks | What the answer is like |
|---|---|---|
| 3 | 5–6 | a clear, ordered comparison and the full chain from microphone to loudspeaker, with correct terms and a reasoned conclusion |
| 2 | 3–4 | most of the comparison and several stages; some gaps or loose terms |
| 1 | 1–2 | a few separate facts, little order |
| 0 | 0 | nothing creditable |

Points that can count: an analogue amplifier boosts noise with the signal and adds its own, so noise builds up along the line; a regenerator decides whether each pulse is 0 or 1 and sends a clean new pulse, so noise does not build up unless it is large enough to flip a bit; an anti-aliasing low-pass filter; sampling at least twice the highest frequency (8 kHz for 3.4 kHz); quantising and coding each sample in binary (pulse-code modulation); sending bits serially, with TDM for several signals; a digital-to-analogue converter and a low-pass filter at the far end; the cost: more bandwidth, more electronics and quantisation noise.

**Model answer.** With an analogue link, the voltage copies the speech. Over 9 km it weakens, so repeaters amplify it, but an amplifier cannot tell signal from noise: it boosts both and adds some noise of its own, so the quality gets worse at every stage.

For a digital link, a low-pass filter first removes frequencies above 3.4 kHz. The signal is sampled at 8 kHz, at least twice the highest frequency, so that no aliasing occurs. Each sample is quantised to the nearest of 256 levels and written as 8 bits, and the bits are sent in turn, several calls sharing the cable by time slots.

A regenerator only has to decide whether each pulse is a 0 or a 1, and then sends a clean pulse, so noise is removed rather than passed on. At the village, the bits drive a digital-to-analogue converter, and a low-pass filter smooths its steps back into speech.

The digital link needs a wider bandwidth and more electronics, and quantising adds a small error, but over a long cable its quality is far better, so it is the better choice.:::

:::

:::try
Q: [13 marks] (#eng.signals) An amplitude-modulated transmitter has a carrier of 900 kHz. When a 4.0 kHz tone is sent, the amplitude of the envelope varies between a greatest value of 8.0 V and a least value of 2.0 V.

(a) Calculate the depth of modulation. [2]

(b) Draw the spectrum of the signal, with the frequency and amplitude of each line. [3]

(c) State the bandwidth of the signal. [1]

(d) A receiver selects this station with a parallel tuned circuit: a coil of 220 μH with resistance 12 Ω, in parallel with a capacitor.

(i) Calculate the capacitance that makes it resonate at 900 kHz. [2]

(ii) Calculate its Q-factor and bandwidth. [2]

(iii) Comment on whether the circuit passes the whole signal. [1]

(e) An FM station has a peak frequency deviation of 40 kHz and sends audio up to 10 kHz.

(i) Calculate the bandwidth it needs. [1]

(ii) State one advantage of frequency modulation over amplitude modulation. [1]
A: **(a)** \(m = \dfrac{8.0 - 2.0}{8.0 + 2.0} \times 100\%\) [M1] \(= 60\%\) [A1]

**(b)** Carrier amplitude \(= \dfrac{8.0 + 2.0}{2} = 5.0\,\mathrm{V}\); side amplitude \(= \dfrac{m \times 5.0}{2} = 1.5\,\mathrm{V}\).

:::html
<figure class="fig small"><svg viewBox="0 0 330 188" role="img" aria-label="Spectrum of the amplitude modulated signal: a line of amplitude 5.0 volts at 900 kilohertz, with lines of amplitude 1.5 volts at 896 and 904 kilohertz."><path class="ax" d="M30 150L312 150"/><path class="ax" d="M30 150L30 24"/><path class="c1 sw4" d="M62 150L62 117"/><text class="tl" x="62" y="109" text-anchor="middle">1.5 V</text><text class="ts" x="62" y="166" text-anchor="middle">896</text><path class="c1 sw4" d="M166 150L166 40"/><text class="tl" x="166" y="32" text-anchor="middle">5.0 V</text><text class="ts" x="166" y="166" text-anchor="middle">900</text><path class="c1 sw4" d="M270 150L270 117"/><text class="tl" x="270" y="109" text-anchor="middle">1.5 V</text><text class="ts" x="270" y="166" text-anchor="middle">904</text><text class="tl" x="4" y="14">amplitude</text><text class="tl" x="170" y="184" text-anchor="middle">frequency / kHz</text></svg><figcaption>Model answer to part (b): a carrier with one side frequency 4 kHz each side of it.</figcaption></figure>
:::

Lines at 896, 900 and 904 kHz [B1]; carrier amplitude 5.0 V [B1]; each side line 1.5 V [B1].

**(c)** \(2 \times 4.0 = 8.0\,\mathrm{kHz}\) [B1]

**(d) (i)** \(C = \dfrac{1}{4\pi^2 f_0^2 L} = \dfrac{1}{4\pi^2 \times (900 \times 10^3)^2 \times 220 \times 10^{-6}}\) [M1] \(= 142\,\mathrm{pF}\) [A1]

**(ii)** \(Q = \dfrac{2\pi f_0 L}{r_L} = \dfrac{2\pi \times 900 \times 10^3 \times 220 \times 10^{-6}}{12} = 104\) [B1]

Bandwidth \(= \dfrac{f_0}{Q} = 8.7\,\mathrm{kHz}\) [B1]

**(iii)** Yes, just: its bandwidth of 8.7 kHz is a little wider than 8.0 kHz, although the side frequencies are near the edges, so they are reduced by almost 3 dB. [B1]

**(e) (i)** \(2(\Delta f_c + f_i) = 2 \times (40 + 10) = 100\,\mathrm{kHz}\) [B1]

**(ii)** It suffers much less from noise, because noise changes mainly the amplitude, which an FM receiver clips off. [B1]
:::

:::try
Q: [14 marks] (#eng.sensors) A press measures its load with a strain gauge of resistance 1000 Ω and gauge factor \(GF = 2.1\). The gauge is one arm of a Wheatstone bridge on a 6.0 V supply; the other three arms are 1000 Ω resistors. The change of resistance follows \(\Delta R/R = GF \times \varepsilon\), where \(\varepsilon\) is the strain, and the bridge output is approximately \(V_s\,GF\,\varepsilon/4\). Neither formula is printed in the Data Booklet.

(a) Calculate the change of resistance of the gauge at a strain of \(600 \times 10^{-6}\). [2]

(b) Calculate the bridge output voltage at this strain. [2]

(c) The bridge output goes to an instrumentation amplifier with gain \(G = \left(1 + \dfrac{2R}{R_G}\right)\dfrac{R_3}{R_2}\) (not printed in the Data Booklet), where \(R = 47\,\mathrm{k\Omega}\) and \(R_2 = R_3 = 10\,\mathrm{k\Omega}\). The output must not exceed 5.0 V at the largest strain, \(1500 \times 10^{-6}\). Choose the E24 value of \(R_G\) that gives the largest possible gain, and check your choice. [4]

(d) Give two reasons why an instrumentation amplifier is preferred here to a single difference amplifier. [2]

(e) A second gauge, identical and not strained, can replace the resistor next to the active gauge. State why this helps. [1]

(f) A valve on the press carries a 4-bit Gray-code disc. Its sectors are numbered 0 to 15 from the zero position. The disc reads 1110, most significant bit first. Find the sector number and the range of angles it covers, and state why Gray code is used rather than binary. [3]
A: **(a)** \(\Delta R = 1000 \times 2.1 \times 600 \times 10^{-6}\) [M1] \(= 1.26\,\Omega\) [A1]

**(b)** \(V = \dfrac{6.0 \times 2.1 \times 600 \times 10^{-6}}{4}\) [M1] \(= 1.89\,\mathrm{mV}\) [A1]

**(c)** At \(1500 \times 10^{-6}\) the bridge gives 4.73 mV, so \(G \le \dfrac{5.0}{0.004725} = 1058\) [M1]

\(1 + \dfrac{94}{R_G} \le 1058\), with \(R_G\) in kΩ, so \(R_G \ge 0.0889\,\mathrm{k\Omega} = 88.9\,\Omega\) [M1]

Choose **91 Ω** [A1]

Check: \(G = 1 + \dfrac{94\,000}{91} = 1034\), and \(1034 \times 4.725\,\mathrm{mV} = 4.89\,\mathrm{V}\), under 5.0 V. [B1]

**(d)** Any two: its inputs have a very high resistance, so it does not load the bridge; it rejects the large voltage common to both bridge outputs (about 3 V) and any interference on both leads; its gain is large and set by one resistor without unbalancing the circuit. [B1] [B1]

**(e)** Both gauges change equally with temperature, so the temperature effect cancels and only the strain gives an output. [B1]

**(f)** Gray 1110 is binary 1011: **sector 11** [B1]. Each sector is \(360/16 = 22.5^\circ\), so sector 11 covers 247.5° to 270° [B1].

In Gray code only one bit changes between neighbouring sectors, so the disc cannot give a wildly wrong reading at a boundary. [B1]
:::

Next: [Mock Eduqas Electronics Component 2: Application of Electronics](#eng.mock.eduqas2)

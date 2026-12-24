@chapter eng.mock.eduqas2
@title Mock Eduqas Electronics Component 2: Application of Electronics
@level mock
@paper Eduqas A Level Electronics Component 2
@time 2 h 45 min
@summary A full original mock of Component 2, Application of Electronics: eleven questions, 140 marks, with mark schemes, model diagrams and a model extended answer.

:::exam Instructions
- **140 marks** in **2 hours 45 minutes**. Answer **all eleven** questions.
- You need a calculator and the **Data Booklet**. Have the board's booklet beside you; [the exam guide lists what the Data Booklet prints](#eng.exam.electronics) and what it leaves out.
- The booklet does **not** print \(V = IR\), the power formulae, series and parallel resistors, the potential divider or circuit diagrams. Where a question needs a rule that you are not expected to know, the question gives it.
- Show your working. The marks for each part are in square brackets.
- Question 8(c) assesses the **quality of your extended response**: organise your answer and use the correct terms.
- Draw diagrams on your own paper. Copy any axes or table you are given.
- Pace: about 70 seconds a mark. Aim to start question 6 after about 65 minutes, 73 at the latest.
- All circuits here run from low-voltage supplies or sealed transformers. Never work on mains wiring.

These are original questions written for this course, not past questions.
:::

:::try
Q: [9 marks] (#eng.digital) In a timing circuit, a 150 μF capacitor, initially uncharged, charges through an 82 kΩ resistor from a 5.0 V supply.

(a) Calculate the time constant of the circuit. [1]

(b) Calculate the time taken for the capacitor voltage to reach 3.2 V. [3]

(c) State the approximate time for the capacitor to become fully charged. The rule for this is not printed in the Data Booklet. [1]

(d) A separate oscillator is made from one Schmitt inverter, with a 39 kΩ resistor from its output to its input and a 22 nF capacitor from its input to 0 V. Calculate its approximate frequency. [2]

(e) Explain why the inverter in part (d) needs two different switching thresholds. [2]
A: **(a)** \(T = RC = 82 \times 10^3 \times 150 \times 10^{-6} = 12.3\,\mathrm{s}\) [B1]

**(b)** \(t = -RC\ln\left(1 - \dfrac{V_C}{V_S}\right)\) [M1]

\(t = -12.3 \times \ln\left(1 - \dfrac{3.2}{5.0}\right) = -12.3 \times \ln 0.36\) [M1]

\(t = 12.6\,\mathrm{s}\) [A1]

**(c)** About \(5RC = 62\,\mathrm{s}\) (accept 60 s to 62 s). [B1]

**(d)** \(f \approx \dfrac{1}{RC} = \dfrac{1}{39 \times 10^3 \times 22 \times 10^{-9}}\) [M1] \(= 1.2\,\mathrm{kHz}\) [A1]

**(e)** The output changes state when the capacitor voltage passes the upper threshold, and changes back only when it falls to the lower threshold, so the capacitor charges and discharges between the two. [B1]

With a single threshold the capacitor voltage would settle at it, and the output would not give a clean square wave of this frequency. [B1]
:::

:::try
Q: [13 marks] (#eng.digital) A dust extractor in a school workshop keeps running for a while after a saw is switched off. A 555 monostable sets the running time. While the extractor runs on, a second 555, wired as an astable, sounds a warning tone.

(a) The monostable uses a 220 μF capacitor. The pulse must last at least 90 s. Choose the smallest suitable E24 resistor and calculate the pulse length it gives. [3]

(b) The capacitor may differ from its marked value by ±20%. Calculate the shortest pulse that could result, and comment on your answer. [2]

(c) The astable has \(R_1 = 1.0\,\mathrm{k\Omega}\) and \(C = 100\,\mathrm{nF}\). Choose an E24 value for \(R_2\) so that the frequency is within 5% of 800 Hz. Show that your choice meets this. [4]

(d) With your value of \(R_2\), calculate the time the output is high and the time it is low in each cycle. [2]

(e) State how the two 555 circuits should be connected so that the tone sounds only while the monostable output is high, and explain how this works. [2]
A: **(a)** \(R \ge \dfrac{T}{1.1C} = \dfrac{90}{1.1 \times 220 \times 10^{-6}} = 372\,\mathrm{k\Omega}\) [M1]

Choose **390 kΩ**. [A1]

\(T = 1.1 \times 390 \times 10^3 \times 220 \times 10^{-6} = 94.4\,\mathrm{s}\) [B1] (follow through your resistor)

**(b)** \(0.80 \times 94.4 = 75.5\,\mathrm{s}\) [B1]

This is less than 90 s, so a capacitor at the bottom of its range would fail the requirement: use a larger resistor (470 kΩ gives 91 s even then), a preset to adjust the time, or a counter driven by an oscillator. [B1]

**(c)** \(R_1 + 2R_2 = \dfrac{1.44}{fC} = \dfrac{1.44}{800 \times 100 \times 10^{-9}} = 18.0\,\mathrm{k\Omega}\) [M1]

\(R_2 = \dfrac{18.0 - 1.0}{2} = 8.5\,\mathrm{k\Omega}\) [M1]

Choose **8.2 kΩ**. [A1]

\(f = \dfrac{1.44}{(1000 + 2 \times 8200) \times 100 \times 10^{-9}} = 828\,\mathrm{Hz}\), which is 3.4% above 800 Hz, inside the limit. [B1] (9.1 kΩ gives 750 Hz, which is 6.3% low.)

**(d)** \(t_H = 0.7(R_1 + R_2)C = 0.7 \times 9200 \times 100 \times 10^{-9} = 0.64\,\mathrm{ms}\) [B1]

\(t_L = 0.7R_2C = 0.7 \times 8200 \times 100 \times 10^{-9} = 0.57\,\mathrm{ms}\) [B1]

**(e)** Join the output (pin 3) of the monostable to the **reset** input (pin 4) of the astable. [B1]

While the monostable output is low, reset holds the astable output low, so there is no tone; while it is high, the astable is free to oscillate. [B1]
:::

:::try
Q: [12 marks] (#eng.digital) This question is about D-type flip-flops.

(a) A rising-edge D-type flip-flop has an active-low clear input, \(\overline{\mathrm{CLR}}\). Its output Q starts at 0. Copy the diagram below and complete the trace for Q. [4]

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Timing diagram to complete. A clock with six rising edges, a D input that changes between edges, and an active-low clear input with one low pulse between the fourth and fifth edges. The Q trace is blank apart from its starting level of 0."><path class="ln-m thin dash" d="M71 8L71 190"/><path class="ln-m thin dash" d="M117 8L117 190"/><path class="ln-m thin dash" d="M163 8L163 190"/><path class="ln-m thin dash" d="M209 8L209 190"/><path class="ln-m thin dash" d="M255 8L255 190"/><path class="ln-m thin dash" d="M301 8L301 190"/><path class="c2 sw2" d="M48 40L71 40 71 16 94 16 94 40 117 40 117 16 140 16 140 40 163 40 163 16 186 16 186 40 209 40 209 16 232 16 232 40 255 40 255 16 278 16 278 40 301 40 301 16 324 16 324 40 328.6 40"/><path class="c1 sw2" d="M48 88L59.5 88 59.5 64 130.8 64 130.8 88 174.5 88 174.5 64 287.2 64 287.2 88 328.6 88"/><path class="c1 sw2" d="M48 112L220.5 112 220.5 136 241.2 136 241.2 112 328.6 112"/><text class="tl" x="40" y="33" text-anchor="end">clock</text><text class="tl" x="40" y="81" text-anchor="end">D</text><text class="tl" x="40" y="129" text-anchor="end"><tspan text-decoration="overline">CLR</tspan></text><text class="tl" x="40" y="177" text-anchor="end">Q</text><path class="c3 sw3" d="M48 184L66.4 184"/><text class="tl" x="188" y="208" text-anchor="middle">time</text></svg><figcaption>The inputs for part (a). Complete Q. The dashed lines mark the rising clock edges.</figcaption></figure>
:::

(b) State how a D-type is connected so that its output is a square wave at half the frequency of a signal. [2]

(c) A signal of 100 Hz is needed from a 12.8 kHz oscillator. Calculate the number of divide-by-two stages required. [2]

(d) A 4-bit serial-in, parallel-out shift register starts at 0000. The bits 1, 1, 0, 1 arrive in that order, each entering at \(Q_0\) on a clock edge and moving towards \(Q_3\). State the contents \(Q_0Q_1Q_2Q_3\) after each of the four clock edges. [3]

(e) State one use of a serial-in, parallel-out register. [1]
A: **(a)**

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Model answer. Q starts at 0, goes high at the first rising clock edge, goes low at the third edge, goes high at the fourth, is cleared to 0 as soon as the clear input goes low, goes high at the fifth edge and low at the sixth."><path class="ln-m thin dash" d="M71 8L71 190"/><path class="ln-m thin dash" d="M117 8L117 190"/><path class="ln-m thin dash" d="M163 8L163 190"/><path class="ln-m thin dash" d="M209 8L209 190"/><path class="ln-m thin dash" d="M255 8L255 190"/><path class="ln-m thin dash" d="M301 8L301 190"/><path class="c2 sw2" d="M48 40L71 40 71 16 94 16 94 40 117 40 117 16 140 16 140 40 163 40 163 16 186 16 186 40 209 40 209 16 232 16 232 40 255 40 255 16 278 16 278 40 301 40 301 16 324 16 324 40 328.6 40"/><path class="c1 sw2" d="M48 88L59.5 88 59.5 64 130.8 64 130.8 88 174.5 88 174.5 64 287.2 64 287.2 88 328.6 88"/><path class="c1 sw2" d="M48 112L220.5 112 220.5 136 241.2 136 241.2 112 328.6 112"/><text class="tl" x="40" y="33" text-anchor="end">clock</text><text class="tl" x="40" y="81" text-anchor="end">D</text><text class="tl" x="40" y="129" text-anchor="end"><tspan text-decoration="overline">CLR</tspan></text><text class="tl" x="40" y="177" text-anchor="end">Q</text><path class="c3 sw3" d="M48 184L71 184 71 160 163 160 163 184 209 184 209 160 220.5 160 220.5 184 255 184 255 160 301 160 301 184 328.6 184"/><text class="tl" x="188" y="208" text-anchor="middle">time</text></svg><figcaption>Model answer to part (a): Q copies D at each dashed edge, and the clear acts at once.</figcaption></figure>
:::

Q goes high at the first edge and stays high at the second. [B1]

Q goes low at the third edge, not when D falls just after the second edge. [B1]

Q goes high at the fourth edge and is cleared as soon as \(\overline{\mathrm{CLR}}\) goes low, without waiting for a clock edge. [B1]

Q goes high at the fifth edge and low at the sixth. [B1]

**(b)** Join \(\overline Q\) to D [B1] and apply the signal to the clock input, taking the output from Q. [B1]

**(c)** \(\dfrac{12\,800}{100} = 128 = 2^7\) [M1], so **7** stages. [A1]

**(d)** After clock 1: 1000. After clock 2: 1100. [B1]

After clock 3: 0110. [B1]

After clock 4: 1011. [B1]

**(e)** Receiving data sent one bit at a time along a single wire and presenting it as a parallel word, for example at the receiving end of a serial link. [B1]
:::

:::try
Q: [14 marks] (#eng.digital) This question is about counters.

(a) A ripple counter has four D-type flip-flops with active-low clear inputs, \(Q_0\) being the least significant bit. It must count from 0 to 11 and then restart at 0. State the count that must be detected, and the gate and connections that do it. [3]

(b) Explain why a synchronous counter is preferred when a logic circuit reads the count. [2]

(c) A 3-bit synchronous circuit of D-types drives a set of lamps. Its outputs \(Q_2Q_1Q_0\) must go through the sequence 001, 010, 101, 110, 011 and back to 001. Each unused state must go to 001 at the next clock edge.

(i) Draw the state diagram, including the unused states. [3]

(ii) Make a next-state table and use it to find Boolean expressions for the inputs \(D_2\), \(D_1\) and \(D_0\). [5]

(iii) Explain why the unused states must be led back into the sequence. [1]
A: **(a)** The count to detect is 12, binary 1100. [B1]

\(Q_3\) and \(Q_2\) are both 1 for the first time at 12. [M1]

Feed \(Q_3\) and \(Q_2\) into a NAND gate and join its output to all four clear inputs. [A1] An AND gate followed by a NOT gate is also accepted; an AND gate alone is not, because the clear inputs are active low.

**(b)** In a ripple counter each stage changes only after the one before, so for a short time the outputs show wrong counts. [B1]

Logic reading the count could respond to these false values; in a synchronous counter all outputs change together. [B1]

**(c) (i)**

:::html
<figure class="fig small"><svg viewBox="0 0 330 276" role="img" aria-label="State diagram. A loop of five states, 001 to 010 to 101 to 110 to 011 and back to 001. The unused states 000, 100 and 111 each have a dashed arrow to 001."><path class="c1 sw2" d="M183.6 121.5L216.7 145.4" marker-end="url(#ahs)"/><path class="c1 sw2" d="M230 181.9L217.7 220.2" marker-end="url(#ahs)"/><path class="c1 sw2" d="M187 244L145 244" marker-end="url(#ahs)"/><path class="c1 sw2" d="M113 222.1L100.7 183.8" marker-end="url(#ahs)"/><path class="c1 sw2" d="M111.6 146.5L144.7 122.6" marker-end="url(#ahs)"/><path class="ln dash" d="M80.7 47.4L144.7 93.4" marker-end="url(#ahs)"/><path class="ln dash" d="M165 49L165 83" marker-end="url(#ahs)"/><path class="ln dash" d="M249.3 47.4L185.3 93.4" marker-end="url(#ahs)"/><circle class="f1 s-ink sw1" cx="165" cy="108" r="21"/><text class="tl" x="165" y="113" text-anchor="middle">001</text><circle class="f1 s-ink sw1" cx="237" cy="160" r="21"/><text class="tl" x="237" y="165" text-anchor="middle">010</text><circle class="f1 s-ink sw1" cx="210" cy="244" r="21"/><text class="tl" x="210" y="249" text-anchor="middle">101</text><circle class="f1 s-ink sw1" cx="120" cy="244" r="21"/><text class="tl" x="120" y="249" text-anchor="middle">110</text><circle class="f1 s-ink sw1" cx="93" cy="160" r="21"/><text class="tl" x="93" y="165" text-anchor="middle">011</text><circle class="fp s-ink sw1" cx="62" cy="34" r="21"/><text class="tl" x="62" y="39" text-anchor="middle">000</text><circle class="fp s-ink sw1" cx="165" cy="26" r="21"/><text class="tl" x="165" y="31" text-anchor="middle">100</text><circle class="fp s-ink sw1" cx="268" cy="34" r="21"/><text class="tl" x="268" y="39" text-anchor="middle">111</text></svg><figcaption>Model answer to part (c)(i): five states in the loop, and each unused state (dashed arrows) leading to 001.</figcaption></figure>
:::

All five states of the sequence, in a loop. [B1]

Arrows showing the direction of each step. [B1]

000, 100 and 111 each with an arrow to 001. [B1]

**(ii)**

| now \(Q_2Q_1Q_0\) | next \(D_2D_1D_0\) |
|---|---|
| 001 | 010 |
| 010 | 101 |
| 101 | 110 |
| 110 | 011 |
| 011 | 001 |
| 000, 100, 111 | 001 |

Correct table, with all eight states. [M1]

\(D_2\) is 1 only for 010 and 101: \(D_2 = \overline{Q_2}\,Q_1\overline{Q_0} + Q_2\,\overline{Q_1}\,Q_0\) [A1]

\(D_1\) is 1 for 001, 101 and 110, and 001 and 101 share \(\overline{Q_1}Q_0\). [M1]

\(D_1 = \overline{Q_1}\,Q_0 + Q_2\,Q_1\,\overline{Q_0}\) [A1]

\(D_0\) is 0 only for 001 and 101: \(D_0 = Q_1 + \overline{Q_0}\) [A1] (any correct unsimplified form earns the mark)

**(iii)** The circuit may start in any state when the power is switched on, or be knocked into one by noise, and it must not stay stuck outside the sequence. [B1]
:::

:::try
Q: [15 marks] (#eng.micro) A PIC16F88 counts bottles on a conveyor. After every six bottles it moves a packing arm.

- RB0 is connected to a stop button that gives logic 1 when pressed. It raises an interrupt on a rising edge, which is the setting after reset.
- RB1 is connected to a microswitch that gives logic 1 while a bottle is in front of it.
- RB4 drives the arm: 1 moves it.
- All other port B pins are outputs.

:::html
<figure class="fig small"><svg viewBox="0 0 330 458" role="img" aria-label="Flowchart. Start, then set up the ports and the interrupt, then set count to 6. Decision: bottle present? If no, ask again. If yes, decision: bottle gone? If no, ask again. If yes, subtract 1 from count. Decision: count equals 0? If no, go back to bottle present. If yes, move the arm, wait, move it back, and return to set count to 6."><rect class="f2 s-ink sw1" x="70" y="6" width="160" height="26" rx="13"/><text class="tl" x="150" y="23" text-anchor="middle">start</text><path class="ln" d="M150 32L150 45" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="70" y="46" width="160" height="28"/><text class="tl" x="150" y="64" text-anchor="middle">set ports, interrupt</text><path class="ln" d="M150 74L150 89" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="70" y="90" width="160" height="28"/><text class="tl" x="150" y="108" text-anchor="middle">count = 6</text><path class="ln" d="M150 118L150 143" marker-end="url(#ahs)"/><path class="f1 s-ink sw1" d="M150 144L240 172 150 200 60 172Z"/><text class="tl" x="150" y="176" text-anchor="middle">bottle present?</text><path class="ln" d="M150 200L150 219" marker-end="url(#ahs)"/><path class="f1 s-ink sw1" d="M150 220L240 248 150 276 60 248Z"/><text class="tl" x="150" y="252" text-anchor="middle">bottle gone?</text><path class="ln" d="M150 276L150 291" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="70" y="292" width="160" height="28"/><text class="tl" x="150" y="310" text-anchor="middle">count = count − 1</text><path class="ln" d="M150 320L150 335" marker-end="url(#ahs)"/><path class="f1 s-ink sw1" d="M150 336L240 364 150 392 60 364Z"/><text class="tl" x="150" y="368" text-anchor="middle">count = 0?</text><path class="ln" d="M150 392L150 413" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="70" y="414" width="160" height="38"/><text class="tl" x="150" y="429.5" text-anchor="middle">move arm, wait,</text><text class="tl" x="150" y="444.5" text-anchor="middle">move it back</text><path class="ln" d="M240 172L258 172 258 132"/><circle class="fi" cx="258" cy="132" r="2.8"/><path class="ln" d="M240 248L258 248 258 210"/><path class="ln" d="M258 210L152 210" marker-end="url(#ahs)"/><path class="ln" d="M240 364L306 364 306 132"/><path class="ln" d="M306 132L152 132" marker-end="url(#ahs)"/><path class="ln" d="M70 433L30 433 30 104"/><path class="ln" d="M30 104L68 104" marker-end="url(#ahs)"/><text class="tl" x="140" y="214" text-anchor="end">yes</text><text class="tl" x="140" y="286" text-anchor="end">yes</text><text class="tl" x="140" y="405" text-anchor="end">yes</text><text class="tl" x="248" y="189" text-anchor="middle">no</text><text class="tl" x="248" y="265" text-anchor="middle">no</text><text class="tl" x="262" y="381" text-anchor="middle">no</text></svg><figcaption>The flowchart of the bottle counter. The stop button works by interrupt, so it does not appear in it.</figcaption></figure>
:::

The program is below. The subroutine `delay` is written elsewhere.

```
        org    0x00
        goto   setup
        org    0x04
isr     bcf    PORTB, 4      ; arm off
        ______               ; (1) clear flag
        retfie
setup   bsf    STATUS, RP0
        movlw  b'________'   ; (2)
        movwf  TRISB
        bcf    STATUS, RP0
        clrf   PORTB
        bsf    INTCON, INTE
        bsf    INTCON, ____  ; (3) enable all
start   movlw  d'____'       ; (4)
        movwf  count
wait1   ______ PORTB, 1      ; (5)
        goto   wait1
wait0   btfsc  PORTB, 1
        goto   wait0
        ______ count, f      ; (6)
        goto   ______        ; (7)
        ______ PORTB, 4      ; (8)
        call   delay
        bcf    PORTB, 4
        goto   start
```

(a) Give the missing entry for each of blanks (1) to (8). [8]

(b) Explain the job of the two lines that start at the label `wait0`. [2]

(c) The microswitch contacts bounce. Suggest one remedy using components and one remedy in the program. [2]

(d) Explain why the stop button uses an interrupt and is not simply tested in the main loop. [2]

(e) Explain why a real machine's stop button must also cut the motor supply with hardware. [1]
A: **(a)** (1) `bcf INTCON, INTF` (also accept `bcf INTCON, 1`) [B1]

(2) `00000011`: RB0 and RB1 inputs, the rest outputs. [B1]

(3) `GIE` (bit 7) [B1]

(4) `6` [B1]

(5) `btfss`: skip the `goto wait1` once the bottle arrives. [B1]

(6) `decfsz` [B1]

(7) `wait1` [B1]

(8) `bsf` [B1]

**(b)** The program waits until the bottle has left the switch before it counts down. [B1]

Without it, the loop runs so fast that one bottle would be counted many times. [B1]

**(c)** Components: an RC network followed by a Schmitt trigger (if it inverts, the tests in the program must be swapped). [B1]

Program: after a change, wait about 10 to 20 ms and check the switch again before acting. [B1]

**(d)** An interrupt is acted on at once, wherever the program is, including inside `delay` or a waiting loop. [B1]

A test in the main loop would not happen while the program waits in another loop, so the arm could keep moving. [B1]

**(e)** Software can crash, hang or contain an error, and then the button would have no effect. [B1]
:::

:::try
Q: [11 marks] (#eng.micro) A PIC16F88 runs at 4 MHz. LEDs are connected to all eight pins of port B (RB0 to RB7), each lit by logic 1. The program is below. `count` and `dly` are spare registers.

```
        org    0x00
        bsf    STATUS, RP0
        clrf   TRISB         ; A
        bcf    STATUS, RP0
        movlw  d'3'
        movwf  count
        movlw  b'00000011'
        movwf  PORTB         ; B
loop    movlw  b'00000110'
        xorwf  PORTB, f      ; C
        call   delay
        decfsz count, f
        goto   loop
        bsf    PORTB, 7
stop    goto   stop

delay   movlw  d'142'
        movwf  dly
d1      decfsz dly, f
        goto   d1
        return
```

(a) Copy and complete the table, giving PORTB in binary after the delay on each pass of the loop, and the value of `count` after `decfsz`. The first row is done. [3]

| pass | PORTB | `count` |
|---|---|---|
| start (after line B) | 00000011 | 3 |
| 1 | | |
| 2 | | |
| 3 | | |

(b) State the final value of PORTB and name the LEDs that are then lit. [2]

(c) Explain what the line marked C does to PORTB. [2]

(d) An instruction takes one instruction cycle of 1 μs, except that `goto`, `call`, `return` and a skip take two. The Data Booklet gives no formula for delay times. Calculate the time taken by one call of `delay`, including the `call`. [2]

(e) Explain why the LEDs would not be seen to change, and suggest how to change the program so that they can. [2]
A: **(a)** Pass 1: 00000101, count 2. [B1]

Pass 2: 00000011, count 1. [B1]

Pass 3: 00000101, count 0 (so the `goto` is skipped). [B1]

**(b)** PORTB = 10000101. [B1]

The LEDs on RB7, RB2 and RB0 are lit. [B1]

**(c)** It exclusive-ORs W with PORTB and stores the result back in PORTB. [B1]

Bits 1 and 2, where W has a 1, are flipped; the other six bits are unchanged. [B1]

**(d)** `call` 2, `movlw` 1, `movwf` 1, then 141 passes of 3 cycles and a last `decfsz` of 2, then `return` 2: \(2 + 1 + 1 + 141 \times 3 + 2 + 2 = 431\) cycles [M1] \(= 431\,\mathrm{\mu s}\) [A1]

**(e)** The changes are less than half a millisecond apart, far too fast for the eye to follow: the LEDs that alternate just look dim. [B1]

Make the delay much longer, for example by putting the delay loop inside an outer loop, or use a timer. [B1]
:::

:::try
Q: [15 marks] (#eng.electronics) A bench supply takes its input from a sealed transformer whose secondary is 16 V rms, 50 Hz. A bridge rectifier and a smoothing capacitor give the smoothed supply. The load takes up to 0.25 A.

(a) Calculate the peak value of the rectified voltage, allowing for the diode drops. [2]

(b) Choose the smallest smoothing capacitor, from multiples of the E24 values, that keeps the ripple no more than 1.5 V at full load, and choose a voltage rating from 16 V, 25 V and 35 V. [4]

(c) Calculate the lowest value of the smoothed voltage at full load. [1]

(d) The regulator below uses a 6.2 V zener diode. The output must be 15.0 V to within 0.2 V. Choose an E24 value for \(R_F\). [3]

:::html
<figure class="fig small"><svg viewBox="0 0 340 222" role="img" aria-label="Series regulator. The smoothed input feeds the collector of an npn transistor and, through a resistor R, a 6.2 volt zener diode. The zener voltage goes to the plus input of an op-amp. The op-amp output drives the transistor base. The emitter is the output. A resistor R F joins the output to the minus input, and a 9.1 kilohm resistor R 1 joins the minus input to 0 volts. The load is from the output to 0 volts."><path class="ln" d="M20 24L212 24 212 60"/><path class="ln" d="M60 24L60 30"/><rect class="f2 s-ink sw1" x="54" y="30" width="12" height="32"/><path class="ln" d="M60 62L60 134"/><circle class="fi" cx="60" cy="24" r="2.8"/><circle class="fi" cx="60" cy="68" r="2.8"/><path class="ln" d="M60 68L124 68"/><path class="f2 s-ink sw1" d="M53 146L67 146 60 134Z"/><path class="ln" d="M51 137L53 134 67 134 69 131"/><path class="ln" d="M60 146L60 200"/><path class="f1 s-ink sw1" d="M124 56L174 80 124 104Z"/><text class="tl" x="133" y="72" text-anchor="middle">+</text><text class="tl" x="133" y="96" text-anchor="middle">−</text><path class="ln" d="M174 80L184 80"/><path class="ln" d="M184 80L200 80"/><path class="ln thick" d="M200 69L200 91"/><path class="ln" d="M200 76L212 68 212 60"/><path class="ln" d="M200 84L212 92 212 100"/><path class="ln" d="M201 84.7L210 90.7" marker-end="url(#ahs)"/><path class="ln" d="M212 100L212 130 302 130"/><circle class="fp s-ink sw1" cx="305" cy="130" r="3"/><circle class="fi" cx="212" cy="130" r="2.8"/><circle class="fi" cx="270" cy="130" r="2.8"/><path class="ln" d="M212 130L186 130"/><rect class="f2 s-ink sw1" x="154" y="124" width="32" height="12"/><path class="ln" d="M154 130L104 130"/><circle class="fi" cx="104" cy="130" r="2.8"/><path class="ln" d="M124 92L104 92 104 144"/><rect class="f2 s-ink sw1" x="98" y="144" width="12" height="32"/><path class="ln" d="M104 176L104 200"/><path class="ln" d="M270 130L270 149"/><rect class="f2 s-ink sw1" x="264" y="149" width="12" height="32"/><path class="ln" d="M270 181L270 200"/><path class="ln" d="M20 200L302 200"/><circle class="fp s-ink sw1" cx="305" cy="200" r="3"/><circle class="fi" cx="60" cy="200" r="2.8"/><circle class="fi" cx="104" cy="200" r="2.8"/><circle class="fi" cx="270" cy="200" r="2.8"/><text class="tl" x="20" y="15">smoothed input</text><text class="tl" x="48" y="50" text-anchor="end">R</text><text class="tl" x="48" y="144" text-anchor="end">6.2 V</text><text class="tl" x="170" y="154" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><text class="tl" x="116" y="174">R<tspan class="ts" dy="3">1</tspan><tspan dy="-3"> 9.1 kΩ</tspan></text><text class="tl" x="308" y="118" text-anchor="end">V<tspan class="ts" dy="3">OUT</tspan></text><text class="tl" x="282" y="169">load</text><text class="tl" x="20" y="215">0 V</text></svg><figcaption>The regulator of question 7, fed from the smoothed supply.</figcaption></figure>
:::

(e) The zener needs at least 5.0 mA at all times, and the op-amp input takes no current. Choose the largest suitable E24 value of \(R\). [2]

(f) Calculate the greatest power dissipated in the transistor at full load, taking the input at its peak value. [2]

(g) The output is measured as 15.06 V with no load and 14.97 V at full load. Calculate the load regulation as a percentage of the full-load voltage. [1]
A: **(a)** \(V_0 = 16\sqrt2 = 22.6\,\mathrm{V}\) [M1]

Two diodes conduct at a time: \(22.6 - 1.4 = 21.2\,\mathrm{V}\) [A1]

**(b)** Full-wave, so \(f_r = 100\,\mathrm{Hz}\): \(C \ge \dfrac{I}{f_rV_r} = \dfrac{0.25}{100 \times 1.5} = 1670\,\mathrm{\mu F}\) [M1]

Choose **1800 μF**. [A1]

Ripple \(= \dfrac{0.25}{100 \times 1800 \times 10^{-6}} = 1.39\,\mathrm{V}\) [B1]

Voltage rating **25 V**, above the peak of 21.2 V (35 V is also accepted, as it allows for a higher mains voltage). [B1]

**(c)** \(21.2 - 1.39 = 19.8\,\mathrm{V}\) [B1] (follow through (a) and (b))

**(d)** \(V_{OUT} = V_Z\left(1 + \dfrac{R_F}{R_1}\right)\), so \(R_F = \left(\dfrac{15.0}{6.2} - 1\right) \times 9.1\) [M1] \(= 12.9\,\mathrm{k\Omega}\) [A1]

Choose **13 kΩ**, giving \(6.2 \times \left(1 + \dfrac{13}{9.1}\right) = 15.06\,\mathrm{V}\), within 0.2 V. [B1]

**(e)** The lowest input gives the least zener current: \(R \le \dfrac{19.8 - 6.2}{0.0050} = 2.73\,\mathrm{k\Omega}\) [M1]

Choose **2.7 kΩ**. [A1]

**(f)** \(P = (V_{in} - V_{OUT})I = (21.2 - 15.06) \times 0.25\) [M1] \(= 1.54\,\mathrm{W}\) [A1] (1.55 W, using 15.0 V, is also accepted; the transistor needs a heat sink)

**(g)** \(\dfrac{15.06 - 14.97}{14.97} \times 100 = 0.60\%\) [B1]
:::

:::try
Q: [15 marks] (#eng.electronics) This question is about switching power. A lamp dimmer runs from a sealed 24 V rms, 50 Hz transformer and uses a triac.

(a) State one difference between a thyristor and a triac, and explain how a thyristor carrying a steady d.c. current can be switched off. [2]

(b) The firing circuit has a capacitor of 0.47 μF and a variable resistor \(R\), and the triac fires at the angle \(\alpha\) after each zero crossing, taken to equal the phase lag \(\varphi\).

(i) Calculate the reactance of the capacitor. [1]

(ii) Choose the E24 value of \(R\) that gives a delay angle as close as possible to 60°. [3]

(iii) With your value of \(R\), calculate the time delay after each zero crossing. [2]

(iv) The fraction of full power in a resistive lamp is \(1 - \dfrac{\alpha}{180^\circ} + \dfrac{\sin 2\alpha}{2\pi}\), with \(\alpha\) in degrees in the first term. This formula is not printed in the Data Booklet. Calculate the fraction for your value of \(R\). [1]

(c) (quality of extended response) Explain how this circuit controls the brightness of the lamp. Include what happens in each half cycle, how changing \(R\) changes the brightness, and one drawback of this method compared with a simple on-off switch. [6]
A: **(a)** A thyristor conducts in one direction only; a triac conducts in both directions. [B1]

The current must be interrupted, or reduced below the holding current, for example with a switch in series; removing the gate current has no effect. [B1]

**(b) (i)** \(X_C = \dfrac{1}{2\pi fC} = \dfrac{1}{2\pi \times 50 \times 0.47 \times 10^{-6}} = 6.77\,\mathrm{k\Omega}\) [B1]

**(ii)** \(\tan\varphi = \dfrac{R}{X_C}\), so \(R = X_C\tan 60^\circ\) [M1] \(= 6.77 \times 1.732 = 11.7\,\mathrm{k\Omega}\) [A1]

Choose **12 kΩ**, which gives 60.6° (11 kΩ gives 58.4°). [B1]

**(iii)** One cycle of 20 ms is 360°, so \(t = \dfrac{60.6}{360} \times 20\,\mathrm{ms}\) [M1] \(= 3.36\,\mathrm{ms}\) [A1]

**(iv)** \(1 - \dfrac{60.6}{180} + \dfrac{\sin 121^\circ}{2\pi} = 0.80\) [B1]

**(c)** Marked in levels, up to 6 marks. [B6] Judge the whole answer and choose a level, then a mark in it.

| Level | Marks | What the answer is like |
|---|---|---|
| 3 | 5–6 | a clear, ordered account of a half cycle and the effect of \(R\), with correct terms and a sound drawback |
| 2 | 3–4 | most of the sequence and the effect of \(R\); some gaps or loose terms |
| 1 | 1–2 | a few separate facts, little order |
| 0 | 0 | nothing creditable |

Points that can count: the supply is a sine wave that crosses zero twice each cycle; the triac is off after each zero and no current flows in the lamp; the capacitor charges through \(R\), and its voltage lags the supply; when the firing point is reached a gate pulse switches the triac on; it stays on, even without a gate pulse, until the current falls below the holding current near the next zero; it must therefore be fired again every half cycle, for current in either direction; a larger \(R\) gives a larger phase lag, so firing is later and the lamp gets less of each half cycle and is dimmer; drawbacks: the sudden switch-on causes electrical interference, so filters are needed (the triac also loses a little power).

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Voltage against angle over one cycle. The dashed sine is the supply. The solid lamp voltage is zero from 0 to 61 degrees, follows the supply from 61 to 180 degrees, is zero from 180 to 241 degrees and follows the supply from 241 to 360 degrees."><path class="ax" d="M34 82L328 82" marker-end="url(#ahs)"/><path class="ax" d="M34 148L34 14" marker-end="url(#ahs)"/><path class="ln-m thin dash" d="M34 82L41.8 72.3 49.6 62.8 57.4 54 65.2 46 73 39.1 80.8 33.5 88.6 29.4 96.4 26.9 104.2 26 112 26.9 119.8 29.4 127.6 33.5 135.4 39.1 143.2 46 151 54 158.8 62.8 166.6 72.3 174.4 82 182.2 91.7 190 101.2 197.8 110 205.6 118 213.4 124.9 221.2 130.5 229 134.6 236.8 137.1 244.6 138 252.4 137.1 260.2 134.6 268 130.5 275.8 124.9 283.6 118 291.4 110 299.2 101.2 307 91.7 314.8 82"/><path class="c1 sw2" d="M34 82L81.2 82 81.2 33.2 88.6 29.4 96.4 26.9 104.2 26 112 26.9 119.8 29.4 127.6 33.5 135.4 39.1 143.2 46 151 54 158.8 62.8 166.6 72.3 174.4 82 221.6 82 221.6 130.8 229 134.6 236.8 137.1 244.6 138 252.4 137.1 260.2 134.6 268 130.5 275.8 124.9 283.6 118 291.4 110 299.2 101.2 307 91.7 314.8 82"/><path class="ax" d="M34 160L314.8 160"/><path class="ax" d="M34 157L34 163"/><text class="ts" x="34" y="176" text-anchor="middle">0°</text><path class="ax" d="M174.4 157L174.4 163"/><text class="ts" x="174.4" y="176" text-anchor="middle">180°</text><path class="ax" d="M314.8 157L314.8 163"/><text class="ts" x="314.8" y="176" text-anchor="middle">360°</text><path class="ln thin" d="M34 144L81.2 144"/><path class="ln thin" d="M81.2 139L81.2 149"/><text class="tl" x="89.2" y="148">delay α</text><text class="tl" x="40" y="14">voltage</text><text class="tl" x="328" y="192" text-anchor="end">angle</text></svg><figcaption>The lamp voltage with the triac fired about 61° after each zero (solid), and the supply (dashed).</figcaption></figure>
:::

**Model answer.** The supply is a sine wave, so its voltage passes through zero twice in every cycle. Just after a zero the triac is off and no current flows in the lamp. Meanwhile the capacitor charges through \(R\), and its voltage lags behind the supply. When it has risen far enough, a pulse reaches the gate and the triac switches on, so the lamp gets the rest of that half cycle.

The triac stays on without any more gate current until the current falls towards zero at the end of the half cycle. It must therefore be fired again in the next half cycle, where it conducts in the opposite direction.

Increasing \(R\) increases the phase lag, so the triac fires later in every half cycle. The lamp receives a smaller part of each half cycle, its average power falls and it is dimmer.

The drawback is that the triac switches on suddenly part way through a cycle. This produces electrical interference that can disturb radios and other equipment, so a filter is needed, which a simple switch does not need.:::

:::

:::try
Q: [14 marks] (#eng.signals) A water treatment works has four sensors. Each is sampled 500 times a second by a 10-bit analogue-to-digital converter with an input range of 0 to 4.096 V. The four signals share one optical fibre by time-division multiplexing.

(a) Calculate the resolution of the converter. [1]

(b) Calculate the bit rate of the data sent along the fibre, ignoring any extra bits for synchronisation. [2]

(c) Calculate the time taken by one bit, and use the maximum data rate formula in the Data Booklet to find the smallest bandwidth that can carry the data. [2]

(d) The fibre is 6.0 km long, loses 2.4 dB per kilometre and has two connectors, each losing 0.8 dB. The transmitter sends 1.0 mW and the receiver needs at least 20 μW. Show whether the link works. [3]

(e) In a fibre with several light paths, a pulse spreads by \(\Delta t = \dfrac{Ln_1}{c}\left(\dfrac{n_1}{n_2} - 1\right)\), which is not printed in the Data Booklet. Here \(n_1 = 1.500\), \(n_2 = 1.488\), \(c = 3.00 \times 10^8\,\mathrm{m\,s^{-1}}\) and \(L\) is the length of the fibre in metres. Calculate the spread, and state whether it limits this link. [3]

(f) At the receiver, a Schmitt trigger restores the pulses. Its output becomes 5 V when the input rises above 3.0 V, and 0 V when the input falls below 2.0 V. It starts at 0 V. Copy the diagram and draw the output. [3]

:::html
<figure class="fig small"><svg viewBox="0 0 340 238" role="img" aria-label="Timing diagram to complete. A noisy input rises and falls several times between 0.6 and 4.2 volts, crossing dashed lines at 3.0 and 2.0 volts. The axes for the output, from 0 to 5 volts, are blank."><path class="ax" d="M44 118L326 118"/><path class="ax" d="M44 118L44 26"/><path class="ax" d="M44 204L326 204"/><path class="ax" d="M44 204L44 143"/><path class="ln-m thin dash" d="M44 82L326 82"/><path class="ln-m thin dash" d="M44 64L326 64"/><path class="c1 sw2" d="M44 107.2L67.5 92.8 83.9 71.2 93.3 78.4 109.8 55 123.9 73 138 49.6 161.5 42.4 175.6 76.6 189.7 58.6 217.9 94.6 232 73 246.1 103.6 264.9 53.2 279 69.4 293.1 47.8 311.9 100 326 105.4"/><text class="ts" x="38" y="122" text-anchor="end">0</text><text class="ts" x="38" y="86" text-anchor="end">2</text><text class="ts" x="38" y="68" text-anchor="end">3</text><text class="ts" x="38" y="32" text-anchor="end">5</text><text class="tl" x="4" y="14">V<tspan class="ts" dy="3">IN</tspan><tspan dy="-3"> / V</tspan></text><text class="ts" x="38" y="208" text-anchor="end">0</text><text class="ts" x="38" y="153" text-anchor="end">5</text><text class="tl" x="4" y="139">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="184" y="232" text-anchor="middle">time</text><path class="ln thin" d="M204 228L250 228" marker-end="url(#ahs)"/></svg><figcaption>The received signal, and empty axes for the output.</figcaption></figure>
:::
A: **(a)** \(\dfrac{4.096}{2^{10}} = 4.0\,\mathrm{mV}\) [B1]

**(b)** \(4 \times 500 \times 10\) [M1] \(= 20\,000\,\mathrm{bit\,s^{-1}}\) [A1]

**(c)** One bit lasts \(\dfrac{1}{20\,000} = 50\,\mathrm{\mu s}\). [B1]

Bandwidth \(= \dfrac{\text{data rate}}{2} = 10\,\mathrm{kHz}\) [B1]

**(d)** Loss \(= 6.0 \times 2.4 + 2 \times 0.8 = 16\,\mathrm{dB}\) [M1]

Power received \(= 1.0 \times 10^{-16/10}\,\mathrm{mW} = 25\,\mathrm{\mu W}\) [A1]

This is more than 20 μW, so the link works, with about 1 dB to spare. [B1]

**(e)** \(\Delta t = \dfrac{6000 \times 1.500}{3.00 \times 10^8}\left(\dfrac{1.500}{1.488} - 1\right)\) [M1] \(= 242\,\mathrm{ns}\) [A1]

This is very small compared with the 50 μs of one bit, so pulses do not run into each other: spreading does not limit this link. [B1]

**(f)**

:::html
<figure class="fig small"><svg viewBox="0 0 340 238" role="img" aria-label="Model answer. The output is 0 volts until the input first rises above 3.0 volts, then 5 volts until the input falls below 2.0 volts, then 0 volts until it next rises above 3.0 volts, then 5 volts until it falls below 2.0 volts again."><path class="ax" d="M44 118L326 118"/><path class="ax" d="M44 118L44 26"/><path class="ax" d="M44 204L326 204"/><path class="ax" d="M44 204L44 143"/><path class="ln-m thin dash" d="M44 82L326 82"/><path class="ln-m thin dash" d="M44 64L326 64"/><path class="c1 sw2" d="M44 107.2L67.5 92.8 83.9 71.2 93.3 78.4 109.8 55 123.9 73 138 49.6 161.5 42.4 175.6 76.6 189.7 58.6 217.9 94.6 232 73 246.1 103.6 264.9 53.2 279 69.4 293.1 47.8 311.9 100 326 105.4"/><text class="ts" x="38" y="122" text-anchor="end">0</text><text class="ts" x="38" y="86" text-anchor="end">2</text><text class="ts" x="38" y="68" text-anchor="end">3</text><text class="ts" x="38" y="32" text-anchor="end">5</text><text class="tl" x="4" y="14">V<tspan class="ts" dy="3">IN</tspan><tspan dy="-3"> / V</tspan></text><text class="ts" x="38" y="208" text-anchor="end">0</text><text class="ts" x="38" y="153" text-anchor="end">5</text><text class="tl" x="4" y="139">V<tspan class="ts" dy="3">OUT</tspan><tspan dy="-3"> / V</tspan></text><text class="tl" x="184" y="232" text-anchor="middle">time</text><path class="ln thin" d="M204 228L250 228" marker-end="url(#ahs)"/><path class="ln-m thin dash" d="M103.5 64L103.5 204"/><path class="ln-m thin dash" d="M208 82L208 204"/><path class="ln-m thin dash" d="M260.9 64L260.9 204"/><path class="ln-m thin dash" d="M305.4 82L305.4 204"/><path class="c2 sw2" d="M44 204L103.5 204 103.5 149 208 149 208 204 260.9 204 260.9 149 305.4 149 305.4 204 326 204"/></svg><figcaption>Model answer to part (f): one clean change at each real crossing.</figcaption></figure>
:::

The output goes high where the input first rises above 3.0 V, not at 2.0 V. [B1]

It stays high through the dips that do not fall below 2.0 V, and goes low only where the input does. [B1]

It goes high again and then low again at the next crossings, with vertical edges. [B1]
:::

:::try
Q: [13 marks] (#eng.opamps) A public-address system mixes a microphone and a music player with a summing amplifier whose feedback resistor is \(R_F = 120\,\mathrm{k\Omega}\). A microphone signal of 25 mV peak must give 1.0 V peak at the output, and a music signal of 200 mV peak must give 0.50 V peak.

(a) Draw the circuit diagram of the mixer, labelling the resistor values you choose in part (b). [2]

(b) Choose the nearest E24 values for the two input resistors. [3]

(c) With your values, calculate the greatest peak output when both signals are at their peaks at the same moment and in step. [1]

(d) The mixer output is to be cut at frequencies above about 16 kHz by adding one capacitor across \(R_F\). Choose the nearest E24 value. [2]

(e) The mixer feeds a push–pull power amplifier running from +18 V and −18 V, which drives an 8.0 Ω loudspeaker. Calculate the greatest output power. [2]

(f) Without bias, this amplifier stage would produce crossover distortion. State what causes it, and give two ways of reducing it. [3]
A: **(a)**

:::html
<figure class="fig small"><svg viewBox="0 0 330 168" role="img" aria-label="Summing amplifier. The microphone signal connects through 3.0 kilohms and the music signal through 47 kilohms to the minus input. A 120 kilohm feedback resistor joins the output to the minus input. The plus input is at 0 volts."><circle class="fp s-ink sw1" cx="56" cy="40" r="3"/><text class="tl" x="46" y="44" text-anchor="end">mic</text><path class="ln" d="M59 40L86 40"/><rect class="f2 s-ink sw1" x="86" y="34" width="32" height="12"/><path class="ln" d="M118 40L150 40"/><text class="tl" x="102" y="28" text-anchor="middle">3.0 kΩ</text><circle class="fp s-ink sw1" cx="56" cy="92" r="3"/><text class="tl" x="46" y="96" text-anchor="end">music</text><path class="ln" d="M59 92L86 92"/><rect class="f2 s-ink sw1" x="86" y="86" width="32" height="12"/><path class="ln" d="M118 92L150 92"/><text class="tl" x="102" y="80" text-anchor="middle">47 kΩ</text><path class="ln" d="M150 16L150 92"/><circle class="fi" cx="150" cy="40" r="2.8"/><circle class="fi" cx="150" cy="92" r="2.8"/><path class="ln" d="M150 92L172 92"/><path class="f1 s-ink sw1" d="M172 80L222 104 172 128Z"/><text class="tl" x="181" y="96" text-anchor="middle">−</text><text class="tl" x="181" y="120" text-anchor="middle">+</text><circle class="fi" cx="150" cy="92" r="2.8"/><path class="ln" d="M172 116L160 116 160 136"/><path class="ln" d="M160 136L160 143"/><path class="ln" d="M151 143L169 143"/><path class="ln" d="M154.5 147L165.5 147"/><path class="ln" d="M158 151L162 151"/><path class="ln" d="M150 16L184 16"/><rect class="f2 s-ink sw1" x="184" y="10" width="32" height="12"/><path class="ln" d="M216 16L250 16 250 104"/><circle class="fi" cx="250" cy="104" r="2.8"/><path class="ln" d="M222 104L288 104"/><circle class="fp s-ink sw1" cx="291" cy="104" r="3"/><text class="tl" x="200" y="38" text-anchor="middle">120 kΩ</text><text class="tl" x="291" y="93" text-anchor="middle">V<tspan class="ts" dy="3">OUT</tspan></text></svg><figcaption>Model answer to part (a): an inverting summing amplifier with a resistor for each source.</figcaption></figure>
:::

Each source through its own resistor to the inverting input, with the non-inverting input at 0 V. [B1]

\(R_F\) from the output back to the inverting input, with all resistors labelled. [B1]

**(b)** Microphone: gain \(= \dfrac{1.0}{0.025} = 40\), so \(R = \dfrac{120}{40} = 3.0\,\mathrm{k\Omega}\). [B1]

Music: gain \(= \dfrac{0.50}{0.200} = 2.5\), so \(R = \dfrac{120}{2.5} = 48\,\mathrm{k\Omega}\). [M1]

The nearest E24 value is **47 kΩ**. [A1]

**(c)** \(40 \times 0.025 + \dfrac{120}{47} \times 0.200 = 1.0 + 0.51 = 1.51\,\mathrm{V}\) [B1]

**(d)** \(C = \dfrac{1}{2\pi R_Ff_b} = \dfrac{1}{2\pi \times 120\,000 \times 16\,000} = 83\,\mathrm{pF}\) [M1], so choose **82 pF**. [A1]

**(e)** \(V_S = 36\,\mathrm{V}\) from rail to rail: \(P_{MAX} = \dfrac{V_S^2}{8R_L} = \dfrac{36^2}{8 \times 8.0}\) [M1] \(= 20\,\mathrm{W}\) [A1]

**(f)** Each transistor needs about 0.7 V between base and emitter before it conducts, so near zero neither conducts and the output stays flat. [B1]

Bias the two bases slightly apart, for example with two diodes, so that each is just conducting at zero input. [B1]

Place the output stage inside the feedback loop of an op-amp, which drives the bases hard enough to make the output follow the input. [B1]
:::

:::try
Q: [9 marks] (#eng.electronics) A frost heater keeps a greenhouse above freezing. The thermistor \(R_T\) has a resistance of 10 kΩ at 25 °C and 33 kΩ at 1 °C. The comparator runs from 0 V and 12 V, so its output is either 0 V or 12 V.

:::html
<figure class="fig small"><svg viewBox="0 0 340 222" role="img" aria-label="Circuit from a 12 volt supply. A thermistor R T from plus 12 volts to point A, and 10 kilohms from A to 0 volts. A reference divider of 33 kilohms over 10 kilohms gives point B. A goes to the minus input of a comparator and B to the plus input. The comparator output drives the gate of a MOSFET. The heater is between plus 12 volts and the drain, and the source is at 0 volts."><path class="ln" d="M20 24L262 24"/><text class="tl" x="268" y="28">+12 V</text><path class="ln" d="M40 24L40 44"/><rect class="f2 s-ink sw1" x="34" y="44" width="12" height="32"/><path class="ln thin" d="M27 76L53 46"/><path class="ln" d="M40 76L40 124"/><rect class="f2 s-ink sw1" x="34" y="124" width="12" height="32"/><path class="ln" d="M40 156L40 196"/><path class="ln" d="M96 24L96 44"/><rect class="f2 s-ink sw1" x="90" y="44" width="12" height="32"/><path class="ln" d="M96 76L96 144"/><rect class="f2 s-ink sw1" x="90" y="144" width="12" height="32"/><path class="ln" d="M96 176L96 196"/><circle class="fi" cx="40" cy="24" r="2.8"/><circle class="fi" cx="96" cy="24" r="2.8"/><circle class="fi" cx="40" cy="100" r="2.8"/><circle class="fi" cx="96" cy="124" r="2.8"/><path class="ln" d="M40 100L144 100"/><path class="ln" d="M96 124L144 124"/><path class="f1 s-ink sw1" d="M144 88L194 112 144 136Z"/><text class="tl" x="153" y="104" text-anchor="middle">−</text><text class="tl" x="153" y="128" text-anchor="middle">+</text><path class="ln" d="M194 112L212 112"/><path class="ln" d="M212 112L224 112"/><path class="ln thick" d="M224 101L224 123"/><path class="ln thick" d="M230 99L230 106"/><path class="ln thick" d="M230 109L230 115"/><path class="ln thick" d="M230 118L230 125"/><path class="ln" d="M230 102.5L242 102.5 242 92"/><path class="ln" d="M230 121.5L242 121.5 242 132"/><path class="ln" d="M242 121.5L242 112"/><path class="ln" d="M242 112L232 112" marker-end="url(#ahs)"/><path class="ln" d="M242 24L242 42"/><rect class="f2 s-ink sw1" x="236" y="42" width="12" height="32"/><path class="ln" d="M242 74L242 92"/><path class="ln" d="M242 132L242 196"/><circle class="fi" cx="242" cy="24" r="2.8"/><path class="ln" d="M20 196L262 196"/><text class="tl" x="268" y="200">0 V</text><circle class="fi" cx="40" cy="196" r="2.8"/><circle class="fi" cx="96" cy="196" r="2.8"/><circle class="fi" cx="242" cy="196" r="2.8"/><text class="tl" x="24" y="58" text-anchor="end">R<tspan class="ts" dy="3">T</tspan></text><text class="tl" x="50" y="144">10 kΩ</text><text class="tl" x="34" y="95" text-anchor="end">A</text><text class="tl" x="106" y="64">33 kΩ</text><text class="tl" x="106" y="164">10 kΩ</text><text class="tl" x="104" y="139">B</text><text class="tl" x="254" y="62">heater</text><text class="tl" x="256" y="116">MOSFET</text></svg><figcaption>The frost heater of question 11.</figcaption></figure>
:::

(a) Name the input, process and output sub-systems of this circuit. [2]

(b) Calculate the voltage at B, and show that the heater switches on when the temperature falls below about 1 °C. [2]

(c) The heater is rated 12 V, 30 W. The MOSFET has \(g_M = 1.2\,\mathrm{S}\). Show that a gate voltage of 12 V is enough for the full heater current. [2]

(d) With the MOSFET fully on, its on-resistance is 0.060 Ω. Calculate the power it dissipates. [1]

(e) In a later design the gate is instead driven by a 12 V PWM signal with a duty cycle of 35%. Calculate the energy used by the heater in a night of 9.0 hours. [2]
A: **(a)** Input: the thermistor potential divider. [B1]

Process: the comparator with its reference divider. Output: the MOSFET switching the heater. [B1]

**(b)** \(V_B = 12 \times \dfrac{10}{33 + 10} = 2.79\,\mathrm{V}\) [B1]

\(V_A = V_B\) when \(R_T = 33\,\mathrm{k\Omega}\), at 1 °C. Colder, \(R_T\) rises and \(V_A\) falls below \(V_B\), so \(V_+ > V_-\), the output goes to 12 V and the heater switches on. [B1]

**(c)** \(I = \dfrac{P}{V} = \dfrac{30}{12} = 2.5\,\mathrm{A}\) [B1]

\(I_D = g_M(V_{GS} - 3)\), so \(V_{GS} = 3 + \dfrac{2.5}{1.2} = 5.1\,\mathrm{V}\), well below 12 V. [B1]

**(d)** \(P = I_D^2 r_{DSon} = 2.5^2 \times 0.060 = 0.38\,\mathrm{W}\) [B1]

**(e)** Average power \(= 0.35 \times 30 = 10.5\,\mathrm{W}\) [M1]

\(E = Pt = 10.5 \times 9.0 \times 3600 = 340\,\mathrm{kJ}\) [A1]
:::

## After you finish

Enter your marks, and the page lists the chapters to revise. For each mark you dropped, note whether you did not know it, did not read the question closely or ran out of time. Study the model diagrams and the model extended answer even where you scored well, and redo your weakest question in a few days without looking.

This mock is practice. Its questions, data and level descriptions are this course's own, not Eduqas's, so do not turn your total into a grade.

Next: [Engineering: the course map](#eng.overview)

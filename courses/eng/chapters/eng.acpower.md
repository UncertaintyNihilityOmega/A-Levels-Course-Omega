@chapter eng.acpower
@title AC circuits, power and three-phase
@level a2
@paper First-year degree: circuits · Eduqas Electronics Component 1 (section 5) · BTEC Unit 1 (C3)
@time 9–11 hours
@summary Mains electricity alternates. You will draw voltages and currents as rotating arrows, find the impedance of resistors, coils and capacitors, tune a circuit to resonance, calculate real and reactive power, correct a poor power factor, and see how three-phase supply and electrical safety work.

:::why
The mains, almost every large motor and every radio run on alternating current. In a.c. circuits, voltages that should add up seem not to: two 100 V parts can sit across a 100 V supply, or across a 10 V one. The reason is timing, and once you can draw it, the whole subject becomes geometry. It also decides what size the cables, transformers and generators must be.
:::

## Before you start

You need rms values from [Alternating currents](#phys.ac), complex numbers from [Complex numbers](#math.p3.complex), inductors and capacitors from [Circuit analysis](#eng.electrical), and the rotating arrows of [The engineer's maths toolkit](#eng.maths).

:::try Warm-up
Q: (#phys.ac) A sinusoidal voltage has a peak value of 325 V. Find its rms value.
A: \(325/\sqrt2 = 230\,\mathrm{V}\).
Q: (#eng.electrical) The current in a 10 mH inductor rises at 2000 A s⁻¹. Find the voltage across it.
A: \(v = L\,\mathrm di/\mathrm dt = 0.010 \times 2000 = 20\,\mathrm{V}\).
Q: (#math.p3.complex) Find the modulus and argument of \(3 + 4j\).
A: Modulus \(\sqrt{3^2 + 4^2} = 5\); argument \(\tan^{-1}(4/3) = 53.1^\circ\).
:::

## Sinusoids: peak, rms and phase

An alternating voltage swings positive and negative, again and again. The shape from a generator is a sine wave:

\[v = V_0\sin(\omega t + \phi)\]

:::def Peak value, frequency and angular frequency
The peak value \(V_0\) is the greatest size the voltage reaches. The frequency \(f\) is the number of complete cycles each second, in hertz (Hz), and the period is \(T = 1/f\). The angular frequency is \(\omega = 2\pi f\), in \(\mathrm{rad\,s^{-1}}\).
:::

The average of a sine wave over a cycle is zero, so the average cannot describe how useful it is. What matters is its **heating effect**.

:::def Root mean square (rms) value
The rms value of an alternating current is the steady current that would deliver the same average power to a resistor. For a sinusoid, \(I = I_0/\sqrt2\) and \(V = V_0/\sqrt2\).
:::

:::proof Why the rms value of a sinusoid is the peak divided by root two
The power in a resistor at any instant is \(i^2R = I_0^2R\sin^2\omega t\).

Use the identity \(\sin^2\omega t = \tfrac12(1 - \cos 2\omega t)\).

The term \(\cos 2\omega t\) goes up and down equally and averages to zero over a cycle, so the average of \(\sin^2\omega t\) is \(\tfrac12\).

The average power is therefore \(\tfrac12 I_0^2R\).

A steady current \(I\) gives power \(I^2R\). Setting them equal, \(I^2 = I_0^2/2\), so \(I = I_0/\sqrt2\).
:::

Throughout this chapter, and in almost all engineering, **capital \(V\) and \(I\) mean rms values**. UK mains is 230 V rms at 50 Hz, so its peak is \(230\sqrt2 = 325\,\mathrm{V}\). Insulation and capacitors must survive the peak, not the rms value.

:::def Phase and phase difference
The phase of a sinusoid is the angle \(\omega t + \phi\) that says where it is in its cycle. Two sinusoids of the same frequency have a fixed phase difference. The one that reaches its peak first **leads**; the other **lags**.
:::

:::eg A voltage \(v = 325\sin(314t)\) volts drives a current \(i = 4.0\sin(314t - 0.50)\) amps. Find the rms values, the frequency, the phase difference and the time by which the current lags. [5 marks]
**rms:** \(V = 325/\sqrt2 = 230\,\mathrm{V}\) [B1], \(I = 4.0/\sqrt2 = 2.83\,\mathrm{A}\) [B1]

**Frequency:** \(f = 314/2\pi = 50.0\,\mathrm{Hz}\) [B1]

**Phase:** the current lags by 0.50 rad, which is \(0.50 \times 180/\pi = 28.6^\circ\) [B1]

**Time:** \(\Delta t = 0.50/314 = 1.59\,\mathrm{ms}\) [B1]

**Check.** A whole cycle lasts 20 ms. 28.6° is about one twelfth of 360°, and 1.59 ms is about one twelfth of 20 ms.
:::

### Other waveforms

The \(\sqrt2\) belongs to sine waves only. The rms value is always the square **root** of the **mean** of the **square**, so work it out from the shape:

- a square wave switching between \(+V_0\) and \(-V_0\): the square is always \(V_0^2\), so the rms value is \(V_0\);
- a triangular wave of peak \(V_0\): the square of a straight ramp from 0 to \(V_0\) averages one third of \(V_0^2\), so the rms value is \(V_0/\sqrt3\);
- a steady voltage \(V_{dc}\) with a sinusoid of rms value \(V_{ac}\) on top: \(V_{rms} = \sqrt{V_{dc}^2 + V_{ac}^2}\), because the product term averages to zero.

So 5.0 V d.c. with 3.0 V rms of ripple (a small alternating part left on a d.c. supply) on it has an rms value of \(\sqrt{25 + 9} = 5.8\,\mathrm{V}\). A cheap multimeter on its a.c. range assumes a sine wave and reads a square wave wrongly; a **true rms** meter computes the definition.

### Reading an oscilloscope

An oscilloscope draws voltage against time on a grid. The **volts per division** and **time per division** settings turn squares into numbers.

:::eg A scope is set to 5 V per division and 2 ms per division. A sine trace has a peak height of 3.0 divisions above zero and repeats every 5.0 divisions. A second trace of the same frequency crosses zero 0.75 divisions later. Find the peak and rms voltage, the frequency and the phase difference. [5 marks]
**Peak:** \(3.0 \times 5 = 15\,\mathrm{V}\) [B1], so rms \(= 15/\sqrt2 = 10.6\,\mathrm{V}\) [B1]

**Period:** \(5.0 \times 2 = 10\,\mathrm{ms}\), so \(f = 100\,\mathrm{Hz}\) [B1]

**Phase:** the delay is \(0.75 \times 2 = 1.5\,\mathrm{ms}\), which is \(\dfrac{1.5}{10} = 0.15\) of a cycle [M1]. The second trace lags by \(0.15 \times 360 = 54^\circ\). [A1]

**Check.** Fill the screen as far as you can before reading: the fewer divisions a feature covers, the larger the percentage error.
:::

:::warn Peak against rms
Mixing them gives errors of a factor \(\sqrt2\) in voltages and 2 in powers. In \(P = VI\) and in every mains rating, \(V\) and \(I\) are rms. Use the peak only for insulation, capacitor ratings and reading a waveform.
:::

## Phasors

Adding two sinusoids with a phase difference using trigonometry is slow. Draw them as arrows instead.

:::def Phasor
An arrow that represents a sinusoid of a given frequency: its length is the rms value (some books use the peak) and its angle is the phase. All phasors in one diagram turn together at \(\omega\), so their angles to each other stay fixed.
:::

As in [The engineer's maths toolkit](#eng.maths), a phasor can be written as a complex number with \(j^2 = -1\). Engineers use \(j\), because \(i\) means current. Adding sinusoids of the same frequency is then adding arrows **tip to tail**: add the real parts and add the imaginary parts.

:::eg Two generators of the same frequency are in series. One gives 60 V rms; the other gives 80 V rms, leading the first by 90°. What does a voltmeter across both read? [3 marks]
Take the 60 V as the reference, along the real axis: \(\mathbf V = 60 + j80\) [M1]

\(V = \sqrt{60^2 + 80^2} = 100\,\mathrm{V}\) [A1], leading the first by \(\tan^{-1}(80/60) = 53.1^\circ\). [B1]

**Meaning.** Not 140 V. The two peaks do not happen at the same moment.
:::

:::warn Never add rms values as plain numbers
\(V_1 + V_2\) is right only when the two are exactly in phase. In every other case the total is **smaller** than the sum, and may even be the difference.
:::

## Resistor, inductor and capacitor, one at a time

Put each component alone across a sinusoidal supply and compare the current with the voltage.

- **Resistor.** \(v = iR\) at every instant, so the current is **in phase** with the voltage.
- **Inductor.** \(v = L\,\mathrm di/\mathrm dt\). The voltage is largest where the current changes fastest, which is where the current passes through zero. So the current **lags** the voltage by 90°.
- **Capacitor.** \(i = C\,\mathrm dv/\mathrm dt\). The current is largest where the voltage changes fastest. So the current **leads** the voltage by 90°.

:::tip CIVIL
In a **C**apacitor, **I** comes before **V** (current leads); **V** comes before **I** in an **L** (inductor). Read the word CIVIL from left to right.
:::

How large is the current? An inductor and a capacitor both limit it, but their limit depends on frequency.

:::def Reactance
The ratio of the rms voltage across an inductor or capacitor to the rms current through it, measured in ohms. Inductive reactance \(X_L = 2\pi fL\); capacitive reactance \(X_C = \dfrac{1}{2\pi fC}\).
:::

:::proof Where the reactances come from
Drive an inductor with \(i = I_0\sin\omega t\). Then \(v = L\,\mathrm di/\mathrm dt = \omega LI_0\cos\omega t\).

The peak voltage is \(\omega L\) times the peak current, and \(\cos\) is \(\sin\) advanced by 90°: so \(X_L = \omega L\) and voltage leads.

Drive a capacitor with \(v = V_0\sin\omega t\). Then \(i = C\,\mathrm dv/\mathrm dt = \omega CV_0\cos\omega t\).

The peak current is \(\omega C\) times the peak voltage, so \(X_C = \dfrac{1}{\omega C}\), and the current leads.
:::

An inductor blocks high frequencies and passes d.c. (\(X_L = 0\) at \(f = 0\)). A capacitor blocks d.c. and passes high frequencies. This is the basis of every filter and tone control, as you will see in [Op-amps and filters](#eng.opamps).

:::plot Reactance against frequency for a 100 mH inductor and a 10 µF capacitor. They are equal, 100 Ω, at 159 Hz.
--f "2*pi*x*0.1+0*sqrt(x-10)+0*sqrt(400-x)" --f "1/(2*pi*x*0.00001)+0*sqrt(x-45)+0*sqrt(400-x)" --label "inductor" --label "capacitor" --x 0 450 --y 0 420 --vline 159 --pt "159,100," --legend tr --xlabel "frequency / Hz" --ylabel "reactance / Ω" --alt "Two curves against frequency. The inductive reactance rises in a straight line from zero. The capacitive reactance falls steeply from over 300 ohms. They cross at 159 hertz, where both are 100 ohms."
:::

:::eg Find the reactance of a 100 mH inductor and a 10 µF capacitor at 50 Hz and at 1.0 kHz. [4 marks]
**Inductor:** \(X_L = 2\pi \times 50 \times 0.100 = 31.4\,\Omega\) [B1]; at 1 kHz it is 20 times larger, \(628\,\Omega\). [B1]

**Capacitor:** \(X_C = \dfrac{1}{2\pi \times 50 \times 10 \times 10^{-6}} = 318\,\Omega\) [B1]; at 1 kHz it is 20 times smaller, \(15.9\,\Omega\). [B1]

**Check.** \(X_L\) is proportional to \(f\), \(X_C\) inversely proportional.
:::

:::warn X_C upside down
\(X_C\) has \(C\) and \(f\) **underneath**. A large capacitor at a high frequency has a small reactance. If your \(X_C\) grows when \(C\) grows, you have it upside down.
:::

## Series circuits and impedance

In a series circuit the same current flows through everything, so draw the current first, as the reference. The voltage across each part then has a known direction: along the current for \(R\), 90° ahead for \(L\), 90° behind for \(C\).

:::html
<figure class="fig small"><svg viewBox="0 0 340 440" role="img" aria-label="Three phasor diagrams with the current drawn horizontally. Series R L: V R along the current, V L upwards from its tip, the supply phasor V closes the triangle above the current. Series R C: V C points downwards, so V lies below the current. Series R L C: V L up then V C down from its tip; the supply phasor goes from the start to the final point, above the current because V L is larger than V C."><text class="tl tb" x="170" y="16" text-anchor="middle">series R and L</text><path class="ln-m thin dash" d="M60 118L300 118" marker-end="url(#ahs)"/><text class="tl" x="314" y="122" text-anchor="middle">I</text><path class="c1 sw2" d="M60 118L180 118" marker-end="url(#ahs)"/><path class="c1 sw2" d="M180 118L180 28" marker-end="url(#ahs)"/><path class="c3 sw2" d="M60 118L180 28" marker-end="url(#ahs)"/><text class="tl" x="120" y="134" text-anchor="middle">V<tspan class="ts" dy="3">R</tspan></text><text class="tl" x="200" y="73" text-anchor="middle">V<tspan class="ts" dy="3">L</tspan></text><text class="tl" x="106" y="66" text-anchor="middle">V</text><text class="tl tb" x="170" y="156" text-anchor="middle">series R and C</text><path class="ln-m thin dash" d="M60 184L300 184" marker-end="url(#ahs)"/><text class="tl" x="314" y="188" text-anchor="middle">I</text><path class="c1 sw2" d="M60 184L180 184" marker-end="url(#ahs)"/><path class="c1 sw2" d="M180 184L180 274" marker-end="url(#ahs)"/><path class="c3 sw2" d="M60 184L180 274" marker-end="url(#ahs)"/><text class="tl" x="120" y="177" text-anchor="middle">V<tspan class="ts" dy="3">R</tspan></text><text class="tl" x="200" y="235" text-anchor="middle">V<tspan class="ts" dy="3">C</tspan></text><text class="tl" x="104" y="246" text-anchor="middle">V</text><text class="tl tb" x="170" y="298" text-anchor="middle">series R, L and C</text><path class="ln-m thin dash" d="M60 424L300 424" marker-end="url(#ahs)"/><text class="tl" x="314" y="428" text-anchor="middle">I</text><path class="c1 sw2" d="M60 424L180 424" marker-end="url(#ahs)"/><path class="c1 sw2" d="M180 424L180 316" marker-end="url(#ahs)"/><path class="c2 sw2" d="M187 316L187 359.2" marker-end="url(#ahs)"/><path class="ln-m thin" d="M180 359.2L187 359.2"/><path class="c3 sw2" d="M60 424L180 359.2" marker-end="url(#ahs)"/><text class="tl" x="120" y="417" text-anchor="middle">V<tspan class="ts" dy="3">R</tspan></text><text class="tl" x="160" y="336" text-anchor="middle">V<tspan class="ts" dy="3">L</tspan></text><text class="tl" x="210" y="342" text-anchor="middle">V<tspan class="ts" dy="3">C</tspan></text><text class="tl" x="102" y="378" text-anchor="middle">V</text></svg><figcaption>Phasor diagrams for series circuits. The current is the same everywhere, so it is drawn first. In each case the voltages add as arrows, tip to tail, to give the supply voltage V.</figcaption></figure>
:::

Read the lengths from the right-angled triangle. \(V_L\) and \(V_C\) point in opposite directions, so they partly cancel.

:::formula Series RLC circuit
\[V^2 = V_R^2 + (V_L - V_C)^2 \qquad Z = \sqrt{R^2 + (X_L - X_C)^2} \qquad \tan\varphi = \frac{X_L - X_C}{R}\]
\(\varphi\) is the angle by which the current **lags** the supply voltage. A negative \(\varphi\) means the current leads.
:::

:::def Impedance
The ratio of the rms voltage across a circuit to the rms current through it, \(Z = V/I\), in ohms. For a series circuit with resistance \(R\) and total reactance \(X\), \(Z = \sqrt{R^2 + X^2}\).
:::

:::eg A coil of resistance 40 Ω and inductance 150 mH is connected to 230 V, 50 Hz mains. Find the impedance, the current, the phase angle and the voltages across the resistance and inductance. [7 marks]
**Reactance:** \(X_L = 2\pi \times 50 \times 0.150 = 47.1\,\Omega\) [B1]

**Impedance:** \(Z = \sqrt{40^2 + 47.12^2} = 61.8\,\Omega\) [M1] [A1]

**Current:** \(I = 230/61.81 = 3.72\,\mathrm{A}\) [A1]

**Phase:** \(\tan\varphi = 47.12/40\), so the current lags by \(49.7^\circ\) [B1]

**Voltages:** \(V_R = IR = 149\,\mathrm{V}\) [B1] and \(V_L = IX_L = 175\,\mathrm{V}\) [B1]

**Check.** \(149 + 175 = 324\) is far more than 230, and that is fine: \(\sqrt{148.8^2 + 175.3^2} = 230\).
:::

A real coil has both \(R\) and \(L\) inside one component, so you cannot measure \(V_R\) and \(V_L\) separately. The model splits it into two.

:::eg A 1.0 kΩ resistor and a 2.2 µF capacitor in series are fed with 10 V at 100 Hz. Find the current, the voltage across each and the phase. [6 marks]
\(X_C = \dfrac{1}{2\pi \times 100 \times 2.2 \times 10^{-6}} = 723\,\Omega\) [B1]

\(Z = \sqrt{1000^2 + 723^2} = 1234\,\Omega\) [M1]

\(I = 10/1234 = 8.10\,\mathrm{mA}\) [A1]

\(V_R = 8.10\,\mathrm{V}\) and \(V_C = IX_C = 5.86\,\mathrm{V}\) [A1] [A1]

The current **leads** the supply by \(\tan^{-1}(723.4/1000) = 35.9^\circ\). [B1]

**Check.** \(\sqrt{8.10^2 + 5.86^2} = 10.0\).
:::

### The j method

Complex numbers do the triangle for you. Give each component a **complex impedance**:

:::formula Complex impedance
\[Z_R = R \qquad Z_L = j\omega L = jX_L \qquad Z_C = \frac{1}{j\omega C} = -jX_C\]
Series impedances add; parallel ones combine like resistors. Then \(\mathbf I = \mathbf V / \mathbf Z\), and every rule of [Circuit analysis](#eng.electrical) (Kirchhoff, node voltages, Thévenin) still works with complex numbers.
:::

Multiplying by \(j\) turns a phasor 90° ahead, which is why \(Z_L\) carries \(+j\), and \(Z_C\), with its \(1/j = -j\), carries a lag.

:::eg A 100 V supply feeds two impedances in series, \(Z_1 = 20 + j15\,\Omega\) and \(Z_2 = 10 - j40\,\Omega\). Find the current and the voltage across \(Z_2\). [6 marks]
**Total:** \(Z = 30 - j25\,\Omega\) [M1]
\(\lvert Z\rvert = \sqrt{30^2 + 25^2} = 39.05\,\Omega\) [A1], with argument \(-39.8^\circ\) [B1]

**Current:** \(I = 100/39.05 = 2.56\,\mathrm{A}\) [A1], leading the supply by 39.8° because the total is capacitive.

**Voltage across \(Z_2\):** \(\lvert Z_2\rvert = \sqrt{10^2 + 40^2} = 41.2\,\Omega\) [M1], so \(V_2 = 2.56 \times 41.23 = 106\,\mathrm{V}\) [A1]

**Check.** A part of a series circuit can have more voltage than the whole. Here \(Z_1\) and \(Z_2\) cancel some of each other's reactance.
:::

The picture below adds two impedances as arrows. It writes \(i\) where this chapter writes \(j\). The two starting values are 30 + j0 and 0 + j40 ohms, entered in tens of ohms as 3 and 4i. Find their sum: its length is the impedance of the two in series.

:::html
<div class="widget" data-w="argand" data-mode="ops" data-z1="3,0" data-z2="0,4"></div>
:::

You should have seen that two impedances at right angles give a sum of length 5 units, not 7.

### Parallel branches: the currents add

In parallel, every branch has the same voltage, so draw **the voltage** as the reference. Each branch current then has its own direction: a resistor's along the voltage, an inductor's 90° behind, a capacitor's 90° ahead. The supply current is their phasor sum.

:::eg A 46 Ω heater and a 40 µF capacitor are connected in parallel across 230 V, 50 Hz. Find the supply current and its phase. [5 marks]
**Heater:** \(I_R = 230/46 = 5.00\,\mathrm{A}\), in phase with \(V\). [B1]

**Capacitor:** \(X_C = 1/(2\pi \times 50 \times 40 \times 10^{-6}) = 79.6\,\Omega\), so \(I_C = 2.89\,\mathrm{A}\), leading by 90°. [M1] [A1]

**Total:** \(\mathbf I = 5.00 + j2.89\), so \(I = \sqrt{5.00^2 + 2.89^2} = 5.78\,\mathrm{A}\) [A1], leading by \(\tan^{-1}(2.89/5.00) = 30.0^\circ\). [A1]

**Check.** Not \(5.00 + 2.89 = 7.89\,\mathrm{A}\): the two currents peak a quarter of a cycle apart.
:::

### A divider with a capacitor

The potential divider of [Circuit analysis](#eng.electrical) works with impedances too: \(\mathbf V_{out} = \mathbf V_{in}\,\mathbf Z_2/(\mathbf Z_1 + \mathbf Z_2)\). Put a resistor on top and a capacitor at the bottom:

\[\frac{V_{out}}{V_{in}} = \left\lvert\frac{-jX_C}{R - jX_C}\right\rvert = \frac{1}{\sqrt{1 + (R/X_C)^2}} = \frac{1}{\sqrt{1 + (2\pi fRC)^2}}\]

Low frequencies pass almost unchanged; high ones are cut. With \(R = 1.6\,\mathrm{k\Omega}\) and \(C = 100\,\mathrm{nF}\), the output is 0.707 of the input at \(f = 1/(2\pi RC) = 995\,\mathrm{Hz}\) (the **cut-off frequency**), and only 0.099 of it at 10 kHz. That is a **low-pass filter**, developed in [Op-amps and filters](#eng.opamps).

## Resonance

Change the frequency in a series RLC circuit. \(X_L\) rises and \(X_C\) falls, and at one frequency they are equal and cancel.

:::def Resonant frequency
The frequency at which the inductive and capacitive reactances of a circuit are equal, so that the impedance of a series circuit is just its resistance and the current is largest:
\[f_0 = \frac{1}{2\pi\sqrt{LC}}\]
:::

Setting \(2\pi f_0L = 1/(2\pi f_0C)\) and solving for \(f_0\) gives the formula. At resonance the circuit looks like a pure resistor: the current is in phase with the supply and equals \(V/R\).

The inductor and capacitor still carry large voltages, equal and opposite. How large compared with the supply?

:::def Quality factor, Q
For a series resonant circuit, the ratio of the voltage across the inductor (or capacitor) to the supply voltage at resonance:
\[Q = \frac{X_L}{R} = \frac{2\pi f_0 L}{R} = \frac1R\sqrt{\frac{L}{C}}\]
:::

A high \(Q\) gives a sharp peak. The width of the peak, between the two frequencies where the current has fallen to \(1/\sqrt2\) of its maximum, is the **bandwidth** \(= f_0/Q\).

:::proof Why the bandwidth is f₀/Q
The current is \(I = V/\sqrt{R^2 + X^2}\), with \(X = X_L - X_C\). It has fallen to \(1/\sqrt2\) of \(V/R\) when \(R^2 + X^2 = 2R^2\), that is when \(X = \pm R\).

Write \(X = 2\pi f L - \dfrac{1}{2\pi f C}\). At the upper edge \(f_2\), \(X = R\); at the lower edge \(f_1\), \(X = -R\).

Use \(\dfrac1C = (2\pi f_0)^2L\) to replace \(C\): \(X = 2\pi L\left(f - \dfrac{f_0^2}{f}\right)\).

So \(f_2^2 - f_0^2 = \dfrac{R}{2\pi L}f_2\) and \(f_0^2 - f_1^2 = \dfrac{R}{2\pi L}f_1\).

Add the two: \(f_2^2 - f_1^2 = \dfrac{R}{2\pi L}(f_2 + f_1)\). Divide by \(f_2 + f_1\): \(f_2 - f_1 = \dfrac{R}{2\pi L}\).

Since \(Q = \dfrac{2\pi f_0L}{R}\), this is \(\dfrac{f_0}{Q}\).
:::

:::plot Current against frequency for 10 V across a 100 mH inductor, a 10 µF capacitor and a resistance of 20 Ω or 50 Ω. Both peak at 159 Hz; the smaller resistance gives a taller, narrower peak.
--f "10/sqrt(400+(2*pi*x*0.1-1/(2*pi*x*0.00001))**2)+0*sqrt(x-20)+0*sqrt(400-x)" --f "10/sqrt(2500+(2*pi*x*0.1-1/(2*pi*x*0.00001))**2)+0*sqrt(x-20)+0*sqrt(400-x)" --label "R = 20 Ω" --label "R = 50 Ω" --x 0 450 --y 0 0.65 --vline 159 --legend tr --xlabel "frequency / Hz" --ylabel "current / A" --alt "Two resonance curves, both peaking at 159 hertz. The 20 ohm curve reaches 0.5 amps and is narrow. The 50 ohm curve reaches 0.2 amps and is wider."
:::

:::eg A radio tuning circuit has a 200 µH coil of resistance 8.0 Ω in series with a capacitor, and picks up a 2.0 mV signal. Find the capacitance that tunes it to 1.0 MHz, the Q, the bandwidth and the voltage across the capacitor. [8 marks]
**Capacitance:** from \(f_0 = 1/(2\pi\sqrt{LC})\),
\[C = \frac{1}{(2\pi f_0)^2 L} = \frac{1}{(2\pi \times 10^6)^2 \times 200 \times 10^{-6}}\] [M1]
\(C = 127\,\mathrm{pF}\) [A1]

**Q:** \(Q = \dfrac{2\pi \times 10^6 \times 200 \times 10^{-6}}{8.0} = 157\) [M1] [A1]

**Bandwidth:** \(10^6/157 = 6.4\,\mathrm{kHz}\) [M1] [A1]

**Capacitor voltage:** \(V_C = QV = 157 \times 2.0 = 314\,\mathrm{mV}\) [M1] [A1]

**Decision.** The circuit magnifies the wanted station about 157 times and rejects frequencies more than a few kilohertz away. A trimmer capacitor (a small adjustable capacitor) lets it be adjusted onto the exact frequency.
:::

:::lab Find a resonance yourself
Join a 10 mH inductor, a 100 nF capacitor and a 100 Ω resistor in series across a signal generator set to a few volts. Measure the voltage across the resistor, which is proportional to the current, with an oscilloscope or a.c. multimeter, and sweep the frequency from 1 kHz to 20 kHz. Plot the readings, find the peak near 5 kHz, and read off the bandwidth where the voltage is \(1/\sqrt2\) of the peak. Compare both with the formulae, and explain the differences using the resistance of the coil and the tolerance of the parts.
:::

:::warn Resonance in power circuits
In a tuned radio, a large voltage across \(C\) is the whole point. In mains equipment it is dangerous: a series resonance can put several times the supply voltage across a capacitor or coil and break its insulation.
:::

Now explore a series circuit with every quantity showing. Start as it is and read the voltages. Then move the frequency slider until the phase angle \(\varphi\) is as close to zero as you can get it. Finally press Play and watch the arrows turn while a dot runs along the waveforms.

:::html
<div class="widget" data-w="eng-phasor" data-r="20" data-l="100" data-c="10" data-v="10" data-f="100"></div>
:::

You should have found the resonance near 159 Hz, where \(V_L = V_C\) (both \(Q = 5\) times the supply), the current is 0.5 A and the current is in phase with the voltage. Below it the current leads; above it the current lags.

### Energy that swings: the mechanical twin

At resonance, energy passes back and forth between the capacitor's electric field and the inductor's magnetic field, twice every cycle, and the resistor slowly wastes it. A mass on a spring does the same with kinetic and elastic energy. The equations have the same shape, which is why [Vibrations](#eng.vibrations) and this chapter feel alike.

| Series RLC circuit | Mass, spring and damper |
|---|---|
| inductance \(L\) | mass \(m\) |
| resistance \(R\) | damping coefficient \(c\) |
| \(1/C\) | spring stiffness \(k\) |
| charge \(q\) | displacement \(x\) |
| current \(i = \mathrm dq/\mathrm dt\) | velocity \(\mathrm dx/\mathrm dt\) |
| \(\omega_0 = 1/\sqrt{LC}\) | \(\omega_n = \sqrt{k/m}\) |
| \(Q = \omega_0L/R\) | \(1/(2\zeta)\), with \(\zeta\) the damping ratio |

Engineers have used this to study structures with electrical models, and to design electrical filters from mechanical intuition.

### Parallel resonance

Tuned circuits are often built the other way: a coil, which has some resistance \(r\), **in parallel** with a capacitor. At resonance the large currents circulate round the coil and capacitor, and almost nothing is drawn from the supply.

:::def Dynamic resistance
The resistance that a parallel resonant circuit presents to the supply at its resonant frequency. For a coil of inductance \(L\) and resistance \(r\) across a capacitance \(C\), \(R_D = \dfrac{L}{rC}\).
:::

:::proof The dynamic resistance of a coil and capacitor
The coil's impedance is \(r + j\omega L\). Its reciprocal, the current per volt, is
\[\frac{1}{r + j\omega L} = \frac{r - j\omega L}{r^2 + \omega^2L^2}\]

The capacitor adds \(j\omega C\). The supply current is in phase with the voltage when the imaginary parts cancel:
\[\omega C = \frac{\omega L}{r^2 + \omega^2L^2} \quad\text{so}\quad r^2 + \omega^2L^2 = \frac LC\]

What remains is the real part, \(\dfrac{r}{r^2 + \omega^2L^2} = \dfrac{rC}{L}\).

The circuit therefore looks like a resistance \(R_D = L/(rC)\).
:::

When \(Q\) is large the resonant frequency is very close to \(1/(2\pi\sqrt{LC})\), and \(Q = 2\pi f_0L/r\) as before. Notice the contrast: a series circuit has its **smallest** impedance at resonance, a parallel one its **largest**.

:::eg A 10 mH coil of resistance 10 Ω is in parallel with 100 nF. Find the resonant frequency, dynamic resistance, Q and bandwidth, and the currents with 1.0 V applied at resonance. [7 marks]
**Frequency:** \(f_0 = 1/(2\pi\sqrt{0.010 \times 10^{-7}}) = 5.03\,\mathrm{kHz}\) [B1]

**Dynamic resistance:** \(R_D = \dfrac{0.010}{10 \times 10^{-7}} = 10\,\mathrm{k\Omega}\) [M1] [A1]

**Q and bandwidth:** \(Q = 2\pi \times 5033 \times 0.010/10 = 31.6\) [B1], bandwidth \(5033/31.6 = 159\,\mathrm{Hz}\) [B1]

**Currents:** supply \(1.0/10\,000 = 0.10\,\mathrm{mA}\) [B1]; in the capacitor \(1.0 \times 2\pi \times 5033 \times 10^{-7} = 3.16\,\mathrm{mA}\) [B1]

**Meaning.** The current circulating inside the circuit is about \(Q\) times the current drawn from outside. Used as the load of an amplifier, this circuit passes one band of frequencies and rejects the rest.
:::

## Power in a.c. circuits

In d.c., power is \(VI\). In a.c. the voltage and current are not in step, and during part of each cycle the circuit **gives energy back** to the supply.

The instantaneous power is \(p = vi\). Inductors and capacitors store energy and return it twice every cycle, so over a whole cycle they take none. Only resistance (or a motor doing work) keeps energy.

:::def Real, reactive and apparent power
**Real power** \(P = VI\cos\varphi\), in watts (W): the average rate at which energy is actually transferred. **Reactive power** \(Q = VI\sin\varphi\), in volt-amperes reactive (var): the energy that swings to and fro. **Apparent power** \(S = VI\), in volt-amperes (V A): what the cables and transformer must carry.
:::

:::proof Why the average power is VI cos φ
Let \(v = V_0\sin\omega t\) and \(i = I_0\sin(\omega t - \varphi)\).

The product is \(p = V_0I_0\sin\omega t\sin(\omega t - \varphi)\).

Use \(\sin A\sin B = \tfrac12[\cos(A - B) - \cos(A + B)]\): \(p = \tfrac12 V_0I_0[\cos\varphi - \cos(2\omega t - \varphi)]\).

The second term completes two full cycles in each cycle of the supply and averages to zero.

So \(P = \tfrac12 V_0I_0\cos\varphi = \dfrac{V_0}{\sqrt2}\cdot\dfrac{I_0}{\sqrt2}\cos\varphi = VI\cos\varphi\).
:::

:::def Power factor
The ratio of real power to apparent power, \(\cos\varphi = P/S\). It is 1 for a pure resistance and 0 for a pure inductor or capacitor. A current that lags gives a **lagging** power factor (inductive loads, such as motors); one that leads gives a leading power factor.
:::

The three powers form a triangle, the impedance triangle scaled by \(I^2\): \(S^2 = P^2 + Q^2\).

:::html
<figure class="fig small"><svg viewBox="0 0 340 256" role="img" aria-label="Two similar right-angled triangles. Impedance triangle: base R, upright side X equal to X L minus X C, slope Z, angle phi at the left. Power triangle: base P in watts, upright side Q in var, slope S in volt amps, the same angle phi."><path class="ln sw2" d="M60 106L220 106L220 26Z"/><path class="ln-m thin" d="M210 106L210 96L220 96"/><path class="ln thin" d="M96 106A36 36 0 0 0 92.2 89.9"/><text class="tl" x="109" y="98" text-anchor="middle">φ</text><text class="tl" x="140" y="121" text-anchor="middle">R</text><text class="tl" x="228" y="70">X</text><text class="tl" x="116" y="58" text-anchor="middle">Z</text><path class="ln sw2" d="M60 232L220 232L220 152Z"/><path class="ln-m thin" d="M210 232L210 222L220 222"/><path class="ln thin" d="M96 232A36 36 0 0 0 92.2 215.9"/><text class="tl" x="109" y="224" text-anchor="middle">φ</text><text class="tl" x="140" y="247" text-anchor="middle">P / W</text><text class="tl" x="228" y="196">Q / var</text><text class="tl" x="116" y="184" text-anchor="middle">S / V A</text><text class="tl tb" x="12" y="18">impedance</text><text class="tl tb" x="12" y="144">power</text></svg><figcaption>Multiplying every side of the impedance triangle by I² gives the power triangle: the two have the same angle φ.</figcaption></figure>
:::

:::eg A single-phase motor takes 8.0 A from 230 V at a lagging power factor of 0.70. Find S, P and Q. [4 marks]
\(S = VI = 230 \times 8.0 = 1840\,\mathrm{V\,A}\) [B1]

\(P = S\cos\varphi = 1840 \times 0.70 = 1290\,\mathrm{W}\) [B1]

\(\varphi = \cos^{-1}0.70 = 45.6^\circ\), so \(Q = S\sin\varphi = 1310\,\mathrm{var}\) [M1] [A1]

**Check.** \(\sqrt{1288^2 + 1314^2} = 1840\).
:::

What does this motor's power look like from moment to moment? The proof above gives \(p = VI[\cos\varphi - \cos(2\omega t - \varphi)]\), so the power swings about its mean of 1.29 kW, up to \(1840(0.70 + 1) = 3130\,\mathrm{W}\) and down to \(1840(0.70 - 1) = -552\,\mathrm{W}\).

:::plot Power taken by the motor over one 20 ms cycle of the supply. The dashed line is the mean, 1.29 kW. Where the curve is below zero, the motor's magnetic field is giving energy back.
--f "1.84*(0.7-cos(0.628318*x-0.7954))+0*sqrt(x)+0*sqrt(20-x)" --x 0 26 --y -1 4 --hline 1.288 --xstep 5 --ystep 1 --xlabel "time / ms" --ylabel "power / kW" --alt "A wave with two complete cycles in 20 milliseconds. It swings between a maximum of 3.13 kilowatts and a minimum of minus 0.55 kilowatts about a mean of 1.29 kilowatts, and dips below zero twice for about 2.5 milliseconds each time."
:::

The curve goes through two cycles for each cycle of the voltage, and it is negative for about 2.5 ms in every 10 ms. With \(\varphi = 0\) it would only touch zero; with \(\varphi = 90^\circ\) it would be equally above and below, and the mean would be zero.

### Complex power

With phasors as complex numbers, all three powers come out of one multiplication.

:::formula Complex power
\[\mathbf S = \mathbf V\,\mathbf I^{*} = P + jQ\]
\(\mathbf I^{*}\) is the **complex conjugate** of the current: the same length, the opposite angle. Then \(\lvert\mathbf S\rvert\) is the apparent power, and a positive \(Q\) means an inductive (lagging) load.
:::

The conjugate is there because the angle that matters is the angle **between** voltage and current, the difference of their angles, not the sum.

:::eg A load of \(20 + j15\,\Omega\) is connected to 230 V. Find the current and the complex power. [5 marks]
**Current:** \(\lvert Z\rvert = 25\,\Omega\) at \(36.9^\circ\), so \(I = 9.2\,\mathrm{A}\) at \(-36.9^\circ\). [M1] [A1]

**Power:** \(\mathbf S = 230 \times 9.2\) at \(+36.9^\circ = 2116\,\mathrm{V\,A}\) at \(36.9^\circ\) [M1], which is \(1693 + j1270\). [A1]

So \(P = 1.69\,\mathrm{kW}\) and \(Q = 1.27\,\mathrm{kvar}\) lagging.

**Check.** \(P = I^2R = 9.2^2 \times 20 = 1693\,\mathrm{W}\) and \(Q = I^2X = 9.2^2 \times 15 = 1270\,\mathrm{var}\). [B1]
:::

### Matching in a.c. circuits

A source with impedance \(\mathbf Z_{th} = R + jX\) gives the most power to a load \(\mathbf Z_L = R - jX\), the **conjugate match**: the reactances cancel, leaving the equal-resistance rule of [Circuit analysis](#eng.electrical). A 10 V source with \(50 + j30\,\Omega\) gives \(10^2/(4 \times 50) = 0.50\,\mathrm{W}\) to a load of \(50 - j30\,\Omega\), but only \(0.46\,\mathrm{W}\) to a plain 50 Ω resistor. Radio aerials and amplifiers are matched this way.

:::warn VA and W are different
Transformers, generators and uninterruptible power supplies are rated in **kV A**, not kW, because their heating depends on the current and voltage, whatever the phase. A 10 kV A transformer can deliver only 7 kW to a load of power factor 0.7.
:::

### Adding loads together

Real installations have many loads in parallel. To find the total, **add the real powers, and add the reactive powers** (lagging positive, leading negative). Then find \(S\) from the triangle. Apparent powers do **not** add unless the power factors are equal.

:::eg A workshop on 230 V has a 3.0 kW heater, a motor taking 4.0 kV A at 0.75 lagging, and 0.50 kW of lighting at 0.95 lagging. Find the total real, reactive and apparent power, the power factor and the supply current. [7 marks]
| Load | \(P\) / kW | \(Q\) / kvar |
|---|---|---|
| heater | 3.00 | 0 |
| motor | \(4.0 \times 0.75 = 3.00\) | \(4.0 \sin 41.4^\circ = 2.65\) |
| lighting | 0.50 | \(0.50 \tan 18.2^\circ = 0.16\) |
| total | 6.50 | 2.81 |

[M1] [A1] [M1] [A1]

**Apparent power:** \(S = \sqrt{6.50^2 + 2.81^2} = 7.08\,\mathrm{kV\,A}\) [A1]

**Power factor:** \(6.50/7.08 = 0.92\) lagging [B1], and \(I = 7081/230 = 30.8\,\mathrm{A}\) [B1]

**Check.** Adding the apparent powers \(3.0 + 4.0 + 0.53\) would give 7.5 kV A, too large.
:::

### Correcting a poor power factor

The motor above draws 8.0 A to deliver power that 5.6 A would carry at a power factor of 1. The extra current does no useful work, but it still heats every cable (\(I^2R\)) and fills up the transformer's rating. Industrial supply contracts often charge for it.

A motor's lagging current can be cancelled by adding a **capacitor in parallel** with it. The capacitor takes a leading current that swings energy opposite to the motor's, so the reactive energy moves between the two and not along the supply cable. The real power of the load does not change: the capacitor, on average, uses none.

:::formula Power factor correction
To change the power factor of a load taking real power \(P\) from \(\cos\varphi_1\) to \(\cos\varphi_2\), the capacitor must supply reactive power \(P(\tan\varphi_1 - \tan\varphi_2)\), so
\[C = \frac{P(\tan\varphi_1 - \tan\varphi_2)}{\omega V^2}\]
:::

:::proof Where the capacitor formula comes from
Before correction the load's reactive power is \(Q_1 = P\tan\varphi_1\).

After correction the supply must give only \(Q_2 = P\tan\varphi_2\), since \(P\) is unchanged.

The capacitor provides the difference, \(Q_C = Q_1 - Q_2\).

A capacitor across voltage \(V\) takes current \(V/X_C = V\omega C\), so \(Q_C = V \times V\omega C = \omega CV^2\).

Setting the two equal and solving for \(C\) gives the formula.
:::

:::eg A workshop takes 12 kW from a 230 V, 50 Hz supply at a lagging power factor of 0.70. Find the capacitor that raises it to 0.95, the supply current before and after, and how much the cable losses fall. The cable resistance is 0.050 Ω. [9 marks]
**Angles:** \(\varphi_1 = 45.57^\circ\), \(\varphi_2 = 18.19^\circ\) [B1]

**Reactive power to supply:** \(Q_C = 12\,000 (\tan 45.57^\circ - \tan 18.19^\circ)\) [M1] \(= 8.30\,\mathrm{kvar}\) [A1]

**Capacitance:** \(C = \dfrac{8298}{2\pi \times 50 \times 230^2} = 4.99 \times 10^{-4}\,\mathrm{F}\), about 500 µF [M1] [A1]

**Currents:** \(I = P/(V\cos\varphi)\): 74.5 A before and 54.9 A after [B1] [B1]

**Losses:** \(I^2R\) falls from 278 W to 151 W [M1], a saving of 46% [A1]

**Decision.** Fit about 500 µF, rated for continuous a.c. well above 230 V rms (the peak is 325 V), across the supply near the motors. Fitting far more would push the power factor to leading and raise the current again.
:::

The phasors below show both parallel examples. In parallel circuits the voltage is the reference and the currents add tip to tail. Follow the lower one: the capacitor's arrow lifts the tip of the motor current towards the voltage line, so the new supply current is shorter, while its part **along** the voltage (the part that delivers real power) has not changed.

:::html
<figure class="fig small"><svg viewBox="0 0 340 330" role="img" aria-label="Two current phasor diagrams with the voltage drawn horizontally. Top, heater and capacitor in parallel: the heater current of 5.00 amps lies along the voltage, the capacitor current of 2.89 amps points straight up from its tip, and the supply current of 5.78 amps closes the triangle, 30 degrees ahead of the voltage. Bottom, power factor correction: the workshop current of 74.5 amps lags the voltage by 45.6 degrees, the capacitor current of 36.1 amps points straight up from its tip, and the supply current of 54.9 amps lags by only 18.2 degrees."><text class="tl tb" x="170" y="16" text-anchor="middle">heater and capacitor</text><path class="ln-m thin dash" d="M50 142L304 142" marker-end="url(#ahs)"/><text class="tl" x="317" y="146" text-anchor="middle">V</text><path class="c1 sw2" d="M50 142L230 142" marker-end="url(#ahs)"/><path class="c1 sw2" d="M230 142L230 38" marker-end="url(#ahs)"/><path class="c3 sw2" d="M50 142L230 38" marker-end="url(#ahs)"/><text class="tl" x="140" y="158" text-anchor="middle">I<tspan class="ts" dy="3">R</tspan><tspan dy="-3"> = 5.00 A</tspan></text><text class="tl" x="238" y="90">I<tspan class="ts" dy="3">C</tspan><tspan dy="-3"> = 2.89 A</tspan></text><text class="tl" x="126" y="74" text-anchor="end">5.78 A</text><text class="tl tb" x="170" y="184" text-anchor="middle">correcting a workshop</text><path class="ln-m thin dash" d="M50 206L304 206" marker-end="url(#ahs)"/><text class="tl" x="317" y="210" text-anchor="middle">V</text><path class="c1 sw2" d="M50 206L157 315.1" marker-end="url(#ahs)"/><path class="c2 sw2" d="M157 315.1L157 241.2" marker-end="url(#ahs)"/><path class="c3 sw2" d="M50 206L157 241.2" marker-end="url(#ahs)"/><text class="tl" x="95.5" y="282.6" text-anchor="end">74.5 A</text><text class="tl" x="165" y="282.1">I<tspan class="ts" dy="3">C</tspan><tspan dy="-3"> = 36.1 A</tspan></text><text class="tl" x="165" y="233.2">54.9 A (new supply)</text></svg><figcaption>Current phasors for loads in parallel, with the voltage as the reference. Top: the heater and capacitor of the first example. Bottom: a capacitor turns the workshop's lagging current of 74.5 A into a supply current of 54.9 A.</figcaption></figure>
:::

## Three-phase supply

Generators make, and the grid carries, three sinusoidal voltages at once.

:::def Three-phase supply
Three alternating voltages of the same frequency and size, each 120° (one third of a cycle) apart from the others.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Three sinusoidal voltages of equal size, 120 degrees apart, over one and a half cycles. v1 starts at zero and rises, v2 peaks 120 degrees after v1, and v3 another 120 degrees later. At any instant the three add to zero."><path class="c1 sw2" d="M36 108L40.8 96.4L45.7 85.1L50.5 74.4L55.3 64.5L60.2 55.7L65 48.1L69.8 42.1L74.7 37.6L79.5 34.9L84.3 34L89.2 34.9L94 37.6L98.8 42.1L103.7 48.1L108.5 55.7L113.3 64.5L118.2 74.4L123 85.1L127.8 96.4L132.7 108L137.5 119.6L142.3 130.9L147.2 141.6L152 151.5L156.8 160.3L161.7 167.9L166.5 173.9L171.3 178.4L176.2 181.1L181 182L185.8 181.1L190.7 178.4L195.5 173.9L200.3 167.9L205.2 160.3L210 151.5L214.8 141.6L219.7 130.9L224.5 119.6L229.3 108L234.2 96.4L239 85.1L243.8 74.4L248.7 64.5L253.5 55.7L258.3 48.1L263.2 42.1L268 37.6L272.8 34.9L277.7 34L282.5 34.9L287.3 37.6L292.2 42.1L297 48.1L301.8 55.7L306.7 64.5L311.5 74.4L316.3 85.1L321.2 96.4L326 108"/><path class="c2 sw2 dash" d="M36 172.1L40.8 177.1L45.7 180.4L50.5 181.9L55.3 181.6L60.2 179.5L65 175.6L69.8 170.1L74.7 163L79.5 154.6L84.3 145L89.2 134.5L94 123.4L98.8 111.9L103.7 100.3L108.5 88.8L113.3 77.9L118.2 67.7L123 58.5L127.8 50.5L132.7 43.9L137.5 38.9L142.3 35.6L147.2 34.1L152 34.4L156.8 36.5L161.7 40.4L166.5 45.9L171.3 53L176.2 61.4L181 71L185.8 81.5L190.7 92.6L195.5 104.1L200.3 115.7L205.2 127.2L210 138.1L214.8 148.3L219.7 157.5L224.5 165.5L229.3 172.1L234.2 177.1L239 180.4L243.8 181.9L248.7 181.6L253.5 179.5L258.3 175.6L263.2 170.1L268 163L272.8 154.6L277.7 145L282.5 134.5L287.3 123.4L292.2 111.9L297 100.3L301.8 88.8L306.7 77.9L311.5 67.7L316.3 58.5L321.2 50.5L326 43.9"/><path class="c3 sw2 dot" d="M36 43.9L40.8 50.5L45.7 58.5L50.5 67.7L55.3 77.9L60.2 88.8L65 100.3L69.8 111.9L74.7 123.4L79.5 134.5L84.3 145L89.2 154.6L94 163L98.8 170.1L103.7 175.6L108.5 179.5L113.3 181.6L118.2 181.9L123 180.4L127.8 177.1L132.7 172.1L137.5 165.5L142.3 157.5L147.2 148.3L152 138.1L156.8 127.2L161.7 115.7L166.5 104.1L171.3 92.6L176.2 81.5L181 71L185.8 61.4L190.7 53L195.5 45.9L200.3 40.4L205.2 36.5L210 34.4L214.8 34.1L219.7 35.6L224.5 38.9L229.3 43.9L234.2 50.5L239 58.5L243.8 67.7L248.7 77.9L253.5 88.8L258.3 100.3L263.2 111.9L268 123.4L272.8 134.5L277.7 145L282.5 154.6L287.3 163L292.2 170.1L297 175.6L301.8 179.5L306.7 181.6L311.5 181.9L316.3 180.4L321.2 177.1L326 172.1"/><path class="ax" d="M32 108L334 108"/><path class="ax" d="M36 26L36 190"/><text class="tl" x="84.3" y="27" text-anchor="middle">v<tspan class="ts" dy="3">1</tspan></text><text class="tl" x="148.8" y="27" text-anchor="middle">v<tspan class="ts" dy="3">2</tspan></text><text class="tl" x="213.2" y="27" text-anchor="middle">v<tspan class="ts" dy="3">3</tspan></text><path class="ln-m thin" d="M36 190L36 194"/><text class="ts" x="36" y="208" text-anchor="middle">0</text><path class="ln-m thin" d="M132.7 190L132.7 194"/><text class="ts" x="132.7" y="208" text-anchor="middle">180°</text><path class="ln-m thin" d="M229.3 190L229.3 194"/><text class="ts" x="229.3" y="208" text-anchor="middle">360°</text><path class="ln-m thin" d="M326 190L326 194"/><text class="ts" x="326" y="208" text-anchor="end">540°</text><path class="ln-m thin" d="M36 190L326 190"/><text class="tl" x="28" y="37" text-anchor="end">V₀</text><text class="tl" x="28" y="185" text-anchor="end">−V₀</text><text class="ts" x="27" y="112" text-anchor="end">0</text></svg><figcaption>The three phases, v₁ (solid), v₂ (dashed) and v₃ (dotted). Each reaches its peak one third of a cycle after the one before.</figcaption></figure>
:::

:::proof The three phase voltages add to zero
Write them as phasors: \(V\), \(V(\cos(-120^\circ) + j\sin(-120^\circ))\) and \(V(\cos 120^\circ + j\sin 120^\circ)\).

That is \(V\), \(V\left(-\tfrac12 - j\tfrac{\sqrt3}{2}\right)\) and \(V\left(-\tfrac12 + j\tfrac{\sqrt3}{2}\right)\).

The real parts add to \(V(1 - \tfrac12 - \tfrac12) = 0\). The imaginary parts add to \(V\left(-\tfrac{\sqrt3}{2} + \tfrac{\sqrt3}{2}\right) = 0\).

So the sum is zero at every instant: as arrows tip to tail, the three make a closed equilateral triangle.
:::

This has a remarkable consequence. If three equal loads are fed from the three phases, the three currents also add to zero, so **no return wire is needed** for the balance. Three wires then carry three times the power of a single-phase pair.

### Star and delta

The three loads can be joined in two ways.

:::def Phase and line quantities
A **phase** voltage or current is across or through one of the three loads (or windings). A **line** voltage is between two of the supply lines, and a line current flows in one supply line.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Left: star connection, three resistors joined at a common neutral point N, their other ends to lines L1, L2 and L3. Each resistor has the phase voltage across it and carries the line current. Right: delta connection, three resistors joined in a triangle with the lines at its corners. Each resistor has the full line voltage across it."><path class="ln" d="M84 106L84 85"/><path class="ln" d="M84 57L84 36"/><path class="fp s-ink sw1" d="M78 85L78 57L90 57L90 85Z"/><circle class="fp s-ink sw1" cx="84" cy="36" r="3.5"/><path class="ln" d="M84 106L65.6 116.5"/><path class="ln" d="M41.4 130.5L23 141"/><path class="fp s-ink sw1" d="M68.6 121.7L44.3 135.7L38.4 125.3L62.7 111.3Z"/><circle class="fp s-ink sw1" cx="23" cy="141" r="3.5"/><path class="ln" d="M84 106L102.4 116.5"/><path class="ln" d="M126.6 130.5L145 141"/><path class="fp s-ink sw1" d="M105.3 111.3L129.6 125.3L123.7 135.7L99.4 121.7Z"/><circle class="fp s-ink sw1" cx="145" cy="141" r="3.5"/><circle class="fi" cx="84" cy="106" r="3"/><text class="tl" x="84" y="24" text-anchor="middle">L1</text><text class="tl" x="14" y="160" text-anchor="middle">L2</text><text class="tl" x="154" y="160" text-anchor="middle">L3</text><text class="tl" x="84" y="134" text-anchor="middle">N</text><text class="tl tb" x="84" y="188" text-anchor="middle">star (Y)</text><path class="ln" d="M254 36L232.5 73.4"/><path class="ln" d="M218.5 97.6L197 135"/><path class="fp s-ink sw1" d="M237.7 76.4L223.7 100.6L213.3 94.6L227.3 70.4Z"/><path class="ln" d="M197 135L240 135"/><path class="ln" d="M268 135L311 135"/><path class="fp s-ink sw1" d="M240 129L268 129L268 141L240 141Z"/><path class="ln" d="M311 135L289.5 97.6"/><path class="ln" d="M275.5 73.4L254 36"/><path class="fp s-ink sw1" d="M284.3 100.6L270.3 76.4L280.7 70.4L294.7 94.6Z"/><circle class="fi" cx="254" cy="36" r="3"/><circle class="fi" cx="197" cy="135" r="3"/><circle class="fi" cx="311" cy="135" r="3"/><text class="tl" x="254" y="24" text-anchor="middle">L1</text><text class="tl" x="188" y="154" text-anchor="middle">L2</text><text class="tl" x="320" y="154" text-anchor="middle">L3</text><text class="tl tb" x="254" y="188" text-anchor="middle">delta (Δ)</text></svg><figcaption>The same three loads connected in star and in delta. In star each load has the phase voltage across it; in delta each has the line voltage.</figcaption></figure>
:::

In **star**, the line current is the phase current, but the line voltage is the difference of two phase voltages that are 120° apart. In **delta**, each load sits directly across two lines, so the phase voltage is the line voltage, but the line current splits between two loads.

:::proof Why the line voltage is root three times the phase voltage
In star, the voltage from line 1 to line 2 is \(\mathbf V_{L} = \mathbf V_1 - \mathbf V_2\).

With \(\mathbf V_1 = V\) and \(\mathbf V_2 = V(-\tfrac12 - j\tfrac{\sqrt3}{2})\): \(\mathbf V_L = V\left(\tfrac32 + j\tfrac{\sqrt3}{2}\right)\).

Its length is \(V\sqrt{\tfrac94 + \tfrac34} = V\sqrt3\).

For delta currents, look at one corner. By Kirchhoff's current law, the current in that line is the current leaving into one load minus the current arriving from the other load: the difference of two phase currents.

In a balanced load those two have the same size \(I\) and are 120° apart, so the line current is \(I\left(\tfrac32 + j\tfrac{\sqrt3}{2}\right)\) in size and angle, the same sum as for the voltages. So in a balanced delta the line current is \(\sqrt3\) times the phase current.
:::

:::key Balanced three-phase
| | star (Y) | delta (Δ) |
|---|---|---|
| line voltage \(V_L\) | \(\sqrt3\,V_{ph}\) | \(V_{ph}\) |
| line current \(I_L\) | \(I_{ph}\) | \(\sqrt3\,I_{ph}\) |

For **either** connection, the total real power is
\[P = 3V_{ph}I_{ph}\cos\varphi = \sqrt3\,V_LI_L\cos\varphi\]
The apparent power is \(\sqrt3 V_LI_L\) and the reactive power \(\sqrt3 V_LI_L\sin\varphi\).
:::

In the UK, 400 V is the line voltage of the low-voltage network and \(400/\sqrt3 = 230\,\mathrm{V}\) is its phase voltage, which is why a house, connected between one phase and neutral, receives 230 V. Large loads such as factory motors take all three phases. Homes are spread across the three phases to keep the load roughly balanced; any imbalance returns along the neutral.

:::eg Three 46 Ω heating elements are fed from a 400 V three-phase supply. Find the line current and total power in star and in delta. [8 marks]
**Star:** each element has \(V_{ph} = 400/\sqrt3 = 231\,\mathrm{V}\) [B1]
\(I_L = I_{ph} = 230.9/46 = 5.02\,\mathrm{A}\) [A1]
\(P = 3 \times 230.9^2/46 = 3.48\,\mathrm{kW}\) [M1] [A1]

**Delta:** each element has 400 V [B1]
\(I_{ph} = 400/46 = 8.70\,\mathrm{A}\), so \(I_L = \sqrt3 \times 8.70 = 15.1\,\mathrm{A}\) [A1]
\(P = 3 \times 400^2/46 = 10.4\,\mathrm{kW}\) [M1] [A1]

**Check.** The delta gives exactly three times the power, since each element has \(\sqrt3\) times the voltage and \(\sqrt3^2 = 3\). Motors are often started in star and then switched to delta to limit the starting current.
:::

:::eg A three-phase motor on 400 V delivers 15 kW to a pump with efficiency 0.90 and power factor 0.85. Find the line current. [4 marks]
**Input power:** \(P = 15/0.90 = 16.7\,\mathrm{kW}\) [B1]

**Current:** \(I_L = \dfrac{P}{\sqrt3\,V_L\cos\varphi}\) [M1] \(= \dfrac{16\,667}{\sqrt3 \times 400 \times 0.85} = 28.3\,\mathrm{A}\) [A1]

**Check.** Three phases at about 231 V and 28 A each carry \(3 \times 231 \times 28.3 = 19.6\,\mathrm{kV\,A}\), and \(19.6 \times 0.85 = 16.7\,\mathrm{kW}\). [B1]
:::

### Unbalanced loads and the neutral

When the three loads differ, the currents no longer cancel. The neutral wire of a star system carries the **phasor sum** of the three line currents and keeps each load at its own phase voltage.

:::eg Three resistive loads in star on a 400 V supply take 12 A, 8 A and 4 A from the three lines. Find the neutral current and the total power. [5 marks]
Each current is in phase with its own phase voltage, so they are 120° apart:

\[\mathbf I_N = 12 + 8\left(-\tfrac12 - j\tfrac{\sqrt3}{2}\right) + 4\left(-\tfrac12 + j\tfrac{\sqrt3}{2}\right) = 6 - j3.46\] [M1] [A1]

\(I_N = \sqrt{6^2 + 3.46^2} = 6.93\,\mathrm{A}\) [A1]

**Power:** \(P = V_{ph}(I_1 + I_2 + I_3) = 230.9 \times 24 = 5.54\,\mathrm{kW}\) [M1] [A1]. The \(\sqrt3\) formula needs a balanced load.

**Check.** With all three at 8 A the neutral current would be zero.
:::

:::warn A broken neutral
If the neutral breaks on an unbalanced system, the junction of the three loads shifts and the lightly loaded phases can receive far more than 230 V, damaging equipment. This is why the neutral is never fused on its own.
:::

A further advantage appears in [Transformers, motors and generators](#eng.motors): three-phase currents in three windings make a **rotating magnetic field**, which drives the simplest and toughest motors there are. And the total power of a balanced three-phase load is steady, not pulsing as in single phase, so a three-phase motor runs smoothly (see the stretch problem).

:::story The man who made a.c. calculable
In 1893, at the International Electrical Congress in Chicago, Charles Proteus Steinmetz presented a paper on complex quantities and their use in electrical engineering. His method let engineers replace much of the calculus of a.c. circuits with the algebra of this chapter, at a time when a.c. and d.c. supply were competing.
:::

## Electrical safety

Electricity is dangerous because the body conducts. A current through the body can stop the muscles you use to let go, disturb the rhythm of the heart and burn tissue. The UK Health and Safety Executive warns that contact with more than about 50 V a.c. can cause injury, and mains is 230 V rms with a 325 V peak. Water and large areas of skin contact lower the body's resistance and make it worse.

:::def Earthing
Connecting the exposed metal parts of an appliance to the earth, so that if a live wire touches the case, a large current flows to earth and blows the fuse, and the case does not stay at a dangerous voltage.
:::

:::def Fuse and circuit breaker
A fuse is a thin wire that melts and breaks the circuit when the current exceeds its rating; a circuit breaker does the same with a switch that can be reset. They protect **cables from overheating**.
:::

:::def Residual current device (RCD)
A device that compares the current in the live wire with the current returning in the neutral, and switches off quickly if they differ, because the difference is leaking to earth, possibly through a person. An RCD rated at no more than 30 mA limits the energy in this kind of shock.
:::

A UK flexible lead has a brown **live** wire, a blue **neutral** wire and a green-and-yellow **earth** wire. The fuse and the switch sit in the live wire, so that an open circuit leaves the appliance with no live parts inside.

:::note If someone has had an electric shock
Do not touch them while they may still be in contact with the supply, or you become part of the circuit. Switch off the power first if you can, and call 999. St John Ambulance's first-aid pages say what to do next; anyone who has had a shock should be checked medically even if they seem unharmed.
:::

A fuse does **not** protect a person well: a few hundred milliamps through someone is far too small to blow a 3 A fuse, but can kill. An RCD is the protection against that, though HSE points out that it cannot protect against every kind of shock: a person touching live and neutral together, with no path to earth, looks like any other load. Double-insulated appliances (marked with a square within a square) have no exposed metal that could become live and need no earth.

:::eg A 2.0 kW kettle and a 60 W lamp run from 230 V. Plugs can take a 3 A or 13 A fuse. Choose for each. Then estimate the current if a live wire touches the kettle's metal case, with an earth path of 1.0 Ω. [6 marks]
**Kettle:** \(I = 2000/230 = 8.70\,\mathrm{A}\) [M1], so a 13 A fuse [A1]

**Lamp:** \(I = 60/230 = 0.26\,\mathrm{A}\), so a 3 A fuse [B1]

**Earth fault:** \(I = 230/1.0 = 230\,\mathrm{A}\) [M1] [A1]. This blows the fuse almost at once.

**Why it matters.** With no earth, the case would stay live until someone touched it. If that person and their path to earth measured 2 kΩ, the current \(230/2000 = 115\,\mathrm{mA}\) would not blow any fuse, but an RCD would trip. [B1]
:::

:::warn Never work on the mains
Do not open, repair or wire anything connected to the mains. That is a job for a qualified person who isolates and tests the circuit first. All your experiments belong at 12 V d.c. or below, or low-voltage a.c. from a signal generator.
:::

:::board
Eduqas Electronics prints \(X_C\), \(X_L\), \(Z = \sqrt{R^2 + X^2}\) and \(f_0 = 1/(2\pi\sqrt{LC})\) in its Data Booklet.
:::

:::exam
- Draw the phasor diagram first. It tells you which voltages add and which cancel before any arithmetic.
- Keep \(X_L - X_C\) with its sign: it says whether the current lags or leads.
- State "lagging" or "leading" with every power factor.
- In three-phase questions, write down whether each voltage is line or phase before using \(\sqrt3\).
:::

:::eg Spot the error: a 400 V three-phase load takes 22 kW at power factor 0.80. Find the line current.
A student wrote this answer.

Line 1: phase voltage \(V_{ph} = 400/\sqrt3 = 231\,\mathrm{V}\)

Line 2: \(P = \sqrt3 V_{ph}I_L\cos\varphi\)

Line 3: \(I_L = \dfrac{22\,000}{\sqrt3 \times 231 \times 0.80} = 68.8\,\mathrm{A}\)

Line 1 is true but not needed. **Line 2 is wrong: \(\sqrt3\) has been used twice.** The formula \(\sqrt3 V_LI_L\cos\varphi\) takes the **line** voltage; with the phase voltage the total is \(3V_{ph}I_L\cos\varphi\). The method scores [M0], and the answer [A0].

Correct working: \(I_L = \dfrac{22\,000}{\sqrt3 \times 400 \times 0.80}\) [M1]

\(= 39.7\,\mathrm{A}\) [A1]

Check: \(3 \times 231 \times 39.7 \times 0.80 = 22.0\,\mathrm{kW}\).
:::

:::try Practice
Q: A voltage is \(v = 170\sin 377t\) volts. Find its rms value and frequency.
A: \(V = 170/\sqrt2 = 120\,\mathrm{V}\); \(f = 377/2\pi = 60\,\mathrm{Hz}\).
Q: Find the reactance of a 4.7 µF capacitor and of a 10 mH inductor at 1.0 kHz.
A: \(X_C = 1/(2\pi \times 1000 \times 4.7 \times 10^{-6}) = 33.9\,\Omega\). \(X_L = 2\pi \times 1000 \times 0.010 = 62.8\,\Omega\).
Q: A series circuit has R = 30 Ω, \(X_L = 60\,\Omega\), \(X_C = 20\,\Omega\) and 100 V supply. Find Z, the current, the phase and \(V_L\).
A: \(Z = \sqrt{30^2 + 40^2} = 50\,\Omega\), \(I = 2.0\,\mathrm{A}\), current lags by 53.1°, \(V_L = 120\,\mathrm{V}\).
Q: Find the resonant frequency of 10 mH and 100 nF in series, and the Q with 10 Ω.
A: \(f_0 = 1/(2\pi\sqrt{0.010 \times 10^{-7}}) = 5.03\,\mathrm{kHz}\); \(Q = 2\pi f_0L/R = 31.6\).
Q: A load takes 400 W from 230 V at a lagging power factor of 0.50. Find S, Q and the current.
A: \(S = 400/0.50 = 800\,\mathrm{V\,A}\), \(Q = \sqrt{800^2 - 400^2} = 693\,\mathrm{var}\), \(I = 800/230 = 3.48\,\mathrm{A}\).
Q: A load takes 2.0 A from 100 V with the current lagging by 60°. Find the mean, the largest and the smallest instantaneous power, and say what the smallest one means.
A: Mean \(100 \times 2.0 \times \cos 60^\circ = 100\,\mathrm{W}\). From \(p = VI[\cos\varphi - \cos(2\omega t - \varphi)]\), the largest is \(200(0.5 + 1) = 300\,\mathrm{W}\) and the smallest \(200(0.5 - 1) = -100\,\mathrm{W}\). Negative power means that energy is flowing back to the supply at that moment.
Q: Three 23 Ω resistors are connected in star to a 400 V supply. Find the line current and total power.
A: \(V_{ph} = 230.9\,\mathrm{V}\), \(I_L = 10.0\,\mathrm{A}\), \(P = 3 \times 230.9^2/23 = 6.96\,\mathrm{kW}\).
Q: Three 80 Ω resistors are connected in delta to a 400 V supply. Find the phase and line currents and the power.
A: \(I_{ph} = 5.0\,\mathrm{A}\), \(I_L = 8.66\,\mathrm{A}\), \(P = 3 \times 400^2/80 = 6.0\,\mathrm{kW}\).
Q: Impedances of \(3 + j4\) and \(5 - j12\) ohms are in series. Find the total and its angle.
A: \(8 - j8\): \(\lvert Z\rvert = 11.3\,\Omega\) at \(-45^\circ\) (current leads).
Q: A 2.0 kW load on 230 V, 50 Hz has a power factor of 0.60 lagging. What capacitor raises it to 1?
A: \(Q = 2000\tan(\cos^{-1}0.60) = 2.67\,\mathrm{kvar}\). \(C = 2667/(314 \times 230^2) = 160\,\mathrm{\mu F}\).
Q: A 2.0 kW heater and a motor taking 3.0 kV A at 0.60 lagging share a supply. Find the total apparent power and power factor.
A: \(P = 2.0 + 1.8 = 3.8\,\mathrm{kW}\), \(Q = 2.4\,\mathrm{kvar}\), \(S = 4.49\,\mathrm{kV\,A}\), power factor 0.85 lagging.
Q: A 100 Ω resistor and a coil of negligible resistance with \(X_L = 100\,\Omega\) are in parallel across 50 V. Find the supply current and its phase.
A: \(I_R = 0.50\,\mathrm{A}\), \(I_L = 0.50\,\mathrm{A}\) lagging by 90°: total \(0.71\,\mathrm{A}\) lagging by 45°.
Q: Resistive loads in star take 5.0 A, 5.0 A and nothing from the three lines. Find the neutral current.
A: Two phasors 120° apart and of equal length add to one of the same length: \(5.0\,\mathrm{A}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ The mains is 230 V rms at 50 Hz. State the peak voltage, the period and the angular frequency.
A: \(V_0 = 230\sqrt2 = 325\,\mathrm{V}\) [B1], \(T = 20\,\mathrm{ms}\) [B1], \(\omega = 314\,\mathrm{rad\,s^{-1}}\) [B1]
Q: [4 marks] ★ A 10 µF capacitor is connected across 230 V, 50 Hz. Calculate the current and state its phase relative to the voltage.
A: \(X_C = 1/(2\pi \times 50 \times 10^{-5})\) [M1] \(= 318\,\Omega\) [A1], \(I = 0.723\,\mathrm{A}\) [A1], leading the voltage by 90°. [B1]
Q: [6 marks] ★★ A coil draws 2.0 A from a 12 V d.c. supply and 1.2 A from a 12 V, 50 Hz a.c. supply. Find its resistance and inductance.
H: In d.c. the inductance has no effect in the steady state.
A: \(R = 12/2.0 = 6.0\,\Omega\) [B1]. \(Z = 12/1.2 = 10\,\Omega\) [B1]
\(X_L = \sqrt{10^2 - 6^2} = 8.0\,\Omega\) [M1] [A1]
\(L = 8.0/(2\pi \times 50) = 25.5\,\mathrm{mH}\) [M1] [A1]
Q: [7 marks] ★★ A 50 Ω resistor, a 0.20 H inductor and a 20 µF capacitor are in series across 100 V, 50 Hz. Find the impedance, current, phase and the capacitor voltage, and say whether the current leads or lags.
A: \(X_L = 62.8\,\Omega\), \(X_C = 159\,\Omega\) [B1] [B1]. \(Z = \sqrt{50^2 + 96.3^2} = 108.5\,\Omega\) [M1] [A1]. \(I = 0.921\,\mathrm{A}\) [A1]. The current leads by \(62.6^\circ\) [B1]. \(V_C = IX_C = 147\,\mathrm{V}\) [B1]
Q: [6 marks] ★★ A series circuit with a 25 mH inductor of resistance 12 Ω must resonate at 2.0 kHz. (a) Find the capacitance. (b) The stock holds 270 nF. Find the resonant frequency it gives. (c) Find the Q at 2.0 kHz.
A: (a) \(C = 1/((2\pi \times 2000)^2 \times 0.025)\) [M1] \(= 253\,\mathrm{nF}\) [A1]
(b) \(f_0 = 1/(2\pi\sqrt{0.025 \times 2.7 \times 10^{-7}})\) [M1] \(= 1.94\,\mathrm{kHz}\) [A1]
(c) \(Q = 2\pi \times 2000 \times 0.025/12\) [M1] \(= 26.2\) [A1]
Q: [8 marks] ★★★ A factory takes 30 kW from a 230 V, 50 Hz supply at power factor 0.65 lagging. Find the capacitance that raises it to 0.90, and the supply current before and after.
H: The real power does not change.
H: Find the two values of \(P\tan\varphi\) and subtract.
A: \(\varphi_1 = 49.5^\circ\), \(\varphi_2 = 25.8^\circ\) [B1]. \(Q_1 = 35.1\,\mathrm{kvar}\), \(Q_2 = 14.5\,\mathrm{kvar}\) [M1] [A1]. \(C = 20\,540/(314.2 \times 230^2)\) [M1] \(= 1.24\,\mathrm{mF}\) [A1]. Current: \(I = P/(V\cos\varphi)\) [M1] is 201 A before [A1] and 145 A after [A1].
Q: [7 marks] ★★★ A balanced star-connected load on a 400 V supply takes 24 kV A at a lagging power factor of 0.75. Find (a) the real power, (b) the line current, (c) the resistance and reactance of each phase.
H: In star, the phase voltage is \(400/\sqrt3\).
A: (a) \(P = 24 \times 0.75 = 18\,\mathrm{kW}\) [B1]
(b) \(I_L = 24\,000/(\sqrt3 \times 400)\) [M1] \(= 34.6\,\mathrm{A}\) [A1]
(c) \(Z = 230.9/34.64 = 6.67\,\Omega\) [M1] [A1]; \(R = Z \times 0.75 = 5.0\,\Omega\) [B1]; \(X = Z\sin\varphi = 4.41\,\Omega\) [B1]
Q: [7 marks] ★★★ A coil of 2.0 mH and resistance 5.0 Ω is in parallel with a capacitor in a radio stage, and resonates at 100 kHz. (a) Find the capacitance. (b) Find the dynamic resistance. (c) Find the Q and the bandwidth.
H: Use \(f_0 = 1/(2\pi\sqrt{LC})\), since Q is large.
A: (a) \(C = 1/((2\pi \times 10^5)^2 \times 0.0020)\) [M1] \(= 1.27\,\mathrm{nF}\) [A1]
(b) \(R_D = L/(rC) = 0.0020/(5.0 \times 1.27 \times 10^{-9})\) [M1] \(= 316\,\mathrm{k\Omega}\) [A1]
(c) \(Q = 2\pi \times 10^5 \times 0.0020/5.0\) [M1] \(= 251\) [A1]; bandwidth \(10^5/251 = 398\,\mathrm{Hz}\) [B1]
Q: [6 marks] ★★ A site on 400 V three-phase has a balanced 24 kW heating load and a balanced motor load of 30 kV A at 0.80 lagging. Find the total apparent power, the line current and the power factor.
H: Add the real powers and the reactive powers separately.
A: \(P = 24 + 24 = 48\,\mathrm{kW}\) [B1], \(Q = 30 \times 0.60 = 18\,\mathrm{kvar}\) [B1]
\(S = \sqrt{48^2 + 18^2} = 51.3\,\mathrm{kV\,A}\) [M1] [A1]
\(I_L = 51\,260/(\sqrt3 \times 400) = 74.0\,\mathrm{A}\) [A1], power factor \(48/51.3 = 0.94\) lagging [B1]
Q: [5 marks] ★★ A metal-cased drill has its earth wire broken and a live wire touching the case. Explain what happens when it is used, and why an RCD on the circuit would help when the fuse would not.
A: The case is at mains voltage, but no large current flows because there is no earth path, so the fuse does not blow. [B1] A person touching the case completes a path to earth and receives a shock. [B1] The current through a person, tens or hundreds of milliamps, is far below the fuse rating. [B1] The RCD detects that live and neutral currents differ, [B1] and switches off within a fraction of a second once the leakage passes its rating of about 30 mA. [B1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ A series circuit has R = 5.0 Ω, L = 10 mH and C = 4.0 µF. (a) Show that the voltage across the capacitor at resonance is \(Q\) times the supply voltage, with \(Q = \frac1R\sqrt{L/C}\). (b) Find the capacitor voltage for a 10 V supply, and the frequency at which it happens.
H: At resonance the current is \(V/R\), and \(V_C = IX_C\).
A: (a) \(I = V/R\), \(X_C = 1/(\omega_0 C)\) with \(\omega_0 = 1/\sqrt{LC}\) [M1], so \(X_C = \sqrt{L/C}\) [A1] and \(V_C = IX_C = \dfrac{V}{R}\sqrt{\dfrac LC} = QV\) [A1]
(b) \(Q = \frac15\sqrt{0.010/4 \times 10^{-6}} = 10\) [M1], so \(V_C = 100\,\mathrm{V}\) [A1] at \(f_0 = 1/(2\pi\sqrt{LC}) = 796\,\mathrm{Hz}\) [B1]
Q: [6 marks] ★★★ A balanced three-phase load has phase voltages \(v_k = V_0\sin(\omega t - 2\pi k/3)\) and phase currents \(i_k = I_0\sin(\omega t - 2\pi k/3 - \varphi)\), for k = 0, 1, 2. Show that the total instantaneous power is constant.
H: Use the product formula on each \(v_ki_k\).
H: The three cosines with angle \(2\omega t - 4\pi k/3 - \varphi\) are equally spaced.
A: \(v_ki_k = \tfrac12 V_0I_0\left[\cos\varphi - \cos\left(2\omega t - \tfrac{4\pi k}{3} - \varphi\right)\right]\) [M1] [A1]
Summing over k, the first term gives \(\tfrac32 V_0I_0\cos\varphi\) [B1]
The three cosines are phasors spaced \(240^\circ\) apart, which is the same set as \(120^\circ\) apart [M1], so they sum to zero [A1]
So \(p = \tfrac32 V_0I_0\cos\varphi\), independent of time. [B1]
:::

:::quiz
? Across a series circuit, V R = 3 V and V L = 4 V. The supply voltage is
- 7 V, the sum of the parts
+ 5 V, by the right-angled triangle
- 1 V, the difference of the parts
- 3.5 V, the average of the two
> The two are 90° apart, so they add as arrows: √(3² + 4²) = 5.

? In a capacitor on an a.c. supply, the current
- lags the voltage by 90°
- is in phase with the voltage
+ leads the voltage by 90°
- is in antiphase with the voltage
> CIVIL: in a capacitor, I comes before V.

? The frequency of the supply to an inductor is doubled. Its reactance
+ doubles
- halves
- stays the same
- is multiplied by four
> X L = 2πfL is proportional to f.

? At the resonant frequency of a series RLC circuit,
- the impedance is greatest and the current least
- the voltage across R is zero
- the current lags the supply by 90°
+ the impedance equals R and the current is greatest
> X L and X C cancel. The voltages across L and C are still large, but opposite.

? At resonance, a coil and capacitor in parallel draw from the supply
+ a small current, because their currents nearly cancel
- a large current, because their impedance is small
- no current at all, whatever the coil resistance
- a current that lags the voltage by 90°
> The two branch currents are almost opposite. What is left is V/R D, with R D large; the currents circulating inside are about Q times bigger.

? A transformer supplies a load of 5 kW at power factor 0.5. Its rating must be at least
- 5 kV A
- 2.5 kV A
+ 10 kV A
- 7.5 kV A
> S = P/cos φ = 10 kV A.

? A capacitor added across a motor to correct its power factor
- reduces the real power the motor takes
+ reduces the supply current
- reduces the motor current
- increases the reactive power from the supply
> The motor behaves as before. The capacitor supplies the reactive power locally, so the supply cable carries less current.

? A UK three-phase supply has a line voltage of 400 V. The voltage from one line to neutral is about
- 400 V
- 693 V
- 133 V
+ 231 V
> V ph = V L/√3 = 231 V, the 230 V mains in homes.

? An RCD trips when
+ the live and neutral currents differ by more than its rating
- the current exceeds 13 A
- the earth wire is broken
- the voltage rises above 230 V
> A difference means current is leaking to earth, perhaps through a person.
:::

:::checklist What you can now do
- [ ] I can use rms values, frequency and phase difference for sinusoids.
- [ ] I can calculate \(X_C\), \(X_L\) and the impedance of a series circuit.
- [ ] I can draw phasor diagrams and use \(j\) to add voltages and impedances.
- [ ] I can analyse a series RLC circuit, including resonance, Q and bandwidth.
- [ ] I can calculate real, reactive and apparent power and power factor, and size a correction capacitor.
- [ ] I can explain three-phase supply and use \(V_L = \sqrt3 V_{ph}\) and \(P = \sqrt3 V_LI_L\cos\varphi\) in star and delta.
- [ ] I can explain why mains is dangerous and what earthing, fuses and RCDs each protect against.
:::

## Limits of the model

- Real supplies are not perfect sine waves. Electronic loads draw spiky currents made of **harmonics**, which this chapter's power factor does not describe (see [Signals, conversion and communication](#eng.signals) for waveforms as sums of sines).
- Resistance rises with frequency in wires, and capacitors and inductors have losses, so real \(Q\) values are lower.
- Three-phase loads are rarely perfectly balanced. Unbalanced systems need each phase solved separately.
- Switching a.c. circuits on gives short transient currents that the steady phasor method ignores.

:::recap
- rms \(= \) peak \(/\sqrt2\) for sinusoids. UK mains: 230 V rms, 325 V peak, 50 Hz.
- CIVIL: current leads voltage in a capacitor by 90°, lags in an inductor by 90°.
- \(X_L = 2\pi fL\), \(X_C = 1/(2\pi fC)\); series \(Z = \sqrt{R^2 + (X_L - X_C)^2}\); in j form \(Z = R + j(\omega L - 1/\omega C)\).
- Resonance at \(f_0 = 1/(2\pi\sqrt{LC})\): series \(Z = R\) (smallest), \(V_L = V_C = QV\) with \(Q = 2\pi f_0L/R\), bandwidth \(f_0/Q\); parallel coil and capacitor \(Z = R_D = L/(rC)\) (largest).
- Complex power \(\mathbf S = \mathbf V\mathbf I^* = P + jQ\). Add real and reactive powers of separate loads, never apparent powers.
- \(P = VI\cos\varphi\) (W), \(Q = VI\sin\varphi\) (var), \(S = VI\) (V A), \(S^2 = P^2 + Q^2\).
- Correct lagging power factor with a parallel capacitor \(C = P(\tan\varphi_1 - \tan\varphi_2)/(\omega V^2)\).
- Three-phase: \(P = \sqrt3 V_LI_L\cos\varphi\); star \(V_L = \sqrt3V_{ph}\); delta \(I_L = \sqrt3 I_{ph}\).
- Fuses and earthing protect against overload and live cases; RCDs protect people from current leaking to earth.
:::

:::links
- watch: [Electrical engineering](https://www.khanacademy.org/science/electrical-engineering) · Khan Academy · a.c. circuit analysis and phasors
- explore: [Circuit construction kit: a.c.](https://phet.colorado.edu/en/simulations/circuit-construction-kit-ac) · PhET · build series circuits and watch voltage and current in time
- explore: [Falstad circuit simulator](https://www.falstad.com/circuit/) · try resonance and filters with live graphs
- practise: [Isaac Science](https://isaacscience.org/) · problems on a.c. power and circuits, with hints
- read: [Ultimate Electronics](https://ultimateelectronicsbook.com/) · free chapters on phasors and impedance
- watch: [The Engineering Mindset](https://theengineeringmindset.com/) · animated explanations of three-phase and power factor

Links checked 23 December 2026.
:::

Next: [Transformers, motors and generators](#eng.motors)

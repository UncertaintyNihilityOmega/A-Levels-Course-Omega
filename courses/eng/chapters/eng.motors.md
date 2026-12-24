@chapter eng.motors
@title Transformers, motors and generators
@level a2
@paper First-year degree: electrical machines · BTEC Unit 1 (C2) · H404 section 6.4b (outputs)
@time 9–11 hours
@summary Transformers change voltage, motors turn electricity into motion and generators turn motion back into electricity. You will model each one, find a motor's operating point, choose a motor and gearbox for a job, and control speed with pulse width modulation and an H-bridge.

:::why
Motors run fans, pumps, washing machines, electric cars and robots, and transformers sit between every power station and every socket. Choosing and driving a motor is one of the most common jobs a young engineer meets, and it needs only a few equations used carefully.
:::

## Before you start

You need the force on a current from [Magnetic fields](#phys.magnetic), induced e.m.f. from [Electromagnetic induction](#phys.induction), rms values from [Alternating currents](#phys.ac), torque and power from [Rotating machinery](#eng.rotation), and three-phase power from [AC circuits, power and three-phase](#eng.acpower).

:::try Warm-up
Q: (#phys.induction) The flux through a coil of 200 turns falls by 3.0 mWb in 0.10 s. Find the average induced e.m.f.
A: \(\mathcal{E} = N\,\Delta\Phi/\Delta t = 200 \times 0.0030/0.10 = 6.0\,\mathrm{V}\).
Q: (#eng.rotation) A shaft delivers 10 N m at 1500 rev/min. Find its power.
A: \(\omega = 1500 \times 2\pi/60 = 157\,\mathrm{rad\,s^{-1}}\), so \(P = T\omega = 1.57\,\mathrm{kW}\).
Q: (#eng.acpower) A balanced three-phase load takes 10 A per line at 400 V and power factor 0.80. Find its real power.
A: \(P = \sqrt3 \times 400 \times 10 \times 0.80 = 5.54\,\mathrm{kW}\).
:::

## The transformer

Two coils are wound on one iron core. An alternating current in the first, the **primary**, makes an alternating flux in the core. That changing flux passes through the second, the **secondary**, and induces a voltage in it. No current crosses from one to the other.

:::def Transformer
Two or more coils linked by a common magnetic flux, usually in an iron core, which transfers alternating electrical energy from one circuit to another, changing the voltage and current in the ratio of the turns.
:::

The same flux \(\Phi\) threads every turn of both coils, so each turn has the same induced e.m.f. \(\mathrm d\Phi/\mathrm dt\). More turns means more volts.

:::formula Ideal transformer
\[\frac{V_s}{V_p} = \frac{N_s}{N_p} \qquad \frac{I_s}{I_p} = \frac{N_p}{N_s} \qquad V_pI_p = V_sI_s\]
\(V\) and \(I\) are rms values, \(N\) the number of turns, p primary, s secondary. A **step-up** transformer has \(N_s > N_p\); a **step-down** one has \(N_s < N_p\).
:::

The current ratio is upside down because energy is conserved: a transformer that raises the voltage must lower the current.

:::eg A mains transformer has 920 primary turns and feeds a 12 V, 60 VA heater from 230 V. Find the secondary turns and both currents, assuming it is ideal. [5 marks]
**Turns:** \(N_s = 920 \times \dfrac{12}{230} = 48\) [M1] [A1]

**Secondary current:** \(I_s = 60/12 = 5.0\,\mathrm{A}\) [B1]

**Primary current:** \(I_p = 60/230 = 0.26\,\mathrm{A}\) [M1] [A1]

**Check.** \(230 \times 0.261 = 12 \times 5.0 = 60\,\mathrm{W}\). The secondary current is about 19 times the primary current, so its wire needs about 19 times the cross-section (a little over 4 times the diameter).
:::

### The flux a core needs

:::proof The transformer e.m.f. equation
Let the flux in the core be \(\Phi = \Phi_{\max}\sin\omega t\).

Faraday's law gives each coil of \(N\) turns the e.m.f. \(e = N\,\mathrm d\Phi/\mathrm dt = N\omega\Phi_{\max}\cos\omega t\).

Its peak is \(N\omega\Phi_{\max} = 2\pi fN\Phi_{\max}\).

Dividing by \(\sqrt2\) gives the rms value \(E = \dfrac{2\pi}{\sqrt2}fN\Phi_{\max} = 4.44\,fN\Phi_{\max}\).
:::

:::formula E.m.f. equation
\[V \approx 4.44\,f\,N\,\Phi_{\max} = 4.44\,f\,N\,B_{\max}A\]
\(A\) is the cross-section of the core and \(B_{\max}\) the peak flux density, limited by the iron to roughly 1.2–1.7 T in typical power transformers.
:::

:::eg The primary above (920 turns, 230 V, 50 Hz) is on a core of cross-section 9.0 cm². Find the peak flux and flux density. [4 marks]
\(\Phi_{\max} = \dfrac{230}{4.44 \times 50 \times 920}\) [M1] \(= 1.13 \times 10^{-3}\,\mathrm{Wb}\) [A1]

\(B_{\max} = \dfrac{1.126 \times 10^{-3}}{9.0 \times 10^{-4}} = 1.25\,\mathrm{T}\) [M1] [A1]

**Decision.** This is below saturation (the point where the iron can carry hardly any more flux) for ordinary transformer steel. A smaller core would need more turns, or it would saturate and draw a large current.
:::

Notice that the voltage fixes the flux, whatever the load. When the secondary supplies current, the primary automatically draws more current to cancel the secondary's effect on the flux.

:::warn A transformer does not work on d.c.
A steady current makes a steady flux, so nothing is induced in the secondary. Worse, nothing now limits the primary current except the small resistance of its winding, so a mains transformer fed with d.c. overheats and can burn out.
:::

### Reflected impedance

A load of impedance \(Z\) on the secondary draws \(I_s = V_s/Z\). Seen from the primary, the circuit looks like

\[Z' = \frac{V_p}{I_p} = \left(\frac{N_p}{N_s}\right)^2 Z\]

because the voltage scales up by \(N_p/N_s\) and the current down by the same ratio. An 8 Ω loudspeaker behind a 10 : 1 transformer looks like \(800\,\Omega\) to the amplifier, which is how a transformer can **match** a load to a source for maximum power.

### Losses and efficiency

:::def Copper, eddy current and hysteresis losses
**Copper loss**: heating \(I^2R\) in the windings. **Eddy current loss**: currents induced in the iron core itself, which heat it. **Hysteresis loss**: energy used each cycle to reverse the magnetism of the core.
:::

| Loss | Grows with | Reduced by |
|---|---|---|
| copper | current squared (load) | thick copper wire, short windings |
| eddy current | voltage and frequency | **laminations** (thin insulated sheets), or ferrite (an iron-based ceramic that hardly conducts) at high frequency |
| hysteresis | frequency and flux density | soft magnetic materials with a narrow magnetisation loop |

Together the last two are the **iron** (or core) loss. At a fixed voltage and frequency it is nearly the same at any load, even zero load. Copper loss rises with the square of the load.

:::formula Transformer efficiency
\[\eta = \frac{P_{out}}{P_{out} + P_{\text{iron}} + P_{\text{copper}}}\]
If the load is a fraction \(x\) of full load, the copper loss is \(x^2P_{\text{cu,full}}\).
:::

At what load is the efficiency greatest? The answer is short enough to remember: **where the copper loss equals the iron loss**.

:::proof The most efficient load
At a fraction \(x\) of full load the output is \(xP\), where \(P\) is the full-load output power. The efficiency is
\[\eta = \frac{xP}{xP + P_i + x^2P_c} = \frac{P}{P + \dfrac{P_i}{x} + xP_c}\]
with iron loss \(P_i\) and full-load copper loss \(P_c\).

\(P\) is fixed, so \(\eta\) is greatest when \(f = \dfrac{P_i}{x} + xP_c\) is smallest.

Differentiate: \(\dfrac{\mathrm df}{\mathrm dx} = -\dfrac{P_i}{x^2} + P_c = 0\), so \(x^2P_c = P_i\): copper loss equals iron loss.

The second derivative, \(2P_i/x^3\), is positive, so this is a minimum of the loss term and a maximum of \(\eta\).
:::

:::eg A 100 kV A distribution transformer has an iron loss of 250 W and a full-load copper loss of 1200 W. Find its efficiency at full load and at half load, both at unity power factor, and the load that gives the greatest efficiency. [8 marks]
**Full load:** \(\eta = \dfrac{100\,000}{100\,000 + 250 + 1200} = 98.6\%\) [M1] [A1]

**Half load:** copper loss \(= 0.5^2 \times 1200 = 300\,\mathrm{W}\) [B1]; \(\eta = \dfrac{50\,000}{50\,550} = 98.9\%\) [A1]

**Best load.** Efficiency is greatest when copper loss equals iron loss: [M1]
\(x^2 \times 1200 = 250\), so \(x = 0.456\), that is 45.6 kV A [A1]
\(\eta = \dfrac{45\,640}{45\,640 + 500} = 98.9\%\) [M1] [A1]

**Meaning.** A network transformer spends most of its day well below full load, so designers put the efficiency peak there.
:::

### Why the grid uses high voltages

For a given power, raising the voltage lowers the current, and line loss goes as current squared. National Grid's transmission system runs at 400 kV and 275 kV.

:::eg 100 MW is sent along a three-phase line of 2.0 Ω resistance per wire at unity power factor. Compare the losses at 33 kV and at 400 kV. [5 marks]
**Current:** \(I = \dfrac{P}{\sqrt3\,V}\) [M1]: 1750 A at 33 kV and 144 A at 400 kV. [A1] [A1]

**Loss:** \(3I^2R\): 18.4 MW at 33 kV [A1], and 0.125 MW at 400 kV. [A1]

**Meaning.** Raising the voltage about twelve times cuts the loss by the square, about 147 times. Transformers make this possible, and that is why the grid is a.c.
:::

### Measuring the losses

Engineers split a transformer's losses with two tests, each done in a laboratory by trained staff.

- **Open-circuit test.** Rated voltage on the primary, nothing on the secondary. The flux is normal, so the iron loss is normal; the current is tiny, so the copper loss hardly counts. The wattmeter reads the **iron loss**.
- **Short-circuit test.** The secondary is shorted and the primary voltage raised from zero, to only a few per cent of rated value, until rated current flows. The flux is tiny, so there is almost no iron loss. The wattmeter reads the **full-load copper loss**.

:::eg A 1.0 kV A, 230 V transformer reads 18 W in its open-circuit test and 32 W in its short-circuit test at 4.35 A. Find its efficiency at full load and power factor 0.90, and the total winding resistance seen from the primary. [5 marks]
**Output:** \(1000 \times 0.90 = 900\,\mathrm W\) [B1]

**Efficiency:** \(\dfrac{900}{900 + 18 + 32} = 94.7\%\) [M1] [A1]

**Resistance:** \(32 = I^2R\), so \(R = 32/4.35^2 = 1.69\,\Omega\) [M1] [A1]

**Check.** Neither test needed a 1 kW load, which is why they are used on very large transformers.
:::

## The d.c. motor

A wire carrying a current in a magnetic field feels a force, \(F = BIL\), from [Magnetic fields](#phys.magnetic). Bend the wire into a coil and the two sides feel forces in opposite directions, which turn it.

:::html
<figure class="fig small"><svg viewBox="0 0 340 210" role="img" aria-label="A coil seen end on between a north pole on the left and a south pole on the right. The magnetic field B points from left to right. The left side of the coil carries current into the page and is pushed down; the right side carries current out of the page and is pushed up. The two forces turn the coil anticlockwise."><rect class="f1 s-ink sw1" x="10" y="56" width="38" height="100"/><rect class="f2 s-ink sw1" x="292" y="56" width="38" height="100"/><text class="tl tb" x="29" y="111" text-anchor="middle">N</text><text class="tl tb" x="311" y="111" text-anchor="middle">S</text><path class="ln-m thin" d="M58 64L282 64" marker-end="url(#ahs)"/><path class="ln-m thin" d="M58 148L282 148" marker-end="url(#ahs)"/><text class="tl" x="170" y="58" text-anchor="middle">field B</text><path class="ln thick" d="M120 106L220 106"/><circle class="fp s-ink sw1" cx="120" cy="106" r="11"/><path class="ln sw2" d="M114 100L126 112M126 100L114 112"/><circle class="fp s-ink sw1" cx="220" cy="106" r="11"/><circle class="fi" cx="220" cy="106" r="3.5"/><path class="c1 sw3" d="M120 118L120 184" marker-end="url(#ahs)"/><text class="tl" x="106" y="176" text-anchor="end">F</text><path class="c1 sw3" d="M220 94L220 28" marker-end="url(#ahs)"/><text class="tl" x="234" y="40">F</text><path class="c2 sw2" d="M184 82A28 28 0 0 0 148 90" marker-end="url(#ahs)"/><text class="tl" x="150" y="76" text-anchor="middle">turns</text><text class="tl" x="92" y="100" text-anchor="end">I in</text><text class="tl" x="248" y="130">I out</text></svg><figcaption>A motor seen end on. The current in each side of the coil is at right angles to the field, so each side feels a force F = BIL per turn. The forces are opposite and form a turning couple.</figcaption></figure>
:::

A coil of \(N\) turns, area \(A\), gives a torque of about \(NBAI\) when its plane lies along the field, and none when it is at right angles. A **commutator**, a split ring on the shaft touched by sliding **brushes**, reverses the current in each coil every half turn so the push is always the same way round. Real motors have many coils spread round the **rotor** (the part that turns), so the torque is nearly steady and simply proportional to current.

:::def Commutator and brushes
A segmented ring on a motor's shaft, with stationary carbon contacts (brushes) pressing on it, which switches the current into the rotating coils so that the torque always acts in the same direction.
:::

As the rotor turns, its coils cut the field, so an e.m.f. is induced in them. By Lenz's law it opposes the supply.

:::def Back e.m.f.
The voltage induced in a motor's windings because they turn in a magnetic field. It opposes the supply voltage and is proportional to the angular speed: \(E = K\omega\).
:::

:::formula The d.c. motor equations
\[T = K I \qquad E = K\omega \qquad V = E + IR\]
\(K\) is the **motor constant**, \(R\) the winding resistance, \(\omega\) in \(\mathrm{rad\,s^{-1}}\). \(T\) is the torque produced inside the motor; friction torque \(T_f\) is subtracted to give the torque at the shaft.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 150" role="img" aria-label="Equivalent circuit of a d.c. motor: the supply voltage V drives a current I through the winding resistance R and into the motor, which behaves as a source of back e.m.f. E opposing the current. V equals E plus I R."><path class="ln" d="M46 30L46 63"/><path class="ln" d="M46 89L46 122"/><circle class="fp s-ink sw1" cx="46" cy="76" r="13"/><path class="ln thin" d="M42 69.5h8M46 65.5v8M42 82.5h8"/><path class="ln" d="M46 30L105 30"/><path class="ln" d="M137 30L196 30"/><rect class="fp s-ink sw1" x="105" y="23.5" width="32" height="13"/><path class="ln" d="M196 30L268 30"/><path class="ln" d="M268 30L268 58"/><path class="ln" d="M268 94L268 122"/><path class="ln" d="M46 122L268 122"/><circle class="fm s-ink sw2" cx="268" cy="76" r="18"/><text class="tl tb" x="268" y="81" text-anchor="middle">M</text><path class="c1 sw2" d="M62 30L80 30" marker-end="url(#ahs)"/><text class="tl" x="72" y="22" text-anchor="middle">I</text><text class="tl" x="121" y="17" text-anchor="middle">R</text><text class="tl" x="26" y="81" text-anchor="end">V</text><path class="c2 sw2" d="M236 100L236 52" marker-end="url(#ahs)"/><text class="tl" x="228" y="68" text-anchor="end">E</text></svg><figcaption>The model of a d.c. motor: a winding resistance in series with a back e.m.f. E = Kω that the spinning rotor generates.</figcaption></figure>
:::

:::proof Why one constant K does both jobs
Suppose the torque constant is \(K_t\) (so \(T = K_tI\)) and the voltage constant \(K_e\) (so \(E = K_e\omega\)).

Electrical power pushed against the back e.m.f. is \(EI\). It is not lost as heat in the winding, which is already counted in \(I^2R\).

By conservation of energy it must appear as mechanical power developed by the rotor, \(T\omega\).

So \(K_e\omega I = K_tI\omega\), and therefore \(K_e = K_t = K\).

The units agree: \(\mathrm{V\,s\,rad^{-1}}\) is the same as \(\mathrm{N\,m\,A^{-1}}\), since \(\mathrm{V\,A\,s} = \mathrm J = \mathrm{N\,m}\).
:::

### Torque against speed

Combine the equations at a fixed supply voltage. The current is \(I = (V - K\omega)/R\), so

\[T_{\text{shaft}} = \frac{K(V - K\omega)}{R} - T_f\]

This is a **straight line** of torque against speed, falling with gradient \(-K^2/R\). Its two ends have names.

:::def Stall torque and no-load speed
The stall torque is the torque at zero speed, where the current is \(V/R\). The no-load speed is the speed when the shaft torque is zero, where the motor only overcomes its own friction.
:::

The main example motor of this chapter: a 12 V motor with \(R = 2.0\,\Omega\), \(K = 0.050\,\mathrm{N\,m\,A^{-1}}\) and friction torque \(T_f = 0.010\,\mathrm{N\,m}\). Its data sheet gives a continuous current rating of 2.0 A.

:::eg Find the stall current and stall torque, the no-load current and the no-load speed of the example motor. [6 marks]
**Stall** (\(\omega = 0\), so no back e.m.f.): \(I = 12/2.0 = 6.0\,\mathrm{A}\) [B1]
\(T_s = 0.050 \times 6.0 - 0.010 = 0.29\,\mathrm{N\,m}\) [M1] [A1]

**No load:** the current only supplies friction, \(I_0 = T_f/K = 0.20\,\mathrm{A}\) [B1]
\(E = 12 - 0.20 \times 2.0 = 11.6\,\mathrm{V}\) [M1]
\(\omega_0 = E/K = 232\,\mathrm{rad\,s^{-1}} = 2220\,\mathrm{rev/min}\) [A1]

**Check.** The stall current is three times the 2.0 A rating: the motor must not be held still on full voltage for long.
:::

### Finding the operating point

A motor does not choose its speed: the load does. It runs where the torque the motor can give equals the torque the load needs.

:::def Operating point
The speed and torque at which a motor's torque–speed line crosses the load's torque–speed curve. There the motor is neither speeding up nor slowing down.
:::

A **constant torque** load, such as a hoist, needs the same torque at any speed. A **fan** or pump needs torque proportional to speed squared, \(T_L = c\omega^2\), because it pushes air at a speed proportional to \(\omega\) with a force proportional to speed squared.

:::plot The example motor on 12 V, a constant load of 0.06 N m (dashed) and a fan needing 2.0 × 10⁻⁶ω² N m. Each load sets its own operating point where it crosses the motor line.
--f "0.29-0.00125*x+0*sqrt(232-x)" --f "0.000002*x**2+0*sqrt(232-x)" --label "motor" --label "fan load" --x 0 320 --y 0 0.36 --hline 0.06 --pt "184,0.06,hoist@ne" --pt "180,0.065,fan@nw" --pt "0,0.29,stall 0.29@ne" --legend tr --xlabel "speed / rad s⁻¹" --ylabel "torque / N m" --alt "A straight line falls from 0.29 newton metres at zero speed to zero at 232 radians per second. A dashed horizontal line marks the constant load of 0.06 newton metres, crossing at 184 radians per second. A rising curve for the fan crosses the motor line at about 180 radians per second."
:::

:::eg The example motor drives (a) a hoist needing 0.06 N m and (b) a fan needing \(2.0 \times 10^{-6}\omega^2\) N m. Find the speed and current in each case. [8 marks]
**(a)** Current: the motor torque must cover load and friction: \(I = (0.060 + 0.010)/0.050 = 1.40\,\mathrm{A}\) [M1] [A1]
\(\omega = (12 - 1.40 \times 2.0)/0.050 = 184\,\mathrm{rad\,s^{-1}} = 1760\,\mathrm{rev/min}\) [M1] [A1]

**(b)** Set motor torque equal to fan torque: \(0.29 - 0.00125\omega = 2.0 \times 10^{-6}\omega^2\) [M1]
Solving the quadratic gives \(\omega = 180\,\mathrm{rad\,s^{-1}}\) [A1] (the negative root has no meaning)
Fan torque \(= 0.065\,\mathrm{N\,m}\), so \(I = (0.0649 + 0.010)/0.050 = 1.50\,\mathrm{A}\) [M1] [A1]

**Check.** Both currents are within the 2.0 A rating.
:::

### Power, efficiency and losses

Electrical power goes in as \(P_{in} = VI\). It leaves as useful mechanical power \(P_{out} = T_{\text{shaft}}\,\omega\), heat in the winding \(I^2R\), and friction \(T_f\,\omega\).

:::eg Find the power balance and efficiency of the example motor lifting with a load of 0.060 N m. [5 marks]
\(P_{in} = 12 \times 1.40 = 16.8\,\mathrm{W}\) [B1]

\(P_{out} = 0.060 \times 184 = 11.0\,\mathrm{W}\) [B1]

Copper loss \(1.40^2 \times 2.0 = 3.92\,\mathrm{W}\), friction \(0.010 \times 184 = 1.84\,\mathrm{W}\) [B1] [B1]

\(\eta = 11.04/16.8 = 66\%\) [B1]

**Check.** \(11.04 + 3.92 + 1.84 = 16.8\,\mathrm{W}\). Nothing is missing.
:::

Three points on the line are special.

- **At stall** the motor gives its largest torque but no output power, since \(\omega = 0\). All the input, \(12 \times 6.0 = 72\,\mathrm{W}\), heats the winding. Efficiency is zero.
- **At no load** the speed is greatest and the output power is again zero.
- **Output power is greatest at half the no-load speed,** where the torque is half the stall torque.

:::proof Maximum power is at half the no-load speed
The shaft torque on the line is \(T = T_s\left(1 - \dfrac{\omega}{\omega_0}\right)\).

So the output power is \(P = T\omega = T_s\left(\omega - \dfrac{\omega^2}{\omega_0}\right)\).

Then \(\dfrac{\mathrm dP}{\mathrm d\omega} = T_s\left(1 - \dfrac{2\omega}{\omega_0}\right) = 0\) at \(\omega = \omega_0/2\).

The second derivative is negative, so this is a maximum, with \(P_{\max} = \tfrac14 T_s\omega_0\).
:::

For the example motor, \(P_{\max} = \tfrac14 \times 0.29 \times 232 = 16.8\,\mathrm{W}\), but it takes 3.1 A, over the rating, and runs at only 45% efficiency. You can run there briefly, not for long.

:::key Where a motor should run
Maximum **efficiency** comes at a high speed and a modest torque; maximum **power** at half speed; maximum **torque** at stall. Continuous working points should be within the current rating, usually on the fast side of half speed.
:::

:::proof The most efficient current
Friction torque \(T_f = KI_0\), so shaft torque is \(K(I - I_0)\) and speed \(E/K\): \(P_{out} = E(I - I_0) = (V - IR)(I - I_0)\).

Dividing by \(VI\), and writing the stall current \(I_s = V/R\): \(\eta = \left(1 - \dfrac{I}{I_s}\right)\left(1 - \dfrac{I_0}{I}\right)\).

Expanding: \(\eta = 1 + \dfrac{I_0}{I_s} - \dfrac{I}{I_s} - \dfrac{I_0}{I}\).

\(\mathrm d\eta/\mathrm dI = -1/I_s + I_0/I^2 = 0\) at \(I = \sqrt{I_0I_s}\).

Substituting back gives \(\eta_{\max} = \left(1 - \sqrt{I_0/I_s}\right)^2\).
:::

For this motor the best current is \(\sqrt{0.2 \times 6.0} = 1.10\,\mathrm{A}\), and \(\eta_{\max} = 67\%\). The hoist's 1.40 A is close to it.

### Starting

At the instant of switch-on the rotor is still, so there is **no back e.m.f.** The current is \(V/R = 6.0\,\mathrm{A}\), more than four times the hoisting current. Big motors are started through extra resistance, at reduced voltage, or with an electronic controller that limits current.

The speed then rises like a charging capacitor. With the rotor's inertia \(I_m\) (and any load inertia reflected through gears, as in [Rotating machinery](#eng.rotation)):

\[I_m\frac{\mathrm d\omega}{\mathrm dt} = \frac{K(V - K\omega)}{R} - T_f - T_L\]

This is a first-order equation with **mechanical time constant** \(\tau_m = I_mR/K^2\). With \(I_m = 2.5 \times 10^{-4}\,\mathrm{kg\,m^2}\) the example motor has \(\tau_m = 0.20\,\mathrm s\), so from rest with no load it is within 10% of full speed after \(\tau_m\ln 10 = 0.46\,\mathrm s\).

Now drive the model yourself. Change the supply voltage and watch the motor line move. Raise the load until the current goes over its rating, then raise the gear ratio and watch the warning go. Switch to the fan load, and press Start to watch the run-up.

:::html
<div class="widget" data-w="eng-motor" data-v="12" data-r="2" data-k="0.05" data-tf="0.01" data-load="constant"></div>
:::

You should have seen that a larger supply voltage moves the whole torque line outwards, parallel to itself, and that a gear ratio divides the load torque seen by the motor, at the cost of speed.

### Finding a motor's constants

Two measurements at low voltage give everything the model needs.

:::eg With its rotor held still, a small motor takes 0.50 A at 1.0 V. Running free at 6.0 V it takes 0.20 A and turns at 1070 rev/min. Find \(R\), \(K\) and the friction torque. [6 marks]
**Held still,** \(E = 0\): \(R = V/I = 1.0/0.50 = 2.0\,\Omega\) [M1] [A1]

**Running free:** \(E = 6.0 - 0.20 \times 2.0 = 5.6\,\mathrm{V}\) [B1]; \(\omega = 1070 \times 2\pi/60 = 112\,\mathrm{rad\,s^{-1}}\) [B1]
\(K = E/\omega = 0.050\,\mathrm{V\,s\,rad^{-1}}\) [A1]

**Friction:** all the motor torque overcomes friction, \(T_f = KI_0 = 0.010\,\mathrm{N\,m}\) [B1]

**Meaning.** This is the example motor. Its data sheet gives the same numbers, measured the same way.
:::

:::lab Try it safely
With a small toy motor, a battery of 6 V or less and a multimeter: measure the current running free, then (for a second or two only) while you hold the shaft. Compare them, and explain the difference with back e.m.f. Count rotations with a phone video to estimate \(K\).
:::

### Heating: what really limits a motor

The winding turns \(I^2R\) into heat. The insulation on the wire fails if it gets too hot, so the **continuous current rating** is set by temperature, not by torque. As in [Heat transfer](#eng.heat), a thermal resistance \(R_{th}\) (K W⁻¹) gives the steady temperature rise \(\Delta\theta = PR_{th}\).

:::eg The example motor's winding has a thermal resistance to the surroundings of 6.0 K W⁻¹ and a heat capacity of 40 J K⁻¹. The winding must not exceed 100 °C in a 40 °C room. Check the 2.0 A rating, and estimate how long it can stay stalled on 12 V from cold. [8 marks]
**At 2.0 A:** \(P = 2.0^2 \times 2.0 = 8.0\,\mathrm{W}\), so the rise is \(8.0 \times 6.0 = 48\,\mathrm{K}\) and the winding reaches 88 °C. [M1] [A1]

**The limit:** 60 K needs \(P = 10\,\mathrm{W}\), so \(I = \sqrt{10/2.0} = 2.24\,\mathrm{A}\). The rating of 2.0 A is safe. [M1] [A1]

**Stalled:** \(P = 6.0^2 \times 2.0 = 72\,\mathrm{W}\), which would raise it by \(72 \times 6.0 = 432\,\mathrm{K}\) in the end. [B1]
The thermal time constant is \(R_{th}C_{th} = 6.0 \times 40 = 240\,\mathrm{s}\) [B1], so
\(60 = 432\left(1 - e^{-t/240}\right)\) [M1], giving \(t = 36\,\mathrm{s}\) [A1]

**Decision.** A stall of more than half a minute damages it. A real controller would cut the current long before.
:::

The copper's resistance also rises as it warms, by about 0.39% per kelvin: at 48 K above cold it is \(2.0 \times (1 + 0.0039 \times 48) = 2.37\,\Omega\), so a hot motor draws a little less current and gives a little less torque.

A motor can exceed its rating **briefly**, because the winding takes time to heat. What matters for a repeating cycle is the **rms** current, since the heating goes as \(I^2\). A motor that takes 3.0 A for a quarter of the time and nothing otherwise has \(I_{rms} = 3.0\sqrt{0.25} = 1.5\,\mathrm{A}\), within a 2.0 A rating, provided each burst is short compared with the thermal time constant.

## Choosing a motor and gearbox

Most loads need far more torque and far less speed than a small motor gives. A gearbox multiplies torque by the ratio \(n\) (times its efficiency) and divides speed by \(n\). Selecting both is a chain of simple steps.

:::steps
1. Find the force, speed and acceleration the load needs.
2. Convert to torque and angular speed at the wheel or drum.
3. Pick a ratio that lets the motor give that torque at that speed, with some margin.
4. Check current against the continuous rating, and voltage against the supply.
5. Work out the battery life.
:::

:::eg A 2.0 kg robot with two driven wheels of radius 40 mm must climb a 10° ramp while accelerating at 0.50 m s⁻², and reach 0.50 m s⁻¹. The rolling resistance coefficient is 0.020. Each motor's data sheet gives: 6.0 V, \(R = 3.0\,\Omega\), \(K = 0.0080\,\mathrm{N\,m\,A^{-1}}\), \(T_f = 0.0010\,\mathrm{N\,m}\), continuous rating 0.80 A. Gearboxes of 10, 30 and 50 : 1 are offered, 70% efficient. Choose one. [11 marks]
**Force needed:** gravity along the slope \(mg\sin10^\circ = 3.41\,\mathrm{N}\), rolling \(0.020\,mg\cos10^\circ = 0.39\,\mathrm{N}\), acceleration \(ma = 1.00\,\mathrm{N}\): total 4.79 N, so 2.40 N per wheel. [M1] [A1]

**Wheel torque and speed:** \(T_w = 2.40 \times 0.040 = 0.0959\,\mathrm{N\,m}\); \(\omega_w = 0.50/0.040 = 12.5\,\mathrm{rad\,s^{-1}}\) (119 rev/min). [B1] [B1]

**Motor on 6 V:** stall torque \(0.0080 \times 2.0 - 0.0010 = 0.015\,\mathrm{N\,m}\), no-load speed \((6.0 - 0.125 \times 3.0)/0.0080 = 703\,\mathrm{rad\,s^{-1}}\). [B1]

**Try 30 : 1.** Motor torque \(= \dfrac{0.0959}{30 \times 0.70} = 0.00457\,\mathrm{N\,m}\), motor speed \(30 \times 12.5 = 375\,\mathrm{rad\,s^{-1}}\). [M1] [A1]
At that speed the motor can give \(0.015 \times (1 - 375/703) = 0.0070\,\mathrm{N\,m}\), 1.5 times what is needed. [M1]

**Current and voltage:** \(I = (0.00457 + 0.0010)/0.0080 = 0.70\,\mathrm{A}\), under 0.80 A. \(V = 0.0080 \times 375 + 0.70 \times 3.0 = 5.09\,\mathrm{V}\), under 6.0 V. [M1] [A1]

**Decision.** Choose 30 : 1. A 10 : 1 box would need a motor torque of 0.0137 N m at 125 rad s⁻¹, where the motor can give only 0.0123 N m, and the current needed, 1.84 A, is far over the rating. A 50 : 1 box at 625 rad s⁻¹ leaves less than 0.002 N m available, not enough for the 0.0027 N m needed. [B1]
:::

:::eg On level ground at steady speed the same robot needs only rolling resistance. Its battery pack holds 2000 mAh and its electronics take 0.10 A. Estimate the run time, allowing 80% of the capacity. [5 marks]
**Force per wheel:** \(0.020 \times 2.0 \times 9.81/2 = 0.196\,\mathrm{N}\), so wheel torque \(0.00785\,\mathrm{N\,m}\) [B1]

**Motor current:** \(I = \dfrac{0.00785/21 + 0.0010}{0.0080} = 0.17\,\mathrm{A}\) [M1] [A1]

**Total:** \(2 \times 0.17 + 0.10 = 0.44\,\mathrm{A}\), so time \(= \dfrac{0.80 \times 2.0}{0.443} = 3.6\,\mathrm{h}\) [M1] [A1]

**Check.** Climbing continuously would take \(2 \times 0.70 + 0.10 = 1.49\,\mathrm{A}\) and give about 1 h.
:::

## A.c. motors: synchronous and induction

Connect a three-phase supply to three sets of windings spaced round a **stator** (the fixed outer part of the motor, which surrounds the rotor), and something remarkable happens.

:::proof Three phases make a rotating field
Let the three windings point at angles \(\theta_k = 0^\circ, 120^\circ, 240^\circ\), each making a field \(B\sin(\omega t - \theta_k)\) along its own direction.

For the \(x\) part, multiply each field by \(\cos\theta_k\) and use a product formula:

\[\sin(\omega t - \theta)\cos\theta = \tfrac12\left[\sin\omega t + \sin(\omega t - 2\theta)\right]\]

Add the three. The first terms give \(\tfrac32 B\sin\omega t\). The second terms have angles \(2\theta_k = 0^\circ, 240^\circ, 480^\circ\) (that is, \(120^\circ\)): three equally spaced sinusoids, which add to zero.

The \(y\) part uses the matching formula, and the same cancelling:

\[\sin(\omega t - \theta)\sin\theta = \tfrac12\left[\cos(\omega t - 2\theta) - \cos\omega t\right]\]

So the \(y\) total is \(-\tfrac32 B\cos\omega t\).

So the total field has constant size \(\tfrac32 B\) and turns steadily at \(\omega\).
:::

:::def Synchronous speed
The speed at which the magnetic field in an a.c. machine rotates: \(n_s = 60f/p\) revolutions per minute, where \(f\) is the supply frequency and \(p\) the number of **pairs** of magnetic poles.
:::

| pole pairs \(p\) | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| poles | 2 | 4 | 6 | 8 |
| \(n_s\) at 50 Hz / rev/min | 3000 | 1500 | 1000 | 750 |

:::warn Poles or pole pairs?
A "4-pole motor" has **2** pole pairs, so at 50 Hz its field turns at 1500 rev/min, not 750. Read which number the question gives.
:::

A **synchronous motor** has magnets (permanent or d.c.-fed) on its rotor, which lock onto the rotating field and turn at exactly \(n_s\). It cannot start on its own from a fixed-frequency supply, because the field rushes past the still rotor.

An **induction motor** has a rotor of shorted bars, the **squirrel cage**, with no connections at all. The rotating field sweeps past the bars and induces currents in them, just as a transformer's primary does in its secondary. Those currents in the field give a torque that drags the rotor round after the field. The rotor can never quite catch up: at synchronous speed nothing would sweep past it, so no current and no torque.

:::def Slip
The fraction by which an induction motor's rotor runs slower than the field: \(s = \dfrac{n_s - n}{n_s}\). The rotor currents alternate at the frequency \(sf\).
:::

Full-load slip is small, a few per cent, so an induction motor runs at nearly constant speed. It is cheap, tough, has no brushes to wear and is the workhorse of industry. It draws several times its full-load current at starting.

:::eg A three-phase, 4-pole, 50 Hz induction motor delivers 5.5 kW at 1440 rev/min. Its efficiency is 0.87 and its power factor 0.84 on 400 V. Find the slip, rotor frequency, shaft torque and line current. [8 marks]
\(n_s = 60 \times 50/2 = 1500\,\mathrm{rev/min}\) [B1]

\(s = (1500 - 1440)/1500 = 0.040\) [M1] [A1]; rotor frequency \(0.040 \times 50 = 2.0\,\mathrm{Hz}\) [B1]

\(T = P/\omega = 5500/(1440 \times 2\pi/60) = 36.5\,\mathrm{N\,m}\) [M1] [A1]

\(I_L = \dfrac{5500/0.87}{\sqrt3 \times 400 \times 0.84}\) [M1] \(= 10.9\,\mathrm{A}\) [A1]

**Check.** The input, \(\sqrt3 \times 400 \times 10.9 \times 0.84 = 6.3\,\mathrm{kW}\), is larger than the 5.5 kW output, as it must be.
:::

### The induction motor's torque–speed curve

Its torque depends on slip, and the shape is quite unlike the d.c. motor's straight line. A simplified model, with the largest torque \(T_{\max}\) at slip \(s_m\), is \(T = 2T_{\max}/(s/s_m + s_m/s)\).

:::plot Simplified torque–speed curve of a 4-pole, 50 Hz induction motor with a largest torque of 95 N m at a slip of 0.2. The dashed line is the synchronous speed.
--f "190/((1500-x)/300+300/(1500-x))+0*sqrt(1499.9-x)+0*sqrt(x)" --x 0 2200 --y 0 130 --pt "0,36.5,starting 36.5@se" --pt "1200,95,maximum 95@nw" --pt "1440,36.5,rated 36.5@w" --vline 1500 --xlabel "speed / rev/min" --ylabel "torque / N m" --alt "A curve that starts at 36.5 newton metres at rest, rises to a peak of 95 at 1200 rev per minute, then falls steeply through 36.5 at 1440 rev per minute to zero at 1500 rev per minute."
:::

In normal running the motor sits on the **steep right-hand part**. If the load increases, the rotor slows, the slip grows and the torque rises to match, so the speed changes only a little. If the load ever exceeds the maximum torque, the motor slows past the peak, the torque falls, and it stalls, drawing a large current.

### Starting an induction motor

Switched straight on to the mains, the motor draws several times its full-load current. A common cure for a motor that runs in delta is to **start it in star**: each winding then has \(1/\sqrt3\) of the voltage, and the line current and starting torque both fall to **one third** of their delta values, as you can check from [three-phase](#eng.acpower). A timer switches to delta once the motor is near speed.

:::eg The 5.5 kW motor above takes 10.9 A at full load, and its data sheet gives a direct starting current of 6 times that. Find the starting current and torque in star. [3 marks]
**Direct:** \(6 \times 10.9 = 65\,\mathrm{A}\) [B1]

**In star:** \(65/3 = 22\,\mathrm{A}\) [B1], and torque \(36.5/3 = 12\,\mathrm{N\,m}\) [B1]

**Decision.** Fine for a fan, which needs little torque at low speed. A loaded conveyor would not start, and needs another method, such as a variable frequency drive.
:::

To change the speed of an induction or synchronous motor you change the frequency. A **variable frequency drive** rectifies the mains (turns its a.c. into d.c.) and rebuilds three-phase a.c. at any frequency: at 30 Hz a 4-pole motor's field turns at 900 rev/min. A single-phase supply gives no rotating field by itself, so small single-phase motors (fans, pumps) use an extra winding, often fed through a capacitor, to get started.

## Brushed, brushless, stepper and servo motors

| Motor | How it works | Strengths | Weaknesses | Typical use |
|---|---|---|---|---|
| brushed d.c. | commutator switches the rotor coils | cheap, simple to drive | brushes wear and spark | toys, car seats, drills |
| brushless d.c. (BLDC) | magnets on the rotor; electronics switch three stator phases | efficient, long life, high power for its mass | needs a controller | drones, fans, e-bikes |
| stepper | rotor moves one fixed step per pulse | positions accurately without a sensor | heavy for its power, can miss steps | 3D printers, scanners |
| servo | motor, gearbox, position sensor and controller | goes to a commanded position and holds it | costlier, limited range in small ones | robot joints, model aircraft |

### Inside a brushless motor

A **brushless** motor is really a small synchronous motor driven by electronics. The controller energises two of the three stator windings at a time, in six steps per electrical revolution, and Hall sensors (small sensors that detect a magnetic field), or the back e.m.f. of the idle winding, tell it where the rotor is, so that each switch happens at the right moment. To the user it behaves like a d.c. motor: speed rises with voltage and torque with current.

With several pole pairs the switching is fast. A drone motor with 7 pole pairs turning at 6000 rev/min (100 rev/s) needs an electrical frequency of \(7 \times 100 = 700\,\mathrm{Hz}\), which is \(6 \times 700 = 4200\) switching steps every second.

### Inside a stepper

A common two-phase stepper has two windings, A and B, and a toothed magnetic rotor. Energising them in turn pulls the rotor on by a quarter of one tooth each time:

| step | 1 | 2 | 3 | 4 | then |
|---|---|---|---|---|---|
| winding A | + | 0 | − | 0 | repeat |
| winding B | 0 | + | 0 | − | repeat |

With 50 teeth on the rotor there are \(50 \times 4 = 200\) steps per revolution, the 1.8° of the data sheet. Running the sequence backwards reverses it. Even when stopped, current in a winding holds the rotor in place with its **holding torque**.

:::def Stepper motor
A motor that turns by a fixed angle, the step angle, each time its drive electronics switch the current in its windings. Speed is set by the step rate.
:::

A step angle of 1.8° gives \(360/1.8 = 200\) steps per revolution. **Microstepping**, giving the windings intermediate currents, moves in smaller steps.

:::eg A 1.8° stepper turns a lead screw of 2.0 mm pitch, driving a carriage. Find the movement per step and the speed at 1000 steps per second. [4 marks]
One revolution (200 steps) moves 2.0 mm, so one step moves \(2.0/200 = 0.010\,\mathrm{mm}\). [M1] [A1]

At 1000 steps/s the screw turns \(1000/200 = 5.0\) rev/s, so the carriage moves \(5.0 \times 2.0 = 10\,\mathrm{mm\,s^{-1}}\). [M1] [A1]

**Limit.** If the load torque is greater than the motor can give, a stepper simply misses steps, and without a sensor the controller never knows. Leave a generous margin.
:::

### Servos

A **servo** closes the loop: its controller compares the measured position with the wanted one and drives the motor until they agree. Small hobby servos are told the wanted angle by the width of a pulse repeated many times a second.

:::eg A servo's data sheet gives 1.0 ms pulses for −60° and 2.0 ms pulses for +60°, sent every 20 ms. Find the pulse for +30° and its duty cycle. [3 marks]
The angle is linear in pulse width: 120° over 1.0 ms. [B1]
\(+30^\circ\) is 90° above −60°, so the width is \(1.0 + 90/120 = 1.75\,\mathrm{ms}\) [A1]
Duty cycle \(= 1.75/20 = 8.75\%\) [A1]

**Note.** Here the pulse width carries a **signal**, not power: the servo has its own drive electronics.
:::

How such feedback loops behave, and why they can overshoot, is the subject of [Control systems](#eng.control).

## Speed control: PWM and the H-bridge

To slow a d.c. motor you lower its voltage. Doing that with a series resistor wastes power as heat. Electronics does it by switching.

:::def Pulse width modulation (PWM)
Switching a supply fully on and off many times a second, and changing the fraction of time it is on, the **duty cycle** \(D\), to control the mean voltage: \(V_{\text{mean}} = D\,V_s\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Two pulse width modulated voltages of 12 volts. Top: duty cycle 25 percent, mean 3 volts. Bottom: duty cycle 75 percent, mean 9 volts. Each mean is drawn as a dashed line."><path class="c1 sw2" d="M44 96L44 36L61.5 36L61.5 96L114 96L114 36L131.5 36L131.5 96L184 96L184 36L201.5 36L201.5 96L254 96L254 36L271.5 36L271.5 96L324 96"/><path class="ax" d="M38 96L332 96"/><path class="c3 sw2 dash" d="M44 81L324 81"/><text class="tl tb" x="170" y="24" text-anchor="middle">duty cycle 25%, mean 3 V</text><text class="tl" x="34" y="40" text-anchor="end">12 V</text><text class="tl" x="34" y="100" text-anchor="end">0</text><text class="tl" x="34" y="85" text-anchor="end">3 V</text><path class="c1 sw2" d="M44 218L44 158L96.5 158L96.5 218L114 218L114 158L166.5 158L166.5 218L184 218L184 158L236.5 158L236.5 218L254 218L254 158L306.5 158L306.5 218L324 218"/><path class="ax" d="M38 218L332 218"/><path class="c3 sw2 dash" d="M44 173L324 173"/><text class="tl tb" x="170" y="146" text-anchor="middle">duty cycle 75%, mean 9 V</text><text class="tl" x="34" y="162" text-anchor="end">12 V</text><text class="tl" x="34" y="222" text-anchor="end">0</text><text class="tl" x="34" y="177" text-anchor="end">9 V</text><text class="tl" x="332" y="238" text-anchor="end">time</text></svg><figcaption>Pulse width modulation. The switch is fully on or fully off; the fraction of each period spent on sets the mean voltage (dashed).</figcaption></figure>
:::

A switch that is fully on has almost no voltage across it, and one that is fully off passes no current, so it wastes very little. The motor's inductance and inertia smooth the pulses: it behaves as if fed the mean voltage.

How smooth is the current? During the on time the winding's inductance \(L\) has about \(V_s(1 - D)\) across it, for a time \(D/f\). So the current rises by

\[\Delta I \approx \frac{V_s D(1 - D)}{Lf}\]

and falls by the same amount during the off time. This holds when the period is much shorter than \(L/R\). The off-time current flows through a flyback diode, as in [Circuit analysis](#eng.electrical).

:::eg The example motor, with \(L = 4.0\,\mathrm{mH}\), must run at 1000 rev/min against 0.060 N m from a 12 V supply switched at 20 kHz. Find the duty cycle and the current ripple. [6 marks]
\(\omega = 104.7\,\mathrm{rad\,s^{-1}}\), \(E = 0.050 \times 104.7 = 5.24\,\mathrm{V}\) [B1]

\(I = 1.40\,\mathrm{A}\), so \(V = 5.24 + 1.40 \times 2.0 = 8.04\,\mathrm{V}\) [M1] [A1]

\(D = 8.04/12 = 0.67\) [A1]

\(\Delta I = \dfrac{12 \times 0.67 \times 0.33}{0.0040 \times 20\,000} = 0.033\,\mathrm{A}\) [M1] [A1]

**Check.** The period, 50 µs, is far shorter than \(L/R = 2\,\mathrm{ms}\), so the formula applies, and the ripple is tiny. At 20 kHz the motor's whine is also above human hearing.
:::

### The H-bridge

PWM with one switch changes speed but not direction. To reverse a d.c. motor you must reverse its current.

:::def H-bridge
Four switches (in practice transistors) arranged round a load in the shape of an H, which can apply the supply to it in either direction, short it, or leave it open.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 380" role="img" aria-label="Two H-bridge circuits, each with four switches around a motor. Top, forward: S1 (top left) and S4 (bottom right) are closed and current flows from left to right through the motor. Bottom, reverse: S2 (top right) and S3 (bottom left) are closed and current flows from right to left."><text class="tl tb" x="170" y="18" text-anchor="middle">forward: S1 and S4 closed</text><path class="ln" d="M52 46L288 46"/><path class="ln" d="M52 166L288 166"/><text class="tl" x="46" y="50" text-anchor="end">+V</text><text class="tl" x="46" y="170" text-anchor="end">0 V</text><path class="ln" d="M90 46L90 54"/><path class="ln" d="M90 98L90 106"/><circle class="fp s-ink sw1" cx="90" cy="54" r="3.5"/><circle class="fp s-ink sw1" cx="90" cy="98" r="3.5"/><path class="ln sw3" d="M90 57L90 95"/><text class="tl" x="68" y="80" text-anchor="end">S1</text><path class="ln" d="M250 46L250 54"/><path class="ln" d="M250 98L250 106"/><circle class="fp s-ink sw1" cx="250" cy="54" r="3.5"/><circle class="fp s-ink sw1" cx="250" cy="98" r="3.5"/><path class="ln sw2" d="M249 96L234 58"/><text class="tl" x="264" y="80">S2</text><path class="ln" d="M90 106L90 114"/><path class="ln" d="M90 158L90 166"/><circle class="fp s-ink sw1" cx="90" cy="114" r="3.5"/><circle class="fp s-ink sw1" cx="90" cy="158" r="3.5"/><path class="ln sw2" d="M89 156L74 118"/><text class="tl" x="68" y="140" text-anchor="end">S3</text><path class="ln" d="M250 106L250 114"/><path class="ln" d="M250 158L250 166"/><circle class="fp s-ink sw1" cx="250" cy="114" r="3.5"/><circle class="fp s-ink sw1" cx="250" cy="158" r="3.5"/><path class="ln sw3" d="M250 117L250 155"/><text class="tl" x="264" y="140">S4</text><path class="ln" d="M90 106L152 106"/><path class="ln" d="M188 106L250 106"/><circle class="fm s-ink sw2" cx="170" cy="106" r="18"/><text class="tl tb" x="170" y="111" text-anchor="middle">M</text><circle class="fi" cx="90" cy="106" r="3"/><circle class="fi" cx="90" cy="46" r="3"/><circle class="fi" cx="90" cy="166" r="3"/><circle class="fi" cx="250" cy="106" r="3"/><circle class="fi" cx="250" cy="46" r="3"/><circle class="fi" cx="250" cy="166" r="3"/><path class="c1 sw3" d="M106 94L138 94" marker-end="url(#ahs)"/><text class="tl" x="122" y="86" text-anchor="middle">I</text><text class="tl tb" x="170" y="210" text-anchor="middle">reverse: S2 and S3 closed</text><path class="ln" d="M52 238L288 238"/><path class="ln" d="M52 358L288 358"/><text class="tl" x="46" y="242" text-anchor="end">+V</text><text class="tl" x="46" y="362" text-anchor="end">0 V</text><path class="ln" d="M90 238L90 246"/><path class="ln" d="M90 290L90 298"/><circle class="fp s-ink sw1" cx="90" cy="246" r="3.5"/><circle class="fp s-ink sw1" cx="90" cy="290" r="3.5"/><path class="ln sw2" d="M89 288L74 250"/><text class="tl" x="68" y="272" text-anchor="end">S1</text><path class="ln" d="M250 238L250 246"/><path class="ln" d="M250 290L250 298"/><circle class="fp s-ink sw1" cx="250" cy="246" r="3.5"/><circle class="fp s-ink sw1" cx="250" cy="290" r="3.5"/><path class="ln sw3" d="M250 249L250 287"/><text class="tl" x="264" y="272">S2</text><path class="ln" d="M90 298L90 306"/><path class="ln" d="M90 350L90 358"/><circle class="fp s-ink sw1" cx="90" cy="306" r="3.5"/><circle class="fp s-ink sw1" cx="90" cy="350" r="3.5"/><path class="ln sw3" d="M90 309L90 347"/><text class="tl" x="68" y="332" text-anchor="end">S3</text><path class="ln" d="M250 298L250 306"/><path class="ln" d="M250 350L250 358"/><circle class="fp s-ink sw1" cx="250" cy="306" r="3.5"/><circle class="fp s-ink sw1" cx="250" cy="350" r="3.5"/><path class="ln sw2" d="M249 348L234 310"/><text class="tl" x="264" y="332">S4</text><path class="ln" d="M90 298L152 298"/><path class="ln" d="M188 298L250 298"/><circle class="fm s-ink sw2" cx="170" cy="298" r="18"/><text class="tl tb" x="170" y="303" text-anchor="middle">M</text><circle class="fi" cx="90" cy="298" r="3"/><circle class="fi" cx="90" cy="238" r="3"/><circle class="fi" cx="90" cy="358" r="3"/><circle class="fi" cx="250" cy="298" r="3"/><circle class="fi" cx="250" cy="238" r="3"/><circle class="fi" cx="250" cy="358" r="3"/><path class="c1 sw3" d="M234 286L202 286" marker-end="url(#ahs)"/><text class="tl" x="218" y="278" text-anchor="middle">I</text></svg><figcaption>An H-bridge reverses a motor by choosing which diagonal pair of switches to close. Closing both switches of one side would short the supply.</figcaption></figure>
:::

| Closed switches | Effect |
|---|---|
| S1 and S4 | drive forward |
| S2 and S3 | drive reverse |
| S3 and S4 | **brake**: the motor is short-circuited and its back e.m.f. drives a current that stops it |
| none | coast: the motor is left to spin down |
| S1 and S3 (or S2 and S4) | **never**: the supply is shorted ("shoot-through") |

Drivers insert a short **dead time** between turning one switch off and the other on, so that both are never on together. Each switch has a diode across it to carry the motor's current during those gaps. PWM on one side of the bridge then sets speed, and the choice of diagonal sets direction. Microcontrollers do this through a driver chip, as in [Microcontrollers](#eng.micro).

## Generators

Turn a motor's shaft with an engine or a turbine and the same back e.m.f. appears, now as the source. The equations are unchanged; only the direction of the current and of the torque reverse.

:::def Generator
A machine that converts mechanical energy into electrical energy by moving conductors relative to a magnetic field. A d.c. motor driven mechanically works as a generator, with e.m.f. \(E = K\omega\) and terminal voltage \(V = E - IR\).
:::

:::eg The example motor is driven at 3000 rev/min and connected to a 10 Ω load. Find the terminal voltage, the electrical output and the efficiency. [7 marks]
\(\omega = 314\,\mathrm{rad\,s^{-1}}\), \(E = 0.050 \times 314.2 = 15.7\,\mathrm{V}\) [B1]

\(I = \dfrac{E}{R + R_L} = \dfrac{15.71}{12} = 1.31\,\mathrm{A}\) [M1] [A1]

\(V = IR_L = 13.1\,\mathrm{V}\), so \(P_{out} = I^2R_L = 17.1\,\mathrm{W}\) [A1]

**Input torque** must overcome the motor's own torque and friction: \(T = KI + T_f = 0.0754\,\mathrm{N\,m}\) [M1], so \(P_{in} = T\omega = 23.7\,\mathrm{W}\) [A1]

\(\eta = 17.1/23.7 = 72\%\) [A1]

**Meaning.** The more current you draw, the harder the shaft is to turn. That resisting torque is what you feel when you pedal a bicycle dynamo under load.
:::

**Regenerative braking** uses this. If a battery-powered vehicle rolls downhill fast enough that \(K\omega > V\), the current reverses and charges the battery while the motor resists the motion. With the example motor on a 12 V battery turning at 300 rad s⁻¹, \(E = 15\,\mathrm{V}\) and \(I = (15 - 12)/2.0 = 1.5\,\mathrm{A}\) flows back. Electric cars and lifts recover energy this way, and control it with the same H-bridge.

Large a.c. generators, **alternators**, are synchronous machines: a magnet (usually an electromagnet) spins inside three-phase windings. Those in power stations are turned by steam or water turbines. Many wind turbines use synchronous or induction generators with electronics to match the grid, as discussed in [Energy systems](#eng.energy).

:::story The first rotation from electricity
In September 1821, in a basement laboratory at the Royal Institution in London, Michael Faraday made a current-carrying wire circle round a magnet, with the wire hanging into a bath of mercury to complete the circuit. It did no useful work, but it was the first continuous motion produced from electricity, the ancestor of every motor in this chapter.
:::

:::exam
- Change rev/min to rad s⁻¹ before using \(E = K\omega\) or \(P = T\omega\).
- Include friction torque on the correct side: it adds to the load for a motor and to the drive torque needed for a generator.
- For induction motors, find \(n_s\) from **pole pairs** first, then slip.
- State efficiency as output over input, and check that it is below 100%.
:::

:::eg Spot the error: a motor with \(R = 0.50\,\Omega\) and \(K = 0.10\,\mathrm{N\,m\,A^{-1}}\) runs at 2000 rev/min on 24 V. Find its current.
A student wrote this answer.

Line 1: \(\omega = 2000 \times 2\pi/60 = 209\,\mathrm{rad\,s^{-1}}\)

Line 2: \(I = V/R = 24/0.50 = 48\,\mathrm{A}\)

Line 3: torque \(= KI = 4.8\,\mathrm{N\,m}\)

Line 1 is correct and earns its mark. [B1]

**Line 2 is wrong: it ignores the back e.m.f.** \(V/R\) is the current only at stall, when \(\omega = 0\). The method is wrong, so it earns [M0] [A0].

Line 3 uses the wrong current with the right method, so it can earn a follow-through mark. [B1 FT]

Correct working: \(E = K\omega = 0.10 \times 209.4 = 20.9\,\mathrm{V}\)

\(I = (24 - 20.9)/0.50 = 6.11\,\mathrm{A}\), and \(T = 0.61\,\mathrm{N\,m}\).

Check: the stall current is 48 A, so a running current of 6 A at most of the no-load speed (2290 rev/min) is sensible.
:::

:::try Practice
Q: A transformer changes 400 V to 24 V and has 500 primary turns. Find the secondary turns and both currents when it supplies 120 W.
A: \(N_s = 500 \times 24/400 = 30\). \(I_s = 120/24 = 5.0\,\mathrm{A}\), \(I_p = 120/400 = 0.30\,\mathrm{A}\).
Q: An audio amplifier delivers most power into 200 Ω, but the loudspeaker is 8.0 Ω. What transformer turns ratio matches them?
A: \((N_p/N_s)^2 \times 8.0 = 200\), so \(N_p/N_s = \sqrt{25} = 5\): a 5 : 1 step-down transformer.
Q: A motor has \(K = 0.020\,\mathrm{N\,m\,A^{-1}}\), \(R = 1.5\,\Omega\) and negligible friction on 6.0 V. Find its stall torque and no-load speed.
A: \(T_s = KV/R = 0.080\,\mathrm{N\,m}\). \(\omega_0 = V/K = 300\,\mathrm{rad\,s^{-1}}\).
Q: A 24 V motor with \(R = 0.80\,\Omega\) takes 3.0 A at 360 rad s⁻¹. Find the back e.m.f. and \(K\).
A: \(E = 24 - 3.0 \times 0.80 = 21.6\,\mathrm{V}\), \(K = 21.6/360 = 0.060\,\mathrm{V\,s\,rad^{-1}}\).
Q: A shaft gives 0.20 N m at 1500 rev/min. Find the output power.
A: \(\omega = 157\,\mathrm{rad\,s^{-1}}\), \(P = 31.4\,\mathrm{W}\).
Q: A 6-pole, 50 Hz induction motor runs at 960 rev/min. Find the synchronous speed and slip.
A: \(n_s = 60 \times 50/3 = 1000\,\mathrm{rev/min}\), slip 4.0%.
Q: A 0.9° stepper runs at 2000 steps per second. Find its speed in rev/min.
A: 400 steps per revolution, so 5.0 rev/s = 300 rev/min.
Q: Find the mean voltage from a 24 V supply switched with a 35% duty cycle.
A: \(0.35 \times 24 = 8.4\,\mathrm{V}\).
Q: A 500 VA transformer supplies 400 W at power factor 0.80 with 20 W of losses. Find its efficiency.
A: \(400/420 = 95.2\%\).
Q: A generator with \(K = 0.10\) and \(R = 1.0\,\Omega\) turns at 100 rad s⁻¹ into a 4.0 Ω load. Find the current and terminal voltage.
A: \(E = 10\,\mathrm{V}\), \(I = 10/5.0 = 2.0\,\mathrm{A}\), \(V = 8.0\,\mathrm{V}\).
Q: A winding of 0.50 Ω with a thermal resistance of 4.0 K W⁻¹ carries 5.0 A continuously in a 25 °C room. Find its steady temperature.
A: \(P = 12.5\,\mathrm{W}\), rise \(= 50\,\mathrm{K}\), so 75 °C.
Q: A motor takes 4.0 A for 10% of each short cycle and 1.0 A for the rest. Find the rms current.
A: \(I_{rms} = \sqrt{0.10 \times 16 + 0.90 \times 1} = 1.58\,\mathrm{A}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Explain why a transformer cannot change the voltage of a steady d.c. supply, and what would happen if a mains transformer were connected to one.
A: A d.c. current gives a constant flux [B1], so no e.m.f. is induced in the secondary [B1]. Only the small winding resistance limits the primary current, so it overheats. [B1]
Q: [4 marks] ★ Name the two types of iron loss in a transformer and explain how one of them is reduced.
A: Eddy current loss [B1] and hysteresis loss [B1]. Eddy currents are reduced by making the core from thin insulated laminations [B1], which block the paths round which they would flow [B1].
Q: [6 marks] ★★ A motor with \(R = 1.5\,\Omega\) runs on 9.0 V. With no load it takes 0.10 A at 5000 rev/min. Find \(K\), the friction torque and the stall current.
H: At no load the back e.m.f. is \(V - I_0R\).
A: \(E = 9.0 - 0.15 = 8.85\,\mathrm{V}\) [M1]; \(\omega = 524\,\mathrm{rad\,s^{-1}}\) [B1]; \(K = 8.85/523.6 = 0.0169\,\mathrm{N\,m\,A^{-1}}\) [A1]. \(T_f = KI_0 = 1.69\,\mathrm{mN\,m}\) [M1] [A1]. Stall current \(9.0/1.5 = 6.0\,\mathrm{A}\) [B1]
Q: [7 marks] ★★ A motor with \(K = 0.040\,\mathrm{N\,m\,A^{-1}}\), \(R = 1.0\,\Omega\) and negligible friction drives a load of 0.20 N m from 18 V. Find the current, speed, output power and efficiency.
A: \(I = 0.20/0.040 = 5.0\,\mathrm{A}\) [M1] [A1]. \(\omega = (18 - 5.0)/0.040 = 325\,\mathrm{rad\,s^{-1}}\) [M1] [A1]. \(P_{out} = 0.20 \times 325 = 65\,\mathrm{W}\) [B1]. \(P_{in} = 90\,\mathrm{W}\) [B1], \(\eta = 72\%\) [B1]
Q: [6 marks] ★★ A 6-pole induction motor on 50 Hz has a slip of 3.0% and delivers 7.5 kW. Find its speed, shaft torque and the frequency of the rotor currents.
A: \(n_s = 1000\,\mathrm{rev/min}\) [B1], \(n = 970\,\mathrm{rev/min}\) [B1]. \(T = 7500/(970 \times 2\pi/60)\) [M1] \(= 73.8\,\mathrm{N\,m}\) [A1]. Rotor frequency \(= 0.030 \times 50\) [M1] \(= 1.5\,\mathrm{Hz}\) [A1]
Q: [8 marks] ★★ A trolley's motor (\(K = 0.040\,\mathrm{V\,s\,rad^{-1}}\), \(R = 0.50\,\Omega\)) is driven from a 24 V battery by an H-bridge with switches S1 (top left), S2 (top right), S3 (bottom left) and S4 (bottom right). It must run at 400 rad s⁻¹ while taking 4.0 A. (a) State which switches are closed to drive it forward, to reverse it and to brake it. (b) Find the duty cycle needed. (c) Find the current at the moment braking starts from this speed. (d) Explain why a dead time is needed.
H: The mean voltage is \(E + IR\).
H: In braking there is no supply in the circuit: only the back e.m.f. and the winding resistance.
A: (a) Forward: S1 and S4. Reverse: S2 and S3. [B1] Brake: S3 and S4 (both bottom switches). [B1]
(b) \(V = 0.040 \times 400 + 4.0 \times 0.50 = 18\,\mathrm{V}\) [M1] [A1], so \(D = 18/24 = 0.75\) [A1]
(c) \(I = E/R = 16/0.50 = 32\,\mathrm{A}\), in the opposite direction to the driving current. [B1]
(d) A switch takes a short time to turn off. If the other switch on the same side closes before that, both conduct at once [B1] and short the battery, and the large current destroys them. [B1]
Q: [8 marks] ★★★ A 10 kV A transformer has an iron loss of 100 W and a full-load copper loss of 240 W. At power factor 0.80 find its efficiency at full load and at half load, and the load (in kV A) at which efficiency is greatest.
H: At half load the current is halved, so the copper loss is a quarter.
H: Iron loss does not change with load.
A: Full load: \(8000/(8000 + 340)\) [M1] \(= 95.9\%\) [A1]. Half load: copper loss 60 W [B1]; \(4000/(4000 + 160)\) [M1] \(= 96.2\%\) [A1]. Greatest when \(x^2 \times 240 = 100\) [M1], \(x = 0.645\) [A1], 6.45 kV A [B1].
Q: [8 marks] ★★★ A 12 V motor with \(R = 1.2\,\Omega\), \(K = 0.030\,\mathrm{N\,m\,A^{-1}}\) and \(T_f = 0.0050\,\mathrm{N\,m}\) lifts a 5.0 kg load at 0.10 m s⁻¹ on a drum of radius 25 mm, through a 50 : 1 gearbox of efficiency 70%. Find the current, the PWM duty cycle needed and the overall efficiency.
H: Find the drum torque and speed first, then refer them to the motor.
H: The supply voltage needed is \(E + IR\).
A: Drum torque \(5.0 \times 9.81 \times 0.025 = 1.23\,\mathrm{N\,m}\) and speed \(0.10/0.025 = 4.0\,\mathrm{rad\,s^{-1}}\) [B1]. Motor torque \(1.226/(50 \times 0.70) = 0.0350\,\mathrm{N\,m}\) [M1] [A1]; \(I = (0.0350 + 0.0050)/0.030 = 1.33\,\mathrm{A}\) [A1]. \(E = 0.030 \times 200 = 6.0\,\mathrm{V}\), \(V = 6.0 + 1.335 \times 1.2 = 7.60\,\mathrm{V}\) [M1], \(D = 0.63\) [A1]. Output \(5.0 \times 9.81 \times 0.10 = 4.91\,\mathrm{W}\), input \(7.60 \times 1.335 = 10.1\,\mathrm{W}\), \(\eta = 48\%\) [M1] [A1]
Q: [5 marks] ★★ Choose a motor type, with a reason, for (a) the print head of a 3D printer, (b) a drone propeller, (c) a robot arm joint that must hold an angle against gravity.
H: Which needs position without a sensor, which high speed, which feedback?
A: (a) Stepper: moves in known steps without a position sensor [B1] [B1]. (b) Brushless d.c.: high power for its mass, efficient, no brush wear [B1]. (c) Servo: position feedback lets it hold the angle and correct for the load [B1] [B1].
:::

:::try Stretch for A*
Q: [8 marks] ★★★ A motor with \(K = 0.050\), \(R = 2.0\,\Omega\), negligible friction and inertia \(2.5 \times 10^{-4}\,\mathrm{kg\,m^2}\) is switched on to 12 V. (a) Show that \(\omega = \omega_0(1 - e^{-t/\tau})\) and find \(\omega_0\) and \(\tau\). (b) Show that the energy lost as heat in the winding during the whole run-up equals the final kinetic energy, and find it.
H: Charge from the supply is \(\int I\,\mathrm dt\), and \(I = (I_m/K)\,\mathrm d\omega/\mathrm dt\) with no load.
H: Energy from the supply is \(V\) times the total charge.
A: (a) \(I_m\dfrac{\mathrm d\omega}{\mathrm dt} = \dfrac{K(V - K\omega)}{R}\) [M1], a first-order equation with \(\tau = I_mR/K^2 = 0.20\,\mathrm s\) and \(\omega_0 = V/K = 240\,\mathrm{rad\,s^{-1}}\) [A1] [A1]; with \(\omega = 0\) at \(t = 0\) its solution is as stated. [B1]
(b) \(I = \dfrac{I_m}{K}\dfrac{\mathrm d\omega}{\mathrm dt}\), so the charge is \(I_m\omega_0/K\) and the supply gives \(VI_m\omega_0/K = I_m\omega_0^2\) [M1] [A1]. The rotor keeps \(\tfrac12 I_m\omega_0^2\), so the heat is the other half, \(\tfrac12 I_m\omega_0^2\) [B1] \(= 7.2\,\mathrm{J}\) [B1].
Q: [7 marks] ★★★ A motor with stall torque \(T_s\) and no-load speed \(\omega_0\) drives a winch drum that needs torque \(T_D\), through an ideal gearbox of ratio \(n\). (a) Find the ratio that gives the fastest drum. (b) Evaluate it for \(T_D = 1.23\,\mathrm{N\,m}\), \(T_s = 0.30\,\mathrm{N\,m}\), \(\omega_0 = 400\,\mathrm{rad\,s^{-1}}\), and comment.
H: The motor torque is \(T_D/n\), which fixes the motor speed from its line.
H: Divide the motor speed by \(n\), then differentiate with respect to \(n\).
A: (a) Motor speed \(\omega_0\left(1 - \dfrac{T_D}{nT_s}\right)\) [M1], so drum speed \(\omega_D = \omega_0\left(\dfrac1n - \dfrac{T_D}{n^2T_s}\right)\) [A1]. \(\mathrm d\omega_D/\mathrm dn = 0\) gives \(n = 2T_D/T_s\) [M1] [A1], at which the motor torque is \(T_s/2\).
(b) \(n = 8.2\) [A1], drum speed \(400/(2 \times 8.2) = 24.4\,\mathrm{rad\,s^{-1}}\) [B1]. The motor then runs at its maximum power and takes half its stall current, probably above its continuous rating, so a higher ratio is safer for long use. [B1]
:::

:::quiz
? A transformer has 100 primary and 400 secondary turns. With 2 A in the secondary (ideal), the primary current is
- 0.5 A
- 2 A
+ 8 A
- 4 A
> Voltage is stepped up four times, so current is stepped up going back: 4 × 2 A.

? A d.c. motor's back e.m.f. is greatest
- at stall, when the current is largest
+ at no load, when the speed is highest
- at half the no-load speed, where power peaks
- just after the supply is switched off
> E = Kω grows with speed, which is why the current is small at no load.

? A motor is stalled on full voltage. Its efficiency is
+ 0%, since no mechanical work is done
- 100%, since torque is greatest
- 50%, by the maximum power theorem
- the same as at no load but not zero
> Output is Tω and ω = 0. All the input becomes heat.

? A 4-pole induction motor on 50 Hz runs at about
- 3000 rev/min
- 1500 rev/min exactly
+ 1450 rev/min
- 750 rev/min
> Two pole pairs give a 1500 rev/min field; the rotor slips a few per cent behind.

? Doubling the duty cycle from 30% to 60% of a PWM supply to a free-running motor
- doubles the current but not the speed
- has no effect on the mean voltage
- halves the speed, since pulses are longer
+ roughly doubles the speed
> Mean voltage doubles, and at light load speed is nearly proportional to voltage.

? Which pair of H-bridge switches must never be on together?
- S1 and S4
+ S1 and S3
- S2 and S3
- S3 and S4
> S1 and S3 are both on the left side, so closing them connects +V straight to 0 V.

? A generator supplies more current to its load. The torque needed to turn it
+ increases
- decreases
- stays the same
- becomes zero
> The current in the windings produces a torque KI that opposes the rotation.

? A stepper motor without a sensor is overloaded. It will
- slow down smoothly and keep count
- reverse until the load is lighter
+ miss steps without the controller knowing
- draw less current and stall safely
> Open-loop control assumes every pulse moves one step.
:::

:::checklist What you can now do
- [ ] I can use the transformer ratios and e.m.f. equation, and calculate efficiency with copper and iron losses.
- [ ] I can explain how a d.c. motor works and use \(T = KI\), \(E = K\omega\) and \(V = E + IR\).
- [ ] I can draw a torque–speed line and find the operating point with a load.
- [ ] I can find motor power, efficiency and starting current, and choose a gear ratio.
- [ ] I can use \(n_s = 60f/p\) and slip for synchronous and induction motors.
- [ ] I can compare brushed, brushless, stepper and servo motors and choose one for a job.
- [ ] I can explain PWM speed control and how an H-bridge drives, reverses and brakes.
- [ ] I can explain how a motor acts as a generator, including regenerative braking.
:::

## Limits of the model

- Real transformers have leakage flux and winding resistance, so the output voltage falls a little as the load rises.
- The motor constant and resistance change with temperature, and friction is not really a constant torque.
- Heating, not torque, often limits a motor. A duty cycle that rests it lets it give more for short times.
- The induction motor's torque–slip curve, starting behaviour and speed control are a full first-year topic of their own.

:::recap
- Ideal transformer: \(V_s/V_p = N_s/N_p = I_p/I_s\); \(V = 4.44fN\Phi_{\max}\); a.c. only. Losses: copper (\(\propto I^2\)), eddy current and hysteresis (nearly constant). Best efficiency when copper loss equals iron loss.
- d.c. motor: \(T = KI\), \(E = K\omega\), \(V = E + IR\); \(K\) in V s rad⁻¹ = N m A⁻¹.
- Torque–speed line from stall torque (current \(V/R\)) to no-load speed; operating point where it crosses the load curve.
- Maximum power at half the no-load speed; efficiency zero at stall and no load.
- \(n_s = 60f/p\) with \(p\) pole pairs; slip \(s = (n_s - n)/n_s\).
- Stepper: fixed step angle, no sensor. Servo: feedback. BLDC: electronic commutation.
- PWM: \(V_{\text{mean}} = DV_s\). H-bridge: diagonals drive, low pair brakes, one side never shorted.
- A motor turned from outside generates; current drawn from it makes it harder to turn.
:::

:::links
- read: [How electric motors work](https://www.explainthatstuff.com/electricmotors.html) · Explain that Stuff · motors from first principles
- read: [Motor selection guide](https://learn.adafruit.com/adafruit-motor-selection-guide) · Adafruit · brushed, brushless, stepper and servo motors in practice
- read: [Pulse width modulation](https://learn.sparkfun.com/tutorials/pulse-width-modulation) · SparkFun · PWM with pictures and code
- explore: [Generator](https://phet.colorado.edu/en/simulations/generator) · PhET · move a magnet and coil, and see the voltage appear
- watch: [The Engineering Mindset](https://theengineeringmindset.com/) · animations of transformers and induction motors
- practise: [Isaac Science](https://isaacscience.org/) · problems on induction, motors and power

Links checked 23 December 2026.
:::

Next: [Diodes, transistors and power supplies](#eng.electronics)

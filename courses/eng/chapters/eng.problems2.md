@chapter eng.problems2
@title Mixed problems: thermofluids, electronics and systems
@level guide
@paper First-year degree examples papers · interview practice · revision for Eduqas Electronics and BTEC
@time 8–10 hours
@summary Problems across fluids, heat, energy, circuits, signals and control that do not say which method to use. Short questions, two-chapter questions, five system designs and three estimates.

:::why
Real products are chains: a panel feeds a battery, which runs a motor, which drives a pump, which fights the friction in a pipe. No single chapter covers the chain. The skill is to find where one part hands a quantity to the next, and to choose the right tool for each link.
:::

## How to use this chapter

**Set A** (★) has eight short problems with one idea each. **Set B** (★★) has eight problems that join two chapters. **Set C** (★★★) has five system designs that join three chapters and end with a decision. Three **open problems** follow. Its partner, [Mixed problems: structures, machines and materials](#eng.problems), covers the mechanical half of the course.

Work on paper. Spend about a minute a mark, and open one hint at a time when you stall. All data are in the question or in this list.

| Quantity | Value |
|---|---|
| \(g\) | 9.81 m s⁻² |
| Water: density, viscosity, specific heat | 1000 kg m⁻³, 1.00 × 10⁻³ Pa s, 4180 J kg⁻¹ K⁻¹ |
| Air: gas constant \(R\), \(c_v\), \(c_p\), \(\gamma\) | 287, 718, 1005 J kg⁻¹ K⁻¹, 1.40 |
| Air: density | 1.20 kg m⁻³ |
| Atmospheric pressure | 101 kPa |
| Silicon diode drop | 0.7 V |

## How to start when you do not know how

The first five minutes are the same as for any engineering problem.

:::steps
1. **Draw the system** as boxes and arrows, or as a circuit or a pipe layout.
2. **Label every arrow** with the quantity that travels along it: flow rate, power, voltage, temperature, number of bits.
3. **Name the principle for each box:** conservation of mass or energy, Ohm's and Kirchhoff's laws, the gas law, a heat resistance, a gain.
4. **Count the unknowns.** Find the box where only one thing is unknown, and start there.
5. **Estimate** the answer to one figure before you calculate.
:::

The words in a question point to the principle.

| If the question says | Think of | Revise |
|---|---|---|
| depth, tank wall, floats | \(p = \rho gh\), force on a surface | [Fluid statics](#eng.fluids) |
| pipe, pump, flow rate | continuity, Bernoulli with losses | [Real flow](#eng.flow) |
| compressed, heated gas | \(pV = mRT\), first law | [Thermodynamics](#eng.thermo) |
| engine, heat pump, COP | cycle energy balance | [Cycles](#eng.cycles) |
| walls, insulation, heat sink | thermal resistances in series | [Heat transfer](#eng.heat) |
| solar, battery, carbon | power × time, efficiencies | [Energy](#eng.energy) |
| resistors, sources, capacitors | Kirchhoff, Thévenin, \(RC\) | [Circuit analysis](#eng.electrical) |
| mains, motor, power factor | \(P\), \(Q\), \(S\) | [AC power](#eng.acpower) |
| transistor, rectifier, supply | device models, ripple | [Electronics](#eng.electronics) |
| amplifier, filter | golden rules, break frequency | [Op-amps and filters](#eng.opamps) |
| sampled, converted | Nyquist, resolution | [Signals](#eng.signals) |
| controller, error, settles | loop gain, time constant | [Control](#eng.control) |

Then check: units, size, what the answer should depend on, and a second route. For systems there is one more, the most powerful of all: **does the energy add up?** Power in must equal useful power out plus every loss.

### A worked example with a wrong turn

Read the question, try it for five minutes, then follow the thinking.

:::eg A compressor's air receiver (its storage tank) has a volume of 0.20 m³. It holds air at 6.5 bar gauge and 18 °C. The room heats up and the air reaches 48 °C. The relief valve opens at 7.5 bar gauge. Does it open? Find also the mass of air and the heat that entered it. (1 bar = 100 kPa.) [8 marks]
**Draw and list.** A rigid tank: fixed volume, fixed mass, temperature up. I want the final pressure, to compare with 7.5 bar.

**Principle.** For a fixed mass in a fixed volume, pressure is proportional to temperature.

**First attempt.** \(p_2 = 6.5 \times 48/18 = 17.3\) bar. The valve would certainly open.

**The check that caught it.** Try the formula at a limit. At 0 °C it gives no pressure at all, yet a tank in a freezer is still under pressure. The estimate fails too: the room is warmer by a small fraction, not nearly three times. Two errors: the gas law needs the temperature in **kelvin** and the **absolute** pressure.

**Put both right.** \(p_1 = 650 + 101 = 751\,\mathrm{kPa}\), \(T_1 = 291\,\mathrm K\), \(T_2 = 321\,\mathrm K\). [B1]

\[p_2 = p_1\frac{T_2}{T_1} = 751 \times \frac{321.15}{291.15} = 828\,\mathrm{kPa}\] [M1] [A1]

That is \(828 - 101 = 727\,\mathrm{kPa}\), or 7.27 bar gauge. **The valve stays shut**, with 0.23 bar to spare. [B1]

**Mass.** \(m = \dfrac{p_1V}{RT_1} = \dfrac{751\,000 \times 0.20}{287 \times 291.15}\) [M1] \(= 1.80\,\mathrm{kg}\) [A1]

**Heat.** No work is done at constant volume, so the first law gives \(Q = \Delta U = mc_v\Delta T = 1.80 \times 718 \times 30\) [M1] \(= 38.7\,\mathrm{kJ}\) [A1].

**Decide.** The margin is only 0.23 bar. A hotter room, at about 57 °C, would lift the valve, so keep the receiver out of the boiler room.
:::

**What the wrong turn teaches.** The first attempt used a true idea (pressure is proportional to temperature) with the wrong zero for both quantities. Before you use any proportion, ask where its zero is. Gauge pressure, Celsius temperature and decibels all have zeros that are not "nothing".

### Units at the joins

Most lost marks in system problems happen where one chapter hands a number to another, because the two use different units. Convert at the join, on its own line, before you use the number.

| The problem gives | Convert to | How |
|---|---|---|
| litres per second | m³ s⁻¹ | divide by 1000 |
| pressure in bar, gauge | absolute pascals | multiply by 100 000, then add 101 000 |
| temperature in °C, in a gas law | kelvin | add 273.15 |
| rev/min | rad s⁻¹ | multiply by \(2\pi/60\) |
| kWh | joules | multiply by \(3.6 \times 10^6\) |
| a gain or loss in dB | a voltage ratio | \(10^{\mathrm{dB}/20}\) |

A temperature **difference** is the same number in kelvin and in °C. A temperature itself is not.

### Building the chain

A system problem is solved in two passes. The first pass goes **backwards**, from what is wanted to what supplies it, and only names the quantities. The second goes forwards or backwards with numbers.

Take a pumping job. You want water at a height. So you need a **head** and a **flow rate**. Those two give the hydraulic power, \(\rho g\dot VH\). The pump needs more than that, by its efficiency. The motor needs more again. The battery must hold that power for the hours it runs, and the panel must put the energy back in the hours of sun. Written as a chain:

flow and head, then hydraulic power, then shaft power, then electrical power, then energy per day, then panel and battery.

Each arrow is one equation you already know. No step is hard. The difficulty was only in seeing the order.

### When you are still stuck

- **Follow the energy backwards.** Start at the useful output and divide by each efficiency in turn until you reach the source. Losses make every earlier box bigger.
- **Follow the signal forwards.** Start at the sensor and write the size of the signal after each stage, with its unit: strain, millivolts, volts, counts, grams.
- **Find the slow part.** In a system with several time scales, the slowest usually decides the behaviour. A water tank takes hours; its electronics take microseconds.
- **Replace a box by a simpler model.** A source and resistors become a Thévenin pair; a wall becomes one resistance; a motor under load becomes a torque and a speed.
- **Ask what happens at zero and at infinity.** No flow, a huge gain, a very high frequency. A formula that misbehaves there is wrong.

### Five checks, with examples

Use at least two of these on every answer.

**Balance.** In a circuit the currents into a node add to the currents out. In a motor the electrical power in equals the shaft power plus the heat. In a house in steady weather the heater's output equals the sum of the losses. If your boxes do not balance, one of them is wrong.

**Limits.** Set a resistance, a flow or a gain to zero or to something huge. A divider with a huge load resistor must give the unloaded voltage. A pipe with no flow must need only the static head. A controller with no gain must leave the plant where it started.

**Units.** Write the units through one line of each calculation. \(\rho g\dot VH\) is kg m⁻³ × m s⁻² × m³ s⁻¹ × m, which is kg m² s⁻³, a watt. If you had used litres per second, the answer would be a thousand times too big.

**Size.** Carry some anchors in your head: a person working hard gives about 100 W, a kettle takes 2 to 3 kW, a small car's engine gives about 70 kW, and water in a house pipe moves at about 1 m s⁻¹. An answer far from the nearest anchor needs a second look.

**Sensitivity.** Ask which input, changed by 10%, moves the answer most. In wind power it is the wind speed, which is cubed. In laminar pipe flow it is the diameter, to the fourth power. Measure that input most carefully.

## Set A ★: one idea each

:::try Set A
Q: [4 marks] ★ (#eng.electrical) **A1.** A potential divider has 6.8 kΩ on top and 3.3 kΩ below, across 15 V. Find its open-circuit output, its Thévenin resistance, and the output when a 10 kΩ load is connected.
H: Replace the divider by one source and one resistor, then add the load.
A: \(V_{th} = 15 \times \dfrac{3.3}{10.1} = 4.90\,\mathrm{V}\) [B1].

\(R_{th} = \dfrac{6.8 \times 3.3}{10.1} = 2.22\,\mathrm{k\Omega}\) [B1].

\(V_L = 4.90 \times \dfrac{10}{12.22}\) [M1] \(= 4.01\,\mathrm{V}\) [A1].
Q: [2 marks] ★ (#eng.fluids) **A2.** A tank holds oil of density 870 kg m⁻³ to a depth of 3.6 m, open at the top. Find the gauge pressure on its floor.
H: Gauge pressure is measured from atmospheric, so only the oil counts.
A: \(p = \rho gh = 870 \times 9.81 \times 3.6\) [M1] \(= 30.7\,\mathrm{kPa}\) [A1].
Q: [3 marks] ★ (#eng.signals) **A3.** A signal holds tones at 3.5 kHz and 11 kHz. It is sampled at 16 kHz with no filter. At what frequencies do the tones appear?
H: Anything above half the sampling rate is folded back.
A: Half the sampling rate is 8 kHz [B1]. The 3.5 kHz tone is below it and appears correctly [B1]. The 11 kHz tone appears at \(16 - 11 = 5\,\mathrm{kHz}\) [B1], and nothing afterwards can tell it from a real 5 kHz tone.
Q: [3 marks] ★ (#eng.heat) **A4.** A window pane 1.4 m by 1.1 m and 4.0 mm thick has surface temperatures of 12 °C inside and 9 °C outside (\(k = 0.8\,\mathrm{W\,m^{-1}\,K^{-1}}\)). Find the rate of heat flow through it.
H: Surface temperatures are given, so only the glass itself resists.
A: \(\dot Q = \dfrac{kA\,\Delta T}{L} = \dfrac{0.8 \times 1.54 \times 3}{0.004}\) [M1] [A1] \(= 924\,\mathrm{W}\) [A1].
Q: [3 marks] ★ (#eng.acpower) **A5.** A 4.7 µF capacitor is connected to a 12 V rms, 400 Hz supply. Find its reactance and the current.
H: \(X_C = 1/(2\pi fC)\).
A: \(X_C = \dfrac{1}{2\pi \times 400 \times 4.7 \times 10^{-6}}\) [M1] \(= 84.7\,\mathrm{\Omega}\) [A1]; \(I = 12/84.7 = 142\,\mathrm{mA}\) [A1].
Q: [3 marks] ★ (#eng.flow) **A6.** Water flows at 0.45 litres per second through a pipe of bore 25 mm. Is the flow laminar or turbulent?
H: Find the mean speed from the flow rate, then the Reynolds number.
A: \(v = \dfrac{0.45 \times 10^{-3}}{\pi \times 0.0125^2} = 0.917\,\mathrm{m\,s^{-1}}\) [B1]. \(Re = \rho vD/\mu = 1000 \times 0.917 \times 0.025/10^{-3}\) [M1] \(= 22\,900\), well above 4000: turbulent [A1].
Q: [3 marks] ★ (#eng.opamps) **A7.** An inverting amplifier on ±12 V supplies must have a gain of \(-15\) with an input resistor of 2.2 kΩ. Find the feedback resistor, and the output for an input of 0.25 V.
H: For an inverting amplifier the gain is \(-R_F/R_{in}\).
A: \(R_F = 15 \times 2.2 = 33\,\mathrm{k\Omega}\) [B1], an E24 value. \(V_{out} = -15 \times 0.25\) [M1] \(= -3.75\,\mathrm{V}\) [A1], well inside the supplies.
Q: [3 marks] ★ (#eng.energy) **A8.** A wind turbine with a 12 m diameter rotor has a power coefficient of 0.42. Find its power output in a 7.0 m s⁻¹ wind.
H: The power in the wind is \(\tfrac12\rho Av^3\).
A: \(A = \pi \times 6^2 = 113\,\mathrm{m^2}\) [B1]. \(P = \tfrac12 \times 1.20 \times 113 \times 7.0^3 \times 0.42\) [M1] \(= 9.78\,\mathrm{kW}\) [A1].
:::

### After Set A: where the traps were

- **A1.** The load must be added to the Thévenin circuit, not to the open-circuit answer. 4.90 V falls to 4.01 V.
- **A2.** The shape of the tank does not matter. Only depth and density do.
- **A3.** An alias looks exactly like a real tone, so the filter has to come before the sampling.
- **A4.** With surface temperatures given, do not add the air films. With air temperatures given, you must.
- **A5.** The frequency is 400 Hz, not mains. Reactance falls as frequency rises.
- **A6.** Use the mean speed, from flow rate divided by area.
- **A7.** The minus sign means the output is inverted. State it.
- **A8.** Power goes as the cube of the wind speed: a small error in speed is a large error in power.

If you missed two or more questions from one chapter, reread that chapter's recap before you start Set B.

## Set B ★★: two chapters each

In each of these, one half produces a number that the other half needs.

:::try Set B
Q: [6 marks] ★★ (#eng.thermo) **B1.** A compressor takes in 0.045 kg s⁻¹ of air at 290 K and raises its pressure six times. Its isentropic efficiency is 0.78. Find the outlet temperature, the shaft power, and the electrical energy used in 6.0 hours if the motor is 90% efficient.
H: Find the ideal (isentropic) outlet temperature first: \(T_2 = T_1 r_p^{(\gamma - 1)/\gamma}\).
H: For a compressor the real temperature rise is the ideal rise divided by the efficiency.
A: Ideal \(T_{2s} = 290 \times 6^{0.2857} = 484\,\mathrm K\) [M1].

Real \(T_2 = 290 + (483.9 - 290)/0.78 = 539\,\mathrm K\) [M1] [A1]. A real compressor wastes work as friction and eddies, which appear as extra heating of the air, so it ends hotter than the ideal one.

\(P = \dot mc_p\Delta T = 0.045 \times 1005 \times 248.5\) [M1] \(= 11.2\,\mathrm{kW}\) [A1].

Energy \(= 11.24 \times 6.0/0.90 = 74.9\,\mathrm{kWh}\) [B1].

**Check.** The air leaves at about 265 °C. Compressed air is hot; real machines cool it between stages.
Q: [7 marks] ★★ (#eng.flow) **B2.** A tank drains through the pipe below. The free surface is 4.2 m above the outlet, the pipe is 30 m long and 32 mm in diameter, its fittings have \(K = 3.5\) in total, and you may take \(f = 0.025\). Find the speed and flow rate, confirm the flow is turbulent, and compare the speed with the frictionless value.

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="A water tank with its free surface 4.2 metres above the outlet of a pipe. The pipe is 30 metres long and 32 millimetres in diameter and ends open to the air."><path class="ln" d="M20 20L20 80"/><path class="ln" d="M20 80L90 80"/><path class="ln" d="M90 80L90 20"/><path class="c2 sw2" d="M20 36L90 36"/><text class="tl" x="55" y="60" text-anchor="middle">tank</text><path class="ln thick" d="M90 76L130 76"/><path class="ln thick" d="M130 76L130 160"/><path class="ln thick" d="M130 160L310 160"/><path class="ln-m thin dash" d="M94 36L312 36"/><path class="ln-m thin" d="M270 36L270 160"/><path class="ln-m thin" d="M265 36L275 36"/><path class="ln-m thin" d="M265 160L275 160"/><text class="tl" x="277" y="102">4.2 m</text><text class="tl" x="196" y="150" text-anchor="middle">30 m of 32 mm pipe</text><text class="tl" x="310" y="180" text-anchor="end">outlet</text></svg><figcaption>Problem B2: a tank drained through a long pipe.</figcaption></figure>
:::

H: Apply the energy equation from the free surface to the outlet. Both are at atmospheric pressure.
H: The height \(z\) pays for the exit velocity head, the fittings and the pipe friction.
A: Write the energy equation from the free surface (speed almost zero) to the outlet. The height \(z\) must supply the speed of the leaving water, the "1" below, and every loss:
\(z = \dfrac{v^2}{2g}\left(1 + K + \dfrac{fL}{D}\right)\) [M1], with \(fL/D = 0.025 \times 30/0.032 = 23.4\) [B1].

\(v = \sqrt{\dfrac{2 \times 9.81 \times 4.2}{27.9}} = 1.72\,\mathrm{m\,s^{-1}}\) [M1] [A1].

\(\dot V = v\,\pi D^2/4 = 1.38 \times 10^{-3}\,\mathrm{m^3\,s^{-1}}\), about 1.4 litres per second [A1].

\(Re = 1000 \times 1.717 \times 0.032/10^{-3} = 55\,000\): turbulent [B1].

Without friction \(v = \sqrt{2gz} = 9.08\,\mathrm{m\,s^{-1}}\), so the pipe leaves less than a fifth of that [B1].
Q: [8 marks] ★★ (#eng.acpower) **B3.** A single-phase motor delivers 3.0 kW at an efficiency of 0.83 and a power factor of 0.72 lagging, from 230 V, 50 Hz. Its cable has a total resistance of 0.25 Ω. (a) Find the current. (b) Find the capacitance, in parallel with the motor, that raises the power factor to 0.95 lagging. (c) How much power does this save in the cable?
H: The capacitor supplies reactive power and takes no real power, so \(P\) is unchanged.
H: \(Q_C = P(\tan\varphi_1 - \tan\varphi_2) = \omega CV^2\).
A: **(a)** \(P = 3000/0.83 = 3614\,\mathrm{W}\) [B1]; \(I = P/(V\cos\varphi) = 21.8\,\mathrm{A}\) [M1] [A1].

**(b)** \(Q_C = 3614 \times (0.964 - 0.329) = 2296\,\mathrm{var}\) [M1]; \(C = \dfrac{2296}{2\pi \times 50 \times 230^2} = 138\,\mathrm{\mu F}\) [A1].

**(c)** New current \(= 3614/(230 \times 0.95) = 16.5\,\mathrm{A}\) [B1]. Cable loss falls from \(21.8^2 \times 0.25 = 119\,\mathrm{W}\) to \(68\,\mathrm{W}\) [M1], a saving of 51 W [A1].

**Check.** The motor itself still draws 21.8 A. Only the cable and supply see the smaller current.
Q: [7 marks] ★★ (#eng.sensors) **B4.** The thermistor below has 10 kΩ at 25 °C and \(B = 3950\,\mathrm K\), so that \(R = R_{25}\,e^{B(1/T - 1/298.15)}\). Find (a) its resistance at 60 °C, (b) the voltage at the junction, (c) the reading of the 10-bit converter, on a scale of 0 to 1023, and (d) the self-heating error, if the thermistor warms 1 K for each 2.0 mW.

:::html
<figure class="fig small"><svg viewBox="0 0 320 196" role="img" aria-label="A 4.7 kilohm resistor from plus 5 volts to a junction, and a thermistor from the junction to 0 volts. The junction connects to the input of a 10-bit analogue to digital converter."><path class="ln" d="M86 20L114 20"/><text class="tl" x="78" y="24" text-anchor="end">+5 V</text><path class="ln" d="M100 20L100 40"/><path class="ln" d="M100 72L100 92"/><rect class="fp s-ink sw1" x="94" y="40" width="12" height="32"/><circle class="fi" cx="100" cy="92" r="3"/><path class="ln" d="M100 92L100 112"/><path class="ln" d="M100 144L100 164"/><rect class="fp s-ink sw1" x="94" y="112" width="12" height="32"/><path class="ln thin" d="M80 144L88 144"/><path class="ln thin" d="M88 144L112 112"/><path class="ln" d="M100 164L100 172"/><path class="ln" d="M86 172L114 172"/><text class="tl" x="86" y="60" text-anchor="end">4.7 kΩ</text><text class="tl" x="80" y="132" text-anchor="end">thermistor</text><path class="ln" d="M100 92L190 92"/><rect class="f2 s-ink sw1" x="190" y="68" width="110" height="48"/><text class="tl" x="245" y="88.5" text-anchor="middle">10-bit ADC</text><text class="tl" x="245" y="103.5" text-anchor="middle">0 to 5 V</text></svg><figcaption>Problem B4: a thermistor in a potential divider, read by a microcontroller.</figcaption></figure>
:::

H: Temperatures in the exponent are in kelvin.
H: The junction voltage is \(5R/(4700 + R)\), and the power in the thermistor is \(I^2R\).
A: **(a)** \(R = 10\,000\,e^{3950(1/333.15 - 1/298.15)}\) [M1] \(= 2.49\,\mathrm{k\Omega}\) [A1].

**(b)** \(V = 5 \times \dfrac{2486}{4700 + 2486} = 1.73\,\mathrm{V}\) [M1] [A1].

**(c)** Reading \(= 1.730 \times 1023/5 = 353.9\). The converter drops the fraction (it rounds down), so it reads 353 [B1].

**(d)** \(I = 5/7186 = 0.696\,\mathrm{mA}\), \(P = I^2R = 1.20\,\mathrm{mW}\) [M1], so it reads about 0.6 K high [A1].

**Comment.** A 1 K rise lowers \(R\) by about 87 Ω and the junction voltage by about 40 mV. One count is \(5/1023 = 4.9\,\mathrm{mV}\), which is \(4.9/40 = 0.12\,\mathrm K\) here, so the self-heating is five counts. Power the divider only while you take a reading.
Q: [8 marks] ★★ (#eng.opamps) **B5.** Signals up to 1.2 kHz are sampled at 8 kHz by a 10-bit converter on a 5 V range. A first-order RC filter goes in front. (a) Choose \(R\) from E24, with \(C = 10\,\mathrm{nF}\), for a break frequency close to 2 kHz. (b) Find the gain at 1.2 kHz in dB. (c) Interference arrives at 7.0 kHz. The interference has an amplitude of 1 V. Where does it appear after sampling, and by how much does the filter cut it? (d) Is this enough?

:::html
<figure class="fig small"><svg viewBox="0 0 330 150" role="img" aria-label="A resistor R in series from the input to the output, and a 10 nanofarad capacitor from the output to 0 volts. The output feeds a converter that samples at 8 kilohertz."><circle class="fp s-ink sw1" cx="30" cy="40" r="3"/><path class="ln" d="M33 40L70.5 40"/><path class="ln" d="M102.5 40L140 40"/><rect class="fp s-ink sw1" x="70.5" y="34" width="32" height="12"/><circle class="fi" cx="140" cy="40" r="3"/><path class="ln" d="M140 40L140 74"/><path class="ln" d="M140 82L140 116"/><path class="ln sw2" d="M128 74L152 74"/><path class="ln sw2" d="M128 82L152 82"/><path class="ln" d="M30 116L250 116"/><circle class="fp s-ink sw1" cx="30" cy="116" r="3"/><path class="ln" d="M140 40L200 40"/><rect class="f2 s-ink sw1" x="200" y="20" width="100" height="40"/><text class="tl" x="250" y="44" text-anchor="middle">ADC, 8 kHz</text><path class="ln" d="M250 60L250 116"/><text class="tl" x="86" y="24" text-anchor="middle">R</text><text class="tl" x="160" y="82">10 nF</text><text class="tl" x="30" y="24" text-anchor="middle">signal</text><text class="tl" x="140" y="138" text-anchor="middle">0 V</text></svg><figcaption>Problem B5: a first-order low-pass filter before an analogue to digital converter.</figcaption></figure>
:::

H: \(f_b = 1/(2\pi RC)\), and the gain of a first-order low-pass is \(1/\sqrt{1 + (f/f_b)^2}\).
H: For the alias, subtract the sampling frequency. For (d), compare what is left with one step of the converter.
A: **(a)** \(R = \dfrac{1}{2\pi \times 2000 \times 10^{-8}} = 7.96\,\mathrm{k\Omega}\) [M1]; choose 8.2 kΩ, giving \(f_b = 1.94\,\mathrm{kHz}\) [A1].

**(b)** \(1/\sqrt{1 + (1200/1941)^2} = 0.851\), or \(-1.4\,\mathrm{dB}\) [M1] [A1].

**(c)** It aliases to \(8 - 7 = 1.0\,\mathrm{kHz}\), inside the wanted band [B1]. The gain at 7 kHz is 0.267, \(-11.5\,\mathrm{dB}\) [M1] [A1].

**(d)** No. The 1 V tone still leaves 0.27 V, about 55 steps of 4.9 mV. Use a steeper (higher order) filter, or sample much faster [B1].
Q: [6 marks] ★★ (#eng.digital) **B6.** A disc with 36 slots on a shaft gives pulses at 540 Hz. An 8-bit counter counts them for 0.25 s and is then read and cleared. Find (a) the shaft speed in rev/min, (b) the count, (c) the smallest change of speed the system can show, and (d) the highest speed it can measure.
H: One revolution gives 36 pulses. One count is one pulse in the 0.25 s window.
H: An 8-bit counter holds values from 0 to 255.
A: **(a)** \(540/36 = 15\) revolutions per second, 900 rev/min [B1].

**(b)** \(540 \times 0.25 = 135\) [B1].

**(c)** One count is \(1/(36 \times 0.25)\) rev s⁻¹ [M1] \(= 6.67\,\mathrm{rev\,min^{-1}}\) [A1].

**(d)** The counter holds 255 at most: \(255 \times 6.67\) [M1] \(= 1700\,\mathrm{rev\,min^{-1}}\) [A1]. Above that it wraps round and reads low. A longer window would show finer steps but overflow sooner.
Q: [7 marks] ★★ (#eng.energy) **B7.** A cabin with no mains has four 9 W lamps on for 5 hours a day and a 45 W fridge whose compressor runs 40% of the time. A 24 V battery supplies them through electronics that are 90% efficient. (a) Find the daily energy used. (b) Find the battery capacity in ampere-hours for two days without sun, using at most half the charge. (c) Find the peak power of solar panel needed, with 3.0 peak sun hours a day and 75% overall from panel to load.
H: Energy is power times the hours it is actually on.
H: A battery's energy is its voltage times its ampere-hours. Divide by the usable fraction and by the efficiency.
A: **(a)** Lamps \(36 \times 5 = 180\,\mathrm{Wh}\), fridge \(45 \times 0.40 \times 24 = 432\,\mathrm{Wh}\), total \(612\,\mathrm{Wh}\) [M1] [A1].

**(b)** \(\dfrac{612 \times 2}{24 \times 0.5 \times 0.90}\) [M1] [A1] \(= 113\,\mathrm{A\,h}\) [A1].

**(c)** \(612/(3.0 \times 0.75)\) [M1] \(= 272\,\mathrm{W}\) peak [A1].

**Decide.** The fridge uses most of the energy. A better insulated fridge is cheaper than more panel and battery.
Q: [7 marks] ★★ (#eng.control) **B8.** A motor reaches 18 rad s⁻¹ for each volt, with a time constant of 0.36 s. A proportional controller sets the voltage to \(K_p\) times the speed error. (a) Find the smallest \(K_p\) that keeps the steady error within 5% of the demanded speed. (b) Find the closed-loop time constant. (c) The demand steps from 0 to 100 rad s⁻¹ and the supply is 24 V. Comment.
H: With unit feedback the steady error is \(r/(1 + KK_p)\).
H: In (c), find the voltage the controller asks for at the first instant.
A: **(a)** \(\dfrac{1}{1 + 18K_p} \le 0.05\) [M1], so \(18K_p \ge 19\) and \(K_p \ge 1.06\,\mathrm{V\,s\,rad^{-1}}\) [A1].

**(b)** \(\tau_{cl} = 0.36/(1 + 19)\) [M1] \(= 18\,\mathrm{ms}\) [A1].

**(c)** At first the error is 100 rad s⁻¹, so the controller asks for 106 V [B1]. The supply gives 24 V, so the output saturates and the motor cannot respond in 18 ms [B1]. It runs flat out until the error is below \(24/1.056 = 23\,\mathrm{rad\,s^{-1}}\), and only then behaves as the linear model says [B1].

**Check.** At 24 V the motor tends to 432 rad s⁻¹, so it passes 77 rad s⁻¹ after \(-0.36\ln(1 - 77/432) = 0.07\,\mathrm s\).
:::

### After Set B: what joins the two halves

| Question | First half gives | Second half uses it for |
|---|---|---|
| B1 | the real temperature rise | power and energy |
| B2 | the speed from an energy balance | flow rate and \(Re\) |
| B3 | real and reactive power | capacitor and cable loss |
| B4 | the sensor's resistance | voltage, count and heating |
| B5 | the filter's gain | the size of the alias in steps |
| B6 | pulses per second | range and resolution |
| B7 | energy per day | battery and panel |
| B8 | the loop gain | what the hardware can really do |

Notice B8 and B5. A calculation gave a clean answer, and a second look at the real hardware changed it. Saturation, noise and tolerance are where neat models end.

Three habits would have saved marks in this set. Keep one more figure in the handed-over number than you will quote, or the second half drifts. Say which way a quantity goes: power taken in, power delivered, power lost. And when a part is chosen from a list or a series (B5's resistor, a capacitor, a motor), recalculate with the chosen value, because that is what will be built.

The first attempts that most often go wrong are these.

- **B1.** Using the efficiency the wrong way up. A compressor needs **more** work than the ideal one, so divide the ideal temperature rise by 0.78. A turbine gives less, so there you multiply.
- **B2.** Writing \(v = \sqrt{2gz}\) and then "taking off" friction. Friction depends on \(v\), so it has to be inside the equation from the start.
- **B3.** Subtracting power factors. \(0.95 - 0.72\) means nothing. Work with the reactive powers, which do add and subtract.
- **B4.** Putting 60 into the exponential instead of 333. The answer is then absurd, which is the check.
- **B5.** Quoting the cut in dB and stopping. Whether 11 dB is enough depends on the converter's step.
- **B6.** Rounding the count to a speed with more figures than it holds. One count is 6.7 rev/min, so "900.0" claims too much.
- **B7.** Forgetting that the fridge runs only part of the time, or that half the battery must stay unused.
- **B8.** Trusting a time constant when the supply cannot deliver what the controller asks.

## Set C ★★★: system designs

Allow 15 to 20 minutes each. Draw the chain first. Keep one more figure in your working than in your answer, and check that the powers add up.

| Design | The chain to draw |
|---|---|
| C1 | pipe, head, pump, motor, energy per day, panel and battery |
| C2 | layers, U-value, heat loss, yearly heat, fuel, cost and carbon |
| C3 | load, moment, strain, bridge voltage, amplifier, converter, grams |
| C4 | mains, peak, ripple, regulator heat, heat sink, junction temperature |
| C5 | heat capacity, time constant, controller gain, power limit, switching |

Cover the right-hand column and write each chain yourself before you look.

:::try Set C
Q: [14 marks] ★★★ (#eng.flow) **C1. Rainwater to the roof.** A pump lifts water from a ground tank to a roof tank whose water surface is 14 m higher. The smooth plastic pipe is 38 m long with a bore of 25 mm, and its fittings, including the loss at the exit, have \(K = 6\). The pump delivers 0.30 litres per second. (a) Find the speed and the Reynolds number. (b) Find the friction factor, using \(1/\sqrt f = -1.8\log_{10}(6.9/Re)\), and the head lost. (c) The pump is 45% efficient and its motor 70%. Find the electrical power. (d) Find the energy to lift 900 litres a day. (e) In winter there are 1.2 peak sun hours a day. The panel gives 80% of its rating in practice, and charging is 80% efficient. Choose a panel of 100, 175 or 250 W. (f) The 12 V battery must run the pump for 3 dull days, using half its charge at most. Choose 45, 75 or 100 A h. (g) A builder offers pipe of 15 mm bore instead. Evaluate.

:::html
<figure class="fig small"><svg viewBox="0 0 340 256" role="img" aria-label="A ground tank feeds a pump placed low beside it. A pipe 38 metres long rises to a tank in the roof, whose water surface is 14 metres above the ground tank surface. A solar panel charges a battery that runs the pump motor."><path class="ln" d="M14 180L14 228"/><path class="ln" d="M14 228L70 228"/><path class="ln" d="M70 228L70 180"/><path class="c2 sw2" d="M14 194L70 194"/><text class="tl" x="42" y="215" text-anchor="middle">ground</text><path class="ln thick" d="M70 222L96 222"/><circle class="f2 s-ink sw1" cx="110" cy="222" r="14"/><text class="tl" x="110" y="252" text-anchor="middle">pump</text><path class="ln thick" d="M124 222L150 222"/><path class="ln thick" d="M150 222L150 30"/><path class="ln thick" d="M150 30L186 30"/><path class="ln" d="M186 22L186 70"/><path class="ln" d="M186 70L250 70"/><path class="ln" d="M250 70L250 22"/><path class="c2 sw2" d="M186 46L250 46"/><text class="tl" x="218" y="16" text-anchor="middle">roof tank</text><path class="ln-m thin dash" d="M74 194L318 194"/><path class="ln-m thin dash" d="M254 46L318 46"/><path class="ln-m thin" d="M306 46L306 194"/><path class="ln-m thin" d="M301 46L311 46"/><path class="ln-m thin" d="M301 194L311 194"/><text class="tl" x="299" y="124" text-anchor="end">14 m</text><text class="tl" x="158" y="120">38 m, 25 mm</text><rect class="f2 s-ink sw1" x="172" y="206" width="70" height="36"/><text class="tl" x="207" y="228" text-anchor="middle">battery</text><path class="ln-m thin" d="M120 232L172 232"/><rect class="f2 s-ink sw1" x="262" y="206" width="66" height="36"/><text class="tl" x="295" y="220.5" text-anchor="middle">solar</text><text class="tl" x="295" y="235.5" text-anchor="middle">panel</text><path class="ln-m thin" d="M242 224L262 224"/></svg><figcaption>Problem C1: rainwater pumped from a ground tank to a roof tank, with a solar panel charging a battery.</figcaption></figure>
:::

H: The pump head is the height plus the head lost: \(H = 14 + (fL/D + K)v^2/2g\).
H: Hydraulic power is \(\rho g\dot VH\). Divide by each efficiency to work back to the battery.
H: For the panel, ask how many watt-hours it delivers to the battery per watt of rating each day.
A: **(a)** \(v = 0.30 \times 10^{-3}/(\pi \times 0.0125^2) = 0.611\,\mathrm{m\,s^{-1}}\) [M1]; \(Re = 15\,300\) [A1].

**(b)** \(f = 0.0276\) [M1]; \(fL/D + K = 41.9 + 6 = 47.9\), so \(h_f = 47.9 \times 0.611^2/19.62\) [A1] \(= 0.91\,\mathrm{m}\) [A1].

**(c)** \(H = 14.9\,\mathrm{m}\) [B1]. Hydraulic power \(= 1000 \times 9.81 \times 0.0003 \times 14.91 = 43.9\,\mathrm{W}\) [M1]; electrical power \(= 43.9/(0.45 \times 0.70) = 139\,\mathrm{W}\) [A1].

**(d)** \(900/0.30 = 3000\,\mathrm s\), so \(139 \times 3000/3600 = 116\,\mathrm{Wh}\) [A1].

**(e)** Rating \(= \dfrac{116}{1.2 \times 0.80 \times 0.80} = 151\,\mathrm{W}\) [M1]. Choose 175 W [A1].

**(f)** \(\dfrac{3 \times 116}{12 \times 0.5} = 58\,\mathrm{A\,h}\): choose 75 A h [A1].

**(g)** In 15 mm pipe \(v = 1.70\,\mathrm{m\,s^{-1}}\), \(f = 0.0243\) and the loss is 9.9 m, so \(H = 23.9\,\mathrm{m}\) [M1].

**Decision.** Refuse it. The power rises by 60%, to 223 W, so the panel needed (242 W) and the battery (93 A h) rise with it. The 25 mm pipe costs a little more once; the thin pipe costs energy every day [A1].

**Also** put the pump low, below the water in the ground tank if possible, so that it does not suck and cavitate.
Q: [14 marks] ★★★ (#eng.heat) **C2. Heating an old house.** The solid walls (92 m²) are 13 mm of plaster (\(k = 0.5\)) on 220 mm of brick (\(k = 0.6\)), with surface resistances of 0.13 and 0.04 m² K W⁻¹. There are windows of 17 m² (\(U = 1.6\)), a roof of 55 m² (\(U = 0.18\)) and a floor of 55 m² (\(U = 0.45\)), and ventilation loses 60 W K⁻¹. The proposal adds 90 mm of mineral wool (\(k = 0.040\)) inside the walls. (a) Find the wall U-value before and after. (b) Find the design heat loss before and after for 20 °C inside and \(-3\) °C outside. (c) The yearly heat demand is the heat-loss coefficient × 2200 kelvin-days. A boiler is 90% efficient. A heat pump has a seasonal COP of 2.8 with radiators at 55 °C, needed without insulation, or 3.6 at 40 °C, enough with it. Find the yearly gas or electricity for the four combinations. (d) Gas costs 7p per kWh and emits 0.18 kg CO₂e; electricity costs 27p and emits 0.15 kg. Compare cost and carbon. (e) Choose a heat pump of 4, 6 or 8 kW output (its rating at \(-3\) °C), and say what you would do first.

:::html
<figure class="fig small"><svg viewBox="0 0 340 200" role="img" aria-label="Two wall sections. Before: 13 millimetres of plaster then 220 millimetres of brick. After: 90 millimetres of mineral wool added inside the same plaster and brick. Inside is 20 degrees Celsius on the left of each, outside minus 3 on the right."><rect class="f2 s-ink sw1" x="40" y="34" width="8" height="124"/><rect class="fm s-ink sw1" x="48" y="34" width="60" height="124"/><text class="tl" x="72" y="20" text-anchor="middle">before</text><text class="tl" x="78" y="100" text-anchor="middle">brick</text><rect class="f1 s-ink sw1" x="186" y="34" width="40" height="124"/><rect class="f2 s-ink sw1" x="226" y="34" width="8" height="124"/><rect class="fm s-ink sw1" x="234" y="34" width="60" height="124"/><text class="tl" x="240" y="20" text-anchor="middle">after</text><text class="tl" x="264" y="100" text-anchor="middle">brick</text><text class="tl" x="206" y="100" text-anchor="middle">wool</text><text class="tl" x="8" y="178">20 °C</text><text class="tl" x="128" y="178" text-anchor="end">−3 °C</text><text class="tl" x="166" y="178">20 °C</text><text class="tl" x="322" y="178" text-anchor="end">−3 °C</text><text class="tl" x="72" y="194" text-anchor="middle">13 + 220 mm</text><text class="tl" x="240" y="194" text-anchor="middle">90 mm wool added</text></svg><figcaption>Problem C2: the solid wall before and after internal insulation, inside on the left.</figcaption></figure>
:::

H: Add the resistances \(L/k\) and the two surface resistances, then invert. Never add U-values.
H: The heat-loss coefficient is the sum of \(UA\) for every surface, plus the ventilation figure.
H: A kelvin-day is 24 watt-hours for each W K⁻¹. A heat pump's electricity is the heat divided by the COP.
A: **(a)** Before: \(R = 0.13 + 0.026 + 0.367 + 0.04 = 0.563\), \(U = 1.78\,\mathrm{W\,m^{-2}\,K^{-1}}\) [M1] [A1].

After: \(R = 0.563 + 0.090/0.040 = 2.81\), \(U = 0.356\) [A1].

**(b)** Coefficient before \(= 163.5 + 27.2 + 9.9 + 24.75 + 60 = 285\,\mathrm{W\,K^{-1}}\) [M1]; heat loss \(= 285.4 \times 23 = 6.56\,\mathrm{kW}\) [A1]. After: \(155\,\mathrm{W\,K^{-1}}\) and 3.55 kW [A1].

**(c)** Heat demand \(= H \times 2200 \times 24\): 15.1 MWh before and 8.16 MWh after [M1] [A1].

**(d)**

| Option | Fuel / MWh | Cost / £ per year | Carbon / t CO₂e |
|---|---|---|---|
| boiler, no insulation | 16.7 gas | 1170 | 3.01 |
| heat pump only | 5.38 electric | 1450 | 0.81 |
| insulation and boiler | 9.07 gas | 635 | 1.63 |
| insulation and heat pump | 2.27 electric | 612 | 0.34 |

[A1] [A1] [A1] [A1] (one for the fuel column, one for cost, one for carbon, one for using 40 °C only when insulated)

**(e)** After insulation the design loss is 3.55 kW: the 4 kW pump [B1].

**Decision.** Insulate first. A heat pump alone cuts carbon by almost three quarters but raises the bill by £280 a year at these prices, and needs an 8 kW unit for 6.56 kW of loss. With insulation the unit is half the size and the bill is the lowest of all [B1].

**Assumption to worry about:** internal insulation on a solid brick wall moves the dew point into the wall. It needs a designed vapour control layer, as [Heat transfer](#eng.heat) explains.
Q: [12 marks] ★★★ (#eng.sensors) **C3. A parcel scale.** The load cell is an aluminium 6082-T6 cantilever 20 mm wide, with a gauge above and below, each 120 mm from the load. The full load is 10 kg. The gauges have a gauge factor of 2.1 and the bridge supply is 5.0 V. (a) Choose a thickness of 4, 5 or 6 mm: the thinnest with a safety factor of at least 1.5 on yield (260 MPa, \(E = 70\,\mathrm{GPa}\)). (b) Find the strain and the bridge output at full load. (c) An instrumentation amplifier of gain \(1 + 50\,000/R_G\) feeds a converter with a 5.0 V range. Choose an E24 \(R_G\) giving an output near 4.5 V at full load, never above 5 V. (d) The scale must resolve 1 g. Choose a 10-, 12-, 14- or 16-bit converter. (e) Name one other effect that would spoil 1 g, and its cure.

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Top: an aluminium cantilever 20 millimetres wide, fixed at the left, with one strain gauge on top and one underneath near the fixed end, and a load 120 millimetres from the gauges. Bottom: the two gauges form one side of a bridge across 5 volts and two fixed resistors form the other; the output V is taken between the two mid-points."><path class="ln thick" d="M30 16L30 64"/><path class="ln thin" d="M30 16l-8 7M30 24l-8 7M30 32l-8 7M30 40l-8 7M30 48l-8 7M30 56l-8 7"/><rect class="fm s-ink sw1" x="30" y="36" width="210" height="8"/><rect class="fi" x="44" y="30" width="24" height="6"/><rect class="fi" x="44" y="44" width="24" height="6"/><text class="tl" x="58" y="20" text-anchor="middle">R1</text><text class="tl" x="58" y="66" text-anchor="middle">R2</text><path class="c1 sw2" d="M236 46L236 76" marker-end="url(#ahs)"/><text class="tl" x="252" y="72">mg</text><path class="ln-m thin" d="M56 86L236 86"/><path class="ln-m thin" d="M56 81L56 91"/><path class="ln-m thin" d="M236 81L236 91"/><text class="tl" x="146" y="103" text-anchor="middle">120 mm</text><path class="ln" d="M90 124L250 124"/><path class="ln" d="M90 236L250 236"/><text class="tl" x="82" y="128" text-anchor="end">5 V</text><text class="tl" x="82" y="240" text-anchor="end">0 V</text><path class="ln" d="M130 124L130 136"/><path class="ln" d="M130 168L130 180"/><rect class="fp s-ink sw1" x="124" y="136" width="12" height="32"/><path class="ln" d="M130 180L130 192"/><path class="ln" d="M130 224L130 236"/><rect class="fp s-ink sw1" x="124" y="192" width="12" height="32"/><path class="ln" d="M210 124L210 136"/><path class="ln" d="M210 168L210 180"/><rect class="fp s-ink sw1" x="204" y="136" width="12" height="32"/><path class="ln" d="M210 180L210 192"/><path class="ln" d="M210 224L210 236"/><rect class="fp s-ink sw1" x="204" y="192" width="12" height="32"/><circle class="fi" cx="130" cy="180" r="3"/><circle class="fi" cx="210" cy="180" r="3"/><path class="ln" d="M130 180L154 180"/><path class="ln" d="M186 180L210 180"/><text class="tl" x="170" y="184" text-anchor="middle">V</text><text class="tl" x="116" y="156" text-anchor="end">R1</text><text class="tl" x="116" y="214" text-anchor="end">R2</text><text class="tl" x="224" y="156">R</text><text class="tl" x="224" y="214">R</text></svg><figcaption>Problem C3: the load cell beam with a gauge above and below, and the half bridge they form.</figcaption></figure>
:::

H: The moment at the gauges is \(mg \times 0.120\), and \(Z = bt^2/6\).
H: One gauge stretches while the other is squashed, so the bridge gives twice the output of a single active gauge.
H: One step of the converter is \(5/2^n\) volts. Compare it with the output voltage that 1 g produces.
A: **(a)** \(M = 10 \times 9.81 \times 0.120 = 11.8\,\mathrm{N\,m}\). With 4 mm, \(\sigma = M/Z = 221\,\mathrm{MPa}\), factor 1.18 [M1]. With 5 mm, \(Z = 83.3\,\mathrm{mm^3}\), \(\sigma = 141\,\mathrm{MPa}\), factor 1.84 [A1]. Choose 5 mm [A1].

**(b)** \(\varepsilon = \sigma/E = 2020 \times 10^{-6}\) [B1]. The two gauges change by \(+\Delta R\) and \(-\Delta R\), so \(V = V_s\,GF\varepsilon/2 = 5 \times 2.1 \times 0.002018/2 = 10.6\,\mathrm{mV}\) [B1].

**(c)** Gain wanted \(= 4.5/0.01059 = 425\), so \(R_G = 50\,000/424 = 118\,\mathrm{\Omega}\) [M1]. Choose 120 Ω [A1]: gain 418, output 4.43 V [A1].

**(d)** 1 g gives \(4.425/10\,000 = 0.443\,\mathrm{mV}\) [M1]. Steps: 12-bit 1.22 mV (2.8 g), 14-bit 0.305 mV (0.69 g) [A1]. Choose 14 bits [A1].

**(e)** Temperature drift of the amplifier's offset, creep of the glue, or noise: zero the scale before each reading, and average many samples [B1].

**Check.** 10.6 mV from 5 V is only 2 mV per volt, which is why the amplifier matters. Taking 120 mm from the wall to the load, the tip deflection is \(mgL^3/(3EI)\) with \(I = 20 \times 5^3/12 = 208\,\mathrm{mm^4}\), about 3.9 mm, so add a stop to protect the beam from overload.
Q: [14 marks] ★★★ (#eng.electronics) **C4. A 12 V supply.** A transformer secondary gives 15 V rms at 50 Hz to a bridge rectifier, a reservoir capacitor and a linear regulator that holds 12.0 V at 0.60 A. The regulator needs at least 14.0 V at its input. The mains may be 10% high or low. (a) Find the lowest peak voltage on the capacitor. (b) Choose a capacitor of 1000, 2200 or 3300 µF, each with a tolerance of \(-20\%\). (c) With the capacitor at its nominal value, find the regulator's greatest average dissipation. (d) Its thermal resistance junction to case is 4.0 K W⁻¹ and case to sink 0.5 K W⁻¹. The junction must stay below 110 °C in air at 45 °C. Choose a heat sink of 12, 9, 6 or 4 K W⁻¹ and find the junction temperature. (e) Find the efficiency of the regulator stage then, and suggest a better design.

:::html
<figure class="fig small"><svg viewBox="0 0 340 160" role="img" aria-label="A 15 volt rms transformer secondary feeds a bridge rectifier. A reservoir capacitor C sits across the rectifier output, followed by a 12 volt linear regulator on a heat sink and a load taking 0.60 amps."><rect class="f2 s-ink sw1" x="8" y="40" width="66" height="48"/><text class="tl" x="41" y="60.5" text-anchor="middle">15 V</text><text class="tl" x="41" y="75.5" text-anchor="middle">rms a.c.</text><path class="ln" d="M74 50L90 50"/><path class="ln" d="M74 78L90 78"/><rect class="f2 s-ink sw1" x="90" y="40" width="60" height="48"/><text class="tl" x="120" y="68" text-anchor="middle">bridge</text><path class="ln" d="M150 50L206 50"/><path class="ln" d="M160 130L316 130"/><path class="ln" d="M150 78L160 78"/><path class="ln" d="M160 78L160 130"/><circle class="fi" cx="182" cy="50" r="3"/><path class="ln" d="M182 50L182 86"/><path class="ln" d="M182 94L182 130"/><path class="ln sw2" d="M170 86L194 86"/><path class="ln sw2" d="M170 94L194 94"/><circle class="fi" cx="182" cy="130" r="3"/><text class="tl" x="200" y="110">C</text><rect class="f2 s-ink sw1" x="206" y="34" width="72" height="34"/><text class="tl" x="242" y="55" text-anchor="middle">12 V reg</text><path class="ln" d="M242 68L242 130"/><circle class="fi" cx="242" cy="130" r="3"/><text class="tl" x="242" y="20" text-anchor="middle">on a heat sink</text><path class="ln" d="M278 50L316 50"/><path class="ln" d="M316 50L316 74"/><path class="ln" d="M316 106L316 130"/><rect class="fp s-ink sw1" x="310" y="74" width="12" height="32"/><text class="tl" x="300" y="150" text-anchor="middle">load 0.60 A</text></svg><figcaption>Problem C4: the parts of the power supply.</figcaption></figure>
:::

H: Peak \(= \sqrt2 V_{rms} - 1.4\) through a bridge. The lowest mains gives the hardest case for the ripple.
H: The ripple is \(V_r = I/(f_rC)\) with \(f_r = 100\,\mathrm{Hz}\). The highest mains gives the hardest case for heat.
H: The average input is about the peak minus half the ripple. The thermal resistances are in series.
A: **(a)** \(0.9 \times 15 \times \sqrt2 - 1.4 = 17.7\,\mathrm{V}\) [M1] [A1].

**(b)** Ripple allowed \(= 17.69 - 14.0 = 3.69\,\mathrm{V}\) [B1], so \(C \ge 0.60/(100 \times 3.69) = 1630\,\mathrm{\mu F}\) [M1] [A1]. 1000 µF is too small. 2200 µF is at least 1760 µF, so choose it [A1].

**(c)** High peak \(= 1.1 \times 21.21 - 1.4 = 21.9\,\mathrm{V}\); ripple \(2.73\,\mathrm{V}\). The capacitor voltage falls almost in a straight line between charges, so its average is the peak minus half the ripple, 20.6 V [M1]. \(P = (20.57 - 12.0) \times 0.60\) [M1] \(= 5.14\,\mathrm{W}\) [A1].

**(d)** Total allowed \(= (110 - 45)/5.14 = 12.6\,\mathrm{K\,W^{-1}}\), so the sink must be at most \(8.1\,\mathrm{K\,W^{-1}}\) [M1] [A1]. Choose 6 K W⁻¹ [A1]: \(\theta_j = 45 + 5.14 \times 10.5 = 99\,\mathrm{^\circ C}\) [A1].

**(e)** \(12 \times 0.6/(20.57 \times 0.6) = 58\%\). A switching regulator would waste far less, and need little or no heat sink [B1].

**Check** the limits: at low mains and smallest capacitor the trough is \(17.69 - 3.41 = 14.3\,\mathrm{V}\), still above 14.0 V.
Q: [12 marks] ★★★ (#eng.control) **C5. A warm water tank.** An insulated tank in a workshop holds 60 litres of water for rinsing parts, at 45 °C in a room at 18 °C. It loses 6.5 W for each kelvin above the room. Its heater gives at most 1.5 kW. (a) Find the thermal time constant. (b) Find the power needed to hold 45 °C. (c) A proportional controller gives \(K_p\) watts per kelvin of error. Find the smallest \(K_p\) for a steady error of 1.0 K or less after a step from 18 °C to a 45 °C set point, and the closed-loop time constant. (d) Below what temperature is the heater flat out, and how long does it take from 18 °C to reach that temperature? (e) Instead, an on–off thermostat switches between 44 and 45 °C. Find the off time and the on time. (f) Which would you use?

:::html
<figure class="fig small"><svg viewBox="0 0 340 200" role="img" aria-label="An insulated tank holding 60 litres of water with a heating element near the bottom and a temperature sensor. The sensor feeds a controller that switches the heater."><rect class="f1 s-ink sw2" x="40" y="30" width="120" height="140"/><text class="tl" x="100" y="84" text-anchor="middle">60 L water</text><path class="ln" d="M60 150L68 140"/><path class="ln" d="M68 140L80 160"/><path class="ln" d="M80 160L92 140"/><path class="ln" d="M92 140L104 160"/><path class="ln" d="M104 160L116 140"/><path class="ln" d="M116 140L124 150"/><text class="tl" x="100" y="128" text-anchor="middle">heater</text><circle class="fp s-ink sw1" cx="138" cy="56" r="6"/><text class="tl" x="100" y="52" text-anchor="middle">sensor</text><rect class="f2 s-ink sw1" x="230" y="42" width="90" height="36"/><text class="tl" x="275" y="64" text-anchor="middle">controller</text><path class="ln" d="M144 56L230 56"/><path class="ln" d="M275 78L275 150"/><path class="ln" d="M275 150L124 150"/><text class="tl" x="268" y="120" text-anchor="end">power</text><text class="tl" x="100" y="190" text-anchor="middle">room at 18 °C</text></svg><figcaption>Problem C5: an electrically heated water tank with a temperature sensor and a controller.</figcaption></figure>
:::

H: A lumped body has \(\tau = mc/(UA)\), with \(UA = 6.5\,\mathrm{W\,K^{-1}}\) here.
H: The plant gain is \(1/UA\) kelvin per watt. The steady error is the step divided by \(1 + K_p/(UA)\).
H: At full power the temperature rises exponentially towards \(18 + 1500/6.5\) °C, with the same time constant.
A: **(a)** \(\tau = \dfrac{60 \times 4180}{6.5} = 38\,600\,\mathrm s\), 10.7 hours [M1] [A1].

**(b)** \(6.5 \times 27 = 176\,\mathrm{W}\) [B1].

**(c)** \(27/(1 + K_p/6.5) \le 1.0\) [M1], so \(K_p \ge 169\,\mathrm{W\,K^{-1}}\) [A1]; \(\tau_{cl} = 38\,585/27 = 1430\,\mathrm s\), 24 minutes [A1].

**(d)** Flat out while \(169e \ge 1500\), that is below \(45 - 8.9 = 36.1\,\mathrm{^\circ C}\) [B1]. At constant power \(P\) the temperature is \(\theta = 18 + \dfrac{P}{UA}(1 - e^{-t/\tau})\), heading for \(18 + 1500/6.5 = 249\,\mathrm{^\circ C}\) if it never switched off (and never boiled). \(36.1 - 18 = 230.8(1 - e^{-t/\tau})\) [M1], so \(t = 3160\,\mathrm s\), about 53 minutes [A1].

**(e)** Cooling at 176 W, 1 K takes \(250\,800/175.5 = 1430\,\mathrm s\); heating with \(1500 - 176 = 1320\,\mathrm{W}\) net takes 189 s [M1] [A1]. A cycle lasts about 27 minutes.

**(f)** **Decision.** The on–off thermostat. A switch every 27 minutes wears a relay very little, and \(\pm 0.5\,\mathrm K\) is close enough for water used to rinse parts. Use PI control only if a process needs a much closer temperature. Either way fit an independent over-temperature cut-out [B1].

**Safety.** Do not store hot water for taps and showers like this. Harmful Legionella bacteria can grow in warm stored water, so the Health and Safety Executive says to store hot water at 60 °C or more.
:::

### How the five designs were set up

Read these after marking. Each explains the one choice that shaped the method.

**C1 is an energy chain with one awkward link.** Every link is a multiplication by an efficiency, except the pipe, where the loss depends on the speed. So the pipe is solved first. Notice that the head lost, 0.91 m, is small beside the 14 m lift. That is what a well-chosen pipe looks like: friction under about a tenth of the total. It also means a rough friction factor would do, whereas in the 15 mm pipe it matters a great deal. The panel is sized on winter sun, not the yearly average, because the pump must work in the worst month. The battery is sized on days without sun, which is a separate question from the panel.

**C2 turns a building into two numbers.** The first is the heat-loss coefficient in W K⁻¹. Once you have it, the design power is that number times the temperature difference on a cold day, and the yearly energy is that number times the kelvin-days. The first sizes the heat pump. The second sets the bill. The walls were more than half of the loss before insulation, so they were the place to spend. After it, ventilation leads with 60 W K⁻¹, the walls lose 33 and the windows 27, so more wall insulation would give little.

**C3 is a signal chain in which each stage has a limit.** The beam must be thin enough to strain and thick enough not to yield. The gain must be large enough to use the converter's range and small enough not to hit the rail, so you round \(R_G\) **up** to the next E24 value, which rounds the gain down. The converter must have steps finer than the smallest change you care about. Resolution is not accuracy: a 14-bit converter shows 1 g steps even if drift makes the reading wrong by 20 g.

**C4 has two worst cases that pull opposite ways.** Low mains makes the ripple trough come close to the regulator's minimum. High mains makes the regulator drop more voltage and run hotter. A single "typical" calculation would miss both. A bigger capacitor helps the trough, but raises the average input and so the heat slightly, and it draws taller charging pulses through the diodes.

**C5 compares two controllers on the same plant.** The plant is slow, with a time constant of hours, so almost any sensible controller is stable and the choice rests on accuracy, cost and wear. The proportional controller needs a large gain to remove error, and a large gain simply saturates the heater for most of the warm-up. At that point it behaves like the thermostat anyway.

### Change one thing

Try each before you read the reply.

**C1, if the lift were 20 m.** The pump head becomes about 20.9 m, and the electrical power rises from 139 W to about 195 W. Daily energy rises in the same ratio, to 163 Wh. The panel must be at least 212 W, so choose 250 W, and the battery at least 81 A h, so choose 100 A h.

**C2, if electricity cost 21p.** The heat pump alone would cost \(5.38 \times 210 = £1130\) a year, slightly below the gas boiler at £1170. A heat pump breaks even on running cost when the price of electricity divided by the price of gas equals its COP divided by the boiler efficiency, here \(2.8/0.9 = 3.1\). At 27p and 7p the price ratio is 3.9; at 21p and 7p it is 3.0.

**C3, with one gauge instead of two.** The output halves to 5.3 mV and temperature changes no longer cancel. The same scale would then need a gain near 850 and a dummy gauge.

**C4, if the load drew 1.0 A.** Dissipation becomes about 7.7 W, so the sink must be just under \(4.0\,\mathrm{K\,W^{-1}}\). The 6 K W⁻¹ sink would let the junction reach 125 °C, and even the 4 K W⁻¹ sink leaves nothing to spare. Worse, at low mains the smallest 2200 µF capacitor now falls to 12.0 V, below the 14.0 V the regulator needs. Both the capacitor and the sink must change.

**C5, with 40 mm of extra insulation halving \(UA\).** The holding power halves to 88 W and the time constant doubles to 21 hours. The thermostat now switches about every 50 minutes.

### After Set C: what makes a system design good

- **Follow the whole chain.** In C1 a cheap part (the pipe) set the size of every expensive one. Improve the earliest loss first.
- **Design for the worst case of each quantity, and the worst case may differ.** In C4 low mains tests the ripple, high mains tests the heat, and a low-value capacitor tests both.
- **Let the data pick the order.** Insulation first, then the heat pump it allows. A supply first, then the heat sink it needs.
- **Say what you did not model.** Condensation in C2, offset drift in C3, failure of the thermostat in C5.
- **Compare with something you know.** A house losing 6.6 kW on a cold day is like three kettles running without a break. A pump of 140 W is a bright old light bulb. If your figure is a hundred times that, look for a unit slip.

### In an interview

Interviewers often give a system and watch you take it apart. Say the chain aloud, name what you would need to know, and estimate it: "I do not know the pump's efficiency, so I will take a half and see how much it matters." When you finish, volunteer the weakest assumption before you are asked. A clear method with a rough number beats a precise number that you cannot explain.

## Open problems

These have several right answers. State your assumptions, work to one or two figures, and give a range, using the Fermi method of [Units and estimation](#eng.units). Each has one model answer.

A marker wants a model simple enough to calculate, numbers you can defend from everyday experience, and a sentence on which assumption moves the answer most.

Three tricks help. Break a number you do not know into ones you do: nobody knows "a family's hot water energy", but you know how long a shower lasts and roughly how much a shower head delivers. Round each input to one figure, so that the errors have some chance of cancelling. Then give the range by running the sum again with your lowest and highest values for the input you trust least.

:::try Open problems
Q: (#eng.energy) **O1.** Estimate the energy a family of four uses in a year to heat shower water.
H: Start with one shower: its volume and its temperature rise.
A: **Assume** one shower each a day, 7 minutes at 8 litres per minute (56 kg), heated from 10 °C to 40 °C.

One shower \(= 56 \times 4180 \times 30 = 7.0\,\mathrm{MJ}\). A year of four a day is 10.3 GJ, about 2800 kWh.

**Range:** 1500 to 4000 kWh. Shower length and frequency matter most; a water-saving head halves the answer.
Q: (#eng.fluids) **O2.** A stream in a field drops 5 m over a short stretch. Estimate the electrical power a small hydro turbine could give.
H: Estimate the flow by the width, the depth and the speed of a floating stick.
A: **Assume** a stream 1.0 m wide and 0.15 m deep moving at 0.4 m s⁻¹: 0.06 m³ s⁻¹. Take half, leave the rest for the stream's life, and take the turbine and generator together as 60% efficient.

\(P = \eta\rho g\dot VH = 0.6 \times 1000 \times 9.81 \times 0.03 \times 5 = 0.9\,\mathrm{kW}\).

**Range:** 0.3 to 2 kW. The flow falls in summer, so a year at half power gives about 3.9 MWh. A real scheme would need permission to use the water.
Q: (#eng.signals) **O3.** Estimate the storage a security camera needs for one week.
H: Start with the raw data rate: pixels × bits × frames per second.
A: **Assume** 1920 × 1080 pixels, 24 bits each, 15 frames a second: \(746\,\mathrm{Mbit\,s^{-1}}\) raw. Compression by about 100 gives \(7.5\,\mathrm{Mbit\,s^{-1}}\).

In a week: \(7.46 \times 10^6 \times 604\,800/8 = 560\,\mathrm{GB}\).

**Range:** 200 GB to 1 TB. The compression ratio is the least certain number: a still scene compresses far better than a busy one.
:::

## Which question uses what

| Question | Chapters | What it tests |
|---|---|---|
| A1 | Circuit analysis | Thévenin |
| A2 | Fluid statics | pressure at depth |
| A3 | Signals | aliasing |
| A4 | Heat transfer | conduction |
| A5 | AC power | reactance |
| A6 | Real flow | Reynolds number |
| A7 | Op-amps | inverting gain |
| A8 | Energy | wind power |
| B1 | Thermodynamics, Energy | compressor |
| B2 | Real flow, Fluid statics | pipe drainage |
| B3 | AC power, Motors | power factor |
| B4 | Sensors, Microcontrollers | thermistor chain |
| B5 | Op-amps and filters, Signals | anti-alias filter |
| B6 | Digital, Sensors | counting speed |
| B7 | Energy, Circuit analysis | off-grid supply |
| B8 | Control, Motors | loop and saturation |
| C1 | Real flow, Motors, Energy | solar pumping |
| C2 | Heat, Cycles, Energy | house heating |
| C3 | Bending, Sensors, Signals | weighing machine |
| C4 | Electronics, AC power, Heat | power supply |
| C5 | Heat, Control, Circuits | tank temperature |
| O1 to O3 | Energy, Fluids, Signals | estimating |

:::recap
- Draw the chain and label what passes along each link: that is where one method hands over to the next.
- Energy and mass must add up. Divide by efficiencies as you work back towards the source.
- Gas laws and radiation need kelvin and absolute pressure.
- Design for the worst case of each limit: low supply for ripple, high supply for heat.
- A linear model ends at the supply rails, at noise and at tolerances. Check them.
- Choose from the sizes on offer by rounding the safe way, then recheck.
- End with a decision, its reason and the assumption that worries you most.
:::

:::links
- practise: [I Want to Study Engineering](https://i-want-to-study-engineering.org/) · i-want-to-study-engineering.org · problems that do not name the method
- practise: [Isaac Science](https://isaacscience.org/) · Isaac Science · circuits, heat and fluids with hints
- watch: [LearnChemE fluid mechanics](https://learncheme.com/screencasts/fluid-mechanics/) · LearnChemE · worked pipe and pump problems
- explore: [Falstad circuit simulator](https://www.falstad.com/circuit/) · Falstad · build the supply or filter and watch it
- read: [MIT thermodynamics notes](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/notes.html) · MIT · a second explanation of the laws and cycles
Links checked 23 December 2026.
:::

Next: [ESAT guide: Mathematics 1, Mathematics 2 and Physics](#eng.exam.esat)

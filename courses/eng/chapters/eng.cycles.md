@chapter eng.cycles
@title Engines, power stations and heat pumps
@level a2
@paper First-year degree: thermofluids · AQA Physics option: Engineering Physics
@time 8–10 hours
@summary Join thermodynamic processes into a loop and you have an engine, or, run backwards, a heat pump. You will work out the petrol, diesel, gas-turbine and steam cycles, find how far real machines fall short, and compare a heat pump with a boiler.

:::why
Cars, ships, aircraft, power stations and fridges all repeat one loop of processes thousands of times. The loop's shape decides how much of the fuel's energy becomes work. Knowing where the rest goes is how engineers make a machine burn less and emit less.
:::

## Before you start

You need the first law, the four processes, the steady-flow energy equation and the second law from [Engineering thermodynamics](#eng.thermo). Torque and power of a rotating shaft come from [Rotating machinery](#eng.rotation).

:::try Warm-up
Q: (#eng.thermo) What is the work done by a gas in a constant-volume process?
A: Zero: the boundary does not move.
Q: (#eng.thermo) Air at 300 K is compressed adiabatically to one tenth of its volume. Find the new temperature.
A: \(T_2 = 300 \times 10^{0.4} = 754\,\mathrm K\).
Q: (#eng.rotation) A shaft turns at 3000 revolutions per minute with a torque of 50 N m. Find the power.
A: \(\omega = 314\,\mathrm{rad\,s^{-1}}\), so \(P = T\omega = 15.7\,\mathrm{kW}\).
:::

## Going round a loop

An engine cannot just expand a hot gas once. To keep delivering work it must get the gas back to where it started and do it again.

:::def Thermodynamic cycle
A series of processes that returns a system to its starting state.
:::

Two facts follow at once. Back at the start, every property has its first value, so over a whole cycle \(\Delta U = 0\). The first law then says that the net work equals the net heat:

:::key One cycle
\[W_{\text{net}} = Q_{\text{in}} - Q_{\text{out}} \qquad \eta = \frac{W_{\text{net}}}{Q_{\text{in}}} = 1 - \frac{Q_{\text{out}}}{Q_{\text{in}}}\]
\(Q_{\text{in}}\) is all the heat taken in and \(Q_{\text{out}}\) all the heat rejected, both counted as positive sizes. On a p–V diagram, \(W_{\text{net}}\) is the **area enclosed by the loop**.
:::

Why the area? Along the top of the loop the gas expands and does work equal to the area under that path. Along the bottom it is pushed back and takes in a smaller amount, the area under the lower path. The difference is the area between them. A loop traced **clockwise** gives out work: it is an engine. A loop traced anticlockwise takes work in: it is a heat pump or a refrigerator.

:::eg Air goes round a rectangle on a p–V diagram: from A (100 kPa, 1.0 litre, 300 K) at constant volume to B (400 kPa), at constant pressure to C (3.0 litres), at constant volume to D (100 kPa) and at constant pressure back to A. Find the net work and the efficiency.
**Net work** is the area: \(W = (400 - 100) \times (3.0 - 1.0) = 600\,\mathrm J\) [M1] [A1]

**Temperatures:** from \(pV/T\) constant, \(T_B = 1200\,\mathrm K\), \(T_C = 3600\,\mathrm K\), \(T_D = 900\,\mathrm K\). [B1]

**Mass:** \(m = \dfrac{100\,000 \times 0.0010}{287 \times 300} = 1.161 \times 10^{-3}\,\mathrm{kg}\) [B1]

**Heat in** happens where the temperature rises, along AB and BC:
\[\begin{aligned} Q_{AB} &= mc_v \times 900 = 751\,\mathrm J \\ Q_{BC} &= mc_p \times 2400 = 2801\,\mathrm J \end{aligned}\] [M1] [A1]

**Efficiency:** \(\eta = \dfrac{600}{751 + 2801} = 16.9\%\) [M1] [A1]

**Check.** The heat out along CD and DA is \(2252 + 700 = 2952\,\mathrm J\), and \(3552 - 2952 = 600\,\mathrm J\). The efficiency is poor, far below the Carnot value of \(1 - 300/3600 = 92\%\), because much of the heat goes in at low temperatures. The shape of the loop matters.
:::

:::warn Signs differ between courses
This course writes the first law as \(\Delta U = Q - W\), with \(W\) done **by** the gas. [Thermodynamics](#phys.thermo) in Cambridge Physics writes \(\Delta U = q + W\), with \(W\) done **on** the gas. Here \(W_{\text{net}}\) is positive for an engine, which gives out work.
:::

## The four-stroke petrol engine

A piston slides in a cylinder and turns a crank, the [slider-crank mechanism](#eng.mechanics). The piston's highest point is **top dead centre** (TDC) and its lowest is **bottom dead centre** (BDC).

:::steps
1. **Induction.** The piston goes down with the inlet valve open and draws in a mixture of air and petrol.
2. **Compression.** Both valves shut and the piston rises, squeezing the mixture.
3. **Power.** Near TDC a spark ignites the mixture. The hot gas pushes the piston down.
4. **Exhaust.** The exhaust valve opens and the rising piston pushes the burnt gas out.
:::

One power stroke takes place every **two** revolutions of the crankshaft. A two-stroke engine squeezes all four jobs into one revolution.

:::def Compression ratio
The volume in the cylinder with the piston at bottom dead centre divided by the volume with the piston at top dead centre: \(r = V_1/V_2\).
:::

The volume the piston sweeps between the two is the **swept volume**, and the small space left above it at TDC is the **clearance volume**.

:::eg A four-cylinder engine has a bore (cylinder diameter) of 80 mm, a stroke of 90 mm and a clearance volume of 50 cm³ in each cylinder. Find the engine capacity and the compression ratio.
**Swept volume:** \(\dfrac{\pi \times 8.0^2}{4} \times 9.0 = 452\,\mathrm{cm^3}\) per cylinder [M1] [A1]

**Capacity:** \(4 \times 452 = 1810\,\mathrm{cm^3}\), a "1.8 litre" engine. [B1]

**Compression ratio:** \(r = \dfrac{452 + 50}{50} = 10.0\) [M1] [A1]

**Check.** A bigger clearance volume would give a smaller \(r\). Note that \(r\) uses the total volume at BDC, not the swept volume alone.
:::

## The air-standard Otto cycle

The real engine is complicated: the gas changes chemically, valves open and fresh mixture replaces burnt gas. The **air-standard cycle** keeps only what matters for a first estimate.

:::def Air-standard cycle
A model of an engine in which a fixed mass of air, with constant specific heats, goes round a closed cycle. Combustion is replaced by heat added from outside, and exhaust and induction by heat rejected.
:::

| Real engine | Air-standard model |
|---|---|
| compression stroke | 1 to 2: reversible adiabatic compression |
| spark and rapid burning near TDC | 2 to 3: heat added at constant volume |
| power stroke | 3 to 4: reversible adiabatic expansion |
| exhaust valve opens, pressure drops | 4 to 1: heat rejected at constant volume |
| exhaust and induction strokes | left out: they nearly cancel |

:::html
<figure class="fig small"><svg viewBox="0 0 340 282" role="img" aria-label="Pressure against volume for the Otto cycle. From point 1 at large volume and low pressure, a curve rises to point 2 at small volume (compression), a vertical line rises to point 3 (heat added), a curve falls to point 4 at large volume (expansion) and a vertical line drops back to point 1 (heat rejected). The enclosed loop is shaded."><path class="ax" d="M52 240L332 240"/><path class="ax" d="M52 240L52 22"/><path class="ln-m thin" d="M112 240L112 244"/><text class="ts" x="112" y="256" text-anchor="middle">0.2</text><path class="ln-m thin" d="M172 240L172 244"/><text class="ts" x="172" y="256" text-anchor="middle">0.4</text><path class="ln-m thin" d="M232 240L232 244"/><text class="ts" x="232" y="256" text-anchor="middle">0.6</text><path class="ln-m thin" d="M292 240L292 244"/><text class="ts" x="292" y="256" text-anchor="middle">0.8</text><path class="ln-m thin" d="M48 184L52 184"/><text class="ts" x="45" y="188" text-anchor="end">1000</text><path class="ln-m thin" d="M48 128L52 128"/><text class="ts" x="45" y="132" text-anchor="end">2000</text><path class="ln-m thin" d="M48 72L52 72"/><text class="ts" x="45" y="76" text-anchor="end">3000</text><path class="f1" d="M94.6 44.5L101.4 80.8L107 103.2L113.7 123.5L121.3 140.9L129.6 155.6L138.8 167.7L148.5 177.8L159 186.1L175.7 196L193.7 203.6L226.2 212.8L269.1 220L307.7 224.1L307.7 234.3L261.6 232.5L219.4 229.8L175.7 224.4L148.5 217.9L134.1 212.2L121.3 204.8L110.2 195.1L101.4 183.4L94.6 170.5Z"/><path class="c1 sw2" d="M94.6 170.5L101.4 183.4L110.2 195.1L121.3 204.8L134.1 212.2L153.7 219.4L193.7 227.1L240 231.3L284.2 233.5L307.7 234.3"/><path class="c1 sw2" d="M94.6 44.5L101.4 80.8L107 103.2L113.7 123.5L121.3 140.9L129.6 155.6L138.8 167.7L148.5 177.8L159 186.1L175.7 196L193.7 203.6L226.2 212.8L269.1 220L307.7 224.1"/><path class="c1 sw2" d="M94.6 170.5L94.6 44.5"/><path class="c1 sw2" d="M307.7 224.1L307.7 234.3"/><circle class="fi" cx="307.7" cy="234.3" r="3"/><text class="tl tb" x="319.7" y="232.3" text-anchor="middle">1</text><circle class="fi" cx="94.6" cy="170.5" r="3"/><text class="tl tb" x="84.6" y="174.5" text-anchor="middle">2</text><circle class="fi" cx="94.6" cy="44.5" r="3"/><text class="tl tb" x="84.6" y="48.5" text-anchor="middle">3</text><circle class="fi" cx="307.7" cy="224.1" r="3"/><text class="tl tb" x="319.7" y="216.1" text-anchor="middle">4</text><text class="tl" x="8" y="14">p / kPa</text><text class="tl" x="190" y="276" text-anchor="middle">volume of 1 kg / m³</text><text class="tl" x="160" y="100">3 to 4: expansion</text><text class="tl" x="160" y="119.6">1 to 2: compression</text></svg><figcaption>The air-standard Otto cycle to scale, for a compression ratio of 6 and 800 kJ per kg of heat added. The shaded loop is the net work of one cycle.</figcaption></figure>
:::

Only two of the four processes exchange heat, and both are at constant volume:

\[\begin{aligned} q_{\text{in}} &= c_v(T_3 - T_2) \\ q_{\text{out}} &= c_v(T_4 - T_1) \end{aligned}\]

:::proof The efficiency of the Otto cycle
The efficiency is \(\eta = 1 - \dfrac{q_{\text{out}}}{q_{\text{in}}} = 1 - \dfrac{T_4 - T_1}{T_3 - T_2}\), since \(c_v\) cancels.

Compression from 1 to 2 is adiabatic with \(V_1/V_2 = r\), so \(T_2 = T_1 r^{\gamma - 1}\).

Expansion from 3 to 4 is adiabatic over the same two volumes, so \(T_3 = T_4 r^{\gamma - 1}\).

Subtract: \(T_3 - T_2 = (T_4 - T_1)\,r^{\gamma - 1}\).

So \(\dfrac{T_4 - T_1}{T_3 - T_2} = \dfrac{1}{r^{\gamma - 1}}\), and \(\eta = 1 - r^{1 - \gamma}\).
:::

:::formula Otto cycle efficiency
\[\eta = 1 - \frac{1}{r^{\gamma - 1}} = 1 - r^{1 - \gamma}\]
\(r\) compression ratio, \(\gamma\) ratio of specific heats (1.40 for air).
:::

The result is striking. The efficiency depends only on the compression ratio, not on how much fuel is burnt or on the starting temperature. A higher \(r\) means the gas expands further after burning, so it leaves colder and carries less energy away.

:::eg An air-standard Otto cycle has \(r = 10\), starts at 300 K and 101 kPa, and receives 1500 kJ of heat per kilogram. Find the temperatures at all four points, the greatest pressure, the efficiency and the net work per kilogram.
**Point 2:** \(T_2 = 300 \times 10^{0.4} = 754\,\mathrm K\), and \(p_2 = 101 \times 10^{1.4} = 2540\,\mathrm{kPa}\) [M1] [A1]

**Point 3:** \(T_3 = T_2 + \dfrac{q_{\text{in}}}{c_v} = 754 + \dfrac{1500}{0.718} = 2840\,\mathrm K\) [M1] [A1]
At constant volume \(p_3 = p_2 \times T_3/T_2 = 9570\,\mathrm{kPa}\). [A1]

**Point 4:** \(T_4 = T_3 / 10^{0.4} = 1130\,\mathrm K\) [A1]

**Efficiency:** \(\eta = 1 - 10^{-0.4} = 60.2\%\) [M1] [A1]

**Net work:** \(w = \eta q_{\text{in}} = 0.602 \times 1500 = 903\,\mathrm{kJ\,kg^{-1}}\) [A1]

**Check.** \(q_{\text{out}} = 0.718 \times (1132 - 300) = 597\,\mathrm{kJ\,kg^{-1}}\), and \(1500 - 597 = 903\). The peak pressure of nearly 100 atmospheres shows why engine blocks and gaskets must be strong.
:::

Engineers compare engines of different sizes by the **mean effective pressure**: the constant pressure that, acting over the swept volume, would give the same work as the whole cycle.

:::formula Mean effective pressure
\[p_{\text{mean}} = \frac{W_{\text{net}}}{V_1 - V_2}\]
:::

For the cycle above, 1 kg of air has \(V_1 = 287 \times 300/101\,000 = 0.852\,\mathrm{m^3}\) and \(V_2 = 0.0852\,\mathrm{m^3}\), so \(p_{\text{mean}} = 903/0.767 = 1180\,\mathrm{kPa}\).

:::warn Do not raise \(r\) without limit
The formula suggests a huge \(r\). In a petrol engine the mixture is compressed together with its fuel, and if it gets too hot it explodes before the flame reaches it. This **knock** damages the engine. Petrol engines therefore use compression ratios of about 8 to 14.
:::

:::eg A designer wants an ideal Otto efficiency of 55%. What compression ratio is needed, and is it practical for petrol?
\(r^{-0.4} = 1 - 0.55 = 0.45\) [M1], so \(r = 0.45^{-1/0.4} = 7.36\) [A1]

**Decision.** Yes: 7.4 is below the knock limit for ordinary petrol. [B1]

**Check.** \(1 - 7.36^{-0.4} = 0.55\). The real engine built this way would reach far less than 55%.
:::

## The Diesel cycle

A diesel engine compresses **air alone**, so it cannot knock during compression and can use \(r\) of about 14 to 22. The air becomes so hot that fuel sprayed in near TDC lights by itself, with no spark. The fuel burns as it is injected, while the piston moves down, so the model adds the heat at **constant pressure**. The other three processes are the same as in the Otto cycle.

:::def Cut-off ratio
In the Diesel cycle, the volume when heat addition ends divided by the volume when it begins: \(r_c = V_3/V_2\). At constant pressure this also equals \(T_3/T_2\).
:::

:::proof The efficiency of the Diesel cycle
Heat in at constant pressure: \(q_{\text{in}} = c_p(T_3 - T_2)\). Heat out at constant volume: \(q_{\text{out}} = c_v(T_4 - T_1)\).

So \(\eta = 1 - \dfrac{T_4 - T_1}{\gamma\,(T_3 - T_2)}\).

Compression: \(T_2 = T_1 r^{\gamma - 1}\). Heat addition: \(T_3 = r_c T_2 = r_c T_1 r^{\gamma - 1}\).

Expansion from \(V_3 = r_c V_2\) to \(V_4 = V_1 = rV_2\): \(T_4 = T_3 \left(\dfrac{r_c}{r}\right)^{\gamma - 1} = r_c T_1 r^{\gamma - 1} \times \dfrac{r_c^{\gamma - 1}}{r^{\gamma - 1}} = T_1 r_c^{\gamma}\).

Substitute: \(\eta = 1 - \dfrac{T_1(r_c^{\gamma} - 1)}{\gamma T_1 r^{\gamma - 1}(r_c - 1)}\).

\(T_1\) cancels, which gives \(\eta = 1 - r^{1 - \gamma}\,\dfrac{r_c^{\gamma} - 1}{\gamma(r_c - 1)}\).
:::

:::formula Diesel cycle efficiency
\[\eta = 1 - r^{1 - \gamma}\,\frac{r_c^{\gamma} - 1}{\gamma(r_c - 1)}\]
:::

The fraction after \(r^{1-\gamma}\) is always larger than 1. So at the **same** compression ratio a Diesel cycle is less efficient than an Otto cycle. The diesel engine wins in practice because it can use a much higher compression ratio.

:::eg An air-standard Diesel cycle has \(r = 20\), \(T_1 = 300\,\mathrm K\) and receives 1000 kJ per kilogram. Find \(T_2\), \(T_3\), the cut-off ratio and the efficiency. Compare with an Otto cycle with \(r = 10\).
**Compression:** \(T_2 = 300 \times 20^{0.4} = 994\,\mathrm K\) [M1] [A1]

**Constant pressure:** \(T_3 = T_2 + \dfrac{1000}{1.005} = 1990\,\mathrm K\), so \(r_c = T_3/T_2 = 2.00\) [M1] [A1]

**Efficiency:** \(\eta = 1 - 20^{-0.4} \times \dfrac{2.00^{1.4} - 1}{1.4 \times 1.00} = 64.7\%\) [M1] [A1]

**Comparison:** the Diesel cycle at \(r = 20\) beats the Otto cycle at \(r = 10\) (60.2%), though an Otto cycle at \(r = 20\) would give 69.8%. [B1]

**Check.** By temperatures: \(T_4 = 300 \times 2.00^{1.4} = 792\,\mathrm K\), and \(1 - 0.718 \times 492/1000 = 0.647\).
:::

## Real engines: indicated, brake and friction power

A sensor in a real cylinder can record pressure against volume while the engine runs. The trace is called an **indicator diagram**. Its loop is rounded: valves open and burning takes time. The area of the loop is still the work done by the gas on the piston in one cycle.

:::def Indicated power
The power developed by the gas on the pistons: (area of the p–V loop) × (cycles per second) × (number of cylinders).
:::

:::def Brake power
The useful power delivered by the output shaft, \(P = T\omega\). It is measured by loading the shaft with a brake or dynamometer.
:::

:::def Friction power
The difference: indicated power minus brake power. It is lost in bearings, piston rings and valve gear, and in driving pumps.
:::

For a four-stroke engine turning at \(N\) revolutions per second there are \(N/2\) cycles per second in each cylinder. A two-stroke has \(N\).

:::formula Engine efficiencies
\[\text{input power} = \text{calorific value} \times \text{fuel flow rate}\]
\[\eta_{\text{thermal}} = \frac{\text{indicated power}}{\text{input power}} \qquad \eta_{\text{mech}} = \frac{\text{brake power}}{\text{indicated power}} \qquad \eta_{\text{overall}} = \frac{\text{brake power}}{\text{input power}}\]
The **calorific value** is the energy released by burning 1 kg of fuel. It follows that \(\eta_{\text{overall}} = \eta_{\text{thermal}} \times \eta_{\text{mech}}\).
:::

:::eg A four-stroke, four-cylinder petrol engine runs at 3000 revolutions per minute. Each indicator loop has an area of 450 J. The shaft torque is 120 N m. It burns 2.7 g of petrol each second, of calorific value 44 MJ kg⁻¹. Find the three powers and the three efficiencies.
**Cycles per second:** \(3000/60 = 50\) revolutions, so 25 cycles. [B1]

**Indicated:** \(450 \times 25 \times 4 = 45.0\,\mathrm{kW}\) [M1] [A1]

**Brake:** \(\omega = 314\,\mathrm{rad\,s^{-1}}\), so \(P = 120 \times 314 = 37.7\,\mathrm{kW}\) [M1] [A1]

**Friction:** \(45.0 - 37.7 = 7.3\,\mathrm{kW}\) [A1]

**Input:** \(44 \times 10^6 \times 0.0027 = 119\,\mathrm{kW}\) [B1]

\(\eta_{\text{thermal}} = 45.0/118.8 = 37.9\%\), \(\eta_{\text{mech}} = 37.7/45.0 = 83.8\%\), \(\eta_{\text{overall}} = 37.7/118.8 = 31.7\%\). [B1]

**Check.** \(0.379 \times 0.838 = 0.317\). Forgetting the factor of 2 for a four-stroke would double the indicated power and give a thermal efficiency of 76%, above the ideal cycle.
:::

### Reading an indicator diagram

A measured loop has no formula, so you find its area by counting the squares of the graph paper. First work out what one square is worth: (its height in pascals) × (its width in cubic metres) gives joules.

A four-stroke engine's trace has a second, thin loop near the bottom, from the exhaust and induction strokes. It is traced **anticlockwise**, so it is work the piston does on the gas: subtract it. It is called the **pumping loop**.

:::eg On an indicator diagram, one square is 100 kPa high and 50 cm³ wide. The main loop covers 92 squares and the pumping loop 6 squares. Find the net work per cycle.
**One square:** \(100\,000 \times 50 \times 10^{-6} = 5.0\,\mathrm J\) [M1] [A1]

**Net:** \((92 - 6) \times 5.0 = 430\,\mathrm J\) [M1] [A1]

**Check.** The answer is a few hundred joules, the usual size for one cylinder of a car engine. Count part squares as halves, and expect an uncertainty of a few squares.
:::

Engine makers also quote the **specific fuel consumption**: the mass of fuel burnt for each kilowatt-hour of brake work. A small number is good. The engine in the worked example burns \(2.7 \times 3600 = 9720\,\mathrm g\) in an hour and delivers 37.7 kWh, so its consumption is \(9720/37.7 = 258\,\mathrm{g\,kWh^{-1}}\). It is the same information as the overall efficiency, in the units a fuel bill uses.

### Why real engines fall short

The ideal Otto cycle with \(r = 10\) promised 60%. Real petrol engines deliver about 25 to 40% overall. The reasons add up.

- Heat flows from the gas into the cylinder walls and the cooling water.
- Burning takes time, so not all the heat arrives at TDC.
- The specific heat of the gas rises at high temperature, so each joule raises the temperature less.
- The burnt gas contains carbon dioxide and water, with a lower \(\gamma\) than air.
- The exhaust valve opens before BDC, throwing away some pressure.
- Pumping gas in and out takes work, especially with the throttle part closed.
- Friction takes a share of the indicated work before it reaches the shaft.

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="An energy flow diagram. 100 units of fuel energy enter. 33 units leave in the exhaust gases and 30 to the cooling system. Of the 37 units of indicated work, 7 are lost to friction and 30 leave as brake work at the shaft."><path class="f3 s-ink sw1" d="M14 66H100C150 66 150 44 186 44V83.6C160 83.6 150 105.6 100 105.6H14Z"/><path class="fm2 s-ink sw1" d="M14 150H100C150 150 150 168 186 168V204C160 204 150 186 100 186H14Z"/><path class="fm s-ink sw1" d="M14 105.6H236V98.6L262 123.6L236 148.6V141.6H14Z"/><path class="fm2 s-ink sw1" d="M14 141.6H150C172 141.6 178 151.6 196 151.6V160C178 160 172 150 150 150H14Z"/><text class="tl" x="18" y="56">fuel 100</text><text class="tl" x="194" y="65">exhaust 33</text><text class="tl" x="268" y="127.6">brake 30</text><text class="tl" x="204" y="161.6">friction 7</text><text class="tl" x="194" y="194">cooling 30</text></svg><figcaption>Where the energy of the fuel goes in a petrol engine, per 100 units (typical sample figures). Only the brake power reaches the output shaft.</figcaption></figure>
:::

This picture is called a **Sankey diagram**: the width of each band is in proportion to the power it carries. Engineers attack the widest bands first. A turbocharger, for example, uses energy left in the exhaust to push more air into the cylinders.

:::eg A pump station needs 20 kW of brake power for 2000 hours a year. Engine A has an overall efficiency of 30%. Engine B reaches 38% but costs £1500 more. Fuel of calorific value 44 MJ kg⁻¹ costs £1.80 per kilogram (sample price). Which should be bought?
**Fuel for A:** input \(20/0.30 = 66.7\,\mathrm{kW}\), so \(\dfrac{66\,700}{44 \times 10^6} \times 3600 \times 2000 = 10\,900\,\mathrm{kg}\) a year [M1] [A1]

**Fuel for B:** \(10\,900 \times 30/38 = 8610\,\mathrm{kg}\) [A1]

**Saving:** \(2300\,\mathrm{kg} \times £1.80 = £4130\) a year [M1] [A1]

**Decision.** Buy B: the extra £1500 is repaid in about four months, and it emits about a fifth less carbon dioxide. [B1]

**Check.** Ask what efficiency each engine has at the load it will actually run at. An engine chosen for its best-point figure but run at a quarter load can be far worse.
:::

## Gas turbines: the Brayton cycle

A gas turbine does its compression, burning and expansion in three separate parts, all at once and continuously. So use the steady-flow energy equation on each part.

:::html
<figure class="fig small"><svg viewBox="0 0 340 200" role="img" aria-label="A gas turbine. Air at state 1 enters a compressor and leaves at state 2. It passes through a combustion chamber where heat is added, reaching state 3, then expands through a turbine to state 4. A shaft joins the turbine to the compressor, and net work leaves to the right."><path class="fm s-ink sw1" d="M70 96L122 116V152L70 172Z"/><path class="fm s-ink sw1" d="M214 116L266 96V172L214 152Z"/><rect class="f3 s-ink sw1" x="120" y="30" width="96" height="32"/><text class="tl" x="168" y="50" text-anchor="middle">combustion</text><path class="ln thick" d="M122 134L214 134"/><path class="c3 sw2" d="M266 134L312 134" marker-end="url(#ahs)"/><path class="c1 sw2" d="M20 108L68 108" marker-end="url(#ahs)"/><path class="c1 sw2" d="M100 106L100 46L118 46" marker-end="url(#ahs)"/><path class="c1 sw2" d="M218 46L236 46L236 102" marker-end="url(#ahs)"/><path class="c1 sw2" d="M266 164L312 164" marker-end="url(#ahs)"/><path class="c2 sw2" d="M168 4L168 28" marker-end="url(#ahs)"/><circle class="fp s-ink sw1" cx="34" cy="90" r="9"/><text class="tl" x="34" y="94" text-anchor="middle">1</text><circle class="fp s-ink sw1" cx="84" cy="72" r="9"/><text class="tl" x="84" y="76" text-anchor="middle">2</text><circle class="fp s-ink sw1" cx="254" cy="72" r="9"/><text class="tl" x="254" y="76" text-anchor="middle">3</text><circle class="fp s-ink sw1" cx="290" cy="182" r="9"/><text class="tl" x="290" y="186" text-anchor="middle">4</text><text class="tl" x="96" y="188" text-anchor="middle">compressor</text><text class="tl" x="224" y="188" text-anchor="middle">turbine</text><text class="tl" x="180" y="18">heat in</text><text class="tl" x="314" y="124" text-anchor="end">net W</text><text class="tl" x="168" y="152" text-anchor="middle">shaft</text></svg><figcaption>A simple gas turbine. The turbine drives the compressor along a shaft; what is left over is the useful work.</figcaption></figure>
:::

The air-standard model, the **Brayton cycle**, is: isentropic compression (1 to 2), heat added at constant pressure (2 to 3), isentropic expansion (3 to 4) and heat rejected at constant pressure (4 to 1).

:::def Pressure ratio
In a gas turbine, the pressure after the compressor divided by the pressure before it: \(r_p = p_2/p_1\). It is not the compression ratio \(r\), which is a ratio of volumes.
:::

:::proof The efficiency of the Brayton cycle
Both heat exchanges are at constant pressure: \(q_{\text{in}} = c_p(T_3 - T_2)\) and \(q_{\text{out}} = c_p(T_4 - T_1)\).

So \(\eta = 1 - \dfrac{T_4 - T_1}{T_3 - T_2}\).

Both isentropic processes join the same two pressures. With \(k_r = r_p^{(\gamma - 1)/\gamma}\), compression gives \(T_2 = k_r T_1\) and expansion gives \(T_3 = k_r T_4\).

Subtract: \(T_3 - T_2 = k_r(T_4 - T_1)\).

So \(\eta = 1 - \dfrac{1}{k_r} = 1 - r_p^{(1 - \gamma)/\gamma}\).
:::

:::formula Brayton cycle efficiency
\[\eta = 1 - r_p^{(1 - \gamma)/\gamma} = 1 - \frac{1}{r_p^{(\gamma - 1)/\gamma}}\]
:::

A large part of the turbine's work goes straight back into the compressor. The fraction \(w_C/w_T\) is the **back work ratio**. Because it is large, a gas turbine is very sensitive to the efficiency of its blades.

:::eg A gas turbine takes in air at 288 K with a pressure ratio of 10, and the turbine inlet temperature is 1400 K. Find the ideal efficiency and net work per kilogram. Then repeat with a compressor efficiency of 0.85 and a turbine efficiency of 0.88.
**Ideal temperatures:** \(T_2 = 288 \times 10^{0.286} = 556\,\mathrm K\), \(T_4 = 1400/10^{0.286} = 725\,\mathrm K\) [M1] [A1]

**Works:** \(w_C = 1.005 \times (556 - 288) = 269\), \(w_T = 1.005 \times (1400 - 725) = 678\), net \(409\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**Efficiency:** \(\eta = 1 - 10^{-0.286} = 48.2\%\) [A1]

**Real compressor:** \(w_C = 269/0.85 = 317\,\mathrm{kJ\,kg^{-1}}\), so \(T_2 = 288 + 317/1.005 = 603\,\mathrm K\) [M1] [A1]

**Real turbine:** \(w_T = 0.88 \times 678 = 597\,\mathrm{kJ\,kg^{-1}}\), net \(280\,\mathrm{kJ\,kg^{-1}}\) [A1]

**Real efficiency:** \(q_{\text{in}} = 1.005 \times (1400 - 603) = 801\), so \(\eta = 280/801 = 35.0\%\) [M1] [A1]

**Check.** Modest losses in each machine took almost a third off the net work, because the net work is the difference of two large numbers. The back work ratio rose from 40% to 53%.
:::

### Improving the simple gas turbine

Raising the pressure ratio raises the ideal efficiency, but it does not keep raising the work. The table takes air in at 288 K with a turbine inlet temperature of 1400 K.

| \(r_p\) | ideal efficiency | net work / kJ kg⁻¹ | after compressor, \(T_2\) / K | exhaust, \(T_4\) / K |
|---|---|---|---|---|
| 4 | 32.7% | 319 | 428 | 942 |
| 10 | 48.2% | 409 | 556 | 725 |
| 16 | 54.7% | 420 | 636 | 634 |
| 30 | 62.2% | 399 | 761 | 530 |

The net work is greatest near \(r_p = 16\). A jet or a lorry turbine, which must be light for its power, chooses near there or below. A large power station turbine goes higher for efficiency.

Look at the last two columns. At a low pressure ratio the exhaust is much hotter than the air leaving the compressor. A heat exchanger can pass that heat across, so that less fuel is needed to reach 1400 K. This is a **regenerator**. Its **effectiveness** is the fraction of the possible temperature rise that it achieves.

:::eg The turbine above runs at \(r_p = 6\), where \(T_2 = 481\,\mathrm K\) and \(T_4 = 839\,\mathrm K\). A regenerator of effectiveness 0.80 is added. Find the ideal efficiency before and after.
**Without:** \(\eta = 1 - 6^{-0.286} = 40.1\%\) [B1]

**Air entering the combustion chamber:** \(T = 481 + 0.80 \times (839 - 481) = 767\,\mathrm K\) [M1] [A1]

**Heat now needed:** \(q_{\text{in}} = 1.005 \times (1400 - 767) = 636\,\mathrm{kJ\,kg^{-1}}\) [A1]

**Net work, unchanged:** \(1.005 \times [(1400 - 839) - (481 - 288)] = 370\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**New efficiency:** \(370/636 = 58.2\%\) [A1]

**Check.** The gain is large, but so is the heat exchanger. It suits a fixed plant better than an aircraft. At \(r_p = 16\) the exhaust is no hotter than the compressed air, and a regenerator would be useless.
:::

Two other changes help. **Intercooling** cools the air part way through compression, which cuts the compressor work, as in [Engineering thermodynamics](#eng.thermo). **Reheat** burns more fuel part way through the turbine, which raises the turbine work. Both pay best together with a regenerator.

### The three cycles side by side

The widget below draws the Otto, Diesel and Brayton cycles to scale from the equations of this chapter. Choose the Otto cycle and move the compression ratio from 4 to 14, watching the efficiency and the shape of the loop. Then change the heat added: the loop grows but the Otto efficiency should not move. Switch to Diesel and do the same. Last, switch the diagram to T–s, temperature against entropy, where the two isentropic processes appear as vertical lines (the section after the jet engine explains how to read it). If the low-pressure corners crowd together on the p–V diagram, tick the logarithmic pressure axis.

:::html
<div class="widget" data-w="eng-cycle" data-cycle="otto" data-r="8" data-q="1200" data-t1="300"></div>
:::

You should have seen the Otto efficiency depend on \(r\) alone, while the Diesel efficiency falls a little as more heat is added, because the cut-off ratio grows. In every case the efficiency stayed below the Carnot value for the highest and lowest temperatures in the cycle.

### The jet engine

A jet engine is a Brayton cycle that needs no output shaft. Its turbine extracts only enough work to drive the compressor, and the hot gas leaves through a nozzle at high speed. Newton's second law gives the **thrust** on the engine as the rate of change of momentum of the air: \(F = \dot m(v_{\text{out}} - v_{\text{in}})\), ignoring the mass of fuel added and any pressure difference at the exit.

:::eg An engine in flight takes in 60 kg of air each second at 220 m s⁻¹ relative to itself and throws it out at 620 m s⁻¹. Find the thrust and the useful propulsive power.
\[F = \dot m(v_{\text{out}} - v_{\text{in}}) = 60 \times (620 - 220) = 24.0\,\mathrm{kN}\] [M1] [A1]

**Power** = thrust × flight speed \(= 24\,000 \times 220 = 5.28\,\mathrm{MW}\). [B1]

**Check.** Some energy leaves as the kinetic energy of the jet. Moving more air more slowly wastes less of it, which is why airliners have huge fans.
:::

## Cycles on a temperature–entropy diagram

A p–V diagram shows work. A second diagram shows heat. Plot temperature \(T\) up and entropy per kilogram \(s\) across. For a reversible step, \(\mathrm ds = \mathrm dq/T\), so \(\mathrm dq = T\,\mathrm ds\).

:::key The T–s diagram
- The **area under a path** is the heat transferred. Moving to the right is heat in; moving to the left is heat out.
- A reversible adiabatic process has no heat, so it is a **vertical line**.
- Over a cycle, the enclosed area is \(q_{\text{in}} - q_{\text{out}} = w_{\text{net}}\).
- At constant volume \(\Delta s = c_v\ln(T_2/T_1)\); at constant pressure \(\Delta s = c_p\ln(T_2/T_1)\).
:::

The last line comes from adding up \(mc\,\mathrm dT/T\) for 1 kg. A **Carnot cycle**, two isothermals and two isentropics, is a rectangle on this diagram. Its heat in is \(T_H\,\Delta s\) and its heat out \(T_C\,\Delta s\), so \(\eta = 1 - T_C/T_H\) at a glance.

Every other cycle has sloping or curved tops and bottoms. It is useful to replace each by a level line with the same area. The height of that line is the **mean temperature** of heat addition or rejection.

:::eg For the Otto example (\(T_2 = 754\), \(T_3 = 2840\,\mathrm K\), \(q_{\text{in}} = 1500\) and \(q_{\text{out}} = 597\,\mathrm{kJ\,kg^{-1}}\)), find the entropy change during heat addition and the two mean temperatures.
\[\Delta s = c_v\ln\frac{T_3}{T_2} = 0.718 \times \ln\frac{2842.7}{753.6} = 0.953\,\mathrm{kJ\,kg^{-1}\,K^{-1}}\] [M1] [A1]

**Mean temperatures:** heat in at \(1500/0.953 = 1570\,\mathrm K\), heat out at \(597/0.953 = 626\,\mathrm K\). [M1] [A1]

**Check.** \(1 - 626/1574 = 0.602\), the Otto efficiency. The greatest temperature was 2840 K, but heat went in at an average of only 1570 K. That gap is why the cycle falls short of a Carnot engine between its extreme temperatures.
:::

This one idea explains most improvements to real plants: **take heat in at a higher average temperature, and reject it at a lower one**. Three steam-plant tricks, all met in the next section, do the first. **Superheating** heats steam beyond its boiling temperature, after all the water has evaporated. **Reheating** heats the steam again partway through its expansion. **Regeneration** uses heat from inside the cycle to warm the water before it reaches the boiler.

Here is the Otto cycle again, drawn on the temperature–entropy diagram. The area of the loop is the net work per kilogram. Move the heat added: the axes rescale, so read their numbers. The loop reaches higher and further right, and the net work rises with it. Then press Diesel and compare the top edges: heat added at constant pressure traces a flatter curve than heat added at constant volume, because \(c_p\) is bigger than \(c_v\) and the slope is \(T/c\).

:::html
<div class="widget" data-w="eng-cycle" data-cycle="otto" data-r="8" data-view="ts"></div>
:::

## Steam power: the Rankine cycle

Most of the world's large thermal power stations, whether they burn fuel or split atoms, boil water. The working fluid changes phase, so the ideal gas law no longer applies and you work with enthalpies from **steam tables**. Questions give you the values.

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="A steam power plant drawn as a loop. State 1, water leaving the condenser, enters a pump and leaves at state 2. The boiler heats it to steam at state 3. The steam expands through a turbine to state 4 and returns to the condenser, which rejects heat."><rect class="f3 s-ink sw1" x="118" y="30" width="104" height="34"/><text class="tl" x="170" y="51" text-anchor="middle">boiler</text><rect class="fm2 s-ink sw1" x="118" y="176" width="104" height="34"/><text class="tl" x="170" y="197" text-anchor="middle">condenser</text><path class="fm s-ink sw1" d="M254 102L304 84V156L254 138Z"/><circle class="fm s-ink sw1" cx="62" cy="120" r="21"/><text class="tl" x="62" y="124" text-anchor="middle">pump</text><path class="c1 sw2" d="M116 193L62 193L62 143" marker-end="url(#ahs)"/><path class="c1 sw2" d="M62 99L62 47L116 47" marker-end="url(#ahs)"/><path class="c1 sw2" d="M224 47L278 47L278 90" marker-end="url(#ahs)"/><path class="c1 sw2" d="M278 150L278 193L224 193" marker-end="url(#ahs)"/><path class="c2 sw2" d="M170 4L170 28" marker-end="url(#ahs)"/><path class="c2 sw2" d="M170 212L170 232" marker-end="url(#ahs)"/><path class="c3 sw2" d="M306 120L334 120" marker-end="url(#ahs)"/><circle class="fp s-ink sw1" cx="94" cy="176" r="9"/><text class="tl" x="94" y="180" text-anchor="middle">1</text><circle class="fp s-ink sw1" cx="94" cy="66" r="9"/><text class="tl" x="94" y="70" text-anchor="middle">2</text><circle class="fp s-ink sw1" cx="248" cy="66" r="9"/><text class="tl" x="248" y="70" text-anchor="middle">3</text><circle class="fp s-ink sw1" cx="248" cy="176" r="9"/><text class="tl" x="248" y="180" text-anchor="middle">4</text><text class="tl" x="182" y="18">heat in</text><text class="tl" x="182" y="228">heat out</text><text class="tl" x="318" y="110" text-anchor="middle">W</text><text class="tl" x="248" y="124" text-anchor="end">turbine</text></svg><figcaption>The steam plant loop. Water is pumped into the boiler, the steam drives a turbine, and the condenser turns it back into water.</figcaption></figure>
:::

:::def Rankine cycle
The ideal cycle of a steam plant: the pump raises the pressure of liquid water (1 to 2), the boiler heats and evaporates it at constant pressure (2 to 3), the steam expands isentropically in a turbine (3 to 4) and the condenser turns it back to liquid at constant pressure (4 to 1).
:::

:::def Superheated steam
Steam that has been heated above its boiling temperature at that pressure, after all the water has evaporated. **Superheating** is that extra heating, done in the boiler before the turbine.
:::

With the steady-flow energy equation, each part is one difference of enthalpy:

:::formula Rankine cycle, per kilogram
\[w_P = h_2 - h_1 \qquad q_{\text{in}} = h_3 - h_2 \qquad w_T = h_3 - h_4 \qquad q_{\text{out}} = h_4 - h_1\]
\[\eta = \frac{w_T - w_P}{q_{\text{in}}}\]
:::

**Why condense the steam at all?** Because pumping liquid takes far less work than compressing vapour. The pump work per kilogram is about \(\Delta p/\rho\). Water is dense, so this is tiny: raising water from 10 kPa to 8 MPa takes about 8 kJ per kilogram. Compressing the same mass as steam would swallow much of the turbine's output.

:::eg A steam plant has a boiler at 8 MPa and a condenser at 10 kPa. The steam table gives \(h_1 = 192\), \(h_2 = 200\), \(h_3 = 3398\) (at 500 °C) and \(h_4 = 2130\), all in kJ kg⁻¹. Find the efficiency and the steam flow needed for 500 MW.
**Turbine:** \(w_T = 3398 - 2130 = 1268\). **Pump:** \(w_P = 200 - 192 = 8\). **Heat in:** \(3398 - 200 = 3198\,\mathrm{kJ\,kg^{-1}}\). [M1] [A1]

**Efficiency:** \(\eta = \dfrac{1268 - 8}{3198} = 39.4\%\) [M1] [A1]

**Flow:** \(\dot m = \dfrac{500\,000}{1260} = 397\,\mathrm{kg\,s^{-1}}\) [M1] [A1]

**Heat rejected:** \(397 \times (2130 - 192) = 769\,\mathrm{MW}\) [B1]

**Check.** The plant throws away more power than it sends out. To carry 769 MW with a 10 K rise needs about 18 000 kg of cooling water each second, which is why big stations stand by the sea or a river, or have cooling towers.
:::

At the turbine exit the steam in that example is **wet**: it is a mixture of vapour and droplets. The fraction of its mass that is vapour is the **dryness fraction**. At 10 kPa, liquid water has an enthalpy of \(h_{\text{liquid}} = 192\,\mathrm{kJ\,kg^{-1}}\), and turning 1 kg of it wholly into vapour takes the latent heat, 2392 kJ kg⁻¹. So the dryness fraction is \((h - h_{\text{liquid}})/\text{latent heat} = (2130 - 192)/2392 = 0.81\). Droplets erode the last blades, so designers superheat the steam more, or take it out partway and **reheat** it.

To raise the efficiency, take heat in at a higher temperature (higher boiler pressure, hotter superheat) or reject it at a lower one (a lower condenser pressure). Materials set the upper limit and the cooling water sets the lower.

:::eg The turbine in the plant above has an isentropic efficiency of 0.87. Find the new exit enthalpy and plant efficiency.
\(w_T = 0.87 \times 1268 = 1103\,\mathrm{kJ\,kg^{-1}}\), so \(h_4 = 3398 - 1103 = 2295\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

\(\eta = \dfrac{1103 - 8}{3198} = 34.2\%\) [M1] [A1]

**Check.** The efficiency fell by about five points. The pump's own losses would hardly matter, as its work is so small.
:::

### Reheat

In a reheat plant the steam expands part of the way in a high-pressure turbine, goes back to the boiler to be heated again, and then finishes in a low-pressure turbine.

:::eg In the plant above, the steam leaves a high-pressure turbine with 2900 kJ kg⁻¹, is reheated to 3480 and expands in a low-pressure turbine to 2400 kJ kg⁻¹. Find the new efficiency and the exit dryness fraction.
**Turbine work:** \((3398 - 2900) + (3480 - 2400) = 1578\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**Heat in:** the boiler and the reheater, \(3198 + (3480 - 2900) = 3778\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**Efficiency:** \((1578 - 8)/3778 = 41.6\%\) [A1]

**Dryness at exit:** \((2400 - 192)/2392 = 0.92\) [B1]

**Check.** Against the simple plant, the efficiency has risen from 39.4% to 41.6% and the steam leaves far drier, 0.92 instead of 0.81. Each kilogram also does more work, so less steam is needed for the same power. The price is more pipework and a second turbine.
:::

### Combined cycle

The exhaust of a gas turbine is still very hot, often above 500 °C. A **combined-cycle** plant passes it through a boiler that raises steam for a second turbine. One lot of fuel drives two generators.

:::proof The combined efficiency
Burn fuel giving heat \(Q\) in the gas turbine. It delivers work \(\eta_G Q\).

The remaining heat, \((1 - \eta_G)Q\), goes to the steam plant in the exhaust.

The steam plant turns a fraction \(\eta_S\) of that into work: \(\eta_S(1 - \eta_G)Q\).

Total work divided by \(Q\) is \(\eta = \eta_G + \eta_S(1 - \eta_G)\).
:::

:::eg A gas turbine of efficiency 38% feeds a steam plant of efficiency 35%. Find the combined efficiency.
\[\eta = 0.38 + 0.35 \times (1 - 0.38) = 0.597 = 59.7\%\] [M1] [A1]

**Check.** It is not \(38 + 35 = 73\%\): the steam plant receives only what the gas turbine did not use. This assumes all the exhaust heat reaches the steam, so a real plant does a little worse.
:::

Plants of this kind are a major use of gas. In 2025 gas supplied 31.8% of UK electricity generation. [Energy systems and sustainability](#eng.energy) compares it with the other sources.

### Combined heat and power

A power station's condenser throws away heat at about 45 °C, too cool to be much use. Run it a little hotter, or use the exhaust of a smaller engine, and the "waste" can heat buildings or supply a factory. This is **combined heat and power** (CHP). The electrical efficiency falls a little, but far more of the fuel does something useful.

:::eg A CHP unit turns 100 units of fuel into 35 units of electricity and 50 units of useful heat. Compare the fuel needed to supply the same separately, from a power station of efficiency 50% and a boiler of efficiency 90%.
**Electricity:** \(35/0.50 = 70\) units of fuel. **Heat:** \(50/0.90 = 55.6\) units. [M1] [A1]

**Total:** 125.6 units against 100, so CHP saves \(25.6/125.6 = 20\%\) of the fuel. [M1] [A1]

**Decision.** CHP pays where the heat has a steady user all year, such as a hospital or a paper mill. A house that needs no heat in summer is a poor case.

**Check.** The overall figure, 85%, adds work and heat as if they were worth the same. They are not: the comparison with separate plants is the fairer test.
:::

:::story The turbine that raced the navy
Charles Parsons patented a practical steam turbine in 1884. To show what it could do at sea, he built a small vessel, *Turbinia*. In 1897, during a naval review at Spithead, *Turbinia* ran between the lines of warships faster than the boats sent after her. Steam turbines soon drove warships, liners and power-station generators.
:::

## Refrigerators and heat pumps

Run an engine cycle backwards and work moves heat from cold to hot. A **refrigerator** is wanted for the heat it takes from the cold space. A **heat pump** is wanted for the heat it delivers to the warm one. The machine is the same.

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="A loop with four parts. In the evaporator a cold refrigerant takes in heat and boils. The compressor, driven by work W, raises its pressure and temperature. In the condenser it gives out heat and turns to liquid. The expansion valve drops its pressure and it turns cold again."><rect class="f3 s-ink sw1" x="112" y="30" width="116" height="34"/><text class="tl" x="170" y="51" text-anchor="middle">condenser</text><rect class="fm2 s-ink sw1" x="112" y="176" width="116" height="34"/><text class="tl" x="170" y="197" text-anchor="middle">evaporator</text><circle class="fm s-ink sw1" cx="278" cy="120" r="21"/><path class="fm s-ink sw1" d="M50 106H74L50 134H74Z"/><path class="c1 sw2" d="M230 193L278 193L278 143" marker-end="url(#ahs)"/><path class="c1 sw2" d="M278 99L278 47L230 47" marker-end="url(#ahs)"/><path class="c1 sw2" d="M110 47L62 47L62 104" marker-end="url(#ahs)"/><path class="c1 sw2" d="M62 136L62 193L110 193" marker-end="url(#ahs)"/><path class="c2 sw2" d="M170 28L170 6" marker-end="url(#ahs)"/><path class="c2 sw2" d="M170 234L170 212" marker-end="url(#ahs)"/><path class="c3 sw2" d="M334 120L302 120" marker-end="url(#ahs)"/><circle class="fp s-ink sw1" cx="250" cy="176" r="9"/><text class="tl" x="250" y="180" text-anchor="middle">1</text><circle class="fp s-ink sw1" cx="250" cy="66" r="9"/><text class="tl" x="250" y="70" text-anchor="middle">2</text><circle class="fp s-ink sw1" cx="90" cy="66" r="9"/><text class="tl" x="90" y="70" text-anchor="middle">3</text><circle class="fp s-ink sw1" cx="90" cy="176" r="9"/><text class="tl" x="90" y="180" text-anchor="middle">4</text><text class="tl" x="182" y="18">heat out</text><text class="tl" x="182" y="230">heat in</text><text class="tl" x="318" y="108" text-anchor="middle">W</text><text class="tl" x="254" y="124" text-anchor="end">compressor</text><text class="tl" x="80" y="124">valve</text></svg><figcaption>The vapour-compression loop of a heat pump or refrigerator. Its four parts are an evaporator, a compressor, a condenser and an expansion valve.</figcaption></figure>
:::

The fluid going round, the **refrigerant**, is chosen to boil at low temperatures.

:::steps
1. **Evaporator** (4 to 1): cold, low-pressure liquid boils and takes in heat from outside air, the ground or the inside of a fridge.
2. **Compressor** (1 to 2): the vapour is squeezed. Its pressure and temperature rise.
3. **Condenser** (2 to 3): the hot vapour gives heat to the radiators, or the kitchen, and turns to liquid.
4. **Expansion valve** (3 to 4): a throttle. The pressure falls, part of the liquid boils, and the mixture turns very cold. Its enthalpy is unchanged.
:::

"Efficiency" would be an odd word for a machine that delivers more heat than the work it uses, so there is a different name.

:::def Coefficient of performance (COP)
The heat moved that is wanted, divided by the work put in. For a refrigerator \(\mathrm{COP_R} = Q_C/W\); for a heat pump \(\mathrm{COP_{HP}} = Q_H/W\).
:::

:::proof Why \(\mathrm{COP_{HP}} = \mathrm{COP_R} + 1\)
Over a cycle the refrigerant returns to its first state, so the energy out equals the energy in: \(Q_H = Q_C + W\).

Divide by \(W\): \(\dfrac{Q_H}{W} = \dfrac{Q_C}{W} + 1\).

That is \(\mathrm{COP_{HP}} = \mathrm{COP_R} + 1\), for the same machine under the same conditions.
:::

:::eg A heat pump's refrigerant has enthalpies of 400 kJ kg⁻¹ leaving the evaporator, 435 leaving the compressor and 250 leaving the condenser (sample values). Find both coefficients of performance.
The valve is a throttle, so \(h_4 = h_3 = 250\,\mathrm{kJ\,kg^{-1}}\). [B1]

\[\begin{aligned} q_C &= h_1 - h_4 = 150 \\ w &= h_2 - h_1 = 35 \\ q_H &= h_2 - h_3 = 185\,\mathrm{kJ\,kg^{-1}} \end{aligned}\] [M1] [A1]

\(\mathrm{COP_R} = 150/35 = 4.29\) and \(\mathrm{COP_{HP}} = 185/35 = 5.29\) [A1]

**Check.** \(150 + 35 = 185\), and the two values differ by exactly 1.
:::

The second law sets a ceiling here too.

:::warn A COP is not an efficiency
A COP is usually larger than 1, and that breaks no law: the machine moves heat that is already there, and the work only pays for moving it. Do not write it as a percentage. In the limits below, and in any Carnot efficiency, a temperature in °C gives nonsense: use kelvin.
:::

:::proof The Carnot limit for a heat pump
The pump takes \(Q_C\) from a store at \(T_C\) and gives \(Q_H\) to a store at \(T_H\). The total entropy must not fall: \(\dfrac{Q_H}{T_H} - \dfrac{Q_C}{T_C} \ge 0\).

So \(Q_C \le Q_H\,\dfrac{T_C}{T_H}\).

The work is \(W = Q_H - Q_C \ge Q_H\left(1 - \dfrac{T_C}{T_H}\right) = Q_H\,\dfrac{T_H - T_C}{T_H}\).

Therefore \(\mathrm{COP_{HP}} = \dfrac{Q_H}{W} \le \dfrac{T_H}{T_H - T_C}\).
:::

:::formula Carnot limits for reversed cycles
\[\mathrm{COP_{HP}} \le \frac{T_H}{T_H - T_C} \qquad \mathrm{COP_R} \le \frac{T_C}{T_H - T_C}\]
Temperatures in kelvin.
:::

The smaller the **lift** \(T_H - T_C\), the higher the limit. That decides how a heated house should be designed.

:::eg Outside air is at 2 °C. A heat pump can supply radiators with water at 55 °C, or underfloor pipes at 35 °C. Real pumps here reach about 45% of the Carnot value. Compare.
**At 35 °C:** Carnot COP \(= \dfrac{308}{308 - 275} = 9.33\), so real about \(0.45 \times 9.33 = 4.2\) [M1] [A1]

**At 55 °C:** Carnot COP \(= \dfrac{328}{53} = 6.19\), so real about 2.8 [A1]

**Decision.** Design for the low flow temperature. The same heat then needs about a third less electricity. Underfloor pipes or larger radiators are needed, because cooler water gives off heat more slowly over each square metre. [B1]

**Check.** \(2.8/4.2 = 0.67\), so electricity use is \(1/0.67 = 1.5\) times higher at 55 °C.
:::

### Where the heat comes from

The cold side matters as much as the warm side. An **air-source** pump takes heat from outside air. It is cheap to fit, but the air is coldest just when the house needs most heat, and frost can form on the evaporator. The pump must then stop heating now and then to defrost. A **ground-source** pump takes heat from pipes buried in the ground, which stays much steadier through the year. With water supplied at 35 °C, a source at 10 °C gives a Carnot COP of \(308/25 = 12.3\), against 9.3 for air at 2 °C. The price is digging or drilling.

Because the COP changes with the weather, a heat pump is judged by its **seasonal** COP: all the heat delivered in a year divided by all the electricity used.

:::eg Heat leaks into a fridge at an average rate of 45 W. The fridge has a COP of 1.8. Find the average electrical power, the energy used in a year and its cost at 25p per kWh.
**Power:** \(W = Q_C/\mathrm{COP_R} = 45/1.8 = 25\,\mathrm W\) [M1] [A1]

**Energy:** \(25 \times 8760 = 219\,\mathrm{kWh}\) a year [A1]

**Cost:** \(219 \times 0.25 = £54.75\) [A1]

**Decision.** To use less, cut the leak with a good door seal and thicker insulation, and keep the coils at the back clean and ventilated so that the condenser runs cooler.

**Check.** The kitchen receives \(45 + 25 = 70\,\mathrm W\) from the coils and takes 45 W back through the walls of the fridge. A fridge with its door open warms the room.
:::

### A heat pump or a boiler?

A gas boiler turns fuel into heat, at best a little below one unit of heat per unit of fuel. A heat pump moves several units of heat for one unit of electricity. To compare them fairly, count the carbon and the cost for the same heat.

For gas, you can work out the carbon yourself. Natural gas is mostly methane. Burning one mole gives one mole of carbon dioxide, 44 g, and releases about 890 kJ, as in [Chemical energetics](#chem.energetics). Since 890 kJ is 0.247 kWh, that is about **0.18 kg of CO₂ per kWh** of fuel. For electricity, the UK government's 2026 conversion factor is 0.144 kg CO₂e per kWh consumed.

:::eg A house needs 12 000 kWh of heat a year. A gas boiler is 90% efficient. A heat pump has a seasonal COP of 3.2. Gas costs 7p and electricity 25p per kWh (sample prices). Compare carbon and running cost.
**Energy bought:** gas \(12\,000/0.90 = 13\,300\,\mathrm{kWh}\); electricity \(12\,000/3.2 = 3750\,\mathrm{kWh}\) [M1] [A1]

**Carbon:** boiler \(13\,333 \times 0.18 = 2400\,\mathrm{kg}\); heat pump \(3750 \times 0.144 = 540\,\mathrm{kg}\) [M1] [A1]

**Cost:** boiler £933; heat pump £938 [A1]

**Decision.** At these prices the bills are about equal, but the heat pump emits less than a quarter of the carbon. The choice then turns on the price of installation, the space for an outdoor unit, and radiators large enough for a low flow temperature. [B1]

**Check.** The break-even COP for cost is the price ratio times the boiler efficiency: \((25/7) \times 0.90 = 3.2\). A pump that manages only 2.5 would cost more to run.
:::

:::board
The Engineering Physics option of AQA A-level Physics defines thermal efficiency as indicated power divided by input power, and overall efficiency as brake power divided by input power. In this chapter "thermal efficiency of a cycle" also means the ideal value \(W_{\text{net}}/Q_{\text{in}}\), so read which one a question means.
:::

:::exam Cycle questions
- Number the corners and make a small table of \(p\), \(V\) and \(T\) before finding any heat.
- State whether an engine is two-stroke or four-stroke before you count cycles per second.
- Use kelvin for every temperature in \(TV^{\gamma - 1}\), Carnot and COP expressions.
- Quote a COP as a number, not a percentage, and say whether it is for heating or cooling.
- Check any answer against the Carnot limit for the highest and lowest temperatures.
:::

:::eg Spot the error: a four-stroke, six-cylinder engine runs at 2400 rev/min and each indicator loop has an area of 500 J. Find the indicated power and, for a brake power of 45 kW, the mechanical efficiency.
A student wrote this answer.

Line 1: revolutions per second \(= 2400/60 = 40\)

Line 2: indicated power \(= 500 \times 40 \times 6 = 120\,\mathrm{kW}\)

Line 3: mechanical efficiency \(= 45/120 = 37.5\%\)

Line 1 is correct [B1].

**Line 2 is wrong: a four-stroke cylinder completes one cycle every two revolutions,** so there are 20 cycles per second. The method is wrong, so it earns [M0] [A0].

Line 3 uses the right definition [M1] with the carried-forward value [A1 FT].

Correct working: indicated power \(= 500 \times 20 \times 6 = 60\,\mathrm{kW}\) [M1] [A1]

mechanical efficiency \(= 45/60 = 75\%\) [A1]

Check: a mechanical efficiency of 37.5% would mean friction took most of the engine's power, a warning that something is wrong.
:::

:::try Practice
Q: A cycle takes in 1800 J of heat and rejects 1150 J. Find the net work and efficiency.
A: \(W = 1800 - 1150 = 650\,\mathrm J\), \(\eta = 650/1800 = 36.1\%\).
Q: A cylinder has a swept volume of 600 cm³ and a clearance volume of 75 cm³. Find the compression ratio and the ideal Otto efficiency.
A: \(r = 675/75 = 9.0\), so \(\eta = 1 - 9^{-0.4} = 58.5\%\).
Q: An Otto cycle with \(r = 9\) starts at 290 K and reaches a greatest temperature of 2500 K. Find the heat added per kilogram and the temperature at the end of expansion.
A: \(T_2 = 290 \times 9^{0.4} = 698\,\mathrm K\), so \(q_{\text{in}} = 0.718 \times (2500 - 698) = 1290\,\mathrm{kJ\,kg^{-1}}\). \(T_4 = 2500/9^{0.4} = 1040\,\mathrm K\).
Q: A single-cylinder two-stroke engine runs at 6000 rev/min with a loop area of 60 J. Find its indicated power.
A: One cycle per revolution, 100 per second: \(P = 60 \times 100 = 6.0\,\mathrm{kW}\).
Q: A Brayton cycle has a pressure ratio of 16. Find its ideal efficiency.
A: \(\eta = 1 - 16^{-0.286} = 54.7\%\).
Q: A steam turbine takes steam with \(h_3 = 3300\,\mathrm{kJ\,kg^{-1}}\) and exhausts it at \(h_4 = 2250\). The pump work is 10 kJ kg⁻¹, and the water leaves the condenser with \(h_1 = 168\). Find the efficiency.
A: \(h_2 = 178\), \(q_{\text{in}} = 3122\), net work \(= 1050 - 10 = 1040\), so \(\eta = 33.3\%\).
Q: A freezer removes 90 W of heat and its compressor uses 75 W. Find its COP and the heat given to the room.
A: \(\mathrm{COP_R} = 90/75 = 1.20\). The room receives \(90 + 75 = 165\,\mathrm W\).
Q: A combined-cycle plant has an overall efficiency of 58% and a gas turbine of efficiency 36%. Find the steam cycle's efficiency.
A: \(0.58 = 0.36 + 0.64\eta_S\), so \(\eta_S = 34.4\%\).
Q: One square of an indicator diagram is 200 kPa by 40 cm³. The main loop covers 70 squares and the pumping loop 5. Find the net work per cycle.
A: One square is \(200\,000 \times 40 \times 10^{-6} = 8.0\,\mathrm J\), so \(W = (70 - 5) \times 8.0 = 520\,\mathrm J\).
Q: Air leaves a compressor at 520 K and the turbine exhaust is at 780 K. A regenerator has an effectiveness of 0.75. At what temperature does the air enter the combustion chamber?
A: \(520 + 0.75 \times (780 - 520) = 715\,\mathrm K\).
Q: A cycle takes in 500 kJ kg⁻¹ and rejects 240 kJ kg⁻¹, with an entropy change of 0.40 kJ kg⁻¹ K⁻¹ during each. Find the two mean temperatures and the efficiency.
A: In at \(500/0.40 = 1250\,\mathrm K\), out at \(240/0.40 = 600\,\mathrm K\), so \(\eta = 1 - 600/1250 = 52.0\%\).
Q: A CHP unit turns 100 units of fuel into 30 of electricity and 55 of useful heat. Separate plants have efficiencies of 48% and 88%. What fraction of fuel does CHP save?
A: Separately: \(30/0.48 + 55/0.88 = 62.5 + 62.5 = 125\) units. The saving is \(25/125 = 20\%\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State the four processes of the air-standard Otto cycle in order.
A: Adiabatic (isentropic) compression [B1]; heat added at constant volume [B1]; adiabatic expansion, then heat rejected at constant volume [B1].
Q: [4 marks] ★ An Otto cycle has a compression ratio of 8 and receives 900 kJ per kilogram. Find its efficiency and net work per kilogram.
A: \(\eta = 1 - 8^{-0.4}\) [M1] \(= 56.5\%\) [A1]
\(w = \eta q_{\text{in}}\) [M1] \(= 508\,\mathrm{kJ\,kg^{-1}}\) [A1]
Q: [6 marks] ★★ A four-stroke engine with six cylinders runs at 2400 rev/min. Each loop has an area of 600 J and the output torque is 230 N m. Find the indicated power, brake power, friction power and mechanical efficiency.
H: Count cycles per second first.
A: 20 cycles per second [B1]; indicated \(= 600 \times 20 \times 6\) [M1] \(= 72.0\,\mathrm{kW}\) [A1]
Brake \(= 230 \times 251.3 = 57.8\,\mathrm{kW}\) [B1]
Friction \(= 72.0 - 57.8 = 14.2\,\mathrm{kW}\) [B1]; mechanical efficiency \(= 57.8/72.0 = 80.3\%\) [B1]
Q: [6 marks] ★★ A Rankine cycle has \(h_1 = 138\), \(h_2 = 152\), \(h_3 = 3445\) and \(h_4 = 2180\,\mathrm{kJ\,kg^{-1}}\). Find the efficiency and the steam flow for a net output of 200 MW.
H: Net work is turbine work minus pump work.
A: \(w_T = 1265\), \(w_P = 14\) [M1], \(q_{\text{in}} = 3293\) [B1]
\(\eta = (1265 - 14)/3293\) [M1] \(= 38.0\%\) [A1]
\(\dot m = 200\,000/1251\) [M1] \(= 160\,\mathrm{kg\,s^{-1}}\) [A1]
Q: [7 marks] ★★★ An ideal gas turbine has \(r_p = 8\), takes air in at 300 K and has a turbine inlet temperature of 1200 K. (a) Find the efficiency. (b) Find the net work per kilogram. (c) Find the air flow needed for 5.0 MW.
H: Find \(T_2\) and \(T_4\) from the same temperature ratio.
H: Net work is turbine work minus compressor work.
A: (a) \(\eta = 1 - 8^{-0.286}\) [M1] \(= 44.8\%\) [A1]
(b) \(T_2 = 543\,\mathrm K\), \(T_4 = 662\,\mathrm K\) [B1]
\(w = 1.005 \times [(1200 - 662) - (543 - 300)]\) [M1] \(= 296\,\mathrm{kJ\,kg^{-1}}\) [A1]
(c) \(\dot m = 5000/296\) [M1] \(= 16.9\,\mathrm{kg\,s^{-1}}\) [A1]
Q: [6 marks] ★★ A heat pump supplies 8.0 kW of heat with a COP of 3.5. Find the electrical power, the power taken from outside, and the saving in a day of continuous running compared with an electric heater, at 25p per kWh.
H: A heater turns each unit of electricity into one unit of heat.
A: \(W = 8.0/3.5\) [M1] \(= 2.29\,\mathrm{kW}\) [A1]
From outside: \(8.0 - 2.29 = 5.71\,\mathrm{kW}\) [B1]
Pump cost per day \(= 2.29 \times 24 \times 0.25 = £13.70\) [M1]; heater \(= 8.0 \times 24 \times 0.25 = £48.00\) [B1]; saving £34.30 [A1]
Q: [8 marks] ★★★ An air-standard Diesel cycle has \(r = 16\), \(T_1 = 290\,\mathrm K\) and \(q_{\text{in}} = 800\,\mathrm{kJ\,kg^{-1}}\). Find \(T_2\), \(T_3\), the cut-off ratio, \(T_4\), the heat rejected and the efficiency.
H: The heat is added at constant pressure, so use \(c_p\).
H: \(T_4 = T_1 r_c^{\gamma}\).
A: \(T_2 = 290 \times 16^{0.4}\) [M1] \(= 879\,\mathrm K\) [A1]
\(T_3 = 879 + 800/1.005 = 1675\,\mathrm K\) [B1], \(r_c = 1.905\) [B1]
\(T_4 = 290 \times 1.905^{1.4} = 715\,\mathrm K\) [B1]
\(q_{\text{out}} = 0.718 \times (715 - 290)\) [M1] \(= 305\,\mathrm{kJ\,kg^{-1}}\) [A1]
\(\eta = 1 - 305/800 = 61.8\%\) [B1]
Q: [4 marks] ★★★ A maker claims a heat pump with a COP of 8.0 that takes heat from air at −3 °C and delivers water at 55 °C. Evaluate the claim.
H: Find the greatest COP any pump could have between these temperatures.
A: Limit \(= \dfrac{328}{328 - 270}\) [M1] \(= 5.66\) [A1]
The claim exceeds it, so it breaks the second law and is false under these conditions [B1]. A real pump would reach perhaps half of 5.66, and a figure of 8 could only come from a much smaller temperature lift [B1].
:::

:::try Stretch for A*
Q: [7 marks] ★★★ An ideal gas turbine works between a fixed inlet temperature \(T_1\) and a fixed greatest temperature \(T_3\). (a) With \(x = r_p^{(\gamma - 1)/\gamma}\), show that the net work per kilogram is \(c_p[T_3(1 - 1/x) - T_1(x - 1)]\). (b) Find the value of \(x\) that gives the most net work. (c) Evaluate \(r_p\) and the efficiency there for \(T_1 = 288\,\mathrm K\) and \(T_3 = 1400\,\mathrm K\).
H: \(T_2 = xT_1\) and \(T_4 = T_3/x\).
H: Differentiate with respect to \(x\).
A: (a) \(w = c_p(T_3 - T_4) - c_p(T_2 - T_1)\), and substituting \(T_4 = T_3/x\), \(T_2 = xT_1\) gives the result [M1] [A1]
(b) \(\dfrac{\mathrm dw}{\mathrm dx} = c_p\left(\dfrac{T_3}{x^2} - T_1\right) = 0\) [M1], so \(x = \sqrt{T_3/T_1}\) [A1]
(c) \(x = \sqrt{1400/288} = 2.205\), so \(r_p = x^{3.5} = 15.9\) [M1] [A1], and \(\eta = 1 - 1/x = 54.6\%\) [B1]
Q: [5 marks] ★★★ A gas engine of efficiency 35% drives a heat pump with a COP of 3.2. Half of the fuel energy is also recovered as useful heat from the engine's cooling and exhaust. (a) Find the heat delivered for 100 kJ of fuel. (b) Compare with a boiler of efficiency 90%. (c) Explain why the result does not break the first law.
H: Follow 100 kJ of fuel: some becomes work, some becomes recovered heat.
A: (a) Work \(= 35\,\mathrm{kJ}\), heat from the pump \(= 3.2 \times 35 = 112\,\mathrm{kJ}\) [M1], plus 50 kJ recovered: 162 kJ [A1]
(b) The boiler gives 90 kJ, so the engine-driven pump gives 1.8 times as much [B1]
(c) The pump takes \(112 - 35 = 77\,\mathrm{kJ}\) from the outside air [B1]. Total energy in, 100 kJ of fuel and 77 kJ from the air, covers the 162 kJ delivered and the 15 kJ lost [B1].
:::

:::quiz
? Over one complete cycle of a heat engine, the change in internal energy of the working gas is
+ zero
- equal to the net work
- equal to the heat supplied
- positive, as heat was added
> Internal energy is a property, and the gas returns to its starting state.

? Raising the compression ratio of an ideal Otto cycle
+ raises the efficiency
- leaves the efficiency unchanged
- lowers the efficiency
- raises it only if more fuel is burnt
> η = 1 − r^(1−γ) rises with r and does not depend on the heat added.

? Why can a diesel engine use a higher compression ratio than a petrol engine?
- Its fuel releases less energy
+ It compresses air alone, so nothing can explode early
- It has no exhaust stroke
- It runs more slowly, so it stays cool
> Knock comes from fuel and air igniting during compression. A diesel injects the fuel afterwards.

? A four-stroke cylinder runs at 3600 revolutions per minute. How many cycles does it complete each second?
- 120
- 60
+ 30
- 1800
> 60 revolutions per second, and one cycle for every two revolutions.

? In a Rankine cycle the pump work is small because
- the pump is very efficient
+ liquid water is dense, so little volume has to be pushed
- the pressure rise is small
- the water is heated while it is pumped
> Pump work per kilogram is about Δp/ρ. The pressure rise is large, but 1/ρ is tiny for a liquid.

? A heat pump has a COP of 4. The same machine, used as a refrigerator under the same conditions, has a COP of
- 5
- 4
- 0.25
+ 3
> COP_R = COP_HP − 1, because Q_H = Q_C + W.

? Which change raises the greatest possible COP of a heat pump heating a house?
- Hotter water in the radiators
- Colder outside air
+ Cooler water in larger radiators
- A larger compressor
> The limit T_H/(T_H − T_C) rises as the temperature lift falls.

? A gas turbine of efficiency 40% feeds a steam plant of efficiency 30%. The combined efficiency is
- 70%
+ 58%
- 35%
- 12%
> 0.40 + 0.30 × 0.60 = 0.58. The steam plant works only on the heat the turbine rejects.
:::

:::checklist What you can now do
- [ ] I can find the net work and efficiency of a cycle from its p–V diagram or from its heats.
- [ ] I can analyse the Otto and Diesel cycles point by point and use \(\eta = 1 - r^{1-\gamma}\).
- [ ] I can find indicated, brake and friction power and the thermal, mechanical and overall efficiencies.
- [ ] I can analyse an ideal and a non-ideal gas turbine, with a regenerator, and find the thrust of a jet.
- [ ] I can read a T–s diagram and use the mean temperatures of heat addition and rejection.
- [ ] I can describe the Rankine, reheat and combined cycles and find efficiencies from given enthalpies.
- [ ] I can use coefficients of performance and compare a heat pump with a boiler.
:::

## Limits of the model

- Air-standard cycles take constant specific heats, instant heat transfer and no chemical change. Real engines are far less efficient.
- Steam and refrigerant values come from tables; the questions here give them.
- Engine efficiency changes a lot with speed and load. One figure never describes an engine.
- Carbon factors change each year as the electricity grid changes.

:::recap
- A cycle returns to its start: \(\Delta U = 0\), \(W_{\text{net}} = Q_{\text{in}} - Q_{\text{out}}\) = loop area.
- Otto: heat at constant volume, \(\eta = 1 - r^{1-\gamma}\). Diesel: heat at constant pressure, higher \(r\) allowed.
- Indicated power = loop area × cycles per second × cylinders (four-stroke: \(N/2\)). Brake power \(= T\omega\). Friction = difference.
- Brayton: \(\eta = 1 - r_p^{(1-\gamma)/\gamma}\), large back work.
- Rankine: \(\eta = (w_T - w_P)/q_{\text{in}}\) from enthalpies. Combined: \(\eta_G + \eta_S(1 - \eta_G)\).
- Heat pump: \(\mathrm{COP_{HP}} = Q_H/W = \mathrm{COP_R} + 1 \le T_H/(T_H - T_C)\). A low flow temperature helps.
:::

:::links
- watch: [Thermodynamics screencasts](https://learncheme.com/screencasts/thermodynamics/) · LearnChemE, University of Colorado · worked power and refrigeration cycles
- explore: [Internal combustion engine](https://ciechanow.ski/internal-combustion-engine/) · Bartosz Ciechanowski · turn the parts of an engine and watch the strokes
- explore: [Animated Engines](https://animatedengines.com/) · moving diagrams of many engine types
- practise: [Engineering Physics questions](https://www.physicsandmathstutor.com/physics-revision/a-level-aqa/engineering-physics/) · Physics & Maths Tutor · engines and heat pumps by topic [unofficial]
- read: [Heat pump guide](https://energysavingtrust.org.uk/advice/in-depth-guide-to-heat-pumps/) · Energy Saving Trust · how home heat pumps are sized and used

Links checked 23 December 2026.
:::

Next: [Heat transfer](#eng.heat)

@chapter eng.thermo
@title Engineering thermodynamics
@level a2
@paper First-year degree: thermofluids · AQA Physics option: Engineering Physics
@time 8–10 hours
@summary Heat in, work out. You will keep an energy account for gas trapped in a cylinder and for fluid streaming through a turbine, and meet the second law, which says why no engine can turn all its heat into work.

:::why
Engines, compressors, power stations, jet engines and refrigerators all move energy by heating and by doing work. Thermodynamics is the bookkeeping that says how much work you can get, how hot the gas becomes and how big the machine must be. Its second law also tells you which promises an inventor can never keep.
:::

## Before you start

You need temperature and specific heat capacity from [Temperature](#phys.temperature), the gas laws from [Ideal gases](#phys.gases), the first law from [Thermodynamics](#phys.thermo), simple integrals from [Integration](#math.p1.integ) and natural logarithms from [Logarithms and exponentials](#math.p3.logs).

:::try Warm-up
Q: (#phys.temperature) Write 27 °C and −40 °C in kelvin.
A: Add 273: 300 K and 233 K.
Q: (#phys.gases) Find the volume of 2.0 mol of an ideal gas at 300 K and \(1.0 \times 10^5\,\mathrm{Pa}\).
A: \(V = \dfrac{nRT}{p} = \dfrac{2.0 \times 8.31 \times 300}{1.0 \times 10^5} = 0.050\,\mathrm{m^3}\).
Q: (#math.p3.logs) Solve \(x^{1.4} = 5\).
A: \(x = 5^{1/1.4} = 3.16\), since \(\ln x = \ln 5 / 1.4\).
:::

## Systems, states and processes

Every calculation starts by saying **what** you are keeping the account for. It might be the gas in a cylinder, or the space inside a turbine. Draw a line round it first.

:::def System and boundary
A system is the matter, or the region of space, that you choose to study. The boundary is the surface that separates it from everything else, the surroundings.
:::

:::def Closed system
A system whose boundary no mass crosses. Energy can still cross it, as heat or as work.
:::

:::def Open system (control volume)
A fixed region of space that mass flows through, as well as energy crossing its boundary.
:::

The gas sealed under a piston is a closed system. A turbine, a pump, a nozzle and a boiler are open systems, because fluid keeps arriving and leaving. A sealed, perfectly insulated flask is **isolated**: nothing crosses at all.

:::html
<figure class="fig small"><svg viewBox="0 0 330 190" role="img" aria-label="Left: gas in a cylinder under a piston, with a dashed boundary round the gas only: a closed system. Right: a turbine with a dashed boundary round it, mass flowing in and out: an open system."><rect class="fm2 s-ink sw1" x="40" y="70" width="80" height="75"/><path class="ln thick" d="M40 30L40 145"/><path class="ln thick" d="M120 30L120 145"/><path class="ln thick" d="M40 145L120 145"/><rect class="fm s-ink sw1" x="42" y="56" width="76" height="12"/><path class="ln thick" d="M80 26L80 56"/><rect class="ln-m dash" fill="none" x="46" y="73" width="68" height="66"/><text class="tl" x="80" y="110" text-anchor="middle">gas</text><text class="tl tb" x="80" y="168" text-anchor="middle">closed system</text><path class="fm s-ink sw1" d="M220 82L270 58V142L220 118Z"/><rect class="ln-m dash" fill="none" x="206" y="44" width="78" height="112"/><path class="c1 sw2" d="M174 100L216 100" marker-end="url(#ahs)"/><path class="c1 sw2" d="M273 100L318 100" marker-end="url(#ahs)"/><text class="tl" x="186" y="88" text-anchor="middle">in</text><text class="tl" x="304" y="88" text-anchor="middle">out</text><text class="tl" x="245" y="36" text-anchor="middle">boundary</text><text class="tl tb" x="245" y="180" text-anchor="middle">open system</text></svg><figcaption>A closed system keeps the same mass of gas. An open system (a control volume) has mass flowing through it. The dashed lines are the boundaries.</figcaption></figure>
:::

### State and properties

:::def Property and state
A property is a quantity that depends only on the present condition of a system, such as pressure, volume, temperature or mass. The state is the set of values of its properties.
:::

:::def Process
A change of a system from one state to another. The series of states it passes through is the path. A process that returns to its starting state is a cycle.
:::

A property does not remember how you got there. A tank at 500 kPa and 300 K is in the same state whether you pumped it up slowly or filled it in a hurry and let it cool.

Some properties grow with the amount of stuff, such as mass, volume and energy. They are **extensive**. Others do not, such as pressure, temperature and density. They are **intensive**. An extensive property divided by the mass is called **specific**: specific internal energy is energy per kilogram.

To give a gas one definite pressure and temperature, it must be the same throughout. Thermodynamics assumes each process moves through such balanced states, slowly compared with the time the gas needs to even itself out. In a car engine that is still a good approximation, because pressure waves cross the cylinder far faster than the piston moves.

### Pressure and temperature that you can put into equations

:::key Always absolute, always kelvin
- **Absolute pressure** = gauge pressure + atmospheric pressure (101 kPa). A tyre gauge reads gauge pressure.
- **Temperature** in kelvin: \(T = \theta + 273\), with \(\theta\) in °C.
- Use absolute pressure and kelvin in the gas law and in every ratio of temperatures or pressures.
:::

A temperature **difference** is the same size in kelvin and in degrees Celsius. A temperature **ratio** is not: 40 °C is not twice as hot as 20 °C.

:::eg A car tyre reads a gauge pressure of 220 kPa when its air is at 17 °C. After a fast drive the air is at 45 °C. The volume of the tyre hardly changes. What does the gauge read now?
**Absolute values first:** \(p_1 = 220 + 101 = 321\,\mathrm{kPa}\), \(T_1 = 290\,\mathrm K\), \(T_2 = 318\,\mathrm K\). [B1]

**Fixed volume and mass,** so \(\dfrac{p}{T}\) is constant:
\[p_2 = 321 \times \frac{318}{290} = 352\,\mathrm{kPa}\] [M1] [A1]

**Gauge reading:** \(352 - 101 = 251\,\mathrm{kPa}\). [A1]

**Check.** The kelvin temperature rose by about 10%, and so did the absolute pressure. Using 17 and 45 would have "found" a pressure more than twice as large.
:::

## The ideal gas in engineering form

In Physics you wrote \(pV = nRT\), with \(n\) in moles. Engineers weigh their gas, so they use mass. Put \(n = m/M\), where \(M\) is the molar mass, and collect \(R_u/M\) into one constant for each gas:

:::formula Ideal gas, by mass
\[pV = mRT \qquad R = \frac{R_u}{M} \qquad \rho = \frac{m}{V} = \frac{p}{RT}\]
\(p\) absolute pressure in Pa, \(V\) volume in m³, \(m\) mass in kg, \(T\) temperature in K, \(R\) the **specific gas constant** in \(\mathrm{J\,kg^{-1}\,K^{-1}}\), \(R_u = 8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}\) the universal gas constant.
:::

:::def Specific gas constant
The universal gas constant divided by the molar mass of the gas, with the molar mass in kg per mole. It has a different value for each gas.
:::

| Gas | \(M\) / g mol⁻¹ | \(R\) / J kg⁻¹ K⁻¹ |
|---|---|---|
| Air | 29.0 | 287 |
| Nitrogen | 28.0 | 297 |
| Oxygen | 32.0 | 260 |
| Carbon dioxide | 44.0 | 189 |
| Helium | 4.00 | 2077 |
| Hydrogen | 2.02 | 4124 |

Light gases have large values of \(R\): a kilogram of hydrogen holds far more molecules than a kilogram of air. Real gases behave almost ideally when they are well above the temperature at which they condense and not very highly compressed. Air at everyday conditions is excellent. Steam close to boiling is not, which is why steam calculations use tables.

:::warn Two constants, one letter
\(R = 287\,\mathrm{J\,kg^{-1}\,K^{-1}}\) belongs to air and goes with mass in kg. \(R_u = 8.314\,\mathrm{J\,mol^{-1}\,K^{-1}}\) goes with moles. Mixing them is an error of a factor of about 35.
:::

:::eg A compressed-air tank in a workshop has a volume of 0.50 m³. Its gauge reads 800 kPa and the air is at 20 °C. Find the mass of air, and the volume that air would fill at atmospheric pressure and the same temperature.
\(p = 800 + 101 = 901\,\mathrm{kPa}\) and \(T = 293\,\mathrm K\). [B1]

\[m = \frac{pV}{RT} = \frac{901\,000 \times 0.50}{287 \times 293} = 5.36\,\mathrm{kg}\] [M1] [A1]

**At atmospheric pressure:** \(V = \dfrac{mRT}{p} = \dfrac{5.36 \times 287 \times 293}{101\,000} = 4.46\,\mathrm{m^3}\) [A1]

**Check.** The pressure ratio is \(901/101 = 8.9\), and \(0.50 \times 8.9 = 4.46\). The tank holds nearly nine tankfuls of ordinary air, which is why a damaged pressure vessel is dangerous.
:::

## The first law for a closed system

Energy can cross the boundary of a closed system in only two ways.

- **Heat**, \(Q\): energy that flows because of a temperature difference.
- **Work**, \(W\): energy passed on by a force that moves, such as a gas pushing a piston, or a shaft stirring a liquid.

Inside the system the energy is stored as **internal energy**.

:::def Internal energy, \(U\)
The total of the random kinetic and potential energies of the molecules of a system. It is a property of the state.
:::

Heat and work are not properties. A tank does not "contain heat". They are amounts in transit, and they exist only while a process is happening.

:::formula First law of thermodynamics, engineering sign convention
\[\Delta U = Q - W\]
\(Q\) is heat supplied **to** the system, \(W\) is work done **by** the system, \(\Delta U\) is the rise in internal energy. All in joules.
:::

This is conservation of energy, and nothing more. What goes in as heat either stays as internal energy or comes out again as work.

:::warn Cambridge Physics writes it the other way round
[Thermodynamics](#phys.thermo) uses \(\Delta U = q + W\), where \(W\) is the work done **on** the gas. The physics is identical: only the sign of \(W\) differs. In this course, and in most engineering books, work done **by** the system is positive, because it is what an engine delivers.
:::

:::eg A gas receives 500 J of heat and does 200 J of work as it expands. It is then compressed: 150 J of work is done on it while it loses 80 J of heat. Find \(\Delta U\) for each step and overall.
**Step 1:** \(Q = +500\), \(W = +200\): \(\Delta U = 500 - 200 = 300\,\mathrm J\) [B1]

**Step 2:** heat leaves, so \(Q = -80\). Work is done on the gas, so \(W = -150\): \(\Delta U = -80 - (-150) = 70\,\mathrm J\) [M1] [A1]

**Overall:** \(300 + 70 = 370\,\mathrm J\) [A1]

**Check.** Count energy in and out: in \(500 + 150 = 650\), out \(200 + 80 = 280\), difference 370 J.
:::

### Work done by an expanding gas

:::proof Why \(W = \int p\,\mathrm dV\)
A gas at pressure \(p\) pushes a piston of area \(A\) with a force \(F = pA\).

Let the piston move a small distance \(\mathrm dx\). The pressure hardly changes over so short a step, so the work done by the gas is \(\mathrm dW = F\,\mathrm dx = pA\,\mathrm dx\).

The volume has grown by \(\mathrm dV = A\,\mathrm dx\), so \(\mathrm dW = p\,\mathrm dV\).

Add up all the steps from volume \(V_1\) to volume \(V_2\): \(W = \int_{V_1}^{V_2} p\,\mathrm dV\).
:::

:::def Boundary work
The work done when the boundary of a system moves against a pressure, equal to \(\int p\,\mathrm dV\). It is positive when the gas expands and negative when it is compressed.
:::

An integral is an area. So the work done by a gas is the **area under its path** on a p–V diagram, with \(p\) in Pa and \(V\) in m³. A handy unit: \(1\,\mathrm{kPa} \times 1\,\mathrm{litre} = 1000 \times 0.001 = 1\,\mathrm J\).

:::html
<figure class="fig small"><svg viewBox="0 0 330 232" role="img" aria-label="Pressure against volume. A straight line falls from state 1, 600 kilopascals at 1 litre, to state 2, 200 kilopascals at 3 litres. The area under the line is shaded: it is 800 joules of work."><path class="ax" d="M50 194L320 194"/><path class="ax" d="M50 194L50 22"/><path class="ln-m thin" d="M120 194L120 198"/><text class="ts" x="120" y="210" text-anchor="middle">1</text><path class="ln-m thin" d="M190 194L190 198"/><text class="ts" x="190" y="210" text-anchor="middle">2</text><path class="ln-m thin" d="M260 194L260 198"/><text class="ts" x="260" y="210" text-anchor="middle">3</text><path class="ln-m thin" d="M46 142L50 142"/><text class="ts" x="43" y="146" text-anchor="end">200</text><path class="ln-m thin" d="M46 90L50 90"/><text class="ts" x="43" y="94" text-anchor="end">400</text><path class="ln-m thin" d="M46 38L50 38"/><text class="ts" x="43" y="42" text-anchor="end">600</text><path class="f1" d="M120 194V38L260 142V194Z"/><path class="c1 sw2" d="M120 38L260 142"/><path class="ln-m thin dash" d="M120 38L120 194"/><path class="ln-m thin dash" d="M260 142L260 194"/><circle class="fi" cx="120" cy="38" r="3.5"/><text class="tl tb" x="128" y="32" text-anchor="middle">1</text><circle class="fi" cx="260" cy="142" r="3.5"/><text class="tl tb" x="269" y="137" text-anchor="middle">2</text><text class="tl" x="183" y="160.2" text-anchor="middle">W = area = 800 J</text><text class="tl" x="8" y="14">p / kPa</text><text class="tl" x="190" y="228" text-anchor="middle">V / litres</text></svg><figcaption>The work done by a gas is the area under its path on a p–V diagram. Here the pressure falls steadily as the gas expands.</figcaption></figure>
:::

:::eg A gas goes from state 1 (600 kPa, 1.0 litre) to state 2 (200 kPa, 3.0 litres). Find the work done by the gas (a) along the straight line in the figure, (b) by expanding at 600 kPa and then dropping the pressure at constant volume, (c) by dropping the pressure first and then expanding at 200 kPa.
**(a)** A trapezium: \(W = \dfrac{600 + 200}{2} \times 2.0 = 800\,\mathrm J\) [M1] [A1]

**(b)** Work is done only while the volume changes: \(W = 600 \times 2.0 = 1200\,\mathrm J\) [B1]

**(c)** \(W = 200 \times 2.0 = 400\,\mathrm J\) [B1]

**Check.** The three paths join the same two states, so \(\Delta U\) is the same for all of them. The work is not, so the heat \(Q = \Delta U + W\) differs too. That is why \(W\) and \(Q\) belong to the **path**, not to the state. An engine exploits exactly this: go out along a high path and come back along a low one, and work is left over.
:::

### Reversible and irreversible processes

:::def Reversible process
A process that can be run backwards so that both the system and its surroundings return exactly to their first states.
:::

A reversible process is an ideal limit. It must be slow and balanced at every step, with no friction and no heat flowing across a large temperature difference. Every real process is **irreversible** to some degree. Look for these four causes.

- **Friction**, in bearings, between piston and cylinder, and inside a swirling fluid. It turns work into internal energy, and running the machine backwards does not give the work back.
- **Heat flow across a temperature difference.** Heat goes from hot to cold by itself and never returns by itself.
- **Unresisted expansion**, such as a burst balloon or gas leaking through a valve.
- **Mixing** of different gases, or of hot and cold streams. They do not separate again without work.

Why bother with an ideal that no machine reaches? It is easy to calculate, and it marks the best possible result. The gap between a real machine and the reversible one is what an engineer tries to close.

The difference matters for \(W = \int p\,\mathrm dV\). Break a wall between a tank of gas and an empty tank, and the gas rushes into the vacuum. Its volume grows, yet it pushes on nothing that moves, so \(W = 0\). The integral applies only when the gas pushes against a force that very nearly balances it.

## Internal energy and the two specific heats

For an ideal gas the molecules do not attract one another, so the internal energy is all kinetic energy, and that depends only on temperature. Heating a gas takes a different amount of energy depending on whether the gas is allowed to expand, so there are two specific heat capacities.

:::def Specific heat capacities of a gas
\(c_v\) is the heat needed to raise the temperature of 1 kg of gas by 1 K at constant volume. \(c_p\) is the heat needed at constant pressure. Unit: J kg⁻¹ K⁻¹.
:::

At constant volume no work is done, so all the heat becomes internal energy: \(\Delta U = Q = mc_v\,\Delta T\). Now comes the useful step.

:::key Internal energy of an ideal gas
\[\Delta U = mc_v\,\Delta T \quad \text{for every process}\]
The reason: \(U\) depends only on \(T\). So two states at temperatures \(T_1\) and \(T_2\) have the same \(\Delta U\) by any route, including the constant-volume route. The subscript \(v\) names how \(c_v\) was measured. It does not limit where you may use it.
:::

:::proof Why \(c_p - c_v = R\)
Heat \(m\) kg of gas by \(\Delta T\) at constant pressure. By definition \(Q = mc_p\,\Delta T\).

The gas expands. Since \(pV = mRT\) and \(p\) is fixed, \(p\,\Delta V = mR\,\Delta T\), so \(W = mR\,\Delta T\).

The internal energy rises by \(\Delta U = mc_v\,\Delta T\), as for every process.

The first law gives \(mc_v\,\Delta T = mc_p\,\Delta T - mR\,\Delta T\).

Divide by \(m\,\Delta T\): \(c_p - c_v = R\).
:::

:::formula Ratio of specific heats
\[\gamma = \frac{c_p}{c_v} \qquad c_v = \frac{R}{\gamma - 1} \qquad c_p = \frac{\gamma R}{\gamma - 1}\]
For air at everyday temperatures: \(c_p = 1005\), \(c_v = 718\), \(R = 287\,\mathrm{J\,kg^{-1}\,K^{-1}}\), \(\gamma = 1.40\).
:::

\(c_p\) is the larger because some of the heat leaves again as work while the gas expands.

Where does the value of \(\gamma\) come from? A molecule with a single atom, such as helium or argon, can store energy only in moving about. A molecule with two atoms, such as nitrogen or oxygen, can also spin, so it takes more heat to raise its temperature by one kelvin. More ways of storing energy mean a larger \(c_v\) per molecule and a \(\gamma\) closer to 1.

| Gas at about 20 °C | \(c_p\) / J kg⁻¹ K⁻¹ | \(c_v\) / J kg⁻¹ K⁻¹ | \(\gamma\) |
|---|---|---|---|
| Helium (one atom) | 5193 | 3116 | 1.67 |
| Argon (one atom) | 520 | 312 | 1.67 |
| Air (mostly two atoms) | 1005 | 718 | 1.40 |
| Nitrogen (two atoms) | 1040 | 743 | 1.40 |
| Carbon dioxide (three atoms) | 846 | 657 | 1.29 |

Within each row, \(c_p - c_v\) equals that gas's \(R\). Use this as a check on any pair of values you are given. The hot products of burning fuel contain carbon dioxide and water vapour, so their \(\gamma\) is lower than that of cold air, a point that matters when you compare a real engine with its ideal cycle.

:::eg Heat 0.200 kg of air from 20 °C to 120 °C, (a) in a rigid container, (b) under a freely moving piston. Find the heat needed each time, and account for the difference.
**(a)** \(Q = mc_v\,\Delta T = 0.200 \times 718 \times 100 = 14.4\,\mathrm{kJ}\) [M1] [A1]

**(b)** \(Q = mc_p\,\Delta T = 0.200 \times 1005 \times 100 = 20.1\,\mathrm{kJ}\) [A1]

**Difference:** 5.74 kJ. The work done in (b) is \(mR\,\Delta T = 0.200 \times 287 \times 100 = 5.74\,\mathrm{kJ}\). [M1] [A1]

**Check.** The two agree, as \(c_p - c_v = R\) says they must. The internal energy rose by 14.4 kJ in both.
:::

## Four processes

Most engine and compressor calculations are built from four idealised processes. In each one something is held constant. The figure starts all four from the same state.

:::html
<figure class="fig small"><svg viewBox="0 0 330 236" role="img" aria-label="Pressure against volume. From one starting point at 1 litre and 200 kilopascals: a horizontal line to 2 litres (constant pressure), a vertical line down to 100 kilopascals (constant volume), a curve to 100 kilopascals at 2 litres (isothermal) and a steeper curve to 76 kilopascals at 2 litres (adiabatic)."><path class="ax" d="M46 200L320 200"/><path class="ax" d="M46 200L46 22"/><path class="ln-m thin" d="M102 200L102 204"/><text class="ts" x="102" y="216" text-anchor="middle">1</text><path class="ln-m thin" d="M158 200L158 204"/><text class="ts" x="158" y="216" text-anchor="middle">1.5</text><path class="ln-m thin" d="M214 200L214 204"/><text class="ts" x="214" y="216" text-anchor="middle">2</text><path class="ln-m thin" d="M42 164L46 164"/><text class="ts" x="39" y="168" text-anchor="end">50</text><path class="ln-m thin" d="M42 128L46 128"/><text class="ts" x="39" y="132" text-anchor="end">100</text><path class="ln-m thin" d="M42 92L46 92"/><text class="ts" x="39" y="96" text-anchor="end">150</text><path class="ln-m thin" d="M42 56L46 56"/><text class="ts" x="39" y="60" text-anchor="end">200</text><path class="c1 sw2" d="M102 56L214 56"/><path class="c2 sw2 dash" d="M102 56L102 128"/><path class="c3 sw2" d="M102 56L113.2 69.1L130 84.8L152.4 100.7L180.4 115.3L214 128"/><path class="c4 sw2" d="M102 56L113.2 74L124.4 88.4L135.6 100.3L152.4 114.4L174.8 128.6L202.8 141.4L214 145.4"/><circle class="fi" cx="102" cy="56" r="3"/><circle class="fi" cx="214" cy="56" r="3"/><circle class="fi" cx="102" cy="128" r="3"/><circle class="fi" cx="214" cy="128" r="3"/><circle class="fi" cx="214" cy="145.4" r="3"/><text class="tl" x="158" y="48" text-anchor="middle">constant p</text><text class="tl" x="102" y="146" text-anchor="middle">constant V</text><text class="tl" x="222" y="129">isothermal</text><text class="tl" x="222" y="153.4">adiabatic</text><text class="tl" x="8" y="14">p / kPa</text><text class="tl" x="190" y="232" text-anchor="middle">V / litres</text></svg><figcaption>Four ways for a gas to leave the same starting state, computed for air. The adiabatic curve is steeper than the isothermal one.</figcaption></figure>
:::

To see what pressure means for the molecules, use the box below. It shows gas molecules inside a box with a movable wall. Move the wall in and out and watch how crowded the molecules become and how often they strike the walls.

:::html
<div class="widget" data-w="phys-gas" data-n="60" data-t="300" data-gas="n2"></div>
:::

In the smaller box the same molecules hit each part of the wall more often, which is a higher pressure. A wall that moves outwards is being pushed: that push, over that distance, is the boundary work.

### Constant volume

The boundary does not move, so \(W = 0\) and \(Q = \Delta U = mc_v\,\Delta T\). From the gas law, \(\dfrac{p}{T}\) stays constant.

:::eg The 0.50 m³ workshop tank is filled quickly and reads a gauge pressure of 800 kPa while its air is still at 60 °C. It then cools to 20 °C with the valve shut. What will the gauge read, and how much heat leaves?
**Final pressure:** \(p_2 = p_1 \dfrac{T_2}{T_1} = 901 \times \dfrac{293}{333} = 793\,\mathrm{kPa}\) absolute, so the gauge reads 692 kPa. [M1] [A1]

**Mass:** \(m = \dfrac{p_1 V}{RT_1} = \dfrac{901\,000 \times 0.50}{287 \times 333} = 4.71\,\mathrm{kg}\) [M1]

**Heat:** \(Q = mc_v(T_2 - T_1) = 4.71 \times 718 \times (293 - 333) = -135\,\mathrm{kJ}\) [A1]

**Decision.** A drop from 800 kPa to about 690 kPa after filling is not a leak. It is cooling. To test for a leak, take the first reading when the tank is cold. [B1]

**Check.** \(Q\) is negative, as it should be for a cooling gas.
:::

### Constant pressure

A piston that is free to move, carrying a fixed load, holds the pressure constant. Then \(W = p(V_2 - V_1) = mR(T_2 - T_1)\), \(Q = mc_p(T_2 - T_1)\) and \(\dfrac{V}{T}\) is constant.

:::eg Air in a cylinder fills 0.010 m³ at 200 kPa (absolute) and 300 K. It is heated at constant pressure until it fills 0.015 m³. Find the final temperature, the work, the heat and the change in internal energy.
**Temperature:** \(\dfrac{V}{T}\) is constant, so \(T_2 = 300 \times \dfrac{0.015}{0.010} = 450\,\mathrm K\) [B1]

**Mass:** \(m = \dfrac{pV_1}{RT_1} = \dfrac{200\,000 \times 0.010}{287 \times 300} = 0.0232\,\mathrm{kg}\) [B1]

**Work:** \(W = p\,\Delta V = 200\,000 \times 0.005 = 1.00\,\mathrm{kJ}\) [M1] [A1]

**Heat:** \(Q = mc_p\,\Delta T = 0.0232 \times 1005 \times 150 = 3.50\,\mathrm{kJ}\) [M1] [A1]

**Internal energy:** \(\Delta U = mc_v\,\Delta T = 0.0232 \times 718 \times 150 = 2.50\,\mathrm{kJ}\) [A1]

**Check.** \(Q - W = 3.50 - 1.00 = 2.50\,\mathrm{kJ}\). Of every 7 J of heat, 5 J stayed in the air and 2 J left as work.
:::

### Isothermal: constant temperature

If a gas is compressed slowly inside a metal cylinder that stands in water or air, heat has time to leave and the temperature barely changes. Then \(pV = mRT\) is constant, and since \(T\) is constant, \(\Delta U = 0\). So \(Q = W\).

:::proof Work in an isothermal process
The pressure at any volume is \(p = \dfrac{mRT}{V}\), with \(m\), \(R\) and \(T\) all constant.

So \(W = \int_{V_1}^{V_2} p\,\mathrm dV = mRT \int_{V_1}^{V_2} \dfrac{\mathrm dV}{V}\).

The integral of \(1/V\) is \(\ln V\), so \(W = mRT(\ln V_2 - \ln V_1)\).

Therefore \(W = mRT \ln\dfrac{V_2}{V_1}\). Since \(p_1V_1 = p_2V_2\), this is also \(mRT\ln\dfrac{p_1}{p_2}\).
:::

:::eg 0.050 kg of air at 300 K is compressed isothermally from 100 kPa to 800 kPa. Find the work done and the heat transferred.
\[W = mRT\ln\frac{p_1}{p_2} = 0.050 \times 287 \times 300 \times \ln\frac18 = -8.95\,\mathrm{kJ}\] [M1] [A1]

\(\Delta U = 0\), so \(Q = W = -8.95\,\mathrm{kJ}\). [B1]

**Check.** Both signs are negative: work is done **on** the gas, and the same amount of energy leaves it as heat.
:::

### Adiabatic: no heat transfer

:::def Adiabatic process
A process in which no heat crosses the boundary: \(Q = 0\). A process is nearly adiabatic if it is fast or well insulated.
:::

Now \(\Delta U = -W\). A gas that expands does work at the expense of its own internal energy and cools. A gas that is compressed warms up. The stroke of an engine takes a few thousandths of a second, too short for much heat to leave, so this is the engine designer's usual model.

:::proof Why \(pV^\gamma\) is constant in a reversible adiabatic process
Over a small step no heat flows, so the first law reads \(mc_v\,\mathrm dT = -p\,\mathrm dV\).

Use the gas law, \(p = \dfrac{mRT}{V}\), to remove \(p\): \(mc_v\,\mathrm dT = -\dfrac{mRT}{V}\,\mathrm dV\).

Separate the variables: \(\dfrac{\mathrm dT}{T} = -\dfrac{R}{c_v}\,\dfrac{\mathrm dV}{V}\).

Since \(R = c_p - c_v\), the constant is \(\dfrac{R}{c_v} = \gamma - 1\).

Integrate both sides: \(\ln T = -(\gamma - 1)\ln V + \text{constant}\), so \(TV^{\gamma - 1}\) is constant.

Now put \(T = \dfrac{pV}{mR}\): \(\dfrac{pV}{mR}\,V^{\gamma - 1}\) is constant, so \(pV^\gamma\) is constant.
:::

:::formula Reversible adiabatic process
\[pV^\gamma = \text{constant} \qquad TV^{\gamma - 1} = \text{constant} \qquad \frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{(\gamma - 1)/\gamma}\]
\[W = \frac{p_1V_1 - p_2V_2}{\gamma - 1} = mc_v(T_1 - T_2)\]
:::

The two forms of \(W\) are the same thing: \(p V = mRT\) and \(R/(\gamma - 1) = c_v\). For air \((\gamma - 1)/\gamma = 0.286\).

:::eg A bicycle pump squeezes air from 101 kPa and 20 °C to a gauge pressure of 400 kPa. If the stroke is so quick that no heat escapes, how hot is the air, and by what factor has its volume shrunk?
**Pressures:** \(p_1 = 101\), \(p_2 = 501\,\mathrm{kPa}\), a ratio of 4.96. [B1]

**Temperature:** \(T_2 = 293 \times 4.96^{0.286} = 463\,\mathrm K\), which is 190 °C. [M1] [A1]

**Volume:** \(\dfrac{V_2}{V_1} = \left(\dfrac{p_1}{p_2}\right)^{1/\gamma} = 4.96^{-1/1.4} = 0.319\) [M1] [A1]

**Check.** A real pump barrel gets warm, not 190 °C hot, because each stroke holds very little air and the metal soaks up its heat. The adiabatic model gives the upper limit. It does explain why the hose end of a pump warms first.
:::

### The four side by side

:::key The four processes for a closed system of ideal gas
| Process | Fixed | \(W\) by the gas | \(Q\) to the gas | \(\Delta U\) |
|---|---|---|---|---|
| Constant volume | \(V\), so \(p/T\) | 0 | \(mc_v\Delta T\) | \(mc_v\Delta T\) |
| Constant pressure | \(p\), so \(V/T\) | \(p\Delta V\) | \(mc_p\Delta T\) | \(mc_v\Delta T\) |
| Isothermal | \(T\), so \(pV\) | \(mRT\ln(V_2/V_1)\) | equal to \(W\) | 0 |
| Adiabatic | \(Q = 0\), \(pV^\gamma\) | \(\dfrac{p_1V_1 - p_2V_2}{\gamma - 1}\) | 0 | \(mc_v\Delta T\) |
:::

:::tip Choosing the model
Ask two questions. Is it fast compared with the time heat needs to flow? Then take it as adiabatic. Is it slow, with good contact with surroundings at one temperature? Then take it as isothermal. Real processes fall between, and are often fitted by \(pV^n =\) constant with \(n\) between 1 and \(\gamma\), called a **polytropic** process.
:::

:::warn \(pV^\gamma\) is not a gas law
\(pV = mRT\) holds at every state of an ideal gas. \(pV^\gamma =\) constant holds only along a reversible adiabatic path. Using it for a heating or cooling process is a wrong method, and so is using \(W = p\,\Delta V\) when the pressure changes.
:::

### Polytropic processes: between the two ends

A real compressor cylinder with cooling fins loses some heat, but not enough to stay at one temperature. Measured pressures and volumes then fit a law of the form \(pV^n =\) constant, with \(n\) chosen to suit the data.

:::formula Polytropic process
\[pV^n = \text{constant} \qquad \frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{(n - 1)/n} \qquad W = \frac{p_1V_1 - p_2V_2}{n - 1}\]
\(n\) is the polytropic index, \(n \ne 1\). Setting \(n = \gamma\) gives the reversible adiabatic process, \(n = 1\) the isothermal one and \(n = 0\) constant pressure.
:::

The heat is not zero now, so find it from the first law, \(Q = \Delta U + W\).

:::eg Air at 100 kPa, 0.0010 m³ and 290 K is compressed to 600 kPa following \(pV^{1.25} =\) constant. Find the final temperature and volume, the work and the heat.
**Temperature:** \((n - 1)/n = 0.20\), so \(T_2 = 290 \times 6^{0.20} = 415\,\mathrm K\) [M1] [A1]

**Volume:** \(V_2 = 0.0010 \times (1/6)^{1/1.25} = 2.38 \times 10^{-4}\,\mathrm{m^3}\) [A1]

**Work:**
\[W = \frac{100\,000 \times 0.0010 - 600\,000 \times 2.385 \times 10^{-4}}{0.25} = -172\,\mathrm J\] [M1] [A1]

**Internal energy:** \(\Delta U = mc_v(T_2 - T_1)\). Put in \(c_v = R/(\gamma - 1)\), then use \(mRT = pV\) at each end, so the mass is not needed:

\[\Delta U = \frac{mRT_2 - mRT_1}{\gamma - 1} = \frac{p_2V_2 - p_1V_1}{\gamma - 1} = \frac{143.1 - 100}{0.40} = 108\,\mathrm J\] [M1] [A1]

**Heat:** \(Q = \Delta U + W = 108 - 172 = -65\,\mathrm J\) [A1]

**Check.** The temperature rise, 125 K, is between zero (isothermal) and the 194 K of an adiabatic compression to the same pressure. Heat leaves, as cooling fins intend.
:::

## Steady flow

A turbine never holds the same gas for long. Fluid streams in, passes through and streams out. In **steady flow** nothing inside the control volume changes with time, and the mass flow rate in equals the mass flow rate out: \(\dot m = \rho A v\), with \(v\) the speed of the flow, as in [Fluid mechanics](#eng.fluids).

Fluid entering has to be pushed in by the fluid behind it. To push 1 kg, of volume \(1/\rho\), into a space at pressure \(p\) takes work \(p/\rho\). This **flow work** always travels with the fluid, so engineers add it to the internal energy once and for all.

:::def Specific enthalpy, \(h\)
The specific internal energy of a fluid plus its flow work: \(h = u + p/\rho\). It is a property, in J kg⁻¹.
:::

For an ideal gas, \(p/\rho = RT\), so \(h = u + RT\). A temperature change \(\Delta T\) then gives \(\Delta h = c_v\Delta T + R\Delta T = c_p\,\Delta T\).

:::proof The steady-flow energy equation
Follow 1 kg of fluid through the control volume. It enters with internal energy \(u_1\), kinetic energy \(\tfrac12 v_1^2\) and potential energy \(gz_1\). The fluid behind does work \(p_1/\rho_1\) pushing it in.

It leaves with \(u_2\), \(\tfrac12 v_2^2\) and \(gz_2\), and does work \(p_2/\rho_2\) pushing the fluid ahead out of the way.

While inside, it receives heat \(q\) and delivers shaft work \(w\), both per kilogram.

The flow is steady, so no energy builds up inside: energy in equals energy out.
\[u_1 + \frac{p_1}{\rho_1} + \tfrac12 v_1^2 + gz_1 + q = u_2 + \frac{p_2}{\rho_2} + \tfrac12 v_2^2 + gz_2 + w\]
Write \(h = u + p/\rho\) and collect the changes, outlet minus inlet.
:::

:::formula Steady-flow energy equation (SFEE)
\[q - w = \Delta h + \tfrac12\Delta(v^2) + g\,\Delta z\]
\[\dot Q - \dot W = \dot m\left[(h_2 - h_1) + \tfrac12(v_2^2 - v_1^2) + g(z_2 - z_1)\right]\]
\(q\) heat in and \(w\) shaft work out, per kg. \(\dot Q\) and \(\dot W\) are the rates, in watts. \(\dot m\) mass flow rate.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 204" role="img" aria-label="A control volume drawn as a dashed box. Fluid enters on the left at height z1 with enthalpy h1 and speed v1, and leaves lower on the right at height z2 with h2 and v2. Heat q goes in from above and shaft work w comes out below."><rect class="ln-m dash" fill="none" x="86" y="50" width="158" height="106"/><path class="fm s-ink sw1" d="M110 70H220V136H110Z"/><path class="c1 sw2" d="M18 84L106 84" marker-end="url(#ahs)"/><path class="c1 sw2" d="M224 124L312 124" marker-end="url(#ahs)"/><path class="c2 sw2" d="M165 16L165 66" marker-end="url(#ahs)"/><path class="c3 sw2" d="M165 140L165 184" marker-end="url(#ahs)"/><text class="tl" x="178" y="26">q (in)</text><text class="tl" x="178" y="180">w (out)</text><text class="tl" x="40" y="72" text-anchor="middle">in</text><text class="tl" x="40" y="104" text-anchor="middle">h₁, v₁, z₁</text><text class="tl" x="288" y="112" text-anchor="middle">out</text><text class="tl" x="288" y="144" text-anchor="middle">h₂, v₂, z₂</text><text class="tl" x="165" y="107" text-anchor="middle">machine</text><text class="tl" x="84" y="172" text-anchor="middle">control volume</text></svg><figcaption>The steady-flow energy equation balances what crosses the boundary of a control volume.</figcaption></figure>
:::

:::warn Kilojoules and joules
Enthalpies are quoted in kJ kg⁻¹, but \(\tfrac12 v^2\) and \(g\Delta z\) come out in J kg⁻¹. Divide them by 1000 before you add. A speed of 45 m s⁻¹ is only about 1 kJ kg⁻¹, so small changes of speed often do not matter.
:::

Each device keeps only one or two terms. Learn the reason, not the table.

| Device | What it does | Usually vanishes | What is left |
|---|---|---|---|
| Turbine | flow drives a shaft | \(q\), \(\Delta z\), often \(\Delta v^2\) | \(w = h_1 - h_2\) |
| Compressor or pump | shaft drives the flow | \(q\), \(\Delta z\), often \(\Delta v^2\) | work in \(= h_2 - h_1\) |
| Nozzle | speeds the flow up | \(q\), \(w\), \(\Delta z\) | \(\tfrac12(v_2^2 - v_1^2) = h_1 - h_2\) |
| Boiler, heater, cooler | adds or removes heat | \(w\), \(\Delta v^2\), \(\Delta z\) | \(q = h_2 - h_1\) |
| Throttle (valve, orifice) | drops the pressure | \(q\), \(w\), \(\Delta v^2\), \(\Delta z\) | \(h_2 = h_1\) |

A **throttle** loses pressure without doing any work. Its enthalpy is unchanged, so for an ideal gas the temperature is unchanged too. A refrigerant passing through a throttle behaves very differently: part of the liquid boils and the mixture turns cold. You will use that in [Engines, power stations and heat pumps](#eng.cycles).

:::eg Steam enters a turbine with \(h_1 = 3398\,\mathrm{kJ\,kg^{-1}}\) at 60 m s⁻¹ and leaves with \(h_2 = 2300\,\mathrm{kJ\,kg^{-1}}\) at 160 m s⁻¹. The mass flow rate is 25 kg s⁻¹ and the casing loses 500 kW of heat. Find the shaft power.
**Enthalpy drop:** \(3398 - 2300 = 1098\,\mathrm{kJ\,kg^{-1}}\) [B1]

**Kinetic energy gain:** \(\tfrac12(160^2 - 60^2) = 11\,000\,\mathrm{J\,kg^{-1}} = 11.0\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**Power:** \(\dot W = \dot Q - \dot m(\Delta h + \tfrac12\Delta v^2)\)
\[\dot W = -500 - 25 \times (-1098 + 11.0) = 26\,700\,\mathrm{kW} = 26.7\,\mathrm{MW}\] [M1] [A1]

**Check.** The kinetic energy term is 1% of the enthalpy drop and the heat loss about 2%. Ignoring both would give 27.45 MW, a fair first estimate.
:::

:::eg Air enters an insulated nozzle at 600 K and 50 m s⁻¹ and leaves at 520 K. Find the exit speed.
No heat, no shaft work, no height change, so \(\tfrac12 v_2^2 = \tfrac12 v_1^2 + c_p(T_1 - T_2)\). [M1]
\[v_2 = \sqrt{50^2 + 2 \times 1005 \times (600 - 520)} = 404\,\mathrm{m\,s^{-1}}\] [M1] [A1]

**Check.** \(c_p\) is in J kg⁻¹ K⁻¹, so both terms are in J kg⁻¹. The air cooled by 80 K and gained 370 m s⁻¹ of speed. That is below the speed of sound at 520 K, about 457 m s⁻¹, which matters: faster than sound needs a different nozzle shape.
:::

:::eg An electric shower heats water flowing at 0.10 kg s⁻¹ from 12 °C to 55 °C. Find the power it needs.
The water does no shaft work, and its kinetic and potential energy hardly change, so \(\dot Q = \dot m c\,\Delta T\) (for a liquid, \(\Delta h \approx c\,\Delta T\)). [M1]
\[\dot Q = 0.10 \times 4180 \times 43 = 18.0\,\mathrm{kW}\] [A1]

**Decision.** A 10 kW shower cannot do this: at the same temperatures it could heat only about 0.056 kg s⁻¹. To keep the flow you need the hot-water supply of a boiler or a store. [B1]

**Check.** The answer is several times the power of a kettle, which is believable for a shower.
:::

In a **heat exchanger**, two streams pass each other without mixing. If the outside is insulated, the enthalpy lost by the hot stream equals the enthalpy gained by the cold one: \(\dot m_h c_h\,\Delta T_h = \dot m_c c_c\,\Delta T_c\). Sizing one needs the rate of heat transfer, in [Heat transfer](#eng.heat).

:::eg Exhaust gas from an engine flows at 0.20 kg s⁻¹ and cools from 700 K to 450 K in an insulated heat exchanger. It warms water flowing at 0.15 kg s⁻¹ from 15 °C. Take \(c_p = 1100\,\mathrm{J\,kg^{-1}\,K^{-1}}\) for the gas. Find the heat rate and the outlet temperature of the water.
**Gas side:** \(\dot Q = 0.20 \times 1100 \times (700 - 450) = 55.0\,\mathrm{kW}\) [M1] [A1]

**Water side:** \(\Delta T = \dfrac{55\,000}{0.15 \times 4180} = 87.7\,\mathrm K\), so the water leaves at 103 °C. [M1] [A1]

**Decision.** At atmospheric pressure water boils at 100 °C, so this flow would begin to boil. Increase the water flow, or run the water circuit under pressure. To leave at 80 °C the flow must be \(\dfrac{55\,000}{4180 \times 65} = 0.202\,\mathrm{kg\,s^{-1}}\). [B1]

**Check.** The water stays well below the gas temperatures everywhere, as it must: heat cannot climb from cold to hot.
:::

## Isentropic efficiency

A reversible adiabatic process is the best a turbine or compressor without cooling could do. It is called **isentropic**, meaning constant entropy (entropy comes later in this chapter). Its temperatures follow \(T_2/T_1 = (p_2/p_1)^{(\gamma - 1)/\gamma}\). Real blades cause friction and swirl, which warm the gas as it passes.

:::def Isentropic efficiency
For a turbine, the actual work output divided by the work of an isentropic turbine between the same inlet state and outlet pressure. For a compressor, the isentropic work input divided by the actual work input.
:::

:::formula Isentropic efficiencies
\[\eta_T = \frac{h_1 - h_2}{h_1 - h_{2s}} \qquad \eta_C = \frac{h_{2s} - h_1}{h_2 - h_1}\]
Subscript \(s\) marks the ideal, isentropic outlet. For an ideal gas each \(h\) difference is \(c_p\) times a temperature difference. Both are written so that the answer is below 1.
:::

:::eg Gas enters a turbine at 1200 K and 800 kPa and leaves at 100 kPa. Its isentropic efficiency is 0.88. Treat the gas as air. Find the actual outlet temperature and the work per kilogram.
**Ideal outlet:** \(T_{2s} = 1200 \times \left(\dfrac{100}{800}\right)^{0.286} = 662\,\mathrm K\) [M1] [A1]

**Actual outlet:** \(\eta_T = \dfrac{1200 - T_2}{1200 - 662}\), so \(T_2 = 1200 - 0.88 \times 538 = 727\,\mathrm K\) [M1] [A1]

**Work:** \(w = c_p(T_1 - T_2) = 1.005 \times 473 = 475\,\mathrm{kJ\,kg^{-1}}\) [A1]

**Check.** The real outlet is hotter than the ideal one: energy that should have left as work stayed in the gas.
:::

:::eg A workshop compressor must deliver air at 707 kPa, taking it in at 101 kPa and 293 K. Compare the work per kilogram for (a) one adiabatic stage, (b) two adiabatic stages with the air cooled back to 293 K between them, each stage with the pressure ratio \(\sqrt7\). Take both as isentropic. Is the second cylinder and cooler worth having?
**(a)** \(T_2 = 293 \times 7^{0.286} = 511\,\mathrm K\) and \(w_{in} = c_p(T_2 - T_1) = 1.005 \times 218 = 219\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**(b)** Each stage ends at \(293 \times 2.646^{0.286} = 387\,\mathrm K\), so \(w_{in} = 2 \times 1.005 \times 93.9 = 189\,\mathrm{kJ\,kg^{-1}}\) [M1] [A1]

**Saving:** \(30\,\mathrm{kJ\,kg^{-1}}\), about 14% of the power. [A1]

**Decision.** Yes for a compressor that runs all day, such as in a factory: it saves 14% of its electricity and the delivered air is cooler. For a small compressor used a few minutes a day, the extra cost is hard to repay. [B1]

**Check.** Cooling between stages pushes the path towards the isothermal one, the least work of all: \(RT\ln 7 = 164\,\mathrm{kJ\,kg^{-1}}\).
:::

## The second law

The first law would let a ship take heat from the sea, turn all of it into work and leave a trail of ice. No energy would be created. It never happens. The second law says why.

:::def Second law of thermodynamics
It is impossible for a device working in a cycle to take heat from a single hot source and turn all of it into work (Kelvin–Planck statement). It is also impossible for heat to pass from a colder body to a hotter one with no other effect (Clausius statement).
:::

:::def Heat engine and heat pump
A heat engine works in a cycle, taking heat from a hot store, turning part of it into work and rejecting the rest to a cold store. A heat pump, or refrigerator, uses work to move heat from a cold store to a hot one.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 226" role="img" aria-label="Two diagrams. Heat engine: heat Q H flows from a hot store into the engine, work W comes out and heat Q C flows on into a cold store. Heat pump: heat Q C flows from the cold store into the pump, work W goes in and heat Q H flows into the hot store."><rect class="f3 s-ink sw1" x="10" y="30" width="112" height="28"/><rect class="fm2 s-ink sw1" x="10" y="176" width="112" height="28"/><text class="tl" x="66" y="49" text-anchor="middle">hot, T<tspan class="ts" dy="3">H</tspan></text><text class="tl" x="66" y="195" text-anchor="middle">cold, T<tspan class="ts" dy="3">C</tspan></text><circle class="fm s-ink sw1" cx="66" cy="117" r="23"/><text class="tl" x="66" y="122" text-anchor="middle">E</text><path class="c1 sw2" d="M66 60L66 92" marker-end="url(#ahs)"/><path class="c1 sw2" d="M66 142L66 174" marker-end="url(#ahs)"/><path class="c3 sw2" d="M93 117L134 117" marker-end="url(#ahs)"/><text class="tl" x="57" y="80" text-anchor="end">Q<tspan class="ts" dy="3">H</tspan></text><text class="tl" x="57" y="162" text-anchor="end">Q<tspan class="ts" dy="3">C</tspan></text><text class="tl" x="116" y="107" text-anchor="middle">W</text><text class="tl tb" x="66" y="18" text-anchor="middle">heat engine</text><rect class="f3 s-ink sw1" x="172" y="30" width="112" height="28"/><rect class="fm2 s-ink sw1" x="172" y="176" width="112" height="28"/><text class="tl" x="228" y="49" text-anchor="middle">hot, T<tspan class="ts" dy="3">H</tspan></text><text class="tl" x="228" y="195" text-anchor="middle">cold, T<tspan class="ts" dy="3">C</tspan></text><circle class="fm s-ink sw1" cx="228" cy="117" r="23"/><text class="tl" x="228" y="122" text-anchor="middle">HP</text><path class="c1 sw2" d="M228 92L228 60" marker-end="url(#ahs)"/><path class="c1 sw2" d="M228 174L228 142" marker-end="url(#ahs)"/><path class="c3 sw2" d="M296 117L255 117" marker-end="url(#ahs)"/><text class="tl" x="219" y="80" text-anchor="end">Q<tspan class="ts" dy="3">H</tspan></text><text class="tl" x="219" y="162" text-anchor="end">Q<tspan class="ts" dy="3">C</tspan></text><text class="tl" x="278" y="107" text-anchor="middle">W</text><text class="tl tb" x="228" y="18" text-anchor="middle">heat pump</text></svg><figcaption>A heat engine takes heat from a hot store, turns part of it into work and passes the rest to a cold store. A heat pump runs the arrows backwards and needs work.</figcaption></figure>
:::

In these diagrams \(Q_H\), \(Q_C\) and \(W\) are sizes, all positive, and the arrows give the directions. Over a whole cycle the engine returns to its first state, so \(\Delta U = 0\) and \(W = Q_H - Q_C\). The **thermal efficiency** is what you get divided by what you pay for:

:::formula Heat engine efficiency and the Carnot limit
\[\eta = \frac{W}{Q_H} = 1 - \frac{Q_C}{Q_H} \qquad \eta_{\max} = 1 - \frac{T_C}{T_H}\]
\(T_H\) and \(T_C\) are the temperatures of the hot and cold stores, **in kelvin**.
:::

:::def Carnot efficiency
The efficiency of a reversible heat engine working between two temperatures, \(1 - T_C/T_H\). No engine between the same two temperatures can do better.
:::

:::proof No engine can beat a reversible one
Suppose an engine X is more efficient than a reversible engine R between the same two stores.

Run R backwards as a heat pump, and drive it with part of X's work. Choose sizes so that R puts back into the hot store exactly the heat \(Q\) that X takes out.

X delivers work \(\eta_X Q\). R, being reversible, needs work \(\eta_R Q\) to deliver \(Q\). Since \(\eta_X > \eta_R\), work \((\eta_X - \eta_R)Q\) is left over.

The hot store is unchanged. By the first law, the left-over work must come from the cold store.

So the pair turns heat from a single source wholly into work. The second law forbids that, so no engine X exists.
:::

The argument also shows that all reversible engines between the same temperatures have the same efficiency, whatever gas they use. Its value, \(1 - T_C/T_H\), is derived from entropy below. To raise the limit, make the hot side hotter (turbine blades that survive it) or the cold side colder (a river or the sea to cool the plant).

:::eg An inventor says a new engine takes in 500 kJ of heat at 550 °C, rejects heat to the air at 20 °C and delivers 360 kJ of work. Should you invest?
**First law:** \(Q_C = 500 - 360 = 140\,\mathrm{kJ}\). Energy balances, so the first law does not object. [B1]

**Claimed efficiency:** \(360/500 = 72.0\%\) [B1]

**Carnot limit:** \(1 - \dfrac{293}{823} = 64.4\%\) [M1] [A1]

**Decision.** Do not invest. The claim beats the reversible limit, which no engine can do. Even 64.4% would need a perfect engine; the most work possible is 322 kJ. [B1]

**Check.** With Celsius values the "limit" would be \(1 - 20/550 = 96\%\), and the claim would wrongly look possible.
:::

:::story Carnot's question
In 1824 a young French engineer, Sadi Carnot, published a short book, *Reflections on the Motive Power of Fire*. Steam engines were changing industry, and he asked how much work heat could ever produce. His answer was that the limit depends on the temperatures of the hot and cold sides, not on the working fluid. He found it before the first law had been established.
:::

## Entropy

Drop a hot stone into a pond. Heat spreads into the water and never gathers itself back into the stone, though that would not break the first law. Energy that is concentrated tends to **spread out** among more molecules. **Entropy** measures that spreading.

:::def Entropy change
When heat \(Q\) enters a body reversibly at a constant temperature \(T\), its entropy changes by \(\Delta S = Q/T\). Unit: J K⁻¹.
:::

The same heat counts for more entropy when it arrives at a low temperature, where the molecules had less energy to begin with. A large **reservoir**, such as the sea or the air, keeps the same temperature while heat flows in or out, so for it the formula applies directly, with \(Q\) negative when heat leaves.

:::key The second law in entropy form
The total entropy of a system and its surroundings never falls:
\[\Delta S_{\text{total}} \ge 0\]
It is zero only for a reversible process. It rises in every real one.
:::

:::eg 1000 J of heat leaks from a reservoir at 600 K to a reservoir at 300 K. Find the entropy change of each and the total. What has been lost?
**Hot:** \(\Delta S = \dfrac{-1000}{600} = -1.67\,\mathrm{J\,K^{-1}}\) [B1]

**Cold:** \(\Delta S = \dfrac{+1000}{300} = +3.33\,\mathrm{J\,K^{-1}}\) [B1]

**Total:** \(+1.67\,\mathrm{J\,K^{-1}}\). It is positive, so the flow can happen by itself. The reverse would give a negative total, so it cannot. [M1] [A1]

**What is lost.** A reversible engine between 600 K and 300 K could have turned half of the 1000 J into work. After the leak that chance of 500 J of work has gone, although no energy has. [B1]

**Check.** Note that the hot body's entropy went down. Only the **total** must not fall.
:::

:::proof The Carnot limit from entropy
An engine working in a cycle ends where it began, so its own entropy change is zero.

The hot store loses heat \(Q_H\): \(\Delta S = -Q_H/T_H\). The cold store gains \(Q_C\): \(\Delta S = +Q_C/T_C\).

The total must not fall: \(\dfrac{Q_C}{T_C} - \dfrac{Q_H}{T_H} \ge 0\), so \(\dfrac{Q_C}{Q_H} \ge \dfrac{T_C}{T_H}\).

Then \(\eta = 1 - \dfrac{Q_C}{Q_H} \le 1 - \dfrac{T_C}{T_H}\), with equality when the engine is reversible.
:::

For the gas itself, a reversible adiabatic process has \(Q = 0\) at every step, so its entropy stays constant. Hence the name isentropic. In a real turbine friction raises the entropy, and that is why the outlet is hotter than the ideal one.

:::board
The Engineering Physics option of AQA A-level Physics writes the first law as \(Q = \Delta U + W\), with \(W\) the work done **by** the gas, which is the same convention as this chapter. It does not ask for the steady-flow energy equation, which belongs to first-year degree work.
:::

:::exam Setting out a thermodynamics answer
- Draw the system and its boundary, and say whether it is closed or open.
- Convert to absolute pressure, kelvin, m³ and joules before you substitute.
- Name the process and give the reason ("rigid, so constant volume") before using its formula.
- State the direction in words as well as the sign: "8.95 kJ of heat leaves the gas".
- Sketch the p–V diagram. An arrow on each path shows which way the work counts.
:::

:::eg Spot the error: air at 20 °C and 100 kPa is compressed adiabatically to one eighth of its volume. Find the final pressure and temperature.
A student wrote this answer.

Line 1: adiabatic, so \(p_2 = p_1 (V_1/V_2)^{1.4} = 100 \times 8^{1.4} = 1840\,\mathrm{kPa}\)

Line 2: \(T_2 = T_1 (V_1/V_2)^{0.4}\)

Line 3: \(T_2 = 20 \times 8^{0.4} = 45.9\,^\circ\mathrm C\)

Line 1 is correct [M1] [A1], and so is the formula in line 2 [M1].

**Line 3 is wrong: the formula needs kelvin.** 20 is not a ratio-ready temperature. This is a slip in the value substituted, so the method mark of line 2 stands and the answer scores [A0].

Correct working: \(T_1 = 293\,\mathrm K\)

\(T_2 = 293 \times 8^{0.4} = 673\,\mathrm K\), which is 400 °C [A1]

Check with the gas law: \(pV/T\) must be unchanged, and \(1838 \times \tfrac18 / 673 = 0.341 = 100/293\).
:::

:::try Practice
Q: A cylinder of nitrogen (\(R = 297\,\mathrm{J\,kg^{-1}\,K^{-1}}\)) has a volume of 40 litres, a gauge pressure of 15 MPa and a temperature of 15 °C. Find the mass of gas.
A: \(p = 15.1\,\mathrm{MPa}\) absolute, \(T = 288\,\mathrm K\). \(m = \dfrac{pV}{RT} = \dfrac{15.1 \times 10^6 \times 0.040}{297 \times 288} = 7.06\,\mathrm{kg}\).
Q: A gas expands at a constant 150 kPa from 2.0 litres to 5.0 litres while receiving 1.2 kJ of heat. Find the work done and the change in internal energy.
A: \(W = p\,\Delta V = 150\,000 \times 0.0030 = 450\,\mathrm J\). \(\Delta U = Q - W = 1200 - 450 = 750\,\mathrm J\).
Q: 0.50 kg of air at 400 K expands isothermally to three times its volume. Find the work done and the heat supplied.
A: \(W = mRT\ln 3 = 0.50 \times 287 \times 400 \times \ln 3 = 63.1\,\mathrm{kJ}\). \(\Delta U = 0\), so \(Q = 63.1\,\mathrm{kJ}\).
Q: Air expands reversibly and adiabatically from 900 K and 1.2 MPa to 200 kPa in a cylinder. Find the final temperature and the work per kilogram.
A: \(T_2 = 900 \times (1/6)^{0.286} = 539\,\mathrm K\). \(w = c_v(T_1 - T_2) = 0.718 \times 361 = 259\,\mathrm{kJ\,kg^{-1}}\).
Q: A rigid 0.20 m³ tank of air at 100 kPa and 300 K receives 30 kJ of heat. Find the new temperature and pressure.
A: \(m = \dfrac{100\,000 \times 0.20}{287 \times 300} = 0.232\,\mathrm{kg}\). \(\Delta T = \dfrac{Q}{mc_v} = 180\,\mathrm K\), so \(T_2 = 480\,\mathrm K\) and \(p_2 = 100 \times 480/300 = 160\,\mathrm{kPa}\).
Q: A compressor takes in 0.80 kg s⁻¹ of air at 290 K and delivers it at 520 K, while losing 10 kW of heat. Find the shaft power it needs.
A: Work in \(= \dot m c_p\,\Delta T\) plus the heat lost: \(0.80 \times 1.005 \times 230 + 10 = 195\,\mathrm{kW}\).
Q: Find the Carnot efficiency between 850 K and 310 K. A real plant working between these temperatures reaches 38%. What fraction of the limit is that?
A: \(1 - 310/850 = 63.5\%\), so the plant reaches \(38/63.5 = 0.60\) of the limit.
Q: 5.0 kJ of heat passes from a body at a constant 400 K into a room at 290 K. Find the total entropy change.
A: \(\Delta S = -\dfrac{5000}{400} + \dfrac{5000}{290} = -12.5 + 17.2 = +4.74\,\mathrm{J\,K^{-1}}\).
Q: A compressor takes air at 290 K and 100 kPa to 600 kPa with an isentropic efficiency of 0.82. Find the outlet temperature and the work per kilogram.
A: \(T_{2s} = 290 \times 6^{0.286} = 484\,\mathrm K\). \(T_2 = 290 + \dfrac{484 - 290}{0.82} = 526\,\mathrm K\), and \(w_{in} = 1.005 \times (526 - 290) = 238\,\mathrm{kJ\,kg^{-1}}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Explain the difference between a closed system and an open system, and give an example of each.
A: No mass crosses the boundary of a closed system, though energy can [B1]. Mass flows through an open system, or control volume, as well as energy crossing it [B1]. Gas sealed in a cylinder, and a turbine with steam flowing through it [B1].
Q: [4 marks] ★ A cylinder holds 0.015 m³ of air at 1.5 MPa absolute and 320 K. Find the mass of air and the volume it would occupy at 101 kPa and 290 K.
A: \(m = \dfrac{pV}{RT} = \dfrac{1.5 \times 10^6 \times 0.015}{287 \times 320}\) [M1] \(= 0.245\,\mathrm{kg}\) [A1]
\(V = \dfrac{mRT}{p} = \dfrac{0.245 \times 287 \times 290}{101\,000}\) [M1] \(= 0.202\,\mathrm{m^3}\) [A1]
Q: [5 marks] ★★ 0.12 kg of air is heated at constant pressure from 25 °C to 200 °C. Find the work done by the air, the heat supplied and the change in internal energy.
H: For an ideal gas at constant pressure, \(p\,\Delta V = mR\,\Delta T\).
A: \(W = mR\,\Delta T = 0.12 \times 287 \times 175\) [M1] \(= 6.03\,\mathrm{kJ}\) [A1]
\(Q = mc_p\,\Delta T = 0.12 \times 1005 \times 175\) [M1] \(= 21.1\,\mathrm{kJ}\) [A1]
\(\Delta U = Q - W = 15.1\,\mathrm{kJ}\) [A1]
Q: [6 marks] ★★ Air in an engine cylinder at 100 kPa and 330 K is compressed reversibly and adiabatically to \(\tfrac1{18}\) of its volume. (a) Find the final temperature and pressure. (b) Find the work done on each kilogram. (c) The fuel sprayed in at this point ignites by itself above 600 K. State what happens.
H: Use \(TV^{\gamma - 1}\) and \(pV^\gamma\) constant.
H: In an adiabatic process the work comes from the change in internal energy.
A: (a) \(T_2 = 330 \times 18^{0.4}\) [M1] \(= 1050\,\mathrm K\) [A1], and \(p_2 = 100 \times 18^{1.4} = 5720\,\mathrm{kPa}\) [A1]
(b) Work on the gas \(= c_v(T_2 - T_1) = 0.718 \times 719\) [M1] \(= 516\,\mathrm{kJ\,kg^{-1}}\) [A1]
(c) The air is far above 600 K, so the fuel ignites without a spark [B1].
Q: [7 marks] ★★★ Gas at 1100 K and 600 kPa enters a turbine and leaves at 100 kPa. The isentropic efficiency is 0.85 and the mass flow rate 12 kg s⁻¹. Treat the gas as air. (a) Find the actual outlet temperature. (b) Find the power. (c) Explain why the outlet is hotter than in an ideal turbine.
H: First find the isentropic outlet temperature.
H: Apply the efficiency to the temperature drop.
A: (a) \(T_{2s} = 1100 \times (1/6)^{0.286}\) [M1] \(= 659\,\mathrm K\) [A1]
\(T_2 = 1100 - 0.85 \times (1100 - 659)\) [M1] \(= 725\,\mathrm K\) [A1]
(b) \(\dot W = \dot m c_p(T_1 - T_2) = 12 \times 1005 \times 375\) [M1] \(= 4.52\,\mathrm{MW}\) [A1]
(c) Friction and turbulence turn some of the possible work into internal energy of the gas [B1].
Q: [6 marks] ★★★ Air at 150 kPa and 500 K, moving very slowly, expands isentropically through a nozzle to 101 kPa. (a) Find the exit temperature and speed. (b) The exit area is 2.0 cm². Find the mass flow rate.
H: The inlet speed can be taken as zero.
H: Find the exit density from the gas law.
A: (a) \(T_2 = 500 \times (101/150)^{0.286}\) [M1] \(= 447\,\mathrm K\) [A1]
\(v_2 = \sqrt{2c_p(T_1 - T_2)}\) [M1] \(= 328\,\mathrm{m\,s^{-1}}\) [A1]
(b) \(\rho_2 = \dfrac{101\,000}{287 \times 447} = 0.788\,\mathrm{kg\,m^{-3}}\) [B1], so \(\dot m = \rho_2 A v_2 = 0.788 \times 2.0 \times 10^{-4} \times 328 = 0.0516\,\mathrm{kg\,s^{-1}}\) [B1]
Q: [6 marks] ★★ A leaflet says an engine takes heat from a furnace at 400 °C, rejects heat at 30 °C and is 60% efficient. Evaluate the claim, using both the Carnot limit and entropy for 1000 J taken in.
H: Find \(Q_C\) from the claimed efficiency, then the entropy change of each store.
A: Carnot limit \(= 1 - 303/673\) [M1] \(= 55.0\%\) [A1], below 60%, so the claim is impossible [B1]
For 1000 J in: \(W = 600\) and \(Q_C = 400\,\mathrm J\) [B1]
\(\Delta S = -\dfrac{1000}{673} + \dfrac{400}{303}\) [M1] \(= -0.166\,\mathrm{J\,K^{-1}}\): the total would fall, which the second law forbids [A1]
Q: [8 marks] ★★★ 0.010 m³ of air at 100 kPa and 300 K is compressed isothermally to 0.002 m³, then expands at constant pressure back to 0.010 m³. (a) Find the pressure after the first step and the final temperature. (b) Find the work done in each step and the net work. (c) Find the heat supplied in the second step. (d) Sketch both on a p–V diagram and say what the net work is on it.
H: For the second step, \(V/T\) is constant.
H: The work of the first step is \(p_1V_1\ln(V_2/V_1)\).
A: (a) \(p_2 = 100 \times 5 = 500\,\mathrm{kPa}\) [B1], and \(T_3 = 300 \times 5 = 1500\,\mathrm K\) [B1]
(b) \(W_1 = p_1V_1\ln\tfrac15 = -1.61\,\mathrm{kJ}\) [M1] [A1], \(W_2 = 500\,000 \times 0.008 = 4.00\,\mathrm{kJ}\) [B1], net 2.39 kJ
(c) \(m = 0.0116\,\mathrm{kg}\) and \(Q = mc_p(1500 - 300) = 14.0\,\mathrm{kJ}\) [M1] [A1]
(d) The curve rises to the left and the straight line returns above it; the net work is the area between them [B1].
:::

:::try Stretch for A*
Q: [8 marks] ★★★ A gas follows \(pV^n = C\). (a) Show that the work done by the gas is \(\dfrac{p_1V_1 - p_2V_2}{n - 1}\) when \(n \ne 1\). (b) Show that for an ideal gas the heat supplied is \(Q = W\dfrac{\gamma - n}{\gamma - 1}\). (c) 0.0020 m³ of air at 100 kPa is compressed to 800 kPa with \(n = 1.30\). Find \(W\) and \(Q\), and say which way the heat goes.
H: Write \(p = CV^{-n}\) and integrate. Then use \(C = p_1V_1^n = p_2V_2^n\).
H: For (b), \(\Delta U = mc_v\Delta T\) with \(c_v = R/(\gamma - 1)\), so \(\Delta U\) can be written with \(p_1V_1\) and \(p_2V_2\).
A: (a) \(W = \int CV^{-n}\,\mathrm dV = \dfrac{C(V_2^{1-n} - V_1^{1-n})}{1 - n}\) [M1]
\(CV_2^{1-n} = p_2V_2\) and \(CV_1^{1-n} = p_1V_1\), giving the result [A1]
(b) \(\Delta U = \dfrac{mR(T_2 - T_1)}{\gamma - 1} = \dfrac{p_2V_2 - p_1V_1}{\gamma - 1} = -\dfrac{(n - 1)W}{\gamma - 1}\) [M1]
\(Q = \Delta U + W = W\left(1 - \dfrac{n - 1}{\gamma - 1}\right) = W\dfrac{\gamma - n}{\gamma - 1}\) [A1]
(c) \(V_2 = 0.0020 \times (1/8)^{1/1.30} = 4.04 \times 10^{-4}\,\mathrm{m^3}\) [M1], so \(W = \dfrac{200 - 800\,000\,V_2}{0.30} = -411\,\mathrm J\) [A1]
\(Q = -411 \times \dfrac{0.10}{0.40} = -103\,\mathrm J\) [A1]: heat leaves the gas, as expected between isothermal and adiabatic [B1]
Q: [6 marks] ★★★ 1.0 kg of water in a heat exchanger is warmed from 290 K to 330 K by steam condensing at a constant 373 K. (a) By adding up \(\mathrm dS = \mathrm dQ/T\) as the water warms, show that its entropy rises by \(mc\ln(T_2/T_1)\), and evaluate it. (b) Find the total entropy change and comment.
H: A small temperature rise \(\mathrm dT\) needs \(\mathrm dQ = mc\,\mathrm dT\).
H: The steam is a reservoir: its temperature does not change.
A: (a) \(\Delta S = \int_{T_1}^{T_2} \dfrac{mc\,\mathrm dT}{T} = mc\ln\dfrac{T_2}{T_1}\) [M1] [A1] \(= 4180\ln\dfrac{330}{290} = 540\,\mathrm{J\,K^{-1}}\) [A1]
(b) Steam: \(\Delta S = -\dfrac{4180 \times 40}{373} = -448\,\mathrm{J\,K^{-1}}\) [M1] [A1]. Total \(+92\,\mathrm{J\,K^{-1}}\): positive, because heat crosses a temperature difference, which cannot be reversed [B1].
:::

:::quiz
? A gas is compressed with no heat transfer. Using \(\Delta U = Q - W\), what happens?
+ W is negative and the internal energy rises
- W is positive and the internal energy falls
- W is negative and the internal energy is unchanged
- W is zero because no heat is transferred
> Work is done on the gas, so the work done by the gas is negative. With Q = 0, ΔU = −W is positive and the gas warms.

? Which gives \(\Delta U\) for an ideal gas heated at constant pressure?
- \(mc_p\,\Delta T\)
+ \(mc_v\,\Delta T\)
- \(mR\,\Delta T\)
- \(p\,\Delta V\)
> Internal energy depends only on temperature, so c_v gives ΔU for every process. mc_pΔT is the heat, and mRΔT is the work.

? Air at 27 °C is heated at constant volume until its pressure doubles. Its final temperature is
- 54 °C
- 300 °C
+ 327 °C
- 600 °C
> p/T is constant in kelvin: 300 K becomes 600 K, which is 327 °C.

? Which is true of an ideal gas after an isothermal expansion?
- No heat has been supplied to it
- Its internal energy has fallen
+ The heat supplied equals the work done
- Its pressure is unchanged
> The temperature is fixed, so ΔU = 0 and Q = W. Zero heat would be an adiabatic process.

? In steady flow through a well insulated valve, which property of the fluid is the same before and after?
- Pressure
- Density
- Internal energy of an imperfect fluid
+ Enthalpy
> A throttle has no heat, shaft work or significant energy changes of speed and height, so h₂ = h₁ while the pressure falls.

? A compressor has an isentropic efficiency of 80%. Compared with the ideal compressor it
+ needs more work and delivers hotter gas
- needs less work and delivers cooler gas
- needs more work and delivers cooler gas
- needs the same work and delivers hotter gas
> Actual work = ideal work ÷ 0.80. The extra energy ends up in the gas, so it leaves hotter.

? An engine takes 1000 J at 900 K and rejects heat at 300 K. The greatest work it could deliver is
- 333 J
- 500 J
+ 667 J
- 1000 J
> Carnot: 1 − 300/900 = two thirds. All 1000 J would break the second law.

? Heat flows from a hot object to a cold room. The total entropy
- stays the same
- falls, as the object loses entropy
+ rises, as the room gains more than the object loses
- rises, as energy is created
> The same Q divided by a lower temperature is a larger number. Energy is conserved; entropy is not.
:::

:::checklist What you can now do
- [ ] I can define system, boundary, state, property and process, and work in absolute pressure and kelvin.
- [ ] I can use \(pV = mRT\) with the specific gas constant, and link \(c_p\), \(c_v\), \(R\) and \(\gamma\).
- [ ] I can apply the first law to a closed system and find boundary work from \(\int p\,\mathrm dV\).
- [ ] I can analyse constant-volume, constant-pressure, isothermal and adiabatic processes and sketch them.
- [ ] I can use the steady-flow energy equation for turbines, compressors, nozzles, heaters and throttles.
- [ ] I can use isentropic efficiency for a turbine and a compressor.
- [ ] I can state the second law, use the Carnot efficiency and explain entropy as the spreading of energy.
:::

## Limits of the model

- Real gases depart from \(pV = mRT\) at high pressure and near condensation; steam and refrigerants need property tables.
- \(c_p\), \(c_v\) and \(\gamma\) change with temperature. At flame temperatures \(c_v\) of air is noticeably higher than 718.
- "Adiabatic" and "isothermal" are the two ends of a range; real processes lie between them.
- The equations give no times or sizes. How fast heat flows is the subject of [Heat transfer](#eng.heat).

:::recap
- Choose a system and draw its boundary. Use absolute pressure and kelvin.
- \(pV = mRT\), \(R = R_u/M\) (air 287). \(c_p - c_v = R\), \(\gamma = c_p/c_v = 1.40\) for air.
- First law: \(\Delta U = Q - W\), \(W\) by the system. \(W = \int p\,\mathrm dV\), the area under the path. \(\Delta U = mc_v\Delta T\) always.
- Constant \(V\): \(W = 0\). Constant \(p\): \(W = p\Delta V\). Isothermal: \(Q = W = mRT\ln(V_2/V_1)\). Adiabatic: \(Q = 0\), \(pV^\gamma\) and \(TV^{\gamma - 1}\) constant.
- Steady flow: \(q - w = \Delta h + \tfrac12\Delta v^2 + g\Delta z\), with \(h = u + p/\rho\) and \(\Delta h = c_p\Delta T\).
- Isentropic efficiency compares a real turbine or compressor with a reversible adiabatic one.
- No engine beats \(1 - T_C/T_H\). Total entropy never falls; \(\Delta S = Q/T\) for a reservoir.
:::

:::links
- watch: [Thermodynamics screencasts](https://learncheme.com/screencasts/thermodynamics/) · LearnChemE, University of Colorado · short worked videos on each process
- read: [Thermodynamics notes](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/notes.html) · MIT · a first-year university treatment
- practise: [Engineering Physics questions](https://www.physicsandmathstutor.com/physics-revision/a-level-aqa/engineering-physics/) · Physics & Maths Tutor · first law and engine questions by topic [unofficial]
- explore: [Gas properties](https://phet.colorado.edu/en/simulations/gas-properties) · PhET · heat, compress and watch the molecules
- explore: [Energy forms and changes](https://phet.colorado.edu/en/simulations/energy-forms-and-changes) · PhET · follow energy from store to store

Links checked 23 December 2026.
:::

Next: [Engines, power stations and heat pumps](#eng.cycles)

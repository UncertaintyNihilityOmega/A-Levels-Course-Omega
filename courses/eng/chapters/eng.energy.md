@chapter eng.energy
@title Energy systems and sustainability
@level a2
@paper H404 sections 3.1, 3.2 and 3.5 · First-year degree: sustainability
@time 9–11 hours
@summary How electricity is generated, moved, balanced and stored, what each way of making it costs the planet, and how engineers measure the carbon in a product from raw material to scrap. You will size wind, water and solar devices and storage, and test green claims with numbers.

:::why
Almost every engineering decision now comes with an energy and carbon question. Should this house have a heat pump? How much storage does a windy grid need? Is the recycled version really better? Opinions are cheap. Engineers answer these questions with units, boundaries and arithmetic.
:::

## Before you start

You need work, power and efficiency from [Work, energy and power](#phys.energy), and it helps to have met heat engines and heat pumps in [Engines, power stations and heat pumps](#eng.cycles), and Bernoulli and momentum in [Fluid mechanics](#eng.fluids). How a generator works comes later, in [Transformers, motors and generators](#eng.motors); here you need only know that it turns shaft power into electrical power.

:::try Warm-up
Q: (#phys.energy) A 3.0 kW kettle runs for 2.0 minutes. Find the energy transferred in kJ.
A: \(E = Pt = 3000 \times 120 = 360\,\mathrm{kJ}\).
Q: (#phys.energy) A motor takes in 500 W and delivers 400 W. Find its efficiency.
A: \(\eta = 400/500 = 0.80\), or 80%.
Q: (#phys.energy) Find the gravitational potential energy gained by 200 kg of water lifted 30 m.
A: \(mgh = 200 \times 9.81 \times 30 = 58.9\,\mathrm{kJ}\).
:::

## Power, energy and capacity

**Energy** is what you pay for and what does the job. **Power** is how fast it flows. Mixing the two up is the most common mistake in every energy argument.

:::def Power
The rate of transferring energy, in watts: \(P = E/t\). A kettle has a power; a bill has an energy.
:::

:::def Kilowatt hour (kWh)
The energy transferred by 1 kW for 1 hour: \(1\,\mathrm{kWh} = 3.6\,\mathrm{MJ}\). Grids use MWh, GWh (10⁹ Wh) and TWh (10¹² Wh).
:::

:::def Capacity
The greatest power a generator or store is built to deliver continuously (its **rated** power), for example in MW. It says nothing about how often it actually runs at that power.
:::

A wind farm with a capacity of 500 MW does not produce 500 MW all the time: the wind drops, turbines are serviced, and sometimes the grid asks them to stop. The measure that links capacity to energy is the load factor.

:::def Load factor (capacity factor)
The energy a generator actually produced in a period, divided by the energy it would have produced by running at its capacity for the whole period.
:::

:::formula Energy from capacity
\[E = P_\text{cap} \times \text{load factor} \times t\]
\(P_\text{cap}\) capacity, \(t\) the time (8760 hours in a year). With \(P_\text{cap}\) in GW and \(t\) in hours, \(E\) is in GWh.
:::

:::eg An offshore wind farm has a capacity of 1.3 GW and, as a stated assumption, a load factor of 40%. Estimate its yearly output, and how many households it could match if each uses 2700 kWh a year.
\(E = 1.3 \times 0.40 \times 8760 = 4555\,\mathrm{GWh}\) [M1], which is about 4.6 TWh [A1]

Households: \(\dfrac{4.56 \times 10^9\,\mathrm{kWh}}{2700\,\mathrm{kWh}} = 1.7\) million [M1] [A1]

**Check.** The average power is \(1.3 \times 0.40 = 0.52\,\mathrm{GW}\), and \(0.52 \times 8760 = 4555\). "Matches the yearly use of 1.7 million homes" is fair; "powers 1.7 million homes" is not, because the homes need power on still evenings too.
:::

:::warn Load factor is not efficiency
**Efficiency** compares useful power out with power in **at the same moment**. **Load factor** compares energy actually made with the most that could have been made **over a period**. A wind turbine can convert the wind efficiently and still have a load factor of 30%, because the wind is often weak.
:::

## Where the UK's electricity comes from

In 2025 the UK generated 293.6 TWh of electricity. Gas was the largest single source, wind a close second. Renewables (wind, solar, hydro and bioenergy) supplied 52.1% and low-carbon sources (renewables plus nuclear) 64.3%. It was the first full year with no coal-fired generation: coal ended in 2024.

:::html
<figure class="fig small"><svg viewBox="0 0 340 224" role="img" aria-label="Bar chart of UK electricity generation in 2025. Gas 31.8 per cent, wind 29.5, bioenergy 14.0, nuclear 12.2, solar 6.9, hydro 1.8, everything else 3.8."><rect class="f2 s-ink sw1" x="130" y="10" width="159" height="20"/><text class="tl" x="122" y="25" text-anchor="end">gas (fossil)</text><text class="tl" x="295" y="25">31.8%</text><rect class="f1 s-ink sw1" x="130" y="40" width="147.5" height="20"/><text class="tl" x="122" y="55" text-anchor="end">wind</text><text class="tl" x="283.5" y="55">29.5%</text><rect class="f1 s-ink sw1" x="130" y="70" width="70" height="20"/><text class="tl" x="122" y="85" text-anchor="end">bioenergy</text><text class="tl" x="206" y="85">14.0%</text><rect class="f1 s-ink sw1" x="130" y="100" width="61" height="20"/><text class="tl" x="122" y="115" text-anchor="end">nuclear</text><text class="tl" x="197" y="115">12.2%</text><rect class="f1 s-ink sw1" x="130" y="130" width="34.5" height="20"/><text class="tl" x="122" y="145" text-anchor="end">solar</text><text class="tl" x="170.5" y="145">6.9%</text><rect class="f1 s-ink sw1" x="130" y="160" width="9" height="20"/><text class="tl" x="122" y="175" text-anchor="end">hydro</text><text class="tl" x="145" y="175">1.8%</text><rect class="f1 s-ink sw1" x="130" y="190" width="19" height="20"/><text class="tl" x="122" y="205" text-anchor="end">everything else</text><text class="tl" x="155" y="205">3.8%</text><path class="ax" d="M130 4L130 218"/></svg><figcaption>Where the UK's electricity came from in 2025, as a percentage of 293.6 TWh generated (Digest of UK Energy Statistics 2026).</figcaption></figure>
:::

:::warn Electricity is not all energy
These percentages are shares of **electricity**. A country also burns gas to heat homes and oil to run cars, lorries and aircraft. Suppose electricity is one fifth of all the energy a country uses (a made-up round figure for the sum). Then wind supplying 29.5% of the electricity supplies only about 6% of all the energy. Always ask "a percentage of what?".
:::

Electrifying transport and heating, with electric cars and heat pumps, moves demand onto the grid. That is why so much engineering work now goes into generation, networks and storage.

## Power from wind, water and the Sun

### Wind

Wind is moving air, so it carries kinetic energy. The turbine sweeps a circle of area \(A\), and each second a cylinder of air of length \(v\) passes through it.

:::proof Why the power in the wind is \(\tfrac12\rho Av^3\)
1. In one second, air moving at \(v\) fills a cylinder of area \(A\) and length \(v\): its volume is \(Av\).
2. Its mass is \(\rho A v\), where \(\rho\) is the air density. So the mass flow rate is \(\dot m = \rho A v\).
3. Each kilogram carries kinetic energy \(\tfrac12v^2\).
4. The power is the kinetic energy arriving each second: \(P = \dot m \times \tfrac12v^2 = \tfrac12\rho Av^3\).
:::

A turbine cannot take all of it. If it removed all the kinetic energy, the air behind would stop and no more could get through.

:::formula Power of a wind (or tidal stream) turbine
\[P = \tfrac12\rho A v^3 C_p\]
\(\rho\) fluid density, \(A = \pi R^2\) swept area (rotor radius \(R\)), \(v\) wind speed, \(C_p\) the **power coefficient**: the fraction of the wind's power the turbine extracts. \(C_p\) can never exceed the **Betz limit**, \(16/27 = 59.3\%\).
:::

:::proof The Betz limit, \(16/27\)
Treat the rotor as a thin disc in a tube of air. Upstream the air moves at \(v\), at the disc at \(v_d\), and far behind at \(v_w\).

1. Mass flow through the disc: \(\dot m = \rho A v_d\).
2. Momentum: the thrust on the disc is the momentum lost per second, \(F = \dot m(v - v_w) = \rho A v_d(v - v_w)\).
3. Bernoulli ([Fluid mechanics](#eng.fluids)) applies from far upstream to the front face, and from the back face to far downstream, but not across the disc. Far from the disc the pressure is \(p_0\).
4. Front: \(p_1 + \tfrac12\rho v_d^2 = p_0 + \tfrac12\rho v^2\). Back: \(p_2 + \tfrac12\rho v_d^2 = p_0 + \tfrac12\rho v_w^2\).
5. Subtracting, the pressure drop across the disc is \(p_1 - p_2 = \tfrac12\rho(v^2 - v_w^2)\), so \(F = \tfrac12\rho A(v - v_w)(v + v_w)\).
6. Setting steps 2 and 5 equal gives \(v_d = \tfrac12(v + v_w)\): the speed at the disc is the average.
7. The power taken is the kinetic energy lost per second: \(P = \tfrac12\dot m(v^2 - v_w^2) = \tfrac14\rho A(v + v_w)(v^2 - v_w^2)\).
8. Let \(a = v_w/v\). Then \(P = \tfrac12\rho Av^3 \times \tfrac12(1 + a)(1 - a^2)\), so \(C_p = \tfrac12(1 + a - a^2 - a^3)\).
9. \(\dfrac{\mathrm dC_p}{\mathrm da} = \tfrac12(1 - 2a - 3a^2) = \tfrac12(1 - 3a)(1 + a) = 0\) when \(a = \tfrac13\).
10. There \(C_p = \tfrac12 \times \tfrac43 \times \tfrac89 = \tfrac{16}{27}\).
:::

The most important feature is the \(v^3\). **Doubling the wind speed gives eight times the power.** A site with a little more wind is worth a great deal, which is why turbines are tall and why so many are offshore.

A turbine does not follow \(v^3\) for ever. Below the **cut-in speed** there is too little power to turn it usefully. Above the **rated speed** the blades are **pitched** (turned about their own long axis, so that they catch less of the wind) to shed the extra power, so the output stays at the rated value. Above the **cut-out speed** the turbine stops to protect itself.

:::eg A turbine has a rotor 120 m in diameter and \(C_p = 0.45\). Take \(\rho = 1.20\,\mathrm{kg\,m^{-3}}\). Find its power at 8.0 m s⁻¹ and at 16 m s⁻¹, given that its rated power is 5.0 MW.
\(A = \pi \times 60^2 = 11\,310\,\mathrm{m^2}\) [B1]

At 8 m s⁻¹: \(P = 0.5 \times 1.20 \times 11\,310 \times 8^3 \times 0.45\) [M1]
\(= 1.56\,\mathrm{MW}\) [A1]

At 16 m s⁻¹ the formula gives \(8 \times 1.56 = 12.5\,\mathrm{MW}\), more than the rating, so the output is held at **5.0 MW** [B1]

**Check.** Rated speed is where the formula reaches 5.0 MW: \(v^3 = 5.0\times10^6/(0.5 \times 1.20 \times 11\,310 \times 0.45)\), so \(v = 11.8\,\mathrm{m\,s^{-1}}\). Between 11.8 m s⁻¹ and cut-out the turbine gives 5.0 MW.
:::

:::plot Power against wind speed for the 120 m turbine: cubic from cut-in at 3 m/s to the rated 5.0 MW at 11.8 m/s, flat to the cut-out at 25 m/s.
--f "0.0030536*x**3+0*sqrt(x-3)+0*sqrt(11.79-x)" --label "output ∝ v³" --f "5+0*sqrt(x-11.79)+0*sqrt(25-x)" --label "rated 5 MW" --x 0 35 --y 0 7 --xlabel "wind speed / (m/s)" --ylabel "P / MW" --vline 25 --pt "3,0.08,cut-in@nw" --pt "25,5,cut-out@nw" --pt "8,1.56,1.56 MW at 8 m/s@se" --legend tr --alt "Zero below 3 metres per second, then a curve rising steeply to 5 megawatts at about 11.8 metres per second, then flat until 25 metres per second, where the turbine stops."
:::

The same formula works for a **tidal stream** turbine in the sea. Water is over 800 times denser than air, so a much smaller rotor in a much slower flow gives useful power.

### Water falling

:::formula Hydroelectric power
\[P = \eta\rho g \dot V H\]
\(\eta\) efficiency of turbine and generator, \(\rho = 1000\,\mathrm{kg\,m^{-3}}\) for water, \(\dot V\) volume flow rate (m³ s⁻¹), \(H\) the **head**: the height the water falls, after losses in the pipe.
:::

It is just \(mgh\) per second: each second a mass \(\rho\dot V\) of water falls through \(H\). Head losses in pipes are covered in [Real flow](#eng.flow).

:::eg A small hydro scheme takes \(2.5\,\mathrm{m^3\,s^{-1}}\) through a head of 40 m with an overall efficiency of 85%. Find its power and, with a load factor of 50%, its yearly output.
\(P = 0.85 \times 1000 \times 9.81 \times 2.5 \times 40\) [M1]
\(= 834\,\mathrm{kW}\) [A1]

\(E = 0.834 \times 0.50 \times 8760 = 3650\,\mathrm{MWh}\), about 3.7 GWh a year [M1] [A1]

**Check.** The 120 m wind turbine above gives the same power in a wind of only about 6.5 m s⁻¹. The difference is control: with a reservoir, you choose when to open the gate.
:::

### Sunlight

:::formula Solar panel power
\[P = \eta G A\]
\(\eta\) panel efficiency, \(G\) **irradiance**, the sunlight power arriving per square metre (W m⁻²), \(A\) panel area. A panel's **peak** rating (kWp) is its output at \(G = 1000\,\mathrm{W\,m^{-2}}\) at a standard cell temperature.
:::

:::eg A roof has 16 panels, each 1.7 m² in area, of efficiency 20%. In this location each kWp produces 900 kWh a year. The panels' manufacture and installation caused 4500 kg CO₂e. Grid electricity used in the house is 0.144 kg CO₂e per kWh. Find the peak rating, the yearly output, the load factor and the carbon payback time.
Peak: \(0.20 \times 1000 \times (16 \times 1.7) = 5.44\,\mathrm{kWp}\) [M1] [A1]

Yearly output: \(5.44 \times 900 = 4896\,\mathrm{kWh}\) [B1]

Load factor: \(\dfrac{4896}{5.44 \times 8760} = 10.3\%\) [M1] [A1]

Carbon avoided per year: \(4896 \times 0.144 = 705\,\mathrm{kg\,CO_2e}\) [M1], so payback \(= \dfrac{4500}{705} = 6.4\) years [A1]

**Check and decide.** The panels last decades, so they pay back their carbon several times over. The answer depends on what they **displace**: if every kWh replaced came from a gas station at 0.40 kg per kWh, the payback would be about 2.3 years. Say which assumption you used.
:::

## Comparing ways of generating electricity

No source wins on every count. An engineer compares at least five things: how much it produces and **when**; how reliably; how much land or sea it needs; what drives its cost; and its **life-cycle** carbon.

| Source | Output and control | Land or sea | Main cost | g CO₂e/kWh |
|---|---|---|---|---|
| coal | on demand | mine, ash | fuel | 820 |
| gas, combined cycle | on demand, quick | small plant | fuel | 490 |
| biomass | on demand | fuel crops | fuel | 230 |
| solar, large scale | daylight only | large area | panels | 48 |
| solar, rooftop | daylight only | roofs | panels | 41 |
| hydro | on demand with a reservoir | flooded valley | dam | 24 |
| nuclear | steady | small site | building it | 12 |
| wind, offshore | when windy | sea area | building it | 12 |
| wind, onshore | when windy | farmable between | building it | 11 |

The carbon figures are the median life-cycle values from the Intergovernmental Panel on Climate Change (2014 report). They include building the plant, mining or growing fuel and running it, not just what comes out of the chimney. Real projects vary around them.

A source that can be turned up and down on request is called **dispatchable**. Wind and solar are **variable**: you can turn them down, but not up beyond what the weather gives. Nuclear plants run most cheaply at steady full power.

### Strengths and limits, source by source

- **Gas** turns up and down quickly and needs little land, so it fills gaps. It burns a fossil fuel, its price swings with world markets, and leaks of methane add to its footprint. Capturing the CO₂ is possible but adds cost and uses some of the output.
- **Nuclear** gives large, steady, low-carbon output from a small site, in any weather. It is slow and very expensive to build, and its waste needs safe management for a very long time.
- **Wind** is low-carbon with no fuel bill. It is variable, needs large areas and new cables, and affects views, birds and, offshore, sea life. Offshore winds are steadier and stronger but building at sea costs more.
- **Solar** has no moving parts, fits on roofs and is quick to install. It gives nothing at night and, in Britain, much less in winter, when demand is highest.
- **Hydro** and **pumped storage** respond within seconds and last for many decades. Good sites are few, and a reservoir floods land and changes a river.
- **Bioenergy** can be stored and burned on demand. It counts as low-carbon only if the fuel is regrown and transport and processing are small; it competes for land with food and forests.
- **Tidal** power is predictable years ahead, because it follows the Moon and Sun. It gives nothing at slack water, the good sites are limited and the sea is a hard place for machines.

None of these lines settles a question alone. A balanced answer picks the criteria that matter for the situation, such as a remote island, a city rooftop or a national grid, and then weighs them.

:::warn "Zero carbon" is a claim about the chimney
Wind turbines, solar panels and nuclear stations burn no fossil fuel while running, but they need steel, concrete, silicon and fuel processing. Their life-cycle emissions are small, not zero. Say **low-carbon**.
:::

### Land

:::eg Wind turbines of rotor diameter 120 m are spaced \(7D\) apart along the wind and \(5D\) across it. Each averages 2.0 MW. A solar farm has panels of efficiency 20% covering 40% of the ground, and the average irradiance over the year, day and night, is 110 W m⁻². Compare the average power per square metre of land.
Wind: area per turbine \(= 35D^2 = 35 \times 120^2 = 504\,000\,\mathrm{m^2}\) [M1]
\(\dfrac{2.0\times10^6}{504\,000} = 4.0\,\mathrm{W\,m^{-2}}\) [A1]

Solar: \(110 \times 0.20 \times 0.40 = 8.8\,\mathrm{W\,m^{-2}}\) [M1] [A1]

**Check and decide.** Solar makes about twice as much per square metre, but the land between wind turbines can still be farmed, and offshore wind takes no farmland at all. "Land use" needs a sentence, not just a number.
:::

### Cost

Building costs money once; fuel costs money every time the plant runs. A simple way to compare is the **levelised cost of electricity**: total yearly cost divided by yearly energy, in £ per MWh.

:::def Levelised cost of electricity
The average cost of each unit of electricity a plant makes over its life, including building, operating and fuel. The full version also discounts future money; here the building cost is turned into a fixed yearly charge.
:::

:::eg Use these made-up round numbers to compare two 100 MW plants. Wind: building £130 million, yearly operation £3 million, load factor 38%. Gas: building £70 million, yearly operation £2 million, fuel £60 per MWh of electricity. Each year a charge of 9% of the building cost repays the loan. Compare the cost per MWh when the gas plant runs at a load factor of 50% and of 10%.
Wind: energy \(= 100 \times 0.38 \times 8760 = 332\,900\,\mathrm{MWh}\). Yearly cost \(= 0.09 \times 130 + 3 = £14.7\) million. So £44 per MWh. [M1] [A1]

Gas at 50%: energy \(= 438\,000\,\mathrm{MWh}\). Fixed cost \(= 0.09 \times 70 + 2 = £8.3\) million, that is £19 per MWh, plus fuel £60: **£79 per MWh** [M1] [A1]

Gas at 10%: the same £8.3 million is spread over only 87 600 MWh, £95 per MWh, plus fuel: **£155 per MWh** [A1]

**Check.** A plant with cheap fuel wants to run all the time; a plant kept for still days runs rarely, and its electricity is dear because its fixed costs are spread thin. Yet the grid still needs it, so someone must pay for it to be there.
:::

## Moving power: the grid

The **grid** joins power stations to users. Britain's transmission network runs at 275 kV and 400 kV, and transformers step the voltage down in stages to 230 V at your socket. The reason is \(I^2R\). For a given power \(P = VI\), a higher voltage means a smaller current, and the heating loss in the cables goes as the square of the current.

:::eg A line of resistance 5.0 Ω carries 200 MW. Compare the power lost at 400 kV and at 40 kV, treating it as a simple d.c. circuit.
At 400 kV: \(I = \dfrac{200\times10^6}{400\times10^3} = 500\,\mathrm{A}\), loss \(= I^2R = 500^2 \times 5.0 = 1.25\,\mathrm{MW}\) [M1] [A1]

At 40 kV: \(I = 5000\,\mathrm{A}\), loss \(= 125\,\mathrm{MW}\) [A1]

**Check.** Ten times less voltage means a hundred times more loss: 0.6% against 63% of the power sent. Real grids are three-phase a.c., which changes the constants but not the idea (see [Alternating currents](#phys.ac)).
:::

## Keeping the balance

A grid has almost no storage inside its wires. **At every instant, generation must equal demand plus losses.** When they differ, the energy comes from, or goes into, the spinning generators, and their speed changes.

Power stations spin their generators in step with each other. Their speed sets the frequency of the a.c. supply, 50 Hz in Britain.

:::key Frequency shows the balance
If demand exceeds generation, the spinning machines slow down and the frequency **falls**. If generation exceeds demand, it **rises**. In Britain the legal limits on the steady frequency are 49.5 Hz to 50.5 Hz.
:::

:::def Inertia (of a grid)
The kinetic energy stored in all the rotating machines connected to the grid. The more there is, the more slowly the frequency changes after a sudden imbalance.
:::

:::formula Rate of change of frequency
\[\frac{\mathrm df}{\mathrm dt} = -\frac{\Delta P\, f}{2E_k}\]
\(\Delta P\) sudden shortfall of power (W), \(f\) frequency (Hz), \(E_k\) stored rotational kinetic energy (J). It holds at the moment of the loss, before anything responds.
:::

:::proof Where the rate of change of frequency comes from
1. The machines store \(E_k = \tfrac12 I_m\omega^2\), with \(I_m\) their combined mass moment of inertia and \(\omega\) their angular speed.
2. A shortfall \(\Delta P\) is made up from this store: \(\dfrac{\mathrm dE_k}{\mathrm dt} = -\Delta P\).
3. Differentiating step 1: \(\dfrac{\mathrm dE_k}{\mathrm dt} = I_m\omega\dfrac{\mathrm d\omega}{\mathrm dt} = \dfrac{2E_k}{\omega}\dfrac{\mathrm d\omega}{\mathrm dt}\).
4. So \(\dfrac{\mathrm d\omega}{\mathrm dt} = -\dfrac{\Delta P\,\omega}{2E_k}\).
5. The frequency is proportional to \(\omega\), so \(\mathrm df/f = \mathrm d\omega/\omega\), which gives \(\dfrac{\mathrm df}{\mathrm dt} = -\dfrac{\Delta P\,f}{2E_k}\).
:::

:::eg A grid at 50 Hz has 120 GJ of rotational kinetic energy. A 1.2 GW generator suddenly trips. How fast does the frequency start to fall, and how long until it would reach 49.5 Hz if nothing responded? Repeat with 60 GJ.
\(\dfrac{\mathrm df}{\mathrm dt} = -\dfrac{1.2\times10^9 \times 50}{2 \times 120\times10^9} = -0.25\,\mathrm{Hz\,s^{-1}}\) [M1] [A1]

Time to fall 0.5 Hz: \(0.5/0.25 = 2.0\,\mathrm{s}\) [A1]

With 60 GJ the rate doubles and the time halves to 1.0 s [B1]

**Decide.** Wind farms and solar parks connected through electronics add little inertia by themselves. A grid with less inertia needs faster response: batteries that can change output within a fraction of a second, or spinning machines kept turning just for their inertia.
:::

Grid operators keep layers of defence, fastest first:

1. **Inertia**: automatic and instant, but it only slows the fall.
2. **Frequency response**: batteries, and hydro or gas plant on standby, change output within seconds.
3. **Reserve**: more plant brought up over minutes.
4. **Demand response**: large users (or many chargers and heaters) agree to use less, or later, for payment.
5. **Interconnectors**: undersea cables to other countries import or export power.
6. **Last resort**: automatic disconnection of some customers to save the rest.

Demand response works because some loads do not care exactly **when** they run.

:::eg Two million electric cars are plugged in at 6 pm, each on a 7.0 kW home charger, and each needs 10 kWh. Find the extra demand if all charge at once, and if the charging is spread evenly over the 7 hours from midnight.
All at once: \(2\times10^6 \times 7.0\,\mathrm{kW} = 14\,\mathrm{GW}\) [M1] [A1]

Energy needed: \(2\times10^6 \times 10\,\mathrm{kWh} = 20\,\mathrm{GWh}\) [B1]

Spread over 7 hours: \(20/7 = 2.9\,\mathrm{GW}\) [M1] [A1]

**Check and decide.** Charging together at 6 pm would add a third to a 40 GW evening peak. Spread overnight, the same energy is a small fraction of the peak and can soak up night wind. Smart chargers that wait for a cheap night price do this automatically. Most drivers only care that the car is full by morning.
:::

:::story The afternoon the frequency fell, 9 August 2019
At 4:52 pm a lightning strike hit a transmission line. The line's protection dealt with it, but within seconds the Hornsea One offshore wind farm lost 737 MW and units at Little Barford gas station tripped, a steam turbine (244 MW) and then a gas turbine (210 MW). Some small local generators also switched off. The system was holding fast back-up sized for losing about 1000 MW, its largest single source. The frequency fell to 48.8 Hz, and automatic protection disconnected about 5% of demand: more than a million customers. The network companies restored supplies early the same evening, but the disruption to trains lasted much longer. Ofgem found that the two large power stations had failed to stay connected after the lightning strike. The lessons: several losses can come at once, small generators matter, and critical loads such as railway signalling need their own protection.
:::

## Storing energy

Storage moves energy from when it is plentiful to when it is needed. Two numbers describe a store: how much **energy** it holds (kWh or GWh) and how fast it can give it, its **power** (kW or GW).

:::def Round-trip efficiency
The energy you get out of a store divided by the energy you put in to charge it.
:::

:::def C-rate
The charging or discharging power of a battery divided by its energy capacity, in h⁻¹. At 1C a battery empties in one hour; at 0.5C in two hours.
:::

### Pumped hydro

Cheap surplus electricity pumps water uphill; when it is needed, the water runs back down through turbines. The energy stored is \(mgh\), less losses.

:::eg An upper reservoir holds \(7.0 \times 10^6\,\mathrm{m^3}\) of water usable for generation, with a head of 500 m and generating efficiency 90%. Find the electrical energy it can deliver, the flow needed to give 1.7 GW, and how long it lasts at that power.
\(E = \eta\rho Vgh = 0.90 \times 1000 \times 7.0\times10^6 \times 9.81 \times 500\) [M1]
\(= 3.09 \times 10^{13}\,\mathrm{J} = 8.6\,\mathrm{GWh}\) [A1]

\(\dot V = \dfrac{P}{\eta\rho g H} = \dfrac{1.7\times10^9}{0.90 \times 1000 \times 9.81 \times 500} = 385\,\mathrm{m^3\,s^{-1}}\) [M1] [A1]

Time \(= 7.0\times10^6 / 385 = 18\,200\,\mathrm{s}\), about 5.0 hours [A1]

**Check.** These are close to the figures for Dinorwig in north Wales, opened in 1984: 1.73 GW and about 9 GWh. The round trip of a pumped-storage plant, pumping up and generating again, typically returns 75 to 80% of the energy.
:::

### Batteries, hydrogen and heat

**Batteries** (mostly lithium-ion) respond in a fraction of a second and have high round-trip efficiency, often 80 to 90%, but cost a lot per kWh stored. A home battery of 13.5 kWh delivering 5 kW runs at \(5/13.5 = 0.37\,\mathrm{C}\) and lasts 2.7 hours.

**Hydrogen** made by splitting water (electrolysis) can be stored for months in large quantities and burned or used in a fuel cell later. The penalty is the two conversions: with an electrolyser 65% efficient and a generator 55% efficient, only \(0.65 \times 0.55 = 36\%\) comes back.

**Heat** is cheap to store. A 200 litre hot water tank warmed from 20 °C to 60 °C holds \(mc\,\Delta T = 200 \times 4180 \times 40 = 33.4\,\mathrm{MJ}\), about 9.3 kWh. If the energy is wanted as heat anyway, charge a tank, not a battery. How well the tank keeps it depends on its insulation, as in [Heat transfer](#eng.heat).

| Store | Good at | Limit |
|---|---|---|
| battery | fast response, hours | cost per kWh, wears with cycles |
| pumped hydro | large, long life | needs hills and water |
| hydrogen | months of storage | most energy lost in conversion |
| hot water | cheap, simple | only useful as heat |

No store is best at everything, so a grid uses several: batteries for seconds and hours, pumped water for the evening peak, and something like hydrogen or dispatchable plant for windless weeks. When you size one, always ask for **both** numbers: the energy (how long) and the power (how fast). A store of 9 GWh that can only give 0.1 GW is useless in an evening peak, and a 2 GW battery that empties in ten minutes cannot cover a still night.

:::html
<figure class="fig small"><svg viewBox="0 0 344 232" role="img" aria-label="Demand over 24 hours as a step graph, from 25 gigawatts at night to 45 gigawatts in the early evening. A dashed line marks a steady supply of 35.1 gigawatts. Below the line, from about 22:00 to 07:00, storage charges; above it, mainly from 07:00 to 09:00 and 16:00 to 22:00, storage discharges. About 61 gigawatt hours move each way."><rect class="f1" x="42" y="105.5" width="12" height="42.5"/><rect class="f1" x="54" y="105.5" width="12" height="54.5"/><rect class="f1" x="66" y="105.5" width="12" height="60.5"/><rect class="f1" x="78" y="105.5" width="12" height="60.5"/><rect class="f1" x="90" y="105.5" width="12" height="54.5"/><rect class="f1" x="102" y="105.5" width="12" height="36.5"/><rect class="f1" x="114" y="105.5" width="12" height="12.5"/><rect class="f2" x="126" y="88" width="12" height="17.5"/><rect class="f2" x="138" y="76" width="12" height="29.5"/><rect class="f2" x="150" y="82" width="12" height="23.5"/><rect class="f2" x="162" y="88" width="12" height="17.5"/><rect class="f2" x="174" y="94" width="12" height="11.5"/><rect class="f2" x="186" y="94" width="12" height="11.5"/><rect class="f2" x="198" y="100" width="12" height="5.5"/><rect class="f2" x="210" y="100" width="12" height="5.5"/><rect class="f2" x="222" y="94" width="12" height="11.5"/><rect class="f2" x="234" y="76" width="12" height="29.5"/><rect class="f2" x="246" y="52" width="12" height="53.5"/><rect class="f2" x="258" y="46" width="12" height="59.5"/><rect class="f2" x="270" y="58" width="12" height="47.5"/><rect class="f2" x="282" y="76" width="12" height="29.5"/><rect class="f2" x="294" y="94" width="12" height="11.5"/><rect class="f1" x="306" y="105.5" width="12" height="12.5"/><rect class="f1" x="318" y="105.5" width="12" height="30.5"/><path class="c1 sw2" d="M42 148L54 148L54 160L66 160L66 166L78 166L78 166L90 166L90 160L102 160L102 142L114 142L114 118L126 118L126 88L138 88L138 76L150 76L150 82L162 82L162 88L174 88L174 94L186 94L186 94L198 94L198 100L210 100L210 100L222 100L222 94L234 94L234 76L246 76L246 52L258 52L258 46L270 46L270 58L282 58L282 76L294 76L294 94L306 94L306 118L318 118L318 136L330 136"/><path class="ln thin dash" d="M42 105.5L330 105.5"/><path class="ax" d="M42 16L42 196"/><path class="ax" d="M42 196L334 196"/><path class="ax" d="M38 196L42 196"/><text class="ts" x="34" y="200" text-anchor="end">20</text><path class="ax" d="M38 136L42 136"/><text class="ts" x="34" y="140" text-anchor="end">30</text><path class="ax" d="M38 76L42 76"/><text class="ts" x="34" y="80" text-anchor="end">40</text><path class="ax" d="M38 16L42 16"/><text class="ts" x="34" y="20" text-anchor="end">50</text><path class="ax" d="M42 196L42 200"/><text class="ts" x="42" y="213" text-anchor="middle">0</text><path class="ax" d="M114 196L114 200"/><text class="ts" x="114" y="213" text-anchor="middle">6</text><path class="ax" d="M186 196L186 200"/><text class="ts" x="186" y="213" text-anchor="middle">12</text><path class="ax" d="M258 196L258 200"/><text class="ts" x="258" y="213" text-anchor="middle">18</text><path class="ax" d="M330 196L330 200"/><text class="ts" x="330" y="213" text-anchor="middle">24</text><text class="tl" x="46" y="12">GW</text><text class="ts" x="188" y="228" text-anchor="middle">hour of the day</text><text class="tl" x="80.4" y="126.4" text-anchor="middle">charging</text><text class="tl" x="264" y="30.4" text-anchor="middle">discharging</text><text class="tl" x="192" y="136" text-anchor="middle">supply 35.1 GW</text><path class="ln-m thin" d="M192 126.4L192 107.5"/></svg><figcaption>One example day with the same output from the generators every hour, equal to the average demand. Storage fills up when demand is below that level and empties when demand is above it. Losses are ignored here.</figcaption></figure>
:::

In this day the average demand is 35.1 GW. About 61 GWh goes into storage at night and comes out in the daytime, and the store must be able to take in or give out about 10 GW. With an 80% round trip, 61 GWh out would need 76 GWh in, so the generators would have to run a little above the average.

:::eg A still winter evening leaves a shortfall of 8.0 GW for 4.0 hours. A store's discharge is 90% efficient, and only 90% of its rated capacity may be used. Find the capacity needed, and compare with pumped hydro stores of 9 GWh and home batteries of 13.5 kWh usable.
Energy to deliver: \(8.0 \times 4.0 = 32\,\mathrm{GWh}\) [B1]

Rated capacity: \(\dfrac{32}{0.90 \times 0.90} = 39.5\,\mathrm{GWh}\) [M1] [A1]

**Pumped hydro:** \(39.5/9 = 4.4\), so **five** stores like Dinorwig's [A1]

**Home batteries:** the 13.5 kWh is what one battery can deliver, so compare it with the 32 GWh delivered, not with the rated 39.5 GWh: \(\dfrac{32 \times 10^6\,\mathrm{kWh}}{13.5\,\mathrm{kWh}}\) is about 2.4 million batteries [B1]

**Check.** And this covers one evening. A windless **week** needs far more energy than any battery fleet now planned, which is why grids also keep dispatchable plant, build interconnectors and study hydrogen.
:::

Now put it together. The widget simulates one day with a fixed demand curve and example wind and solar days. Choose how much wind, solar, nuclear and storage to build; gas fills every gap. Press **Wind only** and look at the evening. Then press **A mix**. Then set storage to zero and raise it in steps of 50 GWh, watching the gas used and the readout **Surplus stored / exported**. Its second number, the exported energy, is the surplus that goes unstored.

:::html
<div class="widget" data-w="eng-grid"></div>
:::

You should have found that wind alone leaves a surplus at night yet still needs gas on the still evening, that solar helps mainly in daylight unless it is stored, and that storage turns surplus into evening supply, with diminishing returns once it can hold most of the day's surplus. It is a model: one day, no network limits, no other countries, no weather surprises.

## Carbon: embodied and operational

:::def Carbon dioxide equivalent (CO₂e)
The amount of carbon dioxide that would cause the same warming as the mix of greenhouse gases actually released. It lets you add methane and other gases to CO₂.
:::

:::def Operational carbon
The emissions from running a product or building: fuel burned and electricity used over its life.
:::

:::def Embodied carbon
The emissions from making it: extracting and processing materials, manufacturing, transporting and building, and dealing with it at the end of its life.
:::

For materials a common slice is **cradle to gate**: from raw material to the factory gate. For construction materials, using 2020 values from the Institution of Structural Engineers (kg CO₂e per kg): steel open sections 2.45 in the UK (world average 1.55), glulam (glued laminated timber: boards glued into one large beam) 0.512, cross-laminated timber 0.437, softwood 0.263, plywood 0.681, unreinforced concrete 0.103, reinforcing bar 0.684, brick 0.213. The timber values do not count the carbon the tree absorbed. These values are updated often, so always state the year and source.

:::formula Embodied carbon
\[\text{carbon} = \text{mass} \times \text{carbon factor}\]
Compare designs that do the **same job**, not equal masses.
:::

:::eg A floor beam 6.0 m long must have the same bending stiffness \(EI\) as a steel UB 305 × 165 × 40 (\(I = 8503\,\mathrm{cm^4}\), 40.3 kg per metre, \(E = 210\) GPa). The alternative is a glulam rectangle 200 mm wide (\(E = 12\) GPa, \(\rho = 650\,\mathrm{kg\,m^{-3}}\)). Find its depth and compare the embodied carbon.
Same \(EI\): \(I_\text{glulam} = 8503\times10^4 \times \dfrac{210}{12} = 1.488\times10^9\,\mathrm{mm^4}\) [M1]

\(\dfrac{bd^3}{12} = 1.488\times10^9\) with \(b = 200\), so \(d = 447\,\mathrm{mm}\) [M1] [A1]

Mass: glulam \(0.200 \times 0.447 \times 650 = 58.1\,\mathrm{kg\,m^{-1}}\) [A1]

Carbon per metre: steel \(40.3 \times 2.45 = 98.7\), glulam \(58.1 \times 0.512 = 29.7\,\mathrm{kg\,CO_2e}\) [M1] [A1]

**Decision.** Glulam has about 30% of the embodied carbon (or 48% against world-average steel) for equal stiffness, but it is 447 mm deep against 303 mm, which may not fit under the floor. Check strength, fire, moisture and end of life too. For the whole 6 m beam: 592 kg CO₂e of steel against 178 kg of glulam.
:::

Why stiffness? A floor beam is usually limited by how much it sags, as in [Bending stress and deflection](#eng.bending). Comparing 1 kg of steel with 1 kg of timber would be meaningless.

### Operational carbon and payback

A design choice often trades embodied carbon now for operational savings later. The **carbon payback time** is the extra embodied carbon divided by the carbon saved each year.

:::eg A house needs 12 000 kWh of heat a year. Compare a gas boiler of efficiency 90% (gas: 0.183 kg CO₂e per kWh of fuel, a value given for this question) with a heat pump of seasonal coefficient of performance 3.0 using grid electricity at 0.144 kg CO₂e per kWh. Take gas at 7p and electricity at 25p per kWh.
Gas used: \(12\,000/0.90 = 13\,333\,\mathrm{kWh}\), emitting \(13\,333 \times 0.183 = 2440\,\mathrm{kg\,CO_2e}\) [M1] [A1]

Heat pump electricity: \(12\,000/3.0 = 4000\,\mathrm{kWh}\), emitting \(4000 \times 0.144 = 576\,\mathrm{kg}\) [M1] [A1]

Saving: \(1864\,\mathrm{kg}\) a year, about 76% [A1]

Running cost: gas \(13\,333 \times £0.07 = £933\); heat pump \(4000 \times £0.25 = £1000\) [B1]

**Judge.** The carbon case is strong; the running cost at these prices is slightly worse, and depends on the two prices and on the COP, which falls if the radiators need very hot water. A balanced answer says both.
:::

## Life-cycle assessment

:::def Life-cycle assessment (LCA)
A study of the environmental effects of a product over its whole life, from raw materials to end of life, for a stated function and boundary.
:::

:::def Functional unit
The job that is being compared, stated as a quantity: for example "one drink served" or "lighting a room for 10 000 hours". Products are compared per functional unit, not per item.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 268" role="img" aria-label="A loop of five stages: raw materials, manufacture, transport, use and end of life, joined by arrows clockwise. From end of life, an arrow labelled recycle goes back to manufacture and an arrow labelled reuse goes back to use."><rect class="f1 s-ink sw1" x="114" y="11" width="112" height="30"/><text class="tl" x="170" y="30" text-anchor="middle">raw materials</text><rect class="f1 s-ink sw1" x="220" y="93" width="112" height="30"/><text class="tl" x="276" y="112" text-anchor="middle">manufacture</text><rect class="f1 s-ink sw1" x="200" y="215" width="112" height="30"/><text class="tl" x="256" y="234" text-anchor="middle">transport</text><rect class="f1 s-ink sw1" x="36" y="215" width="112" height="30"/><text class="tl" x="92" y="234" text-anchor="middle">use</text><rect class="f1 s-ink sw1" x="10" y="93" width="112" height="30"/><text class="tl" x="66" y="112" text-anchor="middle">end of life</text><path class="ln" d="M214 46L262 86" marker-end="url(#ahs)"/><path class="ln" d="M278 128L266 208" marker-end="url(#ahs)"/><path class="ln" d="M194 230L154 230" marker-end="url(#ahs)"/><path class="ln" d="M64 212L48 130" marker-end="url(#ahs)"/><path class="ln" d="M78 88L124 48" marker-end="url(#ahs)"/><path class="c2 sw2 dash" d="M128 108L212 108" marker-end="url(#ahs)"/><text class="tl" x="170" y="101" text-anchor="middle">recycle</text><path class="c2 sw2 dash" d="M84 128L100 208" marker-end="url(#ahs)"/><text class="tl" x="103" y="170">reuse</text></svg><figcaption>The life of a product. Each stage uses energy and materials and causes emissions; the loops back are where a circular economy saves them.</figcaption></figure>
:::

:::steps
1. **Goal and scope**: the question, the functional unit and the boundary (which stages count).
2. **Inventory**: list the materials, energy and transport for every stage, with quantities.
3. **Impact assessment**: multiply by factors (for carbon, kg CO₂e per unit) and add up. Other impacts include water use, toxic releases and land.
4. **Interpretation**: find the biggest stage (the **hotspot**), test how sensitive the answer is to your assumptions, and decide.
:::

### Drawing the boundary

The boundary decides the answer, so state it. **Cradle to gate** stops at the factory door. **Cradle to grave** follows the product through use to disposal. For buildings the stages are often labelled A (making and building: A1 to A3 are raw materials, transport to the factory and manufacture; A4 and A5 are transport to site and construction), B (use and maintenance) and C (end of life: demolition, transport, processing and disposal). The embodied carbon figures above cover A1 to A3 only.

A useful last step is a **sensitivity check**: change one uncertain input and see whether the decision changes.

:::eg Do a simple carbon LCA of an electric kettle over 5 years. It contains 0.50 kg of steel (2.0 kg CO₂e per kg) and 0.40 kg of plastic (3.5 kg CO₂e per kg); transport adds 1.0 kg. It boils 1500 times a year, each using 0.10 kWh of grid electricity (0.144 kg CO₂e per kWh). End of life adds 0.2 kg.
Materials and manufacture: \(0.50 \times 2.0 + 0.40 \times 3.5 = 2.4\,\mathrm{kg}\) [M1] [A1]

Use: \(0.10 \times 1500 \times 5 = 750\,\mathrm{kWh}\), giving \(750 \times 0.144 = 108\,\mathrm{kg}\) [M1] [A1]

Total: \(2.4 + 1.0 + 108 + 0.2 = 111.6\,\mathrm{kg\,CO_2e}\) [A1]

**Interpret.** Use is about 97% of the total, so the best design change is to make people boil less water: a clear minimum-fill mark, a kettle that heats one cup, or better insulation. Lighter plastic would barely matter.
:::

**Sensitivity.** Suppose households fill the kettle with twice the water they need, so that careful filling would halve the use stage. That saves 54 kg of CO₂e over five years, more than twenty times the 2.4 kg in the materials. Halving the plastic instead would save only 0.7 kg. The decision is robust: attack the use stage.

The answer is different for other products. For a laptop or a phone, used with little power for a few years, manufacture is usually the hotspot, so making it last longer matters most.

## The circular economy and the waste hierarchy

A **linear** economy takes materials, makes things and throws them away. A circular one tries to keep them in use.

:::def Circular economy
An economy designed to eliminate waste and pollution, keep products and materials in use at their highest value, and regenerate nature.
:::

:::key The waste hierarchy, best first
1. **Prevention**: use less material, make things last, do not make waste.
2. **Preparing for reuse**: clean, check, repair and use again.
3. **Recycling**: turn waste back into material.
4. **Other recovery**: for example burning it to make electricity.
5. **Disposal**: landfill, or burning with no useful energy.
:::

Designers decide at the drawing board how much of this is possible.

:::def Design for disassembly
Designing a product so that it can be taken apart quickly, without damage, into parts that can be repaired, reused or recycled by material.
:::

Good habits: screws and clips instead of glue; one material per part, and fewer materials overall; plastic parts marked with their type; standard fasteners and one tool; batteries and wearing parts that lift out; modules that can be upgraded. Recycling works best for clean, single materials: see [Choosing a material](#eng.selection) and [Materials](#eng.materials).

:::eg A company makes a desk lamp with a glued ABS shell, a steel base bonded with epoxy and a sealed LED board. Many are thrown out when the switch fails. Suggest three changes, and say where each sits in the waste hierarchy.
1. Hold the shell with screws or snap fits, so the switch can be replaced: **preparing for reuse** (repair). [B1]

2. Use a standard replaceable switch and LED module, and keep spares available: this **prevents** waste by making the lamp last. [B1]

3. Bolt the steel base on instead of gluing it, and mark the ABS, so both can be separated: **recycling**. [B1]

**Check the cost.** Screws add assembly time and a few pence, and a repairable design may sell fewer replacements. The engineer states the trade-off; the business and the law decide.
:::

Recycling a metal usually takes far less energy than making it from ore.

:::eg Take 200 MJ per kg for primary aluminium and 10 MJ per kg for recycled. Find the energy saved by recycling 1.0 tonne, in MWh, and how many homes' yearly electricity (2700 kWh each) it matches.
Saving: \((200 - 10) \times 1000 = 190\,000\,\mathrm{MJ} = 190\,\mathrm{GJ}\) [M1]

\(\dfrac{190\,000}{3.6} = 52\,800\,\mathrm{kWh} = 52.8\,\mathrm{MWh}\) [A1]

That matches about 20 homes' yearly electricity [B1]

**Check.** A 95% saving is why aluminium scrap is valuable, and why mixing alloys, which limits what recycled metal can be used for, matters.
:::

### Recycling and up-cycling

:::def Up-cycling
Turning a used product or waste material into something of higher value, without first breaking it down into raw material.
:::

Freitag makes bags from used lorry tarpaulins: the sheet is cut and sewn, not melted. **Recycling** breaks a thing down into material, which takes more energy, and some materials lose quality each time (**down-cycling**, such as drinks bottles becoming lower-grade fibre). On the waste hierarchy, up-cycling sits with reuse, so it usually ranks above recycling. Its limits: supply of the same waste is small and irregular, each piece differs, much hand work is needed, and the product may be hard to recycle afterwards.

### Eco-materials

:::def Eco-material
A material chosen because its production, use or disposal harms the environment less than the usual alternative.
:::

| Kind | Example | Limit |
|---|---|---|
| Recycled | recycled PET from bottles, recycled aluminium | supply and quality vary; contamination |
| Bio-based (made from plants) | PLA plastic from maize starch, used in 3D printing | needs farmland; "bio-based" does not mean it rots in a garden |
| Certified timber | FSC-certified wood from managed forests | still needs transport and finishing; only as good as the checks |

No material is "green" by name. Check its whole life with a life-cycle assessment.

### Rules and incentives

Governments push designers with rules they must follow and money that rewards good choices. A **directive** is a European Union law that each member country turns into its own rules; the UK's electrical waste and hazardous substance regulations began that way. These are the ones to know.

- **WEEE** (Waste Electrical and Electronic Equipment) Regulations: makers and importers must register and help pay for collection and recycling, and mark products with a crossed-out wheeled bin so that they do not go in ordinary waste. Shops must take back old items in certain cases.
- **RoHS** (Restriction of Hazardous Substances) Regulations: electrical and electronic products must contain no more than tiny set amounts of certain harmful substances, including lead, mercury and cadmium.
- **Energy labels:** washing machines, fridges, televisions, lamps and some other products show an energy efficiency class, on a scale from A to G for many of them, so buyers can compare.
- **Grants:** in England and Wales the Boiler Upgrade Scheme gives a grant towards a heat pump (£7,500 in 2026, more for homes heated by oil).
- **Taxes:** the Plastic Packaging Tax charges packaging with less than 30% recycled plastic (£228.82 a tonne from April 2026).

## Judging a claim

Adverts and reports are full of claims. Test each one:

:::steps
1. **What quantity?** Power or energy? Per year, per item, per use?
2. **Compared with what?** A claim of "saves 80%" needs a baseline.
3. **What boundary?** Only running, or the whole life cycle?
4. **What assumptions?** Load factor, carbon factor, lifetime.
5. **Calculate** a rough figure and compare it with the claim.
:::

:::eg A company says its reusable cup "cuts your coffee carbon by 100%". Making the cup causes 900 g CO₂e, each wash 15 g, and each disposable paper cup 35 g. Test the claim.
Reusable: \(900 + 15n\) grams for \(n\) drinks. Disposable: \(35n\). [B1]

They are equal when \(900 + 15n = 35n\), so \(n = 45\) [M1] [A1]

Per drink after 200 uses: \((900 + 3000)/200 = 19.5\,\mathrm{g}\), a saving of 44%, not 100% [M1] [A1]

**Judge.** The claim is false: the cup never reaches zero because it must be made and washed. The honest claim is "after about 45 uses it causes less carbon than disposable cups; after 200, about 44% less, on these figures".
:::

:::board
OCR A Level Design and Technology: Design Engineering (H404) prints no formula sheet: a formula you need is usually printed in the question, though simple ones such as efficiency and \(P = VI\) are not.
:::

:::eg Spot the error: a village has a 2.0 MW wind turbine. A student estimates how many homes it supplies each year, using 2700 kWh per home and a load factor of 30%.
Line 1: energy per year \(= 2.0 \times 8760 = 17\,520\,\mathrm{MWh}\)

Line 2: \(17\,520\,\mathrm{MWh} = 1.752 \times 10^7\,\mathrm{kWh}\)

Line 3: homes \(= 1.752\times10^7 / 2700 = 6490\)

**Line 1 is wrong: it treats the capacity as if it were produced all year and leaves out the load factor.** [M0] [A0] Lines 2 and 3 are correct in method and earn [M1] on the carried value.

Correct working: \(E = 2.0 \times 0.30 \times 8760 = 5256\,\mathrm{MWh}\) [M1] [A1]

Homes \(= 5.256\times10^6/2700 = 1950\) [A1]

Check: the average output is 0.6 MW. A home using 2700 kWh a year draws 308 W on average, and \(0.6\,\mathrm{MW} \div 308\,\mathrm{W}\) is about 1950 homes.
:::

:::exam Writing about sustainability
- Give numbers with units and say their source or that they are assumptions.
- Say "low-carbon", not "zero carbon", unless the boundary is the chimney only and you say so.
- Balance: name an advantage **and** a limit of each option, then reach a judgement linked to the situation in the question.
- Keep power (kW) and energy (kWh) apart in every line.
:::

## Practice

:::try Practice
Q: A 50 MW solar farm produced 52 GWh in a year. Find its load factor.
A: \(\dfrac{52\,000\,\mathrm{MWh}}{50 \times 8760} = 11.9\%\).
Q: In 2025 UK nuclear stations produced 35.9 TWh with a load factor of 64.0%. Estimate their capacity.
A: \(P = \dfrac{35.9\times10^6\,\mathrm{MWh}}{0.640 \times 8760} = 6400\,\mathrm{MW}\), about 6.4 GW.
Q: A tidal stream turbine has a 16 m rotor in water of density 1025 kg m⁻³ flowing at 2.5 m s⁻¹ with \(C_p = 0.40\). Find its power, and the power at half that speed.
A: \(P = 0.5 \times 1025 \times \pi \times 8^2 \times 2.5^3 \times 0.40 = 644\,\mathrm{kW}\). At 1.25 m s⁻¹ it is one eighth: 80.5 kW.
Q: A panel array of 30 m² and efficiency 20% receives 600 W m⁻². Find its output.
A: \(P = \eta G A = 0.20 \times 600 \times 30 = 3.6\,\mathrm{kW}\).
Q: A 100 MWh grid battery delivers 50 MW. Give its C-rate and how long it lasts from full.
A: \(50/100 = 0.5\,\mathrm{C}\), so 2 hours.
Q: A 13.5 kWh battery has a round-trip efficiency of 90%. How much energy must go in to get 13.5 kWh out, and how much is lost?
A: \(13.5/0.90 = 15.0\,\mathrm{kWh}\) in, so 1.5 kWh is lost.
Q: An electrolyser is 65% efficient and a hydrogen turbine 55%. How much electricity is needed to get 1.0 GWh back?
A: \(1.0/(0.65 \times 0.55) = 2.8\,\mathrm{GWh}\).
Q: A 2.0 MW plant costs £2.4 million to build, £60 000 a year to run, and produces 5000 MWh a year. Use a yearly charge of 9% of the building cost, with no fuel. Find the cost per MWh.
A: Yearly cost \(= 0.09 \times 2\,400\,000 + 60\,000 = £276\,000\), so \(276\,000/5000 = £55\) per MWh.
Q: 500 000 electric cars each need 12 kWh overnight. Find the average extra demand if charging is spread over 6 hours.
A: \(500\,000 \times 12 = 6.0\,\mathrm{GWh}\), so \(6.0/6 = 1.0\,\mathrm{GW}\).
Q: A steel part of 3.0 kg (carbon factor 1.55 kg CO₂e per kg) is replaced by plywood of 1.2 kg (0.681). Find the carbon saved in the material.
A: \(3.0 \times 1.55 - 1.2 \times 0.681 = 4.65 - 0.82 = 3.83\,\mathrm{kg\,CO_2e}\). Check the two parts really do the same job before claiming it.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by the load factor of a power station, and explain why a wind farm's load factor is usually well below 100%.
A: The energy actually generated in a period divided by the energy if it had run at its capacity all the time [B1]. The wind is often below the rated speed [B1], and turbines also stop for maintenance, very high winds or at the grid's request [B1].
Q: [5 marks] ★★ A wind turbine of rotor diameter 80 m has a power coefficient of 0.42. Calculate its output in a wind of 9.0 m s⁻¹ (\(\rho = 1.20\,\mathrm{kg\,m^{-3}}\)), and state the factor by which it changes if the wind falls to 6.0 m s⁻¹.
A: \(A = \pi \times 40^2 = 5027\,\mathrm{m^2}\) [B1]
\(P = 0.5 \times 1.20 \times 5027 \times 9.0^3 \times 0.42\) [M1] \(= 923\,\mathrm{kW}\) [A1]
Factor \((6/9)^3 = 0.296\) [M1] [A1], so about 274 kW
Q: [6 marks] ★★ A transmission line of resistance 8.0 Ω delivers 120 MW. Calculate the power lost at 132 kV and at 33 kV (treat it as d.c.), and explain the grid's choice.
H: Find the current from \(I = P/V\).
A: At 132 kV: \(I = 909\,\mathrm{A}\) [M1], loss \(= 909^2 \times 8.0 = 6.61\,\mathrm{MW}\) [A1]
At 33 kV: \(I = 3636\,\mathrm{A}\) [M1], loss \(= 106\,\mathrm{MW}\) [A1]
The loss goes as \(I^2\), so quartering the voltage gives sixteen times the loss [B1]; a high voltage with transformers at each end wastes far less [B1].
Q: [7 marks] ★★ A grid at 50 Hz has 150 GJ of rotational kinetic energy. (a) Find the initial rate of fall of frequency when 1.8 GW of generation is lost. (b) Find the time to fall 0.8 Hz with no response. (c) Explain three ways the operator can limit the fall.
H: Use \(\mathrm df/\mathrm dt = -\Delta P f/(2E_k)\).
A: (a) \(\dfrac{1.8\times10^9 \times 50}{2 \times 150\times10^9} = 0.30\,\mathrm{Hz\,s^{-1}}\) [M1] [A1]
(b) \(0.8/0.30 = 2.7\,\mathrm{s}\) [M1] [A1]
(c) Fast frequency response from batteries or standby plant [B1]; demand response or imports over interconnectors [B1]; more inertia, so the frequency falls more slowly [B1].
Q: [8 marks] ★★★ A town wants to store 250 MWh of surplus solar for the evening. Compare (a) lithium-ion batteries with round trip 88% and (b) pumped hydro with round trip 75% and a head of 200 m, generating efficiency 90%. For (a) find the energy that must be put in; for (b) find the input and the volume of water needed. (c) Suggest which to choose and why.
H: The store delivers 250 MWh; the input is larger.
H: For (b) use \(E = \eta\rho Vgh\).
A: (a) Input \(= 250/0.88 = 284\,\mathrm{MWh}\) [M1] [A1]
(b) Input \(= 250/0.75 = 333\,\mathrm{MWh}\) [M1] [A1]
\(V = \dfrac{250 \times 3.6\times10^9}{0.90 \times 1000 \times 9.81 \times 200}\) [M1] \(= 5.10\times10^5\,\mathrm{m^3}\) [A1]
(c) Batteries waste less and need no hills and reservoirs, so suit a town [B1]; pumped hydro lasts for decades and can be very large, but needs a suitable site and has a flooding and ecological cost [B1].
Q: [9 marks] ★★★ A heat pump with seasonal COP 2.8 replaces an oil boiler that is 85% efficient in a home needing 15 000 kWh of heat a year. Oil emits 0.27 kg CO₂e per kWh of fuel (given) and electricity 0.144. The heat pump's manufacture causes 1500 kg CO₂e more than a new boiler. (a) Find the yearly emissions of each. (b) Find the carbon payback time. (c) Comment on one assumption that would change the answer.
H: Fuel used is heat needed divided by efficiency; electricity used is heat needed divided by COP.
A: (a) Oil: \(15\,000/0.85 = 17\,647\,\mathrm{kWh}\) [M1], emissions \(4765\,\mathrm{kg}\) [A1]
Heat pump: \(15\,000/2.8 = 5357\,\mathrm{kWh}\) [M1], emissions \(771\,\mathrm{kg}\) [A1]
(b) Saving \(3993\,\mathrm{kg}\) a year [M1] [A1], payback \(1500/3993 = 0.38\) years, between four and five months [A1]
(c) The COP falls with hotter radiators and colder weather, raising emissions [B1]; or the grid factor changes year by year [B1].
Q: [6 marks] ★★ A manufacturer claims its new packaging "halves our carbon". The old box weighs 120 g (factor 1.0 kg CO₂e per kg) and travels in a lorry adding 30 g CO₂e per box. The new one is a 60 g plastic pouch (factor 3.0) adding 20 g per box in transport. Test the claim.
A: Old: \(0.120 \times 1.0 \times 1000 + 30 = 150\,\mathrm{g}\) [M1] [A1]
New: \(0.060 \times 3.0 \times 1000 + 20 = 200\,\mathrm{g}\) [M1] [A1]
The new pouch emits 33% **more**, not half [B1]; the claim may only count mass or transport, and ignores the higher factor of plastic [B1].
Q: [6 marks] ★★ A firm designs a cordless kettle in a new, recycled-plastic casing. (a) State what the WEEE Regulations and the RoHS Regulations ask of it. (b) Give one incentive or label that could affect its design or sales. (c) Explain the difference between up-cycling and recycling. (d) Give one limit of a recycled material.
A: (a) WEEE: the maker must register and help pay for collection and recycling, and mark the product with the crossed-out bin. [B1] RoHS: keep certain harmful substances such as lead and mercury within tiny set limits. [B1]
(b) Any one: an energy label; a tax on packaging with less than 30% recycled plastic; a grant for an efficient product. [B1]
(c) Up-cycling makes something of higher value without breaking the item down [B1]; recycling turns it back into material to make new things. [B1]
(d) Its supply or quality can vary, or it can be contaminated. [B1]
:::

:::try Stretch for A*
Q: [8 marks] ★★★ A remote island needs a constant 400 kW. It builds wind turbines and a battery. Over a windy day the wind gives 900 kW for 14 hours and 0 kW for 10 hours. The battery's round trip is 85%, split equally (square root each way). (a) Is the day's wind energy enough? (b) Find the usable energy the battery must hold to cover the calm hours. (c) Find the minimum charging power needed and say whether the surplus can supply it.
H: The efficiency each way is \(\sqrt{0.85}\).
H: The battery must deliver 400 kW for 10 hours.
A: (a) Wind \(= 900 \times 14 = 12\,600\,\mathrm{kWh}\); demand \(= 400 \times 24 = 9600\,\mathrm{kWh}\) [M1] [A1]
(b) Deliver \(400 \times 10 = 4000\,\mathrm{kWh}\), so usable stored energy \(= 4000/\sqrt{0.85} = 4339\,\mathrm{kWh}\) [M1] [A1]
Input needed \(= 4000/0.85 = 4706\,\mathrm{kWh}\) [A1]
(c) Over 14 hours, at least \(4706/14 = 336\,\mathrm{kW}\) [M1] [A1]; the surplus is \(900 - 400 = 500\,\mathrm{kW}\), so yes, with some wind left over for losses, or for turning the turbines down (**curtailment**) [B1].
Q: [8 marks] ★★★ The Betz proof used an ideal disc. A real rotor of radius 40 m has \(C_p = 0.48\) at its best tip speed ratio \(\lambda = \omega R/v = 7.0\). (a) Find the rotational speed in rev/min in a wind of 10 m s⁻¹ and in 6 m s⁻¹. (b) Find the torque at 10 m s⁻¹ (\(\rho = 1.20\)). (c) Explain why modern turbines vary their speed.
H: \(\omega = \lambda v/R\), and \(P = T\omega\).
A: (a) \(\omega = 7.0 \times 10/40 = 1.75\,\mathrm{rad\,s^{-1}}\) [M1], 16.7 rev/min [A1]; at 6 m s⁻¹, 1.05 rad s⁻¹ or 10.0 rev/min [A1]
(b) \(P = 0.5 \times 1.20 \times \pi \times 40^2 \times 10^3 \times 0.48 = 1.45\,\mathrm{MW}\) [M1] [A1]
\(T = P/\omega = 827\,\mathrm{kN\,m}\) [M1] [A1]
(c) To keep \(\lambda\) at its best value, and so \(C_p\) high, the rotor must turn faster in faster wind [B1].
:::

## Quick quiz

:::quiz
? A wind farm has 200 MW capacity and a load factor of 35%. Its average output is
+ 70 MW
- 200 MW
- 35 MW
- 571 MW
> Average power is capacity times load factor.
? If the wind speed rises from 5 to 10 m/s, the power available in the wind becomes
- twice as large
- four times as large
+ eight times as large
- ten times as large
> Power is proportional to \(v^3\).
? Which statement about low-carbon electricity is correct?
- solar panels cause no emissions over their life
+ nuclear power has small but not zero life-cycle emissions
- wind power emits more over its life than gas
- hydro is always better than every other source
> Every source needs materials; the IPCC medians for nuclear and wind are about 12 g/kWh, against 490 for gas.
? A grid's frequency falls below 50 Hz. This shows that
- generation exceeds demand
+ demand exceeds generation
- the voltage is too high
- the cables are too hot
> Spinning machines slow as their kinetic energy makes up the shortfall.
? Why is electricity transmitted at high voltage?
- to make the frequency more stable
- to increase the power each home can draw
+ to reduce the current and so the heating loss
- to store energy in the cables
> Loss is \(I^2R\) and \(I = P/V\).
? A battery delivers 2 MW from a 8 MWh capacity. Its C-rate and running time are
- 4C, 15 minutes
+ 0.25C, 4 hours
- 2C, 30 minutes
- 0.5C, 2 hours
> C-rate is 2/8 = 0.25 per hour, so it lasts 4 hours.
? Under the waste hierarchy, which comes first?
- recycling the material
- burning it for electricity
+ preventing the waste in the first place
- preparing items for reuse
> Prevention avoids every later impact.
? In a life-cycle assessment, the functional unit is
- the factory that makes the product
- the energy used in one year
+ the job being delivered, stated as a quantity
- the heaviest part of the product
> Alternatives must be compared for the same service.
:::

:::checklist What you can now do
- [ ] I can convert between power, energy and capacity, and use load factor.
- [ ] I can compare ways of generating electricity by output, reliability, land, cost drivers and carbon.
- [ ] I can calculate wind, water and solar power with \(\tfrac12\rho Av^3C_p\), \(\eta\rho g\dot VH\) and \(\eta GA\).
- [ ] I can explain how a grid keeps balance, and size pumped hydro, battery, hydrogen or heat storage.
- [ ] I can do a simple life-cycle assessment and an embodied-carbon calculation.
- [ ] I can apply the circular economy, design for disassembly and the waste hierarchy to a product.
- [ ] I can compare up-cycling with recycling, weigh eco-materials, and name the WEEE and RoHS rules, energy labels, grants and taxes that shape products.
- [ ] I can judge a claim about sustainability with numbers.
:::

## Limits of the model

The one-day grid model used a single demand curve, a chosen wind and solar day, no network limits, no imports and a simple storage rule. Real planning studies many years of weather, the capacity of each line, prices and the chance of several failures at once. Carbon factors change yearly, and a full LCA tracks many impacts besides carbon. A first-year course adds power-flow analysis, discounting of future costs and formal LCA standards.

:::recap
- Power is a rate (W); energy is what accumulates (Wh, J). \(E = P_\text{cap} \times\) load factor \(\times t\).
- UK 2025: 293.6 TWh of electricity; gas 31.8%, wind 29.5%; renewables 52.1%, low carbon 64.3%.
- Wind: \(\tfrac12\rho Av^3C_p\), Betz limit 16/27. Water: \(\eta\rho g\dot VH\). Sun: \(\eta GA\).
- Compare sources on output, control, land, cost drivers and life-cycle carbon: none is zero.
- High voltage cuts \(I^2R\) loss. Generation must match demand; frequency falls when demand wins.
- \(\mathrm df/\mathrm dt = -\Delta Pf/(2E_k)\): less inertia means faster response is needed.
- Storage: energy, power, C-rate and round trip; pumped hydro, batteries, hydrogen, heat.
- Embodied and operational carbon; carbon payback; LCA with a functional unit.
- Waste hierarchy: prevent, reuse, recycle, recover, dispose. Design for disassembly.
- Up-cycling adds value without breaking down; recycling returns to material. Eco-materials have limits. WEEE, RoHS, energy labels, grants and taxes steer design.
- Judge claims: quantity, baseline, boundary, assumptions, calculation.
:::

:::links Learn more online
- explore: [Great Britain's grid, live](https://grid.iamkate.com/) · Kate Morley · what is generating right now, and over past years
- read: [Digest of UK Energy Statistics](https://www.gov.uk/government/collections/digest-of-uk-energy-statistics-dukes) · UK government · the official figures
- read: [Sustainable Energy without the Hot Air](https://www.withouthotair.com/) · David MacKay · free book that puts numbers on every option
- explore: [Our World in Data: energy](https://ourworldindata.org/energy) · charts of energy and electricity across the world
- read: [Circular economy introduction](https://www.ellenmacarthurfoundation.org/topics/circular-economy-introduction/overview) · Ellen MacArthur Foundation
- practise: [I Want to Study Engineering](https://i-want-to-study-engineering.org/) · problem sets for applicants
Links checked 23 December 2026.
:::

Next: [Circuit analysis](#eng.electrical)

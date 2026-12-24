@chapter eng.units
@title Units, dimensions and estimation
@level as
@paper First-year degree: every module · ESAT Mathematics 1 and Physics · BTEC Unit 1
@time 5–6 hours
@summary Convert any unit without guessing, check a formula before you trust it, estimate the answer before you calculate it, and see why big things are weaker than small ones.

:::why
A spacecraft was lost because one program used one unit and another program expected a different one. Units are the part of a calculation that catches mistakes, and engineers who use them well catch those mistakes early. This chapter also gives you two tools that work when you have no formula at all: dimensions and estimation.
:::

## Before you start

You need the SI units and uncertainty ideas from [Physical quantities, units and uncertainty](#phys.units) and the index laws from [Indices, surds and standard form](#math.f.powers). One section mentions the [normal distribution](#math.s1.normal), but you can read it without that chapter.

:::try Warm-up
Q: (#phys.units) Write 2.5 km in metres.
A: \(2500\,\mathrm m\).
Q: (#math.f.powers) Work out \((3 \times 10^4) \times (2 \times 10^{-6})\).
A: \(6 \times 10^{-2}\).
Q: (#phys.units) Write the newton in terms of kilograms, metres and seconds.
A: \(\mathrm{kg\,m\,s^{-2}}\), from \(F = ma\).
:::

## The SI and what it is built from

Every measurement is a number times a **unit**. "The beam is 6" means nothing. "The beam is 6 m long" means something, and "6 mm" means something very different.

:::def SI base unit
One of the seven units from which all other SI units are built: metre (m), kilogram (kg), second (s), ampere (A), kelvin (K), mole (mol) and candela (cd).
:::

:::def Derived unit
A unit made by multiplying or dividing base units, such as \(\mathrm{m\,s^{-1}}\) for speed, or the newton for force.
:::

Engineers use a handful of derived units with their own names all day. Learn what each one is made of.

| Quantity | Unit | Symbol | In base units |
|---|---|---|---|
| force | newton | N | kg m s⁻² |
| stress, pressure | pascal | Pa = N m⁻² | kg m⁻¹ s⁻² |
| energy, work | joule | J = N m | kg m² s⁻² |
| power | watt | W = J s⁻¹ | kg m² s⁻³ |
| charge | coulomb | C = A s | A s |
| voltage | volt | V = J C⁻¹ | kg m² s⁻³ A⁻¹ |
| resistance | ohm | Ω = V A⁻¹ | kg m² s⁻³ A⁻² |
| frequency | hertz | Hz | s⁻¹ |

A torque (a turning effect) has units N m. It looks like a joule, but it is not energy, so engineers always write it as N m, never as J.

## Prefixes and engineering notation

Engineering numbers run from \(0.000\,000\,1\,\mathrm F\) in a capacitor to \(210\,000\,000\,000\,\mathrm{Pa}\) for the stiffness of steel. Prefixes make them readable.

| Prefix | Symbol | Factor |
|---|---|---|
| tera | T | \(10^{12}\) |
| giga | G | \(10^9\) |
| mega | M | \(10^6\) |
| kilo | k | \(10^3\) |
| milli | m | \(10^{-3}\) |
| micro | μ | \(10^{-6}\) |
| nano | n | \(10^{-9}\) |
| pico | p | \(10^{-12}\) |

The prefixes centi (\(10^{-2}\)) and deci (\(10^{-1}\)) exist, and you will see cm⁴ in steel tables, but they do not fit the pattern of thousands.

:::def Engineering notation
A number written as a value from 1 up to 1000 times a power of ten that is a multiple of 3, such as \(47 \times 10^{-6}\). The power of ten can then be replaced by a prefix: \(47\,\mu\mathrm F\).
:::

This differs from standard form, where the value is between 1 and 10. \(4.7 \times 10^{-5}\) is standard form; \(47 \times 10^{-6}\) is engineering notation. Calculators have an "ENG" key that does the change for you.

:::eg Write each value in engineering notation with a suitable prefix: \(0.000\,047\,\mathrm F\), \(210\,000\,000\,000\,\mathrm{Pa}\) and \(3\,300\,\Omega\).
Move the decimal point in steps of three places until the value lies between 1 and 1000.

\(0.000\,047\,\mathrm F = 47 \times 10^{-6}\,\mathrm F = 47\,\mu\mathrm F\) [B1]
\(210 \times 10^9\,\mathrm{Pa} = 210\,\mathrm{GPa}\) [B1]
\(3.3 \times 10^3\,\Omega = 3.3\,\mathrm k\Omega\) [B1]

**Check.** Prefix and number together must still equal the original: \(47 \times 0.000\,001 = 0.000\,047\).
:::

:::warn Capital and small letters matter
\(\mathrm{mN}\) is a millinewton, \(\mathrm{MN}\) is a meganewton: a factor of \(10^9\). \(\mathrm K\) is kelvin, \(\mathrm k\) is kilo. \(\mathrm{m}\) on its own is metre; in front of a unit it means milli. Write a space or a dot between units: \(\mathrm{m\,s}\) is metre second, \(\mathrm{ms}\) is millisecond.
:::

## Converting units

A conversion does not change the quantity. It changes only how you write it. So a conversion is a multiplication by **1**, written as a fraction whose top and bottom are equal.

:::key The method
1. Write the value with its unit.
2. Multiply by a fraction equal to 1, such as \(\dfrac{1000\,\mathrm m}{1\,\mathrm{km}}\), arranged so the old unit cancels.
3. Repeat for every unit that must change.
4. Check the size: a smaller unit must give a bigger number.
:::

:::eg Convert 90 km/h into \(\mathrm{m\,s^{-1}}\).
\[90\,\frac{\mathrm{km}}{\mathrm h} \times \frac{1000\,\mathrm m}{1\,\mathrm{km}} \times \frac{1\,\mathrm h}{3600\,\mathrm s} = 25\,\mathrm{m\,s^{-1}}\] [M1] [A1]

**Check.** Divide km/h by 3.6 to get m/s. A speed of 25 m/s for a car on a fast road is sensible.
:::

### Areas and volumes: the factor is squared or cubed

This is the single most expensive slip in engineering calculations. One metre is \(10^3\) mm. So one square metre is \((10^3)^2 = 10^6\,\mathrm{mm^2}\), and one cubic metre is \(10^9\,\mathrm{mm^3}\).

:::formula Conversions that engineers use daily
\[\begin{aligned}
1\,\mathrm{mm^2} &= 10^{-6}\,\mathrm{m^2} & 1\,\mathrm{mm^4} &= 10^{-12}\,\mathrm{m^4} \\
1\,\mathrm L &= 10^{-3}\,\mathrm{m^3} & 1\,\mathrm{MPa} &= 1\,\mathrm{N\,mm^{-2}} \\
1\,\mathrm{bar} &= 10^5\,\mathrm{Pa} & 1\,\mathrm{kWh} &= 3.6\,\mathrm{MJ} \\
1\,\mathrm{rev\,min^{-1}} &= \tfrac{2\pi}{60}\,\mathrm{rad\,s^{-1}} & 1\,\mathrm{t} &= 1000\,\mathrm{kg}
\end{aligned}\]
\(\mathrm L\) is litre, \(\mathrm t\) is tonne and \(\mathrm{rev}\) is revolution. A radian (rad) is the SI unit of angle: \(2\pi\) radians make one turn.
:::

The line \(1\,\mathrm{MPa} = 1\,\mathrm{N\,mm^{-2}}\) is the engineer's shortcut: stress in MPa comes straight from force in newtons divided by area in square millimetres.

:::warn Square the factor, cube the factor
\(50\,\mathrm{mm^2}\) is **not** \(0.050\,\mathrm{m^2}\). It is \(50 \times (10^{-3}\,\mathrm m)^2 = 50 \times 10^{-6}\,\mathrm{m^2}\). Write the bracket with its power and you will not miss it.
:::

The converter below lets you test yourself. Guess a conversion first, then check it: choose Volume and try 250 cm³ in m³, then choose Length and try 250 cm in m.

:::html
<div class="widget" data-w="units"></div>
:::

You should have found \(2.5 \times 10^{-4}\,\mathrm{m^3}\) and 2.5 m. From centimetres to metres the decimal point moves two places for a length and six for a volume, three times as far. For an area it moves four places, twice as far.

:::eg A steel section table gives a second moment of area \(I = 4500\,\mathrm{cm^4}\). Express it in \(\mathrm{mm^4}\) and in \(\mathrm{m^4}\).
(\(I\) measures how a cross-section is spread away from its middle; you meet it in [Bending stress and deflection](#eng.bending).)

One centimetre is 10 mm, so \(1\,\mathrm{cm^4} = 10^4\,\mathrm{mm^4}\).
\(I = 4500 \times 10^4 = 4.5 \times 10^7\,\mathrm{mm^4}\) [M1] [A1]

One metre is \(10^3\) mm, so \(1\,\mathrm{mm^4} = 10^{-12}\,\mathrm{m^4}\).
\(I = 4.5 \times 10^7 \times 10^{-12} = 4.5 \times 10^{-5}\,\mathrm{m^4}\) [M1] [A1]

**Check.** A number in \(\mathrm{m^4}\) for a section you could carry must be tiny. It is.
:::

### Pressure: gauge and absolute

A tyre gauge reads zero when the tyre is flat, even though air at atmospheric pressure still fills it.

:::def Gauge pressure and absolute pressure
**Gauge pressure** is measured above the surrounding atmosphere. **Absolute pressure** is measured above a perfect vacuum. Absolute = gauge + atmospheric (about 101 kPa).
:::

:::eg A car tyre reads 2.4 bar on a gauge. Give the pressure in kPa and \(\mathrm{N\,mm^{-2}}\), and find the absolute pressure.
\(2.4\,\mathrm{bar} = 2.4 \times 10^5\,\mathrm{Pa} = 240\,\mathrm{kPa}\) [B1]
\(240\,\mathrm{kPa} = 0.240\,\mathrm{MPa} = 0.240\,\mathrm{N\,mm^{-2}}\) [B1]

Absolute pressure \(= 240 + 101 = 341\,\mathrm{kPa}\) [M1] [A1]

**Check.** \(0.240\,\mathrm{N\,mm^{-2}}\) over a contact patch of \(20\,000\,\mathrm{mm^2}\) holds \(4800\,\mathrm N\), about the load on one wheel of a car. The tyre numbers hang together.

Gas laws need **absolute** pressure. The stress in a tyre wall depends on the **gauge** pressure, because the atmosphere pushes back from outside.
:::

### Speeds of rotation

Machines are quoted in revolutions per minute. Calculations need radians per second.

:::eg An engine turns at 3000 rev/min with a torque of 150 N m. Find its power output. Power is torque times angular speed, \(P = T\omega\).
**Convert first, in the open:**
\[\omega = 3000 \times \frac{2\pi}{60} = 314\,\mathrm{rad\,s^{-1}}\] [M1] [A1]

**Power:** \(P = 150 \times 314.2 = 47\,100\,\mathrm W = 47.1\,\mathrm{kW}\) [M1] [A1]

**Check.** A small car engine gives a few tens of kilowatts at this speed. Using 3000 directly as \(\omega\) would give 450 kW, ten times too big: a racing engine. The size tells you something is wrong.
:::

:::warn Three unit traps
- A kilogram is a mass, not a force. A 70 kg person weighs \(70 \times 9.81 = 687\,\mathrm N\).
- A kilowatt-hour is an **energy**, not a power: a 1 kW heater running for 1 hour uses 1 kWh.
- kW h⁻¹ is neither: kWh means kilowatt **times** hour.
:::

### Energy and money

Electricity is sold by the kilowatt-hour, so engineers move between joules and kWh whenever a running cost matters. Power in kilowatts times time in hours gives kWh directly, with no factor of 3.6.

:::eg A workshop air compressor draws 2.2 kW and runs for a total of 5.0 hours a day, 22 days a month. Find the energy used each month in kWh and in MJ. At a price of 25p per kWh (the price is given for this question), find the monthly cost.
**Energy** \(E = P t = 2.2 \times 5.0 \times 22 = 242\,\mathrm{kWh}\) [M1] [A1]

**In joules:** \(242 \times 3.6 = 871\,\mathrm{MJ}\) [B1]

**Cost** \(= 242 \times 0.25 = £60.50\) [B1]

**Check.** 2.2 kW for 110 hours is about \(2 \times 100 = 200\) kWh, so 242 kWh is right. **Decide:** if the compressor runs because of leaks, mending them pays back quickly.
:::

### Consistent sets of units

A formula gives the right answer only if its units fit together. Two sets are safe:

| Quantity | SI set | Machine-design set |
|---|---|---|
| length | m | mm |
| force | N | N |
| stress, \(E\) | Pa | MPa = N mm⁻² |
| moment | N m | N mm |
| distributed load | N m⁻¹ | N mm⁻¹ |
| mass | kg | tonne (t) |
| density | kg m⁻³ | t mm⁻³ |

The strange entry is mass. In the machine set, \(F = ma\) must give newtons from millimetres per second squared, so \(1\,\mathrm N = 1\,\mathrm t \times 1\,\mathrm{mm\,s^{-2}}\). Computer-aided design and stress-analysis programs often work this way, and a density typed as 7850 instead of \(7.85 \times 10^{-9}\) makes a part \(10^{12}\) times too heavy.

Two more conversions come up in every structures calculation: \(1\,\mathrm{kN\,m} = 10^6\,\mathrm{N\,mm}\), and \(1\,\mathrm{kN\,m^{-1}} = 1\,\mathrm{N\,mm^{-1}}\).

:::eg A beam carries a distributed load of 2.4 kN m⁻¹ and has a greatest bending moment of 4.8 kN m. Give both in the machine-design set.
\(2.4\,\mathrm{kN\,m^{-1}} = \dfrac{2400\,\mathrm N}{1000\,\mathrm{mm}} = 2.4\,\mathrm{N\,mm^{-1}}\) [M1] [A1]

\(4.8\,\mathrm{kN\,m} = 4800\,\mathrm N \times 1000\,\mathrm{mm} = 4.8 \times 10^6\,\mathrm{N\,mm}\) [M1] [A1]

**Check.** The load number is unchanged because kN and m are both 1000 times bigger than N and mm, so the factors cancel. In the moment they multiply.
:::

:::story The Mars Climate Orbiter
NASA launched the Mars Climate Orbiter in December 1998 and lost it on 23 September 1999 as it arrived at Mars. One team's software reported the impulse of the small thrusters in pound-force seconds. The navigation software expected newton seconds. One pound-force is about 4.45 newtons, so each thruster firing had a much larger effect than the navigators believed. The spacecraft came about 170 km closer to the planet than planned and was lost, probably torn apart in the atmosphere. No single person made a large mistake: nobody had checked that the two pieces of software meant the same units.
:::

## Dimensions: the kind of quantity

A speed can be in m/s, km/h or knots. All of them are a length divided by a time. That "kind" is the **dimension**.

:::def Dimension
The physical nature of a quantity written as a product of powers of the base dimensions: mass M, length L, time T, temperature Θ and electric current I. A quantity in square brackets means "the dimensions of", so \([v] = \mathrm{L\,T^{-1}}\).
:::

| Quantity | Dimensions |
|---|---|
| velocity | L T⁻¹ |
| acceleration | L T⁻² |
| force | M L T⁻² |
| energy, torque | M L² T⁻² |
| power | M L² T⁻³ |
| pressure, stress, Young modulus | M L⁻¹ T⁻² |
| density | M L⁻³ |
| dynamic viscosity (how sticky a fluid is) | M L⁻¹ T⁻¹ |
| angle, strain, any ratio of like quantities | none (dimensionless) |

:::def Dimensionally homogeneous
An equation whose terms all have the same dimensions on both sides. A correct physical equation is always homogeneous.
:::

:::key Two rules for checking any formula
1. You may only add, subtract or equate quantities with the **same** dimensions.
2. Whatever goes inside \(\sin\), \(\cos\), \(\exp\) or \(\ln\) must be **dimensionless**.
:::

:::eg A student remembers the deflection of a cantilever with an end load as \(\delta = \dfrac{PL^2}{3EI}\). Check it with dimensions. \(P\) is a force, \(L\) a length, \(E\) the Young modulus and \(I\) has units \(\mathrm{m^4}\).
**Write the dimensions of each factor.**
\[\left[\frac{PL^2}{EI}\right] = \frac{\mathrm{M\,L\,T^{-2}} \times \mathrm L^2}{\mathrm{M\,L^{-1}\,T^{-2}} \times \mathrm L^4}\] [M1]
\[= \frac{\mathrm{M\,L^3\,T^{-2}}}{\mathrm{M\,L^3\,T^{-2}}} = 1\] [A1]

The right side has **no** dimensions, but a deflection is a length. So the formula is wrong. [B1]

**Fix.** One more power of \(L\) is needed: \(\delta = \dfrac{PL^3}{3EI}\). The check found the error but could not have found the number 3. [B1]
:::

:::warn Homogeneous does not mean correct
\(v^2 = u^2 + as\) passes the dimension check, but the true equation is \(v^2 = u^2 + 2as\). Dimensions catch wrong powers and missing quantities. They cannot see pure numbers.
:::

### Finding the form of a law

You can also run the check backwards. If you know which quantities matter, there is often only one way to combine them that gives the right dimensions. This is **dimensional analysis**.

:::steps
1. List the quantities the answer could depend on.
2. Write the unknown as a constant times each raised to an unknown power.
3. Write the dimensions of both sides.
4. Match the powers of M, L and T and solve.
:::

:::eg The period \(t_p\) of a swinging pendulum might depend on its length \(l\), the gravitational field strength \(g\) and the mass \(m\) of the bob. Find the form of the law.
**Guess** \(t_p = C\,l^a g^b m^c\), with \(C\) a pure number. [B1]

**Dimensions:** \(\mathrm T = \mathrm L^a (\mathrm{L\,T^{-2}})^b \mathrm M^c\) [M1]

**Match powers.** M: \(0 = c\). T: \(1 = -2b\). L: \(0 = a + b\). [M1]
So \(c = 0\), \(b = -\tfrac12\) and \(a = \tfrac12\):
\[t_p = C\sqrt{\frac lg}\] [A1]

**Read it.** The mass does not appear: a heavy bob swings at the same rate as a light one. A longer pendulum is slower, and by the square root: four times the length gives twice the period. Theory, or one experiment, gives \(C = 2\pi\).
:::

:::eg The drag force \(F\) on a moving car depends on the air density \(\rho\), the speed \(v\) and the frontal area \(A\). Use dimensions to find the form of the law.
Let \(F = C\,\rho^a v^b A^c\).
\[\mathrm{M\,L\,T^{-2}} = (\mathrm{M\,L^{-3}})^a (\mathrm{L\,T^{-1}})^b (\mathrm L^2)^c\] [M1]

M: \(a = 1\). T: \(-2 = -b\), so \(b = 2\). L: \(1 = -3a + b + 2c\), so \(c = 1\). [M1] [A1]

\[F = C\rho v^2 A\] [A1]

**Decide what it means.** Doubling the speed multiplies the drag by four. The power needed to overcome it is \(Fv\), which goes as \(v^3\): twice the speed needs eight times the power. This is why a small drop in motorway speed saves a lot of fuel. Fluid engineers write it as \(F = \tfrac12 C_D \rho v^2 A\), where \(C_D\) is the **drag coefficient**, found by experiment: see [Fluids](#eng.fluids).
:::

## Dimensionless groups and model testing

Divide a length by a length and you get a pure number. Strain (extension over length), slenderness (length over width), efficiency and a safety factor are all like this.

:::def Dimensionless group
A combination of quantities whose dimensions cancel, so its value is a pure number that does not depend on the units used.
:::

Engineers cannot always test the real thing. A dam, a ship or a skyscraper is tested as a small model in a tank or a wind tunnel. The results carry over only if the important dimensionless groups are the **same** in the model and the real thing. That is called **similarity**.

For flow around a body, the key group is the **Reynolds number**, \(Re = \dfrac{\rho v L}{\mu}\), where \(L\) is a length of the body and \(\mu\) the viscosity. It compares how much the fluid's momentum matters with how much its stickiness matters. You can check that \([\rho vL] = [\mu]\), so \(Re\) has no dimensions.

:::eg A car that travels at 30 m/s on the road is tested as a one-fifth-scale model. Find the test speed needed to match the Reynolds number (a) in air and (b) in water. Use air \(\rho = 1.20\,\mathrm{kg\,m^{-3}}\), \(\mu = 1.8 \times 10^{-5}\,\mathrm{Pa\,s}\); water \(\rho = 1000\,\mathrm{kg\,m^{-3}}\), \(\mu = 1.00 \times 10^{-3}\,\mathrm{Pa\,s}\).
**Match** \(\dfrac{\rho_m v_m L_m}{\mu_m} = \dfrac{\rho vL}{\mu}\), with \(L_m = L/5\). [M1]

**(a) In air** the fluid is the same, so \(v_m = 5v = 150\,\mathrm{m\,s^{-1}}\) [A1]

**(b) In water:**
\[v_m = 5 \times 30 \times \frac{1.20}{1000} \times \frac{1.00 \times 10^{-3}}{1.8 \times 10^{-5}}\] [M1]
\(v_m = 10\,\mathrm{m\,s^{-1}}\) [A1]

**Decide.** 150 m/s is nearly half the speed of sound, where air starts to squash noticeably and the flow changes character. A water tank at 10 m/s, or a pressurised or larger tunnel, avoids that.
:::

## Sensible figures and honest uncertainty

A calculator shows ten digits. Your data does not support them.

:::key Rounding rules
- Keep all digits in the working. Round **once**, at the end.
- Give an answer to no more significant figures than the least precise input, usually 3 in this course.
- Quote an uncertainty to 1 significant figure (sometimes 2), and match the decimal places of the value: \(153 \pm 3\), not \(152.8 \pm 2.8\).
:::

:::key Combining uncertainties
- **Adding or subtracting** quantities: add the **absolute** uncertainties.
- **Multiplying or dividing:** add the **percentage** uncertainties.
- **A power** \(x^n\): multiply the percentage uncertainty by \(n\).

This gives a worst case. Random errors that are independent partly cancel; [Engineering drawings and tolerances](#eng.drawings) shows the root-sum-square method for that, and it rests on the [normal distribution](#math.s1.normal).
:::

:::eg A tension test uses a round bar of diameter \(10.00 \pm 0.05\,\mathrm{mm}\) under a load of \(12.0 \pm 0.1\,\mathrm{kN}\). Find the stress \(\sigma = F/A\) with its uncertainty.
**Area:** \(A = \dfrac{\pi d^2}{4} = 78.54\,\mathrm{mm^2}\)

**Stress:** \(\sigma = \dfrac{12\,000}{78.54} = 152.8\,\mathrm{MPa}\) [M1] [A1]

**Percentage uncertainties.** Load: \(\dfrac{0.1}{12.0} = 0.83\%\). Diameter: \(\dfrac{0.05}{10.00} = 0.50\%\), doubled for \(d^2\): 1.0%. [M1]
Total: \(0.83 + 1.0 = 1.83\%\) [A1]

**Absolute:** \(1.83\%\) of 152.8 is 2.8 MPa, so \(\sigma = 153 \pm 3\,\mathrm{MPa}\) [A1]

**Decide.** The diameter contributes more than the load. To do better, measure the diameter with a finer instrument, such as a micrometer.
:::

## Estimation: Fermi problems

The physicist Enrico Fermi was known for estimating things with very little information. Engineers do it before every calculation, because an estimate tells you what answer to expect.

:::def Fermi estimate
A rough calculation of a quantity from a few sensible guesses, each to about one significant figure, giving an answer correct to within a small factor.
:::

:::steps
1. **Break** the quantity into factors you can judge.
2. **Estimate** each to 1 significant figure, and write the assumption down.
3. **Combine** them.
4. **Give a range**: redo it with low and high guesses.
5. **Compare** with something you know.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="Tree diagram for the mass of air in a classroom. Mass of air, about 200 kilograms, equals volume times density. Volume, about 170 cubic metres, equals length 8 metres times width 7 metres times height 3 metres. Density of air is 1.2 kilograms per cubic metre."><rect class="f1 s-ink sw1" x="100" y="8" width="140" height="42" rx="4"/><text class="tl" x="170" y="25" text-anchor="middle">mass of air</text><text class="tl tb" x="170" y="42" text-anchor="middle">≈ 200 kg</text><rect class="f1 s-ink sw1" x="43" y="94" width="130" height="42" rx="4"/><text class="tl" x="108" y="111" text-anchor="middle">volume</text><text class="tl tb" x="108" y="128" text-anchor="middle">≈ 170 m³</text><rect class="f1 s-ink sw1" x="208" y="94" width="120" height="42" rx="4"/><text class="tl" x="268" y="111" text-anchor="middle">density of air</text><text class="tl tb" x="268" y="128" text-anchor="middle">1.2 kg m⁻³</text><rect class="f1 s-ink sw1" x="10" y="180" width="68" height="42" rx="4"/><text class="tl" x="44" y="197" text-anchor="middle">length</text><text class="tl tb" x="44" y="214" text-anchor="middle">8 m</text><rect class="f1 s-ink sw1" x="92" y="180" width="68" height="42" rx="4"/><text class="tl" x="126" y="197" text-anchor="middle">width</text><text class="tl tb" x="126" y="214" text-anchor="middle">7 m</text><rect class="f1 s-ink sw1" x="174" y="180" width="68" height="42" rx="4"/><text class="tl" x="208" y="197" text-anchor="middle">height</text><text class="tl tb" x="208" y="214" text-anchor="middle">3 m</text><path class="ln thin" d="M170 50L170 72"/><path class="ln thin" d="M108 72L268 72"/><path class="ln thin" d="M108 72L108 94"/><path class="ln thin" d="M268 72L268 94"/><path class="ln thin" d="M108 136L108 158"/><path class="ln thin" d="M44 158L208 158"/><path class="ln thin" d="M44 158L44 180"/><path class="ln thin" d="M126 158L126 180"/><path class="ln thin" d="M208 158L208 180"/></svg><figcaption>An estimate drawn as a tree: the mass of air in a classroom splits into numbers you can judge by eye.</figcaption></figure>
:::

The air in an ordinary classroom has about the mass of three adults. Most people guess far less.

These numbers are worth knowing by heart. Each is a round figure for estimating.

| Thing | Rough value |
|---|---|
| weight of an adult | 700 N |
| mass of a small car | 1.5 t |
| design floor load in a building | a few kN m⁻² |
| power of an electric kettle | 2 to 3 kW |
| steady power a fit person can give on a bike | about 100 to 200 W |
| density of water; of steel | 1000 kg m⁻³; 7850 kg m⁻³ |
| density of air | 1.2 kg m⁻³ |
| atmospheric pressure | 100 kPa |
| bright sunshine on a surface facing the sun | about 1 kW m⁻² |

:::eg A balcony is 3.0 m long and 1.2 m deep. It was designed for a load of 3 kN m⁻². Is it safe when crowded with people? (A design decision.)
**Area:** \(3.0 \times 1.2 = 3.6\,\mathrm{m^2}\) [B1]

**Assume** a crowd stands at about 4 people per square metre, each weighing 700 N.
\[\text{load per area} = 4 \times 700 = 2800\,\mathrm{N\,m^{-2}} = 2.8\,\mathrm{kN\,m^{-2}}\] [M1] [A1]

**Range.** Squeezed at 6 people per square metre the load is \(4.2\,\mathrm{kN\,m^{-2}}\) [B1]

**Decide.** An ordinary crowd is just inside the design load. A tightly packed one would overload it by about 40%. Do not rely on the estimate alone: the balcony's structure must be checked, and access may need limiting. [B1]
:::

:::eg Estimate the energy needed to warm a 25 m by 10 m swimming pool, 1.5 m deep, by 5 °C, and how long a 100 kW heater would take. Water has \(c = 4180\,\mathrm{J\,kg^{-1}\,K^{-1}}\).
**Volume** \(= 25 \times 10 \times 1.5 = 375\,\mathrm{m^3}\), a mass of \(375\,000\,\mathrm{kg}\) [B1]

**Energy** \(Q = mc\,\Delta\theta = 375\,000 \times 4180 \times 5 = 7.8 \times 10^9\,\mathrm J\) [M1] [A1]
That is \(7.8\,\mathrm{GJ}\), or about 2200 kWh.

**Time** \(= \dfrac{7.84 \times 10^9}{100 \times 10^3} = 78\,400\,\mathrm s \approx 22\,\mathrm h\) [M1] [A1]

**Compare.** A day with a 100 kW heater is believable for a small public pool. A real pool loses heat from its surface all the time, so it takes longer: the estimate is a lower limit.
:::

:::eg Estimate the power a cyclist needs to overcome air drag at a steady 10 m/s on a flat road. Use \(F = \tfrac12 C_D \rho v^2 A\) with \(C_D A \approx 0.35\,\mathrm{m^2}\) (given for a rider on a road bike) and \(\rho = 1.2\,\mathrm{kg\,m^{-3}}\).
**Force:** \(F = \tfrac12 \times 0.35 \times 1.2 \times 10^2 = 21\,\mathrm N\) [M1] [A1]

**Power:** \(P = Fv = 21 \times 10 = 210\,\mathrm W\) [M1] [A1]

**Compare.** A fit person can keep up 100 to 200 W or a little more, so 10 m/s (36 km/h) is hard but possible. **Scale it:** at 15 m/s the drag force is \(2.25\) times as large and the power \(1.5^3 = 3.4\) times, about 710 W, which only a trained racer can hold for more than a moment. **Decide:** to go faster, reducing \(C_D A\) (crouching) helps more than a little extra muscle.
:::

## Scaling: why size changes everything

Make everything about an object twice as long, wide and deep, using the same material. What happens to its strength? To its weight?

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Three cubes drawn to scale with sides 1, 2 and 3 units. Surface areas 6, 24 and 54 square units; volumes 1, 8 and 27 cubic units."><path class="f1 s-ink sw1" d="M18 112L37.1 123L37.1 101L18 90Z"/><path class="f2 s-ink sw1" d="M37.1 123L56.1 112L56.1 90L37.1 101Z"/><path class="f3 s-ink sw1" d="M18 90L37.1 101L56.1 90L37.1 79Z"/><text class="tl tb" x="37.1" y="166" text-anchor="middle">side 1</text><text class="tl" x="37.1" y="186" text-anchor="middle">area 6</text><text class="tl" x="37.1" y="204" text-anchor="middle">volume 1</text><path class="f1 s-ink sw1" d="M82 112L120.1 134L120.1 90L82 68Z"/><path class="f2 s-ink sw1" d="M120.1 134L158.2 112L158.2 68L120.1 90Z"/><path class="f3 s-ink sw1" d="M82 68L120.1 90L158.2 68L120.1 46Z"/><path class="ln thin" d="M101.1 123L101.1 79"/><path class="ln thin" d="M82 90L120.1 112"/><path class="ln thin" d="M139.2 123L139.2 79"/><path class="ln thin" d="M120.1 112L158.2 90"/><path class="ln thin" d="M101.1 79L139.2 57"/><path class="ln thin" d="M101.1 57L139.2 79"/><text class="tl tb" x="120.1" y="166" text-anchor="middle">side 2</text><text class="tl" x="120.1" y="186" text-anchor="middle">area 24</text><text class="tl" x="120.1" y="204" text-anchor="middle">volume 8</text><path class="f1 s-ink sw1" d="M188 112L245.2 145L245.2 79L188 46Z"/><path class="f2 s-ink sw1" d="M245.2 145L302.3 112L302.3 46L245.2 79Z"/><path class="f3 s-ink sw1" d="M188 46L245.2 79L302.3 46L245.2 13Z"/><path class="ln thin" d="M207.1 123L207.1 57"/><path class="ln thin" d="M188 90L245.2 123"/><path class="ln thin" d="M264.2 134L264.2 68"/><path class="ln thin" d="M245.2 123L302.3 90"/><path class="ln thin" d="M207.1 57L264.2 24"/><path class="ln thin" d="M207.1 35L264.2 68"/><path class="ln thin" d="M226.1 134L226.1 68"/><path class="ln thin" d="M188 68L245.2 101"/><path class="ln thin" d="M283.3 123L283.3 57"/><path class="ln thin" d="M245.2 101L302.3 68"/><path class="ln thin" d="M226.1 68L283.3 35"/><path class="ln thin" d="M226.1 24L283.3 57"/><text class="tl tb" x="245.2" y="166" text-anchor="middle">side 3</text><text class="tl" x="245.2" y="186" text-anchor="middle">area 54</text><text class="tl" x="245.2" y="204" text-anchor="middle">volume 27</text></svg><figcaption>Cubes of side 1, 2 and 3. Doubling the side multiplies the area of the faces by 4 and the volume, and so the weight, by 8.</figcaption></figure>
:::

:::formula The square–cube law
If every length of a shape is multiplied by \(k\) and the material stays the same:
\[\text{area} \propto k^2, \qquad \text{volume and weight} \propto k^3\]
\(\propto\) means "is proportional to". The strength of a column or a tie depends on its cross-sectional **area**; its own load depends on its **volume**. So the ratio of strength to weight falls as \(1/k\).
:::

:::plot Strength divided by weight for a shape scaled by a factor k, compared with its original size.
--f "1/x+0*sqrt(x-0.25)+0*sqrt(4.3-x)" --label "strength ÷ weight = 1/k" --x 0 5.5 --y 0 4.5 --pt "1,1,original@ne" --pt "2,0.5,k = 2@ne" --pt "4,0.25,k = 4@ne" --xlabel "scale factor k" --ylabel "ratio" --legend tr
:::

This is why an elephant has legs as thick as tree trunks and an ant has legs like threads. The elephant is not a scaled-up ant: it must be a different shape to hold itself up. It is also why a model bridge made of card can seem very strong. Its self-weight stresses are tiny compared with those in the real bridge.

Stiffness changes too. For a beam that sags under its own weight, scaling every length by \(k\) multiplies the sag by \(k^2\), so the sag compared with the span grows by \(k\). Large structures are not only weaker for their weight, they are floppier.

:::eg A small crane is designed so that 20% of its allowable stress is used up by its own weight and 80% by the load it lifts. The same design is scaled up by a factor of 2 in every dimension, in the same steel. How much can the large crane lift compared with the small one?
**Areas** grow by \(2^2 = 4\), **weights** by \(2^3 = 8\). [B1]

**Self-weight stress** is weight divided by area, so it grows by \(8/4 = 2\): now 40% of the allowable stress. [M1] [A1]

That leaves 60% for the load. The load is (stress available) times (area), so compared with the small crane it is
\[\frac{60}{80} \times 4 = 3\] [M1] [A1]

**Decide.** The crane twice the size lifts only three times as much, not eight times, and it weighs eight times as much. Scale it up enough and it can lift nothing but itself.
:::

The same thinking works in both directions. A tiny machine, such as a sensor etched on a silicon chip, has almost no weight compared with its strength. Its problems are different: surfaces stick together, and air feels thick.

:::exam Units in an exam or an interview
- Put a unit on every answer, and on the data as you substitute it.
- Convert to SI (or to the N, mm, MPa set) **before** you substitute, and write the conversion down.
- After an answer, ask: is the size believable? Name a comparison.
- In an estimate, state every assumption. Examiners and interviewers mark the reasoning, not the exact figure.
:::

:::board
The ESAT Physics module takes \(g = 10\,\mathrm{N\,kg^{-1}}\). The rest of this course, like A Level Physics, uses \(9.81\,\mathrm{m\,s^{-2}}\).
:::

:::eg Spot the error: a tie bar of rectangular section 25 mm by 40 mm carries 60 kN in tension. Find the stress in MPa.
A student wrote this answer.

Line 1: \(A = 25 \times 40 = 1000\,\mathrm{mm^2}\)

Line 2: \(A = 1000 \times 10^{-3} = 1.0\,\mathrm{m^2}\)

Line 3: \(\sigma = \dfrac{F}{A} = \dfrac{60\,000}{1.0} = 60\,000\,\mathrm{Pa} = 0.060\,\mathrm{MPa}\)

Line 1 is correct [B1]. **Line 2 is wrong: \(1\,\mathrm{mm^2}\) is \(10^{-6}\,\mathrm{m^2}\), not \(10^{-3}\,\mathrm{m^2}\).** The method in line 3 is right [M1], but the answer is 1000 times too small [A0].

Correct working: \(A = 1.0 \times 10^{-3}\,\mathrm{m^2}\), so \(\sigma = 6.0 \times 10^7\,\mathrm{Pa} = 60\,\mathrm{MPa}\) [A1]

Even faster: \(\sigma = \dfrac{60\,000\,\mathrm N}{1000\,\mathrm{mm^2}} = 60\,\mathrm{N\,mm^{-2}}\). And a square metre is the size of a tabletop: nobody calls that a small tie bar.
:::

:::try Practice
Q: Steel has a density of \(7.85\,\mathrm{g\,cm^{-3}}\). Convert it to \(\mathrm{kg\,m^{-3}}\).
A: \(7.85 \times \dfrac{10^{-3}\,\mathrm{kg}}{10^{-6}\,\mathrm{m^3}} = 7850\,\mathrm{kg\,m^{-3}}\).
Q: Write \(0.000\,000\,33\,\mathrm F\) and \(4\,700\,000\,\Omega\) with prefixes.
A: \(330\,\mathrm{nF}\) and \(4.7\,\mathrm M\Omega\).
Q: A 2.2 kW kettle runs for 4.0 minutes. Find the energy used in MJ and in kWh.
A: \(2200 \times 240 = 528\,000\,\mathrm J = 0.528\,\mathrm{MJ}\), which is \(0.528/3.6 = 0.147\,\mathrm{kWh}\).
Q: A motor runs at 1450 rev/min. Give its angular speed and the number of radians it turns through in 10 s.
A: \(\omega = 1450 \times 2\pi/60 = 152\,\mathrm{rad\,s^{-1}}\), so about \(1520\,\mathrm{rad}\).
Q: Is \(v = \sqrt{2gh}\), the speed of a falling object, dimensionally correct?
A: \([gh] = \mathrm{L\,T^{-2}} \times \mathrm L = \mathrm L^2\mathrm T^{-2}\), and the square root is \(\mathrm{L\,T^{-1}}\), a speed. Yes.
Q: A rectangular plate measures \(50.0 \pm 0.5\,\mathrm{mm}\) by \(20.0 \pm 0.1\,\mathrm{mm}\). Find its area with uncertainty.
A: \(A = 1000\,\mathrm{mm^2}\); percentages \(1.0 + 0.5 = 1.5\%\), so \(1000 \pm 15\,\mathrm{mm^2}\) (quote \(1000 \pm 20\)).
Q: Estimate the number of bricks in a single-skin wall 10 m long and 2.0 m high. Each brick face with its mortar is 225 mm by 75 mm.
A: Each brick covers \(0.225 \times 0.075 = 0.0169\,\mathrm{m^2}\). The wall is \(20\,\mathrm{m^2}\), so about 1200 bricks.
Q: A statue is remade in the same bronze at 3 times the height. By what factors do its mass and the stress in its ankles change?
A: Mass \(\times 27\); ankle area \(\times 9\); stress \(\times 27/9 = 3\).
:::

:::try Exam practice ★ to ★★★
Q: [2 marks] ★ Give the dimensions of power in terms of M, L and T, showing how you found them.
A: Power = energy ÷ time, and energy = force × distance: \(\mathrm{M\,L\,T^{-2}} \times \mathrm L \div \mathrm T\) [M1] \(= \mathrm{M\,L^2\,T^{-3}}\) [A1]
Q: [3 marks] ★ A steel plate measures 2.0 m by 1.5 m and is 6.0 mm thick. Calculate its weight in kN.
H: Convert the thickness to metres first.
A: Volume \(= 2.0 \times 1.5 \times 0.0060 = 0.018\,\mathrm{m^3}\) [M1]
Weight \(= 7850 \times 0.018 \times 9.81\) [M1] \(= 1.39\,\mathrm{kN}\) [A1]
Q: [4 marks] ★★ A pump lifts 120 litres of water per minute through a height of 8.0 m with an efficiency of 60%. Calculate the electrical power it needs.
H: Find the volume flow rate in \(\mathrm{m^3\,s^{-1}}\).
A: \(\dot V = 120 \times 10^{-3} / 60 = 2.0 \times 10^{-3}\,\mathrm{m^3\,s^{-1}}\) [M1]
Useful power \(= \rho g \dot V h = 1000 \times 9.81 \times 0.0020 \times 8.0\) [M1] \(= 157\,\mathrm W\) [A1]
Input \(= 157/0.60 = 262\,\mathrm W\) [A1]
Q: [5 marks] ★★ The speed \(v\) of a wave on a stretched string depends on the tension \(F\) and the mass per unit length \(\mu\). Use dimensional analysis to find how.
H: \([\mu] = \mathrm{M\,L^{-1}}\).
A: \(v = CF^a\mu^b\), so \(\mathrm{L\,T^{-1}} = (\mathrm{M\,L\,T^{-2}})^a (\mathrm{M\,L^{-1}})^b\) [M1]
M: \(0 = a + b\). T: \(-1 = -2a\) [M1]. So \(a = \tfrac12\), \(b = -\tfrac12\) [A1] [A1]
\(v = C\sqrt{F/\mu}\) [A1]
Q: [6 marks] ★★ A solid cylinder has mass \(212 \pm 1\,\mathrm g\), diameter \(30.0 \pm 0.1\,\mathrm{mm}\) and length \(38.0 \pm 0.2\,\mathrm{mm}\). Find its density with its uncertainty, and suggest what it is made of.
H: The diameter is squared, so double its percentage uncertainty.
A: \(V = \pi \times 15.0^2 \times 38.0 = 2.686 \times 10^4\,\mathrm{mm^3} = 26.86\,\mathrm{cm^3}\) [M1]
\(\rho = 212/26.86 = 7.89\,\mathrm{g\,cm^{-3}}\) [A1]
Percentages: \(0.47 + 2 \times 0.33 + 0.53\) [M1] \(= 1.7\%\) [A1]
\(\rho = 7.9 \pm 0.1\,\mathrm{g\,cm^{-3}}\) [A1], consistent with steel (7.85). [B1]
Q: [6 marks] ★★★ A school of 1000 students climbs one floor, a height of 3.5 m, at the start of a lesson over about 10 minutes. Estimate the energy they transfer against gravity and the average power. State your assumptions and comment on the answer.
H: Guess an average student mass to one significant figure.
H: Power is energy divided by time.
A: Assume each student has mass about 60 kg. [B1]
\(E = 1000 \times 60 \times 9.81 \times 3.5\) [M1] \(\approx 2 \times 10^6\,\mathrm J\) [A1]
\(P = 2.06 \times 10^6 / 600\) [M1] \(\approx 3\,\mathrm{kW}\) [A1]
About the power of one kettle, spread over 1000 people: climbing stairs slowly needs only a few watts per person. [B1]
Q: [7 marks] ★★★ A wing section of chord (front-to-back length) 0.60 m flies at 25 m/s in air. A one-quarter-scale model is tested in a water tunnel at the same Reynolds number. (a) Find the water speed. (b) The drag on the model is 90 N. Using \(F = C\rho v^2 A\) with the same \(C\), find the drag on the full wing. Use the air and water data from the car example.
H: \(Re = \rho vL/\mu\) must match.
H: The area scales as the square of the length.
A: (a) \(v_m = 25 \times 4 \times \dfrac{1.20}{1000} \times \dfrac{1.00 \times 10^{-3}}{1.8 \times 10^{-5}}\) [M1] [M1]
\(= 6.67\,\mathrm{m\,s^{-1}}\) [A1]
(b) \(\dfrac{F_m}{F} = \dfrac{\rho_m v_m^2 A_m}{\rho v^2 A}\) [M1] \(= \dfrac{1000 \times 6.667^2 \times \frac1{16}}{1.20 \times 25^2}\) [M1] \(= 3.70\) [A1]
\(F = 90/3.70 = 24\,\mathrm N\) [A1]
:::

:::try Stretch for A*
Q: [5 marks] ★★★ A ship's waves depend on its speed \(v\), its length \(L\) and \(g\). (a) Find a dimensionless group made from them. (b) A model at 1:25 scale of a 100 m ship is towed in a tank. The real ship travels at 12 m/s. At what speed should the model be towed to give the same wave pattern?
H: Try \(v^a g^b L^c\) and require all powers of L and T to cancel.
H: Similarity means the group has the same value for the model and the ship.
A: (a) \([v^2] = [gL] = \mathrm L^2\mathrm T^{-2}\) [M1], so \(v^2/(gL)\) (or \(v/\sqrt{gL}\), the Froude number) is dimensionless [A1]
(b) \(\dfrac{v_m}{\sqrt{gL_m}} = \dfrac{v}{\sqrt{gL}}\) [M1], so \(v_m = v\sqrt{L_m/L}\) [M1]
\(= 12/5 = 2.4\,\mathrm{m\,s^{-1}}\) [A1]
Q: [6 marks] ★★★ (a) Show that the stress at the base of a uniform vertical column of height \(H\) due to its own weight is \(\rho g H\). (b) Find the greatest height of a concrete column, using a crushing strength of 40 MPa and \(\rho = 2400\,\mathrm{kg\,m^{-3}}\). (c) Explain what this says about scaling up a column.
H: The weight is density times volume times \(g\).
A: (a) Weight \(= \rho A H g\) [M1], divided by the area \(A\): \(\sigma = \rho g H\) [A1]
(b) \(H = \dfrac{40 \times 10^6}{2400 \times 9.81}\) [M1] \(= 1700\,\mathrm m\) [A1]
(c) The area cancels, so a thicker column is no better: the stress depends only on height. [B1] Scaling every length by \(k\) multiplies the self-weight stress by \(k\), so there is a largest possible size. Real columns must be far shorter, to carry other loads with a safety factor and to avoid buckling. [B1]
:::

:::quiz
? What is 1 mm² in m²?
- 10⁻³ m²
+ 10⁻⁶ m²
- 10⁻² m²
- 10⁻⁹ m²
> The length factor 10⁻³ is squared for an area.

? Which of these equals 1 MPa?
- 1 kN mm⁻²
- 1 N cm⁻²
+ 1 N mm⁻²
- 1 N m⁻²
> 1 N per 10⁻⁶ m² is 10⁶ Pa, which is 1 MPa.

? Which of these is a unit of energy?
- kW
- kW h⁻¹
- N m s⁻¹
+ kW h
> kWh is power times time. N m s⁻¹ is a power.

? Which dimensions does pressure have?
+ M L⁻¹ T⁻²
- M L T⁻²
- M L² T⁻²
- M L⁻² T⁻²
> Pressure is force over area: M L T⁻² divided by L².

? Every length of a solid object is multiplied by 3, with the same material. Its weight is multiplied by
- 3
- 9
- 81
+ 27
> Weight follows volume, which grows as k³.

? Dimensional analysis of the pendulum gives t = C√(l/g). What can it not tell you?
- whether the mass matters
- how t depends on the length
+ the value of C
- how t depends on g
> C is a pure number with no dimensions, so only theory or experiment can give it.

? Two quantities, each with 2% uncertainty, are multiplied. The percentage uncertainty of the product is about
- 2%
+ 4%
- 1%
- 8%
> For products and quotients you add the percentage uncertainties.

? Which is the best way to report a Fermi estimate of the mass of air in a room?
- 201.6 kg
- exactly 200 kg
+ about 200 kg, say 150 to 300
- between 1 kg and 10 t
> An estimate states a round value and a believable range. Four figures claim an accuracy the guesses do not have, and a range of 10 000 to 1 says nothing.
:::

:::checklist What you can now do
- [ ] I can convert compound units, areas, volumes, rev/min and kWh without losing powers of ten.
- [ ] I can use SI prefixes and engineering notation.
- [ ] I can check an equation by dimensions and find the form of a law by dimensional analysis.
- [ ] I can make a Fermi estimate with stated assumptions and a range.
- [ ] I can quote sensible significant figures and combine uncertainties.
- [ ] I can use the square–cube law to explain how strength, weight and stiffness change with size.
- [ ] I can use a dimensionless group to plan and interpret a model test.
:::

## Limits of the model

- Dimensional analysis finds only the form of a law, and only if you list the right quantities. Fluid mechanics courses extend it into a general method (Buckingham's theorem).
- Adding percentage uncertainties is a worst case. When errors are independent, statistics gives a smaller, fairer value.
- Real scaling is rarely exact. Materials, joints and loads change with size too, and [failure](#eng.failure) in large parts depends on the largest flaw.

:::recap
- A quantity is a number times a unit. Convert by multiplying by 1.
- Engineering notation uses powers of 1000: T G M k, m μ n p.
- Areas take the factor squared, volumes cubed. \(1\,\mathrm{MPa} = 1\,\mathrm{N\,mm^{-2}}\), \(1\,\mathrm{kWh} = 3.6\,\mathrm{MJ}\), \(1\,\mathrm{rev\,min^{-1}} = 2\pi/60\,\mathrm{rad\,s^{-1}}\).
- Gauge pressure is above atmospheric; absolute pressure is above vacuum.
- Every term of a correct equation has the same dimensions; the converse is not true.
- Fermi: break up, estimate to 1 s.f., combine, give a range, compare.
- Sum absolute uncertainties for sums, percentage uncertainties for products and quotients.
- Square–cube law: area \(\propto k^2\), weight \(\propto k^3\), so strength per weight \(\propto 1/k\).
- A model is valid only if the important dimensionless groups match.
:::

:::links
- read: [The SI units](https://www.npl.co.uk/resources/the-si-units) · National Physical Laboratory · what each base unit is and how it is defined
- practise: [Isaac Science problems](https://isaacscience.org/) · Isaac Science · units, dimensions and estimation questions with hints
- practise: [ESAT preparation materials](https://esat-tmua.ac.uk/esat-preparation-materials/) · UAT-UK · free guides and past questions on units and quick calculation
- read: [The Engineering ToolBox](https://www.engineeringtoolbox.com/) · tables of densities, conversions and properties
- watch: [Physics on Khan Academy](https://www.khanacademy.org/science/physics) · Khan Academy · unit conversion and dimensional analysis explained again
- practise: [Engineering applicant problem sets](https://i-want-to-study-engineering.org/) · I Want to Study Engineering · estimation and scaling problems

Links checked 23 December 2026.
:::

Next: [Engineering drawings and tolerances](#eng.drawings)

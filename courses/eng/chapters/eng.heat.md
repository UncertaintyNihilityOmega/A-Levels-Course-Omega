@chapter eng.heat
@title Heat transfer
@level a2
@paper First-year degree: thermofluids
@time 8–10 hours
@summary Heat leaks from houses, pipes and engines, and builds up in chips and brakes. You will calculate how fast it moves by conduction, convection and radiation, treat a wall or a heat sink like an electrical circuit, predict how quickly things cool, and size a heat exchanger.

:::why
Thermodynamics tells you how much energy must move. It says nothing about **how fast** it moves, and speed is what decides whether a house is cheap to heat, a phone throttles itself or a power station condenser is big enough. Insulating a wall and cooling a processor are the same calculation with different numbers.
:::

## Before you start

You need temperature, specific heat capacity and kelvin from [Temperature](#phys.temperature), power and energy from [Work, energy and power](#phys.energy), resistors in series and parallel from [Electricity](#phys.electricity), and the exponential decay and time constant from [The engineer's maths toolkit](#eng.maths).

:::try Warm-up
Q: (#phys.temperature) Convert 20 °C to kelvin, and give a temperature rise of 15 °C in kelvin.
A: \(20 + 273 = 293\,\mathrm{K}\). A rise of 15 °C is a rise of 15 K, because the two scales have the same step size.
Q: (#phys.energy) A 2.0 kW heater runs for 3.0 hours. Give the energy in kWh and in MJ.
A: \(2.0 \times 3.0 = 6.0\,\mathrm{kWh}\), and \(6.0 \times 3.6 = 21.6\,\mathrm{MJ}\).
Q: (#phys.electricity) A 12 V supply drives a 4.0 Ω and an 8.0 Ω resistor in series. Find the current and the voltage across the 8.0 Ω resistor.
A: \(I = 12/12 = 1.0\,\mathrm{A}\), so the voltage is \(1.0 \times 8.0 = 8.0\,\mathrm{V}\). The larger resistance takes the larger share.
:::

## Three ways heat moves

**Heat** is energy that moves from a hotter place to a colder one because of the temperature difference. It has three routes, and most real problems use more than one at once.

- **Conduction**: energy passes through a material from particle to particle, without the material flowing. The handle of a pan gets hot this way.
- **Convection**: a moving fluid carries energy with it. A fan cooling a laptop and warm air rising above a radiator are both convection.
- **Radiation**: every surface emits electromagnetic waves, which need no material at all. This is how the Sun warms you.

:::def Heat flow rate, \(\dot Q\)
The energy transferred as heat per second, in watts (1 W = 1 J s⁻¹). The dot means "per unit time".
:::

:::def Heat flux, \(q\)
The heat flow rate through each square metre of a surface, \(q = \dot Q / A\), in \(\mathrm{W\,m^{-2}}\).
:::

This chapter writes temperatures in °C as \(\theta\) and temperatures in kelvin as \(T\). A temperature **difference** \(\Delta T\) is the same number on both scales.

## Conduction and Fourier's law

Hold one face of a flat slab hot and the other cold. Heat flows through. Double the temperature difference and twice as much flows. Double the area and twice as much flows. Double the thickness and only half as much gets through. The material sets the rest.

:::def Thermal conductivity, \(k\)
A property of a material that measures how well it conducts heat: the heat flow rate through a 1 m² slab, 1 m thick, with a temperature difference of 1 K across it. Unit \(\mathrm{W\,m^{-1}\,K^{-1}}\).
:::

:::formula Fourier's law of conduction
\[\dot Q = -kA\frac{\mathrm d\theta}{\mathrm dx}\]
\(\dot Q\) heat flow rate in the \(x\) direction (W), \(k\) conductivity, \(A\) area at right angles to the flow, \(\mathrm d\theta/\mathrm dx\) temperature gradient. The minus sign says heat flows **down** the temperature gradient. For a flat slab of thickness \(L\) with faces at \(\theta_1\) (hot) and \(\theta_2\) (cold) in steady conditions:
\[\dot Q = \frac{kA(\theta_1 - \theta_2)}{L}\]
:::

**Steady** means nothing is changing with time: every temperature has settled. Then the same heat per second must pass every slice of the slab, or some slice would be gaining energy and warming up.

:::proof Why the temperature falls in a straight line through a flat slab
1. The slab is in steady conditions, so \(\dot Q\) is the same at every distance \(x\) from the hot face.
2. The area \(A\) and conductivity \(k\) are the same at every \(x\).
3. Fourier's law gives \(\mathrm d\theta/\mathrm dx = -\dot Q/(kA)\), and every quantity on the right is constant.
4. A function with a constant gradient is a straight line: \(\theta(x) = \theta_1 - \dfrac{\dot Q}{kA}x\).
5. At \(x = L\) the temperature is \(\theta_2\), so \(\theta_2 = \theta_1 - \dfrac{\dot Q L}{kA}\).
6. Rearranging gives \(\dot Q = \dfrac{kA(\theta_1 - \theta_2)}{L}\).
:::

Typical values of \(k\) span a factor of more than ten thousand, which is why the choice of material matters so much.

| Material | \(k\) / W m⁻¹ K⁻¹ | Material | \(k\) / W m⁻¹ K⁻¹ |
|---|---|---|---|
| copper | 385 | water | 0.6 |
| aluminium | 205 | wood | 0.12 |
| steel | 50 | mineral wool | 0.04 |
| glass | 0.8 | polystyrene foam | 0.033 |
| concrete | 0.8 | still air | 0.024 |
| brick | 0.6 | insulating block | 0.15 |

These are typical values: real grades and densities differ. Notice where still air sits. Mineral wool and foam insulate well because they are mostly air, held in tiny spaces so that it cannot flow. Air that is free to circulate carries heat by convection and is a much poorer insulator.

:::eg A window pane of glass 4.0 mm thick has an area of 1.5 m². Its inner surface is at 8.0 °C and its outer surface at 6.0 °C. Find the heat flow rate through it.
\(\dot Q = \dfrac{kA\,\Delta T}{L}\) [M1]
\(= \dfrac{0.8 \times 1.5 \times (8.0 - 6.0)}{0.0040}\) [M1]
\(= 600\,\mathrm{W}\) [A1]

**Check.** Glass is thin, so even a 2 K difference pushes a lot of heat through. Notice that the room may be at 20 °C while the inside of the glass is only at 8 °C: the air next to the surface is itself a barrier, which you will meet as **convection** below. A calculation that used 20 °C and 0 °C as the glass surface temperatures would be ten times too large.
:::

## Thermal resistance: heat flows like current

Rearrange the flat-slab formula as \(\Delta T = \dot Q \times \dfrac{L}{kA}\). Compare it with Ohm's law, \(V = IR\). The temperature difference drives the heat flow, as voltage drives current, and the slab resists it.

:::def Thermal resistance, \(R\)
The temperature difference across a part divided by the heat flow rate through it, \(R = \Delta T / \dot Q\), in \(\mathrm{K\,W^{-1}}\) (the same as °C W⁻¹).
:::

| Electrical circuit | Heat flow |
|---|---|
| voltage \(V\) | temperature difference \(\Delta T\) |
| current \(I\) | heat flow rate \(\dot Q\) |
| resistance \(R\) | thermal resistance \(R\) |
| \(I = V/R\) | \(\dot Q = \Delta T/R\) |

:::key Thermal resistances
- Flat slab (conduction): \(R = \dfrac{L}{kA}\).
- Surface in a fluid (convection): \(R = \dfrac{1}{hA}\), with \(h\) the heat transfer coefficient.
- **In series** (heat passes through one, then the next): \(R = R_1 + R_2 + \dots\). The same \(\dot Q\) passes each, and temperature drops are in proportion to the resistances.
- **In parallel** (heat has a choice of routes between the same two temperatures): \(\dfrac1R = \dfrac1{R_1} + \dfrac1{R_2} + \dots\)
:::

Buildings are usually worked per square metre. The **resistance of one square metre** is written \(R_u\) here: for a layer \(R_u = L/k\), in \(\mathrm{m^2\,K\,W^{-1}}\). Then the heat flux is \(q = \Delta T / \Sigma R_u\).

:::eg A cold store wall is made of 1.0 mm of steel sheet, 100 mm of polystyrene foam and 150 mm of concrete. The inner surface is at −20 °C and the outer surface at 20 °C. The wall area is 30 m². Find the heat leaking into the store, and say which layer matters.
**Resistances of one square metre.**

Steel: \(0.001/50 = 0.00002\)

Foam: \(0.100/0.033 = 3.030\)

Concrete: \(0.150/0.8 = 0.188\)

Total \(\Sigma R_u = 3.218\,\mathrm{m^2\,K\,W^{-1}}\) [M1] [A1]

**Flux and heat flow.** \(q = \dfrac{40}{3.218} = 12.4\,\mathrm{W\,m^{-2}}\), so \(\dot Q = 12.4 \times 30 = 373\,\mathrm{W}\) [M1] [A1]

**Which layer matters?** The foam has 94% of the resistance, so it takes 94% of the temperature drop. The steel sheet adds almost nothing: its job is to protect the foam and keep out water. [B1]

**Check.** The refrigeration plant must remove at least 373 W all day, about 9 kWh a day, through this one wall. Doubling the foam would nearly halve it.
:::

### Routes in parallel: the thermal bridge

Insulation is often broken by something that conducts better: timber studs, metal ties, a concrete lintel. Heat takes the easy route in parallel with the hard one. That easy route is called a **thermal bridge**.

:::html
<figure class="fig small"><svg viewBox="0 0 330 150" role="img" aria-label="Two resistances in parallel between a warm face on the right and a cold face on the left. Top route through mineral wool, 88 per cent of the area, 2.50 square metre kelvin per watt. Bottom route through timber studs, 12 per cent of the area, 0.83."><path class="ln" d="M80 45L135 45"/><path class="ln" d="M195 45L250 45"/><rect class="f2 s-ink sw1" x="135" y="38" width="60" height="14"/><text class="tl" x="165" y="31" text-anchor="middle">wool, 88% of area</text><text class="tl" x="165" y="69" text-anchor="middle">2.50</text><path class="ln" d="M80 105L135 105"/><path class="ln" d="M195 105L250 105"/><rect class="f2 s-ink sw1" x="135" y="98" width="60" height="14"/><text class="tl" x="165" y="91" text-anchor="middle">studs, 12% of area</text><text class="tl" x="165" y="129" text-anchor="middle">0.83</text><path class="ln" d="M80 45L80 105"/><path class="ln" d="M250 45L250 105"/><path class="ln" d="M40 75L80 75"/><path class="ln" d="M250 75L290 75"/><circle class="fi" cx="40" cy="75" r="2.8"/><circle class="fi" cx="80" cy="75" r="2.8"/><circle class="fi" cx="250" cy="75" r="2.8"/><circle class="fi" cx="290" cy="75" r="2.8"/><text class="tl" x="36" y="66" text-anchor="middle">cold</text><text class="tl" x="294" y="66" text-anchor="middle">warm</text></svg><figcaption>Heat through a stud wall has two routes side by side. The two ends of both routes are at the same temperatures, so the resistances are in parallel.</figcaption></figure>
:::

For routes side by side, add **conductances** (the reciprocals of resistance), each weighted by the fraction of the area it covers:

\[\frac{1}{R_{u,\text{layer}}} = \frac{f_1}{R_{u,1}} + \frac{f_2}{R_{u,2}}\]

:::eg A 100 mm layer of mineral wool in a timber-framed wall is interrupted by studs that cover 12% of the area. Find the resistance of one square metre of the layer, and compare it with unbroken wool.
Wool: \(R_u = 0.100/0.04 = 2.50\). Timber: \(R_u = 0.100/0.12 = 0.833\,\mathrm{m^2\,K\,W^{-1}}\). [B1]

Parallel routes: \(\dfrac1{R_u} = \dfrac{0.88}{2.50} + \dfrac{0.12}{0.833}\) [M1]
\(= 0.352 + 0.144 = 0.496\), so \(R_u = 2.02\,\mathrm{m^2\,K\,W^{-1}}\) [A1]

Compared with unbroken wool, 24% more heat flows through the layer (0.496 against 0.400 \(\mathrm{W\,m^{-2}\,K^{-1}}\)). [B1]

**Check.** Only 12% of the area is timber, but it conducts three times as well as the wool, so it carries 29% of the heat. This method assumes heat does not spread sideways; a finite-element model would give a value close to it.
:::

## Convection

Air or water near a warm surface warms up and moves away, and cooler fluid replaces it. If the fluid moves only because warm fluid is less dense and rises, this is **natural** (free) convection. If a fan, pump or wind drives it, it is **forced** convection, and it is far stronger.

Working out the fluid flow exactly is hard. Engineers wrap it all into one number.

:::formula Newton's law of cooling (convection)
\[\dot Q = hA(\theta_s - \theta_\infty)\]
\(h\) is the **heat transfer coefficient** (\(\mathrm{W\,m^{-2}\,K^{-1}}\)), \(A\) the surface area, \(\theta_s\) the surface temperature and \(\theta_\infty\) the temperature of the fluid well away from the surface. Its thermal resistance is \(R = 1/(hA)\).
:::

:::def Heat transfer coefficient, \(h\)
The heat flow rate from each square metre of surface per kelvin of difference between the surface and the fluid away from it. It depends on the fluid, its speed and the shape of the surface, so it is not a material property.
:::

Because \(h\) depends on the flow, it is measured or taken from correlations. Rough typical ranges are:

| Situation | \(h\) / W m⁻² K⁻¹ |
|---|---|
| still air (natural convection) | 5 to 25 |
| air driven by a fan or wind | roughly 10 to 200 |
| water (still to fast-flowing) | hundreds to thousands |

So a swim in 15 °C water chills you far faster than a walk in 15 °C air: the temperature difference is the same, but the water carries heat away from your skin many times faster.

:::eg A flat electric panel heater has a total surface area of 1.4 m² at 55 °C. The room air is at 20 °C. Find the convective heat output with natural convection, \(h = 8\,\mathrm{W\,m^{-2}\,K^{-1}}\), and with a fan that raises \(h\) to 25.
Natural: \(\dot Q = 8 \times 1.4 \times (55 - 20)\) [M1]
\(= 392\,\mathrm{W}\) [A1]

With the fan: \(\dot Q = 25 \times 1.4 \times 35 = 1.23\,\mathrm{kW}\) [A1]

**Decision.** The same panel gives over three times the heat with a fan. A panel heater rated at 1 kW must run hotter, be larger or use a fan. **Check:** this leaves out radiation, which adds to the output of a real panel.
:::

## U-values: the whole wall

A real wall loses heat by convection on the warm side, conduction through each layer and convection again on the cold side. These are all resistances in series. The surface resistances (which include a little radiation as well) are usually given as fixed values: in this course \(R_{si} = 0.13\) inside and \(R_{se} = 0.04\,\mathrm{m^2\,K\,W^{-1}}\) outside, for a wall. The outside value is smaller because wind makes \(h\) larger.

:::def U-value
The overall heat transfer coefficient of a building element or heat exchanger surface: the heat flow rate through one square metre per kelvin of temperature difference between the air (or fluid) on each side. \(U = 1/\Sigma R_u\), in \(\mathrm{W\,m^{-2}\,K^{-1}}\).
:::

:::formula U-value
\[U = \frac{1}{R_{si} + R_{u,1} + R_{u,2} + \dots + R_{se}} \qquad \dot Q = UA\,\Delta T\]
\(\Delta T\) is the difference between the inside and outside **air** temperatures. A small U-value means good insulation.
:::

:::warn Never add U-values
U-values are conductances. Two layers in series add their **resistances**, so \(\dfrac1U = \dfrac1{U_1} + \dfrac1{U_2}\) if each is written as its own \(U\). Adding U-values would claim that wrapping a wall in a second wall makes it leak **more**.
:::

A cavity wall is two skins of masonry with a gap between them. The gap stops rain crossing. An unventilated cavity resists heat by about \(0.18\,\mathrm{m^2\,K\,W^{-1}}\) whatever its width beyond about 25 mm, because wider gaps only let the air circulate more. That value is given in questions.

:::eg A house wall has, from outside to inside, 102.5 mm of brick, a 50 mm cavity (\(R_u = 0.18\)) and 100 mm of insulating block (\(k = 0.15\)). Inside air is at 20 °C and outside at 0 °C, with \(R_{si} = 0.13\) and \(R_{se} = 0.04\). Find the U-value, and the heat loss through 100 m² of this wall. Then repeat with 100 mm of mineral wool added inside the cavity (keeping 50 mm of clear cavity).
**Before.** Layers: outside surface 0.04, brick \(0.1025/0.6 = 0.171\), cavity 0.18, block \(0.100/0.15 = 0.667\), inside surface 0.13.

\(\Sigma R_u = 1.188\), so \(U = \dfrac1{1.188} = 0.842\,\mathrm{W\,m^{-2}\,K^{-1}}\) [M1] [A1]

\(\dot Q = 0.842 \times 100 \times 20 = 1.68\,\mathrm{kW}\) [A1]

**After.** The wool adds \(0.100/0.04 = 2.50\), so \(\Sigma R_u = 3.688\) and \(U = 0.271\,\mathrm{W\,m^{-2}\,K^{-1}}\) [M1] [A1]

\(\dot Q = 0.271 \times 100 \times 20 = 542\,\mathrm{W}\) [A1]

**Decision.** 100 mm of wool cuts the loss through the wall to about a third. **Check:** the improvement is large because the wool's 2.50 is twice the whole resistance of the old wall. Adding a second 100 mm would take \(U\) only from 0.271 to 0.162, a much smaller gain for the same cost.
:::

The last sentence of that example is the law of diminishing returns of insulation: each extra layer adds the same resistance, but the flux depends on the **reciprocal** of the total.

### Temperatures through the wall, and condensation

In series, the same flux passes through every layer, so each temperature drop is \(\Delta T_\text{layer} = q\,R_{u,\text{layer}}\). Start at the inside air and subtract one drop at a time.

:::eg Find the temperatures through the insulated wall above (\(\Sigma R_u = 3.688\)).
\(q = 20/3.688 = 5.42\,\mathrm{W\,m^{-2}}\) [B1]

Drops, from the inside: surface \(5.42 \times 0.13 = 0.71\) K, block \(3.62\) K, wool \(13.56\) K, cavity \(0.98\) K, brick \(0.93\) K, outside surface \(0.22\) K. [M1]

Temperatures: inside air 20.0, inner face of block 19.3, block to wool 15.7, wool to cavity 2.1, cavity to brick 1.1, outer face 0.2, outside air 0.0 °C. [A1] [A1]

**Check.** The six drops add to 20.0 K, and the wool, with 68% of the resistance, takes 68% of the drop.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 344 268" role="img" aria-label="Section through a wall, outside on the left: brick 102.5 mm, cavity 50 mm, mineral wool 100 mm, block 100 mm. The temperature line rises from 0 degrees outside to 0.2 at the brick face, 1.1 and 2.1 across brick and cavity, climbs steeply to 15.7 across the wool, then 19.3 at the inside face and 20 in the room. The 12 degree dew point line crosses it inside the wool. Below, six resistances in series: 0.04, 0.17, 0.18, 2.50, 0.67 and 0.13."><rect class="fm2 s-ink sw1" x="56" y="40" width="73.8" height="150"/><rect class="f2 s-ink sw1" x="165.8" y="40" width="72" height="150"/><rect class="fm s-ink sw1" x="237.8" y="40" width="72" height="150"/><path class="ln thin" d="M129.8 40L165.8 40"/><path class="ln thin" d="M129.8 190L165.8 190"/><path class="ln thin" d="M56 40L56 190"/><path class="ln thin" d="M129.8 40L129.8 190"/><path class="ln thin" d="M165.8 40L165.8 190"/><path class="ln thin" d="M237.8 40L237.8 190"/><path class="ln thin" d="M309.8 40L309.8 190"/><text class="tl" x="92.9" y="32" text-anchor="middle">brick</text><text class="tl" x="147.8" y="18" text-anchor="middle">cavity</text><text class="tl" x="201.8" y="32" text-anchor="middle">wool</text><text class="tl" x="273.8" y="18" text-anchor="middle">block</text><text class="tl" x="38" y="18" text-anchor="middle">outside</text><text class="tl" x="333.8" y="34" text-anchor="end">inside</text><path class="c1 sw2" d="M30 182L56 180.5L129.8 174.3L165.8 167.8L237.8 77L309.8 52.7L335.8 48"/><circle class="fi" cx="56" cy="180.5" r="2.8"/><circle class="fi" cx="129.8" cy="174.3" r="2.8"/><circle class="fi" cx="165.8" cy="167.8" r="2.8"/><circle class="fi" cx="237.8" cy="77" r="2.8"/><circle class="fi" cx="309.8" cy="52.7" r="2.8"/><path class="ln-m thin dash" d="M30 101.6L335.8 101.6"/><text class="tl" x="66" y="95.6">dew point</text><text class="ts" x="24" y="186" text-anchor="end">0</text><text class="ts" x="24" y="105.6" text-anchor="end">12</text><text class="ts" x="24" y="52" text-anchor="end">20</text><path class="ax" d="M27 40L27 190"/><text class="ts" x="4" y="36">°C</text><text class="tl" x="161.8" y="159.8" text-anchor="end">2.1</text><text class="tl" x="245.8" y="94">15.7</text><text class="tl" x="312.8" y="70.7">19.3</text><path class="ln" d="M30 222L34.9 222"/><path class="ln" d="M51.1 222L56 222"/><rect class="f2 s-ink sw1" x="34.9" y="217" width="16.1" height="10"/><path class="ln" d="M56 222L75.9 222"/><path class="ln" d="M109.9 222L129.8 222"/><rect class="f2 s-ink sw1" x="75.9" y="217" width="34" height="10"/><path class="ln" d="M129.8 222L136.6 222"/><path class="ln" d="M159 222L165.8 222"/><rect class="f2 s-ink sw1" x="136.6" y="217" width="22.3" height="10"/><path class="ln" d="M165.8 222L184.8 222"/><path class="ln" d="M218.8 222L237.8 222"/><rect class="f2 s-ink sw1" x="184.8" y="217" width="34" height="10"/><path class="ln" d="M237.8 222L256.8 222"/><path class="ln" d="M290.8 222L309.8 222"/><rect class="f2 s-ink sw1" x="256.8" y="217" width="34" height="10"/><path class="ln" d="M309.8 222L314.7 222"/><path class="ln" d="M330.9 222L335.8 222"/><rect class="f2 s-ink sw1" x="314.7" y="217" width="16.1" height="10"/><circle class="fi" cx="30" cy="222" r="2.8"/><circle class="fi" cx="56" cy="222" r="2.8"/><circle class="fi" cx="129.8" cy="222" r="2.8"/><circle class="fi" cx="165.8" cy="222" r="2.8"/><circle class="fi" cx="237.8" cy="222" r="2.8"/><circle class="fi" cx="309.8" cy="222" r="2.8"/><circle class="fi" cx="335.8" cy="222" r="2.8"/><text class="tl" x="41" y="258" text-anchor="middle">0.04</text><text class="tl" x="92.9" y="244" text-anchor="middle">0.17</text><text class="tl" x="147.8" y="258" text-anchor="middle">0.18</text><text class="tl" x="201.8" y="244" text-anchor="middle">2.50</text><text class="tl" x="273.8" y="244" text-anchor="middle">0.67</text><text class="tl" x="324.8" y="258" text-anchor="middle">0.13</text></svg><figcaption>Temperature through the insulated cavity wall, 20 °C inside and 0 °C outside, with the chain of resistances of one square metre (m² K/W) underneath. The biggest resistance takes the biggest share of the temperature drop.</figcaption></figure>
:::

:::def Dew point
The temperature to which air must be cooled, at constant pressure, for the water vapour in it to start condensing. Room air at 20 °C and about 60% relative humidity has a dew point of about 12 °C.
:::

Water condenses wherever moist room air meets a surface colder than its dew point. On an uninsulated single-glazed window you see it as mist. Inside a wall it is worse, because you cannot see it: wet insulation conducts more, and timber rots.

In the insulated wall, the 12 °C point lies inside the wool, about 27 mm from the block. This simplified check says condensation is a **risk** if room air can reach that far. Designers stop it with a **vapour control layer** (a plastic sheet) on the warm side, so moist air cannot get in. A full assessment also tracks how water vapour pressure falls through each layer.

Now try it yourself. The widget starts with the insulated wall. Remove the wool and watch the U-value jump. Then add a layer, move it to the inside or the outside, and watch where the temperature line crosses 12 °C. Finally, thicken the wool and see how little each extra step saves.

:::html
<div class="widget" data-w="eng-wall" data-layers="brick:102.5,cavity:50,wool:100,block:100" data-ti="20" data-to="0"></div>
:::

You should have found that moving a layer does not change the U-value (series resistances add in any order) but does change the temperatures inside the wall. With insulation on the **inside** face, the masonry behind it is cold and condensation risk moves deeper into the wall; insulation on the outside keeps the masonry warm.

## Windows: a first estimate that goes wrong

A single pane of 4.0 mm glass has \(\Sigma R_u = 0.13 + 0.004/0.8 + 0.04 = 0.175\), so \(U = 5.71\,\mathrm{W\,m^{-2}\,K^{-1}}\). The glass itself contributes almost nothing: nearly all the resistance is in the two **air films**. A film is the thin layer of slow-moving fluid against a surface, and its **film resistance** is the convection resistance \(1/(hA)\), or \(1/h\) for one square metre.

:::eg Double glazing has two 4.0 mm panes with a 12 mm air gap. Estimate its U-value, treating the air in the gap as still.
Panes: \(2 \times 0.004/0.8 = 0.010\). Gap: \(0.012/0.024 = 0.50\). Surfaces: \(0.17\). [M1]

\(\Sigma R_u = 0.68\), so \(U = 1.47\,\mathrm{W\,m^{-2}\,K^{-1}}\) [A1]

**Check against reality.** Ordinary double glazing is measured at about \(2.8\,\mathrm{W\,m^{-2}\,K^{-1}}\), about twice this. The model left something out: heat also crosses the gap by **radiation**. The next section finds it.
:::

This is the engineer's loop in action: a calculation that disagrees with a measurement means an assumption is wrong. Wider gaps do not help much either, because the air starts to circulate and convect.

## Radiation

Every surface above absolute zero emits electromagnetic radiation. At everyday temperatures almost all of it is infrared, which you cannot see but can feel. Hotter surfaces emit far more.

:::def Black body
An ideal surface that absorbs all the radiation that falls on it. It is also the best possible emitter at any temperature.
:::

:::def Emissivity, \(\varepsilon\)
The radiation a surface emits, as a fraction of what a black body at the same temperature would emit. It is between 0 and 1. A matt, painted or oxidised surface is typically 0.8 to 0.95; polished metal can be below 0.1.
:::

:::formula Stefan–Boltzmann law
A surface of area \(A\), emissivity \(\varepsilon\) and temperature \(T\) (in kelvin) emits \(\dot Q = \varepsilon\sigma A T^4\), with \(\sigma = 5.67 \times 10^{-8}\,\mathrm{W\,m^{-2}\,K^{-4}}\). When it is small compared with its surroundings at \(T_{sur}\), it also absorbs from them, and the **net** heat loss is
\[\dot Q = \varepsilon\sigma A\left(T^4 - T_{sur}^4\right)\]
:::

A good emitter is also a good absorber, which is why the same \(\varepsilon\) appears for both. The surroundings can be treated as black because radiation that leaves the small object rarely finds its way back.

:::warn Kelvin, always
In \(T^4\) you must use kelvin. Using °C gives nonsense, and nothing in the answer will warn you. Temperature **differences** in conduction and convection are safe in °C; fourth powers are not.
:::

:::eg A person's skin and clothing surface, area 1.7 m² and emissivity 0.95, is at 30 °C. The air is at 20 °C and \(h = 4\,\mathrm{W\,m^{-2}\,K^{-1}}\). Find the heat lost by convection, and by radiation to walls at 18 °C and at 12 °C.
Convection: \(\dot Q = 4 \times 1.7 \times 10 = 68\,\mathrm{W}\) [M1] [A1]

Radiation to 18 °C walls: \(T = 303\,\mathrm{K}\), \(T_{sur} = 291\,\mathrm{K}\)
\(\dot Q = 0.95 \times 5.67\times10^{-8} \times 1.7 \times (303^4 - 291^4)\) [M1]
\(= 115\,\mathrm{W}\) [A1]

To 12 °C walls (285 K): \(\dot Q = 168\,\mathrm{W}\) [A1]

**Check and decide.** Radiation is larger than convection here, and cold walls add about 50 W although the air is unchanged. That is why a room with cold walls feels chilly, and why warming the walls (by insulating them) improves comfort as well as fuel bills.
:::

### The radiation coefficient

Radiation is often written like convection, \(\dot Q = h_r A (T - T_{sur})\), so that it can join a resistance network. Factorise the difference of fourth powers:

\[T^4 - T_s^4 = (T^2 + T_s^2)(T + T_s)(T - T_s)\]

So \(h_r = \varepsilon\sigma (T^2 + T_s^2)(T + T_s)\), where \(T_s\) stands for \(T_{sur}\). When the two temperatures are close, both are near their average \(T_m\), and \(h_r \approx 4\varepsilon\sigma T_m^3\). At room temperature with \(\varepsilon = 0.9\), \(h_r\) is about \(5\,\mathrm{W\,m^{-2}\,K^{-1}}\), as large as natural convection in still air. You must not ignore it.

### Two parallel surfaces, coatings and the vacuum flask

Two large flat surfaces facing each other (the two panes of a window, the two walls of a flask) exchange radiation by bouncing it back and forth.

:::formula Radiation between two large parallel surfaces
\[q = \frac{\sigma\left(T_1^4 - T_2^4\right)}{\dfrac{1}{\varepsilon_1} + \dfrac{1}{\varepsilon_2} - 1}\]
\(q\) is the net heat flux from surface 1 to surface 2. A low emissivity on **either** surface cuts it sharply.
:::

:::proof Why the formula has that denominator
1. A surface with emissivity \(\varepsilon\) absorbs the fraction \(\varepsilon\) of the radiation that reaches it and reflects \(1 - \varepsilon\) (nothing passes through).
2. Surface 1 emits \(\varepsilon_1\sigma T_1^4\) per square metre towards surface 2.
3. Surface 2 absorbs the fraction \(\varepsilon_2\) and reflects \(1 - \varepsilon_2\) back.
4. Surface 1 reflects \(1 - \varepsilon_1\) of that back again, so after one round trip the fraction \(\rho = (1 - \varepsilon_1)(1 - \varepsilon_2)\) of the original is back at surface 2.
5. Surface 2 therefore absorbs, in total, \(\varepsilon_2(1 + \rho + \rho^2 + \dots) = \dfrac{\varepsilon_2}{1 - \rho}\) of what surface 1 emits (a geometric series).
6. So surface 2 absorbs \(\dfrac{\varepsilon_1\varepsilon_2\sigma T_1^4}{1 - \rho}\) of surface 1's radiation.
7. By the same argument, surface 1 absorbs \(\dfrac{\varepsilon_1\varepsilon_2\sigma T_2^4}{1 - \rho}\) of surface 2's radiation.
8. The net flux is the difference: \(q = \dfrac{\varepsilon_1\varepsilon_2\sigma(T_1^4 - T_2^4)}{1 - \rho}\).
9. Expanding, \(1 - \rho = \varepsilon_1 + \varepsilon_2 - \varepsilon_1\varepsilon_2\).
10. Dividing top and bottom by \(\varepsilon_1\varepsilon_2\) gives the denominator \(1/\varepsilon_2 + 1/\varepsilon_1 - 1\).
:::

:::eg Back to double glazing. Glass has \(\varepsilon = 0.84\). A **low-emissivity coating** (a very thin metal-oxide film) can bring one inner face to \(\varepsilon = 0.10\). Find the U-value with the gap near 283 K, without and with the coating.
**Radiation across the gap.** Take the result for parallel surfaces above, \(q = \dfrac{\sigma(T_1^4 - T_2^4)}{1/\varepsilon_1 + 1/\varepsilon_2 - 1}\) per square metre, and divide by \(T_1 - T_2\) to get \(h_r\). When the two temperatures are close, \(T_1^4 - T_2^4 \approx 4T_m^3(T_1 - T_2)\), so

\[h_r \approx \frac{4\sigma T_m^3}{1/\varepsilon_1 + 1/\varepsilon_2 - 1}\]

Plain glass: \(4 \times 5.67\times10^{-8} \times 283^3 = 5.14\), divided by \(2/0.84 - 1 = 1.381\), gives \(h_r = 3.72\,\mathrm{W\,m^{-2}\,K^{-1}}\) [M1] [A1]

**Gap conductance** (conduction and radiation side by side): \(0.024/0.012 + 3.72 = 5.72\), so \(R_u = 0.175\) [M1]

\(\Sigma R_u = 0.13 + 0.005 + 0.175 + 0.005 + 0.04 = 0.355\), so \(U = 2.82\,\mathrm{W\,m^{-2}\,K^{-1}}\) [A1]

**With the coating:** the denominator becomes \(1/0.10 + 1/0.84 - 1 = 10.19\), so \(h_r = 0.504\). Gap conductance 2.50, \(\Sigma R_u = 0.579\), \(U = 1.73\,\mathrm{W\,m^{-2}\,K^{-1}}\) [A1]

**Check and decide.** The plain glazing now agrees with the measured figure. A coating far thinner than a hair cuts the loss by almost 40%, far more than a wider gap could. Filling the gap with argon (\(k = 0.016\)) as well lowers \(U\) to about 1.38.
:::

A **vacuum flask** attacks all three routes. The double wall has a vacuum between, so there is almost no conduction or convection across it. The facing walls are silvered, so \(\varepsilon\) is small and radiation is weak. The only routes left are the neck and the stopper, which are kept narrow and made from poor conductors.

:::eg A flask's two glass walls, area 0.10 m², face each other across a vacuum. The inner wall is at 90 °C and the outer at 20 °C. Find the radiation loss with \(\varepsilon = 0.90\) on both walls, and with silvering that gives \(\varepsilon = 0.03\).
\(T_1 = 363\,\mathrm{K}\), \(T_2 = 293\,\mathrm{K}\), and \(\sigma(T_1^4 - T_2^4) = 567\,\mathrm{W\,m^{-2}}\) [M1]

Unsilvered: \(q = 567/(2/0.90 - 1) = 464\,\mathrm{W\,m^{-2}}\), so \(\dot Q = 46\,\mathrm{W}\) [A1]

Silvered: \(q = 567/(2/0.03 - 1) = 8.6\,\mathrm{W\,m^{-2}}\), so \(\dot Q = 0.86\,\mathrm{W}\) [A1]

**Check.** Silvering cuts the loss about 54 times. With 46 W, a half-litre of tea would cool almost as fast as in a mug.
:::

:::story A flask for liquid air
James Dewar first showed his vacuum flask at the Royal Institution in London on Christmas Day 1892: two glass vessels, one inside the other, with a partial vacuum between them. He needed it to keep liquefied gases cold. The same design, with silvered walls, is in the flask that keeps your drink hot, and laboratories still call their liquid nitrogen containers "dewars".
:::

## Pipes and lagging

In a flat wall the area is the same at every depth. Round a pipe it grows as you move outwards, so the temperature does not fall in a straight line.

:::html
<figure class="fig small"><svg viewBox="0 0 330 208" role="img" aria-label="Cross section of a pipe of inner radius r1 and outer radius r2 wrapped in insulation of outer radius r3. Arrows point outwards in the radial direction. Radii are labelled from the centre."><circle class="f2 s-ink sw1" cx="130" cy="104" r="94"/><circle class="fm2 s-ink sw1" cx="130" cy="104" r="48"/><circle class="fp s-ink sw1" cx="130" cy="104" r="38"/><circle class="fi" cx="130" cy="104" r="2.8"/><path class="ln thin" d="M130 104L94.3 117" marker-end="url(#ahs)"/><path class="ln thin" d="M130 104L130 56" marker-end="url(#ahs)"/><path class="ln thin" d="M130 104L215.2 143.7" marker-end="url(#ahs)"/><text class="tl" x="116" y="102" text-anchor="middle">r₁</text><text class="tl" x="139" y="80">r₂</text><text class="tl" x="196" y="124" text-anchor="middle">r₃</text><path class="c1 sw2" d="M169.6 64.4L190.8 43.2" marker-end="url(#ahs)"/><path class="c1 sw2" d="M90.4 64.4L69.2 43.2" marker-end="url(#ahs)"/><path class="c1 sw2" d="M90.4 143.6L69.2 164.8" marker-end="url(#ahs)"/><path class="c1 sw2" d="M169.6 143.6L190.8 164.8" marker-end="url(#ahs)"/><text class="tl" x="130" y="128" text-anchor="middle">steam</text><path class="ln-m thin" d="M170 84L240 44"/><text class="tl" x="244" y="40">steel wall</text><path class="ln-m thin" d="M208 144L242 168"/><text class="tl" x="244" y="184">insulation</text></svg><figcaption>A lagged pipe seen end on. Heat flows outwards through shells whose area grows with the radius.</figcaption></figure>
:::

:::formula Thermal resistance of a cylindrical layer
\[R = \frac{\ln(r_2/r_1)}{2\pi k L_p}\]
\(r_1\) inner and \(r_2\) outer **radius** of the layer, \(k\) its conductivity, \(L_p\) the length of pipe (the subscript p keeps it apart from a wall thickness \(L\)). Convection at a surface of radius \(r\) adds \(R = \dfrac{1}{h\,2\pi r L_p}\).
:::

:::proof Why the logarithm appears
1. In steady conditions the same \(\dot Q\) crosses every cylindrical shell of radius \(r\).
2. The shell has area \(2\pi r L_p\), so Fourier's law reads \(\dot Q = -k(2\pi r L_p)\dfrac{\mathrm d\theta}{\mathrm dr}\).
3. Separate the variables: \(\mathrm d\theta = -\dfrac{\dot Q}{2\pi k L_p}\,\dfrac{\mathrm dr}{r}\).
4. Integrate from \(r_1\) (temperature \(\theta_1\)) to \(r_2\) (temperature \(\theta_2\)): \(\theta_2 - \theta_1 = -\dfrac{\dot Q}{2\pi k L_p}\ln\dfrac{r_2}{r_1}\).
5. So \(\theta_1 - \theta_2 = \dot Q \times \dfrac{\ln(r_2/r_1)}{2\pi k L_p}\), and the fraction is the thermal resistance.
:::

:::eg A steel steam pipe of inner radius 40 mm and outer radius 45 mm runs 10 m through a plant room at 20 °C. The steam is at 180 °C, and its resistance inside the pipe is negligible. Outside, \(h = 10\,\mathrm{W\,m^{-2}\,K^{-1}}\) (this includes radiation). Find the heat lost bare, and with 50 mm of mineral wool (\(k = 0.04\)) around it, and the temperature of the outside of the lagging.
**Bare.** Steel: \(R = \dfrac{\ln(45/40)}{2\pi \times 50 \times 10} = 3.7 \times 10^{-5}\,\mathrm{K\,W^{-1}}\). Outside: \(R = \dfrac1{10 \times 2\pi \times 0.045 \times 10} = 0.0354\,\mathrm{K\,W^{-1}}\). [M1]

\(\dot Q = \dfrac{180 - 20}{0.0354} = 4.52\,\mathrm{kW}\) [A1]

**Lagged.** The outer radius is now \(r_3 = 95\,\mathrm{mm}\).
Wool: \(R = \dfrac{\ln(95/45)}{2\pi \times 0.04 \times 10} = 0.297\). Outside: \(\dfrac1{10 \times 2\pi \times 0.095 \times 10} = 0.0168\). Total \(0.314\,\mathrm{K\,W^{-1}}\). [M1] [A1]

\(\dot Q = 160/0.314 = 509\,\mathrm{W}\) [A1]

Surface: \(\theta = 20 + 509 \times 0.0168 = 28.5\,\mathrm{°C}\) [A1]

**Decision.** Lagging saves about 4.0 kW and leaves a surface safe to touch. **Check:** the steel wall's resistance is about a thousandth of the outside film's, so leaving it out would change nothing.
:::

:::warn Radii, not diameters, inside the logarithm
\(\ln(r_2/r_1) = \ln(D_2/D_1)\), because the factor of 2 cancels, but a mix of a radius and a diameter does not cancel. Check that both numbers are the same kind.
:::

### When insulation makes it worse

Insulating a pipe adds conduction resistance but also makes the outer surface **bigger**, which lowers the convection resistance. For a thin wire or tube the second effect can win.

:::key Critical radius
For a cylinder with insulation of conductivity \(k\) and outside coefficient \(h\), heat loss is greatest when the outer radius is \(r_c = k/h\). Below \(r_c\), more insulation **increases** the heat loss; above it, more insulation reduces it.
:::

:::proof Why \(r_c = k/h\)
1. The resistance of insulation and outside film, per unit length, is \(R(r) = \dfrac{\ln(r/r_1)}{2\pi k} + \dfrac{1}{2\pi h r}\).
2. Differentiate: \(\dfrac{\mathrm dR}{\mathrm dr} = \dfrac{1}{2\pi k r} - \dfrac{1}{2\pi h r^2}\).
3. This is zero when \(\dfrac1k = \dfrac1{hr}\), so \(r = \dfrac kh\).
4. For smaller \(r\) the derivative is negative and for larger \(r\) it is positive, so \(R\) has a **minimum** at \(r = k/h\).
5. Minimum resistance means maximum heat loss.
:::

For mineral wool with \(h = 10\), \(r_c = 4\) mm: any lagged steam pipe is far bigger, so lagging always helps it. For plastic (\(k = 0.2\)) round a thin electric wire, \(r_c = 20\) mm: the plastic insulation actually helps the wire **shed** heat.

## Cooling with time: the lumped model

So far everything was steady. Now put a hot object in cooler air and ask how its temperature falls. If the object conducts heat well enough that it stays at nearly one temperature all through, you can treat it as a single "lump".

An energy balance: the rate at which the object loses stored energy equals the heat flow from its surface.

\[mc\frac{\mathrm d\theta}{\mathrm dt} = -hA(\theta - \theta_\infty)\]

:::formula Lumped cooling (or heating)
\[\theta - \theta_\infty = (\theta_0 - \theta_\infty)\,e^{-t/\tau} \qquad \tau = \frac{mc}{hA}\]
\(\theta_0\) starting temperature, \(\theta_\infty\) temperature of the surroundings, \(m\) mass, \(c\) specific heat capacity, \(A\) surface area, \(\tau\) the **time constant**.
:::

:::proof Solving the energy balance
1. Let \(\phi = \theta - \theta_\infty\), the excess temperature. \(\theta_\infty\) is constant, so \(\dfrac{\mathrm d\phi}{\mathrm dt} = \dfrac{\mathrm d\theta}{\mathrm dt}\).
2. The balance becomes \(\dfrac{\mathrm d\phi}{\mathrm dt} = -\dfrac{\phi}{\tau}\), with \(\tau = mc/(hA)\).
3. Separate: \(\dfrac{\mathrm d\phi}{\phi} = -\dfrac{\mathrm dt}{\tau}\).
4. Integrate: \(\ln\phi = -t/\tau + C_0\).
5. At \(t = 0\), \(\phi = \phi_0\), so \(C_0 = \ln\phi_0\).
6. Taking exponentials, \(\phi = \phi_0\,e^{-t/\tau}\).
:::

It is the same equation as a capacitor discharging through a resistor: \(mc\) plays the part of capacitance and \(1/(hA)\) of resistance, so \(\tau = RC\). After one time constant, the excess temperature has fallen to 37% of its start; after five it is under 1%.

:::def Biot number, \(Bi\)
The ratio of the resistance to conduction inside an object to the resistance to convection at its surface, \(Bi = hL_c/k\), where \(L_c = V/A\) is the **characteristic length** (volume over surface area). The lumped model is good when \(Bi < 0.1\).
:::

If \(Bi\) is small, heat moves through the inside easily compared with getting out, so the inside stays nearly uniform. For a sphere \(L_c = r/3\), for a long cylinder \(L_c = r/2\), and for a large flat plate cooled on both sides \(L_c\) is half its thickness.

:::eg A steel thermocouple bead, a sphere 1.0 mm in diameter (\(\rho = 7850\,\mathrm{kg\,m^{-3}}\), \(c = 470\,\mathrm{J\,kg^{-1}\,K^{-1}}\), \(k = 50\)), is put suddenly into hot gas with \(h = 100\,\mathrm{W\,m^{-2}\,K^{-1}}\). Is the lumped model valid? How long until its reading is within 1% of the change? Would it work for a wooden ball of diameter 100 mm in air with \(h = 10\)?
\(L_c = r/3 = 1.67 \times 10^{-4}\,\mathrm{m}\) and \(Bi = \dfrac{100 \times 1.67\times10^{-4}}{50} = 3.3 \times 10^{-4}\), far below 0.1: valid. [M1] [A1]

For a sphere, \(\dfrac{m}{A} = \rho L_c\), so \(\tau = \dfrac{\rho c L_c}{h} = \dfrac{7850 \times 470 \times 1.67\times10^{-4}}{100} = 6.15\,\mathrm{s}\) [M1] [A1]

Within 1% means \(e^{-t/\tau} = 0.01\), so \(t = \tau\ln 100 = 28.3\,\mathrm{s}\) [A1]

**Wooden ball:** \(L_c = 0.0167\,\mathrm{m}\), \(Bi = 10 \times 0.0167/0.12 = 1.4\). Not valid: the outside cools long before the middle. [B1]

**Check.** A smaller bead would respond faster, in proportion to its diameter. This is why fine thermocouples are used to follow quick temperature changes.
:::

:::eg A mug holds 0.30 kg of tea (\(c = 4180\)) at 90 °C in a room at 20 °C. The surface area that loses heat is 0.032 m² and the overall coefficient, including evaporation and radiation, is \(20\,\mathrm{W\,m^{-2}\,K^{-1}}\). The tea is stirred by its own convection, so it has one temperature. How long until it reaches a comfortable 60 °C?
\(\tau = \dfrac{mc}{hA} = \dfrac{0.30 \times 4180}{20 \times 0.032} = 1959\,\mathrm{s}\), which is 32.7 minutes [M1] [A1]

\(60 - 20 = (90 - 20)\,e^{-t/\tau}\), so \(t = \tau\ln\dfrac{70}{40}\) [M1]
\(= 1.10 \times 10^3\,\mathrm{s}\), about 18 minutes [A1]

**Check.** 60 °C is a little less than halfway down from 90 to 20, and the time is a bit more than half a time constant: consistent with \(e^{-0.56} = 0.57\).
:::

:::plot Cooling of the mug of tea, from 90 °C towards the room temperature of 20 °C. The time constant is 32.7 minutes.
--f "20+70*exp(-x/32.66)" --label "tea" --x 0 120 --y 0 110 --xlabel "time / min" --ylabel "θ / °C" --hline 20 --pt "18.3,60,60 °C at 18 min@ne" --pt "32.7,45.8,one time constant@ne" --legend tr --alt "An exponential decay that starts at 90 degrees, falls steeply at first, then levels off towards the 20 degree room temperature line."
:::

## Heat exchangers

A car radiator, a boiler, the condenser of a fridge and the oil cooler of an engine all pass heat from one fluid to another without mixing them.

:::def Heat exchanger
A device that transfers heat between two fluids at different temperatures, usually through a solid wall that keeps them apart.
:::

In a **parallel-flow** exchanger both fluids enter at the same end and travel the same way. In a **counter-flow** exchanger they enter at opposite ends and travel in opposite directions. (Car radiators use **cross-flow**, at right angles.)

Two equations govern it. First, the energy balance, with no heat lost to the outside:

\[\dot Q = \dot m_h c_h(\theta_{h,\text{in}} - \theta_{h,\text{out}}) = \dot m_c c_c(\theta_{c,\text{out}} - \theta_{c,\text{in}})\]

The product \(C = \dot m c\) (in \(\mathrm{W\,K^{-1}}\)) is the **heat capacity rate** of a stream. The stream with the smaller \(C\) changes temperature more.

Second, the rate of transfer through the wall. The temperature difference changes along the exchanger, so which difference should you use?

:::formula Log mean temperature difference (LMTD)
\[\dot Q = UA\,\Delta T_{lm} \qquad \Delta T_{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}\]
\(\Delta T_1\) and \(\Delta T_2\) are the temperature differences **between the two fluids at each end** of the exchanger. \(U\) is the overall heat transfer coefficient, built from the film resistances on both sides and the wall. If \(\Delta T_1 = \Delta T_2\), then \(\Delta T_{lm}\) equals that value.
:::

:::proof Why the logarithmic mean is right
1. Take counter-flow, with \(x\) measured as area \(A\) from the hot inlet, and \(\Delta = \theta_h - \theta_c\).
2. Over a small area \(\mathrm dA\) the heat passed is \(\mathrm d\dot Q = U\,\Delta\,\mathrm dA\).
3. The hot fluid loses it: \(\mathrm d\theta_h = -\mathrm d\dot Q/C_h\).
4. The cold fluid flows the other way, so moving in \(x\) its temperature also falls: \(\mathrm d\theta_c = -\mathrm d\dot Q/C_c\).
5. So \(\mathrm d\Delta = \mathrm d\theta_h - \mathrm d\theta_c = -\mathrm d\dot Q\left(\dfrac1{C_h} - \dfrac1{C_c}\right) = -\beta\,\mathrm d\dot Q\), with \(\beta = \dfrac1{C_h} - \dfrac1{C_c}\) constant.
6. Substitute step 2: \(\mathrm d\Delta = -\beta U\Delta\,\mathrm dA\), so \(\dfrac{\mathrm d\Delta}{\Delta} = -\beta U\,\mathrm dA\).
7. Integrate over the whole area: \(\ln(\Delta_2/\Delta_1) = -\beta U A\).
8. Integrate step 5 over the whole area too: \(\Delta_2 - \Delta_1 = -\beta\dot Q\).
9. Divide step 8 by step 7: \(\dfrac{\Delta_2 - \Delta_1}{\ln(\Delta_2/\Delta_1)} = \dfrac{\dot Q}{UA}\), which is the formula. Parallel flow works the same way with \(\beta = 1/C_h + 1/C_c\).
:::

:::eg An oil cooler takes 0.50 kg s⁻¹ of oil (\(c = 2000\,\mathrm{J\,kg^{-1}\,K^{-1}}\)) from 100 °C to 60 °C. Water (\(c = 4180\)) enters at 20 °C at 0.40 kg s⁻¹. Take \(U = 300\,\mathrm{W\,m^{-2}\,K^{-1}}\). Find the area needed with counter-flow and with parallel flow.
**Heat rate and water outlet.** \(\dot Q = 0.50 \times 2000 \times 40 = 40.0\,\mathrm{kW}\) [M1] [A1]

\(\theta_{c,\text{out}} = 20 + \dfrac{40\,000}{0.40 \times 4180} = 43.9\,\mathrm{°C}\) [A1]

**Counter-flow.** Hot inlet meets cold outlet: \(\Delta T_1 = 100 - 43.9 = 56.1\). Other end: \(\Delta T_2 = 60 - 20 = 40\). [M1]

\(\Delta T_{lm} = \dfrac{56.1 - 40}{\ln(56.1/40)} = 47.6\,\mathrm{K}\), so \(A = \dfrac{40\,000}{300 \times 47.6} = 2.80\,\mathrm{m^2}\) [A1]

**Parallel.** Inlets together: \(\Delta T_1 = 80\). Outlets together: \(\Delta T_2 = 60 - 43.9 = 16.1\). [M1]

\(\Delta T_{lm} = \dfrac{80 - 16.1}{\ln(80/16.1)} = 39.8\,\mathrm{K}\), so \(A = 3.35\,\mathrm{m^2}\) [A1]

**Decision.** Counter-flow needs about 16% less surface for the same duty, so it is smaller and cheaper. **Check:** the ordinary average of 56.1 and 40 is 48.0, close to 47.6, as it should be when the two differences are similar.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 392" role="img" aria-label="Two graphs of temperature against position along a heat exchanger. Parallel flow: oil falls from 100 to 60 degrees while water rises from 20 to 44; the gap shrinks from 80 to 16 degrees. Counter flow: oil falls from 100 to 60 while water, flowing the other way, goes from 44 at the oil inlet end down to 20; the gap changes only from 56 to 40 degrees."><text class="tl tb" x="170" y="16" text-anchor="middle">Parallel flow</text><path class="ax" d="M48 26L48 170"/><path class="ax" d="M48 170L308 170"/><path class="ax" d="M44 156.5L48 156.5"/><text class="ts" x="40" y="160.5" text-anchor="end">20</text><path class="ax" d="M44 102.5L48 102.5"/><text class="ts" x="40" y="106.5" text-anchor="end">60</text><path class="ax" d="M44 48.5L48 48.5"/><text class="ts" x="40" y="52.5" text-anchor="end">100</text><path class="c1 sw2" d="M48 48.5L56.3 52L64.7 55.4L73 58.5L81.3 61.5L89.7 64.4L98 67.1L106.3 69.6L114.7 72L123 74.3L131.3 76.5L139.7 78.6L148 80.5L156.3 82.4L164.7 84.1L173 85.8L181.3 87.4L189.7 88.9L198 90.3L206.3 91.6L214.7 92.9L223 94.1L231.3 95.2L239.7 96.3L248 97.4L256.3 98.3L264.7 99.3L273 100.1L281.3 101L289.7 101.8L298 102.5" marker-end="url(#ahs)"/><path class="c2 sw2 dash" d="M48 156.5L56.3 154.4L64.7 152.4L73 150.5L81.3 148.7L89.7 147L98 145.4L106.3 143.9L114.7 142.4L123 141.1L131.3 139.8L139.7 138.5L148 137.4L156.3 136.2L164.7 135.2L173 134.2L181.3 133.3L189.7 132.4L198 131.5L206.3 130.7L214.7 129.9L223 129.2L231.3 128.5L239.7 127.9L248 127.3L256.3 126.7L264.7 126.1L273 125.6L281.3 125.1L289.7 124.6L298 124.2" marker-end="url(#ahs)"/><text class="tl" x="173" y="76.8" text-anchor="middle">oil</text><text class="tl" x="173" y="153.2" text-anchor="middle">water</text><text class="tl" x="58" y="44.5">100</text><text class="tl" x="304" y="99.5">60</text><text class="tl" x="304" y="136.2">44</text><text class="tl tb" x="170" y="212" text-anchor="middle">Counter-flow</text><path class="ax" d="M48 222L48 366"/><path class="ax" d="M48 366L308 366"/><path class="ax" d="M44 352.5L48 352.5"/><text class="ts" x="40" y="356.5" text-anchor="end">20</text><path class="ax" d="M44 298.5L48 298.5"/><text class="ts" x="40" y="302.5" text-anchor="end">60</text><path class="ax" d="M44 244.5L48 244.5"/><text class="ts" x="40" y="248.5" text-anchor="end">100</text><path class="c1 sw2" d="M48 244.5L56.3 246.6L64.7 248.7L73 250.8L81.3 252.8L89.7 254.8L98 256.8L106.3 258.8L114.7 260.7L123 262.7L131.3 264.6L139.7 266.4L148 268.3L156.3 270.2L164.7 272L173 273.8L181.3 275.6L189.7 277.3L198 279.1L206.3 280.8L214.7 282.5L223 284.2L231.3 285.8L239.7 287.5L248 289.1L256.3 290.7L264.7 292.3L273 293.9L281.3 295.4L289.7 297L298 298.5" marker-end="url(#ahs)"/><path class="c2 sw2 dash" d="M298 352.5L289.7 351.6L281.3 350.7L273 349.7L264.7 348.8L256.3 347.8L248 346.9L239.7 345.9L231.3 344.9L223 343.9L214.7 342.9L206.3 341.9L198 340.9L189.7 339.8L181.3 338.8L173 337.7L164.7 336.6L156.3 335.5L148 334.4L139.7 333.3L131.3 332.2L123 331.1L114.7 329.9L106.3 328.7L98 327.6L89.7 326.4L81.3 325.2L73 323.9L64.7 322.7L56.3 321.5L48 320.2" marker-end="url(#ahs)"/><text class="tl" x="173" y="264.8" text-anchor="middle">oil</text><text class="tl" x="173" y="356.7" text-anchor="middle">water</text><text class="tl" x="58" y="240.5">100</text><text class="tl" x="304" y="297.5">60</text><text class="tl" x="56" y="336.2">44</text><text class="tl" x="304" y="354.5">20</text><text class="ts" x="170" y="386" text-anchor="middle">position along the exchanger</text></svg><figcaption>The oil cooler with the same inlet temperatures and the same heat transferred, computed along its length. Counter-flow keeps the temperature difference more even, and larger on average.</figcaption></figure>
:::

Counter-flow has a second, bigger advantage. In parallel flow the two outlets approach a common temperature, so the cold fluid can never leave hotter than the hot fluid leaves. In counter-flow it can, because the cold outlet meets the **hot inlet**. That is how a plate exchanger in a dairy recovers most of the heat from pasteurised milk to warm the milk coming in.

## Cooling electronics: heat sinks

A transistor wastes some power as heat in a tiny chip. If the chip gets too hot it fails. The heat must cross a chain of resistances to the air.

:::def Junction temperature, \(\theta_j\)
The temperature of the active part inside a semiconductor device. The data sheet gives the largest value it may reach.
:::

:::formula Heat sink chain
\[\theta_j = \theta_a + P\,(R_{jc} + R_{cs} + R_{sa})\]
\(P\) power dissipated (W), \(\theta_a\) air temperature, \(R_{jc}\) junction to case, \(R_{cs}\) case to sink (the thermal pad or grease), \(R_{sa}\) sink to air. All resistances in °C W⁻¹. Data sheets write temperatures as \(T_j\) and \(T_a\).
:::

:::eg A power transistor dissipates 12 W. Its data sheet gives \(R_{jc} = 1.5\) °C W⁻¹, and without a heat sink \(R_{ja} = 62\) °C W⁻¹ (junction to air). The pad gives \(R_{cs} = 0.5\). The air inside the enclosure is at 40 °C, and you want \(\theta_j \le 125\) °C. A supplier offers heat sinks with \(R_{sa}\) of 9.0 (small), 4.8 (medium) and 1.9 °C W⁻¹ (large). Choose one.
**Without a sink:** \(\theta_j = 40 + 12 \times 62 = 784\) °C. It would be destroyed in seconds. [B1]

**Largest allowed sink resistance:** \(R_{sa} \le \dfrac{125 - 40}{12} - (1.5 + 0.5) = 5.08\) °C W⁻¹ [M1] [A1]

**Choose the medium sink.** \(\theta_j = 40 + 12 \times (1.5 + 0.5 + 4.8) = 122\) °C. [B1]

The large sink would give 87 °C, but costs more and takes more space; the small one gives 172 °C and fails. [B1]

**Check.** The sink itself sits at \(40 + 12 \times 4.8 = 97.6\) °C: hot enough to burn a finger, so it needs a guard. A small fan would lower \(R_{sa}\) and widen the margin.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 200" role="img" aria-label="A chain from junction to air carrying 12 watts. Junction 121.6 degrees, then R jc 1.5 to the case at 103.6 degrees, then R cs 0.5 to the sink at 97.6 degrees, then R sa 4.8 to the air at 40 degrees. Above, a sketch of the chip bolted through a pad to a finned heat sink."><rect class="f2 s-ink sw1" x="120" y="16" width="7" height="34"/><rect class="f2 s-ink sw1" x="137" y="16" width="7" height="34"/><rect class="f2 s-ink sw1" x="154" y="16" width="7" height="34"/><rect class="f2 s-ink sw1" x="171" y="16" width="7" height="34"/><rect class="f2 s-ink sw1" x="188" y="16" width="7" height="34"/><rect class="f2 s-ink sw1" x="205" y="16" width="7" height="34"/><rect class="f2 s-ink sw1" x="222" y="16" width="7" height="34"/><rect class="f2 s-ink sw1" x="120" y="50" width="109" height="10"/><rect class="fa s-ink sw1" x="148" y="60" width="52" height="6"/><rect class="fi" x="150" y="66" width="48" height="20"/><text class="tl" x="108" y="34" text-anchor="end">heat sink</text><path class="ln-m thin" d="M112 30L118 30"/><text class="tl" x="240" y="66">pad</text><path class="ln-m thin" d="M202 63L236 63"/><text class="tl" x="240" y="84">chip</text><path class="ln-m thin" d="M200 79L236 79"/><path class="ln" d="M30 140L56.5 140"/><path class="ln" d="M96.5 140L123 140"/><rect class="f2 s-ink sw1" x="56.5" y="134" width="40" height="12"/><text class="tl" x="76.5" y="127" text-anchor="middle">R<tspan class="ts" dy="3">jc</tspan></text><text class="tl" x="76.5" y="162" text-anchor="middle">1.5</text><path class="ln" d="M123 140L149.5 140"/><path class="ln" d="M189.5 140L216 140"/><rect class="f2 s-ink sw1" x="149.5" y="134" width="40" height="12"/><text class="tl" x="169.5" y="127" text-anchor="middle">R<tspan class="ts" dy="3">cs</tspan></text><text class="tl" x="169.5" y="162" text-anchor="middle">0.5</text><path class="ln" d="M216 140L243 140"/><path class="ln" d="M283 140L310 140"/><rect class="f2 s-ink sw1" x="243" y="134" width="40" height="12"/><text class="tl" x="263" y="127" text-anchor="middle">R<tspan class="ts" dy="3">sa</tspan></text><text class="tl" x="263" y="162" text-anchor="middle">4.8</text><circle class="fi" cx="30" cy="140" r="2.8"/><text class="tl" x="30" y="180" text-anchor="middle">junction</text><text class="tl" x="30" y="196" text-anchor="middle">121.6 °C</text><circle class="fi" cx="123" cy="140" r="2.8"/><text class="tl" x="123" y="180" text-anchor="middle">case</text><text class="tl" x="123" y="196" text-anchor="middle">103.6 °C</text><circle class="fi" cx="216" cy="140" r="2.8"/><text class="tl" x="216" y="180" text-anchor="middle">sink</text><text class="tl" x="216" y="196" text-anchor="middle">97.6 °C</text><circle class="fi" cx="310" cy="140" r="2.8"/><text class="tl" x="310" y="180" text-anchor="middle">air</text><text class="tl" x="310" y="196" text-anchor="middle">40 °C</text></svg><figcaption>The heat from the chip passes through three resistances in series on its way to the air. Each takes a temperature step of P times its resistance.</figcaption></figure>
:::

A heat sink has fins because \(R_{sa} = 1/(hA)\) roughly: more area and a faster airflow both lower it. Fins too close together choke the natural convection between them, so more fins are not always better.

:::exam Setting out a heat question
- Draw the resistance chain first and label every temperature you know.
- Say whether a given temperature is of a **surface** or of the **air**. Surface temperatures need no surface resistance; air temperatures do.
- Keep resistances per square metre (\(\mathrm{m^2\,K\,W^{-1}}\)) apart from resistances of a whole object (\(\mathrm{K\,W^{-1}}\)).
- Use kelvin in every fourth power.
- State your assumptions: steady, one-dimensional, constant \(k\) and \(h\).
:::

:::eg Spot the error: a plate, area 0.25 m² and emissivity 0.80, is at 200 °C in a large room at 20 °C. Find the net radiation from one face.
A student wrote this.

Line 1: \(T = 200\), \(T_{sur} = 20\)

Line 2: \(\dot Q = 0.80 \times 5.67\times10^{-8} \times 0.25 \times (200^4 - 20^4)\)

Line 3: \(\dot Q = 18.1\,\mathrm{W}\)

**Line 1 is wrong: the temperatures were not converted to kelvin.** The substitution is therefore wrong [M0], and the answer earns [A0].

Correct working: \(T = 473\,\mathrm{K}\) and \(T_{sur} = 293\,\mathrm{K}\) [B1]

\(\dot Q = 0.80 \times 5.67\times10^{-8} \times 0.25 \times (473^4 - 293^4)\) [M1]

\(= 484\,\mathrm{W}\) [A1]

Check: the answer in °C was 27 times too small, and a plate at 200 °C that radiates 18 W would hardly warm your hand, which it clearly does.
:::

## Practice

:::try Practice
Q: A steel plate 20 mm thick and 0.50 m² in area has faces at 120 °C and 100 °C. Find the heat flow rate.
A: \(\dot Q = \dfrac{kA\,\Delta T}{L} = \dfrac{50 \times 0.50 \times 20}{0.020} = 25\,\mathrm{kW}\).
Q: An oven wall has 2.0 mm of steel, 60 mm of mineral wool and 1.0 mm of steel. The inner face is at 200 °C and the outer face at 40 °C. Find the heat flux.
A: \(\Sigma R_u = \dfrac{0.002}{50} + \dfrac{0.060}{0.04} + \dfrac{0.001}{50} = 1.500\), so \(q = \dfrac{160}{1.500} = 107\,\mathrm{W\,m^{-2}}\). The steel layers hardly count.
Q: A circuit board of area 0.060 m² is at 70 °C in air at 25 °C with \(h = 12\,\mathrm{W\,m^{-2}\,K^{-1}}\). Find the convective loss from that area.
A: \(\dot Q = hA\,\Delta T = 12 \times 0.060 \times 45 = 32.4\,\mathrm{W}\).
Q: A solid brick wall 215 mm thick (\(k = 0.6\)) has \(R_{si} = 0.13\) and \(R_{se} = 0.04\). Find its U-value, and the U-value after adding 60 mm of polystyrene foam (\(k = 0.033\)) outside.
A: \(\Sigma R_u = 0.13 + 0.215/0.6 + 0.04 = 0.528\), so \(U = 1.89\,\mathrm{W\,m^{-2}\,K^{-1}}\). Adding \(0.060/0.033 = 1.82\) gives \(\Sigma R_u = 2.35\) and \(U = 0.426\).
Q: A black water tank of surface area 1.2 m² and emissivity 0.90 is at 80 °C in surroundings at 15 °C. Find its net radiation loss.
A: \[\dot Q = 0.90 \times 5.67\times10^{-8} \times 1.2 \times (353^4 - 288^4)\]
\(= 530\,\mathrm{W}\).
Q: A copper block of mass 0.50 kg (\(c = 385\)) with surface area 0.025 m² cools from 80 °C in air at 20 °C with \(h = 20\). Find the time constant and the time to reach 30 °C.
A: \(\tau = \dfrac{0.50 \times 385}{20 \times 0.025} = 385\,\mathrm{s}\). Then \(t = \tau\ln\dfrac{60}{10} = 690\,\mathrm{s}\).
Q: In a counter-flow exchanger the hot fluid falls from 80 °C to 50 °C and the cold rises from 15 °C to 35 °C. \(UA = 400\,\mathrm{W\,K^{-1}}\). Find the heat rate.
A: \(\Delta T_1 = 80 - 35 = 45\) and \(\Delta T_2 = 50 - 15 = 35\). \(\Delta T_{lm} = \dfrac{10}{\ln(45/35)} = 39.8\,\mathrm{K}\), so \(\dot Q = 400 \times 39.8 = 15.9\,\mathrm{kW}\).
Q: A voltage regulator dissipates 5.0 W, with \(R_{jc} = 3.0\), \(R_{cs} = 0.4\) and \(R_{sa} = 12\) °C W⁻¹, in air at 35 °C. Find the junction temperature.
A: \(\theta_j = 35 + 5.0 \times (3.0 + 0.4 + 12) = 112\) °C.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by a U-value, and explain why the U-values of two layers cannot be added to find the U-value of both together.
A: The heat flow rate through one square metre per kelvin of temperature difference between the two sides [B1]. Layers in series add their thermal resistances [B1], and U is the reciprocal of total resistance, so adding U-values would add conductances, which applies only to parallel routes [B1].
Q: [5 marks] ★ A window pane 6.0 mm thick and 2.0 m² has surfaces at 9 °C and 7 °C. (a) Calculate the heat flow rate. (b) The room air is at 20 °C and the outside air at 0 °C. Calculate the heat flow rate using \(R_{si} = 0.13\) and \(R_{se} = 0.04\), and say whether the surface temperatures in (a) can belong to these air temperatures.
H: For (b), add the glass resistance \(L/k\) to the two surface resistances.
A: (a) \(\dot Q = \dfrac{0.8 \times 2.0 \times 2}{0.0060}\) [M1] \(= 533\,\mathrm{W}\) [A1]

(b) \(\Sigma R_u = 0.13 + 0.0075 + 0.04 = 0.178\) [M1], so \(\dot Q = \dfrac{2.0 \times 20}{0.178} = 225\,\mathrm{W}\) [A1]

They cannot: to carry 533 W, the two air films alone would need a difference of about 45 K, more than the 20 K available [B1].
Q: [7 marks] ★★ A ceiling below a cold loft has a total resistance of \(0.40\,\mathrm{m^2\,K\,W^{-1}}\). A householder lays 270 mm of mineral wool (\(k = 0.040\)) on it. The ceiling area is 45 m², the average temperature difference over the heating season is 11 K and the season lasts 5000 hours. Calculate the U-values before and after, and the energy saved in a season in kWh.
H: Energy in kWh is power in kW multiplied by hours.
A: Before: \(U = 1/0.40 = 2.50\,\mathrm{W\,m^{-2}\,K^{-1}}\) [B1]

Wool: \(R_u = 0.270/0.040 = 6.75\), total \(7.15\) [M1], \(U = 0.140\) [A1]

Saving in power: \((2.50 - 0.140) \times 45 \times 11\) [M1]
\(= 1.17\,\mathrm{kW}\) [A1]

Energy: \(1.168 \times 5000 = 5.84 \times 10^3\,\mathrm{kWh}\) [M1] [A1]
Q: [8 marks] ★★ A copper pipe of outer radius 30 mm carries water at 90 °C through air at 20 °C, for 20 m. Take \(h = 8\,\mathrm{W\,m^{-2}\,K^{-1}}\) on any outer surface. Ignore the resistances of the water film and the copper. Calculate the heat loss bare, and with 30 mm of foam (\(k = 0.033\)). Find the outer surface temperature of the foam.
H: The foam's outer radius is 60 mm.
H: The surface temperature is the air temperature plus \(\dot Q\) times the outer film resistance.
A: Bare: \(R = \dfrac1{8 \times 2\pi \times 0.030 \times 20} = 0.0332\,\mathrm{K\,W^{-1}}\) [M1], so \(\dot Q = 70/0.0332 = 2.11\,\mathrm{kW}\) [A1]

Foam: \(\dfrac{\ln(60/30)}{2\pi \times 0.033 \times 20} = 0.167\) [M1] [A1]
Outer film: \(\dfrac1{8 \times 2\pi \times 0.060 \times 20} = 0.0166\). Total \(0.184\) [M1], \(\dot Q = 70/0.184 = 381\,\mathrm{W}\) [A1]

Surface: \(20 + 381 \times 0.0166\) [M1] \(= 26.3\) °C [A1]
Q: [7 marks] ★★ A metal cabinet surface of 0.80 m² is at 60 °C in a large room at 20 °C, with \(h = 6\,\mathrm{W\,m^{-2}\,K^{-1}}\). Find the total heat loss when it is painted (\(\varepsilon = 0.90\)) and when it is polished (\(\varepsilon = 0.10\)). Suggest which finish to use on a cabinet that must shed heat.
H: Add convection and radiation: they are side by side.
A: Convection: \(6 \times 0.80 \times 40 = 192\,\mathrm{W}\) [M1] [A1]

Painted radiation:
\[0.90 \times 5.67\times10^{-8} \times 0.80 \times (333^4 - 293^4)\] [M1]
\(= 201\,\mathrm{W}\) [A1], total 393 W [A1]

Polished: radiation \(22\,\mathrm{W}\), total 214 W [A1]

Paint it: the painted cabinet loses almost twice as much, because radiation is as important as convection here [B1].
Q: [10 marks] ★★★ A heat recovery exchanger heats water (\(c = 4180\)) flowing at 0.80 kg s⁻¹ from 20 °C using oil (\(c = 2200\)) flowing at 1.2 kg s⁻¹ that falls from 150 °C to 70 °C. Take \(U = 350\,\mathrm{W\,m^{-2}\,K^{-1}}\). (a) Find the heat rate and the water outlet temperature. (b) Explain why parallel flow cannot do this job. (c) Find the area for counter-flow.
H: Compare the water outlet temperature with the oil outlet temperature.
A: (a) \(\dot Q = 1.2 \times 2200 \times 80\) [M1] \(= 211\,\mathrm{kW}\) [A1]

\(\theta_{c,\text{out}} = 20 + \dfrac{211\,200}{0.80 \times 4180}\) [M1] \(= 83.2\) °C [A1]

(b) The water must leave hotter (83 °C) than the oil leaves (70 °C) [B1]; in parallel flow the two outlets cannot cross, so this is impossible [B1]

(c) \(\Delta T_1 = 150 - 83.2 = 66.8\), \(\Delta T_2 = 70 - 20 = 50\) [M1]
\(\Delta T_{lm} = \dfrac{66.8 - 50}{\ln(66.8/50)} = 58.0\,\mathrm{K}\) [A1]

\(A = \dfrac{211\,200}{350 \times 58.0}\) [M1] \(= 10.4\,\mathrm{m^2}\) [A1]
Q: [9 marks] ★★★ Two identical transistors, each dissipating 8.0 W, are mounted on one aluminium heat sink of mass 0.25 kg (\(c = 900\)). For each, \(R_{jc} = 1.2\) and \(R_{cs} = 0.60\) °C W⁻¹. The air is at 45 °C and \(\theta_j \le 120\) °C. (a) Find the largest allowed \(R_{sa}\). (b) With \(R_{sa} = 3.0\), find the sink and junction temperatures. (c) Estimate how long, after switching on from 45 °C, the sink takes to make 99% of its temperature rise.
H: The sink carries the heat of both transistors, 16 W.
H: Each junction sits above the sink by 8.0 W times its own two resistances.
A: (a) Junction: \(\theta_j = 45 + 16R_{sa} + 8.0 \times 1.8\) [M1], so \(16R_{sa} \le 120 - 45 - 14.4\) [M1] and \(R_{sa} \le 3.79\) °C W⁻¹ [A1]

(b) Sink: \(45 + 16 \times 3.0 = 93\) °C [A1]; junction: \(93 + 14.4 = 107\) °C [A1]

(c) Lumped sink: \(\tau = mcR_{sa} = 0.25 \times 900 \times 3.0\) [M1] \(= 675\,\mathrm{s}\) [A1]
99% means \(t = \tau\ln 100\) [M1] \(= 3.11 \times 10^3\,\mathrm{s}\), about 52 minutes [A1]
:::

:::try Stretch for A*
Q: [8 marks] ★★★ A pond is at 0 °C and the air above it stays at −10 °C, so the top of the ice is at −10 °C. Ice grows downwards. Its thickness is \(s\). Latent heat of fusion \(L_f = 3.34 \times 10^5\,\mathrm{J\,kg^{-1}}\), density of ice \(917\,\mathrm{kg\,m^{-3}}\), \(k = 2.2\). Show that \(s^2 = 2k\,\Delta T\,t/(\rho L_f)\), and find the time for 100 mm of ice and for 200 mm.
H: The heat conducted up through ice of thickness \(s\), per square metre, is \(k\,\Delta T/s\).
H: That heat comes from water freezing at the bottom: in time \(\mathrm dt\) a layer \(\mathrm ds\) freezes, releasing \(\rho L_f\,\mathrm ds\) per square metre.
H: Set the two equal and separate the variables.
A: Per square metre: \(\dfrac{k\,\Delta T}{s} = \rho L_f \dfrac{\mathrm ds}{\mathrm dt}\) [M1] [A1]

Separate: \(s\,\mathrm ds = \dfrac{k\,\Delta T}{\rho L_f}\mathrm dt\) [M1], integrate from \(s = 0\) at \(t = 0\): \(s^2 = \dfrac{2k\,\Delta T\,t}{\rho L_f}\) [A1]

For 100 mm: \(t = \dfrac{917 \times 3.34\times10^5 \times 0.10^2}{2 \times 2.2 \times 10}\) [M1] \(= 6.96 \times 10^4\,\mathrm{s}\), about 19 hours [A1]

For 200 mm the time is four times as long, about 77 hours [M1] [A1], because \(t \propto s^2\).
Q: [7 marks] ★★★ A flat spacecraft panel faces the Sun. It absorbs the fraction \(\alpha\) of sunlight, with intensity \(G = 1360\,\mathrm{W\,m^{-2}}\), on one face and radiates from **both** faces with emissivity 0.85 into space (take space as 0 K). Find its steady temperature with a dark coating, \(\alpha = 0.90\), and with a white paint, \(\alpha = 0.25\). Which would you choose for a panel holding batteries that work between −10 °C and 40 °C?
H: In the steady state, power absorbed per square metre equals power radiated per square metre.
H: There are two radiating faces.
A: \(\alpha G = 2\varepsilon\sigma T^4\) [M1], so \(T = \left(\dfrac{\alpha G}{2\varepsilon\sigma}\right)^{1/4}\) [A1]

Dark: \(T = \left(\dfrac{1224}{9.64\times10^{-8}}\right)^{1/4} = 336\,\mathrm{K} = 63\) °C [M1] [A1]

White: \(T = 244\,\mathrm{K} = -29\) °C [A1]

Neither suits the batteries: the dark coating is too hot and the white too cold [B1]. A coating with \(\alpha\) between them, or part of each, or a heater, is needed [B1].
:::

## Quick quiz

:::quiz
? A wall layer's thickness is doubled. What happens to its thermal resistance?
+ it doubles
- it halves
- it stays the same
- it becomes four times as large
> \(R = L/(kA)\) is proportional to thickness.
? Which gives the lowest U-value?
- a single pane of 4 mm glass in the frame
- two panes with a wide gap that lets air circulate
+ two panes, one coated, with a gas-filled gap
- two panes touching each other with no gap
> The coating cuts radiation and the gap, kept narrow enough not to convect, cuts conduction.
? In \(\dot Q = \varepsilon\sigma A(T^4 - T_{sur}^4)\), the temperatures must be
- in °C, because differences are the same
+ in kelvin, because they are raised to a power
- in either unit, provided both match
- in °C, after adding 273 to the answer
> Differences of fourth powers are not the same in °C and K.
? Heat flows through two layers in series. Which layer has the larger temperature drop?
- the thinner one, always
- the one with the higher conductivity
+ the one with the larger thermal resistance
- both have the same drop
> The same heat flows through each, and \(\Delta T = \dot Q R\).
? When is the lumped cooling model reasonable?
- when the object is very large and a poor conductor
- when \(h\) is very large compared with \(k/L_c\)
+ when the Biot number \(hL_c/k\) is below about 0.1
- when the time constant is longer than one hour
> A small Biot number means temperature differences inside are small.
? Why does counter-flow usually need less area than parallel flow?
- it moves the fluids faster
+ it gives a larger mean temperature difference
- it has a higher overall heat transfer coefficient
- it loses less heat to the surroundings
> For the same inlet and outlet temperatures, the log mean difference is larger in counter-flow.
? A thin electric wire is wrapped in plastic. Its outer radius stays below the critical radius. Compared with the bare wire, it
- stays at the same temperature, as plastic is an insulator
- runs hotter, because plastic traps the heat
+ runs cooler, because the larger surface sheds more heat
- melts, because plastic has a low conductivity
> Below \(r_c = k/h\), extra insulation increases the heat loss.
? Which change lowers the junction temperature of a transistor the most, if \(R_{jc} = 1\), \(R_{cs} = 0.5\) and \(R_{sa} = 10\) °C W⁻¹?
+ fitting a fan that halves \(R_{sa}\)
- using a better pad that halves \(R_{cs}\)
- choosing a case with half the \(R_{jc}\)
- painting the board around the chip
> The largest resistance in a series chain is the one worth reducing.
:::

:::checklist What you can now do
- [ ] I can use Fourier's law and thermal resistance for plane walls with layers in series and in parallel.
- [ ] I can use \(\dot Q = hA(\theta_s - \theta_\infty)\) and find the U-value of a wall or window.
- [ ] I can find temperatures through a wall and check for condensation against the dew point.
- [ ] I can find radiation exchange with \(\varepsilon\sigma A(T^4 - T_{sur}^4)\), including between two surfaces and with a coating.
- [ ] I can analyse a lagged pipe with \(R = \ln(r_2/r_1)/(2\pi kL_p)\) and use the critical radius.
- [ ] I can predict cooling with a lumped model and time constant, and check it with the Biot number.
- [ ] I can explain a heat exchanger and use \(\dot Q = UA\,\Delta T_{lm}\) for parallel and counter-flow.
- [ ] I can choose cooling for a component from thermal resistances in °C W⁻¹.
:::

## Limits of the model

This chapter assumed one-dimensional, steady heat flow and constant \(k\), \(h\) and \(\varepsilon\). Real buildings have corners, ties and window frames where heat spreads in two and three dimensions. In a first-year course you will find \(h\) from correlations using the Reynolds, Nusselt and Prandtl numbers, solve transient conduction in solids where the Biot number is large, and model radiation between surfaces that see each other only partly (view factors). Heat exchangers also foul: a layer of scale adds resistance over months, so designers allow spare area.

:::recap
- Heat flows by conduction, convection and radiation, from hot to cold.
- Conduction: \(\dot Q = kA\,\Delta T/L\). Resistance: \(R = L/(kA)\), or \(1/(hA)\) for convection.
- Series resistances add; parallel routes add their conductances.
- Buildings: \(U = 1/(R_{si} + \Sigma L/k + R_{cavity} + R_{se})\) and \(\dot Q = UA\,\Delta T\). Never add U-values.
- Temperature drops are in proportion to resistances. Condensation is a risk where a surface reached by moist air is below the dew point.
- Radiation: \(\dot Q = \varepsilon\sigma A(T^4 - T_{sur}^4)\) with kelvin. Low emissivity (silvering, coatings) cuts it.
- Cylinders: \(R = \ln(r_2/r_1)/(2\pi kL_p)\); critical radius \(k/h\).
- Lumped cooling: \(\tau = mc/(hA)\), valid for \(Bi = hL_c/k < 0.1\).
- Heat exchangers: \(\dot Q = \dot m c\,\Delta\theta = UA\,\Delta T_{lm}\); counter-flow beats parallel.
- Electronics: \(\theta_j = \theta_a + P(R_{jc} + R_{cs} + R_{sa})\).
:::

:::links Learn more online
- watch: [Heat transfer](https://efficientengineer.com/heat-transfer/) · The Efficient Engineer · short animated explanations of the three modes
- watch: [Heat transfer screencasts](https://learncheme.com/screencasts/heat-transfer/) · LearnChemE · worked problems on conduction, convection, radiation and exchangers
- practise: [Isaac Science](https://isaacscience.org/) · thermal physics problems with hints
- read: [The Engineering ToolBox](https://www.engineeringtoolbox.com/) · tables of conductivities, emissivities and heat transfer coefficients
- explore: [Energy forms and changes](https://phet.colorado.edu/en/simulations/energy-forms-and-changes) · PhET · watch energy move as objects heat and cool
Links checked 23 December 2026.
:::

Next: [Energy systems and sustainability](#eng.energy)

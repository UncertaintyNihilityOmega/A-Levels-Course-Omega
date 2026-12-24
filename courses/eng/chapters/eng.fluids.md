@chapter eng.fluids
@title Fluid mechanics: pressure, continuity and Bernoulli
@level a2
@paper First-year degree: thermofluids · BTEC Unit 1 (B3)
@time 8–10 hours
@summary Water behind a dam, oil in a car's brakes and air over a wing all obey a few rules. You will find the pressure in a fluid at rest and the force it puts on walls and hulls, then follow a moving fluid with continuity and Bernoulli's equation to measure flow rates and airspeeds.

:::why
Every water supply, ship, aircraft, hydraulic digger and engine cooling system is a fluid problem. Civil engineers size dams from the force of still water. Mechanical engineers size pipes and pumps from the speed of moving water. Pilots read their airspeed from a pressure difference. All of it grows from the ideas in this chapter.
:::

## Before you start

You need density, pressure and upthrust from [Forces, density and pressure](#phys.forces), absolute temperature and gas pressure from [Ideal gases](#phys.gases), moments from [Statics: forces, moments and free-body diagrams](#eng.statics) and simple integrals from [Integration](#math.p1.integ).

:::try Warm-up
Q: (#phys.forces) A steel block has a volume of \(0.0020\,\mathrm{m^3}\) and a density of \(7850\,\mathrm{kg\,m^{-3}}\). Find its weight.
A: Mass \(= \rho V = 7850 \times 0.0020 = 15.7\,\mathrm{kg}\), so weight \(= 15.7 \times 9.81 = 154\,\mathrm{N}\).
Q: (#phys.forces) A person weighing 600 N stands on one foot of area \(0.015\,\mathrm{m^2}\). Find the pressure on the floor.
A: \(p = \dfrac{F}{A} = \dfrac{600}{0.015} = 40\,000\,\mathrm{Pa} = 40\,\mathrm{kPa}\).
Q: (#math.p1.integ) Evaluate \(\displaystyle\int_0^3 y^2\,\mathrm dy\).
A: \(\left[\dfrac{y^3}{3}\right]_0^3 = 9\).
:::

## Fluids and pressure

:::def Fluid
A substance that flows and keeps on deforming while a shear force acts on it, however small the force. Liquids and gases are fluids.
:::

A solid can hold a shear force: push sideways on a table top and it deforms a little, then stops. A fluid cannot. Push sideways on the surface of water and it simply flows. So a fluid **at rest** can have no shear forces inside it. The only force it can put on a surface is a push at right angles to it.

:::def Pressure
The normal force per unit area that a fluid exerts on a surface: \(p = F/A\). Its unit is the pascal, \(1\,\mathrm{Pa} = 1\,\mathrm{N\,m^{-2}}\). It is a scalar: at one point in a fluid at rest it pushes equally in all directions.
:::

Pressures are often large numbers of pascals, so you will meet kilopascals (\(1\,\mathrm{kPa} = 1000\,\mathrm{Pa}\)), megapascals (\(1\,\mathrm{MPa} = 1\,\mathrm{N\,mm^{-2}}\)) and the bar (\(1\,\mathrm{bar} = 100\,\mathrm{kPa}\), close to the pressure of the atmosphere). This course takes atmospheric pressure as \(101\,\mathrm{kPa}\), water as \(\rho = 1000\,\mathrm{kg\,m^{-3}}\) and air as \(\rho = 1.20\,\mathrm{kg\,m^{-3}}\), unless a question says otherwise. These are typical values.

A liquid is almost **incompressible**: squeeze it hard and its volume hardly changes, so its density stays constant. A gas squeezes easily. At low speeds and small pressure changes, though, air behaves almost as if it were incompressible too, and you may treat it that way.

### Pascal's principle and the hydraulic lift

:::def Pascal's principle
A change of pressure applied to an enclosed fluid at rest is passed on undiminished to every part of the fluid and to the walls of its container.
:::

This is the idea behind the brakes of a car, a hydraulic press and the arm of an excavator. Push a small piston and the pressure in the oil rises everywhere. A large piston then feels the same pressure over a much bigger area, so it pushes with a much bigger force.

:::html
<figure class="fig small"><svg viewBox="0 0 330 190" role="img" aria-label="Two cylinders of oil joined by a pipe at the bottom. A small piston of area a on the left is pushed down with force f. A large piston of area A on the right carries the load and pushes up with force F."><path class="fm2" d="M50 90L80 90L80 150L170 150L170 90L290 90L290 174L50 174Z"/><path class="ln thick" d="M50 58L50 174L290 174L290 58"/><path class="ln thick" d="M80 58L80 150L170 150L170 58"/><rect class="f2 s-ink sw1" x="52" y="80" width="26" height="10"/><rect class="f2 s-ink sw1" x="172" y="80" width="116" height="10"/><path class="c1 sw2" d="M65 30L65 76" marker-end="url(#ahs)"/><text class="tl" x="76" y="44">f</text><path class="c3 sw2" d="M230 76L230 24" marker-end="url(#ahs)"/><text class="tl" x="241" y="38">F</text><text class="tl" x="125" y="166" text-anchor="middle">oil, pressure p</text><text class="tl" x="96" y="76">area a</text><text class="tl" x="284" y="70" text-anchor="end">area A</text></svg><figcaption>A hydraulic lift. The same pressure acts on both pistons, so the force on each is in proportion to its area.</figcaption></figure>
:::

:::key Hydraulic force
\[p = \frac{f}{a} = \frac{F}{A} \qquad\text{so}\qquad F = f\,\frac{A}{a}\]
\(f\) and \(a\) belong to the small piston, \(F\) and \(A\) to the large one. For round pistons the area ratio is the **square** of the diameter ratio.
:::

A lift multiplies force, but it cannot multiply energy. The oil pushed out of the small cylinder has to go somewhere, so the small piston must move a long way for every short rise of the big one:

\[a\,s_{\text{small}} = A\,s_{\text{big}} \qquad\Rightarrow\qquad f\,s_{\text{small}} = F\,s_{\text{big}}\]

The work put in equals the work got out (minus friction, which this model ignores).

:::eg A garage lift raises a car and platform of total mass 1500 kg. The large piston is 200 mm in diameter. A mechanic can push the small piston with up to 400 N through a lever. Is a 30 mm small piston suitable for raising the car 0.50 m, and how far must it travel?
**Load.** \(F = 1500 \times 9.81 = 14\,715\,\mathrm{N}\) [B1]

**Force needed on the small piston.** The areas are in the ratio of the diameters squared:
\[f = F\left(\frac{d}{D}\right)^2 = 14\,715 \times \left(\frac{30}{200}\right)^2 = 331\,\mathrm{N}\] [M1] [A1]

**Travel.** Volumes of oil match, so \(s_{\text{small}} = 0.50 \times \left(\dfrac{200}{30}\right)^2 = 22.2\,\mathrm{m}\) [M1] [A1]

**Check the energy.** Work in \(= 331 \times 22.2 = 7358\,\mathrm{J}\). Work out \(= 14\,715 \times 0.50 = 7358\,\mathrm{J}\). They agree, as they must.

**Decision.** 331 N is within the 400 N available, so the 30 mm piston works. With a 0.10 m stroke it takes about 222 strokes. A 20 mm piston would need only 147 N but 500 strokes, so the 30 mm one is the better choice. [B1]
:::

Real systems use a pump with non-return valves so that each stroke adds oil and none flows back.

## Pressure and depth

Dive to the bottom of a swimming pool and you feel the pressure on your ears. The water above you has weight, and something has to hold it up.

:::formula Pressure at depth h
\[p = p_{\text{atm}} + \rho g h\]
\(p\) is the pressure at depth \(h\) below a free surface open to the air, \(p_{\text{atm}}\) the atmospheric pressure, \(\rho\) the density of the liquid and \(g = 9.81\,\mathrm{m\,s^{-2}}\). Valid for a liquid of constant density at rest.
:::

:::proof Why pressure grows by \(\rho g h\)
Take a column of liquid of cross-section \(A\) that reaches from the surface down to depth \(h\), and look at its vertical equilibrium.

The air pushes down on its top with \(p_{\text{atm}}A\).

Its own weight acts down: \(\rho (Ah) g\).

The liquid below pushes up on its base with \(pA\), where \(p\) is the pressure at depth \(h\).

The pushes on its curved side are horizontal, so they have no vertical part.

So \(pA = p_{\text{atm}}A + \rho g h A\), and dividing by \(A\) gives \(p = p_{\text{atm}} + \rho g h\).
:::

The shape of the container does not appear. The pressure 2 m down in a narrow tube is the same as 2 m down in a lake. Two useful facts follow.

:::key Levels in a fluid at rest
- All points at the same level in one connected body of liquid are at the same pressure.
- Going **down** through a fluid, the pressure rises by \(\rho g \Delta h\). Going **up**, it falls by the same amount.
:::

### Gauge and absolute pressure

A tyre gauge reads zero on a flat tyre, yet the air inside still pushes with the pressure of the atmosphere. Most instruments measure how far a pressure is **above** the atmosphere.

:::def Gauge pressure
The pressure measured relative to the atmosphere: \(p_{\text{gauge}} = p_{\text{abs}} - p_{\text{atm}}\). It is zero at a free surface open to the air and can be negative (a partial vacuum).
:::

:::def Absolute pressure
The pressure measured from a perfect vacuum: \(p_{\text{abs}} = p_{\text{gauge}} + p_{\text{atm}}\). It can never be negative.
:::

So in liquid \(p_{\text{gauge}} = \rho g h\) and \(p_{\text{abs}} = p_{\text{atm}} + \rho g h\). Use gauge pressure for forces on walls, where the atmosphere pushes on both sides and cancels. Use absolute pressure for the gas laws (as in [Ideal gases](#phys.gases)) and whenever a question is about boiling or a vacuum.

:::warn Never mix the two
Pick gauge or absolute at the start of a calculation and use it for every pressure in that calculation. Adding atmospheric pressure to one side of an equation and not the other is one of the most common slips in fluids.
:::

:::eg A diver works 12 m below the surface of the sea (sea water \(\rho = 1025\,\mathrm{kg\,m^{-3}}\)). Find the gauge and absolute pressure there.
\[p_{\text{gauge}} = \rho g h = 1025 \times 9.81 \times 12 = 120\,663\,\mathrm{Pa} = 121\,\mathrm{kPa}\] [M1] [A1]

\[p_{\text{abs}} = p_{\text{atm}} + p_{\text{gauge}} = 101 + 120.7 = 222\,\mathrm{kPa}\] [A1]

**Check.** Every 10 m of water adds about one atmosphere (100 kPa), so 12 m should add a little over one atmosphere. It does.
:::

:::eg A shower head is 6.0 m below the water surface in a house's cold-water tank. The shower's data sheet asks for at least 100 kPa (gauge) at the shower head. Is the tank high enough?
**Still water** (no flow, so no losses): \(p = \rho g h = 1000 \times 9.81 \times 6.0 = 58.9\,\mathrm{kPa}\) [M1] [A1]

**Head needed** for 100 kPa: \(h = \dfrac{p}{\rho g} = \dfrac{100\,000}{1000 \times 9.81} = 10.2\,\mathrm{m}\) [M1] [A1]

**Decision.** No. The tank would need to be about 10.2 m above the head, so fit a shower pump (or choose a shower designed for low pressure). Friction in the pipes would only make the pressure lower still while water flows. [B1]
:::

Engineers often give a pressure as a **head**: the height of liquid that would produce it, \(h = p/(\rho g)\). A head of 10.2 m of water is the same pressure as 100 kPa.

### Barometers

Fill a long tube with mercury, turn it upside down into a dish of mercury, and the column falls until it stands about 76 cm high. The space above it is almost a vacuum. The atmosphere pushing down on the dish is what holds the column up.

:::def Barometer
An instrument that measures atmospheric pressure from the height \(h\) of a liquid column with a vacuum above it: \(p_{\text{atm}} = \rho g h\).
:::

For mercury (\(\rho = 13\,600\,\mathrm{kg\,m^{-3}}\)), \(h = \dfrac{101\,000}{13\,600 \times 9.81} = 0.757\,\mathrm{m}\). For water the same calculation gives 10.3 m. That is why a pump at the top of a well cannot **suck** water up more than about 10 m: the atmosphere is doing the pushing, and it has only that much to give. In practice it is less, because water starts to boil when its absolute pressure falls to its vapour pressure (about 2.3 kPa at 20 °C).

### Manometers

:::def Manometer
A U-shaped tube containing liquid, used to measure a pressure or a pressure difference from the difference in levels in its two limbs.
:::

A manometer needs no electronics, and it shows the rule \(\rho g h\) at work. Read one by **walking through the tube**: start at one end, add \(\rho g \Delta h\) each time you go down, subtract it each time you go up, and finish at the other end.

:::eg A U-tube containing water is connected to a gas pipe at one end and open to the air at the other. The water in the open limb stands 85 mm higher than in the limb joined to the pipe. Find the gauge pressure of the gas.
Start in the gas. Gas is so light that its own \(\rho g h\) can be ignored, so the pressure at the lower water surface equals \(p_{\text{gas}}\).

Go down the pipe limb, round the bend and back up to the same level: the pressure is the same there. Then go up 85 mm of water to the open surface, which is at zero gauge pressure: [M1]
\[p_{\text{gas}} - 1000 \times 9.81 \times 0.085 = 0 \quad\Rightarrow\quad p_{\text{gas}} = 834\,\mathrm{Pa}\text{ (gauge)}\] [A1]

**Check.** The water is higher on the open side, so the gas is at higher pressure than the air. Positive gauge pressure is right.
:::

To measure the difference between two points in a water pipe, use a manometer with mercury in the bend and water above it. Mercury is dense, so a large pressure difference gives a short, readable column.

:::html
<figure class="fig small"><svg viewBox="0 0 340 256" role="img" aria-label="A horizontal water pipe with tappings A and B joined to a U-tube below it. The water is at higher pressure at A, so the mercury in the left limb is pushed down and stands a height h lower than the mercury in the right limb. Water fills both limbs above the mercury."><path class="fm" d="M20 30L320 30L320 70L20 70Z"/><path class="ln" d="M20 30L320 30"/><path class="ln" d="M20 70L114 70"/><path class="ln" d="M126 70L224 70"/><path class="ln" d="M236 70L320 70"/><path class="c2 sw2" d="M44 50L84 50" marker-end="url(#ahs)"/><text class="tl" x="170" y="55" text-anchor="middle">water, flowing</text><path class="fm" d="M114 70L126 70L126 178L114 178Z"/><path class="fm" d="M224 70L236 70L236 128L224 128Z"/><path class="fm2" d="M114 178L126 178L126 214L224 214L224 128L236 128L236 226L114 226Z"/><path class="ln" d="M114 70L114 226L236 226L236 70"/><path class="ln" d="M126 70L126 214L224 214L224 70"/><path class="ln-m thin dash" d="M126 178L196 178"/><path class="ln-m thin dash" d="M160 128L224 128"/><path class="ln-m thin" d="M180 128L180 178"/><path class="ln-m thin" d="M175 128L185 128"/><path class="ln-m thin" d="M175 178L185 178"/><text class="tl" x="170" y="157" text-anchor="middle">h</text><text class="tl" x="120" y="20" text-anchor="middle">A</text><text class="tl" x="230" y="20" text-anchor="middle">B</text><text class="tl" x="175" y="244" text-anchor="middle">mercury</text><text class="tl" x="104" y="122" text-anchor="end">water</text></svg><figcaption>A mercury manometer across a water pipe. Mercury is pushed down on the high-pressure side; the level difference h gives the pressure difference.</figcaption></figure>
:::

Walk from A to B. Call the depth of the higher mercury surface below the pipe \(d\), so the lower mercury surface is \(d + h\) below it.

\[p_A + \rho_w g (d + h) - \rho_m g h - \rho_w g d = p_B\]

The \(d\) terms cancel, which is why you never need \(d\).

:::formula Mercury manometer across a water pipe
\[p_A - p_B = (\rho_m - \rho_w)\,g h\]
\(\rho_m\) is the density of the manometer liquid, \(\rho_w\) the density of the liquid in the pipe and \(h\) the difference in manometer levels.
:::

:::eg The manometer above reads \(h = 120\,\mathrm{mm}\) (mercury \(\rho_m = 13\,600\,\mathrm{kg\,m^{-3}}\)). Find the pressure difference between A and B.
\[p_A - p_B = (13\,600 - 1000) \times 9.81 \times 0.120\] [M1]
\[= 14\,833\,\mathrm{Pa} = 14.8\,\mathrm{kPa}\] [A1]

**Check.** Using \(\rho_m\) alone would give 16.0 kPa. The 8% difference is the weight of the water in the limbs: small, but a real error.
:::

## Forces on submerged surfaces

The pressure on a dam is zero (gauge) at the water surface and largest at the bottom. To find the total force you must add up pressures that change from point to point. That is a job for integration.

:::html
<figure class="fig small"><svg viewBox="0 0 340 226" role="img" aria-label="A vertical wall holding water of depth H on its left side. Pressure arrows push on the wall and grow steadily from zero at the surface to rho g H at the base, forming a triangle. The resultant force F is drawn two thirds of the depth below the surface."><path class="c2" d="M30 36L200 36"/><text class="tl" x="80" y="28" text-anchor="middle">water surface</text><path class="ln thick" d="M200 22L200 192"/><path class="ln thick" d="M30 192L240 192"/><path class="c1" d="M200 36L105 191.5"/><path class="c1" d="M181 67.2L197 67.2" marker-end="url(#ahs)"/><path class="c1" d="M162 98.4L197 98.4" marker-end="url(#ahs)"/><path class="c1" d="M143 129.6L197 129.6" marker-end="url(#ahs)"/><path class="c1" d="M124 160.8L197 160.8" marker-end="url(#ahs)"/><path class="c1" d="M105 189L197 189" marker-end="url(#ahs)"/><path class="c3 sw3" d="M204 140L262 140" marker-end="url(#ahs)"/><text class="tl tb" x="270" y="144">F</text><path class="ln-m thin" d="M46 36L46 192"/><path class="ln-m thin" d="M41 36L51 36"/><path class="ln-m thin" d="M41 192L51 192"/><text class="tl" x="58" y="118">H</text><path class="ln-m thin" d="M296 36L296 140"/><path class="ln-m thin" d="M291 36L301 36"/><path class="ln-m thin" d="M291 140L301 140"/><text class="tl" x="304" y="92">⅔H</text><path class="ln-m thin dash" d="M204 36L290 36"/><text class="tl" x="120" y="212" text-anchor="middle">pressure ρgH at the base</text></svg><figcaption>The pressure on a vertical wall grows with depth, so the force arrows form a triangle. The single resultant F acts two thirds of the way down.</figcaption></figure>
:::

### A wall with its top at the surface

Take a flat vertical wall of width \(b\) holding water of depth \(H\). A thin horizontal strip at depth \(y\), of height \(\mathrm dy\), has area \(b\,\mathrm dy\) and feels a gauge pressure \(\rho g y\). So its force is \(\rho g y\,b\,\mathrm dy\).

\[F = \int_0^H \rho g b\,y\,\mathrm dy = \tfrac12 \rho g b H^2\]

To find where this force acts, take moments about the surface line. Each strip has lever arm \(y\):

\[F y_p = \int_0^H \rho g b\,y^2\,\mathrm dy = \tfrac13 \rho g b H^3 \qquad\Rightarrow\qquad y_p = \tfrac23 H\]

:::def Centre of pressure
The point on a surface where the single resultant force of the fluid pressure acts. It lies below the centroid of the surface, because pressure is greater lower down.
:::

:::key Rectangular wall, top at the free surface
\[F = \tfrac12 \rho g b H^2 \qquad\text{acting at a depth of}\quad \tfrac23 H\]
\(b\) is the width, \(H\) the water depth. Equivalently: the average pressure \(\tfrac12\rho g H\) times the wetted area \(bH\).
:::

:::eg A dam holds back water 6.0 m deep. For each metre width of the dam, find the force of the water, where it acts, and the moment trying to overturn the dam about its base.
\[F = \tfrac12 \times 1000 \times 9.81 \times 1.0 \times 6.0^2 = 176.6\,\mathrm{kN}\] [M1] [A1]

It acts \(\tfrac23 \times 6.0 = 4.0\,\mathrm{m}\) below the surface, which is **2.0 m above the base**. [B1]

\[\text{Moment about the base} = 176.6 \times 2.0 = 353\,\mathrm{kN\,m}\] [M1] [A1]

**Check.** Doubling the depth multiplies the force by 4 and the moment by 8. That is why dams are much thicker at the bottom.
:::

:::eg A lock gate 5.0 m wide has water 4.0 m deep on one side and 2.5 m deep on the other. It is held at two places: a sill at the bottom and a beam 4.5 m above the sill. Find the force each must supply.
**Each side alone** (take water on one side as positive):
\[F_1 = \tfrac12 \times 1000 \times 9.81 \times 5.0 \times 4.0^2 = 392.4\,\mathrm{kN}, \text{ at } \tfrac13 \times 4.0 = 1.333\,\mathrm{m} \text{ above the sill}\] [M1]
\[F_2 = \tfrac12 \times 1000 \times 9.81 \times 5.0 \times 2.5^2 = 153.3\,\mathrm{kN}, \text{ at } \tfrac13 \times 2.5 = 0.833\,\mathrm{m} \text{ above the sill}\] [A1]

**Net force** \(= 392.4 - 153.3 = 239.1\,\mathrm{kN}\) towards the shallow side. [A1]

**Moments about the sill:** \(R_{\text{top}} \times 4.5 = 392.4 \times 1.333 - 153.3 \times 0.833\) [M1]
\(R_{\text{top}} \times 4.5 = 395.5\,\mathrm{kN\,m}\), so \(R_{\text{top}} = 87.9\,\mathrm{kN}\) [A1]

**Horizontal forces:** \(R_{\text{bottom}} = 239.1 - 87.9 = 151.2\,\mathrm{kN}\) [A1]

**Decision.** The sill takes almost twice the force of the top beam, so it needs the stronger design. [B1]
:::

The atmosphere presses on the water surface and on the dry side of the wall alike, so it cancels. That is why every force here uses gauge pressure.

### Any flat surface

The same integration works for any shape. The total force is the pressure at the **centroid** (the centre of area) times the area.

:::formula Force and centre of pressure on a flat submerged surface
\[F = \rho g \bar y A \qquad\qquad y_p = \bar y + \frac{I}{A \bar y}\]
\(\bar y\) is the depth of the centroid below the surface, \(A\) the area, \(y_p\) the depth of the centre of pressure and \(I\) the second moment of area about the horizontal axis through the centroid. For a vertical surface.
:::

You met \(I\) in [Bending stress and deflection](#eng.bending): for a rectangle of width \(b\) and height \(h\), \(I = bh^3/12\); for a circle of diameter \(D\), \(I = \pi D^4/64\).

:::proof Where the centre of pressure comes from
Force: \(F = \int \rho g y\,\mathrm dA = \rho g \bar y A\), because \(\int y\,\mathrm dA = \bar y A\) is the definition of the centroid.

Moment about the surface line: \(F y_p = \int \rho g y^2\,\mathrm dA\).

The integral \(\int y^2\,\mathrm dA\) is the second moment of area about the surface line.

By the parallel axis theorem it equals \(I + A\bar y^2\).

So \(y_p = \dfrac{\rho g (I + A\bar y^2)}{\rho g \bar y A} = \bar y + \dfrac{I}{A\bar y}\).
:::

The extra term \(I/(A\bar y)\) is always positive, so the force acts below the centroid. Deep down, where \(\bar y\) is large, it becomes tiny: the pressure hardly changes over the surface, and the force acts almost at the centroid.

:::eg A rectangular hatch, 1.5 m wide and 2.0 m high, is set vertically in the side of a tank. Its top edge is 3.0 m below the water surface. It is hinged along its top edge and held shut by a catch along the bottom edge. Find the force on the catch.
**Centroid depth.** \(\bar y = 3.0 + 1.0 = 4.0\,\mathrm{m}\) and \(A = 1.5 \times 2.0 = 3.0\,\mathrm{m^2}\) [B1]

**Force.** \(F = 1000 \times 9.81 \times 4.0 \times 3.0 = 117.7\,\mathrm{kN}\) [M1] [A1]

**Centre of pressure.** \(I = \dfrac{1.5 \times 2.0^3}{12} = 1.0\,\mathrm{m^4}\), so
\[y_p = 4.0 + \frac{1.0}{3.0 \times 4.0} = 4.083\,\mathrm{m}\] [M1] [A1]
which is 1.083 m below the hinge.

**Moments about the hinge:** \(P \times 2.0 = 117.7 \times 1.083\) [M1]
\(P = 63.8\,\mathrm{kN}\) [A1]

**Check.** The catch is further from the hinge than the force is, so it needs less than the full 117.7 kN, and a little more than half of it because the force acts below the middle. 63.8 kN fits.
:::

## Floating and sinking

:::def Upthrust
The resultant upward force that a fluid exerts on a body immersed or floating in it, caused by the greater pressure lower down.
:::

:::def Archimedes' principle
The upthrust on a body wholly or partly immersed in a fluid equals the weight of the fluid it displaces.
:::

:::proof Why upthrust equals the weight displaced
Take a rectangular block of top area \(A\) and height \(c\), fully under water with its top at depth \(y\).

The water pushes down on the top face with \(\rho g y A\) and up on the bottom face with \(\rho g (y + c) A\).

The forces on the four sides are horizontal and cancel in pairs.

The net upward force is \(\rho g (y + c)A - \rho g y A = \rho g c A = \rho g V\).

\(\rho V\) is the mass of water the block has pushed out of the way, so the upthrust is its weight. Any shape can be built from thin vertical blocks, so the result holds for any body.
:::

A body **floats** when the upthrust equals its weight while part of it is still above the surface. So a floating body displaces its own weight of fluid. A steel ship floats because its hull encloses a great deal of air: the whole shape displaces far more water than the steel alone would.

:::key Floating bodies
\[\rho_{\text{fluid}}\,g\,V_{\text{displaced}} = mg \qquad\Rightarrow\qquad V_{\text{displaced}} = \frac{m}{\rho_{\text{fluid}}}\]
For a flat-bottomed box of plan area \(A\), the **draught** (depth below the waterline) is \(d = m/(\rho A)\).
:::

:::def Draught
The depth of the lowest point of a floating body below the water surface.
:::

:::eg A flat-bottomed steel barge is 12 m long and 5.0 m wide, with straight sides. Empty, its mass is 30 t (30 000 kg). Its draught must not exceed 1.2 m. Find the empty draught and the greatest cargo it may carry.
\[d_{\text{empty}} = \frac{m}{\rho A} = \frac{30\,000}{1000 \times 12 \times 5.0} = 0.50\,\mathrm{m}\] [M1] [A1]

At \(d = 1.2\,\mathrm{m}\) the total mass is \(\rho A d = 1000 \times 60 \times 1.2 = 72\,000\,\mathrm{kg}\). [M1]

Cargo \(= 72\,000 - 30\,000 = 42\,000\,\mathrm{kg} = 42\,\mathrm{t}\). [A1]

**Check.** Each extra 0.10 m of draught carries another 6 t. In sea water (\(1025\,\mathrm{kg\,m^{-3}}\)) the barge would sit slightly higher and carry a little more.
:::

A **hydrometer** uses this to measure density. It is a weighted float with a thin stem. In a denser liquid it needs to displace less volume, so more of the stem sticks out.

:::eg A hydrometer of mass 25 g has a stem of diameter 5.0 mm. In water it floats with a mark on the stem at the surface. How far above that mark does the surface lie in liquids of density \(1100\) and \(1200\,\mathrm{kg\,m^{-3}}\)?
In water it displaces \(V_w = \dfrac{0.025}{1000} = 25.0\,\mathrm{cm^3}\). [B1]

In the 1100 liquid \(V = \dfrac{0.025}{1100} = 22.73\,\mathrm{cm^3}\), so 2.27 cm³ less is under the surface. [M1]

The stem area is \(\pi \times 0.25^2 = 0.1963\,\mathrm{cm^2}\), so the stem rises \(\dfrac{2.273}{0.1963} = 11.6\,\mathrm{cm}\). [A1]

In the 1200 liquid \(V = 20.83\,\mathrm{cm^3}\), so it rises \(\dfrac{4.167}{0.1963} = 21.2\,\mathrm{cm}\). [A1]

**Check.** The first 100 kg m⁻³ moves the mark 11.6 cm, the next only 9.6 cm. The scale of a hydrometer is **not** evenly spaced, because \(V\) is proportional to \(1/\rho\). Real hydrometers print their scale accordingly.
:::

### Will it stay upright?

Floating is not enough. A boat must also come back upright when a wave tips it.

The weight acts through the body's **centre of gravity** \(G\). The upthrust acts through the **centre of buoyancy** \(B\), the centre of the displaced water (its centroid). When a box tips, its underwater shape changes: more of it is under water on the low side, so \(B\) moves that way. \(G\) stays put (if nothing inside slides).

:::html
<figure class="fig small"><svg viewBox="0 0 340 226" role="img" aria-label="A box floating tilted with its right side lower. Weight acts down through the centre of gravity G. Upthrust acts up through the centre of buoyancy B, which has moved to the right. The line of the upthrust crosses the centre line of the box at the metacentre M, above G."><rect class="fm" x="14" y="131.1" width="312" height="84.9"/><path class="f2 s-ink sw2" d="M62.2 159.2L257.8 200.8L276.5 112.8L80.9 71.2Z"/><path class="c2 sw2" d="M14 131.1L68.2 131.1"/><path class="c2 sw2" d="M272.6 131.1L326 131.1"/><path class="ln-m thin dash" d="M160 180L183.3 70.4"/><path class="ln-m thin dash" d="M179.4 157L179.4 88.9"/><path class="c1 sw2" d="M171.4 126.2L171.4 172.2" marker-end="url(#ahs)"/><path class="c3 sw2" d="M179.4 157L179.4 123" marker-end="url(#ahs)"/><circle class="fi" cx="171.4" cy="126.2" r="3.5"/><circle class="fi" cx="179.4" cy="157" r="3.5"/><circle class="fi" cx="179.4" cy="88.9" r="3.5"/><text class="tl tb" x="157.4" y="128.2" text-anchor="middle">G</text><text class="tl tb" x="193.4" y="163" text-anchor="middle">B</text><text class="tl tb" x="193.4" y="87.9" text-anchor="middle">M</text><text class="tl" x="159.4" y="166.2" text-anchor="end">W</text><text class="tl" x="187.4" y="137">U</text><text class="tl" x="16" y="123.1">water</text></svg><figcaption>A floating box tilted to one side. The centre of buoyancy B moves towards the low side. Here M is above G, so weight and upthrust turn the box back upright.</figcaption></figure>
:::

:::def Metacentre
For a small tilt of a floating body, the point \(M\) where the line of action of the upthrust crosses the body's original vertical centre line.
:::

:::key Stability of a floating body
- **Stable** if \(M\) is above \(G\): weight and upthrust form a couple that turns the body back.
- **Unstable** if \(M\) is below \(G\): the couple tips it further.

The distance \(GM\) is the **metacentric height**. A larger \(GM\) means a stiffer, quicker-righting vessel.
:::

For a box-shaped pontoon of width \(b\) and draught \(d\), measured from the bottom: \(B\) is at height \(d/2\), and \(M\) is a distance \(BM\) above it, where

\[BM = \frac{b^2}{12 d}\]

:::proof Where \(b^2/(12d)\) comes from
Tilt the box by a small angle \(\theta\) (in radians). A thin wedge of water appears on the low side and disappears from the high side.

Each wedge is a triangle of base \(b/2\) and height \((b/2)\theta\), along the length \(L\): volume \(\tfrac12 \cdot \tfrac b2 \cdot \tfrac{b\theta}{2} \cdot L = b^2\theta L/8\).

The centroids of the two wedges are \(\tfrac23 b\) apart.

Moving that volume across shifts the centroid of the whole displaced volume \(bdL\) by \(\dfrac{(b^2\theta L/8)(2b/3)}{bdL} = \dfrac{b^2\theta}{12d}\).

A small shift of \(B\) by \(BM \times \theta\) defines \(M\), so \(BM = b^2/(12d)\).
:::

Width is what gives stability: \(BM\) grows with \(b^2\). A narrow canoe tips easily; a wide raft hardly tips at all.

Heights are measured from the bottom of the hull, the **keel**, \(K\). So \(KB\) means the height of \(B\) above the keel. For a flat-bottomed box, \(B\) is halfway down the draught, so \(KB = d/2\).

:::eg A pontoon 8.0 m long and 1.5 m wide, of mass 4.0 t, has its centre of gravity 0.60 m above its bottom. A 2.0 t crane is bolted on with its centre of gravity 3.0 m above the bottom. Is the loaded pontoon stable? If not, would a 2.5 m wide pontoon (same masses) be?
**Combined centre of gravity** above the bottom: \(\dfrac{4.0 \times 0.60 + 2.0 \times 3.0}{6.0} = 1.40\,\mathrm{m}\) [M1] [A1]

**1.5 m wide:** \(d = \dfrac{6000}{1000 \times 8.0 \times 1.5} = 0.50\,\mathrm{m}\), \(KB = 0.25\,\mathrm{m}\), \(BM = \dfrac{1.5^2}{12 \times 0.50} = 0.375\,\mathrm{m}\) [M1]

So \(M\) is 0.625 m above the bottom, **below** \(G\): \(GM = -0.775\,\mathrm{m}\). It will capsize. [A1]

**2.5 m wide:** \(d = 0.30\,\mathrm{m}\), \(BM = \dfrac{2.5^2}{12 \times 0.30} = 1.736\,\mathrm{m}\), so \(M\) is at \(0.15 + 1.736 = 1.886\,\mathrm{m}\) [M1]
\(GM = 1.886 - 1.40 = 0.49\,\mathrm{m}\), positive. [A1]

**Decision.** Use the 2.5 m pontoon. (A real wider pontoon would weigh a little more, which barely changes the answer.) [B1]
:::

:::story The warship that fell over
On 10 August 1628 the new Swedish warship Vasa set out from Stockholm on her first voyage. After about 1300 m a gust made her heel, water poured in through the open lower gunports, and she sank. About 30 people died. She carried heavy guns high up and was top-heavy: her centre of gravity was too high for the narrow hull. She was raised in 1961 and is now displayed in the Vasa Museum in Stockholm.
:::

## Fluids on the move

Now let the fluid flow. Three words describe the flows this chapter handles.

:::def Steady flow
Flow in which the velocity, pressure and density at each point stay the same from one moment to the next.
:::

:::def Streamline
A line in a flow whose direction at each point is the direction of the velocity there. In steady flow, fluid particles move along streamlines and never cross them.
:::

A bundle of streamlines forms a **stream tube**: fluid flows along it like water in a pipe, because nothing crosses its walls.

### Continuity

:::def Volume flow rate, \(\dot V\)
The volume of fluid passing a section per second: \(\dot V = Av\), in \(\mathrm{m^3\,s^{-1}}\), where \(v\) is the mean velocity across the area \(A\). \(1\,\mathrm{L\,s^{-1}} = 0.001\,\mathrm{m^3\,s^{-1}}\).
:::

:::def Mass flow rate, \(\dot m\)
The mass passing a section per second: \(\dot m = \rho \dot V = \rho A v\), in \(\mathrm{kg\,s^{-1}}\).
:::

Fluid is not created or destroyed inside a pipe. In steady flow, whatever mass goes in per second must come out per second.

:::html
<figure class="fig small"><svg viewBox="0 0 340 154" role="img" aria-label="A tube that narrows from area A1 on the left to area A2 on the right, with streamlines crowding together. The velocity arrow v2 in the narrow part is longer than the arrow v1 in the wide part."><path class="fm" d="M20 32L90 32C150 32 160 56 220 56L320 56L320 96L220 96C160 96 150 120 90 120L20 120Z"/><path class="ln thick" d="M20 32L90 32C150 32 160 56 220 56L320 56"/><path class="ln thick" d="M20 120L90 120C150 120 160 96 220 96L320 96"/><path class="c2 thin dash" d="M20 54L90 54C150 54 160 66 220 66L320 66"/><path class="c2 thin dash" d="M20 98L90 98C150 98 160 86 220 86L320 86"/><path class="ln-m thin dash" d="M50 32L50 120"/><path class="ln-m thin dash" d="M270 56L270 96"/><path class="c1 sw2" d="M58 76L90 76" marker-end="url(#ahs)"/><text class="tl" x="104" y="80">v<tspan class="ts" dy="3">1</tspan></text><path class="c1 sw2" d="M176 76L248 76" marker-end="url(#ahs)"/><text class="tl" x="286" y="80">v<tspan class="ts" dy="3">2</tspan></text><text class="tl" x="50" y="142" text-anchor="middle">area A<tspan class="ts" dy="3">1</tspan></text><text class="tl" x="270" y="142" text-anchor="middle">area A<tspan class="ts" dy="3">2</tspan></text><path class="ln-m thin" d="M50 124L50 128"/><path class="ln-m thin" d="M270 100L270 128"/></svg><figcaption>A stream tube that narrows. What goes in per second must come out per second, so the fluid speeds up where the area is smaller.</figcaption></figure>
:::

:::key Continuity
Steady flow: \(\dot m\) is the same at every section, \(\rho_1 A_1 v_1 = \rho_2 A_2 v_2\).

Incompressible flow (constant \(\rho\)): \(A_1 v_1 = A_2 v_2\).

For round pipes: \(v_2 = v_1 \left(\dfrac{D_1}{D_2}\right)^2\). At a junction, total flow in = total flow out.
:::

:::eg A garden hose of bore 19 mm delivers 0.50 L of water per second through a nozzle 8.0 mm in diameter. Find the speed in the hose and the speed leaving the nozzle.
**In the hose:** \(A_1 = \dfrac{\pi \times 0.019^2}{4} = 2.835 \times 10^{-4}\,\mathrm{m^2}\), so \(v_1 = \dfrac{0.50 \times 10^{-3}}{2.835 \times 10^{-4}} = 1.76\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**At the nozzle:** \(v_2 = 1.764 \times \left(\dfrac{19}{8.0}\right)^2 = 9.95\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Check.** The diameter falls by a factor of 2.4, so the speed rises by about \(2.4^2 \approx 5.6\). It does. Speed times area is 0.50 L s⁻¹ in both places.
:::

:::eg A 100 mm water main carries water at \(2.0\,\mathrm{m\,s^{-1}}\) and splits into two branches. The 80 mm branch carries water at \(1.5\,\mathrm{m\,s^{-1}}\). Find the speed in the other branch, of diameter 50 mm.
**Total flow in** \(= \pi \times 0.050^2 \times 2.0 = 0.01571\,\mathrm{m^3\,s^{-1}}\) [M1]

**Flow in the 80 mm branch** \(= \pi \times 0.040^2 \times 1.5 = 0.00754\,\mathrm{m^3\,s^{-1}}\) [A1]

**So the 50 mm branch carries** \(0.01571 - 0.00754 = 0.00817\,\mathrm{m^3\,s^{-1}}\), and
\[v = \frac{0.00817}{\pi \times 0.025^2} = 4.16\,\mathrm{m\,s^{-1}}\] [M1] [A1]

**Check.** The small branch carries a bit more than half the water through a quarter of the main's area, so twice the speed is right.
:::

:::warn Diameter ratio is not area ratio
Halving the diameter quarters the area, so the speed goes up **four** times, not two. Square the diameter ratio.
:::

## Bernoulli's equation

Water speeds up as it goes into a narrow part of a pipe. Something must push it faster: the pressure in the wide part is higher than in the narrow part. **Where the speed is high, the pressure is low.** Many people expect the opposite, so hold on to this idea.

Bernoulli's equation says how much. It is the energy equation for a moving fluid: each cubic metre carries pressure energy, kinetic energy and gravitational potential energy, and when nothing takes energy away, the total stays the same along a streamline.

:::formula Bernoulli's equation
\[p + \tfrac12 \rho v^2 + \rho g z = \text{constant along a streamline}\]
\(p\) is the pressure, \(\rho\) the density, \(v\) the velocity and \(z\) the height above a chosen level. Each term is an energy per unit volume, in \(\mathrm{J\,m^{-3}}\), which is the same as Pa. Valid for steady, incompressible flow with no friction, along one streamline, with no pump or turbine between the two points.
:::

:::proof examinable Bernoulli from work and energy
Follow a slug of fluid along a stream tube from section 1 to section 2. In a short time, a volume \(\delta V\) enters at 1 and the same volume leaves at 2.

The fluid behind pushes the slug in at 1 and does work \(p_1 A_1 \times s_1 = p_1\,\delta V\) on it.

The slug does work \(p_2\,\delta V\) pushing fluid ahead of it out at 2.

The net work done on the slug is \((p_1 - p_2)\,\delta V\). With no friction, the side walls do none.

The effect is as if a mass \(\rho\,\delta V\) moved from 1 to 2, gaining kinetic energy \(\tfrac12\rho\,\delta V(v_2^2 - v_1^2)\) and potential energy \(\rho\,\delta V g(z_2 - z_1)\).

So \((p_1 - p_2)\,\delta V = \tfrac12\rho\,\delta V(v_2^2 - v_1^2) + \rho\,\delta V g(z_2 - z_1)\).

Cancel \(\delta V\) and collect terms: \(p_1 + \tfrac12\rho v_1^2 + \rho g z_1 = p_2 + \tfrac12\rho v_2^2 + \rho g z_2\).
:::

:::key The conditions, and what breaks them
- **Steady**: not while a tap is being opened.
- **Incompressible**: fine for liquids, and for air below about \(100\,\mathrm{m\,s^{-1}}\).
- **No friction**: fine for short, smooth contractions; wrong for long pipes, which lose pressure to friction (the next chapter).
- **Along one streamline**, with **no pump or turbine** in between, because they add or remove energy.
:::

You can use gauge pressure on both sides, or absolute on both sides. Divide every term by \(\rho g\) and you get the **head** form, where each term is a height in metres:

\[\frac{p}{\rho g} + \frac{v^2}{2g} + z = \text{constant}\]

:::def Static, dynamic and total pressure
\(p\) is the **static pressure**, what you would feel moving with the fluid. \(\tfrac12\rho v^2\) is the **dynamic pressure**. Their sum \(p + \tfrac12\rho v^2\) is the **total** (stagnation) **pressure**, the pressure reached where the fluid is brought to rest without losses.
:::

:::analogy
A ball rolling along a frictionless track trades height for speed: down the dip it goes faster, over the hump it slows. In a fluid, pressure plays the part of height as well. Where the fluid goes fast, it has "spent" pressure to get the speed, and it gets the pressure back when it slows down.
:::

:::eg For the hose and nozzle above, the water leaves the nozzle into the air at \(9.95\,\mathrm{m\,s^{-1}}\). What gauge pressure is needed in the hose just before the nozzle?
Point 1 in the hose, point 2 in the jet at the nozzle mouth, same height. The jet is open to the air, so \(p_2 = 0\) (gauge). [B1]

\[p_1 + \tfrac12\rho v_1^2 = 0 + \tfrac12\rho v_2^2\] [M1]
\[p_1 = 500 \times (9.947^2 - 1.764^2) = 47.9\,\mathrm{kPa}\] [A1]

**Check.** A mains water supply can easily provide a few hundred kilopascals, so the hose can manage this. Without a nozzle the water would dribble out at the hose speed of 1.8 m s⁻¹.
:::

## Measuring flow and speed

Turn Bernoulli round. If a change in speed causes a change in pressure, then measuring a pressure difference tells you the speed.

### The Venturi meter

A Venturi meter is a smooth narrowing, the **throat**, in a pipe, with **pressure tappings** before it and at it: small holes in the pipe wall where a pressure gauge or manometer is connected. Take section 1 before the throat and section 2 at the throat, both at the same height. Bernoulli and continuity (\(v_1 = v_2 A_2/A_1\)) give

\[p_1 - p_2 = \tfrac12\rho(v_2^2 - v_1^2) = \tfrac12\rho v_2^2\left(1 - \left(\frac{A_2}{A_1}\right)^2\right)\]

Solve for \(v_2\), then multiply by \(A_2\). Real flow loses a little energy, so the actual flow rate is slightly less than the ideal one. The correction is the discharge coefficient.

:::def Discharge coefficient, \(C_d\)
The ratio of the actual flow rate to the ideal flow rate that Bernoulli predicts: \(C_d = \dot V_{\text{actual}}/\dot V_{\text{ideal}}\). It is measured by calibration.
:::

:::formula Venturi (and orifice) meter
\[\dot V = C_d A_2 \sqrt{\frac{2\,\Delta p}{\rho\left(1 - (A_2/A_1)^2\right)}}\]
\(\Delta p = p_1 - p_2\), \(A_1\) is the pipe area, \(A_2\) the throat (or orifice) area and \(\rho\) the density of the flowing fluid. A good Venturi meter has \(C_d\) of about 0.95 to 0.99 (typical values).
:::

In the widget, the pipe narrows and widens to scale, and the dots move at the speeds continuity gives. The three upright tubes show the pressure head, and the graph shows the static, dynamic and total pressure along the pipe. Start with the values shown. Make the throat smaller and watch the middle tube; then tick "friction" and watch the total.

:::html
<div class="widget" data-w="eng-venturi" data-d1="100" data-d2="50" data-v1="1.5" data-fluid="water"></div>
:::

You should have seen that the water speeds up fourfold in a 50 mm throat, the static pressure dips there and recovers afterwards, and the total stays flat without friction. With friction, the outlet tube ends a little lower than the inlet one. Shrink the throat far enough and the throat pressure reaches the point where water boils.

:::def Cavitation
The formation of vapour bubbles in a liquid where its absolute pressure falls to its vapour pressure. The bubbles collapse violently further on, causing noise, vibration and pitting of metal.
:::

:::eg A Venturi meter in a 150 mm water main has a 75 mm throat and \(C_d = 0.97\). A mercury manometer across it reads \(h = 110\,\mathrm{mm}\). Find the flow rate in litres per second.
**Pressure difference:** \(\Delta p = (13\,600 - 1000) \times 9.81 \times 0.110 = 13\,597\,\mathrm{Pa}\) [M1] [A1]

**Area ratio:** \(A_2/A_1 = (75/150)^2 = 0.25\) and \(A_2 = \dfrac{\pi \times 0.075^2}{4} = 4.418 \times 10^{-3}\,\mathrm{m^2}\) [B1]

\[\dot V = 0.97 \times 4.418 \times 10^{-3} \times \sqrt{\frac{2 \times 13\,597}{1000 \times (1 - 0.25^2)}} = 0.0231\,\mathrm{m^3\,s^{-1}}\] [M1] [A1]

That is 23.1 L s⁻¹.

**Check.** The speed in the main is \(0.0231/(\pi \times 0.075^2) = 1.31\,\mathrm{m\,s^{-1}}\), a sensible speed for a water main.
:::

:::eg A pressure sensor that reads 0 to 25 kPa is to measure flows from 2 to \(12\,\mathrm{L\,s^{-1}}\) of water with a Venturi in a 100 mm pipe (\(C_d = 0.97\)). Throats of 40, 50 and 60 mm are available. Which should you choose?
The flow sets \(\Delta p\). Rearranging the formula:
\[\Delta p = \frac{\rho}{2}\left(\frac{\dot V}{C_d A_2}\right)^2 \left(1 - \left(\frac{A_2}{A_1}\right)^2\right)\] [M1]

At the top flow of \(0.012\,\mathrm{m^3\,s^{-1}}\): 40 mm gives 47.2 kPa, 50 mm gives 18.6 kPa, 60 mm gives 8.3 kPa. [M1] [A1]

**Decision.** The 40 mm throat overloads the sensor. Of the other two, the 50 mm gives the larger signal, which makes small flows easier to read: at 2 L s⁻¹ it gives 0.52 kPa against 0.23 kPa. Choose **50 mm**. [B1]

**Check.** \(\Delta p\) grows with \(\dot V^2\), so one sixth of the flow gives one thirty-sixth of the pressure difference. That is why one meter cannot cover a very wide range.
:::

### The orifice meter

An **orifice meter** is a flat plate with a sharp-edged hole clamped between two flanges. It is cheap and easy to fit. The jet pinches in just after the hole, so it flows as if through an area smaller than the hole: the discharge coefficient is much lower than a Venturi's, typically about 0.6. It also wastes more energy, because nothing guides the flow back to the full pipe.

:::eg An orifice plate with a 50 mm hole in a 100 mm water pipe (\(C_d = 0.61\)) shows a pressure difference of 20 kPa. Find the flow rate.
\(A_2 = \dfrac{\pi \times 0.050^2}{4} = 1.963 \times 10^{-3}\,\mathrm{m^2}\) and \((A_2/A_1)^2 = 0.0625\). [B1]

\[\dot V = 0.61 \times 1.963 \times 10^{-3} \times \sqrt{\frac{2 \times 20\,000}{1000 \times 0.9375}} = 7.82 \times 10^{-3}\,\mathrm{m^3\,s^{-1}}\] [M1] [A1]

So the flow is 7.82 L s⁻¹.

**Check.** A Venturi with the same throat and \(\Delta p\) would pass about 12 L s⁻¹: the orifice's lower \(C_d\) is the price of its simplicity.
:::

### The Pitot tube

Where a streamline runs straight into the nose of an object, the fluid stops. That spot is the **stagnation point**, and the pressure there is the total pressure \(p_0\). Compare it with the static pressure \(p\) in the free stream:

\[p_0 = p + \tfrac12\rho v^2 \qquad\Rightarrow\qquad v = \sqrt{\frac{2(p_0 - p)}{\rho}}\]

:::def Pitot-static tube
A probe with a hole facing the flow (reading total pressure \(p_0\)) and holes in its side (reading static pressure \(p\)), used to find the speed from \(p_0 - p\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 224" role="img" aria-label="A tube facing into a flow. A hole in its nose, at the stagnation point, connects to one side of a gauge and feels total pressure p zero. Small holes in the side of the tube connect to the other side of the gauge and feel static pressure p. The gauge reads p zero minus p."><path class="c2 sw2" d="M14 30L74 30" marker-end="url(#ahs)"/><path class="c2 sw2" d="M14 110L74 110" marker-end="url(#ahs)"/><text class="tl" x="44" y="20" text-anchor="middle">flow</text><path class="fm s-ink sw1" d="M135 56L262 56L262 140L238 140L238 84L135 84A14 14 0 0 1 135 56Z"/><path class="c1 sw2" d="M121 70L250 70"/><path class="c1 sw2" d="M250 70L250 162"/><circle class="fi" cx="170" cy="56" r="2.5"/><circle class="fi" cx="170" cy="84" r="2.5"/><path class="c2 sw2" d="M256 100L256 120"/><path class="c2 sw2" d="M256 120L292 120"/><path class="c2 sw2" d="M292 120L292 162"/><rect class="f2 s-ink sw1" x="232" y="162" width="78" height="30" rx="5"/><text class="tl" x="271" y="182" text-anchor="middle">gauge</text><text class="tl" x="271" y="210" text-anchor="middle">p<tspan class="ts" dy="3">0</tspan><tspan dy="-3"> − p</tspan></text><text class="tl" x="100" y="100" text-anchor="middle">nose: p<tspan class="ts" dy="3">0</tspan></text><path class="ln-m thin" d="M108 88L119 76"/><text class="tl" x="170" y="36" text-anchor="middle">side holes: p</text><path class="ln-m thin" d="M170 41L170 50"/></svg><figcaption>A Pitot-static tube. The nose hole brings the flow to rest and feels the total pressure; the side holes feel only the static pressure.</figcaption></figure>
:::

Aircraft measure airspeed this way, with a Pitot tube pointing forward from the wing or nose. A tube blocked by ice gives false readings, which is why Pitot tubes are heated.

:::eg The Pitot-static tube of a light aircraft reads a pressure difference of 1.5 kPa in air of density \(1.20\,\mathrm{kg\,m^{-3}}\). Find the airspeed.
\[v = \sqrt{\frac{2 \times 1500}{1.20}} = 50\,\mathrm{m\,s^{-1}}\] [M1] [A1]

That is \(50 \times 3.6 = 180\,\mathrm{km\,h^{-1}}\). [B1]

**Check.** Higher up, the air is thinner. In air of \(1.00\,\mathrm{kg\,m^{-3}}\) the same reading would mean \(54.8\,\mathrm{m\,s^{-1}}\). Aircraft instruments must allow for this.
:::

### Draining a tank

Make a small hole in the side of a tank. The water at the surface hardly moves; at the hole it shoots out. Both points are open to the air, so Bernoulli between the surface (1) and the jet (2) gives \(\rho g h = \tfrac12 \rho v^2\).

:::formula Torricelli's law
\[v = \sqrt{2gh}\]
The ideal speed of efflux from a hole a depth \(h\) below the surface of an open tank: the same as for a body falling freely through \(h\). With a sharp-edged hole the actual flow rate is \(\dot V = C_d A_o \sqrt{2gh}\), where \(A_o\) is the area of the hole and \(C_d\) is typically about 0.6.
:::

As the level falls, \(h\) falls, so the flow slows. The tank's level obeys a differential equation. With tank plan area \(A_t\), the volume lost in time \(\mathrm dt\) is \(-A_t\,\mathrm dh\):

\[A_t \frac{\mathrm dh}{\mathrm dt} = -C_d A_o \sqrt{2gh}\]

Separate the variables and integrate from level \(h_1\) down to \(h_2\):

:::formula Time to drain
\[t = \frac{2A_t\left(\sqrt{h_1} - \sqrt{h_2}\right)}{C_d A_o \sqrt{2g}}\]
For a tank of constant plan area \(A_t\), from depth \(h_1\) to depth \(h_2\) above the hole.
:::

:::proof Solving the tank equation
Write \(K = C_d A_o\sqrt{2g}/A_t\), a constant. Then \(\dfrac{\mathrm dh}{\mathrm dt} = -K h^{1/2}\).

Separate the variables, with \(h\) on one side and \(t\) on the other:
\[h^{-1/2}\,\mathrm dh = -K\,\mathrm dt\]

Integrate from the start, \(h = h_1\) at \(t = 0\), to the level \(h = h_2\) at time \(t\):
\[\int_{h_1}^{h_2} h^{-1/2}\,\mathrm dh = -K\int_0^t \mathrm dt\]

Since \(h^{-1/2}\) integrates to \(2h^{1/2}\),
\[2\left(\sqrt{h_2} - \sqrt{h_1}\right) = -Kt\]

So \(t = \dfrac{2\left(\sqrt{h_1} - \sqrt{h_2}\right)}{K}\), and putting \(K\) back gives the formula.
:::

:::eg A water butt of plan area \(0.25\,\mathrm{m^2}\) holds water 0.90 m above a 12 mm hole in its side near the base (\(C_d = 0.62\)). Find the first flow rate, and the time to empty down to the hole.
**First flow:** \(A_o = \pi \times 0.006^2 = 1.131 \times 10^{-4}\,\mathrm{m^2}\) and \(\dot V = 0.62 \times 1.131 \times 10^{-4} \times \sqrt{2 \times 9.81 \times 0.90} = 2.95 \times 10^{-4}\,\mathrm{m^3\,s^{-1}}\) (0.295 L s⁻¹) [M1] [A1]

**Time:** \[t = \frac{2 \times 0.25 \times (\sqrt{0.90} - 0)}{0.62 \times 1.131 \times 10^{-4} \times \sqrt{19.62}} = 1530\,\mathrm{s}\] [M1] [A1]

About 25 minutes.

**Check.** The volume is \(0.225\,\mathrm{m^3}\). At the first flow rate it would take 764 s. Because the flow slows, it takes exactly twice as long. Half the water (down to 0.45 m) goes in 447 s; the second half takes 1080 s.
:::

## How wings lift

A wing in flight has lower pressure on top and faster flow there, just as Bernoulli predicts. The pressure difference, pushing up, is the lift. That much is correct.

The usual classroom explanation of **why** the flow is faster is wrong. It says the air over the top has a longer path and must meet its partner underneath at the back of the wing at the same time. Nothing forces the two parts of the air to meet. Measurements and simulations show the air over the top arrives **first**. And flat plates and thin curved wings, with equal paths top and bottom, still lift.

The better picture is that a wing, tilted slightly, **turns the air downwards**. Pushing air down means the air pushes the wing up (Newton's third law). The turning and the pressure difference are two views of the same flow: curved streamlines need a pressure difference across them to make the air turn. You will calculate lift from a coefficient in [Real flow: pipes, pumps, drag and lift](#eng.flow).

:::exam Setting out a fluids question
- Sketch the system and mark the two points you will use, and the level \(z = 0\).
- State your assumptions: steady, incompressible, no losses.
- Say "gauge" or "absolute" beside every pressure.
- Use continuity to remove one unknown velocity before you solve.
- Work in SI units: m, kg, s, Pa. Convert mm and litres in your first line.
- Check the direction: faster means lower static pressure (at the same height).
:::

:::board
Unit 1 of the Pearson BTEC National in Engineering (Extended Certificate) is a written exam that comes with a formulae booklet. In fluid questions, practise choosing the right formula from a list and saying what each symbol means, including whether a pressure is gauge or absolute.
:::

:::eg Spot the error: water flows along a horizontal pipe that narrows from 80 mm to 40 mm. In the wide part the speed is \(1.5\,\mathrm{m\,s^{-1}}\) and the gauge pressure 200 kPa. Find the gauge pressure in the narrow part.
A student wrote this answer.

Line 1: \(A_1 v_1 = A_2 v_2\)

Line 2: \(v_2 = 1.5 \times \dfrac{80}{40} = 3.0\,\mathrm{m\,s^{-1}}\)

Line 3: \(p_2 = 200\,000 + 500 \times (1.5^2 - 3.0^2) = 196.6\,\mathrm{kPa}\)

**Line 2 is wrong: the areas are in the ratio of the diameters squared, so \(v_2 = 1.5 \times 4 = 6.0\,\mathrm{m\,s^{-1}}\).** The method for \(v_2\) is wrong, so it earns [M0] [A0]. Line 3 uses Bernoulli correctly with that value, so it earns [M1] [A1 FT].

Correct working:
\(v_2 = 1.5 \times \left(\dfrac{80}{40}\right)^2 = 6.0\,\mathrm{m\,s^{-1}}\) [M1] [A1]
\(p_2 = 200\,000 + 500 \times (1.5^2 - 6.0^2) = 183.1\,\mathrm{kPa}\) [M1] [A1]

Check: a fourfold rise in speed should cost much more pressure than a twofold rise. It does: 17 kPa rather than 3.4 kPa.
:::

:::try Practice
Q: Find the gauge and absolute pressure on the hull of a submersible 30 m below the surface of the sea (\(\rho = 1025\,\mathrm{kg\,m^{-3}}\)).
A: \(p_{\text{gauge}} = 1025 \times 9.81 \times 30 = 302\,\mathrm{kPa}\). Absolute: \(101 + 301.7 = 403\,\mathrm{kPa}\).
Q: A water U-tube open to the air at one end measures the pressure in a ventilation duct. The level in the limb joined to the duct is 140 mm **above** the level in the open limb. Find the gauge pressure in the duct.
A: The water has risen towards the duct, so the duct is below atmospheric: \(p = -1000 \times 9.81 \times 0.140 = -1.37\,\mathrm{kPa}\) (gauge).
Q: A dam holds water 9.0 m deep. For each metre of width, find the force and the moment about the base.
A: \(F = \tfrac12 \times 9810 \times 9.0^2 = 397\,\mathrm{kN}\), acting \(9.0/3 = 3.0\,\mathrm{m}\) above the base. Moment \(= 397.3 \times 3.0 = 1192\,\mathrm{kN\,m}\).
Q: What fraction of an iceberg lies below the surface? Ice has density \(917\,\mathrm{kg\,m^{-3}}\), sea water \(1025\,\mathrm{kg\,m^{-3}}\).
A: Weight = upthrust: \(917 V g = 1025 V_{\text{sub}} g\), so \(V_{\text{sub}}/V = 917/1025 = 0.895\). About 89% is under water.
Q: Water flows at \(1.2\,\mathrm{m\,s^{-1}}\) in a 50 mm pipe that narrows to 30 mm. Find the speed in the narrow part and the mass flow rate.
A: \(v_2 = 1.2 \times (50/30)^2 = 3.33\,\mathrm{m\,s^{-1}}\). \(\dot m = \rho A_1 v_1 = 1000 \times \pi \times 0.025^2 \times 1.2 = 2.36\,\mathrm{kg\,s^{-1}}\).
Q: Water flows at \(2.0\,\mathrm{m\,s^{-1}}\) and 150 kPa (gauge) in a 100 mm pipe. The pipe rises 3.0 m and narrows to 60 mm. Find the gauge pressure at the top, ignoring losses.
A: \(v_2 = 2.0 \times (100/60)^2 = 5.56\,\mathrm{m\,s^{-1}}\).
\[\begin{aligned} p_2 &= 150\,000 + 500\,(2.0^2 - 5.556^2) \\ &\quad - 1000 \times 9.81 \times 3.0 \\ &= 107\,\mathrm{kPa} \end{aligned}\]
Q: A Pitot-static tube on a boat reads a pressure difference of 8.0 kPa in water. How fast is the boat moving through the water?
A: \(v = \sqrt{2 \times 8000/1000} = 4.0\,\mathrm{m\,s^{-1}}\).
Q: A siphon hose empties a tank into a drain. The outlet is 1.2 m below the water surface in the tank and the top of the hose is 0.80 m above the surface. Ignoring losses, find the outlet speed and the gauge pressure at the top.
A: Surface to outlet: \(v = \sqrt{2 \times 9.81 \times 1.2} = 4.85\,\mathrm{m\,s^{-1}}\). The hose has one diameter, so the speed at the top is also 4.85. Surface to top: \(0 = p + \tfrac12\rho v^2 + \rho g(0.80)\), so \(p = -7848 - 11\,772 = -19.6\,\mathrm{kPa}\) (gauge).
Q: A tank of plan area \(2.0\,\mathrm{m^2}\) drains through a 25 mm hole (\(C_d = 0.61\)). How long does the level take to fall from 1.5 m to 0.50 m above the hole?
A: \(A_o = \pi \times 0.0125^2 = 4.91 \times 10^{-4}\,\mathrm{m^2}\). \(t = \dfrac{2 \times 2.0 \times (\sqrt{1.5} - \sqrt{0.50})}{0.61 \times 4.909 \times 10^{-4} \times \sqrt{19.62}} = 1560\,\mathrm{s}\), about 26 minutes.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State the difference between gauge pressure and absolute pressure. A car tyre gauge reads 220 kPa. Find the absolute pressure in the tyre.
A: Gauge pressure is measured relative to atmospheric pressure [B1]; absolute pressure is measured from a vacuum [B1]. Absolute \(= 220 + 101 = 321\,\mathrm{kPa}\). [B1]
Q: [4 marks] ★ A hydraulic jack has a small piston 12 mm in diameter and a large piston 60 mm in diameter. A force of 150 N acts on the small piston. Calculate the load the jack can lift, and how far the small piston must move to raise the load 20 mm.
A: \(F = 150 \times (60/12)^2\) [M1] \(= 3750\,\mathrm{N}\) [A1]
The same volume moves: \(s = 20 \times 25\) [M1] \(= 500\,\mathrm{mm}\) [A1]
Q: [6 marks] ★★ An aquarium has a round window 1.2 m in diameter set in a vertical wall. The centre of the window is 3.0 m below the water surface. Calculate (a) the force of the water on the window, (b) the depth of the centre of pressure.
A: (a) \(A = \pi \times 0.60^2 = 1.131\,\mathrm{m^2}\) [B1], \(F = 1000 \times 9.81 \times 3.0 \times 1.131\) [M1] \(= 33.3\,\mathrm{kN}\) [A1]
(b) \(I = \pi \times 1.2^4/64 = 0.1018\,\mathrm{m^4}\) [B1], \(y_p = 3.0 + \dfrac{0.1018}{1.131 \times 3.0}\) [M1] \(= 3.03\,\mathrm{m}\) [A1]
Q: [6 marks] ★★ Air of density \(1.20\,\mathrm{kg\,m^{-3}}\) flows through a Venturi meter in a 200 mm duct with a 100 mm throat, \(C_d = 0.96\). A water manometer between the two tappings shows a level difference of 45 mm. Calculate the flow rate.
H: The manometer liquid is water, the flowing fluid is air. Ignore the weight of the air in the manometer tubes.
A: \(\Delta p = 1000 \times 9.81 \times 0.045\) [M1] \(= 441\,\mathrm{Pa}\) [A1]
\(A_2/A_1 = (100/200)^2 = 0.25\) [B1]
\(v_2 = \sqrt{\dfrac{2 \times 441.45}{1.20 \times (1 - 0.0625)}} = 28.0\,\mathrm{m\,s^{-1}}\) (ideal) [M1] [A1]
\(\dot V = 0.96 \times \pi \times 0.05^2 \times 28.01 = 0.211\,\mathrm{m^3\,s^{-1}}\) [A1]
Q: [6 marks] ★★ A flat-bottomed barge 8.0 m long and 3.0 m wide has a total mass of 18 t. Its centre of gravity is 1.1 m above the bottom. Find the draught and decide whether the barge is stable.
H: Work out \(d\) first, then the heights of \(B\) and \(M\) above the bottom.
A: \(d = \dfrac{18\,000}{1000 \times 8.0 \times 3.0}\) [M1] \(= 0.75\,\mathrm{m}\) [A1]
\(KB = 0.375\,\mathrm{m}\) and \(BM = \dfrac{3.0^2}{12 \times 0.75} = 1.0\,\mathrm{m}\) [M1] [A1]
\(GM = 0.375 + 1.0 - 1.1 = 0.275\,\mathrm{m}\) [A1], positive, so the barge is stable. [B1]
Q: [9 marks] ★★★ An open tank of plan area \(4.0\,\mathrm{m^2}\) holds water 3.0 m deep. A 40 mm nozzle (\(C_d = 0.95\)) at the bottom of one end wall lets water out. The end wall is 1.0 m wide. (a) Calculate the ideal speed of the jet at the start. (b) Calculate the actual flow rate at the start. (c) Find the force of the water on the end wall (take the whole wall) and where it acts. (d) How long does it take for the depth to fall to 2.0 m?
H: For (a), use Torricelli with the full depth.
H: For (d), use the drain-time formula from 3.0 m to 2.0 m.
A: (a) \(v = \sqrt{2 \times 9.81 \times 3.0}\) [M1] \(= 7.67\,\mathrm{m\,s^{-1}}\) [A1]
(b) \(\dot V = 0.95 \times \pi \times 0.02^2 \times 7.672\) [M1] \(= 9.16 \times 10^{-3}\,\mathrm{m^3\,s^{-1}}\) [A1]
(c) \(F = \tfrac12 \times 1000 \times 9.81 \times 1.0 \times 3.0^2 = 44.1\,\mathrm{kN}\) [M1] [A1], acting 1.0 m above the base [B1]
(d) \(t = \dfrac{2 \times 4.0 \times (\sqrt{3.0} - \sqrt{2.0})}{0.95 \times 1.257 \times 10^{-3} \times \sqrt{19.62}}\) [M1] \(= 481\,\mathrm{s}\), about 8 minutes [A1]
Q: [9 marks] ★★★ A 200 mm water main narrows to a 100 mm throat. At the inlet the gauge pressure is 60 kPa and the flow rate is \(80\,\mathrm{L\,s^{-1}}\). Ignore losses. (a) Find the speeds in the main and the throat. (b) Find the gauge pressure at the throat. (c) Find the flow rate at which cavitation would start at the throat, if water boils at 2.34 kPa absolute.
H: For (c), write the throat's absolute pressure in terms of the main speed \(v_1\).
H: The throat speed is \(4v_1\), so \(p_2 = p_1 - \tfrac12\rho v_1^2 (16 - 1)\).
A: (a) \(v_1 = \dfrac{0.080}{\pi \times 0.10^2} = 2.55\,\mathrm{m\,s^{-1}}\) [M1] [A1], \(v_2 = 4 v_1 = 10.2\,\mathrm{m\,s^{-1}}\) [A1]
(b) \(p_2 = 60\,000 + 500(2.546^2 - 10.186^2)\) [M1] \(= 11.4\,\mathrm{kPa}\) (gauge) [A1]
(c) Absolute inlet pressure is 161 kPa [B1]. At cavitation \(2340 = 161\,000 - 500 v_1^2 (16 - 1)\) [M1] so \(v_1 = 4.60\,\mathrm{m\,s^{-1}}\) [A1], giving \(\dot V = 144\,\mathrm{L\,s^{-1}}\) [A1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A tank stands on the ground and holds water to a height \(H\). A small hole in its side at height \(y\) above the ground sends out a horizontal jet. Ignoring losses and air resistance, (a) show that the jet lands a distance \(x = 2\sqrt{y(H - y)}\) from the tank, (b) find the height of hole that sends the jet furthest, (c) show that two different holes can give the same range.
H: The speed at the hole uses the depth \(H - y\); the fall time uses the height \(y\).
H: For (b), maximise \(y(H - y)\).
A: (a) Speed at the hole \(v = \sqrt{2g(H - y)}\) [M1]; fall time from \(y = \tfrac12 g t^2\) gives \(t = \sqrt{2y/g}\) [M1]; \(x = vt = 2\sqrt{y(H - y)}\) [A1]
(b) \(y(H - y)\) is greatest when \(\dfrac{\mathrm d}{\mathrm dy}(Hy - y^2) = H - 2y = 0\) [M1], so \(y = H/2\), with \(x_{\max} = H\) [A1]
(c) Replacing \(y\) by \(H - y\) leaves \(y(H - y)\) unchanged [M1], so holes at heights \(y\) and \(H - y\) have the same range [A1]
Q: [8 marks] ★★★ A hemispherical bowl of radius 0.30 m is full of water. It drains through a 10 mm hole at the bottom (\(C_d = 0.62\)). Find the time to empty it.
H: The water surface at depth \(h\) above the hole is a circle whose radius \(r\) satisfies \(r^2 = R^2 - (R - h)^2 = 2Rh - h^2\).
H: Use \(A(h)\,\mathrm dh/\mathrm dt = -C_d A_o \sqrt{2gh}\) and integrate from \(R\) to 0.
A: \(A(h) = \pi(2Rh - h^2)\) [B1], so \(\pi(2Rh - h^2)\dfrac{\mathrm dh}{\mathrm dt} = -C_d A_o\sqrt{2g}\,h^{1/2}\) [M1]
\(t = \dfrac{\pi}{C_d A_o\sqrt{2g}}\displaystyle\int_0^R \left(2Rh^{1/2} - h^{3/2}\right)\mathrm dh\) [M1] [A1]
\[t = \frac{\pi}{C_d A_o\sqrt{2g}}\left(\frac{4}{3} - \frac{2}{5}\right)R^{5/2} = \frac{14\pi R^{5/2}}{15\,C_d A_o\sqrt{2g}}\] [M1] [A1]
With \(A_o = 7.854 \times 10^{-5}\,\mathrm{m^2}\) and \(R = 0.30\,\mathrm{m}\) [M1], \(t = 670\,\mathrm{s}\), about 11 minutes [A1]
:::

:::quiz
? Three tanks of different shapes are filled with water to the same depth. The pressure on the base is
- greatest in the widest tank
- greatest in the narrowest tank
- greatest in the tank holding most water
+ the same in all three
> Pressure depends only on depth and density: p = ρgh. The shape and the total weight of water do not appear.

? A pressure gauge on a gas cylinder reads zero. The gas in the cylinder is
- a perfect vacuum
+ at atmospheric pressure
- at zero absolute pressure
- at twice atmospheric pressure
> Gauge pressure is measured from the atmosphere. Zero gauge means the absolute pressure equals 101 kPa.

? The resultant water force on a vertical rectangular wall with its top at the surface acts
+ two thirds of the depth below the surface
- half the depth below the surface
- one third of the depth below the surface
- at the bottom of the wall
> Pressure grows with depth, so the force acts below the middle: two thirds of the way down, or one third above the base.

? Why does a loaded steel ship float?
- Steel is less dense than water when shaped into a hull
- Water pushes harder on wider objects
+ The hull displaces water weighing as much as the ship
- The air inside the hull pushes the ship upwards
> Archimedes: upthrust equals the weight of displaced water. The air adds almost nothing, but the hull shape lets the ship displace a large volume.

? Water flows into a section where the pipe diameter halves. The speed there
- halves
- doubles
- stays the same
+ becomes four times as large
> A is proportional to D². A quarter of the area needs four times the speed.

? In a horizontal Venturi meter, the static pressure at the throat is
- higher than upstream, because the water is squeezed
- the same as upstream, because no energy is added
+ lower than upstream, because the water is faster
- zero, because the water moves fastest there
> Bernoulli: at one height, p + ½ρv² is constant, so a higher speed means a lower static pressure.

? Between which two points may you apply Bernoulli's equation directly?
+ Before and inside a short smooth nozzle
- Across a water pump that is running
- At the ends of 500 m of narrow hose
- Across a turbine in a hydroelectric station
> A pump or turbine adds or removes energy, and friction in a long hose removes it. A short smooth nozzle comes close to the ideal.

? Which statement best explains the lift on a wing?
- Air over the top must travel further in the same time
+ The wing turns the airflow downwards
- Air is heavier under the wing than above it
- The upper surface is always longer than the lower
> The equal-transit idea is wrong. A wing lifts by turning air downwards, which goes with a lower pressure above than below.
:::

:::checklist What you can now do
- [ ] I can use gauge and absolute pressure and \(p = \rho g h\), and read barometers and manometers.
- [ ] I can analyse a hydraulic lift and check that energy balances.
- [ ] I can find the force on a flat submerged surface and where it acts.
- [ ] I can use Archimedes' principle to find draught and cargo, and decide whether a floating box is stable.
- [ ] I can use continuity for volume and mass flow, including junctions.
- [ ] I can state the conditions for Bernoulli's equation and use it along a streamline.
- [ ] I can analyse Venturi and orifice meters with a discharge coefficient, and a Pitot tube.
- [ ] I can find the flow from a hole in a tank and the time to drain it.
:::

## Limits of the model

- Real fluids are **viscous**. Friction removes energy, so Bernoulli over-predicts speeds and under-predicts pressure drops. The [next chapter](#eng.flow) adds the losses.
- Gases at high speed compress: above about \(100\,\mathrm{m\,s^{-1}}\) air needs compressible-flow theory.
- Surface tension is ignored; it matters in very narrow tubes and small drops.
- Stability was for small tilts of a box shape. Real ships use curves of righting moment over large angles.

:::recap
- A fluid at rest pushes at right angles to surfaces. Pressure changes pass through it (Pascal): \(F = fA/a\), with energy unchanged.
- \(p = p_{\text{atm}} + \rho g h\); gauge = absolute − atmospheric.
- Force on a flat surface \(F = \rho g \bar y A\), at \(y_p = \bar y + I/(A\bar y)\). Wall from the surface: \(\tfrac12\rho g b H^2\) at \(\tfrac23 H\).
- Upthrust = weight of fluid displaced. A floating box is stable if \(M\) is above \(G\), with \(BM = b^2/(12d)\).
- Continuity: \(\rho A v\) constant; round pipes, speed goes as \(1/D^2\).
- Bernoulli: \(p + \tfrac12\rho v^2 + \rho g z\) constant for steady, incompressible, frictionless flow along a streamline.
- Venturi \(\dot V = C_d A_2\sqrt{2\Delta p/[\rho(1 - (A_2/A_1)^2)]}\); Pitot \(v = \sqrt{2\Delta p/\rho}\); Torricelli \(\sqrt{2gh}\).
- Wings lift by turning the air downwards.
:::

:::links
- watch: [Fluid mechanics](https://efficientengineer.com/fluid-mechanics/) · The Efficient Engineer · animated pressure, continuity and Bernoulli
- practise: [Fluid mechanics self-study quizzes](https://learncheme.com/quiz-yourself/interactive-self-study-modules/) · LearnChemE · interactive questions with worked feedback
- practise: [Problems with hints](https://isaacscience.org/) · Isaac Science · pressure, upthrust and flow problems up to university entry
- explore: [Under pressure](https://phet.colorado.edu/en/simulations/under-pressure) · PhET · pressure against depth in tanks of different shapes
- explore: [Fluid pressure and flow](https://phet.colorado.edu/en/simulations/fluid-pressure-and-flow) · PhET · continuity and pressure in a pipe you can reshape
- read: [Bernoulli's equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/bernoullis-equation/) · NASA Glenn · what it says and when it applies

Links checked 23 December 2026.
:::

Next: [Real flow: pipes, pumps, drag and lift](#eng.flow)

@chapter eng.flow
@title Real flow: pipes, pumps, drag and lift
@level a2
@paper First-year degree: thermofluids
@time 9–11 hours
@summary Real fluids are sticky, and that costs energy. You will find the pressure lost in pipes and fittings, choose pipes and pumps, work out the forces from jets and bends, and calculate the drag and lift on cars, wings and raindrops.

:::why
Bernoulli's equation says a long pipe loses no pressure. Every plumber knows it does. The friction of real flow decides the size of water mains, the power of pumps in heating systems and oil pipelines, the fuel a lorry burns and the speed a raindrop falls. This chapter adds the losses and forces that the ideal theory leaves out.
:::

## Before you start

You need pressure, continuity and Bernoulli from [Fluid mechanics: pressure, continuity and Bernoulli](#eng.fluids), units and dimensionless groups from [Units, dimensions and estimation](#eng.units), momentum from [Dynamics for engineers](#eng.dynamics) and, for one technique, [Numerical solution of equations](#math.p3.numerical).

:::try Warm-up
Q: (#eng.fluids) Water flows at \(1.0\,\mathrm{m\,s^{-1}}\) in a 100 mm pipe that narrows to 50 mm. Find the speed in the narrow part.
A: The area is a quarter, so the speed is \(4.0\,\mathrm{m\,s^{-1}}\).
Q: (#eng.fluids) Find the pressure that 4.0 m of water produces at its base (gauge).
A: \(\rho g h = 1000 \times 9.81 \times 4.0 = 39.2\,\mathrm{kPa}\).
Q: (#eng.units) Find the units of \(\dfrac{\rho v D}{\mu}\) with \(\mu\) in \(\mathrm{Pa\,s}\).
A: \(\mathrm{Pa\,s} = \mathrm{kg\,m^{-1}\,s^{-1}}\), so the units are \(\dfrac{\mathrm{kg\,m^{-3}} \cdot \mathrm{m\,s^{-1}} \cdot \mathrm m}{\mathrm{kg\,m^{-1}\,s^{-1}}}\), which cancel: the group is dimensionless.
:::

## Viscosity

Pour water and then honey. Honey resists flowing far more. That resistance to being sheared is **viscosity**.

:::def Dynamic viscosity, \(\mu\)
A measure of a fluid's resistance to shearing: the shear stress needed to make layers of the fluid slide past each other with a velocity gradient of 1 per second. Unit: \(\mathrm{Pa\,s}\) (the same as \(\mathrm{N\,s\,m^{-2}}\)).
:::

Put a thin layer of oil between two flat plates, hold the bottom one and slide the top one. The oil **sticks** to both surfaces: at the fixed plate it is at rest, at the moving plate it moves with the plate. This is the **no-slip condition**, and it holds for almost every fluid you will meet. In between, the speed changes smoothly.

:::html
<figure class="fig small"><svg viewBox="0 0 330 152" role="img" aria-label="A thin layer of oil between two flat plates. The top plate moves to the right at speed U; the bottom plate is fixed. Velocity arrows in the oil grow evenly from zero at the bottom to U at the top."><rect class="fm2" x="30" y="42" width="270" height="80"/><rect class="f2 s-ink sw1" x="30" y="26" width="270" height="16"/><rect class="f2 s-ink sw1" x="30" y="122" width="270" height="10"/><path class="ln-m thin" d="M90 42L90 122"/><path class="c2" d="M90 106L112 106" marker-end="url(#ahs)"/><path class="c2" d="M90 90L134 90" marker-end="url(#ahs)"/><path class="c2" d="M90 74L156 74" marker-end="url(#ahs)"/><path class="c2" d="M90 58L178 58" marker-end="url(#ahs)"/><path class="c2" d="M90 45L200 45" marker-end="url(#ahs)"/><path class="c2 dash" d="M90 122L200 45"/><path class="c1 sw2" d="M250 14L296 14" marker-end="url(#ahs)"/><text class="tl" x="242" y="18" text-anchor="end">U</text><text class="tl" x="30" y="18">moving plate</text><text class="tl" x="165" y="148" text-anchor="middle">fixed plate</text><path class="ln-m thin" d="M260 42L260 122"/><path class="ln-m thin" d="M255 42L265 42"/><path class="ln-m thin" d="M255 122L265 122"/><text class="tl" x="270" y="86">h</text><text class="tl" x="215" y="100" text-anchor="middle">oil</text></svg><figcaption>Oil between a moving plate and a fixed one. The oil sticks to both, so its velocity changes steadily across the gap.</figcaption></figure>
:::

:::formula Newton's law of viscosity
\[\tau = \mu\,\frac{\mathrm du}{\mathrm dy}\]
\(\tau\) is the shear stress between layers (Pa), \(u\) the fluid velocity parallel to the plates and \(y\) the distance across the flow. For a thin gap with a linear profile, \(\mathrm du/\mathrm dy = U/h\). Fluids that obey it, such as water, air and most oils, are called **Newtonian**.
:::

Typical values are \(\mu = 1.00 \times 10^{-3}\,\mathrm{Pa\,s}\) for water and \(1.8 \times 10^{-5}\,\mathrm{Pa\,s}\) for air. Liquids get thinner when warm; gases get slightly thicker. Some fluids, such as paint, ketchup and blood, do not have one fixed viscosity; they are called **non-Newtonian**.

You will also see **kinematic viscosity** \(\nu = \mu/\rho\), in \(\mathrm{m^2\,s^{-1}}\). It is about \(1.0 \times 10^{-6}\) for water and \(1.5 \times 10^{-5}\) for air. (Air is less viscous than water, but its \(\nu\) is larger because it is so light.)

:::eg A flat tray of area \(0.20\,\mathrm{m^2}\) slides at \(0.80\,\mathrm{m\,s^{-1}}\) over a film of oil 0.50 mm thick (\(\mu = 0.10\,\mathrm{Pa\,s}\)). Find the force needed and the power used.
**Stress:** \(\tau = 0.10 \times \dfrac{0.80}{0.00050} = 160\,\mathrm{Pa}\) [M1] [A1]

**Force:** \(F = \tau A = 160 \times 0.20 = 32\,\mathrm{N}\) [A1]

**Power:** \(P = Fv = 32 \times 0.80 = 25.6\,\mathrm W\) [B1]

**Check.** Halving the film thickness would double the force. Thin films are stiff to slide, but they keep the metal parts apart.
:::

:::eg A shaft of diameter 50 mm runs at 1500 rev/min in a bearing 80 mm long. The radial clearance is 0.050 mm and is full of oil (\(\mu = 0.030\,\mathrm{Pa\,s}\)). Assume the oil film stays even all round. Find the power lost and suggest how to reduce it.
**Surface speed:** \(\omega = 1500 \times \dfrac{2\pi}{60} = 157.1\,\mathrm{rad\,s^{-1}}\), \(U = \omega r = 157.1 \times 0.025 = 3.93\,\mathrm{m\,s^{-1}}\) [M1]

**Shear stress:** \(\tau = 0.030 \times \dfrac{3.927}{0.000050} = 2356\,\mathrm{Pa}\) [A1]

**Force and torque:** \(A = \pi D L = \pi \times 0.050 \times 0.080 = 0.01257\,\mathrm{m^2}\), so \(F = 2356 \times 0.01257 = 29.6\,\mathrm N\) and \(T = Fr = 0.740\,\mathrm{N\,m}\) [M1] [A1]

**Power:** \(P = T\omega = 0.740 \times 157.1 = 116\,\mathrm W\) [A1]

**Decision.** A thinner oil or a slightly wider clearance lowers the loss, but a film that is too thin can break and let metal touch metal. An engineer picks the thinnest oil that keeps the film at the working temperature. [B1]
:::

## Laminar and turbulent flow

Turn a tap on gently and the water leaves as a clear, smooth rod. Open it fully and it becomes rough and cloudy. The flow has changed its character.

:::def Laminar flow
Smooth flow in layers that slide over one another without mixing, with each particle following a steady path.
:::

:::def Turbulent flow
Irregular flow full of swirling eddies that mix the fluid across the pipe. The velocity at a point fluctuates from moment to moment.
:::

:::story Dye in a glass tube
In 1883, at Owens College in Manchester (now the University of Manchester), Osborne Reynolds let water flow from a large glass-walled tank through a glass tube and fed a thin thread of dye into the mouth of the tube. At low speeds the thread stayed straight and sharp. As he opened the valve further, it broke up into swirls that filled the tube. The speed at which this happened depended on the pipe size and on the viscosity, together.
:::

What decides which you get is one dimensionless number.

:::def Reynolds number, \(Re\)
\(Re = \dfrac{\rho v D}{\mu} = \dfrac{vD}{\nu}\), the ratio that compares the effects of a fluid's momentum (inertia) with those of its viscosity. For a pipe, \(v\) is the mean velocity and \(D\) the internal diameter.
:::

:::key Laminar or turbulent in a pipe
- \(Re\) below about **2000**: laminar.
- \(Re\) above about **4000**: turbulent.
- In between: transitional. The flow flips between the two and the friction is uncertain.

For flow past a body, \(Re\) uses the body's size instead of \(D\), and the changeover happens at very different numbers.
:::

:::warn Use the right length
In a pipe, \(Re\) uses the internal **diameter**, not the radius and not the pipe's length. Using the radius halves \(Re\) and can turn a turbulent flow into a "laminar" one.
:::

:::eg Water flows at \(0.50\,\mathrm{m\,s^{-1}}\) in a 20 mm pipe. Is it laminar or turbulent? What is the largest speed at which it would be laminar?
\[Re = \frac{1000 \times 0.50 \times 0.020}{1.00 \times 10^{-3}} = 10\,000\] [M1] [A1]

Above 4000, so **turbulent**. [B1]

Laminar flow needs \(Re < 2000\): \(v < \dfrac{2000 \times 1.00 \times 10^{-3}}{1000 \times 0.020} = 0.10\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Check.** 0.10 m s⁻¹ is a mere trickle, so almost all water flow in houses is turbulent. Laminar flow belongs to slow, thick or very small flows: oil lines, blood in tiny vessels, micro-channels.
:::

The two kinds of flow also spread the velocity across the pipe in very different ways.

:::html
<figure class="fig small"><svg viewBox="0 0 330 250" role="img" aria-label="Two pipes seen from the side. Top: laminar flow, a parabolic velocity profile whose centre speed is twice the mean speed V. Bottom: turbulent flow, a flat blunt profile whose centre speed is only about 1.2 times V."><path class="ln thick" d="M20 30L310 30"/><path class="ln thick" d="M20 114L310 114"/><path class="ln-m thin" d="M60 30L60 114"/><path class="c1 sw2" d="M60 30L68.9 31.1L77.6 32.1L86 33.1L94.2 34.2L102.2 35.2L110 36.3L117.5 37.4L124.8 38.4L131.9 39.4L138.8 40.5L145.4 41.5L151.8 42.6L158 43.6L163.9 44.7L169.7 45.8L175.2 46.8L180.5 47.9L185.6 48.9L190.4 50L195 51L199.4 52L203.6 53.1L207.5 54.1L211.2 55.2L214.7 56.2L218 57.3L221 58.4L223.8 59.4L226.4 60.5L228.8 61.5L230.9 62.5L232.8 63.6L234.5 64.7L236 65.7L237.2 66.8L238.2 67.8L239 68.9L239.5 69.9L239.9 71L240 72L239.9 73L239.5 74.1L239 75.1L238.2 76.2L237.2 77.2L236 78.3L234.5 79.3L232.8 80.4L230.9 81.5L228.8 82.5L226.4 83.5L223.8 84.6L221 85.7L217.9 86.7L214.7 87.8L211.2 88.8L207.5 89.8L203.6 90.9L199.4 92L195 93L190.4 94L185.6 95.1L180.5 96.2L175.2 97.2L169.7 98.2L164 99.3L158 100.3L151.8 101.4L145.4 102.5L138.8 103.5L131.9 104.5L124.8 105.6L117.5 106.7L109.9 107.7L102.2 108.8L94.2 109.8L86 110.8L77.6 111.9L68.9 113L60 114"/><path class="c2" d="M60 40.5L136.8 40.5" marker-end="url(#ahs)"/><path class="c2" d="M60 51L193 51" marker-end="url(#ahs)"/><path class="c2" d="M60 61.5L226.8 61.5" marker-end="url(#ahs)"/><path class="c2" d="M60 72L238 72" marker-end="url(#ahs)"/><path class="c2" d="M60 82.5L226.8 82.5" marker-end="url(#ahs)"/><path class="c2" d="M60 93L193 93" marker-end="url(#ahs)"/><path class="c2" d="M60 103.5L136.8 103.5" marker-end="url(#ahs)"/><path class="ln-m thin dash" d="M150 30L150 114"/><text class="tl" x="306" y="77" text-anchor="end">laminar</text><path class="ln thick" d="M20 150L310 150"/><path class="ln thick" d="M20 234L310 234"/><path class="ln-m thin" d="M60 150L60 234"/><path class="c1 sw2" d="M60 150L125.1 151.1L131.8 152.1L136.1 153.2L139.3 154.2L141.9 155.2L144 156.3L145.9 157.3L147.6 158.4L149.1 159.4L150.4 160.5L151.6 161.6L152.8 162.6L153.9 163.7L154.9 164.7L155.8 165.8L156.7 166.8L157.5 167.8L158.3 168.9L159.1 169.9L159.8 171L160.5 172.1L161.2 173.1L161.8 174.2L162.4 175.2L163 176.2L163.6 177.3L164.2 178.3L164.7 179.4L165.3 180.4L165.8 181.5L166.3 182.6L166.7 183.6L167.2 184.7L167.7 185.7L168.1 186.8L168.6 187.8L169 188.8L169.4 189.9L169.8 190.9L170.2 192L169.8 193L169.4 194.1L169 195.2L168.6 196.2L168.1 197.2L167.7 198.3L167.2 199.3L166.7 200.4L166.3 201.4L165.8 202.5L165.3 203.6L164.7 204.6L164.2 205.7L163.6 206.7L163 207.8L162.4 208.8L161.8 209.8L161.2 210.9L160.5 211.9L159.8 213L159.1 214.1L158.3 215.1L157.5 216.2L156.7 217.2L155.8 218.2L154.9 219.3L153.9 220.3L152.8 221.4L151.6 222.4L150.4 223.5L149.1 224.6L147.6 225.6L145.9 226.7L144 227.7L141.9 228.8L139.3 229.8L136.1 230.8L131.8 231.9L125.1 232.9L60 234"/><path class="c2" d="M60 160.5L148.4 160.5" marker-end="url(#ahs)"/><path class="c2" d="M60 171L157.8 171" marker-end="url(#ahs)"/><path class="c2" d="M60 181.5L163.8 181.5" marker-end="url(#ahs)"/><path class="c2" d="M60 192L168.2 192" marker-end="url(#ahs)"/><path class="c2" d="M60 202.5L163.8 202.5" marker-end="url(#ahs)"/><path class="c2" d="M60 213L157.8 213" marker-end="url(#ahs)"/><path class="c2" d="M60 223.5L148.4 223.5" marker-end="url(#ahs)"/><path class="ln-m thin dash" d="M150 150L150 234"/><text class="tl" x="306" y="197" text-anchor="end">turbulent</text><text class="tl" x="150" y="20" text-anchor="middle">V (mean)</text><text class="tl" x="150" y="140" text-anchor="middle">V (mean)</text></svg><figcaption>Velocity across a pipe with the same mean speed V (dashed). Laminar flow is a parabola with twice the mean speed at the centre; turbulent flow is much flatter.</figcaption></figure>
:::

In laminar flow the fluid at the centre moves at **twice** the mean speed. In turbulent flow the eddies carry fast fluid outwards, so the profile is flat, with a thin layer near the wall where the speed drops steeply to zero.

## Losing head in pipes

Friction turns some of the flow's energy into heat. Engineers measure the loss as a height.

:::def Head loss, \(h_L\)
The energy lost per unit weight of fluid between two points, expressed as a height of the fluid. The pressure drop it causes in a level pipe of constant size is \(\Delta p = \rho g h_L\).
:::

Head is convenient: a loss of 3 m means the same as lifting the water 3 m higher. For straight pipes it follows one formula, whatever the flow regime.

:::formula Darcy–Weisbach equation
\[h_f = f\,\frac{L}{D}\,\frac{v^2}{2g}\]
\(h_f\) is the friction head loss (m), \(f\) the **Darcy** friction factor (no units), \(L\) the pipe length, \(D\) its internal diameter and \(v\) the mean velocity. The term \(v^2/2g\) is the **velocity head**.
:::

:::warn Darcy or Fanning?
Some books and data sheets use the **Fanning** friction factor, which is a quarter of the Darcy value. If a laminar formula reads \(f = 16/Re\), it is Fanning; this course always uses Darcy, where \(f = 64/Re\).
:::

:::proof Why the formula has this shape
Look at a length \(L\) of level pipe of diameter \(D\) in steady flow. The fluid does not speed up, so the forces on it balance.

The pressure difference pushes it forward with \(\Delta p \times \pi D^2/4\).

The wall drags it back with a shear stress \(\tau_w\) over the area \(\pi D L\).

So \(\Delta p = 4\tau_w L/D\).

Define the friction factor by comparing the wall stress with the dynamic pressure: \(f = 8\tau_w/(\rho v^2)\).

Then \(\Delta p = f\,\dfrac{L}{D}\,\tfrac12 \rho v^2\), and dividing by \(\rho g\) gives \(h_f = f\dfrac{L}{D}\dfrac{v^2}{2g}\).

The Fanning factor is \(\tau_w/(\tfrac12\rho v^2)\), which is why it is a quarter of the Darcy one.
:::

The work of real flow is all in finding \(f\). Everything else is bookkeeping.

### Laminar flow: an exact result

For laminar flow, the pressure drop can be worked out from Newton's law of viscosity alone. The result is for **fully developed** flow: far enough from the pipe entrance that the velocity profile (the way the speed varies across the pipe) has stopped changing along the pipe.

:::formula Laminar pipe flow (Hagen–Poiseuille)
\[\Delta p = \frac{128\,\mu L \dot V}{\pi D^4} \qquad\text{equivalently}\qquad f = \frac{64}{Re}\]
Valid for laminar flow (\(Re < 2000\)) of a Newtonian fluid in a straight round pipe.
:::

:::proof examinable Where the parabola and \(D^4\) come from
Take a cylinder of fluid of radius \(r\) and length \(L\), centred in a pipe of radius \(R\), moving at constant speed.

Pressure pushes it along with \(\Delta p\,\pi r^2\); viscous stress on its curved surface holds it back with \(\tau\,2\pi r L\).

They balance, so \(\tau = \Delta p\,r/(2L)\).

Newton's law gives \(\tau = -\mu\,\mathrm du/\mathrm dr\) (speed falls as \(r\) grows). So \(\dfrac{\mathrm du}{\mathrm dr} = -\dfrac{\Delta p\, r}{2\mu L}\).

Integrate with \(u = 0\) at the wall: \(u = \dfrac{\Delta p}{4\mu L}\left(R^2 - r^2\right)\), a parabola.

The flow through a thin ring is \(u \times 2\pi r\,\mathrm dr\), so \(\dot V = \displaystyle\int_0^R u\,2\pi r\,\mathrm dr = \dfrac{\pi \Delta p R^4}{8\mu L}\).

With \(R = D/2\), this is \(\Delta p = \dfrac{128\mu L\dot V}{\pi D^4}\).
:::

The mean speed is \(\dot V/(\pi R^2) = \Delta p R^2/(8\mu L)\), exactly half the centre speed. And the flow depends on \(D^4\): a pipe 10% wider carries about 46% more for the same pressure.

:::eg Oil (\(\rho = 870\,\mathrm{kg\,m^{-3}}\), \(\mu = 0.10\,\mathrm{Pa\,s}\)) is pumped along 20 m of pipe of internal diameter 50 mm at \(2.0\,\mathrm{L\,s^{-1}}\). Find the pressure drop and the ideal pumping power.
**Speed and regime:** \(v = \dfrac{0.0020}{\pi \times 0.025^2} = 1.019\,\mathrm{m\,s^{-1}}\) and \(Re = \dfrac{870 \times 1.019 \times 0.050}{0.10} = 443\): laminar. [M1] [A1]

\[\Delta p = \frac{128 \times 0.10 \times 20 \times 0.0020}{\pi \times 0.050^4} = 26.1\,\mathrm{kPa}\] [M1] [A1]

**Power** to push against this: \(P = \Delta p\,\dot V = 26\,076 \times 0.0020 = 52.2\,\mathrm W\) [B1]

**Check with Darcy:** \(f = 64/443 = 0.1444\), \(h_f = 0.1444 \times \dfrac{20}{0.050} \times \dfrac{1.019^2}{2 \times 9.81} = 3.06\,\mathrm m\), and \(\rho g h_f = 870 \times 9.81 \times 3.06 = 26.1\,\mathrm{kPa}\). The two methods agree.
:::

### Turbulent flow: roughness and the Haaland formula

In turbulent flow no exact formula exists. The friction factor depends on \(Re\) and on how rough the pipe wall is.

:::def Relative roughness, \(\varepsilon/D\)
The typical height \(\varepsilon\) of the bumps on a pipe's inner wall divided by the pipe's internal diameter. It has no units.
:::

| Pipe material | Roughness \(\varepsilon\) / mm |
|---|---|
| PVC and smooth plastic | 0.0015–0.007 |
| Drawn copper | 0.001–0.002 |
| Commercial steel | 0.045–0.09 |
| Galvanised steel | 0.15 |
| New cast iron | 0.25–0.8 |

These are typical values (from The Engineering ToolBox). Old, corroded pipes are far rougher than new ones.

Engineers used to read \(f\) from the **Moody chart**, a graph on logarithmic axes of \(f\) against \(Re\), with one curve for each value of \(\varepsilon/D\). On the left is the straight laminar line \(f = 64/Re\); beyond \(Re \approx 4000\) the turbulent curves fan out, falling gently and then flattening where roughness takes over. A formula that fits the turbulent curves well is easier to use.

:::formula Haaland formula (turbulent flow)
\[\frac{1}{\sqrt f} = -1.8 \log_{10}\left[\left(\frac{\varepsilon/D}{3.7}\right)^{1.11} + \frac{6.9}{Re}\right]\]
Gives the Darcy friction factor \(f\) for turbulent flow. Use the base-10 logarithm, then square and take the reciprocal.
:::

:::eg A house is supplied through 30 m of drawn copper pipe of internal diameter 20 mm (\(\varepsilon = 0.0015\,\mathrm{mm}\)). The flow is \(0.30\,\mathrm{L\,s^{-1}}\). Use the Haaland formula to find the friction head loss.
**Speed and \(Re\):** \(v = \dfrac{0.00030}{\pi \times 0.010^2} = 0.955\,\mathrm{m\,s^{-1}}\), \(Re = \dfrac{1000 \times 0.955 \times 0.020}{1.00 \times 10^{-3}} = 19\,100\): turbulent. [M1] [A1]

**Relative roughness:** \(\varepsilon/D = 0.0015/20 = 7.5 \times 10^{-5}\) [B1]

**Haaland:** \(\dfrac{1}{\sqrt f} = -1.8\log_{10}\left[\left(\dfrac{7.5 \times 10^{-5}}{3.7}\right)^{1.11} + \dfrac{6.9}{19\,099}\right]\), giving \(f = 0.0262\) [M1] [A1]

\[h_f = 0.02616 \times \frac{30}{0.020} \times \frac{0.955^2}{2 \times 9.81} = 1.82\,\mathrm m\] [M1] [A1]

**Check.** A smooth pipe at this \(Re\) has \(f\) of roughly 0.026, and roughness barely matters here. A loss of 1.8 m means about 18 kPa, a modest share of a mains pressure.
:::

The most important lesson is what happens when the pipe gets smaller. Keep the flow rate and halve \(D\). The speed rises 4 times (area is a quarter), so \(v^2\) rises 16 times; and \(L/D\) doubles. With the same \(f\), the friction loss is **32 times** larger. In laminar flow it is \(D^4\) that counts, so the factor is 16.

:::warn Small pipes are expensive
Friction loss in turbulent flow goes roughly as \(1/D^5\). A slightly bigger pipe often saves far more pumping power than it costs.
:::

### Finding the flow instead of the loss

So far you knew the flow and wanted the loss. Often the question is the other way round: a given head drives water through a given pipe, and you want the flow. Now \(f\) depends on \(Re\), \(Re\) depends on \(v\), and \(v\) is what you want. Guess, calculate, and improve the guess.

:::steps
1. Write the head balance with \(v\) unknown: available head \(= \left(f\dfrac LD + \sum K\right)\dfrac{v^2}{2g}\), and rearrange for \(v\).
2. Guess \(f = 0.02\) and find \(v\).
3. Find \(Re\), then a better \(f\) from Haaland.
4. Repeat until \(f\) stops changing. Three or four rounds are usually enough.
:::

:::eg A header tank drains through 40 m of 25 mm PVC pipe (\(\varepsilon = 0.005\,\mathrm{mm}\)) to an outlet 4.0 m below the water surface. The fittings and the exit give \(\sum K = 3.5\). Find the flow rate. Use the Haaland formula.
**Balance:** \(4.0 = (1600 f + 3.5)\,\dfrac{v^2}{19.62}\), so \(v = \sqrt{\dfrac{78.48}{1600 f + 3.5}}\) [M1]

**First guess** \(f = 0.020\): \(v = 1.49\,\mathrm{m\,s^{-1}}\), \(Re = 37\,200\) [M1]

**Second:** Haaland gives \(f = 0.0227\), so \(v = 1.40\,\mathrm{m\,s^{-1}}\) and \(Re = 35\,100\) [M1]

**Third:** \(f = 0.0229\), \(v = 1.397\), and the next step gives \(f = 0.0230\). It has settled: \(v = 1.40\,\mathrm{m\,s^{-1}}\). [A1]

\[\dot V = 1.396 \times \pi \times 0.0125^2 = 6.85 \times 10^{-4}\,\mathrm{m^3\,s^{-1}}\] [A1]

That is 0.69 L s⁻¹.

**Check.** Without any friction Torricelli would give \(\sqrt{2 \times 9.81 \times 4.0} = 8.9\,\mathrm{m\,s^{-1}}\). The pipe cuts it to under a sixth, which shows how much a long narrow pipe costs.
:::

### Ducts that are not round

Ventilation ducts are usually rectangles. Use the **hydraulic diameter** in place of \(D\) in \(Re\), the roughness ratio and Darcy–Weisbach:

:::key Hydraulic diameter
\[D_h = \frac{4A}{P}\]
\(A\) is the flow area and \(P\) the **wetted perimeter**: the length of wall that the fluid touches, measured round one cross-section. For a round pipe it gives back \(D\). The velocity is still the real flow rate divided by the real area. It works well for turbulent flow; for laminar flow it is only rough.
:::

:::eg Air (\(\rho = 1.20\,\mathrm{kg\,m^{-3}}\), \(\mu = 1.8 \times 10^{-5}\,\mathrm{Pa\,s}\)) flows at \(4.0\,\mathrm{m\,s^{-1}}\) along 20 m of rectangular duct 400 mm by 200 mm of galvanised steel (\(\varepsilon = 0.15\,\mathrm{mm}\)). Find the pressure drop.
**Hydraulic diameter:** \(D_h = \dfrac{4 \times 0.40 \times 0.20}{2 \times (0.40 + 0.20)} = 0.267\,\mathrm m\) [M1] [A1]

\(Re = \dfrac{1.20 \times 4.0 \times 0.2667}{1.8 \times 10^{-5}} = 71\,100\) and \(\varepsilon/D_h = 5.6 \times 10^{-4}\), so Haaland gives \(f = 0.0213\). [M1] [A1]

\[\Delta p = 0.02126 \times \frac{20}{0.2667} \times \tfrac12 \times 1.20 \times 4.0^2 = 15.3\,\mathrm{Pa}\] [M1] [A1]

**Check.** Fans work against small pressures like this, far smaller than the kilopascals of water pipes, because air is light.
:::

## Fittings and minor losses

Bends, valves and tanks disturb the flow and cause their own losses.

:::def Loss coefficient, \(K\)
The head lost at a fitting, measured in velocity heads: \(h_m = K\dfrac{v^2}{2g}\). The total for several fittings is \(\left(\sum K\right)\dfrac{v^2}{2g}\).
:::

| Fitting | \(K\) (typical) |
|---|---|
| 90° elbow, threaded | 1.5 |
| 90° long-radius elbow, threaded | 0.7 |
| 90° elbow, flanged | 0.3 |
| Globe valve, open | 10 |
| Gate valve, open | 0.15 |
| Gate valve, half closed | 2.1 |
| Ball valve, open | 0.05 |
| Sharp-edged entrance from a tank | 0.5 |
| Exit into a large tank or the air | 1.0 |

At an exit, all the kinetic energy of the jet is thrown away, which is why \(K = 1\). Fittings are called "minor" losses, but in a short system with many valves they can be larger than the pipe friction.

:::key System head
The head a source must supply to push a flow \(\dot V\) through a system:
\[H = \Delta z + \frac{\Delta p}{\rho g} + \left(f\frac{L}{D} + \sum K\right)\frac{v^2}{2g}\]
\(\Delta z\) is the rise in height and \(\Delta p\) the rise in pressure between the start and the end (zero if both are open tanks).
:::

:::eg The copper pipe above rises 5.0 m to a tap open to the air. It has six threaded 90° elbows, one open gate valve and the exit at the tap. The water main can supply as little as 100 kPa (gauge). Is 20 mm pipe large enough? Would 15 mm do, at the same \(0.30\,\mathrm{L\,s^{-1}}\)?
**Fittings:** \(\sum K = 6 \times 1.5 + 0.15 + 1.0 = 10.15\) [B1]

**20 mm:** \(h_m = 10.15 \times \dfrac{0.955^2}{2 \times 9.81} = 0.47\,\mathrm m\), so \(H = 5.0 + 1.82 + 0.47 = 7.30\,\mathrm m\) [M1] [A1]

**15 mm:** \(v = 1.698\,\mathrm{m\,s^{-1}}\), \(Re = 25\,500\), \(f = 0.0244\), \(h_f = 7.18\,\mathrm m\) and \(h_m = 1.49\,\mathrm m\), so \(H = 13.7\,\mathrm m\) [M1] [A1]

**Available head:** \(\dfrac{100\,000}{1000 \times 9.81} = 10.2\,\mathrm m\) [B1]

**Decision.** 15 mm needs 13.7 m and the main gives only 10.2 m: the tap would run slowly. Use **20 mm**, which needs 7.3 m. [B1]
:::

The widget below does these sums for you. It starts with the house pipe above. Halve \(D\) from 20 mm to 10 mm and watch the friction bar. Then set \(\sum K\) to 30, and see which loss dominates for a short pipe. The small chart shows where your point sits among the friction-factor curves.

:::html
<div class="widget" data-w="eng-pipe" data-l="30" data-d="20" data-eps="0.0015" data-flow="0.30" data-dz="5" data-k="10.15" data-eta="0.6"></div>
:::

You should have seen the friction head jump about 27 times when \(D\) halves. It is a little less than 32 because \(Re\) doubles at the same time, which lowers \(f\). With a short pipe and many fittings, the fittings win.

## Pipes in series and in parallel

Real systems are networks. Two rules take you a long way.

:::key Combining pipes
- **In series:** the same flow goes through each pipe; add the head losses.
- **In parallel** (between the same two junctions): each branch loses the **same** head; add the flows.
:::

For turbulent flow with \(f\) roughly fixed, each pipe's loss can be written \(h = k\dot V^2\), with \(k\) worked out once from \(f\), \(L\) and \(D\).

:::eg Two pipes run side by side between the same two junctions, with \(h = 0.50\dot V_A^2\) and \(h = 2.0\dot V_B^2\) (\(h\) in m, \(\dot V\) in L s⁻¹). The total flow is \(6.0\,\mathrm{L\,s^{-1}}\). Find the flow in each and the head lost. What would be lost if the pipes were joined end to end instead?
**Same head:** \(0.50 \dot V_A^2 = 2.0 \dot V_B^2\), so \(\dot V_A = 2\dot V_B\) [M1]

With \(\dot V_A + \dot V_B = 6.0\): \(\dot V_A = 4.0\) and \(\dot V_B = 2.0\,\mathrm{L\,s^{-1}}\) [A1]

\(h = 0.50 \times 4.0^2 = 8.0\,\mathrm m\) [A1]

**In series** the whole 6.0 L s⁻¹ passes through both: \(h = (0.50 + 2.0) \times 6.0^2 = 90\,\mathrm m\) [M1] [A1]

**Check.** Parallel pipes share the flow and each loses far less, so the pair is far easier to push water through than either pipe in line with the other.
:::

## Pumps

A pump adds energy to a flow. Bernoulli with a pump and losses reads, from point 1 to point 2:

:::formula Extended Bernoulli equation
\[\frac{p_1}{\rho g} + \frac{v_1^2}{2g} + z_1 + h_{\text{pump}} = \frac{p_2}{\rho g} + \frac{v_2^2}{2g} + z_2 + h_L\]
\(h_{\text{pump}}\) is the head added by the pump and \(h_L\) all the losses between 1 and 2. A turbine would take head out, with \(h_{\text{pump}}\) negative.
:::

:::def Pump head, \(H\)
The energy a pump adds to each unit weight of fluid, expressed as a height. It equals the system head at the flow the pump delivers.
:::

:::formula Pump power
\[P_{\text{water}} = \rho g \dot V H \qquad\qquad P_{\text{input}} = \frac{\rho g \dot V H}{\eta}\]
\(\dot V\) is the flow rate (m³ s⁻¹), \(H\) the pump head (m) and \(\eta\) the pump efficiency. The input is always **larger** than the useful water power.
:::

:::eg A pump lifts water from a sump to a tank whose surface is 18 m higher, through 60 m of 80 mm commercial steel pipe (\(\varepsilon = 0.045\,\mathrm{mm}\)) with \(\sum K = 8\) (entrance, bends, valves and exit). It must deliver \(12\,\mathrm{L\,s^{-1}}\) and has an efficiency of 0.65. Choose a motor from 3.0, 4.0 and 5.5 kW.
**Speed and \(Re\):** \(v = \dfrac{0.012}{\pi \times 0.040^2} = 2.387\,\mathrm{m\,s^{-1}}\), \(Re = 191\,000\), \(\varepsilon/D = 5.6 \times 10^{-4}\) [M1]

**Haaland:** \(f = 0.0190\) [A1]

**Losses:** \(\dfrac{v^2}{2g} = 0.2905\,\mathrm m\), so \(h_f = 0.0190 \times \dfrac{60}{0.080} \times 0.2905 = 4.15\,\mathrm m\) and \(h_m = 8 \times 0.2905 = 2.32\,\mathrm m\) [M1] [A1]

**System head:** \(H = 18 + 4.15 + 2.32 = 24.47\,\mathrm m\) [A1]

**Power:** \(P_{\text{input}} = \dfrac{1000 \times 9.81 \times 0.012 \times 24.47}{0.65} = 4.43\,\mathrm{kW}\) [M1] [A1]

**Decision.** 4.0 kW is too small; choose the **5.5 kW** motor, which leaves a margin for wear and roughening of the pipe. [B1]

**Check.** Lifting alone needs \(\rho g \dot V \Delta z = 2.12\,\mathrm{kW}\) of water power. Pipe friction and fittings add about a third on top.
:::

:::warn Efficiency upside down
Input power is water power **divided** by the efficiency. Multiplying gives a pump that uses less energy than it delivers, which is impossible.
:::

### Where to put the pump

A pump cannot pull water from any height you like. The pressure at its inlet is atmospheric pressure minus what it takes to lift, speed up and drag the water there:

\[p_{\text{in,abs}} = p_{\text{atm}} - \rho g (z_s + h_{L,s}) - \tfrac12\rho v^2\]

Here \(z_s\) is the height of the pump above the water surface and \(h_{L,s}\) the loss in the suction pipe. If \(p_{\text{in,abs}}\) drops to the vapour pressure, the water boils inside the pump and **cavitation** damages it.

:::eg A pump sits 3.0 m above a sump. The suction pipe loses 1.2 m of head and carries water at \(2.0\,\mathrm{m\,s^{-1}}\). Find the inlet pressure (absolute), and the greatest height above the sump at which the pump would avoid boiling water at 2.34 kPa.
\[p_{\text{in}} = 101\,000 - 9810 \times (3.0 + 1.2) - 500 \times 2.0^2\] [M1]
\[= 57.8\,\mathrm{kPa}\] [A1]

That is well above 2.34 kPa. [B1]

**Highest position:** set \(p_{\text{in}} = 2340\): \(z_s = \dfrac{101\,000 - 2340 - 2000}{9810} - 1.2 = 8.65\,\mathrm m\) [M1] [A1]

**Decision.** Real pumps need a margin above the vapour pressure (the maker states it as the required net positive suction head), so keep the pump well below 8.65 m, ideally below the water surface. [B1]
:::

## Matching the pump to the system

A real pump does not give the same head at every flow. Its maker supplies a **pump curve**: head against flow rate, falling as the flow increases. Your system needs more head the more you push through it: the **system curve**.

:::def Operating point
The flow rate and head at which a pump's curve crosses the system curve. The pump and the pipework settle there, whatever anyone would like.
:::

For turbulent flow the losses go roughly as \(\dot V^2\), so a system curve is often written \(H = H_0 + k\dot V^2\), where \(H_0\) is the static lift and \(k\) comes from the pipe at the design flow. Here \(\dot V\) is in \(\mathrm{L\,s^{-1}}\) and \(H\) in metres.

:::plot A pump curve H = 30 − 0.5V̇² and a system curve H = 10 + 0.8V̇² (V̇ in L/s, H in m). They cross at the operating point.
--f "30-0.5*x**2+0*sqrt(6.4-x)" --label "pump" --f "10+0.8*x**2+0*sqrt(6-x)" --label "system" --x 0 8 --y 0 45 --xlabel "flow / L/s" --ylabel "head / m" --pt "3.92,22.3,operating point@w" --legend tr
:::

:::eg A pump has the curve \(H = 30 - 0.5\dot V^2\) and serves a system \(H = 10 + 0.80\dot V^2\) (\(\dot V\) in L s⁻¹, \(H\) in m). The pump efficiency at this point is 0.60. Find the operating point and input power.
At the operating point the heads are equal: \(30 - 0.5\dot V^2 = 10 + 0.80\dot V^2\) [M1]
\(\dot V^2 = \dfrac{20}{1.3}\), so \(\dot V = 3.92\,\mathrm{L\,s^{-1}}\) [A1]
\(H = 30 - 0.5 \times 15.38 = 22.3\,\mathrm m\) [A1]

\[P = \frac{1000 \times 9.81 \times 0.003922 \times 22.31}{0.60} = 1.43\,\mathrm{kW}\] [M1] [A1]

**Check.** Put \(\dot V = 3.92\) into the system curve: \(10 + 0.8 \times 15.38 = 22.3\,\mathrm m\). Both curves give the same head.
:::

:::eg Three pumps are offered for a system \(H = 10 + 0.80\dot V^2\) that needs at least \(3.0\,\mathrm{L\,s^{-1}}\): A: \(H = 20 - 0.6\dot V^2\); B: \(H = 30 - 0.5\dot V^2\); C: \(H = 50 - 0.7\dot V^2\). Choose one.
**Find each operating point** by setting the pump head equal to \(10 + 0.80\dot V^2\). [M1]

A: \(\dot V = 2.67\,\mathrm{L\,s^{-1}}\). B: \(\dot V = 3.92\,\mathrm{L\,s^{-1}}\). C: \(\dot V = 5.16\,\mathrm{L\,s^{-1}}\). [A1] [A1]

**Decision.** A cannot deliver the 3.0 L s⁻¹. C gives far more than needed and wastes power. **B** is the smallest pump that meets the duty, and a valve or a lower speed can trim its flow. [B1]
:::

:::analogy
Think of a car climbing a hill. The engine can give only so much force at each speed (its own curve), and the hill plus air resistance demands a certain force at each speed. The car settles where the two match. You cannot choose the speed directly: you change the hill (the system) or the engine (the pump).
:::

There are two ways to reduce the flow. A valve makes the system curve steeper. With \(k\) raised to 2.0 the operating point moves to \(2.83\,\mathrm{L\,s^{-1}}\) at 26.0 m: the pump works against a head that the valve then throws away. Running the pump more slowly is kinder. At a speed of \(n\) times full speed, flow scales with \(n\) and head with \(n^2\), so each point \((\dot V, H)\) of the slow pump matches the point \((\dot V/n, H/n^2)\) on the full-speed curve. That gives \(H/n^2 = 30 - 0.5(\dot V/n)^2\), so \(H = 30n^2 - 0.5\dot V^2\): the \(n^2\) cancels in the last term, which keeps its 0.5. At 80% speed pump B therefore becomes \(H = 19.2 - 0.5\dot V^2\) and delivers \(2.66\,\mathrm{L\,s^{-1}}\) against only 15.7 m. To give that flow by throttling instead, the pump would hold 26.5 m, and the water power would be 690 W instead of 408 W.

Where do those speed laws come from? Every fluid speed inside the pump scales with the speed of the impeller tip, which is proportional to \(n\). Flow is a speed times an area, so it scales with \(n\). Head is a speed squared over \(2g\), so it scales with \(n^2\). Water power is \(\rho g\dot VH\), so at the same efficiency it scales with \(n \times n^2 = n^3\).

:::formula Pump speed laws
\[\dot V \propto n \qquad H \propto n^2 \qquad P \propto n^3\]
\(n\) is the pump speed. They link points of the same efficiency. When the system has no static lift, \(H = k\dot V^2\), the operating point itself follows them.
:::

:::eg Pump B drives water round a closed heating loop, so there is no static lift: \(H = 0.80\dot V^2\). Only three quarters of the full-speed flow is needed. Take the efficiency as 0.60 either way. Compare closing a valve with slowing the pump, and find the energy saved in 4000 hours.
**Full speed:** \(30 - 0.5\dot V^2 = 0.80\dot V^2\) gives \(\dot V = 4.80\,\mathrm{L\,s^{-1}}\) at 18.5 m, a water power of 870 W [M1] [A1]

**Valve:** the pump stays at full speed, and at \(0.75 \times 4.804 = 3.60\,\mathrm{L\,s^{-1}}\) it gives \(H = 30 - 0.5 \times 3.603^2 = 23.5\,\mathrm{m}\). Water power 831 W [A1]

**Slower pump:** run at 75% speed. Then \(P = 870 \times 0.75^3 = 367\,\mathrm{W}\) [M1] [A1]

**Input power** is water power divided by 0.60: 1385 W with the valve, 612 W with the slower pump. The saving is 773 W, or \(0.773 \times 4000 = 3090\,\mathrm{kWh}\) [M1] [A1]

**Decision.** Fit a variable-speed drive. For this duty the slower pump takes 56% less power than the throttled one. With a static lift the saving is smaller, because the pump must still raise the water.
:::

Sometimes \(f\) changes so much with flow that \(k\) is not constant. Then you solve by iteration: guess \(\dot V\), find \(Re\), \(f\) and the system head, compare with the pump head, and adjust, as in [Numerical solution of equations](#math.p3.numerical). Two pumps **in series** add their heads at the same flow; two pumps **in parallel** add their flows at the same head.

## Forces from moving fluid

A jet of water pushes what it hits, and a hose pushes back on the person holding it. Both come from Newton's second law: a fluid that changes velocity needs a force.

:::formula Momentum equation for steady flow
\[\sum \mathbf{F} = \dot m\,(\mathbf v_{\text{out}} - \mathbf v_{\text{in}})\]
\(\sum \mathbf F\) is the total force **on the fluid** inside a chosen region (pressure forces on the cut ends and forces from solid surfaces), \(\dot m\) the mass flow rate and \(\mathbf v_{\text{in}}\), \(\mathbf v_{\text{out}}\) the velocities entering and leaving. Work in components.
:::

:::proof Why momentum flow is a force
In a short time \(\delta t\) a mass \(\dot m\,\delta t\) enters the region with velocity \(\mathbf v_{\text{in}}\) and the same mass leaves with \(\mathbf v_{\text{out}}\).

In steady flow the momentum inside the region does not change.

So the momentum of the fluid rises by \(\dot m\,\delta t\,(\mathbf v_{\text{out}} - \mathbf v_{\text{in}})\) in time \(\delta t\).

Newton's second law says force equals rate of change of momentum: \(\sum \mathbf F = \dot m(\mathbf v_{\text{out}} - \mathbf v_{\text{in}})\).
:::

:::key Force on the fluid, force on the body
The momentum equation gives the force **on the fluid**. The force the fluid puts **on the body** (pipe, vane, wall) is equal and opposite.
:::

:::eg A water jet of diameter 25 mm and speed \(20\,\mathrm{m\,s^{-1}}\) hits a flat plate at right angles and spreads sideways. Find the force on the plate.
**Mass flow:** \(\dot m = 1000 \times \pi \times 0.0125^2 \times 20 = 9.82\,\mathrm{kg\,s^{-1}}\) [M1]

Along the jet the velocity goes from \(20\) to \(0\), so the force on the water is \(9.82 \times (0 - 20) = -196\,\mathrm N\). [M1]

The force on the plate is **196 N** in the direction of the jet. [A1]

**Check.** A curved bucket that turns the jet back completely would feel twice this, 393 N, because the velocity changes by 40 m s⁻¹.
:::

:::eg A fire hose of internal diameter 64 mm feeds a nozzle of 25 mm that sprays \(8.0\,\mathrm{L\,s^{-1}}\) into the air. Find the force in the joint between nozzle and hose, and the push a firefighter feels holding the nozzle after a sharp bend in the hose.
**Speeds:** \(v_1 = \dfrac{0.0080}{\pi \times 0.032^2} = 2.49\,\mathrm{m\,s^{-1}}\), \(v_2 = \dfrac{0.0080}{\pi \times 0.0125^2} = 16.3\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Inlet pressure** (Bernoulli, \(p_2 = 0\)): \(p_1 = 500 \times (16.30^2 - 2.487^2) = 129.7\,\mathrm{kPa}\) [M1] [A1]

**Nozzle.** Take forward as positive. Forces on the water: pressure \(p_1 A_1\) forward and the nozzle wall \(R\). \(p_1 A_1 + R = \dot m(v_2 - v_1)\), with \(\dot m = 8.0\,\mathrm{kg\,s^{-1}}\) [M1]
\(R = 8.0 \times 13.81 - 129\,700 \times \pi \times 0.032^2 = 110 - 417 = -307\,\mathrm N\) [A1]

So the water pushes the nozzle forward with 307 N, which the joint holds in tension. [B1]

**Firefighter.** For a bend and nozzle together, the water enters sideways with no forward momentum and leaves at \(v_2\). The backward push is about \(\dot m v_2 = 8.0 \times 16.3 = 130\,\mathrm N\). [B1]

**Check.** 130 N is like holding a 13 kg weight out in front of you, which is why large hoses need two people.
:::

:::eg A jet engine flies at \(250\,\mathrm{m\,s^{-1}}\), takes in 60 kg of air each second and throws it out at \(600\,\mathrm{m\,s^{-1}}\) relative to the engine. Estimate the thrust, ignoring the mass of fuel and pressure differences.
Work in the frame of the engine. The air enters at \(250\,\mathrm{m\,s^{-1}}\) and leaves at \(600\,\mathrm{m\,s^{-1}}\), both backwards.

\[F = \dot m (v_{\text{out}} - v_{\text{in}}) = 60 \times (600 - 250) = 21\,\mathrm{kN}\] [M1] [A1]

This is the force on the air, backwards, so the air pushes the engine **forwards** with 21 kN. [B1]

**Check.** The faster the aircraft flies, the smaller \(v_{\text{out}} - v_{\text{in}}\) and the less thrust an engine of this exhaust speed gives. Rockets carry their own oxygen and have no \(v_{\text{in}}\) at all.
:::

### A pipe bend

A bend changes the direction of the water, so it must be held. Pressure pushes on both cut ends of the bend, and usually pushes far harder than the change of momentum.

:::html
<figure class="fig small"><svg viewBox="0 0 340 244" role="img" aria-label="A pipe bend seen from above, turning through 90 degrees. Water enters from the left with speed v1 and leaves upwards with speed v2. Pressure forces p1 A and p2 A push into the two ends of the bend. The force R of the water on the bend points outwards, down and to the right."><path class="fm" d="M40 150L150 150A50 50 0 0 0 200 100L200 40L240 40L240 100A90 90 0 0 1 150 190L40 190Z"/><path class="ln thick" d="M40 150L150 150A50 50 0 0 0 200 100L200 40"/><path class="ln thick" d="M40 190L150 190A90 90 0 0 0 240 100L240 40"/><path class="c2 sw2" d="M60 170L112 170" marker-end="url(#ahs)"/><text class="tl" x="128" y="174" text-anchor="middle">v<tspan class="ts" dy="3">1</tspan></text><path class="c2 sw2" d="M220 108L220 72" marker-end="url(#ahs)"/><text class="tl" x="220" y="58" text-anchor="middle">v<tspan class="ts" dy="3">2</tspan></text><path class="c1 sw2" d="M4 170L36 170" marker-end="url(#ahs)"/><text class="tl" x="18" y="140" text-anchor="middle">p<tspan class="ts" dy="3">1</tspan><tspan dy="-3">A</tspan></text><path class="c1 sw2" d="M220 6L220 36" marker-end="url(#ahs)"/><text class="tl" x="248" y="22">p<tspan class="ts" dy="3">2</tspan><tspan dy="-3">A</tspan></text><path class="c3 sw3" d="M218 168L260 210" marker-end="url(#ahs)"/><text class="tl" x="264" y="230" text-anchor="middle">R: force on bend</text></svg><figcaption>A pipe bend seen from above. The water changes direction, and pressure pushes on both cut ends of the bend, so the bend is pushed outwards and needs holding.</figcaption></figure>
:::

:::eg A 90° bend in a 100 mm water main carries \(30\,\mathrm{L\,s^{-1}}\) at a gauge pressure of 200 kPa at both ends (losses ignored). It lies flat on the ground. Water enters along \(+x\) and leaves along \(+y\). Find the force of the water on the bend.
**Flow:** \(v = \dfrac{0.030}{\pi \times 0.050^2} = 3.82\,\mathrm{m\,s^{-1}}\), \(\dot m = 30\,\mathrm{kg\,s^{-1}}\), so \(\dot m v = 115\,\mathrm N\) [B1]

**Pressure force on each end:** \(pA = 200\,000 \times \pi \times 0.050^2 = 1571\,\mathrm N\) [B1]

**\(x\)-direction** (force of bend on water \(F_x\)): \(F_x + pA = \dot m(0 - v)\), so \(F_x = -1571 - 115 = -1685\,\mathrm N\) [M1] [A1]

**\(y\)-direction:** \(F_y - pA = \dot m(v - 0)\), so \(F_y = 1571 + 115 = 1685\,\mathrm N\) [A1]

**On the bend** (reverse the signs): \((+1685, -1685)\,\mathrm N\), with size \(\sqrt{1685^2 + 1685^2} = 2383\,\mathrm N\), pointing outwards at 45°. [A1]

**Decision.** The bend pushes outwards with about 2.4 kN. A buried main has a concrete **thrust block** behind the bend to hold it. [B1]
:::

## Drag and lift

Fluid flowing past a car, a wing or a falling stone exerts a force on it. The part along the flow is **drag**; the part at right angles to the flow is **lift**.

Very close to the surface the fluid is slowed by the no-slip condition. That thin region is the **boundary layer**. On the back half of a blunt body the pressure rises in the direction of flow, and the slow fluid cannot push against it: it comes to rest and breaks away from the surface.

:::def Separation and wake
Separation is the point where the boundary layer leaves a surface. Behind it lies the wake, a broad region of low pressure and swirling fluid. A wider wake means more drag.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 262" role="img" aria-label="Two spheres in a flow from the left. Top: the boundary layer is laminar and separates near the widest part of the sphere, leaving a wide wake behind it. Bottom: the boundary layer is turbulent and stays attached further round, leaving a narrow wake."><path class="fm2" d="M105.8 32.3C150.8 23.3 220 18 312 18L312 106C220 106 150.8 100.7 105.8 91.7Z"/><path class="c2" d="M105.8 32.3C150.8 23.3 220 18 312 18"/><path class="c2" d="M14 40C70 40 70 16 112 16C170 16 220 9 312 9"/><path class="c2" d="M105.8 91.7C150.8 100.7 220 106 312 106"/><path class="c2" d="M14 84C70 84 70 108 112 108C170 108 220 115 312 115"/><path class="c2" d="M14 62L74 62" marker-end="url(#ahs)"/><circle class="f2 s-ink sw2" cx="110" cy="62" r="30"/><circle class="fi" cx="105.8" cy="32.3" r="3"/><circle class="fi" cx="105.8" cy="91.7" r="3"/><text class="tl" x="222" y="67" text-anchor="middle">wake</text><text class="tl" x="165" y="130" text-anchor="middle">laminar layer: wide wake</text><path class="fm2" d="M124.1 161.5C169.1 152.5 220 173 312 173L312 203C220 203 169.1 223.5 124.1 214.5Z"/><path class="c2" d="M124.1 161.5C169.1 152.5 220 173 312 173"/><path class="c2" d="M14 166C70 166 70 142 112 142C170 142 220 164 312 164"/><path class="c2" d="M124.1 214.5C169.1 223.5 220 203 312 203"/><path class="c2" d="M14 210C70 210 70 234 112 234C170 234 220 212 312 212"/><path class="c2" d="M14 188L74 188" marker-end="url(#ahs)"/><circle class="f2 s-ink sw2" cx="110" cy="188" r="30"/><circle class="fi" cx="124.1" cy="161.5" r="3"/><circle class="fi" cx="124.1" cy="214.5" r="3"/><text class="tl" x="222" y="193" text-anchor="middle">wake</text><text class="tl" x="165" y="256" text-anchor="middle">turbulent layer: narrow wake</text></svg><figcaption>Flow past a sphere. A turbulent boundary layer clings to the surface for longer, leaving a narrower wake and less drag. Golf-ball dimples use this.</figcaption></figure>
:::

A turbulent boundary layer mixes fast fluid towards the surface, so it can hang on further round the back. This is why golf balls have dimples: they trigger turbulence, the wake shrinks and the ball flies further. Streamlined shapes, with long tapering tails, avoid separation altogether.

Drag comes in two parts. **Friction drag** (skin friction) is the shear stress of the boundary layer acting along the surface. It dominates for thin, streamlined bodies such as a wing at small angle. **Pressure drag** (form drag) is the difference between the high pressure on the front and the low pressure in the wake. It dominates for blunt bodies such as a lorry or a sign. A turbulent boundary layer has more friction drag but can cut pressure drag by much more, as on the golf ball.

:::proof Why drag coefficients depend on Re
A sphere's drag \(F\) can depend only on \(\rho\), \(v\), \(D\) and \(\mu\).

Four quantities with the three base units (kg, m, s), plus \(F\), leave two independent dimensionless groups, as in [Units, dimensions and estimation](#eng.units).

One is \(Re = \rho v D/\mu\). Another that contains \(F\) is \(F/(\rho v^2 D^2)\).

So \(\dfrac{F}{\rho v^2 D^2}\) is some function of \(Re\) alone.

Writing \(F = \tfrac12\rho v^2 C_D A\) with \(A = \pi D^2/4\) shows that \(C_D\) is that function, apart from a fixed number.
:::

:::formula Drag and lift
\[F_D = \tfrac12 \rho v^2 C_D A \qquad\qquad F_L = \tfrac12 \rho v^2 C_L A\]
\(\tfrac12\rho v^2\) is the dynamic pressure, \(v\) the speed of the body relative to the fluid. For drag, \(A\) is usually the **frontal area**; for a wing's lift and drag it is the **plan area** (seen from above). \(C_D\) and \(C_L\) are found by experiment or simulation.
:::

| Body | Typical \(C_D\) |
|---|---|
| Sphere | about 0.47 |
| Modern car | about 0.3 |
| Flat plate facing the flow | about 1.2 |

These are typical values for the speeds of everyday life; \(C_D\) changes with \(Re\) and shape.

:::eg A cyclist and bicycle have \(C_D = 0.90\) and frontal area \(0.40\,\mathrm{m^2}\). Find the power needed to overcome air drag at \(10\,\mathrm{m\,s^{-1}}\) and at \(15\,\mathrm{m\,s^{-1}}\).
**At 10 m s⁻¹:** \(F_D = \tfrac12 \times 1.20 \times 10^2 \times 0.90 \times 0.40 = 21.6\,\mathrm N\), so \(P = F_D v = 216\,\mathrm W\) [M1] [A1]

**At 15 m s⁻¹:** \(F_D = 48.6\,\mathrm N\), so \(P = 729\,\mathrm W\) [A1]

**Check.** Drag goes as \(v^2\), so power goes as \(v^3\). Speed up by 1.5 times and the power rises \(1.5^3 = 3.4\) times. That is why cyclists crouch and ride in groups.
:::

:::eg A car of mass 1500 kg has \(C_D = 0.30\) and frontal area \(2.2\,\mathrm{m^2}\). At \(31.3\,\mathrm{m\,s^{-1}}\) (about 70 mph) rolling resistance is 0.012 of its weight. Which saves more: cutting \(C_D\) to 0.27, or cutting the mass by 100 kg?
**Drag now:** \(F_D = \tfrac12 \times 1.20 \times 31.3^2 \times 0.30 \times 2.2 = 388\,\mathrm N\) [M1] [A1]

**Rolling resistance now:** \(0.012 \times 1500 \times 9.81 = 177\,\mathrm N\) [B1]

**Lower \(C_D\):** drag falls in proportion, saving \(0.10 \times 388 = 38.8\,\mathrm N\). [A1]

**Lower mass:** rolling resistance falls to \(165\,\mathrm N\), saving \(11.8\,\mathrm N\). [A1]

**Decision.** At motorway speed, streamlining saves over three times as much as 100 kg of weight. In town, where drag is small and the car keeps stopping and starting, mass matters much more. [B1]
:::

:::eg A flat road sign, 2.0 m by 1.0 m, has its centre 3.0 m above the ground on a single steel post. The design wind speed is \(40\,\mathrm{m\,s^{-1}}\) and \(C_D = 1.2\). The post may be stressed to 150 MPa in bending. What section modulus \(Z\) must it have at the ground?
**Wind force:** \(F = \tfrac12 \times 1.20 \times 40^2 \times 1.2 \times 2.0 = 2304\,\mathrm N\) [M1] [A1]

**Bending moment at the base,** ignoring wind on the post itself: \(M = 2304 \times 3.0 = 6.91\,\mathrm{kN\,m}\) [M1] [A1]

**Section modulus:** \(Z = \dfrac{M}{\sigma} = \dfrac{6912}{150 \times 10^6} = 46.1\,\mathrm{cm^3}\) [M1] [A1]

**Decision.** Choose a standard tube with \(Z\) of at least 46.1 cm³, then check the deflection, as in [Bending stress and deflection](#eng.bending). A gale twice as fast would need four times the \(Z\). [B1]
:::

### Lift on a wing

For a wing, the lift coefficient \(C_L\) grows with the angle to the flow, up to a limit. Tilt the wing too far and the flow separates from the top: the wing **stalls** and lift falls sharply.

:::eg A light aircraft of mass 1100 kg has a wing area of \(16\,\mathrm{m^2}\) and a greatest lift coefficient \(C_{L} = 1.6\) before stalling. Find the slowest speed at which it can fly level (air \(\rho = 1.20\,\mathrm{kg\,m^{-3}}\)).
Level flight: lift equals weight, \(\tfrac12 \rho v^2 C_L A = mg\). [M1]

\[v = \sqrt{\frac{2 \times 1100 \times 9.81}{1.20 \times 1.6 \times 16}} = 26.5\,\mathrm{m\,s^{-1}}\] [M1] [A1]

**Check.** 26.5 m s⁻¹ is about 95 km h⁻¹, a plausible stall speed for a small aircraft. Flaps raise \(C_L\) and so lower the speed needed to take off and land.
:::

### Terminal velocity

A falling object speeds up until drag (plus upthrust) equals its weight.

:::def Terminal velocity
The constant velocity reached by a body falling through a fluid when the drag and upthrust together balance its weight.
:::

For a sphere of diameter \(d\), \(mg - U = \tfrac12 \rho_f v^2 C_D A\) with \(A = \pi d^2/4\) and \(mg - U = (\rho_s - \rho_f) g \pi d^3/6\), where \(U\) here is the upthrust (not the speed of the moving plate at the start of the chapter). Rearranged:

:::formula Terminal velocity of a sphere
\[v_t = \sqrt{\frac{4 d\,(\rho_s - \rho_f)\,g}{3 \rho_f C_D}}\]
\(\rho_s\) is the density of the sphere, \(\rho_f\) of the fluid. For very slow, tiny spheres (\(Re < 1\)) use **Stokes' law** instead: \(F_D = 3\pi\mu d v\), which gives \(v_t = \dfrac{d^2(\rho_s - \rho_f) g}{18\mu}\).
:::

:::eg Estimate the terminal velocity of a raindrop 2.0 mm in diameter falling through air, taking it as a sphere with \(C_D = 0.47\), and check the Reynolds number.
\[v_t = \sqrt{\frac{4 \times 0.0020 \times (1000 - 1.20) \times 9.81}{3 \times 1.20 \times 0.47}} = 6.81\,\mathrm{m\,s^{-1}}\] [M1] [A1]

**Check.** \(Re = \dfrac{1.20 \times 6.81 \times 0.0020}{1.8 \times 10^{-5}} = 908\), far above 1, so Stokes' law would be wrong and a \(C_D\) near 0.47 is reasonable. [B1]

A fog droplet 20 µm across is different: Stokes' law gives \(1.21 \times 10^{-2}\,\mathrm{m\,s^{-1}}\), about 1 cm per second, so fog seems to hang in the air.
:::

:::eg A 5.0 kg instrument package must land no faster than \(5.0\,\mathrm{m\,s^{-1}}\) under a parachute with \(C_D = 1.5\) (from the maker's data, based on the canopy's frontal area). Ignore upthrust and the drag on the package. What canopy diameter is needed?
At terminal velocity, drag equals weight: \(\tfrac12\rho v^2 C_D A = mg\). [M1]

\[A = \frac{2 \times 5.0 \times 9.81}{1.20 \times 5.0^2 \times 1.5} = 2.18\,\mathrm{m^2}\] [A1]

\(D = \sqrt{4A/\pi} = 1.67\,\mathrm m\) [M1] [A1]

**Decision.** Use a canopy of at least 1.7 m across. A wider one lands more gently but drifts further in wind. [B1]
:::

### Measuring viscosity with a falling ball

Stokes' law can be turned round. Drop a small ball through a tall tube of liquid, time it over a marked distance once it has reached terminal velocity, and solve for \(\mu\):

\[\mu = \frac{d^2(\rho_s - \rho_f)\,g}{18 v_t}\]

This **falling-ball viscometer** is a standard first-year laboratory experiment. It works only when \(Re < 1\), so the ball must be small or the liquid thick. The walls of the tube slow the ball a little, so the tube should be much wider than the ball.

:::eg A steel ball 3.0 mm across (\(\rho_s = 7850\,\mathrm{kg\,m^{-3}}\)) falls 200 mm in 4.0 s through glycerol-like liquid of density \(1260\,\mathrm{kg\,m^{-3}}\), after reaching terminal velocity. Find the viscosity and check that Stokes' law applies.
\(v_t = 0.200/4.0 = 0.050\,\mathrm{m\,s^{-1}}\) [B1]

\[\mu = \frac{0.0030^2 \times (7850 - 1260) \times 9.81}{18 \times 0.050} = 0.646\,\mathrm{Pa\,s}\] [M1] [A1]

**Check.** \(Re = \dfrac{1260 \times 0.050 \times 0.0030}{0.646} = 0.29 < 1\), so Stokes' law applies. [B1] A liquid about 650 times as viscous as water is what you would expect of a thick syrup. [B1]
:::

## Model testing and similarity

You cannot put a whole lorry in a small laboratory, but you can test a model. The results transfer only if the flow around the model looks the same as around the real thing.

:::def Dynamic similarity
Two flows are dynamically similar when the shapes are geometrically similar and the key dimensionless numbers (for drag in one fluid, the Reynolds number) are equal. Then the coefficients, such as \(C_D\), are equal too.
:::

:::key Scaling from a model
1. Make \(Re\) the same: \(\dfrac{v_m D_m}{\nu_m} = \dfrac{v_p D_p}{\nu_p}\) (m for model, p for the full-size prototype).
2. Then \(C_{D,m} = C_{D,p}\), so \(\dfrac{F_p}{F_m} = \dfrac{\rho_p v_p^2 A_p}{\rho_m v_m^2 A_m}\), with \(A_p/A_m\) the square of the length scale.
:::

:::eg A 1:8 model of a lorry (frontal area \(8.75\,\mathrm{m^2}\) full size) is tested in a water tunnel to predict the drag at \(25\,\mathrm{m\,s^{-1}}\) in air. Use \(\nu\) for air \(1.5 \times 10^{-5}\) and for water \(1.0 \times 10^{-6}\,\mathrm{m^2\,s^{-1}}\). At the matching speed the model drag is 8.0 kN. Find the speed and the full-size drag.
**Speed:** \(v_m = v_p \times \dfrac{D_p}{D_m} \times \dfrac{\nu_m}{\nu_p} = 25 \times 8 \times \dfrac{1.0 \times 10^{-6}}{1.5 \times 10^{-5}} = 13.3\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Force:** \(\dfrac{F_p}{F_m} = \dfrac{1.20 \times 25^2 \times 64}{1000 \times 13.33^2 \times 1} = 0.27\), so \(F_p = 0.27 \times 8.0 = 2.16\,\mathrm{kN}\) [M1] [A1]

**Check.** The implied \(C_D = \dfrac{2160}{\tfrac12 \times 1.20 \times 25^2 \times 8.75} = 0.66\), a believable value for a blunt lorry. In a wind tunnel, the model would need \(200\,\mathrm{m\,s^{-1}}\), where air compresses. That is why water is a good choice.
:::

At matched \(Re\) the force ratio works out as \(\rho_p\nu_p^2/(\rho_m\nu_m^2)\): it depends only on the two fluids, not on the scale. Ship models, whose waves matter, must match a different number, the Froude number, as in [Units, dimensions and estimation](#eng.units).

:::exam Setting out a pipe-flow question
- Convert litres to m³ and mm to m first.
- Find \(v\) and \(Re\); state the regime before choosing \(f\).
- Name the friction factor as Darcy.
- Write the energy equation between two clear points, listing every loss once.
- Head is in metres; pressure is \(\rho g h\). Never add the two together.
- For power, divide by the efficiency, then choose the next larger motor size.
:::

:::eg Spot the error: a pump lifts \(8.0\,\mathrm{L\,s^{-1}}\) of water against a total head of 22 m. Its efficiency is 0.70. Find the input power.
A student wrote this answer.

Line 1: \(\dot V = 8.0 \times 10^{-3}\,\mathrm{m^3\,s^{-1}}\)

Line 2: water power \(= 1000 \times 9.81 \times 0.0080 \times 22 = 1.73\,\mathrm{kW}\)

Line 3: input power \(= 1.73 \times 0.70 = 1.21\,\mathrm{kW}\)

Lines 1 and 2 are correct [B1] [M1]. **Line 3 is wrong: the efficiency is applied upside down.** The pump must take in more than it delivers, so this line scores [M0] [A0].

Correct working: \(P_{\text{input}} = \dfrac{1.727}{0.70}\) [M1]
\(= 2.47\,\mathrm{kW}\) [A1]

Check: the input must be bigger than the 1.73 kW water power. 1.21 kW is not.
:::

:::try Practice
Q: A plate moves at \(0.50\,\mathrm{m\,s^{-1}}\) on a 0.20 mm film of water. Find the shear stress.
A: \(\tau = 1.00 \times 10^{-3} \times \dfrac{0.50}{0.00020} = 2.5\,\mathrm{Pa}\).
Q: Air flows at \(8.0\,\mathrm{m\,s^{-1}}\) in a 300 mm ventilation duct. Is it laminar?
A: \(Re = \dfrac{1.20 \times 8.0 \times 0.30}{1.8 \times 10^{-5}} = 160\,000\), so it is turbulent.
Q: Syrup (\(\mu = 2.0\,\mathrm{Pa\,s}\), \(\rho = 1400\,\mathrm{kg\,m^{-3}}\)) flows at \(5.0\,\mathrm{mL\,s^{-1}}\) through 1.0 m of 10 mm tube. Find the pressure drop.
A: \(v = 0.064\,\mathrm{m\,s^{-1}}\) and \(Re = 0.45\), so laminar. \(\Delta p = \dfrac{128 \times 2.0 \times 1.0 \times 5.0 \times 10^{-6}}{\pi \times 0.010^4} = 40.7\,\mathrm{kPa}\).
Q: Water flows at \(1.5\,\mathrm{m\,s^{-1}}\) along 100 m of 50 mm commercial steel pipe (\(\varepsilon = 0.045\,\mathrm{mm}\)). Use the Haaland formula, \(1/\sqrt f = -1.8\log_{10}[((\varepsilon/D)/3.7)^{1.11} + 6.9/Re]\), to find the head loss.
A: \(Re = 75\,000\), \(\varepsilon/D = 9.0 \times 10^{-4}\), \(f = 0.0223\). \(h_f = 0.0223 \times \dfrac{100}{0.050} \times \dfrac{1.5^2}{19.62} = 5.11\,\mathrm m\).
Q: A pipe carries water at \(2.0\,\mathrm{m\,s^{-1}}\). Compare the head lost at an open globe valve with that at a half-closed gate valve.
A: \(v^2/2g = 0.204\,\mathrm m\). Globe: \(10 \times 0.204 = 2.04\,\mathrm m\). Half-closed gate: \(2.1 \times 0.204 = 0.43\,\mathrm m\).
Q: A 40 mm water jet at \(15\,\mathrm{m\,s^{-1}}\) is turned through 90° by a curved vane, keeping its speed. Find the force on the vane.
A: \(\dot m = 18.8\,\mathrm{kg\,s^{-1}}\). The velocity change has size \(15\sqrt2\), so \(F = \dot m \times 15\sqrt2 = 400\,\mathrm N\), at 45° to the jet.
Q: A steel ball 2.0 mm across (\(\rho = 7850\,\mathrm{kg\,m^{-3}}\)) falls through oil (\(\rho = 900\,\mathrm{kg\,m^{-3}}\), \(\mu = 0.50\,\mathrm{Pa\,s}\)). Find its terminal velocity with Stokes' law and check \(Re\).
A: \(v_t = \dfrac{0.0020^2 \times 6950 \times 9.81}{18 \times 0.50} = 0.030\,\mathrm{m\,s^{-1}}\). \(Re = \dfrac{900 \times 0.0303 \times 0.0020}{0.50} = 0.11 < 1\), so Stokes' law applies.
Q: A square duct has sides of 250 mm. Find its hydraulic diameter.
A: \(D_h = \dfrac{4 \times 0.25^2}{4 \times 0.25} = 0.25\,\mathrm m\): for a square it equals the side.
Q: Two pipes in parallel have \(h = 0.20\dot V^2\) and \(h = 1.8\dot V^2\) (\(\dot V\) in L s⁻¹). The total flow is \(8.0\,\mathrm{L\,s^{-1}}\). Find each flow and the head lost.
A: \(0.20 \dot V_1^2 = 1.8 \dot V_2^2\) gives \(\dot V_1 = 3\dot V_2\), so \(\dot V_1 = 6.0\) and \(\dot V_2 = 2.0\,\mathrm{L\,s^{-1}}\), and \(h = 0.20 \times 36 = 7.2\,\mathrm m\).
Q: A road sign 2.0 m by 1.0 m faces a \(30\,\mathrm{m\,s^{-1}}\) wind. Take \(C_D = 1.2\). Find the drag force.
A: \(F_D = \tfrac12 \times 1.20 \times 30^2 \times 1.2 \times 2.0 = 1.30\,\mathrm{kN}\).
Q: Oil (\(\nu = 1.15 \times 10^{-4}\,\mathrm{m^2\,s^{-1}}\)) flows at \(2.0\,\mathrm{m\,s^{-1}}\) in a 200 mm pipe. At what speed must water (\(\nu = 1.0 \times 10^{-6}\)) flow in a 20 mm model to give the same \(Re\)?
A: \(v_w = 2.0 \times \dfrac{200}{20} \times \dfrac{1.0 \times 10^{-6}}{1.15 \times 10^{-4}} = 0.17\,\mathrm{m\,s^{-1}}\).
Q: A glider of mass 350 kg has a wing area of \(11\,\mathrm{m^2}\) and a greatest lift coefficient of 1.4. Find the slowest speed at which it can fly level in air of density \(1.20\,\mathrm{kg\,m^{-3}}\).
A: Lift equals weight: \(v = \sqrt{\dfrac{2 \times 350 \times 9.81}{1.20 \times 11 \times 1.4}} = 19.3\,\mathrm{m\,s^{-1}}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Define dynamic viscosity and state what is meant by the no-slip condition.
A: The shear stress between layers of a fluid per unit velocity gradient [B1] (\(\tau = \mu\,\mathrm du/\mathrm dy\)) [B1]. A fluid in contact with a solid surface has the same velocity as that surface. [B1]
Q: [4 marks] ★ Blood (\(\rho = 1060\,\mathrm{kg\,m^{-3}}\), \(\mu = 3.5 \times 10^{-3}\,\mathrm{Pa\,s}\)) flows at \(0.30\,\mathrm{m\,s^{-1}}\) in an artery 4.0 mm across. Calculate the Reynolds number, and state the type of flow with a reason.
A: \(Re = \dfrac{1060 \times 0.30 \times 0.0040}{3.5 \times 10^{-3}}\) [M1] \(= 363\) [A1]. Laminar [B1], because \(Re\) is below 2000 [B1].
Q: [6 marks] ★★ Oil (\(\rho = 890\,\mathrm{kg\,m^{-3}}\), \(\mu = 0.15\,\mathrm{Pa\,s}\)) flows at \(0.60\,\mathrm{L\,s^{-1}}\) through 15 m of 25 mm pipe. Find the Reynolds number, the pressure drop and the ideal pumping power.
A: \(v = \dfrac{6.0 \times 10^{-4}}{\pi \times 0.0125^2} = 1.22\,\mathrm{m\,s^{-1}}\) [M1], \(Re = 181\), laminar [A1]
\(\Delta p = \dfrac{128 \times 0.15 \times 15 \times 6.0 \times 10^{-4}}{\pi \times 0.025^4}\) [M1] \(= 141\,\mathrm{kPa}\) [A1]
\(P = \Delta p \dot V = 84.5\,\mathrm W\) [M1] [A1]
Q: [8 marks] ★★★ Water is pumped from one open tank to another whose surface is 12 m higher, through 40 m of 50 mm galvanised steel pipe (\(\varepsilon = 0.15\,\mathrm{mm}\)). The fittings have \(\sum K = 6\). The flow is \(4.0\,\mathrm{L\,s^{-1}}\) and the pump efficiency 0.55. Use \(1/\sqrt f = -1.8\log_{10}[((\varepsilon/D)/3.7)^{1.11} + 6.9/Re]\). Find the pump head and the input power.
H: Work out \(v\), \(Re\) and \(\varepsilon/D = 0.003\) first.
H: \(H = \Delta z + (fL/D + \sum K)v^2/2g\).
A: \(v = \dfrac{0.0040}{\pi \times 0.025^2} = 2.04\,\mathrm{m\,s^{-1}}\), \(Re = 102\,000\) [M1] [A1]
\(f = 0.0274\) [A1]
\(h_f = 0.0274 \times 800 \times \dfrac{2.037^2}{19.62} = 4.63\,\mathrm m\), \(h_m = 1.27\,\mathrm m\) [M1] [A1]
\(H = 12 + 4.63 + 1.27 = 17.9\,\mathrm m\) [A1]
\(P = \dfrac{1000 \times 9.81 \times 0.0040 \times 17.9}{0.55} = 1.28\,\mathrm{kW}\) [M1] [A1]
Q: [3 marks] ★ A 30 mm water jet at \(25\,\mathrm{m\,s^{-1}}\) hits a flat plate at right angles. Find the force on the plate.
A: \(\dot m = 1000 \times \pi \times 0.015^2 \times 25 = 17.7\,\mathrm{kg\,s^{-1}}\) [M1]
\(F = \dot m v\) [M1] \(= 442\,\mathrm N\) [A1]
Q: [7 marks] ★★★ A horizontal 150 mm pipe carries \(60\,\mathrm{L\,s^{-1}}\) of water at 150 kPa (gauge) round a 60° bend. Losses are negligible. Find the force of the water on the bend.
H: Take the inflow along \(x\). The outflow makes 60° with it.
H: Each end has a pressure force \(pA\) as well as the momentum \(\dot m v\).
A: \(v = 3.40\,\mathrm{m\,s^{-1}}\), \(\dot m = 60\,\mathrm{kg\,s^{-1}}\) [B1], \(pA = 2651\,\mathrm N\) [B1]
\(x\): \(F_x + pA - pA\cos60^\circ = \dot m(v\cos60^\circ - v)\), so \(F_x = (pA + \dot m v)(\cos60^\circ - 1) = -1427\,\mathrm N\) [M1] [A1]
\(y\): \(F_y - pA\sin60^\circ = \dot m v\sin60^\circ\), so \(F_y = (pA + \dot m v)\sin60^\circ = 2472\,\mathrm N\) [M1] [A1]
Size \(= 2854\,\mathrm N\), the force on the bend acting opposite to \((F_x, F_y)\). [A1]
Q: [6 marks] ★★ A van has \(C_D = 0.35\) and frontal area \(3.5\,\mathrm{m^2}\). Find the power to overcome drag at \(20\,\mathrm{m\,s^{-1}}\) and at \(30\,\mathrm{m\,s^{-1}}\), and explain why the fuel use rises so steeply.
A: At 20: \(F = \tfrac12 \times 1.20 \times 400 \times 0.35 \times 3.5\) [M1] \(= 294\,\mathrm N\), \(P = 5.88\,\mathrm{kW}\) [A1]
At 30: \(F = 662\,\mathrm N\), \(P = 19.8\,\mathrm{kW}\) [A1]
Drag is proportional to \(v^2\) [B1], so power \(Fv\) is proportional to \(v^3\) [B1]: 1.5 times the speed needs 3.4 times the power [B1]
Q: [5 marks] ★★ A pump has the curve \(H = 24 - 0.25\dot V^2\), and the system \(H = 6 + 0.75\dot V^2\) (\(\dot V\) in L s⁻¹, \(H\) in m). The efficiency is 0.62. Find the operating point and the input power.
A: \(24 - 0.25\dot V^2 = 6 + 0.75\dot V^2\) [M1], \(\dot V = 4.24\,\mathrm{L\,s^{-1}}\) [A1], \(H = 19.5\,\mathrm m\) [A1]
\(P = \dfrac{1000 \times 9.81 \times 0.004243 \times 19.5}{0.62}\) [M1] \(= 1.31\,\mathrm{kW}\) [A1]
Q: [6 marks] ★★ A light aircraft of mass 900 kg flies level at \(50\,\mathrm{m\,s^{-1}}\). Its wing area is \(15\,\mathrm{m^2}\), the air density is \(1.0\,\mathrm{kg\,m^{-3}}\) and the drag coefficient of the whole aircraft, based on the wing area, is 0.040. Calculate (a) the lift coefficient needed, (b) the drag, and (c) the engine power if the propeller is 80% efficient.
H: In level flight the lift equals the weight and the thrust equals the drag.
A: (a) \(\tfrac12\rho v^2 = 1250\,\mathrm{Pa}\), and \(C_L = \dfrac{900 \times 9.81}{1250 \times 15}\) [M1] \(= 0.471\) [A1]
(b) \(F_D = 1250 \times 0.040 \times 15\) [M1] \(= 750\,\mathrm{N}\) [A1]
(c) \(P = \dfrac{F_D v}{0.80} = \dfrac{750 \times 50}{0.80}\) [M1] \(= 46.9\,\mathrm{kW}\) [A1]
Q: [7 marks] ★★★ A 1:10 model of a car is used to find the drag at \(30\,\mathrm{m\,s^{-1}}\) in air. Take \(\nu\) as \(1.5 \times 10^{-5}\) for air and \(1.0 \times 10^{-6}\,\mathrm{m^2\,s^{-1}}\) for water. (a) Show that a wind tunnel would need \(300\,\mathrm{m\,s^{-1}}\) to match \(Re\), and explain why this will not work. (b) Find the speed needed in a water tunnel. (c) At that speed the drag on the model is 1.6 kN. Calculate the drag on the car.
H: \(Re = vL/\nu\) must be equal. The model length is one tenth.
H: The force ratio is \((\rho_p/\rho_m)(v_p/v_m)^2(A_p/A_m)\).
A: (a) In the same air, \(v_m = v_p L_p/L_m = 30 \times 10\) [M1] \(= 300\,\mathrm{m\,s^{-1}}\) [A1]. This is close to the speed of sound, about \(340\,\mathrm{m\,s^{-1}}\): the air would be strongly compressed, so the flow would not match the real car's, however well \(Re\) agrees [B1]
(b) \(v_m = 30 \times 10 \times \dfrac{1.0 \times 10^{-6}}{1.5 \times 10^{-5}}\) [M1] \(= 20\,\mathrm{m\,s^{-1}}\) [A1]
(c) \(F_p = 1600 \times \dfrac{1.20}{1000} \times \left(\dfrac{30}{20}\right)^2 \times 10^2\) [M1] \(= 432\,\mathrm{N}\) [A1]
:::

:::try Stretch for A*
Q: [8 marks] ★★★ Water flows by gravity from a reservoir whose surface is 15 m above the outlet, along 200 m of 50 mm PVC pipe (\(\varepsilon = 0.005\,\mathrm{mm}\)) with \(\sum K = 3\) plus the exit. Find the flow rate. Use \(1/\sqrt f = -1.8\log_{10}[((\varepsilon/D)/3.7)^{1.11} + 6.9/Re]\).
H: \(15 = (f L/D + 4)\,v^2/2g\).
H: Guess \(f = 0.02\), find \(v\), then \(Re\) and a new \(f\), and repeat until \(f\) stops changing.
A: \(v = \sqrt{\dfrac{2 \times 9.81 \times 15}{4000 f + 4}}\) [M1]. With \(f = 0.02\), \(v = 1.87\,\mathrm{m\,s^{-1}}\) [A1]
\(Re = 93\,600\) gives \(f = 0.0185\) [M1] [A1], then \(v = 1.94\,\mathrm{m\,s^{-1}}\)
Repeating, \(f\) settles at 0.01835 and \(v = 1.95\,\mathrm{m\,s^{-1}}\) [M1] [A1]
\(\dot V = v \times \pi \times 0.025^2 = 3.83 \times 10^{-3}\,\mathrm{m^3\,s^{-1}} = 3.83\,\mathrm{L\,s^{-1}}\) [M1] [A1]
Q: [8 marks] ★★★ In a Pelton turbine, a water jet of area \(A\) and speed \(v\) strikes buckets moving at speed \(u\) that turn it back through 180°. All the jet strikes some bucket. (a) Show that the force on the wheel is \(2\rho A v (v - u)\). (b) Find the value of \(u\) for the greatest power, and that power. (c) For a 60 mm jet at \(50\,\mathrm{m\,s^{-1}}\), find the greatest power and the force at that speed.
H: Work in the frame of the bucket: the water arrives at \(v - u\) and leaves at \(v - u\) backwards.
H: Power \(= Fu\).
A: (a) The change of velocity is \(2(v - u)\) [M1], and the mass flow striking the wheel is \(\rho A v\), so \(F = 2\rho A v(v - u)\) [A1]
(b) \(P = Fu = 2\rho A v (v - u)u\) [M1]. \(\dfrac{\mathrm dP}{\mathrm du} = 2\rho Av(v - 2u) = 0\), so \(u = v/2\) [M1] [A1]; \(P_{\max} = \tfrac12\rho A v^3\) [A1], the whole kinetic power of the jet
(c) \(A = 2.827 \times 10^{-3}\,\mathrm{m^2}\), \(P = 177\,\mathrm{kW}\) [A1]; \(F = 7.07\,\mathrm{kN}\) [A1]
:::

:::quiz
? Which change makes pipe flow more likely to be turbulent?
- A more viscous fluid
- A narrower pipe at the same mean speed
+ A higher mean speed in the same pipe
- A lower density at the same viscosity
> Re = ρvD/μ: it rises with speed, density and diameter, and falls with viscosity.

? In fully developed laminar flow, the speed at the centre of a pipe is
- equal to the mean speed
- 1.2 times the mean speed
+ twice the mean speed
- four times the mean speed
> The parabolic profile has a centre speed double the average. Turbulent profiles are much flatter.

? The flow rate in a turbulent pipe stays the same while the diameter is halved. With f unchanged, the friction head loss becomes about
- four times larger
- sixteen times larger
+ thirty-two times larger
- two times larger
> Speed rises fourfold, v² sixteenfold, and L/D doubles: 16 × 2 = 32.

? A pump delivers 2 kW of water power at an efficiency of 0.50. Its input power is
- 1 kW
- 2 kW
- 2.5 kW
+ 4 kW
> Divide by the efficiency: 2/0.50 = 4 kW. Input is always bigger than the useful output.

? A pipeline valve is partly closed. The operating point of the pump moves to
+ a lower flow and a higher head
- a higher flow and a higher head
- a lower flow and a lower head
- the same flow and a higher head
> Closing the valve steepens the system curve, so it crosses the pump curve further left, where the pump head is greater.

? A jet hits a curved vane that turns it through 180° instead of a flat plate that stops it. The force on the vane is
- the same as on the plate
- half that on the plate
+ twice that on the plate
- four times that on the plate
> The velocity change doubles, from v to 2v, and the mass flow is unchanged.

? Dimples on a golf ball reduce drag mainly by
+ making the boundary layer turbulent so it separates later
- making the ball smoother than a smooth ball
- reducing the ball's frontal area
- stopping air from touching the ball
> A turbulent boundary layer clings further round the back, shrinking the wake.

? Two different pipes run in parallel between the same two junctions. Which is always true?
- They carry equal flow rates
- They have equal velocities
+ They lose equal heads
- Their losses add together
> Both pipes join the same two points, so the difference in head between their ends is the same. The flows add, not the losses.

? A pump is moved from below the water surface to 6 m above it. The main new risk is
- a higher system head
- a faster flow
- laminar flow in the pipe
+ cavitation at the pump inlet
> Lifting on the suction side lowers the inlet pressure towards the vapour pressure. The static head between the tanks is unchanged.

? For a model test to predict drag on a full-size body, you should match
- the speeds of model and full size
- the forces on model and full size
+ the Reynolds numbers of model and full size
- the sizes of model and full size
> With equal Re and similar shapes, C_D is the same, and forces can be scaled.
:::

:::checklist What you can now do
- [ ] I can define viscosity and find shear stress from \(\tau = \mu\,\mathrm du/\mathrm dy\).
- [ ] I can calculate a Reynolds number and tell laminar from turbulent flow.
- [ ] I can find head loss with the Darcy–Weisbach equation, for laminar and turbulent flow.
- [ ] I can add minor losses, and find pump head and input power for a system.
- [ ] I can find an unknown flow rate by iteration, and combine pipes in series and in parallel.
- [ ] I can find the operating point from a pump curve and a system curve, and choose a pump.
- [ ] I can use the momentum equation for jets and pipe bends.
- [ ] I can calculate drag, lift and terminal velocity.
- [ ] I can use dynamic similarity to scale a model test.
:::

## Limits of the model

- Losses assume fully developed flow in long pipes; just after a bend or entrance, the profile is still settling.
- The friction factor in the transition range (\(Re\) 2000–4000) is uncertain, and pipe roughness grows with age.
- \(C_D\) and \(C_L\) come from experiment or computer simulation (CFD) and change with \(Re\), shape and angle.
- Compressible flow, pipe networks and unsteady effects such as **water hammer** (a pressure shock when a valve shuts suddenly) need further theory.

:::recap
- \(\tau = \mu\,\mathrm du/\mathrm dy\); fluids stick to surfaces (no slip).
- \(Re = \rho vD/\mu\): below 2000 laminar, above 4000 turbulent.
- \(h_f = f\dfrac{L}{D}\dfrac{v^2}{2g}\) with Darcy \(f\): \(64/Re\) laminar, Haaland turbulent. Fittings add \(K v^2/2g\).
- Unknown flow: guess \(f\), find \(v\), update \(f\), repeat. Non-round ducts use \(D_h = 4A/P\).
- Series pipes add losses; parallel pipes share the flow with equal losses.
- Pump input power \(\rho g \dot V H/\eta\); operating point where pump and system curves cross. Keep pumps low to avoid cavitation.
- Friction loss grows roughly as \(1/D^5\) in turbulent flow, \(1/D^4\) in laminar.
- Momentum: \(\sum F = \dot m(v_{\text{out}} - v_{\text{in}})\) on the fluid; the body feels the opposite. Include pressure forces.
- Drag \(\tfrac12\rho v^2 C_D A\), lift \(\tfrac12\rho v^2 C_L A\); terminal velocity when drag and upthrust balance weight.
- Match \(Re\) to scale a model.
:::

:::links
- watch: [Fluid mechanics](https://efficientengineer.com/fluid-mechanics/) · The Efficient Engineer · animated laminar and turbulent flow, drag and pipe losses
- practise: [Fluid mechanics self-study quizzes](https://learncheme.com/quiz-yourself/interactive-self-study-modules/) · LearnChemE · interactive questions with worked feedback
- practise: [Problems with hints](https://isaacscience.org/) · Isaac Science · drag, viscosity and terminal velocity problems
- read: [Moody diagram](https://www.engineeringtoolbox.com/moody-diagram-d_618.html) · The Engineering ToolBox · the friction-factor chart in full
- read: [The drag equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/) · NASA Glenn · drag and its coefficient
- explore: [Airfoil](https://ciechanow.ski/airfoil/) · Bartosz Ciechanowski · interactive pictures of flow, pressure and lift

Links checked 23 December 2026.
:::

Next: [Engineering thermodynamics](#eng.thermo)

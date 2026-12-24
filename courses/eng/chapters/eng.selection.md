@chapter eng.selection
@title Choosing a material
@level a2
@paper H404 sections 5.1 to 5.3 · First-year degree: materials selection · BTEC Unit 3
@time 6–8 hours
@summary "Which material is best?" has no answer until you say what the part must do. You will turn a design need into numbers, derive the index that ranks materials for a light stiff or strong part, read a materials selection chart, and weigh cost, manufacture and carbon before you decide.

:::why
A bicycle, a ladder and an aircraft wing all need to be light and strong, yet they are made of different materials. A good choice comes from a method, not from a favourite. The same method is taught on first-year engineering degrees, and it stops you choosing "titanium" just because it sounds impressive.
:::

## Before you start

You need the families and properties from [Materials: structure and properties](#eng.materials), second moment of area and deflection from [Bending stress and deflection](#eng.bending), and log graphs from [The engineer's maths toolkit](#eng.maths).

:::try Warm-up
Q: (#eng.materials) Which has the larger Young modulus, a mild steel or a high-strength steel? By roughly how much?
A: Neither: all steels have almost the same modulus, about 200 to 210 GPa.
Q: (#eng.bending) Write the second moment of area of a square section of side \(b\).
A: \(I = bd^3/12 = b^4/12\).
Q: (#eng.maths) On log–log axes, what is the gradient of \(y = 3x^2\)?
A: 2, the power of \(x\).
:::

## From a need to a requirement

A client does not ask for "a material". They ask for something that does a job: "a seat post that will not break, as light as possible, for under £30". Before you can compare materials you have to split that sentence into four parts.

:::def Function
What the part has to do, stated mechanically: carry tension, resist bending, store energy, conduct heat.
:::

:::def Constraint
A condition the design **must** meet. A material that cannot meet it is rejected, however good it is otherwise.
:::

:::def Objective
The quantity you want to make as small or as large as possible, such as mass or cost.
:::

:::def Free variable
A dimension or choice you are allowed to change to meet the constraints, such as the thickness of a section or the material itself.
:::

:::key The four questions
1. **Function:** what does it do?
2. **Constraints:** what must be true? (strength, stiffness, size, temperature, conducting or not, safety)
3. **Objective:** what should be smallest or largest? (mass, cost, carbon)
4. **Free variables:** what can you change?
:::

Constraints do the first job. They remove every material that cannot do the work at all. This is **screening**, and it is quick. Only the materials that survive are ranked by the objective.

:::def Screening
Rejecting materials that fail a constraint, before any ranking is done.
:::

:::eg An electrician needs a step ladder. It must not conduct electricity, must not break under a person, and should be as light as possible for the money. List the function, constraints, objective and free variables, then screen aluminium, CFRP, GFRP and timber.
**Function:** to carry a person's weight in bending and compression, safely. [B1]

**Constraints:** strong and stiff enough; electrically insulating; fixed height and step spacing. [B1]

**Objective:** lowest mass (with cost as a second objective). [B1]

**Free variables:** the material and the cross-section of the side rails. [B1]

**Screening.** Aluminium is a metal and conducts: reject. CFRP contains carbon fibres, which conduct: reject. GFRP and dry timber pass. [B1] [B1]

**Check.** The constraint "insulating" removed the two lightest, strongest choices before any calculation. That is why screening comes first. (Wet or dirty timber can conduct, so electricians' ladders are often GFRP.)
:::

### The same questions, four products

Practise splitting the sentence before you touch a number. The free variable is often where the design skill lies.

| Product | Function | Key constraints | Objective | Free variables |
|---|---|---|---|---|
| Cycle helmet liner | absorb impact energy | thickness that fits the head; must crush, not shatter | least mass | material, density of foam |
| Saucepan base | pass heat to food | survives the hob; safe with food | even heating at low cost | material, thickness |
| Tent pole | resist bending | fits in a bag; must not stay bent | least mass | material, tube wall, diameter |
| Flood barrier panel | hold back water | strong in bending; resists water | least cost | material, thickness, support spacing |

Notice that "safe", "waterproof" and "will not rust" are constraints, while "light" and "cheap" are objectives. If a sentence contains "as ... as possible", it is an objective. If it contains "must", it is a constraint.

## Comparing at equal performance

Here is a common mistake. "Steel is stronger than aluminium, so a steel part is better." Stronger at the **same size** says nothing about a light design, because you can make the aluminium part bigger. The fair comparison is between parts that do **the same job**, each made just big enough, and then weighed.

To size a part you need a stiffness or a strength, and to weigh it you need a density. These are the typical values this chapter uses. The **failure stress** \(\sigma_f\) is the stress at which the part counts as failed: the yield stress if the material yields, otherwise the tensile strength.

| Material | \(\rho\) / \(\mathrm{kg\,m^{-3}}\) | \(E\) / GPa | \(\sigma_f\) / MPa |
|---|---|---|---|
| Steel S275 | 7850 | 210 | 275 |
| Steel S355 | 7850 | 210 | 355 |
| Aluminium 6082-T6 | 2700 | 70 | 260 |
| Ti-6Al-4V | 4430 | 114 | 880 |
| CFRP | 1550 | 110 | 600 |
| GFRP | 1850 | 20 | 180 |
| Wood, along grain | 650 | 12 | 40 |
| Nylon | 1130 | 2.9 | 60 |
| Grey cast iron | 7200 | 110 | 250 |
| Concrete | 2400 | 30 | 40 in compression, 3 in tension |
| Alumina | 3800 | 350 | 400 |
| Soda-lime glass | 2460 | 70 | 33 |

:::eg A tie rod 2.0 m long must carry 40 kN without yielding, with a safety factor of 2. It must also stretch by no more than 2.0 mm. Find the mass of the lightest solid rod in S355 steel, aluminium 6082-T6 and Ti-6Al-4V.
**Strength** needs \(A \ge \dfrac{SF \times F}{\sigma_y} = \dfrac{80\,000}{\sigma_y}\). **Stiffness** needs \(A \ge \dfrac{FL}{E\,\delta} = \dfrac{40\,000 \times 2000}{E \times 2.0}\), with \(E\) in MPa. [M1] [M1]

| Material | \(A\) for strength / mm² | \(A\) for stiffness / mm² | mass / kg |
|---|---|---|---|
| S355 (\(\sigma_y\) 355, \(E\) 210 GPa) | 225 | 190 | 3.54 |
| 6082-T6 (260, 70 GPa) | 308 | 571 | 3.09 |
| Ti-6Al-4V (880, 114 GPa) | 90.9 | 351 | 3.11 |

The rod needs the **larger** of the two areas in each row, then mass \(= \rho A L\) [A1] [A1] (A1 for the areas, A1 for the masses).

**Decision.** Aluminium, by a hair. Titanium would win by a mile if strength alone mattered (0.81 kg), but stiffness governs it. [B1]

**Check.** If stiffness alone mattered, all three would be about 3 kg (2.99, 3.09 and 3.11). That is because steel, aluminium and titanium have almost the same \(E/\rho\), which you meet next.
:::

## Performance indices

In the tie example, you could have ranked the materials without choosing any areas. The rod's mass depends on the material only through a single group of properties, the **performance index**. Derive it once and use it for ever.

:::def Performance index
A group of material properties that measures how well a material does a given job. The material with the highest index gives the lightest (or cheapest) design that meets the constraint.
:::

### A light, stiff tie

A tie of fixed length \(L\) carries a tension \(F\) and may stretch by at most \(\delta\). The area \(A\) is free. We want the least mass.

:::proof The index for a light stiff tie is \(E/\rho\)
Mass: \(m = \rho A L\) (the objective).

Constraint: \(\delta = \dfrac{FL}{AE}\), so \(A \ge \dfrac{FL}{E\delta}\).

Take the smallest area allowed: \(m = \dfrac{FL^2}{\delta} \times \dfrac{\rho}{E}\).

\(F\), \(L\) and \(\delta\) are fixed by the design. Only \(\rho/E\) depends on the material. The mass is least when \(E/\rho\) is greatest.
:::

For a **strong** tie the constraint is \(F \le \sigma_f A / SF\), where \(\sigma_f\) is the failure stress (yield for metals, tensile strength for composites). The same steps give \(m = SF \times F L \times \rho/\sigma_f\), so the index is \(\sigma_f/\rho\).

The ratio \(E/\rho\) is called the **specific stiffness**, and \(\sigma_f/\rho\) the **specific strength**.

### A light, stiff beam

Now the part bends. Take a simply supported beam with a load \(F\) at mid-span, span \(L\), and a square section of side \(b\) that is free. It may deflect by at most \(\delta\).

:::proof The index for a light stiff square beam is \(E^{1/2}/\rho\)
From [Bending stress and deflection](#eng.bending): \(\delta = \dfrac{FL^3}{48EI}\), with \(I = \dfrac{b^4}{12}\).

So \(\delta = \dfrac{FL^3}{4Eb^4}\), which gives \(b^2 = \sqrt{\dfrac{FL^3}{4E\delta}}\).

Mass: \(m = \rho b^2 L = \sqrt{\dfrac{FL^5}{4\delta}} \times \dfrac{\rho}{E^{1/2}}\).

The mass is least when \(E^{1/2}/\rho\) is greatest.
:::

The square root appears because making a section bigger makes it stiffer very quickly: \(I\) grows with the **fourth** power of the side. A low density material gives a big section for little mass, so density matters even more than in tension.

### A light, stiff panel

A **panel** is a wide flat part: a floor, a shelf, a table top. Its width \(w\) is fixed and only the thickness \(t\) is free. Then \(I = wt^3/12\).

:::proof The index for a light stiff panel is \(E^{1/3}/\rho\)
\(\delta = \dfrac{FL^3}{48EI} = \dfrac{FL^3}{4Ewt^3}\), so \(t = \left(\dfrac{FL^3}{4Ew\delta}\right)^{1/3}\).

Mass: \(m = \rho w t L\), which is proportional to \(\rho / E^{1/3}\).

The mass is least when \(E^{1/3}/\rho\) is greatest.
:::

### Strength in bending

For a strong beam or panel the constraint is on the bending stress. With a load \(F\) at mid-span the greatest bending moment is \(M = FL/4\), and the greatest stress is \(M/Z\), where \(Z\) is the section modulus of [Bending stress and deflection](#eng.bending). This stress must not pass the failure stress \(\sigma_f\). Here \(F\) is the design load, the working load times the safety factor.

:::proof The index for a light strong square beam is \(\sigma_f^{2/3}/\rho\)
**Constraint:** \(Z = b^3/6\), so \(\sigma_f \ge \dfrac{M}{Z} = \dfrac{FL}{4} \times \dfrac{6}{b^3} = \dfrac{3FL}{2b^3}\).

**Eliminate the free side:** the smallest side allowed is \(b = \left(\dfrac{3FL}{2\sigma_f}\right)^{1/3}\).

**Mass:** \(m = \rho b^2 L = \left(\dfrac{3F}{2}\right)^{2/3} L^{5/3} \times \dfrac{\rho}{\sigma_f^{2/3}}\).

**Index:** \(F\) and \(L\) are fixed by the design. The mass is least when \(\sigma_f^{2/3}/\rho\) is greatest.
:::

:::proof The index for a light strong panel is \(\sigma_f^{1/2}/\rho\)
**Constraint:** \(Z = wt^2/6\), so \(\sigma_f \ge \dfrac{M}{Z} = \dfrac{FL}{4} \times \dfrac{6}{wt^2} = \dfrac{3FL}{2wt^2}\).

**Eliminate the free thickness:** the smallest thickness allowed is \(t = \left(\dfrac{3FL}{2w\sigma_f}\right)^{1/2}\).

**Mass:** \(m = \rho w t L = \left(\dfrac{3FwL^3}{2}\right)^{1/2} \times \dfrac{\rho}{\sigma_f^{1/2}}\).

**Index:** \(F\), \(w\) and \(L\) are fixed by the design. The mass is least when \(\sigma_f^{1/2}/\rho\) is greatest.
:::

:::key The six indices for least mass (make them as large as possible)
| Part and free dimension | Stiffness | Strength |
|---|---|---|
| Tie (area free) | \(E/\rho\) | \(\sigma_f/\rho\) |
| Square beam (side free) | \(E^{1/2}/\rho\) | \(\sigma_f^{2/3}/\rho\) |
| Panel (thickness free) | \(E^{1/3}/\rho\) | \(\sigma_f^{1/2}/\rho\) |
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 312" role="img" aria-label="Three loaded parts. A tie: a rod of fixed length pulled at both ends, its area free. A beam: a square bar on two supports with a load at mid-span, its side b free. A panel: a wide flat plate of fixed width on two supports, its thickness t free."><text class="tl tb" x="165" y="16" text-anchor="middle">tie: area A free</text><rect class="fm s-ink sw1" x="80" y="32" width="170" height="14"/><path class="c1 sw2" d="M76 39L34 39" marker-end="url(#ahs)"/><path class="c1 sw2" d="M254 39L296 39" marker-end="url(#ahs)"/><text class="tl" x="40" y="30" text-anchor="middle">F</text><text class="tl" x="290" y="30" text-anchor="middle">F</text><path class="ln-m thin" d="M80 62L250 62"/><path class="ln-m thin" d="M80 57L80 67"/><path class="ln-m thin" d="M250 57L250 67"/><text class="tl" x="165" y="77" text-anchor="middle">L fixed</text><text class="tl tb" x="165" y="104" text-anchor="middle">beam: square side b free</text><rect class="fm s-ink sw1" x="60" y="146" width="190" height="14"/><path class="f2 s-ink sw1" d="M66 160l-8 13h16Z"/><path class="f2 s-ink sw1" d="M244 160l-8 13h16Z"/><path class="c1 sw2" d="M155 116L155 143" marker-end="url(#ahs)"/><text class="tl" x="170" y="128">F</text><rect class="fm s-ink sw1" x="274" y="139" width="28" height="28"/><text class="tl" x="288" y="182" text-anchor="middle">b</text><text class="tl" x="311" y="157" text-anchor="middle">b</text><text class="ts" x="155" y="193" text-anchor="middle">span L fixed</text><text class="tl tb" x="165" y="218" text-anchor="middle">panel: thickness t free</text><path class="fm s-ink sw1" d="M60 258L90 236H280L250 258Z"/><path class="fm2 s-ink sw1" d="M60 258H250V265H60ZM250 258L280 236V243L250 265Z"/><path class="f2 s-ink sw1" d="M68 265l-8 13h16Z"/><path class="f2 s-ink sw1" d="M240 265l-8 13h16Z"/><path class="c1 sw2" d="M170 224L170 245" marker-end="url(#ahs)"/><text class="tl" x="185" y="232">F</text><text class="ts" x="155" y="296" text-anchor="middle">span L fixed</text><text class="ts" x="305" y="258" text-anchor="middle">width w</text><text class="tl" x="46" y="266" text-anchor="middle">t</text><path class="ln-m thin" d="M56 258L56 265"/></svg><figcaption>The three standard cases. In each, the span or length is fixed by the design and one dimension of the section is free.</figcaption></figure>
:::

### The numbers

Work with \(E\) in GPa, \(\sigma_f\) in MPa and \(\rho\) in \(\mathrm{Mg\,m^{-3}}\) (tonnes per cubic metre: steel is 7.85). Only the **ratios** between materials matter, so any consistent units will do.

| Material | \(E/\rho\) | \(E^{1/2}/\rho\) | \(E^{1/3}/\rho\) | \(\sigma_f/\rho\) | \(\sigma_f^{2/3}/\rho\) | \(\sigma_f^{1/2}/\rho\) |
|---|---|---|---|---|---|---|
| Steel S275 | 26.8 | 1.85 | 0.76 | 35 | 5.4 | 2.1 |
| Aluminium 6082-T6 | 25.9 | 3.10 | 1.53 | 96 | 15 | 6.0 |
| Ti-6Al-4V | 25.7 | 2.41 | 1.09 | 199 | 21 | 6.7 |
| CFRP | 71.0 | 6.77 | 3.09 | 387 | 46 | 16 |
| GFRP | 10.8 | 2.42 | 1.47 | 97 | 17 | 7.3 |
| Wood, along grain | 18.5 | 5.33 | 3.52 | 62 | 18 | 9.7 |
| Nylon | 2.57 | 1.51 | 1.26 | 53 | 14 | 6.9 |

\(\sigma_f\) is the yield stress for the metals, nylon and wood, and the tensile strength for CFRP and GFRP.

Read the first column: steel, aluminium and titanium are within 5% of each other, so a stiff **tie** weighs nearly the same in all three. Now read the second column. Aluminium is well ahead of steel, and wood and CFRP are far ahead of both. This is why wooden beams and aluminium aircraft frames make sense.

The chart below turns the second column into masses. It shows the mass of a square beam that has the same deflection as a steel one, \(\dfrac{m}{m_{\text{steel}}} = \dfrac{\rho}{\rho_s}\sqrt{\dfrac{E_s}{E}}\).

:::html
<figure class="fig small"><svg viewBox="0 0 330 250" role="img" aria-label="Bar chart of beam mass for equal bending stiffness, steel equal to 1.00: cast iron 1.27, nylon 1.22, titanium 0.77, GFRP 0.76, aluminium 0.60, wood 0.35, CFRP 0.27."><text class="tl" x="82" y="26" text-anchor="end">cast iron</text><rect class="f1 s-ink sw1" x="90" y="14" width="190.1" height="16"/><text class="tl" x="286.1" y="26">1.27</text><text class="tl" x="82" y="54" text-anchor="end">nylon</text><rect class="f1 s-ink sw1" x="90" y="42" width="183.7" height="16"/><text class="tl" x="279.7" y="54">1.22</text><text class="tl" x="82" y="82" text-anchor="end">steel</text><rect class="fa s-ink sw1" x="90" y="70" width="150" height="16"/><text class="tl" x="246" y="82">1.00</text><text class="tl" x="82" y="110" text-anchor="end">titanium</text><rect class="f1 s-ink sw1" x="90" y="98" width="114.9" height="16"/><text class="tl" x="210.9" y="110">0.77</text><text class="tl" x="82" y="138" text-anchor="end">GFRP</text><rect class="f1 s-ink sw1" x="90" y="126" width="114.5" height="16"/><text class="tl" x="210.5" y="138">0.76</text><text class="tl" x="82" y="166" text-anchor="end">aluminium</text><rect class="f1 s-ink sw1" x="90" y="154" width="89.4" height="16"/><text class="tl" x="185.4" y="166">0.60</text><text class="tl" x="82" y="194" text-anchor="end">wood</text><rect class="f1 s-ink sw1" x="90" y="182" width="52" height="16"/><text class="tl" x="148" y="194">0.35</text><text class="tl" x="82" y="222" text-anchor="end">CFRP</text><rect class="f1 s-ink sw1" x="90" y="210" width="40.9" height="16"/><text class="tl" x="136.9" y="222">0.27</text><path class="ax" d="M90 8L90 236"/></svg><figcaption>Mass of a square beam needed for the same bending stiffness, compared with steel. Shorter is better.</figcaption></figure>
:::

:::eg A shelf is modelled as a simply supported square bar of span 1.00 m with 500 N at mid-span. It may deflect by 5.0 mm. Find the side and mass in steel, aluminium, wood and CFRP, and choose for a shelf that must be light.
From \(\delta = \dfrac{FL^3}{4Eb^4}\): \(b^4 = \dfrac{FL^3}{4E\delta}\), in mm with \(E\) in MPa [M1].

| Material | \(E\) / MPa | \(b\) / mm | mass / kg |
|---|---|---|---|
| Steel | 210 000 | 18.6 | 2.71 |
| Aluminium | 70 000 | 24.4 | 1.61 |
| Wood | 12 000 | 38.0 | 0.94 |
| CFRP | 110 000 | 21.8 | 0.74 |

The sides [A1] [A1]; masses from \(\rho b^2 L\) [A1].

**Decision.** CFRP is lightest, but wood is only 0.2 kg heavier and far cheaper and easier to fix. For a home shelf, choose wood. [B1]

**Check.** The mass ratios 1.61/2.71 = 0.60 and 0.94/2.71 = 0.35 agree with the bar chart, which used the index alone.
:::

:::warn Use the index that matches the part
\(E/\rho\) is for a **tie** (or a strut that cannot buckle). For a beam it is \(E^{1/2}/\rho\) and for a panel \(E^{1/3}/\rho\). Choosing steel for a light beam because \(E/\rho\) is as good as aluminium's is the most common mistake in materials selection.
:::

### A strength-limited design

Sometimes deflection does not matter, and the part only has to stay unbroken. Then you use the strength column and the failure stress.

:::eg A hanging sign is carried on a horizontal cantilever 1.0 m long with a square section. The sign pulls down with 2.0 kN at the free end. With a safety factor of 2 on the failure stress, find the side and mass of the bar in S355 steel, aluminium 6082-T6, Ti-6Al-4V and wood.
**Moment.** At the wall \(M = FL = 2.0 \times 1.0 = 2.0\,\mathrm{kN\,m} = 2.0 \times 10^6\,\mathrm{N\,mm}\) [B1]

**Constraint.** \(Z = \dfrac{b^3}{6} \ge \dfrac{SF \times M}{\sigma_f}\), so \(b^3 = \dfrac{6 \times 2 \times 2.0 \times 10^6}{\sigma_f}\) [M1]

| Material | \(\sigma_f\) / MPa | \(b\) / mm | mass / kg |
|---|---|---|---|
| S355 | 355 | 40.7 | 13.0 |
| 6082-T6 | 260 | 45.2 | 5.51 |
| Ti-6Al-4V | 880 | 30.1 | 4.01 |
| Wood | 40 | 84.3 | 4.62 |

The sides [A1] [A1]; masses \(\rho b^2 L\) [A1].

**Decision.** Titanium is lightest and costs the most. Wood is only 0.6 kg heavier but twice as deep, which may not fit under a shop front. Aluminium is a sensible compromise. [B1]

**Check.** The order (titanium, wood, aluminium, steel) is the order of \(\sigma_f^{2/3}/\rho\): 21, 18, 15, and 6.4 for S355.
:::

### When two constraints apply

A real part must usually be stiff enough **and** strong enough. Each constraint asks for its own size.

:::key Which constraint governs?
1. For each material, find the size needed for **each** constraint.
2. The part must take the **larger** size. The constraint that asks for it **governs** that material.
3. Compare the materials at their governing sizes, and pick the lightest.
:::

In the tie example, stiffness governs aluminium and titanium, and strength governs steel. A stronger grade of aluminium would not have made that rod any lighter.

## Shape: the third lever

The indices above compare **solid** sections of the same shape. You can also change the shape. In bending, material near the neutral axis does little work, so move it outwards.

:::eg A solid square bar of side 40 mm and a square tube with the same cross-sectional area and outer side 80 mm are made of the same material. Compare their bending stiffness.
**Solid bar.** \(I = \dfrac{40^4}{12} = 213\,000\,\mathrm{mm^4}\) [B1]

**Tube.** Same area: \(80^2 - a^2 = 40^2\), so the inner side is \(a = \sqrt{4800} = 69.3\,\mathrm{mm}\) [M1]
\(I = \dfrac{80^4 - a^4}{12} = \dfrac{80^4 - 4800^2}{12} = 1\,490\,000\,\mathrm{mm^4}\) [A1]

**Ratio** \(= 7.00\) [A1]. The tube is seven times as stiff, for the same mass of material.

**Check.** The wall is \((80 - 69.3)/2 = 5.4\,\mathrm{mm}\) thick. Make the walls much thinner and the tube would get stiffer still, until the thin wall crumples locally. That limit is why tubes are not made like foil.
:::

This is why beams are I-sections and bicycle frames are tubes. A material with low density can be made into a deep, thin-walled shape more easily, which is one more reason aluminium does well.

## Reading a selection chart

A **selection chart** plots one property against another for many materials, on **logarithmic** axes. Log scales are needed because properties range over factors of thousands: from about 0.9 to 9 Mg m⁻³ for density, and from below 0.01 to 400 GPa for modulus.

On log axes an index becomes a straight line. Suppose you want all materials with \(E^{1/2}/\rho = C\). Rearranged, \(E = (C\rho)^2\), so

\[\log E = 2\log\rho + 2\log C\]

a straight line of slope 2. Every material on the line has the same index; every material **above** the line has a larger index and makes a lighter beam. In the same way the tie index gives lines of slope 1 and the panel index lines of slope 3.

:::key Selection lines
| Index to maximise | Line on a log \(E\) – log \(\rho\) chart |
|---|---|
| \(E/\rho\) | slope 1 |
| \(E^{1/2}/\rho\) | slope 2 |
| \(E^{1/3}/\rho\) | slope 3 |

Move the line **up and to the left** (towards higher \(E\), lower \(\rho\)) until only a few materials remain above it.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 306" role="img" aria-label="Log-log chart of Young modulus against density. Alumina, steel and titanium sit high and to the right; CFRP and wood sit to the left; nylon and polyethylene low down. Dashed lines of slope 1, 2 and 3, numbered at the top, through aluminium: steel lies on the slope 1 line, and below the slope 2 and slope 3 lines."><path class="ax" d="M48 270L332 270"/><path class="ax" d="M48 270L48 22"/><path class="ln-m thin" d="M48 270L48 274"/><text class="ts" x="48" y="286" text-anchor="middle">300</text><path class="ln-m thin" d="M128.8 270L128.8 274"/><text class="ts" x="128.8" y="286" text-anchor="middle">1000</text><path class="ln-m thin" d="M202.6 270L202.6 274"/><text class="ts" x="202.6" y="286" text-anchor="middle">3000</text><path class="ln-m thin" d="M283.5 270L283.5 274"/><text class="ts" x="283.5" y="286" text-anchor="middle">10 000</text><path class="ln-m thin" d="M44 245.1L48 245.1"/><text class="ts" x="41" y="249.1" text-anchor="end">1</text><path class="ln-m thin" d="M44 162.4L48 162.4"/><text class="ts" x="41" y="166.4" text-anchor="end">10</text><path class="ln-m thin" d="M44 79.8L48 79.8"/><text class="ts" x="41" y="83.8" text-anchor="end">100</text><path class="ln-m thin dash" d="M48 171.5L327.6 22"/><path class="ln-m thin dash" d="M48 250.4L261.5 22"/><path class="ln-m thin dash" d="M84.9 270L239.5 22"/><circle class="fi" cx="267.2" cy="53.1" r="3.5"/><text class="tl" x="273.2" y="70.1">steel</text><circle class="fi" cx="228.8" cy="75.1" r="3.5"/><text class="tl" x="234.8" y="92.1">titanium</text><circle class="fi" cx="158.3" cy="76.4" r="3.5"/><text class="tl" x="151.3" y="80.4" text-anchor="end">CFRP</text><circle class="fi" cx="99.9" cy="155.9" r="3.5"/><text class="tl" x="95.9" y="174.9" text-anchor="end">wood</text><circle class="fi" cx="170.2" cy="137.6" r="3.5"/><text class="tl" x="178.2" y="155.6">GFRP</text><circle class="fi" cx="137.1" cy="206.9" r="3.5"/><text class="tl" x="144.1" y="210.9">nylon</text><circle class="fi" cx="125.4" cy="253.1" r="3.5"/><text class="tl" x="132.4" y="257.1">HDPE</text><circle class="fi" cx="218.5" cy="34.8" r="3.5"/><text class="tl" x="211.5" y="36.8" text-anchor="end">alumina</text><circle class="fi" cx="187.6" cy="123" r="3.5"/><text class="tl" x="197.6" y="137">concrete</text><circle class="fi" cx="195.5" cy="92.6" r="3.5"/><text class="tl" x="203.5" y="109.6">aluminium</text><text class="tl" x="326" y="16" text-anchor="middle">1</text><text class="tl" x="261.5" y="16" text-anchor="middle">2</text><text class="tl" x="239.5" y="16" text-anchor="middle">3</text><text class="tl" x="8" y="14">E / GPa (log scale)</text><text class="tl" x="190" y="302" text-anchor="middle">density / kg m⁻³ (log scale)</text></svg><figcaption>Young modulus against density on log scales, typical values. The three dashed lines pass through aluminium with slopes 1, 2 and 3 (in factors of ten), numbered at the top.</figcaption></figure>
:::

The lines look less steep than 1, 2 and 3 on the page because one factor of ten is drawn longer on the density axis than on the modulus axis. "Slope 2" means: ten times the density goes with a hundred times the modulus.

To draw a line yourself, work out two points on it and join them.

:::eg Draw the line \(E^{1/2}/\rho = 3.1\) (units: GPa and \(\mathrm{Mg\,m^{-3}}\)), which passes through aluminium. Which materials in the table of numbers lie above it, and which would you keep for a light stiff beam that must not shatter?
**Two points.** \(E = (3.1\rho)^2\). At \(\rho = 1\) (1000 kg m⁻³), \(E = 9.6\,\mathrm{GPa}\); at \(\rho = 4\) (4000 kg m⁻³), \(E = 154\,\mathrm{GPa}\) [M1] [A1].

**Above the line** (index greater than 3.1): CFRP (6.77) and wood (5.33). From the chart, alumina (4.92) is above it too; glass (3.40, not plotted) is just above it as well. [B1]

**Screen.** Alumina and glass are brittle. Their fracture toughness \(K_{IC}\), a measure of how well a material resists a crack growing (explained in [Why things break](#eng.failure), the next chapter), is only 4 and 0.6 MPa m\(^{1/2}\). Reject them for a beam that may be knocked. [B1]

**Check.** Steel (1.85) lies well below the line, as the bar chart showed. CFRP and wood are the two materials that real designers use for light stiff beams.
:::

A chart of **failure stress** against density works the same way, but the slopes change with the powers in the index. For a strong square beam, \(\sigma_f^{2/3}/\rho = C\) gives \(\sigma_f = (C\rho)^{3/2}\), so \(\log \sigma_f = 1.5\log\rho + 1.5\log C\): a line of slope 1.5. A strong tie gives slope 1 and a strong panel slope 2.

:::html
<figure class="fig small"><svg viewBox="0 0 340 306" role="img" aria-label="Log-log chart of failure stress against density. Titanium, CFRP, GFRP and wood lie above a dashed line of slope 1.5. Aluminium lies on the line, nylon just below it and steel far below it."><path class="ax" d="M48 270L332 270"/><path class="ax" d="M48 270L48 22"/><path class="ln-m thin" d="M48 270L48 274"/><text class="ts" x="48" y="286" text-anchor="middle">300</text><path class="ln-m thin" d="M128.8 270L128.8 274"/><text class="ts" x="128.8" y="286" text-anchor="middle">1000</text><path class="ln-m thin" d="M202.6 270L202.6 274"/><text class="ts" x="202.6" y="286" text-anchor="middle">3000</text><path class="ln-m thin" d="M283.5 270L283.5 274"/><text class="ts" x="283.5" y="286" text-anchor="middle">10 000</text><path class="ln-m thin" d="M44 241.3L48 241.3"/><text class="ts" x="41" y="245.3" text-anchor="end">10</text><path class="ln-m thin" d="M44 146L48 146"/><text class="ts" x="41" y="150" text-anchor="end">100</text><path class="ln-m thin" d="M44 50.7L48 50.7"/><text class="ts" x="41" y="54.7" text-anchor="end">1000</text><path class="ln-m thin dash" d="M48 243.2L287.3 22"/><circle class="fi" cx="267.2" cy="104.1" r="3.5"/><text class="tl" x="273.2" y="121.1">steel</text><circle class="fi" cx="228.8" cy="56" r="3.5"/><text class="tl" x="221.8" y="54" text-anchor="end">titanium</text><circle class="fi" cx="158.3" cy="71.8" r="3.5"/><text class="tl" x="151.3" y="75.8" text-anchor="end">CFRP</text><circle class="fi" cx="99.9" cy="183.9" r="3.5"/><text class="tl" x="92.9" y="181.9" text-anchor="end">wood</text><circle class="fi" cx="170.2" cy="121.7" r="3.5"/><text class="tl" x="163.2" y="123.7" text-anchor="end">GFRP</text><circle class="fi" cx="137.1" cy="167.1" r="3.5"/><text class="tl" x="144.1" y="181.1">nylon</text><circle class="fi" cx="195.5" cy="106.4" r="3.5"/><text class="tl" x="203.5" y="118.4">aluminium</text><text class="tl" x="259.3" y="32" text-anchor="end">slope 1.5</text><text class="tl" x="8" y="14">failure stress / MPa (log scale)</text><text class="tl" x="190" y="302" text-anchor="middle">density / kg m⁻³ (log scale)</text></svg><figcaption>Failure stress against density on log scales, for materials in the table. The dashed line is the square-beam strength index equal to 15, of slope 1.5. Materials above it make a lighter strong beam than aluminium 6082-T6, which sits on it.</figcaption></figure>
:::

:::eg On the strength chart, draw the line of slope 1.5 through aluminium 6082-T6, \(\sigma_f^{2/3}/\rho = 15\) (MPa and \(\mathrm{Mg\,m^{-3}}\)). Which materials make a lighter strong beam than aluminium? Check two of them with the table.
**Two points.** \(\sigma_f = (15\rho)^{1.5}\). At \(\rho = 1\), \(\sigma_f = 58.1\,\mathrm{MPa}\); at \(\rho = 4\), \(\sigma_f = 465\,\mathrm{MPa}\). [M1] [A1]

**Read.** Above the line: titanium, CFRP, GFRP and wood. Nylon is just below, and steel is far below. [B1]

**GFRP:** at its density of 1.85 the line is at \((15 \times 1.85)^{1.5} = 146\,\mathrm{MPa}\), and GFRP reaches 180 MPa. Its index is \(180^{2/3}/1.85 = 17.2\), above 15. [M1] [A1]

**Titanium:** at 4.43 the line is at 542 MPa, and the alloy reaches 880 MPa. Its index is \(880^{2/3}/4.43 = 20.7\). [A1]

**Decision.** All four pass, with CFRP (46) far ahead. Now screen: CFRP costs far more and can be damaged by knocks without showing it, so a low-cost rail might still be aluminium or GFRP.

**Check.** At the same density, a material twice as strong as the line has an index \(2^{2/3} = 1.6\) times as large. So compare each point with the line directly below it, not with the heights of the other points.
:::

In the widget below, pick the index and then move the line up with the slider. The list under the chart gives the materials above the line, best first. The bubbles show the range of each material, and the ranking uses the middle of each bubble.

:::html
<div class="widget" data-w="eng-ashby" data-x="density" data-y="E" data-index="tie"></div>
:::

The widget draws each material as a bubble covering its whole family, so a family can straddle a line: aluminium alloys run from 30 to 500 MPa. When that happens, the choice of grade decides.

You should have seen that with the tie index, steel, aluminium and titanium leave the list at about the same setting of the line. With the beam or panel index, steel leaves long before aluminium, and CFRP and wood stay to the end. Switch the vertical axis to strength and the order changes again.

## Beyond mass: cost, making and the planet

A material index ranks by one objective. Real choices have several.

### Cost

For least **cost** instead of least mass, replace \(\rho\) by \(\rho C\), where \(C\) is the price per kilogram: the index for a cheap stiff beam is \(E^{1/2}/(\rho C)\). Prices change, so take them from a supplier for the job in hand.

:::eg For the sign bracket above, a quotation gives these prices per kg: steel £0.90, aluminium £2.80, wood £0.80, titanium £25. Which bar costs least in material?
Cost = mass × price per kg, using unrounded masses [M1].

Steel £11.70, aluminium £15.40, wood £3.70, titanium £100 [A1] [A1]

**Decision.** The timber bar is cheapest by a factor of three. Before accepting it, ask how it will be protected from rain and whether the 84 mm section fits. [B1]

**Check.** The lightest bar (titanium) is the dearest, about 27 times the cost of timber. "Lightest" and "cheapest" are different objectives and give different answers.
:::

These are only material costs. The cost of making the part (tooling, meaning the moulds, dies and cutters made for the job; machining time; joining) can be larger than the cost of the material, so ask a supplier for a price for the finished part.

### Data, limits and the environment of use

Every number in this chapter is a **typical** value. Real properties come in ranges, set by composition and heat treatment. A design that must be safe uses the **minimum** value that the standard guarantees for the grade you order, not the average.

Constraints often come from the surroundings, not the load:

- **Temperature.** Most polymers soften well below 200 °C. Some steels become brittle in the cold. At high temperature metals creep.
- **Environment.** Sea water, road salt and sunlight attack different materials in different ways.
- **Safety and health.** Food contact, fire, toxicity and sharp fibres can each rule a material out.

Write these as constraints at the start. A material that fails one of them is screened out, however good its index.

### Manufacture and availability

A material is no use if you cannot make the shape. Ask:

- **Can it be formed?** Sheet bends, plastics injection mould, metals cast or machine, composites are laid up by hand or machine.
- **Can it be joined?** Steels weld easily; many aluminium alloys lose strength when welded; composites are bonded or bolted.
- **How many parts?** A mould costs a lot, so injection moulding only pays off in large numbers.
- **Is it available** in the size and grade, at short notice?

[Manufacturing processes](#eng.manufacturing) returns to these.

### Recycling and embodied carbon

:::def Embodied carbon
The greenhouse gas released in making a material, given as kg of carbon dioxide equivalent (kg CO₂e) per kg of material, usually from raw materials to the factory gate.
:::

The table below gives typical **2020 values**, from raw materials to the factory gate.

| Material | kg CO₂e per kg |
|---|---|
| Unreinforced concrete (UK average) | 0.103 |
| Softwood (not counting stored carbon) | 0.263 |
| Plywood | 0.681 |
| Reinforcement steel bar (UK) | 0.684 |
| Steel open sections (UK) | 2.45 |

An **open section** is a length of rolled metal whose cross-section does not close into a loop, such as an I-beam, a channel (U-shaped) or an angle (L-shaped).

Comparing **per kilogram** is misleading, because a job does not need the same mass of each material. Compare **carbon per job**: multiply the mass you need by the carbon per kg.

:::eg For the shelf of the worked example above, compare the embodied carbon of the steel bar and the wooden bar. Use steel sections 2.45 and softwood 0.263 kg CO₂e per kg.
Steel: \(2.71 \times 2.45 = 6.64\,\mathrm{kg\,CO_2e}\) [M1] [A1]

Wood: \(0.938 \times 0.263 = 0.247\,\mathrm{kg\,CO_2e}\) [A1]

**Decision.** The wooden shelf carries about one twenty-seventh of the embodied carbon. [B1]

**Check.** Per kilogram the ratio is only \(2.45/0.263 = 9.3\). The other factor of 2.9 comes from the mass needed. A real steel shelf would be a thin section, not a solid bar, so it would use much less steel than this: shape matters as well as material.
:::

For a stiff strut or column in compression (assuming it cannot buckle), the carbon per job is proportional to \(\rho \times \text{carbon}/E\). That gives 92 for steel sections, 14 for softwood and 8 for unreinforced concrete. Concrete wins in compression, but it needs steel to carry tension.

**Recycling** changes the picture again. Steel and aluminium are recycled widely, and using scrap saves much of the energy of making new metal. Thermosets and mixed composites are hard to recycle. Timber can be reused or burned for energy.

## Ranking and justifying a choice

When objectives conflict, engineers often use a **weighted decision matrix**.

:::def Weighted decision matrix
A table that scores each option against each criterion, multiplies each score by the weight of that criterion, and adds up the results.
:::

:::steps
1. Screen out every option that fails a constraint.
2. Choose the criteria and give each a weight. The weights add to 1.
3. Score each option (here 1 to 5) on each criterion, with a reason you can defend.
4. Total each option: the sum of weight × score.
5. **Test the weights:** change them a little and see whether the winner changes.
:::

:::eg A maker of city bicycles compares four frame materials. The team agrees the weights and scores (out of 5) below. Which material wins, and how sure can they be?

| Criterion | weight | steel | aluminium | CFRP | titanium |
|---|---|---|---|---|---|
| Low mass | 0.35 | 2 | 4 | 5 | 4 |
| Low cost | 0.35 | 5 | 4 | 1 | 1 |
| Easy to make | 0.20 | 5 | 4 | 2 | 2 |
| Survives knocks | 0.10 | 5 | 3 | 2 | 4 |

Steel: \(0.35 \times 2 + 0.35 \times 5 + 0.20 \times 5 + 0.10 \times 5 = 3.95\) [M1] [A1]
Aluminium: 3.90. CFRP: 2.70. Titanium: 2.55. [A1]

**Test the weights.** Move 0.10 of weight from cost to mass: steel 3.65, aluminium 3.90. The winner changes. [B1]

**Decision.** Steel and aluminium are effectively equal on these numbers. The choice rests on how much the customer values a light bicycle, so ask them before committing. [B1]

**Check.** CFRP and titanium are far behind under both sets of weights, so dropping them is safe.
:::

:::exam Writing a justification
A strong answer links **requirement → property → material → evidence**, and names what you give up:
"The rail must be stiff and light in bending, so I compare \(E^{1/2}/\rho\). CFRP ranks first but conducts and is expensive; GFRP meets the insulation constraint, so I choose GFRP and accept a heavier ladder."
:::

## Four short case studies

**Bicycle frame.** Frames are tubes, which bend and twist. Steel is cheap, tough and easy to braze (join with a melted filler metal, without melting the steel) or weld. Aluminium gives a lighter frame with fatter tubes. CFRP is lightest and can be shaped exactly where stiffness is needed, but is costly and can be damaged without showing it. Titanium does not rust and lasts well, at a high price. The "best" frame depends on the rider.

**Ladder.** The side rails are beams, so \(E^{1/2}/\rho\) and \(\sigma_f^{2/3}/\rho\) matter. Aluminium is the usual choice: light, stiff enough, cheap and resistant to corrosion. Near electricity, GFRP replaces it.

**Drinks bottle.** Constraints: hold the drink without leaking or spoiling it; withstand handling. Glass is stiff, inert and recyclable but heavy and brittle. PET plastic is very light and tough, but hard to reuse. Aluminium cans are light and widely recycled. A reusable bottle is often stainless steel: tough and long lasting, so its larger embodied carbon is spread over many uses. How many uses?

:::eg A single-use plastic bottle has a mass of 25 g, and its material carries 3.0 kg CO₂e per kg. A stainless steel bottle has a mass of 300 g at 6.0 kg CO₂e per kg, and each wash adds 0.010 kg CO₂e (all sample data). After how many uses does the steel bottle have the smaller total?
**Single use:** \(0.025 \times 3.0 = 0.075\,\mathrm{kg}\) for every drink. [B1]

**Steel:** \(0.300 \times 6.0 = 1.8\,\mathrm{kg}\) to make it, then 0.010 kg for every drink. [B1]

**After \(n\) drinks,** steel wins when \(1.8 + 0.010n < 0.075n\), so \(n > \dfrac{1.8}{0.065} = 27.7\). From the 28th use the steel bottle is ahead. [M1] [A1]

**Per use:** 0.19 kg after 10 uses, but only 0.028 kg after 100. [A1]

**Decision.** For someone who will use it daily, choose steel: it is ahead within a month. As a give-away that may be used a few times and forgotten, it does more harm than the plastic. **Check** the weakest number: if washing cost 0.040 kg, the answer would rise to 52 uses, and the decision for a daily user would not change.
:::

**Bridge deck.** A deck is a panel, so \(E^{1/3}/\rho\) favours a thick light material, but a bridge must also resist fatigue, weather and collisions, and last for many decades. Reinforced concrete and steel remain normal; GFRP decks are used where low mass or corrosion resistance matters most.

:::eg A footbridge deck panel spans 3.0 m between beams and is 1.0 m wide. A 20 kN load at mid-span may deflect it by 10 mm at most. Treat it as a solid plate and compare steel, aluminium 6082-T6 and GFRP from the course table.
**Thickness,** from \(\delta = \dfrac{FL^3}{4Ewt^3}\):
\[t^3 = \frac{FL^3}{4Ew\delta} = \frac{20\,000 \times 3000^3}{4 \times E \times 1000 \times 10}\] [M1]

| Material | \(E\) / GPa | \(t\) / mm | mass / kg |
|---|---|---|---|
| Steel | 210 | 40.1 | 943 |
| Aluminium | 70 | 57.8 | 468 |
| GFRP | 20 | 87.7 | 487 |

[A1] [A1] (one for the thicknesses, one for the masses)

**Ranking.** This is the order of \(E^{1/3}/\rho\): 1.53, 1.47 and 0.76. Aluminium and GFRP halve the mass of steel and are within 4% of each other. [B1]

**Strength:** the greatest stress, \(\dfrac{3FL}{2wt^2}\), is 56 MPa in the steel and 12 MPa in the GFRP, far below failure. Stiffness governs. [M1] [A1]

**Decision.** Choose GFRP for a deck that is salted in winter, because it does not rust, provided there is room for 88 mm of depth. Choose aluminium if the depth is limited. [B1]

**Check.** A solid plate is only a model: real decks are ribbed or hollow, which saves much of this mass. Creep, fatigue and the joints still need checking.
:::

### Working one through: a ladder rail

Treat one side rail of a ladder as a simply supported square bar 3.0 m long, with 800 N at the middle. It may deflect by 25 mm. Compare aluminium with GFRP, then think about what the numbers leave out.

:::eg Find the side and mass of the rail in aluminium (\(E = 70\,\mathrm{GPa}\), \(\rho = 2700\,\mathrm{kg\,m^{-3}}\)) and in GFRP (\(E = 20\,\mathrm{GPa}\), \(\rho = 1850\,\mathrm{kg\,m^{-3}}\)), and decide.
\[b^4 = \frac{FL^3}{4E\delta} = \frac{800 \times 3000^3}{4 \times E \times 25}\] [M1]

Aluminium: \(b = 41.9\,\mathrm{mm}\) and mass \(= 2700 \times 0.0419^2 \times 3.0 = 14.2\,\mathrm{kg}\) [A1]

GFRP: \(b = 57.3\,\mathrm{mm}\) and mass \(= 18.2\,\mathrm{kg}\) [A1]

**Decision.** Aluminium saves 4.0 kg per rail. Near overhead cables or electrical work, GFRP is required whatever the mass, because it does not conduct. [B1]

**Check.** The mass ratio \(14.2/18.2 = 0.78\) equals the ratio of the indices, \(2.42/3.10\). Real rails are thin channels (lengths with a U-shaped cross-section) or tubes, which are far lighter than solid bars, but the ranking of the materials stays much the same.
:::

### The end of the product's life

Choose with the end in mind. A part made of one material is easier to recycle than a glued mixture. Screws and snap fits come apart, glue often does not. Mark plastic parts with their type so that they can be sorted. A product that can be repaired, or whose parts can be reused, avoids making new material at all.

Recycled metal saves carbon because remelting scrap takes far less energy than winning metal from its ore. If a fraction \(r\) of a part is recycled metal, its carbon per kilogram is the weighted average of the two sources.

:::eg An aluminium bracket has a mass of 0.50 kg. As sample data, new aluminium carries 12 kg CO₂e per kg and recycled aluminium 0.8 kg CO₂e per kg. Find the carbon in the bracket when it is all new, half recycled and 75% recycled.
**Per kilogram:** \(c = 0.8r + 12(1 - r)\) [M1]

**All new** (\(r = 0\)): \(0.50 \times 12 = 6.0\,\mathrm{kg\,CO_2e}\) [A1]

**Half recycled:** \(c = 6.4\), so the bracket carries 3.2 kg CO₂e. [A1]

**75% recycled:** \(c = 3.6\), so 1.8 kg CO₂e. [A1]

**Decision.** Specify recycled content, and design the bracket so that it can be separated and recycled again. **Check:** even 75% recycled metal still carries 1.8 kg, and 1.5 kg of that comes from the 25% that is new. The last part of new metal matters most. Scrap is also limited in supply, so long life and using less metal still count.
:::

:::eg Spot the error: choose between steel and wood for a light stiff floor beam (square section).
A student wrote this answer.

Line 1: index for a light stiff beam is \(E/\rho\)

Line 2: steel \(= 210/7.85 = 26.8\)

Line 3: wood \(= 12/0.65 = 18.5\)

Line 4: steel has the larger index, so the steel beam is lighter

**Line 1 is wrong: \(E/\rho\) is the index for a tie.** For a square beam it is \(E^{1/2}/\rho\). The method is wrong, so line 1 scores [M0] and the conclusion scores [A0]. The divisions are correct [B1] [B1].

Correct working: steel \(\sqrt{210}/7.85 = 1.85\), wood \(\sqrt{12}/0.65 = 5.33\) [M1]
so the **wooden** beam is lighter [A1], about 0.35 of the mass of the steel one [A1].

Check: timber floor joists are everywhere. A solid steel square bar as a floor beam would be absurdly heavy.
:::

:::try Practice
Q: A tent pole must not break in wind and should weigh as little as possible. Name one function, one constraint, the objective and one free variable.
A: Function: resist bending from the wind and fabric. Constraint: must not fail under the design load (and must fit a given length). Objective: least mass. Free variable: the material, or the tube wall thickness.
Q: Calculate \(E/\rho\) and \(E^{1/2}/\rho\) for alumina (\(E = 350\,\mathrm{GPa}\), \(\rho = 3800\,\mathrm{kg\,m^{-3}}\)).
A: \(\rho = 3.80\). \(E/\rho = 350/3.80 = 92.1\); \(E^{1/2}/\rho = \sqrt{350}/3.80 = 4.92\).
Q: Which material gives the lighter strong tie, S355 steel (\(\sigma_f = 355\,\mathrm{MPa}\)) or GFRP (180 MPa)? Give the mass ratio GFRP to steel.
A: Index \(\sigma_f/\rho\): S355 \(= 355/7.85 = 45.2\); GFRP \(= 180/1.85 = 97.3\). GFRP is lighter, with mass ratio \(45.2/97.3 = 0.46\).
Q: For a light stiff panel, find the mass of an aluminium panel as a fraction of a steel one of the same stiffness.
A: Ratio \(= \dfrac{0.757}{1.53} = 0.50\): the index of steel divided by the index of aluminium.
Q: What is the slope of the line for a light stiff panel on a log \(E\) against log \(\rho\) chart? Why?
A: 3. From \(E^{1/3}/\rho = C\), \(E = (C\rho)^3\), so \(\log E = 3\log\rho + 3\log C\).
Q: A material has \(E = 45\,\mathrm{GPa}\) and \(\rho = 1800\,\mathrm{kg\,m^{-3}}\). Is it above or below the line \(E^{1/2}/\rho = 3.1\)?
A: \(\sqrt{45}/1.8 = 3.73 > 3.1\), so it is above the line.
Q: A concrete column contains 2400 kg of unreinforced concrete and 120 kg of reinforcement bar. Find its embodied carbon with the 2020 values.
A: \(2400 \times 0.103 + 120 \times 0.684 = 247 + 82 = 329\,\mathrm{kg\,CO_2e}\).
Q: Why is it not enough to say "CFRP is the best material for a ladder because it is strongest"?
A: Strength is only one property. CFRP conducts electricity, is expensive and can be damaged by knocks without showing it. A choice must meet every constraint and then be ranked on the objective.
:::

:::try Exam practice ★ to ★★★
Q: [4 marks] ★ Define the terms constraint and objective, and give one example of each for a saucepan handle.
A: A constraint is a condition that must be met [B1], for example: must stay cool enough to hold, or must not soften at cooking temperatures [B1]. An objective is a quantity to be minimised or maximised [B1], for example: least cost. [B1]
Q: [4 marks] ★ Show that, for a strong tie of fixed length carrying a fixed load, the lightest design uses the material with the greatest \(\sigma_f/\rho\).
A: The tie must satisfy \(F \le \sigma_f A\) (with any safety factor included in \(F\)) [M1], so the least area is \(A = F/\sigma_f\) [A1].
Mass \(m = \rho A L = FL\,\rho/\sigma_f\) [M1]. \(F\) and \(L\) are fixed, so \(m\) is least when \(\sigma_f/\rho\) is greatest. [A1]
Q: [6 marks] ★★ A square cantilever must be light and strong. Compare aluminium 6082-T6 (\(\sigma_f = 260\,\mathrm{MPa}\)) with Ti-6Al-4V (880 MPa): which gives the lighter beam, and by what percentage?
H: The square-beam strength index is \(\sigma_f^{2/3}/\rho\).
A: Aluminium: \(260^{2/3}/2.70 = 15.1\) [M1] [A1]
Titanium: \(880^{2/3}/4.43 = 20.7\) [A1]
Titanium has the higher index, so it is lighter [B1]. Mass ratio Ti/Al \(= 15.1/20.7 = 0.728\) [M1], so the titanium beam is about 27% lighter [A1].
Q: [5 marks] ★★ A light stiff tie is wanted and cost matters. Take the price of steel as £0.90 per kg and of aluminium as £2.80 per kg. Find which gives the cheaper tie, and by what factor.
H: The index for a cheap stiff tie is \(E/(\rho C)\).
A: Steel: \(E/(\rho C) = 210/(7.85 \times 0.90) = 29.7\) [M1] [A1]
Aluminium: \(70/(2.70 \times 2.80) = 9.26\) [A1]
The steel tie is cheaper [B1], by a factor of \(29.7/9.26 = 3.2\). [A1]
Q: [8 marks] ★★★ A flat floor panel 2.0 m long and 0.60 m wide is simply supported at its ends and carries 800 N at the middle. It must deflect by no more than 6.0 mm. (a) Show that \(t^3 = \dfrac{FL^3}{4Ew\delta}\). (b) Find the thickness and mass in plywood, taking \(E = 9.0\,\mathrm{GPa}\) and \(\rho = 600\,\mathrm{kg\,m^{-3}}\). (c) Repeat for aluminium 6082-T6. (d) Suggest which to choose.
H: Start from \(\delta = FL^3/(48EI)\) with \(I = wt^3/12\).
H: Work in N and mm, with \(E\) in MPa.
A: (a) \(I = wt^3/12\), so \(\delta = \dfrac{FL^3}{48E \times wt^3/12} = \dfrac{FL^3}{4Ewt^3}\) [M1], which rearranges to the result [A1].
(b) \(t^3 = \dfrac{800 \times 2000^3}{4 \times 9000 \times 600 \times 6.0}\) [M1], so \(t = 36.7\,\mathrm{mm}\) [A1]
Mass \(= 600 \times 2.0 \times 0.60 \times 0.0367 = 26.4\,\mathrm{kg}\) [A1]
(c) \(t = 18.5\,\mathrm{mm}\) [A1], mass \(= 2700 \times 2.0 \times 0.60 \times 0.01852 = 60.0\,\mathrm{kg}\) [A1]
(d) Plywood: less than half the mass, cheaper and easy to fix, provided it is kept dry. [B1]
Q: [6 marks] ★★★ A designer says "a light stiff strut should always be titanium because titanium is the best metal." Evaluate this statement.
H: Compare the specific stiffness of titanium with other materials, then think about cost and making.
A: For stiffness in tension or compression the index is \(E/\rho\) [B1]; titanium (25.7) is no better than steel (26.8) or aluminium (25.9) [B1] and much worse than CFRP (71) [B1]. It is also expensive and harder to machine [B1]. Its strengths are high specific strength and corrosion resistance, so it may suit a strength-limited part [B1]. The statement is false: there is no best material, only the best for a stated function, constraints and objective. [B1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A light stiff beam has a solid **circular** section of radius \(r\), which is free, with \(I = \pi r^4/4\). It is simply supported with a central load. (a) Derive the index. (b) Find the mass ratio of a circular aluminium beam to a square aluminium beam of the same stiffness.
H: Write \(r^2\) in terms of \(E\) from the deflection formula, then use \(m = \rho \pi r^2 L\).
H: For (b), put both masses in terms of the same \(FL^3/(4E\delta)\).
A: (a) \(\delta = \dfrac{FL^3}{48EI} = \dfrac{FL^3}{12\pi E r^4}\) [M1], so \(r^2 = \sqrt{\dfrac{FL^3}{12\pi E\delta}}\) [A1]
\(m = \rho\pi r^2 L \propto \rho/E^{1/2}\) [M1], so the index is again \(E^{1/2}/\rho\) [A1]
(b) Square: \(b^4 = \dfrac{FL^3}{4E\delta} = K\). Circle: \(r^4 = \dfrac{K}{3\pi}\) [M1]
\(\dfrac{m_c}{m_s} = \dfrac{\pi r^2}{b^2} = \dfrac{\pi}{\sqrt{3\pi}} = \sqrt{\dfrac{\pi}{3}} = 1.023\) [M1] [A1]: the circle is about 2% heavier. The shape of a solid section matters little; **hollow** shapes are where the big savings are.
Q: [6 marks] ★★★ A tube of fixed outer diameter but free wall thickness \(t\) is used as a tie and as a beam. Explain why its index for bending stiffness is closer to \(E/\rho\) than \(E^{1/2}/\rho\), and what this means for choosing between steel and aluminium tubes.
H: For a thin wall, how do \(A\) and \(I\) each change when \(t\) is doubled?
A: For a thin tube of radius \(R\), \(A = 2\pi Rt\) and \(I \approx \pi R^3 t\) [M1] [A1]: both are proportional to \(t\) [B1]. So the mass needed for a given stiffness goes as \(\rho/E\) [B1]. Steel and aluminium then give nearly the same mass (26.8 and 25.9) [B1]; aluminium wins in bicycle and aircraft tubes only when the designer can also make the diameter bigger. [B1]
:::

:::quiz
? Which is a constraint rather than an objective for a bicycle helmet?
- Make it as light as possible
+ It must absorb the impact energy
- Make it as cheap as possible
- Keep embodied carbon low
> A constraint must be met; the others are quantities to minimise.

? The index for a light, stiff panel of fixed width is
- \(E/\rho\)
- \(E^{1/2}/\rho\)
+ \(E^{1/3}/\rho\)
- \(\sigma_f/\rho\)
> I = wt³/12 grows with the cube of the thickness, giving the cube root.

? Steel and aluminium have nearly equal \(E/\rho\). For a light stiff square beam
+ aluminium is lighter
- they are equal again
- steel is lighter
- neither can be used
> The beam index is \(E^{1/2}/\rho\), and aluminium's (3.10) is well above steel's (1.85).

? On log–log axes of \(E\) against \(\rho\), lines of constant \(E/\rho\) have slope
- 0
+ 1
- 2
- 3
> E = Cρ, so log E = log ρ + log C.

? Which material passes the screen "electrically insulating, low mass"?
- CFRP
- aluminium
- titanium
+ GFRP
> Carbon fibres and metals conduct.

? A material has 3 times the carbon per kg of another, but only half the mass is needed for the job. Its carbon per job is
- 3 times as large
+ 1.5 times as large
- half as large
- 6 times as large
> Carbon per job = mass × carbon per kg: 0.5 × 3 = 1.5.

? In a weighted decision matrix, the top two options differ by 0.05. The best next step is to
+ check whether small changes of weight reverse them
- choose the top one without further work
- remove the criterion with the largest weight
- add up the scores without weights
> A tiny margin means the result depends on the judgements made.

? A strong tie's mass depends on the material through
- \(\rho \sigma_f\)
- \(\rho/E\)
- \(\sigma_f/\rho\)
+ \(\rho/\sigma_f\)
> m = FLρ/σ_f: a large σ_f/ρ means a small mass.
:::

:::checklist What you can now do
- [ ] I can turn a design need into function, constraints, objective and free variables, and screen materials.
- [ ] I can derive the index for a light stiff or strong tie, beam and panel.
- [ ] I can use the right index to compare materials at equal performance.
- [ ] I can read a log–log selection chart and draw lines of slope 1, 2 and 3.
- [ ] I can include cost, manufacture, availability, recycling and embodied carbon.
- [ ] I can rank options with a weighted matrix, test the weights, and justify a choice in words.
:::

## Limits of the model

- Real parts have more complex loads, and several constraints may bite at once: check each and design to the most severe.
- Shape factors matter: I-sections and tubes beat solid sections, and first-year courses add a shape factor to each index.
- Fracture, fatigue, corrosion and temperature can rule out a high-ranking material: see [Why things break](#eng.failure).
- Property values come in ranges. A design uses minimum values from the standard for the grade you order.

:::recap
- Function, constraints, objective, free variables; screen first, then rank.
- Compare materials doing the same job, not at the same size.
- Stiffness indices: tie \(E/\rho\), beam \(E^{1/2}/\rho\), panel \(E^{1/3}/\rho\). Strength: \(\sigma_f/\rho\), \(\sigma_f^{2/3}/\rho\), \(\sigma_f^{1/2}/\rho\).
- On log \(E\)–log \(\rho\) charts these are lines of slope 1, 2 and 3; materials above the line are better.
- For cost replace \(\rho\) with \(\rho C\); compare carbon per job, not per kg.
- Use a weighted matrix for conflicting objectives and test the weights.
- There is no best material, only the best for a stated job.
:::

:::links
- watch: [Materials science](https://efficientengineer.com/materials-science/) · The Efficient Engineer · properties and why they matter for design
- practise: [Engineering problem sets](https://i-want-to-study-engineering.org/) · I Want to Study Engineering · problems in the style of university applications
- explore: [Recycling of metals](https://www.doitpoms.ac.uk/tlplib/recycling-metals/index.php) · DoITPoMS, University of Cambridge · energy saved by recycling
- read: [The circular economy](https://www.ellenmacarthurfoundation.org/topics/circular-economy-introduction/overview) · Ellen MacArthur Foundation · designing out waste
- read: [Mechanical properties of materials](https://mechanicalc.com/reference/mechanical-properties-of-materials) · MechaniCalc · data to feed an index

Links checked 23 December 2026.
:::

Next: [Why things break: fracture, fatigue and creep](#eng.failure)

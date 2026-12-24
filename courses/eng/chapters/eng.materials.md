@chapter eng.materials
@title Materials: structure and properties
@level as
@paper H404 sections 5 and 6.3 · First-year degree: materials · BTEC Unit 2 (B1, B2)
@time 8–10 hours
@summary Why is a car body pressed from one steel and a spring made from another? You will learn the families of engineering materials, read a tensile test curve, connect properties to the way atoms and chains are arranged, and see how engineers change a material to suit a job.

:::why
Every design ends as a real object made of something. A part that is drawn perfectly and calculated correctly still fails if it is made from the wrong material. An engineer needs the words to say what a part must do, the numbers that measure it, and some idea of why one material behaves so differently from another.
:::

## Before you start

You need stress, strain and the Young modulus from [Deformation of solids](#phys.solids) and [Stress, strain and safety factors](#eng.stress), metallic and covalent bonding from [Chemical bonding](#chem.bonding), and unit conversion from [Units, dimensions and estimation](#eng.units).

:::try Warm-up
Q: (#phys.solids) A wire of cross-sectional area \(2.0\,\mathrm{mm^2}\) carries 300 N. Find the stress in MPa.
A: \(\sigma = F/A = 300/2.0 = 150\,\mathrm{N\,mm^{-2}} = 150\,\mathrm{MPa}\).
Q: (#chem.bonding) What holds the atoms of a metal together?
A: Positive metal ions held in place by their attraction to a shared "sea" of delocalised electrons.
Q: (#eng.units) Write 70 GPa in \(\mathrm{N\,mm^{-2}}\).
A: \(70\,\mathrm{GPa} = 70\,000\,\mathrm{MPa} = 70\,000\,\mathrm{N\,mm^{-2}}\).
:::

## The families of materials

There are tens of thousands of engineering materials. Nobody learns them all. Instead, engineers sort them into a few **families**. Materials in one family are built in a similar way, so they behave in a similar way.

| Family | Examples | Typical strengths | Typical weaknesses |
|---|---|---|---|
| Ferrous metals | steels, cast irons | strong, stiff, cheap | heavy, most of them rust |
| Non-ferrous metals | aluminium, copper, titanium | light or conducting, resist corrosion | often cost more |
| Polymers | polythene, nylon, rubber | light, easy to mould, insulating | not stiff, soften with heat |
| Ceramics and glasses | alumina, glass, concrete | hard, resist heat and chemicals | brittle |
| Timber and boards | oak, pine, plywood | light, renewable, easy to work | weak across the grain, absorbs water |
| Composites | GFRP and CFRP (glass- and carbon-fibre reinforced polymer) | very stiff or strong for their mass | cost, hard to repair and recycle |

:::def Ferrous and non-ferrous metals
A ferrous metal is one whose main element is iron, such as steel or cast iron. A non-ferrous metal is any other metal, such as aluminium, copper or titanium.
:::

:::def Alloy
A metal made by mixing a metal with one or more other elements, chosen to give better properties than the pure metal. Steel is an alloy of iron and carbon; brass is an alloy of copper and zinc.
:::

:::def Polymer
A material made of very long chain molecules, each built from many repeating small units.
:::

:::def Ceramic
A hard, inorganic, non-metallic solid, usually formed by heating. Glass is a ceramic-like solid with no regular crystal pattern.
:::

:::def Composite
A material made of two or more different materials that stay separate on a small scale, combined so that the whole is better than either alone.
:::

Before you can compare families you need a way to measure them. The main measurement is the tensile test.

## The tensile test

A test piece is gripped at both ends and pulled slowly until it breaks. The machine records the force \(F\) and the increase in length \(\Delta L\) between two marks on the narrow middle part. The distance between the marks at the start is the **gauge length** \(L_0\), and the original cross-sectional area is \(A_0\).

A force and an extension depend on the size of the piece. Divide them by the size and you get numbers that belong to the material alone:

:::formula Engineering stress and strain
\[\sigma = \frac{F}{A_0} \qquad\qquad \varepsilon = \frac{\Delta L}{L_0}\]
\(\sigma\) is the engineering stress (MPa, the same as \(\mathrm{N\,mm^{-2}}\)), \(F\) the force, \(A_0\) the original area, \(\varepsilon\) the engineering strain (no unit; often given as a percentage), \(\Delta L\) the extension and \(L_0\) the gauge length.
:::

The graph of \(\sigma\) against \(\varepsilon\) is the material's fingerprint. Here is mild steel, the everyday steel of beams and car bodies.

:::html
<figure class="fig small"><svg viewBox="0 0 340 270" role="img" aria-label="Mild steel stress against strain to 25 percent. A steep elastic rise to the yield stress of 275 megapascals, a short flat plateau, a rise to the tensile strength of 410 at 17 percent where necking starts, then a fall to fracture at 25 percent. A dashed true stress curve keeps rising above the solid curve."><path class="ax" d="M48 232L332 232"/><path class="ax" d="M48 232L48 22"/><path class="ln-m thin" d="M48 232L48 236"/><text class="ts" x="48" y="248" text-anchor="middle">0</text><path class="ln-m thin" d="M102 232L102 236"/><text class="ts" x="102" y="248" text-anchor="middle">5</text><path class="ln-m thin" d="M156 232L156 236"/><text class="ts" x="156" y="248" text-anchor="middle">10</text><path class="ln-m thin" d="M210 232L210 236"/><text class="ts" x="210" y="248" text-anchor="middle">15</text><path class="ln-m thin" d="M264 232L264 236"/><text class="ts" x="264" y="248" text-anchor="middle">20</text><path class="ln-m thin" d="M318 232L318 236"/><text class="ts" x="318" y="248" text-anchor="middle">25</text><path class="ln-m thin" d="M44 196L48 196"/><text class="ts" x="41" y="200" text-anchor="end">100</text><path class="ln-m thin" d="M44 160L48 160"/><text class="ts" x="41" y="164" text-anchor="end">200</text><path class="ln-m thin" d="M44 124L48 124"/><text class="ts" x="41" y="128" text-anchor="end">300</text><path class="ln-m thin" d="M44 88L48 88"/><text class="ts" x="41" y="92" text-anchor="end">400</text><path class="ln-m thin" d="M44 52L48 52"/><text class="ts" x="41" y="56" text-anchor="end">500</text><path class="c1 sw2" d="M48 232L49.4 133L64.2 133L102 113.5L142.5 98.2L183 88.5L223.5 84.5L247.1 85.6L270.8 91.8L297.8 105.5L318 120.4"/><path class="c2 sw2 dash" d="M64.2 131.5L98.5 109.7L135.2 89.9L176.5 72.7L217.8 61.6L231.6 59.3L253.2 48.4L296.4 23.9L318 12.4"/><circle class="fi" cx="49.4" cy="133" r="3.5"/><circle class="fi" cx="231.6" cy="84.4" r="3.5"/><circle class="fi" cx="318" cy="120.4" r="3.5"/><text class="tl" x="69.6" y="153">yield, 275</text><text class="tl" x="224.6" y="116.4" text-anchor="end">tensile</text><text class="tl" x="224.6" y="132.4" text-anchor="end">strength, 410</text><path class="ln-m thin dash" d="M231.6 81.4L231.6 232"/><text class="tl" x="139.8" y="188.8" text-anchor="middle">uniform stretch</text><text class="tl" x="275.9" y="188.8" text-anchor="middle">necking</text><text class="tl" x="320" y="140.4" text-anchor="end">fracture</text><text class="tl" x="220.8" y="37.6" text-anchor="end">true stress</text><text class="tl" x="8" y="14">stress / MPa</text><text class="tl" x="190" y="264" text-anchor="middle">strain / %</text></svg><figcaption>Mild steel. The solid curve divides the load by the original area; the dashed true stress divides by the area the test piece really has.</figcaption></figure>
:::

Read the curve from the left.

1. **The straight part.** Stress is proportional to strain (Hooke's law). Let go here and the piece returns to its first length. This is **elastic** behaviour. The straight part is so steep that on this scale it looks vertical.
2. **Yield.** At 275 MPa the steel suddenly gives. It stretches a little with no extra stress. From now on, part of the stretch is permanent: this is **plastic** behaviour.
3. **Hardening.** The stress must rise again to stretch it further, because the metal gets harder as it deforms.
4. **The tensile strength.** The highest point of the curve. Up to here the piece has stretched evenly. Now one short length starts to get thinner than the rest. This is **necking**.
5. **Fracture.** The neck thins until the piece breaks.

:::def Young modulus, \(E\)
The stiffness of a material: the ratio of stress to strain in the straight, elastic part of the curve, \(E = \sigma/\varepsilon\). Unit: GPa.
:::

:::def Yield stress, \(\sigma_y\)
The stress at which a material starts to deform permanently.
:::

:::def Tensile strength, \(\sigma_{ts}\)
The greatest engineering stress a material can carry in tension, the highest point of the stress–strain curve (also called the ultimate tensile strength, UTS).
:::

:::def Elongation
The permanent increase in gauge length of a broken test piece, as a percentage of the original gauge length. It measures ductility.
:::

### Why the curve falls after the peak

After necking starts, the curve goes **down**, yet the metal in the neck is not getting weaker. The engineering stress divides by the **original** area \(A_0\). The neck is much thinner than that. The force needed to keep stretching it falls, so \(F/A_0\) falls.

The **true stress** divides the force by the area the neck has at that moment. It keeps rising right up to fracture, as the dashed line shows. While the piece stretches evenly, its volume stays the same, so the true stress is \(\sigma(1 + \varepsilon)\). At the tensile strength of the steel above, that is \(410 \times (1 + 0.17) = 480\,\mathrm{MPa}\).

Designers nearly always use engineering stress, because they know the size of the part before it is loaded, not after.

### Four materials, four shapes

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Stress against strain from 0 to 60 percent. Mild steel rises almost vertically to 275 megapascals, climbs to 410 and breaks at 25 percent. Aluminium alloy reaches 310 and breaks at 10 percent. Grey cast iron reaches 250 and glass 33, both breaking below 1 percent. Nylon stays below 100 but stretches to 60 percent."><path class="ax" d="M48 224L332 224"/><path class="ax" d="M48 224L48 22"/><path class="ln-m thin" d="M48 224L48 228"/><text class="ts" x="48" y="240" text-anchor="middle">0</text><path class="ln-m thin" d="M94 224L94 228"/><text class="ts" x="94" y="240" text-anchor="middle">10</text><path class="ln-m thin" d="M140 224L140 228"/><text class="ts" x="140" y="240" text-anchor="middle">20</text><path class="ln-m thin" d="M186 224L186 228"/><text class="ts" x="186" y="240" text-anchor="middle">30</text><path class="ln-m thin" d="M232 224L232 228"/><text class="ts" x="232" y="240" text-anchor="middle">40</text><path class="ln-m thin" d="M278 224L278 228"/><text class="ts" x="278" y="240" text-anchor="middle">50</text><path class="ln-m thin" d="M324 224L324 228"/><text class="ts" x="324" y="240" text-anchor="middle">60</text><path class="ln-m thin" d="M44 182L48 182"/><text class="ts" x="41" y="186" text-anchor="end">100</text><path class="ln-m thin" d="M44 140L48 140"/><text class="ts" x="41" y="144" text-anchor="end">200</text><path class="ln-m thin" d="M44 98L48 98"/><text class="ts" x="41" y="102" text-anchor="end">300</text><path class="ln-m thin" d="M44 56L48 56"/><text class="ts" x="41" y="60" text-anchor="end">400</text><path class="c1 sw2" d="M48 224L48.6 108.5L54.9 108.5L79.6 76L106.9 55.9L127.1 51.8L135.7 54.6L147.2 65.5L163 93.8"/><path class="ln thin" d="M160 90.8l6 6M160 96.8l6 -6"/><path class="c2 sw2" d="M48 224L49.1 150.5L50.3 116.8L83.7 94L89.4 96.4L94 104.3"/><path class="ln thin" d="M91 101.3l6 6M91 107.3l6 -6"/><path class="c3 sw2" d="M48 224L48.4 183L49.4 143L50.8 119"/><path class="ln thin" d="M47.8 116l6 6M47.8 122l6 -6"/><path class="c4 sw2" d="M48 224L48.2 210.1"/><path class="ln thin" d="M45.2 207.1l6 6M45.2 213.1l6 -6"/><path class="ln sw2" d="M48 224L54.9 209.4L58.4 204.7L61.8 201.6L66.4 199.3L75.6 199L117 201.2L158.4 200.8L199.8 200.5L241.2 199.4L282.6 194.6L324 186.2"/><path class="ln thin" d="M321 183.2l6 6M321 189.2l6 -6"/><text class="tl" x="126.2" y="43.8" text-anchor="middle">mild steel</text><text class="tl" x="96.3" y="122.3">aluminium alloy</text><text class="tl" x="65" y="163.2">cast iron</text><path class="ln-m thin" d="M62 159.2L50.8 129.5"/><text class="tl" x="80.2" y="217.5">glass</text><path class="ln-m thin" d="M74.2 213L48.5 213.5"/><text class="tl" x="264.2" y="182.5" text-anchor="middle">nylon</text><text class="tl" x="8" y="14">stress / MPa</text><text class="tl" x="190" y="256" text-anchor="middle">strain / %</text></svg><figcaption>Five engineering stress–strain curves to one scale (typical shapes). Cast iron and glass break at strains too small to see.</figcaption></figure>
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Stress against strain from 0 to 1 percent. Steel has the steepest straight line, then yields flat at 275 megapascals. Cast iron curves gently and breaks at 0.6 percent. Aluminium alloy is less steep, then bends over above 260. Glass is a short straight line ending at 33 megapascals. Nylon is a low, shallow line."><path class="ax" d="M48 224L332 224"/><path class="ax" d="M48 224L48 22"/><path class="ln-m thin" d="M48 224L48 228"/><text class="ts" x="48" y="240" text-anchor="middle">0</text><path class="ln-m thin" d="M102 224L102 228"/><text class="ts" x="102" y="240" text-anchor="middle">0.2</text><path class="ln-m thin" d="M156 224L156 228"/><text class="ts" x="156" y="240" text-anchor="middle">0.4</text><path class="ln-m thin" d="M210 224L210 228"/><text class="ts" x="210" y="240" text-anchor="middle">0.6</text><path class="ln-m thin" d="M264 224L264 228"/><text class="ts" x="264" y="240" text-anchor="middle">0.8</text><path class="ln-m thin" d="M318 224L318 228"/><text class="ts" x="318" y="240" text-anchor="middle">1</text><path class="ln-m thin" d="M44 164L48 164"/><text class="ts" x="41" y="168" text-anchor="end">100</text><path class="ln-m thin" d="M44 104L48 104"/><text class="ts" x="41" y="108" text-anchor="end">200</text><path class="ln-m thin" d="M44 44L48 44"/><text class="ts" x="41" y="48" text-anchor="end">300</text><path class="c1 sw2" d="M48 224L58.1 176.8L68.2 129.5L78.4 82.2L83.4 59L125.6 59L166.1 59L206.6 59L247.1 59L287.6 59L318 59"/><path class="c2 sw2" d="M48 224L71.6 187.3L95.2 150.5L118.9 113.8L132.4 94.5L139.1 87.5L149.2 80.8L183 70.9L223.5 65.6L264 62.4L304.5 60L318 59.4"/><path class="c3 sw2" d="M48 224L64.2 185.5L82.4 152.5L110.8 122.4L145.2 100.3L183.7 83.2L210 74"/><path class="ln thin" d="M207 71l6 6M207 77l6 -6"/><path class="c4 sw2" d="M48 224L60.7 204.2"/><path class="ln thin" d="M57.7 201.2l6 6M57.7 207.2l6 -6"/><path class="ln sw2" d="M48 224L88.5 221.4L129 219L169.5 216.7L210 214.4L250.5 212.3L291 210.3L318 209"/><text class="tl" x="107.4" y="48" text-anchor="middle">steel</text><text class="tl" x="215.4" y="84.8">cast iron</text><text class="tl" x="258.6" y="38" text-anchor="middle">aluminium</text><text class="tl" x="77.7" y="204.2">glass</text><text class="tl" x="258.6" y="202.8" text-anchor="middle">nylon</text><text class="tl" x="8" y="14">stress / MPa</text><text class="tl" x="190" y="256" text-anchor="middle">strain / %</text></svg><figcaption>The first 1% of strain. Only here can you see the slopes: steel is the stiffest, nylon by far the least stiff.</figcaption></figure>
:::

Put the two graphs together and each material tells its story.

- **Mild steel** has a clear yield point and a long plastic part. It warns you before it breaks.
- **Aluminium alloy** bends over smoothly, with no sharp yield point. You need a rule to say where yield begins.
- **Grey cast iron and glass** break with almost no plastic stretch. They are **brittle**.
- **Nylon** is not stiff, yields, then draws out a very long way as its chains line up. This is called **cold drawing**, and you can see it by slowly stretching a strip cut from a polythene bag.

### The 0.2% proof stress

When there is no sharp yield point, engineers agree on a stress that leaves a small, fixed permanent strain: 0.2%.

:::def 0.2% proof stress
The stress that leaves a permanent strain of 0.2% when the load is removed. It is used in place of the yield stress for materials with no clear yield point.
:::

:::steps
1. Mark the strain 0.002 (0.2%) on the strain axis, or the extension \(0.002 \times L_0\) on an extension axis.
2. From that mark, draw a line parallel to the straight elastic part.
3. Read the stress where the line meets the curve.
:::

:::eg A test piece of an aluminium alloy, sold as 6082-T6, has a diameter of 10.0 mm and a gauge length of 50.0 mm. The table gives the load and the extension. The greatest load reached was 25.9 kN, and after fracture the two halves, fitted together, measured 55.8 mm between the marks. Find (a) the Young modulus, (b) the 0.2% proof stress, (c) the tensile strength, (d) the percentage elongation.

| load / kN | 0 | 5.5 | 11.0 | 16.5 | 20.0 | 22.0 | 23.5 |
|---|---|---|---|---|---|---|---|
| extension / mm | 0 | 0.050 | 0.100 | 0.150 | 0.188 | 0.300 | 0.700 |

**Area.** \(A_0 = \dfrac{\pi \times 10.0^2}{4} = 78.54\,\mathrm{mm^2}\) [B1]

**(a)** The first four points lie on a straight line. At 16.5 kN:
\[E = \frac{F/A_0}{\Delta L/L_0} = \frac{16\,500 / 78.54}{0.150/50.0} = \frac{210.1}{0.00300}\] [M1]
\(E = 70\,000\,\mathrm{MPa} = 70.0\,\mathrm{GPa}\) [A1]

**(b)** 0.2% of 50.0 mm is 0.10 mm. The straight part rises 16.5 kN in 0.150 mm, which is 110 kN per mm. A line with that slope from 0.10 mm reaches 22.0 kN at 0.300 mm, where it meets the curve [M1].
\(\sigma_{0.2} = \dfrac{22\,000}{78.54} = 280\,\mathrm{MPa}\) [A1]

**(c)** \(\sigma_{ts} = \dfrac{25\,900}{78.54} = 330\,\mathrm{MPa}\) [B1]

**(d)** Elongation \(= \dfrac{55.8 - 50.0}{50.0} \times 100 = 11.6\%\) [B1]

**Check.** For 6082-T6 the minimum proof stress is 260 MPa and the minimum tensile strength 310 MPa. This sample beats both, so it passes. The modulus is the usual value for aluminium.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Load against extension for the aluminium test piece: a straight line from zero to 16.5 kilonewtons at 0.15 millimetres, then the curve bends. A dashed line parallel to the straight part starts at 0.10 millimetres and meets the curve at 0.30 millimetres and 22.0 kilonewtons."><path class="ax" d="M48 224L332 224"/><path class="ax" d="M48 224L48 22"/><path class="ln-m thin" d="M48 224L48 228"/><text class="ts" x="48" y="240" text-anchor="middle">0.0</text><path class="ln-m thin" d="M118 224L118 228"/><text class="ts" x="118" y="240" text-anchor="middle">0.2</text><path class="ln-m thin" d="M188 224L188 228"/><text class="ts" x="188" y="240" text-anchor="middle">0.4</text><path class="ln-m thin" d="M258 224L258 228"/><text class="ts" x="258" y="240" text-anchor="middle">0.6</text><path class="ln-m thin" d="M328 224L328 228"/><text class="ts" x="328" y="240" text-anchor="middle">0.8</text><path class="ln-m thin" d="M44 186L48 186"/><text class="ts" x="41" y="190" text-anchor="end">5</text><path class="ln-m thin" d="M44 148L48 148"/><text class="ts" x="41" y="152" text-anchor="end">10</text><path class="ln-m thin" d="M44 110L48 110"/><text class="ts" x="41" y="114" text-anchor="end">15</text><path class="ln-m thin" d="M44 72L48 72"/><text class="ts" x="41" y="76" text-anchor="end">20</text><path class="ln-m thin" d="M44 34L48 34"/><text class="ts" x="41" y="38" text-anchor="end">25</text><path class="c1 sw2" d="M48 224L100.5 98.6L107.5 83.4L113.8 72L123.2 63.6L135.5 59.1L153 56.8Q216 50 293 45.4"/><circle class="fi" cx="48" cy="224" r="3"/><circle class="fi" cx="65.5" cy="182.2" r="3"/><circle class="fi" cx="83" cy="140.4" r="3"/><circle class="fi" cx="100.5" cy="98.6" r="3"/><circle class="fi" cx="113.8" cy="72" r="3"/><circle class="fi" cx="153" cy="56.8" r="3"/><circle class="fi" cx="293" cy="45.4" r="3"/><path class="c2 dash" d="M83 224L163.5 31.7"/><path class="ln-m thin dash" d="M48 56.8L153 56.8"/><text class="tl" x="161" y="76.8">proof point</text><text class="tl" x="105" y="216">0.10 mm offset</text><text class="tl" x="8" y="14">load / kN</text><text class="tl" x="190" y="256" text-anchor="middle">extension / mm</text></svg><figcaption>Finding the 0.2% proof stress: a line parallel to the elastic part starts at an extension of 0.10 mm, which is 0.2% of 50 mm, and meets the curve at 22.0 kN.</figcaption></figure>
:::

### Energy under the curve: resilience and toughness

Stretching a material takes work. For each cubic metre, the work done equals the **area under the stress–strain curve**. Check the units: \(\mathrm{MPa} \times\) strain \(= \mathrm{MN\,m^{-2}} = \mathrm{MJ\,m^{-3}}\).

:::def Resilience
The energy per unit volume a material can absorb elastically and give back when unloaded. The greatest value, the modulus of resilience, is the area under the elastic part up to yield: \(U_r = \sigma_y^2 / (2E)\).
:::

:::def Toughness
The ability of a material to absorb energy before it breaks. In a tensile test it is measured by the area under the whole stress–strain curve.
:::

:::proof Why \(U_r = \sigma_y^2/(2E)\)
The elastic part is a straight line from the origin to the point where the stress is \(\sigma_y\).

The strain there is \(\varepsilon_y = \sigma_y / E\), because \(E = \sigma/\varepsilon\).

The area under a straight line from the origin is a triangle: \(\tfrac12 \times\) base \(\times\) height.

So \(U_r = \tfrac12 \times \varepsilon_y \times \sigma_y = \dfrac{\sigma_y^2}{2E}\).
:::

For mild steel, a rough estimate of the whole area is the average stress in the plastic part times the fracture strain: \(\tfrac12(275 + 410) \times 0.25 = 85.6\,\mathrm{MJ\,m^{-3}}\). For soda-lime glass, which stays straight up to 33 MPa with \(E = 70\,\mathrm{GPa}\), the whole area is \(33^2/(2 \times 70\,000) = 0.0078\,\mathrm{MJ\,m^{-3}}\). The steel absorbs about ten thousand times more energy before it breaks. This is why a car body crumples and a window shatters.

:::eg A catch mechanism needs a spring that stores 20 J and springs back with no permanent set. Compare mild steel (\(\sigma_y = 275\,\mathrm{MPa}\)) with a heat-treated spring steel whose data sheet gives \(\sigma_y = 1200\,\mathrm{MPa}\). Both have \(E = 210\,\mathrm{GPa}\) and density \(7850\,\mathrm{kg\,m^{-3}}\). Find the least volume and mass of each, and choose.
**Mild steel.** \(U_r = \dfrac{275^2}{2 \times 210\,000} = 0.180\,\mathrm{MJ\,m^{-3}}\) [M1] [A1]

**Spring steel.** \(U_r = \dfrac{1200^2}{2 \times 210\,000} = 3.43\,\mathrm{MJ\,m^{-3}}\) [A1]

**Volume** = energy ÷ \(U_r\). Mild steel: \(20 / (0.180 \times 10^6) = 1.11 \times 10^{-4}\,\mathrm{m^3}\). Spring steel: \(20/(3.43 \times 10^6) = 5.83 \times 10^{-6}\,\mathrm{m^3}\) [M1]

**Mass** = density × volume: 0.872 kg for mild steel, 0.0458 kg for spring steel [A1]

**Decision.** Use the spring steel: the same energy in one nineteenth of the mass. Stiffness is the same for both, so it is the higher **yield stress** that makes a good spring. [B1]

**Check.** These are ideal figures with every part of the metal at the yield stress. A real spring is stressed unevenly and needs a safety factor, so it will be bigger than this.
:::

The widget below pulls a test piece for you. Choose a material, drag the slider to stretch the sample and watch the drawing of the specimen neck. Press **Unload** part of the way up the steel curve. Then switch to **Elastic part**, and compare two materials.

:::html
<div class="widget" data-w="eng-stressstrain" data-material="steel" data-compare="1"></div>
:::

You should have seen that unloading follows a straight line parallel to the elastic part, leaving a permanent strain behind. Loading again follows the same line back up, so a once-stretched part has a higher yield stress than before. That is work hardening, explained below. The elastic zoom shows aluminium about one third as steep as steel.

You can also stretch and unload a wire of rubber in this one. Stretch it a long way, release it, and see that it comes back.

:::html
<div class="widget" data-w="phys-stretch" data-material="rubber" data-l="2.0" data-d="0.50"></div>
:::

## The words for mechanical properties

Everyday speech mixes up "strong", "stiff", "hard" and "tough". Engineers do not.

| Property | The question it answers | Measured by |
|---|---|---|
| Stiffness | How little does it deflect under a load? | Young modulus \(E\) |
| Strength | How much stress can it carry before yield or fracture? | \(\sigma_y\), \(\sigma_{ts}\) |
| Ductility | How far can it stretch plastically before breaking? | elongation |
| Malleability | Can it be hammered or rolled into sheet without cracking? | bending and forming tests |
| Toughness | How much energy does it take to break it? | impact test (a swinging hammer breaks a sample), area under the curve |
| Hardness | How well does its surface resist dents and scratches? | indentation test |
| Resilience | How much energy can it store and return? | \(\sigma_y^2/(2E)\) |
| Machinability | How easily can it be cut to shape? | cutting tests: tool wear and surface finish |
| Durability | How well does it last in service? | long-term exposure and wear tests |

:::def Stiffness
Resistance to elastic deformation. A stiff material deflects little under a given stress.
:::

:::def Strength
The stress a material can carry before it yields (yield strength) or breaks (tensile or compressive strength).
:::

:::def Ductility and malleability
Ductility is the ability to deform plastically in tension, for example to be drawn into wire. Malleability is the ability to deform plastically in compression, for example to be rolled or hammered into sheet.
:::

:::def Hardness
Resistance of a surface to being indented, scratched or worn.
:::

:::def Machinability
How easily a material can be cut into shape with a good surface finish and little wear of the tool. Aluminium alloys machine easily; stainless steel and titanium are harder to machine.
:::

:::def Durability
The ability of a material or product to keep working over a long life, resisting wear, weather, corrosion and repeated use.
:::

:::warn Strong is not stiff, and hard is not tough
Every steel, weak or very strong, has almost the same Young modulus, about 200 to 210 GPa. A stronger steel does not bend less; it only bends further before it stays bent. Likewise a file is very hard but not tough: drop it on concrete and it can snap.
:::

:::analogy
A rubber band, a biscuit and a paper clip. The rubber band is not stiff but returns every time. The biscuit is stiff-ish but breaks with no warning: brittle. The paper clip bends and stays bent: it yields, so it is ductile.
:::

### Hardness tests

A hardness test presses a small, very hard tip into the surface and measures the mark. It is quick, cheap and nearly harmless to the part.

- **Brinell:** a hard ball is pressed in; the diameter of the dent is measured.
- **Vickers:** a diamond pyramid is pressed in; the diagonals of the square dent are measured.
- **Rockwell:** a cone or ball is pressed in, and the machine reads the **depth** of the dent directly.

For steels, hardness rises with tensile strength, so a hardness test is often used to check that heat treatment has worked.

:::eg A steel tie rod is 1.00 m long and 16.0 mm in diameter and carries 30.0 kN. It must not yield, with a safety factor of 1.5 on the yield stress, and it must not stretch more than 0.80 mm. Is S275 steel (\(E = 210\,\mathrm{GPa}\), \(\sigma_y = 275\,\mathrm{MPa}\)) suitable? Is aluminium 6082-T6 (\(E = 70\,\mathrm{GPa}\), \(\sigma_y = 260\,\mathrm{MPa}\))?
**Stress.** \(A = \dfrac{\pi \times 16.0^2}{4} = 201.1\,\mathrm{mm^2}\), so \(\sigma = 30\,000/201.1 = 149\,\mathrm{MPa}\) [M1] [A1]

**Strength.** Allowable stresses are \(275/1.5 = 183\,\mathrm{MPa}\) and \(260/1.5 = 173\,\mathrm{MPa}\). Both exceed 149 MPa. [B1]

**Stiffness.** Extension \(= \dfrac{\sigma L}{E}\). Steel: \(149.2 \times 1000/210\,000 = 0.711\,\mathrm{mm}\). Aluminium: \(149.2 \times 1000/70\,000 = 2.13\,\mathrm{mm}\) [M1] [A1]

**Decision.** Choose the steel. The aluminium rod is strong enough but stretches almost three times as far, and it fails the 0.80 mm limit. [B1]

**Check.** To meet 0.80 mm, the aluminium rod would need \(A = \dfrac{30\,000 \times 1000}{70\,000 \times 0.80} = 536\,\mathrm{mm^2}\), a diameter of about 26 mm, and it would weigh 1.45 kg against 1.58 kg for the steel rod. Aluminium saves little when stiffness decides. The next chapter shows why.
:::

## Why metals behave as they do

### Grains and dislocations

A metal is crystalline: its atoms sit in a regular, repeating pattern, the **lattice**. The metallic bond is strong and not directional, so it holds layers of atoms firmly, but lets them slide past each other without breaking the bond for good.

A real piece of metal is not one crystal. As it cools from liquid, many crystals start growing at once and meet each other. Each is a **grain**, and the surfaces where they meet are **grain boundaries**. Grains are often a small fraction of a millimetre across; you can see them after polishing and etching the surface.

:::def Grain
A single crystal region inside a metal, in which the atom layers have one orientation.
:::

If layers of atoms slid past each other all at once, every bond across the plane would have to break together, and metals would be many times stronger than they are. In fact they slide one row at a time, because of faults in the lattice.

:::def Dislocation
A line fault in a crystal, such as an extra half-plane of atoms, whose movement under stress lets layers of atoms slip past each other.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 330" role="img" aria-label="Top: irregular grains separated by grain boundaries. Middle: rows of atoms with one extra half column above the slip plane, the dislocation. Bottom: a carpet with a ruck that is pushed along the floor."><text class="tl tb" x="165" y="16" text-anchor="middle">grains</text><path class="fm s-ink sw1" d="M55 30H275V110H55Z"/><path class="ln thin" d="M55 62L92 55L112 30M92 55L118 82L96 110M118 82L165 76L172 30M165 76L196 98L188 110M196 98L232 72L222 30M232 72L275 80"/><text class="ts" x="72" y="46" text-anchor="middle">A</text><text class="ts" x="140" y="56" text-anchor="middle">B</text><text class="ts" x="197" y="62" text-anchor="middle">C</text><text class="ts" x="254" y="52" text-anchor="middle">D</text><text class="tl tb" x="165" y="134" text-anchor="middle">a dislocation in the lattice</text><circle class="f1 s-ink sw1" cx="95" cy="150" r="6"/><circle class="f1 s-ink sw1" cx="118" cy="150" r="6"/><circle class="f1 s-ink sw1" cx="141" cy="150" r="6"/><circle class="f1 s-ink sw1" cx="165" cy="150" r="6"/><circle class="f1 s-ink sw1" cx="189" cy="150" r="6"/><circle class="f1 s-ink sw1" cx="212" cy="150" r="6"/><circle class="f1 s-ink sw1" cx="235" cy="150" r="6"/><circle class="f1 s-ink sw1" cx="95" cy="170" r="6"/><circle class="f1 s-ink sw1" cx="118" cy="170" r="6"/><circle class="f1 s-ink sw1" cx="141" cy="170" r="6"/><circle class="f1 s-ink sw1" cx="165" cy="170" r="6"/><circle class="f1 s-ink sw1" cx="189" cy="170" r="6"/><circle class="f1 s-ink sw1" cx="212" cy="170" r="6"/><circle class="f1 s-ink sw1" cx="235" cy="170" r="6"/><circle class="f1 s-ink sw1" cx="98" cy="196" r="6"/><circle class="f1 s-ink sw1" cx="125" cy="196" r="6"/><circle class="f1 s-ink sw1" cx="152" cy="196" r="6"/><circle class="f1 s-ink sw1" cx="178" cy="196" r="6"/><circle class="f1 s-ink sw1" cx="205" cy="196" r="6"/><circle class="f1 s-ink sw1" cx="232" cy="196" r="6"/><circle class="f1 s-ink sw1" cx="98" cy="216" r="6"/><circle class="f1 s-ink sw1" cx="125" cy="216" r="6"/><circle class="f1 s-ink sw1" cx="152" cy="216" r="6"/><circle class="f1 s-ink sw1" cx="178" cy="216" r="6"/><circle class="f1 s-ink sw1" cx="205" cy="216" r="6"/><circle class="f1 s-ink sw1" cx="232" cy="216" r="6"/><path class="ln-m thin dash" d="M80 183L250 183"/><path class="c1 sw2" d="M262 160L292 160" marker-end="url(#ahs)"/><path class="c1 sw2" d="M68 206L38 206" marker-end="url(#ahs)"/><text class="tl" x="277" y="146" text-anchor="middle">shear</text><text class="tl" x="52" y="230" text-anchor="middle">shear</text><text class="ts" x="165" y="254" text-anchor="middle">extra half-column above the slip plane</text><path class="ln sw2" d="M40 300H120Q138 300 146 284Q154 268 162 284Q170 300 188 300H290"/><path class="ln-m thin" d="M34 305L296 305"/><path class="c1 sw2" d="M178 278L222 278" marker-end="url(#ahs)"/><text class="tl" x="228" y="282">ruck moves</text><text class="ts" x="165" y="324" text-anchor="middle">the carpet analogy</text></svg><figcaption>Top: a metal is made of many grains. Bottom: an extra half-column of atoms is a dislocation. Under shear it moves one atom spacing at a time, like a ruck crossing a carpet.</figcaption></figure>
:::

:::analogy
Try to drag a large carpet across a floor by pulling one end: it is very hard. Now make a ruck at one end and push the ruck along. The carpet moves a little each time the ruck crosses it, with far less effort. A dislocation is that ruck.
:::

This explains two things. Metals are **ductile** because dislocations move easily and in huge numbers. And a metal can be made **stronger** by anything that gets in the way of dislocations. Every strengthening method below does exactly that.

## Strengthening metals

| Method | What is done | How it stops dislocations | Cost to other properties |
|---|---|---|---|
| Alloying | add other elements | odd-sized atoms distort the lattice | often less conducting |
| Work hardening | deform cold: roll, draw, bend | dislocations multiply and tangle | less ductile |
| Smaller grains | control cooling and rolling | boundaries block movement | little or none |
| Quenching | cool steel very fast from red heat | carbon is trapped, distorting the lattice | hard but brittle |
| Precipitation | heat, quench, then age | tiny hard particles pin dislocations | less ductile |

:::def Work hardening
The increase in strength and hardness of a metal when it is deformed plastically below its recrystallisation temperature (the temperature at which new, unstrained grains grow in the metal). This is called cold working.
:::

:::def Annealing
Heating a metal, holding it, then cooling it slowly, to make it softer and more ductile. New, strain-free grains form, which removes the effects of work hardening.
:::

:::def Quenching and tempering
Quenching is rapid cooling, usually in water or oil, of a steel heated to red heat; it makes the steel very hard and brittle. Tempering is reheating the quenched steel to a moderate temperature and cooling it, which gives back some toughness while keeping much of the hardness.
:::

**Precipitation hardening** is how the strong aluminium alloys are made. The alloy is heated until the added elements dissolve, quenched to trap them, then **aged** (held warm) so that tiny particles form throughout the grains. The "T6" in 6082-T6 means exactly this: solution heat treated and then artificially aged.

One warning follows. Welding or overheating a work-hardened or precipitation-hardened part can undo the treatment and leave a soft zone beside the weld.

### Carbon in steel

The amount of carbon changes steel more than anything else. The boundaries below are typical values.

| Steel | Carbon | Behaviour | Typical uses |
|---|---|---|---|
| Low carbon (mild) | under about 0.25% | soft, tough, easy to weld and form | car panels, beams, pipes, nails |
| Medium carbon | about 0.25 to 0.6% | stronger, harder, can be quenched and tempered | gears, axles, crankshafts, rails |
| High carbon | about 0.6 to 1.5% | very hard after heat treatment, less ductile | cutting tools, files, springs, wire |
| Cast iron | above about 2% | brittle in tension, easy to cast, damps vibration | engine blocks, machine beds, drain covers |

:::eg Choose a treatment for each part and give a reason: (a) a flat spring cut from high-carbon steel strip, (b) a gear in medium-carbon steel whose teeth must resist wear, (c) a car body panel pressed from mild steel sheet that has become hard after rolling.
**(a)** Quench and temper [B1]. Quenching raises the yield stress; tempering removes the brittleness, so the spring can flex without snapping [B1].

**(b)** Quench and temper, or harden only the surface of the teeth [B1], so the teeth are hard against wear while the core stays tough against shock loads [B1].

**(c)** Anneal [B1], to remove the work hardening so that the sheet can stretch into shape without cracking [B1].

**Check.** Each choice names the property needed first (yield stress, hardness, ductility) and then the treatment that gives it.
:::

### The metals you will meet

**Ferrous.** Mild steel is cheap, stiff and weldable, and is the default for frames and structures. It rusts unless protected. Tool steels add elements such as chromium and tungsten to stay hard when hot. **Stainless steel** contains at least about 10.5% chromium, which resists rusting; it is used for sinks, cutlery and food plant. Cast iron is cheap to cast into complicated shapes, but weak in tension.

**Non-ferrous.** Aluminium alloys have about one third of the density of steel and one third of the stiffness; they resist corrosion and are used in aircraft, ladders and drinks cans. Copper conducts heat and electricity very well, so it is used in wires and heat exchangers. Brass (copper and zinc) is used in taps and fittings; bronze (copper and tin) in bearings and bells. Titanium alloys are strong, light and corrosion resistant, but expensive: aircraft parts and hip implants. Zinc coats steel. Tin and its alloys are used in solder.

## Polymers

A polymer molecule is a very long chain, often thousands of units long, as in [Polymerisation](#chem.org.polymers). Atoms along a chain are joined by strong covalent bonds. Between one chain and the next the forces are much weaker, unless the chains are **cross-linked**. That one difference sorts polymers into three groups.

:::html
<figure class="fig small"><svg viewBox="0 0 330 348" role="img" aria-label="Three panels of long polymer chains. Thermosoftening: separate wavy chains with no links. Thermosetting: chains joined by many short cross-links. Elastomer: coiled chains joined by a few cross-links."><text class="tl tb" x="165" y="16" text-anchor="middle">thermosoftening</text><path class="ln sw2" d="M45 36Q65 54 85 36Q105 18 125 36Q145 54 165 36Q185 18 205 36Q225 54 245 36Q265 18 285 36"/><path class="ln sw2" d="M45 58Q65 40 85 58Q105 76 125 58Q145 40 165 58Q185 76 205 58Q225 40 245 58Q265 76 285 58"/><path class="ln sw2" d="M45 80Q65 98 85 80Q105 62 125 80Q145 98 165 80Q185 62 205 80Q225 98 245 80Q265 62 285 80"/><text class="ts" x="165" y="108" text-anchor="middle">no cross-links</text><text class="tl tb" x="165" y="130" text-anchor="middle">thermosetting</text><path class="ln sw2" d="M45 150Q60 158 75 150Q90 142 105 150Q120 158 135 150Q150 142 165 150Q180 158 195 150Q210 142 225 150Q240 158 255 150Q270 142 285 150"/><path class="ln sw2" d="M45 172Q60 180 75 172Q90 164 105 172Q120 180 135 172Q150 164 165 172Q180 180 195 172Q210 164 225 172Q240 180 255 172Q270 164 285 172"/><path class="ln sw2" d="M45 194Q60 202 75 194Q90 186 105 194Q120 202 135 194Q150 186 165 194Q180 202 195 194Q210 186 225 194Q240 202 255 194Q270 186 285 194"/><path class="c1 sw2" d="M60 154V176M120 154V176M180 154V176M240 154V176M90 168V190M150 168V190M210 168V190M270 168V190"/><text class="ts" x="165" y="220" text-anchor="middle">many cross-links</text><text class="tl tb" x="165" y="244" text-anchor="middle">elastomer</text><path class="ln sw2" d="M45 266Q57 288 69 266Q81 244 93 266Q105 288 117 266Q129 244 141 266Q153 288 165 266Q177 244 189 266Q201 288 213 266Q225 244 237 266Q249 288 261 266Q273 244 285 266"/><path class="ln sw2" d="M45 290Q57 268 69 290Q81 312 93 290Q105 268 117 290Q129 312 141 290Q153 268 165 290Q177 312 189 290Q201 268 213 290Q225 312 237 290Q249 268 261 290Q273 312 285 290"/><path class="ln sw2" d="M45 314Q57 336 69 314Q81 292 93 314Q105 336 117 314Q129 292 141 314Q153 336 165 314Q177 292 189 314Q201 336 213 314Q225 292 237 314Q249 336 261 314Q273 292 285 314"/><path class="c1 sw2" d="M93 266V290M237 290V314"/><text class="ts" x="165" y="342" text-anchor="middle">a few cross-links, coiled chains</text></svg><figcaption>Cross-links decide the behaviour. No links: the chains slide when hot. Many links: they cannot. A few links on coiled chains: the material stretches and springs back.</figcaption></figure>
:::

:::def Thermosoftening polymer (thermoplastic)
A polymer with no permanent cross-links between its chains, so it softens when heated and hardens again on cooling, and can be reshaped many times.
:::

:::def Thermosetting polymer (thermoset)
A polymer whose chains are joined by many strong cross-links formed during moulding or curing (the chemical reaction that sets it hard). It does not soften on reheating; heated strongly enough, it chars.
:::

:::def Elastomer
A polymer with long coiled chains and a few cross-links, which can stretch to many times its length and return to its original shape.
:::

| Polymer | Type | Why it is chosen | Typical uses |
|---|---|---|---|
| Polyethylene (HDPE) | thermosoftening | cheap, tough, waterproof | milk bottles, pipes, crates |
| Polypropylene | thermosoftening | survives repeated bending | hinged lids, car parts, food tubs |
| ABS | thermosoftening | tough, good finish | device cases, toy bricks |
| Nylon | thermosoftening | strong, low friction, wears well | gears, bearings, ropes |
| Polycarbonate | thermosoftening | clear and very tough | safety visors, lamp lenses |
| Epoxy resin | thermosetting | strong adhesive, holds fibres | glues, composite matrix (the material that holds the fibres), circuit boards |
| Urea-formaldehyde | thermosetting | hard, insulating, stays solid when hot | plugs, sockets |
| HIPS (high-impact polystyrene) | thermosoftening | tough for polystyrene, easy to vacuum form | fridge liners, signs, casings |
| Polyester resin | thermosetting | cheap, cures at room temperature | glass-fibre boat hulls and panels |
| Polyimide | does not melt | stays stable at soldering temperatures | flexible circuits, as in a camera |
| Natural and silicone rubber | elastomer | large elastic stretch | tyres, seals, gaskets |

A thermoplastic also has a **glass transition temperature**. Well below it, an amorphous polymer (one whose chains are tangled with no regular pattern) is hard and glassy; above it, the chains can move and the material turns leathery and soft. So the same plastic can be brittle in a freezer and floppy in a hot car. Polymers also **creep**: under a steady load they keep stretching slowly, even at room temperature. You will meet creep in [Why things break](#eng.failure).

:::tip Recycling follows structure
Thermoplastics can be melted and moulded again, though each cycle may shorten the chains. Thermosets cannot be remelted, so they are usually ground up as filler or thrown away. A design that uses one polymer, not a glued mixture, is much easier to recycle.
:::

## Ceramics and glasses

Ceramics are held together by strong ionic and covalent bonds. These bonds are directional, so dislocations can hardly move. That makes ceramics **hard, stiff, heat resistant and brittle**. They cannot yield to relieve the high stress at the tip of a small crack, so a crack grows and the part snaps.

- **Alumina** (aluminium oxide): spark plug insulators, cutting tool tips, wear plates.
- **Soda-lime glass:** windows and bottles.
- **Concrete:** cement, sand, stone and water, the most used building material. It carries about 40 MPa in compression but only about 3 MPa in tension. So builders put **steel bars** in the parts that are stretched: reinforced concrete.

Brittle materials are much stronger in compression than in tension, because compression closes cracks instead of opening them. **Toughened glass** uses this: it is cooled so that its surfaces are left squeezed in compression. A crack cannot grow until the load first overcomes that squeeze.

## Timber and boards

Wood is a natural composite of cellulose fibres in a matrix of lignin. It grows in layers, so its properties depend on direction: it is **anisotropic**. Along the grain it is stiff (about 12 GPa) and fairly strong; across the grain it splits easily.

- **Softwoods** come from conifers, such as pine; **hardwoods** come from broad-leaved trees, such as oak. The names describe the tree, not the hardness: balsa is a hardwood.
- **Plywood** glues thin layers with their grain at right angles, so it is strong in two directions and does not split.
- **MDF** and **chipboard** bond wood fibres or chips with resin: flat, cheap and equal in all directions across the sheet, but weaker than plywood and damaged by water.

## Composites

A composite joins two materials so that each covers the other's weakness. Usually stiff, strong **fibres** sit in a softer, tougher **matrix**. The fibres carry most of the load. The matrix holds them in place, passes load between them, protects them and stops a crack running from one fibre to the next.

- **GFRP** (glass-fibre reinforced polymer): boat hulls, pipes, ladders.
- **CFRP** (carbon-fibre reinforced polymer): aircraft wings, racing bicycles, tennis rackets.
- **Reinforced concrete:** steel bars in concrete.

:::html
<figure class="fig small"><svg viewBox="0 0 330 286" role="img" aria-label="Two blocks of fibre composite with fibres running left to right. Top: pulled from the left and right ends, along the fibres, equal strain. Bottom: pulled from top and bottom, across the fibres, the matrix stretches."><text class="tl tb" x="165" y="16" text-anchor="middle">along the fibres: stiff</text><rect class="f1 s-ink sw1" x="75" y="28" width="180" height="70"/><path class="c1 sw3" d="M75 40H255M75 56H255M75 72H255M75 88H255"/><path class="c2 sw2" d="M72 63L30 63" marker-end="url(#ahs)"/><path class="c2 sw2" d="M258 63L300 63" marker-end="url(#ahs)"/><text class="tl" x="36" y="54" text-anchor="middle">F</text><text class="tl" x="294" y="54" text-anchor="middle">F</text><text class="ts" x="165" y="120" text-anchor="middle">fibres (thick lines) in a matrix</text><text class="tl tb" x="165" y="144" text-anchor="middle">across the fibres: much less stiff</text><rect class="f1 s-ink sw1" x="75" y="188" width="180" height="70"/><path class="c1 sw3" d="M75 200H255M75 216H255M75 232H255M75 248H255"/><path class="c2 sw2" d="M165 186L165 158" marker-end="url(#ahs)"/><path class="c2 sw2" d="M165 260L165 282" marker-end="url(#ahs)"/><text class="tl" x="180" y="168" text-anchor="middle">F</text><text class="tl" x="180" y="280" text-anchor="middle">F</text></svg><figcaption>Loaded along the fibres, both parts stretch by the same amount, so the stiff fibres carry most of the load. Loaded across them, the soft matrix stretches and the composite is far less stiff.</figcaption></figure>
:::

:::def Volume fraction
The proportion of a composite's volume taken up by one of its parts. For fibres \(V_f\) and matrix \(V_m\), with \(V_f + V_m = 1\).
:::

:::formula Rule of mixtures (stiffness along the fibres)
\[E = V_f E_f + V_m E_m \qquad (V_m = 1 - V_f)\]
\(E\) is the Young modulus of the composite along the fibres, \(E_f\) and \(E_m\) the moduli of fibre and matrix, \(V_f\) and \(V_m\) their volume fractions.
:::

:::proof Why the rule of mixtures works along the fibres
Fibres and matrix are bonded, so both have the same strain \(\varepsilon\).

The total force is the force in the fibres plus the force in the matrix: \(F = \sigma_f A_f + \sigma_m A_m\).

Divide by the whole area \(A\). Because the fibres run straight through, \(A_f/A = V_f\) and \(A_m/A = V_m\), so \(\sigma = \sigma_f V_f + \sigma_m V_m\).

Divide by \(\varepsilon\): \(E = V_f E_f + V_m E_m\).
:::

:::eg A GFRP rod is 25% glass fibre by volume, with all the fibres along the rod. Take \(E_f = 72\,\mathrm{GPa}\) and \(E_m = 3.0\,\mathrm{GPa}\). Find the modulus along the rod, and the share of the load carried by the fibres.
\[E = 0.25 \times 72 + 0.75 \times 3.0 = 18.0 + 2.25\] [M1]
\(E = 20.3\,\mathrm{GPa}\) [A1]

**Share of load.** Both parts have the same strain, so each carries load in proportion to \(V E\). Fibres: \(18.0/20.25 = 89\%\) [M1] [A1]

**Check.** The answer lies between \(E_m = 3\) and \(E_f = 72\), as it must. The fibres are only a quarter of the volume but carry nearly nine tenths of the load.
:::

Across the fibres the story is different: fibres and matrix share the **stress**, not the strain, and the soft matrix does most of the stretching. The same rod is only about 4 GPa across. A composite part is often built in layers at different angles so that it is stiff in several directions.

:::warn The rule of mixtures is along the fibres only
Do not use \(E = V_f E_f + V_m E_m\) for a load across the fibres, or for short fibres pointing in random directions. Both are much less stiff.
:::

## Smart and modern materials

:::def Smart material
A material whose properties change in a useful, reversible way when its surroundings change, for example with temperature, light or an electric field.
:::

- **Shape memory alloys** such as nickel–titanium can be bent when cool and return to a set shape when warmed. Used in stents that open inside blood vessels, orthodontic wires and small valves.
- **Thermochromic** materials change colour with temperature: forehead thermometer strips, warning dots on kettles, feeding spoons for babies.
- **Photochromic** materials change colour with light: spectacle lenses that darken in sunlight.
- **Self-healing** materials repair small cracks. Some polymers contain tiny capsules of glue that burst when a crack passes; some concretes contain bacteria that fill cracks with limestone.
- **Electrochromic** materials change how dark they are when a small voltage is applied: the dimmable cabin windows of the Boeing 787 airliner.
- **Motion control gel** is soft and flexible when moved slowly but stiffens in the instant of a hard hit, which spreads the force: protective pads in motorcycle jackets (D3O is one brand).

Some materials are not "smart" but **modern**:

- **Sandwich panels** bond two thin, stiff skins to a thick, light core of foam or honeycomb. The skins sit far from the neutral axis, so the panel is very stiff in bending for its mass, as in [Bending stress and deflection](#eng.bending). Used in aircraft floors and lorry bodies.
- **Super-alloys**, mostly based on nickel, keep their strength and resist creep at very high temperatures: jet engine turbine blades.
- **Graphene** is a single layer of carbon atoms in a honeycomb pattern. Tests on tiny flawless flakes gave a Young modulus of about 1000 GPa and a strength of about 130 GPa. Making large flawless sheets is far harder, so most uses today add graphene to other materials.
- **Carbon nanotubes** are graphene rolled into tiny tubes. They are very stiff and strong and conduct electricity, so small amounts are added to composites and battery electrodes.
- **Rare-earth magnets**, such as neodymium–iron–boron, are very strong for their size: earphones, electric car motors and wind turbines.
- **Self-cleaning surfaces** have coatings that use daylight to loosen dirt and let rain wash it off in a sheet, as on Pilkington Activ glass.
- **E-textiles** are fabrics with conducting threads or sensors woven in: gloves that work a touchscreen, or a sports top that reads your heart rate.
- **Geotextiles** are tough porous fabrics laid in the ground. They **separate** layers so that stone does not sink into soft soil, **drain** water through or along the fabric, and **reinforce** weak soil: under roads and behind retaining walls.

:::story Graphene and sticky tape
In 2004 Andre Geim and Konstantin Novoselov, at the University of Manchester, made graphene by peeling flakes from graphite with sticky tape again and again until only one layer of atoms was left. Their work on its properties won the 2010 Nobel Prize in Physics.
:::

## Corrosion and protection

:::def Corrosion
The gradual destruction of a metal by chemical reaction with its surroundings.
:::

**Rusting** is the corrosion of iron and steel, and it needs both oxygen and water. The rust is flaky and porous, so it falls away and the attack carries on underneath. Salt makes it faster. The chemistry is in [Electrochemistry](#chem.electrochem).

- **Paint or plastic coating** keeps water and air out, until it is scratched.
- **Galvanising** coats steel with zinc. Zinc is more reactive, so where the coating is scratched the zinc corrodes instead of the steel. This is **sacrificial protection**.
- **Stainless steel** forms a very thin film of chromium oxide that seals the surface and repairs itself when scratched.
- **Aluminium** already has a thin oxide film. **Anodising** thickens it by electrolysis, making it harder and able to take colour.

Two different metals touching in water can corrode much faster: the more reactive one is eaten. Never join an aluminium part with copper rivets outdoors.

:::exam Answering a "describe and explain" question
- Name the **property** needed, then the **material**, then the **reason** linked to structure: "Polypropylene, because it is tough and survives repeated bending, so the hinge does not crack."
- Use the exact word. "Strong" for "stiff" loses the mark.
- For a tensile graph, label the axes with units, then mark \(E\) (as a gradient), yield or proof stress, tensile strength and fracture.
:::

:::eg Spot the error: a wire of diameter 2.0 mm and length 1.50 m stretches 1.10 mm under 250 N. Find its Young modulus.
A student wrote this answer.

Line 1: \(A = \pi \times 2.0^2 = 12.6\,\mathrm{mm^2}\)

Line 2: \(\sigma = 250/12.6 = 19.9\,\mathrm{MPa}\)

Line 3: \(\varepsilon = 1.10/1500 = 7.33 \times 10^{-4}\)

Line 4: \(E = \sigma/\varepsilon = 27.1\,\mathrm{GPa}\)

**Line 1 is wrong: it uses the diameter as the radius.** The area formula is \(\pi r^2\) with \(r = 1.0\,\mathrm{mm}\), so the method for the area is wrong and it earns [M0] [A0]. Lines 2 to 4 follow correctly from it and earn the follow-through marks for stress, strain and division [M1] [M1] [A1 FT].

Correct working: \(A = \pi \times 1.0^2 = 3.14\,\mathrm{mm^2}\) [M1] [A1]
\(\sigma = 79.6\,\mathrm{MPa}\) [M1], \(\varepsilon = 7.33 \times 10^{-4}\) [M1], so \(E = 109\,\mathrm{GPa}\) [A1]

Check: the answer 27 GPa should have looked odd. It is below aluminium (70 GPa), yet the wire is a metal that barely stretched. 109 GPa is in the range for a copper alloy.
:::

:::try Practice
Q: Name the family of each: copper, GFRP, epoxy resin, natural rubber, alumina, MDF.
A: Non-ferrous metal; composite; thermosetting polymer; elastomer; ceramic; timber board (manufactured board).
Q: A test piece of 8.0 mm diameter yields at a load of 12.0 kN. Find its yield stress.
A: \(A_0 = \pi \times 4.0^2 = 50.3\,\mathrm{mm^2}\). \(\sigma_y = 12\,000/50.27 = 239\,\mathrm{MPa}\).
Q: A test piece has a gauge length of 40.0 mm. After fracture the marks are 49.4 mm apart. Find the percentage elongation and say whether the material is ductile.
A: \((49.4 - 40.0)/40.0 = 23.5\%\). This is a large plastic strain, so the material is ductile.
Q: A CFRP strip is 60% carbon fibre by volume, all along the strip, with \(E_f = 230\,\mathrm{GPa}\) and \(E_m = 3.5\,\mathrm{GPa}\). Find its Young modulus.
A: \(E = 0.60 \times 230 + 0.40 \times 3.5 = 138 + 1.4 = 139\,\mathrm{GPa}\).
Q: A titanium alloy has \(\sigma_y = 880\,\mathrm{MPa}\) and \(E = 114\,\mathrm{GPa}\). Find its modulus of resilience.
A: \(U_r = 880^2/(2 \times 114\,000) = 3.40\,\mathrm{MJ\,m^{-3}}\).
Q: Explain why a thermosetting polymer cannot be recycled by melting.
A: Its chains are joined by many strong covalent cross-links formed when it was cured. Heating cannot free the chains without breaking the covalent bonds, so it chars instead of melting.
Q: Explain, using dislocations, why bending a copper pipe back and forth makes it harder.
A: Plastic bending creates many more dislocations. They tangle and block each other, so a higher stress is needed to move them: the copper is work hardened.
Q: Two wires of the same size carry the same load, one of steel and one of aluminium, both elastic. Which stretches more, and by what factor?
A: The aluminium. Extension is proportional to \(1/E\), so the factor is \(210/70 = 3\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by the toughness of a material, and name a material that is strong but not tough.
A: The energy a material can absorb [B1] before it fractures [B1]. For example soda-lime glass, alumina or a hardened tool steel. [B1]
Q: [4 marks] ★ A nylon rod of diameter 6.0 mm and gauge length 80 mm stretches 1.17 mm under a load of 1.20 kN, within its elastic range. Calculate its Young modulus.
A: \(A = \pi \times 3.0^2 = 28.3\,\mathrm{mm^2}\) [B1], \(\sigma = 1200/28.27 = 42.4\,\mathrm{MPa}\) [M1]
\(\varepsilon = 1.17/80 = 0.0146\) [M1]
\(E = 42.44/0.014625 = 2.90 \times 10^3\,\mathrm{MPa} = 2.90\,\mathrm{GPa}\) [A1]
Q: [5 marks] ★★ Describe the differences between the stress–strain curves of a brittle and a ductile metal, and explain why a ductile metal is preferred for a crane hook.
H: Think about the plastic part of each curve and the area under it.
A: A brittle metal stays almost straight up to fracture, with very little plastic strain [B1]; a ductile metal has a yield point and then a long plastic region [B1]. The area under the ductile curve is much larger, so it absorbs more energy before breaking [B1]. An overloaded ductile hook stretches and visibly opens before it breaks [B1], giving warning so the load can be lowered; a brittle hook would break suddenly. [B1]
Q: [6 marks] ★★ A CFRP part must have a modulus of at least 100 GPa along its fibres. The fibres have \(E_f = 230\,\mathrm{GPa}\) and the resin \(E_m = 3.5\,\mathrm{GPa}\). (a) Find the least volume fraction of fibre. (b) Find the fraction of the load the fibres then carry. (c) State one reason why very high fibre fractions are not used.
H: Write \(V_m = 1 - V_f\) and solve for \(V_f\).
A: (a) \(100 = 230V_f + 3.5(1 - V_f)\) [M1]
\(V_f = 96.5/226.5 = 0.426\), about 43% [A1]
(b) \(V_f E_f / E = 0.426 \times 230/100\) [M1] \(= 98\%\) [A1]
(c) The resin must surround every fibre; with too little resin there are voids and dry fibres, so load is not passed between them [B1] and the part is weak and damaged easily. [B1]
Q: [6 marks] ★★ Name a suitable material for each use and give the property that makes it suitable: (a) a circuit that must bend inside a camera and survive soldering; (b) a protective pad in a motorcycle jacket; (c) a layer that keeps stone from sinking into soft soil under a road; (d) a small, strong magnet in an earphone; (e) a cabin window that can be darkened by a switch. (f) State what is meant by machinability.
A: (a) Polyimide: stays stable at soldering temperatures and bends as a thin film. [B1]
(b) Motion control gel: soft when worn, stiffens on impact. [B1]
(c) A geotextile: a strong porous fabric that separates layers but lets water through. [B1]
(d) A rare-earth (neodymium) magnet: very strong for its size. [B1]
(e) Electrochromic glass: its darkness changes with a small voltage. [B1]
(f) How easily a material can be cut to shape with a good finish and little tool wear. [B1]
Q: [6 marks] ★★ Explain the stages of quenching and tempering a medium-carbon steel axle, and why the second stage is needed.
H: One stage makes it hard; the other gives back toughness.
A: Heat the steel to red heat [B1]. Cool it quickly in water or oil [B1], which traps carbon in the lattice and makes it very hard [B1]. In this state it is brittle and would snap under a shock load [B1]. Temper by reheating to a moderate temperature and cooling [B1], which lets some carbon come out as fine carbides (small, hard particles of a compound of iron and carbon), restoring toughness while keeping much of the strength. [B1]
Q: [7 marks] ★★★ A bolt in a light frame carries a tension of 20.0 kN on a diameter of 8.00 mm over a gripped length (the part being stretched, between the bolt head and the nut) of 40.0 mm. (a) Calculate the stress. (b) Show that an S355 steel bolt would yield but a Ti-6Al-4V bolt (\(\sigma_y = 880\,\mathrm{MPa}\), \(E = 114\,\mathrm{GPa}\)) would not, and find the safety factor for the titanium bolt. (c) Calculate the extension of the titanium bolt over the grip. (d) Suggest one disadvantage of titanium.
H: The area uses the radius, 4.00 mm.
H: The safety factor is the yield stress divided by the working stress.
A: (a) \(\sigma = 20\,000/(\pi \times 4.00^2)\) [M1] \(= 398\,\mathrm{MPa}\) [A1]
(b) 398 MPa is above the 355 MPa yield stress of S355, so it yields [B1]; it is below 880 MPa, giving a safety factor \(880/398 = 2.21\) [B1]
(c) \(\Delta L = \sigma L/E = 397.9 \times 40.0/114\,000\) [M1] \(= 0.140\,\mathrm{mm}\) [A1]
(d) It is much more expensive than steel (or harder to machine). [B1]
Q: [6 marks] ★★★ A maker of kettles needs materials for (a) the handle, (b) the electrical plug body and (c) the see-through water-level window. Suggest a suitable material for each, with a reason linked to its properties.
H: One part must not soften when hot; another must be clear and tough.
A: (a) Polypropylene (or nylon): a thermoplastic that can be moulded cheaply [B1] and does not conduct heat well, so it stays cool enough to hold [B1]. (b) Urea-formaldehyde, a thermoset [B1]: an electrical insulator that does not soften if a connection overheats [B1]. (c) Polycarbonate (or heat-resistant glass) [B1]: transparent and tough, so it does not shatter if knocked [B1].
:::

:::try Stretch for A*
Q: [6 marks] ★★★ A flat panel is made either as a solid aluminium plate 2.0 mm thick, or as two 1.0 mm aluminium skins bonded to a 20 mm foam core. Take \(I = bd^3/12\) for a solid rectangle and ignore the stiffness of the foam. Both have the same width \(b\). Find the ratio of the bending stiffness \(EI\) of the sandwich to that of the plate, and explain why the foam is still needed.
H: The sandwich is a 22 mm deep rectangle with a 20 mm deep rectangle missing.
H: The material and the width are the same, so they cancel.
A: Sandwich \(I = \dfrac{b(22^3 - 20^3)}{12} = \dfrac{2648\,b}{12}\) [M1] [A1]
Plate \(I = \dfrac{b \times 2.0^3}{12} = \dfrac{8\,b}{12}\) [A1]
Ratio \(= 2648/8 = 331\) [A1]
The core holds the skins apart and carries the shear between them [B1]; without it they would act as two separate thin plates, each bending on its own, with almost no extra stiffness. It adds very little mass. [B1]
Q: [6 marks] ★★★ For a load across the fibres, fibre and matrix carry the same stress and their strains add in proportion to their volumes. (a) Show that \(\dfrac{1}{E} = \dfrac{V_f}{E_f} + \dfrac{V_m}{E_m}\). (b) Find \(E\) across the fibres for the GFRP rod of the worked example, and compare it with the value along the rod.
H: Write the total strain as \(V_f \varepsilon_f + V_m \varepsilon_m\), with \(\varepsilon = \sigma/E\) for each part.
A: (a) \(\varepsilon = V_f\varepsilon_f + V_m\varepsilon_m\) [M1] \(= \dfrac{V_f \sigma}{E_f} + \dfrac{V_m \sigma}{E_m}\) [M1]
Divide by \(\sigma\): \(\dfrac{1}{E} = \dfrac{\varepsilon}{\sigma} = \dfrac{V_f}{E_f} + \dfrac{V_m}{E_m}\) [A1]
(b) \(\dfrac1E = \dfrac{0.25}{72} + \dfrac{0.75}{3.0}\) [M1], so \(E = 3.95\,\mathrm{GPa}\) [A1], about a fifth of the 20 GPa along the fibres. [B1]
:::

:::quiz
? Which pair of words describes a material that dents little but snaps when dropped?
- Hard and tough
+ Hard and brittle
- Soft and tough
- Soft and brittle
> Hardness is resistance to indentation. Breaking with little energy and no plastic flow is brittleness.

? A high-strength steel replaces mild steel in a shelf of the same size. Under the same load, well below yield, the shelf now deflects
- much less than before
+ about the same amount
- much more than before
- half as much as before
> Elastic deflection depends on E, and all steels have almost the same E. The stronger steel only yields at a higher load.

? Why does the engineering stress fall after the tensile strength?
- The metal in the neck becomes weaker
- The Young modulus of the metal drops
+ The neck is thinner than the original area
- The machine can no longer hold the test piece
> Stress is divided by the original area. The true stress in the neck keeps rising.

? Which material can be softened by heat and reshaped again?
+ Polyethylene
- Epoxy resin
- Car tyre rubber
- Urea-formaldehyde
> Polyethylene is a thermoplastic. The others are cross-linked.

? What does annealing do to a work-hardened metal?
- Makes it harder and more brittle
- Adds a coating that resists rust
- Makes it much stiffer than before
+ Makes it softer and more ductile
> Annealing lets new, strain-free grains form and removes the tangled dislocations.

? A composite is 40% fibre by volume, E of fibre 100 GPa, E of matrix 5 GPa. Its modulus along the fibres is
- 52.5 GPa
- 45 GPa
+ 43 GPa
- 40 GPa
> 0.4 × 100 + 0.6 × 5 = 43 GPa. Leaving out the matrix gives 40 GPa.

? A galvanised steel bucket is scratched through to the steel. Why does the steel not rust at once?
- The scratch heals with a new film of iron oxide
- Zinc stops water from reaching the scratch
+ Zinc is more reactive, so it corrodes first
- Galvanised steel contains chromium
> The zinc protects the steel sacrificially, even where the coating is broken.

? Which change at the atomic scale makes a metal stronger?
- Making it easier for dislocations to move
+ Placing obstacles in the path of dislocations
- Making all the atoms the same size
- Removing all the grain boundaries
> Plastic flow is the movement of dislocations. Alloy atoms, tangles, grain boundaries and particles all hinder it.
:::

:::checklist What you can now do
- [ ] I can sort materials into metals, polymers, ceramics, timber and composites, and give typical uses.
- [ ] I can link grains, dislocations, polymer chains and fibres to stiffness, strength and ductility.
- [ ] I can find \(E\), yield or 0.2% proof stress, tensile strength and elongation from tensile test data.
- [ ] I can estimate resilience and toughness from the area under a stress–strain curve.
- [ ] I can tell apart strength, stiffness, hardness, toughness, ductility, malleability, resilience, machinability and durability.
- [ ] I can explain alloying, work hardening, grain size, quenching and tempering, annealing and precipitation hardening.
- [ ] I can use the rule of mixtures for stiffness along the fibres, and say when it does not apply.
- [ ] I can describe shape memory alloys, thermochromic and photochromic materials, self-healing materials, sandwich panels, super-alloys and graphene.
- [ ] I can give a property and a use for HIPS, polyimide, polyester resin, geotextiles, electrochromic materials, motion control gel, self-cleaning surfaces, e-textiles, rare-earth magnets and carbon nanotubes.
- [ ] I can explain rusting and how galvanising, stainless steel and anodising protect metals.
:::

## Limits of the model

- The curves here are typical shapes. Real values change with grade, heat treatment, thickness and temperature, so design uses the minimum values in standards and data sheets.
- One tensile test says nothing about cracks, repeated loading or heat: see [Why things break](#eng.failure).
- The rule of mixtures assumes perfect bonding and straight, continuous fibres.
- Polymers depend strongly on how fast and for how long they are loaded; a first-year course models this as viscoelasticity.

:::recap
- Families: ferrous and non-ferrous metals, polymers, ceramics and glasses, timber and boards, composites.
- \(\sigma = F/A_0\), \(\varepsilon = \Delta L/L_0\), \(E = \sigma/\varepsilon\) in the straight part. Yield or 0.2% proof stress starts plastic flow; the tensile strength is the highest point.
- Resilience \(U_r = \sigma_y^2/(2E)\); toughness is the whole area under the curve.
- Stiffness, strength, hardness and toughness are different things. All steels have about the same \(E\).
- Metals deform by moving dislocations; strengthening means getting in their way.
- Thermoplastics have no cross-links, thermosets many, elastomers a few.
- HIPS (casings), polyester resin (boats), polyimide (flexible circuits). Electrochromic (dims with voltage), motion control gel (stiffens on impact), geotextiles (separate, drain, reinforce), rare-earth magnets and nanotubes.
- Ceramics are stiff, hard and brittle, and strong in compression.
- Along the fibres, \(E = V_fE_f + V_mE_m\).
- Rust needs water and oxygen; coatings, zinc, chromium and oxide films protect.
:::

:::links
- watch: [Material properties](https://efficientengineer.com/material-properties/) · The Efficient Engineer · strength, stiffness and toughness, animated
- practise: [OCR A Level Physics topic questions](https://www.savemyexams.com/a-level/physics/ocr/17/topic-questions/) · Save My Exams · includes questions on materials and the Young modulus [paid]
- explore: [Mechanical testing of metals](https://www.doitpoms.ac.uk/tlplib/mechanical_testing_metals/index.php) · DoITPoMS, University of Cambridge · tensile and hardness tests with animations
- explore: [Dislocations](https://www.doitpoms.ac.uk/tlplib/dislocations/index.php) · DoITPoMS · watch dislocations move and tangle
- explore: [Fibre composites](https://www.doitpoms.ac.uk/tlplib/fibre_composites/index.php) · DoITPoMS · the rule of mixtures and layered composites
- read: [Mechanical properties of materials](https://mechanicalc.com/reference/mechanical-properties-of-materials) · MechaniCalc · a second explanation with data

Links checked 23 December 2026.
:::

Next: [Choosing a material](#eng.selection)

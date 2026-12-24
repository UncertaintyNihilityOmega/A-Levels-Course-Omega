@chapter eng.bending
@title Bending stress and deflection
@level a2
@paper First-year degree: solid mechanics · H404 section 6.3 (rigidity)
@time 9–11 hours
@summary You know the bending moment in a beam. Now find the stress it causes and how far the beam sags, using the second moment of area \(I\), then choose a section that is strong enough and stiff enough.

:::why
A ruler bends easily when it lies flat and hardly at all when it stands on edge. It is the same plastic, the same area and the same load. The **shape** of a cross-section, and which way round it sits, decides how strong and how stiff a beam is. This chapter turns that into numbers you can design with.
:::

## Before you start

You need [Beams: shear force and bending moment](#eng.beams), [Stress, strain and safety factors](#eng.stress), and [Integration](#math.p1.integ). The deflection section solves a simple second-order equation, as in [Differential equations](#math.p3.diffeq).

:::try Warm-up
Q: (#eng.beams) A simply supported beam of span 4 m carries a uniformly distributed load of \(5\,\mathrm{kN\,m^{-1}}\). Find the greatest bending moment.
A: \(wL^2/8 = 5 \times 16/8 = 10\,\mathrm{kN\,m}\), at mid-span.
Q: (#eng.stress) A tie of area \(50\,\mathrm{mm^2}\) carries 2.0 kN. Find the stress.
A: \(\sigma = 2000/50 = 40\,\mathrm{MPa}\).
Q: (#math.p1.integ) Evaluate \(\displaystyle\int_{-3}^{3} y^2\,\mathrm dy\).
A: \(\left[y^3/3\right]_{-3}^{3} = 9 - (-9) = 18\).
:::

## What bending does to the material

Bend a long foam sponge, or a stack of paper held tightly at the ends. The outside of the curve gets longer and the inside gets shorter. Somewhere between them is a layer that is neither stretched nor squashed.

:::def Neutral surface and neutral axis
The neutral surface is the layer of a bent beam whose length does not change. The neutral axis is the line where it crosses the cross-section: the bending stress there is zero.
:::

Picture the beam as made of **fibres**: thin strips of the material running along it, side by side and layer on layer.

A sagging beam (positive \(M\)) is stretched on the bottom and squashed on the top. The stretching grows steadily as you move away from the neutral surface, and so, while the material stays elastic, does the stress.

:::html
<figure class="fig small"><svg viewBox="0 0 330 214" role="img" aria-label="Left: a rectangular cross-section with the neutral axis across its middle and a fibre at distance y below it. Right: the stress over the depth, two triangles. Compression above the neutral axis, tension below, zero on the axis and greatest at the top and bottom faces."><rect class="fm s-ink sw1" x="40" y="40" width="60" height="140"/><path class="ln-m dash" d="M24 110L130 110"/><rect class="f1 s-ink sw1" x="40" y="140" width="60" height="10"/><path class="ln thin" d="M114 112L114 145" marker-end="url(#ahs)"/><text class="tl" x="121" y="132" text-anchor="middle">y</text><text class="tl" x="70" y="30" text-anchor="middle">section</text><path class="f1" d="M210 40L150 40L210 110Z"/><path class="f2" d="M210 110L270 180L210 180Z"/><path class="c1 sw2" d="M150 40L270 180"/><path class="ax" d="M210 34L210 186"/><path class="c1 sw2" d="M207 40L150 40" marker-end="url(#ahs)"/><path class="c2 sw2" d="M213 180L270 180" marker-end="url(#ahs)"/><path class="c1 sw2" d="M207 63L169.7 63" marker-end="url(#ahs)"/><path class="c2 sw2" d="M213 157L250.3 157" marker-end="url(#ahs)"/><path class="c1 sw2" d="M207 86L189.4 86" marker-end="url(#ahs)"/><path class="c2 sw2" d="M213 134L230.6 134" marker-end="url(#ahs)"/><path class="ln-m dash" d="M146 110L274 110"/><text class="tl" x="278" y="105">neutral</text><text class="tl" x="278" y="119">axis</text><text class="tl" x="264" y="45" text-anchor="middle">compression</text><text class="tl" x="160" y="176" text-anchor="middle">tension</text><text class="tl" x="180" y="24" text-anchor="middle">σ max</text><text class="tl" x="250" y="204" text-anchor="middle">σ max</text></svg><figcaption>Bending stress grows in proportion to the distance y from the neutral axis: zero on the axis, greatest at the top and bottom faces. Here the beam sags, so the top is squashed and the bottom stretched.</figcaption></figure>
:::

The middle of the beam does very little work. The faces do almost all of it. Hold on to that idea: it explains every efficient shape at the end of this chapter.

## The bending equation

To turn the picture into numbers we assume what experiments show to be nearly true: **plane cross-sections stay plane** and at right angles to the bent axis. We also take the material as elastic, with the same \(E\) in tension and compression.

:::def Radius of curvature, \(R\)
The radius of the circle that the bent neutral surface follows at a point. A large \(R\) means a gently bent beam; a straight beam has infinite \(R\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 290" role="img" aria-label="A bent segment of beam seen from the side, subtending an angle theta at the centre of curvature O. The neutral surface is at radius R from O. A fibre at distance y below the neutral surface is at radius R plus y and is longer."><path class="fm s-ink sw1" d="M92 152.4L97.6 155.5L103.3 158.3L109.1 160.9L115.1 163.2L121.1 165.2L127.2 167L133.4 168.5L139.6 169.8L145.9 170.8L152.3 171.4L158.6 171.9L165 172L171.4 171.9L177.7 171.4L184.1 170.8L190.4 169.8L196.6 168.5L202.8 167L208.9 165.2L214.9 163.2L220.9 160.9L226.7 158.3L232.4 155.5L238 152.4L278 221.7L269.4 226.5L260.5 230.8L251.5 234.8L242.3 238.4L233 241.5L223.5 244.3L213.9 246.6L204.2 248.6L194.5 250.1L184.7 251.1L174.9 251.8L165 252L155.1 251.8L145.3 251.1L135.5 250.1L125.8 248.6L116.1 246.6L106.5 244.3L97 241.5L87.7 238.4L78.5 234.8L69.5 230.8L60.6 226.5L52 221.7Z"/><path class="ln-m thick dash" d="M75 181.9L81.9 185.7L88.9 189.1L96.1 192.3L103.4 195.1L110.9 197.7L118.4 199.9L126 201.7L133.7 203.3L141.5 204.5L149.3 205.3L157.1 205.8L165 206L172.9 205.8L180.7 205.3L188.5 204.5L196.3 203.3L204 201.7L211.6 199.9L219.1 197.7L226.6 195.1L233.9 192.3L241.1 189.1L248.1 185.7L255 181.9"/><path class="c1 sw2" d="M63 202.7L70.8 207L78.8 210.9L86.9 214.5L95.2 217.7L103.7 220.6L112.2 223L120.8 225.2L129.6 226.9L138.4 228.3L147.2 229.2L156.1 229.8L165 230L173.9 229.8L182.8 229.2L191.6 228.3L200.4 226.9L209.2 225.2L217.8 223L226.3 220.6L234.8 217.7L243.1 214.5L251.2 210.9L259.2 207L267 202.7"/><path class="ln-m thin dash" d="M165 26L92 152.4"/><path class="ln-m thin dash" d="M165 26L238 152.4"/><circle class="fi" cx="165" cy="26" r="3"/><text class="tl" x="165" y="17" text-anchor="middle">O</text><path class="ln thin" d="M148 55.4L149.3 56.2L150.6 56.8L152 57.4L153.4 57.9L154.8 58.4L156.2 58.8L157.6 59.2L159.1 59.5L160.6 59.7L162 59.9L163.5 60L165 60L166.5 60L168 59.9L169.4 59.7L170.9 59.5L172.4 59.2L173.8 58.8L175.2 58.4L176.6 57.9L178 57.4L179.4 56.8L180.7 56.2L182 55.4"/><text class="tl" x="165" y="76" text-anchor="middle">θ</text><path class="ln thin" d="M165 86L165 202" marker-end="url(#ahs)"/><text class="tl" x="175" y="140" text-anchor="middle">R</text><text class="tl" x="277" y="167.9">neutral</text><text class="tl" x="277" y="181.9">surface</text><path class="ln thin" d="M221.2 223.1L221.2 270"/><text class="tl" x="217.2" y="283" text-anchor="middle">fibre: length (R + y)θ</text><path class="ln thin" d="M63 188.9L51 209.7"/><text class="tl" x="39" y="200.3" text-anchor="middle">y</text></svg><figcaption>A short length of beam bent to a radius R. The neutral surface keeps its length, Rθ. A fibre a distance y further from the centre of curvature has length (R + y)θ: it has been stretched.</figcaption></figure>
:::

:::proof From plane sections to σ = My/I
**Strain.** A fibre at distance \(y\) from the neutral surface had length \(R\theta\) before bending (the same as the neutral surface) and \((R + y)\theta\) after.
\[\varepsilon = \frac{(R + y)\theta - R\theta}{R\theta} = \frac{y}{R}\]
**Stress.** For an elastic material \(\sigma = E\varepsilon\), so \(\sigma = \dfrac{Ey}{R}\). It is proportional to \(y\).

**No net force.** Take **pure bending**: the beam is bent by moments alone, with no shear or axial force. With no axial force, the stresses over the section add to zero:
\[\int \sigma\,\mathrm dA = \frac{E}{R}\int y\,\mathrm dA = 0\]
The integral \(\int y\,\mathrm dA\) is called the **first moment of area**. It is zero only about an axis through the **centroid**, so the neutral axis passes through the centroid of the section.

**Moment.** Each small area \(\mathrm dA\) carries a force \(\sigma\,\mathrm dA\) with lever arm \(y\). Adding them gives the bending moment:
\[M = \int \sigma y\,\mathrm dA = \frac{E}{R}\int y^2\,\mathrm dA = \frac{EI}{R}\]
**Put the two together.** From \(\sigma = Ey/R\) and \(M = EI/R\), we get \(\sigma = My/I\).
:::

The new quantity in the proof is the whole subject of the next section.

:::def Second moment of area, \(I\)
The sum of every small area times the square of its distance from the neutral axis: \(I = \int y^2\,\mathrm dA\). It measures how a section's area is spread away from the axis. Unit: \(\mathrm{mm^4}\) or \(\mathrm{cm^4}\).
:::

:::formula The bending equation
\[\frac{\sigma}{y} = \frac{M}{I} = \frac{E}{R}\]
\(\sigma\) is the bending stress at distance \(y\) from the neutral axis, \(M\) the bending moment, \(I\) the second moment of area about the neutral axis, \(E\) the Young modulus and \(R\) the radius of curvature.
:::

Use units of N and mm: \(M\) in N mm, \(I\) in mm⁴, \(y\) in mm gives \(\sigma\) in MPa. Remember \(1\,\mathrm{kN\,m} = 10^6\,\mathrm{N\,mm}\).

:::eg A thin steel strip 1.0 mm thick is bent around a drum of radius 500 mm (\(E = 210\,\mathrm{GPa}\)). Find the greatest bending stress in the strip, and the smallest drum that keeps it below 100 MPa.
**Neutral axis** is at mid-thickness, so the furthest fibre is \(y = 0.5\,\mathrm{mm}\). [B1]

**Stress:** \(\sigma = \dfrac{Ey}{R} = \dfrac{210\,000 \times 0.5}{500} = 210\,\mathrm{MPa}\) [M1] [A1]

**For 100 MPa:** \(R = \dfrac{Ey}{\sigma} = \dfrac{210\,000 \times 0.5}{100} = 1050\,\mathrm{mm}\) [A1]

**Check.** The 500 mm radius is measured to the drum surface, so the neutral surface is really at 500.5 mm: too small a difference to matter. No \(I\) or \(M\) was needed, because the drum fixes the shape. This is why a band saw's blade is thin and its wheels are large.
:::

## Second moment of area

### Rectangle and circle

Take a rectangle of width \(b\) and depth \(d\), with the neutral axis across the middle. A thin horizontal strip at height \(y\) has area \(b\,\mathrm dy\).

:::proof The rectangle: I = bd³/12
\[I = \int_{-d/2}^{d/2} y^2\,b\,\mathrm dy = b\left[\frac{y^3}{3}\right]_{-d/2}^{d/2} = \frac{bd^3}{12}\]
:::

For a solid circle, slice it into thin rings instead of strips.

:::proof The circle: I = πd⁴/64
A ring of radius \(r\) and width \(\mathrm dr\) has area \(2\pi r\,\mathrm dr\), and all of it is at distance \(r\) from the centre:
\[\int r^2\,\mathrm dA = \int_0^{d/2} 2\pi r^3\,\mathrm dr = \frac{\pi d^4}{32}\]
Each point has \(r^2 = x^2 + y^2\). By symmetry the \(x^2\) part and the \(y^2\) part are equal, so each is half: \(I = \dfrac{\pi d^4}{64}\) about a diameter. The full \(\pi d^4/32\) comes back in [Torsion and buckling](#eng.torsion).
:::

:::formula Second moments of area about the centroid
\[I_{rect} = \frac{bd^3}{12} \qquad I_{circle} = \frac{\pi d^4}{64} \qquad I_{tube} = \frac{\pi(D^4 - d^4)}{64} \qquad I_{box} = \frac{BD^3 - bd^3}{12}\]
\(b\) is the width, \(d\) the depth **in the direction of bending**, \(D\) and \(d\) the outer and inner diameters. Capital letters are outer dimensions of a box, small ones inner.
:::

A hollow section is a solid shape with a hole cut out, so you **subtract** the \(I\) of the hole, as long as both are centred on the same axis.

The cube on \(d\) is the most powerful fact in this chapter. Double the depth and \(I\) is eight times larger. Double the width and \(I\) only doubles.

:::eg A scaffold board has a cross-section 225 mm wide and 38 mm thick. Find \(I\) when it lies flat and when it stands on edge.
**Flat:** \(I = \dfrac{225 \times 38^3}{12} = 1.03 \times 10^6\,\mathrm{mm^4}\) [M1] [A1]

**On edge:** \(I = \dfrac{38 \times 225^3}{12} = 36.1 \times 10^6\,\mathrm{mm^4}\) [A1]

**Ratio:** \(\left(\dfrac{225}{38}\right)^2 = 35\). Standing the board on edge makes it 35 times as stiff. [B1]

**Check.** The area is 8550 mm² both ways. Only where the material sits has changed. A person can still stand on a flat board because the span between scaffold supports is kept short.
:::

### Section modulus

For strength you only care about the fibre furthest from the axis, where the stress is greatest.

:::def Section modulus, \(Z\)
The second moment of area divided by the distance from the neutral axis to the furthest fibre: \(Z = I/y_{max}\). Unit: \(\mathrm{mm^3}\) or \(\mathrm{cm^3}\).
:::

:::formula Greatest bending stress
\[\sigma_{max} = \frac{M}{Z} \qquad Z_{rect} = \frac{bd^2}{6} \qquad Z_{circle} = \frac{\pi d^3}{32}\]
\(M\) is the greatest bending moment along the beam.
:::

:::eg The flat scaffold board above spans 1.8 m between supports and carries an 800 N worker at mid-span. Wood yields at 40 MPa along the grain. Find the greatest bending stress and the safety factor. Ignore the board's own weight.
**Bending moment:** \(M = \dfrac{PL}{4} = \dfrac{800 \times 1800}{4} = 360\,000\,\mathrm{N\,mm}\) [M1]

**Section modulus:** \(Z = \dfrac{225 \times 38^2}{6} = 54\,150\,\mathrm{mm^3}\) [M1]

**Stress:** \(\sigma = \dfrac{360\,000}{54\,150} = 6.65\,\mathrm{MPa}\) [A1]

**Safety factor:** \(40/6.648 = 6.0\) [A1]

**Decision.** Adequate in bending with room to spare for a sudden step onto it. Knots and damp weaken timber, which is why a large factor is normal. Deflection, not strength, is usually the complaint: see later.
:::

:::warn d is the depth in the direction of bending
\(d\) is measured the way the load pushes, at right angles to the neutral axis, and it is the one that gets cubed. Before writing \(bd^3/12\), draw the section with the load arrow on it.
:::

## Composite sections: the parallel-axis theorem

Real sections are often built from rectangles: a T, an L, a welded box. Each rectangle has its own centroidal axis, but the neutral axis of the whole section is somewhere else. The parallel-axis theorem moves each piece's \(I\) to the common axis.

:::def Parallel-axis theorem
The second moment of area about any axis equals the second moment about the parallel axis through the shape's own centroid, \(I_c\), plus the area times the square of the distance \(h\) between the axes: \(I = I_c + Ah^2\).
:::

:::proof Why I = I_c + Ah²
Measure \(u\) from the shape's own centroid. A point at \(u\) is at \(u + h\) from the other axis, so
\[I = \int (u + h)^2\,\mathrm dA = \int u^2\,\mathrm dA + 2h\int u\,\mathrm dA + h^2\int \mathrm dA\]
The middle integral is zero, because \(u\) is measured from the centroid. So \(I = I_c + Ah^2\).
:::

:::key I of a composite section
1. Split the section into rectangles.
2. Find the height of the **centroid**: \(\bar y = \dfrac{\sum A_i \bar y_i}{\sum A_i}\), measured from one face. The neutral axis passes through it.
3. For each part, find \(h_i\), the distance from its own centre to the neutral axis.
4. Add: \(I = \sum \left(I_{c,i} + A_i h_i^2\right)\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 272" role="img" aria-label="A T-shaped cross-section: a flange 100 millimetres wide and 12 thick on top of a web 12 millimetres wide and 120 tall. The neutral axis is 90 millimetres above the bottom. The flange centre is 36 millimetres above it and the web centre 30 millimetres below it."><path class="fm s-ink sw1" d="M55 42L205 42L205 60L139 60L139 240L121 240L121 60L55 60Z"/><path class="ln-m dash" d="M40 105L232 105"/><circle class="fi" cx="130" cy="51" r="3"/><circle class="fi" cx="130" cy="150" r="3"/><text class="tl" x="245" y="109">neutral axis</text><path class="ln-m thin" d="M55 28L205 28"/><path class="ln-m thin" d="M55 23L55 33"/><path class="ln-m thin" d="M205 23L205 33"/><text class="tl" x="130" y="22" text-anchor="middle">100</text><text class="tl" x="240" y="55" text-anchor="middle">12 thick</text><text class="tl" x="170" y="220" text-anchor="middle">12 wide</text><path class="ln thin" d="M30 105L30 240" marker-end="url(#ahs)"/><text class="tl" x="12" y="176.5" text-anchor="middle">90</text><path class="ln thin" d="M90 150L90 107"/><text class="tl" x="72" y="132" text-anchor="middle">30</text><path class="ln-m thin" d="M84 150L96 150"/><path class="ln thin" d="M40 51L40 103"/><text class="tl" x="26" y="82" text-anchor="middle">36</text><path class="ln-m thin" d="M34 51L46 51"/><text class="ts" x="130" y="262" text-anchor="middle">dimensions in mm</text></svg><figcaption>The T-section of the worked example. Its centroid, where the neutral axis lies, is 90 mm above the bottom: nearer the top, because the flange holds almost half of the area.</figcaption></figure>
:::

:::eg A T-section has a flange 100 mm wide and 12 mm thick on top of a web 12 mm wide and 120 mm tall. Find the height of its neutral axis above the bottom, and \(I\) about it.
**Parts:** flange \(A_1 = 1200\,\mathrm{mm^2}\), centre at \(\bar y_1 = 126\,\mathrm{mm}\); web \(A_2 = 1440\,\mathrm{mm^2}\), centre at \(\bar y_2 = 60\,\mathrm{mm}\). [B1]

**Centroid:** \(\bar y = \dfrac{1200 \times 126 + 1440 \times 60}{2640} = 90\,\mathrm{mm}\) above the bottom [M1] [A1]

**Each part about the neutral axis**, with \(h_1 = 36\,\mathrm{mm}\) and \(h_2 = 30\,\mathrm{mm}\):
\[I = \left(\frac{100 \times 12^3}{12} + 1200 \times 36^2\right) + \left(\frac{12 \times 120^3}{12} + 1440 \times 30^2\right)\] [M1] [A1]

\[I = 14\,400 + 1\,555\,200 + 1\,728\,000 + 1\,296\,000 = 4.59 \times 10^6\,\mathrm{mm^4}\] [A1]

**Check.** The flange's own \(I_c\) is tiny, but its \(Ah^2\) term is larger than anything else. Most of the stiffness of a flange comes from **where** it is.
:::

:::eg The T-section carries a sagging bending moment of 6.0 kN m. Find the stress at the top and at the bottom.
**Distances from the neutral axis:** top \(132 - 90 = 42\,\mathrm{mm}\), bottom 90 mm. [B1]

**Bottom** (tension): \(\sigma = \dfrac{My}{I} = \dfrac{6.0 \times 10^6 \times 90}{4.594 \times 10^6} = 118\,\mathrm{MPa}\) [M1] [A1]

**Top** (compression): \(\sigma = \dfrac{6.0 \times 10^6 \times 42}{4.594 \times 10^6} = 54.9\,\mathrm{MPa}\) [A1]

**Check.** The stresses are in the ratio of the distances, \(90:42\). A material weak in tension, such as cast iron, would be better turned the other way up, with the wide flange at the bottom.
:::

Which way up a section goes matters too, when the material is not equally strong in tension and compression.

:::eg The T-section above is now made of grey cast iron, which is far weaker in tension than in compression, and carries a sagging moment of 6.0 kN m. Should the flange be at the top or at the bottom?
**Flange at the top** (as drawn): the bottom is 90 mm from the neutral axis and in tension, at 118 MPa. The top is in compression at 54.9 MPa. [B1]

**Flange at the bottom:** the section is turned over, so the neutral axis is now 42 mm above the bottom. Tension at the bottom is 54.9 MPa and compression at the top 118 MPa. [M1] [A1]

**Decision.** Put the flange at the **bottom**. It halves the tensile stress, and cast iron copes easily with the larger compression. [A1]

**Check.** \(I\) is unchanged by turning the section over; only the two distances have swapped places.
:::

A good habit is to estimate a tabulated \(I\) from the dimensions. It shows you where the stiffness lives.

:::eg A 203 × 133 × 25 universal beam (UB, a standard I-shaped steel section) is 203.2 mm deep, with flanges 133.2 mm by 7.8 mm and a web 5.7 mm thick. Estimate \(I\) from three rectangles and compare it with the maker's tabulated value, 2340 cm⁴.
**Each flange** is 97.7 mm from the neutral axis to its centre: \((203.2 - 7.8)/2\). [B1]

**Two flanges:** \(2\left(\dfrac{133.2 \times 7.8^3}{12} + 133.2 \times 7.8 \times 97.7^2\right) = 19.84 \times 10^6\,\mathrm{mm^4}\) [M1] [A1]

**Web,** 187.6 mm deep and centred on the axis: \(\dfrac{5.7 \times 187.6^3}{12} = 3.14 \times 10^6\,\mathrm{mm^4}\) [A1]

**Total:** \(22.98 \times 10^6\,\mathrm{mm^4} = 2298\,\mathrm{cm^4}\), within 2% of the tabulated 2340. [A1]

**Check.** The flanges give 86% of the total with only about two thirds of the area. The small shortfall is the metal in the curved corners where web meets flange, which three rectangles leave out.
:::

## Choosing a steel section

Steel beams are rolled in standard sizes, and their properties are tabulated, so you never calculate \(I\) for a UB by hand. A **universal beam (UB)** is an I-shaped section named by its nominal depth, width and mass per metre.

| UB (depth × width × kg/m) | depth \(D\) / mm | web \(t\) / mm | \(I\) / cm⁴ | \(Z\) / cm³ | area / cm² |
|---|---|---|---|---|---|
| 152 × 89 × 16 | 152.4 | 4.5 | 834 | 109 | 20.3 |
| 178 × 102 × 19 | 177.8 | 4.8 | 1356 | 153 | 24.3 |
| 203 × 133 × 25 | 203.2 | 5.7 | 2340 | 230 | 32.0 |
| 254 × 146 × 31 | 251.4 | 6.0 | 4413 | 351 | 39.7 |
| 305 × 165 × 40 | 303.4 | 6.0 | 8503 | 560 | 51.3 |
| 406 × 178 × 54 | 402.6 | 7.7 | 18893 | 939 | 69.4 |

Convert: \(1\,\mathrm{cm^4} = 10^4\,\mathrm{mm^4}\) and \(1\,\mathrm{cm^3} = 10^3\,\mathrm{mm^3}\). A 203 × 133 × 25 in S275 reaches yield at \(M_y = Z\sigma_y = 230 \times 10^3 \times 275 = 63.3\,\mathrm{kN\,m}\). A solid square bar with the same area of steel, 56.6 mm a side, has \(Z = 30.2\,\mathrm{cm^3}\) and yields at only 8.30 kN m.

:::html
<figure class="fig small"><svg viewBox="0 0 340 246" role="img" aria-label="Three cross-sections of equal area on a common neutral axis. A solid square 57 millimetres: I 85 centimetres to the fourth, Z 30 cubic centimetres. A rectangle 40 by 80 millimetres standing upright: I 171, Z 43. A universal beam 203 by 133: I 2340, Z 230."><rect class="f1 s-ink sw1" x="22.4" y="73.4" width="45.3" height="45.3"/><rect class="f1 s-ink sw1" x="118" y="64" width="32" height="64"/><path class="f1 s-ink sw1" d="M211.7 14.7L318.3 14.7L318.3 21L267.3 21L267.3 171L318.3 171L318.3 177.3L211.7 177.3L211.7 171L262.7 171L262.7 21L211.7 21Z"/><path class="ln-m thin dash" d="M8 96L332 96"/><text class="tl tb" x="45" y="200" text-anchor="middle">square</text><text class="tl" x="45" y="220" text-anchor="middle">I 85 cm⁴</text><text class="tl" x="45" y="238" text-anchor="middle">Z 30 cm³</text><text class="tl tb" x="134" y="200" text-anchor="middle">40 × 80</text><text class="tl" x="134" y="220" text-anchor="middle">I 171 cm⁴</text><text class="tl" x="134" y="238" text-anchor="middle">Z 43 cm³</text><text class="tl tb" x="265" y="200" text-anchor="middle">I-beam</text><text class="tl" x="265" y="220" text-anchor="middle">I 2340 cm⁴</text><text class="tl" x="265" y="238" text-anchor="middle">Z 230 cm³</text></svg><figcaption>Three sections with the same area of steel, 3200 mm², drawn to the same scale. Moving material away from the neutral axis raises I and Z many times over.</figcaption></figure>
:::

The tool below draws a section to scale, with its stress distribution under a bending moment. Start with the rectangle. Raise the depth and watch \(I\) and \(Z\); then raise the width by the same amount and compare. Next choose the I-section and tick the box to draw a solid square of the same area: the last readout says how many times better the I-section is.

:::html
<div class="widget" data-w="eng-section" data-shape="rect" data-m="10" data-mode="bend"></div>
:::

You should have found that depth beats width: for the same extra millimetres, depth adds more \(Z\) while adding only half as much metal. You should also have seen that thin flanges far from the axis, joined by a thin web, give several times the \(Z\) of a solid square of the same area.

A design must leave a margin of safety. The **load factor** is the number the expected loads are multiplied by for the strength check. The multiplied loads are called **factored**; the expected loads themselves are **unfactored**.

:::key The design loop for a beam
1. Find the loads and multiply them by the load factor for strength.
2. Find \(M_{max}\) and calculate the required \(Z \ge M_{max}/\sigma_y\).
3. Pick a section from the table.
4. Check **deflection** with the loads **without** the factor.
5. Check shear in the web (explained in Shear stress in a beam, below), and include the beam's self-weight if it matters.
:::

:::eg A floor beam is simply supported over 6.0 m and carries \(8.0\,\mathrm{kN\,m^{-1}}\). The design uses a load factor of 1.5 for strength, S275 steel, and a deflection limit of span/360 under the unfactored load. Choose a UB.
**Strength.** Factored load \(12\,\mathrm{kN\,m^{-1}}\):
\[M = \frac{12 \times 6.0^2}{8} = 54\,\mathrm{kN\,m}\] [M1] [A1]

Required \(Z \ge \dfrac{54 \times 10^6}{275} = 196 \times 10^3\,\mathrm{mm^3}\). Try **203 × 133 × 25**, with \(Z = 230\,\mathrm{cm^3}\). [A1]

**Deflection**, with the unfactored \(8.0\,\mathrm{N\,mm^{-1}}\) (the formula is derived below):
\[\delta = \frac{5wL^4}{384EI} = \frac{5 \times 8.0 \times 6000^4}{384 \times 210\,000 \times 2340 \times 10^4} = 27.5\,\mathrm{mm}\] [M1] [A1]

The limit is \(6000/360 = 16.7\,\mathrm{mm}\), so the 203 UB **fails**. [B1]

**Try 254 × 146 × 31:** \(\delta = 14.6\,\mathrm{mm}\), which passes. [A1]

**Self-weight:** \(31 \times 9.81 = 0.304\,\mathrm{kN\,m^{-1}}\) makes \(w = 8.30\) and \(\delta = 15.1\,\mathrm{mm}\): still passes. Factored, \(M = 56.1\,\mathrm{kN\,m}\), far below \(Z\sigma_y = 96.5\,\mathrm{kN\,m}\). [A1]

**Web shear** (explained in Shear stress in a beam, below): \(V = 1.5 \times 8.30 \times 3 = 37.4\,\mathrm{kN}\), average \(\tau = \dfrac{V}{Dt} = \dfrac{37\,400}{251.4 \times 6.0} = 24.8\,\mathrm{MPa}\), very low. [A1]

**Decision:** use a 254 × 146 × 31 UB. Stiffness, not strength, chose it.
:::

:::warn Factored loads are for strength only
Deflection is checked with the loads you expect in use, without the load factor. Using factored loads for deflection wastes steel; using unfactored loads for strength is unsafe.
:::

## Deflection

A beam that is strong enough can still sag too far: plaster cracks, floors bounce, doors jam. That is a failure of **serviceability**, not of strength.

:::def Deflection, \(\delta\)
The distance a point on the beam moves at right angles to its original axis. In this course, downwards is positive.
:::

:::def Flexural rigidity, \(EI\)
The product of Young modulus and second moment of area. It measures a beam's resistance to bending: curvature \(1/R = M/(EI)\).
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 182" role="img" aria-label="A simply supported beam under a distributed load, drawn in its deflected shape below the straight unloaded line. At distance x from the left end the deflection downwards is delta. A tangent at the left end shows the slope."><path class="ln-m thin dash" d="M40 60L290 60"/><path class="ln thick" d="M40 60L50.4 69.3L60.8 78.4L71.2 87.2L81.7 95.4L92.1 103L102.5 109.9L112.9 115.8L123.3 120.8L133.8 124.8L144.2 127.7L154.6 129.4L165 130L175.4 129.4L185.8 127.7L196.2 124.8L206.7 120.8L217.1 115.8L227.5 109.9L237.9 103L248.3 95.4L258.8 87.2L269.2 78.4L279.6 69.3L290 60"/><path class="f2 s-ink sw1" d="M40 60L32 73L48 73Z"/><path class="ln thin" d="M27 73L53 73"/><circle class="f2 s-ink sw1" cx="290" cy="66.5" r="6"/><path class="ln thin" d="M277 73L303 73"/><path class="c3 sw2 dash" d="M40 60L140 149.6"/><text class="tl" x="114" y="165.6" text-anchor="middle">slope at A</text><path class="c1 sw2" d="M205 62L205 119.5" marker-end="url(#ahs)"/><text class="tl" x="215" y="94.8" text-anchor="middle">δ</text><path class="ln-m thin" d="M40 30L205 30"/><path class="ln-m thin" d="M40 25L40 35"/><path class="ln-m thin" d="M205 25L205 35"/><text class="tl" x="122.5" y="22" text-anchor="middle">x</text><text class="tl" x="18" y="65" text-anchor="middle">A</text><text class="tl" x="312" y="65" text-anchor="middle">B</text></svg><figcaption>The bent shape of a simply supported beam, much exaggerated. δ is the deflection at distance x, and the slope of the bent beam is dδ/dx.</figcaption></figure>
:::

Curvature is how fast the slope angle of the beam turns per unit length along it: on a circle of radius \(R\), the direction turns through \(1/R\) radians in each unit of length. For a gently bent beam the slope \(\mathrm d\delta/\mathrm dx\) is small. Then the slope angle in radians is very nearly \(\mathrm d\delta/\mathrm dx\), and the length along the beam is very nearly \(x\). So the curvature \(1/R\), the rate of change of that angle, is very nearly \(\mathrm d^2\delta/\mathrm dx^2\) in size. A sagging beam, with positive \(M\), curves so that its downward deflection has a **negative** second derivative. So:

:::formula The deflection equation
\[EI\,\frac{\mathrm d^2\delta}{\mathrm dx^2} = -M(x)\]
\(\delta\) is the downward deflection at distance \(x\) from the left, \(M(x)\) the bending moment there (sagging positive), \(E\) the Young modulus and \(I\) the second moment of area.
:::

The recipe is always the same. Write \(M(x)\), integrate twice, then use the **boundary conditions**, the facts you know at the supports, to find the two constants.

| Support | What you know there |
|---|---|
| pin or roller | \(\delta = 0\) |
| built-in end | \(\delta = 0\) and \(\mathrm d\delta/\mathrm dx = 0\) |
| centre of a symmetrical beam under a symmetrical load | \(\mathrm d\delta/\mathrm dx = 0\) |

:::eg A cantilever of length \(L\) is built in at its left end and carries a load \(P\) at its free end. Show that the tip deflection is \(\dfrac{PL^3}{3EI}\).
**Bending moment** at \(x\): the load hogs the beam, so \(M = -P(L - x)\). [B1]

**Equation:** \(EI\,\delta'' = -M = P(L - x)\) [M1]

**Integrate once:** \(EI\,\delta' = P\left(Lx - \tfrac12 x^2\right) + C_1\) [M1]

At the wall \(\delta' = 0\), so \(C_1 = 0\). [A1]

**Integrate again:** \(EI\,\delta = P\left(\tfrac12 Lx^2 - \tfrac16 x^3\right) + C_2\), and \(\delta = 0\) at the wall gives \(C_2 = 0\). [A1]

**At the tip** \(x = L\): \(EI\,\delta = P\left(\tfrac12 - \tfrac16\right)L^3\), so \(\delta = \dfrac{PL^3}{3EI}\) [A1]

**Check.** Units: \(\mathrm{N\,mm^3 / (N\,mm^{-2} \times mm^4) = mm}\). The tip slope from the first integral is \(PL^2/(2EI)\).
:::

:::proof Simply supported beam with a uniform load
With reactions \(wL/2\) each, \(M = \dfrac{wL}{2}x - \dfrac{w}{2}x^2\), so \(EI\,\delta'' = -\dfrac{wL}{2}x + \dfrac{w}{2}x^2\).

Integrate: \(EI\,\delta' = -\dfrac{wL}{4}x^2 + \dfrac{w}{6}x^3 + C_1\). By symmetry \(\delta' = 0\) at \(x = L/2\), so \(C_1 = \dfrac{wL^3}{16} - \dfrac{wL^3}{48} = \dfrac{wL^3}{24}\).

Integrate again: \(EI\,\delta = -\dfrac{wL}{12}x^3 + \dfrac{w}{24}x^4 + \dfrac{wL^3}{24}x + C_2\), with \(C_2 = 0\) since \(\delta(0) = 0\).

At \(x = L/2\): \(\delta_{max} = wL^4\left(-\dfrac{1}{96} + \dfrac{1}{384} + \dfrac{1}{48}\right)\dfrac{1}{EI} = \dfrac{5wL^4}{384EI}\).
:::

### Standard results

Designers use these four again and again. Each comes from the recipe above.

| Beam and load | Greatest \(\lvert M\rvert\) | Greatest \(\delta\) | End slope |
|---|---|---|---|
| Simply supported, \(P\) at mid-span | \(\dfrac{PL}{4}\) | \(\dfrac{PL^3}{48EI}\) | \(\dfrac{PL^2}{16EI}\) |
| Simply supported, UDL \(w\) | \(\dfrac{wL^2}{8}\) | \(\dfrac{5wL^4}{384EI}\) | \(\dfrac{wL^3}{24EI}\) |
| Cantilever, \(P\) at the tip | \(PL\) | \(\dfrac{PL^3}{3EI}\) | \(\dfrac{PL^2}{2EI}\) |
| Cantilever, UDL \(w\) | \(\dfrac{wL^2}{2}\) | \(\dfrac{wL^4}{8EI}\) | \(\dfrac{wL^3}{6EI}\) |

:::key Superposition and the deflection limit
- If the beam stays elastic and deflections are small, the deflection from several loads is the **sum** of the deflections from each, taken at the same point.
- Span/360 is a common limit on the deflection of floor beams under the loads in use.
- Deflection grows as \(L^3\) for a point load and \(L^4\) for a uniform load: length is very expensive.
:::

Superposition also handles a load that is not at the end. Beyond the load there is no bending moment, so that part of the cantilever stays straight. It simply carries on at the slope it had under the load.

:::eg A steel cantilever 1.5 m long, with \(I = 2.0 \times 10^5\,\mathrm{mm^4}\), carries 600 N at 1.0 m from the wall. Find the deflection under the load and at the tip.
**Under the load** use the tip formulas with the length \(a = 1000\,\mathrm{mm}\):
\[\delta_a = \frac{Pa^3}{3EI} = 4.76\,\mathrm{mm} \qquad \theta_a = \frac{Pa^2}{2EI} = 7.14 \times 10^{-3}\,\mathrm{rad}\] [M1] [A1] [A1]

**At the tip,** 500 mm further on, along a straight line at slope \(\theta_a\):
\[\delta_{tip} = \delta_a + \theta_a \times 500 = 4.76 + 3.57 = 8.33\,\mathrm{mm}\] [M1] [A1]

**Check.** The tip moves further than the load point although nothing bends out there. Slope times distance is a large effect on long overhangs.
:::

When the load is not at the middle of a simply supported beam, you integrate each side of the load separately and join them: at the load the two pieces have the same deflection and the same slope.

:::proof Simply supported beam with a load at a from one end and b from the other
With \(0 \le x \le a\), \(M = \dfrac{Pbx}{L}\). Beyond the load, \(M = \dfrac{Pbx}{L} - P(x - a)\).

Integrate \(EI\,\delta'' = -M\) twice on each side. Continuity of \(\delta\) and \(\delta'\) at \(x = a\) makes the constants of the two sides equal. Then \(\delta(0) = 0\) removes one constant, and \(\delta(L) = 0\) gives the other:
\[C_1 = \frac{Pb(L^2 - b^2)}{6L}\]
Putting \(x = a\) into \(EI\,\delta = -\dfrac{Pbx^3}{6L} + C_1 x\) and using \(L = a + b\) gives
\[\delta_{load} = \frac{Pa^2b^2}{3EIL}\]
For \(a = b = L/2\) this becomes \(PL^3/(48EI)\), as it should.
:::

For example, a 10 kN load 1.0 m from one end of a 4.0 m span of 203 × 133 × 25 UB deflects the beam by \(\dfrac{10\,000 \times 1000^2 \times 3000^2}{3 \times 210\,000 \times 2340 \times 10^4 \times 4000} = 1.53\,\mathrm{mm}\) under the load.

### Macaulay's method

Splitting the beam at every load soon becomes tiring. First-year courses teach a shortcut. Write one expression for \(M\) using **Macaulay brackets** \(\langle x - a \rangle\), which mean "zero while \(x < a\), and \(x - a\) afterwards". Integrate the bracket as a single object, \(\int \langle x - a \rangle\,\mathrm dx = \tfrac12 \langle x - a \rangle^2\), and one pair of constants serves the whole beam.

:::eg A 203 × 133 × 25 UB (\(I = 2340\,\mathrm{cm^4}\)) spans 6.0 m and carries 20 kN at 2.0 m from A. Find the greatest deflection and where it happens.
Work in kN and m. \(EI = 210 \times 10^6 \times 2340 \times 10^{-8} = 4914\,\mathrm{kN\,m^2}\) and \(R_A = 13.33\,\mathrm{kN}\). [B1]

\[EI\,\delta'' = -M = -13.33x + 20\langle x - 2 \rangle\] [M1]

\[EI\,\delta' = -6.667x^2 + 10\langle x - 2 \rangle^2 + C_1\]
\[EI\,\delta = -2.222x^3 + 3.333\langle x - 2 \rangle^3 + C_1 x + C_2\] [M1]

\(\delta = 0\) at \(x = 0\) gives \(C_2 = 0\). At \(x = 6\): \(-480 + 213.3 + 6C_1 = 0\), so \(C_1 = 44.44\,\mathrm{kN\,m^2}\). [A1]

**Greatest deflection** is where the slope is zero. Trying \(x > 2\): \(-6.667x^2 + 10(x - 2)^2 + 44.44 = 0\), which gives \(x = 2.73\,\mathrm m\). [M1] [A1]

Then \(EI\,\delta = 77.42\,\mathrm{kN\,m^3}\), so \(\delta_{max} = 77.42/4914 = 0.01575\,\mathrm m = 15.8\,\mathrm{mm}\). [A1]

**Check.** The greatest deflection is between the load and mid-span, not under the load. At \(x = 2\) the same formula gives 14.5 mm, which agrees with \(Pa^2b^2/(3EIL)\). Limit \(6000/360 = 16.7\,\mathrm{mm}\): just adequate.
:::

:::lab Measure E with a steel ruler
Clamp a thin steel ruler to a table edge so that a known length sticks out. Hang a small mass from the tip and measure how far the tip drops **further** (the ruler already sags a little under its own weight).

For example, a ruler 25 mm wide and 1.0 mm thick with 200 mm overhanging has \(I = 2.08\,\mathrm{mm^4}\). A 50 g mass (0.49 N) should lower the tip by about \(\delta = PL^3/(3EI) = 3.0\,\mathrm{mm}\).

Turn it round: measure \(\delta\) and calculate \(E = PL^3/(3\delta I)\). Measure the thickness carefully with a micrometer if you can. Because \(I\) depends on the cube of thickness, a 0.1 mm error in a 1.0 mm thickness changes your answer by about 30%.
:::

:::eg A diving platform board is an aluminium cantilever 1.8 m long with \(I = 2.0 \times 10^6\,\mathrm{mm^4}\), depth 50 mm and mass 16 kg per metre. An 80 kg diver stands still at its tip. Find the tip deflection and the greatest stress. (\(E = 70\,\mathrm{GPa}\), yield 260 MPa.)
**Loads:** \(P = 80 \times 9.81 = 785\,\mathrm{N}\); \(w = 16 \times 9.81 = 157\,\mathrm{N\,m^{-1}} = 0.157\,\mathrm{N\,mm^{-1}}\). [B1]

**Superpose** at the tip, with \(EI = 70\,000 \times 2.0 \times 10^6 = 1.4 \times 10^{11}\,\mathrm{N\,mm^2}\):
\[\delta = \frac{PL^3}{3EI} + \frac{wL^4}{8EI} = 10.9 + 1.47 = 12.4\,\mathrm{mm}\] [M1] [A1] [A1]

**Moment at the root** (the built-in end): \(PL + \dfrac{wL^2}{2} = 1.67 \times 10^6\,\mathrm{N\,mm}\) [M1]

**Stress:** \(\sigma = \dfrac{My}{I} = \dfrac{1.667 \times 10^6 \times 25}{2.0 \times 10^6} = 20.8\,\mathrm{MPa}\) [A1]

**Check.** The safety factor on yield is about 12. A diver who jumps loads it several times harder than this, which is why the static answer needs a large margin. A springboard is made deliberately far more flexible than a platform.
:::

:::eg A shelf is simply supported over 800 mm, 250 mm wide, and carries \(300\,\mathrm{N\,m^{-1}}\). It may sag by no more than 2.0 mm. Find the thickness needed in wood (\(E = 12\,\mathrm{GPa}\), \(\rho = 650\,\mathrm{kg\,m^{-3}}\)), aluminium (70 GPa, 2700) and steel (210 GPa, 7850). Which shelf is lightest?
**Stiffness requirement:** \(I \ge \dfrac{5wL^4}{384E\delta}\), with \(w = 0.3\,\mathrm{N\,mm^{-1}}\). Then \(t = \sqrt[3]{12I/b}\). [M1]

| Material | \(I\) needed / mm⁴ | thickness / mm | mass / kg per m |
|---|---|---|---|
| wood | 66 700 | 14.7 | 2.39 |
| aluminium | 11 400 | 8.19 | 5.53 |
| steel | 3810 | 5.68 | 11.1 |

[A1] [A1] [A1]

**Decision.** The wooden shelf is by far the lightest, although wood is the least stiff material here. [B1]

**Check and explain.** A third of the modulus needs only about 1.44 times the thickness, because \(t\) goes as the cube root of \(I\). Low density wins: for a flat beam of given stiffness, mass goes as \(\rho/E^{1/3}\). You will return to this in [Choosing a material](#eng.selection).
:::

## Efficient shapes

Stress and strain are zero at the neutral axis, so material there does almost nothing for bending. Put it where \(y\) is large.

- An **I-section** puts most of its area in two flanges far from the axis, joined by a thin web.
- A **tube** spreads material in a ring away from the centre, so it is good about every axis. That suits a bicycle frame, which is loaded from many directions.
- A **sandwich panel** bonds two thin strong faces to a light thick core. The faces act as flanges and the core as the web. Aircraft floors and skis use this idea.

:::eg A solid rod of diameter 40 mm and a tube of outside diameter 60 mm are made from the same length of the same steel with the same mass. Compare \(I\) and \(Z\).
**Same mass means same area:** \(60^2 - d_i^2 = 40^2\), so \(d_i = 44.7\,\mathrm{mm}\), a wall of 7.6 mm. [M1] [A1]

**Rod:** \(I = \dfrac{\pi \times 40^4}{64} = 1.26 \times 10^5\,\mathrm{mm^4}\), \(Z = I/20 = 6280\,\mathrm{mm^3}\) [A1]

**Tube:** \(I = \dfrac{\pi(60^4 - 44.72^4)}{64} = 4.40 \times 10^5\,\mathrm{mm^4}\), \(Z = I/30 = 14\,700\,\mathrm{mm^3}\) [A1]

**Decision.** The tube is 3.5 times as stiff and 2.3 times as strong for the same mass. [B1]

**Check.** \(I\) grew more than \(Z\), because \(Z\) divides by the larger outer radius.
:::

:::eg A sandwich panel 100 mm wide has two aluminium faces 1.0 mm thick separated by a light core 20 mm thick. Compare its \(I\) with a solid 2.0 mm aluminium sheet of the same width. Neglect the core's own stiffness.
**Each face:** area \(100\,\mathrm{mm^2}\), with its centre \(10.5\,\mathrm{mm}\) from the neutral axis. [B1]

**Sandwich:** \(I = 2\left(\dfrac{100 \times 1.0^3}{12} + 100 \times 10.5^2\right) = 22\,100\,\mathrm{mm^4}\) [M1] [A1]

**Solid sheet:** \(I = \dfrac{100 \times 2.0^3}{12} = 66.7\,\mathrm{mm^4}\) [A1]

**Ratio:** about 330. [A1]

**Check.** The same aluminium, 330 times as stiff. The price is a core that must carry the shear and stay bonded to the faces: if either gives way, the panel loses most of this stiffness.
:::

## Bending with a push or a pull

A column loaded off-centre, or a tie with a kink, is in bending and in direct stress at the same time. While the material is elastic, the two stresses simply add.

:::formula Combined direct and bending stress
\[\sigma = \frac{N}{A} \pm \frac{M}{Z}\]
\(N\) is the axial force (tension positive), \(A\) the area, \(M\) the bending moment and \(Z\) the section modulus. A force \(N\) acting a distance \(e\) from the centroid gives \(M = Ne\); \(e\) is called the **eccentricity**.
:::

:::eg A square timber post 100 mm by 100 mm carries 40 kN in compression, 30 mm from its centre line. Find the stresses on its two faces.
**Direct stress:** \(\dfrac{N}{A} = \dfrac{-40\,000}{10\,000} = -4.0\,\mathrm{MPa}\) [M1]

**Bending:** \(M = 40\,000 \times 30 = 1.2 \times 10^6\,\mathrm{N\,mm}\) and \(Z = \dfrac{100^3}{6}\), so \(\dfrac{M}{Z} = 7.2\,\mathrm{MPa}\) [M1] [A1]

**Faces:** nearest the load \(-4.0 - 7.2 = -11.2\,\mathrm{MPa}\) (compression); farthest \(-4.0 + 7.2 = +3.2\,\mathrm{MPa}\) (**tension**) [A1]

**Check and decide.** An off-centre load of only 30 mm has nearly tripled the peak stress, and put one face into tension. There is no tension only if the bending stress \(M/Z\) is no bigger than the direct stress \(N/A\). With \(M = Ne\) that means \(e \le Z/A\). For a rectangle \(Z/A = d/6\), so \(e \le d/6\), here 16.7 mm. Designers of masonry, which cannot take tension, keep the force inside this "middle third".
:::

## Shear stress in a beam

The bending moment is carried by tension and compression. The shear force \(V\) is carried by **shear stress** on the section. Shear on a vertical face always comes with equal shear on a horizontal face. Picture a small square of material in the beam: shear forces on its two vertical faces alone would form a couple and spin it, so its top and bottom faces must carry shear forces that give an equal and opposite couple. That is why the layers of a beam try to slide over one another. Bend a stack of loose cards and you can see them slip.

The shear stress is not uniform. It is zero at the top and bottom faces, which have nothing outside them to push against, and greatest at the neutral axis. In a rectangle it is a parabola with a maximum of \(1.5V/A\).

:::proof examinable The general formula
Cut a short length \(\delta x\) out of the beam, then cut it again along a horizontal level. Look at the piece beyond that level. Let \(A'\) be the area of its end face, \(y_c\) the distance of the centroid of \(A'\) from the neutral axis, and \(b\) the width of the section at the level.

**Push or pull on one end.** The bending stress is \(\sigma = My/I\), so the total force on the end face is
\[\int \sigma\,\mathrm dA = \frac{M}{I}\int y\,\mathrm dA = \frac{M A' y_c}{I}\]
because \(\int y\,\mathrm dA = A'y_c\) is what defines the centroid.

**The other end.** There the moment is \(M + \delta M\), so the force is \(\dfrac{(M + \delta M) A' y_c}{I}\). The two forces differ by \(\dfrac{\delta M\,A' y_c}{I}\).

**Equilibrium.** The outer face is free, so only shear on the horizontal cut, of area \(b\,\delta x\), can balance the difference:
\[\tau b\,\delta x = \frac{\delta M\,A' y_c}{I}\]
Divide by \(b\,\delta x\) and use \(\dfrac{\mathrm dM}{\mathrm dx} = V\):
\[\tau = \frac{V A' y_c}{I b}\]

**Check with a rectangle** of width \(b\) and depth \(d\), at the neutral axis: \(A' = \tfrac12 bd\), \(y_c = \tfrac14 d\) and \(I = \tfrac{1}{12}bd^3\), so \(\tau = \dfrac{V \times \frac18 bd^2}{\frac{1}{12} b^2 d^3} = \dfrac{3V}{2bd} = 1.5\dfrac{V}{A}\), as stated above.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 232" role="img" aria-label="Left: an I-shaped cross-section. Right: the shear stress plotted against height. It is small in the flanges, jumps up where the web begins, rises in a gentle curve to its greatest value at the neutral axis, and falls again."><path class="fm s-ink sw1" d="M15.1 24.6L134.9 24.6L134.9 31.6L77.6 31.6L77.6 200.4L134.9 200.4L134.9 207.4L15.1 207.4L15.1 200.4L72.4 200.4L72.4 31.6L15.1 31.6Z"/><path class="f1" d="M185 24.6L185 24.6L186.8 28.1L188.6 31.6L269.2 31.6L273.2 40L276.7 48.5L279.8 56.9L282.5 65.3L284.8 73.8L286.7 82.2L288.1 90.7L289.2 99.1L289.8 107.6L290 116L289.8 124.4L289.2 132.9L288.1 141.3L286.7 149.8L284.8 158.2L282.5 166.7L279.8 175.1L276.7 183.5L273.2 192L269.2 200.4L188.6 200.4L186.8 203.9L185 207.4L185 207.4Z"/><path class="c1 sw2" d="M185 24.6L186.8 28.1L188.6 31.6L269.2 31.6L273.2 40L276.7 48.5L279.8 56.9L282.5 65.3L284.8 73.8L286.7 82.2L288.1 90.7L289.2 99.1L289.8 107.6L290 116L289.8 124.4L289.2 132.9L288.1 141.3L286.7 149.8L284.8 158.2L282.5 166.7L279.8 175.1L276.7 183.5L273.2 192L269.2 200.4L188.6 200.4L186.8 203.9L185 207.4"/><path class="ax" d="M185 16.6L185 215.4"/><path class="ln-m thin dash" d="M8 116L165 116"/><text class="tl" x="248" y="20" text-anchor="middle">shear stress τ</text><text class="ts" x="237" y="120" text-anchor="middle">greatest at axis</text><text class="tl" x="75" y="226" text-anchor="middle">section</text></svg><figcaption>Shear stress down the depth of an I-section. The web carries almost all of it; the flanges, being wide, carry very little.</figcaption></figure>
:::

:::key Shear in practice
- **Rectangle:** greatest shear stress \(= \dfrac{3V}{2A}\), at the neutral axis.
- **I-section:** the web carries nearly all the shear, so use the average web stress \(\tau \approx \dfrac{V}{Dt}\), with \(D\) the overall depth and \(t\) the web thickness.
- Shear matters most in short, heavily loaded beams and in the glue lines of built-up sections.
:::

So the web is not idle. It holds the flanges apart, which gives the beam its \(I\), and it carries the shear.

:::eg Two planks, each 100 mm wide and 50 mm thick, are glued one on top of the other to make a beam 100 mm square. At one section the shear force is 5.0 kN. Find the shear stress in the glue, and say what the glue has gained.
**The glue line** is at the neutral axis. The area above it is \(A' = 100 \times 50 = 5000\,\mathrm{mm^2}\), with its centroid \(y_c = 25\,\mathrm{mm}\) from the axis. [B1]

**Whole section:** \(I = \dfrac{100 \times 100^3}{12} = 8.33 \times 10^6\,\mathrm{mm^4}\) [M1]

**Glue stress:** \(\tau = \dfrac{VA'y_c}{Ib} = \dfrac{5000 \times 5000 \times 25}{8.333 \times 10^6 \times 100} = 0.75\,\mathrm{MPa}\) [M1] [A1]

**Unglued,** the two planks slide over each other and bend separately: \(I = 2 \times \dfrac{100 \times 50^3}{12} = 2.08 \times 10^6\,\mathrm{mm^4}\). [A1]

**Gain.** The glued beam is four times as stiff as the loose pair, for a glue stress under 1 MPa. [B1]

**Check.** For a rectangle the peak is \(1.5V/A = 1.5 \times 5000/10\,000 = 0.75\,\mathrm{MPa}\), the same answer. This is the idea behind laminated timber beams.
:::

:::career Structural engineering in a morning
A structural engineer sizing a new floor beam often does exactly the loop above: loads from the architect's use of the room, a factor for strength, a UB from the table, a deflection check, then a check that the supports and connections can take the reactions. Much of it is now done by software, and a good engineer still estimates by hand to catch a mistyped load.
:::

:::eg Spot the error: a timber joist 50 mm wide and 100 mm deep carries a bending moment of 2.0 kN m. Find the greatest bending stress.
A student wrote this answer.

Line 1: \(I = \dfrac{100 \times 50^3}{12} = 1.04 \times 10^6\,\mathrm{mm^4}\)

Line 2: \(y_{max} = 25\,\mathrm{mm}\)

Line 3: \(\sigma = \dfrac{My}{I} = \dfrac{2.0 \times 10^6 \times 25}{1.04 \times 10^6} = 48\,\mathrm{MPa}\)

**Line 1 is wrong: \(b\) and \(d\) are swapped.** The depth in the direction of bending is 100 mm, so the student has found \(I\) for the joist lying flat: [M0]. Line 2 follows from the same slip, and line 3 is a correct method with wrong values, so it earns [M1] [A0].

Correct working: \(I = \dfrac{50 \times 100^3}{12} = 4.17 \times 10^6\,\mathrm{mm^4}\) [M1] [A1]
\(\sigma = \dfrac{2.0 \times 10^6 \times 50}{4.167 \times 10^6} = 24\,\mathrm{MPa}\) [M1] [A1]

A quick guard: draw the section, mark the neutral axis, and check that \(d\) is at right angles to it.
:::

:::try Practice
Q: A timber section 60 mm wide and 90 mm deep carries 3.0 kN m. Find the greatest bending stress.
A: \(Z = 60 \times 90^2/6 = 81\,000\,\mathrm{mm^3}\), \(\sigma = 3.0 \times 10^6/81\,000 = 37.0\,\mathrm{MPa}\).
Q: A solid round steel bar of diameter 50 mm carries a bending moment of 1.2 kN m. Find the greatest stress.
A: \(Z = \pi \times 50^3/32 = 12\,270\,\mathrm{mm^3}\), \(\sigma = 1.2 \times 10^6/12\,270 = 97.8\,\mathrm{MPa}\).
Q: A welded box is 100 mm wide and 150 mm deep outside, with a wall 5.0 mm thick. Find \(I\) and \(Z\) for bending in the 150 mm direction.
A: Inner 90 × 140: \(I = (100 \times 150^3 - 90 \times 140^3)/12 = 7.545 \times 10^6\,\mathrm{mm^4}\), \(Z = I/75 = 1.01 \times 10^5\,\mathrm{mm^3}\).
Q: Find the bending moment at which a 305 × 165 × 40 UB in S355 steel first yields.
A: \(M_y = 560 \times 10^3 \times 355 = 199\,\mathrm{kN\,m}\).
Q: A beam must carry a factored moment of 90 kN m in S275. Choose the lightest UB from the table.
A: \(Z \ge 90 \times 10^6/275 = 327 \times 10^3\,\mathrm{mm^3}\), so the 254 × 146 × 31 (351 cm³).
Q: A steel cantilever 800 mm long, 30 mm wide and 20 mm deep, carries 500 N at its tip. Find the tip deflection and the greatest stress.
A: \(I = 30 \times 20^3/12 = 20\,000\,\mathrm{mm^4}\). \(\delta = 500 \times 800^3/(3 \times 210\,000 \times 20\,000) = 20.3\,\mathrm{mm}\). \(\sigma = 500 \times 800 \times 10/20\,000 = 200\,\mathrm{MPa}\).
Q: A timber beam 50 mm wide and 150 mm deep (\(E = 12\,\mathrm{GPa}\)) spans 3.0 m and carries 2.0 kN at mid-span. Find the deflection.
A: \(I = 1.406 \times 10^7\,\mathrm{mm^4}\).
\[\delta = \frac{PL^3}{48EI} = \frac{2000 \times 3000^3}{48 \times 12\,000 \times 1.406 \times 10^7} = 6.67\,\mathrm{mm}\]
Q: A rectangular beam 40 mm wide and 120 mm deep carries a shear force of 12 kN. Find the greatest shear stress.
A: \(\tau_{max} = 1.5 \times 12\,000/4800 = 3.75\,\mathrm{MPa}\).
Q: A section is made of two flat plates, each 80 mm wide and 10 mm thick, one above the other with a gap of 100 mm between them, joined by thin webs. Find \(I\), ignoring the webs.
A: Each centre is 55 mm from the neutral axis: \(I = 2\left(80 \times 10^3/12 + 800 \times 55^2\right) = 4.85 \times 10^6\,\mathrm{mm^4}\).
Q: A steel flat (a bar with a rectangular cross-section) 40 mm wide and 80 mm deep is bent by 3.0 kN m. Find the radius of curvature.
A: \(I = 1.707 \times 10^6\,\mathrm{mm^4}\), \(R = EI/M = 210\,000 \times 1.707 \times 10^6/(3.0 \times 10^6) = 119\,000\,\mathrm{mm} = 119\,\mathrm m\).
Q: A timber beam 50 mm by 150 mm on edge (\(E = 12\,\mathrm{GPa}\)) spans 3.0 m and carries 5.0 kN at 1.0 m from one end. Find the deflection under the load.
A: \(\delta = \dfrac{Pa^2b^2}{3EIL} = \dfrac{5000 \times 1000^2 \times 2000^2}{3 \times 12\,000 \times 1.406 \times 10^7 \times 3000} = 13.2\,\mathrm{mm}\).
Q: A flat steel tie (a flat bar in tension) 40 mm wide and 10 mm thick carries 20 kN, acting 5.0 mm from the centre line across the width. Find the greatest stress.
A: \(N/A = 20\,000/400 = 50\,\mathrm{MPa}\). \(M = 20\,000 \times 5.0 = 1.0 \times 10^5\,\mathrm{N\,mm}\), \(Z = 10 \times 40^2/6 = 2667\,\mathrm{mm^3}\), so \(M/Z = 37.5\,\mathrm{MPa}\). Greatest \(= 87.5\,\mathrm{MPa}\): a small offset has added three quarters to the stress.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by the neutral axis of a beam section, and state where the bending stress is zero and where it is greatest.
A: The line on the cross-section where the beam's length does not change on bending [B1]. The stress is zero on the neutral axis [B1] and greatest at the fibres furthest from it [B1].
Q: [5 marks] ★ A timber joist 47 mm wide and 150 mm deep spans 2.5 m and carries a uniform load of \(1.2\,\mathrm{kN\,m^{-1}}\). Calculate the greatest bending stress.
A: \(M = 1.2 \times 2.5^2/8 = 0.938\,\mathrm{kN\,m}\) [M1] [A1]
\(Z = 47 \times 150^2/6 = 176\,250\,\mathrm{mm^3}\) [M1]
\(\sigma = 937\,500/176\,250\) [M1] \(= 5.32\,\mathrm{MPa}\) [A1]
Q: [6 marks] ★★ A steel tube of outside diameter 60.3 mm and wall 3.2 mm is a cantilever 1.5 m long carrying 400 N at its tip. Find the greatest stress and the tip deflection. Ignore the tube's own weight.
H: Find the inner diameter first, then subtract the fourth powers.
H: Use \(M = PL\) at the wall and the tip formula.
A: \(d_i = 60.3 - 6.4 = 53.9\,\mathrm{mm}\) [B1]
\(I = \pi(60.3^4 - 53.9^4)/64 = 2.35 \times 10^5\,\mathrm{mm^4}\) [M1]
\(M = 400 \times 1500 = 6.0 \times 10^5\,\mathrm{N\,mm}\), \(\sigma = M \times 30.15/I\) [M1] \(= 77.1\,\mathrm{MPa}\) [A1]
\[\delta = \frac{400 \times 1500^3}{3 \times 210\,000 \times 2.347 \times 10^5}\] [M1]
\(= 9.13\,\mathrm{mm}\) [A1]
Q: [7 marks] ★★ An inverted T-section has a flange 80 mm wide and 10 mm thick at the **bottom** and a web 10 mm wide and 90 mm tall above it. It carries a sagging moment of 2.0 kN m. Find the greatest tensile and compressive stresses.
H: Find the centroid from the bottom face first.
H: The tension is at the bottom for a sagging moment; use its distance from the neutral axis.
A: \(\bar y = (800 \times 5 + 900 \times 55)/1700\) [M1] \(= 31.5\,\mathrm{mm}\) [A1]
\[\begin{aligned} I &= \frac{80 \times 10^3}{12} + 800 \times 26.47^2 \\ &\quad + \frac{10 \times 90^3}{12} + 900 \times 23.53^2 \end{aligned}\] [M1]
\(= 1.67 \times 10^6\,\mathrm{mm^4}\) [A1]
Tension at the bottom: \(2.0 \times 10^6 \times 31.47/1.673 \times 10^6 = 37.6\,\mathrm{MPa}\) [M1] [A1]
Compression at the top, \(y = 68.5\,\mathrm{mm}\): \(81.9\,\mathrm{MPa}\) [A1]
Q: [6 marks] ★★ Use \(EI\,\delta'' = -M\) to show that the tip deflection of a cantilever of length \(L\) carrying a uniform load \(w\) is \(wL^4/(8EI)\).
H: Take \(x\) from the wall. The load on the part beyond \(x\) is \(w(L - x)\).
H: Both \(\delta\) and \(\delta'\) are zero at the wall.
A: \(M = -\tfrac12 w(L - x)^2\), so \(EI\,\delta'' = \tfrac12 w(L - x)^2\) [B1] [M1]
\(EI\,\delta' = -\tfrac16 w(L - x)^3 + C_1\) [M1] with \(\delta'(0) = 0\), \(C_1 = \tfrac16 wL^3\) [A1]
\(EI\,\delta = \tfrac1{24} w(L - x)^4 + \tfrac16 wL^3 x - \tfrac1{24} wL^4\) [M1]
At \(x = L\): \(\delta = \dfrac{wL^4}{EI}\left(\dfrac16 - \dfrac1{24}\right) = \dfrac{wL^4}{8EI}\) [A1]
Q: [10 marks] ★★★ A beam over a wide doorway is simply supported over 4.5 m and carries \(14\,\mathrm{kN\,m^{-1}}\). The load factor for strength is 1.4, the steel is S275 and the deflection limit under the unfactored load is span/360. Choose a UB from the table, ignoring self-weight at first, then check it with self-weight.
H: Start with strength to find a minimum \(Z\), then check the deflection of that choice.
H: If the deflection fails, find the \(I\) you need.
A: \(M = 1.4 \times 14 \times 4.5^2/8 = 49.6\,\mathrm{kN\,m}\) [M1] [A1]
\(Z \ge 49.6 \times 10^6/275 = 180 \times 10^3\,\mathrm{mm^3}\): try 203 × 133 × 25 [A1]
\[\delta = \frac{5 \times 14 \times 4500^4}{384 \times 210\,000 \times 2340 \times 10^4}\] [M1]
\(= 15.2\,\mathrm{mm}\) [A1]
Limit \(4500/360 = 12.5\,\mathrm{mm}\), so it fails [B1]
254 × 146 × 31: \(\delta = 8.07\,\mathrm{mm}\), passes [A1]
With self-weight \(w = 14.30\,\mathrm{kN\,m^{-1}}\): \(\delta = 8.24\,\mathrm{mm}\) [M1] [A1], and \(M = 50.7\,\mathrm{kN\,m}\), well below \(351 \times 275 = 96.5\,\mathrm{kN\,m}\). Choose 254 × 146 × 31. [B1]
Q: [8 marks] ★★★ A 305 × 165 × 40 UB spans 5.0 m between simple supports. It carries \(3.0\,\mathrm{kN\,m^{-1}}\) over its whole length and 10 kN at mid-span. Find the deflection at mid-span, the greatest bending stress, and whether it meets span/360.
H: Superposition: add the two standard deflections at mid-span.
A: For the uniform load,
\[\delta_{UDL} = \frac{5 \times 3 \times 5000^4}{384 \times 210\,000 \times 8503 \times 10^4}\] [M1]
\(= 1.37\,\mathrm{mm}\) [A1]. For the point load,
\[\delta_P = \frac{10\,000 \times 5000^3}{48 \times 210\,000 \times 8503 \times 10^4}\] [M1]
\(= 1.46\,\mathrm{mm}\) [A1]
Total \(2.83\,\mathrm{mm}\), below \(13.9\,\mathrm{mm}\) [B1]
\(M = 3 \times 5^2/8 + 10 \times 5/4 = 21.9\,\mathrm{kN\,m}\) [M1] [A1]
\(\sigma = M/Z = 39.1\,\mathrm{MPa}\) [A1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A carpenter saws a rectangular beam of width \(b\) and depth \(d\) from a round log of diameter 300 mm. Find the \(b\) and \(d\) that give the greatest section modulus, and show that \(d/b = \sqrt2\).
H: The corners of the rectangle lie on the circle, so \(b^2 + d^2 = D^2\).
H: Write \(Z\) in terms of \(b\) only and differentiate.
A: \(Z = bd^2/6 = b(D^2 - b^2)/6\) [M1] [A1]
\(\dfrac{\mathrm dZ}{\mathrm db} = (D^2 - 3b^2)/6 = 0\) [M1], so \(b = D/\sqrt3\) [A1]
\(d^2 = D^2 - D^2/3 = 2D^2/3\), so \(d/b = \sqrt2\) [A1]
\(b = 173\,\mathrm{mm}\), \(d = 245\,\mathrm{mm}\) [A1], giving \(Z = 1.73 \times 10^6\,\mathrm{mm^3}\) [A1]
Q: [8 marks] ★★★ A cantilever of length \(L\) with a uniform load \(w\) has a prop at its free end that holds the tip level with the wall. Find the prop force, the bending moment at the wall and the greatest sagging moment.
H: Equilibrium cannot give the prop force. Use the deflection: the tip does not move.
H: Superpose the UDL deflection downwards and the prop's deflection upwards.
A: With no tip movement, \(\dfrac{wL^4}{8EI} = \dfrac{RL^3}{3EI}\) [M1] [M1], so \(R = \dfrac{3wL}{8}\) [A1]
At the wall: \(M = RL - \dfrac{wL^2}{2} = -\dfrac{wL^2}{8}\) (hogging) [M1] [A1]
Shear is zero a distance \(R/w = 3L/8\) from the prop [M1]
Greatest sagging \(M = R\left(\dfrac{3L}{8}\right) - \dfrac w2\left(\dfrac{3L}{8}\right)^2 = \dfrac{9wL^2}{128}\) [M1] [A1]
This is a **statically indeterminate** beam: the deflection supplies the missing equation.
:::

:::quiz
? Where on a symmetrical beam section is the bending stress zero?
- at the top face
- at the bottom face
+ on the neutral axis
- where the shear stress is zero
> The neutral axis neither stretches nor shortens, so it has no bending stress. Shear stress is actually greatest there.

? A rectangular beam is replaced by one twice as deep and half as wide. Its I becomes
- the same, since the area is the same
- twice as large
- eight times as large
+ four times as large
> I = bd³/12: halving b and doubling d multiplies by (1/2) × 8 = 4.

? Which shape of steel gives the most bending stiffness for a given mass?
- a solid round bar
+ an I-section used with its web upright
- a solid square bar
- a flat plate lying flat
> The I-section puts its area far from the neutral axis, where each unit of area adds the most y².

? A simply supported beam with a uniform load has its span doubled. Its greatest deflection becomes
+ sixteen times as large
- twice as large
- four times as large
- eight times as large
> δ = 5wL⁴/384EI depends on the fourth power of the span.

? Which loads do you use to check deflection?
- the loads multiplied by the load factor
- only the self-weight of the beam
+ the loads expected in use, without the factor
- the load that would make the beam yield
> Deflection is a serviceability check: how the beam behaves in normal use.

? Two beams have the same size and load. One is steel S275, the other the stronger S355. The deflection of the S355 beam is
- smaller, because it is stronger
- larger, because it yields later
- smaller in proportion to the yield stresses
+ the same, because E is the same
> Deflection depends on E, not on yield stress. Stronger steel does not make a beam stiffer.

? In an I-section, the shear force is carried mainly by
- the top flange
+ the web
- the bottom flange
- both flanges equally
> The shear stress in the wide flanges is small; the thin web carries nearly all of V.

? The bending equation σ/y = M/I = E/R assumes that
+ plane sections stay plane and the material is elastic
- the beam is built in at both ends
- the shear force is zero everywhere
- the section is a rectangle
> It holds for any section, provided sections stay plane and stress stays proportional to strain.

? A compressive load on a square column is moved off centre until it is a quarter of the width from the middle. Across the section there is now
- compression everywhere, evenly spread
+ compression on one face and tension on the other
- tension on both faces
- no stress on the face farthest from the load
> The limit for no tension is e = d/6. At d/4 the bending stress is larger than the direct stress, so the far face goes into tension.
:::

:::checklist What you can now do
- [ ] I can explain the neutral axis and why stress grows with distance from it.
- [ ] I can calculate I for rectangles, circles, boxes and tubes.
- [ ] I can find the neutral axis of a composite section and use the parallel-axis theorem.
- [ ] I can use σ = My/I and Z = I/y_max to find bending stress.
- [ ] I can choose a steel section from a table for strength, then check deflection and shear.
- [ ] I can derive deflections from EI δ'' = −M with the right boundary conditions.
- [ ] I can use the standard deflection formulas, superposition and a deflection limit.
- [ ] I can explain why I-sections, tubes and sandwich panels are efficient.
- [ ] I can find the web shear stress and say what shear does in a beam.
- [ ] I can add direct and bending stresses for an off-centre load.
:::

## Limits of the model

- Plane sections staying plane and small deflections are assumed; very deep, short beams need more.
- Shear deflection is ignored, which is fine for long slender beams but not for sandwich panels.
- The material is elastic. Beyond yield, a steel beam can carry more before it forms a "plastic hinge".
- A slender beam loaded on its strong axis can twist and buckle sideways. See the ideas of buckling in [Torsion and buckling](#eng.torsion).

:::recap
- Neutral axis through the centroid; stress \(\sigma = My/I\), greatest furthest from the axis.
- \(I = bd^3/12\) (rectangle), \(\pi d^4/64\) (circle); subtract holes; \(I = I_c + Ah^2\) to move axes.
- \(Z = I/y_{max}\), and \(\sigma_{max} = M/Z\). \(bd^2/6\) for a rectangle.
- Design: factored load for strength, unfactored load for deflection, then shear.
- \(EI\,\delta'' = -M\) with downward \(\delta\) and sagging \(M\). Cantilever tip \(PL^3/3EI\), \(wL^4/8EI\); simply supported \(PL^3/48EI\), \(5wL^4/384EI\).
- Put material far from the neutral axis; web carries the shear.
:::

:::links
- watch: [Strength of materials](https://efficientengineer.com/strength-of-materials/) · The Efficient Engineer · animated bending stress and second moment of area
- practise: [Second moments of area](https://engineeringstatics.org/Chapter_10.html) · Engineering Statics · an open textbook chapter with questions that mark themselves
- read: [Beam bending](https://www.doitpoms.ac.uk/tlplib/beam_bending/index.php) · DoITPoMS, University of Cambridge · interactive derivations and examples
- explore: [Section properties calculator](https://skyciv.com/free-moment-of-inertia-calculator/) · SkyCiv · check your I and Z for any shape
- read: [Beam analysis](https://mechanicalc.com/reference/beam-analysis) · MechaniCalc · tables of standard deflections
- practise: [Strength of materials questions](https://www.indiabix.com/civil-engineering/strength-of-materials/) · IndiaBIX · multiple-choice questions on bending [unofficial]

Links checked 23 December 2026.
:::

Next: [Torsion and buckling](#eng.torsion)

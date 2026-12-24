@chapter eng.manufacturing
@title Manufacturing processes
@level a2
@paper H404 section 7 · BTEC Unit 2 (B3) · First-year manufacturing
@time 9–11 hours
@summary A drawing is not a product until someone can make it. You will learn how materials are cast, formed, moulded, machined, joined and printed, how circuit boards and composites are built, and how to choose a process by shape, material, tolerance, quantity and cost.

:::why
The same bracket can be cast, pressed, machined or printed. One of those costs pennies at large quantities and another costs pounds. Choosing the process is part of the design: it fixes what shapes are possible, how accurate they are and what the material is like afterwards.
:::

## Before you start

You need materials from [Materials: structure and properties](#eng.materials), tolerances from [Engineering drawings and tolerances](#eng.drawings) and ranking from [Choosing a material](#eng.selection). Unit conversions are in [Units, dimensions and estimation](#eng.units).

:::try Warm-up
Q: (#eng.materials) Why can a thermoplastic be remoulded but a thermoset cannot?
A: A thermoplastic's chains are not cross-linked, so heat lets them slide. A thermoset is cross-linked by covalent bonds.
Q: (#eng.drawings) A hole is dimensioned \(20^{+0.021}_{0}\,\mathrm{mm}\). What are its limits?
A: 20.000 mm and 20.021 mm.
Q: (#eng.units) Convert \(3000\,\mathrm{mm^3}\) to \(\mathrm{cm^3}\).
A: \(1\,\mathrm{cm^3} = 1000\,\mathrm{mm^3}\), so \(3.0\,\mathrm{cm^3}\).
:::

## Four families of process

:::def Manufacturing process
A method that changes the shape, size, properties or assembly of material to make a part or product.
:::

| Family | What happens to the material | Examples |
|---|---|---|
| Shaping | made into shape without cutting it away: cast, formed or moulded | engine blocks, bottles, spanners |
| Removing | cut away from a larger piece | turned shafts, drilled holes |
| Joining | parts fixed together | welded frames, circuit boards |
| Adding | built up layer by layer | 3D prints |

Quantity matters as much as shape. A **one-off** is a single item. A **batch** is a set number, made together and then the machines change to something else. **Mass** or continuous production runs for a long time on the same item. These are compared in [Quality, cost and production](#eng.quality).

## Casting

:::def Casting
Pouring liquid material into a mould of the required shape, where it solidifies.
:::

Casting can make hollow and intricate shapes in one go. Its weakness is that metal shrinks as it freezes, and trapped gas or poor feeding leaves holes.

### Sand casting

:::note Sand casting
1. Pack damp sand around a **pattern** (a slightly oversized copy of the part) in two boxes; remove the pattern.
2. Place any **cores**, close the boxes and pour molten metal.
3. Break the sand away, cut off the runners and risers, and machine where needed.

- **Materials:** almost any metal, including cast iron and steel.
- **Products:** engine blocks, machine beds, pump bodies, manhole covers.
- **For:** cheap tooling, very large parts. **Against:** rough surface, poor tolerance, a new mould each time.
- **Quantity:** one-off to medium batches.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="Section through a two-part sand mould. The top box is the cope and the bottom box is the drag, meeting at the parting line. A pouring basin leads into a vertical sprue, then a runner that enters the bottom of the cavity. A sand core passes through the cavity to form a hole. An open riser rises from the top of the cavity."><rect class="fm2 s-ink sw1" x="30" y="62" width="280" height="68"/><rect class="fm2 s-ink sw1" x="30" y="130" width="280" height="68"/><path class="fp s-ink sw1" d="M54 62H94L84 74L80 148H140V108H206V62H230V108H248V162H68V74Z"/><rect class="f3 s-ink sw1" x="124" y="121" width="140" height="18"/><path class="ln dash" d="M16 130L30 130"/><path class="ln dash" d="M310 130L326 130"/><text class="tl" x="10" y="16">pouring basin</text><path class="ln-m thin" d="M50 22L70 58" marker-end="url(#ahs)"/><text class="tl" x="10" y="40">sprue</text><path class="ln-m thin" d="M34 51L68 92" marker-end="url(#ahs)"/><text class="tl" x="246" y="40">riser</text><path class="ln-m thin" d="M243 40L223 68" marker-end="url(#ahs)"/><text class="tl tb" x="276" y="96" text-anchor="middle">cope</text><text class="tl tb" x="276" y="180" text-anchor="middle">drag</text><text class="tl" x="170" y="222" text-anchor="middle">core</text><path class="ln-m thin" d="M170 208L176 134" marker-end="url(#ahs)"/><text class="tl" x="250" y="222" text-anchor="middle">casting cavity</text><path class="ln-m thin" d="M236 208L220 156" marker-end="url(#ahs)"/><text class="tl" x="70" y="222" text-anchor="middle">runner</text><path class="ln-m thin" d="M76 208L104 157" marker-end="url(#ahs)"/><text class="ts" x="170" y="252" text-anchor="middle">dashed: parting line</text></svg><figcaption>Section through a sand mould. Metal is poured into the basin, runs down the sprue and along the runner, and fills the cavity. The riser feeds metal back as the casting shrinks, and the core leaves a hole.</figcaption></figure>
:::

The **parting line** (also called the split line) is where the two halves of the mould meet, and it leaves a faint mark on the part, so designers put it where it does not spoil the look or a sealing face. A **sprue** carries metal down, a **runner** carries it across, and a **riser** is a reservoir that feeds the casting while it shrinks. A **core** is a shape of sand placed inside the cavity to leave a hole.

### Die casting

:::note Die casting
1. Close a two-part steel **die**, held shut by a machine.
2. Force molten metal into it under pressure.
3. Cool with water channels, open the die and push the part out with pins.

- **Materials:** low-melting metals such as aluminium, zinc and magnesium alloys.
- **Products:** gearbox housings, door handles, laptop frames, toy cars.
- **For:** smooth, accurate, thin-walled parts, fast cycle. **Against:** very expensive die; not for steel.
- **Quantity:** large batches and mass production.
:::

### Investment casting

:::note Investment (lost-wax) casting
1. Make wax copies of the part and join them to a wax "tree".
2. Dip the tree in ceramic slurry many times, then melt the wax out and fire the shell.
3. Pour metal into the hot shell and break it away.

- **Materials:** steels, nickel superalloys, titanium, jewellery metals.
- **Products:** jet-engine turbine blades, golf club heads, dental crowns.
- **For:** fine detail, good surface, no parting line. **Against:** many slow steps and costly.
- **Quantity:** small to medium batches of precise parts.
:::

### Designing for casting

Metal shrinks while it cools, so the pattern is made **oversize** by a shrinkage allowance.

:::eg A sand-cast aluminium bracket must be 250 mm long. The foundry gives a linear shrinkage allowance of 1.3%. How long is the pattern?
\(250 \times 1.013 = 253.25\,\mathrm{mm}\) [M1]

so make it **253.3 mm** long. [A1]

**Check.** The pattern is longer than the part, as it must be. Machined faces need an extra machining allowance too.
:::

Four features follow from how moulds work. They apply to injection moulding and die casting as well.

- **Draft angle:** walls lean slightly so that the part (or pattern) comes out without scraping.
- **Even wall thickness:** thick lumps cool last, shrink inwards and leave holes or sink marks.
- **Radii:** rounded inside corners let material flow and avoid stress concentrations.
- **Ribs** stiffen a thin wall without making it thick. Keep a rib to about half the wall thickness, so it does not cause a sink mark behind it.

:::html
<figure class="fig small"><svg viewBox="0 0 340 216" role="img" aria-label="Cross-section of a moulded tray with its open side up. The side walls lean outwards slightly: the draft angle. The floor and walls are the same thickness. A thinner rib stands on the floor. The inside corners are rounded. The part is ejected upwards, out of the mould."><path class="fm s-ink sw2" d="M70 52L82 140Q84 158 102 158H238Q256 158 258 140L270 52H258L246 138Q245 146 236 146H176V98Q176 92 171 92Q166 92 166 98V146H104Q95 146 94 138L82 52Z"/><path class="ln-m thin dash" d="M70 52L70 148"/><path class="c1 sw2" d="M322 120L322 62" marker-end="url(#ahs)"/><text class="tl" x="316" y="138" text-anchor="middle">eject</text><text class="tl" x="8" y="22">draft angle</text><path class="ln-m thin" d="M40 30L72 78" marker-end="url(#ahs)"/><text class="tl" x="171" y="40" text-anchor="middle">thin rib</text><path class="ln-m thin" d="M171 48L171 86" marker-end="url(#ahs)"/><text class="tl" x="170" y="198" text-anchor="middle">even wall thickness</text><path class="ln-m thin" d="M140 184L130 162" marker-end="url(#ahs)"/><path class="ln-m thin" d="M236 184L262 118" marker-end="url(#ahs)"/><text class="tl" x="34" y="198" text-anchor="middle">radius</text><path class="ln-m thin" d="M40 184L94 152" marker-end="url(#ahs)"/></svg><figcaption>Features that let a moulded or cast part come out of the mould without damage or sink marks.</figcaption></figure>
:::

### Where does a casting freeze last?

The last place to freeze is where shrinkage holes form. The thin parts freeze first. A useful estimate is **Chvorinov's rule**.

:::formula Chvorinov's rule
\[t = B\left(\frac{V}{A}\right)^2\]
\(t\) is the freezing time, \(V\) the volume, \(A\) the cooling surface area and \(B\) a constant for the metal and mould. \(V/A\) is called the **modulus** of the shape.
:::

:::proof Why the modulus is squared
To freeze, the metal must give out its heat, which is proportional to its mass and so to its volume: \(Q \propto V\).

The heat leaves through the surface into the sand. At first only the sand next to the metal is hot. As time passes the heat must travel through a growing layer of warm sand. The thickness \(x\) of that layer grows as \(\sqrt{t}\): the flow of heat is proportional to \(1/x\), and it is this flow that warms new sand, so \(\dfrac{dx}{dt} \propto \dfrac{1}{x}\), which gives \(x^2 \propto t\).

The heat stored in the warm sand is therefore \(Q \propto A\,x \propto A\sqrt{t}\).

Set the two equal at the moment of freezing: \(A\sqrt{t} \propto V\), so \(\sqrt{t} \propto V/A\) and \(t = B(V/A)^2\).
:::

A riser must stay liquid longer than the casting, so it needs a **larger** modulus. A common rule of thumb is at least 1.2 times the casting's.

:::eg A sand-cast plate is 200 mm × 100 mm × 20 mm. A cylindrical riser has its height equal to its diameter \(D\). Would a 40 mm riser do? Choose a suitable size.
**Plate.** \(V = 200 \times 100 \times 20 = 400\,000\,\mathrm{mm^3}\). \(A = 2(200 \times 100 + 200 \times 20 + 100 \times 20) = 52\,000\,\mathrm{mm^2}\). So \(V/A = 7.69\,\mathrm{mm}\). [M1] [A1]

**Riser** (all its faces cool). \(V = \dfrac{\pi D^3}{4}\), \(A = \pi D^2 + 2 \times \dfrac{\pi D^2}{4} = 1.5\pi D^2\), so \(V/A = \dfrac{D}{6}\). [M1]

**40 mm:** \(V/A = 6.67\,\mathrm{mm}\), less than the plate's. It freezes first and cannot feed. [A1]

**Choose.** \(D/6 \geq 1.2 \times 7.69\) gives \(D \geq 55.4\,\mathrm{mm}\). Use **60 mm**. [A1]

**Check.** \(V/A = 10\) mm, so the riser takes \((10/7.69)^2 = 1.69\) times as long to freeze as the plate.
:::

## Forming solid metal

:::def Forming
Changing the shape of a solid material by plastic deformation, without removing any of it.
:::

Metal can be formed **hot** (above its recrystallisation temperature, where it flows easily and stays soft) or **cold** (more accurate, better surface, but it work-hardens, as in [Materials](#eng.materials)).

:::note Forging
1. Heat a billet, a short solid block or bar of metal ready to be formed (or use it cold for small parts).
2. Squeeze it between dies with a hammer or press.
3. Trim off the thin **flash** that squeezes out.

- **Materials:** steels, aluminium and titanium alloys.
- **Products:** spanners, crankshafts, connecting rods, gear blanks (a **blank** is a piece roughly to shape, to be finished later).
- **For:** strong, tough parts, because the grain flows along the shape. **Against:** expensive dies; simpler shapes than casting.
- **Quantity:** batches to mass production.
:::

:::note Rolling
1. Heat a slab or use cold strip.
2. Pass it between turning rollers that squeeze it thinner and longer.
3. Repeat until the thickness or section is right.

- **Materials:** steels, aluminium, copper.
- **Products:** sheet, plate, rails, I-beams.
- **For:** very fast and continuous. **Against:** huge machines; only constant cross-sections.
- **Quantity:** mass production.
:::

:::note Extrusion
1. Put a heated billet in a strong container.
2. A ram pushes it through a shaped hole in a die.
3. Cool, straighten and cut the long bar to length.

- **Materials:** aluminium and copper alloys; also plastics.
- **Products:** window frames, heat sinks, pipes, seals.
- **For:** complex constant cross-sections from a cheap die. **Against:** the section cannot change along the length.
- **Quantity:** long runs.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 384" role="img" aria-label="Three processes. Extrusion: a ram pushes a billet through a shaped hole in a die, and a long bar of constant cross-section comes out. Forging: an upper die moves down and squeezes a hot billet against a lower die. Rolling: a thick strip passes between two rollers turning in opposite directions and leaves thinner and longer."><text class="tl tb" x="170" y="16" text-anchor="middle">extrusion</text><rect class="f2 s-ink sw1" x="50" y="30" width="150" height="12"/><rect class="f2 s-ink sw1" x="50" y="82" width="150" height="12"/><rect class="f3 s-ink sw1" x="60" y="42" width="18" height="40"/><rect class="fm s-ink sw1" x="78" y="42" width="122" height="40"/><rect class="f2 s-ink sw1" x="200" y="30" width="20" height="25"/><rect class="f2 s-ink sw1" x="200" y="69" width="20" height="25"/><rect class="fm s-ink sw1" x="220" y="55" width="90" height="14"/><path class="c1 sw2" d="M16 62L56 62" marker-end="url(#ahs)"/><text class="tl" x="30" y="110" text-anchor="middle">ram</text><path class="ln-m thin" d="M44 97L60 84" marker-end="url(#ahs)"/><text class="tl" x="140" y="112" text-anchor="middle">billet</text><text class="tl" x="232" y="112" text-anchor="middle">die</text><text class="tl" x="286" y="48" text-anchor="middle">product</text><text class="tl tb" x="170" y="138" text-anchor="middle">forging</text><path class="f2 s-ink sw1" d="M110 156L230 156L230 182L196 182L184 196L156 196L144 182L110 182Z"/><rect class="fr s-ink sw1" x="140" y="200" width="60" height="24"/><path class="f2 s-ink sw1" d="M110 228L144 228L156 224L184 224L196 228L230 228L230 244L110 244Z"/><path class="c1 sw2" d="M92 156L92 200" marker-end="url(#ahs)"/><text class="tl" x="276" y="172" text-anchor="middle">upper die</text><text class="tl" x="276" y="240" text-anchor="middle">lower die</text><text class="tl" x="276" y="214" text-anchor="middle">hot billet</text><path class="ln-m thin" d="M224 210L204 212" marker-end="url(#ahs)"/><text class="tl tb" x="34" y="270">rolling</text><circle class="f2 s-ink sw1" cx="180" cy="285" r="26"/><circle class="f2 s-ink sw1" cx="180" cy="351" r="26"/><path class="fm s-ink sw1" d="M60 303H161.2A26 26 0 0 0 180 311H290V325H180A26 26 0 0 0 161.2 333H60Z"/><path class="c2 sw2" d="M196 285A16 16 0 0 0 180 269" marker-end="url(#ahs)"/><path class="c2 sw2" d="M196 351A16 16 0 0 1 180 367" marker-end="url(#ahs)"/><path class="c1 sw2" d="M296 318L330 318" marker-end="url(#ahs)"/><text class="tl" x="92" y="295" text-anchor="middle">thick in</text><text class="tl" x="256" y="302" text-anchor="middle">thin out</text></svg><figcaption>Three ways to force solid metal into shape. Extrusion pushes it through a die, forging squeezes it between dies, and rolling thins it between rollers.</figcaption></figure>
:::

Forging matters for the structure inside. The **grain flow** of a forged part follows its shape, so cracks have to cross the grain and grow slowly. A part machined from bar has grain that is cut through at corners.

### Volume stays the same

Plastic deformation hardly changes the volume, which makes forming calculations easy.

:::eg A round aluminium billet, 150 mm in diameter and 500 mm long, is extruded into a bar of cross-section \(600\,\mathrm{mm^2}\). How long is the bar, and what is the extrusion ratio?
**Volume:** \(\pi \times 75^2 \times 500 = 8.84 \times 10^6\,\mathrm{mm^3}\) [M1]

**Length:** \(\dfrac{8.84 \times 10^6}{600} = 14\,700\,\mathrm{mm}\), about 14.7 m. [A1]

**Extrusion ratio** (billet area ÷ bar area): \(\dfrac{\pi \times 75^2}{600} = 29.5\) [A1]

**Check.** Area shrinks by 29.5 times, so length grows by 29.5: \(500 \times 29.5 = 14\,700\,\mathrm{mm}\). A real run leaves a short "butt" of billet in the container.
:::

## Pressing, punching and bending sheet

:::note Pressing (and punching)
1. Feed sheet metal over a die.
2. A punch comes down, cutting it (**punching** or **blanking**) or stretching it into a shape (**deep drawing**).
3. Strip the part off the punch and feed the next piece.

- **Materials:** thin sheet of steel, aluminium, brass.
- **Products:** car body panels, washers, drink cans, saucepans.
- **For:** seconds per part, consistent. **Against:** expensive matched dies.
- **Quantity:** large batches and mass production.
:::

:::note Bending (press brake)
1. Put the flat blank against a stop.
2. A long punch pushes it into a V-shaped die to the chosen angle.
3. Move to the next bend; the sheet springs back a little, so bend slightly past the angle.

- **Materials:** ductile sheet.
- **Products:** enclosures, brackets, ducting.
- **For:** simple tooling, any batch size. **Against:** only straight bends; sharp radii can crack the sheet.
- **Quantity:** one-off to large batches.
:::

**Bend radius** is a design feature of its own. A very sharp bend stretches the outer face so much that it cracks, especially in harder alloys. A common starting point is an inside radius no smaller than the sheet thickness, and the tool maker's data for the alloy gives the real minimum. Holes too close to a bend are pulled out of shape, so keep them clear of the bend.

### Punching force

Punching shears the metal all round the cut edge.

:::formula Punching (blanking) force
\[F = P\,t\,\tau\]
\(P\) is the length of the cut edge (the perimeter), \(t\) the sheet thickness and \(\tau\) the shear strength of the sheet.
:::

This is only *force = stress × area*. The metal that shears is the wall of the hole: a strip as long as the perimeter \(P\) and as high as the thickness \(t\), so its area is \(Pt\). It is not the area of the hole itself.

:::eg Can a 100 kN press punch a 30 mm diameter hole in 3 mm steel of shear strength 300 MPa?
**Perimeter:** \(\pi \times 30 = 94.2\,\mathrm{mm}\). Area sheared \(= 94.2 \times 3 = 283\,\mathrm{mm^2}\). [M1]

\(F = 283 \times 300 = 84\,800\,\mathrm{N} = 84.8\,\mathrm{kN}\) [M1] [A1]

**Decision.** Yes, but only with a margin of \(100/84.8 = 1.18\). A blunt punch raises the force, so keep it sharp or grind the punch face at a slight angle, which spreads the cut over its stroke. [B1]

**Check.** \(\mathrm{N\,mm^{-2} \times mm^2 = N}\).
:::

### The blank length of a bent part

A flat blank must be cut to the right length before bending. The inside of a bend is squashed and the outside is stretched. Somewhere between them lies the **neutral line**, whose length does not change.

:::def Neutral line
The line through a bent sheet whose length stays the same during bending. It lies a distance \(kt\) from the inside face, where \(k\) is usually between about 0.3 and 0.5.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="A sheet of thickness t bent through 90 degrees with inside radius R. A straight flange A runs horizontally, then a quarter circle, then a straight flange B upwards. A dashed neutral line runs inside the thickness, a distance k times t from the inner face."><path class="fm s-ink sw1" d="M60 140H200A40 40 0 0 0 240 100V26H260V100A60 60 0 0 1 200 160H60Z"/><path class="c1 sw2 dash" d="M60 148H200A48 48 0 0 0 248 100V26"/><path class="ln-m" d="M200 100L228 128" marker-end="url(#ahs)"/><circle class="fi" cx="200" cy="100" r="3"/><path class="ln-m thin dash" d="M200 100L200 134"/><path class="ln-m thin dash" d="M200 100L234 100"/><text class="tl" x="192" y="122" text-anchor="end">R</text><path class="ln thin" d="M42 140L42 160"/><path class="ln thin" d="M36 140L56 140"/><path class="ln thin" d="M36 160L56 160"/><text class="tl" x="24" y="154" text-anchor="middle">t</text><text class="tl" x="130" y="128" text-anchor="middle">flange A</text><text class="tl" x="290" y="60" text-anchor="middle">flange B</text><text class="tl" x="110" y="190" text-anchor="middle">neutral line</text><path class="ln-m thin" d="M120 176L134 153" marker-end="url(#ahs)"/><text class="tl" x="286" y="190" text-anchor="middle">bend arc</text><path class="ln-m thin" d="M272 176L246 140" marker-end="url(#ahs)"/></svg><figcaption>A 90° bend. The outside stretches and the inside is squashed; the neutral line between them keeps its length, so it sets the size of the flat blank.</figcaption></figure>
:::

:::formula Bend allowance
\[\mathrm{BA} = \theta\,(R + kt), \qquad \theta \text{ in radians}\]
\(R\) is the inside radius and \(t\) the thickness. For a 90° bend, \(\theta = \pi/2\). The blank length is the sum of the straight parts plus one BA for each bend.
:::

The formula is the length of an arc, \(s = r\theta\). The neutral line bends round the same centre as the inside face but lies \(kt\) further out, so its radius is \(r = R + kt\).

:::eg A U-shaped aluminium chassis has a base 150 mm wide and two sides 50 mm high (outside dimensions). It is 1.5 mm thick, with inside radius 2 mm and \(k = 0.40\). Find the flat blank width.
**Straight parts.** Each outside dimension includes the corner, which reaches \(R + t = 3.5\,\mathrm{mm}\) from the outer face. Base: \(150 - 2 \times 3.5 = 143\,\mathrm{mm}\). Each side: \(50 - 3.5 = 46.5\,\mathrm{mm}\). [M1]

**Bend allowance:** \(\dfrac{\pi}{2}(2 + 0.40 \times 1.5) = 4.08\,\mathrm{mm}\) [M1] [A1]

**Blank:** \(143 + 2 \times 46.5 + 2 \times 4.08 = 244.2\,\mathrm{mm}\) [A1]

**Check.** The blank is shorter than \(150 + 50 + 50 = 250\) mm, because the corners are cut off. Bend one trial piece and measure before cutting the whole batch.
:::

## Moulding plastics

:::def Moulding
Shaping a soft or liquid material, usually a polymer, with a mould that gives it its final form.
:::

:::note Injection moulding
1. Plastic granules drop from a **hopper** into a heated barrel, where a turning screw melts them.
2. The screw pushes forward and injects the melt into a closed steel mould.
3. The part cools, the mould opens and **ejector pins** push it out.

- **Materials:** most thermoplastics.
- **Products:** bottle caps, phone cases, storage boxes, gears, toys.
- **For:** very fast, accurate, complex shapes with almost no finishing. **Against:** a mould costs thousands of pounds and takes weeks to make.
- **Quantity:** mass production, usually thousands or millions.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Injection-moulding machine, from left to right: a clamp holds the moving half of the mould against the fixed half, with the cavity between them; a nozzle joins the mould to a heated barrel; inside the barrel a screw turns; plastic granules drop from a hopper into the barrel; a drive turns and pushes the screw."><rect class="fm s-ink sw1" x="12" y="98" width="30" height="30"/><rect class="f2 s-ink sw1" x="42" y="64" width="30" height="98"/><rect class="f1 s-ink sw1" x="72" y="64" width="22" height="98"/><rect class="fp s-ink sw1" x="66" y="98" width="12" height="30"/><path class="ln sw2" d="M78 113L94 113"/><path class="f3 s-ink sw1" d="M94 107L110 100L110 126L94 119Z"/><rect class="fp s-ink sw1" x="110" y="96" width="168" height="34"/><path class="ln sw3" d="M114 113L278 113"/><path class="ln sw2" d="M116 100l10 26M132 100l10 26M148 100l10 26M164 100l10 26M180 100l10 26M196 100l10 26M212 100l10 26M228 100l10 26M244 100l10 26M260 100l10 26"/><rect class="fr s-ink sw1" x="116" y="86" width="26" height="10"/><rect class="fr s-ink sw1" x="116" y="130" width="26" height="10"/><rect class="fr s-ink sw1" x="150" y="86" width="26" height="10"/><rect class="fr s-ink sw1" x="150" y="130" width="26" height="10"/><rect class="fr s-ink sw1" x="184" y="86" width="26" height="10"/><rect class="fr s-ink sw1" x="184" y="130" width="26" height="10"/><path class="f2 s-ink sw1" d="M230 52L274 52L258 96L246 96Z"/><rect class="fm s-ink sw1" x="278" y="92" width="46" height="42"/><text class="tl" x="252" y="38" text-anchor="middle">hopper</text><text class="tl" x="150" y="62" text-anchor="middle">heaters</text><path class="ln-m thin" d="M150 68L150 82" marker-end="url(#ahs)"/><text class="tl" x="301" y="154" text-anchor="middle">drive</text><text class="tl" x="8" y="24">moving half</text><path class="ln-m thin" d="M46 30L52 60" marker-end="url(#ahs)"/><text class="tl" x="78" y="46">fixed half</text><path class="ln-m thin" d="M84 55L84 62" marker-end="url(#ahs)"/><text class="tl" x="8" y="186">clamp</text><path class="ln-m thin" d="M24 172L24 132" marker-end="url(#ahs)"/><text class="tl" x="84" y="204" text-anchor="middle">cavity</text><path class="ln-m thin" d="M82 190L72 134" marker-end="url(#ahs)"/><text class="tl" x="130" y="176" text-anchor="middle">nozzle</text><path class="ln-m thin" d="M120 162L102 126" marker-end="url(#ahs)"/><text class="tl" x="212" y="176" text-anchor="middle">screw in barrel</text><path class="ln-m thin" d="M210 162L210 134" marker-end="url(#ahs)"/></svg><figcaption>An injection-moulding machine. The turning screw melts and meters the plastic, then pushes forward like a plunger to fill the closed mould.</figcaption></figure>
:::

:::note Blow moulding
1. Extrude or injection-mould a hollow tube of hot plastic (a **parison** or preform).
2. Close a mould around it.
3. Blow air in so that it presses against the mould walls; cool and open.

- **Materials:** PET, HDPE, polypropylene.
- **Products:** bottles, containers, fuel tanks.
- **For:** hollow shapes cheaply and fast. **Against:** wall thickness is uneven; needs a mould.
- **Quantity:** mass production.
:::

:::note Compression moulding
1. Put a measured charge of material into a heated open mould.
2. Close the mould under pressure; the material flows to fill it.
3. Hold until it cures, then open and trim the flash.

- **Materials:** thermosets and rubbers, also some composites.
- **Products:** electrical plugs and sockets, seals, pan handles, car parts.
- **For:** cheaper tooling than injection; strong thick parts. **Against:** slow cure, flash to trim.
- **Quantity:** batches to large runs.
:::

:::note Rotational moulding
1. Put plastic powder in a hollow mould.
2. Heat the mould while turning it about two axes, so the powder melts and coats the inside.
3. Cool while still turning, then open.

- **Materials:** mostly polyethylene.
- **Products:** water tanks, kayaks, bins, traffic cones, play equipment.
- **For:** large seamless hollow parts with cheap moulds. **Against:** long cycle; few materials.
- **Quantity:** small to medium batches.
:::

:::note Vacuum forming
1. Clamp a thermoplastic sheet above a mould and heat it until it sags.
2. Raise the mould into the sheet and pump out the air between them.
3. Let it cool, release and trim.

- **Materials:** thermoplastic sheet (HIPS, ABS, PETG).
- **Products:** packaging trays, bath panels, fridge liners, school-workshop shells.
- **For:** cheap simple moulds (MDF or plaster), quick to make. **Against:** walls thin where stretched; only open shapes with draft; trimming needed.
- **Quantity:** one-off to batches.
:::

:::warn Vacuum forming is not for thick or closed parts
Atmospheric pressure is at most about 101 kPa, and a heated sheet thins as it stretches. Vacuum forming cannot give you a solid gear, a screw boss (a raised pillar that takes a screw) or a closed box.
:::

### Clamping force and cooling

The melt pushes the two halves of the mould apart. The machine must hold them shut.

:::eg A phone case has a projected area of 150 mm × 75 mm and the average pressure in the cavity is 35 MPa. Which machine is needed for one cavity, and for a four-cavity mould? Machines are available at 500, 1000, 2000 and 3000 kN.
**Projected area:** \(150 \times 75 = 11\,250\,\mathrm{mm^2}\).

**Force:** \(11\,250 \times 35 = 394\,000\,\mathrm{N} = 394\,\mathrm{kN}\) [M1] [A1]

Four cavities: \(4 \times 394 = 1575\,\mathrm{kN}\) [A1]

**Decision.** A **500 kN** machine for one cavity and a **2000 kN** machine for four. [B1]

**Check.** Four cavities make four cases per cycle but need a bigger machine and a costlier mould: worthwhile only at high volume.
:::

Cooling usually takes most of an injection cycle, and cooling time grows roughly with the **square** of wall thickness. There are two reasons, and they multiply. A wall twice as thick holds twice the heat. That heat also has twice as far to travel to the cold mould, so it flows at half the rate. Twice the heat at half the rate takes four times as long. Going from a 2 mm to a 3 mm wall makes cooling about \((3/2)^2 = 2.25\) times longer. That is another reason for thin, even walls with ribs.

## Machining

:::def Machining
Removing material from a workpiece with a cutting tool (or an energy beam or jet) to make the required shape.
:::

Machining is accurate and flexible, needs little tooling and works on most materials. It wastes material and takes time.

| Process | What moves | Makes |
|---|---|---|
| Turning (lathe) | the work spins; the tool feeds | shafts, bushes, threads |
| Milling | a multi-tooth cutter spins; the table feeds | flats, slots, pockets |
| Drilling | a drill spins and is pushed in | round holes |
| Grinding | an abrasive wheel | very accurate, smooth surfaces, hard metals |

:::html
<figure class="fig small"><svg viewBox="0 0 340 318" role="img" aria-label="Two machines. Turning on a lathe: a chuck grips a cylinder that rotates, and a pointed tool moves along its length, cutting a smaller diameter. Milling: a rotating cutter on a vertical spindle cuts a step in a block clamped to a table that moves sideways underneath."><text class="tl tb" x="170" y="16" text-anchor="middle">turning (lathe)</text><rect class="f2 s-ink sw1" x="28" y="36" width="34" height="84"/><path class="fm s-ink sw1" d="M62 56L170 56L170 64L262 64L262 92L170 92L170 100L62 100Z"/><path class="c2 sw2" d="M279.2 53.3A9 26 0 1 1 279.2 102.7" marker-end="url(#ahs)"/><path class="f3 s-ink sw1" d="M170 101L182 118L170 132L158 118Z"/><path class="c1 sw2" d="M148 144L96 144" marker-end="url(#ahs)"/><text class="tl" x="45" y="138" text-anchor="middle">chuck</text><text class="tl" x="212" y="46" text-anchor="middle">work turns</text><text class="tl" x="188" y="126">tool</text><text class="tl" x="122" y="160" text-anchor="middle">feed</text><text class="tl tb" x="170" y="184" text-anchor="middle">milling</text><rect class="f2 s-ink sw1" x="158" y="196" width="24" height="26"/><rect class="f3 s-ink sw1" x="152" y="222" width="36" height="36"/><path class="ln thin" d="M158 222l8 36M170 222l8 36"/><path class="c2 sw2" d="M196.7 213.1A30 9 0 0 1 143.3 213.1" marker-end="url(#ahs)"/><path class="fm s-ink sw1" d="M70 242L152 242L152 258L266 258L266 280L70 280Z"/><rect class="f2 s-ink sw1" x="52" y="280" width="236" height="14"/><path class="c1 sw2" d="M136 306L196 306" marker-end="url(#ahs)"/><text class="tl" x="206" y="206">cutter turns</text><text class="tl" x="110" y="266" text-anchor="middle">work</text><text class="tl" x="252" y="310" text-anchor="middle">table feeds</text></svg><figcaption>In turning, the work spins and the tool feeds along it. In milling, the cutter spins and the table feeds the work past it.</figcaption></figure>
:::

:::note Turning
1. Clamp the work in a **chuck** (and support a long bar with a tailstock).
2. Spin it and bring a single-point tool to the set depth of cut.
3. Feed the tool along (for a diameter) or across (to face an end); repeat in passes, finishing with a light cut.

- **Materials:** most metals and plastics, and wood on a wood lathe.
- **Products:** shafts, pins, bushes, pulleys, threaded parts.
- **For:** accurate round parts and good finish. **Against:** only shapes of rotation; long thin work bends away from the tool.
- **Quantity:** one-off by hand; thousands on CNC (computer-controlled, see below) lathes.
:::

:::note Milling
1. Clamp the work on the table in a vice or fixture (a device that holds it in place, see below).
2. Spin a cutter with several teeth at the calculated speed.
3. Move table or cutter along a path, taking the material away a layer at a time.

- **Materials:** metals, plastics, wood, composites.
- **Products:** machine brackets, engine faces, moulds and dies, slots and pockets.
- **For:** almost any shape, especially with several CNC axes. **Against:** slow and wasteful for large volumes of material; inside corners keep the radius of the cutter.
- **Quantity:** one-off to medium batches.
:::

:::note Drilling
1. Mark the centre or use a jig (a guide that positions the work and the tool, see below), and clamp the work.
2. Spin the drill and feed it in, easing off to clear chips (swarf).
3. Deburr (remove the sharp rough edges); **ream** for an accurate diameter or **tap** for a thread.

- **Materials:** most solids.
- **Products:** bolt and rivet holes in frames, plates and boards.
- **For:** quick and cheap. **Against:** a drilled hole is only roughly to size and can wander.
- **Quantity:** any.
:::

:::note Grinding
1. Dress the abrasive wheel so that it is true and sharp.
2. Spin it fast and bring the work against it with a very shallow cut, with coolant.
3. Pass repeatedly until the size and finish are reached.

- **Materials:** hardened steels, carbides, ceramics and glass, as well as softer metals.
- **Products:** bearing journals, gauge blocks, tool edges, gear teeth.
- **For:** very fine tolerance and surface, even on hard material. **Against:** slow, removes little and can overheat the surface.
- **Quantity:** finishing step at any quantity.
:::

A workshop guard stays in place, chuck keys come out before the machine starts, and long hair and loose sleeves are tied back: rotating work and cutters catch things.

### Cutting speed, feed and time

:::def Cutting speed
The speed at which the cutting edge moves relative to the surface being cut, usually in metres per minute.
:::

:::formula Cutting speed and spindle speed
\[v = \pi D N \qquad N = \frac{v}{\pi D}\]
\(D\) is the diameter **in metres** (the work in turning, the tool in drilling and milling), \(N\) in rev/min and \(v\) in m/min.
:::

In one turn a point on the surface travels one circumference, \(\pi D\). In \(N\) turns, which is one minute, it travels \(\pi D N\).

The right cutting speed depends on the pair of work and tool materials. Too fast wears the tool out; too slow wastes time and can tear the surface. The tool maker's data gives it.

:::formula Time for a turning or drilling pass
\[t = \frac{L}{f N}\]
\(L\) is the length the tool travels (mm), \(f\) the **feed** per revolution (mm) and \(N\) in rev/min, so \(t\) is in minutes. In milling, the table feed is \(f_z z N\) mm/min, with \(f_z\) the feed per tooth and \(z\) the number of teeth.
:::

The tool moves \(f\) millimetres in each turn and there are \(N\) turns a minute, so it moves at \(fN\) mm/min. Time is distance divided by speed. A milling cutter with \(z\) teeth moves on by \(f_z\) for each tooth, so by \(f_z z\) in each turn.

:::eg A 40 mm diameter mild steel bar is to be turned down to 34 mm over 200 mm. The data sheet gives a cutting speed of 30 m/min for a high-speed steel tool. The lathe has speeds of 150, 225, 340 and 500 rev/min. Use a feed of 0.20 mm/rev and a depth of cut of 1 mm. Choose a speed and find the machining time.
**Speed:** \(N = \dfrac{30}{\pi \times 0.040} = 239\,\mathrm{rev\,min^{-1}}\) [M1]

Choose **225 rev/min**, the nearest speed that does not exceed it. [A1]

**Passes:** the radius must fall by \((40 - 34)/2 = 3\,\mathrm{mm}\), so 3 passes of 1 mm. [B1]

**Time per pass:** \(t = \dfrac{200}{0.20 \times 225} = 4.44\,\mathrm{min}\) [M1]

**Total:** \(3 \times 4.44 = 13.3\,\mathrm{min}\) [A1]

**Check.** The real cutting speed is \(\pi \times 0.040 \times 225 = 28.3\,\mathrm{m\,min^{-1}}\), just under the advised value. A carbide tool at 120 m/min could use about 955 rev/min and take a quarter of the time.
:::

Cutting also uses power, because every cubic millimetre removed takes energy.

:::eg In the turning job above, estimate the cutting power if removing \(1\,\mathrm{mm^3}\) of this steel takes about 3 J.
Here \(d\) is the depth of cut. Each minute a strip with cross-section \(f \times d\) and length \(v\) (in mm) is peeled off, so its volume is \(vfd\).

**Material removal rate:** \(v \times f \times d = 28\,300 \times 0.20 \times 1 = 5660\,\mathrm{mm^3\,min^{-1}}\), with \(v\) in mm/min. [M1]

**Power:** \(\dfrac{3 \times 5660}{60} = 283\,\mathrm{W}\) [M1] [A1]

**Check.** A school lathe with a motor of about 1 kW has plenty of power in hand. A heavier cut multiplies the power in proportion.
:::

:::eg A 50 mm diameter face mill with 4 teeth cuts aluminium at 100 m/min with a feed of 0.10 mm per tooth. The cutter must travel 350 mm, including run-in. How long does the pass take?
\(N = \dfrac{100}{\pi \times 0.050} = 637\,\mathrm{rev\,min^{-1}}\) [M1]

**Table feed:** \(0.10 \times 4 \times 637 = 255\,\mathrm{mm\,min^{-1}}\) [M1]

**Time:** \(\dfrac{350}{255} = 1.37\,\mathrm{min}\), about 82 s. [A1]

**Check.** Ten minutes would be too slow and one second far too fast, so the units are probably right.
:::

### Cutting with beams and jets

:::note Laser cutting
1. Send the 2D drawing to the machine and fix the sheet flat.
2. A lens focuses the beam to a tiny spot that melts or vaporises the material.
3. A gas jet blows the molten material out as the head follows the path.

- **Materials:** thin steel, many plastics, wood and card. Some plastics, such as PVC, give off harmful fumes and must not be cut.
- **Products:** enclosure blanks, brackets, signs, model parts.
- **For:** narrow, accurate cut, no tooling. **Against:** heat-affected edge; thick or very reflective metal is harder.
- **Quantity:** one-off to medium batches.
:::

:::note Plasma cutting
1. Clamp the metal and connect it to the electrical circuit.
2. An electric arc turns a jet of gas into plasma, hot enough to melt the metal.
3. The fast jet blows the melt away as the torch moves.

- **Materials:** electrically conducting metals only.
- **Products:** thick plate parts for frames, ships and ducting.
- **For:** fast on thick metal, cheaper than a large laser. **Against:** wider, rougher cut and more heat.
- **Quantity:** one-off to batches.
:::

:::note Water-jet cutting
1. Support the sheet over a water tank.
2. Pump water to a very high pressure and force it through a tiny nozzle, usually carrying abrasive grit.
3. The jet wears a narrow slot as the head follows the path.

- **Materials:** almost anything, including stone, glass, composites and titanium.
- **Products:** tiles, gaskets, aircraft panels, decorative inlays.
- **For:** no heat damage and thick sections. **Against:** slower; the edge can taper; wet parts.
- **Quantity:** one-off to batches.
:::

All three follow a path from a computer file and need no special tool for each shape, so they suit one-offs and small batches.

:::eg Spot the error: a student finds the cutting speed for a 50 mm bar turning at 400 rev/min.
Line 1: \(D = 50\,\mathrm{mm}\), \(N = 400\,\mathrm{rev\,min^{-1}}\)

Line 2: \(v = \pi D N = \pi \times 50 \times 400\)

Line 3: \(v = 62\,800\,\mathrm{m\,min^{-1}}\)

**Line 2 is the error:** the diameter was left in mm in a formula that needs metres. The method is wrong in units, so this earns [M0] and the answer [A0]. A cutting speed over 60 km per minute is impossible.

Correct working: \(v = \pi \times 0.050 \times 400\) [M1]

\(= 62.8\,\mathrm{m\,min^{-1}}\) [A1]

Check: this is a sensible speed for a carbide tool on steel.
:::

## Joining

:::def Welding
Joining materials by melting the edges of the parts themselves (the base material), usually with added filler, so that they solidify as one piece.
:::

:::def Brazing and soldering
Joining with a filler that melts below the base metals' melting point and is drawn into the gap. In **brazing** the filler melts above 450 °C, in **soldering** below 450 °C. The base metals do not melt.
:::

:::warn Brazing is not welding
In welding the parts melt and mix. In brazing and soldering only the filler melts. That is why brazing can join different metals, and why it distorts less.
:::

| Method | How | Typical use | For / against |
|---|---|---|---|
| Arc welding (MIG, TIG) | electric arc melts edges and filler | steel and aluminium frames | strong; heat distorts; needs skill |
| Spot (resistance) welding | current through overlapping sheets melts a spot | car bodies | fast, automated; only sheet |
| Brazing | filler above 450 °C | bicycle lugs, carbide tool tips | joins unlike metals; weaker than a good weld |
| Soldering | filler below 450 °C | electronics, copper water pipes | low heat; low strength |
| Adhesive | polymer that sets | panels, composites, glass | spreads load, seals; surfaces must be clean; weak in peel and heat |
| Bolts and screws | clamping with threads | anything to be taken apart | removable; holes weaken parts |
| Rivets | a pin deformed to clamp | aircraft skins, ducting | permanent, no heat; one side or two |

**Temporary** joints (bolts, screws) can be undone without damage. **Permanent** joints (welds, rivets, adhesives) cannot. Repair and recycling favour temporary ones.

The metal next to a weld does not melt, but it gets hot enough to change.

:::def Heat-affected zone (HAZ)
The region of base metal next to a weld whose structure and properties have been altered by the heat, without melting.
:::

In work-hardened or heat-treated alloys, the HAZ can be **weaker** than the metal elsewhere. Welded 6082-T6 aluminium loses much of its strength there, so designers move welds away from the most stressed places or heat-treat afterwards.

:::eg Two flat strips, 25 mm wide, are bonded with a 20 mm overlap using an epoxy of shear strength 15 MPa. With a safety factor of 3, what load may the joint carry?
**Bonded area:** \(25 \times 20 = 500\,\mathrm{mm^2}\). [M1]

**Failure load:** \(500 \times 15 = 7500\,\mathrm{N}\). [M1]

**Working load:** \(7500 / 3 = 2500\,\mathrm{N}\) [A1]

**Check.** Glue is strong in shear and weak in peel, so the joint must not let the ends lift. Doubling the overlap does **not** double the strength, because the stress piles up at the two ends.
:::

## Additive manufacturing

:::def Additive manufacturing
Building a part layer by layer from a digital model, adding material only where it is needed. Also called 3D printing.
:::

| Type | How | Good for | Limits |
|---|---|---|---|
| Material extrusion (FDM/FFF) | a heated nozzle lays molten filament | cheap prototypes, jigs | visible layers; weaker between layers; supports |
| Vat polymerisation (SLA) | light cures liquid resin | fine detail | brittle resins; messy washing and curing |
| Powder bed fusion (SLS, metal) | a laser fuses layers of powder | strong nylon or metal parts, complex shapes | expensive machines; powder handling |

Use it for one-offs, prototypes, custom parts and shapes that cannot be moulded or cut, such as internal channels or lattices. Do not use it where thousands are needed quickly: each part takes hours.

### Volume, filament and time

A slicer program splits the model into layers. The outer **shell** is solid; the inside is filled with a pattern, the **infill**, at a chosen percentage; **supports** hold overhangs and are thrown away.

:::eg A bracket has a total volume of 24 cm³, of which 8 cm³ is solid shell and 16 cm³ is interior printed at 20% infill. Supports add 2 cm³. Filament diameter is 1.75 mm, density \(1.24\,\mathrm{g\,cm^{-3}}\). Find the length and mass of filament, and the time at a flow of \(8\,\mathrm{mm^3\,s^{-1}}\).
**Plastic used:** \(8 + 0.20 \times 16 + 2 = 13.2\,\mathrm{cm^3} = 13\,200\,\mathrm{mm^3}\) [M1] [A1]

**Filament area:** \(\pi \times 0.875^2 = 2.405\,\mathrm{mm^2}\).

**Length:** \(\dfrac{13\,200}{2.405} = 5490\,\mathrm{mm} = 5.49\,\mathrm{m}\) [M1] [A1]

**Mass:** \(13.2 \times 1.24 = 16.4\,\mathrm{g}\) [B1]

**Time:** \(\dfrac{13\,200}{8} = 1650\,\mathrm{s}\), about 28 minutes. [B1]

**Check.** Using the full 24 cm³ would have overstated the plastic by 80%. Infill and supports must both be counted.
:::

## Composites and wood

A composite is made *in the shape of the part*: the fibres and resin are placed and cured together. You met composites in [Materials](#eng.materials).

| Method | Steps | Products |
|---|---|---|
| Hand lay-up | brush resin into layers of glass mat in an open mould; roll out air; cure | boat hulls, kayaks, repairs |
| Vacuum bagging | cover the lay-up with a film and pump out the air, squeezing out spare resin and bubbles | stronger, lighter panels |
| Prepreg and autoclave | fibres pre-soaked with resin are laid up and cured under heat and pressure | racing cars, aircraft parts |
| Filament winding | resin-wet fibres wound onto a rotating former (a shape to wind on; see below) | pressure vessels, pipes |
| Pultrusion | fibres pulled through resin and a heated die | constant sections: ladders, rails |

:::eg A GFRP panel is laid up with 4 layers of glass mat at \(450\,\mathrm{g\,m^{-2}}\), with 2 g of resin for every 1 g of glass. Take densities of glass \(2550\,\mathrm{kg\,m^{-3}}\) and polyester resin \(1200\,\mathrm{kg\,m^{-3}}\). Estimate the thickness and the fibre volume fraction.
**Per square metre:** glass \(4 \times 450 = 1800\,\mathrm{g}\); resin 3600 g. [M1]

**Volumes:** glass \(1.8/2550 = 7.06 \times 10^{-4}\,\mathrm{m^3}\); resin \(3.6/1200 = 3.00 \times 10^{-3}\,\mathrm{m^3}\). [M1]

**Thickness.** The total volume is
\[7.06 \times 10^{-4} + 3.00 \times 10^{-3} = 3.71 \times 10^{-3}\,\mathrm{m^3}\]
spread over \(1\,\mathrm{m^2}\), so the thickness is \(3.71 \times 10^{-3}\,\mathrm{m} = 3.71\,\mathrm{mm}\). [A1]

**Fibre volume fraction** is glass volume \(\div\) total volume:
\[\frac{7.06 \times 10^{-4}}{3.71 \times 10^{-3}} = 0.19\]
[A1]

**Check.** Hand lay-up gives a low fibre fraction. Vacuum bagging removes resin, raising the fraction and making a thinner, lighter, stiffer panel.
:::

Wood cannot be melted, so it is cut (sawing, routing, turning), joined (screws, glued joints) or **laminated**: thin strips are glued together while held against a curved **former** (a solid shape they are bent round, see below), and keep the curve when the glue sets. Steam bending softens solid wood for the same purpose. Manufactured boards (plywood, MDF) give large flat, stable sheets.

| Wood process | How it works | Products | Watch for |
|---|---|---|---|
| Sawing and planing | a toothed blade cuts to size; a rotating cutter smooths the faces | boards, frames | wood splits and tears if cut the wrong way across the grain |
| Routing | a fast spinning cutter follows a guide, template or CNC path | grooves, shaped edges, joints | too slow a feed burns the wood |
| Turning | the wood spins on a lathe and a hand-held or guided tool shapes it | table legs, bowls, handles | round shapes only |
| Laminating | glued veneers (thin sheets of wood) are pressed on a former until the glue sets | chair backs, curved beams | slow: the former is busy until the glue sets |
| Steam bending | steam softens the wood (a common rule of thumb is up to an hour for each 25 mm of thickness); it is clamped to a former and dried | chair hoops, boat ribs | springs back a little; some wood cracks |

Wood has no single strength. It is several times stronger along the grain than across it, so a part is cut with the grain along its longest or most heavily loaded direction. Wood also swells across the grain in damp air and shrinks in dry air. A wide solid panel therefore needs room to move, while plywood and MDF stay nearly the same size.

A plain glued butt joint on the end of a board is weak, because glue holds end grain poorly. A **mortise and tenon**, **dowel** or **finger joint** gives a larger glued area on the sides of the grain, and the shape itself locks the parts.

:::eg A chair back 18 mm thick is laminated from 1.5 mm veneers on a former. How many layers are needed, and why do thin layers help?
\(18 / 1.5 = 12\) layers [B1]

Each thin veneer bends to a tighter radius without cracking, and the glue lines lock the shape. [B1]

**Check.** \(12 \times 1.5 = 18\,\mathrm{mm}\). In a bent lamination the grain usually runs along the curve in every layer. Plywood instead crosses the grain of neighbouring layers to stay flat.
:::

## Electronics assembly

A **printed circuit board** (PCB) is an insulating sheet, commonly glass-fibre epoxy called FR-4, with thin copper **tracks** that connect the parts. A photographic process protects the wanted copper while the rest is etched away; holes are drilled; a **solder mask** coats the tracks except at the **pads**, and a printed legend labels the parts.

:::def Surface-mount technology (SMT)
Assembling a circuit by soldering components directly onto pads on the surface of the board, without leads passing through holes.
:::

| | Through-hole | Surface-mount |
|---|---|---|
| Fixing | leads through drilled holes | pads on the surface |
| Size | larger | much smaller; both sides |
| Assembly | by hand or wave soldering (the board's underside passes over a wave of molten solder) | automated |
| Use | large connectors, power parts, school kits | almost all modern electronics |

:::steps
1. **Print solder paste:** a metal **stencil** with openings over the pads is placed on the board and a squeegee pushes paste (tiny solder balls in flux) through.
2. **Pick-and-place:** a machine picks each component from a reel or tray with a vacuum nozzle, checks it by camera and places it on the paste.
3. **Reflow:** the board passes through an oven whose zones heat it on a controlled profile until the solder melts and then freezes.
4. **Inspect:** automated optical inspection (cameras) and sometimes X-ray for hidden joints, then electrical testing.
:::

:::def Reflow soldering
Melting solder paste already on the board, in an oven with a controlled temperature profile, so that it forms joints and then solidifies.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 362" role="img" aria-label="Four stages in order: 1 print solder paste through a stencil, 2 pick and place the components, 3 reflow in an oven, 4 inspect. Below, a graph of board temperature against time: a preheat ramp to about 150 degrees, a slow soak to about 180 degrees, a rise to a peak of about 245 degrees above the 217 degree melting line, then cooling."><rect class="f1 s-acc sw2" x="14" y="10" width="138" height="52"/><text class="tl tb" x="83" y="31" text-anchor="middle">1 print paste</text><text class="ts" x="83" y="50" text-anchor="middle">(stencil)</text><rect class="f1 s-acc sw2" x="188" y="10" width="138" height="52"/><text class="tl tb" x="257" y="31" text-anchor="middle">2 place parts</text><text class="ts" x="257" y="50" text-anchor="middle">(pick-and-place)</text><rect class="f1 s-acc sw2" x="188" y="92" width="138" height="52"/><text class="tl tb" x="257" y="113" text-anchor="middle">3 reflow</text><text class="ts" x="257" y="132" text-anchor="middle">(oven)</text><rect class="f1 s-acc sw2" x="14" y="92" width="138" height="52"/><text class="tl tb" x="83" y="113" text-anchor="middle">4 inspect</text><text class="ts" x="83" y="132" text-anchor="middle">(camera)</text><path class="ln sw2" d="M154 36L184 36" marker-end="url(#ahs)"/><path class="ln sw2" d="M257 64L257 88" marker-end="url(#ahs)"/><path class="ln sw2" d="M186 118L156 118" marker-end="url(#ahs)"/><path class="ax" d="M50 334L330 334" marker-end="url(#ahs)"/><path class="ax" d="M50 334L50 160" marker-end="url(#ahs)"/><path class="c1 sw2" d="M50 319L110 244L190 226L230 187L250 187L315 298"/><path class="ln-m thin dash" d="M50 203.8L318 203.8"/><text class="ts" x="64" y="196.8">217 °C: melts</text><text class="ts" x="118" y="298" text-anchor="middle">preheat</text><text class="ts" x="150" y="268" text-anchor="middle">soak</text><text class="ts" x="240" y="179" text-anchor="middle">peak 245 °C</text><text class="ts" x="306" y="230" text-anchor="middle">cooling</text><text class="tl" x="58" y="170">T / °C</text><text class="tl" x="318" y="352" text-anchor="middle">time</text><path class="ln thin" d="M46 274L50 274"/><text class="ts" x="44" y="278" text-anchor="end">100</text><path class="ln thin" d="M46 214L50 214"/><text class="ts" x="44" y="218" text-anchor="end">200</text></svg><figcaption>A surface-mount line and the oven temperature a board sees. The solder paste melts above about 217 °C for lead-free SAC solder (tin, silver and copper), then freezes into joints.</figcaption></figure>
:::

The profile has a reason at each stage. **Preheat** warms the board without thermal shock. The **soak** lets large and small parts reach the same temperature and lets the flux clean the metal. The **reflow** peak melts the solder for a short time only, so components are not damaged. **Cooling** freezes the joints.

:::eg A board has 240 components. One pick-and-place machine places 20 000 per hour, the stencil printer takes 25 s a board and the oven can take a board every 20 s. How many boards per hour does the line make, and what is the effect of a second placement machine?
**Placement:** \(240 / 20\,000 \times 3600 = 43.2\,\mathrm{s}\) a board. [M1] [A1]

The slowest step sets the pace (the **bottleneck**): \(3600 / 43.2 = 83\) boards an hour. [A1]

With two machines, each places half: 21.6 s. The printer (25 s) is now slowest: \(3600 / 25 = 144\) boards an hour. [M1] [A1]

**Check.** Doubling the placement did not double the output, because the bottleneck moved.
:::

## CNC, robots, jigs and fixtures

:::def CNC (computer numerical control)
Control of a machine tool by a program of coded instructions that sets the positions, speeds and feeds of its axes.
:::

:::def CAM (computer-aided manufacture)
Software that turns a CAD model into tool paths and machine instructions, after you choose the tools and settings.
:::

A CNC program is a list of moves, often in **G-code**. A few lines:

| Line | Meaning |
|---|---|
| `G00 X0 Y0` | move rapidly to the start, without cutting |
| `G01 X50 Y0 F200` | cut in a straight line to (50, 0) at 200 mm/min |
| `G02 X60 Y10 R10` | cut a clockwise arc of radius 10 mm |

The chain is **CAD → CAM → CNC**: model, plan, machine. CNC gives repeatable accuracy and runs unattended, but setting up takes skill, and a wrong program crashes the tool into the work.

A **robot** is a programmable machine with several joints that can be re-taught new tasks: welding, painting, loading machines, packing. It suits repeated, heavy or dangerous work.

:::def Jig
A device that holds a workpiece and also guides the tool, so that every part is machined in the same place without marking out.
:::

:::def Fixture
A device that holds and locates a workpiece firmly and repeatably while it is worked on, without guiding the tool.
:::

:::def Former
A shape that a material is bent or laid over to give it that shape.
:::

:::eg A batch needs four holes drilled in each plate. Marking out by hand takes 6 minutes a plate; with a drilling jig it takes 1.5 minutes. The jig costs £90 and labour costs £20 an hour. After how many plates has the jig paid for itself?
**Saving per plate:** \(4.5\,\mathrm{min} = \dfrac{4.5}{60} \times 20 = £1.50\). [M1] [A1]

**Number:** \(90 / 1.50 = 60\) plates. [A1]

**Decision.** A batch of more than 60 justifies it. A jig also makes the holes match from part to part, which is worth money in assembly.
:::

## Design for manufacture and stock sizes

:::def Design for manufacture (DFM)
Shaping a product from the start so that it can be made and assembled easily, reliably and at low cost with the chosen processes.
:::

You have met the rules one at a time. DFM gathers them. Take a desk lamp.

- **Fewer parts:** a one-piece moulded base replaces three glued pieces, so there is less to buy, store and assemble.
- **Standard parts:** buy screws, bearings, switches and plugs in common sizes instead of making special ones.
- **Draft and even walls:** slope moulded walls so they release, and keep wall thickness even so they cool without sinking.
- **Easy assembly:** parts that fit only one way, go together from one direction and snap or screw without awkward tools.
- **Stock sizes:** design around the sizes that material is sold in.

### Stock forms and sizes

:::def Stock form
The standard shape in which a material is bought and then cut or formed: sheet, bar, tube or section.
:::

- **Sheet:** flat material, such as steel, aluminium or plywood, sold in fixed thicknesses and sheet sizes (a common plywood sheet is 2440 mm × 1220 mm).
- **Bar:** long solid lengths, round, square, flat or hexagonal.
- **Tube:** hollow lengths, round, square or rectangular.
- **Section:** long lengths with a special shape, such as angle, channel or I-beam.

Choose a size that the supplier stocks. A shaft designed at 25 mm can be cut from 25 mm bar; one designed at 26.3 mm must be machined down from 30 mm, wasting metal and time.

**Nesting** means arranging the shapes to be cut on a sheet so that as little as possible is wasted. Turning a shape, or fitting a small part into a gap, can save much material. Laser-cutting software does this automatically.

:::eg A lamp maker cuts side panels 450 mm × 350 mm from plywood sheets 2440 mm × 1220 mm, with all the panels on a sheet turned the same way. Ignoring the width of the saw cut, find the better way round and the percentage of the sheet wasted.
:::html
<figure class="fig small"><svg viewBox="0 0 340 376" role="img" aria-label="Two drawings of a sheet 2440 mm by 1220 mm. Layout A, with the 450 mm side along the length, holds 5 columns and 3 rows of panels, 15 parts. Layout B, with the 350 mm side along the length, holds 6 columns and 2 rows, 12 parts. The unused strips are waste."><text class="tl" x="15" y="19">A: 450 mm along the length, 15 parts</text><rect class="fp s-ink sw2" x="15" y="28" width="310" height="155"/><rect class="fm2 s-acc sw1" x="15" y="28" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="15" y="72.5" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="15" y="116.9" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="72.2" y="28" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="72.2" y="72.5" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="72.2" y="116.9" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="129.3" y="28" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="129.3" y="72.5" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="129.3" y="116.9" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="186.5" y="28" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="186.5" y="72.5" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="186.5" y="116.9" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="243.7" y="28" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="243.7" y="72.5" width="57.2" height="44.5"/><rect class="fm2 s-acc sw1" x="243.7" y="116.9" width="57.2" height="44.5"/><text class="tl" x="15" y="207">B: 350 mm along the length, 12 parts</text><rect class="fp s-ink sw2" x="15" y="216" width="310" height="155"/><rect class="fm2 s-acc sw1" x="15" y="216" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="15" y="273.2" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="59.5" y="216" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="59.5" y="273.2" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="103.9" y="216" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="103.9" y="273.2" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="148.4" y="216" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="148.4" y="273.2" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="192.9" y="216" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="192.9" y="273.2" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="237.3" y="216" width="44.5" height="57.2"/><rect class="fm2 s-acc sw1" x="237.3" y="273.2" width="44.5" height="57.2"/></svg><figcaption>The same 450 mm by 350 mm panels on a 2440 mm by 1220 mm sheet. Turning them decides how many fit; blank areas are waste.</figcaption></figure>
:::

**Layout A** (450 mm along the length): \(2440 \div 450 = 5.4\), so 5 across, and \(1220 \div 350 = 3.5\), so 3 down: \(5 \times 3 = 15\) panels. [M1]

**Layout B** (350 mm along the length): \(2440 \div 350 = 7.0\), but \(7 \times 350 = 2450\) is just over, so 6 across, and \(1220 \div 450 = 2.7\), so 2 down: \(6 \times 2 = 12\). [M1]

**Choose A.** Area of sheet \(= 2440 \times 1220 = 2\,976\,800\,\mathrm{mm^2}\). Area of panels \(= 15 \times 450 \times 350 = 2\,362\,500\,\mathrm{mm^2}\). [M1]

Waste \(= \dfrac{2\,976\,800 - 2\,362\,500}{2\,976\,800} \times 100 = 20.6\%\). [A1]

**Check.** Layout B would waste 36.5%. The spare strips in A leave room for saw cuts of a few millimetres.

**Can nesting do better?** Yes, by mixing the two ways round. Two rows as in A and one row as in B need \(350 + 350 + 450 = 1150\,\mathrm{mm}\) of the 1220 mm width and give \(5 + 5 + 6 = 16\) panels, so the waste falls to 15.3%.
:::

## Choosing a process

Work through five questions, in order.

:::key Choosing a manufacturing process
1. **Shape:** solid, sheet, hollow, constant section, complex inside?
2. **Material:** can it be melted, bent, cut, moulded?
3. **Tolerance and finish:** how accurate and smooth must it be?
4. **Quantity:** one, hundreds, millions?
5. **Cost and time:** tooling (fixed) against cost per part (variable).
:::

| Product | Sensible process | Why |
|---|---|---|
| Car engine block | casting (sand or die), then machining | complex internal passages; machined faces need accuracy |
| Drinks bottle | injection preform, then blow moulding | thin hollow shape in millions |
| Steel gear | forged blank, then machined teeth | strength from grain flow; accurate teeth |
| Phone case | injection moulding | complex thin shell, very high volume |
| Folded chassis | laser-cut or punched sheet, then bending | flat, cheap, easy in batches |

:::eg A garden-tool maker needs 20 000 aluminium handle ferrules a year: short tubes with a flange at one end. Choose a process, using the five questions.
**Shape:** hollow, round, short, with a flange. **Material:** aluminium, which forms and machines easily. **Tolerance:** must fit the wooden shaft, about ±0.2 mm. **Quantity:** 20 000 a year. **Cost:** tooling is affordable if spread over that many. [B1]

Candidates: turning from bar (no tooling, but most of the bar becomes swarf), die casting (dear die), or cutting a length of extruded tube and pressing the flange. [B1]

**Choose** extruded tube, cut and flanged in a press: little waste, seconds per part, and cheap tooling compared with a casting die. [B1] [B1]

**Check.** Confirm with a trial batch that the flange does not crack and that the fit is met.
:::

### Fixed cost, variable cost and break-even


A mould or die costs money before the first part exists. Each part then costs a little more.

:::formula Unit cost and break-even
\[C = \frac{F}{n} + V \qquad n_{BE} = \frac{F_1 - F_2}{V_2 - V_1}\]
\(F\) is the fixed cost (tooling, set-up), \(V\) the cost of each part and \(n\) the number made. Two processes cost the same at \(n_{BE}\).
:::

:::proof Where the break-even formula comes from
The two total costs are \(F_1 + V_1 n\) and \(F_2 + V_2 n\).
They are equal when \(F_1 + V_1 n = F_2 + V_2 n\).
Rearrange: \(F_1 - F_2 = (V_2 - V_1)n\).
Divide by \(V_2 - V_1\), which is not zero when the running costs differ.
So \(n = (F_1 - F_2)/(V_2 - V_1)\). The unit costs \(C\) are then equal too, since each is the total divided by the same \(n\).
:::

:::eg A bracket can be 3D printed (set-up £20, £3.20 a part) or injection moulded (mould £6000, £0.35 a part). Which is cheaper for 500 parts and for 50 000? Where do they break even?
**500 parts:** print \(20/500 + 3.20 = £3.24\); mould \(6000/500 + 0.35 = £12.35\). Print is far cheaper. [M1] [A1]

**50 000 parts:** print \(£3.20\); mould \(6000/50\,000 + 0.35 = £0.47\). Mould wins. [A1]

**Break-even:** \(n = \dfrac{6000 - 20}{3.20 - 0.35} = 2098\), about **2100 parts**. [M1] [A1]

**Decision.** Print the early trial batches and change to moulding when orders will clearly pass 2100. [B1]

**Check.** At 2098 parts, print gives \(£3.21\) and mould \(£3.21\). The printing also saves weeks of mould-making, which this sum ignores.
:::

:::plot Unit cost of two processes. The nearly level line is 3D printing and the falling curve is injection moulding. They cross at about 2100 parts.
--f "20/x+3.2+0*sqrt(x-650)+0*sqrt(6000-x)" --label "3D printing" --f "6000/x+0.35+0*sqrt(x-650)+0*sqrt(6000-x)" --label "injection moulding" --x 0 6900 --y 0 12 --xstep 2000 --ystep 2 --xlabel "parts made" --ylabel "£ per part" --pt "2098,3.21,break-even@ne" --legend tr
:::

:::story The first machines to make thousands of identical parts
The Royal Navy needed more than 100 000 wooden pulley blocks a year, about 1000 for one large ship. Marc Brunel designed machines to make them and Henry Maudslay built them; they were installed at Portsmouth Dockyard between 1802 and 1805. In 1808 the Block Mills made 130 000 blocks. It was claimed that ten unskilled men could now do the work of 110 skilled blockmakers. Machines that hold each part the same way every time are the idea behind both jigs and modern CNC lines.
:::

:::board
OCR A Level Design and Technology: Design Engineering (H404) prints no formula sheet. A formula a question needs is usually printed with it, so practise using formulae such as \(v = \pi DN\) as well as recalling them.
:::

### Explaining a method in an exam

Some questions ask for a batch method with sketches and notes. Give the steps in order, name the tools, include the jig or former that makes parts identical, and add a quality check.

:::eg Describe a method for making a batch of 50 folded aluminium enclosures with four fixing holes. Use notes, as if beside sketches. [8 marks]
**1. Cut the blanks** on a laser cutter or punch from 1.5 mm sheet, using one digital file, with the four holes cut at the same time. [B1] This makes all 50 identical and needs no marking out. [B1]

**2. Deburr** (remove the sharp rough edges from) the edges with a file or deburring tool [B1], so that nobody is cut and the bends are not spoiled. [B1]

**3. Fold** on a press brake or folding machine, with an **end stop** or jig to set every bend line [B1]; the stop repeats the flange length on each part. [B1]

**4. Check** each part with a gauge or template for width, height and hole positions [B1], and check the first one fully before running the batch. [B1]

**Check.** Each step has a tool, and each tool a reason. The jig is what turns a skilled one-off into a repeatable batch.
:::

:::exam Levels answers on processes
A **basic** answer names processes. A **clear** answer gives the steps in order with tools. A **thorough** answer explains why each step suits the material and quantity, includes jigs and quality checks, and weighs an alternative ("laser cutting is slower per part than a punch die, but a die costs too much for 50").
:::

:::try Practice
Q: Name a casting process for (a) 5 large pump bodies, (b) 100 000 zinc door handles, (c) 200 turbine blades with fine detail.
A: (a) sand casting; (b) die casting; (c) investment casting.
Q: A 10 mm steel strip of width 100 mm is rolled to 8 mm with no change in width. By what factor does its length grow?
A: Volume is constant, so length grows by \(10/8 = 1.25\).
Q: An L-shaped bracket is 80 mm by 60 mm (outside), 2 mm thick, with inside radius 3 mm and \(k = 0.40\). Find the flat length.
A: Straights: \(80 - 5 = 75\) and \(60 - 5 = 55\). BA \(= \dfrac{\pi}{2}(3 + 0.8) = 5.97\). Total \(= 75 + 55 + 5.97 = 136.0\,\mathrm{mm}\).
Q: A lid has a projected area of \(8000\,\mathrm{mm^2}\) and cavity pressure 30 MPa. Find the clamping force.
A: \(8000 \times 30 = 240\,000\,\mathrm{N} = 240\,\mathrm{kN}\).
Q: An 8 mm hole is drilled at 25 m/min with feed 0.10 mm/rev through 20 mm of plate, plus 3 mm for the drill point. Find the drilling time.
A: \(N = 25/(\pi \times 0.008) = 995\,\mathrm{rev\,min^{-1}}\). \(t = 23/(0.10 \times 995) = 0.231\,\mathrm{min}\), about 14 s.
Q: Choose a joint for (a) copper water pipe, (b) a car body panel, (c) a cover removed for servicing, (d) a glass panel to a metal frame.
A: (a) soldering; (b) spot welding; (c) screws; (d) adhesive.
Q: A panel has 3 layers of 300 g/m² mat with 2.5 g resin per 1 g glass. Using 2550 and 1200 kg m⁻³, find the thickness.
A: Glass 900 g: \(0.9/2550 = 3.53 \times 10^{-4}\,\mathrm{m^3}\). Resin 2250 g: \(2.25/1200 = 1.875 \times 10^{-3}\,\mathrm{m^3}\). Thickness 2.23 mm.
Q: A curved wooden skateboard deck is 10.5 mm thick, made from 1.5 mm veneers. (a) How many veneers are needed? (b) Describe how the curve is made and kept. (c) Why might a maker cross the grain of some layers?
A: (a) \(10.5/1.5 = 7\). (b) Spread glue on the veneers, stack them on a former of the right shape, press them (clamps, a press or a vacuum bag) and leave them until the glue sets; the set glue lines hold the curve. (c) Wood is weak and splits easily across its grain, so layers turned through 90° give strength across the deck as well as along it.
Q: State one difference between a jig and a fixture, and name what a former is used for.
A: A jig guides the tool as well as holding the work; a fixture only holds it. A former gives a bent or laid-up material its shape.
Q: Describe how a CAD model of a bracket becomes a part cut on a CNC mill, and give one advantage and one risk of CNC.
A: CAM software takes the CAD model, the tools and settings and produces tool paths as G-code; the CNC controller moves the axes to follow them. Advantage: repeatable accuracy, unattended running. Risk: a wrong program or set-up can crash the tool.
Q: A wire-bending robot replaces manual bending. Give one gain and one cost.
A: Gain: the same shape every time and faster for long runs. Cost: the robot and programming are expensive and pay off only at volume.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State the difference between welding and brazing, and state the temperature that divides brazing from soldering.
A: In welding the base metal melts [B1]; in brazing only the filler melts [B1]; fillers melting above 450 °C give brazing and below it soldering. [B1]
Q: [4 marks] ★ A solid printed knob uses \(6.0\,\mathrm{cm^3}\) of plastic. Filament diameter 1.75 mm, density \(1.24\,\mathrm{g\,cm^{-3}}\). Find the length and mass of filament.
A: Area \(= \pi \times 0.875^2 = 2.405\,\mathrm{mm^2}\) [M1]; length \(= 6000/2.405 = 2490\,\mathrm{mm} = 2.49\,\mathrm{m}\) [M1] [A1]; mass \(= 6.0 \times 1.24 = 7.4\,\mathrm{g}\). [B1]
Q: [6 marks] ★★ A 60 mm aluminium bar is turned with a cutting speed of 150 m/min, feed 0.15 mm/rev, over 120 mm, in 4 passes. Find the spindle speed and the total cutting time.
H: Use the diameter in metres.
H: One pass takes \(L/(fN)\).
A: \(N = \dfrac{150}{\pi \times 0.060}\) [M1] \(= 796\,\mathrm{rev\,min^{-1}}\) [A1]. One pass: \(120/(0.15 \times 796)\) [M1] \(= 1.01\,\mathrm{min}\) [A1]. Four passes: \(4 \times 1.005\) [M1] \(= 4.02\,\mathrm{min}\) [A1].
Q: [6 marks] ★★ A part can be machined from bar (set-up £200, £18 each) or die cast (die £12 000, £2.50 each). (a) Find the break-even quantity. (b) Find the unit cost of each at 5000 parts. (c) State one reason other than cost to choose die casting.
A: (a) \(n = \dfrac{12000 - 200}{18 - 2.50}\) [M1] \(= 761\) parts [A1]. (b) Machining \(200/5000 + 18 = £18.04\) [M1] [A1]; die casting \(12000/5000 + 2.50 = £4.90\) [A1]. (c) Less waste material, or faster per part. [B1]
Q: [5 marks] ★★ A rectangular blank 40 mm by 25 mm is punched from 2 mm sheet of shear strength 250 MPa. (a) Calculate the punching force. (b) State with a reason whether an 80 kN press is suitable.
H: The whole perimeter is sheared.
A: (a) Perimeter \(= 2(40 + 25) = 130\,\mathrm{mm}\) [B1]; \(F = 130 \times 2 \times 250\) [M1] \(= 65\,000\,\mathrm{N} = 65\,\mathrm{kN}\) [A1]. (b) Yes [B1], since 65 kN is below 80 kN, with a margin of 1.23. [B1]
Q: [7 marks] ★★ Flat blanks 420 mm × 260 mm for a drip tray are cut from a 2000 mm × 1000 mm steel sheet, all turned the same way. (a) Find the way round that gives more blanks. (b) Calculate the percentage of sheet wasted. (c) Suggest three design for manufacture changes for a tray made of five welded pieces.
A: (a) 420 mm along the length: \(4 \times 3 = 12\) blanks. [M1] 260 mm along the length: \(7 \times 2 = 14\) blanks, so turn them this way. [A1]
(b) Area used \(= 14 \times 420 \times 260 = 1\,528\,800\,\mathrm{mm^2}\) [M1]; waste \(= (2\,000\,000 - 1\,528\,800)/2\,000\,000 = 23.6\%\) [A1]
(c) Any three: press the tray from one piece, so there are fewer parts and no welding; use a stock sheet thickness; add radii and draft so it leaves the die; use standard fixings. [B1] [B1] [B1]
Q: [6 marks] ★★ Describe how surface-mount components are fixed to a PCB in mass production, and explain the purpose of the soak stage of the reflow profile.
A: Solder paste is printed onto pads through a stencil [B1]; a pick-and-place machine places the components [B1]; the board passes through a reflow oven [B1], where the paste melts and solidifies to form joints [B1]. The soak lets the whole board and parts of different sizes reach a similar temperature [B1] and lets the flux clean the surfaces, so joints form evenly. [B1]
Q: [8 marks] ★★★ A school needs a batch of 200 storage boxes: 300 mm × 200 mm × 100 mm, open at the top, 3 mm walls. Compare vacuum forming with injection moulding and recommend one, with reasons.
H: Think about tooling cost, then part quality, then wall thickness.
H: 200 is a small batch.
A: Model answer. Vacuum forming: heats a sheet and pulls it over a simple mould [B1]; the mould is cheap and quick to make [B1], but walls thin where stretched, especially in the deep corners [B1]. Injection moulding: melts granules into a steel mould [B1]; accurate, even walls and fine features [B1], but the mould costs thousands of pounds [B1]. Recommendation: **vacuum forming** for 200 boxes [B1], because the tooling cost of injection moulding would not be recovered; use a generous draft and a thicker sheet to allow for thinning. [B1]
Q: [8 marks] ★★★ A firm makes 40 canoes a year. Compare rotational moulding of polyethylene with hand lay-up of GFRP, and suggest which to use.
H: Rotational moulding needs a metal mould and an oven big enough for a canoe.
H: Consider the volume, the finish and repair.
A: Model answer. Rotational moulding: powder melts inside a rotating, heated mould [B1], giving a seamless, tough hull in one piece [B1] but needs an expensive mould and large oven [B1]. Hand lay-up: glass mat and resin in an open mould [B1]; cheap moulds, easy to change shapes [B1], but labour-intensive with low fibre fraction and variable quality [B1]. For 40 a year, hand lay-up is likely cheaper [B1]; change to rotational moulding if demand rises or a toughness requirement favours polyethylene. [B1]
:::

:::try Stretch for A*
Q: [8 marks] ★★★ A square sand-cast plate 150 mm × 150 mm × 25 mm has a cylindrical riser with height equal to diameter \(D\), with modulus \(D/6\). (a) Find the plate's modulus. (b) Choose \(D\) so the riser's modulus is at least 1.2 times the plate's, using the next whole 5 mm. (c) Find the casting yield, the plate's volume as a fraction of plate plus riser.
H: For the plate, count all six faces.
H: Yield \(=\) part volume ÷ total volume poured, ignoring the runners.
A: (a) \(V = 562\,500\,\mathrm{mm^3}\), \(A = 60\,000\,\mathrm{mm^2}\) [M1], so \(V/A = 9.38\,\mathrm{mm}\) [A1].

(b) \(D/6 \geq 1.2 \times 9.375\) [M1] gives \(D \geq 67.5\,\mathrm{mm}\), so **70 mm**. [A1]

(c) Riser volume \(\pi \times 70^3 / 4 = 269\,000\,\mathrm{mm^3}\) [M1] [A1]; yield \(= \dfrac{562\,500}{562\,500 + 269\,000}\) [M1] \(= 0.68\) (68%) [A1].
Q: [9 marks] ★★★ Tool life \(T\) (minutes) for a carbide tool follows Taylor's equation \(vT^{0.25} = 300\), with \(v\) in m/min. A part needs cutting time \(t_m = 400/v\) minutes. The machine costs £0.75 per minute, a tool edge costs £5 and changing it takes 2 minutes. (a) Show that the cost per part is \(C = \dfrac{300}{v} + \dfrac{2600\,v^3}{300^4}\). (b) Find the speed that gives the lowest cost, and that cost.
H: In one part, a fraction \(t_m/T\) of a tool life is used.
H: Each tool change costs the £5 edge plus 2 minutes of machine time.
H: Differentiate \(C\) with respect to \(v\) and set it to zero.
A: (a) \(T = (300/v)^4\). A tool change costs \(5 + 2 \times 0.75 = £6.50\) [M1]. \(C = 0.75\,t_m + \dfrac{t_m}{T} \times 6.50\) [M1] \(= \dfrac{300}{v} + \dfrac{400 \times 6.50\,v^3}{300^4}\) [A1], and \(400 \times 6.50 = 2600\).

(b) \(\dfrac{\mathrm dC}{\mathrm dv} = -\dfrac{300}{v^2} + \dfrac{7800\,v^2}{300^4} = 0\) [M1] [A1], so \(v^4 = \dfrac{300^5}{7800}\) [M1] and \(v = 132.9\,\mathrm{m\,min^{-1}}\) [A1]. Cost \(C = 2.26 + 0.75 = £3.01\) [M1] [A1]. Faster cutting saves machine time, but the tools wear out much faster.
:::

:::quiz
? In brazing, which material melts?
- Both base metals
+ Only the filler metal
- Only one base metal
- Nothing melts
> The base metals stay solid. In welding they melt too.

? Why does a moulded part need draft angle?
- To make the walls thicker
- To speed up the cooling
+ So it can leave the mould
- To lower the clamp force
> Vertical walls grip the mould and get scratched or stuck during ejection.

? Which process suits 2 million drink bottles?
+ Blow moulding
- Vacuum forming
- Sand casting
- 3D printing
> Blow moulding makes thin hollow containers fast, so its tooling cost is spread over millions.

? A forged spanner is stronger than one machined from bar mainly because
- forging adds more carbon
- forged parts are always hollow
+ the grain follows its shape
- machining melts the surface
> The grain flow means cracks must cross grain boundaries, which slows them.

? To find the spindle speed for drilling, the diameter to use is
- the workpiece diameter
- the chuck diameter
- the bed length
+ the drill diameter
> Cutting happens at the edge of the drill, so v = πDN uses the drill's diameter in metres.

? Doubling the number of parts made with a mould
- doubles the fixed cost per part
+ halves the fixed cost per part
- leaves the unit cost unchanged
- halves the variable cost
> C = F/n + V: the fixed part F/n is spread over twice as many; V does not change.

? Which is a fixture, not a jig?
- A device that guides a drill into place
+ A clamp that locates a part for milling
- A drill bush plate on a workpiece
- A guide that steers a tool
> A fixture locates and holds the work. A jig also guides the tool.

? Why are infill percentages used in 3D printing?
- To make the surface smoother
- To remove the need for supports
+ To save material and time inside
- To change the filament diameter
> A partly filled interior uses less plastic and prints faster, at some cost in strength.
:::

:::checklist What you can now do
- [ ] I can describe sand, die and investment casting; forging, rolling, extrusion, pressing and bending; and injection, blow, compression, rotational moulding and vacuum forming.
- [ ] I can describe turning, milling, drilling, grinding and beam and jet cutting, and calculate cutting speed and time.
- [ ] I can compare welding, brazing, soldering, adhesives and fasteners.
- [ ] I can explain additive manufacturing, say when to use it and calculate filament volume and length.
- [ ] I can describe composite and wood processes.
- [ ] I can describe PCB assembly: stencil, pick-and-place and reflow.
- [ ] I can choose a process from shape, material, tolerance, quantity and cost, with a break-even calculation.
- [ ] I can explain CNC, CAM, robots, jigs, fixtures and formers.
- [ ] I can apply design for manufacture, name stock forms and sizes, and nest shapes on a sheet and calculate the waste.
:::

## Limits of the model

- The cutting and pressing formulas give first estimates. Real forces depend on tool shape, wear, lubrication and speed.
- Chvorinov's rule ignores mould shape and how metal flows while filling. Foundries use simulation software.
- The break-even sum ignores lead time, scrap, machine capacity, and the cost of holding stock.
- The bend factor \(k\) depends on material, radius and machine. Trial bends fix it.

:::recap
- Shaping (cast, form, mould), removing (machine), joining and adding are the four families.
- Casting pours liquid; forming deforms solid; moulding shapes polymers in a mould. Volume hardly changes in forming.
- Draft, even walls, radii and thin ribs follow from how moulds release and cool.
- \(v = \pi DN\) with \(D\) in metres; \(t = L/(fN)\). Punching force \(F = Pt\tau\); bend allowance \(\theta(R + kt)\).
- Welding melts the parts; brazing (above 450 °C) and soldering (below) melt only the filler.
- Print: count shell, infill and supports; filament length = volume ÷ cross-section.
- SMT: stencil paste, pick-and-place, reflow, inspect.
- DFM: fewer and standard parts, draft and even walls, easy assembly, stock sizes. Nest shapes on sheet; waste = (sheet − parts) ÷ sheet.
- Unit cost \(F/n + V\); break-even \(n = (F_1 - F_2)/(V_2 - V_1)\).
:::

:::links
- read: [CNC machining guide](https://www.hubs.com/guides/cnc-machining/) · Hubs · how CNC works and what it can cut
- read: [Injection moulding](https://www.hubs.com/knowledge-base/injection-molding/) · Hubs · design rules with pictures
- explore: [Casting](https://www.doitpoms.ac.uk/tlplib/casting/index.php) · DoITPoMS, University of Cambridge · how metals freeze in moulds
- explore: [Additive manufacturing](https://www.doitpoms.ac.uk/tlplib/add_manuf/index.php) · DoITPoMS · the main printing methods
- practise: [Mechanical engineering questions](https://www.indiabix.com/mechanical-engineering/) · IndiaBIX · multiple choice on production and machining [unofficial]
- practise: [H404 assessment and past papers](https://www.ocr.org.uk/qualifications/as-and-a-level/design-and-technology-h004-h006-h404-h406-from-2017/assessment/) · OCR · real Design Engineering questions

Links checked 23 December 2026.
:::

Next: [Quality, cost and production](#eng.quality)

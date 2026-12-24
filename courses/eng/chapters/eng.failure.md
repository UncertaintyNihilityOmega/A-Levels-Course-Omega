@chapter eng.failure
@title Why things break: fracture, fatigue and creep
@level a2
@paper First-year degree: materials (failure) · H404 section 6.3 (modes of failure) and 8.2 (testing)
@time 7–9 hours
@summary Most broken parts did not fail because they were too weak on the day they were made. A crack grew, a load repeated millions of times, or heat slowly stretched the metal. You will predict when a crack becomes dangerous, estimate the life of a part under repeated loads, and choose the tests that find trouble early.

:::why
A bridge, a pressure vessel or an aircraft part that is strong enough on paper can still break without warning. Engineers prevent this by understanding how things actually fail: by cracks, by fatigue, by creep, by corrosion and wear. This knowledge is what turns a safe calculation into a safe machine.
:::

## Before you start

You need yield stress, toughness and hardness from [Materials: structure and properties](#eng.materials), and stress concentration and safety factors from [Stress, strain and safety factors](#eng.stress).

:::try Warm-up
Q: (#eng.materials) Which absorbs more energy before breaking, mild steel or glass?
A: Mild steel: the area under its stress–strain curve is thousands of times larger.
Q: (#eng.stress) A hole in a wide plate raises the stress at its edge to about how many times the average stress?
A: About 3 times: \(K_t \approx 3\).
Q: (#eng.materials) What does a tensile test measure when it reports 0.2% proof stress?
A: The stress that leaves a permanent strain of 0.2% when the load is removed.
:::

## The ways things fail

A part **fails** when it can no longer do its job. It need not break in two: a shaft that has stretched or a seal that leaks has also failed.

:::def Failure
The loss of a part's ability to do its job, for example by breaking, deforming too far, wearing away or leaking.
:::

| Way of failing | What happens | Typical clue |
|---|---|---|
| Overload (yield or ductile fracture) | the load exceeds the strength | stretching, necking, bending |
| Brittle fracture | a crack runs through at once | flat, bright, little distortion |
| Fatigue | a crack grows under repeated load | smooth surface with curved marks |
| Creep | slow stretching at high temperature | a long, bulged or necked part |
| Corrosion | chemical attack | pits, rust, thinned metal |
| Wear | surfaces rub away | grooves, loose fits |
| Buckling | a slender part bows sideways | a bent strut with no crack |

This chapter works through them. Buckling, which depends on stiffness and shape rather than strength, is in [Torsion and buckling](#eng.torsion).

## Ductile and brittle fracture

:::def Ductile and brittle fracture
A ductile fracture happens after large plastic deformation and absorbs much energy. A brittle fracture happens with little or no plastic deformation and absorbs little energy.
:::

The broken surfaces tell you which it was.

- **Ductile:** the part has necked. The surface is dull, rough and fibrous, often with a flat centre and a slanting rim (a "cup and cone" in a round bar). There was warning: it stretched first.
- **Brittle:** there is little or no necking. The surface is flat and often bright or grainy. It happens suddenly, and cracks can travel very fast.

:::warn A brittle fracture can happen in a metal
Brittle does not only mean glass or ceramic. A steel can break in a brittle way if it is cold, if it is loaded very fast, or if it has a sharp crack or notch.
:::

### Impact tests and the ductile-to-brittle transition

The **Charpy test** measures the energy needed to break a small notched bar. A heavy pendulum swings into it. The height it reaches afterwards shows how much energy the bar absorbed. A tough bar absorbs a lot, and the pendulum swings up only a little.

:::def Impact energy
The energy absorbed when a standard notched test piece is broken by a single blow, as in the Charpy test. It is a measure of toughness.
:::

Test the same steel at different temperatures and something striking appears.

:::html
<figure class="fig small"><svg viewBox="0 0 330 232" role="img" aria-label="Graph of Charpy impact energy against temperature. The curve for a structural steel is low and flat at low temperature, rises steeply through a transition zone and is high and flat when warm. The curve for aluminium is nearly level at all temperatures."><path class="ax" d="M40 190L316 190"/><path class="ax" d="M40 190L40 22"/><path class="ln-m thin" d="M40 190L40 194"/><text class="ts" x="40" y="206" text-anchor="middle">−60</text><path class="ln-m thin" d="M86 190L86 194"/><text class="ts" x="86" y="206" text-anchor="middle">−40</text><path class="ln-m thin" d="M132 190L132 194"/><text class="ts" x="132" y="206" text-anchor="middle">−20</text><path class="ln-m thin" d="M178 190L178 194"/><text class="ts" x="178" y="206" text-anchor="middle">0</text><path class="ln-m thin" d="M224 190L224 194"/><text class="ts" x="224" y="206" text-anchor="middle">20</text><path class="ln-m thin" d="M270 190L270 194"/><text class="ts" x="270" y="206" text-anchor="middle">40</text><path class="ln-m thin" d="M316 190L316 194"/><text class="ts" x="316" y="206" text-anchor="middle">60</text><path class="ln-m thin" d="M36 162L40 162"/><text class="ts" x="33" y="166" text-anchor="end">20</text><path class="ln-m thin" d="M36 106L40 106"/><text class="ts" x="33" y="110" text-anchor="end">60</text><path class="ln-m thin" d="M36 50L40 50"/><text class="ts" x="33" y="54" text-anchor="end">100</text><path class="c1 sw2" d="M40 178.1L67.6 176.5L86 173.8L95.2 171.4L104.4 168.1L113.6 163.4L122.8 157.2L132 149L141.2 138.9L168.8 101.7L178 89.9L187.2 79.8L196.4 71.6L205.6 65.4L214.8 60.7L224 57.4L233.2 55L251.6 52.3L297.6 50.3L316 50.1"/><path class="c2 sw2 dash" d="M40 136.8L316 129.8"/><text class="tl" x="260.8" y="42" text-anchor="middle">steel</text><text class="tl" x="265.4" y="147.8" text-anchor="middle">aluminium</text><text class="tl" x="49.2" y="54">transition zone</text><path class="ln-m thin" d="M136.6 61.2L150.4 113" marker-end="url(#ahs)"/><text class="tl" x="8" y="14">impact energy / J</text><text class="tl" x="186" y="226" text-anchor="middle">temperature / °C</text></svg><figcaption>Impact energy against temperature (typical shapes). The steel loses its toughness when cold; aluminium does not.</figcaption></figure>
:::

Above a certain temperature the steel is tough; below it, the same steel is brittle.

:::def Ductile-to-brittle transition temperature
The temperature range below which a metal changes from breaking in a ductile way to breaking in a brittle way, seen as a sharp drop in impact energy.
:::

The atoms in a metal crystal stack in a repeating pattern, and two common ones matter here. **Body-centred cubic** has atoms at the corners of a cube and one in its middle. **Face-centred cubic** has them at the corners and in the middle of each face. Ordinary structural steels are body-centred cubic and are called **ferritic**. **Austenitic** stainless steels, which contain nickel, are face-centred cubic, and so are aluminium and copper.

Many steels and other body-centred cubic metals show this. Aluminium, copper and austenitic stainless steels do not, so they are used for very cold equipment such as liquid gas tanks.

The reason lies in the [dislocations](#eng.materials) that let a metal yield. In ferritic (body-centred cubic) steel they need the help of thermal energy to move, so the yield stress rises steeply as the steel cools, until the metal cracks before it can yield. In aluminium and austenitic stainless steel (face-centred cubic) they move easily at any temperature, so these metals still yield, and stay tough, in the cold.

Standards turn this into a number you can order by. A structural steel marked **J0** guarantees 27 J of Charpy energy at 0 °C, **J2** guarantees 27 J at −20 °C, and **JR** at 20 °C. A bridge in a cold climate needs a J2 grade.

The lesson was learned hard. During the Second World War, a US investigation board studied 4694 welded steel merchant ships built in an emergency programme and found that 970 had suffered fractures. Some broke in two. The steel was notch-sensitive at the temperatures the ships met, and poor welds and sharp corners started the cracks.

:::eg A welded steel platform is to work outdoors where winter temperatures reach −15 °C. A supplier offers S275JR (27 J at 20 °C) and S275J2 (27 J at −20 °C). Which should you choose, and why?
**Compare** the test temperature with the service temperature. JR is only guaranteed at 20 °C, far above −15 °C [B1]. J2 is guaranteed at −20 °C, below the lowest service temperature [B1].

**Decision.** Choose S275J2, because a welded structure has defects that could start a brittle fracture and the steel must stay tough in the cold [B1].

**Check.** Yield strength is 275 MPa in both, so the strength calculation is unchanged: the choice is about toughness, not strength.
:::

## Cracks and fracture toughness

A scratch on a copper pipe does not matter. The same scratch on a sheet of glass lets you snap it cleanly. The difference is how each material behaves at the **tip** of a crack.

A crack is a very sharp stress raiser. In a tough, ductile metal the material at the tip yields, which blunts the crack and absorbs energy. In a brittle material nothing yields, the stress stays enormous, and the crack runs.

:::def Stress intensity factor, \(K\)
A measure of how severe the stress is at the tip of a crack, combining the applied stress and the crack size. Unit: MPa m\(^{1/2}\).
:::

:::def Fracture toughness, \(K_{IC}\)
The value of the stress intensity factor at which a crack grows suddenly, a property of the material. Unit: MPa m\(^{1/2}\). The crack grows when \(K\) reaches \(K_{IC}\).
:::

:::formula Stress intensity at a crack
\[K = Y\sigma\sqrt{\pi a}\]
\(\sigma\) is the applied stress (MPa) well away from the crack, \(a\) the crack size **in metres** and \(Y\) a number with no unit that depends on the geometry. Fracture occurs when \(K = K_{IC}\).
:::

For a wide plate there are two standard cases. **Always say which \(a\) you mean.**

:::html
<figure class="fig small"><svg viewBox="0 0 330 190" role="img" aria-label="Two plates pulled from top and bottom. Left: a crack of depth a running in from the edge. Right: a crack of total length 2a in the middle of the plate."><rect class="fm s-ink sw1" x="30" y="42" width="110" height="104"/><path class="c1 sw2" d="M55 40L55 22" marker-end="url(#ahs)"/><path class="c1 sw2" d="M55 148L55 166" marker-end="url(#ahs)"/><path class="c1 sw2" d="M85 40L85 22" marker-end="url(#ahs)"/><path class="c1 sw2" d="M85 148L85 166" marker-end="url(#ahs)"/><path class="c1 sw2" d="M115 40L115 22" marker-end="url(#ahs)"/><path class="c1 sw2" d="M115 148L115 166" marker-end="url(#ahs)"/><rect class="fm s-ink sw1" x="190" y="42" width="110" height="104"/><path class="c1 sw2" d="M215 40L215 22" marker-end="url(#ahs)"/><path class="c1 sw2" d="M215 148L215 166" marker-end="url(#ahs)"/><path class="c1 sw2" d="M245 40L245 22" marker-end="url(#ahs)"/><path class="c1 sw2" d="M245 148L245 166" marker-end="url(#ahs)"/><path class="c1 sw2" d="M275 40L275 22" marker-end="url(#ahs)"/><path class="c1 sw2" d="M275 148L275 166" marker-end="url(#ahs)"/><text class="tl" x="85" y="14" text-anchor="middle">σ</text><text class="tl" x="245" y="14" text-anchor="middle">σ</text><path class="ln thick" d="M30 94H68"/><path class="ln thick" d="M225 94H265"/><path class="ln-m thin" d="M30 108L68 108"/><path class="ln-m thin" d="M30 103L30 113"/><path class="ln-m thin" d="M68 103L68 113"/><text class="tl" x="49" y="126" text-anchor="middle">a</text><path class="ln-m thin" d="M225 108L265 108"/><path class="ln-m thin" d="M225 103L225 113"/><path class="ln-m thin" d="M265 103L265 113"/><text class="tl" x="245" y="126" text-anchor="middle">2a</text><text class="tl" x="85" y="184" text-anchor="middle">edge crack</text><text class="tl" x="245" y="184" text-anchor="middle">central crack</text></svg><figcaption>Two standard cracks in a wide plate under tension. An edge crack of depth a has Y = 1.12; a central crack of total length 2a has Y = 1.</figcaption></figure>
:::

:::key The two standard cases
| Crack | What \(a\) is | \(Y\) |
|---|---|---|
| Edge crack in a wide plate | the depth of the crack | 1.12 |
| Central crack in a wide plate | **half** the crack length (total \(2a\)) | 1.0 |
:::

Solving for the critical size gives

\[a_c = \frac{1}{\pi}\left(\frac{K_{IC}}{Y\sigma}\right)^2\]

:::eg A wide aluminium alloy plate (\(K_{IC} = 30\,\mathrm{MPa\,m^{1/2}}\)) carries a tensile stress of 150 MPa. Find the critical size of (a) an edge crack and (b) a central crack.
**(a)** \(a_c = \dfrac{1}{\pi}\left(\dfrac{30}{1.12 \times 150}\right)^2\) [M1]
\(a_c = 0.0102\,\mathrm{m}\), about 10.2 mm deep [A1]

**(b)** \(a_c = \dfrac{1}{\pi}\left(\dfrac{30}{150}\right)^2 = 0.0127\,\mathrm{m}\) [M1]
The crack is \(2a_c = 25.5\,\mathrm{mm}\) long [A1]

**Check.** The edge crack becomes critical at a depth (10.2 mm) smaller than the half-length of the central crack (12.7 mm), because its \(Y\) is larger. Both cracks are large enough to be found by inspection, which is what makes aluminium aircraft structures inspectable.
:::

:::eg Show why a tiny scratch matters in glass but not in copper. Each carries 20 MPa, and each has an edge scratch. Glass: \(K_{IC} = 0.6\). Copper: \(K_{IC} = 60\,\mathrm{MPa\,m^{1/2}}\).
**Glass.** \(a_c = \dfrac{1}{\pi}\left(\dfrac{0.6}{1.12 \times 20}\right)^2 = 2.28 \times 10^{-4}\,\mathrm{m} = 0.23\,\mathrm{mm}\) [M1] [A1]

**Copper.** \(a_c = \dfrac{1}{\pi}\left(\dfrac{60}{1.12 \times 20}\right)^2 = 2.3\,\mathrm{m}\) [A1]

**Conclusion.** A scratch a quarter of a millimetre deep is enough to break the glass. A copper pipe would need a crack longer than itself, so it would yield or leak long before any sudden fracture. [B1]

**Check.** The two toughnesses differ by a factor of 100, and \(a_c\) depends on the square, so the sizes differ by 10 000.
:::

:::warn Metres, and which \(a\)
Put \(a\) in **metres** in the formula, because \(K\) is in MPa m\(^{1/2}\). For a central crack, \(a\) is half the length; if a question gives the whole length, halve it first.
:::

### Fracture or yield first?

A part fails by whichever limit comes first. Compare the stress that causes fracture, \(\sigma_f = K_{IC}/(Y\sqrt{\pi a})\), with the yield stress.

:::eg A wide S355 steel plate (\(\sigma_y = 355\,\mathrm{MPa}\), \(K_{IC} = 60\,\mathrm{MPa\,m^{1/2}}\)) has an edge crack 4.0 mm deep. Does it fracture or yield first?
**Fracture stress.** \(\sigma = \dfrac{60}{1.12\sqrt{\pi \times 0.0040}} = 478\,\mathrm{MPa}\) [M1] [A1]

**Compare.** 478 MPa is above the yield stress of 355 MPa, so the plate yields before it can fracture [B1].

**Check.** For this crack to cause brittle fracture, the stress would need to be above yield, so the steel is "crack tolerant". A deeper crack, a colder day or a harder steel could change the answer.
:::

### A safe working stress

Turn the formula round to find the stress a cracked part may carry. Inspection sets the crack size: if the test can only be sure of finding cracks of 3 mm or more, you must assume a 3 mm crack is already there.

:::eg A titanium alloy strut (\(K_{IC} = 60\,\mathrm{MPa\,m^{1/2}}\), \(\sigma_y = 880\,\mathrm{MPa}\)) may hold an edge crack up to 3.0 mm deep that inspection could miss. With a safety factor of 1.5 on both fracture and yield, find the largest working stress.
**Fracture stress.** \(\sigma_f = \dfrac{60}{1.12\sqrt{\pi \times 0.0030}} = 552\,\mathrm{MPa}\) [M1] [A1]

**Compare with yield.** Fracture comes first (552 MPa is below 880 MPa), so fracture governs [B1].

**Working stress** \(= 552/1.5 = 368\,\mathrm{MPa}\) [A1]

**Check.** With no crack, the limit would be \(880/1.5 = 587\,\mathrm{MPa}\). Forgetting the crack would overload the part by about 60%.
:::

This example shows a trap. A very high strength alloy is only useful if it is also tough, or if it can be inspected so well that only tiny cracks remain.

### Leak before break

A pressure vessel holds stored energy, so a sudden fracture is very dangerous. Designers try to make sure that a crack will grow right through the wall and **leak** before it is long enough to run. Then the leak is noticed and the vessel is repaired. A surface crack grows about as far sideways each way as it grows deep. So when it gets through a wall of thickness \(t\) it is about \(2t\) long: a through-wall crack of half-length \(a = t\). The vessel is safe in this sense if the critical size \(a_c\) is **larger than \(t\)**.

:::eg A cylinder with wall 10 mm has a hoop stress of 200 MPa. Should it be made of aluminium alloy (\(K_{IC} = 30\)) or of steel (\(K_{IC} = 60\,\mathrm{MPa\,m^{1/2}}\))? Use a central crack with \(Y = 1\).
**Aluminium:** \(a_c = \dfrac{1}{\pi}\left(\dfrac{30}{200}\right)^2 = 7.2\,\mathrm{mm}\) [M1] [A1], smaller than the 10 mm wall.

**Steel:** \(a_c = \dfrac{1}{\pi}\left(\dfrac{60}{200}\right)^2 = 28.6\,\mathrm{mm}\) [A1], larger than the wall.

**Decision.** Choose the steel: a crack would leak before it could cause a burst. The aluminium vessel could fracture suddenly from a crack that had not yet broken through [B1].

**Check.** The condition is \(a_c > t\). Doubling \(K_{IC}\) quadruples \(a_c\), since \(a_c \propto K_{IC}^2\).
:::

## Fatigue

A paper clip survives being bent once. Bend it back and forth and it breaks. Metals can crack under repeated stresses far below their strength.

:::def Fatigue
Failure caused by the slow growth of a crack under a repeated or fluctuating stress, often far below the yield stress.
:::

:::warn Fatigue is not "tiredness"
The metal does not get tired. A crack starts and grows a little with each cycle until the remaining area cannot carry the load.
:::

### Describing a cycle

:::html
<figure class="fig small"><svg viewBox="0 0 330 220" role="img" aria-label="A wave of stress against time between a minimum of 20 and a maximum of 180 megapascals. A dashed line marks the mean, 100. The amplitude of 80 is the distance from the mean to a peak; the range of 160 is from trough to peak."><path class="ax" d="M46 190L310 190"/><path class="ax" d="M46 190L46 22"/><path class="c1 sw2" d="M46 173L48.5 172.5L51 171.1L56 165.6L63.5 151.2L78.5 107.7L91 69.5L98.5 51.6L103.5 43.2L108.5 38.3L111 37.2L113.5 37.1L116 37.8L121 42.2L126 50L136 74.1L148.5 113L161 149.2L168.5 164.3L173.5 170.4L176 172.2L178.5 172.9L181 172.8L183.5 171.7L188.5 166.8L193.5 158.4L203.5 133.5L216 94.4L228.5 58.8L233.5 48.5L238.5 41.2L241 38.9L243.5 37.5L246 37"/><path class="ln-m thin dash" d="M46 105L300 105"/><path class="ln-m thin" d="M42 173L46 173"/><text class="ts" x="39" y="177" text-anchor="end">20</text><path class="ln-m thin" d="M42 105L46 105"/><text class="ts" x="39" y="109" text-anchor="end">100</text><path class="ln-m thin" d="M42 37L46 37"/><text class="ts" x="39" y="41" text-anchor="end">180</text><path class="c2 sw2" d="M112.7 105L112.7 39" marker-end="url(#ahs)"/><text class="tl" x="112.7" y="28" text-anchor="middle">amplitude 80</text><path class="c2 sw2" d="M276 173L276 37" marker-end="url(#ahs)"/><text class="tl" x="281" y="139">range</text><text class="tl" x="179.3" y="98" text-anchor="middle">mean 100</text><text class="tl" x="8" y="12">σ / MPa</text><text class="tl" x="180" y="212" text-anchor="middle">time</text></svg><figcaption>A repeated stress cycle. The mean stress is the middle of the swing, the amplitude is half of it, and the range is the whole of it.</figcaption></figure>
:::

:::formula Stress cycle
\[\sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2} \qquad \sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2} \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}}\]
\(\sigma_a\) is the **stress amplitude**, \(\sigma_m\) the **mean stress**, \(\Delta\sigma = \sigma_{\max} - \sigma_{\min}\) the **range**, and \(R\) the stress ratio. Tension is positive, so compression is negative.
:::

For the cycle in the figure, \(\sigma_{\max} = 180\) and \(\sigma_{\min} = 20\,\mathrm{MPa}\), so \(\sigma_a = 80\), \(\sigma_m = 100\), \(\Delta\sigma = 160\,\mathrm{MPa}\) and \(R = 0.11\).

### S–N curves

To find the life of a material, engineers test many identical specimens at different stress amplitudes and count the cycles to failure. The plot of amplitude \(\sigma_a\) against the number of cycles \(N\), with \(N\) on a logarithmic scale, is the **S–N curve**.

:::def S–N curve
A graph of stress amplitude against the number of cycles to failure, usually with a logarithmic cycle axis.
:::

:::def Fatigue limit
A stress amplitude below which a material can survive an unlimited number of cycles. Many steels have one; aluminium alloys do not.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Stress amplitude against number of cycles on a log scale from a thousand to a hundred million. The steel curve falls from 360 megapascals to 200 at about a million cycles and then stays level. The aluminium curve falls from 250 and keeps falling, to about 63."><path class="ax" d="M48 204L332 204"/><path class="ax" d="M48 204L48 22"/><path class="ln-m thin" d="M48 204L48 208"/><text class="ts" x="48" y="220" text-anchor="middle">10³</text><path class="ln-m thin" d="M104 204L104 208"/><text class="ts" x="104" y="220" text-anchor="middle">10⁴</text><path class="ln-m thin" d="M160 204L160 208"/><text class="ts" x="160" y="220" text-anchor="middle">10⁵</text><path class="ln-m thin" d="M216 204L216 208"/><text class="ts" x="216" y="220" text-anchor="middle">10⁶</text><path class="ln-m thin" d="M272 204L272 208"/><text class="ts" x="272" y="220" text-anchor="middle">10⁷</text><path class="ln-m thin" d="M328 204L328 208"/><text class="ts" x="328" y="220" text-anchor="middle">10⁸</text><path class="ln-m thin" d="M44 159L48 159"/><text class="ts" x="41" y="163" text-anchor="end">100</text><path class="ln-m thin" d="M44 114L48 114"/><text class="ts" x="41" y="118" text-anchor="end">200</text><path class="ln-m thin" d="M44 69L48 69"/><text class="ts" x="41" y="73" text-anchor="end">300</text><path class="ln-m thin" d="M44 24L48 24"/><text class="ts" x="41" y="28" text-anchor="end">400</text><path class="c1 sw2" d="M48 42L90 64.1L132 83.2L174 99.7L216 113.9L258 114L300 114L328 114"/><path class="c2 sw2 dash" d="M48 91.5L90 112.6L132 129.7L174 143.6L216 154.9L258 164.1L300 171.6L328 175.7"/><text class="tl" x="272" y="106" text-anchor="middle">steel</text><text class="tl" x="186.7" y="183" text-anchor="middle">aluminium alloy</text><text class="tl" x="235.2" y="81.6">fatigue limit</text><path class="ln-m thin" d="M234 85.2L222.4 111.3" marker-end="url(#ahs)"/><text class="tl" x="8" y="14">stress amplitude / MPa</text><text class="tl" x="190" y="242" text-anchor="middle">cycles to failure, N (log scale)</text></svg><figcaption>S–N curves (invented but typical). The steel levels off at its fatigue limit; the aluminium alloy keeps falling.</figcaption></figure>
:::

The steel curve in this chapter follows \(\sigma_a = 360\,(N/1000)^{-0.085}\) down to a fatigue limit of 200 MPa. Turned round, this gives the life at a chosen amplitude:

\[N = 1000\left(\frac{\sigma_a}{360}\right)^{-1/0.085}\]

Because the power \(1/0.085\) is nearly 12, a small change in stress changes the life enormously.

:::warn Real data scatter
Identical specimens can differ in life by a factor of several. Designers use a curve safely below the average, then apply a safety factor on life or on stress.
:::

:::eg A lift cable sees a stress amplitude of 225 MPa once on every trip. Its data sheet gives \(N = 1000\,(\sigma_a/450)^{-1/0.10}\). The lift makes 300 trips a day. Estimate the fatigue life and suggest a replacement time with a factor of 4 on life.
\[N = 1000 \times \left(\frac{450}{225}\right)^{10} = 1000 \times 1024 = 1.02 \times 10^6\,\text{cycles}\] [M1] [A1]

**Time.** \(1\,024\,000 / 300 = 3410\) days, about 9.4 years [M1]

**Decision.** With a factor of 4, replace the cable after about 2.3 years [A1], and inspect it regularly for broken wires.

**Check.** Halving the stress amplitude multiplies the life by \(2^{10} = 1024\), which is why a thicker cable that lowers the stress pays for itself. Real wire ropes wear and fray as well as fatigue, so inspection is still needed.
:::

### The effect of mean stress

S–N curves are usually measured with the stress swinging equally into tension and compression: \(\sigma_m = 0\), or \(R = -1\). Real parts often swing about a **tensile** mean stress, as a bolt or a pressure vessel does. That shortens the life. A crack can only grow while its faces are apart. Compression presses them shut, but a tensile mean stress holds the tip open for more of each cycle, so the same amplitude does more damage. This is also why a surface left in compression lasts longer.

The simplest allowance is the **Goodman line**. It joins the two limits you know. With no mean stress, the safe amplitude is the fatigue limit \(\sigma_e\). With a mean equal to the tensile strength \(\sigma_{ts}\), there is no room for any amplitude.

:::formula Goodman line
\[\frac{\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_{ts}} = \frac{1}{n}\]
\(\sigma_a\) amplitude, \(\sigma_m\) mean stress (tensile positive), \(\sigma_e\) fatigue limit at zero mean, \(\sigma_{ts}\) tensile strength, \(n\) safety factor.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 222" role="img" aria-label="Graph of stress amplitude against mean stress. A straight line falls from 200 megapascals at zero mean to zero at a mean of 410 megapascals, the tensile strength. A point on the line at mean 100 has amplitude 151. Safe cycles lie below the line."><path class="ax" d="M46 180L316 180"/><path class="ax" d="M46 180L46 22"/><path class="ln-m thin" d="M46 180L46 184"/><text class="ts" x="46" y="196" text-anchor="middle">0</text><path class="ln-m thin" d="M108 180L108 184"/><text class="ts" x="108" y="196" text-anchor="middle">100</text><path class="ln-m thin" d="M170 180L170 184"/><text class="ts" x="170" y="196" text-anchor="middle">200</text><path class="ln-m thin" d="M232 180L232 184"/><text class="ts" x="232" y="196" text-anchor="middle">300</text><path class="ln-m thin" d="M294 180L294 184"/><text class="ts" x="294" y="196" text-anchor="middle">400</text><path class="ln-m thin" d="M42 147L46 147"/><text class="ts" x="39" y="151" text-anchor="end">50</text><path class="ln-m thin" d="M42 114L46 114"/><text class="ts" x="39" y="118" text-anchor="end">100</text><path class="ln-m thin" d="M42 81L46 81"/><text class="ts" x="39" y="85" text-anchor="end">150</text><path class="ln-m thin" d="M42 48L46 48"/><text class="ts" x="39" y="52" text-anchor="end">200</text><path class="c1 sw2" d="M46 48L300.2 180"/><path class="ln-m thin dash" d="M108 180L108 80.2"/><path class="ln-m thin dash" d="M46 80.2L108 80.2"/><circle class="fi" cx="108" cy="80.2" r="3.5"/><text class="tl" x="116" y="72.2">(100, 151)</text><text class="tl" x="179.3" y="160.2" text-anchor="middle">safe</text><text class="tl" x="232" y="110.7" text-anchor="middle">fails</text><text class="tl" x="8" y="14">amplitude / MPa</text><text class="tl" x="186" y="216" text-anchor="middle">mean stress / MPa</text></svg><figcaption>The Goodman line for the chapter's steel, with a safety factor of 1. A cycle whose mean and amplitude plot below the line should not fail by fatigue.</figcaption></figure>
:::

:::eg A part of S275 steel (\(\sigma_e = 200\,\mathrm{MPa}\), \(\sigma_{ts} = 410\,\mathrm{MPa}\), \(\sigma_y = 275\,\mathrm{MPa}\)) has a mean stress of 100 MPa. (a) Find the largest safe amplitude. (b) Is the cycle from 20 to 180 MPa safe with a safety factor of 1.5?
**(a)** With \(n = 1\): \(\sigma_a = 200\left(1 - \dfrac{100}{410}\right) = 151\,\mathrm{MPa}\) [M1] [A1], not the 200 MPa you would use with no mean.

That cycle runs from \(100 - 151 = -51\) to \(100 + 151 = 251\,\mathrm{MPa}\), so \(R = -51/251 = -0.20\). Its peak is below yield. [B1]

**(b)** \(\sigma_m = 100\,\mathrm{MPa}\), \(\sigma_a = 80\,\mathrm{MPa}\) and \(R = 20/180 = 0.11\). [B1]

\(\dfrac{80}{200} + \dfrac{100}{410} = 0.644\), so \(n = 1.55\). [M1] [A1]

**Decision.** \(n\) is above 1.5, so the cycle is acceptable. [B1]

**Check.** The Goodman line says nothing about yielding, so check the peak stress separately: 180 MPa is well below 275 MPa.
:::

### Miner's rule: more than one size of cycle

Real parts see a mix of stresses: a bridge carries lorries and cars, an aircraft wing feels gusts and landings. **Miner's rule** adds up the fraction of life used by each.

:::formula Miner's rule
\[\sum \frac{n_i}{N_i} = 1 \text{ at failure}\]
\(n_i\) is the number of cycles actually applied at stress level \(i\), \(N_i\) the number that would cause failure at that level alone. The sum is the fraction of life used.
:::

Note that the sum is over **cycles**, not stresses. It ignores the order of the loads, so treat it as an estimate.

:::eg A steel part following the S–N curve above (limit 200 MPa) has seen 2000 cycles at 300 MPa, 10 000 cycles at 260 MPa and 40 000 cycles at 230 MPa. How much of its life is used?
**Lives** from \(N = 1000 (\sigma_a/360)^{-1/0.085}\): \(N_1 = 8540\), \(N_2 = 46\,000\), \(N_3 = 195\,000\) [M1] [A1]

**Fractions:** \(\dfrac{2000}{8540} = 0.234\), \(\dfrac{10\,000}{46\,000} = 0.217\), \(\dfrac{40\,000}{195\,000} = 0.206\) [M1]

**Sum** \(= 0.657\), so about 66% of the life is used [A1]

**Check.** The three fractions are close to each other. The few cycles at the highest stress do as much damage as twenty times as many cycles at 230 MPa: the big loads matter most.
:::

The widget below uses the same steel curve. Each of the three load blocks has a slider for its stress amplitude and one for the cycles used. Start with the blocks from the worked example. Then raise the first block's amplitude, and lower one below the fatigue limit. Watch how \(N\) changes and how the bar of life used fills.

:::html
<div class="widget" data-w="eng-fatigue" data-a="360" data-b="0.085" data-limit="200"></div>
:::

You should have seen that a small increase in amplitude shortens \(N\) dramatically, that a block below 200 MPa adds nothing to the damage, and that the life is used up when the fractions total 1.

### How a fatigue crack starts, grows and ends

1. **Initiation.** A tiny crack starts where the stress is highest: a scratch, a corrosion pit, a sharp corner, a thread root, a weld toe (the edge where a weld meets the plate) or an inclusion (a speck of foreign material trapped in the metal). Even a smooth surface can start one. Under repeated load, layers of atoms in a few badly placed grains slip back and forth, although the stress is below the yield stress. The slip never quite reverses, so the surface becomes roughened into tiny ridges and notches, until one of them is a crack.
2. **Growth.** Each cycle opens and closes the crack tip and extends it a little. This stage often takes most of the life.
3. **Final fracture.** When the crack is so large that \(K\) reaches \(K_{IC}\), or the remaining area yields, the part breaks suddenly.

:::html
<figure class="fig small"><svg viewBox="0 0 330 210" role="img" aria-label="Cross-section of a broken round shaft. A crack starts at a point on the lower edge. Curved beach marks spread out from it over a smooth area. The upper part is rough, the final fast fracture."><circle class="fm s-ink sw1" cx="120" cy="105" r="80"/><path class="f2 s-ink sw1" d="M40 106.6A80 80 0 0 1 200 106.6A112 112 0 0 0 40 106.6Z"/><path class="ln thin" d="M140.1 35.5l3 -4l2 3M81.5 62.5l3 -4l2 3M142.3 49.1l3 -4l2 3M61.8 59.7l3 -4l2 3M147.4 51.1l3 -4l2 3M154.2 58.8l3 -4l2 3M105.7 49.1l3 -4l2 3M137.7 50l3 -4l2 3M183.5 85.4l3 -4l2 3M78 73.2l3 -4l2 3M141.1 34.6l3 -4l2 3M89.6 60.6l3 -4l2 3M168.6 63.2l3 -4l2 3M151.7 41.3l3 -4l2 3M124.7 55.5l3 -4l2 3M69.4 69.6l3 -4l2 3M60.8 71.7l3 -4l2 3M167 68.4l3 -4l2 3M67.5 73l3 -4l2 3M96.3 56.6l3 -4l2 3M70.6 77.6l3 -4l2 3M113.7 64.2l3 -4l2 3M189.8 84.9l3 -4l2 3M154.4 42.1l3 -4l2 3M78.7 53.8l3 -4l2 3M159.6 50.7l3 -4l2 3M69.8 67.8l3 -4l2 3M90.4 62.2l3 -4l2 3M133.5 67.7l3 -4l2 3M114.8 61.7l3 -4l2 3M176.6 63.7l3 -4l2 3M70.3 66.4l3 -4l2 3M127.1 44.1l3 -4l2 3M190.6 84.9l3 -4l2 3M125.8 43.1l3 -4l2 3M130.6 54.1l3 -4l2 3M144.9 44.7l3 -4l2 3M90 53.2l3 -4l2 3M120.8 64.6l3 -4l2 3M57.9 68.3l3 -4l2 3"/><path class="ln thin" d="M98.2 182A22 22 0 0 1 141.8 182"/><path class="ln thin" d="M81.3 175A40 40 0 0 1 158.7 175"/><path class="ln thin" d="M64.4 162.5A60 60 0 0 1 175.6 162.5"/><path class="ln thin" d="M48.5 140.9A84 84 0 0 1 191.5 140.9"/><circle class="fi" cx="120" cy="185" r="4"/><path class="ln-m thin" d="M214 186L128 185" marker-end="url(#ahs)"/><text class="tl" x="218" y="190">crack starts</text><path class="ln-m thin" d="M214 130L160 138" marker-end="url(#ahs)"/><text class="tl" x="218" y="130">beach marks</text><path class="ln-m thin" d="M214 46L160 56" marker-end="url(#ahs)"/><text class="tl" x="218" y="46">rough, fast</text><text class="tl" x="218" y="62">final fracture</text></svg><figcaption>A fatigue fracture surface on a shaft. Beach marks curve around the starting point; the rough zone is where the last of the metal tore apart.</figcaption></figure>
:::

:::def Beach marks
Curved lines on a fatigue fracture surface that show where the crack front paused, for example when a machine stopped. They point back to where the crack started.
:::

A small final zone means the load was low and the part was nearly through before it gave. A large final zone means the load was high.

A stress raiser matters because it raises the amplitude that the crack actually feels. Multiply the nominal amplitude by \(K_t\) from [Stress, strain and safety factors](#eng.stress), then read the life at that local value.

:::eg A steel arm that follows the S–N curve above (limit 200 MPa) has a nominal stress amplitude of 100 MPa. Its most highly stressed feature is a drilled hole with \(K_t = 2.5\). Estimate its life. A redesign moves the hole to a low-stress place, leaving a well-rounded fillet with \(K_t = 1.8\) as the worst feature. What happens then?
**With the hole:** local amplitude \(= 2.5 \times 100 = 250\,\mathrm{MPa}\), above the fatigue limit. [M1] [A1]

**Life:** \(N = 1000\left(\dfrac{250}{360}\right)^{-1/0.085} = 73\,000\) cycles. [M1] [A1]

**With the fillet:** local amplitude \(= 1.8 \times 100 = 180\,\mathrm{MPa}\), below the limit of 200 MPa, so the curve predicts an unlimited life. [M1] [A1]

**Decision.** Move the hole. [B1]

**Check.** The nominal amplitude of 100 MPa is only half the fatigue limit, yet the first design fails: always check the local value. Using the full \(K_t\) is on the safe side, since metals usually feel a little less than the chart value in fatigue. This takes the mean stress as zero.
:::

### Delaying fatigue

Since cracks start at the surface and at stress raisers, designers:

- make corners **rounded** (large fillet radii), and avoid holes and notches where stress is high (see the stress concentration factor \(K_t\));
- give surfaces a **smooth** finish;
- leave the surface in **compression**, for example by shot peening (blasting the surface with small hard balls) or by rolling threads (pressing the thread into shape with hard rollers instead of cutting it), so that cycles cannot open a crack;
- stop **corrosion**, which starts pits;
- lower the stress amplitude by using a bigger section.

### Case study: the Comet airliners

In 1954 two de Havilland Comet jet airliners broke up in flight, G-ALYP on 10 January near the island of Elba and G-ALYY on 8 April. Comets were grounded while engineers at the Royal Aircraft Establishment in Farnborough looked for the cause.

**Evidence.** Much of G-ALYP was recovered from the sea bed and pieced back together. At the same time a whole Comet fuselage, from another aircraft, was put in a **water tank**. Water was pumped in and out to pressurise the cabin again and again, while jacks bent the wings as in flight. Water stores far less energy than compressed air, so when something broke, the structure did not explode and the break could be studied. After about 3000 pressure cycles in total, counting its flights and the tank, the cabin split, starting from a hole beside an escape hatch opening. The upper fuselage of G-ALYP, now in the Science Museum's collection, shows fatigue cracks around the openings for its radio direction-finding aerials.

**Cause.** Fatigue. Every flight pressurised the cabin and let it down again: one large stress cycle. Openings and fastener holes raise the stress locally, as \(K_t\) does, so at those points the cycle was far more severe than in the skin as a whole. Cracks grew from them until the skin tore.

**Lesson.** Three habits of design follow. Keep stress low around every opening, with generous rounded corners and reinforcement. Test a full-size structure in fatigue, with far more cycles than it will see in service. Make the structure **fail safe**, so that a crack is stopped by the next frame or strap and found at inspection.

### Three ways to design against fatigue

Engineers choose a philosophy before they choose numbers.

| Approach | Idea | Used for |
|---|---|---|
| Safe life | replace the part before fatigue can matter, after a set number of cycles | helicopter rotor parts, lift cables |
| Damage tolerant | assume cracks exist; inspect often enough to find them before they are critical | aircraft skins, bridges |
| Fail safe | if one part breaks, others still carry the load until it is found | several bolts, multiple load paths |

A safe life needs a good S–N curve and a large factor on life. A damage tolerant design needs a known crack growth rate, a test that can find the cracks and a schedule. Fail-safe design needs spare strength and a way to notice the first failure.

:::warn Fail safe is not foolproof
A spare path only helps if somebody finds the broken part before the next one fails. Without inspection, a fail-safe structure simply fails later.
:::

### Inspection intervals

If you cannot stop cracks, you can find them before they matter. Choose the interval so that a crack is inspected at least twice while it grows from the smallest detectable size to the critical size.

:::eg Ultrasonic testing can reliably find cracks of 2 mm in a certain part, and the critical size is 10 mm. A data sheet says that a crack takes 40 000 load cycles to grow from 2 mm to 10 mm. The part sees 200 cycles a day. Choose an inspection interval.
**Time to grow:** \(40\,000/200 = 200\) days [M1] [A1]

**Interval:** half of this, **100 days** [B1], so a crack that was just too small at one inspection is found at the next, still below the critical size.

**Check.** Inspecting every 250 days would let a crack grow from invisible to critical between visits: no protection at all.
:::

## Creep

A lead pipe fixed along an old wall can slowly sag under its own weight over many years. That slow stretching is creep.

:::def Creep
The slow, continuing plastic deformation of a material under a constant stress, at a temperature high enough for atoms to move, even when the stress is below the yield stress.
:::

Temperature is measured **relative to the melting temperature**, in kelvin. Creep becomes important above about **0.3 to 0.4 of the melting temperature**.

:::formula Homologous temperature
\[T_h = \frac{T}{T_m}\]
\(T\) is the service temperature and \(T_m\) the melting temperature, **both in kelvin**.
:::

| Case | \(T\) / K | \(T_m\) / K | \(T/T_m\) |
|---|---|---|---|
| Lead at room temperature (20 °C) | 293 | 600 | 0.49 |
| Aluminium at 20 °C | 293 | 933 | 0.31 |
| Steel (iron) pipe at 500 °C | 773 | 1811 | 0.43 |
| Nickel alloy turbine blade at 950 °C | 1223 | 1728 | 0.71 |

So lead creeps in a garden, a steel steam pipe creeps in a power station, and a jet turbine blade creeps severely, which is why blades use super-alloys and cooling. (The table uses the melting temperatures of the pure metals. Alloys begin to melt rather lower, so their true ratios are higher.) Polymers creep even at room temperature.

### The creep curve

Hold a test piece at constant load and temperature, and plot strain against time.

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="Strain against time in hours. An instant strain of 0.15 percent, a primary stage where the curve rises quickly then slows, a long straight secondary stage, and a tertiary stage that bends sharply upwards to rupture at 7800 hours."><path class="ax" d="M46 204L332 204"/><path class="ax" d="M46 204L46 22"/><path class="ln-m thin" d="M46 204L46 208"/><text class="ts" x="46" y="220" text-anchor="middle">0</text><path class="ln-m thin" d="M116 204L116 208"/><text class="ts" x="116" y="220" text-anchor="middle">2000</text><path class="ln-m thin" d="M186 204L186 208"/><text class="ts" x="186" y="220" text-anchor="middle">4000</text><path class="ln-m thin" d="M256 204L256 208"/><text class="ts" x="256" y="220" text-anchor="middle">6000</text><path class="ln-m thin" d="M326 204L326 208"/><text class="ts" x="326" y="220" text-anchor="middle">8000</text><path class="ln-m thin" d="M42 173L46 173"/><text class="ts" x="39" y="177" text-anchor="end">0.5</text><path class="ln-m thin" d="M42 142L46 142"/><text class="ts" x="39" y="146" text-anchor="end">1.0</text><path class="ln-m thin" d="M42 111L46 111"/><text class="ts" x="39" y="115" text-anchor="end">1.5</text><path class="ln-m thin" d="M42 80L46 80"/><text class="ts" x="39" y="84" text-anchor="end">2.0</text><path class="ln-m thin" d="M42 49L46 49"/><text class="ts" x="39" y="53" text-anchor="end">2.5</text><path class="c1 sw2" d="M46 194.7Q48.1 178 63.5 173Q72.2 169 81 164.9Q98.5 160 116 155.6L256 118.4Q291 109.1 291 103.6Q306.8 93.6 312 76.9L319 52.1"/><circle class="fi" cx="46" cy="194.7" r="3"/><circle class="fi" cx="63.5" cy="173" r="3"/><circle class="fi" cx="81" cy="164.9" r="3"/><circle class="fi" cx="116" cy="155.6" r="3"/><circle class="fi" cx="186" cy="137" r="3"/><circle class="fi" cx="256" cy="118.4" r="3"/><circle class="fi" cx="291" cy="103.6" r="3"/><circle class="fi" cx="312" cy="76.9" r="3"/><circle class="fi" cx="319" cy="52.1" r="3"/><path class="ln-m thin dash" d="M98.5 204L98.5 40"/><path class="ln-m thin dash" d="M263 204L263 40"/><text class="ts" x="72.2" y="34" text-anchor="middle">primary</text><text class="ts" x="180.8" y="34" text-anchor="middle">secondary</text><text class="ts" x="298" y="34" text-anchor="middle">tertiary</text><path class="ln sw2" d="M315 48.1l8 8M315 56.1l8 -8"/><text class="tl" x="311" y="54.1" text-anchor="end">rupture</text><text class="tl" x="8" y="14">strain / %</text><text class="tl" x="190" y="242" text-anchor="middle">time / hours</text></svg><figcaption>A creep test at constant load and temperature: the data of the worked example below. The strain jumps on loading, then creeps in three stages.</figcaption></figure>
:::

| Stage | Strain rate | What is happening |
|---|---|---|
| Primary | falls | the metal hardens as it deforms |
| Secondary | steady and smallest | hardening and recovery (heat letting the metal soften again) balance |
| Tertiary | rises | voids and necking; rupture follows |

Designers care most about the **secondary creep rate**, because it covers most of the life, and about the time to a limit on strain.

:::eg A turbine blade material is tested at its working stress and temperature. The data are below. Its design allows 1.0% strain. When is that reached?

| time / h | 0 | 500 | 1000 | 2000 | 4000 | 6000 | 7000 | 7600 | 7800 |
|---|---|---|---|---|---|---|---|---|---|
| strain / % | 0.15 | 0.50 | 0.63 | 0.78 | 1.08 | 1.38 | 1.62 | 2.05 | 2.45 (broke) |

**Secondary rate** from 2000 to 6000 h: \(\dfrac{1.38 - 0.78}{4000} = 1.5 \times 10^{-4}\,\%\,\mathrm{h^{-1}}\) [M1] [A1]

**Time to 1.0%.** After 2000 h the strain must rise by 0.22%: \(2000 + \dfrac{0.22}{1.5 \times 10^{-4}}\) [M1]
\(= 3470\,\mathrm{h}\) [A1]

**Decision.** Replace or inspect blades well before 3470 h: the strain limit is reached less than half way to rupture, so the blade is retired long before it would break. [B1]

**Check.** At 3470 h the graph is still in the straight secondary stage, so using a straight line is fair.
:::

:::tip Fighting creep
Use a material with a high melting temperature, keep the part cooler, lower the stress, and use coarse or single grains, since creep is faster where grain boundaries slide.
:::

## Corrosion, wear and buckling

These three often work together with the others.

- **Corrosion** removes metal and makes pits that start fatigue cracks. **Stress corrosion cracking** is slow crack growth caused by a tensile stress and a particular chemical acting together, at stresses well below yield.
- **Wear** is the loss of material from surfaces that rub. Hard grit scratches soft metal (abrasive wear); smooth surfaces may weld together locally and tear (adhesive wear). Lubrication, harder surfaces and seals reduce it.
- **Buckling** is the sudden sideways collapse of a slender part in compression. It depends on stiffness and shape, so a stronger steel does not help. See [Torsion and buckling](#eng.torsion).

### How these failures combine

A real failure often has more than one cause. A pit made by corrosion is a stress raiser, so a fatigue crack starts there. Wear removes a hardened surface layer and raises the stress. Heat lowers the yield stress and speeds up both corrosion and creep. When you investigate, look for the first cause, not only the final break.

:::eg A pump shaft in salty water breaks after two years. The surface shows rust pits, and the fracture has beach marks starting at one pit. Name the chain of causes and suggest two changes.
**Chain.** Salt water corroded the steel and made pits [B1]; each pit raised the stress locally [B1]; the rotating shaft put that point through a stress cycle at every turn, so a fatigue crack grew from the pit until the shaft broke [B1].

**Changes.** Use a stainless steel or a protective coating or seal to stop the corrosion [B1], and reduce the stress amplitude with a larger diameter or a smoother shoulder [B1].

**Check.** Changing only the shaft diameter would delay the failure but not stop the pits. The first cause has to be dealt with.
:::

## Testing materials and parts

**Destructive tests** break a sample. They give numbers for the material: tensile (strength, \(E\), elongation), hardness (strength after heat treatment), impact (toughness), fatigue and creep.

**Non-destructive testing (NDT)** looks for faults in a real part without harming it.

:::def Non-destructive testing
Inspection that looks for defects in a part without damaging it, so that the part can still be used.
:::

| Method | How it works | Finds | Limits |
|---|---|---|---|
| Visual | eyes, lamp, magnifier | obvious cracks, corrosion | surface only |
| Dye penetrant | coloured liquid seeps into cracks, then is drawn out by a developer | surface-breaking cracks | not porous materials; surface only |
| Magnetic particle | magnetise the part; iron powder gathers at cracks | surface and just below | ferromagnetic metals only |
| Ultrasonic | send sound pulses in and time the echoes | internal flaws and their depth | needs a skilled operator |
| Radiography | X-rays or gamma rays onto film or detector | voids and inclusions inside | radiation safety; flat cracks can be missed |

:::eg Choose a test for each: (a) cracks at the surface of an aluminium wheel, (b) a void inside a thick steel weld, (c) surface cracks on a steel crane hook.
**(a)** Dye penetrant: aluminium is not magnetic, and the cracks are at the surface [B1] [B1].

**(b)** Ultrasonic testing (or radiography): the flaw is inside [B1] [B1].

**(c)** Magnetic particle inspection: the hook is ferromagnetic and the cracks are at or near the surface [B1] [B1].

**Check.** Each choice matches two things: what the metal is (magnetic or not) and where the flaw hides (surface or inside).
:::

## Finding the cause: a decision table

After a failure, look at the pieces before you calculate.

| What you see | Likely cause | Check |
|---|---|---|
| Necking, stretched, dull fibrous surface | overload (ductile) | working load against strength |
| Flat bright surface, no stretching | brittle fracture | temperature, notch, impact energy |
| Smooth area with beach marks, small rough zone | fatigue | stress raisers, cycles, amplitude |
| Long, thinned part after hot service | creep | temperature against \(0.3T_m\) to \(0.4T_m\) |
| Pits, rust or thinned wall | corrosion | environment, coating |
| Grooves, loose fit | wear | lubricant, hardness, grit |
| Bowed strut, no crack | buckling | slenderness, compressive load |

:::exam Explaining a failure
Describe the evidence, name the mechanism, then link it to a cause and a fix: "The flat surface with beach marks starting at a sharp corner shows fatigue; a larger radius and a smooth finish would lower the stress amplitude and delay a new crack." Do not write "the metal got tired".
:::

:::eg Spot the error: a wide steel plate has a central crack 20 mm long. \(K_{IC} = 60\,\mathrm{MPa\,m^{1/2}}\). Find the stress at which it fractures.
A student wrote this answer.

Line 1: \(a = 20\,\mathrm{mm} = 0.020\,\mathrm{m}\)

Line 2: \(Y = 1\) for a central crack

Line 3: \(\sigma = \dfrac{K_{IC}}{Y\sqrt{\pi a}} = \dfrac{60}{\sqrt{\pi \times 0.020}} = 239\,\mathrm{MPa}\)

**Line 1 is wrong: for a central crack \(a\) is half the total length**, 10 mm. The choice of \(Y\) is correct [B1] and the formula is correct [M1], but the slip in \(a\) loses the accuracy mark [A0].

Correct working: \(a = 0.010\,\mathrm{m}\) [B1], \(\sigma = \dfrac{60}{\sqrt{\pi \times 0.010}} = 339\,\mathrm{MPa}\) [A1]

Check: a shorter crack should allow a higher stress, and 339 MPa is higher than 239 MPa by \(\sqrt2\). The student underestimated the strength, which is safe this time but wrong.
:::

:::try Practice
Q: A wide alumina plate (\(K_{IC} = 4\,\mathrm{MPa\,m^{1/2}}\)) carries 100 MPa. Find the critical depth of an edge crack.
A: \(a_c = (4/(1.12 \times 100))^2/\pi = 4.06 \times 10^{-4}\,\mathrm{m} = 0.41\,\mathrm{mm}\).
Q: A wide titanium plate (\(K_{IC} = 60\,\mathrm{MPa\,m^{1/2}}\)) has a central crack 16 mm long. At what stress does it fracture?
A: \(a = 0.0080\,\mathrm{m}\), \(\sigma = 60/\sqrt{\pi \times 0.0080} = 378\,\mathrm{MPa}\).
Q: A stress varies between +120 MPa and −60 MPa. Find \(\sigma_a\), \(\sigma_m\) and \(R\).
A: \(\sigma_a = 90\,\mathrm{MPa}\), \(\sigma_m = 30\,\mathrm{MPa}\), \(R = -60/120 = -0.5\).
Q: A part has lives \(N_1 = 2.0 \times 10^5\) and \(N_2 = 5.0 \times 10^4\) cycles at two stress levels. It has had \(5.0 \times 10^4\) cycles at level 1. How many at level 2 remain to failure?
A: Fraction used \(= 0.25\). Remaining \(0.75 \times 5.0 \times 10^4 = 37\,500\) cycles.
Q: A solder melting at 217 °C is used at 60 °C. Find the homologous temperature and say whether creep matters.
A: \(T/T_m = 333/490 = 0.68\). Far above 0.3 to 0.4, so creep is important.
Q: A notched bar at −30 °C absorbs 8 J; at 20 °C it absorbs 90 J. What does this mean for a steel used at −30 °C?
A: The steel is below its ductile-to-brittle transition, so it may fracture in a brittle way. Choose a grade tough at that temperature.
Q: Suggest a non-destructive test to find a crack at the surface of a stainless steel (austenitic, non-magnetic) pipe.
A: Dye penetrant, since magnetic particle testing needs a ferromagnetic metal.
Q: A crack grows from 3 mm to a critical 15 mm in 60 000 cycles, and a part sees 500 cycles a day. Choose an inspection interval.
A: 120 days of growth, so inspect every 60 days.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by a fatigue limit, and name one kind of material that has one and one that does not.
A: A stress amplitude below which the material can survive an unlimited number of cycles [B1]. Many steels have one [B1]; aluminium alloys do not [B1].
Q: [4 marks] ★ A wide steel plate (\(K_{IC} = 60\,\mathrm{MPa\,m^{1/2}}\)) carries 240 MPa. Find the total length of the central crack that would cause fracture.
A: \(a_c = (60/240)^2/\pi\) [M1] \(= 0.0199\,\mathrm{m}\) [A1]
The total length is \(2a_c\) [M1] \(= 40\,\mathrm{mm}\) (39.8 mm) [A1]
Q: [5 marks] ★★ A broken axle has a surface that is smooth with curved marks around one point at a sharp shoulder, and a small rough area opposite. Explain what happened and give two changes to prevent it.
H: The curved marks and smooth area are a clue to the mechanism.
A: The axle failed by fatigue [B1]; a crack started at the shoulder, where stress is concentrated [B1], and grew cycle by cycle until the small remaining area broke suddenly, which shows the load was not high [B1]. Add a generous fillet radius at the shoulder [B1] and improve the surface finish or shot peen it [B1].
Q: [6 marks] ★★ A part follows \(N = 1000\,(\sigma_a/400)^{-1/0.090}\). Each day it sees 200 cycles at 280 MPa, 600 at 240 MPa and 2000 at 210 MPa. All are above the fatigue limit. Estimate its life in days.
H: Find the life at each stress, then the damage done in one day.
A: \(N_1 = 52\,600\), \(N_2 = 292\,000\), \(N_3 = 1\,290\,000\) [M1] [A1]
Damage per day \(= \dfrac{200}{52\,600} + \dfrac{600}{292\,000} + \dfrac{2000}{1\,290\,000} = 0.00741\) [M1] [A1]
Life \(= 1/0.00741\) [M1] \(= 135\) days [A1]
Q: [6 marks] ★★ A steel has a fatigue limit of 240 MPa and a tensile strength of 600 MPa. The stress at a point on a shaft swings between −40 MPa and 200 MPa. Find the mean stress, the amplitude, \(R\) and the Goodman safety factor.
H: Mean and amplitude come from the sum and difference of the extremes.
A: \(\sigma_m = (200 - 40)/2 = 80\,\mathrm{MPa}\) [B1] and \(\sigma_a = (200 + 40)/2 = 120\,\mathrm{MPa}\) [B1]
\(R = -40/200 = -0.20\) [B1]
\(\dfrac{1}{n} = \dfrac{120}{240} + \dfrac{80}{600}\) [M1] \(= 0.633\) [A1], so \(n = 1.58\) [A1]
Q: [5 marks] ★★ A creep test gives a strain of 0.82% at 1500 h and 1.18% at 4500 h, both in the secondary stage. The part fails its design if the strain reaches 1.5%. Estimate when.
H: Find the steady strain rate first.
A: Rate \(= (1.18 - 0.82)/3000\) [M1] \(= 1.2 \times 10^{-4}\,\%\,\mathrm{h^{-1}}\) [A1]
Time \(= 4500 + (1.5 - 1.18)/(1.2 \times 10^{-4})\) [M1] \(= 7170\,\mathrm{h}\) [A1]
This assumes it stays in the secondary stage up to 1.5% [B1].
Q: [7 marks] ★★★ A gas cylinder has radius 300 mm and wall 8.0 mm, and holds gas at 4.0 MPa above atmosphere. The wall steel has \(K_{IC} = 30\,\mathrm{MPa\,m^{1/2}}\). (a) Find the hoop stress. (b) Show that it should leak before it bursts. (c) Would this still be true at 7.0 MPa?
H: \(\sigma = pr/t\) (from the stress chapter).
H: Compare \(a_c\) with the wall thickness.
A: (a) \(\sigma = pr/t = 4.0 \times 300/8.0\) [M1] \(= 150\,\mathrm{MPa}\) [A1]
(b) \(a_c = (30/150)^2/\pi = 12.7\,\mathrm{mm}\) [M1] [A1], larger than the 8 mm wall, so it leaks first [B1]
(c) \(\sigma = 263\,\mathrm{MPa}\), so \(a_c = 4.2\,\mathrm{mm}\) [M1], less than the wall: it could burst [A1]
Q: [6 marks] ★★★ Evaluate this statement: "If the working stress is well below the yield stress, the part cannot fail."
H: Think of three mechanisms that act below yield.
A: It is false [B1]. A crack can cause brittle fracture below yield if \(K\) reaches \(K_{IC}\) [B1]; repeated stresses can grow a crack by fatigue even when well below yield [B1]; at high temperature creep stretches a part under a low stress [B1]. Corrosion or wear can reduce the section, raising the stress [B1], and a slender strut can buckle below yield [B1].
:::

:::try Stretch for A*
Q: [6 marks] ★★★ For a wide plate with an edge crack, find the crack depth at which fracture and yield happen at the same stress for (a) S355 steel (\(\sigma_y = 355\), \(K_{IC} = 60\)) and (b) 6082-T6 aluminium (\(\sigma_y = 260\), \(K_{IC} = 30\)). (c) What does this tell an inspector?
H: Set \(\sigma_y = K_{IC}/(1.12\sqrt{\pi a})\).
H: Rearrange for \(a\).
A: (a) \(a = (60/(1.12 \times 355))^2/\pi\) [M1] \(= 7.25\,\mathrm{mm}\) [A1]
(b) \(a = (30/(1.12 \times 260))^2/\pi = 3.38\,\mathrm{mm}\) [M1] [A1]
(c) Cracks smaller than this are not critical at yield; larger ones cause brittle fracture below yield [B1]. The aluminium part is less tolerant, so the inspector must find cracks less than half the size. [B1]
Q: [6 marks] ★★★ A wide plate with \(K_{IC} = 40\,\mathrm{MPa\,m^{1/2}}\) carries 120 MPa. An edge crack in it is 3.0 mm deep and grows 0.020 mm per day. How many days are left before fracture?
H: Find the critical depth first.
H: Assume the growth rate stays constant; comment on this.
A: \(a_c = (40/(1.12 \times 120))^2/\pi\) [M1] \(= 28.2\,\mathrm{mm}\) [A1]
Days \(= (28.2 - 3.0)/0.020\) [M1] \(= 1260\) days [A1]
In reality growth speeds up as \(K\) rises with crack size [B1], so the true time is shorter and inspections must be far more frequent. [B1]
:::

:::quiz
? Which surface suggests fatigue?
- dull, fibrous and necked
+ smooth, with curved marks and a small rough area
- flat, bright and grainy all over
- stretched and twisted like toffee
> Beach marks form as a crack grows in stages; the small rough part is the final fracture.

? A steel part is loaded below its fatigue limit. It should
+ survive any number of cycles
- fail after exactly a million cycles
- fail within a thousand cycles
- creep at room temperature
> Below the limit, cycles do no damage in this model. Corrosion or damage can still spoil it.

? In \(K = Y\sigma\sqrt{\pi a}\) for a central crack of total length 30 mm, \(a\) is
- 30 mm
+ 15 mm
- 60 mm
- 7.5 mm
> For a central crack, a is half the total length.

? The critical crack size of a material with twice the fracture toughness, at the same stress, is
- the same
- twice as large
- half as large
+ four times as large
> a_c is proportional to K_IC squared.

? Which is in the most danger of creep?
- steel at 20 °C
- aluminium at −20 °C
+ lead at 100 °C
- tungsten at 500 °C
> 373/600 = 0.62, well above 0.3 to 0.4. Tungsten melts at a very high temperature.

? A test that finds a void deep inside a thick steel weld is
- dye penetrant
- visual inspection
- magnetic particle
+ ultrasonic
> The other three see only the surface or just below it.

? Miner's rule adds
- the stress amplitudes of all blocks
+ the fractions of life used at each stress level
- the number of cycles at all levels
- the fatigue limits of the material
> Damage is the sum of n divided by N for each level.

? The impact energy of a mild steel falls sharply as temperature drops. This shows
- creep
+ a ductile-to-brittle transition
- work hardening
- a fatigue limit
> Below the transition the steel breaks with little energy, in a brittle way.
:::

:::checklist What you can now do
- [ ] I can tell ductile from brittle fracture by the surface and the energy absorbed, and explain the ductile-to-brittle transition.
- [ ] I can use \(K = Y\sigma\sqrt{\pi a}\) and \(K_{IC}\) to find a critical crack size or a safe stress.
- [ ] I can read an S–N curve, use a fatigue limit and apply Miner's rule.
- [ ] I can allow for mean stress with the Goodman line, and for a stress raiser with \(K_t\).
- [ ] I can explain how a fatigue crack starts, grows and ends, and how designers delay it.
- [ ] I can describe creep, read a creep curve and say when creep matters.
- [ ] I can name corrosion, wear and buckling as failures and link them to the evidence.
- [ ] I can choose destructive and non-destructive tests for a job.
:::

## Limits of the model

- \(K = Y\sigma\sqrt{\pi a}\) assumes a brittle-like crack in a wide, thick part with little yielding at the tip; very ductile materials need other methods.
- S–N curves are for smooth test pieces; size, surface and temperature all change the life. The Goodman line allows for mean stress only roughly.
- Miner's rule ignores the order of loads and is only a first estimate.
- Real crack growth speeds up with crack size; first-year courses use the Paris law to integrate it.

:::recap
- Failure is losing the ability to do the job: fracture, fatigue, creep, corrosion, wear, buckling.
- Ductile fracture stretches and absorbs energy; brittle fracture does not. Some steels turn brittle in the cold.
- \(K = Y\sigma\sqrt{\pi a}\); fracture at \(K_{IC}\). Edge crack \(Y = 1.12\); central crack \(Y = 1\) with \(a\) half the length. Use metres.
- Fatigue: \(\sigma_a\), \(\sigma_m\), S–N curve, limit in many steels, Miner \(\sum n_i/N_i = 1\). Crack starts at a stress raiser, grows, then breaks suddenly.
- A tensile mean stress shortens fatigue life: Goodman \(\sigma_a/\sigma_e + \sigma_m/\sigma_{ts} = 1/n\).
- Creep matters above about 0.3 to 0.4 of \(T_m\) in kelvin. Stages: primary, secondary, tertiary.
- Inspect often enough to see a crack twice before it is critical. Choose NDT by material and flaw position.
:::

:::links
- watch: [Materials science](https://efficientengineer.com/materials-science/) · The Efficient Engineer · fracture, fatigue and creep explained with animation
- practise: [Strength of materials questions](https://www.indiabix.com/civil-engineering/strength-of-materials/) · IndiaBIX · multiple-choice practice [unofficial]
- explore: [Brittle fracture](https://www.doitpoms.ac.uk/tlplib/brittle_fracture/index.php) · DoITPoMS, University of Cambridge · cracks and toughness
- explore: [Creep](https://www.doitpoms.ac.uk/tlplib/creep/index.php) · DoITPoMS · creep stages and temperature
- read: [Fracture mechanics](https://mechanicalc.com/reference/fracture-mechanics) · MechaniCalc · more geometry factors
- read: [Fatigue crack growth](https://mechanicalc.com/reference/fatigue-crack-growth) · MechaniCalc · what a first-year course does next

Links checked 23 December 2026.
:::

Next: [Dynamics for engineers](#eng.dynamics)

@chapter eng.vibrations
@title Vibrations
@level a2
@paper First-year degree: dynamics and vibration
@time 7–9 hours
@summary Every machine and structure has frequencies at which it likes to shake. You will model it as a mass on a spring with a damper, find its natural frequency, predict how hard it shakes when something drives it, and design mounts that keep the shaking where it belongs.

:::why
A washing machine that walks across the floor, a footbridge that sways, a car that bounces after a bump and a drill that numbs your hands all obey the same equation. Vibration causes noise, discomfort and fatigue cracks, and sometimes collapse. A few lines of calculation at the design stage cost far less than a repair after it is built.
:::

## Before you start

You need simple harmonic motion, damping and resonance in words from [Oscillations](#phys.oscillations), [second order differential equations](#math.fm.de2) if you have met them, [complex numbers](#math.p3.complex) for one proof, and Newton's second law from [Dynamics for engineers](#eng.dynamics).

:::try Warm-up
Q: (#phys.oscillations) A mass in simple harmonic motion completes 5 oscillations in 2.0 s. Find its frequency and angular frequency.
A: \(f = 5/2.0 = 2.5\,\mathrm{Hz}\) and \(\omega = 2\pi f = 15.7\,\mathrm{rad\,s^{-1}}\).
Q: (#phys.solids) A spring stretches 40 mm under a 10 N load. Find its stiffness in \(\mathrm{N\,m^{-1}}\).
A: \(k = F/x = 10/0.040 = 250\,\mathrm{N\,m^{-1}}\).
Q: (#math.fm.de2) Solve the auxiliary equation \(\lambda^2 + 4\lambda + 13 = 0\).
A: \(\lambda = \dfrac{-4 \pm \sqrt{16 - 52}}{2} = -2 \pm 3\mathrm i\): an oscillation that dies away.
:::

## Mass, spring and damper

Pull a ruler that overhangs a desk and let go. It springs back, overshoots, springs back again, and the swings shrink until it is still. Two things are needed for that: something with **mass**, which keeps going once it moves, and something **springy**, which pulls it back. The energy swaps between kinetic energy of the mass and strain energy of the spring. Friction and air drain it away.

Engineers strip a real object down to three parts.

:::def Stiffness, \(k\)
The force needed to deflect a spring or structure by unit distance: \(k = F/x\), in \(\mathrm{N\,m^{-1}}\).
:::

:::def Viscous damper
An element whose force opposes motion and is proportional to velocity: \(F = c\dot x\). The **damping coefficient** \(c\) has units \(\mathrm{N\,s\,m^{-1}}\). A car's shock absorber is one.
:::

:::def Degrees of freedom
The number of independent coordinates needed to describe the position of every mass in the model. A model with one mass moving in one direction has one degree of freedom.
:::

Here \(\dot x\) means \(\mathrm dx/\mathrm dt\), the velocity, and \(\ddot x\) means \(\mathrm d^2x/\mathrm dt^2\), the acceleration.

:::html
<figure class="fig small"><svg viewBox="0 0 300 226" role="img" aria-label="A mass hanging from a fixed support by a spring of stiffness k and, beside it, a damper with damping coefficient c. A force F of t acts downwards on the mass, and the displacement x is measured downwards from the equilibrium position."><path class="ln thick" d="M60 18L190 18"/><path class="ln thin" d="M60 18l7 -7M72 18l7 -7M84 18l7 -7M96 18l7 -7M108 18l7 -7M120 18l7 -7M132 18l7 -7M144 18l7 -7M156 18l7 -7M168 18l7 -7M180 18l7 -7"/><path class="ln" d="M95 18L95 26L104 29.5L86 36.5L104 43.5L86 50.5L104 57.5L86 64.5L104 71.5L86 78.5L104 85.5L86 92.5L104 99.5L86 106.5L95 110L95 118"/><path class="ln" d="M155 18L155 68"/><path class="ln thick" d="M147 68L163 68"/><path class="ln" d="M143 54L143 84L167 84L167 54"/><path class="ln" d="M155 84L155 118"/><rect class="fm s-ink sw1" x="70" y="118" width="110" height="44" rx="4"/><text class="tl" x="125" y="145" text-anchor="middle">mass m</text><text class="tl" x="67" y="72" text-anchor="middle">k</text><text class="tl" x="184" y="72" text-anchor="middle">c</text><path class="c1 sw2" d="M125 164L125 202" marker-end="url(#ahs)"/><text class="tl" x="134" y="196">F(t)</text><path class="ln-m thin dash" d="M187 140L232 140"/><path class="c3 sw2" d="M222 140L222 186" marker-end="url(#ahs)"/><text class="tl" x="231" y="172">x</text><text class="ts" x="236" y="138">rest</text><text class="ts" x="236" y="151">position</text></svg><figcaption>The mass–spring–damper model. One coordinate x, measured from the resting position, says where the mass is.</figcaption></figure>
:::

The model sounds crude, but it works. The body of a car on its suspension, a water tower swaying on its legs, a motor on rubber mounts and a floor bouncing under a dancer all behave very nearly like this, at least at their lowest frequency.

Newton's second law gives the **equation of motion**. Take \(x\) downwards. The spring pulls back with \(kx\), the damper resists with \(c\dot x\), and an outside force \(F(t)\) may push.

:::formula Equation of motion
\[m\ddot x + c\dot x + kx = F(t)\]
\(m\) is the mass in kg, \(c\) the damping coefficient, \(k\) the stiffness and \(x\) the displacement **from the static equilibrium position**.
:::

:::proof Why gravity drops out
A hanging mass stretches the spring by \(\delta_{st}\) before it moves at all, with \(k\delta_{st} = mg\). (Equilibrium.)

Measure \(x\) downwards from there. The spring's total stretch is \(\delta_{st} + x\).

Newton's second law: \(m\ddot x = mg - k(\delta_{st} + x) - c\dot x + F(t)\).

Since \(mg = k\delta_{st}\), those two terms cancel: \(m\ddot x = -kx - c\dot x + F(t)\).

So gravity does not appear, provided \(x\) starts from the resting position.
:::

## Stiffness of real things

Very often the "spring" is not a coil. It is a beam, a rod, a rubber pad or a combination. Anything that deflects in proportion to the load has a stiffness. From the deflection results in [Bending stress and deflection](#eng.bending), with the load where the mass is:

| Structure | Stiffness \(k\) |
|---|---|
| Rod or cable in tension, length \(L\), area \(A\) | \(\dfrac{EA}{L}\) |
| Cantilever, load at the free end | \(\dfrac{3EI}{L^3}\) |
| Simply supported beam, load at the middle | \(\dfrac{48EI}{L^3}\) |

\(E\) is Young's modulus and \(I\) the second moment of area of the cross-section. For a rectangle of width \(b\) and depth \(h\) in the direction of bending, \(I = bh^3/12\). For a solid round shaft of diameter \(d\), \(I = \pi d^4/64\).

### Springs together

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Left: two springs side by side, in parallel, both joining a support to the same mass; the total stiffness is k1 plus k2. Right: two springs one below the other, in series; one over the total stiffness equals one over k1 plus one over k2."><path class="ln thick" d="M30 16L130 16"/><path class="ln thin" d="M30 16l7 -7M42 16l7 -7M54 16l7 -7M66 16l7 -7M78 16l7 -7M90 16l7 -7M102 16l7 -7M114 16l7 -7"/><path class="ln" d="M55 16L55 24L64 27.8L46 35.2L64 42.8L46 50.2L64 57.8L46 65.2L64 72.8L46 80.2L64 87.8L46 95.2L64 102.8L46 110.2L55 114L55 122"/><path class="ln" d="M105 16L105 24L114 27.8L96 35.2L114 42.8L96 50.2L114 57.8L96 65.2L114 72.8L96 80.2L114 87.8L96 95.2L114 102.8L96 110.2L105 114L105 122"/><rect class="fm s-ink sw1" x="34" y="122" width="92" height="24" rx="3"/><text class="tl" x="34" y="70" text-anchor="middle">k<tspan class="ts" dy="3">1</tspan></text><text class="tl" x="127" y="70" text-anchor="middle">k<tspan class="ts" dy="3">2</tspan></text><text class="tl tb" x="80" y="168" text-anchor="middle">parallel</text><text class="tl" x="80" y="186" text-anchor="middle">k = k₁ + k₂</text><path class="ln thick" d="M210 16L290 16"/><path class="ln thin" d="M210 16l7 -7M222 16l7 -7M234 16l7 -7M246 16l7 -7M258 16l7 -7M270 16l7 -7M282 16l7 -7"/><path class="ln" d="M250 16L250 24L259 27L241 33L259 39L241 45L259 51L241 57L250 60L250 68"/><path class="ln" d="M250 68L250 76L259 79.2L241 85.5L259 91.8L241 98.2L259 104.5L241 110.8L250 114L250 122"/><circle class="fi" cx="250" cy="68" r="2.5"/><rect class="fm s-ink sw1" x="222" y="122" width="56" height="24" rx="3"/><text class="tl" x="274" y="46" text-anchor="middle">k<tspan class="ts" dy="3">1</tspan></text><text class="tl" x="274" y="100" text-anchor="middle">k<tspan class="ts" dy="3">2</tspan></text><text class="tl tb" x="250" y="168" text-anchor="middle">series</text><text class="tl" x="250" y="186" text-anchor="middle">1/k = 1/k₁ + 1/k₂</text></svg><figcaption>Springs in parallel share the load, so their stiffnesses add. Springs in series each carry the whole load, so their deflections add.</figcaption></figure>
:::

:::key Combining stiffnesses
**Parallel** (same deflection, forces add): \(k = k_1 + k_2\).

**Series** (same force, deflections add): \(\dfrac1k = \dfrac{1}{k_1} + \dfrac{1}{k_2}\).

Four identical mounts under one machine all deflect together, so they are in parallel: \(k = 4k_{\text{mount}}\).
:::

A mass held between two springs, one above and one below, is also a **parallel** arrangement, although the picture looks like a chain: both springs deflect by the same \(x\), and their forces on the mass add.

:::eg A motor is bolted to the free end of a flat steel cantilever 300 mm long, 50 mm wide and 6.0 mm thick. Take \(E = 210\,\mathrm{GPa}\). Find the stiffness at the motor.
**Second moment of area** (it bends through its thickness):
\[I = \frac{50 \times 6.0^3}{12} = 900\,\mathrm{mm^4}\] [M1]

**Stiffness:** in N and mm,
\[k = \frac{3EI}{L^3} = \frac{3 \times 210\,000 \times 900}{300^3} = 21.0\,\mathrm{N\,mm^{-1}}\] [M1] [A1]

So \(k = 21.0\,\mathrm{kN\,m^{-1}}\).

**Check.** A 100 N load would bend the end by \(100/21.0 = 4.8\,\mathrm{mm}\). That is believable for a flat bar of this size. Doubling the thickness would make it eight times stiffer.
:::

## Free vibration without damping

Pull the mass down, let go and leave it: \(F(t) = 0\). Ignore damping for now, so \(m\ddot x + kx = 0\), or \(\ddot x = -\dfrac km x\). The acceleration is proportional to the displacement and towards the rest position: simple harmonic motion.

:::def Natural frequency
The frequency at which a system vibrates when it is disturbed and then left alone. In rad s⁻¹ it is \(\omega_n\), and in hertz \(f_n = \omega_n/2\pi\).
:::

:::formula Undamped natural frequency
\[\omega_n = \sqrt{\frac km} \qquad f_n = \frac{\omega_n}{2\pi} \qquad T = \frac{1}{f_n}\]
The motion is \(x = A\cos\omega_n t + B\sin\omega_n t\). The constants \(A\) and \(B\) come from the starting position and velocity; the frequency does not depend on them.
:::

:::proof Checking the solution by substitution
Differentiate \(x = A\cos\omega_n t + B\sin\omega_n t\) twice: \(\ddot x = -\omega_n^2 x\). (Each differentiation brings out \(\omega_n\), and two change the sign.)

Put this into the equation: \(m(-\omega_n^2 x) + kx = 0\).

That holds for all \(t\) only if \(k - m\omega_n^2 = 0\), so \(\omega_n^2 = k/m\).

With two free constants, this is the general solution. The method for finding it is in [Second order differential equations](#math.fm.de2).
:::

A stiffer spring raises the frequency; more mass lowers it. Both act through a square root: four times the stiffness only doubles \(f_n\).

### From the static deflection

There is a shortcut that needs neither \(m\) nor \(k\). Since \(k\delta_{st} = mg\), we have \(k/m = g/\delta_{st}\).

:::key Natural frequency from static deflection
\[\omega_n = \sqrt{\frac{g}{\delta_{st}}}\]
\(\delta_{st}\) is the amount the mass sags the spring or structure under its own weight, in metres. A large static deflection means a low natural frequency.
:::

This is very useful on site: measure or calculate how far something sags, and you know roughly how fast it will bounce.

:::eg A floor sags 1.5 mm at its centre under its own weight and fittings. Estimate its natural frequency.
\[\omega_n = \sqrt{\frac{9.81}{0.0015}} = 80.9\,\mathrm{rad\,s^{-1}}\] [M1]
\(f_n = \dfrac{80.9}{2\pi} = 12.9\,\mathrm{Hz}\) [A1]

**Decision.** Walking pushes a floor about twice a second, far below 12.9 Hz, so walking alone will not make it resonate strongly. A floor sagging 15 mm would have \(f_n = 4.1\,\mathrm{Hz}\), close to the range of dancing and jumping, and would need a closer look.
:::

:::eg A steel strip, as in the last section, has \(k = 21.0\,\mathrm{kN\,m^{-1}}\) and carries an 8.0 kg motor at its free end. Ignoring the mass of the strip, find the natural frequency. A pad with stiffness \(12\,\mathrm{kN\,m^{-1}}\) is then fitted between the motor and the strip. Find the new frequency.
\[\omega_n = \sqrt{\frac{21\,000}{8.0}} = 51.2\,\mathrm{rad\,s^{-1}}, \quad f_n = 8.15\,\mathrm{Hz}\] [M1] [A1]

The pad and the strip carry the same force and their deflections add, so they are in **series**:
\[\frac1k = \frac{1}{21} + \frac{1}{12}\] [M1]
\(k = 7.64\,\mathrm{kN\,m^{-1}}\) [A1]

\(f_n = \dfrac{1}{2\pi}\sqrt{\dfrac{7640}{8.0}} = 4.92\,\mathrm{Hz}\) [A1]

**Check.** A series combination must be softer than the softer of the two (7.64 is less than 12), and the frequency has fallen, as it should.
:::

### Starting conditions: knocks and drops

The frequency is fixed by \(m\) and \(k\), but the **size** of a free vibration comes from how it was started. Put \(t = 0\) into \(x = A\cos\omega_n t + B\sin\omega_n t\) and into its derivative. With starting displacement \(x_0\) and starting velocity \(v_0\),

\[x = x_0\cos\omega_n t + \frac{v_0}{\omega_n}\sin\omega_n t \qquad \text{amplitude} = \sqrt{x_0^2 + \left(\frac{v_0}{\omega_n}\right)^2}\]

A system at rest that receives a sharp knock has \(x_0 = 0\): it swings with amplitude \(v_0/\omega_n\). Its greatest acceleration is \(\omega_n^2 \times\) amplitude \(= \omega_n v_0\). That one line is the basis of packaging design.

:::eg A 4.0 kg instrument is packed on foam of stiffness \(40\,\mathrm{kN\,m^{-1}}\) inside a rigid case. The case is dropped 0.50 m and stops dead. Find the greatest compression of the foam and the greatest acceleration of the instrument. Would softer foam of \(10\,\mathrm{kN\,m^{-1}}\) be better?
**Speed at impact:** \(v_0 = \sqrt{2 \times 9.81 \times 0.50} = 3.13\,\mathrm{m\,s^{-1}}\) [B1]

\[\omega_n = \sqrt{40\,000/4.0} = 100\,\mathrm{rad\,s^{-1}}\] [M1]

**Compression** \(\approx v_0/\omega_n = 31\,\mathrm{mm}\); **acceleration** \(= \omega_n v_0 = 313\,\mathrm{m\,s^{-2}}\), about \(32g\) [A1] [A1]

**Softer foam:** \(\omega_n = 50\), so the compression is 63 mm and the acceleration \(157\,\mathrm{m\,s^{-2}}\), about \(16g\). [M1] [A1]

**Decision.** The softer foam halves the acceleration but needs twice the space. Use it if the case has at least 70 mm of foam to spare; otherwise the instrument bottoms out on the hard case and the shock is far worse. [B1]

**Check.** Gravity alone compresses the stiff foam by only about 1 mm, so ignoring it during the impact is reasonable.
:::

### Levers and linkages: equivalent stiffness

A spring often acts through a lever, as in most car suspensions. Then the stiffness "felt" by the mass is not \(k\). If the mass is a distance \(L\) from the pivot and the spring a distance \(a\) from it, the equivalent stiffness at the mass is

\[k_{eq} = k\left(\frac aL\right)^2\]

:::proof Why the lever ratio is squared
Move the mass by \(x\). The spring deflects by \(xa/L\). (Similar triangles, small angles.)

The energy stored is \(\tfrac12 k (xa/L)^2\).

A single spring \(k_{eq}\) at the mass would store \(\tfrac12 k_{eq}x^2\). Equate them: \(k_{eq} = k(a/L)^2\).
:::

The square comes in twice: the spring deflects less than the mass moves, and its force has a shorter lever arm. The same energy idea gives \(\omega_n\) for awkward systems: in free vibration the greatest strain energy, \(\tfrac12 kX^2\), turns completely into the greatest kinetic energy, \(\tfrac12 m(\omega_n X)^2\).

:::eg A 5.0 kg lamp head is at the end of a light arm 600 mm long. The arm is pivoted at the other end and held level by a spring of stiffness \(8.0\,\mathrm{kN\,m^{-1}}\) acting 150 mm from the pivot. Find the natural frequency.
\[k_{eq} = 8000 \times \left(\frac{150}{600}\right)^2 = 500\,\mathrm{N\,m^{-1}}\] [M1] [A1]

\(\omega_n = \sqrt{500/5.0} = 10\,\mathrm{rad\,s^{-1}}\), \(f_n = 1.59\,\mathrm{Hz}\) [M1] [A1]

**Check.** Using \(k = 8000\) directly would give 6.4 Hz, four times too high. The arm's own mass would lower the true frequency a little.
:::

## Damping

Real vibrations die away. Add the damper back: \(m\ddot x + c\dot x + kx = 0\). Trying \(x = e^{\lambda t}\) gives the auxiliary equation \(m\lambda^2 + c\lambda + k = 0\), with

\[\lambda = \frac{-c \pm \sqrt{c^2 - 4mk}}{2m}\]

The sign of \(c^2 - 4mk\) decides the behaviour, so engineers compare \(c\) with the value that makes it zero.

:::def Critical damping coefficient
The smallest damping coefficient for which a displaced system returns to rest without oscillating: \(c_c = 2\sqrt{km}\).
:::

:::def Damping ratio, \(\zeta\)
The actual damping coefficient divided by the critical one: \(\zeta = \dfrac{c}{c_c} = \dfrac{c}{2\sqrt{km}}\). It has no units. (\(\zeta\) is the Greek letter zeta.)
:::

| Damping | \(\zeta\) | What the mass does | Example |
|---|---|---|---|
| none | 0 | oscillates for ever | an ideal model only |
| light (underdamped) | \(0 < \zeta < 1\) | oscillates, swings shrinking | a guitar string; most structures |
| critical | \(\zeta = 1\) | returns as fast as possible without crossing zero | an instrument needle |
| heavy (overdamped) | \(\zeta > 1\) | creeps back slowly, no oscillation | a fire door closer set stiff |

Bare structures have very little damping: a welded steel frame may have \(\zeta\) of about 0.01. A car suspension is designed to have about 0.2 to 0.4.

:::formula Light damping
\[x = Xe^{-\zeta\omega_n t}\cos(\omega_d t - \varphi) \qquad \omega_d = \omega_n\sqrt{1 - \zeta^2}\]
\(\omega_d\) is the **damped natural frequency**. \(X\) and \(\varphi\) depend on how the motion started. The factor \(e^{-\zeta\omega_n t}\) is the shrinking envelope.
:::

:::proof Checking the light-damping solution, and finding \(\omega_d\)
Divide \(m\ddot x + c\dot x + kx = 0\) by \(m\). Since \(c/m = 2\zeta\omega_n\) and \(k/m = \omega_n^2\),
\[\ddot x + 2\zeta\omega_n\dot x + \omega_n^2 x = 0\]

Try \(x = Xe^{-\sigma t}\cos\psi\), with \(\psi = \omega_d t - \varphi\), leaving the rate \(\sigma\) and the frequency \(\omega_d\) to be found.

By the product rule,
\[\dot x = Xe^{-\sigma t}(-\sigma\cos\psi - \omega_d\sin\psi)\]

Differentiate again:
\[\ddot x = Xe^{-\sigma t}\left[(\sigma^2 - \omega_d^2)\cos\psi + 2\sigma\omega_d\sin\psi\right]\]

Substitute both into the equation and cancel \(Xe^{-\sigma t}\), which is never zero. The sine terms are \((2\sigma\omega_d - 2\zeta\omega_n\omega_d)\sin\psi\). The cosine terms are \((\sigma^2 - \omega_d^2 - 2\zeta\omega_n\sigma + \omega_n^2)\cos\psi\).

Their sum must be zero at every instant. At instants when \(\cos\psi = 0\) only the sine terms are left, and when \(\sin\psi = 0\) only the cosine terms, so each bracket is zero on its own.

The sine bracket, with \(\omega_d\) not zero, gives \(\sigma = \zeta\omega_n\): the envelope decays at that rate.

The cosine bracket then reads \(\omega_n^2 - \zeta^2\omega_n^2 - \omega_d^2 = 0\), so
\[\omega_d = \omega_n\sqrt{1 - \zeta^2}\]

This is real only when \(\zeta < 1\), which is what light damping means. The two constants \(X\) and \(\varphi\) are left free for the starting displacement and velocity.
:::

For light damping \(\omega_d\) is very close to \(\omega_n\): with \(\zeta = 0.1\) it is only 0.5% lower.

The two graphs show a mass with \(f_n = 1\,\mathrm{Hz}\), pulled to \(x = 1\) and released from rest.

:::plot Light damping (ζ = 0.1) overshoots and swings; critical damping (ζ = 1) returns without crossing zero.
--f "exp(-0.2*pi*x)*(cos(2*pi*sqrt(0.99)*x)+0.1/sqrt(0.99)*sin(2*pi*sqrt(0.99)*x))+0*sqrt(3-x)" --f "(1+2*pi*x)*exp(-2*pi*x)+0*sqrt(3-x)" --label "ζ = 0.1" --label "ζ = 1" --x 0 3.5 --y -0.9 1.5 --xlabel "t / s" --ylabel "x" --legend tr
:::

:::plot Heavy damping (ζ = 3) is slower to return than critical damping (ζ = 1).
--f "(1+2*pi*x)*exp(-2*pi*x)+0*sqrt(3-x)" --f "1.0303*exp(-1.078*x)-0.0303*exp(-36.621*x)+0*sqrt(3-x)" --label "ζ = 1" --label "ζ = 3" --x 0 3.5 --y 0 1.5 --xlabel "t / s" --ylabel "x" --legend tr
:::

### Critical and heavy damping

With \(\zeta = 1\) the auxiliary equation has one repeated root, \(\lambda = -\omega_n\). A mass released from rest at \(x_0\) then follows

\[x = x_0(1 + \omega_n t)e^{-\omega_n t}\]

With \(\zeta > 1\) there are two different negative roots, and \(x\) is a sum of two dying exponentials with no sine or cosine in it. The slower of the two decides how long the return takes, so **more** damping beyond critical makes the system **slower**.

Critical damping is what you want when a device must settle quickly and be read or used again: weighing platforms, meters, a recoiling machine.

:::eg The 6.0 kg pan of a weighing machine rests on springs of total stiffness \(2.4\,\mathrm{kN\,m^{-1}}\). Choose the damper for critical damping, and find how far the pan is from rest 0.25 s after it is released from 10 mm. Compare with \(\zeta = 0.20\).
\[c_c = 2\sqrt{km} = 2\sqrt{2400 \times 6.0} = 240\,\mathrm{N\,s\,m^{-1}}\] [M1] [A1]

\(\omega_n = \sqrt{2400/6.0} = 20\,\mathrm{rad\,s^{-1}}\), so \(\omega_n t = 5.0\) at 0.25 s [B1]

\(x = 10 \times (1 + 5.0) \times e^{-5.0} = 0.40\,\mathrm{mm}\) [M1] [A1]

**With \(\zeta = 0.20\)** the swings are still inside an envelope of about \(10 \times e^{-0.20 \times 5.0} = 3.7\,\mathrm{mm}\): nine times as far out, and still oscillating. [B1]

**Decision.** Fit the \(240\,\mathrm{N\,s\,m^{-1}}\) damper. Note that a heavy load on the pan increases \(m\), so \(\zeta\) falls below 1 and a little overshoot returns.
:::

The widget below is the oscillator from [Oscillations](#phys.oscillations), set to light damping. Watch the displacement–time trace: the swings shrink, but the time between peaks hardly changes.

:::html
<div class="widget" data-w="phys-shm" data-mode="shm" data-x0="0.05" data-f="0.5" data-damp="light"></div>
:::

The next widget works with engineering values: a mass, a stiffness and a damping coefficient. It opens on the motor and strip above with a small amount of damping. Increase \(\zeta\) step by step and find the value at which the mass stops overshooting. Then change \(m\) and watch \(f_n\) and \(\zeta\) both move.

:::html
<div class="widget" data-w="eng-vibration" data-mode="free" data-m="8" data-k="21000" data-c="40"></div>
:::

You should have found that overshoot vanishes at \(\zeta = 1\), and that adding mass lowers both the natural frequency and, for the same damper, the damping ratio.

### Measuring damping: the logarithmic decrement

Damping cannot be read off a drawing. It is measured: pluck the structure, record the decay and compare two peaks.

:::def Logarithmic decrement, \(\delta\)
The natural logarithm of the ratio of two successive peak displacements on the same side: \(\delta = \ln(x_1/x_2)\).
:::

:::key Damping from a decay trace
\[\delta = \frac1N \ln\frac{x_0}{x_N} \qquad \delta = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}} \qquad \zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}}\]
\(x_0\) and \(x_N\) are peaks \(N\) cycles apart. For light damping \(\zeta \approx \delta/2\pi\).
:::

:::proof Why the decrement depends only on \(\zeta\)
Successive peaks are one damped period \(T_d = 2\pi/\omega_d\) apart, and the cosine has the same value at both.

So \(\dfrac{x_1}{x_2} = \dfrac{e^{-\zeta\omega_n t_1}}{e^{-\zeta\omega_n (t_1 + T_d)}} = e^{\zeta\omega_n T_d}\).

Take logarithms: \(\delta = \zeta\omega_n \times \dfrac{2\pi}{\omega_n\sqrt{1 - \zeta^2}} = \dfrac{2\pi\zeta}{\sqrt{1 - \zeta^2}}\).

The ratio is the same for every pair, so over \(N\) cycles \(x_0/x_N = e^{N\delta}\).
:::

Using peaks several cycles apart is more accurate, because a small error in reading each peak is shared between \(N\) cycles.

:::eg A 12 kg instrument frame is tapped. Its decay trace shows a peak of 8.0 mm, and five cycles later a peak of 2.0 mm. Each cycle takes 0.40 s. Find \(\zeta\), the stiffness and the damping coefficient.
\(\delta = \dfrac15 \ln\dfrac{8.0}{2.0} = 0.277\) [M1] [A1]

\[\zeta = \frac{0.277}{\sqrt{4\pi^2 + 0.277^2}} = 0.0441\] [M1] [A1]

**Frequencies:** \(\omega_d = 2\pi/0.40 = 15.71\,\mathrm{rad\,s^{-1}}\), and \(\omega_n = \omega_d/\sqrt{1 - \zeta^2} = 15.72\,\mathrm{rad\,s^{-1}}\) [B1]

**Stiffness:** \(k = m\omega_n^2 = 12 \times 15.72^2 = 2970\,\mathrm{N\,m^{-1}}\) [A1]

**Damping:** \(c = 2\zeta m\omega_n = 2 \times 0.0441 \times 12 \times 15.72 = 16.6\,\mathrm{N\,s\,m^{-1}}\) [A1]

**Check.** \(\delta/2\pi = 0.0441\), the light-damping estimate, agrees. The difference between \(\omega_d\) and \(\omega_n\) is only about 0.1%.
:::

:::eg A car has 300 kg of its body resting on each wheel. At rest the suspension spring of one wheel is compressed by 150 mm by this weight. Find the natural frequency of the body bounce, and choose a damping coefficient that gives \(\zeta = 0.30\).
**Frequency** from the static deflection:
\[\omega_n = \sqrt{9.81/0.150} = 8.09\,\mathrm{rad\,s^{-1}}, \quad f_n = 1.29\,\mathrm{Hz}\] [M1] [A1]

**Stiffness:** \(k = mg/\delta_{st} = 300 \times 9.81/0.150 = 19.6\,\mathrm{kN\,m^{-1}}\) [A1]

**Damper:** \(c_c = 2\sqrt{km} = 2\sqrt{19\,620 \times 300} = 4850\,\mathrm{N\,s\,m^{-1}}\), so \(c = 0.30 \times c_c = 1460\,\mathrm{N\,s\,m^{-1}}\) [M1] [A1]

**Decision and check.** \(f_d = 1.29 \times \sqrt{1 - 0.09} = 1.23\,\mathrm{Hz}\), close to the 1 to 1.5 Hz that passengers find comfortable, near the pace of walking. Critical damping would stop the bounce sooner but pass every sharp bump into the cabin. That is why \(\zeta\) is kept well below 1.
:::

## Forced vibration

Now something keeps pushing: an engine, a rotating part, footsteps or a wavy road. Take a harmonic force \(F_0 \sin\omega t\):

\[m\ddot x + c\dot x + kx = F_0\sin\omega t\]

At first the motion is a mixture, but the part at the natural frequency dies away through damping. What remains is the **steady state**: vibration at the **forcing** frequency \(\omega\), not at \(\omega_n\), with a fixed amplitude, lagging behind the force.

:::def Frequency ratio, \(r\)
The forcing frequency divided by the undamped natural frequency: \(r = \omega/\omega_n\).
:::

:::def Magnification factor, \(M\)
The steady amplitude divided by the static deflection that the force amplitude would cause: \(M = X/(F_0/k)\). Also called the dynamic amplification.
:::

:::formula Steady-state response
\[x = X\sin(\omega t - \varphi) \qquad X = \frac{F_0}{k} \times M\]
\[M = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}} \qquad \tan\varphi = \frac{2\zeta r}{1 - r^2}\]
\(\varphi\) is the **phase lag** of the displacement behind the force, between 0° and 180°. When \(r > 1\) the tangent is negative and the lag is more than 90°: add 180° to the negative angle your calculator gives.
:::

:::proof Deriving the response with complex numbers
Write the force as the imaginary part of \(F_0 e^{\mathrm j\omega t}\), and look for \(x = \operatorname{Im}(Ze^{\mathrm j\omega t})\), where \(Z\) is a complex number. (Engineers write j for \(\sqrt{-1}\); maths courses write i.)

Differentiating multiplies by \(\mathrm j\omega\): \((-m\omega^2 + \mathrm jc\omega + k)Z = F_0\).

So \(Z = \dfrac{F_0}{(k - m\omega^2) + \mathrm jc\omega}\). Divide top and bottom by \(k\): \(Z = \dfrac{F_0/k}{(1 - r^2) + \mathrm j\,2\zeta r}\), since \(m\omega^2/k = r^2\) and \(c\omega/k = 2\zeta r\).

The amplitude is \(|Z|\), the modulus of the top over the modulus of the bottom. The lag is the argument of the bottom. (See [Complex numbers](#math.p3.complex).)
:::

:::plot Magnification against frequency ratio. The less the damping, the taller and sharper the peak near r = 1.
--f "1/sqrt((1-x**2)**2+(0.2*x)**2)+0*sqrt(3-x)" --f "1/sqrt((1-x**2)**2+(0.6*x)**2)+0*sqrt(3-x)" --label "ζ = 0.1" --label "ζ = 0.3" --x 0 3.5 --y 0 6.5 --vline 1 --xlabel "r" --ylabel "M" --legend tr
:::

The curve has three regions, and knowing which one you are in tells you what will help.

| Region | \(M\) | Phase lag | What controls the amplitude |
|---|---|---|---|
| \(r\) well below 1 | about 1 | near 0° | **stiffness**: \(X \approx F_0/k\) |
| \(r\) near 1 | about \(\dfrac{1}{2\zeta}\) | 90° at \(r = 1\) | **damping**: \(X \approx F_0/(c\omega)\) |
| \(r\) well above 1 | about \(1/r^2\) | near 180° | **mass**: \(X \approx F_0/(m\omega^2)\) |

:::def Resonance
The large response that occurs when the forcing frequency is close to the natural frequency of a lightly damped system.
:::

At \(r = 1\) the formula gives exactly \(M = 1/(2\zeta)\). With \(\zeta = 0.01\), a force that would deflect a structure by 1 mm when steady makes it swing 50 mm each way. The very top of the curve is slightly below \(r = 1\), at \(r = \sqrt{1 - 2\zeta^2}\); for light damping the difference is negligible, and there is no peak at all if \(\zeta > 0.71\).

:::eg An 80 kg machine sits on springs with total stiffness \(200\,\mathrm{kN\,m^{-1}}\) and \(\zeta = 0.10\). It is pushed by a harmonic force of amplitude 150 N at 420 cycles per minute. Find the amplitude and phase lag, and the amplitude at resonance.
\[\omega_n = \sqrt{200\,000/80} = 50\,\mathrm{rad\,s^{-1}}\] [B1]

\(\omega = 420 \times 2\pi/60 = 43.98\,\mathrm{rad\,s^{-1}}\), so \(r = 0.880\) [B1]

\[M = \frac{1}{\sqrt{(1 - 0.880^2)^2 + (2 \times 0.10 \times 0.880)^2}} = 3.49\] [M1] [A1]

**Amplitude:** \(F_0/k = 150/200\,000 = 0.75\,\mathrm{mm}\), so \(X = 0.75 \times 3.49 = 2.62\,\mathrm{mm}\) [A1]

**Phase:** \(\tan\varphi = \dfrac{0.176}{1 - 0.774} = 0.778\), so \(\varphi = 37.9^\circ\) [A1]

**At resonance** (\(r = 1\), 477 per minute): \(X = 0.75 \times \dfrac{1}{2 \times 0.10} = 3.75\,\mathrm{mm}\) [B1]

**Check.** The answer at \(r = 0.88\) lies between the static value (0.75 mm) and the resonant value (3.75 mm), and the lag is below 90°, as it must be below resonance.
:::

In the widget, start with \(\omega\) well below \(\omega_n\) and raise it slowly. Watch the marker climb the response curve and the phase readout pass 90° as you go through resonance. Then increase \(\zeta\) and see the peak shrink.

:::html
<div class="widget" data-w="eng-vibration" data-mode="forced" data-m="80" data-k="200000" data-c="800"></div>
:::

You should have seen that damping matters enormously near \(r = 1\) and hardly at all far from it.

### Rotating out of balance

The most common source of a harmonic force is a rotor whose centre of mass is not on its axis. A small mass \(m_u\) at radius \(e\), turning at \(\omega\), produces a force of amplitude \(m_u e\omega^2\) (see balancing in [Rotating machinery](#eng.rotation)). Put this in place of \(F_0\) in \(X = (F_0/k)M\), with \(m\) the whole vibrating mass, and use \(k = m\omega_n^2\):

\[\begin{aligned} X &= \frac{F_0}{k}\,M = \frac{m_u e\,\omega^2}{k}\,M \\ &= \frac{m_u e}{m} \times \frac{\omega^2}{\omega_n^2}\,M = \frac{m_u e}{m} \times r^2 M \end{aligned}\]

The force now grows with the **square** of the speed. At very high speed \(r^2M \to 1\) and the amplitude settles at \(m_u e/m\): the machine shakes about its common centre of mass.

:::eg The drum unit of a washing machine has a total mass of 60 kg on a suspension with \(f_n = 3.0\,\mathrm{Hz}\) and \(\zeta = 0.20\). Wet clothes make an imbalance of 0.50 kg at a radius of 0.20 m. Find the amplitude when spinning at 1200 rev/min, and at the speed where \(r = 1\).
**Spinning:** \(\omega = 125.7\,\mathrm{rad\,s^{-1}}\), \(\omega_n = 2\pi \times 3.0 = 18.85\,\mathrm{rad\,s^{-1}}\), so \(r = 6.67\) [B1]

\[r^2 M = \frac{6.67^2}{\sqrt{(1 - 6.67^2)^2 + (2 \times 0.20 \times 6.67)^2}} = 1.02\] [M1]

\(\dfrac{m_u e}{m} = \dfrac{0.50 \times 0.20}{60} = 1.67\,\mathrm{mm}\), so \(X = 1.67 \times 1.02 = 1.70\,\mathrm{mm}\) [A1]

**At \(r = 1\)** (180 rev/min): \(r^2M = 1/(2\zeta) = 2.5\), so \(X = 4.17\,\mathrm{mm}\) [M1] [A1]

**Check.** The machine shakes more while it passes through 180 rev/min than at full spin, even though the force at 1200 rev/min is over 1500 N. Listen to a washing machine: the thumping comes as it speeds up and slows down.
:::

### Critical speeds of shafts

A rotor on a flexible shaft is a mass on a spring. When the rotation speed (in \(\mathrm{rad\,s^{-1}}\)) equals the natural frequency of bending, the shaft bows out and whirls violently. That speed is the **critical speed**. Designers keep the running speed well away from it, a margin of 25% being a common choice.

:::eg A 20 kg rotor is fixed at the middle of a steel shaft of diameter 30 mm, held in bearings 600 mm apart (treat the shaft as simply supported and ignore its mass). The motor runs at 2900 rev/min. Is the design safe? If not, try 40 mm. Take \(E = 210\,\mathrm{GPa}\).
**Stiffness:** \(I = \pi \times 30^4/64 = 39\,760\,\mathrm{mm^4}\).
\[k = \frac{48EI}{L^3} = \frac{48 \times 210\,000 \times 39\,760}{600^3} = 1856\,\mathrm{N\,mm^{-1}}\] [M1] [A1]

**Critical speed:** \(\omega_n = \sqrt{1.856 \times 10^6/20} = 304.6\,\mathrm{rad\,s^{-1}}\), which is \(2910\,\mathrm{rev/min}\) [M1] [A1]

**The 30 mm shaft would run at its critical speed.** It fails. [B1]

**40 mm:** \(I\) grows as \(d^4\), so \(k = 1856 \times (40/30)^4 = 5864\,\mathrm{N\,mm^{-1}}\) and the critical speed is \(5170\,\mathrm{rev/min}\) [M1] [A1]

**Decision.** 2900 rev/min is now 44% below the critical speed: safe. [B1]
:::

## Vibration isolation

Sometimes you cannot stop the force, but you can stop it reaching the floor. The machine is put on soft mounts. The floor then feels only the force passed through the spring and the damper.

:::def Transmissibility, \(TR\)
The amplitude of the force passed to the support divided by the amplitude of the force on the machine.
:::

:::formula Transmissibility
\[TR = \sqrt{\frac{1 + (2\zeta r)^2}{(1 - r^2)^2 + (2\zeta r)^2}}\]
The **isolation** is \(1 - TR\), usually quoted as a percentage.
:::

:::proof Why the transmissibility has that form
The only paths from the machine to the floor are the spring and the damper, so the force on the floor is \(f = kx + c\dot x\).

In the steady state \(x = X\sin(\omega t - \varphi)\), so \(\dot x = \omega X\cos(\omega t - \varphi)\).

Then \(f = kX\sin(\omega t - \varphi) + c\omega X\cos(\omega t - \varphi)\): two parts a quarter of a cycle (90°) apart.

Two such parts, of sizes \(P\) and \(Q\), add to one wave of amplitude \(\sqrt{P^2 + Q^2}\). So the amplitude of the force is
\[F_T = X\sqrt{k^2 + (c\omega)^2}\]

Divide by the amplitude \(F_0\) of the force on the machine, and use \(X = MF_0/k\):
\[TR = \frac{F_T}{F_0} = M\sqrt{1 + \left(\frac{c\omega}{k}\right)^2}\]

Now \(c = 2\zeta\sqrt{km}\), so \(c\omega/k = 2\zeta\omega\sqrt{m/k} = 2\zeta r\).

Put in \(M = 1/\sqrt{(1 - r^2)^2 + (2\zeta r)^2}\), and the formula follows.
:::

The same formula gives the ratio of amplitudes when the **base** shakes and you want to protect what sits on it: a microscope on a trembling floor, or a car body on a bumpy road.

:::plot Transmissibility. Every curve passes through TR = 1 at r = √2: only to the right of that point do mounts help.
--f "sqrt(1+(0.2*x)**2)/sqrt((1-x**2)**2+(0.2*x)**2)+0*sqrt(3.1-x)" --f "sqrt(1+x**2)/sqrt((1-x**2)**2+x**2)+0*sqrt(3.1-x)" --label "ζ = 0.1" --label "ζ = 0.5" --x 0 3.6 --y 0 6.5 --hline 1 --vline 1.414 --pt "1.414,1,r = √2@ne" --xlabel "r" --ylabel "TR" --legend tr
:::

:::key The isolation rule
- Isolation happens only if \(r > \sqrt2\), that is \(\omega > \sqrt2\,\omega_n\). So the mounts must be **soft**: a low \(\omega_n\).
- Below \(\sqrt2\) the mounts make things worse, most of all at \(r = 1\).
- Above \(\sqrt2\), **more damping means more force transmitted**, because the damper is another path to the floor. Damping is still needed to limit the amplitude while the machine passes through resonance on start-up.
- With no damping and \(r > 1\): \(TR = \dfrac{1}{r^2 - 1}\), a good first estimate.
:::

:::eg A 45 kg motor runs at 1500 rev/min on four identical mounts, each with \(\zeta = 0.05\). Choose the stiffness of the mounts to give at least 80% isolation.
**Target:** \(TR \le 0.20\). Estimate without damping: \(\dfrac{1}{r^2 - 1} = 0.20\), so \(r = \sqrt6 = 2.45\) [M1] [A1]

\(\omega = 157.1\,\mathrm{rad\,s^{-1}}\), so \(\omega_n = \omega/r = 64.1\,\mathrm{rad\,s^{-1}}\), and \(k = m\omega_n^2 = 185\,\mathrm{kN\,m^{-1}}\), or \(46\,\mathrm{kN\,m^{-1}}\) per mount [M1] [A1]

**Now include damping.** At \(r = 2.45\) with \(\zeta = 0.05\), \(TR = 0.206\): just short. [B1]

**Choose softer mounts**, \(44\,\mathrm{kN\,m^{-1}}\) each: \(k = 176\,\mathrm{kN\,m^{-1}}\), \(\omega_n = 62.5\), \(r = 2.51\), and \(TR = 0.194\) [M1] [A1]

**Decision.** 44 kN m⁻¹ per mount gives 81% isolation. [B1]

**Check two more things.** The static deflection is \(45 \times 9.81/176\,000 = 2.5\,\mathrm{mm}\), easy for a rubber mount. On start-up the motor passes through resonance at 597 rev/min, where \(TR = 10\): it must be run up quickly, or the mounts given more damping at the price of some isolation.
:::

### When the base shakes

Now turn the problem round. The floor moves with amplitude \(Y\), and you want the thing standing on it to move as little as possible. The spring and damper respond to the **difference** between the two movements, and the amplitude of the mass is

\[X = TR \times Y\]

with the same \(TR\) formula, where \(\omega\) is now the frequency of the floor.

:::proof Why a shaking base gives the same ratio
Let the floor move as \(y = Y\sin\omega t\) and the mass as \(x\). The spring is stretched by \(x - y\) and the damper is pulled at \(\dot x - \dot y\), so
\[m\ddot x = -k(x - y) - c(\dot x - \dot y)\]

Move the terms in \(x\) to the left:
\[m\ddot x + c\dot x + kx = ky + c\dot y\]

The left side is the same as for forced vibration. The right side acts as the force on the mass.

It is \(kY\sin\omega t + c\omega Y\cos\omega t\): two parts 90° apart, so one harmonic force of amplitude \(F_0 = Y\sqrt{k^2 + (c\omega)^2}\).

The steady amplitude is therefore \(X = M F_0/k = Y M\sqrt{1 + (c\omega/k)^2}\).

With \(c\omega/k = 2\zeta r\), that is \(X = TR \times Y\), the same ratio as for the force.
:::

The design rule is the same too: soft mounts, with \(\omega_n\) well below \(\omega/\sqrt2\). This is why sensitive instruments sit on heavy tables with very soft legs, and why buildings near railways are sometimes put on rubber bearings.

:::eg A 40 kg microscope stands on a floor that vibrates at 25 Hz with an amplitude of \(2.0\,\mathrm{\mu m}\). The microscope must move by no more than \(0.25\,\mathrm{\mu m}\). Choose the total stiffness of its mounts, ignoring damping.
**Target:** \(TR = 0.25/2.0 = 0.125\) [B1]

\(\dfrac{1}{r^2 - 1} = 0.125\) gives \(r^2 = 9\), so \(r = 3\) [M1] [A1]

\(f_n = 25/3 = 8.33\,\mathrm{Hz}\), \(\omega_n = 52.4\,\mathrm{rad\,s^{-1}}\), so \(k = 40 \times 52.4^2 = 110\,\mathrm{kN\,m^{-1}}\) [M1] [A1]

**Check.** The static deflection is \(9.81/52.4^2 = 3.6\,\mathrm{mm}\), which ordinary rubber or spring mounts can provide. Softer mounts would isolate even better, but the instrument would sway when touched. [B1]
:::

The widget shows the same motor as the isolation example. Move \(\omega\) through resonance and past \(\sqrt2\,\omega_n\), then increase \(\zeta\) and watch what happens to the transmissibility on each side of that point.

:::html
<div class="widget" data-w="eng-vibration" data-mode="isolate" data-m="45" data-k="176000" data-c="282"></div>
:::

You should have seen that damping lowers the resonant peak but raises the curve beyond \(r = \sqrt2\). Choosing \(\zeta\) is a compromise between start-up and running.

## Keeping vibration under control

When a calculation or a measurement shows a problem, the engineer has a short list of cures.

| Cure | What it does | Example |
|---|---|---|
| Stiffen | raises \(\omega_n\) above the forcing frequencies | bracing a machine frame; a deeper floor beam |
| Add mass | lowers \(\omega_n\) and reduces motion at high \(r\) | a heavy concrete base under a compressor |
| Add damping | cuts the resonant peak | viscous dampers in a bridge; rubber layers in a panel |
| Isolate | stops force passing to the support | engine mounts, building bearings |
| Balance | removes the force at source | weights added to a car wheel |
| Change the speed | moves \(r\) away from 1 | skipping quickly through a fan's critical speed |
| Tuned mass damper | a small extra mass on its own spring, tuned to the troublesome frequency, takes up the motion | swaying towers and footbridges |

The first move is always to work out which region you are in. Stiffening helps a structure forced below resonance; above resonance it can drag \(\omega_n\) up to the forcing frequency and make things far worse.

:::eg A 50 kg machine on a frame of stiffness \(2.0\,\mathrm{MN\,m^{-1}}\) with \(\zeta = 0.020\) runs at 30 Hz, where it produces a force of amplitude 40 N. Compare (a) doing nothing, (b) bracing the frame to double its stiffness, (c) bolting on 50 kg of extra mass. The same damping coefficient \(c\) applies in all three.
**Now:** \(f_n = 31.8\,\mathrm{Hz}\), so \(r = 0.942\): almost at resonance. \(M = 8.48\), \(X = 0.020 \times 8.48 = 0.170\,\mathrm{mm}\) [M1] [A1]

**Braced:** \(k = 4.0\,\mathrm{MN\,m^{-1}}\), \(f_n = 45.0\,\mathrm{Hz}\), \(r = 0.666\). Since \(c\) is unchanged, \(\zeta\) falls to 0.0141. \(M = 1.80\), and the static deflection halves: \(X = 0.010 \times 1.80 = 0.018\,\mathrm{mm}\) [M1] [A1]

**Heavier:** \(m = 100\,\mathrm{kg}\), \(f_n = 22.5\,\mathrm{Hz}\), \(r = 1.33\), \(\zeta = 0.0141\). \(M = 1.29\), \(X = 0.020 \times 1.29 = 0.026\,\mathrm{mm}\) [M1] [A1]

**Decision.** Brace it: the amplitude falls to about a tenth, and the running speed stays below resonance, so the machine never passes through it on start-up. Extra mass also helps, but every start and stop would cross 22.5 Hz. [B1]
:::

### The tuned mass damper

Fit a second, small mass \(m_a\) on its own spring \(k_a\) to the vibrating mass, with \(\sqrt{k_a/m_a}\) equal to the troublesome forcing frequency. At that frequency the small mass swings in just the way that its spring force cancels the outside force, and the main mass stands **still**.

\[k_a = m_a\omega^2 \qquad \text{amplitude of the small mass} = \frac{F_0}{k_a}\]

The system now has two masses, so **two degrees of freedom**, and two natural frequencies, one on each side of the old one. If the absorber is tuned to the original natural frequency and the mass ratio is \(\beta = m_a/m\), they are at

\[r^2 = 1 + \frac\beta2 \pm \sqrt{\beta + \frac{\beta^2}{4}}\]

In this formula \(r\) is not the forcing frequency over \(\omega_n\): it is each **new** natural frequency divided by the original one. A first-year course derives this with matrices, as in [Matrices](#math.fm.matrices).

:::eg A 60 kg machine frame has its natural frequency at the running speed, 25 Hz, where the force amplitude is 100 N. Design an undamped absorber with a 3.0 kg mass.
\[k_a = 3.0 \times (2\pi \times 25)^2 = 74.0\,\mathrm{kN\,m^{-1}}\] [M1] [A1]

**Its movement:** \(100/74\,000 = 1.35\,\mathrm{mm}\) each way, which the design must leave room for. [B1]

**New natural frequencies:** \(\beta = 3.0/60 = 0.05\), so \(r^2 = 1.025 \pm 0.225\), \(r = 0.894\) or \(1.118\): 22.4 Hz and 28.0 Hz. [M1] [A1]

**Check.** The absorber only works at 25 Hz. If the speed drifts by more than about 10%, the machine hits one of the new resonances. For a variable-speed machine, add damping to the absorber or choose another cure. [B1]
:::

### Finding the source by measurement

Engineers measure vibration with an **accelerometer** stuck to the structure and then split the signal into its frequencies (a **spectrum**, explained in [Signals](#eng.signals)). For harmonic motion of amplitude \(X\) at \(\omega\), the velocity amplitude is \(\omega X\) and the acceleration amplitude \(\omega^2 X\). The frequency of a peak points to its cause:

| Strong peak at | Likely cause |
|---|---|
| 1 × the rotation frequency | rotor out of balance |
| 2 × the rotation frequency | misaligned shafts |
| number of blades × rotation frequency | fan or pump blades passing a fixed part |
| the same frequency whatever the speed | a natural frequency of the structure |

A **hammer test**, one tap and a recording of the decay, finds \(f_n\) and \(\zeta\) of a real structure in seconds.

Vibration also harms people. For hand-held tools in Great Britain, the Control of Vibration at Work Regulations set a daily **exposure action value** of \(2.5\,\mathrm{m\,s^{-2}}\), above which the employer must act, and a **limit value** of \(5\,\mathrm{m\,s^{-2}}\) that must not be exceeded (both averaged over an eight-hour day). Softer handles, better balanced tools and shorter use are the usual answers.

:::eg A fan with six blades turns at 1450 rev/min. Its bearing housing shows a large peak at 24.2 Hz with a displacement amplitude of 0.050 mm, and a small one at 145 Hz. What is wrong, and how large is the acceleration of the large peak?
Rotation frequency \(= 1450/60 = 24.2\,\mathrm{Hz}\); blade passing \(= 6 \times 24.2 = 145\,\mathrm{Hz}\) [B1]

The large peak is at once per turn: **out of balance**. Clean the blades and balance the rotor. [B1]

\(a = \omega^2 X = (2\pi \times 24.17)^2 \times 0.050 \times 10^{-3}\) [M1] \(= 1.15\,\mathrm{m\,s^{-2}}\) [A1]
:::

:::story The wobbling bridge
London's Millennium Bridge opened on 10 June 2000 with up to 2000 people on it at a time, and began to sway sideways by about 70 mm. Walkers on a swaying deck adjust their steps to keep their balance, and in doing so push the deck sideways in a way that feeds energy into the sway. The bridge was closed on 12 June. Engineers fitted 37 viscous dampers, mainly to stop the sideways motion, and 52 tuned mass dampers for vertical motion, and it reopened in February 2002.
:::

:::warn Tacoma Narrows was not simple resonance
The Tacoma Narrows Bridge collapsed on 7 November 1940, four months after opening. It is often shown as an example of resonance, but the wind did not push at the natural frequency like a child's swing. The twisting of the deck changed the wind forces on it, which fed the twisting: **torsional flutter**, a self-excited vibration.
:::

:::warn Common mistakes
- Mixing \(f\) (Hz) with \(\omega\) (rad s⁻¹): \(\omega_n = \sqrt{k/m}\) gives rad s⁻¹. Divide by \(2\pi\) for hertz.
- Swapping the series and parallel rules for springs.
- Using one mount's stiffness instead of all of them together.
- Adding damping to improve isolation above \(r = \sqrt2\): it does the opposite.
- Using \(g\) in mm s⁻² with a deflection in metres.
:::

:::exam Setting out a vibration answer
- State the model: what is the mass, what is the spring, what have you ignored.
- Find \(\omega_n\) first, then \(r\), then \(M\) or \(TR\). Keep \(r\) to at least three figures.
- Say which region you are in and what that means for the design.
- "Resonance" alone earns little: say that the forcing frequency is close to the natural frequency and the damping is light, so the amplitude is large.
:::

:::eg Spot the error: a 20 kg instrument stands on four springs, each of stiffness \(2.0\,\mathrm{kN\,m^{-1}}\). Find its natural frequency for vertical motion.
A student wrote this answer.

Line 1: \(\dfrac1k = \dfrac{4}{2000}\), so \(k = 500\,\mathrm{N\,m^{-1}}\)
Line 2: \(\omega_n = \sqrt{500/20} = 5.0\,\mathrm{rad\,s^{-1}}\)
Line 3: \(f_n = 5.0/2\pi = 0.80\,\mathrm{Hz}\)

**Line 1 is wrong:** the four springs all deflect by the same amount, so they are in parallel, not in series. It earns [M0] [A0]. Lines 2 and 3 use a correct method on the wrong number and would earn follow-through marks.

Correct working: \(k = 4 \times 2000 = 8000\,\mathrm{N\,m^{-1}}\) [M1] [A1]
\(\omega_n = \sqrt{8000/20} = 20\,\mathrm{rad\,s^{-1}}\) and \(f_n = 3.18\,\mathrm{Hz}\) [M1] [A1]

Check with the static deflection: \(20 \times 9.81/8000 = 24.5\,\mathrm{mm}\), and \(\sqrt{9.81/0.0245} = 20\).
:::

:::try Practice
Q: A 2.0 kg mass hangs on a spring of stiffness \(800\,\mathrm{N\,m^{-1}}\). Find \(\omega_n\), \(f_n\) and the period.
A: \(\omega_n = \sqrt{800/2.0} = 20\,\mathrm{rad\,s^{-1}}\), \(f_n = 3.18\,\mathrm{Hz}\), \(T = 0.314\,\mathrm{s}\).
Q: Springs of 600 and \(300\,\mathrm{N\,m^{-1}}\) are joined (a) in parallel, (b) in series. Find the combined stiffness in each case.
A: (a) \(900\,\mathrm{N\,m^{-1}}\). (b) \(1/k = 1/600 + 1/300\), so \(k = 200\,\mathrm{N\,m^{-1}}\).
Q: A pipe bracket sags 25 mm when a heavy valve is fitted. Estimate the natural frequency.
A: \(f_n = \dfrac{1}{2\pi}\sqrt{\dfrac{9.81}{0.025}} = 3.15\,\mathrm{Hz}\).
Q: A 5.0 kg mass on a \(2.0\,\mathrm{kN\,m^{-1}}\) spring has a damper with \(c = 40\,\mathrm{N\,s\,m^{-1}}\). Find \(\zeta\) and the damped natural frequency in rad s⁻¹.
A: \(\zeta = 40/(2\sqrt{2000 \times 5.0}) = 0.20\). \(\omega_n = 20\), so \(\omega_d = 20\sqrt{1 - 0.04} = 19.6\,\mathrm{rad\,s^{-1}}\).
Q: Successive peaks of a free vibration are 12.0 mm and 9.0 mm. Find \(\zeta\).
A: \(\delta = \ln(12.0/9.0) = 0.288\), \(\zeta = 0.288/\sqrt{4\pi^2 + 0.288^2} = 0.0457\).
Q: A spring of \(5.0\,\mathrm{kN\,m^{-1}}\) with \(\zeta = 0.20\) is forced with amplitude 20 N at \(r = 0.50\). Find the amplitude.
A: \(F_0/k = 4.0\,\mathrm{mm}\). \(M = 1/\sqrt{0.75^2 + 0.20^2} = 1.29\). \(X = 5.15\,\mathrm{mm}\).
Q: Undamped mounts give \(r = 4.0\). What percentage isolation is that?
A: \(TR = 1/(4.0^2 - 1) = 0.0667\), so the isolation is 93%.
Q: A cantilever 0.50 m long with \(EI = 500\,\mathrm{N\,m^2}\) carries 3.0 kg at its end. Find \(f_n\).
A: \(k = 3 \times 500/0.50^3 = 12\,000\,\mathrm{N\,m^{-1}}\). \(f_n = \sqrt{12\,000/3.0}/2\pi = 10.1\,\mathrm{Hz}\).
Q: A 2.5 kg plate at rest on a spring of \(1.0\,\mathrm{kN\,m^{-1}}\) is given a knock that starts it at \(0.60\,\mathrm{m\,s^{-1}}\). Find the amplitude and the greatest acceleration.
A: \(\omega_n = \sqrt{1000/2.5} = 20\,\mathrm{rad\,s^{-1}}\). Amplitude \(= 0.60/20 = 30\,\mathrm{mm}\), acceleration \(= 20 \times 0.60 = 12\,\mathrm{m\,s^{-2}}\).
Q: A spring of \(20\,\mathrm{kN\,m^{-1}}\) acts 200 mm from the pivot of a light arm; a mass sits 500 mm from the pivot. What stiffness does the mass feel?
A: \(k_{eq} = 20 \times (200/500)^2 = 3.2\,\mathrm{kN\,m^{-1}}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Explain what is meant by resonance, and state how damping affects it.
A: When the forcing frequency is close to the natural frequency [B1], the amplitude of the steady vibration becomes large [B1]. More damping reduces the amplitude at resonance and makes the peak broader. [B1]
Q: [4 marks] ★ A small trailer of mass 400 kg rests on two springs, each of stiffness \(30\,\mathrm{kN\,m^{-1}}\). Calculate the static deflection of the springs and the natural frequency in hertz.
A: \(k = 60\,\mathrm{kN\,m^{-1}}\) [B1], \(\delta_{st} = 400 \times 9.81/60\,000 = 65.4\,\mathrm{mm}\) [B1]
\(f_n = \dfrac{1}{2\pi}\sqrt{\dfrac{60\,000}{400}}\) [M1] \(= 1.95\,\mathrm{Hz}\) [A1]
Q: [6 marks] ★★ A 0.80 kg sensor arm is released from a displacement of 6.0 mm. Eight cycles later the peak is 1.5 mm, and the eight cycles take 2.0 s. Calculate \(\zeta\), the stiffness of the arm and the damping coefficient.
H: Find the logarithmic decrement from the ratio of the peaks over eight cycles.
A: \(\delta = \dfrac18\ln\dfrac{6.0}{1.5} = 0.173\) [M1] \(\Rightarrow \zeta = 0.0276\) [A1]
\(f_d = 4.0\,\mathrm{Hz}\), \(\omega_n \approx \omega_d = 25.14\,\mathrm{rad\,s^{-1}}\) [B1]
\(k = m\omega_n^2 = 0.80 \times 25.14^2 = 506\,\mathrm{N\,m^{-1}}\) [A1]
\(c = 2\zeta m\omega_n = 2 \times 0.0276 \times 0.80 \times 25.14\) [M1] \(= 1.11\,\mathrm{N\,s\,m^{-1}}\) [A1]
Q: [7 marks] ★★ A 25 kg pump stands on mounts of total stiffness \(90\,\mathrm{kN\,m^{-1}}\) with \(\zeta = 0.15\). It produces a harmonic force of amplitude 60 N at 720 cycles per minute. (a) Calculate the amplitude of vibration. (b) Calculate the amplitude of the force on the floor. (c) Explain why the mounts are not helping.
H: Find \(\omega_n\) and then \(r\) first.
A: (a) \(\omega_n = 60\,\mathrm{rad\,s^{-1}}\), \(\omega = 75.4\), \(r = 1.257\) [B1]
\(M = 1/\sqrt{(1 - 1.579)^2 + (0.377)^2}\) [M1] \(= 1.45\) [A1], \(X = 0.667 \times 1.45 = 0.965\,\mathrm{mm}\) [A1]
(b) \(TR = \sqrt{1.142/0.4775} = 1.55\) [M1], so \(60 \times 1.55 = 92.8\,\mathrm{N}\) [A1]
(c) \(r\) is below \(\sqrt2\), so the mounts amplify the force instead of isolating it; softer mounts are needed. [B1]
Q: [8 marks] ★★ A 30 kg fan runs at 960 rev/min. Design four identical undamped mounts to give 90% isolation, and find the static deflection. Comment on the effect of real damping.
H: \(TR = 0.10 = 1/(r^2 - 1)\).
A: \(r^2 = 11\), \(r = 3.317\) [M1] [A1]
\(\omega = 100.5\,\mathrm{rad\,s^{-1}}\), \(\omega_n = 30.3\,\mathrm{rad\,s^{-1}}\) [M1] [A1]
\(k = 30 \times 30.3^2 = 27.6\,\mathrm{kN\,m^{-1}}\), so \(6.89\,\mathrm{kN\,m^{-1}}\) per mount [A1]
\(\delta_{st} = 9.81/30.3^2 = 10.7\,\mathrm{mm}\) [M1] [A1]
Real damping would raise \(TR\) a little, so choose mounts slightly softer than this. [B1]
Q: [9 marks] ★★★ At its lowest vertical natural frequency, a footbridge behaves like a 20 000 kg mass on a spring of \(3.2\,\mathrm{MN\,m^{-1}}\), with \(\zeta = 0.0070\). A group walking in step applies a harmonic force of amplitude 500 N at 2.0 Hz. Calculate (a) the natural frequency, (b) the steady amplitude, (c) the greatest acceleration. Dampers raise \(\zeta\) to 0.050: (d) find the new amplitude and comment.
H: The forcing is very close to resonance, but use the full formula for \(M\).
H: The greatest acceleration in harmonic motion is \(\omega^2 X\), with \(\omega\) the forcing frequency.
A: (a) \(f_n = \dfrac{1}{2\pi}\sqrt{\dfrac{3.2 \times 10^6}{20\,000}} = 2.01\,\mathrm{Hz}\) [M1] [A1]
(b) \(r = 2.0/2.013 = 0.993\) [B1], \(M = 1/\sqrt{(1 - r^2)^2 + (2 \times 0.0070 r)^2} = 52.5\) [M1] \(\Rightarrow X = 0.156 \times 52.5 = 8.20\,\mathrm{mm}\) [A1]
(c) \(a = (2\pi \times 2.0)^2 \times 0.0082 = 1.29\,\mathrm{m\,s^{-2}}\) [M1] [A1]
(d) \(M = 9.98\), \(X = 1.56\,\mathrm{mm}\) [A1]: about a fifth of the motion, because near resonance the amplitude is controlled by damping [B1]
Q: [8 marks] ★★★ A 12 kg pulley is fixed at the middle of a 25 mm diameter steel shaft supported by bearings 500 mm apart (\(E = 210\,\mathrm{GPa}\)). The shaft turns at 1440 rev/min. (a) Calculate the critical speed. (b) The pulley has an imbalance of 5.0 g at a radius of 100 mm. Calculate the steady amplitude at 1440 rev/min, ignoring damping.
H: \(I = \pi d^4/64\), then \(k = 48EI/L^3\).
H: With \(\zeta = 0\) and \(r < 1\): \(X = \dfrac{m_u e}{m} \times \dfrac{r^2}{1 - r^2}\).
A: (a) \(I = 19\,170\,\mathrm{mm^4}\) [B1], \(k = 48 \times 210\,000 \times 19\,170/500^3 = 1546\,\mathrm{N\,mm^{-1}}\) [M1] [A1]
\(\omega_n = \sqrt{1.546 \times 10^6/12} = 359\,\mathrm{rad\,s^{-1}} = 3430\,\mathrm{rev/min}\) [M1] [A1]
(b) \(r = 1440/3430 = 0.420\) [B1], \(X = \dfrac{0.0050 \times 0.100}{12} \times \dfrac{0.420^2}{1 - 0.420^2}\) [M1] \(= 0.0089\,\mathrm{mm}\) [A1]
:::

:::try Stretch for A*
Q: [4 marks] ★★★ Show that the transmissibility equals 1 at \(r = \sqrt2\), whatever the damping ratio.
H: Put \(r^2 = 2\) into the top and the bottom separately.
A: \(r^2 = 2\) gives \((1 - r^2)^2 = 1\) [M1] and \((2\zeta r)^2 = 8\zeta^2\) [M1]
Top and bottom are both \(1 + 8\zeta^2\) [A1], so \(TR = 1\) for every \(\zeta\) [A1]
Q: [8 marks] ★★★ A car with natural frequency 1.29 Hz and \(\zeta = 0.30\) drives along a road whose surface is a sine wave of wavelength 5.0 m and amplitude 20 mm. (a) At what speed is it near resonance? (b) Find the amplitude of the body's motion at \(25\,\mathrm{m\,s^{-1}}\). (c) Would stiffer dampers help at that speed?
H: The wheel meets \(v/\lambda\) waves each second.
H: For base excitation the amplitude ratio is the transmissibility.
A: (a) The forcing frequency is \(v/5.0\), so \(v = 5.0 \times 1.29 = 6.45\,\mathrm{m\,s^{-1}}\) [M1] [A1]
(b) \(f = 25/5.0 = 5.0\,\mathrm{Hz}\), \(r = 5.0/1.29 = 3.88\) [B1]
\(TR = \sqrt{\dfrac{1 + (0.6 \times 3.88)^2}{(1 - 3.88^2)^2 + (0.6 \times 3.88)^2}}\) [M1] \(= 0.178\) [A1], so the body moves \(0.178 \times 20 = 3.6\,\mathrm{mm}\) [A1]
(c) No. \(r > \sqrt2\), where more damping passes more of the road into the body. [B1] It would help only near 6 m s⁻¹. [B1]
:::

:::quiz
? A mass on a spring has its stiffness multiplied by four. Its natural frequency
- is multiplied by four
+ is multiplied by two
- is divided by two
- stays exactly the same
> ω = √(k/m), so the frequency goes as the square root of the stiffness.

? A machine sags its mounts by 10 mm, another by 2.5 mm. Compared with the second, the first has a natural frequency that is
- four times as high
- a quarter as high
+ half as high
- twice as high
> ω = √(g/δ): four times the deflection gives half the frequency.

? What is true at the critical damping value, ζ = 1?
+ The mass returns to rest without overshooting
- The mass oscillates with shrinking swings
- The natural frequency of the spring doubles
- The mass never returns to its rest position
> Critical damping is the boundary between oscillating and not oscillating, and it is the fastest return without overshoot.

? Far above resonance, what mainly limits the amplitude of a forced vibration?
- The stiffness of the spring
- The damping in the dashpot
- The size of the static sag
+ The mass of the system
> When r is large, X is close to F₀/(mω²): the mass cannot be shaken back and forth fast enough to move far.

? A machine vibrates at 1.2 times the natural frequency of its mounts. What do the mounts do?
- They isolate it, as r is greater than 1
+ They increase the force on the floor
- They have no effect on the force at all
- They isolate it only if damping is added
> Isolation needs r above √2 = 1.41. At 1.2 the transmissibility is greater than 1.

? Mounts are isolating a motor well at r = 4. The damping is then doubled. The force passed to the floor
- falls, as damping removes energy
- stays the same, as r is unchanged
+ rises, as the damper carries force
- halves, as the damping ratio doubles
> Above r = √2 a damper is an extra path for force into the floor.

? Why are peaks several cycles apart used to measure the logarithmic decrement?
- The frequency is then easier to calculate
+ Reading errors are shared over more cycles
- The first peak is always the wrong size
- The damping ratio changes less each cycle
> δ = (1/N) ln(x₀/x_N): the same error in the ratio is divided by N.

? A forced vibration has reached its steady state. At what frequency does the mass move?
- The undamped natural frequency
- The damped natural frequency
- Halfway between the two
+ The frequency of the force
> The part at the natural frequency dies away. What is left follows the force, with a phase lag.
:::

:::checklist What you can now do
- [ ] I can model a machine or structure as a mass, spring and damper.
- [ ] I can find the equivalent stiffness of springs in series and parallel, and of rods and beams.
- [ ] I can find the natural frequency from \(k\) and \(m\), or from the static deflection.
- [ ] I can describe light, critical and heavy damping and calculate \(\zeta\).
- [ ] I can measure \(\zeta\) from a decay trace with the logarithmic decrement.
- [ ] I can find the steady amplitude and phase under a harmonic force, including out-of-balance forces and critical speeds.
- [ ] I can design isolation with transmissibility, and explain why it needs \(\omega > \sqrt2\,\omega_n\).
- [ ] I can choose between stiffening, adding mass, damping, isolating and balancing to cure a vibration.
:::

## Limits of the model

- The spring is linear and the damping viscous. Rubber stiffens with load and with frequency, and dry friction behaves differently.
- One mass and one direction give one natural frequency. A real structure has many, each with its own mode shape; engineers find them by **finite element analysis** and by testing.
- The mass of the spring or beam was ignored. For a cantilever, adding about a quarter of the beam's mass to the end mass gives a better answer.
- Only the steady response to a sine force was found. Impacts and random loads, such as earthquakes and road roughness, need the methods of a later course.

:::recap
- Model: \(m\ddot x + c\dot x + kx = F(t)\), with \(x\) from the rest position, so gravity drops out.
- Parallel springs: \(k = k_1 + k_2\). Series: \(1/k = 1/k_1 + 1/k_2\). Cantilever \(3EI/L^3\); simply supported, centre \(48EI/L^3\).
- \(\omega_n = \sqrt{k/m} = \sqrt{g/\delta_{st}}\), and \(f_n = \omega_n/2\pi\).
- \(\zeta = c/(2\sqrt{km})\). Light \(\zeta < 1\), critical 1, heavy above 1. \(\omega_d = \omega_n\sqrt{1 - \zeta^2}\).
- Decrement \(\delta = \ln(x_1/x_2) = 2\pi\zeta/\sqrt{1 - \zeta^2}\).
- Magnification \(1/\sqrt{(1 - r^2)^2 + (2\zeta r)^2}\); about \(1/(2\zeta)\) at resonance. Below resonance stiffness rules, at resonance damping, above it mass.
- Isolation needs \(r > \sqrt2\): soft mounts, and damping only for passing through resonance.
:::

:::links
- explore: [Masses and springs](https://phet.colorado.edu/en/simulations/masses-and-springs) · PhET, University of Colorado · hang masses, add damping and time the bounces
- explore: [Normal modes](https://phet.colorado.edu/en/simulations/normal-modes) · PhET · see what two or more degrees of freedom do
- read: [Engineering Dynamics](https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/) · MIT OpenCourseWare · a first-year course with vibration lectures and problem sets
- watch: [The Efficient Engineer topics](https://efficientengineer.com/topics/) · The Efficient Engineer · short animated videos on dynamics and vibration
- practise: [Isaac Science](https://isaacscience.org/) · Isaac Science · oscillation and resonance problems with hints

Links checked 23 December 2026.
:::

Next: [Fluid mechanics: pressure, continuity and Bernoulli](#eng.fluids)

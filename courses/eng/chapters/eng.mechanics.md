@chapter eng.mechanics
@title Machines and mechanisms
@level a2
@paper H404 section 6.2 · BTEC Unit 1 (B2.4) · First-year design
@time 8–10 hours
@summary A motor only spins. Gears, belts, cams, linkages and pistons turn that spin into the movement a machine actually needs. You will calculate the speeds, forces and torques in each of them, and choose the right one for a job.

:::why
Open a printer, a sewing machine, a bicycle or a car engine and you find the same few building blocks used again and again. Choosing and sizing them is the daily work of mechanical design. The rule behind all of them is short: a machine can trade force for distance, or torque for speed, but it can never give out more energy than you put in.
:::

## Before you start

You need work, power and efficiency from [Work, energy and power](#phys.energy), moments from [Statics: forces, moments and free-body diagrams](#eng.statics), and torque and angular velocity from [Rotating machinery](#eng.rotation).

:::try Warm-up
Q: (#phys.energy) A winch lifts a 400 N load at a steady \(0.50\,\mathrm{m\,s^{-1}}\). What useful power does it deliver?
A: \(P = Fv = 400 \times 0.50 = 200\,\mathrm{W}\).
Q: (#eng.statics) A force of 80 N acts 0.30 m from a pivot. What force 0.060 m from the pivot, on the other side, balances it?
A: Moments about the pivot: \(80 \times 0.30 = F \times 0.060\), so \(F = 400\,\mathrm{N}\).
Q: (#eng.rotation) A shaft turns at 600 rev/min with a torque of 5.0 N m. Find its angular velocity and the power it carries.
A: \(\omega = 600 \times \dfrac{2\pi}{60} = 62.8\,\mathrm{rad\,s^{-1}}\). \(P = T\omega = 5.0 \times 62.8 = 314\,\mathrm{W}\).
:::

## Machines, mechanisms and motion

:::def Machine
A device that takes in energy and uses it to do a job, changing the size, direction or type of a force or a movement on the way.
:::

:::def Mechanism
A set of connected parts, such as levers, gears or cams, that turns one movement (the input) into another (the output).
:::

Movement comes in four basic types.

| Type of motion | What it does | Example |
|---|---|---|
| Linear | moves in a straight line, one way | a conveyor belt |
| Rotary | goes round and round | a motor shaft |
| Reciprocating | goes to and fro in a straight line | an engine piston |
| Oscillating | swings to and fro along an arc | a windscreen wiper |

:::html
<figure class="fig small"><svg viewBox="0 0 330 196" role="img" aria-label="Four types of motion. Linear: a single straight arrow, as on a conveyor. Rotary: a circular arrow, as on a motor shaft. Reciprocating: a straight arrow with a head at each end, as for a piston. Oscillating: a curved arrow with a head at each end, as for a windscreen wiper."><path class="c1 sw2" d="M45 40L125 40" marker-end="url(#ahs)"/><text class="tl tb" x="85" y="74" text-anchor="middle">linear</text><text class="ts" x="85" y="90" text-anchor="middle">conveyor belt</text><path class="c1 sw2" d="M245.8 14.4A24 24 0 1 1 231.6 22.6" marker-end="url(#ahs)"/><text class="tl tb" x="250" y="80" text-anchor="middle">rotary</text><text class="ts" x="250" y="96" text-anchor="middle">motor shaft</text><path class="c1 sw2" d="M85 135L125 135" marker-end="url(#ahs)"/><path class="c1 sw2" d="M85 135L45 135" marker-end="url(#ahs)"/><text class="tl tb" x="85" y="163" text-anchor="middle">reciprocating</text><text class="ts" x="85" y="179" text-anchor="middle">piston</text><path class="c1 sw2" d="M250 124A46 46 0 0 1 282.5 137.5" marker-end="url(#ahs)"/><path class="c1 sw2" d="M250 124A46 46 0 0 0 217.5 137.5" marker-end="url(#ahs)"/><text class="tl tb" x="250" y="163" text-anchor="middle">oscillating</text><text class="ts" x="250" y="179" text-anchor="middle">wiper blade</text></svg><figcaption>The four basic types of motion. A mechanism takes one of them in and gives another out.</figcaption></figure>
:::

Electric motors and engines deliver rotary motion at their shaft, usually fast and with a small torque. Almost every design question is then: how do I turn that into the motion I want, at the speed and force I need?

| From rotary to | Mechanisms that do it |
|---|---|
| rotary, at another speed | gears, belts, chains |
| linear | rack and pinion, screw and nut, wheel or drum |
| reciprocating | crank and slider, cam and follower |
| oscillating | four-bar linkage, cam with a hinged follower |

Some of these also run backwards. In a car engine the crank and slider turns the reciprocating motion of the pistons into rotary motion at the wheels.

## Force, movement and efficiency

Three numbers describe any machine that moves a load. You push with an **effort** \(E\), and the machine moves a **load** \(W\).

:::def Mechanical advantage
The ratio of the load a machine moves to the effort applied to it: \(MA = W/E\).
:::

:::def Velocity ratio
The distance moved by the effort divided by the distance moved by the load in the same time.
:::

:::def Efficiency
The useful work (or power) output divided by the total work (or power) input, often given as a percentage.
:::

The velocity ratio depends only on the geometry: lengths, numbers of teeth, numbers of ropes. The mechanical advantage depends on friction and weight as well, so it is always measured or estimated.

:::key MA, VR and efficiency
\[MA = \frac{\text{load}}{\text{effort}} \qquad VR = \frac{\text{distance moved by effort}}{\text{distance moved by load}} \qquad \eta = \frac{MA}{VR}\]
In a perfect machine \(MA = VR\). In a real one \(MA < VR\), because some input work is lost to friction.
:::

:::proof Why \(\eta = MA/VR\)
Let the effort move a distance \(d_E\) while the load moves \(d_W\).

Work in is \(E\,d_E\). Useful work out is \(W d_W\). (Work = force × distance.)

So \(\eta = \dfrac{W d_W}{E\,d_E}\). (Definition of efficiency.)

Rearrange: \(\eta = \dfrac{W/E}{d_E/d_W} = \dfrac{MA}{VR}\).
:::

### Levers

A lever is a rigid bar turning about a **fulcrum** (pivot). Without friction, moments about the fulcrum balance, so

\[MA = VR = \frac{\text{distance of effort from fulcrum}}{\text{distance of load from fulcrum}}\]

:::html
<figure class="fig small"><svg viewBox="0 0 330 310" role="img" aria-label="Three levers. First class: the fulcrum is between the effort and the load, as in a crowbar. Second class: the load is between the fulcrum and the effort, as in a wheelbarrow. Third class: the effort is between the fulcrum and the load, as in the forearm."><path class="ln thick" d="M40 56L230 56"/><path class="f2 s-ink sw1" d="M100 57L91 72L109 72Z"/><path class="c1 sw2" d="M45 26L45 52" marker-end="url(#ahs)"/><text class="tl" x="45" y="16" text-anchor="middle">load</text><path class="c3 sw2" d="M225 26L225 52" marker-end="url(#ahs)"/><text class="tl" x="225" y="16" text-anchor="middle">effort</text><text class="tl" x="284" y="54" text-anchor="middle">1st class</text><text class="ts" x="284" y="70" text-anchor="middle">crowbar</text><path class="ln thick" d="M40 134L230 134"/><path class="f2 s-ink sw1" d="M45 135L36 150L54 150Z"/><path class="c1 sw2" d="M115 104L115 130" marker-end="url(#ahs)"/><text class="tl" x="115" y="94" text-anchor="middle">load</text><path class="c3 sw2" d="M225 164L225 139" marker-end="url(#ahs)"/><text class="tl" x="225" y="180" text-anchor="middle">effort</text><text class="tl" x="284" y="132" text-anchor="middle">2nd class</text><text class="ts" x="284" y="148" text-anchor="middle">wheelbarrow</text><g transform="translate(0 20)"><path class="ln thick" d="M40 240L230 240"/><path class="f2 s-ink sw1" d="M45 241L36 256L54 256Z"/><path class="c3 sw2" d="M105 270L105 245" marker-end="url(#ahs)"/><text class="tl" x="105" y="286" text-anchor="middle">effort</text><path class="c1 sw2" d="M225 210L225 236" marker-end="url(#ahs)"/><text class="tl" x="225" y="200" text-anchor="middle">load</text><text class="tl" x="284" y="238" text-anchor="middle">3rd class</text><text class="ts" x="284" y="254" text-anchor="middle">forearm</text></g></svg><figcaption>The three classes of lever. What matters is which of the three points is in the middle.</figcaption></figure>
:::

A second-class lever always has \(MA > 1\) when friction is small. A third-class lever always has \(MA < 1\): your biceps pulls with a large force close to your elbow so that your hand can move far and fast.

:::eg A crowbar lifts the edge of a heavy crate. The fulcrum is 60 mm from the crate end and 600 mm from your hands. You push down with 100 N and just lift a 900 N edge. Find the velocity ratio, the mechanical advantage and the efficiency.
**Velocity ratio** comes from the geometry: \(VR = \dfrac{600}{60} = 10\) [B1]

**Mechanical advantage** comes from the forces: \(MA = \dfrac{900}{100} = 9.0\) [B1]

**Efficiency:** \(\eta = \dfrac{MA}{VR} = \dfrac{9.0}{10}\) [M1] \(= 0.90\), or 90% [A1]

**Check.** The efficiency is below 100%, as it must be. The lost tenth goes into friction at the fulcrum and bending the bar.
:::

### Pulleys and inclined planes

A single fixed pulley only changes the direction of a pull. Add a moving pulley block and several lengths of rope share the load. If four lengths of rope hold up the moving block, raising it by 1 m shortens each of them by 1 m, so the effort end must be pulled 4 m. In general, \(VR\) equals the number of rope lengths holding the moving block.

:::html
<figure class="fig small"><svg viewBox="0 0 300 232" role="img" aria-label="Pulley tackle with a fixed upper block and a moving lower block carrying the load. Four vertical lengths of rope join the blocks. The free end of the rope is pulled down with the effort."><path class="ln thick" d="M50 14L200 14"/><rect class="fm s-ink sw1" x="70" y="15" width="100" height="26" rx="6"/><rect class="fm s-ink sw1" x="70" y="150" width="100" height="26" rx="6"/><path class="ln" d="M84 41L84 150"/><path class="ln" d="M108 41L108 150"/><path class="ln" d="M132 41L132 150"/><path class="ln" d="M156 41L156 150"/><path class="ln" d="M170 28L230 28"/><path class="ln" d="M230 28L230 100"/><path class="c3 sw2" d="M230 100L230 130" marker-end="url(#ahs)"/><text class="tl" x="230" y="147" text-anchor="middle">effort E</text><path class="c1 sw2" d="M120 176L120 210" marker-end="url(#ahs)"/><text class="tl" x="131" y="204">load W</text><text class="ts" x="38" y="92" text-anchor="middle">4 lengths</text><text class="ts" x="38" y="106" text-anchor="middle">of rope</text></svg><figcaption>A rope tackle, drawn simply. Four lengths of rope hold up the lower block, so the effort end must move four times as far as the load.</figcaption></figure>
:::

A ramp (inclined plane) lets you raise a load with a smaller force over a longer distance. You push along the slope while the load rises vertically, so

\[VR = \frac{\text{length of slope}}{\text{vertical height}} = \frac{1}{\sin\theta}\]

where \(\theta\) is the angle of the slope. The wedge and the screw thread are ramps in disguise.

:::eg A rope tackle with four lengths of rope holding the moving block lifts a 600 N engine part through 1.5 m. The effort needed is 200 N. Find the efficiency, and the work wasted.
**VR** is the number of rope lengths holding the moving block: \(VR = 4\) [B1]

**MA** \(= \dfrac{600}{200} = 3.0\), so \(\eta = \dfrac{3.0}{4}\) [M1] \(= 75\%\) [A1]

**Work.** The effort moves \(4 \times 1.5 = 6.0\,\mathrm{m}\), so work in \(= 200 \times 6.0 = 1200\,\mathrm{J}\). Useful work out \(= 600 \times 1.5 = 900\,\mathrm{J}\). Wasted: 300 J [B1]

**Check.** \(900/1200 = 0.75\), the same efficiency by a second route. Part of the waste is friction, and part is lifting the lower block itself.
:::

### Screws

Turn a screw once and it advances by its **lead** \(L\) (equal to the pitch, the thread spacing, for the usual single-start thread). The number of **starts** is the number of separate threads wound side by side; with several, the lead is that many pitches. If you turn it with a handle of radius \(R\), your hand travels \(2\pi R\) in that time:

\[VR_{\text{screw}} = \frac{2\pi R}{L}\]

A long handle and a fine thread give a huge velocity ratio. A screw jack can lift a car with one hand.

:::def Self-locking
A machine is self-locking if the load cannot drive it backwards when the effort is removed.
:::

:::proof Why \(\eta < 50\%\) makes a screw self-locking
Suppose raising the load takes work \(W_{\text{out}}\) of useful output and \(W_{\text{in}}\) of input.

The friction work is \(W_{\text{in}} - W_{\text{out}} = \left(\dfrac1\eta - 1\right)W_{\text{out}}\). (\(W_{\text{in}} = W_{\text{out}}/\eta\).)

Lowering the same height, the falling load releases \(W_{\text{out}}\). Take the friction work to be about the same in both directions.

The load can only drive the screw if it releases more than friction absorbs: \(W_{\text{out}} > \left(\dfrac1\eta - 1\right)W_{\text{out}}\), so \(\dfrac1\eta < 2\), so \(\eta > 0.5\).

So with \(\eta < 0.5\) the load stays where you leave it.
:::

:::eg A car jack has a screw of lead 5.0 mm, turned by a handle of radius 300 mm. Its efficiency is 30%. It must raise a load of 8.0 kN. Find the velocity ratio and the effort needed, and say what happens if you let go.
\[VR = \frac{2\pi \times 300}{5.0} = 377\] [M1] [A1]

\(MA = \eta \times VR = 0.30 \times 377 = 113\) [M1]

Effort \(= \dfrac{8000}{113} = 70.7\,\mathrm{N}\) [A1]

**Decision.** The efficiency is below 50%, so the jack is self-locking: it holds the car when you let go. [B1] The poor efficiency is a safety feature, paid for with extra turning.

**Check.** One turn does \(70.7 \times 2\pi \times 0.300 = 133\,\mathrm{J}\) of work and raises 8000 N by 0.005 m, which is 40 J. The ratio \(40/133\) is 0.30.
:::

## Gears

Gear wheels mesh with their teeth, so they cannot slip. Each tooth that passes the meshing point on one wheel pushes one tooth past on the other.

:::def Gear ratio
For a gear train, the input speed divided by the output speed. For one pair of meshing gears it equals the number of teeth on the driven gear divided by the number of teeth on the driver.
:::

Because the same number of teeth pass the meshing point on both wheels each second,

\[N_1 n_1 = N_2 n_2\]

where \(N\) is a number of teeth and \(n\) a speed in rev/min. The smaller gear turns faster. Two external gears in mesh turn in **opposite** directions.

### Torque goes the other way

A gearbox cannot create power. With efficiency \(\eta\), output power = \(\eta\) × input power, and power is \(T\omega\). So if the speed falls by the gear ratio \(G\), the torque rises by it:

:::key Gear trains
\[G = \frac{n_{\text{in}}}{n_{\text{out}}} \qquad n_{\text{out}} = \frac{n_{\text{in}}}{G} \qquad T_{\text{out}} = \eta\, G\, T_{\text{in}}\]
A reduction (\(G > 1\)) gives less speed and more torque. A step-up (\(G < 1\)) gives more speed and less torque. Never both more speed and more torque.
:::

### Idlers and compound trains

:::def Idler gear
A gear placed between the driver and the driven gear. It changes the direction of rotation and bridges a gap, but does not change the gear ratio.
:::

The idler's teeth cancel: \(G = \dfrac{N_{\text{idler}}}{N_1} \times \dfrac{N_2}{N_{\text{idler}}} = \dfrac{N_2}{N_1}\). With one idler, the input and output turn the **same** way.

:::def Compound gear train
A train in which at least one shaft carries two gears of different sizes, so that the ratios of the separate pairs multiply.
:::

One pair of gears can manage a ratio of about 6 comfortably. Beyond that the large wheel becomes huge. A compound train gets large ratios in a small box:

\[G = \frac{N_2}{N_1} \times \frac{N_4}{N_3}\]

:::html
<figure class="fig small"><svg viewBox="0 0 352 246" role="img" aria-label="Compound gear train seen end on. Gear 1 with 15 teeth turns clockwise and drives gear 2 with 45 teeth anticlockwise. Gear 3 with 15 teeth is on the same shaft as gear 2 and turns anticlockwise with it. Gear 3 drives gear 4 with 60 teeth clockwise."><circle class="fm s-ink sw1" cx="30" cy="112" r="25.5"/><circle class="ln-m thin dash" cx="30" cy="112" r="22.5"/><circle class="f2 s-ink sw1" cx="120" cy="112" r="70.5"/><circle class="ln-m thin dash" cx="120" cy="112" r="67.5"/><circle class="f1 s-ink sw1" cx="232.5" cy="112" r="93"/><circle class="ln-m thin dash" cx="232.5" cy="112" r="90"/><circle class="fm s-ink sw1" cx="120" cy="112" r="25.5"/><circle class="ln-m thin dash" cx="120" cy="112" r="22.5"/><circle class="fi" cx="30" cy="112" r="3.5"/><circle class="fi" cx="120" cy="112" r="3.5"/><circle class="fi" cx="232.5" cy="112" r="3.5"/><path class="c1 sw2" d="M4 90.1A34 34 0 0 1 56 90.1" marker-end="url(#ahs)"/><path class="c1 sw2" d="M142 73.9A44 44 0 0 0 98 73.9" marker-end="url(#ahs)"/><path class="c1 sw2" d="M201.9 86.3A40 40 0 0 1 263.1 86.3" marker-end="url(#ahs)"/><text class="tl" x="30" y="168" text-anchor="middle">1: 15</text><text class="tl" x="90" y="196" text-anchor="middle">2: 45</text><text class="tl halo" x="120" y="152" text-anchor="middle">3: 15</text><text class="tl halo" x="268.5" y="142" text-anchor="middle">4: 60</text><text class="ts" x="30" y="182" text-anchor="middle">driver</text><text class="ts" x="232.5" y="226" text-anchor="middle">output</text></svg><figcaption>A compound train, drawn as on an engineering drawing with pitch circles dashed. Gears 2 and 3 are fixed to one shaft, so they turn together; gears 3 and 4 are in front of gears 1 and 2.</figcaption></figure>
:::

:::eg A motor runs at 1440 rev/min with a torque of 2.5 N m. It drives the compound train in the figure: \(N_1 = 15\), \(N_2 = 45\), \(N_3 = 15\), \(N_4 = 60\). Each mesh is 96% efficient. Find the output speed, torque and direction.
**Ratio:** \(G = \dfrac{45}{15} \times \dfrac{60}{15} = 3 \times 4 = 12\) [M1] [A1]

**Speed:** \(n_{\text{out}} = \dfrac{1440}{12} = 120\,\mathrm{rev/min}\) [A1]

**Torque:** two meshes in series, so \(\eta = 0.96 \times 0.96\).
\[T_{\text{out}} = 0.96^2 \times 12 \times 2.5 = 27.6\,\mathrm{N\,m}\] [M1] [A1]

**Direction:** two meshes reverse the direction twice, so the output turns the same way as the motor. [B1]

**Check** by power. In: \(2.5 \times 1440 \times 2\pi/60 = 377\,\mathrm{W}\). Out: \(27.6 \times 120 \times 2\pi/60 = 347\,\mathrm{W}\), which is 92% of 377 W.
:::

### Tooth size: the module

Two gears can only mesh if their teeth are the same size. Engineers describe tooth size by one number.

:::def Module
The pitch circle diameter of a gear divided by its number of teeth: \(m = d/N\), usually in mm. Meshing gears must have the same module.
:::

The **pitch circle** is the imaginary circle on each gear that rolls on the other without slipping (dashed in the figures). Since \(d = mN\), two external gears in mesh have a **centre distance** (the distance between their shafts) of

\[\text{centre distance} = \frac{m(N_1 + N_2)}{2}\]

For the train above with \(m = 2\,\mathrm{mm}\), the first pair needs centres \(2 \times (15 + 45)/2 = 60\,\mathrm{mm}\) apart and the second pair 75 mm apart.

The widget below animates gear trains with real tooth counts. Start with the compound train you have just calculated and check the speed and the direction. Then switch the type to **simple**, add an idler between driver and driven, and see which readouts change and which do not.

:::html
<div class="widget" data-w="eng-gears" data-type="compound" data-n1="15" data-n2="45" data-n3="15" data-n4="60" data-rpm="1440" data-torque="2.5" data-eff="0.92"></div>
:::

You should have seen that an idler flips the direction of the output but leaves the ratio, speed and torque exactly as they were.

### Worm drives

A **worm** is a screw that turns a toothed **worm wheel**. Each turn of a single-start worm pushes the wheel round by one tooth, so a worm with \(z\) starts driving a wheel of \(N\) teeth has ratio

\[G = \frac{N}{z}\]

Worm drives give very large ratios in one step, turn the axis through 90°, and are often self-locking. The price is sliding contact: efficiency is often only 40 to 80%, and the lost power heats the gearbox.

:::eg A winch must lift a 200 kg load at not less than \(0.050\,\mathrm{m\,s^{-1}}\). Its drum, 120 mm in diameter, is driven by a single-start worm and a 40-tooth wheel with an efficiency of 45%. The motor runs at 1400 rev/min. Motors rated 550 W, 750 W and 1.1 kW are available. Check the speed and choose a motor.
**Load:** \(W = 200 \times 9.81 = 1962\,\mathrm{N}\) [B1]

**Drum speed:** \(G = 40/1 = 40\), so \(n = 1400/40 = 35\,\mathrm{rev/min}\), \(\omega = 3.67\,\mathrm{rad\,s^{-1}}\). The rope moves at \(v = \omega r = 3.67 \times 0.060 = 0.220\,\mathrm{m\,s^{-1}}\), fast enough. [M1] [A1]

**Motor power:** useful power \(Wv = 1962 \times 0.2199 = 431.5\,\mathrm{W}\). Input power \(= 431.5/0.45 = 959\,\mathrm{W}\) [M1] [A1]

**Decision.** Choose the 1.1 kW motor; the 750 W motor would be overloaded. The drive is self-locking (\(\eta < 50\%\)), which helps to hold the load, but a real winch still has a brake, because vibration can make a worm creep. [B1]

**Check.** Drum torque \(1962 \times 0.060 = 118\,\mathrm{N\,m}\), so motor torque \(= 118/(40 \times 0.45) = 6.54\,\mathrm{N\,m}\). At \(146.6\,\mathrm{rad\,s^{-1}}\) that is 959 W again.
:::

### Racks, chains and toothed belts

A **rack** is a straight bar with teeth. A round gear (the **pinion**) rolling on it turns rotary motion into linear motion: one turn moves the rack by the pitch circumference \(\pi d = \pi m N\). Car steering and the height adjustment of many drills use a rack and pinion.

A **chain** on two **sprockets**, or a **toothed (timing) belt** on toothed pulleys, joins shafts that are far apart. Like gears they cannot slip, so \(N_1 n_1 = N_2 n_2\). Unlike a pair of gears, both wheels turn the **same** way. Timing belts keep engine valves in step with the pistons, where a single slipped tooth could wreck the engine.

:::eg A bicycle has a 48-tooth chainwheel and a 16-tooth rear sprocket. The wheel is 0.68 m in diameter. The rider pedals at 80 rev/min with an average torque of 35 N m, and the chain drive is 97% efficient. Find the speed of the bicycle and the driving force at the road.
**Wheel speed.** The sprocket turns \(48/16 = 3\) times for each turn of the pedals, so \(n = 240\,\mathrm{rev/min}\) [M1]

**Road speed** (the wheel rolls without slipping):
\[v = \frac{240}{60} \times \pi \times 0.68 = 8.55\,\mathrm{m\,s^{-1}} \text{ (about } 31\,\mathrm{km\,h^{-1}}\text{)}\] [M1] [A1]

**Wheel torque:** this drive is a step-up (\(G = 1/3\)), so \(T = 0.97 \times 35/3 = 11.3\,\mathrm{N\,m}\) [M1]

**Driving force** \(= T/r = 11.3/0.34 = 33.3\,\mathrm{N}\) [A1]

**Check.** Power out \(= 33.3 \times 8.55 = 284\,\mathrm{W}\). Power in \(= 35 \times 80 \times 2\pi/60 = 293\,\mathrm{W}\), and \(284/293 = 0.97\). A lower gear would give more force for climbing, at less speed for the same pedalling rate.
:::

## Epicyclic gears

In an ordinary train the gear axes stay put. In an **epicyclic** (planetary) set, some gears travel round another.

:::def Epicyclic gear train
A gear set with a central sun gear, planet gears carried round it on a rotating carrier, and an internally toothed ring gear around the planets.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 360 276" role="img" aria-label="Epicyclic gear set. A sun gear in the centre, three planet gears around it, a ring gear with internal teeth around the planets, and a carrier joining the centres of the planets to the central axis."><circle class="f2 s-ink sw1" cx="136" cy="138" r="126"/><circle class="fp s-ink sw1" cx="136" cy="138" r="114"/><circle class="ln-m thin dash" cx="136" cy="138" r="117"/><circle class="f1 s-ink sw1" cx="136" cy="138" r="48"/><circle class="ln-m thin dash" cx="136" cy="138" r="45"/><circle class="fm s-ink sw1" cx="136" cy="57" r="39"/><circle class="ln-m thin dash" cx="136" cy="57" r="36"/><circle class="fm s-ink sw1" cx="65.9" cy="178.5" r="39"/><circle class="ln-m thin dash" cx="65.9" cy="178.5" r="36"/><circle class="fm s-ink sw1" cx="206.1" cy="178.5" r="39"/><circle class="ln-m thin dash" cx="206.1" cy="178.5" r="36"/><path class="c1 sw3" d="M136 138L136 57"/><path class="c1 sw3" d="M136 138L65.9 178.5"/><path class="c1 sw3" d="M136 138L206.1 178.5"/><circle class="fp s-ink sw1" cx="136" cy="57" r="5"/><circle class="fp s-ink sw1" cx="65.9" cy="178.5" r="5"/><circle class="fp s-ink sw1" cx="206.1" cy="178.5" r="5"/><circle class="fp s-ink sw1" cx="136" cy="138" r="7"/><path class="ln thin" d="M232.1 62.9L288 36"/><circle class="fi" cx="232.1" cy="62.9" r="2.5"/><text class="tl" x="294" y="40">ring</text><path class="ln thin" d="M154 53L298 88"/><circle class="fi" cx="154" cy="53" r="2.5"/><text class="tl" x="304" y="92">planet</text><path class="ln thin" d="M166 132L298 142"/><circle class="fi" cx="166" cy="132" r="2.5"/><text class="tl" x="304" y="146">sun</text><path class="ln thin" d="M171.1 158.2L288 226"/><circle class="fi" cx="171.1" cy="158.2" r="2.5"/><text class="tl" x="294" y="230">carrier</text></svg><figcaption>An epicyclic (planetary) gear set, drawn with pitch circles dashed. The planets are carried round by the carrier and mesh with both the sun and the ring.</figcaption></figure>
:::

The sun, the ring and the carrier all turn about the same central axis. Hold any one of the three still, drive a second, and take the output from the third. One compact set therefore gives several different ratios, which is how many automatic car gearboxes work. The load is also shared between several planets, so an epicyclic carries a large torque in a small space.

Three planets must fit between the sun and the ring. Their diameters show that

\[N_r = N_s + 2N_p\]

where the subscripts s, p, r and c stand for sun, planet, ring and carrier. (For planets spaced evenly, \(N_s + N_r\) must also divide by the number of planets.)

:::formula The epicyclic equation
\[\omega_s N_s + \omega_r N_r = \omega_c (N_s + N_r)\]
\(\omega_s, \omega_r, \omega_c\) are the angular velocities of sun, ring and carrier (any unit, such as rev/min, but the same for all three). One direction is positive; a negative answer means the other direction.
:::

:::proof Why the epicyclic equation holds
Ride on the carrier. To you the planet axes stand still, so the set is an ordinary gear train.

Seen from the carrier, the sun turns at \(\omega_s - \omega_c\) and the ring at \(\omega_r - \omega_c\). (Relative angular velocity.)

The sun drives the planet (external mesh, direction reverses) and the planet drives the ring (internal mesh, direction stays). The planet acts as an idler:

\[\frac{\omega_r - \omega_c}{\omega_s - \omega_c} = -\frac{N_s}{N_r}\]

Multiply out: \(\omega_r N_r - \omega_c N_r = -\omega_s N_s + \omega_c N_s\).

Collect terms: \(\omega_s N_s + \omega_r N_r = \omega_c(N_s + N_r)\).
:::

Put the fixed member's speed equal to zero and the ratios follow:

| Fixed | Input → output | Ratio \(\omega_{\text{in}}/\omega_{\text{out}}\) | Direction |
|---|---|---|---|
| ring | sun → carrier | \(1 + \dfrac{N_r}{N_s}\) | same |
| sun | ring → carrier | \(1 + \dfrac{N_s}{N_r}\) | same |
| carrier | sun → ring | \(\dfrac{N_r}{N_s}\) | reversed |

If any two members are locked together, the whole set turns as one block: ratio 1.

:::eg A car gearbox set has a 30-tooth sun and a 78-tooth ring. The ring is held still, and the sun is driven at 3000 rev/min with a torque of 150 N m. The set is 97% efficient. Find the number of planet teeth, the carrier speed and the output torque.
**Planets:** \(N_p = (N_r - N_s)/2 = (78 - 30)/2 = 24\) [B1]

**Ring fixed**, so \(\omega_r = 0\): \(3000 \times 30 + 0 = \omega_c \times (30 + 78)\) [M1]
\(\omega_c = 833\,\mathrm{rev/min}\), in the same direction as the sun [A1]

**Ratio** \(= 3000/833 = 3.6\), so \(T_{\text{out}} = 0.97 \times 3.6 \times 150\) [M1] \(= 524\,\mathrm{N\,m}\) [A1]

**Check.** \(1 + 78/30 = 3.6\), matching the table. Three planets fit evenly, since \(30 + 78 = 108\) divides by 3.
:::

In the widget, set the type to **epicyclic**. Keep 30 sun teeth and 24 planet teeth, then fix each of the three members in turn and predict the ratio from the equation before you read it.

:::html
<div class="widget" data-w="eng-gears" data-type="epicyclic" data-n1="30" data-n2="24" data-rpm="3000" data-torque="150" data-eff="0.97"></div>
:::

You should have seen the largest reduction with the ring fixed (3.6), a small reduction with the sun fixed (about 1.38), and a reversed output with the carrier fixed (ratio 2.6).

:::story Watt's sun and planet
James Watt wanted his steam engine to turn a shaft. The obvious device was a crank, but James Pickard had patented a crank arrangement in 1780. In 1781 Watt patented a different answer, the **sun and planet gear**, thought to be the idea of his employee William Murdoch. The planet was fixed to the end of the engine's rod, so it circled the sun without turning on its own axis. With equal gears the output shaft then turned twice for each cycle of the engine. You can get that from the relative-velocity method above, with planet speed zero.
:::

## Belt drives

A flat belt or V-belt drives by friction alone. It is cheap, quiet, needs no oil, absorbs shocks and slips if the machine jams, which protects the motor.

With no slip, both pulley rims move at the belt speed \(v\):

\[v = \pi d_1 n_1 = \pi d_2 n_2 \quad\Rightarrow\quad \frac{n_1}{n_2} = \frac{d_2}{d_1}\]

(with \(n\) in revolutions per second if you want \(v\) in \(\mathrm{m\,s^{-1}}\)).

### Tensions and power

The driver pulls one side of the belt harder than the other. In this section \(T_1\) and \(T_2\) are **tensions**, forces in newtons, on the **tight** and **slack** sides; torques are written with a word subscript.

:::html
<figure class="fig small"><svg viewBox="0 0 352 208" role="img" aria-label="Belt drive with a small driving pulley on the left turning clockwise and a large driven pulley on the right. The lower, tight side of the belt has tension T1 and the upper, slack side has tension T2, both pulling the small pulley towards the large one. The angle theta b is the angle of wrap on the small pulley."><circle class="fm s-ink sw1" cx="74" cy="104" r="30.5"/><circle class="fm s-ink sw1" cx="254" cy="104" r="64.5"/><path class="ln thick" d="M68 72.6L241.5 39.2A66 66 0 1 1 241.5 168.8L68 135.4A32 32 0 0 1 68 72.6"/><circle class="fi" cx="74" cy="104" r="3"/><circle class="fi" cx="254" cy="104" r="3"/><path class="c1 sw2" d="M81.8 59.7L130.9 50.3" marker-end="url(#ahs)"/><path class="c1 sw2" d="M81.8 148.3L130.9 157.7" marker-end="url(#ahs)"/><text class="tl" x="92" y="40" text-anchor="middle">T<tspan class="ts" dy="3">2</tspan><tspan dy="-3"> slack</tspan></text><text class="tl" x="92" y="174" text-anchor="middle">T<tspan class="ts" dy="3">1</tspan><tspan dy="-3"> tight</tspan></text><path class="c3" d="M69.8 82.4A22 22 0 0 0 69.8 125.6"/><text class="tl" x="62" y="108" text-anchor="middle">θ<tspan class="ts" dy="3">b</tspan></text><text class="ts" x="20" y="72" text-anchor="middle">driver</text><path class="c2 sw2" d="M35.9 121.7A42 42 0 0 1 35.9 86.3" marker-end="url(#ahs)"/><text class="ts" x="254" y="134" text-anchor="middle">driven</text><text class="ts" x="176" y="199" text-anchor="middle">belt speed v</text></svg><figcaption>A belt drive. The driver pulls the lower side of the belt, which is the tight side, with tension T₁. The upper, slack side has the smaller tension T₂.</figcaption></figure>
:::

The net force the belt applies round the rim is \(T_1 - T_2\), so the power it transmits is that force times the belt speed.

:::formula Belt power and slip
\[P = (T_1 - T_2)\,v \qquad\qquad \frac{T_1}{T_2} \le e^{\mu\theta_b}\]
\(\mu\) is the coefficient of friction and \(\theta_b\) the **angle of wrap** (lap angle) in **radians** (many books write just \(\theta\)). Equality holds when the belt is on the point of slipping.
:::

:::proof Why \(T_1/T_2 = e^{\mu\theta_b}\)
Take a tiny piece of belt that covers an angle \(\delta\theta\) of the pulley. Its tension is \(T\) at one end and \(T + \delta T\) at the other, and the pulley pushes it outwards with a force \(\delta R\).

Radially: the two tensions each lean inwards by \(\delta\theta/2\), so \(\delta R = T\,\delta\theta\) to first order. (Small angles.)

Along the belt, at the point of slipping: \(\delta T = \mu\,\delta R\). (Limiting friction.)

So \(\delta T = \mu T\,\delta\theta\), and as \(\delta\theta \to 0\), \(\dfrac{\mathrm dT}{\mathrm d\theta} = \mu T\).

Separate and integrate over the whole wrap angle \(\theta_b\), from the slack side to the tight side: \(\ln T_1 - \ln T_2 = \mu\theta_b\).

So \(\dfrac{T_1}{T_2} = e^{\mu\theta_b}\).
:::

The ratio grows exponentially with the wrap angle. That is why a sailor can hold a ship with a few turns of rope round a post.

On an open belt, the **smaller** pulley has the smaller wrap angle, so it slips first. Use its angle. For pulley diameters \(d\) and \(D\) and a centre distance \(C_d\),

\[\theta_b = \pi - 2\sin^{-1}\!\left(\frac{D - d}{2C_d}\right) \text{ radians}\]

A **V-belt** wedges into a grooved pulley. The wedging increases the normal force, so it behaves like a flat belt with a much larger \(\mu\), namely \(\mu/\sin\varphi\), where \(\varphi\) is half the angle of the groove.

:::eg A conveyor is driven by a flat belt. The motor pulley is 150 mm in diameter and turns at 1450 rev/min. The conveyor pulley is 400 mm, the centres are 600 mm apart and \(\mu = 0.30\). The belt's greatest safe tension is 900 N. Find the greatest power it can transmit without slipping. The conveyor needs 4.5 kW: is the drive adequate?
**Belt speed:** \(v = \pi \times 0.150 \times \dfrac{1450}{60} = 11.39\,\mathrm{m\,s^{-1}}\) [M1] [A1]

**Wrap angle on the small pulley:**
\[\theta_b = \pi - 2\sin^{-1}\!\frac{400 - 150}{2 \times 600} = 2.722\,\mathrm{rad}\ (156^\circ)\] [M1] [A1]

**Slack tension at slipping:** \(e^{0.30 \times 2.722} = 2.263\), so \(T_2 = \dfrac{900}{2.263} = 398\,\mathrm{N}\) [M1] [A1]

**Power:** \(P = (900 - 398) \times 11.39 = 5.72\,\mathrm{kW}\) [A1]

**Decision.** 5.72 kW is more than 4.5 kW, so the drive is adequate, with a margin of about a quarter for starting and wear. [B1]

**Check.** The driven pulley turns at \(1450 \times 150/400 = 544\,\mathrm{rev/min}\) with torque \((900 - 398) \times 0.200 = 100\,\mathrm{N\,m}\); times \(56.9\,\mathrm{rad\,s^{-1}}\) this gives 5.72 kW again.
:::

The belt must be fitted tight. The sum \(T_1 + T_2\) stays roughly equal to twice the fitting tension, and it pulls the two shafts together, so the bearings must carry it even when no power flows.

## Cams and followers

When you need a movement with a particular shape in time, such as "lift, wait, drop", use a cam.

:::def Cam
A shaped rotating part that pushes a follower so that the follower moves in a chosen way during each turn.
:::

:::def Follower
The part that rides on a cam and is moved by its profile. It is held in contact by gravity or a spring.
:::

Followers come in three common shapes. A **knife-edge** follower follows any profile exactly but wears quickly. A **roller** follower rolls instead of sliding, so it wears little and suits fast machines. A **flat-faced** (mushroom) follower is strong and cheap, used on engine valves, but cannot follow a hollow in the profile.

A **displacement diagram** plots the follower's movement \(s\) against the cam angle through one turn. A **rise** lifts the follower, a **return** lowers it and a **dwell** holds it still while the cam turns under it on a circular arc. The designer draws the diagram first and then builds the cam to match, starting from the **base circle**, the smallest circle of the cam.

:::html
<figure class="fig small"><svg viewBox="0 0 340 300" role="img" aria-label="Top: a cam turning anticlockwise under a knife-edge follower that slides in a guide. Bottom: the displacement diagram of the follower. It rises 20 millimetres from 0 to 120 degrees, dwells from 120 to 180 degrees, returns from 180 to 300 degrees and dwells again from 300 to 360 degrees."><path class="fm s-ink sw1" d="M112 65L116.1 65.1L120.2 65.2L124.5 65.6L128.9 66.1L133.4 66.9L138.1 68.1L142.8 69.7L147.7 71.9L152.4 74.6L157 78L161.4 82L165.3 86.7L168.6 92L171.3 97.8L173.2 104L174.2 110.5L174.2 117.2L173.2 123.9L171.2 130.4L168.3 136.5L164.6 142.2L160.3 147.5L155.5 152.3L150.2 156.6L144.5 160.3L138.4 163.4L132.1 165.8L125.5 167.6L118.8 168.6L112 169L105.2 168.5L98.6 167L92.4 164.5L86.6 161.1L81.4 157L76.9 152.3L73.3 147L70.4 141.5L68.3 135.8L67 130L66.4 124.3L66.4 118.8L66.9 113.6L67.9 108.6L69.2 104L70.7 99.7L72.5 95.6L74.3 91.8L76.2 88.1L78.2 84.5L80.4 81.1L83 77.9L85.9 75L89.1 72.4L92.5 70.2L96.1 68.4L99.9 66.9L103.9 65.9L107.9 65.2Z"/><circle class="ln-m thin dash" cx="112" cy="104" r="39"/><circle class="fi" cx="112" cy="104" r="4"/><path class="f2 s-ink sw1" d="M112 65L106 53L106 14L118 14L118 53Z"/><rect class="fm2 s-ink sw1" x="97" y="26" width="8" height="18"/><rect class="fm2 s-ink sw1" x="119" y="26" width="8" height="18"/><path class="c1 sw2" d="M58.3 73A62 62 0 0 0 61.2 139.6" marker-end="url(#ahs)"/><text class="tl" x="146" y="22">knife-edge follower</text><text class="ts" x="146" y="38">in a guide</text><text class="tl" x="182" y="106">cam</text><text class="ts" x="182" y="122">dashed: base circle</text><text class="tl" x="30" y="100" text-anchor="middle">ω</text><path class="ax" d="M44 264L332.8 264"/><path class="ax" d="M44 264L44 182"/><path class="c1 sw2" d="M44 264L51.8 263L59.6 260L67.4 255.2L75.2 249L83 241.8L90.8 234L98.6 226.2L106.4 219L114.2 212.8L122 208L129.8 205L137.6 204L145.4 204L153.2 204L161 204L168.8 204L176.6 204L184.4 204L192.2 205L200 208L207.8 212.8L215.6 219L223.4 226.2L231.2 234L239 241.8L246.8 249L254.6 255.2L262.4 260L270.2 263L278 264L285.8 264L293.6 264L301.4 264L309.2 264L317 264L324.8 264"/><path class="ln-m thin dash" d="M137.6 264L137.6 190"/><path class="ln-m thin dash" d="M184.4 264L184.4 190"/><path class="ln-m thin dash" d="M278 264L278 190"/><text class="ts" x="90.8" y="195" text-anchor="middle">rise</text><text class="ts" x="161" y="195" text-anchor="middle">dwell</text><text class="ts" x="231.2" y="195" text-anchor="middle">return</text><text class="ts" x="301.4" y="195" text-anchor="middle">dwell</text><text class="ts" x="44" y="280" text-anchor="middle">0</text><text class="ts" x="137.6" y="280" text-anchor="middle">120</text><text class="ts" x="184.4" y="280" text-anchor="middle">180</text><text class="ts" x="278" y="280" text-anchor="middle">300</text><text class="ts" x="324.8" y="280" text-anchor="middle">360</text><text class="ts" x="38" y="208" text-anchor="end">20</text><text class="ts" x="38" y="268" text-anchor="end">0</text><text class="tl" x="8" y="172">s / mm</text><text class="ts" x="184.4" y="296" text-anchor="middle">cam angle θ / °</text></svg><figcaption>A plate cam with a knife-edge follower, and its displacement diagram. Both are drawn from the same function: at angle θ the follower sits s higher than at the start.</figcaption></figure>
:::

The simplest smooth motion is **simple harmonic** (cosine) motion. For a rise \(h\) spread over a cam angle \(\beta\) (in radians):

\[s = \frac h2\left(1 - \cos\frac{\pi\theta}{\beta}\right) \quad v_{\max} = \frac{\pi h\,\omega}{2\beta} \quad a_{\max} = \frac{h}{2}\left(\frac{\pi\omega}{\beta}\right)^2\]

Here \(\omega\) is the cam's angular velocity and \(\theta = \omega t\). The velocity and acceleration come from differentiating \(s\) with respect to time.

The acceleration matters. To lower the follower fast, the force pushing it down must be large enough. A cam can push but not pull, so if the spring is too weak, the follower leaves the cam and crashes back: **follower bounce**.

:::eg The cam in the figure lifts 20 mm over 120° with simple harmonic motion and turns at 600 rev/min. The follower has a mass \(M_f = 0.15\,\mathrm{kg}\) and works vertically above the cam. Its spring pushes down with 8.0 N at the bottom of the lift and has a stiffness of \(0.50\,\mathrm{N\,mm^{-1}}\). Does the follower stay on the cam?
**Data in SI units:** \(h = 0.020\,\mathrm{m}\), \(\beta = 2\pi/3\), \(\omega = 600 \times 2\pi/60 = 62.8\,\mathrm{rad\,s^{-1}}\), so \(\pi/\beta = 1.5\).

**Greatest speed:** \(v_{\max} = 0.010 \times 1.5 \times 62.8 = 0.942\,\mathrm{m\,s^{-1}}\) [B1]

**Greatest acceleration:** \(a_{\max} = 0.010 \times (1.5 \times 62.8)^2 = 88.8\,\mathrm{m\,s^{-2}}\) [M1] [A1]

**Where is contact hardest to keep?** Near the top of the lift the follower must be decelerated, which needs a downward force. Weight helps: the spring must give at least
\[F = M_f(a - g) = 0.15 \times (88.8 - 9.81) = 11.9\,\mathrm{N}\] [M1] [A1]

**The spring at the top** gives \(8.0 + 0.50 \times 20 = 18\,\mathrm{N}\) [B1]

**Decision.** 18 N is more than 11.9 N, so contact is kept, with a factor of about 1.5. At 900 rev/min the needed force would be 28.5 N and the follower would bounce: the speed limit of the machine is set by this spring. [B1]
:::

An **eccentric** is the simplest cam: a circular disc on a shaft that is off-centre by a distance \(e\). With a flat follower it gives exactly \(s = e(1 - \cos\theta)\), pure simple harmonic motion with a lift of \(2e\).

## Cranks and linkages

### The slider-crank

The slider-crank turns rotation into reciprocation, or back again. It is the heart of piston engines, compressors and many pumps.

:::html
<figure class="fig small"><svg viewBox="0 0 340 172" role="img" aria-label="Slider-crank mechanism. A crank of length r rotates about O at angle theta to the horizontal. A connecting rod of length l joins the crank pin to a piston sliding along the horizontal line through O. The distance from O to the piston pin is x."><path class="ln-m thin dash" d="M52 92L318 92"/><circle class="ln-m thin dash" cx="62" cy="92" r="44"/><rect class="fm s-ink sw1" x="215" y="75" width="40" height="34"/><path class="ln" d="M195 71L326 71"/><path class="ln" d="M195 113L326 113"/><path class="ln thick" d="M62 92L89.1 57.3"/><path class="c1 sw3" d="M89.1 57.3L235 92"/><circle class="fp s-ink sw1" cx="62" cy="92" r="4"/><circle class="fp s-ink sw1" cx="89.1" cy="57.3" r="4"/><circle class="fp s-ink sw1" cx="235" cy="92" r="4"/><path class="c3" d="M79 92A17 17 0 0 0 72.5 78.6"/><text class="tl" x="87" y="86" text-anchor="middle">θ</text><text class="tl" x="64.5" y="70.7" text-anchor="middle">r</text><text class="tl" x="170.1" y="66.7" text-anchor="middle">l</text><text class="tl" x="50" y="108" text-anchor="middle">O</text><text class="tl" x="235" y="62" text-anchor="middle">slider (piston)</text><path class="ln-m thin" d="M62 122L62 156"/><path class="ln-m thin" d="M235 122L235 156"/><path class="ln-m thin" d="M136.5 150L62 150" marker-end="url(#ahs)"/><path class="ln-m thin" d="M160.5 150L235 150" marker-end="url(#ahs)"/><text class="tl" x="148.5" y="154" text-anchor="middle">x</text></svg><figcaption>The slider-crank. The crank of radius r turns through θ; the connecting rod of length l pushes the slider, whose distance from the crank centre is x.</figcaption></figure>
:::

The crank pin is at \((r\cos\theta,\ r\sin\theta)\) and the rod has length \(l\), so by Pythagoras

:::formula Slider-crank position
\[x = r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta}\]
\(x\) is the distance from the crank centre to the slider pin, \(r\) the crank radius, \(l\) the connecting-rod length and \(\theta\) the crank angle from the line of the slider.
:::

At \(\theta = 0\) the slider is furthest out, \(x = l + r\): **top dead centre** (TDC). At \(\theta = 180^\circ\) it is closest, \(x = l - r\): **bottom dead centre** (BDC). The **stroke** is \(2r\), whatever the rod length.

For \(r\) much smaller than \(l\), the [binomial series](#math.p3.partial) gives \(x \approx l + r\cos\theta - \dfrac{r^2\sin^2\theta}{2l}\). To differentiate this, first write \(\sin^2\theta = \tfrac12(1 - \cos 2\theta)\):

\[x \approx l - \frac{r^2}{4l} + r\cos\theta + \frac{r^2}{4l}\cos 2\theta\]

Put \(\theta = \omega t\), with \(\omega\) constant, and differentiate twice:

\[\begin{aligned} \frac{\mathrm dx}{\mathrm dt} &= -r\omega\sin\theta - \frac{r^2\omega}{2l}\sin 2\theta \\ \frac{\mathrm d^2x}{\mathrm dt^2} &= -r\omega^2\left(\cos\theta + \frac{r}{l}\cos 2\theta\right) \end{aligned}\]

The acceleration is largest at TDC. Put \(\theta = 0\): the minus sign says it points back towards the crank, and its size is

\[a_{\text{TDC}} = r\omega^2\left(1 + \frac{r}{l}\right)\]

The extra term \(r/l\) shows that the motion is **not** simple harmonic: the piston moves faster near the outer end of its stroke than near the inner end.

:::eg An engine has a crank radius of 45 mm and a connecting rod 150 mm long. It runs at 3000 rev/min. Find the stroke, how far the piston is from TDC when \(\theta = 90^\circ\), and the force needed to accelerate a 0.40 kg piston at TDC.
**Stroke** \(= 2r = 90\,\mathrm{mm}\) [B1]

**At 90°:** \(x = 0 + \sqrt{150^2 - 45^2} = 143.1\,\mathrm{mm}\) [M1]
At TDC \(x = 150 + 45 = 195\,\mathrm{mm}\), so the piston is \(51.9\,\mathrm{mm}\) from TDC [A1]

**At TDC:** \(\omega = 3000 \times 2\pi/60 = 314\,\mathrm{rad\,s^{-1}}\).
\[a = 0.045 \times 314^2 \times \left(1 + \frac{45}{150}\right) = 5770\,\mathrm{m\,s^{-2}}\] [M1] [A1]

**Force** on the piston (mass \(M_p\)): \(F = M_p a = 0.40 \times 5770 = 2.31\,\mathrm{kN}\) [A1]

**Check.** Halfway round, the piston has already moved 51.9 of its 90 mm: more than half. The force is over 500 times the piston's weight, which is why engine speeds are limited and pistons are made of light alloys.
:::

The widget draws the slider-crank and plots position, velocity and acceleration against the crank angle. Move the angle to 90° and check the position above. Then shorten the rod and watch the accelerations at TDC and BDC become more and more unequal.

:::html
<div class="widget" data-w="eng-linkage" data-type="slider" data-r="45" data-l="150" data-rpm="3000"></div>
:::

You should have seen a position curve close to a cosine, and an acceleration that is larger in size at TDC than at BDC. The longer the rod, the closer the motion comes to simple harmonic.

### Four-bar linkages

:::def Linkage
A mechanism made of rigid bars (links) joined by pivots.
:::

The most useful linkage has four links: a fixed one (the **ground**, often just the machine frame) and three moving ones. A link that turns all the way round is a **crank**; one that only swings is a **rocker**; the link joining them is the **coupler**.

:::html
<figure class="fig small"><svg viewBox="0 0 340 196" role="img" aria-label="Four-bar linkage with ground link 100 millimetres between two fixed pivots, crank 40, coupler 120 and rocker 80 millimetres. The crank turns, the coupler connects the crank to the rocker, and the rocker swings about the second pivot."><path class="ln-m thick" d="M78 160L233 160"/><path class="c2 sw2" d="M52.1 157.7A26 26 0 0 1 75.7 134.1" marker-end="url(#ahs)"/><path class="c1 sw3" d="M78 160L104.2 103.8"/><path class="ln thick" d="M104.2 103.8L280.9 45.6"/><path class="c3 sw3" d="M233 160L280.9 45.6"/><path class="f2 s-ink sw1" d="M78 160L69 174L87 174Z"/><path class="f2 s-ink sw1" d="M233 160L224 174L242 174Z"/><circle class="fp s-ink sw1" cx="78" cy="160" r="4"/><circle class="fp s-ink sw1" cx="233" cy="160" r="4"/><circle class="fp s-ink sw1" cx="104.2" cy="103.8" r="4"/><circle class="fp s-ink sw1" cx="280.9" cy="45.6" r="4"/><text class="tl" x="155.5" y="178" text-anchor="middle">ground 100</text><text class="tl" x="66.2" y="99.8" text-anchor="middle">crank 40</text><text class="tl" x="182.5" y="57.7" text-anchor="middle">coupler 120</text><text class="tl" x="312.9" y="102.8" text-anchor="middle">rocker 80</text></svg><figcaption>A four-bar linkage: three moving links and the fixed frame. Here the crank turns fully and the rocker swings to and fro.</figcaption></figure>
:::

Whether any link can turn right round depends only on the lengths.

:::key Grashof's rule
If **shortest + longest ≤ sum of the other two**, at least one link (the shortest) can turn fully relative to the others. Otherwise no link can, and every moving link attached to the ground only rocks.
:::

When the rule is met, the position of the shortest link decides the type:

| Shortest link is | Type | What happens |
|---|---|---|
| next to the ground (a side link) | crank-rocker | one link rotates, the other swings |
| the ground | double crank (drag link) | both side links rotate |
| opposite the ground (the coupler) | double rocker | both side links swing; the coupler can turn over |

If shortest + longest exactly equals the other two, the links can all lie in one line, a **change point** where the motion can go either way. A designer usually avoids it.

:::eg The linkage in the figure has ground 100 mm, crank 40 mm, coupler 120 mm and rocker 80 mm. Show that the crank can rotate fully, and find the angle through which the rocker swings.
**Grashof:** \(40 + 120 = 160 \le 100 + 80 = 180\) [M1], and the shortest link is next to the ground, so this is a crank-rocker [A1]

**Extreme positions.** The rocker is at a limit when the crank and coupler lie in one line. The distance from the crank pivot to the rocker pin is then \(120 + 40 = 160\,\mathrm{mm}\) or \(120 - 40 = 80\,\mathrm{mm}\). [M1]

**Cosine rule** in the triangle of ground (100), rocker (80) and that distance \(d\), for the angle \(\psi\) between rocker and ground:
\[\cos\psi = \frac{100^2 + 80^2 - d^2}{2 \times 100 \times 80}\] [M1]
\(d = 160\) gives \(\psi = 125.1^\circ\); \(d = 80\) gives \(\psi = 51.3^\circ\) [A1]

**Swing** \(= 125.1 - 51.3 = 73.8^\circ\) [A1]
:::

The point of the coupler traces a **coupler curve**, which can be a near straight line, a figure of eight or a loop. Designers pick the lengths and a point on the coupler to get the path they need, as in the feed mechanism that steps film or fabric forward.

In the widget, change the four lengths. Watch the Grashof message, and try to make a double crank and a linkage that jams before a full turn.

:::html
<div class="widget" data-w="eng-linkage" data-type="fourbar" data-ground="100" data-crank="40" data-coupler="120" data-rocker="80"></div>
:::

You should have seen that once shortest + longest is more than the other two, the input can only swing between two limit positions, where the coupler and output rocker line up.

:::eg Design a mechanism for an electric toothbrush that swings the brush head through 40° from a small motor turning at 4800 rev/min.
**Choose the type.** Rotary to oscillating: a crank-rocker four-bar. The motor turns the crank and the brush head is the rocker. [B1]

**First estimate.** A rocker of length \(c\) swung by a short crank \(r\) with a long coupler moves about \(r\) either side of its middle, so \(\sin 20^\circ \approx r/c\). With \(c = 12\,\mathrm{mm}\), \(r \approx 4.1\,\mathrm{mm}\). [M1] [A1]

**Fix the frame.** Take coupler \(b = 30\,\mathrm{mm}\) and ground \(f = 32\,\mathrm{mm}\), so the coupler and rocker are nearly at right angles in mid-swing.

**Check Grashof:** \(4.1 + 32 = 36.1 \le 30 + 12 = 42\), and the crank is the shortest link, next to the ground: a crank-rocker. [B1]

**Check the swing** with the cosine rule, \(d = b \pm r = 34.1\) or \(25.9\,\mathrm{mm}\): \(\psi = 89.61^\circ\) and \(49.66^\circ\). Swing \(= 39.96^\circ\), which is the 40° wanted. [M1] [A1]

**Speed.** One swing to and fro per turn: \(4800/60 = 80\) oscillations each second. The small crank is made as an offset pin on the motor shaft. [B1]
:::

A linkage can also multiply force. As two links come nearly into line (a **toggle**), a small push across the joint makes an enormous force along them, because the joint moves a long way while the ends hardly move: a huge velocity ratio. Toggle clamps and locking pliers use this.

## Bearings, lubrication and couplings

### Bearings

A **bearing** supports a moving part, usually a shaft, and lets it move with little friction and wear.

| Type | How it works | Good for |
|---|---|---|
| Plain (journal) bearing | the shaft slides in a bush | cheap, quiet, shock loads, very high speed with a full oil film |
| Ball bearing | balls roll between two rings | low friction, radial (at right angles to the shaft) and some axial (along the shaft) load |
| Roller and needle bearings | cylinders roll, touching along a line | heavier radial loads; needle types where space is tight |
| Tapered roller | conical rollers | large radial and axial loads together, such as wheel hubs |
| Thrust bearing | balls or rollers between flat rings | axial load along the shaft |

Rolling bearings fail in the end by metal fatigue of the surfaces (see [Why things break](#eng.failure)), so their life is quoted statistically.

:::def Basic rating life, \(L_{10}\)
The number of revolutions that 90% of a group of identical bearings complete or exceed before the first signs of fatigue.
:::

\[L_{10} = \left(\frac{C}{F}\right)^{3} \times 10^6 \text{ revolutions (ball bearings)}\]

\(C\) is the **dynamic load rating** from the maker's data sheet and \(F\) the steady load on the bearing. For roller bearings the power is \(\tfrac{10}{3}\) instead of 3. The strong power means that halving the load gives eight times the life.

:::eg A ball bearing supports a fan shaft running at 1450 rev/min with a steady radial load of 2.2 kN. The data sheet gives \(C = 14.8\,\mathrm{kN}\). The fan should last 10 000 hours. Is this bearing good enough? If not, choose from bearings with \(C = 19.5\), 22.5 and 29 kN.
\[L_{10} = \left(\frac{14.8}{2.2}\right)^3 = 304 \text{ million revolutions}\] [M1] [A1]

In hours: \(\dfrac{304 \times 10^6}{1450 \times 60} = 3500\,\mathrm{h}\) [M1] [A1] Not good enough.

**Required:** \(10\,000\,\mathrm{h}\) is \(10\,000 \times 1450 \times 60 = 870\) million revolutions, so \(C \ge 2.2 \times 870^{1/3} = 21.0\,\mathrm{kN}\) [M1] [A1]

**Decision.** Choose \(C = 22.5\,\mathrm{kN}\), the smallest listed rating above 21.0 kN. [B1]
:::

### Lubrication

Lubricant keeps surfaces apart, carries heat away and protects against corrosion. In **hydrodynamic** lubrication the spinning shaft drags oil into a wedge-shaped gap and floats on it, with no metal contact at all. It needs speed. At start and stop, only a thin **boundary** layer remains, and most wear happens then. **Grease** stays put and suits sealed bearings at moderate speeds. **Oil** flows, so it can cool and be filtered, as in engines and large gearboxes.

### Couplings

A **coupling** joins two shafts end to end.

- A **rigid** coupling is simple but demands exact alignment; any error bends the shafts once every turn.
- A **flexible** coupling (with a rubber element, or a bellows: a thin metal tube folded like a concertina) takes up small misalignment and softens shocks.
- A **universal joint** (Hooke's joint) joins shafts at an angle. A single joint makes the output speed rise and fall twice each turn; a correctly set pair cancels this.
- A **clutch** is a coupling that can engage and disengage while running.

## Pneumatic cylinders

A compressed-air **cylinder** is the simplest way to get a straight push. Factories use them for clamping, sorting and pick-and-place.

:::def Gauge pressure
Pressure measured above atmospheric pressure. A pneumatic supply marked 6 bar is usually 6 bar gauge, and \(1\,\mathrm{bar} = 10^5\,\mathrm{Pa} = 0.1\,\mathrm{N\,mm^{-2}}\).
:::

A **single-acting** cylinder is pushed out by air and back by a spring. A **double-acting** one is driven both ways. The force is pressure times the area the air pushes on:

:::html
<figure class="fig small"><svg viewBox="0 0 340 214" role="img" aria-label="Two views of a double-acting pneumatic cylinder. Extending: air pushes on the whole back face of the piston, diameter D. Retracting: air pushes on the rod side, where the rod of diameter d takes up part of the face."><rect class="f1" x="30" y="24" width="100" height="44"/><rect class="fp" x="130" y="24" width="100" height="44"/><rect class="f2 s-ink sw1" x="123" y="24" width="14" height="44"/><rect class="fm s-ink sw1" x="137" y="39" width="139" height="14"/><path class="ln thick" d="M30 24L230 24"/><path class="ln thick" d="M30 68L230 68"/><path class="ln thick" d="M30 24L30 68"/><path class="ln thick" d="M230 24L230 39"/><path class="ln thick" d="M230 53L230 68"/><path class="c1 sw2" d="M70 90L70 72" marker-end="url(#ahs)"/><text class="ts" x="82" y="86">air in</text><path class="c3 sw2" d="M282 46L312 46" marker-end="url(#ahs)"/><text class="tl" x="304" y="34" text-anchor="middle">F</text><text class="tl" x="130" y="14" text-anchor="middle">extend: area πD²/4</text><rect class="fp" x="30" y="128" width="120" height="44"/><rect class="f1" x="150" y="128" width="80" height="44"/><rect class="f2 s-ink sw1" x="143" y="128" width="14" height="44"/><rect class="fm s-ink sw1" x="157" y="143" width="119" height="14"/><path class="ln thick" d="M30 128L230 128"/><path class="ln thick" d="M30 172L230 172"/><path class="ln thick" d="M30 128L30 172"/><path class="ln thick" d="M230 128L230 143"/><path class="ln thick" d="M230 157L230 172"/><path class="c1 sw2" d="M196 196L196 176" marker-end="url(#ahs)"/><text class="ts" x="208" y="192">air in</text><path class="c3 sw2" d="M316 150L286 150" marker-end="url(#ahs)"/><text class="tl" x="304" y="138" text-anchor="middle">F</text><text class="tl" x="150" y="118" text-anchor="middle">retract: area π(D² − d²)/4</text><text class="ts" x="248" y="70">rod d</text><text class="tl" x="22" y="50" text-anchor="end">D</text></svg><figcaption>A double-acting pneumatic cylinder. On the return stroke the rod takes up part of the piston face, so the same pressure gives less force.</figcaption></figure>
:::

:::formula Cylinder force and speed
\[F_{\text{out}} = p\,\frac{\pi D^2}{4} \qquad F_{\text{return}} = p\,\frac{\pi (D^2 - d^2)}{4} \qquad v = \frac{\dot V}{A}\]
\(p\) is the gauge pressure, \(D\) the bore (inside diameter), \(d\) the rod diameter, \(\dot V\) the volume flow rate of air into the cylinder (measured at cylinder pressure) and \(A\) the area it pushes on.
:::

Working in \(\mathrm{N\,mm^{-2}}\) and mm gives forces straight in newtons. Real cylinders lose some force to seal friction, often allowed for with an efficiency of about 0.8 to 0.9. The speed is set not by the pressure but by how fast air can flow, so designers fit **flow restrictors**, usually on the exhaust side, which gives steady, controllable motion.

:::eg A robot gripper is driven by a cylinder of bore 25 mm with a 10 mm rod, at 6.0 bar gauge. Find the force on the outstroke and on the return stroke, ignoring friction.
\(p = 6.0\,\mathrm{bar} = 0.60\,\mathrm{N\,mm^{-2}}\) [B1]

**Out:** \(F = 0.60 \times \dfrac{\pi \times 25^2}{4} = 295\,\mathrm{N}\) [M1] [A1]

**Return:** \(F = 0.60 \times \dfrac{\pi (25^2 - 10^2)}{4} = 247\,\mathrm{N}\) [M1] [A1]

**Check.** The return force is smaller by \(100/625 = 16\%\), the fraction of the face taken by the rod. If the gripper must hold with the larger force, close it on the outstroke.
:::

:::eg A clamp must press with at least 500 N using air at 5.0 bar gauge. Take the cylinder efficiency as 0.80. Choose a bore from 25, 32, 40 and 50 mm.
**Needed:** \(F = \eta p A\), so \(A = \dfrac{500}{0.80 \times 0.50} = 1250\,\mathrm{mm^2}\) [M1] [A1]

\(D = \sqrt{4A/\pi} = 39.9\,\mathrm{mm}\) [M1] [A1]

**Decision.** A 40 mm bore gives 503 N, only 0.5% over the requirement, and supply pressure often drops when other machines draw air. Choose the **50 mm** bore, which gives 785 N. [B1]
:::

How fast will it move? A 32 mm bore fed with \(0.40\,\mathrm{L\,s^{-1}} = 4.0 \times 10^5\,\mathrm{mm^3\,s^{-1}}\) has \(A = 804\,\mathrm{mm^2}\), so \(v = 4.0 \times 10^5/804 = 497\,\mathrm{mm\,s^{-1}}\): a 100 mm stroke takes about 0.20 s.

:::warn Ratios upside down, and free energy
- Gear ratio is **driven** over **driver** (or input speed over output speed). If your reduction gearbox speeds things up, you have it upside down.
- Speed and torque never both rise. Check with power: output \(\le\) input.
- An idler changes direction only. Leave it out of the ratio.
- Belt wrap angle goes into \(e^{\mu\theta_b}\) in **radians**, on the smaller pulley.
- On the return stroke, subtract the rod's area from the piston's.
:::

:::exam Mechanism questions
- Say what type of motion goes in and comes out, using the four names.
- In a sketch-and-notes design answer, label the input, the output, the pivots and the fixed parts, and add arrows showing each movement.
- Show the ratio before the answer, with its meaning: "\(G = 45/15 = 3\), so the output turns at a third of the speed".
- When asked why a mechanism was chosen, give a property and a benefit: "a worm drive is self-locking, so the load stays up if the motor stops".
:::

:::board
OCR H404 written papers have no formula sheet. A formula you need is usually printed in the question, but simple ones, such as efficiency, are not. Learn \(\eta = MA/VR\), the gear ratio and \(F = pA\).
:::

:::eg Spot the error: a motor turns at 960 rev/min with a torque of 4.0 N m. It drives a 20-tooth gear, which turns a 30-tooth idler, which turns a 60-tooth gear on the output shaft. The train is 90% efficient. Find the output speed and torque.
A student wrote this answer.

Line 1: \(G = \dfrac{30}{20} \times \dfrac{60}{30} = 3\)
Line 2: \(n = 960/3 = 320\,\mathrm{rev/min}\)
Line 3: \(T = 0.90 \times 4.0 / 3 = 1.2\,\mathrm{N\,m}\)

Lines 1 and 2 are correct [B1] [B1]. **Line 3 is wrong:** the torque was divided by the ratio. A reduction slows the shaft and **multiplies** the torque, so this method earns [M0] [A0].

Correct working: \(T = 0.90 \times 3 \times 4.0\) [M1] \(= 10.8\,\mathrm{N\,m}\) [A1]

Check by power: in \(4.0 \times 100.5 = 402\,\mathrm{W}\); the student's output is only \(1.2 \times 33.5 = 40\,\mathrm{W}\), which would mean 90% of the power had vanished.
:::

:::try Practice
Q: A nutcracker has the nut 30 mm from the hinge. You squeeze with 50 N, 150 mm from the hinge, and the efficiency is 0.90. What force acts on the nut?
A: \(VR = 150/30 = 5\). \(MA = 0.90 \times 5 = 4.5\). Force \(= 4.5 \times 50 = 225\,\mathrm{N}\).
Q: A 60 kg crate is pushed up a ramp 4.0 m long that rises 0.50 m, with a force of 140 N along the ramp. Find the efficiency.
A: \(VR = 4.0/0.50 = 8\). Load \(= 60 \times 9.81 = 589\,\mathrm{N}\), so \(MA = 589/140 = 4.20\). \(\eta = 4.20/8 = 53\%\).
Q: A 24-tooth gear turning at 1200 rev/min with 6.0 N m drives a 72-tooth gear. The mesh is 95% efficient. Find the output speed, torque and direction.
A: \(G = 72/24 = 3\). Speed \(= 400\,\mathrm{rev/min}\), torque \(= 0.95 \times 3 \times 6.0 = 17.1\,\mathrm{N\,m}\), opposite direction to the input.
Q: A pinion with 18 teeth of module 2.5 mm drives a rack. The pinion turns at 30 rev/min. How fast does the rack move?
A: \(d = 2.5 \times 18 = 45\,\mathrm{mm}\). Travel per turn \(= \pi \times 45 = 141\,\mathrm{mm}\). Speed \(= 141 \times 30/60 = 70.7\,\mathrm{mm\,s^{-1}}\).
Q: A belt runs at \(8.0\,\mathrm{m\,s^{-1}}\) with tensions of 650 N and 250 N. What power does it transmit?
A: \(P = (650 - 250) \times 8.0 = 3200\,\mathrm{W}\), 3.2 kW.
Q: An epicyclic set has a 24-tooth sun, held still, and a 72-tooth ring driven at 500 rev/min. Find the carrier speed and direction.
A: \(0 + 500 \times 72 = \omega_c \times 96\), so \(\omega_c = 375\,\mathrm{rev/min}\), same direction as the ring.
Q: A double-acting cylinder of bore 50 mm and rod 20 mm runs on 5.0 bar gauge. Find the force each way, ignoring friction.
A: Out: \(0.50 \times \pi \times 50^2/4 = 982\,\mathrm{N}\). Return: \(0.50 \times \pi (50^2 - 20^2)/4 = 825\,\mathrm{N}\).
Q: A four-bar linkage has ground 80 mm, a side link 50 mm, coupler 90 mm and other side link 70 mm. Name its type.
A: \(50 + 90 = 140 \le 80 + 70 = 150\), so it is Grashof. The shortest link is next to the ground: a crank-rocker.
Q: A cam turns at 150 rev/min. Its displacement diagram is made of these parts: the follower rises 24 mm while the cam turns from 0° to 90°, stays still from 90° to 150°, falls back to zero from 150° to 330°, and stays still from 330° to 360°. State the lift, find the time the follower is at rest in each turn, and find its mean speed while rising and while falling.
A: Lift \(= 24\,\mathrm{mm}\). One turn takes \(60/150 = 0.40\,\mathrm{s}\). The dwells cover \(60^\circ + 30^\circ = 90^\circ\), a quarter of a turn, so it rests for 0.10 s. Rising takes 90°, also 0.10 s, so the mean speed is \(24/0.10 = 240\,\mathrm{mm\,s^{-1}}\). Falling takes 180°, 0.20 s, so the mean speed is \(120\,\mathrm{mm\,s^{-1}}\).
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by velocity ratio. Explain why the mechanical advantage of a real machine is less than its velocity ratio.
A: The distance moved by the effort divided by the distance moved by the load in the same time [B1]. Some of the input work is wasted against friction (or in lifting moving parts) [B1], so for the same movement the machine delivers a smaller load than a perfect one would [B1].
Q: [4 marks] ★ A hand screw press has a screw of lead 4.0 mm and a handle 200 mm from the axis. Its efficiency is 35%. A force of 50 N is applied to the handle. Calculate the force the press exerts.
A: \(VR = \dfrac{2\pi \times 200}{4.0} = 314\) [M1] [A1]
Force \(= 0.35 \times 314 \times 50\) [M1] \(= 5.50\,\mathrm{kN}\) [A1]
Q: [6 marks] ★★ A motor at 2800 rev/min must turn a drum at 100 rev/min through a two-stage compound train. Each driving gear has 14 teeth. (a) Choose tooth numbers for the driven gears. (b) The motor torque is 1.2 N m and the overall efficiency 0.90. Calculate the drum torque. (c) State the direction of the drum compared with the motor.
H: First find the overall ratio, then split it into two whole numbers, each no more than about 7.
A: (a) \(G = 2800/100 = 28\) [M1], split as \(4 \times 7\) [M1], so the driven gears have 56 and 98 teeth [A1]
(b) \(T = 0.90 \times 28 \times 1.2\) [M1] \(= 30.2\,\mathrm{N\,m}\) [A1]
(c) The same direction, because there are two meshes [B1]
Q: [7 marks] ★★ A flat belt connects a 120 mm motor pulley turning at 1440 rev/min to a 360 mm pulley. The centres are 500 mm apart, \(\mu = 0.35\) and the tight-side tension must not exceed 700 N. Calculate the greatest power the belt can transmit without slipping.
H: Find the wrap angle on the small pulley in radians.
H: Then \(T_2 = 700/e^{\mu\theta_b}\), and \(P = (T_1 - T_2)v\).
A: \(v = \pi \times 0.120 \times 1440/60 = 9.05\,\mathrm{m\,s^{-1}}\) [M1]
\(\theta_b = \pi - 2\sin^{-1}\dfrac{360 - 120}{1000}\) [M1] \(= 2.657\,\mathrm{rad}\) [A1]
\(e^{0.35 \times 2.657} = 2.534\) [M1], so \(T_2 = 276\,\mathrm{N}\) [A1]
\(P = (700 - 276) \times 9.05\) [M1] \(= 3.83\,\mathrm{kW}\) [A1]
Q: [8 marks] ★★ An air compressor has a crank of radius 30 mm and a connecting rod 100 mm long, and runs at 900 rev/min. (a) State the stroke. (b) Calculate the distance of the piston from top dead centre when the crank has turned 60° from it. (c) The piston has a mass of 0.25 kg. Calculate the force needed to accelerate it at top dead centre.
H: At TDC, \(x = l + r\). Find \(x\) at 60° and subtract.
A: (a) \(2r = 60\,\mathrm{mm}\) [B1]
(b) \(x = 30\cos 60^\circ + \sqrt{100^2 - 30^2 \sin^2 60^\circ}\) [M1] \(= 15 + 96.57 = 111.6\,\mathrm{mm}\) [A1]
Distance from TDC \(= 130 - 111.6 = 18.4\,\mathrm{mm}\) [A1]
(c) \(\omega = 94.2\,\mathrm{rad\,s^{-1}}\) [B1], \(a = r\omega^2(1 + r/l) = 0.030 \times 94.2^2 \times 1.3\) [M1] \(= 346\,\mathrm{m\,s^{-2}}\) [A1]
\(F = 0.25 \times 346 = 86.6\,\mathrm{N}\) [A1]
Q: [9 marks] ★★★ The first stage of a wind turbine gearbox is an epicyclic set with a fixed ring. The sun has 20 teeth and each planet 40. The rotor drives the carrier at 15 rev/min, delivering 1.5 MW, and the sun is the output. (a) Find the number of ring teeth. (b) Find the speed of the sun. (c) Calculate the torque from the rotor. (d) The stage is 98% efficient: calculate the output torque. (e) Find the speed of each planet relative to the carrier.
H: \(N_r = N_s + 2N_p\). Then set \(\omega_r = 0\) in the epicyclic equation.
H: Torque \(= P/\omega\), with \(\omega\) in rad s⁻¹.
H: Seen from the carrier, the sun and planet are an ordinary pair of gears.
A: (a) \(N_r = 20 + 2 \times 40 = 100\) [B1]
(b) \(\omega_s \times 20 = 15 \times 120\) [M1], so \(\omega_s = 90\,\mathrm{rev/min}\) [A1]
(c) \(\omega = 15 \times 2\pi/60 = 1.571\,\mathrm{rad\,s^{-1}}\), \(T = 1.5 \times 10^6/1.571\) [M1] \(= 955\,\mathrm{kN\,m}\) [A1]
(d) Ratio 6, so \(T_{\text{sun}} = 0.98 \times 955/6\) [M1] \(= 156\,\mathrm{kN\,m}\) [A1]
(e) \(\omega_p - \omega_c = -(\omega_s - \omega_c) \times \dfrac{20}{40} = -(90 - 15) \times 0.5\) [M1] \(= -37.5\,\mathrm{rev/min}\), against the sun's direction [A1]
Q: [8 marks] ★★★ A pneumatic clamp uses a cylinder of bore 32 mm at 5.0 bar gauge to push one end of a lever 150 mm from its pivot. The clamping pad is 60 mm from the pivot on the other side. The lever is 90% efficient; ignore cylinder friction. (a) Calculate the clamping force. (b) The cylinder has a 50 mm stroke: how far does the pad move? (c) Air flows in at \(0.20\,\mathrm{L\,s^{-1}}\) (at cylinder pressure). Calculate the time for the stroke.
H: Find the cylinder force first, then take moments, then allow for the efficiency.
H: \(1\,\mathrm{L} = 10^6\,\mathrm{mm^3}\).
A: (a) \(F = 0.50 \times \pi \times 32^2/4\) [M1] \(= 402\,\mathrm{N}\) [A1]
Pad force \(= 0.90 \times 402 \times 150/60\) [M1] \(= 905\,\mathrm{N}\) [A1]
(b) \(50 \times 60/150 = 20\,\mathrm{mm}\) [B1]
(c) \(A = 804\,\mathrm{mm^2}\), \(v = \dfrac{2.0 \times 10^5}{804}\) [M1] \(= 249\,\mathrm{mm\,s^{-1}}\) [A1], so \(t = 50/249 = 0.20\,\mathrm{s}\) [A1]
Q: [6 marks] ★★ A cam turns at 120 rev/min. Its follower must rise 30 mm with simple harmonic motion while the cam turns through 150°, stay at the top for 60°, return to the bottom with simple harmonic motion in the next 90°, and stay there for the rest of the turn. (a) Sketch and label the displacement diagram. (b) Find the time for which the follower is held at the top. (c) Find its greatest speed during the rise.
H: Plot lift against cam angle for one turn. Mark every angle where the motion changes.
H: \(v_{\max} = \pi h\omega/(2\beta)\), with the rise angle \(\beta\) in radians.
A: (a) Axes of lift and cam angle, with 30 mm and the angles 150°, 210°, 300° and 360° marked [B1]
A smooth S-shaped rise that is flat at both ends, then a flat dwell [B1]
A steeper S-shaped return from 210° to 300°, then a flat dwell at zero [B1]
:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="Displacement diagram. The follower rises 30 millimetres with simple harmonic motion from 0 to 150 degrees, dwells to 210 degrees, returns with simple harmonic motion from 210 to 300 degrees and dwells to 360 degrees."><path class="ax" d="M44 150L332.8 150"/><path class="ax" d="M44 150L44 36"/><path class="c1 sw2" d="M44 150L47.9 149.8L51.8 149L55.7 147.8L59.6 146.1L63.5 144L67.4 141.4L71.3 138.4L75.2 135.1L79.1 131.5L83 127.5L86.9 123.3L90.8 118.9L94.7 114.4L98.6 109.7L102.5 105L106.4 100.3L110.3 95.6L114.2 91.1L118.1 86.7L122 82.5L125.9 78.5L129.8 74.9L133.7 71.6L137.6 68.6L141.5 66L145.4 63.9L149.3 62.2L153.2 61L157.1 60.2L161 60L164.9 60L168.8 60L172.7 60L176.6 60L180.5 60L184.4 60L188.3 60L192.2 60L196.1 60L200 60L203.9 60L207.8 60L211.7 60.7L215.6 62.7L219.5 66L223.4 70.5L227.3 76.1L231.2 82.5L235.1 89.6L239 97.2L242.9 105L246.8 112.8L250.7 120.4L254.6 127.5L258.5 133.9L262.4 139.5L266.3 144L270.2 147.3L274.1 149.3L278 150L281.9 150L285.8 150L289.7 150L293.6 150L297.5 150L301.4 150L305.3 150L309.2 150L313.1 150L317 150L320.9 150L324.8 150"/><path class="ln-m thin dash" d="M161 150L161 63"/><path class="ln-m thin dash" d="M207.8 150L207.8 63"/><path class="ln-m thin dash" d="M44 60L158 60"/><text class="ts" x="44" y="166" text-anchor="middle">0</text><text class="ts" x="161" y="166" text-anchor="middle">150</text><text class="ts" x="207.8" y="166" text-anchor="middle">210</text><text class="ts" x="278" y="166" text-anchor="middle">300</text><text class="ts" x="324.8" y="166" text-anchor="middle">360</text><text class="ts" x="38" y="64" text-anchor="end">30</text><text class="ts" x="38" y="154" text-anchor="end">0</text><text class="tl" x="8" y="24">s / mm</text><text class="ts" x="184.4" y="184" text-anchor="middle">cam angle θ / °</text><text class="ts" x="102.5" y="52" text-anchor="middle">rise</text><text class="ts" x="184.4" y="52" text-anchor="middle">dwell</text><text class="ts" x="253" y="52" text-anchor="middle">return</text><text class="ts" x="303" y="140" text-anchor="middle">dwell</text></svg><figcaption>The displacement diagram for the cam of this question.</figcaption></figure>
:::
(b) The cam turns \(120 \times 360/60 = 720^\circ\) each second, so 60° takes 0.083 s [B1]
(c) \(\omega = 120 \times 2\pi/60 = 12.57\,\mathrm{rad\,s^{-1}}\) and \(\beta = 5\pi/6\), so \(v_{\max} = \dfrac{\pi \times 30 \times 12.57}{2 \times 2.618}\) [M1] \(= 226\,\mathrm{mm\,s^{-1}}\) [A1]
Q: [6 marks] ★★ An electric motor drives a centrifugal pump at 1440 rev/min. Motor and pump are bolted separately to a floor frame, so their shafts may be out of line by up to 0.3 mm. The pump bearing next to the impeller (the spinning wheel that drives the water) carries a steady radial load of 3.0 kN and a small thrust along the shaft; together they are equivalent to 3.0 kN. (a) Choose a type of bearing and give a reason. (b) Choose a type of coupling and give a reason. (c) The chosen ball bearing has \(C = 30\,\mathrm{kN}\). Calculate its rating life \(L_{10}\) in hours.
H: Which bearing takes a radial load and some axial load, at this speed, with little friction?
H: \(L_{10} = (C/F)^3\) million revolutions for a ball bearing. Then divide by revolutions per hour.
A: (a) A ball bearing [B1]: it takes a radial load together with some axial load and runs with low friction at this speed [B1] (a tapered roller would also carry both, but is meant for larger loads)
(b) A flexible coupling, for example with a rubber or bellows element [B1]: it takes up the small misalignment, where a rigid one would bend the shafts once every turn [B1]
(c) \(L_{10} = (30/3.0)^3 = 1000\) million revolutions [M1], so the life is \(\dfrac{1000 \times 10^6}{1440 \times 60} = 11\,600\) hours [A1]
:::

:::try Stretch for A*
Q: [5 marks] ★★★ A sailor holds a boat by wrapping a rope round a post. The coefficient of friction is 0.25 and she can pull with 60 N. The boat pulls with 5.0 kN. (a) How many turns are needed? (b) With three full turns, what is the greatest pull she can hold?
H: The rope behaves like a belt on the point of slipping: \(T_1/T_2 = e^{\mu\theta_b}\), with the wrap angle \(\theta_b\) as large as you like.
H: One turn is \(2\pi\) radians.
A: (a) \(\theta = \dfrac{\ln(5000/60)}{0.25}\) [M1] \(= 17.7\,\mathrm{rad}\) [A1], which is 2.82 turns, so 3 full turns [A1]
(b) \(T_1 = 60 \times e^{0.25 \times 6\pi}\) [M1] \(= 6.68\,\mathrm{kN}\) [A1]
Q: [7 marks] ★★★ A hybrid car splits power with an epicyclic set: the engine drives the carrier, the ring is geared to the wheels and the sun drives a generator. The sun has 30 teeth and the ring 78. (a) The engine runs at 2000 rev/min and the ring at 1500 rev/min. Find the sun speed. (b) Find the sun speed with the car stationary and the engine still at 2000 rev/min. (c) The engine delivers 100 N m. Show that, with no friction, the torque passed to the ring is about 72 N m.
H: For (c), the three external torques on the set must add to zero, and so must the three powers.
H: Try \(\omega_s = \omega_r = \omega_c\) in the power equation, then put in any other motion.
A: (a) \(\omega_s \times 30 + 1500 \times 78 = 2000 \times 108\) [M1] \(\omega_s = 3300\,\mathrm{rev/min}\) [A1]
(b) \(\omega_s = 2000 \times 108/30 = 7200\,\mathrm{rev/min}\) [A1]
(c) Let the output torques taken from sun and ring be \(T_s\) and \(T_r\). Equilibrium: \(T_c = T_s + T_r\). Power: \(T_c \omega_c = T_s\omega_s + T_r\omega_r\) [M1]
The speeds are linked by \(\omega_c = \dfrac{30\omega_s + 78\omega_r}{108}\). Put this into the power equation:
\[\frac{30}{108}T_c\,\omega_s + \frac{78}{108}T_c\,\omega_r = T_s\omega_s + T_r\omega_r\]
This holds for every pair of speeds, so the terms in \(\omega_s\) must match, and so must the terms in \(\omega_r\): \(T_s = \dfrac{30}{108}T_c\) and \(T_r = \dfrac{78}{108}T_c\) [M1] [A1]
\(T_r = 100 \times 78/108 = 72.2\,\mathrm{N\,m}\) [A1]
:::

:::quiz
? A windscreen wiper blade moves to and fro along an arc. What type of motion is this?
- Reciprocating motion
- Rotary motion
+ Oscillating motion
- Linear motion
> Reciprocating motion is to and fro in a straight line; along an arc it is oscillating.

? An idler gear is added between a driver and a driven gear. What changes?
+ Only the direction of the output
- The gear ratio and the direction
- Only the gear ratio of the train
- The output torque and the speed
> The idler's tooth number cancels from the ratio. It adds one more mesh, so the direction flips (and a little more power is lost).

? A gearbox reduces speed by a ratio of 4 with an efficiency of 0.90. The output torque, compared with the input torque, is
- 4 times as large
- 0.225 times as large
- 0.90 times as large
+ 3.6 times as large
> Torque out = η × G × torque in = 0.90 × 4 = 3.6. The efficiency takes its share from the torque, because the speed ratio is fixed by the teeth.

? A screw jack has an efficiency of 30%. What follows?
- It needs less effort than a perfect jack
+ It will not run backwards under its load
- Its velocity ratio is also only 30%
- Its mechanical advantage is below one
> Below 50% efficiency the load cannot overcome friction, so the jack is self-locking.

? An open belt drive is overloaded. Where does the belt slip first?
- On the larger pulley, as it turns slowly
+ On the smaller pulley, as its wrap is less
- On both pulleys at exactly the same load
- On neither: the belt snaps before slipping
> T₁/T₂ can reach only e^(μθ). The smaller pulley has the smaller wrap angle, so it reaches its limit first.

? Why does a double-acting cylinder give less force on the return stroke?
- The air pressure falls on the way back
- The piston moves faster on the way back
+ The rod covers part of the piston face
- The friction of the seals then doubles
> The pressure is the same, but it acts on the piston area minus the rod area.

? A four-bar linkage obeys Grashof's rule and its shortest link is the fixed ground. It is a
+ double crank: both side links can rotate
- crank-rocker: one side link swings
- double rocker: both side links swing
- change-point linkage that always jams
> With the shortest link fixed, both links joined to it can turn all the way round (a drag link).

? Two spur gears (ordinary gears, with teeth parallel to the shaft) will mesh properly only if they have the same
- number of teeth
- outside diameter
- shaft diameter
+ module
> The module sets the tooth size: m = d/N. Gears with equal module can have any tooth numbers.
:::

:::checklist What you can now do
- [ ] I can name the four types of motion and choose a mechanism to convert one to another.
- [ ] I can use mechanical advantage, velocity ratio and efficiency for levers, pulleys, ramps and screws.
- [ ] I can find speed, torque and direction in simple and compound gear trains, worm drives, racks, chains and belts.
- [ ] I can analyse an epicyclic gear with \(\omega_sN_s + \omega_rN_r = \omega_c(N_s + N_r)\).
- [ ] I can use \(P = (T_1 - T_2)v\) and \(T_1/T_2 = e^{\mu\theta_b}\) for a belt drive.
- [ ] I can read and sketch a cam displacement diagram and name follower types.
- [ ] I can analyse a slider-crank and apply Grashof's rule to a four-bar linkage.
- [ ] I can choose bearings, lubrication and couplings, and calculate the force and speed of a pneumatic cylinder.
:::

## Limits of the model

- Links, shafts and teeth are taken as rigid. Real ones bend, and clearances (**backlash**) let the output lag when the motion reverses.
- Efficiency is taken as one constant number. It really changes with load, speed, temperature and lubricant.
- Belts were treated without their mass; at high speed the centrifugal force reduces the grip.
- Mechanisms were analysed by position and speed. A first-year course goes on to the forces on every joint, including the inertia of the links, which matters greatly at speed.

:::recap
- Four motions: linear, rotary, reciprocating, oscillating. Mechanisms convert between them.
- \(MA = \) load ÷ effort, \(VR\) = distance by effort ÷ distance by load, \(\eta = MA/VR\). Screw: \(VR = 2\pi R/L\); below 50% efficiency it is self-locking.
- Gears: \(N_1 n_1 = N_2 n_2\), \(G = n_{\text{in}}/n_{\text{out}}\), \(T_{\text{out}} = \eta G T_{\text{in}}\). Compound ratios multiply; idlers change direction only. Module \(m = d/N\).
- Epicyclic: \(\omega_sN_s + \omega_rN_r = \omega_c(N_s + N_r)\), \(N_r = N_s + 2N_p\).
- Belt: \(P = (T_1 - T_2)v\), \(T_1/T_2 = e^{\mu\theta_b}\) in radians on the smaller pulley.
- Cam: rise, dwell, return; check the spring keeps the follower in contact.
- Slider-crank: \(x = r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta}\), stroke \(2r\). Grashof: shortest + longest ≤ the other two.
- Cylinder: \(F = pA\), smaller area on the return; flow rate sets speed. Bearing life \((C/F)^3\) million revolutions for ball bearings.
:::

:::links
- explore: [Gears](https://ciechanow.ski/gears/) · Bartosz Ciechanowski · interactive 3D gears, from tooth shapes to epicyclics
- explore: [507 Mechanical Movements](https://507movements.com/) · 507 movements · a classic picture catalogue of mechanisms, many animated
- read: [Mechanical power transmission](https://www.tec-science.com/mechanical-power-transmission/) · tec-science · gears, belts and planetary sets explained step by step
- watch: [The Efficient Engineer topics](https://efficientengineer.com/topics/) · The Efficient Engineer · short animated videos on mechanical design and dynamics
- practise: [Mechanical engineering questions](https://www.indiabix.com/mechanical-engineering/) · IndiaBIX · multiple-choice practice [unofficial]
- practise: [Problem sets for applicants](https://i-want-to-study-engineering.org/) · I Want to Study Engineering · harder problems with mechanisms and mechanics

Links checked 23 December 2026.
:::

Next: [Vibrations](#eng.vibrations)

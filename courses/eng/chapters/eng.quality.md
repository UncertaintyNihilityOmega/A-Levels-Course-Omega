@chapter eng.quality
@title Quality, cost and production
@level a2
@paper H404 sections 7.4, 7.5 and 8.3 · First-year manufacturing
@time 9–11 hours
@summary A factory makes thousands of parts and no two are identical. You will predict how many will be wrong with the normal distribution, judge a process with \(C_p\) and \(C_{pk}\), watch it with a control chart, and work out what each part costs and how fast a line can run.

:::why
One part that fits is a prototype. Ten thousand parts that all fit, at a price someone will pay, is engineering. The tools here tell you whether a machine can hold a tolerance, when it has started to drift, and whether a change will pay for itself. Manufacturing engineers use them every day.
:::

## Before you start

You need the [normal distribution](#math.s1.normal), the spread of a sample mean from [Sampling and estimation](#math.s2.sampling), tolerances from [Engineering drawings and tolerances](#eng.drawings) and the processes in [Manufacturing processes](#eng.manufacturing).

:::try Warm-up
Q: (#math.s1.normal) A length is normally distributed with mean 50 mm and standard deviation 2 mm. Find the number of standard deviations that 54 mm lies above the mean.
A: \(z = \dfrac{54 - 50}{2} = 2\).
Q: (#math.s2.sampling) Single measurements have standard deviation 6 units. Find the standard deviation of the mean of 9 of them.
A: \(\dfrac{6}{\sqrt 9} = 2\) units.
Q: (#eng.drawings) A shaft is drawn as \(\varnothing 20 \pm 0.05\) mm. State the largest and smallest acceptable diameters.
A: 20.05 mm and 19.95 mm.
:::

## Three words: control, assurance, management

A batch of 2000 brackets reaches the customer and 40 do not fit. Three different kinds of work could have stopped that, and they have three different names.

:::def Quality control (QC)
The activities that check a product or process against its requirements and act on what they find: measuring, testing, sorting, adjusting.
:::

:::def Quality assurance (QA)
The planned system that gives confidence that requirements **will** be met: written procedures, trained staff, calibrated instruments, checked suppliers and audits that the system is followed.
:::

:::def Total quality management (TQM)
An approach in which everyone in an organisation, not only an inspection department, is responsible for quality and works to improve every process all the time, to satisfy the customer.
:::

QC looks at the **product**. QA looks at the **system** that makes the product. TQM is about the **people and culture** of the whole firm, including the offices, the buyers and the suppliers. A firm needs all three: a measurement (QC) is only worth trusting if the instrument was calibrated (QA), and a fault is only fixed for good if the people who see it are allowed and expected to report it (TQM).

| | Quality control | Quality assurance | Total quality management |
|---|---|---|---|
| Question | is this part right? | is our system likely to give right parts? | how can we all do better? |
| When | during and after making | before and during | all the time |
| Who | operators, inspectors | quality engineers, auditors | everyone |
| Example | gauging a hole | a procedure for calibrating gauges | a team redesigning its own workstation |

:::eg A firm makes printed circuit boards. Classify each activity as quality control, quality assurance or total quality management: (a) a camera checks each board for missing components; (b) an auditor checks that the solder oven's temperature profile is recorded every shift, as the procedure says; (c) every month, operators from all areas meet to remove the causes of the three commonest faults.
(a) The product itself is checked, so this is **quality control**. [B1]

(b) The auditor checks that the **system** is followed, so this is **quality assurance**. [B1]

(c) Everyone takes part in improving the process for good: **total quality management**. [B1]

**Check.** Ask what is being examined: a part, a system, or the way the whole workforce works. That gives the answer each time.
:::

### The cost of getting it wrong

Quality costs money, and poor quality costs more. It helps to split the costs into three kinds: **prevention** (better design, training, a jig), **appraisal** (inspecting and testing) and **failure** (scrap, rework, returns, lost customers). The earlier a fault is stopped, the cheaper it is.

:::eg A workshop makes 2000 parts. At present 1% are faulty. A faulty part that reaches the customer costs £35. Inspecting every part costs £0.20 each and catches 90% of the faults, and each caught part costs £4 to rework. Alternatively, a £150 change to the fixture would cut the fault rate to 0.1% with no inspection. Compare the three plans.
**No action.** \(2000 \times 0.01 = 20\) faults reach customers: \(20 \times 35 = £700\). [M1]

**Inspect.** Inspection \(2000 \times 0.20 = £400\). Caught \(0.9 \times 20 = 18\), rework \(18 \times 4 = £72\). Escaped 2, costing \(2 \times 35 = £70\). Total \(£542\). [M1]

**Change the fixture.** \(2000 \times 0.001 = 2\) faults: \(150 + 2 \times 35 = £220\). [A1]

**Decision.** Change the fixture. Preventing faults beats both finding them and paying for them. [B1]

**Check.** The fixture stays for later batches, so its advantage grows. The sums ignore the harm to the firm's reputation, which makes prevention look even better.
:::

## Standards

Two firms can only share parts if they mean the same thing by "M6 thread", "10 mm fit" or "tested". A **standard** is how they agree.

:::def Standard
An agreed, published document that sets out requirements, methods or dimensions, so that products and tests from different places are compatible, safe and comparable.
:::

- **BSI** (the British Standards Institution) is the UK's national standards body. Its standards begin **BS**.
- **ISO** (the International Organization for Standardization) publishes international standards.
- A number such as **BS EN ISO** means an international standard that has also been adopted in Europe (**EN**) and published by BSI in the UK.

The best-known quality standard is **ISO 9001**. It sets requirements for a **quality management system**: how the firm plans its work, controls its documents and suppliers, measures results and corrects problems. An outside body can audit a firm and certify it. Note what this does and does not mean: it certifies the **system**, a piece of quality assurance, not that each product is perfect. A product mark such as the BSI **Kitemark** is different: it shows that a product has been independently tested against a particular standard and that production is checked.

Standards also cover drawings and tolerances (as in [Engineering drawings and tolerances](#eng.drawings)), screw threads, materials grades and test methods. Using a standard size saves money: a standard drill, bearing or fastener is cheap and always available.

## Measuring and inspecting

A tolerance of ±0.02 mm is meaningless without a tool that can tell 19.98 mm from 20.02 mm. Choose the instrument to suit the tolerance.

:::def Resolution
The smallest change in a quantity that an instrument can show.
:::

| Instrument | Typical resolution | Used for |
|---|---|---|
| Steel rule | 0.5 mm or 1 mm | rough lengths, marking out |
| Vernier or digital caliper | 0.02 mm or 0.01 mm | outside, inside and depth sizes |
| Micrometer | 0.01 mm (0.001 mm digital) | diameters and thicknesses with tight tolerances |
| Dial test indicator | 0.01 mm or finer | run-out, flatness, comparing with a master |
| Plug, ring or gap gauge | pass or fail | fast checks on the shop floor |
| Coordinate measuring machine (CMM) | a few micrometres | shapes and positions of features in 3D |

In this table, **run-out** is the wobble of a surface as the part turns, and a **master** is a reference piece of known size.

A common rule of thumb is that the instrument's resolution should be about **one tenth of the tolerance band** or finer. Resolution is not accuracy: an instrument can show many digits and still be wrong. So instruments are **calibrated**: compared at intervals with a more accurate standard, whose own calibration can be traced back to national standards.

### Reading a vernier caliper and a micrometer

A **vernier caliper** has a main scale in millimetres and a short sliding scale. On a 0.02 mm caliper, read the millimetres before the vernier's zero, then find the vernier line that lines up exactly with a main-scale line: each vernier line is worth 0.02 mm.

A **micrometer** has a spindle moved by a fine screw. One turn moves it 0.50 mm, and the rotating **thimble** is divided into 50 parts, so each part is 0.01 mm. The fixed **sleeve** shows whole and half millimetres.

:::eg (a) A 0.02 mm vernier shows 34 mm on the main scale and the 17th vernier line lines up. (b) A micrometer's sleeve shows 12.5 mm and the thimble reads 23. When closed with nothing in it, this micrometer reads +0.02 mm. State each reading, correcting the micrometer for its zero error.
(a) \(34 + 17 \times 0.02 = 34.34\,\mathrm{mm}\) [B1]

(b) Reading: \(12.5 + 23 \times 0.01 = 12.73\,\mathrm{mm}\) [M1]

It reads 0.02 mm too high, so subtract: \(12.73 - 0.02 = 12.71\,\mathrm{mm}\) [A1]

**Check.** The half millimetre matters. Missing it gives 12.23 mm, a slip of 0.50 mm that no tolerance would forgive.
:::

### Go and no-go gauges

To check thousands of holes, you do not want to read a scale each time. A **gauge** gives a yes or no answer in seconds.

:::def Go/no-go gauge
A gauge with two ends or faces made to the limits of size. The GO side must pass the part and the NO-GO side must not; a part that satisfies both is within limits.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 150" role="img" aria-label="A double-ended plug gauge. Left end, the GO plug, is long and has diameter 10.000 millimetres, the smallest allowed hole. Right end, the NO-GO plug, is short and has diameter 10.022 millimetres, the largest allowed hole."><rect class="f1 s-ink sw1" x="40" y="50" width="92" height="34"/><rect class="fm2 s-ink sw1" x="132" y="56" width="30" height="22"/><rect class="fm s-ink sw1" x="162" y="48" width="70" height="38"/><rect class="fm2 s-ink sw1" x="232" y="56" width="30" height="22"/><rect class="f3 s-ink sw1" x="262" y="49.5" width="38" height="35"/><text class="tl" x="197" y="72" text-anchor="middle">handle</text><text class="tl" x="86" y="34" text-anchor="middle">GO (long)</text><text class="tl" x="281" y="34" text-anchor="middle">NO-GO (short)</text><text class="tl" x="86" y="108" text-anchor="middle">10.000 mm</text><text class="tl" x="281" y="108" text-anchor="middle">10.022 mm</text><text class="ts" x="170" y="138" text-anchor="middle">the two ends test the two limits</text></svg><figcaption>A double-ended plug gauge for a hole of 10.000 to 10.022 mm. The GO end must enter the hole; the NO-GO end must not.</figcaption></figure>
:::

For a **hole**, the GO plug is made to the smallest allowed size and the NO-GO plug to the largest. For a **shaft**, a gap gauge does the same job: GO is the largest shaft size, NO-GO the smallest. The gauge does not tell you the size, so it cannot warn you that a machine is drifting. Use gauges to sort, and measurements to control.

### Testing during production

Inspection happens at several points.

- **Goods-in:** check materials and bought parts before they cost you machine time.
- **First-article inspection:** measure the first part fully before making the rest.
- **In-process:** check parts as they are made, so a fault is caught at once.
- **Final:** check the finished product and test that it works.

Some tests break the part and some do not. **Destructive testing** (a tensile test on a weld sample, pulling a joint apart) shows the true strength but can only be done on samples. **Non-destructive testing** (NDT) looks for faults and leaves the part usable.

| NDT method | Finds | Limit |
|---|---|---|
| Visual | surface damage, poor joints | only what the eye can see |
| Dye penetrant | surface cracks | surface-breaking flaws only |
| Magnetic particle | surface and near-surface cracks | magnetic materials only |
| Ultrasonic | internal flaws, thickness | needs a skilled operator and a smooth surface |
| Radiography (X-ray) | internal voids and inclusions | radiation safety; thin tight cracks can be missed |

For circuit boards, **automated optical inspection** (a camera) checks placement and solder, and **in-circuit testing** probes points on the board to check component values and connections.

### Sampling instead of checking everything

Testing every part is called 100% inspection. It is slow, costly, impossible for destructive tests, and tired people still miss faults. **Acceptance sampling** tests a sample and accepts or rejects the whole batch.

To find the chance that a batch passes, use the binomial distribution from [Discrete random variables](#math.s1.drv). \(\mathrm{B}(n, p)\) counts the faulty parts in \(n\) independent picks, each faulty with probability \(p\). "No more than 1 faulty" then means \(P(X \le 1) = P(\text{none}) + P(\text{exactly one})\).

:::eg A buyer takes 20 parts at random from a large batch and accepts the batch if no more than 1 is faulty. Find the probability of accepting a batch in which (a) 2% are faulty, (b) 10% are faulty.
The number of faults \(X\) in the sample is binomial, \(X \sim \mathrm{B}(20, p)\). [B1]

(a) \[P(X \le 1) = 0.98^{20} + 20 \times 0.02 \times 0.98^{19} = 0.940\] [M1] [A1]

(b) \[P(X \le 1) = 0.9^{20} + 20 \times 0.1 \times 0.9^{19} = 0.392\] [A1]

**Decision.** The plan passes most good batches and fails most bad ones, but still accepts 39% of batches with 10% faults. A buyer who cannot live with that needs a larger sample or a stricter rule.

**Check.** A perfect plan would accept 2% batches always and 10% batches never. No sample can do that.
:::

### Testing products in use

Inspection asks whether a part was made right. A maker must also find out whether the whole product works in real life, for a long time. Take a laptop.

- **Consumer trials:** real users are given prototypes and use them as they normally would. They show how people really handle the product, and faults that no test plan foresaw. They cannot cover a long life quickly, a few users may not be typical, and their opinions can differ from what they do.
- **Virtual testing:** a computer model **simulates** (imitates) loads, heat, airflow or a drop, before anything is built. It is quick and cheap to change and shows where stress or temperature is high. It is only as good as its model and data, so it must be checked against real tests.
- **Durability testing:** a rig repeats one action over and over, such as opening and closing the laptop's hinge thousands of times. It squeezes years of use into days and shows what wears out. It tests only the actions chosen, and speeding it up can change how parts heat or wear.

These sit beside destructive and non-destructive testing: together they show how strong a part is, what will wear out and what users will do.

### Engineering a lifespan

A product's life does not end at the shop. An engineer who plans its **lifespan** also plans for:

- **Product support:** instructions, software updates, repair help and a way for users to report faults.
- **Spare parts:** parts that wear out, such as a battery, must be available and able to be fitted. UK rules made in 2021 require this for some appliances, as in [Safety, risk, reliability and ethics](#eng.safety).
- **End of life:** how the product will be taken back, taken apart, reused or recycled. Screws instead of glue make this possible.

Deciding these at the design stage costs far less than adding them later.

## Variation: two kinds of cause

Measure 100 shafts from one lathe and you get 100 slightly different diameters. That variation comes from two sources, and the difference between them is the most useful idea in this chapter.

:::def Common cause variation
The many small, random influences that are always present in a process, such as tiny vibrations, small changes in material and the play in a bearing. Together they give a stable, predictable spread.
:::

:::def Special cause variation
A change from an identifiable source that is not part of the normal process, such as a worn or broken tool, a new batch of material, a loose clamp or an untrained operator. It moves the mean or widens the spread.
:::

A process with only common causes is **in statistical control**: its pattern tomorrow will look like its pattern today. To reduce common cause variation you must change the system, for example with a stiffer machine. A special cause must be found and removed. Adjusting a stable process because one part is a little large is a mistake: it adds variation.

:::analogy
Your journey to school takes about 20 minutes, a few minutes more or less with lights and traffic: common causes. A 50-minute journey means something special happened, such as a road closure. You do not change your route because of one red light.
:::

## The normal model of a process

When many small causes add up, the sizes usually follow a **normal distribution** closely, with a mean \(\mu\) and standard deviation \(\sigma\). (Always check: plot a histogram first.) The drawing gives the **specification limits**: the lower limit LSL and the upper limit USL.

:::def Specification limits
The smallest and largest values of a dimension or property that the design allows. They come from the designer and say nothing about what the machine can actually do.
:::

The fraction rejected is the area of the normal curve outside these limits.

:::key Fraction out of tolerance
\[z_U = \frac{USL - \mu}{\sigma} \qquad z_L = \frac{\mu - LSL}{\sigma}\]
Fraction above USL \(= 1 - \Phi(z_U)\) and fraction below LSL \(= 1 - \Phi(z_L)\), where \(\Phi\) is the standard normal cumulative function. Add them.
:::

:::eg A lathe turns shafts with \(\mu = 25.006\) mm and \(\sigma = 0.007\) mm. The drawing says \(25.000 \pm 0.020\) mm. (a) Find the fraction of shafts rejected. (b) How many of 500 shafts would you expect to reject? (c) The operator moves the tool so that \(\mu = 25.000\) mm. Find the new fraction.
The limits are \(LSL = 24.980\) and \(USL = 25.020\) mm.

(a) \(z_U = \dfrac{25.020 - 25.006}{0.007} = 2.00\) and \(z_L = \dfrac{25.006 - 24.980}{0.007} = 3.71\) [M1]

Above: \(1 - \Phi(2.00) = 0.0228\). Below: \(1 - \Phi(3.71) = 0.0001\). Total \(0.0229\), or 2.29%. [M1] [A1]

(b) \(500 \times 0.02285 = 11.4\), so about 11 shafts. [A1]

(c) Now \(z_U = z_L = \dfrac{0.020}{0.007} = 2.857\), and each tail is 0.00214, so 0.43% are rejected. [M1] [A1]

**Check.** Centring cuts rejects by more than five times with no new machine. The fraction can never reach zero, because a normal curve has tails that stretch without end.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 318" role="img" aria-label="Two normal curves of shaft diameter drawn between the specification limits, lower limit 24.980 mm and upper limit 25.020 mm, standard deviation 0.007 mm. Top: centred on 25.000 mm, 0.43 per cent outside. Bottom: centred on 25.006 mm, 2.29 per cent outside, almost all above the upper limit."><path class="fr" d="M32 138L32 138L36.6 138L41.2 138L45.8 137.9L50.4 137.9L55 137.8L59.6 137.7L64.2 137.6L68.8 137.3L73.4 137L78 136.4L78 138Z"/><path class="fr" d="M262 138L262 136.4L266.6 137L271.2 137.3L275.8 137.6L280.4 137.7L285 137.8L289.6 137.9L294.2 137.9L298.8 138L303.4 138L308 138L308 138Z"/><path class="c1 sw2" d="M32 138L36.6 138L41.2 138L45.8 137.9L50.4 137.9L55 137.8L59.6 137.7L64.2 137.6L68.8 137.3L73.4 137L78 136.4L82.6 135.7L87.2 134.6L91.8 133.2L96.4 131.2L101 128.7L105.6 125.5L110.2 121.6L114.8 116.8L119.4 111.2L124 104.8L128.6 97.7L133.2 90.1L137.8 82.2L142.4 74.3L147 66.7L151.6 59.9L156.2 54.1L160.8 49.7L165.4 46.9L170 46L174.6 46.9L179.2 49.7L183.8 54.1L188.4 59.9L193 66.7L197.6 74.3L202.2 82.2L206.8 90.1L211.4 97.7L216 104.8L220.6 111.2L225.2 116.8L229.8 121.6L234.4 125.5L239 128.7L243.6 131.2L248.2 133.2L252.8 134.6L257.4 135.7L262 136.4L266.6 137L271.2 137.3L275.8 137.6L280.4 137.7L285 137.8L289.6 137.9L294.2 137.9L298.8 138L303.4 138L308 138"/><path class="ax" d="M28 138L312 138"/><path class="ln-m thin dash" d="M78 64L78 138"/><text class="tl" x="78" y="59" text-anchor="middle">LSL</text><path class="ln-m thin dash" d="M262 64L262 138"/><text class="tl" x="262" y="59" text-anchor="middle">USL</text><text class="tl tb" x="170" y="32" text-anchor="middle">Centred: mean 25.000 mm</text><text class="tl" x="334" y="102" text-anchor="end">0.43%</text><text class="tl" x="334" y="116" text-anchor="end">rejected</text><path class="fr" d="M32 278L32 278L36.6 278L41.2 278L45.8 278L50.4 278L55 278L59.6 278L64.2 278L68.8 278L73.4 277.9L78 277.9L78 278Z"/><path class="fr" d="M262 278L262 265.5L266.6 268.7L271.2 271.2L275.8 273.2L280.4 274.6L285 275.7L289.6 276.4L294.2 277L298.8 277.3L303.4 277.6L308 277.7L308 278Z"/><path class="c1 sw2" d="M32 278L36.6 278L41.2 278L45.8 278L50.4 278L55 278L59.6 278L64.2 278L68.8 278L73.4 277.9L78 277.9L82.6 277.8L87.2 277.7L91.8 277.6L96.4 277.3L101 277L105.6 276.4L110.2 275.7L114.8 274.6L119.4 273.2L124 271.2L128.6 268.7L133.2 265.5L137.8 261.6L142.4 256.8L147 251.2L151.6 244.8L156.2 237.7L160.8 230.1L165.4 222.2L170 214.3L174.6 206.7L179.2 199.9L183.8 194.1L188.4 189.7L193 186.9L197.6 186L202.2 186.9L206.8 189.7L211.4 194.1L216 199.9L220.6 206.7L225.2 214.3L229.8 222.2L234.4 230.1L239 237.7L243.6 244.8L248.2 251.2L252.8 256.8L257.4 261.6L262 265.5L266.6 268.7L271.2 271.2L275.8 273.2L280.4 274.6L285 275.7L289.6 276.4L294.2 277L298.8 277.3L303.4 277.6L308 277.7"/><path class="ax" d="M28 278L312 278"/><path class="ln-m thin dash" d="M78 204L78 278"/><text class="tl" x="78" y="199" text-anchor="middle">LSL</text><path class="ln-m thin dash" d="M262 204L262 278"/><text class="tl" x="262" y="199" text-anchor="middle">USL</text><text class="tl tb" x="170" y="172" text-anchor="middle">Shifted: mean 25.006 mm</text><text class="tl" x="334" y="242" text-anchor="end">2.29%</text><text class="tl" x="334" y="256" text-anchor="end">rejected</text><text class="ts" x="78" y="294" text-anchor="middle">24.980</text><text class="ts" x="170" y="294" text-anchor="middle">25.000</text><text class="ts" x="262" y="294" text-anchor="middle">25.020</text><text class="ts" x="170" y="312" text-anchor="middle">diameter / mm</text></svg><figcaption>The same process spread, centred and shifted. Shifting the mean by 0.006 mm toward the upper limit multiplies the rejects by more than five.</figcaption></figure>
:::

Try the idea with another part. A resistor process gives a mean of 101 Ω with standard deviation 2 Ω, and the limits are 95 Ω and 105 Ω. The widget below shades the area between the limits. Read the fraction that passes, then move the mean to 100 Ω and watch it rise.

:::html
<div class="widget" data-w="normal" data-mu="101" data-sigma="2" data-a="95" data-b="105" data-mode="between"></div>
:::

At 101 Ω about 97.6% lie between the limits, so 2.4% are rejected, mostly above 105 Ω. Centred on 100 Ω the limits are 2.5 standard deviations away on each side, and the rejects fall to 1.2%.

### Independent faults and whole batches

A part can fail for more than one reason. If two faults happen **independently**, multiply probabilities, as in [Probability](#math.s1.prob).

:::eg The shafts above (mean 25.006 mm) also have scratches with probability 0.015, independently of diameter. (a) Find the probability that a shaft has both faults. (b) Find the probability that it has at least one. (c) How many of 800 shafts would you expect to reject?
Let \(p = 0.02285\) (diameter) and \(q = 0.015\) (scratch).

(a) \(P(\text{both}) = p \times q = 0.000343\) [M1] [A1]

(b) \(P(\text{at least one}) = 1 - (1 - p)(1 - q) = 0.0375\) [M1] [A1]

(c) \(800 \times 0.0375 = 30.0\), about 30 shafts. [A1]

**Check.** \(p + q = 0.0379\) is a little more than 0.0375, because adding counts the shafts with both faults twice.
:::

A batch of 10 of these shafts is free of diameter faults only if every one passes: \((1 - 0.02285)^{10} = 0.794\). So even a process that passes nearly 98% of parts gives about one box in five with a bad shaft in it.

:::warn "Zero defects" is a target, not a fact
A normal model has tails, so it never predicts exactly zero rejects. "Zero defects" is useful as an aim that pushes a firm to prevent faults. It is not a claim that a real process can promise. A careful engineer quotes a defect rate and says how it was found.
:::

## Capability: can the process do the job?

Two numbers compare what the designer asks for with what the process does. The **natural spread** of a normal process is taken as \(6\sigma\), from \(\mu - 3\sigma\) to \(\mu + 3\sigma\), which holds 99.73% of the parts.

:::def Process capability index, \(C_p\)
The width of the specification divided by the natural spread of the process, \(6\sigma\). It measures whether the spread **could** fit, if the process were centred.
:::

:::formula Process capability
\[C_p = \frac{USL - LSL}{6\sigma} \qquad C_{pk} = \min\left(\frac{USL - \mu}{3\sigma},\ \frac{\mu - LSL}{3\sigma}\right)\]
\(C_{pk}\) uses the **nearer** limit, so it also measures centring. \(C_{pk} \le C_p\), with equality only when the mean is exactly midway.
:::

The reason for the 3 is that \(C_{pk}\) is the number of standard deviations to the nearer limit divided by 3: \(C_{pk} = z_{\min}/3\). So a value of 1 means the nearer limit is 3σ from the mean.

| \(C_{pk}\) | \(z\) to nearer limit | Rejects at that limit, per million |
|---|---|---|
| 0.67 | 2.01 | about 22 000 |
| 1.00 | 3.00 | about 1350 |
| 1.33 | 3.99 | about 33 |
| 1.67 | 5.01 | about 0.3 |

A common target is \(C_{pk} \ge 1.33\), and higher for safety-critical features. Below 1 the process produces many rejects. These indices only mean something when the process is **in control** and roughly normal: they describe a stable process, so check the control chart first. Estimate \(\sigma\) from plenty of parts.

:::eg For the shaft above (\(\sigma = 0.007\) mm, limits 24.980 to 25.020 mm), (a) find \(C_p\) and \(C_{pk}\) with \(\mu = 25.006\) mm, (b) judge the process, (c) find the largest \(\sigma\) that would give \(C_{pk} = 1.33\) when centred.
(a) \(C_p = \dfrac{0.040}{6 \times 0.007} = 0.952\) [M1] [A1]

\[C_{pk} = \min\left(\frac{0.014}{0.021},\ \frac{0.026}{0.021}\right) = 0.667\] [M1] [A1]

(b) Not capable. Even centred, \(C_p = 0.95\) is below 1, so the spread itself is too wide. [B1]

(c) Centred, \(C_{pk} = C_p\), so \(\sigma = \dfrac{0.040}{6 \times 1.33} = 0.00501\,\mathrm{mm}\) [M1] [A1]

**Decision.** Re-centre now, which costs nothing, then reduce \(\sigma\) from 0.007 to 0.005 mm: a better machine, a stiffer set-up or a finishing operation.

**Check.** \(C_{pk} < C_p\) as it must be.
:::

:::eg A second machine has \(\sigma = 0.0040\) mm but its mean has drifted to 25.016 mm. A colleague says it must be excellent because its \(C_p\) is so high. Is the colleague right?
\(C_p = \dfrac{0.040}{6 \times 0.0040} = 1.67\) [B1]

\[C_{pk} = \frac{25.020 - 25.016}{3 \times 0.0040} = 0.333\] [M1] [A1]

Wrong. The upper limit is only one standard deviation above the mean, so about 16% of shafts are oversize. [A1]

**Decision.** Re-centre the tool: with the mean at 25.000 mm the same machine has \(C_{pk} = 1.67\).

**Check.** \(1 - \Phi(1.00) = 0.159\), which matches "about 16%".
:::

:::warn High \(C_p\) with bad centring
\(C_p\) ignores where the mean is. A process can have \(C_p = 2\) and still make nothing but scrap. Always quote \(C_{pk}\) as well.
:::

## Control charts

A capability study is a photograph. A **control chart** is a film: it shows whether the process is changing, so you can act **before** it makes bad parts.

In May 1924 Walter Shewhart, an engineer at Western Electric, proposed the control chart in a short memo to his manager. The idea is unchanged: take a small sample at regular intervals, plot its mean, and compare it with limits worked out from the process's own behaviour.

:::def Control chart
A time-ordered plot of a sample statistic, such as the mean, with a centre line and control limits calculated from the process itself, used to tell special causes from common causes.
:::

### Why \(\sigma / \sqrt n\)

A mean of \(n\) parts varies less than a single part, because high and low values partly cancel.

:::proof Why the mean of \(n\) parts has standard deviation \(\sigma/\sqrt n\)
Take \(n\) independent measurements \(X_1, \ldots, X_n\), each with variance \(\sigma^2\).

Variances of independent variables add, so \(\mathrm{Var}(X_1 + \cdots + X_n) = n\sigma^2\).

The mean is \(\bar X = \dfrac{X_1 + \cdots + X_n}{n}\).

Dividing a variable by \(n\) divides its variance by \(n^2\), so \(\mathrm{Var}(\bar X) = \dfrac{n\sigma^2}{n^2} = \dfrac{\sigma^2}{n}\).

Taking the square root, the standard deviation of \(\bar X\) is \(\dfrac{\sigma}{\sqrt n}\).
:::

:::formula Control limits for the mean
\[UCL = \mu + 3\frac{\sigma}{\sqrt n} \qquad CL = \mu \qquad LCL = \mu - 3\frac{\sigma}{\sqrt n}\]
\(\mu\) and \(\sigma\) describe single parts while the process was stable, and \(n\) is the sample size.
:::

A stable process puts a mean outside these limits only about once in 370 samples (\(P = 0.0027\)). So such a point is strong evidence of a special cause. Points can also warn you **inside** the limits.

:::key Signals on a control chart
Act when you see:

- a point outside a control limit;
- a **run** of seven points on the same side of the centre line (some firms use eight);
- a steady **trend** of seven points rising or falling.

Each is very unlikely by chance, so look for a special cause.
:::

A run works like tossing a coin. Each stable sample mean is above the centre line with probability \(\tfrac12\), so seven particular points in a row on one side has probability \(2 \times \left(\tfrac12\right)^7 = \tfrac{1}{64}\). Adding more rules catches problems sooner but also raises more false alarms.

:::eg The shaft process is set with \(\mu = 25.000\) mm and \(\sigma = 0.007\) mm. Samples of \(n = 4\) shafts are taken every half hour. (a) Find the control limits. (b) Read the chart of the 15 sample means below.

| Sample | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Mean / mm | 25.0025 | 24.9970 | 25.0010 | 24.9955 | 25.0120 |

| Sample | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| Mean / mm | 24.9985 | 25.0020 | 24.9980 | 25.0015 | 25.0030 |

| Sample | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|
| Mean / mm | 25.0025 | 25.0050 | 25.0045 | 25.0070 | 25.0085 |

(a) \(\dfrac{\sigma}{\sqrt n} = \dfrac{0.007}{2} = 0.0035\) mm, so \(3\sigma/\sqrt n = 0.0105\) mm. [M1]

\(UCL = 25.0105\) mm and \(LCL = 24.9895\) mm. [A1]

(b) Sample 5 (25.012 mm) is above the UCL: look for a one-off special cause, such as a chip of swarf under the part. [B1]

Samples 9 to 15 are seven points above the centre line, climbing: the mean has moved, perhaps because the tool is wearing. Adjust now, while single parts are still mostly within limits. [B1]

**Check.** Every sample mean is inside the specification (24.980 to 25.020 mm), yet the chart shows trouble. That is its purpose.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="Control chart of 15 sample means of shaft diameter. Centre line 25.000 mm, upper control limit 25.0105 mm, lower control limit 24.9895 mm. Sample 5, at 25.012 mm, is above the upper limit. Samples 9 to 15 all lie above the centre line and climb towards the upper limit."><path class="ln-m dash" d="M52 50.8L310 50.8"/><text class="tl" x="318" y="54.8">UCL</text><path class="ax" d="M52 118L310 118"/><text class="tl" x="318" y="122">CL</text><path class="ln-m dash" d="M52 185.2L310 185.2"/><text class="tl" x="318" y="189.2">LCL</text><path class="c1" d="M63 102L80 137.2L97 111.6L114 146.8L131 41.2L148 127.6L165 105.2L182 130.8L199 108.4L216 98.8L233 102L250 86L267 89.2L284 73.2L301 63.6"/><circle class="fi" cx="63" cy="102" r="3"/><circle class="fi" cx="80" cy="137.2" r="3"/><circle class="fi" cx="97" cy="111.6" r="3"/><circle class="fi" cx="114" cy="146.8" r="3"/><path class="c3 sw2" d="M126 36.2l10 10M136 36.2l-10 10"/><circle class="fi" cx="148" cy="127.6" r="3"/><circle class="fi" cx="165" cy="105.2" r="3"/><circle class="fi" cx="182" cy="130.8" r="3"/><circle class="fi" cx="199" cy="108.4" r="3"/><circle class="fi" cx="216" cy="98.8" r="3"/><circle class="fi" cx="233" cy="102" r="3"/><circle class="fi" cx="250" cy="86" r="3"/><circle class="fi" cx="267" cy="89.2" r="3"/><circle class="fi" cx="284" cy="73.2" r="3"/><circle class="fi" cx="301" cy="63.6" r="3"/><text class="ts" x="46" y="54.8" text-anchor="end">25.0105</text><text class="ts" x="46" y="122" text-anchor="end">25.000</text><text class="ts" x="46" y="189.2" text-anchor="end">24.9895</text><text class="tl" x="143" y="35.2">outside</text><path class="ln thin" d="M199 138L301 138"/><path class="ln thin" d="M199 133L199 138"/><path class="ln thin" d="M301 133L301 138"/><text class="tl" x="250" y="154" text-anchor="middle">run of 7</text><text class="ts" x="63" y="206" text-anchor="middle">1</text><text class="ts" x="131" y="206" text-anchor="middle">5</text><text class="ts" x="216" y="206" text-anchor="middle">10</text><text class="ts" x="301" y="206" text-anchor="middle">15</text><text class="ts" x="180" y="226" text-anchor="middle">sample number</text><text class="tl" x="4" y="20">mean diameter / mm</text></svg><figcaption>The 15 sample means of the table. Sample 5 is outside a control limit. Samples 9 to 15 are a run of seven above the centre line.</figcaption></figure>
:::

### Control limits are not specification limits

This is the most common confusion in the topic.

:::cols
:::col Specification limits
Set by the **designer** from what the part must do. Apply to **single parts**. Move only if the design changes. Answer "is this part acceptable?"
:::
:::col Control limits
Calculated from the **process**, \(\mu \pm 3\sigma/\sqrt n\). Apply to **sample means**. Change if the process changes. Answer "has the process changed?"
:::
:::

Never draw specification limits on a chart of means: a mean can sit comfortably inside them while single parts fall outside.

### How quickly does a chart see a change?

:::eg The shaft mean shifts from 25.000 mm to 25.0055 mm (σ unchanged, samples of 4). (a) Find the probability that the next sample mean is above the UCL of 25.0105 mm. (b) How many samples, on average, until the chart signals by this rule?
(a) The sample mean now has mean 25.0055 and standard deviation 0.0035. \(z = \dfrac{25.0105 - 25.0055}{0.0035} = 1.43\) [M1]

\(P = 1 - \Phi(1.43) = 0.0766\) [A1]

(b) With probability \(p\) each time, the number of samples up to the first signal follows the geometric distribution of [Discrete random variables](#math.s1.drv), which has mean \(1/p\). So the average wait is \(\dfrac{1}{p} = \dfrac{1}{0.0766} \approx 13\) samples. [A1]

**Decision.** At one sample every half hour that is about six and a half hours. The run rule will usually signal much sooner, and a larger \(n\) narrows the limits and speeds detection too.

**Check.** With no shift, the chance of a point above the UCL is only 0.00135, so the shift has raised it over fifty times.
:::

Now run a machine yourself. In the widget, press **Make a sample** several times. Then tick **Tool wear** and keep sampling: watch for the first signal, and note the percentage of parts out of tolerance at that moment. Press **Adjust the machine** to re-centre it, and try **Jump the machine** to compare a sudden fault with a slow one.

:::html
<div class="widget" data-w="eng-spc" data-mean="25.000" data-sigma="0.007" data-lsl="24.980" data-usl="25.020" data-n="4"></div>
:::

You should have seen the chart signal a slow drift, sometimes as a run of points on one side and sometimes as a point beyond a limit, usually while only a few parts in a hundred are out of tolerance. If you keep running after the signal, the rejects climb quickly. The **Cpk** readout falls with them, although **Cp** does not change: the spread is the same, only the centre has moved.

## Ways of organising production

The same bracket can be made in very different ways, depending on how many are wanted and how much they vary.

:::def One-off (job) production
A single item, or a few, made to order, usually by skilled people with general-purpose machines.
:::

:::def Batch production
A set quantity of one item is made, then the equipment is reset to make a different batch.
:::

:::def Mass production
Very large numbers of a standard product are made continuously on a line, with specialised equipment and each step done once per unit.
:::

:::def Cellular production
The factory is divided into cells, each a small group of different machines and people that completes a family of similar parts from start to finish.
:::

| Type | Volume | Variety | Equipment | Unit cost | Example |
|---|---|---|---|---|---|
| One-off | 1 to a few | very high | general | high | a test rig, a custom bridge part |
| Batch | tens to thousands | medium | flexible, with set-ups | medium | bicycle frames in several sizes |
| Mass or continuous | very large | very low | dedicated | low | screws, drinks cans |
| Cellular | medium | families of parts | grouped machines | medium to low | a range of gearbox shafts |

In a traditional **process layout**, all lathes stand together and all drills together, and parts travel between departments in batches. Much of their time is spent waiting. In a **product layout** (a line), machines stand in the order of the operations. A **cell** is a compromise: a small line for a family of parts, often laid out in a U shape so that one person can reach several machines. Cells cut travel, waiting and work in progress (half-finished parts waiting between operations), and the team in a cell can see its own faults quickly.

### Automated and digital production

:::def Fully automated manufacture
Production in which computer-controlled machines make, move and check the parts, with people mainly setting up, watching and maintaining them.
:::

A car body line where robots weld the panels is a familiar example. Automation **pays** when volumes are large and steady and the design will last, so that a high set-up cost is shared over many parts, or when the work is dangerous, dirty or needs the same accuracy every time. It **needs** parts designed to be picked up and located easily, reliable machines, sensors to check the work, skilled technicians to program and repair them, and steady demand. A short run or a design that keeps changing rarely repays it.

Digital systems change the whole of production, not only the machines.

- **Customised manufacture:** because computer-controlled tools work from a file, each item can be different without new tooling. A hearing aid shell, for example, can be 3D printed to the shape of one wearer's ear.
- **Stock control:** each part, box or bin carries a **bar code** (printed lines read by a scanner) or an **RFID** tag (radio-frequency identification: a tiny chip read by radio, with no need to see it). Every scan records stock coming in or going out. When stock falls to the **reorder level**, the system places an order by itself.
- **Purchasing and logistics:** orders go to suppliers electronically, and the system tracks deliveries and plans loads and routes.
- **Automated handling:** conveyors carry parts between machines, robot arms load and unload them, and automated guided vehicles (driverless trolleys) move pallets around the factory.

A reorder level is usually the stock used while waiting for delivery, plus a safety stock. A line that uses 40 bearings a day, with delivery in 5 days and 100 kept in reserve, reorders when \(40 \times 5 + 100 = 300\) remain.

### Lean and just-in-time

**Lean production** began in the Toyota Production System. Its aim is to give the customer what they want with the least waste.

:::def Lean production
An approach that systematically removes every activity that uses resources without adding value for the customer.
:::

Taiichi Ohno of Toyota described seven wastes. A workshop example of each:

| Waste | Example |
|---|---|
| Overproduction | making 500 brackets when 100 are needed this week |
| Waiting | a finished batch sitting until the drill is free |
| Transport | carrying parts to the far end of the building and back |
| Over-processing | polishing a face that nobody sees or touches |
| Inventory | boxes of stock bought months early |
| Motion | walking to the tool cupboard for every part |
| Defects | parts that must be scrapped or reworked |

Lean firms also practise **continuous improvement** (kaizen): many small changes, suggested by the people doing the work.

:::def Just-in-time (JIT)
Materials and parts arrive, and products are made, only as they are needed, so that very little stock is held.
:::

A common signal is a **kanban** card or bin: when a bin of parts is empty, it goes back as the order to make or deliver exactly one bin more. Production is **pulled** by demand instead of pushed by a forecast.

:::cols
:::col Benefits of JIT
Less money tied up in stock. Less floor space. Faults show up at once, because there is no heap of stock to hide them. Less waste when designs change.
:::
:::col Risks of JIT
One late or faulty delivery can stop the line. It depends on reliable suppliers, steady demand and quick set-ups. There is little buffer against fire, strikes, storms or a pandemic.
:::
:::

:::story One valve stops Toyota
On 1 February 1997 a fire destroyed much of a factory of Aisin Seiki, a supplier that made almost all of Toyota's brake proportioning valves. Toyota worked just-in-time and held very little stock, so most of its assembly plants soon had to stop. Suppliers and local firms then set up makeshift lines to make the valve, and production restarted within days. The lesson engineers draw is that JIT needs a plan for when the supply breaks: a second source, a small strategic stock, or partners who can step in.
:::

## Production rates

To plan a line you compare how fast the customer buys with how fast you can make.

:::def Takt time
The available production time divided by the number of units the customer wants in that time: the pace at which finished units must leave the line.
:::

:::def Cycle time
The time an operation or a line actually takes to complete one unit.
:::

:::def Bottleneck
The operation with the longest cycle time. It limits the output of the whole line.
:::

:::formula Takt time and capacity
\[\text{takt time} = \frac{\text{available time}}{\text{demand}} \qquad \text{capacity} = \frac{\text{available time}}{\text{bottleneck cycle time}}\]
Demand is met only if the bottleneck's cycle time is no longer than the takt time.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 118" role="img" aria-label="A line of three machines. Sawing takes 40 seconds per part, milling 90 seconds, drilling 55 seconds. Milling is the bottleneck, so the line makes one part every 90 seconds."><rect class="fm s-ink sw1" x="22" y="28" width="72" height="46"/><text class="tl tb" x="58" y="47" text-anchor="middle">saw</text><text class="tl" x="58" y="65" text-anchor="middle">40 s</text><path class="ln" d="M98 51L130 51" marker-end="url(#ahs)"/><rect class="fm2 s-acc sw2" x="134" y="28" width="72" height="46"/><text class="tl tb" x="170" y="47" text-anchor="middle">mill</text><text class="tl" x="170" y="65" text-anchor="middle">90 s</text><path class="ln" d="M210 51L242 51" marker-end="url(#ahs)"/><rect class="fm s-ink sw1" x="246" y="28" width="72" height="46"/><text class="tl tb" x="282" y="47" text-anchor="middle">drill</text><text class="tl" x="282" y="65" text-anchor="middle">55 s</text><text class="tl" x="170" y="96" text-anchor="middle">bottleneck</text><path class="ln" d="M170 84L170 78" marker-end="url(#ahs)"/><text class="ts" x="170" y="112" text-anchor="middle">one finished part every 90 s</text></svg><figcaption>Three operations in a row. The slowest one, milling, sets the pace of the whole line.</figcaption></figure>
:::

:::eg A line saws (40 s), mills (90 s) and drills (55 s) each part, one at a time. A shift has 7.5 hours of working time. (a) Find the takt time for a demand of 240 parts a shift, and the line's capacity. (b) Demand rises to 400. What should you change?
The time available is \(7.5 \times 3600 = 27\,000\) s.

(a) Takt time \(= \dfrac{27\,000}{240} = 112.5\) s. [M1] [A1]

The bottleneck is milling at 90 s, so capacity \(= \dfrac{27\,000}{90} = 300\) parts. Demand of 240 is met. [M1] [A1]

(b) Takt time \(= 27\,000 / 400 = 67.5\) s, which milling (90 s) cannot meet. [A1]

**Decision.** Add a second milling machine: the pair then averages \(90/2 = 45\) s a part. Drilling (55 s) becomes the new bottleneck, and capacity is \(27\,000 / 55 = 490\) parts, which is enough. [B1]

**Check.** Speeding up the saw would have changed nothing. Time gained away from the bottleneck is not extra output.
:::

A machine's **utilisation** is its cycle time divided by the time between parts. In part (a), at the line's full rate of one part per 90 s, the drill is busy \(55/90 = 61\%\) of the time. Running non-bottleneck machines flat out only piles up half-finished stock, called **work in progress**.

## What each part costs

:::def Fixed cost
A cost that does not change with the number made, such as tooling, a mould, a set-up or the rent of a machine for the job.
:::

:::def Variable cost
A cost that is paid once for each unit, such as material, power and the labour time per part.
:::

If \(F\) is the fixed cost, \(V\) the variable cost per part and \(n\) the number made, the total cost is \(F + Vn\) and the **unit cost** is \(\dfrac{F}{n} + V\). As \(n\) grows, the fixed cost is shared over more parts, so the unit cost falls towards \(V\).

:::formula Unit cost and break-even with a selling price
\[C = \frac{F}{n} + V \qquad n_{BE} = \frac{F}{P - V}\]
\(P\) is the selling price of one unit. \(P - V\) is the **contribution**: what each sale puts towards the fixed cost. Below \(n_{BE}\) the product loses money.
:::

The break-even formula comes from setting revenue equal to cost: \(Pn = F + Vn\), so \(n(P - V) = F\). To compare two ways of making the same part, set their two total costs equal instead, as in [Manufacturing processes](#eng.manufacturing).

:::eg A club plans to sell a phone stand. Laser-cutting set-up and drawings cost £1200; each stand costs £3.50 in material and labour and sells for £8.00. (a) Find the break-even quantity. (b) Find the profit on 600 stands. (c) Compare the unit cost at 100 and at 1000.
(a) \(n_{BE} = \dfrac{1200}{8.00 - 3.50} = 266.7\), so 267 stands must be sold before there is a profit. [M1] [A1]

(b) Profit \(= 600 \times 4.50 - 1200 = £1500\). [M1] [A1]

(c) \(C(100) = 1200/100 + 3.50 = £15.50\), above the price: a loss. \(C(1000) = 1200/1000 + 3.50 = £4.70\). [A1]

**Check.** At 267 stands the revenue is \(267 \times 8 = £2136\) and the cost is \(1200 + 267 \times 3.50 = £2134.50\), just in profit.
:::

:::plot Cost and revenue for the phone stand. Below the crossing the club loses money; above it, it gains £4.50 for every extra stand.
--f "1200+3.5*x+0*sqrt(500-x)" --label "total cost" --f "8*x+0*sqrt(500-x)" --label "revenue" --x 0 575 --y 0 5200 --pt "266.7,2133,break-even@se" --xlabel "stands sold" --ylabel "£" --xstep 100 --ystep 1000 --legend tr
:::

A **jig** is a device that holds the work and guides the tool, as described in [Manufacturing processes](#eng.manufacturing). It is a fixed cost that buys a lower variable cost.

:::eg Drilling a bracket by marking out takes 6.0 min. A drilling jig costs £450 and cuts this to 1.5 min. Labour costs £24 an hour. How many brackets must be made for the jig to pay for itself, and is it worth it for a yearly order of 1000?
Time saved per bracket \(= 4.5\) min, worth \(\dfrac{4.5}{60} \times 24 = £1.80\). [M1] [A1]

Break-even \(n = \dfrac{450}{1.80} = 250\) brackets. [M1] [A1]

**Decision.** For 1000 brackets it saves \(1000 \times 1.80 - 450 = £1350\) in the first year. Make the jig. It also places holes more consistently, so there will be fewer rejects. [B1]

**Check.** At 250 brackets the saving \(250 \times 1.80 = £450\) equals the cost of the jig.
:::

:::board
OCR A Level Design Engineering (H404) prints no formula sheet for its written papers: a formula you need is usually printed in the question, but simple ones are not. Learn the unit cost and break-even sums.
:::

:::exam Answering quality and cost questions
- Write the limits, the mean and \(\sigma\) first, then \(z\) values. Show \(z\) to at least 3 significant figures.
- For control limits, divide \(\sigma\) by \(\sqrt n\) before multiplying by 3.
- For "judge the process", give \(C_{pk}\), compare it with 1.33, and say what to change: centre it, or reduce spread.
- For "suggest", give the decision **and** a reason that uses your numbers.
:::

:::eg Spot the error: a process has \(\mu = 40.0\) mm and \(\sigma = 0.6\) mm for single parts. Samples of 9 are charted. Find the control limits, and say whether a sample mean of 41.0 mm is a signal.
A student wrote this answer.

Line 1: control limits are \(\mu \pm 3\sigma\)

Line 2: \(UCL = 40 + 3 \times 0.6 = 41.8\) mm and \(LCL = 38.2\) mm

Line 3: 41.0 mm is inside the limits, so no signal

**Line 1 is wrong: a chart of means uses the standard deviation of the mean, \(\sigma/\sqrt n\), not \(\sigma\).** The method earns [M0] [A0], and line 3 draws a false conclusion from it.

Correct working: \(\dfrac{\sigma}{\sqrt n} = \dfrac{0.6}{3} = 0.2\) mm [M1]

\(UCL = 40.6\) mm and \(LCL = 39.4\) mm [A1]

41.0 mm is above the UCL, so it **is** a signal. [A1]

Check: 41.0 is \(\dfrac{41.0 - 40}{0.2} = 5\) standard deviations of the mean above the centre line.
:::

:::try Practice
Q: A hospital buys syringes. State one example each of quality control and quality assurance in the syringe factory.
A: QC: measuring the barrel diameter of samples from the line. QA: a written procedure for calibrating the measuring machine, and audits that it is followed.
Q: Bolts have lengths normally distributed with mean 60.10 mm and standard deviation 0.15 mm. The limits are 59.70 to 60.40 mm. Find the percentage rejected.
A: \(z_U = \dfrac{60.40 - 60.10}{0.15} = 2.0\) and \(z_L = \dfrac{60.10 - 59.70}{0.15} = 2.67\). Rejected \(= 0.0228 + 0.0038 = 0.0266\), so 2.66%.
Q: For the bolts above, find \(C_p\) and \(C_{pk}\).
A: \(C_p = \dfrac{0.70}{6 \times 0.15} = 0.778\). \(C_{pk} = \dfrac{60.40 - 60.10}{3 \times 0.15} = 0.667\).
Q: A process has mean 8.00 mm and standard deviation 0.04 mm. Find the control limits for samples of 5.
A: \(\dfrac{3 \times 0.04}{\sqrt5} = 0.0537\) mm, so the limits are 7.946 mm and 8.054 mm.
Q: A firm makes 12 different garden benches, about 200 of each every year. Name a suitable production method and give one reason.
A: Batch production, or a cell for the family of benches: the volume of any one design is too low for a dedicated line, and the designs share operations.
Q: A customer wants 180 lamps in a shift of 6 hours of working time. Find the takt time. The assembly step takes 135 s. Can one station meet demand?
A: Takt time \(= \dfrac{6 \times 3600}{180} = 120\) s. No: 135 s is longer than 120 s, so a second station or a faster method is needed.
Q: A mould costs £3000 and each moulded clip costs £0.08 to make. The clips sell at £0.20. Find the break-even quantity.
A: \(n = \dfrac{3000}{0.20 - 0.08} = 25\,000\) clips.
Q: A hole is specified as 16.000 to 16.018 mm. State the sizes of the GO and NO-GO ends of a plug gauge, and what each must do.
A: GO 16.000 mm, must enter the hole. NO-GO 16.018 mm, must not enter.
Q: A drill bit gradually becomes blunt and the holes slowly get smaller. Separately, holes vary slightly because of small vibrations. Which is a special cause and which a common cause?
A: The blunting tool is a special cause: it is identifiable and moves the mean. The vibration is a common cause, part of the stable spread.
Q: A moulding has a short-shot fault (the mould does not fill completely) with probability 0.02 and, independently, a colour fault with probability 0.01. How many of 3000 mouldings would you expect to have at least one fault?
A: \(1 - 0.98 \times 0.99 = 0.0298\), and \(3000 \times 0.0298 = 89.4\), about 89.
Q: A supplier says it is "ISO 9001 certified". What does this tell you, and what does it not?
A: An outside body has checked that its quality management system meets the standard. It does not prove that every part is within tolerance, so goods-in checks or capability data are still useful.
Q: A micrometer sleeve shows 8.0 mm with no extra half division, and the thimble reads 47. Its zero reads −0.01 mm. State the true size.
A: The reading is \(8.47\) mm. It reads 0.01 mm too low, so the size is \(8.48\) mm.
Q: Why might a firm choose ultrasonic testing rather than a tensile test for a welded pressure vessel?
A: The tensile test destroys the sample, so it cannot test the vessel that will be used. Ultrasound finds internal flaws and leaves the vessel usable.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ Explain the difference between quality control and quality assurance, and give one example of each for a firm that makes bicycle frames.
A: Quality control checks the product against requirements, such as measuring the alignment of a welded frame. [B1] (example included)
Quality assurance is the planned system that makes good products likely. [B1]
An example is a written welding procedure with trained, tested welders. [B1]
Q: [4 marks] ★ Rods have lengths with mean 12.03 mm and standard deviation 0.020 mm. The limits are 11.95 to 12.09 mm. Calculate the number of rejects expected in 10 000 rods.
A: \(z_U = \dfrac{12.09 - 12.03}{0.020} = 3.0\) and \(z_L = \dfrac{12.03 - 11.95}{0.020} = 4.0\) [M1]
Fraction \(= 0.00135 + 0.0000317 = 0.00138\) [M1] [A1]
\(10\,000 \times 0.00138 = 13.8\), about 14 rods. [A1]
Q: [6 marks] ★★ A packet-filling machine has mean 330 g and standard deviation 3.0 g. The packet must contain 322 g to 340 g. (a) Calculate \(C_p\) and \(C_{pk}\). (b) Judge the machine against a target of 1.33 and state the two changes that would help.
A: (a) \(C_p = \dfrac{340 - 322}{6 \times 3.0} = 1.00\) [M1] [A1]
\(C_{pk} = \dfrac{330 - 322}{3 \times 3.0} = 0.889\) [M1] [A1]
(b) Both are below 1.33, so it is not capable. [B1] Move the mean to 331 g, midway, and reduce the spread to about 2.26 g. [B1]
Q: [6 marks] ★★ A filling process has mean 48.0 ml and standard deviation 0.30 ml. Samples of 5 are charted. (a) Calculate the control limits. (b) A sample mean is 48.45 ml. State what it shows and what to do. (c) Give one other pattern that would signal a special cause.
A: (a) \(\dfrac{3 \times 0.30}{\sqrt 5} = 0.402\) ml [M1], so \(UCL = 48.40\) ml and \(LCL = 47.60\) ml [A1]
(b) It is above the UCL: the process has probably changed. [B1] Stop and look for a special cause, such as a blocked or worn valve, before making more. [B1]
(c) A run of seven points on one side of the centre line, [B1] or a trend of seven points in one direction. [B1]
Q: [6 marks] ★★ A line has four operations taking 25 s, 52 s, 48 s and 30 s. Demand is 480 units in a shift with 7.0 hours of working time. (a) Calculate the takt time. (b) Identify the bottleneck and state whether demand can be met. (c) Calculate the most units the line can make in a shift.
H: Turn the shift into seconds first.
H: Compare each cycle time with the takt time.
A: (a) \(\dfrac{7.0 \times 3600}{480} = 52.5\) s [M1] [A1]
(b) The 52 s operation is the bottleneck. [B1] It is just less than 52.5 s, so demand can be met, with almost no spare time. [B1]
(c) \(\dfrac{25\,200}{52} = 484.6\) [M1], so 484 units. [A1]
Q: [5 marks] ★★ A jig costs £240. It cuts the time to assemble a shelf from 5.0 min to 3.0 min. Labour costs £18 an hour. (a) Calculate the break-even number of shelves. (b) The firm will make 2000 shelves. Calculate its net saving.
A: (a) Saving per shelf \(= \dfrac{2.0}{60} \times 18 = £0.60\) [M1] [A1]
\(n = 240/0.60 = 400\) shelves [A1]
(b) \(2000 \times 0.60 - 240\) [M1] \(= £960\) [A1]
Q: [7 marks] ★★ A firm makes 150 000 door handles a year. By hand each costs £1.20. A fully automated cell costs £90 000 to set up, then £0.30 a handle. (a) Calculate the break-even number and say whether to automate. (b) State two things the automated cell needs. (c) The screws for the handles are fitted at 2000 a day, delivery takes 4 days and a safety stock of 1500 is kept. Calculate the reorder level and explain how an RFID or bar code system would use it.
A: (a) \(n = 90\,000 / (1.20 - 0.30)\) [M1] \(= 100\,000\) handles [A1]
150 000 is more than that, so automating saves in the first year. [B1]
(b) Any two: parts designed to be located and handled; reliable machines and sensors; skilled maintenance staff; steady demand. [B1] [B1]
(c) \(2000 \times 4 + 1500 = 9500\) screws [B1]
Each box is scanned as it is used, and at 9500 the system orders more automatically. [B1]
Q: [6 marks] ★★ A company designs a folding camping chair. (a) State what consumer trials, simulation and durability testing can each show. (b) State one limit of simulation. (c) State two things to plan for the chair's lifespan.
A: (a) Trials show how real users handle it. [B1] Simulation shows where stress is high before making one. [B1] Durability testing (folding it over and over) shows what wears out. [B1]
(b) It is only as good as its model and data, so must be checked by real tests. [B1]
(c) Any two: spare seats or joints; repair instructions or support; how it is taken apart and recycled. [B1] [B1]
Q: [8 marks] ★★★ Spindles are machined with mean 20.010 mm and standard deviation 0.006 mm. The limits are 19.985 to 20.025 mm. Each reject costs £2.00, and 10 000 spindles are made a month. (a) Calculate the fraction rejected. (b) The process is re-centred on 20.005 mm. Calculate the new fraction. (c) Find the money saved per month. (d) State \(C_{pk}\) after re-centring and judge it.
H: After re-centring, both limits are the same distance from the mean.
H: \(\Phi(3.333) = 0.999571\).
A: (a) \(z_U = \dfrac{20.025 - 20.010}{0.006} = 2.5\), \(z_L = 4.17\) [M1]
Fraction \(= 0.00621 + 0.0000155 = 0.00623\) [A1]
(b) \(z = \dfrac{0.020}{0.006} = 3.33\) on both sides [M1], fraction \(= 2 \times 0.000429 = 0.00086\) [A1]
(c) Rejects fall from 62.3 to 8.6 a month [M1], saving about £107 a month [A1]
(d) \(C_{pk} = \dfrac{0.020}{3 \times 0.006} = 1.11\) [B1], better but still below the target of 1.33, so reduce \(\sigma\). [B1]
Q: [6 marks] ★★★ A firm assembling e-scooters holds four weeks of parts in stock and wants to move to just-in-time. Evaluate the proposal.
H: Give benefits and risks, linked to this firm.
H: End with a judgement and a condition.
A: Benefit: less money tied up in stock and less storage space, which matters for bulky frames and batteries. [B1]
Benefit: faults in parts show up quickly, before weeks of faulty stock are built up. [B1]
Risk: a late delivery, such as cells from a single overseas supplier, stops assembly. [B1]
Risk: demand for scooters may change with season, so suppliers must be able to respond quickly. [B1]
Judgement: move for parts with reliable local suppliers first [B1], and keep a buffer stock or a second source for long-lead items (ones that must be ordered long before they arrive) such as batteries. [B1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ For a shaft, the limits are 24.980 to 25.020 mm and \(\sigma = 0.007\) mm. An oversize shaft can be re-machined for £0.60. An undersize shaft is scrapped at a cost of £4.00. Find the mean that gives the lowest expected cost per shaft.
H: Let \(d = \mu - 24.980\) and \(T = 0.040\). Write the expected cost as \(C(d) = 0.60\left[1 - \Phi\left(\tfrac{T - d}{\sigma}\right)\right] + 4.00\,\Phi\left(-\tfrac{d}{\sigma}\right)\).
H: Differentiate: the derivative of \(\Phi\) is the normal density \(\varphi(z) \propto e^{-z^2/2}\). At the minimum, \(0.60\,\varphi\left(\tfrac{T - d}{\sigma}\right) = 4.00\,\varphi\left(\tfrac{d}{\sigma}\right)\).
A: \(\dfrac{\mathrm dC}{\mathrm dd} = \dfrac{0.60}{\sigma}\varphi\left(\dfrac{T - d}{\sigma}\right) - \dfrac{4.00}{\sigma}\varphi\left(\dfrac{d}{\sigma}\right) = 0\) [M1] [A1]
Using \(\varphi(z) \propto e^{-z^2/2}\) and taking logs: \(\ln 0.60 - \dfrac{(T - d)^2}{2\sigma^2} = \ln 4.00 - \dfrac{d^2}{2\sigma^2}\) [M1]
The squares of \(d\) cancel: \(\dfrac{2Td - T^2}{2\sigma^2} = \ln\dfrac{4.00}{0.60}\) [A1]
\(d = \dfrac T2 + \dfrac{\sigma^2}{T}\ln\dfrac{4.00}{0.60} = 0.020 + 0.00232\) [M1]
so \(\mu = 25.0023\) mm. [A1]
The mean should sit slightly above the middle, away from the expensive limit. [B1]
Q: [5 marks] ★★★ A process mean shifts by exactly one standard deviation of a single part. Find the smallest sample size \(n\) for which the next sample mean is outside a control limit with probability at least 0.5. Compare it with \(n = 4\).
H: After the shift the mean of the sample means is \(\mu + \sigma\). Where is the UCL compared with it?
A: The UCL is \(\mu + 3\sigma/\sqrt n\). The chance of being above it is at least 0.5 when the new mean is at or above it: \(\sigma \ge 3\sigma/\sqrt n\) [M1] [A1]
So \(n \ge 9\). [A1]
For \(n = 4\): the UCL is \(\mu + 1.5\sigma\), which is 1 standard deviation of the mean above the new mean, so \(p = 1 - \Phi(1) = 0.159\) [M1] [A1]
:::

:::quiz
? Which activity is quality assurance rather than quality control?
- measuring every tenth casting with a caliper
- testing that a finished lamp lights up
+ auditing whether calibration records are kept
- rejecting a board with a missing capacitor
> Assurance examines the system that is meant to give good products. The others examine products.

? A process has Cp = 1.8 and Cpk = 0.4. What is the best first action?
+ move the process mean towards the middle
- buy a machine with a smaller spread
- widen the control limits on the chart
- inspect a larger sample each hour
> The spread fits easily (Cp is high), but the mean is far off centre, close to one limit.

? A chart of sample means of 4 parts has mean 10 and single-part standard deviation 0.2. What is the UCL?
- 10.60
+ 10.30
- 10.15
- 10.40
> 10 + 3 × 0.2 ÷ √4 = 10.30. Using σ itself gives 10.60.

? Every sample mean is inside the control limits, but seven in a row lie below the centre line. What does this suggest?
- nothing, as no point is outside a limit
- the specification limits are too tight
- the sample size is too small to use
+ the process mean has probably shifted down
> A run of seven on one side is very unlikely by chance, so look for a special cause.

? Which statement about specification and control limits is correct?
- control limits are chosen by the customer
- specification limits are μ ± 3σ/√n
+ control limits come from the process itself
- both apply to single finished parts
> Specification limits come from the design and apply to parts; control limits come from the process and apply to sample statistics.

? A line has operations of 30 s, 75 s and 45 s. Making the 30 s operation faster will
+ not raise the output of the line
- raise output in the same proportion
- halve the takt time of the line
- turn the 75 s step into a lesser one
> Output is set by the bottleneck, the 75 s step.

? Which is the clearest example of the waste called over-processing?
- parts waiting a day for the next machine
- walking across the workshop for a spanner
+ mirror-polishing a hidden inside face
- making more shelves than were ordered
> Work that adds nothing the customer values is over-processing. The others are waiting, motion and overproduction.

? Fixed cost £900, variable cost £6, price £9. The break-even quantity is
- 100
- 150
- 200
+ 300
> 900 ÷ (9 − 6) = 300. Dividing by the price gives 100, which ignores the variable cost.
:::

:::checklist What you can now do
- [ ] I can tell quality control, quality assurance and total quality management apart, with examples.
- [ ] I can model a process with a normal distribution and predict the fraction and number out of tolerance, including two independent faults.
- [ ] I can calculate \(C_p\) and \(C_{pk}\) and judge whether to re-centre or reduce spread.
- [ ] I can set up a control chart for the mean with limits \(\mu \pm 3\sigma/\sqrt n\) and read points, runs and trends.
- [ ] I can compare one-off, batch, mass, cellular, lean and just-in-time production, with the risks of JIT.
- [ ] I can calculate unit cost, break-even quantity, takt time, capacity and find a bottleneck.
- [ ] I can explain standards, gauges and measuring tools, and testing during production, destructive and non-destructive.
- [ ] I can say when full automation pays and what it needs, and how digital systems change stock control, purchasing, handling and customisation.
- [ ] I can compare consumer trials, virtual testing and durability testing, and plan support, spare parts and end of life for a product.
:::

## Limits of the model

- The normal model is a good fit only for stable processes with many small causes. Tool wear, mixed batches or sorted parts give other shapes, and the tails are the least trustworthy part.
- \(C_p\) and \(C_{pk}\) computed from a small sample are themselves uncertain. First-year courses add confidence intervals and charts for the spread (range or standard deviation).
- Break-even sums ignore scrap, the time money is tied up, and whether the product will sell at all.
- Takt time assumes steady demand and no breakdowns. Real lines are planned with spare capacity and studied with simulation.

:::recap
- QC checks products; QA checks the system that makes them; TQM makes quality everyone's job.
- Test in use too: consumer trials (real behaviour), simulation (quick, only as good as the model), durability rigs (wear). Plan support, spare parts and end of life.
- Automation pays for large, steady volumes; digital systems give customised items, bar code or RFID stock control with automatic reordering, electronic purchasing and logistics, and automated handling.
- Standards (BS, EN, ISO) make parts and tests compatible; ISO 9001 certifies a management system, not each product.
- Choose an instrument with resolution about a tenth of the tolerance; calibrate it. Gauges sort; measurements control.
- Common causes give a stable spread; special causes must be found and removed.
- Rejects are the normal tails beyond LSL and USL. Independent faults: multiply.
- \(C_p = (USL - LSL)/6\sigma\); \(C_{pk}\) uses the nearer limit over \(3\sigma\). Aim for 1.33.
- Control limits \(\mu \pm 3\sigma/\sqrt n\) apply to sample means and are not specification limits. Watch for points outside, runs and trends.
- One-off, batch, mass and cellular suit different volumes; lean removes seven wastes; JIT holds little stock and needs reliable supply.
- Takt time = time ÷ demand; the bottleneck sets capacity; unit cost \(F/n + V\); break-even \(F/(P - V)\).
:::

:::links
- read: [Process control handbook](https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm) · NIST · control charts and capability, with worked data
- practise: [Problem sets for engineering applicants](https://i-want-to-study-engineering.org/) · I Want to Study Engineering · mixed quantitative problems
- practise: [Physics and maths problems](https://isaacscience.org/) · Isaac Science · practise the statistics and unit work behind this chapter
- read: [Design tips for manufacturing](https://www.protolabs.com/en-gb/resources/design-tips/) · Protolabs · how design choices affect tolerance and cost
- read: [Manufacturing knowledge base](https://www.hubs.com/knowledge-base/) · Hubs · processes and their typical tolerances
- papers: [OCR Design and Technology assessment](https://www.ocr.org.uk/qualifications/as-and-a-level/design-and-technology-h004-h006-h404-h406-from-2017/assessment/) · OCR · official past papers for H404

Links checked 23 December 2026.
:::

Next: [Safety, risk, reliability and ethics](#eng.safety)

@chapter eng.safety
@title Safety, risk, reliability and ethics
@level as
@paper H404 sections 3 and 9 · BTEC Unit 2 · Every engineering degree (professional practice)
@time 9–11 hours
@summary Things break, people make mistakes and software has bugs. You will learn to find hazards before they hurt anyone, to calculate how likely a system is to fail and how to make it fail safely, to learn from real disasters, and to decide what a responsible engineer should do.

:::why
A bridge, a ventilator or a car brake is trusted by people who cannot check it. Engineers are the people who can. This chapter gives you the methods for judging risk and reliability, and the principles for the hard decisions that no formula makes for you.
:::

## Before you start

You need [probability](#math.s1.prob) for independent events, [exponentials and logarithms](#math.p3.logs), and safety factors from [Stress, strain and safety factors](#eng.stress). Fatigue cracks are explained in [Why things break: fracture, fatigue and creep](#eng.failure).

:::try Warm-up
Q: (#math.s1.prob) Two independent events have probabilities 0.1 and 0.2. Find the probability that both happen.
A: \(0.1 \times 0.2 = 0.02\).
Q: (#math.p3.logs) Solve \(e^{-x} = 0.5\).
A: \(-x = \ln 0.5\), so \(x = \ln 2 = 0.693\).
Q: (#eng.stress) A rod fails at 60 kN and carries 15 kN. Find its safety factor.
A: \(60/15 = 4\).
:::

## Hazard and risk

Two words are used loosely in everyday speech and exactly in engineering.

:::def Hazard
Anything with the potential to cause harm: a sharp edge, a moving part, a chemical, a high voltage, a trailing cable, working at height.
:::

:::def Risk
The chance that someone is harmed by a hazard, together with how serious that harm could be.
:::

A hazard is a **thing**. A risk is **how likely and how bad**. A vat of hot water is a hazard wherever it is. The risk is small behind a locked, lidded guard and large on the edge of a bench beside a door.

:::eg For a school workshop, sort these into hazards and descriptions of risk: (a) a rotating drill bit; (b) "a pupil with loose long hair could be caught by the drill, and could be badly hurt"; (c) solder fume; (d) "breathing fume in a closed room for an hour every week could cause breathing problems".
(a) and (c) are **hazards**: things that could cause harm. [B1]

(b) and (d) describe **risks**: who could be harmed, how, how badly, and in what circumstances. [B1]

**Check.** A risk statement names a person and an outcome. A hazard does not need either.
:::

## Risk assessment

A **risk assessment** is a careful look at what could cause harm, so that you can decide whether enough has been done. The Health and Safety Executive (HSE), Britain's workplace safety regulator, sets it out in five steps.

:::key The five steps of risk assessment (HSE)
1. **Identify hazards**: walk round, watch the work, ask the people who do it, read the data sheets and past accident records.
2. **Assess the risks**: who might be harmed, how, how likely and how badly.
3. **Control the risks**: decide what more is needed, then do it.
4. **Record your findings** (an employer with five or more staff must record the significant findings).
5. **Review the controls**: after any change, accident or near miss, and when controls may no longer work.
:::

The law behind this in Britain is the **Health and Safety at Work etc. Act 1974** and the regulations made under it. It requires risks to be reduced **so far as is reasonably practicable**, often written as **ALARP**: as low as reasonably practicable.

:::def ALARP
A risk is as low as reasonably practicable when the money, time and trouble needed to reduce it further would be grossly disproportionate to the reduction in risk gained.
:::

"Grossly" matters. You do not stop as soon as a safety measure costs a little more than the harm it prevents. You may stop only when the cost is out of all proportion. So a cheap guard that removes most of a serious risk must be fitted. A very expensive system that shaves a tiny amount from an already tiny risk need not be.

### Scoring risk with a matrix

To rank hazards, many firms score **likelihood** and **severity** from 1 to 5 and multiply them: the **risk score**. Bands then show what to do, for example: 15 to 25 stop and act now; 8 to 12 reduce soon; 1 to 6 monitor. (Each firm sets its own bands.)

:::eg Carry out a risk assessment for a lunchtime electronics club soldering with lead-free solder at benches.
| Hazard | Who, how | L × S now | Further control | L × S after |
|---|---|---|---|---|
| Hot iron (burns) | members touch the tip | 3 × 3 = 9 | iron stands; heat-proof mats; show how to hold it | 2 × 3 = 6 |
| Flux fume | members breathe it over an hour | 4 × 2 = 8 | fume extractor at each bench | 2 × 2 = 4 |
| Trailing leads | anyone trips | 3 × 3 = 9 | leads run behind benches; bags under seats | 1 × 3 = 3 |
| Flying wire ends | eyes, when trimming | 3 × 4 = 12 | safety glasses; hold the loose end | 1 × 4 = 4 |

**Record** this table, name who does each action and by when. [B1] **Review** it if the club moves room, changes solder or has a near miss. [B1]

**Decision.** The highest score, 12, is wire ends in eyes: do that first. After the controls, no score is above 6.

**Check.** Controls lower likelihood more often than severity: glasses do not make a flying wire less sharp, they make it unlikely to reach the eye.
:::

:::warn The weakness of a risk matrix
The scores are rankings, not measurements, so multiplying them has no real units. A rare death (\(1 \times 5 = 5\)) scores the same as a frequent paper cut (\(5 \times 1 = 5\)). Never let a low product hide a severe outcome: treat every severity 5 hazard seriously, whatever its score.
:::

## The hierarchy of control

Not all controls are equal. Ranked from most to least reliable, they form the **hierarchy of control**.

:::html
<figure class="fig small"><svg viewBox="0 0 340 280" role="img" aria-label="The hierarchy of control shown as five bars getting narrower from top to bottom: 1 eliminate, 2 substitute, 3 engineering controls, 4 administrative controls, 5 personal protective equipment. An arrow beside them says the top is most effective and the bottom least."><rect class="fm2 s-acc sw2" x="25" y="30" width="270" height="40"/><text class="tl tb" x="160" y="47" text-anchor="middle">1 Eliminate</text><text class="ts" x="160" y="63" text-anchor="middle">remove the hazard</text><rect class="fm s-ink sw1" x="39" y="76" width="242" height="40"/><text class="tl tb" x="160" y="93" text-anchor="middle">2 Substitute</text><text class="ts" x="160" y="109" text-anchor="middle">use something safer</text><rect class="fm s-ink sw1" x="53" y="122" width="214" height="40"/><text class="tl tb" x="160" y="139" text-anchor="middle">3 Engineering</text><text class="ts" x="160" y="155" text-anchor="middle">guard, enclose, extract</text><rect class="fm s-ink sw1" x="67" y="168" width="186" height="40"/><text class="tl tb" x="160" y="185" text-anchor="middle">4 Administrative</text><text class="ts" x="160" y="201" text-anchor="middle">rules, training, signs</text><rect class="fm s-ink sw1" x="81" y="214" width="158" height="40"/><text class="tl tb" x="160" y="231" text-anchor="middle">5 PPE</text><text class="ts" x="160" y="247" text-anchor="middle">goggles, gloves</text><path class="ln" d="M322 40L322 248" marker-end="url(#ahs)"/><text class="ts" x="322" y="24" text-anchor="middle">most</text><text class="ts" x="322" y="266" text-anchor="middle">least</text><text class="ts" x="160" y="20" text-anchor="middle">effectiveness</text></svg><figcaption>The hierarchy of control. Work from the top: the higher the measure, the less it depends on people doing the right thing.</figcaption></figure>
:::

:::def Personal protective equipment (PPE)
Equipment worn or held by a person to protect them, such as goggles, gloves, ear defenders and safety footwear.
:::

PPE comes last because it protects only the wearer, only if worn properly, and fails silently. It is still needed where other measures cannot remove the whole risk.

:::eg A small firm cleans metal parts by hand with a solvent that gives off harmful vapour. Rank these actions using the hierarchy of control: (a) give workers gloves and masks; (b) use a water-based cleaner; (c) fit an extraction hood over the bench; (d) limit each worker to one hour a day; (e) change the design so that parts need no cleaning.
| Rank | Action | Level |
|---|---|---|
| 1 | (e) no cleaning needed | eliminate |
| 2 | (b) water-based cleaner | substitute |
| 3 | (c) extraction hood | engineering control |
| 4 | (d) limit time | administrative control |
| 5 | (a) gloves and masks | PPE |

All five levels correct [B3] (one mark lost for each error).

**Decision.** Try (e) first. If some parts must still be cleaned, use (b), and check that the new cleaner brings no new hazard, such as a slippery floor.

**Check.** Each step down the list relies more on people: a hood works even if nobody thinks about it, while a time limit needs a timetable that is followed.
:::

:::warn PPE is not the first answer
An answer that starts with "wear goggles" misses the point. Ask first whether the hazard can be removed or replaced, then guarded or enclosed.
:::

## Safety law: who must do what

Risk assessment is not only good practice. In Great Britain it is a legal duty. An **Act** is a law passed by Parliament, and **regulations** are more detailed rules made under an Act. You need the idea of each rule below, not its wording.

### The Health and Safety at Work etc. Act 1974

This is the main Act. It puts duties on the employer **and** on the employee. Picture a joinery firm with a pillar drill (a drill held on an upright column).

:::cols
:::col The employer must, so far as is reasonably practicable
- provide safe machines and safe ways of working, such as a drill with a guard;
- make sure substances are used, stored and moved safely;
- give information, instruction, training and supervision;
- keep the workplace, and the ways in and out, safe;
- protect other people the work affects, such as visitors.
:::
:::col The employee must
- take reasonable care for their own health and safety and that of others;
- co-operate with the employer on safety duties;
- not misuse or interfere with anything provided for safety, such as a guard;
- use machines, substances and safety devices as trained;
- tell the employer about serious dangers and gaps in the safety arrangements.
:::
:::

The last two employee duties, and the legal duty to make a **risk assessment**, come from the Management of Health and Safety at Work Regulations 1999. An employer's assessment must be "suitable and sufficient" and reviewed when things change.

### COSHH: substances that harm health

:::def COSHH
The Control of Substances Hazardous to Health Regulations 2002: the rules that require employers to control substances that can harm health, such as solvents, fumes and dusts.
:::

:::def Safety data sheet
A document from the supplier of a chemical that gives its hazards, how to handle and store it, and what to do in an emergency.
:::

Apply COSHH to the solvent used to clean metal parts.

:::steps
1. **Find the hazard.** Read the label and the safety data sheet. The sheet helps you assess the risk, but it is not a risk assessment.
2. **Assess.** Who breathes the vapour or gets the liquid on their skin, how much and how often?
3. **Prevent or control exposure.** Prevent it if you can (no cleaning step, or a water-based cleaner). If not, control it: extraction hood first, then less time, then gloves and masks.
4. **Keep controls working.** Check and test the hood, and record the results.
5. **Monitor.** Where needed, measure the vapour in the air and check workers' health.
6. **Inform and train** everyone who uses it.
:::

### Protective equipment and machinery

Under the **Personal Protective Equipment at Work Regulations** (1992, extended in 2022), where a risk cannot be controlled well enough in other ways, the employer must provide suitable PPE **free of charge**, with training, and must maintain and replace it. The worker uses it as trained and reports any loss or obvious defect at once.

Under the **Provision and Use of Work Equipment Regulations 1998** (often called PUWER), machines and tools must be kept in efficient working order and good repair. Where a machine has a **maintenance log**, the log must be kept up to date. For the pillar drill, a log line records the date, what was checked, what was found and who did it. The next person can then see that a worn belt was spotted and replaced.

### Safety information on a product: labels, marks and warranties

A product carries safety information to its user. Look at a phone charger.

- **Warnings** say what could go wrong and how to avoid it: "indoor use only", "do not open". A warning relies on the user reading and obeying it, so design the hazard out first.
- **Ratings** give the limits the product is made for, such as "Input 100–240 V, 50/60 Hz. Output 5 V, 2 A" (example values). Using it outside them can overheat it or break it.
- **Conformity marks** show that the product meets legal rules.

:::def UKCA and CE marks
Marks by which a manufacturer shows that it believes a product meets the legal requirements that apply to it: UKCA (UK Conformity Assessed) is the British mark, and CE is the European one.
:::

Great Britain accepts the CE mark for many kinds of product, alongside or in place of UKCA. Only some kinds of product must carry a mark. A mark is not a prize for quality, and it does not mean that the government has tested the item.

:::def Warranty
A promise by the maker or seller to repair or replace a product, free of charge, if a fault appears within a stated time.
:::

A two-year warranty on the charger adds to your legal rights as a buyer; it does not replace them (see consumer rights in [The design process](#eng.design)). Read its conditions: what is covered, for how long, and what cancels it, such as opening the case. For the maker, a warranty is a reason to remove early failures, which you will meet on the bathtub curve below, because it pays for each one.

## Reliability

Safety often depends on parts working when they are needed. Reliability puts a number on that.

:::def Reliability, \(R\)
The probability that an item performs its required function, under stated conditions, for a stated time.
:::

:::def Failure rate, \(\lambda\)
The fraction of working items that fail per unit time. Unit: per hour, \(\mathrm{h^{-1}}\).
:::

The failure rate of many products follows a **bathtub curve** over their life: high at first (faulty parts and assembly errors), low and roughly constant in the useful life (random failures), then rising as parts wear out.

:::plot The bathtub curve: the failure rate of many kinds of equipment over its life. Time is not to scale.
--f "0.8+3*exp(-5*x)+exp(3.2*(x-2.6))" --x 0 3 --y 0 5 --noticks --nogrid --xlabel "age" --ylabel "failure rate" --pt "0.25,1.66,early failures@ne" --pt "1.35,0.82,useful life@n" --pt "2.7,2.18,wear-out@w" --alt "A bathtub-shaped curve: the failure rate falls steeply in the early failures, stays low and flat through the useful life, then rises in wear-out."
:::

Firms weed out early failures by running products before sale (**burn-in**), and avoid wear-out by replacing parts on a schedule. In the flat part, λ is constant, and that leads to a simple law.

:::formula Constant failure rate
\[R(t) = e^{-\lambda t} \qquad MTBF = \frac{1}{\lambda}\]
\(t\) is operating time. MTBF is the **mean time between failures**, for repairable items (for items that are thrown away, the same quantity is called MTTF, mean time to failure).
:::

:::proof Where \(R = e^{-\lambda t}\) comes from
Start with \(N_0\) identical items. Let \(N(t)\) be the number still working at time \(t\).

In a short time \(\delta t\), a fraction \(\lambda\,\delta t\) of the survivors fails, so \(\delta N = -\lambda N\,\delta t\).

In the limit, \(\dfrac{\mathrm dN}{\mathrm dt} = -\lambda N\).

Separate and integrate: \(\displaystyle\int \frac{\mathrm dN}{N} = -\int \lambda\,\mathrm dt\), so \(\ln N = -\lambda t + c\).

At \(t = 0\), \(N = N_0\), so \(c = \ln N_0\) and \(N = N_0 e^{-\lambda t}\).

The reliability is the fraction still working: \(R = N/N_0 = e^{-\lambda t}\).
:::

:::eg A pump has a constant failure rate of \(2.0 \times 10^{-5}\,\mathrm{h^{-1}}\). (a) Find its MTBF. (b) Find the probability that it runs for a whole year (8760 h) without failing. (c) After how many hours has its reliability fallen to 0.90?
(a) \(MTBF = \dfrac{1}{2.0 \times 10^{-5}} = 50\,000\) h [B1]

(b) \(R = e^{-2.0 \times 10^{-5} \times 8760} = e^{-0.175} = 0.839\) [M1] [A1]

(c) \(0.90 = e^{-\lambda t}\), so \(t = -\dfrac{\ln 0.90}{2.0 \times 10^{-5}} = 5270\) h [M1] [A1]

**Decision.** Servicing does not lower a constant \(\lambda\): a working pump has the same chance of failing in the next 5000 h whether or not it has just been serviced. What a check can do is find a standby pump (a spare that waits until it is needed) that has already failed. Suppose it fails at this rate while it waits, and a 10% chance of finding it failed is acceptable. Then check it at least every 5000 h, because by then the chance is \(1 - e^{-0.10} = 0.095\).

**Check.** 5270 h is about a tenth of the MTBF, and \(R \approx 1 - \lambda t = 0.89\) there, close to 0.90.
:::

:::eg A maker tests LED drivers. In total the units run for 76 000 hours and 4 fail. Estimate the failure rate and the MTBF, and find the fraction expected to survive 2000 h.
\(\lambda \approx \dfrac{\text{number of failures}}{\text{total operating time}} = \dfrac{4}{76\,000} = 5.26 \times 10^{-5}\,\mathrm{h^{-1}}\) [M1] [A1]

\(MTBF = 1/\lambda = 19\,000\) h [A1]

\(R(2000) = e^{-2000/19\,000} = 0.900\) [A1]

**Check.** With only 4 failures the estimate is rough: one more or fewer changes λ by a quarter. More test hours narrow it.
:::

:::warn MTBF is not a guaranteed life
At \(t = MTBF\), \(R = e^{-\lambda \times 1/\lambda} = e^{-1} = 0.368\). Only about 37% of items survive to their MTBF. An MTBF of 50 000 h does not promise that any one pump lasts 50 000 h.
:::

### Availability: repairable equipment

A repairable machine alternates between working and being mended. What the user cares about is the share of time it is ready.

:::formula Availability
\[A = \frac{MTBF}{MTBF + MTTR}\]
\(MTTR\) is the **mean time to repair**, including waiting for parts and testing afterwards.
:::

:::eg Pump A has an MTBF of 2000 h and takes 8 h to repair. Pump B has an MTBF of 800 h and takes 2 h. Which is available for more of the time?
\(A_A = \dfrac{2000}{2000 + 8} = 0.9960\) [M1] [A1]

\(A_B = \dfrac{800}{800 + 2} = 0.9975\) [A1]

**Decision.** B is ready more of the time, although it fails two and a half times as often. If a failure in mid-task is dangerous, though, A's longer time between failures matters more than its availability. [B1]

**Check.** Both values are just below 1, as they should be when repairs are short compared with running time.
:::

Availability is improved by failing less often (higher MTBF) or by mending faster (lower MTTR): spare parts in stock, modules that can be swapped, and built-in fault codes.

## Series and parallel systems

A system is made of parts. How they are arranged in the logic of working (not necessarily how they are wired or piped) decides how reliable it is. A **reliability block diagram** shows it: the system works if there is an unbroken path of working blocks from left to right.

:::def Series system
An arrangement in which every component must work for the system to work.
:::

:::def Parallel (redundant) system
An arrangement in which the system works if at least one of the components works.
:::

:::formula Reliability of systems (independent failures)
\[R_{series} = R_1 R_2 R_3 \cdots\]
\[R_{parallel} = 1 - (1 - R_1)(1 - R_2)(1 - R_3)\cdots\]
\(R_1, R_2, \ldots\) are the reliabilities of the components over the same time.
:::

:::proof Why series multiplies and parallel uses "not failing"
A series system works only if component 1 works **and** component 2 works **and** so on. For independent events "and" multiplies, so \(R = R_1 R_2 \cdots\).

A parallel system fails only if component 1 fails **and** component 2 fails **and** so on. Each fails with probability \(1 - R_i\), so it fails with probability \((1 - R_1)(1 - R_2)\cdots\).

It works in every other case, so \(R = 1 - (1 - R_1)(1 - R_2)\cdots\).
:::

With constant failure rates, a series system behaves like one component whose failure rate is the **sum** of the rates, because \(e^{-\lambda_1 t} e^{-\lambda_2 t} = e^{-(\lambda_1 + \lambda_2)t}\).

:::eg A controller has three parts in series with failure rates 5, 12 and 8 (each \(\times 10^{-6}\,\mathrm{h^{-1}}\)). Find the MTBF of the system and its reliability over 2000 h.
\(\lambda = (5 + 12 + 8) \times 10^{-6} = 25 \times 10^{-6}\,\mathrm{h^{-1}}\) [M1]

\(MTBF = 1/\lambda = 40\,000\) h [A1]

\(R(2000) = e^{-25 \times 10^{-6} \times 2000} = e^{-0.050} = 0.951\) [A1]

**Check.** The system is less reliable than any one part: the least reliable part alone would give \(e^{-0.024} = 0.976\).
:::

:::eg A water tank controller needs a level sensor (\(R = 0.98\)), a control unit (0.99) and a valve (0.95). (a) Find the system reliability. (b) One spare component can be added in parallel. Which should it be?
(a) Series: \(R = 0.98 \times 0.99 \times 0.95 = 0.922\) [M1] [A1]

(b) Two valves in parallel: \(1 - 0.05^2 = 0.9975\), so \(R = 0.98 \times 0.99 \times 0.9975 = 0.968\) [M1] [A1]

Two sensors in parallel: \(1 - 0.02^2 = 0.9996\), so \(R = 0.9996 \times 0.99 \times 0.95 = 0.940\) [A1]

**Decision.** Duplicate the valve, the weakest part. [B1]

**Check.** The system cannot be better than 0.99 while there is only one control unit.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 254" role="img" aria-label="Two reliability block diagrams. Top, in series: sensor 0.98, controller 0.99 and valve 0.95, system reliability 0.922. Bottom: the same sensor and controller followed by two valves of 0.95 in parallel, system reliability 0.968."><text class="tl tb" x="8" y="18">(a) series</text><path class="ln" d="M8 53L30 53"/><rect class="fm s-ink sw1" x="30" y="34" width="70" height="38"/><text class="tl" x="65" y="50" text-anchor="middle">sensor</text><text class="tl" x="65" y="65" text-anchor="middle">0.98</text><path class="ln" d="M100 53L132 53"/><rect class="fm s-ink sw1" x="132" y="34" width="70" height="38"/><text class="tl" x="167" y="50" text-anchor="middle">control</text><text class="tl" x="167" y="65" text-anchor="middle">0.99</text><path class="ln" d="M202 53L234 53"/><rect class="fm s-ink sw1" x="234" y="34" width="70" height="38"/><text class="tl" x="269" y="50" text-anchor="middle">valve</text><text class="tl" x="269" y="65" text-anchor="middle">0.95</text><path class="ln" d="M304 53L330 53"/><text class="tl" x="170" y="94" text-anchor="middle">R = 0.98 × 0.99 × 0.95 = 0.922</text><text class="tl tb" x="8" y="126">(b) one spare valve</text><path class="ln" d="M8 173L22 173"/><rect class="fm s-ink sw1" x="22" y="154" width="70" height="38"/><text class="tl" x="57" y="170" text-anchor="middle">sensor</text><text class="tl" x="57" y="185" text-anchor="middle">0.98</text><path class="ln" d="M92 173L112 173"/><rect class="fm s-ink sw1" x="112" y="154" width="70" height="38"/><text class="tl" x="147" y="170" text-anchor="middle">control</text><text class="tl" x="147" y="185" text-anchor="middle">0.99</text><path class="ln" d="M182 173L212 173"/><path class="ln" d="M212 143L212 205"/><path class="ln" d="M212 143L232 143"/><rect class="fm s-ink sw1" x="232" y="124" width="70" height="38"/><text class="tl" x="267" y="140" text-anchor="middle">valve</text><text class="tl" x="267" y="155" text-anchor="middle">0.95</text><path class="ln" d="M302 143L318 143"/><path class="ln" d="M212 205L232 205"/><rect class="fm s-ink sw1" x="232" y="186" width="70" height="38"/><text class="tl" x="267" y="202" text-anchor="middle">valve</text><text class="tl" x="267" y="217" text-anchor="middle">0.95</text><path class="ln" d="M302 205L318 205"/><path class="ln" d="M318 143L318 205"/><path class="ln" d="M318 173L334 173"/><text class="tl" x="170" y="248" text-anchor="middle">R = 0.98 × 0.99 × (1 − 0.05²) = 0.968</text></svg><figcaption>Reliability block diagrams. A signal must find a working path from left to right. Duplicating the weakest block raises the system reliability from 0.922 to 0.968.</figcaption></figure>
:::

### The limit of redundancy: common-cause failure

The parallel formula assumes the failures are **independent**. Often they are not.

:::def Common-cause failure
A single event or fault that makes several components fail together, so that redundancy does not help.
:::

A power cut stops both pumps. A flood drowns two generators in the same basement. The same software bug is in both computers. To reduce it, use **diversity** (different designs or makers), **separation** (different rooms and cable routes) and independent power.

:::eg Two identical pumps, each with \(R = 0.90\), work in parallel, but both depend on one power supply with \(R = 0.98\). (a) Find the reliability. (b) What would a third pump add? (c) What is the most that any number of pumps could give?
(a) Pumps: \(1 - 0.10^2 = 0.99\). The supply is in series: \(0.98 \times 0.99 = 0.970\) [M1] [A1]

(b) Three pumps: \(1 - 0.10^3 = 0.999\), so \(0.98 \times 0.999 = 0.979\) [A1]

(c) However many pumps, \(R\) stays below 0.98, the reliability of the shared supply. [B1]

**Decision.** A third pump buys little. A second, independent power supply buys far more.

**Check.** Without the common supply, two pumps would give 0.99.
:::

## Finding failures before they happen

Two tools look at a design from opposite ends. **FMEA** starts with each part and asks what happens if it fails. A **fault tree** starts with a disaster and asks what could cause it.

### Failure mode and effects analysis (FMEA)

:::def Failure mode
The way in which a component or process can fail to do its job, such as "cable snaps" or "switch sticks closed".
:::

For each failure mode, write the **effect** and the **cause**, then score three things from 1 to 10:

- **Severity (S)**: how bad the effect is (10 is worst);
- **Occurrence (O)**: how often the cause is likely (10 is very often);
- **Detection (D)**: how likely the fault is to slip through unnoticed (10 means almost certainly not detected).

:::formula Risk priority number
\[RPN = S \times O \times D\]
A higher RPN means act sooner. Severity is also checked on its own.
:::

:::eg Carry out an FMEA for the rim brake of a bicycle that a school club repairs.
| Failure mode | Effect and cause | S | O | D | RPN |
|---|---|---|---|---|---|
| Cable snaps | no braking; frayed strands | 9 | 4 | 3 | 108 |
| Cable slips at clamp | no braking; bolt left loose | 8 | 3 | 5 | 120 |
| Pads worn to metal | weak braking; no check | 7 | 6 | 2 | 84 |
| Lever pivot seizes | brake drags; corrosion | 6 | 2 | 4 | 48 |

The clamp has the highest RPN, 120. [B1]

**Action:** tighten to the maker's torque with a torque wrench, then test by squeezing the lever hard before the bike leaves. With \(O = 2\) and \(D = 2\), \(RPN = 8 \times 2 \times 2 = 32\). [M1] [A1]

Next, the frayed cable (108): inspect it at every service and replace it at the first broken strand.

**Check.** The severity stayed at 8: a slipped cable is still dangerous. The actions make it rarer and easier to catch.
:::

The RPN has the same weakness as the risk matrix. \(10 \times 2 \times 2 = 40\) and \(2 \times 5 \times 4 = 40\) are not equally worrying. So engineers act on high **severity** first, then on high RPN.

### Fault tree analysis

A **fault tree** starts with one unwanted **top event** and works downwards to its causes through logic gates.

- An **OR gate** gives its output if **any** input happens.
- An **AND gate** gives its output only if **all** inputs happen.

:::key Probabilities in a fault tree (independent events)
\[P_{AND} = p_1 p_2 \cdots \qquad P_{OR} = 1 - (1 - p_1)(1 - p_2)\cdots\]
For small probabilities, \(P_{OR} \approx p_1 + p_2 + \cdots\)
:::

:::eg A tank overflows only if its inlet valve sticks open **and** the protection fails. The protection fails if the level sensor **or** the shut-off valve fails. In a year, \(P(\text{inlet sticks}) = 0.05\), \(P(\text{sensor}) = 0.02\) and \(P(\text{shut-off}) = 0.01\). (a) Find the probability of an overflow. (b) An independent overflow pipe that is blocked with probability 0.01 is added. Find the new probability.
(a) Protection: \(1 - (1 - 0.02)(1 - 0.01) = 0.0298\) [M1] [A1]

Top event: \(0.05 \times 0.0298 = 0.00149\) [M1] [A1]

(b) The pipe is one more input to the AND gate: \(0.00149 \times 0.01 = 1.49 \times 10^{-5}\) [A1]

**Decision.** A simple pipe cuts the risk a hundredfold, and it needs no power or software. Keeping it clear must be on the maintenance list.

**Check.** The rare-event approximation gives \(0.02 + 0.01 = 0.03\) for the OR gate, close to 0.0298.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 287" role="img" aria-label="Fault tree. Top event: tank overflows, probability 0.0015. It comes through an AND gate from two events: inlet valve stuck open, probability 0.05, and protection fails, probability 0.0298. Protection fails comes through an OR gate from level sensor fails, 0.02, and shut-off valve fails, 0.01."><rect class="fm2 s-acc sw2" x="105" y="8" width="130" height="38"/><text class="tl" x="170" y="24" text-anchor="middle">tank overflows</text><text class="tl" x="170" y="39" text-anchor="middle">P = 0.0015</text><path class="ln" d="M170 46L170 58"/><path class="f2 s-ink sw1" d="M150 88V76A20 18 0 0 1 190 76V88Z"/><text class="tl" x="198" y="80">AND</text><path class="ln" d="M170 88L170 102"/><path class="ln" d="M80 102L252 102"/><path class="ln" d="M80 102L80 118"/><path class="ln" d="M252 102L252 118"/><rect class="fm s-ink sw1" x="26" y="118" width="108" height="53"/><text class="tl" x="80" y="134" text-anchor="middle">inlet valve</text><text class="tl" x="80" y="149" text-anchor="middle">stuck open</text><text class="tl" x="80" y="164" text-anchor="middle">P = 0.05</text><rect class="fm s-ink sw1" x="198" y="118" width="108" height="53"/><text class="tl" x="252" y="134" text-anchor="middle">protection</text><text class="tl" x="252" y="149" text-anchor="middle">fails</text><text class="tl" x="252" y="164" text-anchor="middle">P = 0.0298</text><path class="ln" d="M252 171L252 183"/><path class="f2 s-ink sw1" d="M232 213Q234 191 252 183Q270 191 272 213Q252 203 232 213Z"/><text class="tl" x="280" y="207">OR</text><path class="ln" d="M252 207L252 225"/><path class="ln" d="M108 225L270 225"/><path class="ln" d="M108 225L108 241"/><path class="ln" d="M270 225L270 241"/><rect class="fm s-ink sw1" x="54" y="241" width="108" height="38"/><text class="tl" x="108" y="257" text-anchor="middle">sensor fails</text><text class="tl" x="108" y="272" text-anchor="middle">P = 0.02</text><rect class="fm s-ink sw1" x="216" y="241" width="108" height="38"/><text class="tl" x="270" y="257" text-anchor="middle">shut-off fails</text><text class="tl" x="270" y="272" text-anchor="middle">P = 0.01</text></svg><figcaption>Fault tree for a tank overflowing in a year. The AND gate needs both of its inputs; the OR gate needs either one.</figcaption></figure>
:::

### Using the tree to decide what to improve

A **cut set** is a combination of basic events that is enough, on its own, to cause the top event. The tank tree has two: {inlet sticks, sensor fails} and {inlet sticks, shut-off fails}. An event that appears in every cut set, here the inlet valve, is the one to look at first. A cut set with only one event is a **single point of failure**.

:::eg In the tank example, the budget allows one improvement: either halve the chance that the level sensor fails (to 0.01) or halve the chance that the inlet valve sticks (to 0.025). Which is better?
Better sensor: protection fails with \(1 - 0.99 \times 0.99 = 0.0199\), so \(P = 0.05 \times 0.0199 = 0.000995\) [M1] [A1]

Better inlet valve: \(P = 0.025 \times 0.0298 = 0.000745\) [A1]

**Decision.** Improve the inlet valve. It is in every cut set, so halving it halves the whole risk. [B1]

**Check.** The sensor change cuts the risk by about a third, not a half, because the shut-off valve can still fail.
:::

## Designing for safety

Knowing how things fail, you design so that failure does little harm.

:::def Redundancy
Providing more than one way of doing a job, so that one failure does not stop it.
:::

:::def Fail-safe
Designed so that when something fails, the system moves to a safe state.
:::

:::def Interlock
A device that prevents a machine operating unless it is safe, or prevents access until it is safe, such as a door switch that cuts the power.
:::

:::def Defence in depth
Several independent layers of protection, so that harm happens only if every layer fails at once.
:::

Some examples:

- A railway signal that loses power shows **stop**, not proceed: fail-safe.
- A lift brake is held on by a spring and released by electricity. A power cut applies it: fail-safe.
- A microwave oven will not heat with its door open: an interlock.
- A lathe chuck guard with a switch: the motor cannot start while the guard is up.
- A safety factor, as in [Stress, strain and safety factors](#eng.stress), is spare strength against overload, poor material and errors in the model.

Defence in depth is often drawn as slices of Swiss cheese (a model due to the psychologist James Reason): each layer has holes, and an accident happens when the holes line up.

:::eg A solenoid valve is either fail-closed (shuts when power is lost) or fail-open. Choose for (a) the fuel supply to a boiler, (b) the cooling water supply to a reactor that overheats without it.
(a) **Fail-closed.** If power or control is lost, fuel stops and the fire goes out. [B1]

(b) **Fail-open.** If power is lost, cooling continues. [B1]

**Check.** "Safe" is not always "off". Ask what happens to people if the valve stays in each position.
:::

:::eg A steel wire rope is to hold a 3.5 kN load with a safety factor of at least 5 on its breaking load. Ropes available break at 12, 18 and 25 kN. Choose one, and name one more layer of protection.
Required breaking load \(= 5 \times 3.5 = 17.5\) kN. [M1]

Choose the 18 kN rope: factor \(18/3.5 = 5.1\). [A1]

Add a second, independent safety sling, slack in normal use, that takes the load if the rope fails. [B1]

**Check.** The 12 kN rope would give only 3.4. The safety factor covers wear and shock loads; the sling covers a fault the factor did not foresee.
:::

## When engineering goes wrong

Engineers study failures closely, because each one shows which assumption was wrong. Read each case for its **evidence**, its **cause** and its **lesson**.

### Hyatt Regency walkways, 1981

On 17 July 1981, two walkways hanging in the atrium of a hotel in Kansas City fell onto a crowded dance below. 114 people died and more than 200 were injured. The second-floor walkway hung below the fourth-floor walkway.

**The design and the change.** As drawn, one continuous hanger rod ran from the roof, through the fourth-floor beam, down to the second floor. Each walkway rested on its own nut on the rod. As built, two shorter rods were used: one from the roof to the fourth floor, and a second, offset rod from the fourth-floor beam down to the second floor. The change was proposed to make assembly easier (threading one long rod was impractical) and was approved without the new load being checked.

:::eg Each walkway sends a load \(P\) into one hanger connection. Find the load on the nut under the fourth-floor beam (a) as designed, (b) as built.
(a) The nut under the fourth-floor beam supports only that beam's load. The second floor's load passes straight up the continuous rod, not through this beam. So \(N = P\). [B1]

(b) The lower rod now hangs from the fourth-floor beam. The beam carries its own load \(P\) and the lower walkway's \(P\): \(N = P + P = 2P\). [M1] [A1]

**Check.** The top rod and roof still carry \(2P\) in both designs. Only the fourth-floor connection changed, and its load doubled.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 236" role="img" aria-label="Two free-body diagrams of the fourth-floor walkway beam. As designed: the fourth-floor load P acts down on the beam and the nut on the continuous rod pushes up with P. As built: the fourth-floor load P and the pull P of the lower rod both act down, so the nut on the upper rod must push up with 2P."><text class="tl tb" x="82" y="16" text-anchor="middle">As designed</text><text class="tl tb" x="256" y="16" text-anchor="middle">As built</text><rect class="f2 s-ink sw1" x="36" y="108" width="92" height="18"/><path class="c3 sw2" d="M82 176L82 130" marker-end="url(#ahs)"/><text class="tl" x="92" y="164">nut: P</text><path class="c1 sw2" d="M82 44L82 104" marker-end="url(#ahs)"/><text class="tl" x="74" y="66" text-anchor="end">P</text><text class="ts" x="90" y="52">floor 4</text><text class="tl tb" x="82" y="204" text-anchor="middle">N = P</text><rect class="f2 s-ink sw1" x="210" y="108" width="92" height="18"/><path class="c3 sw2" d="M256 176L256 130" marker-end="url(#ahs)"/><text class="tl" x="248" y="164" text-anchor="end">nut: 2P</text><path class="c1 sw2" d="M226 44L226 104" marker-end="url(#ahs)"/><text class="tl" x="218" y="66" text-anchor="end">P</text><text class="ts" x="234" y="52">floor 4</text><path class="c1 sw2" d="M286 126L286 180" marker-end="url(#ahs)"/><text class="tl" x="294" y="166">P</text><text class="ts" x="286" y="196" text-anchor="middle">lower rod</text><text class="tl tb" x="256" y="220" text-anchor="middle">N = P + P = 2P</text><path class="ln-m thin dash" d="M170 30L170 224"/></svg><figcaption>Free-body diagrams of one fourth-floor beam connection. P is the load from one walkway. With one continuous rod the beam's nut carries P; with two offset rods it must carry 2P.</figcaption></figure>
:::

**Cause.** The National Bureau of Standards investigation found that the fourth-floor connections failed. Even the original design had only about 60% of the capacity the building code required. Doubling the load on it left about 30%.

**Lesson.** A change on site or in the workshop is a new design. It must be calculated and approved by someone who knows what the original was doing. Draw the free-body diagram again.

### Quebec Bridge, 1907

The Quebec Bridge was to be the longest cantilever span in the world. On 29 August 1907, still under construction, the south arm collapsed into the St Lawrence River, killing about 75 workers.

**Evidence.** During August, workers and an inspector reported that some of the lower chords, the main compression members, were bending out of line. The consulting engineer, in New York, sent word to the bridge company that no more load should be added. The message did not reach the site in time, and work continued on the day of the collapse.

**Cause.** A lower chord of the anchor arm (the part of the cantilever between the shore anchorage and the main pier, here on the south side) **buckled** (see [Torsion and buckling](#eng.torsion)). The Royal Commission blamed the defective design of these chords, including weak latticing that did not make their parts act together, and poor oversight. The weight of the steel had also been underestimated when the span was lengthened.

**Lesson.** Recalculate the loads when a design changes. Give someone on site the authority to stop work, and treat unexpected deflection as an alarm, not a curiosity.

### Therac-25, 1985 to 1987

The Therac-25 was a machine that treated cancer with radiation. Between 1985 and 1987 it gave six known massive overdoses, causing deaths and serious injuries.

**Evidence.** Operators saw brief, unclear error messages, such as "Malfunction 54", with no explanation. In the investigation by Nancy Leveson and Clark Turner, one overdose was traced to a fast edit: an operator changed the settings within a few seconds while the machine was still setting its magnets, and the software did not notice.

**Cause.** A **race condition** in the software (the result depended on the timing of two processes) was one cause. Earlier models had independent hardware interlocks that stopped an unsafe beam. These had been removed, and safety was left to software, some of it reused from the older machine.

**Lesson.** Do not rely on software alone for safety: keep independent interlocks. Test reused code in its new setting. Take every report seriously, and write error messages that people can act on.

### Comet, 1954

Two Comet jet airliners broke up in flight. Testing a whole fuselage in a water tank showed that repeated pressurisation grew **fatigue cracks** from openings in the skin. The full story is in [Why things break](#eng.failure). The lesson: test real structures with realistic load cycles, and design so that a crack is found before it is critical.

:::warn "Human error" is not an explanation
Saying an operator or worker made a mistake and stopping there teaches nothing. Ask why the mistake was possible and easy to make: was the instruction unclear, the display confusing, the design dependent on one person getting it right? Good design expects mistakes and catches them.
:::

## Social, moral and environmental responsibility

A product affects people who never meet its designer. Three areas are examined often.

**Responsible sourcing** means knowing where materials come from and how. Electronics use tin, tantalum, tungsten and gold, and mining some of these has funded armed conflict in some regions. The EU requires importers of these four metals above set quantities to check their supply chains. Buyers can ask for proof of fair and legal labour, and use certified materials, such as timber certified by the Forest Stewardship Council (FSC).

:::def Planned obsolescence
Designing or supporting a product so that it becomes unusable or unwanted sooner than it needs to, so that people buy a replacement.
:::

It can be physical (a battery sealed in so that the whole phone is discarded), a matter of support (software updates that stop, no spare parts) or of fashion (a new style that makes the old one look dated). There can be real reasons for some choices, such as a sealed case for waterproofing, so judge each on its evidence. UK rules made in 2021 require makers of some appliances, such as washing machines and televisions, to keep spare parts available for several years. Designing for repair, upgrade and recycling is the alternative, as in [Energy systems and sustainability](#eng.energy).

**Inclusivity** means products work for the whole range of people who will use them, not only an "average" person, as in [The design process](#eng.design). Failing to do so can harm: a study published in 2020 found that pulse oximeters, which estimate the oxygen in blood through the skin, missed low oxygen levels more often in Black patients than in white patients. Test with the people who will use the thing.

The **environment** is part of the same duty: embodied carbon (the emissions from making a product), energy in use, pollution and what happens at the end of life. The law on waste electrical equipment makes producers help pay for collecting and recycling it. Numbers help you judge.

:::eg A laptop has an embodied carbon of 250 kg CO₂e, and charging it causes 30 kg CO₂e a year (values for this question). Compare replacing it every 3 years with keeping it for 6, over 6 years.
Replace every 3 years: \(2 \times 250 + 6 \times 30 = 680\) kg [M1] [A1]

Keep for 6 years: \(250 + 6 \times 30 = 430\) kg [A1]

**Decision.** Keeping it saves 250 kg, more than a third. So design for a replaceable battery and longer software support, which make six years realistic. [B1]

**Check.** To break even, a new model bought after 3 years would need to save over 83 kg a year in use. The old one uses only 30, so no efficiency gain can pay it back here.
:::

A moral duty also covers things the law may not require. Think about **foreseeable misuse** (someone will stand on the chair), about the workers in your suppliers' factories, and about telling users honestly when a product is found to be unsafe and recalling it.

:::eg Discuss the responsibilities of a company that designs a low-cost wireless earbud. [8 marks]
**Model answer.** **Sourcing.** The earbuds use small batteries containing metals, and solder containing tin. The company should check where these come from, because some mining harms workers and communities. [B1] It can ask suppliers for audited sources, though this raises the price of a cheap product. [B1]

**Obsolescence.** Sealed earbuds with glued batteries are thrown away when the battery ages, which adds to electronic waste. [B1] A replaceable battery or a take-back scheme would reduce this, but may make the earbud larger or less water-resistant. [B1]

**Inclusion.** People's ears differ in size, so one shape fails some users. [B1] Several tip sizes and controls that need little finger strength let more people use them. [B1]

**Judgement.** A take-back scheme and several ear tips are worth doing now, because the cost per unit is small. [B1] A replaceable battery should be tested with users before it is promised. [B1]

**Check.** Every point is tied to earbuds, has a consequence, and the answer ends in a decision.
:::

:::exam "Discuss" and "evaluate" questions
- Make a few points and develop each: **point**, **why it matters for this product**, **the other side**.
- Cover more than one kind of responsibility: social, moral and environmental.
- End with a judgement that follows from your points.
:::

:::board
OCR A Level Design Engineering (H404) marks some extended answers, shown with an asterisk, for the quality of the written argument as well as its content. Write linked sentences, not a list of single words.
:::

### Making and selling across the world

:::def Globalisation
The growth of trade and links between countries, so that one product can be designed in one country, made from materials and parts from many others and sold across the world.
:::

A smartphone is a good example. Making it where large specialist factories and lower wages are found keeps the price down and brings jobs and skills to those places. The costs are real too. Long **supply chains** (the line of firms from raw material to shop) can be stopped by one flood or blocked shipping route. Parts travel a long way, with the emissions that brings. A distant factory is harder to inspect, so poor conditions can be hidden. Jobs may also leave the buyers' own country.

:::def Fair trade
Trading arranged so that producers and workers, mainly in poorer countries, get a fairer price and decent conditions.
:::

The **Fairtrade** mark certifies some products. Its producers get at least a minimum price, which protects them when the market price falls, and an extra sum (the **premium**) that they decide together how to spend, for example on a school or better equipment. In 2016 the phone maker Fairphone set up what it calls the first supply chain of Fairtrade gold for consumer electronics.

:::def Ethical Trading Initiative (ETI)
An alliance of companies, trade unions and non-governmental organisations (such as charities) whose Base Code sets out how workers in a supply chain should be treated. (H404 calls it the Ethical Trade Initiative.)
:::

A company that joins agrees to work towards the code at its suppliers. Its nine points include: work is freely chosen (no forced labour); no child labour; safe and healthy conditions; a living wage (enough to meet basic needs); hours that are not excessive; no discrimination; freedom to join a trade union. Fair trade certifies a **product**; the ETI code is a standard for the **workplaces** that supply a company.

**Responsible distribution** means getting goods to buyers with less harm.

- **Full loads:** fewer half-empty lorries and containers.
- **Sea, not air,** when time allows: a ship emits far less CO₂ than an aircraft for each tonne carried each kilometre.
- **Local making:** make near the buyer, so goods travel less and jobs stay close.
- **Flat packing:** furniture packed flat takes less space, so more fits in each load.

## Engineering ethics

:::def Ethics
Principles about what is right and wrong that guide decisions, including when the law does not settle them.
:::

In the UK the **Engineering Council** and the **Royal Academy of Engineering** publish a joint *Statement of Ethical Principles* for engineers, technologists and technicians. The version published in February 2026 has five principles.

:::key Ethical principles of the engineering profession (February 2026)
1. **Honesty and integrity**: act reliably, respect confidential information, declare conflicts of interest, never mislead, refuse bribery.
2. **Responsibility to society**: protect people, obey the law, make health and safety a leading priority, report unsafe practice, work to include everyone.
3. **Accuracy and rigour**: work with care, only within your competence or under competent supervision, keep your skills current, weigh evidence without bias.
4. **Leadership and communication**: communicate risks and uncertainty clearly, and make it safe for others to raise concerns.
5. **Responsibility for the future of technology, society and the environment**: consider emerging technologies such as AI, foresee misuse and long-term harm, and manage products through to disposal.
:::

Earlier versions had four principles, and you may still see them in books: the second was then "respect for life, law, the environment and public good", and the fifth did not exist.

:::eg A trainee engineer finds that a supplier's test certificate for lifting eyes (threaded rings used to lift loads) has had its date changed. The manager says the order is late and to ship them anyway. What should the trainee do? Use the principles.
**Honesty and integrity:** accepting an altered certificate would mislead the customer. Do not sign or pass it as genuine. [B1]

**Responsibility to society:** a lifting eye that fails can kill, so safety comes before the deadline. Hold the lifting eyes back until they are proven. [B1]

**Accuracy and rigour:** get evidence: ask the supplier for a genuine certificate or have samples proof-tested (loaded above the working load to show that they hold); judging the parts may be beyond a trainee's competence, so involve a senior engineer. [B1]

**Leadership and communication:** tell the manager clearly, in writing, what was found and why it matters. If ignored, raise it with a more senior person or the quality manager, and use the company's confidential reporting line. [B1]

**Check.** The steps escalate calmly and keep a record. The trainee does not accuse anyone before the facts are known.
:::

Ethical decisions are rarely a choice between good and evil. Usually two principles pull against each other: keeping a client's information confidential against warning the public of a danger, or finishing on time against testing once more. State the tension, then decide.

## Spot the error

:::eg Spot the error: a safety system has two identical smoke detectors, each with \(R = 0.90\), in parallel, and both must send their signal through one control panel with \(R = 0.95\). Find the reliability.
A student wrote this answer.

Line 1: detectors: \(1 - (1 - 0.90)(1 - 0.90) = 0.99\)

Line 2: system: \(0.99 + 0.95 = 1.94\), so take \(R = 0.99\)

Line 1 is correct [B1]. **Line 2 is wrong: the panel is in series with the detector pair, so reliabilities multiply.** Probabilities are never added here, and a value above 1 is impossible. The method earns [M0] [A0].

Correct working: \(R = 0.99 \times 0.95\) [M1]

\(R = 0.941\) [A1]

Check: the system must be less reliable than its least reliable series part, the panel at 0.95.
:::

:::try Practice
Q: State the hazard and describe the risk in this case: a cable lies across a doorway in a workshop.
A: Hazard: the cable. Risk: someone carrying work trips and is injured, more likely when the room is busy.
Q: Name the five steps of risk assessment in order.
A: Identify hazards, assess the risks, control the risks, record your findings, review the controls.
Q: For noisy machines, put in order using the hierarchy of control: ear defenders; a quieter machine; limiting time near the machine; an enclosure round it.
A: Quieter machine (substitute), enclosure (engineering), time limits (administrative), ear defenders (PPE).
Q: A fan has a failure rate of \(8.0 \times 10^{-6}\,\mathrm{h^{-1}}\). Find its MTBF and its reliability over 10 000 h.
A: \(MTBF = 125\,000\) h. \(R = e^{-0.080} = 0.923\).
Q: Three components in parallel each have \(R = 0.7\). Find the system reliability.
A: \(1 - 0.3^3 = 0.973\).
Q: A machine has an MTBF of 300 h and an MTTR of 5 h. Find its availability.
A: \(\dfrac{300}{305} = 0.984\).
Q: A fault tree has cut sets {A} and {B, C}. Name the single point of failure.
A: A: on its own it causes the top event.
Q: In an FMEA, a fault has \(S = 7\), \(O = 3\), \(D = 6\). Calculate the RPN and suggest how to lower \(D\).
A: \(RPN = 126\). Add a test or a sensor that detects the fault before use.
Q: A guard switch stops a saw when the guard is lifted. Name this safety feature, and state the one extra property the switch circuit should have if a wire breaks.
A: An interlock. It should be fail-safe: a broken wire should stop the saw.
Q: Give one example of planned obsolescence and one design change that avoids it.
A: A battery glued into a toothbrush; a battery compartment that the user can open.
Q: On a 5 × 5 risk matrix, hazard A scores likelihood 1, severity 5 and hazard B likelihood 5, severity 1. Why should they not be treated alike?
A: Both score 5, but A could kill and B causes minor harm. Severe hazards need attention whatever the product.
Q: A chain must lift 8 kN with a safety factor of 4. Find the least breaking load, and name one further layer of protection.
A: \(4 \times 8 = 32\) kN. A second layer: keep people from standing under the load (or add a safety sling).
Q: A report blames a crash on "driver error". Suggest one better question to ask.
A: Why was the error easy to make: was a control confusing, a warning unclear, or was there no protection against it?
Q: What was the main cause of the Quebec Bridge collapse in 1907?
A: A lower chord, a compression member, buckled because it was badly designed; warnings of bending did not stop the work.
Q: A maker of fitness watches tests its heart-rate sensor only on its own staff. Which responsibility is at risk, and what should it do?
A: Inclusivity: the sensor may work worse on some skin tones, ages or wrist sizes. Test with users across the range.
Q: Name one thing a buyer can ask to show that a material is responsibly sourced.
A: Audited evidence from the supply chain, or a certificate such as FSC for timber.
Q: Which ethical principle is mainly involved when an engineer declines to certify a design outside their field?
A: Accuracy and rigour: working only within your competence.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State the difference between a hazard and a risk, using a ladder as your example.
A: A hazard has the potential to cause harm: working on a ladder. [B1]
Risk is how likely harm is and how serious. [B1]
For the ladder: a fall is more likely if its feet are on a slope, and could cause a serious injury. [B1]
Q: [6 marks] ★★ A school bench grinder throws sparks and particles. Carry out a short risk assessment: (a) identify two hazards; (b) for one, say who could be harmed and how; (c) suggest two controls from different levels of the hierarchy; (d) state when to review.
A: (a) Flying particles; the rotating wheel (or noise, or a wheel breaking). [B1] [B1]
(b) The user's eyes could be injured by particles. [B1]
(c) Engineering: fit and adjust the eye shield and the tool rest. [B1] PPE: safety glasses. [B1]
(d) After an incident or near miss, or when the machine or its use changes. [B1]
Q: [6 marks] ★★ A furniture workshop sprays a solvent-based varnish on chairs, using an air compressor. (a) Explain how the COSHH Regulations apply to the varnish. (b) State two duties of an employee who sprays it. (c) State what a CE or UKCA mark on the compressor shows.
A: (a) The employer finds the hazard from the label and safety data sheet and assesses who breathes the spray and how much. [B1]
The employer prevents exposure if possible, for example with a water-based varnish. [B1]
If not, the employer controls it, for example with an extracted spray booth, and keeps the controls maintained and checked. [B1]
(b) Any two: take reasonable care for themselves and others; use the booth and PPE as trained; report a fault or damaged PPE; do not interfere with safety equipment. [B1] [B1]
(c) The manufacturer believes the product meets the legal requirements that apply to it. [B1]
Q: [6 marks] ★★ A lamp maker moves assembly to a factory 10 000 km away and ships 4 t of lamps to the UK. Sea freight emits 0.015 kg CO₂e per tonne per kilometre and air freight 0.6 kg (values for this question). (a) Calculate the emissions saved by using sea. (b) State two points of the ETI Base Code that the factory should meet. (c) Give one benefit and one drawback of making the lamps far from the buyers.
A: (a) Sea: \(4 \times 10\,000 \times 0.015 = 600\) kg. Air: \(4 \times 10\,000 \times 0.6 = 24\,000\) kg. [M1]
Saving \(= 23\,400\) kg CO₂e [A1]
(b) Any two: no forced labour; no child labour; safe and healthy conditions; living wages; hours not excessive; no discrimination; freedom to join a union. [B1] [B1]
(c) Benefit: lower cost of making, or jobs where they are made. [B1] Drawback: a long supply chain that is easy to disrupt, transport emissions, or weaker checks on conditions. [B1]
Q: [5 marks] ★★ A sensor has a constant failure rate of \(4.0 \times 10^{-5}\,\mathrm{h^{-1}}\). (a) Calculate the probability that it survives 5000 h. (b) Calculate the time at which half of a large batch would have failed.
A: (a) \(R = e^{-4.0 \times 10^{-5} \times 5000}\) [M1] \(= 0.819\) [A1]
(b) \(0.5 = e^{-\lambda t}\) [M1], \(t = \dfrac{\ln 2}{4.0 \times 10^{-5}}\) [M1] \(= 17\,300\) h [A1]
Q: [6 marks] ★★ A system has a power supply (\(R = 0.99\)) in series with two computers (each \(R = 0.92\)) in parallel, then an actuator (\(R = 0.97\)). (a) Calculate the system reliability. (b) Explain why adding a third computer would help very little.
H: Combine the parallel pair first.
H: Compare \(1 - 0.08^2\) with \(1 - 0.08^3\).
A: (a) Computers: \(1 - 0.08^2 = 0.9936\) [M1] [A1]
\(R = 0.99 \times 0.9936 \times 0.97\) [M1] \(= 0.954\) [A1]
(b) The pair is already 0.9936, so a third only raises it to 0.9995 [B1]; the series parts, the actuator and the supply, now limit the system. [B1]
Q: [5 marks] ★★ In a year, a gas heater leaks with probability 0.03. The alarm sensor fails with probability 0.04 and the alarm sounder with probability 0.02. Harm can happen only if there is a leak and the alarm does not work. (a) Calculate the probability that the alarm does not work. (b) Calculate the probability of an undetected leak. (c) State the gate used for each step.
A: (a) \(1 - 0.96 \times 0.98\) [M1] \(= 0.0592\) [A1]
(b) \(0.03 \times 0.0592\) [M1] \(= 0.00178\) [A1]
(c) OR for the alarm, AND for the top event. [B1]
Q: [5 marks] ★★ A conveyor has an MTBF of 450 h. A repair takes 6 h on average. (a) Calculate its availability. (b) Keeping spare parts on the shelf would cut the repair time to 2 h. Calculate the new availability and the extra hours of work gained in 4000 h of planned running.
A: (a) \(A = \dfrac{450}{450 + 6}\) [M1] \(= 0.987\) [A1]
(b) \(A = \dfrac{450}{452} = 0.996\) [A1]
Gain \(= (0.99558 - 0.98684) \times 4000\) [M1] \(= 35\) h [A1]
Q: [6 marks] ★★ Explain, using one case study, how a change or a removed protection can cause an accident, and what an engineer should do about it.
A: Hyatt Regency: the single hanger rod was changed to two offset rods. [B1]
This doubled the load on the fourth-floor beam connection [B1], which was already below the code requirement. [B1]
The change was approved without the calculation. [B1]
Any change must be checked as a new design [B1], with a fresh free-body diagram and approval by someone who understands the original. [B1]
Q: [7 marks] ★★★ A lifting frame at a school uses a single hydraulic jack. A company proposes adding protection. (a) Give one redundant measure, one fail-safe feature and one interlock, each described for this frame. (b) Explain why a second jack fed from the same pump is not fully redundant.
H: Think of something mechanical that holds the load if the oil is lost.
A: (a) Redundancy: a second independent support or safety chain. [B1]
Fail-safe: a check valve (a one-way valve, the non-return valve of [Fluid mechanics](#eng.fluids)) that holds the load if a hose bursts, or a mechanical ratchet lock that engages without power. [B1] [B1] (one for the feature, one for why it is safe: the load is held when something fails)
Interlock: the pump cannot run unless the frame's guard or stabiliser legs are in place. [B1] [B1] (one for the device, one for what it prevents)
(b) A failure of the shared pump or oil supply affects both jacks [B1]: a common-cause failure. [B1]
Q: [8 marks] ★★★ A city plans to use an AI system on street cameras to adjust traffic lights. Discuss the ethical responsibilities of the engineers who design it.
H: Use at least three of the principles, linked to this system.
H: Include a failure mode and what the system should then do.
A: Safety: lights must never show green to crossing flows, so a hardware interlock independent of the AI is needed. [B1] [B1]
Data: camera images of people need protection and a clear purpose, respecting privacy. [B1]
Inclusion: detection must work for wheelchair users, children and people in all lighting, or some will be made to wait or be endangered. [B1] [B1]
Honesty and communication: publish what the system can and cannot do, and its uncertainty. [B1]
Future: plan for misuse, monitoring and a way to switch back to fixed timings. [B1]
Judgement: acceptable only with independent safety interlocks, testing across users and public reporting. [B1]
:::

:::try Stretch for A*
Q: [7 marks] ★★★ A system needs at least 2 of 3 identical sensors to agree (2-out-of-3 voting). Each has reliability \(p\) and the voter is perfect. (a) Show that \(R = 3p^2 - 2p^3\). (b) Find the values of \(p\) for which this is more reliable than a single sensor. (c) Calculate \(R\) for \(p = 0.9\) and compare with all three in series.
H: The system works if exactly two work, or all three.
H: For (b), solve \(3p^2 - 2p^3 > p\) and factorise.
A: (a) Exactly two: \(3p^2(1 - p)\); all three: \(p^3\) [M1]
\(R = 3p^2 - 3p^3 + p^3 = 3p^2 - 2p^3\) [A1]
(b) \(3p^2 - 2p^3 - p = -p(2p^2 - 3p + 1) = -p(2p - 1)(p - 1)\) [M1]
This is positive for \(0.5 < p < 1\) [A1], so voting helps only if each sensor is right more often than not.
(c) \(3 \times 0.81 - 2 \times 0.729 = 0.972\) [M1] [A1]
In series: \(0.9^3 = 0.729\) [B1]
Q: [6 marks] ★★★ A single component has a failure rate \(\lambda\). Two such components are used in parallel. (a) Show that the reliability is \(R = 2e^{-\lambda t} - e^{-2\lambda t}\). (b) Find, in terms of \(1/\lambda\), the time at which \(R = 0.90\). (c) Compare it with a single component.
H: Put \(u = e^{-\lambda t}\) and solve a quadratic.
A: (a) \(R = 1 - (1 - e^{-\lambda t})^2 = 2e^{-\lambda t} - e^{-2\lambda t}\) [M1] [A1]
(b) \(1 - (1 - u)^2 = 0.9\) gives \(1 - u = \sqrt{0.1}\), so \(u = 0.684\) [M1], \(t = -\ln(0.684)/\lambda = 0.380/\lambda\) [A1]
(c) A single one reaches 0.90 at \(t = 0.105/\lambda\) [M1], so the pair lasts about 3.6 times longer before reaching that risk. [A1]
:::

:::quiz
? Which is a hazard rather than a risk?
+ an unguarded rotating shaft
- a likely cut to the hand
- a one-in-a-thousand chance of a burn
- the chance that a worker is injured
> A hazard is the thing that can harm. The others describe likelihood and harm.

? In the hierarchy of control, which is the most effective?
- giving every worker ear defenders
- putting up warning signs
+ removing the noisy process altogether
- limiting the time spent nearby
> Elimination removes the hazard, so nothing depends on anyone behaving correctly.

? A part has an MTBF of 10 000 h and a constant failure rate. The chance it survives 10 000 h is about
- 0.50
- 0.90
- 1.00
+ 0.37
> R = e^(−1) = 0.368. MTBF is not a guaranteed life.

? Two parts, each with R = 0.8, are connected in series. The system reliability is
- 0.96
+ 0.64
- 0.80
- 1.60
> Series reliabilities multiply: 0.8 × 0.8. 0.96 would be the parallel value.

? Why can two identical pumps fed by one power supply fail together?
- parallel reliabilities always fail together
- identical pumps must be wired in series
+ the shared supply is a common cause of failure
- redundancy only works with three or more
> Redundancy assumes independent failures. A shared part breaks that.

? In an FMEA, what does a high detection score D mean?
- the fault is very likely to happen
+ the fault is unlikely to be noticed
- the fault has a very severe effect
- the fault is easy to detect early
> D is scored so that 10 means almost certainly not detected.

? An AND gate in a fault tree joins two independent events of probability 0.1 and 0.2. The output probability is
- 0.30
- 0.28
+ 0.02
- 0.15
> Both must happen: 0.1 × 0.2. 0.28 is the OR result.

? Which is a legal duty of an employee, rather than of the employer?
- providing machines that are safe to use
- paying for the protective equipment needed
+ telling the employer about a serious danger
- carrying out the workplace risk assessment
> Employees take care, use what is provided as trained and report dangers. Safe machines, free PPE and risk assessments are the employer's duties.

? A valve on a fuel line closes when its power is lost. This is an example of
- defence in depth
- a safety factor
- redundancy
+ fail-safe design
> The failure leads to the safe state.
:::

:::checklist What you can now do
- [ ] I can tell hazard from risk and carry out a risk assessment with the five HSE steps, and explain ALARP.
- [ ] I can apply the hierarchy of control to a situation, and explain why PPE comes last.
- [ ] I can say what health and safety law asks of employers and employees, including COSHH, PPE and machine maintenance, and explain product warnings, ratings, UKCA and CE marks and warranties.
- [ ] I can use \(R = e^{-\lambda t}\), MTBF, availability and series and parallel rules, and spot common-cause failure.
- [ ] I can carry out a simple FMEA with risk priority numbers and calculate a fault tree with AND and OR gates.
- [ ] I can explain redundancy, fail-safe, interlocks, safety factors and defence in depth with examples.
- [ ] I can discuss sourcing, fair trade, globalisation, distribution, planned obsolescence, inclusivity and environmental responsibility, and reach a judgement.
- [ ] I can apply the principles of engineering ethics to a case.
:::

## Limits of the model

- \(R = e^{-\lambda t}\) holds only for a constant failure rate. Wear-out, fatigue and ageing need other models, such as the Weibull distribution in first-year reliability.
- Failure probabilities are often estimates with large uncertainty, so a fault-tree result shows where to act more than it gives an exact number.
- Fault trees and FMEA only find what someone thinks of. People, software and organisations fail in ways the boxes do not capture.

:::recap
- A hazard can harm; a risk is how likely and how bad. Five steps: identify, assess, control, record, review. Reduce risk ALARP.
- Control from the top: eliminate, substitute, engineer, administer, then PPE.
- \(R = e^{-\lambda t}\), \(MTBF = 1/\lambda\); at the MTBF only 37% survive.
- Series: multiply. Parallel: one minus the product of the failures. Common causes limit redundancy.
- FMEA: \(RPN = S \times O \times D\), act on high severity first. Fault tree: AND multiplies, OR combines.
- Design with redundancy, fail-safe states, interlocks, safety factors and layers of defence.
- Cases: Hyatt (an unchecked change doubled a load), Quebec (buckling and ignored warnings), Therac-25 (software without interlocks), Comet (fatigue). "Human error" is never the whole story.
- Law: employers make work safe so far as is reasonably practicable (Health and Safety at Work Act, COSHH, free PPE, maintained machines); employees take care, use what is provided and report faults. Products carry warnings, ratings, UKCA or CE marks and warranties.
- Sourcing, fair trade (the ETI Base Code), globalisation, distribution, obsolescence, inclusion and environment are design responsibilities.
- Five ethical principles: honesty; responsibility to society; accuracy; leadership and communication; responsibility for the future.
:::

:::links
- read: [Risk assessment](https://www.hse.gov.uk/simple-health-safety/risk/index.htm) · HSE · the official guide to the five steps
- practise: [Risk assessment examples and template](https://www.hse.gov.uk/simple-health-safety/risk/risk-assessment-template-and-examples.htm) · HSE · fill one in for your own workshop
- watch: [Accident investigation videos](https://www.csb.gov/videos/) · US Chemical Safety Board · clear reconstructions of real failures
- read: [Ethical principles](https://www.engc.org.uk/resources-and-guidance/guidance-for-the-profession/ethical-principles) · Engineering Council · the full statement
- read: [Engineering ethics](https://raeng.org.uk/ethics) · Royal Academy of Engineering · cases and guidance
- read: [Rail accident reports](https://www.gov.uk/raib-reports) · RAIB · how investigators find causes, not someone to blame

Links checked 23 December 2026.
:::

Next: [Your own engineering project](#eng.project)

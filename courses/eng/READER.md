# READER: what each chapter teaches, in course order

## eng.maths
Taught: engineer's loop (sketch, model, calculate, check, decide); vector/scalar, components, resultant, choosing axes on a slope; rate and accumulation; exponential approach, time constant tau (63/86/95/98/99%), log and log-log straightening; 2x2 matrix solution and determinant; first-order form tau y' + y = K; complex numbers with j as rotating arrows, r angle theta; linearisation and small-angle/(1+x)^n approximations; trapezium rule; Euler steps; [M1][A1][B1] marks, try/Spot-the-error format.
Assumed: AS trigonometry, logs, ln and e^x, differentiation and integration of powers, radians, basic mechanics (weight mg, friction, normal force); matrix-times-column and separation of variables are used without being shown.

## eng.units
Taught: SI base and derived units, N m for torque, prefixes and engineering notation, unit conversion (areas, volumes, rev/min, kWh, bar), 1 MPa = 1 N/mm^2, gauge/absolute pressure, P = T omega, N-mm-MPa set, dimensions and dimensional analysis, Reynolds number and similarity, drag F = 1/2 C_D rho v^2 A, uncertainty rules, Fermi estimates, square-cube law.
Assumed: AS uncertainty, density, energy/power, Young modulus, stress = F/A, specific heat capacity.

## eng.drawings
Taught: orthographic views, first/third angle and symbols, isometric sketching, line types, sections and hatching, scales, datums, dimensioning rules, title block, tolerance and limits of size, clearance/transition/interference fits, hole basis, worst-case and RSS stack-up, Ra, geometric tolerance symbols and feature control frame, block/flow/circuit diagrams, CAD terms.
Assumed: series circuit V = IR, variance and standard deviation (linked), thermal expansion (given by hint in a stretch question).

## eng.statics
Taught: equilibrium, rigid body, moment by distance and by components, line of action, couple, moving a force, free-body diagram, supports (roller, pin, fixed, cable, smooth, rough), three equations, two- and three-force members, pin reactions H and V, tie, centroid of composite shapes, distributed-load resultant, friction and angle of friction, slide or topple, wedges, determinate/indeterminate/mechanism, tipping.
Assumed: weight, Newton's laws, hydrostatic pressure rho g h, sine rule.

## eng.trusses
Taught: truss, member, joint, triangulation, pin-jointed model, tie, strut, count m + r = 2j, method of joints (tension positive), zero-force members, method of sections, chords and web, chord force M/h, shear in diagonals, superposition, Warren/Pratt/Howe, sizing from A = F/stress and safe compressive loads, frames.
Assumed: stress = F/A (AS), differentiation in a stretch question.

## eng.stress
Taught: normal stress and strain, Young modulus, extension FL/AE, stiffness AE/L, yield stress, tensile strength, safety factor, allowable stress, sizing, shear stress single and double shear, bearing stress, bolted joint checks, Poisson's ratio, shear strain and modulus, E = 2G(1+nu), thermal strain and stress, compatibility, two-material bars, thin cylinders hoop and longitudinal, stresses on a slanting plane, stress concentration Kt, nominal stress, fillet, fatigue (named).
Assumed: AS deformation of solids, sin 2theta identity, density and self-weight.

## eng.beams
Taught: beam, simply supported, cantilever, overhanging, point load, UDL, reactions, shear force V and bending moment M, sign convention (sagging positive), SFD and BMD, dV/dx = -w, dM/dx = V, area rule, point of contraflexure, standard maxima table, superposition, moving load, safe bending moment; statically indeterminate beams (named).
Assumed: moments, differentiation including second derivative.

## eng.bending
Taught: neutral surface and axis, radius of curvature, sigma/y = M/I = E/R, second moment of area I (rectangle, circle, tube, box), section modulus Z, parallel-axis theorem, composite sections, universal beam tables, design for strength (load factor) then deflection (span/360) then shear, flexural rigidity EI, EI delta'' = -M, standard deflections, superposition, Macaulay brackets, efficient shapes (I, tube, sandwich), combined N/A +- M/Z, eccentricity, shear stress VA'y/(Ib), 1.5V/A, web shear V/(Dt), propped cantilever (stretch).
Assumed: integration and differentiation (linked), a simple second-order equation, quadratics, cosine of small slopes; flange and web words.

## eng.torsion
Taught: torque on a shaft, angle of twist, tau/r = T/J = G theta/L, polar second moment J, torque diagram for several torques, bolted coupling, stress concentration in shafts and fillets, P = T omega sizing, solid against hollow, helical spring stiffness Gd^4/(8nD^3), buckling, strut, Euler load, effective length factor K, radius of gyration, slenderness, critical stress, Rankine, torque with bending, eccentric compression.
Assumed: rad/s (linked), simple harmonic equation (linked), thermal stress E alpha dT.

## eng.materials
Taught: material families, alloy, polymer, ceramic, composite, tensile test, engineering and true stress, yield, tensile strength, elongation, necking, 0.2% proof stress, resilience, toughness, stiffness/strength/ductility/malleability/hardness, hardness tests, grains, dislocations, strengthening and heat treatments, carbon steels, thermoplastic/thermoset/elastomer, glass transition, creep (named), ceramics, timber, fibre composites and rule of mixtures, smart materials, corrosion and protection.
Assumed: metallic, ionic and covalent bonding (linked), polymer chains (linked), Young modulus.

## eng.selection
Taught: function, constraint, objective, free variable, screening, performance index, specific stiffness and strength, the six indices (tie, square beam, panel; stiffness and strength), governing constraint, shape effect, log-log selection charts and lines, cost index, embodied carbon, carbon per job, recycling, weighted decision matrix.
Assumed: log laws and log axes, I and Z, deflection formulas, densities of the materials, fracture toughness K_IC.

## eng.failure
Taught: failure modes, ductile and brittle fracture, Charpy impact energy, ductile-to-brittle transition, stress intensity K = Y sigma sqrt(pi a), fracture toughness K_IC, critical crack size, leak before break, fatigue, stress amplitude, mean, range, R, S-N curve, fatigue limit, Goodman line, Miner's rule, beach marks, safe life / damage tolerant / fail safe, inspection interval, creep and homologous temperature, creep stages, corrosion and wear, NDT methods.
Assumed: K_t, hoop stress pr/t, kelvin.

## eng.dynamics
Taught: free-body and mass x acceleration diagrams, connected bodies, pulleys with friction, lifts and counterweights, work, momentum, impulse, energy against momentum methods, tractive force, rolling resistance, drag, vehicle power and efficiency, grip or power limit, stopping distance, regenerative braking, average impact force, crumple zones, terminal velocity, step-by-step method, first-order solution with time constant, tanh solution.
Assumed: suvat, Newton's laws, friction, logs and exponentials, chain and quotient rules.

## eng.rotation
Taught: omega, alpha, rotational equations of motion, mass moment of inertia I_m of standard shapes, parallel axes, T = I_m alpha, rotational work, power, energy, rolling and slip, angular momentum and impulse, clutch, flywheel, turning-moment diagram, fluctuation of energy, coefficient of speed fluctuation, rim hoop stress rho v^2, gear ratio n, reflected inertia, load torque through a gearbox, inertia matching, static balance with mr vectors.
Assumed: circular motion, centre of mass, centripetal force, vectors, calculus.

## eng.mechanics
Taught: machine, mechanism, four types of motion, effort and load, MA, VR, efficiency, levers, pulleys, ramp, screw and self-locking, gear trains, idler, compound, module, pitch circle, worm, rack and pinion, chains, timing belts, epicyclic, belt tensions and wrap angle, cams and followers, simple harmonic cam motion, slider-crank, TDC/BDC, four-bar and Grashof, bearings and L10 life, lubrication, couplings, pneumatic cylinders.
Assumed: moments, work and power, torque and omega, cosine rule, ln and e^x, binomial series (linked).

## eng.vibrations
Taught: mass-spring-damper model and m x'' + c x' + k x = F, dot notation, stiffness of rods and beams, springs in series and parallel, equivalent stiffness through a lever, natural frequency omega_n and f_n (also from static deflection), drop/knock response, damping coefficient c, critical damping, damping ratio zeta, damped frequency, logarithmic decrement, frequency ratio r, magnification M and phase lag, resonance, rotating out of balance, critical speed, transmissibility and isolation (r > root 2), base excitation, tuned mass damper, degrees of freedom, diagnosing from vibration peaks.
Assumed: SHM and resonance in words, second-order auxiliary equation (linked), complex exponentials with j for one proof, deflection formulas and I from bending.

## eng.fluids
Taught: fluid, pressure, Pascal and hydraulic force, p = p_atm + rho g h, gauge and absolute pressure, head, barometer, manometer, force and centre of pressure on flat submerged surfaces, Archimedes, draught, floating stability (B, G, M, GM, BM = b^2/12d), steady flow, streamline, volume and mass flow rate, continuity, Bernoulli and its conditions, static/dynamic/total pressure, Venturi and orifice meters with C_d, cavitation, Pitot-static tube, Torricelli and drain time, wing lift.
Assumed: density, upthrust, gas pressure, moments, integration, separating variables, second moment of area and parallel axes.

## eng.flow
Taught: viscosity (dynamic, kinematic), Newton's law tau = mu du/dy, no slip, laminar/turbulent and pipe Reynolds limits, head loss, Darcy-Weisbach and Darcy f (64/Re, Haaland, roughness, Moody chart), iteration for flow, hydraulic diameter, loss coefficient K, system head, pipes in series and parallel, extended Bernoulli, pump head and power and efficiency, cavitation at pump inlet, pump and system curves, operating point, pump speed laws, momentum equation for jets and bends, boundary layer, separation, wake, friction and pressure drag, C_D and C_L, stall, terminal velocity, Stokes' law, dynamic similarity and model scaling.
Assumed: Bernoulli and continuity, Reynolds number and dimensionless groups, momentum and Newton's laws, base-10 logs, integration.

## eng.thermo
Taught: system, boundary, closed/open (control volume), property, state, process, cycle, specific/extensive/intensive, pV = mRT and specific gas constant, internal energy, first law dU = Q - W, boundary work as area on a p-V diagram, reversible/irreversible, c_v, c_p, gamma, constant V, constant p, isothermal, adiabatic and polytropic processes, flow work, specific enthalpy, steady-flow energy equation, turbine, compressor, nozzle, heater, throttle, heat exchanger balance, isentropic efficiency, second law, heat engine and heat pump, thermal and Carnot efficiency, entropy (dS = Q/T).
Assumed: temperature, specific heat capacity, moles, ln and integration, fluid density and speed from eng.fluids.

## eng.cycles
Taught: cycle, net work as loop area, four-stroke and two-stroke, TDC/BDC, compression ratio, swept and clearance volume, air-standard Otto and Diesel cycles (cut-off ratio), mean effective pressure, knock, indicator diagram and pumping loop, indicated/brake/friction power, thermal/mechanical/overall efficiency, calorific value, specific fuel consumption, Sankey diagram, Brayton cycle, pressure ratio, back work ratio, regenerator and effectiveness, intercooling, reheat, jet thrust, T-s diagram and mean temperatures, Rankine cycle with enthalpies, wet steam and dryness fraction, combined cycle, CHP, refrigerator and heat pump cycle, COP and Carnot limits.
Assumed: first law, the four processes, SFEE, isentropic efficiency, second law and entropy, torque and power, latent heat.

## eng.heat
Taught: conduction, convection, radiation, heat flux, conductivity, Fourier's law, thermal resistance (series, parallel, thermal bridge), heat transfer coefficient, U-value and surface resistances, temperatures through a wall, dew point and condensation, black body, emissivity, Stefan-Boltzmann, radiation coefficient and parallel surfaces, cylindrical resistance and critical radius, lumped cooling, time constant, Biot number, heat exchangers (parallel, counter-flow, heat capacity rate, LMTD), junction temperature and heat sinks.
Assumed: temperature and kelvin, specific heat capacity, power and kWh, resistors in series and parallel, exponential decay, geometric series, separating variables.

## eng.energy
Taught: power against energy, capacity, load factor, UK generation mix, wind power (Betz limit, power coefficient, cut-in/rated/cut-out), hydro, solar irradiance and kWp, comparing sources (dispatchable/variable, life-cycle carbon), levelised cost, transmission losses, grid balance, frequency, inertia and RoCoF, demand response, storage (round trip, C-rate, pumped hydro, batteries, hydrogen, heat), operational and embodied carbon, carbon payback, life-cycle assessment and functional unit, circular economy, waste hierarchy, design for disassembly, testing claims.
Assumed: work, power and efficiency, kinetic and potential energy, Bernoulli and momentum, V = IR and P = VI, heat pump COP, CO2e (from selection), mass moment of inertia.

## eng.electrical
Taught: node, branch, loop, reference node, conventional current, KCL, KVL, series and parallel (R1 || R2), node voltage method, loop (mesh) currents, superposition, Thevenin and Norton, e.m.f. and internal/output resistance, loading error, maximum power transfer, E24, tolerance, power rating, capacitors in series and parallel, energy (1/2)CV^2, RC charge and discharge, inductor v = L di/dt, (1/2)LI^2, tau = L/R, flyback diode.
Assumed: A Level d.c. circuits and capacitance, exponentials, integration and separating variables, quotient rule; "relay", "zener", "reverse biased", "microcontroller", logic "high".

## eng.acpower
Taught: peak, rms, angular frequency, phase, lead and lag, oscilloscope reading, phasor, reactance X_L and X_C, impedance, complex impedance with j, series RLC, resonance, Q, bandwidth, dynamic resistance, low-pass divider and cut-off frequency, real/reactive/apparent power, power factor and correction, complex power, conjugate match, three-phase, star and delta, line and phase values, neutral, earthing, fuse, circuit breaker, RCD.
Assumed: rms from physics, complex numbers (linked), inductors and capacitors, trig identities; "ripple", "trimmer".

## eng.motors
Taught: transformer ratios, reflected impedance, e.m.f. equation, copper/eddy/hysteresis losses, efficiency, open- and short-circuit tests, d.c. motor (T = KI, E = K omega, V = E + IR), commutator, back e.m.f., torque-speed line, stall and no load, operating point, starting, mechanical and thermal time constants, motor and gearbox choice, synchronous speed, slip, induction motor, brushed/brushless/stepper/servo, PWM, duty cycle, H-bridge, generator, regenerative braking.
Assumed: force on a current, Faraday and Lenz, torque and power, three-phase power, thermal resistance; "saturation", "ferrite", "stator", "rectify", "Hall sensor".

## eng.electronics
Taught: semiconductor, doping, p-n junction, forward and reverse bias, diode, LED, zener, photodiode, npn transistor switch (h_FE, saturation, five-times rule), LDR, thermistor divider, MOSFET switch (threshold, g_M, r_DS(on)), relay, flyback diode, half- and full-wave rectification, ripple V_r = I/(fC), zener and series regulators, line and load regulation, thyristor, triac, phase control, emitter and source followers, push-pull, crossover distortion.
Assumed: potential dividers, capacitors, thermal resistance, reactance, complex j, integration of sin^2; "pnp", "lux", "class B".

## eng.opamps
Taught: op-amp, comparator, negative feedback and golden rules, virtual earth, inverting, non-inverting, follower/buffer, summing, difference and instrumentation amplifiers, common mode, strain gauge and bridges, saturation and clipping, bandwidth and gain-bandwidth product, offset, slew rate, Schmitt trigger and hysteresis, decibels, CMRR, RC and active filters, break frequency, Bode plot, tuned amplifier.
Assumed: node analysis, reactance and j, logarithms, strain; "debounce", "passband".

## eng.signals
Taught: analogue and digital, regeneration, spectrum, harmonics, bandwidth, sampling theorem, Nyquist frequency, aliasing and anti-aliasing filter, sample-and-hold, quantisation, resolution, SNR 6.02n + 1.76, data rate, DAC, flash and digital-ramp ADC, communication chain, attenuation in dB, repeaters, AM, FM, FDM, TDM, PCM, PISO/SIPO, optical fibre, dispersion, RFID, NFC, Bluetooth, Wi-Fi.
Assumed: waves, logarithms, binary numbers, total internal reflection, op-amp circuits.

## eng.digital
Taught: logic levels, noise margin, sourcing and sinking, pull-up and pull-down, active low, propagation delay, glitch, decoupling, combinational design to NAND, don't cares, contact bounce and debouncing, 555 monostable and astable, SR latch, D-type flip-flop, divide by two, ripple, synchronous, ring and Johnson counters, modulus, seven-segment and decoder, shift registers, state diagram and unused states, hexadecimal, BCD, Gray code.
Assumed: gates, truth tables, Boolean algebra, Karnaugh maps, flip-flops (linked computer science), RC charging, transistor switch; "CMOS", "TTL", "crystal", the exclusive-OR symbol.

## eng.micro
Taught: microcontroller, CPU, clock, flash/SRAM/EEPROM, volatile, ports, timers, serial links (UART, I2C, SPI, baud), reset, watchdog, pull-up/down, floating input, flowchart symbols, trace table, Arduino C (setup/loop, pinMode, digital/analog read and write, functions, for, millis), 10-bit ADC reading, PWM, debouncing, polling, interrupts and ISR, PIC assembler (TRIS, banks, ten instructions, delay loops, prescaler), state machines and transition tables, embedded networks and security, fail-safe rules.
Assumed: variables, if and loops, binary and hex, LED and transistor circuits, PWM idea.

## eng.sensors
Taught: measurement chain, sensor, transducer, signal conditioning, range, sensitivity, resolution, accuracy, precision, linearity, hysteresis, response time, calibration, least-squares line, sensor types (thermistor, Pt100, thermocouple, LDR, photodiode, potentiometer, Hall, load cell, piezoelectric, ultrasonic), best divider resistor, self-heating, strain-gauge quarter/half/full bridges, dummy gauge, offset-and-gain matching, error budget (root sum of squares), averaging, RC filtering, slotted discs, quadrature, Gray code discs, actuators, pneumatic cylinders and 5/2 valve.
Assumed: potential divider, least squares and variance (linked), op-amp amplifiers, strain and Young modulus, rms-style integration, gas law at constant temperature.

## eng.control
Taught: open and closed loop, setpoint, error, controller, plant, sensor, disturbance, block reduction CG/(1+CGH), loop gain, sensitivity of a loop, on-off with hysteresis, thermal plant model, first-order plant and step test, P, I, D and PID control, steady-state error, rise/overshoot/settling time, second-order formulas, dead time, instability, ultimate gain and period, Ziegler-Nichols, stability condition bc > ad, digital PID and anti-windup.
Assumed: differential equations, integration, damping ratio and natural frequency, phase lag, motors, microcontroller programs.

## eng.design
Taught: design brief, iterative design (explore, create, evaluate), stakeholder, research methods, SWOT, measurable specification, anthropometrics, ergonomics, percentiles, inclusive design, morphological chart, annotated sketches, looks-like and works-like models, CAD/CAE/FEA, weighted decision matrix and sensitivity, user-centred design, systems thinking, critical path and float, scrum, six sigma, intellectual property, product life cycle, enterprise and innovation.
Assumed: tolerances, constraints and objectives, moments and tipping, normal distribution, lead and efficiency of screws.

## eng.manufacturing
Taught: process families, sand/die/investment casting, draft, sprue/runner/riser/core, Chvorinov modulus, forging, rolling, extrusion, pressing, bending, punching force, neutral line and bend allowance, injection/blow/compression/rotational moulding, vacuum forming, clamp force, turning, milling, drilling, grinding, cutting speed and time, laser/plasma/water-jet cutting, welding, brazing, soldering, adhesives, fasteners, HAZ, additive manufacturing, composite and wood processes, PCB and SMT reflow, CNC, CAM, G-code, robots, jigs, fixtures, formers, fixed/variable cost and break-even, Taylor tool life (stretch).
Assumed: materials, tolerances, shear strength, projected area, tooling, volume fraction, recrystallisation, differentiation in a stretch question.

## eng.what
Taught: engineering, constraint, science/engineering/craft, the eight branches, technician and chartered engineer, job stages (need to end of life), specification, CAD, the engineer's loop, model, estimate, moment balance on a bracket, gear ratio from teeth, counterweight, efficiency, teamwork, five ethical principles.
Assumed: GCSE maths and science (weight, moments, density, power, efficiency); [M1][A1][B1] codes, chainring/sprocket, stress analysis, fatigue.

## eng.routes
Taught: qualification levels 3 to 7, A Levels, H404, Eduqas Electronics, BTEC AAQ, T and V Levels, apprenticeships, BEng, MEng, foundation year, degree apprenticeship, HNC, HND, EngTech/IEng/CEng, accredited degree.
Assumed: GCSE; UCAS, foundation degree, thermofluids.

## eng.quality
Taught: QC, QA, TQM, cost of quality, standards and ISO 9001, resolution, calibration, vernier, micrometer, go/no-go gauges, NDT, acceptance sampling, common and special causes, specification limits, rejects from the normal curve, C_p and C_pk, control charts and signals, one-off/batch/mass/cellular, lean and seven wastes, JIT and kanban, takt time, cycle time, bottleneck, capacity, utilisation, work in progress, unit cost, contribution and break-even.
Assumed: normal distribution and Phi, sampling variance, independent probability (linked); binomial and geometric mean 1/p (not linked).

## eng.safety
Taught: hazard, risk, five-step risk assessment, ALARP, risk matrix, hierarchy of control, PPE, reliability, failure rate, bathtub curve, R = exp(-lambda t), MTBF, MTTR, availability, series and parallel systems, common-cause failure, FMEA and RPN, fault trees, AND/OR, cut sets, redundancy, fail-safe, interlock, defence in depth, case studies, sourcing, planned obsolescence, inclusivity, five ethical principles.
Assumed: independent probability, exponentials and logs, safety factor, separating variables.

## eng.project
Taught: project choice and success criteria, ten-week plan and check points, logbook, independent/dependent/control variables, uncertainty of readings, repeats and combined percentage uncertainty, percentage difference, fault-finding, six project ideas, report, referencing, poster, interview account, EPQ.
Assumed: weighted decision matrix, cantilever deflection, I = bd^3/12, log plots, time constant, PID terms; UCAS.

## eng.university
Taught: two-year plan, UCAS choices, offers, firm and insurance, Extra, Clearing, personal statement questions, ESAT modules and marking, interview method, six worked interview problems, degree apprenticeship selection, STAR, portfolio.
Assumed: stress, impact energy, beam moments, Betz limit, quotient rule, hoop stress, section modulus, drain equation; overhang deflection formula, fixed-end moment wL^2/12, TARA/ENGAA/NSAA.

## eng.problems
Taught: mixed-problem routine (draw, list, name the principle, count unknowns, estimate), checks by units, size, dependence and second route, working backwards, choosing from stock sizes, chain pull of a swing T = mg(3 - 2 cos theta0), beam natural frequency f = (pi/2) sqrt(EI/(m L^4)) (quoted), zero-force members as braces, design decision with its worst assumption.
Assumed: statics to manufacturing as taught in earlier chapters; tensile strength of grey cast iron (250 MPa) in C4; "keyway".

## eng.problems2
Taught: system problems as a chain (units at the joins, backwards then forwards), energy balance, limit and sensitivity checks, worst cases that pull opposite ways, resolution against accuracy, heat pump break-even price ratio, Legionella and 60 C hot-water storage.
Assumed: fluids to control as taught in earlier chapters; an ADC rounding down.

## eng.exam.esat
Taught: ESAT format, modules, timing and marking, three passes, no-calculator skills (cancelling, powers of ten, surds, difference of two squares, estimating, exact trig values, squares, percentages, prefixes), seven multiple-choice methods, content lists for Mathematics 1, Mathematics 2 and Physics, eight-week plan, error list.
Assumed: GCSE maths and physics, AS pure maths (linked); "access arrangements", "bursary".

## eng.overview
Taught: what the course is for and its exams (H404, Eduqas Electronics, BTEC, T Levels, ESAT), how a chapter works, [M1][A1][B1], needs-first map, study paths, the engineer's loop, study habits, course conventions (listed for later).
Assumed: PIC, ESAT, BTEC AAQ named without expansion; beam, first-law and op-amp conventions quoted before their chapters.

## eng.exam.design
Taught: H404 paper format, command words, identify-and-justify, explain chains, calculation layout, arcs and chords, histogram mean, percentiles, annotated sketches, flowchart patterns and tracing, levels-marked answers, Resource Booklet method, pacing, revision map.
Assumed: design, manufacturing, mechanisms, micro and quality chapters; ratchet, pawl and freewheel (not taught).

## eng.exam.electronics
Taught: Eduqas components, QER, Data Booklet contents and what to learn by heart, design-choose-check with E24, timing diagrams, Karnaugh and NAND habits, transfer characteristics, assembler question types, pacing, revision map.
Assumed: electronics, op-amp, digital, signals, AC and micro chapters; the instructions clrf and xorwf (not taught).

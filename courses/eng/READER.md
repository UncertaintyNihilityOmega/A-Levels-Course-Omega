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

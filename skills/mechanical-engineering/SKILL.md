---
name: mechanical-engineering
description: "Solve mechanical engineering hand calculations: statics, stress/strain, beam bending and deflection, factor of safety, column buckling, bolt preload/torque, gear ratios and pressure vessels. Use when asked to size a beam, shaft or bolt, find stress or deflection, or check if a part is strong enough. Not for stamped safety-critical design (licensed engineer/FEA) or CAD modelling (use parametric CAD skills)."
---

# Mechanical Engineering

Source: Nocetic/flowly mechanical-engineering (GitHub, text recovery Dec 2026). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for first-order sizing and sanity checks with shown work and a factor of safety.
Not for safety-critical, fatigue, dynamic or code-governed final design: flag that a
licensed engineer and/or FEA is required. Not a CAD tool.

## Core loop: stress vs strength vs factor of safety
- Get the load path right first: free-body diagram, reactions, worst load case.
- Axial stress sigma = F/A. Strain epsilon = deltaL/L. Hooke: sigma = E*epsilon.
- Factor of safety FoS = strength / applied stress (yield for ductile parts,
  ultimate where brittle fracture governs). Never report a bare stress.
- Keep units consistent: SI (N, m, Pa) or deliberate mm/MPa (1 MPa = 1 N/mm2).
- State material, assumed yield/ultimate, load uncertainty and FoS target.

## Beam bending
- Bending stress sigma = M*c/I, c = distance to outer fibre, I = second moment.
- Rectangular section: I = b*h^3/12, section modulus Z = b*h^2/6, sigma = M/Z.
- Cantilever end load: deflection delta = P*L^3/(3*E*I), M_max = P*L.
- Simply supported centre load: delta = P*L^3/(48*E*I), M_max = P*L/4.
- Simply supported uniform load w: M_max = w*L^2/8,
  delta_max = 5*w*L^4/(384*E*I).
- Check shear too for short deep beams; check deflection limits (e.g. L/250)
  separately from strength: stiffness often governs.

## Columns and buckling
- Euler critical load P_cr = pi^2*E*I/(K*L)^2; K depends on end conditions
  (pinned-pinned 1.0, fixed-free 2.0, fixed-fixed 0.5).
- Valid only for slender columns: check slenderness KL/r, r = sqrt(I/A).
- Short columns yield before buckling; use Johnson parabola in between.

## Fasteners
- Bolt preload from torque T approx K*F*d, K about 0.2 dry steel (varies with
  lubrication/finish), so F approx T/(K*d).
- Tensile stress area for metric coarse threads from standard tables.
- Check bolt proof load, joint separation, gasket/clamp load and fatigue if cyclic.
- Torque scatter is large (+/-25%): design preload with margin both ways.

## Gears and rotating power
- Ratio i = N_out/N_in (teeth); speed_out = speed_in/i; torque_out = torque_in*i*eta.
- Power P = T*omega, omega = RPM*2*pi/60. Power is conserved minus losses.
- Pitch diameter d = module*N; centre distance a = m*(N1+N2)/2.
- Tangential tooth load W_t = 2*T/d; Lewis bending check sigma = W_t/(F*m*Y).

## Pressure vessels (thin wall)
- Hoop stress sigma_h = p*r/t; longitudinal sigma_l = p*r/(2*t).
- Valid for t/r < 0.1. Code design (ASME VIII) needs corrosion allowance,
  weld efficiency and inspection class: hand calc is a check only.

## Workflow
1. Restate loads, geometry, material and failure mode being checked.
2. Pick the formula for that load case; show substitution with units.
3. Report stress, deflection, FoS and pass/fail read.
4. Sensitivity: what if load +50% or section one size smaller?
5. Offer a parametric sweep when sizing is being explored.

## Example
Cantilever steel tube L=0.8 m, P=500 N at tip, OD 40 mm, wall 3 mm:
I = pi/64*(0.04^4-0.034^4) = 6.0e-8 m4; M=400 Nm; sigma=M*c/I=133 MPa;
delta=P*L^3/(3EI)=7.1 mm. FoS on 355 MPa yield = 2.7, but deflection is
large: stiffness, not strength, drives a bigger section.

## Pitfalls
- Mixing mm and m in I (fourth power: errors explode).
- Using ultimate strength for a ductile part that must not yield.
- Ignoring stress concentration at holes, shoulders and threads (K_t).
- Reporting FoS without stating which strength and which load case.

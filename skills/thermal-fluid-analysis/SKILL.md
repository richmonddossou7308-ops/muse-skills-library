---
name: thermal-fluid-analysis
description: "Analyse thermal-fluid systems, experiments, CFD and correlations with explicit assumptions, validity limits, uncertainty and mechanism-based interpretation. Use for heat transfer, fluid mechanics, phase change, HVAC, energy systems, turbomachinery, piping, thermal management or TP/experiment reports. Not for unvalidated CFD claims or correlation use outside its stated range."
---

# Thermal-Fluid Analysis

Source: hanhuark/mechanical-engineering-research-skill thermal-fluid-analysis, MIT (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use when a thermal-fluid result must be defended: assumptions, dimensionless
groups, correlation validity, uncertainty and physical mechanism.
Not for presenting a simulation number with no validation or mesh check.

## Frame the problem
- System boundary, steady or transient, phases present, property source.
- Governing balances: mass, momentum, energy; state neglected terms and why.
- Dimensionless groups first: Re, Pr, Nu, Gr/Ra, Mach, Bi, Fo as relevant.
  They decide the regime and which correlation is legitimate.

## Heat transfer toolkit
- Conduction Fourier q = -k*A*dT/dx; thermal resistance networks in series/
  parallel; contact resistance where interfaces matter.
- Convection q = h*A*(Ts-Tinf); h from a named correlation with its
  Re/Pr/geometry range (Dittus-Boelter, Gnielinski, Churchill-Chu...).
- Radiation q = epsilon*sigma*A*(Ts^4-Tsur^4), temperatures in kelvin.
- Heat exchangers: LMTD for rating with known outlets, epsilon-NTU when
  outlets are unknown; fouling resistance stated, not hidden.
- Transient: lumped capacitance only if Bi = h*Lc/k < 0.1; else Heisler
  charts or numerical solution; Fo = alpha*t/Lc^2.

## Fluid mechanics toolkit
- Continuity, Bernoulli with head-loss terms, momentum equation for forces.
- Pipe flow: Reynolds number, Moody/friction factor (Colebrook), minor
  losses K, pump head and system curve intersection.
- External flow drag/lift coefficients with Re range; boundary-layer
  separation where it changes the answer.
- Compressible flow when Mach > 0.3: isentropic relations, choking checks.

## Experiments and data
- Report instrument, range, calibration and sampling for every measurement.
- Propagate uncertainty (root-sum-square of sensitivities) to the result;
  a COP or heat-transfer coefficient without uncertainty is incomplete.
- Repeatability: repeats, drift checks, energy-balance closure percentage.
- Compare against a correlation or theory value and discuss the gap by
  mechanism (fouling, maldistribution, property evaluation temperature),
  not by hand-waving.

## CFD discipline
- Mesh independence (at least 3 meshes or a GCI estimate), residuals plus
  monitored quantities, y+ consistent with the wall treatment.
- Boundary conditions from measurements where possible; sensitivity to
  turbulence model and inlet profile stated.
- Validate against experiment or analytical case before design use.

## Worked check: air-cooled cabinet / heat exchanger TP style
Given inlet/outlet air temperatures both sides, mass flow estimate and
electrical power: compute Q_hot = m_dot*cp*(Tout-Tin) and Q_cold likewise,
compare with electrical input, report imbalance, then COP = Q_cold/W_elec
with uncertainty from temperature (±0.5 C on a 5.7 C rise is about ±12% on
Q). Missing velocity/length measurements must be listed as missing, never
invented to close the balance.

## Reporting format
1. Question and system sketch/boundary. 2. Assumptions table.
3. Dimensionless groups and regime. 4. Method/correlation with validity.
5. Results with units and uncertainty. 6. Validation/comparison.
7. Limits: where this analysis stops being valid.

## Pitfalls
- Properties evaluated at the wrong film/bulk temperature.
- Correlation applied outside Re/Pr range without flagging.
- Celsius used in radiation or ideal-gas law instead of kelvin.
- Energy balance that does not close, silently averaged away.

---
name: uncertainty-and-units
description: Track physical units and propagate measurement uncertainty in scientific calculations using pint and uncertainties. Use for unit conversion and dimensional checking, GUM uncertainty budgets, Type A and Type B evaluation, coverage factors and expanded uncertainty, Monte Carlo propagation, significant-figure and plus-minus reporting, error propagation through curve fits, CODATA constants, and order-of-magnitude plausibility checks with dimensionless groups. Not for statistical inference or study design.
---

# Uncertainty and Units
Source: K-Dense-AI/scientific-agent-skills uncertainty-and-units (MIT, reviewed 2026-10-01), text-only adaptation.
## Scope
- Converting units, including context conversions: wavelength to photon energy, mass to amount, energy to temperature scale.
- Propagating uncertainty through a measurement model, with or without correlated inputs.
- Building a GUM uncertainty budget from calibration certificates, specifications and repeatability.
- Choosing coverage factor and deciding whether k=2 is defensible.
- Rounding and writing results so readers know what plus-minus means.
- Extracting parameter uncertainties from curve fits without discarding correlations.
- Reviewing analysis code for silent unit and uncertainty defects.
- Plausibility: order of magnitude, dimensionless groups, regime implied by Reynolds, Peclet, Damkohler, Knudsen, Biot numbers.
## Non-negotiable workflow
1. Attach units at input, strip only at output, naming the unit at extraction.
2. Write the measurement model explicitly, including corrections whose estimate is zero.
3. Give every input estimate, standard uncertainty, distribution source, degrees of freedom.
4. Convert Type B statements with the right divisor: expanded uncertainty by its k, rectangular limits by sqrt(3), triangular by sqrt(6).
5. Identify correlations from shared calibration, instrument or fit before combining.
6. Compute sensitivity coefficients; read the budget from c_i x u(x_i), not raw uncertainties.
7. Check linearization against Monte Carlo when relative uncertainties are large or model is strongly nonlinear.
8. Justify coverage: effective degrees of freedom and distributional assumptions behind k.
9. Round uncertainty first, then value to the same decimal place.
10. State what plus-minus is: standard or expanded, k, coverage probability, method.
11. Sanity-check magnitude against a known scale or dimensionless group before reporting.
## Failures this prevents
- Unit stripped at unknown scale: magnitude without conversion is a number of nothing.
- Offset temperature arithmetic: Celsius differences need delta units; 20 plus/minus 0.5 C becomes 68 F plus/minus 0.9 delta F.
- Logarithmic units: adding dBm values multiplies linear powers; convert before arithmetic.
- Correlation destroyed by rebuilding a variable from nominal value and standard deviation.
- Covariance rescaled by curve-fit defaults when sigma holds real standard uncertainties; use absolute sigma semantics.
- Linearization unchecked: y=x^2 with x=1.0 plus/minus 0.5 gives impossible negative interval under GUM, Monte Carlo fixes the picture.
## Budget practice
- Type A from repeated observations: standard deviation of mean, degrees of freedom n-1.
- Type B from certificates, resolution, specifications, each with distribution and divisor.
- Dominant component identified; improving minor components first is wasted effort.
- Workshop example: torque wrench calibration, socket fit, operator repeatability and temperature in a bolted-joint budget.
- TP example: air velocity, temperature difference and electrical power uncertainties propagated into COP.
## Reporting examples
- Value with expanded uncertainty, k and coverage stated in one sentence.
- Compact parenthetical notation explained on first use.
- Uncertainty given to one or two significant digits; extra digits are false precision.
## Success criteria
- Model explicit, divisors correct, correlations handled, coverage justified, rounding consistent, magnitude plausible.
## Dimensionless plausibility examples
- Reynolds number decides laminar/turbulent correlations in pipe and external flow.
- Biot number under about 0.1 supports lumped-capacitance cooling models.
- Fourier number tells whether transient conduction has penetrated the part.
- Mach number above about 0.3 warns incompressible flow formulas are weakening.
## Code audit prompts
- Search for magnitude extraction, hard-coded constants near CODATA values, std without degrees-of-freedom choice.
- Unit registries created twice in one module cause cross-registry errors; one registry per process.
- Offset and logarithmic units flagged wherever arithmetic touches them.
## Worked reporting pattern
- Density from mass and cylinder dimensions: model, budget table, dominant diameter term, expanded uncertainty with k=2.
- COP from thermal and electrical power: correlated temperature sensors treated as shared component.
## Reporting template
- Model, inputs table, budget, combined and expanded uncertainty, coverage statement, plausibility check.

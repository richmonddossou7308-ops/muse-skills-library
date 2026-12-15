---
name: cantera
description: Runs Cantera homogeneous chemical reactors and evaluates ignition delay with mechanism provenance, conservation checks, and numerical refinement. Use for combustion kinetics, closed adiabatic ideal-gas constant-volume or constant-pressure ignition, temperature histories, or mechanism-specific ignition-delay comparisons. It is not a flame solver or a general reactor-network builder; dependencies installed only with user agreement.
---

# Cantera: homogeneous ignition calculations
Source: K-Dense-AI/scientific-agent-skills cantera (MIT, reviewed 2026-09-30), text-only adaptation.
## When to use
- Closed, adiabatic, homogeneous ideal-gas reactor with known kinetic mechanism, initial temperature, pressure and mole composition.
- Ignition delay, temperature/species histories, mechanism comparison under identical conditions.
- Engine relevance: autoignition tendency screening for fuels under stated conditions, not full in-cylinder simulation.
- Not for flames, detonations, spray, turbulence, heat-loss dominated vessels, or surface chemistry without a different model.
## Workflow
1. Identify the mechanism and its validated condition range; preserve source, version, citation and modifications.
2. Check phase type is ideal-gas and every reactant, diluent and tracked species exists in the mechanism.
3. Choose constant volume or constant pressure from the physical experiment being represented.
4. Supply temperature in K, pressure in Pa, time in s, composition as mole fractions/amounts explicitly.
5. Define ignition delay before running: for example time of maximum dT/dt, or temperature rise threshold; definitions are not interchangeable.
6. Run the reactor integration with stated tolerances; record solver settings.
7. Check conservation: mass, elements and energy (constant volume) or enthalpy (constant pressure) within tolerance.
8. Compare final state with independent equilibrium calculation at same constraints.
9. Refine: tighter tolerances / smaller steps; delay must be stable within a stated percentage.
10. Report mechanism provenance, conditions, definition, delay, peak temperature, checks and limits.
## Example anchor
- Hydrogen case H2:O2:Ar = 2:1:7 at 1000 K and 101325 Pa, constant volume, bundled h2o2 mechanism.
- Temperature-based max dT/dt definition gives about 0.313 ms in the tested upstream example.
- That case is an executable numerical example, not a recommendation for every hydrogen experiment.
- Reproducing the anchor within tolerance validates setup; it does not validate the mechanism for a new fuel.
## Interpretation discipline
- A completed calculation proves numerical execution, not mechanism validity for fuel, pressure, temperature, diluent or observable.
- Two-stage ignition (NTC behaviour in larger hydrocarbons) needs the delay definition to say which stage counts.
- Non-igniting conditions: report no ignition within simulated time, never an infinite or extrapolated delay.
- Boundary maxima: if max dT/dt sits at the time-window edge, extend the window; the delay is unresolved.
- Shock-tube comparisons must account for heat loss and facility effects absent from the adiabatic model.
- Diluent choice (argon vs nitrogen) changes heat capacity and third-body efficiencies; state it.
## Sensitivity and comparison
- Compare mechanisms only at identical conditions, definition and tolerances.
- Sensitivity to temperature is usually exponential; report delay at plus/minus a stated temperature perturbation.
- Equivalence ratio, pressure exponent and diluent fraction sweeps need one variable changed at a time.
- Species histories: track fuel consumption, OH rise and CO to CO2 conversion as ignition markers.
## Safety
- Simulation only; real ignition experiments involve pressure vessels, flammable gases and institutional safety review.
- Never scale a simulated delay into a burner or engine safety claim without experimental validation.
## Reporting template
- Mechanism and provenance, conditions table, delay definition, results, conservation/equilibrium/refinement checks, validity limits.
## Success criteria
- Definition fixed in advance, conservation checked, refinement stable, mechanism range respected, limits stated.
## Reactor variants and extensions
- Constant pressure suits open or piston-like conditions; constant volume suits sealed bomb and rapid compression approximations.
- Heat loss, volume change with piston motion and mixing need reactor-network or engine models beyond this skill.
- Surface reactions and soot formation require additional mechanisms and validation.
## Numerical practice
- Tolerances tightened until delay and peak temperature stabilize; solver failures reported, not hidden by loosening silently.
- Time grid resolves the ignition front; logarithmic spacing helps when delay spans orders of magnitude.
- Species mole fractions checked for negativity and sum-to-one after integration.
## Fuel screening example
- Compare two candidate fuels at same equivalence ratio, pressure, temperature and diluent; rank by delay with uncertainty band.
- Cetane/octane language used carefully: simulated delay correlates with ratings, it does not certify them.
## Reporting template
- Mechanism, conditions, definition, delay, checks, sensitivity, validity range.

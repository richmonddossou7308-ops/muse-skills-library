---
name: pycalphad
description: Computes finite-temperature CALPHAD equilibria, phase fractions, and phase compositions from thermodynamic TDB databases using pycalphad. Use for alloy phase stability, equilibrium temperature sweeps, tie lines, lever-rule checks, or reproducible phase-fraction calculations with explicit components and mole-fraction conditions. Real-material predictions require a suitable assessed database; dependencies installed only with user agreement.
---

# pycalphad: TDB equilibrium calculations
Source: K-Dense-AI/scientific-agent-skills pycalphad (MIT, reviewed 2026-10-01), text-only adaptation.
## When to use
- Equilibrium phase fractions and compositions at fixed bulk elemental mole composition, specified pressure, list of temperatures.
- Alloy phase stability, temperature sweeps, tie lines, lever-rule checks, reproducible phase-fraction work.
- Materials link: steel and alloy phase fields behind heat-treatment choices, with kinetics treated separately.
- Equilibrium is constrained by database, components, phases and conditions selected.
- It does not predict precipitation rates, retained metastable microstructures, or properties of phases missing from the database.
## Workflow
1. Identify TDB source, licence, assessment/publication, valid temperature/pressure/composition range, required elements.
2. Use the user assessed database for real alloys; a hypothetical teaching TDB is labelled as such and never used for real metallurgy claims.
3. List components and candidate phases; excluded phases are recorded with reasons.
4. Specify bulk composition in mole fractions, converting from weight percent explicitly when needed.
5. Specify pressure and explicit temperature list; sweep resolution stated.
6. Compute equilibria; export phase fractions, phase compositions, Gibbs energy per temperature.
7. Check phase fractions sum to one and reconstructed bulk composition matches input (mass balance).
8. Repeat at greater sampling density; stable results must not change materially.
9. Handle miscibility gaps: separate rows for each stable composition set of the same phase.
10. Report database provenance, conditions, checks, phase table/plot, and validity limits.
## Example anchor (teaching model)
- Hypothetical ideal Cu-Ni style model, X(Ni)=0.5, 101325 Pa.
- At 900 K: FCC_A1 only. At 1100 K: about half FCC_A1 and half LIQUID with differing Ni fractions.
- The anchor validates workflow mechanics; it is not assessed Cu-Ni data.
## Interpretation discipline
- Successful numerical checks do not establish database experimental accuracy.
- Phase fraction at equilibrium is not microstructure fraction after real cooling; nucleation and diffusion kinetics intervene.
- Martensite, bainite and retained austenite in steels are kinetic/metastable outcomes, not equilibrium outputs.
- Lever rule check: bulk composition between phase compositions, fractions inverse to segment lengths.
- Tie lines in multicomponent systems: phase compositions, not bulk composition, define the endpoints.
- Small fractions near detection limits need sampling-density confirmation before interpretation.
## Basis conversions
- Weight to mole fraction uses atomic masses per element; show the converted composition table.
- Mole fractions clipped near zero/one in some versions; pure-element endpoints need care.
- Pressure in Pa, temperature in K in inputs; Celsius only in presentation with conversion shown.
## Reporting template
- Database provenance and licence, components/phases, composition basis, conditions, equilibrium table, mass-balance and refinement checks, limits.
## Success criteria
- Provenance recorded, mass balance closed, refinement stable, equilibrium vs kinetics distinction explicit.
## Steel-oriented reading
- Austenite, ferrite, cementite and liquid fields from equilibrium set the stage; pearlite/bainite/martensite outcomes depend on cooling path.
- Carbon content moves eutectoid behaviour; alloying shifts phase boundaries and transformation temperatures.
- Equilibrium carbide fraction is not hardness; distribution and size from heat treatment decide properties.
- Link to material-selection for grade choice and machine-element-sizing for strength checks after treatment.
## Database pitfalls
- Suspended phases change results; list suspensions in every report.
- Magnetic, ordering or sublattice models differ between assessments; mixing databases breaks consistency.
- Extrapolation outside assessed composition or temperature range is flagged as extrapolation.
## Plotting
- Phase fraction vs temperature stacked plot with bulk composition in the title.
- Phase composition table beside fractions; fractions alone hide partitioning.
## Reporting template
- Database, components, phases, composition basis, sweep, table/plot, checks, kinetic limits.

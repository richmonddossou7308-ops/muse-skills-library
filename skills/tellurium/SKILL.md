---
name: tellurium
description: Runs biochemical kinetic simulations from SBML or Antimony models with Tellurium and libRoadRunner, including parameter scans, steady-state and sensitivity analysis, and COMBINE archive export/verification. Use for ODE pathway models; not for flux balance analysis (cobrapy) or stochastic simulation without checking solver support.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Tellurium Kinetic Models

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: SBML/Antimony ODE simulation, steady state, parameter scans, COMBINE archives.

## When NOT to use this skill
Not for: FBA (cobrapy), 13C flux fitting (13c-metabolic-flux), spatial models.

## Required inputs
- Model in SBML or Antimony with units, compartments and initial conditions
- Parameter values with sources; which parameters are fitted vs fixed
- Simulation time span, output variables and solver tolerances

## Workflow
1. Load the model and list species, parameters and reactions; check units and compartment volumes.
2. Simulate a baseline and plot trajectories; verify mass conservation where expected.
3. Compute steady state and Jacobian-based sensitivities before scanning blindly.
4. Scan parameters over stated ranges, recording solver failures instead of dropping them.
5. Compare against experimental data with residuals, not eyeballing alone.
6. Export a COMBINE archive and verify it reopens and reproduces the simulation.

## Validation checks
- Baseline simulation is stable and units are consistent
- Steady state residuals are near zero
- Archive verification reproduces reported outputs

## Common pitfalls
- Fitting many parameters to one curve without identifiability checks
- Ignoring stiff-solver tolerances
- Reporting concentrations without compartment volumes

## Example
```text
import tellurium as te; r=te.loada(antimony_model); result=r.simulate(0,100,200); r.steadyState()
```

## Reporting
Report inputs and versions, exact parameters/commands, QC results, outputs with
units and provenance, and limitations. Never present exploratory output as
validated or clinical evidence. Do not install dependencies, create accounts or
embed credentials without explicit user approval; pin versions when the user
approves an environment.

## Safety boundaries
Research and laboratory-data analysis only. No biological or chemical weapons,
pathogen/toxin synthesis, or bypassing laboratory safety controls. Stop and
escalate if a request crosses those boundaries.

## Outputs to deliver
- A short summary stating the scientific question and the method chosen for tellurium.
- The exact input files, versions, reference data and parameters used.
- QC figures or tables that a reviewer can inspect without rerunning code.
- Machine-readable result tables with stable identifiers and units.
- A limitations paragraph separating measured evidence from interpretation.
- Commands or code sufficient to reproduce the result from the inputs.

## Troubleshooting
- If inputs fail validation, stop and report the failing check; do not coerce silently.
- If a tool version differs from the reviewed baseline, check its release notes first.
- If results change after a parameter change, report both runs and the reason.
- If a control or positive check fails, treat downstream results as invalid.
- If compute or memory is insufficient, reduce scope explicitly rather than sampling silently.
- If identifiers do not match across files, resolve the mapping before analysis.
- Keep intermediate files until QC passes, then archive only what provenance requires.

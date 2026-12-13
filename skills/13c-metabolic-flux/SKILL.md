---
name: 13c-metabolic-flux
description: Estimates intracellular metabolic fluxes from steady-state carbon-13 isotope-tracing measurements using validated atom maps, mfapy isotope simulation, constrained multistart fitting and flux-profile diagnostics. Use for 13C-MFA and MDV/MID data; not for COBRA flux balance analysis or nonstationary labeling without flagging it.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# 13C Metabolic Flux

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: 13C-MFA, mass isotopomer distributions, parallel tracers, flux identifiability.

## When NOT to use this skill
Not for: FBA objective optimization (cobrapy), nonstationary MFA treated as steady state.

## Required inputs
- Reviewed atom-transition maps for every reaction in the network
- Tracer mixture composition and corrected labeling measurements with uncertainties
- Evidence for metabolic and isotopic steady state, plus uptake/secretion rates anchoring absolute fluxes

## Workflow
1. Validate atom maps and network mass balance before any fitting; reversible reactions are separate mapped directions.
2. Simulate labeling with mfapy EMU balances from explicit tracer inputs; never reconstruct isotope balances by hand.
3. Fit fluxes by constrained multistart optimization in the feasible space; keep all local optima found.
4. Compare fitted vs measured MDVs with residuals and chi-square against measurement covariance.
5. Profile key fluxes to get intervals and expose unresolved directions instead of point estimates alone.
6. Report units, anchoring rates, correction history and which fluxes the data actually constrain.

## Validation checks
- Residuals are consistent with measurement uncertainty
- Profile intervals, not just best fits, support conclusions
- Steady-state evidence is stated, not assumed silently

## Common pitfalls
- Inventing atom maps or correction history
- Reporting fluxes without absolute-rate anchoring
- Hiding non-identifiable fluxes behind a single optimum

## Example
```text
Fit model JSON + measurement JSON, profile named reaction IDs, deliver fitted MDVs, residuals, profile intervals and provenance.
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
- A short summary stating the scientific question and the method chosen for 13c-metabolic-flux.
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

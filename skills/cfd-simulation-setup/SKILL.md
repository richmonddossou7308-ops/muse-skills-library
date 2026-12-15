---
name: cfd-simulation-setup
description: "Set up, run, diagnose and report OpenFOAM CFD from a plain-language request using registered flow families, acceptance contracts and deterministic validators that decide ACCEPT/CORRECT_AND_RERUN/REJECT/INCONCLUSIVE. Use for CFD case building, convergence, mesh-independence or trustworthiness questions (nozzle, step, bluff body, pipe, airfoil). Not for accepting results by eyeballing residuals alone."
---

# CFD Simulation Setup

Source: BaratiLab/mechanical-engineering-skills cfd-simulation-setup, CFD Forge method (text recovery; scripts not copied). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use when a CFD result must be trusted, not merely produced.
Central rule: the agent proposes, deterministic checks decide. Never write
ACCEPT yourself, never relax a threshold to make a run pass, never report a
number that did not come from an evidence file/log.

## 0. Fix acceptance criteria before running
- Identify the flow family (steady incompressible, transient shock,
  bluff-body force history, nozzle quasi-1D...) and its envelope.
- Agree thresholds with the user up front: mass imbalance, monitor drift,
  mesh sensitivity, reference comparison tolerance.
- A threshold chosen after seeing the result is not an acceptance
  criterion. Without fixed tolerances the best verdict is INCONCLUSIVE.

## 1. Interpret: stated values only
- Record only values the request states, labelled stated_by_user, plus
  family defaults labelled inferred. Show that provenance table.
- Flag unsupported physics (e.g. combustion or viscosity in an Euler
  family) instead of silently approximating it.

## 2. Scope gate
- Check parameters against the family envelope (Mach, Re, geometry ratios).
- Out of scope: stop, name the offending parameter, offer nearest
  admissible case or a new family definition. Do not stretch the family.

## 3. Build the case
- Boundary-condition types, numerics (fvSchemes/fvSolution) and physical
  model come from a validated recipe/template; values change, formulations
  do not. Hand-editing schemes to force convergence invalidates the run.
- Verify mesh patches match the 0/ field files before solving.

## 4. Mesh gate, then solve
- Run checkMesh: non-orthogonality, skewness, aspect ratio, negative volumes.
- 2D cases need exactly the right empty/symmetry treatment.
- Solve with full logs kept; solver completion is not stationarity.

## 5. Extract evidence deterministically
- From logs and postProcessing: residuals, mass fluxes in/out, min/max
  fields, force/monitor histories, Courant number.
- Transient: mass closure includes change in stored mass; unequal in/out
  flux alone is not a conservation failure.
- Steady: monitor drift over a stated window, not last-iteration value.
- Bluff body: growth/settling of fluctuating force components, not only mean.

## 6. Diagnose with competing hypotheses
- Keep separate: insufficient run time vs under-resolution vs numerical
  failure vs boundary anomaly. Cite evidence keys for each claim.
- If evidence cannot separate hypotheses, request a diagnostic run
  (finer mesh, longer time, extra monitor) instead of guessing.
- Propose ONE bounded action per iteration: continue, extend within the
  registered horizon, refine x2 as a fresh solve, or stop. Budget iterations.

## 7. Verdict and report
- Verdict is whatever the gates return; record it unchanged with reasons.
- Report: request, provenance table, case/mesh, evidence table, each
  proposal and ruling, reference/theory comparison, limitations.
- Use normalised units where the family is normalised; do not attach SI
  units to normalised quantities.
- Keep case files, logs and evidence so the run can be audited.

## Traps the gates catch
- Mesh-sensitivity claim with no cross-grid tolerance: INCONCLUSIVE even
  if both grids individually pass.
- Refinement proposed while the base solution is unhealthy: refused.
- Settled mean force with still-growing fluctuations: not developed flow.
- Residuals flat because the solver is stuck, not converged: check monitors.

## Pitfalls
- Judging convergence from residual plots alone.
- Changing thresholds, schemes or BC types mid-run to reach a target.
- Reporting contour-plot impressions as quantitative evidence.

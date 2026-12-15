---
name: molecular-dynamics
description: Runs and analyzes molecular dynamics with OpenMM and MDAnalysis: system setup, force fields, minimization, NVT/NPT equilibration, production MD and trajectory analysis (RMSD, RMSF, contacts, free-energy surfaces). Use for protein stability and ligand binding dynamics; not for docking poses alone (diffdock).
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Molecular Dynamics

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: OpenMM simulations, MDAnalysis RMSD/RMSF/contacts, force-field and water-model choice.

## When NOT to use this skill
Not for: static docking, quantum chemistry, claiming binding affinity from a short trajectory.

## Required inputs
- Prepared structure (PDB) with missing residues/atoms handled and protonation stated
- Force field and water model choice (e.g. AMBER14/CHARMM36m, TIP3P) with ligand parameters if present
- Compute budget: GPU availability, timestep, target simulation length and replicates

## Workflow
1. Prepare the system: fix structure, assign force field, solvate, add ions to stated concentration.
2. Minimize energy and check for clashes or exploding energies before dynamics.
3. Equilibrate NVT then NPT with restraints released in stages; monitor temperature, pressure and density.
4. Run production with a new output prefix per stage; save topology matching the solvated system exactly.
5. Analyze with MDAnalysis: RMSD/RMSF after alignment, contacts, radius of gyration, hydrogen bonds; mind nm vs angstrom units.
6. Judge convergence across replicates/time blocks; a single short run is exploratory, not conclusive.

## Validation checks
- Density and temperature are stable before production
- Trajectory atom count/order matches the analysis topology
- RMSD conclusions survive block/replicate comparison

## Common pitfalls
- Analyzing with the unsolvated topology against a solvated trajectory
- Claiming converged free energies from nanoseconds of sampling
- Changing force field mid-project without rerunning controls

## Example
```text
OpenMM: Modeller + ForceField('amber14-all.xml','amber14/tip3pfb.xml'), LangevinMiddleIntegrator(300K, 1/ps, 2fs), then MDAnalysis RMSD on the DCD.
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
- A short summary stating the scientific question and the method chosen for molecular-dynamics.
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

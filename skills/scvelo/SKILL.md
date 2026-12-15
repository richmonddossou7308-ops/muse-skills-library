---
name: scvelo
description: Estimates RNA velocity and latent time from spliced/unspliced single-cell counts with scVelo dynamical or stochastic models, velocity graphs and stream plots. Use for direction-of-change in scRNA-seq; not for clustering alone (scanpy) or bulk RNA-seq.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# scVelo RNA Velocity

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: spliced/unspliced layers, RNA velocity, latent time, driver genes.

## When NOT to use this skill
Not for: basic scRNA-seq QC/clustering (scanpy), bulk DE, spatial transcriptomics alone.

## Required inputs
- AnnData with spliced and unspliced layers from a stated quantification route (e.g. velocyto/STARsolo)
- Cell annotations and embedding from a prior scanpy workflow
- Gene filtering and moment settings recorded before fitting

## Workflow
1. Verify spliced/unspliced counts are raw integers aligned to the same cells and genes as the AnnData object.
2. Filter genes, normalize and compute moments with the neighbor graph used for velocity.
3. Fit the dynamical model when kinetics matter; use stochastic mode only as a quick check and label it.
4. Compute velocity graph, embedding streams and latent time; inspect phase portraits for claimed driver genes.
5. Cross-check direction against known biology and marker gradients; velocity arrows alone are not proof.
6. Report model, parameters, genes retained and any cell types where velocity is incoherent.

## Validation checks
- Unspliced fraction is plausible and not zero for most genes
- Phase portraits support the fitted kinetics for driver genes
- Latent time ordering agrees with independent markers

## Common pitfalls
- Running velocity on normalized-only data without unspliced counts
- Over-interpreting arrows in clusters with weak splicing signal
- Mixing batches with different capture chemistry in one kinetics fit

## Example
```text
import scvelo as scv; scv.pp.moments(adata); scv.tl.recover_dynamics(adata); scv.tl.velocity(adata, mode='dynamical'); scv.tl.velocity_graph(adata)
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
- A short summary stating the scientific question and the method chosen for scvelo.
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

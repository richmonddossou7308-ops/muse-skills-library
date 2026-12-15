---
name: relion
description: Validates and executes RELION single-particle cryo-EM refinement and half-map postprocessing: STAR optics/acquisition checks, particle-stack consistency, gold-standard half sets, soft-mask validation, Fourier shell correlation and restart guidance. Use for cryo-EM refinement; not for tomography subtomogram averaging without adaptation.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# RELION Cryo-EM

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: RELION refinement, STAR file validation, half-map FSC and postprocessing.

## When NOT to use this skill
Not for: cryo-ET subtomogram averaging, model building into maps, clinical imaging.

## Required inputs
- Micrographs/movies with pixel size, voltage, Cs and dose metadata
- Particle stack STAR files with optics groups consistent across jobs
- Initial reference and mask strategy with half-set separation preserved

## Workflow
1. Validate STAR files: optics groups, pixel size, particle coordinates and stack consistency before refining.
2. Run CTF estimation and particle extraction QC; exclude ice/contamination by stated criteria.
3. Classify in 2D/3D to remove junk; keep gold-standard half sets independent from the start.
4. Refine with angular sampling appropriate to particle size; monitor FSC and map sharpness.
5. Postprocess half maps with a soft mask; check mask tightness does not inflate resolution.
6. Report final resolution by gold-standard FSC 0.143 with mask and sharpening B-factor stated.

## Validation checks
- Half sets remain independent through refinement
- FSC curve and mask are reported with the resolution claim
- Pixel size in STAR matches acquisition metadata

## Common pitfalls
- Refining both half sets against a common reference (gold-standard violation)
- Tight masks inflating FSC resolution
- Mixing optics groups with different pixel sizes

## Example
```text
relion_refine --i particles.star --ref reference.mrc --o run1 --auto_refine --split_random_halves --ctf --particle_diameter 200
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
- A short summary stating the scientific question and the method chosen for relion.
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

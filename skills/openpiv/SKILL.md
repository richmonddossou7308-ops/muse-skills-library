---
name: openpiv
description: Performs Particle Image Velocimetry with OpenPIV: cross-correlating interrogation windows in image pairs, validating and replacing spurious vectors, and computing vorticity, strain and velocity fields. Use for fluid-flow image pairs; not for CFD simulation.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# OpenPIV Fluid Velocimetry

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: PIV image pairs to velocity fields, vector validation, vorticity/strain.

## When NOT to use this skill
Not for: CFD solving, single-image flow guessing, particle tracking without adaptation.

## Required inputs
- Image pairs with time separation, magnification/pixel size and laser-sheet setup
- Seeding density and particle image size adequate for correlation
- Interrogation window, overlap and search-area choices

## Workflow
1. Inspect images for seeding density, reflections and out-of-plane motion before processing.
2. Choose window size/overlap balancing spatial resolution against correlation reliability.
3. Cross-correlate pairs, then validate vectors (signal-to-noise, local median) and replace spurious ones transparently.
4. Convert pixel displacement to physical velocity with calibration and dt; state units everywhere.
5. Compute derived fields (vorticity, strain) only after smoothing choices are documented.
6. Report validation rates and uncertainty alongside mean/fluctuating fields.

## Validation checks
- Correlation peaks are strong and validation rate is reported
- Velocity units trace back to calibration and dt
- Derived vorticity is not dominated by unfiltered noise

## Common pitfalls
- Windows so small that particles leave between frames
- Smoothing away real gradients then claiming fine structure
- Reporting pixel displacements as physical velocities

## Example
```text
from openpiv import pyprocess, validation, filters; u,v,s2n=pyprocess.extended_search_area_piv(frame_a,frame_b,window_size=32,overlap=16,dt=dt)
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
- A short summary stating the scientific question and the method chosen for openpiv.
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

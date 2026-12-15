---
name: nmrglue
description: Processes calibrated one-dimensional complex NMR free-induction decays with nmrglue into phased spectra, peak candidates and signed integration regions, with ppm-axis verification, apodization, Fourier transform, manual phasing and baseline correction. Use for raw 1D NMR; not for structure elucidation alone.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# nmrglue NMR Processing

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: raw 1D FID to phased spectrum, ppm calibration, peak picking and integrals.

## When NOT to use this skill
Not for: 2D NMR assignment, quantitative NMR without calibration standards, chemical-shift prediction.

## Required inputs
- Raw FID with spectrometer frequency, spectral width, solvent and reference
- Calibration parameters: reference peak and its assigned ppm
- Processing choices: apodization, zero-filling, phase values

## Workflow
1. Read the FID and metadata; verify complex data, dwell time and spectral width before transforming.
2. Apply apodization and zero-filling with recorded parameters; Fourier transform.
3. Phase manually or with a stated algorithm; inspect dispersive tails instead of accepting auto-phase blindly.
4. Calibrate the ppm axis on the reference signal and verify a known solvent peak position.
5. Baseline-correct, pick peaks and integrate signed regions with boundaries reported.
6. Export spectrum, peak table and full processing parameters for reproducibility.

## Validation checks
- Reference peak sits at its assigned ppm after calibration
- Integrals are stable to reasonable baseline choices
- Phase correction leaves flat baseline regions near zero

## Common pitfalls
- Integrating a badly phased spectrum
- Trusting the default ppm axis without calibration
- Comparing integrals across spectra processed differently

## Example
```text
import nmrglue as ng; dic,data=ng.fileio.bruker.read('exp/'); data=ng.proc_base.fft(data); then phase, calibrate ppm axis, integrate regions.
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
- A short summary stating the scientific question and the method chosen for nmrglue.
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

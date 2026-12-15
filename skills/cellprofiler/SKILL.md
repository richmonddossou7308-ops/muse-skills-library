---
name: cellprofiler
description: Runs headless CellProfiler pipelines to segment nuclei/cells and measure fluorescence, morphology and intensity per object in 2D microscopy images such as grayscale TIFF fields. Use for repeatable image quantification; not for whole-slide pathology diagnosis.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# CellProfiler

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: nuclei counting, per-cell fluorescence/morphology from TIFF fields, batch pipelines.

## When NOT to use this skill
Not for: clinical pathology diagnosis, 3D volumetric segmentation without validation, flow cytometry (flowkit).

## Required inputs
- Images with channel meaning, pixel size and acquisition settings
- A saved pipeline (.cppipe) with segmentation parameters
- Plate/well/field metadata linking images to conditions

## Workflow
1. Inspect representative fields first: saturation, focus, illumination unevenness and debris.
2. Build the pipeline stepwise: illumination correction, object identification, measurement, export; view overlays.
3. Tune thresholds on a subset spanning conditions, then freeze parameters for the batch.
4. Run headless over all fields; keep per-object and per-image tables with metadata joined.
5. QC segmentation overlays on random and extreme fields; quantify failure rate instead of assuming success.
6. Summarize at the correct unit (well/replicate), not by pooling cells as independent replicates.

## Validation checks
- Overlay checks show nuclei neither merged nor split systematically
- Object counts per field are plausible against manual counts
- No saturated channel drives intensity conclusions

## Common pitfalls
- Tuning thresholds per condition, which manufactures differences
- Treating thousands of cells as thousands of replicates
- Measuring intensity on images with different exposure settings

## Example
```text
cellprofiler -c -r -p pipeline.cppipe -i images/ -o output/  # then join per-object CSVs to plate metadata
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
- A short summary stating the scientific question and the method chosen for cellprofiler.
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

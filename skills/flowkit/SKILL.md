---
name: flowkit
description: Analyzes flow cytometry FCS data in Python with FlowKit: compensation matrices, logicle/biexponential transforms, gating and extraction of gates from FlowJo 10 workspaces. Use for reproducible cytometry analysis; not for microscopy segmentation (cellprofiler).
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# FlowKit Cytometry

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: FCS compensation, transforms, gating strategies, FlowJo workspace reuse.

## When NOT to use this skill
Not for: microscopy image analysis, clinical immunophenotyping diagnosis, mass cytometry without adaptation.

## Required inputs
- FCS files with panel, fluorophores and acquisition metadata
- Compensation controls or a spillover matrix from the same experiment
- Gating hierarchy defined with biological rationale and controls (FMO where needed)

## Workflow
1. Read FCS files and inspect channel names, ranges and event counts; never rename channels by guesswork.
2. Apply compensation from single-stain controls or the stored matrix; verify with compensated control plots.
3. Transform fluorescence channels (logicle) with parameters recorded; keep scatter handling explicit.
4. Apply gates in hierarchy order, reporting parent population and event counts at each gate.
5. If reusing a FlowJo workspace, extract gates and confirm they land on the same populations in FlowKit.
6. Export per-sample population statistics with denominators, plus gating figures for review.

## Validation checks
- Compensated controls center negative populations correctly
- Gate percentages use stated parent denominators
- Event counts are sufficient for rare populations claimed

## Common pitfalls
- Gating on uncompensated data
- Copying gates between panels with different fluorophores
- Reporting percentages without parent populations or counts

## Example
```text
import flowkit as fk; sample=fk.Sample('sample.fcs'); sample.apply_compensation(comp_matrix); sample.apply_transform(fk.transforms.LogicleTransform(...))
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
- A short summary stating the scientific question and the method chosen for flowkit.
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

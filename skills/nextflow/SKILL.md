---
name: nextflow
description: Builds, runs and debugs Nextflow DSL2 pipelines and nf-core workflows: processes, channels, operators, samplesheets, nf-test, containers, executors, HPC/SLURM or cloud deployment and resumed failed runs. Use for .nf pipeline work; not for single-script analysis.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Nextflow Pipelines

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: DSL2 pipelines, nf-core runs, nextflow.config, debugging failed/resumed runs.

## When NOT to use this skill
Not for: one-off Python analysis, workflow engines other than Nextflow without adaptation.

## Required inputs
- Pipeline goal with inputs, outputs and reference data versions
- Execution environment: container engine, executor (local/SLURM/cloud) and resource limits
- Samplesheet format required by the pipeline (nf-core schema if applicable)

## Workflow
1. Start from nf-core modules/pipelines when one fits; write custom DSL2 only for the gap.
2. Model data as channels of tuples (meta, files); keep process scripts small and containerized.
3. Pin pipeline release and container versions; put parameters in a params file, not shell history.
4. Test with -profile test first, then a small real subset, checking outputs and MultiQC/reports.
5. Debug via .nextflow.log, work directory .command.sh/.command.err and exit codes; fix root cause, then -resume.
6. Clean work directories deliberately after success; archive config, params and trace/report files.

## Validation checks
- Test profile passes before production data runs
- Resume reuses cached tasks instead of recomputing everything
- Trace shows expected CPU/memory per process without silent retries

## Common pitfalls
- Editing files inside the work directory to force success
- Unpinned 'latest' pipeline or containers
- Samplesheet paths that exist only on one machine

## Example
```text
nextflow run nf-core/rnaseq -r 3.27.0 -profile docker --input samplesheet.csv --outdir results -resume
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
- A short summary stating the scientific question and the method chosen for nextflow.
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

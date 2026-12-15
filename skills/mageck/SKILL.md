---
name: mageck
description: Counts FASTQ reads and guide matrices, validates libraries, runs replicate QC and ranks genes with FDR for pooled CRISPR screens using MAGeCK. Use for pooled screen hit calling; not for designing individual guides or pathogen engineering.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# MAGeCK CRISPR Screens

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: pooled CRISPR screen counting, replicate QC, gene hit ranking with explicit contrasts.

## When NOT to use this skill
Not for: single-guide design, clinical interpretation, any pathogen/toxin engineering.

## Required inputs
- Guide library file with guide IDs, sequences and target genes, plus control guides
- FASTQ or count matrix with sample/condition/replicate design
- Contrast definition fixed before seeing hit lists

## Workflow
1. Validate the library: unique guides, expected length, control guides present, genes with too few guides flagged.
2. Count guides from FASTQ with stated trimming/mismatch settings, or validate an existing count matrix.
3. Run replicate QC: total counts, guide detection, correlation between replicates, control-guide behavior.
4. Run MAGeCK test/RRA or MLE with the predeclared contrast and normalization; keep the design matrix.
5. Rank genes by FDR and effect size together; inspect guide-level consistency for top hits.
6. Report library, counting settings, QC failures and full gene summary, not only top hits.

## Validation checks
- Control guides behave as expected and replicates correlate
- Top genes are supported by multiple independent guides
- FDR and log-fold-change are reported together

## Common pitfalls
- Calling hits from one guide per gene
- Changing contrasts after seeing results
- Ignoring library bottlenecking shown by low guide detection

## Example
```text
mageck count -l library.csv --fastq sample_R1.fastq.gz -n counts; mageck test -k counts.count.txt -t treatment -c control -n screen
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
- A short summary stating the scientific question and the method chosen for mageck.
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

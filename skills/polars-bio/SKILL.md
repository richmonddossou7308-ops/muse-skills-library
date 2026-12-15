---
name: polars-bio
description: Performs genomic interval overlap, nearest, merge, coverage, complement and subtraction on Polars DataFrames and reads/writes BED, VCF, BCF, BAM, CRAM, GFF, GTF, FASTA and FASTQ. Use for coordinate-aware genomic joins and lazy bioinformatics I/O; not for alignment or variant calling.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Polars-Bio Genomic Intervals

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: interval joins on DataFrames, BED/VCF/BAM I/O with Polars, read-depth coverage.

## When NOT to use this skill
Not for: read alignment, variant calling, coordinate-convention fixes alone (genomic-coordinates).

## Required inputs
- Interval tables with chromosome naming and coordinate convention stated
- File formats and compression/index requirements for BAM/CRAM/VCF
- Join semantics: overlap, nearest, coverage, and how duplicates are handled

## Workflow
1. Confirm coordinate convention and contig naming match across all inputs before joining.
2. Read data lazily where possible; push filters (chromosome, region) into the scan.
3. Run overlap/nearest/merge/coverage operations and check row-count changes against expectations.
4. Validate a small region by hand against a genome browser or known annotation.
5. Write outputs in the target format with headers/indexes preserved as required.
6. Record versions, input checksums and the exact operations for reproducibility.

## Validation checks
- Hand-checked region matches the join result
- No silent chromosome-name mismatches drop intervals
- Output files reopen and row counts reconcile

## Common pitfalls
- Joining BED 0-based with GTF 1-based without conversion
- Exploding row counts with many-to-many overlaps unnoticed
- Losing VCF header metadata on write

## Example
```text
import polars_bio as pb; pb.overlap(df_a, df_b)  # after confirming both use the same coordinate convention and contig names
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
- A short summary stating the scientific question and the method chosen for polars-bio.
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

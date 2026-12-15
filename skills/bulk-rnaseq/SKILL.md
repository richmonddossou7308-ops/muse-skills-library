---
name: bulk-rnaseq
description: Prepares bulk RNA-seq FASTQ, Salmon, STAR or featureCounts output for gene-level differential expression, covering nf-core/rnaseq and standalone quantification, replication, strandedness, reference provenance and a PyDESeq2 handoff. Use for FASTQ-to-counts work; for single-cell use scanpy, for DE statistics alone use pydeseq2.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Bulk RNA-seq

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: FASTQ-to-counts, nf-core/rnaseq configuration, STAR/Salmon quantification, counts matrix for DESeq2.

## When NOT to use this skill
Not for: single-cell data (scanpy), DE fitting alone (pydeseq2), enrichment alone (pathway-enrichment).

## Required inputs
- Paired or single-end FASTQ with sample sheet naming biological replicates and conditions
- Reference genome build, annotation release and strandedness evidence
- Chosen route: nf-core/rnaseq (preferred) or standalone STAR/Salmon/featureCounts

## Workflow
1. Validate the sample sheet: unique sample IDs, existing files, matched mate read counts, at least two biological replicates per condition for inference.
2. Run FastQC and trimming (fastp/Trim Galore), then inspect MultiQC before quantifying; record adapter and quality decisions.
3. Path A: run nf-core/rnaseq pinned by release (e.g. -r 3.27.0) with a container profile and -resume; keep the exact command and parameters file.
4. Path B: build a decoy-aware Salmon index or STAR genome index from the same annotation; quantify with explicit strandedness, never guessed.
5. Assemble a gene-by-sample integer count matrix; reject fractional featureCounts, ambiguous gene sets and transcript-to-gene mapping gaps.
6. Hand counts plus metadata (condition, batch, replicate) to pydeseq2; keep TPM only for display, never as DE input.

## Validation checks
- Mapping/quantification rates and assigned-read fractions are plausible and comparable across samples
- Strandedness inferred from data matches the declared library type
- Count matrix has no negative, fractional or duplicated gene rows; sample order matches metadata

## Common pitfalls
- Mixing genome builds or annotation releases between samples
- Treating technical replicates as biological replicates
- Feeding TPM/FPKM into DESeq2 instead of raw counts

## Example
```text
nextflow run nf-core/rnaseq -r 3.27.0 -profile docker --input samplesheet.csv --genome GRCh38 --outdir results -resume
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
- A short summary stating the scientific question and the method chosen for bulk-rnaseq.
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

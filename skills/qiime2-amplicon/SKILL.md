---
name: qiime2-amplicon
description: Processes paired-end 16S amplicon reads into QIIME 2 ASVs and taxonomy with retained artifact provenance, validating manifests, primer orientation, read overlap, denoising and classifier compatibility. Use for 16S microbiome tables; not for shotgun metagenomics or bulk RNA-seq.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# QIIME 2 Amplicon

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: paired-end 16S FASTQ to ASV table and taxonomy, read-retention checks.

## When NOT to use this skill
Not for: shotgun metagenomics, RNA-seq, single-cell analysis.

## Required inputs
- Paired-end FASTQ manifest with sample IDs and barcode/primer details
- Amplified region (e.g. V4) and primer sequences actually used
- Reference classifier trained for that region and QIIME 2 version

## Workflow
1. Validate the manifest: files exist, mates match, sample IDs unique, primer orientation consistent.
2. Import as paired-end artifacts, trim primers with cutadapt, and check retained reads per sample.
3. Denoise with DADA2, choosing truncation lengths from quality profiles so mates still overlap.
4. Track read retention at every stage; investigate samples collapsing to near-zero reads instead of hiding them.
5. Assign taxonomy with a region-matched classifier; build phylogeny only if diversity metrics need it.
6. Export ASV table, representative sequences, taxonomy and provenance (.qzv visualizations plus commands).

## Validation checks
- Read-retention table shows no unexplained sample loss
- Classifier region matches the amplified region
- ASV counts, taxonomy and metadata sample IDs align exactly

## Common pitfalls
- Using a full-length 16S classifier on a short variable region
- Truncating so aggressively that pairs no longer merge
- Comparing ASV tables produced with different denoising parameters

## Example
```text
qiime dada2 denoise-paired --i-demultiplexed-seqs demux.qza --p-trunc-len-f 240 --p-trunc-len-r 200 --o-table table.qza --o-representative-sequences rep-seqs.qza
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
- A short summary stating the scientific question and the method chosen for qiime2-amplicon.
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

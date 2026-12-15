---
name: genomic-coordinates
description: Converts genomic coordinates between BED, VCF and GTF conventions, normalizes variant representations and reconciles assembly contigs and indel representations. Use when coordinates disagree between tools; not for liftOver between assemblies without a chain file or for variant effect prediction.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Genomic Coordinates

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: BED/VCF/GTF off-by-one fixes, indel normalization, contig naming (chr1 vs 1).

## When NOT to use this skill
Not for: assembly liftOver without chain, effect prediction (alphagenome), alignment.

## Required inputs
- Source format and its convention: BED 0-based half-open, VCF/GTF 1-based
- Assembly and contig naming style of every file involved
- Reference FASTA when normalizing indels

## Workflow
1. Identify each file convention before converting: BED start is 0-based, VCF POS and GTF start are 1-based.
2. Convert intervals explicitly (BED [start,end) equals 1-based [start+1,end]) and test on a known locus.
3. Normalize variants by left-aligning and trimming parsimoniously against the reference (e.g. bcftools norm).
4. Harmonize contig names (chr prefix, MT vs chrM) with a mapping table, never by blind string edits on data rows.
5. Re-check overlaps after conversion with a positive and negative control interval.

## Validation checks
- A hand-checked locus converts identically in both directions
- Normalized indels have matching REF alleles in the reference
- Contig sets match across files after harmonization

## Common pitfalls
- Adding 1 to both BED start and end
- Normalizing indels without the correct reference build
- Silently dropping contigs that fail to match

## Example
```text
bcftools norm -f GRCh38.fa -m -any variants.vcf.gz -Oz -o norm.vcf.gz; BED chr1 99 100 is the single base chr1:100 in 1-based terms.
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
- A short summary stating the scientific question and the method chosen for genomic-coordinates.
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

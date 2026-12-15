---
name: primer-design
description: Designs and audits PCR and RT-qPCR primers with Primer3, explicit thermodynamic conditions, variant masking, exon-junction or isoform-specific assays, cloning tails, multiplex compatibility and off-target amplification screening. Use for primer pairs and primer checks; not for sequencing-library design.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Primer Design

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: PCR/qPCR primer pairs, checking existing primers, exon-junction assays, multiplex compatibility.

## When NOT to use this skill
Not for: sequencing adapters, CRISPR guide design (mageck for screens), probe-only assays without primers.

## Required inputs
- Target sequence with coordinates, assembly and transcript/isoform if relevant
- Assay constraints: amplicon size, Tm window, GC, salt and primer concentration
- Specificity scope: genome/transcriptome to screen and known variants to mask

## Workflow
1. Fix thermodynamic conditions first (salt, Mg2+, dNTP, primer concentration) and keep them identical across candidates.
2. Generate Primer3 candidates with size, Tm, GC, homopolymer and 3-prime stability constraints; for qPCR prefer short amplicons and exon junctions.
3. Mask common variants in primer-binding sites or move primers away from them; state the variant source and version.
4. Screen specificity by in-silico PCR/BLAST against the stated reference; reject pairs with plausible off-target amplicons.
5. Check hairpins, self-dimers and cross-dimers, especially at the 3-prime end; for multiplex, check all pairs together.
6. Deliver primer sequences 5-prime to 3-prime, coordinates, amplicon, Tm/GC and specificity evidence for independent ordering.

## Validation checks
- Both primers map uniquely to the intended locus and strand
- Amplicon size and sequence match the design on the stated assembly
- No strong 3-prime dimer or hairpin under the declared conditions

## Common pitfalls
- Reporting Tm without salt/concentration conditions
- Ignoring SNPs under the 3-prime end
- Designing on one isoform while claiming all isoforms are detected

## Example
```text
primer3_core with PRIMER_PRODUCT_SIZE_RANGE=70-200, PRIMER_OPT_TM=60, PRIMER_MIN_GC=40, PRIMER_MAX_GC=60; then in-silico PCR the top pairs.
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
- A short summary stating the scientific question and the method chosen for primer-design.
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

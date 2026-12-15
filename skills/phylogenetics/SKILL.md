---
name: phylogenetics
description: Builds and analyzes phylogenetic trees with MAFFT alignment, IQ-TREE 2 maximum likelihood with ModelFinder and branch support, and FastTree for large alignments. Use for evolutionary trees from homologous sequences; not for variant calling or single-sequence annotation.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Phylogenetics

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: MAFFT + IQ-TREE trees, model selection, bootstrap/SH-aLRT support, tree interpretation.

## When NOT to use this skill
Not for: variant calling, primer design, protein structure prediction.

## Required inputs
- Homologous sequences in FASTA with stable taxon labels and known locus/gene
- Outgroup choice justified biologically, not by convenience
- Alignment type: nucleotide, codon or amino acid, with trimming policy

## Workflow
1. Check sequences for duplicates, reverse complements, frameshifts and contamination before aligning.
2. Align with MAFFT (auto or linsi for accuracy); inspect the alignment, do not trust it blindly.
3. Trim poorly aligned columns with a stated rule and report how many sites remain.
4. Run IQ-TREE 2 with ModelFinder, ultrafast bootstrap and SH-aLRT; use FastTree only when scale demands it and say so.
5. Root on the outgroup, examine branch lengths and support, and test alternative topologies if a claim depends on one node.
6. Export Newick plus alignment, model and command lines so the tree is reproducible.

## Validation checks
- Alignment length, gap fraction and retained sites are reported
- Support values come from the stated method, not mixed across runs
- Taxon labels in the tree match the input FASTA exactly

## Common pitfalls
- Aligning non-homologous or paralogous sequences as if orthologous
- Over-trimming until signal disappears, or no trimming of noise
- Reading bootstrap support as probability that a clade is true

## Example
```text
mafft --auto seqs.fasta > aln.fasta && iqtree2 -s aln.fasta -m MFP -B 1000 --alrt 1000 -T AUTO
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
- A short summary stating the scientific question and the method chosen for phylogenetics.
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

---
name: pathway-enrichment
description: Runs pathway and gene-set enrichment (ORA, GSEA/preranked, ssGSEA via gseapy and g:Profiler) over GO, KEGG, Reactome, WikiPathways and MSigDB on gene lists or ranked genes. Use to interpret DE results; not for computing DE itself (pydeseq2) or single-gene lookup.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# Pathway Enrichment

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: interpreting a DE gene list, ranked-list GSEA, GO/KEGG/Reactome over-representation.

## When NOT to use this skill
Not for: differential expression fitting, variant annotation, literature search.

## Required inputs
- Gene list with identifiers and species, or a full ranked list with a signed statistic
- Background/universe definition: all genes tested, not the whole genome by default
- Gene-set collection and version (MSigDB, GO, Reactome) with date

## Workflow
1. Map identifiers to one namespace (e.g. Ensembl to symbol) and report unmapped or duplicated genes; never silently drop them.
2. Choose ORA for a thresholded list, preranked GSEA for a full ranking, ssGSEA for per-sample scores; state why.
3. Set the background to genes actually tested/expressed in the experiment for ORA.
4. Run enrichment with FDR control across all tested sets; record collection version and permutation/seed settings.
5. Inspect leading-edge genes and set sizes; flag tiny or huge sets and redundant overlapping terms.
6. Report effect direction, normalized enrichment score or odds ratio, adjusted p-value and member genes together.

## Validation checks
- Background matches the tested universe and species matches the gene sets
- Adjusted p-values, not raw p-values, drive conclusions
- Top terms are not driven by one gene or by identifier-mapping artefacts

## Common pitfalls
- Using the whole genome as background when only expressed genes were tested
- Cherry-picking collections until something is significant
- Interpreting enrichment as proof of pathway activity without orthogonal evidence

## Example
```text
import gseapy as gp; gp.prerank(rnk=ranked, gene_sets='Reactome_2022', permutation_num=1000, seed=42)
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
- A short summary stating the scientific question and the method chosen for pathway-enrichment.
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

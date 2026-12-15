---
name: alphagenome
description: Queries precomputed AlphaGenome Atlas variant effects and scores regulatory DNA mutations in GRCh38 with DeepMind sequence-to-function predictions across RNA-seq, DNase, ATAC, ChIP, CAGE, splicing and contact-map tracks. Research only; not for clinical variant interpretation.
license: MIT
metadata:
  skill-author: K-Dense Inc.
  last-reviewed: "2026"
---

# AlphaGenome

Adapted in text-only recovery from K-Dense-AI/scientific-agent-skills (MIT, v2.72.0, reviewed 2026) after the clone was blocked by the execution-risk check; no upstream scripts were copied or run.

## When to use this skill
Use when: GRCh38 SNV regulatory effect lookup, REF-vs-ALT track prediction, in-silico mutagenesis.

## When NOT to use this skill
Not for: clinical diagnosis or patient variant classification, non-human assemblies without support.

## Required inputs
- Variant in GRCh38 coordinates with REF/ALT alleles verified against the reference
- Tissues/tracks of interest chosen before looking at scores
- API access arranged by the user if on-demand scoring is needed; never embed keys

## Workflow
1. Normalize the variant (left-align, check REF allele) and confirm assembly is GRCh38.
2. Query the Atlas precomputed scores first; record AVI score, Phred rank and track-level raw/quantile scores.
3. Compare REF vs ALT predicted tracks only in relevant tissues; avoid scanning thousands of tracks for the biggest number.
4. Report SHAP/feature attributions as model explanations, not causal proof.
5. State research-only limits, model version and date accessed with every result.

## Validation checks
- REF allele matches GRCh38 at the stated position
- Scores are reported with track, tissue and quantile context
- No clinical claim is made from a regulatory score alone

## Common pitfalls
- Treating a high AVI score as pathogenicity evidence
- Cherry-picking the most extreme track post hoc
- Using GRCh37 coordinates as if they were GRCh38

## Example
```text
Look up chr:start REF>ALT in the Atlas, then summarize top relevant tracks with quantile scores and the research-only caveat.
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
- A short summary stating the scientific question and the method chosen for alphagenome.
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

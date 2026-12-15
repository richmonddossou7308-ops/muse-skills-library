---
id: "dna-comparison-controls"
title: "DNA comparison controls across services"
summary: "Reconcile conflicting DNA results across testing companies and tools with exact tests, controls and marker coverage."
kind: "judgment"
scope: {"platforms": [], "tasks": ["an absent match, raw-file X coverage, PAR/build ambiguity or doubled totals."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "DNA-COMPARISON-CONTROLS-01", "text": "If the expected positive is missing, investigate the query, selection and processing before interpreting an empty list."}]
handoff: ["ai-for-dna-research", "gedmatch-practical-dna-workflows", "xdna-phasing-judgment"]
checked: "2026-10-18"
checked_basis: "checked 2026-10-18"
capabilities: {"browse": [], "local_script": [], "extensions": [], "data_transfer": ["export", "third-party-tool", "upload"], "contact": []}
router: {"section": "DNA", "group": "DNA reasoning", "order": 43}
---

# Recipe: DNA comparison controls across services

## Contents

- Goal
- Resolve the tests and the search
- Establish what could have been observed
- Reconcile rows before interpreting totals
- Handoff

## Goal

Decide what agreement, an absent match, or a changed shared-cM total can establish
when comparing services or exports. Use before treating another service as a control
for a reported pair. These are measurement checks; segment validity and ancestral
attribution remain separate questions.

## Resolve the tests and the search

Identify both actual tests, their tested people, source/generation and selected kit
IDs. A person may have several tests; an available test of that person does not show
that the requested test was uploaded, processed or selected. Repeated downloads or
uploads of one test do not provide independent tested relatives.

A surname search can retrieve an ancestral surname rather than the tested person's
name. MyHeritage documents both as search targets. Inspect the returned card's own
person and kit, and use spelling or script variants as leads rather than identity
proof. A search miss with unresolved kit identity leaves the control unavailable. [H1]

When a same-surname Y-DNA match appears too distant for the proposed relationship
and the families lived near each other, check the autosomal results already available
for the same two testers, following the advice reported in the transcript excerpt [H44†].
Use the amount of autosomal sharing to assess whether a closer relationship fits [H45].
Require segment and pedigree evidence before assigning the autosomal sharing to the
direct paternal line [H46].

Check the query or comparison with a known positive on the same selected kit and
scope. Choose a control that exercises the operation being relied on: retrieving a
close relative does not establish sensitivity to a small segment, X coverage, or
correct behavior for every other kit. If the expected positive is missing,
investigate the query, selection and processing before interpreting an empty list.
This control procedure is original methodological synthesis, not a vendor guarantee.

If a surname search yields no lead or you can assign matches to only one parental side, check
the tester's available match lists on another service [H52]. Repeat the surname search there or
look for matches you can assign to the missing side. Record the service, kit, date and search
scope for each list, and report a miss only within that scope.

One researcher reported that only one of the services she tried surfaced the surname [H50], and
another reported maternal-side leads in a later database after identifying matches on only her
paternal side in two earlier tests [H51].

**Privacy gate:** <!-- privacy-gate: upload --> A raw DNA transfer sends the tester's genotype file
to the receiving matching service. Answer the privacy gate in `SKILL.md` before transfer or before
sending the tester's sample to a new testing company.

If the tester has no usable list on the second service, check whether it accepts the exact raw file
version for matching before uploading the tester's raw DNA file. If transfer is unavailable, consider
a separate test with that service under the privacy gate. FamilyTreeDNA lists supported file versions
for transfers into Family Finder [H53 @2026-11-22]. MyHeritage has closed new uploads
[H54 @2026-11-22]. An eligible prior upload can still provide a match list [H55 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Running known-unrelated pairs through a
comparison tool moves the genetic data of those testers, who may be living, into that tool;
answer the privacy gate in `SKILL.md` first.

When sharing appears only under relaxed settings, add a known negative. Run the same tool
and lowered minimum segment size on pairs documented as unrelated within the time frame of
interest. If those pairs show similar summed small-segment totals, the relaxed total does
not distinguish a genealogical connection. Do not turn it into a predicted relationship, or
assign it to a tree line without records or segments above the usual minimum. The
[unrelated-pair demonstration](https://www.youtube.com/watch?v=ZqK9b2Vt6gQ) motivates this
check; its pairs are anecdotal, not a measured false-positive rate or a vendor threshold.

## Establish what could have been observed

Keep the tool, date, exact pair, readiness, chromosome scope, coordinate build and
exposed reporting/filter settings with the result. Check usable shared markers in
the interval being tested. GEDmatch's SNP-overlap matrix describes common marker
coverage across the kits; a genome-wide count does not establish local coverage or
whole-test equivalence. No-calls are not observations of a matching genotype. The
Family Finder 5.0 white paper explicitly distinguishes genotyped/imputed calls and
does not count a no-call as a matched SNP. [H2, H3]

Inventory each raw file before using it as comparison input. Record its download or generation
date, header, any lab batch or results date shown, and per-chromosome counts of rows, calls and
no-calls, including X, Y and MT. A vendor name, format label or header method tag does not fix
the marker set. Downloads of one kit at different times can differ, and assay generations change
under one label. Before using one file in place of another, compare the two directly for SNPs in
common and SNPs unique to each. Zero rows for a chromosome make that input unavailable, not a
negative result. Keep the file's own counts separate from the usable or slimmed counts a tool
reports after upload. The [raw-file SNP-count comparison](https://genarchivist.net/showthread.php?tid=2449),
[re-download header discussion](https://genarchivist.net/showthread.php?tid=1739),
[method-tag discussion](https://genarchivist.net/showthread.php?tid=1999),
[added-rsID download comparison](https://genarchivist.net/showthread.php?tid=729) and
[Family Finder generation discussion](https://genarchivist.net/showthread.php?tid=2412) motivate
this. They establish no vendor policy, batch cutoff or effect on matching. [H12, H13]

For X, distinguish raw-data coverage from the service's displayed matching scope.
The presence of X-labeled markers does not establish usable coverage of a particular
non-PAR interval. Identify PAR using
the test's actual build: the Genome Reference Consortium lists different boundaries
for GRCh37 and GRCh38. Ordinary no-father-to-son X routing concerns non-PAR; PAR can
recombine between X and Y. Check the parent's and child's usable coverage of the
same interval before treating an absent parental segment as a contradiction. [H4, P1]

| Observation | Supported report |
| --- | --- |
| Exact test not identified, not uploaded, or inaccessible | Control unavailable |
| Failed query, failed comparison, or processing incomplete | No completed comparison result |
| Relevant interval has no usable shared input | This input cannot test the interval |
| Tool omits the chromosome or requires another qualifying result | Claim outside this tool's observable scope |
| Completed comparable run reports no qualifying segment | No segment reported within the recorded scope and limits |

Two documented examples show why scope matters. MyHeritage's app browser describes
autosomal chromosomes; its silence does not test an X-only claim. FamilyTreeDNA's
X-Matches list requires qualifying autosomal sharing, so absence from that list can
occur despite X sharing. These are documented tool behaviors, checked 2026-10-18;
recheck the actual service rather than extending them to every raw-file generation
or future interface. [H5, H6]

This table, checked 2026-11-06, shows how five services report X-DNA. Use it to decide
whether an absent X match is an observation and whether a vendor total must have X removed
before it is combined with another service's autosomal total.

| Service and view | What it reports about X | X in the main shared total? |
| --- | --- | --- |
| 23andMe DNA Relatives | Compares autosomes and X; an X segment counts among shared segments (a male shares 23 segments with his mother) | Help does not say whether the percentage includes X |
| FamilyTreeDNA Family Finder | X Match column, only for matches that meet the autosomal minimum | No: X cM do not count toward overall shared cM |
| GEDmatch One-to-Many and One-to-One X | One-to-Many "(X-DNA) Total cM" and "(X-DNA) Largest" columns; a separate One-to-One X tool | Reported in separate columns; help does not say outright that the autosomal total leaves X out |
| AncestryDNA | No X match data; its 2025 matching white paper describes matching steps on the autosomes only | Not applicable |
| MyHeritage | Matching uses autosomal DNA; the chromosome browser does not show X | Not applicable |

A service's lack of X reporting does not establish that the raw file lacks usable X
markers; check the file itself before treating X as unavailable. Recheck a row before
relying on it. [H6, H23–H28]

**Privacy gate:** <!-- privacy-gate: upload --> Uploading a raw file gives GEDmatch the tester's
genome and, under its settings, shows the tester in other users' match lists; answer the privacy
gate in `SKILL.md` for each tester whose file would go.

AncestryDNA and MyHeritage report no X matches, but Estes (2023) notes that their raw files
included the X [H29 @2026-11-12]. To compare X for a pair tested there, upload both raw files to
GEDmatch, which accepts both companies' files, and run its One-to-One X, which compares only the X
chromosome [H30 @2026-11-12], [H31 @2026-11-12]. Check each downloaded file for X rows before
uploading it: GEDmatch notes that MyHeritage changed its raw-data download from 31 December 2025
[H30 @2026-11-12].

A result below a reporting floor need not appear. The smallest match in an old
export does not establish the service's current admission rule. Differences in
marker coverage, maps, phasing, imputation, joining and filters offer possible
explanations for disagreement; the discrepancy alone does not select its cause.
Family Finder 5.0 is one documented example of processed output, not an unfiltered
reference instrument. [H3]

For conflicting match reports, consult each service's white paper for the matching
workflow, following the advice reported in Shannon Combs-Bennett's interview excerpt [H48†].
Record the paper's date or version and the processing step that could affect the result.
For example, Figure 1.4 of AncestryDNA's 2025 matching white paper places Timber filtering
after segment matching [H49]. Leave the processing effect unresolved when the documented
workflow cannot be tied to the report.

When the missing match is a tested relative documented as a second cousin or closer, do not stop
at reporting floors and settings. First confirm that the comparison exists: both kits are in the
same database, both take part in matching, and neither match is hidden. A confirmed zero in
autosomal sharing at that distance is then a strong signal that the documented relationship is
wrong or that a kit is not its tester's own; beyond that distance, read the missing match only as a
clue. An absent X match alone carries no such signal: X follows its own inheritance path, and a
father passes no non-PAR X to his son (see [X and phasing judgment](xdna-phasing-judgment.md)).
Locate the break with relationship-specific DNA evidence before recording misattributed parentage,
as
[family-level DNA reasoning](ai-for-dna-research.md#what-to-never-trust-or-delegate-verify-or-dont)
describes.

When one match person appears under several kits (different chips, a self-converted file, a
sequencing extract), keep a separate row for each kit against the same tester. Record its
platform, any conversion before upload, any imputation by the receiving site, and the
compared-SNP overlap. Do not adopt the highest or first-listed total; record the spread across
kits as unresolved variation for this pair. A
[multi-platform kit comparison](https://forum.molgen.org/index.php/topic,10116.0.html) and a
[converted-upload discrepancy report](https://forum.molgen.org/index.php/topic,10423.0.html)
motivate this step. Neither shows which value is correct or establishes the cause. [H18, H19]

Before assigning a parent or sibling, compare tester names, managers, original vendors and prior uploads. Estes reports that a tester’s earlier test appeared to be a parent match and that one person’s two vendor uploads appeared to be two sisters [H32 @2026-11-12]. GEDmatch flags an identical upload, but accepts two vendors’ kits for the same tester [H33 @2026-11-12]. Where identity-state data are available, a self-match or identical twin should be fully identical across almost all comparable autosomal regions. A parent and child typically share one copy across those regions. Resolve the kit identities before recording the relationship.

For degraded, forensic, artifact or heirloom-derived kits, record the reported call rate or
processing status with each result, and treat segment count, endpoints and total cM as
uncertain readings rather than full-coverage input for relationship prediction; the
[investigative-genealogy discussion](https://www.youtube.com/watch?v=3xodviufcG4) and the
[heirloom-kit example](https://www.youtube.com/watch?v=lMnm4UjIO60) motivate this but supply
no validated call-rate cutoff, SNP-density threshold or error bound.

Before treating DNA from a licked stamp or envelope as the presumed writer's, establish whose it
is. Another person may have moistened it, such as a child asked to do it or the postmaster, or a
sponge may have been used [H34]; the item can also carry DNA from someone else as contamination
[H35]. Compare the result with a known close relative of the presumed person, and record the
depositor as `unconfirmed` until the result fits that relationship.

For a kit derived from whole-genome data, treat the FASTQ or BAM/CRAM as the source and each
uploaded chip-style file as a separate derived input. Record the alignment build, the extraction
template and its build, the conversion tool, and which derived file went to which service.
Extract in the comparison data's build instead of relying on a liftover. A variant-only VCF omits
reference-matching positions, so a missing position is not a measured reference call, and a BAM
rebuilt from such a VCF adds no coverage. Before reading matches or an empty list, check the
summary statistics: no-call share, autosomal heterozygosity, and X/Y calls against known sex. An
all-no-call file or implausible heterozygosity marks the derived file as unusable input, whether
from the derivation or the source data; report the control as unavailable. The
[WGS-extraction discussion](https://forum.molgen.org/index.php/topic,14971.0.html),
[WGS-to-chip conversion discussion](https://genarchivist.net/showthread.php?tid=1345),
[conversion-before-upload advice](https://genarchivist.net/showthread.php?tid=939) and
[sequencing-file quality warning](https://genarchivist.net/showthread.php?tid=106) motivate this.
They give no thresholds, liftover error rate or measured loss, and the symptoms do not identify a
cause. [H14, H15, H16, H17]

When a MyHeritage comparison cites about 700,000 SNPs, confirm that the kit used the legacy
GSA chip before recording that figure as its design count [H47, H38]. Use the kit's own calls
to establish coverage in the interval under comparison.

Check whether the MyHeritage raw-file header identifies a chip or a whole-genome sequencing kit. MyHeritage reports using 2× mean sequencing depth with imputation [H36 @2026-11-14], [H37 @2026-11-14], and offers the standard genotype file and a separate CRAM for WGS kits, including new samples processed from January 2026 [H38 @2026-11-14]. A mean of two reads leaves some sites unread and others with only one read. Even at a heterozygous site, two independent reads can sample the same allele [H39 @2026-11-14], [H41 @2026-11-14]. In one kit, Kessler found no no-calls in the autosomal export and 99.25% agreement with his earlier chip among 584,174 shared SNPs [H40 @2026-11-14]. That is a comparison of one tester’s files. A filled-in genotype alone cannot establish which alleles were read at that site. Before using a genotype conflict for phasing, verify the locus independently. Keep imputed calls out of health conclusions and report the observed comparison coverage.

## Reconcile rows before interpreting totals

Keep the original reports. Identify the pair and interval behind each row before
summing: A's report of sharing with B and B's report of the same sharing with A are
two reports of one comparison. Repeated exports add no sharing. Different endpoints
or cM values require reconciliation; approximate overlap alone is insufficient to
declare records identical. This follows from the pairwise measurement definition,
not an empirical relationship cutoff.

When one provider's row overlaps several rows in another report, retain a one-to-many
crosswalk: original row IDs, endpoints, cM and SNP counts for every reported fragment.
Preserve internal gaps and unresolved splitting/joining after checking the actual tests,
build and reporting scope. Close endpoints or similar summed cM do not justify filling a
gap, merging rows or declaring equivalent inherited tracts. This applies the
[fragment-comparison example](https://www.youtube.com/watch?v=3vWBeFUBVdg) without adopting
its proposed endpoint tolerance or inferring the cause of a provider difference.

Compare totals using the same autosomal/X scope, minimum-segment inclusion and FIR
counting convention. A suspiciously doubled total is a reason to inspect reciprocal
rows, not to apply a universal cM ceiling or divide every result by two. Preserve a
changed algorithmic measurement separately from any inferred change in relationship.

The same segment can carry different cM at different services, because each converts positions
to cM with its own genetic map and method; GEDmatch's figures differ from HapMap-based estimates
that track 23andMe's and MyHeritage's [H43]. In Kessler's 2022 check against one HapMap-based map,
FamilyTreeDNA's and GEDmatch's segment values had standard deviations of 1.2 to 1.7 cM, about
±3 cM in 95% of segments, and GEDmatch's differed from the map by 1.1 cM on average [H42]. Do not
read a gap of a few cM between two services' rows with matching endpoints as different sharing;
such a gap can also move a segment across a 7 or 15 cM cutoff at one service and not another.

**Privacy gate:** <!-- privacy-gate: export --> A segment-level export holds the DNA match data
of each match, who may be living; answer the privacy gate in `SKILL.md` before exporting it.

Small-segment inclusion is a second reason, besides reciprocal rows, why one service's total
may be much larger. To compare totals from services with different minimum-segment rules,
recompute from each match's segment-level export. Drop rows below the chosen common minimum,
sum what remains, and keep the reported total and the recomputed total as separate labelled
values. Some difference may remain after recomputing; it does not select a cause. The
[vendor-total explanation](https://www.youtube.com/watch?v=ecwbM9Lc-Gg) and the
[threshold comparison](https://www.youtube.com/watch?v=W278DGiDKq0) motivate this step; their
per-vendor thresholds are not verified here and may be out of date.

For Ancestry, keep the Timber-adjusted total and the unweighted total as separate labelled
values. Compare the unweighted amount, segment count and longest segment with another service's
figures. A Timber reduction is the vendor's weighting, not a disagreement in measured sharing.
Posters suspect weighting can also push an expected match below a list threshold. A direct
comparison of the same raw files in another tool is then a separate measurement with its own
thresholds, not a correction. The
[Timber cross-vendor comparison](https://genarchivist.net/showthread.php?tid=137) and a
[multiple-test Timber discussion](https://genarchivist.net/showthread.php?tid=905) motivate this.
Even unweighted figures still differ between vendors, and the threads do not establish when a
match is dropped. [H20, H21]

## Handoff

Report the matched observation or bounded absence, the control's scope, unresolved
coverage/settings and the decision it supports. Agreement between algorithms can
support a measured pattern; it does not prove a named ancestral connection. Continue
with [X and phasing judgment](xdna-phasing-judgment.md),
[family-level DNA reasoning](ai-for-dna-research.md), or the appropriate platform
workflow. For GEDmatch's run manifests and direct pair checks, use
[its practical workflows](gedmatch-practical-dna-workflows.md).
